"""The built pages, for the test scripts: each page's file (about/index.html, faculty/x/index.html, index.html, 404.html),
without the small pages left at old addresses (about.html) that only forward to the new ones (tools/clean_urls.py).
Opening BASE + the file works both over http:// and from file://."""
import glob, os

MOVED = '<meta name="newman-moved" content="1">'


def pages(site):
    out = []
    for f in sorted(glob.glob(os.path.join(site, "**", "*.html"), recursive=True)):
        with open(f, encoding="utf-8") as fh:
            if MOVED in fh.read(2000):
                continue
        out.append(os.path.relpath(f, site).replace(os.sep, "/"))
    return out
