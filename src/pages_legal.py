"""Privacy Policy, Terms of Use, contact form, site map, 404 page and the files a web server needs
(robots.txt, sitemap.xml, .htaccess, _headers, web manifest)."""
import datetime, html, os, shutil
import build as B
from build import e, page_hero, todo, ticks, layout, consent_embed, COLLEGE, PAGES, OUT, DEPARTMENTS, ORDER
from site_config import (PRODUCTION, SITE_URL, SITE_NAME, PLACEHOLDER, ENQUIRY_ENDPOINT, ENQUIRY_CATEGORIES,
                         INTERNAL_PAGES)

UPDATED = "28 November 2026"
RETENTION_DAYS = 180   # keep in step with retention_days in enquiry-config.php on the server


def ph(what):
    """An inline placeholder for a decision the college has not yet made."""
    return f'<span class="todo-inline">[{PLACEHOLDER}: {what}]</span>'


# ---------------------------------------------------------------- privacy policy
def build_privacy():
    mail = COLLEGE["email"]
    toc = [("who", "Who we are"), ("collect", "What we collect"), ("enquiry", "The enquiry form"), ("browser", "Settings kept in your browser"),
           ("external", "Content and services from other websites"), ("share", "Sharing and security"), ("rights", "Your rights"),
           ("children", "Children"), ("contact-privacy", "Questions and complaints"), ("settings", "Your privacy settings"), ("changes", "Changes to this policy")]
    nav = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t in toc)
    body = page_hero("Privacy policy", ["Privacy policy"], "How this website handles information about you. In short: no cookies, no tracking and no advertising; we use what you send us only to reply.") + f'''
<section class="section"><div class="wrap split legal-doc" style="grid-template-columns:minmax(0,1fr) minmax(0,2.4fr)">
<aside class="side"><div class="box"><h2 class="bh">On this page</h2><ul class="ticks toc">{nav}</ul></div></aside>
<article class="prose">
<p class="meta">Last updated: {UPDATED}</p>
<section id="who"><h2>Who we are</h2><p>This website is published by Newman College, Thodupuzha, Idukki District, Kerala – 685 585. For anything in this policy, write to <a href="mailto:{mail}">{mail}</a>.</p></section>
<section id="collect"><h2>What we collect</h2>
<ul class="ticks"><li><b>When you browse:</b> this website sets <b>no cookies</b> and uses <b>no analytics, tracking or advertising</b>. Like every web server, the server that hosts the site keeps a technical log of requests (internet address, date and time, page requested and browser type) to keep the service secure and working. These logs are kept for {ph("period set with the hosting provider")} and are not used to identify visitors.</li>
<li><b>When you send an enquiry:</b> the details you type in the form (see below).</li>
<li><b>When you e-mail or phone the college:</b> what you choose to tell us, handled by the college office in the same way as any letter.</li></ul></section>
<section id="enquiry"><h2>The enquiry form</h2>
<p>The <a href="{{R}}contact.html#enquiry">enquiry form</a> asks for your name, e-mail address, an optional phone number, a topic and your message. We use them only to answer your enquiry and to keep a record of it.</p>
<ul class="ticks"><li>The enquiry is e-mailed to the college office at {mail}.</li>
<li>A copy is kept on the web server so that no enquiry is lost if e-mail fails. Copies are deleted automatically after {RETENTION_DAYS} days {ph("college to confirm this period")}.</li>
<li>To stop spam, the server turns your internet address into a one-way code and counts how many messages are sent from it in an hour. The address itself is not stored.</li>
<li>Your details are not added to any mailing list and are not used for marketing.</li></ul></section>
<section id="browser"><h2>Settings kept in your browser</h2><p>If you choose to always load videos and maps from other websites, that choice is saved in your own browser (local storage) so that we do not ask again. The same goes for the accessibility options you choose, such as text size or high contrast. Neither is ever sent to us. You can change it at any time under <a href="#settings">Your privacy settings</a>, or by clearing your browser's data for this site.</p></section>
<section id="external"><h2>Content and services from other websites</h2>
<p>Some pages can show a video from Instagram or a map from Google Maps. These are <b>not loaded until you choose</b> to load them, because once loaded, those services can set their own cookies and receive your internet address under their own privacy policies (<a href="https://privacycenter.instagram.com/policy" target="_blank" rel="noopener">Instagram</a>, <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google</a>).</p>
<p>Photographs on some pages are served from the college's own WordPress site. Links to the college's Facebook, Instagram and YouTube pages, and to services run for the college by other providers (the Linways ERP and admission portal, the fee payment service of South Indian Bank and the library catalogue), take you to those websites, which have their own privacy policies. Please read them before you sign in or pay.</p></section>
<section id="share"><h2>Sharing and security</h2><p>We do not sell or rent personal information. We share it only when the law requires us to, or with the service providers who host this website and our e-mail, for that purpose alone. The site is served only over an encrypted connection (HTTPS), and the server is set up to refuse common attacks on forms.</p></section>
<section id="rights"><h2>Your rights</h2><p>You may ask to see the personal information we hold about you, to correct it, or to have it deleted, and you may withdraw your consent at any time. Write to <a href="mailto:{mail}">{mail}</a> with the subject “Privacy request”. We handle personal data in line with Indian law, including the Information Technology Act, 2000 and the Digital Personal Data Protection Act, 2023 and the rules made under it.</p></section>
<section id="children"><h2>Children</h2><p>The website is meant for students, parents and the public. If you are under 18, please ask a parent or guardian to send an enquiry for you or with you.</p></section>
<section id="contact-privacy"><h2>Questions and complaints</h2><p>Officer who handles privacy questions and complaints: {ph("name and designation")}, Newman College, Thodupuzha. E-mail: <a href="mailto:{mail}">{mail}</a>. Phone: 04862-222686.</p>
<p>If you are not satisfied with our reply, you may approach the Data Protection Board of India.</p></section>
<section id="settings"><h2>Your privacy settings</h2><div class="card" data-privacy-panel><p class="meta">Turn on JavaScript to change this setting. Without JavaScript, videos and maps from other websites are never loaded.</p></div></section>
<section id="changes"><h2>Changes to this policy</h2><p>If we change how the website uses personal information, we will update this page and the date at the top.</p></section>
</article></div></section>'''
    layout("privacy.html", "Privacy policy", body, "", desc="How the Newman College website handles personal information: no cookies, no tracking, and enquiry details used only to reply.")


# ---------------------------------------------------------------- terms
def build_terms():
    mail = COLLEGE["email"]
    body = page_hero("Terms of use", ["Terms of use"], "The terms on which Newman College, Thodupuzha publishes this website.") + f'''
<section class="section"><div class="wrap" style="max-width:860px"><article class="prose">
<p class="meta">Last updated: {UPDATED}</p>
<section><h2>Using this website</h2><p>By using this website you accept these terms. If you do not accept them, please do not use the site.</p></section>
<section><h2>Accuracy of information</h2><p>We try to keep the information on this website accurate and up to date, but it is provided for general guidance. Where this website differs from an official notification, prospectus, circular or the regulations of Mahatma Gandhi University or another authority, <b>the official document prevails</b>. Admission, fee and examination decisions are made only by the authorities concerned. Please check important dates and requirements with the college office before acting on them.</p></section>
<section><h2>Copyright</h2><p>Unless stated otherwise, the text, photographs, logo and design of this website belong to Newman College, Thodupuzha. You may view, download and print pages for personal, non-commercial use, and quote short extracts with acknowledgement. Any other use, including republishing photographs or the college emblem, needs written permission from the Principal. Publications listed on this site belong to their authors and publishers.</p>
<p>The fonts used on this site, Figtree and Newsreader, are licensed under the SIL Open Font License.</p></section>
<section><h2>Links to other websites</h2><p>This website links to websites run by others, including Mahatma Gandhi University, government agencies, journals and the online services the college uses. We are not responsible for their content or their privacy practices.</p></section>
<section><h2>Acceptable use</h2><ul class="ticks"><li>Do not use the website or its forms to send unlawful, abusive, misleading or unsolicited material.</li><li>Do not try to gain unauthorised access to the website, the server or its data, or interfere with how it works.</li><li>Do not copy the site automatically in a way that places an unreasonable load on the server.</li></ul></section>
<section><h2>Availability and liability</h2><p>We aim to keep the website available but cannot promise that it will always be available or free of errors. To the extent the law allows, the college is not liable for any loss arising from the use of, or inability to use, this website or from reliance on its content.</p></section>
<section><h2>Privacy</h2><p>How we handle personal information is explained in the <a href="{{R}}privacy.html">Privacy policy</a>.</p></section>
<section><h2>Right to Information</h2><p>Requests for information under the Right to Information Act, 2005 are handled as explained on the <a href="{{R}}rti.html">RTI page</a>, not through these terms.</p></section>
<section><h2>Governing law</h2><p>These terms are governed by the laws of India. Disputes are subject to the jurisdiction of the courts at {ph("place of jurisdiction")}.</p></section>
<section><h2>Changes and contact</h2><p>We may update these terms; the date at the top shows the latest version. Questions: <a href="mailto:{mail}">{mail}</a>.</p></section>
</article></div></section>'''
    layout("terms.html", "Terms of use", body, "", desc="Terms of use of the Newman College, Thodupuzha website: accuracy, copyright, links, acceptable use and governing law.")


# ---------------------------------------------------------------- contact
def enquiry_form():
    opts = "".join(f"<option>{e(c)}</option>" for c in ENQUIRY_CATEGORIES)
    mail = COLLEGE["email"]
    return f'''<form id="enquiry" class="card enquiry" action="{{R}}{ENQUIRY_ENDPOINT}" method="post" data-enquiry data-fallback="{mail}" novalidate aria-labelledby="enq-h">
<h2 id="enq-h">Send an enquiry</h2><p class="meta">Fields marked <span aria-hidden="true">*</span><span class="vh">with an asterisk</span> are required. We reply by e-mail, usually within three working days.</p>
<div class="f-row"><label for="enq-name">Your name <span aria-hidden="true">*</span></label><input id="enq-name" name="name" type="text" required minlength="2" maxlength="100" autocomplete="name" data-label="Name"></div>
<div class="f-grid"><div class="f-row"><label for="enq-email">E-mail address <span aria-hidden="true">*</span></label><input id="enq-email" name="email" type="email" required maxlength="254" autocomplete="email" inputmode="email" data-label="E-mail address"></div>
<div class="f-row"><label for="enq-phone">Phone <span class="meta">(optional)</span></label><input id="enq-phone" name="phone" type="tel" maxlength="20" autocomplete="tel" inputmode="tel" pattern="\\+?[0-9 \\(\\)\\-]{{7,20}}" data-label="Phone" data-pattern-msg="Enter a phone number using digits, spaces, brackets or hyphens."></div></div>
<div class="f-row"><label for="enq-topic">Topic <span aria-hidden="true">*</span></label><select id="enq-topic" name="topic" required data-label="Topic"><option value="">Choose a topic</option>{opts}</select></div>
<div class="f-row"><label for="enq-msg">Your message <span aria-hidden="true">*</span></label><textarea id="enq-msg" name="message" rows="6" required minlength="10" maxlength="3000" data-label="Message"></textarea><span class="meta f-count" data-count-for="enq-msg" aria-hidden="true"></span></div>
<div class="hp" aria-hidden="true"><label for="enq-web">Leave this field empty</label><input id="enq-web" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<div class="f-row f-check"><input id="enq-consent" name="consent" type="checkbox" value="yes" required data-label="Consent"><label for="enq-consent">I agree that Newman College may use these details to reply to my enquiry, as explained in the <a href="{{R}}privacy.html#enquiry">Privacy policy</a>. <span aria-hidden="true">*</span></label></div>
<div class="f-actions"><button class="btn" type="submit">Send enquiry</button></div>
<div class="form-status" data-form-status role="status" aria-live="polite" tabindex="-1" hidden></div>
<noscript><p class="todo">The form needs JavaScript. You can also write to <a href="mailto:{mail}">{mail}</a>.</p></noscript>
</form>'''


def build_accessibility():
    mail = COLLEGE["email"]
    body = page_hero("Accessibility", ["Accessibility"], "This website is meant for everyone, including students, parents and visitors with disabilities. Here is how to make it easier to use.") + f'''
<section class="section"><div class="wrap" style="max-width:860px"><article class="prose">
<section id="options"><h2>Accessibility options on this website</h2>
<p>Every page has an <b>Accessibility options</b> button at the top right, next to the search button (the round button with a figure of a person). It opens a small panel where you can:</p>
<ul class="ticks"><li><b>Change the text size</b>, up to one and a half times the normal size.</li>
<li><b>High contrast</b>: black text on a white background, with stronger outlines and yellow focus highlights.</li>
<li><b>Readable text</b>: a plain font for headings and wider spacing between letters, words and lines, which many readers with dyslexia find easier.</li>
<li><b>Highlight links</b>: every link is underlined so it is easy to tell apart from ordinary text.</li>
<li><b>Stop movement</b>: switches off animations and scrolling text.</li>
<li><b>Large pointer</b>: a bigger mouse pointer.</li></ul>
<p>Your choices are kept in your own browser, so they stay in place as you move between pages and when you come back. They are never sent to the college. Choose <b>Reset</b> in the panel to go back to the normal view.</p>
<p><button type="button" class="btn" data-a11y-open>Open accessibility options</button></p></section>
<section id="keyboard"><h2>Using the keyboard</h2>
<ul class="ticks"><li>Press <kbd>Tab</kbd> to move from link to link and <kbd>Enter</kbd> to follow a link or press a button. The item you are on is clearly outlined.</li>
<li>The first <kbd>Tab</kbd> on any page shows a <b>Skip to content</b> link, which jumps past the menus.</li>
<li>Press <kbd>/</kbd> to search the site, and <kbd>Esc</kbd> to close the search, the menus or the accessibility panel.</li></ul></section>
<section id="screen-readers"><h2>Screen readers</h2>
<p>Pages are built with proper headings, labelled buttons and form fields, and text descriptions for photographs, so they can be read aloud by screen readers such as NVDA (free, for Windows), JAWS, TalkBack (Android) and VoiceOver (iPhone, iPad and Mac). The page heading structure lets you jump from section to section.</p></section>
<section id="browser-help"><h2>Help from your browser and phone</h2>
<ul class="ticks"><li><b>Zoom:</b> press <kbd>Ctrl</kbd> and <kbd>+</kbd> (<kbd>Cmd</kbd> and <kbd>+</kbd> on a Mac) to enlarge the whole page; pages rearrange themselves so that you do not need to scroll sideways.</li>
<li><b>Read aloud:</b> Microsoft Edge and Google Chrome can read a page aloud, and phones have a built-in spoken-content setting.</li>
<li><b>Larger text on phones:</b> the text-size setting of your phone also applies to this website.</li></ul></section>
<section id="standard"><h2>Our aim</h2>
<p>The website is built to follow the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA, and its pages are checked with automated accessibility tests. Some documents, such as older scanned PDF notices, may not be fully accessible; if you need one of them in another form, please ask.</p></section>
<section id="support"><h2>Support for students with disabilities</h2>
<p>The college supports students with disabilities through its Divyangjan support cell. See <a href="{{R}}facilities.html">Facilities</a> and <a href="{{R}}cells.html">Cells and committees</a>, or contact the college office.</p></section>
<section id="report"><h2>Tell us about a problem</h2>
<p>If you find a part of this website hard to use, or need information in another form, write to <a href="mailto:{mail}">{mail}</a> or call <a href="tel:+914862222686">04862-222686</a>. Please tell us the page and what went wrong, and we will try to fix it.</p></section>
</article></div></section>'''
    layout("accessibility.html", "Accessibility", body, "", desc="Accessibility of the Newman College, Thodupuzha website: text size, high contrast, readable text, keyboard use, screen readers and how to report a problem.",
           search_text="Accessibility disability differently abled text size high contrast dyslexia screen reader keyboard large pointer read aloud Divyangjan")


def build_contact():
    c = COLLEGE
    body = page_hero("Contact us", ["Contact"], "Newman College, Thodupuzha, Idukki District, Kerala – 685 585.") + f'''
<section class="section"><div class="wrap split"><div class="grid" style="gap:16px">
<figure class="gate-fig"><img src="{{R}}assets/photos/front-gate-900.jpg" alt="The main gate of Newman College, Thodupuzha" loading="lazy"><figcaption>The main gate: look for it when you arrive</figcaption></figure>
<div class="card"><h2 class="h3">Address</h2><p style="margin:0">{e(c["address"])}</p></div>
<div class="card"><h2 class="h3">Phone</h2><p style="margin:0">Office: <a href="tel:+914862222686">04862-222686</a>, <a href="tel:+914862229797">229797</a><br>IGNOU Study Centre: <a href="tel:+914862229086">04862-229086</a><br>Fax: 04862-229797</p></div>
<div class="card"><h2 class="h3">E-mail</h2><p style="margin:0"><a href="mailto:{c["email"]}">{c["email"]}</a></p></div>
<div class="card"><h2 class="h3">Follow us</h2><p style="margin:0"><a href="{c["facebook"]}" target="_blank" rel="noopener">Facebook</a> · <a href="{c["instagram"]}" target="_blank" rel="noopener">Instagram</a> · <a href="{c["youtube"]}" target="_blank" rel="noopener">YouTube</a></p></div>
{todo("Office hours, and separate contacts for admissions, examinations, hostel and departments.")}</div>
<div class="grid" style="gap:16px;align-content:start">{enquiry_form()}
{consent_embed(c["map_embed"], "Map: Newman College, Thodupuzha", "Google Maps", c["map_link"], "map")}</div></div></section>'''
    layout("contact.html", "Contact", body, "contact", desc="Address, phone numbers, e-mail and enquiry form for Newman College, Thodupuzha, Idukki District, Kerala – 685 585.")


# ---------------------------------------------------------------- site map, 404
GROUPS = [("About the college", ("about", "governance", "administration", "succession", "retired", "iqac", "disclosures", "rti", "achievements", "rank-holders", "alumni", "privacy", "terms", "contact", "index")),
          ("Academics", ("academics", "admissions", "departments", "faculty", "research", "publications", "innovation", "library", "scholarships", "portals")),
          ("Examinations", ("examinations", "exam-", "timetables", "results", "internal-evaluation")),
          ("Campus life", ("campus-life", "facilities", "cells", "gallery", "notices", "news")),
          ]


def build_sitemap_page():
    seen, groups = set(), {g: [] for g, _ in GROUPS}
    groups["Departments"], groups["Schools"], groups["Clubs and units"], groups["Other pages"] = [], [], [], []
    for url, title, h, kind, sub in sorted(PAGES, key=lambda p: p[1].lower()):
        if url in seen or url.startswith(("faculty/", "news/")) or url in INTERNAL_PAGES or url == "sitemap.html":
            continue
        seen.add(url)
        if url.startswith("departments/"): g = "Departments"
        elif url.startswith("schools/"): g = "Schools"
        elif url.startswith("clubs/"): g = "Clubs and units"
        else:
            stem = url.split("/")[0].replace(".html", "")
            g = next((name for name, keys in GROUPS if any(stem == k or (k.endswith("-") and stem.startswith(k)) for k in keys)), "Other pages")
        groups[g].append((url, "Home" if title == "Home" else title))
    n_fac = sum(1 for p in PAGES if p[0].startswith("faculty/"))
    n_news = sum(1 for p in PAGES if p[0].startswith("news/"))
    cols = "".join(f'<section class="card"><h2 class="h3">{e(g)}</h2><ul class="ticks">{"".join(f"<li><a href=\"{{R}}{u}\">{e(t)}</a></li>" for u, t in items)}</ul></section>'
                   for g, items in groups.items() if items)
    body = page_hero("Site map", ["Site map"], "Every section of the website on one page.") + f'''
<section class="section"><div class="wrap"><div class="grid g3 sitemap">{cols}
<section class="card"><h2 class="h3">People and news</h2><ul class="ticks"><li><a href="{{R}}faculty.html">Faculty directory</a> ({n_fac} profiles)</li><li><a href="{{R}}notices.html">All notices and news</a> ({n_news} items)</li></ul></section></div></div></section>'''
    layout("sitemap.html", "Site map", body, "", desc="A list of every section of the Newman College, Thodupuzha website.")


def build_404():
    # Served for any address on the site, so links must start from the site root.
    body = '''<section class="section nf"><div class="wrap" style="text-align:center;padding:56px 0;max-width:720px">
<p class="nf-code" aria-hidden="true">404</p><h1>Page not found</h1>
<p class="lead">The page may have moved, or the address may be mistyped. Pages from the old website have new addresses.</p>
<form class="nf-search" role="search" data-hero-search><label class="vh" for="nf-q">Search the website</label><input id="nf-q" name="q" type="search" placeholder="Search programmes, departments, people…"><button class="btn" type="submit">Search</button></form>
<p class="nf-links"><a class="btn ghost" href="/index.html">Home</a> <a class="btn ghost" href="/departments.html">Departments</a> <a class="btn ghost" href="/admissions.html">Admissions</a> <a class="btn ghost" href="/notices.html">Notices</a> <a class="btn ghost" href="/contact.html">Contact</a></p>
</div></section>'''
    layout("404.html", "Page not found", body, "", search_text="", root="/")


# ---------------------------------------------------------------- server files
def write(name, text):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


CSP = ("default-src 'self'; img-src 'self' data: blob: https://newmancollege.ac.in https://www.newmancollege.ac.in https://i.ytimg.com https://nrwhjgchjqepxkigjajm.supabase.co; "
       "style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; connect-src 'self' https://nrwhjgchjqepxkigjajm.supabase.co; "
       "frame-src https://www.youtube-nocookie.com https://www.instagram.com https://www.google.com https://maps.google.com; "
       "form-action 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'self'; upgrade-insecure-requests")
HEADERS = [("Strict-Transport-Security", "max-age=31536000"),
           ("X-Content-Type-Options", "nosniff"),
           ("Referrer-Policy", "strict-origin-when-cross-origin"),
           ("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()"),
           ("X-Frame-Options", "SAMEORIGIN"),
           ("Cross-Origin-Opener-Policy", "same-origin"),
           ("Content-Security-Policy", CSP)]


def build_server_files():
    today = datetime.date.today().isoformat()
    urls = sorted({p[0] for p in PAGES if p[0] not in INTERNAL_PAGES and p[0] != "404.html"})
    def pri(u):
        if u == "index.html": return "1.0"
        if u.count("/") == 0: return "0.8"
        if u.startswith(("departments/", "schools/")): return "0.7"
        return "0.5"
    sm = "".join(f"<url><loc>{html.escape(B_url(u))}</loc><lastmod>{today}</lastmod><priority>{pri(u)}</priority></url>\n" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    if PRODUCTION:
        write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /private/\nDisallow: /enquiry.php\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    else:
        write("robots.txt", "# Staging build: keep search engines out\nUser-agent: *\nDisallow: /\n")
    write("site.webmanifest", '{"name":"Newman College, Thodupuzha","short_name":"Newman College","start_url":"/index.html","scope":"/","display":"browser",'
          '"background_color":"#FAFBFE","theme_color":"#121A4A","icons":[{"src":"/assets/icons/icon-192.png","sizes":"192x192","type":"image/png"},'
          '{"src":"/assets/icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/assets/icons/icon-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}\n')
    hdr = "\n".join(f'  Header always set {k} "{v}"' for k, v in HEADERS)
    # Old WordPress addresses -> new pages, so bookmarks and search results keep working
    import re as _re
    redirects = []
    for old, new in sorted(B.INTERNAL.items()):
        path = old.strip("/")
        if not path:
            continue
        redirects.append(f"  RewriteRule ^{path.replace('.', chr(92) + '.')}/?$ /{new} [R=301,L,NE]")
    redirects.append("  RewriteRule ^news-events/([^/]+)/?$ /news/$1.html [R=301,L]")
    redirects = "\n".join(redirects)
    write(".htaccess", f'''# Newman College website: Apache settings (shared hosting such as cPanel)
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
AddDefaultCharset utf-8

# Always use HTTPS, and one host name
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{{HTTPS}} !=on
  RewriteCond %{{HTTP:X-Forwarded-Proto}} !=https
  RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [L,R=301]
  # Optional: send www.newmancollege.ac.in to newmancollege.ac.in (enable only if both names point to this server)
  # RewriteCond %{{HTTP_HOST}} ^www\\.(.+)$ [NC]
  # RewriteRule ^ https://%1%{{REQUEST_URI}} [L,R=301]
  # Never serve private files, backups or source files
  RewriteRule (^|/)(private|\\.git)(/|$) - [F,L]
  RewriteRule \\.(bak|old|orig|sql|log|ini|sh|py|md)$ - [F,L,NC]
  # Pages live in folders (about/ for about.html; tools/clean_urls.py): an old .html address goes to its folder,
  # keeping the ?query (the browser keeps the #part)
  RewriteCond %{{REQUEST_URI}} !(^/404\\.html|/index\\.html)$
  RewriteCond %{{DOCUMENT_ROOT}}/$1/index.html -f
  RewriteRule ^(.+)\\.html$ /$1/ [R=301,L]
  # Addresses from the old website
{redirects}
  # Uploaded files (photos and PDFs kept from the old WordPress site) must never run as programs
  RewriteRule ^(uploads|wp-content/uploads)/.*\\.(php\\d?|phtml|phar|pl|cgi|sh)$ - [F,L,NC]
</IfModule>

# Security headers
<IfModule mod_headers.c>
{hdr}
  Header always unset X-Powered-By
  Header unset X-Powered-By
  <FilesMatch "\\.(css|js|woff2|jpg|jpeg|png|webp|svg|ico)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
  <FilesMatch "\\.(html|xml|txt|webmanifest)$">
    Header set Cache-Control "public, max-age=600, must-revalidate"
  </FilesMatch>
  <FilesMatch "search-index\\.js$">
    Header set Cache-Control "public, max-age=3600"
  </FilesMatch>
</IfModule>

# Compression
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/plain text/xml application/javascript application/json application/xml image/svg+xml application/manifest+json
</IfModule>

AddType application/manifest+json .webmanifest
AddType font/woff2 .woff2
''')
    write("_headers", "/*\n" + "".join(f"  {k}: {v}\n" for k, v in HEADERS) + "\n/assets/*\n  Cache-Control: public, max-age=2592000\n")
    # PHP form handler and its private folder (blocked from the web)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server")
    shutil.copy(os.path.join(src, "enquiry.php"), os.path.join(OUT, "enquiry.php"))
    os.makedirs(os.path.join(OUT, "private"), exist_ok=True)
    for fn in (".htaccess", "enquiry-config.sample.php"):
        shutil.copy(os.path.join(src, "private", fn), os.path.join(OUT, "private", fn))


def B_url(u):
    return SITE_URL + "/" if u == "index.html" else f"{SITE_URL}/{u}"
