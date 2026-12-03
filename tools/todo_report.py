"""Lists every “To be added” placeholder on the built site, page by page, so departments know what to send.
Run after a build:  python3 tools/todo_report.py > CONTENT-TODO.md"""
import glob, html, os, re, collections
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
rows = collections.OrderedDict()
PROFILE_SECTIONS = [("education", "education"), ("experience", "experience"), ("interests", "research interests"),
                    ("publications", "publications"), ("projects", "projects and grants"), ("supervision", "research supervision"),
                    ("awards", "awards and honours"), ("roles", "academic roles and memberships"),
                    ("activities", "talks, training and other activities")]
for f in sorted(glob.glob(SITE + "/**/*.html", recursive=True)):
    s = open(f, encoding="utf-8").read()
    s = s[s.find("<main"):s.find("</main>")]
    items = []
    for m in re.finditer(r'<div class="todo"[^>]*>(.*?)</div>|<span class="todo-inline">(.*?)</span>|<p class="muted-line"[^>]*>(.*?)</p>', s, re.S):
        t = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1) or m.group(2) or m.group(3)))
        t = re.sub(r"\s+", " ", t).strip()
        t = re.sub(r"^To be added\.?\s*", "", t)
        if t and t not in items:
            items.append(t)
    if os.path.relpath(f, SITE).startswith("faculty/"):
        # headings with no information are left off a profile page, so list the ones a page does not have
        have = set(re.findall(r'<section id="([a-z-]+)"><h2>', s))
        miss = [t for k, t in PROFILE_SECTIONS if k not in have]
        if 'Academic profiles</h2>' not in s:
            miss.append("academic profile links (Google Scholar, ORCID, Vidwan, Scopus)")
        if miss:
            items.append("Not yet on the page: " + ", ".join(miss))
    if items:
        rows[os.path.relpath(f, SITE)] = items
total = sum(len(v) for v in rows.values())
print("# Content still to be supplied\n")
print(f"Generated from the built site. {total} items on {len(rows)} pages. Each item shows as a dashed “To be added” box or note on the page; on faculty profiles, headings with no information are left out and listed here instead.\n")
groups = collections.OrderedDict((k, []) for k in ("College pages", "Departments and schools", "Faculty profiles", "Clubs", "News"))
for page, items in rows.items():
    g = ("Departments and schools" if page.startswith(("departments/", "schools/")) else "Faculty profiles" if page.startswith("faculty/")
         else "Clubs" if page.startswith("clubs/") else "News" if page.startswith("news/") else "College pages")
    groups[g].append((page, items))
for g, pages in groups.items():
    if not pages: continue
    print(f"\n## {g} ({len(pages)} pages)\n")
    for page, items in pages:
        print(f"- **{page}**")
        for t in items:
            print(f"  - {t}")
