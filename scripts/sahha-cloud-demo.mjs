#!/usr/bin/env node
// User-launched setup and initial role screenshots, not the full eight-use-case capture.
import {createRequire} from 'node:module'
import {randomBytes} from 'node:crypto'
import fs from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import {fileURLToPath} from 'node:url'
import {CloudClient,credentialsFile,ensure,origin,privateDirectory,protectPrivateDirectory,
  readPrivate,releaseId,root,run,sshPython,writePrivate} from './cloud/operator.mjs'
import {patientCaptureStart} from './cloud/patient-workflow.mjs'

const require=createRequire(path.join(root,'frontend/package.json'))
export const actors=[
  ['platform','Nour','Mansour','/platform/overview'],
  ['organisationAdmin','Sana','Ben Ali','/hospital/admin/overview'],
  ['otherAdmin','Youssef','Karim','/hospital/admin/overview'],
  ['doctorA','Amine','Haddad','/doctor/overview'],
  ['doctorB','Leila','Ben Salem','/doctor/overview'],
  ['unrelatedDoctor','Omar','Nasser','/doctor/overview'],
  ['receptionist','Maya','Trabelsi','/reception/patients'],
  ['patient','Adam','Gharbi','/patient/overview'],
]
export function identity(index) {
  const [key,firstName,lastName,expectedHome]=actors[index]
  return {key,firstName,lastName,expectedHome,id:`c1000000-0000-4000-8000-${String(index+1).padStart(12,'0')}`,
    email:`cloud.${key.toLowerCase()}@sahha.example.test`}
}
export function validateCredentials(value) {
  ensure(value.schema==='sahha-cloud-capture-credentials-v1'&&value.origin===origin
    &&value.release_id===releaseId&&Array.isArray(value.accounts)&&value.accounts.length===actors.length,
    'Private cloud credentials have an unexpected target or structure.')
  value.accounts.forEach((account,index)=>{
    ensure(Object.entries(identity(index)).every(([key,expected])=>account[key]===expected)
      &&/^Cloud-Aa1![A-Za-z0-9_-]{32}$/.test(account.password),'Private synthetic identity differs; no credentials replaced.')
    ensure(account.bcrypt===undefined||/^\$2[ab]\$12\$[./A-Za-z0-9]{53}$/.test(account.bcrypt),
      'Unexpected saved synthetic password hash.')
  })
  return value
}
async function credentials() {
  await protectPrivateDirectory()
  let value
  try {value=validateCredentials(await readPrivate(credentialsFile))}
  catch(error) {
    if(error.code!=='ENOENT')throw error
    value={schema:'sahha-cloud-capture-credentials-v1',origin,release_id:releaseId,syntheticOnly:true,
      createdAt:new Date().toISOString(),accounts:actors.map((actor,index)=>({...identity(index),
        password:'Cloud-Aa1!'+randomBytes(24).toString('base64url')}))}
    await writePrivate(credentialsFile,value,true)
  }
  ensure(value.accounts.every(account=>account.bcrypt===undefined)||value.accounts.every(account=>account.bcrypt),
    'Incomplete private hashes require review; no remote operation performed.')
  if(!value.accounts[0].bcrypt) {
    const java='C:/Program Files/Java/jdk-21.0.12/bin/java.exe'
    const cache=path.join(os.homedir(),'.m2/repository/org/springframework')
    const jars=[path.join(cache,'security/spring-security-crypto/7.0.2/spring-security-crypto-7.0.2.jar'),
      path.join(cache,'spring-jcl/6.2.11/spring-jcl-6.2.11.jar')]
    await Promise.all([java,...jars].map(file=>fs.access(file)))
    const result=await run(java,['-Xmx128m','-cp',jars.join(path.delimiter),
      path.join(root,'scripts/cloud/HashCloudPasswords.java')],
      {input:value.accounts.map(account=>account.password).join('\n')+'\n',label:'Local BCrypt-12 hashing'})
    const hashes=result.stdout.trim().split(/\r?\n/)
    ensure(hashes.length===8&&hashes.every(hash=>/^\$2[ab]\$12\$[./A-Za-z0-9]{53}$/.test(hash)),
      'Unexpected local password hashing result.')
    value.accounts.forEach((account,index)=>{account.bcrypt=hashes[index]})
    await writePrivate(credentialsFile,value)
  }
  return validateCredentials(value)
}

const items=value=>{
  ensure(Array.isArray(value?.items)&&Number.isInteger(value.totalPages)&&value.totalPages<=1,
    'Unexpected paginated cloud response; no arbitrary record selected.')
  return value.items
}
const one=(values,predicate)=>{
  const found=values.filter(predicate)
  ensure(found.length<=1,'Ambiguous existing synthetic data; no arbitrary record changed.')
  return found[0]
}
export async function provision(clients,accounts,onProgress=()=>{}) {
  const byKey=Object.fromEntries(accounts.map(account=>[account.key,account]))
  const result={organisations:{},departments:{},memberships:{},checks:0}
  const check=(value,label)=>{ensure(value,'Cloud setup check failed: '+label);result.checks++}
  const platform=clients.platform
  for(const [label,adminKey,city] of [['A','organisationAdmin','Tunis'],['B','otherAdmin','Sousse']]) {
    const name=`Sahha Demo Clinic ${city}`
    const body={name,type:'CLINIC',contactEmail:`clinic-${label.toLowerCase()}@sahha.example.test`,
      phoneNumber:'+21670000000',address:'12 Demonstration Street',city,region:city,
      postalCode:label==='A'?'1000':'4000',countryCode:'TN',timeZone:'Africa/Tunis'}
    let org=one(items(await platform.request('/api/v1/platform/organisations?size=100')),item=>item.name===name)
    if(!org)org=await platform.request('/api/v1/platform/organisations','POST',body,[201])
    check(org.status==='ACTIVE'&&org.createdBy===byKey.platform.id&&org.contactEmail===body.contactEmail,'clinic provenance')
    result.organisations[label]=org.id
    let admin=one(items(await platform.request(`/api/v1/platform/organisations/${org.id}/administrators?size=100`)),
      item=>item.userId===byKey[adminKey].id)
    if(!admin)admin=await platform.request(`/api/v1/platform/organisations/${org.id}/administrators`,
      'POST',{email:byKey[adminKey].email},[201])
    check(admin.status==='ACTIVE'&&JSON.stringify(admin.roles)==='["ORGANIZATION_ADMIN"]','administrator authority')
    const selected=await clients[adminKey].select(org.id)
    check(JSON.stringify(selected.organisationRoles)==='["ORGANIZATION_ADMIN"]','administrator context')
    let department=one(items(await clients[adminKey].request('/api/v1/departments?size=100')),item=>item.code===`CLOUD_${label}`)
    if(!department)department=await clients[adminKey].request('/api/v1/departments','POST',
      {name:'General medicine',code:`CLOUD_${label}`,description:'Synthetic presentation clinic; no real patient data.'},[201])
    check(department.status==='ACTIVE'&&department.organisationId===org.id,'department scope')
    result.departments[label]=department.id
    const staff=label==='A'?[['doctorA','DOCTOR'],['doctorB','DOCTOR'],['unrelatedDoctor','DOCTOR'],['receptionist','RECEPTIONIST']]
      :[['doctorA','RECEPTIONIST'],['doctorB','DOCTOR']]
    for(const [key,role] of staff) {
      const api=clients[adminKey]
      let member=one(items(await api.request('/api/v1/staff?size=100')),item=>item.userId===byKey[key].id)
      if(!member) {
        let invitation=one(items(await api.request('/api/v1/staff-invitations?size=100')),
          item=>item.email===byKey[key].email&&item.role===role&&item.status==='PENDING')
        if(!invitation)invitation=await api.request('/api/v1/staff-invitations','POST',{email:byKey[key].email,role},[201])
        const accepted=await clients[key].request(`/api/v1/my/staff-invitations/${invitation.id}/accept`,
          'POST',{version:invitation.version})
        check(accepted.status==='ACCEPTED'&&accepted.organisationId===org.id,'invitation acceptance')
        member=one(items(await api.request('/api/v1/staff?size=100')),item=>item.userId===byKey[key].id)
      }
      check(member?.status==='ACTIVE'&&member.organisationId===org.id
        &&JSON.stringify(member.roles)===JSON.stringify([role]),`${key} exact membership`)
      result.memberships[`${label}:${key}`]=member.membershipId
      if(!member.departmentAssignments.some(item=>item.departmentId===department.id&&item.status==='ACTIVE'))
        await api.request(`/api/v1/staff/${member.membershipId}/department-assignments`,'POST',
          {departmentId:department.id,positionTitle:role==='DOCTOR'?'General practitioner':'Receptionist',
            primaryAssignment:true,startDate:new Date().toISOString().slice(0,10)},[201])
      const session=await clients[key].select(org.id)
      check(session.membershipId===member.membershipId&&JSON.stringify(session.organisationRoles)===JSON.stringify([role]),'staff context')
      if(role==='DOCTOR') {
        if(!member.doctorProfile)await clients[key].request('/api/v1/my/doctor-profile','PUT',
          {specialty:'General medicine',professionalTitle:'Doctor',licenceNumber:`CLOUD-DEMO-${key}-${label}`,
            registrationAuthority:'Synthetic training fixture; not verified',
            biography:'Fictional clinician for the Sahha internship demonstration.',version:null})
        const profile=await clients[key].request('/api/v1/my/doctor-profile')
        check(profile.membershipId===member.membershipId&&profile.organisationId===org.id,'doctor profile scope')
      } else {await clients[key].request('/api/v1/my/doctor-profile','GET',undefined,[403]);result.checks++}
      onProgress(`Verified ${key} membership in clinic ${label}.`)
    }
  }
  await clients.organisationAdmin.request('/api/v1/my/doctor-profile','GET',undefined,[403]);result.checks++
  await clients.receptionist.request('/api/v1/platform/organisations','GET',undefined,[403]);result.checks++
  await clients.organisationAdmin.request(`/api/v1/departments/${result.departments.B}`,'GET',undefined,[404]);result.checks++
  check((await clients.patient.request('/api/v1/organisations/memberships')).length===0,'patient has no staff authority')
  // Restore intended capture context after exercising separate organisation roles.
  for(const key of ['doctorA','doctorB','unrelatedDoctor','receptionist','organisationAdmin'])
    await clients[key].select(result.organisations.A)
  return result
}

async function signIn(page,client,account) {
  try {
    const response=await page.goto(origin+'/login',{waitUntil:'domcontentloaded',timeout:25000})
    ensure(response?.status()===200,'Login page unavailable.')
    await page.getByLabel('Email',{exact:true}).fill(account.email)
    await page.getByLabel('Password',{exact:true}).fill(account.password)
    const [login]=await Promise.all([
      page.waitForResponse(response=>response.url()===origin+'/api/v1/auth/login'&&response.request().method()==='POST',{timeout:20000}),
      page.getByRole('button',{name:'Enter workspace',exact:true}).click(),
    ])
    ensure(login.status()===200,'Login was refused.')
    const session=await login.json()
    ensure(session.userId===account.id&&JSON.stringify(session.platformRoles)===JSON.stringify(account.key==='platform'?['PLATFORM_ADMIN']:[]),
      'Unexpected authenticated identity.')
    await page.waitForURL(url=>url.origin===origin&&url.pathname!=='/login',{timeout:15000})
    await page.goto('about:blank')
    // Stop the application's background requests before retaining its token.
    await client.refreshCsrf()
  } catch {throw new Error(`Cloud browser sign-in failed for ${account.key}; private diagnostics suppressed. No password reset attempted.`)}
}

async function roleScreenshots(pages,clients,accounts,directory,views) {
  const {waitForWorkspace}=await import('./cloud/browser-actions.mjs')
  for(const key of ['platform','organisationAdmin','receptionist','doctorA','doctorB','unrelatedDoctor','patient']) {
    const account=accounts.find(item=>item.key===key),page=pages[key]
    const session=await clients[key].request('/api/v1/auth/session')
    ensure(session.userId===account.id,'Role screenshot session identity mismatch.')
    const view=key==='patient'?await patientCaptureStart(clients[key])
      :{route:account.expectedHome,kind:'AUTHENTICATED_ROLE_HOME_ONLY'}
    const response=await page.goto(origin+view.route,{waitUntil:'domcontentloaded',timeout:25000})
    ensure(response?.status()===200,'Role page did not load.')
    await waitForWorkspace(page)
    await page.evaluate(()=>Promise.race([document.fonts.ready,new Promise(resolve=>setTimeout(resolve,3000))]))
    ensure(page.url()===origin+view.route,'Role page redirected unexpectedly.')
    if(key==='patient'&&!view.accountLinked)
      await page.getByRole('heading',{name:'Connect your existing record.',exact:true}).waitFor({timeout:10000})
    if(await page.locator('[role="alert"]:visible').count()) {
      ensure(await page.locator('input[type="password"]').count()===0,'Refusing a sign-in error capture.')
      const diagnostic=`Role-${key}-ERROR.png`
      await page.screenshot({path:path.join(directory,diagnostic),fullPage:false})
      throw new Error(`Role ${key} at ${view.route} contains an error; diagnostic ${diagnostic} is not presentation evidence.`)
    }
    const file=`Role-${key}.png`
    await page.screenshot({path:path.join(directory,file),fullPage:false})
    views.push({key,file,url:page.url(),capturedAt:new Date().toISOString(),kind:view.kind,
      ...(key==='patient'?{accountLinked:view.accountLinked}:{})})
    console.log('Captured role home: '+key)
    await page.goto('about:blank')
  }
  return views
}

export async function main(args,onReady,{visible=false}={}) {
  ensure(process.platform==='win32'&&args.length===1&&args[0]==='prepare',
    'Use from Windows PowerShell: node scripts/sahha-cloud-demo.mjs prepare')
  console.log('Checking bootstrap atomicity and credential preservation in a disposable local PostgreSQL cluster...')
  await run('python',['-B',path.join(root,'scripts/test_azure_capture_accounts.py')],
    {timeout:180000,label:'Local bootstrap transaction safety checks',safeProgress:true,
      testDiagnosticsDirectory:path.join(root,'infrastructure/.state/cloud-media/bootstrap-diagnostics')})
  console.log('PASS: local PostgreSQL bootstrap safety checks; the disposable test server is stopped.')
  const value=await credentials()
  const payload={schema:'sahha-cloud-auth-bootstrap-v1',release_id:releaseId,
    accounts:value.accounts.map(({key,id,email,firstName,lastName,bcrypt})=>({key,id,email,firstName,lastName,bcrypt}))}
  const source=await fs.readFile(path.join(root,'scripts/azure_capture_accounts.py'),'utf8')
  console.log('Preparing eight synthetic identities on the verified demo release; passwords stay private.')
  const auth=await sshPython('BOOTSTRAP_PAYLOAD = __import__("json").loads('+JSON.stringify(JSON.stringify(payload))+')\n'+source)
  ensure(auth.schema==='sahha-cloud-auth-bootstrap-result-v1'&&auth.status==='SYNTHETIC_AUTH_READY'
    &&auth.release_id===releaseId&&[0,8].includes(auth.created)&&auth.existing_credentials_changed===false
    &&auth.rollback_preflight_passed===true,
    'Unexpected Auth bootstrap receipt.')
  await writePrivate(path.join(privateDirectory,'auth-bootstrap-receipt.json'),auth,true).catch(async error=>{
    if(error.code!=='EEXIST')throw error
    await writePrivate(path.join(privateDirectory,'auth-bootstrap-receipt.json'),auth)
  })
  console.log(`Auth ready: ${auth.synthetic_accounts} synthetic accounts; ${auth.created} created.`)
  const {chromium}=require('playwright-core')
  let browser
  const contexts={},clients={},pages={}
  const base=path.join(os.homedir(),'Desktop/Sahha-Presentations/Requirements-Revision/Cloud-Evidence')
  await fs.mkdir(base,{recursive:true})
  const directory=await fs.mkdtemp(path.join(base,'ROLE-SETUP-'))
  const receipt={schema:'sahha-cloud-demo-setup-v1',origin,release_id:releaseId,
    startedAt:new Date().toISOString(),status:'IN_PROGRESS',auth,fullWalkthrough:false,
    useCaseCapturesComplete:0,screenshots:[]}
  try {
    browser=await chromium.launch({headless:!visible,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',timeout:15000})
    for(const account of value.accounts) {
      const context=await browser.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1,
        locale:'en-GB',timezoneId:'Africa/Tunis'})
      contexts[account.key]=context
      clients[account.key]=new CloudClient(context)
      pages[account.key]=await context.newPage()
      await signIn(pages[account.key],clients[account.key],account)
      console.log('Verified browser sign-in: '+account.key)
    }
    receipt.organisationSetup=await provision(clients,value.accounts,message=>console.log(message))
    await writePrivate(path.join(privateDirectory,'dataset.json'),receipt.organisationSetup,true).catch(async error=>{
      if(error.code!=='EEXIST')throw error
      await writePrivate(path.join(privateDirectory,'dataset.json'),receipt.organisationSetup)
    })
    await roleScreenshots(pages,clients,value.accounts,directory,receipt.screenshots)
    receipt.status='DEMO_ACCOUNTS_AND_ROLE_HOMES_READY'
    if(onReady)await onReady({browser,contexts,clients,pages,accounts:value.accounts,
      dataset:receipt.organisationSetup,setupDirectory:directory})
  } catch(error) {
    receipt.status='FAILED_AFTER_AUTH_BOOTSTRAP'
    receipt.error=String(error.message).split('\n')[0].slice(0,350)
    process.exitCode=1
  } finally {
    for(const [key,context] of Object.entries(contexts)) {
      try {await clients[key].request('/api/v1/auth/logout','POST',undefined,[204])}
      catch { /* Discard local contexts even if the server is unavailable. */ }
      await context.close().catch(()=>{})
    }
    if(browser)await browser.close().catch(()=>{})
    receipt.finishedAt=new Date().toISOString()
    await fs.writeFile(path.join(directory,'demo-setup.json'),JSON.stringify(receipt,null,2)+'\n')
    console.log('Demo setup status: '+receipt.status)
    console.log('Output: '+directory)
    console.log('Private credentials: '+credentialsFile)
    console.log(onReady?'This setup receipt covers role homes; see the separate walkthrough receipt for recordings.':
      'Role-home screenshots only; all eight use-case recordings remain pending.')
    if(receipt.error)console.error(receipt.error)
  }
}

if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))
  main(process.argv.slice(2)).catch(error=>{console.error(error.message);process.exitCode=1})
