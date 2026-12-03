"""Copy the photos and documents downloaded from the old website into src/assets/uploads/, shrinking large PDFs.
Usage: python3 tools/import_assets.py <folder with uploads/ and wp-content/>
Documents that contain personal phone numbers or personal e-mail addresses are listed in WITHHELD and are not copied;
links to them are removed from the site by the build (see seo.WITHHELD)."""
import os, shutil, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from seo import WITHHELD, local_path
from PIL import Image

SRC_DIR = sys.argv[1]
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")
import hashlib, json
seen, aliases = {}, {}
report = {"duplicates": 0, "copied": 0, "withheld": 0, "pdf_before": 0, "pdf_after": 0, "bad": []}
for root, _, files in os.walk(SRC_DIR):
    for fn in files:
        full = os.path.join(root, fn)
        rel = os.path.relpath(full, SRC_DIR).replace(os.sep, "/")
        if not rel.startswith(("uploads/", "wp-content/")):
            continue
        if rel in WITHHELD:
            report["withheld"] += 1
            continue
        h = hashlib.sha256(open(full, "rb").read()).hexdigest()
        if h in seen:                     # the old site sometimes linked the same file under two names
            aliases[local_path(rel)] = local_path(seen[h]); report["duplicates"] += 1
            continue
        seen[h] = rel
        out = os.path.join(DEST, local_path(rel))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        low = fn.lower()
        if low.endswith((".jpg", ".jpeg", ".png", ".webp")):
            try:
                with Image.open(full) as im:
                    im.verify()
            except Exception as e:
                report["bad"].append((rel, str(e)))
                continue
            shutil.copyfile(full, out)
        elif low.endswith(".pdf"):
            before = os.path.getsize(full)
            report["pdf_before"] += before
            tmp = out + ".gs.pdf"
            ok = False
            if before > 400_000:
                # images resampled to 130 dpi (scanned text stays legible), JPEG quality about 75
                r = subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.5",
                                    "-dDownsampleColorImages=true", "-dDownsampleGrayImages=true", "-dDownsampleMonoImages=true",
                                    "-dColorImageDownsampleType=/Bicubic", "-dGrayImageDownsampleType=/Bicubic",
                                    "-dColorImageResolution=130", "-dGrayImageResolution=130", "-dMonoImageResolution=200",
                                    "-dColorImageDownsampleThreshold=1.1", "-dGrayImageDownsampleThreshold=1.1",
                                    "-dAutoFilterColorImages=false", "-dAutoFilterGrayImages=false", "-dColorImageFilter=/DCTEncode", "-dGrayImageFilter=/DCTEncode",
                                    "-dDetectDuplicateImages=true", f"-sOutputFile={tmp}", "-c",
                                    "<< /ColorImageDict << /QFactor 0.9 /Blend 1 /HSamples [2 1 1 2] /VSamples [2 1 1 2] >> "
                                    "/GrayImageDict << /QFactor 0.9 /Blend 1 /HSamples [2 1 1 2] /VSamples [2 1 1 2] >> >> setdistillerparams",
                                    "-f", full], capture_output=True, timeout=900)
                if r.returncode == 0 and os.path.isfile(tmp):
                    n1 = subprocess.run(["qpdf", "--show-npages", full], capture_output=True, text=True).stdout.strip()
                    n2 = subprocess.run(["qpdf", "--show-npages", tmp], capture_output=True, text=True).stdout.strip()
                    ok = n1 == n2 and os.path.getsize(tmp) < before * 0.85
            if ok:
                os.replace(tmp, out)
            else:
                if os.path.isfile(tmp):
                    os.remove(tmp)
                shutil.copyfile(full, out)
            report["pdf_after"] += os.path.getsize(out)
        else:
            shutil.copyfile(full, out)
        report["copied"] += 1
with open(os.path.join(DEST, "assets", "uploads", "aliases.json"), "w") as f:
    json.dump(aliases, f, indent=1, sort_keys=True)
print({k: (round(v / 1e6, 1) if k.startswith("pdf") else v) for k, v in report.items()})
