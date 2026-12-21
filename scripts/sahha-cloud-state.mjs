#!/usr/bin/env node
// User-launched, fixed-host, read-only SSH check. No account/data changes.
import {spawn} from 'node:child_process'
import fs from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import {fileURLToPath} from 'node:url'

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
const ensure=(value,label)=>{if(!value)throw new Error(label)}

async function main() {
  ensure(process.platform==='win32'&&process.argv.length===2,'Run this fixed read-only check from Windows PowerShell without arguments.')
  const source=await fs.readFile(path.join(root,'scripts/azure_capture_state.py'),'utf8')
  const key=path.join(os.homedir(),'Downloads/sahha-demo-vm_key.pem')
  await fs.access(key)
  const base=path.join(root,'infrastructure/.state/cloud-media/state-checks')
  await fs.mkdir(base,{recursive:true})
  const directory=await fs.mkdtemp(path.join(base,'READ-ONLY-'))
  const args=['-i',key,'-o','BatchMode=yes','-o','IdentitiesOnly=yes',
    '-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=10',
    '-o','ServerAliveInterval=5','-o','ServerAliveCountMax=2',
    'azureuser@158.158.50.10','sudo -n /usr/bin/python3 -I -']
  const child=spawn('ssh.exe',args,{windowsHide:true,stdio:['pipe','pipe','pipe']})
  let output='',diagnostic=''
  const inputDone=new Promise((resolve,reject)=>{
    child.stdin.once('error',reject)
    child.stdin.end(source,resolve)
  })
  inputDone.catch(()=>{})
  child.stdout.on('data',data=>{output+=data.toString();if(output.length>65536)child.kill()})
  child.stderr.on('data',data=>{diagnostic=(diagnostic+data.toString()).slice(-1500)})
  let timer
  try {
    const completed=new Promise((resolve,reject)=>{
      child.once('error',reject)
      child.once('close',code=>code===0?resolve():reject(new Error(
        'Read-only SSH inspection failed'+(code===null?'':` (exit ${code})`)+'. '+diagnostic)))
    })
    await Promise.race([completed,new Promise((resolve,reject)=>{
      timer=setTimeout(()=>{child.kill();reject(new Error('Read-only SSH inspection timed out.'))},65000)
    })])
    await inputDone
    const value=JSON.parse(output.trim())
    ensure(value.schema==='sahha-cloud-capture-state-v1'&&value.status==='READ_ONLY_INSPECTION_COMPLETE'
      &&value.data_changed===false,'Unexpected capture-inspection receipt.')
    value.inspectedAt=new Date().toISOString()
    const target=path.join(directory,'cloud-state.json')
    await fs.writeFile(target,JSON.stringify(value,null,2)+'\n')
    console.log('State check: '+value.status)
    console.log('Active release: '+value.release_id)
    console.log('Active application services: '+value.active_service_count+'/12')
    console.log('Existing accounts: '+value.accounts.accounts)
    console.log('Active platform administrators: '+value.accounts.active_platform_admins)
    console.log('Existing synthetic accounts: '+value.accounts.synthetic_accounts)
    console.log('Output: '+target)
    console.log('Read only; no accounts, credentials, services or data changed.')
  } finally {
    clearTimeout(timer)
    if(child.exitCode===null)child.kill()
  }
}

main().catch(error=>{console.error(error.message);process.exitCode=1})
