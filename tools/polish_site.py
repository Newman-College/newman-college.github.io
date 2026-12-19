"""Last build step: removes working notes that should not appear on the public site.
Content gaps are tracked in CONTENT-TODO.md instead."""
import glob, hashlib, os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "site"
SUBS = [
    (r"Modelled on Nirmala College \(Autonomous\), Muvattupuzha\.\s*", ""),
    (r"\s*Intake for each programme is to be added\.?", ""),
    (r"\s*Seats in each programme are to be added\.?", ""),
    (r"\s*The full text of this announcement is to be added\.?", ""),
    (r"To be added after each meeting:[^<]*", ""),
    (r"\[To be added: period set with the hosting provider\]", "a limited period"),
    (r"\s*\[To be added: college to confirm this period\]", ""),
    (r"\[To be added: name and designation\],?\s*", ""),
    (r"\[To be added: place of jurisdiction\]", "Thodupuzha"),
    (r"To be added:[^<]*", ""),
    (r"\s*Amounts to be added\.?", ""),
    (r"\s*Dates to be added when the calendar is approved\.?", ""),
    (r">\s*(To be added|To be fixed|Title to be added)\s*<", ">—<"),
    (r"— Title to be added", "—"),
]
# Paragraphs of prose are justified (class "j", see style.css); names, titles, short lines and lines broken with <br>
# (addresses, contact details) are not, because justifying a short line stretches the spaces between its words.
PARA = re.compile(r"<p(\s[^>]*)?>(.*?)</p>", re.S)
MIN_CHARS = 160


def mark_prose(m):
    attrs, inner = m.group(1) or "", m.group(2)
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner)).strip()
    if len(text) < MIN_CHARS or "<br" in inner or re.search(r'class="[^"]*\bj\b', attrs):
        return m.group(0)
    if 'class="' in attrs:
        attrs = attrs.replace('class="', 'class="j ', 1)
    else:
        attrs += ' class="j"'
    return f"<p{attrs}>{inner}</p>"


# Photographs get a version mark from their contents (photo.jpg?v=1a2b3c4d), so a replaced photograph shows at once
# instead of the copy a visitor's browser saved earlier under the same name.
PHOTO = re.compile(r"""((?:\.\./)*)(assets/photos/[^"'?#\s<>]+\.(?:jpe?g|png|webp))(?=["'])""")
_ver = {}
def version(rel):
    if rel not in _ver:
        f = os.path.join(root, rel)
        _ver[rel] = hashlib.md5(open(f, "rb").read()).hexdigest()[:8] if os.path.isfile(f) else ""
    return _ver[rel]
def mark_photo(m):
    v = version(m.group(2))
    return m.group(0) + ("?v=" + v if v else "")


# The same marks on the photographs the style sheet names (the home page's front-gate photo), so that a page's
# <link rel="preload"> and the style sheet ask for one and the same address and the photo is downloaded once.
CSS_PHOTO = re.compile(r"""(url\(["']?)(photos/[^"')?#\s]+\.(?:jpe?g|png|webp))(?=["')])""")
css = os.path.join(root, "assets", "style.css")
if os.path.isfile(css):
    c = open(css, encoding="utf-8").read()
    c2 = CSS_PHOTO.sub(lambda m: m.group(0) + ("?v=" + version("assets/" + m.group(2)) if version("assets/" + m.group(2)) else ""), c)
    if c2 != c:
        open(css, "w", encoding="utf-8").write(c2)

n = 0
for p in glob.glob(f"{root}/**/*.html", recursive=True):
    s = open(p, encoding="utf-8").read(); t = s
    for a, b in SUBS:
        t = re.sub(a, b, t)
    t = PARA.sub(mark_prose, t)
    t = PHOTO.sub(mark_photo, t)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1
print(f"Polished {n} pages.")
