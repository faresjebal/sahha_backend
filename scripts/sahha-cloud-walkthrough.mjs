#!/usr/bin/env node
// One user launch: synthetic identities, browser workflows, real media and presentation copies.
import fs from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import {createRequire} from 'node:module'
import {fileURLToPath} from 'node:url'
import {main as prepare} from './sahha-cloud-demo.mjs'
import {ensure,origin,releaseId,root,run} from './cloud/operator.mjs'
import {captureAction,concatenate} from './cloud/recorder.mjs'
import {recordWorkflows} from './cloud/workflows.mjs'
import {assemble} from './cloud/assemble.mjs'

const require=createRequire(path.join(root,'frontend/package.json'))
async function selfCheck() {
  const base=path.join(root,'infrastructure/.state/cloud-media/workflow-recorder-tests')
  await fs.mkdir(base,{recursive:true})
  const directory=await fs.mkdtemp(path.join(base,'NOT-SAHHA-'))
  const {chromium}=require('playwright-core')
  const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'})
  try {
    const page=await browser.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1})
    await page.setContent('<!doctype html><title>Local recorder mechanism test</title><body style="background:#183f38;color:white;font:40px Arial;padding:70px"><h1>Recorder mechanism test</h1><p>NOT SAHHA APPLICATION EVIDENCE</p><button style="font:40px Arial" onclick="this.textContent=\'Actual local click recorded\'">Exercise recorder action</button></body>')
    const video=path.join(directory,'NOT-SAHHA-action.mp4')
    const result=await captureAction(page,video,()=>page.getByRole('button',{name:'Exercise recorder action'}).click(),{minimumSeconds:2})
    ensure(!result.error&&await page.getByRole('button',{name:'Actual local click recorded'}).count()===1,'Local recorder action failed.')
    await page.screenshot({path:path.join(directory,'NOT-SAHHA-frame.png')})
    const joined=await concatenate([video,video],path.join(directory,'NOT-SAHHA-joined.mp4'))
    await fs.writeFile(path.join(directory,'self-check.json'),JSON.stringify({status:'LOCAL_WORKFLOW_RECORDER_VERIFIED',
      isApplicationEvidence:false,single:result.info,joined},null,2)+'\n')
    console.log('PASS: local action recording, H.264 decode and clip assembly. Not application evidence.')
    console.log('Output: '+directory)
  } finally {await browser.close()}
}
async function record() {
  let outcome
  await prepare(['prepare'],async runtime=>{
    const base=path.join(os.homedir(),'Desktop/Sahha-Presentations/Requirements-Revision/Cloud-Evidence')
    await fs.mkdir(base,{recursive:true})
    const directory=await fs.mkdtemp(path.join(base,'FULL-WALKTHROUGH-'))
    await fs.mkdir(path.join(directory,'segments'));await fs.mkdir(path.join(directory,'screenshots'))
    const receipt={schema:'sahha-cloud-walkthrough-v1',origin,release_id:releaseId,syntheticOnly:true,
      startedAt:new Date().toISOString(),status:'RECORDING',setupDirectory:runtime.setupDirectory,
      chapters:[],allUserTypesCaptured:false,allUseCasesCaptured:false}
    const checkpoint=()=>fs.writeFile(path.join(directory,'walkthrough.json'),JSON.stringify(receipt,null,2)+'\n')
    await checkpoint()
    console.log('Automated Chrome workflow recording started. Keep these demo windows available.')
    console.log('Recording folder: '+directory)
    try {
      await recordWorkflows(runtime,directory,receipt,checkpoint)
      receipt.status='ASSEMBLING';await checkpoint()
      await assemble(directory,receipt)
      receipt.status=receipt.allUseCasesCaptured
        ?receipt.chapters.some(chapter=>chapter.status==='OBSERVED_WITH_LIMITATION')?'CAPTURED_WITH_DOCUMENTED_LIMITATIONS':'CAPTURED'
        :'PARTIAL_CAPTURE'
      if(!receipt.allUseCasesCaptured)process.exitCode=1
    } catch(error) {
      receipt.status='CAPTURE_OR_ASSEMBLY_FAILED'
      receipt.error=String(error.message).split('\n')[0].slice(0,350)
      process.exitCode=1
    } finally {
      receipt.finishedAt=new Date().toISOString();await checkpoint()
      const lines=['# Sahha cloud capture results','',`Status: ${receipt.status}`,`Release: ${releaseId}`,
        '','Only genuine deployed browser footage is included. All account/clinical data is synthetic.','']
      for(const chapter of receipt.chapters)lines.push(`- ${chapter.id}: ${chapter.status}${chapter.limitation?' — '+chapter.limitation:''}${chapter.error?' — '+chapter.error:''}`)
      lines.push('','Video edits are silent with English/French captions. Passwords and cookie storage are excluded.',
        'PowerPoint copies use bundled video links; native PowerPoint playback still requires a local opening check.')
      await fs.writeFile(path.join(directory,'Capture-Results.md'),lines.join('\n')+'\n')
      if(receipt.allUseCasesCaptured&&receipt.presentationCopies) {
        try {
          await run('python',['-B',path.join(root,'scripts/add_cloud_capture_to_presentations.py'),'bundle',directory],
            {timeout:180000,label:'Presentation and video delivery package'})
          const packaged=JSON.parse(await fs.readFile(path.join(directory,'presentation-package.json'),'utf8'))
          receipt.deliveryPackage=packaged.file;await checkpoint()
          console.log('Presentation/video ZIP: '+packaged.file)
        } catch {
          receipt.packageError='Package assembly failed; captured media and presentation copies remain available.'
          process.exitCode=1;await checkpoint()
        }
      }
      console.log('Walkthrough status: '+receipt.status)
      console.log('Output: '+directory)
      console.log('User types captured: '+receipt.allUserTypesCaptured+'; all eight use cases captured: '+receipt.allUseCasesCaptured)
      if(receipt.error)console.error(receipt.error)
      outcome={status:receipt.status,directory,package:receipt.deliveryPackage}
    }
  },{visible:true})
  if(outcome) {
    console.log('Final walkthrough status: '+outcome.status)
    console.log('Final recording output: '+outcome.directory)
    if(outcome.package)console.log('Presentation/video ZIP: '+outcome.package)
  }
}
export async function main(args) {
  ensure(args.length===1&&['record','self-check'].includes(args[0]),'Use: node scripts/sahha-cloud-walkthrough.mjs record | self-check')
  if(args[0]==='self-check')await selfCheck();else await record()
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))
  main(process.argv.slice(2)).catch(error=>{console.error(error.message);process.exitCode=1})
