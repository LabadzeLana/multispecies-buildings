#!/usr/bin/env python3
"""Builds display-size variants of an already-generated web photograph for srcset/sizes:
<out-stem>-<w>.webp and <out-stem>-<w>.jpg for each requested width (never upscaled: a
width larger than the source is replaced by the source's own width). sRGB (colour-managed
from any embedded profile), EXIF orientation applied, all metadata stripped. JPEG q76
progressive, WebP q74 — the same qualities as the hero photographs.

The source's own full-size file is left untouched (the full-screen viewers keep zooming
into it).

Usage:
    python3 tools/make_responsive_variants.py <source.jpg> <out-stem> 800,1280,1700
"""
import io
import os
import sys

from PIL import Image, ImageCms, ImageOps

SRGB = ImageCms.createProfile("sRGB")


def make(src, stem, widths):
    im = Image.open(src)
    im.load()
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im)
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode="RGB")
    else:
        im = im.convert("RGB")
    W, H = im.size
    done = []
    for w in widths:
        w = min(w, W)
        if w in done:
            continue
        done.append(w)
        r = im if w == W else im.resize((w, round(H * w / W)), Image.LANCZOS)
        r.save(f"{stem}-{w}.jpg", "JPEG", quality=76, optimize=True, progressive=True)
        r.save(f"{stem}-{w}.webp", "WEBP", quality=74, method=6)
        print(f"{stem}-{w}", r.size, os.path.getsize(f"{stem}-{w}.jpg"), os.path.getsize(f"{stem}-{w}.webp"))
    return done


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")])
