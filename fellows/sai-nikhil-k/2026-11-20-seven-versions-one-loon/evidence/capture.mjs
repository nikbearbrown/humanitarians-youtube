// capture.mjs — the same screens of every Gavia release, 0.1.0 to 0.6.0, at 2x.
//
// Each version's interface is its own source at its release (0.1.0 = commit
// 152e81d's frontend/, the rest = desktop/ at the tag), installed with its own
// lockfile and served by its own vite. Nothing touches the screen or Sai's
// install: headless Chromium (Playwright's chromium-1155).
//
// Detections are REAL in every shot:
//   0.1.0      — its own FastAPI + ONNX backend, running (VITE_API_PROXY_TARGET).
//   0.2.0–0.6.0 — the browser preview, patched by patch_preview.py to show the
//                boxes Gavia's own Rust Detector reports for the photo at that
//                release (detect_one_v020.out for 0.2.0–0.4.0, whose detector
//                code is identical; detect_one_v060.out for 0.5.0–0.6.0).
// crypto.randomUUID is pinned, so ids (and anything seeded by them) match.
// From 0.2.0 on the page gets the app's own CSP from tauri.conf.json, as in the
// shipped app (Google Fonts blocked -> the system serif the app really showed).
// 0.1.0's tauri.conf.json has no CSP, so its page gets none.
//
// usage: TOOLS=<dir with node_modules/playwright-core> CHROME=<chromium> \
//        node capture.mjs <outDir> <photo> <detect_one_v020.out> <detect_one_v060.out>
import { createHash } from 'node:crypto'
import { mkdirSync, writeFileSync, readFileSync } from 'node:fs'
import { join, basename } from 'node:path'

const { chromium } = await import(join(process.env.TOOLS, 'node_modules/playwright-core/index.mjs'))
const [out, PHOTO, RUST020, RUST060] = process.argv.slice(2)
const NAME = basename(PHOTO)

function realFrom(file) {
  const line = readFileSync(file, 'utf8').split('\n').find((l) => l.includes(`/${NAME}"`))
  if (!line) return null
  const r = JSON.parse(line)
  return {
    [NAME]: {
      imageWidth: r.imageWidth,
      imageHeight: r.imageHeight,
      modelName: 'Loonet 1.0',
      detections: r.boxes.map((b, i) => ({
        id: `real-${i}`,
        label: 'Loon',
        confidence: b.confidence,
        boundingBox: { x: b.x, y: b.y, width: b.width, height: b.height },
      })),
    },
  }
}
const REAL = { v020: realFrom(RUST020), v060: realFrom(RUST060) }
const VERSIONS = [
  { v: 'v010', port: 5190, real: null, csp: false },
  { v: 'v020', port: 5191, real: REAL.v020, csp: true },
  { v: 'v030', port: 5192, real: REAL.v020, csp: true },
  { v: 'v031', port: 5193, real: REAL.v020, csp: true },
  { v: 'v040', port: 5194, real: REAL.v020, csp: true },
  { v: 'v050', port: 5195, real: REAL.v060, csp: true },
  { v: 'v060', port: 5196, real: REAL.v060, csp: true },
]
const only = process.env.ONLY ? process.env.ONLY.split(',') : null

const csp = (port) =>
  "default-src 'self'; script-src 'self' 'unsafe-inline'; img-src 'self' blob: data: gavia: http://gavia.localhost; " +
  "media-src 'self' blob:; style-src 'self' 'unsafe-inline'; " +
  `connect-src 'self' ipc: http://ipc.localhost gavia: http://gavia.localhost ws://127.0.0.1:${port}`

const sha = (buf) => createHash('sha256').update(buf).digest('hex')
const record = { photo: PHOTO, photo_sha256: sha(readFileSync(PHOTO)), shots: {} }

async function snap(page, v, state, full = false) {
  await page.evaluate(() => window.scrollTo(0, 0))
  await page.waitForTimeout(700)
  await page.evaluate(() => document.fonts.ready)
  const png = await page.screenshot({ fullPage: full, animations: 'disabled' })
  mkdirSync(join(out, v), { recursive: true })
  writeFileSync(join(out, v, `${state}.png`), png)
  const h1 = await page.evaluate(() => {
    const h = document.querySelector('h1, h2')
    return h ? { text: h.textContent.trim().slice(0, 60), font: getComputedStyle(h).fontFamily } : null
  })
  record.shots[`${v}/${state}`] = { sha256: sha(png), heading: h1 }
  console.log(`${v}/${state}.png`, JSON.stringify(h1))
}

const nav = (page, name) =>
  page.getByRole('navigation').getByRole('button', { name, exact: true }).first().click()

const browser = await chromium.launch({ executablePath: process.env.CHROME })
for (const cfg of VERSIONS) {
  if (only && !only.includes(cfg.v)) continue
  for (const theme of ['light', 'dark']) {
    const context = await browser.newContext({ viewport: { width: 1280, height: 880 }, colorScheme: theme, deviceScaleFactor: 2 })
    await context.addInitScript((real) => {
      let n = 0
      crypto.randomUUID = () => `00000000-0000-4000-8000-${String(++n).padStart(12, '0')}`
      if (real) globalThis.__GAVIA_REAL__ = real
    }, cfg.real)
    const base = `http://127.0.0.1:${cfg.port}/`
    if (cfg.csp)
      await context.route(base, async (route) => {
        const res = await route.fetch()
        await route.fulfill({ response: res, headers: { ...res.headers(), 'content-security-policy': csp(cfg.port) } })
      })
    const page = await context.newPage()
    const T = (s) => `${s}-${theme}`
    await page.goto(base)
    await page.waitForTimeout(1500)
    await snap(page, cfg.v, T('home'))
    await page.locator('input[type=file]').first().setInputFiles(PHOTO)
    await page.waitForTimeout(800)
    await page.locator('.check-button').first().click()
    await page.getByText(/loons? detected|No loons?/i).first().waitFor({ timeout: 20000 })
    await page.waitForTimeout(1200)
    await snap(page, cfg.v, T('result'))
    await snap(page, cfg.v, T('result-full'), true)
    if (theme === 'light') {
      // 0.5.0's browser preview crashes on save (its save_result drops
      // `subject`, which DetectionResult reads) — a preview-only bug, so its
      // history is captured empty.
      const save = page.getByRole('button', { name: /Save result/i }).first()
      if (cfg.v !== 'v050' && (await save.count())) { await save.click(); await page.waitForTimeout(900) }
      await nav(page, 'Previous checks')
      await page.waitForTimeout(1200)
      await snap(page, cfg.v, T('history'))
      for (const name of ['Settings', 'Help', 'About']) {
        const b = page.getByRole('navigation').getByRole('button', { name, exact: true })
        if (!(await b.count())) continue
        await b.first().click()
        await page.waitForTimeout(1200)
        await snap(page, cfg.v, T(name.toLowerCase()))
        await snap(page, cfg.v, T(`${name.toLowerCase()}-full`), true)
      }
    }
    await context.close()
  }
}
await browser.close()
writeFileSync(join(out, 'capture.json'), JSON.stringify(record, null, 2))
