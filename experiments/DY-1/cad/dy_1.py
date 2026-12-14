#!/usr/bin/env python3
"""DY-1 Straw Rocket Range (run 7): one launcher with three fixed holes (5, 45, 80 degrees) and a former (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-211, read for understanding only):
no geometry, text or images taken from any published straw rocket launcher. No outside dimension is used.
The run-5 bottle CAD (experiments/DY-1/superseded_run5/) is superseded and not reused.
Run:  .venv/bin/python experiments/DY-1/cad/dy_1.py   (asserts, meshes, oracle.json, features.json, parts.json)

Frame (both parts in their print orientation, z up, bed at z = 0):
  x  down the lane; x = 0 is the launch line (the front edge of the launcher's foot touches it); the child lies at -x.
  y  across the lane; seen from behind (looking +x) +y is on the left. Holes left to right: 5 (y +PITCH), 45 (0), 80 (-PITCH).
  z  up from the ground.
launcher  a flat foot (FOOT_X x FOOT_Y x FOOT_T, its front edge on the line) and three hole bodies. Each hole body is a
          rhombus prism (pointed top and bottom, faces 52 deg from horizontal) round a bore HOLE_D, HOLE_L long along its
          axis; the axis meets the back face HOLE_BACK_X behind the line and HOLE_BACK_Z above the ground. The back face is
          tilted so it never faces more than BACK_FACE_MAX_DEG below horizontal (an 80-degree hole's square-cut end would
          be a flat overhang). Bores of the 5 and 45 holes are teardrops (roof at TEAR_DEG) so no inside surface hangs
          over 45 deg; the round part below holds the straw. A thin web (WEB_T, in the x-z plane) carries each body's
          lower ridge down to the foot, and one cross wall (WALL_T, in the y-z plane) ties the three webs together.
          Marks cut into the foot's top: the numbers 5, 45, 80 behind the back end of each hole, read from behind;
          an arrow pointing down the lane.
former    a rod FORMER_D, FORMER_FREE long above a round knob KNOB_D x KNOB_H; printed standing on the knob, 5 mm brim.
Nothing printed carries air: the child's own bendy straw carries the breath; the launcher only holds it at an angle.
Retention (STAGE2A 2.8): the launcher is not a removable part next to a tube; the straw is held by the hole's 30 mm
length; the grown-up or the child holds the foot with one hand while the straw goes in and during the puff.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

EXP = "DY-1"

# ---------------- fits (each with its class) ----------------
STRAW_MIN = 5.0          # bought object: thinnest allowed straw (spec 8; home kit "straws", 5 to 7 mm)
STRAW_MAX = 7.0          # bought object: widest allowed straw
HOLE_D = 7.4             # bore that receives a bought straw: STRAW_MAX + 0.4 (>= +0.15 rule for bought objects, at -0.15 still +0.25)
                         # adjustable feature: one layer of tape round a thin straw; a straw over 7 mm is swapped (no printed variant)
FORMER_D = 7.5           # rocket former: the paper tube's inside >= FORMER_D, so it slides over any straw <= STRAW_MAX (free fit +0.5)
MACHINE_VAR = 0.15       # printer variation used in every fit check
BED_CH = 0.4             # first-layer chamfer on every bed edge; entry chamfer on every bore mouth
BORE_ENTRY = 0.6         # entry chamfer (countersink) on each bore's back mouth, where the straw goes in

# ---------------- launcher geometry (spec 7; model.py INPUTS) ----------------
ANGLES = (5.0, 45.0, 80.0)          # hole angles above the ground (the variable; marks "5", "45", "80")
PITCH = 30.0             # hole spacing across the lane (spec: about 25; 30 so a tape fin on one rocket clears the next body)
HOLE_L = 30.0            # bore length along its axis (holds the angle; model front_m = HOLE_L + 100 mm of straw in front)
HOLE_BACK_X = -40.0      # axis point of the back face: 40 mm behind the launch line (model.py hole_x_m)
HOLE_BACK_Z = 100.0      # ... 100 mm above the ground (model.py hole_h_m)
WALL_MIN = 1.6           # load-bearing wall round the bore (rule)
RHO_A = 6.7              # rhombus half-width across (y-like); inscribed distance = WALL to bore >= WALL_MIN
RHO_B = 8.7              # rhombus half-height (faces 52.4 deg from horizontal: under the 45-deg overhang limit)
TEAR_DEG = 50.0          # teardrop roof inclination from horizontal in the bore section (holes under TEAR_MAX_ANGLE)
TEAR_MAX_ANGLE = 60.0    # holes flatter than this get the teardrop roof (5 and 45)
BACK_FACE_MAX_DEG = 40.0 # back face normal never more than 40 deg below horizontal (face >= 50 deg from horizontal)
FOOT_X = 75.0            # foot depth along the lane (front edge on the line, x = 0 .. -FOOT_X)
FOOT_Y = 90.0            # foot width across the lane
FOOT_T = 3.0             # foot thickness (load-bearing plate)
WEB_T = 2.4              # web thickness (load path from each body to the foot)
WALL_T = 2.4             # cross wall thickness
WALL_X = -30.0           # cross wall centre (inside every web's x range)
WALL_H = 85.0            # cross wall top (below every body's lower ridge at WALL_X; asserted)
MARK_DEPTH = 0.8         # cut depth of every mark (>= 0.6)
NUM_H = 8.0              # number height (>= 3)
NUM_X = -60.0            # numbers' centre: behind the back ends, read from behind
ARROW = dict(y=-15.0, x0=-26.0, x1=-6.0, shaft_w=3.0, head_w=9.0, head_l=7.0)   # arrow down the lane (cut)

# ---------------- former ----------------
FORMER_FREE = 110.0      # rod length above the knob
KNOB_D = 20.0            # knob (printed on the bed)
KNOB_H = 20.0
FORMER_TIP_CH = 1.0      # chamfer at the rod's top so the paper slides off

# ---------------- straw and rocket (bought / paper; for checks and figures) ----------------
STRAW_FRONT = 100.0      # straw in front of the hole (spec 15; model front_m - HOLE_L)
ROCKET_L = 85.0          # paper rocket length on the straw (spec 9)
SHORT_ARM = 40.0         # bendy straw short arm, bend to mouth end (assumed, ordinary bendy straw; not measured)
BEND_R = 10.0            # bend radius of the bendy straw's corrugation (assumed)
EYE_ABOVE_MOUTH = 60.0   # child lying on the tummy, lips on the straw: eyes about 60 mm above and 20 mm behind the lips (assumed)
EYE_BEHIND_MOUTH = 20.0
FIN_SPAN = 12.0          # tape fin, half-span from the straw axis (assumed: two 12 mm tape fins)


def axis_dir(a):
    t = math.radians(a)
    return (math.cos(t), math.sin(t))


def perp_down(a):
    t = math.radians(a)
    return (math.sin(t), -math.cos(t))


def hole_y(i):
    return PITCH * (1 - i)       # 5 -> +PITCH (left from behind), 45 -> 0, 80 -> -PITCH


def back_normal(a):
    b = math.radians(min(a, BACK_FACE_MAX_DEG))
    return (-math.cos(b), -math.sin(b))     # outward normal of the back face in x-z


def place(a, y):
    """local frame (axis +x, up +z, origin at the back axis point) -> world"""
    return Pos(HOLE_BACK_X, y, HOLE_BACK_Z) * Rot(0, -a, 0)


def rhombus_prism(length, x0=0.0):
    sk = Plane.YZ.offset(x0) * Polygon((RHO_A, 0), (0, RHO_B), (-RHO_A, 0), (0, -RHO_B), align=None)   # local (y, z)
    return extrude(sk, amount=length)


def bore(a, length, x0):
    r = HOLE_D / 2
    c = Pos(x0, 0, 0) * Rot(0, 90, 0) * Cylinder(r, length, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if a < TEAR_MAX_ANGLE:
        f = math.radians(TEAR_DEG)
        tri = [(r * math.sin(f), r * math.cos(f)), (0, r / math.cos(f)), (-r * math.sin(f), r * math.cos(f)), (0, 0)]
        c = c + extrude(Plane.YZ.offset(x0) * Polygon(*tri, align=None), amount=length)
    return c


def half_space(nx, nz, px, pz, big=600.0):
    """solid on the side of the plane through (px, pz) opposite to the outward normal (nx, nz) (x-z plane, all y)"""
    ang = math.degrees(math.atan2(nz, nx))
    b = Box(big, big, big, align=(Align.MAX, Align.CENTER, Align.CENTER))       # occupies local x <= 0
    return Pos(px, 0, pz) * Rot(0, -ang, 0) * b


def hole_body(i):
    a = ANGLES[i]
    y = hole_y(i)
    ext = 2 * RHO_B + 5.0                     # extra length behind the axis point, trimmed by the back face
    body = place(a, y) * rhombus_prism(HOLE_L + ext, -ext)
    cut = place(a, y) * bore(a, HOLE_L + 2 * ext, -2 * ext)
    dx, dz = axis_dir(a)
    nbx, nbz = back_normal(a)
    keep_back = half_space(nbx, nbz, HOLE_BACK_X, HOLE_BACK_Z)
    keep_front = half_space(dx, dz, HOLE_BACK_X + HOLE_L * dx, HOLE_BACK_Z + HOLE_L * dz)
    body = (body & keep_back & keep_front)
    return body, cut


def ridge_points(i):
    """lower ridge of the body (x, z) at the back face and at the front face"""
    a = ANGLES[i]
    dx, dz = axis_dir(a)
    px, pz = perp_down(a)
    nbx, nbz = back_normal(a)
    r0 = (HOLE_BACK_X + RHO_B * px, HOLE_BACK_Z + RHO_B * pz)
    # ridge line r0 + t d meets the back plane n.(p - p0) = 0
    t_back = -(nbx * (r0[0] - HOLE_BACK_X) + nbz * (r0[1] - HOLE_BACK_Z)) / (nbx * dx + nbz * dz)
    t_front = HOLE_L      # the front face is perpendicular to the axis: ridge ends at t = HOLE_L
    return (r0[0] + t_back * dx, r0[1] + t_back * dz), (r0[0] + t_front * dx, r0[1] + t_front * dz)


def web(i):
    (xb, zb), (xf, zf) = ridge_points(i)
    up = 1.5                                   # into the body above the ridge
    pts = [(xb, FOOT_T - 0.2), (xb, zb + up), (xf, zf + up), (xf, FOOT_T - 0.2)]
    if xf - xb < 4.0:                          # the 80-degree body: its ridge is almost vertical; give the web some depth
        pts = [(xb, FOOT_T - 0.2), (xb, zb + up), (xf, zf + up), (xb + 6.0, FOOT_T - 0.2)]
    sk = Plane.XZ * Polygon(*pts, align=None)
    return Pos(0, hole_y(i), 0) * extrude(sk, amount=WEB_T / 2, both=True)


def ridge_z_at(i, x):
    (xb, zb), (xf, zf) = ridge_points(i)
    if not (min(xb, xf) <= x <= max(xb, xf)):
        return None
    return zb + (zf - zb) * (x - xb) / (xf - xb) if xf != xb else min(zb, zf)


def foot():
    f = Box(FOOT_X, FOOT_Y, FOOT_T, align=(Align.MAX, Align.CENTER, Align.MIN))
    bottom = f.edges().filter_by_position(Axis.Z, -0.01, 0.01)
    return f.chamfer(BED_CH, BED_CH, bottom)


def marks():
    cuts = []
    for i, a in enumerate(ANGLES):
        sk = stroke_text(f"{a:g}", height=NUM_H)
        s = Pos(NUM_X, hole_y(i), FOOT_T - MARK_DEPTH) * Rot(0, 0, -90) * sk
        cuts.append(extrude(s, amount=MARK_DEPTH + 1.0))
    A = ARROW
    hx = A["x1"] - A["head_l"]
    pts = [(A["x0"], A["y"] - A["shaft_w"] / 2), (hx, A["y"] - A["shaft_w"] / 2), (hx, A["y"] - A["head_w"] / 2), (A["x1"], A["y"]),
           (hx, A["y"] + A["head_w"] / 2), (hx, A["y"] + A["shaft_w"] / 2), (A["x0"], A["y"] + A["shaft_w"] / 2)]
    cuts.append(extrude(Plane.XY.offset(FOOT_T - MARK_DEPTH) * Polygon(*pts, align=None), amount=MARK_DEPTH + 1.0))
    return cuts


def cross_wall():
    return Pos(WALL_X, 0, FOOT_T - 0.2) * Box(WALL_T, 2 * PITCH, WALL_H - FOOT_T + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN))


def launcher():
    part = foot()
    cuts = []
    for i in range(3):
        b, c = hole_body(i)
        part = part + b + web(i)
        cuts.append(c)
    part = part + cross_wall()
    for i, c in enumerate(cuts):
        part = part - c
        # entry chamfer at the back mouth: a cone along the axis, widest at the back face
        a = ANGLES[i]
        cone = place(a, hole_y(i)) * (Pos(-3.0, 0, 0) * Rot(0, 90, 0) *
                                      Cone(HOLE_D / 2 + BORE_ENTRY + 3.0 * 1.0, HOLE_D / 2, 3.0 + BORE_ENTRY,
                                           align=(Align.CENTER, Align.CENTER, Align.MIN)))
        part = part - cone
    for m in marks():
        part = part - m
    return part


def former():
    k = Cylinder(KNOB_D / 2, KNOB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    k = k.chamfer(BED_CH, BED_CH, k.edges().filter_by_position(Axis.Z, -0.01, 0.01))
    k = k.chamfer(1.0, 1.0, k.edges().filter_by_position(Axis.Z, KNOB_H - 0.01, KNOB_H + 0.01))
    r = Pos(0, 0, KNOB_H - 0.5) * Cylinder(FORMER_D / 2, FORMER_FREE + 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    r = r.chamfer(FORMER_TIP_CH, FORMER_TIP_CH, r.edges().filter_by_position(Axis.Z, KNOB_H + FORMER_FREE - 0.01, KNOB_H + FORMER_FREE + 0.01))
    return k + r


# ---------------- checks ----------------
def straw_axis_point(i, t):
    a = ANGLES[i]
    dx, dz = axis_dir(a)
    return (HOLE_BACK_X + t * dx, hole_y(i), HOLE_BACK_Z + t * dz)


def assembly_checks(L=None):
    from build123d import Vector
    L = L or launcher()
    res = {}
    # 1 fits at nominal and +-0.15
    for dv in (-MACHINE_VAR, 0.0, MACHINE_VAR):
        assert HOLE_D + dv - STRAW_MAX >= 0.15 + 1e-9, ("straw fit", dv)
        assert FORMER_D + dv - STRAW_MAX >= 0.35 - 1e-9, ("former over straw", dv)
    res["fit_straw_hole"] = {"bore": HOLE_D, "straw": [STRAW_MIN, STRAW_MAX],
                             "clearance_mm": [round(HOLE_D - STRAW_MAX, 2), round(HOLE_D - STRAW_MIN, 2)],
                             "at_-0.15": round(HOLE_D - MACHINE_VAR - STRAW_MAX, 2), "at_+0.15": round(HOLE_D + MACHINE_VAR - STRAW_MIN, 2)}
    tilt = {s: round(math.degrees(math.atan((HOLE_D - s) / HOLE_L)), 1) for s in (STRAW_MIN, 6.0, STRAW_MAX)}
    res["straw_tilt_in_hole_deg"] = {"max_play_by_straw_mm": tilt, "with_one_tape_layer_on_5mm": round(math.degrees(math.atan((HOLE_D - STRAW_MIN - 2 * 0.12 * 2) / HOLE_L)), 1),
                                     "note": "worst play of a bare straw in the 30 mm bore (tip-to-tip in the hole); model tilt noise sd 2 deg"}
    # 2 holes exist on the exported solid: points along each axis are outside the part; wall points inside
    for i, a in enumerate(ANGLES):
        for t in (1.0, HOLE_L / 2, HOLE_L - 1.0):
            p = straw_axis_point(i, t)
            assert not L.is_inside(Vector(*p)), ("bore blocked", a, t)
            # a point in the wall (bore radius + 0.8 along the section's sideways direction, +-y)
            q = Vector(p[0], p[1] + HOLE_D / 2 + WALL_MIN / 2, p[2])
            assert L.is_inside(q), ("no wall", a, t)
        # the straw (STRAW_MAX) along the axis does not cross the part inside the bore
        dx, dz = axis_dir(a)
        straw = place(a, hole_y(i)) * (Pos(0.5, 0, 0) * Rot(0, 90, 0) * Cylinder(STRAW_MAX / 2, HOLE_L + STRAW_FRONT - 0.5,
                                                                                   align=(Align.CENTER, Align.CENTER, Align.MIN)))
        v = (L & straw).volume
        assert v < 1.0, ("straw hits the launcher", a, v)
        # the bent straw's short arm: from just behind the back face, back (-x) at about the hole height, clear of the part
        arm = Pos(HOLE_BACK_X - 12.0, hole_y(i), HOLE_BACK_Z - 12.0) * Rot(0, -90, 0) * Cylinder(STRAW_MAX / 2, 120.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        v2 = (L & arm).volume
        assert v2 < 1.0, ("short arm hits", a, v2)
        # the rocket with its fins on the straw in front of the hole clears the part and the other bodies
        rk = place(a, hole_y(i)) * (Pos(HOLE_L + STRAW_FRONT - ROCKET_L, 0, 0) * Rot(0, 90, 0) *
                                    Cylinder(FIN_SPAN, ROCKET_L, align=(Align.CENTER, Align.CENTER, Align.MIN)))
        v3 = (L & rk).volume
        assert v3 < 1.0, ("rocket and fins hit the launcher", a, v3)
    res["holes_on_solid"] = "bore axis points outside, wall points inside, straw 7 mm along the bore, short arm and rocket (fins 12 mm) clear: all three holes"
    # cross wall under every ridge it meets
    for i in range(3):
        z = ridge_z_at(i, WALL_X)
        if z is not None:
            assert WALL_H < z, ("wall over ridge", i, z)
    # 5 the launch geometry the model uses
    geo = {}
    for i, a in enumerate(ANGLES):
        dx, dz = axis_dir(a)
        tip = (HOLE_BACK_X + (HOLE_L + STRAW_FRONT) * dx, HOLE_BACK_Z + (HOLE_L + STRAW_FRONT) * dz)
        front = (HOLE_BACK_X + HOLE_L * dx, HOLE_BACK_Z + HOLE_L * dz)
        geo[f"hole_{a:g}"] = {"back_end_xz_mm": [HOLE_BACK_X, HOLE_BACK_Z], "front_end_xz_mm": [round(front[0], 1), round(front[1], 1)],
                              "straw_tip_xz_mm": [round(tip[0], 1), round(tip[1], 1)]}
    res["launch_geometry"] = geo
    # 8 tipping: the lightest push that tips the launcher (no hand), at the hole's back end height
    from build123d import Vector as V
    mass_g = None
    try:
        cm = json.load(open(os.path.join(HERE, "check_mesh.json")))
        mass_g = next(p["est_grams"] for p in cm["parts"] if p["file"].endswith("launcher.stl"))
    except Exception:
        mass_g = L.volume / 1000 * 1.24 * 0.55
    com = L.center()
    W = mass_g / 1000 * 9.81
    fwd = W * (0.0 - com.X) / 1000 / (HOLE_BACK_Z / 1000)          # about the front edge, push forward at the hole height
    side = W * (FOOT_Y / 2 - abs(com.Y)) / 1000 / (HOLE_BACK_Z / 1000)
    res["tipping_N"] = {"forward_push_at_100mm": round(fwd, 2), "sideways_push_at_100mm": round(side, 2), "mass_g": round(mass_g, 1),
                        "com_mm": [round(com.X, 1), round(com.Y, 1), round(com.Z, 1)],
                        "note": "model estimate, not bench-tested: the bare launcher tips under a fraction of a newton, so one hand holds the foot whenever a straw goes in or a child blows (contract load_steps)"}
    # 7 mass sanity
    res["volume_cm3"] = round(L.volume / 1000, 2)
    return res


def oracle(chk):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import expect
    mod = expect.load_model(EXP)
    p0 = expect.nominal_params(mod)
    cad_in = {"hole_h_m": HOLE_BACK_Z / 1000, "hole_x_m": HOLE_BACK_X / 1000, "front_m": (HOLE_L + STRAW_FRONT) / 1000}
    for k, v in cad_in.items():
        assert abs(p0[k] - v) < 1e-9, ("model input differs from CAD", k, p0[k], v)
    ranges = {k: v["range"] for k, v in mod.ASSUMPTIONS.items()}
    seed, n = 20261126, 2000
    spread = {}
    for i, rk in enumerate(mod.RESULTS):
        if rk in ("d5", "d45", "d80", "open_nose"):
            r = expect.run_noisy(mod.RESULTS[rk][1], p0, ranges, n, seed + i)
            spread[rk] = {"nominal": round(mod.RESULTS[rk][1](p0), 2), "p05": round(r["p05"], 2), "p95": round(r["p95"], 2)}
    d5, d45, d80 = (mod.flight(p0, angle=a)[1] for a in ANGLES)
    lo_o = []
    for e in mod.ASSUMPTIONS["energy_j"]["range"]:
        for m in mod.ASSUMPTIONS["mass_g"]["range"]:
            lo_o.append(mod._open_nose(dict(p0, energy_j=e, mass_g=m, angle_deg=45.0), mod.OPEN_NOSE_FRAC[1]))
    pf = dict(p0, energy_j=0.030 * 1.5, mass_g=1.0, cd=0.8, slide_keep=0.35, mu_floor=0.3)
    far = max(mod.flight(pf, angle=a)[1] for a in (5.0, 30.0, 45.0))
    o = {
        "zero": "the launch line",
        "d45_lo": spread["d45"]["p05"], "d45_hi": spread["d45"]["p95"],
        "d_other_lo": min(spread["d80"]["p05"], spread["d5"]["p05"]), "d_other_hi": max(spread["d5"]["p95"], spread["d80"]["p95"]),
        "ratio_45_80": round(d45 / d80, 2),
        "open_nose_max": round(max(lo_o), 2),
        "lane_len": 10, "lane_needed_m": round(far, 2),
        "strip": 100,
        "_units": {"d45_lo": "m", "d45_hi": "m", "d_other_lo": "m", "d_other_hi": "m", "ratio_45_80": "x", "open_nose_max": "m",
                   "lane_len": "m (lane marked; >= lane_needed_m)", "strip": "mm (paper strip long side)"},
        "nominal_m": {"hole_5": round(d5, 2), "hole_45": round(d45, 2), "hole_80": round(d80, 2)},
        "spread_m": spread,
        "farthest_hole": "45",
        "order_far_to_near_nominal": sorted(["5", "45", "80"], key=lambda h: -{"5": d5, "45": d45, "80": d80}[h]),
        "evidence_912": {"note": "the Claim-Evidence-Reasoning compares the child's own middle values; nominal model values for the grown-up",
                         "hole_5_m": round(d5, 2), "hole_45_m": round(d45, 2), "hole_80_m": round(d80, 2)},
        "launch_geometry_mm": chk["launch_geometry"],
        "face_positions_mm": face_positions(),
        "face_note": "every hole: mouth and eyes behind the back end of the hole and more than 90 mm behind the rocket's rear end; the rocket only moves forward (+x), away from the face. At holes 5 and 45 the eyes are above the backward extension of the straw line, not below it; nothing is ever in front of the face. Seated at a table (holes 0.75 m up) the model gives 5/45/80 = 2.20/2.94/0.88 m nominal: 45 still farthest but the margin over hole 5 halves; not adopted.",
        "viewing_position": "the child reads the markers by eye standing behind the launch line beside the launcher; distances are along the ground from the line to the rocket's nose (no sight-line effect)",
        "profile_launch": ["straw's long arm in the hole up to the bend", "rocket on the straw", "lie behind the launcher", "Lane clear? Clear!",
                           "one short, hard puff", "mouth off the straw", "marker at the rocket's nose"],
        "profile_flight": {"hole_5": ["low and flat", "lands short, slides"], "hole_45": ["rise", "fall", "lands farthest"],
                           "hole_80": ["almost straight up", "falls back near the launcher"]},
        "science_truth_table": {
            "same_puff_different_angle": {"hole_5": True, "hole_45": True, "hole_80": True},
            "middle_angle_farthest": {"nominal": d45 > max(d5, d80), "note": "45 beats 5 and 80 at nominal and at every corner in expected.md"},
            "steep_goes_high_not_far": {"hole_80": True, "apex_m": round(mod.flight(p0, angle=80.0)[2], 2)},
            "flat_lands_soon": {"hole_5": True, "note": "from a launch point about 0.11 m above the ground"},
        },
        "_note": "model estimate: experiments/DY-1/model.py with the CAD launch point (back end %.0f mm behind the line, %.0f mm up, hole %.0f mm + straw %.0f mm in front); seed %d, %d draws; distances from the launch line. Not bench-tested."
                 % (-HOLE_BACK_X, HOLE_BACK_Z, HOLE_L, STRAW_FRONT, seed, n),
    }
    return o


def face_positions():
    """mouth and eyes per hole (x, z in mm from the launch line / ground) against the rocket's rear end at launch."""
    out = {}
    for a in ANGLES:
        dx, dz = axis_dir(a)
        mz = HOLE_BACK_Z - BEND_R * (1 + (1 if a > 60 else 0))       # the 80 straw first runs down out of the hole
        mouth = (HOLE_BACK_X - BEND_R - SHORT_ARM, mz)
        eyes = (mouth[0] - EYE_BEHIND_MOUTH, mouth[1] + EYE_ABOVE_MOUTH)
        tail = (HOLE_BACK_X + (HOLE_L + STRAW_FRONT - ROCKET_L) * dx, HOLE_BACK_Z + (HOLE_L + STRAW_FRONT - ROCKET_L) * dz)
        out[f"hole_{a:g}"] = {"mouth_xz_mm": [round(mouth[0]), round(mouth[1])], "eyes_xz_mm": [round(eyes[0]), round(eyes[1])],
                              "rocket_tail_xz_mm": [round(tail[0], 1), round(tail[1], 1)],
                              "eyes_behind_rocket_tail_mm": round(tail[0] - eyes[0]), "mouth_behind_rocket_tail_mm": round(tail[0] - mouth[0]),
                              "eyes_above_launch_line_of_flight_mm": round(eyes[1] - (HOLE_BACK_Z + (eyes[0] - HOLE_BACK_X) * dz / dx), 0) if a < 60 else None}
    return out


def features():
    f = []
    for i, a in enumerate(ANGLES):
        y = hole_y(i)
        dx, dz = axis_dir(a)
        r2 = lambda v: round(v, 2)
        f += [{"part": "launcher", "feature": f"hole_{a:g}_back_end", "xyz": [HOLE_BACK_X, y, HOLE_BACK_Z], "face": "back face of the hole body (the straw goes in here; its bend sits just behind)"},
              {"part": "launcher", "feature": f"hole_{a:g}_front_end", "xyz": [r2(HOLE_BACK_X + HOLE_L * dx), y, r2(HOLE_BACK_Z + HOLE_L * dz)], "face": "front face (the straw's long arm comes out here)", "direction": [r2(dx), 0, r2(dz)]},
              {"part": "launcher", "feature": f"hole_{a:g}_straw_tip", "xyz": [r2(HOLE_BACK_X + (HOLE_L + STRAW_FRONT) * dx), y, r2(HOLE_BACK_Z + (HOLE_L + STRAW_FRONT) * dz)], "face": "the straw's tip, 100 mm in front of the hole (not printed)"},
              {"part": "launcher", "feature": f"number_{a:g}", "xyz": [NUM_X, y, FOOT_T], "face": "foot top, cut %.1f mm deep, %.0f mm tall, read from behind (top of the digits towards the lane)" % (MARK_DEPTH, NUM_H), "height_mm": NUM_H}]
    f += [{"part": "launcher", "feature": "arrow", "xyz": [(ARROW["x0"] + ARROW["x1"]) / 2, ARROW["y"], FOOT_T], "face": "foot top, cut, points down the lane (+x)", "direction": [1, 0, 0]},
          {"part": "launcher", "feature": "foot_front_edge", "xyz": [0, 0, 0], "face": "touches the launch line (the zero)", "length_mm": FOOT_Y},
          {"part": "launcher", "feature": "foot_hold", "xyz": [-FOOT_X + 10, 0, FOOT_T], "face": "foot top behind the numbers: the hand holds the foot here"},
          {"part": "launcher", "feature": "child_mouth_zone", "xyz": [HOLE_BACK_X - 60, 0, HOLE_BACK_Z - 15], "face": "the short arm of the straw comes back here; the child lies behind, face behind the holes"},
          *[{"part": "assembly", "feature": f"{k}_{w}", "xyz": [v[f"{w}_xz_mm"][0], hole_y(ANGLES.index(float(k[5:]))), v[f"{w}_xz_mm"][1]],
             "face": "child lying behind the launcher (assumed short arm %.0f mm, eyes %.0f mm above the lips)" % (SHORT_ARM, EYE_ABOVE_MOUTH)}
            for k, v in face_positions().items() for w in ("mouth", "eyes")],
          {"part": "former", "feature": "rod", "xyz": [0, 0, KNOB_H + FORMER_FREE / 2], "face": "the paper is rolled round it", "diameter_mm": FORMER_D},
          {"part": "former", "feature": "knob", "xyz": [0, 0, KNOB_H / 2], "face": "hold here", "diameter_mm": KNOB_D},
          {"part": "placements", "feature": "how each part goes",
           "launcher": "foot's front edge on the tape launch line, arrow down the lane; the child lies behind it",
           "straw": "bend like an L; long arm into a hole from the back up to the bend; short arm back to the child's mouth",
           "rocket": "rolled on the former, nose folded and taped, slid onto the straw's long arm"}]
    return f


PARTS = {"launcher": launcher, "former": former}
QTY = {"launcher": 1, "former": 1}


def parts_json(chk):
    cm = {}
    try:
        cm = {os.path.basename(p["file"])[:-4]: p for p in json.load(open(os.path.join(HERE, "check_mesh.json")))["parts"]}
    except Exception:
        pass
    def bb(nm, shp):
        s = shp.bounding_box().size
        return [round(s.X, 1), round(s.Y, 1), round(s.Z, 1)]
    L, F = launcher(), former()
    out = [
        {"id": "launcher", "name": "launcher", "qty": 1, "bbox_mm": bb("launcher", L), "min_wall_mm": WALL_MIN, "role": "frame",
         "load_path": True, "small": False,
         "marks": ["numbers 5, 45, 80 cut %.1f mm deep, %.0f mm tall, in the foot's top behind each hole, read from behind" % (MARK_DEPTH, NUM_H),
                   "arrow cut %.1f mm deep in the foot's top, pointing down the lane" % MARK_DEPTH],
         "print_face": "foot on the bed, holes up (no supports: every hole body stands on its web; teardrop bores)",
         "print_note": "no supports, no brim",
         "est_grams_model": cm.get("launcher", {}).get("est_grams"), "est_hours_model": cm.get("launcher", {}).get("est_hours")},
        {"id": "former", "name": "former", "qty": 1, "bbox_mm": bb("former", F), "min_wall_mm": FORMER_D / 2, "role": "tool",
         "load_path": False, "small": False, "marks": [], "print_face": "knob on the bed, rod up, standing",
         "brim": "5 mm", "print_note": "5 mm brim (tall thin rod)",
         "est_grams_model": cm.get("former", {}).get("est_grams"), "est_hours_model": cm.get("former", {}).get("est_hours")},
    ]
    return out


if __name__ == "__main__":
    out = os.path.join(HERE, "out")
    shapes = {nm: fn() for nm, fn in PARTS.items()}
    for nm, p in shapes.items():
        export_part(p, out, nm)
        s = p.bounding_box().size
        print(f"{nm}: {s.X:.2f} x {s.Y:.2f} x {s.Z:.2f}  vol {p.volume / 1000:.2f} cm3")
    chk = assembly_checks(shapes["launcher"])
    print("assembly checks:")
    for k, v in chk.items():
        print(f"  {k}: {v}")
    json.dump(chk, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1)
    o = oracle(chk)
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump({"parts": parts_json(chk)}, open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    print("oracle:", {k: v for k, v in o.items() if not isinstance(v, (dict, list))})
