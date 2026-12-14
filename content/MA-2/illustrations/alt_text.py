#!/usr/bin/env python3
"""MA-2 alt texts: every figure carries its own <title> (written by make_figs.py, make_comic_figs.py and, for comic
pages, tools/comic.py). This script checks that every SVG used in story.md has a non-empty title, that clip-path ids
are unique across the booklet (one page inlines several SVGs), and that no title before page 9 names a result."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
story = open(os.path.join(HERE, "..", "story.md")).read()
K = json.load(open(os.path.join(ROOT, "experiments", "MA-2", "contract.json")))
pages = re.split(r"^\+\+\+ page[^\n]*\n", story, flags=re.M)[1:]
bad, ids = [], {}
for i, pg in enumerate(pages, 1):
    for img in re.findall(r"\(illustrations/([^)\s]+\.svg)\)", pg):
        s = open(os.path.join(HERE, img)).read()
        m = re.search(r"<title>([^<]+)</title>", s)
        if not m or not m.group(1).strip():
            bad.append(f"p{i} {img}: no title")
            continue
        if i < K["answer"]["reveal_page"]:
            for t in K["answer"]["tokens"]:
                mm = re.search(t if t.startswith("(?") else "(?i)" + t, m.group(1))
                if mm:
                    bad.append(f"p{i} {img}: title shows the answer: {mm.group(0)}")
        for cid in re.findall(r'clipPath id="([^"]+)"', s):
            ids.setdefault(cid, set()).add(img)
dup = {k: v for k, v in ids.items() if len(v) > 1}
for k, v in dup.items():
    bad.append(f"clip id {k} in {sorted(v)}")
print("\n".join(bad) if bad else "alt text OK: every figure has a title; clip ids unique")
sys.exit(1 if bad else 0)
