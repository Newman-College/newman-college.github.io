import os, re, html, collections, sys
root=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"); bad=[]; off=collections.Counter()
MOVED='<meta name="newman-moved" content="1">'
def name(path):
    """The page's name as built: about.html, also when it is served from its own folder (about/index.html)."""
    return re.sub(r"/index\.html$", ".html", os.path.relpath(path, root).replace(os.sep, "/"))
def target(full):
    """A link to a folder (about/) opens its index.html."""
    return os.path.join(full, "index.html") if os.path.isdir(full) else full
for dp, dn, fns in os.walk(root):
    for fn in fns:
        if not fn.endswith(".html"): continue
        path=os.path.join(dp,fn); s=open(path,encoding="utf-8").read()
        prod = os.environ.get("NEWMAN_STAGING", "") == ""
        moved = MOVED in s                                   # the small page left at an old address (tools/clean_urls.py)
        if "{R}" in s: bad.append((path, "{R} left in page"))
        if prod and not moved and name(path) not in ("404.html", "profile-update.html") and "noindex" in s: bad.append((path, "noindex in production"))
        if not prod and "noindex" not in s: bad.append((path, "missing noindex in staging"))
        for h in re.findall(r'<a [^>]*href="(https?://(?:www\.)?newmancollege\.ac\.in[^"]*)"', s):
            if not re.search(r"\.(pdf|docx?|jpe?g|png)$", h, re.I): off[h]+=1
        for href in re.findall(r'(?:href|src)="([^"]+)"', s):
            href=html.unescape(href)
            if href.startswith(("http","mailto:","tel:","data:")): continue
            if href.startswith("#"):
                if href!="#" and f'id="{href[1:]}"' not in s: bad.append((path,href))
                continue
            base = root if href.startswith("/") else dp
            full=target(os.path.normpath(os.path.join(base,href.lstrip("/").split("#")[0].split("?")[0])))
            if not os.path.exists(full): bad.append((path,href)); continue
            if "#" in href and full.endswith(".html") and f'id="{href.split("#")[1]}"' not in open(full,encoding="utf-8").read(): bad.append((path,href))
print("broken links:", len(set(bad)), sorted(set(bad))[:15])
if off: print("links to pages on the old website:", len(off))

# assets referenced from CSS
css=open(os.path.join(root,"assets","style.css"),encoding="utf-8").read()
for u in re.findall(r"url\(([^)]+)\)", css):
    u=u.strip("'\"")
    if u.startswith(("data:","http")) or u == "x.webp": continue
    if not os.path.exists(os.path.normpath(os.path.join(root,"assets",u))): print("CSS missing:", u)
# every page has one h1, a title, a description and a canonical link
issues=collections.Counter()
for dp, dn, fns in os.walk(root):
    for fn in fns:
        if not fn.endswith(".html"): continue
        s=open(os.path.join(dp,fn),encoding="utf-8").read()
        if MOVED in s: continue                    # an old address that forwards to the page's folder
        if name(os.path.join(dp,fn)) == "profile-update.html": continue   # the teachers' private form: built by its script, never indexed
        if s.count("<h1")!=1: issues["h1 count != 1: "+os.path.join(dp,fn)]+=1
        if '<meta name="description"' not in s: issues["no description"]+=1
        if fn!="404.html" and '<link rel="canonical"' not in s: issues["no canonical"]+=1
        if re.search(r"\son[a-z]+=\"", s): issues["inline event handler: "+fn]+=1
        # a data block (application/json, ld+json) is not run, so the Content-Security-Policy allows it
        if re.search(r"<script(?![^>]*\b(src|type=\"application/(ld\+)?json\"))[^>]*>", s): issues["inline script: "+name(os.path.join(dp,fn))]+=1
        if "http://" in re.sub(r'xmlns(:\w+)?="http://[^"]*"|http://www\.w3\.org[^"]*', "", s): issues["http:// link: "+fn]+=1
print("page checks:", dict(issues) or "all pass")
