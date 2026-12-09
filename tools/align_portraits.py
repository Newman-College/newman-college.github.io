"""Crop every faculty portrait so that heads start at the same height and are the same size on the website.

For each photograph listed in src/assets/photos/faculty/portraits.json it reads the whole photograph as supplied
(<slug>-full.jpg) and writes a new card crop (<slug>.jpg, 4:5, at most 400 x 500) in which
    - the top of the head (the hair, or a veil) is TOP of the way down the frame, the same on every card,
    - the chin is CHIN of the way down, so every head is the same height,
    - the face is centred left to right.
Nothing is added below the chin or at the sides: where the photograph does not reach far enough there (a close-up
passport photograph), the crop is made smaller instead, so the head stays on the same top line and comes out a little
larger. Only above the head, where the photograph shows the plain backdrop, may the canvas be made taller when the hair
nearly touches the top edge; that strip continues the backdrop from the photograph's own top edge, smoothed so it has
no seams. A report lists the photos that needed either, so they can be checked by eye.

Usage (from the project folder):
    python3 tools/align_portraits.py                 all portraits in portraits.json
    python3 tools/align_portraits.py "Dr. Aby Thomas"   one person
    python3 tools/align_portraits.py --add "Name" path/to/photo.jpg   add a new person (copies the photo as -full.jpg)

Needs: pip install dlib-bin pillow numpy opencv-python, and the dlib model shape_predictor_68_face_landmarks.dat
(from the face_recognition_models package on PyPI) in tools/models/ or at $DLIB_LANDMARKS.
"""
import json, os, re, shutil, sys
import numpy as np
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "src", "assets", "photos", "faculty")
CARD_W, CARD_H = 400, 500
TOP = 0.13            # the top of the head this far down the frame
CHIN = 0.61           # and the chin this far down
SHIFT = 0.05          # the face may sit this far (a share of the frame width) off centre before the crop is made smaller
LANDMARKS = os.environ.get("DLIB_LANDMARKS") or os.path.join(HERE, "models", "shape_predictor_68_face_landmarks.dat")

_det = _pred = None


def landmarks(im):
    """68 face points (x, y) of the largest face, or None."""
    global _det, _pred
    import dlib
    if _det is None:
        _det = dlib.get_frontal_face_detector()
        _pred = dlib.shape_predictor(LANDMARKS)
    scale = min(1.0, 900 / max(im.size))
    small = im.convert("RGB").resize((round(im.width * scale), round(im.height * scale))) if scale < 1 else im.convert("RGB")
    arr = np.array(small)
    for up in (1, 2):
        faces = _det(arr, up)
        faces = [f for f in faces if (f.top() + f.bottom()) / 2 < 0.6 * small.height]
        if faces:
            f = max(faces, key=lambda r: r.width() * r.height())
            sh = _pred(arr, f)
            return np.array([(p.x / scale, p.y / scale) for p in sh.parts()], dtype=float)
    return None


def _onset(rows, run):
    for y in range(len(rows) - run):
        if rows[y] > 0.12 and rows[y:y + run].min() > 0.12:
            return y
    return None


def hair_top(arr, pts):
    """The row where the head (hair, or a veil) begins. Over the middle of the head, rows are compared with the backdrop
    in two ways: with the row's own two ends (graded evenly between them, for light falling from one side) and with the
    top rows of the same columns (for light brighter behind the head, or a dark band at one edge). Either way the
    backdrop can only be mistaken for hair above the head, never inside it, so the later of the two is the top of the
    head. The photo is smoothed first so that a textured backdrop does not count."""
    import cv2
    H, W = arr.shape[:2]
    a = cv2.GaussianBlur(arr.astype(np.float32), (0, 0), max(1.0, H / 400))
    eye_y = int(((pts[36:42].mean(0) + pts[42:48].mean(0)) / 2)[1])
    jl, jr = pts[0][0], pts[16][0]
    c0, c1 = int(max(0, jl + 0.2 * (jr - jl))), int(min(W, jr - 0.2 * (jr - jl)))
    run = max(3, H // 120)
    e = max(3, W // 25)
    xs = np.arange(c0, c1, dtype=np.float32)
    xl, xr = e / 2 + 2, W - e / 2 - 2
    t = ((xs - xl) / (xr - xl))[None, :, None]
    L = np.median(a[:eye_y, 2:e], axis=1)[:, None, :]
    R = np.median(a[:eye_y, W - e:W - 2], axis=1)[:, None, :]
    by_row = (np.abs(a[:eye_y, c0:c1] - (L + (R - L) * t)).sum(axis=2) > 45).mean(axis=1)
    k = max(3, H // 80)
    ref = np.median(a[1:1 + k, c0:c1], axis=0)
    by_col = (np.abs(a[:eye_y, c0:c1] - ref).sum(axis=2) > 45).mean(axis=1)
    found = [y for y in (_onset(by_row, run), _onset(by_col, run)) if y is not None]
    return max(found) if found else None


def box_for(pts, top, W, H):
    """The 4:5 crop box (in photo pixels) with the top of the head at TOP and the chin at CHIN, the face centred; made
    smaller where it would pass the sides or the bottom of the photograph (it may pass the top: see the module notes).
    Returns the box and how much smaller it was made (1.0 = not at all)."""
    chin = pts[8]
    eyes = (pts[36:42].mean(0) + pts[42:48].mean(0)) / 2
    h0 = h = (chin[1] - top) / (CHIN - TOP)
    r = CARD_W / CARD_H
    cx = (eyes[0] + pts[27:31, 0].mean() + chin[0]) / 3     # eyes, bridge of the nose and chin
    # off centre by up to SHIFT of the width rather than cut the frame down; then smaller if still needed
    w = h * r
    cx = min(max(cx, w / 2 - SHIFT * w), W - w / 2 + SHIFT * w)
    h = min(h, (H - top) / (1 - TOP), 2 * cx / r, 2 * (W - cx) / r)
    w = h * r
    cx = min(max(cx, w / 2), W - w / 2)
    return (cx - w / 2, top - TOP * h, w, h), h0 / h


def _smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def _trim_frame(arr):
    """Remove a thin frame line (a black or white border a few pixels wide) from the edges of a photograph."""
    g = arr[..., :3].astype(np.float32).mean(-1)
    t = l = 0; b, r = g.shape
    lim_y, lim_x = max(2, g.shape[0] // 30), max(2, g.shape[1] // 30)
    while t < lim_y and abs(g[t].mean() - g[t + 3].mean()) > 35 and g[t].std() < 25: t += 1
    while g.shape[0] - b < lim_y and abs(g[b - 1].mean() - g[b - 4].mean()) > 35 and g[b - 1].std() < 25: b -= 1
    while l < lim_x and abs(g[:, l].mean() - g[:, l + 3].mean()) > 35 and g[:, l].std() < 25: l += 1
    while g.shape[1] - r < lim_x and abs(g[:, r - 1].mean() - g[:, r - 4].mean()) > 35 and g[:, r - 1].std() < 25: r -= 1
    if t or l or g.shape[0] - b or g.shape[1] - r:            # a frame was found: also drop the blurred pixels beside it
        m = 6
        t, l, b, r = t + (m if t else 0), l + (m if l else 0), b - (m if g.shape[0] - b else 0), r - (m if g.shape[1] - r else 0)
    return arr[t:b, l:r], (l, t)


def _background_model(arr, chin_y):
    """A smooth estimate of the plain background (a linear colour ramp across the photo), from the top edge and the
    side edges above the chin, keeping only pixels that look like background; and the background's grain."""
    H, W = arr.shape[:2]
    k = max(3, min(H, W) // 60)
    ys, xs = np.mgrid[0:H, 0:W]
    sel = np.zeros((H, W), bool)
    i0, i1 = max(1, k // 2), 2 * k + 1          # a band just inside the edge (the outermost pixels are often JPEG noise)
    sel[i0:i1] = True
    top_part = int(max(i1, min(H, chin_y)))
    sel[:top_part, i0:i1] = True; sel[:top_part, -i1:-i0] = True
    px = arr[sel].astype(np.float32); X = xs[sel]; Y = ys[sel]
    corners = np.concatenate([arr[i0:i1, i0:i1].reshape(-1, 3), arr[i0:i1, -i1:-i0].reshape(-1, 3)]).astype(np.float32)
    ref = np.median(corners, 0)
    keep = np.linalg.norm(px - ref, axis=1) < 45
    if keep.sum() < 50:
        return (lambda x, y: np.broadcast_to(ref, np.broadcast(x, y).shape + (3,)).astype(np.float32)), 1.5
    M = np.stack([np.ones(keep.sum()), X[keep] / W, Y[keep] / H], 1)
    coef, *_ = np.linalg.lstsq(M, px[keep], rcond=None)
    resid = px[keep] - M @ coef
    grain = float(np.clip(np.median(np.abs(resid)) * 1.2, 0.5, 4))
    def model(x, y):
        return (coef[0] + np.multiply.outer(x / W, coef[1]) + np.multiply.outer(y / H, coef[2])).astype(np.float32)
    return model, grain


def _edge_fill(arr, top, bottom, left, right, chin_y=None, h=None):
    """The photograph on a larger canvas. Around the head the new strips continue the plain background (estimated from
    the photo's own edges, with its grain, and fading in softly from the edge); below the chin they continue the
    clothes by mirroring the edge, more and more softly further out. The photograph itself is not changed."""
    import cv2
    H, W = arr.shape[:2]
    if not (top or bottom or left or right):
        return arr.copy()
    h = h or H
    chin_y = H * 0.6 if chin_y is None else chin_y
    T, B, L, R = top, bottom, left, right
    # the clothes continued by stretching the edge outward, smoothed along the edge more and more with distance
    rep = cv2.copyMakeBorder(arr, T, B, L, R, cv2.BORDER_REPLICATE).astype(np.float32)
    s = max(1.5, 0.03 * h)
    along_x = cv2.GaussianBlur(rep, (0, 0), sigmaX=s, sigmaY=0.5)        # for the strip below the photo
    along_y = cv2.GaussianBlur(rep, (0, 0), sigmaX=0.5, sigmaY=s)        # for the strips at the sides
    ys, xs = np.mgrid[-T:H + B, -L:W + R].astype(np.float32)
    dx = np.maximum(np.maximum(-xs, xs - (W - 1)), 0); dy = np.maximum(np.maximum(-ys, ys - (H - 1)), 0)
    dist = np.hypot(dx, dy)
    side = (dx > dy)[..., None]
    smooth = np.where(side, along_y, along_x)
    a_soft = _smoothstep(dist / (0.06 * h))[..., None]
    mirror = rep * (1 - a_soft) + smooth * a_soft
    # plain background, fading in from the nearest edge of the photograph
    model, grain = _background_model(arr, chin_y)
    bg = model(xs, ys)
    edge = cv2.GaussianBlur(cv2.copyMakeBorder(arr, T, B, L, R, cv2.BORDER_REPLICATE).astype(np.float32), (0, 0), max(1.5, 0.01 * h))
    a_bg = _smoothstep(dist / (0.035 * h))[..., None]
    rng = np.random.default_rng(7)
    plain = edge * (1 - a_bg) + bg * a_bg + rng.normal(0, grain, bg.shape).astype(np.float32) * a_bg
    # where the nearest edge of the photo is clothing (not background) and below the chin: continue the clothes;
    # elsewhere: plain background. Above the chin (hair, ears) always background.
    near = edge                                        # the nearest edge pixel, slightly smoothed
    body = _smoothstep((np.linalg.norm(near - bg, axis=-1) - 18) / 30)
    body = cv2.GaussianBlur(body.astype(np.float32), (0, 0), max(1.5, 0.02 * h))
    below = _smoothstep((ys - chin_y) / (0.06 * h))
    w_body = (body * below)[..., None]
    w_body[ys >= H] = np.maximum(w_body[ys >= H], 0.85)    # under the photo: clothes
    out = plain * (1 - w_body) + mirror * w_body
    out[T:T + H, L:L + W] = arr
    return np.clip(out, 0, 255).astype(np.uint8)


def edge_evenness(arr, side):
    """Standard deviation of brightness in the outer strip of the photograph on that side (low = plain background)."""
    g = arr[..., :3].mean(-1) if arr.ndim == 3 else arr
    k = max(4, min(arr.shape[:2]) // 25)
    strip = {"top": g[:k], "bottom": g[-k:], "left": g[:, :k], "right": g[:, -k:]}[side]
    return float(strip.std())


def align(name, slug, src):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    arr, (ox, oy) = _trim_frame(np.array(im))
    im = Image.fromarray(arr)
    pts = landmarks(im)
    if pts is None:
        return {"name": name, "slug": slug, "ok": False, "why": "no face found"}
    W, H = im.size
    top = hair_top(arr, pts)
    if top is None:
        return {"name": name, "slug": slug, "ok": False, "why": "the top of the head was not found"}
    (x0, y0, w, h), larger = box_for(pts, top, W, H)
    pad = {"left": 0, "top": max(0, -int(np.floor(y0))), "right": 0, "bottom": 0}
    big = _edge_fill(arr, pad["top"], pad["bottom"], pad["left"], pad["right"], chin_y=float(pts[8][1]), h=h)
    bx, by = x0 + pad["left"], y0 + pad["top"]
    crop = Image.fromarray(big).crop((round(bx), round(by), round(bx + w), round(by + h)))
    out_w = min(CARD_W, round(w))
    crop = crop.resize((out_w, round(out_w * CARD_H / CARD_W)), Image.LANCZOS)
    ext = ".jpg"
    crop.save(os.path.join(DIR, slug + ext), quality=88, optimize=True, progressive=True)
    padded = {k: round(v / h * 100, 1) for k, v in pad.items() if v > 2}
    return {"name": name, "slug": slug, "ok": True, "file": slug + ext, "size": crop.size, "source_px": (W, H),
            "padded_percent": padded, "edge_evenness": {k: round(edge_evenness(arr, k), 1) for k in padded},
            "larger": round((larger - 1) * 100), "head_top": int(top)}


def main(argv):
    reg = os.path.join(DIR, "portraits.json")
    data = json.load(open(reg, encoding="utf-8"))
    if len(argv) == 4 and argv[1] == "--add":
        name, src = argv[2], argv[3]
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^((Prof|Dr|Fr|Sr|Mr|Ms|Mrs|Capt|Maj|Rev)\.?\s+)+", "", name, flags=re.I).lower()).strip("-")
        full = os.path.join(DIR, slug + "-full.jpg")
        im = ImageOps.exif_transpose(Image.open(src))
        if im.mode in ("RGBA", "LA", "P"):        # a photo with its background removed shows on white on the site
            im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
        im.thumbnail((1400, 1400), Image.LANCZOS)
        im.convert("RGB").save(full, quality=90, optimize=True)
        data[name] = slug
        json.dump(dict(sorted(data.items())), open(reg, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        todo = {name: slug}
    elif len(argv) == 2:
        todo = {argv[1]: data[argv[1]]}
    else:
        todo = data
    report = []
    for name, slug in todo.items():
        src = os.path.join(DIR, slug + "-full.jpg")
        src = src if os.path.exists(src) else None
        r = align(name, slug, src) if src else {"name": name, "slug": slug, "ok": False, "why": "no -full photo"}
        report.append(r)
        print(("ok   " if r["ok"] else "FAIL ") + name + ("  backdrop added above the head: " + ", ".join(f"{v}%" for k, v in r["padded_percent"].items()) if r.get("padded_percent") else "")
              + (f"  close-up: head {r['larger']}% larger" if r.get("larger") else "") + ("  " + r.get("why", "") if not r["ok"] else ""))
    json.dump(report, open(os.environ.get("ALIGN_REPORT", "/tmp/align_report.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv)
