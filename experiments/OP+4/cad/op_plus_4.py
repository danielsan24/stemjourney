#!/usr/bin/env python3
"""OP+4 How Big Is the Pinhole Picture?: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry. The camera (tube, viewer, lid 1) is the one of station 13:
its real CAD, experiments/OP-1/cad/op_1.py, is imported and posed here, never copied.
Run:  .venv/bin/python experiments/OP+4/cad/op_plus_4.py

Four parts, all printed flat side down, no supports:
  arrow_plate   a dark plate with an arrow cut out of it; it stands in front of a phone's white screen. The same whichever way up or round.
  phone_stand   a trough for the plate and the phone (lying on its long side), with two posts behind the phone.
  cradle        holds the camera level, its hole as high as the arrow; its front edge is the zero of the tape line.
  stripe_plate  upright bars, 5 mm from one to the next; lies on the paper inside the viewer.

Frame of the set-up (and of stand and cradle in print): z up from the table, +y from the child to the arrow, x to the child's right,
y = 0 is the front edge of the cradle. Stand frame: y = 0 is its front edge, the edge nearest the camera.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "OP-1", "cad"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part  # noqa: E402
import op_1 as CAM  # noqa: E402
import model as MODEL  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15
DENSITY = 1.24
LOW = (Align.CENTER, Align.CENTER, Align.MIN)
FRONT = (Align.CENTER, Align.MIN, Align.MIN)     # box starts at its y and grows to +y
BACK = (Align.CENTER, Align.MAX, Align.MIN)      # box starts at its y and grows to -y

# ---------------- arrow plate ----------------
PLATE_L, PLATE_H, PLATE_T = 168.0, 80.0, 1.2     # covers the screen of a phone up to 80 mm wide and 168 mm long
PLATE_R = 5.0
ARROW_L = 90.0                                   # THE known length (model.py "arrow")
HEAD_L, HEAD_H, SHAFT_H = 34.0, 42.0, 24.0
PHONE_W = (64.0, 80.0)                           # phone, with its case: width it may have
PHONE_L = (130.0, 168.0)
PHONE_T = (7.0, 14.0)
BEZEL = 4.0                                      # dark edge of the smallest phone below its lit screen

# ---------------- phone stand ----------------
ST_W, ST_D, ST_T = 120.0, 62.0, 2.4              # base
TOE_T, TOE_H = 2.4, 8.0                          # front lips, above the trough floor; lower than the arrow
TROUGH_CLEAR = 4.8                               # thickest phone + plate + this: loose on purpose, so that even the thickest phone leans back 5 degrees or more
TROUGH = PHONE_T[1] + PLATE_T + TROUGH_CLEAR
RAIL_X = 42.0                                    # phone rests only outside +-RAIL_X: side buttons in the middle stay free
RELIEF = 1.0                                     # trough floor is this much lower in the middle
POST_X, POST_W, POST_T, POST_H = 23.0, 18.0, 3.0, 45.0
GUSSET_T, GUSSET_D, GUSSET_H = 3.0, 26.0, 38.0
FRONT_STRIP = TOE_T + TROUGH + POST_T
BACK_STRIP = 12.0
FOOT = 14.0                                       # two feet reach this far in front of the front edge: the phone does not tip forward
NOTCH_W, NOTCH_D = 5.0, 3.0                      # V notches: put them on the tape line

LEAN = 12.5                                      # typical phone 9 mm thick, see lean()
AXIS_H = ST_T + PLATE_H / 2 * math.cos(math.radians(LEAN))     # height of the arrow's middle = height of the hole

# ---------------- cradle ----------------
CR_CLEAR = 0.8                                   # free fit: the camera is laid in, a little looser than the class on purpose
CR_IN = CAM.TUBE_OUT + CR_CLEAR
CR_WALL = 2.0
CR_L1 = 41.0                                     # channel: shorter than the free tube between lid 1 and the viewer
CR_BASE_T = 2.0
CR_WING = 12.0                                   # room for tape
CR_RIB = 2.4
CR_GRIP = 16.0                                   # walls reach this far up the tube
CR_L = 100.0
FORK_T, FORK_EAR, FORK_EAR_W = 3.0, 8.0, 8.0     # ears wide enough not to snap off
FORK_CLEAR = 1.6
SLEEVE_ROOM = 1.0
VIEW_OUT = CAM.VIEW_IN + 2 * CAM.VIEW_WALL
SHIELD_T = 0.5                                   # stiff thin card between lid 1 and the cradle
EDGE_CH = 0.4

# ---------------- stripe plate ----------------
SP = 49.4                                        # square; the viewer's ribs leave 49.95 at least at nominal
SP_T = 1.2
SP_IN = 46.4                                     # opening, a little wider than what the viewer shows (46.0)
SP_R = 2.6
BAR_W = 1.2
PITCH = 5.0                                      # from bar to bar (model.py "pitch")
BARS = 9
TIE_Y = 14.0                                     # two cross bars, above and below the picture


def arrow_sketch():
    a, h, s, k = ARROW_L / 2, HEAD_H / 2, SHAFT_H / 2, ARROW_L / 2 - HEAD_L
    return Polygon((-a, -s), (k, -s), (k, -h), (a, 0), (k, h), (k, s), (-a, s), align=None)


def arrow_plate():
    p = extrude(RectangleRounded(PLATE_L, PLATE_H, PLATE_R), amount=PLATE_T)
    # no first-layer chamfer: the plate is thin and enters no close fit; a first-layer lip does no harm
    return p - extrude(arrow_sketch(), amount=PLATE_T * 4, both=True)


def notch(y, inward, h, z=0.0):
    """V through an edge at y, its tip `NOTCH_D` towards `inward` (+1 or -1 in y)"""
    t = Polygon((-NOTCH_W / 2, y - inward * 0.01), (NOTCH_W / 2, y - inward * 0.01), (0, y + inward * NOTCH_D), align=None)
    return Pos(0, 0, z) * extrude(t, amount=h, both=True)


def phone_stand():
    p = Pos(0, 0, 0) * Box(ST_W, FRONT_STRIP, ST_T, align=FRONT)
    p += Pos(0, ST_D - BACK_STRIP, 0) * Box(ST_W, BACK_STRIP, ST_T, align=FRONT)
    for s in (1, -1):
        p += Pos(s * POST_X, 0, 0) * Box(POST_W, ST_D, ST_T, align=FRONT)
        p += Pos(s * (ST_W / 2 - POST_W / 4), 0, 0) * Box(POST_W / 2, ST_D, ST_T, align=FRONT)
        w = ST_W / 2 - RAIL_X
        p += Pos(s * (RAIL_X + w / 2), -FOOT, 0) * Box(w, FOOT + 1, ST_T, align=FRONT)
        p += Pos(s * (RAIL_X + w / 2), 0, 0) * Box(w, TOE_T, ST_T + TOE_H, align=FRONT)
        y0 = TOE_T + TROUGH
        p += Pos(s * POST_X, y0, 0) * Box(POST_W, POST_T, ST_T + POST_H, align=FRONT)
        tri = Plane.YZ * Polygon((y0 + POST_T - 0.5, ST_T - 0.5), (y0 + POST_T + GUSSET_D, ST_T - 0.5), (y0 + POST_T + GUSSET_D, ST_T), (y0 + POST_T, ST_T + GUSSET_H), (y0 + POST_T - 0.5, ST_T + GUSSET_H), align=None)
        p += Pos(s * POST_X, 0, 0) * extrude(tri, amount=GUSSET_T / 2, both=True)
    p -= Pos(0, TOE_T, ST_T - RELIEF) * Box(2 * RAIL_X, TROUGH, RELIEF + 1, align=FRONT)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].outer_wire().edges(), EDGE_CH)
    return p - notch(0, 1, ST_T * 3)


FORK_TOP = AXIS_H - VIEW_OUT / 2 - 0.2           # a hair low: the camera rests on the two front ribs or on rib and fork
RIB_TOP = AXIS_H - CAM.TUBE_OUT / 2


def cradle():
    wx = CR_IN / 2 + CR_WALL
    base = Pos(0, 0, 0) * Box(2 * (wx + CR_WING), CR_L1, CR_BASE_T, align=BACK)
    base -= Pos(0, -10, -1) * Box(CR_IN - 12, CR_L1 - 20, 9, align=BACK)
    for s in (1, -1):
        base += Pos(s * (CR_IN / 2 - 3), -CR_L1 + 5, 0) * Box(10, CR_L - CR_L1 + 5, CR_BASE_T, align=BACK)
    base += Pos(0, -CR_L + 14, 0) * Box(VIEW_OUT + FORK_CLEAR + 2 * FORK_EAR_W + 2, 14, CR_BASE_T, align=BACK)
    p = chamfer(base.faces().sort_by(Axis.Z)[0].outer_wire().edges(), EDGE_CH)
    for s in (1, -1):
        p += Pos(s * (CR_IN / 2 + CR_WALL / 2), 0, 0) * Box(CR_WALL, CR_L1, RIB_TOP + CR_GRIP, align=BACK)
    for y in (0.0, -CR_L1 + CR_RIB):
        p += Pos(0, y, 0) * Box(CR_IN + CR_WALL, CR_RIB, RIB_TOP, align=BACK)
    # fork under the viewer's square tube, near the child
    fw = VIEW_OUT + FORK_CLEAR
    yf = -CR_L + 7 + FORK_T / 2
    f = Pos(0, yf, 0) * Box(fw + 2 * FORK_EAR_W, FORK_T, FORK_TOP + FORK_EAR, align=BACK)
    f -= Pos(0, yf + 1, FORK_TOP) * Box(fw, FORK_T + 2, FORK_EAR + 1, align=BACK)
    for s in (1, -1):
        tri = Plane.YZ * Polygon((yf - 1, CR_BASE_T - 0.5), (yf + 12, CR_BASE_T - 0.5), (yf + 12, CR_BASE_T), (yf, FORK_TOP), (yf - 1, FORK_TOP), align=None)
        f += Pos(s * (CR_IN / 2 - 3), 0, 0) * extrude(tri, amount=1.2, both=True)
    p += f
    # sighting notches on top of the front rib and of the fork
    v = Plane.XZ * Polygon((-NOTCH_W / 2, 0.01), (NOTCH_W / 2, 0.01), (0, -NOTCH_D), align=None)
    for y, z in ((0.0, RIB_TOP), (yf - FORK_T / 2, FORK_TOP)):
        p -= Pos(0, y, z) * extrude(v, amount=CR_RIB + 1.5, both=True)
    return p


def stripe_plate():
    p = extrude(RectangleRounded(SP, SP, SP_R), amount=SP_T)
    hole = Pos(0, 0, -1) * Box(SP_IN, SP_IN, SP_T + 2, align=LOW)
    p -= hole
    k = (BARS - 1) // 2
    for i in range(-k, k + 1):
        p += Pos(i * PITCH, 0, 0) * Box(BAR_W, SP_IN + 1, SP_T, align=LOW)
    for s in (1, -1):
        p += Pos(0, s * TIE_Y, 0) * Box(SP_IN + 1, BAR_W, SP_T, align=LOW)
    return p


# ================================================================ use poses
def lean(phone_t):
    """angle by which phone and plate lean back: the plate's front at the toes, each on its back lower edge, the phone's back on the posts' top front edge"""
    lo, hi = 0.0, 60.0
    for _ in range(60):
        a = (lo + hi) / 2
        r = math.radians(a)
        lo, hi = (a, hi) if PLATE_T * math.cos(r) + phone_t / math.cos(r) + POST_H * math.tan(r) < TROUGH else (lo, a)
    return a


def on_stand(shape, phone_t, back=0.0, up=0.0):
    """a flat shape (its lower edge at y = -PLATE_H/2, thickness 0 to +z, face up = back) stood in the trough: its front face `back` mm behind the
    plate's back face, slid `up` along the slope"""
    a = lean(phone_t)
    s = Pos(0, PLATE_H / 2 + up, back) * shape   # lower edge at y = 0
    s = Rot(0, 0, 180) * Rot(-90, 0, 0) * Rot(180, 0, 0) * s                # y -> z, thickness -> +y
    return Pos(0, TOE_T + PLATE_T * math.cos(math.radians(a)), ST_T + 0.03) * Rot(-a, 0, 0) * s


def plate_in_use(phone_t=9.0, p=None):
    return on_stand(Rot(0, 0, 180) * (p or arrow_plate()), phone_t, -PLATE_T)      # tip to the child's right


def phone_solid(w=72.0, l=150.0, t=9.0):
    """a phone lying on its long side behind the plate, for figures and checks"""
    b = Pos(0, -PLATE_H / 2 + w / 2, 0) * extrude(RectangleRounded(l, w, 8), amount=t)
    return on_stand(b, t, 0.02, t * math.tan(math.radians(lean(t))))


def arrow_middle(phone_t=9.0):
    """y and height of the middle of the arrow, stand frame"""
    a = math.radians(lean(phone_t))
    return TOE_T + PLATE_T * math.cos(a) + PLATE_H / 2 * math.sin(a), ST_T + PLATE_H / 2 * math.cos(a)


HOLE_Y = SHIELD_T + CAM.LID_FACE_T + CAM.LID_SKIRT      # lid 1's outer face, its skirt pushed back against shield and cradle


def plate_shift():
    """how much further back the viewer sits with the stripe plate in it"""
    cone = (CAM.sleeve_in("M") - SP) / 2 * CAM.STEP_K        # height above the sleeve's end where the step meets the plate's edge
    return max(0.0, SP_T - cone + CAM.stop_depth())


def camera_in_use(var="M", ribs=False):
    """lid 1, tube, stripe plate and viewer in the cradle's frame, the hole at y = HOLE_Y"""
    C = CAM.posed(var, ribs)
    C["viewer"] = Pos(0, 0, plate_shift()) * C["viewer"]
    C["stripe_plate"] = Pos(0, 0, CAM.S_SCREEN() + CAM.PAPER_T) * stripe_plate()
    # camera frame: +z from the hole to the eye, +y up  ->  set-up frame: -y from the hole to the eye, z up
    return {k: Pos(0, HOLE_Y, AXIS_H) * Rot(90, 0, 0) * v for k, v in C.items()}


SHIELD_W, SHIELD_H, SHIELD_CUT_W, SHIELD_CUT_H = 200.0, 150.0, 52.0, 66.0


def shield():
    """card shield, stood over the tube between lid 1 and the cradle; it hangs on the tube"""
    s = Rectangle(SHIELD_W, SHIELD_H) - Pos(0, -SHIELD_H / 2 + SHIELD_CUT_H / 2) * Rectangle(SHIELD_CUT_W, SHIELD_CUT_H)
    z = AXIS_H + CAM.TUBE_OUT / 2 - SHIELD_CUT_H + SHIELD_H / 2 + 0.05
    return Pos(0, SHIELD_T, z) * Rot(90, 0, 0) * extrude(s, amount=SHIELD_T)


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def mass(v):
    return v / 1000 * DENSITY


def assembly_checks(P):
    out = {}
    A, S, C, G = P["arrow_plate"], P["phone_stand"], P["cradle"], P["stripe_plate"]
    for k, p in P.items():
        assert p.is_valid and len(p.solids()) == 1, k
        assert abs(p.bounding_box().min.Z) < 1e-6, k
        s = sorted((p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
        assert s[1] >= 30 and s[2] <= 170, f"{k}: {s}"
    # 1 the arrow: right length, open, solid round it; the smallest phone lights all of it, the plate hides the rest of the largest
    assert abs(ARROW_L - MODEL.INPUTS["arrow"]["value"]) < 1e-9 and abs(SHAFT_H - MODEL.INPUTS["shaft"]["value"]) < 1e-9
    assert PITCH == MODEL.INPUTS["pitch"]["value"] and abs(CAM.S_SCREEN() - MODEL.INPUTS["s"]["value"]) < 1e-9 and CAM.VIEW_IN == MODEL.INPUTS["view"]["value"]
    z = PLATE_T / 2
    for x, y, open_ in ((ARROW_L / 2 - 0.5, 0, 1), (ARROW_L / 2 + 0.3, 0, 0), (-ARROW_L / 2 + 0.3, 0, 1), (-ARROW_L / 2 - 0.3, 0, 0), (-20, SHAFT_H / 2 - 0.2, 1), (-20, SHAFT_H / 2 + 0.2, 0),
                        (ARROW_L / 2 - HEAD_L + 0.2, HEAD_H / 2 - 0.5, 1)):
        assert A.is_inside((x, y, z)) == (not open_), (x, y)
    lo, hi = PLATE_H / 2 - HEAD_H / 2, PLATE_H / 2 + HEAD_H / 2
    assert lo - TOE_H >= 5 and lo > BEZEL + 5 and hi <= PHONE_W[0] - 2.5, "the smallest phone's screen lies behind the whole arrow"
    assert PHONE_W[1] <= PLATE_H and PHONE_L[1] <= PLATE_L and PHONE_L[0] / 2 - 10 >= ARROW_L / 2 + 5
    out["arrow_above_phone_foot_mm"] = [lo, hi]
    # 2 stand: plate + phone go in at every size, touch nothing else, lean back, stand steady
    st = {}
    for t, w, l in ((PHONE_T[0], PHONE_W[0], PHONE_L[0]), (9.0, 72.0, 150.0), (PHONE_T[1], PHONE_W[1], PHONE_L[1])):
        a = lean(t)
        assert t + PLATE_T + 2 * MACHINE_VAR < TROUGH and 5 <= a < 20
        pl, ph = plate_in_use(t, A), phone_solid(w, l, t)
        assert vol(pl, S) < 1 and vol(ph, S) < 1 and vol(pl, ph) < 1, (t, vol(pl, S), vol(ph, S), vol(pl, ph))
        y, h = arrow_middle(t)
        # centre of mass of phone and plate; sideways push (N) on the top edge that tips stand and phone
        m = 0.17 + mass(A.volume) * 0.6 / 1000 + 0.0
        ar = math.radians(a)
        yc = TOE_T + (PLATE_T + t / 2) / math.cos(ar) + w / 2 * math.sin(ar)
        top = ST_T + w * math.cos(ar)
        W = m * 9.81
        st[f"phone {t:g} mm thick, {w:g} wide"] = {"lean_deg": round(a, 1), "arrow_middle_height_mm": round(h, 1), "arrow_middle_behind_front_edge_mm": round(y, 1),
                                                  "push_on_top_edge_tips_back_N": round(W * (ST_D - yc) / top, 2), "push_on_top_edge_tips_forward_N": round(W * (yc + FOOT) / top, 2)}
        assert ST_D - yc > 15 and yc + FOOT > 25
        assert abs(h - AXIS_H) * CAM.S_SCREEN() / 200 < 1.5, "arrow and hole at one height"
    out["phone_on_stand"] = st
    assert abs(lean(9.0) - LEAN) < 2.5
    assert not S.is_inside((0, TOE_T + 5, ST_T - RELIEF / 2)) and S.is_inside((RAIL_X + 5, TOE_T + 5, ST_T - RELIEF / 2)), "buttons stay free in the middle"
    assert not S.is_inside((0, 1.0, ST_T / 2)) and S.is_inside((5, 1.0, ST_T / 2)), "notch"
    # 3 cradle and the real camera of station 13, M and L parts
    for var in ("M", "L"):
        cam = camera_in_use(var)
        for k, v in cam.items():
            assert vol(v, C) < 1, (var, k, vol(v, C))
        for a_, b_ in (("stripe_plate", "viewer"), ("stripe_plate", "tube")):
            assert vol(cam[a_], cam[b_]) < 1, (var, a_, b_, vol(cam[a_], cam[b_]))
    cam = camera_in_use("M")
    bb = {k: v.bounding_box() for k, v in cam.items()}
    room = bb["lid"].min.Y - bb["viewer"].max.Y
    play = room - CR_L1 - SHIELD_T
    assert 1.0 <= play <= 4.0, play
    out["camera_slides_in_the_cradle_mm"] = round(play, 2)
    assert abs(CR_CLEAR - MACHINE_VAR * 2 - 0.5) < 1e-9
    out["camera_turns_in_the_cradle_deg"] = round(math.degrees(math.atan((CR_CLEAR + MACHINE_VAR) / CR_L1)), 2)
    vols = {"lid": cam["lid"].volume, "tube": cam["tube"].volume, "viewer": cam["viewer"].volume, "stripe_plate": G.volume}
    yc = sum(vols[k] * cam[k].center().Y for k in vols) / sum(vols.values())
    yfork = -CR_L + 7 + FORK_T / 2
    assert yfork + 15 < yc < -5, "the camera's weight lies between the front rib and the fork"
    out["camera_weight_behind_cradle_front_mm"] = round(-yc, 1)
    assert not C.is_inside((0, -CR_RIB / 2, RIB_TOP - 1)) and C.is_inside((8, -CR_RIB / 2, RIB_TOP - 1)), "sighting notch"
    rim = -bb["viewer"].min.Y
    out["viewer_rim_past_the_table_edge_mm"] = round(rim - CR_L, 1)
    assert rim - CR_L > 20
    mcam, mcr = mass(sum(vols.values())), mass(C.volume)
    # push down on the rim that tips the cradle over the table edge, no tape (all solid volume: an upper mass)
    push = (mcam * (CR_L + yc) + mcr * CR_L * 0.62) / 1000 * 9.81 / (rim - CR_L)
    out["push_down_on_rim_that_tips_it_without_tape_N"] = round(push, 2)
    # 4 shield hangs on the tube between lid 1 and the cradle, clear of both
    sh = shield()
    for k, v in cam.items():
        assert vol(sh, v) < 1, k
    assert vol(sh, C) < 1
    out["shield_above_the_table_mm"] = round(sh.bounding_box().min.Z, 2)
    out["shield_behind_lid_overlap_top_mm"] = round(CAM.lid_in() / 2 + CAM.LID_WALL - CAM.TUBE_OUT / 2, 2)
    out["shield_behind_lid_overlap_side_mm"] = round(CAM.lid_in() / 2 + CAM.LID_WALL - SHIELD_CUT_W / 2, 2)
    assert 0 <= out["shield_above_the_table_mm"] <= 3
    # 5 stripe plate: drops into the viewer's sleeve past its ribs, covers what can be seen, bars where they should be
    slot = CAM.sleeve_in("M") - 2 * CAM.RIB_H
    assert slot - SP >= 0.35 + MACHINE_VAR, slot - SP
    out["stripe_plate_play_between_the_ribs_mm"] = round(slot - SP, 2)
    assert SP_IN >= CAM.VIEW_IN and CAM.SLEEVE_L - plate_shift() > 10
    out["viewer_sits_further_back_mm"] = round(plate_shift(), 2)
    for i in range(-4, 5):
        assert G.is_inside((i * PITCH, 0, 0.6)) and not G.is_inside((i * PITCH + PITCH / 2, 0, 0.6))
    pic_h = HEAD_H * CAM.S_SCREEN() / 200 / 2 + 2.6 / 2 * 1.4
    assert TIE_Y - BAR_W / 2 > pic_h, "cross bars lie clear of the picture"
    # 6 distances: from the tape marks to hole and arrow
    ex = {t: arrow_middle(t)[0] - HOLE_Y for t in (PHONE_T[0], 9.0, PHONE_T[1])}
    lo_, hi_ = MODEL.ASSUMPTIONS["extra"]["range"]
    assert all(lo_ <= v for v in ex.values()) and all(v + play <= hi_ for v in ex.values()), (ex, play)
    out["hole_to_arrow_minus_tape_distance_mm"] = {str(k): round(v, 1) for k, v in ex.items()}
    out["table_length_needed_mm"] = round(CR_L + 600 + ST_D)
    # 7 the light path: nothing of the stand's toes or of the cradle hides the arrow from the hole
    y, h = arrow_middle()
    zt = ST_T + TOE_H
    for D in (200, 400, 600):
        low = arrow_middle()[1] - HEAD_H / 2 * math.cos(math.radians(LEAN))
        assert low - zt > 3
    # 8 strength: post root when a 20 N push backwards comes at its top (model estimate)
    I = GUSSET_T * GUSSET_D ** 2 / 6
    out["post_root_stress_at_20N_MPa"] = round(20 * POST_H / I, 1)
    assert 20 * POST_H / I < 15
    out["model"] = MODEL.summary()
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    add("arrow_plate", "arrow, tip", (ARROW_L / 2, 0, PLATE_T), "front face")
    add("arrow_plate", "arrow, tail end", (-ARROW_L / 2, 0, PLATE_T), "front face")
    add("arrow_plate", "arrow, middle", (0, 0, PLATE_T), "open")
    add("arrow_plate", "long edge that stands in the trough", (0, -PLATE_H / 2, 0), "edge; either long edge")
    add("phone_stand", "trough, right rail", (51, TOE_T + TROUGH / 2, ST_T), "facing up")
    add("phone_stand", "front lip, right", (51, 0, ST_T + TOE_H), "front")
    add("phone_stand", "post, right, top", (POST_X, TOE_T + TROUGH, ST_T + POST_H), "front of the post")
    add("phone_stand", "notch for the tape line", (0, NOTCH_D, ST_T), "front edge")
    add("phone_stand", "foot, right, front end", (51, -FOOT, 0), "bed face; reaches in front of the front edge")
    add("phone_stand", "front edge", (0, 0, 0), "the edge between the two feet; it goes on the marks")
    add("cradle", "front edge", (0, 0, 0), "the zero of the tape line")
    add("cradle", "sighting notch, front", (0, -CR_RIB / 2, RIB_TOP - NOTCH_D), "top of the front rib")
    add("cradle", "sighting notch, back", (0, -CR_L + 7, FORK_TOP - NOTCH_D), "top of the fork")
    add("cradle", "wing for tape, right", (CR_IN / 2 + CR_WALL + CR_WING / 2, -CR_L1 / 2, CR_BASE_T), "facing up")
    add("cradle", "wing for tape, left", (-(CR_IN / 2 + CR_WALL + CR_WING / 2), -CR_L1 / 2, CR_BASE_T), "facing up")
    add("cradle", "back edge, goes to the table edge", (0, -CR_L, 0), "back edge")
    add("cradle", "fork", (0, -CR_L + 7, FORK_TOP), "carries the viewer")
    add("stripe_plate", "bar, middle", (0, 0, SP_T), "top")
    add("stripe_plate", "gap, first right of the middle", (PITCH / 2, 0, SP_T), "open: one light stripe")
    add("stripe_plate", "cross bar, upper", (0, TIE_Y, SP_T), "top")
    a = "assembly"
    add(a, "hole", (0, HOLE_Y, AXIS_H), "lid 1, outer face")
    add(a, "paper", (0, HOLE_Y - CAM.S_SCREEN(), AXIS_H), "inside the camera, seen from the child")
    add(a, "viewer rim, middle", (0, camera_in_use()["viewer"].bounding_box().min.Y, AXIS_H), "open end towards the child")
    add(a, "eye: level with the camera, 30 cm from the paper", (0, HOLE_Y - CAM.S_SCREEN() - 300, AXIS_H), "set-up frame")
    y, h = arrow_middle()
    for D in (200, 300, 400, 600):
        add(a, f"mark {D // 10} cm on the tape", (0, D, 0), "set-up frame")
        add(a, f"arrow, middle, stand at {D // 10} cm", (0, D + y, h), "set-up frame, phone 9 mm thick")
    add(a, "table edge", (0, -CR_L, 0), "set-up frame")
    add(a, "shield, top edge", (0, 0, shield().bounding_box().max.Z), "set-up frame")
    return F


def oracle(res):
    n = MODEL.nominal()
    c = {str(D // 10): round(2 * MODEL.ideal(n, float(D))) / 2 for D in (200, 300, 400, 600)}
    return {"stripes_20": c["20"], "stripes_30": c["30"], "stripes_40": c["40"], "stripes_60": c["60"],
            "picture_mm": {str(D // 10): round(MODEL.ideal(n, float(D)) * PITCH, 1) for D in (200, 300, 400, 600)},
            "product_cm_x_stripes": {k: float(k) * v for k, v in c.items()}, "arrow_mm": ARROW_L, "hole_to_paper_mm": CAM.S_SCREEN(),
            **MODEL.summary(),
            "_note": "model estimates (experiments/OP+4/model.py), not bench-tested; stripes rounded to the nearest half",
            "eye_position": "named point 'eye: level with the camera, 30 cm from the paper' in features.json",
            "profile_arrow_moves_away": ["picture gets shorter"], "profile_picture_points": ["the other way from the arrow"]}


MARKS = {"arrow_plate": ["an arrow, 9 cm long, cut right through", "no letters"], "phone_stand": ["V notch in the middle of the front edge, between the two feet", "no letters"],
         "cradle": ["V notch on top of the front rib and of the fork", "no letters"], "stripe_plate": ["9 upright bars, 5 mm from one to the next", "no letters"]}
ROWS = {"arrow_plate": ["arrow plate (9 cm arrow, cut through)", "1", "flat, either face down"],
        "phone_stand": ["phone stand (trough, two posts)", "1", "base down, posts up"],
        "cradle": ["cradle (holds the camera)", "1", "base down, walls up"],
        "stripe_plate": ["stripe plate (upright bars, 5 mm apart)", "1", "flat"]}
WALLS = {"arrow_plate": PLATE_T, "phone_stand": ST_T - RELIEF, "cradle": CR_WALL, "stripe_plate": BAR_W}
ROLE = {"arrow_plate": "target", "phone_stand": "frame", "cradle": "frame", "stripe_plate": "scale"}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in P.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": k.replace("_", " "), "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": round(WALLS[k], 2),
                   "role": ROLE[k], "load_path": k == "phone_stand", "small": False, "marks": MARKS[k], "print_face": "the flat side"})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


BUILD = {"arrow_plate": arrow_plate, "phone_stand": phone_stand, "cradle": cradle, "stripe_plate": stripe_plate}

if __name__ == "__main__":
    parts = {k: f() for k, f in BUILD.items()}
    print({k: (str(p.bounding_box().size), round(p.volume / 1000, 2)) for k, p in parts.items()})
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
