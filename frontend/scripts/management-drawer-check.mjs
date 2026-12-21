// Real-browser layout regression with intercepted synthetic APIs, not backend acceptance.
// Owns a temporary frontend/browser; refuses an occupied port and always closes both.
import assert from 'node:assert/strict'
import { mkdtemp } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { createServer } from 'vite'
import react from '@vitejs/plugin-react'
import { chromium } from 'playwright-core'
import { tcpOpen } from '../../scripts/sahha.mjs'

const root = fileURLToPath(new URL('../', import.meta.url))
const origin = 'http://127.0.0.1:5173'
const scenarios = [
  { name:'organisation', role:'PLATFORM_ADMIN', path:'/platform/organizations', open:'Add organisation', submit:'Create organisation' },
  { name:'department', role:'ORGANIZATION_ADMIN', path:'/hospital/admin/departments', open:'Add department', submit:'Create department' },
  { name:'invitation', role:'ORGANIZATION_ADMIN', path:'/hospital/admin/access', open:'Invite staff member', submit:'Create invitation' },
  { name:'patient', role:'RECEPTIONIST', path:'/reception/patients', open:'Register patient', submit:'Check and register' },
]
const layouts = [
  { width:1366, height:768 }, { width:1440, height:960 }, { width:1280, height:600 },
  { width:390, height:844 }, { width:375, height:667 }, { width:800, height:480 },
  { width:390, height:844, reducedMotion:'reduce' },
]
const userId = '20000000-0000-4000-8000-000000000001'
const organisationId = '10000000-0000-4000-8000-000000000001'

async function intercept(context, scenario, unexpected) {
  await context.routeWebSocket('**/api/**', socket => socket.close({ code:1008, reason:'Synthetic layout check' }))
  await context.route('**/*', async route => {
    const request = route.request(), url = new URL(request.url())
    if (url.origin !== origin) return route.abort()
    if (!url.pathname.startsWith('/api/')) return route.continue()
    const endpoint = url.pathname.replace('/api/v1', '')
    const platform = scenario.role === 'PLATFORM_ADMIN'
    let data
    if (request.method() === 'GET') {
      if (endpoint === '/auth/session') data = {
        userId, sessionId:'synthetic-session', accessTokenExpiresAt:new Date(Date.now()+600000).toISOString(),
        platformRoles:platform ? ['PLATFORM_ADMIN'] : [], activeOrganisationId:platform ? null : organisationId,
        organisationRoles:platform ? [] : [scenario.role],
      }
      else if (endpoint === '/auth/account') data = {
        id:userId, email:'synthetic@example.test', firstName:'Synthetic', lastName:'Browser',
        phoneNumber:null, status:'ACTIVE', emailVerified:true, version:0,
      }
      else if (endpoint === '/auth/csrf') data = { token:'synthetic-csrf', headerName:'X-XSRF-TOKEN', parameterName:'_csrf' }
      else if (endpoint === '/notifications') data = { items:[], page:0, size:20, totalElements:0, totalPages:0, first:true, last:true }
      else if (endpoint === '/notifications/unread-count') data = { unreadCount:0 }
      else if (endpoint === '/organisations/memberships') data = platform ? [] : [{
        organisationId, organisationName:'Synthetic Clinic', organisationType:'CLINIC',
        membershipId:'synthetic-membership', membershipVersion:0, roles:[scenario.role],
      }]
      else if (['/platform/organisations','/departments','/staff-invitations','/patients'].includes(endpoint)) {
        data = { items:[], page:0, size:100, totalElements:0, totalPages:0 }
      }
    }
    if (data === undefined) {
      unexpected.push(request.method() + ' ' + endpoint)
      return route.fulfill({ status:500, contentType:'application/problem+json', body:JSON.stringify({ status:500, title:'Unexpected test request' }) })
    }
    return route.fulfill({ status:200, contentType:'application/json', body:JSON.stringify(data) })
  })
}

async function assertViewport(page) {
  const bounds = await page.locator('.management-drawer').evaluate(element => {
    const rect = element.getBoundingClientRect()
    return { x:rect.x, y:rect.y, width:rect.width, height:rect.height, vw:innerWidth, vh:innerHeight }
  })
  assert.ok(Math.abs(bounds.x)<1 && Math.abs(bounds.y)<1
    && Math.abs(bounds.width-bounds.vw)<1 && Math.abs(bounds.height-bounds.vh)<1,
  'Management drawer must cover the viewport, not the animated page: ' + JSON.stringify(bounds))
  assert.equal(await page.getByRole('dialog').evaluate(element => element.scrollWidth > element.clientWidth+1), false,
    'Form must not overflow horizontally')
  const panel = await page.getByRole('dialog').boundingBox()
  assert.ok(panel && panel.y>=-1 && panel.x>=-1 && panel.y+panel.height<=bounds.vh+1 && panel.x+panel.width<=bounds.vw+1,
    'Form panel must fit the viewport')
}

async function assertFooter(page, submit) {
  await page.getByRole('dialog').evaluate(element => { element.scrollTop = element.scrollHeight })
  const footer = await page.locator('.management-form > footer').evaluate(element => {
    const rect = element.getBoundingClientRect()
    return { top:rect.top, bottom:rect.bottom, viewport:innerHeight }
  })
  assert.ok(footer.top>=0 && footer.bottom<=footer.viewport+1, 'Form actions must remain reachable after scrolling: ' + JSON.stringify(footer))
  await page.getByRole('dialog').getByRole('button', { name:submit, exact:true }).click({ trial:true })
}

assert.equal(await tcpOpen(5173), false, 'Stop the existing frontend before running this isolated check; it will not be adopted')
const server = await createServer({
  root, configFile:false, envDir:false, plugins:[react()], logLevel:'error',
  define:{
    'import.meta.env.VITE_USE_MOCKS':JSON.stringify('false'),
    'import.meta.env.VITE_USE_AUTH_MOCKS':JSON.stringify('false'),
    'import.meta.env.VITE_API_BASE_URL':JSON.stringify('/api/v1'),
  },
  server:{ host:'127.0.0.1', port:5173, strictPort:true },
})
let browser, count = 0
try {
  await server.listen()
  browser = await chromium.launch({ headless:true,
    executablePath:process.env.SAHHA_CHROME_PATH || 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe' })
  for (const scenario of scenarios) for (const layout of layouts) {
    const context = await browser.newContext({ viewport:{ width:layout.width, height:layout.height },
      reducedMotion:layout.reducedMotion || 'no-preference' })
    const page = await context.newPage(), unexpected = [], errors = []
    page.setDefaultTimeout(10000)
    page.on('pageerror', error => errors.push(error.message))
    await intercept(context, scenario, unexpected)
    try {
      await page.goto(origin + scenario.path)
      const trigger = page.getByRole('button', { name:scenario.open, exact:true }).first()
      await trigger.waitFor()
      await page.locator('.page').evaluate(async element => {
        await Promise.allSettled(element.getAnimations({ subtree:true }).map(animation => animation.finished))
      })
      const previousOverflow = await page.evaluate(() => document.body.style.overflow)
      await trigger.click()
      const dialog = page.getByRole('dialog')
      await dialog.evaluate(async element => {
        await Promise.allSettled(element.getAnimations({ subtree:true }).map(animation => animation.finished))
      })
      await assertViewport(page)
      assert.equal(await page.evaluate(() => document.body.style.overflow), 'hidden')
      const fields = dialog.locator('.management-fields input, .management-fields select, .management-fields textarea')
      assert.ok(await fields.count() >= 2)
      for (let index=0; index<await fields.count(); index++) await fields.nth(index).click({ trial:true })
      await assertFooter(page, scenario.submit)
      // Empty submissions must stay client-side, show validation, and still fit.
      await dialog.getByRole('button', { name:scenario.submit, exact:true }).click()
      await dialog.getByRole('alert').first().waitFor()
      await assertViewport(page)
      await assertFooter(page, scenario.submit)
      const controls = dialog.locator('button:enabled, input:enabled, select:enabled, textarea:enabled')
      await controls.last().focus()
      await page.keyboard.press('Tab')
      assert.equal(await controls.first().evaluate(element => document.activeElement === element), true, 'Tab must stay inside dialog')
      await page.keyboard.press('Shift+Tab')
      assert.equal(await controls.last().evaluate(element => document.activeElement === element), true, 'Reverse Tab must stay inside dialog')
      await page.keyboard.press('Escape')
      await dialog.waitFor({ state:'detached' })
      assert.equal(await page.evaluate(() => document.body.style.overflow), previousOverflow)
      assert.equal(await trigger.evaluate(element => document.activeElement === element), true, 'Closing restores focus to the trigger')
      await trigger.click()
      await dialog.getByRole('button', { name:'Cancel', exact:true }).click()
      await dialog.waitFor({ state:'detached' })
      assert.equal(await page.evaluate(() => document.body.style.overflow), previousOverflow)
      assert.deepEqual(unexpected, [], 'No unexpected API calls or data writes')
      assert.deepEqual(errors, [], 'No browser errors')
      count++
      console.log('PASS ' + scenario.name + ' ' + layout.width + 'x' + layout.height + (layout.reducedMotion ? ' reduced-motion' : ''))
    } catch (error) {
      const directory = await mkdtemp(path.join(tmpdir(), 'sahha-management-drawer-'))
      await page.screenshot({ path:path.join(directory, 'failure.png') }).catch(() => {})
      console.error(JSON.stringify({ scenario:scenario.name, layout, unexpected, screenshot:path.join(directory, 'failure.png') }))
      throw error
    } finally { await context.close() }
  }
  console.log('Management drawer regression: ' + count + ' browser scenarios passed; synthetic API interception only.')
} finally {
  try { if (browser) await browser.close() } finally { await server.close() }
  assert.equal(await tcpOpen(5173), false, 'Owned frontend must be stopped')
  console.log('Temporary browser/frontend stopped; no backend was started.')
}
