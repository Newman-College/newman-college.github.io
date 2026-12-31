"""Small pictures of the posters, brochures and PDFs attached to notices (college, 31 December 2026).

Each notice from the admin whose first attached file is a photograph or a PDF gets two pictures of it:
  s  a small one for the moving notice board on the home page (at most 176 x 128 pixels, shown at half that size);
  m  a larger one for the notice's own page (at most 720 x 960 pixels).
The whole poster is kept (nothing is cut off), and the pictures are WebP files of a few kilobytes.

A picture is made only once: later builds copy it from the website already published (../website/assets/thumbs,
next to the builder in the publishing job), or from NEWMAN_THUMB_CACHE. A replaced file has a new address in storage,
so it gets new pictures. PDFs need the pypdfium2 package; build.sh installs it. Without it, or when a file cannot be
read, the notice simply has no picture and the build goes on.

For trying it on a computer without the internet, NEWMAN_THUMB_LOCAL can name a folder that holds the files under
their storage paths (notice/2026/x.pdf)."""
import hashlib
import io
import os
import shutil
import urllib.request

OUT = os.path.join("assets", "thumbs")
SIZES = {"s": (176, 128), "m": (720, 960)}
MAX_BYTES = 26214400            # the admin's limit for a file: 25 MB
_KIND = {"pdf": "pdf", "jpg": "image", "jpeg": "image", "png": "image", "webp": "image"}


def _name(path, size):
    return f"{hashlib.sha1(path.encode('utf-8')).hexdigest()[:16]}-{size}.webp"


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # the builder's folder


def _caches():
    dirs = [os.environ.get("NEWMAN_THUMB_CACHE", ""), os.path.join(ROOT, "..", "website", OUT)]
    return [d for d in dirs if d and os.path.isdir(d)]


def _fetch(url, path):
    local = os.environ.get("NEWMAN_THUMB_LOCAL")
    if local:
        with open(os.path.join(local, path), "rb") as f:
            return f.read()
    req = urllib.request.Request(url, headers={"User-Agent": "Newman website builder"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("file too large")
    return data


def _picture(data, kind):
    """The first page of a PDF, or the photograph, as an RGB image on white."""
    from PIL import Image
    if kind == "pdf":
        import pypdfium2 as pdfium
        pdf = pdfium.PdfDocument(data)
        page = pdf[0]
        w, h = page.get_size()
        scale = max(0.5, min(4.0, 1400 / max(w, h)))      # about 1400 pixels on the longer side
        im = page.render(scale=scale).to_pil()
        page.close(); pdf.close()
    else:
        im = Image.open(io.BytesIO(data))
        im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        im = bg
    elif im.mode != "RGB":
        im = im.convert("RGB")
    return im


def _save(im, size, dest):
    from PIL import Image
    w, h = SIZES[size]
    t = im.copy()
    t.thumbnail((w, h), Image.LANCZOS)
    t.save(dest, "WEBP", quality=80 if size == "s" else 78, method=6)


def _dims(fn):
    from PIL import Image
    with Image.open(fn) as im:
        return im.size


def make(site_dir, files, log=print):
    """files: {key: (storage path, public address)}. Returns {key: {"s": (src, w, h), "m": (src, w, h)}} for the
    files that could be pictured; srcs are relative to the site's root."""
    out_dir = os.path.join(site_dir, OUT)
    os.makedirs(out_dir, exist_ok=True)
    caches = _caches()
    result, made, copied, failed = {}, 0, 0, []
    for key, (path, url) in files.items():
        kind = _KIND.get(path.rsplit(".", 1)[-1].lower())
        if not kind:
            continue
        names = {s: _name(path, s) for s in SIZES}
        todo = []
        for s, n in names.items():
            dest = os.path.join(out_dir, n)
            if os.path.isfile(dest):
                continue
            src = next((os.path.join(c, n) for c in caches if os.path.isfile(os.path.join(c, n))), None)
            if src:
                shutil.copyfile(src, dest)
                copied += 1
            else:
                todo.append(s)
        if todo:
            try:
                im = _picture(_fetch(url, path), kind)
                for s in todo:
                    _save(im, s, os.path.join(out_dir, names[s]))
                made += 1
            except Exception as err:          # no picture for this notice; the build goes on
                failed.append(f"{path} ({type(err).__name__})")
                continue
        result[key] = {s: (f"{OUT}/{n}".replace(os.sep, "/"),) + _dims(os.path.join(out_dir, n)) for s, n in names.items()}
    log(f"notice pictures: {len(result)} notices ({made} new, {copied} copied from the last build)"
        + (f"; could not read {len(failed)}: {', '.join(failed[:5])}" if failed else ""))
    return result
