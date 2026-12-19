"""Give every script and style file a version in its address, so browsers fetch the new file after each publish.

GitHub Pages tells browsers to keep files for 10 minutes, and browsers often keep style.css and main.js longer.
Without a version, a visitor can get a new page with an old main.js or style.css: new buttons then have no
styles and new features don't run. With "?v=<content hash>" the address changes whenever the file changes,
so the browser has to fetch it, while unchanged files stay cached.

Files loaded by other scripts (search-index.js, ask-data.js, ask-index.js, ask.js) are versioned first, inside the scripts
that load them, and only then are those scripts hashed, so a change anywhere reaches the page.

    python3 tools/asset_versions.py site
"""
import hashlib
import os
import re
import sys

site = sys.argv[1] if len(sys.argv) > 1 else "site"
assets = os.path.join(site, "assets")

# Leaves first: a file is hashed only after the files it loads have their versions.
ORDER = ["search-index.js", "ask-data.js", "ask-index.js", "ask.js", "main.js"]
names = sorted(n for n in os.listdir(assets) if n.endswith((".js", ".css")))
order = [n for n in ORDER if n in names] + [n for n in names if n not in ORDER]

version = {}


def ref_re(name_alt):
    # assets/<name> directly followed by a quote (so an address that already has ?v= is left alone)
    return re.compile(r"(assets/)(" + name_alt + r")(?=[\"'])")


for name in order:
    path = os.path.join(assets, name)
    if name.endswith(".js") and version:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        alt = "|".join(re.escape(n) for n in version)
        new = ref_re(alt).sub(lambda m: m.group(1) + m.group(2) + "?v=" + version[m.group(2)], text)
        if new != text:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
    with open(path, "rb") as f:
        version[name] = hashlib.sha256(f.read()).hexdigest()[:10]

alt = "|".join(re.escape(n) for n in version)
attr = re.compile(r"((?:src|href)=\"[^\"?#]*assets/)(" + alt + r")\"")
pages = 0
for d, _, files in os.walk(site):
    for fn in files:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(d, fn)
        with open(p, encoding="utf-8") as f:
            text = f.read()
        new = attr.sub(lambda m: m.group(1) + m.group(2) + "?v=" + version[m.group(2)] + '"', text)
        if new != text:
            with open(p, "w", encoding="utf-8") as f:
                f.write(new)
            pages += 1

print(f"asset versions: {len(version)} files, {pages} pages")
