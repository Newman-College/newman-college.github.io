"""Notices kept in a spreadsheet: content/notices.csv (open it in Excel or LibreOffice, save as CSV UTF-8).

Columns: date, category, title, text, department, link
  date        YYYY-MM-DD, e.g. 2027-01-15
  category    admissions, exams, timetables, results, events, achievements, research, news or tenders
  title       short headline (required)
  text        the notice itself, in full sentences (required)
  department  optional department page name, e.g. mathematics, physics, commerce
  link        optional: a PDF or web address for the full notice
Each row becomes a page under news/ and appears on the Notices page, on the home page and in search.
The build stops with a clear message if a row is wrong, so a mistake never reaches the live site."""
import csv, datetime, os, re

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "notices.csv")
CATEGORIES = {"admissions", "exams", "timetables", "results", "events", "achievements", "research", "news", "tenders"}


class NoticeError(ValueError):
    pass


def _slug(t):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:70] or "notice"


def load(departments=()):
    out, seen = [], set()
    if not os.path.isfile(PATH):
        return _with_db(out, seen, departments)
    with open(PATH, encoding="utf-8-sig", newline="") as f:
        for n, row in enumerate(csv.DictReader(f), start=2):
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
            if not any(row.values()):
                continue
            where = f"content/notices.csv, row {n}"
            try:
                d = datetime.date.fromisoformat(row.get("date", ""))
            except ValueError:
                raise NoticeError(f"{where}: date must look like 2027-01-15 (got {row.get('date')!r}).")
            cat = row.get("category", "").lower()
            if cat not in CATEGORIES:
                raise NoticeError(f"{where}: category must be one of {', '.join(sorted(CATEGORIES))} (got {cat!r}).")
            if not row.get("title"):
                raise NoticeError(f"{where}: the title is empty.")
            if len(row.get("text", "")) < 10:
                raise NoticeError(f"{where}: write the notice text (at least a sentence).")
            dep = row.get("department", "").lower()
            if dep and departments and dep not in departments:
                raise NoticeError(f"{where}: unknown department {dep!r}. Use one of: {', '.join(sorted(departments))}.")
            link = row.get("link", "")
            if link and not re.match(r"^(https://|/|uploads/|assets/)", link):
                raise NoticeError(f"{where}: the link must start with https:// (got {link!r}).")
            slug = f"{d.isoformat()}-{_slug(row['title'])}"
            while slug in seen:
                slug += "-2"
            seen.add(slug)
            out.append({"date": d.isoformat(), "category": cat, "title": row["title"], "text": row["text"], "dept": dep, "link": link, "slug": slug})
    return _with_db(out, seen, departments)


def _with_db(out, seen, departments):
    """Adds the notices entered in the admin panel (db_content.py), when a database snapshot is present."""
    import db_content
    for n in db_content.notices(departments):
        if n["slug"] in seen:
            continue
        seen.add(n["slug"])
        out.append(n)
    return sorted(out, key=lambda x: x["date"], reverse=True)
