import assert from 'node:assert/strict'
import {EventEmitter} from 'node:events'
import {createRequire} from 'node:module'
import test from 'node:test'
import {mutation,named,combobox,waitForWorkspace} from './browser-actions.mjs'
import {origin} from './operator.mjs'

const route='/api/v1/availability/me'
const response=(status,{url=origin+route,method='PUT',body={published:true}}={})=>({
  url:()=>url,request:()=>({method:()=>method}),status:()=>status,
  json:async()=>{assert.notEqual(status,403,'Forbidden response bodies must not be read');return body},
})

test('observe the UI token refresh and successful retry after the first 403; click only once',async()=>{
  const page=new EventEmitter();let clicks=0
  const value=await mutation(page,route,'PUT',async()=>{
    clicks++
    page.emit('response',response(403))
    await new Promise(resolve=>setImmediate(resolve))
    page.emit('response',response(200,{url:origin+'/api/v1/auth/csrf',method:'GET'}))
    page.emit('response',response(200))
  })
  assert.deepEqual(value,{published:true})
  assert.equal(clicks,1)
  assert.equal(page.listenerCount('response'),0)
})

test('a second forbidden response remains a failure, even if a later response succeeds',async()=>{
  const page=new EventEmitter();let clicks=0
  await assert.rejects(mutation(page,route,'PUT',()=>{
    clicks++
    page.emit('response',response(403));page.emit('response',response(403))
    page.emit('response',response(200))
  }),/HTTP 403 \(observed 403 -> 403\)/)
  assert.equal(clicks,1)
  assert.equal(page.listenerCount('response'),0)
})

test('other origins, paths and methods cannot supply a successful mutation result',async()=>{
  const page=new EventEmitter()
  await assert.rejects(mutation(page,route,'PUT',()=>{
    page.emit('response',response(200,{url:'https://example.test'+route}))
    page.emit('response',response(200,{url:origin+'/api/v1/other'}))
    page.emit('response',response(200,{method:'GET'}))
    page.emit('response',response(403));page.emit('response',response(403))
  }),/HTTP 403/)
})

test('a single 403 without a completed retry times out as forbidden, never as success',async()=>{
  const page=new EventEmitter()
  await assert.rejects(mutation(page,route,'PUT',()=>page.emit('response',response(403)),[200],{timeoutMs:30}),
    /HTTP 403 \(observed 403\)/)
  assert.equal(page.listenerCount('response'),0)
})

test('an action failure removes its response listener and timer',async()=>{
  const page=new EventEmitter()
  await assert.rejects(mutation(page,route,'PUT',()=>{throw new Error('Offline click failed')}),/Offline click failed/)
  assert.equal(page.listenerCount('response'),0)
})

test('an expected empty successful response is accepted without parsing a body',async()=>{
  const page=new EventEmitter()
  assert.equal(await mutation(page,route,'PUT',()=>page.emit('response',{
    ...response(204),json:async()=>{throw new Error('No body is available')},
  }),[204]),null)
})

test('real Chromium: visible form fields and workspace readiness', {timeout:20000}, async t=>{
  const require=createRequire(new URL('../../frontend/package.json',import.meta.url))
  const {chromium}=require('playwright-core')
  const browser=await chromium.launch({headless:true,
    executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'})
  try {
    const page=await browser.newPage()
    await t.test('metadata and hidden fields cannot become the department description',async()=>{
      await page.setContent(`<!doctype html><html><head><title>NOT-SAHHA field fixture</title>
        <meta name="description" content="Untouched metadata"></head><body>
        <input type="hidden" name="description" value="Untouched hidden field">
        <aside role="dialog" aria-label="Create a department"><form>
          <label>Description<textarea name="description"></textarea></label>
        </form></aside></body></html>`)
      assert.equal(await page.locator('[name="description"]').count(),3)
      assert.equal(await named(page,'description').count(),1)
      await named(page.getByRole('dialog',{name:'Create a department'}),'description').fill('Offline test department')
      assert.equal(await page.locator('meta[name="description"]').getAttribute('content'),'Untouched metadata')
      assert.equal(await page.locator('input[type="hidden"]').inputValue(),'Untouched hidden field')
      assert.equal(await page.locator('textarea').inputValue(),'Offline test department')
    })
    await t.test('wrapped dropdown labels select the intended control without including option text',async()=>{
      const names=['Appointment length','Allowed action','Doctor schedule','Active patient registration','Patient context','Finalised consultation','Doctor']
      await page.setContent('<title>NOT-SAHHA dropdown fixture</title>'+names.map(name=>
        `<label><span>${name}</span><select><option value="initial">Initial choice</option><option value="selected">Offline choice</option></select></label>`).join(''))
      for(const name of names) {
        assert.equal(await page.getByLabel(name,{exact:true}).count(),0)
        await combobox(page,name).selectOption('selected')
        assert.equal(await combobox(page,name).inputValue(),'selected')
      }
    })
    await t.test('the loading heading is not a ready role workspace',async()=>{
      await page.setContent('<title>NOT-SAHHA readiness fixture</title><main class="session-loading" aria-busy="true"><h1>Preparing your workspace</h1></main>')
      let settled=false
      const ready=waitForWorkspace(page,{timeout:3000}).then(()=>{settled=true})
      await page.waitForTimeout(80)
      assert.equal(settled,false)
      await page.evaluate(()=>{document.body.innerHTML='<main><h1>Doctor workspace</h1><section role="status">Loading appointments</section></main>'})
      await page.waitForTimeout(80)
      assert.equal(settled,false)
      await page.evaluate(()=>document.querySelector('[role="status"]').remove())
      await ready
      assert.equal(settled,true)
    })
  } finally {await browser.close()}
})
