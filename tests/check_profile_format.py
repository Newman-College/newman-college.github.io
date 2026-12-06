# -*- coding: utf-8 -*-
"""Publications and talks: one format on every profile (src/profile_format.py).
Checks that every entry reads cleanly (no doubled or stray punctuation, one full stop at the end), that the
tidying can be run again without changing anything, and that the admin panel's preview gives the same line
(admin/app/lib.js formatPub and formatTalk, when the admin panel is next to this folder)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import build                      # noqa: E402
import profile_format as PF       # noqa: E402

BAD = re.compile(r",,|\.\.(?!\.)|\s,|,\.|\.,\S|;\.|\s\.$|\?\.$|,\s*$|\s{2,}")
problems, pubs, talks = [], [], []
for slug, p in build.FPROF.items():
    for x in p.get("pubs", []):
        doi = build.PUB_DOI.get((slug, build._tkey(x[1]))) or build.DOI_BY_TITLE.get(build._tkey(x[1]))
        a = PF.normalize_pub(x, doi)
        if a is None:
            continue
        if PF.normalize_pub(a) != a:
            problems.append(f"{slug}: tidying again changes {a}")
        pubs.append(a)
    t, o = PF.split_other(p.get("other"))
    t = [PF.normalize_talk(x) for x in p.get("talks", [])] + t
    if PF.split_other(o) != ([], o):
        problems.append(f"{slug}: other activities change when tidied again")
    for x in t:
        if PF.normalize_talk(x) != x:
            problems.append(f"{slug}: tidying again changes {x}")
    talks += t
    for line in [PF.pub_text(x) for x in pubs[-len(p.get("pubs", [])):]] + [PF.talk_text(x) for x in t] + o:
        plain = line.replace("*", "")
        if BAD.search(plain) or not plain.endswith((".", "?", "!")):
            problems.append(f"{slug}: {line}")

# The admin panel's preview: the same line for every entry
lib = os.path.join(HERE, "..", "..", "newman-admin", "admin", "app", "lib.js")
if os.path.exists(lib):
    js = f"""
import * as L from {json.dumps(lib)};
import {{ readFileSync }} from 'node:fs';
const d = JSON.parse(readFileSync(0, 'utf8'));
const t = (parts) => parts.map((x) => (x.italic ? '*' + x.text + '*' : x.text)).join('');
console.log(JSON.stringify({{ pubs: d.pubs.map((p) => t(L.formatPub(p))), talks: d.talks.map((x) => t(L.formatTalk(x))) }}));
"""
    r = subprocess.run(["node", "--input-type=module", "-e", js], input=json.dumps({"pubs": pubs, "talks": talks}),
                       capture_output=True, text=True)
    if r.returncode:
        problems.append("admin preview: " + r.stderr.strip()[:300])
    else:
        got = json.loads(r.stdout)
        for a, b in zip([PF.pub_text(x) for x in pubs] + [PF.talk_text(x) for x in talks], got["pubs"] + got["talks"]):
            if a != b:
                problems.append(f"admin preview differs:\n  website: {a}\n  admin:   {b}")
    parity = "and the admin preview gives the same lines"
else:
    parity = "(admin panel not next to this folder: its preview not compared)"

if problems:
    print("Publications and talks: problems found")
    for x in problems[:40]:
        print("  " + x)
    sys.exit(1)
print(f"Publications and talks: {len(pubs)} publications and {len(talks)} talks in one format, {parity}.")
