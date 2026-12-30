#!/usr/bin/env python3
"""FL+2 The Claw Game: parametric parts (build123d). Two parts, no pins, no gears, no screws.

THE FRAME (one print, flat). A plate carries two U-shaped seats for a 10 ml syringe lying on its side (the claw syringe). The front
seat is a tall wall; on one side it reaches out and is the FIXED JAW. A second wall right in front of it makes the WING SLOT: the
syringe's wings drop in and can move neither forward nor back. Two posts with a head hold a rubber band over the barrel. In front lies
the RAIL, a low dovetail. On the other side a HANDLE keeps the holder's hand away from the jaws.
THE SLIDER (one print, flat). A slab with a dovetail channel underneath rides on the rail. Two walls on it make the THUMB SLOT for the
plunger's thumb rest. The front one reaches out and is the MOVING JAW. Pushed plunger: jaws open. Pulled plunger: jaws close.
When the slider meets the frame the jaws are still STOP_GAP apart: they can never shut on a finger.

World axes (claw lying flat on the table): x along the syringe, tip at -x, plunger at +x, x = 0 the fixed jaw's gripping face;
y across, jaws at -y, handle at +y, y = 0 the syringe's axis; z up, z = 0 the table.
Slider's own axes: x = 0 the moving jaw's gripping face, z = 0 its underside, y as above.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-021): no outside geometry.
Run:  .venv/bin/python experiments/FL+2/cad/fl_plus_2.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, render_preview  # noqa: E402

TOL = 0.15                      # printer to printer
# ---------------- the bought 10 ml syringe ----------------
BARREL = (15.96, 17.20)         # outside; as print/fit_coupon/print_notes.md and FL-4/cad/fl_4.py; both URLs are rows of research/url_ledger.csv:
                                # 15.96: https://lab.vanderbilt.edu/wp-content/uploads/sites/59/2025/08/Syringe-Diameters.pdf
                                # 17.20: https://pmc.ncbi.nlm.nih.gov/articles/PMC6687218/table/db_ds_table-wrap1_reqid_
WING_T = (1.5, 3.0)             # wings' thickness: assumed, not measured (FL-4: up to 3.0)
WING_SPAN = (25.0, 36.0)        # wing tip to wing tip: assumed, as FL-4
THUMB_H = (10.0, 14.0, 20.0)    # wings' tip side to the top of the thumb rest, plunger right in: assumed, as FL-4
THUMB_D = (19.0, 26.0)          # thumb rest across: up to 26 as FL-4; 19 assumed
THUMB_T = (1.5, 4.0)            # thumb rest's thickness: assumed
ROD_W = 15.9                    # plunger rod across its ribs, at most the bore: as FL-4
BODY_L = 56.0                   # wings to line 0 on the shortest barrel (FL-4: 68 to the end of the tip, less 12)
# ---------------- fits ----------------
SEAT_CLR = 0.70                 # loose cradle, bought object: over the widest barrel, on purpose (0.35 each side); the rubber band takes up the play
SEAT_D = BARREL[1] + SEAT_CLR
WING_SLOT = WING_T[1] + 0.60    # free, bought object: slot for the wings
THUMB_SLOT = THUMB_T[1] + 0.60  # free, bought object: slot for the thumb rest
ROD_U = ROD_W + 0.90            # clearance opening, not a fit: the rod must never rub; the thumb rest is held by the slot
RAIL_CLR = 0.45                 # free/sliding: slider's channel over the rail, each side and on top
# ---------------- frame ----------------
BASE_T = 3.0
AX_Z = 23.5                     # middle of the seats' round bottom
WALL_H = 31.0                   # seats, thumb walls and jaws end here
SEAT_T = 5.0                    # front seat = fixed jaw
FRONT_T = 3.5                   # wall in front of the wings
BACK_X = (-50.0, -45.0)         # rear seat
BACK_HW = 13.0
HW = 17.0                       # plate's half width
X0, X1 = -50.0, 90.0
JAW_Y = 54.0                    # jaw tips, distance from the axis
LIP = 2.5                       # jaw tips turn in
LIP_L = 6.0                     # over this length
RAIL_TOP, RAIL_UND, RAIL_LAND = 8.5, 2.4, 0.8   # half width at the top, 45 degree undercut, straight edge
RAIL_X0 = 7.1 + 1.0
POST_X = (-36.0, -28.0)
POST_Y, POST_T, POST_HEAD, POST_H = 12.0, 3.6, 2.5, 17.0
GUS_T = 3.0                     # ribs behind the front seat
GUS_L = 20.0
GRIP_X = (-40.0, 55.0)          # handle: inner opening
GRIP_GAP = 34.0                 # finger room between plate and bar
GRIP_BAR = 10.0
GRIP_H = 12.0
GRIP_SOFT = 2.0
# ---------------- slider ----------------
REAR_T = 5.0                    # wall behind the thumb rest: takes the pull
JAW_T = 5.0                     # wall in front of the thumb rest = moving jaw: takes the push
SLIDE_L = 40.0
SLIDE_HW = 14.0
ROOF = 2.2
ROD_Z = 22.6                    # middle of the rod opening's round bottom (world z)
FOOT = 0.4                      # channel's lower edge is cut back this far, against a squashed first layer
RHO = 1.24
G = 9.81

RAIL_H = RAIL_UND + RAIL_LAND
CH_H = RAIL_H + RAIL_CLR
SLAB_H = CH_H + ROOF
S_X0 = -(THUMB_SLOT + REAR_T)   # slider's rear end
S_X1 = S_X0 + SLIDE_L
STOP_GAP = WING_SLOT + FRONT_T - S_X0       # jaws' distance when the slider meets the frame
BALL_Y = -(JAW_Y - 17.0)
LOW = (Align.CENTER, Align.CENTER, Align.MIN)

_spec = importlib.util.spec_from_file_location("fl_plus_2_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=LOW)


def prism(plane, pts, lo, hi, axis):
    e = extrude(plane * Polygon(*pts, align=None), amount=hi - lo)
    d = lo - getattr(e.bounding_box().min, axis)
    return Pos(*(d if a == axis else 0 for a in "XYZ")) * e


def px(pts_yz, x0, x1):
    return prism(Plane.YZ, pts_yz, x0, x1, "X")


def py(pts_xz, y0, y1):
    return prism(Plane.XZ, pts_xz, y0, y1, "Y")


def pz(pts_xy, z0, z1):
    return prism(Plane.XY, pts_xy, z0, z1, "Z")


def u_cut(r, zc, x0, x1):
    """opening with a round bottom, open to the top"""
    from build123d import Rot
    c = Pos((x0 + x1) / 2, 0, zc) * Rot(0, 90, 0) * Cylinder(r, x1 - x0)
    return c + box(x0, x1, -r, r, zc, zc + 60)


def lip(face_x, inward, z0, z1):
    """turned-in jaw tip: 45 degree flank on the ball's side"""
    y = -JAW_Y
    return pz([(face_x - inward * 0.5, y), (face_x + inward * LIP, y), (face_x + inward * LIP, y + LIP_L - LIP), (face_x, y + LIP_L),
               (face_x - inward * 0.5, y + LIP_L)], z0, z1)


def frame():
    f = box(X0, X1, -HW, HW, 0, BASE_T)
    f += box(*BACK_X, -BACK_HW, BACK_HW, 0, AX_Z + 2)
    f += box(-SEAT_T, 0, -JAW_Y, HW, 0, WALL_H) + lip(0, 1, 0, WALL_H)
    f += box(WING_SLOT, WING_SLOT + FRONT_T, -HW, HW, 0, WALL_H)
    f -= u_cut(SEAT_D / 2, AX_Z, X0 - 1, WING_SLOT + FRONT_T + 0.5)
    for s in (1, -1):
        ys = sorted((s * (HW - GUS_T), s * HW))
        f += py([(-SEAT_T - GUS_L, BASE_T - 0.5), (-SEAT_T + 0.5, BASE_T - 0.5), (-SEAT_T + 0.5, WALL_H - 5), (-SEAT_T - 1, WALL_H - 5)], *ys)
        a, b, c = s * POST_Y, s * (POST_Y + POST_T), s * (POST_Y + POST_T + POST_HEAD)
        z = POST_H - 2.5
        f += px([(a, BASE_T - 0.5), (b, BASE_T - 0.5), (b, z - POST_HEAD), (c, z), (c, POST_H), (a, POST_H)], *POST_X)
    zt = BASE_T + RAIL_UND
    f += px([(-RAIL_TOP + RAIL_UND, BASE_T - 0.5), (RAIL_TOP - RAIL_UND, BASE_T - 0.5), (RAIL_TOP - RAIL_UND, BASE_T), (RAIL_TOP, zt),
             (RAIL_TOP, BASE_T + RAIL_H), (-RAIL_TOP, BASE_T + RAIL_H), (-RAIL_TOP, zt), (-RAIL_TOP + RAIL_UND, BASE_T)], RAIL_X0, X1)
    # handle
    y1 = HW + GRIP_GAP
    h = pz([(GRIP_X[0] - GRIP_BAR, HW - 1), (GRIP_X[0], HW - 1), (GRIP_X[0], y1), (GRIP_X[1], y1), (GRIP_X[1], HW - 1),
             (GRIP_X[1] + GRIP_BAR, HW - 1), (GRIP_X[1] + GRIP_BAR, y1 + GRIP_BAR - 6), (GRIP_X[1] + GRIP_BAR - 6, y1 + GRIP_BAR),
             (GRIP_X[0] - GRIP_BAR + 6, y1 + GRIP_BAR), (GRIP_X[0] - GRIP_BAR, y1 + GRIP_BAR - 6)], 0, GRIP_H)
    f += chamfer(h.faces().sort_by(Axis.Z)[-1].edges(), GRIP_SOFT)     # no hard edge in the hand; the bed side stays square
    # light window under the barrel
    f -= box(BACK_X[1] + 5, -SEAT_T - 6, -8, 8, -1, BASE_T + 1)
    return f


def slider():
    r = RAIL_TOP
    s = box(S_X0, S_X1, -SLIDE_HW, SLIDE_HW, 0, SLAB_H)
    top = WALL_H - BASE_T
    s += box(S_X0, S_X0 + REAR_T, -SLIDE_HW, SLIDE_HW, 0, top)
    s -= u_cut(ROD_U / 2, ROD_Z - BASE_T, S_X0 - 1, S_X0 + REAR_T + 1)
    s += box(0, JAW_T, -JAW_Y, SLIDE_HW, 0, top) + lip(0, -1, 0, top)
    s += py([(JAW_T - 0.5, SLAB_H - 0.5), (S_X1 - 4, SLAB_H - 0.5), (JAW_T + 1, top - 4), (JAW_T - 0.5, top - 4)], -SLIDE_HW, -SLIDE_HW + 3)
    s += py([(JAW_T - 0.5, SLAB_H - 0.5), (S_X1 - 4, SLAB_H - 0.5), (JAW_T + 1, top - 4), (JAW_T - 0.5, top - 4)], SLIDE_HW - 3, SLIDE_HW)
    a = r - RAIL_UND + RAIL_CLR
    b = r + RAIL_CLR
    s -= px([(-a - FOOT, -0.01), (a + FOOT, -0.01), (a + FOOT, FOOT), (b, RAIL_UND), (b, CH_H), (-b, CH_H), (-b, RAIL_UND), (-a - FOOT, FOOT)], S_X0 - 1, S_X1 + 1)
    return s


def at(s, gap):
    """the slider on the rail with its jaw 'gap' mm from the fixed jaw"""
    return Pos(gap, 0, BASE_T) * s


def syringe(d, thumb_x, wing_t, thumb_d, thumb_t, wing_x):
    """a stand-in for the claw syringe: barrel resting in the seats, wings at wing_x, top of the thumb rest at thumb_x"""
    from build123d import Rot
    z = AX_Z - (SEAT_D - d) / 2 + 0.02
    cyl = lambda x0, x1, dia: Pos((x0 + x1) / 2, 0, z) * Rot(0, 90, 0) * Cylinder(dia / 2, x1 - x0)
    return [cyl(-BODY_L, wing_x, d), Pos(wing_x + wing_t / 2, 0, z) * Box(wing_t, WING_SPAN[1], 20),
            cyl(wing_x, thumb_x - thumb_t, ROD_W), cyl(thumb_x - thumb_t, thumb_x, thumb_d)]


def vol(a, b):
    x = a & b
    return 0.0 if x is None else (x.volume if hasattr(x, "volume") else sum(q.volume for q in x))


def assembly_checks(f, s):
    c = {}
    assert len(f.solids()) == 1 and len(s.solids()) == 1
    # 1 fits at -/+ TOL
    for t in (-TOL, 0, TOL):
        assert SEAT_CLR + t >= 0.35 and WING_SLOT + t - WING_T[1] >= 0.35 and THUMB_SLOT + t - THUMB_T[1] >= 0.35
        assert ROD_U + t - ROD_W >= 0.5 and 0.25 <= RAIL_CLR + t <= 0.65
    c["wing_hold_each_side_mm"] = round((WING_SPAN[0] - SEAT_D - TOL) / 2, 2)
    c["thumb_hold_each_side_mm"] = round((THUMB_D[0] - ROD_U - TOL) / 2, 2)
    assert c["wing_hold_each_side_mm"] >= 3 and c["thumb_hold_each_side_mm"] >= 1.0
    c["rail_overlap_each_side_mm"] = round(RAIL_UND - RAIL_CLR - TOL, 2)
    assert c["rail_overlap_each_side_mm"] >= 1.5, "the slider cannot lift off the rail"
    c["bridge_sag_that_still_glides_mm"] = [round(RAIL_CLR - TOL, 2), RAIL_CLR]      # at -0.15 mm, at the nominal size
    # the rubber band: once over the barrel and back, round both posts below their heads
    y, dz, br = POST_Y + POST_T, AX_Z - 0.35 - (POST_H - 2.5 - POST_HEAD - BASE_T) / 2 - BASE_T, 16.6 / 2
    dd = math.hypot(y, dz)
    over = 2 * math.sqrt(dd ** 2 - br ** 2) + br * (math.pi - 2 * (math.acos(br / dd) - math.atan2(dz, y)))
    c["band_once_round_mm"] = round(2 * over + 2 * (POST_X[1] - POST_X[0]))
    c["band_stretch_once_5_cm_twice_5_and_8_cm"] = [round(c["band_once_round_mm"] * n / (20.0 * w), 2) for n, w in ((1, 5), (2, 5), (2, 8))]
    # 2 slider on the rail through its whole travel, 3 with the smallest and the largest syringe
    c["stop_gap_mm"] = round(STOP_GAP, 2)
    m_lo, m_hi = 1000 / (math.pi * 15.9 ** 2 / 4), 1000 / (math.pi * 14.5 ** 2 / 4)
    far = THUMB_H[2] + 8.5 * m_hi
    c["widest_gap_mm"] = round(far, 1)
    c["slider_on_rail_at_widest_mm"] = round(X1 - (far + S_X0), 1)
    assert c["slider_on_rail_at_widest_mm"] >= 28
    for gap in (STOP_GAP + 0.02, 40, 57, far):
        assert vol(f, Pos(0, 0, 0.02) * at(s, gap)) < 1, ("slider meets frame", gap)
        for y in (-0.25, 0.25):          # pushed sideways and lifted a little: still free
            assert vol(f, Pos(0, y, 0.15) * at(s, gap)) < 1, ("slider meets rail", gap, y)
    lifted = Pos(0, 0, RAIL_CLR + 1.2) * at(s, 45)
    assert vol(f, lifted) > 5, "the rail holds the slider down"
    for d, wt, td, tt in ((BARREL[0], WING_T[0], THUMB_D[0], THUMB_T[0]), (BARREL[1], WING_T[1], THUMB_D[1], THUMB_T[1])):
        for th, line, m in ((THUMB_H[0], 8.5, m_lo), (THUMB_H[1], 8, 5.5), (THUMB_H[2], 8.5, m_hi)):
            x = th + line * m
            for q in syringe(d, x - 0.02, wt, td, tt, 0.02):                                  # pushed: wings on the seat, thumb rest on the jaw wall
                assert vol(f, q) < 1 and vol(at(s, x), q) < 1, ("pushed", d, th, vol(f, q), vol(at(s, x), q))
        for gap in (24.0, 38.0):                                                              # pulled: wings on the front wall, thumb rest on the rear wall
            for q in syringe(d, gap - THUMB_SLOT + tt + 0.02, wt, td, tt, WING_SLOT - wt - 0.02):
                assert vol(f, q) < 1 and vol(at(s, gap), q) < 1, ("pulled", d, gap, vol(f, q), vol(at(s, gap), q))
    # the thumb rest cannot leave the slot while the barrel lies in its seats: the walls are higher than its middle by
    c["thumb_walls_above_axis_mm"] = round(WALL_H - AX_Z, 1)
    # 4 ball: 40 and 44 mm, between the jaws, clear of slab, wings and plate; and off the table when the claw hangs jaws down
    for b in (36.0, 40.0, 44.0):
        from build123d import Sphere
        ball = Pos(b / 2, BALL_Y, b / 2) * Sphere(b / 2 - 0.05)
        assert vol(f, ball) < 40 and vol(at(s, b), ball) < 40, ("ball", b, vol(f, ball), vol(at(s, b), ball))   # only the soft ball at the tips
    c["ball_middle_from_axis_mm"] = -BALL_Y
    c["jaw_tips_below_ball_middle_mm"] = JAW_Y + BALL_Y
    c["table_to_tips_mm_40_ball"] = round(20 - (JAW_Y + BALL_Y), 1)
    assert c["table_to_tips_mm_40_ball"] >= 2
    # 5 strength (hand forces; PLA about 25 MPa across layers assumed, checked at 10)
    push, pull = 45.0, 18.0
    hw = HW - SEAT_D / 2
    c["front_seat_ribs_MPa_push_45N"] = round(push / 2 * (AX_Z - BASE_T) / (GUS_T * (GUS_L + SEAT_T) ** 2 / 6), 1)
    c["front_wall_MPa_pull_18N"] = round(pull / 2 * (AX_Z - BASE_T - 5) / (hw * FRONT_T ** 2 / 6), 1)
    ph = SLIDE_HW - ROD_U / 2
    c["rear_wall_MPa_pull_18N"] = round(pull / 2 * (ROD_Z - BASE_T - SLAB_H) / (ph * REAR_T ** 2 / 6), 1)
    c["fixed_jaw_MPa_18N"] = round(pull * (-BALL_Y - HW) / (WALL_H * SEAT_T ** 2 / 6), 1)
    assert max(c["front_seat_ribs_MPa_push_45N"], c["front_wall_MPa_pull_18N"], c["rear_wall_MPa_pull_18N"], c["fixed_jaw_MPa_18N"]) <= 11
    # 6 hands: finger room at the handle, handle clear of the slider
    assert GRIP_GAP >= 30 and GRIP_X[1] - GRIP_X[0] >= 90
    c["handle_opening_mm"] = [GRIP_X[1] - GRIP_X[0], GRIP_GAP]
    c["handle_to_jaw_tips_mm"] = HW + GRIP_GAP + JAW_Y
    # jaws never closer than this at the turned-in tips
    c["tips_never_closer_mm"] = round(STOP_GAP - 2 * LIP, 1)
    c["raised_load"] = "none stands on its own: a hand holds the claw; the ball weighs 4 to 9 g"
    return c


def main():
    import trimesh
    f, s = frame(), slider()
    chk = assembly_checks(f, s)
    out = os.path.join(HERE, "out")
    bb = {}
    for n, p in (("frame", f), ("slider", s)):
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bb[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    # the assembled claw as one picture (not a print file)
    from build123d import export_stl
    scr = os.path.join(ROOT, "scratch", "FL+2")
    os.makedirs(scr, exist_ok=True)
    from build123d import Compound, Sphere
    for n, g, ln in (("open", 57.0, 0), ("grip", 38.0, 1)):
        x = g - (THUMB_SLOT - 2.5 if ln else 0)
        a = Compound(children=[f, at(s, g), *syringe(16.6, x, 2, 22, 2.5, WING_SLOT - 2 if ln else 0), Pos(19, BALL_Y, 20) * Sphere(19 if ln else 20)])
        export_stl(a, os.path.join(scr, n + ".stl"), tolerance=0.1, angular_tolerance=0.3)
        render_preview(os.path.join(scr, n + ".stl"), os.path.join(scr, n + ".png"), size=900, title=n)
    print(bb, json.dumps(chk, indent=1), {k: round(p.volume * RHO / 1000, 1) for k, p in (("frame", f), ("slider", s))})
    cad = {"wing_slot": WING_SLOT, "thumb_slot": THUMB_SLOT, "stop_gap": STOP_GAP, "lip": LIP, "guide_l": SLIDE_L, "arm_y": -BALL_Y,
           "arm_z": AX_Z - 0.4 - BASE_T - RAIL_H, "ball_z": 20 - BASE_T - RAIL_H}
    bad = {k: (MODEL.INPUTS[k]["value"], round(v, 2)) for k, v in cad.items() if abs(MODEL.INPUTS[k]["value"] - v) > 0.06}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0 = {k: v["value"] for k, v in {**MODEL.INPUTS, **MODEL.ASSUMPTIONS}.items()}
    share, v = MODEL.homes(p0, 4000, 20261126)
    r = lambda k: [round(x, 1) for x in MODEL.band(v[k])]
    orc = {"open_gap_mm": round(r("open_gap")[1]), "open_gap_mm_5_50_95": r("open_gap"),
           "hand_line_at_grip_ml": round(r("hand_at_grip")[1]), "hand_line_at_grip_ml_5_50_95": r("hand_at_grip"),
           "claw_line_at_grip_ml_5_50_95": r("grip_line"),
           "follow_ml": round(r("follow")[1], 1), "follow_ml_5_50_95": r("follow"),
           "grip_N_5_50_95": r("grip_n"), "grip_N_strong_grown_up_5_50_95": r("grip_most"),
           "homes_opens_closes_holds_all": [round(share[k], 3) for k in ("opens", "closes", "holds", "all")],
           "jaws_never_closer_mm": round(STOP_GAP, 1), "jaw_tips_never_closer_mm": chk["tips_never_closer_mm"],
           "tube_holds_ml": round(math.pi * 4 * 500 / 1000, 1), "motion": ["push: jaws open", "pull: jaws close and hold", "push: jaws open and let go"]}
    print(json.dumps(orc))
    assert share["all"] >= 0.95

    feats = []

    def ft(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(q), 2) for q in xyz], "face": face})
    F, S = "frame", "slider"
    ft(F, "fixed_jaw_face", (0, BALL_Y, WALL_H / 2), "gripping face of the fixed jaw, faces +x")
    ft(F, "fixed_jaw_tip", (-SEAT_T / 2, -JAW_Y, WALL_H / 2), "end of the fixed jaw")
    ft(F, "front_seat", (-SEAT_T / 2, 0, AX_Z - SEAT_D / 2), "round bottom of the front seat: the barrel lies here")
    ft(F, "rear_seat", (sum(BACK_X) / 2, 0, AX_Z - SEAT_D / 2), "round bottom of the rear seat")
    ft(F, "wing_slot", (WING_SLOT / 2, -(HW - 2), WALL_H), "slot for the syringe's wings, from above")
    ft(F, "band_post_jaw_side", (sum(POST_X) / 2, -(POST_Y + POST_T), 10), "rubber band goes round here, under the head")
    ft(F, "band_post_handle_side", (sum(POST_X) / 2, POST_Y + POST_T, 10), "rubber band goes round here, under the head")
    ft(F, "rail_open_end", (X1, 0, BASE_T + RAIL_H / 2), "end of the rail: the slider goes on here")
    ft(F, "rail_top", ((RAIL_X0 + X1) / 2, 0, BASE_T + RAIL_H), "top of the rail")
    ft(F, "handle", (sum(GRIP_X) / 2, HW + GRIP_GAP + GRIP_BAR / 2, GRIP_H), "a grown-up's hand holds here")
    ft(F, "syringe_axis_tip_end", (X0, 0, AX_Z - 0.5), "middle of the barrel at the rear seat; the tip and the tube point to -x")
    ft(S, "moving_jaw_face", (0, BALL_Y, SLAB_H + 8), "gripping face of the moving jaw, faces -x")
    ft(S, "moving_jaw_tip", (JAW_T / 2, -JAW_Y, SLAB_H + 8), "end of the moving jaw")
    ft(S, "thumb_slot", (-THUMB_SLOT / 2, 0, WALL_H - BASE_T), "slot for the plunger's thumb rest, from above")
    ft(S, "rod_opening", (S_X0 + REAR_T / 2, 0, ROD_Z - BASE_T), "opening for the plunger rod")
    ft(S, "channel_end", (S_X0, 0, CH_H / 2), "dovetail channel, the end that goes onto the rail first")
    ft(S, "slab_front", (S_X1, 0, SLAB_H / 2), "front end of the slab")
    ft("assembly", "slider_origin_closed", (STOP_GAP, 0, BASE_T), "slider's origin in the frame's axes, jaws as close as they go")
    ft("assembly", "slider_origin_grip", (38, 0, BASE_T), "slider's origin when a 40 mm ball is held")
    ft("assembly", "slider_origin_open", (57, 0, BASE_T), "slider's origin after the push")
    ft("assembly", "ball_middle", (20, BALL_Y, 20), "middle of a 40 mm ball, claw flat on the table, ball at the fixed jaw")
    ft("assembly", "claw_syringe_axis", (0, 0, AX_Z - 0.35), "claw syringe's middle line at the wings, runs along x")
    pp = [{"id": "frame", "name": "frame", "qty": 1, "bbox_mm": bb["frame"], "min_wall_mm": BASE_T, "role": "holds the claw syringe; fixed jaw, rail and handle",
           "load_path": True, "small": False, "marks": [], "print_face": "flat plate on the bed, seats and jaw up"},
          {"id": "slider", "name": "slider", "qty": 1, "bbox_mm": bb["slider"], "min_wall_mm": ROOF, "role": "moving jaw; carried along by the plunger's thumb rest",
           "load_path": True, "small": False, "marks": [], "print_face": "channel side on the bed, slot and jaw up"}]
    rows = {"frame": ["frame", "1", "plate on the bed, jaw up"], "slider": ["slider", "1", "channel on the bed, jaw up"]}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
