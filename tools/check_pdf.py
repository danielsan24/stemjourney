#!/usr/bin/env python3
"""Check a rendered PDF (page size, page count, smallest text) or ODT (page size declared in styles).

  check_pdf.py FILE --size 210x297                      booklet: the page count of its episode
                                                        (tools/booklet_format.py: 12 or 14 pages)
  check_pdf.py FILE --size 210x297 --legacy-pages       old 2-6 page booklets (before HUMAN_DIRECTIVES 11)
  check_pdf.py FILE --size 420x297 --min-pages 1 --max-pages 1      map or any explicit page range
  options: [--id FL-4] [--min-text 11] [--tol 1.0] [--json]

A4 / Letter portrait files are booklets: unless --min-pages/--max-pages/--legacy-pages are given they must have
exactly the page count of their episode, and no text may be smaller than --min-text points. The episode is --id, or
the id in the file name or its folders; a booklet whose episode is not known fails. The default for booklets is 11 pt
for EVERY text span (body, speech bubbles, captions, labels inside figures; judge R, fx2-10). Exempt: the page
numbers in the bottom margin and the footer licence/credit line (a line naming the licence, e.g. "Apache-2.0 ...
NOTICE.md", in the bottom part of a page). Each offending span is listed with its page, size and text
("small_text" in the report, one "  p<N> <size> pt: <text>" line per span on stderr). --min-text 10 restores the
old 10 pt floor for a booklet that has not been re-rendered yet; --legacy-pages booklets have no floor by default.
Exit 0 when all checks pass, 1 otherwise. Prints a JSON report with --json.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import booklet_format  # noqa: E402

BOOKLET_SIZES = [(210.0, 297.0), (215.9, 279.4)]
LEGACY_PAGES = (2, 6)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def pdf_report(path):
    import pypdf
    r = pypdf.PdfReader(path)
    pages = []
    for p in r.pages:
        b = p.mediabox
        pages.append((round(float(b.width) * 25.4 / 72, 2), round(float(b.height) * 25.4 / 72, 2)))
    return pages


LICENCE_RE = re.compile(r"(Apache-2\.0|CC[ -]BY|licen[cs]e|NOTICE\.md|\u00a9|copyright)", re.I)


def small_text(path, min_pt):
    """[(page, size_pt, text)] for text spans below min_pt, ignoring the page number in the bottom margin and the
    footer licence/credit line (a line matching LICENCE_RE in the bottom 40 % of the page)."""
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz
    out = []
    for i, page in enumerate(fitz.open(path), 1):
        H = page.rect.height
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                line_text = "".join(sp["text"] for sp in ln["spans"])
                footer = LICENCE_RE.search(line_text) and ln["bbox"][1] > 0.6 * H
                for sp in ln["spans"]:
                    t = sp["text"].strip()
                    if not t:
                        continue
                    if sp["size"] + 0.05 >= min_pt:
                        continue
                    if re.fullmatch(r"\d{1,2}", t) and sp["bbox"][1] > H - 16 * 72 / 25.4:
                        continue      # page number
                    if footer:
                        continue      # licence / credit footer line
                    out.append((i, round(sp["size"], 2), t[:60]))
    return out


def odt_report(path):
    z = zipfile.ZipFile(path)
    st = z.read("styles.xml").decode("utf-8") + z.read("content.xml").decode("utf-8")
    m = re.search(r'fo:page-width="([\d.]+)mm"[^>]*fo:page-height="([\d.]+)mm"', st) or \
        re.search(r'fo:page-height="([\d.]+)mm"[^>]*fo:page-width="([\d.]+)mm"', st)
    if not m:
        return []
    if "page-width" in m.re.pattern.split("[")[0]:
        w, h = float(m.group(1)), float(m.group(2))
    else:
        h, w = float(m.group(1)), float(m.group(2))
    return [(w, h)]  # page count of ODT is decided by the consumer's layout engine


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--size", required=True, help="WxH in mm, e.g. 210x297")
    ap.add_argument("--id", default=None, help="the episode of the booklet (default: from the path)")
    ap.add_argument("--min-pages", type=int, default=None)
    ap.add_argument("--max-pages", type=int, default=None)
    ap.add_argument("--legacy-pages", action="store_true", help="old booklet format: 2-6 pages")
    ap.add_argument("--min-text", type=float, default=None, help="smallest allowed text size in pt (booklets: 11)")
    ap.add_argument("--tol", type=float, default=1.0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    W, H = (float(x) for x in a.size.lower().split("x"))
    booklet = any(abs(W - bw) <= a.tol and abs(H - bh) <= a.tol for bw, bh in BOOKLET_SIZES)
    if a.id and not booklet_format.IDS.is_id(a.id):
        ap.error("--id: " + booklet_format.IDS.explain(a.id))
    problems = []
    if a.legacy_pages:
        lo, hi = LEGACY_PAGES
    elif booklet:
        item = a.id or booklet_format.item_from_path(a.file)
        lo = hi = booklet_format.page_count(item) if item else 0
        if not item and a.min_pages is None and a.max_pages is None and not a.file.endswith(".odt"):
            problems.append("no episode id in the path, so its page count is not known: give --id <id>")
    else:
        lo, hi = 1, 999
    lo = a.min_pages if a.min_pages is not None else lo
    hi = a.max_pages if a.max_pages is not None else hi
    min_text = a.min_text if a.min_text is not None else (11.0 if booklet and not a.legacy_pages else 0.0)
    is_odt = a.file.endswith(".odt")
    pages = odt_report(a.file) if is_odt else pdf_report(a.file)
    if not pages:
        problems.append("no pages / page size not found")
    for i, (w, h) in enumerate(pages):
        if abs(w - W) > a.tol or abs(h - H) > a.tol:
            problems.append(f"page {i + 1} is {w}x{h} mm, expected {W}x{H}")
    if not is_odt and not (lo <= len(pages) <= hi):
        problems.append(f"page count {len(pages)} outside [{lo},{hi}]")
    small = []
    if not is_odt and min_text > 0:
        small = small_text(a.file, min_text)
        if small:
            problems.append(f"{len(small)} text spans below {min_text:g} pt (first: page {small[0][0]}, "
                            f"{small[0][1]} pt, {small[0][2]!r})")
    rep = {"file": a.file, "pages": len(pages) if not is_odt else "n/a (odt)", "size_mm": pages[0] if pages else None,
           "expected_mm": [W, H], "expected_pages": [lo, hi], "min_text_pt": min_text, "ok": not problems,
           "problems": problems, "small_text": small[:60], "sha256": sha(a.file)}
    for pg, size, t in small:
        print(f"  p{pg} {size} pt: {t}", file=sys.stderr)
    print(json.dumps(rep) if a.json else ("OK " if rep["ok"] else "FAIL ") + json.dumps(rep))
    sys.exit(0 if rep["ok"] else 1)


if __name__ == "__main__":
    main()
