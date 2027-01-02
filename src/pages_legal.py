"""Privacy Policy, Terms of Use, contact form, site map, 404 page and the files a web server needs
(robots.txt, sitemap.xml, .htaccess, _headers, web manifest)."""
import datetime, html, os, shutil
import build as B
from build import e, page_hero, todo, ticks, layout, consent_embed, COLLEGE, PAGES, OUT, DEPARTMENTS, ORDER
from site_config import (PRODUCTION, SITE_URL, SITE_NAME, PLACEHOLDER, ENQUIRY_CATEGORIES, GRIEVANCE_ROLES, GRIEVANCE_CATEGORIES,
                         INTERNAL_PAGES, SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, CUSTOM_DOMAIN, TURNSTILE_SITE_KEY)

UPDATED = "2 January 2027" if TURNSTILE_SITE_KEY else "10 December 2026"
RETENTION_DAYS = 180   # enquiries; keep in step with submit_message in admin/db/018_messages.sql
GRIEVANCE_MAIL = "grievance@newmancollege.ac.in"
# the check on the two forms (Cloudflare Turnstile), once its Site Key is set
PERSON_CHECK = ('<li>When you start to fill in the form, a check by Cloudflare (Turnstile) makes sure that a person, not a robot, is sending it. For this, Cloudflare receives your internet address and technical details of your browser, '
                'but nothing that you type in the form. See <a href="https://www.cloudflare.com/turnstile-privacy-policy/" target="_blank" rel="noopener">Cloudflare\'s Turnstile privacy policy</a>.</li>\n') if TURNSTILE_SITE_KEY else ""


def ph(what):
    """An inline placeholder for a decision the college has not yet made."""
    return f'<span class="todo-inline">[{PLACEHOLDER}: {what}]</span>'


# ---------------------------------------------------------------- privacy policy
def build_privacy():
    mail = COLLEGE["email"]
    toc = [("who", "Who we are"), ("collect", "What we collect"), ("enquiry", "The enquiry form"), ("grievance", "The grievance form"), ("browser", "Settings kept in your browser"),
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
<li><b>When you send an enquiry or register a grievance:</b> the details you type in the form (see below).</li>
<li><b>When you e-mail or phone the college:</b> what you choose to tell us, handled by the college office in the same way as any letter.</li></ul></section>
<section id="enquiry"><h2>The enquiry form</h2>
<p>The <a href="{{R}}contact.html#enquiry">enquiry form</a> asks for your name, e-mail address, an optional phone number, a topic and your message. We use them only to answer your enquiry and to keep a record of it.</p>
<ul class="ticks"><li>The enquiry is kept in the college's own database, where the college office can see it, and is e-mailed to the office at {mail}. You get a reference number at once, and an e-mail acknowledging it.</li>
<li>Enquiries are deleted automatically {RETENTION_DAYS} days after they arrive.</li>
<li>To stop spam, your internet address is turned into a one-way code to count how many messages come from it in an hour. The address itself is not stored.</li>
{PERSON_CHECK}<li>Your details are not added to any mailing list and are not used for marketing.</li></ul></section>
<section id="grievance"><h2>The grievance form</h2>
<p>The <a href="{{R}}grievance.html">grievance form</a> asks for your name, e-mail address, phone number, who you are, your programme and register number if you wish, what the grievance is about and the grievance itself. We use them only to consider your grievance and to contact you about it.</p>
<ul class="ticks"><li>The grievance is kept in the college's own database and e-mailed to the grievance cell at {GRIEVANCE_MAIL}. Only the Principal and the members of the Students' Grievance Redressal Committee who are given access can read it.</li>
<li>Grievances are kept as the committee's records.</li>
<li>Spam is stopped in the same way as for enquiries.</li></ul></section>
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
    layout("privacy.html", "Privacy policy", body, "", desc="How the Newman College website handles personal information: no cookies, no tracking, and the details sent through its forms used only for that purpose.")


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
def _field(fid, name, label, control, required=True, hint=""):
    star = ' <span aria-hidden="true">*</span>' if required else ' <span class="meta">(optional)</span>'
    h = f'<span class="meta f-hint">{hint}</span>' if hint else ""
    return f'<div class="f-row"><label for="{fid}">{label}{star}{h}</label>{control}</div>'


def message_form(kind):
    """The Contact page's enquiry form (kind "contact") or the Grievance page's form (kind "grievance"). Both send to the
    college database (submit_message in admin/db/018_messages.sql), which gives a reference number at once; the college's
    mail script then e-mails the message to the office or the grievance cell and acknowledges it to the sender."""
    g = kind == "grievance"
    p = "grv" if g else "enq"
    mail = GRIEVANCE_MAIL if g else COLLEGE["email"]
    sel = lambda name, label, first, opts: (f'<select id="{p}-{name}" name="{name}" required data-label="{label}"><option value="">{first}</option>'
                                            + "".join(f"<option>{e(o)}</option>" for o in opts) + "</select>")
    rows = [_field(f"{p}-name", "name", "Your name", f'<input id="{p}-name" name="name" type="text" required minlength="2" maxlength="100" autocomplete="name" data-label="Name">'),
            '<div class="f-grid">' + _field(f"{p}-email", "email", "E-mail address", f'<input id="{p}-email" name="email" type="email" required maxlength="254" autocomplete="email" inputmode="email" data-label="E-mail address">')
            + _field(f"{p}-phone", "phone", "Phone", f'<input id="{p}-phone" name="phone" type="tel"{" required" if g else ""} maxlength="20" autocomplete="tel" inputmode="tel" pattern="\\+?[0-9 \\(\\)\\-]{{7,20}}" data-label="Phone" data-pattern-msg="Enter a phone number using digits, spaces, brackets or hyphens.">', required=g) + "</div>"]
    if g:
        rows += [_field(f"{p}-role", "role", "You are", sel("role", "Who you are", "Choose one", GRIEVANCE_ROLES)),
                 '<div class="f-grid">' + _field(f"{p}-programme", "programme", "Programme and year", f'<input id="{p}-programme" name="programme" type="text" maxlength="100" placeholder="BCom, second year" data-label="Programme and year">', required=False)
                 + _field(f"{p}-regno", "regno", "Register or admission number", f'<input id="{p}-regno" name="regno" type="text" maxlength="40" data-label="Register or admission number">', required=False) + "</div>",
                 _field(f"{p}-topic", "topic", "What it is about", sel("topic", "What it is about", "Choose one", GRIEVANCE_CATEGORIES)),
                 _field(f"{p}-msg", "message", "Your grievance", f'<textarea id="{p}-msg" name="message" rows="8" required minlength="20" maxlength="5000" data-label="Grievance"></textarea><span class="meta f-count" data-count-for="{p}-msg" aria-hidden="true"></span>',
                        hint="What happened, when, and who was involved. Do not include passwords or bank details.")]
    else:
        rows += [_field(f"{p}-topic", "topic", "Topic", sel("topic", "Topic", "Choose a topic", ENQUIRY_CATEGORIES)),
                 _field(f"{p}-msg", "message", "Your message", f'<textarea id="{p}-msg" name="message" rows="6" required minlength="10" maxlength="3000" data-label="Message"></textarea><span class="meta f-count" data-count-for="{p}-msg" aria-hidden="true"></span>')]
    rows.append(f'<div class="hp" aria-hidden="true"><label for="{p}-web">Leave this field empty</label><input id="{p}-web" name="website" type="text" tabindex="-1" autocomplete="off"></div>')
    if g:
        rows.append(f'<div class="f-row f-check"><input id="{p}-declaration" name="declaration" type="checkbox" value="yes" required data-label="Declaration"><label for="{p}-declaration">The details I have given are true to the best of my knowledge. <span aria-hidden="true">*</span></label></div>')
    use = "consider my grievance and contact me about it" if g else "reply to my enquiry"
    rows.append(f'<div class="f-row f-check"><input id="{p}-consent" name="consent" type="checkbox" value="yes" required data-label="Consent"><label for="{p}-consent">I agree that Newman College may use these details to {use}, as explained in the <a href="{{R}}privacy.html#{"grievance" if g else "enquiry"}">Privacy policy</a>. <span aria-hidden="true">*</span></label></div>')
    title, intro, btn = (("Register a grievance", "You get a reference number at once, and by e-mail. Fields marked", "Register grievance") if g else
                         ("Send an enquiry", "We reply by e-mail, usually within three working days. Fields marked", "Send enquiry"))
    return (f'<form id="{"grievance-form" if g else "enquiry"}" class="card enquiry" method="post" data-message-form data-kind="{kind}" data-api="{e(SUPABASE_URL)}" '
            f'data-key="{e(SUPABASE_PUBLISHABLE_KEY)}" data-fallback="{mail}"{f' data-sitekey="{e(TURNSTILE_SITE_KEY)}"' if TURNSTILE_SITE_KEY else ""} novalidate aria-labelledby="{p}-h">\n'
            f'<h2 id="{p}-h">{title}</h2><p class="meta">{intro} <span aria-hidden="true">*</span><span class="vh">with an asterisk</span> are required.</p>\n'
            + "\n".join(rows)
            + ('\n<div class="f-check-person" data-person-check></div>' if TURNSTILE_SITE_KEY else "")
            + f'\n<div class="f-actions"><button class="btn" type="submit">{btn}</button></div>\n'
            '<div class="form-status" data-form-status role="status" aria-live="polite" tabindex="-1" hidden></div>\n'
            f'<noscript><p class="todo">The form needs JavaScript. You can also write to <a href="mailto:{mail}">{mail}</a>.</p></noscript>\n</form>')


def enquiry_form():
    return message_form("contact")


def build_grievance():
    """Student grievances: the online form the UGC (Redressal of Grievances of Students) Regulations, 2023 ask every
    institution to provide, with who considers a grievance and the other ways to raise one."""
    body = page_hero("Student grievances", ["Student grievances"], "Raise a grievance with the college's Students' Grievance Redressal Committee, online, at any time.") + f'''
<section class="section"><div class="wrap split grievance-page"><div class="grid" style="gap:16px;align-content:start">{message_form("grievance")}</div>
<div class="grid" style="gap:16px;align-content:start">
<div class="card"><h2 class="h3">Who considers it</h2><p>The <a href="{{R}}cells.html#grievance">Students' Grievance Redressal Committee</a>, chaired by the Principal, considers every grievance registered here, under the UGC (Redressal of Grievances of Students) Regulations, 2023.</p></div>
<div class="card"><h2 class="h3">What happens next</h2><ul class="ticks"><li>You get a reference number as soon as you register the grievance, and by e-mail.</li><li>The committee considers it and contacts you by e-mail or phone.</li><li>Keep the reference number for any follow-up.</li></ul></div>
<div class="card"><h2 class="h3">Who sees it</h2><p>Only the Principal and the members of the committee who are given access can read a grievance. It is not shown on the website. See the <a href="{{R}}privacy.html#grievance">Privacy policy</a>.</p></div>
<div class="card"><h2 class="h3">Other ways</h2><ul class="ticks"><li>E-mail <a href="mailto:{GRIEVANCE_MAIL}">{GRIEVANCE_MAIL}</a>, or write to the Principal at the college office.</li>
<li>Complaints of sexual harassment go to the <a href="{{R}}cells.html#icc">Internal Committee</a>; ragging to the <a href="{{R}}cells.html#anti-ragging">Anti-Ragging Committee</a>.</li>
<li>If you are not satisfied with the committee's decision, you may appeal to the Ombudsperson appointed by Mahatma Gandhi University under the same regulations.</li></ul></div>
</div></div></section>'''
    layout("grievance.html", "Student grievances", body, "", desc="Register a grievance online with the Students' Grievance Redressal Committee of Newman College, Thodupuzha, and get a reference number at once.",
           search_text="Student grievance grievances complaint redressal committee online form register grievance UGC regulations ombudsperson")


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
<div class="card"><h2 class="h3">Grievances</h2><p style="margin:0">Students and parents can <a href="{{R}}grievance.html">register a grievance online</a> with the Students' Grievance Redressal Committee.</p></div>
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


# ---------------------------------------------------------------- server files (the Content-Security-Policy is in site_config.py)
from site_config import CSP


def write(name, text):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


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
        write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /profile-update/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    else:
        write("robots.txt", "# Staging build: keep search engines out\nUser-agent: *\nDisallow: /\n")
    write("site.webmanifest", '{"name":"Newman College, Thodupuzha","short_name":"Newman College","start_url":"/index.html","scope":"/","display":"browser",'
          '"background_color":"#FAFBFE","theme_color":"#121A4A","icons":[{"src":"/assets/icons/icon-192.png","sizes":"192x192","type":"image/png"},'
          '{"src":"/assets/icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/assets/icons/icon-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}\n')
    hdr = "\n".join(f'  Header always set {k} "{v}"' for k, v in HEADERS)
    # Old WordPress addresses -> new pages, so bookmarks and search results keep working
    import re as _re
    from old_addresses import OLD_ADDRESSES        # only addresses whose content is on the new site
    redirects = []
    for old, new in sorted(OLD_ADDRESSES.items()):
        path = old.strip("/")
        if not path:
            continue
        redirects.append(f"  RewriteRule ^{path.replace('.', chr(92) + '.')}/?$ {new} [R=301,L,NE]")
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
    # GitHub Pages: the college domain, once it is switched on (site_config.CUSTOM_DOMAIN)
    if CUSTOM_DOMAIN:
        write("CNAME", CUSTOM_DOMAIN.strip() + "\n")
    old_addresses()
    legacy_files()


MOVED_MARK = '<meta name="newman-moved" content="1">'   # the same mark as tools/clean_urls.py


def old_addresses():
    """The old WordPress addresses, on hosts that do not read .htaccess (GitHub Pages): a small page at each one
    (about-nirf/index.html) that sends the visitor to the new page, keeping anything after # or ?. Only the addresses in
    old_addresses.py, each checked to have the same content on the new site. Every new address must exist."""
    from old_addresses import OLD_ADDRESSES
    pages = {old.strip("/"): new for old, new in OLD_ADDRESSES.items() if old.strip("/")}
    missing = []
    for path, to in pages.items():             # the page, and the section after #, must be on the new site
        page, _, frag = to.partition("#")
        f = os.path.join(OUT, page.strip("/") + ".html") if page.strip("/") else os.path.join(OUT, "index.html")
        if not os.path.exists(f) or (frag and f'id="{frag}"' not in open(f, encoding="utf-8").read()):
            missing.append(f"/{path}/ -> {to}")
    if missing:
        raise SystemExit("Old addresses forward to pages that are not on the new site (fix src/old_addresses.py):\n  " + "\n  ".join(missing))
    n = 0
    for path, to in sorted(pages.items()):
        if os.path.exists(os.path.join(OUT, path + ".html")) or os.path.exists(os.path.join(OUT, path, "index.html")):
            continue                  # a page of the new site has this address: it wins
        write(os.path.join(path, "index.html"),
              f'<!DOCTYPE html>\n<html lang="en-IN">\n<head>\n<meta charset="utf-8">\n{MOVED_MARK}\n<meta name="robots" content="noindex">\n'
              f'<title>This page has moved</title>\n<link rel="canonical" href="{html.escape(SITE_URL + to)}">\n'
              f'<script src="/assets/moved.js" data-to="{html.escape(to)}"></script>\n<meta http-equiv="refresh" content="1; url={html.escape(to)}">\n</head>\n'
              f'<body>\n<p>This page has moved to <a href="{html.escape(to)}">its new address</a>.</p>\n</body>\n</html>\n')
        n += 1
    print(f"Old website addresses: {n} forward to the new pages.")


def legacy_files():
    """Documents from the old WordPress site, kept at their old addresses (wp-content/uploads/...) so that links to them
    in NAAC, NIRF and university documents keep working: src/legacy/ (filled by tools/import_old_uploads.py) is copied
    into the site as it is."""
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "legacy")
    if not os.path.isdir(src):
        return
    n = 0
    for dp, dn, fns in os.walk(src):
        for fn in fns:
            rel = os.path.relpath(os.path.join(dp, fn), src)
            os.makedirs(os.path.dirname(os.path.join(OUT, rel)), exist_ok=True)
            shutil.copy2(os.path.join(dp, fn), os.path.join(OUT, rel))
            n += 1
    print(f"Old website documents: {n} kept at their old addresses.")


def B_url(u):
    return SITE_URL + "/" if u == "index.html" else f"{SITE_URL}/{u}"
