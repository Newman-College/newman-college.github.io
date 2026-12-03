"""End-to-end test of the enquiry form, consent-gated videos and maps, privacy settings, search and the 404 page.
Start a local PHP server first (see MAINTENANCE.md, "Testing"), then:  python3 tests/forms_e2e.py
MAIL_LOG must point at the file that the test sendmail script writes."""
import json, time, re, os
from playwright.sync_api import sync_playwright
B = os.environ.get("BASE_URL", "http://127.0.0.1:8090/")
MAIL_LOG = os.environ.get("MAIL_LOG", "/tmp/newman-mail.log")
out = []
def ok(name, cond, extra=""):
    out.append(("PASS" if cond else "FAIL", name, extra)); 
with sync_playwright() as p:
    br = p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}), args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, ignore_https_errors=bool(os.environ.get("IGNORE_HTTPS_ERRORS")))
    pg = ctx.new_page()
    errs, csp = [], []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    pg.on("console", lambda m: (csp if "Content Security Policy" in m.text else errs).append(m.text[:160]) if m.type in ("error", "warning") and "newmancollege.ac.in" not in m.text and "ERR_" not in m.text and "Failed to load resource" not in m.text else None)
    pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(B) else r.abort())
    # ---- contact page: no third-party frame before consent
    pg.goto(B + "contact.html"); pg.wait_for_load_state("networkidle")
    ok("map not loaded before consent", pg.locator(".embed.map iframe").count() == 0)
    # ---- frontend validation
    pg.click("#enquiry button[type=submit]")
    ok("empty submit shows field errors", pg.locator("#enquiry [aria-invalid=true]").count() >= 4, str(pg.locator("#enquiry [aria-invalid=true]").count()))
    ok("focus moved to first invalid field", pg.evaluate("document.activeElement.id") == "enq-name")
    ok("error summary shown", "correct" in pg.inner_text("[data-form-status]"))
    pg.fill("#enq-email", "not-an-email"); pg.locator("#enq-email").blur()
    ok("bad e-mail message", "name@example.com" in pg.inner_text("#enq-email-err"))
    # ---- successful submission
    pg.fill("#enq-name", "Anna Mathew"); pg.fill("#enq-email", "anna@example.com"); pg.fill("#enq-phone", "+91 98470 00000")
    pg.select_option("#enq-topic", "Admissions"); pg.fill("#enq-msg", "When does admission to the BSc Mathematics programme open this year?")
    pg.check("#enq-consent"); time.sleep(3.2)
    pg.click("#enquiry button[type=submit]")
    pg.wait_for_selector(".form-status.success, .form-status.error", timeout=8000)
    st = pg.inner_text("[data-form-status]")
    ok("enquiry sent (success state)", "has been sent" in st, st[:140])
    ok("form reset after success", pg.input_value("#enq-name") == "")
    mail = open(MAIL_LOG).read() if os.path.exists(MAIL_LOG) else ""
    ok("mail delivered to office with Reply-To", "To: principal@newmancollege.ac.in" in mail and "Reply-To: anna@example.com" in mail and "BSc Mathematics" in mail)
    # ---- server-side validation (bypass frontend)
    r = pg.evaluate("""async () => { const t = await (await fetch('enquiry.php?token=1')).json(); await new Promise(r => setTimeout(r, 3100));
        const fd = new FormData(); fd.set('token', t.token); fd.set('elapsed', '5000'); fd.set('name', 'X<script>'); fd.set('email', 'a@b.c\\nBcc: x@y.z');
        fd.set('topic', 'Hacking'); fd.set('message', 'short'); const r = await fetch('enquiry.php', {method: 'POST', body: fd}); return [r.status, await r.json()]; }""")
    ok("server rejects bad input (400 + field errors)", r[0] == 400 and set(r[1].get("fields", {})) >= {"name", "email", "topic", "message", "consent"}, json.dumps(r)[:200])
    r = pg.evaluate("""async () => { const t = await (await fetch('enquiry.php?token=1')).json(); await new Promise(r => setTimeout(r, 3100));
        const fd = new FormData(); fd.set('token', t.token); fd.set('elapsed', '5000'); fd.set('website', 'http://spam'); fd.set('name', 'Bot');
        const r = await fetch('enquiry.php', {method: 'POST', body: fd}); const a = [r.status, await r.json()];
        const fd2 = new FormData(); fd2.set('token', t.token); fd2.set('elapsed', '5000'); const r2 = await fetch('enquiry.php', {method: 'POST', body: fd2}); return [a, r2.status]; }""")
    ok("honeypot silently accepted, nothing sent", r[0][0] == 200 and r[0][1]["ok"] and open(MAIL_LOG).read().count("===") == 1)
    ok("token cannot be reused", r[1] == 403)
    r = pg.evaluate("""async () => { const fd = new FormData(); fd.set('token', '1700000000.aaaaaaaaaaaaaaaaaaaaaaaa.' + 'a'.repeat(64)); const r = await fetch('enquiry.php', {method:'POST', body: fd}); return r.status; }""")
    ok("forged token rejected", r == 403)
    # cross-origin POST
    import urllib.request
    import ssl
    req = urllib.request.Request(B + "enquiry.php", data=b"name=x", headers={"Origin": "https://evil.example"}, method="POST")
    try: code = urllib.request.urlopen(req, context=ssl._create_unverified_context()).status
    except urllib.error.HTTPError as e: code = e.code
    ok("cross-origin POST refused", code == 403, str(code))
    # rate limit: 4 more good messages then the 6th is refused
    codes = pg.evaluate("""async () => { const out = []; for (let i = 0; i < 5; i++) { const t = await (await fetch('enquiry.php?token=1')).json(); await new Promise(r => setTimeout(r, 3050));
        const fd = new FormData(); fd.set('token', t.token); fd.set('elapsed', '5000'); fd.set('name', 'Rate Test'); fd.set('email', 'r@example.com'); fd.set('topic', 'General enquiry');
        fd.set('message', 'Testing the hourly limit ' + i); fd.set('consent', 'yes'); const r = await fetch('enquiry.php', {method: 'POST', body: fd}); out.push(r.status); } return out; }""")
    ok("rate limit after 5 per hour", codes[-1] == 429 and codes[:4] == [200] * 4, str(codes))
    # ---- consent embed + remember + privacy dialog
    pg.click(".embed.map [data-embed-load]")
    ok("map loads after consent", pg.locator(".embed.map iframe").count() == 1)
    pg.goto(B + "index.html"); pg.wait_for_load_state("networkidle")
    ok("home reel not loaded without remembered consent", pg.locator(".reel iframe").count() == 0)
    pg.check(".reel [data-embed-remember]"); pg.click(".reel [data-embed-load]")
    pg.goto(B + "contact.html"); pg.wait_for_load_state("domcontentloaded")
    ok("remembered consent loads map automatically", pg.locator(".embed.map iframe").count() == 1)
    pg.click("[data-privacy-settings]")
    ok("privacy dialog opens", pg.locator("dialog.pdlg[open]").count() == 1)
    with pg.expect_navigation():
        pg.click("dialog.pdlg input[value=ask]", no_wait_after=True)
    time.sleep(.5)
    ok("withdrawing consent removes embeds", pg.locator(".embed.map iframe").count() == 0 and pg.evaluate("localStorage.getItem('nc-external-content')") is None)
    pg.goto(B + "privacy.html#settings")
    ok("privacy page settings panel", pg.locator("[data-privacy-panel] input[name=nc-ext]").count() == 2)
    # ---- lazy search
    pg.goto(B + "departments.html"); pg.wait_for_load_state("networkidle")
    ok("search index not loaded on page load", pg.evaluate("!window.SEARCH_INDEX"))
    pg.keyboard.press("/"); pg.fill("#sq", "mathematics"); pg.wait_for_selector("#sres a", timeout=5000)
    ok("search works after lazy load", pg.locator("#sres a").count() > 0)
    pg.keyboard.press("Escape")
    # ---- 404
    resp = pg.goto(B + "departments/old-page.html")
    ok("404 status and page", resp.status == 404 and "page not found" in pg.inner_text("h1").lower())
    ok("404 styled (CSS loaded from root)", pg.evaluate("getComputedStyle(document.querySelector('.header')).position") in ("sticky", "fixed", "relative"))
    pg.fill("#nf-q", "physics"); pg.press("#nf-q", "Enter"); pg.wait_for_selector("#sres a", timeout=5000)
    ok("404 search works", pg.locator("#sres a").count() > 0)
    # ---- static host without PHP: mailto fallback
    ok("no JS errors", not errs, "; ".join(errs[:5]))
    ok("no CSP violations", not csp, "; ".join(csp[:3]))
    br.close()
for r in out: print(*r)
print("passed", sum(1 for r in out if r[0] == "PASS"), "of", len(out))
