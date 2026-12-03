"""Browser QA for the revised page (Python Playwright + CDN mirror).

Mirrors tests/page_check.js checks, plus: Theory-first order assertion,
TOC presence and fragment navigation, native <progress> assertion, landing
guided-look values (EMAT 10 -> 5 K changes the LP metric), chart geometry,
desktop + 390 px screenshots. Project record, not page content.
"""
import sys, time
sys.path.insert(0, "/home/hatch/workspace/wasm-verify")
import cdn_mirror
from playwright.sync_api import sync_playwright

URL = "http://localhost:8766/heat-exchanger-network-standalone-v2.html"
OUT = "/home/hatch/workspace/hen-flow-update-2026-12-03/heat-exchanger-network/shots"
errors, log = [], []

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1400, "height": 1000})
    page = ctx.new_page()
    cdn_mirror.install(page, log)
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.on("console", lambda m: errors.append(f"console: {m.text}") if m.type == "error" else None)
    page.goto(URL, wait_until="load")
    page.wait_for_function("document.getElementById('m-lp').textContent.includes('$/yr')", timeout=60000)
    page.wait_for_function(r"/\d/.test(document.getElementById('m-mi').textContent)", timeout=60000)
    cards = page.eval_on_selector(".metrics", "e => e.innerText.replace(/\s+/g,' ')")
    print("cards:", cards)
    # Theory-first: first tab button is Theory and its panel is visible, App hidden
    first_tab = page.eval_on_selector("nav.tabs button", "e => e.dataset.tab")
    vis = page.evaluate("({theory: !document.getElementById('panel-theory').hidden, app: !document.getElementById('panel-app').hidden})")
    print("first tab:", first_tab, "visible:", vis)
    assert first_tab == "panel-theory" and vis["theory"] and not vis["app"], "Theory-first order failed"
    # TOCs present with links; fragment navigation to a mid-Theory section
    tocs = page.evaluate("Array.from(document.querySelectorAll('nav.toc')).map(n => n.querySelectorAll('a').length)")
    print("TOC link counts (theory, walkthrough, rust):", tocs)
    assert tocs[0] >= 10 and tocs[1] >= 11, "TOC missing or incomplete"
    page.click('nav.toc a[href="#5-fewest-matches-the-milp"]')
    page.wait_for_timeout(400)
    print("fragment after TOC click:", page.evaluate("location.hash"))
    page.screenshot(path=f"{OUT}/01-theory.png", full_page=False)
    # landing guided look: EMAT 10 -> 5 K lowers the LP target
    lp10 = page.eval_on_selector("#m-lp", "e => e.textContent")
    page.click('[data-tab="panel-app"]')
    page.fill("#in-emat", "5")
    page.wait_for_function("document.getElementById('m-lp').textContent !== '' && !document.getElementById('m-lp').textContent.includes('69')", timeout=60000)
    lp5 = page.eval_on_selector("#m-lp", "e => e.textContent")
    print("LP target at EMAT 10:", lp10, "-> at EMAT 5:", lp5)
    page.fill("#in-emat", "10")
    page.wait_for_timeout(1500)
    page.screenshot(path=f"{OUT}/02-app.png", full_page=False)
    # sequential steps
    page.click('[data-tab="sub-seq"]')
    page.click("#seq-go")
    page.wait_for_function("document.getElementById('seq-status').textContent === 'Done.'", timeout=180000)
    print("seq done:", page.eval_on_selector("#seq-units p", "e => e.innerText")[:120])
    # optimizer short run + native progress assertion
    page.click('[data-tab="sub-sa"]')
    tag = page.eval_on_selector("#sa-bar", "e => e.tagName")
    print("sa-bar element:", tag)
    assert tag == "PROGRESS", "SA progress is not a native <progress>"
    page.fill("#sa-iters", "80"); page.fill("#sa-epochs", "2")
    page.click("#sa-go")
    page.wait_for_function(r"/Best TAC|No feasible|Failed/.test(document.getElementById('sa-status').textContent)", timeout=180000)
    print("SA:", page.eval_on_selector("#sa-status", "e => e.textContent"))
    print("sa-bar value:", page.eval_on_selector("#sa-bar", "e => e.value"))
    page.screenshot(path=f"{OUT}/03-sa.png", full_page=False)
    # every top tab renders
    for tab in ["panel-theory", "panel-python", "panel-rust", "panel-compare", "panel-perf", "panel-bench"]:
        page.click(f'[data-tab="{tab}"]'); page.wait_for_timeout(500)
        hidden = page.evaluate(f"document.getElementById('{tab}').hidden")
        assert not hidden, f"{tab} did not show"
    page.click('[data-tab="panel-python"]')
    page.screenshot(path=f"{OUT}/04-python.png", full_page=False)
    # live Python run (Pyodide via mirror)
    page.wait_for_function("!document.getElementById('wt-live').disabled", timeout=300000)
    page.click("#wt-live")
    page.wait_for_function(r"/re-ran live|failed/.test(document.getElementById('wt-status').textContent)", timeout=300000)
    print("walkthrough live:", page.eval_on_selector("#wt-status", "e => e.textContent"))
    cell_err = page.eval_on_selector_all(".wt-out pre.err", "els => els.map(x => x.textContent.slice(0,150))")
    if cell_err: errors.append("walkthrough cell errors: " + " | ".join(cell_err))
    # chart geometry on App
    page.click('[data-tab="panel-app"]'); page.wait_for_timeout(800)
    geo = page.evaluate("""() => { const out = []; document.querySelectorAll('#panel-app .chart svg.main-svg').forEach(s => { const r = s.getBoundingClientRect(); out.push([Math.round(r.width), Math.round(s.parentElement.getBoundingClientRect().width)]); }); return out; }""")
    print("chart svg/container widths:", geo)
    # phone width
    phone = browser.new_page(viewport={"width": 390, "height": 844})
    cdn_mirror.install(phone, log)
    phone.on("pageerror", lambda e: errors.append(f"phone pageerror: {e}"))
    phone.goto(URL, wait_until="load")
    phone.wait_for_timeout(3000)
    for tab in ["panel-theory", "panel-app", "panel-python", "panel-bench"]:
        phone.click(f'[data-tab="{tab}"]'); phone.wait_for_timeout(400)
        sw = phone.evaluate("[document.documentElement.scrollWidth, document.body.scrollWidth]")
        print("phone", tab, "scrollWidth", sw)
        if max(sw) > 392: errors.append(f"horizontal scroll at 390 px on {tab}: {sw}")
    phone.click('[data-tab="panel-theory"]')
    phone.screenshot(path=f"{OUT}/05-phone-theory.png")
    browser.close()

bad = [l for l in log if not l.startswith("SERVED")]
print("CDN mirror log lines:", len(log), "non-SERVED:", bad[:3])
print("ERRORS:" if errors else "no page or console errors")
for e in errors: print(" ", e)
sys.exit(1 if errors else 0)
