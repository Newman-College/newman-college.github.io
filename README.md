# Newman College, Thodupuzha — website

The public website of Newman College, Thodupuzha, built as fast, plain HTML pages from a small
Python program. There is no database to maintain and nothing to update on the server except one
small PHP file for the enquiry form.

## Folders

| Folder | What it holds |
|---|---|
| `src/` | The program that builds the site, and the content (`data*.py`, `faculty_profiles.py`) |
| `src/content/notices.csv` | Notices: add a row in Excel, rebuild, upload |
| `src/assets/` | Style sheet, script, fonts, photographs, icons; `uploads/` holds the photos and PDFs taken over from the old site |
| `src/server/` | `enquiry.php` (contact form) and the sample settings file |
| `site/` | The built website. **Upload the contents of this folder** (created by the build) |
| `tests/` | Automatic checks: links, page interactions, screen sizes, accessibility, the enquiry form |
| `tools/` | Icon maker and the “To be added” report |
| `MAINTENANCE.md` | How to publish, update, test and back up the site |
| `CONTENT-TODO.md` | Every “To be added” placeholder, page by page |

## Build

```sh
pip install pillow rcssmin rjsmin        # once
./build.sh                               # builds site/ and checks every link
./build.sh zip                           # also makes dist/newman-college-website.zip for upload
./build.sh staging                       # a copy that search engines will not index
```

Requires Python 3.10 or later. The web server needs Apache (or compatible) with PHP 8 for the
enquiry form; everything else is static. See **MAINTENANCE.md** before the first upload.
