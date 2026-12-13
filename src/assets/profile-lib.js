// Copied from the admin panel (admin/app/lib.js) by tools/sync_profile_preview.py. Do not edit here.
// Pure helpers for the admin app: validation, form-to-record mapping, profiles, page blocks, file paths
// and friendly errors. No browser or network code here, so these can be tested with node --test.

// ------------------------------------------------------------------ kinds of items and modules
// Each kind has a place on the website (see KIND_HELP). 'pages' is the module for pages made from templates.
export const MODULES = ['news', 'notice', 'event', 'achievement', 'exam', 'timetable', 'result', 'admission', 'tender',
  'scholarship', 'publication', 'rank', 'placement', 'newsletter', 'gallery'];
export const PAGES_MODULE = 'pages';
export const TEXTS_MODULE = 'texts';
export const BODIES_MODULE = 'bodies';
export const RESEARCH_MODULE = 'research';
export const ENQUIRIES_MODULE = 'enquiries';
export const GRIEVANCES_MODULE = 'grievances';
export const GRANTABLE = [...MODULES, PAGES_MODULE, TEXTS_MODULE, BODIES_MODULE, RESEARCH_MODULE, ENQUIRIES_MODULE, GRIEVANCES_MODULE];
export const PEOPLE_MODULE = 'people';
export const PEOPLE_KINDS = ['faculty', 'office_staff', 'research_scholar', 'management', 'other'];
export const PEOPLE_KIND_LABELS = { faculty: 'Teacher', office_staff: 'Office staff', research_scholar: 'Research scholar', management: 'Management', other: 'Other' };
// Status of a person (013_people_status.sql): working here and shown; on a break, hidden with the record kept;
// or retired, listed with the retired teachers or the retired non-teaching staff.
export const PERSON_STATUS = ['current', 'away', 'retired'];
export const PERSON_STATUS_LABELS = {
  current: 'Working here: shown on the website',
  away: 'On a break: hidden for now, details kept',
  retired: 'Retired: moved to the retired list',
};
export function personStatusLabel(p) {
  const st = p?.status ?? (p?.is_active === false ? 'away' : 'current');
  if (st === 'retired') return p?.retired_year ? `Retired ${p.retired_year}` : 'Retired';
  return st === 'away' ? 'On a break' : 'Shown';
}

export const KIND_LABELS = {
  news: 'News', notice: 'Notice', event: 'Event', achievement: 'Achievement', exam: 'Exam notification',
  timetable: 'Time table', result: 'Result', admission: 'Admission notice', tender: 'Tender', scholarship: 'Scholarship notice',
  publication: 'Publication', rank: 'University rank holder', placement: 'Placement', newsletter: 'Newsletter issue',
  gallery: 'Gallery photographs', pages: 'Pages (made from templates)', programme: 'Programme',
  texts: 'Page texts (About, messages, history, milestones)',
  bodies: 'Boards of Studies and statutory bodies',
  research: 'Research scholars',
  enquiries: 'Enquiries from the website',
  grievances: 'Grievances from the website',
};

export const KIND_GROUPS = [
  ['Notices and news', ['notice', 'news', 'event', 'exam', 'timetable', 'result', 'admission', 'scholarship', 'tender']],
  ['Achievements and records', ['achievement', 'rank', 'placement']],
  ['Research', ['publication']],
  ['Newsletter and photographs', ['newsletter', 'gallery']],
];

// Shown while someone fills in a record of this kind: what to write and where it will appear.
export const KIND_HELP = {
  news: 'Appears under Notices (News), on the home page and as its own page. Give a clear headline and the full text.',
  notice: 'Appears under Notices, on the home page and as its own page. Say who it is for and any date to remember.',
  event: 'Appears under Notices (Events) and as its own page. Give the date, time and venue.',
  achievement: 'Appears on the Achievements page and as a notice. Choose who it is about, and the department, club and teachers it belongs to: it then also shows on their pages.',
  exam: 'Appears under Notices (Exam notifications) and on the home page. Attach the notification PDF.',
  timetable: 'Appears under Notices (Time tables) and on the home page. Attach the time table PDF.',
  result: 'Appears under Notices (Results) and on the home page. Attach the result PDF.',
  admission: 'Appears under Notices (Admissions) and on the home page. Attach the prospectus or form.',
  tender: 'Appears under Notices (Tenders). Give the closing date and attach the tender document.',
  scholarship: 'Appears under Notices (Scholarships), at the top of the Scholarships page and as its own page. Say who can apply, the last date and how to apply; attach the notification if there is one.',
  publication: 'Appears on the Publications page as Authors, Title, Journal or conference, Vol., Year, the same as on the teachers\' profiles. Choose the teachers who wrote it under Teachers: it then also shows on their profiles.',
  rank: 'Appears on the Rank holders page and the department page.',
  placement: 'Appears in the Placement Cell table on the Cells and committees page.',
  newsletter: 'Appears on the News page as the latest issue of Newman News. Put the flip-book or PDF address in Link.',
  gallery: 'Photographs appear on the Gallery page. Choose the departments, clubs or forums they belong to: they appear in those sections, linked to their pages. Photographs with none chosen appear under College and campus. Save first, then attach the photographs (JPEG, PNG or WebP).',
};

// Extra details some kinds need. Stored in items.extra.
export const KIND_FIELDS = {
  event: [
    { key: 'time', label: 'Time', help: 'For example 10 am to 1 pm.' },
    { key: 'venue', label: 'Venue' },
    { key: 'end_date', label: 'Last day (for events of more than one day)', help: 'For example 14 February 2027.' },
  ],
  tender: [{ key: 'closing_date', label: 'Last date for tenders', help: 'For example 15 January 2027.', required: true }],
  scholarship: [{ key: 'last_date', label: 'Last date to apply (optional)', help: 'For example 31 January 2027.' }],
  // The questions the teachers' profile form asks (profile-form-core.js), in its order; the Title goes after Authors.
  publication: [
    { key: 'authors', label: 'Authors', help: 'In the order of the paper, separated by commas, for example A. Joseph, B. Thomas.', required: true },
    { key: 'venue', label: 'Journal or conference', help: 'The full name, not a short form. For a book or a chapter: the book\'s title and the publisher.', required: true },
    { key: 'volume', label: 'Volume (optional)', help: 'For example 1250.', pattern: /^\S(.{0,18}\S)?$/ },
    { key: 'year', label: 'Year', help: 'Four digits, for example 2024.', pattern: /^(19|20)\d\d$/, required: true },
    { key: 'doi', label: 'DOI (optional)', help: 'For example 10.1016/j.matpr.2021.01.123: the title then links to the paper.', pattern: /^10\.\d{4,9}\/\S+$/ },
  ],
  rank: [
    { key: 'student', label: 'Student', required: true },
    { key: 'programme', label: 'Programme', help: 'For example MSc Mathematics.', required: true },
    { key: 'level', label: 'Level', type: 'select', options: [['UG', 'Undergraduate'], ['PG', 'Postgraduate']], required: true },
    { key: 'rank', label: 'Rank', help: 'A number, for example 1.', pattern: /^([1-9]|[1-4][0-9]|50)$/, required: true },
    { key: 'year', label: 'Year of the examination', pattern: /^(19|20)\d\d$/, required: true },
    { key: 'score', label: 'Score (optional)', help: 'For example CCPA 9.21.' },
  ],
  placement: [
    { key: 'company', label: 'Company', required: true },
    { key: 'year', label: 'Year', pattern: /^(19|20)\d\d(–\d\d)?$/, help: 'For example 2026.', required: true },
    { key: 'students', label: 'Students placed', type: 'textarea', help: 'One per line: name, programme. For example: Anu Thomas, MCom', required: true },
  ],
};

// Kinds that must have a department chosen, and kinds that need a link.
const NEEDS_DEPARTMENT = new Set(['rank']);
const NEEDS_LINK = new Set(['newsletter']);

// ------------------------------------------------------------------ pickers (what used to be typed tags)
export const TAG_TYPES = ['department', 'club', 'cell', 'audience', 'highlight', 'person', 'page', 'section', 'category'];
export const PICKERS = [
  { type: 'audience', label: 'Who it is about', help: 'For achievements this decides the group on the Achievements page.' },
  { type: 'department', label: 'Departments', help: 'Shows on each department page chosen.' },
  { type: 'club', label: 'Clubs and forums', help: 'Shows on each club or forum page chosen.' },
  { type: 'cell', label: 'Cells and committees' },
  { type: 'person', label: 'Teachers', help: 'Publications and achievements show on each teacher\'s profile.' },
  { type: 'page', label: 'Pages made in the admin', help: 'Shows in the updates list of each page chosen, for example a conference page.' },
];
export const TAG_TYPE_LABELS = { department: 'Department', club: 'Club or forum', cell: 'Cell or committee', audience: 'Who it is about',
  highlight: 'Highlight', person: 'Teacher', page: 'Page', section: 'Section', category: 'Category' };
// Lists the Super Admin manages on the Lists screen.
export const LIST_TYPES = [
  { type: 'department', label: 'Departments', help: 'A department page on the website must exist for items to appear there.' },
  { type: 'club', label: 'Clubs and forums', help: 'A new club also needs a page: make one from the "Club, forum or cell" template.' },
  { type: 'cell', label: 'Cells and committees' },
  { type: 'audience', label: 'Who an item is about', help: 'Students, Teachers, Sports, Alumni and The college as a whole decide the groups on the Achievements page.' },
];

export const TAG_HELP = 'Choose from each list, then press Add. Each choice puts the item on that page too.';

// ------------------------------------------------------------------ simple checks
export const USERNAME_RE = /^[a-z][a-z0-9_.]{2,29}$/;
export const TAG_RE = /^[a-z0-9][a-z0-9-]{0,60}$/;
export const PAGE_SLUG_RE = /^[a-z0-9][a-z0-9-]{1,60}$/;
export const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
export const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
export const MAX_FILE_BYTES = 25 * 1024 * 1024;
export const FILE_TYPES = {
  'application/pdf': 'pdf',
  'image/jpeg': 'jpg',
  'image/png': 'png',
  'image/webp': 'webp',
};
export const MIN_PASSWORD = 12;

export function isKnownKind(kind) {
  return MODULES.includes(kind);
}

// Lower-case ASCII slug: "Dr. Anu Mary Joseph!" -> "dr-anu-mary-joseph"
export function slugify(text, max = 60) {
  return String(text ?? '')
    .normalize('NFKD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, max)
    .replace(/-+$/g, '');
}

export function validateUsername(name) {
  const u = String(name ?? '').trim().toLowerCase();
  if (!u) return 'Enter a username.';
  if (!USERNAME_RE.test(u)) {
    return 'Usernames are 3 to 30 characters: lower-case letters, digits, dots or underscores, starting with a letter.';
  }
  return null;
}

export function validatePassword(pw) {
  if (typeof pw !== 'string' || pw.length < MIN_PASSWORD) {
    return `The password must be at least ${MIN_PASSWORD} characters.`;
  }
  if (pw.length > 200) return 'The password is too long.';
  return null;
}

export function validateEmail(email, { required = false } = {}) {
  const e = String(email ?? '').trim();
  if (!e) return required ? 'Enter an email address.' : null;
  if (!EMAIL_RE.test(e) || e.length > 254) return 'That email address does not look right.';
  return null;
}

// Links in items: https:// addresses, or a path on this site that starts with a single slash.
export function validateLink(url) {
  const u = String(url ?? '').trim();
  if (!u) return null;
  if (u.length > 2000) return 'The link is too long.';
  if (/\s/.test(u)) return 'The link cannot contain spaces. Use %20 for spaces in file names.';
  if (/^https:\/\/[^/]/i.test(u)) return null;
  if (/^\/[^/]/.test(u)) return null;
  return 'Links must start with https:// or with / for a page on this site.';
}

// Links in pages may also be e-mail addresses and phone numbers. The website drops anything else.
export function validatePageLink(url) {
  const u = String(url ?? '').trim();
  if (!u) return null;
  if (/^mailto:[^\s@]+@[^\s@]+$/i.test(u) || /^tel:\+?[0-9 -]{6,20}$/i.test(u)) return null;
  return validateLink(u);
}

// "section:sports, Department: Commerce" -> { tags: [{tag_type, tag}], errors: [] }  (kept for older notes and imports)
export function parseTags(text) {
  const tags = [];
  const errors = [];
  const seen = new Set();
  const parts = String(text ?? '').split(/[,;\n]+/).map((s) => s.trim()).filter(Boolean);
  for (const part of parts) {
    const m = part.match(/^([a-zA-Z]+)\s*:\s*(.+)$/);
    if (!m) {
      errors.push(`"${part}" should be written as type:name, for example section:sports.`);
      continue;
    }
    const type = m[1].toLowerCase();
    const tag = slugify(m[2]);
    if (!TAG_TYPES.includes(type)) {
      errors.push(`"${type}" is not a tag type. Use one of: ${TAG_TYPES.join(', ')}.`);
      continue;
    }
    if (!TAG_RE.test(tag)) {
      errors.push(`"${m[2].trim()}" does not make a usable tag name.`);
      continue;
    }
    const key = `${type}:${tag}`;
    if (seen.has(key)) continue;
    seen.add(key);
    tags.push({ tag_type: type, tag });
  }
  return { tags, errors };
}

export function formatTags(rows) {
  return (rows ?? []).map((r) => `${r.tag_type}:${r.tag}`).join(', ');
}

// A set of picked tags, without repeats, in a stable order: [{tag_type, tag}]
export function tagSet(rows) {
  const seen = new Set();
  const out = [];
  for (const r of rows ?? []) {
    if (!r || !TAG_TYPES.includes(r.tag_type) || !TAG_RE.test(String(r.tag ?? ''))) continue;
    const key = `${r.tag_type}:${r.tag}`;
    if (seen.has(key)) continue;
    seen.add(key);
    out.push({ tag_type: r.tag_type, tag: r.tag });
  }
  return out;
}

// Storage path: <module>/<year>/<uuid>-<slug of the file name>.<ext>
export function storagePath({ module, year, uuid, fileName }) {
  if (module !== PEOPLE_MODULE && module !== PAGES_MODULE && module !== BODIES_MODULE && !isKnownKind(module)) throw new Error('Unknown module for upload.');
  if (!/^\d{4}$/.test(String(year))) throw new Error('Year must be four digits.');
  if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(String(uuid))) {
    throw new Error('Invalid file identifier.');
  }
  const name = String(fileName ?? '');
  const dot = name.lastIndexOf('.');
  const ext = dot >= 0 ? name.slice(dot + 1).toLowerCase() : '';
  const base = dot >= 0 ? name.slice(0, dot) : name;
  const allowed = Object.values(FILE_TYPES);
  if (!allowed.includes(ext === 'jpeg' ? 'jpg' : ext)) throw new Error('File type not allowed.');
  const slug = slugify(base, 80) || 'file';
  return `${module}/${year}/${uuid}-${slug}.${ext}`;
}

// Checks a chosen file before upload: type and size.
export function checkFile(file, { imagesOnly = false } = {}) {
  if (!file) return { ok: false, message: 'Choose a file.' };
  if (!FILE_TYPES[file.type]) return { ok: false, message: 'Only PDF, JPEG, PNG and WebP files can be uploaded.' };
  if (imagesOnly && !file.type.startsWith('image/')) return { ok: false, message: 'Choose a photograph (JPEG, PNG or WebP).' };
  if (file.size <= 0) return { ok: false, message: 'That file is empty.' };
  if (file.size > MAX_FILE_BYTES) return { ok: false, message: 'Files must be 25 MB or smaller.' };
  return { ok: true, message: null };
}

// ------------------------------------------------------------------ items
// Form values -> one row for the items table, with every problem found.
export function itemFromForm(f, extraValues = {}) {
  const errors = [];
  const kind = String(f.kind ?? '');
  if (!isKnownKind(kind)) errors.push('Choose what kind of item this is.');
  const title = String(f.title ?? '').trim();
  if (title.length < 3) errors.push('The title needs at least 3 characters.');
  if (title.length > 300) errors.push('The title is longer than 300 characters.');
  const body = String(f.body ?? '').trim();
  if (body.length > 20000) errors.push('The text is longer than 20,000 characters.');
  const link = String(f.link_url ?? '').trim();
  const linkError = validateLink(link);
  if (linkError) errors.push(linkError);
  if (NEEDS_LINK.has(kind) && !link) errors.push('Give the address of the issue in Link.');
  const date = String(f.event_date ?? '').trim();
  if (date && !DATE_RE.test(date)) errors.push('Use the date format YYYY-MM-DD.');
  const extra = {};
  for (const fd of KIND_FIELDS[kind] ?? []) {
    const v = String(extraValues[fd.key] ?? '').trim();
    if (!v) {
      if (fd.required) errors.push(`Fill in ${fd.label.replace(/ \(optional\)$/, '').toLowerCase()}.`);
      continue;
    }
    if (v.length > 4000) { errors.push(`${fd.label} is too long.`); continue; }
    if (fd.pattern && !fd.pattern.test(v)) { errors.push(`${fd.label}: ${fd.help ?? 'check the format.'}`); continue; }
    if (fd.type === 'select' && !fd.options.some(([val]) => val === v)) { errors.push(`Choose the ${fd.label.toLowerCase()}.`); continue; }
    extra[fd.key] = v;
  }
  const row = {
    kind,
    title,
    body: body || null,
    link_url: link || null,
    event_date: date || null,
    is_published: !!f.is_published,
    extra,
  };
  return { row, errors };
}

// Problems with the chosen tags for this kind of item.
export function checkItemTags(kind, tags) {
  const errors = [];
  if (NEEDS_DEPARTMENT.has(kind) && !tags.some((t) => t.tag_type === 'department')) {
    errors.push('Choose the department of the rank holder.');
  }
  if (kind === 'publication' && !tags.some((t) => t.tag_type === 'person' || t.tag_type === 'department')) {
    errors.push('Choose the teachers who wrote it under Teachers (or, if none of them teaches here now, the department).');
  }
  return errors;
}

// ------------------------------------------------------------------ people
export function personFromForm(f) {
  const errors = [];
  const kind = String(f.kind ?? '');
  if (!PEOPLE_KINDS.includes(kind)) errors.push('Choose the group this person belongs to.');
  const name = String(f.name ?? '').trim();
  if (name.length < 2) errors.push('Enter the name.');
  if (name.length > 150) errors.push('The name is longer than 150 characters.');
  // A new teacher needs only the name, the designation and the department: the teacher fills in the rest through the link.
  if (kind === 'faculty' && !String(f.designation ?? '').trim()) errors.push('Enter the designation, for example Assistant Professor.');
  const email = String(f.official_email ?? '').trim();
  const emailError = validateEmail(email);
  if (emailError) errors.push(emailError);
  const order = f.display_order === '' || f.display_order == null ? 0 : Number(f.display_order);
  if (!Number.isInteger(order) || order < 0 || order > 9999) errors.push('Display order must be a whole number from 0 to 9999.');
  const row = {
    kind,
    name,
    designation: String(f.designation ?? '').trim() || null,
    qualification: String(f.qualification ?? '').trim() || null,
    official_email: email || null,
    display_order: Number.isInteger(order) ? order : 0,
    is_active: !!f.is_active,
  };
  if ('department' in f) {
    const d = String(f.department ?? '').trim();
    if (kind === 'faculty' && !d) errors.push('Choose the department.');
    if (d && !TAG_RE.test(d)) errors.push('Choose the department from the list.');
    row.department = d || null;
  }
  if ('subgroup' in f) {
    const g = String(f.subgroup ?? '').trim();
    if (g.length > 80) errors.push('The group name is longer than 80 characters.');
    row.subgroup = g || null;
  }
  if ('is_head' in f) row.is_head = !!f.is_head;
  if ('status' in f) {
    const st = String(f.status ?? '');
    if (!PERSON_STATUS.includes(st)) errors.push('Choose whether the person is working here, on a break or retired.');
    const year = (v, label, lo) => {
      const t = String(v ?? '').trim();
      if (!t) return null;
      const n = Number(t);
      if (!Number.isInteger(n) || n < lo || n > 2100) { errors.push(`${label} should be a year, for example 2026.`); return null; }
      return n;
    };
    const joined = year(f.joined_year, 'The year of joining', 1940);
    const retired = year(f.retired_year, 'The year of retirement', 1964);
    if (st === 'retired') {
      if (!['faculty', 'office_staff'].includes(kind)) errors.push('Only teachers and office staff go to the retired lists.');
      if (retired == null && !String(f.retired_year ?? '').trim()) errors.push('Enter the year of retirement.');
    }
    if (joined != null && retired != null && joined > retired) errors.push('The year of joining comes after the year of retirement.');
    row.status = PERSON_STATUS.includes(st) ? st : 'current';
    row.is_active = row.status === 'current';
    row.joined_year = joined;
    row.retired_year = st === 'retired' ? retired : null;
  }
  if ('official_phone' in f) {
    const ph = String(f.official_phone ?? '').replace(/[\s-]/g, '').replace(/^\+91/, '');
    if (ph && !/^([6-9][0-9]{9}|0[0-9]{9,10})$/.test(ph)) errors.push('The phone number should be a ten-digit mobile number, or a landline with its code (for example 04862222686).');
    row.official_phone = ph || null;
  }
  return { row, errors };
}

// A new person's web address: their name, made safe and unique against the addresses already used.
export function personSlug(name, taken = new Set(), prefix = '') {
  const base = (prefix + slugify(name, 70)).replace(/^-+/, '') || 'person';
  let s = base;
  for (let n = 2; taken.has(s); n += 1) s = `${base}-${n}`;
  return s;
}

export const EDU_LEVELS = [['ug', 'Undergraduate (UG)'], ['pg', 'Postgraduate (PG)'], ['mphil', 'MPhil'], ['phd', 'PhD'],
  ['postdoc', 'Postdoctoral'], ['net', 'NET / SET / JRF'], ['bed', 'BEd / MEd / BPEd / MPEd'], ['diploma', 'Diploma or certificate'], ['other', 'Other']];
// A degree in one shape, as on the website (profile_format.degree_row): "Degree, Subject", then for a PhD not yet awarded
// "(ongoing)" or "(thesis submitted)", and for another degree its class or grade if given ("(First Class)"); the college
// or research centre and the university; the years ("2019–" while it runs). Other notes in brackets (a fellowship, the
// thesis, the guide, a specialisation) are left out; a JRF among them is reported (jrf), for Qualifying examinations.
const PHD_START = /^ph\.?\s?d\.?(?=\W|$)/i;
const CENTRE_RE = /^(?:centre|center|department|school|institute|research centre)\b/i;
const PLACE_NOTE = /\s+—\s+.*$|\s*[—–-]\s*thesis\b.*$|\s*\((?:advis[eo]r|guide|supervisor|thesis)\b[^()]*\)/gi;
const GRADES = ['First Class with Distinction', 'Distinction', 'First Class', 'Second Class', 'Third Class', 'Pass'];
const GRADE_NOTE = /^((first|second|third)\s+class(\s+with\s+distinction)?|distinction|pass|O|A\+|A|B\+|B|C\+?)(\s+grade)?$/i;
const DEGREE_ABBR = { ba: 'BA', bsc: 'BSc', bcom: 'BCom', bba: 'BBA', bca: 'BCA', bed: 'BEd', bped: 'BPEd', btech: 'BTech', blisc: 'BLISc',
  ma: 'MA', msc: 'MSc', mcom: 'MCom', mba: 'MBA', mca: 'MCA', med: 'MEd', mped: 'MPEd', mtech: 'MTech', mlisc: 'MLISc', msw: 'MSW',
  mphil: 'MPhil', llb: 'LLB', llm: 'LLM', pgdca: 'PGDCA' };
const trimComma = (t) => String(t ?? '').replace(/^[\s,]+|[\s,]+$/g, '');
const degreeAbbr = (t) => DEGREE_ABBR[String(t ?? '').trim().replace(/[.\s]/g, '').toLowerCase()];
const canonGrade = (t) => { const v = String(t ?? '').trim().replace(/\s+/g, ' '); return GRADES.find((g) => g.toLowerCase() === v.toLowerCase()) ?? v; };
export const isPhd = (degree) => PHD_START.test(String(degree ?? '').trim());
export function cleanPlace(institution) {
  const inst = trimComma(String(institution ?? '').trim().replace(PLACE_NOTE, ''));
  const m = inst.match(/^(.*?)\s*\(([^()]*\bUniversity\b[^()]*)\)$/);
  return m ? `${trimComma(m[1])}, ${m[2].trim()}` : inst;
}
export function cleanDegree(degree, institution, years) {
  let inst = String(institution ?? '').trim();
  const y = String(years ?? '').trim();
  const phd = isPhd(degree);
  let status = '';
  let grade = '';
  let jrf = false;
  const text = String(degree ?? '').trim().replace(/\s*\(([^()]*)\)/g, (m, inner) => {
    const v = inner.trim();
    if (phd && /^(?:ongoing|pursuing|in progress)$/i.test(v)) status = status || 'ongoing';
    else if (phd && /^thesis submitted$/i.test(v)) status = 'submitted';
    else if (!phd && !grade && GRADE_NOTE.test(v)) grade = canonGrade(v);
    if (/\bJRF\b/.test(v)) jrf = true;
    return '';
  }).trim();
  const mIn = text.match(/^(.+?)\s+in\s+(.+)$/);
  const mSp = text.match(/^(\S+)\s+(.+)$/);
  let deg;
  let subject;
  if (phd) [deg, subject] = ['PhD', text.replace(PHD_START, '').trim().replace(/^(?:[,.:;–-]\s*|in\s+)/i, '')];
  else if (text.includes(',')) [deg, subject] = [text.slice(0, text.indexOf(',')), text.slice(text.indexOf(',') + 1)];
  else if (mIn) [deg, subject] = [mIn[1], mIn[2]];                       // "PG Diploma in Journalism"
  else if (mSp && degreeAbbr(mSp[1])) [deg, subject] = [mSp[1], mSp[2]];  // "MA Economics"
  else [deg, subject] = [text, ''];
  deg = trimComma(deg);
  subject = trimComma(subject);
  deg = degreeAbbr(deg) ?? deg;
  if (CENTRE_RE.test(subject)) { inst = inst ? `${subject}, ${inst}` : subject; subject = ''; }   // where, not the subject
  if (phd && !status && /^(?:19|20)\d\d\s*–$/.test(y)) status = 'ongoing';
  const tail = phd ? (status === 'ongoing' ? ' (ongoing)' : status === 'submitted' ? ' (thesis submitted)' : '') : grade ? ` (${grade})` : '';
  return { degree: `${deg}${subject ? `, ${subject}` : ''}${tail}`, institution: cleanPlace(inst), years: y, jrf };
}
// A rank, a medal or a fellowship written with a degree ("MSc, Chemistry (fourth rank)") is shown under Awards and
// recognition, once, as on the website (build.py edu_distinctions): returns the rows without them and the awards with them.
const DISTINCTION = /\b(rank|ranks|rank holder|medal|medallist|topper|top scorer|gold|silver|prize|award|scholarship|fellowship|JRF|SRF)\b/i;
const TESTLINE = /\bNET\b|\b(K-?)?SET\b|\bSLET\b|\bJRF\b/;
const KEYSTOP = new Set(['and', 'the', 'with', 'university', 'from', 'for']);
function says(award, dist, degree) {
  const a = award.toLowerCase();
  const words = dist.toLowerCase().split(/[^\w]+/).filter((w) => w.length > 2 && !KEYSTOP.has(w));
  const alt = { jrf: ['jrf', 'junior'], srf: ['srf', 'senior'] };          // a fellowship is not tied to one degree
  const sq = (t) => t.replace(/[.\s]/g, '').toUpperCase();
  return words.length > 0 && words.every((w) => (alt[w] ?? [w]).some((x) => a.includes(x)))
    && (words.some((w) => w in alt) || sq(award).includes(sq(degree)));
}
export function eduDistinctions(rows, awards) {
  const out = [];
  const extra = [];
  const have = [...(awards ?? [])];
  for (const r of rows ?? []) {
    let dg = String(r.degree ?? '').trim();
    const inst = String(r.institution ?? '').trim();
    const marks = [];
    if (!(TESTLINE.test(dg) && !/^(ph\.?\s?d|m\.?\s?phil|[bm]\.?\s?[a-z])/i.test(dg))) {
      dg = dg.replace(/\s*\(([^()]*)\)/g, (m, inner) => (DISTINCTION.test(inner) ? (marks.push(inner.trim()), '') : m)).trim();
    }
    out.push({ ...r, degree: dg });
    if (!marks.length) continue;
    const deg = dg.replace(' (ongoing)', '');
    const name = deg.replace(', ', ' ');
    const first = deg.split(',')[0].trim();
    const parts = inst.split(', ');
    const k = parts.findIndex((x) => /\bUniversity\b|\bBoard\b/.test(x) && !x.startsWith('University College'));
    const pm = inst.match(/\(([^()]*\bUniversity\b[^()]*)\)\s*$/);
    const place = pm ? pm[1] : k >= 0 ? parts.slice(k).join(', ') : inst;
    const yrs = String(r.years ?? '').match(/(?:19|20)\d\d/g) ?? [];
    const dist = marks.join('; ');
    if (have.some((a) => says(a, dist, first))) continue;
    const line = `${dist[0].toUpperCase()}${dist.slice(1)}, ${name}${place ? `, ${place}` : ''}${yrs.length ? ` (${yrs.at(-1)})` : ''}`;
    extra.push(line);
    have.push(line);
  }
  return { rows: out, awards: [...(awards ?? []), ...extra] };
}
// Where a PhD stands, as the teachers' form asks it (profile-form-core.js PHD_STATUS). It is stored as the form stores it,
// in the degree's words: "PhD, Mathematics (ongoing)", "PhD, Mathematics (thesis submitted)"; an ongoing PhD's years are
// the year it started, "2023–", which the website shows as "2023–present".
export const PHD_STATUS = [['awarded', 'Awarded'], ['ongoing', 'Ongoing'], ['submitted', 'Thesis submitted']];
const PHD_NOTE = /\s*\((ongoing|in progress|pursuing|thesis submitted)\)\s*$/i;
// Stored rows -> the editor's rows: a PhD's note comes off the degree and becomes its status.
export function eduForEditor(rows) {
  return (Array.isArray(rows) ? rows : []).map((r) => {
    const row = { ...r };
    if (String(row.level ?? '') !== 'phd') return row;
    const m = String(row.degree ?? '').match(PHD_NOTE);
    row.phd_status = !m ? 'awarded' : /thesis/i.test(m[1]) ? 'submitted' : 'ongoing';
    if (m) row.degree = String(row.degree).replace(PHD_NOTE, '');
    return row;
  });
}
// The editor's rows -> stored rows: the status goes back into the degree's words, as the teachers' form writes it.
export function eduFromEditor(rows) {
  return (rows ?? []).map((r) => {
    const { phd_status: chosen, ...row } = r;
    if (row.level !== 'phd') return row;
    const typed = String(row.degree ?? '').match(PHD_NOTE);
    const status = chosen === 'ongoing' || chosen === 'submitted' ? chosen : typed ? (/thesis/i.test(typed[1]) ? 'submitted' : 'ongoing') : 'awarded';
    const degree = String(row.degree ?? '').replace(PHD_NOTE, '').trim();
    row.degree = degree && status !== 'awarded' ? `${degree} (${status === 'ongoing' ? 'ongoing' : 'thesis submitted'})` : degree;
    if (status === 'ongoing' && /^\d{4}$/.test(String(row.years ?? '').trim())) row.years = `${String(row.years).trim()}–`;
    return row;
  });
}
// Years written one way, as the website writes them (profile_format.tidy_years): "2026 Onwards" or "2026-" -> "2026–".
export function tidyYears(y) {
  const t = String(y ?? '').trim();
  let m = t.match(/^(\d{4})\s*(?:[-–]\s*)?(?:onwards|till date|to date|-|–)$/i);
  if (m) return `${m[1]}–`;
  m = t.match(/^(\d{4})\s*[-–]\s*(\d{4})$/);
  return m ? `${m[1]}–${m[2]}` : t;
}
// A range still running is shown ending in "present" (profile_format.open_years): "2020–" -> "2020–present".
export const openYears = (t) => String(t ?? '').replace(/\b((?:19|20)\d\d)\s?–(?=\)|$)/g, '$1–present');
// What the teacher did at a talk, seminar or programme (the same keys and labels as the website: src/profile_format.py)
export const TALK_TYPES = [['invited', 'Invited talk'], ['paper', 'Paper presented'], ['poster', 'Poster presented'], ['resource', 'Resource person'],
  ['chair', 'Session chair'], ['panel', 'Panellist'], ['organised', 'Organiser'], ['attended', 'Participation']];

// The kind of programme (the website's profile_format.TALK_KINDS and the teachers' form list the same): stored as the key.
export const TALK_KINDS = [['conference', 'Conference'], ['seminar', 'Seminar'], ['webinar', 'Webinar'], ['symposium', 'Symposium'],
  ['workshop', 'Workshop'], ['fdp', 'Faculty Development Programme (FDP)'], ['fip', 'Faculty Induction Programme (FIP)'],
  ['refresher', 'Refresher Course'], ['orientation', 'Orientation Programme'], ['stc', 'Short-Term Course'], ['training', 'Training programme'],
  ['summer', 'Summer school'], ['winter', 'Winter school'], ['certificate', 'Certificate course'], ['online', 'Online course (SWAYAM, NPTEL, MOOC)'],
  ['panel', 'Panel discussion'], ['talk', 'Invited lecture or talk']];
const KIND_WORDS = { conference: /conference|congress|summit/i, seminar: /seminar/i, webinar: /webinar|web seminar/i, symposium: /symposium/i,
  workshop: /workshop/i, fdp: /faculty development|\bFDP\b/i, fip: /induction|\bFIP\b/i, refresher: /refresher/i, orientation: /orientation/i,
  stc: /short[- ]term|\bSTC\b/i, training: /training/i, summer: /summer school/i, winter: /winter school/i, certificate: /certificate course/i,
  online: /\bMOOC\b|SWAYAM|NPTEL|online course|coursera/i, panel: /panel/i, talk: null };
const KIND_WORD = { conference: 'conference', seminar: 'seminar', webinar: 'webinar', symposium: 'symposium', workshop: 'workshop',
  fdp: 'faculty development programme', fip: 'faculty induction programme', refresher: 'refresher course', orientation: 'orientation programme',
  stc: 'short-term course', training: 'training programme', summer: 'summer school', winter: 'winter school', certificate: 'certificate course',
  online: 'online course', panel: 'panel discussion', talk: '' };
// What the website adds in brackets after the event: nothing when the event's name already says the kind.
export function kindNote(event, kind) {
  const k = String(kind ?? '').trim();
  const ev = String(event ?? '').trim();
  if (!k) return '';
  if (k in KIND_WORDS) return !KIND_WORDS[k] || KIND_WORDS[k].test(ev) ? '' : KIND_WORD[k];
  if (ev.toLowerCase().includes(k.toLowerCase())) return '';
  return /^[A-Z]{2,}\b/.test(k) ? k : k[0].toLowerCase() + k.slice(1);
}
// NET, SET, SLET, GATE and JRF: listed under Qualifying examinations, not Education (profile_format.is_test_row)
export const isTestRow = (r) => String(r?.level ?? '') === 'net' || /^(?:(?:UGC|CSIR|ICAR|ICMR|DBT|Kerala|K)[-/ ]*)*(?:NET|SET|SLET|GATE|JEST|JRF)\b/.test(String(r?.degree ?? '').trim());
// Only the names are shown, no subject, year or body: NET, SET, JRF (then GATE, if any), each once (profile_format.test_names)
export function testNames(degrees) {
  const text = (degrees ?? []).map((d) => String(d ?? '').trim()).join(' | ');
  return [['NET', /\bNET\b/], ['SET', /\b(?:K-?)?SET\b|\bSLET\b/], ['JRF', /\bJRF\b/], ['GATE', /\bGATE\b/]].filter(([, re]) => re.test(text)).map(([n]) => n);
}
// Research supervision as bullet points (profile_format.guidance_items): {guide, subject, university, centre, since,
// scholars: [{name, mode, status, year}], other: [lines]}, or an older paragraph.
export const SCHOLAR_STATUS = [['ongoing', 'Working on the thesis'], ['submitted', 'Thesis submitted'], ['awarded', 'PhD awarded']];
export const SCHOLAR_MODE = [['', 'Not given'], ['full-time', 'Full-time'], ['part-time', 'Part-time']];
export function sentences(text) {
  const out = [];
  for (const part of String(text ?? '').trim().replace(/\s+/g, ' ').split(/(?<=[.!?])\s+(?=[A-Z0-9(])/)) {
    if (out.length && /(?:^|[\s(])(?:[A-Z]|Sr|Dr|Fr|Mr|Mrs|Ms|Prof|Rev|St|No|Vol|Smt|Sri|Shri|Mt)\.$/.test(out[out.length - 1])) out[out.length - 1] += ` ${part}`;
    else if (part) out.push(part);
  }
  return out.map(tidyLine);
}
function tidyLine(t) {
  const x = String(t ?? '').trim().replace(/\s{2,}/g, ' ');
  if (!x) return x;
  const y = x[0].toUpperCase() + x.slice(1);
  return /[.?!]$/.test(y) ? y : `${y}.`;
}
const endDot = (t) => (/[.?!]$/.test(t) ? t : `${t}.`);
const andNames = (xs) => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} and ${xs[xs.length - 1]}`);
export function guidanceItems(g) {
  if (!g) return [];
  if (typeof g === 'string') return sentences(g);
  const v = (o, k) => String(o?.[k] ?? '').trim();
  const items = [];
  if (g.guide) items.push(endDot(`Research guide${v(g, 'subject') ? ` in ${v(g, 'subject')}` : ''}${v(g, 'university') ? `, ${v(g, 'university')}` : ''}${v(g, 'since') ? `, since ${v(g, 'since')}` : ''}`));
  const centre = v(g, 'centre');
  if (centre) items.push(endDot(/^research cent(re|er)\b/i.test(centre) ? centre : `Research centre: ${centre}`));
  const scholars = (Array.isArray(g.scholars) ? g.scholars : []).filter((r) => v(r, 'name'));
  const note = (r, status) => {
    const notes = [v(r, 'mode')].filter(Boolean);
    if (v(r, 'year')) notes.push(`${status === 'ongoing' ? 'since ' : ''}${v(r, 'year')}`);
    return notes.length ? ` (${notes.join(', ')})` : '';
  };
  for (const [status, label] of [['ongoing', 'Current research scholars'], ['submitted', 'Theses submitted'], ['awarded', 'PhDs awarded']]) {
    const rows = scholars.filter((r) => (v(r, 'status') || 'ongoing') === status);
    if (!rows.length) continue;
    const notes = new Set(rows.map((r) => note(r, status)));
    const one = [...notes][0];
    items.push(endDot(rows.length > 1 && notes.size === 1 && one
      ? `${label} (${rows.length}, ${one.trim().slice(1, -1)}): ${andNames(rows.map((r) => v(r, 'name')))}`
      : `${label} (${rows.length}): ${andNames(rows.map((r) => v(r, 'name') + note(r, status)))}`));
  }
  for (const x of Array.isArray(g.other) ? g.other : []) if (String(x ?? '').trim()) items.push(tidyLine(x));
  return items;
}
// The sections of a teacher's profile, in the order they appear on the website (and in the teachers' profile form).
// rows: repeatable rows with these columns; lines: one entry per line; text: a paragraph; links: named addresses.
export const PROFILE_SECTIONS = [
  { key: 'about', label: 'About', kind: 'text', help: 'Optional. Leave empty to use the automatic sentence (name, department and research interests).' },
  { key: 'edu', label: 'Education and qualifying examinations', kind: 'rows', help: 'UG, PG, PhD and other degrees, latest first. For a PhD, write the degree and subject (PhD, Mathematics) and choose its status: Awarded, Ongoing or Thesis submitted. For an ongoing PhD, give the year it started; the website shows it as 2023–present. NET, SET and JRF go here too with the level "NET / SET / JRF": the website lists them on their own, under Qualifying examinations, by name only (no subject or year).',
    columns: [{ key: 'level', label: 'Level', type: 'select', options: EDU_LEVELS, redraw: true }, { key: 'degree', label: 'Degree and subject', placeholder: 'MSc, Chemistry' },
      { key: 'phd_status', label: 'PhD status', type: 'select', options: PHD_STATUS, showFor: (r) => r.level === 'phd', width: '10em' },
      { key: 'institution', label: 'Institution' }, { key: 'years', label: 'Year(s)', placeholder: '2007–2009', width: '8em' }] },
  { key: 'college_roles', label: 'Institutional roles and responsibilities', kind: 'lines', help: 'Roles held inside Newman College this year, one per line: committees, cells, clubs, IQAC, NSS, NCC, class teacher, coordinator or convener, for example Convener, NIRF. Roles for a university, another college or a professional body go under Academic roles and memberships.' },
  { key: 'exp', label: 'Experience', kind: 'rows', help: 'Posts held, each on its own line, latest first: Assistant Professor, Associate Professor, Postdoctoral Fellow…, and Head, Department of … (with department), Vice-Principal, Bursar, Principal (institution only), with their years. Roles such as IQAC Coordinator go under Institutional roles. The present post, and Head for a teacher with the Head tick, are added on the website if missing.',
    columns: [{ key: 'post', label: 'Post' }, { key: 'org', label: 'Institution' }, { key: 'years', label: 'Years', placeholder: '2018–', width: '8em' }] },
  { key: 'pubs', label: 'Publications', kind: 'rows', help: 'Shown latest first as: Authors, Title (italics), Journal or conference, Vol., Year. Publications added as items and tagged to this teacher also appear.',
    columns: [{ key: 'authors', label: 'Authors' }, { key: 'title', label: 'Title' }, { key: 'venue', label: 'Journal or conference' },
      { key: 'volume', label: 'Vol.', width: '5em' }, { key: 'year', label: 'Year', width: '6em' }, { key: 'doi', label: 'DOI', placeholder: '10.xxxx/…', width: '11em' }] },
  { key: 'pubs_total', label: 'Total number of publications', kind: 'number', help: 'Optional. Used when only some publications are listed.' },
  { key: 'interests', label: 'Research interests', kind: 'lines', help: 'One per line.' },
  { key: 'projects', label: 'Projects and grants', kind: 'rows',
    columns: [{ key: 'title', label: 'Project' }, { key: 'agency', label: 'Agency' }, { key: 'amount', label: 'Amount', width: '9em' }, { key: 'period', label: 'Period', width: '8em' }] },
  { key: 'guidance', label: 'Research supervision', kind: 'guidance', help: 'Shown as points: research guide (subject, university, since), research centre, then the scholars counted as current, theses submitted and PhDs awarded, then any other lines. Where Research scholars names this teacher as guide, the website lists the scholars from there instead of these.' },
  { key: 'awards', label: 'Awards and recognition', kind: 'lines', help: 'One per line. Achievements tagged to this teacher also appear.' },
  { key: 'roles', label: 'Academic roles and memberships', kind: 'lines', help: 'Roles beyond Newman College, one per line: for a university (Board of Studies, examiner, question paper setter, valuation camp), academic duties for other institutions (external examiner, expert committee, inspection commission), professional bodies, editorial boards and reviewer roles.' },
  { key: 'talks', label: 'Talks, seminars and programmes', kind: 'rows', help: 'Shown latest first as: Event, Title of the talk (italics), Part, Year. The kind is added after the event in brackets only when its name does not say it.',
    columns: [{ key: 'event', label: 'Conference, seminar or programme' }, { key: 'kind', label: 'Kind', type: 'select', options: [['', 'Not given'], ...TALK_KINDS] }, { key: 'title', label: 'Title of the talk (if any)' },
      { key: 'type', label: 'Part', type: 'select', options: TALK_TYPES }, { key: 'year', label: 'Year', width: '7em' }] },
  { key: 'other', label: 'Other activities', kind: 'lines', help: 'Training, courses, extension work. One per line.' },
  { key: 'links', label: 'Academic profiles', kind: 'links',
    fields: [{ key: 'scholar', label: 'Google Scholar (address or user code)' }, { key: 'orcid', label: 'ORCID iD', placeholder: '0000-0000-0000-0000' },
      { key: 'scopus', label: 'Scopus author ID' }, { key: 'vidwan', label: 'Vidwan ID' }, { key: 'web', label: 'Personal website' }, { key: 'cv', label: 'CV', kind: 'cv' }] },
];

// Same rules as the website build (db_content.LINK_RULES): anything else is left out of the page.
export const LINK_RULES = {
  scholar: /^(https?:\/\/[^\s"'<>]+|[A-Za-z0-9_-]{6,40})$/,
  orcid: /^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/,
  scopus: /^[A-Za-z0-9-]{1,30}$/,
  vidwan: /^[0-9]{1,12}$/,
  web: /^https?:\/\/[^\s"'<>]+$/,
  cv: /^(https?:\/\/[^\s"'<>]+|people\/\d{4}\/[a-z0-9][a-z0-9-]*\.pdf)$/,   // a PDF uploaded to the college's storage, or an older address
};

// The CV of a profile: a PDF uploaded to the college's storage (people/2026/….pdf) or, in older profiles, an address.
export const CV_MAX_BYTES = 10 * 1024 * 1024;      // uploaded in the admin
export const CV_TEACHER_MAX_BYTES = 3 * 1024 * 1024; // sent by a teacher through the personal link (020_profile_cv.sql)
export function isStoredCv(v) {
  return /^people\/\d{4}\/[a-z0-9][a-z0-9-]*\.pdf$/.test(String(v ?? ''));
}
export function cvUrl(v, fileUrl) {
  const t = String(v ?? '').trim();
  if (isStoredCv(t)) return fileUrl(t);
  return /^https:\/\/[^\s"'<>]+$/.test(t) ? t : '';
}
// A CV still on the old WordPress site (…/uploads/…): it goes when the domain moves to the new website.
export function isOldSiteCv(v) {
  return /^https?:\/\/(www\.)?newmancollege\.ac\.in\/(wp-content\/)?uploads\//i.test(String(v ?? '').trim());
}
export function checkCv(file, max = CV_MAX_BYTES) {
  if (!file) return { ok: false, message: 'Choose the CV (a PDF file).' };
  if (file.type !== 'application/pdf' && !/\.pdf$/i.test(file.name ?? '')) return { ok: false, message: 'The CV must be a PDF file.' };
  if (file.size <= 0) return { ok: false, message: 'That file is empty.' };
  if (file.size > max) return { ok: false, message: `The CV must be ${Math.round(max / 1048576)} MB or smaller.` };
  return { ok: true, message: null };
}

function cleanRows(rows, columns) {
  const out = [];
  for (const r of rows ?? []) {
    if (!r || typeof r !== 'object') continue;
    const row = {};
    for (const c of columns) row[c.key] = String(r[c.key] ?? '').trim();
    const filled = columns.filter((c) => c.type !== 'select').some((c) => row[c.key]);
    if (filled) out.push(row);
  }
  return out;
}

function cleanLines(v) {
  const list = Array.isArray(v) ? v : String(v ?? '').split('\n');
  return list.map((x) => String(x).trim()).filter(Boolean);
}

// Research supervision as typed in the editor -> stored ({guide, subject, university, centre, since, scholars, other}), or nothing
export function cleanGuidance(v) {
  if (typeof v === 'string') return { value: v.trim() || null };
  const t = (k) => String(v?.[k] ?? '').trim();
  const out = {};
  const guide = v?.guide === true || v?.guide === 'yes';
  if (guide) {
    out.guide = true;
    for (const k of ['subject', 'university', 'centre']) if (t(k)) out[k] = t(k);
    if (t('since')) {
      if (!/^(19|20)\d\d$/.test(t('since'))) return { error: 'Research supervision: write the year the guide was recognised with four digits.' };
      out.since = t('since');
    }
    const scholars = (Array.isArray(v?.scholars) ? v.scholars : []).map((r) => ({ name: String(r?.name ?? '').trim(), status: String(r?.status ?? '').trim() || 'ongoing',
      mode: String(r?.mode ?? '').trim(), year: String(r?.year ?? '').trim() })).filter((r) => r.name || r.year);
    for (const r of scholars) {
      if (!r.name) return { error: 'Research supervision: every scholar needs a name.' };
      if (r.year && !/^(19|20)\d\d$/.test(r.year)) return { error: `Research supervision: the year for ${r.name} needs four digits.` };
      if (!r.mode) delete r.mode;
      if (!r.year) delete r.year;
    }
    if (scholars.length) out.scholars = scholars;
  }
  const other = cleanLines(v?.other);
  if (other.length) out.other = other;
  return { value: Object.keys(out).length ? out : null };
}

// A profile as typed into the editor -> the stored profile, with every problem found.
// Sections the editor leaves empty are removed, so the website shows no empty headings.
export function cleanProfile(input) {
  const p = {};
  const errors = [];
  for (const s of PROFILE_SECTIONS) {
    const v = input?.[s.key];
    if (s.kind === 'text') {
      const t = String(v ?? '').trim();
      if (t.length > 5000) errors.push(`${s.label} is longer than 5,000 characters.`);
      if (t) p[s.key] = t;
    } else if (s.kind === 'lines') {
      const lines = cleanLines(v);
      if (lines.length) p[s.key] = lines;
    } else if (s.kind === 'number') {
      if (v === '' || v == null) continue;
      const n = Number(v);
      if (!Number.isInteger(n) || n < 0 || n > 5000) errors.push(`${s.label} must be a whole number.`);
      else if (n > 0) p[s.key] = n;
    } else if (s.kind === 'rows') {
      const rows = s.key === 'edu' ? eduFromEditor(cleanRows(v, s.columns)) : cleanRows(v, s.columns);
      if (rows.length) p[s.key] = rows;
    } else if (s.kind === 'guidance') {
      const g = cleanGuidance(v);
      if (g.error) errors.push(g.error);
      if (g.value) p[s.key] = g.value;
    } else if (s.kind === 'links') {
      const links = {};
      for (const fd of s.fields) {
        const t = String(v?.[fd.key] ?? '').trim();
        if (!t) continue;
        if (!LINK_RULES[fd.key].test(t)) errors.push(`${fd.label}: this does not look right, so it would not be shown.`);
        else links[fd.key] = t;
      }
      if (Object.keys(links).length) p.links = links;
    }
  }
  for (const pub of p.pubs ?? []) {
    if (!pub.title) errors.push('Every publication needs a title.');
    if (pub.doi && !/^10\.\d{4,9}\/\S+$/.test(pub.doi)) errors.push(`The DOI "${pub.doi}" does not look right (it starts with 10.).`);
    if (!pub.doi) delete pub.doi;
  }
  for (const e of p.edu ?? []) if (!e.degree) errors.push('Every qualification needs the degree.');
  for (const t of p.talks ?? []) {
    if (!t.event) errors.push('Every talk, seminar or programme needs its name.');
    if (!t.kind) delete t.kind;                 // the kind of programme: only when chosen
  }
  for (const x of p.exp ?? []) if (isRolePost(x.post)) errors.push(TWO_POSTS.test(String(x.post ?? '').trim()) ? `“${x.post}” is two posts: give each a line of its own, for example Assistant Professor and Head, Department of …, each with its years.` : `“${x.post}” is a role in the college, not a post: put it under Institutional roles.`);
  return { profile: p, errors: [...new Set(errors)] };
}

// ------------------------------------------------------------------ pages made from templates
export const MENU_OPTIONS = [['none', 'Not in the menu (link to it from elsewhere)'], ['about', 'About'], ['academics', 'Academics'],
  ['research', 'Research'], ['admissions', 'Admissions'], ['exams', 'Examinations'], ['campus', 'Campus Life'], ['iqac', 'IQAC'],
  ['top', 'Its own tab in the main menu']];

// The blocks a page is built from. Every block may have a heading (title); empty blocks are left out of the website.
export const BLOCK_TYPES = {
  heading: { label: 'Heading', fields: [{ key: 'text', label: 'Heading' }] },
  text: { label: 'Text', fields: [{ key: 'title', label: 'Heading (optional)' }, { key: 'text', label: 'Text', type: 'textarea', help: 'Leave a blank line between paragraphs.' }] },
  callout: { label: 'Highlighted note', fields: [{ key: 'text', label: 'Note', type: 'textarea' }] },
  list: { label: 'Bulleted list', fields: [{ key: 'title', label: 'Heading (optional)' }, { key: 'items', label: 'Items', type: 'textarea', help: 'One per line.' }] },
  facts: { label: 'Key details', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'label', label: 'Label', placeholder: 'Dates' }, { key: 'value', label: 'Detail', placeholder: '12–13 February 2027' }] },
  schedule: { label: 'Programme or schedule', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'when', label: 'When', width: '10em' }, { key: 'what', label: 'What' }, { key: 'detail', label: 'Speaker, place or details' }] },
  people: { label: 'People and roles', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'name', label: 'Name', placeholder: 'Dr. Anju T. R.' }, { key: 'role', label: 'Role', placeholder: 'Convener' }] },
  table: { label: 'Table', fields: [{ key: 'title', label: 'Heading (optional)' },
    { key: 'text', label: 'Table', type: 'textarea', help: 'First line is the header. Separate cells with | , for example: Category | Fee' }] },
  links: { label: 'Buttons and links', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'label', label: 'Button text' }, { key: 'url', label: 'Address', placeholder: 'https://… or /admissions/' }] },
  files: { label: 'Documents (PDF downloads)', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'label', label: 'Name shown' }, { key: 'path', label: 'File', type: 'file' }] },
  image: { label: 'Photograph', fields: [{ key: 'path', label: 'Photograph', type: 'image' }, { key: 'caption', label: 'Caption' },
    { key: 'alt', label: 'Description for screen readers', help: 'What the photograph shows.' }] },
  gallery: { label: 'Photo gallery', fields: [{ key: 'title', label: 'Heading (optional)' }],
    rows: [{ key: 'path', label: 'Photograph', type: 'image' }, { key: 'caption', label: 'Caption' }] },
  items: { label: 'List of items (updates)', fields: [{ key: 'title', label: 'Heading (optional)' },
    { key: 'tag_type', label: 'Show items tagged with', type: 'select', options: [['page', 'This page'], ['department', 'A department'], ['club', 'A club or forum'], ['cell', 'A cell or committee'], ['audience', 'Who it is about']] },
    { key: 'tag', label: 'Which one', type: 'tagchoice', help: 'Not needed for "This page".' },
    { key: 'kind', label: 'Only this kind (optional)', type: 'kind' },
    { key: 'limit', label: 'How many', type: 'number', help: 'Newest first, 1 to 50.' }] },
};

export function newBlock(type) {
  const def = BLOCK_TYPES[type];
  if (!def) throw new Error('Unknown block type.');
  const b = { type };
  for (const f of def.fields) b[f.key] = f.key === 'limit' ? 10 : (f.key === 'tag_type' ? 'page' : '');
  if (def.rows) b.rows = [];
  return b;
}

// Blocks as edited -> blocks as stored. Keeps hints (shown to editors), drops unknown keys and empty rows.
export function cleanBlocks(blocks) {
  const out = [];
  const errors = [];
  for (const b of blocks ?? []) {
    const def = BLOCK_TYPES[b?.type];
    if (!def) continue;
    const c = { type: b.type };
    for (const f of def.fields) {
      let v = b[f.key];
      if (f.type === 'number') {
        const n = Number(v);
        v = Number.isInteger(n) && n >= 1 && n <= 50 ? n : 10;
      } else {
        v = String(v ?? '').trim();
        if (v.length > 20000) errors.push(`A ${def.label.toLowerCase()} block is too long.`);
      }
      c[f.key] = v;
    }
    if (def.rows) {
      c.rows = cleanRows(b.rows, def.rows);
      if (b.type === 'links') {
        for (const r of c.rows) {
          const problem = validatePageLink(r.url);
          if (problem) errors.push(`Link "${r.label || r.url}": ${problem}`);
        }
      }
    }
    if (b.hint) c.hint = String(b.hint).slice(0, 400);
    out.push(c);
  }
  return { blocks: out, errors: [...new Set(errors)] };
}

export function pageFromForm(f) {
  const errors = [];
  const title = String(f.title ?? '').trim();
  if (title.length < 3) errors.push('The page title needs at least 3 characters.');
  if (title.length > 150) errors.push('The page title is longer than 150 characters.');
  const slug = String(f.slug ?? '').trim().toLowerCase();
  if (!PAGE_SLUG_RE.test(slug)) errors.push('The web address needs 2 to 61 characters: lower-case letters, digits and hyphens.');
  if (slug.startsWith('template-')) errors.push('Web addresses starting with "template-" are kept for templates.');
  const summary = String(f.summary ?? '').trim();
  if (summary.length > 300) errors.push('The summary is longer than 300 characters.');
  const menu = String(f.menu ?? 'none');
  if (!MENU_OPTIONS.some(([v]) => v === menu)) errors.push('Choose where the page appears in the menu.');
  const menuLabel = String(f.menu_label ?? '').trim();
  if (menu !== 'none' && menuLabel && (menuLabel.length < 2 || menuLabel.length > 40)) errors.push('The menu name needs 2 to 40 characters.');
  return {
    row: { title, slug, summary: summary || null, menu, menu_label: menuLabel || null, is_published: !!f.is_published },
    errors,
  };
}

// The address a new page would get from its title, unique against those already used.
export function pageSlug(title, taken = new Set()) {
  const base = slugify(title, 50) || 'page';
  let s = base.length >= 2 ? base : `${base}-page`;
  for (let n = 2; taken.has(s) || s.startsWith('template-'); n += 1) s = `${base}-${n}`;
  return s;
}

// ------------------------------------------------------------------ permissions and messages
// Can this login write items of this module? Mirrors the database rule for the screens.
export function canWriteModule(profile, perms, module) {
  if (!profile || !profile.is_active) return false;
  if (profile.role === 'super_admin') return true;
  if (profile.role === 'sub_admin') return module !== PEOPLE_MODULE && perms.has(module);
  return false;
}

// Turns a database or function error into a sentence a non-technical editor can act on.
export function friendlyError(err) {
  const code = err?.code ?? '';
  const msg = String(err?.message ?? err ?? '');
  if (msg.includes('At most five')) {
    return 'Five Sub-Admin accounts are already active. Switch one off before adding another.';
  }
  if (msg.includes('At least one active Super Admin')) {
    return 'At least one active Super Admin must remain, so this change was not made.';
  }
  if (msg.includes('Only the Super Admin')) return msg;
  if (msg.includes('Hide it instead of deleting it')) return msg;
  if (/^Unknown (department|club|cell|audience|highlight|person|page)/.test(msg)) return msg;
  if (code === '42501' || msg.includes('row-level security') || msg.includes('permission denied')) {
    return 'You do not have permission to do that. If you need it, ask the Super Admin.';
  }
  if (code === '23505') {
    if (msg.includes('pages_slug') || msg.includes('people_slug')) return 'That web address is already used. Choose another.';
    return 'That already exists. Check the username or name and try again.';
  }
  if (code === '23514') {
    if (msg.includes('items_link_url_check')) return 'Links must start with https:// or with / for a page on this site.';
    if (msg.includes('items_title_check')) return 'The title needs between 3 and 300 characters.';
    if (msg.includes('user_permissions_module_check')) return 'That module cannot be given to a Sub-Admin.';
    if (msg.includes('files_size_bytes_check')) return 'Files must be 25 MB or smaller.';
    if (msg.includes('pages_slug_check')) return 'The web address may contain only lower-case letters, digits and hyphens.';
    return 'Something in the form is not in the format the site accepts. Check the highlighted fields.';
  }
  if (code === '23503') return 'That item no longer exists. Reload the page and try again.';
  if (msg.toLowerCase().includes('failed to fetch') || msg.toLowerCase().includes('network')) {
    return 'The site could not be reached. Check the internet connection and try again.';
  }
  if (msg.includes('Invalid login') || msg.includes('not correct')) return 'Username or password is not correct.';
  return 'Something went wrong, so nothing was saved. Try again; if it keeps happening, tell the Super Admin.';
}

// ------------------------------------------------------------------ page texts (010_page_texts.sql)
// The written parts of the college and department pages. Each has a fixed shape, so the website draws it with the
// same design as before; only the words change.
export const COLLEGE_TEXTS = [
  { key: 'college.story', shape: 'paragraphs', label: 'About the college: our story', where: 'About page, “Rooted in the high ranges”, beside the photo of the main gate' },
  { key: 'college.vision', shape: 'text', label: 'Vision of the college', where: 'About page, at the top' },
  { key: 'college.mission', shape: 'points', label: 'Mission of the college', where: 'About page, under the vision' },
  { key: 'college.milestones', shape: 'milestones', label: 'Milestones of the college', where: 'About page, History: the road of milestones' },
  { key: 'principal.message', shape: 'paragraphs', label: 'Principal’s message', where: 'Administration page; its first paragraph also on the home page' },
];
export const DEPT_TEXTS = [
  { field: 'overview', shape: 'text', label: 'Introduction', where: 'department page, top of the Overview tab' },
  { field: 'vision', shape: 'text', label: 'Vision', where: 'department page, Overview tab' },
  { field: 'mission', shape: 'points', label: 'Mission', where: 'department page, Overview tab' },
  { field: 'hod_message', shape: 'text', label: 'Message from the Head of Department', where: 'department page, Overview tab, beside the Head’s photo' },
  { field: 'history', shape: 'paragraphs', label: 'History of the department', where: 'department page, History tab' },
  { field: 'milestones', shape: 'milestones', label: 'Milestones', where: 'department page, History tab: the road of milestones' },
];
export const SHAPE_HELP = {
  text: 'One paragraph of plain text. The website keeps its own fonts, colours and layout.',
  paragraphs: 'Plain text. Leave an empty line between paragraphs.',
  points: 'One point per line.',
  milestones: 'One row for each event: its year and what happened. Events of the same year appear together, and the rows are put in order of year when you save.',
};
const TEXT_LIMITS = { text: 3000, item: 4000, items: 60, milestone: 800, milestones: 200 };
const HTML_TAG = /<\/?[a-z!][^>]*>/i;
const YEAR = /^(18|19|20|21)\d{2}$/;

export function textDef(key) {
  const c = COLLEGE_TEXTS.find((d) => d.key === key);
  if (c) return c;
  const m = /^dept\.([a-z0-9-]+)\.([a-z_]+)$/.exec(key ?? '');
  const d = m && DEPT_TEXTS.find((x) => x.field === m[2]);
  return d ? { ...d, key, dept: m[1] } : null;
}

// The form's contents for a saved text.
export function textToForm(shape, value) {
  if (shape === 'text') return typeof value === 'string' ? value : '';
  if (shape === 'paragraphs') return Array.isArray(value) ? value.join('\n\n') : '';
  if (shape === 'points') return Array.isArray(value) ? value.join('\n') : '';
  if (shape === 'milestones') return Array.isArray(value) ? value.map((m) => ({ year: String(m?.year ?? ''), text: String(m?.text ?? '') })) : [];
  return '';
}

// The text to save, in its shape, or an error an editor can act on.
export function textFromForm(shape, raw) {
  const plain = (t) => HTML_TAG.test(t) ? 'Write plain text without HTML tags; the website keeps its own formatting.' : null;
  if (shape === 'text') {
    const t = String(raw ?? '').replace(/\s+/g, ' ').trim();
    if (t.length > TEXT_LIMITS.text) return { error: `Keep this to ${TEXT_LIMITS.text} characters (now ${t.length}).` };
    const p = plain(t); if (p) return { error: p };
    return { value: t };
  }
  if (shape === 'paragraphs' || shape === 'points') {
    const parts = String(raw ?? '').split(shape === 'paragraphs' ? /\n\s*\n/ : /\n/)
      .map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean);
    if (parts.length > TEXT_LIMITS.items) return { error: `At most ${TEXT_LIMITS.items} ${shape === 'paragraphs' ? 'paragraphs' : 'points'}.` };
    const long = parts.findIndex((x) => x.length > TEXT_LIMITS.item);
    if (long >= 0) return { error: `${shape === 'paragraphs' ? 'Paragraph' : 'Point'} ${long + 1} is too long (at most ${TEXT_LIMITS.item} characters).` };
    for (const x of parts) { const p = plain(x); if (p) return { error: p }; }
    return { value: parts };
  }
  if (shape === 'milestones') {
    const rows = (raw ?? []).map((r) => ({ year: String(r?.year ?? '').trim(), text: String(r?.text ?? '').replace(/\s+/g, ' ').trim() }))
      .filter((r) => r.year || r.text);
    for (const [i, r] of rows.entries()) {
      if (!YEAR.test(r.year)) return { error: `Row ${i + 1}: write the year as four digits, for example 2027.` };
      if (!r.text) return { error: `Row ${i + 1}: write what happened in ${r.year}.` };
      if (r.text.length > TEXT_LIMITS.milestone) return { error: `Row ${i + 1} is too long (at most ${TEXT_LIMITS.milestone} characters).` };
      const p = plain(r.text); if (p) return { error: p };
    }
    if (rows.length > TEXT_LIMITS.milestones) return { error: `At most ${TEXT_LIMITS.milestones} milestones.` };
    const sorted = rows.map((r, i) => ({ ...r, i })).sort((a, b) => a.year.localeCompare(b.year) || a.i - b.i).map(({ year, text }) => ({ year, text }));
    return { value: sorted };
  }
  return { error: 'Unknown kind of text.' };
}

// ------------------------------------------------------------------ Boards of Studies and statutory bodies (011_bodies.sql)
export const BODY_KIND_LABELS = {
  bos: 'Board of Studies', 'governing-body': 'Governing Body', 'academic-council': 'Academic Council',
  'finance-committee': 'Finance Committee', 'exam-office': 'Examination office', other: 'Other body or committee',
};
// Positions offered while typing (from the UGC regulations for autonomous colleges, 2023); any other may be typed.
export const BODY_POSITIONS = {
  bos: ['Subject expert from outside the college, nominated by the Academic Council',
    'Expert nominated by the Vice-Chancellor (from a panel of six recommended by the Principal)',
    'Representative from industry, the corporate sector or an allied area',
    'Meritorious postgraduate alumnus, nominated by the Principal',
    'Expert co-opted for special courses, with the Principal’s approval', 'Teacher co-opted from the same faculty', 'Special invitee'],
  'governing-body': ['Chairperson (Chairman or President of the management)', 'Member nominated by the management',
    'Teacher of the college, nominated by the Principal on seniority by rotation', 'Educationist or industrialist, nominated by the management',
    'UGC nominee', 'State Government nominee', 'University nominee', 'Principal (ex officio)', 'Member Secretary'],
  'academic-council': ['Chairperson (Principal)', 'Head of Department', 'Teacher of the college, by rotation on seniority',
    'Expert from outside the college, nominated by the Governing Body', 'University nominee (not below the rank of Professor)',
    'Controller of Examinations', 'Member Secretary (a teacher nominated by the Principal)'],
  'finance-committee': ['Chairperson (Principal)', 'Nominee of the Governing Body (for two years)',
    'Senior-most teacher, nominated in rotation by the Principal (for two years)', 'Finance Officer of the affiliating University', 'Member Secretary'],
  'exam-office': ['Chief Superintendent of Examinations', 'Controller of Examinations', 'Deputy Controller of Examinations',
    'Assistant Controller of Examinations', 'System administrator', 'Section officer', 'Clerk', 'Office assistant'],
  other: ['Chairperson', 'Convener', 'Member Secretary', 'Member', 'Special invitee'],
};

// The record to save from the Boards & bodies form, or an error an editor can act on.
export function bodyFromForm(v, kind) {
  const plain = (t) => /<\/?[a-z!][^>]*>/i.test(t);
  const title = String(v.title ?? '').replace(/\s+/g, ' ').trim();
  if (title.length < 3 || title.length > 160) return { error: 'Give a title of 3 to 160 characters.' };
  const term = String(v.term ?? '').replace(/\s+/g, ' ').trim();
  if (term.length > 60) return { error: 'Keep the term short, for example 2026–2029.' };
  const about = String(v.about ?? '').trim();
  if (about.length > 4000) return { error: 'The description is too long (at most 4000 characters).' };
  if ([title, term, about].some(plain)) return { error: 'Write plain text without HTML tags.' };
  const members = [];
  for (const [i, r] of (v.members ?? []).entries()) {
    const m = { position: String(r.position ?? '').replace(/\s+/g, ' ').trim(), name: String(r.name ?? '').replace(/\s+/g, ' ').trim(),
      designation: String(r.designation ?? '').replace(/\s+/g, ' ').trim() };
    if (!m.position && !m.name && !m.designation) continue;
    if (!m.position) return { error: `Member ${i + 1}: write the position, for example University nominee.` };
    if (m.position.length > 200 || m.name.length > 200 || m.designation.length > 300) return { error: `Member ${i + 1}: an entry is too long.` };
    if ([m.position, m.name, m.designation].some(plain)) return { error: 'Write plain text without HTML tags.' };
    members.push(m);
  }
  if (members.length > 80) return { error: 'At most 80 members.' };
  const meetings = [];
  for (const [i, r] of (v.meetings ?? []).entries()) {
    const mt = { date: String(r.date ?? '').trim(), decisions: String(r.decisions ?? '').trim(), minutes: String(r.minutes ?? '').trim() };
    if (!mt.date && !mt.decisions && !mt.minutes) continue;
    if (!/^(19|20|21)\d{2}-[01]\d-[0-3]\d$/.test(mt.date)) return { error: `Meeting ${i + 1}: choose its date.` };
    if (mt.decisions.length > 2000) return { error: `Meeting ${i + 1}: keep the main decisions to 2000 characters.` };
    if (mt.minutes && !/^bodies\/\d{4}\/[a-z0-9.-]+$/.test(mt.minutes) && !/^https:\/\/[^\s"<>]+$/.test(mt.minutes)) return { error: `Meeting ${i + 1}: upload the minutes as a PDF.` };
    if (plain(mt.decisions)) return { error: 'Write plain text without HTML tags.' };
    meetings.push(mt);
  }
  if (meetings.length > 100) return { error: 'At most 100 meetings.' };
  const rec = { title, term, about, members, meetings, is_published: Boolean(v.is_published) };
  if (kind === 'bos') rec.include_faculty = Boolean(v.include_faculty);
  return { value: rec };
}

// The address of a new body from its title: other-…, never bos-… or a statutory body's.
export function bodySlug(title) {
  let s = String(title ?? '').toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 70).replace(/-+$/g, '');
  if (!s || s.startsWith('bos-') || ['governing-body', 'academic-council', 'finance-committee', 'examination-office'].includes(s)) s = `body-${s || 'new'}`;
  return s;
}

// ------------------------------------------------------------------ profile updates by personal link
// A teacher's request moves: sent -> opened -> draft (saved) -> submitted -> approved, or returned for
// changes, or stopped. "none" is a teacher with no request yet.
export const REQUEST_LABELS = {
  none: 'No link yet', sent: 'Link sent, not opened', opened: 'Opened, nothing saved', draft: 'Started, not sent yet',
  submitted: 'Waiting for your review', returned: 'Sent back for changes', approved: 'Approved', stopped: 'Link stopped',
};
// A role held inside an institution (IQAC Coordinator, a convener, coordinator or mentor) is not a post, and two posts
// written as one ("Assistant Professor & Head") are two rows. Head of the Department, Vice-Principal, Bursar and Principal
// are posts. The same rule as the website's profile_format.is_role and the teacher's form.
const ROLE_POSTS = ['iqac coordinator', 'student mentor, ugc stride project'];
const ROLE_WORDS = /\b(coordinator|co-ordinator|convener|convenor|nodal officer|mentor|warden|programme officer|program officer|iqac)\b/i;
const TWO_POSTS = /(&|\band)\s*head\b|^head\s*(&|and\b)/i;
export function isRolePost(text) {
  const t = String(text ?? '').trim();
  return ROLE_POSTS.includes(t.toLowerCase()) || ROLE_WORDS.test(t) || TWO_POSTS.test(t);
}

export const REQUEST_OPEN = ['sent', 'opened', 'draft', 'submitted', 'returned'];

// The address a teacher opens: the website's profile form (profile-update/) with the request's code after #.
export function profileLinkUrl(siteUrl, code) {
  const base = String(siteUrl ?? '').replace(/\/?$/, '/');
  return `${base}profile-update/#${code}`;
}

// A link works for a week at most (the database enforces the same limit).
export const LINK_DAYS = 7;

// A file name for a shared QR card: letters of any language, digits, spaces and . _ - only.
export function qrCardFileName(name, department) {
  const clean = (t) => String(t ?? '').replace(/[^\p{L}\p{N} ._-]/gu, ' ').replace(/\s+/g, ' ').trim();
  const parts = [clean(name), clean(department)].filter(Boolean);
  return `Newman profile QR ${parts.join(' ')}`.slice(0, 120).trim() + '.png';
}

// The words on a QR card, apart from the QR code itself.
export function qrCardText(entry) {
  const until = entry.expires ? new Date(entry.expires).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '';
  return {
    college: 'Newman College, Thodupuzha',
    title: 'Your profile on the college website',
    name: entry.name,
    department: entry.department || '',
    how: 'Scan with your phone camera, check your profile, add what is missing and press "Send for review".',
    until: `${until ? `Works until ${until}. ` : ''}Please keep it to yourself.`,
  };
}

// The message to send with a link, by WhatsApp, SMS or e-mail.
export function profileLinkMessage(name, url, expires) {
  const until = expires ? new Date(expires).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '';
  return `Dear ${name},\nPlease check and update your profile on the Newman College website using your personal link:\n${url}\n`
    + `${until ? `The link works until ${until}. ` : ''}Please do not share it. The college office reviews every change before it appears on the website.\n– Newman College Office`;
}

// How much each section of a profile holds, in the order of the profile.
export function profileCounts(profile) {
  const p = profile ?? {};
  return PROFILE_SECTIONS.filter((s) => s.key !== 'pubs_total' && s.key !== 'about').map((s) => {
    const v = p[s.key];
    const n = Array.isArray(v) ? v.length : s.kind === 'links' ? Object.values(v ?? {}).filter((x) => String(x ?? '').trim()).length
      : s.kind === 'guidance' ? guidanceItems(v).length : (String(v ?? '').trim() ? 1 : 0);
    return { key: s.key, label: s.label, count: n };
  });
}

// What a submitted profile changes, section by section.
export function profileChanges(before, after) {
  const a = before ?? {};
  const b = after ?? {};
  return PROFILE_SECTIONS.map((s) => {
    const x = JSON.stringify(a[s.key] ?? null);
    const y = JSON.stringify(b[s.key] ?? null);
    const count = (v) => (Array.isArray(v) ? v.length : v && typeof v === 'object' ? Object.keys(v).length : v ? 1 : 0);
    return { key: s.key, label: s.label, before: count(a[s.key]), after: count(b[s.key]), changed: x !== y };
  }).filter((c) => c.changed || c.before || c.after);
}

// A file name made of letters, digits, spaces, dots, dashes and underscores only.
export function safeFileName(name, ext = 'jpg') {
  const base = String(name ?? '').normalize('NFKD').replace(/[^\p{L}\p{N} ._-]+/gu, '').replace(/\s+/g, ' ').trim().slice(0, 80) || 'photograph';
  return `${base}.${ext}`;
}

// Latest first, the same rule as the website build (latest_first in src/build.py) and the teachers' form:
// lines still going on ("2019–", "(ongoing)", "(thesis submitted)") first, newest start first; then by the last
// year, newest first; lines with no year keep their order at the end.
export function yearsKey(text) {
  const t = String(text ?? '');
  const ys = (t.match(/(?:19|20)\d\d/g) ?? []).map(Number);
  if (!ys.length) return [2, 0, 0];
  if (/(?:19|20)\d\d\s*[–—-]\s*(?:$|\)|;|,|present|ongoing|till|to date)/i.test(t) || /\((ongoing|thesis submitted)\)/i.test(t)) return [0, -ys[0], 0];
  return [1, -Math.max(...ys), -ys[0]];
}
export function latestFirst(items, textOf = (x) => x) {
  const keyed = (Array.isArray(items) ? items : []).map((x, i) => [yearsKey(textOf(x)), i, x]);
  keyed.sort((a, b) => a[0][0] - b[0][0] || a[0][1] - b[0][1] || a[0][2] - b[0][2] || a[1] - b[1]);
  return keyed.map((k) => k[2]);
}

// ------------------------------------------------------------------ one format for publications and talks
// The same lines as on the website (src/profile_format.py): pieces joined with commas, one full stop at the end,
// no comma after a piece ending in ? or !. Returns [{ text, italic }] for the preview to draw.
const TALK_LABEL = Object.fromEntries([...TALK_TYPES, ['training', 'Participation'], ['other', '']]);
function citeJoin(pieces) {
  const out = [];
  let plain = '';
  for (const pc of pieces) {
    if (out.length) {
      const sep = /[?!]$/.test(plain) ? ' ' : ', ';
      out.push({ text: sep, italic: false });
      plain += sep;
    }
    out.push(pc);
    plain += pc.text;
  }
  if (out.length && !/[.?!]$/.test(plain)) out.push({ text: '.', italic: false });
  return out;
}
const piece = (text, italic = false) => ({ text: String(text ?? '').trim(), italic });
// Teachers' own entries are tidied as on the website (profile_format.pub_parts): no comma or colon left at the end of a
// field, no second "Vol." when the volume was typed as "Vol. 12", and a month typed in the volume box goes with the year.
const MONTH = /^(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?$/i;
export function formatPub(p) {
  const v = (k) => String(p?.[k] ?? '').trim().replace(/[\s,;:]+$/, '');
  let vol = v('volume').replace(/^vol(?:ume)?\.?\s*/i, ''), year = v('year');
  if (MONTH.test(vol)) { year = year ? `${vol} ${year}` : vol; vol = ''; }
  return citeJoin([v('authors') && piece(v('authors')), v('title') && piece(v('title'), true), v('venue') && piece(v('venue')),
    vol && piece(`Vol. ${vol}`), year && piece(year)].filter(Boolean));
}
// A title typed in quotes inside the event ("Refresher course on the theme “One Health”") becomes the title, in italics;
// if the same title was also typed as the title, the quoted copy is dropped. Other quotes become single quotes.
// (profile_format.split_quoted_event on the website does the same.)
const QUOTED_IN_EVENT = /\s*[,:\-–]?\s*(?:(?:on|with)\s+(?:the\s+)?(?:theme|topic|title|subject)|on|titled|entitled|theme|topic)?\s*[:\-–]?\s*[“"]([^”"]+)[”"]?\s*$/i;
export function splitQuotedEvent(ev, ti) {
  const m = QUOTED_IN_EVENT.exec(ev);
  if (m && ev.slice(0, m.index).trim()) {
    const q = m[1].trim();
    if (!ti) return [ev.slice(0, m.index).trim(), q];
    if (q.toLowerCase() === ti.toLowerCase()) return [ev.slice(0, m.index).trim(), ti];
  }
  return [ev.replace(/[“"]([^”"]*)[”"]/g, '‘$1’').replace(/[“"]([^”"]*)$/, '‘$1’'), ti];   // and a quote typed without its closing quote
}
export function formatTalk(t) {
  const v = (k) => String(t?.[k] ?? '').trim();
  const kind = TALK_LABEL[v('type')] ?? v('type');
  const [ev, title] = splitQuotedEvent(v('event'), v('title'));
  const note = kindNote(ev, v('kind'));
  const event = ev && (note ? `${ev} (${note})` : ev);
  return citeJoin([event && piece(event), title && piece(title, true), kind && piece(kind),
    (v('year') || v('date')) && piece(v('year') || v('date'))].filter(Boolean));
}

// ------------------------------------------------------------------ research scholars (017_research_scholars.sql)
// Where a PhD stands, in the words the website uses: Ongoing, Thesis submitted, PhD awarded.
export const SCHOLAR_STAGES = [['ongoing', 'Ongoing'], ['submitted', 'Thesis submitted'], ['awarded', 'PhD awarded']];
// The year asked for at each stage
export const COMPLETED_LABEL = { submitted: 'Year the thesis was submitted', awarded: 'Year the PhD was awarded' };

// The details typed on the Research scholars screen -> a row for research_scholars, with every problem found.
export function scholarFromForm(f) {
  const t = (k, n = 500) => String(f?.[k] ?? '').replace(/\s+/g, ' ').trim().slice(0, n);
  const errors = [];
  const row = {
    name: t('name', 150), department: t('department', 80), subject: t('subject', 100), topic: t('topic', 500),
    guide: t('guide', 150), centre: t('centre', 200) || 'Newman College', mode: t('mode', 20), status: t('status', 20) || 'ongoing',
    year_registered: t('year_registered', 4), joined_on: t('joined_on', 10) || null, year_completed: t('year_completed', 4),
    is_published: f?.is_published !== false,
  };
  if (row.name.length < 2) errors.push('Enter the name of the scholar.');
  if (!row.department) errors.push('Choose the department.');
  if (!['ongoing', 'submitted', 'awarded'].includes(row.status)) errors.push('Choose where the PhD stands.');
  if (!['', 'full-time', 'part-time'].includes(row.mode)) errors.push('Choose full-time or part-time, or leave it blank.');
  for (const [k, label] of [['year_registered', 'The year of registration'], ['year_completed', COMPLETED_LABEL[row.status] ?? 'The year']]) {
    if (row[k] && !/^(19|20)\d\d$/.test(row[k])) errors.push(`${label}: write it with four digits, for example 2023.`);
  }
  if (row.joined_on && !/^(19|20)\d\d-[01]\d-[0-3]\d$/.test(row.joined_on)) errors.push('The date of joining: choose it from the calendar.');
  if (row.status === 'ongoing') row.year_completed = '';
  if (row.year_registered && row.year_completed && row.year_completed < row.year_registered) errors.push('The thesis or the PhD cannot come before the registration.');
  return { row, errors };
}

// How a scholar shows on the Research page (the website's scholar_status says the same)
export function scholarStatusText(r) {
  if (r?.status === 'awarded') return `PhD awarded${r.year_completed ? ` in ${r.year_completed}` : ''}`;
  if (r?.status === 'submitted') return `Thesis submitted${r.year_completed ? ` in ${r.year_completed}` : ''}`;
  return `Ongoing${r?.mode ? `, ${r.mode}` : ''}`;
}

// ------------------------------------------------------------------ messages from the website (018_messages.sql)
// The two kinds, with the permission that opens each, and where a message stands.
export const MESSAGE_KINDS = [['contact', 'Enquiries', ENQUIRIES_MODULE], ['grievance', 'Grievances', GRIEVANCES_MODULE]];
export const MESSAGE_STATUS = [['new', 'New'], ['in-progress', 'In progress'], ['closed', 'Closed']];
export const messageStatusLabel = (s) => (MESSAGE_STATUS.find(([k]) => k === s) ?? [s, s])[1];

// The kinds of message this person may open
export function messageKindsFor(profile, perms) {
  return MESSAGE_KINDS.filter(([, , module]) => canWriteModule(profile, perms, module));
}

// A message found by the words typed in the search box (reference, name, e-mail, topic or text)
export function messageMatches(m, q) {
  const t = String(q ?? '').trim().toLowerCase();
  if (!t) return true;
  return [m.ref, m.name, m.email, m.topic, m.body].some((v) => String(v ?? '').toLowerCase().includes(t));
}

// The reply link: the sender's address, with the reference in the subject
export function replyLink(m) {
  return `mailto:${encodeURIComponent(m.email).replace(/%40/g, '@')}?subject=${encodeURIComponent(`Re: ${m.ref}, ${m.topic}`)}`;
}
