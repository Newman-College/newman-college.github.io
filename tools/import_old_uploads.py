"""Keep the old website's documents at their old addresses, so that links to them keep working after the switch.

NAAC, NIRF and university documents link to files such as
    https://newmancollege.ac.in/wp-content/uploads/2023/09/AQAR-2021-22.pdf
This copies the documents from the old site's backup into src/legacy/wp-content/uploads/... ; the build puts them in the
site at the same addresses (pages_legal.legacy_files).

    python3 tools/import_old_uploads.py /path/to/extracted/backup            documents only (PDF, Word, Excel, PowerPoint)
    python3 tools/import_old_uploads.py /path/to/extracted/backup --images   originals of photographs as well

Left out on purpose:
  - Handbooks and calendars: the old copies carry personal phone numbers; the cleaned copies are already on the site
    (assets/uploads/calendars/). Any other file named in SKIP_NAMES below.
  - The smaller copies WordPress made of each photograph (name-300x200.jpg); program files of any kind.
  - Files over 50 MB (GitHub refuses files over 100 MB).
At the end it reports how much was copied and the size the published site will have: GitHub Pages publishes at most
1 GB. Look through the list it prints before publishing: documents with personal details must not go back online.
"""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, "..", "src", "legacy", "wp-content", "uploads")
SITE = os.path.join(HERE, "..", "site")
DOCS = {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".ods", ".odp"}
IMAGES = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
SKIP_NAMES = re.compile(r"handbook|calendar|hand[-_ ]?book", re.I)
RESIZED = re.compile(r"-\d{2,4}x\d{2,4}(?=\.\w+$)")
MAX_BYTES = 50 * 1024 * 1024


def find_uploads(root):
    for dp, dn, fns in os.walk(root):
        if os.path.basename(dp) == "uploads" and os.path.basename(os.path.dirname(dp)) == "wp-content":
            return dp
    return None


def size_of(path):
    return sum(os.path.getsize(os.path.join(dp, f)) for dp, dn, fns in os.walk(path) for f in fns) if os.path.isdir(path) else 0


def main(argv):
    if len(argv) < 2 or argv[1].startswith("-"):
        sys.exit(__doc__)
    images = "--images" in argv
    src = find_uploads(argv[1])
    if not src:
        sys.exit("No wp-content/uploads folder found in " + argv[1] + ". Extract the backup first, then give its folder.")
    want = DOCS | (IMAGES if images else set())
    copied, skipped = [], {"personal details (handbook, calendar)": [], "smaller copies of photographs": [], "too large": [], "other kinds of file": []}
    for dp, dn, fns in os.walk(src):
        for fn in sorted(fns):
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, src)
            ext = os.path.splitext(fn)[1].lower()
            if ext not in want:
                if ext not in IMAGES:
                    skipped["other kinds of file"].append(rel)
                continue
            if SKIP_NAMES.search(fn):
                skipped["personal details (handbook, calendar)"].append(rel); continue
            if ext in IMAGES and RESIZED.search(fn):
                skipped["smaller copies of photographs"].append(rel); continue
            if os.path.getsize(path) > MAX_BYTES:
                skipped["too large"].append(rel); continue
            out = os.path.join(DEST, rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copy2(path, out)
            copied.append((rel, os.path.getsize(path)))
    mb = lambda b: f"{b / 1048576:.1f} MB"
    print(f"Copied {len(copied)} files ({mb(sum(b for r, b in copied))}) to src/legacy/wp-content/uploads/.")
    for why, files in skipped.items():
        if files:
            print(f"Left out, {why}: {len(files)}" + (": " + ", ".join(files[:8]) + (" …" if len(files) > 8 else "") if why != "smaller copies of photographs" else ""))
    total = size_of(SITE) + size_of(os.path.join(HERE, "..", "src", "legacy"))
    print(f"The published site will be about {mb(total)} (GitHub Pages publishes at most 1,024 MB).")
    if total > 900 * 1048576:
        print("Too close to the limit: run again without --images, or leave out the largest files.")
    print("Check the list of copied files (src/legacy/) for documents with personal details before publishing.")


if __name__ == "__main__":
    main(sys.argv)
