#!/bin/sh
# Build the Newman College website into ./site
#   ./build.sh            public (production) build
#   ./build.sh staging    staging build: noindex on every page, sample entries and the notes page kept
#   ./build.sh zip        public build, checks, then dist/newman-college-website.zip ready to upload
set -e
cd "$(dirname "$0")"
if [ "$1" = "staging" ]; then export NEWMAN_STAGING=1; fi
python3 src/pages_v4.py
python3 tools/polish_site.py site
python3 tools/clean_urls.py site
python3 tools/ask_index.py site
python3 tests/check_links.py
python3 tests/check_privacy.py
python3 tests/check_profile_format.py
python3 tests/check_forms.py
python3 tools/asset_versions.py site
if [ "$1" = "staging" ]; then python3 tools/todo_report.py > CONTENT-TODO.md; fi
if [ "$1" = "zip" ]; then
  mkdir -p dist
  rm -f dist/newman-college-website.zip
  (cd site && zip -qr ../dist/newman-college-website.zip . -x '*.DS_Store')
  echo "Created dist/newman-college-website.zip"
fi
