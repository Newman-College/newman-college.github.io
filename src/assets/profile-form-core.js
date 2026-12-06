// The teacher's profile form: its sections and fields, and the conversion between what the teacher types
// (one field for each fact) and the profile stored for the website (the admin panel's PROFILE_SECTIONS).
// No page code here, so it can be tested on its own.

export const EDU_LEVELS = [['ug', 'Undergraduate (UG)'], ['pg', 'Postgraduate (PG)'], ['mphil', 'MPhil'], ['phd', 'PhD'],
  ['postdoc', 'Postdoctoral'], ['net', 'NET / SET / JRF'], ['bed', 'BEd / MEd / BPEd / MPEd'], ['diploma', 'Diploma or certificate'], ['other', 'Other']];

// The degrees offered for each level, spelt one way so every profile reads the same.
// Anything else can still be typed with "Other (type it)".
export const DEGREES = {
  ug: ['BA', 'BSc', 'BCom', 'BBA', 'BCA', 'BBM', 'BSW', 'BVoc', 'BTech', 'BE', 'BPharm', 'BFA', 'BLISc', 'LLB'],
  pg: ['MA', 'MSc', 'MCom', 'MBA', 'MCA', 'MSW', 'MTech', 'ME', 'MS', 'MPharm', 'MFA', 'MLISc', 'MVoc', 'LLM'],
  mphil: ['MPhil'],
  phd: ['PhD'],
  postdoc: ['Postdoctoral fellowship'],
  net: ['UGC NET', 'UGC NET-JRF', 'CSIR NET', 'CSIR NET-JRF', 'KSET', 'SET'],
  bed: ['BEd', 'MEd', 'BPEd', 'MPEd'],
  diploma: [],
  other: [],
};
const NEEDS_SUBJECT = ['ug', 'pg', 'mphil', 'phd', 'bed'];
// The teacher form asks NET, JRF and SET as yes-or-no questions, so 'net' is not one of its levels.
// Postdoctoral fellowships are posts, so the form asks for them under Experience.
export const FORM_EDU_LEVELS = EDU_LEVELS.filter(([k]) => k !== 'net' && k !== 'postdoc');
const isPostdoc = (r) => String(r?.level ?? '') === 'postdoc' || /^post-?doc/i.test(String(r?.degree ?? '').trim());
export const TESTS = [['net', 'NET (UGC or CSIR)'], ['jrf', 'JRF (Junior Research Fellowship)'], ['set', 'SET (State Eligibility Test)']];
const TEST_NAMES = { net: 'NET', jrf: 'JRF', set: 'SET' };
const TEST_RE = { net: /\bNET\b/, jrf: /\bJRF\b/, set: /\b(K-?)?SET\b|\bSLET\b/ };
// A rank, a medal or a fellowship written with a degree, e.g. "MSc, Chemistry (fourth rank)": shown under Awards.
export const DISTINCTION_RE = /\b(rank|ranks|rank holder|medal|medallist|topper|top scorer|gold|silver|prize|award|scholarship|fellowship|JRF|SRF)\b/i;
const ONGOING_RE = /^(ongoing|pursuing|in progress)$/i;
const SUBMITTED_RE = /^thesis submitted$/i;
// Class or grade of a degree, shown with it: "MA, English (First Class)".
export const GRADES = ['First Class with Distinction', 'Distinction', 'First Class', 'Second Class', 'Third Class', 'Pass'];
const GRADE_RE = /^((first|second|third)\s+class(\s+with\s+distinction)?|distinction|pass|O|A\+|A|B\+|B|C\+?)(\s+grade)?$/i;
const canonicalGrade = (t) => GRADES.find((g) => g.toLowerCase() === String(t ?? '').trim().toLowerCase().replace(/\s+/g, ' ')) ?? String(t ?? '').trim();
export const PHD_STATUS = [['awarded', 'Awarded'], ['ongoing', 'Ongoing'], ['submitted', 'Thesis submitted']];
const PHD_NOTE = { ongoing: 'ongoing', submitted: 'thesis submitted' };
const phdOpen = (r) => String(r?.level ?? '') === 'phd' && ['ongoing', 'submitted'].includes(String(r?.phd_status ?? ''));
const phdOngoing = (r) => String(r?.level ?? '') === 'phd' && String(r?.phd_status ?? '') === 'ongoing';
const phdSubmitted = (r) => String(r?.level ?? '') === 'phd' && String(r?.phd_status ?? '') === 'submitted';

// Latest first, the same rule as the website build (latest_first in build.py): lines still going on come first,
// newest start first; then by the last year, newest first; lines with no year stay in their order at the end.
function yearsKey(text) {
  const t = String(text ?? '');
  const ys = (t.match(/(?:19|20)\d\d/g) ?? []).map(Number);
  if (!ys.length) return [2, 0, 0];
  if (/(?:19|20)\d\d\s*[–—-]\s*(?:$|\)|;|,|present|ongoing|till|to date)/i.test(t) || /\((ongoing|thesis submitted)\)/i.test(t)) return [0, -ys[0], 0];
  return [1, -Math.max(...ys), -ys[0]];
}
export function latestFirst(items, textOf = (x) => x) {
  const keyed = (items ?? []).map((x, i) => [yearsKey(textOf(x)), i, x]);
  keyed.sort((a, b) => a[0][0] - b[0][0] || a[0][1] - b[0][1] || a[0][2] - b[0][2] || a[1] - b[1]);
  return keyed.map((k) => k[2]);
}
export const POSTS = ['Principal', 'Vice-Principal', 'Bursar', 'Head of the Department', 'Professor', 'Associate Professor', 'Assistant Professor',
  'Assistant Professor on Contract', 'Guest Lecturer', 'Lecturer', 'Visiting Faculty', 'Postdoctoral Fellow', 'Research Associate',
  'Senior Research Fellow', 'Junior Research Fellow', 'Project Fellow', 'Scientist', 'Higher Secondary School Teacher', 'High School Teacher', 'Teacher'];
// Posts of the college office: the institution only, no department.
export const NO_DEPARTMENT = ['Principal', 'Vice-Principal', 'Bursar'];
export const HEAD_POST = 'Head of the Department';
// A role held inside an institution (IQAC Coordinator, a convener, coordinator or mentor) is not a post: it goes under
// Institutional roles. Two posts written as one ("Assistant Professor & Head") are two rows. The same rule as the
// website's profile_format.is_role and the admin panel's isRolePost.
const ROLE_POSTS = ['iqac coordinator', 'student mentor, ugc stride project'];
const ROLE_WORDS = /\b(coordinator|co-ordinator|convener|convenor|nodal officer|mentor|warden|programme officer|program officer|iqac)\b/i;
const TWO_POSTS = /(&|\band)\s*head\b|^head\s*(&|and\b)/i;
export function isRolePost(text) {
  const t = String(text ?? '').trim();
  return ROLE_POSTS.includes(t.toLowerCase()) || ROLE_WORDS.test(t) || TWO_POSTS.test(t);
}
export function isTwoPosts(text) { return TWO_POSTS.test(String(text ?? '').trim()); }
const POST_SAME = { head: HEAD_POST, 'head of department': HEAD_POST, hod: HEAD_POST, 'vice principal': 'Vice-Principal' };
// "assistant professor" -> "Assistant Professor"; a post not in the list comes back with its capitals put right.
export function canonicalPost(text) {
  const t = String(text ?? '').trim();
  const k = t.toLowerCase().replace(/\s+/g, ' ');
  const hit = POSTS.find((x) => x.toLowerCase() === k) ?? POST_SAME[k];
  return hit ?? smartCase(t);
}
export const needsDepartment = (r) => canonicalPost(r.post) === HEAD_POST;
export const showsDepartment = (r) => !NO_DEPARTMENT.includes(canonicalPost(r.post));

const squash = (t) => String(t ?? '').replace(/[.\s]/g, '').toUpperCase();
// "M.Sc." or "msc" -> "MSc"; a degree not in the lists comes back as written.
export function canonicalDegree(text, level) {
  const t = String(text ?? '').trim();
  if (!t) return '';
  const lists = level && DEGREES[level] ? [DEGREES[level], ...Object.values(DEGREES)] : Object.values(DEGREES);
  for (const list of lists) for (const d of list) if (squash(d) === squash(t)) return d;
  return t;
}
// The level a degree belongs to, for profiles saved before the level was asked.
export function levelOfDegree(text) {
  const t = squash(text);
  for (const [lvl, list] of Object.entries(DEGREES)) if (list.some((d) => squash(d) === t)) return lvl;
  if (/^POSTDOC/.test(t)) return 'postdoc';
  return '';
}

const SMALL = new Set(['and', 'of', 'in', 'the', 'for', 'with', 'to', 'on', 'at', 'by', 'a', 'an', 'or']);
// Short forms that stay in capitals however they are typed.
const ABBR = new Set(['CUSAT', 'IGNOU', 'IISER', 'CSIR', 'ICAR', 'ICMR', 'ICSSR', 'DRDO', 'ISRO', 'NCERT', 'SCERT', 'UGC', 'AICTE', 'NIT', 'IIT',
  'IIM', 'IIIT', 'MGU', 'KTU', 'JNU', 'BHU', 'AMU', 'KUFOS', 'KAU', 'SSUS', 'NAAC', 'HRDC', 'KSCSTE', 'DST', 'DBT', 'SERB', 'CMS', 'MES', 'SNDP',
  'NSS', 'NCC', 'IQAC', 'IGCAR', 'BARC', 'CET', 'TKM', 'NIIST', 'RGCB', 'CMFRI', 'CIFT', 'NIO', 'NITK', 'CUK', 'KKTU', 'SRM', 'VIT', 'IT',
  'UK', 'USA', 'II', 'III', 'IV', 'HOD']);
// "applied physics" or "APPLIED PHYSICS" -> "Applied Physics". Text already in mixed case is left alone.
export function smartCase(text) {
  const t = String(text ?? '').replace(/\s+/g, ' ').trim();
  if (!t || (t !== t.toLowerCase() && t !== t.toUpperCase())) return t;
  const part = (seg) => {
    const bare = seg.replace(/[^\p{L}]/gu, '');
    if (ABBR.has(bare.toUpperCase())) return seg.toUpperCase();
    if (bare.toUpperCase() === 'IISC') return seg.replace(/iisc/i, 'IISc');
    return seg.toLowerCase().replace(/(^|[(./])(\p{L})/gu, (m, x, c) => x + c.toUpperCase());
  };
  return t.split(' ').map((word, i) => {
    if (i > 0 && SMALL.has(word.replace(/[^\p{L}]/gu, '').toLowerCase())) return word.toLowerCase();
    return word.split('-').map(part).join('-');
  }).join(' ');
}

// "MSc, Chemistry (fourth rank)" -> degree MSc, subject Chemistry, distinction "Fourth rank".
// "BA English" and "M.Sc. Physics" are read the same way; "(ongoing)" marks a PhD not yet awarded.
export function parseDegree(text) {
  let t = str(text);
  let ongoing = false;
  let submitted = false;
  let grade = '';
  const marks = [];
  t = t.replace(/\s*\(([^()]*)\)/g, (m, inner) => {
    const v = inner.trim();
    if (ONGOING_RE.test(v)) { ongoing = true; return ''; }
    if (SUBMITTED_RE.test(v)) { submitted = true; return ''; }
    if (!grade && GRADE_RE.test(v)) { grade = canonicalGrade(v); return ''; }
    if (DISTINCTION_RE.test(v)) { marks.push(v); return ''; }
    return m;
  }).trim();
  let [deg, subject] = firstComma(t);
  if (!subject) {
    const m = deg.match(/^(\S+)\s+(.+)$/);
    if (m && levelOfDegree(m[1])) [deg, subject] = [m[1], m[2]];
  }
  subject = subject.replace(/^in\s+/i, '');
  const distinction = marks.map((x, i) => (i ? x : x.charAt(0).toUpperCase() + x.slice(1))).join('; ');
  return { degree: deg, subject, distinction, ongoing, submitted, grade };
}

// "Mahatma Gandhi University, Kottayam" -> university; "St. Thomas College, Pala" -> college;
// "University College, Thiruvananthapuram (University of Kerala)" -> both.
export function splitInstitution(text) {
  const t = str(text);
  const paren = t.match(/^(.*?)\s*\(([^()]*\bUniversity\b[^()]*)\)\s*$/);
  if (paren) return { institution: paren[1].trim(), university: paren[2].trim() };
  const parts = t.split(', ');
  const k = parts.findIndex((x) => /\bUniversity\b|\bBoard\b/i.test(x) && !/^University College\b/i.test(x));
  if (k < 0) return { institution: t, university: '' };
  return { institution: parts.slice(0, k).join(', '), university: parts.slice(k).join(', ') };
}

const endYear = (years) => (String(years ?? '').match(/(19|20)\d\d/g) ?? []).pop() ?? '';
const KEY_STOP = new Set(['and', 'the', 'with', 'university', 'from', 'for']);
// True when an award line already says the same rank or medal for the same degree.
export function awardSaysIt(award, distinction, degree) {
  const a = str(award).toLowerCase();
  const words = str(distinction).toLowerCase().split(/[^\p{L}\p{N}]+/u).filter((w) => w.length > 2 && !KEY_STOP.has(w));
  const alt = { jrf: ['jrf', 'junior'], srf: ['srf', 'senior'] };      // a fellowship is not tied to one degree
  return words.length > 0 && words.every((w) => (alt[w] ?? [w]).some((x) => a.includes(x)))
    && (words.some((w) => alt[w]) || squash(award).includes(squash(degree)));
}
// The award line for a rank or medal won with a degree.
export function distinctionAward(distinction, degree, subject, place, year) {
  const d = str(distinction);
  return `${d.charAt(0).toUpperCase()}${d.slice(1)}, ${[str(degree), str(subject)].filter(Boolean).join(' ')}${str(place) ? `, ${str(place)}` : ''}${str(year) ? ` (${str(year)})` : ''}`;
}
const andList = (xs) => (xs.length < 2 ? xs.join('') : `${xs.slice(0, -1).join(', ')} and ${xs[xs.length - 1]}`);
// An old Education line that only says NET, JRF or SET, e.g. "UGC-NET", "Kerala SET", "CSIR-NET (JRF), rank 218".
function isTestLine(r) {
  if (str(r.level) === 'net') return true;
  const d = str(r.degree);
  const first = d.split(/[\s,(]/)[0];
  return Object.values(TEST_RE).some((re) => re.test(d)) && !['ug', 'pg', 'mphil', 'phd', 'postdoc', 'bed'].includes(levelOfDegree(first));
}
// What the teacher did at a talk, seminar or programme: stored as the key, shown as the label (src/profile_format.py TALK_LABELS).
export const TALK_TYPES = [['invited', 'Invited talk'], ['paper', 'Paper presented'], ['poster', 'Poster presented'], ['resource', 'Resource person'],
  ['chair', 'Session chair'], ['panel', 'Panellist'], ['organised', 'Organiser'], ['attended', 'Participation']];
const TALK_LABEL = Object.fromEntries([...TALK_TYPES, ['training', 'Participation']]);
const talkLabel = (k) => TALK_LABEL[str(k)] ?? str(k);
const talkKey = (label) => (TALK_TYPES.find(([, l]) => l.toLowerCase() === str(label).toLowerCase()) ?? [str(label)])[0];

const YEAR = { kind: 'year', width: 'year' };

// rows: a list of entries, each with these fields. lines: a list of single lines.
export const SECTIONS = [
  { key: 'edu', title: 'Education and qualifications', kind: 'rows', add: 'Add a qualification', required: true,
    help: 'Every degree, in any order: the website lists them latest first. Your postgraduate degree (PG) is required; add UG, MPhil, PhD, BEd and others too. For a PhD not yet awarded, choose Ongoing or Thesis submitted as its status.',
    fields: [
      { key: 'level', label: 'Level', kind: 'select', options: [['', 'Choose the level'], ...FORM_EDU_LEVELS], required: true, redraw: true },
      { key: 'degree', label: 'Degree', kind: 'choice', optionsBy: DEGREES, dependsOn: 'level', required: true, canon: (t, r) => canonicalDegree(t, r.level) },
      { key: 'phd_status', label: 'Status', kind: 'select', options: PHD_STATUS, show: (r) => r.level === 'phd', redraw: true },
      { key: 'subject', label: 'Subject', example: 'Chemistry', tidy: true, required: true },
      { key: 'institution', label: 'College, institution or department', example: 'St. Thomas College, Pala', tidy: true,
        labelFor: (r) => (r.level === 'phd' ? 'Research centre' : null), exampleFor: (r) => (r.level === 'phd' ? 'Research Centre in Chemistry, Newman College' : null),
        requiredFor: (r) => phdOpen(r) },
      { key: 'university', label: 'University or board', example: 'Mahatma Gandhi University', tidy: true, required: true },
      { key: 'from', label: 'From (year)', ...YEAR, required: true },
      { key: 'to', label: 'To (year)', ...YEAR, required: true, help: 'The year you passed.', show: (r) => !phdOngoing(r),
        labelFor: (r) => (phdSubmitted(r) ? 'Thesis submitted in (year)' : null), helpFor: (r) => (phdSubmitted(r) ? '' : null) },
      { key: 'grade', label: 'Class or grade (optional)', kind: 'choice', options: GRADES, blank: 'Not given', show: (r) => r.level !== 'phd' },
      { key: 'distinction', label: 'Rank or medal, if any', example: 'First rank', wide: true, help: 'It is listed under Awards and recognition.' }],
    tests: TESTS },
  { key: 'college_roles', title: 'Institutional roles and responsibilities', kind: 'lines', add: 'Add a role', example: 'Convener, NIRF',
    help: 'Your roles and responsibilities in the college this year: committees, cells, clubs, class teacher and others.' },
  { key: 'exp', title: 'Experience', kind: 'rows', add: 'Add a post', required: true,
    help: 'Every post you have held, each on its own: your present post at Newman College, Head of the Department, Vice-Principal or Bursar if you hold or held them (with their years), and any postdoctoral fellowship. Roles such as IQAC Coordinator or a convener or coordinator go under Institutional roles. The website lists the posts latest first.',
    fields: [
      { key: 'post', label: 'Post', kind: 'choice', options: POSTS, required: true, canon: (t) => canonicalPost(t),
        redraw: (before, after) => showsDepartment({ post: before }) !== showsDepartment({ post: after }) || needsDepartment({ post: before }) !== needsDepartment({ post: after }) },
      { key: 'department', label: 'Department', example: 'Department of Chemistry', tidy: true, show: showsDepartment, requiredFor: needsDepartment },
      { key: 'org', label: 'Institution', example: 'Newman College, Thodupuzha', tidy: true, required: true },
      { key: 'from', label: 'From (year)', ...YEAR, required: true },
      { key: 'to', label: 'To (year)', ...YEAR, help: 'Leave empty if you still hold this post.' }] },
  { key: 'pubs', title: 'Publications', kind: 'rows', add: 'Add a publication',
    help: 'Journal articles, conference papers, books and chapters, in any order: the website lists them latest first, as Authors, Title, Journal or conference, Vol., Year.',
    fields: [
      { key: 'authors', label: 'Authors', example: 'A. Joseph, B. Thomas', required: true, wide: true, help: 'In the order of the paper, separated by commas.' },
      { key: 'title', label: 'Title', required: true, wide: true },
      { key: 'venue', label: 'Journal or conference', example: 'Journal of Molecular Structure', required: true, wide: true,
        help: 'The full name, not a short form. For a book or a chapter: the book\'s title and the publisher.' },
      { key: 'volume', label: 'Volume (optional)', example: '1250', max: 20 },
      { key: 'year', label: 'Year', ...YEAR, required: true }] },
  { key: 'interests', title: 'Research interests', kind: 'lines', add: 'Add an interest', example: 'Organic synthesis' },
  { key: 'projects', title: 'Projects and grants', kind: 'rows', add: 'Add a project',
    fields: [
      { key: 'title', label: 'Project', required: true, wide: true },
      { key: 'agency', label: 'Funding agency', example: 'UGC, KSCSTE, DST' },
      { key: 'amount', label: 'Amount', example: '₹3,50,000' },
      { key: 'from', label: 'From (year)', ...YEAR },
      { key: 'to', label: 'To (year)', ...YEAR }] },
  { key: 'guidance', title: 'Research supervision', kind: 'form',
    help: 'Only if you are a recognised research guide.',
    fields: [
      { key: 'guide', label: 'Recognised research guide?', kind: 'select', options: [['', 'No'], ['yes', 'Yes']] },
      { key: 'university', label: 'University', example: 'Mahatma Gandhi University' },
      { key: 'centre', label: 'Research centre', example: 'Research Centre in Chemistry, Newman College' },
      { key: 'since', label: 'Guide since (year)', ...YEAR },
      { key: 'awarded', label: 'PhDs awarded under you', kind: 'number' },
      { key: 'scholars', label: 'Research scholars at present', kind: 'number' },
      { key: 'other', label: 'Anything else about your research supervision', kind: 'textarea' }] },
  { key: 'awards', title: 'Awards and recognition', kind: 'rows', add: 'Add an award',
    help: 'Awards, ranks, medals, fellowships and other recognition.',
    fields: [
      { key: 'award', label: 'Award or recognition', required: true, wide: true },
      { key: 'by', label: 'Given by', example: 'Kerala State Council for Science' },
      { key: 'year', label: 'Year', ...YEAR }] },
  { key: 'roles', title: 'Memberships and academic roles', kind: 'rows', add: 'Add a role',
    help: 'Professional bodies, editorial boards, reviewer roles, boards of studies.',
    fields: [
      { key: 'role', label: 'Role', example: 'Life member', required: true },
      { key: 'org', label: 'Organisation or journal', example: 'Indian Science Congress Association', wide: true },
      { key: 'from', label: 'From (year)', ...YEAR },
      { key: 'to', label: 'To (year)', ...YEAR }] },
  { key: 'talks', title: 'Talks, seminars and programmes', kind: 'rows', add: 'Add a talk, seminar or programme',
    help: 'Conferences, seminars, workshops, refresher courses and faculty development programmes: those where you spoke and those you attended. The website lists them latest first, as Event, Title of the talk, Your part, Year.',
    fields: [
      { key: 'event', label: 'Conference, seminar or programme', example: 'National Seminar on Graph Theory, Newman College, Thodupuzha', required: true, wide: true,
        help: 'Its name, then the institution and the place.' },
      { key: 'title', label: 'Title of your talk or paper (if any)', wide: true },
      { key: 'type', label: 'Your part', kind: 'choice', options: TALK_TYPES.map(([, l]) => l), required: true },
      { key: 'year', label: 'Year', ...YEAR, required: true }] },
  { key: 'other', title: 'Other activities', kind: 'rows', add: 'Add an activity',
    help: 'Anything else: extension work, courses designed, collaborations.',
    fields: [
      { key: 'activity', label: 'Activity', example: 'Faculty development programme on outcome-based education', required: true, wide: true },
      { key: 'by', label: 'Organised by', example: 'UGC-HRDC, Kariavattom' },
      { key: 'year', label: 'Year', ...YEAR }] },
  { key: 'links', title: 'Academic profiles', kind: 'form',
    fields: [
      { key: 'scholar', label: 'Google Scholar (address)', example: 'https://scholar.google.com/citations?user=…' },
      { key: 'orcid', label: 'ORCID iD', example: '0000-0002-1825-0097' },
      { key: 'scopus', label: 'Scopus author ID', example: '57199404909' },
      { key: 'vidwan', label: 'Vidwan ID', example: '283627' },
      { key: 'web', label: 'Personal website', example: 'https://…' },
      { key: 'cv', label: 'CV (address of a PDF)', example: 'https://…' }] },
];

const str = (v) => String(v ?? '').trim();
const isYear = (v) => /^(19[5-9]\d|20\d\d|2100)$/.test(str(v));

// "2007–2009" -> from 2007, to 2009; "2020–" -> from 2020, to nothing (still going on).
// One year alone is the year of passing for a degree ('to'), and both years for a post or a project ('both').
export function splitYears(text, single = 'from') {
  const t = str(text);
  if (!t) return { from: '', to: '' };
  let m = t.match(/^(\d{4})\s*[–—-]\s*(\d{4})?\s*$/);
  if (m) return { from: m[1], to: m[2] ?? '' };
  m = t.match(/^(\d{4})\s*[–—-]\s*(\d{2})$/);
  if (m) return { from: m[1], to: m[1].slice(0, 2) + m[2] };
  if (/^\d{4}$/.test(t)) return single === 'to' ? { from: '', to: t } : single === 'both' ? { from: t, to: t } : { from: t, to: '' };
  return { from: '', to: t };   // anything else stays as written, in one field, for the teacher to correct
}

export function joinYears(from, to, ongoing = true) {
  const f = str(from);
  const t = str(to);
  if (f && t) return f === t ? f : `${f}–${t}`;
  if (f) return ongoing ? `${f}–` : f;
  return t;
}

const firstComma = (text) => {
  const t = str(text);
  const i = t.indexOf(', ');
  return i < 0 ? [t, ''] : [t.slice(0, i), t.slice(i + 2)];
};

// ---------------------------------------------------------------- stored profile -> form
export function formFromProfile(profile = {}, person = {}) {
  const p = profile && typeof profile === 'object' ? profile : {};
  const rows = (k) => (Array.isArray(p[k]) ? p[k] : []);
  const lines = (k) => (Array.isArray(p[k]) ? p[k].map(str).filter(Boolean) : []);
  return {
    basics: { qualification: str(person.qualification), about: str(p.about), pubs_total: p.pubs_total ? String(p.pubs_total) : '' },
    edu: rows('edu').filter((r) => !isTestLine(r) && !isPostdoc(r)).map((r) => {
      const d = parseDegree(r.degree);
      const y = splitYears(r.years, 'to');
      let level = str(r.level);
      if (!level || level === 'other' || level === 'net') level = levelOfDegree(d.degree) || (level === 'net' ? '' : level);
      const status = level === 'phd' ? (d.submitted ? 'submitted' : d.ongoing ? 'ongoing' : 'awarded') : '';
      const place = splitInstitution(r.institution);
      return { level, degree: canonicalDegree(d.degree, level), phd_status: status, subject: d.subject, institution: place.institution, university: place.university,
        from: y.from || (status === 'ongoing' ? y.to : ''), to: status === 'ongoing' ? '' : y.to, grade: d.grade, distinction: d.distinction };
    }),
    tests: Object.fromEntries(TESTS.map(([k]) => [k, rows('edu').some((r) => TEST_RE[k].test(str(r.degree)) && (isTestLine(r) || k === 'jrf')) ? 'yes' : ''])),
    exp: [...rows('exp').map((r) => {
      const [post, department] = firstComma(r.post);
      const y = splitYears(r.years, 'both');
      return { post: canonicalPost(post), department, org: str(r.org), from: y.from, to: y.to };
    }), ...rows('edu').filter(isPostdoc).map((r) => {       // saved under Education before: now a post
      const [, field] = firstComma(r.degree);
      const y = splitYears(r.years, 'both');
      return { post: 'Postdoctoral Fellow', department: field, org: str(r.institution), from: y.from, to: y.to };
    })],
    interests: lines('interests'),
    pubs: rows('pubs').map((r) => ({ authors: str(r.authors), title: str(r.title), venue: str(r.venue), volume: str(r.volume), year: str(r.year), doi: str(r.doi) })),
    projects: rows('projects').map((r) => {
      const y = splitYears(r.period, 'both');
      return { title: str(r.title), agency: str(r.agency), amount: str(r.amount), from: y.from, to: y.to };
    }),
    guidance: { guide: '', university: '', centre: '', since: '', awarded: '', scholars: '', other: str(p.guidance) },
    awards: lines('awards').map((t) => ({ award: t, by: '', year: '' })),
    roles: lines('roles').map((t) => ({ role: t, org: '', from: '', to: '' })),
    talks: rows('talks').map((r) => ({ event: str(r.event), title: str(r.title), type: talkLabel(r.type), year: str(r.year) || str(r.date) })),
    other: lines('other').map((t) => ({ activity: t, by: '', year: '' })),
    college_roles: lines('college_roles'),
    links: Object.fromEntries(['scholar', 'orcid', 'scopus', 'vidwan', 'web', 'cv'].map((k) => [k, str(p.links?.[k])])),
  };
}

// ---------------------------------------------------------------- form -> stored profile
const filled = (r, keys) => keys.some((k) => str(r[k]));
const withYear = (text, year) => (str(year) ? `${text} (${str(year)})` : text);

export function profileFromForm(f) {
  const p = {};
  const b = f.basics ?? {};
  if (str(b.about)) p.about = str(b.about);
  const cr = (f.college_roles ?? []).map(str).filter(Boolean);
  if (cr.length) p.college_roles = cr;
  const eduRows = (f.edu ?? []).filter((r) => filled(r, ['degree', 'subject', 'institution', 'university', 'from', 'to', 'distinction']));
  const edu = latestFirst(eduRows.map((r) => {
    const open = phdOpen(r);
    const grade = str(r.level) !== 'phd' && str(r.grade) ? ` (${canonicalGrade(r.grade)})` : '';
    return {
      level: str(r.level) || 'other',
      degree: [canonicalDegree(r.degree, r.level), smartCase(r.subject)].filter(Boolean).join(', ') + grade + (open ? ` (${PHD_NOTE[r.phd_status]})` : ''),
      institution: [smartCase(r.institution), smartCase(r.university)].filter(Boolean).join(', '),
      years: phdOngoing(r) ? joinYears(r.from, '', true) : joinYears(r.from, r.to, true),
    };
  }), (r) => `${r.years} ${r.degree}`);
  const passed = TESTS.filter(([k]) => f.tests?.[k] === 'yes').map(([k]) => TEST_NAMES[k]);
  if (passed.length) edu.push({ level: 'net', degree: andList(passed), institution: '', years: '' });
  if (edu.length) p.edu = edu;
  const exp = latestFirst((f.exp ?? []).filter((r) => filled(r, ['post', 'department', 'org', 'from', 'to'])).map((r) => ({
    post: canonicalPost(r.post) === HEAD_POST && str(r.department) ? `Head, ${smartCase(r.department)}`      // Head, Department of Hindi
      : [canonicalPost(r.post), showsDepartment(r) ? smartCase(r.department) : ''].filter(Boolean).join(', '),
    org: smartCase(r.org),
    years: joinYears(r.from, r.to, true),
  })), (r) => r.years);
  if (exp.length) p.exp = exp;
  const interests = (f.interests ?? []).map(str).filter(Boolean);
  if (interests.length) p.interests = interests;
  const pubs = (f.pubs ?? []).filter((r) => filled(r, ['authors', 'title', 'venue', 'volume', 'year'])).map((r) => {
    const out = { authors: str(r.authors), title: str(r.title), venue: str(r.venue), volume: str(r.volume).replace(/^vol(ume)?\.?\s*/i, ''), year: str(r.year) };
    if (str(r.doi)) out.doi = str(r.doi).replace(/^https?:\/\/(dx\.)?doi\.org\//i, '');
    return out;
  });
  if (pubs.length) p.pubs = pubs;
  const total = Number(str(b.pubs_total));
  if (Number.isInteger(total) && total > 0) p.pubs_total = total;
  const projects = (f.projects ?? []).filter((r) => filled(r, ['title', 'agency', 'amount', 'from', 'to'])).map((r) => ({
    title: str(r.title), agency: str(r.agency), amount: str(r.amount), period: joinYears(r.from, r.to, true),
  }));
  if (projects.length) p.projects = projects;
  const g = f.guidance ?? {};
  const parts = [];
  if (g.guide === 'yes') {
    let s = 'Research guide' + (str(g.university) ? `, ${str(g.university)}` : '') + (str(g.since) ? `, since ${str(g.since)}` : '') + '.';
    if (str(g.centre)) s += ` Research centre: ${str(g.centre)}.`;
    parts.push(s);
    if (str(g.awarded) && Number(g.awarded) > 0) parts.push(`PhDs awarded: ${Number(g.awarded)}.`);
    if (str(g.scholars) && Number(g.scholars) > 0) parts.push(`Research scholars at present: ${Number(g.scholars)}.`);
  }
  if (str(g.other)) parts.push(str(g.other));
  if (parts.length) p.guidance = parts.join(' ');
  const awards = (f.awards ?? []).filter((r) => filled(r, ['award', 'by'])).map((r) => withYear([str(r.award), str(r.by)].filter(Boolean).join(', '), r.year));
  for (const r of eduRows) {      // a rank or medal written with a degree is shown under Awards and recognition
    if (!str(r.distinction)) continue;
    const degree = canonicalDegree(r.degree, r.level);
    if (awards.some((a) => awardSaysIt(a, r.distinction, degree))) continue;
    awards.push(distinctionAward(r.distinction, degree, smartCase(r.subject), smartCase(r.university) || smartCase(r.institution), str(r.to) || endYear(r.from)));
  }
  if (awards.length) p.awards = awards;
  const roles = (f.roles ?? []).filter((r) => filled(r, ['role', 'org'])).map((r) => {
    const y = joinYears(r.from, r.to, true);
    return [str(r.role), str(r.org)].filter(Boolean).join(', ') + (y ? ` (${y})` : '');
  });
  if (roles.length) p.roles = roles;
  const talks = (f.talks ?? []).filter((r) => filled(r, ['title', 'event', 'year'])).map((r) => ({
    event: str(r.event), title: str(r.title), type: talkKey(r.type), year: str(r.year),
  }));
  if (talks.length) p.talks = talks;
  const other = (f.other ?? []).filter((r) => filled(r, ['activity', 'by'])).map((r) => withYear([str(r.activity), str(r.by)].filter(Boolean).join(', '), r.year));
  if (other.length) p.other = other;
  const links = Object.fromEntries(Object.entries(f.links ?? {}).map(([k, v]) => [k, str(v)]).filter(([, v]) => v));
  if (Object.keys(links).length) p.links = links;
  return p;
}

// ---------------------------------------------------------------- checks before submitting
const LINK_RULES = {
  scholar: /^(https?:\/\/[^\s"'<>]+|[A-Za-z0-9_-]{6,40})$/,
  orcid: /^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/,
  scopus: /^[A-Za-z0-9-]{1,30}$/,
  vidwan: /^[0-9]{1,12}$/,
  web: /^https?:\/\/[^\s"'<>]+$/,
  cv: /^https?:\/\/[^\s"'<>]+$/,
};

// Problems that would keep the profile from being shown correctly, each with where it is.
export function problems(f) {
  const out = [];
  for (const s of SECTIONS) {
    if (s.kind === 'rows') {
      const used = (f[s.key] ?? []).filter((r) => s.fields.some((fd) => fd.kind !== 'select' && fd.kind !== 'check' && str(r[fd.key])));
      if (s.key === 'edu' && !used.some((r) => str(r.level) === 'pg')) {
        out.push({ section: s.key, message: 'Add your postgraduate degree (PG): choose Postgraduate (PG) as the level.' });
      } else if (s.required && !used.length) {
        out.push({ section: s.key, message: 'Add at least one post, such as your present one.' });
      }
      for (const [k, label] of s.tests ?? []) {
        if (!['yes', 'no'].includes(f.tests?.[k])) out.push({ section: s.key, field: k, message: `Answer yes or no: ${label.split(' (')[0]}.` });
      }
      (f[s.key] ?? []).forEach((r, i) => {
        const any = s.fields.some((fd) => fd.kind !== 'select' && fd.kind !== 'check' && str(r[fd.key]));
        if (!any) return;
        for (const fd of s.fields) {
          if (fd.show && !fd.show(r)) continue;
          const v = str(r[fd.key]);
          let need = fd.required;
          if (s.key === 'edu' && fd.key === 'subject') need = NEEDS_SUBJECT.includes(str(r.level));
          if (s.key === 'edu' && fd.key === 'university') need = str(r.level) !== 'postdoc';
          if (fd.requiredFor) need = fd.requiredFor(r);
          const label = fd.labelFor?.(r) ?? fd.label;
          if (need && !v) out.push({ section: s.key, row: i, field: fd.key, message: fd.kind === 'select' || fd.kind === 'choice' ? `Choose the ${label.toLowerCase()}.` : `${label} is needed.` });
          if (fd.kind === 'year' && v && !isYear(v)) out.push({ section: s.key, row: i, field: fd.key, message: 'Write the year with four digits, for example 2019.' });
        }

        if (s.key === 'exp' && isRolePost(r.post)) {
          out.push({ section: s.key, row: i, field: 'post', message: isTwoPosts(r.post)
            ? `“${str(r.post)}” is two posts. Add each as a post of its own: for example Assistant Professor, and Head of the Department with its years.`
            : `“${str(r.post)}” is a role in the college, not a post. Add it under Institutional roles; Experience is for posts such as Assistant Professor or Head of the Department.` });
        }
        if (['edu', 'exp', 'projects', 'roles'].includes(s.key) && isYear(r.from) && isYear(r.to) && Number(r.from) > Number(r.to) && !phdOngoing(r)) {
          out.push({ section: s.key, row: i, field: 'to', message: 'The end year comes before the start year.' });
        }
      });
    } else if (s.key === 'guidance') {
      const g = f.guidance ?? {};
      if (str(g.since) && !isYear(g.since)) out.push({ section: 'guidance', field: 'since', message: 'Write the year with four digits, for example 2019.' });
      for (const k of ['awarded', 'scholars']) {
        if (str(g[k]) && !/^\d{1,3}$/.test(str(g[k]))) out.push({ section: 'guidance', field: k, message: 'Write a number, for example 3.' });
      }
    } else if (s.key === 'links') {
      for (const [k, re] of Object.entries(LINK_RULES)) {
        const v = str(f.links?.[k]);
        if (v && !re.test(v)) out.push({ section: 'links', field: k, message: k === 'orcid' ? 'An ORCID iD looks like 0000-0002-1825-0097.' : 'This does not look right. Copy the address from your browser.' });
      }
    }
  }
  const total = str(f.basics?.pubs_total);
  if (total && !/^\d{1,4}$/.test(total)) out.push({ section: 'pubs', field: 'pubs_total', message: 'Write a number, for example 25.' });
  return out;
}
