const { chromium } = require('playwright-core')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const path = require('node:path')

const start = process.argv[2] || pathToFileURL(path.resolve(__dirname, '../index.html')).href
async function check(browser, mobile) {
  const page = await browser.newPage({
    viewport: mobile ? {width:390, height:844} : {width:1024, height:620},
    isMobile: mobile, hasTouch: mobile
  })
  const errors = []
  page.on('pageerror', e => errors.push(e.message))
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text().slice(0, 150)) })
  const state = () => page.evaluate(() => inspectCampus())
  const select = i => page.click('[data-spot="' + i + '"]')
  await page.goto(start, {timeout:90000})
  await page.waitForSelector('#load', {state:'detached'})
  await page.click('#pause')
  assert.equal(await page.locator('nav button').count(), 7)
  for (const i of [5,6,7,2,8,9,1]) {
    await select(i)
    assert.equal((await state()).mode, i)
    if (i === 9) {
      const before = await state()
      await page.keyboard.down('w')
      await page.waitForTimeout(300)
      await page.keyboard.up('w')
      assert.deepEqual((await state()).position, before.position)
      if (mobile) await page.tap('#act')
      else await page.keyboard.press('Escape')
      assert.equal((await state()).mode, 1)
      await page.keyboard.press('e')
      await page.waitForFunction(() => inspectCampus().t === 0)
    }
  }
  if (mobile) await page.tap('#act')
  else await page.mouse.click(512, 340)
  assert((await state()).open)
  await page.waitForFunction(() => inspectCampus().t === 1)
  await page.keyboard.press('e')
  assert(!(await state()).open)
  await page.keyboard.press('h')
  assert(!await page.isVisible('nav'))
  await page.keyboard.press('h')
  await page.keyboard.press('Escape')
  const before = await state()
  if (mobile) {
    const pad = await page.locator('.pad button').first().boundingBox()
    await page.mouse.move(pad.x + 15, pad.y + 15)
    await page.mouse.down()
  } else await page.keyboard.down('w')
  await page.waitForFunction(y => inspectCampus().position[1] > y, before.position[1])
  if (mobile) await page.mouse.up()
  else await page.keyboard.up('w')
  await page.mouse.move(190, 310)
  await page.mouse.wheel(0,-120)
  await page.waitForFunction(f => inspectCampus().fov < f, before.fov)
  await select(3)
  await select(0)
  await select(4)
  await page.waitForFunction(() => inspectCampus().time > -7)
  assert.equal((await state()).mode, 4)
  await page.click('#album')
  await page.waitForSelector('figure')
  for (const [tab, tag] of [['照片','img'],['视频','video']]) {
    await page.getByRole('button', {name:tab}).click()
    assert(await page.locator('figure ' + tag).count() > 0)
  }
  assert.deepEqual(errors, [])
  await page.close()
}

async function main() {
  const browser = await chromium.launch({args:['--enable-gpu','--enable-unsafe-swiftshader']})
  try {
    await check(browser, false)
    await check(browser, true)
    console.log('Desktop and mobile checks passed.')
  } finally {
    await browser.close()
  }
}
main().catch(e => { console.error(e); process.exitCode = 1 })
