#!/usr/bin/env python3
"""CH-2 Hidden Colours in Ink: trough, two uprights with a mm scale, top bar, five strip clips. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-276, RSC "Kitchen roll
chromatography", Texas A&M PEER paper chromatography handout, read for understanding only): no geometry, text or
images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/CH-2/cad/ch_2.py

Use frame (assembly): z up from the table (trough bottom on the table at z = 0); x along the trough (clip places 1-5
from left to right as the child sees them); y from front (child, -y) to back (+y).
- trough: open box 150 x 32 x 18, 1.2 mm walls and floor; a 45-degree fill-line rib inside both long walls with its
  flat top at 12 mm of water; flat floor from end to end (the two end feet, 110 mm across, stand only outside the basin); two blind sockets in lugs on the outside of the back wall
  (outside the water); the not-for-food symbol (10.8 mm) in the top of the left foot.
- upright (x2, identical): 14 x 3 mm flat bar, front face carries a mm scale 0-100 (ticks from both edges, numbers
  every 10 in the middle, 0 level with the strip start line); bottom end stands in a trough socket, top tenon goes
  through the top bar.
- top bar: 160 x 10 x 3 flat bar with two tenon slots and the clip place numbers 1-5 cut in its top face.
- clip (x5): an "E" profile 12 mm wide. Two jaws (0.5 mm gap, 2.3 mm wide mouth, first-layer
  chamfer so the gap cannot close on the bed) hold the top 10 mm of a paper strip; above them two
  notches 5.0 mm apart take the top bar from the front (push the clip backwards onto the bar; a 0.6 mm lip snaps over
  the bar's back edge). Bar in the notch nearer the jaws = normal (strip end 5 mm under the fill line). Bar in the
  notch nearer the clip top (marked with a cut down-arrow) = the clip hangs 5 mm lower (the booklet's "lower notch").
Judgement call: the uprights have no lightening windows. A 14 mm upright needs both edges for the scale ticks and the
middle for the numbers (the "100" is 6.8 mm wide at 3 mm tall), so a window would cut the scale; the episode is light
tier without them (see print_notes.md).
Judgement call: the clips are 12 mm wide, not 22: the place numbers on the top bar must stay visible beside each clip
(16 mm free between clips); a 12 mm jaw holds the middle of a 20 mm strip.
"""
import json
import math
import os
import sys

from build123d import (scale, Align, Axis, Box, Plane, Polygon, Pos, Rot, Vector, chamfer, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "CH-1", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
from ch_1 import no_food_symbol  # noqa: E402  (the house not-for-food symbol, reused; 10.8 mm here)

# ---------------------------------------------------------------- household items (not printed)
STRIP_L = 120.0          # paper strip 20 x 120 mm (contract strip_size)
STRIP_W = 20.0
START_LINE = 15.0        # pencil start line above the strip's bottom end (contract start_line)
DOT_D = 3.0              # a small dot, mm across (contract dot)
PAPER_T = (0.3, 0.6)     # kitchen roll, one sheet, thin to thick two-ply, mm (household assumption; not measured)
# ---------------------------------------------------------------- trough
TR_L, TR_W, TR_H = 150.0, 32.0, 18.0
WALL = 1.2               # non-structural watertight wall (>= 1.2); 3 wall loops print it solid
FLOOR = 1.2              # 6 solid bottom layers
FILL_H = 12.0            # water depth at the fill line (contract fill_volume about 50 ml)
RIB = 1.0                # fill-line rib: flat top at the fill line, 45-degree underside, 1.0 mm out from the wall
FOOT_W, FOOT_L, FOOT_T = 110.0, 16.0, 3.0  # end feet (y across, x along, thick); bowl bottom >= 17 x 12 cm
FOOT_YC = 1.0            # feet centred on the centre of mass: 54 mm in front, 35 mm behind the back lug (K r2: tipping)
SYM_SCALE = 0.9          # house not-for-food symbol at 0.9 (10.8 mm) to fit the 12 mm foot strip
BED_CH = 0.4             # first-layer chamfer
# ---- sockets for the uprights (location fit +0.15..+0.25; adjustable: one turn of tape round a loose upright foot)
UP_W, UP_T = 14.0, 3.0   # upright section (x, y)
SOCK_CLEAR = 0.2         # location fit on each dimension
SOCK_X, SOCK_Y = UP_W + SOCK_CLEAR, UP_T + SOCK_CLEAR
SOCK_FLOOR = 4.0         # socket floor above the table (solid below)
LUG_WALL = 1.6           # load-bearing socket walls
LUG_X = SOCK_X + 2 * LUG_WALL
LUG_Y = SOCK_Y + LUG_WALL           # the socket's front wall is the trough's back wall (1.2, shared)
UP_XC = 70.0                         # upright centre, x: inner edge 63, 1 mm clear of the clip at place 5 (lug overhangs the trough end by 3.7 mm)
UP_Y0 = TR_W / 2 + SOCK_CLEAR / 2    # upright front face, y (centred in the socket)
# ---- not-for-food symbol: cut in the top of the left foot, in front of the trough (never in a watertight wall)
SYM_X = -(TR_L / 2 - FOOT_L / 2)
SYM_Y = (FOOT_YC - FOOT_W / 2 - TR_W / 2) / 2
MARK_D = 0.6             # cut depth of every mark
# ---------------------------------------------------------------- frame
BAR_W, BAR_T, BAR_L = 10.0, 3.0, 160.0   # bar ends 6.9 mm past the tenon slots
BAR_YC = UP_Y0 + UP_T / 2            # bar centred over the uprights
TEN_X = 6.0              # upright top tenon (x); full upright thickness in y
TEN_H = BAR_T            # flush with the bar top
SLOT_CLEAR = 0.2         # location fit, tenon in bar slot (adjustable: tape on the tenon)
SLOT_X, SLOT_Y = TEN_X + SLOT_CLEAR, UP_T + SLOT_CLEAR
PITCH = 28.0             # clip places 1-5, centre to centre (>= 28 for 20 mm strips)
PLACES = [(-2 + i) * PITCH for i in range(5)]
NUM_H = 4.0              # place numbers on the bar top
NUM_DX = 8.2             # number to the right of each clip place: clear of the 12 mm clip and of the right tenon slot
# ---- scale on the upright front face
TICK_W = 0.5             # tick width (1 mm pitch)
TICK_1, TICK_5, TICK_10 = 1.5, 2.5, 3.0   # tick lengths from each edge
SCALE_MAX = 100
SCALE_NUM_H = 3.0
# ---------------------------------------------------------------- clip (profile in y-z, 12 mm wide in x)
CLIP_W = 12.0
LEG_T = 2.0              # jaw legs (in-plane spring)
JAW_GAP = 0.5            # paper gap; takes thick two-ply roll 0.6 (legs spring); thinner paper: tape round the strip's top end
JAW_L = 10.0             # strip goes 10 mm into the jaws, up to the stop
JAW_FLARE = 0.9          # entry chamfer on both jaw tips: mouth 2.3 mm
CLIP_BED_CH = 0.4        # chamfer along the jaw slot and the notches on the bed side (first-layer squash cannot close the gap)
FING_T = 1.75            # fingers between notches
NOTCH_H = BAR_T + 0.25   # location fit on the 3 mm bar (+0.25)
NOTCH_STEP = NOTCH_H + FING_T        # 5.0 mm: the second notch hangs the clip 5 mm lower
BAR_CLEAR = 0.2          # spine back face to bar front edge
LIP_H = 0.6              # snap lip under each finger at the bar's back edge
LIP_W = 1.2
LIP_CLEAR = 0.25         # bar back edge to lip (free)
HANDLE_TOP = 32.0        # total clip height (thumb tab above the notches; >= 30 mm, no small part)
SPINE_T = 2 * LEG_T + JAW_GAP
CLIP_Y0 = BAR_YC - BAR_W / 2 - BAR_CLEAR - SPINE_T   # clip front face, y (use frame)
ARROW_H = 3.2
# ---------------------------------------------------------------- heights (use frame)
Z_FILL = FLOOR + FILL_H                       # 13.2
STRIP_DIP = 5.0                               # strip end under the fill line, normal notch
Z_STRIP_END = Z_FILL - STRIP_DIP              # 8.2
Z_START = Z_STRIP_END + START_LINE            # scale zero
N1_Z = JAW_L + FING_T                         # notch 1 bottom (clip frame)
Z_BAR_TOP = Z_STRIP_END + STRIP_L + (N1_Z + NOTCH_H - JAW_L)   # clip hangs on the finger above notch 1
Z_BAR_BOT = Z_BAR_TOP - BAR_T
UP_LEN = Z_BAR_BOT - SOCK_FLOOR               # shoulder length of the upright
UP_TOTAL = UP_LEN + TEN_H


def _try_chamfer(p, edges, d):
    try:
        return chamfer(edges, d)
    except Exception:
        return p


# ================================================================= parts
def _ribs(inner):
    out = None
    for s in (-1, 1):
        yw = s * (TR_W / 2 - WALL)
        d = Pos(0, yw, Z_FILL) * Rot(45, 0, 0) * Box(TR_L - 2 * WALL, RIB * math.sqrt(2), RIB * math.sqrt(2))
        d = d & inner & (Pos(0, 0, Z_FILL / 2) * Box(TR_L, TR_W, Z_FILL))
        out = d if out is None else out + d
    return out


def trough():
    t = Pos(0, 0, TR_H / 2) * Box(TR_L, TR_W, TR_H)
    t = t - Pos(0, 0, FLOOR + TR_H / 2) * Box(TR_L - 2 * WALL, TR_W - 2 * WALL, TR_H)
    # fill-line ribs: a diamond cut off above the fill line -> flat top at Z_FILL, 45-degree underside
    inner = Pos(0, 0, FLOOR + TR_H / 2) * Box(TR_L - 2 * WALL, TR_W - 2 * WALL, TR_H)
    t = t + _ribs(inner)
    for s in (-1, 1):   # feet
        t = t + Pos(s * (TR_L / 2 - FOOT_L / 2), FOOT_YC, FOOT_T / 2) * Box(FOOT_L, FOOT_W, FOOT_T)
        t = t + Pos(s * UP_XC, TR_W / 2 + LUG_Y / 2, TR_H / 2) * Box(LUG_X, LUG_Y, TR_H)
    t = t - (inner - _ribs(inner))      # the feet stand outside only: clear the basin again, so the floor is flat end to end
    t = _try_chamfer(t, t.edges().group_by(Axis.Z)[0], BED_CH)
    for s in (-1, 1):
        t = t - Pos(s * UP_XC, TR_W / 2 + SOCK_Y / 2, SOCK_FLOOR + TR_H / 2) * Box(SOCK_X, SOCK_Y, TR_H)
    sym = Pos(SYM_X, SYM_Y, FOOT_T) * scale(no_food_symbol(), SYM_SCALE)
    t = t - extrude(sym, MARK_D, both=True)
    return t


def upright_print():
    """print frame: X = width (use x), Y = length (use z, foot at Y = 0), Z = thickness (top face = front face)."""
    u = Pos(0, UP_LEN / 2, UP_T / 2) * Box(UP_W, UP_LEN, UP_T)
    u = u + Pos(0, UP_LEN + TEN_H / 2, UP_T / 2) * Box(TEN_X, TEN_H, UP_T)
    bed = u.edges().group_by(Axis.Z)[0]         # all bed edges, the long ones of foot and tenon too
    top_ends = [e for e in u.edges().group_by(Axis.Y)[0] + u.edges().group_by(Axis.Y)[-1] if e not in bed]
    u = chamfer(list(bed) + top_ends, BED_CH)
    y0 = Z_START - SOCK_FLOOR
    cuts = []
    for mm in range(SCALE_MAX + 1):
        ln = TICK_10 if mm % 10 == 0 else (TICK_5 if mm % 5 == 0 else TICK_1)
        for s in (-1, 1):
            cuts.append(Pos(s * (UP_W / 2 - ln / 2), y0 + mm, UP_T) * Box(ln + 0.02, TICK_W, 2 * MARK_D))
    for t in range(0, SCALE_MAX + 1, 10):
        sk = Pos(0, y0 + t) * stroke_text(str(t), height=SCALE_NUM_H)
        cuts.append(Pos(0, 0, UP_T) * extrude(sk, MARK_D, both=True))
    for c in cuts:
        u = u - c
    return u


def upright_use(side):
    return Pos(side * UP_XC, UP_Y0 + UP_T, SOCK_FLOOR) * Rot(90, 0, 0) * upright_print()


def top_bar():
    """print frame = use frame, centred: y = 0 on the bar centre line, z = 0 on the bar underside."""
    b = Pos(0, 0, BAR_T / 2) * Box(BAR_L, BAR_W, BAR_T)
    for s in (-1, 1):
        b = b - Pos(s * UP_XC, 0, BAR_T / 2) * Box(SLOT_X, SLOT_Y, BAR_T + 2)
    bed = [e for e in b.edges().group_by(Axis.Z)[0]]
    b = _try_chamfer(b, bed, BED_CH)
    for i, x in enumerate(PLACES):
        sk = Pos(x + NUM_DX, 0) * stroke_text(str(i + 1), height=NUM_H)
        b = b - Pos(0, 0, BAR_T) * extrude(sk, MARK_D, both=True)
    return b


def bar_use():
    return Pos(0, BAR_YC, Z_BAR_BOT) * top_bar()


def _wedge(gap, h, ch):
    """a bed-side chamfer cutter for a slot `gap` wide (y) and `h` high (z): gap + 2 ch at x = 0, gap at x = ch"""
    w = gap / 2
    prof = Polygon((0, -w - ch), (ch, -w), (ch, w), (0, w + ch), align=None)     # x, y
    return Pos(0, 0, -h / 2) * extrude(prof, h)


def clip_local():
    """clip frame: x in [0, CLIP_W]; y from the clip front face (0) backwards; z from the jaw tips (0) up."""
    y_end = SPINE_T + BAR_CLEAR + BAR_W + LIP_CLEAR + LIP_W
    c = Pos(CLIP_W / 2, SPINE_T / 2, HANDLE_TOP / 2) * Box(CLIP_W, SPINE_T, HANDLE_TOP)
    top_f = JAW_L + 3 * FING_T + 2 * NOTCH_H
    c = c + Pos(CLIP_W / 2, y_end / 2, (JAW_L + top_f) / 2) * Box(CLIP_W, y_end, top_f - JAW_L)
    c = c - Pos(CLIP_W / 2, SPINE_T / 2, JAW_L / 2 - 1) * Box(CLIP_W + 2, JAW_GAP, JAW_L + 2)   # jaw gap up to the stop
    for k in range(2):   # notches, each with a snap lip hanging from the finger above
        zb = N1_Z + k * NOTCH_STEP
        c = c - Pos(CLIP_W / 2, (SPINE_T + y_end) / 2 + 1, zb + NOTCH_H / 2) * Box(CLIP_W + 2, y_end - SPINE_T + 2, NOTCH_H)
        c = c + Pos(CLIP_W / 2, y_end - LIP_W / 2, zb + NOTCH_H - LIP_H / 2) * Box(CLIP_W, LIP_W, LIP_H)
    # jaw entry flare: 45-degree cut on both inner tip edges
    for ys in (LEG_T, LEG_T + JAW_GAP):
        c = c - Pos(CLIP_W / 2, ys, 0) * Rot(45, 0, 0) * Box(CLIP_W + 2, JAW_FLARE * math.sqrt(2), JAW_FLARE * math.sqrt(2))
    # bed-side chamfer (x = 0 is the bed) along the jaw slot and both notches: the first layer cannot close them
    k = CLIP_BED_CH * math.sqrt(2)
    c = c - Pos(0, SPINE_T / 2, JAW_L / 2 - 1) * _wedge(JAW_GAP, JAW_L + 2, CLIP_BED_CH)
    for n in range(2):
        zb = N1_Z + n * NOTCH_STEP
        for ze, ye in ((zb, y_end + 1), (zb + NOTCH_H, y_end - LIP_W)):      # the upper edge stops at the lip
            c = c - Pos(0, (SPINE_T + ye) / 2, ze) * Rot(0, 45, 0) * Box(k, ye - SPINE_T, k)
    # down-arrow next to the upper notch (the "lower notch" setting), cut in the +x face (top face in print)
    zb = N1_Z + NOTCH_STEP + NOTCH_H / 2
    arrow = Polygon((0, -ARROW_H / 2), (1.5, 0.1), (0.45, 0.1), (0.45, ARROW_H / 2), (-0.45, ARROW_H / 2),
                    (-0.45, 0.1), (-1.5, 0.1), align=None)
    arrow = Plane.YZ.offset(CLIP_W) * Pos(SPINE_T / 2, zb) * arrow
    c = c - extrude(arrow, MARK_D, both=True)
    return c


def clip_print():
    c = Rot(0, -90, 0) * clip_local()
    bb = c.bounding_box()
    return Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * c


def clip_use(place, notch=0):
    z0 = Z_BAR_TOP - (N1_Z + NOTCH_H) - notch * NOTCH_STEP
    return Pos(place - CLIP_W / 2, CLIP_Y0, z0) * clip_local()


# ================================================================= checks
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def assembly_checks(tr, up, bar, clip):
    R = {}
    tb = tr.bounding_box()
    R["trough_mm"] = [round(tb.size.X, 2), round(tb.size.Y, 2), round(tb.size.Z, 2)]
    assert tb.size.X <= 160 and tb.size.Y <= 115.0, "bowl: bottom at least 17 x 12 cm"
    # 1. fits, nominal and +-0.15
    fits = {"socket_x": (SOCK_X, UP_W), "socket_y": (SOCK_Y, UP_T), "slot_x": (SLOT_X, TEN_X), "slot_y": (SLOT_Y, UP_T),
            "notch_on_bar": (NOTCH_H, BAR_T)}
    R["fits"] = {}
    for k, (o, m) in fits.items():
        cl = [round(o - m + d, 2) for d in (-0.15, 0.0, 0.15)]
        R["fits"][k] = {"opening": o, "mating": m, "clearance_at_-0.15/0/+0.15": cl}
        assert o - m >= 0.15 - 1e-9, k
    lip_int = BAR_T - (NOTCH_H - LIP_H)
    R["fits"]["lip_snap_interference"] = [round(lip_int + d, 2) for d in (-0.15, 0.0, 0.15)]
    assert lip_int - 0.15 > 0.05, "lip must still catch at -0.15"
    # 2. holes on the exported solids
    for s in (-1, 1):
        p = Vector(s * UP_XC, TR_W / 2 + SOCK_Y / 2, SOCK_FLOOR + 2)
        assert not tr.is_inside(p) and tr.is_inside(Vector(p.X, p.Y, SOCK_FLOOR / 2)), "socket open, floor solid"
        assert not bar.is_inside(Vector(s * UP_XC, 0, BAR_T / 2)), "bar slot through"
    assert not tr.is_inside(Vector(0, 0, FLOOR + 2)) and tr.is_inside(Vector(0, 0, FLOOR / 2)), "trough open, floor solid"
    assert tr.is_inside(Vector(0, TR_W / 2 - WALL - RIB * 0.3, Z_FILL - 0.2)), "fill rib present"
    assert not tr.is_inside(Vector(0, TR_W / 2 - WALL - RIB * 0.3, Z_FILL + 0.2)), "fill rib top at the fill line"
    cl = clip_local()
    assert not cl.is_inside(Vector(CLIP_W / 2, SPINE_T / 2, JAW_L / 2)), "jaw gap open"
    for k in range(2):
        assert not cl.is_inside(Vector(CLIP_W / 2, SPINE_T + BAR_CLEAR + BAR_W / 2, N1_Z + k * NOTCH_STEP + NOTCH_H / 2)), "notch"
    # water-tightness geometry: socket never meets the water
    assert WALL >= 1.2 - 1e-9 and FLOOR >= 1.2 - 1e-9
    # 3. posed assembly, both notches
    ups = [upright_use(-1), upright_use(1)]
    bu = bar_use()
    inter = {}
    for i, u in enumerate(ups):
        inter[f"trough&upright{i}"] = (tr & u).volume
        inter[f"bar&upright{i}"] = (bu & u).volume
    for notch in (0, 1):
        for j, x in enumerate(PLACES):
            c = clip_use(x, notch)
            inter[f"clip{j+1}_n{notch}&bar"] = (c & bu).volume
            inter[f"clip{j+1}_n{notch}&trough"] = (c & tr).volume
            for i, u in enumerate(ups):
                inter[f"clip{j+1}_n{notch}&upright{i}"] = (c & u).volume
    bad = {k: round(v, 3) for k, v in inter.items() if v > 1.0}
    assert not bad, bad
    R["posed_max_overlap_mm3"] = round(max(inter.values()), 4)
    # strips (household) clear the trough walls and each other
    strip_y = CLIP_Y0 + LEG_T + JAW_GAP / 2
    inner_y = TR_W / 2 - WALL - RIB
    R["strip_y_mm"] = round(strip_y, 2)
    R["strip_to_back_rib_mm"] = round(inner_y - strip_y, 2)
    R["strip_to_end_wall_mm"] = round(TR_L / 2 - WALL - (PLACES[-1] + STRIP_W / 2), 2)
    R["gap_between_strips_mm"] = PITCH - STRIP_W
    assert inner_y - strip_y >= 3.0 and R["strip_to_end_wall_mm"] >= 3.0 and PITCH - STRIP_W >= 6
    # 4. snaps and springs (along layers: the clip prints on its side, profile on the bed)
    fing_L = BAR_W + BAR_CLEAR + LIP_CLEAR + LIP_W
    e_lip = strain(FING_T, (lip_int + 0.15) / 2, fing_L)   # both fingers share the deflection
    e_jaw = strain(LEG_T, (PAPER_T[1] * 2 - JAW_GAP + 0.15) / 2, JAW_L + FING_T)   # worst case: a doubled strip
    R["strain_lip_pct"] = round(100 * e_lip, 2); R["strain_jaw_pct"] = round(100 * e_jaw, 2)
    assert e_lip <= 0.03 and e_jaw <= 0.03
    R["undo"] = "clip: pull it forward off the bar (lip rides over); upright: pull up out of the socket; bar: lift off the tenons"
    # 5. what the booklet claims
    basin = Pos(0, 0, FLOOR + FILL_H / 2) * Box(TR_L - 2 * WALL, TR_W - 2 * WALL, FILL_H)
    R["fill_ml"] = round((basin.volume - (basin & tr).volume) / 1000, 1)        # from the solid, not from a formula
    assert 40 <= R["fill_ml"] <= 60
    R["z_fill_mm"] = Z_FILL; R["z_strip_end_normal_mm"] = Z_STRIP_END; R["z_strip_end_lower_notch_mm"] = Z_STRIP_END - NOTCH_STEP
    R["start_line_above_water_mm"] = round(Z_START - Z_FILL, 2)
    R["dot_bottom_above_water_mm"] = round(Z_START - DOT_D / 2 - Z_FILL, 2)
    R["start_line_above_water_lower_notch_mm"] = round(Z_START - NOTCH_STEP - Z_FILL, 2)
    R["strip_end_above_floor_lower_notch_mm"] = round(Z_STRIP_END - NOTCH_STEP - FLOOR, 2)
    assert R["dot_bottom_above_water_mm"] >= 5 and R["start_line_above_water_lower_notch_mm"] > DOT_D / 2
    # strip end to whatever is under it, measured on the solid at both edges and the middle of every place, both notches
    strip_y2 = CLIP_Y0 + LEG_T + JAW_GAP / 2
    for notch, key in ((0, "strip_end_clearance_normal_mm"), (1, "strip_end_clearance_lower_notch_mm")):
        ze = Z_STRIP_END - notch * NOTCH_STEP
        cl_ = {}
        for j, x in enumerate(PLACES):
            gaps = []
            for dx in (-STRIP_W / 2, 0, STRIP_W / 2):
                g = 0.0
                while g < ze and not tr.is_inside(Vector(x + dx, strip_y2, ze - g - 0.005)):
                    g += 0.05
                gaps.append(g)
            cl_[j + 1] = round(min(gaps), 2)
        R[key] = cl_
        assert min(cl_.values()) >= 1.95, (key, cl_)
    R["practice_dot_under_water_mm"] = round(Z_FILL - (Z_STRIP_END + DOT_D / 2), 2)   # dot at the very end
    assert R["practice_dot_under_water_mm"] > 0
    jaw_bottom = Z_BAR_TOP - (N1_Z + NOTCH_H)
    R["strip_visible_above_start_line_mm"] = round(jaw_bottom - Z_START, 2)
    R["scale_top_z_mm"] = Z_START + SCALE_MAX
    assert Z_START + SCALE_MAX <= Z_BAR_BOT - 3, "scale ends below the bar"
    R["scale_zero_z_mm"] = Z_START; R["bar_top_z_mm"] = Z_BAR_TOP; R["upright_length_mm"] = round(UP_TOTAL, 2)
    # 6. household items: paper thickness range in the jaw gap
    R["paper_in_jaw"] = (f"gap {JAW_GAP} mm; paper {PAPER_T[0]}-{PAPER_T[1]} mm: thinner paper slips, then wrap a little "
                         f"tape round the strip's top end (a fold would lift it out of the water); a thick or doubled strip opens the legs "
                         f"{round(2 * PAPER_T[1] - JAW_GAP, 2)} mm, strain {R['strain_jaw_pct']} %")
    # 7. mass
    R["solid_g"] = {k: round(v.volume / 1000 * 1.24, 1) for k, v in
                    {"trough": tr, "upright": up, "top_bar": bar, "clip": clip}.items()}
    # 8. raised loads: sideways push at the bar top that tips the whole stand (trough with 50 ml water)
    m = (0.5 * (R["solid_g"]["trough"] + 2 * R["solid_g"]["upright"] + R["solid_g"]["top_bar"] + 5 * R["solid_g"]["clip"])
         + R["fill_ml"]) / 1000   # printed parts at about half their solid mass (model), plus the water
    ycg = 1.0   # trough and water centred at y = 0; the frame (about 20 g) stands at y = 17
    arm = min(ycg - (FOOT_YC - FOOT_W / 2), max(TR_W / 2 + LUG_Y, FOOT_YC + FOOT_W / 2) - ycg)   # pivot: front or back foot edge (or back lug edge)
    F_front = m * 9.81 * arm / Z_BAR_TOP
    m_dry = (m * 1000 - R["fill_ml"]) / 1000
    assert F_front >= 0.3, "raised loads: the stand with water must take >= 0.3 N at the bar top (K r2)"
    R["tip_push_N"] = {"with_water_at_bar_top": round(F_front, 2), "empty_at_bar_top": round(m_dry * 9.81 * arm / Z_BAR_TOP, 2), "pivot_arm_mm": round(arm, 1),
                       "note": "model estimate, not bench-tested; the stand stands in the washing-up bowl, whose sides stop it"}
    R["retention"] = ("uprights: 14 mm deep in blind sockets (location fit); top bar: on two 3 mm tenons through its slots; "
                      f"clips: snap lip {LIP_H} mm over the bar's back edge (positive), strip held in the jaws")
    R["watertight"] = ("1.2 mm walls and floor with no hole or cut: sockets are in lugs outside the back wall, the symbol is cut "
                       "in the top of the left foot, in front of the trough; wall loops 3, 6 bottom shell layers")
    return R


def oracle(R):
    return {
        "start_line": START_LINE, "strip_size": STRIP_L, "fill_volume": R["fill_ml"], "bowl": 17, "wet_edge": 60,
        "dot": DOT_D,
        "fill_line_mm": FILL_H, "strip_end_below_fill_line_mm": STRIP_DIP,
        "lower_notch_extra_dip_mm": NOTCH_STEP,
        "start_line_above_water_mm": R["start_line_above_water_mm"],
        "start_line_above_water_lower_notch_mm": R["start_line_above_water_lower_notch_mm"],
        "scale_mm": [0, SCALE_MAX], "scale_zero": "level with the start line (normal notch)",
        "strip_visible_above_start_line_mm": R["strip_visible_above_start_line_mm"],
        "clip_places": 5, "clip_pitch_mm": PITCH,
        "trough_mm": R["trough_mm"],
        "note": ("wet_edge (60-100 mm in 15 min) is from published kitchen-roll practice (CAND-276), not modelled and not "
                 "bench-tested; bowl = trough 150 mm + 20 mm play -> 17 cm; fill_volume is the CAD inner volume to the "
                 "rib top. The wet edge above 'strip_visible_above_start_line_mm' is hidden by the clip jaws; with the "
                 "lower notch the scale zero sits 5 mm above the start line."),
    }


def features():
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "use frame: z up from the table, x along the trough (places 1-5 left to right seen from the front), -y = front (child)"}]
    F.append({"part": "trough", "feature": "fill_line_rib", "xyz": [0, TR_W / 2 - WALL - RIB / 2, Z_FILL], "face": "inside both long walls, flat top = fill line; this point is on the back wall, the one the child sees over the front rim"})
    F.append({"part": "trough", "feature": "not_for_food", "xyz": [SYM_X, SYM_Y, FOOT_T], "face": "top of the left foot, in front of the trough, crossed-out cup and fork"})
    for s, n in ((-1, "left"), (1, "right")):
        F.append({"part": "trough", "feature": f"socket_{n}", "xyz": [s * UP_XC, TR_W / 2 + SOCK_Y / 2, TR_H], "face": "top of the back lug"})
        F.append({"part": "upright", "feature": f"scale_0_{n}", "xyz": [s * UP_XC, UP_Y0, Z_START], "face": "front face, scale zero"})
        F.append({"part": "upright", "feature": f"scale_100_{n}", "xyz": [s * UP_XC, UP_Y0, Z_START + SCALE_MAX], "face": "front face, 100"})
    for i, x in enumerate(PLACES):
        F.append({"part": "top_bar", "feature": f"place_{i+1}", "xyz": [x, BAR_YC, Z_BAR_TOP], "face": "top, clip place centre"})
        F.append({"part": "top_bar", "feature": f"place_number_{i+1}", "xyz": [x + NUM_DX, BAR_YC, Z_BAR_TOP], "face": "top, number cut"})
        F.append({"part": "strip", "feature": f"strip_{i+1}_start_line", "xyz": [x, CLIP_Y0 + LEG_T, Z_START], "face": "pencil line, normal notch"})
        F.append({"part": "strip", "feature": f"strip_{i+1}_end", "xyz": [x, CLIP_Y0 + LEG_T, Z_STRIP_END], "face": "strip end, 5 mm under the fill line"})
    F.append({"part": "clip", "feature": "notch_normal", "xyz": [PLACES[2], CLIP_Y0 + SPINE_T, Z_BAR_TOP - BAR_T / 2], "face": "notch nearer the jaws"})
    F.append({"part": "clip", "feature": "notch_lower_arrow", "xyz": [PLACES[2] + CLIP_W / 2, CLIP_Y0 + SPINE_T / 2, Z_BAR_TOP - BAR_T / 2 + NOTCH_STEP], "face": "side face, down-arrow by the notch nearer the clip top"})
    F.append({"part": "clip", "feature": "jaws", "xyz": [PLACES[2], CLIP_Y0 + LEG_T, Z_BAR_TOP - (N1_Z + NOTCH_H)], "face": "jaw tips; the strip goes 10 mm in"})
    return F


SETTINGS = {"layer_mm": 0.2, "wall_loops": 3, "top_shell_layers": 5, "bottom_shell_layers": 6,
            "sparse_infill_pct": 15, "brim": False, "supports": False, "filament": "white PLA"}


def parts_json(shapes, R):
    def bb(s):
        b = s.bounding_box(); return [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
    return [
        {"id": "trough", "name": "trough", "qty": 1, "bbox_mm": bb(shapes["trough"]), "min_wall_mm": WALL,
         "role": "frame: holds about 50 ml water to the fill line; sockets for the uprights", "load_path": True, "small": False,
         "marks": ["fill-line rib inside both long walls (flat top at 12 mm of water)", "crossed-out cup and fork (not for food), 10.8 mm, cut 0.6 mm in the top of the left foot"],
         "print_face": "bottom (with feet) on the bed, open top up; no supports, no brim",
         "watertight": "must hold water: 1.2 mm walls and floor with no hole; wall loops 3 (about 1.3 mm of perimeters, so the wall is all perimeter), 6 bottom shell layers (floor all solid); leak test after printing",
         "settings": SETTINGS},
        {"id": "upright", "name": "upright", "qty": 2, "bbox_mm": bb(shapes["upright"]), "min_wall_mm": UP_T,
         "role": "frame: carries the top bar; mm scale 0-100 on its front face", "load_path": True, "small": False,
         "marks": ["mm scale: 0.5 mm ticks every 1 mm from both edges (1.5 / 2.5 / 3 mm long), numbers 0-100 every 10, 3 mm tall, cut 0.6 mm"],
         "print_face": "back face on the bed, scale up; no supports", "watertight": "no (never in the water)", "settings": SETTINGS},
        {"id": "top_bar", "name": "top bar", "qty": 1, "bbox_mm": bb(shapes["top_bar"]), "min_wall_mm": 3.4,
         "role": "frame: five clip places on two tenons", "load_path": True, "small": False,
         "marks": ["place numbers 1-5, 4 mm tall, cut 0.6 mm, right of each place"],
         "print_face": "underside on the bed, numbers up", "watertight": "no", "settings": SETTINGS},
        {"id": "strip_clip", "name": "clip", "qty": 5, "bbox_mm": bb(shapes["strip_clip"]), "min_wall_mm": FING_T,
         "role": "clip: holds a paper strip; two notches on the bar (normal / 5 mm lower)", "load_path": False, "small": False,
         "marks": ["down-arrow, 3.2 mm, cut 0.6 mm by the notch that hangs the clip 5 mm lower"],
         "print_face": "side on the bed (E profile flat), arrow up; no supports", "watertight": "no (above the water)",
         "settings": SETTINGS},
    ]


if __name__ == "__main__":
    tr, up, bar, clip = trough(), upright_print(), top_bar(), clip_print()
    R = assembly_checks(tr, up, bar, clip)
    for k, v in R.items():
        print(f"  {k}: {v}")
    json.dump({"checks": R}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    shapes = {"trough": tr, "upright": up, "top_bar": bar, "strip_clip": clip}
    if "--no-export" not in sys.argv:
        for k, s in shapes.items():
            export_part(s, os.path.join(HERE, "out"), k)
    json.dump(oracle(R), open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(shapes, R), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump({"trough": ["trough: about 50 ml to the fill-line rib, 2 sockets, feet, not-for-food symbol", "1", "feet on the bed, open top up"],
               "upright": ["upright: mm scale 0-100, foot and top tenon", "2", "back face on the bed, scale up"],
               "top_bar": ["top bar: places 1-5, two tenon slots", "1", "flat, numbers up"],
               "strip_clip": ["clip: jaws + two notches (arrow = 5 mm lower)", "5", "on its side, arrow up"],
               },
              open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
