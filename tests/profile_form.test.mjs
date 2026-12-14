// Tests for the teacher's profile form: run with  node --test tests/profile_form.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import * as F from '../src/assets/profile-form-core.js';

test('years: split and joined again', () => {
  assert.deepEqual(F.splitYears('2007–2009'), { from: '2007', to: '2009' });
  assert.deepEqual(F.splitYears('2020–'), { from: '2020', to: '' });
  assert.deepEqual(F.splitYears('2015', 'to'), { from: '', to: '2015' });
  assert.deepEqual(F.splitYears('2010-11'), { from: '2010', to: '2011' });
  assert.equal(F.joinYears('2007', '2009'), '2007–2009');
  assert.equal(F.joinYears('2020', ''), '2020–');
  assert.equal(F.joinYears('', '2015'), '2015');
  assert.equal(F.joinYears('2015', '2015'), '2015');
});

test('a profile comes back unchanged after going through the form', () => {
  const p = {
    about: 'Teaches chemistry.',
    edu: [{ level: 'phd', degree: 'PhD, Chemistry', institution: 'Mahatma Gandhi University', years: '2010–2015' },
      { level: 'pg', degree: 'MSc, Chemistry', institution: "St. Thomas College, Pala", years: '2009' }],
    exp: [{ post: 'Assistant Professor, Department of Chemistry', org: 'Newman College, Thodupuzha', years: '2016–' }],
    interests: ['Green chemistry'],
    pubs: [{ authors: 'A. B', title: 'On X', venue: 'Journal of Chemistry', volume: '12', year: '2020', doi: '10.1000/xyz' }],
    pubs_total: 12,
    projects: [{ title: 'Minor project', agency: 'UGC', amount: '₹1,00,000', period: '2017–2019' }],
    guidance: 'Research guide, MG University.',
    awards: ['Best teacher award (2019)'],
    roles: ['Life member, ISCA'],
    talks: [{ event: 'National Seminar on Catalysis, Kottayam', title: 'Green catalysts', type: 'invited', year: '2021' }],
    other: ['FDP on OBE, UGC-HRDC (2022)'],
    college_roles: ['Convener, NIRF'],
    links: { orcid: '0000-0002-1825-0097', scholar: 'https://scholar.google.com/citations?user=abc' },
  };
  const form = F.formFromProfile(p, { qualification: 'MSc, PhD' });
  assert.equal(form.basics.qualification, 'MSc, PhD');
  assert.equal(form.edu[0].degree, 'PhD');
  assert.equal(form.edu[0].subject, 'Chemistry');
  assert.equal(form.edu[1].to, '2009');
  assert.equal(form.exp[0].department, 'Department of Chemistry');
  // the same, except: an older supervision paragraph becomes points, and a talk gains its kind of programme
  // ... and "Newman College, Thodupuzha" is written without the comma in Experience (tidyEntry)
  assert.deepEqual(F.profileFromForm(form), { ...p, guidance: { other: ['Research guide, MG University.'] },
    talks: [{ ...p.talks[0], kind: 'seminar' }], exp: [{ ...p.exp[0], org: 'Newman College Thodupuzha' }] });
  // what the teacher must still give before sending: the PG start year and university, and the three yes-or-no questions
  assert.deepEqual(F.problems(form).map((x) => `${x.section}.${x.field}`).sort(),
    ['edu.from', 'quals.jrf', 'quals.net', 'quals.set', 'edu.university'].sort());
  form.edu[1].from = '2007'; form.edu[1].university = 'Mahatma Gandhi University';
  form.tests = { net: 'yes', jrf: 'no', set: 'no' };
  assert.deepEqual(F.problems(form), []);
  const q = F.profileFromForm(form);
  assert.equal(q.edu[1].institution, 'St. Thomas College, Pala, Mahatma Gandhi University');
  assert.deepEqual(q.edu[2], { level: 'net', degree: 'NET', institution: '', years: '' });
});

test('every profile on the website goes through the form without losing anything', { skip: !existsSync('/tmp/profiles.json') }, () => {
  const all = JSON.parse(readFileSync('/tmp/profiles.json', 'utf8'));
  const testLine = (d) => /\bNET\b|\b(K-?)?SET\b|\bSLET\b|\bJRF\b/.test(d) && !/^(Ph\.?\s?D|M\.?\s?Phil|[BM]\.?\s?[A-Za-z])/.test(d);
  const postdoc = (d) => /^post-?doc/i.test(d);
  for (const [slug, p0] of Object.entries(all)) {
    const p1 = F.profileFromForm(F.formFromProfile(p0));
    // opening and sending again changes nothing more
    assert.deepEqual(F.profileFromForm(F.formFromProfile(p1)), p1, `${slug}: second pass`);
    const edu0 = (p0.edu ?? []).filter((r) => !testLine(r.degree) && !postdoc(r.degree));
    const edu1 = (p1.edu ?? []).filter((r) => r.level !== 'net');
    assert.equal(edu1.length, edu0.length, `${slug}: education rows`);
    const sig = (r, place = r.institution) => `${r.years}|${place.replace(/[(),]/g, '').replace(/\s+/g, ' ')}`;
    // the place is kept as the website shows it (profile_format.degree_row): notes after it left out, and a centre
    // written as the subject ("MPhil, Centre for Historical Studies") put before it
    const centreOf = (d) => { const t = String(d).replace(/\s*\([^()]*\)/g, '').split(',').slice(1).join(',').trim(); return /^(?:centre|center|department|school|institute|research centre)\b/i.test(t) ? t : ''; };
    const place0 = (r) => [centreOf(r.degree), F.cleanPlace(r.institution)].filter(Boolean).join(', ');
    assert.deepEqual(edu1.map((r) => sig(r)).sort(), edu0.map((r) => sig(r, place0(r))).sort(), `${slug}: places and years kept`);
    assert.deepEqual(edu1, F.latestFirst(edu1, (r) => `${r.years} ${r.degree}`), `${slug}: education latest first`);
    if ((p0.edu ?? []).some((r) => testLine(r.degree))) assert.ok(p1.edu.some((r) => r.level === 'net'), `${slug}: NET or SET kept`);
    assert.equal((p1.exp ?? []).length, (p0.exp ?? []).length + (p0.edu ?? []).filter((r) => postdoc(r.degree)).length, `${slug}: experience rows`);
    for (const a of p0.awards ?? []) assert.ok(p1.awards.includes(a), `${slug}: award kept`);
    if (p1.exp) assert.deepEqual(p1.exp, F.latestFirst(p1.exp, (r) => r.years), `${slug}: experience latest first`);
    // the volume is a field of its own now: an old entry gets an empty one, nothing else changes
    assert.deepEqual((p1.pubs ?? []).map(({ volume, ...r }) => r), p0.pubs ?? [], `${slug}: pubs`);
    assert.ok((p1.pubs ?? []).every((r) => r.volume === ''), `${slug}: empty volumes`);
    for (const k of ['about', 'interests', 'pubs_total', 'projects', 'other', 'links']) {
      assert.deepEqual(p1[k], p0[k], `${slug}: ${k}`);
    }
    // roles: the same lines, written one way (tidyEntry: a space after each comma, no full stop at the end)
    for (const k of ['roles', 'college_roles']) {
      assert.deepEqual(p1[k], p0[k] && p0[k].map((x) => F.tidyEntry(x, 'places')), `${slug}: ${k}`);
    }
  }
});

test('Education, Experience and roles are written one way', () => {
  assert.equal(F.tidyEntry('Nirmala college, Muvattupuzha, Mahatma gandhi university,Kottayam.', 'name', true), 'Nirmala College, Muvattupuzha, Mahatma Gandhi University, Kottayam');
  assert.equal(F.tidyEntry('Newman college, thodupuzha', 'name', true), 'Newman College Thodupuzha');
  assert.equal(F.tidyEntry('PhD, physical education (thesis submitted)', 'name'), 'PhD, Physical Education (thesis submitted)');
  assert.equal(F.tidyEntry('Member of Valuation camp, Mahatma Gandhi university (2017–2025).', 'places'), 'Member of Valuation camp, Mahatma Gandhi University (2017–2025)');
  assert.equal(F.tidyEntry('Director, Publication Division, and Executive Editor', 'places'), 'Director, Publication Division, and Executive Editor');
  assert.equal(F.tidyEntry('Reviewer,, RSC Advances', 'places'), 'Reviewer, RSC Advances');
  assert.equal(F.tidyEntry('Pvt. Ltd.', 'name'), 'Pvt. Ltd.');
});

test('ranks and medals move to Awards and recognition, once', () => {
  const p = F.profileFromForm(F.formFromProfile({
    edu: [{ level: 'other', degree: 'MSc, Chemistry (fourth rank)', institution: 'Mahatma Gandhi University, Kottayam', years: '1993' },
      { level: 'other', degree: 'BSc, Chemistry (tenth rank)', institution: 'Mahatma Gandhi University, Kottayam', years: '1990' }],
    awards: ['Fourth rank, MSc Chemistry, Mahatma Gandhi University (1993)'],
  }));
  assert.deepEqual(p.edu.map((r) => r.degree), ['MSc, Chemistry', 'BSc, Chemistry']);
  assert.deepEqual(p.awards, ['Fourth rank, MSc Chemistry, Mahatma Gandhi University (1993)',
    'Tenth rank, BSc Chemistry, Mahatma Gandhi University, Kottayam (1990)']);
});

test('NET, SET and JRF become one line of names; an ongoing PhD keeps its start year', () => {
  const f = F.formFromProfile({ edu: [{ level: 'other', degree: 'CSIR-NET (JRF), rank 218', institution: '', years: '2010' },
    { level: 'other', degree: 'Kerala SET', institution: '', years: '' }] });
  assert.equal(f.edu.length, 0);
  assert.deepEqual(f.tests, { net: 'yes', jrf: 'yes', set: 'yes' });
  f.edu = [{ level: 'phd', degree: 'PhD', subject: 'chemistry', institution: 'research centre in chemistry, newman college', university: 'mahatma gandhi university', phd_status: 'ongoing', from: '2022', to: '' },
    { level: 'pg', degree: 'MSc', subject: 'Chemistry', institution: 'Newman College', university: 'Mahatma Gandhi University', from: '2018', to: '2020' }];
  f.exp = [{ post: 'Guest Lecturer', department: '', org: 'Newman College, Thodupuzha', from: '2023', to: '' }];
  assert.deepEqual(F.problems(f), []);
  const p = F.profileFromForm(f);
  assert.deepEqual(p.edu[0], { level: 'phd', degree: 'PhD, Chemistry (ongoing)', institution: 'Research Centre in Chemistry, Newman College, Mahatma Gandhi University', years: '2022–' });
  // only the names, in one line, no details
  assert.deepEqual(p.edu.slice(2), [{ level: 'net', degree: 'NET, SET and JRF', institution: '', years: '' }]);
  f.tests = { net: 'yes', jrf: 'no', set: 'yes' };
  assert.deepEqual(F.profileFromForm(f).edu.slice(2), [{ level: 'net', degree: 'NET and SET', institution: '', years: '' }]);
  const back = F.formFromProfile(p);
  assert.equal(back.edu[0].phd_status, 'ongoing');
  assert.equal(back.edu[0].institution, 'Research Centre in Chemistry, Newman College');
  assert.equal(back.edu[0].from, '2022');
  assert.equal(back.edu[0].to, '');
});

test('a PhD with its thesis submitted needs its research centre; grades stay with the degree; latest first', () => {
  const f = F.formFromProfile({ edu: [
    { level: 'other', degree: 'BA English (First Class)', institution: 'Newman College, Thodupuzha', years: '2003–2006' },
    { level: 'other', degree: 'MA, English (first class with distinction)', institution: 'Stella Maris College, Chennai, University of Madras', years: '2007–2009' }] });
  assert.equal(f.edu[0].grade, 'First Class');
  assert.equal(f.edu[1].grade, 'First Class with Distinction');
  f.edu.push({ level: 'phd', degree: 'PhD', phd_status: 'submitted', subject: 'English', institution: '', university: 'Christ University', from: '2019', to: '2024' });
  f.tests = { net: 'yes', jrf: 'no', set: 'no' };
  f.exp = [{ post: 'Guest Lecturer', org: 'Newman College', from: '2010', to: '2012' }, { post: 'Assistant Professor', org: 'Newman College', from: '2015', to: '' }];
  f.edu[0].university = 'Mahatma Gandhi University';
  const why = F.problems(f).map((x) => `${x.section}.${x.field}.${x.message}`);
  assert.deepEqual(why, ['edu.institution.Research centre is needed.']);
  f.edu[2].institution = 'Department of English, Christ University';
  assert.deepEqual(F.problems(f), []);
  const p = F.profileFromForm(f);
  assert.deepEqual(p.edu.map((r) => `${r.degree} | ${r.years}`), ['PhD, English (thesis submitted) | 2019–2024', 'MA, English (First Class with Distinction) | 2007–2009',
    'BA, English (First Class) | 2003–2006', 'NET | ']);
  assert.deepEqual(p.exp.map((r) => r.post), ['Assistant Professor', 'Guest Lecturer']);
  assert.equal(F.formFromProfile(p).edu[0].phd_status, 'submitted');
});

test('degrees, posts and capitals come out one way', () => {
  assert.equal(F.canonicalDegree('m.sc.', 'pg'), 'MSc');
  assert.equal(F.canonicalDegree('Ph.D'), 'PhD');
  assert.equal(F.levelOfDegree('B.Com'), 'ug');
  assert.equal(F.canonicalPost('assistant professor'), 'Assistant Professor');
  assert.equal(F.smartCase('applied physics'), 'Applied Physics');
  assert.equal(F.smartCase('ENGLISH LANGUAGE AND LITERATURE'), 'English Language and Literature');
  assert.equal(F.smartCase('cusat, kochi'), 'CUSAT, Kochi');
  assert.equal(F.smartCase('McGill University'), 'McGill University');
  const f = F.formFromProfile({ edu: [{ level: 'other', degree: 'Postdoctoral fellowship, Physics', institution: 'University of Tartu, Estonia', years: '2016–2020' }] });
  assert.equal(f.edu.length, 0);
  assert.deepEqual(f.exp[0], { post: 'Postdoctoral Fellow', department: 'Physics', org: 'University of Tartu, Estonia', from: '2016', to: '2020' });
});

test('separate fields come together the way the website shows them', () => {
  const f = F.formFromProfile({});
  f.edu = [{ level: 'pg', degree: 'MSc', subject: 'Physics', institution: 'Newman College', university: 'Mahatma Gandhi University', from: '2006', to: '2008' }];
  f.exp = [{ post: 'Assistant Professor', department: 'Department of Physics', org: 'Newman College', from: '2012', to: '' }];
  f.awards = [{ award: 'Young scientist award', by: 'KSCSTE', year: '2018' }];
  f.roles = [{ role: 'Reviewer', org: 'Journal of Physics', from: '2019', to: '' }];
  f.talks = [{ event: 'International Conference on Material Science, Kochi', title: 'Thin films', type: 'Paper presented', year: '2020' },
    { event: 'Refresher Course, University of Kerala', title: '', type: 'Resource person and jury member', year: '2019' }];
  f.guidance = { guide: 'yes', subject: 'physics', university: 'Mahatma Gandhi University, Kottayam', centre: 'Department of Physics, Newman College, Thodupuzha', since: '2019',
    scholars: [{ name: 'anu joseph', status: 'ongoing', mode: 'part-time', year: '2022' }, { name: 'Binu Thomas', status: 'awarded', mode: '', year: '2025' }, { name: '', status: 'ongoing', mode: '', year: '' }],
    other: ['14 MSc projects supervised', ''] };
  f.pubs = [{ authors: 'A. Joseph', title: 'T', venue: 'Journal of Physics', volume: 'Vol. 5', year: '2021', doi: 'https://doi.org/10.1000/abc' }];
  const p = F.profileFromForm(f);
  assert.deepEqual(p.edu[0], { level: 'pg', degree: 'MSc, Physics', institution: 'Newman College, Mahatma Gandhi University', years: '2006–2008' });
  assert.equal(p.exp[0].post, 'Assistant Professor, Department of Physics');
  assert.equal(p.exp[0].years, '2012–');
  assert.equal(p.awards[0], 'Young scientist award, KSCSTE (2018)');
  assert.equal(p.roles[0], 'Reviewer, Journal of Physics (2019–)');
  // talks: the event first; what the teacher did is kept as its key, or as typed when it is not in the list
  assert.deepEqual(p.talks, [{ event: 'International Conference on Material Science, Kochi', title: 'Thin films', type: 'paper', year: '2020' },
    { event: 'Refresher Course, University of Kerala', title: '', type: 'Resource person and jury member', year: '2019' }]);
  assert.equal(F.formFromProfile(p).talks[0].type, 'Paper presented');
  assert.deepEqual(p.guidance, { guide: true, subject: 'Physics', university: 'Mahatma Gandhi University, Kottayam', centre: 'Department of Physics, Newman College, Thodupuzha', since: '2019',
    scholars: [{ name: 'Anu Joseph', status: 'ongoing', mode: 'part-time', year: '2022' }, { name: 'Binu Thomas', status: 'awarded', year: '2025' }], other: ['14 MSc projects supervised'] });
  // and back: the same rows
  assert.deepEqual(F.formFromProfile(p).guidance.scholars.map((r) => r.name), ['Anu Joseph', 'Binu Thomas']);
  // talks: the kind of programme as its key, guessed from the name when a profile has none
  assert.equal(F.formFromProfile(p).talks[0].kind, 'Conference');
  assert.equal(F.formFromProfile(p).talks[1].kind, 'Refresher Course');
  // publications: the volume on its own, without "Vol."; a DOI saved before stays with the entry
  assert.deepEqual(p.pubs[0], { authors: 'A. Joseph', title: 'T', venue: 'Journal of Physics', volume: '5', year: '2021', doi: '10.1000/abc' });
});

test('problems are found and say where', () => {
  const f = F.formFromProfile({});
  f.edu = [{ level: 'pg', degree: '', subject: 'Physics', from: '06', to: '2008' }, { level: '', degree: 'BEd' }];
  f.exp = [{ post: 'Lecturer', from: '2015', to: '2010' }];
  f.links.orcid = '1234';
  f.pubs = [{ title: 'X' }];
  f.talks = [{ title: 'A talk' }];
  const msgs = F.problems(f).map((x) => `${x.section}.${x.field}`);
  assert.deepEqual(msgs.sort(), ['edu.degree', 'edu.university', 'edu.from', 'edu.level', 'edu.university', 'edu.from', 'edu.to',
    'quals.net', 'quals.jrf', 'quals.set', 'exp.org', 'exp.to', 'links.orcid', 'pubs.authors', 'pubs.venue', 'pubs.year',
    'talks.event', 'talks.kind', 'talks.type', 'talks.year'].sort());
  // a research guide gives the university and the centre; a scholar needs a name
  f.guidance = { guide: 'yes', subject: '', university: '', centre: '', since: '19', scholars: [{ name: '', status: 'ongoing', year: '2024' }], other: [] };
  assert.deepEqual(F.problems(f).filter((x) => x.section === 'guidance').map((x) => x.field).sort(), ['centre', 'name', 'since', 'university']);
  f.edu = [{ level: 'pg' }];
  assert.ok(F.problems(f).some((x) => x.section === 'edu' && !x.field), 'a PG degree is required');
  f.edu = [{ level: 'ug', degree: 'BSc', subject: 'Physics', university: 'Mahatma Gandhi University', from: '2003', to: '2006' }];
  assert.ok(F.problems(f).some((x) => x.section === 'edu' && !x.field), 'UG alone is not enough');
  f.exp = [];
  assert.ok(F.problems(f).some((x) => x.section === 'exp' && !x.field), 'experience is required');
});

test('Experience holds posts: Head, Vice-Principal and Bursar are posts; roles and two posts in one are refused', () => {
  for (const r of ['IQAC Coordinator', 'Assistant Professor & Head', 'Head & Assistant Professor', 'Coordinator, Arts Club', 'Convener, NIRF'])
    assert.equal(F.isRolePost(r), true, r);
  for (const p of ['Principal', 'Vice-Principal', 'Bursar', 'Head of the Department', 'Assistant Professor', 'Assistant Professor on Contract', 'Associate Professor', 'Postdoctoral Fellow'])
    assert.equal(F.isRolePost(p), false, p);
  assert.equal(F.canonicalPost('head'), 'Head of the Department');
  assert.equal(F.canonicalPost('vice principal'), 'Vice-Principal');
  const f = F.formFromProfile({}, {});
  f.exp = [{ post: 'IQAC Coordinator', org: 'Newman College, Thodupuzha', from: '2024', to: '' },
    { post: 'Assistant Professor & Head', org: 'Newman College, Thodupuzha', from: '2018', to: '' },
    { post: 'Head of the Department', department: '', org: 'Newman College, Thodupuzha', from: '2018', to: '' }];
  const ps = F.problems(f).filter((x) => x.section === 'exp');
  assert.ok(ps.some((x) => x.row === 0 && x.message.includes('is a role in the college')));
  assert.ok(ps.some((x) => x.row === 1 && x.message.includes('is two posts')));
  assert.ok(ps.some((x) => x.row === 2 && x.field === 'department'), 'a Head needs the department');
  // stored and read back: Head with its department; Vice-Principal with the institution only
  f.exp = [{ post: 'Head of the Department', department: 'Department of Hindi', org: 'Newman College, Thodupuzha', from: '2018', to: '' },
    { post: 'Vice-Principal', department: 'Department of Hindi', org: 'Newman College, Thodupuzha', from: '2024', to: '' },
    { post: 'Assistant Professor', department: 'Department of Hindi', org: 'Newman College, Thodupuzha', from: '2013', to: '' }];
  const p = F.profileFromForm(f);
  assert.deepEqual(p.exp.map((r) => r.post), ['Vice-Principal', 'Head, Department of Hindi', 'Assistant Professor, Department of Hindi']);
  const back = F.formFromProfile(p, {}).exp;
  assert.deepEqual(back.map((r) => [r.post, r.department]), [['Vice-Principal', ''], ['Head of the Department', 'Department of Hindi'], ['Assistant Professor', 'Department of Hindi']]);
});

test('a draft saved before 7 December 2026 comes up to date without losing anything', () => {
  const profile = { edu: [{ level: 'net', degree: 'UGC-NET, Malayalam', institution: '', years: '2012' }],
    talks: [{ event: 'UGC-HRDC Refresher Course, University of Kerala', title: '', type: 'attended', year: '2019' }] };
  const old = { guidance: { guide: 'yes', university: 'MGU', centre: 'X', since: '2019', awarded: '2', scholars: '3', other: 'Guided 10 MSc projects.' },
    talks: [{ event: 'National Webinar on Y', title: '', type: 'Participation', year: '2021' }], tests: { net: 'yes', jrf: 'no', set: 'no' } };
  const f = F.upgradeForm({ ...F.formFromProfile({}, {}), ...old }, profile, {});
  assert.deepEqual(f.guidance, { guide: 'yes', subject: '', university: 'MGU', centre: 'X', since: '2019', scholars: [],
    other: ['Guided 10 MSc projects.', 'PhDs awarded: 2.', 'Research scholars at present: 3.'] });
  assert.equal(f.talks[0].kind, 'Webinar');
  assert.deepEqual(F.profileFromForm(f).edu, [{ level: 'net', degree: 'NET', institution: '', years: '' }]);
});
