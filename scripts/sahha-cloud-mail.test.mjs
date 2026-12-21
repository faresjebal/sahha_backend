import test from 'node:test'
import assert from 'node:assert/strict'
import {mailProperties,requestVerification} from './sahha-cloud-mail.mjs'

const fixture=`AUTH_MAIL_ENABLED=true
AUTH_SMTP_HOST=smtp-relay.brevo.com
AUTH_SMTP_PORT=587
AUTH_SMTP_USERNAME=fake-smtp-login
AUTH_SMTP_PASSWORD=fake-SMTP-secret
AUTH_MAIL_FROM_NAME=Sahha
AUTH_MAIL_FROM_EMAIL=sender@example.com
AUTH_FRONTEND_BASE_URL=http://localhost:5173
AUTH_EMAIL_VERIFICATION_PATH=/verify-email
AUTH_PASSWORD_RESET_PATH=/reset-password
`

test('private local credentials map only to reviewed Auth mail properties and cloud links',()=>{
 const p=mailProperties(fixture)
 assert.equal(p['spring.mail.password'],'fake-SMTP-secret')
 assert.equal(p['sahha.auth.mail.frontend-base-url'],'https://sahha-demo-fares.spaincentral.cloudapp.azure.com')
 assert.equal(Object.keys(p).length,12)
 assert.equal(p['spring.mail.properties.mail.smtp.starttls.required'],'true')
})
test('duplicate fields, unsupported hosts, disabled TLS port and placeholders are refused without echoing secrets',()=>{
 for(const text of [fixture+'AUTH_SMTP_PASSWORD=second\n',fixture.replace('smtp-relay.brevo.com','unreviewed.example'),
   fixture.replace('AUTH_SMTP_PORT=587','AUTH_SMTP_PORT=25'),fixture.replace('fake-SMTP-secret','replace-with-key'),
   fixture+'UNEXPECTED_KEY=value\n',fixture.replace('fake-SMTP-secret','${OTHER_SECRET}')]) {
   assert.throws(()=>mailProperties(text),error=>!error.message.includes('fake-SMTP-secret'))
 }
})
test('resend uses fresh same-origin CSRF, makes only one email request and never returns tokens',async()=>{
 const calls=[]
 const result=await requestVerification('patient@example.com',async(url,options)=>{
   calls.push({url,options})
   return calls.length===1?Response.json({headerName:'X-XSRF-TOKEN',token:'synthetic-token'},
     {headers:{'Set-Cookie':'XSRF-TOKEN=synthetic-cookie; Secure; Path=/'}}):new Response(null,{status:202})
 })
 assert.deepEqual(result,{status:202});assert.equal(calls.length,2)
 assert.equal(calls[1].options.headers.Cookie,'XSRF-TOKEN=synthetic-cookie')
 assert.equal(calls[1].options.headers['X-XSRF-TOKEN'],'synthetic-token')
 assert.equal(calls[1].options.redirect,'error')
 assert.deepEqual(JSON.parse(calls[1].options.body),{email:'patient@example.com'})
})
test('unavailable resend is not retried',async()=>{
 let count=0
 await assert.rejects(()=>requestVerification('patient@example.com',async()=>{
  count++
  return count===1?Response.json({headerName:'X-XSRF-TOKEN',token:'synthetic-token'},
    {headers:{'Set-Cookie':'XSRF-TOKEN=synthetic-cookie; Secure'}}):new Response(null,{status:503})
 }))
 assert.equal(count,2)
})
test('invalid addresses never request a CSRF token or an email',async()=>{
 let count=0
 await assert.rejects(()=>requestVerification('bad\r\naddress',async()=>{count++}))
 assert.equal(count,0)
})
