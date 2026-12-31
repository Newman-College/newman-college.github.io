/* Another website must not show these pages inside a frame, where a visitor could be tricked into pressing something
   they cannot see (clickjacking). GitHub Pages cannot send the header that forbids it, so a framed page hides itself,
   tries to open in the whole window, and otherwise shows only a link to the real website. */
(function () {
  if (window.top === window.self) return;
  try { if (window.top.location.origin === window.location.origin) return; } catch (e) { /* framed by another website */ }
  var c = document.documentElement, here = window.location.href;
  c.style.setProperty('display', 'none', 'important');
  try { window.top.location.replace(here); } catch (e) { /* not allowed: show the link instead */ }
  document.addEventListener('DOMContentLoaded', function (ev) {
    ev.stopImmediatePropagation();
    var a = document.createElement('a');
    a.href = here; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Open the Newman College website';
    document.body.replaceChildren(a);
    c.style.removeProperty('display');
  }, true);
})();
/* Applies the visitor's accessibility settings before the page is drawn, so the page does not flash in the default style.
   The settings are kept only in this browser (localStorage key "nc-a11y"); main.js has the panel that changes them. */
(function () {
  try {
    var s = JSON.parse(localStorage.getItem('nc-a11y') || '{}'), c = document.documentElement;
    if (s.size) c.style.fontSize = (100 + s.size * 12.5) + '%';
    ['contrast', 'readable', 'links', 'motion', 'cursor'].forEach(function (k) { if (s[k]) c.classList.add('a11y-' + k); });
  } catch (e) { /* storage blocked: default view */ }
})();
