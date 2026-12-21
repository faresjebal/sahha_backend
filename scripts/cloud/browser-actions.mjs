import {origin,ensure} from './operator.mjs'

// A document can also have <meta name="description"> and hidden form controls.
// Only interact with an actual visible field in the supplied page/form scope.
export const named=(scope,name)=>scope.locator(`:is(input,textarea,select)[name="${name}"]:visible`)
// Native wrapped labels include option text in getByLabel's label text. The
// combobox accessible name identifies the select without that option content.
export const combobox=(scope,name)=>scope.getByRole('combobox',{name,exact:true})

export async function waitForWorkspace(page,{timeout=20000}={}) {
  await page.getByRole('heading',{level:1})
    .filter({hasNotText:/^Preparing your workspace$/}).first().waitFor({timeout})
  await page.locator('.session-loading').waitFor({state:'hidden',timeout})
  await page.waitForFunction(()=>!Array.from(document.querySelectorAll('[role="status"],[aria-busy="true"]'))
    .some(element=>element.getClientRects().length>0
      &&(element.getAttribute('aria-busy')==='true'||/loading/i.test(element.textContent||''))),null,{timeout})
}

export async function mutation(page,route,method,action,expected=[200,201],{timeoutMs=25000}={}) {
  let timer,lastResponse,onResponse,settled=false
  const statuses=[]
  const completed=new Promise((resolve,reject)=>{
    onResponse=response=>{
      if(settled)return
      const url=new URL(response.url())
      if(url.origin!==origin||url.pathname!==route||response.request().method()!==method)return
      lastResponse=response
      statuses.push(response.status())
      // The application's HTTP client already retries a forbidden write once
      // after refreshing CSRF. Observe that result; never send another write.
      if(expected.includes(response.status())||response.status()!==403||statuses.length>=2) {
        settled=true
        resolve(response)
      }
    }
    page.on('response',onResponse)
    timer=setTimeout(()=>{
      if(settled)return
      settled=true
      if(lastResponse)resolve(lastResponse)
      else reject(new Error(`Workflow ${method} ${route} produced no matching response; action result not verified.`))
    },timeoutMs)
  })
  try {
    const [response]=await Promise.all([completed,Promise.resolve().then(action)])
    const requestId=response.headers?.()['x-request-id']
    const diagnostic=typeof requestId==='string'&&/^[0-9a-f-]{36}$/i.test(requestId)?' Request ID: '+requestId+'.':''
    ensure(expected.includes(response.status()),
      `Workflow ${method} ${route} returned HTTP ${response.status()} (observed ${statuses.join(' -> ')}); body suppressed.`+diagnostic)
    return response.status()===204?null:await response.json()
  } finally {
    clearTimeout(timer)
    page.off('response',onResponse)
  }
}
