#!/usr/bin/env python3
"""OP-2 Infinite Patterns: parametric parts (build123d). An open V of two foil-wrapped printed mirrors held upright by a
slotted stand that stands on the drawing paper.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-228): no outside geometry and
no outside numbers. No pin, gear or hole of the MC-1 standard is used (nothing turns or snaps here).
Run:  .venv/bin/python experiments/OP-2/cad/op_2.py

World axes (the built stand, also its print orientation): z up from the paper (= the bed), the corner of the V at the
origin O. Slot A runs along +x; slot 90 along +y; slots 60 and 45 along their angles from +x. Every slot holds its mirror
on the OUTER side of its ray, so the foil face of each mirror lies on the ray and the two foil faces meet at O.
A small solid block in the quarter behind O (x < 0, y < 0) is the end stop: mirror A's end and mirror 90's end rest flat
on it; a mirror in slot 60 or 45 rests on its corner edge with the foil-side corner, so in every slot the foil edge stops
at O.
"""
import json
import math
import os
import subprocess
import sys

from build123d import (Align, Box, Cylinder, Plane, Polygon, Pos, Rot, extrude, chamfer, Axis)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- mirror (printed plate, foil wrapped round it in the session) ----------------
MIRROR_L = 90.0          # along the slot, from the corner outwards
MIRROR_H = 80.0          # standing height. Was 55 (run 5 stage 2A); raised to 80 in revision s2a2-r5-OP-2 so that "one eye just
                         # above the tops of the mirrors" is itself the eye position where every copy shows (sight-line check below):
                         # with 55 the window was 8-10 cm up, 2.5-4.5 cm above the tops, which a child cannot judge
MIRROR_T = 2.0           # plate thickness (the mating section of every slot)
MIRROR_CH = 0.4          # first-layer chamfer round the bed face, and the same on the top face: the lead-in into a slot
WRAP_ALLOW = 0.10        # foil on the front + foil and tape on the back, added to the plate: assumed, NOT VERIFIED (foil about 0.016 mm a layer, tape about 0.05 mm)
WRAP_MIN, WRAP_MAX = 0.05, 0.15   # range of that stack checked in assembly_checks(): assumed, NOT VERIFIED
FOLD = 5.0               # foil folded over each short end of the mirror (foil piece = MIRROR_L + 2 x FOLD long)
WRAP_BACK = 35.0         # foil round both long edges onto the back (foil piece = MIRROR_H + WRAP_BACK wide)
# ---------------- slots (the fit) ----------------
SLOT_CLEAR = 0.40        # free / sliding: slot over the bare 2.0 mm plate (+0.30 over the wrapped mirror at WRAP_ALLOW)
SLOT_CLEAR_L = SLOT_CLEAR + 0.15   # stand L: the adjustable feature, 0.15 mm wider ("a mirror will not go in")
SLOT_FLOOR = 1.6         # floor under every slot (the mirror's bottom edge rests on it; it ties the walls together: load-bearing rule 1.6)
SLOT_CH = 0.4            # lead-in chamfer on the top edges of every slot (edge that enters the slot)
STAND_H = 12.0           # stand height: slot depth = STAND_H - SLOT_FLOOR
R_SLOT = 40.0            # slot length from the corner O to the stand's rim along slot A and slot 90
WALL_OUT = 2.0           # wall outside slot A and outside slot 90 (holds the mirror: load-bearing rule 1.6)
WALL_MIN = 1.6           # thinnest wall left between two slots: where the walls between slots would be thinner, they are cut away (pocket)
FOOT_W = 12.0            # foot outside slot A and outside slot 90 (behind the mirrors, out of sight): widens the base against tipping
FOOT_T = 2.0             # foot thickness
TIP_R = 3.0              # the sharp 45-degree tip of the wall between slot A and slot 45 is cut back to this radius from O
ANGLES = (90.0, 60.0, 45.0)   # the slots for the second mirror, degrees from slot A (the experiment's one variable)
# ---------------- marks (cut into the top face) ----------------
MARK_H = 5.0             # cap height of the slot labels and the size letter (>= 3 mm); stroke 0.7 mm (cadlib default)
MARK_D = 0.8             # cut depth (>= 0.6 mm)
DIGIT_GAP = 1.4          # land between the two figures of a label (cadlib's own gap would be 0.9 mm: under the 1.2 mm wall rule)
MARK_GAP = 1.8           # land from a slot's top edge to its label (1.4 mm left after the slot's lead-in chamfer)
# each label: (slot angle, side of the slot it sits on: "V" = inside the V, next to the foil face; "out" = the other side,
# radius of its middle from O). Slot 60's own V side is the narrow wall to slot 45, so "60" sits on its other side, nearer
# O than "90", which shares that wide wall.
LABELS = {"A": (0.0, "V", 34.0), "45": (45.0, "V", 34.0), "60": (60.0, "out", 26.0), "90": (90.0, "V", 34.0)}
SIZE_R, SIZE_ANG = 20.0, 22.5   # where the size letter M / L sits (between slot A and slot 45)
# ---------------- where the child looks and draws (sight-line check, model.sight_mask) ----------------
ARROW_R = 65.0           # the real arrow's middle, on the V's middle line, re-centred for every slot: halfway from the stand's round
                         # edge (about 39 mm) to the mirrors' far ends (90 mm)
ARROW_LEN = 20.0         # the arrow, about 2 cm, drawn across the V
EYE_ABOVE_TOP = 13.4     # the stated eye: one eye just above the mirror tops (about 1 cm over them): 95 mm above the paper
EYE_PAST_END = 20.0      # ... and about 2 cm past the mirrors' far ends, on the V's middle line: 110 mm from the corner
EYE_WINDOW_H = (85.0, 110.0)     # heights checked (mm above the paper): from level with the tops to about 3 cm over them
EYE_WINDOW_R = (95.0, 130.0)     # distances checked (mm from the corner): 0.5 to 4 cm past the ends
EYE_WINDOW_SIDE = 15.0           # and up to this far off the middle line
EYE_WINDOW_SHARE = 0.90          # share of the window that must show 4 / 6 / 8 (asserted)
MOUTH_IN = 1.0           # features.json only: the slot-mouth point sits this far inside the rim
EPS = 0.01
RHO_PLA = 1.24

E_OUT = None             # set by geometry(): SLOT_W + WALL_OUT, the size of the end-stop block behind O


def slot_w(variant="M"):
    return MIRROR_T + (SLOT_CLEAR_L if variant == "L" else SLOT_CLEAR)


def r_pocket():
    """radius from O inside which the wall between slot 45 and slot 60 is thinner than WALL_MIN (stand L, the wider slot)."""
    return (slot_w("L") + WALL_MIN) / math.sin(math.radians(ANGLES[1] - ANGLES[2])) + 0.5


def _u(a):
    a = math.radians(a)
    return (math.cos(a), math.sin(a))


def _side(a):
    """+1: the slot lies counter-clockwise of its ray (slots 90, 60, 45); -1: clockwise (slot A). Either way it lies on
    the side away from the V, so the foil face is on the ray."""
    return -1.0 if a == 0.0 else 1.0


def _n(a):            # outer side of the slot at angle a: the side away from the V, where the plate's body lies
    s, r = _side(a), math.radians(a)
    return (-s * math.sin(r), s * math.cos(r))


def _strip(a, w, s0, s1):
    """plan polygon of a slot along the ray at angle a: from s0 to s1 along the ray, width w on its outer side."""
    u, n = _u(a), _n(a)
    pts = [(u[0] * s0, u[1] * s0), (u[0] * s1, u[1] * s1),
           (u[0] * s1 + n[0] * w, u[1] * s1 + n[1] * w), (u[0] * s0 + n[0] * w, u[1] * s0 + n[1] * w)]
    return pts


def _prism(pts, z0, h):
    area2 = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area2 < 0:            # counter-clockwise outline, so the face normal is +Z and the prism goes up from z0
        pts = list(reversed(pts))
    return Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), amount=h)


def _sector(r, a0, a1, n=24):
    pts = [(0.0, 0.0)] + [(r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                           r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return pts


def outline_pts(variant="M"):
    """the stand in plan: a quarter disc centred behind O at (-E, -E), so its straight edges are the outer walls of
    slot A and slot 90 and its corner block is the end stop."""
    e = slot_w(variant) + WALL_OUT
    rq = R_SLOT + e
    n = 48
    return [(-e, -e)] + [(-e + rq * math.cos(math.radians(90 * i / n)), -e + rq * math.sin(math.radians(90 * i / n)))
                         for i in range(n + 1)], e, rq


def rim_r(a, variant="M"):
    """distance from O along the ray at angle a to the stand's round rim (circle of radius R_SLOT + E about (-E, -E))."""
    e = slot_w(variant) + WALL_OUT
    rq = R_SLOT + e
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    b = e * (c + s)
    return -b + math.sqrt(b * b - (2 * e * e - rq * rq))


def foot_pts(variant="M"):
    """the L-shaped foot behind both outer walls, from the corner block out to the rim of slot A and slot 90."""
    e = slot_w(variant) + WALL_OUT
    f = e + FOOT_W
    return [(-f, -f), (R_SLOT, -f), (R_SLOT, -e), (-e, -e), (-e, R_SLOT), (-f, R_SLOT)]


def slot_cut(a, variant="M"):
    """one slot as a solid to subtract: floor at SLOT_FLOOR, open at the top and at the rim, with the lead-in chamfer."""
    w = slot_w(variant)
    far = R_SLOT + 20.0
    body = _prism(_strip(a, w, 0.0, far), SLOT_FLOOR, STAND_H)
    # lead-in: a 45-degree V along the top edges, SLOT_CH each side
    u, n = _u(a), _n(a)
    cx, cy = u[0] * far / 2 + n[0] * w / 2, u[1] * far / 2 + n[1] * w / 2
    side = (w / 2 + SLOT_CH) * math.sqrt(2)   # a square turned 45 degrees: SLOT_CH wider than the slot at the top, the slot's width SLOT_CH down
    lead = Pos(cx, cy, STAND_H) * Rot(0, 0, a) * Rot(45, 0, 0) * Box(far, side, side)
    return body + lead


def stand(variant="M"):
    pts, e, rq = outline_pts(variant)
    s = _prism(pts, 0.0, STAND_H)
    s += _prism(foot_pts(variant), 0.0, FOOT_T)
    s -= slot_cut(0.0, variant)
    for a in ANGLES:
        s -= slot_cut(a, variant)
    # pocket: the walls between slots 45, 60 and 90 are cut away where thinner than WALL_MIN (near O)
    s -= _prism(_sector(r_pocket(), ANGLES[2], ANGLES[0]), SLOT_FLOOR, STAND_H)
    # blunt tip of the wall between slot A and slot 45
    s -= _prism(_sector(TIP_R, -1.0, ANGLES[2] + 1.0), SLOT_FLOOR, STAND_H)
    # marks: the slot labels, reading outwards along their slots, and the size letter
    for lab in LABELS:
        s -= label_cut(lab, variant)
    u = _u(SIZE_ANG)
    s -= Pos(u[0] * SIZE_R, u[1] * SIZE_R, STAND_H - MARK_D) * Rot(0, 0, SIZE_ANG - 90) * extrude(
        stroke_text(variant, height=MARK_H), amount=MARK_D + 1)
    return s


def _glyph_w(ch):
    from cadlib import _glyphs
    return _glyphs()[ch][0] * MARK_H


def label_len(lab):
    return sum(_glyph_w(c) for c in lab) + DIGIT_GAP * (len(lab) - 1)


def label_pos(lab, variant="L"):
    """middle of a slot label in plan (x, y): MARK_GAP + half the cap height from the slot's top edge, on the side LABELS
    gives (the wider stand L is used, so both stands have the label in the same place)."""
    a, side, r = LABELS[lab]
    u, n = _u(a), _n(a)
    off = MARK_GAP + MARK_H / 2
    if side == "V":
        d = (-n[0] * off, -n[1] * off)
    else:
        w = slot_w(variant)
        d = (n[0] * (w + off), n[1] * (w + off))
    return (u[0] * r + d[0], u[1] * r + d[1])


def label_cut(lab, variant="M"):
    """the label cut MARK_D into the top face, figure by figure with DIGIT_GAP between them (cadlib stroke font)."""
    a = LABELS[lab][0]
    x, y = label_pos(lab)
    out, x0 = None, -label_len(lab) / 2
    for ch in lab:
        g = Pos(x0 + _glyph_w(ch) / 2, 0, 0) * extrude(stroke_text(ch, height=MARK_H), amount=MARK_D + 1)
        out = g if out is None else out + g
        x0 += _glyph_w(ch) + DIGIT_GAP
    return Pos(x, y, STAND_H - MARK_D) * Rot(0, 0, a) * out


def mirror():
    m = Box(MIRROR_L, MIRROR_H, MIRROR_T, align=(Align.MIN, Align.MIN, Align.MIN))
    m = chamfer(m.edges().filter_by(Axis.Z, reverse=True), MIRROR_CH)
    return m


def mirror_posed(a, variant="M", wrap=0.0, s0=None):
    """the mirror standing in the slot at angle a: foil face on the ray (plate pushed against the slot's foil-side wall,
    the worst place for the end stop is checked separately), bottom edge on the slot floor, end at O."""
    w = slot_w(variant)
    t = MIRROR_T + wrap
    m = Box(MIRROR_L, t, MIRROR_H, align=(Align.MIN, Align.CENTER, Align.MIN))
    p0 = w / 2.0                       # middle of the slot, across
    s0 = 0.05 if s0 is None else s0
    return Rot(0, 0, a) * Pos(s0, _side(a) * p0, SLOT_FLOOR + EPS) * m


# ---------------------------------------------------------------------------------------------------------------
def _contains(mesh, pts):
    import numpy as np
    return mesh.contains(np.array(pts, dtype=float))


def wall_offset(mesh, a, r, z, lo=-0.8, hi=0.8):
    """bisect along the outer normal of the ray at angle a, at distance r from O and height z, for the foil-side wall of
    the slot: returns p where the solid ends (solid for p < wall, slot for p > wall)."""
    u, n = _u(a), _n(a)
    pt = lambda p: (u[0] * r + n[0] * p, u[1] * r + n[1] * p, z)
    assert _contains(mesh, [pt(lo)])[0] and not _contains(mesh, [pt(hi)])[0], (a, r)
    for _ in range(30):
        mid = (lo + hi) / 2
        if _contains(mesh, [pt(mid)])[0]:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def tip_push(stand_g, mirror_g, a, variant="M"):
    """least steady sideways push (N) at the top of a mirror that tips the built stand, over 72 directions.
    Support: the stand's foot and the far bottom corners of both mirrors (they rest on the paper). Hand statics."""
    from shapely.geometry import MultiPoint
    pts, e, rq = outline_pts(variant)
    sup = list(pts) + foot_pts(variant)
    for ang in (0.0, a):
        u, n = _u(ang), _n(ang)
        w = slot_w(variant)
        for p in (0.0, w):
            sup.append((u[0] * MIRROR_L + n[0] * p, u[1] * MIRROR_L + n[1] * p))
    hull = MultiPoint(sup).convex_hull
    # centre of mass in plan
    from shapely.geometry import Polygon as SP
    from shapely.ops import unary_union
    cs = unary_union([SP(pts), SP(foot_pts(variant))]).centroid   # plan centroid of the stand (a fair stand-in for its centre of mass)
    ms = []
    for ang in (0.0, a):
        u = _u(ang)
        ms.append((u[0] * MIRROR_L / 2, u[1] * MIRROR_L / 2))
    M = stand_g + 2 * mirror_g
    cx = (stand_g * cs.x + mirror_g * (ms[0][0] + ms[1][0])) / M
    cy = (stand_g * cs.y + mirror_g * (ms[0][1] + ms[1][1])) / M
    h = SLOT_FLOOR + MIRROR_H
    hp = list(hull.exterior.coords)
    best = None
    for k in range(72):
        d = (math.cos(2 * math.pi * k / 72), math.sin(2 * math.pi * k / 72))
        arm = max(px * d[0] + py * d[1] for px, py in hp) - (cx * d[0] + cy * d[1])
        f = M / 1000 * 9.81 * arm / h
        if best is None or f < best[0]:
            best = (f, math.degrees(math.atan2(d[1], d[0])))
    return {"least_push_N": round(best[0], 2), "direction_deg": round(best[1], 0), "push_height_mm": round(h, 1),
            "mass_g": round(M, 1), "com_xy_mm": [round(cx, 1), round(cy, 1)]}


def assembly_checks(out_dir):
    import numpy as np
    import trimesh
    res = {}
    # 1. mating: slot over the mirror, nominal and +-0.15 on the printed slot and on the printed plate
    rows = {}
    for v in ("M", "L"):
        w = slot_w(v)
        rows[v] = {"slot_mm": round(w, 2)}
        for dw, dm, tag in ((0, 0, "nominal"), (-0.15, 0, "slot_-0.15"), (0, 0.15, "plate_+0.15"), (-0.15, 0.15, "both")):
            rows[v][tag] = round(w + dw - (MIRROR_T + dm) - WRAP_ALLOW, 3)
        rows[v]["wrapped_nominal_min_wrap"] = round(w - MIRROR_T - WRAP_MIN, 3)
        rows[v]["wrapped_nominal_max_wrap"] = round(w - MIRROR_T - WRAP_MAX, 3)
    assert rows["M"]["nominal"] >= SLOT_CLEAR - WRAP_ALLOW - 1e-9
    assert rows["M"]["slot_-0.15"] > 0 and rows["M"]["plate_+0.15"] > 0, rows
    assert rows["L"]["both"] > 0, rows          # the worst print still takes the mirror in stand L
    assert rows["M"]["wrapped_nominal_max_wrap"] > 0
    res["slot_clearance_mm"] = rows
    # 2. slots on the exported solids; 5. the angles measured on them
    meas = {}
    for v, name in (("M", "stand"), ("L", "stand_L")):
        mesh = trimesh.load(os.path.join(out_dir, name + ".stl"), force="mesh")
        w = slot_w(v)
        zc = (SLOT_FLOOR + STAND_H - SLOT_CH) / 2
        ang = {}
        for a in (0.0,) + ANGLES:
            r_in = max(r_pocket(), TIP_R) + 3.0 if a != ANGLES[0] else r_pocket() + 3.0
            r_out = R_SLOT - 6.0
            # inside the slot: not solid; the wall on each side: solid (positive retention sideways); the floor: solid
            u, n = _u(a), _n(a)
            for r in (r_in, r_out):
                c = (u[0] * r + n[0] * w / 2, u[1] * r + n[1] * w / 2)
                assert not _contains(mesh, [(c[0], c[1], zc)])[0], (name, a, r, "slot not open")
                assert _contains(mesh, [(c[0], c[1], SLOT_FLOOR / 2)])[0], (name, a, r, "no floor")
                if a not in (ANGLES[1],) or r > r_pocket():
                    outer = (u[0] * r + n[0] * (w + 0.5), u[1] * r + n[1] * (w + 0.5), zc)
                    inner = (u[0] * r - n[0] * 0.5, u[1] * r - n[1] * 0.5, zc)
                    assert _contains(mesh, [inner])[0], (name, a, r, "no foil-side wall")
                    assert _contains(mesh, [outer])[0], (name, a, r, "no outer wall")
            p1 = wall_offset(mesh, a, r_in, zc)
            p2 = wall_offset(mesh, a, r_out, zc)
            ang[a] = a + _side(a) * math.degrees(math.atan2(p2 - p1, r_out - r_in))
            # slot width measured on the solid at r_out
            q = lambda p: (u[0] * r_out + n[0] * p, u[1] * r_out + n[1] * p, zc)
            lo, hi = w - 0.8, w + 0.8
            for _ in range(30):
                mid = (lo + hi) / 2
                if _contains(mesh, [q(mid)])[0]:
                    hi = mid
                else:
                    lo = mid
            meas.setdefault(name, {})[f"slot_{int(a) if a else 'A'}_width_mm"] = round((lo + hi) / 2 - p2, 3)
        # end stop: solid behind O on the line of slot A and slot 90, at the end of each slot
        for pt in ((-0.5, -0.5 * w, zc), (-0.5 * w, -0.5, zc), (-1.0, -1.0, zc)):
            assert _contains(mesh, [pt])[0], (name, "end stop", pt)
        meas.setdefault(name, {})["angles_deg"] = {("A" if a == 0 else str(int(a))): round(x, 3) for a, x in ang.items()}
        for a in ANGLES:
            got = ang[a] - ang[0.0]
            assert abs(got - a) < 0.1, (name, a, got)
    res["measured_on_solids"] = meas
    for name in ("stand", "stand_L"):
        for k, val in meas[name].items():
            if k.endswith("width_mm"):
                vv = "L" if name == "stand_L" else "M"
                assert abs(val - slot_w(vv)) < 0.05, (name, k, val)
    # 3. posed assembly: mirror in slot A and one in each slot, wrapped at the largest stack; no overlaps
    st = stand("M")
    poses = {}
    for a in ANGLES:
        m1 = mirror_posed(0.0, "M", WRAP_MAX)
        m2 = mirror_posed(a, "M", WRAP_MAX)
        v1 = (st & m1).volume
        v2 = (st & m2).volume
        v12 = (m1 & m2).volume
        assert v1 < 1.0 and v2 < 1.0 and v12 < 1.0, (a, v1, v2, v12)
        poses[str(int(a))] = {"stand_mirrorA_mm3": round(v1, 3), "stand_mirror2_mm3": round(v2, 3), "mirrors_mm3": round(v12, 3)}
    res["posed_overlap_mm3"] = poses
    # end stop and the gap where the foil faces meet: the plate can sit anywhere across its slot; pushed in, its foil-side
    # corner stops on the block's corner at O. Worst gap = the free play across the slot (plate against the outer wall).
    gaps = {}
    for v in ("M", "L"):
        play = slot_w(v) - MIRROR_T - WRAP_MIN
        gaps[v] = round(play, 2)
    res["vertex_gap_worst_mm"] = gaps
    # mirror retention: lean in the slot (free play over the slot depth)
    depth = STAND_H - SLOT_FLOOR
    res["mirror_lean_deg"] = {v: round(math.degrees(math.atan((slot_w(v) - MIRROR_T - WRAP_ALLOW) / depth)), 2) for v in ("M", "L")}
    res["mirror_top_shift_mm"] = {v: round(MIRROR_H * math.tan(math.radians(res["mirror_lean_deg"][v])), 1) for v in ("M", "L")}
    # 5. the counts, by the child's procedure on the model: images of the real arrow (marked with a dot) in two mirrors at
    # the measured angle, counted once round the circle from the dot (orbit of the point under both reflections)
    counts = {}
    for a in ANGLES:
        got = meas["stand"]["angles_deg"][str(int(a))] - meas["stand"]["angles_deg"]["A"]
        counts[int(a)] = image_count(got)
        assert counts[int(a)] == round(360 / a), (a, counts)
    res["counts"] = counts
    # 5b. sight line (revision s2a2-r5-OP-2): the copies a child can actually see from the booklet's eye position, against
    # the real mirror heights, the stand that hides the mirrors' feet, and the mirrors' ends (model.sight_mask)
    res["sight"] = sight_check(meas["stand"]["angles_deg"])
    # 7. mass sanity
    cm = {}
    for name, vol in (("stand", stand("M").volume), ("mirror", mirror().volume), ("stand_L", stand("L").volume)):
        d = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check_mesh.py"), os.path.join(out_dir, name + ".stl"),
                                       "--json"], capture_output=True, text=True).stdout)
        cm[name] = {"est_g": d["est_grams"], "solid_g": round(vol / 1000 * RHO_PLA, 1)}
        assert d["est_grams"] >= 0.25 * vol / 1000 * RHO_PLA, (name, cm[name])
    res["mass_g"] = cm
    # 8. tipping (hand statics): least push at the top of a mirror
    res["tipping"] = {str(int(a)): tip_push(cm["stand"]["est_g"], cm["mirror"]["est_g"], a) for a in ANGLES}
    return res


def sight_geom(variant="M"):
    e = slot_w(variant) + WALL_OUT
    return {"mirror_l": MIRROR_L, "mirror_h": MIRROR_H, "slot_floor": SLOT_FLOOR, "stand_h": STAND_H, "stand_e": round(e, 3),
            "stand_rq": round(R_SLOT + e, 3), "arrow_r": ARROW_R, "arrow_len": ARROW_LEN}


def eye_xyz():
    return SLOT_FLOOR + MIRROR_H + EYE_ABOVE_TOP, MIRROR_L + EYE_PAST_END


def sight_check(angles_deg):
    """counts seen from the stated eye (both stands), the window around it, and the eye positions the booklet must not use."""
    sys.path.insert(0, os.path.join(HERE, ".."))
    import importlib
    model = importlib.import_module("model")
    eh, er = eye_xyz()
    out = {"eye_mm": {"height_above_paper": round(eh, 1), "from_corner_along_middle_line": round(er, 1),
                      "above_mirror_tops": EYE_ABOVE_TOP, "past_mirror_ends": EYE_PAST_END},
           "arrow_mm": {"from_corner_on_middle_line": ARROW_R, "length_across_V": ARROW_LEN},
           "mirror_top_above_paper_mm": SLOT_FLOOR + MIRROR_H}
    for v in ("M", "L"):
        g = sight_geom(v)
        got = {}
        for a in ANGLES:
            ang = angles_deg[str(int(a))] - angles_deg["A"]
            got[int(a)] = model.sight_count(ang, eh, er, 0.0, g)
            assert got[int(a)] == round(360 / a), ("sight line, stated eye", v, a, got)
        out["seen_stated_eye_" + v] = got
    g = sight_geom("M")
    ok = tot = 0
    worst = []
    for h in range(int(EYE_WINDOW_H[0]), int(EYE_WINDOW_H[1]) + 1, 5):
        for r in range(int(EYE_WINDOW_R[0]), int(EYE_WINDOW_R[1]) + 1, 5):
            for sd in (-EYE_WINDOW_SIDE, 0.0, EYE_WINDOW_SIDE):
                c = [model.sight_count(a, h, r, sd, g) for a in ANGLES]
                tot += 1
                if c == [round(360 / a) for a in ANGLES]:
                    ok += 1
                else:
                    worst.append({"h": h, "r": r, "side": sd, "seen": c})
    share = ok / tot
    assert share >= EYE_WINDOW_SHARE, ("sight-line window", share, worst[:5])
    out["window"] = {"height_mm": list(EYE_WINDOW_H), "from_corner_mm": list(EYE_WINDOW_R), "off_middle_line_mm": EYE_WINDOW_SIDE,
                     "positions": tot, "all_copies_seen": ok, "share": round(share, 3), "misses": worst}
    # the arrow NOT re-centred (left where it was for slot 45, 22.5 degrees from mirror A)
    out["seen_arrow_not_recentred"] = {int(a): model.sight_count(a, eh, er, 0.0, g, arrow_phi=math.radians(22.5)) for a in ANGLES}
    # eye positions the booklet must not use (for the record; not asserted)
    out["seen_other_eyes"] = {name: {"height_mm": h, "from_corner_mm": r, "seen": {int(a): model.sight_count(a, h, r, 0.0, g) for a in ANGLES}}
                              for name, h, r in (("ruler-length (30 cm) above the paper", 300.0, er),
                                                 ("15 cm above the paper", 150.0, er),
                                                 ("5 cm above the paper, below the mirror tops", 50.0, er),
                                                 ("just above the tops, 10 cm past the ends", eh, MIRROR_L + 100.0))}
    # the old 55 mm mirrors from the same eye, for the record
    out["seen_stated_eye_with_55mm_mirrors"] = {int(a): model.sight_count(a, eh, er, 0.0, dict(g, mirror_h=55.0)) for a in ANGLES}
    return out


def image_count(angle_deg, real=(0.62,)):
    """arrows seen: the real arrow and its images in two mirrors on the rays 0 and angle_deg through O. The real arrow is
    placed at the middle of the V (polar angle angle/2, radius 60 mm); every image is the real point reflected in the
    mirror lines again and again; images are counted round the circle once (distinct positions)."""
    a = math.radians(angle_deg)
    r0 = 60.0
    p0 = (r0 * math.cos(a / 2 * real[0] * 1.45), r0 * math.sin(a / 2 * real[0] * 1.45))   # a little off the bisector (0.9 of half the angle), as a child draws

    def refl(p, th):
        c, s = math.cos(2 * th), math.sin(2 * th)
        return (c * p[0] + s * p[1], s * p[0] - c * p[1])
    seen = {(round(p0[0], 3), round(p0[1], 3))}
    front = [p0]
    while front:
        nxt = []
        for p in front:
            for th in (0.0, a):
                q = refl(p, th)
                k = (round(q[0], 3), round(q[1], 3))
                if k not in seen and len(seen) < 100:
                    seen.add(k)
                    nxt.append(q)
        front = nxt
    return len(seen)


def label_points():
    return {lab: label_pos(lab) for lab in LABELS}


def _mesh_check(out_dir, name):
    return json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check_mesh.py"), os.path.join(out_dir, name + ".stl"),
                                      "--json"], capture_output=True, text=True).stdout)


def write_outputs(out_dir, res):
    """parts.json, oracle.json and features.json for the other stages (names and counts equal contract.json)."""
    mc = {n: _mesh_check(out_dir, n) for n in ("stand", "stand_L", "mirror")}
    marks = [f"slot label {k} ({MARK_H:.0f} mm figures, cut {MARK_D} mm deep) beside slot {k}" for k in LABELS]
    parts = [
        {"id": "stand", "name": "stand", "qty": 1, "bbox_mm": mc["stand"]["bbox_mm"], "min_wall_mm": mc["stand"]["wall"]["p05_mm"],
         "role": "frame", "load_path": True, "small": False,
         "marks": marks + [f"size letter M ({MARK_H:.0f} mm, cut {MARK_D} mm deep) between slot A and slot 45"],
         "print_face": "flat underside (with the L-shaped foot) on the bed, slots open upwards"},
        {"id": "mirror", "name": "mirror", "qty": 2, "bbox_mm": mc["mirror"]["bbox_mm"], "min_wall_mm": mc["mirror"]["wall"]["p05_mm"],
         "role": "mirror backer", "load_path": False, "small": False, "marks": [],
         "print_face": f"flat, {MIRROR_L:.0f} x {MIRROR_H:.0f} face on the bed: this bed face carries the foil and faces into the V (a smooth plate gives a smoother face)"},
        {"id": "stand_L", "name": "stand L", "qty": 0, "bbox_mm": mc["stand_L"]["bbox_mm"], "min_wall_mm": mc["stand_L"]["wall"]["p05_mm"],
         "role": "frame", "load_path": True, "small": False, "variant": True,
         "marks": marks + [f"size letter L ({MARK_H:.0f} mm, cut {MARK_D} mm deep) between slot A and slot 45"],
         "print_face": "flat underside (with the L-shaped foot) on the bed, slots open upwards",
         "for": "a mirror will not go into a slot: every slot 0.15 mm wider"},
    ]
    json.dump(parts, open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    sys.path.insert(0, os.path.join(HERE, ".."))
    import importlib
    model = importlib.import_module("model")
    ins = {k: v["value"] for k, v in model.INPUTS.items()}
    got = res["measured_on_solids"]["stand"]["angles_deg"]
    meas_ang = {int(a): round(got[str(int(a))] - got["A"], 3) for a in ANGLES}
    inputs_match = all(abs(ins[k] - a) < 0.05 for k, a in zip(("angle_wide", "angle_mid", "angle_narrow"), ANGLES)) and \
        all(abs(meas_ang[int(a)] - a) < 0.05 for a in ANGLES) and \
        all(abs(ins[k] - v) < 0.05 for k, v in sight_geom("M").items())
    eh, er = eye_xyz()
    asum = {k: v["value"] for k, v in model.ASSUMPTIONS.items()}
    inputs_match = inputs_match and abs(asum["eye_h"] - eh) < 0.05 and abs(asum["eye_r"] - er) < 0.05
    cm = {}
    cmf = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cmf):
        cm = json.load(open(cmf)).get("summary", {})
    oracle = {
        "count_90": res["counts"][90], "count_60": res["counts"][60], "count_45": res["counts"][45],
        "mass": round(cm.get("total_grams", 2 * mc["mirror"]["est_grams"] + mc["stand"]["est_grams"])),
        "foil_piece": round((MIRROR_L + 2 * FOLD) / 10),
        "foil_piece_cm": [round((MIRROR_L + 2 * FOLD) / 10), round((MIRROR_H + WRAP_BACK) / 10)],
        "printed_g_estimate": cm.get("total_grams"), "printed_h_estimate": cm.get("total_hours"),
        "plates_220": cm.get("plates"),
        "evidence_rows": [{"slot": int(a), "angle_deg_measured": meas_ang[int(a)], "arrows_counted": res["counts"][int(a)],
                           "angle_x_arrows": round(meas_ang[int(a)] * res["counts"][int(a)])} for a in ANGLES],
        "profile_counting": ["start at the real arrow, the one between the mirrors", "go round the circle once",
                             "back at the real arrow: stop", "count again; a third time if the two counts differ"],
        "eye_position": {"says": "close one eye; put the open eye just above the tops of the mirrors, about 2 cm past their far "
                                 "ends, on the middle line between them (looking in from the open end)",
                         "height_above_paper_mm": round(eh, 1), "above_mirror_tops_mm": EYE_ABOVE_TOP,
                         "from_corner_mm": round(er, 1), "past_mirror_ends_mm": EYE_PAST_END,
                         "window_height_mm": list(EYE_WINDOW_H), "window_from_corner_mm": list(EYE_WINDOW_R),
                         "window_off_middle_line_mm": EYE_WINDOW_SIDE, "window_share_all_seen": res["sight"]["window"]["share"]},
        "arrow_spot": {"says": "the arrow lies between the mirrors on the middle line, halfway from the stand's round edge to the "
                               "mirrors' far ends, pointing across; after every move, slide the paper so it sits in the middle again",
                       "from_corner_mm": ARROW_R, "length_mm": ARROW_LEN,
                       "per_slot_xy_mm": {int(a): [round(ARROW_R * math.cos(math.radians(a / 2)), 1),
                                                   round(ARROW_R * math.sin(math.radians(a / 2)), 1)] for a in ANGLES},
                       "angle_from_mirror_A_deg": {int(a): a / 2 for a in ANGLES}},
        "seen_from_eye": res["sight"]["seen_stated_eye_M"],
        # flat keys for the {{oracle:...}} placeholders in the contract and the script (cm, rounded as printed)
        "eye_height_cm": round(eh / 10, 1), "eye_from_corner_cm": round(er / 10), "eye_past_ends_cm": round(EYE_PAST_END / 10),
        "eye_above_tops_cm": round(EYE_ABOVE_TOP / 10), "mirror_top_cm": round((SLOT_FLOOR + MIRROR_H) / 10, 1),
        "arrow_spot_90": round(ARROW_R / 10, 1), "arrow_spot_60": round(ARROW_R / 10, 1), "arrow_spot_45": round(ARROW_R / 10, 1),
        "arrow_from_stand_edge_cm": round((ARROW_R - rim_r(22.5)) / 10, 1), "arrow_from_mirror_ends_cm": round((MIRROR_L - ARROW_R) / 10, 1),
        "arrow_angle_from_mirror_A_deg": {int(a): a / 2 for a in ANGLES},
        "seen_from_30cm_above_paper": res["sight"]["seen_other_eyes"]["ruler-length (30 cm) above the paper"]["seen"],
        "cad": {"slot_angles_deg": meas_ang, "mirror_mm": [MIRROR_L, MIRROR_H, MIRROR_T], "slot_mm": {"M": slot_w("M"), "L": slot_w("L")},
                "stand_bbox_mm": mc["stand"]["bbox_mm"], "visible_mirror_beyond_stand_mm": round(MIRROR_L - R_SLOT, 1),
                "mirror_top_above_paper_mm": SLOT_FLOOR + MIRROR_H,
                "model_py_inputs_match": inputs_match, "vertex_gap_worst_mm": res["vertex_gap_worst_mm"],
                "mirror_lean_deg": res["mirror_lean_deg"], "least_tipping_push_N": min(t["least_push_N"] for t in res["tipping"].values())},
        "note": "counts computed on the model: the real arrow and its images in two mirrors at the angles measured on the exported "
                "stand, counted once round the circle (360 / angle when the angle divides 360), and checked by the sight line from "
                "the stated eye (model.sight_mask: every bounce inside the mirror, under its top edge, above the stand, no path "
                "through the stand); from 30 cm above the paper only the real arrow shows. Geometry, not a bench test. Grams and "
                "hours are model estimates (tools/check_mesh.py volume model, no slicer).",
    }
    assert inputs_match, (ins, meas_ang)
    json.dump(oracle, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    F = []
    e = slot_w("M") + WALL_OUT
    for a in (0.0,) + ANGLES:
        k = "A" if a == 0.0 else str(int(a))
        u, n = _u(a), _n(a)
        w = slot_w("M")
        rm = rim_r(a) - MOUTH_IN
        F.append({"part": "stand", "feature": f"slot_{k}_mouth", "xyz": [round(u[0] * rm + n[0] * w / 2, 2), round(u[1] * rm + n[1] * w / 2, 2), STAND_H],
                  "face": f"top of slot {k} at the rim, where the mirror leaves the stand"})
        F.append({"part": "stand", "feature": f"slot_{k}_middle", "xyz": [round(u[0] * 28 + n[0] * w / 2, 2), round(u[1] * 28 + n[1] * w / 2, 2), STAND_H],
                  "face": f"top of slot {k}, 28 mm from the corner (arrow target for 'push the mirror in here')"})
        lx, ly = label_pos(k)
        F.append({"part": "stand", "feature": f"label_{k}", "xyz": [round(lx, 2), round(ly, 2), STAND_H],
                  "face": f"top face: the cut label {k}, reading outwards along slot {k}"})
    u = _u(SIZE_ANG)
    F += [{"part": "stand", "feature": "size_letter", "xyz": [round(u[0] * SIZE_R, 2), round(u[1] * SIZE_R, 2), STAND_H], "face": "top face: M (stand L: L)"},
          {"part": "stand", "feature": "corner_O", "xyz": [0, 0, STAND_H], "face": "where the two foil faces meet (the corner of the V)"},
          {"part": "stand", "feature": "end_stop", "xyz": [round(-e / 2, 2), round(-e / 2, 2), STAND_H], "face": "block behind the corner: every mirror is pushed to it"},
          {"part": "stand", "feature": "foot", "xyz": [round(-e - FOOT_W / 2, 2), 20.0, FOOT_T], "face": "L-shaped foot behind the mirrors"}]
    for a in ANGLES:
        h = math.radians(a / 2)
        F.append({"part": "stand", "feature": f"drawing_spot_{int(a)}", "xyz": [round(ARROW_R * math.cos(h), 1), round(ARROW_R * math.sin(h), 1), 0.0],
                  "face": f"paper, middle of the V at slot {int(a)} ({a / 2:g} deg from mirror A), {ARROW_R:.0f} mm from the corner: halfway "
                          f"from the stand's round edge to the mirrors' far ends; the real arrow, {ARROW_LEN:.0f} mm, lies here across the V. "
                          f"Re-centred after every move. Seen from the eye: {res['sight']['seen_stated_eye_M'][int(a)]} arrows, the real one too"})
    eh, er = eye_xyz()
    for a in ANGLES:
        h = math.radians(a / 2)
        F.append({"part": "stand", "feature": f"eye_{int(a)}", "xyz": [round(er * math.cos(h), 1), round(er * math.sin(h), 1), round(eh, 1)],
                  "face": f"the child's open eye (other eye closed) at slot {int(a)}: on the V's middle line, {EYE_PAST_END / 10:.0f} cm past the "
                          f"mirrors' far ends ({er:.0f} mm from the corner), {eh:.0f} mm above the paper, just above the mirror tops "
                          f"({SLOT_FLOOR + MIRROR_H:.1f} mm), looking in from the open end. Window: {EYE_WINDOW_H[0]:.0f}-{EYE_WINDOW_H[1]:.0f} mm up, "
                          f"{EYE_WINDOW_R[0]:.0f}-{EYE_WINDOW_R[1]:.0f} mm from the corner. Not from above: from 30 cm up only the real arrow shows"})
    F.append({"part": "stand", "feature": "eye", "xyz": [round(er * math.cos(math.radians(22.5)), 1), round(er * math.sin(math.radians(22.5)), 1), round(eh, 1)],
              "face": "the child's open eye at slot 45 (same as eye_45; kept for older references)"})
    F += [{"part": "mirror", "feature": "foil_face", "xyz": [MIRROR_L / 2, MIRROR_H / 2, 0.0], "face": "smooth bed face: the foil side, faces into the V"},
          {"part": "mirror", "feature": "back", "xyz": [MIRROR_L / 2, MIRROR_H / 2, MIRROR_T], "face": "top face in print: the foil is folded round onto it and taped"},
          {"part": "mirror", "feature": "bottom_edge", "xyz": [MIRROR_L / 2, 0.0, MIRROR_T / 2], "face": "a 90 mm long edge: it stands on the slot floor (long edge down)"},
          {"part": "mirror", "feature": "corner_end", "xyz": [0.0, MIRROR_H / 2, MIRROR_T / 2], "face": f"a {MIRROR_H:.0f} mm short edge: it goes to the corner of the V"}]
    json.dump(F, open(os.path.join(HERE, "features.json"), "w"), indent=1)
    # where each part sits when built (stand coordinates), for the illustrator
    poses = {str(int(a)): {"mirror_A": {"rot_z_deg": 0.0, "foil_face_on": "y = 0, x from 0 to 90", "stands_on_z": SLOT_FLOOR},
                           "mirror_2": {"rot_z_deg": a, "foil_face_on": f"the ray at {int(a)} deg from O, 0 to 90 mm", "stands_on_z": SLOT_FLOOR}}
             for a in ANGLES}
    json.dump(poses, open(os.path.join(HERE, "assembly_poses.json"), "w"), indent=1)


def main():
    out = os.path.join(HERE, "out")
    parts = {"stand": stand("M"), "stand_L": stand("L"), "mirror": mirror()}
    for n, p in parts.items():
        assert p.is_valid, n
        export_part(p, out, n)
    res = assembly_checks(out)
    json.dump(res, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1)
    write_outputs(out, res)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
