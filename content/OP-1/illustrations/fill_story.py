#!/usr/bin/env python3
"""OP-1: write content/OP-1/story.md from illustrations/story_template.md, filling every placeholder at render time
(STAGE3 layout rule 1: no number typed by hand):

  {{oracle:<id>}}      experiments/OP-1/cad/oracle.json (picture heights and the brightness ratio as whole numbers,
                       the spot widths to 1 decimal: script.md front matter;
                       {{oracle:<id>:0}} the same value as a whole number)
  {{mesh:total_hours}} experiments/OP-1/cad/check_mesh.json summary, 1 decimal
  {{mesh:total_grams}} experiments/OP-1/cad/check_mesh.json summary, whole grams
  {{grams:<part>}}     experiments/OP-1/cad/check_mesh.json part est_grams (out/<part>.stl), whole grams (fx-r5-OP-1-1: reprint grams)
  {{plates_220}}       the plate count of dist/print/OP-1/HOW_TO_PRINT.md (bed_220mm), "1 plate" / "N plates"

The generated reading_check: block of an existing story.md is kept (tools/reading_check.py rewrites it after this).
Run before tools/render.py, every time: the oracle may change (stage 2A revision of img_max).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "OP-1", "cad")
OUT = os.path.join(HERE, "..", "story.md")


def fmt_oracle(k, v):
    if k in ("img_min", "img_max", "bright_ratio"):
        return str(int(round(float(v))))
    s = f"{float(v):.1f}"
    return s[:-2] if s.endswith(".0") else s


def plates_220():
    t = open(os.path.join(ROOT, "dist", "print", "OP-1", "HOW_TO_PRINT.md"), encoding="utf-8").read()
    m = re.search(r"`bed_220mm/`[^\n]*?:\s*(\d+) plates?", t)
    n = int(m.group(1))
    return f"{n} plate" if n == 1 else f"{n} plates"


def fill(text):
    orc = json.load(open(os.path.join(CAD, "oracle.json")))
    mesh = json.load(open(os.path.join(CAD, "check_mesh.json")))["summary"]
    text = re.sub(r"\{\{oracle:(\w+):0\}\}", lambda m: str(int(round(float(orc[m.group(1)])))), text)   # fx-r5-OP-1-2: whole mm (judge M r2)
    text = re.sub(r"\{\{oracle:(\w+)\}\}", lambda m: fmt_oracle(m.group(1), orc[m.group(1)]), text)
    text = text.replace("{{mesh:total_hours}}", f"{float(mesh['total_hours']):.1f}")
    text = text.replace("{{mesh:total_grams}}", str(int(round(float(mesh["total_grams"])))))
    parts = {os.path.splitext(os.path.basename(q["file"]))[0]: q for q in json.load(open(os.path.join(CAD, "check_mesh.json")))["parts"]}
    text = re.sub(r"\{\{grams:(\w+)\}\}", lambda m: str(int(round(float(parts[m.group(1)]["est_grams"])))), text)
    text = text.replace("{{plates_220}}", plates_220())
    left = re.findall(r"\{\{[^}]+\}\}", text)
    assert not left, f"unfilled placeholders: {left}"
    return text


def main():
    src = open(os.path.join(HERE, "story_template.md"), encoding="utf-8").read()
    # the template's front matter notes name the placeholders; keep them literal there by escaping
    out = fill(src.replace("every {{oracle:...}}, {{mesh:...}} and {{plates_220}}", "every oracle, mesh and plates placeholder"))
    if os.path.exists(OUT):
        old = open(OUT, encoding="utf-8").read()
        m = re.search(r"^reading_check:.*?(?=^\w[\w_]*:|^---)", old, flags=re.S | re.M)
        if m:
            out = out.replace("\n---\n", "\n" + m.group(0).rstrip("\n") + "\n---\n", 1)
    open(OUT, "w", encoding="utf-8").write(out)
    orc = json.load(open(os.path.join(CAD, "oracle.json")))
    print("story.md written; oracle:", {k: fmt_oracle(k, orc[k]) for k in ("img_min", "img_max", "spot_small", "spot_big", "bright_ratio")},
          "plates:", plates_220())


if __name__ == "__main__":
    main()
