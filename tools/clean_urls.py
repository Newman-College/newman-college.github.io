"""Page addresses without ".html": every page goes into a folder of its own, so that about.html is served as about/
(about/index.html), faculty/dr-x.html as faculty/dr-x/, and so on. Run by build.sh after the pages are built:
    python3 tools/clean_urls.py site

What it does, on the built site only (the builder itself still writes x.html):
  - moves each page x.html to x/index.html (index.html and 404.html stay where they are);
  - rewrites every address in every page so that it points to the new places: links, pictures, scripts, styles,
    srcset lists, background pictures in style attributes, the old-address map of governance.html, the canonical and
    social-media addresses and the structured data; relative addresses are worked out again for the page's new depth;
  - writes a small page at each old address (x.html) that sends the visitor on to x/, keeping anything after ? or #
    (so a teacher's profile link sent before the change, profile-update.html#..., still opens the form);
  - rewrites the search index, the sitemap, the web manifest and the old-address redirects in .htaccess.
Works on any web server: a folder address ending in / is served from its index.html everywhere. On Apache, .htaccess
also answers an old .html address with a permanent redirect before the small page is reached.
"""
import html, json, os, posixpath, re, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "site"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from site_config import SITE_URL  # noqa: E402

OWN_HOSTS = {SITE_URL.split("://", 1)[1].split("/")[0], "newmancollege.ac.in", "www.newmancollege.ac.in", "newman-college.github.io"}
STAY = {"index.html", "404.html"}
# NEWMAN_NO_FORWARD=1 leaves no page at the old addresses: for a host that sends about.html to about/ by itself
# (Cloudflare Pages does), where a page at about.html would stand in the way.
FORWARD = not os.environ.get("NEWMAN_NO_FORWARD")
MOVED_MARK = '<meta name="newman-moved" content="1">'


def all_pages():
    out = []
    for dp, dn, fns in os.walk(ROOT):
        dn[:] = [d for d in dn if not d.startswith(".")]
        for fn in fns:
            if fn.endswith(".html"):
                rel = os.path.relpath(os.path.join(dp, fn), ROOT).replace(os.sep, "/")
                with open(os.path.join(dp, fn), encoding="utf-8") as f:
                    if MOVED_MARK in f.read(2000):
                        continue                      # already a forwarding page (the tool was run before)
                out.append(rel)
    return sorted(out)


PAGES = set(all_pages())
MOVE = {p: p[:-5] + "/index.html" for p in PAGES if posixpath.basename(p) not in STAY}
_clash = sorted(p for p, q in MOVE.items() if q in PAGES)
if _clash:
    sys.exit("clean_urls: a page and a folder page would share an address: " + ", ".join(_clash))


def clean(t):
    """A site path (no leading slash, no query) -> its new path. x.html -> x/, d/index.html -> d/, index.html -> ''."""
    if t in MOVE:
        return t[:-5] + "/"
    if t == "index.html":
        return ""
    if t.endswith("/index.html") and t in PAGES:
        return t[:-10]
    return t


def rel_to(new_dir, target):
    """The relative address from a page in new_dir to target (a site path; '' or ending in / for a folder)."""
    is_dir = target == "" or target.endswith("/")
    r = posixpath.relpath(target.rstrip("/") or ".", new_dir or ".")
    if is_dir:
        return "./" if r == "." else r + "/"
    return r


SPLIT = re.compile(r"^([^?#]*)(.*)$", re.S)


def fix(u, old_dir, new_dir, absolute_only=False):
    if not u or u.startswith(("#", "mailto:", "tel:", "data:", "javascript:", "blob:")):
        return u
    m = re.match(r"^(https?:)?//([^/?#]+)(/[^?#]*)?(.*)$", u, re.S)
    if m:
        if m.group(2) not in OWN_HOSTS:
            return u
        path = (m.group(3) or "/").lstrip("/")
        return f"{m.group(1) or ''}//{m.group(2)}/{clean(path)}{m.group(4)}"
    if absolute_only:
        return u
    path, rest = SPLIT.match(u).groups()
    if u.startswith("/"):
        return "/" + clean(path.lstrip("/")) + rest
    if not path:
        return u                                      # "?x" or "" stays as it is
    target = posixpath.normpath(posixpath.join(old_dir, path))
    if target.startswith(".."):
        return u
    if path.endswith("/") and target != ".":
        target += "/"
    target = "" if target == "." else target
    return rel_to(new_dir, clean(target)) + rest


ATTR = re.compile(r'(\s)(href|src|action|poster|data-href|data-full|data-small|data-src|data-mp4|data-poster|content)=(["\'])(.*?)\3', re.S)
SRCSET = re.compile(r'(\s)(srcset|imagesrcset)=(["\'])(.*?)\3', re.S)
STYLE_URL = re.compile(r"url\((&#x27;|&quot;|'|\")?(.*?)\1\)", re.S)
STYLE = re.compile(r'(\s)style=(["\'])(.*?)\2', re.S)
ROOT_ATTR = re.compile(r'data-root="([^"]*)"')
HASH_MAP = re.compile(r"data-hash-map='([^']*)'")
OWN_ABS = re.compile(r"https?://(?:%s)/[^\s\"'<>)]*" % "|".join(re.escape(h) for h in OWN_HOSTS))
SCRIPT = re.compile(r"(<script\b[^>]*>)(.*?)(</script>)", re.S | re.I)


def rewrite_page(s, old_dir, new_dir):
    def attr(m):
        u = html.unescape(m.group(4))
        v = fix(u, old_dir, new_dir, absolute_only=(m.group(2) == "content"))
        return m.group(0) if v == u else f'{m.group(1)}{m.group(2)}={m.group(3)}{html.escape(v, quote=True) if "&" in m.group(4) or "<" in v else v}{m.group(3)}'
    s = ATTR.sub(attr, s)

    def srcset(m):
        parts = []
        for item in m.group(4).split(","):
            bits = item.strip().split()
            if bits:
                bits[0] = fix(bits[0], old_dir, new_dir)
            parts.append(" ".join(bits))
        return f'{m.group(1)}{m.group(2)}={m.group(3)}{", ".join(parts)}{m.group(3)}'
    s = SRCSET.sub(srcset, s)

    def style(m):
        body = STYLE_URL.sub(lambda u: f"url({u.group(1) or ''}{fix(html.unescape(u.group(2)), old_dir, new_dir)}{u.group(1) or ''})", m.group(3))
        return f"{m.group(1)}style={m.group(2)}{body}{m.group(2)}"
    s = STYLE.sub(style, s)
    # the page's way back to the top of the site, used by the scripts
    s = ROOT_ATTR.sub(lambda m: m.group(0) if m.group(1).startswith("/") else f'data-root="{rel_to(new_dir, "") if new_dir else ""}"', s)

    # the old-address map: root-relative page paths
    def hmap(m):
        try:
            d = json.loads(html.unescape(m.group(1)))
        except ValueError:
            return m.group(0)
        d = {k: clean(v.split("#")[0]) + ("#" + v.split("#", 1)[1] if "#" in v else "") for k, v in d.items()}
        return "data-hash-map='" + html.escape(json.dumps(d, ensure_ascii=False), quote=False).replace("'", "&#x27;") + "'"
    s = HASH_MAP.sub(hmap, s)
    # structured data and anything else naming the site by its full address
    s = SCRIPT.sub(lambda m: m.group(1) + OWN_ABS.sub(lambda u: fix(u.group(0), "", "", True), m.group(2)) + m.group(3), s)
    return s


def forwarding_page(old, new):
    """The small page left at an old address: it sends the visitor to the new one, keeping ?query and #part."""
    d = posixpath.dirname(old)
    to = rel_to(d, clean(old))
    assets = rel_to(d, "assets/")
    canon = SITE_URL + "/" + clean(old)
    return (f'<!DOCTYPE html>\n<html lang="en-IN">\n<head>\n<meta charset="utf-8">\n{MOVED_MARK}\n'
            f'<meta name="robots" content="noindex">\n<title>This page has moved</title>\n'
            f'<link rel="canonical" href="{canon}">\n'
            f'<script src="{assets}moved.js" data-to="{to}"></script>\n'
            f'<meta http-equiv="refresh" content="1; url={to}">\n</head>\n'
            f'<body>\n<p>This page has moved to <a href="{to}">its new address</a>.</p>\n</body>\n</html>\n')


MOVED_JS = """/* Sends a visitor from an old page address (about.html) to the new one (about/), keeping ?query and #part. */
(function () { var s = document.currentScript, t = s && s.getAttribute('data-to'); if (t) location.replace(t + location.search + location.hash); })();
"""


def main():
    n = 0
    for p in sorted(PAGES):
        old_dir = posixpath.dirname(p)
        new = MOVE.get(p, p)
        new_dir = posixpath.dirname(new)
        with open(os.path.join(ROOT, p), encoding="utf-8") as f:
            s = f.read()
        out = rewrite_page(s, old_dir, new_dir)
        dest = os.path.join(ROOT, new)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(out)
        if p in MOVE:
            if FORWARD:
                with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
                    f.write(forwarding_page(p, new))
            else:
                os.remove(os.path.join(ROOT, p))
            n += 1
    with open(os.path.join(ROOT, "assets", "moved.js"), "w", encoding="utf-8") as f:
        f.write(MOVED_JS)

    # the search index: page addresses from the top of the site
    for si in (os.path.join(ROOT, "assets", "search-index.js"), os.path.join(ROOT, "assets", "ask-data.js")):   # and the assistant's data
      if os.path.exists(si):
          t = open(si, encoding="utf-8").read()
          t = re.sub(r'"u": ?"([^"]*)"', lambda m: '"u": "' + (lambda c: c or "./")(clean(m.group(1).split("#")[0]) + ("#" + m.group(1).split("#", 1)[1] if "#" in m.group(1) else "")) + '"', t)
          open(si, "w", encoding="utf-8").write(t)
    # the scripts' own links to the privacy page
    mj = os.path.join(ROOT, "assets", "main.js")
    if os.path.exists(mj):
        t = open(mj, encoding="utf-8").read()
        open(mj, "w", encoding="utf-8").write(t.replace("privacy.html", "privacy/"))
    # sitemap, manifest
    for fn in ("sitemap.xml", "site.webmanifest"):
        fp = os.path.join(ROOT, fn)
        if os.path.exists(fp):
            t = open(fp, encoding="utf-8").read()
            t = OWN_ABS.sub(lambda u: fix(u.group(0), "", "", True), t)
            t = t.replace('"start_url":"/index.html"', '"start_url":"/"')
            open(fp, "w", encoding="utf-8").write(t)
    # Apache: the old website's addresses go straight to the new folders
    ht = os.path.join(ROOT, ".htaccess")
    if os.path.exists(ht):
        t = open(ht, encoding="utf-8").read()
        t = re.sub(r"(RewriteRule \S+ )(/[^\s#]*?\.html)(#\S*)?( \[)",
                   lambda m: m.group(1) + "/" + clean(m.group(2).lstrip("/")) + (m.group(3) or "") + m.group(4), t)
        open(ht, "w", encoding="utf-8").write(t)
    print(f"Page addresses without .html: {n} pages moved into folders" + ("; their old addresses forward to the new ones." if FORWARD else "; no pages left at the old addresses."))


if __name__ == "__main__":
    main()
