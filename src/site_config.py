"""Site-wide settings. Edit this file, then run ./build.sh (or: python3 pages_v4.py) to rebuild.

PRODUCTION
    True  -> public build: pages can be indexed by search engines, sample (format-only) entries are
             left out and the internal "notes" page is not published.
    False -> staging build: every page carries "noindex", sample entries and the notes page are kept.
SITE_URL
    The address the site will be published at, without a trailing slash. Used for canonical links,
    the sitemap, social-media previews and structured data.
ANALYTICS
    Off by default. To turn on privacy-friendly, cookie-free statistics (for example Plausible or a
    self-hosted Umami), set "provider", "src" and "domain", and mention it in the Privacy Policy.
FORMS
    The Contact page's enquiry form and the Grievance page's form send to the college database (SUPABASE_URL below,
    admin/db/018_messages.sql); the college's mail script (admin/mail/messages-mailer.gs) e-mails them on.
"""
import os

PRODUCTION = os.environ.get("NEWMAN_STAGING", "") == ""
SITE_URL = os.environ.get("NEWMAN_SITE_URL", "https://www.newmancollege.ac.in").rstrip("/")
# The college domain GitHub Pages serves the site on. Leave empty until switch day: while it is empty the site stays at
# newman-college.github.io. On switch day set it to "www.newmancollege.ac.in", the main address chosen on 31 December
# 2026 (GitHub then sends newmancollege.ac.in on to it). The build writes the CNAME file that GitHub Pages needs; without
# it every build would remove the domain again.
CUSTOM_DOMAIN = os.environ.get("NEWMAN_CUSTOM_DOMAIN", "")
SITE_NAME = "Newman College, Thodupuzha"
DEFAULT_DESCRIPTION = ("Newman College, Thodupuzha: the first institution of higher education in Idukki district, Kerala. "
                       "NAAC A++ (CGPA 3.71), affiliated to Mahatma Gandhi University, Kottayam.")
OG_IMAGE = "assets/og-image.jpg"          # 1200 x 630, made by tools/make_icons.py
LOCALE = "en_IN"

ANALYTICS = {"provider": "", "src": "", "domain": ""}   # off

ENQUIRY_CATEGORIES = ["Admissions", "Examinations", "Academic programmes", "Research", "Alumni", "General enquiry"]
# The grievance form (grievance.html): who is writing, and what the grievance is about. The database checks the same
# lists (admin/db/018_messages.sql, submit_message); tests/check_forms.py keeps the two in step.
GRIEVANCE_ROLES = ["Student", "Former student", "Parent or guardian", "Applicant for admission", "Other"]
GRIEVANCE_CATEGORIES = ["Admission", "Fees and refunds", "Examinations and evaluation", "Scholarships and concessions",
                        "Teaching and classes", "Facilities and services", "Discrimination or unfair treatment", "Other"]

# Pages that exist only for the review committee; left out of the public build and the sitemap
INTERNAL_PAGES = {"notes.html"}
# When a policy detail has not been decided by the college, the page shows this placeholder
PLACEHOLDER = "To be added"

# The college database (Supabase). The publishable key is designed to be public: on its own it can only
# call what the database allows a visitor, which for the profile form is opening and saving one's own
# profile with a personal link.
SUPABASE_URL = "https://nrwhjgchjqepxkigjajm.supabase.co"
SUPABASE_PUBLISHABLE_KEY = "sb_publishable_fLyrFSK0YoFm3jXkUbrPFQ_K2B3koBi"
SUPABASE_BUCKET = "site-files"

# The check that a person, not a robot, is sending a form (Cloudflare Turnstile, 2 January 2027). This is the widget's Site
# Key, which is public; its Secret Key is kept only in Supabase, for the function send-message. While it is empty the forms
# work without the check, straight to the database.
TURNSTILE_SITE_KEY = os.environ.get("NEWMAN_TURNSTILE_KEY", "0x4AAAAAAHNzHMz5UK4VdryU")
_CF = " https://challenges.cloudflare.com" if TURNSTILE_SITE_KEY else ""

# What the website's pages may load and where they may send data: sent as a header where the host allows it
# (src/pages_legal.py) and put inside every page (tools/security_tags.py).
CSP = ("default-src 'self'; img-src 'self' data: blob: https://newmancollege.ac.in https://www.newmancollege.ac.in https://i.ytimg.com https://nrwhjgchjqepxkigjajm.supabase.co; "
       "style-src 'self' 'unsafe-inline'; script-src 'self'" + _CF + "; font-src 'self'; connect-src 'self' https://nrwhjgchjqepxkigjajm.supabase.co; "
       "frame-src https://www.youtube-nocookie.com https://www.instagram.com https://www.google.com https://maps.google.com" + _CF + "; "
       "form-action 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'self'; upgrade-insecure-requests")
