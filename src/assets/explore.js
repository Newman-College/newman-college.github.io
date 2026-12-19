/* The explore pages (Newman College, 19 December 2026): the Programme finder, the Campus tour and the research explorer
   on the Publications page. Loaded only on those pages; each part starts only if its page is the one open. */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var root = document.body.dataset.root || '';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function href(u) { return root + String(u).replace(/(^|\/)index\.html/, '$1').replace(/\.html(?=#|$)/, '/'); }
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Programme finder: five questions, one at a time; each answer adds to a few interests, and the
     programmes whose interests are closest to the visitor's (cosine similarity) are suggested, with the reasons. */
  var fbox = $('[data-finder]'), fdata = document.getElementById('finder-data');
  if (fbox && fdata) {
    var D = JSON.parse(fdata.textContent), answers = [], step = 0, viaPointer = false;
    var renderQ = function (focus) {
      var Q = D.q[step], last = step === D.q.length - 1;
      fbox.innerHTML = '<div class="fq"><div class="fq-top"><span class="fq-step">Question ' + (step + 1) + ' of ' + D.q.length + '</span>'
        + '<div class="fq-bar" aria-hidden="true"><i style="width:' + Math.round(step / D.q.length * 100) + '%"></i></div></div>'
        + '<fieldset><legend><h2 class="fq-h" tabindex="-1">' + esc(Q.q) + '</h2></legend><div class="fq-opts">'
        + Q.o.map(function (o, i) { return '<label class="fq-opt' + (answers[step] === i ? ' on' : '') + '"><input type="radio" name="fq" value="' + i + '"' + (answers[step] === i ? ' checked' : '') + '><span>' + esc(o.t) + '</span></label>'; }).join('')
        + '</div></fieldset><div class="fq-nav">' + (step ? '<button type="button" class="btn ghost" data-back>Back</button>' : '<span></span>')
        + '<button type="button" class="btn" data-next' + (answers[step] == null ? ' disabled' : '') + '>' + (last ? 'See my programmes' : 'Next') + '</button></div></div>';
      if (focus) { var h = $('.fq-h', fbox); if (h) h.focus({ preventScroll: true }); }
    };
    var go = function (d) {
      step += d;
      if (step >= D.q.length) { result(); return; }
      renderQ(true);
      var top = fbox.getBoundingClientRect().top;
      if (top < 0 || top > window.innerHeight * 0.6) fbox.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    };
    var result = function () {
      var U = {};
      answers.forEach(function (a, i) { var w = D.q[i].o[a].w; Object.keys(w).forEach(function (k) { U[k] = (U[k] || 0) + w[k]; }); });
      var norm = function (v) { return Math.sqrt(Object.keys(v).reduce(function (s, k) { return s + v[k] * v[k]; }, 0)) || 1; };
      var nu = norm(U);
      var ranked = D.p.map(function (p) {
        var dot = 0, parts = [];
        Object.keys(p.t).forEach(function (k) { if (U[k]) { dot += U[k] * p.t[k]; parts.push([k, U[k] * p.t[k]]); } });
        parts.sort(function (a, b) { return b[1] - a[1]; });
        return { p: p, s: dot / (nu * norm(p.t)), why: parts.slice(0, 2).map(function (x) { return D.traits[x[0]]; }) };
      }).sort(function (a, b) { return b.s - a.s; });
      var top = ranked.slice(0, 3), more = ranked.slice(3, 7);
      var fit = function (s) { return s >= 0.72 ? 'Strong match' : s >= 0.5 ? 'Good match' : 'Worth a look'; };
      var card = function (r, i) {
        var p = r.p;
        return '<article class="fr-card' + (i === 0 ? ' best' : '') + '"><div class="fr-img"><img src="' + root + esc(p.img) + '" alt="" loading="lazy"></div><div class="fr-body">'
          + '<p class="fr-fit"><span class="pill' + (r.s >= 0.72 ? ' gold' : '') + '">' + fit(r.s) + '</span>' + (p.k ? '<span class="fr-kind">' + esc(p.k) + '</span>' : '') + '</p>'
          + '<h3>' + esc(p.n) + '</h3><p class="meta">Department of ' + esc(p.d) + '</p>'
          + (r.why.length ? '<p class="fr-why"><span>Matches your interest in</span>' + r.why.map(function (x) { return '<b>' + esc(x) + '</b>'; }).join('') + '</p>' : '')
          + (p.next.length ? '<p class="fr-next">At Newman you can go on to ' + esc(p.next.join(' and ')) + '.</p>' : '')
          + '<div class="btn-row"><a class="btn" href="' + href(p.u) + '">About the department</a><a class="btn ghost" href="' + href('admissions.html#apply') + '">How to apply</a></div></div></article>';
      };
      fbox.innerHTML = '<div class="fr"><div class="fr-head"><h2 tabindex="-1">' + esc(D.h.best) + '</h2><p>Based on your answers, these programmes fit you best. Open a department to see its teachers, laboratories and what its students go on to do.</p></div>'
        + '<div class="fr-list">' + top.map(card).join('') + '</div>'
        + (more.length ? '<div class="fr-more"><h3>' + esc(D.h.more) + '</h3><div class="fr-chips">' + more.map(function (r) { return '<a href="' + href(r.p.u) + '">' + esc(r.p.n) + '</a>'; }).join('') + '</div></div>' : '')
        + '<div class="fq-nav"><button type="button" class="btn ghost" data-again>Start again</button><a class="btn ghost" href="' + href('academics.html#ug') + '">All programmes</a></div></div>';
      var h = $('.fr h2', fbox); if (h) h.focus({ preventScroll: true });
      fbox.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    };
    fbox.addEventListener('pointerdown', function (ev) { if (ev.target.closest('.fq-opt')) viaPointer = true; });
    fbox.addEventListener('change', function (ev) {
      if (ev.target.name !== 'fq') return;
      answers[step] = +ev.target.value;
      $$('.fq-opt', fbox).forEach(function (l) { l.classList.toggle('on', l.contains(ev.target)); });   // for browsers without :has()
      var n = $('[data-next]', fbox); if (n) n.disabled = false;
      if (viaPointer) { viaPointer = false; setTimeout(function () { if (answers[step] != null) go(1); }, reduce ? 0 : 260); }   // a tap moves on; arrow keys do not
    });
    fbox.addEventListener('click', function (ev) {
      if (ev.target.closest('[data-next]')) go(1);
      else if (ev.target.closest('[data-back]')) go(-1);
      else if (ev.target.closest('[data-again]')) { answers = []; step = 0; renderQ(true); }
    });
    renderQ(false);
  }

  /* ---------- Campus tour: one place at a time, with Previous and Next, the list of places, the address (#place) and
     a swipe on a phone. Without the script every place is on the page, one after another. */
  var tour = $('[data-tour]');
  if (tour) {
    var stops = $$('.stop', tour), links = $$('[data-stop]', tour), pos = $('.tour-pos', tour);
    var prev = $('[data-prev]', tour), next = $('[data-next]', tour), list = $('.tour-route details', tour), cur = 0;
    var small = window.matchMedia && window.matchMedia('(max-width: 900px)');
    tour.classList.add('js');
    if (list && small && small.matches) list.open = false;
    var show = function (i, focus) {
      cur = Math.max(0, Math.min(stops.length - 1, i));
      stops.forEach(function (s, k) { s.classList.toggle('on', k === cur); });
      links.forEach(function (a) { var on = a.dataset.stop === stops[cur].id; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'step'); else a.removeAttribute('aria-current'); });
      pos.textContent = (cur + 1) + ' of ' + stops.length;
      prev.disabled = cur === 0;
      next.innerHTML = cur === stops.length - 1 ? 'Back to the start' : 'Next<span class="nx-name">: ' + esc($('h2', stops[cur + 1]).textContent) + '</span>';   // the name is left out on a narrow phone
      try { history.replaceState(null, '', '#' + stops[cur].id); } catch (err) {}
      if (focus) {
        var h = $('h2', stops[cur]); h.tabIndex = -1; h.focus({ preventScroll: true });
        var top = stops[cur].getBoundingClientRect().top;
        if (top < 60 || top > window.innerHeight * 0.5) stops[cur].scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      }
    };
    links.forEach(function (a) {
      a.addEventListener('click', function (ev) {
        ev.preventDefault();
        show(stops.map(function (s) { return s.id; }).indexOf(a.dataset.stop), true);
        if (list && small && small.matches) list.open = false;
      });
    });
    prev.addEventListener('click', function () { show(cur - 1, true); });
    next.addEventListener('click', function () { show(cur === stops.length - 1 ? 0 : cur + 1, true); });
    tour.addEventListener('keydown', function (ev) {
      if (ev.target.closest('input, select, textarea, summary')) return;
      if (ev.key === 'ArrowRight') show(cur + 1, true); else if (ev.key === 'ArrowLeft') show(cur - 1, true);
    });
    // more than one photograph of a place: the dots, or a swipe across the photograph
    tour.addEventListener('click', function (ev) {
      var d = ev.target.closest('[data-pic]'); if (!d) return;
      var fig = d.closest('figure'), n = +d.dataset.pic;
      $$('img', fig).forEach(function (im, k) { im.hidden = k !== n; });
      $$('[data-pic]', fig).forEach(function (x, k) { x.classList.toggle('on', k === n); });
    });
    var sx = null, sy = null;
    tour.addEventListener('touchstart', function (ev) { if (ev.target.closest('.stop')) { sx = ev.touches[0].clientX; sy = ev.touches[0].clientY; } }, { passive: true });
    tour.addEventListener('touchend', function (ev) {
      if (sx == null) return;
      var dx = ev.changedTouches[0].clientX - sx, dy = ev.changedTouches[0].clientY - sy; sx = null;
      if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) show(cur + (dx < 0 ? 1 : -1), false);
    });
    var h0 = location.hash.slice(1), i0 = stops.map(function (s) { return s.id; }).indexOf(h0);
    show(i0 > -1 ? i0 : 0, false);
  }

  /* ---------- Research explorer (Publications page): the papers per year as a bar chart that follows the table's
     school, department, type and search (not its year, so the other years stay in view), and the topics. */
  var rx = $('[data-rx]');
  if (rx) {
    var w = rx.closest('.ftable'), rows = $$('tbody tr', w).filter(function (r) { return !r.classList.contains('empty'); });
    var bars = $('.rx-bars', rx), ysel = $('[data-f="year"]', w), q = $('[data-q]', w);
    var ys = rows.map(function (r) { return +r.dataset.year; }).filter(Boolean);
    var y1 = Math.max.apply(null, ys), y0 = Math.max(Math.min.apply(null, ys), y1 - 11);   // the last 12 years; older papers in one bar
    var older = ys.some(function (y) { return y < y0; });
    var others = function () { return $$('[data-f]', w).filter(function (s) { return s !== ysel; }); };
    var counts = function () {
      var tabAttr = w.dataset.tabattr, tab = $('[data-ftab].on', w), tv = tab ? tab.dataset.ftab : '', qq = q ? q.value.trim().toLowerCase() : '', c = {}, fs = others();
      rows.forEach(function (r) {
        if (tabAttr && tv && r.dataset[tabAttr] !== tv) return;
        for (var i = 0; i < fs.length; i++) if (fs[i].value && (r.dataset[fs[i].dataset.f] || '').split('|').indexOf(fs[i].value) < 0) return;
        if (qq && r.textContent.toLowerCase().indexOf(qq) < 0) return;
        var y = +r.dataset.year; if (y) { if (y < y0) y = 'old'; c[y] = (c[y] || 0) + 1; }
      });
      return c;
    };
    var draw = function () {
      var c = counts(), max = Math.max(1, c.old || 0), sel = ysel ? ysel.value : '', html = '';
      for (var y = y0; y <= y1; y++) max = Math.max(max, c[y] || 0);
      if (older) {   // a bar for everything before the chart's first year (not a filter: the list takes one year at a time)
        var no = c.old || 0;
        html += '<span class="rx-bar old" role="img" aria-label="Before ' + y0 + ': ' + no + ' publication' + (no === 1 ? '' : 's') + '"><span class="rx-n">' + (no || '') + '</span><i style="height:'
          + (no ? Math.max(4, Math.round(no / max * 100)) : 0) + '%"></i><span class="rx-y">Earlier</span></span>';
      }
      for (y = y0; y <= y1; y++) {
        var n = c[y] || 0, on = String(y) === sel, label = (y % 5 === 0 || (y === y1 && y1 % 5 >= 2) || (y === y0 && y0 % 5 <= 3)) ? String(y) : '';   // labels kept apart
        html += '<button type="button" class="rx-bar' + (on ? ' on' : '') + (n ? '' : ' none') + '" data-y="' + y + '" aria-pressed="' + on + '" aria-label="' + y + ': ' + n + ' publication' + (n === 1 ? '' : 's') + '"'
          + (n ? '' : ' disabled') + '><span class="rx-n">' + (n || '') + '</span><i style="height:' + (n ? Math.max(4, Math.round(n / max * 100)) : 0) + '%"></i><span class="rx-y">' + label + '</span></button>';
      }
      bars.innerHTML = html;
      var qq = q ? q.value.trim().toLowerCase() : '';
      $$('[data-topic]', rx).forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.topic === qq)); });
    };
    bars.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-y]'); if (!b || !ysel) return;
      ysel.value = ysel.value === b.dataset.y ? '' : b.dataset.y;
      ysel.dispatchEvent(new Event('change'));
    });
    rx.addEventListener('click', function (ev) {
      var t = ev.target.closest('[data-topic]'); if (!t || !q) return;
      q.value = q.value.trim().toLowerCase() === t.dataset.topic ? '' : t.dataset.topic;
      q.dispatchEvent(new Event('input'));
    });
    w.addEventListener('filtered', draw);
    w.addEventListener('click', function (ev) { if (ev.target.closest('[data-ftab]')) setTimeout(draw, 0); });
    draw();
  }
})();
