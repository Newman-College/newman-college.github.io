"""Stops the build if a page shows a mobile number or an e-mail address that is not the college's own.

Teachers' mobile numbers and personal e-mail addresses are never published: a profile shows only the teacher's
official @newmancollege.ac.in address. The college's own landlines (04862-...) are allowed.
Run after a build:  python3 tests/check_privacy.py"""
import glob, html, json, os, re, sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
# a ten-digit Indian mobile number (starting 6-9), with or without +91 and spaces or hyphens
MOBILE = re.compile(r"(?<![\d/=.-])(?:\+?91[\s-]?)?[6-9]\d{2}[\s-]?\d{2}[\s-]?\d{5}(?![\d-])|(?<![\d/=.-])(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?![\d-])")
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
OWN = ("@newmancollege.ac.in",)
# Pages where phone numbers are published on purpose: the retired teachers' numbers from the Emeritus Newman directory,
# at the college's request (30 November 2026).
PHONES_ALLOWED = {"retired.html"}
# The official phone of the Principal, Vice-Principals, Bursar, nodal officer and heads of department, at the college's
# request (3 December 2026): allowed only on that person's own profile page (faculty/...), only inside links marked
# data-official-phone, and only one number per page. Any other mobile number on any page still stops the build.
OFFICIAL = re.compile(r'<a href="tel:([^"]+)" data-official-phone>.*?</a>', re.S)
# Pages that name one office holder as the contact and may show that person's official number (4 December 2026):
# the Scholarships page (the coordinator of Scholarships and Grants).
OFFICIAL_CONTACT_PAGES = {"scholarships.html"}

# Contact details an admin has put on a page or an item in the admin panel, such as the e-mail address and phone of a
# conference, are published on purpose (2 January 2027): each is allowed only on that page's, or that item's, own address.
# They are listed after the build. They used to stop the whole website from being updated.
def _given():
    """{"pages/<slug>.html" or "news/<slug>.html": the words typed in the admin for it}"""
    path = os.environ.get("NEWMAN_DB_SNAPSHOT") or os.path.join(SITE, "..", "src", "content", "db_snapshot.json")
    try:
        with open(path, encoding="utf-8") as fh:
            snap = json.load(fh)
    except (OSError, ValueError):
        return {}
    out = {}
    for folder, rows, keys in (("pages", snap.get("pages"), ("title", "summary", "blocks")), ("news", snap.get("items"), ("title", "body", "link_url", "extra"))):
        for r in rows or []:
            if isinstance(r, dict) and r.get("slug"):
                out[f"{folder}/{r['slug']}.html"] = json.dumps([r.get(k) for k in keys], ensure_ascii=False)
    return out


GIVEN = _given()
digits = lambda t: re.sub(r"\D", "", t)[-10:]
on_purpose = []


def given(page, what, phone=False):
    """True when this page's own text in the admin has the address or number."""
    t = GIVEN.get(page, "")
    ok = bool(t) and (digits(what) in {digits(x) for x in MOBILE.findall(t)} if phone else what.lower() in t.lower())
    if ok:
        on_purpose.append(f"{page}: {what.strip()}")
    return ok


problems = []
for f in sorted(glob.glob(SITE + "/**/*.html", recursive=True)):
    raw = open(f, encoding="utf-8").read()
    # the page's name as built (retired.html), also when it is served from its own folder (retired/index.html)
    page = re.sub(r"/index\.html$", ".html", os.path.relpath(f, SITE).replace(os.sep, "/"))
    if page.startswith("faculty/") or page in OFFICIAL_CONTACT_PAGES:
        official = {re.sub(r"\D", "", t) for t in OFFICIAL.findall(raw)}
        if len(official) > 1:
            problems.append(f"{page}: more than one official phone number")
        raw = OFFICIAL.sub(" ", raw)
    # visible text only: drop scripts, styles and tags (links and image names often contain long digit runs)
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    for m in ([] if page in PHONES_ALLOWED else MOBILE.findall(text)):
        if not given(page, m, phone=True):
            problems.append(f"{page}: mobile number {m.strip()}")
    for t in re.findall(r'href="tel:([^"]+)"', raw):
        if page not in PHONES_ALLOWED and not re.sub(r"\D", "", t).startswith(("914862", "04862")) and not given(page, t, phone=True):
            problems.append(f"{page}: phone link {t}")
    for m in set(MAIL.findall(text) + re.findall(r'mailto:([^"?]+)', raw)):
        if not m.lower().endswith(OWN) and not given(page, m):
            problems.append(f"{page}: e-mail address {m}")

if problems:
    print("Privacy check failed: these pages show a mobile number or a non-college e-mail address.")
    for p in problems[:50]:
        print("  " + p)
    sys.exit(1)
print("Privacy check: no mobile numbers (except the retired teachers' page and the official numbers on office holders' profiles) or personal e-mail addresses on any page.")
if on_purpose:
    print("Contact details given in the admin for their own page: " + "; ".join(sorted(set(on_purpose))[:30]))
