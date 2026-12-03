"""Last build step: removes working notes that should not appear on the public site.
Content gaps are tracked in CONTENT-TODO.md instead."""
import glob, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else "site"
SUBS = [
    (r"Modelled on Nirmala College \(Autonomous\), Muvattupuzha\.\s*", ""),
    (r"\s*Intake for each programme is to be added\.?", ""),
    (r"\s*Seats in each programme are to be added\.?", ""),
    (r"\s*The full text of this announcement is to be added\.?", ""),
    (r"To be added after each meeting:[^<]*", ""),
    (r"\[To be added: period set with the hosting provider\]", "a limited period"),
    (r"\s*\[To be added: college to confirm this period\]", ""),
    (r"\[To be added: name and designation\],?\s*", ""),
    (r"\[To be added: place of jurisdiction\]", "Thodupuzha"),
    (r"To be added:[^<]*", ""),
    (r"\s*Amounts to be added\.?", ""),
    (r"\s*Dates to be added when the calendar is approved\.?", ""),
    (r">\s*(To be added|To be fixed|Title to be added)\s*<", ">—<"),
    (r"— Title to be added", "—"),
]
n = 0
for p in glob.glob(f"{root}/**/*.html", recursive=True):
    s = open(p, encoding="utf-8").read(); t = s
    for a, b in SUBS:
        t = re.sub(a, b, t)
    if t != s:
        open(p, "w", encoding="utf-8").write(t); n += 1
print(f"Polished {n} pages.")
