"""End-to-end test of the enquiry and grievance forms, consent-gated videos and maps, privacy settings, search and the
404 page. Serves the built site itself and stands in for the college database (submit_message), so nothing is sent
anywhere:  python3 tests/forms_e2e.py   (BASE_URL can point at another copy of the site instead)."""
import http.server, json, os, threading, time
from playwright.sync_api import sync_playwright
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=SITE, **k)
    def log_message(s, *a): pass
    def send_error(s, code, *a, **k):        # the site's own 404 page, as GitHub Pages and the college server give it
        if code != 404: return super().send_error(code, *a, **k)
        body = open(os.path.join(SITE, "404.html"), "rb").read()
        s.send_response(404); s.send_header("Content-Type", "text/html"); s.end_headers(); s.wfile.write(body)
if os.environ.get("BASE_URL"):
    B = os.environ["BASE_URL"]
else:
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    B = f"http://127.0.0.1:{srv.server_address[1]}/"
out, sent = [], []
def ok(name, cond, extra=""):
    out.append(("PASS" if cond else "FAIL", name, extra))

def database(route):
    """A stand-in for submit_message: the same answers the real one gives for these cases."""
    req = route.request
    if req.method == "OPTIONS":
        return route.fulfill(status=204, headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "POST"})
    body = json.loads(req.post_data or "{}"); f = body.get("p_form", {})
    sent.append({"url": req.url, "apikey": req.headers.get("apikey"), "body": body})
    if f.get("website"): ans = {"ok": True}
    elif (f.get("elapsed") or 0) < 3000: ans = {"ok": False, "error": "The form was sent too quickly. Please check your details and send it again."}
    elif f.get("email") == "taken@example.com": ans = {"ok": False, "error": "Please correct the highlighted fields.", "fields": {"email": "Enter an e-mail address in the form name@example.com."}}
    else: ans = {"ok": True, "ref": ("GRV" if body.get("p_kind") == "grievance" else "ENQ") + "-2026-%04d" % len(sent)}
    route.fulfill(status=200, headers={"access-control-allow-origin": "*", "content-type": "application/json"}, body=json.dumps(ans))

with sync_playwright() as p:
    br = p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}), args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, ignore_https_errors=bool(os.environ.get("IGNORE_HTTPS_ERRORS")))
    pg = ctx.new_page()
    errs, csp = [], []
    pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
    pg.on("console", lambda m: (csp if "Content Security Policy" in m.text else errs).append(m.text[:160]) if m.type in ("error", "warning") and "newmancollege.ac.in" not in m.text and "ERR_" not in m.text and "Failed to load resource" not in m.text else None)
    pg.route("**/*", lambda r: database(r) if "/rest/v1/rpc/submit_message" in r.request.url else (r.continue_() if r.request.url.startswith(B) else r.abort()))
    # ---- contact page: no third-party frame before consent
    pg.goto(B + "contact/"); pg.wait_for_load_state("networkidle")
    ok("map not loaded before consent", pg.locator(".embed.map iframe").count() == 0)
    # ---- checks in the browser
    pg.click("#enquiry button[type=submit]")
    ok("empty submit shows field errors", pg.locator("#enquiry [aria-invalid=true]").count() >= 4, str(pg.locator("#enquiry [aria-invalid=true]").count()))
    ok("focus moved to first invalid field", pg.evaluate("document.activeElement.id") == "enq-name")
    ok("error summary shown", "correct" in pg.inner_text("#enquiry [data-form-status]"))
    pg.fill("#enq-email", "not-an-email"); pg.locator("#enq-email").blur()
    ok("bad e-mail message", "name@example.com" in pg.inner_text("#enq-email-err"))
    ok("nothing sent while the form has problems", not sent)
    # ---- an enquiry sent
    pg.fill("#enq-name", "Anna Mathew"); pg.fill("#enq-email", "anna@example.com"); pg.fill("#enq-phone", "+91 98470 00000")
    pg.select_option("#enq-topic", "Admissions"); pg.fill("#enq-msg", "When does admission to the BSc Mathematics programme open this year?")
    pg.check("#enq-consent"); time.sleep(3.2)
    pg.click("#enquiry button[type=submit]")
    pg.wait_for_selector("#enquiry .form-status.success, #enquiry .form-status.error", timeout=8000)
    st = pg.inner_text("#enquiry [data-form-status]")
    ok("enquiry sent, with its reference", "has been sent" in st and "ENQ-2026-0001" in st, st[:160])
    ok("form reset after success", pg.input_value("#enq-name") == "")
    q = sent[-1] if sent else {}
    ok("sent to submit_message with the publishable key and every field", q.get("apikey", "").startswith("sb_publishable_") and q["body"]["p_kind"] == "contact"
       and q["body"]["p_form"]["topic"] == "Admissions" and q["body"]["p_form"]["consent"] == "yes" and q["body"]["p_form"]["website"] == "" and q["body"]["p_form"]["elapsed"] >= 3000, json.dumps(q)[:240])
    # ---- the database names a field
    pg.fill("#enq-name", "Anna Mathew"); pg.fill("#enq-email", "taken@example.com"); pg.select_option("#enq-topic", "Research")
    pg.fill("#enq-msg", "A second question, about research guides in Mathematics."); pg.check("#enq-consent"); time.sleep(3.2)
    pg.click("#enquiry button[type=submit]"); pg.wait_for_selector("#enquiry .form-status.error", timeout=8000)
    ok("a problem the database finds is shown at its field", "name@example.com" in pg.inner_text("#enq-email-err") and "not sent" in pg.inner_text("#enquiry [data-form-status]"))
    # ---- no connection: send by e-mail instead
    pg.route("**/rest/v1/rpc/submit_message", lambda r: r.abort())
    pg.fill("#enq-email", "anna@example.com"); pg.click("#enquiry button[type=submit]"); pg.wait_for_selector("#enquiry .form-status.info", timeout=8000)
    ok("without a connection the form offers to send it by e-mail", "mailto:principal@newmancollege.ac.in?subject=" in pg.inner_html("#enquiry [data-form-status]"))
    pg.unroute("**/rest/v1/rpc/submit_message")
    # ---- the grievance page
    pg.goto(B + "grievance/"); pg.wait_for_load_state("networkidle")
    ok("the grievance page has its form, and says who sees a grievance", pg.locator("#grievance-form").count() == 1 and "Only the Principal and the members of the committee" in pg.inner_text("main"))
    pg.click("#grievance-form button[type=submit]")
    bad = pg.locator("#grievance-form [aria-invalid=true]").count()
    ok("a grievance needs a phone number, who is writing, the topic, the grievance and both boxes ticked", bad >= 8 and pg.locator("#grv-phone[aria-invalid=true], #grv-role[aria-invalid=true], #grv-declaration[aria-invalid=true]").count() == 3, str(bad))
    pg.fill("#grv-name", "Rahul K."); pg.fill("#grv-email", "rahul@example.com"); pg.fill("#grv-phone", "+91 94470 00000")
    pg.select_option("#grv-role", "Student"); pg.fill("#grv-programme", "BCom, second year"); pg.fill("#grv-regno", "NC2201")
    pg.select_option("#grv-topic", "Fees and refunds"); pg.fill("#grv-msg", "My fee refund for the hostel has not been paid for three months.")
    pg.check("#grv-declaration"); pg.check("#grv-consent"); time.sleep(3.2)
    pg.click("#grievance-form button[type=submit]")
    pg.wait_for_selector("#grievance-form .form-status.success", timeout=8000)
    st = pg.inner_text("#grievance-form [data-form-status]"); g = sent[-1]["body"]
    ok("the grievance is registered and its reference shown", "has been registered" in st and "GRV-2026-" in st, st[:160])
    ok("with its details", g["p_kind"] == "grievance" and g["p_form"]["role"] == "Student" and g["p_form"]["regno"] == "NC2201" and g["p_form"]["declaration"] == "yes")
    pg.goto(B + "cells/#grievance"); pg.wait_for_load_state("networkidle")
    ok("the cells page sends people to the online form", pg.locator('#grievance a[href="../grievance/"]').count() == 1)
    # ---- consent embed + remember + privacy dialog
    pg.goto(B + "contact/"); pg.wait_for_load_state("networkidle")
    pg.click(".embed.map [data-embed-load]")
    ok("map loads after consent", pg.locator(".embed.map iframe").count() == 1)
    pg.reload(); pg.wait_for_load_state("networkidle")
    ok("without “always load”, the map waits again after a reload", pg.locator(".embed.map iframe").count() == 0)
    pg.check(".embed.map [data-embed-remember]"); pg.click(".embed.map [data-embed-load]")
    pg.reload(); pg.wait_for_load_state("domcontentloaded")
    ok("remembered consent loads map automatically", pg.locator(".embed.map iframe").count() == 1)
    pg.click("[data-privacy-settings]")
    ok("privacy dialog opens", pg.locator("dialog.pdlg[open]").count() == 1)
    with pg.expect_navigation():
        pg.click("dialog.pdlg input[value=ask]", no_wait_after=True)
    time.sleep(.5)
    ok("withdrawing consent removes embeds", pg.locator(".embed.map iframe").count() == 0 and pg.evaluate("localStorage.getItem('nc-external-content')") is None)
    pg.goto(B + "privacy/#settings")
    ok("privacy page settings panel", pg.locator("[data-privacy-panel] input[name=nc-ext]").count() == 2)
    # ---- lazy search
    pg.goto(B + "departments/"); pg.wait_for_load_state("networkidle")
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
    ok("no JS errors", not errs, "; ".join(errs[:5]))
    ok("no CSP violations", not csp, "; ".join(csp[:3]))
    br.close()
for r in out: print(*r)
print("passed", sum(1 for r in out if r[0] == "PASS"), "of", len(out))
