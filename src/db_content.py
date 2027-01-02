# -*- coding: utf-8 -*-
"""Content from the admin panel's database, for the website build.

The build reads one file, content/db_snapshot.json, made by tools/db_snapshot.py from the database
(the public, read-only snapshot: published items, active people, published pages and the picker lists).
When the file is absent the site is built from the Python data files alone, exactly as before.

Everything taken from the snapshot is treated as untrusted text: it is escaped when written into a page,
links must be https://, mailto:, tel: or a path on this site, and files must be in the college's storage."""
import datetime, html, json, os, re, urllib.parse

import student_classes

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.environ.get("NEWMAN_DB_SNAPSHOT") or os.path.join(HERE, "content", "db_snapshot.json")
TEMPLATES_PATH = os.path.join(HERE, "content", "page_templates.json")

e = lambda s: html.escape(str(s), quote=True)


class SnapshotError(ValueError):
    pass


def _load():
    if not os.path.isfile(PATH):
        return None
    try:
        with open(PATH, encoding="utf-8") as f:
            snap = json.load(f)
    except ValueError as err:
        raise SnapshotError(f"{PATH} is not valid JSON ({err}). Fetch it again with tools/db_snapshot.py.")
    if not isinstance(snap, dict) or snap.get("version") != 1:
        raise SnapshotError(f"{PATH} is not a version 1 snapshot. Fetch it again with tools/db_snapshot.py.")
    for k in ("tag_options", "people", "items", "pages"):
        if not isinstance(snap.get(k) or [], list):
            raise SnapshotError(f"{PATH}: '{k}' should be a list.")
        snap[k] = snap.get(k) or []
    return snap


# ------------------------------------------------------------------ Botany, Biotechnology, Mathematics, Statistics
# On 12 December 2026 the college asked for Biotechnology and Statistics to be departments of their own (as Political
# Science and Hindi are), and for the Department of Botany & Biotechnology to become the Department of Botany. The
# database is changed by admin/db/023_split_departments.sql. Until that has been run, a snapshot still has the old
# department: this makes it read as the new ones, so the website is right whichever comes first.
OLD_DEPT = "botany-biotechnology"
MOVED_TEACHERS = {"anju t. r.": "biotechnology", "bijosh m. g.": "biotechnology",
                  "anju j. b.": "statistics", "alby joseph": "statistics"}
TEXT_FIXES = {
    # the texts saved in the admin for the old departments, as 023 changes them
    "dept.botany.overview": [("The Department of Botany & Biotechnology offers BSc (Hons) Botany, combining plant science with biotechnology.",
                              "The Department of Botany offers the BSc (Hons) Botany programme."),
                             (" Faculty serve as approved research guides in Biotechnology.", "")],
    "dept.botany.hod_message": [("The Department of Botany & Biotechnology offers", "The Department of Botany offers")],
    "dept.botany.history": [("renamed the Department of Botany & Biotechnology.", "renamed the Department of Botany & Biotechnology. Botany and Biotechnology are now separate departments."),
                            ("In February 2026 Dr. Sr. Mariat George secured a patent.", "In February 2026 a patent by Dr. Sr. Mariat George was published.")],
    "dept.botany.milestones": [("Patent secured by Dr. Sr. Mariat George (February).", "Patent by Dr. Sr. Mariat George published (February).")],
    "dept.mathematics.overview": [("The Department of Mathematics & Statistics offers", "The Department of Mathematics offers")],
    "dept.mathematics.hod_message": [("The Department of Mathematics & Statistics offers", "The Department of Mathematics offers"),
                                     ("how mathematics and statistics shape", "how mathematics shapes")],
    "dept.mathematics.history": [(" Statistics is part of the department.", "")],
    "dept.mathematics.mission": [("applications of mathematical and statistical theory", "applications of mathematical theory")],
    "college.story": [(" — the highest in Kerala under the revised framework and the only A++ college in Idukki district.", ", the highest grade in Idukki district."),
                      (", its highest grade so far.", ", the highest grade in Idukki district.")],
}


def _teacher_key(name):
    return re.sub(r"^(?:(?:prof|dr|fr|sr|rev|mr|ms|mrs)\.?\s+)+", "", str(name or "").strip().lower())


def _fix_text(v, fixes):
    if isinstance(v, str):
        for a, b in fixes:
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [_fix_text(x, fixes) for x in v]
    if isinstance(v, dict):
        return {k: _fix_text(x, fixes) for k, x in v.items()}
    return v


def split_departments(snap):
    """Read a snapshot made before 023_split_departments.sql as if 023 had been run. Changes nothing once it has."""
    if not snap or any(isinstance(o, dict) and o.get("type") == "department" and o.get("tag") == "biotechnology"
                       for o in snap.get("tag_options") or []):
        return snap
    for p in snap.get("people") or []:
        if not isinstance(p, dict):
            continue
        moved = MOVED_TEACHERS.get(_teacher_key(p.get("name")))
        if p.get("department") == OLD_DEPT:
            p["department"] = "botany"
        if moved and p.get("department") in ("botany", "mathematics") and p.get("kind") == "faculty":
            p["department"] = moved
            p["is_head"] = bool(p.get("is_head")) or "& head" in str(p.get("designation") or "").lower()
        if p.get("department") in ("botany", "biotechnology", "statistics"):
            p["designation"] = re.sub(r",\s*(Botany|Biotechnology|Statistics)\b", "", str(p.get("designation") or ""))
            if p.get("subgroup") in ("Botany", "Biotechnology", "Statistics"):
                p["subgroup"] = None
    for it in snap.get("items") or []:
        for t in (it.get("tags") or []) if isinstance(it, dict) else []:
            if isinstance(t, dict) and t.get("type") == "department" and t.get("tag") == OLD_DEPT:
                t["tag"] = "botany"
    texts = snap.get("texts")
    if isinstance(texts, dict):
        for k in [k for k in texts if k.startswith("dept." + OLD_DEPT + ".")]:
            texts["dept.botany." + k.split(".", 2)[2]] = texts.pop(k)
        for k, fixes in TEXT_FIXES.items():
            if k in texts:
                texts[k] = _fix_text(texts[k], fixes)
    for b in snap.get("bodies") or []:
        if not isinstance(b, dict):
            continue
        if b.get("slug") == "bos-botany-and-biotechnology":
            b.update(slug="bos-botany", department="botany", subject="Botany", title="Board of Studies in Botany")
        elif b.get("slug") == "bos-statistics":
            b["department"] = "statistics"
    for x in snap.get("scholars") or []:
        if isinstance(x, dict) and x.get("department") == OLD_DEPT:
            x["department"] = "biotechnology" if _teacher_key(x.get("guide")) == "anju t. r." else "botany"
    return snap


def today_ist():
    """Today in India, wherever the build runs."""
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date()


def page_settings(g):
    """What the admin chose under "Event, departments and notice" for a page (2 January 2027). It is kept with the page's
    blocks, as the one of type "settings": start, end, time, venue, departments, clubs, notice, notice_text, after."""
    return next((b for b in g.get("blocks") or [] if isinstance(b, dict) and b.get("type") == "settings"), {})


def _iso(s):
    try:
        return datetime.date.fromisoformat(str(s or "")).isoformat()
    except ValueError:
        return ""


def page_days(g):
    """(first day, last day) of the event a page is about, or ("", "")."""
    st = page_settings(g)
    a, b = _iso(st.get("start")), _iso(st.get("end"))
    return (a, max(a, b)) if a else ("", "")


def add_page_notices(snap):
    """A page about an event makes its own notice: under Events, on the home page and on the pages of its departments and
    clubs, each leading to the page itself. It is not an item in the admin, so it always agrees with the page and goes when
    the page is unpublished. Left out when the admin has added an event that links to the page by hand."""
    if not snap:
        return snap
    by_hand = " ".join(str(it.get("link_url") or "") for it in snap["items"] if isinstance(it, dict) and it.get("kind") == "event")
    for g in snap["pages"]:
        if not isinstance(g, dict) or not g.get("slug") or not g.get("title"):
            continue
        st = page_settings(g)
        start, end = page_days(g)
        if not start or st.get("notice") is False or re.search(rf"/pages/{re.escape(g['slug'])}(?![a-z0-9-])", by_hand):
            continue
        paths = [b.get("path") for b in g["blocks"] if isinstance(b, dict) and b.get("type") == "image"]
        for kind in ("gallery", "files"):
            paths += [r.get("path") for b in g["blocks"] if isinstance(b, dict) and b.get("type") == kind for r in b.get("rows") or [] if isinstance(r, dict)]
        last = datetime.date.fromisoformat(end)
        snap["items"].append({
            "kind": "event", "slug": g["slug"], "page": g["slug"], "title": g["title"], "body": (st.get("notice_text") or g.get("summary") or "").strip(),
            "link_url": f"/pages/{g['slug']}/", "event_date": start, "published_at": g.get("published_at"),
            "tags": [{"type": "department", "tag": t} for t in st.get("departments") or []] + [{"type": "club", "tag": t} for t in st.get("clubs") or []],
            "extra": {"time": st.get("time") or "", "venue": st.get("venue") or "", "end_date": f"{last.day} {last.strftime('%B %Y')}" if end != start else ""},
            "files": [{"path": p, "mime": ""} for p in paths if p][:1]})
    return snap


SNAP = add_page_notices(split_departments(_load()))


def enabled():
    return SNAP is not None


# ------------------------------------------------------------------ safe links and files
_FILE_PATH = re.compile(r"^[a-z]+/\d{4}/[a-z0-9][a-z0-9-]*\.(pdf|jpg|jpeg|png|webp)$")
_SITE_PATH = re.compile(r"^/[A-Za-z0-9][A-Za-z0-9/_.#?=&%-]*$")


def storage_url(path):
    """Public address of a file in the college's storage, or '' when the path is not one of ours."""
    if not path:
        return ""
    if path.startswith("https://"):
        return safe_href(path)
    if not _FILE_PATH.match(path):
        return ""
    base = (SNAP or {}).get("storage_base", "")
    if not base.startswith("https://"):
        return ""
    return base.rstrip("/") + "/" + path


def safe_href(url):
    """A link the site may use: https://, mailto:, tel:, or a path on this site (written as {R}path)."""
    url = (url or "").strip()
    if re.match(r"^https://[^\s\"'<>]+$", url):
        return url
    if re.match(r"^mailto:[^\s\"'<>@]+@[^\s\"'<>]+$", url) or re.match(r"^tel:\+?[0-9 -]{6,20}$", url):
        return url
    if _SITE_PATH.match(url) and ".." not in url:
        return "{R}" + url[1:]
    return ""


# ------------------------------------------------------------------ items
NOTICE_CATEGORY = {"news": "news", "notice": "news", "scholarship": "scholarships", "event": "events", "achievement": "achievements", "exam": "exams",
                   "timetable": "timetables", "result": "results", "admission": "admissions", "tender": "tenders"}
AUDIENCE_TO_KIND = [("sports", "sports"), ("alumni", "alumni"), ("students", "students"), ("faculty", "faculty"),
                    ("staff", "institutional"), ("institutional", "institutional")]


def items(kind=None):
    for it in (SNAP or {}).get("items", []):
        if not isinstance(it, dict) or not it.get("slug") or not it.get("title"):
            continue
        if kind and it.get("kind") != kind:
            continue
        yield it


def tags(it, t):
    return [x.get("tag") for x in it.get("tags") or [] if isinstance(x, dict) and x.get("type") == t and x.get("tag")]


def item_date(it):
    d = it.get("event_date") or (it.get("published_at") or "")[:10]
    try:
        return datetime.date.fromisoformat(d).isoformat()
    except ValueError:
        return datetime.date.today().isoformat()


def extra(it):
    x = it.get("extra")
    return x if isinstance(x, dict) else {}


def notice_files():
    """{slug: (storage path, public address)} of the first photograph or PDF attached to each notice from the admin,
    for its pictures (notice_thumbs.py). Any others are under (slug, 2), (slug, 3) and so on."""
    out = {}
    for it in items():
        if it.get("kind") not in NOTICE_CATEGORY:
            continue
        n = 0
        for f in it.get("files") or []:
            path = f.get("path", "") if isinstance(f, dict) else ""
            u = storage_url(path)
            if u and not path.startswith("https://"):
                n += 1
                out[it["slug"] if n == 1 else (it["slug"], n)] = (path, u)
    return out


def _x(it, key):
    v = extra(it).get(key)
    return "" if v is None else str(v).strip()


def item_page(it):
    """The site page of an item, if it has one (notices, news, events and achievements do)."""
    if it.get("page"):                 # the notice of a page made in the admin leads to the page itself
        return f"pages/{it['page']}.html"
    return f"news/{it['slug']}.html" if it.get("kind") in NOTICE_CATEGORY else ""


def item_link(it):
    """The main link of an item: its file, else its web link."""
    for f in it.get("files") or []:
        u = storage_url(f.get("path", "")) if isinstance(f, dict) else ""
        if u:
            return u
    return safe_href(it.get("link_url"))


def _text_with_details(it):
    txt = (it.get("body") or "").strip()
    k = it.get("kind")
    bits = []
    if k == "event":
        if _x(it, "time"): bits.append(f"Time: {_x(it, 'time')}.")
        if _x(it, "venue"): bits.append(f"Venue: {_x(it, 'venue')}.")
        if _x(it, "end_date"): bits.append(f"Until {_x(it, 'end_date')}.")
    if k == "tender" and _x(it, "closing_date"):
        bits.append(f"Last date for tenders: {_x(it, 'closing_date')}.")
    if k == "scholarship" and _x(it, "last_date"):
        bits.append(f"Last date to apply: {_x(it, 'last_date')}.")
    if bits:
        txt = (txt + "\n\n" if txt else "") + " ".join(bits)
    return txt or it["title"]


_PG = re.compile(r"\b(PG|MSc|MA|MCom|M\.Sc|M\.A|M\.Com|postgraduate)\b", re.I)
_UG = re.compile(r"\b(UG|FYUGP|MGU-UGP|BSc|BA|BCom|B\.Sc|B\.A|B\.Com|undergraduate|honours)\b", re.I)


def exam_items(kind):
    """Exam notifications, time tables or results added in the admin, for the Examinations pages, newest first
    (college, 13 December 2026). The level is the one chosen in the admin, or read from the title."""
    out = []
    for it in items(kind):
        lvl = _x(it, "level")
        if not lvl:
            ug, pg = bool(_UG.search(it["title"])), bool(_PG.search(it["title"]))
            lvl = "UG and PG" if ug == pg else ("PG" if pg else "UG")
        out.append({"date": item_date(it), "title": it["title"], "level": lvl, "type": _x(it, "exam_type"),
                    "programme": _x(it, "programme"), "semester": _x(it, "semester"), "session": _x(it, "session"),
                    "file": item_link(it), "page": item_page(it)})
    return sorted(out, key=lambda x: x["date"], reverse=True)


def notices(departments=()):
    """Items shown as notices, in the shape of content/notices.csv rows (content_notices.load adds them)."""
    out = []
    for it in items():
        cat = NOTICE_CATEGORY.get(it.get("kind"))
        if not cat:
            continue
        dep = next((d for d in tags(it, "department") if not departments or d in departments), "")
        out.append({"date": item_date(it), "category": cat, "title": it["title"], "text": _text_with_details(it),
                    "dept": dep, "depts": [d for d in tags(it, "department") if not departments or d in departments], "link": item_link(it), "slug": it["slug"], "href": item_page(it), "page": it.get("page", ""), "db": True})
    return out


def _parse_day(s):
    """A date typed in a free-text field ("14 February 2027", "14/02/2027", "2027-02-14"), or None."""
    s = re.sub(r"\s+", " ", (s or "").strip().rstrip("."))
    s = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", s)
    for fmt in ("%Y-%m-%d", "%d %B %Y", "%d %b %Y", "%B %d, %Y", "%b %d, %Y", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return datetime.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def event_days(it):
    """(first day, last day) of an event, as "2027-01-29"."""
    start = datetime.date.fromisoformat(item_date(it))
    return start.isoformat(), max(_parse_day(_x(it, "end_date")) or start, start).isoformat()


def event_pages():
    """{page: (first day, last day)} of every event, for "Ongoing" and "Upcoming" beside it in lists."""
    return {item_page(it): event_days(it) for it in items("event")}


def upcoming_events(today=None, limit=6):
    """Events whose date (or last day) is today or later, soonest first, for "Coming up" (college, 19 December 2026).
    The page works out the countdown on the visitor's own date, and drops an event once it is over."""
    today = today or today_ist()
    out = []
    for it in items("event"):
        if not _iso(it.get("event_date")):
            continue
        start, end = (datetime.date.fromisoformat(x) for x in event_days(it))
        if end < today:
            continue
        out.append({"start": start.isoformat(), "end": end.isoformat(), "title": it["title"], "time": _x(it, "time"),
                    "venue": _x(it, "venue"), "href": item_page(it), "slug": it["slug"]})
    return sorted(out, key=lambda x: (x["start"], x["title"]))[:limit]


def achievement_kind(it):
    aud = set(tags(it, "audience"))
    return next((k for a, k in AUDIENCE_TO_KIND if a in aud), "students")


def achievements(departments=(), clubs=()):
    out = []
    for it in items("achievement"):
        dep = next((d for d in tags(it, "department") if d in departments), "")
        club = next((c for c in tags(it, "club") if c in clubs), "")
        depts = [d for d in tags(it, "department") if d in departments]
        kind = achievement_kind(it)
        # the students whose class is given: each department shows its own, and need not have been chosen in the admin
        people = [x for x in student_classes.students(it.get("body"), _x(it, "winners"), depts) if x[1] in departments] if kind in ("students", "sports", "institutional") else []
        depts += [d for d in dict.fromkeys(x[1] for x in people) if d not in depts]
        out.append({"date": item_date(it), "kind": kind, "dept": dep, "people": people,
                    "depts": depts, "clubs": [c for c in tags(it, "club") if c in clubs], "title": it["title"],
                    "text": (it.get("body") or "").strip(), "href": f"news/{it['slug']}.html", "club": club})
    return out


def scholarship_winners():
    """Scholarships and fellowships won, from achievements in the admin with the scholarship boxes filled in, newest first,
    in the shape of data_pages.SCHOLARSHIP_WINNERS; the last value is the item's own page (1 January 2027)."""
    out = []
    for it in sorted(items("achievement"), key=item_date, reverse=True):
        people = []
        for line in _x(it, "winners").splitlines():
            if line.strip():
                n, q = student_classes.name_and_class(line)
                people.append((n, student_classes.in_words(q)))
        if people and _x(it, "scholarship"):
            when = datetime.date.fromisoformat(item_date(it)).strftime("%B %Y")
            out.append((_x(it, "scholarship"), _x(it, "awarded_by"), _x(it, "amount"), when, people, item_page(it)))
    return out


def cell_items(tag, kind="cell", leave_out=()):
    """[(date, title, page)], newest first: the items marked with this cell or committee (or department, or club) in the admin."""
    return sorted(((item_date(it), it["title"], item_page(it)) for it in items()
                   if item_page(it) and it.get("kind") not in leave_out and tag in tags(it, kind)), reverse=True)


def publications():
    """(by_person, by_department): publications from the admin, as (authors, title, venue, year) and the volume as a fifth
    value when there is one (the teachers' form asks the same questions), with an optional DOI."""
    by_person, by_dept = {}, []
    for it in items("publication"):
        year = _x(it, "year") or item_date(it)[:4]
        rec = (_x(it, "authors"), it["title"], _x(it, "venue"), year) + ((_x(it, "volume"),) if _x(it, "volume") else ())
        doi = _x(it, "doi")
        doi = doi if re.match(r"^10\.\d{4,9}/\S+$", doi) else ""
        people = tags(it, "person")
        for p in people:
            by_person.setdefault(p, []).append((rec, doi))
        if not people:
            for d in tags(it, "department")[:1]:
                by_dept.append((rec, d, doi))
    return by_person, by_dept


def ranks(departments=()):
    out = []
    for it in items("rank"):
        dep = next((d for d in tags(it, "department") if d in departments), "")
        try:
            rank = int(_x(it, "rank"))
        except ValueError:
            continue
        level = _x(it, "level") if _x(it, "level") in ("UG", "PG") else "UG"
        year = _x(it, "year") or item_date(it)[:4]
        if dep and _x(it, "student") and re.match(r"^(19|20)\d\d$", year):
            out.append((level, year, rank, _x(it, "student"), _x(it, "programme"), dep, _x(it, "score")))
    return out


def placements():
    out = []
    for it in items("placement"):
        people = []
        for line in (_x(it, "students") or "").splitlines():
            if line.strip():
                n, _, q = line.partition(",")
                people.append((n.strip(), q.strip()))
        if people and _x(it, "company"):
            out.append((_x(it, "year") or item_date(it)[:4], _x(it, "company"), it["title"], people, "", ""))
    return out


def newsletters():
    out = []
    for it in sorted(items("newsletter"), key=item_date, reverse=True):
        u = item_link(it)
        if u.startswith("https://"):
            out.append((it["title"], u))
    return out


def youtube_id(url):
    """The video's id in a YouTube address (watch, youtu.be, shorts, live or embed), or ''."""
    m = re.match(r"https://(?:www\.|m\.)?(?:youtube\.com/(?:watch\?(?:[^#\s]*&)?v=|shorts/|live/|embed/)|youtu\.be/)([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])", str(url or "").strip())
    return m.group(1) if m else ""


def gallery_videos():
    """Gallery items whose Link is a YouTube video, newest first; a photograph attached is the cover (2 January 2027)."""
    out = []
    for it in sorted(items("gallery"), key=item_date, reverse=True):
        y = youtube_id(it.get("link_url"))
        if y:
            cover = next((storage_url(f.get("path", "")) for f in it.get("files") or [] if isinstance(f, dict) and str(f.get("mime", "")).startswith("image/")), "")
            out.append({"yt": y, "title": it["title"], "cover": cover or f"https://i.ytimg.com/vi/{y}/hqdefault.jpg",
                        "tall": "/shorts/" in it["link_url"], "departments": tags(it, "department"), "clubs": tags(it, "club")})
    return out


def gallery_photos():
    """Photographs uploaded in the admin, newest first, with the departments and clubs they are tagged with:
    [{"url", "caption", "departments", "clubs"}]. Untagged photographs belong to the college in general."""
    out = []
    for it in sorted(items("gallery"), key=item_date, reverse=True):
        if youtube_id(it.get("link_url")):
            continue                     # a video: its photograph is only the cover (gallery_videos)
        for f in it.get("files") or []:
            if isinstance(f, dict) and str(f.get("mime", "")).startswith("image/"):
                u = storage_url(f.get("path", ""))
                if u:
                    out.append({"url": u, "caption": it["title"], "departments": tags(it, "department"), "clubs": tags(it, "club")})
    return out


# ------------------------------------------------------------------ people
def _tuples(rows, keys):
    out = []
    for r in rows or []:
        if isinstance(r, dict):
            out.append(tuple(r.get(k) if r.get(k) is not None else "" for k in keys))
        elif isinstance(r, (list, tuple)) and len(r) == len(keys):
            out.append(tuple(r))
    return out


def _strings(rows):
    return [str(x) for x in rows or [] if isinstance(x, (str, int)) and str(x).strip()]


# Profile links: anything else (a script address, a typo) is left out of the page.
LINK_RULES = {"scholar": r"^(https?://[^\s\"'<>]+|[A-Za-z0-9_-]{6,40})$", "orcid": r"^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$",
              "scopus": r"^[A-Za-z0-9-]{1,30}$", "vidwan": r"^[0-9]{1,12}$",
              "web": r"^https?://[^\s\"'<>]+$",
              "cv": r"^(https?://[^\s\"'<>]+|people/\d{4}/[a-z0-9][a-z0-9-]*\.pdf)$"}   # a PDF in the college's storage, or an older address

TALK_TYPES = {"invited": "Invited talk", "paper": "Paper presented", "attended": "Attended", "resource": "Resource person",
              "training": "Training", "organised": "Organised", "other": ""}


def talk_text(t):
    kind = TALK_TYPES.get(t.get("type") or "other", "")
    bits = [x for x in (t.get("title"), t.get("event")) if x]
    s = ", ".join(bits)
    if t.get("date"):
        s += f" ({t['date']})"
    return (kind + ": " + s) if kind and s else s


def fprof_from_profile(pr):
    """A profile from the database, in the shape the profile pages use (faculty_profiles.P)."""
    pr = pr if isinstance(pr, dict) else {}
    p = {}
    if "edu" in pr: p["edu"] = _tuples(pr["edu"], ("degree", "institution", "years"))
    if "exp" in pr: p["exp"] = _tuples(pr["exp"], ("post", "org", "years"))
    if "interests" in pr: p["interests"] = _strings(pr["interests"])
    if "pubs" in pr: p["pubs"] = _tuples(pr["pubs"], ("authors", "title", "venue", "year", "volume"))
    if "pubs_total" in pr: p["pubs_total"] = pr["pubs_total"] if isinstance(pr["pubs_total"], int) and pr["pubs_total"] > 0 else None
    if "projects" in pr: p["projects"] = _tuples(pr["projects"], ("title", "agency", "amount", "period"))
    for k in ("awards", "roles", "college_roles", "other"):
        if k in pr: p[k] = _strings(pr[k])
    if "guidance" in pr:                        # bullet points from {guide, centre, scholars, …}, or an older paragraph
        g = pr.get("guidance")
        p["guidance"] = g if isinstance(g, dict) else str(g or "")
    if "links" in pr:
        L = pr["links"] if isinstance(pr["links"], dict) else {}
        p["links"] = {k: str(v).strip() for k, v in L.items()
                      if k in LINK_RULES and re.match(LINK_RULES[k], str(v or "").strip())}
        if p["links"].get("cv") and not p["links"]["cv"].startswith(("http://", "https://")):
            u = storage_url(p["links"]["cv"])           # a CV uploaded in the admin or sent through the teacher's link
            if u:
                p["links"]["cv"] = u
            else:
                del p["links"]["cv"]
    talks = [t for t in pr.get("talks") or [] if isinstance(t, dict)]
    if talks:
        p["talks"] = talks
    return p


def _photo(person, portraits=None):
    """A photo uploaded in the admin panel; otherwise the aligned portrait made for this teacher
    (tools/align_portraits.py); otherwise the photo the record points to."""
    if person.get("photo_path"):
        u = storage_url(person["photo_path"])
        if u:
            return u
    if portraits and person.get("name") in portraits:
        return "{R}assets/photos/faculty/" + portraits[person["name"]] + ".jpg"
    ref = person.get("photo_ref") or ""
    return ref if re.match(r"^(\{R\}assets/|https://)[^\"<>\s]*$", ref) else ""


def apply(B, P):
    """Replace the teachers, their profiles and the office staff with the database's, when it has them,
    and add items from the admin to rank holders, placements, newsletters and teachers' profiles."""
    if not enabled():
        return
    people = [x for x in SNAP["people"] if isinstance(x, dict) and x.get("name") and x.get("slug")]
    faculty = [x for x in people if x.get("kind") == "faculty" and x.get("department") in B.DEPARTMENTS]
    if faculty:
        by_dept = {s: [] for s in B.DEPARTMENTS}
        for x in sorted(faculty, key=lambda x: (x.get("order") or 0, x["name"])):
            f = {"name": x["name"], "desig": x.get("designation") or "", "qual": x.get("qualification") or "",
                 "photo": _photo(x, getattr(B, "_PORTRAITS", None)), "email": x.get("email") or "", "head": bool(x.get("is_head"))}
            if x.get("subgroup"):
                f["group"] = x["subgroup"]
            by_dept[x["department"]].append(f)
            B.SLUG_BY_NAME[x["name"]] = x["slug"]
        dbslugs = {x["slug"] for x in faculty}
        for key in [k for k in B.PUB_DOI if k[0] in dbslugs]:
            del B.PUB_DOI[key]
        B.ABOUT_OVERRIDE.clear()
        for x in faculty:
            pr = x.get("profile") if isinstance(x.get("profile"), dict) else {}
            B.FPROF[x["slug"]] = fprof_from_profile(pr)
            if str(pr.get("about") or "").strip():
                B.ABOUT_OVERRIDE[x["slug"]] = str(pr["about"]).strip()
            for pub in pr.get("pubs") or []:
                if isinstance(pub, dict) and pub.get("doi") and pub.get("title"):
                    B.PUB_DOI[(x["slug"], B._tkey(pub["title"]))] = pub["doi"]
                    B.DOI_BY_TITLE[B._tkey(pub["title"])] = pub["doi"]
        for s in B.DEPARTMENTS:
            B.DEPARTMENTS[s]["faculty"] = by_dept[s]
            B.OFFICIAL_FACULTY_ORDER[s] = [f["name"] for f in by_dept[s]]
        # Official phones of office holders and heads: the database's, once it has the field (008_phones_people.sql)
        if any("official_phone" in x for x in faculty):
            B.OFFICIAL_PHONES.clear()
            for x in faculty:
                if re.fullmatch(r"[6-9]\d{9}|0\d{9,10}", str(x.get("official_phone") or "")):
                    B.OFFICIAL_PHONES[x["slug"]] = x["official_phone"]
        # Names elsewhere on the site (committees, research guides) link to a profile only if the teacher is listed
        for n in [n for n, sl in B.SLUG_BY_NAME.items() if sl not in dbslugs]:
            del B.SLUG_BY_NAME[n]
        P.NAME_INDEX.clear()
        for s in B.ORDER:
            for f in B.DEPARTMENTS[s]["faculty"]:
                P.NAME_INDEX[P.name_key(f["name"])] = (B.SLUG_BY_NAME[f["name"]], s)
    staff = [x for x in people if x.get("kind") == "office_staff"]
    if staff:
        groups = {}
        for x in sorted(staff, key=lambda x: (x.get("order") or 0, x["name"])):
            groups.setdefault(x.get("subgroup") or "Office staff", []).append((x["name"], x.get("designation") or ""))
        P.OFFICE_STAFF[:] = list(groups.items())
    apply_retired(B, P)

    apply_texts(B)
    apply_bodies(B)
    apply_scholars(B)

    # Items from the admin that belong on teachers' profiles
    by_person, by_dept = publications()
    for slug, recs in by_person.items():
        p = B.FPROF.setdefault(slug, {})
        p.setdefault("pubs", [])
        for rec, doi in recs:
            if not any(rec[1].lower()[:40] == str(x[1]).lower()[:40] for x in p["pubs"]):
                p["pubs"].insert(0, rec)
                if p.get("pubs_total"): p["pubs_total"] += 1
            if doi:
                B.PUB_DOI[(slug, B._tkey(rec[1]))] = doi; B.DOI_BY_TITLE[B._tkey(rec[1])] = doi
        # newest first, so a publication added in the admin panel sits at the top of its year and above older ones
        def _yr(r):
            m = re.search(r"(19|20)\d\d", str(r[3] or ""))
            return int(m.group(0)) if m else 0
        p["pubs"] = sorted(p["pubs"], key=_yr, reverse=True)
    for it in items("achievement"):
        for slug in tags(it, "person"):
            p = B.FPROF.setdefault(slug, {})
            line = f"{it['title']} ({item_date(it)[:4]})"
            p.setdefault("awards", [])
            if line not in p["awards"]:
                p["awards"].insert(0, line)
    P.RANK_HOLDERS.extend(ranks(set(B.DEPARTMENTS)))
    P.PLACEMENTS[0:0] = placements()
    for n in reversed(newsletters()):
        if n not in P.NEWSLETTER:
            P.NEWSLETTER.insert(0, n)


# ---------------------------------------------------------------- page texts edited in the admin (010_page_texts.sql)
def apply_retired(B, P):
    """Teachers and office staff moved to the retired list in the admin (013_people_status.sql): a card on the retired
    page in their department's section, their name in the department's list of retired teachers, and the office staff
    at the end of the non-teaching list (which runs in order of retirement). Names already on those lists are left as they are."""
    rows = [x for x in SNAP.get("retired") or [] if isinstance(x, dict) and x.get("name") and x.get("kind") in ("faculty", "office_staff")]
    if not rows:
        return
    sec_of = {}
    for sec, sl in B.RET_SLUG.items():
        if sec != "Statistics":
            sec_of.setdefault(sl, sec)
    known = {B._sk(n.replace(" †", "")) for v in B.RETIRED.values() for n in v} | {B._sk(n) for n in P.RETIRED_NONTEACHING}
    for x in sorted(rows, key=lambda x: (x.get("retired_year") or 0, x["name"])):
        if B._sk(x["name"]) in known:
            continue
        known.add(B._sk(x["name"]))
        if x["kind"] == "office_staff":
            P.RETIRED_NONTEACHING.append(x["name"])
            continue
        dslug = x.get("department") or ""
        sec = sec_of.get(dslug) or (B.DEPARTMENTS[dslug]["name"].split(" (")[0] if dslug in B.DEPARTMENTS else "Other departments")
        if dslug in B.DEPARTMENTS and sec not in B.RET_SLUG:
            B.RET_SLUG[sec] = dslug
        B.RETIRED.setdefault(sec, []).append(x["name"])
        yrs = f"{x['joined_year']}–{x['retired_year']}" if x.get("joined_year") else ""
        P.RETIRED_FROM_ADMIN.append({"name": x["name"], "section": sec, "designation": x.get("designation") or "",
                                     "qualification": x.get("qualification") or "", "photo": _photo(x, getattr(B, "_PORTRAITS", None)),
                                     "service": yrs, "retired": str(x.get("retired_year") or "")})


def _clean_list(v):
    return [str(x).strip() for x in v if isinstance(x, str) and str(x).strip()] if isinstance(v, list) else None


def _clean_milestones(v):
    if not isinstance(v, list):
        return None
    out = [(str(x.get("year")), str(x.get("text")).strip()) for x in v
           if isinstance(x, dict) and re.fullmatch(r"(18|19|20|21)\d\d", str(x.get("year") or "")) and str(x.get("text") or "").strip()]
    return sorted(out, key=lambda m: m[0])           # in order of year; the order within a year is kept


def apply_texts(B):
    """Put the texts saved in the admin in place of the ones built in. Each keeps its shape, so the pages are drawn
    exactly as before: one paragraph, several paragraphs, a list of points, or milestones with years."""
    import data_pages as DP
    texts = SNAP.get("texts") if isinstance(SNAP.get("texts"), dict) else {}
    for key, v in texts.items():
        parts = key.split(".")
        if key == "college.story" and _clean_list(v) is not None:
            B.ABOUT_PARAS[:] = _clean_list(v)
        elif key == "college.vision" and isinstance(v, str):
            DP.VISION = v.strip()
        elif key == "college.mission" and _clean_list(v) is not None:
            DP.MISSION[:] = _clean_list(v)
        elif key == "college.milestones" and _clean_milestones(v) is not None:
            B.MILESTONES[:] = _clean_milestones(v)
        elif key == "principal.message" and _clean_list(v):
            B.PRINCIPAL["message"] = _clean_list(v)
        elif len(parts) == 3 and parts[0] == "dept" and parts[1] in B.DEPARTMENTS:
            s, f, d = parts[1], parts[2], B.DEPARTMENTS[parts[1]]
            if f == "overview" and isinstance(v, str):
                B.OVERVIEW[s] = v.strip()
            elif f == "vision" and isinstance(v, str):
                d["vision"] = v.strip()
            elif f == "mission" and _clean_list(v) is not None:
                d["mission"] = _clean_list(v)
            elif f == "hod_message" and isinstance(v, str):
                B.HOD_MESSAGES[s] = v.strip()
            elif f == "history" and _clean_list(v) is not None:
                B.HISTORY[s] = _clean_list(v)
            elif f == "milestones" and _clean_milestones(v) is not None:
                d["milestones"] = _clean_milestones(v)


def apply_bodies(B):
    """Boards of Studies and statutory bodies published in the admin (011_bodies.sql), by address."""
    B.BODIES.clear()
    for b in SNAP.get("bodies") or []:
        if not (isinstance(b, dict) and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(b.get("slug") or "")) and str(b.get("title") or "").strip()):
            continue
        b = dict(b)
        b["members"] = [m for m in b.get("members") or [] if isinstance(m, dict) and str(m.get("position") or "").strip()]
        b["meetings"] = [m for m in b.get("meetings") or [] if isinstance(m, dict) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m.get("date") or ""))]
        B.BODIES[b["slug"]] = b


def dept_publications():
    return publications()[1]


# ------------------------------------------------------------------ research scholars (017)
def apply_scholars(B):
    """The admin's Research scholars list, once the database has it, replaces the website's own lists: the scholars
    (ongoing, thesis submitted) and the PhDs produced (awarded) of every department."""
    rows = (SNAP or {}).get("scholars")
    if not isinstance(rows, list):
        return
    for s in B.DEPARTMENTS:
        r = B.DEPARTMENTS[s].get("research")
        if r:
            r["scholars"], r["phds"] = [], []
    for x in rows:
        s, name = x.get("department"), (x.get("name") or "").strip()
        if s not in B.DEPARTMENTS or not name:
            continue
        r = B.DEPARTMENTS[s].get("research")
        if r is None:
            r = B.DEPARTMENTS[s]["research"] = {"centre": "", "areas": [], "guides": [], "guides_note": "", "scholars": [], "phds": [], "projects": []}
        status = x.get("status") if x.get("status") in ("ongoing", "submitted", "awarded") else "ongoing"
        if status == "awarded":
            r["phds"].append((name, x.get("topic") or "", x.get("year_completed") or "", x.get("guide") or ""))
            continue
        d = {"name": name, "topic": x.get("topic") or "", "year": x.get("year_registered") or "", "guide": x.get("guide") or "",
             "disc": x.get("subject") or B.DISCIPLINE.get(s, B.DEPARTMENTS[s]["name"]), "centre": x.get("centre") or "Newman College",
             "mode": x.get("mode") or "", "state": status, "done": (x.get("year_completed") or "") if status == "submitted" else "",
             "joined": x.get("joined_on") or ""}
        d["status"] = B.scholar_status(d)
        r["scholars"].append(d)


# ------------------------------------------------------------------ pages made in the admin
MENU_KEYS = ("about", "academics", "research", "admissions", "exams", "campus", "iqac")
MENU_NAMES = {"about": "About", "academics": "Academics", "research": "Research", "admissions": "Admissions",
              "exams": "Examinations", "campus": "Campus Life", "iqac": "IQAC"}


def pages():
    for g in (SNAP or {}).get("pages", []):
        if isinstance(g, dict) and re.match(r"^[a-z0-9][a-z0-9-]{1,60}$", g.get("slug") or "") and g.get("title"):
            yield g


def ask_entries(most=150):
    """Everything added in the admin that has a page of its own, for "Ask Newman" (2 January 2027), so that it can answer
    from it at once: title, address, day or days, one line about it, and for a page its key details, the words under each
    heading and its buttons. Account numbers are not repeated in the chat: the answer leads to the page for them."""
    one = lambda s, n: (lambda t: t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(" ,;:") + "…")(re.sub(r"\s+", " ", str(s or "")).strip())
    out = []
    for it in items():
        u = item_page(it)
        if not u or it.get("page"):
            continue
        s, n = event_days(it) if it.get("kind") == "event" else (item_date(it), "")
        row = {"t": it["title"].strip(), "u": u, "k": it["kind"], "s": s, "e": n, "b": one(it.get("body"), 320)}
        extra = [(lab, _x(it, k)) for lab, k in (("Time", "time"), ("Venue", "venue"), ("Last date to apply", "last_date"), ("Last date for tenders", "closing_date"))]
        out.append({**row, "f": [[a, one(b, 200)] for a, b in extra if b]})
    out = sorted(out, key=lambda x: x["s"], reverse=True)[:most]
    for g in pages():
        facts, parts, links = [], [], []
        for b in g["blocks"]:
            if not isinstance(b, dict):
                continue
            t, head, rows = b.get("type"), (b.get("title") or "").strip(), [r for r in b.get("rows") or [] if isinstance(r, dict)]
            lines = []
            if t == "facts":
                facts += [[one(r.get("label"), 80), one(r.get("value"), 200)] for r in rows if r.get("label") and r.get("value")]
            elif t == "table":
                cells = [[c.strip() for c in l.split("|")] for l in (b.get("text") or "").split("\n") if l.strip()]
                lines = [": ".join([r[0], ", ".join(c for c in r[1:] if c)]) for r in cells[1:] if len(r) > 1 and r[0]]
            elif t == "list":
                lines = (b.get("items") or "").split("\n")
            elif t in ("text", "callout"):
                lines = re.split(r"\n\s*\n", b.get("text") or "")
            elif t == "people":
                lines = [", ".join(x for x in (r.get("name"), r.get("role")) if x) for r in rows if r.get("name")]
            elif t == "schedule":
                lines = [": ".join(x for x in (r.get("when"), r.get("what")) if x) + (f" ({r['detail']})" if r.get("detail") else "") for r in rows if r.get("what")]
            elif t == "links":
                links += [[one(r.get("label") or r["url"], 60), r["url"].strip()] for r in rows if re.match(r"https://", (r.get("url") or "").strip())]
            elif t == "payment" and _payment(b):
                lines = ["The details for paying are on the page."]
                head = head or "How to pay"
            lines = [one(l, 260) for l in lines if str(l).strip()][:60]
            if lines:
                parts.append([head, lines])
        start, end = page_days(g)
        st = page_settings(g)
        if st.get("venue") and not any(re.match("venue|place", f[0], re.I) for f in facts):
            facts.append(["Venue", one(st["venue"], 200)])
        if st.get("time") and not any(re.match("time", f[0], re.I) for f in facts):
            facts.append(["Time", one(st["time"], 200)])
        out.insert(0, {"t": g["title"].strip(), "u": f"pages/{g['slug']}.html", "k": "event" if start else "page", "s": start, "e": end, "b": one(g.get("summary"), 320),
                       "m": g.get("menu_label") or "", "f": facts, "x": parts, "l": links[:3]})
    return out


def menu_links(key):
    """(href, label) of published pages listed under one menu ('top' = their own tab)."""
    return [(f"pages/{g['slug']}.html", g.get("menu_label") or g["title"]) for g in pages() if page_menu(g) == key]


def page_menu(g):
    """Where a page is listed now. Its own tab in the main menu is kept until the event is over; from the next day the page
    is listed under the menu chosen for afterwards (Research, if none was)."""
    menu = g.get("menu") or "none"
    end = page_days(g)[1]
    if menu == "top" and end and end < today_ist().isoformat():
        after = page_settings(g).get("after")
        return after if after in MENU_KEYS or after == "none" else "research"
    return menu


def _paras(text):
    out = ""
    for p in re.split(r"\n\s*\n", (text or "").strip()):
        if p.strip():
            out += "<p>" + "<br>".join(e(x) for x in p.strip().splitlines()) + "</p>"
    return out


def _rows(b, keys):
    rows = []
    for r in b.get("rows") or []:
        if isinstance(r, dict):
            v = [str(r.get(k) or "").strip() for k in keys]
            if any(v):
                rows.append(v)
    return rows


def _hint(b, preview):
    return f'<p class="meta"><i>{e(b.get("hint", ""))}</i></p>' if preview and b.get("hint") else ""


def _payment(b):
    """How to pay a fee (2 January 2027): the college's account, UPI and QR code, each with "Copy". The admin cannot publish
    them without confirming that every digit was checked; without that, nothing is shown here either."""
    v = lambda k: str(b.get(k) or "").strip()
    rows = [("Amount", v("amount"), False), ("Account name", v("account_name"), False), ("Account number", v("account_number"), True),
            ("Bank and branch", v("bank"), False), ("IFSC", v("ifsc").upper(), True), ("UPI ID", v("upi"), True)]
    rows = [r for r in rows if r[1]]
    qr, link = storage_url(v("path")), safe_href(v("url"))
    if not b.get("checked") or not (v("account_number") or v("upi") or qr or link):
        return ""
    copy = lambda x: f'<button type="button" class="copy" data-copy="{e(x)}" hidden>Copy</button>'
    out = ('<ul class="facts pay">' + "".join(f"<li><span>{k}</span><b>{e(x)}{copy(re.sub(r'\s', '', x)) if c else ''}</b></li>" for k, x, c in rows) + "</ul>") if rows else ""
    if qr:
        out += f'<figure class="pay-qr"><img src="{e(qr)}" alt="QR code for paying" loading="lazy" width="200" height="200"><figcaption>Scan to pay</figcaption></figure>'
    if link:
        out += f'<p class="pay-link"><a class="btn" href="{e(link)}" target="_blank" rel="noopener">Pay online</a></p>'
    return f'<div class="card pay-card">{out}</div>' + (f'<div class="pay-note">{_paras(v("text"))}</div>' if v("text") else "")


def _mail_button(label, url, ghost):
    """An e-mail button that opens to the address and two ways to write to it. A plain mailto: link gives a blank tab on a
    computer with no mail program set up (2 January 2027)."""
    addr = url.split(":", 1)[1].split("?")[0]
    gmail = "https://mail.google.com/mail/?view=cm&fs=1&to=" + urllib.parse.quote(addr)
    if label == url:
        label = "Send an email"
    return (f'<details class="mailto"><summary data-keep-case class="btn{" ghost" if ghost else ""}">{e(label)}</summary><div class="mailto-box"><p>Write to <b>{e(addr)}</b></p>'
            f'<a href="{e(gmail)}" target="_blank" rel="noopener">Write in Gmail</a><a href="{e(url)}">Use the email app on this device</a>'
            f'<button type="button" data-copy="{e(addr)}" hidden>Copy the address</button></div></details>')


def render_block(b, B, P, page_slug="", preview=False):
    """One block as HTML. Empty blocks give '' (in a template preview, their hint is shown instead)."""
    if not isinstance(b, dict):
        return ""
    t = b.get("type")
    title = (b.get("title") or "").strip()
    h = f"<h2>{e(title)}</h2>" if title else ""
    body = ""
    if t == "heading":
        return f"<h2>{e(b['text'])}</h2>" if (b.get("text") or "").strip() else (_hint(b, preview))
    if t == "text":
        body = _paras(b.get("text"))
    elif t == "callout":
        body = f'<div class="card" style="border-left:4px solid var(--gold, #c9a227)">{_paras(b.get("text"))}</div>' if (b.get("text") or "").strip() else ""
    elif t == "list":
        lines = [x.strip() for x in (b.get("items") or "").splitlines() if x.strip()] if isinstance(b.get("items"), str) else _strings(b.get("items"))
        # all the points end alike: when only some have a full stop, a point of one sentence goes without
        if len({x.endswith(".") for x in lines}) > 1 and not any(re.search(r"[.?!] [A-Z]", x) for x in lines):
            lines = [x[:-1] if re.search(r"[a-z]{2}\.$|\)\.$|\bID\.$", x) and not re.search(r"\b(?:etc|Ltd|Co|No)\.$", x) else x for x in lines]
        body = B.ticks(lines) if lines else ""
        if len(lines) > 9 and sum(map(len, lines)) < 60 * len(lines):      # many short points, such as the topics of a conference: side by side
            body = body.replace('<ul class="ticks">', '<ul class="ticks cols">', 1)
    elif t == "facts":
        rows = [r for r in _rows(b, ("label", "value")) if r[1]]
        body = ('<div class="card"><ul class="facts">' + "".join(f"<li><span>{e(k)}</span><b>{e(v)}</b></li>" for k, v in rows) + "</ul></div>") if rows else ""
    elif t == "schedule":
        rows = [r for r in _rows(b, ("when", "what", "detail")) if r[1]]
        body = B.table(["When", "Programme", "Details"], [tuple(e(c) for c in r) for r in rows]) if rows else ""
    elif t == "people":
        rows = [r for r in _rows(b, ("name", "role")) if r[0]]
        if rows:
            body = P.mem(rows)
    elif t == "table":
        lines = [[c.strip() for c in ln.split("|")] for ln in (b.get("text") or "").splitlines() if ln.strip()]
        if len(lines) >= 2:
            n = len(lines[0])
            body = B.table([e(c) for c in lines[0]], [tuple(e(c) for c in (ln + [""] * n)[:n]) for ln in lines[1:]])
    elif t == "links":
        rows = [(lab, safe_href(u)) for lab, u in _rows(b, ("label", "url"))]
        rows = [(lab or u, u) for lab, u in rows if u]
        body = ('<div class="btn-row">' + "".join(
            _mail_button(lab, u, bool(i)) if u.lower().startswith("mailto:") else
            f'<a class="btn{" ghost" if i else ""}" href="{e(u)}"' + ('' if u.startswith("{R}") else ' target="_blank" rel="noopener"') + f">{e(lab)}</a>"
            for i, (lab, u) in enumerate(rows)) + "</div>") if rows else ""
    elif t == "payment":
        body = _payment(b)
    elif t == "files":
        rows = [(lab, storage_url(p)) for lab, p in _rows(b, ("label", "path"))]
        rows = [(lab or "Download", u) for lab, u in rows if u]
        body = ('<ul class="ticks">' + "".join(
            f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(lab)}</a>' + (' <span class="ftype">PDF</span>' if u.lower().endswith(".pdf") else "") + "</li>"
            for lab, u in rows) + "</ul>") if rows else ""
    elif t == "image":
        u = storage_url(b.get("path", ""))
        if u:
            cap = (b.get("caption") or "").strip()
            body = (f'<figure class="cphoto" style="margin:0"><img src="{e(u)}" alt="{e(b.get("alt") or cap)}" loading="lazy" style="width:100%;height:auto;border-radius:12px">'
                    + (f"<figcaption>{e(cap)}</figcaption>" if cap else "") + "</figure>")
    elif t == "gallery":
        rows = [(storage_url(p), c) for p, c in _rows(b, ("path", "caption"))]
        rows = [(u, c) for u, c in rows if u]
        body = ('<div class="gal">' + "".join(f'<figure data-lightbox><img src="{e(u)}" alt="{e(c or "Photograph")}" loading="lazy"></figure>' for u, c in rows) + "</div>") if rows else ""
    elif t == "items":
        ttype = b.get("tag_type") or "page"
        tag = b.get("tag") or (page_slug if ttype == "page" else "")
        kind = b.get("kind") or ""
        try:
            limit = max(1, min(50, int(b.get("limit") or 10)))
        except (TypeError, ValueError):
            limit = 10
        rows = [it for it in items() if tag in tags(it, ttype) and (not kind or it.get("kind") == kind)]
        rows = sorted(rows, key=item_date, reverse=True)[:limit]
        lis = ""
        for it in rows:
            href = ("{R}" + item_page(it)) if item_page(it) else item_link(it)
            d = item_date(it)
            dt = datetime.date.fromisoformat(d)
            label = f'<a href="{e(href)}">{e(it["title"])}</a>' if href else e(it["title"])
            lis += f'<li><div class="date"><b>{dt.strftime("%d")}</b><span>{dt.strftime("%b %Y")}</span></div><div>{label}</div></li>'
        body = f'<ul class="ann">{lis}</ul>' if lis else ""
        if not body and preview:
            body = _hint(b, True)
        if not body:
            return ""
        return f'<div class="dbblock">{h}{body}</div>'
    if not body:
        return (f'<div class="dbblock">{h}{_hint(b, True)}</div>' if preview and b.get("hint") else "")
    return f'<div class="dbblock">{h}{body}</div>'


def page_text(g):
    """Plain text of a page, for the site search."""
    out = [g.get("title", ""), g.get("summary") or ""]
    for b in g.get("blocks") or []:
        if isinstance(b, dict):
            for k in ("title", "text", "items", "caption"):
                if isinstance(b.get(k), str): out.append(b[k])
            for r in b.get("rows") or []:
                if isinstance(r, dict): out.extend(str(v) for v in r.values() if isinstance(v, str))
    return " ".join(x for x in out if x)


def _render_page(B, P, url, g, preview=False):
    blocks = "".join(render_block(b, B, P, g.get("slug", ""), preview) for b in g.get("blocks") or [])
    if not blocks:
        blocks = '<p class="meta">This page has no content yet.</p>'
    at = page_menu(g)
    menu = at if at in MENU_KEYS else ""
    crumbs = [MENU_NAMES[menu]] if menu else []
    crumbs.append(e(g.get("menu_label") or g["title"]))
    st, (start, end) = page_settings(g), page_days(g)
    about = [f'<a href="{{R}}departments/{d}.html">{e(B.DEPARTMENTS[d]["title"])}</a>' for d in st.get("departments") or [] if d in B.DEPARTMENTS]
    about += [f'<a href="{{R}}clubs/{c}.html">{e(B.CLUB_NAME[c])}</a>' for c in st.get("clubs") or [] if c in B.CLUB_NAME]
    badge = B.event_badge(start, end) if start else ""
    line = f'<p class="page-of">{badge}{" · ".join(about)}</p>' if about or badge else ""
    body = B.page_hero(g["title"], crumbs, e(g.get("summary") or "")) + \
        f'<section class="section"><div class="wrap dbpage" style="max-width:920px">{line}{blocks}</div></section>'
    B.layout(url, g["title"], body, menu or ("" if at != "top" else "top:" + g["slug"]),
             desc=(g.get("summary") or "")[:155], search_text=page_text(g), kind="page", sub=MENU_NAMES.get(menu, ""))


def build_pages(B, P):
    """Pages made in the admin. Staging builds also show each template, unlinked, under pages/templates/."""
    for g in pages():
        _render_page(B, P, f"pages/{g['slug']}.html", g)
    if not B.PRODUCTION and os.path.isfile(TEMPLATES_PATH):
        with open(TEMPLATES_PATH, encoding="utf-8") as f:
            tmpl = json.load(f)
        before = len(B.PAGES)
        for t in tmpl:
            g = {"slug": "template-" + t["key"], "title": "Template: " + t["title"], "summary": t.get("description", ""),
                 "menu": "none", "blocks": t["blocks"]}
            _render_page(B, P, f"pages/templates/{t['key']}.html", g, preview=True)
        del B.PAGES[before:]   # template previews are not in the site search
