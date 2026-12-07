# Maintaining the Newman College website

This guide is for whoever looks after the website. Sections 1 and 2 are needed before launch; the rest
is for day-to-day work.

---

## 1. Before the first upload (one-time)

**Server requirements**
- Apache 2.4 (most cPanel hosting) with `mod_rewrite`, `mod_headers` and `mod_deflate`. The included
  `.htaccess` handles HTTPS, security headers, caching, compression, the 404 page and redirects from old
  addresses. On Nginx, copy the same rules into the server configuration (the headers are also listed in
  `_headers`, the format used by Netlify and Cloudflare Pages).
- PHP 8.0 or later with `mail()` working, for the enquiry form only. Without PHP the form tells visitors to
  e-mail the office instead, and nothing breaks.
- A valid HTTPS certificate on `newmancollege.ac.in` **before** launch. The site tells browsers to use
  HTTPS only for a year (HSTS), so the certificate must stay valid.

**Photographs and documents are part of the site.** Every photo and PDF that used to load from the old WordPress
site is now stored in `src/assets/uploads/` (copied in November 2026, large PDFs reduced in size) and published with the
site, so the new site does not depend on the old one. Eighteen old documents were deliberately **not** copied because
they contain personal phone numbers or personal e-mail addresses: the handbooks and e-calendars of 2018–2025, four
teachers' CVs and the filled-in feedback forms (the list is `WITHHELD` in `src/seo.py`). Links to them were removed.
To put one back, prepare a copy without the personal details and link to it. The Handbook & Calendar of the last five years (2022–23 to
2026–27) is back on the site in this way: `tools/redact_phones.py` removed every mobile number, home landline and
personal e-mail address from each copy (the college's own numbers stay), and the copies are in
`src/assets/uploads/calendars/`. The `.htaccess` stops any program file in an
`uploads` folder from running, in case the old WordPress `uploads` folder is ever copied to the server.

**Set up the enquiry form**
1. Make a folder **outside** the web root, next to `public_html`, called `private`.
2. Copy `site/private/enquiry-config.sample.php` into it as `enquiry-config.php`.
3. Make a secret: `php -r "echo bin2hex(random_bytes(32)), PHP_EOL;"` and paste it in as `secret`.
4. Check `to` (where enquiries go) and `from` (a mailbox on the college domain, so mail is not marked as spam;
   ask the e-mail provider to include the web server in the domain's SPF record).
5. Make sure the web server can write to `private/enquiry-data` (it is created on the first enquiry).
6. Send a test enquiry from the Contact page and check that it arrives.

The handler refuses to run until a real secret is set. Never put the secret in `site/` or in any file that
is shared publicly.

**After launch**
- In Google Search Console, add the site and submit `https://newmancollege.ac.in/sitemap.xml`.
- Decide whether `www.newmancollege.ac.in` should forward to `newmancollege.ac.in`; if so, remove the `#`
  from the two lines marked *Optional* in `.htaccess`.
- Fill in the placeholders in the Privacy Policy (privacy officer, log retention) and the Terms of Use
  (place of jurisdiction). They are the items marked “[To be added: …]” on those pages.

---

## 2. Publishing an update

```sh
./build.sh zip          # builds site/, checks every link, makes dist/newman-college-website.zip
```

Upload the **contents** of `site/` (or unzip the zip) into the web root, replacing the old files. Do not
delete the `uploads` folder or the `private` folder outside the web root.

To try changes before they go live, `./build.sh staging` makes a copy that search engines will not index.

---

## 3. Updating content

| To change… | Edit | Notes |
|---|---|---|
| A notice (admissions, exams, results, events, tenders) | `src/content/notices.csv` | One row per notice; open in Excel and save as “CSV UTF-8”. Instructions are in `src/content/README.txt`. The build stops with a clear message if a row has a mistake. |
| College name, address, phones, e-mail, social links | `src/data.py` → `COLLEGE` | |
| Departments, programmes, teachers, heads | `src/data.py` → `DEPARTMENTS` | Additions and corrections from the 2026–27 Handbook are in `src/data_pages.py` (`NEW_FACULTY`, `FAC_EDIT`, `FAC_REMOVE`). |
| A teacher's profile (education, publications, interests) | `src/faculty_profiles.py` | Keyed by the page name, e.g. `fr-dr-eldho-k-thomas`. |
| A teacher's college roles for the year (convener, coordinator, director, nodal officer…) | `src/college_roles_2627.py` | Taken from the Handbook & Calendar 2026–27. Names must match the faculty list. For a new year, copy the file and update the import in `src/build.py`. |
| Handbook & Calendar PDFs (Academics → Academic calendars) | `src/data_pages.py` → `ACADEMIC_CALENDARS` | Keep the last five years. For a new year: run `python3 tools/redact_phones.py new.pdf src/assets/uploads/calendars/handbook-calendar-2027-28.pdf` (needs `pip install pymupdf`), look at the pages it reports, add the year at the top of the list and remove the oldest. Never publish a handbook without running the tool: the printed one lists every teacher's mobile number. |
| Committees, cells, clubs and forums (Task Force) | `src/committees_2627.py` | All 199 committees of 2026–27, shown on Governance → Committees and cells, the Cells page, club pages, the Innovation page and the Research page. Generated from the handbook with `tools/handbook/parse_task_force.py` and `tools/handbook/make_committees.py`, then checked against the printed pages; small corrections can be made by hand in the file. Student representatives are not named. A teacher's name is shown as on their profile when it matches one (`src/committees_view.py`, `ALIASES`). |
| Office staff and college officers | `src/data_pages.py` → `OFFICE_STAFF`, `ADMIN_OFFICERS` | From the Handbook & Calendar 2026–27, pages 29–31. |
| Official phones of the principal, vice-principals, bursar, nodal officer and heads | `src/official_phones_2627.py` | Shown only on that person's own profile (Phone button and At a Glance). The privacy check allows one such number per profile and no others. When the database is connected, the admin panel's “Official phone” field wins. |
| Endowment awards, endowment lectures and quizzes, government scholarships, fee concessions | `src/scholarships_2627.py` | From the Handbook & Calendar 2026–27. Shown on Academics → Scholarships, and on a department's “Awards & Endowments” tab when it has any. Deposit numbers and amounts are left out on purpose. |
| Milestones (About → History, and each department's History tab) | `src/data.py` → `MILESTONES` | Drawn as a winding road (`timeline()` in `src/build.py`, styles under “Milestones road” in `style.css`): one stop per year, four a row on wide screens, two on medium ones, a straight road on phones. Each card's short title and icon come from words in its text (`_TL_RULES`); add a rule there for a new kind of milestone. A year with several entries shows the one that gave the card its title and folds the rest behind "More details" (the card grows when opened), so it stays the size of the others. |
| Faculty photos lined up | `tools/align_portraits.py` | Re-crops every portrait from its `-full.jpg` so the eyes and head size match (400 × 500; eyes at 190 px, chin at 305 px, face centred). Where a photo is too tight it fills the edges from the photo's own background. Needs `pip install dlib-bin` and the model `shape_predictor_68_face_landmarks.dat` from the `face_recognition_models` package on PyPI (set `DLIB_LANDMARKS` to its path; the model is not kept in the project because of its size). A photo edited by hand to that size and position can simply replace `src/assets/photos/faculty/<slug>.jpg`. |
| Qualifications under a teacher's name | `short_qual()` in `src/build.py` | The record keeps everything; cards and profile headers show: with a PhD, the PG degrees and PhD; otherwise with NET, the PG degrees and NET; other permanent teachers, the PG degrees; other teachers on contract, as recorded. PDF is never shown as a qualification: a postdoctoral fellowship appears under Experience. |
| Page texts (About the college, vision, mission, milestones, Principal's message; each department's introduction, vision, mission, HOD message, history, milestones) | Admin panel → Page texts, once `010_page_texts.sql` and `seed_texts.sql` have run | The database copy is then the one used: change these texts in the admin, not in `src/data*.py` (those stay as the fallback and for builds without the database). Restore the original in the admin returns a text to the built-in one. `tools/export_texts.py` remakes `seed_texts.sql` from the Python data. |
| Boards of Studies and statutory bodies (Governing Body, Academic Council, Finance Committee, others) | Admin panel → Boards & bodies, once `011_bodies.sql` and `seed_bodies.sql` have run | A published Board replaces the external-member placeholders on its department's Board of Studies tab (the Head and teachers still come from People); a published body gets its page under Governance → Bodies for autonomy, marked Constituted. Drafts change nothing on the site. `tools/export_bodies.py` remakes the seed. |
| Department pictures on the school pages | `src/assets/photos/departments/<slug>.jpg` (800 × 600) | Shown on the side of each department's tile, in a white mount with a blue-green outline. A department without a picture shows its symbol instead. |
| Scholarship notices | Admin panel, kind “Scholarship notice” | Appear under Notices → Scholarships, at the top of the Scholarships page and as their own pages. |
| Recent publications found in OpenAlex | `src/pubs_openalex.py` | Works affiliated to Newman College, 2023–2026. Add or correct entries by hand; each lists the teachers it belongs to. The build merges them into the profiles, newest first, links DOIs and replaces older untitled announcements of the same work. |
| Governance (Managing Council, College Council, IQAC) | `src/build.py` → `MANAGING_COUNCIL`, `COLLEGE_COUNCIL`, `IQAC_MEMBERS` | |
| Retired staff, former heads, rank holders, placements | `src/data_pages.py` → `RETIRED`, `SUCCESSION`, `RANK_HOLDERS`, `PLACEMENTS` | |
| Facilities, clubs, cells, scholarships, IQAC documents | `src/data_pages.py` | Search the file for the page's heading. |
| Department introductions and histories | `src/data_profiles.py` | |
| Privacy Policy, Terms, Contact page, server settings | `src/pages_legal.py` | |
| Governance pages, NIRF page, RTI page, tenders | `src/pages_gov.py` | The strip of governance pages is the list `GOV` at the top. |
| Home page: the five main buttons, the funding paragraph | `src/data_pages.py` → `HOME_BUTTONS`, `SUPPORT_PARA` | |
| Home page: alumni speaking about the college | `src/data_pages.py` → `ALUMNI_VOICES` | Add a dictionary (name, role, quote, optional video) for each new voice. |
| Home page: the moving strip of notable alumni | `src/data_pages.py` → `ALUMNI_NAMES` | Name and one line each. |
| Recruiters' logos | `src/assets/recruiters/` | Save a logo as the company name in lower case with hyphens, e.g. `federal-bank.png` or `.svg`; it replaces the name automatically. Use logos the company has approved. |
| Staff news kept off the Notices list | `src/data_pages.py` → `NOT_NOTICES` | |
| Site address, search-engine settings, analytics | `src/site_config.py` | |

**Rules for content**
- Show only institutional `@newmancollege.ac.in` e-mail addresses and office phone numbers. Never add a
  personal mobile number or personal e-mail address.
- Where information is missing, leave the “To be added” box rather than guessing. `CONTENT-TODO.md`
  (rebuilt by `./build.sh`) lists every one of them, page by page, so it can be sent to departments.
- Use British spelling (programme, organise, centre).
- Paragraphs of 160 characters or more are justified automatically (`tools/polish_site.py`); headings, names and short
  lines are never justified. The faculty directory shows name, designation and qualifications only; e-mail addresses and
  official phones appear on the profile pages. Department pages have no banner photograph in the title.

**Photographs**: put JPEGs in `src/assets/photos/` (or a dated folder under `src/assets/uploads/`), no wider than 1600 px, saved at about 80 % quality.
PDFs go in `src/assets/uploads/` too; `python3 tools/import_assets.py <folder>` copies a batch and shrinks large PDFs.
**Teachers' photographs**: run `python3 tools/faculty_photo.py "Dr. Aby Thomas" photo.jpg` (the name exactly as on the
site; `--batch list.csv` with columns `name,file` does many). It saves a head-and-shoulders crop for the cards and the whole
photograph for the enlarged view in `src/assets/photos/faculty/`, and lists the name in `portraits.json`; the photograph itself
(background, colours) is not changed. It needs `pip install opencv-python pillow`. If a crop looks wrong, crop the photo by
hand to a 4:5 head-and-shoulders shape and save it over `src/assets/photos/faculty/<name>.jpg`. Three older photos are still
set in `LOCAL_PHOTOS` in `src/build.py`.
Gallery page: “College and campus” shows untagged photos from the admin panel and `GALLERY`; “Arts, sports and service” is
`GALLERY_ALBUM`; “Departments” has one group per department (photos tagged to it in the admin panel, its old banner and
`DEPT_PHOTOS`) with a link to the department page; “Clubs and forums” is `CLUB_PHOTOS` plus club-tagged photos.
Event photographs: the captioned set at the top of the gallery is `GALLERY_ALBUM`, photos on a department page are
`DEPT_PHOTOS`, and photos on the Facilities cards are `FAC_PHOTOS` (all in `src/data_pages.py`). Save each photo as
`<name>.jpg` (up to 1280 px) and `<name>-card.jpg` (720 px) in `src/assets/photos/site/`.
If the emblem changes, run
`python3 tools/make_icons.py` to remake the favicon, app icons and the social-media preview image.

---

## 4. Checks

`./build.sh` always runs `tests/check_links.py`: broken links, missing images, one heading per page,
titles, descriptions, inline scripts and insecure `http://` links. The fuller checks need
Playwright (`pip install playwright && playwright install chromium`):

```sh
python3 tests/interactions.py             # every tab, filter, sort and photo viewer on every page
python3 tests/responsive.py               # every page at 360, 768, 1024, 1366 and 1920 px wide
# with a local PHP server that behaves like the live one:
php -d sendmail_path="$PWD/tests/sendmail-test.sh" -S 127.0.0.1:8090 -t site tests/router.php &
python3 tests/forms_e2e.py                # enquiry form, spam protection, privacy settings, search, 404
npm install axe-core && python3 tests/accessibility.py   # WCAG 2.2 AA check of every page
```

For the PHP test server, create `private/enquiry-config.php` next to `site/` (it is never uploaded).

---

## 5. Backups

| What | Where | How often |
|---|---|---|
| This whole project folder (program, content, documents) | A college Google Drive or a private Git repository | After every change |
| Each uploaded `dist/newman-college-website.zip`, renamed with the date | Same place | Every upload |
| `private/enquiry-config.php` and `private/enquiry-data/` | Server backup (cPanel “Backup”) | Weekly |
| The `uploads` folder on the server | Server backup | Monthly, and before any major change |

To undo a bad update, upload the previous dated zip. Nothing else on the server needs to be restored.

---

## 6. Logs and monitoring

- `private/enquiry-data/enquiry-YYYY-MM.log`: one line per form submission (time, anonymous visitor code,
  result: sent, invalid, spam, rate-limited). Personal details are not in this log.
- `private/enquiry-data/enquiries-YYYY-MM.jsonl`: copies of enquiries, deleted automatically after the
  number of days set in the config (180 by default; keep this in step with the Privacy Policy).
- The hosting provider's access and error logs (cPanel → Metrics). Check the error log once a month.
- A free uptime monitor (for example UptimeRobot) can e-mail the office if the site goes down.

---

## 7. Security checklist (once a term)

- PHP version is still supported by the host.
- HTTPS certificate is valid and renews automatically.
- The secret in `enquiry-config.php` has not been shared; change it once a year.
- No new files have appeared in the web root or in `uploads` that nobody recognises.
- `./build.sh` passes, and the Contact form still delivers a test enquiry.

The site sets no cookies and uses no analytics. If statistics are wanted later, use a cookie-free service
(Plausible or a self-hosted Umami), set it in `src/site_config.py`, add its address to the
`Content-Security-Policy` in `src/pages_legal.py`, and describe it in the Privacy Policy.

## Added on 29 November 2026

| What | Where | Notes |
|---|---|---|
| Schools | `src/data_profiles.py` → `SCHOOLS_FULL`, `src/data.py` → `SCHOOLS` | Six schools: Languages and Literature; Social Sciences; Sciences; Life Sciences; Commerce; Physical Education (Languages and Literature and Social Sciences were split on 30 November 2026). |
| Vision, mission and core values | `src/data_pages.py` → `VISION`, `MISSION`, `CORE_VALUES` | Shown at the top of the About page. |
| College prayer | `src/build.py` → `COLLEGE_PRAYER` | "Lead, Kindly Light", About page, patron section. |
| Newman News (e-newsletter) | `src/data_pages.py` → `NEWSLETTER` | Add each new issue at the top of the list: ("Month Year", "flipbook or PDF address"). Shown on the home page, News and events, and the Research page. |
| Exam calendars and timetables | `src/data_pages.py` → `EXAM_DOCS`, `EXAM_DOCS_YEAR` | Put the file address in the third field when a calendar or timetable is uploaded; empty shows "To be uploaded". |
| Scholarship WhatsApp channel | `src/pages_v4.py` → `SCHOLARSHIP_WHATSAPP` | Paste the channel link; until then the card shows "To be added". |
| Research guides in a fixed order | `src/build.py` → `GUIDES_AS_LISTED` | Departments listed here show their guides in the order given in `data.py`; others are sorted. |
| Retired teachers' order | `src/data_pages.py` → `retirement_order` | Order of retirement, earliest first, rebuilt from the two lists the college has; no years are recorded. |
| Accessibility options | `src/assets/a11y-init.js`, the panel in `src/build.py` (`header`), the code in `src/assets/main.js`, styles at the end of `src/assets/style.css`, help page `pages_legal.build_accessibility` | Text size, high contrast, readable text, link highlighting, stop movement, large pointer. Kept in the visitor's browser only. |
| Capitalisation of headings | `src/build.py` → `title_case_headings`, `SMALL_WORDS` | Every heading, menu item, tab, side menu, breadcrumb, table heading and footer link is capitalised the same way: each word capitalised except short words such as a, the, and, of, in, is, are. |
| Clubs and forums | `src/data_pages.py` → `CLUBS_FULL`, `CLUB_ABOUT`, `CLUB_GROUPS` | 33 pages under clubs/ (NCC, NSS and 31 clubs and forums). A new club needs a line in `CLUBS_FULL`, its place in `CLUB_GROUPS` and, if it has one, a description in `CLUB_ABOUT`. Coordinators come from `committees_2627.py`; if the club's name there differs, add it to `CLUB_TF` in `src/pages_v4.py`. |
| Scholarship winners | `src/data_pages.py` → `SCHOLARSHIP_WINNERS` | One line per scholarship: (name, awarded by, amount, month, [(student, programme)], Instagram post code). Shown on the Scholarships page; a list of more than six names gets a full-width card. Add the department line to `DEPT_HIGHLIGHTS_ADD` too. |
| News, achievements and research from Instagram | `src/data_pages.py` → `INSTA_MORE`, `ACH_KIND`, `INSTA_PUBS`, `FAC_UPDATES` | `INSTA_MORE`: (date, page name, title, text, "achievements"/"events"/"news"/"research", post code, department). Put the page name in `ACH_KIND` to list it on the Achievements page too. |
| Card design | `src/assets/style.css` → `--card-bg`, `--card-rays`, `--card-edge` (top of the file) | White cards with a blue-to-maroon top edge, a faint wash and the banner's light rays in the corner. Change the three variables to restyle every card at once; high-contrast mode shows plain white cards. |
| Teachers' own profile forms (30 November 2026) | `src/faculty_updates_2611.py` → `UPDATES`, `FAC_EMAIL`, `DROP_PUBS`; applied in `src/build.py` | 24 profiles from the "Newman Faculty Profile (Website)" folder. Keys ending in `_add` extend what is already on the profile; other keys replace it. Only official @newmancollege.ac.in e-mails are used. To add the next form, copy an entry and fill in education, experience, interests, publications, projects, supervision, awards, roles and selected talks. |
| Faculty photos, 30 November 2026 | `tools/faculty_photo.py`, `src/assets/photos/faculty/portraits.json` | Photographs in five batches, including the Patron (Mar George Madathikandathil), Rev. Dr. Paul Parathazham and Rev. Fr. Benson N. Antony under Management; the last batch replaced the photos of Ms. Geethumol Suren, Ms. Neenumol Mathew, Mr. Benny Paulose and Mr. Joby Thomas with grey-background ones. Cropped only, backgrounds untouched; Mar George and Mr. Sandeep Sabu cropped by hand. |
| Folder of all photos | `tools/photo_folder.py` → `dist/newman-college-photos.zip` | Run after a build. Every teacher and member of the management, each file named with the official name as on the website: Management/, Faculty/<department>/, the same as 4:5 website crops, and Photo list.csv showing which photos are old website photos or too small (under 600 pixels on the long side). |
| Empty profile headings | `src/build.py` → `build_faculty_profile` (`sec`) | A heading with nothing under it is left off the profile page, as are an empty Academic profiles box and empty facts. `CONTENT-TODO.md` lists, for each teacher, the headings not yet on the page. |
| No mobile numbers or personal e-mail | `tests/check_privacy.py` (run by `build.sh`) | The build stops if any page shows a mobile number, a phone link that is not a college 04862 number, or an e-mail address that is not @newmancollege.ac.in. Profiles show only the official e-mail. |
| Chemistry research scholars and guides (30 November 2026) | `src/data.py` → `DEPARTMENTS["chemistry"]["research"]` (`scholars` made with `_CS(name, guide, topic, year, status)`, `phds` as (name, thesis title, year, guide)); supervision lines in `src/faculty_updates_2611.py` | From the department's list. Dr. Bejoy Thomas is not listed as a guide, but stays as guide of his scholars until they change guide. Topics and years from the current website are kept; "Meenu Varghese" there is the department's "Meenu Eldhose", and the spelling "Rubiah M. H." (not "Rubiyah") and the 2025 PhD year for her and Reeba Mary Cherian are correct (all confirmed 30 November 2026). In the Emeritus directory, "Rev. Sr. Gracy" is the confirmed spelling. A PhD entry may now carry a fourth field, the guide; the Research page lists the PhDs of every department. |
| Retired teachers (Emeritus Newman, 30 November 2026) | `src/emeritus_2026.py` (`EMERITUS`, in the directory's order), photographs in `src/assets/photos/retired/` (`<number>-<name>.jpg` and `-full.jpg`), the directory PDF and its cover in `src/assets/docs/`; page in `src/pages_v4.py` → `build_retired`; department lists from `RETIRED` in `src/data_pages.py` | 199 teachers from "Emeritus Newman: Directory 2026" of the Retired Teachers Forum: the Founder Secretary and the Principals, then each department, with photo, qualifications, posts, years of service and phone number (deceased marked †). Three teachers in the Handbook's list but not in the directory are kept at the end of their department (`RETIRED_NOT_IN_DIRECTORY`). Phone numbers are shown on this page only, at the college's request; `tests/check_privacy.py` allows them on `retired.html` (`PHONES_ALLOWED`) and nowhere else. House addresses are not on the page but are in the PDF (compressed from 88 MB to 12 MB with Ghostscript, /ebook). |
| Teachers who have left (30 November 2026) | `src/data_pages.py` (`NEW_FACULTY`), `src/committees_2627.py`, `src/assets/photos/faculty/` | Ms. Lakshmi R. (History) and Ms. Anjana Lalu (Commerce, self-financing) are no longer at the college: their profiles, photographs, department entries and committee places have been removed. |
| MG University syllabi (30 November 2026) | `src/data_pages.py` → `MGU_SYLLABUS`, `MGU_UGP_PAGE`; `src/build.py` → `_syllabus_html` | Each department's "Syllabus & outcomes" links the MGU-UGP (Honours) syllabus PDF of its programmes, 2024 admission onwards, from cap.mgu.ac.in (each link opened to confirm the programme), and the MGU page that lists later amendments. MGU does not publish its postgraduate syllabi online, so those are still to be added, as are POs, PSOs and COs. |
| National Scholarship for Postgraduate Studies (30 November 2026) | `src/data_pages.py` → `SCHOLARSHIP_WINNERS` (a card's last field may be a list of (label, URL) links instead of an Instagram code) | Newman College students in the UGC merit lists: 4 in 2023–24 and 8 in 2024–25 (provisional list), with links to the official lists. The scheme began in 2023–24; no 2025–26 list had been published. Also added to the department highlights. |
| Scholarships Cell WhatsApp channel | `src/pages_v4.py` → `SCHOLARSHIP_WHATSAPP` | Link on the Scholarships page. |
| Publication details found online (30 November 2026) | `src/faculty_updates_2611.py` → `PUB_DETAILS` (applied in `src/build.py` before sorting) | Journal, volume, pages, DOI, year or ISBN filled in where a reliable online record was found. About 29 entries still lack a journal or year, mostly placeholders or journals without online records; they need the details from the teachers. |
| Placements 2026 and recruiter logos (30 November 2026) | `src/data_pages.py` → the last `PLACEMENTS` list (the earlier one is overridden); `src/data.py` → `RECRUITERS`; logos in `src/assets/recruiters/<slug>.png` | 2026 placements from the college's Instagram posters (Avant Tax, ICICI Bank, Federal Bank, ZEST, Intelligen). The placed-students table now has a Programme column. Recruiters show as logo tiles where `assets/recruiters/<slug>.png|svg` exists (slug: lower-case name with hyphens), otherwise as name tiles. Bank logos from github.com/praveenpuglia/indian-banks; TCS, Infosys and Wipro from Simple Icons in brand colour; Avant Tax, Intelligen and ZEST cropped from the college's posters. To add a logo, drop a PNG or SVG with the right slug in that folder. |
| UGC NET (30 November 2026) | `src/data_pages.py` → `ugc-net-jins-joy` item and the commerce highlight | Jins Joy (MCom), September 2026. |
| Gallery: Monsoon reflections | `src/data_pages.py` → `GALLERY_ALBUM` (first item); `assets/photos/site/monsoon-reflections(.jpg, -card.jpg)` | The New Indian Express photo (Shiyami) of the 2026–27 inauguration, shown with its credit. |
| Changes of 30 November 2026 (evening) | various | Succession list linked from the About menu, tabs in the order Patrons, Managers, Secretaries, Principals, Vice-Principals, Bursars. "Heavenly patron" for St. John Henry Newman. Management: Prof. Biju Peter before Maj. Prageesh C. Mathew; Rev. Fr. Alen Alex Vellamkunnel (Director, Self-Financing Division) added. New photos: Dr. Jenni K. Alex (everywhere except the Principal's message), Bany Joy, Rose Mary Paul, Romy Thomas, Fr. Alan, Thomas Chacko, Devika Vijayan, Princy Jacob; Benny Paulose re-cropped. Communicative English is no longer a department: its teachers are in an English tab on the Commerce (Self-Financing) page (`group="English"`, end of `src/data.py`). BSc Statistics syllabus removed. Tenders page (`tenders.html`, Campus Life menu). |
| Notes for editors are hidden on the public site | `src/build.py` → `todo()`; `tools/polish_site.py` (runs after the pages are built) | "To be added" notes appear only in `./build.sh staging`, which also refreshes CONTENT-TODO.md. `tools/polish_site.py` removes any remaining working notes from the built pages. |
| Staff photo protection | `src/assets/main.js` (end), `src/assets/style.css` (end) | Right-click and long-press "Save image" and dragging are off for staff photographs; an enlarged photo is blurred while the window is out of focus or after Print Screen; photos are left out when printing. Screenshots cannot be blocked by any website, and the files can still be reached by a determined visitor. |
| Home page (1 December 2026) | `src/build.py` → `build_home`; `src/assets/style.css` (end) | Order: welcome, the Principal's message, alumni. The Principal's message, the home page and the management card use the office photo (`assets/uploads/2026/11/jenni-k-alex-office.jpg`); faculty and department pages use the portrait. The alumni band shows notable alumni beside the video. The alumni video is the college's own file, `src/assets/video/alumni-voice.mp4` (with `alumni-voice.jpg` as its still), played on the page itself; without that file the page falls back to the Instagram embed. English teachers of the Self-Financing Division appear under Faculty on the Commerce (Self-Financing) page, as a group like Statistics under Mathematics. NAAC, KIRF and 1964 cards in gold, pink and teal. |
| Social media links | `src/data.py` → `COLLEGE["facebook"|"instagram"|"youtube"]`; `src/build.py` (top bar, home page "Follow Newman College" band, footer); `src/pages_v4.py` (News page card) | The NCC and NSS Instagram accounts and the Scholarships Cell WhatsApp channel are also linked from the home page band. |
| School names and short forms (1 December 2026) | `src/data.py` → `SCHOOLS`; `src/data_profiles.py` → `SCHOOLS_FULL` | School of Languages and Literature (SLL), School of Social Sciences (SSS), School of Physical and Mathematical Sciences (SPMS; was School of Sciences), School of Life and Behavioural Sciences (SLBS; was School of Life Sciences), School of Commerce (SCOM), School of Physical Education (SPE). Page addresses under `schools/` are unchanged. |
| Look of the home page (1 December 2026) | `src/assets/style.css` (end); `src/build.py` → `recruiter_tile` | School tiles share one height; recruiter logos are sized to the same area; NAAC, KIRF and 1964 cards are light with coloured figures; on phones and tablets the header has a light brand gradient and the top bar shows the social media icons. |
| Notable alumni on the home page | `src/data_pages.py` → `ALUMNI_NAMES`; `src/build.py` → alumni band; `src/assets/style.css` and `main.js` (end) | Every name in `ALUMNI_NAMES` scrolls upwards in a fixed frame beside the video, pausing on hover and with the Pause button; the speed stays the same as names are added. Visitors who ask their device for reduced motion get a still list they can scroll themselves. The welcome text and the Principal's message share one typeface and size. |
| Teacher profiles: long lists (1 December 2026) | `src/build.py` → `SHOW` (publications); `src/assets/main.js` (end) | Current college roles show 5 and every other list 10, with a "View more" button; publications show 10 with "View more". Dr. Boney Bose: Research Director (designation and first college role). On the Research page, teachers guiding at other centres follow the college's research guides. |
| Changes of 1 December 2026 (morning) | various | Programmes page without the Department column; Physics guide count is the number listed; paragraphs justified site-wide (`:where(main, .section, .panel, .card) p`); clicking a department tab scrolls to the tab bar below the header; Sports card on the home page uses the tug-of-war photo; each school page shows "Dean of the School — to be nominated" (on autonomy). |
| College Prayer and welcome photo (2 December 2026) | `src/assets/style.css` (end); `src/assets/main.js` (end) | Each prayer line stays on one line; the text shrinks slightly on narrow screens rather than breaking lines. The home welcome photo has a lighter blue-to-magenta gradient (top to bottom on phones). |
| Faculty photos (2 December 2026) | `src/assets/photos/faculty/` (`*.jpg`, `*-full.jpg`); `portraits.json` | Cintil Jose Chirayil, Anu Mary Joseph, Biju Peter, Veena Vinod, Jithin Joy, Sona John. Light grey backgrounds kept as supplied; crops by `tools/faculty_photo.py`. The file for Veena was named "Veena Vijayan"; the site keeps "Ms. Veena Vinod" until the college confirms the official name. |
| Content from the admin panel (3 December 2026) | `src/db_content.py`; `src/content/db_snapshot.json` (made by `tools/db_snapshot.py`); `src/content/page_templates.json`; hooks in `src/build.py`, `src/pages_v4.py`, `src/content_notices.py` | When `src/content/db_snapshot.json` exists, the build takes the teachers (with their profiles), the office staff, and every published item and page from the admin database: notices, news, events, exams, time tables, results, admissions and tenders become notice pages; achievements go to the Achievements, department, club and teacher pages; publications, rank holders, placements, newsletters and gallery photographs to their pages; pages made from templates go to `pages/<address>.html` and, if chosen, into a menu. Without the file the site is built from the Python data alone. Once the database holds the teachers, **change teachers in the admin panel, not in `src/data.py` or `src/faculty_profiles.py`**: the database wins. `tools/export_seed.py` writes `admin/db/seed_content.sql` from the Python data (run once). Staging builds show each page template, unlinked, under `pages/templates/`. Teachers are kept in each department's official order everywhere (their colleagues box now follows it too). |
| Names corrected, 30 November 2026 | `src/data.py`, `src/data_pages.py` (`OFFICIAL_FACULTY_ORDER`), `src/faculty_profiles.py` (`SLUG_BY_NAME`), `portraits.json` | "Ms. Maria Mathews" (as in the 2026–27 handbook; page address unchanged) and "Rev. Dr. Paul Parathazham" under Management. |
| Changes of 4 December 2026 | various | Physics research guides and scholars: `src/physics_research_2627.py` (the department's list, with names spelled as in the earlier records; applied in `src/build.py` after every other source; awarded PhDs are separate). Examinations page: the examination office from Admin → Boards & bodies (`012_exam_office.sql`), shown once published; until then the fixed text stays. Mohammed Sinan C. C.'s official phone on the Scholarships page (`src/pages_v4.py` → `_sinan_phone`; the number is in the database and `src/official_phones_2627.py`; `scholarships.html` is allowed in `tests/check_privacy.py`). Facilities: no common instrumentation facility, no banner, no photos for the laboratories, computer centre or sports ground (`src/data_pages.py`). Vision, mission and core values on About: pearl grey with gold (`style.css`, end, with high-contrast overrides). School pages: "Departments in this school" (`data-keep-case` keeps a heading as written); no corner lines on the department pictures. |
| Changes of 4 December 2026 (afternoon) | various | Department banners: the department's picture beside its name in five floating slanted tiles (`page_hero(..., tile=)` in `src/build.py`; styles at the end of `style.css`), from `assets/photos/departments/` via `dept_picture()`. Faculty directory: the IQAC Coordinator (from `ADMIN_OFFICERS` in `src/data_pages.py`) right after the Bursar (`directory_leads()`, `lead_rank`). Physics: scholars who have since been awarded the PhD go in `AWARDED` in `src/physics_research_2627.py`; the research centres table counts Physics PhDs and scholars from the data. Admin: a live preview in the teacher and staff editors; a Status for each person (013): on a break hides them, retired moves them to the retired lists (`db_content.apply_retired`; cards from `RETIRED_FROM_ADMIN` in `src/pages_v4.py`). |
| Changes of 4 December 2026 (evening) | various | Botany & Biotechnology page: Botany and Biotechnology groups (`FACULTY_GROUPS` in `src/build.py`; `FACULTY_GROUPS_PAGE_ONLY` keeps one Board of Studies). Faculty directory (`build_faculty`): Principal, Vice-Principals, Bursar, IQAC Coordinator, Heads (including group heads such as Statistics and Biotechnology), permanent teachers, teachers on contract, each A–Z; the department sort follows each department page (`page_order`, `data-dorder`). Tabs: larger, dark labels (`style.css`, end). Home page: recruiters in two moving rows with a Pause button; the alumni band puts the video between the words and the notable alumni on phones; notable alumni have portraits in `assets/photos/alumni/` (third field of `ALUMNI_NAMES`). Rear Admiral S. Balachandran removed (no source found); Adv. Dean Kuriakose added. |
| Teachers update their own profiles (6 December 2026) | `src/pages_profile_update.py` (writes `profile-update.html`); `src/assets/profile-update.js`, `profile-update.css`, `profile-form-core.js`, `photo-frame.js`; admin → Profile updates (`admin/db/014_profile_updates.sql`) | Each teacher gets a personal link from the admin (copy message for WhatsApp, SMS, e-mail or a printed QR slip). The page is not in the menus, the sitemap or the search, and works only with a valid link. Education and Experience are required: at least the PG degree, with From and To years and the university; a PhD has a status (Awarded, Ongoing or Thesis submitted) with its research centre and university: an ongoing PhD gives only its start year ("PhD, … (ongoing)"), a submitted thesis its start year and year of submission. Class or grade (First Class, Distinction…) is optional and shows with the degree. Degrees and posts are chosen from lists (with "Other, type it"); capitals are put right as the teacher types. NET, JRF and SET are yes-or-no questions and show as one line ("NET and JRF"). A rank or medal given with a degree is listed under Awards and recognition, once; the build does the same for older profiles (`edu_distinctions()` in `src/build.py`). Every section is optional except Education and Experience. The photograph is framed on the phone (4:5, hair line at the same height); the office can download the original, change its background and upload the corrected one when approving. Nothing reaches the website until the Super Admin approves it. Every dated list on a profile (education, experience, publications, projects, awards, roles, activities) is shown latest first: `latest_first()` in `src/build.py`, with the same rule in the form (`latestFirst`) and the admin preview. Profile order everywhere: About, Education, Institutional roles and responsibilities, Experience, Publications (latest first), Research interests, Projects, Research supervision, Awards and recognition, Academic roles and memberships, Talks, training and other activities. Tests: `node --test tests/profile_form.test.mjs`. |
| One format for publications and talks (6 December 2026) | `src/profile_format.py`; `tests/check_profile_format.py` (runs in `build.sh`); the same lines in the admin preview (`admin/app/lib.js` formatPub, formatTalk); `tools/make_profile_format_sql.py` made `admin/db/015_profile_format.sql` | Publication: Authors, *Title*, Journal or conference, Vol. 12, 2024. Talk, seminar or programme: Event, *Title of the talk*, Invited talk (or Paper presented, Poster presented, Resource person, Session chair, Panellist, Organiser, Participation), 2024. One full stop at the end, no comma after a title that ends in ? or !, latest first, no DOI shown (a known DOI still links the title). The teachers' form asks authors, title, journal or conference and year (required) and the volume (optional); for a talk the event, the teacher's part and the year (required) and the title (if any). Older entries are put in the format when the site is built: journal names in short written in full, the volume taken out of the journal's name (issue and pages left out), "chapter in Springer eBooks" replaced by the book (looked up by DOI), talks written as sentences under other activities made into talks (`OTHER_TO_TALKS`). Two listed twice were left out (`DROP_TITLES`). A new line in other activities gets a capital and a full stop. |
| One format everywhere, and Experience holds posts only (6 December 2026, night) | `src/profile_format.py` (`pub_kind`, `split_experience`, `is_role`); `src/pages_v4.py` (`collect_pubs`, `build_publications`); `src/build.py` (`build_faculty_profile`, `dept_page`); `tests/check_profile_format.py`; `admin/db/015_profile_format.sql` | Every publication is gathered once (`collect_pubs`) in the one format, so the department pages and the Publications page read like the teachers' pages (no more "and co-authors" or titles in quotes). The Type column (Journal, Conference, Book or chapter) comes from the tidied entry alone, the same with the Python data or the database; "—" when an entry names no journal, conference or book. A database publication carries the volume as a fifth value: anything that reads publications takes the first four (the publish run of 6 December failed on this). An edited book never links to one of its chapters. Experience lists posts, each on its own line with its years: Assistant Professor, Associate Professor, Postdoctoral Fellow…, Head of the Department (as "Head, Department of …", department and college), Vice-Principal, Bursar and Principal (institution only). "Assistant Professor & Head, Department of Hindi, 2018–" is split into two posts with the same years; a teacher with the Head tick and no Head line gets "Head, Department of …, Present"; Vice-Principal or Bursar written only under Institutional roles moves to Experience (never in both). Offices held now come first: Principal, Vice-Principal, Bursar, Head. Roles such as IQAC Coordinator or a mentor go to Institutional roles; research visits and part-time work elsewhere to Other activities (`split_experience`, `is_role`, `is_head_post`, `office_rank`). The teachers' form offers Vice-Principal, Bursar and Head of the Department as posts (department hidden for the office posts, required for Head) and refuses a role, or two posts written as one, with a message (`isRolePost`); the admin panel says the same. `check_profile_format.py` now also reads the built pages (every publication and talk line on the teachers' and department pages, and the Publications table) and checks that the website, the form and the admin decide role or post alike. To test with the database's shape, build with `NEWMAN_DB_SNAPSHOT=<snapshot.json> ./build.sh`. |
| Photograph choice and the new banner (6 December 2026, night) | `src/assets/profile-update.js` (`photoCard`); admin `app/profile-updates.js`; `src/assets/photos/newman-banner-*.webp`; `src/build.py` header; `src/pages_profile_update.py` | A teacher with a photograph on the website chooses "My present photograph is fine" or "I will send a new photograph" (the camera and gallery buttons appear for the second); sending asks for one of them. Saved as `photo_ok: true` in the request; the admin review says "The teacher says the present photograph is fine". The header banner is the college's banner "Newman College Institutional Banner 1" (cream background with blue and red swooshes, 2172 × 724, the whole picture, untrimmed, in 460, 690 and 1024 pixel widths; 68 px high on computers, 66 px up to 1240 px wide, 62 px from 981 to 1120 px wide where the menu is also tightened, 56 px on phones; corners rounded); the old transparent banner files were removed. The long search box is no longer shown in the header (no room beside the banner): the search icon at every width. Checked: the header fits in one row at every width from 320 to 2,600 pixels. The teachers' page (profile-update.html) shows no banner, only the name "Newman College, Thodupuzha" in text, because autonomy is not awarded yet; the QR cards and the link message say the same. New teachers: the admin enters the name, the designation and the department (all three required), saves, and creates the profile link; the teacher fills in the rest. |
| Four profile changes (7 December 2026) | `src/profile_format.py` (`TALK_KINDS`, `kind_note`, `guess_kind`, `is_test_row`, `guidance_items`, `sentences`); `src/guidance_2612.py`; `src/build.py` (`build_faculty_profile`); `src/db_content.py`; `src/assets/profile-form-core.js`, `profile-update.js`; admin `app/lib.js`, `screens.js`, `preview.js`; `admin/db/016_profile_sections.sql` (`tools/make_profile_sections_sql.py`) | (1) Institutional roles (inside Newman College: committees, cells, clubs, IQAC, NSS, NCC, class teacher, coordinator or convener) and academic roles and memberships (beyond the college: university roles such as Board of Studies, examiner, question paper setter, valuation camp; academic duties for other institutions; professional bodies, editorial boards, reviewers) are told apart in the help texts of the form and the admin panel. (2) Talks have a kind of programme, chosen from a list (Conference, Seminar, Webinar, Symposium, Workshop, FDP, FIP, Refresher Course, Orientation Programme, Short-Term Course, Training programme, Summer and Winter school, Certificate course, Online course, Panel discussion, Invited lecture or talk) or typed; stored as the key; the website adds it after the event in brackets only when the event's name does not say it ("STAM 20, MA College (conference), …"); the form guesses it from the name for older entries. (3) Research supervision is stored as {guide, subject, university, centre, since, scholars: [{name, status: ongoing, submitted or awarded, mode, year}], other} and shown as points: "Research guide in …, University, since …", the research centre, then "Current research scholars (n): …", "Theses submitted (n): …", "PhDs awarded (n): …" (a note shared by every scholar is said once), then other lines; an older paragraph is shown sentence by sentence. 016 converted the twelve teachers' paragraphs. (4) NET, SET, SLET, GATE and JRF lines (`is_test_row`) are listed under Qualifying examinations, after Education; in the form they are three yes-or-no questions in a section of their own, and the lines as written ("UGC-NET, Malayalam", 2012) are kept while the answer stays yes. Drafts saved before these changes are brought up to date when reopened (`upgradeForm`). `tests/check_profile_format.py` checks that the website, the form and the admin panel agree on the kinds, the stages of a PhD, the supervision points and which lines are qualifying examinations. |
