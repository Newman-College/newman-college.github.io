"""Ask Newman, tried with many visitors' questions (tests/ask_questions.txt): English, Malayalam, Manglish and
misspellings. Prints each answer's first line and links, and fails if any link or #anchor it gives does not exist.
Needs Playwright and a built site:   python3 tests/ask_newman.py [site]
"""
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "site"))
QS = [l.strip() for l in open(os.path.join(HERE, "ask_questions.txt"), encoding="utf-8") if l.strip()]
PORT = 8199
# Questions about positions and the profile each answer must link to first (31 December 2026)
EXPECT = {
    "nodal officer": "faculty/bany-joy/", "fyugp nodal officer": "faculty/bany-joy/", "Who is the FYUGP nodal officer?": "faculty/bany-joy/",
    "four year ug programme nodal officer": "faculty/bany-joy/", "നോഡൽ ഓഫീസർ": "faculty/bany-joy/", "നോഡൽ ഓഫീസർ ആരാണ്": "faculty/bany-joy/",
    "iqac coordinator": "faculty/dr-anju-t-r/", "IQAC co-ordinator phone number": "faculty/dr-anju-t-r/", "ഐക്യുഎസി കോർഡിനേറ്റർ": "faculty/dr-anju-t-r/",
    "hod mathematics": "faculty/dr-sona-jose/", "maths hod": "faculty/dr-sona-jose/", "head of the department of malayalam": "faculty/dr-sr-bincy-c-j/",
    "Head, Department of Malayalam": "faculty/dr-sr-bincy-c-j/", "vice principal": "faculty/sri-biju-peter/", "research director": "faculty/dr-boney-bose/",
    "bursar": "faculty/fr-benson-n-antony/", "chief superintendent of examinations": "faculty/mr-xavier-kurian-p/", "principal": "administration/#principal",
}
ASK = """async (q) => { window.AskNewman.ask(q); await new Promise(r => setTimeout(r, 150));
  const m = [...document.querySelectorAll('.ask-msg.bot')].pop();
  return { say: [...m.querySelectorAll(':scope > p')].map(p => p.innerText).join(' '),
           links: [...m.querySelectorAll('a[href]')].map(a => [(a.querySelector('b') || a).innerText.trim(), a.getAttribute('href')]),
           sorry: m.innerText.startsWith('Sorry') }; }"""


async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", SITE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            pg = await b.new_page()
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            await pg.goto(f"http://localhost:{PORT}/", wait_until="networkidle")
            await pg.click(".ask-fab")
            await pg.wait_for_selector(".ask.open")
            await pg.evaluate("window.AskNewman.ask('warm up')")
            await pg.wait_for_timeout(1500)
            out = []
            for q in QS:
                r = await pg.evaluate(ASK, q)
                r["q"] = q
                out.append(r)
            await b.close()
    finally:
        srv.terminate()
    bad = set()
    for r in out:
        print(("✗ " if r["sorry"] else "") + r["q"], "=>", r["say"][:60], "|", " ; ".join(t[:30] for t, _ in r["links"][:8]))
        for _, h in r["links"]:
            if h.startswith(("tel:", "mailto:", "http")):
                continue
            path, _, anchor = h.partition("#")
            path = path.split("?")[0]
            f = os.path.join(SITE, path if path.endswith(".html") else path + "index.html")
            if not os.path.exists(f):
                bad.add(h)
            elif anchor and f'id="{anchor}"' not in open(f, encoding="utf-8").read():
                bad.add(h)
    wrong = [q for q, u in EXPECT.items() for r in out if r["q"] == q and (not r["links"] or r["links"][0][1] != u)]
    print(f"\n{len(out)} questions, {sum(len(r['links']) for r in out)} links, not found: {[r['q'] for r in out if r['sorry']]}")
    print("positions answered with the wrong person:", wrong or "none")
    print("broken links:", sorted(bad) or "none", "| script errors:", errors or "none")
    sys.exit(1 if bad or errors or wrong else 0)


asyncio.run(main())
