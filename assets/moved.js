/* Sends a visitor from an old page address (about.html) to the new one (about/), keeping ?query and #part. */
(function () { var s = document.currentScript, t = s && s.getAttribute('data-to'); if (t) location.replace(t + location.search + location.hash); })();
