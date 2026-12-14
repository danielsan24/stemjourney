#!/usr/bin/env python3
"""AC-2 Stretch a Note: parametric parts (build123d), stage 2A, run 5 (s2a-r5-AC-2, 2026-12-04).

Original design, redesign from concept (no outside geometry, no outside numbers). Run:
    .venv/bin/python experiments/AC-2/cad/ac_2.py

ONE ZERO (spec sections 1 and 13, model.py): x = 0 is the middle (axis) of the start post. Every length the booklet
names is measured from it ALONG THE BOARD (x): slots 30, 60, 90 (to the bridge's top edge), post A 120, post B 150,
the band-check marks 60 and 90 (the slot numbers).
Assembly (board) coordinates: z = 0 is the board's top face (the board lies on the box, top face up); +x runs from the
start post towards posts A and B (the child sees the start post on the LEFT); the child sits at -y, so every number and
letter cut in the board reads upright from -y; y = 0 is the board's middle line, through the start post.
Every part is built in these coordinates and turned into its print orientation only for export (to_print).

Parts (names and counts as in contract.json): board x1, bridge x1; fit variant bridge_S (printed only if needed).

THE BAND CANNOT SLIP OFF TOWARDS A FACE: every post is a mushroom: an 8 mm neck (the band sits here) under a 12 mm cap
whose underside is a 42 degree lip, and a root rib on the
front of the neck (towards the bridge, between the band's two strands) that strengthens the root (r5 revision). With the bridge in, the band's pull on a post points inwards and upwards (at most
about 32 degrees above the board); on the lip's underside that pull presses the band into the corner between neck and
lip and its sliding part points DOWN the lip, back towards the neck (asserted in assembly_checks: lip_push). To come off
upwards the band must be stretched by hand over the 12 mm cap.

POSTS A AND B SIT 10 mm EITHER SIDE OF THE MIDDLE LINE (A towards +y, B towards -y): in one line, the band hooked on
post B would run through post A. Lengths stay along the board (x); the sideways offset adds under 0.25 % to a strand.
"""
import json
import math
import os
import sys

from build123d import (Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, chamfer, extrude, make_face, Polyline)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- fixed by the spec and model.py (the experiment; never a fit)
SLOTS = {"90": 90.0, "60": 60.0, "30": 30.0}   # zero -> bridge top edge, along the board (model L90, L60, L30)
POST_X = {"start": 0.0, "A": 120.0, "B": 150.0}  # zero -> post middle, along the board (model xA, xB)
POST_Y = {"start": 0.0, "A": 10.0, "B": -10.0}     # sideways: A and B off the middle line so the band to B clears post A
CREST = 20.0             # bridge top edge (groove floor) above the board's top face (model crest)
BAND_SEAT_FOOT = 1.0     # band's middle at a post when it sits at the foot (model seat; the thin band's half-width)

# ---------------------------------------------------------------- posts (fit with a bought object: the rubber band)
POST_D = 8.0             # neck diameter where the band sits (model post_d); a bought-object size, kept in any A1 mini version
NECK_H = 9.0             # neck height: rubber bands up to BAND_W_MAX wide stand on edge round it (+1.0 mm, bought-object clearance)
BAND_W_MAX = 8.0         # widest band allowed (contract band_width, "at most 8 mm wide")
CAP_D = 12.0             # cap: the lip that keeps the band on the post (2.0 mm over the neck all round)
CAP_UNDER_H = 2.2        # height of the lip's underside: 2.0 mm out over 2.2 mm up = 42 deg from vertical (printable, <= 45)
CAP_TOP_T = 1.5          # flat top of the cap
CAP_EDGE_CH = 0.5        # soft top edge of the cap (fingers stretch the band over it)

# ---------------------------------------------------------------- post root rib (strength; not a fit, never touches the band)
# A stretched band wraps round the BACK of a post (the side away from the bridge) and leaves it by two strands, one each side,
# about 8 mm apart. The front of the neck, between the two strands, never carries the band: a rib there thickens the post's
# root in the direction of the pull without touching the neck height, the neck diameter or the lip (stage 2A r5 revision,
# script review safety row 3: about 49 N on post B with a short wide band).
# Rib sizes per post, (width across the pull, reach out from the neck surface, height on the neck); the top slopes from
# (neck, height) down to (tip, board), 45 deg on both sizes, so there is no overhang.
RIB_AB = (3.2, 5.0, 5.0)    # posts A and B: two load-bearing walls (2 x 1.6) wide; the band past the bridge is never plucked
RIB_START = (2.4, 3.0, 3.0) # start post: the plucked part starts here, so its rib is lower and shorter (a pluck swing must
                            # not reach it; assembly_checks "rib_start_no_buzz"); one load-bearing wall (>= 1.6) wide
RIB = {"start": RIB_START, "A": RIB_AB, "B": RIB_AB}
RIB_DIR = {"start": 0.0, # direction of the pull in plan, degrees from +x: the start post is pulled towards +x;
           "A": math.degrees(math.atan2(-POST_Y["A"], -POST_X["A"])),   # posts A and B towards the start post
           "B": math.degrees(math.atan2(-POST_Y["B"], -POST_X["B"]))}   # (their strands run straight at it in plan)

# ---------------------------------------------------------------- board
BOARD_T = 5.0            # plate thickness = depth of every slot (through slots); load-bearing plate
BOARD_X0, BOARD_X1 = -9.0, 159.0    # 168 mm: 3 mm past the start post's cap and post B's cap
BOARD_W = 58.0           # across (y): band zone, bridge ends, and the row of numbers on the child's side
THRU = 1.0               # overlength of a through-cut past each face (not a fit)
EDGE_CH = 0.4            # first-layer chamfer on the bed-face edges of the board and of every slot; lead-in on the slot tops

# ---------------------------------------------------------------- slot / bridge foot (location fit, the one adjustable fit)
BRIDGE_T = 3.6           # fin thickness along x (and the M foot): load-bearing wall >= 1.6
SLOT_CLR = 0.20          # location fit, total (+0.10 per side): slot width = BRIDGE_T + SLOT_CLR
SLOT_W = BRIDGE_T + SLOT_CLR        # 3.80 across x
FOOT_S_DELTA = 0.15      # bridge S: foot 0.15 mm thinner (free fit 0.35), cut from the print-top side only
FOOT_L = 28.0            # foot length along y
SLOT_LEN_CLR = 0.50      # free along the slot (total): slot length = FOOT_L + SLOT_LEN_CLR
SLOT_L = FOOT_L + SLOT_LEN_CLR      # 28.5
FOOT_D = 4.5             # foot depth below the board's top face; < BOARD_T, so it never reaches the box
FOOT_CH = 0.4            # lead-in chamfer on the foot's bottom edges (the edges that enter the slot)

# ---------------------------------------------------------------- bridge fin and groove
BRIDGE_W = 44.0          # along y; its two ends rest on the board beyond the slot (the stop)
GROOVE_W = 34.0          # groove floor: both sides of the band (to post A or B, a band up to 8 mm wide lying flat): -14.8..16.3 at worst
GROOVE_D = 1.5           # groove depth (45 deg flared walls)
RIDGE_FLAT = 0.8         # flat top of the ridge along x (the band's contact; sets the plucked length within +-0.4)
RIDGE_DROP = 1.2         # ridge chamfer: 1.4 mm in over 1.2 mm down -> 41 deg from vertical when printed lying flat
TOP_CORNER_CH = 1.0      # soft outer top corners of the fin

# ---------------------------------------------------------------- marks (geometry, cut)
MARK_DEPTH = 0.6
NUM_H = 5.0              # numbers 0, 30, 60, 90 and letter B on the child's side; letter A beside post A
NUM_Y = -25.0
LETTER_A_Y = 22.0
BRIDGE_LETTER_H = 5.0
BRIDGE_LETTER_Z = 8.0

# ---------------------------------------------------------------- outside sources: none (redesign from concept)


def rib(x, y, deg, size):
    """root rib on the front of a post: in its own frame s runs from the post axis towards the pull (the bridge)."""
    w, l, h = size
    r = POST_D / 2
    prof = [(0, 0), (r + l, 0), (r, h), (0, h)]          # (s, z); the part inside the neck merges with it
    # Plane.XZ: local x -> +X, local y -> +Z; extruded both ways across (y): w wide
    rb = extrude(Plane.XZ * Polygon(*prof, align=None), w / 2, both=True)
    return Pos(x, y, 0) * Rot(0, 0, deg) * rb


def post(x, y, deg=None, size=None):
    neck = Pos(x, y, NECK_H / 2) * Cylinder(POST_D / 2, NECK_H)
    lip = Pos(x, y, NECK_H + CAP_UNDER_H / 2) * Cone(POST_D / 2, CAP_D / 2, CAP_UNDER_H)
    top = Pos(x, y, NECK_H + CAP_UNDER_H + CAP_TOP_T / 2) * Cylinder(CAP_D / 2, CAP_TOP_T)
    p = neck + lip + top
    zt = NECK_H + CAP_UNDER_H + CAP_TOP_T
    e = [ed for ed in p.edges() if abs(ed.center().Z - zt) < 1e-3]
    p = chamfer(e, CAP_EDGE_CH)
    if deg is not None:
        p += rib(x, y, deg, size)
    return p


def _cut_text(s, h, x, y, z_face, depth):
    sk = stroke_text(s, height=h)
    return Pos(x, y, z_face - depth) * extrude(sk, depth + 0.01)


def board():
    L = BOARD_X1 - BOARD_X0
    b = Pos((BOARD_X0 + BOARD_X1) / 2, 0, -BOARD_T / 2) * Box(L, BOARD_W, BOARD_T)
    for xs in SLOTS.values():
        b -= Pos(xs, 0, -BOARD_T / 2) * Box(SLOT_W, SLOT_L, BOARD_T + 2 * THRU)
    # chamfers: outer bed-face edges, every slot edge (top: lead-in; bottom: first layer)
    edges = []
    for ed in b.edges():
        c = ed.center()
        if abs(c.Z + BOARD_T) < 1e-3 or abs(c.Z) < 1e-3:
            in_slot = any(abs(c.X - xs) <= SLOT_W / 2 + 1e-3 and abs(c.Y) <= SLOT_L / 2 + 1e-3 for xs in SLOTS.values())
            on_outer_bottom = abs(c.Z + BOARD_T) < 1e-3 and not in_slot
            if in_slot or on_outer_bottom:
                edges.append(ed)
    b = chamfer(edges, EDGE_CH)
    for k in POST_X:
        b += post(POST_X[k], POST_Y[k], RIB_DIR[k], RIB[k])
    for s, xs in list(SLOTS.items()) + [("0", 0.0)]:
        b -= _cut_text(s, NUM_H, xs, NUM_Y, 0.0, MARK_DEPTH)
    b -= _cut_text("A", NUM_H, POST_X["A"], LETTER_A_Y, 0.0, MARK_DEPTH)
    b -= _cut_text("B", NUM_H, POST_X["B"], NUM_Y, 0.0, MARK_DEPTH)
    return b


def bridge(foot_t=BRIDGE_T, letter="M"):
    """bridge in board coordinates, standing in a slot at x = 0: ridge (top edge) on x = 0, fin from z = 0 up,
    foot below z = 0. The foot is flush with the -x face (the face on the bed); a thinner foot loses only +x material."""
    top = CREST + GROOVE_D
    g, f = GROOVE_W / 2, GROOVE_D
    w = BRIDGE_W / 2
    c = TOP_CORNER_CH
    prof = [(-w, 0), (w, 0), (w, top - c), (w - c, top), (g + f, top), (g, CREST), (-g, CREST), (-g - f, top),
            (-w + c, top), (-w, top - c)]
    fin = extrude(Plane.YZ * Polygon(*prof, align=None), BRIDGE_T / 2, both=True)
    fl, fc = FOOT_L / 2, FOOT_CH
    fprof = [(-fl, 0.01), (-fl, -FOOT_D + fc), (-fl + fc, -FOOT_D), (fl - fc, -FOOT_D), (fl, -FOOT_D + fc), (fl, 0.01)]
    foot = Pos(-BRIDGE_T / 2 + foot_t / 2, 0, 0) * extrude(Plane.YZ * Polygon(*fprof, align=None), foot_t / 2, both=True)
    br = fin + foot
    # lead-in chamfers on the foot's two long bottom edges (along y)
    e = [ed for ed in br.edges() if abs(ed.center().Z + FOOT_D) < 1e-3 and ed.length > FOOT_L - 2 * FOOT_CH - 0.1]
    br = chamfer(e, FOOT_CH)
    # ridge: chamfer both x sides of the groove floor down to a RIDGE_FLAT top
    for s in (1, -1):
        a = (s * RIDGE_FLAT / 2, CREST + 0.01)
        tri = [(s * RIDGE_FLAT / 2, CREST), (s * (BRIDGE_T / 2 + 0.01), CREST - RIDGE_DROP), (s * (BRIDGE_T / 2 + 0.01), CREST + 0.01), a]
        # Plane.XZ: local x -> +X, local y -> +Z, normal -Y
        wedge = extrude(Plane.XZ * Polygon(*tri, align=None), GROOVE_W / 2, both=True)
        br -= wedge
    # size letter on the +x face (the face up when printed)
    sk = stroke_text(letter, height=BRIDGE_LETTER_H)
    cut = Pos(BRIDGE_T / 2 - MARK_DEPTH, 0, BRIDGE_LETTER_Z) * Rot(0, 90, 0) * Rot(0, 0, 90) * extrude(sk, MARK_DEPTH + 0.01)
    br -= cut
    return br


def to_print(name, shape):
    if name == "board":
        return Pos(0, 0, BOARD_T) * shape
    if name.startswith("bridge"):        # lying on its -x face (foot flush with it), letter up
        s = Rot(0, -90, 0) * shape
        bb = s.bounding_box()
        return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * s
    raise KeyError(name)


PRINT_FACE = {"board": "bottom face on the bed, posts and cut numbers up",
              "bridge": "lying flat on its unmarked big face (the foot is flush with it), letter M up",
              "bridge_S": "lying flat on its unmarked big face, letter S up"}


def build():
    return {"board": board(), "bridge": bridge(BRIDGE_T, "M"), "bridge_S": bridge(BRIDGE_T - FOOT_S_DELTA, "S")}


def assembly_checks():
    import ac_2_checks
    return ac_2_checks.assembly_checks(build())


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    import ac_2_checks
    parts = build()
    res = ac_2_checks.assembly_checks(parts)
    for n, s in parts.items():
        export_part(to_print(n, s), OUT, n)
    ac_2_checks.write_outputs(parts, res)
    print("assembly_checks: all passed")
