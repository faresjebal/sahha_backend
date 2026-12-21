#!/usr/bin/env node
// Public login capture/recorder check only. Authenticated use cases remain pending.
import {createRequire} from 'node:module'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import fs from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import {fileURLToPath} from 'node:url'

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
const require=createRequire(path.join(root,'frontend/package.json'))
const origin='https://sahha-demo-fares.spaincentral.cloudapp.azure.com'
const chrome='C:/Program Files/Google/Chrome/Application/chrome.exe'
const viewport={width:1920,height:1080}
const pause=ms=>new Promise(resolve=>setTimeout(resolve,ms))
const ensure=(condition,message)=>{if(!condition)throw new Error(message)}
async function within(promise,milliseconds,message) {
  let timer
  try {
    return await Promise.race([promise,new Promise((resolve,reject)=>{
      timer=setTimeout(()=>reject(new Error(message)),milliseconds)
    })])
  } finally {clearTimeout(timer)}
}

function startEncoder(target,fps) {
  // Use the installed system FFmpeg; no browser download, global policy change,
  // desktop screen capture, microphone or Playwright encoder cache is needed.
  const child=spawn('ffmpeg',['-hide_banner','-loglevel','error','-nostdin',
    '-f','image2pipe','-vcodec','mjpeg','-framerate',String(fps),'-i','pipe:0',
    '-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',
    '-movflags','+faststart',target],{windowsHide:true,stdio:['pipe','ignore','pipe']})
  let diagnostic='',failure=null
  child.stderr.on('data',value=>{diagnostic=(diagnostic+value.toString()).slice(-1500)})
  child.stdin.on('error',error=>{failure=error})
  const completed=new Promise((resolve,reject)=>{
    child.once('error',reject)
    child.once('close',code=>code===0&&!failure?resolve():reject(new Error(
      'Recording encoder failed'+(code===null?'':` (exit ${code})`)+'. '+diagnostic)))
  })
  // Attach a handler immediately so a spawn failure cannot become unhandled
  // while the browser is producing the first frame.
  completed.catch(()=>{})
  return {child,completed,check:()=>{if(failure)throw failure}}
}

async function recordPage(page,target,seconds=4) {
  const fps=25,encoder=startEncoder(target,fps)
  let cdp,latest,frames=0
  try {
    latest=await page.screenshot({type:'jpeg',quality:85})
    cdp=await page.context().newCDPSession(page)
    cdp.on('Page.screencastFrame',event=>{
      latest=Buffer.from(event.data,'base64')
      void cdp.send('Page.screencastFrameAck',{sessionId:event.sessionId}).catch(()=>{})
    })
    await cdp.send('Page.startScreencast',{format:'jpeg',quality:85,
      maxWidth:viewport.width,maxHeight:viewport.height,everyNthFrame:1})
    const started=Date.now(),count=seconds*fps
    while(frames<count) {
      const delay=started+frames*1000/fps-Date.now()
      if(delay>0)await pause(delay)
      encoder.check()
      ensure(encoder.child.exitCode===null,'Recording encoder stopped before capture finished.')
      if(!encoder.child.stdin.write(latest))await within(once(encoder.child.stdin,'drain'),10000,'Recording encoder stalled.')
      frames++
    }
    await cdp.send('Page.stopScreencast')
    encoder.child.stdin.end()
    await within(encoder.completed,15000,'Recording encoder timeout.')
    const info=await fs.stat(target)
    ensure(info.size>1024,'Recording output is empty.')
    return {frames,fps,durationSeconds:frames/fps,width:viewport.width,height:viewport.height,silent:true}
  } finally {
    if(cdp)await cdp.detach().catch(()=>{})
    if(encoder.child.exitCode===null)encoder.child.kill()
  }
}

async function validateVideo(file) {
  const child=spawn('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-i',file,
    '-map','0:v:0','-frames:v','1','-f','null','-'],{windowsHide:true,stdio:['ignore','ignore','pipe']})
  let diagnostic=''
  child.stderr.on('data',value=>{diagnostic=(diagnostic+value.toString()).slice(-1000)})
  const done=new Promise((resolve,reject)=>{
    child.once('error',reject)
    child.once('close',code=>code===0?resolve():reject(new Error('Recording decode check failed. '+diagnostic)))
  })
  try {
    await within(done,15000,'Recording decode check timed out.')
  } finally {
    if(child.exitCode===null)child.kill()
  }
}

async function main() {
  const [mode,...extra]=process.argv.slice(2)
  ensure(['self-check','check'].includes(mode)&&!extra.length,
    'Use: node scripts/sahha-cloud-capture.mjs self-check | check')
  const local=mode==='self-check'
  const base=local?path.join(root,'infrastructure/.state/cloud-media/recorder-self-check'):
    path.join(os.homedir(),'Desktop/Sahha-Presentations/Requirements-Revision/Cloud-Evidence')
  await fs.mkdir(base,{recursive:true})
  const directory=await fs.mkdtemp(path.join(base,local?'SELF-CHECK-':'PUBLIC-LOGIN-'))
  const receipt={schema:'sahha-public-capture-check-v1',mode,startedAt:new Date().toISOString(),
    origin:local?null:origin,status:'IN_PROGRESS',authenticated:false,fullWalkthrough:false,
    screenshots:[],videos:[],viewport}
  let browser
  try {
    const {chromium}=require('playwright-core')
    browser=await chromium.launch({headless:true,executablePath:chrome,timeout:15000})
    const context=await browser.newContext({viewport,deviceScaleFactor:1,locale:'en-GB',timezoneId:'Africa/Tunis'})
    const page=await context.newPage()
    if(local) {
      await page.setContent('<!doctype html><title>Recorder self-check</title><body style="margin:0;padding:80px;background:#142333;color:white;font:40px Arial"><h1>Recorder self-check</h1><p>Local capture mechanism only.</p><p>This is not Sahha application evidence.</p></body>')
    } else {
      const response=await page.goto(origin+'/login',{waitUntil:'domcontentloaded',timeout:25000})
      ensure(response?.status()===200&&new URL(page.url()).origin===origin,'Public login page did not load successfully.')
      await page.getByLabel('Email',{exact:true}).waitFor({timeout:15000})
      ensure(await page.getByLabel('Password',{exact:true}).inputValue()==='',
        'Login capture refused: password field must be empty.')
      ensure(await page.getByLabel('Email',{exact:true}).inputValue()==='',
        'Login capture refused: email field must be empty.')
      ensure(!await page.getByText('Demo identity',{exact:true}).count(),'Mock login UI is not cloud evidence.')
      const csrf=await context.request.get(origin+'/api/v1/auth/csrf',{headers:{Accept:'application/json'},timeout:15000})
      receipt.authApiHttp=csrf.status()
      await csrf.dispose()
      const protectedRoute=await context.request.get(origin+'/api/v1/organisations/memberships',
        {headers:{Accept:'application/json'},timeout:15000,maxRedirects:0})
      receipt.anonymousProtectedApiHttp=protectedRoute.status()
      await protectedRoute.dispose()
      ensure(receipt.authApiHttp===200&&receipt.anonymousProtectedApiHttp===401,
        'Public API checks differ from expected 200/401; inspect receipt status codes before role capture.')
    }
    await page.evaluate(()=>Promise.race([document.fonts.ready,new Promise(resolve=>setTimeout(resolve,3000))]))
    const screenshot=local?'NOT-SAHHA-self-check.png':'Sahha-Public-Login.png'
    await page.screenshot({path:path.join(directory,screenshot),fullPage:false})
    receipt.screenshots.push(screenshot)
    const clip=local?'NOT-SAHHA-self-check.mp4':'Sahha-Public-Login-Preview.mp4'
    const video=await recordPage(page,path.join(directory,clip))
    await validateVideo(path.join(directory,clip))
    receipt.videos.push({file:clip,...video,decodeVerified:true})
    receipt.title=await page.title()
    receipt.status=local?'LOCAL_RECORDER_VERIFIED':'PUBLIC_LOGIN_ONLY_CAPTURED'
    await context.close()
  } catch(error) {
    receipt.status='FAILED'
    receipt.error=String(error.message).split('\n').slice(0,3).join(' ').slice(0,800)
    process.exitCode=1
  } finally {
    if(browser)await browser.close().catch(()=>{})
    receipt.finishedAt=new Date().toISOString()
    await fs.writeFile(path.join(directory,'capture-check.json'),JSON.stringify(receipt,null,2)+'\n')
    console.log('Capture status: '+receipt.status)
    console.log('Output: '+directory)
    if(receipt.error)console.error(receipt.error)
    console.log(local?'Self-check media is not application evidence.':
      'Public login capture only; authenticated roles and all eight use cases remain pending.')
  }
}

main().catch(error=>{console.error(error.message);process.exitCode=1})
