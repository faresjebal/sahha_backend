import {spawn} from 'node:child_process'
import fs from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import {fileURLToPath} from 'node:url'

export const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..')
export const origin='https://sahha-demo-fares.spaincentral.cloudapp.azure.com'
export const releaseId='b2-2455b5189399'
export const privateDirectory=path.join(root,'infrastructure/.state/cloud-media/private')
export const credentialsFile=path.join(privateDirectory,'credentials.json')
export const ensure=(value,label)=>{if(!value)throw new Error(label)}

export async function run(command,args,{input,timeout=60000,label='Operator command',safeStop=false,safeProgress=false,testDiagnosticsDirectory}={}) {
  const child=spawn(command,args,{windowsHide:true,stdio:['pipe','pipe','pipe']})
  let stdout='',stderr='',timer,progressBuffer=''
  const sent=new Promise((resolve,reject)=>{
    child.stdin.once('error',reject)
    child.stdin.end(input,resolve)
  })
  sent.catch(()=>{})
  child.stdout.on('data',data=>{
    const value=data.toString();stdout+=value
    if(stdout.length>1024*1024)child.kill()
    if(safeProgress) {
      progressBuffer+=value
      const lines=progressBuffer.split(/\r?\n/);progressBuffer=lines.pop()
      for(const line of lines)if(/^CAPTURE_CHECK: [A-Za-z0-9 .:_-]+$/.test(line))console.log(line)
    }
  })
  child.stderr.on('data',data=>{stderr=(stderr+data.toString()).slice(-4000)})
  try {
    await new Promise((resolve,reject)=>{
      child.once('error',()=>reject(new Error(label+' could not start; raw diagnostics suppressed.')))
      child.once('close',async code=>{
        if(code===0){resolve();return}
        const fixed=safeStop?stderr.split(/\r?\n/).find(line=>/^STOP: [A-Za-z0-9 .,;()/-]+$/.test(line))?.slice(0,240):null
        let saved=''
        if(testDiagnosticsDirectory) {
          // Enabled only for the offline fake-data test suite, never SSH,
          // password hashing, application responses or authenticated captures.
          try {
            await fs.mkdir(testDiagnosticsDirectory,{recursive:true})
            const file=path.join(testDiagnosticsDirectory,'bootstrap-tests-'+Date.now()+'.txt')
            await fs.writeFile(file,'OFFLINE TEST DIAGNOSTICS — FAKE DATABASE FIXTURES ONLY\n\n'+stdout+'\n'+stderr,
              {flag:'wx',mode:0o600})
            saved=' Test diagnostics: '+file
          } catch {saved=' Test diagnostics could not be saved.'}
        }
        reject(new Error(label+' failed; raw diagnostics suppressed.'+(fixed?' '+fixed:'')+saved))
      })
      timer=setTimeout(()=>{child.kill();reject(new Error(label+' timed out; state must be checked before retrying.'))},timeout)
    })
    await sent
    return {stdout,stderr}
  } finally {clearTimeout(timer);if(child.exitCode===null)child.kill()}
}

export async function protectPrivateDirectory() {
  ensure(process.platform==='win32','Use the cloud demo operator from Windows PowerShell.')
  let directory=root
  for(const part of path.relative(root,privateDirectory).split(path.sep)) {
    directory=path.join(directory,part)
    await fs.mkdir(directory,{mode:0o700}).catch(error=>{if(error.code!=='EEXIST')throw error})
    const info=await fs.lstat(directory)
    ensure(info.isDirectory()&&!info.isSymbolicLink()
      &&(await fs.realpath(directory)).toLowerCase()===directory.toLowerCase(),'Unmanaged private directory link refused.')
  }
  const identity=await run('whoami.exe',['/user','/fo','csv','/nh'],{label:'Windows account inspection'})
  const sid=identity.stdout.match(/S-1-5-21-\d+-\d+-\d+-\d+/)?.[0]
  ensure(sid,'Cannot identify the Windows account; no credentials written.')
  await run('icacls.exe',[privateDirectory,'/inheritance:r','/grant:r',`*${sid}:(OI)(CI)F`,'*S-1-5-18:(OI)(CI)F'],
    {label:'Private credential directory protection'})
}

export async function readPrivate(file) {
  ensure(path.dirname(file)===privateDirectory,'Private file is outside the designated directory.')
  const info=await fs.lstat(file)
  ensure(info.isFile()&&!info.isSymbolicLink()&&info.nlink===1&&info.size<100000,'Unexpected private file refused.')
  return JSON.parse(await fs.readFile(file,'utf8'))
}

export async function writePrivate(file,value,create=false) {
  ensure(path.dirname(file)===privateDirectory,'Private file is outside the designated directory.')
  if(!create)await readPrivate(file)
  await fs.writeFile(file,JSON.stringify(value,null,2)+'\n',{mode:0o600,flag:create?'wx':'w'})
}

export async function sshPython(source) {
  const key=path.join(os.homedir(),'Downloads/sahha-demo-vm_key.pem')
  await fs.access(key)
  const result=await run('ssh.exe',['-i',key,'-o','BatchMode=yes','-o','IdentitiesOnly=yes',
    '-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=10','-o','ServerAliveInterval=5',
    '-o','ServerAliveCountMax=2','azureuser@158.158.50.10','sudo -n /usr/bin/python3 -I -'],
    {input:source,timeout:90000,label:'Fixed-VM Auth bootstrap',safeStop:true})
  try{return JSON.parse(result.stdout.trim())}
  catch{throw new Error('Unexpected VM result; raw output suppressed.')}
}

export class CloudClient {
  constructor(context) {this.context=context;this.csrf=null}
  async request(route,method='GET',data,expected=[200]) {
    ensure(typeof route==='string'&&route.startsWith('/api/v1/')&&!/[\\\r\n#]/.test(route)
      &&!route.split(/[/?]/).includes('..')&&!/%2e|%2f|%5c/i.test(route),'Only fixed-origin Gateway API paths are allowed.')
    ensure(['GET','POST','PUT','DELETE'].includes(method),'Unsupported cloud demo method.')
    // Browser navigation and UI mutations share this context's cookie jar.
    // They may replace XSRF-TOKEN without updating this helper's cached value.
    // Obtain the current token immediately before every programmatic write.
    if(method!=='GET')await this.refreshCsrf()
    let response
    try {
      response=await this.context.request.fetch(origin+route,{method,
        ...(data===undefined?{}:{data}),headers:{Accept:'application/json',Origin:origin,
          ...(method==='GET'?{}:{'X-XSRF-TOKEN':this.csrf})},maxRedirects:0,timeout:20000})
    } catch {throw new Error('Cloud Gateway request unavailable; route '+route.split('?')[0]+'. Private diagnostics suppressed.')}
    try {
      if(!expected.includes(response.status())) {
        let diagnostic=''
        if(response.status()===403&&method!=='GET') {
          try {
            const cookies=(await this.context.cookies(origin)).filter(cookie=>cookie.name==='XSRF-TOKEN')
            const matches=cookies.length===1&&cookies[0].value===this.csrf
            diagnostic=` CSRF cookie/header match: ${cookies.length===1?matches:'unavailable'}.`
          } catch { /* Report the failure without exposing cookies or hiding it. */ }
        }
        const requestId=response.headers?.()['x-request-id']
        if(typeof requestId==='string'&&/^[0-9a-f-]{36}$/i.test(requestId))diagnostic+=' Request ID: '+requestId+'.'
        throw new Error(`Cloud Gateway ${method} ${route.split('?')[0]} returned HTTP ${response.status()}; response body suppressed.`+diagnostic)
      }
      if(response.status()===204)return null
      return await response.json()
    } finally {await response.dispose()}
  }
  async refreshCsrf() {
    const result=await this.request('/api/v1/auth/csrf')
    ensure(typeof result.token==='string'&&result.headerName==='X-XSRF-TOKEN','Unexpected cloud CSRF contract.')
    this.csrf=result.token
  }
  async login(account) {
    await this.refreshCsrf()
    const session=await this.request('/api/v1/auth/login','POST',
      {email:account.email,password:account.password,deviceName:'Synthetic cloud presentation'})
    await this.refreshCsrf()
    ensure(session.userId===account.id,'Cloud sign-in identity mismatch.')
    ensure(JSON.stringify(session.platformRoles)===JSON.stringify(account.key==='platform'?['PLATFORM_ADMIN']:[]),
      'Cloud account has unexpected platform authority.')
    return session
  }
  async select(id) {
    const session=await this.request('/api/v1/auth/active-organisation','POST',{organisationId:id})
    await this.refreshCsrf()
    ensure(session.activeOrganisationId===id,'Wrong cloud organisation context.')
    return session
  }
}
