import assert from 'node:assert/strict'
import fs from 'node:fs/promises'
import path from 'node:path'
import test from 'node:test'
import {root,origin} from './operator.mjs'
import {verifyPatientAppointment,verifyOwnedPatientAppointment,recoverPatientBooking,
  loadInterruptedPatientBookingProof} from './patient-booking.mjs'

const id=n=>'00000000-0000-4000-8000-'+String(n).padStart(12,'0')
const scope={organisationId:id(1),registrationId:id(2),doctorUserId:id(3),
  originalAppointmentId:id(4),originalStartsAt:'2026-11-05T08:00:00Z'}
const booking=()=>({id:id(5),organisationId:scope.organisationId,doctorUserId:scope.doctorUserId,
  startsAt:'2026-11-05T08:30:00Z',endsAt:'2026-11-05T09:00:00Z',bookedAt:'2026-11-04T01:32:59Z',status:'REQUESTED',version:0})
function client(rows) {
  const calls=[]
  return {calls,async request(route,method='GET',body) {
    const url=new URL(route,origin)
    assert.equal(url.pathname,'/api/v1/appointments/mine')
    assert.equal(url.searchParams.get('registrationId'),scope.registrationId)
    assert.equal(method,'GET');assert.equal(body,undefined)
    calls.push(route);return structuredClone(rows)
  }}
}

test('the actual patient projection needs no registration field; ownership uses the scoped list',async()=>{
  const value=booking();assert.equal(value.patientRegistrationId,undefined)
  const api=client([value])
  assert.deepEqual(await verifyOwnedPatientAppointment(api,value,scope,value.startsAt),value)
  assert.equal(api.calls.length,1)
  await assert.rejects(verifyOwnedPatientAppointment(client([]),value,scope),/absent or ambiguous/)
})

test('other registration, organisation, doctor and slot data remain failures',()=>{
  for(const field of ['patientRegistrationId','organisationId','doctorUserId']) {
    const value={...booking(),[field]:id(99)}
    assert.throws(()=>verifyPatientAppointment(value,scope),/projection differs|registration differs/)
  }
  assert.throws(()=>verifyPatientAppointment(booking(),scope,'2026-11-05T10:00:00Z'),/start differs/)
})

test('the known interrupted request is recovered by owned scope and recorded booking time',async()=>{
  const value=booking(),api=client([{...value,id:scope.originalAppointmentId,status:'COMPLETED'},value])
  const proof={from:Date.parse('2026-11-04T01:32:46Z'),to:Date.parse('2026-11-04T01:33:15Z'),sourceReceipt:'offline-reviewed-receipt'}
  const recovered=await recoverPatientBooking(api,scope,{proof})
  assert.equal(recovered.appointment.id,value.id);assert.equal(recovered.mode,'RECOVERED_INTERRUPTED_CAPTURE')
  assert.equal(api.calls.length,1)
})

test('missing and ambiguous interrupted requests never cause a duplicate write',async()=>{
  const proof={from:Date.parse('2026-11-04T01:32:46Z'),to:Date.parse('2026-11-04T01:33:15Z')}
  for(const rows of [[],[booking(),{...booking(),id:id(6)}]]) {
    const api=client(rows)
    await assert.rejects(recoverPatientBooking(api,scope,{proof}),/absent or ambiguous/)
    assert.equal(api.calls.length,1)
  }
})

test('a captured intent and a retained ID reconcile against real owned rows',async()=>{
  const value=booking(),intent={bookingRequestId:id(7),patientRegistrationId:scope.registrationId,
    doctorUserId:scope.doctorUserId,startsAt:value.startsAt}
  assert.equal((await recoverPatientBooking(client([value]),scope,{intent})).mode,'RECOVERED_CAPTURED_INTENT')
  assert.equal((await recoverPatientBooking(client([value]),scope,{retainedId:value.id,retainedStartsAt:value.startsAt})).mode,'RETAINED_CHECKPOINT')
  await assert.rejects(recoverPatientBooking(client([value]),scope,{intent:{...intent,doctorUserId:id(99)}}),/intent differs/)
})

test('fresh creation requires no existing uncheckpointed patient request',async()=>{
  assert.equal(await recoverPatientBooking(client([]),scope),null)
  await assert.rejects(recoverPatientBooking(client([booking()]),scope),/already exists/)
})

test('the interrupted-capture receipt is optional when absent and refused if tampered',async()=>{
  const base=path.join(root,'infrastructure/.state/cloud-media/patient-booking-tests')
  await fs.mkdir(base,{recursive:true})
  const directory=await fs.mkdtemp(path.join(base,'NOT-SAHHA-'))
  assert.equal(await loadInterruptedPatientBookingProof(directory),null)
  const prior=path.join(directory,'FULL-WALKTHROUGH-wObzt6');await fs.mkdir(prior)
  await fs.writeFile(path.join(prior,'walkthrough.json'),'{"schema":"NOT-APPLICATION-EVIDENCE"}\n')
  await assert.rejects(loadInterruptedPatientBookingProof(directory),/receipt changed/)
})
