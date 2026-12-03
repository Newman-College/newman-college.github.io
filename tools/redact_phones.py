"""Remove mobile phone numbers and personal e-mail addresses from a PDF before it is put on the website.

    python3 tools/redact_phones.py input.pdf output.pdf

Mobile numbers (10 digits starting 6–9, with or without +91), landline numbers with an STD code (for example the home
numbers of retired teachers) and international numbers are covered with white boxes and their text is deleted, not just
hidden. The college's own numbers, taken from the contact page of the same PDF (the page that gives 04862-222686), are
kept. E-mail addresses are removed unless they end in newmancollege.ac.in or are the college's own Gmail address.
Needs: pip install pymupdf
After running, the script checks the output again and reports anything it could not remove (for example a number that
is part of a picture), so look at those pages by hand.
"""
import re, sys
import pymupdf

MOBILE = re.compile(r"^(?:\+?91)?[6-9]\d{9}$")
LANDLINE = re.compile(r"^0\d{9,11}$")
INTL = re.compile(r"^00\d{9,13}$")
ALWAYS_KEEP = {"04862222686"}
KEEP_MAIL = ("newmancollege.ac.in", "newmancollegethodupuzha@gmail.com")
CHECK = re.compile(r"(?<![\d/])(?:(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}|0\d{2,4}[\s-]*\d{6,8}|00\d{9,13})(?![\d/])")

def official_numbers(doc):
    keep = set(ALWAYS_KEEP)
    for page in list(doc)[:8]:
        t = page.get_text()
        if "222686" in re.sub(r"\D", "", t):
            for m in re.findall(r"0\d{2,4}[\s-]*\d{6,8}", t): keep.add(re.sub(r"\D", "", m))
    return keep

def is_phone(digits, keep):
    if digits in keep: return False
    return bool(MOBILE.match(digits) or LANDLINE.match(digits) or INTL.match(digits))

def redact(src, dst):
    doc = pymupdf.open(src)
    keep = official_numbers(doc)
    hits = 0
    for page in doc:
        words = page.get_text("words")
        lines = {}
        for w in words:
            lines.setdefault((w[5], w[6]), []).append(w)
        for ws in lines.values():
            ws.sort(key=lambda w: w[7])
            i = 0
            while i < len(ws):
                tok = ws[i][4]
                if "@" in tok:
                    t = tok.strip(".,;:()<>").lower()
                    if not any(t.endswith(k) or t == k for k in KEEP_MAIL):
                        page.add_redact_annot(pymupdf.Rect(ws[i][:4]), fill=(1, 1, 1)); hits += 1
                    i += 1; continue
                # join up to four neighbouring number tokens, e.g. "94953 83191" or "+91 94953-83191"
                done = False
                for j in range(min(len(ws), i + 4), i, -1):
                    seg = ws[i:j]
                    if not all(re.fullmatch(r"[+\d()\-–,;/]+", s[4]) for s in seg): continue
                    joined = "".join(s[4] for s in seg)
                    parts = [re.sub(r"\D", "", x) for x in re.split(r"[,;/]", joined)]
                    if any(is_phone(p, keep) for p in parts if p):
                        r = pymupdf.Rect(seg[0][:4])
                        for s in seg[1:]: r |= pymupdf.Rect(s[:4])
                        page.add_redact_annot(r, fill=(1, 1, 1)); hits += 1
                        i = j; done = True; break
                if not done: i += 1
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    doc.save(dst, garbage=4, deflate=True, clean=True)
    left = []
    keep = keep
    for n, page in enumerate(pymupdf.open(dst), 1):
        t = page.get_text()
        for m in CHECK.findall(t):
            if re.sub(r"\D", "", m) not in keep: left.append((n, m))
        for m in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
            if not any(m.lower().endswith(k) or m.lower() == k for k in KEEP_MAIL): left.append((n, m))
    return hits, left, keep

if __name__ == "__main__":
    h, left, keep = redact(sys.argv[1], sys.argv[2])
    print(f"removed {h}; kept the college's numbers {sorted(keep)}; left: {left[:20]}{' …' if len(left) > 20 else ''}")
