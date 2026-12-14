#!/usr/bin/env python3
"""DY-2 The Longest Spin: top A (weight in a middle hub), top B (weight in an edge ring), two spindles, a starter (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-w6-036, an Onshape forum lesson idea,
licence not stated, read for understanding only): no geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/DY-2/cad/dy_2.py

Frames. "Spin frame": the spindle's tip touches the table at z = 0; the top's underside sits TIP_OUT above it. The files are
in print orientation: the tops flat on their underside (z = 0, as they spin), the spindle standing on its handle end with
the tip up (5 mm brim), the starter flat.
- top A / top B: one disc 64 mm across. Top A: a thin web and a thick middle hub (letter A on the hub). Top B: a web, a thick
  edge ring and a small boss round the bore (letter B on the ring). Same solid volume (same mass at 100 % infill, within
  MASS_TOL_G). A D-shaped bore takes the spindle; the D-flat carries the string's twist into the top.
- spindle (x2; M default, S one coupon step thinner): 7 mm D-flat rod, 70 mm; rounded tip; depth groove (its upper edge
  meets the top's underside when the tip sticks out TIP_OUT); letter T (tape mark) on the flat inside the bore; winding line
  (V groove) at the same height for both tops; arrow (winding way) and the size letter on the flat above the fork.
- starter: a flat handle with a window and a two-prong fork; the slot (free fit) holds the spindle upright above the
  winding line while the string is pulled.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, Vector, extrude, offset, revolve, SlotOverall)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "DY-2"))
from cadlib import export_part, stroke_text  # noqa: E402

DENSITY = 1.24e-3                # g/mm3, PLA (the project's mass model); tops printed at 100 % infill
MASS_TOL_G = 0.5                 # stage 1: top A and top B weigh the same within 0.5 g
MACHINE_VAR = 0.15               # +-0.15 printer variation used in the checks

# ---- spindle and its fit in the tops
SPINDLE_D = {"M": 7.0, "S": 6.85}   # S: one coupon-ladder step (0.15) thinner; adjustable feature, letter cut on the flat
SPINDLE_FLAT_R = 2.7             # D-flat: the flat lies 2.7 mm from the axis (0.8 mm deep on 7.0); carries the twist
FIT_CLEAR = 0.05                 # press fit (class -0.05...+0.10): spindle M in the top's bore, printed to printed
BORE_D = SPINDLE_D["M"] + FIT_CLEAR          # 7.05 round part of the D-bore
BORE_FLAT_R = SPINDLE_FLAT_R + FIT_CLEAR / 2  # 2.725 flat of the D-bore (same clearance on the flat)
TAPE_T = 0.05                    # one turn of clear tape (adjustable feature for a loose spindle): +0.10 on the diameter
SPINDLE_L = 60.0
TIP_R = 1.5                      # rounded tip radius (spec: 1.5 mm rounded tip)
TIP_FLAT_R = 0.3                 # a 0.6 mm flat at the very tip (no mesh pole; a 0.4 % change of the tip)
TIP_CONE_Z = 6.0                 # the tip cone reaches the full 7 mm here (spin frame)
TIP_OUT = 8.0                    # tip sticks out 8 mm under the top's underside (contract tip_depth); depth groove's upper edge
GROOVE_D = 0.6                   # V grooves (depth groove, winding line): 0.6 deep, 1.2 wide, 45-degree flanks
WIND_LINE_Z = 38.0               # winding line (spin frame): the same string length on both tops
MARK_D = 0.6                     # every cut mark 0.6 mm deep
TAPE_MARK_Z = 11.0               # letter T on the flat, inside the bore for both tops (A bore 8-20, B bore 8-14)
ARROW_Z = 48.5                   # winding arrow on the flat (above the fork)
SIZE_Z = 54.5                    # size letter M / S on the flat
FLAT_MARK_H = 3.0                # letters and arrow on the 4.4 mm wide flat: 3 mm tall

# ---- tops (print frame = use frame shifted by TIP_OUT)
TOP_D = 64.0
WEB_A_T = 1.2                    # top A web
HUB_A_H = 12.0                   # top A hub height (bed to top face)
HUB_A_D = 31.2                   # top A hub diameter: set so that top A's solid volume equals top B's (asserted)
WEB_B_T = 1.6                    # top B web
RING_B_ID = 48.0                 # top B ring 64 / 48
RING_B_H = 6.0
BOSS_B_D = 13.0                  # top B boss round the bore: 6 mm of bore length (wall 2.98 mm round the 7.05 bore)
EDGE_CH = 0.6                    # top edges chamfered 0.6
BED_CH = 0.4                     # first-layer chamfer: bed-face edge of every bore and of every edge that enters one
LETTER_H = {"A": 7.0, "B": 5.0}
LETTER_C = {"A": (0.0, -9.5), "B": (0.0, -(RING_B_ID + TOP_D) / 4)}

# ---- starter
ST_L, ST_W, ST_T = 95.0, 30.0, 6.0
SLOT_CLEAR = 1.0                 # free fit (class +0.35...+0.50 exceeded on purpose): the spindle turns freely in the fork
SLOT_W = SPINDLE_D["M"] + SLOT_CLEAR   # 8.0 (spec: slot 8 mm)
SLOT_L = 18.0                    # from the fork's end to the bottom of the slot
WIN_L, WIN_W = 46.0, 14.0        # lightening window in the handle
WIN_X = -16.0                    # window centre (x), handle centred on x = 0, fork at +x
FORK_GAP = 2.0                   # the fork's underside stays at least this far above every top's body (posed check)
EPS, EXT = 0.01, 1.0


def _revolve(pts):
    return revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)


# ------------------------------------------------------------------ tops
def body_a():
    r, h, w, c = TOP_D / 2, HUB_A_H, WEB_A_T, EDGE_CH
    rh = HUB_A_D / 2
    pts = [(0, 0), (r - BED_CH, 0), (r, BED_CH), (r, w - 0.5 * (w - BED_CH)), (r - (w - BED_CH) / 2, w),
           (rh, w), (rh, h - c), (rh - c, h), (0, h)]
    return _revolve(pts)


def body_b():
    r, ri, h, w, c = TOP_D / 2, RING_B_ID / 2, RING_B_H, WEB_B_T, EDGE_CH
    rb = BOSS_B_D / 2
    pts = [(0, 0), (r - BED_CH, 0), (r, BED_CH), (r, h - c), (r - c, h), (ri + c, h), (ri, h - c), (ri, w),
           (rb, w), (rb, h - c), (rb - c, h), (0, h)]
    return _revolve(pts)


def d_profile(d, flat_r, grow=0.0):
    """D shape in XY: circle of diameter d + 2 grow, cut by the flat at x = flat_r + grow."""
    r = d / 2 + grow
    fr = flat_r + grow
    a0 = math.acos(fr / r)
    pts = [(r * math.cos(a0 + (2 * math.pi - 2 * a0) * i / 72), r * math.sin(a0 + (2 * math.pi - 2 * a0) * i / 72)) for i in range(73)]
    return Polygon(*pts, align=None)


def bore_cutter(h):
    c = Pos(0, 0, -EXT) * extrude(d_profile(BORE_D, BORE_FLAT_R), h + 2 * EXT)
    lead = extrude(d_profile(BORE_D, BORE_FLAT_R, BED_CH + EXT), BED_CH + EXT, taper=45)   # bed-face first-layer chamfer
    c = c + Pos(0, 0, -EXT) * lead
    top = Pos(0, 0, h + EXT) * Rot(180, 0, 0) * extrude(d_profile(BORE_D, BORE_FLAT_R, BED_CH + EXT), BED_CH + EXT, taper=45)
    return c + top


def letter_cut(which, z_top):
    sk = Pos(*LETTER_C[which]) * stroke_text(which, height=LETTER_H[which])
    return Pos(0, 0, z_top - MARK_D) * extrude(sk, MARK_D + EXT)


def top(which):
    if which == "A":
        b, h = body_a(), HUB_A_H
    else:
        b, h = body_b(), RING_B_H
    b = b - bore_cutter(h) - letter_cut(which, h)
    return b


# ------------------------------------------------------------------ spindle (spin frame: tip at z = 0)
def spindle_spin(var="M"):
    d = SPINDLE_D[var]
    R = d / 2
    # rounded tip: sphere radius TIP_R centred at z = TIP_R, tangent cone to R at TIP_CONE_Z
    zc = TIP_R
    L = TIP_CONE_Z - zc
    beta = math.atan2(R - TIP_R, L)    # cone half-angle (approximate tangent; the joint is a blunt kink, no overhang)
    ph0 = math.asin(TIP_FLAT_R / TIP_R)
    zc = TIP_R * math.cos(ph0)         # sphere centre: the flat lies on z = 0
    pts = [(0, 0), (TIP_FLAT_R, 0)]
    phi_end = math.pi / 2 - beta
    for i in range(1, 13):
        ph = ph0 + (phi_end - ph0) * i / 12    # from the small flat round to the tangent point
        pts.append((TIP_R * math.sin(ph), zc - TIP_R * math.cos(ph)))
    g = GROOVE_D
    zd = TIP_OUT - g                   # depth groove: V from TIP_OUT - 2g to TIP_OUT, deepest at TIP_OUT - g
    zw = WIND_LINE_Z
    pts += [(R, TIP_CONE_Z), (R, zd - g), (R - g, zd), (R, zd + g), (R, zw - g), (R - g, zw), (R, zw + g),
            (R, SPINDLE_L - BED_CH), (R - BED_CH, SPINDLE_L), (0, SPINDLE_L)]
    s = _revolve(pts)
    s = s - Pos(SPINDLE_FLAT_R + 5, 0, SPINDLE_L / 2) * Box(10, 20, SPINDLE_L + 2 * EXT)   # the D-flat, tip to end
    s = s - flat_marks(var)
    return s


def _on_flat(sk, z):
    """a sketch drawn in (u = along y, v = along z) cut MARK_D into the flat at x = SPINDLE_FLAT_R, centred at height z."""
    pl = Plane(origin=(SPINDLE_FLAT_R + EXT, 0, z), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))
    return pl * extrude(sk, MARK_D + EXT)


def arrow_sketch():
    hw, sw, L = FLAT_MARK_H / 2, 0.9, 4.0       # arrow across the flat (the way the string winds), head 3 mm tall
    pts = [(-L / 2, -sw / 2), (L / 2 - 1.6, -sw / 2), (L / 2 - 1.6, -hw), (L / 2, 0), (L / 2 - 1.6, hw), (L / 2 - 1.6, sw / 2), (-L / 2, sw / 2)]
    return Polygon(*pts, align=None)


def flat_marks(var):
    m = _on_flat(stroke_text("T", height=FLAT_MARK_H), TAPE_MARK_Z)
    m = m + _on_flat(arrow_sketch(), ARROW_Z)
    m = m + _on_flat(Rot(0, 0, 180) * stroke_text(var, height=FLAT_MARK_H), SIZE_Z)   # reads with the tip up
    return m


def spindle_print(var="M"):
    """the file: handle end on the bed, tip up (5 mm brim)."""
    return Pos(0, 0, SPINDLE_L) * Rot(180, 0, 0) * spindle_spin(var)


# ------------------------------------------------------------------ starter (print frame = use frame, flat)
def starter():
    outline = Pos(0, 0, 0) * Box(ST_L, ST_W, ST_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = outline.fillet(4.0, outline.edges().filter_by(Axis.Z))
    x_bot = ST_L / 2 - SLOT_L
    slot2d = Pos((x_bot + ST_L / 2 + 5) / 2, 0) * SlotOverall(ST_L / 2 + 5 - x_bot + SLOT_W, SLOT_W)
    s = s - Pos(0, 0, -EXT) * extrude(slot2d, ST_T + 2 * EXT)
    lead = extrude(offset(slot2d, BED_CH + EXT), BED_CH + EXT, taper=45)
    s = s - Pos(0, 0, -EXT) * lead - Pos(0, 0, ST_T + EXT) * Rot(180, 0, 0) * lead
    win = Pos(WIN_X, 0) * SlotOverall(WIN_L, WIN_W)
    s = s - Pos(0, 0, -EXT) * extrude(win, ST_T + 2 * EXT)
    return s


def slot_bottom_x():
    return ST_L / 2 - SLOT_L + SLOT_W / 2   # centre of the round slot bottom (spindle axis when pushed home)


# ------------------------------------------------------------------ mass properties
def mass_props(shape):
    """volume (mm3), mass (g, 100 % infill), centre of mass z, I about the z axis through the centre (g mm2)."""
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    from OCP.gp import gp_Ax1, gp_Pnt, gp_Dir
    pr = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, pr)
    v = pr.Mass()
    c = pr.CentreOfMass()
    Iz = pr.MomentOfInertia(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(0, 0, 1)))   # mm5 (unit density), axis = spin axis
    return {"vol_mm3": v, "g": v * DENSITY, "com": (c.X(), c.Y(), c.Z()), "Iz_gmm2": Iz * DENSITY}


def posed(which, var="M"):
    """spin frame: spindle tip at 0, top's underside at TIP_OUT."""
    return Pos(0, 0, TIP_OUT) * top(which), spindle_spin(var)


def body_top_z(which):
    return TIP_OUT + (HUB_A_H if which == "A" else RING_B_H)


def starter_posed():
    """fork round the spindle above the winding line, slot bottom on the spindle's axis side (string pulled along -y)."""
    return Pos(-slot_bottom_x(), 0, WIND_LINE_Z + GROOVE_D + 1.0) * starter()


# ------------------------------------------------------------------ fits and checks
def fits():
    rows = {}
    for v, d in SPINDLE_D.items():
        n = BORE_D - d
        rows[f"spindle_{v}_in_bore"] = {"nominal": round(n, 3), "bore_-0.15": round(n - MACHINE_VAR, 3), "bore_+0.15": round(n + MACHINE_VAR, 3),
                                         "with_tape": round(n - 2 * TAPE_T, 3)}
    rows["spindle_in_fork"] = {"nominal": round(SLOT_W - SPINDLE_D["M"], 3),
                               "worst (slot -0.15, spindle +0.15)": round(SLOT_W - SPINDLE_D["M"] - 2 * MACHINE_VAR, 3)}
    return rows


def assembly_checks():
    res = {}
    # 1. mating pairs
    assert -0.05 <= FIT_CLEAR <= 0.10, "press class"
    assert abs(SPINDLE_D["M"] - SPINDLE_D["S"] - 0.15) < 1e-9
    assert BORE_D - SPINDLE_D["S"] - MACHINE_VAR >= FIT_CLEAR - 1e-9, "S must take a bore that is 0.15 tight"
    assert BORE_D - SPINDLE_D["M"] + MACHINE_VAR - 2 * TAPE_T <= 0.10 + 1e-9, "tape brings a loose bore back to press"
    assert SLOT_W - SPINDLE_D["M"] - 2 * MACHINE_VAR >= 0.35, "fork must stay free at the worst printer"
    res["fits"] = fits()
    tops = {w: top(w) for w in "AB"}
    sp = {v: spindle_spin(v) for v in SPINDLE_D}
    # 2. holes and interfaces on the exported solids
    for w, t in tops.items():
        h = HUB_A_H if w == "A" else RING_B_H
        for z in (0.1, h / 2, h - 0.1):
            assert not t.is_inside(Vector(0, 0, z)) and not t.is_inside(Vector(BORE_FLAT_R - 0.05, 0, z)), (w, z)
            assert not t.is_inside(Vector(-BORE_D / 2 + 0.05, 0, z))
            assert t.is_inside(Vector(BORE_FLAT_R + 0.6, 0, z)) and t.is_inside(Vector(-BORE_D / 2 - 0.6, 0, z)), (w, z, "bore wall")
        assert t.is_inside(Vector(0, -TOP_D / 2 + 1.0, 0.5)), "web reaches the rim"
    for v, s in sp.items():
        assert s.is_inside(Vector(0, 0, 0.3)) and s.is_inside(Vector(0, 0, SPINDLE_L - 0.3))
        assert not s.is_inside(Vector(SPINDLE_FLAT_R + 0.05, 0, 30)) and s.is_inside(Vector(SPINDLE_FLAT_R - 0.7, 0, 30))
        assert not s.is_inside(Vector(-SPINDLE_D[v] / 2 + GROOVE_D - 0.1, 0, TIP_OUT - GROOVE_D)), "depth groove"
        assert not s.is_inside(Vector(-SPINDLE_D[v] / 2 + GROOVE_D - 0.1, 0, WIND_LINE_Z)), "winding line"
        assert not s.is_inside(Vector(SPINDLE_FLAT_R - 0.3, 0, TAPE_MARK_Z)), "tape mark T cut"
    st = starter()
    xb = slot_bottom_x()
    assert not st.is_inside(Vector(xb, 0, ST_T / 2)) and not st.is_inside(Vector(ST_L / 2 - 0.5, 0, ST_T / 2)), "slot open"
    assert st.is_inside(Vector(xb, SLOT_W / 2 + 1.0, ST_T / 2)) and st.is_inside(Vector(xb, -SLOT_W / 2 - 1.0, ST_T / 2)), "prongs"
    # 3. posed: spindle M in each top, starter round the spindle; no overlaps; the fork clears the top's body
    res["posed"] = {}
    for w in "AB":
        t, s = posed(w, "M")
        stp = starter_posed()
        v1, v2, v3 = (t & s).volume, (t & stp).volume, (s & stp).volume
        assert v1 < 1.0 and v2 < 1.0 and v3 < 1.0, (w, v1, v2, v3)
        gap = (WIND_LINE_Z + GROOVE_D + 1.0) - body_top_z(w)
        assert gap >= FORK_GAP, (w, gap)
        tip = TIP_OUT
        res["posed"][f"top_{w}"] = {"top_x_spindle_mm3": round(v1, 3), "fork_x_top_mm3": round(v2, 3), "fork_x_spindle_mm3": round(v3, 3),
                                    "tip_out_mm": tip, "fork_above_body_mm": round(gap, 1),
                                    "winding_zone_mm": round(WIND_LINE_Z - body_top_z(w), 1)}
    # 4. snap fits: none
    res["snap_fits"] = "none; the spindle is a press fit, pulled out by fingers (hold the top's edge, pull the spindle's handle end)"
    # 5. computed measurements: masses and inertias
    mp = {w: mass_props(tops[w]) for w in "AB"}
    msp = mass_props(sp["M"])
    dm = abs(mp["A"]["g"] - mp["B"]["g"])
    assert dm <= MASS_TOL_G, f"tops differ by {dm:.3f} g"
    res["mass"] = {w: {"g_100pc": round(mp[w]["g"], 2), "I_z_gmm2": round(mp[w]["Iz_gmm2"]), "com_z_print_mm": round(mp[w]["com"][2], 2)}
                   for w in "AB"}
    res["mass"]["difference_g"] = round(dm, 3)
    res["mass"]["spindle_M"] = {"g_100pc": round(msp["g"], 2), "I_z_gmm2": round(msp["Iz_gmm2"], 1), "com_z_spin_mm": round(msp["com"][2], 2)}
    # 6. household: the string on the spindle
    res["household"] = {"string_mm": [0.3, 1.0], "winding_zone_mm": {w: round(WIND_LINE_Z - body_top_z(w), 1) for w in "AB"},
                        "turns_for_40cm": round(400 / (math.pi * SPINDLE_D["M"]), 1),
                        "layers_at_1mm_string_top_A": round(400 / (math.pi * SPINDLE_D["M"]) * 1.0 / (WIND_LINE_Z - body_top_z("A")), 2)}
    # 8. raised loads: none. Loose part next to the string: the spindle in its top (press fit + D-flat, not gravity).
    res["raised_loads"] = "none: each top spins on its own tip on the table, inside the box lid"
    res["retention"] = "spindle in the top: press fit +0.05 on the D-bore (D-flat keys the twist); asserted on the exported solids above"
    return res, mp, msp


# ------------------------------------------------------------------ oracle and features
def _model():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import importlib
    import model
    importlib.reload(model)
    return model


def h_com(mp, msp, which):
    """centre of mass of top + spindle above the tip (spin frame)."""
    m_t, m_s = mp[which]["g"], msp["g"]
    z_t = mp[which]["com"][2] + TIP_OUT
    z_s = msp["com"][2]
    return (m_t * z_t + m_s * z_s) / (m_t + m_s)


def oracle(mp, msp):
    import statistics
    import random
    m = _model()
    p0 = {k: v["value"] for k, v in m.INPUTS.items()}
    p0.update({k: v["value"] for k, v in m.ASSUMPTIONS.items()})
    rng = random.Random(20261126)
    tA, tB = [], []
    for _ in range(2000):
        p = dict(p0, **{k: rng.uniform(*m.ASSUMPTIONS[k]["range"]) for k in m.ASSUMPTIONS})
        tA.append(m.t_A(p)); tB.append(m.t_B(p))
    q = lambda xs, f: sorted(xs)[int(f * (len(xs) - 1))]
    g = (mp["A"]["g"] + mp["B"]["g"]) / 2
    return {
        "mass_tops": round(g), "mass_logbook": round(g),
        "mass_top_A_g": round(mp["A"]["g"], 2), "mass_top_B_g": round(mp["B"]["g"], 2),
        "tip_depth": TIP_OUT, "string_len": 60,
        "tA_nominal_s": round(m.t_A(p0), 1), "tB_nominal_s": round(m.t_B(p0), 1),
        "tA_p05_s": round(q(tA, 0.05), 1), "tA_p95_s": round(q(tA, 0.95), 1),
        "tB_p05_s": round(q(tB, 0.05), 1), "tB_p95_s": round(q(tB, 0.95), 1),
        "B_over_A_nominal": round(m.t_B(p0) / m.t_A(p0), 2),
        "tA_low": 5, "tB_high": 50,
        "I_A_gmm2": round(mp["A"]["Iz_gmm2"]), "I_B_gmm2": round(mp["B"]["Iz_gmm2"]),
        "I_B_over_I_A": round(mp["B"]["Iz_gmm2"] / mp["A"]["Iz_gmm2"], 2),
        "h_A_mm": round(h_com(mp, msp, "A"), 1), "h_B_mm": round(h_com(mp, msp, "B"), 1),
        "evidence_912": {"same_mass_g": round(g, 1), "weight_far_out": "top B: ring 24-32 mm from the axis",
                         "weight_near_middle": f"top A: hub within {HUB_A_D / 2:.1f} mm of the axis"},
        "profile_string_start": ["wind to the line", "pull", "spin upright", "slow down", "wobble", "edge touches the lid"],
        "note": "times: model.py with the CAD inertias, 2000 draws over the assumption ranges (p05-p95); booklet ranges tA_low / tB_high are the rounded 'often' bounds; model estimates, not timed",
    }


def features():
    F = []
    for w in "AB":
        h = HUB_A_H if w == "A" else RING_B_H
        F += [{"part": f"top_{w.lower()}", "feature": "bore", "xyz": [0, 0, h], "face": "top face, D-shaped hole for the spindle"},
              {"part": f"top_{w.lower()}", "feature": f"letter_{w}", "xyz": [LETTER_C[w][0], LETTER_C[w][1], h], "face": "top face, cut 0.6 deep"},
              {"part": f"top_{w.lower()}", "feature": "edge", "xyz": [TOP_D / 2, 0, h / 2 if w == "B" else WEB_A_T / 2], "face": "rim"}]
    F.append({"part": "top_a", "feature": "thick_middle_hub", "xyz": [HUB_A_D / 2, 0, HUB_A_H / 2], "face": f"hub side, {HUB_A_D:.1f} across, {HUB_A_H:.0f} tall"})
    F.append({"part": "top_b", "feature": "thick_edge_ring", "xyz": [(TOP_D + RING_B_ID) / 4, 0, RING_B_H], "face": "ring top, 64/48, 6 tall"})
    sp = [("tip", 0.0, "rounded tip, 1.5 mm radius"), ("depth_groove", TIP_OUT, "upper edge of the V groove; meets the top's underside"),
          ("tape_mark_T", TAPE_MARK_Z, "letter T on the flat (one turn of tape here if loose)"),
          ("winding_line", WIND_LINE_Z, "V groove: wind the string up to here"), ("winding_arrow", ARROW_Z, "arrow on the flat: the way to wind"),
          ("size_letter", SIZE_Z, "M or S on the flat"), ("handle_end", SPINDLE_L, "top end (flick here)")]
    F += [{"part": "spindle", "feature": n, "xyz": [0, 0, z], "face": f + " (spin frame: tip at z = 0)"} for n, z, f in sp]
    F += [{"part": "starter", "feature": "fork_slot", "xyz": [slot_bottom_x(), 0, ST_T], "face": f"slot {SLOT_W:.0f} mm wide, open at the fork's end"},
          {"part": "starter", "feature": "handle_window", "xyz": [WIN_X, 0, ST_T], "face": "hold the handle here"},
          {"part": "assembly", "feature": "top_underside_spin", "xyz": [0, 0, TIP_OUT], "face": "spin frame: the top sits 8 mm above the table"},
          {"part": "assembly", "feature": "fork_height_spin", "xyz": [0, 0, WIND_LINE_Z + GROOVE_D + 1.0], "face": "underside of the starter round the spindle"}]
    return F


PARTS = {"top_a": lambda: top("A"), "top_b": lambda: top("B"), "spindle": lambda: spindle_print("M"),
         "starter": starter, "spindle_S": lambda: spindle_print("S")}

if __name__ == "__main__":
    chk, mp, msp = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    if "--no-export" not in sys.argv:
        out = os.path.join(HERE, "out")
        for nm, fn in PARTS.items():
            p = fn()
            export_part(p, out, nm)
            bb = p.bounding_box()
            print(f"{nm}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} (zmin {bb.min.Z:.2f}) vol {p.volume / 1000:.3f} cm3")
    o = oracle(mp, msp)
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    print("oracle:", o)
