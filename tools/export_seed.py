#!/usr/bin/env python3
"""Writes admin/db/seed_content.sql: the website's current teachers (with their profiles), office staff,
the lists behind the admin's pickers (departments, clubs and forums, cells) and the page templates.

Run it once, then run the SQL file once in the Supabase SQL Editor (after 001 to 007).
It never overwrites anything already in the database (every insert is 'on conflict do nothing'),
so running it again after editing in the admin panel changes nothing.

    python3 tools/export_seed.py            writes admin/db/seed_content.sql
    python3 tools/export_seed.py --check    also checks that every value passes the database's rules"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
os.environ.pop("NEWMAN_DB_SNAPSHOT", None)
os.environ["NEWMAN_DB_SNAPSHOT"] = os.path.join(ROOT, "no-snapshot-for-export.json")   # export the Python data, never a snapshot
sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if a == "--check"]

import pages_v4 as P   # noqa: E402  (importing runs the data patches; main() is not called)
import build as B      # noqa: E402
import db_content      # noqa: E402

OUT = os.path.join(ROOT, "admin", "db", "seed_content.sql")


def q(v):
    """SQL literal."""
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def qj(v):
    return q(json.dumps(v, ensure_ascii=False, separators=(",", ":"))) + "::jsonb"


def slugify(t, n=60):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t.lower())).strip("-")[:n].strip("-")


LEVELS = [(r"post-?doc", "postdoc"), (r"^ph\.?\s?d|doctor", "phd"), (r"m\.?\s?phil", "mphil"), (r"\b(net|set|jrf|gate|slet)\b", "net"),
          (r"\bb\.?\s?ed\b|\bm\.?\s?ed\b", "bed"), (r"^(m\.?\s?(sc|a|com|ba|ca|lisc|lib|p\.?ed|tech|s)\b|ma\b|msc\b|mcom\b|master)", "pg"),
          (r"^(b\.?\s?(sc|a|com|ba|ca|tech|p\.?ed|lisc)\b|ba\b|bsc\b|bcom\b|bachelor)", "ug"), (r"diploma|pgd|certificate", "diploma")]


def level_of(degree):
    d = degree.strip().lower()
    for pat, lev in LEVELS:
        if re.search(pat, d):
            return lev
    return "other"


def tup(x, n, what, slug):
    if not isinstance(x, (list, tuple)) or len(x) != n:
        raise SystemExit(f"{slug}: a {what} entry does not have {n} parts: {x!r}")
    return ["" if v is None else v for v in x]


def profile_of(slug):
    p = B.FPROF.get(slug, {})
    allowed = {"edu", "exp", "interests", "pubs", "pubs_total", "projects", "awards", "roles", "college_roles", "guidance", "links", "other"}
    unknown = set(p) - allowed
    if unknown:
        raise SystemExit(f"{slug}: profile fields the admin does not know yet: {sorted(unknown)}")
    out = {}
    if "edu" in p:
        out["edu"] = [dict(zip(("degree", "institution", "years"), tup(x, 3, "education", slug)), level=level_of(x[0])) for x in p["edu"]]
    if "exp" in p:
        out["exp"] = [dict(zip(("post", "org", "years"), tup(x, 3, "experience", slug))) for x in p["exp"]]
    if "pubs" in p:
        pubs = []
        for x in p["pubs"]:
            a, t, v, y = tup(x, 4, "publication", slug)
            d = {"authors": a, "title": t, "venue": v, "year": y}
            doi = B.PUB_DOI.get((slug, B._tkey(t)))
            if doi:
                d["doi"] = doi
            pubs.append(d)
        out["pubs"] = pubs
    if "projects" in p:
        out["projects"] = [dict(zip(("title", "agency", "amount", "period"), tup(x, 4, "project", slug))) for x in p["projects"]]
    for k in ("interests", "awards", "roles", "college_roles", "other"):
        if k in p:
            out[k] = list(p[k])
    for k in ("guidance", "pubs_total"):
        if k in p:
            out[k] = p[k]
    if "links" in p:
        out["links"] = dict(p["links"])
        for k, v in out["links"].items():
            if k not in db_content.LINK_RULES or not re.match(db_content.LINK_RULES[k], str(v)):
                raise SystemExit(f"{slug}: link {k}={v!r} would be dropped by the build; fix it first.")
    if slug in B.ABOUT_OVERRIDE:
        out["about"] = B.ABOUT_OVERRIDE[slug]
    return out


def main():
    check = "--check" in sys.argv
    lines = ["-- Newman College admin database: the website's current content, for the admin panel.",
             "-- Made by tools/export_seed.py. Run once in Supabase SQL Editor after 001 to 007.",
             "-- Nothing already in the database is changed: every insert skips rows that exist.", ""]
    # Lists behind the pickers
    lines.append("-- Departments, clubs and forums, cells")
    rows = [("department", s, B.DEPARTMENTS[s]["name"], i) for i, s in enumerate(B.ORDER)]
    rows += [("club", s, n, i) for i, (s, n) in enumerate(B.CLUB_LIST)]
    rows += [("cell", c[0], c[1], i) for i, c in enumerate(P.CELLS_FULL)]
    for t, s, n, i in rows:
        if not re.match(r"^[a-z0-9][a-z0-9-]{0,60}$", s):
            raise SystemExit(f"list entry {t}:{s} is not a valid key")
        lines.append(f"insert into public.tag_options (tag_type, tag, label, sort_order) values ({q(t)}, {q(s)}, {q(n)}, {i}) on conflict do nothing;")
    # Teachers
    lines += ["", "-- Teachers, in each department's official order, with their profiles"]
    seen = set()
    nfac = 0
    for s in B.ORDER:
        for i, f in enumerate(B.DEPARTMENTS[s]["faculty"]):
            slug = B.fac_slug(f["name"])
            if not slug or slug in seen or not re.match(r"^[a-z0-9][a-z0-9-]{1,80}$", slug):
                raise SystemExit(f"{f['name']}: missing, repeated or invalid web address {slug!r}")
            seen.add(slug)
            photo = f.get("photo") or None
            if photo and not re.match(r"^(\{R\}assets/|https://)[^\"<>\s]*$", photo):
                raise SystemExit(f"{f['name']}: photo address {photo!r} is not accepted by the database")
            email = f.get("email") or None
            if email and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
                raise SystemExit(f"{f['name']}: e-mail {email!r} is not accepted by the database")
            prof = profile_of(slug)
            lines.append("insert into public.people (slug, kind, name, designation, qualification, official_email, department, is_head, photo_ref, subgroup, display_order, profile) values ("
                         + ", ".join([q(slug), q("faculty"), q(f["name"]), q(f.get("desig") or None), q(f.get("qual") or None), q(email), q(s),
                                      q(bool(f.get("head"))), q(photo), q(f.get("group") or None), q(i), qj(prof)]) + ") on conflict do nothing;")
            nfac += 1
    # Office staff
    lines += ["", "-- Office staff, by group"]
    n = 0
    for g, members in P.OFFICE_STAFF:
        for name, role in members:
            base = "staff-" + slugify(name, 70)
            slug, k = base, 2
            while slug in seen:
                slug, k = f"{base}-{k}", k + 1
            seen.add(slug)
            lines.append("insert into public.people (slug, kind, name, designation, subgroup, display_order) values ("
                         + ", ".join([q(slug), q("office_staff"), q(name), q(role or None), q(g), q(n)]) + ") on conflict do nothing;")
            n += 1
    # Page templates
    lines += ["", "-- Page templates (never shown on the website; new pages start from them)"]
    with open(db_content.TEMPLATES_PATH, encoding="utf-8") as fh:
        tmpl = json.load(fh)
    for t in tmpl:
        lines.append("insert into public.pages (slug, title, description, menu, blocks, template_key, is_template, is_published) values ("
                     + ", ".join([q("template-" + t["key"]), q(t["title"]), q(t["description"]), q(t.get("menu", "none")), qj(t["blocks"]),
                                  q(t["key"]), "true", "false"]) + ") on conflict do nothing;")
    sql = "\n".join(lines) + "\n"
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(sql)
    print(f"{OUT}: {nfac} teachers, {n} office staff, {len(rows)} list entries, {len(tmpl)} templates, {len(sql.encode()) // 1024} KB")


if __name__ == "__main__":
    main()
