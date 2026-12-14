#!/usr/bin/env python3
"""Render the judged journey-map PDFs to one compressed JPEG per site language (site-src/img/map-<lang>.jpg).

The PDFs are build outputs (not in the repository); point --dist at the folder that holds them
(default: ./dist). Needs pymupdf and pillow (requirements.txt). Run it only when a map changes;
the JPEGs are committed so that build_site.py needs neither the PDFs nor these packages.
"""
import argparse, io, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
# site language -> (map PDF path under dist, edition)
SOURCES = {
    "it": "it-IT/pdf-a3/journey_map.pdf",
    "en-us": "en-US/pdf-tabloid/journey_map.pdf",
    "en": "pdf-a3/journey_map.pdf",
    "fr": "fr-FR/pdf-a3/journey_map.pdf",
    "es": "es-ES/pdf-a3/journey_map.pdf",
    "de": "de-DE/pdf-a3/journey_map.pdf",
}
WIDTH = 1400
LIMIT = 250 * 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default=os.path.join(ROOT, "dist"))
    a = ap.parse_args()
    import pymupdf
    from PIL import Image
    out = os.path.join(ROOT, "site-src", "img")
    os.makedirs(out, exist_ok=True)
    for lang, rel in SOURCES.items():
        pdf = os.path.join(a.dist, rel)
        doc = pymupdf.open(pdf)
        page = doc[0]
        zoom = WIDTH / page.rect.width
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        for q in (82, 76, 70, 64, 58, 52, 46):
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
            if buf.tell() < LIMIT:
                break
        path = os.path.join(out, f"map-{lang}.jpg")
        with open(path, "wb") as f:
            f.write(buf.getvalue())
        print(f"{lang}: {img.width}x{img.height} q{q} {buf.tell()} bytes")
        if buf.tell() >= LIMIT:
            sys.exit(f"{lang}: still over {LIMIT} bytes")


if __name__ == "__main__":
    main()
