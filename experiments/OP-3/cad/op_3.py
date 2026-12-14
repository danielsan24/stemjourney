#!/usr/bin/env python3
"""OP-3 Rainbow Catcher: a slit cap and an eye cap for the OP-1 tube (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-230, read for understanding
only): no geometry, text or images taken from any published spectroscope. No outside dimension is used: every number
below is ours or OP-1's (imported from experiments/OP-1/cad/op_1.py, never edited here).
Run:  .venv/bin/python experiments/OP-3/cad/op_3.py            (asserts, meshes, oracle.json, features.json, parts.json)
      .venv/bin/python experiments/OP-3/cad/op_3.py --screens  (the colour pictures; run after tools/print_pack.py)

Parts (each modelled in its print orientation, z up, bed at z = 0):
  tube       reused from OP-1 unchanged (plain square tube 50 x 50 x 63.8, open both ends); not exported here.
  slit_cap   as an OP-1 lid (same skirt, same ribs, same fit): face down, with one upright slit SLIT_W x SLIT_L (along
             y) in the face, thin-edged (bed chamfer, land, inside countersink). A mark pad on the +y outside of the
             skirt carries a cut triangle (the "top" mark, apex towards the eye) and the size letter M / L.
  eye_cap    the same skirt and ribs over the tube's back end, a face with a WIN_W x WIN_H window (wide along x, the
             way the colours spread), and a hood HOOD_H deep whose rim rests round one eye. Printed rim down: the hood's
             inside narrows from the rim opening to the window at <= 45 degrees, so the face is carried by the hood walls
             (no bridge). Mark pad, triangle (apex towards the eye) and letter on the +y outside of the skirt.
  L set      slit_cap_L, eye_cap_L: skirt + L_DELTA (print only the cap that is too tight).

One zero for every length (spec 13): the slit, i.e. the outer face of the slit cap. +z runs from the slit to the eye.
  slit cap face 0 .. FACE_T; tube FACE_T .. FACE_T + TUBE_L (its front end rests on the slit cap's face, its back end on
  the eye cap's face); the lens card is taped on the inside of the eye cap's face, inside the tube's bore (it is never
  clamped: CARD_MAX < the tube's inside), so the grating film sits half a card thickness in front of the eye cap face;
  eye cap face, then the hood, then the rim. The pupil is PUPIL_BACK behind the rim plane (model.py assumption).

Retention (STAGE2A §2.8): both caps are removable parts next to the child's hands and face; as on the OP-1 lids, two
thin vertical ribs on opposite inside walls (+x, -x) press lightly on the tube. Undone by fingers: pull the cap off.
"""
import json
import math
import os
import shutil
import sys

from build123d import (Align, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, Vector, extrude, loft)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "OP-1", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
import op_1  # noqa: E402  the tube, its fits and the rib approach: one standard, read-only

EXP = "OP-3"

# ---------------- from OP-1 (the standard; never retyped) ----------------
TUBE_OUT = op_1.TUBE_OUT          # 50.0 tube outside (square)
TUBE_WALL = op_1.TUBE_WALL        # 1.2
TUBE_IN = TUBE_OUT - 2 * TUBE_WALL   # 47.6 tube inside
TUBE_R = op_1.TUBE_R              # 3.0 outside corner radius
TUBE_L = op_1.TUBE_L              # 63.8
BED_CH = op_1.BED_CH              # 0.4 first-layer chamfer, every bed edge and every edge that enters a bore
LID_CLEAR = op_1.LID_CLEAR        # 0.45 free/sliding fit (+0.35...+0.50): cap skirt over the tube, printed to printed
L_DELTA = op_1.L_DELTA            # 0.20 L variant: skirt + 0.20 (adjustable feature; tape round the tube end if loose)
MACHINE_VAR = op_1.MACHINE_VAR    # 0.15 printer variation used in every check
INNER_R = op_1.INNER_R            # 1.0 skirt inside corner radius (< TUBE_R: corners never bind)
FACE_T = op_1.LID_FACE_T          # 1.2 cap face thickness (slit cap: the zero plane)
SKIRT_L = op_1.LID_SKIRT          # 8.0 skirt length over the tube
WALL = op_1.LID_WALL              # 1.2 skirt wall (non-load-bearing)
# rib height RIB_H 0.35 and width RIB_W 4.0 live in op_1 and are used through op_1._ribs()

# ---------------- slit cap ----------------
SLIT_W = 0.8             # optical aperture, not a fit (model.py ASSUMPTIONS slit_w 0.8, range 0.6-1.05); across x
SLIT_L = 20.0            # slit length along y (upright when the triangle is on top); model.py INPUTS slit_len
SLIT_LAND = 0.4          # straight land of the slit above the bed chamfer; above it a 45-degree countersink (thin edge)

# ---------------- eye cap ----------------
WIN_W = 30.0             # window across (x, the way the colours spread); model.py INPUTS W; contract measurement window
WIN_H = 20.0             # window up (y)
WIN_R = 1.0              # window corner radius
HOOD_H = 12.0            # hood depth, eye cap face to rim (model.py film_to_rim = face 1.2 + hood 12 + film set-back)
RIM_IN_W = 44.0          # rim opening across at the rim (x); the hood inside narrows from here to the window
RIM_IN_H = 40.0          # rim opening up (y); slopes 30 / 40 deg (corners about 43) from vertical: <= 45, no overhang
RIM_IN_R = 3.0           # rim opening corner radius
RIM_BAND = 3.5           # rim band round the opening at the rim (outside 51 x 47; it rests round the eye)
RIM_OUT_R = 2.2          # rim outside corner radius (= the skirt's outside corner: the taper's corners stay under 45 deg)
RIM_EDGE = 0.6           # chamfer on the rim's outer edge at the bed (blunt edge; first-layer chamfer)

# ---------------- marks ----------------
MPAD_T = 0.6             # mark pad thickness on the +y outside of each skirt: wall 1.2 + 0.6, so a 0.6 cut leaves 1.2
MPAD_W = 18.0            # mark pad width (x)
MARK_D = 0.6             # cut depth of every mark (>= 0.6)
TRI_H = 5.0              # triangle mark: height (>= 3 mm), apex towards the eye on both caps
TRI_W = 5.0              # triangle mark: base width
VAR_H = 4.0              # size letter M / L, cut beside the triangle (>= 3 mm)
MARK_DX = 4.5            # triangle at -MARK_DX, letter at +MARK_DX (x)

# ---------------- the lens card (bought: cut from grating glasses by the grown-up) ----------------
CARD_T_MIN, CARD_T_MAX = 0.3, 0.6   # card thickness range (spec 7), bought object
CARD_T = 0.4             # nominal card thickness (film assumed in the middle of the card)
CARD_BORDER_X = 3.0      # card border round the window, across (tape never on the window)
CARD_BORDER_Y = 5.0      # card border round the window, up and down (the tape strips go here)
CARD_MARGIN = 0.8        # card edge to the tube's inside wall, each side (card always inside the bore, clear of the ribs)
SMALL_PART = 30.0        # GUIDANCE 7.1: a part under 30 mm is a small part

# ---------------- the procedure (spec 13; model.py) ----------------
SRC_DIST = 50.0          # slit to the screen (about 5 cm), from the zero
PUPIL_BACK = 6.0         # pupil behind the rim plane, rim resting round the eye (model.py ASSUMPTIONS pupil_back)
HAND_AWAY = 100.0        # planned failure: the eye a hand (about 10 cm) behind the rim

CH_RISE = 1.15           # 45-degree surfaces are drawn 1.15 high per 1 across (41 deg): the mesh check counts 45.0 as over 45
EPS = 0.001             # boolean overlap only; no effect on any size
CUT_OVER = 0.5           # cutters run this far past the face they open; no effect on any size


# ---------------- helpers ----------------
def _rr(z, w, h, r):
    return Plane.XY.offset(z) * RectangleRounded(w, h, r)


def _rect(z, w, h):
    return Plane.XY.offset(z) * Rectangle(w, h)


def skirt_in(var="M"):
    return TUBE_OUT + LID_CLEAR + (L_DELTA if var == "L" else 0.0)


def outside(var="M"):
    return skirt_in(var) + 2 * WALL


def cap_h(part):
    return FACE_T + SKIRT_L if part == "slit_cap" else HOOD_H + FACE_T + SKIRT_L


def _skirt_cavity(li, z0, H):
    """skirt opening from z0 to the mouth at H, with a 45-degree lead-in at the mouth (as the OP-1 lids)."""
    return Pos(0, 0, z0) * extrude(RectangleRounded(li, li, INNER_R), amount=H - z0 + CUT_OVER) \
        + loft([_rr(H - BED_CH, li, li, INNER_R), _rr(H + EPS, li + 2 * BED_CH + 2 * EPS, li + 2 * BED_CH + 2 * EPS, INNER_R + BED_CH)], ruled=True)


def _mark_pad(lo, z_full, H):
    """pad on the +y outside of the skirt, full thickness from z_full to H, 45-degree bevel below (no overhang)."""
    y0 = lo / 2 - 0.2
    pts = [(y0, z_full - (MPAD_T + 0.2) * CH_RISE), (lo / 2 + MPAD_T, z_full), (lo / 2 + MPAD_T, H), (y0, H)]
    prof = Plane.YZ * Polygon(*pts, align=None)
    return extrude(prof, amount=MPAD_W / 2, both=True)


def _marks(lo, z_c, var, apex_up):
    """triangle (apex towards +z if apex_up) and size letter, cut MARK_D into the pad's +y face, centred at height z_c."""
    pl = Plane(origin=(0, lo / 2 + MPAD_T + CUT_OVER, z_c), x_dir=(1, 0, 0), z_dir=(0, 1, 0))  # local +y = global -z
    s = -1.0 if apex_up else 1.0
    tri = Polygon((-MARK_DX - TRI_W / 2, -s * TRI_H / 2), (-MARK_DX + TRI_W / 2, -s * TRI_H / 2), (-MARK_DX, s * TRI_H / 2), align=None)
    cut = extrude(pl * tri, amount=CUT_OVER + MARK_D, dir=(0, -1, 0))   # explicit direction: into the pad
    let = extrude(pl * (Pos(MARK_DX, 0) * stroke_text(var, height=VAR_H)), amount=CUT_OVER + MARK_D, dir=(0, -1, 0))
    return cut + let


# ---------------- parts ----------------
def slit_cap(var="M"):
    """face down; upright slit on the axis; skirt up with two ribs; triangle and letter on the +y pad."""
    li, lo = skirt_in(var), outside(var)
    H = cap_h("slit_cap")
    ro = INNER_R + WALL
    body = loft([_rr(0, lo - 2 * BED_CH, lo - 2 * BED_CH, ro - BED_CH), _rr(BED_CH, lo, lo, ro)], ruled=True) \
        + Pos(0, 0, BED_CH) * extrude(RectangleRounded(lo, lo, ro), amount=H - BED_CH)
    body = body + _mark_pad(lo, BED_CH + MPAD_T, H)
    body = body - _skirt_cavity(li, FACE_T, H)
    body = body + op_1._ribs(li, FACE_T, H, lead_top=True)
    # the slit: bed chamfer, land, inside countersink (thin edge); cut from below the bed to above the face
    cs_h = FACE_T - BED_CH - SLIT_LAND
    slit = loft([_rect(-CUT_OVER, SLIT_W + 2 * (BED_CH + CUT_OVER), SLIT_L + 2 * (BED_CH + CUT_OVER)),
                 _rect(BED_CH, SLIT_W, SLIT_L)], ruled=True) \
        + Pos(0, 0, BED_CH - EPS) * extrude(Rectangle(SLIT_W, SLIT_L), amount=SLIT_LAND + 2 * EPS) \
        + loft([_rect(BED_CH + SLIT_LAND, SLIT_W, SLIT_L),
                _rect(FACE_T + CUT_OVER, SLIT_W + 2 * (cs_h + CUT_OVER), SLIT_L + 2 * (cs_h + CUT_OVER))], ruled=True)
    body = body - slit
    body = body - _marks(lo, mark_z("slit_cap"), var, apex_up=True)   # +z of the slit cap points to the eye
    return body


def eye_cap(var="M"):
    """rim down; hood narrowing to the window; face; skirt up with two ribs; triangle and letter on the +y pad."""
    li, lo = skirt_in(var), outside(var)
    H = cap_h("eye_cap")
    ro = INNER_R + WALL
    # outer: the rim band (RIM_BAND round the opening) with a chamfered edge at the bed, then the outside widens at
    # <= 45 degrees (CH_RISE) to the skirt's size: lighter than a straight wall, and every rim edge is blunt
    rw, rh = RIM_IN_W + 2 * RIM_BAND, RIM_IN_H + 2 * RIM_BAND
    z1 = RIM_EDGE * CH_RISE
    zt = z1 + max(lo - rw, lo - rh) / 2 * CH_RISE
    outer = loft([_rr(0, rw - 2 * RIM_EDGE, rh - 2 * RIM_EDGE, RIM_OUT_R - RIM_EDGE), _rr(z1, rw, rh, RIM_OUT_R),
                  _rr(zt, lo, lo, ro)], ruled=True) \
        + Pos(0, 0, zt) * extrude(RectangleRounded(lo, lo, ro), amount=H - zt)
    body = outer + _mark_pad(lo, HOOD_H + FACE_T, H)
    # hood inside: frustum from the rim opening to the window, with a first-layer chamfer at the rim
    def hood_at(z):
        k = z / HOOD_H
        return (RIM_IN_W + (WIN_W - RIM_IN_W) * k, RIM_IN_H + (WIN_H - RIM_IN_H) * k, RIM_IN_R + (WIN_R - RIM_IN_R) * k)
    zc = BED_CH * CH_RISE                     # top of the first-layer chamfer (BED_CH wide at the bed)
    w1, h1, r1 = hood_at(zc)
    g = BED_CH + CUT_OVER / CH_RISE           # chamfer offset continued below the bed (cutter only)
    hood = loft([_rr(-CUT_OVER, w1 + 2 * g, h1 + 2 * g, r1 + g), _rr(zc, w1, h1, r1)], ruled=True) \
        + loft([_rr(zc, w1, h1, r1), _rr(HOOD_H, WIN_W, WIN_H, WIN_R)], ruled=True) \
        + Pos(0, 0, HOOD_H) * extrude(RectangleRounded(WIN_W, WIN_H, WIN_R), amount=FACE_T + CUT_OVER)
    body = body - hood
    body = body - _skirt_cavity(li, HOOD_H + FACE_T, H)
    body = body + op_1._ribs(li, HOOD_H + FACE_T, H, lead_top=True)
    body = body - _marks(lo, mark_z("eye_cap"), var, apex_up=False)   # -z of the eye cap (the rim) points to the eye
    return body


def mark_z(part):
    """height of the marks' centre in part coordinates (middle of the full-thickness pad)."""
    if part == "slit_cap":
        return (BED_CH + MPAD_T + cap_h("slit_cap")) / 2
    return (HOOD_H + FACE_T + cap_h("eye_cap")) / 2


# ---------------- the posed catcher (one zero: the slit) ----------------
def Z():
    """every station along the axis, mm from the slit (the slit cap's outer face), +z towards the eye."""
    z = {"slit": 0.0, "slit_cap_inner_face": FACE_T, "tube_front_end": FACE_T, "tube_back_end": FACE_T + TUBE_L}
    z["eye_cap_inner_face"] = z["tube_back_end"]                    # the tube's end rests on the face (card inside the bore)
    z["film"] = z["eye_cap_inner_face"] - CARD_T / 2                # film in the middle of the card
    z["film_range"] = [round(z["eye_cap_inner_face"] - CARD_T_MAX / 2, 2), round(z["eye_cap_inner_face"] - CARD_T_MIN / 2, 2)]
    z["eye_cap_outer_face"] = z["eye_cap_inner_face"] + FACE_T
    z["rim"] = z["eye_cap_outer_face"] + HOOD_H
    z["pupil"] = z["rim"] + PUPIL_BACK
    z["pupil_hand_away"] = z["pupil"] + HAND_AWAY
    z["screen"] = -SRC_DIST
    return z


def posed(var="M", ribs=False):
    zz = Z()
    h = op_1.RIB_H
    if not ribs:
        op_1.RIB_H = 0.0
    try:
        S = slit_cap(var)
        E = Pos(0, 0, zz["rim"]) * Rot(0, 180, 0) * eye_cap(var)   # turned about y: the +y pad (triangle) stays on top
    finally:
        op_1.RIB_H = h
    T = Pos(0, 0, FACE_T) * op_1.tube()
    card = Pos(0, 0, zz["eye_cap_inner_face"] - CARD_T_MAX) * extrude(Rectangle(card_max(), card_max()), amount=CARD_T_MAX - EPS)
    return {"slit_cap": S, "tube": T, "eye_cap": E, "card_max": card}


# ---------------- the card ----------------
def card_min():
    return (WIN_W + 2 * CARD_BORDER_X, WIN_H + 2 * CARD_BORDER_Y)


def card_max():
    return TUBE_IN - 2 * CARD_MARGIN


# ---------------- optics (model.py, with the CAD's distances) ----------------
def model_params():
    import expect as EX
    mod = EX.load_model(EXP)
    p = EX.nominal_params(mod)
    planned = {k: p[k] for k in ("L_film", "film_to_rim", "W", "slit_len", "slit_w", "src_dist", "hand_away", "pupil_back")}
    zz = Z()
    p["L_film"] = zz["film"]
    p["film_to_rim"] = zz["rim"] - zz["film"]
    p["W"], p["slit_len"], p["slit_w"], p["src_dist"], p["hand_away"] = WIN_W, SLIT_L, SLIT_W, SRC_DIST, HAND_AWAY
    return mod, p, planned


def hood_clear(p):
    """every first-order ray (400-700 nm) that reaches the pupil through the window stays inside the hood's opening at
    every height between the face and the rim (pupil off the axis -4..+4 mm, set back 3..10 mm). Returns the least
    margin in mm."""
    mod = model_params()[0]
    worst = 1e9
    zz = Z()
    for pb in (3.0, 6.0, 10.0):
        for s in (-4.0, 0.0, 4.0):
            for lam in range(400, 701, 10):
                th = math.radians(mod.theta_deg(float(lam), p))
                for sign in (1, -1):
                    e_film = zz["rim"] + pb - zz["film"]
                    x_win = s + sign * e_film * math.tan(th)           # where the ray crosses the film plane
                    if abs(x_win) > WIN_W / 2:
                        continue                                       # not seen (the window stops it)
                    for k in range(0, 13):
                        zh = HOOD_H * k / 12                           # height in the hood from the rim (part z)
                        x = s + sign * (pb + zh) * math.tan(th)
                        half = (RIM_IN_W + (WIN_W - RIM_IN_W) * zh / HOOD_H) / 2
                        worst = min(worst, half - abs(x))
    return worst


# ---------------- checks ----------------
def fits():
    rows = []
    for var in ("M", "L"):
        for dv in (-MACHINE_VAR, 0.0, MACHINE_VAR):
            for dt in (-MACHINE_VAR, 0.0, MACHINE_VAR):
                cl = (skirt_in(var) + dv) - (TUBE_OUT + dt)
                rows.append({"fit": "cap skirt over the tube (both caps)", "var": var, "opening_dv": dv, "tube_dt": dt,
                             "clearance_mm": round(cl, 3), "rib_press_mm": round(op_1.RIB_H - cl / 2, 3)})
    return rows


def assembly_checks():
    out = {}
    # 1 mating pairs, nominal and +-0.15: the same asserts as the OP-1 lids (same skirt, same ribs, same fit class)
    for r in fits():
        if r["var"] == "L" or not (r["opening_dv"] < 0 and r["tube_dt"] > 0):
            assert r["clearance_mm"] >= 0.15 - 1e-9 or (r["var"] == "M" and r["clearance_mm"] >= 0.0), r
        assert r["clearance_mm"] >= -1e-9, f"cannot go on: {r}"
        if not (r["opening_dv"] > 0 and r["tube_dt"] < 0) and r["var"] == "M":
            assert r["rib_press_mm"] > 0.0, f"ribs do not touch: {r}"
        if r["var"] == "L" and r["opening_dv"] < 0:
            assert r["rib_press_mm"] > 0.0, f"L ribs do not touch when the printer prints small: {r}"
        assert op_1.rib_strain(max(0.0, r["rib_press_mm"])) <= 0.015, f"rib strain: {r}"
    for r in fits():
        if r["opening_dv"] == 0 and r["tube_dt"] == 0:
            out[f"1 skirt over the tube ({r['var']}): clearance / rib press per side mm"] = (r["clearance_mm"], r["rib_press_mm"])
    worst = max(r["rib_press_mm"] for r in fits())
    out["1 rib strain at the largest press (<= 1.5 %)"] = f"{100 * op_1.rib_strain(worst):.2f} % at {worst:.3f} mm"
    for var in ("M", "L"):
        rel = op_1._rr_diag(skirt_in(var) - MACHINE_VAR, INNER_R) - op_1._rr_diag(TUBE_OUT + MACHINE_VAR, TUBE_R)
        assert rel >= 0.2, rel
    out["1 corner relief (worst printer) mm"] = round(op_1._rr_diag(skirt_in() - MACHINE_VAR, INNER_R) - op_1._rr_diag(TUBE_OUT + MACHINE_VAR, TUBE_R), 2)
    # 2 openings and interfaces on the exported solids
    for var in ("M", "L"):
        S = slit_cap(var)
        assert S.is_valid and len(S.solids()) == 1, f"slit cap {var}: one solid"
        zl = BED_CH + SLIT_LAND / 2
        for y in (0.0, SLIT_L / 2 - 0.1, -(SLIT_L / 2 - 0.1)):
            assert not S.is_inside(Vector(0, y, zl)) and not S.is_inside(Vector(SLIT_W / 2 - 0.05, y, zl)), "slit open"
        assert S.is_inside(Vector(SLIT_W / 2 + 0.1, 0, zl)) and S.is_inside(Vector(0, SLIT_L / 2 + 0.1, zl)), "slit no larger than drawn at the land"
        assert S.is_inside(Vector(SLIT_W / 2 + 2.0, 0, FACE_T / 2)), "face solid beside the slit"
        E = eye_cap(var)
        assert E.is_valid and len(E.solids()) == 1, f"eye cap {var}: one solid"
        zw = HOOD_H + FACE_T / 2
        assert not E.is_inside(Vector(WIN_W / 2 - 0.1, 0, zw)) and not E.is_inside(Vector(0, WIN_H / 2 - 0.1, zw)), "window open"
        assert E.is_inside(Vector(WIN_W / 2 + 0.2, 0, zw)) and E.is_inside(Vector(0, WIN_H / 2 + 0.2, zw)), "window no larger than drawn"
        assert not E.is_inside(Vector(RIM_IN_W / 2 - 1.0, 0, 0.6)) and not E.is_inside(Vector(0, RIM_IN_H / 2 - 1.0, 0.6)), "rim open"
        for P, H in ((S, cap_h("slit_cap")), (E, cap_h("eye_cap"))):
            zs = H - SKIRT_L / 2
            assert not P.is_inside(Vector(skirt_in(var) / 2 - 0.05, -10, zs)), "skirt opening at its nominal size"
            assert P.is_inside(Vector(skirt_in(var) / 2 - op_1.RIB_H + 0.05, 0, zs)), "rib present (retention)"
            assert P.is_inside(Vector(-(skirt_in(var) / 2 - op_1.RIB_H + 0.05), 0, zs)), "rib present (retention)"
            # the triangle is cut and leaves >= 1.2 mm of wall
            assert not P.is_inside(Vector(-MARK_DX, outside(var) / 2 + MPAD_T - MARK_D / 2, mark_z("slit_cap" if P is S else "eye_cap"))), "triangle cut"
            assert MPAD_T + WALL - MARK_D >= 1.2 - 1e-9
        bs, be = S.bounding_box().size, E.bounding_box().size
        out[f"2 slit cap {var} / eye cap {var} bbox"] = ((round(bs.X, 2), round(bs.Y, 2), round(bs.Z, 2)), (round(be.X, 2), round(be.Y, 2), round(be.Z, 2)))
    out["2 slit / window / ribs / triangle on the solids"] = f"slit {SLIT_W} x {SLIT_L} open at the land; window {WIN_W} x {WIN_H} open; ribs present; marks cut, wall 1.2 under them"
    # 3 posed: slit cap, tube, eye cap (ribs excluded: they press by design), and the largest lens card
    P = posed()
    for a, b in (("slit_cap", "tube"), ("tube", "eye_cap"), ("slit_cap", "eye_cap"), ("card_max", "tube"), ("card_max", "eye_cap")):
        v = (P[a] & P[b]).volume
        assert v < 1.0, f"{a} and {b} overlap {v:.2f} mm3"
    zz = Z()
    bbE = P["eye_cap"].bounding_box()
    assert abs(bbE.max.Z - zz["rim"]) < 0.01 and abs(bbE.min.Z - (zz["tube_back_end"] - SKIRT_L)) < 0.01, "eye cap pose"
    # both triangles on +y (the same side) in the pose
    for nm, zc in (("slit_cap", mark_z("slit_cap")), ("eye_cap", zz["rim"] - mark_z("eye_cap"))):
        assert not P[nm].is_inside(Vector(MARK_DX if nm == "eye_cap" else -MARK_DX, outside() / 2 + MPAD_T - MARK_D / 2, zc)), f"{nm} triangle on +y"
    out["3 posed slit cap / tube / eye cap / card overlaps (ribs excluded) mm3"] = "< 1"
    out["3 stations from the slit mm"] = {k: (round(v, 2) if isinstance(v, float) else v) for k, v in zz.items()}
    # 4 snap fits: none. Rib spring fit (strain above), undone by fingers: pull the cap straight off.
    # 5 the mechanism, with the CAD's distances
    mod, p, planned = model_params()
    R = mod.RESULTS
    seen_rim, seen_hand = R["seen_rim"][1](p), R["seen_hand"][1](p)
    assert seen_rim >= 0.99, f"band not all in view at the rim: {seen_rim}"
    assert seen_hand <= 0.05, f"planned failure does not happen: {seen_hand}"
    for pb in mod.ASSUMPTIONS["pupil_back"]["range"]:
        for po in mod.ASSUMPTIONS["pupil_off"]["range"]:
            q = dict(p, pupil_back=pb, pupil_off=po)
            assert R["seen_rim"][1](q) >= 0.99 and R["seen_hand"][1](q) <= 0.05, (pb, po)
    hc = hood_clear(p)
    assert hc > 1.0, f"the hood clips the band: margin {hc:.2f}"
    assert WIN_W / 2 < TUBE_IN / 2 - 1.0, "the tube's bore frames the window"
    assert SLIT_L <= WIN_H + 1e-9 and WIN_W > WIN_H, "the slit is upright (along y), the window wide along x"
    pb_ = place_all(mod, p)
    assert pb_["blue"] < pb_["green"] < pb_["red"], pb_
    out["5 share of the band seen: rim round the eye / a hand away"] = (round(seen_rim, 2), round(seen_hand, 2))
    out["5 least hood margin round the seen rays mm"] = round(hc, 2)
    out["5 places blue / green / red (share of the white band)"] = (round(pb_["blue"], 2), round(pb_["green"], 2), round(pb_["red"], 2))
    # 6 household / bought items: the lens card, smallest and largest, thinnest and thickest
    cmin, cmax = card_min(), card_max()
    assert min(cmin) >= SMALL_PART, "lens card smaller than 30 mm"
    assert cmin[0] >= WIN_W + 2 * CARD_BORDER_X and cmin[1] >= WIN_H + 2 * CARD_BORDER_Y
    assert cmax <= TUBE_IN - 2 * CARD_MARGIN + 1e-9 and cmax < skirt_in() - 2 * op_1.RIB_H, "card clear of the ribs"
    assert (cmax / 2) * math.sqrt(2) < op_1._rr_diag(TUBE_IN, TUBE_R - TUBE_WALL) - 0.2, "card corners inside the bore"
    assert cmax >= cmin[0], "card range not empty"
    # the tube's end lands on the face, outside the card: the stop does not depend on the card's thickness
    assert cmax / 2 < TUBE_IN / 2, "card inside the bore"
    out["6 lens card min / max mm (window covered; inside the bore, clear of the ribs)"] = (cmin, round(cmax, 2))
    out["6 film from the slit at card 0.6 / 0.3 mm"] = zz["film_range"]
    # 7 mass sanity
    cm = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cm):
        d = json.load(open(cm))
        vols = {nm: fn().volume for nm, fn in PARTS.items()}
        for q in d["parts"]:
            nm = os.path.basename(q["file"])[:-4]
            assert q["est_grams"] >= 0.25 * vols[nm] / 1000 * 1.24, f"{nm}: estimate below 0.25 x solid mass"
        g = d["summary"]["total_grams"]
        out["7 mass sanity"] = f"ok ({g} g, {'>= 10 % under 72 g' if g <= 0.9 * 72 else 'LESS than 10 % under 72 g'})"
    # 8 raised loads: none (hand-held, nothing stands on anything). Retention: ribs asserted on the solids above.
    out["8 raised loads"] = "none; retention by the ribs (asserted)"
    return out


def place_all(mod, p):
    return {c: mod.place(c, p) for c in ("blue", "green", "red")}


# ---------------- outputs ----------------
def oracle():
    mod, p, planned = model_params()
    R = mod.RESULTS
    zz = Z()
    pl = {c: round(mod.place(c, p), 2) for c in ("blue", "green", "red", "yellow")}
    lit = {c: round(mod.lit_in_white(c, p), 2) for c in ("blue", "green", "red")}
    e = zz["pupil"] - zz["film"]
    th_v, th_r = mod.theta_deg(400.0, p), mod.theta_deg(700.0, p)
    th2 = mod.theta_deg(400.0, p, order=2)
    grams = None
    cm = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cm):
        d = json.load(open(cm))
        grams = round(sum(q["est_grams"] * q.get("qty_in_episode", 0) for q in d["parts"]), 1)
    o = {
        "slit_to_screen": round(SRC_DIST / 10, 1),
        "eye_at_rim": round(zz["rim"], 1),
        "hand_away": round(HAND_AWAY / 10, 1),
        "window": WIN_W,
        "card_min": card_min()[0],
        "card_max": round(card_max(), 1),
        "mass": grams,
        "_units": {"slit_to_screen": "cm from the slit", "eye_at_rim": "mm, rim from the slit", "hand_away": "cm behind the rim",
                   "window": "mm across", "card_min": "mm (x 30)", "card_max": "mm (square)", "mass": "g, slit cap + eye cap, model estimate"},
        "zero": "the slit: the outer face of the slit cap; +z towards the eye",
        "stations_mm": {k: (round(v, 2) if isinstance(v, float) else v) for k, v in zz.items()},
        "evidence": {
            "place_blue": pl["blue"], "place_green": pl["green"], "place_red": pl["red"],
            "yellow_lights": "the green and the red places (stripes at %.2f and %.2f; nothing at the blue place)" % (pl["green"], pl["red"]),
            "lit_in_white_blue": lit["blue"], "lit_in_white_green": lit["green"], "lit_in_white_red": lit["red"],
            "bright_blue": round(R["bright_blue"][1](p), 2),
            "angle_violet_deg": round(th_v, 1), "angle_red_deg": round(th_r, 1), "second_band_from_deg": round(th2, 1),
            "seen_rim": round(R["seen_rim"][1](p), 2), "seen_hand": round(R["seen_hand"][1](p), 2),
            "seen_hand_7cm": round(mod.seen_share(p, 70.0), 2),
            "blur_nm": round(R["blur"][1](p), 1),
            "band_on_window_mm": {"violet": round(e * math.tan(math.radians(th_v)), 1), "red": round(e * math.tan(math.radians(th_r)), 1),
                                  "note": "where the rays to the pupil (rim round the eye, pupil 6 mm behind the rim) cross the film, from the window's centre, on each side (x); the window's half-width is %.1f" % (WIN_W / 2)},
            "hand_away_field_deg": round(math.degrees(math.atan((WIN_W / 2) / (zz["pupil_hand_away"] - zz["film"]))), 1),
            "eye_at_rim_field_deg": round(math.degrees(math.atan((WIN_W / 2) / (zz["pupil"] - zz["film"]))), 1),
            "patch_on_screen_mm": round(SLIT_L * (SRC_DIST + zz["film"]) / zz["film"], 1),
        },
        "planned": planned,
        "cad_vs_planned": {"L_film": [planned["L_film"], round(p["L_film"], 2)], "film_to_rim": [planned["film_to_rim"], round(p["film_to_rim"], 2)],
                           "rim_from_slit": [78.5, round(zz["rim"], 2)],
                           "why": "the lens card (at most 46 mm) sits inside the tube's 47.6 mm bore, so the tube's end rests on the eye cap's face and the film is half a card in front of it, not on the tube's end"},
        "profile_look": ["the grown-up shows a picture at full brightness", "slit about 5 cm from the middle of the screen",
                         "rim of the eye cap round one eye, the other eye closed", "look a little to the left or the right of the line",
                         "tick near end / middle / far end on the results card"],
        "profile_failure": ["eye a hand (about 10 cm) behind the rim", "only the line", "rim round the eye", "a band of colours on each side of the line"],
        "variants_routes": {
            "slit_cap_L": "help row 'a cap won't go on (tight fit)' -> a grown-up prints the slit cap L before the next session (test fit, page 2)",
            "eye_cap_L": "help row 'a cap won't go on (tight fit)' -> a grown-up prints the eye cap L before the next session (test fit, page 2)",
            "tape": "help row 'a cap falls off (loose fit)' -> one layer of tape round that end of the tube (no print)",
            "turn_slit_cap": "help row 'colours run up and down' -> pull the slit cap off, turn it until its triangle is on top (same side as the eye cap's), push it back",
        },
        "science_truth_table": {
            "why_68": {"white": True, "red": f"lights only the far end ({pl['red']})", "green": f"middle ({pl['green']})", "blue": f"near end ({pl['blue']})"},
            "why_912": {"every picture": True, "order": "blue %.2f < green %.2f < red %.2f" % (pl["blue"], pl["green"], pl["red"])},
            "order": {"white": True, "red": True, "green": True, "blue": True, "yellow": True, "torch on paper": True, "daylight on paper": True,
                      "note": "sin(theta) = lambda / d: the angle grows with the wavelength for every light"},
            "eye": {"rim": f"{R['seen_rim'][1](p):.2f} of the band seen", "hand away": f"{R['seen_hand'][1](p):.2f} seen"},
        },
        "_note": ("model estimate: experiments/OP-3/model.py at its nominal values with the distances from op_3.py (film %.2f mm, "
                  "film to rim %.2f mm, window %s, slit %s x %s). Every length from the slit. Not bench-tested."
                  % (p["L_film"], p["film_to_rim"], WIN_W, SLIT_W, SLIT_L)),
    }
    return o


def features():
    zz = Z()
    lo = outside()
    f = []
    H = cap_h("slit_cap")
    f += [{"part": "slit_cap", "feature": "slit", "xyz": [0, 0, 0], "face": "outer face (bed face), centre; upright along y", "size_mm": [SLIT_W, SLIT_L]},
          {"part": "slit_cap", "feature": "slit_top_end", "xyz": [0, SLIT_L / 2, 0], "face": "outer face"},
          {"part": "slit_cap", "feature": "slit_bottom_end", "xyz": [0, -SLIT_L / 2, 0], "face": "outer face"},
          {"part": "slit_cap", "feature": "triangle_mark", "xyz": [-MARK_DX, round(lo / 2 + MPAD_T, 2), round(mark_z("slit_cap"), 2)], "face": "outside +y (top), apex towards +z (towards the eye)", "height_mm": TRI_H},
          {"part": "slit_cap", "feature": "variant_letter", "xyz": [MARK_DX, round(lo / 2 + MPAD_T, 2), round(mark_z("slit_cap"), 2)], "face": "outside +y, beside the triangle", "height_mm": VAR_H},
          {"part": "slit_cap", "feature": "skirt_mouth", "xyz": [0, 0, H], "face": "top in print; goes over the tube's front end"},
          {"part": "slit_cap", "feature": "rib", "xyz": [round(skirt_in() / 2 - op_1.RIB_H, 2), 0, FACE_T + SKIRT_L / 2], "face": "inside +x and -x"}]
    He = cap_h("eye_cap")
    f += [{"part": "eye_cap", "feature": "rim", "xyz": [0, round(lo / 2, 2), 0], "face": "bed face in print; rests round one eye", "opening_mm": [RIM_IN_W, RIM_IN_H]},
          {"part": "eye_cap", "feature": "rim_opening", "xyz": [0, 0, 0], "face": "bed face, centre"},
          {"part": "eye_cap", "feature": "window", "xyz": [0, 0, HOOD_H], "face": "bottom of the hood (seen from the rim), centre", "size_mm": [WIN_W, WIN_H], "long_axis": "x"},
          {"part": "eye_cap", "feature": "window_corner", "xyz": [WIN_W / 2, WIN_H / 2, HOOD_H], "face": "hood side"},
          {"part": "eye_cap", "feature": "face_inside", "xyz": [0, 0, HOOD_H + FACE_T], "face": "inside the skirt: the lens card is taped here, centred on the window"},
          {"part": "eye_cap", "feature": "card_outline_min", "xyz": [card_min()[0] / 2, card_min()[1] / 2, HOOD_H + FACE_T], "face": "inside the skirt; card at least %g x %g, centred" % card_min()},
          {"part": "eye_cap", "feature": "card_outline_max", "xyz": [card_max() / 2, card_max() / 2, HOOD_H + FACE_T], "face": "inside the skirt; card at most %.0f x %.0f, centred" % (card_max(), card_max())},
          {"part": "eye_cap", "feature": "tape_top", "xyz": [0, round(WIN_H / 2 + CARD_BORDER_Y / 2, 2), HOOD_H + FACE_T], "face": "inside: tape strip across the card's top border onto the face (never over the window)"},
          {"part": "eye_cap", "feature": "tape_bottom", "xyz": [0, -round(WIN_H / 2 + CARD_BORDER_Y / 2, 2), HOOD_H + FACE_T], "face": "inside: tape strip across the card's bottom border"},
          {"part": "eye_cap", "feature": "card_arrow", "xyz": [0, 0, HOOD_H + FACE_T], "face": "inside: the grown-up's arrow (across the way the colours spread) lies along x, the window's 30 mm side", "direction": [1, 0, 0]},
          {"part": "eye_cap", "feature": "triangle_mark", "xyz": [-MARK_DX, round(lo / 2 + MPAD_T, 2), round(mark_z("eye_cap"), 2)], "face": "outside +y (top), apex towards -z (the rim, the eye)", "height_mm": TRI_H},
          {"part": "eye_cap", "feature": "variant_letter", "xyz": [MARK_DX, round(lo / 2 + MPAD_T, 2), round(mark_z("eye_cap"), 2)], "face": "outside +y, beside the triangle", "height_mm": VAR_H},
          {"part": "eye_cap", "feature": "skirt_mouth", "xyz": [0, 0, He], "face": "top in print; goes over the tube's back end"},
          {"part": "eye_cap", "feature": "rib", "xyz": [round(skirt_in() / 2 - op_1.RIB_H, 2), 0, HOOD_H + FACE_T + SKIRT_L / 2], "face": "inside +x and -x"}]
    # the posed catcher: one zero (the slit), z towards the eye; the eye cap is turned about y, so +y (top) stays +y
    mod, p, _ = model_params()
    e = zz["pupil"] - zz["film"]
    xv, xr = e * math.tan(math.radians(mod.theta_deg(400.0, p))), e * math.tan(math.radians(mod.theta_deg(700.0, p)))
    r2 = lambda v: round(v, 2)
    f += [{"part": "assembly", "feature": "screen", "xyz": [0, 0, r2(zz["screen"])], "face": "the phone screen, about 5 cm in front of the slit (middle of the screen on the axis)"},
          {"part": "assembly", "feature": "slit", "xyz": [0, 0, 0], "face": "the zero; slit upright (y)"},
          {"part": "assembly", "feature": "tube_front_end", "xyz": [0, 0, r2(zz["tube_front_end"])], "face": "rests on the slit cap's face"},
          {"part": "assembly", "feature": "tube_back_end", "xyz": [0, 0, r2(zz["tube_back_end"])], "face": "rests on the eye cap's face"},
          {"part": "assembly", "feature": "film", "xyz": [0, 0, r2(zz["film"])], "face": "the lens card's film, inside the tube's end"},
          {"part": "assembly", "feature": "window", "xyz": [0, 0, r2(zz["eye_cap_outer_face"])], "face": "eye cap window, long side along x"},
          {"part": "assembly", "feature": "rim", "xyz": [0, 0, r2(zz["rim"])], "face": "rests round one eye"},
          {"part": "assembly", "feature": "eye", "xyz": [0, 0, r2(zz["pupil"])], "face": "the pupil, rim round the eye (the eye every result is computed for)"},
          {"part": "assembly", "feature": "eye_hand_away", "xyz": [0, 0, r2(zz["pupil_hand_away"])], "face": "planned failure: the eye a hand behind the rim"},
          {"part": "assembly", "feature": "slit_cap_triangle", "xyz": [-MARK_DX, r2(lo / 2 + MPAD_T), r2(mark_z("slit_cap"))], "face": "+y (top); apex towards the eye"},
          {"part": "assembly", "feature": "eye_cap_triangle", "xyz": [MARK_DX, r2(lo / 2 + MPAD_T), r2(zz["rim"] - mark_z("eye_cap"))], "face": "+y (top), the same side as the slit cap's; apex towards the eye"},
          {"part": "assembly", "feature": "band_violet_on_film", "xyz": [r2(xv), 0, r2(zz["film"])], "face": "and at -x: the near end of the band where the rays to the eye cross the film"},
          {"part": "assembly", "feature": "band_red_on_film", "xyz": [r2(xr), 0, r2(zz["film"])], "face": "and at -x: the far end of the band"},
          {"part": "assembly", "feature": "colours_spread", "xyz": [0, 0, r2(zz["film"])], "face": "the colours spread along x (left and right of the line), never along y while both triangles are on top", "direction": [1, 0, 0]}]
    f.append({"part": "placements", "feature": "how each part goes on",
              "slit_cap": "skirt over the tube's front end (either end of the tube), slit upright, triangle on top",
              "eye_cap": "skirt over the tube's other end, rim towards the eye, triangle on top on the same side as the slit cap's",
              "lens_card": "taped by the grown-up inside the eye cap's face, centred on the window, arrow along the window's long side (x), two tape strips on the top and bottom borders",
              "eye": "rim resting round one eye, the other eye closed (pupil about %.0f mm behind the rim, %.1f mm from the slit)" % (PUPIL_BACK, zz["pupil"]),
              "phone": "held by the grown-up, middle of the screen about 5 cm in front of the slit"})
    return f


PARTS = {"slit_cap": lambda: slit_cap("M"), "eye_cap": lambda: eye_cap("M"),
         "slit_cap_L": lambda: slit_cap("L"), "eye_cap_L": lambda: eye_cap("L")}
QTY = {"slit_cap": 1, "eye_cap": 1, "slit_cap_L": 0, "eye_cap_L": 0}

SCREENS = {"1_white": (255, 255, 255), "2_red": (255, 0, 0), "3_green": (0, 255, 0), "4_blue": (0, 0, 255), "5_yellow": (255, 255, 0)}
SCREEN_PX = (1440, 3200)   # portrait, 20:9; fills any phone screen at full brightness (spec 7: at least 2400 px tall)

SCREENS_README = """# OP-3 colour pictures

Five plain full-screen pictures for the Rainbow Catcher, one colour each, pure sRGB, {w} x {h} px (portrait):

| file | colour | used |
|---|---|---|
| 1_white.png | white (255, 255, 255) | the white picture |
| 2_red.png | red (255, 0, 0) | the red picture |
| 3_green.png | green (0, 255, 0) | the green picture |
| 4_blue.png | blue (0, 0, 255) | the blue picture |
| 5_yellow.png | yellow (255, 255, 0) | the yellow picture (Try this too, 9-12) |

The day before: copy them to the phone (or open this folder on it). On session day show each picture full screen
(open it and zoom it to fill the screen), screen brightness full, night mode and any blue-light filter off. Any
plain full-screen picture of the same colour works as well.
"""


def write_screens():
    """the colour pictures: experiments/OP-3/screens/ (master) and dist/print/OP-3/screens/ (print_pack.py rewrites
    dist/print/OP-3/, so run this after it)."""
    from PIL import Image
    src = os.path.join(ROOT, "experiments", EXP, "screens")
    os.makedirs(src, exist_ok=True)
    for nm, rgb in SCREENS.items():
        Image.new("RGB", SCREEN_PX, rgb).save(os.path.join(src, nm + ".png"), optimize=True)
    open(os.path.join(src, "README.md"), "w").write(SCREENS_README.format(w=SCREEN_PX[0], h=SCREEN_PX[1]))
    dst = os.path.join(ROOT, "dist", "print", EXP)
    if os.path.isdir(dst):
        shutil.rmtree(os.path.join(dst, "screens"), ignore_errors=True)
        shutil.copytree(src, os.path.join(dst, "screens"))
        how = os.path.join(dst, "HOW_TO_PRINT.md")
        if os.path.exists(how):
            s = open(how, encoding="utf-8").read()
            if "screens/" not in s:
                s = s.rstrip("\n") + ("\n\n## The tube (not in this folder)\nThe catcher's body is the OP-1 tube, unchanged. "
                                      "If you do not have it, print `dist/print/OP-1/single_parts/tube.3mf` (on end, no supports).\n"
                                      "\n## Colour pictures (not printed)\n`screens/` holds the five plain full-screen "
                                      "pictures the phone shows (white, red, green, blue; yellow for Try this too). Copy them to "
                                      "the phone the day before; see `screens/README.md`.\n")
                open(how, "w", encoding="utf-8").write(s)
    return src


if __name__ == "__main__":
    if "--screens" in sys.argv:
        print("screens:", write_screens())
        sys.exit(0)
    chk = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    out = os.path.join(HERE, "out")
    for nm, fn in PARTS.items():
        p = fn()
        export_part(p, out, nm)
        bb = p.bounding_box().size
        print(f"{nm}: {bb.X:.2f} x {bb.Y:.2f} x {bb.Z:.2f}  vol {p.volume / 1000:.2f} cm3")
    o = oracle()
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    print("oracle:", {k: v for k, v in o.items() if not isinstance(v, (dict, list))})
