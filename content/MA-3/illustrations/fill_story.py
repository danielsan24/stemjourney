#!/usr/bin/env python3
"""Writes content/MA-3/story.md from story_src.md: every {{oracle:key}} from experiments/MA-3/cad/oracle.json and
{{plates_220}} / {{plates_180}} from dist/print/MA-3/HOW_TO_PRINT.md. Nothing is typed twice. A key missing from
oracle.json stops the run. With --skeleton OUT, every picture is replaced by a grey box of its real size (for
tools/page_skeleton.py). Run tools/reading_check.py MA-3 after it."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "MA-3", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()


def val(m):
    k = m.group(1)
    if k not in O:
        sys.exit(f"oracle.json has no key {k}")
    v = O[k]
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


out = re.sub(r"\{\{oracle:(\w+)\}\}", val, src)
how = open(os.path.join(ROOT, "dist", "print", "MA-3", "HOW_TO_PRINT.md"), encoding="utf-8").read()
for key, folder in (("plates_220", "bed_220mm"), ("plates_180", "bed_180mm")):
    m = re.search(rf"`{folder}/`[^\n]*?:\s*(\d+) plates?", how)
    if not m:
        sys.exit(f"HOW_TO_PRINT.md: no plate count for {folder}")
    out = out.replace("{{%s}}" % key, m.group(1))
left = re.findall(r"\{\{[^}]*\}\}", out)
if left:
    sys.exit("unfilled: " + ", ".join(left))

if "--skeleton" in sys.argv:
    SIZES = {"cover": (182, 130), "facts": (182, 33), "whoswho": (182, 25.6), "bom": (182, 34), "comic-1": (182, 262),
             "comic-2": (182, 262), "comic-3": (182, 186), "comic-4": (182, 196), "comic-5": (182, 262),
             "card-tall": (56, 30), "card-flat": (56, 30), "card-hill": (56, 30), "cards": (182, 19), "mapmark": (84, 46),
             "stamp": (46, 34), "why-one": (56, 50), "why-many": (56, 50), "activity": (122, 52), "find-table": (182, 26),
             "grid": (182, 86), "pots": (182, 22)}
    for i in range(1, 7):
        SIZES[f"step-{i}"] = (56, 22)
    for i in range(7, 12):
        SIZES[f"step-{i}"] = (33, 20)
    for n in ("dice", "coin", "heights", "weather"):
        SIZES[f"life-{n}"] = (40, 14)
    def box(m):
        name, cls = m.group(1), m.group(2)
        if os.path.exists(os.path.join(HERE, name + ".svg")):
            return m.group(0)
        w, h = SIZES[name]
        return f"[[box {w}x{h} {name}" + (f" | {cls}" if cls else "") + "]]"
    out = re.sub(r"!\[\]\(illustrations/([\w-]+)\.svg\)(?:\{\.(\w+)\})?", box, out)
    dst = sys.argv[sys.argv.index("--skeleton") + 1]
    open(dst, "w", encoding="utf-8").write(out)
    print("wrote", dst)
    sys.exit(0)

dst = os.path.join(ROOT, "content", "MA-3", "story.md")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
m = re.search(r"^reading_check:.*?(?=^---)", old, flags=re.S | re.M)
if m and "reading_check:" not in out:   # keep the last generated block until reading_check.py rewrites it
    i = out.index("\n---\n", 4)
    out = out[:i + 1] + m.group(0) + out[i + 1:]
open(dst, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(dst, ROOT))
