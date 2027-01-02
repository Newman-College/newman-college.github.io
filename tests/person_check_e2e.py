"""The enquiry form with the person check (Cloudflare Turnstile) switched on. Build with a Site Key first:
    NEWMAN_TURNSTILE_KEY=1x00000000000000000000AA ./build.sh && python3 tests/person_check_e2e.py
Cloudflare and the college database are stood in for, so nothing is sent anywhere."""
import functools, http.server, json, os, threading, time
from playwright.sync_api import sync_playwright
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE); http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
B = f"http://127.0.0.1:{srv.server_address[1]}/"
STUB = """window.turnstile={n:0,ready(){throw Error('Remove async/defer before using turnstile.ready()')},render(b,o){this.o=o;b.textContent='check';return 'w'},pass(){this.o.callback('tok'+(++this.n))},reset(){this.resets=(this.resets||0)+1;setTimeout(()=>this.pass(),50)}};"""
CORS = {"access-control-allow-origin": "*", "access-control-allow-headers": "*", "content-type": "application/json"}
sent, out, mode = [], [], {"cf": True}
def ok(n, c): out.append(bool(c)); print("PASS" if c else "FAIL", n)
def route(r):
    u = r.request.url
    if u.startswith(B): return r.continue_()
    if "challenges.cloudflare.com" in u: return r.fulfill(body=STUB, content_type="text/javascript") if mode["cf"] else r.abort()
    if "/functions/v1/send-message" in u:
        if r.request.method == "OPTIONS": return r.fulfill(status=200, headers=CORS, body="{}")
        sent.append(json.loads(r.request.post_data)); return r.fulfill(status=200, headers=CORS, body=json.dumps({"ok": True, "ref": "ENQ-2027-0001"}))
    r.abort()
def fill(pg):
    pg.fill("#enq-name", "Anna Mathew"); pg.fill("#enq-email", "anna@example.com"); pg.select_option("#enq-topic", "Admissions"); pg.fill("#enq-msg", "When does admission open this year?"); pg.check("#enq-consent")
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"]); pg = b.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if "Content Security Policy" in m.text else None)
    pg.route("**/*", route); pg.goto(B + "contact/")
    ok("Cloudflare is not loaded just by opening the page", not pg.evaluate("!!window.turnstile"))
    fill(pg); pg.wait_for_function("window.turnstile && window.turnstile.o")
    pg.click("#enquiry button[type=submit]")
    ok("not sent before the check is done", not sent and "check above the button" in pg.inner_text("#enquiry [data-form-status]"))
    pg.evaluate("turnstile.pass()"); pg.click("#enquiry button[type=submit]"); pg.wait_for_selector("#enquiry .form-status.success")
    ok("sent through the function with the token", sent and sent[0]["token"] == "tok1" and sent[0]["kind"] == "contact" and sent[0]["form"]["name"] == "Anna Mathew")
    ok("a new check for the next message", pg.evaluate("turnstile.resets") == 1)
    mode["cf"] = False; pg.goto(B + "contact/"); fill(pg); time.sleep(.5); pg.click("#enquiry button[type=submit]"); time.sleep(.3); pg.click("#enquiry button[type=submit]")
    ok("if Cloudflare cannot be reached, the form offers e-mail", "mailto:" in pg.inner_html("#enquiry [data-form-status]"))
    ok("no script errors or blocked content", not errs) or print(errs)
    pg.goto(B + "privacy/"); ok("the privacy policy names the check", "Turnstile" in pg.inner_text("#enquiry"))
    b.close()
raise SystemExit(0 if all(out) else 1)
