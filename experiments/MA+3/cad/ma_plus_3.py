#!/usr/bin/env python3
"""MA+3 Soap Film Shortcuts: parametric parts (build123d).

Two boards. Each is a base (a flat plate with pins and two ears to hold) and a frame. Cling film is folded round the frame
from below, so the frame's underside becomes a clear top. The frame goes down over the pins, through the film, and wedges on
their tapered tips. Soap films then stand between base and clear top and run from pin to pin.
The triangle board has three pins, the square board four; the distance from pin to pin is the same.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-308): no outside geometry or number.
Run:  .venv/bin/python "experiments/MA+3/cad/ma_plus_3.py"
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Cone, Cylinder, Kind, Polygon, Pos, RectangleRounded, chamfer, extrude, fillet, offset

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm); every part is modelled as it prints, z = 0 is the bed; it is used the same way up ------
INTER_MACHINE_VARIATION_MM = 0.15
SIDE = 60.0               # from pin middle to pin middle, on both boards
GAP = 18.0                # base to clear top: the height of the soap films
BASE_T = 2.4              # base plate
RIM_R = 6.0               # the plates reach this far past the pin middles; also their corner radius
EAR_W, EAR_L = 22.0, 14.0  # ears to hold: width, and how far they stand out
EAR_R = 5.0
PIN_D = 6.0               # pin, straight part
PIN_FOOT = 1.5            # 45 degree cone where the pin meets the base
TAPER = 0.14              # the tip gets this much thinner (across) for each mm of height: 4 degrees a side, holds itself
FRAME_T = 3.0
FRAME_IN = 5.0            # the window starts this far inside the line from pin to pin
HOLE_D = 5.2              # wedge fit: the frame stops where the tapered pin is as wide as the hole
HOLE_LEAD = 0.4           # bed-face chamfer of the hole
TIP_OVER = 3.0            # the pin tip stands this far above the frame
TIP_CHAMFER = 0.6
EDGE, EDGE_IN = 0.6, 0.55  # bevel of the outer edges (height, width), soft to fingers and film
WINDOW_R = 3.0
PLA = 1.24                # g/cm3
LAYER_BOND_MPA = 25.0     # strength between layers, typical low value, assumed: only for the estimate of the breaking push

LOW = (Align.CENTER, Align.CENTER, Align.MIN)
SEAT_Z = BASE_T + GAP + HOLE_LEAD                       # here the pin is HOLE_D across
CONE_Z = SEAT_Z - (PIN_D - HOLE_D) / TAPER              # the taper starts here
TIP_Z = BASE_T + GAP + FRAME_T + TIP_OVER
TIP_D = PIN_D - TAPER * (TIP_Z - CONE_Z)
PINS = {
    "square": [(-SIDE / 2, -SIDE / 2), (SIDE / 2, -SIDE / 2), (SIDE / 2, SIDE / 2), (-SIDE / 2, SIDE / 2)],
    "triangle": [(-SIDE / 2, -SIDE / (2 * math.sqrt(3))), (SIDE / 2, -SIDE / (2 * math.sqrt(3))), (0.0, SIDE / math.sqrt(3))],
}
EAR_Y = {"square": 0.0, "triangle": -SIDE / (2 * math.sqrt(3)) + EAR_W / 2 - RIM_R}
EAR_IN = {"square": SIDE / 2, "triangle": SIDE / 2 - 8.0}  # how far in the ear starts, so that it is one piece with the plate

_spec = importlib.util.spec_from_file_location("ma_plus_3_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def pin_d(z):
    """width of a pin at height z above the bed"""
    return PIN_D if z <= CONE_Z else PIN_D - TAPER * (z - CONE_Z)


def outline(kind, grow):
    """the shape through the pin middles, grown (or shrunk) all round, with round corners when grown"""
    poly = Polygon(*PINS[kind], align=None)
    return offset(poly, grow) if grow > 0 else offset(poly, grow, kind=Kind.INTERSECTION)


def soften(body):
    """bevel the outer edges of the bottom and the top face, a little steeper than 45 degrees"""
    for i in (0, -1):
        face = body.faces().sort_by(Axis.Z)[i]
        body = chamfer(face.outer_wire().edges(), EDGE_IN, EDGE, reference=face)
    return body


def base(kind):
    sk = outline(kind, RIM_R)
    for s in (-1, 1):
        x0, x1 = EAR_IN[kind], SIDE / 2 + RIM_R + EAR_L
        sk += Pos(s * (x0 + x1) / 2, EAR_Y[kind]) * RectangleRounded(x1 - x0, EAR_W, EAR_R)
    body = soften(extrude(sk, BASE_T))
    for x, y in PINS[kind]:
        body += Pos(x, y, BASE_T) * Cone(PIN_D / 2 + PIN_FOOT, PIN_D / 2, PIN_FOOT, align=LOW)
        body += Pos(x, y, BASE_T) * Cylinder(PIN_D / 2, CONE_Z - BASE_T, align=LOW)
        top = TIP_Z - TIP_CHAMFER
        body += Pos(x, y, CONE_Z) * Cone(PIN_D / 2, pin_d(top) / 2, top - CONE_Z, align=LOW)
        body += Pos(x, y, top) * Cone(pin_d(top) / 2, pin_d(top) / 2 - TIP_CHAMFER, TIP_CHAMFER, align=LOW)
    return body


def frame(kind):
    body = soften(extrude(outline(kind, RIM_R), FRAME_T))
    win = outline(kind, -FRAME_IN)
    cut = extrude(win, FRAME_T)
    cut = fillet(cut.edges().filter_by(Axis.Z), WINDOW_R)
    body -= cut
    for x, y in PINS[kind]:
        body -= Pos(x, y, FRAME_T / 2) * Cylinder(HOLE_D / 2, 2 * FRAME_T)
        body -= Pos(x, y, 0) * Cone(HOLE_D / 2 + HOLE_LEAD, HOLE_D / 2, HOLE_LEAD, align=LOW)
    return body


def frame_z(d_pin=0.0, d_hole=0.0):
    """height of the frame's underside when it is wedged; d_pin, d_hole: printing errors across"""
    return CONE_Z + (PIN_D + d_pin - HOLE_D - d_hole) / TAPER - HOLE_LEAD


def board(kind, parts=None, lift=0.0):
    """posed parts of one assembled board, for the pictures: base on the table, frame wedged (lift: held above it)"""
    parts = parts or {"base": base(kind), "frame": frame(kind)}
    return {"base": parts["base"], "frame": Pos(0, 0, frame_z() + lift) * parts["frame"]}


def film_road(kind, turned=False):
    """the soap films seen from above, as pieces ((x, y), (x, y)) from pin middle to fork; answer: last page only"""
    if kind == "triangle":
        return [((x, y), (0.0, 0.0)) for x, y in PINS[kind]]
    b = SIDE / 2 - SIDE / (2 * math.sqrt(3))
    f = [(-b, 0.0), (b, 0.0)]
    r = [((x, y), f[0] if x < 0 else f[1]) for x, y in PINS[kind]] + [(f[0], f[1])]
    return [((p[1], p[0]), (q[1], q[0])) for p, q in r] if turned else r


def vol(x):
    return 0.0 if x is None else (x.volume if hasattr(x, "volume") else sum(s.volume for s in x))


def assembly_checks(P):
    tol, out = INTER_MACHINE_VARIATION_MM, {}
    for kind in PINS:
        b, f = P["base_" + kind], P["frame_" + kind]
        assert len(b.solids()) == 1 and len(f.solids()) == 1
        for x, y in PINS[kind]:                                        # holes are open, pins are solid, on the solids
            for z in (0.05, FRAME_T / 2, FRAME_T - 0.05):
                assert not f.is_inside((x, y, z)), "hole is blocked"
                assert not f.is_inside((x + HOLE_D / 2 - 0.05, y, z))
            for z in (0.5, BASE_T + 1, SEAT_Z, TIP_Z - 0.1):
                assert b.is_inside((x, y, z)), "pin is not solid"
        assert not f.is_inside((0, 0, FRAME_T / 2)), "window is closed"
        a = board(kind, {"base": b, "frame": f})
        out[f"overlap_{kind}_mm3"] = round(vol(a["base"] & a["frame"]), 3)
        assert out[f"overlap_{kind}_mm3"] < 1.0
        out[f"overlap_{kind}_pushed_1mm_mm3"] = round(vol(a["base"] & (Pos(0, 0, -1) * a["frame"])), 2)
        assert out[f"overlap_{kind}_pushed_1mm_mm3"] > 0.1, "the wedge does not stop the frame"
        lifted = board(kind, {"base": b, "frame": f}, TIP_Z)["frame"]  # goes on and comes off straight up
        assert vol(a["base"] & lifted) < 1e-6
        # every film piece runs inside the window or under the frame, clear of all other pins
        for p, q in film_road(kind):
            for i in range(1, 20):
                m = (p[0] + (q[0] - p[0]) * i / 20, p[1] + (q[1] - p[1]) * i / 20)
                for c in PINS[kind]:
                    assert c == p or math.dist(m, c) > PIN_D, "a film touches another pin"
    # wedge fit at the worst sizes: both parts 0.15 off, in opposite directions
    hs = {k: round(frame_z(*v), 2) for k, v in {"nominal": (0, 0), "tight": (tol, -tol), "loose": (-tol, tol), "pin_only": (tol, 0)}.items()}
    out["film_height_mm"] = {k: round(v - BASE_T, 2) for k, v in hs.items()}
    out["pin_tip_above_frame_mm"] = {k: round(TIP_Z - v - FRAME_T, 2) for k, v in hs.items()}
    assert abs(hs["nominal"] - BASE_T - GAP) < 1e-6
    assert min(out["film_height_mm"].values()) >= 15 and min(out["pin_tip_above_frame_mm"].values()) >= 0.5
    assert hs["loose"] + HOLE_LEAD > CONE_Z, "a loose frame slides past the taper"
    out["wedge_half_angle_deg"] = round(math.degrees(math.atan(TAPER / 2)), 2)
    out["pin_tip_across_mm"] = round(TIP_D, 2)
    out["lead_in_play_mm"] = round(HOLE_D - (pin_d(TIP_Z - TIP_CHAMFER) - 2 * TIP_CHAMFER), 2)
    out["frame_wall_at_hole_mm"] = round(RIM_R - EDGE - HOLE_D / 2, 2)
    assert out["frame_wall_at_hole_mm"] >= 1.6
    # breaking push on a pin tip, sideways, at the straight part just above the foot cone (model estimate)
    arm = TIP_Z - BASE_T - PIN_FOOT
    out["pin_break_push_N"] = round(LAYER_BOND_MPA * math.pi * PIN_D ** 3 / 32 / arm, 1)
    out["loose_pin_would_be_mm"] = round(TIP_Z - BASE_T, 1)
    out["raised_load"] = "none: the frame weighs a few grams, wedges on every pin and is lifted by the base"
    out["water_depth_to_cover_mm"] = round(BASE_T + max(out["film_height_mm"].values()) + FRAME_T, 1)
    out["board_length_mm"] = SIDE + 2 * (RIM_R + EAR_L)
    out["solid_g"] = {k: round(v.volume * PLA / 1000, 1) for k, v in P.items()}
    return out


NAMES = {
    "base_triangle": ("triangle base", "flat plate with three pins and two ears; the films stand on it", "flat side down, pins up"),
    "frame_triangle": ("triangle frame", "holds the cling film that is the clear top", "flat, as exported (chamfered side of the holes down)"),
    "base_square": ("square base", "flat plate with four pins and two ears; the films stand on it", "flat side down, pins up"),
    "frame_square": ("square frame", "holds the cling film that is the clear top", "flat, as exported (chamfered side of the holes down)"),
}


def main():
    import trimesh
    P = {n: (base if n.startswith("base") else frame)(n.split("_")[1]) for n in NAMES}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    for k, v in (("side", SIDE), ("gap", GAP), ("pin_d", PIN_D)):
        assert abs(MODEL.INPUTS[k]["value"] - v) < 1e-9, f"model.py INPUTS differ from the CAD: {k}"
    bbox = {}
    for n, s in P.items():
        m = trimesh.load(export_part(s, os.path.join(HERE, "out"), n), force="mesh")
        bbox[n] = [round(float(x), 1) for x in m.bounds[1] - m.bounds[0]]
    length = lambda road: sum(math.dist(p, q) for p, q in road)
    fk, tr = film_road("square"), film_road("triangle")
    assert abs(length(fk) - MODEL.forks(SIDE)) < 1e-6 and abs(length(tr) - MODEL.fork3(SIDE)) < 1e-6
    t = MODEL.table()
    main_row = t[MODEL.ARR[0][0]]
    assert main_row["shape"] >= 0.95 and main_row["five"] >= 0.9
    r = lambda v: round(v, 1)
    # depth_cm: 2 litres and 200 ml in the widest bowl, 25 cm across, stand 4.5 cm deep; the card asks for "at least 4"
    orc = {"pin_to_pin_mm": SIDE, "film_height_mm": GAP, "road3_film_mm": r(length(tr)), "road3_two_sides_mm": 2 * SIDE,
           "road4_film_mm": r(length(fk)), "road4_three_sides_mm": 3 * SIDE, "road4_x_mm": r(2 * SIDE * math.sqrt(2)),
           "road4_four_sides_mm": 4 * SIDE, "bridge_mm": r(math.dist(*fk[-1])), "long_piece_mm": r(math.dist(*fk[0])), "angle_deg": 120,
           "drawing_fork_7mm_off_mm": r(MODEL.forks(SIDE, 7.0)),
           "homes": dict(zip(("chosen", "pins_40_mm", "loose_film"), t.values())),
           "water_l": 2, "soap_ml": 200, "depth_cm": round(2.2e6 / (math.pi * 125 ** 2) / 10 - 0.5),
           "road4_film_cm": round(length(fk) / 10), "road4_three_sides_cm": round(3 * SIDE / 10), "depth_needed_mm": chk["water_depth_to_cover_mm"], "board_length_mm": chk["board_length_mm"]}
    print(json.dumps(orc))
    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(q), 2) for q in xyz], "face": face})
    for kind in PINS:
        b, fr = "base_" + kind, "frame_" + kind
        for i, (x, y) in enumerate(PINS[kind], 1):
            f(b, f"pin_{i}_tip", (x, y, TIP_Z), "tip of the pin, above the frame when the board is together")
            f(b, f"pin_{i}_foot", (x, y, BASE_T), "where the pin stands on the base")
            f(fr, f"hole_{i}", (x, y, FRAME_T), "hole for a pin, top side; also used to draw the dots")
        for s, w in ((-1, "left"), (1, "right")):
            f(b, f"ear_{w}", (s * (SIDE / 2 + RIM_R + EAR_L / 2), EAR_Y[kind], BASE_T), "ear: thumb on top, fingers below")
        f(b, "base_middle", (0, 0, BASE_T), "top of the base, middle")
        f(fr, "window_middle", (0, 0, 0), "middle of the clear top: the cling film lies under the frame")
        f(fr, "bar_front", (0, PINS[kind][0][1] - (RIM_R - FRAME_IN) / 2, FRAME_T), "front bar of the frame, top side: the cling film is folded up over it and taped")
    pp, rows = [], {}
    for n, (nm, role, face) in NAMES.items():
        pp.append({"id": n, "name": nm, "qty": 1, "bbox_mm": bbox[n], "min_wall_mm": BASE_T if n.startswith("base") else chk["frame_wall_at_hole_mm"],
                   "role": role, "load_path": False, "small": False, "marks": [], "print_face": face})
        rows[n] = [nm, "1", face]
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
