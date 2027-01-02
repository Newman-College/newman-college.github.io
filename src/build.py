# -*- coding: utf-8 -*-
"""Builds the static Newman College website model into ../site/"""
import html, json, os, re, shutil, datetime
from data import *
from data_profiles import OVERVIEW, HISTORY, SCHOOLS_FULL

# A department's programmes are its UG, PG and PhD programmes. Add-on, certificate, language and open courses are not
# programmes: they are listed with the courses the department offers to other students (college, 12 December 2026). A
# department with no programme of its own (Hindi, Political Science, Statistics, Biotechnology, Physical Education) has
# no Programmes tab, only Courses offered, and comes last in its school.
PROGRAMME_LEVELS = ("UG", "PG", "PhD")
for _d in DEPARTMENTS.values():
    _d["courses"] = [p for p in _d["programmes"] if p[0] not in PROGRAMME_LEVELS]
    _d["programmes"] = [p for p in _d["programmes"] if p[0] in PROGRAMME_LEVELS]
SCHOOLS_FULL[:] = [(sl, name, short, sorted(slugs, key=lambda x: not DEPARTMENTS[x]["programmes"]), intro)
                   for sl, name, short, slugs, intro in SCHOOLS_FULL]
from site_config import *
import seo
import profile_format as PF
from faculty_profiles import P as FPROF, SLUG_BY_NAME
from data_pages import LINWAYS, NOT_NOTICES, NOT_PUBLISHED, HOME_BUTTONS, SUPPORT_PARA, ALUMNI_VOICES, ALUMNI_NAMES, STRIDE, RESEARCH_COMMITTEE, DBT_STAR, TASK_FORCE_PDF, HOD_MESSAGES, INSTA_NEWS, INSTA_PUBS, INSTA_MORE, PHD_AWARDED, NEW_FACULTY, ACH_KIND, WEB_ACH, FAC_UPDATES, EXTERNAL_GUIDES, NCC_BAND, CLUBS_FULL, SCHOLAR_ADD, SCHOLAR_GUIDE, DISCIPLINE, CLUB_PHOTOS, SOCIAL, NCC_NEWS, NSS_NEWS, NCC_BEST_CADETS, OFFICIAL_FACULTY_ORDER, SUCCESSION, SUCCESSION_SOURCE, FORMER_ADD, FORMER_GROUPS, RETIRED_ADD, RANK_HOLDERS, MGU_BOS_MEMBERS, FAC_REMOVE, FAC_EDIT, FAC_ROLES_2627, GUIDES_ADD, COMMERCE_RESEARCH, RETIRED, DEPT_PHOTOS, DEPT_HIGHLIGHTS_ADD

# ---- v4.3: apply updates from the college's Instagram page ----
for _s, _f, _sl in NEW_FACULTY:
    if not any(x["name"] == _f["name"] for x in DEPARTMENTS[_s]["faculty"]):
        DEPARTMENTS[_s]["faculty"].append(dict(_f)); SLUG_BY_NAME[_f["name"]] = _sl; FPROF.setdefault(_sl, {})
for _s, _ns in FAC_REMOVE.items():
    DEPARTMENTS[_s]["faculty"] = [x for x in DEPARTMENTS[_s]["faculty"] if x["name"] not in _ns]
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        _ed = FAC_EDIT.get(_f["name"])
        if _ed:
            _old = _f["name"]; _f.update(_ed)
            if _f["name"] != _old and _old in SLUG_BY_NAME: SLUG_BY_NAME[_f["name"]] = SLUG_BY_NAME[_old]
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        if _f["name"] in PHD_AWARDED:
            _old = _f["name"]; _f["name"] = PHD_AWARDED[_old]
            if "PhD" not in _f["qual"]: _f["qual"] = (_f["qual"] + ", PhD").strip(", ")
            if _old in SLUG_BY_NAME: SLUG_BY_NAME[_f["name"]] = SLUG_BY_NAME[_old]
NSS_OFFICERS = ["Dr. Sr. Bincy C. J.", "Dr. Ratheesh E. R."]
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        if _f["name"] in NSS_OFFICERS and "NSS" not in _f["desig"]: _f["desig"] += " · NSS Programme Officer"
def _nk(n):
    return frozenset(t for t in re.findall(r"[a-z]+", n.lower()) if t not in {"prof", "dr", "fr", "sr", "mr", "ms", "mrs", "rev", "sri", "smt", "capt"})
_BYKEY = {}
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        if _f["name"] in SLUG_BY_NAME: _BYKEY[_nk(_f["name"])] = SLUG_BY_NAME[_f["name"]]
_BYKEY[_nk("Dr. Fr. Georgekutty K. K.")] = _BYKEY.get(_nk("Dr. Fr. Georgekutty Kochuchakkalackal"))
# Profiles supplied by the teachers (faculty profile forms, November 2026): faculty_updates_2611.py.
# Keys ending in "_add" extend the existing list (duplicates by title or text are dropped); other keys replace.
from faculty_updates_2611 import UPDATES as _PUPD, FAC_EMAIL as _PMAIL
for _sl, _u in _PUPD.items():
    _p = FPROF.setdefault(_sl, {})
    for _k, _v in _u.items():
        if _k.endswith("_add"):
            _base = _k[:-4]
            if isinstance(_v, dict):
                _p.setdefault(_base, {}).update(_v); continue
            _p.setdefault(_base, [])
            for _x in _v:
                _key = (_x[1] if isinstance(_x, tuple) else _x).lower()[:50]
                if not any(((_y[1] if isinstance(_y, tuple) else _y).lower()[:50]) == _key for _y in _p[_base]): _p[_base].append(_x)
        else:
            _p[_k] = list(_v) if isinstance(_v, list) else (dict(_v) if isinstance(_v, dict) else _v)
    if _p.get("pubs") and _p.get("pubs_total") and _p["pubs_total"] < len(_p["pubs"]): _p["pubs_total"] = len(_p["pubs"])
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        _m = _PMAIL.get(SLUG_BY_NAME.get(_f["name"], ""))
        if _m and not _f.get("email"): _f["email"] = _m
for _a, _t, _v, _y, _s, _code, _names, _d in INSTA_PUBS:
    for _n in _names:
        _sl = _BYKEY.get(_nk(_n))
        if not _sl: continue
        _p = FPROF.setdefault(_sl, {})
        _p.setdefault("pubs", [])
        if not any(_t.lower()[:40] == x[1].lower()[:40] for x in _p["pubs"]):
            _p["pubs"].insert(0, (_a, _t, _v, _y))
            if _p.get("pubs_total"): _p["pubs_total"] += 1
# College roles 2026–27 (Handbook & Calendar 2026–27, Task Force): shown in their own section on each profile
from college_roles_2627 import ROLES as COLLEGE_ROLES
for _n, _roles in COLLEGE_ROLES.items():
    _sl = _BYKEY.get(_nk(_n))
    if _sl: FPROF.setdefault(_sl, {})["college_roles"] = list(_roles)
for _n, _field, _txt in FAC_UPDATES:
    _sl = _BYKEY.get(_nk(_n))
    if _sl:
        _p = FPROF.setdefault(_sl, {}); _p.setdefault(_field, [])
        if _txt not in _p[_field]: _p[_field].insert(0, _txt)

# Recent publications from OpenAlex (pubs_openalex.py), merged into each profile; DOIs kept separately for links.
# An older entry that is the same work (similar title, or a generic description such as "Research article in an
# Elsevier journal" with the same year and publisher) is replaced by the OpenAlex record, which has the real title.
from pubs_openalex import WORKS as OA_WORKS
import difflib as _dl
PUB_DOI = {}; DOI_BY_TITLE = {}; SUPERSEDED = set()
def _tkey(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())[:60]
_KIND = {"book-chapter": "chapter in ", "preprint": "preprint, "}
_GENERIC = re.compile(r"^(research article|article|articles|scholarly article|chapters? in|two research papers|research paper|paper in)\b", re.I)
_PUBLISHER = {"elsevier": "10.1016/", "springer": "10.1007/", "wiley": "10.1002/", "rsc": "10.1039/", "taylor": "10.1080/"}
def _words(t):
    return {w for w in re.findall(r"[a-z]{4,}", t.lower())}
def _same_work(old, w):
    a, t, v, y = tuple(old)[:4]
    if "(edited book)" in t: return False
    oy, wy = str(y)[:4], w["date"][:4]
    if oy.isdigit() and abs(int(oy) - int(wy)) > 1: return False
    if _dl.SequenceMatcher(None, _tkey(t), _tkey(w["title"])).ratio() >= 0.8: return True
    A, Bw = _words(t), _words(w["title"])
    if oy == wy and len(A & Bw) >= 4 and len(A & Bw) >= 0.6 * min(len(A), len(Bw)): return True
    if _GENERIC.match(t) and oy == wy:
        vv = (v or "").lower() + " " + t.lower()
        oav = w["venue"].lower()
        if oav and oav.split(" (")[0] in vv: return True
        for k, pre in _PUBLISHER.items():
            if k in vv and w["doi"].startswith(pre): return True
    return False
_OA_BY_SLUG = {}
for _w in OA_WORKS:
    for _n in _w["faculty"]:
        _sl = _BYKEY.get(_nk(_n))
        if _sl: _OA_BY_SLUG.setdefault(_sl, []).append(_w)
for _sl, _ws in _OA_BY_SLUG.items():
    _p = FPROF.setdefault(_sl, {}); _old = _p.get("pubs", [])
    _used = set()
    _keep = []
    for _x in sorted(_old, key=lambda x: bool(_GENERIC.match(x[1]))):   # titled entries claim their match first
        _m = next((i for i, _w in enumerate(_ws) if i not in _used and _same_work(_x, _w)), None)
        if _m is not None:
            _used.add(_m); SUPERSEDED.add(_x[1])
        elif _GENERIC.match(_x[1]) and (not _x[2] or _x[2].lower() in _PUBLISHER) and any(_w["date"][:4] == str(_x[3])[:4] for _w in _ws):
            SUPERSEDED.add(_x[1])           # an untitled announcement in a year with indexed, titled works
        else:
            _keep.append(_x)
    for _w in _ws:
        _v = (_KIND.get(_w["type"], "") + _w["venue"]) if _w["venue"] not in ("", "-") else ""
        _keep.append((_w["authors"], _w["title"], _v, _w["date"][:4]))
        if _w["doi"]:
            PUB_DOI[(_sl, _tkey(_w["title"]))] = _w["doi"]; DOI_BY_TITLE[_tkey(_w["title"])] = _w["doi"]
    _p["pubs"] = _keep
from faculty_updates_2611 import DROP_PUBS as _DROPP, PUB_DETAILS as _PDET
def _pub_detail(x):
    t = x[1].lower()
    for k, (a, v, y) in _PDET.items():
        if t.startswith(k):
            return (a or x[0], x[1], v or x[2], y or x[3])
    return x
for _sl, _p in FPROF.items():
    if _p.get("pubs"):
        _p["pubs"] = [_pub_detail(x) for x in _p["pubs"]]
        # an edited book listed by its editor replaces the bare OpenAlex record of the same book
        _eds = {x[1].replace(" (edited book)", "").lower() for x in _p["pubs"] if "(edited book)" in x[1]}
        _p["pubs"] = [x for x in _p["pubs"] if x[1].lower() not in _eds and x[1] not in _DROPP.get(_sl, ())]
        if _sl in _PUPD and _p.get("pubs_total"): _p["pubs_total"] = max(_PUPD[_sl].get("pubs_total") or 0, len(_p["pubs"]))
        _p["pubs"] = sorted(_p["pubs"], key=lambda x: -int(str(x[3])[:4]) if str(x[3])[:4].isdigit() else 0)
        if _p.get("pubs_total"): _p["pubs_total"] = max(_p["pubs_total"], len(_p["pubs"]))

# Research guides at other centres
for _n, _s, _area, _centre, _sch, _cnt in EXTERNAL_GUIDES:
    _r = DEPARTMENTS[_s].get("research") or {"centre": "", "areas": [], "guides": [], "guides_note": "", "scholars": [], "phds": [], "projects": []}
    DEPARTMENTS[_s]["research"] = _r
    _r["guides"] = [g for g in _r.get("guides", []) if _nk(g[0]) != _nk(_n)] + [(_n, f"Newman College; guide at the {_centre}")]   # scholars at other centres are not listed
    if _s == "biotechnology":
        _r["guides_note"] = ""
        _r["centre"] = _r.get("centre") or "The department is not a research centre. Its teachers guide PhD research at other research centres of Mahatma Gandhi University."
        _r["areas"] = _r.get("areas") or ["Biotechnology"]
if not DEPARTMENTS["commerce"].get("research"): DEPARTMENTS["commerce"]["research"] = dict(COMMERCE_RESEARCH)
for _s, _gs in GUIDES_ADD.items():
    _r = DEPARTMENTS[_s].get("research") or {"centre": "", "areas": [], "guides": [], "guides_note": "", "scholars": [], "phds": [], "projects": []}
    DEPARTMENTS[_s]["research"] = _r
    for _n, _aff in _gs:
        if not any(_nk(g[0]) == _nk(_n) for g in _r.setdefault("guides", [])): _r["guides"].append((_n, _aff))
# Every current teacher named as a research guide, at one of Newman's research centres or at another college's, has
# "Research Guide" on their card, after the rank and before any office such as MGU-UGP Nodal Officer (as the teachers
# whose designation in the admin already says it). The Research page's lists of guides decide it. Run by pages_v4 after
# the admin's teachers have replaced the Python ones.
def add_research_guide(desig):
    parts = [x.strip() for x in str(desig or "").split("·")]
    if any(x.lower() == "research guide" for x in parts): return desig
    return " · ".join([parts[0], "Research Guide"] + [x for x in parts[1:] if x]) if parts[0] else "Research Guide"
def mark_research_guides():
    keys = {_nk(g[0]) for _s in DEPARTMENTS for g in (DEPARTMENTS[_s].get("research") or {}).get("guides", [])}
    for _s in ORDER:
        for _f in DEPARTMENTS[_s]["faculty"]:
            if _nk(_f["name"]) in keys: _f["desig"] = add_research_guide(_f["desig"])
from data_pages import NEWSLETTER, PATENTS
for _s in DEPARTMENTS:
    _r = DEPARTMENTS[_s].get("research")
    if not _r: continue
    _out = []
    for _x in _r.get("scholars", []):
        if isinstance(_x, dict): _x.setdefault("disc", DISCIPLINE.get(_s, DEPARTMENTS[_s]["name"])); _out.append(_x); continue
        _nm, _tp, _yr = _x
        _m = re.search(r"\(guide: ([^;)]+)", _tp); _g = _m.group(1).strip() if _m else SCHOLAR_GUIDE.get(_nm, "")
        _tp = re.sub(r"\s*\(guide:[^)]*\)", "", _tp).replace("Topic to be added", "").strip()
        _out.append({"name": _nm, "topic": _tp, "year": _yr, "guide": _g, "disc": DISCIPLINE.get(_s, DEPARTMENTS[_s]["name"]), "centre": "Newman College"})
    _r["scholars"] = _out
for _s, _x in SCHOLAR_ADD:
    _r = DEPARTMENTS[_s]["research"]
    if not any(y["name"] == _x["name"] for y in _r["scholars"]): _r["scholars"].append(dict(_x))
if "fr-dr-eldho-k-thomas" in FPROF and not FPROF["fr-dr-eldho-k-thomas"].get("guidance"):
    FPROF["fr-dr-eldho-k-thomas"]["guidance"] = "Research guide in Mathematics (Mahatma Gandhi University), Research Centre in Mathematics, Newman College. Scholar: Mohammed Sinan C. C. (ongoing)."
if "mohammed-sinan-c-c" in FPROF:
    FPROF["mohammed-sinan-c-c"].setdefault("other", [])
    if not any("research scholar" in o.lower() for o in FPROF["mohammed-sinan-c-c"]["other"]):
        FPROF["mohammed-sinan-c-c"]["other"].append("PhD research scholar in Mathematics under Dr. Fr. Eldho K. Thomas")

# Research guides are listed by rank: Professors first, then Associate Professors, then Assistant Professors
def guide_rank(n, aff=""):
    f = next((x for s in DEPARTMENTS for x in DEPARTMENTS[s]["faculty"] if _nk(x["name"]) == _nk(n)), None)
    t = f["desig"] if f else aff
    if n.startswith("Prof."): return 0
    if "Associate Professor" in t: return 1
    if "Assistant Professor" in t: return 2
    if "Professor" in t or "Principal" in t: return 0
    return 3
# Departments whose guides are shown in the order the department gave (Mathematics: as asked by Fr. Eldho, 29 Nov 2026)
GUIDES_AS_LISTED = {"mathematics"}

def newman_join_year(slug):
    """The year a teacher joined Newman College: the earliest year of a teaching post at Newman College in the
    profile's Experience. An office (Principal, Head of the Department, Bursar ...) does not count: it may have come
    later. None when a Newman teaching post gives no year, so that nothing is left out on a guess."""
    ys = []
    for x in FPROF.get(slug, {}).get("exp") or []:
        rl, org, y = (list(x) + ["", "", ""])[:3]
        if not re.search(r"newman college", str(org), re.I) or PF.is_office_post(str(rl)) or PF.is_head_post(str(rl)):
            continue
        found = [int(v) for v in re.findall(r"(?:19|20)\d\d", str(y))]
        if not found:
            return None
        ys += found
    return min(ys) if ys else None


def before_joining(pub):
    """A teacher's publication from before the teacher joined Newman College (college, 15 December 2026): shown on the
    teacher's own profile, not among the department's publications."""
    via = pub.get("via")
    j = newman_join_year(via[1]) if via else None
    return bool(j and pub.get("year") and int(pub["year"]) < j)


def dept_projects(slug):
    """Funded projects of a department: those of the college list (PROJECTS_ALL, last 10 years, latest first), then the
    department's earlier projects whose year is not recorded (college, 15 December 2026: kept on the department page,
    though the Research page lists only the last 10 years). A project in both lists is shown once, with its year."""
    dated = [x for x in PROJECTS_ALL if x[3] == DEPARTMENTS[slug]["name"]]
    key = lambda t: re.sub(r"[^a-z]", "", re.sub(r"&", "and", re.sub(r"\[[^\]]*\]", "", t.lower())))[:45]
    seen = {key(x[1]) for x in dated}
    older = [("", t, pi, DEPARTMENTS[slug]["name"], a, m, "—") for t, pi, a, m in ((DEPARTMENTS[slug].get("research") or {}).get("projects") or [])
             if key(t) not in seen]
    return dated + older


def guide_affiliation(n, aff):
    """A guide's affiliation written one way (college, 15 December 2026): designation, then the institution and its
    place, "Assistant Professor, Newman College Thodupuzha", "Assistant Professor, Nirmala College, Muvattupuzha".
    Newman College is always "Newman College Thodupuzha"; "Govt." is written out; a Newman teacher whose line gives
    no designation gets the one on the faculty list."""
    a = re.sub(r"\bGovt\.\s*", "Government ", aff or "").strip()
    a = re.sub(r"\bNewman College(?!\s*,?\s*Thodupuzha)", "Newman College Thodupuzha", a)
    a = re.sub(r"\bNewman College\s*,\s*Thodupuzha", "Newman College Thodupuzha", a)
    if a.startswith("Newman College Thodupuzha"):
        f = next((x for s in DEPARTMENTS for x in DEPARTMENTS[s]["faculty"] if _nk(x["name"]) == _nk(n)), None)
        d = re.sub(r"\s*&\s*Head\b", "", (f or {}).get("desig", "").split("·")[0]).strip(" ,")
        if d:
            a = f"{d}, {a}"
    return a

def guides_sorted(gs, dept=None):
    gs = [(n, guide_affiliation(n, a)) for n, a in gs]
    if dept in GUIDES_AS_LISTED: return list(gs)
    return sorted(gs, key=lambda g: (guide_rank(g[0], g[1]), name_sort_key(g[0])))
def _syllabus_html(slug):
    """Links to the MG University (MGU-UGP Honours) syllabus of each programme the department teaches."""
    from data_pages import MGU_SYLLABUS, MGU_UGP_PAGE
    items = MGU_SYLLABUS.get(slug, [])
    if not items:
        return ""
    li = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a> <span class="ftype">PDF</span> <span class="meta">MGU-UGP (Honours), 2024 admission onwards</span></li>' for n, u in items)
    return (f'<ul class="ticks" style="margin:0 0 10px">{li}</ul><p class="note" style="margin:0 0 16px">Syllabi of Mahatma Gandhi University, Kottayam. '
            f'Changes for later semesters (amendments and new courses) are listed on the <a href="{MGU_UGP_PAGE}" target="_blank" rel="noopener">MGU-UGP syllabus page</a>.</p>')

def phd_row(t):
    """(name, thesis title, year, guide) from a PhD entry of 3 or 4 fields."""
    n, ti, y = t[0], t[1], t[2]
    ti = "" if ti == "Title to be added" else ti        # shown as "—", as when the list has no title
    g = t[3] if len(t) > 3 else ""
    m = re.search(r";?\s*guide: ([^;)]+)", ti)
    if m and not g:
        g = m.group(1).strip()
        ti = ti.replace(m.group(0), "").replace("()", "").strip()
    return n, ti, y, g

def scholars_of(name):
    """The scholars the college's list gives for a guide, as the profile's supervision rows (name, status, mode, year)."""
    out = []
    for s in DEPARTMENTS:
        r = DEPARTMENTS[s].get("research") or {}
        for x in r.get("scholars", []):
            if x.get("guide") and _nk(x["guide"]) == _nk(name):
                row = {"name": x["name"], "status": x.get("state") or "ongoing", "subject": x.get("disc") or ""}
                if x.get("mode") and row["status"] == "ongoing": row["mode"] = x["mode"]
                y = x.get("done") if row["status"] == "submitted" else x.get("year")
                if y: row["year"] = y
                out.append(row)
        for t in r.get("phds", []):
            n, ti, y, g = phd_row(t)
            if g and _nk(g) == _nk(name):
                out.append(dict({"name": n, "status": "awarded", "subject": DISCIPLINE.get(s, "")}, **({"year": y} if y else {})))
    return out

def scholar_guide(x):
    g = x.get("guide") or ""
    if not g: return '<span class="todo-inline">To be added</span>'
    sl = SLUG_BY_NAME.get(next((f["name"] for s in DEPARTMENTS for f in DEPARTMENTS[s]["faculty"] if _nk(f["name"]) == _nk(g)), ""), "")
    return f'<a href="{{R}}faculty/{sl}.html">{e(g)}</a>' if sl else e(g)

_ph = DEPARTMENTS["physics"].get("research")
if _ph:   # the department's own list (December 2026) replaces the guides and scholars from earlier sources
    import physics_research_2627 as _PR
    _ph["guides"] = list(_PR.GUIDES)
    _ph["scholars"] = [{"name": n, "topic": t, "year": y, "guide": g, "disc": "Physics", "centre": "Newman College"} for n, g, y, t in _PR.SCHOLARS]
    _ph["phds"] = list(_ph.get("phds") or []) + [a for a in _PR.AWARDED if not any(str(x[0]).lower() == a[0].lower() for x in _ph.get("phds") or [])]

# Where each PhD stands, in one wording (the admin's Research scholars list says the same): Ongoing (with full-time or
# part-time when known), or Thesis submitted (with its year). A PhD awarded is listed under PhDs produced instead.
_STATE = {"": "ongoing", "ongoing": "ongoing", "under supervision": "ongoing", "thesis submitted": "submitted",
          "thesis submitted; awaiting defence": "submitted", "submitted": "submitted"}
def scholar_status(x):
    if x.get("state") == "submitted":
        return "Thesis submitted" + (f" in {x['done']}" if x.get("done") else "")
    return "Ongoing" + (f", {x['mode']}" if x.get("mode") else "")
for _s in DEPARTMENTS:
    _r = DEPARTMENTS[_s].get("research")
    if not _r: continue
    for _x in _r.get("scholars", []):
        for _k, _v in (("centre", "Newman College"), ("topic", ""), ("year", ""), ("guide", ""), ("mode", ""), ("done", ""), ("joined", "")):
            _x.setdefault(_k, _v)
        _x["state"] = _STATE.get(str(_x.get("state") or _x.get("status") or "").strip().lower(), "ongoing")
        _x["status"] = scholar_status(_x)

for _sl, _g in (("dr-anju-t-r", "Research guide in Plant Biotechnology at the Research Centre in Biosciences, MES College, Marampally (Mahatma Gandhi University)."),
                ("dr-indu-sebastian", "Approved research guide.")):
    if _sl in FPROF and not FPROF[_sl].get("guidance"): FPROF[_sl]["guidance"] = _g
# Research supervision as structured entries (bullet points), as the admin database holds it after 016
from guidance_2612 import GUIDANCE as _GUID
for _sl, _g in _GUID.items():
    if _sl in FPROF: FPROF[_sl]["guidance"] = _g

# Photos supplied by the user (replace the website thumbnails)
LOCAL_PHOTOS = {"Dr. Fr. Eldho K. Thomas": "{R}assets/photos/fr-dr-eldho-k-thomas.jpg",
                "Dr. Anju J. B.": "{R}assets/photos/dr-anju-j-b.jpg", "Mr. Thomas Chacko": "{R}assets/photos/thomas-chacko.jpg"}  # later photos: assets/photos/faculty/ (below)
for _s in DEPARTMENTS:
    for _f in DEPARTMENTS[_s]["faculty"]:
        if _f["name"] in LOCAL_PHOTOS: _f["photo"] = LOCAL_PHOTOS[_f["name"]]
if PRINCIPAL["name"] in LOCAL_PHOTOS: PRINCIPAL["photo"] = LOCAL_PHOTOS[PRINCIPAL["name"]]
# Faculty portraits supplied on 28 November 2026 (tools/faculty_photo.py): a 4:5 head-and-shoulders crop for the cards and the
# whole photograph, as supplied, for the enlarged view. Names in assets/photos/faculty/portraits.json.
for _s, _hs in DEPT_HIGHLIGHTS_ADD.items():
    DEPARTMENTS[_s].setdefault("highlights", [])
    for _h in _hs:
        if _h not in DEPARTMENTS[_s]["highlights"]: DEPARTMENTS[_s]["highlights"].append(_h)
_PORTRAITS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "photos", "faculty", "portraits.json"), encoding="utf-8"))
for _s in DEPARTMENTS:
    for _f in DEPARTMENTS[_s]["faculty"]:
        if _f["name"] in _PORTRAITS: _f["photo"] = "{R}assets/photos/faculty/" + _PORTRAITS[_f["name"]] + ".jpg"
if PRINCIPAL["name"] in _PORTRAITS: PRINCIPAL["photo"] = "{R}assets/photos/faculty/" + _PORTRAITS[PRINCIPAL["name"]] + ".jpg"
PRINCIPAL["photo"] = "{R}assets/uploads/2026/11/jenni-k-alex-office.jpg"   # the office photo for the Principal's message; faculty pages use the portrait
MANAGEMENT[:] = [(n, r, LOCAL_PHOTOS.get(n, ph)) for n, r, ph in MANAGEMENT]

for _s, _ns in FORMER_ADD.items():
    for _n in _ns:
        if _n not in DEPARTMENTS[_s]["former"]: DEPARTMENTS[_s]["former"].append(_n)
_fg = {n for g in FORMER_GROUPS.get("mathematics", []) for n in g[1]}
DEPARTMENTS["mathematics"]["former"] = [x for x in DEPARTMENTS["mathematics"]["former"] if x not in _fg]
def _sk(n):
    n = re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Capt|Captain|Maj|Major|Lt|Rev|Sri|Smt|Msgr|V)\.?\s+)+", "", n.replace("†", "").strip(), flags=re.I)
    return re.sub(r"[^a-z]", "", n.lower())
_PK = {_sk(n): sl for n, sl in _PORTRAITS.items()}
MANAGEMENT[:] = [(n, r, ("{R}assets/photos/faculty/" + _PK[_sk(n)] + ".jpg") if _sk(n) in _PK else ph) for n, r, ph in MANAGEMENT]
MANAGEMENT[:] = [(n, r, "{R}assets/uploads/2026/11/jenni-k-alex-office.jpg" if n == PRINCIPAL["name"] else ph) for n, r, ph in MANAGEMENT]   # office photo, as on the home page
_POSTS = {}
for _k, _lab in (("principals", "Principal"), ("vice-principals", "Vice-Principal"), ("bursars", "Bursar")):
    for _n, _t, _x in SUCCESSION[_k]:
        _POSTS.setdefault(_sk(_n), []).append(f"{_lab}, from {_t.split(' – ')[0]} until retirement" if "retirement" in _t else f"{_lab}, {_t.replace(' – ', '–')}")
from data_pages import RETIRED as _RET
_seen = {}
for _s in ORDER:
    for _x in DEPARTMENTS[_s]["former"]: _seen.setdefault(_sk(_x), set()).add(DEPARTMENTS[_s]["name"].split(" (")[0].split(" &")[0])
for _d, _ns in _RET.items():
    for _x in _ns: _seen.setdefault(_sk(_x), set()).add(_d)
_AMBIG = {k for k, v in _seen.items() if len(v) > 1}
_POSTS.setdefault(_sk("Saju Abraham"), []).append("retired 31 May 2026")
_DEAD = {_sk(_n) for _k in ("principals", "vice-principals", "bursars") for _n, _t, _x in SUCCESSION[_k] if _x}
_DEAD |= {_sk(_n) for _v in RETIRED.values() for _n in _v if "†" in _n}
EXPLICIT_POSTS = {"Dr. K. J. John": ["Vice-Principal, 2010–2016"]}   # two different K. J. Johns: this one taught Statistics
def posts_of(n):
    """Posts held (from the Succession List), e.g. 'Principal, 1988–1994'; ambiguous names are not annotated."""
    if n in EXPLICIT_POSTS: return EXPLICIT_POSTS[n]
    k = _sk(n)
    return [] if k in _AMBIG else _POSTS.get(k, [])
def dagger(n):
    """Name with † when the Succession List marks the person as deceased."""
    k = _sk(n)
    return n if "†" in n or k in _AMBIG or k not in _DEAD else n + " †"

# Former/retired teachers listed without a title are shown as "Prof."
def with_title(n):
    return n if re.match(r"(Prof|Dr|Sr|Fr|Rev|Sri|Smt|Mr|Ms|Mrs)\.", n) else "Prof. " + n

for _n in NSS_OFFICERS:
    _sl = SLUG_BY_NAME.get(_n)
    if _sl:
        FPROF.setdefault(_sl, {}).setdefault("roles", [])
        if not any("NSS" in r for r in FPROF[_sl]["roles"]): FPROF[_sl]["roles"].insert(0, "Programme Officer, National Service Scheme (NSS), Newman College")

# Order of teachers: Principal, Vice-Principals, Bursar, Head, then A–Z by name
def fac_rank(f, dept_level=True):
    if not dept_level and "lead_rank" in f: return f["lead_rank"]   # the faculty directory's order (directory_rank)
    dz = f.get("desig", "")
    if re.search(r"\bPrincipal\b", dz) and "Vice" not in dz: return 0
    if "Vice-Principal" in dz: return 1
    if "Bursar" in dz: return 2
    if dept_level and f.get("head"): return 3
    return 9
def name_sort_key(n):
    return re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Capt|Maj|Rev|Sri|Smt|Lt|Msgr)\.?\s+)+", "", n).lower()
def _ok(n):
    n = re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Capt|Captain|Maj|Major|Lt|Rev|Sri|Smt)\.?\s+)+", "", n.strip(), flags=re.I)
    return re.sub(r"[^a-z]", "", n.lower())
# Political Science sits within the Department of History
if not any("part of the Department of History" in p for p in DEPARTMENTS["political-science"]["about"]):
    DEPARTMENTS["political-science"]["about"].insert(0, "Political Science at Newman College is part of the Department of History, and its teachers are listed with the History faculty.")
if not any("includes Political Science" in p for p in DEPARTMENTS["history"]["about"]):
    DEPARTMENTS["history"]["about"].append("The department also includes Political Science; its teachers are listed with the History faculty.")

# ---------------- Boards of Studies (autonomy) ----------------
# Composition followed by autonomous colleges under UGC regulations (as used, for example, by St. Thomas College, Pala):
# Head of the Department (Chairperson), all faculty members of the subject, two outside experts nominated by the Academic Council,
# one expert nominated by the Vice-Chancellor of the parent university, one representative of industry/allied area,
# and one meritorious postgraduate alumnus nominated by the Principal; experts may be co-opted for special courses.
BOS_EXTERNAL = [
    ("Expert from outside the college, nominated by the Academic Council", 2),
    ("Expert nominated by the Vice-Chancellor, Mahatma Gandhi University (from a panel of six recommended by the Principal)", 1),
    ("Representative from industry, the corporate sector or an allied area", 1),
    ("Meritorious postgraduate alumnus, nominated by the Principal", 1),
]
BOS_FUNCTIONS = [
    "Prepare the syllabi of the department's courses in line with the objectives of the college and national needs.",
    "Suggest methods of teaching and evaluation, including new and innovative ones.",
    "Suggest panels of examiners and question-paper setters to the Controller of Examinations.",
    "Coordinate the department's teaching, research and extension activities.",
]
# Each of these Boards of Studies also has, by default, all the teachers of its sister department (college,
# 13 December 2026): Statistics and Mathematics, Botany and Biotechnology, History and Political Science.
BOS_SISTERS = {"Statistics": "mathematics", "Mathematics": "statistics", "Botany": "biotechnology",
               "Biotechnology": "botany", "History": "political-science", "Political Science": "history"}


def _with_sisters(boards):
    out = []
    for subj, lst, chair in boards:
        sis = BOS_SISTERS.get(subj)
        if sis in DEPARTMENTS:
            lst = list(lst) + [dict(f, bos_from=DEPARTMENTS[sis]["name"]) for f in dept_order(sis, DEPARTMENTS[sis]["faculty"])
                               if f["name"] not in {x["name"] for x in lst}]
        out.append((subj, lst, chair))
    return out


def bos_boards(slug):
    """Boards of Studies shown on a department page: (subject, teachers, chairperson's name or None)."""
    return _with_sisters(_bos_boards(slug))


def _bos_boards(slug):
    groups = FACULTY_GROUPS.get(slug) if slug not in FACULTY_GROUPS_PAGE_ONLY else None
    out = []
    if groups:
        for gname, gdept, members, ghead in groups:
            src = dept_order(gdept, DEPARTMENTS[gdept]["faculty"])
            lst = [f for f in src if (members is None and not any(f["name"] in (m or []) for _, _, m, _ in groups if m)) or (members and f["name"] in members)]
            out.append((gname, lst, ghead or next((f["name"] for f in lst if f.get("head")), None)))
        return out
    d = DEPARTMENTS[slug]
    subj = re.sub(r"^Department of ", "", d["name"]).replace(" & ", " and ")
    lst = dept_order(slug, d["faculty"])
    head = next((f["name"] for f in lst if f.get("head")), None)
    return [(subj, lst, head)]
# Boards of Studies and statutory bodies saved in the admin (011_bodies.sql): published ones, by address
BODIES = {}


def bos_slug(subject):
    return "bos-" + re.sub(r"[^a-z0-9]+", "-", subject.lower()).strip("-")


def body_member_cells(m, pending="To be nominated"):
    """(position, name, designation) cells of a member saved in the admin; an empty name is shown as pending."""
    name = str(m.get("name") or "").strip()
    sl = m.get("person") if m.get("person") in SLUG_BY_NAME.values() else SLUG_BY_NAME.get(name, "")
    who = (f'<a href="{{R}}faculty/{sl}.html">{e(name)}</a>' if sl else e(name)) if name else f'<span class="todo-inline">{e(pending)}</span>'
    dz = e(str(m.get("designation") or "").strip()) or ('' if name else '<span class="todo-inline">Designation and institution</span>')
    return e(str(m.get("position") or "").strip()), who, dz


def meetings_rows(meetings):
    out = []
    for mt in sorted(meetings, key=lambda x: str(x.get("date") or ""), reverse=True):
        d = str(mt.get("date") or "")
        when = datetime.date.fromisoformat(d).strftime("%-d %B %Y") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) else e(d)
        mn = str(mt.get("minutes") or "")
        import db_content as _dbc
        url = _dbc.storage_url(mn) if mn.startswith("bodies/") else (mn if mn.startswith("https://") else "")
        link = f'<a href="{e(url)}" target="_blank" rel="noopener">Minutes (PDF)</a>' if url else ""
        out.append((when, e(str(mt.get("decisions") or "")), link))
    return out


def bos_table(subject, teachers, chair):
    def who(n):
        sl = SLUG_BY_NAME.get(n, "")
        return f'<a href="{{R}}faculty/{sl}.html">{e(n)}</a>' if sl else e(n)
    body_rec = BODIES.get(bos_slug(subject))
    rows = []
    if not body_rec or body_rec.get("include_faculty", True):
        cf = next((f for f in teachers if f["name"] == chair), None)
        rows.append(("Chairperson (Head of the Department)", who(chair) if chair else '<span class="todo-inline">To be added</span>', e(cf["desig"]) if cf else ""))
        for f in teachers:
            if f["name"] == chair: continue
            rows.append((f'Faculty member, Department of {e(f["bos_from"])}' if f.get("bos_from") else "Faculty member", who(f["name"]), e(f["desig"])))
    if body_rec:
        rows += [body_member_cells(m) for m in body_rec.get("members") or []]
    else:
        for cat, k in BOS_EXTERNAL:
            for _ in range(k):
                rows.append((e(cat), '<span class="todo-inline">To be nominated</span>', '<span class="todo-inline">Designation and institution</span>'))
    rows.append(("Experts co-opted for special courses, with the Principal's approval (if any)", '<span class="todo-inline">As needed</span>', ""))
    body = "".join(f'<tr class="{"ext" if "nominated" in n or "As needed" in n else ""}"><td>{i + 1}</td><td>{c}</td><td>{n}</td><td>{dz}</td></tr>' for i, (c, n, dz) in enumerate(rows))
    extra = ""
    if body_rec and str(body_rec.get("term") or "").strip():
        extra += f'<p class="meta" style="margin:-6px 0 12px">Term: {e(body_rec["term"].strip())}</p>'
    if body_rec and str(body_rec.get("about") or "").strip():
        extra += "".join(f"<p>{e(p.strip())}</p>" for p in re.split(r"\n\s*\n", body_rec["about"]) if p.strip())
    return f'''<h3 class="fac-group">Board of Studies in {e(subject)}</h3><p class="meta" style="margin:-6px 0 12px">{f"All teachers of {e(subject)} and of {e(DEPARTMENTS[BOS_SISTERS[subject]]['name'])}, with external members" if BOS_SISTERS.get(subject) in DEPARTMENTS else "All teachers of the subject, with external members"}</p>{extra}
<div class="tbl-wrap"><table class="tbl bos-tbl"><thead><tr><th style="width:48px">No.</th><th>Category</th><th>Name</th><th>Designation and institution</th></tr></thead><tbody>{body}</tbody></table></div>'''
def bos_panel(slug):
    boards = bos_boards(slug)
    tables = "".join(bos_table(s, t, c) for s, t, c in boards)
    _mt = [m for s, t, c in boards for m in (BODIES.get(bos_slug(s)) or {}).get("meetings") or []]
    mrows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in meetings_rows(_mt)) or \
        '<tr><td colspan="3"><span class="todo-inline">To be added after each meeting: date, syllabi or courses approved, and the minutes (PDF).</span></td></tr>'
    return f'''<div class="panel" id="bos"><h2>Board of Studies</h2>
<p class="lead">As an autonomous college, Newman College frames its own syllabi through a Board of Studies for each subject. The Head of the Department chairs it, every teacher of the subject is a member, and five members come from outside the college.</p>
{tables}
<div class="grid g2" style="margin-top:22px"><div class="card"><h3>Functions</h3>{ticks(BOS_FUNCTIONS)}</div>
<div class="card"><h3>Term and meetings</h3>{ticks(["Nominated members serve for two years.", "The Board meets at least twice a year; the Principal fixes the schedule.", "Its recommendations go to the Academic Council for approval."])}</div></div>
<h3 style="margin-top:24px">Meetings and minutes</h3>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Date</th><th>Main decisions</th><th>Minutes</th></tr></thead><tbody>{mrows}</tbody></table></div>
<p class="note" style="margin-top:10px">External members are nominated by the Academic Council, the Vice-Chancellor of Mahatma Gandhi University and the Principal; their names will appear here once nominated.</p></div>'''

# Departments whose faculty are shown in separate groups: (title, department the teachers belong to, names or None for "the rest", head)
FACULTY_GROUPS = {
    "history": [("History", "history", None, "Dr. Krishnakumar M. V."), ("Political Science", "political-science", None, None)],
}
FACULTY_GROUPS_PAGE_ONLY = set()   # departments grouped on their page but with one Board of Studies (none now)
def group_heads():
    """Heads of the groups within a department (Statistics, Biotechnology): listed with the Heads in the faculty directory."""
    return {_ok(gh) for gs in FACULTY_GROUPS.values() for _, _, _, gh in gs if gh}
def page_order(slug):
    """Names of a department's teachers in the order its page lists them (groups one after another)."""
    groups = FACULTY_GROUPS.get(slug)
    if not groups:
        lst = [f for f in DEPARTMENTS[slug]["faculty"] if f.get("group") != "English"]
        return [f["name"] for f in dept_order(slug, lst)] + [f["name"] for f in DEPARTMENTS[slug]["faculty"] if f.get("group") == "English"]
    out = []
    for gname, gdept, members, ghead in groups:
        src = [f for f in DEPARTMENTS[gdept]["faculty"] if f.get("group") != "English"]
        out += [f["name"] for f in dept_order(gdept, src) if (members is None and not any(f["name"] in (m or []) for _, _, m, _ in groups if m)) or (members and f["name"] in members)]
    return out
def dept_order(s, lst):
    """Teachers in the order of the department's page on the current college website; others follow in their existing order."""
    keys = [_ok(x) for x in OFFICIAL_FACULTY_ORDER.get(s, [])]
    def pos(f):
        k = _ok(f["name"])
        for i, o in enumerate(keys):
            if k == o or k.startswith(o) or o.startswith(k) or sorted(k) == sorted(o): return i
        return len(keys)
    return sorted(lst, key=pos)
# Keep each department's list in its official order everywhere (department page, colleagues on profiles,
# publications), so the order set in the admin panel is the order shown.
for _s in ORDER:
    DEPARTMENTS[_s]["faculty"] = dept_order(_s, DEPARTMENTS[_s]["faculty"])

# One classified list of recent achievements, used by department pages, profiles and the Achievements page
ACHIEVEMENTS = []
for _d, _sl, _t, _txt, _c, _code, _s in INSTA_MORE:
    if _sl in ACH_KIND and _sl not in NOT_PUBLISHED:
        ACHIEVEMENTS.append({"date": _d, "kind": ACH_KIND[_sl], "dept": _s, "title": _t, "text": _txt, "href": f"news/{_sl}.html"})
for _d, _sl, _t, _txt, _c, _ig in INSTA_NEWS:
    if _sl != "kirf-2025-21st-rank":
        ACHIEVEMENTS.append({"date": _d, "kind": "institutional", "dept": "", "title": _t, "text": _txt, "href": f"news/{_sl}.html"})
for _d, _t, _u in ANNOUNCEMENTS:
    _m = re.match(r"^/news-events/([^/]+)/?$", _u)
    if _m and _m.group(1) in WEB_ACH:
        _k, _s, _txt = WEB_ACH[_m.group(1)]
        ACHIEVEMENTS.append({"date": _d, "kind": _k, "dept": _s, "title": _t, "text": _txt, "href": f"news/{_m.group(1)}.html"})
def club_photo_src(p, card=True):
    if p.startswith("U:"): return U + p[2:], U + p[2:]
    if p.startswith("https://"): return p, p          # a full address (old banners, photographs uploaded in the admin)
    return "{R}" + p + ("-card" if card else "") + ".jpg", "{R}" + p + ".jpg"
def club_photo(p, cap, href="", cls="cphoto"):
    sm, full = club_photo_src(p)
    return (f'<figure class="{cls}"><button type="button" class="zbtn" data-zoom="{e(cap)}" data-full="{full}" data-small="{sm}"' + (f' data-href="{e(href)}"' if href else "")
            + f' aria-label="Enlarge photo: {e(cap)}"><img src="{sm}" alt="" loading="lazy"></button><figcaption>{e(cap)}</figcaption></figure>')
for _d, _t, _txt in NCC_NEWS:
    if _d in ("2026-02-24", "2025-02-07", "2025-01-27", "2025-08-15"):
        ACHIEVEMENTS.append({"date": _d, "kind": "students", "dept": "", "title": "NCC: " + _t, "text": _txt, "href": "clubs/ncc.html#news"})
for _d, _t, _txt in NCC_BAND["events"]:
    ACHIEVEMENTS.append({"date": _d, "kind": "students", "dept": "", "title": "NCC band: " + _t, "text": _txt, "href": "clubs/ncc.html#band"})

# Clubs: one page each; achievements are tagged with the club they belong to
def club_slug(n):
    if "(CSM)" in n: return "csm"
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"\(.*?\)", "", n).lower()).strip("-")
CLUB_LIST = [("ncc", "NCC"), ("nss", "NSS")] + [(club_slug(n), n) for n, d, c in CLUBS_FULL]
import centres_2701
CENTRE_LIST = [(club_slug(n), n) for n in centres_2701.CENTRES]     # pages like the clubs', but marked as cells in the admin
CLUB_NAME = dict(CLUB_LIST)
CLUB_KEYS = [(r"\bncc\b|\bband\b|republic day", "ncc"), (r"\bnss\b", "nss"), (r"quiz", "quiz-club"), (r"debate|elocution|speech competition|model united nations", "debate-club"),
             (r"\bdance\b", "dance-club"), (r"\bmusic\b|\bsong\b|singing", "music-club"), (r"entrepreneur", "entrepreneur-development-club")]
for _a in ACHIEVEMENTS:
    _txt = (_a["title"] + " " + _a["text"]).lower(); _a["club"] = ""
    if _a["kind"] in ("students", "sports"):
        for _pat, _sl in CLUB_KEYS:
            if re.search(_pat, _txt): _a["club"] = _sl; break
# Achievements entered in the admin panel (db_content.py; none when there is no database snapshot)
import db_content as _DB
import student_classes
ACHIEVEMENTS.extend(_DB.achievements(set(DEPARTMENTS), set(CLUB_NAME)))
def club_achievements(slug):
    return [a for a in ACHIEVEMENTS if a.get("club") == slug or slug in a.get("clubs", ())]

ACHIEVEMENTS.sort(key=lambda a: a["date"], reverse=True)
ACH_NAMES = {"institutional": "Institutional", "faculty": "Faculty", "students": "Students", "sports": "Sports", "alumni": "Alumni"}

def dept_achievements(slug):
    out = []
    for a in ACHIEVEMENTS:
        if a["dept"] == slug or slug in a.get("depts", ()) or (slug == "physical-education" and a["kind"] == "sports"):
            # students of several departments: this department's page names its own students only (student_classes.py)
            own = student_classes.text_for(a["people"], slug) if len({d for _, d, _ in a.get("people", ())}) > 1 else ""
            out.append(dict(a, text=own) if own else a)
    return out

def ach_list(items, show_dept=True):
    return '<ul class="achl">' + "".join(
        f'<li><span class="pill{" gold" if a["kind"] in ("faculty", "institutional") else ""}">{ACH_NAMES[a["kind"]]}</span> <a href="{{R}}{a["href"]}"><b>{e(a["title"])}</b></a>'
        f'<p>{e(a["text"])}</p><span class="meta">{long_date(a["date"])}' + (f' · <a href="{{R}}departments/{a["dept"]}.html">{e(DEPARTMENTS[a["dept"]]["name"])}</a>' if show_dept and a["dept"] else "") + (f' · <a href="{{R}}clubs/{a["club"]}.html">{e(CLUB_NAME[a["club"]])}</a>' if a.get("club") else "") + '</span></li>' for a in items) + "</ul>"

EVENT_PAGES = _DB.event_pages()

def cell_updates(tag, heading="", most=5, kind="cell", leave_out=()):
    """The latest items marked with a cell or committee in the admin, as a short list (nothing when there are none)."""
    rows = _DB.cell_items(tag, kind, leave_out)[:most] if tag else []
    if not rows: return ""
    return heading + '<ul class="cell-updates">' + "".join(f'<li><a href="{{R}}{u}">{e(t)}</a> {badge_for(u)} <span class="meta">{long_date(d)}</span></li>' for d, t, u in rows) + "</ul>"

SCHOOLS = [(n, s, d) for sl, n, s, d, i in SCHOOLS_FULL]

OUT = os.environ.get("NEWMAN_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")   # NEWMAN_OUT: tests build elsewhere
BUILD_DATE = "25 November 2026"
LOGO_HAS_TEXT = True   # set False if the logo file is an emblem only (then the college name is shown beside it)

e = lambda s: html.escape(str(s), quote=True)
PAGES = []  # (url, title, html) for the search index

ICON = {
    "a11y": '<svg aria-hidden="true" focusable="false" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="7.2" r="1.3" fill="currentColor" stroke="none"/><path d="M7.5 9.6l4.5 1 4.5-1M12 10.6v3.4l-2.3 4.4M12 14l2.3 4.4"/></svg>',
    "search": '<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>',
    "menu": '<svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": '<svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "phone": '<svg aria-hidden="true" focusable="false" width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
    "mail": '<svg aria-hidden="true" focusable="false" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "fb": '<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg>',
    "ig": '<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
    "yt": '<svg aria-hidden="true" focusable="false" width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 00-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 002.4 7.2 26 26 0 002 12a26 26 0 00.4 4.8 2.5 2.5 0 001.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 001.8-1.8A26 26 0 0022 12a26 26 0 00-.4-4.8zM10 15V9l5.2 3L10 15z"/></svg>',
}

def ext(path):
    return path if path.startswith("http") else SITE + path

INTERNAL = {
    "/rti-declaration/": "rti.html", "/academics/scholarships-prizes/": "scholarships.html", "/photo-gallery/": "gallery.html",
    "/organogram/": "administration.html#organogram", "/iqac/aqar/": "iqac.html#aqar", "/iqac/ssr/": "iqac.html#ssr", "/nirf-report/": "nirf.html",
    "/nirf-data-certificate/": "nirf.html", "/about-nirf/": "nirf.html", "/cod-of-conduct/": "governance/code-of-conduct.html", "/linways-app/": "portals.html",
    "/result-analysis/": "examinations.html#analysis", "/research-and-publications/research-centres/research-promotion-committee/": "research.html#committee",
    "/academic/internal-evaluation/": "internal-evaluation.html", "/mgu-regulations/": "exam-faq.html#regulations", "/grievance-cell/": "grievance.html", "/contact-us/": "contact.html",
    "/anti-ragging-cell/": "cells.html#anti-ragging", "/internal-compliant-committee/": "cells.html#icc", "/student-corner/sc-st-monitoring-cell/": "cells.html#sc-st",
    "/tender/": "notices.html#tenders", "/alumni-login/": "alumni.html#portal", "/alumni-registration/": "alumni.html#portal",
    "/learning-outcomes/": "academics.html#outcomes", "/research-policy-code-of-ethics/": "research.html#policy", "/iic/": "innovation.html#iic",
    "/iedc-nmc/": "innovation.html#iedc", "/ipr-cell/": "innovation.html#ipr", "/counselling/": "facilities.html#student-life", "/hostel/": "facilities.html#student-life",
    "/administrative-staff/": "administration.html#officers", "/office-staffs/": "administration.html#staff", "/about-us/retired-teachers/": "retired.html",
    "/national-service-scheme-nss/": "campus-life.html#nss", "/ugc-stride/": "research.html#stride", "/list-of-placed-students/": "campus-life.html#placement",
    "/obe/": "academics.html#obe", "/academic-calendar/": "academics.html#calendar", "/iqac/composition/": "governance/iqac.html",
    "/iqac-meeting-minutes-atr/": "iqac.html#minutes", "/iqac-strategic-plan/": "iqac.html#initiatives", "/iqac-initiatives/": "iqac.html#initiatives",
    "/iqac-policies/": "iqac.html#policies", "/iqac/best-practices/": "iqac.html#policies", "/institutional-distinctiveness/": "iqac.html#policies",
    "/audit-practices/": "iqac.html#initiatives", "/iiqa/": "iqac.html#naac", "/iqac/students-satisfaction-survey/": "iqac.html#feedback",
    "/iqac/stakeholders-feedback-on-academic-performance-and-ambience/": "iqac.html#feedback", "/curriculum-feedback/": "iqac.html#feedback",
    "/certificate-of-accreditation/": "iqac.html#naac", "/peer-team-report/": "iqac.html#naac", "/naac-steering-committee/": "iqac.html#naac",
    "/students-feedback-2/": "iqac.html#feedback", "/teachers-feedback/": "iqac.html#feedback", "/alumni-feedback/": "iqac.html#feedback",
    "/employers-feedback/": "iqac.html#feedback", "/parentss-feedback/": "iqac.html#feedback", "/task-force/": "governance/committees.html",
    "": "index.html", "/": "index.html",
}

def internal_for(href):
    """Map a page on the current website to its page in the model. Returns None for files and outside sites,
    "" when the link should become plain text (a source reference)."""
    h = href
    for pre in ("https://newmancollege.ac.in", "http://newmancollege.ac.in", "https://www.newmancollege.ac.in", SITE):
        if h.startswith(pre):
            h = h[len(pre):]
    if h.startswith("http") or "/uploads/" in h or re.search(r"\.(pdf|docx?|jpe?g|png|xlsx?)$", h, re.I):
        return None
    if h in INTERNAL:
        return INTERNAL[h]
    m = re.match(r"^/news-events/([^/]+)/?$", h)
    if m:
        return f"news/{m.group(1)}.html"
    if h.startswith(("/wp-faculty/", "/departments-faculty/", "/wp_department/", "/science/")):
        return ""
    return None

def xa(href, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    m = internal_for(href)
    if m == "":
        return text
    if m:
        return f'<a{c} href="{{R}}{m}">{text}</a>'
    doc = re.search(r"\.(pdf|docx?)$", href, re.I)
    tag = f' <span class="ftype">{doc.group(1).upper()}</span>' if doc else ' <span aria-hidden="true">↗</span>'
    return f'<a{c} href="{e(ext(href))}" target="_blank" rel="noopener">{text}{tag}</a>'

TITLES = r"^(Prof\.|Dr\.|Fr\.|Sr\.|Mr\.|Ms\.|Mrs\.|Capt\.|Captain|Maj\.|Major|Rev\.|Sri\.|Smt\.|Msgr\.|Mar|Late|Adv\.|Shri\.|Lt\.)\s+"
def initials(name):
    n = name
    for _ in range(6):
        n = re.sub(TITLES, "", n.strip())
    parts = [p for p in re.split(r"[\s.]+", n) if p and p[0].isalpha()]
    if not parts: return "NC"
    first = parts[0][0]
    last = next((p[0] for p in reversed(parts[1:]) if len(p) > 1), parts[-1][0] if len(parts) > 1 else "")
    return (first + last).upper()

def fmt_date(d):
    dt = datetime.date.fromisoformat(d)
    return dt.strftime("%d"), dt.strftime("%b %Y")

def long_date(d):
    return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

# ------------------------------------------------------------------ layout --
def mega(cols, inner):
    return f'<div class="mega"><div class="wrap" style="--cols:{cols}">{inner}</div></div>'

def col(title, links):
    lis = "".join(f"<li>{l}</li>" for l in links)
    return f'<div><p class="mh">{e(title)}</p><ul>{lis}</ul></div>'

def nav_html(r, active):
    a = lambda href, text: f'<a href="{r}{href}">{text}</a>'
    x = lambda href, text: f'<a href="{href}" target="_blank" rel="noopener">{text} <span aria-hidden="true">↗</span></a>'
    proposed = ' <span class="tag-p gold">Autonomy</span>'
    dep_links = lambda slugs: [a(f"departments/{s}.html", e(DEPARTMENTS[s]["name"])) for s in slugs]
    about = mega(4,
        col("The College", [a("about.html", "About Newman"), a("about.html#vision", "Vision and mission"), a("about.html#history", "History and milestones"), a("about.html#newman", "St. John Henry Newman"), a("achievements.html", "Achievements"), a("iqac.html#naac", "Accreditation and recognition"), a("contact.html", "Contact and location")]) +
        col("Governance", [a("administration.html", "Administration and officers"), a("succession.html", "Succession list"), a("administration.html#principal", "Principal's message"), a("governance.html", "Governance"), a("governance/managing-council.html", "Managing Council"), a("governance/college-council.html", "College Council"), a("governance/committees.html", "Committees and cells"), a("governance/code-of-conduct.html", "Code of conduct"), a("governance/autonomy.html", "Bodies for autonomy" + proposed)]) +
        col("People", [a("faculty.html", "Faculty directory"), a("administration.html#staff", "Office staff"), a("retired.html", "Retired teachers and staff"), a("alumni.html", "Alumni")]) +
        f'<div class="promo"><b>NAAC A++ · CGPA 3.71</b>Fourth cycle of accreditation (2024).<br><br><a href="{r}iqac.html#naac">Accreditation details</a></div>')
    acad = mega(5,
        col("Programmes", [a("academics.html#ug", "Undergraduate (Honours)"), a("academics.html#pg", "Postgraduate"), a("academics.html#phd", "Doctoral (PhD)"), a("academics.html#ignou", "IGNOU Study Centre"), a("academics.html#outcomes", "Learning outcomes"), a("academics.html#obe", "Outcome-based education")]) +
        col("Schools", [a("departments.html", "All schools and departments")] + [a(f"schools/{x0[0]}.html", e(x0[1])) for x0 in SCHOOLS_FULL]) +
        col("Teaching and learning", [a("faculty.html", "Faculty directory"), a("academics.html#calendar", "Academic calendar"), a("internal-evaluation.html", "Internal evaluation"), a("scholarships.html", "Scholarships and prizes"), a("library.html", "Library")]) +
        col("Departments", dep_links(sorted(ORDER, key=lambda s: DEPARTMENTS[s]["name"]))).replace("<div>", '<div class="span2">', 1))
    res = mega(4,
        col("Research at Newman", [a("research.html", "Overview"), a("research.html#centres", "Research centres"), a("research.html#guides", "Research guides"), a("research.html#other-centres", "Guides at other centres"), a("research.html#scholars", "Research scholars"), a("research.html#phds", "PhDs produced")]) +
        col("Output", [a("publications.html", "Publications by school"), a("research.html#projects", "Funded projects"), a("research.html#stride", "UGC STRIDE project"), a("research.html#dbt-star", "DBT Star College scheme"), a("research.html#patents", "Patents"), a("research.html#journals", "Journals")]) +
        col("Policy and innovation", [a("research.html#policy", "Research policy"), a("research.html#committee", "Research Promotion Committee"), a("innovation.html#iic", "Innovation Council (IIC)"), a("innovation.html#iedc", "IEDC and ED Club"), a("innovation.html#ipr", "IPR Cell")]) +
        col("Research centres", [a(f"departments/{s}.html#research", e(n)) for n, s, y in PHD]))
    adm = mega(3,
        col("Admissions 2027–28", [a("admissions.html", "Overview and latest update"), a("admissions.html#programmes", "Programmes"), a("programme-finder.html", "Find your programme"), a("admissions.html#apply", "How to apply"), a("admissions.html#quotas", "Quotas and reservation"), a("admissions.html#documents", "Fees and documents"), a("admissions.html#dates", "Important dates"), a("admissions.html#faq", "Admission FAQ")]) +
        col("Apply online", [x(COLLEGE["mgu_cap"], "MGU-CAP portal (UG and PG)"), x(COLLEGE["admission_portal"], "College application portal"), x(COLLEGE["fee_portal"], "Fee payment"), a("admissions.html#helpdesk", "Admission help desk"), a("notices.html#admissions", "Admission notices")]) +
        f'<div class="promo"><b>Admissions 2027–28</b>Undergraduate Honours and postgraduate admissions through the MG University Centralised Allotment Process.<br><br><a href="{r}admissions.html">Start here</a></div>')
    exam = mega(3,
        col("Controller of Examinations", [a("examinations.html", "CoE office" + proposed), a("exam-notifications.html", "Exam notifications"), a("exam-calendar.html", "Exam calendar"), a("timetables.html", "Time tables"), a("exam-fees.html", "Examination fees"), a("exam-applications.html", "Applications and forms"), a("examinations.html#results", "Results"), a("exam-faq.html", "FAQ and regulations")]) +
        col("Assessment", [a("internal-evaluation.html", "Internal evaluation"), a("internal-evaluation.html#grievance", "Evaluation grievances"), a("examinations.html#analysis", "Result analysis"), a("rank-holders.html", "University rank holders")]) +
        f'<div class="promo"><b>Ready for autonomy</b>Modelled on Nirmala College (Autonomous), Muvattupuzha. Until autonomy, end-semester examinations are conducted by MG University.<br><br><a href="{r}examinations.html#results">Results</a></div>')
    camp = mega(3,
        col("Student life", [a("clubs/ncc.html", "NCC and the NCC band"), a("clubs/nss.html", "NSS"), a("departments/physical-education.html", "Sports and physical education"), a("campus-life.html#clubs", "Clubs and forums"), a("campus-life.html#centres", "Study centres"), a("campus-life.html#placement", "Placement cell"), a("gallery.html", "Gallery")]) +
        col("Support", [a("cells.html", "Cells and committees"), a("cells.html#grievance", "Grievance redressal"), a("cells.html#anti-ragging", "Anti-ragging"), a("cells.html#icc", "Internal Complaints Committee"), a("scholarships.html", "Scholarships"), a("portals.html", "Student portals and apps")]) +
        col("Campus", [a("campus-tour.html", "Campus tour"), a("facilities.html", "Facilities"), a("library.html", "Library"), a("facilities.html#sports", "Sports facilities"), a("facilities.html#student-life", "Hostel and counselling"), a("facilities.html#rusa", "RUSA infrastructure grant"), a("news.html", "News and events"), a("tenders.html", "Tenders"), a("news.html#newsletter", "Newman News (e-newsletter)")]))
    iq = mega(3,
        col("IQAC", [a("iqac.html", "About IQAC"), a("iqac.html#initiatives", "Initiatives"), a("iqac.html#minutes", "Minutes and action taken"), a("iqac.html#policies", "Policies and best practices"), a("iqac.html#feedback", "Feedback")]) +
        col("Accreditation and ranking", [a("iqac.html#naac", "NAAC (A++, 3.71)"), a("iqac.html#ssr", "Self Study Reports"), a("iqac.html#aqar", "AQAR"), a("nirf.html", "NIRF"), a("iqac.html#rankings", "KIRF")]) +
        f'<div class="promo"><b>Quality first</b>The IQAC leads continuous assessment and improvement across academics and administration.<br><br><a href="{r}iqac.html">Visit IQAC</a></div>')
    # Pages made in the admin panel join the first column of their menu, or get a tab of their own
    def _dbl(m, key):
        extra = "".join(f'<li><a href="{r}{h}">{e(lab)}</a></li>' for h, lab in _DB.menu_links(key))
        return m.replace("</ul>", extra + "</ul>", 1) if extra else m
    about, acad, res, adm, exam, camp, iq = (_dbl(about, "about"), _dbl(acad, "academics"), _dbl(res, "research"), _dbl(adm, "admissions"),
                                             _dbl(exam, "exams"), _dbl(camp, "campus"), _dbl(iq, "iqac"))
    items = [("about", "About", about), ("academics", "Academics", acad), ("research", "Research", res), ("admissions", "Admissions", adm),
             ("exams", "Examinations", exam), ("campus", "Campus Life", camp), ("iqac", "IQAC", iq)]
    lis = ""
    for key, label, m in items:
        cls = ' class="active"' if key == active else ""
        lis += f'<li{cls}><button type="button" aria-expanded="false">{label}<i class="caret"></i></button>{m}</li>'
    for h, lab in _DB.menu_links("top"):
        cls = ' class="active"' if active == "top:" + h[len("pages/"):-len(".html")] else ""
        lis += f'<li{cls}><a href="{r}{h}">{e(lab)}</a></li>'
    cls = ' class="active"' if active == "notices" else ""
    lis += f'<li{cls}><a href="{r}notices.html">Notices</a></li>'
    return f'''<nav class="nav" aria-label="Main"><button class="icon-btn close" data-close-nav aria-label="Close menu">{ICON["close"]}</button><ul>{lis}</ul></nav>'''

def ridges(front="#FAFBFE"):
    return ""   # v4.1: the mountain-ridge waves are replaced by a clean, straight edge

def header(r, active):
    a = lambda href, text: f'<a href="{r}{href}">{text}</a>'
    brand_cls = "brand" + ("" if LOGO_HAS_TEXT else " show-name")
    x = lambda href, text: f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'   # no arrow: the three logins look alike
    logins = "".join(f"<li>{v}</li>" for v in [x(LINWAYS["web"], "Staff"), a("portals.html", "Students"), a("alumni.html#portal", "Alumni")])
    return f'''
<a class="skip" href="#main">Skip to content</a>
<nav class="utility" aria-label="Contact and quick links"><div class="wrap">
  <div class="u-left"><a href="tel:+914862222686">{ICON["phone"]} 04862-222686</a><a href="mailto:{COLLEGE["email"]}">{ICON["mail"]} {COLLEGE["email"]}</a><span class="u-soc"><a href="{COLLEGE["facebook"]}" target="_blank" rel="noopener" aria-label="Facebook">{ICON["fb"]}</a><a href="{COLLEGE["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{ICON["ig"]}</a><a href="{COLLEGE["youtube"]}" target="_blank" rel="noopener" aria-label="YouTube">{ICON["yt"]}</a></span></div>
  <div class="u-right">
    {a("notices.html", "Notices")}{a("nirf.html", "NIRF")}{a("contact.html", "Contact")}
    <div class="u-drop"><button type="button" aria-expanded="false">Logins <i class="caret" aria-hidden="true"></i></button><ul>{logins}</ul></div>
    <a class="hl" href="{r}admissions.html">Admissions 2027–28</a>
  </div>
</div></nav>
<header class="header{' extra-tab' if _DB.menu_links("top") else ''}"><div class="wrap">
  <a class="brand" href="{r}index.html" aria-label="Newman College, Thodupuzha: home">
    <img class="logo-banner" src="{r}assets/photos/newman-banner-decor-460.webp" srcset="{r}assets/photos/newman-banner-decor-460.webp 460w, {r}assets/photos/newman-banner-decor-690.webp 690w" sizes="(max-width: 640px) 177px, (max-width: 1120px) 186px, (max-width: 1240px) 212px, 256px" alt="Newman College (Autonomous), Thodupuzha" width="460" height="104" fetchpriority="high">
  </a>
  <div class="naac-seal"><a href="{r}iqac.html#naac" title="Accredited by NAAC with A++ grade, CGPA 3.71"><img src="{r}assets/photos/naac-a-plus-plus-120.webp" srcset="{r}assets/photos/naac-a-plus-plus-120.webp 1x, {r}assets/photos/naac-a-plus-plus-180.webp 1.5x" alt="Accredited by NAAC with A++ grade, CGPA 3.71" width="129" height="120" decoding="async"></a></div>
  {nav_html(r, active)}
  <button class="search-pill" type="button" data-search aria-label="Search the site">{ICON["search"]}<span>Search Newman</span><kbd>/</kbd></button>
  <button class="icon-btn search-icon" type="button" data-search aria-label="Search the site">{ICON["search"]}</button>
  <button class="icon-btn a11y-btn" type="button" data-a11y aria-expanded="false" aria-controls="a11y-panel" aria-label="Accessibility options" title="Accessibility options">{ICON["a11y"]}</button>
  <button class="icon-btn burger" type="button" data-open-nav aria-label="Open menu">{ICON["menu"]}</button>
  <div class="naac-seal kirf-seal"><a href="{r}iqac.html#rankings" title="21st rank in KIRF 2025"><img src="{r}assets/photos/kirf-21st-rank-120.webp" srcset="{r}assets/photos/kirf-21st-rank-120.webp 1x, {r}assets/photos/kirf-21st-rank-180.webp 1.5x" alt="21st rank in the Kerala Institutional Ranking Framework (KIRF) 2025" width="101" height="120" decoding="async"></a></div>
</div></header>
<div class="a11y-panel" id="a11y-panel" role="dialog" aria-labelledby="a11y-h" hidden>
  <div class="a11y-head"><h2 id="a11y-h">Accessibility options</h2><button type="button" class="icon-btn" data-a11y-close aria-label="Close accessibility options">{ICON["close"]}</button></div>
  <div class="a11y-size"><span id="a11y-ts">Text size</span><div class="a11y-seg" role="group" aria-labelledby="a11y-ts"><button type="button" data-a11y-size="-1" aria-label="Smaller text">A&minus;</button><output data-a11y-size-val aria-live="polite">100%</output><button type="button" data-a11y-size="1" aria-label="Larger text">A+</button></div></div>
  <div class="a11y-toggles">
    <button type="button" class="a11y-tog" data-a11y-toggle="contrast" aria-pressed="false"><b>High contrast</b><span>Black text on white, stronger outlines</span></button>
    <button type="button" class="a11y-tog" data-a11y-toggle="readable" aria-pressed="false"><b>Readable text</b><span>Plain font, wider letter and line spacing</span></button>
    <button type="button" class="a11y-tog" data-a11y-toggle="links" aria-pressed="false"><b>Highlight links</b><span>Underline every link</span></button>
    <button type="button" class="a11y-tog" data-a11y-toggle="motion" aria-pressed="false"><b>Stop movement</b><span>No animations or scrolling text</span></button>
    <button type="button" class="a11y-tog" data-a11y-toggle="cursor" aria-pressed="false"><b>Large pointer</b><span>A bigger mouse pointer</span></button>
  </div>
  <div class="a11y-foot"><button type="button" class="btn ghost" data-a11y-reset>Reset</button><a href="{r}accessibility.html">Accessibility help</a></div>
</div>
<div class="scrim" aria-hidden="true"></div>'''

def footer(r):
    a = lambda href, text: f'<a href="{r}{href}">{text}</a>'
    deps = "".join(f"<li>{a('departments/' + s + '.html', e(DEPARTMENTS[s]['name']))}</li>" for s in ORDER)
    ridge = ""
    return f'''
<footer class="footer">{ridge}<div class="wrap">
  <div class="top">
    <div class="f-brand"><b>Newman College</b>
      <p>{e(COLLEGE["address"].replace("Newman College, ", "", 1))}<br>Phone: 04862-222686, 229797<br>IGNOU Study Centre: {COLLEGE["ignou_phone"]}<br><a href="mailto:{COLLEGE["email"]}">{COLLEGE["email"]}</a></p>
      <div class="soc"><a href="{COLLEGE["facebook"]}" target="_blank" rel="noopener" aria-label="Facebook">{ICON["fb"]}</a><a href="{COLLEGE["instagram"]}" target="_blank" rel="noopener" aria-label="Instagram">{ICON["ig"]}</a><a href="{COLLEGE["youtube"]}" target="_blank" rel="noopener" aria-label="YouTube">{ICON["yt"]}</a></div>
    </div>
    <div><h2 class="f-h">Quick links</h2><ul>
      <li>{a("academics.html", "Programmes")}</li><li>{a("admissions.html", "Admissions")}</li><li>{a("research.html", "Research")}</li><li>{a("examinations.html", "Examinations")}</li>
      <li>{a("achievements.html", "Achievements")}</li><li>{a("facilities.html", "Facilities")}</li><li>{a("notices.html", "Notices")}</li><li>{a("portals.html", "Student portal")}</li><li>{a("grievance.html", "Student grievances")}</li></ul></div>
    <div><h2 class="f-h">Departments</h2><ul class="deps">{deps}</ul></div>
    <div><h2 class="f-h">Useful links</h2><ul>
      <li><a href="https://www.mgu.ac.in/" target="_blank" rel="noopener">MG University</a></li><li><a href="https://www.ugc.gov.in/" target="_blank" rel="noopener">UGC</a></li>
      <li><a href="https://www.kshec.kerala.gov.in/" target="_blank" rel="noopener">KSHEC</a></li><li><a href="https://www.nirfindia.org/" target="_blank" rel="noopener">NIRF</a></li><li><a href="{COLLEGE["fee_portal"]}" target="_blank" rel="noopener">Fee payment</a></li><li><a href="{COLLEGE["map_link"]}" target="_blank" rel="noopener">Find us on the map</a></li></ul></div>
  </div>
  <div class="bottom"><span>© {datetime.date.today().year} Newman College, Thodupuzha. All rights reserved.</span><span class="legal">{a("accessibility.html", "Accessibility")}{a("privacy.html", "Privacy policy")}{a("terms.html", "Terms of use")}<button type="button" class="linkish" data-privacy-settings>Privacy settings</button>{a("sitemap.html", "Site map")}</span></div>
</div></footer>
<div class="search" role="dialog" aria-modal="true" aria-label="Search the site"><div class="box"><div class="bar">{ICON["search"]}<input id="sq" type="search" placeholder="Search programmes, departments, people…" autocomplete="off" aria-label="Search"><kbd>Esc</kbd></div><div class="res" id="sres"></div></div></div>
<button class="totop" aria-label="Back to top">↑</button>
<button class="ask-fab" type="button" data-ask aria-haspopup="dialog" aria-controls="ask-panel"><span class="ask-ic" aria-hidden="true">✦</span><span class="ask-l">Ask Newman</span></button>'''


SMALL_WORDS = {"a", "an", "the", "is", "are", "am", "was", "were", "be", "been", "and", "but", "or", "nor", "for", "so", "yet", "as", "at", "by", "in", "of", "off", "on", "per",
               "to", "up", "via", "with", "from", "into", "onto", "over", "than", "vs", "upon", "within", "without", "after", "before", "about", "under", "across", "between", "through", "during", "among", "against", "around", "along", "beyond", "toward", "towards", "until", "since", "beside", "below", "above", "near", "like"}
KEEP_LOWER_HYPHEN = {"mail"}

def _tc_word(w, first):
    if w[0].isupper() or any(c.isupper() for c in w[1:]) or any(c.isdigit() for c in w):
        return w
    if not first and w.lower() in SMALL_WORDS:
        return w.lower()
    return w[0].upper() + w[1:]

def title_case_text(segments):
    """Title-case a run of text segments (tags passed through), keeping acronyms, names and entities intact."""
    out = []; state = {"first": True}
    def word(m):
        t = m.group(0)
        if t.startswith("&"):
            return t
        if m.start() > 0 and m.string[m.start() - 1] == "-" and t.lower() in KEEP_LOWER_HYPHEN:
            return t
        if m.string[max(0, m.start() - 6):m.start()] in ("&#x27;", "&#39;") or (m.start() > 0 and m.string[m.start() - 1] in "’'"):
            return t  # the "s" of "Women's"
        if m.start() > 0 and m.string[m.start() - 1].isdigit() and t in ("st", "nd", "rd", "th"):
            return t  # ordinals: "21st", not "21St"
        if m.start() > 0 and m.string[m.start() - 1] == "(" and len(t) <= 4 and t.islower():
            return t  # statute clauses such as 4(1)(b), 8(1)(j)
        r = _tc_word(t, state["first"]); state["first"] = False
        return r
    for seg in segments:
        if seg.startswith("<"):
            out.append(seg); continue
        parts = re.split(r"([:—–?!]\s+)", seg)
        for k, p in enumerate(parts):
            if k % 2 == 1:
                out.append(p); state["first"] = True; continue
            out.append(re.sub(r"&[#\w]+;|[A-Za-z][A-Za-z'’]*", word, p))
    return "".join(out)

def title_case_headings(page):
    def fix(m):
        inner = m.group(3)
        if "data-keep-case" in m.group(1):      # a heading written in sentence case on purpose
            return m.group(0)
        if 'class="meta"' in inner and inner.strip().startswith("<"):
            pass
        segs = re.split(r"(<[^>]+>)", inner)
        # leave nested small print (counts, tags) alone
        return m.group(1) + title_case_text(segs) + m.group(4)
    page = re.sub(r"(<(h[1-6])\b[^>]*>)(.*?)(</\2>)", fix, page, flags=re.S)
    page = re.sub(r"(<(th|summary|legend)\b[^>]*>)(.*?)(</\2>)", fix, page, flags=re.S)
    page = re.sub(r'(<a class="qa"[^>]*><(b)>)(.*?)(</\2>)', fix, page, flags=re.S)
    page = re.sub(r'(<(div) class="eyebrow"[^>]*>)(.*?)(</\2>)', fix, page, flags=re.S)
    page = re.sub(r'(<(p) class="mh"[^>]*>)(.*?)(</\2>)', fix, page, flags=re.S)
    # Menus, tabs, side menus, sub-navigation, breadcrumbs and footer lists are headings too: same capitalisation.
    def anchors(frag):
        def one(m):
            txt = m.group(2)
            if "@" in txt or "http" in txt or "www." in txt: return m.group(0)
            return m.group(1) + title_case_text(re.split(r"(<[^>]+>)", txt)) + m.group(3)
        return re.sub(r"(<a\b[^>]*>)(.*?)(</a>)", one, frag, flags=re.S)
    page = re.sub(r'(<p class="mh">.*?</p><ul>)(.*?)(</ul>)', lambda m: m.group(1) + anchors(m.group(2)) + m.group(3), page, flags=re.S)
    page = re.sub(r'<a\b[^>]*\bdata-tab=[^>]*>.*?</a>', lambda m: anchors(m.group(0)), page, flags=re.S)
    page = re.sub(r'(<aside class="side-menu"[^>]*>)(.*?)(</aside>)', lambda m: m.group(1) + anchors(m.group(2)) + m.group(3), page, flags=re.S)
    page = re.sub(r'(<nav class="subnav"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + anchors(m.group(2)) + m.group(3), page, flags=re.S)
    page = re.sub(r'(<nav class="crumbs"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + title_case_text(re.split(r"(<[^>]+>)", m.group(2))) + m.group(3), page, flags=re.S)
    def foot(m):
        return re.sub(r"(<ul\b[^>]*>)(.*?)(</ul>)", lambda u: u.group(1) + anchors(u.group(2)) + u.group(3), m.group(0), flags=re.S)
    page = re.sub(r"<footer\b.*?</footer>", foot, page, flags=re.S)
    page = re.sub(r'(<span class="legal">)(.*?)(</span></div>)', lambda m: m.group(1) + title_case_text(re.split(r"(<[^>]+>)", m.group(2))) + m.group(3), page, flags=re.S)
    return page

def layout(url, title, body, active="", desc="", search_text=None, kind="page", sub="", root=None):
    if PRODUCTION and url in INTERNAL_PAGES:
        return
    depth = url.count("/")
    r = root if root is not None else "../" * depth
    full_title = f"{seo.unique_title(title, body)} | {SITE_NAME}" if title != "Home" else "Newman College, Thodupuzha | NAAC A++ | Since 1964"
    desc = seo.describe(body, desc) or DEFAULT_DESCRIPTION
    head_extra = seo.head_tags(url, full_title, title, desc, body, r)
    hero_preload = (f'<link rel="preload" href="{r}assets/fonts/newsreader-latin-wght-italic.woff2" as="font" type="font/woff2" crossorigin>\n'
                    f'<link rel="preload" as="image" type="image/webp" href="{r}assets/photos/front-gate.webp" media="(min-width: 761px)" fetchpriority="high">\n'
                    f'<link rel="preload" as="image" type="image/webp" href="{r}assets/photos/front-gate-900.webp" media="(max-width: 760px)" fetchpriority="high">\n') if url == "index.html" else ""
    robots = "" if PRODUCTION and url != "404.html" else '<meta name="robots" content="noindex, nofollow">\n'
    page = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
{head_extra}
<meta name="theme-color" content="#121A4A">
<link rel="icon" href="{r}favicon.ico" sizes="32x32"><link rel="icon" type="image/svg+xml" href="{r}assets/icons/icon.svg"><link rel="apple-touch-icon" href="{r}assets/icons/apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
<link rel="preload" href="{r}assets/fonts/figtree-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/newsreader-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{hero_preload}<link rel="stylesheet" href="{r}assets/style.css">
<script src="{r}assets/a11y-init.js"></script>
<script src="{r}assets/main.js" defer></script>{seo.analytics_tag()}
</head>
<body data-root="{r}">
{header(r, active)}
<main id="main" tabindex="-1">
{body.replace("{R}", r)}
</main>
{footer(r)}
</body>
</html>'''
    page = title_case_headings(page)
    page = seo.localise(page, r)
    page = seo.polish_images(page, r, OUT)
    path = os.path.join(OUT, url)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)
    if url != "404.html":
        PAGES.append((url, title, search_text if search_text is not None else body, kind, sub))

SLANTS = '<span class="slants l" aria-hidden="true"></span><span class="slants r" aria-hidden="true"></span>'
def page_hero(title, crumbs, sub="", bg="", badges=(), tile=""):
    c = '<a href="{R}index.html">Home</a>' + "".join(f"<span>/</span>{x}" for x in crumbs if x)
    bgd = f'<div class="bg" style="background-image:url(\'{e(bg)}\')"></div>' if bg else ""
    hcls = "page-hero has-bg" if bg else "page-hero"
    bd = ('<div class="ph-badges">' + "".join(f'<span class="pill">{e(b)}</span>' for b in badges) + "</div>") if badges else ""
    s = f"<p>{sub}</p>" if sub else ""
    text = f'<nav class="crumbs" aria-label="Breadcrumb">{c}</nav><h1>{e(title)}</h1>{s}{bd}'
    if tile:   # the department's picture beside its name, cut into five floating slanted tiles parallel to the gold lines
        tiles = "".join(f'<div class="t"><img src="{e(tile)}" alt="" width="800" height="600" decoding="async"></div>' for _ in range(5))
        return (f'<section class="{hcls}">{bgd}{SLANTS}<div class="wrap ph-split"><div class="ph-text">{text}</div>'
                f'<figure class="ph-tile" aria-hidden="true"><div class="ph-tiles"><span class="sh">{"<i></i>" * 5}</span>{tiles}</div></figure></div>{ridges()}</section>')
    return f'<section class="{hcls}">{bgd}{SLANTS}<div class="wrap">{text}</div>{ridges()}</section>'

def consent_embed(src, title, provider, link, cls="", scrolling=""):
    """External content (Instagram, Google Maps) is shown only after the visitor chooses to load it,
    because those services set cookies and receive the visitor's IP address."""
    sc = f' data-scrolling="{scrolling}"' if scrolling else ""
    return (f'<div class="embed {cls}" data-embed="{e(src)}" data-embed-title="{e(title)}"{sc}>'
            f'<div class="embed-gate"><p class="eg-h">{e(title)}</p>'
            f'<p>This is shown from {provider}. Loading it lets {provider} set cookies and see your internet address. '
            f'<a href="{{R}}privacy.html#external">Privacy policy</a></p>'
            f'<div class="eg-act"><button type="button" class="btn" data-embed-load>Load {provider} content</button>'
            f'<a class="btn ghost" href="{e(link)}" target="_blank" rel="noopener">Open on {provider} <span aria-hidden="true">↗</span></a></div>'
            f'<label class="chk"><input type="checkbox" data-embed-remember> Always load content from other websites on this site</label></div></div>')


def todo(what):
    # Content gaps are shown only in staging builds (./build.sh staging), which also refresh CONTENT-TODO.md.
    return f'<div class="todo"><b>To be added.</b> {what}</div>' if os.environ.get("NEWMAN_STAGING") else ""

def patents_html(dept=None, h="h3"):
    """Patents granted, then patents published (data_pages.PATENTS); one department's, or all with the department named."""
    out = ""
    for status, title in (("granted", "Patents granted"), ("published", "Patents published")):
        rows = [p for p in PATENTS if p[0] == status and (dept is None or p[2] == dept)]
        if not rows:
            continue
        lis = []
        for _st, who, d, t, no, when in rows:
            sl = SLUG_BY_NAME.get(who, "")
            name = f'<a href="{{R}}faculty/{sl}.html">{e(who)}</a>' if sl else e(who)
            if dept is None: name += f' ({e(DEPARTMENTS[d]["name"])})'
            lis.append(f"<li>{name}: “{e(t)}”" + (f", {e(no)}" if no else "") + (f", {e(when)}" if when else "") + ".</li>")
        out += f'<{h} class="pat-head">{title}</{h}><ul class="ticks">{"".join(lis)}</ul>'
    return out

def policy_url(page):
    """The college's policies PDF, opened at a page of the document (its own page number, not the PDF's)."""
    from data_pages import POLICIES_PDF, POLICIES_FRONT_PAGES
    return f"{{R}}{POLICIES_PDF}#page={page + POLICIES_FRONT_PAGES}"

def policy_ref(*titles):
    """A line pointing to one or more of the college's policies: name, document page, and the PDF opened there."""
    from data_pages import POLICIES
    pages = dict(POLICIES)
    links = [f'<a href="{policy_url(pages[t])}" target="_blank" rel="noopener">{e(t)}</a> (page {pages[t]})' for t in titles]
    return (f'<p class="policy-ref meta" style="margin-top:14px">See the college\'s ' + " and ".join(links)
            + ' in <a href="{R}iqac.html#policies">Newman College Policies</a>.</p>')

def full_photo(url):
    """WordPress/ACF thumbnails are 150 px crops; the original is the same name without the crop suffix."""
    if re.search(r"assets/photos/(faculty|retired)/", url or ""):
        return re.sub(r"(?<!-full)\.jpg$", "-full.jpg", url)
    u = re.sub(r"_\d+x\d+_acf_cropped(-\d+)?(\.\w+)$", r"\2", url or "")
    u = re.sub(r"(\.(?:jpe?g|png))\.(?:jpe?g|png)$", r"\1", u, flags=re.I)
    return u

def avatar(name, photo, cls="avatar", big=False, href=""):
    if photo:
        src = full_photo(photo) if big and "assets/photos/faculty/" not in photo else photo   # faculty portraits: the crop is already large
        img = f'<img src="{e(src)}" alt=""{"" if big else ' loading="lazy"'} data-fb data-small="{e(photo)}">'
        z = f' data-zoom="{e(name)}" data-full="{e(full_photo(photo))}" data-small="{e(photo)}"' + (f' data-href="{href}"' if href else "") + ' role="button" tabindex="0" aria-label="View full photograph of ' + e(name) + '"'
        return f'<div class="{cls}"{z}><div class="ph"><span class="ini" data-ini="{initials(name)}"></span>{img}</div><span class="zoom" aria-hidden="true">⤢</span></div>'
    return f'<div class="{cls}"><div class="ph"><span class="ini">{initials(name)}</span></div></div>'

def fac_slug(name):
    return SLUG_BY_NAME.get(name, "")

_PG = re.compile(r"^(M(?!Phil)[A-Z][A-Za-z]*|MA|LLM|BS-?MS)\b")   # BS-MS: the five-year integrated master's degree (IISER)
_PHD = re.compile(r"^Ph\.?\s?D", re.I)
_NET = re.compile(r"\bNET\b")
_PDF = re.compile(r"^(PDF|Post-?doc)", re.I)


# Teachers whose directory card shows only a short line, while the profile lists everything
DIRECTORY_QUAL = {"Capt. Prageesh C. Mathew": "MCom, NET"}
def full_qual(f):
    if f["name"] in DIRECTORY_QUAL:
        q = [t.strip() for t in (f.get("qual") or "").split(",") if t.strip()]
        return ", ".join(q + [t for t in DIRECTORY_QUAL[f["name"]].split(", ") if t not in q])
    return short_qual(f)

def short_qual(f):
    """The qualifications shown under a teacher's name (directory, department cards, profile header):
    a doctorate holder: the postgraduate degrees and PhD (no NET, MPhil, BEd and the like);
    others with NET: the postgraduate degrees and NET;
    other permanent teachers: the postgraduate degrees; other teachers on contract: as given.
    A postdoctoral fellowship is experience, never a qualification."""
    toks = [t.strip() for t in re.split(r"[,;]", f.get("qual") or "") if t.strip()]
    toks = [t for t in toks if not _PDF.match(t)]
    pgs = [t for t in toks if _PG.match(t)]
    if any(_PHD.match(t) for t in toks):
        out = pgs + ["PhD"]
    elif any(_NET.search(t) or re.search(r"\bSET\b", t) for t in toks):
        out = pgs + [x for x in ("NET", "SET") if any(re.search(r"\b" + x + r"\b", t) for t in toks)]
    elif re.search(r"on Contract|Guest", f.get("desig") or ""):
        out = toks
    else:
        out = pgs
    out = list(dict.fromkeys(out)) or toks
    return ", ".join(out)


def person(f, dept=None, show_dept=False, link=True):
    head = '<span class="pill gold hd">Head</span>' if f.get("head") else ""
    dl = f'<div class="dep">{e(f.get("dlabel") or DEPARTMENTS[dept]["name"])}</div>' if (show_dept and dept) else ""
    dd = (f' data-dept="{dept}" data-dname="{e(DEPARTMENTS[dept]["name"])}"' if dept else "") + f' data-rank="{fac_rank(f, False)}" data-key="{e(name_sort_key(f["name"]))}" data-head="{1 if f.get("head") else 0}"'
    if "page_pos" in f: dd += f' data-dorder="{f["page_pos"]}"'
    slug = fac_slug(f["name"])
    desig = f["desig"]
    if show_dept: desig = re.sub(r",\s*(Statistics|Botany|Biotechnology)\b", "", desig)   # the department is shown on its own line
    role = f.get("role")
    if show_dept and not role and re.search(r"Vice-Principal", desig):   # Vice-Principal first, on its own line
        role = "Vice-Principal"
        desig = re.sub(r"^\s*Vice-Principal\s*,?\s*", "", re.sub(r"\s*·\s*Vice-Principal\b", "", desig)).strip(" ,·")
    dtxt = (f'<span class="role">{e(role)}</span><br>' if role else "") + e(desig)
    ncls = ' class="nm1"' if 23 <= len(f["name"]) <= 26 else ""
    inner = f'''{head}{avatar(f["name"], f["photo"], href=("{R}faculty/" + slug + ".html") if slug else "")}<h3{ncls}>{e(f["name"])}</h3><div class="d">{dtxt}</div><div class="q">{e(DIRECTORY_QUAL.get(f["name"]) if show_dept and f["name"] in DIRECTORY_QUAL else short_qual(f))}</div>{dl}'''
    cls = ("person" + (" head" if f.get("head") else "") + (" principal" if fac_rank(f) == 0 else ""))   # the Principal's card has its own colour
    if link and slug:
        return f'<a class="{cls}" href="{{R}}faculty/{slug}.html"{dd}>{inner}<span class="view">View profile</span></a>'
    return f'<article class="{cls}"{dd}>{inner}</article>'

def table(headers, rows, num_cols=()):
    th = "".join(f"<th{' class=\"num\"' if i in num_cols else ''}>{h}</th>" for i, h in enumerate(headers))
    trs = ""
    for row in rows:
        trs += "<tr>" + "".join(f"<td{' class=\"num\"' if i in num_cols else ''}>{c}</td>" for i, c in enumerate(row)) + "</tr>"
    return f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def school_of(slug):
    for i, (n, short, slugs) in enumerate(SCHOOLS):
        if slug in slugs: return i, n, slugs
    return None, "", []

# ------------------------------------------------------------------ pages --
def recruiter_tile(name):
    """Shows the company's logo if a file assets/recruiters/<name>.(svg|png|webp|jpg) exists, otherwise its name."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "recruiters")
    for ext in ("svg", "png", "webp", "jpg"):
        if os.path.isfile(os.path.join(base, f"{slug}.{ext}")):
            try:   # every logo gets about the same area, so square and wide logos look equally large
                from PIL import Image as _Im
                w0, h0 = _Im.open(os.path.join(base, f"{slug}.{ext}")).size; r = w0 / h0
                h = max(26, min(54, (3600 / r) ** 0.5)); w = min(132, r * h); h = w / r
                sz = f' style="width:{w:.0f}px;height:{h:.0f}px"'
            except Exception:
                sz = ""
            return f'<span class="rec logo"><img src="{{R}}assets/recruiters/{slug}.{ext}" alt="{e(name)}" loading="lazy"{sz}></span>'
    return f'<span class="rec">{e(name)}</span>'


NOTICE_FILES = {}    # the files behind those pictures (db_content.notice_files)
NOTICE_THUMBS = {}   # slug: pictures of the notice's poster or PDF, filled by pages_v4.main (notice_thumbs.py)


def event_badge(start, end):
    """"Ongoing" or "Upcoming" beside an event; worked out again on the visitor's own date (main.js), and nothing once it is over."""
    day = _DB.today_ist().isoformat()
    word = "" if not start or end < day else "Ongoing" if start <= day else "Upcoming"
    return f'<span class="ev-st{" on" if word == "Ongoing" else ""}" data-evst data-start="{start}" data-end="{end}">{word}</span>' if word else ""


def badge_for(href):
    d = EVENT_PAGES.get(href)
    return event_badge(*d) if d else ""


def events_band(evs, heading="Events", more=True):
    """Upcoming events from the admin, with a countdown and "Add to calendar" (main.js); nothing when there are none."""
    if not evs:
        return ""
    def tile(x):
        a, b = datetime.date.fromisoformat(x["start"]), datetime.date.fromisoformat(x["end"])
        if a == b:
            return f'<b>{a.day}</b><span>{a.strftime("%b")}</span><small>{a.year}</small>'
        if (a.month, a.year) == (b.month, b.year):
            return f'<b class="two">{a.day}–{b.day}</b><span>{a.strftime("%b")}</span><small>{a.year}</small>'
        return f'<b>{a.day} {a.strftime("%b")}</b><span>to {b.day} {b.strftime("%b")}</span><small>{b.year}</small>'
    def when(x):
        a, b = datetime.date.fromisoformat(x["start"]), datetime.date.fromisoformat(x["end"])
        d = f'{a.strftime("%A")}, {a.day} {a.strftime("%B %Y")}' if a == b else f'{a.day} {a.strftime("%B")} to {b.day} {b.strftime("%B %Y")}'
        return " · ".join(v for v in (d, e(x["time"]), e(x["venue"])) if v)
    card = lambda x: (
        f'<article class="ev" data-ev data-start="{x["start"]}" data-end="{x["end"]}" data-title="{e(x["title"])}" data-time="{e(x["time"])}" '
        f'data-venue="{e(x["venue"])}" data-uid="{e(x["slug"])}"><div class="ev-date">{tile(x)}</div>'
        f'<div class="ev-body"><h3><a href="{{R}}{x["href"]}">{e(x["title"])}</a></h3><p class="ev-meta">{when(x)}</p>'
        f'<div class="ev-foot"><span class="ev-cd" data-cd>{e(long_date(x["start"]))}</span>'
        f'<details class="ev-cal"><summary>Add to calendar</summary><div class="ev-menu"><a data-gcal href="https://calendar.google.com/" target="_blank" rel="noopener">Google Calendar</a>'
        f'<a data-ics href="#" role="button">Other calendar apps</a></div></details></div></div></article>')
    day = _DB.today_ist().isoformat()
    now, later = [x for x in evs if x["start"] <= day], [x for x in evs if x["start"] > day]
    group = lambda key, name, xs: (f'<div class="ev-group" data-evgroup="{key}"{"" if xs else " hidden"}><h3 class="ev-gh"><span class="ev-st{" on" if key == "on" else ""}">{name}</span>'
                                   f'<span class="ev-ctl" hidden><button type="button" data-evgo="-1" aria-label="Previous event">‹</button>'
                                   f'<button type="button" data-evpause aria-pressed="false" aria-label="Pause the moving events">❚❚</button>'
                                   f'<button type="button" data-evgo="1" aria-label="Next event">›</button></span></h3>'
                                   f'<div class="ev-row">{"".join(card(x) for x in xs)}</div></div>')
    link = '<a href="{R}notices.html#events">All events</a>' if more else ""
    return (f'<section class="section upcoming" data-evband aria-labelledby="up-h"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">What is on</div>'
            f'<h2 id="up-h">{e(heading)}</h2></div>{link}</div><div class="ev-groups{"" if now and later else " one"}">{group("on", "Ongoing", now)}{group("up", "Upcoming", later)}</div></div></section>')


def build_home():
    def nli(d, t, href, sample=False):
        m = re.match(r"(?:news|pages)/([^/]+)\.html$", href)
        th = NOTICE_THUMBS.get(m.group(1)) if m else None
        pic = ""
        if th:   # a small picture of the poster or PDF (notice_thumbs.py); shown at half its size for sharp screens
            src, w, h = th["s"]
            pic = (f'<a class="nthumb" href="{{R}}{href}" tabindex="-1" aria-hidden="true"><img src="{{R}}{src}" width="{w // 2}" height="{h // 2}" '
                   f'alt="" loading="lazy" decoding="async"></a>')
        return (f'<li{" class=has-thumb" if pic else ""}><time datetime="{d}">{fmt_date(d)[0]} {fmt_date(d)[1]}</time><a href="{{R}}{href}">{e(t)}{badge_for(href)}</a>'
                f'{"<span class=s>Sample</span>" if sample else ""}{pic}</li>')
    nslug = lambda u: re.sub(r"^/news-events/([^/]+)/?$", r"\1", u)
    import content_notices
    _csv = content_notices.load(set(ORDER))
    _all = sorted([(d, t, f"news/{nslug(u)}.html") for d, t, u in ANNOUNCEMENTS] + [(d, t, f"news/{sl}.html") for d, sl, t, txt, cat, code, s in INSTA_MORE if sl not in NOT_NOTICES and cat != "research"]
                  + [(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv], reverse=True)
    latest = "".join(nli(d, t, h) for d, t, h in _all[:12])      # the board moves through them (main.js: notice ticker)
    ASK_NOTICES["latest"] = [(d, t, h) for d, t, h in _all[:8]]
    admn = "".join(nli(d, t, h) for d, t, h in ([(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv if n["category"] == "admissions"]
                                                 + [(d, t, f"news/{nslug(u)}.html") for d, t, u in ANNOUNCEMENTS if "admission" in t.lower()])[:8])
    _cx = "".join(nli(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in [n for n in _csv if n["category"] in ("exams", "timetables")][:10])
    ASK_NOTICES["exams"] = [(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv if n["category"] in ("exams", "timetables")][:6]
    ASK_NOTICES["results"] = [(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv if n["category"] == "results"][:6]
    ASK_NOTICES["upcoming"] = [(x["start"], x["title"], x["href"]) for x in _DB.upcoming_events()]
    ASK_NOTICES["admissions"] = [(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv if n["category"] == "admissions"][:6]
    _cr = "".join(nli(n["date"], n["title"], n.get("href") or f"news/{n['slug']}.html") for n in _csv if n["category"] == "results")
    if PRODUCTION:
        exams = _cx or '<li class="empty">No examination notices at the moment. <a href="{R}examinations.html">Examinations</a></li>'
        resl = _cr + "".join(nli(d, t, f"news/{nslug(u)}.html") for d, t, u in ANNOUNCEMENTS if "rank holder" in t.lower()) or '<li class="empty">No result notices at the moment.</li>'
    else:
        exams = nli("2027-10-04", "Exam notification: Semester I MGU-UGP (Honours), November 2027", "exam-notifications.html", True) + nli("2027-10-28", "Time table: Semester I MGU-UGP (Honours), November 2027", "timetables.html", True)
        resl = "".join(nli(d, t, f"news/{nslug(u)}.html") for d, t, u in ANNOUNCEMENTS if "rank holder" in t.lower()) + nli("2027-07-15", "Result notification: Semester II MGU-UGP (Honours), April 2027", "examinations.html#results", True)
    ann = (f'<div class="ntabs" data-subtabs><button type="button">Latest</button><button type="button">Admissions</button><button type="button">Exams</button><button type="button">Results</button></div>'
           f'<div><div class="sub"><ul>{latest}</ul></div><div class="sub"><ul>{admn}</ul></div><div class="sub"><ul>{exams}</ul></div><div class="sub"><ul>{resl}</ul></div></div>')
    hero = f'''<section class="hero has-photo">{SLANTS}<div class="wrap">
  <div>
    <h1 class="hero-title">Newman College Thodupuzha</h1>
    <p class="hero-motto"><i aria-hidden="true"></i><span>Lead, Kindly Light</span><i aria-hidden="true"></i></p>
    <div class="honours">
      <a class="honour naac" href="{{R}}iqac.html#naac"><span class="h-label">NAAC 2024</span><b>A++</b><span class="h-sub long">CGPA <strong>3.71</strong> in the fourth cycle</span><span class="h-sub short">CGPA <strong>3.71</strong></span></a>
      <a class="honour kirf" href="{{R}}news/newman-college-excels-in-kirf-ranking.html"><span class="h-label">KIRF 2025</span><b>Rank 21</b><span class="h-sub long">Kerala Institutional Ranking Framework</span><span class="h-sub short">in Kerala</span></a>
      <a class="honour est" href="{{R}}about.html"><span class="h-label">Since</span><b>1964</b><span class="h-sub long">The first college of Idukki district</span><span class="h-sub short">First in Idukki</span></a>
    </div>
  </div>
  <aside class="notice" aria-label="Notice board" data-ticker><div class="nhead"><h2>Notice board</h2><button class="tick-pause" type="button" aria-pressed="false" aria-label="Pause the moving notices" title="Pause"><span aria-hidden="true">❚❚</span></button></div>{ann}<a class="all" href="{{R}}notices.html">All notices</a></aside>
</div>{ridges()}</section>
<section class="qa-strip"><div class="wrap"><nav class="grid qa-grid" aria-label="Main sections">{"".join(f'<a class="qa" href="{{R}}{u}"><b>{t}</b><span>{x}</span></a>' for t, x, u in HOME_BUTTONS)}</nav></div></section>'''
    tile = lambda v, k: f"<div class='stat'><b>{e(v)}</b><span>{e(k)}</span></div>"
    stats = "".join(tile(v, k) for v, k in STATS[:4])
    stats2 = "".join(tile(v, k) for v, k in STATS[4:])
    quick = [
        ("✎", "Admissions 2027–28", "{R}admissions.html"), ("▤", "Examinations", "{R}examinations.html"),
        ("₹", "Fee payment", COLLEGE["fee_portal"]), ("⌂", "Student portals", "{R}portals.html"),
        ("◷", "Academic calendar", "{R}academics.html#calendar"), ("⚑", "Grievance redressal", "{R}cells.html#grievance"),
    ]
    qhtml = "".join(f'<a href="{e(u) if u.startswith("http") else u}"{" target=_blank rel=noopener" if u.startswith("http") else ""}><i>{ic}</i>{e(t)}</a>' for ic, t, u in quick)
    schools = ""
    for i, (sl, name, short, slugs, intro) in enumerate(SCHOOLS_FULL):
        lis = "".join(f'<li><a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a></li>' for s in slugs)
        schools += (f'<details class="school"><summary class="top"><h3>{e(name)}</h3><span class="sx" aria-hidden="true"></span></summary>'
                    f'<ul>{lis}</ul><a class="sfoot" href="{{R}}schools/{sl}.html">About the school</a></details>')
    centres = "".join(f'<a href="{{R}}departments/{s}.html#research">{e(n)}</a>' for n, s, y in PHD)
    pm = PRINCIPAL
    highlights = [
        ("November 2026", "MG University weightlifting champions", "The men's team won the inter-collegiate title, with six gold medals.", "news:mgu-weightlifting-men-champions"),
        ("November 2026", "₹2 lakh for a big idea", "Dr. Jaiby Cyriac's team won in the RUSA Big Idea Competition of the MGU Innovation Foundation.", "news:rusa-big-idea-award"),
        ("March 2026", "21st rank in KIRF 2025", "Newman College secured the 21st rank in the Kerala Institutional Ranking Framework.", "/news-events/newman-college-excels-in-kirf-ranking/"),
        ("March 2026", "Innovation leadership award", "BIIC Institutional Innovation Leadership Award 2026 from Mahatma Gandhi University.", "news:biic-innovation-leadership-award-2026"),
    ]
    hl = "".join(f'<a class="card link" href="{{R}}news/{u[5:] if u.startswith("news:") else re.sub(r"^/news-events/([^/]+)/?$", r"\1", u)}.html"><span class="pill">{d}</span><h3 style="margin-top:12px">{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p></a>' for d, t, x, u in highlights)
    v0 = ALUMNI_VOICES[0]
    more_voices = "".join(f'<figure class="card avoice"><blockquote>“{e(v["quote"])}”</blockquote><figcaption><b>{e(v["name"])}</b><span>{e(v["role"])}</span>'
                          + (f' <a href="{e(v["link"])}" target="_blank" rel="noopener">Watch ↗</a>' if v.get("link") else "") + '</figcaption></figure>' for v in ALUMNI_VOICES[1:])
    _vid = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "video", "alumni-voice.mp4")
    if os.path.isfile(_vid):
        reel = f'<video class="reel-video" controls playsinline preload="none" data-poster="{{R}}assets/video/alumni-voice.jpg" title="{e(v0["name"])} speaking at Newman College"><source src="{{R}}assets/video/alumni-voice.mp4" type="video/mp4"></video>'
    elif v0.get("video"):
        reel = f'<iframe class="reel-frame" src="{e(v0["video"])}" title="{e(v0["name"])} speaking at Newman College" loading="lazy" scrolling="no" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>'
    else:
        reel = ""
    def _alum(x):
        n, r = x[0], x[1]
        ph = x[2] if len(x) > 2 else ""
        pic = (f'<span class="alum-ph"><img src="{{R}}assets/photos/alumni/{ph}.jpg" alt="" width="300" height="300" loading="lazy" decoding="async"></span>' if ph
               else '<span class="alum-ph none" aria-hidden="true"></span>')
        return f'<li>{pic}<span class="alum-tx"><b>{e(n)}</b><span>{e(r)}</span></span></li>'
    grid = "".join(_alum(x) for x in ALUMNI_NAMES)
    _dur = max(24, 4 * len(ALUMNI_NAMES))   # seconds for one pass; more names, slower pass, same speed
    # The words, then (on phones) the video, then the notable alumni; on wide screens the video sits beside both
    alumni_block = f'''<section class="section alum-band" id="alumnus-voice"><div class="wrap alum-layout">
  <div class="alum-text"><div class="eyebrow">Proud voices, inspiring journeys</div><h2>Hear it from our alumni</h2>
  <p class="lead">{e(v0["intro"])}</p>
  <blockquote class="hodmsg">“{e(v0["quote"])}”</blockquote></div>
  <div class="reel">{reel}</div>
  <div class="alum-names"><h3 class="alum-h">Notable alumni</h3>
  <div class="alum-scroll" data-vmarquee><div class="alum-vtrack" style="--dur:{_dur}s"><ul class="alum-grid">{grid}</ul><ul class="alum-grid" aria-hidden="true">{grid}</ul></div></div>
  <p class="alum-ctl"><button type="button" class="linkish dark" data-vmarquee-toggle aria-pressed="false">Pause</button><a class="btn ghost" href="{{R}}alumni.html">Our alumni</a></p></div>
</div>{f'<div class="wrap grid g3" style="margin-top:28px">{more_voices}</div>' if more_voices else ""}</section>'''
    # Recruiters: two rows of logos moving slowly in opposite directions (pause on hover, focus or the button)
    _tiles = [recruiter_tile(x) for x in RECRUITERS]
    _half = (len(_tiles) + 1) // 2
    def _row(ts, rev, dur):
        t = "".join(ts)
        return (f'<div class="rec-row{" rev" if rev else ""}"><div class="rec-track" style="--dur:{dur}s">'
                f'<div class="rec-set">{t}</div><div class="rec-set" aria-hidden="true">{t}</div></div></div>')
    rec = ('<div class="rec-rows" data-recmarquee>' + _row(_tiles[:_half], False, max(28, 4 * _half))
           + _row(_tiles[_half:], True, max(28, 4 * (len(_tiles) - _half))) + '</div>'
           + '<p class="rec-ctl"><button type="button" class="linkish dark" data-recmarquee-toggle aria-pressed="false">Pause</button></p>')
    jr = "".join(f'<a class="card link" href="{e(u)}" target="_blank" rel="noopener"><span class="pill gold">{e(m)}</span><h3 style="margin-top:10px">{e(t)}</h3><p class="meta" style="margin:0">{e(d)}</p></a>' for t, m, d, u in JOURNALS)
    life = [
        ("NCC", "Three-time Best Institution in Kerala & Lakshadweep; the band played at the Republic Day celebrations in Delhi in 2025 and 2026.", "clubs/ncc.html", "{R}assets/photos/clubs/ncc-band-officers-card.jpg"),
        ("NSS", "Units 29 A and B: camps, the Honesty Shop, Vayovandanam and the Snehaveedu housing initiative.", "clubs/nss.html", "{R}assets/photos/clubs/nss-camp-2025-group-card.jpg"),
        ("Sports", "A 4-acre ground, an indoor stadium and national-level medals in 2023–24.", "departments/physical-education.html", "{R}assets/photos/site/tug-of-war.jpg"),
        ("Clubs and study centres", "Quiz, music, dance, debate, science, Gandhian studies, yoga and more.", "campus-life.html#clubs", U + "2023/11/DSC04296-2-1-1024x683.jpg"),
    ]
    lf = "".join(f'<a class="card link" href="{{R}}{h}" style="padding:0;overflow:hidden"><div class="feature-img" data-bg="{e(img)}" style="min-height:160px;border-radius:0;box-shadow:none;background-image:var(--dawn)"></div><div style="padding:18px 20px"><h3>{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p></div></a>' for t, x, h, img in life)
    body = hero + events_band(_DB.upcoming_events(limit=12)) + f'''
<section class="section welcome"><div class="wrap split">
  <div>
    <div class="eyebrow">Welcome to Newman</div>
    <h2>Six decades of learning</h2>
    <p class="lead">{e(ABOUT_PARAS[0])}</p>
    <p>{e(ABOUT_PARAS[1])}</p>
    <p class="support">{e(SUPPORT_PARA)}</p>
    <div class="btn-row"><a class="btn" href="{{R}}about.html">Read our story</a><a class="btn ghost" href="#alumnus-voice">Hear from our alumnus</a></div>
  </div>
  <div class="welcome-side">
  <div class="feature-img" data-bg="{{R}}assets/photos/front-gate-900.webp" style="background-image:var(--dawn);background-position:center 60%"><div class="over"><b>A++</b><div><strong>NAAC fourth cycle, CGPA 3.71</strong><br><span class="meta">The highest grade in Idukki district</span></div></div></div>
  <figure class="gate-fig idukki-fig welcome-fig"><picture><source type="image/webp" srcset="{{R}}assets/photos/idukki/tea-lake-hills-1000.webp 1000w, {{R}}assets/photos/idukki/tea-lake-hills.webp 1920w" sizes="(max-width:900px) 100vw, 600px"><img src="{{R}}assets/photos/idukki/tea-lake-hills.jpg" srcset="{{R}}assets/photos/idukki/tea-lake-hills-1000.jpg 1000w, {{R}}assets/photos/idukki/tea-lake-hills.jpg 1920w" sizes="(max-width:900px) 100vw, 600px" alt="Tea gardens sloping down to a reservoir, with forested hills and mountains of Idukki behind" loading="lazy"></picture><figcaption>The Western Ghats of Idukki, the focus of the college’s STRIDE research on sustainable development <span class="credit">Photo: stillzonwheelz, Pexels</span></figcaption></figure>
  </div>
</div>
<div class="wrap" style="margin-top:44px"><div class="stats tiles">{stats}</div><div class="stats tiles" style="margin-top:14px">{stats2}</div></div></section>

<section class="section h-principal"><div class="wrap msg">
  <div class="portrait principal-photo"><span class="ini">{initials(pm["name"])}</span><img src="{e(pm["photo"])}" alt="{e(pm["name"])}" data-fb></div>
  <div><div class="eyebrow">From the Principal</div><h2>Holistic, professional and socially relevant</h2><blockquote>{e(pm["message"][0])}</blockquote><p style="margin-top:18px"><strong>{e(pm["name"])}</strong><br><span class="meta">{e(pm["role"])}</span></p><a class="btn ghost" href="{{R}}administration.html#principal">Read the full message</a></div>
</div></section>

{alumni_block}
<section class="section follow-band" id="follow"><div class="wrap follow-in">
  <div><div class="eyebrow">Stay connected</div><h2>Follow Newman College</h2><p class="lead">News, events and achievements from the campus, as they happen.</p></div>
  <div><div class="follow-links">
    <a class="fl fb" href="{COLLEGE["facebook"]}" target="_blank" rel="noopener"><i class="ic">{ICON["fb"]}</i><span><b>Facebook</b>Newman College Thodupuzha</span></a>
    <a class="fl ig" href="{COLLEGE["instagram"]}" target="_blank" rel="noopener"><i class="ic">{ICON["ig"]}</i><span><b>Instagram</b>@newmancollegeofficial</span></a>
    <a class="fl yt" href="{COLLEGE["youtube"]}" target="_blank" rel="noopener"><i class="ic">{ICON["yt"]}</i><span><b>YouTube</b>@NewmanCollegeThodupuzha</span></a>
  </div>
  <p class="follow-more">Also on Instagram: <a href="https://www.instagram.com/newman_ncc/" target="_blank" rel="noopener">NCC</a> · <a href="https://www.instagram.com/newman_nss/" target="_blank" rel="noopener">NSS</a>. Scholarship updates: <a href="https://whatsapp.com/channel/0029VbAaGu40QeahWrfSLF3M" target="_blank" rel="noopener">Scholarships Cell on WhatsApp</a>.</p></div>
</div></section>

<section class="section soft h-schools"><div class="wrap">
  <div class="sec-head"><div><div class="eyebrow">Academics</div><h2>Schools and departments</h2></div><p>Departments grouped into schools, the structure an autonomous college needs for its Boards of Studies. Choose a school to see its departments. <span class="tag-p gold">Proposed grouping</span></p></div>
  <div class="grid g3">{schools}</div>
</div></section>

<section class="section blue h-research"><div class="wrap">
  <div class="sec-head"><div><div class="eyebrow">Research</div><h2>Six research centres of Mahatma Gandhi University</h2></div><a class="btn gold" href="{{R}}research.html">Explore research</a></div>
  <div class="rnum"><div><b>6</b>Research centres</div><div><b>25</b>Research guides named across the centres</div><div><b>{len(PROJECTS_ALL)}</b>Funded projects in the last 10 years</div></div>
  <div class="centres">{centres}</div>
  <p class="h-cta"><a href="{{R}}publications.html">Explore {sum(len(DEPARTMENTS[s].get("publications") or []) for s in ORDER)} publications by year and topic</a></p>
</div></section>


<section class="section soft h-study"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Programmes</div><h2>Study at Newman</h2></div><a href="{{R}}academics.html">All programmes</a></div>
<div class="grid g4">
  <a class="card link" href="{{R}}academics.html#ug"><span class="pill">UG</span><h3 style="margin-top:12px">14 Honours programmes</h3><p class="meta" style="margin:0">BA, BSc and BCom (Honours), 3–4 years, under MGU-UGP, including three self-financing BCom programmes.</p></a>
  <a class="card link" href="{{R}}academics.html#pg"><span class="pill">PG</span><h3 style="margin-top:12px">6 postgraduate programmes</h3><p class="meta" style="margin:0">MSc in Mathematics, Physics and Chemistry; MA in English and Economics; MCom in Finance and Taxation.</p></a>
  <a class="card link" href="{{R}}academics.html#phd"><span class="pill gold">PhD</span><h3 style="margin-top:12px">6 research centres</h3><p class="meta" style="margin:0">Doctoral research in Physics, English, Chemistry, Commerce, Mathematics and Economics.</p></a>
  <a class="card link" href="{{R}}academics.html#ignou"><span class="pill grey">Open learning</span><h3 style="margin-top:12px">IGNOU Study Centre</h3><p class="meta" style="margin:0">Indira Gandhi National Open University programmes at UG and PG level, with counselling sessions and examinations on campus.</p></a>
</div>
<a class="finder-cta" href="{{R}}programme-finder.html"><span class="fc-ic" aria-hidden="true">?</span><span><b>Not sure which programme to choose?</b>Answer five quick questions and see which of our undergraduate programmes fit you best.</span><span class="fc-go">Find your programme</span></a>
</div></section>

<section class="section h-achieve"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Highlights</div><h2>Recent achievements</h2></div><a href="{{R}}news.html">News and events</a></div><div class="grid g4">{hl}</div></div></section>

<section class="section soft h-beyond"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Campus life</div><h2>Beyond the classroom</h2></div><span class="sec-links"><a href="{{R}}campus-tour.html">Take the campus tour</a><a href="{{R}}campus-life.html">Campus life</a></span></div><div class="grid g4">{lf}</div></div></section>

<section class="section h-students"><div class="wrap split">
  <div><div class="eyebrow">Quick access</div><h2>For students and parents</h2><div class="quick">{qhtml}</div>
  <h2 style="margin-top:44px">Our recruiters</h2><p class="meta">Campus recruitment, career guidance and training through the Placement Cell.</p>{rec}</div>
  <div><div class="eyebrow">Publications</div><h2>College publications</h2><div class="grid" style="gap:14px"><a class="card link nl-card" href="{e(NEWSLETTER[0][1])}" target="_blank" rel="noopener"><span class="pill">E-newsletter</span><h3 style="margin-top:10px">Newman News</h3><p class="meta" style="margin:0">The college e-newsletter. Latest issue: {e(NEWSLETTER[0][0])}. Opens as a flipbook <span aria-hidden="true">↗</span></p></a>{jr}</div></div>
</div></section>


'''
    layout("index.html", "Home", body, "", desc=DEFAULT_DESCRIPTION, search_text="Newman College Thodupuzha home Lead Kindly Light " + " ".join(ABOUT_PARAS))

# The college prayer, as printed in the Handbook & Calendar 2026–27 (page 20). Lines starting with a space are indented.
COLLEGE_PRAYER = [
    ["Lead, kindly Light, amid th’encircling gloom,", " lead Thou me on!", "The night is dark, and I am far from home;", " lead Thou me on!",
     "Keep Thou my feet; I do not ask to see", "The distant scene; one step enough for me."],
    ["I was not ever thus, nor prayed that Thou", " shouldst lead me on;", "I loved to choose and see my path; but now", " lead Thou me on!",
     "I loved the garish day, and, spite of fears,", "Pride ruled my will. Remember not past years!"],
    ["So long Thy power hath blest me, sure it still", " will lead me on.", "O’er moor and fen, o’er crag and torrent, till", " the night is gone,",
     "And with the morn those angel faces smile, which I", "Have loved long since, and lost awhile!"],
    ["Meantime, along the narrow rugged path,", " Thyself hast trod,", "Lead, Saviour, lead me home in childlike faith,", " home to my God.",
     "To rest forever after earthly strife", "In the calm light of everlasting life."],
]

def prayer_html():
    return "".join('<p class="stanza">' + "".join(f'<span class="l{" in" if l.startswith(" ") else ""}">{e(l.strip())}</span>' for l in st) + "</p>" for st in COLLEGE_PRAYER)


def build_about():
    ms = timeline(MILESTONES)
    NA = '<span title="Not applicable">NA</span>'               # no CGPA in the first two cycles
    naac = table(["Cycle", "Year", "Grade", "CGPA"], [("1st cycle (accreditation)", "2000", "Three Star", NA), ("2nd cycle (re-accreditation)", "2007", "A", NA), ("3rd cycle (re-accreditation)", "2016", "A", "3.32"), ("4th cycle (re-accreditation)", "2024", "<strong>A++</strong>", "<strong>3.71</strong>")])
    fund = "".join(f"<span>{e(x)}</span>" for x in FUNDING)
    from data_pages import VISION, MISSION, CORE_VALUES, VISION_CLOSING
    mission = "".join(f"<li>{e(m)}</li>" for m in MISSION)
    values = "".join(f'<li><span class="tips-l" aria-hidden="true">{e(v[0])}</span><span>{e(v)}</span></li>' for v in CORE_VALUES)
    body = page_hero("About Newman College", ["About"], "First institution of higher education in Idukki district — founded 1964, named after St. John Henry Newman.", "", ["Est. 1964", "NAAC A++", "Affiliated to MG University", "26-acre campus"]) + f'''
<section class="section blue cvm" id="vision"><div class="wrap">
  <div class="eyebrow">Vision of the college</div><p class="vm-vision">{e(VISION)}</p>
  <div class="vm-grid"><div><h2>Mission</h2><ol class="vm-mission">{mission}</ol></div>
  <div><h2>Core values <span class="vm-tips">(TIPS)</span></h2><ul class="tips">{values}</ul></div></div>
  <p class="vm-close">{e(VISION_CLOSING)}</p>
</div></section>
<section class="section"><div class="wrap split">
  <div><div class="eyebrow">Our story</div><h2>Rooted in the high ranges</h2>{"".join(f"<p>{e(p)}</p>" for p in ABOUT_PARAS)}
  <figure class="gate-fig idukki-fig"><picture><source type="image/webp" srcset="{{R}}assets/photos/idukki/high-range-tea-700.webp 700w, {{R}}assets/photos/idukki/high-range-tea.webp 1200w" sizes="(max-width:900px) 100vw, 600px"><img src="{{R}}assets/photos/idukki/high-range-tea.jpg" srcset="{{R}}assets/photos/idukki/high-range-tea-700.jpg 700w, {{R}}assets/photos/idukki/high-range-tea.jpg 1200w" sizes="(max-width:900px) 100vw, 600px" alt="Tea gardens on the slopes of the high ranges of Idukki, with mist in the valley" width="1200" height="800" loading="lazy"></picture><figcaption>The high ranges of Idukki, the land the college was founded to serve <span class="credit">Photo: Nandhukumar, Pexels</span></figcaption></figure></div>
  <div class="grid" style="gap:18px;align-content:start"><figure class="gate-fig"><img src="{{R}}assets/photos/front-gate-900.jpg" alt="The main gate of Newman College, Thodupuzha" loading="lazy"><figcaption>The main gate of Newman College, Thodupuzha</figcaption></figure><div class="card"><h3>At a glance</h3><ul class="facts">
    <li><span>Inaugurated</span><b>7 July 1964</b></li><li><span>Management</span><b>Corporate Educational Agency, Diocese of Kothamangalam</b></li>
    <li><span>Affiliation</span><b>Mahatma Gandhi University, Kottayam</b></li><li><span>Status</span><b>Aided · Minority · UGC 2(f) & 12(B)</b></li>
    <li><span>Accreditation</span><b>NAAC A++ (CGPA 3.71), 2024</b></li><li><span>Programmes</span><b>14 UG · 6 PG · 6 PhD centres</b></li>
    <li><span>Campus</span><b>26 acres, Thodupuzha</b></li><li><span>First Principal</span><b>Rev. Dr. Theobald C.M.I.</b></li></ul></div></div>
</div></section>
<section class="section soft"><div class="wrap"><div class="eyebrow">Our ideals</div><h2>What we stand for</h2><div class="grid g3">
  {"".join(f'<div class="card"><h3>{["Spiritual & moral values","Social responsibility","Ecological awareness"][i]}</h3><p class="meta" style="margin:0">{e(t)}</p></div>' for i, t in enumerate(SOCIAL_IDEALS))}
</div></div></section>
<section class="section" id="newman"><div class="wrap split">
  <div><div class="eyebrow">Heavenly patron</div><h2>St. John Henry Newman (1801–1890)</h2>
  <figure class="patron-fig"><img src="{{R}}assets/photos/st-john-henry-newman.jpg" alt="Portrait of St. John Henry Newman in a cardinal's red robes" width="460" height="460" loading="lazy"><figcaption>St. John Henry Newman</figcaption></figure>
  <p>Born in London on 21 February 1801, John Henry Newman was an Oxford scholar and Anglican priest who became a leading figure of the Oxford Movement. He was received into the Catholic Church in 1845, ordained a priest in 1847 and founded the Birmingham Oratory. His lectures, published as <em>The Idea of a University</em>, remain one of the classic statements on liberal education, and his <em>Apologia Pro Vita Sua</em> is a celebrated spiritual autobiography.</p>
  <p>Pope Leo XIII created him a cardinal in 1879. He died on 11 August 1890, was beatified by Pope Benedict XVI in 2010 and canonised by Pope Francis on 13 October 2019.</p>
  <p>He wrote &ldquo;Lead, Kindly Light&rdquo; in 1833, on a voyage from Sicily to France. It became one of the best-loved hymns in English and was a favourite of Mahatma Gandhi, who sang it at his prayer meetings. It is the college prayer.</p></div>
  <div class="card prayer" id="college-prayer"><div class="eyebrow">College prayer</div><h3>Lead, Kindly Light</h3>{prayer_html()}
  <p class="by">St. John Henry Newman, 1833. The fourth verse was added later by Bishop Edward H. Bickersteth.</p></div>
</div></section>
<section class="section soft" id="history"><div class="wrap"><div class="eyebrow">History</div><h2>Milestones</h2>{ms}</div></section>
<section class="section"><div class="wrap"><div id="accreditation"><div class="eyebrow">Accreditation</div><h2>Accreditation & recognition</h2>{naac}<p class="note" style="margin-top:10px">A++ is the highest grade on NAAC’s scale.</p><h3 style="margin-top:26px">Schemes & support</h3><div class="chips">{fund}</div>
<p style="margin-top:18px">Selected under the DST-FIST programme (₹90 lakh outlay) and the DBT Star College scheme (2021, covering Botany & Biotechnology, Chemistry, Physics and Mathematics). Dr. A.P.J. Abdul Kalam visited the college on 18 December 2005.</p></div></div></section>
'''
    layout("about.html", "About", body, "about")

IQAC_MEMBERS = [   # Handbook & Calendar 2026–27, pp. 14–15
    ("Chairperson", [("Prof. Dr. Jenni K. Alex", "Principal", "Prof. Dr. Jenni K. Alex")]),
    ("Coordinator", [("Dr. Anju T. R.", "Assistant Professor, Biotechnology", "Dr. Anju T. R.")]),
    ("Senior administrative officers", [("Prof. Biju Peter", "Vice-Principal", "Mr. Biju Peter"), ("Sr. Jayamol Thomas", "Junior Superintendent", None)]),
    ("Teachers", [("Dr. Princy Jacob", "English", "Dr. Princy Jacob"), ("Dr. Divya James", "Commerce", "Dr. Divya James"), ("Dr. Cincy George", "Chemistry", "Dr. Cincy George"),
                  ("Dr. Sr. Simi N. J.", "Physics", "Dr. Sr. Simi N. J."), ("Dr. Anu Mary Joseph", "Chemistry", "Dr. Anu Mary Joseph"), ("Mr. Noble C. Kurian", "Physics", "Mr. Noble C. Kurian"),
                  ("Dr. Anju J. B.", "Statistics", "Dr. Anju J. B."), ("Dr. Sona Jose", "Mathematics", "Dr. Sona Jose"), ("Ms. Bindu Joseph", "English", "Ms. Bindu Joseph")]),
    ("Management", [("Rev. Dr. Paul Parathazham", "Secretary, Higher Education, Corporate Educational Agency, Eparchy of Kothamangalam", None)]),
    ("Local society, students and alumni", [("Prof. Jessy Antony", "Local society (Ward Councillor, Thodupuzha)", None), ("Ms. Anna Rose Baby", "Student representative (BSc Botany)", None),
                  ("Dr. M. N. Aji", "Alumni representative (Senior Manager, Process Technology, Germany)", None)]),
    ("Employers and stakeholders", [("Rev. Fr. Jose Moorkattil", "Executive Director, Jeeva Milk Society of High Range Development Centre, Pareekanny", None),
                  ("Mr. Joy Kizhakkel", "PTA representative", None)]),
    ("External member", [("Prof. (Dr.) P. K. Abdul Aziz", "Former Vice-Chancellor, University of Science and Technology Meghalaya, Aligarh Muslim University and Cochin University of Science and Technology", None)]),
]

# Managing Council (the college's governing body), Managing Board of Colleges and College Council: Handbook & Calendar 2026–27, pp. 12–18
MANAGING_COUNCIL = [
    ("Patron and management", [("Mar George Madathikandathil", "Bishop of Kothamangalam and Patron"), ("V. Rev. Msgr. Dr. Pius Malekandathil", "Manager"),
        ("Rev. Dr. Paul Parathazham", "Secretary, Higher Education"), ("Rev. Msgr. Dr. Vincent Nedungatt", "Syncellus"), ("Rev. Fr. Kuriakose Kodakallil", "Vicar General"),
        ("Rev. Fr. Mathew Mundackal", "Secretary, Corporate Educational Agency"), ("Rev. Fr. Jose Kulathoor", "Chancellor, Bishop's House"), ("Rev. Fr. Jose Pulparampil", "Procurator, Bishop's House")]),
    ("University and Government nominees", [("To be added", "Mahatma Gandhi University nominee"), ("Sri. Shibu Thomas", "Additional Law Secretary (Government nominee)")]),
    ("Members", [("Dr. Bijimol Thomas", "Former Principal, Newman College, Thodupuzha"), ("Prof. Dr. K. V. Thomas", "Former Principal, Nirmala College, Muvattupuzha"),
        ("Rev. Dr. George Thanathuparambil", "Member"), ("Rev. Dr. Jestin K. Kuriakose", "Member"), ("Rev. Fr. Benson N. Antony", "Bursar"), ("Rev. Fr. Paul Kalathoor", "Member"),
        ("Prof. Dr. Ajimon George", "Principal, Marian College, Kuttikkanam (management nominee)"), ("Prof. Jose Karikunnel", "Member")]),
    ("Staff representatives", [("Prof. Dr. Jenni K. Alex", "Principal; teachers' representative"), ("Dr. Radhu S.", "Teachers' representative"),
        ("Sri. Reji S. Xavier", "Office Superintendent; non-teaching staff representative")]),
]
MANAGING_BOARD = ["Mar George Madathikandathil (Patron)", "Rev. Msgr. Dr. Pius Malekandathil (Manager)", "Rev. Msgr. Dr. Vincent Nedungatt (Syncellus)", "Rev. Fr. Kuriakose Kodakallil (Vicar General)",
    "Rev. Msgr. Dr. Cherian Kanjirakompil", "Rev. Dr. Paul Parathazham (Secretary, Higher Education)", "Rev. Fr. Mathew Mundackal (Secretary, Corporate Education)", "Rev. Fr. Jose Kulathoor (Chancellor)",
    "Rev. Jose Pulparampil (Procurator)", "Rev. Fr. Joseph Kallarackal (Director, Vijnanabhavan)", "Rev. Dr. George Thanathuparambil", "Rev. Fr. Paul Nedumpurath", "Rev. Dr. Thomas Pothanamuzhi",
    "Rev. Dr. Manuel Pichalakatt", "Rev. Fr. George Vadakkel", "Rev. Fr. Alen Alex Vellamkunnel", "Rev. Dr. Jestin K. Kuriakose", "Rev. Fr. Abraham Niravathinal", "Rev. Fr. Jose Pothoor",
    "Rev. Fr. George Vallomkunnel", "Rev. Fr. George Pottackal", "Rev. Fr. Jose Pulloppillil", "Rev. Fr. Kuriakose Kannampalliyil", "Rev. Fr. Johnson Oroplackal", "Rev. Fr. Paul Kalathoor",
    "Rev. Fr. Jestin Chettoor", "Rev. Sr. Christie S.H.", "Prof. (Dr.) Jenni K. Alex", "Dr. Sony Kuriakose", "Prof. Biju Peter", "Dr. Anu Jossy Joy", "Mr. Shaimon Joseph", "Capt. Prageesh C. Mathew",
    "Dr. Badmanaban R.", "Sr. Jayamol Thomas", "Mr. Reji S. Xavier", "Ms. Sherry O. Panicker", "Adv. Francis George (MP)", "Adv. Dean Kuriakose (MP)", "Dr. Mathew Kuzhalnadan (MLA)",
    "Sri. Apu John Joseph (MLA)", "Sri. P. J. Joseph (former MLA)", "Prof. Majo V. Kuriakose", "Dr. Naveen Jacob", "Dr. Thomas K. V.", "Dr. Bijimol Thomas", "Sri. George Kelakom",
    "Prof. Saji Joseph", "Prof. Emmanuel A. J.", "Prof. Jose Karikunnel"]
COLLEGE_COUNCIL = [("Prof. Dr. Jenni K. Alex", "Principal"), ("Mr. Biju Peter", "Vice-Principal"), ("Capt. Prageesh C. Mathew", "Vice-Principal"), ("Fr. Benson N. Antony", "Bursar (nominated member)"),
    ("Ms. Liz Jacob", "UGC Librarian (Secretary)"), ("Dr. Xavier Kurian P.", "Head, Economics"), ("Ms. Jisha Jacob", "Head, Zoology"), ("Dr. Krishnakumar M. V.", "Head, History"),
    ("Dr. Princy Jacob", "Head, English"), ("Mr. Noble C. Kurian", "Head, Physics"), ("Mr. Abin Wilson", "Head, Physical Education"), ("Dr. Neerada Maria Kurian", "Head, Hindi"),
    ("Dr. Anju T. R.", "Head, Biotechnology"), ("Dr. Sr. Bincy C. J.", "Head, Malayalam"), ("Dr. Sona Jose", "Head, Mathematics"), ("Mr. Tony George", "Head, Political Science"),
    ("Ms. Sobha Thomas", "Head, Commerce (Self-Financing)"), ("Dr. Fr. Georgekutty Kochuchakkalackal", "Head, Psychology"), ("Dr. Jithin Joy", "Nominated member"),
    ("Dr. Jaiby Cyriac", "Head, Botany"), ("Sr. Jayamol Thomas", "Office Superintendent")]

def research_committee_html():
    """The Director (and any other office) by name, then the members' names in columns: no card for each "Member"."""
    from committees_view import members, canon
    link = lambda shown, slug: f'<a href="{{R}}faculty/{slug}.html">{e(shown)}</a>' if slug else e(shown)
    offices, names = [], []
    for n, r in members("Research Promotion Committee"):
        shown, slug = canon(n); r = {"Members": "Member"}.get(r, r)
        (names if r == "Member" else offices).append((r, link(shown, slug)))
    top = "".join(f'<p class="office"><span>{e(r)}</span> {x}</p>' for r, x in offices)
    return (f'<div class="committee-offices">{top}</div>' if top else "") + \
        f'<h3>Members</h3><ul class="name-cols">{"".join(f"<li>{x}</li>" for r, x in names)}</ul>'



def gov_card(name, role, fac_name=None):
    slug = fac_slug(fac_name) if fac_name else ""
    if slug:
        return f'<a class="g" href="{{R}}faculty/{slug}.html"><b>{e(name)}</b><span>{e(role)}</span></a>'
    return f'<div class="g"><b>{e(name)}</b><span>{e(role)}</span></div>'



from official_phones_2627 import OFFICIAL_PHONES
import scholarships_2627 as SCH

def official_phone(slug):
    """(display text, tel: address) of the official phone of the Principal, Vice-Principals, Bursar, nodal officer
    or a head of department, or None. Marked data-official-phone so the privacy check allows it only there."""
    n = re.sub(r"\D", "", OFFICIAL_PHONES.get(slug, ""))
    if len(n) == 10 and n[0] in "6789":
        return f"+91 {n[:5]} {n[5:]}", f"tel:+91{n}"
    if 10 <= len(n) <= 11 and n.startswith("0"):
        return f"{n[:5]} {n[5:]}", f"tel:+91{n[1:]}"
    return None

# Milestones drawn as a winding road (style.css, "Milestones road"): each year is a stop with a coloured card, an icon and a
# year tag; the road dips between stops and turns at the end of each row. Four stops a row on wide screens, two on
# medium ones, and a straight road down the left on phones. The positions are worked out here and passed as CSS
# custom properties, so the same markup serves all three layouts.
_TL_ICONS = {
    "flag": '<path d="M5 21V4"/><path d="M5 4h12l-2.5 4 2.5 4H5"/>',
    "building": '<path d="M3 21h18"/><path d="M5 21V9l7-5 7 5v12"/><path d="M10 21v-5h4v5"/><path d="M9 11h0M15 11h0"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
    "book": '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5z"/><path d="M5 19.5A1.5 1.5 0 0 0 6.5 21H19"/>',
    "cap": '<path d="M2 9.5 12 5l10 4.5L12 14z"/><path d="M6 11.5V16c3.5 2.4 8.5 2.4 12 0v-4.5"/><path d="M22 9.5V15"/>',
    "people": '<circle cx="9" cy="8" r="3.2"/><circle cx="17" cy="9.5" r="2.5"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><path d="M15.5 14.6c3 .1 5.5 2 5.5 5.4"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "flask": '<path d="M9 3h6"/><path d="M10 3v6l-5.6 9.7A1.5 1.5 0 0 0 5.7 21h12.6a1.5 1.5 0 0 0 1.3-2.3L14 9V3"/><path d="M7.5 15h9"/>',
    "award": '<circle cx="12" cy="9" r="5.5"/><path d="m8.6 13.4-1.6 7.6 5-2.8 5 2.8-1.6-7.6"/>',
}
_TL_RULES = [   # (pattern in the year's text, short title, icon): the first that matches
    (r"\bAlumni\b", "Alumni Association", "people"),
    (r"(?-i:Inaugurated) by", "The college opens", "building"), (r"Application for the college", "The first step", "flag"),
    (r"\blibrary\b", "The library", "book"), (r"First-grade", "First-grade college", "cap"),
    (r"postgraduate department", "Postgraduate department", "cap"), (r"full department|undergraduate courses|degree course", "Degree programmes", "cap"), (r"\blaunched\b|programmes? (begin|start)", "New programme", "cap"),
    (r"\bvisits?\b", "A special visit", "star"),
    (r"\bNAAC\b", "NAAC accreditation", "award"), (r"DBT Star", "DBT Star College", "star"),
    (r"Research Centre", "Research Centre", "flask"), (r"\bPhD\b", "Research", "flask"),
    (r"first Principal", "First Principal", "person"), (r"Jubilee", "Jubilee", "award"),
    (r"\b(rank|medal|award|prize)", "Recognition", "award"),
    (r"\b(established|started|starts|begins|began|introduced|opened|upgraded)\b", "New beginnings", "flag"),
]
_TL_GEO = {"d": 4, "t": 2}      # stops a row: d = wide screens, t = medium screens


def _tl_label(texts):
    """The year's short title and icon, and which of its entries is the main one (shown when the others fold away)."""
    joined = " ".join(texts)
    for pat, title, icon in _TL_RULES:
        if re.search(pat, joined, re.I):
            key = next((j for j, t in enumerate(texts) if re.search(pat, t, re.I)), 0)
            return title, icon, key
    return "Milestone", "flag", 0


def timeline(items):
    years = []
    for y, t in items:
        if years and years[-1][0] == y:
            years[-1][1].append(t)
        else:
            years.append((y, [t]))
    n = len(years)
    if not n:
        return ""
    lis, turns = "", ""
    for i, (y, ts) in enumerate(years):
        props, cls = [], [f"k{i % 5 + 1}"]
        for k, N in _TL_GEO.items():
            r, p = divmod(i, N)
            rtl = r % 2 == 1
            col = (N - p if rtl else p + 1) + 1               # +1: the first grid column is the turn on the left
            props += [f"--{k}c:{col}", f"--{k}a:{3 * r + 1}", f"--{k}r:{3 * r + 2}"]
            cls += [f"{k}-{'hi' if p % 2 == 0 else 'lo'}", f"{k}-{'rtl' if rtl else 'ltr'}"]
            if p == N - 1 or i == n - 1:
                cls.append(f"{k}-end")                          # no bend after the last stop of a row
            if p == N - 1 and i < n - 1:                        # a turn down to the next row
                side = "left" if rtl else "right"
                turns += (f'<li class="tl-turn {k}-only {k}-{side}{" " + k + "-fromhi" if p % 2 == 0 else ""}" aria-hidden="true" '
                          f'style="--{k}c:{1 if rtl else N + 2};--{k}a:{3 * r + 2};--{k}b:{3 * (r + 1) + 3}"></li>')
        if i == 0: cls.append("first")
        if i == n - 1: cls.append("last")
        title, icon, key = _tl_label(ts)
        body = f"<p>{e(ts[key])}</p>"
        if len(ts) > 1:   # a year with several entries keeps the card the size of the others: the main one shows, the rest fold
            rest = "".join(f"<li>{e(t)}</li>" for j, t in enumerate(ts) if j != key)
            body += (f'<details class="tl-more"><summary data-keep-case><span class="m">More details</span><span class="l">Fewer details</span>'
                     f'</summary><ul>{rest}</ul></details>')
        lis += (f'<li class="tl-stop {" ".join(cls)}" style="{";".join(props)}">'
                f'<div class="tl-card"><span class="tl-ic" aria-hidden="true"><svg viewBox="0 0 24 24">{_TL_ICONS[icon]}</svg></span>'
                f'<strong class="tl-ttl"><span class="vh">{e(y)}: </span>{e(title)}</strong>{body}</div>'
                f'<div class="tl-rd" aria-hidden="true"><svg class="tl-bend" viewBox="0 0 44 86" preserveAspectRatio="none">'
                f'<path class="a" d="M0 11H8Q22 11 22 25V61Q22 75 36 75H44"/><path class="b" d="M0 11H8Q22 11 22 25V61Q22 75 36 75H44"/></svg></div>'
                f'<div class="tl-tag" aria-hidden="true"><span>{e(y)}</span></div></li>')
    start = '<li class="tl-start" aria-hidden="true"></li>'
    return f'<div class="tl-wrap"><ol class="tl-road">{start}{lis}{turns}</ol></div>'

def idlinks(L):
    out = []
    if L.get("scholar"):
        v = L["scholar"]; u = v if v.startswith("http") else f"https://scholar.google.com/citations?user={v}"
        out.append(("Google Scholar", u))
    if L.get("orcid"): out.append(("ORCID", f"https://orcid.org/{L['orcid']}"))
    if L.get("scopus") and L["scopus"].isdigit(): out.append(("Scopus", f"https://www.scopus.com/authid/detail.uri?authorId={L['scopus']}"))
    if L.get("vidwan"): out.append(("Vidwan", f"https://vidwan.inflibnet.ac.in/profile/{L['vidwan']}"))
    if L.get("web"): out.append(("Website", L["web"]))
    if L.get("cv"): out.append(("CV", L["cv"]))
    return out

# About paragraphs written for particular teachers (facts from their profiles and the Handbook)
ABOUT_OVERRIDE = {
    "mr-jenni-k-alex": "Prof. Dr. Jenni K. Alex has been the Principal of Newman College, Thodupuzha, since 2024. He is a Professor in the Department of Economics "
                       "and a research guide. An alumnus of the college (BA Economics, 2000), he took the first rank and a gold medal in MA Economics at "
                       "Mahatma Gandhi University (2002), and holds a PhD in Development Studies (Economics) from the same university (2018) and an MA in "
                       "Sociology. His research is on ecotourism and the rural labour market, and since March 2021 he has coordinated the college's UGC "
                       "STRIDE project on sustainable development in the Western Ghats of Idukki district.",
}

_POST = re.compile(r"(Associate Professor|Assistant Professor on Contract|Assistant Professor|Professor)")

# A rank, a medal or a fellowship written with a degree, e.g. "MSc, Chemistry (fourth rank)", is shown under
# Awards and recognition, not in the Education list (the teachers' profile form does the same: profile-form-core.js).
_DISTINCTION = re.compile(r"\b(rank|ranks|rank holder|medal|medallist|topper|top scorer|gold|silver|prize|award|scholarship|fellowship|JRF|SRF)\b", re.I)
_TESTLINE = re.compile(r"\bNET\b|\b(K-?)?SET\b|\bSLET\b|\bJRF\b")
_KEYSTOP = {"and", "the", "with", "university", "from", "for"}


def _says(award, dist, degree):
    a = award.lower()
    words = [w for w in re.split(r"[^\w]+", dist.lower()) if len(w) > 2 and w not in _KEYSTOP]
    alt = {"jrf": ("jrf", "junior"), "srf": ("srf", "senior")}      # a fellowship is not tied to one degree
    sq = lambda t: re.sub(r"[.\s]", "", t).upper()
    return (bool(words) and all(any(x in a for x in alt.get(w, (w,))) for w in words)
            and (any(w in alt for w in words) or sq(degree) in sq(award)))


def edu_distinctions(edu, awards):
    """The Education list without the ranks and medals written in it, and the awards list with them added
    (each once: a rank already listed under awards is not repeated)."""
    out, extra = [], []
    have = list(awards or [])
    for dg, inst, y in edu or []:
        marks = []
        if not (_TESTLINE.search(dg) and not re.match(r"(?i)(ph\.?\s?d|m\.?\s?phil|[bm]\.?\s?[a-z])", dg)):
            def take(m):
                if _DISTINCTION.search(m.group(1)):
                    marks.append(m.group(1).strip()); return ""
                return m.group(0)
            dg = re.sub(r"\s*\(([^()]*)\)", take, dg).strip()
        out.append((dg, inst, y))
        if not marks:
            continue
        deg = dg.replace(" (ongoing)", "")
        name = deg.replace(", ", " ", 1)
        first = deg.split(",")[0].strip()
        parts = inst.split(", ")
        k = next((i for i, x in enumerate(parts) if re.search(r"\bUniversity\b|\bBoard\b", x) and not x.startswith("University College")), None)
        pm = re.search(r"\(([^()]*\bUniversity\b[^()]*)\)\s*$", inst)
        place = pm.group(1) if pm else (", ".join(parts[k:]) if k is not None else inst)
        yrs = re.findall(r"(?:19|20)\d\d", y or "")
        dist = "; ".join(marks)
        if any(_says(a, dist, first) for a in have):
            continue
        line = f"{dist[0].upper()}{dist[1:]}, {name}" + (f", {place}" if place else "") + (f" ({yrs[-1]})" if yrs else "")
        extra.append(line); have.append(line)
    return out, list(awards or []) + extra


def _years_key(text):
    """Sort key for 'latest first': lines still going on ("2019–", "(ongoing)", "(thesis submitted)") come first,
    newest start first; then by the last year, newest first; lines with no year keep their order at the end."""
    t = str(text or "")
    ys = [int(y) for y in re.findall(r"(?:19|20)\d\d", t)]
    if not ys:
        return (2, 0, 0)
    if re.search(r"(?:19|20)\d\d\s*[–—-]\s*(?:$|\)|;|,|present|ongoing|till|to date)", t, re.I) or re.search(r"\((ongoing|thesis submitted)\)", t, re.I):
        return (0, -ys[0], 0)
    return (1, -max(ys), -ys[0])


def latest_first(items, text_of=lambda x: x):
    """Every dated list on a profile is shown latest first (education, experience, publications, projects,
    awards, roles, activities). The sort is stable, so lines of the same year keep the order they were given."""
    return sorted(items or [], key=lambda x: _years_key(text_of(x)))


def experience(f, d, p):
    """Education and experience lists for a profile. Postdoctoral fellowships are posts, so they move from Education to
    Experience; and the teacher's present post at Newman College is added when the profile does not give it."""
    edu, exp = [], list(p.get("exp") or [])
    for dg, inst, y in p.get("edu") or []:
        if re.match(r"post-?doc", dg, re.I):
            exp.append((re.sub(r"^Postdoctoral fellowship", "Postdoctoral Fellow", dg), inst, y))
        else:
            edu.append((dg, inst, y))
    if not any("Newman College" in org and not PF.is_office_post(rl) for rl, org, y in exp):   # the teaching post, besides any office
        m = _POST.search(f["desig"])
        if m:
            post = m.group(1)                              # the headship is a post of its own (build_faculty_profile)
            exp.insert(0, (f'{post}, {d["title"]}', "Newman College Thodupuzha", "Present"))
    def key(x):
        rl, org, y = x
        current = "Newman College" in org and (not y or y.endswith("–") or y.lower() == "present")
        return (0 if current else 1, PF.office_rank(rl) if current else 9) + _years_key(y)   # offices held now first: Principal, Vice-Principal, Bursar, Head
    if re.search(r"\bPDF\b", f.get("qual") or "") and not any("ostdoc" in r for r, o, y in exp):
        exp.append(("Postdoctoral Fellow", "", ""))           # in the qualifications only: shown here, as experience
    return edu, sorted(exp, key=key)


def build_faculty_profile(f, dslug):
    slug = fac_slug(f["name"])
    if not slug:
        return
    d = DEPARTMENTS[dslug]
    si, sname, sslugs = school_of(dslug)
    ssl = SCHOOLS_FULL[si][0]
    p = dict(FPROF.get(slug, {}))
    # Experience keeps posts only: roles go to College roles (the Head of the Department from the Head tick) and
    # other work to Other activities (profile_format.split_experience).
    _posts, _roles, _other = PF.split_experience(p.get("exp"), p.get("college_roles"), p.get("other"))
    # Head of the Department is a post: from the Experience lines, else from the Head tick or a designation such as
    # "Assistant Professor & Head, Statistics" (shown as the present post)
    _sec = re.search(r"&\s*Head,\s*([A-Za-z][A-Za-z &]+?)\s*(?:·|$)", f["desig"])
    if _sec and re.search(r"officer|coordinator|co-ordinator|convener|director|warden|principal|bursar|secretary|tutor", _sec.group(1), re.I):
        _sec = None                                       # "& Head, NCC Officer": the words after Head are another role, not a subject
    _dept = f'Department of {_sec.group(1)}' if _sec else d["title"]
    _posts = [(f"Head, {_dept}" if rl == "Head of the Department" else rl, org, y) for rl, org, y in _posts]
    if (f.get("head") or _sec) and not any(PF.is_head_post(rl) for rl, org, y in _posts):
        _posts.insert(0, (f"Head, {_dept}", "Newman College Thodupuzha", "Present"))
    # an office post at the college without years is held now
    _posts = [(rl, org, "Present" if not y and PF.is_office_post(rl) and "Newman College" in org else y) for rl, org, y in _posts]
    _posts = [(rl, org, PF.tidy_years(y)) for rl, org, y in _posts]
    # Education, Experience and roles written one way, however they were typed (profile_format.tidy_entry): names with
    # capitals, a space after each comma, no full stop at the end, "Newman College Thodupuzha" without a comma
    _posts = [(PF.tidy_entry(rl, "name", True), PF.tidy_entry(org, "name", True), y) for rl, org, y in _posts]
    p.update(exp=_posts, college_roles=[PF.tidy_entry(r, "places") for r in _roles], other=_other)
    if p.get("roles"):
        p["roles"] = [PF.tidy_entry(r, "places") for r in p["roles"]]
    if p.get("edu"):
        p["edu"] = [(PF.tidy_entry(x[0], "name", True), PF.tidy_entry(x[1], "name", True), PF.tidy_years(x[2])) + tuple(x[3:])
                    if len(x) >= 3 else x for x in p["edu"]]
    desig = f["desig"].replace(" · ", "; ")
    about = f'{f["name"]} is a member of the {d["title"]} at Newman College, Thodupuzha ({desig}).'
    if slug in ABOUT_OVERRIDE:
        about = ABOUT_OVERRIDE[slug]
    elif p.get("interests"):
        about += " Research interests: " + "; ".join(x[0].lower() + x[1:] if x[:2] != x[:2].upper() else x for x in p["interests"]) + "."
    def sec(sid, title, html):
        # a heading with nothing under it is left out of the page
        return f'<section id="{sid}"><h2>{title}</h2>{html}</section>' if html else ""
    edu = ""
    if p.get("edu"):
        edu = '<ul class="edu">' + "".join(f'<li><span class="yr">{e(y) or "&nbsp;"}</span><div><b>{e(dg)}</b><span class="meta">{e(inst)}</span></div></li>' for dg, inst, y in p["edu"]) + "</ul>"
    elif f["qual"]:
        edu = f'<p>{e(", ".join(t.strip() for t in f["qual"].split(",") if t.strip() and not _PDF.match(t.strip())))}</p>'
    edu_l, exp_l = experience(f, d, p)
    # a JRF noted beside a degree ("PhD, Neurobiology (CSIR JRF and SRF)") is listed under Qualifying examinations
    _jrf = any(not PF.is_test_row(dg) and PF.degree_row(dg, inst, y)[3] for dg, inst, y in edu_l)
    edu_l, award_l = edu_distinctions(edu_l, p.get("awards"))
    # every degree in one shape: "MA, English (First Class)", "PhD, Physics (ongoing)"; college or centre and
    # university; years (profile_format.degree_row)
    edu_l = [(dg, inst, y) if PF.is_test_row(dg) else PF.degree_row(dg, inst, y)[:3] for dg, inst, y in edu_l] + ([("JRF", "", "")] if _jrf else [])
    # latest first, always
    edu_l = latest_first(edu_l, lambda x: f"{x[2] or ''} {x[0]}")
    award_l = latest_first(award_l)
    # NET, SET, JRF and the like are not degrees: a section of their own, Qualifying examinations
    quals_l = [x for x in edu_l if PF.is_test_row(x[0])]
    edu_l = [x for x in edu_l if not PF.is_test_row(x[0])]
    _li = lambda dg, inst, y: f'<li><span class="yr">{e(y) or "&nbsp;"}</span><div><b>{e(dg)}</b><span class="meta">{e(inst)}</span></div></li>'
    if p.get("edu"):
        edu = ('<ul class="edu">' + "".join(_li(dg, inst, y) for dg, inst, y in edu_l) + "</ul>") if edu_l else ""
    _tests = PF.test_names([x[0] for x in quals_l])                 # only the names: NET, SET, JRF
    quals = ticks(_tests) if _tests else ""
    exp = '<ul class="edu">' + "".join(f'<li><span class="yr">{e(y) or "&nbsp;"}</span><div><b>{e(rl)}</b><span class="meta">{e(org)}</span></div></li>' for rl, org, y in exp_l) + "</ul>"
    intr = ('<div class="chips">' + "".join(f"<span>{e(x)}</span>" for x in p["interests"]) + "</div>") if p.get("interests") else ""
    pubs = ""
    if p.get("pubs"):
        def _pli(x):
            # Authors, Title (italics), Journal or conference, Vol. 12, 2024.  (profile_format.py)
            doi = PUB_DOI.get((slug, _tkey(x[1]))) or DOI_BY_TITLE.get(_tkey(x[1]))
            pub = PF.normalize_pub(x, doi)
            return f'<li>{PF.pub_html(pub, pub.get("doi"))}</li>' if pub else ""
        items = [li for li in (_pli(x) for x in latest_first(p["pubs"], lambda x: x[3])) if li]
        SHOW = 10
        pl = "".join(items[:SHOW])
        more = f'<details class="more-pubs"><summary>View more ({len(items) - SHOW})</summary><ul class="pub" style="counter-reset:p {SHOW}">{"".join(items[SHOW:])}</ul></details>' if len(items) > SHOW else ""
        tot = p.get("pubs_total")
        note = ""   # no "Showing 9 of 11 publications." note (college, 13 December 2026)
        pubs = f'<ul class="pub">{pl}</ul>{more}{note}'
    croles = ticks(p["college_roles"]) if p.get("college_roles") else ""
    proj = table(["Project", "Agency", "Amount", "Period"], [(e(t), e(a), e(m), e(y)) for t, a, m, y in latest_first(p["projects"], lambda x: x[3])]) if p.get("projects") else ""
    # Research scholars: the college's list (Research page, admin's Research scholars) when it names any for this
    # teacher as guide; otherwise the scholars on the teacher's own profile
    _mine = scholars_of(f["name"])
    _subj = __import__("collections").Counter(y for y in (x.pop("subject", "") for x in _mine) if y).most_common(1)
    if _mine and not isinstance(p.get("guidance"), str):   # the subject, when the profile does not give it: the scholars'
        _g = p.get("guidance") or {}
        p["guidance"] = dict(_g, guide=True, scholars=_mine, subject=_g.get("subject") or (_subj[0][0] if _subj else ""))
    _gi = PF.guidance_items(p.get("guidance"))                    # bullet points (profile_format.guidance_items)
    guid = ticks(_gi) if _gi else ""
    awards = ticks(award_l) if award_l else ""
    roles = ticks(latest_first(p["roles"])) if p.get("roles") else ""
    # Talks and seminars: Event, Title of the talk (italics), Invited talk, 2024.  Then any other activities.
    talk_l, other_l = PF.split_other(p.get("other"))
    talk_l = [PF.normalize_talk(t) for t in p.get("talks", [])] + talk_l
    talk_l = latest_first(talk_l, lambda t: t.get("year", ""))
    other_l = latest_first(other_l)
    other = ""
    if talk_l:
        other += ('<h3 class="act-h">Talks, seminars and programmes</h3>' if other_l else "") + "<ul class=\"ticks\">" + "".join(f"<li>{PF.talk_html(t)}</li>" for t in talk_l) + "</ul>"
    if other_l:
        other += ('<h3 class="act-h">Other activities</h3>' if talk_l else "") + ticks(other_l)
    links = idlinks(p.get("links", {}))
    hero_links = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in links)
    if f.get("email"): hero_links = f'<a href="mailto:{e(f["email"])}">E-mail</a>' + hero_links
    phone = official_phone(slug)
    if phone: hero_links = f'<a href="{phone[1]}" data-official-phone>Phone {e(phone[0])}</a>' + hero_links
    head = f'''<section class="page-hero">{SLANTS}<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{{R}}index.html">Home</a><span>/</span><a href="{{R}}faculty.html">Faculty</a><span>/</span><a href="{{R}}departments/{dslug}.html#faculty">{e(d["name"])}</a></nav>
<div class="prof-head">{avatar(f["name"], f["photo"], big=True)}<div><h1>{e(f["name"])}</h1><p class="role">{e(f["desig"])}<br><a href="{{R}}departments/{dslug}.html">{e(d["title"])}</a></p>{f'<div class="idlinks">{hero_links}</div>' if hero_links else ''}</div></div></div>{ridges()}</section>'''
    facts = [("Department", f'<a href="{{R}}departments/{dslug}.html">{e(d["name"])}</a>'), ("School", f'<a href="{{R}}schools/{ssl}.html">{e(SCHOOLS_FULL[si][2])}</a>'), ("Designation", e(f["desig"])), ("Qualifications", e(full_qual(f)))]
    if f.get("email"): facts.append(("E-mail", f'<a href="mailto:{e(f["email"])}">{e(f["email"])}</a>'))
    if phone: facts.append(("Phone", f'<a href="{phone[1]}" data-official-phone>{e(phone[0])}</a>'))
    if p.get("pubs_total"): facts.append(("Publications listed", str(p["pubs_total"])))
    fh = "".join(f"<li><span>{k}</span><b>{v}</b></li>" for k, v in facts if v)
    ids = ticks([]) if False else ("".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in links))
    ids_box = f'<div class="box"><h2 class="bh">Academic profiles</h2><ul class="ticks" style="font-size:.93rem">{ids}</ul></div>' if links else ""
    colleagues = "".join(f'<li><a href="{{R}}faculty/{fac_slug(g["name"])}.html">{e(g["name"])}</a></li>' for g in d["faculty"] if g["name"] != f["name"] and fac_slug(g["name"]))
    side = f'''<aside class="side"><div class="box"><h2 class="bh">At a glance</h2><ul class="facts">{fh}</ul></div>{ids_box}
{f'<div class="box"><h2 class="bh">Colleagues in {e(d["name"])}</h2><ul class="ticks" style="font-size:.9rem">{colleagues}</ul></div>' if colleagues else ""}</aside>'''
    # The same order on every profile (and in the teachers' profile form): education, then the roles held in the
    # college, experience and publications, then the rest.
    main = (sec("about", "About", f"<p>{e(about)}</p>") + sec("education", "Education", edu)
            + sec("qualifying-examinations", "Qualifying examinations", quals)
            + sec("institutional-roles", "Institutional roles and responsibilities", croles) + sec("experience", "Experience", exp)
            + sec("publications", "Publications", pubs) + sec("interests", "Research interests", intr)
            + sec("projects", "Projects and grants", proj) + sec("supervision", "Research supervision", guid)
            + sec("awards", "Awards and recognition", awards) + sec("roles", "Academic roles and memberships", roles)
            + sec("activities", "Talks, training and other activities", other))
    # No notes on what is not shown, or on the order of publications (college, 13 December 2026)
    body = head + f'<div class="wrap prof"><div>{main}</div>{side}</div>'
    st = " ".join([f["name"], f["desig"], f["qual"], d["name"]] + p.get("interests", []) + [x[1] for x in p.get("pubs", [])])
    body = PF.open_years(body)                       # "2020–" reads "2020–present"
    layout(f"faculty/{slug}.html", f["name"], body, "academics", desc=about[:155], search_text=st, kind="person", sub=f'{f["desig"]}, {d["name"]}')


# A picture for each department's tile on the school pages (800 x 600, in assets/photos/departments/<slug>.jpg);
# a department without one shows its symbol on the college colours instead.
DEPT_PIC_SHARE = {"commerce-self-financing": "commerce"}


def dept_picture(s):
    k = s if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "photos", "departments", s + ".jpg")) else DEPT_PIC_SHARE.get(s)
    return f"{{R}}assets/photos/departments/{k}.jpg" if k else ""


def school_cards_html(slugs):
    cards = ""
    for s in slugs:
        d = DEPARTMENTS[s]
        head = next((f["name"] for f in d["faculty"] if f.get("head")), "")
        progs = "".join(f'<span class="pill{" gold" if lvl == "PhD" else ""}">{e(lvl)}</span> ' for lvl in sorted({p[0] for p in d["programmes"]}, key=PROGRAMME_LEVELS.index)) or '<span class="pill grey">Minor courses</span>'
        pic = dept_picture(s)
        side = (f'<img src="{pic}" alt="" width="800" height="600" loading="lazy">' if pic else f'<span class="dicon big" aria-hidden="true">{e(d["icon"])}</span>')
        cards += (f'<a class="card link dcard pic" href="{{R}}departments/{s}.html"><div class="dpic{"" if pic else " plain"}"><span class="ph">{side}</span></div>'
                  f'<div class="dbody"><span class="pill">{e(d["badge"])}</span><h3>{e(d["name"])}</h3><p class="meta">{"Head: " + e(head) if head else ""}</p>'
                  f'<div class="dprog">{progs}</div><span class="more">Visit department</span></div></a>')
    return cards

def build_departments_index():
    out = ""
    for i, (sl, name, short, slugs, intro) in enumerate(SCHOOLS_FULL):
        nfac = sum(len(DEPARTMENTS[s]["faculty"]) for s in slugs)
        nrc = sum(1 for n, s, y in PHD if s in slugs)
        lis = "".join(f'<li><a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a></li>' for s in slugs)
        out += f'''<div class="school" id="school-{i}"><a class="top" href="{{R}}schools/{sl}.html"><h3>{e(name)}</h3></a><ul>{lis}</ul><a class="sfoot" href="{{R}}schools/{sl}.html">Visit the school</a></div>'''
    az = "".join(f'<li><a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a></li>' for s in sorted(ORDER, key=lambda x: DEPARTMENTS[x]["name"]))
    body = page_hero("Schools & Departments", ['<a href="{R}academics.html">Academics</a>', "Schools"], f"{_NUMW[_ndept()].capitalize()} departments organised into {_NUMW.get(len(SCHOOLS_FULL), str(len(SCHOOLS_FULL)))} schools.", "", [f"{len(SCHOOLS_FULL)} schools", f"{_ndept()} departments"]) + f'''
<section class="section"><div class="wrap"><h2 class="vh">Schools</h2><div class="grid g3">{out}</div></div></section>
<section class="section soft"><div class="wrap"><div class="eyebrow">A–Z</div><h2>All departments</h2><ul class="former" style="color:var(--ink);font-size:1rem">{az}</ul></div></section>'''
    layout("departments.html", "Schools & Departments", body, "academics")

_NUMW = {4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty"}
def _ndept():
    return sum(len(x[3]) for x in SCHOOLS_FULL)

def build_school(i):
    sl, name, short, slugs, intro = SCHOOLS_FULL[i]
    nfac = sum(len(DEPARTMENTS[s]["faculty"]) for s in slugs)
    ug = [(n, s) for n, s, sf in UG if s in slugs]
    pg = [(n, s) for n, s in PG if s in slugs]
    phd = [(n, s, y) for n, s, y in PHD if s in slugs]
    stats = [(str(len(slugs)), "Department" + ("s" if len(slugs) > 1 else "")), (str(nfac), "Faculty members"), (str(len(ug)), "UG programmes"), (str(len(pg)), "PG programmes"), (str(len(phd)), "Research centres")]
    st = "".join(f"<div class='stat'><b>{v}</b><span>{k}</span></div>" for v, k in stats)
    rows = [(f'<span class="pill">UG</span>', f'<a href="{{R}}departments/{s}.html#programmes">{e(n)}</a>', e(DEPARTMENTS[s]["name"])) for n, s in ug]
    rows += [(f'<span class="pill">PG</span>', f'<a href="{{R}}departments/{s}.html#programmes">{e(n)}</a>', e(DEPARTMENTS[s]["name"])) for n, s in pg]
    rows += [(f'<span class="pill gold">PhD</span>', f'<a href="{{R}}departments/{s}.html#research">PhD in {e(n)}</a>', e(DEPARTMENTS[s]["name"])) for n, s, y in phd]
    prog = table(["Level", "Programme", "Department"], rows) if rows else todo("Programmes of the school.")
    research = ""
    for n, s, y in phd:
        rs = DEPARTMENTS[s]["research"]
        research += f'<div class="card"><span class="pill gold">Research Centre</span><h3 style="margin-top:10px">{e(DEPARTMENTS[s]["name"])}</h3><p class="meta" style="margin:0 0 10px">{(str(len(rs["guides"])) + " guides") if rs["guides"] else "Guides not yet listed"} · {len(rs["scholars"])} scholars · {len(rs["phds"])} PhDs · {len(dept_projects(s))} projects listed</p><a href="{{R}}departments/{s}.html#research">Research in {e(DEPARTMENTS[s]["name"])}</a></div>'
    for s in slugs:
        j = (DEPARTMENTS[s].get("research") or {}).get("journal")
        if j:
            research += f'<a class="card link" href="{e(j[2])}" target="_blank" rel="noopener"><span class="pill gold">Journal</span><h3 style="margin-top:10px">{e(j[0])}</h3><p class="meta" style="margin:0">{e(j[1])}</p></a>'
    if not research:
        research = todo("Research activity of the school's departments (guides, projects, publications).")
    heads = ""
    for s in slugs:
        for f in DEPARTMENTS[s]["faculty"]:
            if f.get("head"):
                heads += person(f, s, show_dept=True)
    others = "".join(f'<li><a href="{{R}}schools/{o[0]}.html">{e(o[1])}</a></li>' for o in SCHOOLS_FULL if o[0] != sl)
    strength = table(["Department", "Faculty directory"], [(f'<a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a>', f'<a href="{{R}}faculty.html?dept={s}">View faculty</a>') for s in slugs])
    body = page_hero(name, ['<a href="{R}departments.html">Schools</a>', e(short)], " · ".join(DEPARTMENTS[s]["name"] for s in slugs), "", (["Research Centre"] if phd else [])) + f'''
<section class="section"><div class="wrap split"><div><div class="eyebrow">About the school</div><h2>{e(name)}</h2><p class="lead">{e(intro)}</p><div class="stats" style="grid-template-columns:repeat(5,1fr);margin-top:24px">{st}</div></div>
<div><div class="card"><span class="pill gold">On autonomy</span><h3 style="margin-top:10px">Dean of the School</h3><p class="meta" style="margin:0 0 6px"><b>To be nominated</b></p><p style="margin:0">The Dean, a senior teacher of one of the school\'s departments, will coordinate its Boards of Studies, curricula, examinations and research, working with the heads of department and the Academic Council.</p></div>
<div class="card" style="margin-top:18px"><h3>Other schools</h3><ul class="ticks" style="font-size:.95rem">{others}</ul></div></div></div></section>
<section class="section soft"><div class="wrap"><div class="eyebrow">Departments</div><h2 data-keep-case>Departments in this school</h2><div class="grid g2 dgrid">{school_cards_html(slugs)}</div></div></section>
<section class="section"><div class="wrap split"><div><div class="eyebrow">Programmes</div><h2>Programmes offered</h2>{prog}</div><div><div class="eyebrow">Research</div><h2>Research & publications</h2><div class="grid" style="gap:14px">{research}</div></div></div></section>
<section class="section soft"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">People</div><h2>Heads of departments</h2></div><p>Faculty strength by department is listed below; the full list is in the faculty directory.</p></div><div class="people">{heads or todo("Heads of departments.")}</div><div style="margin-top:26px">{strength}</div></div></section>'''
    st_txt = " ".join([name, intro] + [DEPARTMENTS[s]["name"] for s in slugs])
    layout(f"schools/{sl}.html", name, body, "academics", desc=intro[:155], search_text=st_txt, kind="school", sub=" · ".join(DEPARTMENTS[s]["name"] for s in slugs))

def rank_holders_of(slug):
    return sorted([r for r in RANK_HOLDERS if r[5] == slug], key=lambda r: (-int(r[1]), r[0] != "PG", r[2], r[3]))

def rank_block(slug):
    rs = rank_holders_of(slug)
    if not rs: return ""
    by = {}
    for r in rs: by.setdefault((r[1], r[0]), []).append(r)
    out = ""
    for (batch, lvl), items in by.items():
        lis = "".join(f'<li><span class="rk">{r[2]}</span><div><b>{e(r[3].replace(" *", ""))}</b><span>{e(r[4])}</span></div></li>' for r in items)
        out += f'<h4 style="margin:14px 0 8px">{batch} · {"Undergraduate" if lvl == "UG" else "Postgraduate"}</h4><ul class="rank-list">{lis}</ul>'
    return (f'<div class="card rank-card"><h3>University rank holders</h3><p class="meta">{len(rs)} ranks in Mahatma Gandhi University examinations, by year of the examination.</p>{out}'
            f'<p style="margin-top:10px"><a href="{{R}}rank-holders.html">All university rank holders</a></p></div>')

RET_SLUG = {"English": "english", "Malayalam": "malayalam", "Hindi": "hindi", "Mathematics": "mathematics", "Statistics": "statistics", "Physics": "physics",
            "Chemistry": "chemistry", "Botany": "botany", "Zoology": "zoology", "Economics": "economics", "History": "history",
            "Political Science": "political-science", "Commerce": "commerce", "Physical Education": "physical-education"}
def former_merged(slug, base, ret_depts):
    """Retired teachers of the department in order of retirement (see data_pages.retirement_order), then other former teachers."""
    ret = [n for k in ret_depts for n in RETIRED.get(k, [])]
    keys = {_sk(n) for n in ret}
    from data_pages import FORMER_DUPLICATES
    extra = [x for x in base if _sk(x) not in keys and x not in FORMER_DUPLICATES]
    allx = ret + extra
    return allx

def dept_page(slug):
    d = DEPARTMENTS[slug]
    si, sname, sslugs = school_of(slug)
    ssl = SCHOOLS_FULL[si][0]
    head = next((f for f in d["faculty"] if f.get("head")), None)
    rs = d.get("research") or {"centre": "", "areas": [], "guides": [], "guides_note": "", "scholars": [], "phds": [], "projects": []}
    phd_year = next((y for n, s, y in PHD if s == slug), None)
    # A department that is not a research centre shows how many of its own teachers are research guides, including
    # those who guide at research centres of other colleges; with neither, no research tag (college, 13 December 2026).
    _own_guides = [g for g in ((d.get("research") or {}).get("guides") or [])
                   if "Newman College" in str(g[1]) and not re.search(r"Retd|Retired", str(g[1]))]
    _guides_tag = f"{len(_own_guides)} Research Guide{'s' if len(_own_guides) != 1 else ''}" if _own_guides else ""
    tabs = [("overview", "Overview"), ("history", "History")] + ([("programmes", "Programmes")] if d["programmes"] else []) + [("courses", "Courses offered"), ("faculty", "Faculty"), ("bos", "Board of Studies"), ("research", "Research"), ("achievements", "Achievements"), ("activities", "Activities & Facilities")]
    _aw, _ow = SCH.awards_of(slug)
    if _aw or _ow:
        tabs.insert(7, ("awards", "Awards & Endowments"))
    tabbar = "".join(f'<a href="#{t}" data-tab="{t}">{n}</a>' for t, n in tabs)
    sidenav = "".join(f'<a href="#{t}" data-tab="{t}">{n}</a>' for t, n in tabs)

    # ---------- Overview (landing tab) ----------
    ov = OVERVIEW.get(slug) or ""
    ov_html = f'<p class="lead">{e(ov)}</p>' if ov else todo("A two- or three-sentence introduction to the department.")
    lv = [p[0] for p in d["programmes"]]
    glance = [
        ("Programmes", " · ".join(dict.fromkeys(lv))) if lv else ("Courses offered", "Minor"),
    ] + ([("Research", "Research Centre")] if phd_year else ([("Research guide" + ("s" if len(_own_guides) != 1 else ""), str(len(_own_guides)))] if _own_guides else [])) + [
        ("Teachers", str(len(d["faculty"])) if d["faculty"] else "—"),
    ]
    gl = "".join(f"<div class='stat'><b>{e(v)}</b><span>{k}</span></div>" for k, v in glance)
    if not d["programmes"]:        # a department of minor courses: no vision and mission (college, 13 December 2026)
        vm = ""
    elif d["vision"] or d["mission"]:
        mis = d["mission"]
        mhtml = (f"<p class='meta' style='margin:0'>{e(mis[0])}</p>" if len(mis) == 1 else ticks(mis)) if mis else todo("Mission statement.")
        vhtml = f"<p class='meta' style='margin:0'>{e(d['vision'])}</p>" if d["vision"] else todo("Vision statement.")
        vm = f'<div class="vm"><div class="card"><h3>Vision</h3>{vhtml}</div><div class="card"><h3>Mission</h3>{mhtml}</div></div>'
    else:
        vm = f'<div class="vm"><div class="card"><h3>Vision</h3>{todo("Vision statement of the department.")}</div><div class="card"><h3>Mission</h3>{todo("Mission statement of the department.")}</div></div>'
    if head:
        hcard = f'<div class="hod">{avatar(head["name"], head["photo"])}<div><span class="pill gold">Head of Department</span><h3 style="margin:8px 0 2px">{e(head["name"])}</h3><p class="meta" style="margin:0 0 10px">{e(head["desig"])} · {e(short_qual(head))}</p><blockquote class="hodmsg">{e(HOD_MESSAGES.get(slug, ""))}</blockquote></div></div>'
    else:
        hcard = f'<div class="hod"><div><span class="pill gold">From the Head of Department</span><blockquote class="hodmsg" style="margin-top:12px">{e(HOD_MESSAGES.get(slug, ""))}</blockquote>{todo("Name and photograph of the Head of Department.")}</div></div>'
    _rec = dept_achievements(slug)
    _more = '<p style="margin-top:8px"><a href="#achievements" data-tab="achievements">All achievements</a></p>'
    if _rec:
        hl = ach_list(_rec[:3], show_dept=False) + _more
    elif d["highlights"]:
        hl = ticks(d["highlights"][:3]) + (_more if len(d["highlights"]) > 3 else "")
    else:
        hl = todo("Two or three highlights of the department.")
    explore = "".join(f'<a class="card link xcard" href="#{t}" data-tab="{t}"><b>{n}</b><span class="meta">{x}</span></a>' for t, n, x in [
        ("history", "History", f"{len(d['milestones'])} milestones" if d["milestones"] else "Story of the department"),
        ("programmes", "Programmes", f"{len(d['programmes'])} programme{'s' if len(d['programmes']) != 1 else ''}") if d["programmes"] else ("courses", "Courses offered", "Minor and other courses"),
        ("faculty", "Faculty", f"{len(d['faculty'])} teacher{'s' if len(d['faculty']) != 1 else ''}"),
        ("research", "Research", "Research Centre" if phd_year else "Guides, projects, publications"),
    ])
    overview = f'''<div class="panel" id="overview"><h2>Welcome to the {e(d["title"])}</h2>{ov_html}<div class="stats glance" style="margin:24px 0">{gl}</div>
{f"<section><h3>Vision & mission</h3>{vm}</section>" if vm else ""}
{(lambda u: f"<section>{u}</section>" if u else "")(cell_updates(slug, "<h3>Events and notices</h3>", 6, "department", ("achievement",)))}
<section><h3>From the Head of Department</h3>{hcard}</section>
{f"<section><h3>Highlights</h3>{hl}</section>" if re.sub(r"<[^>]+>", "", hl).strip() else ""}
<section><h3>Explore the department</h3><div class="grid g4">{explore}</div></section></div>'''

    # ---------- History ----------
    hist = "".join(f"<p>{e(p)}</p>" for p in HISTORY.get(slug, [])) or todo("A detailed history of the department: when it started, how its programmes grew, and its heads over the years.")
    ms = timeline(d["milestones"]) if d["milestones"] else todo("Milestones with years.")
    def _fli(x):
        p = posts_of(x)
        return f"<li>{e(dagger(with_title(x)))}" + (f' <span class="meta">({e("; ".join(p))})</span>' if p else "") + "</li>"
    _main = former_merged(slug, d["former"], [k for k, v in RET_SLUG.items() if v == slug])
    former = f'<ul class="former">{"".join(_fli(x) for x in _main)}</ul>' if _main else todo("Former heads and faculty members.")
    for _gname, _gn in FORMER_GROUPS.get(slug, []):
        _gl = former_merged(slug, _gn, [_gname])
        former = f'<h4 style="margin:4px 0 8px">{"Mathematics" if slug == "mathematics" else e(d["name"])}</h4>' + former + f'<h4 style="margin:16px 0 8px">{e(_gname)}</h4><ul class="former">{"".join(_fli(x) for x in _gl)}</ul>'
    _nret = sum(len(RETIRED.get(k, [])) for k, v in RET_SLUG.items() if v == slug)
    former += f'<p class="note" style="margin-top:8px">{"† Deceased. " if "†" in former else ""}' + (f'<a href="{{R}}retired.html#teachers">All retired teachers and staff</a>' if _nret else "") + '</p>'
    history = f'''<div class="panel" id="history"><h2>History of the department</h2>{hist}
{f"<section><h3>Milestones</h3>{ms}</section>" if d["milestones"] else ""}
<section><h3>Retired and former faculty</h3>{former}</section></div>'''

    # ---------- Programmes ----------
    _card = lambda lvl, name, note: f'<div class="card"><div class="lvl {lvl if lvl in PROGRAMME_LEVELS else "other"}">{e(lvl)}</div><div><h3>{e(name)}</h3><p class="meta" style="margin:0">{e(note)}</p></div></div>'
    _sh = _syllabus_html(slug)
    _syl = "" if not (_sh or os.environ.get("NEWMAN_STAGING")) else f'''<section style="margin-top:28px"><h3>Syllabus & outcomes</h3>{_sh}{todo("Programme outcomes (POs/PSOs) and course outcomes (COs)" + (", and the postgraduate syllabus" if any(p[0] == "PG" for p in d["programmes"]) else "") + " — to be published by the department.")}</section>'''
    programmes = (f'<div class="panel" id="programmes"><h2>Programmes</h2><div class="prog">{"".join(_card(*p) for p in d["programmes"])}</div>{_syl}</div>'
                  if d["programmes"] else "")

    # ---------- Courses offered: minor and other MGU-UGP courses for students of other programmes ----------
    from data_pages import COURSES_OFFERED, COURSE_TYPES
    _offered = COURSES_OFFERED.get(slug, [])
    def _ocard(c):
        facts = " · ".join(x for x in [("Semester" + ("s " if "," in str(c.get("semesters", "")) else " ") + str(c["semesters"])) if c.get("semesters") else "",
                                       f'{c["credits"]} credits' if c.get("credits") else ""] if x)
        sub = "".join(f"<li><span class=\"meta\">{e(sm)}</span> {e(t)}" + (f" <span class=\"meta\">({e(code)}, {cr} credits)</span>" if code or cr else "") + "</li>"
                      for sm, code, t, cr in c.get("courses") or [])
        link = xa(c["syllabus"], "Syllabus") if c.get("syllabus") else ""
        return (f'<div class="card ocard"><span class="pill">{e(c.get("type", ""))}</span><h3 style="margin:10px 0 4px">{e(c.get("title", ""))}</h3>'
                + (f'<p class="meta" style="margin:0 0 8px">{facts}</p>' if facts else "")
                + (f'<ul class="ocourses">{sub}</ul>' if sub else "")
                + f'<p class="open-to"><b>Open to:</b> {e(", ".join(c.get("open_to") or [])) or "To be announced"}</p>'
                + (f'<p style="margin:8px 0 0">{link}</p>' if link else "") + "</div>")
    _blocks = ""
    for _k, _t, _n in COURSE_TYPES:
        _xs = [c for c in _offered if c.get("type") == _k]
        if _xs:
            _blocks += f'<section style="margin-top:22px"><h3>{e(_t)}</h3>' + (f'<p class="meta">{e(_n)}</p>' if _n else "") + f'<div class="grid g2">{"".join(_ocard(c) for c in _xs)}</div></section>'
    if not _blocks:
        _blocks = '<p class="meta">The minor courses and other MGU-UGP courses that the department offers to students of other programmes, and who can choose each, will be listed here.</p>'
    if d["courses"]:       # add-on, certificate, language and open courses
        _blocks += f'<section style="margin-top:28px"><h3>Add-on, certificate and other courses</h3><div class="prog">{"".join(_card(*p) for p in d["courses"])}</div></section>'
    courses = (f'<div class="panel" id="courses"><h2>Courses offered</h2><p class="lead">Courses that students of other programmes can choose from this department under the MGU four-year undergraduate programme (MGU-UGP).</p>'
               f'{_blocks}{"" if d["programmes"] else _syl}</div>')

    # ---------- Faculty ----------
    _eng = [f for f in d["faculty"] if f.get("group") == "English"]
    d = dict(d, faculty=[f for f in d["faculty"] if f.get("group") != "English"])
    groups = FACULTY_GROUPS.get(slug)
    if groups:
        ppl = ""
        for gname, gdept, members, ghead in groups:
            src = [f for f in DEPARTMENTS[gdept]["faculty"] if f.get("group") != "English"]
            lst = [f for f in dept_order(gdept, src) if (members is None and not any(f["name"] in (m or []) for _, _, m, _ in groups if m)) or (members and f["name"] in members)]
            lst = [dict(f, head=(f["name"] == ghead)) for f in lst]
            note = f' <a class="meta" href="{{R}}departments/{gdept}.html">{e(DEPARTMENTS[gdept]["name"])} page</a>' if gdept != slug else ""
            _hs = SLUG_BY_NAME.get(ghead or "", "")
            _hl = (f'<span>Head: <a href="{{R}}faculty/{_hs}.html">{e(ghead)}</a></span>' if _hs else f'<span>Head: {e(ghead)}</span>') if ghead else ""
            ppl += f'<h3 class="fac-group">{e(gname)}{_hl}{note}</h3><div class="people">{"".join(person(f) for f in lst)}</div>'
    else:
        ppl = f'<div class="people">{"".join(person(f) for f in dept_order(slug, d["faculty"]))}</div>'
    faculty = f'<div class="panel" id="faculty"><h2>Faculty</h2>{ppl}<p class="note" style="margin-top:16px">Only institutional (@newmancollege.ac.in) e-mail addresses are shown. Each card can link to a full profile (Vidwan/IRINS, Google Scholar, ORCID).</p></div>'
    if _eng:   # English teachers of the Self-Financing Division, as a group under Faculty (like Statistics under Mathematics)
        faculty = faculty.replace('<p class="note"', f'<h3 class="fac-group">English</h3><div class="people">{"".join(person(f) for f in _eng)}</div><p class="note"', 1)
    english = ""

    # ---------- Research (Farook-style sub-tabs, publications included) ----------
    top = ""
    if rs.get("centre"): top += f'<div class="auto-banner" style="margin-bottom:18px"><div class="ic">★</div><div><strong>{e(rs["centre"])}</strong></div></div>'
    if rs.get("areas"): top += f'<h3>Research areas</h3><div class="chips" style="margin-bottom:22px">{"".join(f"<span>{e(a)}</span>" for a in rs["areas"])}</div>'
    if rs.get("journal"):
        jt, jm, ju = rs["journal"]
        top += f'<a class="card link" href="{e(ju)}" target="_blank" rel="noopener" style="margin-bottom:22px"><span class="pill gold">Department journal</span><h3 style="margin-top:8px">{e(jt)}</h3><p class="meta" style="margin:0">{e(jm)}</p></a>'
    g = table(["#", "Research guide", "Affiliation"], [(i + 1, e(n), e(a)) for i, (n, a) in enumerate(guides_sorted(rs["guides"], slug))]) if rs["guides"] else todo(rs.get("guides_note") or "Approved research guides, if any.")
    _st = any(x.get("status") for x in rs["scholars"])
    sc = (table(["#", "Scholar", "Department", "Guide", "Research centre", "Registered"] + (["Status"] if _st else []), [(i + 1, e(x["name"]), e(x["disc"]), scholar_guide(x), e(x["centre"]), x["year"] or "—") + ((e(x.get("status") or "—"),) if _st else ()) for i, x in enumerate(rs["scholars"])]) + ('<p class="note" style="margin-top:8px">“To be added” marks details still to be published.</p>' if any(not x.get("guide") for x in rs["scholars"]) else "")) if rs["scholars"] else todo("Research scholars: name, guide and year of registration.")
    _pr = [phd_row(t) for t in rs["phds"]]
    _pg, _pt = any(r[3] for r in _pr), any(r[1] for r in _pr)
    ph = table(["#", "Name"] + (["Guide"] if _pg else []) + (["Thesis title"] if _pt else []) + ["Year"], [(i + 1, e(n)) + ((scholar_guide({"guide": g}) if g else "—",) if _pg else ()) + ((e(t) or "—",) if _pt else ()) + (y or "—",) for i, (n, t, y, g) in enumerate(_pr)]) if rs["phds"] else todo("PhDs produced — name, guide, thesis title and year of award.")
    _dp = dept_projects(slug)
    pj = (table(["#", "Year", "Project", "Investigator", "Funding agency", "Amount (₹)", "Duration"],
                [(i + 1, y or "—", e(t), e(p), e(a), m, e(du)) for i, (y, t, p, dd, a, m, du) in enumerate(_dp)], num_cols=(5,))
          + ('<p class="note" style="margin-top:10px">'
             + ("The year of these projects is not recorded" if not any(x[0] for x in _dp)
                else "Latest first; earlier projects, whose year is not recorded, follow" if any(not x[0] for x in _dp) else "Latest first")
             + '. <a href="{R}research.html#projects">Funded projects of the college in the last 10 years</a>.</p>')
          if _dp else todo("Funded research projects — title, investigator, agency, amount and period."))
    if d["publications"]:
        # Authors, Title (italics), Journal or conference, Vol. 12, 2024.  (profile_format.py; latest first)
        pl = "".join(f'<li>{PF.pub_html(p, p.get("doi"))}</li>' for p in d["publications"])
        pb = f'<ul class="pub">{pl}</ul><p class="note" style="margin-top:12px">{len(d["publications"])} publications by the department\'s teachers while at Newman College, from their profiles and the college\'s posts. Earlier publications of a teacher are on the teacher\'s own profile. <a href="{{R}}publications.html?dept={slug}">Sort and search them on the Publications page</a>.</p>'
    else:
        pb = (f'<p>{e(d["pub_note"])}</p>' if d.get("pub_note") else "") + todo("Faculty publications — journal articles, books and chapters, with DOI links and indexing (Scopus/WoS/UGC-CARE).")
    pt = patents_html(slug, "h4") or todo("Patents granted or published.")
    sub_btn = ["Research guides", "Research scholars", "PhDs produced", "Projects", "Publications", "Patents"]
    subs = [g, sc, ph, pj, pb, pt]
    # Only the parts a department has: a department that is not a research centre and has no scholars shows no
    # "Research scholars" or "PhDs produced" tab (college, 12 December 2026), only its guides, publications and so on.
    _filled = lambda x: bool(re.sub(r"<[^>]+>", "", re.sub(r'<div class="todo">.*?</div>', "", x, flags=re.S)).strip())
    _have = [(bt, x) for bt, x in zip(sub_btn, subs) if _filled(x)]
    # no "Still to be added" line under Research (college, 15 December 2026): a part not yet filled is simply not shown
    _miss = ""
    if _have:
        research = f'''<div class="panel" id="research"><h2>Research</h2>{top}<div class="subtabs" data-subtabs role="tablist">{"".join(f'<button type="button" role="tab">{bt}</button>' for bt, _ in _have)}</div><div>{"".join(f'<div class="sub">{x}</div>' for _, x in _have)}</div>{_miss}</div>'''
    else:
        research = f'<div class="panel" id="research"><h2>Research</h2>{top}{_miss}</div>'

    # ---------- Achievements ----------
    _groups = []
    for _k in ("faculty", "students", "sports", "alumni", "institutional"):
        _its = [a for a in dept_achievements(slug) if a["kind"] == _k]
        if _its: _groups.append(f'<h3 style="margin-top:22px">{ACH_NAMES[_k]}</h3>' + ach_list(_its, show_dept=(slug == "physical-education")))
    ach = "".join(_groups) + (f'<h3 style="margin-top:22px">Department highlights</h3>{ticks(d["highlights"])}' if d["highlights"] else "")
    if not ach: ach = todo("University ranks, NET/SET qualifiers, awards and recognitions.")
    _achb = rank_block(slug) + ach
    if not re.sub(r"<[^>]+>", "", _achb).strip():
        _achb = '<p>Achievements of students and teachers across the college are listed on the <a href="{R}achievements.html">Achievements page</a>.</p>'
    achievements = f'<div class="panel" id="achievements"><h2>Achievements</h2>{_achb}</div>'
    awards = ""
    if _aw or _ow:
        _rows = "".join(f'<div class="award"><b>{e(a)}</b><span>{e(f_)}</span><span class="meta">Instituted by {e(by)}</span></div>' for a, f_, by in _aw)
        _oth = ticks([f"{n} (instituted by {by})" for n, by in _ow]) if _ow else ""
        awards = (f'<div class="panel" id="awards"><h2>Awards and endowments</h2><p>Endowment awards of the department, instituted by benefactors, teachers and alumni. '
                  f'Each awardee receives the interest on the endowment.</p>'
                  + (f'<div class="card award-dept">{_rows}</div>' if _rows else "") + (f'<h3 style="margin-top:22px">Lectures and quizzes</h3>{_oth}' if _oth else "")
                  + '<p style="margin-top:14px"><a href="{R}scholarships.html">All scholarships, endowments and fee concessions</a></p></div>')

    # ---------- Activities & facilities ----------
    act = ticks(d["activities"]) if d["activities"] else todo("Seminars, association activities, extension work and events.")
    fac = ticks(d["facilities"]) if d["facilities"] else todo("Laboratories and other facilities of the department.")
    report = f'<p style="margin-top:10px">{xa(d["report"], "Sports Annual Report 2021 (PDF)")}</p>' if d.get("report") else ""
    dphotos = ('<div class="cphotos" style="margin-bottom:14px">' + "".join(club_photo(p, c) for p, c in DEPT_PHOTOS[slug]) + "</div>") if DEPT_PHOTOS.get(slug) else ""
    activities = f'''<div class="panel" id="activities"><h2>Activities & facilities</h2><section><h3>Activities, events & associations</h3>{act}{report}</section>
<section><h3>Facilities</h3>{fac}</section><section><h3>Gallery</h3>{dphotos}<p><a href="{{R}}gallery.html">Gallery</a></p></section></div>'''

    others = "".join(f'<li><a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a></li>' for s in sslugs if s != slug)
    facts = [("Head", head["name"] if head else "—")] + ([("Programmes", str(len(d["programmes"])))] if d["programmes"] else []) + ([("Research Centre", "Yes")] if phd_year else ([("Research guides", str(len(_own_guides)))] if _own_guides else []))   # only research departments mention it
    facts_html = "".join(f"<li><span>{k}</span><b>{e(v)}</b></li>" for k, v in facts)
    side = f'''<aside class="side"><div class="box"><h2 class="bh">{e(d["name"])}</h2><nav>{sidenav}</nav></div>
<div class="box"><h2 class="bh">Quick facts</h2><ul class="facts">{facts_html}</ul></div>
<div class="box"><h2 class="bh">Part of</h2><p style="margin:0 0 8px"><a href="{{R}}schools/{ssl}.html"><strong>{e(sname)}</strong></a></p>{f'<ul class="ticks" style="font-size:.92rem">{others}</ul>' if others else ''}</div>
<div class="box"><h2 class="bh">Contact</h2><p style="margin:0;font-size:.9rem">{e(d["title"])}<br>Newman College, Thodupuzha – 685 585<br>04862-222686</p></div></aside>'''
    badges = [d["badge"]] + (["Research Centre"] if phd_year else ([_guides_tag] if _guides_tag else []))
    hero = page_hero(d["title"], ['<a href="{R}departments.html">Schools</a>', f'<a href="{{R}}schools/{ssl}.html">{e(SCHOOLS_FULL[si][2])}</a>', e(d["name"])], f'<a href="{{R}}schools/{ssl}.html" style="color:inherit">{e(sname)}</a>', "", badges, tile=dept_picture(slug))
    body = hero + f'<div class="tabbar dept-tabs"><div class="wrap">{tabbar}</div></div><div class="wrap dept">{side}<div>{overview}{history}{programmes}{courses}{faculty}{english}{bos_panel(slug)}{research}{achievements}{awards}{activities}</div></div>'
    st = " ".join([d["title"], d["name"], ov] + HISTORY.get(slug, []) + [f["name"] + " " + f["desig"] for f in d["faculty"]] + [p[1] for p in d["programmes"]])
    layout(f"departments/{slug}.html", d["title"], body, "academics", desc=(ov[:155] if ov else d["title"]), search_text=st, kind="dept", sub=sname)

def directory_leads():
    """Office holders listed right after the Bursar at the top of the faculty directory, with the office shown on the card."""
    from data_pages import ADMIN_OFFICERS
    # IQAC Coordinator, then the MGU-UGP Nodal Officer and the Chief Superintendent of Examinations (college, 13 December 2026)
    ranks = {"IQAC Coordinator": (3, "IQAC Coordinator"),
             "MGU-UGP Nodal Officer": (3.1, "MGU-UGP Nodal Officer"),
             "Chief Superintendent of Examinations": (3.2, "Chief Superintendent of Examinations")}
    out = {}
    for r, n in ADMIN_OFFICERS:
        for key, val in ranks.items():
            if r.startswith(key) and _ok(n) not in out:
                out[_ok(n)] = val
    return out

# Offices listed after the Heads in the faculty directory (pattern in the designation, office shown, rank)
OFFICE_ROLES = [(r"MGU[- ]?UGP Nodal Officer", "MGU-UGP Nodal Officer", 5), (r"Research Director", "Research Director", 6)]

def build_faculty():
    """The directory: Principal, Vice-Principals, Bursar, IQAC Coordinator, then Heads (of departments and of groups such as
    Statistics), permanent teachers and teachers on contract, each in alphabetical order. Sorted by department, teachers keep
    the order of their department's page."""
    leads, gheads = directory_leads(), group_heads()
    def entry(f, s, pos):
        k = _ok(f["name"]); base = fac_rank(f, False)
        g = dict(f, page_pos=pos)
        gl = FACULTY_GROUPS.get(s) or []                      # shown under its group (Statistics, Biotechnology, Botany), not the joint department
        if len([x for x in gl if x[2] is None]) <= 1:
            for title, _d, names, _h in gl:
                if (names and f["name"] in names) or (names is None and not any(f["name"] in (x[2] or []) for x in gl)):
                    g["dlabel"] = title; break
        if base < 9: g["lead_rank"] = base                      # Principal 0, Vice-Principals 1, Bursar 2
        elif k in leads:
            rank, role = leads[k]
            g.update(role=role, lead_rank=rank, head=f.get("head") or k in gheads)
            for rx, _r, _n in OFFICE_ROLES:                     # the office is on its own line, not repeated in the designation
                g["desig"] = re.sub(r"\s*(·|,|&|and)\s*" + rx + r"(?=\s*·|\s*$)|^\s*" + rx + r"\s*(·|,|&)?\s*", "", g["desig"], flags=re.I).strip(" ,·&") or g["desig"]
        elif f.get("head") or k in gheads: g.update(lead_rank=4, head=True)
        elif any(re.search(rx, f.get("desig", ""), re.I) for rx, _r, _n in OFFICE_ROLES):
            for rx, role, rank in OFFICE_ROLES:                 # MGU-UGP Nodal Officer 5, Research Director 6: office on its own line
                if re.search(rx, f.get("desig", ""), re.I):
                    g.update(role=role, lead_rank=rank,
                             desig=re.sub(r"\s*(·|,|&|and)\s*" + rx + r"(?=\s*·|\s*$)|^\s*" + rx + r"\s*(·|,|&)?\s*", "", f["desig"], flags=re.I).strip(" ,·&") or f["desig"])
                    break
        elif re.search(r"\bon contract\b|\bguest\b", f.get("desig", ""), re.I): g["lead_rank"] = 8
        else: g["lead_rank"] = 7
        return g
    allf = []
    for s in ORDER:
        order = {n: i for i, n in enumerate(page_order(s))}
        for f in DEPARTMENTS[s]["faculty"]:
            allf.append((entry(f, s, order.get(f["name"], len(order))), s))
    allf.sort(key=lambda x: (fac_rank(x[0], False), name_sort_key(x[0]["name"])))
    cards = "".join(person(f, s, show_dept=True) for f, s in allf)
    n = len(allf)
    opts = "".join(f'<option value="{s}">{e(DEPARTMENTS[s]["name"])}</option>' for s in sorted(ORDER, key=lambda x: DEPARTMENTS[x]["name"]))
    body = page_hero("Faculty directory", ['<a href="{R}academics.html">Academics</a>', "Faculty"], f"{n} teachers across {_NUMW[_ndept()]} departments: the Principal, Vice-Principals, Bursar, IQAC Coordinator, MGU-UGP Nodal Officer and Chief Superintendent of Examinations first, then Heads of Department, the Research Director, permanent teachers and teachers on contract, each in alphabetical order.") + f'''
<section class="section"><div class="wrap"><div class="filters"><input id="fq" type="search" placeholder="Search by name, designation or qualification…" aria-label="Search faculty">
<select id="fd" aria-label="Filter by department"><option value="">All departments</option>{opts}</select>
<select id="fs" aria-label="Sort teachers"><option value="lead">Position first, then A–Z</option><option value="name">Name, A–Z</option><option value="dept">Department, in the department’s order</option></select></div>
<h2 class="vh">Faculty members</h2><div class="count" id="fcount" role="status" aria-live="polite"></div><div class="people" id="fpeople">{cards}</div></div></section>'''
    st = "Faculty directory " + " ".join(f["name"] + " " + f["desig"] for s in ORDER for f in DEPARTMENTS[s]["faculty"])
    layout("faculty.html", "Faculty directory", body, "academics", search_text=st)

def build_research():
    from data_pages import POLICIES_PDF
    def tally(s):   # guides, and the scholars and PhDs of a centre, counted from its lists
        r = DEPARTMENTS[s].get("research") or {}
        sc = r.get("scholars", [])
        n = lambda k, one, many: (lambda c: f"{c} {one if c == 1 else many}" if c else "")(k)
        parts = [n(len(r.get("phds", [])), "PhD awarded", "PhDs awarded"),
                 n(sum(x.get("state") == "submitted" for x in sc), "thesis submitted", "theses submitted"),
                 n(sum(x.get("state") != "submitted" for x in sc), "ongoing", "ongoing")]
        return (str(len(r["guides"])) if r.get("guides") else "Not listed"), ("; ".join(p for p in parts if p) or "None listed yet")
    centres = [(n, s, y, a) + tally(s) for n, s, y, a in (
        ("Physics", "physics", "November 2006", "Nanomaterials, conducting polymers, photopolymers, photonics, opto-electronics, microwave electronics, astrophysics, quantum transport"),
        ("English", "english", "14 July 2009", "Cultural studies, gender studies, environmental humanities"),
        ("Chemistry", "chemistry", "2018", "Biopolymers, electrochemistry for clean energy, polymeric nanocomposites, biomedical nanomaterials"),
        ("Commerce", "commerce", "2025", "Digital marketing, behavioural finance, financial sophistication, buying behaviour, quick commerce, financial planning"),
        ("Mathematics", "mathematics", "21 October 2025", "Graph theory and its applications; algebraic coding theory"),
        ("Economics", "economics", "March 2026", "Ecotourism, financial economics, applied econometrics, public policy"))]
    crow = [(f'<a href="{{R}}departments/{s}.html#research"><strong>{e(n)}</strong></a>', e(a), g, p) for n, s, y, a, g, p in centres]
    guides = ""
    for n, s, y in PHD:
        rs = DEPARTMENTS[s]["research"]
        if rs["guides"]:
            lis = "".join(f"<li><strong>{e(g)}</strong>, {e(a)}</li>" for g, a in guides_sorted(rs["guides"], s))
            extra = f'<p class="note" style="margin:8px 0 0">{e(rs["guides_extra"])}</p>' if rs.get("guides_extra") else ""
            guides += f'<div class="card"><h3>{e(n)}</h3><ul class="ticks" style="font-size:.93rem">{lis}</ul>{extra}</div>'
        else:
            guides += f'<div class="card"><h3>{e(n)}</h3>{todo(rs.get("guides_note") or "Guide list to be added.")}</div>'
    scholars = []
    for s in ORDER:
        for x in (DEPARTMENTS[s].get("research") or {}).get("scholars", []):
            scholars.append((e(x["name"]), e(x["disc"]), scholar_guide(x), e(x["centre"]), x["year"] or "—", e(x.get("status") or "—")))
    scholars = [(i + 1,) + r for i, r in enumerate(scholars)]
    phds = []
    for s in ORDER:
        for t in (DEPARTMENTS[s].get("research") or {}).get("phds", []):
            n, ti, y, g = phd_row(t)
            phds.append((e(n), e(DEPARTMENTS[s]["name"]), scholar_guide({"guide": g}) if g else "—", e(ti) or "—", y or "—"))
    phds = [(i + 1,) + r for i, r in enumerate(phds)]
    projs = [(i + 1, y or "—", e(t), e(p), e(d), e(a), m, e(du)) for i, (y, t, p, d, a, m, du) in enumerate(PROJECTS_ALL)]
    n_proj = len(PROJECTS_ALL)
    jr = "".join(f'<a class="card link" href="{e(u)}" target="_blank" rel="noopener"><span class="pill gold">{e(m)}</span><h3 style="margin-top:10px">{e(t)}</h3><p class="meta" style="margin:0">{e(d)}</p></a>' for t, m, d, u in JOURNALS)
    body = page_hero("Research at Newman", ["Research"], "Six research centres of Mahatma Gandhi University, funded projects, patents and three journals.", "", ["6 research centres", f"{n_proj} funded projects", "3 journals"]) + f'''
<section class="section" id="centres"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Research centres</div><h2>Recognised by Mahatma Gandhi University</h2></div><p>Each centre has its own Research tab with guides, scholars, PhDs produced, projects, publications and patents.</p></div>
{table(["Centre", "Core research areas", "Guides", "Scholars and PhDs"], crow)}
<p class="note" style="margin-top:10px">Faculty also serve as research guides in History, Zoology and Biotechnology. Research is governed by the college's {xa("/research-policy-code-of-ethics/", "Research Policy")} and coordinated by the {xa("/research-and-publications/research-centres/research-promotion-committee/", "Research Promotion Committee")}.</p></div></section>

<section class="section soft" id="guides"><div class="wrap"><div class="eyebrow">Supervisors</div><h2>Research guides</h2><div class="flow-cols">{guides}</div></div></section>
<section class="section" id="other-centres"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Beyond Newman</div><h2>Newman Teachers Guiding Research at Other Centres</h2></div><p>Teachers approved as research guides by Mahatma Gandhi University who supervise scholars at research centres in other colleges.</p></div>
{table(["Guide", "Department", "Research centre", "Area"], [(f'<a href="{{R}}faculty/{SLUG_BY_NAME.get(next((f["name"] for f in DEPARTMENTS[s]["faculty"] if _nk(f["name"]) == _nk(n)), ""), "")}.html">{e(n)}</a>' if any(_nk(f["name"]) == _nk(n) for f in DEPARTMENTS[s]["faculty"]) else e(n), f'<a href="{{R}}departments/{s}.html#research">{e(DEPARTMENTS[s]["name"])}</a>', e(c), e(a)) for n, s, a, c, sch, cnt in EXTERNAL_GUIDES])}
<p class="note" style="margin-top:10px">From teacher profiles and the websites of the research centres. Teachers in Zoology are also said to be approved guides; their names and centres are to be added.</p></div></section>
<section class="section" id="scholars"><div class="wrap"><div class="eyebrow">Doctoral research</div><h2>Research scholars</h2>{table(["#", "Scholar", "Department", "Guide", "Research centre", "Registered", "Status"], scholars)}
<p class="note" style="margin-top:10px">Registered: the year of registration. Status: Ongoing, or Thesis submitted with the year of submission. Scholars who have been awarded the PhD are listed under PhDs produced.</p></div></section>
<section class="section soft" id="phds"><div class="wrap"><div class="eyebrow">Research alumni</div><h2>PhDs produced</h2>{table(["#", "Name", "Centre", "Guide", "Thesis", "Year"], phds)}
<p class="note" style="margin-top:10px">Year: the year the PhD was awarded; “—” where it is still to be added.{" Titles marked “registered topic” are the topics given at registration." if any("(registered topic)" in r[4] for r in phds) else ""}</p></div></section>
<section class="section" id="projects"><div class="wrap"><div class="eyebrow">Funding</div><h2>Funded research projects (Last 10 Years)</h2>{table(["#", "Year", "Project", "Investigator", "Department", "Funding agency", "Amount (₹)", "Duration"], projs, num_cols=(6,))}
<p class="note" style="margin-top:10px">Projects from 2016, latest first, by the year of the award. Amounts are the amounts sanctioned.</p></div></section>
<section class="section soft" id="patents"><div class="wrap split"><div><div class="eyebrow">Innovation</div><h2>Patents and IPR</h2>{patents_html()}
<p style="margin-top:14px">{xa("/ipr-cell/", "IPR Cell")} · {xa("/iic/", "Institution's Innovation Council")} · {xa("/iedc-nmc/", "IEDC")}</p></div>
<div id="facilities"><div class="eyebrow">Infrastructure</div><h2>Research facilities</h2>{ticks(["DST-FIST materials science laboratory (Chemistry): IR, UV-Vis-DRS and fluorescence spectrometers, electrochemical workstation, ultracentrifuge.", "KSCSTE-supported cellulose nanocomposites laboratory (Chemistry).", "IUCAA Centre for Astronomy Research and Development (ICARD) with two telescopes (Physics).", "Computational facility for quantum transport simulations (Physics).", "DST-FIST supported Botany and Biotechnology laboratories.", "Library research scholars' hub, Turnitin plagiarism checking, and N-LIST and DELNET access."])}</div></div></section>
<section class="section" id="journals"><div class="wrap"><div class="eyebrow">Publications</div><h2>Journals published by the college</h2><div class="grid g3">{jr}</div>
<p style="margin-top:16px">The college also publishes <a href="{{R}}news.html#newsletter">Newman News</a>, its e-newsletter.</p></div></section>
<section class="section soft" id="pubs"><div class="wrap"><div class="update"><b>Publications</b><span>Journal articles, conference papers and book chapters, arranged by school and sortable by year, author, department or journal.</span><a class="btn" href="{{R}}publications.html" style="margin-left:auto">Open publications</a></div></div></section>
<section class="section" id="stride"><div class="wrap split"><div><div class="eyebrow">UGC STRIDE</div><h2>{e(STRIDE["title"])}</h2><p><strong>{e(STRIDE["component"])}.</strong> {e(STRIDE["amount"])}. {e(STRIDE["coord"])}.</p>{ticks(STRIDE["objectives"])}<p>{e(STRIDE["methods"])}</p><p class="meta">{e(STRIDE["mentors"])}</p></div>
<div><h3>Timeline</h3><ul class="timeline">{"".join(f'<li><b>{e(a)}</b><br>{e(t)}</li>' for a, t in STRIDE["timeline"])}</ul></div></div></section>
<section class="section soft" id="dbt-star"><div class="wrap split"><div><div class="eyebrow">DBT Star College</div><h2>DBT Star College Scheme</h2><p>{e(DBT_STAR["about"])}</p><ul class="ticks">{"".join(f'<li><b>{e(k)}:</b> ' + (f'<span style="white-space:nowrap">{e(v.split("|")[0])}</span>, {e(v.split("|")[1])}' if "|" in v else scholar_guide({"guide": v}) if k == "Programme Coordinator" else e(v)) + '</li>' for k, v in DBT_STAR["facts"])}</ul>
<p style="margin-top:20px"><a class="btn" href="{{R}}{DBT_STAR["pdf"][1]}">{e(DBT_STAR["pdf"][0])} (PDF)</a></p></div>
<div><h3>Departments supported</h3><ul class="ticks">{"".join(f'<li><a href="{{R}}{u}">{e(n)}</a></li>' for n, u in DBT_STAR["departments"])}</ul></div></div></section>
<section class="section" id="committee"><div class="wrap"><div class="eyebrow">Research Promotion Committee</div><h2>Research Promotion Committee</h2><p style="max-width:760px">The committee promotes pure, applied, interdisciplinary and socially relevant research, and supports teachers in obtaining funding from national and state agencies.</p>
{research_committee_html()}</div></section>
<section class="section soft" id="policy"><div class="wrap"><div class="eyebrow">Policy</div><h2>Research policy</h2>
<p style="max-width:72ch">The college's Research Policy sets out its aims for research by teachers and students: an environment for free and ethical inquiry, research funds, publication, collaboration with research organisations, and awareness of patents and intellectual property rights.</p>
<p><a class="btn" href="{policy_url(107)}" target="_blank" rel="noopener">Read the Research Policy</a> <span class="meta">page 107 of <a href="{{R}}{POLICIES_PDF}" target="_blank" rel="noopener">Newman College Policies</a> <span class="ftype">PDF</span></span></p></div></section>
'''
    layout("research.html", "Research", body, "research")









def build_notes():
    issues = [
        ("Accreditation shown wrongly", "The footer and many pages say “Re-accredited with ‘A’ grade by NAAC”, but the college is A++ (CGPA 3.71) since the 2024 cycle."),
        ("Counters showing zero", "Home page counters for research centres, guides, scholars, ranks, alumni, programmes, faculty and students all show 0."),
        ("Empty pages", "Mission & Vision, Clubs and Cells (“Under construction”), Prominent Alumni, PhD Scholars index and several Faculty Publications pages (e.g. Chemistry, Physics) have no content."),
        ("Two different Heads", "Mathematics: the faculty list names Dr. Sona Jose as Head, the profile names Ms. Dary John (since 2023). Economics: faculty list names Dr. Xavier Kurian P., the profile names Dr. Jenni K. Alex. This model follows the faculty lists."),
        ("Vice-principals", "The Management page lists Capt. Prajeesh (correctly Prageesh) C. Mathew and Sri. Biju Peter as Vice-Principals, but the Governing Body page still lists a retired teacher as Vice-Principal and gives Biju Peter as “Dr.”. Several committee lists also still include the retired teacher."),
        ("Research-centre dates", "Physics is given as 2006 on research pages and 2007 on the department page. Commerce is listed as a 2025 research centre on Research Highlights but omitted from the Research Centres page."),
        ("Programme mismatch", "About pages mention 14–15 UG, 8 PG and 2–3 doctoral programmes; the programme pages list 14 UG, 6 PG and 4 PhD programmes (six research centres now exist). BA English Literature & Communication Studies (Communicative English) is not in the 2024 UG list."),
        ("Titles and qualifications", "Some teachers are titled “Dr.” although their listed qualifications or profiles show no completed PhD: Dr. Xavier Kurian P. and Dr. Joel George (no PhD listed), Dr. Sr. Leena P. Kuriakose (PhD in progress since 2019) and Dr. Princy Jacob (thesis submitted in 2023). These need confirming."),
        ("Spam links on the current site", "The Retired Faculty page on the current website contains hidden gambling and spam links that are not part of the college's content. This usually means the WordPress site has been tampered with and should be cleaned and secured."),
        ("Empty pages", "About 25 pages on the current website have a heading and nothing else, including Hostel, Counselling, Computer Centre, Department Labs, Common Facilities, Language Lab, Coaching Centre, Gandhian Study Centre, Co-operative Society, Video Centre, Chapel, AQAR, Result Analysis, MGU Regulations, IQAC Strategic Plan, Institutional Distinctiveness, Audit Practices, NAAC Steering Committee and List of Placed Students. The model marks each one 'to be added'."),
        ("Notices as images", "Most news and admission posts are poster images with no text, so they cannot be read easily on phones, searched or translated. The model gives each notice its own text page."),
        ("Broken document links", "On the NIRF page the 2018–19 and 2019–20 links open the 2017–18 report; the Student Satisfaction Survey links lead nowhere; several IIQA certificates are not linked."),
        ("Faculty profiles", "42 of the 77 teacher profiles list only a name, designation and degrees. The richer profiles use different headings and formats, and several list personal phone numbers. The model gives every teacher the same profile layout, and leaves out any heading that has no information yet."),
        ("Research data spread across pages", "Three English PhDs (Clint Peter Roy, Ashraf Shah C. M., Rasuna M. Rasheed) appear as awarded only on a teacher's profile, while the research pages still list them as ongoing scholars. Physics names only one of its nine guides."),
        ("Governance pages", "The Governing Body, Staff Council and IQAC pages show older compositions without an academic year. The Handbook & Calendar 2026–27 lists the current Managing Council, College Council and IQAC."),
        ("Typos in project titles", "“Selective Argumentation of R&D” (should be Augmentation), “A Study of Hop Algebras” (Hopf), and a DST project title missing a word (“…for Electrochemical of Heavy Metals”). The model shows corrected forms."),
        ("St. John Henry Newman", "The St. Newman page says Pope Benedict XVI canonised him in 2019; he was beatified by Benedict XVI (2010) and canonised by Pope Francis (13 October 2019)."),
        ("Placeholder links", "WhatsApp number 222222222222222, Fee Payments footer link “#”, “Share A Bread” page slug “test-activity”, and a Political Science faculty URL spelt “plotical-science”."),
        ("Personal e-mail addresses", "Many faculty cards list personal Gmail addresses. The model shows only institutional addresses; every teacher should have a @newmancollege.ac.in address."),
        ("Old data", "Publications listed for Mathematics are from 2010–2015 and mostly by retired faculty; scholar lists stop at 2020 registrations; the about page cites 2015–16 student strength."),
        ("Missing data for some departments", "Political Science has no profile text; Hindi, Zoology and Self-financing Commerce have very little. These are shown as “To be added” boxes."),
    ]
    iss = "".join(f'<div class="issue"><b>{e(t)}.</b> {e(x)}</div>' for t, x in issues)
    body = page_hero("About this model", ["Model notes"], "A working prototype of a redesigned Newman College website, prepared for the committee planning the redesign as the college applies for autonomy.") + f'''
<section class="section"><div class="wrap split"><div><div class="eyebrow">Purpose</div><h2>What this model shows</h2>
<p>This is a clickable model, not the live site. It follows the layout of the Farook College (Autonomous) website — utility bar, mega-menus, hero slider, announcements, schools of departments, and tabbed department pages with a research section — in Newman College's blue, with Newman's logo and content.</p>
<p>All content was compiled from <a href="https://newmancollege.ac.in" target="_blank" rel="noopener">newmancollege.ac.in</a> on {BUILD_DATE}. Nothing has been invented: where the current site has no information, the model shows a dashed “To be added” box so departments can see what they need to supply. The logo and photographs load directly from the current website.</p>
<h3>New in this version</h3>{ticks(["A blue and maroon colour theme taken from the college emblem, with gradients throughout.", "Every link stays inside the model: about 60 pages from the current website (cells and committees, RTI, tenders, IQAC documents, office staff, retired staff, scholarships, portals, news) are rebuilt as pages here. Only PDF documents and outside services (MG University, fee payment, Linways, library catalogue) open elsewhere.",
"An organised Facilities page in six groups.", "A Publications page arranged by school, with sorting, search, filters and CSV download.", "Examinations rebuilt on the model of Nirmala College (Autonomous), Muvattupuzha: CoE office, exam notifications, exam calendar, time tables, fees, applications, results, FAQ and internal evaluation.",
"Admissions rebuilt on the same model: latest update, admission categories, programme tabs, how to apply, quotas, documents, dates, help desk and FAQ.", "A Notices page that brings together admissions, exam notifications, time tables, results, events, achievements and tenders, with filters; and a tabbed notice board on the home page.",
"Larger teacher photographs in a leaf-shaped frame; click a photograph to see it full size.", "Every tab, sub-tab and filter on every page tested by clicking it."])}
<h3>What is new compared with the current site</h3>{ticks(["Departments grouped into six schools, each with its own school page listing its departments, programmes, research and heads — as Farook College does.", "Every department page has the same seven tabs: Overview (the opening page), History, Programmes, Faculty, Research, Achievements, and Activities & Facilities. The detailed history sits on its own tab so the opening page stays short.", "Research tab modelled on Farook's: Research guides, Research scholars, PhDs produced, Projects, Publications and Patents.", "A college-wide Research section, faculty directory with search and filter, and site-wide search (press /).", "Autonomy-ready sections: Examinations (Office of the CoE), statutory bodies (Academic Council, Boards of Studies, Finance Committee) and outcome-based education.", "A standard profile page for each of the 77 teachers (About, Education, Experience, Research interests, Publications, Projects, Supervision, Awards, Roles, Activities), filled from the current profiles.", "A Governance page showing the Governing Body, Staff Council, IQAC composition and the bodies an autonomous college adds.", "Search in the header and on the home page, with results grouped into departments, schools, people and pages.", "A new visual identity: dawn over the Western Ghats for “Lead, Kindly Light”, Newsreader and Figtree type, and Newman blue with a lamp-gold accent.", "Dated announcements, real numbers instead of animated counters, and no stale “NEW” tags.", "Works on phones; pages are accessible (skip link, keyboard navigation, zoom allowed)."])}</div>
<div><div class="eyebrow">For the committee</div><h2>Issues found on the current website</h2>{iss}</div></div></section>
<section class="section soft"><div class="wrap split"><div><div class="eyebrow">Next steps</div><h2>Suggested next steps</h2><ol>{"".join(f"<li style='margin-bottom:8px'>{e(x)}</li>" for x in ["Agree the school grouping and the menu structure.", "Ask each department to fill its “To be added” boxes: vision and mission, programmes with intake, research scholars with guides, recent publications, achievements.", "Collect high-resolution campus photographs for the home-page slider and department banners.", "Decide the platform: keep WordPress with a new theme built to this design, or a custom build.", "Prepare the autonomy sections (Examinations, statutory bodies, OBE) so they can go live when autonomy is conferred."])}</ol></div>
<div><div class="eyebrow">Hosting</div><h2>Viewing this model</h2><p>The model is a set of plain HTML pages. Open <code>index.html</code> in any browser, or publish the folder with GitHub Pages (Settings Pages deploy from the main branch). Every page carries a “noindex” tag so search engines do not list it as the official website.</p></div></div></section>'''
    layout("notes.html", "About this model", body, "")


ASK_NOTICES = {}   # filled by build_home: the notices the assistant can list


OFFICE_HOURS = "9.30 am to 4.30 pm, with a break from 12.30 to 1.15 pm"   # the college office; shown on Administration and by Ask Newman


def ask_roles():
    """Who holds which position, for "Ask Newman" (31 December 2026): the college officers (ADMIN_OFFICERS), the offices
    on teachers' cards (MGU-UGP Nodal Officer, NSS Programme Officer, Research Director) and every teacher's college
    roles (the Handbook's Task Force, or as edited in the admin). Each is [position, name, page, department]; a
    teacher's page is their profile, anyone else's the Administration page. The heads of departments are in "depts"."""
    from data_pages import ADMIN_OFFICERS
    teachers = {}
    for s in ORDER:
        for f in DEPARTMENTS[s]["faculty"]:
            sl = fac_slug(f["name"])
            if sl and sl not in teachers:
                teachers[sl] = (f, DEPARTMENTS[s]["name"])
    out, seen = [], set()
    def add(role, name, sl=None):
        role = re.sub(r"\s+", " ", str(role)).strip(" ,;.")
        if not role:
            return
        sl = sl or _BYKEY.get(_nk(re.sub(r"\s*\(.*?\)", "", name)))
        if sl in teachers:
            f, dept = teachers[sl]
            row = [role, f["name"], f"faculty/{sl}.html", dept]
        else:
            row = [role, name, "administration.html#officers", ""]
        # the same position written two ways is one: "Programme Officer, NSS" and "NSS Programme Officer",
        # "State Public Information Officer (RTI)" and "State Public Information Officer"
        key = (frozenset(re.findall(r"[a-z0-9]+", re.sub(r"\(.*?\)", "", role.lower()))), row[2] if sl in teachers else name)
        if key not in seen:
            seen.add(key)
            out.append(row)
    for roles, name in ADMIN_OFFICERS:
        if roles == "Principal":
            out.append(["Principal", PRINCIPAL["name"], "administration.html#principal", ""])
            seen.add((frozenset(["principal"]), PRINCIPAL["name"]))
            continue
        for r in roles.split(";"):
            add(r, name)
    for sl, (f, dept) in teachers.items():
        for part in f.get("desig", "").split("·")[1:]:
            part = part.strip()
            if part and part != "Research Guide":
                add(part, f["name"], sl)
    for sl in teachers:
        for r in (FPROF.get(sl) or {}).get("college_roles") or []:
            add(r, teachers[sl][0]["name"], sl)
    return out


def build_ask_data():
    """Data for "Ask Newman", the site's quick-help assistant (assets/ask.js, 18 December 2026): the latest notices,
    the departments and their programmes, and the college's contact details. It runs in the visitor's browser on
    this data and the search index; nothing typed is sent anywhere."""
    nd = lambda L: [{"d": d, "t": t, "u": u} for d, t, u in L]
    def head(s):
        h = next((f["name"] for f in DEPARTMENTS[s]["faculty"] if f.get("head")), None)
        return {"n": h, "u": f"faculty/{fac_slug(h)}.html"} if h else None
    depts = [{"n": DEPARTMENTS[s]["name"], "u": f"departments/{s}.html",
              "p": [[lvl, name] for lvl, name, *_ in DEPARTMENTS[s]["programmes"]], "h": head(s)} for s in ORDER]
    data = {"notices": {k: nd(v) for k, v in ASK_NOTICES.items()}, "depts": depts, "roles": ask_roles(), "added": _DB.ask_entries(),
            "principal": {"n": PRINCIPAL["name"], "u": "administration.html#principal"},
            "contact": {"phones": COLLEGE["phones"], "email": COLLEGE["email"], "address": COLLEGE["address"], "hours": OFFICE_HOURS},
            "built": datetime.date.today().isoformat()}
    with open(os.path.join(OUT, "assets", "ask-data.js"), "w", encoding="utf-8") as f:
        f.write("window.ASK_DATA=" + json.dumps(data, ensure_ascii=False) + ";")


def build_search_index():
    idx = []
    for url, title, h, kind, sub in PAGES:
        if url == "404.html": continue
        txt = re.sub(r"<[^>]+>", " ", h)
        txt = html.unescape(re.sub(r"\{R\}", "", txt))
        txt = re.sub(r"\s+", " ", txt).strip()
        k = kind
        if url.startswith("departments/"): k = "dept"
        elif url.startswith("schools/"): k = "school"
        idx.append({"u": url, "t": title if title != "Home" else "Home: Newman College", "k": k, "s": sub, "b": txt[:5000]})
    with open(os.path.join(OUT, "assets", "search-index.js"), "w", encoding="utf-8") as f:
        f.write("window.SEARCH_INDEX=" + json.dumps(idx, ensure_ascii=False) + ";")


