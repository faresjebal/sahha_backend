import assert from 'node:assert/strict'
import {createRequire} from 'node:module'
import test from 'node:test'
import {linkedPatientRegistrations,patientCaptureStart,openPatientNotifications} from './patient-workflow.mjs'

function clientReturning(value) {
  return {async request(route,method,data,expected) {
    assert.equal(route,'/api/v1/patients/me/registrations')
    assert.equal(method,'GET');assert.equal(data,undefined)
    assert.deepEqual(expected,[200,404])
    return value
  }}
}

test('the precise missing-account-link response starts at the real linking page',async()=>{
  const client=clientReturning({status:404,type:'urn:sahha:problem:patient-account-link-not-found'})
  assert.deepEqual(await linkedPatientRegistrations(client),[])
  assert.deepEqual(await patientCaptureStart(client),{
    route:'/patient/appointments',kind:'AUTHENTICATED_ACCOUNT_LINKING_START',accountLinked:false,
  })
})

test('an existing linked registration keeps the normal patient overview',async()=>{
  const value=[{registrationId:'00000000-0000-4000-8000-000000000001',status:'ACTIVE'}]
  const client=clientReturning(value)
  assert.equal(await linkedPatientRegistrations(client),value)
  assert.deepEqual(await patientCaptureStart(client),{
    route:'/patient/overview',kind:'AUTHENTICATED_ROLE_HOME_ONLY',accountLinked:true,
  })
})

test('other failures cannot become a supposedly unlinked patient',async()=>{
  for(const value of [null,{},
    {status:404,type:'urn:sahha:problem:patient-registration-not-found'},
    {status:403,type:'urn:sahha:problem:patient-account-link-not-found'},
    {status:500,type:'urn:sahha:problem:patient-account-link-not-found'}])
    await assert.rejects(linkedPatientRegistrations(clientReturning(value)),/account-link state not established/)
  await assert.rejects(patientCaptureStart({request:async()=>{throw new Error('HTTP 403 denied')}}),/HTTP 403 denied/)
})

test('a denied notification read is not hidden by an otherwise usable panel',async()=>{
  const page={getByRole(){throw new Error('The panel must not be opened after a denied read')}}
  await assert.rejects(openPatientNotifications(page,{request:async()=>{throw new Error('HTTP 403 denied')}},
    '00000000-0000-4000-8000-000000000001'),/HTTP 403 denied/)
})

test('real Chromium opens the notification bell panel and verifies only a scoped inbox read',{timeout:15000},async()=>{
  const require=createRequire(new URL('../../frontend/package.json',import.meta.url))
  const {chromium}=require('playwright-core')
  const browser=await chromium.launch({headless:true,
    executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'})
  try {
    const page=await browser.newPage()
    await page.setContent(`<!doctype html><title>NOT-SAHHA notification control fixture</title>
      <h1>Offline notification control</h1>
      <button aria-label="Notifications, 2 unread" onclick="document.querySelector('section').hidden=false">Bell</button>
      <section hidden role="dialog" aria-label="Notifications"><div class="notification-list">Offline inbox fixture</div></section>`)
    const calls=[]
    const result=await openPatientNotifications(page,{request:async(...args)=>{
      calls.push(args)
      return {items:[],totalElements:0}
    }},'00000000-0000-4000-8000-000000000001')
    assert.deepEqual(calls,[['/api/v1/notifications/patient/registrations/00000000-0000-4000-8000-000000000001?page=0&size=20']])
    assert.deepEqual(result,{httpStatus:200,itemCount:0,deliveryDemonstrated:'INBOX_READ_ONLY'})
    assert.ok(await page.getByRole('dialog',{name:'Notifications'}).isVisible())
    await page.evaluate(()=>document.querySelector('.notification-list').innerHTML='<p role="alert">Offline service failure</p>')
    await assert.rejects(openPatientNotifications(page,{request:async()=>({items:[],totalElements:0})},
      '00000000-0000-4000-8000-000000000001'),/inbox reported an error/)
  } finally {await browser.close()}
})
