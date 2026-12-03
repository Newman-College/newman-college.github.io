"""Write admin/db/seed_texts.sql: today's page texts (About the college, the Principal's message, each department's
introduction, vision, mission, message from the Head, history and milestones), so the admin panel starts from them.

Usage (from the project folder):  NEWMAN_DB_SNAPSHOT=/none python3 tools/export_texts.py
Run seed_texts.sql in the Supabase SQL Editor after 010_page_texts.sql. It adds only texts that are not in the
database yet, so it never overwrites a text changed in the admin panel.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
os.environ.setdefault("NEWMAN_DB_SNAPSHOT", "/none")
sys.argv = sys.argv[:1]
import build as B          # noqa: E402
import data_pages as DP    # noqa: E402


def texts():
    out = {
        "college.story": list(B.ABOUT_PARAS),
        "college.vision": DP.VISION,
        "college.mission": list(DP.MISSION),
        "college.milestones": [{"year": y, "text": t} for y, t in B.MILESTONES],
        "principal.message": list(B.PRINCIPAL["message"]),
    }
    for s in B.ORDER:
        d = B.DEPARTMENTS[s]
        out[f"dept.{s}.overview"] = B.OVERVIEW.get(s) or ""
        out[f"dept.{s}.vision"] = d.get("vision") or ""
        out[f"dept.{s}.mission"] = list(d.get("mission") or [])
        out[f"dept.{s}.hod_message"] = B.HOD_MESSAGES.get(s) or ""
        out[f"dept.{s}.history"] = list(B.HISTORY.get(s) or [])
        out[f"dept.{s}.milestones"] = [{"year": y, "text": t} for y, t in d.get("milestones") or []]
    return {k: v for k, v in out.items() if v}        # only texts that exist; empty ones stay with the built-in default


def sql(v):
    return "'" + json.dumps(v, ensure_ascii=False).replace("'", "''") + "'::jsonb"


def main():
    t = texts()
    lines = ["-- Today's page texts, so the admin panel starts from them. Made by tools/export_texts.py.",
             "-- Run after 010_page_texts.sql. Adds only texts not yet in the database (never overwrites an edit).", ""]
    for k in sorted(t):
        lines.append(f"insert into public.page_texts (key, value) values ('{k}', {sql(t[k])}) on conflict (key) do nothing;")
    path = os.path.join(HERE, "..", "admin", "db", "seed_texts.sql")
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{len(t)} texts -> admin/db/seed_texts.sql")


if __name__ == "__main__":
    main()
