import {ensure} from './operator.mjs'
import {combobox,mutation} from './browser-actions.mjs'

const days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
const uuid=/^[a-f0-9]{8}-[a-f0-9]{4}-[1-8][a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/
const fields=['timeZone','appointmentDurationMinutes','minimumLeadTimeMinutes','bookingHorizonDays','locationLabel']
const time=value=>typeof value==='string'&&/^\d{2}:\d{2}(?::00)?$/.test(value)?value.slice(0,5):value
const windows=value=>value.map(item=>JSON.stringify([item.dayOfWeek,time(item.startTime),time(item.endTime)])).sort()

export function availabilityTarget(scope) {
  return {timeZone:'Africa/Tunis',appointmentDurationMinutes:30,minimumLeadTimeMinutes:0,
    bookingHorizonDays:60,locationLabel:scope.locationLabel,
    weeklyWindows:days.map(day=>({dayOfWeek:day.toUpperCase(),startTime:'09:00',endTime:'17:00'})),
    breaks:[],timeOff:[]}
}

function verifyScope(value,scope) {
  ensure(value&&uuid.test(value.id)&&Number.isSafeInteger(value.version)&&value.version>=0
    &&value.organisationId===scope.organisationId&&value.doctorUserId===scope.doctorUserId
    &&value.doctorMembershipId===scope.doctorMembershipId,'Availability identity, organisation or version differs.')
  ensure(['weeklyWindows','breaks','timeOff'].every(key=>Array.isArray(value[key])),
    'Unexpected availability resource; no schedule changed.')
}

export function availabilityDifferences(value,target) {
  const changed=fields.filter(key=>value[key]!==target[key])
  if(JSON.stringify(windows(value.weeklyWindows))!==JSON.stringify(windows(target.weeklyWindows)))changed.push('weeklyWindows')
  if(value.breaks.length)changed.push('breaks')
  if(value.timeOff.length)changed.push('timeOff')
  return changed
}

export async function availabilityPlan(client,scope) {
  const target=availabilityTarget(scope)
  const existing=await client.request('/api/v1/availability/me','GET',undefined,[200,404])
  if(existing?.status===404) {
    ensure(existing.type==='urn:sahha:problem:availability-not-found',
      'Unexpected availability not-found response; no schedule changed.')
    return {mode:'CREATE',target}
  }
  verifyScope(existing,scope)
  const changed=availabilityDifferences(existing,target)
  ensure(!changed.length,'Retained availability differs in '+changed.join(', ')+'. No existing schedule was overwritten.')
  return {mode:'REVIEW',target,existing}
}

async function verifyVisibleSchedule(page,target) {
  for(const [label,value] of [['Consultation location',target.locationLabel],['Time zone',target.timeZone],
    ['Appointment length',String(target.appointmentDurationMinutes)],['Minimum lead time',String(target.minimumLeadTimeMinutes)],
    ['Booking horizon',String(target.bookingHorizonDays)]])
    ensure(await (['Appointment length','Minimum lead time','Booking horizon'].includes(label)
      ?combobox(page,label):page.getByLabel(label,{exact:true})).inputValue()===value,
      'The visible availability form differs: '+label+'.')
  for(const day of days) {
    ensure(await page.getByRole('switch',{name:day+' availability',exact:true}).getAttribute('aria-checked')==='true',
      'The visible availability day differs: '+day+'.')
    for(const [label,value] of [['start time','09:00'],['end time','17:00']])
      ensure(time(await page.getByLabel(day+' '+label,{exact:true}).inputValue())===value,
        'The visible availability time differs: '+day+'.')
  }
}

export async function reviewOrPublishAvailability(page,client,scope) {
  const plan=await availabilityPlan(client,scope)
  if(plan.mode==='CREATE') {
    await page.getByLabel('Consultation location',{exact:true}).fill(plan.target.locationLabel)
    await page.getByLabel('Time zone',{exact:true}).fill(plan.target.timeZone)
    await combobox(page,'Appointment length').selectOption('30')
    await combobox(page,'Minimum lead time').selectOption('0')
    await combobox(page,'Booking horizon').selectOption('60')
    for(const day of days) {
      const toggle=page.getByRole('switch',{name:day+' availability',exact:true})
      if(await toggle.getAttribute('aria-checked')!=='true')await toggle.click()
      await page.getByLabel(day+' start time',{exact:true}).fill('09:00')
      await page.getByLabel(day+' end time',{exact:true}).fill('17:00')
    }
    await mutation(page,'/api/v1/availability/me','PUT',()=>page.getByRole('button',{name:'Publish schedule',exact:true}).click())
  }
  await verifyVisibleSchedule(page,plan.target)
  const saved=await client.request('/api/v1/availability/me')
  verifyScope(saved,scope)
  ensure(!availabilityDifferences(saved,plan.target).length,'The saved published schedule differs from the visible demonstration.')
  if(plan.mode==='REVIEW')ensure(saved.version===plan.existing.version,'Availability changed during review; refresh before recording.')
  return {mode:plan.mode==='REVIEW'?'RETAINED_PUBLISHED_CONFIGURATION':'PUBLISHED_THROUGH_UI',
    availabilityId:saved.id,version:saved.version,publishedStateVerified:true}
}
