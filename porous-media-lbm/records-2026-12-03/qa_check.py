"""Browser QA for the revised porous-media-lbm page (sandbox, CDN mirrored)."""
import sys, json
sys.path.insert(0, "/home/hatch/workspace/wasm-verify")
from pathlib import Path
from playwright.sync_api import sync_playwright
import cdn_mirror
cdn_mirror.TYPES[".css"]="text/css"; cdn_mirror.TYPES[".woff2"]="font/woff2"; cdn_mirror.TYPES[".woff"]="font/woff"; cdn_mirror.TYPES[".ttf"]="font/ttf"

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "shots"
SHOTS.mkdir(exist_ok=True)
log, errors = [], []

with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--enable-unsafe-webgpu", "--use-angle=swiftshader"])
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    cdn_mirror.install(pg, log)
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto("http://localhost:8077/porous-media-lbm-standalone.html")
    pg.wait_for_timeout(6000)
    checks = {}
    checks["first_panel_visible"] = pg.evaluate("() => { const t=document.querySelector('#panel-theory'); return t && !t.hidden; }")
    checks["app_hidden_at_load"] = pg.evaluate("() => document.querySelector('#panel-app').hidden")
    checks["tab_order"] = pg.evaluate("() => Array.from(document.querySelectorAll('nav.tabs[data-panels=tpanel] button')).map(b=>b.textContent.trim())")
    checks["theory_toc_links"] = pg.evaluate("() => document.querySelectorAll('#panel-theory .panel-toc a').length")
    checks["theory_heading_ids"] = pg.evaluate("() => document.querySelectorAll('#panel-theory .theory h2[id]').length")
    checks["progress_elements"] = pg.evaluate("() => document.querySelectorAll('progress.progress').length")
    checks["div_progress_left"] = pg.evaluate("() => document.querySelectorAll('div.progress').length")
    checks["scrollWidth_desktop"] = pg.evaluate("() => document.documentElement.scrollWidth")
    pg.screenshot(path=str(SHOTS / "v2-desktop-theory.png"))
    # switch to App
    pg.click("button[data-tab='panel-app']")
    pg.wait_for_timeout(4000)
    checks["backend_pill"] = pg.evaluate("() => document.querySelector('#backend-pill').textContent")
    checks["k_metric"] = pg.evaluate("() => document.querySelector('#m-k').textContent")
    checks["canvas_size"] = pg.evaluate("() => { const c=document.querySelector('#lbm-canvas'); const r=c.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height), c.width, c.height]; }")
    pg.screenshot(path=str(SHOTS / "v2-desktop-app.png"))
    # Python panel + walkthrough TOC
    pg.click("button[data-tab='panel-python']")
    pg.wait_for_timeout(1500)
    checks["wt_toc_links"] = pg.evaluate("() => document.querySelectorAll('#sub-wt .panel-toc a').length")
    checks["wt_steps"] = pg.evaluate("() => document.querySelectorAll('.wt-step[id]').length")
    pg.screenshot(path=str(SHOTS / "v2-desktop-python.png"))
    # WebGPU panel TOC
    pg.click("button[data-tab='panel-gpu']")
    pg.wait_for_timeout(1000)
    checks["guide_toc_links"] = pg.evaluate("() => document.querySelectorAll('#sub-guide .panel-toc a').length")
    # phone width
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    cdn_mirror.install(pg2, log)
    pg2.on("pageerror", lambda e: errors.append("phone: " + str(e)))
    pg2.goto("http://localhost:8077/porous-media-lbm-standalone.html")
    pg2.wait_for_timeout(5000)
    checks["scrollWidth_phone"] = pg2.evaluate("() => document.documentElement.scrollWidth")
    pg2.screenshot(path=str(SHOTS / "v2-phone-theory.png"))
    pg2.click("button[data-tab='panel-app']")
    pg2.wait_for_timeout(3000)
    checks["scrollWidth_phone_app"] = pg2.evaluate("() => document.documentElement.scrollWidth")
    pg2.screenshot(path=str(SHOTS / "v2-phone-app.png"))
    b.close()

print(json.dumps(checks, indent=1))
print("console/page errors:", errors[:10] if errors else "none")
bad = [l for l in log if not l.startswith("SERVED")]
print("mirror log problems:", bad if bad else "none", f"({len(log)} served)")
