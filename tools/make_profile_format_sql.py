# -*- coding: utf-8 -*-
"""Writes admin/db/015_profile_format.sql: every teacher's publications, talks and other activities in the one
format of src/profile_format.py, for the database (so the admin panel and the teachers' profile form show them
tidy too). Run once, on 6 December 2026, from what the website showed that day.

    python3 tools/make_profile_format_sql.py ../newman-admin/admin/db/015_profile_format.sql
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import build                      # noqa: E402  (the profiles as the website builds them)
import profile_format as PF       # noqa: E402

# Anju J. B.'s talks were added in the admin panel and are only in the database: as the website showed them.
ANJUJB_TALKS = [
    ("attended", "Data Analysis with R Studio, Training Workshop, Commacad Data Analysis Training Platform", "2026"),
    ("attended", "AI-Powered Research, International Faculty Development Programme, IIRA, Mumbai", "2026"),
    ("attended", "Ethical Use of Artificial Intelligence in Academic Research, International Online Workshop, Global Research and Training Centre and A V College of Arts and Science", "2026"),
    ("attended", "Data Analysis Using JAMOVI, National-Level Faculty Development Programme, IIRA, Thane, Mumbai", "2026"),
    ("training", "NEP 2020 Orientation and Sensitization ProgrammeNEP 2020 Orientation and Sensitization Programme, MMTTC, University of Calicut", "2026"),
    ("attended", "Statistical Applications and Data Analytics for Modern Research, Faculty Development Programme, SRM Institute of Science and Technology, Chennai", "2024"),
    ("attended", "Basic Statistical Analysis and Its Interpretation Using SPSS, International Workshop, Global Institute of Statistical Solutions", "2022"),
    ("paper", "Estimating Trends in COVID-19 Monthly Infected Cases and Deaths Based on Panel Data Modeling, nternational Conference on Recent Trends in Stochastic Modeling and Its Applications, Manonmaniam Sundaranar University", "2022"),
    ("paper", "Panel Data Modeling of COVID-19 Cases and Deaths, Sixth International Conference on Recent Trends in Statistical Theory and Applications, University of Kerala, Thiruvananthapuram", "2022"),
]
ANJUJB_OTHER = ["Research paper writing, Research Foundation of India, 2025",
                "FDPs on statistical applications and data analytics, SRM Institute of Science and Technology, 2024"]


# Experience as the database holds it, where the website's data was corrected after the database was filled
# (Psychology: Sr. Therese, Head 2023–2026; Fr. Georgekutty, Head from 2026; the college, 6 December 2026)
EXP_IN_DB = {
    "sr-therese": [("Assistant Professor on Contract & Head, Department of Psychology", "Newman College, Thodupuzha", "2023–")],
    "dr-fr-georgekutty": [("Assistant Professor on Contract & Head, Department of Psychology", "Newman College, Thodupuzha", "")],
}


def lit(x):
    return "'" + json.dumps(x, ensure_ascii=False).replace("'", "''") + "'::jsonb"


def main(out):
    rows = []
    exps = []
    dept_of = {build.fac_slug(f["name"]): build.DEPARTMENTS[d]["title"] for d in build.DEPARTMENTS for f in build.DEPARTMENTS[d]["faculty"]}
    for slug in sorted(build.FPROF):
        p = build.FPROF[slug]
        pubs_old = p.get("pubs", [])
        other_old = list(p.get("other", []))
        talks_old = []
        if slug == "anjujb":
            talks_old = [{"type": k, "title": t, "event": "", "date": y} for k, t, y in ANJUJB_TALKS]
            other_old = ANJUJB_OTHER
        pubs = []
        for x in pubs_old:
            doi = build.PUB_DOI.get((slug, build._tkey(x[1]))) or build.DOI_BY_TITLE.get(build._tkey(x[1]))
            n = PF.normalize_pub(x, doi)
            if n:
                pubs.append(n)
        talks2, other = PF.split_other(other_old)
        talks = [PF.normalize_talk(t) for t in talks_old] + talks2
        # Experience keeps posts only: roles to College roles, other work to Other activities (the Head of the
        # Department is not stored: the website takes it from the Head tick)
        exp_old = [dict(zip(("post", "org", "years"), (list(x) + ["", "", ""])[:3])) for x in EXP_IN_DB.get(slug, p.get("exp", []))]
        roles_old = list(p.get("college_roles") or [])
        posts, roles, other = PF.split_experience(p.get("exp"), roles_old, other)
        posts = [(f"Head, {dept_of.get(slug, '')}" if rl == "Head of the Department" and dept_of.get(slug) else rl, o, y) for rl, o, y in posts]
        exp_new = [dict(zip(("post", "org", "years"), x)) for x in posts]
        if exp_new != exp_old or roles != roles_old:
            exps.append((slug, exp_old, roles_old, exp_new, roles))
        if not (pubs_old or other_old or talks_old):
            continue
        rows.append((slug, len(pubs_old), len(talks_old), len(other_old), pubs, talks, other))
    with open(out, "w", encoding="utf-8") as f:
        f.write("""-- One format for publications and for talks, seminars and programmes, in every teacher's profile
-- (src/profile_format.py in the website's source; made by tools/make_profile_format_sql.py on 6 December 2026).
--   Publication:      Authors, Title, Journal or conference, Vol. 12, 2024.      (volume in a field of its own)
--   Talk or seminar:  Event, Title of the talk, Invited talk, 2024.             (event, title, type, year)
-- Lines that were talks written as sentences under "other activities" become talks; the rest stay, tidied.
-- Experience keeps posts, each on its own line: Assistant Professor, Associate Professor, Postdoctoral Fellow, ..., and
-- Head, Department of ... (with the same years), Vice-Principal, Bursar, Principal. "Assistant Professor & Head" becomes
-- two posts; Vice-Principal and Bursar move from College roles to Experience. Roles (IQAC Coordinator, a mentor) move
-- to College roles and other work to Other activities.
--
-- A teacher's publications, talks and other lines are rewritten only if the profile still holds as many of them as
-- the website showed on 6 December 2026; Experience and College roles only if they are exactly as they were then.
-- Anyone changed since is left as they are and named in the table at the end.
--
-- One statement, so it runs whole or not at all, in any SQL editor. Run it once in the Supabase SQL editor; it ends
-- with a one-row table of what it did. Running it again changes nothing more.
with fmt (slug, n_pubs, n_talks, n_other, pubs, talks, other) as (values
""")
        f.write(",\n".join(f"('{s}', {a}, {b}, {c},\n  {lit(pu)},\n  {lit(t)},\n  {lit(o)})" for s, a, b, c, pu, t, o in rows))
        f.write("""
),
ex (slug, exp_old, roles_old, exp, roles) as (values
""" + ",\n".join(f"('{s}',\n  {lit(eo)},\n  {lit(ro)},\n  {lit(en)},\n  {lit(rn)})" for s, eo, ro, en, rn in exps) + """
),
-- teachers whose publications, talks and other lines are put in the format now
f_ok as (
  select p.id, f.* from public.people p join fmt f on f.slug = p.slug
   where p.kind = 'faculty'
     and coalesce(jsonb_array_length(case when jsonb_typeof(p.profile->'pubs') = 'array' then p.profile->'pubs' end), 0) = f.n_pubs
     and coalesce(jsonb_array_length(case when jsonb_typeof(p.profile->'talks') = 'array' then p.profile->'talks' end), 0) = f.n_talks
     and coalesce(jsonb_array_length(case when jsonb_typeof(p.profile->'other') = 'array' then p.profile->'other' end), 0) = f.n_other
     and not (coalesce(p.profile->'pubs', '[]'::jsonb) = f.pubs and coalesce(p.profile->'talks', '[]'::jsonb) = f.talks
              and coalesce(p.profile->'other', '[]'::jsonb) = f.other)),
-- teachers whose Experience and College roles are rewritten now
e_ok as (
  select p.id, x.* from public.people p join ex x on x.slug = p.slug
   where p.kind = 'faculty' and coalesce(p.profile->'exp', '[]'::jsonb) = x.exp_old
     and coalesce(p.profile->'college_roles', '[]'::jsonb) = x.roles_old),
-- any other teacher whose Experience (edited in the admin panel) still has a post written as "… & Head, Subject":
-- that line becomes two, "Head, Department of Subject" and "… , Subject", with the same years; the rest stays
s_ok as (
  select p.id, (
    select jsonb_agg(y.v order by t.o, y.k)
      from jsonb_array_elements(p.profile->'exp') with ordinality t(e, o)
      cross join lateral (
        select 1 as k, case when t.e->>'post' ~ '^.+\\s*&\\s*Head,\\s*\\S'
                            then t.e || jsonb_build_object('post', 'Head, ' || case when substring(t.e->>'post' from '&\\s*Head,\\s*(.+)$') ~ '^Department of '
                                 then substring(t.e->>'post' from '&\\s*Head,\\s*(.+)$') else 'Department of ' || substring(t.e->>'post' from '&\\s*Head,\\s*(.+)$') end)
                            else t.e end as v
        union all
        select 2, t.e || jsonb_build_object('post', regexp_replace(t.e->>'post', '\\s*&\\s*Head,\\s*', ', '))
         where t.e->>'post' ~ '^.+\\s*&\\s*Head,\\s*\\S') y) as exp
    from public.people p
   where p.kind = 'faculty' and jsonb_typeof(p.profile->'exp') = 'array'
     and p.id not in (select id from e_ok)
     and exists (select 1 from jsonb_array_elements(p.profile->'exp') e where e->>'post' ~ '^.+\\s*&\\s*Head,\\s*\\S')),
ids as (select id from f_ok union select id from e_ok union select id from s_ok),
done as (
  update public.people p
     set profile = ((coalesce(p.profile, '{}'::jsonb)
           - (case when f.id is not null then array['pubs', 'talks', 'other'] else array[]::text[] end)
           - (case when e.id is not null then array['exp', 'college_roles'] when sp.id is not null then array['exp'] else array[]::text[] end))
         || case when f.id is not null and jsonb_array_length(f.pubs) > 0 then jsonb_build_object('pubs', f.pubs) else '{}'::jsonb end
         || case when f.id is not null and jsonb_array_length(f.talks) > 0 then jsonb_build_object('talks', f.talks) else '{}'::jsonb end
         || case when f.id is not null and jsonb_array_length(f.other) > 0 then jsonb_build_object('other', f.other) else '{}'::jsonb end
         || case when e.id is not null then jsonb_build_object('exp', e.exp) else '{}'::jsonb end
         || case when e.id is not null and jsonb_array_length(e.roles) > 0 then jsonb_build_object('college_roles', e.roles) else '{}'::jsonb end
         || case when e.id is null and sp.id is not null then jsonb_build_object('exp', sp.exp) else '{}'::jsonb end)
    from ids left join f_ok f on f.id = ids.id left join e_ok e on e.id = ids.id left join s_ok sp on sp.id = ids.id
   where p.id = ids.id
  returning p.id)
-- What happened (counted from the profiles as they were before this statement)
select (select count(*) from f_ok) as "teachers put in the new format",
       (select count(*) from fmt f join public.people p on p.slug = f.slug and p.kind = 'faculty'
         where coalesce(p.profile->'pubs', '[]'::jsonb) = f.pubs and coalesce(p.profile->'talks', '[]'::jsonb) = f.talks
           and coalesce(p.profile->'other', '[]'::jsonb) = f.other) as "already in it",
       coalesce((select string_agg(f.slug, ', ' order by f.slug) from fmt f join public.people p on p.slug = f.slug and p.kind = 'faculty'
                  where f.slug not in (select slug from f_ok)
                    and not (coalesce(p.profile->'pubs', '[]'::jsonb) = f.pubs and coalesce(p.profile->'talks', '[]'::jsonb) = f.talks
                             and coalesce(p.profile->'other', '[]'::jsonb) = f.other)), 'none') as "left as they were (changed since)",
       (select count(*) from e_ok) + (select count(*) from s_ok) as "Experience lists rewritten",
       coalesce((select string_agg(x.slug, ', ' order by x.slug) from ex x join public.people p on p.slug = x.slug and p.kind = 'faculty'
                  where x.slug not in (select slug from e_ok) and p.id not in (select id from s_ok)
                    and not (coalesce(p.profile->'exp', '[]'::jsonb) = x.exp and coalesce(p.profile->'college_roles', '[]'::jsonb) = x.roles)
                    -- only those still needing it: a post written as "… & Head", or an office or headship under College roles
                    and (exists (select 1 from jsonb_array_elements(case when jsonb_typeof(p.profile->'exp') = 'array' then p.profile->'exp' else '[]'::jsonb end) e
                                  where e->>'post' ~* '&\\s*head\\y|^head\\s*&')
                         or exists (select 1 from jsonb_array_elements_text(case when jsonb_typeof(p.profile->'college_roles') = 'array' then p.profile->'college_roles' else '[]'::jsonb end) r
                                     where r ~* '^(vice[- ]principal|bursar|principal|head\\y)'))), 'none') as "Experience left as it was (changed since)",
       (select count(*) from done) as "profiles changed";
""")
    print(f"{out}: {len(exps)} Experience lists with roles taken out;", end=" ")
    print(f"{len(rows)} teachers, {sum(len(r[4]) for r in rows)} publications, {sum(len(r[5]) for r in rows)} talks, {sum(len(r[6]) for r in rows)} other lines")


if __name__ == "__main__":
    main(sys.argv[1])
