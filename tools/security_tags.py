"""Put the website's security policy inside every page, and check it.

GitHub Pages cannot send security headers, so the same Content-Security-Policy that src/pages_legal.py writes for other
hosts goes into a <meta> tag at the top of each page: scripts run only from this website, data goes only to this website
and the college database, and only the listed sites can be shown in a frame. A <meta> policy cannot carry
frame-ancestors (which stops other sites from framing these pages); assets/a11y-init.js does that job.

Stops the build if a page has a script written inside it, an on... attribute or a javascript: address, since the policy
would block them.

    python3 tools/security_tags.py site
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from site_config import CSP

site = sys.argv[1] if len(sys.argv) > 1 else "site"
policy = "; ".join(p.strip() for p in CSP.split(";") if not p.strip().startswith("frame-ancestors"))
TAG = f'<meta http-equiv="Content-Security-Policy" content="{html.escape(policy)}">\n'
REFERRER = '<meta name="referrer" content="strict-origin-when-cross-origin">\n'
CHARSET = '<meta charset="utf-8">\n'
n, bad = 0, []
for folder, _, names in os.walk(site):
    for name in names:
        if not name.endswith(".html"):
            continue
        path = os.path.join(folder, name)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", text, re.S | re.I):
            data = re.search(r'type="application/(?:ld\+)?json"', m.group(1))
            if not data and m.group(2).strip():
                bad.append(f"{path}: a script written inside the page")
        tags = re.sub(r"<script\b.*?</script>", "", text, flags=re.S | re.I)
        if re.search(r"<[a-z][^<>]*\son[a-z]+\s*=\s*[\"']", tags, re.I):
            bad.append(f"{path}: an on... attribute")
        if re.search(r"(?:href|src|action)\s*=\s*[\"']\s*javascript:", tags, re.I):
            bad.append(f"{path}: a javascript: address")
        if CHARSET not in text:
            bad.append(f"{path}: no charset line to put the policy after")
            continue
        if 'http-equiv="Content-Security-Policy"' not in text:
            extra = TAG + ("" if 'name="referrer"' in text else REFERRER)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text.replace(CHARSET, CHARSET + extra, 1))
        n += 1
if bad:
    raise SystemExit("Security policy: fix these pages:\n  " + "\n  ".join(bad[:20]))
print(f"Security policy: in {n} pages.")
