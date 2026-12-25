"""capture.py — Gavia 0.7.0's screens at 2x, showing real results.

Serves the patched scratch copy of desktop/ (patch_preview.py) with its own
vite, applies the app's own CSP from tauri.conf.json, and fills
globalThis.__GAVIA_WIRE__ from wire_json.out: the JSON Gavia's real Service
returned for each sample file. Headless Chromium; nothing touches the screen,
the installed app, or ~/Library/Gavia. crypto.randomUUID is pinned.

usage: python3 capture.py <wire_json.out> <samples dir> <out dir> <vite url>
"""
import hashlib
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

wire_out, samples, out, base = sys.argv[1:5]
samples, out = Path(samples), Path(out)
out.mkdir(parents=True, exist_ok=True)

WIRE = {}
for line in Path(wire_out).read_text().splitlines():
    if line.startswith("#") or not line.strip():
        continue
    kind, name, js = line.split(" ", 2)
    WIRE[f"{kind}:{name}"] = json.loads(js)

CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline'; img-src 'self' blob: data: gavia: http://gavia.localhost; "
       "media-src 'self' blob:; style-src 'self' 'unsafe-inline'; "
       "connect-src 'self' ipc: http://ipc.localhost gavia: http://gavia.localhost ws://127.0.0.1:5173 ws://localhost:5173")
INIT = """
let n = 0
crypto.randomUUID = () => `00000000-0000-4000-8000-${String(++n).padStart(12, '0')}`
globalThis.__GAVIA_WIRE__ = %s
globalThis.__GAVIA_MODEL__ = %s
"""
record = {}


def snap(page, name, full=False, top=True):
    if top:
        page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(800)
    page.evaluate("document.fonts.ready")
    png = page.screenshot(full_page=full, animations="disabled")
    (out / f"{name}.png").write_bytes(png)
    h = page.evaluate("(() => { const h = document.querySelector('h1'); return h ? h.textContent.trim() : null })()")
    record[name] = {"sha256": hashlib.sha256(png).hexdigest(), "h1": h}
    print(name, json.dumps(h))


def session(browser, theme, model):
    ctx = browser.new_context(viewport={"width": 1280, "height": 880}, color_scheme=theme, device_scale_factor=2)
    ctx.add_init_script(INIT % (json.dumps(WIRE), json.dumps(model)))

    def with_csp(route):
        res = route.fetch()
        route.fulfill(response=res, headers={**res.headers, "content-security-policy": CSP})

    ctx.route(base, with_csp)
    page = ctx.new_page()
    page.goto(base)
    page.wait_for_timeout(1500)
    return ctx, page


def nav(page, name):
    page.get_by_role("navigation").get_by_role("button", name=name, exact=True).first.click()
    page.wait_for_timeout(1000)


with sync_playwright() as p:
    browser = p.chromium.launch()
    for theme in ("light", "dark"):
        T = lambda s: f"{s}-{theme}"
        # Loonet: home, one photo, the same drone photo, a batch of four.
        ctx, page = session(browser, theme, "loon_v1")
        snap(page, T("home"))
        page.locator("input[type=file]").first.set_input_files(str(samples / "loons/loon_lily_pads.jpg"))
        page.wait_for_timeout(800)
        page.locator(".check-button").first.click()
        page.get_by_text("Check complete").first.wait_for(timeout=20000)
        snap(page, T("loon-result"))
        snap(page, T("loon-result-full"), full=True)
        ctx.close()

        ctx, page = session(browser, theme, "loon_v1")
        page.locator("input[type=file]").first.set_input_files(str(samples / "loons/drone_two_loons.jpg"))
        page.wait_for_timeout(800)
        page.locator(".check-button").first.click()
        page.get_by_text("Check complete").first.wait_for(timeout=20000)
        snap(page, T("drone-loonet"))
        snap(page, T("drone-loonet-full"), full=True)
        ctx.close()

        ctx, page = session(browser, theme, "loon_v1")
        files = [str(samples / f"loons/{n}") for n in
                 ("loon_on_nest.jpg", "drone_two_loons.jpg", "no_loon_shoreline.jpg", "loon_lily_pads.jpg")]
        page.locator("input[type=file]").first.set_input_files(files)
        page.wait_for_timeout(1200)
        snap(page, T("batch-waiting"))
        page.get_by_role("button", name="Check 4 images").click()
        page.get_by_text("in 3 of 4").first.wait_for(timeout=30000)
        snap(page, T("batch-done"))
        snap(page, T("batch-done-full"), full=True)
        ctx.close()

        # Vegnet: a plant, and the drone photo of open water.
        for photo, name in (("plants/yellow_flag_iris.jpg", "plant-iris"),
                            ("plants/purple_loosestrife.jpg", "plant-loosestrife"),
                            ("loons/drone_two_loons.jpg", "drone-vegnet")):
            ctx, page = session(browser, theme, "veg_v1")
            page.locator("input[type=file]").first.set_input_files(str(samples / photo))
            page.wait_for_timeout(800)
            page.locator(".check-button").first.click()
            page.get_by_text("Check complete").first.wait_for(timeout=20000)
            snap(page, T(name))
            snap(page, T(f"{name}-full"), full=True)
            ctx.close()

        # Audio.
        ctx, page = session(browser, theme, "loon_v1")
        nav(page, "Check an audio")
        snap(page, T("audio-home"))
        page.locator("input[type=file]").first.set_input_files(str(samples / "calls/loon_calls.mp3"))
        page.wait_for_timeout(1500)
        page.locator(".check-button").first.click()
        page.get_by_text("Check complete").first.wait_for(timeout=20000)
        snap(page, T("audio-result"))
        snap(page, T("audio-result-full"), full=True)
        nav(page, "Settings")
        snap(page, T("settings"))
        snap(page, T("settings-full"), full=True)
        ctx.close()
    browser.close()
(out / "capture.json").write_text(json.dumps({"wire": wire_out, "shots": record}, indent=2))
