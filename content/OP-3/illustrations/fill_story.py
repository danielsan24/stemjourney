#!/usr/bin/env python3
"""OP-3: write content/OP-3/story.md from illustrations/story_template.md, filling every number placeholder at render
time (STAGE3 layout rule 1: no number typed by hand):
  {{oracle:<id>}}  experiments/OP-3/cad/oracle.json
  {{mesh:h}} {{mesh:g}}  check_mesh.json summary (the two new caps: hours to 0.1, grams to 1)
  {{tube:h}} {{tube:g}}  parts.json, the reused OP-1 tube (model estimate), for a family that has no tube yet
  {{sw:<colour>}}  the small colour square with its shape (red triangle, green square, blue circle) of a results-card row
The generated reading_check: block of an existing story.md is kept (tools/reading_check.py rewrites it after this).
Run before tools/render.py, every time. (Structure from content/AC-1/illustrations/fill_story.py.)"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "OP-3", "cad")
OUT = os.path.join(HERE, "..", "story.md")
SW = {"red": ("#d63a2f", '<path d="M1,9 L5,1 L9,9 Z"/>'), "green": ("#2e9b4f", '<rect x="1.2" y="1.2" width="7.6" height="7.6"/>'),
      "blue": ("#2f5fd0", '<circle cx="5" cy="5" r="4"/>')}


def fmt(v):
    s = f"{float(v):.1f}"
    return s[:-2] if s.endswith(".0") else s


def sw(c):
    col, shape = SW[c]
    return (f'<svg class="sw" width="4mm" height="4mm" viewBox="0 0 10 10" aria-hidden="true"><g fill="{col}" stroke="#1f2328" '
            f'stroke-width="0.8">{shape}</g></svg>')


def main():
    orc = json.load(open(os.path.join(CAD, "oracle.json")))
    mesh = json.load(open(os.path.join(CAD, "check_mesh.json")))["summary"]
    tube = {p["id"]: p for p in json.load(open(os.path.join(CAD, "parts.json")))["parts"]}["tube"]
    val = {"mesh:h": f"{mesh['total_hours']:.1f}", "mesh:g": f"{mesh['total_grams']:.0f}",
           "tube:h": f"{tube['est_hours_model']:.1f}", "tube:g": f"{tube['est_grams_model']:.0f}"}
    src = open(os.path.join(HERE, "story_template.md"), encoding="utf-8").read()
    out = re.sub(r"\{\{oracle:(\w+)\}\}", lambda m: fmt(orc[m.group(1)]), src)
    out = re.sub(r"\{\{(mesh|tube):(\w)\}\}", lambda m: val[m.group(1) + ":" + m.group(2)], out)
    out = re.sub(r"\{\{sw:(\w+)\}\}", lambda m: sw(m.group(1)), out)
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
