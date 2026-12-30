#!/usr/bin/env python3
"""DY+1 Two Paths to the Target: a straw-rocket launcher with holes at 30, 60 and 80 degrees, and the former (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Both parts are the station 19 design, built by its own CAD source,
experiments/DY-1/cad/dy_1.py: the launcher with other hole angles (its own holes are 5, 45 and 80), the former with a wider, lower knob (no brim). Every fit
constant (HOLE_D, HOLE_L, FORMER_D, WALL_MIN ...) is read from dy_1.py, never copied. DY-1's own files are only read.
Frame, as in dy_1.py: x down the lane, x = 0 the launch line; y across, +y on the left seen from behind; z up from the ground (the bed).
Run: make cad EP=DY+1
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "DY-1", "cad"))
from build123d import Align, Box, Cone, Pos, Rot  # noqa: E402
from cadlib import export_part  # noqa: E402
import dy_1 as D  # noqa: E402

ANGLES = (30.0, 60.0, 80.0)      # hole angles above the ground: the one thing that changes. Left to right seen from behind.
D.ANGLES = ANGLES                # dy_1's functions read this name when they build
D.HERE = HERE                    # so that dy_1's tipping check reads this card's check_mesh.json, not station 19's
D.KNOB_D = 30.0                  # former's knob: station 19 has 20 mm and a 5 mm brim; 30 mm gives the same footprint with no brim to peel
D.KNOB_H = 12.0                  # station 19 has 20 mm; lower, so the wider knob does not weigh more; still a finger-grip
OVERHANG_MAX = 45.0              # a bore roof flatter than this needs the teardrop
ENTRY_MAX_ANGLE = 70.0           # holes steeper than this get no entry chamfer (see launcher())

former = D.former


def launcher():
    """dy_1.launcher() with a gentler entry at the back mouths. Station 19 cuts a full cone into every mouth; in the steep hole that
    cone breaks out through the slanted back face and leaves floating bits (the slicer warns). Here the cone is cut only into the lower
    half of a mouth, so that no roof hangs, and not at all in hole 80, whose slanted mouth is already a wide oval."""
    part, cuts = D.foot(), []
    for i in range(len(ANGLES)):
        body, bore = D.hole_body(i)
        part = part + body + D.web(i)
        cuts.append(bore)
    part = part + D.cross_wall()
    for i, a in enumerate(ANGLES):
        deep = 3.0 + D.BORE_ENTRY
        cone = Pos(-3.0, 0, 0) * Rot(0, 90, 0) * Cone(D.HOLE_D / 2 + deep, D.HOLE_D / 2, deep, align=(Align.CENTER, Align.CENTER, Align.MIN))
        part = part - cuts[i]
        if a < ENTRY_MAX_ANGLE:
            part = part - D.place(a, D.hole_y(i)) * (cone & Box(60, 60, 60, align=(Align.CENTER, Align.CENTER, Align.MAX)))
    for m in D.marks():
        part = part - m
    return part


PARTS = {"launcher": launcher, "former": former}
QTY = {"launcher": 1, "former": 1}


def load_model():
    spec = importlib.util.spec_from_file_location("dy_plus_1_model", os.path.join(HERE, "..", "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def assembly_checks(L, F):
    res = D.assembly_checks(L)               # fits at nominal and +-0.15, bores open, walls, straw, short arm, rocket clear, tipping
    assert len(L.solids()) == 1 and len(F.solids()) == 1
    for a in ANGLES:                         # a round bore's roof is as steep as the hole; flatter holes get the teardrop
        assert a < D.TEAR_MAX_ANGLE or a > OVERHANG_MAX, a
    # two straws are never in at once, but a rocket in one hole clears the bodies of the other two: asserted in D.assembly_checks
    b = F.bounding_box().size
    assert max(b.X, b.Y, b.Z) >= 30 and D.FORMER_FREE >= 100 + 5, "a 100 mm strip fits on the rod"
    from build123d import Vector
    for i, a in enumerate(ANGLES):           # the mouth is open to a 7 mm straw coming from behind and below, along the axis
        x, y, z = D.straw_axis_point(i, -4.0)
        assert not L.is_inside(Vector(x, y, z)), ("mouth blocked", a)
    res["number_order_from_behind"] = [f"{a:g}" for a in ANGLES]
    res["source"] = "experiments/DY-1/cad/dy_1.py with ANGLES = 30, 60, 80"
    return res


def features():
    out = [f for f in D.features() if f["feature"] != "how each part goes"]
    out.append({"part": "assembly", "feature": "how each part goes",
                "launcher": "foot's front edge on the tape launch line, arrow down the lane; the child lies behind it",
                "straw": "bent like an L; long end into a hole from behind, up to the bend; short end back to the child's mouth",
                "rocket": "rolled on the former, two tape fins at the back, front end folded twice and taped blunt; slid onto the straw's long end"})
    for i, a in enumerate(ANGLES):           # the rocket on the straw, for the step pictures
        dx, dz = D.axis_dir(a)
        for nm, t in (("rocket_tail", D.HOLE_L + D.STRAW_FRONT - D.ROCKET_L), ("rocket_nose", D.HOLE_L + D.STRAW_FRONT)):
            out.append({"part": "assembly", "feature": f"hole_{a:g}_{nm}", "face": "paper rocket on the straw, ready to launch",
                        "xyz": [round(D.HOLE_BACK_X + t * dx, 2), D.hole_y(i), round(D.HOLE_BACK_Z + t * dz, 2)]})
    return out


def main():
    shapes = {k: f() for k, f in PARTS.items()}
    for k, s in shapes.items():
        export_part(s, os.path.join(HERE, "out"), k)
        b = s.bounding_box().size
        print(f"{k}: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {s.volume / 1000:.2f} cm3")
    chk = assembly_checks(**{"L": shapes["launcher"], "F": shapes["former"]})
    M = load_model()
    cad = {"hole_h_m": D.HOLE_BACK_Z / 1000, "hole_x_m": D.HOLE_BACK_X / 1000, "front_m": (D.HOLE_L + D.STRAW_FRONT) / 1000, "slide_on_m": D.ROCKET_L / 1000}
    for k, v in cad.items():
        assert abs(M.INPUTS[k]["value"] - v) < 1e-9, ("model.py differs from the CAD", k)
    assert M.HOLES == ANGLES
    p0 = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    s = M.summary(*M.homes(p0, 20261126))
    assert s["nearer"] >= 95, s
    nom = {k: round(M.RESULTS[k][1](p0), 2) for k in M.RESULTS}
    orc = {"target_lo_m": s["d"][0][0], "target_hi_m": s["d"][0][2], "target_m": s["d"][0][1], "hole60_m": s["d"][1], "hole80_m": s["d"][2],
           "homes_hole60_nearer_percent": s["nearer"], "homes_nearer_by_half_m_percent": s["nearer_half_m"], "homes_hole60_within_big_step_percent": s["step"],
           "hole60_from_target_m": s["gap60"], "hole80_from_target_m": s["gap80"], "hole80_share_of_target_distance": s["share80"],
           "times_as_high": s["top_ratio"][1], "top_m": s["top"], "lane_m": 10, "strip_mm": 100, "one_puff_nominal": nom,
           "face_positions_mm": D.face_positions(), "launch_geometry_mm": chk["launch_geometry"],
           "viewing_position": "markers are read standing behind the launch line beside the launcher, or beside the markers when the lane is clear",
           "_note": "model estimate, experiments/DY+1/model.py, 4000 simulated homes, seed 20261126; [1 of 10 below, middle home, 1 of 10 above]; not bench-tested"}
    box = lambda x: [round(v, 1) for v in (x.bounding_box().size.X, x.bounding_box().size.Y, x.bounding_box().size.Z)]
    parts = [
        {"id": "launcher", "name": "launcher", "qty": 1, "bbox_mm": box(shapes["launcher"]), "min_wall_mm": D.WALL_MIN, "role": "holds the straw at 30, 60 or 80 degrees",
         "load_path": True, "small": False, "marks": [f"numbers 30, 60, 80 cut {D.MARK_DEPTH} mm deep, {D.NUM_H:g} mm tall, in the foot behind each hole, read from behind",
                                                    f"arrow cut {D.MARK_DEPTH} mm deep in the foot, pointing down the lane"],
         "print_face": "foot on the bed, holes up"},
        {"id": "former", "name": "former", "qty": 1, "bbox_mm": box(shapes["former"]), "min_wall_mm": D.FORMER_D, "role": "the paper is rolled round it (the station 19 former does the same job)",
         "load_path": False, "small": False, "marks": [], "print_face": "knob on the bed, rod up"}]
    rows = {"launcher": ["launcher: holes 30, 60, 80 (7.4 mm bore, 30 mm long), numbers and arrow cut in the foot", "1", "foot on the bed, holes up"],
            "former": ["former: rod 7.5 mm, 110 mm above a 30 mm knob", "1", "knob on the bed, rod up"]}
    for n, d in (("oracle", orc), ("features", features()), ("parts", {"parts": parts}), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    print(json.dumps(orc)[:900])
    print({k: chk[k] for k in ("fit_straw_hole", "straw_tilt_in_hole_deg", "tipping_N")})


if __name__ == "__main__":
    main()
