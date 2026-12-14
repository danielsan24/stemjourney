#!/usr/bin/env python3
"""Writes content/PL-2/story.md from story_src.md: every {{oracle:key}} from experiments/PL-2/cad/oracle.json and
{{plates_220}} / {{plates_180}} from dist/print/PL-2/HOW_TO_PRINT.md. Nothing is typed twice. A key missing from
oracle.json stops the run. With --skeleton OUT, every picture is replaced by a grey box of its real size (for
tools/page_skeleton.py). Run tools/reading_check.py PL-2 after it."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "PL-2", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()


def val(m):
    k = m.group(1)
    if k not in O:
        sys.exit(f"oracle.json has no key {k}")
    v = O[k]
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


out = re.sub(r"\{\{oracle:(\w+)\}\}", val, src)
how = open(os.path.join(ROOT, "dist", "print", "PL-2", "HOW_TO_PRINT.md"), encoding="utf-8").read()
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
             "comic-2": (182, 262), "comic-3": (182, 186), "comic-4": (182, 196), "comic-5": (182, 262),
             "card-fast": (56, 30), "card-same": (56, 30), "card-slow": (56, 30), "cards": (182, 24), "mapmark": (60, 46),
             "stamp": (46, 30), "why-fast": (86, 80), "why-slow": (86, 80), "activity": (122, 38), "find-table": (182, 27)}
    for i in range(1, 7):
        SIZES[f"step-{i}"] = (56, 44)
    for i in range(7, 11):
        SIZES[f"step-{i}"] = (42, 40)
    for i in range(11, 16):
        SIZES[f"step-{i}"] = (34, 32)
    for n in ("quake", "washer", "camera", "lorry"):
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

dst = os.path.join(ROOT, "content", "PL-2", "story.md")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
m = re.search(r"^reading_check:.*?(?=^---)", old, flags=re.S | re.M)
if m and "reading_check:" not in out:   # keep the last generated block until reading_check.py rewrites it
    i = out.index("\n---\n", 4)
    out = out[:i + 1] + m.group(0) + out[i + 1:]
open(dst, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(dst, ROOT))
