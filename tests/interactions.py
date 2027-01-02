import os, glob, json
from playwright.sync_api import sync_playwright
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
base = "file://" + os.path.abspath(SITE) + "/"
import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_pages import pages as _pages
pages = [x for x in _pages(SITE) if not x.endswith("404.html")]
res = {"pages": 0, "tabs": 0, "subtabs": 0, "ftabs": 0, "sorts": 0, "zoom": 0, "fail": [], "errors": []}
with sync_playwright() as p:
    br = p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}), args=["--no-sandbox"])
    pg = br.new_context(viewport={"width": 1366, "height": 900}).new_page()
    pg.on("pageerror", lambda ex: res["errors"].append((pg.url.split("site/")[-1], str(ex)[:120])))
    pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("file:") else r.continue_())
    for u in pages:
        pg.goto(base + u); pg.wait_for_timeout(40); res["pages"] += 1
        # page tabs (panels)
        tabs = pg.eval_on_selector_all(".tabbar [data-tab]", "els => els.map(e => e.dataset.tab)")
        for t in tabs:
            pg.locator(f'[data-tab="{t}"]:visible').first.click(); res["tabs"] += 1
            ok = pg.evaluate(f"""() => {{ const p = document.getElementById('{t}'); if (!p) return 'missing';
                 const vis = p.offsetParent !== null && getComputedStyle(p).display !== 'none'; const txt = p.innerText.trim().length;
                 const others = [...document.querySelectorAll('.panel')].filter(x => x !== p && getComputedStyle(x).display !== 'none').length;
                 return vis && txt > 30 && others === 0 ? 'ok' : `vis=${{vis}} txt=${{txt}} others=${{others}}`; }}""")
            if ok != "ok": res["fail"].append((u, "tab " + t, ok))
        # sub tabs
        n = pg.evaluate("document.querySelectorAll('[data-subtabs]').length")
        for wi in range(n):
            nb = pg.evaluate(f"document.querySelectorAll('[data-subtabs]')[{wi}].querySelectorAll('button').length")
            for bi in range(nb):
                vis = pg.evaluate(f"""() => {{ const w = document.querySelectorAll('[data-subtabs]')[{wi}]; const b = w.querySelectorAll('button')[{bi}];
                    if (b.offsetParent === null) return 'hidden-button';
                    b.click(); const subs = w.nextElementSibling.querySelectorAll('.sub'); const s = subs[{bi}];
                    return s && getComputedStyle(s).display !== 'none' && s.innerText.trim().length > 5 ? 'ok' : 'sub not shown'; }}""")
                res["subtabs"] += 1
                if vis not in ("ok", "hidden-button"): res["fail"].append((u, f"subtab {wi}.{bi}", vis))
        # filter tabs
        ft = pg.eval_on_selector_all(".ftable [data-ftab]", "els => els.map(e => e.dataset.ftab)")
        for t in ft:
            pg.click(f'.ftable [data-ftab="{t}"]'); res["ftabs"] += 1
            st = pg.evaluate("""() => { const w = document.querySelector('.ftable'); const c = +w.querySelector('[data-count]').textContent;
                const shown = [...w.querySelectorAll('tbody tr:not(.empty)')].filter(r => r.style.display !== 'none').length;
                const emp = w.querySelector('tr.empty'); const empShown = emp && emp.style.display !== 'none';
                return (c === shown && (c > 0 ? !empShown : empShown)) ? 'ok' : `count=${c} shown=${shown} empty=${empShown}`; }""")
            if st != "ok": res["fail"].append((u, "ftab " + t, st))
        # sortable headers
        hs = pg.evaluate("document.querySelectorAll('.ftable th[data-sort]').length")
        for hi in range(hs):
            pg.evaluate(f"document.querySelectorAll('.ftable th[data-sort]')[{hi}].click()"); res["sorts"] += 1
        # photo viewer on first zoomable avatar
        if pg.evaluate("!!document.querySelector('[data-zoom]')"):
            pg.evaluate("document.querySelector('[data-zoom]').click()"); res["zoom"] += 1
            if not pg.evaluate("document.querySelector('.lightbox').classList.contains('open')"): res["fail"].append((u, "zoom", "did not open"))
            pg.keyboard.press("Escape")
    # mega menu items open
    pg.goto(base + "index.html")
    for i in range(7):
        pg.click(f".nav > ul > li:nth-child({i+1}) > button"); pg.wait_for_timeout(60)
        if not pg.evaluate(f"getComputedStyle(document.querySelector('.nav > ul > li:nth-child({i+1}) .mega')).display !== 'none'"): res["fail"].append(("index.html", f"mega {i}", "not shown"))
    br.close()
print(json.dumps({k: v for k, v in res.items() if k not in ("fail", "errors")}))
print("FAIL", len(res["fail"]), res["fail"][:20]); print("JS ERRORS", len(res["errors"]), res["errors"][:5])
