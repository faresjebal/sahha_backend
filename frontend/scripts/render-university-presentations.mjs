// Render the local bilingual university deck and check the actual SVG geometry.
import fs from 'node:fs/promises'
import path from 'node:path'
import {fileURLToPath,pathToFileURL} from 'node:url'
import {chromium} from 'playwright-core'

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..')
const work=path.join(root,'docs/internship/presentation/university-revision')
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'})
try {
  for(const language of ['en','fr']) {
    const directory=path.join(work,language)
    const page=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2})
    await page.goto(pathToFileURL(path.join(directory,'Sahha.html')).href)
    await page.evaluate(()=>document.fonts.ready)
    await page.addStyleTag({content:'.controls{display:none!important}'})
    const slides=page.locator('.slide')
    if(await slides.count()!==25)throw new Error('Expected 25 slides')
    const overflow=await page.evaluate(()=>[...document.querySelectorAll('.slide')].flatMap((slide,i)=>{
      const svg=slide.querySelector('svg'), b=svg.getBoundingClientRect()
      return [...svg.querySelectorAll('text')].flatMap(t=>{
        const r=t.getBoundingClientRect()
        return r.left<b.left-1||r.right>b.right+1||r.top<b.top-1||r.bottom>b.bottom+1?[{slide:i+1,text:t.textContent}]:[]
      })
    }))
    if(overflow.length)throw new Error('SVG text overflow: '+JSON.stringify(overflow))
    for(let i=0;i<25;i++)await slides.nth(i).screenshot({path:path.join(directory,'slides',`${String(i+1).padStart(2,'0')}.png`)})
    await page.emulateMedia({media:'print'})
    await page.pdf({path:path.join(directory,'Sahha.pdf'),printBackground:true,preferCSSPageSize:true,margin:{top:0,right:0,bottom:0,left:0}})
    const pdf=(await fs.readFile(path.join(directory,'Sahha.pdf'))).toString('latin1')
    if((pdf.match(/\/Type\s*\/Page\b/g)||[]).length!==25)throw new Error('PDF page count mismatch')
    const content=JSON.parse(await fs.readFile(path.join(directory,'content.json'),'utf8'))
    const tiles=[]
    for(let i=0;i<25;i++) {
      const encoded=(await fs.readFile(path.join(directory,'slides',`${String(i+1).padStart(2,'0')}.png`))).toString('base64')
      tiles.push(`<article><img src="data:image/png;base64,${encoded}"><p>${String(i+1).padStart(2,'0')} · ${content[i].title}</p></article>`)
    }
    const overview=await browser.newPage({viewport:{width:1500,height:900},deviceScaleFactor:1})
    await overview.setContent(`<style>*{box-sizing:border-box}body{margin:0;padding:30px;background:#e6ebe3;color:#19343a;font:17px Arial}h1{font:36px Georgia}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:25px}img{width:100%;display:block;border-radius:6px}p{line-height:1.4;margin:8px 0 0}</style><h1>Sahha · ${language==='en'?'English':'Français'}</h1><div class="grid">${tiles.join('')}</div>`)
    await overview.screenshot({path:path.join(directory,'Overview.png'),fullPage:true})
    await page.emulateMedia({media:'screen'})
    await page.evaluate(()=>start())
    await page.keyboard.press('ArrowRight')
    if(!(await slides.nth(1).getAttribute('class')).includes('active'))throw new Error('Slide navigation failed')
    await page.evaluate(()=>go(100))
    if(!(await slides.nth(24).getAttribute('class')).includes('active'))throw new Error('Closing slide is not last')
    await fs.writeFile(path.join(directory,'render-validation.json'),JSON.stringify({status:'PASS',slides:25,pdfPages:25,pngResolution:[2560,1440],textWithinSlide:'PASS',navigation:'PASS',closingSlide:25},null,2)+'\n')
    await page.close();await overview.close()
    console.log('Rendered and checked:',language,'25 slides')
  }
} finally {await browser.close()}
