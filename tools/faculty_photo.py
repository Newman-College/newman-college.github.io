"""Add faculty photographs to the site, framed alike, without editing the photographs themselves.

For each photograph it writes two files to src/assets/photos/faculty/:
    <slug>.jpg       a head-and-shoulders crop in the 4:5 shape of the photo frames on the site (at most 400 x 500)
    <slug>-full.jpg  the whole photograph as supplied (at most 1400 px on the long side), shown when someone clicks the photo
and records the name in src/assets/photos/faculty/portraits.json, which the build reads. The background, colours and
sharpness are left exactly as in the photograph supplied.

Usage (from the project folder):
    python3 tools/faculty_photo.py "Dr. Aby Thomas" path/to/photo.jpg      one person
    python3 tools/faculty_photo.py --batch list.csv                        many: a CSV with columns  name,file

Write the name exactly as on the website (for example "Dr. Aby Thomas"), then run ./build.sh.
Needs: pip install opencv-python pillow   (face finding uses tools/models/haarcascade_frontalface_default.xml)
If the face is not found, or the crop looks wrong, crop the photo by hand to a 4:5 head-and-shoulders shape and save it
as src/assets/photos/faculty/<slug>.jpg.
"""
import csv, json, os, re, sys
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "assets", "photos", "faculty")
CASCADE = os.path.join(HERE, "models", "haarcascade_frontalface_default.xml")
CARD = (400, 500)
FULL_MAX = 1400


def slugify(name):
    n = re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Capt|Captain|Maj|Major|Rev)\.?\s+)+", "", name.strip(), flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def find_face(im):
    """(x, y, w, h) of the most confident face in the upper part of the photograph, or None."""
    import cv2, numpy as np
    casc = cv2.CascadeClassifier(CASCADE)
    grey = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    for g in (grey, cv2.equalizeHist(grey)):      # plain first; evened-out contrast only if that finds nothing
        fs, _, w8 = casc.detectMultiScale3(g, 1.05, 5, minSize=(max(24, im.width // 30),) * 2, outputRejectLevels=True)
        cands = [(float(np.ravel(w)[0]), tuple(int(v) for v in f)) for f, w in zip(fs, w8)] if len(fs) else []
        cands = [c for c in cands if c[1][1] + c[1][3] / 2 < 0.55 * im.height]
        if cands:
            return max(cands)[1]
    return None


HAIR_LINE = 0.12     # the top of the hair sits 12% down from the top of every card
FACE_SHARE = 0.42    # and the face takes the same share of the card's height


def hair_top(im, face):
    """The first row, above the face, where the hair begins (the background is plain)."""
    import numpy as np
    a = np.asarray(im).astype(int)
    fx, fy, fw, fh = face
    bg = np.median(a[:max(6, a.shape[0] // 30), :].reshape(-1, 3), axis=0)
    band = a[:fy + fh // 2, int(fx):int(fx + fw)]
    frac = (np.abs(band - bg).sum(axis=2) > 90).mean(axis=1)
    for y in range(len(frac) - 8):
        if frac[y] > 0.05 and frac[y:y + 8].min() > 0.05:
            return y
    return None


def card_box(W, H, face, top=None):
    """A 4:5 head-and-shoulders box inside the photograph: hair at HAIR_LINE, face FACE_SHARE of the height."""
    ratio = CARD[0] / CARD[1]
    if face and top is not None:
        fx, fy, fw, fh = face
        cx = fx + fw / 2
        h = min(fh / FACE_SHARE, (H - top) / (1 - HAIR_LINE), top / HAIR_LINE if top > 0 else H, W / ratio)
        w = h * ratio
        x0 = min(max(cx - w / 2, 0), W - w)
        y0 = top - HAIR_LINE * h
        return int(round(x0)), int(round(y0)), int(round(x0 + w)), int(round(y0 + h))
    if face:
        fx, fy, fw, fh = face
        cx = fx + fw / 2
        h = fh / 0.30
        y0 = fy - 0.73 * fh                       # about a tenth of the frame above the hair
    else:                                         # no face found: the top centre of the photo
        cx, h = W / 2, min(H, W / ratio) * 0.6
        y0 = H * 0.03
    if max(W, H) <= 520:                          # a small photo: keep as much of it as possible
        h = 10 ** 6
    w = h * ratio
    if h > H: h = H; w = h * ratio
    if w > W: w = W; h = w / ratio
    x0 = min(max(cx - w / 2, 0), W - w)
    y0 = min(max(y0, 0), H - h)
    return int(round(x0)), int(round(y0)), int(round(x0 + w)), int(round(y0 + h))


def process(name, path, out_dir=OUT, slug=None):
    slug = slug or slugify(name)
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    face = find_face(im)
    if not face:
        print(f"   {name}: no face found, cropped from the top centre; check it")
    card = im.crop(card_box(im.width, im.height, face, hair_top(im, face) if face else None))
    if card.width > CARD[0]:
        card = card.resize(CARD, Image.LANCZOS)
    os.makedirs(out_dir, exist_ok=True)
    card.save(os.path.join(out_dir, slug + ".jpg"), quality=88, optimize=True, progressive=True)
    full = im.copy()
    full.thumbnail((FULL_MAX, FULL_MAX), Image.LANCZOS)
    full.save(os.path.join(out_dir, slug + "-full.jpg"), quality=88, optimize=True, progressive=True)
    reg = os.path.join(out_dir, "portraits.json")
    data = json.load(open(reg, encoding="utf-8")) if os.path.exists(reg) else {}
    data[name] = slug
    json.dump(dict(sorted(data.items())), open(reg, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"ok  {name}  ->  assets/photos/faculty/{slug}.jpg  ({card.width}x{card.height})")
    return slug


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--batch":
        base = os.path.dirname(os.path.abspath(sys.argv[2]))
        for row in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")):
            p = row["file"] if os.path.isabs(row["file"]) else os.path.join(base, row["file"])
            try:
                process(row["name"].strip(), p, slug=(row.get("slug") or "").strip() or None)
            except Exception as ex:
                print("FAILED", row["name"], ex)
    elif len(sys.argv) == 3:
        process(sys.argv[1], sys.argv[2])
    else:
        print(__doc__)
