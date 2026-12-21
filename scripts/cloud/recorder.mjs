// Genuine Chromium screencast frames -> installed FFmpeg. No desktop capture/profile adoption.
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import fs from 'node:fs/promises'
import {createHash} from 'node:crypto'
import path from 'node:path'
import {ensure,run} from './operator.mjs'

export const pause=milliseconds=>new Promise(resolve=>setTimeout(resolve,milliseconds))
export async function bounded(promise,milliseconds,label) {
  let timer
  try{return await Promise.race([promise,new Promise((resolve,reject)=>{timer=setTimeout(()=>reject(new Error(label)),milliseconds)})])}
  finally{clearTimeout(timer)}
}
export async function videoInfo(file) {
  const {stdout}=await run('ffprobe',['-v','error','-select_streams','v:0','-show_entries',
    'stream=codec_name,width,height,r_frame_rate:format=duration','-of','json',file],{label:'Recorded video inspection'})
  const info=JSON.parse(stdout),stream=info.streams?.[0]
  ensure(stream?.codec_name==='h264'&&stream.width===1920&&stream.height===1080
    &&Number(info.format?.duration)>0,'Recorded video has an unexpected format.')
  await run('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-i',file,
    '-map','0:v:0','-frames:v','1','-f','null','-'],{label:'Recorded video decode'})
  return {width:stream.width,height:stream.height,durationSeconds:Number(info.format.duration),fps:25,decodeVerified:true}
}
export async function checksum(file) {
  return createHash('sha256').update(await fs.readFile(file)).digest('hex')
}
export async function captureAction(page,target,action,{minimumSeconds=6}={}) {
  ensure(path.extname(target)==='.mp4','Recorder target must be an MP4.')
  const child=spawn('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-f','image2pipe',
    '-vcodec','mjpeg','-framerate','25','-i','pipe:0','-an','-c:v','libx264','-preset','veryfast',
    '-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',target],
    {windowsHide:true,stdio:['pipe','ignore','pipe']})
  let encoderError=null,cdp,latest,done=false,actionError=null,frames=0,actionResult
  child.stderr.on('data',()=>{})
  child.stdin.on('error',error=>{encoderError=error})
  const completed=new Promise((resolve,reject)=>{
    child.once('error',()=>reject(new Error('Recording encoder could not start.')))
    child.once('close',code=>code===0&&!encoderError?resolve():reject(new Error('Recording encoder failed.')))
  })
  completed.catch(()=>{})
  try {
    latest=await page.screenshot({type:'jpeg',quality:85})
    cdp=await page.context().newCDPSession(page)
    cdp.on('Page.screencastFrame',event=>{
      latest=Buffer.from(event.data,'base64')
      void cdp.send('Page.screencastFrameAck',{sessionId:event.sessionId}).catch(()=>{})
    })
    await cdp.send('Page.startScreencast',{format:'jpeg',quality:85,maxWidth:1920,maxHeight:1080,everyNthFrame:1})
    const started=Date.now()
    const acting=(async()=>{await pause(700);return action()})()
      .then(value=>{actionResult=value;done=true},error=>{actionError=error;done=true})
    while(!done||frames<minimumSeconds*25) {
      if(Date.now()-started>120000) {
        await page.close()
        await acting
        throw new Error('Workflow action exceeded its capture window; role page closed.')
      }
      if(encoderError||child.exitCode!==null)throw new Error('Recording encoder stopped unexpectedly.')
      const delay=started+frames*40-Date.now()
      if(delay>0)await pause(delay)
      if(!child.stdin.write(latest))await bounded(once(child.stdin,'drain'),10000,'Recording encoder stalled.')
      frames++
    }
    // Preserve a readable view of the actual result, including failures.
    for(let hold=0;hold<50;hold++) {
      if(!child.stdin.write(latest))await bounded(once(child.stdin,'drain'),10000,'Recording encoder stalled.')
      frames++;await pause(40)
    }
    await cdp.send('Page.stopScreencast')
    child.stdin.end()
    await bounded(completed,20000,'Recording encoder did not finish.')
    const info=await videoInfo(target)
    return {info,result:actionResult,error:actionError,sha256:await checksum(target)}
  } finally {
    if(cdp)await cdp.detach().catch(()=>{})
    if(child.exitCode===null)child.kill()
  }
}

export async function concatenate(files,target) {
  ensure(files.length>0,'No genuine clips available to join.')
  const list=target+'.concat.txt'
  ensure([...files,target].every(file=>!/[\r\n']/.test(file)),'Unexpected recording path.')
  await fs.writeFile(list,files.map(file=>"file '"+file.replaceAll('\\','/')+"'").join('\n')+'\n')
  await run('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-f','concat','-safe','0','-i',list,
    '-c','copy','-movflags','+faststart',target],{timeout:180000,label:'Genuine clip assembly'})
  return {...await videoInfo(target),sha256:await checksum(target)}
}
