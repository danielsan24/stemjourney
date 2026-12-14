#!/usr/bin/env python3
"""Writes content/FL-4/story.md from story_src.md: every {{oracle:key}} from experiments/FL-4/cad/oracle.json
(printed_h_estimate one decimal, printed_g_estimate whole grams) and {{plates_220}} from dist/print/FL-4/HOW_TO_PRINT.md.
Nothing is typed twice. A key missing from oracle.json stops the run. Run tools/reading_check.py FL-4 after it."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "FL-4", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()


def val(m):
    k = m.group(1)
    if k not in O:
        sys.exit(f"oracle.json has no key {k}")
    v = O[k]
    if k == "printed_h_estimate":
        return f"{float(v):.1f}"
    if k == "printed_g_estimate":
        return f"{int(float(v) + 0.5):d}"
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


out = re.sub(r"\{\{oracle:(\w+)\}\}", val, src)
how = open(os.path.join(ROOT, "dist", "print", "FL-4", "HOW_TO_PRINT.md"), encoding="utf-8").read()
m = re.search(r"`bed_220mm/`[^\n]*?:\s*(\d+) plates?", how)
if not m:
    sys.exit("HOW_TO_PRINT.md: no plate count for bed_220mm")
out = out.replace("{{plates_220}}", m.group(1))
left = re.findall(r"\{\{[^}]*\}\}", out)
if left:
    sys.exit("unfilled: " + ", ".join(left))
dst = os.path.join(ROOT, "content", "FL-4", "story.md")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
m = re.search(r"^reading_check:.*?(?=^---)", old, flags=re.S | re.M)
if m and "reading_check:" not in out:   # keep the last generated block until reading_check.py rewrites it
    i = out.index("\n---\n", 4)
    out = out[:i + 1] + m.group(0) + out[i + 1:]
open(dst, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(dst, ROOT))
