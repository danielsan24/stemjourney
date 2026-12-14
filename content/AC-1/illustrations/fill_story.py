#!/usr/bin/env python3
"""AC-1: write content/AC-1/story.md from illustrations/story_template.md, filling every {{oracle:<id>}} placeholder
from experiments/AC-1/cad/oracle.json at render time (STAGE3 layout rule 1: no number typed by hand). The generated
reading_check: block of an existing story.md is kept (tools/reading_check.py rewrites it after this).
Run before tools/render.py, every time. (Structure from content/OP-1/illustrations/fill_story.py.)"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ORC = os.path.join(ROOT, "experiments", "AC-1", "cad", "oracle.json")
OUT = os.path.join(HERE, "..", "story.md")


def fmt(v):
    s = f"{float(v):.1f}"
    return s[:-2] if s.endswith(".0") else s


def main():
    orc = json.load(open(ORC))
    src = open(os.path.join(HERE, "story_template.md"), encoding="utf-8").read()
    out = re.sub(r"\{\{oracle:(\w+)\}\}", lambda m: fmt(orc[m.group(1)]), src)
    left = re.findall(r"\{\{[^}]+\}\}", out)
    assert not left, f"unfilled placeholders: {left}"
    if os.path.exists(OUT):
        old = open(OUT, encoding="utf-8").read()
        m = re.search(r"^reading_check:.*?(?=^\w[\w_]*:|^---)", old, flags=re.S | re.M)
        if m:
            out = out.replace("\n---\n", "\n" + m.group(0).rstrip("\n") + "\n---\n", 1)
    open(OUT, "w", encoding="utf-8").write(out)
    print("story.md written")


if __name__ == "__main__":
    main()
