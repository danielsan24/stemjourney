#!/usr/bin/env python3
"""LO+5 Push-Stick Logic Gates: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). OR and AND are public ideas; no outside geometry and no outside number
was used. No part of another station is used.
Run:  .venv/bin/python experiments/LO+5/cad/lo_plus_5.py

Five files, six parts, all printed as they stand here, no supports:
  tray    x1: lies flat on the table; two grooves for the sticks, an open yard, a channel for the slide, the figures 0 and 1
  stick   x2: push sticks A and B; both are the same; drop into the grooves from above
  slide   x1: the window slide; its window stands over 0 or over 1
  u_piece x1: middle piece 1; its long arms keep it straight (OR)
  bar     x1: middle piece 2; its peg turns in the slot of the tray, so it can lean (AND)

The sizes of the mechanism (PUSH, GAP, SHOW, ARM_X, NOSE_R, TIP_R, BAR_T, BAR_HALF, U_DEEP, U_FREE) live in ../model.py.
World (use) frame, for figures = the tray's own frame: x to the right, y away from the reader (the way of the push), z up, table z = 0,
centre line x = 0, front of the stick grooves y = 0. machine(P, piece, a, b) gives the posed parts with stick A (left) and stick B
(right) pushed in by a and b mm. The bar is printed upside down (peg up) and used peg down.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Polygon, Pos, Rectangle, Rot, SlotCenterToCenter, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import model as M  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
BOT = (Align.CENTER, Align.CENTER, Align.MIN)
MACHINE_VAR = 0.15                 # printer variation on every fit
EF = 0.4                           # bevel on bed-face edges
# ---------------- tray ----------------
FLOOR = 2.4
WALL = 3.0                         # side walls and far wall
YARD_HALF = M.BAR_HALF + 2.0       # half the inside width: 38
HALF_W = YARD_HALF + WALL          # 41
GUIDE_L = 26.0                     # length of a stick groove
WALL_H = 7.0                       # walls and groove blocks above the floor
STICK_FREE = 0.40                  # free sliding fit, stick in its groove
SLIDE_FREE = 0.40                  # free sliding fit, slide in its channel
LEAD = 0.8                         # bevel at groove mouths and arm tips
RAIL_W, RAIL_H = 3.0, 5.0          # rails of the slide's channel
MARK_DEEP, LETTER_H, FIGURE_H = 0.8, 7.0, 6.5
# ---------------- stick ----------------
SHANK_W, STICK_H = 10.0, 8.0
SHOULDER_W, SHOULDER_T = 16.0, 4.0 # wider than the groove: home stop
SHOULDER_EDGE = 1.6                # the shoulder falls back beside the nose: the leaning bar clears it
HEAD_W, HEAD_T, HEAD_H = 14.0, 8.0, 12.0   # wider than the groove: stop of the push; the finger pushes here
NOSE_L = 3.0                       # nose in front of the shoulder
# ---------------- bar and U-piece ----------------
PIECE_H = 8.0
PAD_L, PAD_T = 14.0, 0.6           # low pad under the bar's middle: the bar rubs there, not at its ends
PEG_D, PEG_FREE = 6.0, 0.40        # peg in the slot: free fit
PEG_TIP = 0.6                      # bevel on the peg's tip: lead-in
PEG_UP = 0.4                       # peg ends this far above the table
U_ARM = 6.0
U_HALF = YARD_HALF - M.U_FREE / 2
# ---------------- window slide ----------------
SLIDE_W, SLIDE_T, SLIDE_L = 22.0, 4.0, 28.0
TONGUE_W, THROAT_FREE = 10.0, 0.60 # tongue through the throat between the lips
WIN_W, WIN_L = 10.0, 8.0
LIP_T = 3.0
# ---------------- lengths along the push, tray frame ----------------
Y_FRONT = -(M.PUSH + HEAD_T + 2.0)                 # near edge of the tray: 2 mm before a stick's head when it is home
Y_NOSE = GUIDE_L + SHOULDER_T + NOSE_L             # nose tips, sticks home: 33
Y_TIP = Y_NOSE + M.BAR_T + M.GAP                   # tip of the slide, home: 57
Y_LIP = Y_NOSE + M.BAR_T + M.PUSH + 2.0            # lips: 69, 2 mm beyond the middle piece at a full push
Y_SLIDE = Y_LIP + LIP_T                            # slide's shoulders on the lips: 72
Y_WALL = Y_SLIDE + SLIDE_L + M.SHOW_MAX            # far stop of the slide: 111
Y_FAR = Y_WALL + WALL
Y_WIN = Y_SLIDE + SLIDE_L / 2                      # middle of the window, slide home
SLOT_Y0, SLOT_Y1 = Y_NOSE + M.BAR_T / 2, Y_TIP + M.SHOW_MAX - M.BAR_T / 2     # peg centre: home, farthest


def ground(p, amount=EF):
    return chamfer(p.faces().sort_by(Axis.Z)[0].edges(), amount)


def block(x0, x1, y0, y1, h, z=0.0):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z) * Box(x1 - x0, y1 - y0, h, align=BOT)


def tray():
    t = ground(block(-HALF_W, HALF_W, Y_FRONT, Y_FAR, FLOOR))
    for s in (-1, 1):
        a, b = sorted((s * YARD_HALF, s * HALF_W))
        t += block(a, b, 0, Y_FAR, WALL_H, FLOOR)
    t += block(-HALF_W, HALF_W, Y_WALL, Y_FAR, WALL_H, FLOOR)
    g = block(-HALF_W, HALF_W, 0, GUIDE_L, WALL_H, FLOOR)
    w = SHANK_W + STICK_FREE
    for s in (-1, 1):                                                 # the two grooves, with wider mouths
        g -= Pos(s * M.ARM_X, 0) * block(-w / 2, w / 2, -1, GUIDE_L + 1, WALL_H + 1, FLOOR)
        for y, d in ((0, 1), (GUIDE_L, -1)):
            pts = [(-w / 2 - LEAD, y - d * 0.01), (w / 2 + LEAD, y - d * 0.01), (w / 2, y + d * LEAD), (-w / 2, y + d * LEAD)]
            g -= Pos(s * M.ARM_X, 0, FLOOR) * extrude(Polygon(*(pts if d > 0 else pts[::-1]), align=None), amount=WALL_H + 1)
    t += g
    c = (SLIDE_W + SLIDE_FREE) / 2                                    # channel of the slide
    q = (TONGUE_W + THROAT_FREE) / 2
    for s in (-1, 1):
        a, b = sorted((s * c, s * (c + RAIL_W)))
        t += block(a, b, Y_LIP, Y_WALL, RAIL_H, FLOOR)
        a, b = sorted((s * q, s * (c + RAIL_W)))
        t += block(a, b, Y_LIP, Y_SLIDE, RAIL_H, FLOOR)
    cut = SlotCenterToCenter(SLOT_Y1 - SLOT_Y0 + 1.0, PEG_D + PEG_FREE)
    t -= Pos(0, (SLOT_Y0 + SLOT_Y1) / 2, 0) * Rot(0, 0, 90) * extrude(cut, amount=FLOOR)
    for x0, x1, y0, y1 in windows():                                  # openings that save plastic, bevelled on top: nothing catches
        t -= block(x0, x1, y0, y1, FLOOR)
        e = Pos((x0 + x1) / 2, (y0 + y1) / 2, FLOOR)
        t -= extrude(e * Rectangle(x1 - x0 + 2 * EF, y1 - y0 + 2 * EF), amount=-EF, taper=45)
    for s, n in ((-1, "A"), (1, "B")):
        t -= Pos(s * M.ARM_X * 0.5, GUIDE_L / 2, FLOOR + WALL_H - MARK_DEEP) * extrude(stroke_text(n, height=LETTER_H), amount=MARK_DEEP + 1)
    for n, y in (("0", Y_WIN), ("1", Y_WIN + M.SHOW)):
        t -= Pos(0, y, FLOOR - MARK_DEEP) * extrude(stroke_text(n, height=FIGURE_H, bold=True), amount=MARK_DEEP + 1)
    return t


def windows():
    """(x0, x1, y0, y1) of the openings in the floor"""
    c = (SLIDE_W + SLIDE_FREE) / 2 + RAIL_W + 1.5
    out = [(-M.ARM_X + 9.0, M.ARM_X - 9.0, Y_FRONT + 9.0, -5.0)]
    for s in (-1, 1):
        a, b = sorted((s * c, s * (YARD_HALF - U_ARM - 2.0)))
        out.append((a, b, Y_NOSE + 12, Y_WALL - 4))
    return out


def outline(right):
    """a face, mirrored at the centre line, from the corners of its right side, listed from near to far"""
    return Polygon(*right, *[(-x, y) for x, y in reversed(right) if x > 1e-9], align=None)


def tip(r, y):
    """right half of a round tip of radius r whose foremost point is at y"""
    return [(r * math.cos(math.radians(t)), y - r + r * math.sin(math.radians(t))) for t in range(0, 91, 10)]


def stick():
    """printed and used flat; own frame: y = 0 at the shoulder's back, nose towards +y"""
    y = -(GUIDE_L + M.PUSH)
    w, h, e = SHANK_W / 2, HEAD_W / 2, SHOULDER_W / 2
    f = outline([(h, y - HEAD_T), (h, y), (w, y), (w, 0), (e, 0), (e, SHOULDER_EDGE), (M.NOSE_R, SHOULDER_T)] + tip(M.NOSE_R, SHOULDER_T + NOSE_L)[:-1] + [(0.0, SHOULDER_T + NOSE_L)])
    p = ground(extrude(f, amount=STICK_H))
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), EF)
    head = block(-h, h, y - HEAD_T, y, HEAD_H - STICK_H / 2, STICK_H / 2)
    return p + chamfer(head.faces().sort_by(Axis.Z)[-1].edges(), 1.0)


def u_piece():
    """own frame: back edge y = 0, arms towards +y"""
    p = block(-U_HALF, U_HALF, 0, M.BAR_T, PIECE_H)
    for s in (-1, 1):
        a, b = sorted((s * U_HALF, s * (U_HALF - U_ARM)))
        p += block(a, b, 0, M.U_DEEP, PIECE_H)
    p = chamfer(p.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], LEAD)
    p = ground(p)
    return chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), EF)


def bar():
    """print frame: top on the bed, peg up; middle x = y = 0"""
    p = ground(block(-M.BAR_HALF, M.BAR_HALF, -M.BAR_T / 2, M.BAR_T / 2, PIECE_H - PAD_T))
    p += block(-PAD_L / 2, PAD_L / 2, -M.BAR_T / 2, M.BAR_T / 2, PAD_T, PIECE_H - PAD_T)
    peg = Cylinder(PEG_D / 2, FLOOR - PEG_UP, align=BOT)
    peg = chamfer(peg.edges().sort_by(Axis.Z)[-1:], PEG_TIP)
    return p + Pos(0, 0, PIECE_H) * peg


def slide():
    """own frame: shoulders (they rest on the lips) y = 0, tongue towards -y"""
    n, w, c = Y_SLIDE - Y_TIP, TONGUE_W / 2, SLIDE_W / 2
    near = [(0.0, -n)] + [(x, -n - y) for x, y in reversed(tip(M.TIP_R, 0)[:-1])]
    p = extrude(outline(near + [(w, -n + 7), (w, 0), (c, 0), (c, SLIDE_L)]), amount=SLIDE_T)
    p -= block(-WIN_W / 2, WIN_W / 2, SLIDE_L / 2 - WIN_L / 2, SLIDE_L / 2 + WIN_L / 2, SLIDE_T)
    p = ground(p)
    return chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), EF)


# ================================================================ use poses
def bar_pose(a, b):
    """(lean in degrees, y of the bar's middle): its back rests on both round noses, its middle stays on the centre line"""
    t = math.atan2(b - a, 2 * M.ARM_X)
    ca, cb = Y_NOSE - M.NOSE_R + a, Y_NOSE - M.NOSE_R + b
    return math.degrees(t), (ca + cb) / 2 + (M.NOSE_R + M.BAR_T / 2) / math.cos(t)


def slide_way(piece, a, b):
    if piece == "bar":
        t, y = bar_pose(a, b)
        front = y + M.BAR_T / 2 / math.cos(math.radians(t))
        k = M.TIP_R * (1 / math.cos(math.radians(t)) - 1)             # a leaning bar meets the round tip beside its middle
        return max(0.0, front + k - Y_TIP)
    front = Y_NOSE + M.BAR_T + max(a, b) if piece else 0
    return max(0.0, front - Y_TIP)


def machine(P, piece="u_piece", a=0.0, b=0.0, way=None):
    """{name: posed part}; piece: "u_piece", "bar" or None"""
    w = slide_way(piece, a, b) if way is None else way
    out = {"tray": P["tray"], "stick_a": Pos(-M.ARM_X, GUIDE_L + a, FLOOR) * P["stick"], "stick_b": Pos(M.ARM_X, GUIDE_L + b, FLOOR) * P["stick"],
           "slide": Pos(0, Y_SLIDE + w, FLOOR) * P["slide"]}
    if piece == "u_piece":
        out["u_piece"] = Pos(0, Y_NOSE + max(a, b), FLOOR) * P["u_piece"]
    if piece == "bar":
        t, y = bar_pose(a, b)
        out["bar"] = Pos(0, y, FLOOR + PIECE_H) * Rot(0, 0, t) * Rot(0, 180, 0) * P["bar"]
    return out


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(q.volume for q in r) if isinstance(r, (list, tuple)) else r.volume


STATES = {"none": (0.0, 0.0), "A": (M.PUSH, 0.0), "B": (0.0, M.PUSH), "both": (M.PUSH, M.PUSH)}


def assembly_checks(P):
    out = {}
    T = P["tray"]
    # 1 fits, at nominal and with 0.15 mm of printer variation
    fits = {"stick in its groove": STICK_FREE, "slide in its channel": SLIDE_FREE, "peg of the bar in the slot": PEG_FREE, "U-piece between the side walls": M.U_FREE}
    for n, f in fits.items():
        assert 0.35 <= f <= 0.50, f"{n}: free class"
        assert f - MACHINE_VAR >= 0.2, f"{n}: still free when tight"
        out[f"play, {n} (tight, nominal, loose) mm"] = [round(f + v, 2) for v in (-MACHINE_VAR, 0, MACHINE_VAR)]
    # 2 on the solids
    assert all(len(q.solids()) == 1 for q in P.values()), "one body each"
    for s in (-1, 1):
        for y in (1, GUIDE_L / 2, GUIDE_L - 1):
            assert not T.is_inside((s * M.ARM_X, y, FLOOR + 1)) and T.is_inside((s * M.ARM_X, y, FLOOR / 2)), "groove open above, floor below"
            assert T.is_inside((s * (M.ARM_X - SHANK_W / 2 - 2), y, FLOOR + 2)) and T.is_inside((s * (M.ARM_X + SHANK_W / 2 + 2), y, FLOOR + 2))
    for y in (SLOT_Y0, SLOT_Y1):
        assert not T.is_inside((0, y, FLOOR / 2)), "slot is open"
    assert T.is_inside((0, SLOT_Y1 + PEG_D / 2 + 2.0, FLOOR / 2)) and T.is_inside((PEG_D / 2 + 2, SLOT_Y0, FLOOR / 2))
    assert SHOULDER_W - SHANK_W - STICK_FREE >= 4 and HEAD_W - SHANK_W - STICK_FREE - 2 * LEAD >= 1.6, "shoulder and head cannot enter the groove"
    for k, q in P.items():
        s = q.bounding_box().size
        assert 30 < max(s.X, s.Y, s.Z) < 170, f"{k}: no small part; fits every bed"
    # 3 no two parts meet in any state, nor on the way
    worst = 0.0
    for piece in ("u_piece", "bar"):
        for a in (0, 7, 14, 21, M.PUSH):
            for b in (0, 7, 14, 21, M.PUSH):
                m = machine(P, piece, a, b)
                ks = sorted(m)
                for i, x in enumerate(ks):
                    assert m[x].bounding_box().min.Z > -1e-6, "nothing under the table"
                    for y in ks[i + 1:]:
                        v = vol(m[x], m[y])
                        assert v < 1.0, f"{piece} {a}/{b}: {x} and {y} meet, {v:.1f} mm3"
                        worst = max(worst, v)
    out["largest overlap of two parts in any state mm3"] = round(worst, 3)
    # stops: a stick's shoulder is on the wall when home, its head on the wall when in; the slide's stops
    for d, n in ((-0.5, "home"), (M.PUSH + 0.5, "in")):
        assert vol(T, Pos(M.ARM_X, GUIDE_L + d, FLOOR) * P["stick"]) > 1, f"stick stops: {n}"
    for d in (-0.5, M.SHOW_MAX + 0.5):
        assert vol(T, Pos(0, Y_SLIDE + d, FLOOR) * P["slide"]) > 1, "slide stops"
    # 4 what the window shows: computed from the poses, and proved on the solids by pushing the slide 0.3 mm less
    way = {}
    for piece in ("u_piece", "bar"):
        for n, (a, b) in STATES.items():
            w = slide_way(piece, a, b)
            way[f"{piece} {n}"] = round(w, 2)
            if w > 0.3:
                m = machine(P, piece, a, b, way=w - 0.3)
                assert vol(m[piece], m["slide"]) > 0.5, "it is the middle piece that pushes the slide"
    want = {"u_piece none": 0, "u_piece A": 1, "u_piece B": 1, "u_piece both": 1, "bar none": 0, "bar A": 0, "bar B": 0, "bar both": 1}
    for k, v in want.items():
        assert abs(way[k] - v * M.SHOW) < 0.01, f"{k}: {way[k]}"
    out["way of the slide mm"] = way
    t, y = bar_pose(M.PUSH, 0)
    front = y + M.BAR_T / 2 / math.cos(math.radians(t))
    out["bar with one stick in: lean deg, gap left to the slide mm"] = [round(abs(t), 1), round(Y_TIP - front - M.TIP_R * (1 / math.cos(math.radians(t)) - 1), 2)]
    assert out["bar with one stick in: lean deg, gap left to the slide mm"][1] >= 2.0
    # the bar's ends still reach over both noses when it leans; it clears the side walls
    c, s = math.cos(math.radians(t)), math.sin(math.radians(abs(t)))
    out["leaning bar reaches past the nose's touching point mm"] = round(M.BAR_HALF * c - M.ARM_X - M.NOSE_R * s - PEG_FREE / 2, 2)
    assert out["leaning bar reaches past the nose's touching point mm"] >= 1.5
    assert math.hypot(M.BAR_HALF, M.BAR_T / 2) + PEG_FREE / 2 + MACHINE_VAR < YARD_HALF - 0.5, "the bar can turn without the walls"
    # figures: the window shows one figure at a time
    seen = lambda way_: (Y_WIN + way_ - WIN_L / 2, Y_WIN + way_ + WIN_L / 2)
    a0, b0 = seen(0)
    a1, b1 = seen(M.SHOW)
    assert a0 < Y_WIN - FIGURE_H / 2 and b0 > Y_WIN + FIGURE_H / 2 and b0 < Y_WIN + M.SHOW - FIGURE_H / 2, "0 alone"
    assert a1 < Y_WIN + M.SHOW - FIGURE_H / 2 and b1 > Y_WIN + M.SHOW + FIGURE_H / 2 and a1 > Y_WIN + FIGURE_H / 2, "1 alone"
    a2, b2 = seen(M.SHOW_MAX)
    assert a2 < Y_WIN + M.SHOW - FIGURE_H / 2 + 0.3, "1 is whole at the slide's far stop"
    assert Y_SLIDE + SLIDE_L > Y_WIN + M.SHOW + FIGURE_H / 2 and Y_SLIDE + M.SHOW < Y_WIN - FIGURE_H / 2, "the other figure is wholly under the slide"
    # U-piece turned round does not go in
    assert vol(Pos(-M.ARM_X, GUIDE_L, FLOOR) * P["stick"], Pos(0, Y_NOSE + M.BAR_T, FLOOR) * Rot(0, 0, 180) * P["u_piece"]) > 5, "arms towards the sticks: it does not go in"
    # 5 a stick stays level: its centre of mass is over the tray's floor all the way
    com = P["stick"].center().Y + GUIDE_L
    out["stick, centre of mass from the near edge, home / in mm"] = [round(com - Y_FRONT, 1), round(com + M.PUSH - Y_FRONT, 1)]
    # 6 masses used by the model
    g = lambda q: q.volume / 1000 * 1.24
    out["solid grams"] = {k: round(g(q), 1) for k, q in P.items()}
    for k, v in M.MASS.items():
        assert abs(v / g(P[k]) - 1) < 0.4, f"model mass of {k}: {v} against {g(P[k]):.1f} g solid"
    # 7 strength (abuse): 50 N on the bar's end against a stuck middle; 30 N sideways on the peg
    out["bar bending, 50 N at a nose MPa"] = round(6 * 50 * M.ARM_X / (PIECE_H * M.BAR_T ** 2), 1)
    out["peg bending, 30 N MPa"] = round(30 * FLOOR / 2 / (math.pi * PEG_D ** 3 / 32), 1)
    assert out["bar bending, 50 N at a nose MPa"] < 35 and out["peg bending, 30 N MPa"] < 12
    # 8 raised loads: none
    out["raised loads"] = "none: everything lies on the tray, the tray lies on the table"
    return out


def features(P):
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    top = FLOOR + WALL_H
    for s, n in ((-1, "A"), (1, "B")):
        add("tray", f"letter {n}", (s * M.ARM_X * 0.5, GUIDE_L / 2, top), "top")
        add("tray", f"groove {n}", (s * M.ARM_X, GUIDE_L / 2, FLOOR), "groove floor")
        add("tray", f"side wall, {'left' if s < 0 else 'right'}", (s * (YARD_HALF + WALL / 2), (GUIDE_L + Y_FAR) / 2, top), "top")
        add("tray", f"stop of the push, {n}", (s * M.ARM_X, 0, FLOOR + 4), "near face of the groove block")
        add("tray", f"lip that stops the slide, {'left' if s < 0 else 'right'}", (s * 10, Y_LIP + LIP_T / 2, FLOOR + RAIL_H), "top")
    add("tray", "figure 0", (0, Y_WIN, FLOOR), "floor of the channel")
    add("tray", "figure 1", (0, Y_WIN + M.SHOW, FLOOR), "floor of the channel")
    add("tray", "slot for the bar's peg", (0, SLOT_Y0, FLOOR), "floor")
    add("tray", "near edge, stays on the table when the tray is tipped", (0, Y_FRONT, 0), "bottom edge")
    add("tray", "far edge, lifted when the tray is tipped", (0, Y_FAR, 0), "bottom edge")
    add("tray", "yard for the middle piece", (0, Y_NOSE + M.BAR_T + M.GAP / 2, FLOOR), "floor")
    L = GUIDE_L + M.PUSH
    add("stick", "head, push here", (0, -L - HEAD_T, HEAD_H / 2), "end")
    add("stick", "shoulder", (SHOULDER_W / 2, SHOULDER_T / 2, STICK_H), "top")
    add("stick", "nose", (0, SHOULDER_T + NOSE_L, STICK_H / 2), "end")
    add("slide", "window", (0, SLIDE_L / 2, SLIDE_T), "top")
    add("slide", "tongue", (0, -(Y_SLIDE - Y_TIP), SLIDE_T / 2), "end")
    add("u_piece", "back, the sticks push here", (0, 0, PIECE_H / 2), "side")
    add("u_piece", "middle of the front, it pushes the slide", (0, M.BAR_T, PIECE_H / 2), "side")
    for s, n in ((-1, "left"), (1, "right")):
        add("u_piece", f"arm, {n}", (s * (U_HALF - U_ARM / 2), M.U_DEEP * 0.7, PIECE_H), "top")
        add("bar", f"end, {n} when in use", (-s * M.BAR_HALF, 0, 0), "print frame; top in use")
    add("bar", "peg", (0, 0, PIECE_H + FLOOR - PEG_UP), "print frame; underneath in use")
    for k, (a, b) in STATES.items():
        t, y = bar_pose(a, b)
        add("assembly", f"bar, sticks in: {k}: its middle (lean {t:.1f} deg)", (0, y, FLOOR + PIECE_H), "top")
        add("assembly", f"U-piece, sticks in: {k}: its middle", (0, Y_NOSE + M.BAR_T / 2 + max(a, b), FLOOR + PIECE_H), "top")
    add("assembly", "eye: above the near edge of the tray, 35 cm over the table", (0, Y_FRONT, 350), "world")
    return F


def oracle(res):
    p = EX.nominal_params(M)
    s = M.shares(p, 20261230)
    t, _ = bar_pose(M.PUSH, 0)
    e = (Y_FRONT, 350.0)                                          # sight line over the window's far and near rims onto the figure
    yaw = {}
    for n, w in (("0", 0.0), ("1", M.SHOW)):
        lo, hi = Y_WIN + w - WIN_L / 2, Y_WIN + w + WIN_L / 2
        z = FLOOR + SLIDE_T
        near = lo + (lo - e[0]) * SLIDE_T / (e[1] - z)            # hidden behind the near rim
        yaw[n] = round(min(near - lo, 9), 1)
        assert near < Y_WIN + w - FIGURE_H / 2 + 1.2, "the figure is seen from where the child sits"
    return {"push_mm": M.PUSH, "gap_mm": M.GAP, "slide_cm": round(M.SHOW / 10), "slide_mm": M.SHOW, "middle_one_stick_mm": round(M.PUSH / 2),
            "middle_u_mm": M.PUSH, "tries_per_piece": len(STATES), "tip_degrees": 45, "tip_height_cm": round((Y_FAR - Y_FRONT) * math.sin(math.radians(45)) / 10),
            "table_u_piece": {"none": 0, "A": 1, "B": 1, "both": 1}, "table_bar": {"none": 0, "A": 0, "B": 0, "both": 1},
            "way_of_the_slide_mm": res["way of the slide mm"], "bar_lean_deg": round(abs(t), 1), "homes_percent": s,
            "eye_position": f"above the near edge of the tray, 35 cm over the table (named point in features.json); the slide's near rim hides {yaw['0']} mm (0) and {yaw['1']} mm (1) of the floor in the window",
            "sequence": ["U-piece: 0, 1, 1, 1", "tray tipped after every try", "bar: 0, 0, 0, 1"],
            "_note": "model estimates (experiments/LO+5/model.py), not bench-tested"}


NAMES = {"tray": ("tray", 1), "stick": ("push stick", 2), "slide": ("window slide", 1), "u_piece": ("U-piece", 1), "bar": ("bar", 1)}
MARKS = {"tray": ["A and B beside the two grooves", "0 and 1 in the floor of the slide's channel"], "stick": ["no letters"], "slide": ["no letters; a window"],
         "u_piece": ["no letters"], "bar": ["no letters; a peg"]}
FACE = {"tray": "its underside, grooves up", "stick": "its flat side", "slide": "its flat side", "u_piece": "its flat side", "bar": "its top, peg up"}
WALLS = {"tray": FLOOR, "stick": 2 * M.NOSE_R, "slide": SLIDE_T, "u_piece": M.BAR_T, "bar": M.BAR_T}
ROLE = {"tray": "frame", "stick": "moving", "slide": "moving", "u_piece": "moving", "bar": "moving"}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, q in P.items():
        s = q.bounding_box().size
        pj.append({"id": k, "name": NAMES[k][0], "qty": NAMES[k][1], "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": ROLE[k], "load_path": k != "tray", "small": False, "marks": MARKS[k], "print_face": FACE[k]})
    dump(pj, "parts.json"); dump(features(P), "features.json"); dump(oracle(res), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"tray": ["tray (two grooves, a yard, a channel with 0 and 1)", "1", "underside down, grooves up"],
          "stick": ["push stick (both are the same)", "2", "flat, head up"],
          "slide": ["window slide", "1", "flat"],
          "u_piece": ["U-piece (middle piece 1)", "1", "flat"],
          "bar": ["bar (middle piece 2)", "1", "top down, peg up"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"tray": tray(), "stick": stick(), "slide": slide(), "u_piece": u_piece(), "bar": bar()}
    for n_, p_ in parts.items():
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
