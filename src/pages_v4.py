# -*- coding: utf-8 -*-
"""Version 4 pages: notices, news, facilities, publications, examinations (modelled on Nirmala College,
Muvattupuzha), admissions, cells, innovation, scholarships, portals, gallery, retired staff,
and rebuilt administration, academics, IQAC, campus life, library and alumni pages.
Run:  python3 pages_v4.py   (builds the whole site)"""
import build as B
import data_pages as _DP
import pages_legal as L
import pages_explore as X
import pages_gov as G
from build import *
from data_pages import *
import content_notices
import db_content
import profile_format as PF
import scholarships_2627 as SCH
import sys
from committees_view import members as tf_members, mem_rows as tf_rows, canon as tf_canon, split_note

HB27 = "/uploads/calendars/handbook-calendar-2026-27.pdf"
from data_pages import NEWSLETTER
SCHOLARSHIP_WHATSAPP = "https://whatsapp.com/channel/0029VbAaGu40QeahWrfSLF3M"   # Scholarships Cell - Newman College (WhatsApp channel, 30 November 2026)

def tf_mem(title):
    """Members of a 2026–27 committee as name-and-role cards, names as on the teachers' profiles."""
    out = []
    for n, r in tf_members(title):
        base, note = split_note(tf_canon(n)[0])
        out.append((base, f"{note}, {r}" if note and r else (note or r)))
    return mem(out)

def tf_lines(title, sep="<br>"):
    """Roles and names of a committee as short lines: "Coordinator: name"."""
    def one(n):
        base, note = split_note(tf_canon(n)[0])
        return plink(base) + (f" ({e(note)})" if note else "")
    return sep.join((f'<span class="meta">{e(r)}:</span> ' if r else "") + ", ".join(one(n) for n in ns) for r, ns in tf_rows(tf_members(title)))

# Club pages: the committee in the Task Force 2026–27 that runs each club
CLUB_TF = {"Entrepreneur Development Club": "E.D. Club", "Catholic Students Movement (CSM)": "Catholic Students Movement (CSM)", "Debate Club": "Debate & Oratory Club",
           "Spoken English Club": "Communicative English and Soft Skills Club", "Bhoomithrasena Club": "Bhoomithrasena Project",
           "Film and Drama Club": "Drama & Film Club"}
import centres_2701
CLUB_TF.update({n: c[1] for n, c in centres_2701.CENTRES.items()})
CLUB_ABOUT.update({n: c[2] for n, c in centres_2701.CENTRES.items()})

def club_bullets(name, d):
    """The club's own facts; the general description is used only when the handbook has no paragraph about the club."""
    return list(d) if name in CLUB_ABOUT else list(d or CLUB_STANDARD.get(name, []))

def club_summary(name, d):
    t = CLUB_ABOUT.get(name) or (club_bullets(name, d) or [""])[0]
    m = re.match(r"(.+?\.)(\s|$)", t)
    return m.group(1) if m else t

def tf_first(title):
    """The first role of a committee, such as "Coordinator: name", for short listings."""
    rows = tf_rows(tf_members(title))
    if not rows: return ""
    r, ns = rows[0]
    r = re.sub(r"\s*\(.*$|,.*$", "", r)       # "Centre Director (Chair), nominated by the Principal": the first words are enough here
    return (f'<span class="meta">{e(r)}:</span> ' if r else "") + ", ".join(plink(split_note(tf_canon(n)[0])[0]) for n in ns)
CSV_NOTICES = content_notices.load(set(ORDER))

# ---------------------------------------------------------------- helpers
TITLE_WORDS = {"major", "maj", "prof", "dr", "fr", "sr", "mr", "ms", "mrs", "capt", "captain", "rev", "sri", "smt", "lt", "msgr", "shri", "kum"}
def name_key(n):
    toks = re.findall(r"[a-z]+", n.lower())
    return frozenset(t for t in toks if t not in TITLE_WORDS)
def _name_run(n):
    """The name's letters in one run, without titles: "Ms. Sandhyamol V. S." and "Ms. Sandhya Mol V. S." are the same."""
    return "".join(t for t in re.findall(r"[a-z]+", n.lower()) if t not in TITLE_WORDS)
NAME_INDEX = {}
NAME_RUNS = {}
for _s in ORDER:
    for _f in DEPARTMENTS[_s]["faculty"]:
        _sl = fac_slug(_f["name"])
        if _sl:
            NAME_INDEX[name_key(_f["name"])] = (_sl, _s)
            NAME_RUNS[_name_run(_f["name"])] = (_sl, _s)

def plink(n):
    """Name, linked to the teacher's profile when the name matches one."""
    hit = NAME_INDEX.get(name_key(n)) or NAME_RUNS.get(_name_run(n))
    return f'<a href="{{R}}faculty/{hit[0]}.html">{e(n)}</a>' if hit else e(n)

def mem(members):
    return '<div class="mem">' + "".join(f'<div class="g"><b>{plink(n)}</b><span>{e(r)}</span></div>' for n, r in members) + "</div>"

def docs(items):
    return '<ul class="ticks">' + "".join(f"<li>{xa(u, e(t))}</li>" for t, u in items) + "</ul>"

def tabbar(tabs):
    return '<div class="tabbar"><div class="wrap">' + "".join(f'<a href="#{k}" data-tab="{k}">{e(t)}</a>' for k, t in tabs) + "</div></div>"

def acc(qas):
    return '<div class="acc">' + "".join(f"<details><summary>{e(q)}</summary><div>{a}</div></details>" for q, a in qas) + "</div>"

def SAMPLE():
    return '<span class="sample">Sample</span>'

LEGEND = "" if PRODUCTION else '<p class="legend"><span class="sample">Sample</span> entries show the format only. They are not real notices; the examination office would replace them with actual notifications.</p>'

# ---------------------------------------------------------------- notices
def slug_of(u):
    m = re.match(r"^/news-events/([^/]+)/?$", u)
    return m.group(1) if m else ""

def cat_of(t):
    tl = t.lower()
    if "admission" in tl: return "admissions"
    if "rank holder" in tl: return "results"
    if any(k in tl for k in ("patent", "kirf", "research centre", "placement", "scholarship")): return "achievements"
    if "newsletter" in tl: return "news"
    return "events"

NCATS = [("admissions", "Admissions"), ("exams", "Exam notifications"), ("timetables", "Time tables"), ("results", "Results"),
         ("scholarships", "Scholarships"), ("events", "Events"), ("achievements", "Achievements"), ("news", "News"), ("tenders", "Tenders")]
NCAT_NAME = dict(NCATS, research="Research")

SAMPLES = [] if PRODUCTION else [
    ("2027-10-06", "scholarships", "Scholarship notice: applications for the E-Grantz post-matric scholarship 2027–28", "scholarships.html"),
    ("2027-10-04", "exams", "Exam notification: Semester I MGU-UGP (Honours) regular examination, November 2027", "exam-notifications.html"),
    ("2027-10-04", "exams", "Exam notification: Semester III UG regular, supplementary and improvement examinations, November 2027", "exam-notifications.html"),
    ("2027-10-06", "exams", "Exam notification: Semester I and III PG regular and supplementary examinations, November 2027", "exam-notifications.html"),
    ("2027-10-28", "timetables", "Time table: Semester I MGU-UGP (Honours) examination, November 2027", "timetables.html"),
    ("2027-10-30", "timetables", "Time table: Semester I and III PG examinations, November 2027", "timetables.html"),
    ("2027-07-15", "results", "Result notification: Semester II MGU-UGP (Honours) examination, April 2027", "examinations.html#results"),
    ("2027-07-20", "results", "Result notification: Semester II PG examination, April 2027", "examinations.html#results"),
    ("2027-08-10", "results", "Revaluation result: Semester II MGU-UGP (Honours) examination, April 2027", "examinations.html#results"),
]

def all_notices():
    out = []
    for d, t, u in ANNOUNCEMENTS:
        out.append((d, cat_of(t), t, f"news/{slug_of(u)}.html", False))
    for d, sl, t, txt, c, ig in INSTA_NEWS:
        if sl != "kirf-2025-21st-rank":
            out.append((d, c, t, f"news/{sl}.html", False))
    for d, sl, t, txt, c, code, s in INSTA_MORE:
        if sl not in NOT_NOTICES and c != "research":
            out.append((d, c, t, f"news/{sl}.html", False))
    for when, t, u in TENDERS:
        out.append(("2026-02-15", "tenders", t, f"news/{G.tender_slug(t)}.html", False))
    for n in CSV_NOTICES:
        out.append((n["date"], n["category"], n["title"], n.get("href") or f"news/{n['slug']}.html", False))
    for d, c, t, u in SAMPLES:
        out.append((d, c, t, u, True))
    return sorted(out, key=lambda x: x[0], reverse=True)

def build_notices():
    rows = ""
    for d, c, t, u, s in all_notices():
        dd, mm = fmt_date(d)
        rows += (f'<tr data-cat="{c}" data-d="{d}"><td class="sn"></td><td style="white-space:nowrap">{dd} {mm}</td>'
                 f'<td><a href="{{R}}{u}">{e(t)}</a>{B.badge_for(u)}{SAMPLE() if s else ""}</td><td><span class="pill{" gold" if c in ("exams", "results", "timetables") else ""}">{NCAT_NAME[c]}</span></td></tr>')
    counts = {}
    for d, c, t, u, s in all_notices():
        counts[c] = counts.get(c, 0) + 1
    tabs = f'<button type="button" data-ftab="" class="on">All<small>{sum(counts.values())}</small></button>' + "".join(
        f'<button type="button" id="{k}" data-ftab="{k}">{n}<small>{counts.get(k, 0)}</small></button>' for k, n in NCATS if counts.get(k))   # only categories that have notices
    body = page_hero("Notices and notifications", ["Notices"], "Admissions, examinations, results, scholarships, events, achievements and tenders.", "") + B.events_band(db_content.upcoming_events(limit=12), "Events", more=False) + f'''
<section class="section"><div class="wrap ftable" data-tabattr="cat">
<div class="ftabs" role="group" aria-label="Filter by category">{tabs}</div>
<div class="tools"><input type="search" data-q placeholder="Search notices" aria-label="Search notices"><span class="cnt"><b data-count>0</b> notices</span></div>
{LEGEND}
<div class="tbl-wrap"><table class="tbl"><thead><tr><th style="width:56px">No.</th><th data-sort data-date>Date</th><th data-sort>Notice</th><th data-sort>Category</th></tr></thead>
<tbody>{rows}<tr class="empty"><td colspan="4">No notices in this category yet.</td></tr></tbody></table></div>
<p class="note" style="margin-top:12px">Each notice opens a page where its text can be read, searched and shared.</p>
</div></section>'''
    layout("notices.html", "Notices", body, "notices", search_text="Notices notifications exam notification time table results admissions scholarships tenders events " + " ".join(t for d, c, t, u, s in all_notices()))

NEWS_TEXT = {
    "economics-department-elevated-as-research-centre": "The Department of Economics has been recognised as a Research Centre of Mahatma Gandhi University, the college's sixth. Research areas include ecotourism, financial economics, applied econometrics and public policy.",
    "newman-college-excels-in-kirf-ranking": "Newman College, Thodupuzha secured the 21st rank in the Kerala Institutional Ranking Framework (KIRF) 2025, reflecting its commitment to quality education, academic excellence and holistic growth.",
    "congratulations-to-dr-sr-mariat-george-for-securing-patent": "A patent by Dr. Sr. Mariat George of the Department of Botany & Biotechnology, “An AI-Driven System for Real-Time Vehicular Horn Detection and Urban Noise Control”, was published (February 2026).",
    "congratulations-to-our-pg-rank-holders": "Students of the 2026 postgraduate batch won ranks in the MG University examinations. Names, programmes and ranks should be listed here with photographs.",
    "congratulations-to-our-ug-rank-holders": "Students of the 2026 undergraduate batch won ranks in the MG University examinations. Names, programmes and ranks should be listed here with photographs.",
    "e-newsletter": "Newman News, the college e-newsletter, is out. Read the latest issue online as a flipbook: news of the departments, achievements and events.",
    "admission-help": "The admission help desk is open for the 2026 admissions. Office: 04862-222686, 04862-229797; e-mail principal@newmancollege.ac.in.",
}
NEWS_LINK = {"research": ("publications.html", "All publications"), "admissions": ("admissions.html", "Admissions 2027–28"), "results": ("examinations.html#ranks", "Results and rank holders"),
             "achievements": ("achievements.html", "All achievements"), "events": ("news.html", "All news and events"), "news": ("news.html", "All news and events")}

def build_news_pages():
    for d, t, u in ANNOUNCEMENTS:
        sl = slug_of(u); c = cat_of(t)
        txt = NEWS_TEXT.get(sl)
        body_txt = f"<p>{e(txt)}</p>" if txt else ('<p>The full text of this announcement is to be added. Until then, see the poster below.</p>'
                                                    + todo("Text of the notice and the poster image."))
        lk, ln = NEWS_LINK[c]
        if sl == "e-newsletter":
            body_txt += f'<p><a class="btn" href="{e(NEWSLETTER[0][1])}" target="_blank" rel="noopener">Read Newman News <span aria-hidden="true">↗</span></a></p>'
            lk, ln = "news.html#newsletter", "Newman News"
        body = page_hero(t, ['<a href="{R}notices.html">Notices</a>', NCAT_NAME[c]], long_date(d)) + f'''
<section class="section"><div class="wrap split"><article><span class="pill">{NCAT_NAME[c]}</span> <span class="meta">{long_date(d)}</span><h2 style="margin-top:14px">{e(t)}</h2>{body_txt}
<div class="btn-row"><a class="btn" href="{{R}}{lk}">{ln}</a><a class="btn ghost" href="{{R}}notices.html">All notices</a></div></article>
<aside class="card"><h3>Latest notices</h3><ul class="ann">{"".join(f'<li><div class="date"><b>{fmt_date(d2)[0]}</b><span>{fmt_date(d2)[1]}</span></div><div><a href="{{R}}news/{slug_of(u2)}.html">{e(t2)}</a></div></li>' for d2, t2, u2 in ANNOUNCEMENTS[:6] if u2 != u)}</ul></aside></div></section>'''
        layout(f"news/{sl}.html", t, body, "notices", search_text=t + " " + (txt or ""))

def _insta_page(d, sl, t, txt, c, ig, extra="", label="View the post on Instagram ↗"):
    lk, ln = NEWS_LINK.get(c, ("notices.html", "All notices"))
    body = page_hero(t, ['<a href="{R}notices.html">Notices</a>', NCAT_NAME[c]], long_date(d)) + f'''
<section class="section"><div class="wrap split"><article><span class="pill">{NCAT_NAME[c]}</span> <span class="meta">{long_date(d)}</span><h2 style="margin-top:14px">{e(t)}</h2><p>{e(txt)}</p>{extra}
<div class="btn-row"><a class="btn" href="{{R}}{lk}">{ln}</a>{f'<a class="btn ghost" href="{e(ig)}" target="_blank" rel="noopener">{label}</a>' if ig else ""}</div></article>
<aside class="card"><h3>Latest notices</h3><ul class="ann">{"".join([f'<li><div class="date"><b>{fmt_date(d2)[0]}</b><span>{fmt_date(d2)[1]}</span></div><div><a href="{{R}}{u2}">{e(t2)}</a></div></li>' for d2, c2, t2, u2, s2 in all_notices() if not s2 and u2 != f"news/{sl}.html"][:6])}</ul></aside></div></section>'''
    layout(f"news/{sl}.html", t, body, "notices", search_text=t + " " + txt)

def _notice_pictures(n):
    """Every photograph, and the first page of every PDF, attached to a notice; each opens the file itself (notice_thumbs.py)."""
    got = [(k, B.NOTICE_THUMBS[k]["m"]) for k in [n["slug"]] + sorted(k for k in B.NOTICE_FILES if isinstance(k, tuple) and k[0] == n["slug"]) if k in B.NOTICE_THUMBS]
    def fig(k, src, w, h, alt):
        half = w > 480
        return (f'<a href="{e(B.NOTICE_FILES[k][1])}" target="_blank" rel="noopener"><img src="{{R}}{src}" width="{w // 2 if half else w}" '
                f'height="{h // 2 if half else h}" alt="{alt}: {e(n["title"])}" loading="lazy" decoding="async"></a>')
    pdf = lambda k: B.NOTICE_FILES[k][0].lower().endswith(".pdf")
    if not got:
        return "", 0
    if len(got) == 1:
        k, m = got[0]
        return (f'<figure class="npost">{fig(k, *m, "The notice" if pdf(k) else "The poster")}'
                f'<figcaption>{"The full PDF opens in a new tab" if pdf(k) else "The full poster opens in a new tab"}</figcaption></figure>'), 1
    return ('<figure class="npost many"><div>' + "".join(fig(k, *m, f'{"Document" if pdf(k) else "Photograph"} {i} of {len(got)}') for i, (k, m) in enumerate(got, 1))
            + '</div><figcaption>Each opens in full in a new tab</figcaption></figure>'), len(got)

def build_csv_notices():
    for n in CSV_NOTICES:
        if n.get("page"):
            continue              # the notice of a page made in the admin: the page itself is its notice page
        deps = n.get("depts") or ([n["dept"]] if n["dept"] else [])
        dep = "<p>" + " · ".join(f'<a href="{{R}}departments/{d}.html">{e(DEPARTMENTS[d]["title"])}</a>' for d in deps) + "</p>" if deps else ""
        low = n["link"].lower()
        is_pdf, is_pic = low.endswith(".pdf"), low.endswith((".jpg", ".jpeg", ".png", ".webp"))
        lab = "Download the notice (PDF)" if is_pdf else "Open the poster ↗" if is_pic else "Full details ↗"
        pics, count = _notice_pictures(n)
        link = "" if is_pic and count > 1 else n["link"]      # several photographs: each one opens itself
        _insta_page(n["date"], n["slug"], n["title"], n["text"], n["category"], link, B.badge_for(f"news/{n['slug']}.html") + pics + dep, lab)

def build_insta_more():
    for d, sl, t, txt, c, code, s in INSTA_MORE:
        if sl in NOT_PUBLISHED:
            continue
        dep = f'<p><a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["title"])}</a></p>' if s else ""
        if code.startswith("http"):          # a source other than Instagram
            _insta_page(d, sl, t, txt, c, code, dep, SOURCE_LABEL.get(sl, "Source ↗"))
        else:
            _insta_page(d, sl, t, txt, c, IG + code + "/", dep)
    # Publications are listed on publications.html, not as notices

def build_insta_news():
    for d, sl, t, txt, c, ig in INSTA_NEWS:
        if sl == "kirf-2025-21st-rank":
            continue
        body = page_hero(t, ['<a href="{R}notices.html">Notices</a>', NCAT_NAME[c]], long_date(d)) + f'''
<section class="section"><div class="wrap split"><article><span class="pill">{NCAT_NAME[c]}</span> <span class="meta">{long_date(d)}</span><h2 style="margin-top:14px">{e(t)}</h2><p>{e(txt)}</p>
<div class="btn-row"><a class="btn" href="{{R}}notices.html#achievements">All achievements</a><a class="btn ghost" href="{ig}" target="_blank" rel="noopener">View the post on Instagram ↗</a></div></article>
<aside class="card"><h3>Latest notices</h3><ul class="ann">{"".join(f'<li><div class="date"><b>{fmt_date(d2)[0]}</b><span>{fmt_date(d2)[1]}</span></div><div><a href="{{R}}news/{slug_of(u2)}.html">{e(t2)}</a></div></li>' for d2, t2, u2 in ANNOUNCEMENTS[:6])}</ul></aside></div></section>'''
        layout(f"news/{sl}.html", t, body, "notices", search_text=t + " " + txt)

def build_news():
    allitems = sorted([(d, t, u, NCAT_NAME[c]) for d, c, t, u, smp in all_notices() if not smp and u.startswith(("news/", "pages/"))], reverse=True)
    items = "".join(f'<li><div class="date"><b>{fmt_date(d)[0]}</b><span>{fmt_date(d)[1]}</span></div><div><a href="{{R}}{h}">{e(t)}</a> <span class="pill grey">{c}</span></div></li>' for d, t, h, c in allitems)
    body = page_hero("News and events", ["News"], "Announcements, newest first.") + f'''
<section class="section"><div class="wrap split"><div class="card"><h2 class="vh">Latest news</h2><ul class="ann">{items}</ul></div>
<div><h2 class="vh">More</h2><div class="card"><h3>All notices in one place</h3><p class="meta">Admission notices, exam notifications, time tables, results and tenders are collected on the Notices page, with filters and search.</p><a class="btn" href="{{R}}notices.html">Open Notices</a></div>
<div class="card" style="margin-top:16px"><h3>Follow us</h3><p class="meta">Campus news as it happens.</p><ul class="ticks" style="margin:0"><li><a href="{COLLEGE["facebook"]}" target="_blank" rel="noopener">Facebook</a></li><li><a href="{COLLEGE["instagram"]}" target="_blank" rel="noopener">Instagram (@newmancollegeofficial)</a></li><li><a href="{COLLEGE["youtube"]}" target="_blank" rel="noopener">YouTube</a></li></ul></div><div class="card" style="margin-top:16px"><h3>Gallery</h3><p class="meta">Campus and event photographs.</p><a class="btn ghost" href="{{R}}gallery.html">View gallery</a></div></div></div></section>
<section class="section soft" id="newsletter"><div class="wrap"><div class="update"><b>Newman News</b><span>The college e-newsletter, with news of the departments, achievements and events. Latest issue: {e(NEWSLETTER[0][0])}.</span><a class="btn" href="{e(NEWSLETTER[0][1])}" target="_blank" rel="noopener" style="margin-left:auto">Read Newman News <span aria-hidden="true">↗</span></a></div>
{('<ul class="ticks" style="margin-top:14px">' + "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(m)} issue</a></li>' for m, u in NEWSLETTER[1:]) + "</ul>") if len(NEWSLETTER) > 1 else ""}</div></section>'''
    layout("news.html", "News and events", body, "campus", search_text="News and events Newman News e-newsletter newsletter")

# ---------------------------------------------------------------- facilities
FAC_ICON = {"learning": "▤", "sports": "◎", "green": "❦", "student-life": "⌂", "culture": "✦", "amenities": "☕"}
def build_facilities():
    panels = ""
    for k, t, items in FAC_GROUPS:
        cards = ""
        for name, det, link in items:
            body = ("<ul>" + "".join(f"<li>{e(x)}</li>" for x in det) + "</ul>") if det else ""
            if not det:
                body += todo("Details of this facility.")
            elif name == "Hostel for girls":
                body += todo("Number of places, fees and the application form.")
            more = f'<a class="more" href="{{R}}{link}">More details</a>' if link else ""
            ph = FAC_PHOTOS.get(name)
            pic = f'<figure class="fac-ph"><img src="{{R}}assets/photos/{ph[0]}" alt="{e(ph[1])}" loading="lazy" data-zoom data-full="{{R}}assets/photos/{ph[0]}" role="button" tabindex="0"></figure>' if ph else ""
            cards += f'<div class="fac-card">{pic}<h3><i>{FAC_ICON[k]}</i>{e(name)}</h3>{body}{more}</div>'
        panels += f'<div class="panel" id="{k}"><div class="sec-head"><div><div class="eyebrow">Facilities</div><h2>{e(t)}</h2></div></div><div class="grid g3">{cards}</div></div>'
    glance = [("26 acres", "Campus"), ("50,431", "Library books"), ("150+", "Computers"), ("4", "Air-conditioned halls"), ("16", "DLP projectors"), ("4 acres", "Sports ground")]
    gl = "".join(f"<div class='stat'><b>{v}</b><span>{k}</span></div>" for v, k in glance)
    body = page_hero("Facilities", ['<a href="{R}campus-life.html">Campus Life</a>', "Facilities"], "Everything on the 26-acre campus, grouped so it is easy to find: learning and research, sports, green campus, student support, culture and everyday amenities.",
                     "", ["6 groups", f"{sum(len(i) for k, t, i in FAC_GROUPS)} facilities"]) + f'''
<section class="section" style="padding-bottom:30px"><div class="wrap"><div class="stats" style="grid-template-columns:repeat(6,1fr)">{gl}</div></div></section>
{tabbar([(k, t) for k, t, i in FAC_GROUPS])}
<section class="section"><div class="wrap">{panels}
</div></section>
<section class="section soft" id="rusa"><div class="wrap split"><div><div class="eyebrow">Funding</div><h2>RUSA infrastructure grant</h2><p>{e(RUSA["about"])}</p>
<ul class="ticks">{"".join(f'<li><b>{e(k)}:</b> {e(v)}</li>' for k, v in RUSA["facts"])}</ul></div>
<div><h3>What the grant built</h3>{ticks(RUSA["works"])}<h3 style="margin-top:20px">BSc laboratories renovated</h3><ul class="ticks">{"".join(f'<li><a href="{{R}}{u}">{e(n)}</a></li>' for n, u in RUSA["labs"])}</ul></div></div></section>'''
    st = ("Facilities " + " ".join(n + " " + " ".join(d) for k, t, it in FAC_GROUPS for n, d, l in it)
          + " RUSA Rashtriya Uchchatar Shiksha Abhiyan infrastructure grant " + RUSA["about"] + " " + " ".join(RUSA["works"]))
    layout("facilities.html", "Facilities", body, "campus", search_text=st)

# ---------------------------------------------------------------- publications
_PUBS_CACHE = []
def collect_pubs():
    """Every publication on the site, once, each in the one format (profile_format.py): the teachers' profiles,
    the department lists and the college's posts. The department pages and the Publications page both use it."""
    if _PUBS_CACHE: return _PUBS_CACHE
    seen = {}; out = []
    def add(x, s, via, slug=None):
        t = x[1]
        doi = (B.PUB_DOI.get((slug, B._tkey(t))) if slug else None) or B.DOI_BY_TITLE.get(B._tkey(t))
        pub = PF.normalize_pub(tuple(x), doi)
        if not pub: return                       # listed twice under another title
        key = re.sub(r"[^a-z0-9]", "", pub["title"].lower())[:70]
        if not key or key in seen: return
        seen[key] = 1
        si, sname, _ = school_of(s)
        yr = re.search(r"(19|20)\d\d", str(pub["year"] or ""))
        pub["year"] = yr.group(0) if yr else ""
        out.append({**pub, "dept": s, "school": SCHOOLS_FULL[si][0], "via": via, "type": PF.pub_kind(pub)})
    for s in ORDER:
        for f in DEPARTMENTS[s]["faculty"]:
            sl = fac_slug(f["name"])
            for x in FPROF.get(sl, {}).get("pubs", []):   # a database entry also carries the volume as a fifth value
                add(x, s, (f["name"], sl), sl)
        for x in (DEPARTMENTS[s].get("publications") or []):
            add(x, s, None)
    for a, t, v, y, s, code, names, dd in INSTA_PUBS:
        if t in B.SUPERSEDED: continue          # replaced by the same work's OpenAlex record
        add((a, t, v, y), s, None)
    for x, s, doi in db_content.dept_publications():   # entered in the admin without a teacher
        if s in DEPARTMENTS:
            if doi: B.DOI_BY_TITLE[B._tkey(x[1])] = doi
            add(x, s, None)
    _PUBS_CACHE.extend(sorted(out, key=lambda p: (p["year"] or "0000"), reverse=True))
    return _PUBS_CACHE

def build_publications():
    pubs = [p for p in collect_pubs() if not B.before_joining(p)]   # as on the department pages: a teacher's Newman years only
    rows = ""
    for p in pubs:
        # the authors only (college, 15 December 2026): no "From the profile of …" line under them
        auth = e(p["authors"]) if p["authors"] else e(p["via"][0]) if p["via"] else "—"
        via = ""
        title = f'<a href="https://doi.org/{e(p["doi"])}" target="_blank" rel="noopener">{e(p["title"])}</a>' if p.get("doi") else e(p["title"])
        venue = e(p["venue"]) + (f', Vol. {e(p["volume"])}' if p.get("volume") else "")
        rows += (f'<tr data-school="{p["school"]}" data-dept="{p["dept"]}" data-type="{p["type"]}" data-year="{p["year"]}"><td class="sn"></td><td class="t"><i>{title}</i></td>'
                 f'<td>{auth}{via}</td><td><a href="{{R}}departments/{p["dept"]}.html">{e(DEPARTMENTS[p["dept"]]["name"])}</a></td><td>{venue or "—"}</td>'
                 f'<td>{p["type"] or "—"}</td><td>{p["year"] or "—"}</td></tr>')
    cnt = {}
    for p in pubs: cnt[p["school"]] = cnt.get(p["school"], 0) + 1
    tabs = f'<button type="button" data-ftab="" class="on">All schools<small>{len(pubs)}</small></button>' + "".join(
        f'<button type="button" id="{sl}" data-ftab="{sl}">{e(name)}<small>{cnt.get(sl, 0)}</small></button>' for sl, name, short, d, i in SCHOOLS_FULL)
    dopts = "".join(f'<option value="{s}" data-school="{SCHOOLS_FULL[school_of(s)[0]][0]}">{e(DEPARTMENTS[s]["name"])}</option>' for s in ORDER)
    years = sorted({p["year"] for p in pubs if p["year"]})
    byschool = "".join(f'<div class="stat"><b>{cnt.get(sl, 0)}</b><span>{e(short)}</span></div>' for sl, name, short, d, i in SCHOOLS_FULL)
    body = page_hero("Publications", ['<a href="{R}research.html">Research</a>', "Publications"], "Journal articles, conference papers and book chapters by Newman teachers and research scholars from their years at the college, arranged by school. Earlier work of a teacher is on the teacher's profile. Choose a year on the chart or a topic, sort any column, search, or filter by department and type.", "",
                     [f"{len(pubs)} publications", f"{years[0]}–{years[-1]}" if years else ""]) + f'''
<section class="section" style="padding-bottom:20px"><div class="wrap"><div class="stats" style="grid-template-columns:repeat(6,1fr)">{byschool}</div></div></section>
<section class="section" style="padding-top:20px"><div class="wrap ftable" data-tabattr="school">
{X.research_explorer(pubs)}
<div class="ftabs" role="group" aria-label="Filter by school">{tabs}</div>
<div class="tools"><input type="search" data-q placeholder="Search title, author or journal" aria-label="Search publications">
<select data-f="dept" aria-label="Department"><option value="">All departments</option>{dopts}</select>
<select data-f="type" aria-label="Type"><option value="">All types</option><option>Journal</option><option>Conference</option><option>Book or chapter</option></select>
<select data-f="year" aria-label="Year"><option value="">All years</option>{"".join(f"<option>{y}</option>" for y in reversed(years))}</select>
<button class="btn ghost" type="button" data-csv="newman-publications">Download CSV</button><span class="cnt"><b data-count>0</b> shown</span></div>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th style="width:56px">No.</th><th data-sort>Title</th><th data-sort>Authors</th><th data-sort>Department</th><th data-sort>Journal or conference</th><th data-sort>Type</th><th data-sort data-num>Year</th></tr></thead>
<tbody>{rows}<tr class="empty"><td colspan="7">No publications listed for this selection yet. Teachers can add theirs through their profile.</td></tr></tbody></table></div>
<p class="note" style="margin-top:12px">Compiled from teacher profiles and department pages: {len(pubs)} distinct publications. Profiles list about 265 publications in total but show only a selection, and many teachers list none, so this table is a starting point. In the live site each teacher and research scholar would add publications from their profile, with DOI links.</p>
</div></section>
{X.explorer_script()}'''
    st = "Publications research papers journal conference " + " ".join(p["title"] + " " + p["venue"] for p in pubs)
    layout("publications.html", "Publications", body, "research", search_text=st)

# ---------------------------------------------------------------- examinations (Nirmala College model)
EXAM_MENU = [("examinations.html", "CoE office"), ("exam-notifications.html", "Exam notifications"), ("exam-calendar.html", "Exam calendar"),
             ("timetables.html", "Time tables"), ("exam-fees.html", "Examination fees"), ("exam-applications.html", "Applications and forms"),
             ("examinations.html#results", "Results"), ("exam-faq.html", "FAQ and regulations"), ("internal-evaluation.html", "Internal evaluation")]
CURRENT = ('<div class="auto-banner"><div class="ic">i</div><div><strong>Now and after autonomy.</strong> Today MG University conducts the end-semester examinations and publishes results, '
           'and the college conducts internal assessment. Once autonomous, the college sets papers, conducts examinations, publishes results and issues grade cards through its own '
           'Office of the Controller of Examinations, with the degree awarded by the University. This section is laid out as that office would publish it, following Nirmala College (Autonomous), Muvattupuzha.</div></div>')

def exam_page(url, title, sub, content, search_text=None):
    links = "".join(f'<a href="{{R}}{u}"{" class=on" if u == url else ""}{(" data-tab=results" if u.endswith("#results") else " data-tab=office" if u == url else "") if url == "examinations.html" else ""}>{e(t)}<span aria-hidden="true">›</span></a>' for u, t in EXAM_MENU)
    crumbs = ["Examinations"] if url == "examinations.html" else ['<a href="{R}examinations.html">Examinations</a>', title]
    body = page_hero(title, crumbs, sub, "", ["Office of the Controller of Examinations"]) + f'''
<section class="section"><div class="wrap exam-layout"><aside class="side-menu" aria-label="Examination pages"><h2 class="bh">Examination</h2>{links}</aside><div>{content}</div></div></section>'''
    layout(url, title, body, "exams", search_text=search_text)

def build_exams():
    cards = "".join(f'<a class="card link" href="{{R}}{u}"><h3>{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p></a>' for u, t, x in [
        ("exam-notifications.html", "Exam notifications", "Registration, schedules and instructions for every examination."),
        ("exam-calendar.html", "Exam calendar", "Internal tests, end-semester examinations and result dates for the year."),
        ("timetables.html", "Time tables", "Programme-wise and semester-wise time tables."),
        ("exam-fees.html", "Examination fees", "Fees for theory, practicals, revaluation and certificates."),
        ("exam-applications.html", "Applications and forms", "Revaluation, scrutiny, certificates and verification."),
        ("examinations.html#results", "Results", "Result notifications, rank holders and result analysis.")])
    roles = mem([("Controller of Examinations", "To be appointed"), ("Deputy Controller of Examinations", "To be appointed"), ("Assistant Controller of Examinations", "To be appointed"),
                 ("System administrator", "To be appointed"), ("Office assistants", "To be appointed")])
    svc = "".join(f"<li><strong>{e(a)}:</strong> {e(b)}</li>" for a, b in INTERNAL_EVAL["services"])
    xo = B.BODIES.get("examination-office")
    if xo:     # the examination office as kept in the admin (Boards & bodies): its people, positions and contact details
        about = [p.strip() for p in re.split(r"\n\s*\n", str(xo.get("about") or "")) if p.strip()]
        rows = [B.body_member_cells(m, "To be appointed") for m in xo.get("members") or []]
        people = ('<div class="tbl-wrap"><table class="tbl bos-tbl"><thead><tr><th>Position</th><th>Name</th><th>Designation</th></tr></thead><tbody>'
                  + "".join(f'<tr class="{"ext" if "appointed" in n else ""}"><td>{c}</td><td>{n}</td><td>{dz if "appointed" not in n else ""}</td></tr>' for c, n, dz in rows)
                  + "</tbody></table></div>") if rows else ""
        office = (f'<h2 style="margin-top:34px">{e(xo["title"])}</h2>' + "".join(f"<p>{e(p)}</p>" for p in about)
                  + (f'<p class="meta">Term: {e(xo["term"].strip())}</p>' if str(xo.get("term") or "").strip() else "") + people
                  + f'<h3 style="margin-top:26px">Services of the examination office</h3><ul class="ticks">{svc}</ul>')
    else:
        office = f'''
<h2 style="margin-top:34px">The examination office today</h2>
<p><strong>Chief Superintendent of Examinations:</strong> {plink("Dr. Xavier Kurian P.")}</p>
<ul class="ticks">{svc}</ul>
<h2 style="margin-top:34px">Office of the Controller of Examinations <span class="tag-p gold">Autonomy</span></h2>
<p>The office structure used at Nirmala College (Autonomous), Muvattupuzha. Names and contacts would be listed here once appointed.</p>{roles}'''
    content = CURRENT + office + f'''
<h3 style="margin-top:26px">What the office does under autonomy</h3>
{ticks(["Publishes the examination calendar with the academic calendar", "Issues exam notifications, registration windows and fee schedules", "Arranges question papers, examination centres, invigilation and valuation camps",
        "Publishes results, revaluation results and grade cards", "Issues provisional, consolidated and degree certificates with the University, and verifies certificates for employers", "Uploads results to DigiLocker and the Academic Bank of Credits"])}
<h2 style="margin-top:34px">Examination services</h2><div class="grid g3">{cards}</div>
{"" if xo else '<div style="margin-top:22px">' + todo("Office hours, phone number and an institutional e-mail address for the examination office (for example exam@newmancollege.ac.in).") + "</div>"}'''
    content = (f'<div class="tabbar inline"><a href="#office" data-tab="office">Examination office</a><a href="#results" data-tab="results">Results</a></div>'
               f'<div class="panel" id="office">{content}</div><div class="panel" id="results">{results_content()}</div>')
    exam_page("examinations.html", "Examinations", "The Office of the Controller of Examinations: notifications, calendar, time tables, fees, forms and results in one place.", content,
              "Examinations Controller of Examinations CoE office exam office Chief Superintendent of Examinations Xavier Kurian results result notification revaluation rank holders result analysis grade card")

def _exam_file(x):
    """The file of an exam item from the admin: its PDF, else its page on the site."""
    if x["file"]:
        return f'<a href="{e(x["file"])}" target="_blank" rel="noopener">PDF</a>'
    return f'<a href="{{R}}{x["page"]}">Open</a>' if x["page"] else '<span class="meta">—</span>'


def _lvl_attr(lvl):
    return "UG|PG" if lvl == "UG and PG" else lvl


def build_exam_notifications():
    rows = ""
    extra = [] if PRODUCTION else [("2027-02-10", "exams", "Exam notification: Semester II MGU-UGP (Honours) regular examination, April 2027", ""),
                                   ("2027-02-12", "exams", "Exam notification: Semester IV UG regular, supplementary and improvement examinations, April 2027", ""),
                                   ("2027-02-15", "exams", "Exam notification: Semester II and IV PG examinations, April 2027", "")]
    for d, c, t, u in [x for x in SAMPLES if x[1] == "exams"] + extra:
        lvl = "PG" if " PG " in t else "UG"
        typ = "Regular and supplementary" if "supplementary" in t else "Regular"
        dd, mm = fmt_date(d)
        rows += f'<tr data-level="{lvl}" data-kind="{typ}" data-d="{d}"><td class="sn"></td><td style="white-space:nowrap">{dd} {mm}</td><td>{e(t)}{SAMPLE()}</td><td>{lvl}</td><td>{typ}</td><td><span class="meta">PDF to be uploaded</span></td></tr>'
    real = ""
    for x in db_content.exam_items("exam"):          # added in the admin (kind: Exam notification)
        dd, mm = fmt_date(x["date"])
        typ = x["type"] or ("Supplementary" if "supplementary" in x["title"].lower() else "")
        real += f'<tr data-level="{_lvl_attr(x["level"])}" data-kind="{e(typ)}" data-d="{x["date"]}"><td class="sn"></td><td style="white-space:nowrap">{dd} {mm}</td><td>{e(x["title"])}</td><td>{e(x["level"])}</td><td>{e(typ) or "—"}</td><td>{_exam_file(x)}</td></tr>'
    rows = real + rows
    content = CURRENT + f'''
<h2 style="margin-top:30px">Exam notifications</h2>
<div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search notifications" aria-label="Search notifications">
<select data-f="level" aria-label="Level"><option value="">UG and PG</option><option>UG</option><option>PG</option></select>
<select data-f="kind" aria-label="Type"><option value="">All types</option><option>Regular</option><option>Regular and supplementary</option><option>Supplementary</option><option>Improvement</option></select><span class="cnt"><b data-count>0</b> shown</span></div>
{LEGEND}<div class="tbl-wrap"><table class="tbl"><thead><tr><th>No.</th><th data-sort data-date>Date</th><th data-sort>Notification</th><th data-sort>Level</th><th data-sort>Type</th><th>File</th></tr></thead><tbody>{rows}<tr class="empty" data-none="No examination notifications have been published yet. They will appear here as soon as the examination office issues them."><td colspan="6">No notifications match.</td></tr></tbody></table></div></div>
<h3 style="margin-top:28px">University examinations now</h3><p>Until autonomy, notifications for end-semester examinations are issued by MG University. The examination office tells students the registration deadlines and procedure.</p>
<p><a class="btn ghost" href="https://www.mgu.ac.in/" target="_blank" rel="noopener">MG University website ↗</a></p>'''
    exam_page("exam-notifications.html", "Exam notifications", "Notifications for every examination, with registration dates and fees, newest first.", content, "exam notifications registration examination notification semester")

def build_exam_calendar():
    ev = ["Classes begin", "First internal test", "Second internal test", "Last date for examination registration", "End-semester theory examinations begin", "Practical examinations", "Publication of results", "Last date for revaluation applications"]
    rows = "".join(f'<tr><td>{e(x)}</td><td class="meta">To be fixed</td><td class="meta">To be fixed</td></tr>' for x in ev)
    cal = docs([(f"Handbook & Calendar {y}", u) for y, u in ACADEMIC_CALENDARS[:2]])
    from data_pages import EXAM_DOCS, EXAM_DOCS_YEAR
    def doc_card(kind, title, url):
        act = (f'<a class="btn" href="{e(url)}" target="_blank" rel="noopener">Download (PDF)</a>' if url
               else '<span class="todo-inline">To be uploaded</span>')
        return f'<div class="card"><span class="pill{" gold" if kind == "External" else ""}">{e(kind)}</span><h3 style="margin-top:10px">{e(title)}</h3><p style="margin:0">{act}</p></div>'
    exdocs = "".join(doc_card(*x) for x in EXAM_DOCS)
    content = f'''<h2>Calendars and timetables, {EXAM_DOCS_YEAR}</h2><p>Calendars and timetables of the internal examinations (conducted by the college) and the external examinations (conducted by MG University).</p>
<div class="grid g2" style="margin:16px 0 34px">{exdocs}</div>
<h2>Examination calendar 2027–28</h2><p>The calendar is fixed with the academic calendar and approved by the Academic Council, so students know every examination date at the start of the year.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Event</th><th>Odd semesters (I, III, V, VII)</th><th>Even semesters (II, IV, VI, VIII)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:10px">Dates to be added when the calendar is approved.</p>
<h3 style="margin-top:28px">Earlier calendars</h3>{cal}
<p><a href="{{R}}academics.html#calendar">All academic calendars</a></p>'''
    exam_page("exam-calendar.html", "Exam calendar", "Internal tests, end-semester examinations, practicals and results for the year.", content, "exam calendar examination calendar internal test dates")

def build_timetables():
    rows = ""
    for prog, sem, ex, sess in ([] if PRODUCTION else [("MGU-UGP (Honours), all programmes", "I", "November 2027", "Forenoon"), ("UG (BA, BSc, BCom)", "III", "November 2027", "Forenoon"),
                                ("MSc Mathematics, Physics, Chemistry", "I and III", "November 2027", "Afternoon"), ("MA English, MA Economics", "I and III", "November 2027", "Afternoon"),
                                ("MCom Finance and Taxation", "I and III", "November 2027", "Afternoon"), ("Practical examinations, science programmes", "I", "December 2027", "As scheduled")]):
        lvl = "PG" if prog.startswith("M") and not prog.startswith("MGU") else "UG"
        rows += f'<tr data-level="{lvl}"><td class="sn"></td><td>{e(prog)}{SAMPLE()}</td><td>{sem}</td><td>{ex}</td><td>{sess}</td><td><span class="meta">PDF to be uploaded</span></td></tr>'
    real = ""
    for x in db_content.exam_items("timetable"):     # added in the admin (kind: Time table)
        dd, mm = fmt_date(x["date"])
        real += (f'<tr data-level="{_lvl_attr(x["level"])}" data-d="{x["date"]}"><td class="sn"></td><td>{e(x["title"])}'
                 + (f'<br><span class="meta">{e(x["programme"])}</span>' if x["programme"] else "")
                 + f'</td><td>{e(x["semester"]) or "—"}</td><td style="white-space:nowrap">{dd} {mm}</td><td>{e(x["session"]) or "—"}</td><td>{_exam_file(x)}</td></tr>')
    rows = real + rows
    content = f'''<h2>Time tables</h2><div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search time tables" aria-label="Search time tables">
<select data-f="level" aria-label="Level"><option value="">UG and PG</option><option>UG</option><option>PG</option></select><span class="cnt"><b data-count>0</b> shown</span></div>
{LEGEND}<div class="tbl-wrap"><table class="tbl"><thead><tr><th>No.</th><th data-sort>Time table</th><th>Semester</th><th data-sort data-date>Published</th><th>Session</th><th>File</th></tr></thead><tbody>{rows}<tr class="empty" data-none="No examination time tables have been published yet."><td colspan="6">No time tables match.</td></tr></tbody></table></div></div>
<p class="note" style="margin-top:12px">Each time table would be published as text (readable on phones) with a PDF for printing, and seating plans shown before each examination.</p>'''
    exam_page("timetables.html", "Time tables", "Examination time tables by programme and semester.", content, "time table timetable examination schedule")

def build_exam_fees():
    items = ["Application fee", "Theory paper (regular)", "Theory paper (supplementary or improvement)", "Practical examination (per paper)", "Revaluation (per paper)", "Scrutiny (per paper)",
             "Photocopy of answer script", "Provisional certificate", "Consolidated grade card", "Duplicate grade card", "Transcript", "Migration certificate", "Certificate verification"]
    rows = "".join(f'<tr><td>{e(x)}</td><td class="meta">To be fixed</td><td class="meta">To be fixed</td></tr>' for x in items)
    content = f'''<h2>Examination fees</h2><p>Fees are fixed by the Governing Body on the recommendation of the Finance Committee and paid online.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Item</th><th>UG (₹)</th><th>PG (₹)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:10px">Amounts to be added. Until autonomy, examination fees are those notified by MG University.</p>
<p style="margin-top:18px"><a class="btn" href="{COLLEGE["fee_portal"]}" target="_blank" rel="noopener">Pay fees online ↗</a></p>'''
    exam_page("exam-fees.html", "Examination fees", "Fees for examinations, revaluation and certificates.", content, "examination fees exam fee revaluation fee certificate fee payment")

def build_exam_applications():
    forms = [("Revaluation", "Apply within the notified period after results are published."), ("Scrutiny", "A check that every answer has been valued and totalled correctly."),
             ("Photocopy of answer script", "A copy of the valued answer script, before applying for revaluation."), ("Supplementary or improvement registration", "Register to rewrite a paper or improve a grade."),
             ("Provisional certificate", "Issued after the final semester results."), ("Consolidated grade card", "All semesters on one grade card."),
             ("Duplicate grade card", "If the original is lost or damaged, with an affidavit."), ("Transcript", "Certified record of courses and grades for higher studies abroad."),
             ("Migration certificate", "For moving to another university."), ("Certificate verification", "For employers and universities to confirm a grade card or degree."),
             ("Correction of name or date of birth", "With supporting documents.")]
    cards = "".join(f'<div class="fac-card"><h3><i>✎</i>{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p><p style="margin:0;font-size:.88rem"><span class="pill grey">Form: to be uploaded</span> <a href="{{R}}exam-fees.html">Fee</a></p></div>' for t, x in forms)
    content = f'''<h2>Applications and forms</h2><p>Every examination form in one place, with the fee and how to apply. Under autonomy most of these would be online through the examination portal. <span class="tag-p gold">Proposed</span></p>
<div class="grid g2" style="margin-top:18px">{cards}</div>'''
    exam_page("exam-applications.html", "Applications and forms", "Revaluation, scrutiny, certificates, transcripts and verification.", content, "applications forms revaluation scrutiny photocopy transcript migration certificate verification duplicate grade card")

def results_content():
    rows = ""
    for x in db_content.exam_items("result"):        # added in the admin (kind: Result)
        dd, mm = fmt_date(x["date"])
        rows += f'<tr data-d="{x["date"]}"><td class="sn"></td><td style="white-space:nowrap">{dd} {mm}</td><td>{e(x["title"])}</td><td>{_exam_file(x)}</td></tr>'
    for d, c, t, u in [x for x in SAMPLES if x[1] == "results"]:
        dd, mm = fmt_date(d)
        rows += f'<tr data-d="{d}"><td class="sn"></td><td style="white-space:nowrap">{dd} {mm}</td><td>{e(t)}{SAMPLE()}</td><td><span class="meta">PDF to be uploaded</span></td></tr>'
    ranks = "".join(f'<li><a href="{{R}}news/{slug_of(u)}.html">{e(t)}</a> <span class="meta">{long_date(d)}</span></li>' for d, t, u in ANNOUNCEMENTS if "rank holder" in t.lower())
    result_form = (todo("The online results service. Until it is connected, results of University examinations are published on the MG University website.") if PRODUCTION else f'''<form class="card demo-form" data-demo aria-describedby="demo-note"><label>Register number<input type="text" name="reg" placeholder="e.g. NC27UG0001" autocomplete="off"></label>
<label>Programme<select name="prog"><option>MGU-UGP (Honours)</option><option>UG</option><option>PG</option></select></label>
<label>Semester<select name="sem">{"".join(f"<option>{s}</option>" for s in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"])}</select></label>
<button class="btn" type="submit">View result</button></form>
<div class="todo demo-msg" id="demo-note" data-demo-msg><b>Demonstration only.</b> The results portal would be connected here after autonomy. Nothing you type is sent anywhere.</div>''')
    content = f'''
<h2 style="margin-top:6px">Check your result</h2>
{result_form}
<h2 style="margin-top:34px">Result notifications</h2>
<div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search results" aria-label="Search result notifications"><span class="cnt"><b data-count>0</b> shown</span></div>{LEGEND}
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>No.</th><th data-sort data-date>Date</th><th data-sort>Result</th><th>File</th></tr></thead><tbody>{rows}<tr class="empty" data-none="No result notifications have been published yet."><td colspan="4">No results match.</td></tr></tbody></table></div></div>
<h2 style="margin-top:34px" id="ranks">University rank holders</h2><p>{sum(1 for r in RANK_HOLDERS if r[0] == "UG")} undergraduate and {sum(1 for r in RANK_HOLDERS if r[0] == "PG")} postgraduate rank holders in MG University examinations since 2020, including {sum(1 for r in RANK_HOLDERS if r[1] == "2026")} in 2026. <a href="{{R}}rank-holders.html">See all rank holders</a></p>
<h2 style="margin-top:34px" id="analysis">Result analysis</h2>{todo("Programme-wise pass percentages for each year (appeared, passed, distinction).")}
<p style="margin-top:14px">Results of MG University examinations are published on the University website. <a href="https://www.mgu.ac.in/" target="_blank" rel="noopener">MG University ↗</a></p>'''
    return content

def build_exam_faq():
    ie = INTERNAL_EVAL
    qas = [("Who conducts the examinations now?", "<p>MG University conducts the end-semester examinations and publishes results. The college conducts internal assessment: attendance, assignments and two internal examinations for theory courses; attendance, records and performance for practicals.</p>"),
           ("What changes when the college becomes autonomous?", "<p>The college sets question papers, conducts examinations, values answer scripts, publishes results and issues grade cards through its Office of the Controller of Examinations. The degree is still awarded by MG University.</p>"),
           ("Where can I see my internal marks?", "<p>After each internal examination the valued scripts are returned in class. Before the end-semester examinations each department displays the A form (course-wise marks) and B form (semester totals) and shares them with students.</p>"),
           ("How do I raise a complaint about internal marks?", "<p>Through a three-tier system: first your teacher, mentor or Head of Department; then the Principal and the Exam Office; and finally the University. <a href=\"{R}internal-evaluation.html#grievance\">Details</a></p>"),
           ("How do I register for the end-semester examination?", "<p>The examination office announces the deadlines and procedure for each examination. <a href=\"{R}exam-notifications.html\">Exam notifications</a></p>"),
           ("Is there support for students with disabilities?", "<p>Yes. The examination office arranges support for students with disabilities or health problems.</p>")]
    content = f'''<h2>Frequently asked questions</h2>{acc(qas)}
<h2 style="margin-top:34px" id="regulations">Regulations</h2>
<p>Programmes follow the regulations of MG University, including the MGU-UGP (Honours) regulations for undergraduate programmes from 2024. Under autonomy the college publishes its own examination manual and regulations, approved by the Academic Council.</p>
{todo("Links to the MGU-UGP and PG regulations, and the college examination manual with rules on malpractice.")}
<p style="margin-top:14px"><a class="btn ghost" href="https://www.mgu.ac.in/" target="_blank" rel="noopener">MG University website ↗</a></p>'''
    exam_page("exam-faq.html", "FAQ and regulations", "Answers to common questions about examinations, and the regulations that apply.", content, "FAQ examination questions regulations MGU regulations exam manual malpractice")

def build_internal_evaluation():
    ie = INTERNAL_EVAL
    gr = "".join(f'<div class="g"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in ie["grievance"])
    content = f'''<h2>Continuous evaluation</h2><h3>Scope</h3>{ticks(ie["scope"])}<h3 style="margin-top:20px">Method</h3>{ticks(ie["method"])}
<h2 style="margin-top:30px">How internal examinations are run</h2>{ticks(ie["process"])}
<h2 style="margin-top:30px">Services of the examination office</h2><ul class="ticks">{"".join(f"<li><strong>{e(a)}:</strong> {e(b)}</li>" for a, b in ie["services"])}</ul>
<h2 style="margin-top:30px" id="grievance">Grievances about evaluation</h2><p>Students can raise concerns with tutors and mentors, Heads of Departments, the Principal's office, complaint boxes on campus, or the grievance option in the college software.</p><div class="mem">{gr}</div>
<h2 style="margin-top:30px">Outcome-based education</h2>{ticks(ie["obe"])}{B.policy_ref("Outcome Based Education (OBE) Policy", "Assessment and Evaluation Policy")}
<p style="margin-top:20px">Internal examination calendars and timetables: <a href="{{R}}exam-calendar.html">Exam calendar</a></p>'''
    exam_page("internal-evaluation.html", "Internal evaluation", "How the college assesses students continuously: components, process, grievances and outcome-based education.", content,
              "internal evaluation internal assessment continuous evaluation A form B form grievance OBE")

# ---------------------------------------------------------------- admissions (Nirmala College model)
def build_admissions():
    def plist(items, href=lambda s: f"departments/{s}.html"):
        # programme name only; self-financing programmes carry a tag
        return '<ul class="ticks prog-list">' + "".join(f'<li><a href="{{R}}{href(s)}">{e(n)}</a>{" <span class=\"pill grey sf\">Self-financing</span>" if sf else ""}</li>' for n, s, sf in items) + "</ul>"
    ptabs = [("ug", "UG Honours", plist(sorted(UG, key=lambda x: (x[2], x[0])))),
             ("pg", "PG", plist([(n, s, False) for n, s in PG])), ("phd", "PhD", plist([(f"PhD in {n}", s, False) for n, s, y in PHD], lambda s: f"departments/{s}.html#research"))]
    sub_btns = "".join(f'<button type="button">{e(t)}</button>' for k, t, h in ptabs)
    sub_box = "".join(f'<div class="sub">{h}</div>' for k, t, h in ptabs)
    steps = ["Go to cap.mgu.ac.in and choose “Create account”.", "Fill in the basic personal details carefully.", "Register with one mobile number and one e-mail address; the application number and password are sent to that mobile.",
             "Set a password for all later steps, and keep it private.", "Note the six-digit application number (starting with 2); you need it at every stage.",
             "Fill in personal details, qualifications and up to 40 options in order of preference; choose Newman College as the college. For specialisation, enter NIL except for Commerce.",
             "Check the details and pay the application fee online (debit card, credit card or internet banking; Akshaya centres can pay for you).", "After payment you return to the application.",
             "Upload digital copies of the supporting documents.", "Print at least two copies of the confirmation page and keep them."]
    quotas = [("Sports or cultural quota", ["Submit the merit application first.", "Choose the sports or cultural option, the item and the category.", "Upload the certificate, register options and submit."]),
              ("Persons with disabilities", ["Submit the merit application first.", "Choose the PD option and the category of disability.", "Upload the disability certificate, register options and submit."]),
              ("Community merit quota", ["Submit the merit application first.", "Choose your community and upload the community certificate from the revenue authority.", "Register options and submit. Community merit seats are available only in aided colleges."]),
              ("Management and self-financing seats", ["Apply through the college application portal.", "Separate from the MGU-CAP merit application.", "Details of eligibility and fees to be published with the prospectus."])]
    qcards = "".join(f'<div class="fac-card"><h3><i>◆</i>{e(t)}</h3><ol style="margin:0;padding-left:18px">{"".join(f"<li>{e(x)}</li>" for x in st)}</ol></div>' for t, st in quotas)
    adm_notices = "".join(f'<li><div class="date"><b>{fmt_date(d)[0]}</b><span>{fmt_date(d)[1]}</span></div><div><a href="{{R}}news/{slug_of(u)}.html">{e(t)}</a></div></li>' for d, t, u in ANNOUNCEMENTS if "admission" in t.lower())
    cats = [("UG", "Undergraduate Honours", "BA, BSc and BCom (Honours), 3–4 years, under MGU-UGP, through the MGU Centralised Allotment Process.", [("Apply on MGU-CAP", COLLEGE["mgu_cap"]), ("College portal", COLLEGE["admission_portal"])]),
            ("PG", "Postgraduate", "MSc, MA and MCom programmes through the MGU PG Centralised Allotment Process.", [("Apply on MGU-CAP", COLLEGE["mgu_cap"]), ("College portal", COLLEGE["admission_portal"])]),
            ("PhD", "Doctoral research", "Six research centres of MG University. Admission through the University's research admission process.", [("Research centres", "{R}research.html#centres")])]
    acards = ""
    for k, t, x, btns in cats:
        bt = "".join(f'<a class="btn{" ghost" if i else ""}" href="{u}"{"" if u.startswith("{R}") else " target=_blank rel=noopener"}>{e(l)}{"" if u.startswith("{R}") else " ↗"}</a>' for i, (l, u) in enumerate(btns))
        acards += f'<div class="acard"><div class="top"><span>{k}</span><h3>{e(t)}</h3></div><div class="bd"><p style="margin:0 0 10px">{e(x)}</p><p class="meta" style="margin:0">Prospectus 2027–28: to be published</p></div><div class="ft">{bt}</div></div>'
    faq = acc([("How are UG and PG students admitted?", "<p>Through the Centralised Allotment Process (CAP) of Mahatma Gandhi University. Choose Newman College among your options. Management and self-financing seats are filled through the college portal.</p>"),
               ("When do admissions for 2027–28 begin?", "<p>The schedule is set by MG University each year and will be published here and on the Notices page as soon as it is announced.</p>"),
               ("Is there a hostel?", "<p>Yes, there is a hostel on campus. <a href=\"{R}facilities.html#student-life\">Facilities</a></p>"),
               ("How do I pay fees?", f"<p>Online through the fee payment portal. <a href=\"{COLLEGE['fee_portal']}\" target=\"_blank\" rel=\"noopener\">Fee payment ↗</a></p>")])
    body = page_hero("UG and PG Admissions 2027–28", ["Admissions"], "Honours (3–4 years), postgraduate and doctoral programmes in Arts, Science and Commerce. Admission through the MG University Centralised Allotment Process.",
                     "", ["14 UG Honours", "6 PG", "6 PhD centres"]) + f'''
<section class="section" style="padding-bottom:24px"><div class="wrap"><div class="update"><b>Latest update</b><span>The 2027–28 admission schedule will be posted here as soon as MG University announces it.</span><a class="btn ghost" href="{{R}}notices.html#admissions" style="margin-left:auto">Admission notices</a></div></div></section>
<section class="section" style="padding-top:24px"><div class="wrap"><h2 class="vh">Admission routes</h2><div class="grid g3">{acards}</div></div></section>
<section class="section soft" id="programmes"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Programmes</div><h2>Programmes offered</h2></div><a href="{{R}}academics.html">Programme details</a></div>
<div class="subtabs" data-subtabs>{sub_btns}</div><div>{sub_box}</div>
<p class="note" style="margin-top:12px">Seats in each programme are to be added.</p></div></section>
<section class="section" id="apply"><div class="wrap split"><div><div class="eyebrow">How to apply</div><h2>MGU-UGP online registration</h2><ol class="pub" style="list-style:none">{"".join(f"<li>{e(s)}</li>" for s in steps)}</ol>
<div class="btn-row"><a class="btn" href="{COLLEGE["mgu_cap"]}" target="_blank" rel="noopener">MGU-CAP portal ↗</a><a class="btn ghost" href="{COLLEGE["admission_portal"]}" target="_blank" rel="noopener">College application portal ↗</a></div></div>
<div><div class="card" id="helpdesk"><div class="eyebrow">Help desk</div><h3>Admission help desk</h3><p style="margin:0">Phone: <a href="tel:+914862222686">04862-222686</a>, <a href="tel:+914862229797">04862-229797</a><br>E-mail: <a href="mailto:{COLLEGE["email"]}">{COLLEGE["email"]}</a></p>{todo("Help desk hours and a separate admissions e-mail address.")}</div>
<div class="card" style="margin-top:16px"><h3>Admission notices 2026</h3><ul class="ann">{adm_notices}</ul></div></div></div></section>
<section class="section soft" id="quotas"><div class="wrap"><div class="eyebrow">Quotas</div><h2>Quotas and reservation</h2><div class="grid g2">{qcards}</div></div></section>
<section class="section" id="documents"><div class="wrap split"><div><div class="eyebrow">Fees and documents</div><h2>Documents to keep ready</h2>{ticks(["Mark lists and certificates of the qualifying examination", "Sports or cultural certificate (sports or cultural quota)", "Disability certificate (PD quota)", "Community certificate from the revenue authority (community merit quota)", "Printed confirmation page of the online application"])}</div>
<div><h2>Fees</h2>{todo("Application fee and programme-wise fees for aided and self-financing seats, 2027–28.")}<p style="margin-top:14px"><a class="btn" href="{COLLEGE["fee_portal"]}" target="_blank" rel="noopener">Pay fees online ↗</a></p></div></div></section>
<section class="section soft" id="dates"><div class="wrap split"><div><div class="eyebrow">Schedule</div><h2>Important dates</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Event</th><th>Date</th></tr></thead><tbody>{"".join(f'<tr><td>{e(x)}</td><td class="meta">To be announced</td></tr>' for x in ["Online registration opens", "Last date for registration", "Trial allotment", "First allotment and admission", "Rank list and waiting list", "Classes begin"])}</tbody></table></div></div>
<div id="faq"><div class="eyebrow">Questions</div><h2>Admission FAQ</h2>{faq}</div></div></section>'''
    layout("admissions.html", "Admissions 2027–28", body, "admissions", search_text="Admissions 2027-28 how to apply MGU CAP quota community sports PD management documents fees important dates help desk " + " ".join(n for n, s, sf in UG) + " " + " ".join(n for n, s in PG))

# ---------------------------------------------------------------- academics
def build_academics():
    ugrows = [(i + 1, f'<a href="{{R}}departments/{s}.html">{e(n)}</a>', '<span class="pill gold">Self-financing</span>' if sf else '<span class="pill">Aided</span>', "3–4 years (Honours)") for i, (n, s, sf) in enumerate(UG)]
    pgrows = [(i + 1, f'<a href="{{R}}departments/{s}.html">{e(n)}</a>', "2 years") for i, (n, s) in enumerate(PG)]
    phrows = [(i + 1, f'<a href="{{R}}departments/{s}.html#research">PhD in {e(n)}</a>') for i, (n, s, y) in enumerate(PHD)]
    body = page_hero("Programmes", ["Academics"], "Undergraduate Honours, postgraduate and doctoral programmes across Arts, Science and Commerce.", "", ["14 UG", "6 PG", "6 PhD centres"]) + f'''
<section class="section" id="ug"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Undergraduate</div><h2>Honours programmes, 3–4 years (MGU-UGP, from 2024)</h2></div><a class="btn" href="{{R}}admissions.html">How to apply</a></div>
{table(["#", "Programme", "Stream", "Duration"], ugrows)}</div></section>
<section class="section soft" id="pg"><div class="wrap split"><div><div class="eyebrow">Postgraduate</div><h2>Master's programmes</h2>{table(["#", "Programme", "Duration"], pgrows)}</div>
<div id="phd"><div class="eyebrow">Doctoral</div><h2>PhD programmes</h2>{table(["#", "Programme"], phrows)}<p class="note" style="margin-top:10px">Research centres of Mahatma Gandhi University. <a href="{{R}}research.html">Research at Newman</a></p></div></div></section>
<section class="section" id="ignou"><div class="wrap split"><div><div class="eyebrow">Open learning</div><h2>IGNOU Study Centre</h2>
<p>The college hosts a study centre of the Indira Gandhi National Open University (IGNOU), which offers a range of undergraduate and postgraduate programmes through open and distance learning.</p>
<ul class="ticks"><li>Study centre code 1408, under the IGNOU Regional Centre, Kochi.</li><li>Counselling sessions, assignments and term-end examinations of enrolled IGNOU learners are held at the centre.</li><li>Coordinator of IGNOU examinations: <a href="{{R}}faculty/dr-subin-jose.html">Dr. Subin Jose</a> (Physics).</li><li>Assistant Coordinator: <a href="{{R}}faculty/dr-sr-biji-m-p.html">Prof. Dr. Sr. Biji M. P.</a> (Malayalam).</li><li>Phone: 04862-229086.</li></ul>
<p><a class="btn ghost" href="https://www.ignou.ac.in/" target="_blank" rel="noopener">IGNOU programmes and admission ↗</a></p>{todo("Programmes currently active at the centre and the counselling schedule.")}</div>
<div id="outcomes"><div class="eyebrow">Outcomes</div><h2>Learning outcomes</h2><p>Programme outcomes (PO), programme-specific outcomes (PSO) and course outcomes (CO) for every programme.</p>{docs(LEARNING_OUTCOMES)}</div></div></section>
<section class="section soft" id="obe"><div class="wrap split"><div><div class="eyebrow">Teaching and learning</div><h2>Outcome-based education</h2>{ticks(OBE_TEXT)}</div>
<div><h3>How it works at Newman</h3>{ticks(INTERNAL_EVAL["obe"])}<p><a href="{{R}}internal-evaluation.html">Internal evaluation</a></p></div></div></section>
<section class="section" id="calendar"><div class="wrap split"><div><div class="eyebrow">Calendar</div><h2>Academic calendars</h2><p>Each year's calendar and handbook, with working days, internal examinations and holidays.</p>{docs([(f"Handbook & Calendar {y}", u) for y, u in ACADEMIC_CALENDARS])}</div>
<div><p style="margin-top:14px"><a href="{{R}}exam-calendar.html">Examination calendar</a></p></div></div></section>'''
    layout("academics.html", "Programmes", body, "academics")

# ---------------------------------------------------------------- administration, retired staff
def build_admin():
    # The Principal starts a new row (style.css, .person.row-start), so the management is on the first row and the
    # Principal, both Vice-Principals, the Bursar and the Director are side by side on the next; phones keep two a row.
    mg = "".join(f'<article class="person{" row-start" if r == "Principal" else ""}">{avatar(n, p)}<h3>{e(n)}</h3><div class="d">{e(r)}</div></article>' for n, r, p in MANAGEMENT)
    pm = PRINCIPAL
    off = mem([(n, r) for r, n in ADMIN_OFFICERS])
    def staff_group(m):
        if not any((r or "").strip(" —-") for n, r in m):   # no positions (ad hoc staff): one card listing everyone
            return '<div class="mem"><div class="g names">' + "".join(f"<b>{plink(n)}</b>" for n, r in m) + "</div></div>"
        return mem([(n, r or "—") for n, r in m])
    staff = "".join(f'<h3 style="margin-top:22px">{e(g)}</h3>{staff_group(m)}' for g, m in OFFICE_STAFF)
    org = '''<div class="org"><div class="box top">Corporate Educational Agency, Diocese of Kothamangalam (Management)</div><div class="ln"></div><div class="box top">Governing Body</div><div class="ln"></div>
<div class="box mar">Principal</div><div class="ln"></div><div class="lvl2"><div class="box">Vice-Principals</div><div class="box">Bursar</div><div class="box">IQAC</div><div class="box">Staff Council</div></div><div class="ln"></div>
<div class="lvl2"><div class="box">Heads of Departments</div><div class="box">Examination office</div><div class="box">Office (Junior Superintendent)</div><div class="box">Library</div><div class="box">Cells and committees</div></div></div>'''
    body = page_hero("Administration", ['<a href="{R}about.html">About</a>', "Administration"], "Management, the Principal, college officers, office staff, the organogram and Right to Information.") + f'''
{tabbar([("management", "Management"), ("principal", "Principal"), ("officers", "Officers"), ("staff", "Office staff"), ("organogram", "Organogram"), ("rti", "Right to Information")])}
<section class="section"><div class="wrap">
<div class="panel" id="management"><div class="sec-head"><div><div class="eyebrow">Management</div><h2>Management and leadership</h2></div><a class="btn ghost" href="{{R}}governance.html">Governance</a></div><div class="people">{mg}</div></div>
<div class="panel" id="principal"><div class="msg"><div class="portrait principal-photo"><span class="ini">{initials(pm["name"])}</span><img src="{e(pm["photo"])}" alt="{e(pm["name"])}" data-fb></div>
<div><div class="eyebrow">Principal's message</div><h2>{e(pm["name"])}</h2><p class="meta">{e(pm["role"])}, {e(B.short_qual({"qual": pm["qual"], "desig": pm["role"]}))}</p>{"".join(f"<p>{e(p)}</p>" for p in pm["message"])}<a class="btn ghost" href="{{R}}faculty/{fac_slug("Prof. Dr. Jenni K. Alex")}.html">The Principal's academic profile</a></div></div></div>
<div class="panel" id="officers"><div class="eyebrow">Officers</div><h2>College officers</h2>{off}<p style="margin-top:14px">All committees and their members: <a href="{{R}}governance/committees.html#task-force">Committees and cells</a>.</p></div>
<div class="panel" id="staff"><div class="eyebrow">Office</div><h2>Office and support staff</h2><p class="meta">Office hours: {B.OFFICE_HOURS}.</p>{staff}</div>
<div class="panel" id="organogram"><div class="eyebrow">Structure</div><h2>Organogram</h2>
<div class="gal" style="columns:1;margin-top:18px;max-width:820px"><figure data-lightbox><img src="{U}{ORGANOGRAM_IMG[9:]}" alt="Organogram of Newman College" loading="lazy"><figcaption>The organisational structure of Newman College. Select the chart to see it larger.</figcaption></figure></div></div>
<div class="panel" id="rti"><div class="eyebrow">RTI Act, 2005</div><h2>Right to Information</h2><p>The State Public Information Officer is {plink("Fr. Dr. Eldho K. Thomas")}, the Assistant State Public Information Officer is Mr. Dayas Mathew, and the Principal is the Appellate Authority.</p><div class="btn-row"><a class="btn" href="{{R}}rti.html">How to apply under the RTI Act</a></div>
<p class="meta" style="margin-top:18px">The code of conduct is under <a href="{{R}}governance/code-of-conduct.html">Governance</a>.</p></div>
</div></section>'''
    layout("administration.html", "Administration", body, "about", search_text="Administration management principal officers office staff organogram RTI right to information " + " ".join(n for r, n in ADMIN_OFFICERS))

RETIRED_FROM_ADMIN = []   # teachers moved to the retired list in the admin panel (db_content.apply_retired)


def build_retired():
    from emeritus_2026 import EMERITUS, SECTIONS as EM_SECTIONS, DIRECTORY_PDF, DIRECTORY_COVER
    import os as _os
    def _slug(n):
        n = re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Rev|Msgr)\.?\s+)+", "", n, flags=re.I)
        return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
    def _phone(p):
        if not p: return ""
        if p.startswith("+1"):
            d = p[2:]; shown = f"+1 {d[:3]} {d[3:6]} {d[6:]} (USA)"; tel = p
        else:
            d = p[-10:]; shown = f"{d[:5]} {d[5:]}"; tel = "+91" + d
        return f'<div class="ph-no"><a href="tel:{tel}">{e(shown)}</a></div>'
    def _card(x, principals=False):
        n, sec, name, alias, quals, posts, dept, serv, phone, dead = x
        photo = f"{{R}}assets/photos/retired/{n:03d}-{_slug(name)}.jpg"
        lines = [e(p) for p in posts]
        if principals and dept: lines.append(e(f"Department of {dept}"))
        return (f'<article class="person ret-card">{avatar(name, photo)}<h3>{e(name)}{" †" if dead else ""}</h3>'
                + (f'<div class="q">({e(alias)})</div>' if alias else "")
                + (f'<div class="d">{"<br>".join(lines)}</div>' if lines else "")
                + (f'<div class="q">{e(quals)}</div>' if quals else "")
                + (f'<div class="dep">Service {e(serv)}</div>' if serv else "")
                + _phone(phone) + "</article>")
    def _extra(name):
        return f'<article class="person ret-card">{avatar(name, "")}<h3>{e(name)}</h3></article>'
    def _admin_card(r):
        return (f'<article class="person ret-card">{avatar(r["name"], r["photo"])}<h3>{e(r["name"])}</h3>'
                + (f'<div class="d">{e(r["designation"])}</div>' if r["designation"] else "")
                + (f'<div class="q">{e(r["qualification"])}</div>' if r["qualification"] else "")
                + (f'<div class="dep">Service {e(r["service"])}</div>' if r["service"] else (f'<div class="dep">Retired {e(r["retired"])}</div>' if r["retired"] else ""))
                + "</article>")
    sid = lambda t: "ret-" + re.sub(r"[^a-z]+", "-", t.lower()).strip("-")
    secs, nav = "", ""
    sections = list(EM_SECTIONS) + [r["section"] for r in RETIRED_FROM_ADMIN if r["section"] not in EM_SECTIONS]
    for t in dict.fromkeys(sections):
        xs = [x for x in EMERITUS if x[1] == t]
        extra = RETIRED_NOT_IN_DIRECTORY.get(t, [])
        adm = [r for r in RETIRED_FROM_ADMIN if r["section"] == t]
        cards = "".join(_card(x, principals=(t == EM_SECTIONS[0])) for x in xs) + "".join(_extra(n) for n in extra) + "".join(_admin_card(r) for r in adm)
        title = t if t == EM_SECTIONS[0] else f"Department of {t}"
        link = (f' <a class="meta" href="{{R}}departments/{B.RET_SLUG[t]}.html#history">Department page</a>' if t in B.RET_SLUG else "")
        secs += f'<section class="ret-sec" id="{sid(t)}"><h3>{e(title)} <span class="meta">({len(xs) + len(extra) + len(adm)})</span>{link}</h3><div class="people">{cards}</div></section>'
        nav += f'<a href="#{sid(t)}">{e(t)}</a>'
    nt = "".join(f"<li>{e(n)}</li>" for n in RETIRED_NONTEACHING)
    nteach = len(EMERITUS) + sum(len(v) for v in RETIRED_NOT_IN_DIRECTORY.values()) + len(RETIRED_FROM_ADMIN)
    ndead = sum(1 for x in EMERITUS if x[9])
    pdf_mb = _os.path.getsize(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), DIRECTORY_PDF)) / 1e6
    tabs = [("teachers", f"Teachers ({nteach})"), ("non-teaching", f"Non-teaching staff ({len(RETIRED_NONTEACHING)})")]
    body = page_hero("Retired teachers and staff", ['<a href="{R}about.html">About</a>', "Retired staff"], "The teachers and staff who built Newman College over six decades.", "", [f"{nteach} teachers", f"{len(RETIRED_NONTEACHING)} non-teaching staff"]) + f'''
{tabbar(tabs)}<section class="section"><div class="wrap">
<div class="panel" id="teachers"><h2>Retired teachers</h2>
<nav class="ret-nav" aria-label="Sections">{nav}<a href="#directory">The directory (PDF)</a></nav>{secs}
<p class="note" style="margin-top:12px">† Deceased ({ndead}). Phone numbers are as given in the directory. Select a photograph to see it larger. See also <a href="{{R}}succession.html">Principals, Vice-Principals and Bursars</a>.</p></div>
<div class="panel" id="non-teaching"><h2>Retired non-teaching staff</h2><p class="lead">In order of retirement: the earliest first.</p><div class="card"><ul class="ticks" style="columns:3 220px;font-size:.92rem">{nt}</ul></div></div>
</div></section>
<section class="section soft" id="directory"><div class="wrap ret-dir"><a class="ret-cover" href="{{R}}{DIRECTORY_PDF}" target="_blank" rel="noopener"><img src="{{R}}{DIRECTORY_COVER}" alt="Cover of Emeritus Newman: Directory 2026" width="420" height="659" loading="lazy"></a>
<div><div class="eyebrow">Retired Teachers Forum</div><h2>Emeritus Newman: Directory 2026</h2><p class="lead">The directory of the college's retired teachers, compiled by the Retired Teachers Forum, Newman College: photographs, qualifications, years of service and contact details of {len(EMERITUS)} teachers, with a list of phone numbers by department.</p>
<div class="btn-row"><a class="btn" href="{{R}}{DIRECTORY_PDF}" target="_blank" rel="noopener">Open the directory <span class="ftype">PDF</span></a><a class="btn ghost" href="{{R}}{DIRECTORY_PDF}" download>Download ({pdf_mb:.0f} MB)</a></div>
<p class="meta" style="margin-top:12px">80 pages. Compressed for the web from the printed edition.</p></div></div></section>'''
    st = "Retired teachers retired staff Emeritus Newman directory Retired Teachers Forum " + " ".join(x[2] + " " + x[3] for x in EMERITUS) + " " + " ".join(n for v in RETIRED_NOT_IN_DIRECTORY.values() for n in v) + " " + " ".join(r["name"] for r in RETIRED_FROM_ADMIN) + " " + " ".join(RETIRED_NONTEACHING)
    layout("retired.html", "Retired teachers and staff", body, "about", search_text=st)

# ---------------------------------------------------------------- university rank holders
def build_rank_holders():
    R = RANK_HOLDERS
    def nm_of(n): return (n[:-2], True) if n.endswith(" *") else (n, False)
    def table(level):
        rows = ""
        items = sorted([r for r in R if r[0] == level], key=lambda r: (-int(r[1]), r[2], r[3]))
        for r in items:
            lv, yr, rk, nm, prog, dept, score = r
            nm, star = nm_of(nm)
            dn = DEPARTMENTS[dept]["name"] if dept in DEPARTMENTS else ""
            rows += (f'<tr data-d="{yr}" data-k="{yr}{99 - rk:02d}" data-r="{rk:02d}{9999 - int(yr)}" data-n="{e(nm.lower())}" data-p="{e(prog.lower())}{yr}" data-prog="{e(prog)}" data-yr="{yr}">'
                     f'<td class="sn"></td><td><span class="rk">{rk}</span></td><td><b>{e(nm)}</b>{"<sup title=\"From the Department of Economics page\">*</sup>" if star else ""}</td>'
                     f'<td>{e(prog)}' + (f'<br><a class="meta" href="{{R}}departments/{dept}.html">{e(dn)}</a>' if dept in ORDER else "") + f'</td><td class="nowrap">{yr}</td></tr>')
        progs = sorted({r[4] for r in items}); yrs = sorted({r[1] for r in items}, reverse=True)
        popts = "".join(f"<option>{e(x)}</option>" for x in progs); yopts = "".join(f"<option>{e(x)}</option>" for x in yrs)
        return f'''<div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search names or programmes" aria-label="Search rank holders">
<select data-f="prog" aria-label="Programme"><option value="">All programmes</option>{popts}</select>
<select data-f="yr" aria-label="Year"><option value="">All years</option>{yopts}</select>
<select data-sortby aria-label="Sort"><option value="k:desc">Latest year first</option><option value="r:asc">Rank</option><option value="n:asc">Name, A–Z</option><option value="p:asc">Programme, A–Z</option></select>
<button class="btn ghost" type="button" data-csv="newman-{level.lower()}-rank-holders">Download CSV</button><span class="cnt"><b data-count>0</b> shown</span></div>
<div class="tbl-wrap"><table class="tbl rank-tbl"><thead><tr><th style="width:52px">No.</th><th>Rank</th><th data-sort>Name</th><th data-sort>Programme</th><th data-sort>Year</th></tr></thead>
<tbody>{rows}<tr class="empty"><td colspan="5">Nothing matches this selection.</td></tr></tbody></table></div></div>'''
    def byyear(level):
        rs = [r for r in R if r[0] == level]; yrs = sorted({r[1] for r in rs})
        mx = max(sum(1 for r in rs if r[1] == y) for y in yrs)
        bars = "".join(f'<div class="yb"><span class="yb-n">{sum(1 for r in rs if r[1] == y)}</span><i style="height:{max(6, round(84 * sum(1 for r in rs if r[1] == y) / mx))}px"></i><span class="yb-y">{y}</span></div>' for y in yrs)
        return f'<div class="year-bars" aria-label="Rank holders by year">{bars}</div>'
    def intro(level):
        rs = [r for r in R if r[0] == level]; ylast = max(r[1] for r in rs); now = [r for r in rs if r[1] == ylast]
        firsts = sum(1 for r in rs if r[2] == 1); progs = len({r[4] for r in rs}); y0 = min(r[1] for r in rs)
        f1 = [r for r in now if r[2] == 1]
        if level == "UG":
            top = min(now, key=lambda r: r[2])
            lead = (f"{len(now)} students won ranks in the {ylast} MG University BA, BSc and BCom examinations; the highest was the {top[2]}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(top[2], 'th')} rank, "
                    f"won by {top[3]} in {top[4]}. Between {y0} and {ylast}, the college had at least {len(rs)} undergraduate rank holders, {firsts} of them first ranks.")
        else:
            lead = (f"{len(now)} students won ranks in the {ylast} MG University MA and MSc examinations" + (f", including first ranks for {' and '.join(r[3] + ' (' + r[4] + ')' for r in f1)}" if f1 else "") +
                    f". Between {y0} and {ylast}, the college had at least {len(rs)} postgraduate rank holders, {firsts} of them first ranks.")
        stats = (f'<div class="stats rank-stats"><div class="stat"><b>{len(rs)}</b><span>{level} ranks, {y0}–{ylast[-2:]}</span></div>'
                 f'<div class="stat"><b>{firsts}</b><span>First ranks</span></div><div class="stat"><b>{progs}</b><span>Programmes</span></div></div>')
        return f'<div class="split rank-intro"><div><p class="lead">{e(lead)}</p>{stats}</div><div><h3>Rank holders by year</h3>{byyear(level)}</div></div>'
    panels = (f'<div class="panel" id="ug"><h2>Undergraduate rank holders</h2>{intro("UG")}{table("UG")}</div>'
              f'<div class="panel" id="pg"><h2>Postgraduate rank holders</h2>{intro("PG")}{table("PG")}</div>')
    tabs = [("ug", f"Undergraduate ({sum(1 for r in R if r[0] == 'UG')})"), ("pg", f"Postgraduate ({sum(1 for r in R if r[0] == 'PG')})")]
    body = page_hero("University rank holders", ['<a href="{R}about.html">About</a>', '<a href="{R}achievements.html">Achievements</a>', "Rank holders"], "Newman students who won ranks in Mahatma Gandhi University examinations, by undergraduate and postgraduate programme.") + f'''
{tabbar(tabs)}<section class="section"><div class="wrap"><div class="update congrats" style="margin-bottom:26px"><b>Congratulations!</b><span>Newman College congratulates all its rank holders, including the {sum(1 for r in R if r[1] == "2026")} students who won ranks in the MG University examinations of 2026. Your achievement makes your teachers, your families and the whole college proud.</span></div>{panels}
<p class="note" style="margin-top:22px">The list covers 2020 onwards. Names marked * are from the Department of Economics page.</p></div></section>'''
    st = "University rank holders MG University ranks UG PG " + " ".join(nm_of(r[3])[0] + " " + r[4] for r in R)
    layout("rank-holders.html", "University rank holders", body, "about", search_text=st)

# ---------------------------------------------------------------- succession list
def build_succession():
    S = SUCCESSION
    def tbl(key, post):
        rows = S[key]; n = len(rows); out = ""
        for i, (nm, t, dec) in enumerate(rows):
            cur = "present" in t
            sl = B.SLUG_BY_NAME.get(nm) or next((B.SLUG_BY_NAME.get(f["name"], "") for s in ORDER for f in DEPARTMENTS[s]["faculty"] if B._sk(f["name"]) == B._sk(nm)), "")
            name = (f'<a href="{{R}}faculty/{sl}.html">{e(nm)}</a>' if sl else e(nm)) + (" †" if dec else "")
            tt = "In office" if t == "present" else e(t.replace(" – retirement", " until retirement"))
            out += f'<li class="{"cur" if cur else ""}"><span class="sl-no">{i + 1}</span><div><b>{name}</b><span class="sl-t">{tt}</span></div>{"<span class=\"pill green\">Current</span>" if cur else ""}</li>'
        return f'<ol class="succession">{out}</ol>'
    tabs = [("patrons", "Patrons"), ("managers", "Managers"), ("secretaries", "Secretaries"), ("principals", "Principals"), ("vice-principals", "Vice-Principals"), ("bursars", "Bursars")]
    intro = {"principals": "Fifteen Principals have led Newman College since it opened in 1964.",
             "vice-principals": "The Vice-Principals who have assisted the Principal since 1965.",
             "bursars": "The Bursars who have managed the college's finances and property since 1964.",
             "patrons": "The Bishops of Kothamangalam are the Patrons of the college.",
             "managers": "The Managers act for the Corporate Educational Agency of the Diocese of Kothamangalam.",
             "secretaries": "Secretaries to the Managing Board."}
    panels = ""
    for k, lab in tabs:
        inner = tbl(k, lab)
        panels += f'<div class="panel" id="{k}"><h2>{e(lab)}</h2><p class="lead">{e(intro[k])}</p>{inner}</div>'
    src_t, src_p = SUCCESSION_SOURCE
    body = page_hero("Succession list", ['<a href="{R}about.html">About</a>', '<a href="{R}governance.html">Governance</a>', "Succession list"], "Everyone who has held the college's principal offices since 1964, with their years in office.") + f'''
{tabbar(tabs)}<section class="section"><div class="wrap">{panels}
<p class="note" style="margin-top:22px">† Deceased. Dr. Saju Abraham retired on 31 May 2026, and Capt. Prageesh C. Mathew has been Vice-Principal since June 2026.</p></div></section>'''
    st = "Succession list former Principals Vice-Principals Bursars Managers Patrons Secretaries " + " ".join(n for v in S.values() for n, t, x in v)
    layout("succession.html", "Succession list", body, "about", search_text=st)

# ---------------------------------------------------------------- cells and committees
CELL_TF = {"icc": "Internal Complaints Committee (ICC)", "sc-st": "SC/ST Cell", "minority": "Minority Cell", "obc": "OBC Cell", "women": "Women’s Cell", "placement": "Placement Cell"}

def build_cells():
    panels = ""; tabs = []
    byk = {c[0]: c for c in CELLS_FULL}
    for k, name, intro, funcs, members, mail in CELLS_FULL:
        tabs.append((k, name.replace(" Committee and Squad", "").replace("Internal Complaints Committee", "ICC").replace("Grievance Redressal Committee", "Grievance")))
        if k == "grievance":
            g = GRIEVANCE
            html_ = f'<p class="lead">{e(g["intro"])}</p>{ticks(g["rules"])}<h3 style="margin-top:20px">Students&rsquo; Grievance Redressal Committee, 2026–27</h3>{tf_mem("Students Grievance Redressal Committee (SGRC)")}<p style="margin-top:14px"><a class="btn" href="{{R}}grievance.html">Register a grievance online</a></p><p style="margin-top:10px">E-mail: <a href="mailto:{g["email"]}">{g["email"]}</a></p>'
        elif k == "anti-ragging":
            a = ANTI_RAGGING
            html_ = (f'<p class="lead">{e(a["intro"])}</p><h3>Anti-Ragging Committee, 2026–27</h3><p class="meta">{e(a["committee_role"])}</p>{tf_mem("Anti-Ragging Committee")}'
                     f'<h3 style="margin-top:20px">Anti-Ragging Squad, 2026–27</h3><p>{e(a["squad_role"])}</p>{tf_mem("Anti-Ragging Squad")}'
                     f'<p style="margin-top:14px">Contact: <a href="mailto:principal@newmancollege.ac.in">principal@newmancollege.ac.in</a>, 04862-229797. National anti-ragging helpline: 1800-180-5522.</p>')
        else:
            tf = CELL_TF.get(k)
            mhtml = tf_mem(tf) if tf and tf_members(tf) else (mem(members) if members else todo("Members for the current year."))
            html_ = f'<p class="lead">{e(intro)}</p>' + (f"<h3>Functions</h3>{ticks(funcs)}" if funcs else "") + f'<h3 style="margin-top:20px">Members{", 2026–27" if tf else ""}</h3>{mhtml}'
            if mail: html_ += f'<p style="margin-top:14px">Contact: <a href="mailto:{mail}">{mail}</a></p>'
            if k == "placement":
                prow = [(n, q, co, yr) for yr, co, t, ppl, img, ig in PLACEMENTS for n, q in ppl]
                trs = "".join(f'<tr data-d="{yr[:4]}" data-yr="{e(yr)}" data-co="{e(co)}"><td class="sn"></td><td>{e(n)}</td><td>{e(q)}</td><td>{e(co)}</td><td class="nowrap">{e(yr)}</td></tr>' for n, q, co, yr in prow)
                yopts = "".join(f"<option>{e(y)}</option>" for y in dict.fromkeys(yr for n, q, co, yr in prow)); copts = "".join(f"<option>{e(c)}</option>" for c in sorted({co for n, q, co, yr in prow}))
                html_ += (f'<h3 style="margin-top:20px">Recruiters</h3><div class="recruiters">{"".join(B.recruiter_tile(x) for x in RECRUITERS)}</div>'
                          f'<h3 style="margin-top:24px">Placed students</h3><div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search names" aria-label="Search placed students">'
                          f'<select data-f="co" aria-label="Company"><option value="">All companies</option>{copts}</select><select data-f="yr" aria-label="Year"><option value="">All years</option>{yopts}</select>'
                          f'<span class="cnt"><b data-count>0</b> shown</span></div><div class="tbl-wrap"><table class="tbl"><thead><tr><th style="width:52px">No.</th><th data-sort>Name</th><th data-sort>Programme</th><th data-sort>Company</th><th data-sort>Year</th></tr></thead>'
                          f'<tbody>{trs}<tr class="empty"><td colspan="5">Nothing matches this selection.</td></tr></tbody></table></div></div>'
                          + todo("Placements of the 2024 batch, and any 2025 and 2026 placements not yet listed."))
        html_ += B.cell_updates(k, '<h3 style="margin-top:24px">News and activities</h3>')
        _pol = {"icc": ("Policy on Prevention of Sexual Harassment",), "grievance": ("Policy on Grievance Redressal Mechanism",),
                "anti-ragging": ("Anti-Ragging Policy",), "placement": ("Career Guidance and Placement Policy",),
                "women": ("Gender Equality Policy",)}.get(k)
        if _pol: html_ += B.policy_ref(*_pol)
        tag = '<span class="pill gold">Statutory</span> ' if k in CELLS_STATUTORY else ""
        panels += f'<div class="panel" id="{k}">{tag}<h2 style="margin-top:10px">{e(name)}</h2>{html_}</div>'
    body = page_hero("Cells and committees", ['<a href="{R}campus-life.html">Campus Life</a>', "Cells and committees"], "Statutory cells and student-support committees: who is on them, what they do and how to reach them.") + f'''
{tabbar(tabs)}<section class="section"><div class="wrap" style="max-width:980px">{panels}<p style="margin-top:22px">Every other committee: <a href="{{R}}governance/committees.html#task-force">Committees and cells</a>.</p></div></section>'''
    st = "Cells committees grievance anti-ragging internal complaints committee ICC SC/ST minority OBC women cell placement " + " ".join(tf_canon(n)[0] for t in list(CELL_TF.values()) + ["Students Grievance Redressal Committee (SGRC)", "Anti-Ragging Committee", "Anti-Ragging Squad"] for n, r in tf_members(t))
    layout("cells.html", "Cells and committees", body, "campus", search_text=st)

def build_innovation():
    body = page_hero("Innovation and entrepreneurship", ['<a href="{R}research.html">Research</a>', "Innovation"], "The Institution's Innovation Council, IEDC and Entrepreneur Development Club, and the IPR Cell.") + f'''
<section class="section" id="iic"><div class="wrap split"><div><div class="eyebrow">IIC</div><h2>Institution's Innovation Council</h2><p class="lead">{e(IIC["intro"])}</p><h3>Achievements</h3>{ticks(IIC["achievements"])}</div>
<div><h3>Focus</h3>{ticks(IIC["focus"])}<h3 style="margin-top:20px">Functions</h3>{ticks(IIC["functions"])}<h3 style="margin-top:20px">Members, 2026–27</h3><p>{tf_lines("Institutional Innovation Council (IIC)")}</p>{todo("IIC activities with dates.")}</div></div></section>
<section class="section soft" id="iedc"><div class="wrap split"><div><div class="eyebrow">IEDC</div><h2>IEDC and Entrepreneur Development Club</h2><p>{e(IEDC["intro"])}</p><p>{e(IEDC["edc"])}</p></div>
<div><h3>Entrepreneur Development Club</h3>{ticks(CLUBS_FULL[2][1])}<p>{tf_lines("E.D. Club")}</p><h3 style="margin-top:20px">Startup and IEDC (Kerala Startup Mission), 2026–27</h3><p>{tf_lines("Startup & IEDC (Kerala Startup Mission)")}</p></div></div></section>
<section class="section" id="ipr"><div class="wrap split"><div><div class="eyebrow">IPR</div><h2>IPR Cell</h2><p class="lead">{e(IPR["intro"])}</p></div><div><h3>Recognition</h3>{ticks(IPR["achievements"])}{B.patents_html()}<h3 style="margin-top:20px">Members, 2026–27</h3><p>{tf_lines("IPR Cell")}</p>{todo("Objectives, and a full list of patents (title, inventors, number, status).")}</div></div></section>'''
    layout("innovation.html", "Innovation and entrepreneurship", body, "research", search_text="Innovation IIC IEDC entrepreneur development club IPR patents ARIIA")

def _win_links(code):
    """An Instagram post code, or a list of (label, URL) pairs for official lists."""
    if not code:
        return ""
    if isinstance(code, str) and code.startswith("news/"):      # added in the admin: its own page, with the poster
        return f'<p class="meta" style="margin:8px 0 0"><a href="{{R}}{code}">See the announcement</a></p>'
    if isinstance(code, (list, tuple)):
        return '<p class="meta" style="margin:8px 0 0">' + " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(l)} <span aria-hidden="true">↗</span></a>' for l, u in code) + "</p>"
    return f'<a class="meta" href="{IG}{code}/" target="_blank" rel="noopener">See the post <span aria-hidden="true">↗</span></a>'

def winners_html(bare=False):
    """Students and scholars of the college who won major scholarships and fellowships (from the college's Instagram posts and official merit lists)."""
    cards = []
    plain = lambda s: re.sub(r"\s*\d{4}\s*[-–]\s*\d{2,4}\s*$", "", s).strip().lower()      # the scholarship's name without its year
    bodies = {plain(w[0]): w[1] for w in SCHOLARSHIP_WINNERS if w[1]}
    for sch, by, amt, when, people, code in sorted(db_content.scholarship_winners() + SCHOLARSHIP_WINNERS, key=lambda w: len(w[4]) <= 6):
        by = by or bodies.get(plain(sch), "")      # left empty in the admin: the body that gave the same scholarship in other years
        sch = re.sub(r"(\d{4})\s*-\s*(\d{2,4})\b", r"\1–\2", sch)
        ppl = "".join(f'<li><strong>{e(n)}</strong><span class="meta">{e(p)}</span></li>' for n, p in people)
        cards.append(f'''<article class="card win{' wide' if len(people) > 6 else ''}"><div class="win-head"><span class="pill">{e(when)}</span>{f'<span class="win-amt">{e(amt)}</span>' if amt else ""}</div>
<h3>{e(sch)}</h3>{f'<p class="meta" style="margin:2px 0 8px">{e(by)}</p>' if by else ""}<ul class="win-list">{ppl}</ul>
{_win_links(code)}</article>''')
    inner = f'''<h2>Recent scholarship winners</h2>
<p class="lead">Congratulations to our students and research scholars who have won prestigious scholarships and fellowships in recent years.</p>
<div class="grid g3 win-grid" style="margin-top:16px">{"".join(cards)}</div>'''
    return inner if bare else f'<section class="section" id="winners"><div class="wrap">{inner}</div></section>'

def awards_table(awards):
    return B.table(["Award", "For", "Instituted by"], [(f"<strong>{e(a)}</strong>", e(f), e(by)) for a, f, by in awards])


def _sinan_phone():
    """The scholarships coordinator's official number on the Scholarships page, so students can call him."""
    ph = B.official_phone("mohammed-sinan-c-c")
    return f' · <a href="{ph[1]}" data-official-phone>Phone {ph[0]}</a>' if ph else ""


def build_scholarships():
    s = SCHOLARSHIPS
    general = next(a for g, a in SCH.ENDOWMENT_AWARDS if g == "general")
    # The order of the department tiles: they fill three columns top to bottom, so Commerce follows Mathematics in the
    # first column, to the left of Zoology (asked for on 9 December 2026); any other department comes after these.
    AWARD_ORDER = ["english", "mathematics", "commerce", "physics", "chemistry", "zoology", "botany", "economics", "history"]
    dept_cards = "".join(
        f'<div class="card award-dept"><h3><a href="{{R}}departments/{g}.html#awards">{e(DEPARTMENTS[g]["name"])}</a></h3>'
        + "".join(f'<div class="award"><b>{e(a)}</b><span>{e(f)}</span><span class="meta">Instituted by {e(by)}</span></div>' for a, f, by in aw) + "</div>"
        for g, aw in sorted(((g, aw) for g, aw in SCH.ENDOWMENT_AWARDS if g != "general" and g in DEPARTMENTS),
                            key=lambda x: AWARD_ORDER.index(x[0]) if x[0] in AWARD_ORDER else len(AWARD_ORDER)))
    other = B.table(["Endowment", "Instituted by", "Department"], [(f"<strong>{e(n)}</strong>", e(by), f'<a href="{{R}}departments/{d}.html#awards">{e(DEPARTMENTS[d]["name"])}</a>' if d in DEPARTMENTS else "College")
                                                                   for n, by, d in SCH.OTHER_ENDOWMENTS])
    def schemes(level):
        return B.table(["Scheme", "Amount", "Who can apply", "When to apply"], [(f"<strong>{e(n)}</strong>", e(a), e(w), e(t)) for l, n, a, w, t in SCH.GOVT_SCHEMES if l == level])
    tabs = [("awards", "Endowment awards"), ("lectures", "Endowment lectures and quizzes"), ("government", "Government scholarships"), ("concessions", "Fee concessions"), ("winners", "Winners")]
    sch_notices = [(d, t, u, smp) for d, c, t, u, smp in all_notices() if c == "scholarships"]
    _seen = {u for d, t, u, smp in sch_notices}      # and anything marked "Scholarships Cell" in the admin
    sch_notices = sorted(sch_notices + [(d, t, u, False) for d, t, u in db_content.cell_items("scholarship-cell") if u not in _seen], key=lambda x: x[0], reverse=True)
    notices_panel = ""
    if sch_notices:      # scholarship announcements added in the admin panel (kind: Scholarship notice)
        tabs.insert(0, ("notices", "Notices"))
        items = "".join(f'<li><time>{" ".join(fmt_date(d))}</time><a href="{{R}}{u}">{e(t)}</a>{"<span class=s>Sample</span>" if smp else ""}</li>' for d, t, u, smp in sch_notices[:12])
        notices_panel = (f'<div class="panel" id="notices"><h2>Scholarship notices</h2><ul class="nlist sch-notices">{items}</ul>'
                         f'<p style="margin-top:14px"><a href="{{R}}notices.html#scholarships">All scholarship notices</a></p></div>')
    body = page_hero("Scholarships and prizes", ['<a href="{R}academics.html">Academics</a>', "Scholarships"], "Government scholarships, fee concessions, the Newman Talent Scholarship and endowment awards from benefactors, teachers and alumni.") + f'''
{tabbar(tabs)}
<section class="section"><div class="wrap">{notices_panel}
<div class="panel" id="awards"><p class="lead">{e(s["intro"])}</p><h2>Endowment awards</h2>
<p>Benefactors, teachers and alumni have instituted these awards. Each awardee receives the interest on the endowment, under the guidelines of each award.</p>
<h3>For the whole college</h3>{awards_table(general)}
<h3 style="margin-top:28px">By department</h3><div class="flow-cols award-grid">{dept_cards}</div>
<p class="meta" style="margin-top:16px">Contact: {plink("Dr. Beena Deepthi Louis")}, Coordinator, Endowments and Awards.</p></div>
<div class="panel" id="lectures"><h2>Endowment lectures, quizzes and other awards</h2>{other}</div>
<div class="panel" id="government"><h2>Government scholarships</h2><p>About 20 scholarships from government agencies and boards, for:</p>{ticks(s["govt"])}
<h3 style="margin-top:24px">State Government schemes</h3>{schemes("State")}<h3 style="margin-top:24px">Central Government schemes</h3>{schemes("Central")}
<p class="note">Amounts and limits change from year to year: check each scheme's portal for the current rules before applying.</p>
{docs([("List of government scholarships", SCHOLARSHIP_PDF)])}
<p class="meta" style="margin-top:12px">Contact: {plink("Mr. Mohammed Sinan C. C.")}, Coordinator, Scholarships and Grants{_sinan_phone()}.</p></div>
<div class="panel" id="concessions"><h2>Fee concessions, stipends and student aid</h2>{ticks(SCH.FEE_CONCESSIONS)}{B.policy_ref("Scholarships and Freeships Policy")}
<p style="margin-top:14px">Help for SC/ST, OBC and minority students: <a href="{{R}}cells.html#sc-st">SC/ST Cell</a>, <a href="{{R}}cells.html#obc">OBC Cell</a>, <a href="{{R}}cells.html#minority">Minority Cell</a></p></div>
<div class="panel" id="winners">{winners_html(bare=True)}</div>
</div></section>
<section class="section soft" id="news"><div class="wrap"><h2>Scholarship news and alerts</h2><div class="grid g2" style="margin-top:14px">
<a class="card link" href="https://scholarise.in/" target="_blank" rel="noopener"><span class="pill">Find scholarships</span><h3 style="margin-top:10px">ScholaRise</h3><p class="meta" style="margin:0">Search thousands of scholarships and educational opportunities, with news of new scholarships and how to apply. <span aria-hidden="true">↗</span></p></a>
<div class="card"><span class="pill">WhatsApp</span><h3 style="margin-top:10px">Scholarships Cell, Newman College</h3><p class="meta" style="margin:0 0 10px">Follow the Scholarships Cell's WhatsApp channel for scholarship announcements and deadlines.</p>{todo("Link to the Newman scholarship WhatsApp channel.") if not SCHOLARSHIP_WHATSAPP else f'<a class="btn" href="{e(SCHOLARSHIP_WHATSAPP)}" target="_blank" rel="noopener">Follow on WhatsApp <span aria-hidden="true">↗</span></a>'}</div>
</div></div></section>'''
    layout("scholarships.html", "Scholarships and prizes", body, "academics", search_text="Scholarships prizes endowments Newman Talent Scholarship government scholarship ScholaRise scholarship news WhatsApp channel Scholarships Cell winners National Scholarship for Postgraduate Studies NSPGS UGC INSPIRE SHE Chief Minister Vidyarthi Prathibha Puraskaram Ravi Pillai Reliance Foundation research fellowship minorities " + " ".join(n for w in SCHOLARSHIP_WINNERS for n, p in w[4]))

def build_portals():
    L = LINWAYS
    items = [("Linways ERP", "Attendance, internal marks, timetable and fee details for students and staff.", [("Web login", L["web"]), ("Android app", L["android"]), ("iPhone app", L["ios"])]),
             ("Admission portal", "Apply for UG and PG admission to the college.", [("Open portal", COLLEGE["admission_portal"])]),
             ("MGU-CAP", "MG University Centralised Allotment Process for UG and PG admissions.", [("cap.mgu.ac.in", COLLEGE["mgu_cap"])]),
             ("Fee payment", "Pay college and examination fees online.", [("Pay fees", COLLEGE["fee_portal"])]),
             ("Library catalogue", "Search books and e-resources (Web OPAC).", [("Web OPAC", COLLEGE["opac"]), ("Digital library", COLLEGE["digital_library"])])]
    cards = "".join(f'<div class="acard"><div class="top"><span>Portal</span><h3>{e(t)}</h3></div><div class="bd"><p style="margin:0">{e(x)}</p></div><div class="ft">{"".join(f"<a class=\"btn{" ghost" if i else ""}\" href=\"{u}\" target=\"_blank\" rel=\"noopener\">{e(l)} ↗</a>" for i, (l, u) in enumerate(b))}</div></div>' for t, x, b in items)
    body = page_hero("Student portals and apps", ['<a href="{R}campus-life.html">Campus Life</a>', "Portals"], "Every login the college uses, in one place.") + f'''
<section class="section"><div class="wrap"><h2 class="vh">Portals</h2><div class="grid g3">{cards}
<div class="acard"><div class="top"><span>Proposed</span><h3>Examination portal</h3></div><div class="bd"><p style="margin:0">Exam registration, hall tickets, results and grade cards after autonomy.</p></div><div class="ft"><a class="btn ghost" href="{{R}}examinations.html#results">Results</a></div></div>
<div class="acard"><div class="top"><span>Alumni</span><h3>Alumni portal</h3></div><div class="bd"><p style="margin:0">Registration and login for Newmanites.</p></div><div class="ft"><a class="btn ghost" href="{{R}}alumni.html#portal">Alumni</a></div></div>
</div></div></section>'''
    layout("portals.html", "Student portals and apps", body, "campus", search_text="Linways ERP app login portal admission portal fee payment library catalogue OPAC")

GALLERY = ["2024/02/DSC01834.jpg", "2024/02/DSC01899.jpg", "2024/02/DSC02212.jpg", "2024/02/DSC02522.jpg", "2024/02/DSC03034.jpg", "2024/02/DSC03072-2.jpg",
           "2024/02/DSC03377.jpg", "2024/02/DSC04068.jpg", "2017/11/cover.jpg"]
def _is_banner(url):
    """True for a picture more than about twice as wide as it is tall (an old page banner), judged from the local copy."""
    m = re.match(r"https://newmancollege\.ac\.in/(?:wp-content/)?uploads/(.+)$", url)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "uploads", m.group(1)) if m else ""
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.width > 2.2 * im.height
    except Exception:
        return False


def gallery_video_list():
    from gallery_videos import VIDEOS
    new = db_content.gallery_videos()
    return VIDEOS[:1] + new + VIDEOS[1:]          # the college's own film first, then those added in the admin, newest first


def video_card(v, lead=False, where=True):
    """A video with its cover: kept with the website ("file"), or on YouTube ("yt"), whose player is added on pressing play."""
    t = e(v["title"])
    cover = v.get("cover") or f"assets/video/{v['file']}.jpg"
    cover = e(cover) if cover.startswith("http") else "{R}" + cover
    src = f'data-yt="{e(v["yt"])}"' if v.get("yt") else f'data-mp4="{{R}}assets/video/{v["file"]}.mp4"'
    play = (f'<button type="button" class="vidp" {src} aria-label="Play video: {t}"><img src="{cover}" alt="" loading="lazy" decoding="async">'
            f'<span class="yt-play" aria-hidden="true"></span><span class="yt-cap" aria-hidden="true">Watch the video</span></button>')
    links = [f'<a href="{{R}}departments/{d}.html">{e(DEPARTMENTS[d]["name"])}</a>' for d in v.get("departments", ()) if d in DEPARTMENTS]
    links += [f'<a href="{{R}}clubs/{c}.html">{e(B.CLUB_NAME[c])}</a>' for c in v.get("clubs", ()) if c in B.CLUB_NAME]
    by = f'<span class="meta">{" · ".join(links)}</span>' if links and where else ""
    return f'<figure class="vid{" tall" if v.get("tall") else ""}{" lead" if lead else ""}">{play}<figcaption><b>{t}</b>{by}</figcaption></figure>'


def build_gallery():
    """Gallery by college, departments and clubs. Photographs uploaded in the admin panel go to the departments and clubs
    they are tagged with; untagged ones to the college. Each department and club section links to its page."""
    recent = db_content.gallery_photos()
    dept_ph = {s: [] for s in ORDER}
    club_ph = {s: [(x[0], x[1]) for x in B.CLUB_PHOTOS.get(s, [])] for s, _ in B.CLUB_LIST}
    general = []
    for ph in recent:
        placed = False
        for s in ph["departments"]:
            if s in dept_ph: dept_ph[s].append((ph["url"], ph["caption"])); placed = True
        for s in ph["clubs"]:
            if s in club_ph: club_ph[s].insert(0, (ph["url"], ph["caption"])); placed = True
        if not placed: general.append(ph)
    for s in ORDER:   # the department's own photos (old banner pictures are no longer used)
        dept_ph[s] += list(B.DEPT_PHOTOS.get(s, []))
    figs = "".join(f'<figure data-lightbox><img src="{e(p["url"])}" alt="{e(p["caption"])}" loading="lazy"><figcaption>{e(p["caption"])}</figcaption></figure>' for p in general)
    figs += "".join(f'<figure data-lightbox><img src="{U}{p}" alt="Newman College campus photograph" loading="lazy"></figure>' for p in GALLERY)
    def group(title, href, photos, more):
        # banners (wide pictures) span the row at their own shape; photographs share it three to a row
        figs = "".join(B.club_photo(x[0], x[1], cls="cphoto wide" if len(x) > 2 and x[2] == "wide" else "cphoto") for x in photos)
        return (f'<div class="gal-group"><h3><a href="{href}">{e(title)}</a></h3><div class="cphotos g3ph">{figs}</div>'
                f'<p class="gal-more"><a href="{href}">{more}</a></p></div>')
    with_photos = [s for s in ORDER if dept_ph[s]]
    depts = "".join(group(DEPARTMENTS[s]["name"], f"{{R}}departments/{s}.html", dept_ph[s], "Visit the department page") for s in with_photos)
    others = [s for s in ORDER if not dept_ph[s]]
    if others:
        depts += ('<p class="meta gal-others">Photographs of the other departments will appear here as they are added: '
                  + ", ".join(f'<a href="{{R}}departments/{s}.html">{e(DEPARTMENTS[s]["name"])}</a>' for s in others) + ".</p>")
    clubs = "".join(group(n, f"{{R}}clubs/{s}.html", club_ph[s], "Visit the club page") for s, n in B.CLUB_LIST if club_ph[s])
    jump = ('<nav class="gal-jump" aria-label="Gallery sections"><a href="#videos">Videos</a><a href="#college">College and campus</a><a href="#arts">Arts, sports and service</a>'
            '<a href="#departments">Departments</a><a href="#clubs">Clubs and forums</a></nav>')
    vids = gallery_video_list()
    video = (f'<h2 id="videos">Videos</h2>{video_card(vids[0], True)}<div class="vids">{"".join(video_card(v) for v in vids[1:])}</div>'
             '<p class="meta vids-note">A video loads only when you press play.</p>') if vids else ""
    body = page_hero("Gallery", ['<a href="{R}campus-life.html">Campus Life</a>', "Gallery"], "Videos and photographs of the college, its departments, clubs and events. Click a photograph to see it larger.") + f'''
<section class="section"><div class="wrap">{jump}
{video}<h2 id="college" class="gal-h">College and campus</h2><div class="gal">{figs}</div>
<h2 id="arts" class="gal-h">Arts, sports and service</h2><div class="cphotos g3ph">{"".join(B.club_photo(p, c) for p, c in GALLERY_ALBUM)}</div>
<h2 id="departments" class="gal-h">Departments</h2>{depts}
<h2 id="clubs" class="gal-h">Clubs and forums</h2>{clubs}
{todo("Albums by event and year (convocation, arts festival, sports day, NCC and NSS camps, seminars), with captions.")}</div></section>'''
    layout("gallery.html", "Gallery", body, "campus")

# ---------------------------------------------------------------- IQAC
def build_iqac():
    NA = '<span title="Not applicable">NA</span>'               # no CGPA in the first two cycles
    naac = table(["Cycle", "Year", "Grade", "CGPA"], [("First cycle", "2000", "Three Star", NA), ("Second cycle", "2007", "A", NA), ("Third cycle", "2016", "A", "3.32"), ("Fourth cycle", "2024", "<strong>A++</strong>", "<strong>3.71</strong>")])
    yrs = sorted({y for y, u in IQAC_MINUTES} | {y for y, u in IQAC_ATR}, reverse=True)
    mn = dict(IQAC_MINUTES); at = dict(IQAC_ATR)
    mrows = "".join(f"<tr><td>{y}</td><td>{xa(mn[y], 'Minutes') if y in mn else '—'}</td><td>{xa(at[y], 'Action taken report') if y in at else '—'}</td></tr>" for y in yrs)
    certs = "".join(f'<figure data-lightbox><img src="{u if u.startswith("{R}") else U + u[9:]}" alt="NAAC certificate {e(t)}" loading="lazy"><figcaption class="meta" style="padding:8px 12px;background:#fff">{e(t)}</figcaption></figure>' for t, u in [NAAC_CERT_2024] + list(NAAC_CERTS))
    body = page_hero("IQAC, NAAC and rankings", ["IQAC"], "The Internal Quality Assurance Cell makes quality part of the college's everyday work.", "", []) + f'''
{tabbar([("about", "IQAC"), ("initiatives", "Initiatives"), ("minutes", "Minutes and ATR"), ("policies", "Policies"), ("feedback", "Feedback"), ("naac", "NAAC"), ("ssr", "SSR"), ("aqar", "AQAR"), ("rankings", "KIRF")])}
<section class="section"><div class="wrap">
<div class="panel" id="about"><div class="split"><div><div class="eyebrow">IQAC</div><h2>Internal Quality Assurance Cell</h2>
<p>The IQAC works to ensure and improve the quality of teaching and of the college's processes. It builds ways to assess, monitor and improve academic programmes and administration continuously, with students, parents, teachers and employers.</p>
<p><strong>Vision:</strong> a culture of continuous improvement and excellence, supported by internal and external stakeholders.</p>
<p><strong>Coordinator:</strong> {plink("Dr. Anju T. R.")}. <a href="{{R}}governance/iqac.html">IQAC members</a></p></div>
<div class="card"><h3>NAAC A++ in the fourth cycle</h3>{naac}<p class="meta" style="margin-top:12px">CGPA 3.71 in 2024, the highest grade in Idukki district.</p></div></div></div>
<div class="panel" id="initiatives"><div class="eyebrow">Initiatives</div><h2>What the IQAC does</h2><ul class="ticks" style="columns:2 320px">{"".join(f"<li>{e(x)}</li>" for x in IQAC_INITIATIVES)}</ul>{todo("Strategic plan, audit reports (academic, administrative, gender and green audits) and institutional distinctiveness. These pages on the current website are empty.")}</div>
<div class="panel" id="minutes"><div class="eyebrow">Meetings</div><h2>Minutes and action taken reports</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th>Year</th><th>Minutes</th><th>Action taken report</th></tr></thead><tbody>{mrows}</tbody></table></div></div>
<div class="panel" id="policies"><div class="eyebrow">Policies</div><h2>Policies and best practices</h2>
<p>All the college's policies are in one document, <a href="{{R}}{_DP.POLICIES_PDF}" target="_blank" rel="noopener">Newman College Policies</a> <span class="ftype">PDF</span> (June 2022, revised). Each policy below opens the document at its page.</p>
<ol class="policy-list">{"".join(f'<li><a href="{B.policy_url(pg)}" target="_blank" rel="noopener">{e(t)}</a> <span class="meta">page {pg}</span></li>' for t, pg in _DP.POLICIES)}</ol>
<h3 style="margin-top:22px">Best practices</h3>{docs(BEST_PRACTICES)}{todo("A one-paragraph summary of each best practice, so readers need not open the PDFs.")}</div>
<div class="panel" id="feedback"><div class="eyebrow">Feedback</div><h2>Stakeholder feedback</h2>{ticks(FEEDBACK_PROCESS)}
<div class="grid g2" style="margin-top:20px"><div class="card"><h3>Feedback analysis</h3>{docs(FEEDBACK_ANALYSIS)}</div><div class="card"><h3>IQAC action taken reports</h3>{docs(FEEDBACK_ATR)}</div>
<div class="card"><h3>Department action taken reports</h3>{docs(FEEDBACK_DEPT_ATR)}</div><div class="card"><h3>Sample feedback forms</h3>{docs(FEEDBACK_SAMPLES)}</div></div>
{todo("Student Satisfaction Survey reports 2018–2023 and online feedback forms.")}</div>
<div class="panel" id="naac"><div class="eyebrow">Accreditation</div><h2>NAAC</h2>{naac}<div class="update" style="margin-top:18px"><b>Excellentia Award</b><span>Presented by Dr. R. Bindu, Minister for Higher Education, Kerala, for A++ (CGPA 3.71) in the fourth NAAC cycle (September 2025).</span></div>
<h3 style="margin-top:22px">Certificates</h3><div class="gal">{certs}</div>
<h3 style="margin-top:22px">Peer team and IIQA</h3>{docs(PEER_TEAM + IIQA)}<p class="meta">To be added: {", ".join(IIQA_MISSING)}; NAAC Steering Committee.</p></div>
<div class="panel" id="ssr"><div class="eyebrow">Self study</div><h2>Self Study Reports</h2>{docs(SSR)}</div>
<div class="panel" id="aqar"><div class="eyebrow">Annual reports</div><h2>Annual Quality Assurance Reports</h2>{todo("AQARs for each year.")}</div>
<div class="panel" id="rankings"><div class="eyebrow">Ranking</div><h2>KIRF</h2><div class="grid g2">
<div class="card"><h3>KIRF 2025: 21st rank</h3><p class="meta">Kerala Institutional Ranking Framework, announced in March 2026.</p><a class="btn" href="{{R}}news/newman-college-excels-in-kirf-ranking.html">Read the news</a></div></div>
<p class="meta" style="margin-top:14px">The college's NIRF results and reports are on the <a href="{{R}}nirf.html">NIRF page</a>.</p></div>
</div></section>'''
    layout("iqac.html", "IQAC, NAAC and rankings", body, "iqac", search_text="IQAC NAAC A++ AQAR SSR NIRF KIRF minutes action taken report feedback best practices policies initiatives")

# ---------------------------------------------------------------- campus life, library, alumni
def build_campus():
    cf = {n: (d, c) for n, d, c in CLUBS_FULL}
    def club_card(n):
        if n in centres_2701.ELSEWHERE:
            summ, page, tf = centres_2701.ELSEWHERE[n]
            return (f'<div class="fac-card club-card"><h3><a href="{{R}}{page}">{e(n)}</a></h3><p>{e(summ)}</p><p class="meta" style="margin:0">{tf_first(tf)}</p></div>')
        d, c = cf.get(n, ([], ""))
        lead = tf_first(CLUB_TF.get(n, n)) or ((plink(c.split(" (")[0]) if "," not in c and ":" not in c else e(c)) if c else "")
        summ = club_summary(n, d)
        return (f'<div class="fac-card club-card"><h3><a href="{{R}}clubs/{B.club_slug(n)}.html">{e(n)}</a></h3>'
                + (f'<p>{e(summ)}</p>' if summ else "") + (f'<p class="meta" style="margin:0">{lead}</p>' if lead else "") + "</div>")
    clubs = "".join(f'<h3 class="club-group"{' id="centres"' if g.startswith("Study") else ""}>{e(g)} <span class="meta">({len(ns)})</span></h3><div class="grid g3">' + "".join(club_card(n) for n in ns) + "</div>" for g, ns in CLUB_GROUPS)
    body = page_hero("Campus life", ["Campus Life"], "NCC, NSS, sports, clubs, student support and a 26-acre campus in the Western Ghats.", U + "2024/02/DSC03072-2.jpg") + f'''
<section class="section" id="ncc"><div class="wrap split"><div><div class="eyebrow">National Cadet Corps</div><h2>NCC unit, since {NCC["est"]}</h2><p><strong>Strength:</strong> {NCC["strength"]}. <strong>Officer:</strong> {e(NCC["officer"])}</p><h3>Achievements</h3>{ticks(NCC["achievements"] + ["The NCC band (women's and men's teams) performed in New Delhi at the Republic Day celebrations of 2025 and 2026."])}<div class="btn-row"><a class="btn" href="{{R}}clubs/ncc.html">NCC page and the band</a></div></div>
<div>{B.club_photo(*CLUB_PHOTOS["ncc"][0])}<h3 style="margin-top:20px">Community service</h3>{ticks(NCC["activities"])}</div></div></section>
<section class="section soft" id="nss"><div class="wrap split"><div><div class="eyebrow">National Service Scheme</div><h2>NSS</h2><p>{e(NSS["intro"])}</p>{ticks(NSS["facts"])}{B.club_photo(*CLUB_PHOTOS["nss"][0])}<p style="margin-top:14px"><a href="{{R}}clubs/nss.html">NSS page: news and activities</a></p>{B.policy_ref("Extension and Outreach Policy")}</div>
<div><div class="eyebrow">Student research</div><h2>UGC STRIDE</h2><p>100 undergraduate research fellows took part in the college's UGC STRIDE project on sustainability in the Western Ghats.</p><a href="{{R}}research.html#stride">About the project</a></div></div></section>
<section class="section" id="clubs"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Student activities</div><h2>Clubs, forums and study centres</h2></div><a href="{{R}}cells.html">Cells and committees</a></div>{clubs}</div></section>
<section class="section soft" id="placement"><div class="wrap"><div class="sec-head"><div><div class="eyebrow">Careers</div><h2>Placement cell</h2><p>{e(CELLS_FULL[-1][2])}</p></div><a class="btn ghost" href="{{R}}cells.html#placement">Placement cell</a></div>
<h3>Recruiters</h3><div class="recruiters wide">{"".join(B.recruiter_tile(x) for x in RECRUITERS)}</div>
<h3 style="margin-top:28px">Recent placements</h3><ul class="ticks cols">{"".join(f"<li><b>{e(y)}</b>: " + ", ".join(f"{co} ({sum(len(pp) for yy, cc, t, pp, i, g in PLACEMENTS if yy == y and cc == co)})" for co in dict.fromkeys(co for yr, co, t, ppl, img, ig in PLACEMENTS if yr == y)) + "</li>" for y in dict.fromkeys(yr for yr, co, t, ppl, img, ig in PLACEMENTS))}</ul><p style="margin-top:12px"><a href="{{R}}cells.html#placement">Names and posters</a></p></div></section>'''
    layout("campus-life.html", "Campus life", body, "campus")

def build_library():
    L = LIBRARY
    st = "".join(f"<div class='stat'><b>{v}</b><span>{k}</span></div>" for k, v in L["collection"])
    er = "".join(f"<li><strong>{e(a)}:</strong> {e(b)}</li>" for a, b in L["eresources"])
    links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in L["links"])
    body = page_hero("Newman College Library", ['<a href="{R}facilities.html">Facilities</a>', "Library"], "50,431 books, digital resources and a research scholars' hub.", "", ["LIBSOFT", "N-LIST", "DELNET"]) + f'''
<section class="section"><div class="wrap"><div class="stats" style="grid-template-columns:repeat(4,1fr)">{st}</div>
<div class="btn-row"><a class="btn" href="{COLLEGE["opac"]}" target="_blank" rel="noopener">Search the catalogue ↗</a><a class="btn ghost" href="{COLLEGE["digital_library"]}" target="_blank" rel="noopener">Digital library ↗</a></div></div></section>
<section class="section soft"><div class="wrap split"><div><div class="eyebrow">Collection and sections</div><h2>Sections</h2>{ticks(L["sections"])}<h3 style="margin-top:20px">Automation</h3>{ticks(L["automation"])}</div>
<div><div class="eyebrow">Digital</div><h2>E-resources</h2><ul class="ticks">{er}</ul><h3 style="margin-top:20px">Theses and catalogues</h3><ul class="ticks">{links}</ul></div></div></section>
<section class="section"><div class="wrap split"><div><div class="eyebrow">Services</div><h2>Library services</h2>{ticks(L["services"])}{B.policy_ref("Library Policy")}</div><div><h2>Staff</h2><p><strong>Librarian:</strong> {e(L["librarian"])}</p>{todo("Working hours and seating capacity.")}</div></div></section>'''
    layout("library.html", "Library", body, "campus", search_text="Library books journals LIBSOFT OPAC N-LIST DELNET e-resources Shodhganga librarian")

def build_alumni():
    voices = "".join(f'<div class="card" style="text-align:center">{avatar(n, "")}<h3 style="font-size:1rem">{e(n)}</h3><p class="meta" style="margin:0">{e(r)}</p></div>' for n, r in TESTIMONIALS)
    body = page_hero("Alumni: Newmanites", ["Alumni"], "The Newman College Alumni Association, inaugurated on 9 February 2002 by Dr. D. Babu Paul IAS.") + f'''
<section class="section"><div class="wrap split"><div><div class="eyebrow">Association</div><h2>Newmanites around the world</h2><p>The Alumni Association carries Newman's legacy of unity and service, with members across the world.</p>
<div id="portal" class="card" style="margin-top:20px"><h3>Alumni portal</h3><p class="meta">Registration and login for alumni.</p>
{todo("Connect the alumni registration and login, and add office bearers of the association.")}<p style="margin-top:12px">{xa(U + "2023/09/alumni-newsletter.pdf", "Alumni newsletter")}</p></div>{B.policy_ref("Alumni Relations Policy")}</div>
<div><h3>Alumni news</h3>{B.ach_list([a for a in B.ACHIEVEMENTS if a["kind"] == "alumni"])}<div style="margin-top:18px">{todo("Prominent alumni with photographs and positions.")}</div><h3 style="margin-top:22px">Voices from our community</h3><div class="grid g2">{voices}</div></div></div></section>'''
    layout("alumni.html", "Alumni", body, "about")

# ---------------------------------------------------------------- achievements
def _stu_cat(a):
    t = (a["title"] + " " + a["text"]).lower()
    if a["kind"] == "sports": return "Sports"
    if a.get("club"): return B.CLUB_NAME[a["club"]]
    if "rank holder" in t or "rank" in a["title"].lower(): return "University ranks"
    if "placement" in t: return "Placement"
    if "scholarship" in t: return "Scholarships"
    return "Competitions and awards"

def _fac_cat(a):
    t = (a["title"] + " " + a["text"]).lower()
    if "phd" in t: return "PhD awarded"
    if "patent" in t: return "Patents"
    if "years of service" in t: return "Service"
    if "issue" in t and "released" in t: return "Publications"
    if "₹" in t or "award" in t or "grant" in t or "competition" in t: return "Awards and grants"
    return "Recognition"

def _ach_table(items, catf, cat_label, key):
    rows = ""
    for a in items:
        dn = DEPARTMENTS[a["dept"]]["name"] if a["dept"] else "College-wide"
        dcell = f'<a href="{{R}}departments/{a["dept"]}.html">{e(dn)}</a>' if a["dept"] else e(dn)
        cat = catf(a)
        ccell = f'<a href="{{R}}clubs/{a["club"]}.html">{e(cat)}</a>' if a.get("club") else e(cat)
        rows += (f'<tr data-d="{a["date"]}" data-t="{e(a["title"].lower())}" data-dn="{e(dn.lower())}" data-c="{e(cat.lower())}" data-dept="{a["dept"] or "college"}" data-cat="{e(cat)}">'
                 f'<td class="sn"></td><td class="nowrap">{long_date(a["date"])}</td><td><a href="{{R}}{a["href"]}"><b>{e(a["title"])}</b></a><p class="meta" style="margin:4px 0 0">{e(a["text"])}</p></td><td>{dcell}</td><td>{ccell}</td></tr>')
    depts = sorted({a["dept"] for a in items if a["dept"]}, key=lambda s: DEPARTMENTS[s]["name"])
    dopts = "".join(f'<option value="{s}">{e(DEPARTMENTS[s]["name"])}</option>' for s in depts) + ('<option value="college">College-wide</option>' if any(not a["dept"] for a in items) else "")
    cats = sorted({catf(a) for a in items})
    copts = "".join(f"<option>{e(c)}</option>" for c in cats)
    return f'''<div class="ftable"><div class="tools"><input type="search" data-q placeholder="Search names, events or prizes" aria-label="Search achievements">
<select data-f="dept" aria-label="Department"><option value="">All departments</option>{dopts}</select>
<select data-f="cat" aria-label="{cat_label}"><option value="">All {"categories" if cat_label == "Category" else cat_label.lower() + "s"}</option>{copts}</select>
<select data-sortby aria-label="Sort"><option value="d:desc">Newest first</option><option value="d:asc">Oldest first</option><option value="t:asc">Title, A–Z</option><option value="dn:asc">Department, A–Z</option><option value="c:asc">{cat_label}, A–Z</option></select>
<button class="btn ghost" type="button" data-csv="newman-{key}-achievements">Download CSV</button><span class="cnt"><b data-count>0</b> shown</span></div>
<div class="tbl-wrap"><table class="tbl ach-tbl"><thead><tr><th style="width:52px">No.</th><th data-sort data-date>Date</th><th data-sort>Achievement</th><th data-sort>Department</th><th data-sort>{cat_label}</th></tr></thead>
<tbody>{rows}<tr class="empty"><td colspan="5">Nothing matches this selection.</td></tr></tbody></table></div></div>'''

def build_achievements():
    A = B.ACHIEVEMENTS
    stu = [a for a in A if a["kind"] in ("students", "sports")]
    fac = [a for a in A if a["kind"] == "faculty"]
    inst = [a for a in A if a["kind"] == "institutional"]
    alu = [a for a in A if a["kind"] == "alumni"]
    recog = '<h3 style="margin-top:26px">Recognition</h3>' + ticks(["NAAC A++ with CGPA 3.71 in the fourth cycle (2024).", "UGC Sections 2(f) and 12(B); DBT Star College; UGC Paramarsh mentor institution; DST-FIST; RUSA; UGC STRIDE.", "Best NCC unit, Kerala & Lakshadweep Directorate (2018, 2019)."])
    tabs = [("students", f"Students ({len(stu)})"), ("faculty", f"Faculty ({len(fac)})"), ("institutional", "Institutional"), ("alumni", "Alumni")]
    body = page_hero("Achievements", ['<a href="{R}about.html">About</a>', "Achievements"], "Prizes, ranks, medals, PhDs, patents and awards won by Newman students and teachers. Search, filter by department or category, and sort.") + f'''
{tabbar(tabs)}<section class="section"><div class="wrap">
<div class="panel" id="students"><div class="eyebrow">Students, including sports, NCC and clubs</div><h2>Student Achievements</h2><p style="margin:-4px 0 14px">For MG University ranks, see <a href="{{R}}rank-holders.html">University rank holders</a>: {sum(1 for r in RANK_HOLDERS if r[0] == "UG")} UG and {sum(1 for r in RANK_HOLDERS if r[0] == "PG")} PG rank holders since 2020.</p>{_ach_table(stu, _stu_cat, "Category", "student")}
<p class="note" style="margin-top:10px">Sports achievements are also listed by the <a href="{{R}}departments/physical-education.html">Department of Physical Education</a>; club achievements appear on each <a href="{{R}}campus-life.html#clubs">club's page</a>.</p></div>
<div class="panel" id="faculty"><div class="eyebrow">Teachers</div><h2>Faculty Achievements</h2>{_ach_table(fac, _fac_cat, "Type", "faculty")}</div>
<div class="panel" id="institutional"><div class="eyebrow">The college</div><h2>Institutional</h2>{B.ach_list(inst) if inst else todo("To be added.")}{recog}</div>
<div class="panel" id="alumni"><div class="eyebrow">Alumni</div><h2>Alumni</h2>{B.ach_list(alu) if alu else todo("To be added.")}<p style="margin-top:14px"><a href="{{R}}alumni.html">Alumni association</a></p></div>
<p class="note" style="margin-top:22px">From the college's News and Events, its Instagram page (posts up to 25 November 2026) and news reports.</p></div></section>'''
    layout("achievements.html", "Achievements", body, "about", search_text="Achievements awards prizes medals PhD ranks student faculty " + " ".join(a["title"] + " " + a["text"] for a in A))

# ---------------------------------------------------------------- clubs
def build_clubs():
    std = {n: (d, c) for n, d, c in CLUBS_FULL}
    _links = lambda ns: "".join(f'<li><a href="{{R}}clubs/{s}.html">{e(n)}</a></li>' for s, n in ns)
    _ctr = [(s, n) for s, n in B.CLUB_LIST + B.CENTRE_LIST if n in centres_2701.STUDY_CENTRES]
    side_list = _links([x for x in B.CLUB_LIST + B.CENTRE_LIST if x not in _ctr])
    _ctr.sort(key=lambda x: centres_2701.STUDY_CENTRES.index(x[1]))
    side_centres = _links(_ctr) + "".join(f'<li><a href="{{R}}{p}">{e(n)}</a></li>' for n, (_, p, _t) in centres_2701.ELSEWHERE.items())
    for slug, name in B.CLUB_LIST + B.CENTRE_LIST:
        centre = centres_2701.CENTRES.get(name)
        achs = B.club_achievements(slug)
        photos = CLUB_PHOTOS.get(slug, [])
        lead_ph = B.club_photo(*photos[0], cls="cphoto lead-photo") if photos else ""
        more_ph = ('<section style="margin-top:34px"><h2>Photos</h2><div class="cphotos">' + "".join(B.club_photo(*x) for x in photos[1:]) + "</div></section>") if len(photos) > 1 else ""
        social = f'<div class="box"><h2 class="bh">Follow</h2><p style="margin:0"><a href="{SOCIAL[slug]}" target="_blank" rel="noopener">Instagram: @{SOCIAL[slug].rstrip("/").split("/")[-1]}</a></p></div>' if slug in SOCIAL else ""
        vids = [v for v in gallery_video_list() if slug in v.get("clubs", ())]
        if vids:
            more_ph += ('<section id="videos" style="margin-top:34px"><h2>Videos</h2><div class="vids">' + "".join(video_card(v, len(vids) == 1, where=False) for v in vids) + "</div></section>")
        ach_html = B.ach_list(achs) if achs else todo("Prizes and recognition won by members of the club.")
        ach_sec = (B.cell_updates(centre[0], '<section id="news" style="margin-top:34px"><h2>News and Activities</h2>', 10) if centre else
                   f'<section id="achievements" style="margin-top:34px"><h2>Achievements</h2>{ach_html}<p class="note" style="margin-top:8px"><a href="{{R}}achievements.html#students">All student achievements</a></p>')
        ach_sec += "</section>" if ach_sec else ""
        if not centre:            # events and notices marked with the club in the admin
            _ev = B.cell_updates(slug, '<section id="events" style="margin-top:34px"><h2>Events and Notices</h2>', 8, "club", ("achievement",))
            ach_sec = (_ev + "</section>" if _ev else "") + ach_sec
        extra = ""; coord = ""
        if slug == "ncc":
            sub = f"National Cadet Corps unit of Newman College since {NCC['est']}: {NCC['strength']}."
            about = f'<p><strong>Associate NCC Officer:</strong> {plink("Capt. Prageesh C. Mathew")} (Department of Commerce), since 2011. <strong>Strength:</strong> {NCC["strength"]}.</p>' + ticks(NCC["achievements"])
            ev = "".join(f'<div class="card band-ev"><span class="pill gold">{e(B.long_date(d))}</span><h3 style="margin-top:10px">{e(t)}</h3><p style="margin:0">{e(x)}</p></div>' for d, t, x in NCC_BAND["events"])
            news = "".join(f'<li><span class="pill">{e(B.long_date(d))}</span><b>{e(t)}</b>{e(x)}</li>' for d, t, x in NCC_NEWS)
            cadets = "".join(f"<li><b>{e(y)}:</b> {e(n)}, who {e(w)}</li>" for y, n, w in NCC_BEST_CADETS)
            extra = f'''<section id="news" style="margin-top:34px"><h2>News</h2><ul class="news-list">{news}</ul>
<h3 style="margin-top:22px">Mar George Punnakkottil Award for the Best Cadet</h3><ul class="ticks">{cadets}</ul></section>
<section id="band" style="margin-top:34px"><div class="eyebrow">Women's and men's band teams</div><h2>NCC Band</h2><p class="lead">{e(NCC_BAND["intro"])}</p><div class="grid g2" style="margin-top:16px">{ev}</div>
{todo("Photos and videos of the band, names of the band masters and the size of the men's team.")}</section>
<section style="margin-top:34px"><h2>Community Service</h2>{ticks(NCC["activities"])}</section>'''
            coord = plink("Capt. Prageesh C. Mathew") + "<br><span class=meta>Associate NCC Officer</span>"
        elif slug == "nss":
            sub = "National Service Scheme Units 29 A and B: community service by student volunteers."
            coord = "<br>".join(plink(n) for n in NSS["officers"]) + "<br><span class=meta>Programme Officers</span>"
            about = f'<p>{e(NSS["intro"])}</p>' + ticks(NSS["facts"])
            news = "".join(f'<li><span class="pill">{e(B.long_date(d))}</span><b>{e(t)}</b>{e(x)}</li>' for d, t, x in NSS_NEWS)
            extra = f'<section id="news" style="margin-top:34px"><h2>News and Activities</h2><ul class="news-list">{news}</ul><p class="note" style="margin-top:10px">From the unit&rsquo;s Instagram page, <a href="{SOCIAL["nss"]}" target="_blank" rel="noopener">@newman_nss</a>.</p></section>' 
        else:
            d, c = std.get(name, (centre[3] if centre else [], ""))
            bl = club_bullets(name, d)
            sub = club_summary(name, d) or f"{name} of Newman College, Thodupuzha."
            about = ((f'<p class="lead">{e(CLUB_ABOUT[name])}</p>' if name in CLUB_ABOUT else "") + (ticks(bl) if bl else "")) or todo("What the club does, its activities and events.")
            if tf_members(CLUB_TF.get(name, name)):
                coord = tf_lines(CLUB_TF.get(name, name))
            elif c:
                coord = (plink(c.split(" (")[0]) + (f'<br><span class="meta">{e(c.split(" (")[1].rstrip(")"))}</span>' if " (" in c else "")) if "," not in c and ":" not in c else e(c)
        if not coord: coord = '<span class="todo-inline">To be added</span>'
        body = page_hero(name, ['<a href="{R}campus-life.html">Campus Life</a>', '<a href="{R}campus-life.html#centres">Study centres</a>' if name in centres_2701.STUDY_CENTRES else '<a href="{R}campus-life.html#clubs">Clubs</a>', name], sub) + f'''
<section class="section"><div class="wrap split" style="grid-template-columns:minmax(0,2.2fr) minmax(0,1fr)"><div>
{lead_ph}<section{' style="margin-top:28px"' if lead_ph else ""}><h2>About</h2>{about}</section>{extra}{more_ph}
{ach_sec}</div>
<aside class="side"><div class="box"><h2 class="bh">{"Programme Officers" if slug == "nss" else "Staff Adviser" if name == "Student Union" else "In Charge, 2026–27" if centre or name in centres_2701.STUDY_CENTRES else "Coordinators" if "<br>" in coord or ", " in coord else "Coordinator"}</h2><p style="margin:0">{coord}</p></div>{social}<div class="box"><h2 class="bh">{"Study Centres" if name in centres_2701.STUDY_CENTRES else "Clubs and Forums"}</h2><ul class="side-links">{side_centres if name in centres_2701.STUDY_CENTRES else side_list}</ul></div></aside></div></section>'''
        layout(f"clubs/{slug}.html", name, body, "campus", search_text=f"{name} {'centre' if centre else 'club'} " + " ".join(a["title"] for a in achs) + (" NCC band Republic Day parade Delhi women's band men's band" if slug == "ncc" else ""))

# ---------------------------------------------------------------- main

def build_tenders_page():
    items = "".join(f'<li><div class="date"><b>{e(when.split()[0][:3])}</b><span>{e(when.split()[-1])}</span></div><div><a href="{{R}}news/{G.tender_slug(t)}.html">{e(t)}</a></div></li>' for when, t, u in TENDERS)
    body = page_hero("Tenders", ['<a href="{R}notices.html">Notices</a>', "Tenders"], "Tender invitations from Newman College.") + f'''
<section class="section"><div class="wrap" style="max-width:860px"><div class="card"><h2>Tender invitations</h2><ul class="ann">{items}</ul></div></div></section>'''
    layout("tenders.html", "Tenders", body, "notices", search_text="Tenders tender invitations quotations " + " ".join(t for w, t, u in TENDERS))


def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    src = os.path.dirname(os.path.abspath(__file__))
    import rcssmin, rjsmin
    with open(os.path.join(src, "assets", "style.css"), encoding="utf-8") as f:
        css = f.read()
    with open(os.path.join(src, "assets", "main.js"), encoding="utf-8") as f:
        js = f.read()
    with open(os.path.join(OUT, "assets", "style.css"), "w", encoding="utf-8") as f:
        f.write(rcssmin.cssmin(css))
    with open(os.path.join(OUT, "assets", "main.js"), "w", encoding="utf-8") as f:
        f.write(rjsmin.jsmin(js))
    for js_name in ("ask.js", "explore.js"):   # "Ask Newman", loaded on demand; the explore pages' script, loaded only on them
        with open(os.path.join(src, "assets", js_name), encoding="utf-8") as f:
            js_text = f.read()
        with open(os.path.join(OUT, "assets", js_name), "w", encoding="utf-8") as f:
            f.write(rjsmin.jsmin(js_text))
    with open(os.path.join(src, "assets", "a11y-init.js"), encoding="utf-8") as f:
        a11y = f.read()
    with open(os.path.join(OUT, "assets", "a11y-init.js"), "w", encoding="utf-8") as f:
        f.write(rjsmin.jsmin(a11y))
    for d in ("photos", "fonts", "icons", "uploads", "recruiters", "docs", "video"):
        if os.path.isdir(os.path.join(src, "assets", d)):
            shutil.copytree(os.path.join(src, "assets", d), os.path.join(OUT, "assets", d), ignore=shutil.ignore_patterns("aliases.json", "portraits.json", "*.gs.pdf"))
    for fn in ("og-image.jpg",):
        if os.path.isfile(os.path.join(src, "assets", fn)):
            shutil.copy(os.path.join(src, "assets", fn), os.path.join(OUT, "assets", fn))
    if os.path.isfile(os.path.join(src, "assets", "icons", "favicon.ico")):
        shutil.copy(os.path.join(src, "assets", "icons", "favicon.ico"), os.path.join(OUT, "favicon.ico"))
    db_content.apply(B, sys.modules[__name__])   # teachers, profiles, staff and items from the admin panel, if a snapshot exists
    import notice_thumbs                          # pictures of the posters and PDFs attached to notices
    B.NOTICE_FILES.update(db_content.notice_files())
    B.NOTICE_THUMBS.update(notice_thumbs.make(OUT, B.NOTICE_FILES))
    B.mark_research_guides()                     # "Research Guide" on the cards of every teacher named as a guide
    _allpubs = collect_pubs()
    for s in ORDER:
        DEPARTMENTS[s]["publications"] = [dict(p, authors=p["authors"] or (p["via"][0] if p["via"] else "")) for p in _allpubs
                                          if p["dept"] == s and not B.before_joining(p)]   # a teacher's papers from before joining: on the profile only
    B.build_home(); B.build_about(); build_admin(); G.build_governance_pages(); build_academics(); B.build_departments_index()
    for s in ORDER: B.dept_page(s)
    for i in range(len(SCHOOLS_FULL)): B.build_school(i)
    for s in ORDER:
        for f in DEPARTMENTS[s]["faculty"]:
            B.build_faculty_profile(f, s)
    B.build_faculty(); B.build_research(); build_publications(); build_innovation()
    build_exams(); build_exam_notifications(); build_exam_calendar(); build_timetables(); build_exam_fees(); build_exam_applications(); build_exam_faq(); build_internal_evaluation()
    build_admissions(); build_iqac(); G.build_nirf(); G.build_rti(); G.build_tenders(); build_tenders_page(); build_campus(); build_facilities(); build_cells(); build_scholarships(); build_portals(); build_gallery()
    build_library(); build_alumni(); build_retired(); build_succession(); build_rank_holders(); build_achievements(); build_clubs(); build_news(); build_news_pages(); build_csv_notices(); build_insta_news(); build_insta_more(); build_notices()
    X.build_programme_finder(); X.build_campus_tour()
    L.build_contact(); L.build_grievance(); B.build_notes(); L.build_privacy(); L.build_terms(); L.build_accessibility(); L.build_sitemap_page(); L.build_404()
    db_content.build_pages(B, sys.modules[__name__])
    import pages_profile_update; pages_profile_update.build(OUT, os.path.dirname(os.path.abspath(__file__)))   # teachers' profile form (personal links)
    B.build_search_index()
    B.build_ask_data()                          # after build_home, which collects the notices
    L.build_server_files()
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("pages:", len(B.PAGES))
    if B.seo.MISSING:
        print("still loaded from the old website:", len(B.seo.MISSING), sorted(B.seo.MISSING)[:10])

if __name__ == "__main__":
    main()

