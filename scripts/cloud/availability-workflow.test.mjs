import assert from 'node:assert/strict'
import {createRequire} from 'node:module'
import test from 'node:test'
import {availabilityTarget,availabilityDifferences,availabilityPlan,reviewOrPublishAvailability} from './availability-workflow.mjs'

const scope={organisationId:'00000000-0000-4000-8000-000000000001',
  doctorUserId:'00000000-0000-4000-8000-000000000002',doctorMembershipId:'00000000-0000-4000-8000-000000000003',
  locationLabel:'Tunis clinic — Dr Offline Fixture'}
const saved=()=>({...structuredClone(scope),...availabilityTarget(scope),
  id:'00000000-0000-4000-8000-000000000004',version:3})
function readClient(value) {
  const calls=[]
  return {calls,async request(route,method='GET',body) {
    calls.push({route,method})
    assert.equal(route,'/api/v1/availability/me');assert.equal(method,'GET');assert.equal(body,undefined)
    return structuredClone(value)
  }}
}

test('a matching published schedule is retained without a new write',async()=>{
  const client=readClient(saved())
  const plan=await availabilityPlan(client,scope)
  assert.equal(plan.mode,'REVIEW');assert.equal(plan.existing.version,3)
  assert.deepEqual(client.calls,[{route:'/api/v1/availability/me',method:'GET'}])
})

test('only the precise missing-availability response permits a creation plan',async()=>{
  assert.equal((await availabilityPlan(readClient({status:404,type:'urn:sahha:problem:availability-not-found'}),scope)).mode,'CREATE')
  await assert.rejects(availabilityPlan(readClient({status:404,type:'urn:sahha:problem:other-not-found'}),scope),/Unexpected availability not-found/)
  await assert.rejects(availabilityPlan({request:async()=>{throw new Error('HTTP 403 denied')}},scope),/HTTP 403 denied/)
})

test('changed booking rules, windows and exceptions are never silently replaced',async()=>{
  for(const change of ['minimumLeadTimeMinutes','weeklyWindows','breaks','timeOff']) {
    const value=saved()
    if(change==='minimumLeadTimeMinutes')value.minimumLeadTimeMinutes=1440
    if(change==='weeklyWindows')value.weeklyWindows[0].endTime='12:00'
    if(change==='breaks')value.breaks=[{dayOfWeek:'MONDAY',startTime:'12:00',endTime:'13:00'}]
    if(change==='timeOff')value.timeOff=[{date:'2030-01-01',reason:'Retained absence'}]
    const client=readClient(value)
    await assert.rejects(availabilityPlan(client,scope),new RegExp('differs in '+change))
    assert.equal(client.calls.length,1)
  }
})

test('wrong organisation, doctor, membership and invalid version cannot be retained',async()=>{
  for(const change of ['organisationId','doctorUserId','doctorMembershipId','version']) {
    const value=saved();value[change]=change==='version'?-1:'00000000-0000-4000-8000-000000000099'
    await assert.rejects(availabilityPlan(readClient(value),scope),/identity, organisation or version differs/)
  }
})

test('window order and zero seconds are equivalent but a real time change is detected',()=>{
  const value=saved(),target=availabilityTarget(scope)
  value.weeklyWindows.reverse().forEach(window=>{window.startTime+=':00';window.endTime+=':00'})
  assert.deepEqual(availabilityDifferences(value,target),[])
  value.weeklyWindows[0].startTime='09:00:01'
  assert.deepEqual(availabilityDifferences(value,target),['weeklyWindows'])
})

test('real Chromium reviews matching controls without clicking Publish schedule',{timeout:15000},async()=>{
  const require=createRequire(new URL('../../frontend/package.json',import.meta.url))
  const {chromium}=require('playwright-core')
  const browser=await chromium.launch({headless:true,
    executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',timeout:5000})
  try {
    const page=await browser.newPage()
    page.setDefaultTimeout(3000)
    await page.setContent(`<!doctype html><title>NOT-SAHHA availability review fixture</title>
      <h1>Offline published schedule</h1>
      <label>Consultation location<input value="${scope.locationLabel}"></label>
      <label>Time zone<input value="Africa/Tunis"></label>
      <label>Appointment length<select><option value="30">30 minutes</option></select></label>
      <label>Minimum lead time<select><option value="0">No minimum</option></select></label>
      <label>Booking horizon<select><option value="60">60 days</option></select></label>
      ${['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'].map(day=>`
        <button role="switch" aria-label="${day} availability" aria-checked="true">${day}</button>
        <label>${day} start time<input type="time" value="09:00"></label>
        <label>${day} end time<input type="time" value="17:00"></label>`).join('')}
      <button onclick="window.publishClicks=(window.publishClicks||0)+1">Publish schedule</button>`)
    const client=readClient(saved())
    const result=await reviewOrPublishAvailability(page,client,scope)
    assert.equal(result.mode,'RETAINED_PUBLISHED_CONFIGURATION')
    assert.equal(result.version,3);assert.equal(result.publishedStateVerified,true)
    assert.equal(await page.evaluate(()=>window.publishClicks||0),0)
    assert.equal(client.calls.length,2)
    await page.getByLabel('Consultation location').fill('Unexpected UI room')
    await assert.rejects(reviewOrPublishAvailability(page,client,scope),/visible availability form differs/)
    assert.equal(await page.evaluate(()=>window.publishClicks||0),0)
  } finally {await browser.close()}
})
