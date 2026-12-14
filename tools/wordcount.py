#!/usr/bin/env python3
"""Count the words of a Stage 2B story script, page by page, against the reading caps.

  wordcount.py content/<ID>/script.md [--id <ID>]     the id (else from the path) gives the page plan (tools/booklet_format.py)

Conventions of script.md (experiments/STAGE2B_STORY_BRIEF.md):
  ## Page N — <class>            starts a page
  caption: "text"                a comic caption              (6-8 story words, <= 15 words)
  fx: "text"                     a sound word                 (6-8 story words)
  - <speaker>: "text"            a speech bubble              (6-8 story words, <= 8 words)
  [6-8] text                     a block the 6-8 child hears  (<= 12 words per sentence)
  [9-12] text                    a block the 9-12 child reads (<= 18 words per sentence)
  [adult] text                   adult helper text (counted, no sentence cap)
Anything else (scene:, budget:, notes) is not counted. Exit 1 on any FLAG.
An adult page over 300 words is a WARN, never a FLAG: the fit is decided in mm by tools/page_skeleton.py (LESSONS 23).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import booklet_format as BF
CAP = {"6-8": (12, 60), "9-12": (18, 160)}
W = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’\-/.]*")
def words(t):
    t = re.sub(r"\{\{[^}]*\}\}", "N", t); t = re.sub(r"[*_`]|<[^>]+>", "", t)
    return W.findall(t)
def sentences(t):
    return [s for s in re.split(r"(?<=[.!?…])\s+|\s*\|\s*", t.strip()) if words(s)]
def main(path, item=None):
    item = item or BF.item_from_path(path)
    if not BF.IDS.is_id(item):
        print(f"WORDCOUNT FAIL: no known episode id for {path}; add --id <ID>")
        return 2
    comic_pages, adult = BF.pages(item, "comic1") + BF.pages(item, "comic2"), BF.pages(item, "adult")
    page, tot, flags, warns, rows = None, {}, [], [], []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        s = line.strip()
        m = re.match(r"##\s+Page\s+(\d+)", s)
        if m:
            page = int(m.group(1)); continue
        if s.startswith("## "):
            page = None
        if page is None:
            continue
        band = kind = text = None
        m = re.match(r"(caption|fx):\s*[\"“](.*)[\"”]\s*$", s)
        if m:
            band, kind, text = "6-8", m.group(1), m.group(2)
        m2 = re.match(r"-\s*([A-Za-z ]+):\s*[\"“](.*)[\"”]\s*$", s)
        if m2 and not m:
            band, kind, text = "6-8", "bubble", m2.group(2)
        m3 = re.match(r"\[(6-8|9-12|adult)\]\s*(.*)$", s)
        if m3:
            band, kind, text = m3.group(1), "block", m3.group(2)
        if text is None:
            continue
        w = len(words(text)); tot[(page, band)] = tot.get((page, band), 0) + w
        if kind == "bubble" and w > 8:
            flags.append(f"line {n} p{page}: bubble {w} words > 8: {text}")
        if kind == "caption" and w > 15:
            flags.append(f"line {n} p{page}: caption {w} words > 15")
        if band in CAP:
            for sen in sentences(text):
                if len(words(sen)) > CAP[band][0]:
                    flags.append(f"line {n} p{page}: {band} sentence {len(words(sen))} words > {CAP[band][0]}: {sen[:70]}")
    print("page  6-8  9-12  adult")
    for p in sorted({k[0] for k in tot}):
        a, b, c = tot.get((p, "6-8"), 0), tot.get((p, "9-12"), 0), tot.get((p, "adult"), 0)
        print(f"{p:>4} {a:>4} {b:>5} {c:>6}")
        comic = p in comic_pages
        if comic and a > 60:
            flags.append(f"p{p}: {a} story words for 6-8 > 60")
        if b > 160:
            flags.append(f"p{p}: {b} words for 9-12 > 160")
        if p in adult and c > 300:   # LESSONS 23: a planning figure, never a FAIL; the fit is decided in mm
            warns.append(f"p{p}: Grown-up check and notes {c} words > 300 (planning figure; the fit is decided in mm by tools/page_skeleton.py, never by this count)")
    for f in flags:
        print("FLAG", f)
    for f in warns:
        print("WARN", f)
    print("WORDCOUNT", "FAIL" if flags else "OK")
    return 1 if flags else 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else None))
