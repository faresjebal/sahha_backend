// Render local themes or bilingual drafts; no application, account or VM access.
import fs from 'node:fs/promises'
import path from 'node:path'
import {fileURLToPath,pathToFileURL} from 'node:url'
import {chromium} from 'playwright-core'

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..')
const dir=path.resolve(root,process.argv[2]||'docs/internship/presentation/design')
if(!dir.startsWith(root+path.sep))throw new Error('Output must stay within the project')
const basename=process.argv[3]||'Sahha_Visual_Theme_v2'
if(!/^[A-Za-z0-9_]+$/.test(basename))throw new Error('Invalid artifact filename')
const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'})
try {
  const page=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1})
  await page.goto(pathToFileURL(path.join(dir,`${basename}.html`)).href)
  await page.evaluate(()=>document.fonts.ready)
  await page.addStyleTag({content:'.controls{visibility:hidden!important}'})
  const slides=page.locator('.slide')
  const count=await slides.count()
  const manifest=JSON.parse(await fs.readFile(path.join(dir,'design_manifest.json'),'utf8'))
  const routeCount=manifest.mainSlides||count
  if(count!==manifest.slides.length||count!==manifest.pptx.slides)throw new Error('Export slide counts differ')
  for(let i=0;i<count;i++) {
    await slides.nth(i).screenshot({path:path.join(dir,'slides',`${String(i+1).padStart(2,'0')}.png`)})
  }
  const overflow=await page.evaluate(()=>[...document.querySelectorAll('.slide')].flatMap((slide,index)=>{
    const root=slide.querySelector('svg').getBoundingClientRect()
    return [...slide.querySelectorAll('svg text')].flatMap(text=>{
      const b=text.getBoundingClientRect()
      return b.left<root.left-1||b.top<root.top-1||b.right>root.right+1||b.bottom>root.bottom+1?[{slide:index+1,text:text.textContent}]:[]
    })
  }))
  if(overflow.length)throw new Error('Text extends outside a slide: '+JSON.stringify(overflow))
  await page.keyboard.press('ArrowRight')
  if(await page.locator('.slide.active').count()!==1||!(await slides.nth(1).getAttribute('class')).includes('active'))throw new Error('Forward navigation failed')
  await page.keyboard.press('ArrowLeft')
  if(!(await slides.nth(0).getAttribute('class')).includes('active'))throw new Error('Back navigation failed')
  await page.evaluate(()=>move(-100))
  if(!(await slides.nth(0).getAttribute('class')).includes('active'))throw new Error('Navigation lower bound failed')
  await page.evaluate(()=>move(100))
  if(!(await slides.nth(routeCount-1).getAttribute('class')).includes('active'))throw new Error('Navigation upper bound failed')
  if(manifest.appendixSlides){
    await page.evaluate(()=>showAppendix())
    if(!(await slides.nth(routeCount).getAttribute('class')).includes('active'))throw new Error('Appendix navigation failed')
    await page.evaluate(()=>showMain())
    if(!(await slides.nth(0).getAttribute('class')).includes('active'))throw new Error('Return from appendix failed')
  }
  await page.emulateMedia({reducedMotion:'reduce'})
  const reducedMotion=await page.locator('.slide.active').evaluate(el=>getComputedStyle(el).transitionDuration)
  if(reducedMotion!=='0s')throw new Error('Reduced-motion preference was ignored')
  await page.keyboard.press('Escape')
  if(await page.locator('body.presenting').count())throw new Error('Overview navigation failed')
  await page.emulateMedia({media:'print'})
  await page.pdf({path:path.join(dir,`${basename}.pdf`),printBackground:true,preferCSSPageSize:true,margin:{top:0,right:0,bottom:0,left:0}})
  const pdf=(await fs.readFile(path.join(dir,`${basename}.pdf`))).toString('latin1')
  const pdfPages=(pdf.match(/\/Type\s*\/Page\b/g)||[]).length
  const boxes=[...pdf.matchAll(/\/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]/g)]
  if(pdfPages!==count||!boxes.length||boxes.some(b=>Math.abs(Number(b[1])/Number(b[2])-16/9)>.005))throw new Error('PDF page count or 16:9 geometry mismatch')
  if(manifest.mainSlides){
    const hideAppendix=await page.addStyleTag({content:'.slide[data-appendix="true"]{display:none!important}'})
    await page.pdf({path:path.join(dir,`${basename}_Main.pdf`),printBackground:true,preferCSSPageSize:true,margin:{top:0,right:0,bottom:0,left:0}})
    const mainPdf=(await fs.readFile(path.join(dir,`${basename}_Main.pdf`))).toString('latin1')
    if((mainPdf.match(/\/Type\s*\/Page\b/g)||[]).length!==manifest.mainSlides)throw new Error('Main PDF page count mismatch')
    await hideAppendix.evaluate(el=>el.remove())
  }
  const luminance=hex=>hex.match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0)
  const contrast=(a,b)=>{const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}
  const pairs=[['text','ivory'],['muted','ivory'],['ivory','ink'],['ivory','teal'],['mint','ink'],['text','mint']]
  const ratios=Object.fromEntries(pairs.map(([a,b])=>[`${a}/${b}`,Number(contrast(manifest.palette[a],manifest.palette[b]).toFixed(2))]))
  if(Object.values(ratios).some(v=>v<4.5))throw new Error('A semantic text color pair has insufficient contrast')
  const tiles=[]
  for(let i=0;i<count;i++){
    const encoded=(await fs.readFile(path.join(dir,'slides',`${String(i+1).padStart(2,'0')}.png`))).toString('base64')
    tiles.push(`<article><img src="data:image/png;base64,${encoded}" alt="${manifest.slides[i]}"><p>${String(i+1).padStart(2,'0')} &nbsp; ${manifest.slides[i]}</p></article>`)
  }
  const overview=await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1})
  const isFrench=manifest.language==='fr'
  const overviewTitle=manifest.mainSlides?`SAHHA / ${isFrench?'PRÉSENTATION DE STAGE':'INTERNSHIP PRESENTATION'}`:'SAHHA / PRESENTATION DESIGN SYSTEM'
  const overviewSubtitle=manifest.mainSlides?(isFrench?`${manifest.mainSlides} diapositives principales + ${manifest.appendixSlides} annexes · Objectif 09:00 + marge 01:00`:`${manifest.mainSlides} main slides + ${manifest.appendixSlides} appendices · Target 09:00 + buffer 01:00`):'Soft frames, quiet motifs and gentle fades.'
  const overviewFooter=manifest.mainSlides?(isFrench?'Contenu réécrit selon les deux captures de consigne. Captures et vidéo à réaliser.':'Content rewritten against both brief screenshots. Actual screenshots and video are pending.'):'Final subjects are pending. Screenshot and video areas remain placeholders.'
  const sheets=[{file:'Sahha_Theme_Overview.png',start:0,end:count}]
  for(let start=0;start<count;start+=12)sheets.push({file:`Sahha_Theme_Overview_${String(Math.floor(start/12)+1).padStart(2,'0')}.png`,start,end:Math.min(start+12,count)})
  for(const sheet of sheets){
    await overview.setContent(`<html><head><style>*{box-sizing:border-box}body{margin:0;background:#e3e8e0;color:#19343a;font-family:Arial}main{padding:28px 32px}h1{font-size:26px;margin:0 0 10px}header p{font-size:17px;color:#586d68;margin:0 0 26px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}article img{display:block;width:100%;aspect-ratio:16/9;border-radius:8px;box-shadow:0 4px 14px #142f3510}article p{font-size:17px;margin:10px 0 0}footer{border-top:1px solid #cad5c9;margin-top:28px;padding-top:16px;font-size:16px;color:#586d68;line-height:1.6}</style></head><body><main><header><h1>${overviewTitle}</h1><p>${sheet.start+1}–${sheet.end} / ${count} · ${overviewSubtitle}</p></header><div class="grid">${tiles.slice(sheet.start,sheet.end).join('')}</div><footer>Georgia + Arial · 16:9<br>${overviewFooter}</footer></main></body></html>`)
    await overview.evaluate(()=>document.fonts.ready)
    await overview.screenshot({path:path.join(dir,sheet.file),fullPage:true})
  }
  const packageValidation=JSON.parse(await fs.readFile(path.join(dir,'package_validation.json'),'utf8'))
  await fs.writeFile(path.join(dir,'render_validation.json'),JSON.stringify({status:'PASS',slides:count,pdfPages,mainPdfPages:manifest.mainSlides||null,aspectRatio:'16:9',slide_boundaries:'PASS',navigation:manifest.appendixSlides?'PASS — main route, appendices, return, limits and overview':'PASS — forward, back, limits, overview',reducedMotion:'PASS',contactSheets:sheets.map(s=>s.file),contrastRatios:ratios,...packageValidation,rendering:'Chrome SVG/HTML/PDF; native PowerPoint not rendered',content:manifest.mainSlides?'Project draft with marked media placeholders; actual application media pending.':'Design placeholders only; no application screenshots or use cases represented.'},null,2)+'\n')
  console.log(JSON.stringify({status:'PASS',renderedSlides:count,pdf:path.relative(root,path.join(dir,`${basename}.pdf`))}))
} finally {await browser.close()}
