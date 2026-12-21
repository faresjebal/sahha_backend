// Real browser actions on the deployed V1. Synthetic data only; no intercepted APIs.
import fs from 'node:fs/promises'
import path from 'node:path'
import {origin,releaseId,ensure,privateDirectory,readPrivate,writePrivate} from './operator.mjs'
import {captureAction,checksum,pause} from './recorder.mjs'
import {named,combobox,mutation,waitForWorkspace} from './browser-actions.mjs'
import {linkedPatientRegistrations,openPatientNotifications} from './patient-workflow.mjs'
import {reviewOrPublishAvailability} from './availability-workflow.mjs'
import {verifyFinalClinicalRecord} from './clinical-workflow.mjs'
import {loadInterruptedPatientBookingProof,recoverPatientBooking,verifyPatientAppointment,
  verifyOwnedPatientAppointment} from './patient-booking.mjs'

const uuid=/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/
const localTime=(offset=0)=>new Date(Date.now()+offset+3600000).toISOString().slice(0,16)
const dateAfter=days=>new Date(Date.now()+days*86400000).toISOString().slice(0,10)
const patient={firstName:'Adam',lastName:'Gharbi',dateOfBirth:'1990-01-15',phoneNumber:'+21670000881'}
async function type(locator,value) {
  await locator.scrollIntoViewIfNeeded()
  if(['date','time','datetime-local','number'].includes(await locator.getAttribute('type'))) {
    await locator.fill(value);return
  }
  await locator.fill('')
  await locator.pressSequentially(value,{delay:18})
}
async function fillFields(page,values) {
  for(const [name,value] of Object.entries(values))await type(named(page,name),value)
}
async function navigate(page,route) {
  ensure(route.startsWith('/')&&!route.startsWith('//')&&!/[\\\r\n]/.test(route),'Unexpected workflow UI path.')
  const response=await page.goto(origin+route,{waitUntil:'domcontentloaded',timeout:25000})
  await page.bringToFront()
  ensure(response?.status()===200,'Workflow page unavailable.')
  await waitForWorkspace(page)
  ensure(new URL(page.url()).origin===origin&&!['/login','/forbidden','/organisations/select'].includes(new URL(page.url()).pathname),
    'Workflow did not reach the authorised role workspace.')
  await page.evaluate(()=>Promise.race([document.fonts.ready,new Promise(resolve=>setTimeout(resolve,2000))]))
  await pause(700)
}
function syntheticPdf() {
  const stream='BT /F1 13 Tf 35 90 Td (Sahha internship - synthetic document only.) Tj 0 -25 Td (Fictional patient: Adam Gharbi. No real medical data.) Tj ET\n'
  const objects=['<< /Type /Catalog /Pages 2 0 R >>','<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
    '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 520 160] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
    '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',`<< /Length ${Buffer.byteLength(stream)} >>\nstream\n${stream}endstream`]
  let text='%PDF-1.4\n';const offsets=[]
  objects.forEach((object,index)=>{offsets.push(Buffer.byteLength(text));text+=`${index+1} 0 obj\n${object}\nendobj\n`})
  const start=Buffer.byteLength(text)
  text+='xref\n0 6\n0000000000 65535 f \n'+offsets.map(offset=>String(offset).padStart(10,'0')+' 00000 n \n').join('')
  return Buffer.from(text+`trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${start}\n%%EOF\n`)
}

export async function recordWorkflows(runtime,directory,receipt,checkpoint) {
  const {pages,clients,accounts,dataset}=runtime
  const byKey=Object.fromEntries(accounts.map(account=>[account.key,account]))
  const stateFile=path.join(privateDirectory,'walkthrough-state.json')
  const recoveryFile=path.join(privateDirectory,'capture-recovery.json')
  let state
  try{state=await readPrivate(stateFile)}catch(error){
    if(error.code!=='ENOENT')throw error
    state={schema:'sahha-cloud-workflow-state-v1',release_id:releaseId,organisationId:dataset.organisations.A}
    await writePrivate(stateFile,state,true)
  }
  ensure(state.schema==='sahha-cloud-workflow-state-v1'&&state.release_id===releaseId
    &&state.organisationId===dataset.organisations.A,'Retained workflow scope differs; nothing replaced.')
  for(const key of ['registrationId','patientId','appointmentId','consultationId','conversationId','referralId','fileId','patientBookingId'])
    ensure(state[key]===undefined||uuid.test(state[key]),'Invalid retained workflow identifier.')
  const save=()=>writePrivate(stateFile,state)
  let recovery
  try{recovery=await readPrivate(recoveryFile)}catch(error){
    if(error.code!=='ENOENT')throw error
    recovery={schema:'sahha-cloud-capture-recovery-v1',release_id:releaseId,organisationId:state.organisationId,chapters:{}}
    await writePrivate(recoveryFile,recovery,true)
  }
  ensure(recovery.schema==='sahha-cloud-capture-recovery-v1'&&recovery.release_id===releaseId
    &&recovery.organisationId===state.organisationId,'Retained capture recovery scope differs.')
  let sequence=0,current
  async function step(actor,label,route,action,minimumSeconds=6) {
    const page=pages[actor]
    await navigate(page,route)
    const stem=`${current.id}-${String(++sequence).padStart(2,'0')}-${actor}`
    const video=path.join(directory,'segments',stem+'.mp4')
    const entry={actor,label,video:'segments/'+stem+'.mp4',status:'RECORDING',startedAt:new Date().toISOString()}
    current.steps.push(entry);await checkpoint()
    console.log(`Recording ${current.id}: ${actor} — ${label}`)
    let recorded
    try{recorded=await captureAction(page,video,action,{minimumSeconds})}
    catch(error) {
      entry.status='CAPTURE_FAILED';entry.error=String(error.message).split('\n')[0].slice(0,250)
      entry.finishedAt=new Date().toISOString();await checkpoint();throw error
    }
    entry.videoInfo=recorded.info;entry.sha256=recorded.sha256
    entry.status=recorded.error?'FAILED':'RECORDED'
    if(!recorded.error) {
      ensure(await page.locator('input[type="password"]').count()===0,'Refusing a sign-in screenshot.')
      const image='screenshots/'+stem+'.png'
      await page.screenshot({path:path.join(directory,image),fullPage:false})
      entry.screenshot=image;entry.screenshotSha256=await checksum(path.join(directory,image))
    } else entry.error=String(recorded.error.message).split('\n')[0].slice(0,250)
    entry.finishedAt=new Date().toISOString();await checkpoint()
    if(recorded.error)throw recorded.error
    return recorded.result
  }
  async function chapter(id,title,action) {
    const retained=recovery.chapters[id]
    if(retained) {
      ensure(['VERIFIED','OBSERVED_WITH_LIMITATION'].includes(retained.chapter.status)
        &&retained.chapter.id===id&&retained.chapter.steps.every(step=>step.status==='RECORDED'),
        'Retained capture is incomplete; do not substitute it for observed success.')
      const prior=path.resolve(retained.directory)
      ensure(path.dirname(prior)===path.dirname(directory)&&path.basename(prior).startsWith('FULL-WALKTHROUGH-'),
        'Retained media must belong to an earlier cloud walkthrough directory.')
      for(const step of retained.chapter.steps) {
        for(const [name,hash] of [[step.video,step.sha256],[step.screenshot,step.screenshotSha256]]) {
          const source=path.resolve(prior,name),target=path.resolve(directory,name)
          ensure(source.startsWith(prior+path.sep)&&target.startsWith(directory+path.sep)
            &&/^[a-f0-9]{64}$/.test(hash),'Unexpected retained media path or checksum.')
          ensure(await checksum(source)===hash,'Retained media changed; review it before resuming.')
          await fs.copyFile(source,target,fs.constants.COPYFILE_EXCL)
        }
      }
      current=structuredClone(retained.chapter)
      current.reusedFrom={directory:prior,originalCaptureTimesRetained:true}
      receipt.chapters.push(current);await checkpoint()
      console.log('Reused verified '+id+' footage; original timestamps retained.')
      return
    }
    current={id,title,status:'IN_PROGRESS',steps:[]};receipt.chapters.push(current);await checkpoint()
    try {
      const result=await action()
      current.status=result?.limitation?'OBSERVED_WITH_LIMITATION':'VERIFIED'
      if(result?.limitation)current.limitation=result.limitation
      recovery.chapters[id]={directory,chapter:structuredClone(current)}
      await writePrivate(recoveryFile,recovery)
    } catch(error) {
      current.status='FAILED';current.error=String(error.message).split('\n')[0].slice(0,300)
      console.error(id+': '+current.error)
    }
    await checkpoint()
  }
  async function appointmentAction(actor,command,expectedStatus) {
    const before=await clients[actor].request('/api/v1/appointments/'+state.appointmentId)
    if(before.status===expectedStatus||['IN_PROGRESS','COMPLETED'].includes(before.status)&&['confirm','check-in'].includes(command))return before
    const page=pages[actor]
    const row=page.locator('.appointment-lifecycle-table article').filter({hasText:state.appointmentId.slice(0,8)})
    await row.getByRole('button',{name:'Manage',exact:true}).click()
    await combobox(page,'Allowed action').selectOption(command)
    // The active action label is read from the actual option, avoiding a second label map.
    const option=await combobox(page,'Allowed action').locator('option:checked').textContent()
    const changed=await mutation(page,`/api/v1/appointments/${state.appointmentId}/${command}`,'POST',
      ()=>page.getByRole('dialog').getByRole('button',{name:option.trim(),exact:true}).click())
    ensure(changed.status===expectedStatus,'Unexpected appointment transition result.')
    if(command==='start')await page.waitForURL(url=>/^\/doctor\/clinical\/[a-f0-9-]+$/.test(url.pathname),{timeout:15000})
    await pause(600)
    return changed
  }

  await chapter('UC-01','Organisation and staff',async()=>{
    await step('platform','Review the active clinic and its administrator','/platform/organizations',async()=>{
      await pages.platform.getByRole('button',{name:/Sahha Demo Clinic Tunis/}).click()
      await pages.platform.getByRole('heading',{name:'Sahha Demo Clinic Tunis',exact:true}).waitFor()
      await pause(1400)
    })
    await step('organisationAdmin','Create or inspect an outpatient department','/hospital/admin/departments',async()=>{
      const list=await clients.organisationAdmin.request('/api/v1/departments?size=100')
      const found=list.items.filter(item=>item.code==='DEMO_PRESENTATION')
      ensure(found.length<=1,'Ambiguous presentation department.')
      if(!found.length) {
        const page=pages.organisationAdmin
        await page.getByRole('button',{name:'Add department',exact:true}).first().click()
        const form=page.getByRole('dialog',{name:'Create a department',exact:true})
        await fillFields(form,{name:'Outpatient care',code:'DEMO_PRESENTATION',description:'Synthetic clinic department for the internship walkthrough.'})
        const created=await mutation(page,'/api/v1/departments','POST',()=>form.getByRole('button',{name:'Create department',exact:true}).click())
        ensure(created.organisationId===state.organisationId,'Department belongs to another clinic.')
      }
      await pause(1400)
    })
    await step('organisationAdmin','Inspect doctors, reception and organisation scope','/hospital/admin/staffing',async()=>{
      await pages.organisationAdmin.getByText('Amine Haddad',{exact:true}).first().waitFor()
      await pause(1500)
    })
  })

  await chapter('UC-02','Availability, patient registration, booking and arrival',async()=>{
    for(const actor of ['doctorA','doctorB'])await step(actor,'Review or publish consultation availability','/doctor/availability',async()=>{
      const page=pages[actor]
      const decision=await reviewOrPublishAvailability(page,clients[actor],{
        organisationId:state.organisationId,doctorUserId:byKey[actor].id,
        doctorMembershipId:dataset.memberships['A:'+actor],
        locationLabel:`Tunis clinic — Dr ${byKey[actor].firstName} ${byKey[actor].lastName}`})
      ;(current.availabilityDecisions??=[]).push({actor,...decision})
      console.log('Verified availability: '+actor+' — '+decision.mode)
      await page.getByRole('heading',{level:1}).scrollIntoViewIfNeeded()
      await pause(1000)
    })
    await step('receptionist','Register the synthetic patient after duplicate checks','/reception/patients',async()=>{
      const found=await clients.receptionist.request('/api/v1/patients?query='+encodeURIComponent(byKey.patient.email)+'&size=100')
      ensure(found.items.length<=1,'Ambiguous synthetic patient registration.')
      let record=found.items[0]
      const page=pages.receptionist
      if(!record) {
        await page.getByRole('button',{name:'Register patient',exact:true}).first().click()
        const form=page.getByRole('dialog',{name:'New patient registration',exact:true})
        await fillFields(form,{firstName:patient.firstName,lastName:patient.lastName,dateOfBirth:patient.dateOfBirth,
          phoneNumber:patient.phoneNumber,email:byKey.patient.email,address:'24 Demonstration Street',city:'Tunis',countryCode:'TN'})
        await named(form,'sex').selectOption('MALE')
        await named(form,'identifierType').selectOption('NONE')
        await named(form,'privacyNoticeAcknowledged').check()
        record=await mutation(page,'/api/v1/patients','POST',()=>form.getByRole('button',{name:'Check and register',exact:true}).click())
      } else {
        record=await clients.receptionist.request('/api/v1/patients/'+record.registrationId)
        await page.getByLabel('Search patients',{exact:true}).fill(byKey.patient.email)
        await page.getByRole('button',{name:'Search directory',exact:true}).click()
        await page.getByRole('button').filter({hasText:'Adam Gharbi'}).first().click()
      }
      ensure(record.organisationId===state.organisationId&&record.email===byKey.patient.email,'Wrong patient registration.')
      state.registrationId=record.registrationId;state.patientId=record.patientId;state.medicalRecordNumber=record.medicalRecordNumber;await save()
      await pause(1300)
    })
    await step('receptionist','Request a published slot for that patient','/reception/appointments',async()=>{
      if(state.appointmentId)return
      const page=pages.receptionist
      await combobox(page,'Doctor schedule').selectOption(byKey.doctorA.id)
      await page.getByLabel('From',{exact:true}).fill(dateAfter(1))
      await page.getByLabel('To',{exact:true}).fill(dateAfter(3))
      const slot=page.locator('.slot-results > button').first()
      await slot.waitFor({timeout:15000});await slot.click()
      await combobox(page,'Active patient registration').selectOption(state.registrationId)
      const booked=await mutation(page,'/api/v1/appointments','POST',()=>page.getByRole('button',{name:'Request appointment',exact:true}).click())
      ensure(booked.patientRegistrationId===state.registrationId&&booked.doctorUserId===byKey.doctorA.id,'Wrong appointment scope.')
      state.appointmentId=booked.id;state.startsAt=booked.startsAt;await save()
      await pause(1000)
    })
    await step('doctorA','Confirm the appointment request','/doctor/appointments',()=>appointmentAction('doctorA','confirm','CONFIRMED'))
    await step('receptionist','Check the patient in and show the waiting list','/reception/appointments',async()=>{
      await appointmentAction('receptionist','check-in','CHECKED_IN')
      await pages.receptionist.getByRole('heading',{name:'Waiting patients',exact:true}).scrollIntoViewIfNeeded()
      await pause(1300)
    })
  })

  await chapter('UC-03','Consultation and immutable finalisation',async()=>{
    ensure(state.appointmentId,'Appointment capture must succeed before consultation.')
    const retained=Boolean(state.consultationId)
    await step('doctorA',retained?'Review the retained consultation source':'Start care from the checked-in appointment',
      retained?'/doctor/clinical/'+state.consultationId:'/doctor/appointments',async()=>{
      const appointment=await clients.doctorA.request('/api/v1/appointments/'+state.appointmentId)
      if(appointment.status==='CHECKED_IN')await appointmentAction('doctorA','start','IN_PROGRESS')
      if(!state.consultationId) {
        const page=pages.doctorA
        // Start may already have opened and created the consultation through the UI.
        const url=new URL(page.url()).pathname.match(/^\/doctor\/clinical\/([a-f0-9-]+)$/)
        if(url)state.consultationId=url[1]
        else {
          const row=page.locator('.appointment-lifecycle-table article').filter({hasText:state.appointmentId.slice(0,8)})
          const created=await mutation(page,'/api/v1/consultations','POST',()=>row.getByRole('button',{name:'Open consultation',exact:true}).click())
          state.consultationId=created.id
        }
        ensure(uuid.test(state.consultationId),'Missing consultation identifier.');await save()
      }
    })
    await step('doctorA','Record or review a finalised consultation','/doctor/clinical/'+state.consultationId,async()=>{
      const record=await clients.doctorA.request('/api/v1/consultations/'+state.consultationId+'/record')
      ensure(record.appointmentId===state.appointmentId&&record.doctorUserId===byKey.doctorA.id,'Wrong clinical record.')
      const page=pages.doctorA
      if(record.status==='DRAFT') {
        await fillFields(page,{reasonForConsultation:'Headache follow-up — fictional training patient.',
          clinicalAssessment:'Synthetic outpatient encounter used to demonstrate structured clinical documentation.',
          treatmentPlan:'Demonstration plan: document findings and arrange a follow-up review.',
          followUpInstructions:'Return for the scheduled fictional follow-up. No real medical advice is represented.',
          additionalNotes:'Synthetic internship data only.'})
        if(!record.symptoms.length)await page.getByRole('button',{name:'Add symptom',exact:true}).click()
        await fillFields(page,{'symptoms.0.name':'Headache','symptoms.0.onsetDescription':'Two days'})
        await named(page,'symptoms.0.severity').selectOption('MILD')
        if(!record.history.length)await page.getByRole('button',{name:'Add history item',exact:true}).click()
        await named(page,'history.0.category').selectOption('ALLERGY')
        await fillFields(page,{'history.0.description':'No known allergies — fictional training fixture.',
          'vitalSigns.measuredAt':localTime(),'vitalSigns.temperatureCelsius':'36.7',
          'vitalSigns.systolicBloodPressure':'120','vitalSigns.diastolicBloodPressure':'80','vitalSigns.heartRateBpm':'72'})
        if(!record.examinationFindings.length)await page.getByRole('button',{name:'Add finding',exact:true}).click()
        await fillFields(page,{'examinationFindings.0.bodySystem':'General','examinationFindings.0.finding':'Fictional demonstration finding recorded.'})
        if(!record.diagnoses.length)await page.getByRole('button',{name:'Add diagnosis',exact:true}).click()
        await fillFields(page,{'diagnoses.0.label':'Headache — synthetic case'})
        await named(page,'diagnoses.0.status').selectOption('SUSPECTED')
        if(!record.medications.length)await page.getByRole('button',{name:'Add medication',exact:true}).click()
        await named(page,'medications.0.kind').selectOption('CURRENT')
        await fillFields(page,{'medications.0.name':'Synthetic training medication entry',
          'medications.0.specialInstructions':'Fictional entry for software demonstration; no real prescription.'})
        await page.getByRole('button',{name:'Finalise consultation',exact:true}).scrollIntoViewIfNeeded()
        const final=await mutation(page,`/api/v1/consultations/${state.consultationId}/finalize`,'POST',
          ()=>page.getByRole('button',{name:'Finalise consultation',exact:true}).click())
        ensure(final.status==='FINALIZED'&&final.finalizedByUserId===byKey.doctorA.id,'Consultation did not finalise.')
      }
      await page.getByRole('heading',{name:'Final clinical record.',exact:true}).scrollIntoViewIfNeeded()
      const confirmed=await verifyFinalClinicalRecord(page,clients.doctorA,{consultationId:state.consultationId,
        appointmentId:state.appointmentId,registrationId:state.registrationId,
        organisationId:state.organisationId,doctorUserId:byKey.doctorA.id})
      current.finalizationVerification={...confirmed,mode:record.status==='FINALIZED'?'RETAINED_FINALIZED_SOURCE':'FINALIZED_THROUGH_UI'}
      state.diagnosisId=confirmed.diagnosisId;state.finalised=true;await save()
      await pause(1500)
    },12)
  })

  await chapter('UC-04','Private medical document and actual security scan state',async()=>{
    ensure(state.consultationId,'Consultation must exist before a medical upload.')
    let limitation
    await step('doctorA','Upload a synthetic PDF and inspect download authorisation','/doctor/clinical/'+state.consultationId,async()=>{
      const page=pages.doctorA
      await page.getByRole('heading',{name:'Medical documents',exact:true}).scrollIntoViewIfNeeded()
      const existing=await clients.doctorA.request('/api/v1/files?consultationId='+state.consultationId)
      const files=Array.isArray(existing)?existing:existing.content||existing.items
      ensure(Array.isArray(files),'Unexpected medical document list.')
      let file=files.find(item=>item.originalFilename==='sahha-synthetic-demonstration.pdf')
      if(!file) {
        await page.locator('.clinical-upload input[type="file"]').setInputFiles({name:'sahha-synthetic-demonstration.pdf',mimeType:'application/pdf',buffer:syntheticPdf()})
        await page.getByRole('button',{name:'Upload securely',exact:true}).click()
        await page.getByText('The file is stored privately and is awaiting its scan decision.',{exact:true}).waitFor({timeout:20000})
        await page.locator('.clinical-file-list article').filter({hasText:'sahha-synthetic-demonstration.pdf'}).waitFor({timeout:20000})
        const latest=await clients.doctorA.request('/api/v1/files?consultationId='+state.consultationId)
        file=(Array.isArray(latest)?latest:latest.content||latest.items).find(item=>item.originalFilename==='sahha-synthetic-demonstration.pdf')
      }
      ensure(file?.uploadStatus==='STORED','Synthetic file bytes were not stored.')
      state.fileId=file.fileId;await save()
      if(file.downloadAvailable&&file.scanStatus==='CLEAN') {
        const [download]=await Promise.all([page.waitForEvent('download',{timeout:15000}),
          page.locator('.clinical-file-list article').filter({hasText:file.originalFilename}).getByRole('button',{name:'Download',exact:true}).click()])
        ensure(await download.failure()===null,'Authorised medical document download failed.')
      } else {
        ensure(await page.locator('.clinical-file-list article').filter({hasText:file.originalFilename}).getByRole('button',{name:'Download',exact:true}).isDisabled(),
          'File download must remain unavailable before clean authorisation.')
        limitation=`Stored document scan status ${file.scanStatus}; downloadAvailable=${file.downloadAvailable}. A production scan completion was not demonstrated.`
      }
      await pause(1800)
    })
    return {limitation}
  })

  await chapter('UC-05','Doctor-to-doctor contextual messaging',async()=>{
    ensure(state.finalised,'A finalised source is required for patient-context messaging.')
    await step('doctorA','Start a private conversation and send a message','/doctor/messages',async()=>{
      const page=pages.doctorA
      if(!state.conversationId) {
        await page.getByRole('button',{name:'New conversation',exact:true}).click()
        await named(page,'recipientUserId').selectOption(byKey.doctorB.id)
        await type(named(page,'subject'),'Follow-up discussion — Adam Gharbi')
        await combobox(page,'Patient context').selectOption('finalised')
        await combobox(page,'Finalised consultation').selectOption(state.consultationId)
        const created=await mutation(page,'/api/v1/conversations','POST',()=>page.getByRole('button',{name:'Create conversation',exact:true}).click())
        state.conversationId=created.id;await save()
      } else await page.getByRole('button').filter({hasText:'Follow-up discussion — Adam Gharbi'}).first().click()
      if(!state.firstMessageSent) {
        await type(page.getByLabel('Message',{exact:true}),'Hello Leila. Please review the selected diagnosis in the separate referral. This message does not grant record access.')
        await mutation(page,`/api/v1/conversations/${state.conversationId}/messages`,'POST',()=>page.getByRole('button',{name:'Send message',exact:true}).click())
        state.firstMessageSent=true;await save()
      }
      await pause(1000)
    })
    await step('doctorB','Read the private thread and reply','/doctor/messages',async()=>{
      const page=pages.doctorB
      await page.getByRole('button').filter({hasText:'Follow-up discussion — Adam Gharbi'}).first().click()
      await page.getByText('Hello Leila.',{exact:false}).waitFor()
      if(!state.replySent) {
        await type(page.getByLabel('Message',{exact:true}),'Thank you Amine. I will review only the resources authorised by the referral.')
        await mutation(page,`/api/v1/conversations/${state.conversationId}/messages`,'POST',()=>page.getByRole('button',{name:'Send message',exact:true}).click())
        state.replySent=true;await save()
      }
      await pause(1300)
    })
  })

  await chapter('UC-06','Explicit selected sharing with recorded synthetic consent',async()=>{
    ensure(state.finalised&&uuid.test(state.diagnosisId),'A finalised diagnosis is required for sharing.')
    await step('doctorA','Review scope and send a second-opinion referral','/doctor/referrals',async()=>{
      const page=pages.doctorA
      if(state.referralId) {await navigate(page,'/doctor/referrals?referral='+state.referralId);return}
      await page.getByRole('button',{name:'New referral',exact:true}).click()
      await page.locator('.referral-list article').filter({hasText:state.consultationId}).getByRole('button',{name:'Use consultation',exact:true}).click()
      await named(page,'recipientUserId').selectOption(byKey.doctorB.id)
      await fillFields(page,{reason:'Second opinion on the synthetic headache diagnosis',clinicalSummary:'Fictional training case; selected diagnosis only.',
        purpose:'Demonstrate minimal, revocable clinical collaboration.',consentEvidenceReference:'SYNTHETIC-DEMO-CONSENT-001'})
      await named(page,'consentType').selectOption('RECORDED_VERBAL')
      await named(page,'consentRecordedAt').fill(localTime(-60000))
      await named(page,'accessExpiresAt').fill(localTime(86400000))
      await page.getByRole('checkbox',{name:/Diagnosis: Headache/}).check()
      await named(page,'reviewed').check()
      await page.getByRole('button',{name:'Review and send',exact:true}).click()
      const created=await mutation(page,'/api/v1/referrals','POST',()=>page.getByRole('button',{name:'Confirm and send',exact:true}).click())
      ensure(created.recipientUserId===byKey.doctorB.id&&created.selectedItems.length===1
        &&created.selectedItems[0].resourceType==='DIAGNOSIS','Referral scope differs from the reviewed selection.')
      state.referralId=created.id;await save()
      await pause(1500)
    },10)
    await step('doctorB','Accept the referral and read only the selected diagnosis','/doctor/referrals?referral='+state.referralId,async()=>{
      const page=pages.doctorB
      let referral=await clients.doctorB.request('/api/v1/referrals/'+state.referralId)
      if(referral.status==='SENT') {
        await page.getByRole('button',{name:'Accept referral',exact:true}).click()
        referral=await mutation(page,`/api/v1/referrals/${state.referralId}/accept`,'POST',()=>page.getByRole('button',{name:'Confirm accept',exact:true}).click())
      }
      ensure(referral.status==='ACTIVE','The retained referral is no longer active; create a separately reviewed new demo rather than silently replacing it.')
      await page.getByRole('button',{name:'Open selected diagnosis',exact:true}).click()
      await page.getByRole('article',{name:'Selected content preview'}).getByText('Headache — synthetic case',{exact:true}).waitFor()
      const selected=await clients.doctorB.request(`/api/v1/clinical/shared/${state.registrationId}/DIAGNOSIS/${state.diagnosisId}`)
      ensure(selected.resourceId===state.diagnosisId&&selected.resourceType==='DIAGNOSIS','Selected resource response differs.')
      state.selectedAccessVerified=true;await save()
      await pause(1800)
    },9)
  })

  await chapter('UC-07','Revocation and real access denials',async()=>{
    ensure(state.selectedAccessVerified&&state.referralId,'Accepted selected access must be verified before revocation.')
    await step('doctorA','Revoke the same sharing grant with a reason','/doctor/referrals?referral='+state.referralId,async()=>{
      const page=pages.doctorA
      const existing=await clients.doctorA.request('/api/v1/referrals/'+state.referralId)
      if(existing.status!=='REVOKED') {
        await page.getByRole('button',{name:'Revoke referral',exact:true}).click()
        await type(page.getByLabel('Decision reason'),'Synthetic demonstration complete; shared access withdrawn.')
        const revoked=await mutation(page,`/api/v1/referrals/${state.referralId}/revoke`,'POST',()=>page.getByRole('button',{name:'Confirm revoke',exact:true}).click())
        ensure(revoked.status==='REVOKED','Referral revocation did not complete.')
      }
      state.revoked=true;await save();await pause(1400)
    })
    await step('doctorB','Show the revoked referral and verify a denied protected read','/doctor/referrals?referral='+state.referralId,async()=>{
      await clients.doctorB.request(`/api/v1/clinical/shared/${state.registrationId}/DIAGNOSIS/${state.diagnosisId}`,'GET',undefined,[404])
      await pages.doctorB.getByText('Protected previews are unavailable until the recipient has an active, unexpired grant.',{exact:true}).waitFor()
      current.deniedSharedReadHttp=404
      ensure(await pages.doctorB.getByRole('button',{name:'Open selected diagnosis',exact:true}).count()===0,'Protected selection remains openable after revocation.')
      await pause(1800)
    })
    await step('unrelatedDoctor','Verify another doctor receives no access from the conversation','/doctor/patients',async()=>{
      const denied=await clients.unrelatedDoctor.request(`/api/v1/clinical/shared/${state.registrationId}/DIAGNOSIS/${state.diagnosisId}`,'GET',undefined,[403,404])
      ensure([403,404].includes(denied.status),'Unexpected unrelated-doctor denial response.')
      current.unrelatedDoctorSharedReadHttp=denied.status;await pause(1400)
    })
    await step('receptionist','Confirm reception stays within administrative access','/reception/patients',async()=>{
      await clients.receptionist.request('/api/v1/consultations/'+state.consultationId+'/record','GET',undefined,[403])
      current.receptionClinicalReadHttp=403
      await pages.receptionist.getByLabel('Search patients',{exact:true}).fill(byKey.patient.email)
      await pages.receptionist.getByRole('button',{name:'Search directory',exact:true}).click()
      await pause(1200)
    })
  })

  await chapter('UC-08','Patient profile, doctor search, booking and notifications',async()=>{
    ensure(state.registrationId&&state.medicalRecordNumber,'The receptionist registration must exist for explicit account linking.')
    await step('patient','Connect the synthetic account to its patient registration','/patient/appointments',async()=>{
      const page=pages.patient
      const existing=await linkedPatientRegistrations(clients.patient)
      if(!existing.some(item=>item.registrationId===state.registrationId)) {
        await page.getByLabel('Organisation ID',{exact:true}).fill(state.organisationId)
        await page.getByLabel('Medical record number',{exact:true}).fill(state.medicalRecordNumber)
        await page.getByLabel('Date of birth',{exact:true}).fill(patient.dateOfBirth)
        const linked=await mutation(page,'/api/v1/patients/me/account-link','POST',()=>page.getByRole('button',{name:'Verify and connect',exact:true}).click())
        ensure(linked.authUserId===byKey.patient.id,'Wrong patient account link.')
      }
      await page.getByRole('heading',{name:'Appointments that stay simple.',exact:true}).waitFor()
    })
    await step('patient','Review the overview after explicit record linking','/patient/overview',async()=>{
      const linked=await linkedPatientRegistrations(clients.patient)
      ensure(linked.some(item=>item.registrationId===state.registrationId),'The patient overview requires the retained linked registration.')
      await pages.patient.getByRole('heading',{name:'Your upcoming care.',exact:true}).waitFor()
      ensure(await pages.patient.locator('[role="alert"]:visible').count()===0,'Linked patient overview reported an error.')
      await pause(1300)
    })
    await step('patient','Review the authenticated account profile','/patient/profile',async()=>{
      await pages.patient.getByRole('heading',{name:'Adam Gharbi',exact:true}).waitFor();await pause(1500)
    })
    await step('patient','Find a doctor using published availability','/patient/doctors',async()=>{
      await pages.patient.getByRole('textbox',{name:'Search available doctors',exact:true}).fill('Amine')
      await pages.patient.getByRole('heading',{name:'Amine Haddad',exact:true}).waitFor()
      await pause(1300)
    })
    await step('patient','Request an appointment or review its saved status','/patient/appointments',async()=>{
      const page=pages.patient
      const scope={organisationId:state.organisationId,registrationId:state.registrationId,
        doctorUserId:byKey.doctorA.id,originalAppointmentId:state.appointmentId,originalStartsAt:state.startsAt}
      const proof=!state.patientBookingId&&!state.patientBookingIntent
        ?await loadInterruptedPatientBookingProof(path.dirname(directory)):null
      const recovered=await recoverPatientBooking(clients.patient,scope,{retainedId:state.patientBookingId,
        retainedStartsAt:state.patientBookingStartsAt,intent:state.patientBookingIntent,proof})
      let visible=recovered?.appointment
      if(recovered) {
        state.patientBookingId=recovered.appointment.id;state.patientBookingStartsAt=recovered.appointment.startsAt
        current.patientBookingVerification={mode:recovered.mode,appointmentId:state.patientBookingId,
          registrationScopedReadVerified:true,...(recovered.sourceReceipt?{sourceReceipt:recovered.sourceReceipt}:{})}
        await save()
      }
      await combobox(page,'Patient registration').selectOption(state.registrationId)
      await combobox(page,'Doctor').selectOption(byKey.doctorA.id)
      if(!state.patientBookingId) {
        await page.locator('.patient-slot-grid > button').first().click()
        const command=page.waitForRequest(request=>new URL(request.url()).origin===origin
          &&new URL(request.url()).pathname==='/api/v1/appointments/mine'&&request.method()==='POST',{timeout:25000})
          .then(async request=>{
            const value=request.postDataJSON()
            ensure(uuid.test(value.bookingRequestId)&&value.patientRegistrationId===state.registrationId
              &&value.doctorUserId===byKey.doctorA.id&&Number.isFinite(Date.parse(value.startsAt)),
              'The actual patient booking command differs from the intended scope.')
            state.patientBookingIntent={bookingRequestId:value.bookingRequestId,
              patientRegistrationId:value.patientRegistrationId,doctorUserId:value.doctorUserId,
              startsAt:value.startsAt,observedAt:new Date().toISOString()}
            await save();return value
          })
        const [booked,intent]=await Promise.all([
          mutation(page,'/api/v1/appointments/mine','POST',()=>page.getByRole('button',{name:'Request appointment',exact:true}).click()),command])
        verifyPatientAppointment(booked,scope,intent.startsAt)
        state.patientBookingId=booked.id;state.patientBookingStartsAt=booked.startsAt;await save()
        visible=await verifyOwnedPatientAppointment(clients.patient,booked,scope,intent.startsAt)
        current.patientBookingVerification={mode:'REQUESTED_THROUGH_UI',appointmentId:booked.id,registrationScopedReadVerified:true}
      }
      ensure(visible,'The patient booking was not verified through its scoped owned list.')
      current.patientBookingVerification.status=visible.status
      await page.getByRole('heading',{name:'Your linked appointments',exact:true}).scrollIntoViewIfNeeded()
      await page.locator('.patient-appointment-ledger article').filter({has:page.locator('.appointment-status--'+visible.status.toLowerCase())}).first().waitFor({timeout:15000})
      await pause(1400)
    })
    await step('patient','Open the patient notification inbox','/patient/overview',async()=>{
      current.patientNotificationInbox=await openPatientNotifications(pages.patient,clients.patient,state.registrationId)
      await pause(1500)
    })
  })
  return state
}
