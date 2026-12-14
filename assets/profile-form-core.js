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
export const TESTS = [['net', 'NET (UGC or CSIR)'], ['set', 'SET (State Eligibility Test)'], ['jrf', 'JRF (Junior Research Fellowship)']];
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

// Education, Experience and roles written one way (as profile_format.py tidy_entry does on the site, 14 December 2026):
// a capital on every word of a name but the small ones, words in brackets or quotes left as typed; a space after every
// comma; no full stop at the end; in Education and Experience "Newman College Thodupuzha" without a comma.
const SMALL_WORDS = new Set([...SMALL, 'from', 'under', 'as', 'via', 'into', 'onto', 'upon', 'over', 'per', 'than', 'about', 'between',
  'among', 'across', 'through', 'towards', 'toward', 'nor', 'but']);
const KEEP_STOP = new Set(['ltd', 'co', 'inc', 'pvt', 'st', 'dr', 'no', 'jr', 'sr', 'dept', 'govt', 'corp', 'bros', 'univ', 'inst', 'rev', 'fr', 'prof']);
const PLACE_WORD = /^(?:university|college|institute|school|board|council|academy|seminary|polytechnic)$/;
// A role keeps the teacher's wording; only a name in it gets its capitals ("Mahatma gandhi university" -> "Mahatma Gandhi
// University"): a small-letter word between a word with a capital and a word with a capital or an institution word, then
// an institution word after a word with a capital (not after the line's first word). As profile_format.places_case.
export function placesCase(text) {
  const words = String(text ?? '').split(' ');
  const core = (w) => w.replace(/[^\p{L}\p{N}_]/gu, '');
  const up = (w) => /^[^\p{L}\p{N}_([]*\p{Lu}/u.test(w ?? '');
  const place = (w) => PLACE_WORD.test(core(w));
  const joined = (w) => !/[,;:)]$/.test(w);
  const cap = (i) => {
    const w = words[i];
    if (/^[([]/.test(w)) return;
    words[i] = w.replace(/^([^\p{L}\p{N}_]*)([\p{L}\p{N}_])/u, (m, a, c) => a + c.toUpperCase());
  };
  for (let i = 1; i < words.length - 1; i += 1) {
    const c = core(words[i]);
    if (c && c === c.toLowerCase() && /^\p{L}+$/u.test(c) && !SMALL_WORDS.has(c) && !place(words[i])
      && up(words[i - 1]) && (up(words[i + 1]) || place(words[i + 1])) && joined(words[i - 1]) && joined(words[i])) cap(i);
  }
  for (let i = 2; i < words.length; i += 1) if (place(words[i]) && up(words[i - 1]) && joined(words[i - 1])) cap(i);
  return words.join(' ');
}
function capWord(w, first) {
  const m = w.match(/^([^\p{L}\p{N}_]*)([\p{L}\p{N}_.'’-]*)(.*)$/u);
  const [, lead, core, tail] = m;
  if (!core || !/^\p{L}/u.test(core) || core !== core.toLowerCase()) return w;
  if (ABBR.has(core.replace(/\.$/, '').toUpperCase())) return lead + core.toUpperCase() + tail;
  if (!first && SMALL_WORDS.has(core)) return w;
  return lead + core.charAt(0).toUpperCase() + core.slice(1) + tail;
}
export function nameCase(text, start = true) {
  let t = String(text ?? '');
  if (t === t.toUpperCase() && /[A-Z]{3}/.test(t) && !/^[A-Z0-9 .,&()/-]{1,12}$/.test(t)) t = t.toLowerCase();
  let depth = 0;
  let quote = false;
  let first = start;
  return t.split(' ').map((w) => {
    const out = depth === 0 && !quote && w && !/^[([]/.test(w) ? capWord(w, first) : w;
    depth = Math.max(0, depth + (w.match(/\(/g) ?? []).length - (w.match(/\)/g) ?? []).length);
    if ((w.match(/"/g) ?? []).length % 2 || (/^['‘]/.test(w) && !/['’]$/.test(w)) || (/['’]$/.test(w) && !/^['‘]/.test(w) && w.length > 1 && quote)) quote = !quote;
    first = first && !w;
    return out;
  }).join(' ');
}
export function tidyEntry(text, kase = '', college = false) {
  let t = String(text ?? '').replace(/\s+/g, ' ').trim();
  if (!t) return t;
  t = t.replace(/\s*,(\s*,)+/g, ',').replace(/\s+,/g, ',').replace(/,(?=[^\s\d])/g, ', ');
  t = t.replace(/\.\s*(\([^()]*\d{4}[^()]*\))$/, ' $1');
  if (/[)\]"”’]\.$/.test(t)) t = t.slice(0, -1);
  const m = t.match(/([\p{L}\p{N}_’']+)\.$/u);
  if (m && !(KEEP_STOP.has(m[1].toLowerCase()) || m[1].length === 1 || /\.[\p{L}\p{N}_]+\.$/u.test(t))) t = t.slice(0, -1);
  if (kase === 'name') t = nameCase(t);
  else if (kase === 'places') t = placesCase(t);
  if (college) t = t.replace(/\bNewman College\s*,\s*Thodupuzha\b/gi, 'Newman College Thodupuzha');
  return t;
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

// The kind of programme (src/profile_format.py TALK_KINDS and KIND_WORDS say the same): stored as the key, or as
// typed under "Other". The website adds it after the event in brackets when the event's name does not say it.
export const TALK_KINDS = [['conference', 'Conference'], ['seminar', 'Seminar'], ['webinar', 'Webinar'], ['symposium', 'Symposium'],
  ['workshop', 'Workshop'], ['fdp', 'Faculty Development Programme (FDP)'], ['fip', 'Faculty Induction Programme (FIP)'],
  ['refresher', 'Refresher Course'], ['orientation', 'Orientation Programme'], ['stc', 'Short-Term Course'], ['training', 'Training programme'],
  ['summer', 'Summer school'], ['winter', 'Winter school'], ['certificate', 'Certificate course'], ['online', 'Online course (SWAYAM, NPTEL, MOOC)'],
  ['panel', 'Panel discussion'], ['talk', 'Invited lecture or talk']];
const KIND_WORDS = { conference: /conference|congress|summit/i, seminar: /seminar/i, webinar: /webinar|web seminar/i, symposium: /symposium/i,
  workshop: /workshop/i, fdp: /faculty development|\bFDP\b/i, fip: /induction|\bFIP\b/i, refresher: /refresher/i, orientation: /orientation/i,
  stc: /short[- ]term|\bSTC\b/i, training: /training/i, summer: /summer school/i, winter: /winter school/i, certificate: /certificate course/i,
  online: /\bMOOC\b|SWAYAM|NPTEL|online course|coursera/i, panel: /panel/i };
const GUESS = ['online', 'refresher', 'fip', 'orientation', 'fdp', 'stc', 'webinar', 'symposium', 'seminar', 'conference', 'workshop', 'summer', 'winter', 'certificate', 'training', 'panel'];
export const guessKind = (event) => GUESS.find((k) => KIND_WORDS[k].test(str(event))) ?? '';
const kindLabel = (k) => (TALK_KINDS.find(([key]) => key === str(k)) ?? [null, str(k)])[1];
const kindKey = (label) => (TALK_KINDS.find(([, l]) => l.toLowerCase() === str(label).toLowerCase()) ?? [str(label)])[0];

// Research supervision (src/profile_format.py guidance_items shows it as bullet points)
export const SCHOLAR_STATUS = [['ongoing', 'Working on the thesis'], ['submitted', 'Thesis submitted'], ['awarded', 'PhD awarded']];
export const SCHOLAR_MODE = [['', 'Not given'], ['full-time', 'Full-time'], ['part-time', 'Part-time']];
// A paragraph -> its sentences (initials and titles such as "Sr." kept whole): an older supervision paragraph
export function sentences(text) {
  const out = [];
  for (const part of str(text).replace(/\s+/g, ' ').split(/(?<=[.!?])\s+(?=[A-Z0-9(])/)) {
    if (out.length && /(?:^|[\s(])(?:[A-Z]|Sr|Dr|Fr|Mr|Mrs|Ms|Prof|Rev|St|No|Vol|Smt|Sri|Shri|Mt)\.$/.test(out[out.length - 1])) out[out.length - 1] += ` ${part}`;
    else if (part) out.push(part);
  }
  return out;
}

const YEAR = { kind: 'year', width: 'year' };

// rows: a list of entries, each with these fields. lines: a list of single lines.
export const SECTIONS = [
  { key: 'edu', title: 'Education', kind: 'rows', add: 'Add a qualification', required: true,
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
  },
  { key: 'quals', title: 'Qualifying examinations', kind: 'tests', tests: TESTS, required: true,
    help: 'NET, SET and JRF are not degrees, so the website lists them on their own, under Qualifying examinations: only the names, no subject or year. Yes or no is enough.' },
  { key: 'college_roles', title: 'Institutional roles and responsibilities', kind: 'lines', add: 'Add a role', example: 'Convener, NIRF',
    help: 'Roles you hold inside Newman College this year: committees, cells and clubs, IQAC, NSS, NCC, class teacher, coordinator or convener. Roles for a university, another college or a professional body go under Academic roles and memberships, further down.' },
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
  { key: 'guidance', title: 'Research supervision', kind: 'guidance',
    help: 'If you are a recognised research guide, give the university and the research centre, and list your PhD scholars: those working now, those who have submitted the thesis and those awarded. The website shows it as points, with the number of scholars. Where the college\'s list of research scholars (the Research page) names you as guide, your page shows your scholars from that list: if it is wrong or incomplete, list them here and the office will correct it.',
    fields: [
      { key: 'guide', label: 'Are you a recognised research guide?', kind: 'select', options: [['', 'No'], ['yes', 'Yes']], redraw: true },
      { key: 'subject', label: 'Research guide in (subject)', example: 'Chemistry', tidy: true, show: (g) => g.guide === 'yes' },
      { key: 'university', label: 'University', example: 'Mahatma Gandhi University, Kottayam', tidy: true, show: (g) => g.guide === 'yes', requiredFor: (g) => g.guide === 'yes' },
      { key: 'centre', label: 'Research centre', example: 'Department of Chemistry, Newman College, Thodupuzha', tidy: true, wide: true, show: (g) => g.guide === 'yes', requiredFor: (g) => g.guide === 'yes' },
      { key: 'since', label: 'Guide since (year)', ...YEAR, show: (g) => g.guide === 'yes' }],
    scholars: { key: 'scholars', title: 'Research scholars', rowLabel: 'Scholar', add: 'Add a scholar',
      fields: [
        { key: 'name', label: 'Name of the scholar', example: 'Meenu Eldhose', required: true, wide: true, tidy: true },
        { key: 'status', label: 'Where the PhD stands', kind: 'select', options: SCHOLAR_STATUS, redraw: true },
        { key: 'mode', label: 'Full-time or part-time', kind: 'select', options: SCHOLAR_MODE },
        // working now: the year started; thesis submitted or PhD awarded: that year
        { key: 'year', label: 'Year started', ...YEAR,
          labelFor: (r) => ({ submitted: 'Year the thesis was submitted', awarded: 'Year the PhD was awarded' }[str(r.status)] ?? null) }] },
    other: { key: 'other', title: 'Other supervision', add: 'Add a line', example: '14 MA dissertations supervised' } },
  { key: 'awards', title: 'Awards and recognition', kind: 'rows', add: 'Add an award',
    help: 'Awards, ranks, medals, fellowships and other recognition.',
    fields: [
      { key: 'award', label: 'Award or recognition', required: true, wide: true },
      { key: 'by', label: 'Given by', example: 'Kerala State Council for Science' },
      { key: 'year', label: 'Year', ...YEAR }] },
  { key: 'roles', title: 'Academic roles and memberships', kind: 'rows', add: 'Add a role',
    help: 'Roles beyond Newman College: for a university (Board of Studies, examiner, question paper setter, chairman or member of a valuation camp), academic duties for other institutions (external examiner, expert committee, inspection commission, resource panel), professional bodies, editorial boards and reviewer roles. Roles inside Newman College go under Institutional roles and responsibilities.',
    fields: [
      { key: 'role', label: 'Role', example: 'Member, Board of Studies in Chemistry (UG)', required: true },
      { key: 'org', label: 'University, institution, body or journal', example: 'Mahatma Gandhi University, Kottayam', wide: true },
      { key: 'from', label: 'From (year)', ...YEAR },
      { key: 'to', label: 'To (year)', ...YEAR }] },
  { key: 'talks', title: 'Talks, seminars and programmes', kind: 'rows', add: 'Add a talk, seminar or programme',
    help: 'Conferences, seminars, workshops, refresher courses and faculty development programmes: those where you spoke and those you attended. The website lists them latest first, as Event, Title of the talk, Your part, Year.',
    fields: [
      { key: 'event', label: 'Conference, seminar or programme', example: 'National Seminar on Graph Theory, Newman College, Thodupuzha', required: true, wide: true,
        help: 'Its name, then the institution and the place.' },
      { key: 'kind', label: 'Kind of programme', kind: 'choice', options: TALK_KINDS.map(([, l]) => l), required: true },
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
      { key: 'web', label: 'Personal website', example: 'https://…' }] },   // the CV is sent as a PDF in a card of its own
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

// Research supervision as stored -> the form: an older paragraph comes in as lines under Other supervision.
function guidanceForm(g) {
  if (g && typeof g === 'object' && !Array.isArray(g)) {
    return { guide: g.guide ? 'yes' : '', subject: str(g.subject), university: str(g.university), centre: str(g.centre), since: str(g.since),
      scholars: (Array.isArray(g.scholars) ? g.scholars : []).map((r) => ({ name: str(r?.name), status: str(r?.status) || 'ongoing', mode: str(r?.mode), year: str(r?.year) })),
      other: (Array.isArray(g.other) ? g.other : []).map(str).filter(Boolean) };
  }
  return { guide: '', subject: '', university: '', centre: '', since: '', scholars: [], other: sentences(g) };
}

// A draft saved before these sections changed (7 December 2026): supervision as counts and a paragraph, no kinds of
// programme. Brought up to date, keeping everything the teacher had typed.
export function upgradeForm(form, profile = {}, person = {}) {
  const g = form.guidance && typeof form.guidance === 'object' ? form.guidance : {};
  if (!Array.isArray(g.scholars) || !Array.isArray(g.other)) {
    const other = [...(Array.isArray(g.other) ? g.other : sentences(g.other))];
    const n = (v) => (/^\d{1,3}$/.test(str(v)) && Number(v) > 0 ? Number(v) : 0);
    if (n(g.awarded)) other.push(`PhDs awarded: ${n(g.awarded)}.`);
    if (!Array.isArray(g.scholars) && n(g.scholars)) other.push(`Research scholars at present: ${n(g.scholars)}.`);
    form.guidance = { guide: g.guide === 'yes' ? 'yes' : '', subject: str(g.subject), university: str(g.university), centre: str(g.centre),
      since: str(g.since), scholars: Array.isArray(g.scholars) ? g.scholars : [], other };
  }
  for (const t of Array.isArray(form.talks) ? form.talks : []) if (t && !str(t.kind)) t.kind = kindLabel(guessKind(t.event));
  return form;
}

// Older lines open in the one shape the website shows (profile_format.degree_row): the notes the form does not ask for
// (a fellowship, the thesis, the guide, a specialisation) are left out of the subject; a centre written as the subject
// ("MPhil, Centre for Historical Studies") is where it was taken; the college and university lose any note after them.
const CENTRE_RE = /^(?:centre|center|department|school|institute|research centre)\b/i;
const PLACE_NOTE = /\s+—\s+.*$|\s*[—–-]\s*thesis\b.*$|\s*\((?:advis[eo]r|guide|supervisor|thesis)\b[^()]*\)/gi;
const trimComma = (t) => String(t ?? '').replace(/^[\s,]+|[\s,]+$/g, '');
export const cleanPlace = (t) => trimComma(str(t).replace(PLACE_NOTE, ''));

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
      // a PhD with no note and its years still running ("2019–") is ongoing
      const open = /^(?:19|20)\d\d\s*–$/.test(str(r.years));
      const status = level === 'phd' ? (d.submitted ? 'submitted' : d.ongoing || open ? 'ongoing' : 'awarded') : '';
      let subject = trimComma(d.subject.replace(/\s*\([^()]*\)/g, ''));   // other notes are left out
      const place = splitInstitution(cleanPlace(r.institution));
      if (CENTRE_RE.test(subject)) {                    // "MPhil, Centre for Historical Studies": where, not the subject
        place.institution = place.institution ? `${subject}, ${place.institution}` : subject;
        subject = '';
      }
      return { level, degree: canonicalDegree(d.degree, level), phd_status: status, subject, institution: place.institution, university: place.university,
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
    guidance: guidanceForm(p.guidance),
    awards: lines('awards').map((t) => ({ award: t, by: '', year: '' })),
    roles: lines('roles').map((t) => ({ role: t, org: '', from: '', to: '' })),
    talks: rows('talks').map((r) => ({ event: str(r.event), kind: kindLabel(str(r.kind) || guessKind(r.event)), title: str(r.title), type: talkLabel(r.type), year: str(r.year) || str(r.date) })),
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
  const cr = (f.college_roles ?? []).map((x) => tidyEntry(x, 'places')).filter(Boolean);
  if (cr.length) p.college_roles = cr;
  const eduRows = (f.edu ?? []).filter((r) => filled(r, ['degree', 'subject', 'institution', 'university', 'from', 'to', 'distinction']));
  const edu = latestFirst(eduRows.map((r) => {
    const open = phdOpen(r);
    const grade = str(r.level) !== 'phd' && str(r.grade) ? ` (${canonicalGrade(r.grade)})` : '';
    return {
      level: str(r.level) || 'other',
      degree: tidyEntry([canonicalDegree(r.degree, r.level), smartCase(r.subject)].filter(Boolean).join(', '), 'name') + grade + (open ? ` (${PHD_NOTE[r.phd_status]})` : ''),
      institution: tidyEntry([smartCase(r.institution), smartCase(r.university)].filter(Boolean).join(', '), 'name', true),
      years: phdOngoing(r) ? joinYears(r.from, '', true) : joinYears(r.from, r.to, true),
    };
  }), (r) => `${r.years} ${r.degree}`);
  // Qualifying examinations: the names only, in one line ("NET, SET and JRF"), no details
  const passed = TESTS.filter(([k]) => f.tests?.[k] === 'yes').map(([k]) => TEST_NAMES[k]);
  if (passed.length) edu.push({ level: 'net', degree: andList(passed), institution: '', years: '' });
  if (edu.length) p.edu = edu;
  const exp = latestFirst((f.exp ?? []).filter((r) => filled(r, ['post', 'department', 'org', 'from', 'to'])).map((r) => ({
    post: tidyEntry(canonicalPost(r.post) === HEAD_POST && str(r.department) ? `Head, ${smartCase(r.department)}`      // Head, Department of Hindi
      : [canonicalPost(r.post), showsDepartment(r) ? smartCase(r.department) : ''].filter(Boolean).join(', '), 'name', true),
    org: tidyEntry(smartCase(r.org), 'name', true),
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
  const guide = g.guide === 'yes';
  const scholars = guide ? (Array.isArray(g.scholars) ? g.scholars : []).filter((r) => str(r?.name)).map((r) => {
    const out = { name: smartCase(r.name), status: str(r.status) || 'ongoing' };
    if (str(r.mode)) out.mode = str(r.mode);
    if (str(r.year)) out.year = str(r.year);
    return out;
  }) : [];
  const gOther = (Array.isArray(g.other) ? g.other : sentences(g.other)).map(str).filter(Boolean);
  if (guide || gOther.length) {
    const out = {};
    if (guide) {
      out.guide = true;
      for (const k of ['subject', 'university', 'centre']) if (str(g[k])) out[k] = smartCase(g[k]);
      if (str(g.since)) out.since = str(g.since);
      if (scholars.length) out.scholars = scholars;
    }
    if (gOther.length) out.other = gOther;
    p.guidance = out;
  }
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
    return tidyEntry([str(r.role), str(r.org)].filter(Boolean).join(', '), 'places') + (y ? ` (${y})` : '');
  });
  if (roles.length) p.roles = roles;
  const talks = (f.talks ?? []).filter((r) => filled(r, ['title', 'event', 'year'])).map((r) => {
    const t = { event: str(r.event), title: str(r.title), type: talkKey(r.type), year: str(r.year) };
    if (str(r.kind)) t.kind = kindKey(r.kind);
    return t;
  });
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
  cv: /^(https?:\/\/[^\s"'<>]+|people\/\d{4}\/[a-z0-9][a-z0-9-]*\.pdf)$/,   // set by the college office, never typed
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
    } else if (s.kind === 'tests') {
      for (const [k, label] of s.tests) {
        if (!['yes', 'no'].includes(f.tests?.[k])) out.push({ section: s.key, field: k, message: `Answer yes or no: ${label.split(' (')[0]}.` });
      }
    } else if (s.kind === 'guidance') {
      const g = f.guidance ?? {};
      if (g.guide === 'yes') {
        for (const fd of s.fields) {
          if (fd.requiredFor?.(g) && !str(g[fd.key])) out.push({ section: s.key, field: fd.key, message: `${fd.label} is needed.` });
        }
        if (str(g.since) && !isYear(g.since)) out.push({ section: s.key, field: 'since', message: 'Write the year with four digits, for example 2019.' });
        (Array.isArray(g.scholars) ? g.scholars : []).forEach((r, i) => {
          if (!str(r.name) && !str(r.year)) return;
          if (!str(r.name)) out.push({ section: s.key, row: i, field: 'name', message: 'Name of the scholar is needed.' });
          if (str(r.year) && !isYear(r.year)) out.push({ section: s.key, row: i, field: 'year', message: 'Write the year with four digits, for example 2019.' });
        });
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
