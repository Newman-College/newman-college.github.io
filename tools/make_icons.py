"""Make the favicon, app icons and the social-media preview image (1200 x 630) from the college emblem.
Run once after changing the emblem or the photo:  python3 tools/make_icons.py
Needs Pillow and fontTools (pip install pillow fonttools brotli)."""
import io, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "src", "assets")
ICONS = os.path.join(A, "icons")
os.makedirs(ICONS, exist_ok=True)


def woff2_font(name, size, weight=None):
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(A, "fonts", name))
    if weight and "fvar" in f:
        from fontTools.varLib import instancer
        f = instancer.instantiateVariableFont(f, {"wght": weight})
    f.flavor = None
    buf = io.BytesIO(); f.save(buf); buf.seek(0)
    return ImageFont.truetype(buf, size)


# ---- emblem: left part of the header banner, transparent background
# The college's own 180 px emblem (opaque, on white). White margins are trimmed and made transparent.
from PIL import ImageChops
apple = Image.open(os.path.join(A, "photos", "apple-touch-icon.png")).convert("RGB")
diff = ImageChops.difference(apple, Image.new("RGB", apple.size, (255, 255, 255)))
apple = apple.crop(diff.point(lambda v: 255 if v > 18 else 0).getbbox())
emb = apple.convert("RGBA")
px = emb.load()
for y in range(emb.height):          # flood the white surround (not the white inside the emblem) to transparent
    for x in (0, emb.width - 1):
        pass
from PIL import ImageDraw as _D
for seed in ((0, 0), (emb.width - 1, 0), (0, emb.height - 1), (emb.width - 1, emb.height - 1)):
    if px[seed][:3] == (255, 255, 255) or sum(px[seed][:3]) > 735:
        _D.floodfill(emb, seed, (255, 255, 255, 0), thresh=40)


def square(img, size, pad, bg=(255, 255, 255, 255), radius=0):
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    plate = Image.new("RGBA", (size, size), bg)
    if radius:
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius, fill=255)
        canvas.paste(plate, (0, 0), mask)
    else:
        canvas = plate
    inner = size - 2 * pad
    im = img.copy(); im.thumbnail((inner, inner), Image.LANCZOS)
    canvas.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    return canvas


for s in (192, 512):
    square(emb, s, int(s * .08), radius=int(s * .18)).save(os.path.join(ICONS, f"icon-{s}.png"), optimize=True)
square(emb, 512, 82).save(os.path.join(ICONS, "icon-512-maskable.png"), optimize=True)
square(emb, 180, 12).convert("RGB").save(os.path.join(ICONS, "apple-touch-icon.png"), optimize=True)
fav = square(emb, 256, 10, radius=40)
fav.save(os.path.join(ICONS, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
# SVG wrapper so modern browsers get a crisp icon in tabs
import base64
b = io.BytesIO(); square(emb, 128, 6, radius=22).save(b, "PNG", optimize=True)
with open(os.path.join(ICONS, "icon.svg"), "w") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 128 128"><image width="128" height="128" xlink:href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>')

# ---- social preview: photo of the main gate with the college name
W, H = 1200, 630
photo = Image.open(os.path.join(A, "photos", "front-gate.jpg")).convert("RGB")
r = max(W / photo.width, H / photo.height)
photo = photo.resize((int(photo.width * r) + 1, int(photo.height * r) + 1), Image.LANCZOS)
top = int((photo.height - H) * .58)
og = photo.crop(((photo.width - W) // 2, top, (photo.width - W) // 2 + W, top + H)).convert("RGBA")
shade = Image.new("RGBA", (W, H))
d = ImageDraw.Draw(shade)
for x in range(W):
    a = int(225 * max(0.0, 1 - x / (W * .78)) + 30)
    d.line([(x, 0), (x, H)], fill=(10, 16, 46, min(a, 235)))
og.alpha_composite(shade)
d = ImageDraw.Draw(og)
gold = (233, 185, 73, 255)
for i, (w_, off, col) in enumerate(((5, 0, gold), (2, 15, (248, 222, 147, 255)), (1, 27, (201, 149, 47, 255)))):
    x0 = 1100 + off
    d.polygon([(x0, 0), (x0 + w_, 0), (x0 + w_ - 230, H), (x0 - 230, H)], fill=col)
e2 = emb.copy(); e2.thumbnail((150, 150), Image.LANCZOS)
og.alpha_composite(e2, (72, 74))
serif = woff2_font("newsreader-latin-wght-normal.woff2", 76, 600)
serif_i = woff2_font("newsreader-latin-wght-italic.woff2", 36, 500)
sans = woff2_font("figtree-latin-wght-normal.woff2", 27, 600)
d.text((72, 262), "Newman College", font=serif, fill=(255, 255, 255, 255))
d.text((72, 344), "Thodupuzha", font=serif, fill=(255, 255, 255, 255))
d.text((74, 446), "Lead, Kindly Light", font=serif_i, fill=(248, 222, 147, 255))
d.text((74, 516), "NAAC A++  ·  Since 1964  ·  Idukki, Kerala", font=sans, fill=(220, 229, 250, 255))
og.convert("RGB").save(os.path.join(A, "og-image.jpg"), quality=86, optimize=True, progressive=True)
print("icons and og-image written")
