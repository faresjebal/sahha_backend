import test from 'node:test'
import assert from 'node:assert/strict'
import {randomUUID} from 'node:crypto'
import {readFile} from 'node:fs/promises'
import {main,acceptanceFailure,runAcceptanceStage,verifyAcceptanceCleanup} from './synthetic-acceptance.mjs'
import {validateJointState,jointHistoryRoute} from './synthetic/joint-treatment-gate.mjs'
const state=()=>({kind:'sahha-joint-treatment-v1',generation:randomUUID(),organisationId:randomUUID(),
  registrationId:randomUUID(),sourceConsultationId:randomUUID(),appointments:{}})

test('acceptance diagnostics retain safe HTTP evidence without private response details or identifiers',()=>{
  assert.deepEqual(acceptanceFailure(new Error(`Synthetic Gateway GET /api/v1/referrals/${randomUUID()} returned 403; response body suppressed`)),
    {kind:'GATEWAY_STATUS',method:'GET',route:'/api/v1/referrals/:id',status:403})
  assert.deepEqual(acceptanceFailure(new Error('Synthetic shared care refused: referral immutable content; retained resources are not replaced')),
    {kind:'ASSERTION',label:'referral immutable content'})
  assert.deepEqual(acceptanceFailure(new Error('private-token patient-payload')), {kind:'UNCLASSIFIED',detailsSuppressed:true})
})
test('a failed stage checkpoints its original failure before platform cleanup can replace the thrown error',async()=>{
  const report={status:'IN_PROGRESS',stages:[]},saved=[],failure=new Error('Synthetic shared care refused: referral immutable content; retained resources are not replaced')
  await assert.rejects(runAcceptanceStage(report,'shared-care',async()=>{throw failure},async()=>saved.push(structuredClone(report))),e=>e===failure)
  assert.equal(report.failedStage,'shared-care');assert.equal(report.stages.length,0)
  assert.equal(saved.at(-1).failure.label,'referral immutable content')
  await assert.rejects(verifyAcceptanceCleanup(report,async()=>saved.push(structuredClone(report)),async()=>{throw new Error('cleanup failed')}))
  assert.equal(report.cleanupVerified,false);assert.equal(report.failure.label,'referral immutable content')
  assert.equal(report.status,'FAILED')
})
test('successful stage evidence does not mark acceptance passed when shutdown verification fails',async()=>{
  const report={status:'IN_PROGRESS',stages:[]}
  await runAcceptanceStage(report,'example',async()=>({checks:2}),async()=>{})
  assert.equal(report.stages[0].checks,2)
  report.status='PASSED'
  await assert.rejects(verifyAcceptanceCleanup(report,async()=>{},async()=>{throw new Error('occupied port')}))
  assert.equal(report.status,'FAILED');assert.equal(report.cleanupVerified,false)
})
test('cleanup success is recorded without turning a failed journey into a pass',async()=>{
  const report={status:'FAILED',cleanupVerified:false}
  await verifyAcceptanceCleanup(report,async()=>{},async()=>{})
  assert.equal(report.cleanupVerified,true);assert.equal(report.status,'FAILED')
})
test('acceptance refuses reset, arbitrary commands and extra arguments before launch',async()=>{
  for(const args of [[],['reset'],['verify','--reset']])await assert.rejects(()=>main(args),/Use:/)
})
test('joint-treatment journal binds generation and excludes credentials',()=>{
  const s=state();assert.equal(validateJointState(s,s.generation),s)
  assert.throws(()=>validateJointState(s,randomUUID()))
  assert.throws(()=>validateJointState({...s,accessToken:'private'},s.generation))
})
test('joint-treatment history follows the actual Clinical page-size ceiling',async()=>{
  const id=randomUUID()
  assert.equal(jointHistoryRoute(id),'/api/v1/clinical/shared-care/'+id+'/consultations?size=50')
  assert.throws(()=>jointHistoryRoute('../foreign'))
  const source=await readFile(new URL('../clinical-service/src/main/java/com/sahha/clinical/service/consultationservice/SharedCareClinicalService.java',import.meta.url),'utf8')
  assert.match(source,/size > 50/)
})
test('joint-treatment closes its active grant before broad no-care recovery assertions',async()=>{
  const source=await readFile(new URL('./synthetic-acceptance.mjs',import.meta.url),'utf8')
  const joint=source.indexOf("await stage('both doctors new treatment")
  const care=source.indexOf("await stage('shared-care / expiry")
  assert.ok(joint>0 && care>joint)
})
test('joint-treatment journal refuses fabricated positive and final evidence',()=>{
  const s=state()
  for(const key of ['positiveAt','browserAt','revokedAt','browserRevokedAt','verifiedAt'])
    assert.throws(()=>validateJointState({...s,[key]:new Date().toISOString()},s.generation))
})
test('joint-treatment refuses foreign, partial or unrecognised appointment scope',()=>{
  const s=state()
  for(const appointments of [{doctorC:{}},{doctorA:{}},{doctorA:{appointmentId:randomUUID()}}])
    assert.throws(()=>validateJointState({...s,appointments},s.generation))
})
