#!/usr/bin/env node
// Private local mail settings -> fixed SSH stdin -> only Auth private runtime.
// No credentials in arguments, terminal output, captures or release artifacts.
import {spawn} from 'node:child_process'
import fs from 'node:fs/promises'
import path from 'node:path'
import os from 'node:os'
import {createHash} from 'node:crypto'
import {fileURLToPath} from 'node:url'
import {createInterface} from 'node:readline/promises'

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
const ensure=(ok,message)=>{if(!ok)throw new Error(message)}
const origin='https://sahha-demo-fares.spaincentral.cloudapp.azure.com'

export function mailProperties(text) {
  const values={}
  for(const line of text.replace(/^\uFEFF/,'').split(/\r?\n/)) {
    if(!line.trim()||line.trimStart().startsWith('#'))continue
    const match=/^([A-Z][A-Z0-9_]*)=(.*)$/.exec(line)
    ensure(match&&!Object.hasOwn(values,match[1]),'Local mail settings have an invalid or duplicate entry; contents suppressed.')
    let value=match[2].trim()
    if(value.startsWith('"')||value.startsWith("'")) {
      ensure(value.at(-1)===value[0],'Invalid local mail quoting; contents suppressed.')
      value=value.slice(1,-1)
    }
    values[match[1]]=value
  }
  const expected=new Set(['AUTH_MAIL_ENABLED','AUTH_SMTP_HOST','AUTH_SMTP_PORT','AUTH_SMTP_USERNAME',
    'AUTH_SMTP_PASSWORD','AUTH_MAIL_FROM_NAME','AUTH_MAIL_FROM_EMAIL','AUTH_FRONTEND_BASE_URL',
    'AUTH_EMAIL_VERIFICATION_PATH','AUTH_PASSWORD_RESET_PATH'])
  ensure(Object.keys(values).every(k=>expected.has(k)),'Unexpected local mail setting; contents suppressed.')
  ensure(values.AUTH_MAIL_ENABLED==='true'&&values.AUTH_SMTP_HOST==='smtp-relay.brevo.com'&&values.AUTH_SMTP_PORT==='587',
    'The existing local settings must use enabled Brevo SMTP on port 587.')
  const names={'sahha.auth.mail.from-name':'AUTH_MAIL_FROM_NAME','sahha.auth.mail.from-email':'AUTH_MAIL_FROM_EMAIL',
    'spring.mail.username':'AUTH_SMTP_USERNAME','spring.mail.password':'AUTH_SMTP_PASSWORD'}
  const result={'sahha.auth.mail.enabled':'true','sahha.auth.mail.frontend-base-url':origin,
    'spring.mail.host':'smtp-relay.brevo.com','spring.mail.port':'587','spring.mail.protocol':'smtp',
    'spring.mail.properties.mail.smtp.auth':'true','spring.mail.properties.mail.smtp.starttls.enable':'true',
    'spring.mail.properties.mail.smtp.starttls.required':'true'}
  for(const [property,variable] of Object.entries(names)) {
    const value=values[variable]
    ensure(typeof value==='string'&&value.length>0&&value.length<=4096&&value===value.trim()
      &&!/[^\x20-\x7e]/.test(value)&&!value.includes('${')&&!/^(replace-|your-)/i.test(value),
    'A required local mail value is missing or invalid; contents suppressed.')
    result[property]=value
  }
  return result
}

export async function requestVerification(email,request=fetch) {
  ensure(typeof email==='string'&&email.length<=320&&/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(email),
    'STOP: Enter the email address used for your pending account.')
  const csrf=await request(origin+'/api/v1/auth/csrf',{redirect:'error',cache:'no-store'})
  ensure(csrf.ok,'STOP: The deployed Auth service did not respond to the email prerequisites check.')
  const token=await csrf.json()
  ensure(token.headerName==='X-XSRF-TOKEN'&&typeof token.token==='string'&&token.token.length<4096,
    'STOP: Unexpected verification prerequisites response; values suppressed.')
  const cookies=csrf.headers.getSetCookie().map(value=>value.split(';',1)[0]).join('; ')
  ensure(cookies&&!/[\r\n]/.test(cookies),'STOP: Verification prerequisites did not include the expected cookie.')
  // One normal public resend operation. Never retry or bypass verification.
  const response=await request(origin+'/api/v1/auth/email-verifications/resend',{
    method:'POST',redirect:'error',headers:{'Content-Type':'application/json',Origin:origin,
      Cookie:cookies,'X-XSRF-TOKEN':token.token},body:JSON.stringify({email})})
  ensure(response.status===202,'STOP: Verification email request was not accepted. Wait before retrying or check service state.')
  return {status:202}
}

async function promptVerification() {
  const terminal=createInterface({input:process.stdin,output:process.stdout})
  let email
  try {email=(await terminal.question('Email address used for your account (Enter to skip): ')).trim()}
  finally {terminal.close()}
  if(!email)return
  await requestVerification(email)
  console.log('Verification email request accepted. Check your inbox and spam folder, then open the link and sign in.')
}

async function main() {
  const command=process.argv[2]
  ensure(process.platform==='win32'&&process.argv.length===3&&['check','install','resend'].includes(command),
    'Usage from Windows PowerShell: node scripts/sahha-cloud-mail.mjs check|install|resend')
  if(command==='resend'){await promptVerification();return}
  const file=path.join(root,'.env.mail.local'),info=await fs.lstat(file)
  ensure(info.isFile()&&!info.isSymbolicLink()&&info.nlink===1&&info.size<65536
    &&(await fs.realpath(file)).toLowerCase()===file.toLowerCase(),'Unexpected local mail file metadata; preserved.')
  const settings=mailProperties(await fs.readFile(file,'utf8'))
  const sources={}
  for(const name of ['azure_runtime_secrets.py','azure_origin.py','azure_systemd.py']) {
    const data=await fs.readFile(path.join(root,'scripts',name))
    sources[name]={base64:data.toString('base64'),sha256:createHash('sha256').update(data).digest('hex')}
  }
  const payload=Buffer.from(JSON.stringify({command,settings,sources})).toString('base64')
  const code="import base64,json\nPAYLOAD=json.loads(base64.b64decode('"+payload+"'))\n"+
    await fs.readFile(path.join(root,'scripts/azure_auth_mail.py'),'utf8')
  const key=path.join(os.homedir(),'Downloads/sahha-demo-vm_key.pem')
  await fs.access(key)
  const child=spawn('ssh.exe',['-i',key,'-o','BatchMode=yes','-o','IdentitiesOnly=yes',
    '-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=10','-o','ServerAliveInterval=10',
    '-o','ServerAliveCountMax=2','azureuser@158.158.50.10','sudo -n /usr/bin/python3 -I -'],
  {windowsHide:true,stdio:['pipe','pipe','pipe']})
  let stdout='',stderr='',timer
  child.stdout.on('data',d=>{stdout+=d.toString();if(stdout.length>65536)child.kill()})
  child.stderr.on('data',d=>{stderr=(stderr+d.toString()).slice(-4000)})
  const input=new Promise((resolve,reject)=>{child.stdin.once('error',reject);child.stdin.end(code,resolve)})
  input.catch(()=>{})
  console.log('Checking the named VM, existing credentials and SMTP TLS/login; no email is sent by preflight.')
  if(command==='install')console.log('After preflight, only Auth mail settings and reviewed operator helpers are updated; Auth alone restarts.')
  try {
    await new Promise((resolve,reject)=>{
      child.once('error',()=>reject(new Error('Fixed-VM SSH could not start; raw diagnostics suppressed.')))
      child.once('close',code=>{
        if(code===0){resolve();return}
        const fixed=stderr.split(/\r?\n/).find(s=>/^STOP: [A-Za-z0-9 .,;()/-]+$/.test(s))
        reject(new Error(fixed||'Fixed-VM mail setup failed; raw diagnostics suppressed.'))
      })
      timer=setTimeout(()=>{child.kill();reject(new Error('Mail setup timed out; inspect Auth state before retrying.'))},450000)
    })
    await input
    const result=JSON.parse(stdout.trim())
    ensure(result.schema==='sahha-auth-mail-v1'&&['SMTP_PREFLIGHT_PASSED','MAIL_INSTALLED_AUTH_READY'].includes(result.status),
      'Unexpected VM result; raw output suppressed.')
    console.log('Mail setup: '+result.status)
    console.log('Encrypted SMTP connection and credentials: '+result.smtpTlsAndLogin)
    console.log('Auth restarted: '+(result.servicesRestarted.length?'yes; readiness passed':'no'))
    console.log('Verification links use: '+origin+'/verify-email')
    console.log('No password, token or key was printed. The final check is receipt of the verification email.')
    const directory=path.join(root,'infrastructure/.state/cloud-mail')
    await fs.mkdir(directory,{recursive:true})
    const receipt=path.join(directory,'mail-'+new Date().toISOString().replace(/[:.]/g,'-')+'.json')
    await fs.writeFile(receipt,JSON.stringify({...result,checkedAt:new Date().toISOString()},null,2)+'\n',{flag:'wx'})
    console.log('Receipt: '+receipt)
  } finally {clearTimeout(timer);if(child.exitCode===null)child.kill()}
  if(command==='install'&&process.stdin.isTTY)await promptVerification()
}

if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  main().catch(error=>{
    const message=String(error?.message||'')
    console.error(/^STOP: [A-Za-z0-9 .,;()/-]+$/.test(message)?message:
      'STOP: Mail setup did not complete. Check the local settings and VM access; raw diagnostics suppressed.')
    process.exitCode=1
  })
}
