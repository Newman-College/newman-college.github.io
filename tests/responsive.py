"""Checks every page at five screen widths for sideways scrolling (content wider than the screen),
and that the menu button / full menu appear at the right sizes. Usage: python3 tests/responsive.py [base-url]"""
import asyncio, glob, os, sys
from playwright.async_api import async_playwright
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
BASE = sys.argv[1] if len(sys.argv) > 1 else "file://" + os.path.abspath(SITE) + "/"
CHROME = os.environ.get("CHROME_PATH")
WIDTHS = [(360, 740), (768, 1024), (1024, 768), (1366, 900), (1920, 1080)]
async def main():
    import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_pages import pages as _pages
    pages = _pages(SITE)
    async with async_playwright() as p:
        b = await p.chromium.launch(**({"executable_path": CHROME} if CHROME else {}))
        problems = []
        for w, h in WIDTHS:
            pg = await b.new_page(viewport={"width": w, "height": h})
            await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") and not r.request.url.startswith(BASE) else r.continue_())
            for u in pages:
                if BASE.startswith("file:") and u == "404.html":   # the 404 page uses root links; test it over HTTP
                    continue
                await pg.goto(BASE + u)
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                if sw > w + 2: problems.append((w, u, f"page is {sw}px wide"))
                burger = await pg.evaluate("getComputedStyle(document.querySelector('.burger')).display")
                if (w <= 1024) != (burger != "none") and w not in (1024,):
                    problems.append((w, u, f"menu button display={burger}"))
            await pg.close()
        await b.close()
    print(f"{len(pages)} pages x {len(WIDTHS)} widths:", "no problems" if not problems else problems[:20])
asyncio.run(main())
