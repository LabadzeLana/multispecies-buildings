#!/usr/bin/env python3
"""tools/make_hero_photo.py — builds the hero photographs of the Inhabitants, Senses and
Index pages (the full-screen .hero-container background in index.html, see heroPhoto()).

Reads each source from the root building/ folder (never modified, never committed) and writes
media/<base>-<width>.{webp,jpg}: uncropped (the hero crops with background-size:cover and its
own background-position), never upscaled, colour-managed to sRGB, all metadata stripped.

Run: python3 tools/make_hero_photo.py
"""
import io
import os
from PIL import Image, ImageCms, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(ROOT, "media")
SRGB = ImageCms.createProfile("sRGB")
WIDTHS = [1600, 2560]   # a source narrower than a width gets one output at its own width instead

JOBS = [
    ("Inhabitants.jpeg", "hero-inhabitants-cat-window"),
    ("senses.jpg", "hero-senses-tower-blocks"),
    ("index.jpeg", "hero-index-pergola-facade"),
]


def main():
    for src, base in JOBS:
        im = Image.open(os.path.join(ROOT, "building", src))
        im.load()
        im = ImageOps.exif_transpose(im)
        icc = im.info.get("icc_profile")
        if icc:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode="RGB")
        else:
            im = im.convert("RGB")
        w, h = im.size
        for width in sorted({min(x, w) for x in WIDTHS}):
            out = im if width == w else im.resize((width, round(h * width / w)), Image.LANCZOS)
            clean = Image.new("RGB", out.size)
            clean.paste(out)  # fresh image: no EXIF/GPS/ICC carried over
            for ext, kw in ((".webp", dict(format="WEBP", quality=74, method=6)),
                            (".jpg", dict(format="JPEG", quality=76, optimize=True, progressive=True))):
                path = os.path.join(OUT_DIR, f"{base}-{width}{ext}")
                clean.save(path, **kw)
                print(f"{os.path.basename(path):44s} {clean.size[0]}x{clean.size[1]} {os.path.getsize(path) / 1024:7.1f} KB")


if __name__ == "__main__":
    main()
