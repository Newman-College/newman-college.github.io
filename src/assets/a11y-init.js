/* Applies the visitor's accessibility settings before the page is drawn, so the page does not flash in the default style.
   The settings are kept only in this browser (localStorage key "nc-a11y"); main.js has the panel that changes them. */
(function () {
  try {
    var s = JSON.parse(localStorage.getItem('nc-a11y') || '{}'), c = document.documentElement;
    if (s.size) c.style.fontSize = (100 + s.size * 12.5) + '%';
    ['contrast', 'readable', 'links', 'motion', 'cursor'].forEach(function (k) { if (s[k]) c.classList.add('a11y-' + k); });
  } catch (e) { /* storage blocked: default view */ }
})();
