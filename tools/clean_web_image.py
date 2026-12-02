#!/usr/bin/env python3
"""Strips metadata from already-generated web JPEGs in place (never use on originals).

For each file: EXIF orientation applied to the pixels, colour-managed from its embedded ICC
profile (e.g. Display P3) to sRGB, then re-saved with no EXIF/GPS/XMP/IPTC/ICC data. Pixel
size is unchanged and the file's own JPEG quantisation tables and chroma subsampling are
reused, so the re-encode matches the original quality as closely as possible.

Usage:
    python3 tools/clean_web_image.py <file.jpg> [<file.jpg> ...]
"""
import io
import sys

from PIL import Image, ImageCms, ImageOps
from PIL.JpegImagePlugin import get_sampling

SRGB = ImageCms.createProfile("sRGB")


def clean(path):
    src = Image.open(path)
    src.load()
    qtables = src.quantization
    sampling = get_sampling(src)
    progressive = bool(src.info.get("progressive") or src.info.get("progression"))
    icc = src.info.get("icc_profile")
    im = ImageOps.exif_transpose(src)
    if icc:
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), SRGB, outputMode="RGB")
    else:
        im = im.convert("RGB")
    opts = dict(qtables=qtables, optimize=True, progressive=progressive)
    if sampling != -1:
        opts["subsampling"] = sampling
    buf = io.BytesIO()
    im.save(buf, "JPEG", **opts)
    with open(path, "wb") as f:
        f.write(buf.getvalue())
    print(path, im.size, len(buf.getvalue()))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        clean(p)
