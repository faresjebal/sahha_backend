import fs from 'node:fs/promises'
import path from 'node:path'
import {createHash} from 'node:crypto'
import {ensure,origin,releaseId} from './operator.mjs'

const uuid=/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/
const interruptedReceiptHash='11a2c27193101af54d573ba5a3c16936dfd351cd7a616b1ceb64096ae5ca049d'
const day=86400000

export function verifyPatientAppointment(value,scope,startsAt) {
  ensure(value&&uuid.test(value.id)&&value.organisationId===scope.organisationId
    &&value.doctorUserId===scope.doctorUserId&&Number.isSafeInteger(value.version)&&value.version>=0
    &&['REQUESTED','CONFIRMED','REJECTED','RESCHEDULED','CANCELLED','CHECKED_IN','IN_PROGRESS','COMPLETED','NO_SHOW'].includes(value.status)
    &&Number.isFinite(Date.parse(value.startsAt))&&Date.parse(value.endsAt)>Date.parse(value.startsAt),
    'The self-service appointment projection differs from the intended scope.')
  if(value.patientRegistrationId!==undefined)
    ensure(value.patientRegistrationId===scope.registrationId,'The appointment registration differs.')
  if(startsAt)ensure(Date.parse(value.startsAt)===Date.parse(startsAt),'The appointment start differs from the submitted slot.')
  return value
}

export async function listOwnedPatientAppointments(client,scope,anchor) {
  const instant=Date.parse(anchor||scope.originalStartsAt)
  ensure(uuid.test(scope.registrationId)&&Number.isFinite(instant),'The patient booking read scope is invalid.')
  const query=new URLSearchParams({registrationId:scope.registrationId,
    from:new Date(instant-day).toISOString(),to:new Date(instant+8*day).toISOString()})
  const rows=await client.request('/api/v1/appointments/mine?'+query)
  ensure(Array.isArray(rows),'The patient-owned appointment list was not verified.')
  return rows
}

export async function verifyOwnedPatientAppointment(client,value,scope,startsAt) {
  verifyPatientAppointment(value,scope,startsAt)
  const rows=await listOwnedPatientAppointments(client,scope,value.startsAt)
  const found=rows.filter(item=>item.id===value.id)
  ensure(found.length===1,'The appointment is absent or ambiguous in the intended owned registration.')
  return verifyPatientAppointment(found[0],scope,startsAt||value.startsAt)
}

export async function loadInterruptedPatientBookingProof(evidenceBase) {
  const file=path.join(evidenceBase,'FULL-WALKTHROUGH-wObzt6','walkthrough.json')
  let info
  try{info=await fs.lstat(file)}catch(error){if(error.code==='ENOENT')return null;throw error}
  ensure(info.isFile()&&!info.isSymbolicLink()&&info.nlink===1&&info.size<500000,
    'The interrupted booking receipt is not an ordinary capture file.')
  ensure((await fs.realpath(file)).toLowerCase()===path.resolve(file).toLowerCase(),
    'The interrupted booking receipt resolves through an unexpected link.')
  const bytes=await fs.readFile(file)
  ensure(createHash('sha256').update(bytes).digest('hex')===interruptedReceiptHash,
    'The interrupted booking receipt changed; no new request was made.')
  const receipt=JSON.parse(bytes.toString('utf8'))
  ensure(receipt.schema==='sahha-cloud-walkthrough-v1'&&receipt.origin===origin
    &&receipt.release_id===releaseId&&receipt.syntheticOnly===true,'The interrupted booking capture target differs.')
  const step=receipt.chapters.find(item=>item.id==='UC-08')?.steps.find(item=>item.actor==='patient'
    &&item.status==='FAILED'&&item.error==='Wrong self-service patient scope.')
  const from=Date.parse(step?.startedAt),to=Date.parse(step?.finishedAt)
  ensure(Number.isFinite(from)&&to>=from&&to-from<=120000,'The interrupted booking capture window is invalid.')
  return {sourceReceipt:file,from:from-10000,to:to+10000}
}

export async function recoverPatientBooking(client,scope,{retainedId,retainedStartsAt,intent,proof}={}) {
  if(intent)ensure(uuid.test(intent.bookingRequestId)&&intent.patientRegistrationId===scope.registrationId
    &&intent.doctorUserId===scope.doctorUserId&&Number.isFinite(Date.parse(intent.startsAt)),
    'The retained patient booking intent differs; no duplicate was requested.')
  const rows=await listOwnedPatientAppointments(client,scope,retainedStartsAt||intent?.startsAt)
  if(retainedId) {
    const found=rows.filter(item=>item.id===retainedId)
    ensure(found.length===1,'The retained patient booking is not uniquely present in its owned registration.')
    return {appointment:verifyPatientAppointment(found[0],scope,retainedStartsAt||intent?.startsAt),mode:'RETAINED_CHECKPOINT'}
  }
  const candidates=rows.filter(item=>item.id!==scope.originalAppointmentId
    &&item.organisationId===scope.organisationId&&item.doctorUserId===scope.doctorUserId
    &&item.status==='REQUESTED')
  if(intent||proof) {
    const matched=candidates.filter(item=>intent?Date.parse(item.startsAt)===Date.parse(intent.startsAt)
      :Date.parse(item.bookedAt)>=proof.from&&Date.parse(item.bookedAt)<=proof.to)
    ensure(matched.length===1,'The interrupted patient request is absent or ambiguous; no duplicate was requested.')
    return {appointment:verifyPatientAppointment(matched[0],scope,intent?.startsAt),
      mode:intent?'RECOVERED_CAPTURED_INTENT':'RECOVERED_INTERRUPTED_CAPTURE',sourceReceipt:proof?.sourceReceipt}
  }
  ensure(candidates.length===0,'An uncheckpointed owned patient request already exists; no duplicate was requested.')
  return null
}
