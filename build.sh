#!/bin/sh
# Build the Newman College website into ./site
#   ./build.sh            public (production) build
#   ./build.sh staging    staging build: noindex on every page, sample entries and the notes page kept
#   ./build.sh zip        public build, checks, then dist/newman-college-website.zip ready to upload
set -e
cd "$(dirname "$0")"
if [ "$1" = "staging" ]; then export NEWMAN_STAGING=1; fi
# pypdfium2 draws the first page of a PDF attached to a notice (src/notice_thumbs.py); without it a PDF notice has no picture
python3 -c "import pypdfium2" 2>/dev/null || python3 -m pip install --quiet --disable-pip-version-check "pypdfium2==5.15.2" 2>/dev/null || echo "pypdfium2 could not be installed: PDF notices get no picture."
python3 src/pages_v4.py
python3 tools/polish_site.py site
python3 tools/clean_urls.py site
python3 tools/ask_index.py site
python3 tests/check_links.py
python3 tests/check_privacy.py
python3 tests/check_profile_format.py
python3 tests/check_forms.py
python3 tools/asset_versions.py site
python3 tools/security_tags.py site
if [ "$1" = "staging" ]; then python3 tools/todo_report.py > CONTENT-TODO.md; fi
if [ "$1" = "zip" ]; then
  mkdir -p dist
  rm -f dist/newman-college-website.zip
  (cd site && zip -qr ../dist/newman-college-website.zip . -x '*.DS_Store')
  echo "Created dist/newman-college-website.zip"
fi
