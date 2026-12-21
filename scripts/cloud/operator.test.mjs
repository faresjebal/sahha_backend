import assert from 'node:assert/strict'
import test from 'node:test'
import {CloudClient,origin} from './operator.mjs'

// Offline transport fixture only. No application, account or cloud requests.
function fixture({denyWrite=false}={}) {
  let cookie='initial-offline-token',writes=0,csrfReads=0,disposed=0
  const routes=[]
  const context={cookies:async()=>[{name:'XSRF-TOKEN',value:cookie}],request:{async fetch(url,options) {
    assert.equal(new URL(url).origin,origin)
    routes.push([new URL(url).pathname,options.method])
    assert.equal(options.headers.Origin,origin)
    assert.equal(options.maxRedirects,0)
    let status=200,body={items:[]}
    if(new URL(url).pathname==='/api/v1/auth/csrf') {
      csrfReads++
      body={headerName:'X-XSRF-TOKEN',token:cookie}
    } else if(options.method!=='GET') {
      status=denyWrite||options.headers['X-XSRF-TOKEN']!==cookie?403:201
      if(status===201)writes++
      body={created:status===201}
    }
    return {status:()=>status,json:async()=>body,headers:()=>({'x-request-id':'00000000-0000-4000-8000-000000000001'}),
      dispose:async()=>{disposed++}}
  }}}
  return {client:new CloudClient(context),routes,
    rotateBrowserCookie(){cookie='replacement-offline-token-'+csrfReads},
    counts:()=>({writes,csrfReads,disposed})}
}

test('browser cookie rotation after a read cannot leave the next write with stale CSRF',async()=>{
  const f=fixture()
  await f.client.refreshCsrf()
  f.rotateBrowserCookie()
  await f.client.request('/api/v1/platform/organisations')
  assert.equal((await f.client.request('/api/v1/platform/organisations','POST',{name:'Offline fixture'},[201])).created,true)
  f.rotateBrowserCookie()
  assert.equal((await f.client.request('/api/v1/departments','POST',{name:'Offline fixture'},[201])).created,true)
  assert.deepEqual(f.counts(),{writes:2,csrfReads:3,disposed:6})
})

test('a fresh token does not turn a forbidden mutation into a success or retry it',async()=>{
  const f=fixture({denyWrite:true})
  await assert.rejects(f.client.request('/api/v1/platform/organisations','POST',{},[201]),error=>{
    assert.match(error.message,/HTTP 403/)
    assert.match(error.message,/CSRF cookie\/header match: true/)
    assert.match(error.message,/Request ID: 00000000-0000-4000-8000-000000000001/)
    assert.ok(!error.message.includes('initial-offline-token'))
    return true
  })
  assert.deepEqual(f.counts(),{writes:0,csrfReads:1,disposed:2})
  assert.equal(f.routes.filter(([,method])=>method==='POST').length,1)
})

test('an explicitly expected role denial remains a denial without an extra retry',async()=>{
  const f=fixture({denyWrite:true})
  assert.equal((await f.client.request('/api/v1/platform/organisations','POST',{},[403])).created,false)
  assert.deepEqual(f.counts(),{writes:0,csrfReads:1,disposed:2})
})

test('untrusted API paths are refused before security-token or application requests',async()=>{
  const f=fixture()
  for(const route of ['https://example.test/api/v1/data','/api/v1/../data','/api/v1/%2e%2e/data'])
    await assert.rejects(f.client.request(route,'POST',{}),/Only fixed-origin/)
  assert.deepEqual(f.routes,[])
})
