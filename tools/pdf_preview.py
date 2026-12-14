#!/usr/bin/env python3
"""Rasterise a PDF's pages to PNG for visual judging: pdf_preview.py dist/pdf-a4/MS-1.pdf [--out dist/preview/MS-1] [--dpi 110]"""
import argparse, os
import fitz
ap = argparse.ArgumentParser(); ap.add_argument("pdf"); ap.add_argument("--out"); ap.add_argument("--dpi", type=int, default=110)
a = ap.parse_args()
out = a.out or os.path.join("dist", "preview", os.path.splitext(os.path.basename(a.pdf))[0])
os.makedirs(out, exist_ok=True)
doc = fitz.open(a.pdf)
import glob
for f in glob.glob(os.path.join(out, "page-*.png")):   # remove stale pages from an earlier, longer render
    n = int(os.path.basename(f)[5:-4])
    if n > len(doc):
        os.remove(f)
for i, p in enumerate(doc, 1):
    p.get_pixmap(dpi=a.dpi).save(os.path.join(out, f"page-{i}.png"))
print(out, len(doc), "pages")
