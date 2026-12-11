"""Copies the admin panel's profile preview into the website, for the teachers' form (profile-update page).

The teachers' form shows the same live preview as the admin's teacher editor, so the two must not drift apart.
Run after the admin's app/preview.js, app/lib.js or the preview styles in app/app.css change:
    python3 tools/sync_profile_preview.py ../newman-admin/admin/app
It writes src/assets/profile-preview.js (preview.js, importing ./profile-lib.js), src/assets/profile-lib.js (lib.js)
and src/assets/profile-preview.css (the preview styles of app.css). Do not edit those three files by hand."""
import os, re, sys

app = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", "newman-admin", "admin", "app")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "assets")
NOTE = "// Copied from the admin panel (admin/app/{}) by tools/sync_profile_preview.py. Do not edit here.\n"

lib = open(os.path.join(app, "lib.js"), encoding="utf-8").read()
pre = open(os.path.join(app, "preview.js"), encoding="utf-8").read()
assert pre.count("from './lib.js'") == 1, "preview.js should import ./lib.js once"
pre = pre.replace("from './lib.js'", "from './profile-lib.js'")
css = open(os.path.join(app, "app.css"), encoding="utf-8").read()
a = css.index("/* The preview itself:")
b = css.index("/* Profile updates (teachers' personal links) */")
css = ("/* Copied from the admin panel (admin/app/app.css) by tools/sync_profile_preview.py. Do not edit here. */\n"
       ".site-preview{--page:#f4f6fa;--paper:#fff;--brand:#1f3a8a;--bad:#b3261e;--k:#5E6688}\n" + css[a:b])
for name, text in (("profile-lib.js", NOTE.format("lib.js") + lib), ("profile-preview.js", NOTE.format("preview.js") + pre),
                   ("profile-preview.css", css)):
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(text)
print("copied: profile-lib.js, profile-preview.js, profile-preview.css")
