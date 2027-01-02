/* Newman College, Thodupuzha — site interactions (no external libraries, no cookies) */
(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var reduceMotion = (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) || document.documentElement.classList.contains('a11y-motion');
  var smooth = reduceMotion ? 'auto' : 'smooth';
  var store = {
    get: function (k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { if (v === null) window.localStorage.removeItem(k); else window.localStorage.setItem(k, v); } catch (e) {} }
  };
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- image fallbacks: hide broken images so the styled backdrop shows ---------- */
  $$('img[data-fb]').forEach(function (img) {
    function fail() { var sm = img.dataset.small; if (sm && img.getAttribute('src') !== sm) { img.src = sm; return; } img.style.display = 'none'; var z = img.closest('[data-zoom]'); if (z) z.removeAttribute('data-zoom'); if (img.dataset.fb === 'brand') { var b = img.closest('.brand'); if (b) b.classList.add('show-name'); } }
    function ok() { img.classList.add('ok'); }
    if (img.complete && img.getAttribute('src')) { if (img.naturalWidth === 0) fail(); else ok(); }
    img.addEventListener('error', fail); img.addEventListener('load', ok);
  });

  /* ---------- mobile nav + mega menus ---------- */
  var nav = $('.nav'), scrim = $('.scrim');
  function closeNav() { if (nav) nav.classList.remove('open'); if (scrim) scrim.classList.remove('on'); document.body.style.overflow = ''; }
  $$('[data-open-nav]').forEach(function (b) { b.addEventListener('click', function () { nav.classList.add('open'); scrim.classList.add('on'); document.body.style.overflow = 'hidden'; }); });
  $$('[data-close-nav]').forEach(function (b) { b.addEventListener('click', closeNav); });
  if (scrim) scrim.addEventListener('click', closeNav);
  $$('.nav > ul > li > button').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      var li = btn.parentElement, was = li.classList.contains('open');
      closeMenus();
      if (!was) li.classList.add('open');
      btn.setAttribute('aria-expanded', String(!was));
      e.stopPropagation();
    });
  });
  $$('.u-drop > button').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      $$('.u-drop.open').forEach(function (o) { if (o !== btn.parentElement) { o.classList.remove('open'); var b = $('button', o); if (b) b.setAttribute('aria-expanded', 'false'); } });   // only one menu open at a time
      $$('.nav > ul > li.open').forEach(function (o) { o.classList.remove('open'); });
      var on = btn.parentElement.classList.toggle('open'); btn.setAttribute('aria-expanded', String(on)); e.stopPropagation();
    });
  });
  function closeMenus(except) {
    $$('.nav > ul > li.open').forEach(function (o) { if (o !== except) { o.classList.remove('open'); var b = $('button', o); if (b) b.setAttribute('aria-expanded', 'false'); } });
    $$('.u-drop.open').forEach(function (o) { if (o !== except) { o.classList.remove('open'); var b = $('button', o); if (b) b.setAttribute('aria-expanded', 'false'); } });
  }
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav')) $$('.nav > ul > li.open').forEach(function (o) { o.classList.remove('open'); var b = $('button', o); if (b) b.setAttribute('aria-expanded', 'false'); });
    if (!e.target.closest('.u-drop')) $$('.u-drop.open').forEach(function (o) { o.classList.remove('open'); var b = $('button', o); if (b) b.setAttribute('aria-expanded', 'false'); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var openLi = $('.nav > ul > li.open, .u-drop.open');
    if (openLi) { var b = $('button', openLi); closeMenus(); if (b) b.focus(); }
    if (nav && nav.classList.contains('open')) closeNav();
  });

  /* ---------- page tabs (department pages) ---------- */
  var panels = $$('.panel');
  function openTab(id, scroll) {
    var target = panels.filter(function (p) { return p.id === id; })[0];
    if (!target) return false;
    panels.forEach(function (p) { p.classList.toggle('on', p === target); });
    $$('[data-tab]').forEach(function (a) { var on = a.dataset.tab === id; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    // Bring the chosen panel's start into view, just below the header and the tab bar. The tab bar sticks under the
    // header, so its own position says nothing about the page: measure from the panel, which does not stick.
    if (scroll && target) {
      var tb = $('.tabbar'), hd = document.querySelector('header');
      var above = (hd ? hd.getBoundingClientRect().height : 70) + (tb ? tb.getBoundingClientRect().height : 0) + 12;
      var top = target.getBoundingClientRect().top + window.pageYOffset - above;
      if (window.pageYOffset > top || target.getBoundingClientRect().top > window.innerHeight * 0.6) window.scrollTo({ top: Math.max(0, top), behavior: smooth });
    }
    return true;
  }
  if (panels.length) {
    $$('[data-tab]').forEach(function (a) {
      a.addEventListener('click', function (e) { if (openTab(a.dataset.tab, true)) { e.preventDefault(); history.replaceState(null, '', '#' + a.dataset.tab); } });
    });
    function openFor(h, scroll) {   // a panel id, or the id of something inside a panel
      if (openTab(h, scroll)) return true;
      var el = h && document.getElementById(h), p = el && el.closest('.panel');
      if (p && openTab(p.id, false)) { el.scrollIntoView({ behavior: scroll ? smooth : 'auto' }); return true; }
      return false;
    }
    var h = decodeURIComponent(location.hash.replace('#', ''));
    if (!openFor(h, false)) openTab(panels[0].id, false);
    window.addEventListener('hashchange', function () { openFor(decodeURIComponent(location.hash.replace('#', '')), true); });
  }

  /* ---------- sub tabs (research guides / scholars / PhDs / projects) ---------- */
  $$('[data-subtabs]').forEach(function (wrap) {
    var btns = $$('button', wrap), box = wrap.nextElementSibling, subs = $$('.sub', box), uid = 'st' + Math.random().toString(36).slice(2, 7);
    wrap.setAttribute('role', 'tablist');
    btns.forEach(function (b, k) { b.setAttribute('role', 'tab'); b.id = b.id || uid + 't' + k; if (subs[k]) { subs[k].setAttribute('role', 'tabpanel'); subs[k].id = subs[k].id || uid + 'p' + k; subs[k].setAttribute('aria-labelledby', b.id); b.setAttribute('aria-controls', subs[k].id); } });
    function sel(i, focus) { btns.forEach(function (b, k) { var on = k === i; b.classList.toggle('on', on); b.setAttribute('aria-selected', String(on)); b.tabIndex = on ? 0 : -1; }); subs.forEach(function (s, k) { s.classList.toggle('on', k === i); }); if (focus) btns[i].focus(); }
    btns.forEach(function (b, k) {
      b.addEventListener('click', function () { sel(k); });
      b.addEventListener('keydown', function (ev) { var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0; if (d) { ev.preventDefault(); sel((k + d + btns.length) % btns.length, true); } });
    });
    sel(0);
  });

  /* ---------- faculty directory filter ---------- */
  var fq = $('#fq'), fd = $('#fd');
  if (fq && fd) {
    var cards = $$('.people .person'), cnt = $('#fcount');
    function run() {
      var q = fq.value.trim().toLowerCase(), d = fd.value, shown = 0;
      cards.forEach(function (c) {
        var ok = (!q || c.textContent.toLowerCase().indexOf(q) > -1) && (!d || c.dataset.dept === d);
        c.style.display = ok ? '' : 'none'; if (ok) shown++;
      });
      if (cnt) cnt.textContent = shown + ' of ' + cards.length + ' faculty members';
    }
    try { var pd = new URLSearchParams(location.search).get('dept'); if (pd && fd.querySelector('option[value="' + pd + '"]')) fd.value = pd; } catch (err) {}
    var fs = $('#fs'), box = $('#fpeople');
    function sortCards() {
      if (!fs || !box) return;
      var v = fs.value, arr = cards.slice();
      arr.sort(function (a, b) {
        var ka = a.dataset.key || '', kb = b.dataset.key || '';
        if (v === 'dept') { var da = a.dataset.dname || '', db = b.dataset.dname || ''; if (da !== db) return da.localeCompare(db); var oa = +(a.dataset.dorder || 999), ob = +(b.dataset.dorder || 999); if (oa !== ob) return oa - ob; return ka.localeCompare(kb); }   // the department page's order
        if (v === 'lead') { var ra = +(a.dataset.rank || 9), rb = +(b.dataset.rank || 9); if (ra !== rb) return ra - rb; }
        return ka.localeCompare(kb);
      });
      arr.forEach(function (c) { box.appendChild(c); });
    }
    if (fs) fs.addEventListener('change', function () { sortCards(); run(); });
    fq.addEventListener('input', run); fd.addEventListener('change', run); sortCards(); run();
  }

  /* ---------- site search ---------- */
  var sbox = $('.search'), sin = $('#sq'), sres = $('#sres'), root = document.body.dataset.root || '';
  var KIND = { dept: ['Departments', 'D'], school: ['Schools', 'S'], person: ['People', 'P'], page: ['Pages', '¶'] };
  var ORDERK = ['dept', 'school', 'person', 'page'];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function hint() {
    var ex = ['Admissions', 'Physics', 'NAAC', 'Research guide', 'Governing Body', 'Library'];
    sres.innerHTML = '<div class="hint">Search departments, schools, teachers and pages. Try: ' + ex.map(function (x) { return '<button type="button" data-q="' + x + '">' + x + '</button>'; }).join('') + '</div>';
    $$('[data-q]', sres).forEach(function (b) { b.addEventListener('click', function () { sin.value = b.dataset.q; run(); sin.focus(); }); });
  }
  var idxState = window.SEARCH_INDEX ? 'ready' : 'idle';
  function loadIndex() {
    if (idxState !== 'idle') return;
    idxState = 'loading';
    var sc = document.createElement('script');
    sc.src = root + 'assets/search-index.js';
    sc.async = true;
    sc.onload = function () { idxState = 'ready'; if (sbox && sbox.classList.contains('open')) run(); };
    sc.onerror = function () { idxState = 'idle'; sc.remove(); if (sres) sres.innerHTML = '<div class="hint err" role="alert">Search could not be loaded. Check your connection and try again, or use the menu above.</div>'; };
    document.head.appendChild(sc);
  }
  function run() {
    var q = sin.value.trim().toLowerCase(), idx = window.SEARCH_INDEX || [];
    if (q.length < 2) { hint(); return; }
    if (idxState !== 'ready') { sres.innerHTML = '<div class="hint" role="status"><span class="spin" aria-hidden="true"></span>Loading search…</div>'; loadIndex(); return; }
    var words = q.split(/\s+/), out = [];
    idx.forEach(function (it) {
      var t = it.t.toLowerCase(), b = (it.s + ' ' + it.b).toLowerCase(), score = 0, ok = true;
      words.forEach(function (w) { var inT = t.indexOf(w) > -1, inB = b.indexOf(w) > -1; if (!inT && !inB) ok = false; score += (inT ? 6 : 0) + (inB ? 1 : 0); });
      if (t.indexOf(q) === 0) score += 6;
      if (ok) out.push({ it: it, s: score });
    });
    if (!out.length) { sres.innerHTML = '<div class="hint" role="status">No pages match “' + esc(q) + '”. Check the spelling, or search for a department or a teacher\'s name.</div>'; return; }
    out.sort(function (a, b) { return b.s - a.s; });
    var html = '';
    // a group with a result named for the words comes before one that only mentions them ("ecology": the conference, then teachers)
    var named = {}; out.forEach(function (o) { if (o.s >= 6) named[o.it.k || 'page'] = 1; });
    ORDERK.filter(function (k) { return named[k]; }).concat(ORDERK.filter(function (k) { return !named[k]; })).forEach(function (k) {
      var g = out.filter(function (o) { return (o.it.k || 'page') === k; }).slice(0, k === 'person' ? 8 : 6);
      if (!g.length) return;
      html += '<div class="grp">' + KIND[k][0] + '</div>';
      html += g.map(function (o) {
        var it = o.it, sub = it.s;
        if (!sub) { var b = it.b, i = b.toLowerCase().indexOf(words[0]); sub = (i > 40 ? '…' : '') + b.substr(Math.max(0, i - 40), 130) + '…'; }
        var s = esc(sub);
        words.forEach(function (w) { if (w.length > 1) s = s.replace(new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); });
        return '<a href="' + root + it.u + '"><span class="ico">' + KIND[k][1] + '</span><span><b>' + esc(it.t) + '</b><small>' + s + '</small></span></a>';
      }).join('');
    });
    sres.innerHTML = html;
  }
  var lastFocus = null;
  function openSearch(q) { if (!sbox) return; lastFocus = document.activeElement; loadIndex(); sbox.classList.add('open'); document.body.style.overflow = 'hidden'; if (typeof q === 'string') sin.value = q; run(); setTimeout(function () { sin.focus(); }, 30); }
  function closeSearch() { if (sbox && sbox.classList.contains('open')) { sbox.classList.remove('open'); document.body.style.overflow = ''; if (lastFocus && lastFocus.focus) lastFocus.focus(); } }
  $$('[data-search]').forEach(function (b) { b.addEventListener('pointerenter', loadIndex, { once: true }); b.addEventListener('focus', loadIndex, { once: true }); });
  $$('[data-search]').forEach(function (b) { b.addEventListener('click', function () { openSearch(); }); });
  $$('[data-hero-search]').forEach(function (f) { f.addEventListener('submit', function (ev) { ev.preventDefault(); openSearch(f.q.value); }); });
  if (sbox) {
    sbox.addEventListener('click', function (ev) { if (ev.target === sbox) closeSearch(); });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') closeSearch();
      if (ev.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { ev.preventDefault(); openSearch(); }
      if (sbox.classList.contains('open') && (ev.key === 'ArrowDown' || ev.key === 'ArrowUp' || ev.key === 'Enter')) {
        var links = $$('a', sres), cur = links.indexOf($('a.sel', sres));
        if (ev.key === 'Enter') { if (cur > -1) { ev.preventDefault(); location.href = links[cur].href; } else if (links[0] && document.activeElement === sin) { ev.preventDefault(); location.href = links[0].href; } return; }
        ev.preventDefault(); if (!links.length) return;
        cur = ev.key === 'ArrowDown' ? Math.min(links.length - 1, cur + 1) : Math.max(0, cur - 1);
        links.forEach(function (l, n) { l.classList.toggle('sel', n === cur); }); links[cur].scrollIntoView({ block: 'nearest' });
      }
    });
    sin.addEventListener('input', run);
  }

  /* ---------- filterable, sortable tables (publications, notices, exams) ---------- */
  $$('.ftable').forEach(function (w) {
    var tbody = $('tbody', w); if (!tbody) return;
    var rows = $$('tbody tr', w).filter(function (r) { return !r.classList.contains('empty'); });
    var empty = $('tr.empty', w), q = $('[data-q]', w), fs = $$('[data-f]', w), tabs = $$('[data-ftab]', w), cnt = $('[data-count]', w);
    if (!rows.length && empty && empty.dataset.none) { empty.firstElementChild.textContent = empty.dataset.none; $$('.tools input, .tools select', w).forEach(function (el) { el.disabled = true; }); }
    var tabAttr = w.dataset.tabattr, tabVal = '';
    tabs.forEach(function (x) { x.setAttribute('aria-pressed', String(x.classList.contains('on'))); });
    if (cnt && cnt.parentElement) cnt.parentElement.setAttribute('aria-live', 'polite');
    function syncOptions() {
      fs.forEach(function (s) {
        $$('option[data-school]', s).forEach(function (o) { var hide = tabVal && o.dataset.school !== tabVal; o.hidden = hide; o.disabled = hide; if (hide && s.value === o.value) s.value = ''; });
      });
    }
    function run() {
      var qq = q ? q.value.trim().toLowerCase() : '', n = 0;
      rows.forEach(function (r) {
        var ok = true;
        if (tabAttr && tabVal && r.dataset[tabAttr] !== tabVal) ok = false;
        // a row may belong to several values, joined by | (an examination for UG and PG: data-level="UG|PG")
        fs.forEach(function (s) { if (s.value && (r.dataset[s.dataset.f] || '').split('|').indexOf(s.value) < 0) ok = false; });
        if (ok && qq && r.textContent.toLowerCase().indexOf(qq) < 0) ok = false;
        r.style.display = ok ? '' : 'none';
        if (ok) { n++; var sn = r.querySelector('.sn'); if (sn) sn.textContent = n; }
      });
      if (cnt) cnt.textContent = n;
      if (empty) empty.style.display = n ? 'none' : '';
      try { w.dispatchEvent(new CustomEvent('filtered')); } catch (err) {}   // the publications chart follows the filters (explore.js)
    }
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        tabVal = t.dataset.ftab; tabs.forEach(function (x) { x.classList.toggle('on', x === t); x.setAttribute('aria-pressed', String(x === t)); });
        syncOptions(); run();
        try { history.replaceState(null, '', tabVal ? '#' + tabVal : location.pathname + location.search); } catch (err) {}
      });
    });
    $$('th[data-sort]', w).forEach(function (th) {
      th.tabIndex = 0; th.setAttribute('aria-sort', 'none');
      function sortBy() {
        var idx = Array.prototype.indexOf.call(th.parentNode.children, th), dir = th.classList.contains('asc') ? -1 : 1;
        $$('th[data-sort]', w).forEach(function (x) { x.classList.remove('asc', 'desc'); x.setAttribute('aria-sort', 'none'); });
        th.classList.add(dir === 1 ? 'asc' : 'desc'); th.setAttribute('aria-sort', dir === 1 ? 'ascending' : 'descending');
        rows.sort(function (a, b) {
          if (th.hasAttribute('data-date')) return ((a.dataset.d || '') < (b.dataset.d || '') ? -1 : (a.dataset.d || '') > (b.dataset.d || '') ? 1 : 0) * dir;
          var x = a.children[idx].textContent.trim(), y = b.children[idx].textContent.trim();
          if (th.hasAttribute('data-num')) return ((parseFloat(x) || 0) - (parseFloat(y) || 0)) * dir;
          return x.localeCompare(y) * dir;
        });
        rows.forEach(function (r) { tbody.appendChild(r); }); if (empty) tbody.appendChild(empty); run();
      }
      th.addEventListener('click', sortBy);
      th.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); sortBy(); } });
    });
    var sb = $('[data-sortby]', w);
    function sortSel() {
      var v = sb.value.split(':'), k = v[0], dir = v[1] === 'desc' ? -1 : 1;
      $$('th[data-sort]', w).forEach(function (x) { x.classList.remove('asc', 'desc'); });
      rows.sort(function (a, b) { var x = a.dataset[k] || '', y = b.dataset[k] || ''; return (x < y ? -1 : x > y ? 1 : 0) * dir || ((a.dataset.d || '') < (b.dataset.d || '') ? 1 : -1); });
      rows.forEach(function (r) { tbody.appendChild(r); }); if (empty) tbody.appendChild(empty); run();
    }
    if (sb) sb.addEventListener('change', sortSel);
    if (q) q.addEventListener('input', run);
    fs.forEach(function (s) { s.addEventListener('change', run); });
    var dl = $('[data-csv]', w);
    if (dl) dl.addEventListener('click', function () {
      var lines = [$$('thead th', w).map(function (th) { return th.textContent.trim(); })];
      rows.forEach(function (r) { if (r.style.display !== 'none') lines.push($$('td', r).map(function (td) { return td.textContent.trim().replace(/\s+/g, ' '); })); });
      var csv = lines.map(function (l) { return l.map(function (c) { return '"' + c.replace(/"/g, '""') + '"'; }).join(','); }).join('\n');
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['﻿' + csv], { type: 'text/csv' })); a.download = (dl.dataset.csv || 'table') + '.csv';
      document.body.appendChild(a); a.click(); a.remove();
    });
    try { var qd = new URLSearchParams(location.search).get('dept'); var ds = $('[data-f="dept"]', w); if (qd && ds && ds.querySelector('option[value="' + qd + '"]')) ds.value = qd; } catch (err) {}
    var h = location.hash.replace('#', ''), t0 = h && tabs.filter(function (x) { return x.dataset.ftab === h; })[0];
    if (t0) t0.click(); else run();
  });

  /* ---------- photo viewer ---------- */
  var lb = document.createElement('div');
  lb.className = 'lightbox'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photograph');
  lb.innerHTML = '<button class="x" type="button" aria-label="Close">×</button><figure><img alt=""><figcaption></figcaption></figure>';
  document.body.appendChild(lb);
  var lbImg = $('img', lb), lbCap = $('figcaption', lb);
  function openLB(src, small, cap, href) {
    lbImg.onerror = function () { if (small && lbImg.getAttribute('src') !== small) lbImg.src = small; };
    lbImg.src = src; lbImg.alt = cap || '';
    lbCap.innerHTML = (cap ? esc(cap) : '') + (href ? ' <a href="' + href + '">View profile</a>' : '');
    lbReturn = document.activeElement;
    lb.classList.add('open'); document.body.style.overflow = 'hidden';
    var x = $('.x', lb); if (x) x.focus();
  }
  var lbReturn = null;
  function closeLB() { lb.classList.remove('open'); document.body.style.overflow = ''; if (lbReturn && lbReturn.focus) lbReturn.focus(); }
  lb.addEventListener('click', function (ev) { if (ev.target === lb || ev.target.classList.contains('x')) closeLB(); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && lb.classList.contains('open')) closeLB(); });
  $$('[data-zoom]').forEach(function (el) {
    function go(ev) { if (!el.hasAttribute('data-zoom')) return; ev.preventDefault(); ev.stopPropagation(); openLB(el.dataset.full, el.dataset.small, el.dataset.zoom, el.dataset.href); }
    el.addEventListener('click', go);
    el.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') go(ev); });
  });
  $$('[data-lightbox]').forEach(function (f) {
    f.addEventListener('click', function () { var im = $('img', f); if (im && im.style.display !== 'none') openLB(im.src, '', im.alt, ''); });
  });

  /* ---------- demonstration form (results) ---------- */
  $$('[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (ev) { ev.preventDefault(); var m = $('[data-demo-msg]'); if (m) m.style.display = 'block'; });
  });


  /* ---------- external content (Instagram, Google Maps): loaded only after consent ---------- */
  var EXT_KEY = 'nc-external-content';
  function loadEmbed(box) {
    if (box.dataset.loaded) return;
    var f = document.createElement('iframe');
    f.src = box.dataset.embed; f.title = box.dataset.embedTitle || ''; f.setAttribute('loading', 'lazy');
    f.setAttribute('allowfullscreen', ''); f.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
    if (box.dataset.scrolling) f.setAttribute('scrolling', box.dataset.scrolling);
    box.innerHTML = ''; box.appendChild(f); box.dataset.loaded = '1'; box.classList.add('loaded');
  }
  var embeds = $$('[data-embed]');
  if (store.get(EXT_KEY) === 'allow') embeds.forEach(loadEmbed);
  embeds.forEach(function (box) {
    var b = $('[data-embed-load]', box);
    if (b) b.addEventListener('click', function () {
      var r = $('[data-embed-remember]', box);
      if (r && r.checked) { store.set(EXT_KEY, 'allow'); embeds.forEach(loadEmbed); } else loadEmbed(box);
    });
  });

  /* ---------- privacy settings (footer button and Privacy Policy page) ---------- */
  function privacyState() { return store.get(EXT_KEY) === 'allow' ? 'allow' : 'ask'; }
  function setPrivacy(v) {
    var had = embeds.some(function (b) { return b.dataset.loaded; });
    store.set(EXT_KEY, v === 'allow' ? 'allow' : null);
    if (v === 'allow') embeds.forEach(loadEmbed); else if (had) location.reload();
    $$('[data-privacy-state]').forEach(function (el) { el.textContent = v === 'allow' ? 'Always load' : 'Ask each time'; });
    $$('input[name="nc-ext"]').forEach(function (i) { i.checked = i.value === (v === 'allow' ? 'allow' : 'ask'); });
  }
  function privacyControls() {
    return '<fieldset class="pset"><legend>Videos and maps from other websites</legend>' +
      '<label><input type="radio" name="nc-ext" value="ask"' + (privacyState() === 'ask' ? ' checked' : '') + '> Ask each time (default)</label>' +
      '<label><input type="radio" name="nc-ext" value="allow"' + (privacyState() === 'allow' ? ' checked' : '') + '> Always load them</label></fieldset>';
  }
  function bindControls(scope) { $$('input[name="nc-ext"]', scope).forEach(function (i) { i.addEventListener('change', function () { if (i.checked) setPrivacy(i.value); }); }); }
  $$('[data-privacy-panel]').forEach(function (p) { p.innerHTML = privacyControls() + '<p class="meta" role="status">Current setting: <b data-privacy-state>' + (privacyState() === 'allow' ? 'Always load' : 'Ask each time') + '</b></p>'; bindControls(p); });
  var pdlg = null;
  $$('[data-privacy-settings]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!window.HTMLDialogElement) { location.href = root + 'privacy/#settings'; return; }
      if (!pdlg) {
        pdlg = document.createElement('dialog'); pdlg.className = 'pdlg'; pdlg.setAttribute('aria-labelledby', 'pdlg-h');
        document.body.appendChild(pdlg);
        pdlg.addEventListener('click', function (ev) { if (ev.target === pdlg) pdlg.close(); });
      }
      pdlg.innerHTML = '<h2 id="pdlg-h">Privacy settings</h2><p>This website sets no cookies and uses no tracking or advertising. Videos and maps from Instagram and Google are shown only when you choose to load them, because those services can set their own cookies.</p>' +
        privacyControls() + '<p class="meta">Your choice is saved in this browser only. <a href="' + root + 'privacy/">Privacy policy</a></p><form method="dialog"><button class="btn">Done</button></form>';
      bindControls(pdlg);
      pdlg.showModal();
    });
  });

  /* ---------- the enquiry form (Contact page) and the grievance form (Grievance page) ----------
     Both send to the college database (submit_message), which answers with a reference number at once. The college's
     mail script then e-mails the message to the office or the grievance cell, and acknowledges it to the sender. */
  $$('form[data-message-form]').forEach(function (form) {
    var status = $('[data-form-status]', form), btn = $('button[type="submit"]', form);
    var kind = form.dataset.kind, grievance = kind === 'grievance', what = grievance ? 'grievance' : 'enquiry';
    var fields = $$('input, select, textarea', form).filter(function (f) { return f.name && f.name !== 'website' && f.type !== 'hidden'; });
    var startedAt = Date.now();
    function msgFor(f) {
      var v = f.validity, label = (f.dataset.label || f.name);
      if (v.valueMissing && f.type === 'checkbox') return f.name === 'declaration' ? 'Tick the box to confirm that the details are true.' : 'Tick the box so that the college can use your details to reply.';
      if (v.valueMissing && f.tagName === 'SELECT') return 'Choose ' + (f.name === 'topic' && !grievance ? 'a topic' : 'one') + '.';
      if (v.valueMissing) return 'Enter your ' + label.toLowerCase() + '.';
      if (v.typeMismatch && f.type === 'email') return 'Enter an e-mail address in the form name@example.com.';
      if (v.patternMismatch) return f.dataset.patternMsg || ('Check your ' + label.toLowerCase() + '.');
      if (v.tooShort) return label + ' must be at least ' + f.minLength + ' characters.';
      if (v.tooLong) return label + ' must be at most ' + f.maxLength + ' characters.';
      return '';
    }
    function showErr(f, m) {
      var id = f.id + '-err', el = document.getElementById(id);
      if (!el) { el = document.createElement('span'); el.id = id; el.className = 'f-err'; f.parentNode.appendChild(el); }
      el.textContent = m; f.setAttribute('aria-invalid', m ? 'true' : 'false');
      var db = (f.getAttribute('aria-describedby') || '').split(' ').filter(function (x) { return x && x !== id; });
      if (m) db.push(id); if (db.length) f.setAttribute('aria-describedby', db.join(' ')); else f.removeAttribute('aria-describedby');
    }
    function check(f) { if (f.tagName !== 'TEXTAREA' && f.type !== 'checkbox' && f.value !== f.value.trim()) f.value = f.value.trim(); var m = msgFor(f); showErr(f, m); return !m; }
    fields.forEach(function (f) { f.addEventListener('blur', function () { if (f.value || f.getAttribute('aria-invalid') === 'true') check(f); }); f.addEventListener('input', function () { if (f.getAttribute('aria-invalid') === 'true') check(f); }); });
    var counter = $('[data-count-for]', form), ta = counter && document.getElementById(counter.dataset.countFor);
    if (ta) { var upd = function () { counter.textContent = ta.value.length + ' / ' + ta.maxLength; }; ta.addEventListener('input', upd); upd(); }
    function setStatus(cls, html) { status.className = 'form-status ' + cls; status.innerHTML = html; status.hidden = false; }
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    /* the check that a person is sending it (Cloudflare Turnstile): loaded only when someone starts to fill in the form */
    var key = form.dataset.sitekey, box = $('[data-person-check]', form), token = '', widget = null, asked = false, stuck = false;
    function personCheck() {
      if (!key || asked) return; asked = true;
      var show = function () { widget = window.turnstile.render(box, { sitekey: key, theme: 'light', size: box.clientWidth < 300 ? 'compact' : 'normal', action: kind,
        callback: function (t) { token = t; stuck = false; }, 'expired-callback': function () { token = ''; }, 'error-callback': function () { token = ''; stuck = true; } }); };
      if (window.turnstile) { show(); return; }
      var s = document.createElement('script'); s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'; s.async = true;
      s.onload = function () { try { show(); } catch (e) { stuck = true; } };   // not turnstile.ready(): it refuses a script added this way
      s.onerror = function () { stuck = true; asked = false; s.remove(); }; document.head.appendChild(s);
    }
    function newCheck() { token = ''; if (widget !== null && window.turnstile) window.turnstile.reset(widget); }
    form.addEventListener('focusin', personCheck);
    var mail = form.dataset.fallback;
    function mailtoFallback() {
      var get = function (n) { var el = form.elements[n]; return el ? el.value : ''; };
      var body = 'Name: ' + get('name') + '\nE-mail: ' + get('email') + '\nPhone: ' + get('phone') + (grievance ? '\nI am: ' + get('role') + '\nProgramme and year: ' + get('programme') + '\nRegister number: ' + get('regno') : '') + '\nAbout: ' + get('topic') + '\n\n' + get('message');
      return 'mailto:' + mail + '?subject=' + encodeURIComponent((grievance ? 'Grievance: ' : 'Website enquiry: ') + get('topic')) + '&body=' + encodeURIComponent(body);
    }
    function byMail(lead) { setStatus('info', '<b>' + lead + '</b> <a href="' + esc(mailtoFallback()) + '">Open your e-mail program with this ' + what + '</a>, or write to <a href="mailto:' + mail + '">' + mail + '</a>.'); }
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var bad = fields.filter(function (f) { return !check(f); });
      if (bad.length) { setStatus('error', '<b>Please correct ' + (bad.length === 1 ? 'the highlighted field' : 'the ' + bad.length + ' highlighted fields') + '.</b>'); bad[0].focus(); return; }
      if (key && !token) {
        personCheck();
        if (stuck) byMail('The check that you are a person could not be completed.');
        else setStatus('error', '<b>One moment.</b> Wait for the check above the button to finish, then send it again.');
        return;
      }
      btn.disabled = true; btn.setAttribute('aria-busy', 'true'); var label = btn.textContent; btn.textContent = 'Sending…';
      setStatus('busy', '<span class="spin" aria-hidden="true"></span>Sending your ' + what + '…');
      function done() { if (key) newCheck(); btn.disabled = false; btn.removeAttribute('aria-busy'); btn.textContent = label; }
      var data = {};
      fields.concat([form.elements.website]).forEach(function (f) { if (f) data[f.name] = f.type === 'checkbox' ? (f.checked ? 'yes' : '') : f.value; });
      data.elapsed = Date.now() - startedAt;
      fetch(form.dataset.api + (key ? '/functions/v1/send-message' : '/rest/v1/rpc/submit_message'), { method: 'POST', cache: 'no-store', referrerPolicy: 'no-referrer',
        headers: { 'Content-Type': 'application/json', apikey: form.dataset.key }, body: JSON.stringify(key ? { kind: kind, form: data, token: token } : { p_kind: kind, p_form: data }) })
        .then(function (r) { return r.json().catch(function () { return null; }).then(function (j) { if (!r.ok || !j) throw { offline: true }; return j; }); })
        .then(function (j) {
          done();
          if (j.ok) {
            var ref = String(j.ref || '').replace(/[^A-Z0-9-]/g, '');
            form.reset(); startedAt = Date.now(); if (ta) counter.textContent = '0 / ' + ta.maxLength;
            setStatus('success', grievance
              ? '<b>Your grievance has been registered.</b>' + (ref ? ' Reference: <b>' + ref + '</b>.' : '') + ' Keep this number for any follow-up; it is also being e-mailed to you. The Students&rsquo; Grievance Redressal Committee will contact you.'
              : '<b>Thank you. Your enquiry has been sent.</b>' + (ref ? ' Reference: <b>' + ref + '</b>.' : '') + ' The college office will reply to the e-mail address you gave, usually within three working days.');
            status.focus(); return;
          }
          if (j.busy) { byMail('The form is not taking messages just now.'); return; }
          if (j.fields) Object.keys(j.fields).forEach(function (n) { var f = form.elements[n]; if (f && f.focus) showErr(f, j.fields[n]); });
          setStatus('error', '<b>Your ' + what + ' was not sent.</b> ' + esc(j.error || 'Please try again.'));
          var first = $('[aria-invalid="true"]', form); if (first) first.focus();
        })
        .catch(function () { done(); byMail('Your ' + what + ' could not be sent just now. Check your internet connection and try again, or send it by e-mail.'); });
    });
  });


  /* ---------- notable alumni strip: moves slowly, can be paused ---------- */
  $$('[data-marquee]').forEach(function (strip) {
    var track = $('.alum-track', strip), btn = document.querySelector('[data-marquee-toggle]');
    if (!track || reduceMotion) { if (btn) { var s = btn.nextSibling; if (s && s.nodeType === 3) s.remove(); btn.remove(); } return; }
    var items = $$('li', track);
    items.forEach(function (li) { var c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); track.appendChild(c); });
    strip.classList.add('moving');
    if (btn) btn.addEventListener('click', function () { var p = strip.classList.toggle('paused'); btn.textContent = p ? 'Play' : 'Pause'; btn.setAttribute('aria-pressed', String(p)); });
  });


  /* ---------- old addresses inside a page that was split (governance/#college-council -> governance/college-council/) ---------- */
  var hm = $('[data-hash-map]');
  if (hm && location.hash) { try { var m = JSON.parse(hm.getAttribute('data-hash-map')), k = location.hash.slice(1); if (m[k]) location.replace(root + m[k]); } catch (e) {} }
  /* keep the current item of a sub-navigation strip in view on small screens */
  $$('.subnav [aria-current="page"]').forEach(function (a) { var w = a.parentElement; w.scrollLeft = a.offsetLeft - (w.clientWidth - a.offsetWidth) / 2; });

  /* ---------- accessibility options: text size, contrast, readable text, link highlighting, motion, pointer ----------
     Kept only in this browser (localStorage "nc-a11y"); a11y-init.js applies them before the page is drawn. */
  (function () {
    var btn = $('[data-a11y]'), panel = $('#a11y-panel');
    if (!btn || !panel) return;
    var KEY = 'nc-a11y', html = document.documentElement, MIN = -1, MAX = 4, st = {};
    try { st = JSON.parse(store.get(KEY) || '{}') || {}; } catch (e) { st = {}; }
    function save() { var any = Object.keys(st).some(function (k) { return st[k]; }); store.set(KEY, any ? JSON.stringify(st) : null); }
    function apply() {
      var n = st.size || 0;
      html.style.fontSize = n ? (100 + n * 12.5) + '%' : '';
      var out = $('[data-a11y-size-val]', panel); if (out) out.textContent = (100 + n * 12.5) + '%';
      $$('[data-a11y-size]', panel).forEach(function (b) { var m = n + Number(b.getAttribute('data-a11y-size')); b.disabled = m < MIN || m > MAX; });
      $$('[data-a11y-toggle]', panel).forEach(function (b) {
        var k = b.getAttribute('data-a11y-toggle');
        html.classList.toggle('a11y-' + k, !!st[k]); b.setAttribute('aria-pressed', st[k] ? 'true' : 'false');
      });
      if (st.motion) { smooth = 'auto'; $$('.ticker, [data-marquee]').forEach(function (x) { x.classList.add('paused'); }); }
      btn.classList.toggle('on', Object.keys(st).some(function (k) { return st[k]; }));
    }
    function open() { panel.hidden = false; btn.setAttribute('aria-expanded', 'true'); var f = $('[data-a11y-size="1"]', panel); if (f && !f.disabled) f.focus(); else $('[data-a11y-close]', panel).focus(); }
    function close(back) { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); if (back) btn.focus(); }
    btn.addEventListener('click', function () { if (panel.hidden) open(); else close(false); });
    $('[data-a11y-close]', panel).addEventListener('click', function () { close(true); });
    panel.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { ev.stopPropagation(); close(true); } });
    document.addEventListener('click', function (ev) { if (!panel.hidden && !panel.contains(ev.target) && !btn.contains(ev.target)) close(false); });
    $$('[data-a11y-size]', panel).forEach(function (b) {
      b.addEventListener('click', function () { var m = (st.size || 0) + Number(b.getAttribute('data-a11y-size')); if (m < MIN || m > MAX) return; st.size = m; save(); apply(); });
    });
    $$('[data-a11y-toggle]', panel).forEach(function (b) {
      b.addEventListener('click', function () { var k = b.getAttribute('data-a11y-toggle'); st[k] = !st[k]; save(); apply(); });
    });
    $('[data-a11y-reset]', panel).addEventListener('click', function () { st = {}; save(); apply(); });
    $$('[data-a11y-open]').forEach(function (b) { b.addEventListener('click', function (ev) { ev.stopPropagation(); open(); }); });
    apply();
  })();

  /* ---------- back to top ---------- */
  var tt = $('.totop');
  if (tt) {
    window.addEventListener('scroll', function () { tt.classList.toggle('show', window.scrollY > 600); }, { passive: true });
    tt.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: smooth }); var m = $('#main'); if (m) m.focus({ preventScroll: true }); });
  }
})();

/* Staff photographs: right-click / long-press "Save image" and dragging are switched off,
   and an enlarged photograph is blurred while the window is not in focus (for example while a screen-capture tool is open). */
(function () {
  var SEL = '.person img, .prof-head img, .ret-card img, [data-zoom] img';
  function guarded(t) { return t && t.closest && (t.closest('.lightbox') || (t.tagName === 'IMG' && t.matches(SEL))); }
  document.addEventListener('contextmenu', function (ev) { if (guarded(ev.target)) ev.preventDefault(); });
  document.addEventListener('dragstart', function (ev) { if (guarded(ev.target)) ev.preventDefault(); });
  function shield(on) { var lb = document.querySelector('.lightbox'); if (lb) lb.classList.toggle('shield', on); }
  window.addEventListener('blur', function () { shield(true); });
  window.addEventListener('focus', function () { shield(false); });
  document.addEventListener('keyup', function (ev) { if (ev.key === 'PrintScreen') { shield(true); try { navigator.clipboard.writeText(''); } catch (e) {} setTimeout(function () { shield(false); }, 1500); } });
})();

/* Notable alumni on the home page: pause and resume the scrolling list */
(function () {
  document.querySelectorAll('[data-vmarquee-toggle]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = b.closest('section').querySelector('[data-vmarquee]'); if (!box) return;
      var on = box.classList.toggle('paused');
      b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? 'Play' : 'Pause';
    });
  });
})();

/* Teacher profiles: long lists show the first items with a "View more" button
   (institutional roles: 5; publications and every other list: 10). Without JavaScript every item shows. */
(function () {
  if (!document.querySelector('.prof-head')) return;
  document.querySelectorAll('section[id] > ul, section[id] > ol').forEach(function (list) {
    var sec = list.closest('section[id]'), lim = sec.id === 'institutional-roles' ? 5 : 10;
    var items = Array.prototype.filter.call(list.children, function (c) { return c.tagName === 'LI'; });
    if (items.length <= lim) return;
    items.slice(lim).forEach(function (li) { li.classList.add('more-hidden'); });
    var b = document.createElement('button'); b.type = 'button'; b.className = 'view-more';
    var more = 'View more (' + (items.length - lim) + ')';
    b.textContent = more; b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') === 'true';
      items.slice(lim).forEach(function (li) { li.classList.toggle('more-hidden', open); });
      b.setAttribute('aria-expanded', open ? 'false' : 'true'); b.textContent = open ? more : 'View less';
      if (open) list.scrollIntoView({ block: 'nearest' });
    });
    list.insertAdjacentElement('afterend', b);
  });
})();

/* College prayer: keep each verse line on one line, shrinking the text just enough to fit the card */
(function () {
  var box = document.querySelector('.prayer'); if (!box) return;
  var stanzas = box.querySelectorAll('.stanza'); if (!stanzas.length) return;
  function fit() {
    stanzas.forEach(function (s) { s.style.fontSize = ''; });
    var avail = stanzas[0].clientWidth, widest = 0;
    box.querySelectorAll('.stanza .l').forEach(function (l) { widest = Math.max(widest, l.scrollWidth + (l.classList.contains('in') ? 0 : 0)); });
    if (widest > avail && avail > 0) {
      var cur = parseFloat(getComputedStyle(stanzas[0]).fontSize), size = Math.max(10, Math.floor(cur * avail / widest * 10) / 10);
      stanzas.forEach(function (s) { s.style.fontSize = size + 'px'; });
    }
  }
  fit(); window.addEventListener('resize', fit);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();

/* Recruiters on the home page: pause and resume the two moving rows of logos */
(function () {
  document.querySelectorAll('[data-recmarquee-toggle]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = document.querySelector('[data-recmarquee]'); if (!box) return;
      var on = box.classList.toggle('paused');
      b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.textContent = on ? 'Play' : 'Pause';
    });
  });
})();

/* YouTube video: the player is added only when play is pressed */
(function () {
  document.querySelectorAll('button.vidp[data-mp4]').forEach(function (b) {      // a video kept with the website
    b.addEventListener('click', function () {
      var v = document.createElement('video');
      v.className = 'vidf'; v.controls = true; v.autoplay = true; v.playsInline = true;
      v.title = (b.getAttribute('aria-label') || '').replace(/^Play video: /, '');
      v.poster = b.querySelector('img').src; v.src = b.getAttribute('data-mp4');
      b.parentNode.replaceChild(v, b); v.focus();
    });
  });
  document.querySelectorAll('button.vidp[data-yt]').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.getAttribute('data-yt') + '?autoplay=1&rel=0&modestbranding=1&vq=hd1080';
      f.title = (b.getAttribute('aria-label') || '').replace(/^Play video: /, '') || 'Newman College video'; f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      b.parentNode.replaceChild(f, b); f.className = 'yt-frame';
    });
  });
})();

/* Long names stay on one line: the name is made a little smaller until it fits its card (not below 11px) */
(function () {
  var names = document.querySelectorAll('.person h3.nm1');
  if (!names.length) return;
  function fit() {
    names.forEach(function (h) {
      h.style.fontSize = ''; h.style.whiteSpace = '';
      if (!h.clientWidth) return;
      var fs = parseFloat(getComputedStyle(h).fontSize);
      while (h.scrollWidth > h.clientWidth + 1 && fs > 11) { fs -= 0.5; h.style.fontSize = fs + 'px'; }
      if (h.scrollWidth > h.clientWidth + 1) h.style.whiteSpace = 'normal';
    });
  }
  var t; function later() { clearTimeout(t); t = setTimeout(fit, 120); }
  fit(); window.addEventListener('resize', later); window.addEventListener('orientationchange', later);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
})();

/* ---------- 18 December 2026: moving notice board, pointer glow on cards, "Ask Newman" ---------- */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = function () { return (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) || document.documentElement.classList.contains('a11y-motion'); };

  /* Notice board: the open list moves slowly upwards and starts again from the top, without a jump. It stops while
     the pointer or keyboard focus is on it, while the page is hidden, and for anyone who asked for less motion; the
     button stops and starts it (WCAG 2.2.2). Notices of the last 10 days get a "New" mark. */
  var board = $('.notice[data-ticker]');
  if (board) {
    var today = new Date(); today.setHours(0, 0, 0, 0);
    $$('time[datetime]', board).forEach(function (t) {
      var d = new Date(t.getAttribute('datetime') + 'T00:00:00');
      if (!isNaN(d) && (today - d) / 864e5 <= 10 && (today - d) >= -864e5) {
        var a = t.nextElementSibling; if (a && !a.querySelector('.nnew')) a.insertAdjacentHTML('afterbegin', '<span class="nnew">New</span>');
      }
    });
    var btn = $('.tick-pause', board), paused = reduce(), over = false, SPEED = 24;   // pixels a second
    var lists = $$('.sub ul', board).map(function (ul) {
      var view = document.createElement('div'); view.className = 'tick-view';
      ul.parentNode.insertBefore(view, ul); view.appendChild(ul);
      return { ul: ul, view: view, sub: view.parentNode, y: 0, half: 0, ready: false };
    });
    function prepare(L) {                                    // measured when its tab is first shown
      if (L.ready || !L.view.clientHeight) return;
      L.ready = true;
      var h = L.ul.scrollHeight;
      if (h <= L.view.clientHeight + 4 || L.ul.querySelector('.empty')) return;   // all visible: nothing to move
      $$('li', L.ul).forEach(function (li) {
        var c = li.cloneNode(true); c.setAttribute('aria-hidden', 'true'); c.classList.add('clone');
        $$('a', c).forEach(function (a) { a.tabIndex = -1; });
        L.ul.appendChild(c);
      });
      L.half = h; L.view.classList.add('moving');
    }
    function setPaused(p) {
      paused = p; board.classList.toggle('paused', p);
      if (btn) { btn.setAttribute('aria-pressed', String(p)); btn.setAttribute('aria-label', p ? 'Play the moving notices' : 'Pause the moving notices'); btn.title = p ? 'Play' : 'Pause'; btn.firstElementChild.textContent = p ? '▶' : '❚❚'; }
    }
    setPaused(paused);
    if (btn) btn.addEventListener('click', function () { setPaused(!paused); });
    board.addEventListener('pointerenter', function () { over = true; });
    board.addEventListener('pointerleave', function () { over = false; });
    board.addEventListener('focusin', function () { over = true; });
    board.addEventListener('focusout', function () { over = false; });
    var last = 0;
    function step(t) {
      var dt = last ? Math.min(0.1, (t - last) / 1000) : 0; last = t;
      lists.forEach(function (L) {
        if (!L.sub.classList.contains('on')) return;
        prepare(L);
        if (!L.half || paused || over || document.hidden) return;
        L.y += SPEED * dt; if (L.y >= L.half) L.y -= L.half;
        L.ul.style.transform = 'translateY(' + (-L.y).toFixed(2) + 'px)';
      });
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
    window.addEventListener('resize', function () { lists.forEach(function (L) { if (!L.half) L.ready = false; }); });
  }

  /* Pointer glow: on a computer, a card lifts a little under the pointer and a soft light follows it. Nothing on
     touch screens, and no lift for anyone who asked for less motion. */
  var fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (fine) {
    var SEL = '.qa, a.card, .quick a, a.acard, a.fac-card, .person, .fl, details.school > summary';
    document.addEventListener('pointerover', function (ev) {
      var el = ev.target.closest && ev.target.closest(SEL);
      if (!el || el.__fx) return;
      el.__fx = true; el.classList.add('fx');
      var g = document.createElement('span'); g.className = 'fx-glow'; g.setAttribute('aria-hidden', 'true'); el.appendChild(g);
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
  }

  /* Ask Newman: the button is on every page; the assistant (assets/ask.js) and its data load on the first click. */
  var askBtns = $$('[data-ask]'), root = document.body.dataset.root || '', loading = false;
  function load(src) { return new Promise(function (ok, no) { var s = document.createElement('script'); s.src = root + src; s.async = true; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); }
  askBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      if (window.AskNewman) { window.AskNewman.open(b); return; }
      if (loading) return; loading = true; b.classList.add('busy');
      load('assets/ask-data.js').then(function () { return load('assets/ask.js'); }).then(function () { b.classList.remove('busy'); window.AskNewman.open(b); })
        .catch(function () { loading = false; b.classList.remove('busy'); location.href = root + 'sitemap.html'; });
    });
  });

  /* Photographs below the first screen (backgrounds and a video's poster) load when they come near it, so the first
     screen's photo is not kept waiting on a phone. */
  var lazy = $$('[data-bg], video[data-poster]');
  function reveal(el) {
    if (el.dataset.bg) { el.style.backgroundImage = 'url("' + el.dataset.bg + '"),' + (el.style.backgroundImage || 'none'); el.removeAttribute('data-bg'); }
    if (el.dataset.poster) { el.poster = el.dataset.poster; el.removeAttribute('data-poster'); }
  }
  if (lazy.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.isIntersecting) { reveal(x.target); io.unobserve(x.target); } }); }, { rootMargin: '400px 0px' });
      lazy.forEach(function (el) { io.observe(el); });
    } else lazy.forEach(reveal);
  }

  /* Coming up: events with a countdown ("In 5 days", "Tomorrow", "Today"), worked out on the visitor's own date, so it
     stays right between builds; an event that has ended is taken off, and the band with it when none is left.
     Add to calendar: Google Calendar, or a calendar file for any other calendar app. */
  var evs = $$('[data-ev]');
  if (evs.length) {
    var day0 = new Date(); day0.setHours(0, 0, 0, 0);
    var asDate = function (s) { var d = new Date(s + 'T00:00:00'); return isNaN(d) ? null : d; };
    evs.forEach(function (ev) {
      var st = asDate(ev.dataset.start), en = asDate(ev.dataset.end || ev.dataset.start) || st;
      if (!st) return;
      var left = Math.round((st - day0) / 864e5), cd = $('[data-cd]', ev);
      if (en < day0) { ev.remove(); return; }
      var go = Math.round((en - day0) / 864e5);
      if (cd) cd.textContent = left > 1 ? 'In ' + left + ' days' : left === 1 ? 'Tomorrow' : go > 1 ? go + ' more days' : go === 1 ? 'Until tomorrow' : st < day0 ? 'Last day' : 'Today';
      var band = ev.closest('[data-evband]'), grp = band && $('[data-evgroup="' + (left > 0 ? 'up' : 'on') + '"] .ev-row', band);
      if (grp && ev.parentNode !== grp) grp.appendChild(ev);
      if (cd) cd.classList.toggle('soon', left <= 2);
    });
    $$('[data-evband]').forEach(function (b) { if (!$('[data-ev]', b)) b.remove(); });
    $$('[data-evgroup]').forEach(function (g) { g.hidden = !$('[data-ev]', g); });
    $$('.ev-groups').forEach(function (w) { w.classList.toggle('one', $$('[data-evgroup]:not([hidden])', w).length < 2); });
    /* Ongoing and Upcoming stand side by side; a list with more events than fit moves to the next one every five seconds,
       and back to the first after the last. It stops under the pointer or keyboard focus, while "Add to calendar" is open,
       on a hidden page and for anyone who asked for less motion; the button stops it too (WCAG 2.2.2). */
    $$('[data-evgroup]').forEach(function (g) {
      var row = $('.ev-row', g), ctl = $('.ev-ctl', g), stop = $('[data-evpause]', g), held = false, over = false; if (!row || !ctl) return;
      var still = function () { return (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) || document.documentElement.classList.contains('a11y-motion'); };
      var fits = function () { return row.scrollWidth <= row.clientWidth + 4; };
      var check = function () { ctl.hidden = fits(); };
      function go(d) {
        var c = $('[data-ev]', row), one = c.offsetWidth + 16, most = row.scrollWidth - row.clientWidth, x = row.scrollLeft;
        var to = d > 0 ? (x >= most - 4 ? 0 : x + one) : (x <= 4 ? most : x - one);
        row.scrollTo({ left: Math.round(to / one) * one, behavior: still() ? 'auto' : 'smooth' });
      }
      $$('[data-evgo]', g).forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.evgo); }); });
      stop.addEventListener('click', function () {
        held = !held; stop.setAttribute('aria-pressed', String(held)); stop.textContent = held ? '▶' : '❚❚';
        stop.setAttribute('aria-label', held ? 'Play the moving events' : 'Pause the moving events');
      });
      g.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') over = true; });
      g.addEventListener('pointerleave', function () { over = false; });
      var wait = 0; row.addEventListener('touchstart', function () { wait = 2; }, { passive: true });   // after a swipe, a longer rest
      setInterval(function () {
        if (wait) { wait--; return; }
        if (held || over || document.hidden || still() || fits() || g.querySelector(':focus-visible') || $('details[open]', g)) return;
        go(1);
      }, 5000);
      check(); window.addEventListener('resize', check);
    });
    // the time typed in the admin ("10 am to 1 pm", "2.30 pm"), as hours and minutes, if it can be read
    function times(t) {
      var re = /(\d{1,2})(?:[.:](\d{2}))?\s*(am|pm|a\.m\.|p\.m\.)/gi, m, out = [];
      while ((m = re.exec(t || '')) && out.length < 2) {
        var h = +m[1] % 12; if (/^p/i.test(m[3])) h += 12;
        out.push([h, +(m[2] || 0)]);
      }
      return out;
    }
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var ymd = function (d) { return d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate()); };
    function stamps(ev) {
      var st = asDate(ev.dataset.start), en = asDate(ev.dataset.end || ev.dataset.start) || st, t = times(ev.dataset.time);
      if (t.length) {
        var a = ymd(st) + 'T' + pad(t[0][0]) + pad(t[0][1]) + '00', e2 = t[1] || [Math.min(t[0][0] + 1, 23), t[0][1]];
        return { timed: true, a: a, b: ymd(en) + 'T' + pad(e2[0]) + pad(e2[1]) + '00' };
      }
      var after = new Date(en); after.setDate(after.getDate() + 1);   // all-day events end on the next day
      return { timed: false, a: ymd(st), b: ymd(after) };
    }
    var where = function (ev) { return ev.dataset.venue ? ev.dataset.venue + ', Newman College, Thodupuzha' : 'Newman College, Thodupuzha'; };
    var pageOf = function (ev) { var a = $('h3 a', ev); return a ? a.href : location.href; };   // the event's own page
    $$('[data-ev]').forEach(function (ev) {
      var g = $('[data-gcal]', ev); if (!g || !asDate(ev.dataset.start)) return;
      var s = stamps(ev);
      g.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(ev.dataset.title) + '&dates=' + s.a + '/' + s.b
        + (s.timed ? '&ctz=Asia/Kolkata' : '') + '&location=' + encodeURIComponent(where(ev)) + '&details=' + encodeURIComponent(pageOf(ev));
    });
    document.addEventListener('click', function (x) {
      var f = x.target.closest('[data-ics]'), ev = f && f.closest('[data-ev]');
      if (!ev) return;
      var s = stamps(ev), title = ev.dataset.title, place = where(ev), link = pageOf(ev);
      x.preventDefault();
      var esc = function (v) { return String(v).replace(/[\\;,]/g, function (c) { return '\\' + c; }).replace(/\n/g, '\\n'); };
      var tz = s.timed ? ';TZID=Asia/Kolkata' : ';VALUE=DATE';
      var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Newman College Thodupuzha//Events//EN', 'BEGIN:VEVENT',
        'UID:' + (ev.dataset.uid || s.a) + '@newmancollege.ac.in', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z',
        'DTSTART' + tz + ':' + s.a, 'DTEND' + tz + ':' + s.b, 'SUMMARY:' + esc(title), 'LOCATION:' + esc(place), 'URL:' + link, 'DESCRIPTION:' + esc(link),
        'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' }));
      a.download = (ev.dataset.uid || 'newman-event') + '.ics';
      document.body.appendChild(a); a.click(); a.remove();
    });
  }
})();

/* "Ongoing" and "Upcoming" beside events in lists, by the visitor's own date; taken off once the event is over */
(function () {
  var n = new Date(), p = function (x) { return (x < 10 ? '0' : '') + x; }, day = n.getFullYear() + '-' + p(n.getMonth() + 1) + '-' + p(n.getDate());
  document.querySelectorAll('[data-evst]').forEach(function (b) {
    var s = b.getAttribute('data-start'), t = b.getAttribute('data-end') || s;
    if (t < day) { b.remove(); return; }
    var on = s <= day; b.textContent = on ? 'Ongoing' : 'Upcoming'; b.classList.toggle('on', on);
  });
})();

/* Copy buttons (an e-mail address, an account number), and closing an e-mail button's box by clicking elsewhere or pressing Esc */
(function () {
  if (navigator.clipboard) document.querySelectorAll('[data-copy]').forEach(function (b) {
    var words = b.textContent; b.hidden = false;
    b.addEventListener('click', function () {
      navigator.clipboard.writeText(b.getAttribute('data-copy')).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = words; }, 2000); });
    });
  });
  var boxes = document.querySelectorAll('details.mailto'); if (!boxes.length) return;
  document.addEventListener('click', function (ev) { boxes.forEach(function (d) { if (!d.contains(ev.target)) d.open = false; }); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') boxes.forEach(function (d) { if (d.open) { d.open = false; d.querySelector('summary').focus(); } }); });
})();
