"""Governance (under About): one page per body, with a navigation strip at the top of each page.
Also the NIRF page, the simplified RTI page and the tender notices that used to sit under Disclosures."""
import json, re
import build as B
from build import (e, page_hero, todo, ticks, layout, table, gov_card, fac_slug, xa, _nk, DEPARTMENTS, ORDER,
                   MANAGING_COUNCIL, MANAGING_BOARD, COLLEGE_COUNCIL, IQAC_MEMBERS, BOS_EXTERNAL, BOS_FUNCTIONS, bos_boards,
                   COLLEGE, U)
from data_pages import CODE_OF_CONDUCT, RTI, NIRF, NIRF_RESULTS, TENDERS
from committees_2627 import COMMITTEES
from cells_2701 import TAG_OF
from committees_view import canon, mem_rows, all_names, split_note


def plink(n):
    from pages_v4 import plink as _p
    return _p(n)

# The strip shown at the top of every governance page: (address, label)
GOV = [("governance.html", "Overview"), ("governance/managing-council.html", "Managing Council"), ("governance/managing-board.html", "Managing Board"),
       ("governance/college-council.html", "College Council"), ("governance/iqac.html", "IQAC"), ("governance/committees.html", "Committees and cells"),
       ("governance/code-of-conduct.html", "Code of conduct"), ("governance/autonomy.html", "Bodies for autonomy")]

# Bodies an autonomous college must have. Each has its own page under governance/ (or elsewhere, for the examination office).
AUTONOMY = [
    ("governing-body", "Governing Body", True, "Exists as the Managing Council, which already includes nominees of Mahatma Gandhi University and the Government of Kerala. To be reconstituted as the UGC regulations for autonomous colleges require.", "governance/managing-council.html"),
    ("academic-council", "Academic Council", False, "Approves curricula, regulations, new programmes and schemes of evaluation.", None),
    ("boards-of-studies", "Boards of Studies", False, "One for each subject: frames syllabi and courses and recommends panels of examiners.", None),
    ("finance-committee", "Finance Committee", False, "Prepares budget estimates and oversees the college's finances.", None),
    ("controller-of-examinations", "Office of the Controller of Examinations", False, "Conducts examinations and publishes results and certificates.", "examinations.html"),
    ("iqac", "Internal Quality Assurance Cell", True, "Exists, and continues as the college's quality assurance body.", "governance/iqac.html"),
]

# Old in-page addresses of the single governance page, sent to the new pages
OLD_ANCHORS = {"governing-body": "governance/managing-council.html", "managing-board": "governance/managing-board.html",
               "college-council": "governance/college-council.html", "iqac": "governance/iqac.html", "statutory": "governance/autonomy.html",
               "bos": "governance/boards-of-studies.html", "committees": "governance/committees.html"}

FAC_BY_DISPLAY = {"Prof. Dr. Jenni K. Alex": "Prof. Dr. Jenni K. Alex", "Rev. Fr. Benson N. Antony": "Fr. Benson N. Antony", "Dr. Radhu S.": None}


def fac_of(n):
    return next((f["name"] for s in DEPARTMENTS for f in DEPARTMENTS[s]["faculty"] if _nk(f["name"]) == _nk(n)), None)


def strip(current):
    links = "".join(f'<a href="{{R}}{u}"{" aria-current=page" if u == current else ""}>{e(t)}</a>' for u, t in GOV)
    return f'<nav class="subnav" aria-label="Governance"><div class="wrap">{links}</div></nav>'


def gov_page(url, title, sub, content, current=None, crumbs_extra=None, desc="", search_text=None):
    crumbs = ['<a href="{R}about.html">About</a>'] + (['<a href="{R}governance.html">Governance</a>'] if url != "governance.html" else []) + (crumbs_extra or []) + [title if url != "governance.html" else "Governance"]
    if not content.lstrip().startswith("<h2") and not re.match(r"\s*<(p|span)[^>]*>[^<]*(</p>|</span>)?\s*<h2", content):
        content = f'<h2 class="vh">{e(title)}</h2>' + content     # keeps heading levels in order for screen readers
    body = page_hero(title, crumbs, sub) + strip(current or url) + f'<section class="section"><div class="wrap">{content}</div></section>'
    layout(url, title, body, "about", desc=desc, search_text=search_text)


def source_note(text="From the college Handbook &amp; Calendar 2026–27."):
    return f'<p class="note" style="margin-top:18px">{text}</p>'


def people_html(names):
    """Names, each linked to the teacher's profile when it is one."""
    out = []
    for n in names:
        shown, slug = canon(n)
        base, note = split_note(shown)
        out.append((f'<a href="{{R}}faculty/{slug}.html">{e(base)}</a>' if slug else e(base)) + (f" ({e(note)})" if note else ""))
    return ", ".join(out)


def roles_html(ms):
    return "".join(f'<span class="cm-line">' + (f'<span class="cm-role">{e(r)}:</span> ' if r else "") + f'{people_html(ns)}</span>' for r, ns in mem_rows(ms))


def task_force_html():
    """Every committee of the 2026–27 Task Force in one table that can be searched and narrowed to a section."""
    trs = []; secs = []
    for s, gs in COMMITTEES:
        secs.append(s)
        for g, cs in gs:
            for c, ms in cs:
                grp = f'<span class="cm-grp">{e(g)}</span>' if g and g != c else ""
                trs.append(f'<tr data-sec="{e(s)}"><td class="sn"></td><td>{grp}<b>{e(c)}</b>{B.cell_updates(TAG_OF.get(c), most=3)}</td><td class="cm-mem">{roles_html(ms)}</td></tr>')
    opts = "".join(f"<option>{e(x)}</option>" for x in secs)
    pdf = "/uploads/calendars/handbook-calendar-2026-27.pdf"
    return (f'<h2 id="task-force" style="margin-top:40px">All committees, 2026–27</h2>'
            f'<p style="max-width:72ch">The Task Force for 2026–27: {len(trs)} committees, cells, clubs and forums, with their conveners, coordinators and members. '
            f'Search for a committee or a teacher, or choose a section. Each teacher&rsquo;s own roles are also on their profile page.</p>'
            f'<div class="ftable cm-table"><div class="tools"><input type="search" data-q placeholder="Search committees and names" aria-label="Search committees and names">'
            f'<select data-f="sec" aria-label="Section"><option value="">All sections</option>{opts}</select><span class="cnt"><b data-count>0</b> shown</span></div>'
            f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th style="width:52px">No.</th><th style="width:32%">Committee</th><th>Members</th></tr></thead>'
            f'<tbody>{"".join(trs)}<tr class="empty"><td colspan="3">Nothing matches this search.</td></tr></tbody></table></div></div>'
            + source_note('Research guides are on the <a href="{R}research.html">Research</a> page.'))


def build_governance_pages():
    # ---- overview
    cards = [("governance/managing-council.html", "Managing Council", "The governing body of the college, chaired by the Patron, the Bishop of Kothamangalam."),
             ("governance/managing-board.html", "Managing Board", "The board of the Corporate Educational Agency of the Eparchy of Kothamangalam."),
             ("governance/college-council.html", "College Council", "The Principal, Vice-Principals, Bursar and heads of departments."),
             ("governance/iqac.html", "Internal Quality Assurance Cell", "Members of the IQAC for 2026–27."),
             ("governance/committees.html", "Committees and cells", "Grievance redressal, anti-ragging, internal complaints and other committees."),
             ("governance/code-of-conduct.html", "Code of conduct", "Conduct expected of students, teachers and staff.")]
    cg = "".join(f'<a class="card link" href="{{R}}{u}"><h3>{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p></a>' for u, t, x in cards)
    ag = "".join(f'<a class="card link" href="{{R}}{link or "governance/" + k + ".html"}"><span class="pill {"green" if ex else "gold"}">{"Existing" if ex else "Proposed"}</span><h3 style="margin-top:10px">{e(n)}</h3><p class="meta" style="margin:0">{e(t)}</p></a>' for k, n, ex, t, link in AUTONOMY)
    hashmap = json.dumps(OLD_ANCHORS).replace("'", "&#39;")
    content = f'''<p class="lead" style="max-width:72ch">Newman College is managed by the Corporate Educational Agency of the Eparchy of Kothamangalam and governed by its Managing Council. Choose a body to see its members.</p>
<div class="grid g3" style="margin-top:22px">{cg}</div>
<div class="sec-head" style="margin-top:44px"><div><div class="eyebrow">Autonomy</div><h2>Bodies for autonomy</h2></div><p>The bodies the UGC requires of an autonomous college. <a href="{{R}}governance/autonomy.html">About these bodies</a></p></div>
<div class="grid g3">{ag}</div>
<p style="margin-top:28px">See also: <a href="{{R}}administration.html">Administration and officers</a> · <a href="{{R}}administration.html#organogram">Organogram</a></p>
<div hidden data-hash-map='{hashmap}'></div>'''
    gov_page("governance.html", "Governance", "The bodies that govern Newman College in 2026–27, and those it will form as an autonomous college.", content,
             desc="Governance of Newman College, Thodupuzha: Managing Council, Managing Board, College Council, IQAC, committees and the bodies for autonomy.",
             search_text="Governance Managing Council Governing Body Managing Board College Council IQAC committees code of conduct autonomy Academic Council Boards of Studies Finance Committee")

    # ---- Managing Council
    gb = "".join(f'<div class="gov-group"><h3>{g}</h3><div class="gov-list">'
                 + "".join(gov_card(n, r, FAC_BY_DISPLAY.get(n, fac_of(n))) if n != "To be added" else f'<div class="g"><b class="todo-inline">To be added</b><span>{e(r)}</span></div>' for n, r in m)
                 + '</div></div>' for g, m in MANAGING_COUNCIL)
    gov_page("governance/managing-council.html", "Managing Council",
             "The Managing Council governs the college. It is chaired by the Patron, the Bishop of Kothamangalam.",
             f'<p class="lead" style="max-width:72ch">Members include the Manager, the management, nominees of Mahatma Gandhi University and the Government of Kerala, former principals, and representatives of the teachers and the non-teaching staff.</p>{gb}'
             + source_note("Members for 2026–27. The name of the Mahatma Gandhi University nominee is to be added."),
             search_text="Managing Council Governing Body " + " ".join(n for g, m in MANAGING_COUNCIL for n, r in m))

    # ---- Managing Board
    mb = f'<ul class="mb-list">{"".join(f"<li>{e(n)}</li>" for n in MANAGING_BOARD)}</ul>'
    gov_page("governance/managing-board.html", "Managing Board of Colleges",
             "The board of the Corporate Educational Agency of the Eparchy of Kothamangalam, which manages the Eparchy's colleges.",
             f'<p class="lead" style="max-width:72ch">Members include clergy, principals and staff, people\'s representatives and academics.</p>{mb}',
             search_text="Managing Board Corporate Educational Agency Eparchy of Kothamangalam " + " ".join(MANAGING_BOARD))

    # ---- College Council
    cc = "".join(gov_card(n, r, fac_of(n)) for n, r in COLLEGE_COUNCIL)
    gov_page("governance/college-council.html", "College Council",
             "The Principal, the Vice-Principals, the Bursar, the heads of departments, the Librarian as Secretary, a nominated member and the Office Superintendent.",
             f'<div class="gov-list">{cc}</div>',
             search_text="College Council " + " ".join(n for n, r in COLLEGE_COUNCIL))

    # ---- IQAC members
    iq = "".join(f'<div class="gov-group"><h3>{g}</h3><div class="gov-list">{"".join(gov_card(n, r, f) for n, r, f in m)}</div></div>' for g, m in IQAC_MEMBERS)
    gov_page("governance/iqac.html", "Internal Quality Assurance Cell", "Members of the IQAC for 2026–27.",
             f'{iq}{B.cell_updates("iqac", "<h2 style=margin-top:32px>News and activities</h2>")}<div class="btn-row" style="margin-top:22px"><a class="btn" href="{{R}}iqac.html">IQAC documents: AQAR, SSR, minutes</a><a class="btn ghost" href="{{R}}nirf.html">NIRF reports</a></div>',
             search_text="IQAC Internal Quality Assurance Cell members " + " ".join(n for g, m in IQAC_MEMBERS for n, r, f in m))

    # ---- committees and cells (the organogram is not a committee: it is on the Administration page)
    com = [("Grievance Redressal Cell", "cells.html#grievance", "Concerns of students, staff and others, handled under UGC norms."),
           ("Anti-Ragging Committee", "cells.html#anti-ragging", "Prevents ragging and acts on complaints."),
           ("Internal Complaints Committee", "cells.html#icc", "Complaints of sexual harassment at the workplace."),
           ("SC/ST Cell", "cells.html#sc-st", "Support and welfare of students from Scheduled Castes and Scheduled Tribes."),
           ("Minority Cell", "cells.html#minority", "Support for students from minority communities."),
           ("OBC Cell", "cells.html#obc", "Support for students from Other Backward Classes."),
           ("Women's Cell", "cells.html#women", "Programmes for the welfare and empowerment of women students and staff."),
           ("Placement Cell", "cells.html#placement", "Campus recruitment, career guidance and training."),
           ("Research Promotion Committee", "research.html#committee", "Promotes and monitors research."),
           ("Right to Information Cell", "rti.html", "The State Public Information Officer and the Appellate Authority.")]
    cl = "".join(f'<a class="card link" href="{{R}}{u}"><h3>{e(t)}</h3><p class="meta" style="margin:0">{e(x)}</p></a>' for t, u, x in com)
    gov_page("governance/committees.html", "Committees and cells", "Statutory committees and cells, and every committee, club and forum of the college for 2026–27.",
             f'<h2>Statutory committees and cells</h2><div class="grid g3" style="margin-top:14px">{cl}</div>' + task_force_html(),
             search_text="committees cells grievance anti-ragging internal complaints committee SC ST minority OBC women placement research promotion RTI task force 2026-27 "
                         + " ".join(c for s, gs in COMMITTEES for g, cs in gs for c, ms in cs) + " " + " ".join(dict.fromkeys(canon(n)[0] for n in all_names())))

    # ---- code of conduct (moved here from Administration and Disclosures)
    conduct = '<div class="acc">' + "".join(f"<details><summary>{e(t)}</summary><div>{ticks(x)}</div></details>" for t, x in CODE_OF_CONDUCT) + "</div>" + B.policy_ref("Code of Conduct Policy")
    gov_page("governance/code-of-conduct.html", "Code of conduct", "Conduct expected of students, teachers and non-teaching staff.", conduct,
             search_text="code of conduct students teachers staff discipline rules " + " ".join(t for t, x in CODE_OF_CONDUCT))

    # ---- bodies for autonomy: one card each, each with its own page. A body published in the admin (Boards & bodies)
    # is shown as constituted, with its members and meetings; other bodies added there get a card and a page too.
    def _card(k, n, ex, t, link):
        if k in B.BODIES:
            return f'<a class="card link" href="{{R}}governance/{k}.html"><span class="pill green">Constituted</span><h3 style="margin-top:10px">{e(B.BODIES[k]["title"])}</h3><p class="meta" style="margin:0">{e(t)}</p></a>'
        return f'<a class="card link" href="{{R}}{link or "governance/" + k + ".html"}"><span class="pill {"green" if ex else "gold"}">{"Existing" if ex else "Proposed"}</span><h3 style="margin-top:10px">{e(n)}</h3><p class="meta" style="margin:0">{e(t)}</p></a>'
    others = [b for b in B.BODIES.values() if b.get("kind") == "other"]
    ag2 = "".join(_card(*a) for a in AUTONOMY) + "".join(
        f'<a class="card link" href="{{R}}governance/{b["slug"]}.html"><span class="pill green">Constituted</span><h3 style="margin-top:10px">{e(b["title"])}</h3><p class="meta" style="margin:0">{e((b.get("about") or "").strip().split(chr(10))[0][:160])}</p></a>' for b in others)
    gov_page("governance/autonomy.html", "Bodies for autonomy", "The statutory bodies the UGC requires of an autonomous college.",
             f'<p class="lead" style="max-width:72ch">Some already exist; the others will be constituted when the college becomes autonomous. Choose a body for its role and members.</p><div class="grid g3" style="margin-top:20px">{ag2}</div>',
             search_text="autonomy autonomous college statutory bodies Governing Body Academic Council Boards of Studies Finance Committee Controller of Examinations IQAC")
    for k, n, ex, t, link in AUTONOMY:
        if k in B.BODIES:
            body_page(B.BODIES[k], t)
            continue
        if link or k == "boards-of-studies":
            continue
        gov_page(f"governance/{k}.html", n, t, f'<span class="pill gold">Proposed</span><p class="lead" style="margin-top:14px;max-width:72ch">{e(t)}</p>'
                 + todo(f"Composition, members and meeting minutes of the {n}, once it is constituted."),
                 current="governance/autonomy.html", crumbs_extra=['<a href="{R}governance/autonomy.html">Bodies for autonomy</a>'], search_text=f"{n} autonomy")
    for b in others:
        body_page(b, "")

    # ---- Boards of Studies (no counts of teachers; the full Board is on each department page)
    def _ext(subj):
        named = [str(m.get("name") or "").strip() for m in (B.BODIES.get(B.bos_slug(subj)) or {}).get("members") or []]
        named = [x for x in named if x]
        return e(", ".join(named)) if named else '<span class="todo-inline">To be nominated</span>'
    rows = [(f'<a href="{{R}}departments/{s}.html#bos">{e(subj)}</a>', e(ch) if ch else '<span class="todo-inline">To be added</span>', _ext(subj))
            for s in ORDER if s != "political-science" for subj, t, ch in bos_boards(s)]
    ext = "".join(f"<li>{e(c)}{f' ({k})' if k > 1 else ''}</li>" for c, k in BOS_EXTERNAL)
    gov_page("governance/boards-of-studies.html", "Boards of Studies", "One Board for each subject, chaired by the Head of the Department.",
             f'''<span class="pill gold">Proposed</span><div class="split" style="margin-top:18px"><div><h2>Members of each Board</h2><p>The Head of the Department (Chairperson), all teachers of the subject, and these external members. The Boards in Mathematics and Statistics, in Botany and Biotechnology, and in History and Political Science also include all the teachers of the other department of each pair.</p><ul class="ticks">{ext}</ul></div>
<div><h2>What a Board does</h2>{ticks(BOS_FUNCTIONS)}</div></div>
<h2 style="margin-top:34px">Boards</h2>{table(["Board of Studies in", "Chairperson", "External members"], rows)}<p class="note" style="margin-top:10px">Each department's page lists its full Board.</p>''',
             current="governance/autonomy.html", crumbs_extra=['<a href="{R}governance/autonomy.html">Bodies for autonomy</a>'],
             search_text="Boards of Studies BoS autonomy syllabus chairperson external members")


def body_page(b, default_text):
    """The page of a body published in the admin: its role, term, members with their positions, and meetings."""
    about = [p.strip() for p in re.split(r"\n\s*\n", str(b.get("about") or "")) if p.strip()]
    lead = f'<p class="lead" style="margin-top:14px;max-width:72ch">{e(about[0] if about else default_text)}</p>' + "".join(f"<p style=\"max-width:72ch\">{e(p)}</p>" for p in about[1:])
    term = f'<p class="meta">Term: {e(b["term"].strip())}</p>' if str(b.get("term") or "").strip() else ""
    mem = [B.body_member_cells(m) for m in b.get("members") or []]
    members = (f'<h2 style="margin-top:26px">Members</h2><div class="tbl-wrap"><table class="tbl bos-tbl"><thead><tr><th style="width:48px">No.</th><th>Position</th><th>Name</th><th>Designation and institution</th></tr></thead><tbody>'
               + "".join(f'<tr class="{"ext" if "nominated" in n else ""}"><td>{i + 1}</td><td>{c}</td><td>{n}</td><td>{dz}</td></tr>' for i, (c, n, dz) in enumerate(mem))
               + "</tbody></table></div>") if mem else todo("Members of the body.")
    mt = B.meetings_rows(b.get("meetings") or [])
    meetings = '<h2 style="margin-top:26px">Meetings and minutes</h2>' + (table(["Date", "Main decisions", "Minutes"], mt) if mt else '<p class="meta">Minutes will appear here after each meeting.</p>')
    gov_page(f"governance/{b['slug']}.html", b["title"], default_text or (about[0][:150] if about else b["title"]),
             '<span class="pill green">Constituted</span>' + lead + term + members + meetings,
             current="governance/autonomy.html", crumbs_extra=['<a href="{R}governance/autonomy.html">Bodies for autonomy</a>'],
             search_text=" ".join([b["title"], "autonomy"] + [str(m.get("name") or "") + " " + str(m.get("position") or "") for m in b.get("members") or []]))


# ---------------------------------------------------------------- NIRF (its own page; KIRF stays on the IQAC page)
def build_nirf():
    years = []
    for y, c, u in NIRF:
        if y not in years:
            years.append(y)
    years.sort(key=lambda y: (int(y[:4]) + (0.5 if "–" in y else 0)), reverse=True)   # newest first
    blocks = ""
    for y in years:
        items = "".join(f'<li><span>{e(c)}</span><a class="btn sm" href="{e(U + u[9:] if u.startswith("/uploads/") else u)}" target="_blank" rel="noopener" download>Download <span class="vh">the {e(y)} {e(c)} report</span>(PDF)</a></li>'
                        for yy, c, u in NIRF if yy == y)
        blocks += f'<div class="card nirf-year"><h3>{e(y)}</h3><ul class="dl-list">{items}</ul></div>'
    content = f'''<p class="lead" style="max-width:72ch">The data Newman College submits each year to the National Institutional Ranking Framework (NIRF) of the Ministry of Education.</p>
<h2 style="margin-top:26px">Results</h2>
<div class="grid g2 nirf-certs" style="margin-top:14px">{"".join(f'<figure class="card cert"><a href="{{R}}{img}" target="_blank" rel="noopener"><img src="{{R}}{img}" alt="NIRF {e(t)} certificate: Newman College, {e(r).lower()}" loading="lazy"></a><figcaption><b>{e(t)}</b><br>{e(r)}.</figcaption></figure>' for t, r, img in NIRF_RESULTS)}</div>
<h2 style="margin-top:30px">Reports by year</h2>
<div class="grid g3" style="margin-top:14px">{blocks}</div>
<p style="margin-top:18px"><a href="https://www.nirfindia.org/" target="_blank" rel="noopener">NIRF website ↗</a> · <a href="{{R}}iqac.html#rankings">KIRF</a></p>'''
    body = page_hero("NIRF", ['<a href="{R}iqac.html">IQAC</a>', "NIRF"], "Reports submitted to the National Institutional Ranking Framework.") + f'<section class="section"><div class="wrap">{content}</div></section>'
    layout("nirf.html", "NIRF reports", body, "iqac", desc="NIRF data reports of Newman College, Thodupuzha, year by year, to download.",
           search_text="NIRF National Institutional Ranking Framework reports download " + " ".join(f"{y} {c}" for y, c, u in NIRF))


# ---------------------------------------------------------------- RTI: one simple page
def build_rti():
    addr = "Newman College, Thodupuzha, Idukki District, Kerala – 685 585"
    officers = [("Appellate Authority", "Prof. Dr. Jenni K. Alex", "Principal", "principal@newmancollege.ac.in"),
                ("State Public Information Officer", "Fr. Dr. Eldho K. Thomas", "Assistant Professor, Department of Mathematics", "fr.dr.eldhokthomas@newmancollege.ac.in"),
                ("Assistant State Public Information Officer", "Mr. Dayas Mathew", "College office", "")]
    cards = "".join(f'''<div class="card rti-off"><span class="pill{" gold" if i == 0 else ""}">{e(role)}</span><h3 style="margin-top:12px">{plink(n)}</h3><p class="meta" style="margin:0 0 10px">{e(d)}</p>
<dl class="kv"><dt>Address</dt><dd>{e(addr)}</dd>{f'<dt>E-mail</dt><dd><a href="mailto:{m}">{m}</a></dd>' if m else ""}<dt>Phone</dt><dd><a href="tel:+914862222686">04862-222686</a> (college office)</dd></dl></div>'''
                    for i, (role, n, d, m) in enumerate(officers))
    content = f'''<div class="split" style="align-items:start"><div>
<h2>About the Right to Information Act</h2>
<p>Under the Right to Information Act, 2005, any citizen may ask Newman College for information it holds. Write to the State Public Information Officer under <b>Section 6(1)</b>, in English or Malayalam, with your name and address and a clear description of the information; you need not give a reason. The application fee is <b>₹10</b>; applicants below the poverty line pay nothing (Section 7(5)). Copies are charged at the rates fixed by the Kerala rules. The reply is due within <b>30 days</b>, or within 48 hours if the information concerns a person's life or liberty (Section 7(1)). If you receive no reply, or are not satisfied with it, you may make a <b>first appeal</b> to the Appellate Authority within <b>30 days</b> (Section 19(1)), and a <b>second appeal</b> to the Kerala State Information Commission within <b>90 days</b> of the decision on the first appeal (Section 19(3)). Appeals are free.</p>
<p><a href="https://keralasic.gov.in/" target="_blank" rel="noopener">Kerala State Information Commission ↗</a></p></div>
<div><h2>Officers</h2><div class="grid" style="gap:14px">{cards}</div></div></div>'''
    body = page_hero("Right to Information", ['<a href="{R}administration.html">Administration</a>', "RTI"], "How to ask the college for information under the RTI Act, 2005, and whom to write to.") + f'<section class="section"><div class="wrap">{content}</div></section>'
    layout("rti.html", "Right to Information (RTI)", body, "about", desc="Right to Information at Newman College, Thodupuzha: fee, time limits, appeals, and the Appellate Authority, State Public Information Officer and Assistant PIO.",
           search_text="RTI right to information state public information officer SPIO assistant appellate authority first appeal second appeal fee Section 6(1) 7(1) 19 " + " ".join(n for r, n, d, m in officers))


# ---------------------------------------------------------------- tenders (were under Disclosures; now notices)
def tender_slug(t):
    return "tender-" + re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:60]


def build_tenders():
    from pages_v4 import _insta_page
    for when, t, u in TENDERS:
        link = U + u[9:] if u.startswith("/uploads/") else u
        _insta_page("2026-02-15", tender_slug(t), t, f"{t}. Published {when}. The tender notice gives the items, terms and the last date for submission.", "tenders", link, "", "Download the tender notice (PDF)")
