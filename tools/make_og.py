# make_og.py - v4.3.0 - 2026-12-18
# Makes the five OG and Twitter images: 1200x630 JPG (centre crop, Lanczos) from the 1600 px WebP of each stock photo.
# Run from the repo root: python tools/make_og.py  (needs Pillow). Output: images/stock-hd/og/
import os
from PIL import Image

SRC = "images/stock-hd"
OUT = os.path.join(SRC, "og")
SLUGS = ["og-home", "og-crm", "webdesign-hero", "social-hero", "contact-postcard"]
W, H = 1200, 630

os.makedirs(OUT, exist_ok=True)
for slug in SLUGS:
    im = Image.open(os.path.join(SRC, slug + "-1600.webp")).convert("RGB")
    w, h = im.size
    crop_h = round(w * H / W)                 # keep the full width, crop the height to 1.9:1
    top = max(0, (h - crop_h) // 2)
    im = im.crop((0, top, w, top + crop_h)).resize((W, H), Image.LANCZOS)
    dst = os.path.join(OUT, f"{slug}-{W}x{H}.jpg")
    im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
    print("wrote", dst, os.path.getsize(dst), "bytes")
