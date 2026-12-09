"""Writes admin/db/017_research_scholars.sql: the college's list of research scholars, kept in the admin panel
(Research scholars), with the scholars and PhDs the website lists today (src/data.py and the departments' lists).
    NEWMAN_DB_SNAPSHOT=/nonexistent.json python3 tools/make_research_scholars_sql.py ../newman-admin/admin/db/017_research_scholars.sql"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
os.environ.setdefault("NEWMAN_DB_SNAPSHOT", "/nonexistent.json")
import pages_v4  # noqa: E402,F401  (builds the data)
import build as B  # noqa: E402


def q(x):
    return "'" + str(x or "").replace("'", "''") + "'"


def rows():
    out, order = [], 0
    for s in B.ORDER:
        r = B.DEPARTMENTS[s].get("research") or {}
        disc = B.DISCIPLINE.get(s, B.DEPARTMENTS[s]["name"])
        for x in r.get("scholars", []):
            order += 1
            out.append((x["name"], s, x.get("disc") or disc, x.get("topic") or "", x.get("guide") or "", x.get("centre") or "Newman College",
                        x.get("mode") or "", x.get("state") or "ongoing", x.get("year") or "", x.get("joined") or "", x.get("done") or "", order))
        for t in r.get("phds", []):
            n, ti, y, g = B.phd_row(t)
            order += 1
            out.append((n, s, disc, "" if ti == "Title to be added" else ti, g, "Newman College", "", "awarded", "", "", y, order))
    return out


SQL = """-- 017: Research scholars, kept in the admin panel
-- The college's list of research scholars: one row for each scholar, with the department, the subject, the guide, the
-- research centre, full-time or part-time, where the PhD stands (ongoing, thesis submitted, PhD awarded), the year of
-- registration, the date of joining, and the year the thesis was submitted or the PhD awarded. The website shows them
-- on the Research page (Research scholars, PhDs produced), in each department's Research tab and on each guide's page.
-- A Sub-Admin may be given the 'research' permission to add, change and remove them.
-- Run after 016. Safe to run again: the scholars below are added only if that department does not list them already,
-- and a year of registration is filled in only where the list has none (so nothing typed in the admin is changed).

-- ---------------------------------------------------------------------------
-- 1. The permission a Sub-Admin can be given: 'research'
-- ---------------------------------------------------------------------------
alter table public.user_permissions drop constraint if exists user_permissions_module_check;
alter table public.user_permissions add constraint user_permissions_module_check
  check (module = any (public.item_kinds() || array['pages', 'texts', 'bodies', 'research']));

-- ---------------------------------------------------------------------------
-- 2. The list
-- ---------------------------------------------------------------------------
create table if not exists public.research_scholars (
  id               uuid primary key default gen_random_uuid(),
  name             text not null check (length(btrim(name)) between 2 and 150),
  department       text not null,
  subject          text not null default '' check (length(subject) <= 100),
  topic            text not null default '' check (length(topic) <= 500),
  guide            text not null default '' check (length(guide) <= 150),
  centre           text not null default 'Newman College' check (length(centre) <= 200),
  mode             text not null default '' check (mode in ('', 'full-time', 'part-time')),
  status           text not null default 'ongoing' check (status in ('ongoing', 'submitted', 'awarded')),
  year_registered  text not null default '' check (year_registered ~ '^((19|20)[0-9]{2})?$'),
  joined_on        date,
  year_completed   text not null default '' check (year_completed ~ '^((19|20)[0-9]{2})?$'),
  is_published     boolean not null default true,
  display_order    integer not null default 1000,
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now(),
  updated_by       uuid default auth.uid()
);
create unique index if not exists research_scholars_one on public.research_scholars (department, lower(btrim(name)));

-- A scholar belongs to a department in the Lists; names are kept tidy; an ongoing PhD has no year of completion.
create or replace function public.research_scholars_check() returns trigger
language plpgsql set search_path = public as $$
begin
  new.name := btrim(regexp_replace(new.name, '\\s+', ' ', 'g'));
  new.guide := btrim(regexp_replace(new.guide, '\\s+', ' ', 'g'));
  new.subject := btrim(new.subject);
  new.topic := btrim(regexp_replace(new.topic, '\\s+', ' ', 'g'));
  new.centre := coalesce(nullif(btrim(new.centre), ''), 'Newman College');
  if not exists (select 1 from public.tag_options o where o.tag_type = 'department' and o.tag = new.department) then
    raise exception 'No department "%" in the Lists.', new.department using errcode = '23514';
  end if;
  if new.status = 'ongoing' then new.year_completed := ''; end if;
  new.updated_at := now();
  new.updated_by := auth.uid();
  return new;
end $$;
drop trigger if exists research_scholars_check on public.research_scholars;
create trigger research_scholars_check before insert or update on public.research_scholars
  for each row execute function public.research_scholars_check();
drop trigger if exists research_scholars_audit on public.research_scholars;
create trigger research_scholars_audit after insert or update or delete on public.research_scholars
  for each row execute function public.audit_row();

-- ---------------------------------------------------------------------------
-- 3. Who may read and change it
-- ---------------------------------------------------------------------------
-- The public sees the scholars marked as shown; the Super Admin and Sub-Admins with the 'research' permission see,
-- add, change and remove all of them.
alter table public.research_scholars enable row level security;
drop policy if exists research_scholars_read on public.research_scholars;
create policy research_scholars_read on public.research_scholars for select to anon, authenticated
  using (is_published or public.can_write_module('research'));
drop policy if exists research_scholars_insert on public.research_scholars;
create policy research_scholars_insert on public.research_scholars for insert to authenticated
  with check (public.can_write_module('research'));
drop policy if exists research_scholars_update on public.research_scholars;
create policy research_scholars_update on public.research_scholars for update to authenticated
  using (public.can_write_module('research')) with check (public.can_write_module('research'));
drop policy if exists research_scholars_delete on public.research_scholars;
create policy research_scholars_delete on public.research_scholars for delete to authenticated
  using (public.can_write_module('research'));
revoke all on public.research_scholars from anon, authenticated;
grant select on public.research_scholars to anon;
grant select, insert, update, delete on public.research_scholars to authenticated;
grant select, insert, update, delete on public.research_scholars to service_role;

-- ---------------------------------------------------------------------------
-- 4. What the website downloads: as before, and the scholars
-- ---------------------------------------------------------------------------
create or replace function public.site_snapshot() returns jsonb
language sql stable security invoker set search_path = public as $$
  select jsonb_build_object(
    'version', 1,
    'generated_at', now(),
    'tag_options', coalesce((
      select jsonb_agg(jsonb_build_object('type', o.tag_type, 'tag', o.tag, 'label', o.label, 'order', o.sort_order)
                       order by o.tag_type, o.sort_order, o.label)
        from public.tag_options o where o.is_active), '[]'::jsonb),
    'people', coalesce((
      select jsonb_agg(jsonb_build_object(
               'slug', p.slug, 'kind', p.kind, 'name', p.name, 'designation', p.designation,
               'qualification', p.qualification, 'email', p.official_email, 'department', p.department,
               'is_head', p.is_head, 'photo_ref', p.photo_ref, 'photo_path', p.photo_path,
               'subgroup', p.subgroup, 'order', p.display_order, 'profile', p.profile,
               'official_phone', p.official_phone)
             order by p.kind, p.department nulls last, p.display_order, p.name)
        from public.people p where p.is_active), '[]'::jsonb),
    'items', coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', i.id, 'slug', i.slug, 'kind', i.kind, 'title', i.title, 'body', i.body,
               'link_url', i.link_url, 'event_date', i.event_date, 'published_at', i.published_at,
               'extra', i.extra,
               'tags', coalesce((select jsonb_agg(jsonb_build_object('type', t.tag_type, 'tag', t.tag)
                                                  order by t.tag_type, t.tag)
                                   from public.item_tags t where t.item_id = i.id), '[]'::jsonb),
               'files', coalesce((select jsonb_agg(jsonb_build_object('path', f.storage_path, 'mime', f.mime_type,
                                                                      'size', f.size_bytes) order by f.uploaded_at)
                                    from public.files f where f.item_id = i.id), '[]'::jsonb))
             order by i.event_date desc nulls last, i.published_at desc nulls last)
        from public.items i where i.is_published), '[]'::jsonb),
    'pages', coalesce((
      select jsonb_agg(jsonb_build_object(
               'slug', g.slug, 'title', g.title, 'summary', g.summary, 'menu', g.menu,
               'menu_label', g.menu_label, 'blocks', g.blocks, 'published_at', g.published_at)
             order by g.menu, g.title)
        from public.pages g where g.is_published and not g.is_template), '[]'::jsonb),
    'texts', coalesce((select jsonb_object_agg(t.key, t.value) from public.page_texts t), '{}'::jsonb),
    'bodies', coalesce((
      select jsonb_agg(jsonb_build_object(
               'slug', b.slug, 'kind', b.kind, 'department', b.department, 'subject', b.subject, 'title', b.title,
               'about', b.about, 'term', b.term, 'include_faculty', b.include_faculty,
               'members', b.members, 'meetings', b.meetings, 'order', b.display_order)
             order by b.kind, b.display_order, b.title)
        from public.bodies b where b.is_published), '[]'::jsonb),
    'scholars', coalesce((
      select jsonb_agg(jsonb_build_object(
               'name', r.name, 'department', r.department, 'subject', r.subject, 'topic', r.topic, 'guide', r.guide,
               'centre', r.centre, 'mode', r.mode, 'status', r.status, 'year_registered', r.year_registered,
               'joined_on', r.joined_on, 'year_completed', r.year_completed)
             order by r.department, r.display_order, r.created_at, r.name)
        from public.research_scholars r where r.is_published), '[]'::jsonb),
    'retired', public.retired_people()
  );
$$;
grant execute on function public.site_snapshot() to anon, authenticated, service_role;

-- ---------------------------------------------------------------------------
-- 5. The scholars and PhDs the website lists today (made by tools/make_research_scholars_sql.py, {{DATE}})
-- ---------------------------------------------------------------------------
insert into public.research_scholars (name, department, subject, topic, guide, centre, mode, status, year_registered, joined_on, year_completed, display_order)
select v.name, v.department, v.subject, v.topic, v.guide, v.centre, v.mode, v.status, v.year_registered, nullif(v.joined_on, '')::date, v.year_completed, v.display_order
  from (values
{{ROWS}}
  ) as v(name, department, subject, topic, guide, centre, mode, status, year_registered, joined_on, year_completed, display_order)
 where exists (select 1 from public.tag_options o where o.tag_type = 'department' and o.tag = v.department)
on conflict (department, (lower(btrim(name)))) do update
  set year_registered = excluded.year_registered         -- a year of registration added since: filled in where the
  where research_scholars.year_registered = ''          -- list has none yet (a year typed in the admin is kept)
    and excluded.year_registered <> '';

-- What is in the list now
select status as "where the PhD stands", count(*) as scholars from public.research_scholars group by status order by status;
"""


def main(out):
    rs = rows()
    body = ",\n".join("    (" + ", ".join(q(v) if i < 11 else str(v) for i, v in enumerate(r)) + ")" for r in rs)
    with open(out, "w", encoding="utf-8") as f:
        f.write(SQL.replace("{{ROWS}}", body).replace("{{DATE}}", "9 December 2026"))
    from collections import Counter
    print(out, len(rs), "rows", dict(Counter(r[7] for r in rs)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "newman-admin", "admin", "db", "017_research_scholars.sql"))
