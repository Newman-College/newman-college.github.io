# -*- coding: utf-8 -*-
"""Publications and talks: one format on every profile (src/profile_format.py).
Checks that every entry reads cleanly (no doubled or stray punctuation, one full stop at the end), that the
tidying can be run again without changing anything, and that the admin panel's preview gives the same line
(admin/app/lib.js formatPub and formatTalk, when the admin panel is next to this folder)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import build                      # noqa: E402
import profile_format as PF       # noqa: E402

BAD = re.compile(r",,|\.\.(?!\.)|\s,|,\.|\.,\S|;\.|\s\.$|\?\.$|,\s*$|\s{2,}")
# Two kinds of problem. A line as typed by a teacher that does not read cleanly (content) is reported, shown in the
# admin panel (site/assets/format-problems.json) and published anyway, so that one entry does not stop the website from
# updating (college, 13 December 2026); anything else (the tidying itself, the admin preview disagreeing with the
# website) stops the build. NEWMAN_STRICT_FORMAT=1 makes content problems stop it too.
problems, pubs, talks = [], [], []
content = []          # (where: a faculty slug or a page, the line)
for slug, p in build.FPROF.items():
    for x in p.get("pubs", []):
        doi = build.PUB_DOI.get((slug, build._tkey(x[1]))) or build.DOI_BY_TITLE.get(build._tkey(x[1]))
        a = PF.normalize_pub(x, doi)
        if a is None:
            continue
        if PF.normalize_pub(a) != a:
            problems.append(f"{slug}: tidying again changes {a}")
        pubs.append(a)
    t, o = PF.split_other(p.get("other"))
    t = [PF.normalize_talk(x) for x in p.get("talks", [])] + t
    if PF.split_other(o) != ([], o):
        problems.append(f"{slug}: other activities change when tidied again")
    for x in t:
        if PF.normalize_talk(x) != x:
            problems.append(f"{slug}: tidying again changes {x}")
    talks += t
    for line in [PF.pub_text(x) for x in pubs[-len(p.get("pubs", [])):]] + [PF.talk_text(x) for x in t] + o:
        plain = line.replace("*", "")
        if BAD.search(plain) or not plain.endswith((".", "?", "!")):
            content.append((slug, line))

# Extra cases for the kinds of programme and research supervision: every kind, with and without its word in the name,
# a kind typed under Other, and supervision as points (each teacher's, an older paragraph, notes said once or each)
import guidance_2612  # noqa: E402
kind_cases = [dict(event=ev, kind=k, type="attended", year="2024") for k, _, _ in PF.TALK_KINDS
              for ev in ("STAM 20, MA College, Kothamangalam", f"National {k} on Algebra, Kochi")] + \
             [dict(event="ICMAA 2024", kind="Hackathon", type="paper", year="2024"), dict(event="ICMAA 2024", kind="IEEE meet", type="", year="2023"),
              dict(event="International Hackathon, Kochi", kind="Hackathon", type="", year="2023")]
talks_all = talks + kind_cases
guid_cases = list(guidance_2612.GUIDANCE.values()) + list(guidance_2612.LIVE_TEXT.values()) + [
    {"guide": True, "scholars": [{"name": "A", "mode": "part-time", "year": "2023"}, {"name": "B", "year": "2024", "status": "ongoing"}, {"name": "C", "status": "submitted", "year": "2025"}]},
    {"guide": True, "scholars": [{"name": "A", "status": "awarded"}, {"name": "B", "status": "awarded"}], "other": ["guided 4 MPhil scholars", ""]},
    {"other": ["Member, Research Committee"]}, {}, "", "Approved research guide. Scholars: Sr. Emy Tomy, M. A. Joseph and Prof. X Y."]
for g in guid_cases:
    for item in PF.guidance_items(g):
        if not item.endswith((".", "?", "!")) or re.search(r"\.\.|,\.|\s{2}", item):
            problems.append(f"research supervision point: {item}")

# The admin panel's preview: the same line for every entry
lib = os.path.join(HERE, "..", "..", "newman-admin", "admin", "app", "lib.js")
if os.path.exists(lib):
    js = f"""
import * as L from {json.dumps(lib)};
import {{ readFileSync }} from 'node:fs';
const d = JSON.parse(readFileSync(0, 'utf8'));
const t = (parts) => parts.map((x) => (x.italic ? '*' + x.text + '*' : x.text)).join('');
console.log(JSON.stringify({{ pubs: d.pubs.map((p) => t(L.formatPub(p))), talks: d.talks.map((x) => t(L.formatTalk(x))),
  guid: d.guid.map((g) => L.guidanceItems(g)), tests: d.edu.map((x) => L.isTestRow({{ degree: x }})), names: d.quals.map((q) => L.testNames(q)),
  stand: d.stand.map((x) => L.scholarStatusText(x)) }}));
"""
    edu_rows = sorted({str(x[0]) for p in build.FPROF.values() for x in p.get("edu", [])})
    quals = [[str(x[0]) for x in p.get("edu", []) if PF.is_test_row(str(x[0]))] for p in build.FPROF.values()]
    quals = [q for q in quals if q] + [["CSIR-NET (JRF), rank 218", "Kerala SET"], ["SLET, Hindi"], ["GATE 2019"], ["NET and SET in Economics"]]
    # Where a PhD stands, as the Research page words it and as the admin's Research scholars list words it
    stand = [{"status": "ongoing", "mode": ""}, {"status": "ongoing", "mode": "part-time"}, {"status": "submitted", "year_completed": "2026"}, {"status": "submitted", "year_completed": ""}]
    r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps({"pubs": pubs, "talks": talks_all, "guid": guid_cases, "edu": edu_rows, "quals": quals, "stand": stand}),
                       capture_output=True, text=True)
    if r.returncode:
        problems.append("admin preview: " + r.stderr.strip()[:300])
    else:
        got = json.loads(r.stdout)
        for a, b in zip([PF.pub_text(x) for x in pubs] + [PF.talk_text(x) for x in talks_all], got["pubs"] + got["talks"]):
            if a != b:
                problems.append(f"admin preview differs:\n  website: {a}\n  admin:   {b}")
        for g, b in zip(guid_cases, got["guid"]):
            if PF.guidance_items(g) != b:
                problems.append(f"admin preview differs on research supervision:\n  website: {PF.guidance_items(g)}\n  admin:   {b}")
        for q, b in zip(quals, got["names"]):
            if PF.test_names(q) != b:
                problems.append(f"Qualifying examinations named differently for {q}: website {PF.test_names(q)}, admin {b}")
        for x, b in zip(stand, got["stand"]):
            w = build.scholar_status({"state": x["status"], "mode": x.get("mode", ""), "done": x.get("year_completed", "")})
            if w != b:
                problems.append(f"where a PhD stands is worded differently: website {w!r}, admin {b!r}")
        for d, b in zip(edu_rows, got["tests"]):
            if PF.is_test_row(d) != b:
                problems.append(f"Qualifying examination or degree decided differently for {d!r}")
    parity = "and the admin preview gives the same lines"
else:
    parity = "(admin panel not next to this folder: its preview not compared)"

# Experience holds posts only: the website, the teacher's form and the admin panel draw the line in the same place
core = os.path.join(HERE, "..", "src", "assets", "profile-form-core.js")
samples = sorted({str(x[0]) for p in build.FPROF.values() for x in p.get("exp", [])} | {r for p in build.FPROF.values() for r in p.get("college_roles", [])}
                 | {"Principal", "Vice-Principal", "Head & Assistant Professor", "Assistant Professor & Head", "IQAC Coordinator", "Bursar"})
js = f"""
import * as F from {json.dumps(core)};
{"import * as A from " + json.dumps(lib) + ";" if os.path.exists(lib) else "const A = F;"}
import {{ readFileSync }} from 'node:fs';
const d = JSON.parse(readFileSync(0, 'utf8'));
console.log(JSON.stringify({{ roles: d.map((t) => [F.isRolePost(t), A.isRolePost(t)]), kinds: [F.TALK_KINDS, A.TALK_KINDS ?? F.TALK_KINDS],
  status: [F.SCHOLAR_STATUS, A.SCHOLAR_STATUS ?? F.SCHOLAR_STATUS] }}));
"""
r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps(samples), capture_output=True, text=True)
if r.returncode:
    problems.append("role check: " + r.stderr.strip()[:300])
else:
    out = json.loads(r.stdout)
    want = [[k, label] for k, label, _ in PF.TALK_KINDS]
    if out["kinds"][0] != want or out["kinds"][1] != want:
        problems.append("the kinds of programme differ between the website, the teachers' form and the admin panel")
    if out["status"][0] != out["status"][1] or [k for k, _ in out["status"][0]] != [k for k, _ in PF.SCHOLAR_STATUS]:
        problems.append("the stages of a PhD differ between the website, the teachers' form and the admin panel")
    for t, (form, admin) in zip(samples, out["roles"]):
        if not (PF.is_role(t) == form == admin):
            problems.append(f"role or post decided differently for {t!r}: website {PF.is_role(t)}, form {form}, admin {admin}")
    for slug, p in build.FPROF.items():
        posts, _, _ = PF.split_experience(p.get("exp"), p.get("college_roles"), p.get("other"))
        for post, org, years in posts:
            if PF.is_role(post):
                problems.append(f"{slug}: a role left in Experience: {post}")

# The built pages: every publication and talk line as a visitor sees it, whatever data the build used
# (the Python files or the database snapshot), on the teachers' pages, the department pages and the Publications page.
import glob, html as _html  # noqa: E402
SITE = os.path.join(HERE, "..", "site")
seen_lines = 0
def _plain(li):
    li = re.sub(r"<i>\s*(.*?)\s*</i>", lambda m: "*" + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "*", li, flags=re.S)
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", "", li))).strip()
def _check_line(where, text, italic):
    global seen_lines
    seen_lines += 1
    if not re.search(r"(\.|[?!]\*?)$", text) or BAD.search(text.replace("*", "")) or re.search(r"\band co-authors\b|[“”]", text) \
            or text.count("*") != (2 if italic else text.count("*")):
        content.append((where, text))
if os.path.isdir(SITE):
    # the pages themselves (faculty/x/index.html; faculty/x.html when built without tools/clean_urls.py), not the
    # small pages left at old addresses
    for path in sorted(glob.glob(os.path.join(SITE, "faculty", "*.html")) + glob.glob(os.path.join(SITE, "departments", "*.html"))
                       + glob.glob(os.path.join(SITE, "faculty", "*", "index.html")) + glob.glob(os.path.join(SITE, "departments", "*", "index.html"))):
        page = open(path, encoding="utf-8").read()
        if 'name="newman-moved"' in page:
            continue
        where = os.path.relpath(path, SITE)
        for ul in re.findall(r'<ul class="pub"[^>]*>(.*?)</ul>', page, re.S):
            for li in re.findall(r"<li>(.*?)</li>", ul, re.S):
                _check_line(where, _plain(li), True)
        m = re.search(r'<h3 class="act-h">Talks, Seminars and Programmes</h3>\s*<ul class="ticks">(.*?)</ul>', page, re.S | re.I)
        for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S) if m else []:
            _check_line(where, _plain(li), False)
    pp = os.path.join(SITE, "publications", "index.html")
    pp = pp if os.path.exists(pp) else os.path.join(SITE, "publications.html")
    if os.path.exists(pp):
        for row in re.findall(r"<tr data-school.*?</tr>", open(pp, encoding="utf-8").read(), re.S):
            cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
            seen_lines += 1
            if not re.match(r"\s*<i>", cells[1]) or "<i>" in cells[4] or re.search(r"\band co-authors\b", _plain(cells[2])):
                content.append(("publications.html", f"{_plain(cells[1])} | {_plain(cells[4])}"))
    parity += f"; {seen_lines} lines on the built pages checked"

# The content problems, one per line, under the teacher whose entry it is (from the faculty page, or the slug)
_names = {v: k for k, v in build.SLUG_BY_NAME.items()}
report, _seen = [], set()
for where, line in sorted(content, key=lambda x: (not str(x[0]).startswith("faculty/"), str(x[0]))):
    m = re.match(r"faculty/([^/.]+)", str(where))
    slug = m.group(1) if m else (where if where in _names else "")
    key = re.sub(r"\W+", "", line.lower())
    if key in _seen:
        continue
    _seen.add(key)
    report.append({"person": _names.get(slug, ""), "page": (f"faculty/{slug}/" if slug else str(where).replace("index.html", "")), "line": line})
if os.path.isdir(SITE):
    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    with open(os.path.join(SITE, "assets", "format-problems.json"), "w", encoding="utf-8") as f:
        json.dump({"problems": report}, f, ensure_ascii=False, indent=1)
if report:
    print(f"Publications and talks: {len(report)} line{'s' if len(report) != 1 else ''} as typed need{'s' if len(report) == 1 else ''} correcting "
          f"(published anyway, and listed in the admin panel):")
    for x in report[:40]:
        print(f"  {x['person'] or x['page']}: {x['line']}")
    if os.environ.get("NEWMAN_STRICT_FORMAT") == "1":
        sys.exit(1)
if problems:
    print("Publications and talks: problems found")
    for x in problems[:40]:
        print("  " + x)
    sys.exit(1)
print(f"Publications and talks: {len(pubs)} publications and {len(talks)} talks in one format, {parity}.")
