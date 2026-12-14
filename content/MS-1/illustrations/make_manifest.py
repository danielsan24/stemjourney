#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Original work, Apache-2.0 (The StemJourney contributors).
"""MS-1 figure manifest (figures.json) for tools/precheck.py, measured from the figure script itself (fx1-18).

Runs make_figs.py unchanged, with recording wrappers around render_svg, place, bold_arrow, text, parts_col and canvas,
so every entry comes from what the script really drew:
  parts_drawn   the CAD parts passed to render_svg for that figure (by object identity with make_figs.P / LIDP)
  arrows        every bold_arrow; target = the CAD probe its head ends on (gap 0 by construction) or, if it ends
                off a probe, the nearest probe in that figure, with the gap measured in printed mm
  new_parts     the 'parts for this step' column (parts_col entries)
  min_text_pt   the smallest text() size in the figure at its printed width (scale per figure kind below)
parts_in_state is the assembly state the booklet's step reaches (Build 1-5, Try it 1-6), written here from the build
order in story.md; precheck compares it with parts_drawn. The SVGs it writes are byte-identical to make_figs.py's
(checked by fx1-18 with shasum before and after).
Run: .venv/bin/python content/MS-1/illustrations/make_manifest.py
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "make_figs.py")
HOOK_AFTER = "def step_canvas(name, n, body, entries):\n    canvas(name, CW, CHT, body + parts_col(entries), callout=n)\n"

# printed size of each figure kind (mm per canvas unit), from make_figs.py and story.md's CSS
SCALE = {"step": 0.89 * 89.4 / 200.0,   # step grid shows figures at about 89 % of the 89.4 mm column (make_figs.py LBL_MM note)
          "step-5.svg": 131.0 / 320.0, "try": 57.0 / 160.0, "why.svg": 34.0 / 100.0,
         "try-too.svg": 40.0 / 120.0, "view-key.svg": 26.0 / 90.0}
PT = 72.0 / 25.4

STATE = {   # assembly state reached by each step (story.md Build it / Try it); ids as in experiments/MS-1/contract.json
    "step-1.svg": ["stand_column", "stand_foot"],
    "step-2.svg": ["stand_column", "stand_foot", "beam", "lid", "pin_M"],
    "step-3.svg": ["stand_column", "stand_foot", "beam", "lid", "pin_M", "pan"],
    "step-4.svg": ["stand_column", "stand_foot", "beam", "lid", "pin_M", "pan", "rider"],
    "step-5.svg": ["stand_column", "stand_foot", "beam", "lid", "pin_M", "pan", "rider"],
}
FULL = STATE["step-5.svg"]
STATE.update({"try-1.svg": FULL, "try-2.svg": FULL, "try-3.svg": FULL, "try-4.svg": FULL,
              "try-5.svg": FULL + ["block"], "try-6.svg": FULL + ["block"],
              "why.svg": FULL, "try-too.svg": FULL + ["block"],
              "predict-a.svg": FULL, "predict-b.svg": FULL, "predict-c.svg": FULL})
META = {
    "step-1.svg": {"kind": "build", "step": 1, "page": 6},
    "step-2.svg": {"kind": "build", "step": 2, "page": 6},
    "step-3.svg": {"kind": "build", "step": 3, "page": 6},
    "step-4.svg": {"kind": "build", "step": 4, "page": 6},
    "step-5.svg": {"kind": "build", "step": 5, "page": 6, "no_new_parts_reason": "check the zero uses the parts already fitted (riders from step 4)"},
    "view-key.svg": {"kind": "key", "page": 6},
    "try-1.svg": {"kind": "try", "step": 1, "page": 7, "hides": "nothing to hide: the planned unfair try (only the foil ball, other pan empty) is drawn level with a '?' at the pointer; the reader finds out by doing it"},
    "try-2.svg": {"kind": "try", "step": 2, "page": 7, "hides": "no load: the empty balance, level, check the zero"},
    "try-3.svg": {"kind": "try", "step": 3, "page": 7, "hides": "which side goes down: beam drawn level, '?' at the pointer"},
    "try-4.svg": {"kind": "try", "step": 4, "page": 7, "hides": "the beam and the count: view cropped to the left pan; the guess card is blank"},
    "try-5.svg": {"kind": "try", "step": 5, "page": 7, "hides": "the salt-cap count: three blocks drawn as a 'one at a time' example, not the result"},
    "try-6.svg": {"kind": "try", "step": 6, "page": 7, "hides": "every count: the right pan holds a '?'"},
    "predict-a.svg": {"kind": "guess", "page": 5, "hides": "guess option A (it is not the result)"},
    "predict-b.svg": {"kind": "guess", "page": 5, "hides": "guess option B (one of three equal options; nothing marks it as right)"},
    "predict-c.svg": {"kind": "guess", "page": 5, "hides": "guess option C (it is not the result)"},
    "why.svg": {"kind": "science", "page": 11, "shows_answer": True},
    "try-too.svg": {"kind": "science", "page": 11, "hides": "the inside-notch count: the moved pan is empty"},
}


def main():
    src = open(SRC, encoding="utf-8").read()
    assert src.count(HOOK_AFTER) == 1, "make_figs.py changed: update the hook point"
    hook = HOOK_AFTER + "\n_MANIFEST_HOOK(globals())\n"
    rec = {"cur": None, "figs": {}}

    def fresh():
        return {"renders": [], "aux": [], "arrows": [], "probes": [], "texts": [], "parts_col": None}

    rec["cur"] = fresh()

    def install(g):
        P, LIDP = g["P"], g["LIDP"]
        ids = {id(P["col"]): "stand_column", id(P["foot"]): "stand_foot", id(P["beam"]): "beam", id(P["pan"]): "pan",
               id(P["rider"]): "rider", id(P["pin"]): "pin_M", id(P["block"]): "block", id(LIDP): "lid"}
        o_render, o_place, o_arrow, o_text, o_col, o_canvas = (g["render_svg"], g["place"], g["bold_arrow"], g["text"],
                                                                g["parts_col"], g["canvas"])

        def render_svg(items, view, path, *a, **k):
            names = sorted({ids[id(it.shape)] for it in items if id(it.shape) in ids})
            base = os.path.basename(path)
            if base.startswith("predict-"):
                rec["figs"][base] = {"renders": [names], "arrows": [], "texts": [], "parts_col": None}
            elif base.startswith(("icon-", "t6-", "pan-front")):
                rec["cur"]["aux"].append(names)
            else:
                rec["cur"]["renders"].append(names)
            return o_render(items, view, path, *a, **k)

        def place(*a, **k):
            s, m, f = o_place(*a, **k)

            def m2(u, v, _m=m):
                r = _m(u, v)
                rec["cur"]["probes"].append(tuple(r))
                return r
            return s, m2, f

        def bold_arrow(p0, p1, *a, **k):
            rec["cur"]["arrows"].append((tuple(p0), tuple(p1)))
            return o_arrow(p0, p1, *a, **k)

        def text(x, y, s, size, *a, **k):
            rec["cur"]["texts"].append((s, size))
            return o_text(x, y, s, size, *a, **k)

        def parts_col(entries):
            rec["cur"]["parts_col"] = [(kind, cnt) for kind, cnt, _ in entries]
            return o_col(entries)

        def canvas(name, *a, **k):
            rec["figs"][name] = rec["cur"]
            rec["cur"] = fresh()
            return o_canvas(name, *a, **k)

        g.update(render_svg=render_svg, place=place, bold_arrow=bold_arrow, text=text, parts_col=parts_col, canvas=canvas)

    sys.path.insert(0, HERE)
    g = {"__name__": "__main__", "__file__": SRC, "_MANIFEST_HOOK": install}
    exec(compile(src.replace(HOOK_AFTER, hook), SRC, "exec"), g)

    col_id = {"stand": "stand_column", "foot": "stand_foot", "beam": "beam", "pin": "pin_M", "pan": "pan",
              "rider": "rider", "block": "block", "lid": "lid"}
    out = []
    for name, meta in META.items():
        r = rec["figs"][name]
        kind = "step" if name.startswith("step-") else ("try" if name.startswith("try-") and name != "try-too.svg" else name)
        k = SCALE.get(name, SCALE.get(kind))
        drawn = sorted({n for rr in r["renders"] for n in rr})
        e = {"file": name, **meta, "parts_in_state": STATE.get(name, []), "parts_drawn": drawn}
        if name == "try-4.svg":
            e["view_note"] = "rendered with the whole balance, view box cropped to the left pan (make_figs.py T4)"
        if r.get("parts_col"):
            e["new_parts"] = [{"id": col_id[kd], "qty": c} for kd, c in r["parts_col"] if c is not None]
        arrows = []
        probes = r.get("probes", [])
        for p0, p1 in r["arrows"]:
            d = min((math.hypot(p1[0] - q[0], p1[1] - q[1]) for q in probes), default=None)
            a = {"from": [round(p0[0], 1), round(p0[1], 1)], "to": [round(p1[0], 1), round(p1[1], 1)]}
            if name == "step-5.svg" and abs(p1[1] - p0[1]) < 1e-6 and p0[1] == 9:
                e.setdefault("sequence_arrows", []).append({**a, "meaning": "before -> after (between the two pictures, not a motion arrow)"})
                continue
            if name == "try-6.svg":
                a.update(target="the '?' place in the right pan", tip_gap_mm=round(1.5 * k, 2),
                         basis="make_figs.py ends each arrow 1.5 units outside the '?' circle (qr + 1.5)")
            elif d is not None and d < 1e-6:
                a.update(target="CAD probe on the part", tip_gap_mm=0.0, basis="the head ends on a CAD probe point")
            else:
                a.update(target="nearest CAD probe", tip_gap_mm=round(d * k, 2) if d is not None else None,
                         basis="distance from the head to the nearest probe point in this figure")
            arrows.append(a)
        if r["arrows"] or name.startswith("step-"):
            e["arrows"] = arrows
        sizes = [sz for _, sz in r["texts"]]
        if sizes and k:
            e["min_text_pt"] = round(min(sizes) * k * PT, 1)
        out.append(e)
    with open(os.path.join(HERE, "figures.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(f"figures.json: {len(out)} figures")


if __name__ == "__main__":
    main()
