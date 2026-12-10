"""The website's two forms and the database that receives them (admin/db/018_messages.sql, submit_message) offer the
same choices: the enquiry topics, and for a grievance who is writing and what it is about. Run by build.sh; skipped when
the admin panel is not next to this folder."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import site_config as S  # noqa: E402

sql_path = os.path.join(HERE, "..", "..", "newman-admin", "admin", "db", "018_messages.sql")
if not os.path.exists(sql_path):
    print("Forms: admin panel not next to this folder, so the database's lists were not compared.")
    sys.exit(0)
sql = open(sql_path, encoding="utf-8").read()
fn = sql[sql.index("create or replace function public.submit_message"):sql.index("revoke all on function public.submit_message")]
arrays = [re.findall(r"'([^']+)'", a) for a in re.findall(r"array\[((?:'[^']*'(?:,\s*)?)+)\]", fn, re.S)]
want = {"enquiry topics": S.ENQUIRY_CATEGORIES, "grievance roles": S.GRIEVANCE_ROLES, "grievance topics": S.GRIEVANCE_CATEGORIES}
problems = [name for name, lst in want.items() if lst not in arrays]
if problems:
    print("Forms: the website and the database list different choices for: " + ", ".join(problems))
    sys.exit(1)
print("Forms: the enquiry and grievance forms offer the choices the database accepts.")
