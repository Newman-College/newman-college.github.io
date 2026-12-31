# -*- coding: utf-8 -*-
"""The page teachers open from their personal link to update their profile (profile-update.html).
It is not linked from the site, not in the sitemap or the search, and never indexed."""
import os, shutil
from html import escape as e
from site_config import SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, SUPABASE_BUCKET

FILES = ("profile-update.js", "profile-form-core.js", "photo-frame.js", "profile-update.css",
         "profile-preview.js", "profile-lib.js", "profile-preview.css")   # the last three: tools/sync_profile_preview.py


def build(OUT, src):
    for fn in FILES:
        shutil.copy(os.path.join(src, "assets", fn), os.path.join(OUT, "assets", fn))
    page = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<title>Update your profile | Newman College, Thodupuzha</title>
<meta name="theme-color" content="#121A4A">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" type="image/svg+xml" href="assets/icons/icon.svg">
<link rel="stylesheet" href="assets/style.css">
<link rel="stylesheet" href="assets/profile-update.css">
<link rel="stylesheet" href="assets/profile-preview.css">
<script src="assets/a11y-init.js"></script>
<script type="module" src="assets/profile-update.js"></script>
</head>
<body class="pu-body" data-root="">
<header class="pu-top"><div class="wrap"><p class="pu-college">Newman College, Thodupuzha</p><div><b>Faculty profile</b><span>Update your page on the college website</span></div></div></header>
<main id="main" class="pu-main">
<div id="pu-app" data-api="{e(SUPABASE_URL)}" data-key="{e(SUPABASE_PUBLISHABLE_KEY)}" data-bucket="{e(SUPABASE_BUCKET)}"><p class="pu-card">Opening your profile…</p></div>
<noscript><p class="pu-card">This form needs JavaScript. Please open the link in Chrome, Safari or another up-to-date browser.</p></noscript>
</main>
</body>
</html>
'''
    with open(os.path.join(OUT, "profile-update.html"), "w", encoding="utf-8") as f:
        f.write(page)
