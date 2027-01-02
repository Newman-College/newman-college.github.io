/* Ask Newman — quick help for visitors (Newman College, 18 December 2026).
   It understands short questions and keywords in English, Malayalam and Manglish ("exam time table", "admission
   last date", "physics hod", "പരീക്ഷ", "fees"), and English words typed in Malayalam letters ("മാത്സ്"), and answers with the right pages, the latest notices and matching
   pages from the site search. Everything runs in the visitor's browser on the site's own data (assets/ask-data.js,
   assets/search-index.js): nothing typed is sent anywhere, and it never makes up an answer. Loaded by main.js on the
   first click of an "Ask Newman" button. */
(function () {
  'use strict';
  if (window.AskNewman) return;
  var root = document.body.dataset.root || '';
  var D = { notices: {}, depts: [], contact: {} };            // set from window.ASK_DATA when the panel opens
  function data() { if (window.ASK_DATA) D = window.ASK_DATA; return D; }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function href(u) { return root + String(u).replace(/(^|\/)index\.html/, '$1').replace(/\.html(?=#|$)/, '/'); }
  // Malayalam typed the older way (a virama and a zero-width joiner for ൻ ർ ൽ ൾ ൺ) is turned into the letters used today
  var CHILLU = { 'ന്\u200d': 'ൻ', 'ര്\u200d': 'ർ', 'ല്\u200d': 'ൽ', 'ള്\u200d': 'ൾ', 'ണ്\u200d': 'ൺ' };
  function norm(s) { return String(s).toLowerCase().normalize('NFC').replace(/[നരലളണ]്\u200d/g, function (c) { return CHILLU[c]; }).replace(/[\u200c\u200d]/g, '').replace(/[’'`]/g, '').replace(/[^\p{L}\p{M}\p{N}+\s]/gu, ' ').replace(/\s+/g, ' ').trim(); }
  function fmt(d) { var x = new Date(d + 'T00:00:00'); return isNaN(x) ? d : x.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); }
  function lev(a, b) {                      // edit distance with swapped letters counted once ("hostle", "admision")
    if (Math.abs(a.length - b.length) > 1) return 2;
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[a.length][b.length];
  }

  /* What a visitor may ask about: keywords (English, Malayalam, Manglish), a one-line answer, the pages, and the
     notices to list. The pages are the site's own; their addresses are written as in the build (x.html#part).
     A keyword ending in ~ is a weak one ("join", "stay"): it answers only when nothing more specific does; one ending
     in = must be typed exactly (a common misspelling, so that "council" does not turn into counselling).
     gen: a general topic, which gives way to a more specific one that fits as well. */
  var TOPICS = [
    { k: ['admission', 'admissions', 'admit', 'apply', 'application', 'join~', 'joining~', 'seat', 'seats', 'prospectus', 'eligibility', 'cap', 'cap id', 'community quota', 'management quota', 'spot admission', 'pravesanam', 'പ്രവേശനം', 'അഡ്മിഷൻ', 'അപേക്ഷ'],
      say: 'Admissions: the programmes, how to apply, the quotas, the documents you need and the important dates.',
      links: [['Admissions', 'admissions.html'], ['How to apply', 'admissions.html#apply'], ['Important dates', 'admissions.html#dates'], ['Documents', 'admissions.html#documents'], ['Admission help desk', 'admissions.html#helpdesk']], notices: 'admissions' },
    { k: ['time table', 'timetable', 'timetables', 'exam date', 'exam dates', 'exam schedule', 'ടൈം ടേബിൾ', 'ടൈംടേബിൾ'],
      say: 'Examination time tables are published on the Time tables page, newest first.',
      links: [['Time tables', 'timetables.html'], ['Examination calendar', 'exam-calendar.html'], ['Exam notifications', 'exam-notifications.html']], notices: 'exams' },
    { k: ['exam', 'exams', 'examination', 'examinations', 'exam registration', 'hall ticket', 'hallticket', 'supplementary', 'improvement', 'revaluation', 'scrutiny', 'internal marks', 'internal assessment', 'internals', 'model exam', 'question paper', 'question papers', 'pareeksha', 'പരീക്ഷ', 'ഹാൾ ടിക്കറ്റ്'],
      say: 'Examinations: notifications, time tables, fees, applications and answers to common questions.',
      links: [['Examinations', 'examinations.html'], ['Exam notifications', 'exam-notifications.html'], ['Time tables', 'timetables.html'], ['Exam fees', 'exam-fees.html'], ['Applications and forms', 'exam-applications.html'], ['Internal evaluation', 'internal-evaluation.html'], ['Exam questions and answers', 'exam-faq.html']], notices: 'exams' },
    { k: ['certificate', 'certificates', 'transfer certificate', 'tc', 'migration', 'provisional', 'transcript', 'transcripts', 'verification', 'conduct certificate', 'course certificate', 'duplicate'],
      say: 'Certificates, transcripts, verification, revaluation and scrutiny are applied for through Applications and forms. For anything not listed there, contact the college office.',
      links: [['Applications and forms', 'exam-applications.html'], ['College office', 'administration.html#staff'], ['Contact', 'contact.html']] },
    { k: ['result', 'results', 'marks', 'grade card', 'rank', 'ranks', 'rank holder', 'rank holders', 'topper', 'toppers', 'phalam', 'ഫലം', 'റിസൾട്ട്', 'റാങ്ക്'],
      say: 'Results and rank holders.',
      links: [['Results', 'examinations.html#results'], ['Rank holders', 'rank-holders.html'], ['Result analysis', 'examinations.html#analysis']], notices: 'results' },
    { k: ['programme', 'programmes', 'program', 'programs', 'course', 'courses', 'degree', 'degrees', 'ug', 'pg', 'bsc', 'ba', 'bcom', 'msc', 'ma', 'mcom', 'bca', 'bba', 'mba', 'mca', 'btech', 'b tech', 'bed', 'b ed', 'llb', 'computer science', 'honours', 'fyugp', 'subject', 'subjects', 'കോഴ്സ്', 'കോഴ്സുകൾ'],
      say: 'Programmes offered at Newman College.', fn: programmes, gen: true },
    { k: ['which course', 'which programme', 'which subject', 'course suits', 'suits me', 'programme finder', 'course finder', 'what should i study', 'confused', 'career choice', 'choose a course', 'choose a programme'],
      say: 'Not sure which programme to choose? Answer five quick questions and see which undergraduate programmes fit you best.',
      links: [['Find your programme', 'programme-finder.html'], ['All programmes', 'academics.html#ug'], ['Admission help desk', 'admissions.html#helpdesk']] },
    { k: ['campus tour', 'virtual tour', 'tour', 'explore the campus', 'see the campus', 'campus photos'],
      say: 'Take the campus tour: the laboratories, library, gardens, sports, student support and amenities, one place at a time.',
      links: [['Campus tour', 'campus-tour.html'], ['Facilities', 'facilities.html'], ['Gallery', 'gallery.html']] },
    { k: ['upcoming', 'upcoming events', 'coming up', 'next event', 'events this month', 'ongoing', 'ongoing events', 'event', 'events', 'programme today', 'ഇവന്റ', 'ഇവൻറ', 'പരിപാടി'],
      fn: upcoming },
    { k: ['department', 'departments', 'dept', 'depts', 'hod', 'head of department', 'faculty', 'teacher', 'teachers', 'staff~', 'വകുപ്പ്', 'അധ്യാപകർ'],
      say: 'The departments of the college. Choose one to see its teachers, programmes and research.', fn: depts, gen: true },
    { k: ['fee', 'fees', 'fee structure', 'payment', 'pay~', 'online payment', 'pay fees', 'ഫീസ്'],
      say: 'College and examination fees are paid online through the fee payment portal. New students: see Fees and Documents under Admissions.',
      links: [['Fee payment portal', 'portals.html'], ['Fees and documents', 'admissions.html#documents'], ['Examination fees', 'exam-fees.html']] },
    { k: ['scholarship', 'scholarships', 'stipend', 'egrantz', 'e grantz', 'grant~', 'concession', 'concessions', 'endowment', 'endowments', 'post matric', 'സ്കോളർഷിപ്പ്'],
      say: 'Scholarships, endowments and fee concessions.',
      links: [['Scholarships', 'scholarships.html'], ['Government scholarships', 'scholarships.html#government'], ['Fee concessions', 'scholarships.html#concessions'], ['Endowment awards', 'scholarships.html#awards']] },
    { k: ['contact', 'phone', 'phone number', 'number~', 'call~', 'email', 'mail', 'e mail', 'email id', 'address', 'location', 'map', 'reach', 'how to reach', 'route', 'directions', 'where~', 'railway', 'railway station', 'train', 'bus stand', 'airport', 'ഫോൺ', 'വിലാസം', 'ഫോൺ നമ്പർ', 'സ്ഥലം'],
      fn: contact, gen: true },
    { k: ['office hours', 'office time', 'office timing', 'office timings', 'working hours', 'working time', 'timing~', 'timings~', 'open~'],
      fn: hours },
    { k: ['principal', 'principle', 'prinicipal', 'office~', 'administration', 'management', 'manager', 'vice principal', 'bursar', 'office staff', 'superintendent', 'clerk', 'പ്രിൻസിപ്പൽ'],
      say: 'The Principal and the college administration.', fn: principal,
      links: [['Principal', 'administration.html#principal'], ['Administration', 'administration.html'], ['Office staff', 'administration.html#staff'], ['Management', 'administration.html#management']] },
    { k: ['library', 'librarian', 'books', 'book', 'e books', 'ebooks', 'e resources', 'reading room', 'ലൈബ്രറി'],
      say: 'The library: books, journals, e-resources and timings.', links: [['Library', 'library.html']] },
    { k: ['hostel', 'hostels', 'accommodation', 'stay~', 'mess', 'warden', 'canteen', 'food', 'ഹോസ്റ്റൽ', 'കാന്റീൻ'],
      say: 'Hostels and the canteen are described under Facilities.',
      links: [['Hostel and student life', 'facilities.html#student-life'], ['Canteen and amenities', 'facilities.html#amenities']] },
    { k: ['disabled', 'disability', 'disabilities', 'divyang', 'divyangjan', 'differently abled', 'wheelchair', 'ramp', 'lift', 'pwd', 'scribe', 'accessibility', 'accessible'],
      say: 'Students with disabilities are supported by the Divyangjan support cell, and parking permits are available for them. The library has facilities for differently abled users, and this website can be adjusted with the accessibility button at the top.',
      links: [['Accessibility support', 'facilities.html#amenities'], ['Using this website', 'accessibility.html'], ['Cells and committees', 'governance/committees.html']] },
    { k: ['facility', 'facilities', 'lab', 'labs', 'laboratory', 'auditorium', 'hall', 'halls', 'seminar hall', 'conference hall', 'sports', 'ground', 'gym', 'stadium', 'bus', 'transport', 'parking', 'atm', 'bank', 'wifi', 'wi fi', 'internet', 'ബസ്'],
      say: 'Facilities on the campus.', gen: true,
      links: [['Facilities', 'facilities.html'], ['Learning facilities', 'facilities.html#learning'], ['Sports', 'facilities.html#sports'], ['Amenities', 'facilities.html#amenities']] },
    { k: ['calendar', 'academic calendar', 'holiday', 'holidays', 'working days', 'vacation', 'semester start', 'class start', 'അവധി', 'കലണ്ടർ'],
      say: 'The academic calendar and the examination calendar.',
      links: [['Academic calendar', 'academics.html#calendar'], ['Examination calendar', 'exam-calendar.html']] },
    { k: ['research', 'phd', 'ph d', 'doctorate', 'guide', 'guides', 'research guide', 'research centre', 'scholar', 'scholars', 'publication', 'publications', 'journal', 'journals', 'project', 'projects', 'patent', 'patents', 'ഗവേഷണം', 'പിഎച്ച്ഡി'],
      say: 'Research at Newman: six research centres of MG University, guides, scholars, projects and publications.',
      links: [['Research', 'research.html'], ['Research guides', 'research.html#guides'], ['PhD scholars', 'research.html#scholars'], ['Funded projects', 'research.html#projects'], ['Publications', 'publications.html']] },
    { k: ['naac', 'accreditation', 'a++', 'iqac', 'nirf', 'kirf', 'ranking', 'rankings', 'aqar', 'ssr'],
      say: 'Newman College is accredited by NAAC with A++ (CGPA 3.71) and ranked 21st in KIRF 2025.',
      links: [['NAAC accreditation', 'iqac.html#naac'], ['KIRF ranking', 'iqac.html#rankings'], ['IQAC', 'iqac.html'], ['NIRF', 'nirf.html']] },
    { k: ['ncc', 'nss', 'club', 'clubs', 'placement', 'placements', 'job', 'jobs', 'career', 'internship', 'internships', 'arts', 'union', 'student union', 'activities', 'arts fest', 'arts festival', 'youth festival', 'kalolsavam', 'magazine', 'chairman', 'എൻസിസി', 'എൻഎസ്എസ്', 'പ്ലേസ്മെന്റ്', 'ജോലി'],
      say: 'Campus life: NCC, NSS, clubs, the student union and the placement cell.',
      links: [['NCC', 'campus-life.html#ncc'], ['NSS', 'campus-life.html#nss'], ['Clubs', 'campus-life.html#clubs'], ['Study centres', 'campus-life.html#centres'], ['Student union and arts festival', 'clubs/student-union.html'], ['Placement', 'campus-life.html#placement']] },
    { k: ['counselling', 'counseling', 'counciling=', 'counceling=', 'councelling=', 'counsellor', 'counselor', 'counsel', 'stress', 'mental health', 'wellbeing', 'well being', 'jeevani', 'mentoring', 'mentor', 'guidance', 'കൗൺസലിംഗ്'],
      say: 'The Counselling Cell offers free, confidential one-to-one counselling for personal, academic and emotional concerns. Students can walk in or be referred by a teacher. The Jeevani Centre for Student Wellbeing and the mentoring system also support students.',
      links: [['Counselling and student support', 'facilities.html#student-life'], ['Counselling Cell members', 'governance/committees.html']] },
    { k: ['grievance', 'complaint', 'complaints', 'ragging', 'anti ragging', 'women cell', 'womens cell', 'icc', 'harassment', 'sc st', 'minority', 'obc', 'പരാതി', 'റാഗിംഗ്'],
      say: 'Cells and committees for students, and how to raise a grievance.',
      links: [['Grievance', 'grievance.html'], ['Cells and committees', 'cells.html'], ['Anti-ragging', 'cells.html#anti-ragging'], ['Internal Committee', 'cells.html#icc']] },
    { k: ['alumni', 'old student', 'old students', 'former students', 'alumni association', 'പൂർവ്വ വിദ്യാർത്ഥി'],
      say: 'Former students: the alumni association and portal.', links: [['Alumni', 'alumni.html']] },
    { k: ['notice', 'notices', 'news', 'latest', 'announcement', 'announcements', 'circular', 'circulars', 'update~', 'updates~', 'what is new', 'whats new', 'what s new', 'recent', 'നോട്ടീസ്', 'വാർത്ത'],
      say: 'The latest notices.', links: [['All notices', 'notices.html']], notices: 'latest', gen: true },
    { k: ['syllabus', 'syllabi', 'curriculum', 'outcome', 'outcomes', 'obe', 'സിലബസ്'],
      say: 'Programmes and their syllabi, and the learning outcomes.',
      links: [['Programmes', 'academics.html'], ['Learning outcomes', 'academics.html#outcomes']] },
    { k: ['tender', 'tenders', 'quotation', 'quotations'], say: 'Tenders invited by the college.', links: [['Tenders', 'tenders.html']] },
    { k: ['rti', 'right to information'], say: 'Right to Information.', links: [['RTI', 'rti.html']] },
    { k: ['gallery', 'photo', 'photos', 'video', 'videos', 'ഫോട്ടോ', 'ഗാലറി'], say: 'Photographs and videos.', links: [['Gallery', 'gallery.html']] },
    { k: ['gandhian', 'gandhian study centre', 'gandhi', 'gandhi jayanti', 'ഗാന്ധിയൻ'], say: 'The Gandhian Study Centre introduces students to the life and thought of Mahatma Gandhi.', links: [['Gandhian Study Centre', 'clubs/gandhian-study-centre.html'], ['All study centres', 'campus-life.html#centres']] },
    { k: ['yoga', 'yoga centre', 'yoga training', 'യോഗ'], say: 'The Yoga Training Centre offers yoga training to students and staff.', links: [['Yoga Training Centre', 'clubs/yoga-training-centre.html'], ['All study centres', 'campus-life.html#centres']] },
    { k: ['indian knowledge system', 'indian knowledge systems', 'iks='], say: 'The Centre for Indian Knowledge System promotes India\u2019s traditional knowledge.', links: [['Centre for Indian Knowledge System', 'clubs/centre-for-indian-knowledge-system.html'], ['All study centres', 'campus-life.html#centres']] },
    { k: ['human rights', 'human rights club', 'legal awareness'], say: 'The Human Rights Club makes students aware of their rights and duties, and of the basic laws that protect them.', links: [['Human Rights Club and Legal Awareness', 'clubs/human-rights-club-and-legal-awareness.html']] },
    { k: ['study centres', 'study centers', 'training centres'], say: 'The study and training centres of the college.', links: [['Study and training centres', 'campus-life.html#centres']] },
    { k: ['ignou', 'distance education', 'ignou study centre'], say: 'The IGNOU Study Centre (code 1408).', links: [['IGNOU Study Centre', 'academics.html#ignou']] },
    { k: ['achievement', 'achievements', 'award', 'awards', 'prize', 'prizes', 'medal', 'അവാർഡ്'], say: 'Achievements of students and teachers.', links: [['Achievements', 'achievements.html']] },
    { k: ['history of the college', 'college history', 'about', 'established', 'founder', 'founded in', 'since 1964', 'vision', 'mission', 'motto', 'newman~', 'ചരിത്രം'], gen: true,
      say: 'Newman College was founded in 1964, the first college of Idukki district.', links: [['About the college', 'about.html'], ['History', 'about.html#history'], ['Vision and mission', 'about.html#vision']] }
  ];
  /* short names people use for departments */
  var DEPT_ALIAS = { maths: 'mathematics', math: 'mathematics', stats: 'statistics', chem: 'chemistry', phy: 'physics', bot: 'botany', zoo: 'zoology', eco: 'economics', econ: 'economics', biotech: 'biotechnology', pe: 'physical education', psych: 'psychology', pol: 'political science', politics: 'political science', 'self financing': 'commerce (self-financing)', 'b com': 'commerce', bcom: 'commerce', 'm com': 'commerce', mcom: 'commerce' };

  function hasWord(words, q, kw) {
    if (kw.indexOf(' ') > -1) return (' ' + q + ' ').indexOf(' ' + kw + ' ') > -1 ? 3 : 0;
    var latin = /^[a-z0-9+]+$/.test(kw);
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      if (w === kw) return 2;
      if (!latin && w.indexOf(kw) === 0) return 2;                                     // Malayalam endings: "പരീക്ഷയുടെ"
      if (latin && kw.length >= 5 && w.length >= 5 && w[0] === kw[0] && lev(w, kw) <= 1) return 1.5;   // a small slip
      if (latin && kw.length >= 6 && w.length >= 5 && kw.indexOf(w) === 0) return 1;  // the start of a word: "admis", "schol"
    }
    return 0;
  }
  function topicsFor(q, words) {
    return TOPICS.map(function (t) {
      var best = 0, n = 0;
      t.k.forEach(function (k) {
        var end = k.slice(-1), weak = end === '~', exact = end === '=', kw = norm(weak || exact ? k.slice(0, -1) : k);
        var h = exact ? (words.indexOf(kw) > -1 ? 2 : 0) : hasWord(words, q, kw);
        if (h) { if (weak) h = Math.min(h, 1); n++; if (h > best) best = h; }
      });
      return { t: t, s: best ? best + n * 0.01 - (t.gen ? 0.4 : 0) : 0 };   // the best match, then how many keywords match
    }).filter(function (x) { return x.s >= 0.65; }).sort(function (a, b) { return b.s - a.s; });
  }
  function deptFor(q, words) {
    var best = null;
    (D.depts || []).forEach(function (d) {
      var n = norm(d.n);
      if ((' ' + q + ' ').indexOf(' ' + n + ' ') > -1 && (!best || n.length > norm(best.n).length)) best = d;
    });
    if (best) return notHistory(best, q);
    Object.keys(DEPT_ALIAS).forEach(function (a) {
      if (best) return;
      if ((a.indexOf(' ') > -1 ? (' ' + q + ' ').indexOf(' ' + a + ' ') > -1 : words.indexOf(a) > -1)) best = (D.depts || []).filter(function (d) { return norm(d.n) === DEPT_ALIAS[a]; })[0] || null;
    });
    if (best) return notHistory(best, q);
    (D.depts || []).forEach(function (d) { if (!best && words.some(function (w) { return w.length >= 6 && w[0] === norm(d.n)[0] && lev(w, norm(d.n)) <= 1; })) best = d; });
    return notHistory(best, q);
  }
  // "history" is a department, but "history of the college" and "oral history" are not about it
  function notHistory(d, q) { return d && norm(d.n) === 'history' && /\b(college|newman|founded|founder|oral|idukki|1964)\b/.test(q) ? null : d; }

  /* positions: who is the IQAC Coordinator, the MGU-UGP Nodal Officer, a convener or a head of department
     (ASK_DATA.roles: [position, name, page, department]). A question about a position names one of the words below. */
  var CANON = { officers: 'officer', ofcr: 'officer', coordinators: 'coordinator', coordinater: 'coordinator', cordinator: 'coordinator', coodinator: 'coordinator', convenor: 'convener', conveners: 'convener', convenors: 'convener',
    directors: 'director', secretaries: 'secretary', editors: 'editor', chairperson: 'chairman', chair: 'chairman', advisor: 'adviser', hod: 'head', hods: 'head', heads: 'head', principals: 'principal',
    fyugp: 'ugp', fyup: 'ugp', fyug: 'ugp', ugp: 'ugp',
    'നോഡൽ': 'nodal', 'ഓഫീസർ': 'officer', 'ഓഫീസറ്': 'officer', 'കോർഡിനേറ്റർ': 'coordinator', 'കോഓർഡിനേറ്റർ': 'coordinator', 'കോ ഓർഡിനേറ്റർ': 'coordinator', 'കൺവീനർ': 'convener', 'ഡയറക്ടർ': 'director',
    'സെക്രട്ടറി': 'secretary', 'മേധാവി': 'head', 'എച്ച്ഒഡി': 'head', 'വൈസ്': 'vice', 'പ്രിൻസിപ്പൽ': 'principal', 'ഐക്യുഎസി': 'iqac', 'എൻഎസ്എസ്': 'nss', 'എൻസിസി': 'ncc' };
  var POSTS = { officer: 1, nodal: 1, coordinator: 1, convener: 1, director: 1, secretary: 1, editor: 1, chairman: 1, adviser: 1, superintendent: 1, principal: 1, vice: 1, bursar: 1, warden: 1, incharge: 1, controller: 1, head: 1 };
  // words that say nothing about which position ("who is the iqac coordinator", "nodal officer aaranu", "… phone number")
  var ROLE_NOISE = { name: 1, sir: 1, madam: 1, mam: 1, teacher: 1, person: 1, phone: 1, number: 1, contact: 1, email: 1, mail: 1, now: 1, current: 1, present: 1, our: 1, aara: 1, aaranu: 1, aranu: 1, ara: 1, aaru: 1,
    'ആരാണ്': 1, 'ആര്': 1, 'ആരാ': 1, 'ആരെന്ന്': 1, 'ആരാണ്?': 1 };
  function roleText(q) {          // the same spellings for a question and a position: "co ordinator", "in charge", "head of department"
    return (' ' + q + ' ').replace(/ co ordinat/g, ' coordinat').replace(/ in charge /g, ' incharge ').replace(/ (?:four|4) ?years? (?:ug|undergraduate)(?: programme| program| honours)? /g, ' ugp ')
      .replace(/ കോ ഓർഡിനേറ്റർ /g, ' കോർഡിനേറ്റർ ').replace(/ head of (?:the )?departments? /g, ' head ').trim();
  }
  function roleWords(q) {
    return roleText(q).split(' ').map(canon).filter(function (w, i, A) { return w && !STOP[w] && !ROLE_NOISE[w] && (w.length > 1) && A.indexOf(w) === i; });
  }
  function canon(w) {
    if (CANON[w]) return CANON[w];
    if (/^[a-z0-9+]+$/.test(w)) return w;
    for (var k in CANON) if (!/^[a-z]/.test(k) && k.indexOf(' ') < 0 && w.indexOf(k) === 0) return CANON[k];   // Malayalam endings: "ഓഫീസറെ"
    for (var n in ROLE_NOISE) if (!/^[a-z]/.test(n) && w.indexOf(n) === 0) return n;
    return w;
  }
  function tokMatch(w, t) {
    if (w === t) return true;
    if (w.length >= 5 && t.length >= 5 && w[0] === t[0] && lev(w, t) <= 1) return true;   // "cordinator", "conveenor"
    return w.length >= 4 && t.indexOf(w) === 0;                                            // "coord", "superint"
  }
  var ROLES_T = null;
  function rolesData() {
    if (!ROLES_T) ROLES_T = (D.roles || []).map(function (r, i) { return { r: r, i: i, t: roleText(norm(r[0])).split(' ').map(canon) }; });
    return ROLES_T;
  }
  function roleAnswer(q, dept) {
    var qw = roleWords(q);
    if (!qw.some(function (w) { return POSTS[w]; })) return null;
    if (qw.indexOf('head') > -1) qw = qw.filter(function (w) { return !/^dep(?:t|ts|artment|artments)$/.test(w); });   // "heads of departments"
    if (dept && qw.indexOf('head') > -1) return null;                    // the head of a department: the department's answer
    if (qw.length === 1 && qw[0] === 'principal') return null;          // the Principal has an answer of its own
    var deptWords = dept ? norm(dept.n).split(' ') : [];
    var rest = qw.filter(function (w) { return deptWords.indexOf(w) < 0 || !dept; });
    if (rest.length === 1 && rest[0] === 'head') return headsAnswer();
    var fits = function (words) {
      return rolesData().filter(function (x) { return words.every(function (w) { return x.t.some(function (t) { return tokMatch(w, t); }); }); });
    };
    var found = fits(qw), named = qw.filter(function (w) { return !POSTS[w]; });
    if (!found.length && named.length) found = fits(named);              // "fyugp coordinator": the positions about the FYUGP
    if (!found.length) return null;
    // with a name in the question, the closest position first ("IQAC Coordinator"); otherwise the college officers and
    // the offices on teachers' cards first, as the data lists them ("nodal officer": the MGU-UGP Nodal Officer)
    found.sort(named.length ? function (a, b) { return (a.t.length - b.t.length) || (a.i - b.i); } : function (a, b) { return a.i - b.i; });
    var groups = [], by = {};
    found.forEach(function (x) { var k = x.r[0]; if (!by[k]) { by[k] = { role: k, people: [] }; groups.push(by[k]); } by[k].people.push(x.r); });
    var shown = groups.slice(0, 6), more = groups.length - shown.length;
    var who = function (g) { return g.people.map(function (p) { return '<a href="' + href(p[2]) + '">' + esc(p[1]) + '</a>' + (p[3] ? ' (' + esc(p[3].replace(/\s*\((.*)\)$/, ', $1')) + ')' : ''); }).join(', '); };
    var html = shown.length === 1 ? '<p><b>' + esc(shown[0].role) + '</b>: ' + who(shown[0]) + '</p>'
      : '<ul class="ask-list">' + shown.map(function (g) { return '<li><b>' + esc(g.role) + '</b>: ' + who(g) + '</li>'; }).join('') + '</ul>'
        + (more > 0 ? '<p>' + more + ' more on the Committees and cells page.</p>' : '');
    return { html: html, links: [['College officers', 'administration.html#officers'], ['Committees and cells', 'governance/committees.html']] };
  }
  function headsAnswer() {
    var L = (D.depts || []).filter(function (d) { return d.h; });
    return { html: '<p>Each department\'s head is on its page. Choose a department, or open the list.</p><details class="ask-more"><summary>Heads of the departments</summary><ul class="ask-list">'
      + L.map(function (d) { return '<li>' + esc(d.n) + ': <a href="' + href(d.h.u) + '">' + esc(d.h.n) + '</a></li>'; }).join('') + '</ul></details>'
      + depts().html, links: [['Faculty directory', 'faculty.html']], heads: true };
  }

  /* English words typed in Malayalam letters ("മാത്സ്", "ഫിസിക്സ്", "എക്സാം", "ബിഎസ്സി", "ബാനി ജോയ്"): each word is
     spelt out in Latin letters and matched, by its consonants and the rough shape of its vowels, with the English
     words Ask Newman knows (topics, departments, positions and the teachers' names). Letters said one by one become
     the short form (ബിഎസ്സി: BSc). A few Malayalam names of departments are known by their meaning (ഗണിതം). */
  var ML_DEPT = { 'ഗണിതം': 'mathematics', 'ഗണിതശാസ്ത്രം': 'mathematics', 'ഭൗതികശാസ്ത്രം': 'physics', 'ഊർജ്ജതന്ത്രം': 'physics', 'രസതന്ത്രം': 'chemistry', 'സസ്യശാസ്ത്രം': 'botany',
    'ജന്തുശാസ്ത്രം': 'zoology', 'സാമ്പത്തികശാസ്ത്രം': 'economics', 'ധനതത്വശാസ്ത്രം': 'economics', 'വാണിജ്യം': 'commerce', 'വാണിജ്യശാസ്ത്രം': 'commerce', 'മനശ്ശാസ്ത്രം': 'psychology',
    'മനഃശാസ്ത്രം': 'psychology', 'സ്ഥിതിവിവരശാസ്ത്രം': 'statistics', 'രാഷ്ട്രതന്ത്രം': 'political science', 'രാഷ്ട്രമീമാംസ': 'political science', 'കായികവിദ്യാഭ്യാസം': 'physical education',
    'ജൈവസാങ്കേതികവിദ്യ': 'biotechnology' };
  var ML_STOP = ['എന്ത്', 'എന്താണ്', 'എവിടെ', 'എപ്പോൾ', 'എപ്പോഴാണ്', 'എങ്ങനെ', 'എത്ര', 'ഉണ്ടോ', 'ആണ്', 'ആണോ', 'ആര്', 'ആരാ', 'ഇല്ലേ', 'വേണം', 'പറയൂ', 'പറയാമോ', 'അറിയണം', 'ഒന്ന്', 'ഒരു', 'ഏത്', 'ഏതാണ്', 'കിട്ടും', 'ചെയ്യാം', 'ചെയ്യണം', 'ഞാൻ', 'എനിക്ക്', 'നമ്മുടെ', 'ഇവിടെ', 'ഇത്', 'അത്', 'കോളേജ്', 'കോളേജിൽ', 'കോളേജിന്റെ', 'ന്യൂമാൻ'];
  var ML_LETTERS = [['ഡബ്ല്യു', 'w'], ['സെഡ്', 'z'], ['എക്സ്', 'x'], ['ക്യു', 'q'], ['എച്ച്', 'h'], ['എഫ്', 'f'], ['എൽ', 'l'], ['എം', 'm'], ['എൻ', 'n'], ['എസ്', 's'], ['ആർ', 'r'], ['കോം', 'com'],
    ['ബി', 'b'], ['സി', 'c'], ['ഡി', 'd'], ['ജി', 'g'], ['ജെ', 'j'], ['കെ', 'k'], ['പി', 'p'], ['ടി', 't'], ['യു', 'u'], ['വി', 'v'], ['വൈ', 'y'], ['ഐ', 'i'], ['ഓ', 'o'], ['ഒ', 'o'], ['ഇ', 'e'], ['എ', 'a']];
  function mlLetters(w) {                       // "ബിഎസ്സി" → "bsc", "എച്ച്ഒഡി" → "hod"; null unless the whole word is letters
    var out = '', i = 0, n = 0;
    while (i < w.length) {
      var hit = null;
      for (var j = 0; j < ML_LETTERS.length; j++) if (w.indexOf(ML_LETTERS[j][0], i) === i && (!hit || ML_LETTERS[j][0].length > hit[0].length)) hit = ML_LETTERS[j];
      if (!hit) return null;
      out += hit[1]; i += hit[0].length; n++;
    }
    return n >= 2 ? out : null;
  }
  var ML_C = { 'ക': 'k', 'ഖ': 'k', 'ഗ': 'g', 'ഘ': 'g', 'ങ': 'ng', 'ച': 'ch', 'ഛ': 'ch', 'ജ': 'j', 'ഝ': 'j', 'ഞ': 'nj', 'ട': 't', 'ഠ': 't', 'ഡ': 'd', 'ഢ': 'd', 'ണ': 'n', 'ത': 'th', 'ഥ': 'th',
    'ദ': 'd', 'ധ': 'd', 'ന': 'n', 'പ': 'p', 'ഫ': 'f', 'ബ': 'b', 'ഭ': 'b', 'മ': 'm', 'യ': 'y', 'ര': 'r', 'റ': 'r', 'ല': 'l', 'ള': 'l', 'ഴ': 'r', 'വ': 'v', 'ശ': 'sh', 'ഷ': 'sh', 'സ': 's', 'ഹ': 'h' };
  var ML_V = { 'അ': 'a', 'ആ': 'aa', 'ഇ': 'i', 'ഈ': 'ii', 'ഉ': 'u', 'ഊ': 'uu', 'ഋ': 'ru', 'എ': 'e', 'ഏ': 'ee', 'ഐ': 'ai', 'ഒ': 'o', 'ഓ': 'oo', 'ഔ': 'au' };
  var ML_S = { 'ാ': 'aa', 'ി': 'i', 'ീ': 'ii', 'ു': 'u', 'ൂ': 'uu', 'ൃ': 'ru', 'െ': 'e', 'േ': 'ee', 'ൈ': 'ai', 'ൊ': 'o', 'ോ': 'oo', 'ൌ': 'au', 'ൗ': 'au' };
  var ML_CH = { 'ൻ': 'n', 'ർ': 'r', 'ൽ': 'l', 'ൾ': 'l', 'ൺ': 'n', 'ൿ': 'k' };
  function mlLatin(w) {
    w = w.replace(/ന്റ/g, 'ന്ട').replace(/റ്റ/g, 'ട്ട');
    var out = '';
    for (var i = 0; i < w.length; i++) {
      var c = w[i], nx = w[i + 1];
      if (ML_C[c]) { out += ML_C[c]; if (nx === '്') i++; else if (ML_S[nx]) { out += ML_S[nx]; i++; } else out += 'a'; }
      else if (ML_V[c]) out += ML_V[c];
      else if (ML_CH[c]) out += ML_CH[c];
      else if (c === 'ം') out += /^[kg]/.test(ML_C[nx] || '') ? 'n' : 'm';
      else if (ML_S[c]) out += ML_S[c];
    }
    return out;
  }
  function phon(s, english) {                   // a rough key of how a word sounds, the same for "physics" and "fisiks"
    s = String(s).toLowerCase().replace(/[^a-z]/g, '');
    if (english) s = s.replace(/^ps/, 's').replace(/^kn/, 'n').replace(/(?:ss|s|t)ion/g, 'shan').replace(/ph/g, 'f').replace(/ck/g, 'k').replace(/x/g, 'ks').replace(/q/g, 'k')
      .replace(/c(?=[eiy])/g, 's').replace(/g(?=[eiy])/g, 'j').replace(/w/g, 'v').replace(/([^aeiou])e$/, '$1');
    return s.replace(/ch/g, 'k').replace(/c/g, 'k').replace(/sh/g, 's').replace(/z/g, 's').replace(/([kgtdpbj])h/g, '$1')
      .replace(/[eiy]/g, 'i').replace(/[ou]/g, 'u').replace(/([aiu])v(?=[aiu])/g, '$1').replace(/(.)\1+/g, '$1');
  }
  function skel(p) { return p.replace(/[aiu]/g, '').replace(/(.)\1+/g, '$1'); }
  function levFull(a, b) {
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i];
      for (j = 1; j <= b.length; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = cur;
    }
    return prev[b.length];
  }
  var HONOUR = { dr: 1, sr: 1, fr: 1, mr: 1, ms: 1, mrs: 1, prof: 1, rev: 1, capt: 1, smt: 1, sri: 1, lt: 1, msgr: 1 };
  var MORE_WORDS = ['last', 'date', 'dates', 'time', 'table', 'list', 'form', 'forms', 'online', 'portal', 'class', 'classes', 'semester', 'student', 'students', 'teacher', 'teachers', 'staff',
    'office', 'head', 'department', 'university', 'science', 'arts', 'open', 'start', 'apply', 'application', 'download', 'vacancy', 'interview', 'circular', 'meeting', 'report', 'festival',
    'today', 'tomorrow', 'week', 'month', 'year', 'new', 'old', 'fee', 'photo', 'website', 'login', 'register', 'registration', 'quota', 'merit', 'list', 'seat', 'mark', 'grade', 'canteen', 'gallery'];
  var VOC = null, VOC_N = -1, NAMES = [];
  function vocab() {
    var n = (window.SEARCH_INDEX || []).length;
    if (VOC && VOC_N === n) return VOC;
    var seen = {}, out = [];
    NAMES = [];
    var name = function (text) { var ws = norm(text).split(' ').filter(function (x) { return x.length >= 3 && !HONOUR[x]; }); if (ws.length > 1) NAMES.push(ws); add(text); };
    var add = function (text) { norm(text).split(' ').forEach(function (x) { if (x.length >= 3 && /^[a-z]+$/.test(x) && !seen[x] && !STOP[x] && !HONOUR[x]) { seen[x] = 1; var p = phon(x, true); out.push([x, p, skel(p)]); } }); };
    TOPICS.forEach(function (t) { t.k.forEach(function (k) { add(k.replace(/[~=]$/, '')); }); });
    Object.keys(DEPT_ALIAS).forEach(add); (D.depts || []).forEach(function (d) { add(d.n); });
    Object.keys(POSTS).forEach(add); Object.keys(CANON).forEach(function (k) { if (/^[a-z]/.test(k)) add(k); });
    MORE_WORDS.forEach(add);
    (D.added || []).forEach(function (x) { add(x.t); add(x.m || ''); });
    (D.roles || []).forEach(function (r) { add(r[0]); });
    (D.depts || []).forEach(function (d) { if (d.h) name(d.h.n); });
    (D.roles || []).forEach(function (r) { name(r[1]); });
    (window.SEARCH_INDEX || []).forEach(function (it) { if (it.k === 'person') name(it.t); });
    VOC = out; VOC_N = n;
    return VOC;
  }
  var ML_KNOWN = null;
  function mlKnown(w) {                         // a Malayalam word Ask Newman already understands (പരീക്ഷ, നോഡൽ, ടൈം ടേബിൾ)
    if (!ML_KNOWN) {
      ML_KNOWN = { pre: [], whole: {} };
      TOPICS.forEach(function (t) { t.k.forEach(function (k) { k = norm(k.replace(/[~=]$/, '')); if (/[\u0d00-\u0d7f]/.test(k)) { if (k.indexOf(' ') > -1) k.split(' ').forEach(function (x) { ML_KNOWN.whole[x] = 1; }); else ML_KNOWN.pre.push(k); } }); });
      Object.keys(CANON).concat(Object.keys(ROLE_NOISE)).forEach(function (k) { if (/[\u0d00-\u0d7f]/.test(k)) { if (k.indexOf(' ') > -1) k.split(' ').forEach(function (x) { ML_KNOWN.whole[x] = 1; }); else ML_KNOWN.pre.push(k); } });
    }
    return ML_KNOWN.whole[w] || ML_KNOWN.pre.some(function (k) { return w.indexOf(k) === 0; });
  }
  function mlWord(w) {
    if (ML_DEPT[w]) return [ML_DEPT[w]];
    if (ML_STOP.some(function (x) { return w.indexOf(x) === 0; })) return null;
    var a = mlLetters(w);
    if (a) return [a];
    var p = phon(mlLatin(w)), k = skel(p);
    if (p.length < 3 || !k) return null;
    var best = [], bs = 9, lim = p.length <= 4 ? 1 : p.length <= 7 ? 2 : 3;
    vocab().forEach(function (v) {
      var dk = v[2] === k ? 0 : (k.length >= 4 && v[2].length >= 4 && Math.abs(k.length - v[2].length) <= 1 ? levFull(k, v[2]) : 9);
      if (dk > 1) return;
      var dp = levFull(p, v[1]);
      if (dp > lim) return;
      var sc = dk * 2 + dp;
      if (sc < bs) { bs = sc; best = [v[0]]; } else if (sc === bs) best.push(v[0]);
    });
    return best.length ? best : null;           // the words that fit best; more than one when they sound alike ("bose", "bus")
  }
  function mlEnglish(raw) {                     // the question with English words typed in Malayalam letters written in English
    var q = norm(raw);
    if (!/[\u0d00-\u0d7f]/.test(q)) return raw;
    var out = [], found = false;
    q.split(' ').forEach(function (w) {
      if (!/[\u0d00-\u0d7f]/.test(w)) { out.push([w]); found = true; return; }
      var c = canon(w);
      if (c !== w && /^[a-z]/.test(c)) { out.push([c]); found = true; return; }   // ഐക്യുഎസി → iqac, നോഡൽ → nodal
      if (mlKnown(w)) { out.push([w]); found = true; return; }
      var e = mlWord(w);
      if (e) { out.push(e); found = true; }
    });
    if (!found) return raw;                     // words it cannot read are left out, unless it can read none of them
    // where two words sound alike, the one that makes a name with the other words of the question ("boney bose")
    var firsts = out.map(function (c) { return c[0]; });
    return out.map(function (c, i) {
      if (c.length === 1) return c[0];
      for (var j = 0; j < c.length; j++) {
        if (NAMES.some(function (nm) { return nm.indexOf(c[j]) > -1 && firsts.some(function (f, k) { return k !== i && nm.indexOf(f) > -1 || out[k] && k !== i && out[k].some(function (g) { return nm.indexOf(g) > -1; }); }); })) return c[j];
      }
      return c[0];
    }).join(' ');
  }

  /* answers that are built from the data */
  function programmes() {
    var ug = [], pg = [];
    (D.depts || []).forEach(function (d) { (d.p || []).forEach(function (p) { if (p[0] === 'UG') ug.push([p[1], d.u]); else if (p[0] === 'PG') pg.push([p[1], d.u]); }); });
    var list = function (L) { return '<ul class="ask-list">' + L.map(function (x) { return '<li><a href="' + href(x[1]) + '">' + esc(x[0]) + '</a></li>'; }).join('') + '</ul>'; };
    return { html: '<p>' + ug.length + ' undergraduate (Honours) and ' + pg.length + ' postgraduate programmes, and PhD at six research centres.</p>'
      + '<details class="ask-more"><summary>Undergraduate</summary>' + list(ug) + '</details><details class="ask-more"><summary>Postgraduate</summary>' + list(pg) + '</details>',
      links: [['All programmes', 'academics.html'], ['Admissions', 'admissions.html'], ['PhD', 'academics.html#phd']] };
  }
  function depts() {
    return { html: '<div class="ask-chips">' + (D.depts || []).map(function (d) { return '<a class="ask-chip" href="' + href(d.u) + '">' + esc(d.n) + '</a>'; }).join('') + '</div>',
      links: [['Faculty directory', 'faculty.html']] };
  }
  function principal() {
    var p = D.principal;
    return p ? { html: '<p>The Principal is <a href="' + href(p.u) + '">' + esc(p.n) + '</a>.</p>' } : null;
  }
  function upcoming() {
    var L = (D.added || []).filter(function (x) { return x.k === 'event' && state(x); }).sort(function (a, b) { return a.s < b.s ? -1 : 1; });
    var list = function (st, say) {
      var M = L.filter(function (x) { return state(x) === st; }).slice(0, 6);
      return M.length ? '<p>' + say + '</p><ul class="ask-notices">' + M.map(function (x) { return '<li><a href="' + href(x.u) + '"><time>' + esc(days(x)) + '</time>' + esc(x.t) + '</a></li>'; }).join('') + '</ul>' : '';
    };
    return { html: L.length ? list('Ongoing', 'Going on now at the college.') + list('Upcoming', 'Coming up at the college.') : '<p>No upcoming events have been announced yet. Recent events are on the Notices page.</p>',
      links: [['Events', 'notices.html#events']] };
  }
  function hours() {
    var c = D.contact || {};
    return { html: c.hours ? '<p>The college office is open from ' + esc(c.hours) + '.</p>' : '',
      links: [['College office', 'administration.html#staff'], ['Library', 'library.html'], ['Contact', 'contact.html']] };
  }
  function contact() {
    var c = D.contact || {};
    var tel = (c.phones || []).map(function (p) { return '<a href="tel:' + p.replace(/[^\d+]/g, '') + '">' + esc(p) + '</a>'; }).join(', ');
    return { html: '<p>' + esc(c.address || '') + '</p><p>Phone: ' + tel + '<br>E-mail: <a href="mailto:' + esc(c.email || '') + '">' + esc(c.email || '') + '</a></p>',
      links: [['Contact and directions', 'contact.html'], ['Send an enquiry', 'contact.html#enquiry']] };
  }
  function deptAnswer(d, head) {
    var progs = (d.p || []).map(function (p) { return esc(p[1]); });
    var about = '<p><b>' + esc(d.n) + '</b>' + (progs.length ? ': ' + progs.join(', ') + '.' : '.') + '</p>';
    if (head && d.h) return { html: '<p>The Head of the Department of ' + esc(d.n) + ' is <a href="' + href(d.h.u) + '">' + esc(d.h.n) + '</a>' + (/\.$/.test(d.h.n) ? '' : '.') + '</p>' + about,
      links: [['Department of ' + d.n, d.u], ['Teachers', d.u + '#faculty']] };
    return { html: about + (d.h ? '<p>Head of the Department: <a href="' + href(d.h.u) + '">' + esc(d.h.n) + '</a></p>' : ''),
      links: [['Department of ' + d.n, d.u], ['Teachers', d.u + '#faculty'], ['Research', d.u + '#research']] };
  }
  function noticeList(key) {
    var L = ((D.notices || {})[key] || []).slice(0, 4);
    if (!L.length) return '';
    return '<ul class="ask-notices">' + L.map(function (n) { return '<li><a href="' + href(n.u) + '"><time>' + esc(fmt(n.d)) + '</time>' + esc(n.t) + '</a></li>'; }).join('') + '</ul>';
  }

  /* What was added in the admin (D.added, 2 January 2027): a question that names it, or one of its key details, is answered
     from its own words: the days, the fees, the last dates, the people. Nothing is made up: only lines of the page are given. */
  function iso(d) { var p = function (n) { return (n < 10 ? '0' : '') + n; }; return d.getFullYear() + '-' + p(d.getMonth() + 1) + '-' + p(d.getDate()); }
  function state(x) { var t = iso(new Date()); return x.k !== 'event' || !x.s || (x.e || x.s) < t ? '' : x.s <= t ? 'Ongoing' : 'Upcoming'; }
  function days(x) { return !x.s ? '' : x.e && x.e !== x.s ? fmt(x.s) + ' to ' + fmt(x.e) : fmt(x.s); }
  // words that ask for a detail of something, not what it is about; each with the words the details may be under
  var ASPECT = { date: ['dates', 'day'], last: ['deadline'], deadline: ['last'], venue: ['place'], place: ['venue'], where: ['venue', 'place'], time: [], fee: ['fees'], cost: ['fee', 'fees'], amount: ['fee', 'fees'], register: ['registration'], registration: ['register'],
    apply: ['registration', 'register'], join: ['registration', 'register'], submit: ['submission'], submission: ['submit'], send: ['submission', 'submit'], pay: ['payment'], payment: ['pay'], topic: ['themes', 'theme', 'topics'], theme: ['themes', 'topics'], themes: ['topics'], topics: ['themes'],
    contact: ['coordinator', 'convener', 'mail', 'email'], coordinator: ['convener'], convener: ['coordinator'], organiser: ['organised', 'organising'], organisers: ['organised', 'organising'], committee: [], speaker: ['speakers'], speakers: ['speaker'], guidelines: [], brochure: [],
    schedule: ['programme'], certificate: ['certificates'], accommodation: [], link: [], form: ['registration', 'register'], mode: [], online: ['mode', 'hybrid'], winner: ['winners'], result: ['results'] };
  var ML_ASPECT = [['ഫീസ', 'fee'], ['രജിസ്', 'registration'], ['റെജിസ്', 'registration'], ['തീയതി', 'date'], ['തിയതി', 'date'], ['അവസാന', 'last'], ['സമയ', 'time'], ['സ്ഥല', 'venue'], ['എവിടെ', 'venue'], ['വിഷയ', 'topic'], ['പണമട', 'pay'], ['അപേക്ഷ', 'apply'], ['സംഘാടക', 'organiser']];
  var FILLER = { going: 1, happening: 1, held: 1, event: 1, events: 1, this: 1, that: 1, it: 1, on: 1, from: 1, with: 1, by: 1, be: 1, will: 1, much: 1, many: 1, 'new': 1, latest: 1, next: 1, upcoming: 1, ongoing: 1, happen: 1, conducted: 1, have: 1, has: 1, was: 1, were: 1, did: 1, give: 1, page: 1, notice: 1 };
  function splitWords(text) { return norm(text).split(/[^a-z0-9\u0d00-\u0d7f+]+/).filter(Boolean); }
  function near(w, L) {                         // the word itself, its stem, or a small slip in a long word
    var s = stem(w);
    return L.some(function (v) { return v === w || (w.length > 2 && stem(v) === s) || (w.length >= 6 && v.length >= 6 && v[0] === w[0] && lev(v, w) <= 1); });
  }
  function addedFor(q) {
    var about = [], asks = [];
    splitWords(q).forEach(function (w) {
      var ml = /[\u0d00-\u0d7f]/.test(w) && ML_ASPECT.filter(function (x) { return w.indexOf(x[0]) === 0; })[0];
      if (ml) { asks.push(ml[1]); return; }
      if (w === 'where') { asks.push(w); return; }
      if (STOP[w] || FILLER[w] || w.length < 2) return;
      var a = ASPECT[w] ? w : ASPECT[w.replace(/s$/, '')] ? w.replace(/s$/, '') : '';
      if (a) asks.push(a); else about.push(w);
    });
    if (!about.length && asks.length < 2) return null;
    var found = [];
    (D.added || []).forEach(function (x) {
      if (!x._t) {
        x._t = splitWords(x.t + ' ' + (x.m || ''));
        x._l = (x.f || []).map(function (f) { return splitWords(f[0]); }).concat((x.x || []).map(function (p) { return splitWords(p[0]); }));
        x._w = splitWords([x.b].concat((x.f || []).map(function (f) { return f.join(' '); }), (x.x || []).map(function (p) { return p[0] + ' ' + p[1].join(' '); })).join(' '));
      }
      var inT = about.filter(function (w) { return near(w, x._t); }).length;
      var all = about.every(function (w) { return near(w, x._t) || near(w, x._w); });
      var label = false;
      if (!inT && state(x)) label = x._l.some(function (L) { var ws = about.concat(asks); return ws.length >= 2 && ws.every(function (w) { return near(w, L) || (ASPECT[w] || []).some(function (y) { return L.indexOf(y) > -1; }); }); });
      if ((about.length && inT && all) || label) found.push({ x: x, label: !inT, s: inT * 2 + (state(x) ? 1.5 : 0) + (x.x ? 0.5 : 0) });
    });
    found.sort(function (a, b) { return (b.s - a.s) || (a.x.s < b.x.s ? 1 : -1); });
    return found.length ? { L: found, about: about, asks: asks } : null;
  }
  function addedAnswer(r) {
    var x = r.L[0].x, st = state(x), html = '', past = x.k === 'event' && !st && x.s;
    html += '<p><a href="' + href(x.u) + '"><b>' + esc(x.t) + '</b></a>' + (st ? ' <span class="ev-st' + (st === 'Ongoing' ? ' on' : '') + '">' + st + '</span>' : '') + '</p>';
    if (x.s) html += '<p>' + (past ? 'Held on ' : '') + esc(days(x)) + '</p>';
    // the lines that answer: those under the words asked for, and not in the title
    var ws = r.asks.concat(r.about.filter(function (w) { return !near(w, x._t); })), got = [], most = 0;
    var score = function (L) { return ws.filter(function (w) { return near(w, L) || (ASPECT[w] || []).some(function (y) { return L.indexOf(y) > -1; }); }).length; };
    if (ws.length) {
      (x.f || []).forEach(function (f) { var n = score(splitWords(f[0])) * 2; if (n) got.push([n, '<li><b>' + esc(f[0]) + '</b>: ' + esc(f[1]) + '</li>']); });
      (x.x || []).forEach(function (p) {
        var h = score(splitWords(p[0])) * 2, L = h ? p[1] : p[1].filter(function (l) { return score(splitWords(l)); });
        if (!L.length) return;
        var n = h || Math.max.apply(null, L.map(function (l) { return score(splitWords(l)); })), cut = L.length > 6;
        got.push([n, '<li><b>' + esc(p[0] || 'On the page') + '</b><ul>' + L.slice(0, 6).map(function (l) { return '<li>' + esc(l) + '</li>'; }).join('') + (cut ? '<li><a href="' + href(x.u) + '">' + (L.length - 6) + ' more on the page</a></li>' : '') + '</ul></li>']);
      });
      got.forEach(function (g) { most = Math.max(most, g[0]); });
      got = got.filter(function (g) { return g[0] === most; }).slice(0, 4);
    }
    if (got.length) html += '<ul class="ask-list">' + got.map(function (g) { return g[1]; }).join('') + '</ul>';
    else {
      if (x.b) html += '<p>' + esc(x.b) + '</p>';
      var f = (x.f || []).filter(function (v) { return !/^dates?$/i.test(v[0]); }).slice(0, 5);
      if (f.length) html += '<ul class="ask-list">' + f.map(function (v) { return '<li><b>' + esc(v[0]) + '</b>: ' + esc(v[1]) + '</li>'; }).join('') + '</ul>';
    }
    html += '<div class="ask-links"><a href="' + href(x.u) + '">Open the page</a>' + (past ? '' : (x.l || []).map(function (l) { return '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + '</a>'; }).join('')) + '</div>';
    return html + addedList(r.L.slice(1, 4), 'Also');
  }
  function addedList(L, say) {
    return L.length ? '<p class="ask-sub">' + say + '</p><ul class="ask-notices">' + L.map(function (o) { return '<li><a href="' + href(o.x.u) + '"><time>' + esc([state(o.x), days(o.x)].filter(Boolean).join(' · ')) + '</time>' + esc(o.x.t) + '</a></li>'; }).join('') + '</ul>' : '';
  }

  /* the site search, for names, places and anything the topics do not cover */
  var idxP = null;
  function index() {
    if (window.SEARCH_INDEX) return Promise.resolve(window.SEARCH_INDEX);
    if (!idxP) idxP = new Promise(function (ok) { var s = document.createElement('script'); s.src = root + 'assets/search-index.js'; s.onload = function () { ok(window.SEARCH_INDEX || []); }; s.onerror = function () { idxP = null; ok([]); }; document.head.appendChild(s); });
    return idxP;
  }
  var STOP = { 'the': 1, 'a': 1, 'an': 1, 'of': 1, 'in': 1, 'for': 1, 'to': 1, 'is': 1, 'what': 1, 'when': 1, 'where': 1, 'how': 1, 'i': 1, 'me': 1, 'my': 1, 'about': 1, 'please': 1, 'show': 1, 'tell': 1, 'and': 1, 'at': 1, 'newman': 1, 'college': 1,
    'are': 1, 'there': 1, 'any': 1, 'do': 1, 'does': 1, 'can': 1, 'which': 1, 'who': 1, 'get': 1, 'need': 1, 'want': 1, 'know': 1, 'details': 1, 'information': 1, 'info': 1,
    // Manglish words that carry no topic ("hostel undo", "fees ethra", "admission eppol")
    'eppol': 1, 'eppo': 1, 'ethra': 1, 'undo': 1, 'undu': 1, 'enthu': 1, 'entha': 1, 'engane': 1, 'evide': 1, 'aanu': 1, 'ano': 1, 'cheyyan': 1, 'cheyyum': 1, 'cheyyam': 1, 'vanno': 1, 'vannu': 1, 'kittum': 1, 'il': 1, 'nte': 1, 'ille': 1, 'venam': 1, 'para': 1, 'parayamo': 1, 'ariyan': 1 };
  function searchHits(idx, words) {
    var ws = words.filter(function (w) { return !STOP[w] && w.length > 1; });
    if (!ws.length) return [];
    var out = [];
    idx.forEach(function (it) {
      var t = it.t.toLowerCase(), b = (it.s + ' ' + it.b).toLowerCase(), s = 0, hits = 0;
      ws.forEach(function (w) { var inT = t.indexOf(w) > -1, inB = b.indexOf(w) > -1; if (inT || inB) hits++; s += (inT ? 6 : 0) + (inB ? 1 : 0); });
      if (hits === ws.length) out.push({ it: it, s: s + (it.k === 'person' && hits ? 2 : 0) });
    });
    return out.sort(function (a, b) { return b.s - a.s; }).slice(0, 5).map(function (o) { return o.it; });
  }

  /* the parts of every page (assets/ask-index.js): headings, smaller headings and words, so an answer can point to
     the right place on a page. Words are compared by their stem ("counselling", "counsellor" → "counsel"), rare words
     count for more than common ones, and a word that is in a heading counts for more than one in the text. */
  var secP = null, DF = null, NSEC = 0, VOCAB = null;
  function stem(w) {
    if (w.length <= 4) return w.length === 4 && /[^s]s$/.test(w) ? w.slice(0, 3) : w;
    var x = w.replace(/(?:ations?|ings?|ers?|ors?|ies|es|s|ed|ly|y)$/, '');
    if (x.length < 4) return w;
    var y = x.replace(/(.)\1$/, '$1');
    return y.length >= 4 ? y : x;
  }
  var SHORT = { id: 1, tc: 1, ug: 1, pg: 1, sc: 1, st: 1, pe: 1, cs: 1 };          // two-letter words worth searching for
  function stems(text) { return norm(text).split(' ').filter(function (w) { return (w.length > 2 || SHORT[w]) && !STOP[w]; }).map(stem); }
  /* other words the site uses for the same thing */
  var SYN = { drug: ['narcotic'], auditorium: ['hall', 'theatre'], chapel: ['church'], prayer: ['church'], theater: ['theatre'], wifi: ['internet'], gym: ['fitnes'], topper: ['rank'], lecturer: ['faculty', 'teacher'],
    job: ['placement', 'recruit'], vacancy: ['recruit'], fest: ['festival'], hod: ['head'], bus: ['transport', 'travel'], counsel: ['counsell'] };
  var SYN_S = null;
  function synonyms() {                       // the same list, by the stems of its words
    if (!SYN_S) { SYN_S = {}; Object.keys(SYN).forEach(function (k) { SYN_S[stem(k)] = SYN[k].map(stem); }); }
    return SYN_S;
  }
  function prep() {
    var L = window.ASK_INDEX || [];
    if (DF) return L;
    DF = {}; NSEC = L.length;
    L.forEach(function (e) {
      e._s = {}; e.w.split(' ').forEach(function (w) { var x = stem(w); if (!e._s[x]) { e._s[x] = 1; DF[x] = (DF[x] || 0) + 1; } });
      e._t = {}; stems(e.t).forEach(function (x) { e._t[x] = 1; });
      e._p = {}; stems(e.p).forEach(function (x) { e._p[x] = 1; });
      e._h = (e.h || []).map(function (h) { var o = {}; stems(h).forEach(function (x) { o[x] = 1; }); return o; });
    });
    VOCAB = Object.keys(DF);
    return L;
  }
  function sections() {
    if (window.ASK_INDEX) return Promise.resolve(prep());
    if (!secP) secP = new Promise(function (ok) { var s = document.createElement('script'); s.src = root + 'assets/ask-index.js'; s.onload = function () { ok(prep()); }; s.onerror = function () { secP = null; ok([]); }; document.head.appendChild(s); });
    return secP;
  }
  function known(x) {                         // a word of the question as the index has it, allowing one wrong letter
    if (DF[x]) return x;
    if (x.length < 5) return null;
    var best = null, bd = 9;
    for (var i = 0; i < VOCAB.length; i++) { var v = VOCAB[i]; if (v[0] === x[0] && Math.abs(v.length - x.length) <= 1 && v.length >= 5) { var d = lev(v, x); if (d < bd) { bd = d; best = v; if (d === 0) break; } } }
    return bd <= 1 ? best : null;
  }
  function sectionHits(L, raw, used) {
    // each word of the question, with the other words that mean the same, as the index has them
    var qs = [], seen = {}, exact = false;
    stems(raw).forEach(function (x) {
      var syn = synonyms()[x] || [];
      if (DF[x] || syn.some(function (y) { return DF[y]; })) exact = true;   // the word, or one that means the same, as written
      var alts = [x].concat(syn).map(known).filter(Boolean).filter(function (a, i, A) { return A.indexOf(a) === i; });
      if (alts.length && !seen[alts[0]]) { seen[alts[0]] = 1; qs.push(alts); }
    });
    if (!qs.length || (used && !exact)) return [];      // beside an answer, a guessed spelling alone is not enough
    var need = qs.length <= 2 ? qs.length : Math.ceil(qs.length * 0.67);
    var out = [];
    L.forEach(function (e) {
      var sc = 0, n = 0, sub = -1;
      var strong = false, generic = isGeneric(e.t), hc = [];
      qs.forEach(function (alts) {
        var best = 0;
        alts.forEach(function (x) {
          var idf = Math.log(1 + NSEC / DF[x]), w = 0;
          if (e._t[x]) { w = 3; if (!generic) strong = true; }
          e._h.forEach(function (h, i) { if (h[x]) { if (w < 2.5) w = 2.5; hc[i] = (hc[i] || 0) + idf; strong = true; } });
          if (!w && e._p[x]) w = 1.5;
          if (!w && e._s[x]) w = 1;
          if (idf * w > best) best = idf * w;
        });
        if (best) { n++; sc += best; }
      });
      hc.forEach(function (c, i) { if (sub < 0 || c > hc[sub]) sub = i; });   // the smaller heading with the most (and rarest) words of the question
      if (n >= need) out.push({ e: e, s: sc, sub: sub, strong: strong });
    });
    out.sort(function (a, b) { return b.s - a.s; });
    var seen = {}, res = [];
    for (var i = 0; i < out.length && res.length < 5; i++) {
      var k = out[i].e.u + '|' + out[i].sub;
      if (seen[k]) continue; seen[k] = 1;
      if (res.length && out[i].s < res[0].s * 0.35) break;   // much weaker than the best: leave it out
      res.push(out[i]);
    }
    return res;
  }
  var GENERIC = /^(about|about us|overview|introduction|welcome|notice board|home|highlights|at a glance|history of the department|activities|news and activities|sections)\b/i;
  function isGeneric(t) { return GENERIC.test(t); }
  function sectionLink(r) {
    var e = r.e, t = isGeneric(e.t) ? e.p : e.t;
    var label = r.sub >= 0 ? e.h[r.sub] : t, small = r.sub >= 0 ? (e.p === t ? e.p : e.p + ' · ' + t) : (e.p === t ? '' : e.p);
    return { u: e.u, t: label, s: small, strong: r.strong };
  }

  /* the panel */
  var panel, log, input, opener;
  function build() {
    panel = document.createElement('div');
    panel.className = 'ask'; panel.id = 'ask-panel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-labelledby', 'ask-h');
    panel.innerHTML = '<div class="ask-head"><span class="ask-ic" aria-hidden="true">✦</span><div><h2 id="ask-h">Ask Newman</h2><p>Quick answers from this website</p></div>'
      + '<button type="button" class="ask-x" aria-label="Close Ask Newman">×</button></div>'
      + '<div class="ask-log" aria-live="polite"></div>'
      + '<form class="ask-form" autocomplete="off"><label class="sr" for="ask-q">Your question</label><input id="ask-q" type="text" maxlength="160" placeholder="Ask about admissions, exams, results…" enterkeyhint="send">'
      + '<button type="submit" aria-label="Ask">➤</button></form>'
      + '<p class="ask-note">Answers come only from this website. Nothing you type leaves your browser.</p>';
    document.body.appendChild(panel);
    log = panel.querySelector('.ask-log'); input = panel.querySelector('#ask-q');
    panel.querySelector('.ask-x').addEventListener('click', close);
    panel.querySelector('.ask-form').addEventListener('submit', function (e) { e.preventDefault(); var q = input.value.trim(); if (q) { input.value = ''; ask(q); } });
    panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    panel.addEventListener('click', function (e) { var c = e.target.closest('[data-q]'); if (c) ask(c.getAttribute('data-q')); });
    bot('<p>Hello! What would you like to find? Ask in a few words, in English or Malayalam, or choose a topic.</p>'
      + '<div class="ask-chips">' + ['Admissions', 'Exam time table', 'Results', 'Programmes', 'Departments', 'Scholarships', 'Fees', 'Contact'].map(function (x) { return '<button type="button" class="ask-chip" data-q="' + x + '">' + x + '</button>'; }).join('') + '</div>');
  }
  function bubble(cls, html) { var m = document.createElement('div'); m.className = 'ask-msg ' + cls; m.innerHTML = html; log.appendChild(m); log.scrollTop = log.scrollHeight; return m; }
  function bot(html) { return bubble('bot', html); }
  function links(L) { return L && L.length ? '<div class="ask-links">' + L.map(function (x) { return '<a href="' + href(x[1]) + '">' + esc(x[0]) + '</a>'; }).join('') + '</div>' : ''; }

  function ask(raw) {
    bubble('me', esc(raw));
    // English words in Malayalam letters are read against the words Ask Newman knows, teachers' names included
    if (/[\u0d00-\u0d7f]/.test(raw) && !window.SEARCH_INDEX) { index().then(function () { answer(raw); }); return; }
    answer(raw);
  }
  function answer(asked) {
    var raw = mlEnglish(asked);
    var q = norm(raw), words = q.split(' ');
    var tops = topicsFor(q, words), dept = deptFor(q, words), html = '', used = false;
    var role = roleAnswer(q, dept);
    if (role) {
      html += role.html + links(role.links); used = true;
      // the position answers the question: only a topic that fits strongly as well, and none about the Principal,
      // the departments or the programmes ("nodal officer" is not the office, "fyugp nodal officer" not the programmes)
      tops = tops.filter(function (x) { return x.s >= 2 && x.t.fn !== principal && x.t.fn !== depts && x.t.fn !== programmes; }).slice(0, 1);
      if (!role.heads) dept = null;
    }
    // something added in the admin: it answers first, unless the words are also a topic, a department or a post ("scholarship",
    // "economics"); then it is listed below that answer
    var added = role ? null : addedFor(q), lead = null;
    if (added) {
      var rest = added.about.join(' '), other = added.L[0].label ? tops.length || dept : (rest && (topicsFor(rest, added.about).length || deptFor(rest, added.about)));
      if (!other) { lead = added.L[0].x; html += addedAnswer(added); used = true; tops = []; dept = null; }
    }
    if (dept) { var a = deptAnswer(dept, roleWords(q).indexOf('head') > -1); html += a.html + links(a.links); used = true; }
    if (dept) tops = tops.filter(function (x) { return x.t.fn !== depts && x.t.fn !== programmes; });   // the department answer covers these
    tops.slice(0, dept ? 1 : 2).forEach(function (x, i) {
      if (i === 1 && x.s < tops[0].s) return;                 // a second topic only when it fits as well as the first
      var t = x.t, r = t.fn ? t.fn() : null;
      html += (t.say ? '<p>' + esc(t.say) + '</p>' : '') + (r ? r.html : '') + (t.notices ? noticeList(t.notices) : '') + links(r && r.links ? r.links : t.links);
      used = true;
    });
    if (added && !lead) { html += addedList(added.L.slice(0, 3), 'Recently added'); used = true; }
    var m = bot(html || '<p class="ask-wait">Looking…</p>');
    Promise.all([index(), sections()]).then(function (r) {
      var idx = r[0], secs = r[1];
      var linked = {}, linkedFull = {};
      var labels = {};
      [].forEach.call(m.querySelectorAll('a[href]'), function (a) { var h = a.getAttribute('href'), t = a.textContent.trim().toLowerCase(); linked[h.split('#')[0]] = 1; linkedFull[h] = (linkedFull[h] || '') + '|' + t; labels['|' + t] = 1; });
      var ws = words.filter(function (w) { return !STOP[w] && w.length > 2; });
      var people = searchHits(idx, words).filter(function (it) {
        if (linked[root + it.u.split('#')[0]]) return false;
        if (!used) return true;
        var t = it.t.toLowerCase(); return ws.some(function (w) { return t.indexOf(w) > -1; });   // beside an answer: only pages named for the question
      });
      var parts = sectionHits(secs, raw, used).map(sectionLink).filter(function (it) {
        var h = root + it.u;
        if (lead && h.split('#')[0] === href(lead.u)) return false;      // the page that already answers
        if (linkedFull[h] && (!it.strong || linkedFull[h].indexOf('|' + it.t.toLowerCase()) > -1)) return false;   // the same place under the same name
        if (labels['|' + it.t.toLowerCase()]) return false;  // a name the answer already gives
        return !used || it.strong;                           // beside an answer: only parts named for the question
      });
      // names of people first when the question is a name; otherwise the parts of pages first
      var named = people.length && people[0].k === 'person' && ws.length > 0 && ws.every(function (w) { return people[0].t.toLowerCase().indexOf(w) > -1; });
      var hits = (named ? people.slice(0, 3).concat(parts) : parts.concat(people)).filter(function (it, i, a) {
        for (var j = 0; j < i; j++) if (a[j].u === it.u || a[j].t.toLowerCase() === it.t.toLowerCase()) return false;   // one link per place and per name
        return true;
      }).slice(0, used ? 3 : 5);
      if (hits.length) {
        m.insertAdjacentHTML('beforeend', '<p class="ask-sub">' + (used ? 'Also on the site' : 'Pages that match') + '</p><div class="ask-links col">'
          + hits.map(function (it) { return '<a href="' + root + it.u + '"><b>' + esc(it.t) + '</b>' + (it.s ? '<small>' + esc(it.s) + '</small>' : '') + '</a>'; }).join('') + '</div>');
      }
      if (!used && !hits.length) {
        m.innerHTML = '<p>Sorry, I could not find that on the website. Try other words, or one of these:</p><div class="ask-chips">'
          + ['Admissions', 'Examinations', 'Results', 'Contact'].map(function (x) { return '<button type="button" class="ask-chip" data-q="' + x + '">' + x + '</button>'; }).join('') + '</div>'
          + links([['Site map', 'sitemap.html'], ['Contact the college', 'contact.html']]);
      } else if (!used) {
        var w = m.querySelector('.ask-wait'); if (w) w.remove();
      }
      log.scrollTop = log.scrollHeight;
    });
  }
  function open(btn) {
    opener = btn || document.activeElement; data();
    if (!panel) build();
    index(); sections();                          // fetched now, so the first answer needs no wait
    panel.classList.add('open'); document.documentElement.classList.add('ask-open');
    setTimeout(function () { input.focus(); }, 30);
  }
  function close() {
    if (!panel) return;
    panel.classList.remove('open'); document.documentElement.classList.remove('ask-open');
    if (opener && opener.focus) opener.focus();
  }
  // read: how a question is read (English words in Malayalam letters written in English), for the tests
  window.AskNewman = { open: open, close: close, ask: function (q) { open(); ask(q); }, read: function (q) { data(); return mlEnglish(q); } };
})();
