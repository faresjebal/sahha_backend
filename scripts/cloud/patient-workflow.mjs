import {ensure} from './operator.mjs'

export async function linkedPatientRegistrations(client) {
  const value=await client.request('/api/v1/patients/me/registrations','GET',undefined,[200,404])
  if(Array.isArray(value))return value
  // The Patient service returns this precise 404 before account-to-record
  // linking. Other not-found, authorization and service failures remain errors.
  ensure(value?.status===404&&value.type==='urn:sahha:problem:patient-account-link-not-found',
    'Unexpected patient-registration response; account-link state not established.')
  return []
}

export async function patientCaptureStart(client) {
  const registrations=await linkedPatientRegistrations(client)
  return registrations.length
    ?{route:'/patient/overview',kind:'AUTHENTICATED_ROLE_HOME_ONLY',accountLinked:true}
    :{route:'/patient/appointments',kind:'AUTHENTICATED_ACCOUNT_LINKING_START',accountLinked:false}
}

export async function openPatientNotifications(page,client,registrationId) {
  ensure(/^[a-f0-9-]{36}$/.test(registrationId),'Invalid patient notification registration.')
  const inbox=await client.request(`/api/v1/notifications/patient/registrations/${registrationId}?page=0&size=20`)
  ensure(Array.isArray(inbox?.items)&&Number.isInteger(inbox.totalElements),
    'Patient notification inbox contract was not verified.')
  await page.getByRole('button',{name:/^Notifications(?:,|$)/}).click()
  const panel=page.getByRole('dialog',{name:'Notifications',exact:true})
  await panel.waitFor({timeout:15000})
  await panel.locator('.notification-list').waitFor({timeout:15000})
  ensure(await panel.locator('.notification-panel-state--error,[role="alert"]').count()===0,
    'Patient notification inbox reported an error.')
  return {httpStatus:200,itemCount:inbox.items.length,deliveryDemonstrated:'INBOX_READ_ONLY'}
}
