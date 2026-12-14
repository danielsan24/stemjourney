#!/usr/bin/env python3
"""Week 1 fit-gauge coupon (rule 28): three find-your-fit ladders, one per bought object.

Why ladders: the nominal sizes of the three household objects disagree between sources
(marbles 15-16 mm; straws 5, 6 or 8 mm called "standard"; 10 ml syringe barrels 15.96-17.2 mm
by brand; see print_notes.md). A ladder of holes measures *your* object on *your* printer at
once: the smallest hole the object passes through freely is your "free fit" hole; one step
smaller is your "location fit"; two steps smaller is your "press fit". Episodes that hold a
bought object print the S/M/L variant that matches the ladder result.

Original design, Apache-2.0 (The StemJourney contributors). Run:
    .venv/bin/python print/fit_coupon/coupon.py
"""
import os
import sys

from build123d import (Align, Box, BuildPart, BuildSketch, Cylinder, Locations, Mode, Plane, insert,
                       extrude, fillet, Axis)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---- parameters (every fit dimension is named) ----
THICK = 4.0            # strip thickness, mm
WIDTH = 30.0           # strip width
EDGE = 6.0             # end margin
LABEL_DEPTH = 0.6      # debossed labels
LADDERS = {
    # name: (first hole diameter, step, count, pitch)  -- holes include no extra compensation:
    # the ladder *is* the compensation measurement.
    "marble":  (15.0, 0.3, 7, 21.0),   # covers 15.0-16.8 mm
    "straw":   (4.5, 0.75, 7, 14.0),   # covers 4.5-9.0 mm
    "syringe": (15.2, 0.5, 7, 22.0),   # 10 ml barrel, covers 15.2-18.2 mm
}
NAMES = {"marble": "MARBLE", "straw": "STRAW", "syringe": "SYRINGE 10"}


def ladder(name):
    d0, step, n, pitch = LADDERS[name]
    length = 2 * EDGE + pitch * n
    xs = [EDGE + pitch * (i + 0.5) - length / 2 for i in range(n)]
    with BuildPart() as p:
        Box(length, WIDTH, THICK, align=(Align.CENTER, Align.CENTER, Align.MIN))
        fillet(p.edges().filter_by(Axis.Z), radius=4)
        for i, x in enumerate(xs):
            with Locations((x, 3.0, 0)):
                Cylinder(radius=(d0 + i * step) / 2, height=THICK,
                         align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # hole numbers 1..n, debossed into the top, below each hole
        top = Plane.XY.offset(THICK)
        for i, x in enumerate(xs):
            with BuildSketch(top.shift_origin((x, -WIDTH / 2 + 4.2, THICK))):
                insert(stroke_text(str(i + 1), height=4.0))
            extrude(amount=-LABEL_DEPTH, mode=Mode.SUBTRACT)
        # object name along the far edge
        with BuildSketch(top.shift_origin((0, WIDTH / 2 - 3.6, THICK))):
            insert(stroke_text(NAMES[name], height=3.0))
        extrude(amount=-LABEL_DEPTH, mode=Mode.SUBTRACT)
    return p.part, [round(d0 + i * step, 2) for i in range(n)], length


if __name__ == "__main__":
    out = os.path.join(HERE, "out")
    for nm in LADDERS:
        part, ds, L = ladder(nm)
        export_part(part, out, f"coupon_{nm}")
        print(nm, f"length {L:.1f} mm", "holes", ds)
