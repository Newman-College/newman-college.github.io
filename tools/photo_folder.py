"""Collects the photographs of every teacher and of the college management into one folder, each file named with the
person's official name as it appears on the website, and zips it.

Run after a build (from the project folder):
    python3 tools/photo_folder.py            ->  dist/newman-college-photos.zip

Inside the zip:
    Management/<name>.jpg                       Patron, Manager, Secretary, Principal, Vice-Principals and Bursar
    Faculty/<department>/<name>.jpg             the whole photograph, as supplied
    Website crops (4x5)/...                     the same people, cropped head-and-shoulders as on the site's cards
    Photo list.csv                              name, role, department, file, size, source, and which photos are too small
"""
import csv, html, io, os, re, sys, zipfile
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "dist", "newman-college-photos.zip")
TOP = "Newman College photos"
# photographs still taken from the old college website (low resolution); new ones are being collected
OLD_SITE = "assets/uploads/"


def safe(name):
    """A file or folder name that works on Windows, Mac and Linux, keeping the official name as written."""
    n = re.sub(r'[\\/:*?"<>|]', "-", html.unescape(name)).strip()
    return n.rstrip(" ")


def as_jpeg(path):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    b = io.BytesIO()
    im.save(b, "JPEG", quality=92, optimize=True, progressive=True)
    return b.getvalue(), im.size


def local(src):
    src = re.sub(r"^(\.\./)+", "", html.unescape(src))
    p = os.path.join(SITE, src)
    return p if os.path.isfile(p) else None


people = []      # (group, folder, name, role, full, crop)
missing = []     # (group, folder, name, role)

# Management, from the Administration page
s = open(os.path.join(SITE, "administration.html"), encoding="utf-8").read()
for card in re.findall(r'<article class="person[^"]*">(.*?)</article>', s, re.S):
    m = re.search(r'data-full="([^"]+)" data-small="([^"]+)"', card)
    h3 = re.search(r"<h3>(.*?)</h3>", card)
    d = re.search(r'<div class="d">(.*?)</div>', card)
    if not h3:
        continue
    name, role = html.unescape(h3.group(1)), html.unescape(d.group(1)) if d else ""
    if m:
        people.append(("Management", "", name, role, m.group(1), m.group(2)))
    else:
        missing.append(("Management", "", name, role))

# Faculty, from each profile page
for fn in sorted(os.listdir(os.path.join(SITE, "faculty"))):
    if not fn.endswith(".html"):
        continue
    s = open(os.path.join(SITE, "faculty", fn), encoding="utf-8").read()
    h1 = re.search(r'<h1>(.*?)</h1>', s)
    dept = re.search(r'departments/[a-z-]+\.html#faculty">(.*?)</a>', s)
    role = re.search(r'<p class="role">(.*?)<br>', s)
    if not (h1 and dept):
        continue
    name, dname = html.unescape(h1.group(1)), html.unescape(dept.group(1))
    desig = html.unescape(role.group(1)) if role else ""
    head = s[s.find('<div class="prof-head">'):s.find("</h1>")]
    m = re.search(r'data-full="([^"]+)" data-small="([^"]+)"', head)
    if m:
        people.append(("Faculty", dname, name, desig, m.group(1), m.group(2)))
    else:
        missing.append(("Faculty", dname, name, desig))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
rows, seen = [], set()
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for group, folder, name, role, full, small in people:
        sub = group + ("/" + safe(folder) if folder else "")
        fname = safe(name) + ".jpg"
        key = (sub, fname)
        if key in seen:
            continue
        seen.add(key)
        fp, cp = local(full), local(small)
        if not fp:
            missing.append((group, folder, name, role))
            continue
        data, size = as_jpeg(fp)
        z.writestr(f"{TOP}/{sub}/{fname}", data)
        if cp:
            z.writestr(f"{TOP}/Website crops (4x5)/{sub}/{fname}", as_jpeg(cp)[0])
        note = "Old photo from the current college website" if OLD_SITE in full else "Photo supplied for the new website"
        small_ = "Yes, please send a larger photo" if max(size) < 600 else ""
        rows.append([group, folder, name, role, f"{sub}/{fname}", f"{size[0]} x {size[1]}", note, small_])
    for group, folder, name, role in missing:
        rows.append([group, folder, name, role, "", "", "No photo yet", ""])
    b = io.StringIO()
    w = csv.writer(b)
    w.writerow(["Group", "Department", "Official name", "Role", "File", "Size (pixels)", "Source", "Low resolution"])
    for r in sorted(rows, key=lambda r: (r[0] != "Management", r[1], r[2])):
        w.writerow(r)
    z.writestr(f"{TOP}/Photo list.csv", "﻿" + b.getvalue())

n_new = sum(1 for r in rows if r[6].startswith("Photo supplied"))
n_old = sum(1 for r in rows if r[6].startswith("Old"))
n_none = sum(1 for r in rows if r[6] == "No photo yet")
print(f"Created {os.path.relpath(OUT, ROOT)}: {n_new + n_old} photos ({n_new} new, {n_old} old website photos); {n_none} people without a photo.")
for r in rows:
    if not r[6].startswith("Photo supplied") or r[7]:
        print(f"   {r[6]}{'; low resolution ' + r[5] if r[7] else ''}: {r[2]} ({r[1] or r[0]})")
