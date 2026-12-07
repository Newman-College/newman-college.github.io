"""Writes admin/db/016_profile_sections.sql: research supervision as structured entries (src/guidance_2612.py),
for each teacher whose supervision is still the paragraph it was on 6 December 2026.
    python3 tools/make_profile_sections_sql.py ../newman-admin/admin/db/016_profile_sections.sql"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import guidance_2612 as G  # noqa: E402


def lit(x):
    return "'" + json.dumps(x, ensure_ascii=False).replace("'", "''") + "'::jsonb"


def text(x):
    return "'" + x.replace("'", "''") + "'"


def main(out):
    rows = ",\n".join(f"({text(slug)},\n  {text(G.LIVE_TEXT[slug])},\n  {lit(G.GUIDANCE[slug])})" for slug in sorted(G.GUIDANCE))
    sql = """-- Research supervision as points (tools/make_profile_sections_sql.py, from src/guidance_2612.py, 7 December 2026).
-- Each teacher's supervision paragraph becomes {guide, subject, university, centre, since, scholars, other}: the website,
-- the teachers' form and the admin panel show it as points (research guide, research centre, then the scholars counted
-- as current, theses submitted and PhDs awarded). Only a paragraph still exactly as it was on 6 December 2026 is changed;
-- anyone changed since is left as they are and named at the end. NET, SET and JRF, and the kinds of programme for talks,
-- need nothing here.
--
-- One statement, so it runs whole or not at all. Run it once in the Supabase SQL editor; it ends with a one-row table.
-- Running it again changes nothing more.
with g (slug, was, guidance) as (values
""" + rows + """
),
ok as (
  select p.id, g.slug, g.guidance from public.people p join g on g.slug = p.slug
   where p.kind = 'faculty' and jsonb_typeof(p.profile->'guidance') = 'string'
     and btrim(regexp_replace(p.profile->>'guidance', '\\s+', ' ', 'g')) = btrim(regexp_replace(g.was, '\\s+', ' ', 'g'))),
done as (
  update public.people p set profile = jsonb_set(p.profile, '{guidance}', ok.guidance)
    from ok where p.id = ok.id
  returning p.id)
select (select count(*) from done) as "research supervision put as points",
       (select count(*) from g join public.people p on p.slug = g.slug and p.kind = 'faculty' where p.profile->'guidance' = g.guidance) as "already as points",
       coalesce((select string_agg(g.slug, ', ' order by g.slug) from g join public.people p on p.slug = g.slug and p.kind = 'faculty'
                  where g.slug not in (select slug from ok) and p.profile->'guidance' is distinct from g.guidance), 'none') as "left as they were (changed since)";
"""
    with open(out, "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"{out}: {len(G.GUIDANCE)} teachers")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "newman-admin", "admin", "db", "016_profile_sections.sql"))
