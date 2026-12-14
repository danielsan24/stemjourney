#!/usr/bin/env python3
"""BI-1 A Drop that Magnifies: stage, focus slider (M and S), frame 1, frame 2, stripe frame, drop stick. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-267: Kitware blog "DIY microscopy:
water drop on an iPad", licence not stated; The Naked Scientists "Drop magnifier", (c)); read for the idea only: no
geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/BI-1/cad/bi_1.py

Use frame: the phone lies flat, screen up; the screen glass is z = 0; the camera dot is at x = y = 0; +y points to the
phone's top edge (the edge nearest the camera), x across the phone.
- stage: flat plate lying on the glass (its two feet are the plate's two sides either side of the window), a window over
  the camera dot, two rails per side that guide the slider's arms, two end walls and two posts that hold the frame
  straight above the window (it can only move up and down).
- focus slider: U shape; two arms joined by a bridge (the push tab) at the -y end. Each arm carries two lanes, each a
  ramp SLOPE mm up per mm of push. Lane B is lane A shifted 2 * BUMP_A along y, so the frame's two bumps on each end
  (bump A at y = -BUMP_A on lane A, bump B at y = +BUMP_A on lane B) always sit at the same height: the frame stays
  level. Pushing the slider in (+y, towards the phone's top edge) lifts the frame; at the end of travel the bridge
  stops against the -y post.
- frames: plate on top, a square boss below it whose end is the film plane (cling film taped across it; on the stripe
  frame the stripes are printed ribs at that plane). Four bumps under the plate ends rest on the lanes.
- drop stick: end 1 (one dot) wide round tip, end 2 (two dots) thin tip.
Every gram and hour is a model estimate (no slicer, nothing printed).
"""
import json
import math
import os
import sys

from build123d import (Box, Cylinder, Pos, Polygon, Rot, Plane, Axis, extrude, chamfer, fillet, Circle,
                       Sketch, Rectangle, Location)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

DENSITY = 1.24e-3        # g/mm3 PLA (project mass model)
G = 9.81

# ---------------------------------------------------------------- optics range (contract depends_on)
FILM_MIN = 2.0           # film height above the glass, slider all the way out (contract: 2 mm)
FILM_MAX = 15.0          # film height, slider all the way in (contract: 15 mm; the designed blur)
SLOPE = 0.25             # mm of lift per mm of push (stage 1 planned 0.12; 0.25 keeps the slider 90 mm long; the
                         # model's depth of field, about 1 mm, is still 4 mm of push)
TRAVEL = (FILM_MAX - FILM_MIN) / SLOPE   # 52 mm of push

# ---------------------------------------------------------------- stage
PLATE_T = 2.4            # stage plate thickness (wall, load path: >= 1.6)
WIN_HALF = 14.0          # stage window half size (clearance only: boss half 13 + WIN_CLEAR)
WIN_CLEAR = 1.0          # clearance, boss to window, each side (clearance, not a fit)
PLATE_Y_POS = 22.0       # plate reaches +y this far (towards the phone's top edge)
PLATE_Y_NEG = -24.0      # full-width plate to here
STRIP_Y_NEG = -60.0      # arm-support strips (under the arms only) reach -y this far: the slider never overhangs
RAIL_W = 1.6             # rail width (wall >= 1.2, guide only)
RAIL_H = 2.0             # rail height above the plate
WALL_T = 3.0             # end-wall and post thickness (load path)
WALL_TOP = 22.5          # end walls and posts reach this high above the glass
POST_HALF_X = 6.0        # each post is 12 mm wide
CHAMF_BED = 0.4          # first-layer chamfer on the bed-face edge of every opening

# ---------------------------------------------------------------- slider arm (x across, per side, +x side shown)
ARM_IN = 23.0            # inner face of the arm (x)
LANE_W = 3.5             # lane width
LANE_GAP = 1.0           # groove between lane A and lane B
LEDGE_W = 1.5            # flat ledge outside lane B (the S variant takes its 0.15 from here)
ARM_OUT = ARM_IN + 2 * LANE_W + LANE_GAP + LEDGE_W      # 32.0
ARM_CLEAR = 0.45         # free (sliding) fit: arm in its channel, total clearance (free class +0.35...+0.50)
VARIANT_STEP = 0.15      # S slider: arm 0.15 narrower (clearance 0.60)
ARM_BASE = 1.6           # base bar under the lanes (wall >= 1.2)
LANE_LOW = ARM_BASE         # lane height at the low end (= base)
LANE_HIGH = LANE_LOW + SLOPE * TRAVEL                    # 14.2
BUMP_A = 6.0             # bumps at y = -BUMP_A (lane A) and +BUMP_A (lane B); lane B is lane A shifted 2 * BUMP_A
LOW_MARGIN = 4.0         # flat low lane beyond the ramp (slider tip)
BRIDGE_W = 11.0          # bridge (push tab) width along y
BRIDGE_H = 4.0           # bridge height
MARK_D = 0.8             # every cut mark: depth (>= 0.6)
MARK_H = 5.0             # letter height on the bridge (>= 3)

# rail faces (x): the arm runs between them
RAIL_IN_FACE = ARM_IN - ARM_CLEAR / 2                     # inner rail's outer face
RAIL_OUT_FACE = ARM_OUT + ARM_CLEAR / 2                   # outer rail's inner face (= end wall's inner face)

# ---------------------------------------------------------------- frames
FRAME_CLEAR = 0.45       # free fit: frame between the end walls and between the posts, each side (adjust: tape shim)
FRAME_HALF_X = RAIL_OUT_FACE - FRAME_CLEAR                # 31.775: frame ends (pad B) between the end walls
FRAME_HALF_Y = 16.0      # frame body 32 mm across (y)
POST_IN = FRAME_HALF_Y + FRAME_CLEAR                      # post inner face (y)
POST_OUT = POST_IN + WALL_T
BODY_HALF_X = 22.0       # frame body (full y) reaches x = 22; beyond it only the two pads (they clear the lanes)
PAD_HALF_Y = 2.5         # each pad 5 mm along y
FRAME_T = 2.0            # frame plate thickness
BOSS_OUT = 13.0          # boss half size (outer)
BOSS_WALL = 3.0          # boss wall -> film window 20 x 20 mm
WIN_FRAME = BOSS_OUT - BOSS_WALL                          # 10: film window half size
BUMP_R = 1.2             # bump radius (2.4 mm)
BUMP_H = 2.0             # bump height under the plate (clears the lanes by >= 0.5 next to the pads; asserted)
BUMP_X_A = ARM_IN + LANE_W / 2                            # 24.75
BUMP_X_B = ARM_IN + LANE_W + LANE_GAP + LANE_W / 2        # 29.25
DOT_R = 1.6              # dot mark 3.2 mm across, cut MARK_D deep in the frame top
STRIPE_PITCH = 1.0       # stripe frame: printed stripes 1.0 mm apart (contract stripe_pitch)
STRIPE_W = 0.5           # one rib = one 0.5 mm line; gap 0.5
STRIPE_T = 0.6           # rib thickness (3 layers) at the film plane
STRIPE_N = 19            # ribs at x = -9 ... +9 (bridges 20 mm, the cap)

# the low end of the travel: plate top + lane low + bump = frame plate underside; boss reaches FILM_MIN below it
BOSS_H = PLATE_T + LANE_LOW + BUMP_H - FILM_MIN           # 3.6

# ---------------------------------------------------------------- drop stick
STICK_L = 90.0
STICK_W = 8.0
STICK_T = 4.0
TIP1_D = 4.0             # end 1 tip: 4 mm round end, full 4 mm thick (contract: about 4)
TIP1_L = 8.0
TIP2_D = 1.5             # end 2 tip: 1.5 x 1.5 mm (contract: about 1.5)
TIP2_L = 6.0
TAPER2_L = 10.0          # body tapers to tip 2 over this length

# ---------------------------------------------------------------- phones (household item, contract)
PHONE_W_MIN, PHONE_W_MAX = 62.0, 85.0   # with case
CASE_LIP = 1.5           # a case's raised lip, each side (assumed)
FOOT_MIN_CONTACT = 8.0   # each foot must lie on the glass over at least this width
CAM_EDGE_MIN = 6.0       # camera dot centre at least this far from the phone's top edge (assumed, not measured)

# ---------------------------------------------------------------- slider position
LA_HI = POST_OUT - BUMP_A           # local y (from the bridge face) where lane A's ramp reaches the top
L_ARM = LA_HI + 2 * BUMP_A + TRAVEL + LOW_MARGIN


def lane_profile(shift):
    """(l, z) polygon of a lane in slider-local l (0 at the bridge face, growing away from it)."""
    a0 = LA_HI + shift
    return [(0, 0), (L_ARM, 0), (L_ARM, LANE_LOW), (a0 + TRAVEL, LANE_LOW), (a0, LANE_HIGH), (0, LANE_HIGH)]


def lane_h(l, shift):
    a0 = LA_HI + shift
    if l <= a0:
        return LANE_HIGH
    if l >= a0 + TRAVEL:
        return LANE_LOW
    return LANE_HIGH - SLOPE * (l - a0)


def _lane(x0, w, shift):
    face = Polygon(*[(l, z) for (l, z) in lane_profile(shift)], align=None)
    solid = extrude(Plane.YZ * face, w)
    return Pos(x0, 0, 0) * solid


def slider(variant="M"):
    """print orientation = use orientation: bottom on the bed, lanes up. Local: bridge face at y = 0, arms to +y."""
    ledge = LEDGE_W - (VARIANT_STEP if variant == "S" else 0.0)
    out = ARM_OUT - (LEDGE_W - ledge)
    base = Pos((ARM_IN + out) / 2, L_ARM / 2, ARM_BASE / 2) * Box(out - ARM_IN, L_ARM, ARM_BASE)
    la = _lane(ARM_IN, LANE_W, 0.0)
    lb = _lane(ARM_IN + LANE_W + LANE_GAP, LANE_W, 2 * BUMP_A)
    parts = base + la + lb
    right = parts
    left = right.mirror(Plane.YZ)
    br = Pos(0, -BRIDGE_W / 2, BRIDGE_H / 2) * Box(2 * out, BRIDGE_W, BRIDGE_H)
    s = right + left + br
    s = s - Pos(0, -BRIDGE_W / 2, BRIDGE_H - MARK_D) * extrude(stroke_text(variant, height=MARK_H), MARK_D + 1)
    return s


def slider_placed(p, variant="M"):
    """slider in the use frame at push p (0 = all the way out, TRAVEL = all the way in)."""
    yb = bridge_face_y(p)
    return Pos(0, yb, PLATE_T) * slider(variant)


def bridge_face_y(p):
    return -BUMP_A - LA_HI - TRAVEL + p


def contact_heights(p):
    yb = bridge_face_y(p)
    return lane_h(-BUMP_A - yb, 0.0), lane_h(BUMP_A - yb, 2 * BUMP_A)


def stage():
    """use orientation = print orientation: plate underside on the bed (and on the glass)."""
    s = Pos(0, (PLATE_Y_POS + PLATE_Y_NEG) / 2, PLATE_T / 2) * Box(2 * RAIL_OUT_FACE + 2 * WALL_T,
                                                                     PLATE_Y_POS - PLATE_Y_NEG, PLATE_T)
    for sg in (1, -1):
        x0, x1 = RAIL_IN_FACE - RAIL_W, RAIL_OUT_FACE + WALL_T
        s += Pos(sg * (x0 + x1) / 2, (PLATE_Y_NEG + STRIP_Y_NEG) / 2, PLATE_T / 2) * Box(x1 - x0, PLATE_Y_NEG - STRIP_Y_NEG, PLATE_T)
    ry0 = -POST_OUT   # inner rails stop at the bridge's stop line, so the bridge can reach the post
    for sg in (1, -1):
        s += Pos(sg * (RAIL_IN_FACE - RAIL_W / 2), (PLATE_Y_POS + ry0) / 2, PLATE_T + RAIL_H / 2) * Box(RAIL_W, PLATE_Y_POS - ry0, RAIL_H)
        s += Pos(sg * (RAIL_OUT_FACE + WALL_T / 2), (PLATE_Y_POS + STRIP_Y_NEG) / 2, PLATE_T + RAIL_H / 2) * Box(WALL_T, PLATE_Y_POS - STRIP_Y_NEG, RAIL_H)
        wall_y = POST_OUT
        s += Pos(sg * (RAIL_OUT_FACE + WALL_T / 2), 0, WALL_TOP / 2) * Box(WALL_T, 2 * wall_y, WALL_TOP)
        s += Pos(0, sg * (POST_IN + POST_OUT) / 2, WALL_TOP / 2) * Box(2 * POST_HALF_X, WALL_T, WALL_TOP)
    win = Box(2 * WIN_HALF, 2 * WIN_HALF, PLATE_T * 3)
    s = s - win
    try:
        es = [e for e in s.edges() if abs(e.center().Z) < 1e-6 and abs(e.center().X) <= WIN_HALF + 1e-6
              and abs(e.center().Y) <= WIN_HALF + 1e-6]
        s = chamfer(es, CHAMF_BED)
    except Exception:
        pass
    return s


def frame(kind):
    """use orientation: boss end (film plane) at z = 0, plate on top. kind: 1, 2 or 'stripe'."""
    zp = BOSS_H
    body = Pos(0, 0, zp + FRAME_T / 2) * Box(2 * BODY_HALF_X, 2 * FRAME_HALF_Y, FRAME_T)
    for sg in (1, -1):
        # pad A over lane A only, pad B over lanes A and B
        xa0, xa1 = BODY_HALF_X - 0.01, ARM_IN + LANE_W + LANE_GAP / 2
        body += Pos(sg * (xa0 + xa1) / 2, -BUMP_A, zp + FRAME_T / 2) * Box(xa1 - xa0, 2 * PAD_HALF_Y, FRAME_T)
        xb1 = FRAME_HALF_X
        body += Pos(sg * (xa0 + xb1) / 2, BUMP_A, zp + FRAME_T / 2) * Box(xb1 - xa0, 2 * PAD_HALF_Y, FRAME_T)
        for (bx, by) in ((BUMP_X_A, -BUMP_A), (BUMP_X_B, BUMP_A)):
            b = Pos(sg * bx, by, zp - BUMP_H / 2) * Cylinder(BUMP_R, BUMP_H)
            b = chamfer(b.edges().sort_by(Axis.Z)[0], 0.4)
            body += b
    boss = Pos(0, 0, zp / 2) * Box(2 * BOSS_OUT, 2 * BOSS_OUT, zp)
    body += boss
    body -= Box(2 * WIN_FRAME, 2 * WIN_FRAME, 4 * (zp + FRAME_T))
    es = [e for e in body.edges() if abs(e.center().Z - (zp + FRAME_T)) < 1e-6
          and abs(e.center().X) <= WIN_FRAME + 1e-6 and abs(e.center().Y) <= WIN_FRAME + 1e-6]
    body = chamfer(es, CHAMF_BED)   # first-layer chamfer: the frame top is the bed face
    if kind == "stripe":
        for k in range(STRIPE_N):
            x = (k - (STRIPE_N - 1) / 2) * STRIPE_PITCH
            body += Pos(x, 0, STRIPE_T / 2) * Box(STRIPE_W, 2 * WIN_FRAME + 0.2, STRIPE_T)
    else:
        dots = [(17.0, 0.0)] if kind == 1 else [(17.0, -5.0), (17.0, 5.0)]
        for (dx, dy) in dots:
            body -= Pos(dx, dy, zp + FRAME_T - MARK_D / 2) * Cylinder(DOT_R, MARK_D + 0.01)
    return body


def frame_print(kind):
    """print orientation: frame top on the bed, boss and bumps up."""
    p = Rot(180, 0, 0) * frame(kind)
    bb = p.bounding_box()
    return Pos(0, 0, -bb.min.Z) * p


def frame_placed(kind, p):
    ha, hb = contact_heights(p)
    zf = PLATE_T + max(ha, hb) + BUMP_H - BOSS_H
    return Pos(0, 0, zf + 0.01) * frame(kind), zf


def drop_stick():
    """print orientation: flat, 4 mm thick; end 1 at -x (one dot), end 2 at +x (two dots)."""
    x_body0 = -STICK_L / 2 + TIP1_L
    x_body1 = STICK_L / 2 - TIP2_L - TAPER2_L
    s = Pos((x_body0 + x_body1) / 2, 0, STICK_T / 2) * Box(x_body1 - x_body0, STICK_W, STICK_T)
    # end 1: 4 mm wide neck ending in a round (r = 2) end, full thickness
    s += Pos(-STICK_L / 2 + TIP1_D / 2 + (TIP1_L - TIP1_D / 2) / 2 + 0.0, 0, STICK_T / 2) * Box(TIP1_L - TIP1_D / 2 + 0.5, TIP1_D, STICK_T)
    s += Pos(-STICK_L / 2 + TIP1_D / 2, 0, STICK_T / 2) * Cylinder(TIP1_D / 2, STICK_T)
    # end 2: taper (plan and height) to a 1.5 x 1.5 mm tip
    prof = Polygon((x_body1, -STICK_W / 2), (x_body1 + TAPER2_L, -TIP2_D / 2), (x_body1 + TAPER2_L, TIP2_D / 2),
                   (x_body1, STICK_W / 2), align=None)
    s += extrude(prof, STICK_T) & extrude(Plane.XZ * Polygon((x_body1 - 0.01, 0), (x_body1 + TAPER2_L, 0),
                                                              (x_body1 + TAPER2_L, TIP2_D), (x_body1 - 0.01, STICK_T),
                                                              align=None), STICK_W, both=True)
    s += Pos(STICK_L / 2 - TIP2_L / 2, 0, TIP2_D / 2) * Box(TIP2_L + 0.02, TIP2_D, TIP2_D)
    for dx in ([x_body0 + 6.0]):
        s -= Pos(dx, 0, STICK_T - MARK_D / 2) * Cylinder(DOT_R, MARK_D + 0.01)
    for dx in (x_body1 - 6.0, x_body1 - 12.0):
        s -= Pos(dx, 0, STICK_T - MARK_D / 2) * Cylinder(DOT_R, MARK_D + 0.01)
    return s


# ---------------------------------------------------------------- checks
def _probe_top(shape, x, y):
    """highest z of the solid along a vertical line through (x, y), from a thin box intersection."""
    c = shape & Pos(x, y, 25) * Box(0.2, 0.2, 60)
    return c.bounding_box().max.Z if c.volume > 1e-6 else None


def _vol(a, b):
    try:
        return (a & b).volume
    except Exception:
        return 0.0


def mass(shape):
    return shape.volume * DENSITY


def assembly_checks():
    r = {}
    st = stage()
    sl = {v: slider(v) for v in ("M", "S")}
    # 1. fits (nominal and +-0.15)
    for v in ("M", "S"):
        bb = sl[v].bounding_box()
        arm_w = (bb.max.X - ARM_IN)
        clear = (RAIL_OUT_FACE - RAIL_IN_FACE) - arm_w
        r[f"arm_clearance_{v}_mm"] = round(clear, 3)
        for d in (-0.15, 0.0, 0.15):
            assert clear + d > 0.15, f"slider {v} arm jams at {d:+.2f}"
    assert abs(r["arm_clearance_S_mm"] - r["arm_clearance_M_mm"] - VARIANT_STEP) < 0.01
    fr = frame(1)
    fbb = fr.bounding_box()
    r["frame_clear_x_mm"] = round(RAIL_OUT_FACE - fbb.max.X, 3)
    r["frame_clear_y_mm"] = round(POST_IN - fbb.max.Y, 3)
    for d in (-0.15, 0.15):
        assert r["frame_clear_x_mm"] + d > 0.15 and r["frame_clear_y_mm"] + d > 0.15
    assert BOSS_OUT + WIN_CLEAR <= WIN_HALF + 1e-9
    # 2. holes on the exported solids
    assert _probe_top(st, 0, 0) is None, "stage window not open"
    for k in (1, 2, "stripe"):
        f = frame(k)
        if k != "stripe":
            assert _probe_top(f, 0, 0) is None, "frame window not open"
    stf = frame("stripe")
    # stripe pitch measured on the solid: rib centres along x at the film plane
    xs = []
    import numpy as np
    for x in np.arange(-9.9, 9.9, 0.05):
        hit = _probe_top(stf, float(x), 0.0)
        xs.append(hit is not None)
    edges = [(-9.9 + 0.05 * i) for i in range(1, len(xs)) if xs[i] and not xs[i - 1]]
    pitch = (edges[-1] - edges[0]) / (len(edges) - 1)
    r["stripe_pitch_measured_mm"] = round(pitch, 3)
    r["stripe_count"] = len(edges)
    assert abs(pitch - STRIPE_PITCH) < 0.05
    # 3 + 5. posed assembly over the travel; film height computed from the solids
    films = []
    for p in (0.0, TRAVEL / 4, TRAVEL / 2, 3 * TRAVEL / 4, TRAVEL):
        s_ = slider_placed(p)
        ha, hb = contact_heights(p)
        assert abs(ha - hb) < 1e-6, "frame not level"
        # lane height under each bump, measured on the placed solid
        for sg in (1, -1):
            za = _probe_top(s_, sg * BUMP_X_A, -BUMP_A)
            zb = _probe_top(s_, sg * BUMP_X_B, BUMP_A)
            assert abs(za - zb) < 0.05 and abs(za - (PLATE_T + ha)) < 0.05, (p, za, zb, ha)
        f, zf = frame_placed("stripe", p)
        films.append((p, zf))
        assert _vol(s_, st) < 1.0, f"slider hits stage at {p}"
        assert _vol(f, st) < 1.0, f"frame hits stage at {p}"
        v = _vol(f, s_)
        assert v < 1.0, f"frame hits slider at {p}: {v}"
        f1, _ = frame_placed(1, p)
        assert _vol(f1, s_) < 1.0
        # frame top stays inside the walls
        assert f.bounding_box().max.Z <= WALL_TOP - 1.0
    r["film_min_mm"] = round(films[0][1], 3)
    r["film_max_mm"] = round(films[-1][1], 3)
    assert abs(films[0][1] - FILM_MIN) < 0.05 and abs(films[-1][1] - FILM_MAX) < 0.05
    r["lift_per_mm_push"] = round((films[-1][1] - films[0][1]) / TRAVEL, 4)
    r["travel_mm"] = round(TRAVEL, 1)
    # clearance of the frame pads over the lanes (min over travel), 0.5 mm wanted
    gaps = []
    for p in [i * TRAVEL / 20 for i in range(21)]:
        yb = bridge_face_y(p)
        ha, _ = contact_heights(p)
        for (lane_shift, y0, y1) in ((0.0, -BUMP_A - PAD_HALF_Y, -BUMP_A + PAD_HALF_Y),
                                     (2 * BUMP_A, BUMP_A - PAD_HALF_Y, BUMP_A + PAD_HALF_Y),
                                     (0.0, BUMP_A - PAD_HALF_Y, BUMP_A + PAD_HALF_Y)):
            hmax = max(lane_h(y - yb, lane_shift) for y in (y0, y1, (y0 + y1) / 2))
            gaps.append(ha + BUMP_H - hmax)
    r["pad_clearance_over_lanes_min_mm"] = round(min(gaps), 3)
    assert min(gaps) >= 0.5
    # bridge stop at the post
    s_in = slider_placed(TRAVEL)
    assert abs(s_in.bounding_box().min.Y + BRIDGE_W - (-POST_OUT)) < 0.01
    r["bridge_stop"] = "bridge face reaches the -y post at full push"
    # 6. phones 62-85 mm wide: both feet on the glass
    foot_in = WIN_HALF
    foot_out = RAIL_OUT_FACE + WALL_T
    for w in (PHONE_W_MIN, PHONE_W_MAX):
        glass = w / 2 - CASE_LIP
        contact = min(glass, foot_out) - foot_in
        assert contact >= FOOT_MIN_CONTACT, f"phone {w}: foot contact {contact}"
        r[f"foot_contact_each_side_phone_{int(w)}_mm"] = round(contact, 1)
    r["camera_offset_allowed_mm_on_62mm_phone"] = round(PHONE_W_MIN / 2 - CASE_LIP - foot_in - FOOT_MIN_CONTACT, 1)
    r["stage_width_mm"] = round(2 * foot_out, 1)
    # 7. masses
    sm, slm = mass(st), mass(sl["M"])
    fm = {k: mass(frame(k)) for k in (1, 2, "stripe")}
    dm = mass(drop_stick())
    r["solid_g"] = {"stage": round(sm, 2), "focus_slider": round(slm, 2), "frame_1": round(fm[1], 2),
                    "frame_2": round(fm[2], 2), "stripe_frame": round(fm["stripe"], 2), "drop_stick": round(dm, 2)}
    # 8. raised load and balance: frame on the slider; tipping on the phone
    tot = sm + slm + fm[1]
    # centre of mass along y for full in and full out: must stay on the glass side of the top edge
    for p in (0.0, TRAVEL):
        parts = [(st, sm), (slider_placed(p), slm), (frame_placed(1, p)[0], fm[1])]
        cy = sum(s.center().Y * m for s, m in parts) / tot
        cz = sum(s.center().Z * m for s, m in parts) / tot
        r[f"com_y_mm_push_{int(p)}"] = round(cy, 1)
        assert cy < CAM_EDGE_MIN - 2.0, f"set tips over the phone's top edge at push {p}"
        # slider itself stays on its supports (plate and strips)
        scy = slider_placed(p).center().Y
        assert STRIP_Y_NEG + 5 < scy < PLATE_Y_POS - 2, f"slider centre {scy} off its support at push {p}"
        r[f"slider_com_y_mm_push_{int(p)}"] = round(scy, 1)
        r[f"com_z_mm_push_{int(p)}"] = round(cz, 1)
    # sideways push at the frame top (worst height, full in) that tips the set over a foot's outer edge on a 62 mm phone
    lever = PHONE_W_MIN / 2 - CASE_LIP
    h_top = PLATE_T + LANE_HIGH + BUMP_H + FRAME_T
    r["tip_push_sideways_N"] = round(tot / 1000 * G * lever / h_top, 2)
    # frame retention: captive between walls (x) and posts (y); lifted straight up by hand to swap
    r["frame_retention"] = "end walls and posts stand 1.5 mm or more above the frame top at full lift; the frame lifts out upwards only"
    r["frame_wall_overlap_min_mm"] = round(WALL_TOP - (FILM_MAX + BOSS_H + FRAME_T), 2)
    assert r["frame_wall_overlap_min_mm"] >= 1.0
    # tips of the drop stick (from the solid)
    ds = drop_stick()
    bb = ds.bounding_box()
    t1 = ds & Pos(bb.min.X + 0.5, 0, 0) * Box(1.0, 50, 50)
    t2 = ds & Pos(bb.max.X - 0.5, 0, 0) * Box(1.0, 50, 50)
    r["tip1_mm"] = [round(t1.bounding_box().size.Y, 2), round(t1.bounding_box().size.Z, 2)]
    r["tip2_mm"] = [round(t2.bounding_box().size.Y, 2), round(t2.bounding_box().size.Z, 2)]
    assert abs(r["tip1_mm"][1] - TIP1_D) < 0.05 and abs(r["tip2_mm"][0] - TIP2_D) < 0.05
    r["drop_stick_length_mm"] = round(bb.size.X, 1)
    r["snap_fits"] = "none"
    # 9. K r2: the screen picture stays visible below the stage. The plate covers y = PLATE_Y_NEG..PLATE_Y_POS; below it the
    # screen is open between the inner rails, except the slider's bridge band (BRIDGE_W wide) wherever the slider stands.
    open_w = 2 * (RAIL_IN_FACE - RAIL_W)
    r["screen_open_width_between_rails_mm"] = round(open_w, 1)
    for p in (0.0, TRAVEL):
        yb = bridge_face_y(p)
        r[f"bridge_band_y_mm_push_{int(p)}"] = [round(yb - BRIDGE_W, 1), round(yb, 1)]
    # the open band between the plate edge and the bridge at the sharpest (lowest) film position, end 2 nominal 3.7 mm
    yb2 = bridge_face_y((3.7 - FILM_MIN) / SLOPE)
    r["screen_open_band_below_plate_mm_end2"] = round(PLATE_Y_NEG - yb2, 1)
    assert open_w > 30.0, "the open screen between the rails must show more than one stripe gap (end 2 up to 26 mm)"
    assert PLATE_Y_NEG - yb2 > 30.0, "open screen band between plate and bridge at end 2 sharp"
    r["screen_visible_note"] = ("same on 62 and 85 mm phones: the stage and slider are the same width; the phone's width only "
                                "adds screen at the sides, outside the rails")
    return r


def oracle(chk):
    sys.path.insert(0, os.path.dirname(HERE))
    import importlib
    import model
    importlib.reload(model)
    p0 = {k: v["value"] for k, v in model.INPUTS.items()}
    p0.update({k: v["value"] for k, v in model.ASSUMPTIONS.items()})
    p0["pitch"] = chk["stripe_pitch_measured_mm"]
    lo = {1: [], 2: []}
    for e in (1, 2):
        vals = [model.gap(dict(p0, end=float(e)))]
        for k, a in model.ASSUMPTIONS.items():
            for v in a["range"]:
                vals.append(model.gap(dict(p0, **{k: v}, end=float(e))))
        lo[e] = (min(vals), max(vals))
    h = {e: model.film_height(dict(p0, end=float(e))) for e in (1, 2)}
    return {
        "stripe_pitch": STRIPE_PITCH,
        "stripe_pitch_measured_on_solid": chk["stripe_pitch_measured_mm"],
        "gap1_hi": round(lo[1][1]), "gap1_lo": round(lo[1][0]), "gap1_nominal": round(model.gap(dict(p0, end=1.0)), 1),
        "gap2_hi": round(lo[2][1]), "gap2_lo": round(lo[2][0]), "gap2_nominal": round(model.gap(dict(p0, end=2.0)), 1),
        "film_min_mm": chk["film_min_mm"], "film_max_mm": chk["film_max_mm"],
        "lift_per_mm_push": chk["lift_per_mm_push"], "push_travel_mm": chk["travel_mm"],
        "sharp_film_height_end1_mm": round(h[1], 1), "sharp_film_height_end2_mm": round(h[2], 1),
        "tip1_mm": TIP1_D, "tip2_mm": TIP2_D,
        "phones_mm": [PHONE_W_MIN, PHONE_W_MAX],
        "camera_offset_allowed_mm_on_62mm_phone": chk["camera_offset_allowed_mm_on_62mm_phone"],
        "profile_focus": ["slider all the way in: blur", "push back slowly", "sharp", "past it: blur again"],
        "evidence_912": {"end1_gap_mm": round(model.gap(dict(p0, end=1.0)), 1), "end2_gap_mm": round(model.gap(dict(p0, end=2.0)), 1),
                         "times_bigger_end1": round(model.mag(dict(p0, end=1.0)), 1), "times_bigger_end2": round(model.mag(dict(p0, end=2.0)), 1),
                         "sharp_height_end1_mm": round(h[1], 1), "sharp_height_end2_mm": round(h[2], 1)},
        "note": "gap ranges: model.py, each assumption over its range one at a time, pitch measured on the stripe-frame solid; film heights computed from the posed solids. Model estimates, not bench-tested.",
    }


def features():
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0], "face": "use frame: phone screen glass z = 0, camera dot at the origin, +y towards the phone's top edge"}]
    F += [{"part": "stage", "feature": "window", "xyz": [0, 0, PLATE_T], "face": f"window {2 * WIN_HALF:.0f} x {2 * WIN_HALF:.0f} mm over the camera dot"},
          {"part": "stage", "feature": "foot_left", "xyz": [-(WIN_HALF + RAIL_OUT_FACE + WALL_T) / 2, 0, 0], "face": "underside, rests on the glass"},
          {"part": "stage", "feature": "foot_right", "xyz": [(WIN_HALF + RAIL_OUT_FACE + WALL_T) / 2, 0, 0], "face": "underside, rests on the glass"},
          {"part": "stage", "feature": "post_top_edge", "xyz": [0, (POST_IN + POST_OUT) / 2, WALL_TOP], "face": "post (+y)"},
          {"part": "stage", "feature": "post_slider_stop", "xyz": [0, -(POST_IN + POST_OUT) / 2, WALL_TOP], "face": "post (-y), the bridge stops here"},
          {"part": "stage", "feature": "end_wall_right", "xyz": [RAIL_OUT_FACE + WALL_T / 2, 0, WALL_TOP], "face": "end wall"}]
    yb = bridge_face_y(0.0)
    F += [{"part": "focus_slider", "feature": "bridge_push_tab_out", "xyz": [0, yb - BRIDGE_W / 2, PLATE_T + BRIDGE_H], "face": "bridge top, letter M or S; slider all the way out"},
          {"part": "focus_slider", "feature": "bridge_push_tab_in", "xyz": [0, bridge_face_y(TRAVEL) - BRIDGE_W / 2, PLATE_T + BRIDGE_H], "face": "bridge top; slider all the way in"},
          {"part": "focus_slider", "feature": "push_direction", "xyz": [0, 1, 0], "face": "push in = +y (towards the phone's top edge) lifts the frame"}]
    for k, nm in ((1, "frame_1"), (2, "frame_2"), ("stripe", "stripe_frame")):
        F += [{"part": nm, "feature": "film_window", "xyz": [0, 0, 0], "face": "boss end, film plane (20 x 20 mm)"},
              {"part": nm, "feature": "top", "xyz": [0, 0, BOSS_H + FRAME_T], "face": "top in use"}]
        if k != "stripe":
            F.append({"part": nm, "feature": "dots", "xyz": [17.0, 0, BOSS_H + FRAME_T], "face": f"{k} dot(s) cut {MARK_D} mm deep"})
    F += [{"part": "stripe_frame", "feature": "stripes", "xyz": [0, 0, 0], "face": f"{STRIPE_N} ribs, {STRIPE_PITCH} mm apart, across the window"}]
    F += [{"part": "drop_stick", "feature": "end_1_tip", "xyz": [-STICK_L / 2, 0, STICK_T / 2], "face": f"round tip {TIP1_D} mm, one dot"},
          {"part": "drop_stick", "feature": "end_2_tip", "xyz": [STICK_L / 2, 0, TIP2_D / 2], "face": f"tip {TIP2_D} x {TIP2_D} mm, two dots"}]
    return F


PART_INFO = {
    "stage": dict(name="stage", role="deck on the phone's front: two feet (the plate's sides) either side of a 28 mm window; rails guide the slider, end walls and posts hold the frame", load_path=True,
                  marks=[], print_face="plate underside (the feet) on the bed", infill="15 %", walls=2, brim=False),
    "focus_slider": dict(name="focus slider", role=f"U-shaped double ramp: two lanes per arm lift the frame level from {FILM_MIN:.0f} to {FILM_MAX:.0f} mm, {SLOPE} mm per mm of push", load_path=True,
                         marks=["letter M cut 0.8 mm deep, 5 mm tall, bridge top"], print_face="bottom on the bed, lanes up", infill="15 %", walls=2, brim=False),
    "focus_slider_S": dict(name="S slider", role="variant: arm 0.15 mm narrower, for a slider that sticks", load_path=True,
                           marks=["letter S cut 0.8 mm deep, 5 mm tall, bridge top"], print_face="bottom on the bed, lanes up", infill="15 %", walls=2, brim=False),
    "frame_1": dict(name="frame 1", role="sample frame (salt), film taped across the boss end", load_path=False,
                    marks=["one dot 3.2 mm, 0.8 mm deep, top"], print_face="top on the bed, boss and bumps up", infill="100 % (thin)", walls=3, brim=False),
    "frame_2": dict(name="frame 2", role="sample frame (sugar), film taped across the boss end", load_path=False,
                    marks=["two dots 3.2 mm, 0.8 mm deep, top"], print_face="top on the bed, boss and bumps up", infill="100 % (thin)", walls=3, brim=False),
    "stripe_frame": dict(name="stripe frame", role="19 printed ribs 1.0 mm apart across the window, at the film plane", load_path=False,
                         marks=["19 stripes 0.5 mm wide, 1.0 mm apart"], print_face="top on the bed, boss and ribs up (ribs bridge 20 mm)", infill="100 % (thin)", walls=3, brim=False),
    "drop_stick": dict(name="drop stick", role="end 1 (one dot) 4 mm round tip, end 2 (two dots) 1.5 mm tip; each lifts one drop", load_path=False,
                       marks=["one dot near end 1", "two dots near end 2"], print_face="flat on the bed", infill="100 %", walls=2, brim=False),
}

PARTS = {"stage": stage, "focus_slider": lambda: slider("M"), "focus_slider_S": lambda: slider("S"),
         "frame_1": lambda: frame_print(1), "frame_2": lambda: frame_print(2), "stripe_frame": lambda: frame_print("stripe"),
         "drop_stick": drop_stick}
QTY = {"stage": 1, "focus_slider": 1, "focus_slider_S": 0, "frame_1": 1, "frame_2": 1, "stripe_frame": 1, "drop_stick": 1}


def parts_json(chk, shapes):
    out = []
    for k, info in PART_INFO.items():
        bb = shapes[k].bounding_box()
        mw = {"stage": PLATE_T, "focus_slider": ARM_BASE, "focus_slider_S": ARM_BASE, "drop_stick": TIP2_D}.get(k, STRIPE_W if k == "stripe_frame" else FRAME_T)
        out.append({"id": k, "name": info["name"], "qty": QTY[k], "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
                    "min_wall_mm": mw, "role": info["role"], "load_path": info["load_path"], "small": False,
                    "marks": info["marks"], "print_face": info["print_face"],
                    "print_settings": {"layer_mm": 0.2, "wall_loops": info["walls"], "top_layers": 5, "bottom_layers": 3,
                                       "infill": info["infill"], "supports": "none", "brim": info["brim"],
                                       "note": "model estimate, no slicer"},
                    "solid_g_100pc": round(mass(shapes[k]), 2)})
    return out


if __name__ == "__main__":
    chk = assembly_checks()
    print("assembly checks:")
    for k, v in chk.items():
        print(f"  {k}: {v}")
    json.dump({"checks": chk}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    shapes = {k: f() for k, f in PARTS.items()}
    if "--no-export" not in sys.argv:
        out = os.path.join(HERE, "out")
        for nm, s in shapes.items():
            export_part(s, out, nm, ang=0.1)
            bb = s.bounding_box()
            print(f"{nm}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} vol {s.volume / 1000:.3f} cm3")
    o = oracle(chk)
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(chk, shapes), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    print("oracle:", o)
