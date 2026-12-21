import {ensure} from './operator.mjs'

const uuid=/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/
export async function verifyFinalClinicalRecord(page,client,scope) {
  const record=await client.request(`/api/v1/consultations/${scope.consultationId}/record`)
  ensure(record.id===scope.consultationId&&record.appointmentId===scope.appointmentId
    &&record.patientRegistrationId===scope.registrationId&&record.organisationId===scope.organisationId
    &&record.doctorUserId===scope.doctorUserId,'The retained clinical record scope differs.')
  ensure(record.status==='FINALIZED'&&record.finalizedByUserId===scope.doctorUserId
    &&Number.isFinite(Date.parse(record.finalizedAt)),'The clinical source is not verified as finalised by its author.')
  ensure(Array.isArray(record.diagnoses),'The finalised diagnosis list is unavailable.')
  const diagnoses=record.diagnoses.filter(item=>item.label==='Headache — synthetic case')
  ensure(diagnoses.length===1&&uuid.test(diagnoses[0].id),'The finalised synthetic diagnosis was not identified uniquely.')
  await page.getByRole('heading',{name:'Final clinical record.',exact:true}).waitFor({timeout:15000})
  const locked=await page.locator('.clinical-record-form fieldset').evaluate(fieldset=>{
    const controls=Array.from(fieldset.querySelectorAll('input,textarea,select,button'))
    return fieldset.disabled&&controls.length>0&&controls.every(control=>control.matches(':disabled'))
  })
  ensure(locked,'Finalised clinical form controls are not locked.')
  ensure(await page.getByRole('button',{name:'Finalise consultation',exact:true}).count()===0,
    'A finalised source still exposes its finalisation action.')
  return {diagnosisId:diagnoses[0].id,finalizedAt:record.finalizedAt,
    finalizedByUserId:record.finalizedByUserId,nativeControlsDisabled:true}
}
