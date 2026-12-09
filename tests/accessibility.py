"""Accessibility audit of every page with axe-core."""
# axe-core on every page of the site (WCAG 2.0/2.1/2.2 A and AA + best practice), served over HTTP
import asyncio, sys, glob, os
from playwright.async_api import async_playwright
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"); BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8090/"
AXE = open(os.environ.get("AXE_JS", "node_modules/axe-core/axe.min.js")).read()   # npm install axe-core
import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_pages import pages as _pages
pages = _pages(SITE)
async def main():
    agg = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}))
        pg = await (await b.new_context(bypass_csp=True, ignore_https_errors=True, viewport={"width": 1366, "height": 900})).new_page()
        await pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith(BASE) else r.continue_())
        for u in pages:
            await pg.goto(BASE + u); await pg.wait_for_timeout(150)
            await pg.add_script_tag(content=AXE)
            res = await pg.evaluate("async () => (await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}})).violations.map(v => ({id: v.id, impact: v.impact, n: v.nodes.length, ex: v.nodes.slice(0,2).map(n => n.target.join(' ') + ' :: ' + n.failureSummary.slice(0,200))}))")
            for v in res:
                a = agg.setdefault(v["id"], {"impact": v["impact"], "pages": {}, "ex": v["ex"]})
                a["pages"][u] = v["n"]
        await b.close()
    print("pages audited:", len(pages))
    for k, v in sorted(agg.items(), key=lambda kv: -sum(kv[1]["pages"].values())):
        print(f'{k} [{v["impact"]}] {sum(v["pages"].values())} nodes on {len(v["pages"])} pages: {list(v["pages"])[:4]}')
        for x in v["ex"]: print("     ", x[:240])
    if not agg: print("no violations")
asyncio.run(main())
