import assert from 'node:assert/strict'
import {createRequire} from 'node:module'
import test from 'node:test'
import {verifyFinalClinicalRecord} from './clinical-workflow.mjs'

const id=n=>'00000000-0000-4000-8000-'+String(n).padStart(12,'0')
const scope={consultationId:id(1),appointmentId:id(2),registrationId:id(3),organisationId:id(4),doctorUserId:id(5)}
const record=()=>({id:scope.consultationId,...scope,patientRegistrationId:scope.registrationId,
  status:'FINALIZED',finalizedByUserId:scope.doctorUserId,finalizedAt:'2026-11-04T01:31:50Z',
  diagnoses:[{id:id(6),label:'Headache — synthetic case'}]})
const client=value=>({request:async route=>{
  assert.equal(route,'/api/v1/consultations/'+scope.consultationId+'/record')
  return value
}})

test('wrong record scope, author and draft state cannot satisfy finalisation',async()=>{
  const page={getByRole(){throw new Error('Invalid records must fail before UI checks')}}
  for(const field of ['appointmentId','patientRegistrationId','organisationId','doctorUserId','finalizedByUserId','status']) {
    const value=record();value[field]=field==='status'?'DRAFT':id(99)
    await assert.rejects(verifyFinalClinicalRecord(page,client(value),scope),/scope differs|not verified as finalised/)
  }
})

test('a missing or ambiguous final diagnosis is not selected arbitrarily',async()=>{
  const page={getByRole(){throw new Error('Invalid diagnosis lists must fail before UI checks')}}
  for(const diagnoses of [[],[...record().diagnoses,...record().diagnoses]])
    await assert.rejects(verifyFinalClinicalRecord(page,client({...record(),diagnoses}),scope),/not identified uniquely/)
})

test('real Chromium checks native fieldset inheritance and rejects decorative locks',{timeout:15000},async()=>{
  const require=createRequire(new URL('../../frontend/package.json',import.meta.url))
  const {chromium}=require('playwright-core')
  const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',timeout:5000})
  try {
    const page=await browser.newPage();page.setDefaultTimeout(3000)
    await page.setContent(`<title>NOT-SAHHA native lock fixture</title><h1>Final clinical record.</h1>
      <form class="clinical-record-form"><fieldset disabled><legend>Final source</legend>
      <textarea>Offline test content</textarea><select><option>Offline choice</option></select><button>Add entry</button></fieldset></form>`)
    assert.equal(await page.locator('fieldset').isDisabled(),false)
    assert.equal(await page.locator('textarea').isDisabled(),true)
    const checked=await verifyFinalClinicalRecord(page,client(record()),scope)
    assert.equal(checked.nativeControlsDisabled,true);assert.equal(checked.diagnosisId,id(6))
    await page.locator('fieldset').evaluate(element=>{element.disabled=false;element.setAttribute('aria-disabled','true')})
    await assert.rejects(verifyFinalClinicalRecord(page,client(record()),scope),/controls are not locked/)
    await page.locator('fieldset').evaluate(element=>{
      element.disabled=true;element.removeAttribute('aria-disabled')
      element.querySelector('legend').innerHTML='<input value="Editable legend exception">'
    })
    await assert.rejects(verifyFinalClinicalRecord(page,client(record()),scope),/controls are not locked/)
  } finally {await browser.close()}
})
