#!/usr/bin/env python3
"""Writes content/LO-2/story.md from story_src.md: every {{oracle:key}} from experiments/LO-2/cad/oracle.json and
{{plates_220}} / {{plates_180}} from dist/print/LO-2/HOW_TO_PRINT.md. Nothing is typed twice. A key missing from
oracle.json stops the run. With --skeleton OUT, every picture is replaced by a grey box of its real size (for
tools/page_skeleton.py). Run tools/reading_check.py LO-2 after it."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "LO-2", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()


def val(m):
    k = m.group(1)
    if k not in O:
        sys.exit(f"oracle.json has no key {k}")
    v = O[k]
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


out = re.sub(r"\{\{oracle:(\w+)\}\}", val, src)
out = re.sub(r"\{\{word:(\w+)\}\}", lambda m: O["words"][m.group(1)], out)
how = open(os.path.join(ROOT, "dist", "print", "LO-2", "HOW_TO_PRINT.md"), encoding="utf-8").read()
for key, folder in (("plates_220", "bed_220mm"), ("plates_180", "bed_180mm")):
    m = re.search(rf"`{folder}/`[^\n]*?:\s*(\d+) plates?", how)
    if not m:
        sys.exit(f"HOW_TO_PRINT.md: no plate count for {folder}")
    out = out.replace("{{%s}}" % key, m.group(1))
left = re.findall(r"\{\{[^}]*\}\}", out)
if left:
    sys.exit("unfilled: " + ", ".join(left))

if "--skeleton" in sys.argv:
    SIZES = {"cover": (182, 130), "facts": (182, 33), "whoswho": (182, 25.6), "bom": (182, 30), "comic-1": (182, 262),
             "comic-2": (182, 262), "comic-3": (182, 178), "comic-4": (182, 186), "comic-5": (182, 262),
             "guess-1turn": (42, 26), "guess-4turns": (42, 26), "guess-8turns": (42, 26), "guess-mine": (42, 26), "cards": (182, 24),
             "try-it": (60, 22), "plan": (52, 40), "tag-boxes": (120, 26), "circles4": (100, 22), "tag-small": (50, 14),
             "mapmark": (60, 46), "stamp": (46, 30), "science": (96, 62), "activity": (118, 50)}
    for i in range(1, 7):
        SIZES[f"step-{i}"] = (56, 36)
    for i in range(7, 12):
        SIZES[f"step-{i}"] = (42, 26)
    for n in ("fingers", "photo", "odometer", "clock"):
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

dst = os.path.join(ROOT, "content", "LO-2", "story.md")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
m = re.search(r"^reading_check:.*?(?=^---)", old, flags=re.S | re.M)
if m and "reading_check:" not in out:   # keep the last generated block until reading_check.py rewrites it
    i = out.index("\n---\n", 4)
    out = out[:i + 1] + m.group(0) + out[i + 1:]
open(dst, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(dst, ROOT))
