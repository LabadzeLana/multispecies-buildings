#!/usr/bin/env python3
"""Builds the web copy of the cover's pull-back photograph (#cover .cv-b, PULLBACK_SRC in
index.html) from the original camera file, which is only read, never modified.

Native size (no resize: the cover zooms in up to 2.6x, so every pixel is used; never
upscaled), EXIF orientation applied, colour-managed from the source's Display P3 profile to
sRGB, all metadata stripped. Writes <out>.jpg (quality 80, progressive) and <out>.webp
(quality 30: the photo is very grainy, and q30 keeps the leaf and wall texture sharp at the 2.6x zoom while
halving the file; ~1 MB would need q15, which visibly flattens it).

Usage:
    python3 tools/make_cover_photo.py "2022-07-06 13.29.46-1.jpg" media/cover-doorway-pullback
"""
import io
import os
import sys

from PIL import Image, ImageCms, ImageOps

SRGB = ImageCms.createProfile("sRGB")


def make(src, out):
    im = Image.open(src)
    im.load()
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im)
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode="RGB")
    else:
        im = im.convert("RGB")
    im.save(out + ".jpg", "JPEG", quality=80, optimize=True, progressive=True)
    im.save(out + ".webp", "WEBP", quality=30, method=6)
    for ext in (".jpg", ".webp"):
        print(out + ext, im.size, os.path.getsize(out + ext))


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
