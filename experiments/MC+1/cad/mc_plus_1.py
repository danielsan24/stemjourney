#!/usr/bin/env python3
"""MC+1 The Click-Click Crane: three parametric parts (build123d). Run:  .venv/bin/python experiments/MC+1/cad/mc_plus_1.py

Original design, Apache-2.0 (The StemJourney contributors), redesign from concept: no outside geometry, no outside number.

BASE    lies flat at the edge of a table, its round nose sticks out over the edge. One piece with: a hollow post, a guard ring, and the
        click arm, a thin springy strip that stands in a slot of the plate and touches the toothed wheel of the winder.
WINDER  toothed wheel, drum for the string, slanted arm and handle in one piece. It drops over the post.
PIN     the pin standard of MC-1 (8 mm, split tail, imported from mc_1.py), longer. It goes down through the post and snaps under the plate;
        its head keeps the winder on.
VARIANTS (quantity 0, printed only if the test fit asks): pin_S and pin_L (thinner and thicker shaft), winder_loose and winder_snug (bore).

World frame = base as printed = base in use: z = 0 table top, +x out over the table's edge, post at x = y = 0.
Lifting = the winder turns clockwise seen from above. The string leaves the drum on the -y side. The click arm is on the +y side.
Winder frame: bottom of the toothed wheel z = 0, arm with the handle along +x. The sizes of the effect live in ../model.py.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Circle, Cone, Cylinder, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, Vector, chamfer, extrude,
                       fillet, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "MC-1", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
import model as M  # noqa: E402
import mc_1  # noqa: E402  (pin standard: 8.0 mm pin, 0.20 location fit, 0.35 detent)

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15
CYL = (Align.CENTER, Align.CENTER, Align.MIN)

# ---------------- plate ----------------
T = 4.0                          # plate
EDGE = 0.4                       # first-layer chamfer
X_EDGE, X_BACK, Y_SIDE = M.X_EDGE, M.X_BACK, M.Y_SIDE
NOSE_X1 = 63.0                   # front of the nose
# ---------------- winder on the post (free fit) ----------------
POST_D = 2 * M.R_POST
POST_FREE = 0.45                 # bore of the winder = 14.45 (free / rotating, rule 25)
BORE_D = POST_D + POST_FREE
RING_H = 0.8                     # raised ring the winder rests on: air under the toothed wheel
RING_R0, RING_R1 = 8.0, 11.0
Z_W = T + RING_H                 # world height of the winder's bottom
POST_VAR = 0.10                  # winder_loose: +0.10 on the bore (it drags); winder_snug: -0.10 (it wobbles)
AXIAL = 0.6                      # free play between the winder and the head of the pin
# ---------------- toothed wheel ----------------
N, R_TIP, R_ROOT = M.TEETH, M.R_TIP, M.R_ROOT
WHEEL_T = 5.0
UNDERCUT = 8.0                   # degrees: the steep face leans, so that the load pulls the click arm in, not out
LAND = 1.5                       # degrees of flat top on a tooth
# ---------------- drum, flange, arm, handle ----------------
R_DRUM = M.R_DRUM
DRUM_H = 10.0                    # room for the string
LEAN = 1.05                      # overhangs rise 1.05 for every 1 across: no supports
R_FLANGE = 17.0
Z_DRUM1 = WHEEL_T + DRUM_H       # winder frame: top of the string's room
Z_HUB = Z_DRUM1 + LEAN * (R_FLANGE - R_DRUM) + 0.25   # flat top of the winder, the head of the pin is above it
STRING_HOLE = 2.4                # hole for the string: thickest string 1.5 (+0.9), narrower than the knot of the thinnest
STRING_R = 14.0
R_KNOB, KNOB_D, KNOB_H = M.R_KNOB, 13.0, 22.0
W_ARM, V_ARM = 12.0, 10.0        # slanted arm: width, height measured straight up
U_ARM0 = 9.8                     # the arm starts here: clear of the pin's head
Z_KNEE = Z_DRUM1 + LEAN * (R_KNOB + KNOB_D / 2 - R_DRUM)     # underside at the handle's outer side
Z_KNOB = Z_KNEE + 2.4            # foot of the handle
# ---------------- pin (MC-1 standard, longer) ----------------
PIN_D = mc_1.PIN_NOM
PIN_LOC = mc_1.BOARD_LOC         # hole 8.20 (location)
PIN_VAR = 0.15                   # pin_S: shaft 7.85 (hole too tight); pin_L: shaft 8.15 (hole too wide)
MARK_S, MARK_SD = 5.0, 0.6       # size letter in the head of pin_S and pin_L: height, depth
PIN_FLAT = mc_1.PIN_FLAT
DETENT = mc_1.DETENT_INTERF      # bulge 0.35 proud on each side
HEAD_D, HEAD_T = 17.6, 4.5       # head over the winder's bore
SPLIT_W, SPLIT_L = 1.0, 19.0     # split tail
CATCH_D, CATCH_H = 9.8, 2.8      # wider room under the plate where the bulge opens; its roof is a 45 degree cone up to the pin's hole
B_CONE, B_FLAT, B_LEAD = 0.5, 0.5, 1.2
LEAD_IN = 0.8                    # funnel at the top of the pin's hole
TAIL_UP = 0.3                    # the tail ends this far above the table
Z_HEAD = Z_W + Z_HUB + AXIAL     # world: underside of the head
SHAFT = Z_HEAD - TAIL_UP
PIN_LEN = HEAD_T + SHAFT
# ---------------- guard ring ----------------
GUARD_AIR = 1.0                  # tooth tips to the ring
GUARD_T = 2.0
GUARD_Z = Z_W + WHEEL_T + 0.4
GUARD_X0, GUARD_X1 = -12.0, 10.0  # the ring is open here, on the +y side, for the click arm: no feather edges
# ---------------- click arm ----------------
AT, AL, AH = M.ARM_T, M.ARM_L, M.ARM_H
Y_ARM = R_TIP + 1.7              # inner face of the strip: free of the tooth tips
R_BEAK = R_ROOT + M.ARM_GAP      # tip of the arm, at rest
SLOT_IN = 1.3                    # air between the strip and the plate, inner side
TRAVEL = 4.0                     # the strip can be pulled out by this much, then the plate stops it
BEAK_L = 10.0                    # length of the slope behind the tip
TAB_T, TAB_H = 3.0, 19.0         # tab to hold: thickness, height
TAB_X0, TAB_X1, TAB_Y1 = 10.0, 27.0, 45.0
# ---------------- nose ----------------
Y_STR = -(R_DRUM + 0.6)          # the string's line
NOSE_W, NOSE_Z = 18.0, 16.0
NOSE_X0 = 44.0
NOSE_R = 11.0
GROOVE_W, GROOVE_D = 3.0, 3.0    # guides the string (1.5 mm at most)
# ---------------- marks ----------------
MARK_D = 0.8


def cyl(r, h, z=0.0):
    return Pos(0, 0, z) * Cylinder(r, h, align=CYL)


def ratchet_pts():
    """outline of the toothed wheel, winder frame. Steep faces look counter-clockwise; seen from its foot at angle a the tooth top leans over the gap."""
    d = math.degrees((R_TIP - R_ROOT) * math.tan(math.radians(UNDERCUT)) / R_TIP)
    pts, p = [], 360.0 / N
    for k in range(N):
        a = k * p
        pts.append((R_ROOT, a))                       # foot of the steep face
        for i in range(1, 7):                         # the slope, up to the next tooth's top
            f = i / 6
            pts.append((R_ROOT + (R_TIP - R_ROOT) * f, a + (p + d - LAND) * f))
        pts.append((R_TIP, a + p + d))
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in pts]


def winder(free=POST_FREE):
    """free: air on the post; winder_loose and winder_snug have POST_FREE + / - POST_VAR"""
    bore = POST_D + free
    w = extrude(Polygon(*ratchet_pts(), align=None), WHEEL_T)
    w += cyl(R_DRUM, Z_HUB)
    w += Pos(0, 0, Z_DRUM1) * Cone(R_DRUM, R_FLANGE, LEAN * (R_FLANGE - R_DRUM), align=CYL)
    w += cyl(R_FLANGE, 0.25, Z_HUB - 0.25)
    low = lambda u: Z_DRUM1 + LEAN * (u - R_DRUM)
    u1 = R_KNOB + KNOB_D / 2
    u_in = R_KNOB - KNOB_D / 2
    prof = Polygon((U_ARM0, Z_DRUM1), (R_DRUM, Z_DRUM1), (u1, low(u1)), (u1, Z_KNOB), (u_in, Z_KNOB), (R_DRUM + 1, low(R_DRUM + 1) + V_ARM),
                   (U_ARM0, low(R_DRUM) + V_ARM), align=None)
    arm = extrude(Plane.XZ * prof, W_ARM / 2, both=True)
    end = Pos(R_KNOB, 0, 0) * cyl(KNOB_D / 2, 80)
    keep = extrude(Plane.XZ * Polygon((0, Z_DRUM1), (R_DRUM, Z_DRUM1), (R_DRUM + 40, low(R_DRUM + 40)), (R_DRUM + 40, 100), (0, 100), align=None), 20, both=True)
    block = Pos(R_KNOB / 2, 0, 0) * Box(R_KNOB, 40, 200)
    arm = (arm & block) + (arm & end)                 # round end under the handle
    w += arm
    knob = Pos(R_KNOB, 0, Z_DRUM1) * Cylinder(KNOB_D / 2, Z_KNOB + KNOB_H - Z_DRUM1, align=CYL)
    knob = fillet(knob.edges().sort_by(Axis.Z)[-1:], 2.5)
    w += knob & keep
    w -= cyl(bore / 2, 100, -1)
    w -= cyl(R_HEADROOM, 100, Z_HUB)
    w -= cone_in(bore / 2, EDGE)
    w -= Pos(-STRING_R, 0, 0) * cyl(STRING_HOLE / 2, 40, Z_DRUM1 - 1)
    return w


R_HEADROOM = U_ARM0 - 0.01        # nothing of the winder is above its flat top nearer to the middle than this


def cone_in(r, c, z=0.0):
    """first-layer chamfer of a hole of radius r at height z"""
    return Pos(0, 0, z) * Cone(r + c, r, c, align=CYL)


def pin(d=PIN_D, size=""):
    """d: thickness of the shaft; size: letter in the outer face of the head, for pin_S and pin_L"""
    r = d / 2
    X = lambda s: Rot(0, 90, 0) * s
    p = X(cyl(HEAD_D / 2, HEAD_T))
    p = chamfer(p.edges().sort_by(Axis.X)[:1], 0.8)
    p += X(cyl(r, PIN_LEN))
    p = chamfer(p.edges().sort_by(Axis.X)[-1:], 0.6)
    b0 = HEAD_T + Z_HEAD - CATCH_H + 0.1             # the bulge starts just under the ledge in the plate
    rb = r + DETENT
    b = Pos(b0, 0, 0) * X(Cone(r, rb, B_CONE, align=CYL))
    b += Pos(b0 + B_CONE, 0, 0) * X(cyl(rb, B_FLAT))
    b += Pos(b0 + B_CONE + B_FLAT, 0, 0) * X(Cone(rb, r - 0.2, B_LEAD, align=CYL))
    b &= Box(200, 50, 2 * PIN_FLAT)                  # proud only at the sides, where the tail can bend
    p += b
    p -= Pos(PIN_LEN / 2, 0, -PIN_FLAT - 10) * Box(PIN_LEN + 20, 40, 20)
    p -= Pos(PIN_LEN - SPLIT_L / 2 + 0.5, 0, 0) * Box(SPLIT_L + 1, SPLIT_W, 40)
    if size:                                         # the pin prints on its side: the letter stands in a wall
        p -= Plane(origin=(MARK_SD, 0, 1.0), x_dir=(0, -1, 0), z_dir=(-1, 0, 0)).location * extrude(stroke_text(size, height=MARK_S), amount=MARK_SD + 0.01)
    return Pos(0, 0, PIN_FLAT) * p


def arm_plan():
    """click arm seen from above, world frame, at rest. Root at x = -ARM_L, tip at x = 0."""
    steep = math.tan(math.radians(UNDERCUT))
    y0, y1 = Y_ARM, Y_ARM + AT
    strip = Polygon((-AL - 4, y0), (TAB_X0, y0), (TAB_X0, y1), (-AL - 4, y1), align=None)
    beak = Polygon((-BEAK_L, y0 + 0.1), (-0.8, R_BEAK), (0, R_BEAK), (-(y0 - R_BEAK) * steep, y0 + 0.1), align=None)
    return strip + beak


def tab_line(off):
    """centre line of the tab moved sideways by off"""
    a = math.atan2(TAB_Y1 - (Y_ARM + AT / 2), TAB_X1 - TAB_X0)
    n = (-math.sin(a), math.cos(a))
    q = lambda x, y: (x + n[0] * off, y + n[1] * off)
    return q(TAB_X0 - 1.0, Y_ARM + AT / 2 + 0.4), q(TAB_X1, TAB_Y1), a


def tab():
    (x0, y0), (x1, y1), a = tab_line(0)
    L = math.dist((x0, y0), (x1, y1))
    t = Pos((x0 + x1) / 2, (y0 + y1) / 2, 0) * Rot(0, 0, math.degrees(a)) * extrude(RectangleRounded(L + TAB_T, TAB_T, TAB_T / 2 - 0.05), TAB_H)
    cut = Pos(x0, y0, 0) * Rot(0, 0, math.degrees(a)) * extrude(Plane.XZ * Polygon((-5, AH), (2, AH), (2 + TAB_H - AH, TAB_H), (2 + TAB_H - AH, 60), (-5, 60), align=None), 10, both=True)
    t = t - cut
    top = [e for e in t.edges() if e.center().Z > TAB_H - 0.01 and math.hypot(e.center().X - x1, e.center().Y - y1) < 3.2 * TAB_T]
    return chamfer(top, 0.7)


def plate_poly():
    ys, xb = Y_SIDE, X_BACK
    return Polygon((xb, -ys), (-30, -ys), (X_EDGE, -34), (X_EDGE, 18), (30, 24.8), (5, 24.8),
                   (5, Y_ARM + AT + TRAVEL), (5, ys), (xb, ys), align=None)


def windows():
    """openings that save plastic, away from every load: two in the back of the plate"""
    out = []
    for s in (-1, 1):
        out.append(Pos((X_BACK - 44) / 2 - 1.0, s * 18.0) * RectangleRounded(27, 22, 3))
    return out


def base(arm=True):
    """arm=False: without the springy strip and its tab (for poses with the arm pulled out)"""
    b = extrude(plate_poly(), T)
    b = fillet([e for e in b.edges().filter_by(Axis.Z) if e.center().X > X_EDGE - 1], 3)
    b = fillet([e for e in b.edges().filter_by(Axis.Z) if e.center().X < -80], 6)
    b = chamfer_bed(b)                                # before the slot: the slot has 1.3 mm of air
    # slot for the click arm, open to the side where the tab is
    y0, y1 = Y_ARM - SLOT_IN, Y_ARM + AT + TRAVEL
    slot = Pos((-AL + 60) / 2, (y0 + y1) / 2, 0) * Box(AL + 60, y1 - y0, 60)
    beakroom = extrude(Polygon((-BEAK_L - 3, y0 + 1), (-3.0, R_BEAK - SLOT_IN), (3, R_BEAK - SLOT_IN), (3, y0 + 1), align=None), 60, both=True)
    corner = Pos(5 + 40, y0 + 30, 0) * Box(80, 60, 60)
    guard = cyl(R_TIP + GUARD_AIR + GUARD_T, GUARD_Z) - cyl(R_TIP + GUARD_AIR, GUARD_Z)
    guard -= Pos((GUARD_X0 + GUARD_X1) / 2, 30, 0) * Box(GUARD_X1 - GUARD_X0, 60, 100)     # here the springy strip is the guard
    b += guard & Pos(0, 0, T - 1) * Box(200, 200, 100, align=CYL)
    b -= slot + beakroom + corner
    for w in windows():
        b -= extrude(w, 30, both=True)
    # post, ring, hole for the pin
    b += cyl(RING_R1, Z_W) - cyl(RING_R0 - 2, Z_W)
    b += cyl(POST_D / 2, Z_W + Z_HUB)
    b += Pos(0, 0, T) * Cone(RING_R0, POST_D / 2, 0.6, align=CYL)
    post_top = [e for e in b.edges() if abs(e.center().Z - (Z_W + Z_HUB)) < 1e-6]
    b = chamfer(post_top, 0.6)
    b -= cyl((PIN_D + PIN_LOC) / 2, 100, -1)
    r_pin = (PIN_D + PIN_LOC) / 2
    b -= cyl(CATCH_D / 2, CATCH_H - (CATCH_D / 2 - r_pin) + 1, -1)
    b -= Pos(0, 0, CATCH_H - (CATCH_D / 2 - r_pin)) * Cone(CATCH_D / 2, r_pin, CATCH_D / 2 - r_pin, align=CYL)     # no flat ledge: nothing droops
    b -= Pos(0, 0, Z_W + Z_HUB - LEAD_IN) * Cone((PIN_D + PIN_LOC) / 2, (PIN_D + PIN_LOC) / 2 + LEAD_IN, LEAD_IN, align=CYL)
    b += nose()
    # click arm and tab
    if arm:
        b += extrude(arm_plan(), AH) + tab()
    b += Pos(-AL - 2.0, Y_ARM + AT / 2, 0) * extrude(Rectangle(4.0, AT + 2 * SLOT_IN), AH)      # root block
    b = b - marks()
    return b


def chamfer_bed(b):
    f = b.faces().filter_by(Axis.Z).sort_by(Axis.Z)[0]
    return chamfer(f.outer_wire().edges(), EDGE)


def nose_prof(d=0.0, x0=NOSE_X0):
    """side view of the nose, moved inwards by d"""
    r, x1, z1 = NOSE_R - d, NOSE_X1 - d, NOSE_Z - d
    cx, cz = NOSE_X1 - NOSE_R, NOSE_Z - NOSE_R
    arc = [(cx + r * math.sin(math.radians(a)), cz + r * math.cos(math.radians(a))) for a in range(0, 91, 6)]
    return [(x0, z1)] + arc + [(x1, -1 if d else 0)]


def nose():
    n = extrude(Plane.XZ * Polygon(*nose_prof(), (NOSE_X0, 0), align=None), NOSE_W / 2, both=True)
    n = chamfer(n.faces().sort_by(Axis.X)[0].edges().sort_by(Axis.Z)[-1:], 6.0)
    n = fillet([e for e in n.edges() if abs(abs(e.center().Y) - NOSE_W / 2) < 1e-6 and e.center().Z > T + 0.5 and e.center().X > NOSE_X0 + 6.5], 1.0)
    out = nose_prof(-20, NOSE_X0 - 20)
    inn = nose_prof(GROOVE_D, NOSE_X0 - 20)
    g = extrude(Plane.XZ * (Polygon(*out, (NOSE_X1 + 20, -1), (NOSE_X0 - 20, -1), align=None) - Polygon(*inn, (NOSE_X0 - 20, -1), align=None)), GROOVE_W / 2, both=True)
    # wider mouth: a slack string finds the groove
    m = extrude(Plane.YZ * Polygon((-GROOVE_W / 2, NOSE_Z - 1.8), (GROOVE_W / 2, NOSE_Z - 1.8), (GROOVE_W / 2 + 2, NOSE_Z + .2), (-GROOVE_W / 2 - 2, NOSE_Z + .2), align=None), 200, both=True)
    return Pos(0, Y_STR, 0) * (n - g - m)


def marks():
    """the turning arrow on the back of the plate"""
    # arrow: lifting = clockwise seen from above; drawn at the back, where the rim moves towards +y
    r, w = 41.0, 2.0
    ring = (Circle(r + w / 2) - Circle(r - w / 2)) & Polygon((0, 0), *[(80 * math.cos(math.radians(a)), 80 * math.sin(math.radians(a))) for a in (166, 180, 194, 206)], align=None)
    a = math.radians(166)
    tip = Polygon((r * math.cos(a) + 7 * math.sin(a), r * math.sin(a) - 7 * math.cos(a)), ((r + 4.5) * math.cos(a), (r + 4.5) * math.sin(a)),
                  ((r - 4.5) * math.cos(a), (r - 4.5) * math.sin(a)), align=None)
    return Pos(0, 0, T - MARK_D) * extrude(ring + tip, 5)


# ================================================================ poses
def rest_angle():
    """winder angle at which a steep face stands against the tip of the click arm (tooth foot at 90 degrees)"""
    return 90.0


CONTACT = 0.12                   # degrees: the steep face just clear of the tip, so that the poses do not overlap


def winder_at(P, turn=0.0):
    """turn: degrees turned in the lifting direction (clockwise from above) from the rest position"""
    return Pos(0, 0, Z_W) * Rot(0, 0, 90.0 - 360 / N * 3 - turn - CONTACT) * P["winder"]


def pin_at(P):
    return Pos(0, 0, Z_HEAD + HEAD_T) * Rot(0, 90, 0) * Pos(0, 0, -PIN_FLAT) * P["pin"]


def arm_out(d):
    """click arm and tab with the tip pulled out by d. The strip bends near its root; the picture turns the front part about the point
    two thirds of the strip behind the tip, where the straight line through a bent strip's tip crosses the unbent strip."""
    a, x, whole = math.degrees(math.atan2(d, 2 * AL / 3)), -2 * AL / 3, extrude(arm_plan(), AH) + tab()
    half = Pos(x, 0, 0) * Box(300, 300, 100, align=(Align.MIN, Align.CENTER, Align.CENTER))
    joint = Pos(x, Y_ARM + AT / 2, 0) * cyl(AT / 2, AH)
    return (whole - half) + joint + Pos(x, Y_ARM + AT / 2, 0) * Rot(0, 0, a) * Pos(-x, -Y_ARM - AT / 2, 0) * (whole & half)


def crane(P, turn=0.0, out=0.0):
    """turn: degrees in the lifting direction; out: tip of the click arm pulled out by this many mm (4 = as far as it goes)"""
    b = P["base"] if not out else base(arm=False) + arm_out(out)
    return {"base": b, "winder": winder_at(P, turn), "pin": pin_at(P)}


def slope_r(turn):
    """radius of the toothed wheel under the tip of the click arm after turning by this much"""
    p = 360.0 / N
    d = math.degrees((R_TIP - R_ROOT) * math.tan(math.radians(UNDERCUT)) / R_TIP)
    return min(R_TIP, R_ROOT + (R_TIP - R_ROOT) * (turn % p) / (p + d - LAND))


TABLE_H = 730.0                  # table and bottle for the pictures only
BOTTLE_D, BOTTLE_H, NECK_D, NECK_Z = 65.0, 210.0, 28.0, 185.0


def string_line(lift=0.0, z=None):
    """points of the string in the world: drum, nose, down to the bottle's neck. lift: height of the bottle's foot above the floor"""
    z = z or Z_W + WHEEL_T + DRUM_H / 2
    r, cx, cz = NOSE_R - GROOVE_D + 0.6, NOSE_X1 - NOSE_R, NOSE_Z - NOSE_R
    arc = [(cx + r * math.sin(math.radians(a)), Y_STR, cz + r * math.cos(math.radians(a))) for a in range(0, 91, 10)]
    return [(0, Y_STR, z)] + arc + [(cx + r, Y_STR, -TABLE_H + NECK_Z + lift)]


def variants():
    """quantity 0: printed only if the test fit asks for one"""
    return {"pin_S": pin(PIN_D - PIN_VAR, "S"), "pin_L": pin(PIN_D + PIN_VAR, "L"), "winder_loose": winder(POST_FREE + POST_VAR), "winder_snug": winder(POST_FREE - POST_VAR)}


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(x.volume for x in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P):
    out, B, W, PN = {}, P["base"], P["winder"], P["pin"]
    ins = lambda s, *q: s.is_inside(Vector(*q))
    for n, s in P.items():
        assert len(s.solids()) == 1, n
    # 1 fits, on the solids
    zc = Z_W + 10
    for a in range(0, 360, 45):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        assert not ins(W, (BORE_D / 2 - .03) * c, (BORE_D / 2 - .03) * s_, 10) and ins(W, (BORE_D / 2 + .05) * c, (BORE_D / 2 + .05) * s_, 10)
        assert not ins(B, ((PIN_D + PIN_LOC) / 2 - .03) * c, ((PIN_D + PIN_LOC) / 2 - .03) * s_, zc) and ins(B, (POST_D / 2 - .05) * c, (POST_D / 2 - .05) * s_, zc)
    assert 0.35 <= POST_FREE <= 0.5 and 0.15 <= PIN_LOC <= 0.25
    out["winder on the post, clearance mm, at -0.15 / nominal / +0.15 on the bore"] = [round(POST_FREE + e, 2) for e in (-MACHINE_VAR, 0, MACHINE_VAR)]
    out["pin in the post, clearance mm, the same"] = [round(PIN_LOC + e, 2) for e in (-MACHINE_VAR, 0, MACHINE_VAR)]
    # 2 pin: snap
    bul = DETENT - PIN_LOC / 2
    out["pin catches behind the ledge by, mm each side, hole at -0.15 / nominal / +0.15"] = [round(bul - e / 2, 2) for e in (-MACHINE_VAR, 0, MACHINE_VAR)]
    t = PIN_D / 2 - SPLIT_W / 2
    eps = 1.5 * t * (bul + MACHINE_VAR / 2) / SPLIT_L ** 2
    out["strain in the pin's tail, along the layers, worst"] = f"{100 * eps:.2f} %"
    assert eps < 0.03 and SPLIT_W / 2 > bul + MACHINE_VAR / 2 and CATCH_D / 2 > PIN_D / 2 + DETENT + 0.4
    # the roof of the room is a cone: the bulge must open under it, for every pin, and still meet the edge of the hole
    z_full = CATCH_H - 0.1 - B_CONE                   # world height where the bulge is at its widest
    r_pin = (PIN_D + PIN_LOC) / 2
    r_room = lambda z: min(CATCH_D / 2, r_pin + CATCH_H - z)
    out["air round the open bulge under the cone, mm each side: pin_S / pin / pin_L"] = [round(r_room(z_full) - d / 2 - DETENT, 2) for d in (PIN_D - PIN_VAR, PIN_D, PIN_D + PIN_VAR)]
    assert min(out["air round the open bulge under the cone, mm each side: pin_S / pin / pin_L"]) >= 0.2
    # the variants
    V = variants()
    for n, s in V.items():
        assert len(s.solids()) == 1, n
        part = "winder" if n.startswith("winder") else "pin"
        pose = {**crane(P), part: winder_at({"winder": s}) if part == "winder" else pin_at({"pin": s})}
        assert vol(pose["winder"], pose["base"]) < .05 and vol(pose["pin"], pose["base"]) < .05 and vol(pose["pin"], pose["winder"]) < .05, n
    snap = lambda d, hole: (d + 2 * DETENT - hole) / 2
    tight, wide = PIN_D + PIN_LOC - MACHINE_VAR, PIN_D + PIN_LOC + MACHINE_VAR
    out["pin_S in a hole at -0.15 / pin_L in a hole at +0.15: air, catch each side, mm"] = [[round(h - d, 2), round(snap(d, h), 2)] for d, h in ((PIN_D - PIN_VAR, tight), (PIN_D + PIN_VAR, wide))]
    assert all(0.15 <= a <= 0.25 and c >= 0.15 for a, c in out["pin_S in a hole at -0.15 / pin_L in a hole at +0.15: air, catch each side, mm"])
    out["winder_loose in a bore at -0.15 / winder_snug in a bore at +0.15: air on the post, mm"] = [round(POST_FREE + POST_VAR - MACHINE_VAR, 2), round(POST_FREE - POST_VAR + MACHINE_VAR, 2)]
    assert HEAD_D / 2 - (BORE_D + POST_VAR) / 2 >= 1.4, "the head keeps the looser winder on"
    assert PIN_LEN >= 30, PIN_LEN
    assert HEAD_D / 2 - BORE_D / 2 >= 1.4, "the head keeps the winder on"
    # 3 posed: nothing overlaps, in any position of the winder, with the arm riding on the teeth, pulled out, and in between
    A = crane(P)
    assert vol(A["winder"], A["base"]) < .05 and vol(A["pin"], A["base"]) < .05 and vol(A["pin"], A["winder"]) < .05
    bare = base(arm=False)
    worst = 0.0
    for k in range(0, 360, 15):
        w = winder_at(P, k)
        assert vol(w, bare) < .05 and vol(w, A["pin"]) < .05, k
        d = w.distance_to(bare)
        worst = max(worst, d)
    for turn in (3, 10, 17, 24, 28):
        need = max(0.0, slope_r(turn) - R_BEAK)
        assert vol(winder_at(P, turn), arm_out(need + 0.35)) < .1, (turn, need)
    for turn in range(0, 30, 3):
        assert vol(winder_at(P, turn), arm_out(R_TIP - R_BEAK + 0.6)) < .02, "arm pulled out: the winder turns free"
    assert vol(arm_out(TRAVEL - 0.6) & Pos(-AL + 0.1, 0, 0) * Box(300, 300, 100, align=(Align.MIN, Align.CENTER, Align.CENTER)), bare) < .1, "room for the pulled arm"
    out["tip of the click arm at rest to the foot of the tooth mm"] = M.ARM_GAP
    out["tooth behind the tip, mm, worst of play 0.23 and +/-0.15 on both surfaces / nominal"] = [round(R_TIP - R_BEAK - POST_FREE / 2 - 2 * MACHINE_VAR, 2), round(R_TIP - R_BEAK, 2)]
    assert R_TIP - R_BEAK - POST_FREE / 2 - 2 * MACHINE_VAR > 1.0
    # turning back is blocked: half a degree against the lifting direction and the tooth stands in the arm
    assert vol(winder_at(P, -1.0), P["base"]) > 0.5, "the tooth stands against the arm"
    # 4 click arm: strain, spring, load
    y = TRAVEL
    e1, e2 = 1.5 * AT * (R_TIP - R_BEAK) / AL ** 2, 1.5 * AT * y / AL ** 2
    out["strain in the click arm, along the layers: at each click / pulled out as far as it goes"] = [f"{100 * e1:.2f} %", f"{100 * e2:.2f} %"]
    assert e1 < 0.006 and e2 < 0.015
    p = M.nominal()
    out["spring of the click arm at a tooth top, N"] = round(M.arm_k(p) * (R_TIP - R_BEAK), 2)
    worst_load = 0.285 * 9.81
    hold = worst_load * (R_DRUM + 1.5 * 2.3) / (R_TIP - 1)
    F = 20 * R_KNOB / (R_TIP - 1)
    Zs = AH * AT ** 2 / 6
    lever = Y_ARM + AT / 2 - (R_BEAK + 1.1)
    sig = lambda f: f * lever / Zs + f / (AH * AT)     # the whole moment on the thin strip, no help from the wheel
    buck = 2.05 * math.pi ** 2 * 2300 * (AH * AT ** 3 / 12) / AL ** 2
    out["push on the click arm: heaviest bottle, no friction / child pushes the handle back with 20 N, N"] = [round(hold, 1), round(F, 1)]
    out["stress in the click arm for both, MPa"] = [round(sig(hold), 1), round(sig(F), 1)]
    out["push that buckles the click arm, N"] = round(buck)
    assert sig(F) < 30 and buck > 2 * F
    # 5 post and base under a sideways push of 20 N on the handle (jammed)
    zh = Z_W + Z_KNOB + KNOB_H / 2
    I = math.pi / 64 * (POST_D ** 4 - (PIN_D + PIN_LOC) ** 4)
    s_post = 20 * (zh - T) / (I / (POST_D / 2))
    out["push of 20 N sideways on the handle: MPa across the layers at the foot of the post (solid wall)"] = round(s_post, 1)
    assert s_post < 20
    out["middle of the handle above the table mm"] = round(zh, 1)
    assert abs(zh - M.Z_PUSH) < 1, zh
    # 6 string
    assert STRING_HOLE + MACHINE_VAR < 3.0 * 1.0 and STRING_HOLE - MACHINE_VAR > 1.5 + 0.5
    assert STRING_R - STRING_HOLE / 2 > R_DRUM and R_FLANGE - STRING_R - STRING_HOLE / 2 >= 1.2
    assert STRING_R - 3.0 > HEAD_D / 2 + 0.5, "the knot is free of the pin's head"
    assert GROOVE_W - MACHINE_VAR > 1.5 and Y_STR > -Y_SIDE
    turns = DRUM_H / 1.5
    out["turns of the thickest string in one layer on the drum"] = round(turns, 1)
    # 7 gaps where teeth pass: all under 5 mm, so no finger gets in
    gaps = {"tooth gap to the guard ring": R_TIP + GUARD_AIR - R_ROOT, "tooth gap to the click arm": Y_ARM - R_ROOT, "under the toothed wheel": RING_H}
    out["gaps at the teeth mm"] = {k: round(v, 1) for k, v in gaps.items()}
    assert max(gaps.values()) < 5
    under = Z_W + Z_DRUM1 + LEAN * 5 - T
    out["least height between the slanted arm and the plate, outside the winder, mm"] = round(under, 1)
    # 8 weights for the model
    c = P["base"].center()
    out["base: centre of mass x, y mm"] = [round(c.X, 1), round(c.Y, 1)]
    assert abs(c.X - M.X_CG) < 2.5, c.X
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    from OCP.gp import gp_Ax1, gp_Pnt, gp_Dir
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(W.wrapped, g)
    iz = g.MomentOfInertia(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(0, 0, 1))) * 1.24e-3
    out["winder: moment of inertia, solid, g mm2"] = round(iz)
    assert iz * 0.5 < M.INERTIA < iz, iz
    for k in ("winder", "base"):
        g_ = P[k].volume * 1.24e-3
        out[f"{k}: solid, g"] = round(g_, 1)
    w = (M.WINDER_G + M.BASE_G) * M.G0
    free = w * (X_EDGE - M.X_CG) / (NOSE_X1 - GROOVE_D - X_EDGE)
    out["load at the string that tips the crane over the edge without tape, N; usual bottle, heaviest bottle, N"] = [round(free, 2), round(M.load(p), 2), round(worst_load, 2)]
    out["undone by hand"] = "pull the pin up by its head, or push its tail up from below; the winder lifts off; nothing needs a tool"
    return out


def features(P):
    F = []
    add = lambda part, n, q, face: F.append({"part": part, "feature": n, "xyz": [round(float(v), 2) for v in q], "face": face})
    zt = Z_W + Z_HUB
    add("base", "post, top", (0, 0, zt), "top"); add("base", "hole for the pin", (0, 0, zt), "top")
    add("base", "straight front edge: level with the table's edge", (X_EDGE, 8, T), "front, top")
    add("base", "nose, groove for the string", (NOSE_X1 - NOSE_R, Y_STR, NOSE_Z - GROOVE_D), "top"); add("base", "nose, front", (NOSE_X1 - GROOVE_D, Y_STR, 5), "front")
    add("base", "click arm, springy strip", (-AL / 2, Y_ARM + AT / 2, AH), "top"); add("base", "click arm, tip", (0, R_BEAK, AH), "top")
    (a0, b0), (a1, b1), _ = tab_line(0)
    add("base", "tab of the click arm (hold here)", ((a0 + 2 * a1) / 3, (b0 + 2 * b1) / 3, TAB_H), "top")
    add("base", "guard ring", (0, -(R_TIP + GUARD_AIR + GUARD_T / 2), GUARD_Z), "top")
    add("base", "turning arrow, middle", (-41, -1, T), "top"); add("base", "turning arrow, tip", (-41 * math.cos(math.radians(14)) + 1.7, 41 * math.sin(math.radians(14)) + 6.8, T), "top")
    add("base", "back rim, for tape", (X_BACK + 4, 0, T), "top"); add("base", "back corner, for tape, left", (X_BACK + 6, Y_SIDE - 5, T), "top"); add("base", "back corner, for tape, right", (X_BACK + 6, -Y_SIDE + 5, T), "top")
    add("base", "back of the plate (other hand here)", (X_BACK + 22, 0, T), "top")
    add("winder", "handle, top", (R_KNOB, 0, Z_KNOB + KNOB_H), "top"); add("winder", "handle, middle", (R_KNOB, 0, Z_KNOB + KNOB_H / 2), "side")
    add("winder", "hole for the string", (-STRING_R, 0, Z_HUB), "top"); add("winder", "drum", (0, -R_DRUM, WHEEL_T + DRUM_H / 2), "side")
    add("winder", "toothed wheel, a tooth", (R_TIP * math.cos(math.radians(30.8)), R_TIP * math.sin(math.radians(30.8)), WHEEL_T), "top"); add("winder", "bore", (0, 0, 0), "bottom")
    add("pin", "head", (0, 0, PIN_FLAT + 4), "side"); add("pin", "bulge on the split tail", (HEAD_T + Z_HEAD - CATCH_H + .9, PIN_D / 2 + DETENT, PIN_FLAT), "side")
    add("crane", "head of the pin", (0, 0, Z_HEAD + HEAD_T), "world")
    add("crane", "string on the drum", string_line()[0], "world"); add("crane", "string leaves the nose", string_line()[-2], "world")
    add("crane", "tooth against the click arm", (0, (R_TIP + R_ROOT) / 2, Z_W + WHEEL_T), "world")
    return F


def oracle(res):
    rows = M.homes(); t = M.table(rows); p = M.nominal(); v, e = M.runaway()
    return {"water_ml": 150, "string_cm": 110, "clicks_per_turn": N, "turns": 2, "clicks_in_two_turns": 2 * N, "rise_turn_cm": round(M.rise_turn(p) / 10), "rise_two_turns_cm": round(2 * M.rise_turn(p) / 10),
            "sink_less_than_cm": 1, "parts": 3,
            "rise_turn_mm": round(M.rise_turn(p), 1), "rise_click_mm": round(M.click_mm(p), 1), "sink_mm (5th, middle, 95th)": t["sink mm"], "one_turn_mm (5th, middle, 95th)": t["one turn mm"],
            "two_turns_mm (5th, middle, 95th)": t["two turns mm"], "homes_percent": {k: x for k, x in t.items() if isinstance(x, float)}, "push_on_handle_N (5th, middle, 95th)": t["push N"],
            "handle_let_go_with_the_arm_off_m_per_s": round(v, 1),
            "sequence": ["handle turned: the bottle rises, 12 clicks in a turn", "handle let go: the bottle sinks by less than one click and stays", "grown-up holds the handle and pulls the click arm off the teeth: the bottle goes down as the handle turns back"],
            "_note": "model estimates (experiments/MC+1/model.py), not bench-tested; clicks, turns, water and string are set by the design"}


VARIANT = {"pin_S": ("S pin", "the pin is too tight in the test fit", "lying on its flat side", 2.0), "pin_L": ("L pin", "the pin is loose in the test fit", "lying on its flat side", 2.1),
           "winder_loose": ("looser winder", "the winder drags on the post", "toothed wheel down, handle up", 1.8), "winder_snug": ("snugger winder", "the winder wobbles on the post", "toothed wheel down, handle up", 1.8)}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    bb = lambda s: [round(v, 2) for v in (s.bounding_box().size.X, s.bounding_box().size.Y, s.bounding_box().size.Z)]
    dump([
        {"id": "base", "name": "base", "qty": 1, "bbox_mm": bb(P["base"]), "min_wall_mm": AT, "role": "frame", "load_path": True, "small": False, "marks": ["a curved arrow, 0.8 mm deep, on the back of the plate: the way the handle turns"], "print_face": "flat underside; post up"},
        {"id": "winder", "name": "winder", "qty": 1, "bbox_mm": bb(P["winder"]), "min_wall_mm": 1.8, "role": "moving", "load_path": True, "small": False, "marks": ["no letters; one small hole for the string in the flat top"], "print_face": "toothed wheel; handle up"},
        {"id": "pin", "name": "pin", "qty": 1, "bbox_mm": bb(P["pin"]), "min_wall_mm": 2.1, "role": "pin", "load_path": False, "small": False, "marks": ["none"], "print_face": "flat side of the shaft"}] + [
        {"id": n, "name": VARIANT[n][0], "qty": 0, "bbox_mm": bb(s), "min_wall_mm": VARIANT[n][3], "role": "pin" if n.startswith("pin") else "moving", "load_path": n.startswith("winder"), "small": False,
         "marks": [f"the letter {n[-1]}, {MARK_SD} mm deep, in the head"] if n.startswith("pin") else ["no letters"], "print_face": VARIANT[n][2], "variant": True, "for": VARIANT[n][1]} for n, s in variants().items()], "parts.json")
    dump(features(P), "features.json"); dump(oracle(res), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"base": ["base (plate with post, guard ring, click arm and nose)", "1", "flat, post up"], "winder": ["winder (toothed wheel, drum, handle)", "1", "toothed wheel down, handle up"], "pin": ["pin (keeps the winder on)", "1", "lying on its flat side"],
          **{n: [f"{v[0]} (only if {v[1]})", "0", v[2]] for n, v in VARIANT.items()}}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"base": base(), "winder": winder(), "pin": pin()}
    for n_, s_ in parts.items():
        bb = s_.bounding_box().size
        print(n_, [round(v, 1) for v in (bb.X, bb.Y, bb.Z)], round(s_.volume / 1000, 2), "cm3", len(s_.solids()))
    checks = assembly_checks(parts)
    for n_, s_ in parts.items():
        export_part(s_, OUT, n_, tol=0.03)
    for n_, s_ in variants().items():
        export_part(s_, OUT, n_, tol=0.03)
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
