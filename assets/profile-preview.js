// Copied from the admin panel (admin/app/preview.js) by tools/sync_profile_preview.py. Do not edit here.
// Live previews for the admin: how a page or an item will look on the website.
// Mirrors the website build's rules (src/db_content.py): empty blocks and empty rows are left out, links must be
// https://, mailto:, tel: or a path on the site. All text is placed with textContent.
import * as L from './profile-lib.js';

function h(tag, props = {}, ...children) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (v === null || v === undefined || v === false) continue;
    if (k === 'class') n.className = v;
    else n.setAttribute(k, String(v));
  }
  for (const c of children.flat()) {
    if (c === null || c === undefined || c === false || c === '') continue;
    n.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return n;
}

const s = (v) => String(v ?? '').trim();

function paragraphs(text) {
  return s(text).split(/\n\s*\n/).filter((p) => p.trim()).map((p) => {
    const para = h('p');
    p.trim().split('\n').forEach((line, i) => { if (i) para.append(h('br')); para.append(document.createTextNode(line)); });
    return para;
  });
}

function rows(b, keys) {
  return (b.rows ?? []).map((r) => keys.map((k) => s(r?.[k]))).filter((r) => r.some(Boolean));
}

function safeLink(url) {
  const u = s(url);
  if (!u) return '';
  return L.validatePageLink(u) === null ? u : '';
}

function empty(b, why) {
  const label = L.BLOCK_TYPES[b.type]?.label ?? b.type;
  return h('div', { class: 'pv-empty' }, h('b', {}, `${label}: `), why || 'empty, so it will not appear on the website.',
    b.hint ? h('span', { class: 'pv-hint' }, ` ${b.hint}`) : null);
}

function table(head, body) {
  return h('table', { class: 'pv-table' }, h('thead', {}, h('tr', {}, head.map((c) => h('th', {}, c)))),
    h('tbody', {}, body.map((r) => h('tr', {}, r.map((c) => h('td', {}, c))))));
}

// One block, as the website would show it.
export function renderBlock(b, { fileUrl, kindLabel = (k) => k } = {}) {
  const title = s(b.title);
  const head = title ? h('h2', {}, title) : null;
  const wrap = (body) => h('div', { class: 'pv-block' }, head, body);
  switch (b.type) {
    case 'heading':
      return s(b.text) ? h('h2', { class: 'pv-block' }, s(b.text)) : empty(b);
    case 'text': {
      const ps = paragraphs(b.text);
      return ps.length ? wrap(ps) : empty(b);
    }
    case 'callout':
      return s(b.text) ? wrap(h('div', { class: 'pv-card pv-callout' }, paragraphs(b.text))) : empty(b);
    case 'list': {
      const items = s(b.items).split('\n').map((x) => x.trim()).filter(Boolean);
      return items.length ? wrap(h('ul', { class: 'pv-ticks' }, items.map((x) => h('li', {}, x)))) : empty(b);
    }
    case 'facts': {
      const r = rows(b, ['label', 'value']).filter((x) => x[1]);
      return r.length ? wrap(h('div', { class: 'pv-card' }, h('ul', { class: 'pv-facts' }, r.map(([k, v]) => h('li', {}, h('span', {}, k), h('b', {}, v))))))
        : empty(b, 'no details filled in yet, so it will not appear on the website.');
    }
    case 'schedule': {
      const r = rows(b, ['when', 'what', 'detail']).filter((x) => x[1]);
      return r.length ? wrap(table(['When', 'Programme', 'Details'], r)) : empty(b);
    }
    case 'people': {
      const r = rows(b, ['name', 'role']).filter((x) => x[0]);
      return r.length ? wrap(h('ul', { class: 'pv-people' }, r.map(([n, role]) => h('li', {}, h('b', {}, n), role ? h('span', {}, role) : null)))) : empty(b);
    }
    case 'table': {
      const lines = s(b.text).split('\n').filter((l) => l.trim()).map((l) => l.split('|').map((c) => c.trim()));
      if (lines.length < 2) return empty(b, 'needs a header line and at least one row.');
      const n = lines[0].length;
      return wrap(table(lines[0], lines.slice(1).map((l) => [...l, ...Array(n).fill('')].slice(0, n))));
    }
    case 'links': {
      const r = rows(b, ['label', 'url']).map(([lab, u]) => [lab || u, safeLink(u)]);
      const ok = r.filter(([, u]) => u);
      const bad = r.length - ok.length;
      if (!ok.length) return empty(b, bad ? 'the address is not allowed (use https://, mailto:, tel: or /page/), so it will not appear on the website.' : undefined);
      return wrap([h('div', { class: 'pv-buttons' }, ok.map(([lab, u], i) => h('a', { class: i ? 'pv-btn ghost' : 'pv-btn', href: u, target: '_blank', rel: 'noopener' }, lab))),
        bad ? h('p', { class: 'pv-warn' }, `${bad} link${bad > 1 ? 's' : ''} will be left out: the address is not allowed.`) : null]);
    }
    case 'files': {
      const r = rows(b, ['label', 'path']).filter(([, p]) => p);
      return r.length ? wrap(h('ul', { class: 'pv-ticks' }, r.map(([lab, p]) => h('li', {}, h('a', { href: fileUrl(p), target: '_blank', rel: 'noopener' }, lab || 'Download'),
        p.toLowerCase().endsWith('.pdf') ? h('span', { class: 'pv-tag' }, 'PDF') : null)))) : empty(b, 'no files uploaded yet.');
    }
    case 'image': {
      if (!s(b.path)) return empty(b, 'no photograph uploaded yet.');
      return h('figure', { class: 'pv-block pv-figure' }, h('img', { src: fileUrl(b.path), alt: s(b.alt) || s(b.caption) }), s(b.caption) ? h('figcaption', {}, s(b.caption)) : null);
    }
    case 'gallery': {
      const r = rows(b, ['path', 'caption']).filter(([p]) => p);
      return r.length ? wrap(h('div', { class: 'pv-gallery' }, r.map(([p, c]) => h('img', { src: fileUrl(p), alt: c || 'Photograph' })))) : empty(b, 'no photographs uploaded yet.');
    }
    case 'items': {
      const what = b.tag_type === 'page' || !b.tag_type ? 'this page' : `${L.TAG_TYPE_LABELS[b.tag_type] ?? b.tag_type} "${b.tag || '…'}"`;
      const kind = b.kind ? ` (${kindLabel(b.kind)} only)` : '';
      return wrap(h('div', { class: 'pv-items' }, `The latest ${b.limit || 10} published items tagged with ${what}${kind} appear here, newest first, each linked to its notice page. If there are none, this block is not shown.`));
    }
    default:
      return empty(b, 'unknown block; it will be removed when saved.');
  }
}

// A whole page made from blocks.
export function renderPage(page, blocks, opts = {}) {
  const menuName = Object.fromEntries(L.MENU_OPTIONS.map(([v, l]) => [v, l.split(' (')[0]]))[page.menu] ?? '';
  const out = h('div', { class: 'site-preview' },
    h('div', { class: 'pv-hero' },
      h('div', { class: 'pv-crumbs' }, ['Home', page.menu && !['none', 'top'].includes(page.menu) ? menuName : null, s(page.menu_label) || s(page.title) || 'New page'].filter(Boolean).join(' / ')),
      h('h1', {}, s(page.title) || 'Page title'),
      s(page.summary) ? h('p', {}, s(page.summary)) : null),
    h('div', { class: 'pv-body' }, blocks.length ? blocks.map((b) => renderBlock(b, opts)) : h('p', { class: 'pv-hint' }, 'Add blocks to build the page.')));
  return out;
}

// An item as its notice page will show it, with the places it will appear.
export function renderItem(item, extra, picked, { kindLabel, labelOf, fileNames = [] }) {
  const k = item.kind;
  const cat = { news: 'News', notice: 'News', event: 'Events', achievement: 'Achievements', exam: 'Exam notifications', timetable: 'Time tables',
    result: 'Results', admission: 'Admissions', tender: 'Tenders', scholarship: 'Scholarships' }[k];
  const date = s(item.event_date) ? new Date(`${item.event_date}T00:00:00`) : new Date();
  const details = [];
  if (k === 'event') {
    if (s(extra.time)) details.push(`Time: ${s(extra.time)}.`);
    if (s(extra.venue)) details.push(`Venue: ${s(extra.venue)}.`);
    if (s(extra.end_date)) details.push(`Until ${s(extra.end_date)}.`);
  }
  if (k === 'tender' && s(extra.closing_date)) details.push(`Last date for tenders: ${s(extra.closing_date)}.`);
  if (k === 'scholarship' && s(extra.last_date)) details.push(`Last date to apply: ${s(extra.last_date)}.`);
  const where = [];
  if (cat) where.push(`Notices (${cat})`, 'the home page (if among the latest five)', 'its own page');
  if (k === 'achievement') where.push('the Achievements page');
  if (k === 'scholarship') where.push('the Scholarships page');
  if (k === 'publication') where.push('the Publications page');
  if (k === 'rank') where.push('the Rank holders page');
  if (k === 'placement') where.push('the Placement Cell table');
  if (k === 'newsletter') where.push('the News page');
  if (k === 'gallery') where.push(picked.some((t) => ['department', 'club'].includes(t.tag_type)) ? 'the Gallery, under the departments and clubs chosen' : 'the Gallery, under College and campus');
  for (const t of picked) {
    if (t.tag_type === 'department') where.push(`the ${labelOf(t)} page`);
    if (t.tag_type === 'club') where.push(`the ${labelOf(t)} page`);
    if (t.tag_type === 'person') where.push(`${labelOf(t)}'s profile`);
    if (t.tag_type === 'page') where.push(`the page "${labelOf(t)}"`);
  }
  let main;
  if (k === 'publication') {
    // The line the Publications page and the teachers' profiles show (profile_format.pub_html on the website)
    const line = L.formatPub({ authors: s(extra.authors) || 'Authors', title: s(item.title) || 'Title', venue: s(extra.venue) || 'Journal or conference',
      volume: s(extra.volume), year: s(extra.year) || 'Year' });
    main = h('div', { class: 'pv-card' }, h('p', {}, line.map((x) => (x.italic ? h('i', {}, x.text) : x.text))),
      s(extra.doi) ? h('p', { class: 'pv-hint' }, `The title links to https://doi.org/${s(extra.doi)}`) : null);
  } else if (k === 'rank') {
    main = h('div', { class: 'pv-card' }, h('p', {}, h('b', {}, s(extra.student) || 'Student'), ` — ${s(extra.programme) || 'Programme'}, rank ${s(extra.rank) || '…'} (${s(extra.year) || 'year'})${s(extra.score) ? `, ${s(extra.score)}` : ''}`));
  } else if (k === 'placement') {
    const ppl = s(extra.students).split('\n').filter((x) => x.trim());
    main = h('div', { class: 'pv-card' }, h('p', {}, h('b', {}, s(extra.company) || 'Company'), ` (${s(extra.year) || 'year'})`),
      h('ul', { class: 'pv-ticks' }, ppl.map((x) => h('li', {}, x.trim()))));
  } else {
    const text = [s(item.body), details.join(' ')].filter(Boolean).join('\n\n');
    main = h('div', {}, text ? paragraphs(text) : h('p', { class: 'pv-hint' }, 'The text appears here.'),
      fileNames.length || s(item.link_url) ? h('div', { class: 'pv-buttons' }, h('span', { class: 'pv-btn' }, fileNames.length ? 'Download the notice (PDF)' : 'Full details ↗')) : null);
  }
  return h('div', { class: 'site-preview' },
    h('div', { class: 'pv-hero' }, h('div', { class: 'pv-crumbs' }, cat ? `Home / Notices / ${cat}` : `Home / ${kindLabel(k) || 'Item'}`),
      h('div', { class: 'pv-date' }, h('b', {}, String(date.getDate()).padStart(2, '0')), h('span', {}, date.toLocaleString('en-IN', { month: 'short', year: 'numeric' }))),
      h('h1', {}, s(item.title) || 'Title')),
    h('div', { class: 'pv-body' }, main),
    h('div', { class: 'pv-where' }, h('b', {}, item.is_published ? 'Will appear on: ' : 'Not published yet. When published, it will appear on: '),
      where.length ? [...new Set(where)].join(', ') + '.' : 'choose a kind first.'));
}

// A page text as the website will show it: the words in the page's own layout. Milestones are grouped by year,
// in order, as on the road of milestones.
export function renderText(def, value, { deptName = '' } = {}) {
  const box = h('div', { class: 'site-preview' });
  const crumbs = def.dept ? `Departments › ${deptName || def.dept}` : 'About';
  box.append(h('div', { class: 'pv-hero' }, h('div', { class: 'pv-crumbs' }, crumbs), h('h1', {}, def.label)));
  const body = h('div', { class: 'pv-body' });
  const isEmpty = (def.shape === 'text' && !s(value)) || (Array.isArray(value) && !value.length);
  if (isEmpty) {
    body.append(h('p', { class: 'pv-empty' }, 'Empty: the website will show nothing here (or the text built in, if you press Restore the original).'));
  } else if (def.shape === 'text') {
    body.append(h('p', { class: def.field === 'hod_message' ? 'pv-card' : '' }, s(value)));
  } else if (def.shape === 'paragraphs') {
    for (const p of value) body.append(h('p', {}, p));
  } else if (def.shape === 'points') {
    body.append(h('ul', { class: 'pv-ticks' }, value.map((p) => h('li', {}, p))));
  } else if (def.shape === 'milestones') {
    const years = [];
    for (const m of value) {
      if (years.length && years[years.length - 1][0] === m.year) years[years.length - 1][1].push(m.text);
      else years.push([m.year, [m.text]]);
    }
    body.append(h('ol', { class: 'pv-road' }, years.map(([y, ts], i) => h('li', { class: `k${i % 5 + 1}` },
      h('span', { class: 'pv-year' }, y),
      h('div', { class: 'pv-stop' }, ts.length === 1 ? h('p', {}, ts[0]) : h('ul', {}, ts.map((t) => h('li', {}, t))))))));
  }
  body.append(h('p', { class: 'pv-items' }, `Appears on: ${def.where}.`));
  box.append(body);
  return box;
}

// A Board of Studies or a body as its page will show it: the members table (with the Head and teachers of the
// subject first, for a Board that lists them automatically), the term and the meetings.
export function renderBody(rec, { kindLabel = '', faculty = [], fileUrl = (p) => p } = {}) {
  const box = h('div', { class: 'site-preview' });
  box.append(h('div', { class: 'pv-hero' }, h('div', { class: 'pv-crumbs' }, kindLabel), h('h1', {}, s(rec.title) || 'Untitled')));
  const body = h('div', { class: 'pv-body' });
  if (s(rec.term)) body.append(h('p', { class: 'pv-items' }, `Term: ${s(rec.term)}`));
  for (const p of paragraphs(rec.about)) body.append(p);
  const rows = [];
  if (rec.include_faculty) {
    const head = faculty.find((f) => f.is_head);
    rows.push(['Chairperson (Head of the Department)', head ? head.name : 'To be added', head ? s(head.designation) : '']);
    for (const f of faculty) if (f !== head) rows.push(['Faculty member', f.name, s(f.designation)]);
  }
  for (const m of rec.members ?? []) rows.push([s(m.position), s(m.name) || 'To be nominated', s(m.designation) || (s(m.name) ? '' : 'Designation and institution')]);
  if (rows.length) {
    body.append(h('table', { class: 'pv-table' },
      h('thead', {}, h('tr', {}, h('th', {}, 'No.'), h('th', {}, rec.include_faculty !== undefined ? 'Category' : 'Position'), h('th', {}, 'Name'), h('th', {}, 'Designation and institution'))),
      h('tbody', {}, rows.map((r, i) => h('tr', { class: r[1] === 'To be nominated' ? 'pv-pending' : '' }, h('td', {}, String(i + 1)), ...r.map((c) => h('td', {}, c)))))));
  } else {
    body.append(h('p', { class: 'pv-empty' }, 'No members yet.'));
  }
  const mts = [...(rec.meetings ?? [])].sort((a, b) => s(b.date).localeCompare(s(a.date)));
  body.append(h('h3', {}, 'Meetings and minutes'));
  if (mts.length) {
    body.append(h('table', { class: 'pv-table' },
      h('thead', {}, h('tr', {}, h('th', {}, 'Date'), h('th', {}, 'Main decisions'), h('th', {}, 'Minutes'))),
      h('tbody', {}, mts.map((m) => h('tr', {}, h('td', {}, s(m.date)), h('td', {}, s(m.decisions)),
        h('td', {}, s(m.minutes) ? h('a', { href: fileUrl(s(m.minutes)), target: '_blank', rel: 'noopener' }, 'Minutes (PDF)') : ''))))));
  } else {
    body.append(h('p', { class: 'pv-empty' }, 'No meetings yet.'));
  }
  if (!rec.is_published) body.append(h('p', { class: 'pv-empty' }, 'Not published: the website keeps showing the current page until you tick Published and save.'));
  box.append(body);
  return box;
}

// A teacher or a member of staff, as the website will show them (src/build.py: the directory card and the profile page;
// src/pages_v4.py: the Administration page and the retired lists). `row` is the checked form (lib.personFromForm),
// `profile` the cleaned profile (lib.cleanProfile), `photo` the picture's address, if any.
function pvAvatar(name, photo) {
  const box = h('div', { class: 'pv-avatar' });
  const initials = () => h('span', {}, s(name).replace(/^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Rev|Sri|Smt|Lt|Maj|Capt)\.?\s+)+/i, '').split(/\s+/).filter(Boolean).slice(0, 2).map((w) => w[0]).join('').toUpperCase());
  if (photo) {
    const img = h('img', { src: photo, alt: '' });
    img.addEventListener('error', () => img.replaceWith(initials()));   // a photograph that cannot be loaded shows the initials, as on the website
    box.append(img);
  } else box.append(initials());
  return box;
}

function pvCard(row, { photo, deptName, line }) {
  return h('div', { class: 'pv-person' }, pvAvatar(row.name, photo), h('h3', {}, s(row.name) || 'Name'),
    s(row.designation) ? h('div', { class: 'pv-d' }, s(row.designation)) : null,
    s(row.qualification) ? h('div', { class: 'pv-q' }, s(row.qualification)) : null,
    line ? h('div', { class: 'pv-dep' }, line) : (deptName ? h('div', { class: 'pv-dep' }, deptName) : null));
}

export function renderPerson(row, profile = {}, { deptName = '', photo = '', staffGroup = '' } = {}) {
  const box = h('div', { class: 'site-preview' });
  const st = row.status ?? (row.is_active === false ? 'away' : 'current');
  const teacher = row.kind === 'faculty';
  if (st === 'away') {
    box.append(h('div', { class: 'pv-body' }, h('p', { class: 'pv-empty' },
      'On a break: not shown anywhere on the website. Everything here is kept; choose “Working here” when the person returns.')));
    return box;
  }
  if (st === 'retired') {
    const service = row.joined_year && row.retired_year ? `Service ${row.joined_year}–${row.retired_year}` : (row.retired_year ? `Retired ${row.retired_year}` : 'Year of retirement to be added');
    const body = h('div', { class: 'pv-body' });
    if (teacher) {
      body.append(h('p', { class: 'pv-items' }, `Retired teachers and staff → Department of ${deptName || '…'}`),
        pvCard(row, { photo, line: service }),
        h('p', { class: 'pv-empty' }, `Also added to the list of retired teachers on the ${deptName || 'department'} page. The profile page and the place in the faculty lists are removed; the official phone stays with the office.`));
    } else {
      body.append(h('p', { class: 'pv-items' }, 'Retired teachers and staff → Retired non-teaching staff (in order of retirement)'),
        h('ul', { class: 'pv-list' }, h('li', {}, s(row.name) || 'Name')),
        h('p', { class: 'pv-empty' }, 'Removed from the office staff on the Administration page.'));
    }
    box.append(h('div', { class: 'pv-hero' }, h('div', { class: 'pv-crumbs' }, 'Retired list'), h('h1', {}, s(row.name) || 'Name')), body);
    return box;
  }
  if (!teacher) {
    box.append(h('div', { class: 'pv-hero' }, h('div', { class: 'pv-crumbs' }, 'Administration → Office staff'), h('h1', {}, staffGroup || s(row.subgroup) || 'Office staff')),
      h('div', { class: 'pv-body' }, h('table', { class: 'pv-table' }, h('tbody', {}, h('tr', {}, h('td', {}, s(row.name) || 'Name'), h('td', {}, s(row.designation)))))));
    return box;
  }
  // A teacher: the card in the faculty lists, then the profile page
  const hero = h('div', { class: 'pv-hero pv-prof' }, pvAvatar(row.name, photo),
    h('div', {}, h('div', { class: 'pv-crumbs' }, `Faculty → ${deptName || 'Department'}`), h('h1', {}, s(row.name) || 'Name'),
      h('div', { class: 'pv-d' }, [s(row.designation), deptName ? `Department of ${deptName}` : ''].filter(Boolean).join(', ')),
      s(row.qualification) ? h('div', { class: 'pv-q' }, s(row.qualification)) : null,
      row.is_head ? h('span', { class: 'pv-pill' }, 'Head of the Department') : null));
  const body = h('div', { class: 'pv-body' });
  const contact = [s(row.official_email), s(row.official_phone) ? `Phone ${s(row.official_phone)}` : ''].filter(Boolean);
  if (contact.length) body.append(h('p', { class: 'pv-items' }, contact.join(' · ')));
  const sec = (title, ...nodes) => { if (nodes.some(Boolean)) body.append(h('h3', {}, title), ...nodes.filter(Boolean)); };
  // a range still running reads "2020–present", as on the website (profile_format.open_years)
  const lines = (v) => (Array.isArray(v) && v.length ? h('ul', { class: 'pv-list' }, v.map((x) => h('li', {}, L.openYears(s(x))))) : null);
  const tbl = (v, cols, labels) => (Array.isArray(v) && v.length ? table(labels, v.map((r) => cols.map((c) => L.openYears(c === 'years' ? L.tidyYears(r[c]) : s(r[c]))))) : null);
  const cite = (parts) => parts.map((x) => (x.italic ? h('i', {}, x.text) : x.text));   // a line in the website's format, the title in italics
  sec('About', ...(s(profile.about) ? paragraphs(profile.about) : [h('p', { class: 'pv-hint' }, 'The automatic sentence: name, department and research interests.')]));
  // every dated list latest first, as on the website
  const latest = (v, f) => (Array.isArray(v) ? L.latestFirst(v, f) : v);
  const edu = Array.isArray(profile.edu) ? profile.edu : [];
  // as on the website: a rank or medal written with a degree goes to Awards; then every degree in one shape,
  // "MA, English (First Class)", "PhD, Physics (ongoing)", with the college or centre and university, and the years
  const jrf = edu.some((r) => !L.isTestRow(r) && L.cleanDegree(r.degree, r.institution, r.years).jrf);
  const dist = L.eduDistinctions(edu.filter((r) => !L.isTestRow(r)), Array.isArray(profile.awards) ? profile.awards : []);
  const degrees = dist.rows.map((r) => ({ ...r, ...L.cleanDegree(r.degree, r.institution, r.years) }));
  sec('Education', tbl(latest(degrees, (r) => `${s(r.years)} ${s(r.degree)}`), ['degree', 'institution', 'years'], ['Degree', 'Institution', 'Year(s)']));
  // NET, SET and JRF on their own, by name only, as on the website (a JRF noted beside a degree too)
  sec('Qualifying examinations', lines(L.testNames([...edu.filter((r) => L.isTestRow(r)).map((r) => r.degree), ...(jrf ? ['JRF'] : [])])));
  sec('Institutional roles and responsibilities', lines(profile.college_roles));
  // Head of the Department is a post: from the Head tick when the Experience does not give it (as on the website)
  const exp = Array.isArray(profile.exp) ? [...profile.exp] : [];
  if (row.is_head && !exp.some((r) => /^head(\s+of\s+the\s+department)?(\s*,|$)/i.test(s(r.post))))
    exp.unshift({ post: `Head, Department of ${deptName || '…'}`, org: 'Newman College, Thodupuzha', years: 'Present' });
  sec('Experience', tbl(latest(exp, (r) => s(r.years)), ['post', 'org', 'years'], ['Post', 'Institution', 'Years']));
  if (Array.isArray(profile.pubs) && profile.pubs.length) {
    sec(`Publications${profile.pubs_total ? ` (${profile.pubs_total})` : ''}`, h('ol', { class: 'pv-list' }, latest(profile.pubs, (p) => s(p.year)).map((p) =>
      h('li', {}, cite(L.formatPub(p))))));
  }
  sec('Research interests', lines(profile.interests));
  sec('Projects and grants', tbl(latest(profile.projects, (r) => s(r.period)), ['title', 'agency', 'amount', 'period'], ['Project', 'Agency', 'Amount', 'Period']));
  sec('Research supervision', lines(L.guidanceItems(profile.guidance)));
  sec('Awards and recognition', lines(latest(dist.awards, s)));
  sec('Academic roles and memberships', lines(latest(profile.roles, s)));
  if (Array.isArray(profile.talks) && profile.talks.length) {
    sec('Talks, seminars and programmes', h('ul', { class: 'pv-list' }, latest(profile.talks, (r) => s(r.year || r.date)).map((t) => h('li', {}, cite(L.formatTalk(t))))));
  }
  sec('Other activities', lines(latest(profile.other, s)));
  const links = Object.entries(profile.links ?? {}).filter(([, v]) => s(v)).map(([k]) => ({ scholar: 'Google Scholar', orcid: 'ORCID', scopus: 'Scopus', vidwan: 'Vidwan', web: 'Website', cv: 'CV' }[k] ?? k));
  if (links.length) sec('Academic profiles', h('p', {}, links.join(' · ')));
  box.append(h('p', { class: 'pv-items' }, 'In the faculty directory and the department’s faculty list:'), pvCard(row, { photo, deptName }),
    h('p', { class: 'pv-items' }, 'The profile page:'), hero, body);
  return box;
}
