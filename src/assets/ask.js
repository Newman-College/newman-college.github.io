/* Ask Newman — quick help for visitors (Newman College, 18 December 2026).
   It understands short questions and keywords in English, Malayalam and Manglish ("exam time table", "admission
   last date", "physics hod", "പരീക്ഷ", "fees") and answers with the right pages, the latest notices and matching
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
  function norm(s) { return String(s).toLowerCase().normalize('NFC').replace(/[’'`]/g, '').replace(/[^\p{L}\p{M}\p{N}+\s]/gu, ' ').replace(/\s+/g, ' ').trim(); }
  function fmt(d) { var x = new Date(d + 'T00:00:00'); return isNaN(x) ? d : x.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); }
  function lev(a, b) {                      // edit distance, for small spelling mistakes ("admision", "scholarshp")
    if (Math.abs(a.length - b.length) > 1) return 2;
    var p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) { var q = [i]; for (j = 1; j <= b.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = q; }
    return p[b.length];
  }

  /* What a visitor may ask about: keywords (English, Malayalam, Manglish), a one-line answer, the pages, and the
     notices to list. The pages are the site's own; their addresses are written as in the build (x.html#part). */
  var TOPICS = [
    { k: ['admission', 'admissions', 'admit', 'apply', 'application', 'join', 'joining', 'seat', 'seats', 'prospectus', 'eligibility', 'last date', 'cap', 'community quota', 'management quota', 'pravesanam', 'പ്രവേശനം', 'അഡ്മിഷൻ', 'അപേക്ഷ'],
      say: 'Admissions: the programmes, how to apply, the quotas, the documents you need and the important dates.',
      links: [['Admissions', 'admissions.html'], ['How to apply', 'admissions.html#apply'], ['Important dates', 'admissions.html#dates'], ['Documents', 'admissions.html#documents'], ['Admission help desk', 'admissions.html#helpdesk']], notices: 'admissions' },
    { k: ['time table', 'timetable', 'timetables', 'exam date', 'exam dates', 'exam schedule', 'ടൈം ടേബിൾ'],
      say: 'Examination time tables are published on the Time tables page, newest first.',
      links: [['Time tables', 'timetables.html'], ['Examination calendar', 'exam-calendar.html'], ['Exam notifications', 'exam-notifications.html']], notices: 'exams' },
    { k: ['exam', 'exams', 'examination', 'examinations', 'registration', 'hall ticket', 'hallticket', 'supplementary', 'improvement', 'revaluation', 'internal', 'internals', 'pareeksha', 'പരീക്ഷ'],
      say: 'Examinations: notifications, time tables, fees, applications and answers to common questions.',
      links: [['Examinations', 'examinations.html'], ['Exam notifications', 'exam-notifications.html'], ['Time tables', 'timetables.html'], ['Exam fees', 'exam-fees.html'], ['Exam applications', 'exam-applications.html'], ['Internal evaluation', 'internal-evaluation.html'], ['Exam questions and answers', 'exam-faq.html']], notices: 'exams' },
    { k: ['result', 'results', 'marks', 'grade card', 'rank', 'ranks', 'rank holder', 'rank holders', 'topper', 'toppers', 'phalam', 'ഫലം', 'റിസൾട്ട്'],
      say: 'Results and rank holders.',
      links: [['Results', 'examinations.html#results'], ['Rank holders', 'rank-holders.html'], ['Result analysis', 'examinations.html#analysis']], notices: 'results' },
    { k: ['programme', 'programmes', 'program', 'programs', 'course', 'courses', 'degree', 'degrees', 'ug', 'pg', 'bsc', 'ba', 'bcom', 'msc', 'ma', 'mcom', 'honours', 'fyugp', 'subject', 'subjects', 'കോഴ്സ്'],
      say: 'Programmes offered at Newman College.', fn: programmes },
    { k: ['department', 'departments', 'dept', 'depts', 'hod', 'head of department', 'faculty', 'teacher', 'teachers', 'staff', 'വകുപ്പ്'],
      say: 'The departments of the college. Choose one to see its teachers, programmes and research.', fn: depts },
    { k: ['fee', 'fees', 'fee structure', 'payment', 'pay', 'online payment', 'pay fees', 'ഫീസ്'],
      say: 'College and examination fees are paid online through the fee payment portal. New students: see Fees and Documents under Admissions.',
      links: [['Fee payment portal', 'portals.html'], ['Fees and documents', 'admissions.html#documents'], ['Examination fees', 'exam-fees.html']] },
    { k: ['scholarship', 'scholarships', 'stipend', 'egrantz', 'e grantz', 'grant', 'concession', 'concessions', 'സ്കോളർഷിപ്പ്'],
      say: 'Scholarships, endowments and fee concessions.',
      links: [['Scholarships', 'scholarships.html'], ['Government scholarships', 'scholarships.html#government'], ['Fee concessions', 'scholarships.html#concessions'], ['Endowment awards', 'scholarships.html#awards']] },
    { k: ['contact', 'phone', 'phone number', 'number', 'call', 'email', 'mail', 'e mail', 'address', 'location', 'map', 'reach', 'route', 'directions', 'where', 'ഫോൺ', 'വിലാസം'],
      fn: contact },
    { k: ['principal', 'office', 'administration', 'management', 'manager', 'vice principal', 'bursar', 'office staff'],
      say: 'The Principal and the college administration.',
      links: [['Principal', 'administration.html#principal'], ['Administration', 'administration.html'], ['Office staff', 'administration.html#staff'], ['Management', 'administration.html#management']] },
    { k: ['library', 'books', 'book', 'e books', 'ebooks', 'e resources', 'reading room', 'ലൈബ്രറി'],
      say: 'The library: books, journals, e-resources and timings.', links: [['Library', 'library.html']] },
    { k: ['hostel', 'hostels', 'accommodation', 'stay', 'mess', 'canteen', 'food', 'ഹോസ്റ്റൽ'],
      say: 'Hostels and the canteen are described under Facilities.',
      links: [['Hostel and student life', 'facilities.html#student-life'], ['Canteen and amenities', 'facilities.html#amenities']] },
    { k: ['facility', 'facilities', 'lab', 'labs', 'laboratory', 'computer', 'computers', 'sports', 'ground', 'gym', 'stadium', 'bus', 'transport', 'atm', 'bank', 'wifi'],
      say: 'Facilities on the campus.',
      links: [['Facilities', 'facilities.html'], ['Learning facilities', 'facilities.html#learning'], ['Sports', 'facilities.html#sports'], ['Amenities', 'facilities.html#amenities']] },
    { k: ['calendar', 'academic calendar', 'holiday', 'holidays', 'working days', 'vacation', 'semester start', 'class start'],
      say: 'The academic calendar and the examination calendar.',
      links: [['Academic calendar', 'academics.html#calendar'], ['Examination calendar', 'exam-calendar.html']] },
    { k: ['research', 'phd', 'ph d', 'doctorate', 'guide', 'guides', 'research guide', 'research centre', 'scholar', 'scholars', 'publication', 'publications', 'journal', 'journals', 'project', 'projects', 'patent', 'patents', 'ഗവേഷണം'],
      say: 'Research at Newman: six research centres of MG University, guides, scholars, projects and publications.',
      links: [['Research', 'research.html'], ['Research guides', 'research.html#guides'], ['PhD scholars', 'research.html#scholars'], ['Funded projects', 'research.html#projects'], ['Publications', 'publications.html']] },
    { k: ['naac', 'accreditation', 'a++', 'iqac', 'nirf', 'kirf', 'ranking', 'rankings', 'aqar', 'ssr'],
      say: 'Newman College is accredited by NAAC with A++ (CGPA 3.71) and ranked 21st in KIRF 2025.',
      links: [['NAAC accreditation', 'iqac.html#naac'], ['KIRF ranking', 'iqac.html#rankings'], ['IQAC', 'iqac.html'], ['NIRF', 'nirf.html']] },
    { k: ['ncc', 'nss', 'club', 'clubs', 'placement', 'placements', 'job', 'jobs', 'career', 'internship', 'internships', 'arts', 'union', 'student union', 'activities'],
      say: 'Campus life: NCC, NSS, clubs and the placement cell.',
      links: [['NCC', 'campus-life.html#ncc'], ['NSS', 'campus-life.html#nss'], ['Clubs', 'campus-life.html#clubs'], ['Placement', 'campus-life.html#placement']] },
    { k: ['grievance', 'complaint', 'complaints', 'ragging', 'anti ragging', 'women cell', 'icc', 'harassment', 'sc st', 'minority', 'obc', 'counselling'],
      say: 'Cells and committees for students, and how to raise a grievance.',
      links: [['Grievance', 'grievance.html'], ['Cells and committees', 'cells.html'], ['Anti-ragging', 'cells.html#anti-ragging'], ['Internal Committee', 'cells.html#icc']] },
    { k: ['alumni', 'old student', 'old students', 'former students', 'alumni association'],
      say: 'Former students: the alumni association and portal.', links: [['Alumni', 'alumni.html']] },
    { k: ['notice', 'notices', 'news', 'latest', 'announcement', 'announcements', 'circular', 'circulars', 'update', 'updates', 'event', 'events'],
      say: 'The latest notices.', links: [['All notices', 'notices.html']], notices: 'latest' },
    { k: ['syllabus', 'syllabi', 'curriculum', 'outcome', 'outcomes', 'obe'],
      say: 'Programmes and their syllabi, and the learning outcomes.',
      links: [['Programmes', 'academics.html'], ['Learning outcomes', 'academics.html#outcomes']] },
    { k: ['tender', 'tenders', 'quotation', 'quotations'], say: 'Tenders invited by the college.', links: [['Tenders', 'tenders.html']] },
    { k: ['rti', 'right to information'], say: 'Right to Information.', links: [['RTI', 'rti.html']] },
    { k: ['gallery', 'photo', 'photos', 'video', 'videos'], say: 'Photographs and videos.', links: [['Gallery', 'gallery.html']] },
    { k: ['ignou', 'distance education', 'study centre'], say: 'The IGNOU Study Centre (code 1408).', links: [['IGNOU Study Centre', 'academics.html#ignou']] },
    { k: ['achievement', 'achievements', 'award', 'awards', 'prize', 'prizes', 'medal'], say: 'Achievements of students and teachers.', links: [['Achievements', 'achievements.html']] },
    { k: ['history', 'about', 'founded', 'vision', 'mission', 'motto', 'newman'], say: 'Newman College was founded in 1964, the first college of Idukki district.', links: [['About the college', 'about.html'], ['History', 'about.html#history'], ['Vision and mission', 'about.html#vision']] }
  ];
  /* short names people use for departments */
  var DEPT_ALIAS = { maths: 'mathematics', math: 'mathematics', stats: 'statistics', chem: 'chemistry', phy: 'physics', bot: 'botany', zoo: 'zoology', eco: 'economics', econ: 'economics', biotech: 'biotechnology', pe: 'physical education', psych: 'psychology', pol: 'political science', politics: 'political science', 'self financing': 'commerce (self-financing)', 'b com': 'commerce', bcom: 'commerce' };

  function hasWord(words, q, kw) {
    if (kw.indexOf(' ') > -1) return q.indexOf(kw) > -1 ? 3 : 0;
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      if (w === kw) return 2;
      if (kw.length >= 5 && w.length >= 5 && lev(w, kw) <= 1) return 1.5;
      if (kw.length >= 5 && w.length >= 4 && kw.indexOf(w) === 0) return 1;        // "admis", "scholar"
    }
    return 0;
  }
  function topicsFor(q, words) {
    return TOPICS.map(function (t) {
      var best = 0, n = 0;
      t.k.forEach(function (kw) { var h = hasWord(words, q, norm(kw)); if (h) { n++; if (h > best) best = h; } });
      return { t: t, s: best + n * 0.01 };                    // the best match, then the number of words that match
    }).filter(function (x) { return x.s >= 1; }).sort(function (a, b) { return b.s - a.s; });
  }
  function deptFor(q, words) {
    var best = null;
    (D.depts || []).forEach(function (d) {
      var n = norm(d.n);
      if (q.indexOf(n) > -1 && (!best || n.length > norm(best.n).length)) best = d;
    });
    if (best) return best;
    Object.keys(DEPT_ALIAS).forEach(function (a) {
      if (best) return;
      if ((a.indexOf(' ') > -1 ? q.indexOf(a) > -1 : words.indexOf(a) > -1)) best = (D.depts || []).filter(function (d) { return norm(d.n) === DEPT_ALIAS[a]; })[0] || null;
    });
    if (best) return best;
    (D.depts || []).forEach(function (d) { if (!best && words.some(function (w) { return w.length >= 6 && lev(w, norm(d.n)) <= 1; })) best = d; });
    return best;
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
  function contact() {
    var c = D.contact || {};
    var tel = (c.phones || []).map(function (p) { return '<a href="tel:' + p.replace(/[^\d+]/g, '') + '">' + esc(p) + '</a>'; }).join(', ');
    return { html: '<p>' + esc(c.address || '') + '</p><p>Phone: ' + tel + '<br>E-mail: <a href="mailto:' + esc(c.email || '') + '">' + esc(c.email || '') + '</a></p>',
      links: [['Contact and directions', 'contact.html'], ['Send an enquiry', 'contact.html#enquiry']] };
  }
  function deptAnswer(d) {
    var progs = (d.p || []).map(function (p) { return esc(p[1]); });
    return { html: '<p><b>' + esc(d.n) + '</b>' + (progs.length ? ': ' + progs.join(', ') + '.' : '.') + '</p>',
      links: [['Department of ' + d.n, d.u], ['Teachers', d.u + '#faculty'], ['Research', d.u + '#research']] };
  }
  function noticeList(key) {
    var L = ((D.notices || {})[key] || []).slice(0, 4);
    if (!L.length) return '';
    return '<ul class="ask-notices">' + L.map(function (n) { return '<li><a href="' + href(n.u) + '"><time>' + esc(fmt(n.d)) + '</time>' + esc(n.t) + '</a></li>'; }).join('') + '</ul>';
  }

  /* the site search, for names, places and anything the topics do not cover */
  var idxP = null;
  function index() {
    if (window.SEARCH_INDEX) return Promise.resolve(window.SEARCH_INDEX);
    if (!idxP) idxP = new Promise(function (ok) { var s = document.createElement('script'); s.src = root + 'assets/search-index.js'; s.onload = function () { ok(window.SEARCH_INDEX || []); }; s.onerror = function () { idxP = null; ok([]); }; document.head.appendChild(s); });
    return idxP;
  }
  var STOP = { 'the': 1, 'a': 1, 'an': 1, 'of': 1, 'in': 1, 'for': 1, 'to': 1, 'is': 1, 'what': 1, 'when': 1, 'where': 1, 'how': 1, 'i': 1, 'me': 1, 'my': 1, 'about': 1, 'please': 1, 'show': 1, 'tell': 1, 'and': 1, 'at': 1, 'newman': 1, 'college': 1 };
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
    var q = norm(raw), words = q.split(' ');
    var tops = topicsFor(q, words), dept = deptFor(q, words), html = '', used = false;
    if (dept) { var a = deptAnswer(dept); html += a.html + links(a.links); used = true; }
    if (dept) tops = tops.filter(function (x) { return x.t.fn !== depts && x.t.fn !== programmes; });   // the department answer covers these
    tops.slice(0, dept ? 1 : 2).forEach(function (x, i) {
      if (i === 1 && x.s < tops[0].s) return;                 // a second topic only when it fits as well as the first
      var t = x.t, r = t.fn ? t.fn() : null;
      html += (t.say ? '<p>' + esc(t.say) + '</p>' : '') + (r ? r.html : '') + (t.notices ? noticeList(t.notices) : '') + links(r ? r.links : t.links);
      used = true;
    });
    var m = bot(html || '<p class="ask-wait">Looking…</p>');
    index().then(function (idx) {
      var linked = {}; [].forEach.call(m.querySelectorAll('a[href]'), function (a) { linked[a.getAttribute('href').split('#')[0]] = 1; });
      var ws = words.filter(function (w) { return !STOP[w] && w.length > 2; });
      var hits = searchHits(idx, words).filter(function (it) {
        if (linked[root + it.u.split('#')[0]]) return false;
        if (!used) return true;
        var t = it.t.toLowerCase(); return ws.some(function (w) { return t.indexOf(w) > -1; });   // beside an answer: only pages named for the question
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
    panel.classList.add('open'); document.documentElement.classList.add('ask-open');
    setTimeout(function () { input.focus(); }, 30);
  }
  function close() {
    if (!panel) return;
    panel.classList.remove('open'); document.documentElement.classList.remove('ask-open');
    if (opener && opener.focus) opener.focus();
  }
  window.AskNewman = { open: open, close: close, ask: function (q) { open(); ask(q); } };
})();
