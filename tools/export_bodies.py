"""Write admin/db/seed_bodies.sql: a Board of Studies for each subject, as the department pages show them today
(the Head and teachers come from People automatically; the external members wait to be named), and the Governing
Body, Academic Council and Finance Committee as drafts with the positions the UGC regulations of 2023 set out,
filled in where the holder is known (the Principal, the Heads of Department).

Usage (from the project folder):  NEWMAN_DB_SNAPSHOT=/none python3 tools/export_bodies.py
Run seed_bodies.sql in the Supabase SQL Editor after 011_bodies.sql. It adds only what is not in the database
yet, so it never overwrites changes made in the admin panel.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
os.environ.setdefault("NEWMAN_DB_SNAPSHOT", "/none")
sys.argv = sys.argv[:1]
import build as B          # noqa: E402

PRINCIPAL = ("Prof. Dr. Jenni K. Alex", "Principal, Newman College, Thodupuzha")


def m(position, name="", designation=""):
    return {"position": position, "name": name, "designation": designation}


def boards():
    out, seen = [], set()
    for s in B.ORDER:
        for subj, teachers, chair in B.bos_boards(s):
            slug = B.bos_slug(subj)
            if slug in seen:
                continue
            seen.add(slug)
            dept = slug[4:] if slug[4:] in B.DEPARTMENTS else s          # a subject with its own department belongs to it
            members = [m(cat) for cat, k in B.BOS_EXTERNAL for _ in range(k)]
            out.append(dict(slug=slug, kind="bos", department=dept, subject=subj, title=f"Board of Studies in {subj}",
                            members=members, is_published=True, display_order=len(out)))
    return out


def heads():
    out = []
    for s in B.ORDER:
        for subj, teachers, chair in B.bos_boards(s):
            if chair and chair not in [x["name"] for x in out]:
                out.append(m("Head of Department", chair, f"Head, Department of {subj}, Newman College"))
    return out


def bodies():
    gb = [m("Chairperson (Chairman or President of the management)")] + [m("Member nominated by the management") for _ in range(4)] + \
         [m("Teacher of the college, nominated by the Principal on seniority by rotation") for _ in range(2)] + \
         [m("Educationist or industrialist, nominated by the management"), m("UGC nominee"),
          m("State Government nominee"), m("University nominee"), m("Principal (ex officio)", *PRINCIPAL)]
    ac = [m("Chairperson (Principal)", *PRINCIPAL)] + heads() + \
         [m("Teacher of the college, by rotation on seniority") for _ in range(4)] + \
         [m("Expert from outside the college, nominated by the Governing Body") for _ in range(4)] + \
         [m("University nominee (not below the rank of Professor)") for _ in range(3)] + \
         [m("Controller of Examinations"), m("Member Secretary (a teacher nominated by the Principal)")]
    fc = [m("Chairperson (Principal)", *PRINCIPAL), m("Nominee of the Governing Body (for two years)"),
          m("Senior-most teacher, nominated in rotation by the Principal (for two years)"),
          m("Finance Officer of the affiliating University")]
    return [
        dict(slug="governing-body", kind="governing-body", title="Governing Body", members=gb, is_published=False, display_order=0,
             about="The Governing Body of the autonomous college, separate from the management, reconstituted every three years. It meets at least twice a year."),
        dict(slug="academic-council", kind="academic-council", title="Academic Council", members=ac, is_published=False, display_order=1,
             about="Approves curricula, regulations, new programmes and schemes of evaluation, and advises the Governing Body on academic matters. It meets at least twice a year."),
        dict(slug="finance-committee", kind="finance-committee", title="Finance Committee", members=fc, is_published=False, display_order=2,
             about="An advisory body to the Governing Body: it considers the budget estimates and the audited accounts of the college."),
    ]


def lit(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, (list, dict)):
        return "'" + json.dumps(v, ensure_ascii=False).replace("'", "''") + "'::jsonb"
    return "'" + str(v).replace("'", "''") + "'"


def main():
    rows = boards() + bodies()
    cols = ["slug", "kind", "department", "subject", "title", "about", "members", "is_published", "display_order"]
    lines = ["-- Boards of Studies and statutory bodies to start from. Made by tools/export_bodies.py.",
             "-- Run after 011_bodies.sql. Adds only what is not yet in the database (never overwrites an edit).", ""]
    for r in rows:
        r.setdefault("about", "")
        vals = ", ".join(lit(r.get(c)) for c in cols)
        lines.append(f"insert into public.bodies ({', '.join(cols)}) values ({vals}) on conflict (slug) do nothing;")
    path = os.path.join(HERE, "..", "admin", "db", "seed_bodies.sql")
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{len(rows)} boards and bodies -> admin/db/seed_bodies.sql")


if __name__ == "__main__":
    main()
