# make_poster.py - v4.4.0 - 2026-12-18
# Makes the still B poster (all tiers before the 3D frame, and the permanent visual on flat/static/no-JS).
# Source: the 3000 px logo master. Run: python -I tools/make_poster.py
import os

from PIL import Image

SRC = "C:/Buldiy/buldiy/Customers/Buldiy Ltd/AGENT/images/optimised-2026-12-16/source/692037e27d31bf3b422acb4c.png"
OUT = "C:/Buldiy/buldiy-website/images/brand"

im = Image.open(SRC).convert("RGBA")
for size in (600, 1200):
    out = im.resize((size, size), Image.LANCZOS)
    path = os.path.join(OUT, f"b-poster-{size}.webp")
    out.save(path, "WEBP", quality=88, method=6)
    print(path, os.path.getsize(path), "bytes")
