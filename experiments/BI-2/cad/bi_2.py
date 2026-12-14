#!/usr/bin/env python3
"""BI-2 Window on a Seed: window frame, back plate (M and S), day-marker clips 1-7, stand. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-282: KidsGardening "Seed
viewer", licence not stated; Little Bins for Little Hands "Germinating seeds in a bag", (c); Penn State Extension
"Mighty seed", (c); URLs: experiments/BI-2/spec.md section 11); read for the idea only: no geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/BI-2/cad/bi_2.py

Use frame (features.json): the viewer looks at the window's front face; x to the viewer's right, y up, z towards the
viewer; the front face is z = 0 and the window's centre is x = y = 0. The pocket is behind the window (z < 0).
- window frame: front plate with a 90 x 90 mm window, grid in mm (cut, a line every 2 mm) up the left side (0 at the window's top edge, 90 at
  the bottom) and along the bottom (0 at the left), a bean line 25 mm below the top edge, an up arrow; a ring wall
  behind makes the pocket (104 x 104 mm, 16 mm free depth for the pouch); a flange on the right carries the clips.
  Printed front face down (the cut marks are on the bed face).
- back plate: lattice plate that snaps into the back of the pocket: two in-plane spring beams with 45-degree bumps
  that sit in V grooves in the ring wall. Any lattice window is the finger hole to pull it out. S variant: bump 0.15
  smaller. Letter M or S cut in a corner.
- day-marker clips 1-7: C-clip that slides along the right flange, a pointer jaw that reaches the window edge, a
  raised digit on the grip tab that faces up when the pointer is in front.
  The clip is a spring clip: bevels on the flange and on the jaw tips let it go on over a tight print.
- stand: a slot that holds any edge of the frame, so it stands upright or on its side (turned window).
The pouch, not the frame, holds the water: no printed part needs to be watertight.
Every gram and hour is a model estimate (no slicer, nothing printed).
"""
import json
import math
import os
import sys

from build123d import (Box, Pos, Rot, Plane, Polygon, Rectangle, extrude, loft, Mode, Sketch, Align)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_geom, stroke_text  # noqa: E402

DENSITY = 1.24e-3        # g/mm3 PLA (project mass model)
G = 9.81
TOL = 0.15               # print tolerance checked both ways

# ---------------------------------------------------------------- window frame
WIN = 90.0               # window side, mm (contract measurement 'window'; the grid runs 0-90)
PLATE_T = 2.4            # front plate thickness (load path >= 1.6; also the clip flange)
POCKET = 104.0           # pocket inside size (clearance only: pouch at most 100 x 100 mm)
FREE_D = 16.0            # free depth between the front plate and the seated back plate (bean 12 + paper + film)
RING_T = 2.8             # ring wall (load path); 1.7 mm left behind the snap groove
BP_T = 3.0               # back plate thickness
BP_TOP = 0.8             # ring wall stands this far behind the seated back plate
DEPTH = PLATE_T + FREE_D + BP_T + BP_TOP      # 22.2 mm overall frame depth
OUT = POCKET + 2 * RING_T                     # 108.8 mm frame body (square)
FLANGE_W = 12.0          # clip flange on the right, front plate only
BEAN_LINE = 25.0         # bean line below the window's top edge (contract depends_on)
MARK_D = 0.6             # depth of every cut mark (>= 0.6)
TICK_STEP = 2            # one grid line every 2 mm (a reading between two lines = the odd mm)
TICK_W = 0.8             # tick width: 2 mm pitch leaves 1.2 mm lands on the bed face (three nozzle lines)
TICK_L = (1.8, 3.0)      # tick length: every 2 mm, every 10 mm
TICK_GAP = 0.6           # tick end to digit
DIGIT_H = 3.6            # grid digits, cap height (>= 3)
DIGIT_BRIDGE = 0.8       # stencil bridge: joins the middle of 0, 6, 8 and 9 to the plate (no loose first-layer island)
DIGIT_HOLE_MIN = 0.35    # a digit's middle smaller than this (mm2) is cut away instead of bridged (the 4)
ARROW_H = 7.0            # up arrow height
CHAMF_BED = 0.4          # first-layer chamfer on the bed-face edge of the window
FLANGE_CH_F = 0.4        # flange outer edge and ends, front (bed-face) bevel
FLANGE_CH_B = 0.8        # flange outer edge and ends, back bevel: the clip's back jaw rides up here (lead-in)
LEAD_IN = 0.8            # 45-degree lead-in on the ring's back inner edge (where the back plate goes in)

# ---------------------------------------------------------------- back plate and snap
BP_CLEAR = 0.20          # back plate to ring wall, each side (location class +0.15...+0.25)
BP = POCKET - 2 * BP_CLEAR                    # 103.4 mm
SNAP_BUMP = {"M": 0.90, "S": 0.75}            # bump beyond the plate edge (snap); S 0.15 smaller (variant step)
GROOVE_HW = BP_T / 2 - 1.25 * BP_CLEAR + 0.10     # groove half-height at the wall face (bump there + 0.1)
SNAP_GROOVE = (GROOVE_HW - 0.10) / 1.25            # V groove depth (1.0 mm): 0.2 mm flat at the bottom
SNAP_BEAM_T = 2.0        # spring beam thickness (in-plane, bends along the layers)
SNAP_SLOT_W = 1.4        # slot behind the beam (free gap for the beam to flex inward; > max deflection 1.0)
SNAP_L = 40.0            # spring beam length (fixed at both ends)
SNAP_BUMP_L = 10.0       # bump length along the beam
FLANK = 1.25             # bump and groove flanks rise 1.25 per 1 out (39 deg from vertical: no overhang over 45)
GROOVE_L = 14.0          # groove length along the ring wall (bump + 2 x 2 mm)
LAT_N, LAT_HOLE, LAT_PITCH = 3, 27.0, 33.0    # lattice windows (each is a finger hole; shrink pass: 4 x 19 mm -> 3 x 27 mm)

# ---------------------------------------------------------------- clips
CLIP_W = 6.0             # clip width along the flange (print height; shrink pass 8 -> 6)
CLIP_INTERF = 0.35       # jaw gap = PLATE_T - 0.35 (spring clip, outside the press class on purpose: the thin back jaw bends, so the clip holds at -0.15 and still goes on at +0.15)
CLIP_GAP = PLATE_T - CLIP_INTERF
CLIP_JAW_T = 2.0         # front jaw (pointer) thickness
CLIP_BACK_T = 1.6        # back jaw thickness (the spring: about half the push of a 2.0 mm jaw)
CLIP_SPINE = 3.0         # spine thickness
CLIP_CLEAR = 0.30        # spine to the flange's outer edge
CLIP_FRONT_L = 22.0      # front jaw (pointer) from the spine; tip reaches the window edge
CLIP_BACK_L = 9.0        # back jaw from the spine (clears the ring wall)
CLIP_TAB_L = 10.0        # grip tab outside the spine
CLIP_TAB_Y = 12.0        # grip tab width (carries the digit)
CLIP_DIGIT_H = 5.0       # raised digit on the tab top, 0.6 high
CLIP_DIGIT_RAISE = 0.6
CLIP_TIP_CH = 0.8        # lead-in chamfer at the back jaw's tip
CLIP_TIP_CH_F = 0.6      # lead-in chamfer at the pointer's tip, inner edge
E_PLA = 3000.0           # N/mm2, assumed (clip push estimate)
MU_PLA = 0.3             # PLA on PLA, assumed

# ---------------------------------------------------------------- stand
STAND_CLEAR = 0.60       # frame edge in the slot (free class: the frame lifts out, still 0.30 loose at +0.15; a folded paper shim takes up play)
SLOT_W = DEPTH + STAND_CLEAR                  # 22.80
STAND_L = 90.0           # slot length
STAND_WALL = 3.0         # slot wall thickness (load path)
STAND_WALL_H = 10.0      # slot wall height above the floor (retention depth)
STAND_BASE = 3.0         # floor under the slot
FOOT_L = 100.0           # feet front to back
FOOT_W = 10.0            # each foot's width
STAND_FLOOR_WIN = 60.0   # window in the slot floor (shrink pass); the frame edge rests on the floor's two ends
FOOT_T = 3.0             # foot thickness

# ---------------------------------------------------------------- household items (contract: home.needed)
BEAN_THICK_MAX = 12.0    # soaked bean, largest allowed (contract: 20 x 12 mm)
BEAN_LEN_MAX = 20.0       # four in a row in the 90 mm window, with gaps
BEAN_THICK_MIN = 6.0     # small soaked bean (assumed)
PAPER_STACK = (1.0, 2.0) # two sheets of kitchen roll folded, wet and pressed: min/max stack, mm (assumed, not measured)
FILM = 0.02              # cling film, each layer (assumed)
POUCH_MAX = 100.0        # pouch outer size the pocket takes (pocket 104)
POUCH_G = 25.0           # pouch with 4 soaked beans, wet paper, film (assumed, for the tipping estimate)


def _bx(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def _grid_number(s, x, y, align):
    """a grid number cut as stencil digits: every closed middle (0, 6, 8, 9) keeps one bridge to the plate, so the first
    layer has no loose island; a middle under DIGIT_HOLE_MIN (the 4) is cut away."""
    from shapely.affinity import translate
    from shapely.geometry import Polygon as SP, box
    from shapely.geometry.polygon import orient
    from shapely.ops import unary_union
    stroke = max(0.6, 0.14 * DIGIT_H)
    g = stroke_geom(s, DIGIT_H, stroke)
    x0, y0, x1, y1 = g.bounds
    out = []
    for p in getattr(g, "geoms", [g]):
        q = SP(p.exterior, [h for h in p.interiors if SP(h).area >= DIGIT_HOLE_MIN])
        for h in q.interiors:
            hx0, hy0, hx1, hy1 = SP(h).bounds
            c = SP(h).centroid
            up = (y1 - hy1) <= (hy0 - y0)
            q = q.difference(box(c.x - DIGIT_BRIDGE / 2, c.y, c.x + DIGIT_BRIDGE / 2, y1 + 1) if up
                             else box(c.x - DIGIT_BRIDGE / 2, y0 - 1, c.x + DIGIT_BRIDGE / 2, c.y))
        out += list(getattr(q, "geoms", [q]))
    off = lambda a, lo, hi: -lo if a == Align.MIN else (-hi if a == Align.MAX else -(lo + hi) / 2)
    g = translate(unary_union(out), off(align[0], x0, x1), off(align[1], y0, y1))
    sk = None
    for p in getattr(g, "geoms", [g]):
        assert not p.interiors, f"digit {s}: closed middle left"
        f = Polygon(*list(orient(p, 1.0).exterior.coords)[:-1], align=None)
        sk = f if sk is None else sk + f
    return Pos(x, y, -MARK_D) * extrude(Sketch() + sk, amount=MARK_D + 0.2)


def frame_marks():
    """every cut mark on the front face (viewer coordinates), one solid."""
    cuts = []
    top, left, bottom = WIN / 2, -WIN / 2, -WIN / 2
    for k in range(0, int(WIN) + 1, TICK_STEP):
        L = TICK_L[1] if k % 10 == 0 else TICK_L[0]
        y = top - k                                     # left grid: 0 at the window's top edge, down to 90
        cuts.append(_bx(left - L, left + 0.01, y - TICK_W / 2, y + TICK_W / 2, -MARK_D, 0.2))
        x = left + k                                    # bottom grid: 0 at the left edge
        cuts.append(_bx(x - TICK_W / 2, x + TICK_W / 2, bottom - L, bottom + 0.01, -MARK_D, 0.2))
        if k % 10 == 0:
            cuts.append(_grid_number(str(k), left - TICK_L[1] - TICK_GAP, y, (Align.MAX, Align.CENTER)))
            cuts.append(_grid_number(str(k), x, bottom - TICK_L[1] - TICK_GAP, (Align.CENTER, Align.MAX)))
    # bean line: on the right lip and across the left grid band's outer part
    yb = top - BEAN_LINE
    cuts.append(_bx(WIN / 2 + 0.5, OUT / 2 + FLANGE_W - 1.0, yb - 0.4, yb + 0.4, -MARK_D, 0.2))
    # up arrow on the top lip
    ya = top + 1.2
    arrow = Polygon((0, ya + ARROW_H), (-3, ya + ARROW_H - 3.5), (-1, ya + ARROW_H - 3.5), (-1, ya),
                    (1, ya), (1, ya + ARROW_H - 3.5), (3, ya + ARROW_H - 3.5), align=None)
    cuts.append(Pos(0, 0, -MARK_D) * extrude(arrow, amount=MARK_D + 0.2))
    s = cuts[0]
    for c in cuts[1:]:
        s = s + c
    return s


def _groove(side):
    """V groove in the ring wall at x = side * POCKET/2, at the seated back plate's height (viewer coordinates)."""
    z_mid = -(PLATE_T + FREE_D + BP_T / 2)
    g = SNAP_GROOVE
    hw = GROOVE_HW
    pts = [(0, z_mid - hw), (g, z_mid - hw + FLANK * g), (g, z_mid + hw - FLANK * g), (0, z_mid + hw)]  # 39-degree flanks
    prof = Polygon(*[(side * (POCKET / 2 - 0.01 + p[0]), p[1]) for p in pts], align=None)
    return extrude(Plane.XZ * prof, amount=GROOVE_L / 2, both=True)


def _flange_bevels():
    """45-degree bevels on the flange's outer edge and both ends, front and back: the clip's lead-in. The end bevels start
    beyond the ring wall, so the ring keeps its full footprint."""
    xe, ye, xr = OUT / 2 + FLANGE_W, OUT / 2, OUT / 2
    e = 0.01
    cuts = []
    for ch, z, sg in ((FLANGE_CH_F, 0.0, -1), (FLANGE_CH_B, -PLATE_T, 1)):     # sg: into the plate
        prof = Polygon((xe + e, z - sg * e), (xe - ch - e, z - sg * e), (xe + e, z + sg * (ch + e)), align=None)
        cuts.append(extrude(Plane.XZ * prof, amount=ye + 1, both=True))
        for s in (-1, 1):
            prof = Polygon((s * (ye + e), z - sg * e), (s * (ye - ch - e), z - sg * e), (s * (ye + e), z + sg * (ch + e)), align=None)
            cuts.append(Pos(xr, 0, 0) * extrude(Plane.YZ * prof, amount=FLANGE_W + 1))
    c = cuts[0]
    for k in cuts[1:]:
        c = c + k
    return c


def frame_viewer():
    x1 = OUT / 2 + FLANGE_W
    f = _bx(-OUT / 2, x1, -OUT / 2, OUT / 2, -PLATE_T, 0)
    f += _bx(-OUT / 2, OUT / 2, -OUT / 2, OUT / 2, -DEPTH, -PLATE_T + 0.01)
    f -= _bx(-POCKET / 2, POCKET / 2, -POCKET / 2, POCKET / 2, -DEPTH - 1, -PLATE_T)
    f -= extrude(Rectangle(WIN, WIN), amount=10, both=True)
    # first-layer chamfer on the window's front (bed-face) edge
    f -= loft([Plane.XY.offset(0.01) * Rectangle(WIN + 2 * CHAMF_BED + 0.02, WIN + 2 * CHAMF_BED + 0.02),
               Plane.XY.offset(-CHAMF_BED * FLANK) * Rectangle(WIN, WIN)])
    # lead-in on the ring's back inner edge
    f -= loft([Plane.XY.offset(-DEPTH - 0.01) * Rectangle(POCKET + 2 * LEAD_IN + 0.02, POCKET + 2 * LEAD_IN + 0.02),
               Plane.XY.offset(-DEPTH + LEAD_IN) * Rectangle(POCKET, POCKET)])
    for side in (-1, 1):
        f -= _groove(side)
    f -= _flange_bevels()
    f -= frame_marks()
    return f


def to_print(s):
    """viewer coordinates -> print orientation: front face on the bed (z = 0), pocket up."""
    return Rot(0, 180, 0) * s


def frame():
    return to_print(frame_viewer())


def letter_xy():
    """distance of the letter's centre from the back plate's centre, in x and in y (the middle of the corner rib)"""
    return (BP / 2 + (LAT_N - 1) * LAT_PITCH / 2 + LAT_HOLE / 2) / 2


def back_plate(variant="M"):
    """print orientation = flat; in use it sits in the pocket, same x/y as the viewer frame (z flipped)."""
    b = Pos(0, 0, BP_T / 2) * Box(BP, BP, BP_T)
    span = (LAT_N - 1) * LAT_PITCH
    for i in range(LAT_N):
        for j in range(LAT_N):
            b -= Pos(-span / 2 + i * LAT_PITCH, -span / 2 + j * LAT_PITCH, 0) * Box(LAT_HOLE, LAT_HOLE, 20)
    bump = SNAP_BUMP[variant]
    for side in (-1, 1):
        xe = side * BP / 2
        xs = xe - side * (SNAP_BEAM_T + SNAP_SLOT_W / 2)
        b -= Pos(xs, 0, 0) * Box(SNAP_SLOT_W, SNAP_L, 20)
        # bump: trapezoid in x-z, 45-degree flanks top and bottom, length SNAP_BUMP_L along y
        pts = [(0, 0), (bump, FLANK * bump), (bump, BP_T - FLANK * bump), (0, BP_T)]
        prof = Polygon(*[(xe + side * (p[0] - 0.01 if p[0] == 0 else p[0]), p[1]) for p in pts], align=None)
        b += extrude(Plane.XZ * prof, amount=SNAP_BUMP_L / 2, both=True)
    # letter in the corner (cut 0.6 deep from the top face)
    edge_mid = letter_xy()
    sk = stroke_text(variant, height=4.0)
    b -= Pos(-edge_mid, -edge_mid, BP_T - MARK_D) * extrude(sk, amount=MARK_D + 0.2)
    return b


def back_plate_seated(variant="M"):
    """back plate in viewer coordinates: its print-top face (letter) faces the back (away from the viewer)."""
    return Pos(0, 0, -(PLATE_T + FREE_D + BP_T / 2)) * Rot(180, 0, 0) * Pos(0, 0, -BP_T / 2) * back_plate(variant)


def clip(n):
    """print orientation: U flat on the bed, opening towards +x; digit raised on the tab top. The front jaw (pointer) is
    the one at the high-y side, so that on the flange, pointer in front, the printed top (the digit) faces up."""
    y_gap0, y_gap1 = CLIP_BACK_T, CLIP_BACK_T + CLIP_GAP
    yb = y_gap1 + CLIP_JAW_T
    c = _bx(-CLIP_TAB_L, 0, yb / 2 - CLIP_TAB_Y / 2, yb / 2 + CLIP_TAB_Y / 2, 0, CLIP_W)   # tab
    c += _bx(-0.01, CLIP_SPINE, 0, yb, 0, CLIP_W)                                        # spine
    c += _bx(CLIP_SPINE - 0.01, CLIP_SPINE + CLIP_FRONT_L, y_gap1, yb, 0, CLIP_W)        # front jaw (pointer)
    c += _bx(CLIP_SPINE - 0.01, CLIP_SPINE + CLIP_BACK_L, 0, y_gap0, 0, CLIP_W)          # back jaw
    # lead-in at the mouth (back jaw tip, inner edge)
    x0 = CLIP_SPINE + CLIP_BACK_L
    tri = Polygon((x0 + 0.01, y_gap0), (x0 - CLIP_TIP_CH, y_gap0), (x0 + 0.01, y_gap0 - CLIP_TIP_CH), align=None)
    c -= Pos(0, 0, -1) * extrude(tri, amount=CLIP_W + 2)
    x1 = CLIP_SPINE + CLIP_FRONT_L                                                       # pointer tip, inner edge
    tri = Polygon((x1 + 0.01, y_gap1), (x1 - CLIP_TIP_CH_F, y_gap1), (x1 + 0.01, y_gap1 + CLIP_TIP_CH_F), align=None)
    c -= Pos(0, 0, -1) * extrude(tri, amount=CLIP_W + 2)
    # the digit's top points to the back jaw: upright for a reader who looks down on the clip from the front
    sk = Rot(0, 0, 180) * stroke_text(str(n), height=CLIP_DIGIT_H, bold=True)
    c += Pos(-CLIP_TAB_L / 2, yb / 2, CLIP_W - 0.01) * extrude(sk, amount=CLIP_DIGIT_RAISE + 0.01)
    return c


def clip_posed(n, y_mark=0.0):
    """clip n in viewer coordinates on the right flange: pointer jaw on the front face (z = 0 to +CLIP_JAW_T), centred on
    y_mark, print top (digit) up. print x, y, z -> viewer -x, z, y (a proper rotation)."""
    x_spine_in = OUT / 2 + FLANGE_W + CLIP_CLEAR
    return (Pos(x_spine_in + CLIP_SPINE, y_mark - CLIP_W / 2, -(CLIP_BACK_T + CLIP_GAP))
            * Rot(0, 0, 180) * Rot(90, 0, 0) * clip(n))


def stand():
    s = _bx(-STAND_L / 2, STAND_L / 2, -SLOT_W / 2 - STAND_WALL, SLOT_W / 2 + STAND_WALL, 0, STAND_BASE)
    for side in (-1, 1):
        y0 = side * (SLOT_W / 2)
        s += _bx(-STAND_L / 2, STAND_L / 2, min(y0, y0 + side * STAND_WALL), max(y0, y0 + side * STAND_WALL),
                 STAND_BASE - 0.01, STAND_BASE + STAND_WALL_H)
    s -= Pos(0, 0, 0) * Box(STAND_FLOOR_WIN, SLOT_W - 2.0, 20)
    for side in (-1, 1):
        xf = side * (STAND_L / 2 - FOOT_W / 2)
        s += _bx(xf - FOOT_W / 2, xf + FOOT_W / 2, -FOOT_L / 2, FOOT_L / 2, 0, FOOT_T)
    return s


def _vol(a, b):
    try:
        return (a & b).volume
    except Exception:
        return 0.0


def mass(shape):
    return shape.volume * DENSITY


def _measure_gap_x(shape, y, z, x0=-80, x1=80):
    """lengths of empty runs along x on a thin probe line (window and pocket measured on the solid)."""
    probe = Pos((x0 + x1) / 2, y, z) * Box(x1 - x0, 0.2, 0.2)
    rest = probe - shape
    out = []
    for s in rest.solids():
        bb = s.bounding_box()
        out.append((round(bb.min.X, 2), round(bb.max.X, 2)))
    return sorted(out)


def assembly_checks():
    r = {}
    fv = frame_viewer()
    # window measured on the solid (through the plate, mid-thickness)
    runs = _measure_gap_x(fv, 0.0, -PLATE_T / 2)
    mid = [g for g in runs if g[0] < 0 < g[1]][0]
    r["window_measured_mm"] = round(mid[1] - mid[0], 2)
    assert abs(r["window_measured_mm"] - WIN) < 0.05
    runs = _measure_gap_x(fv, 30.0, -10.0)
    mid = [g for g in runs if g[0] < 0 < g[1]][0]
    r["pocket_measured_mm"] = round(mid[1] - mid[0], 2)
    assert abs(r["pocket_measured_mm"] - POCKET) < 0.05
    # 1. fits, nominal and +-0.15
    fits = {}
    for v in ("M", "S"):
        bp = back_plate(v)
        bb = bp.bounding_box()
        plate_w = BP                                 # plate body without bumps
        bump = SNAP_BUMP[v]
        assert abs(bb.size.X - (BP + 2 * bump)) < 0.05, bb.size.X
        for d in (-TOL, 0.0, TOL):
            clear = (POCKET - d) - (plate_w + d)     # opening shrinks, plate grows (worst case both)
            interf = (bump + d) - ((POCKET - d) - (plate_w + d)) / 2   # bump beyond the wall as it goes in
            seat = SNAP_GROOVE - (bump + d) + ((POCKET - d) - (plate_w + d)) / 2  # radial play when seated
            defl = interf
            eps = 6 * SNAP_BEAM_T * defl / SNAP_L ** 2   # fixed-fixed beam, centre load
            fits[f"back_plate_{v}_{d:+.2f}"] = dict(clearance_total=round(clear, 3), snap_interference=round(interf, 3),
                                                    seated_play=round(seat, 3), strain_pct=round(100 * eps, 2))
            assert clear >= 0.09 and interf > 0.2 and seat >= -0.01 and eps <= 0.03
            assert defl < SNAP_SLOT_W                # the beam has room to flex inward
    for d in (-TOL, 0.0, TOL):
        interf = PLATE_T + d - (CLIP_GAP - d)
        eps = 1.5 * CLIP_BACK_T * interf / CLIP_BACK_L ** 2
        hold = 3 * E_PLA * (CLIP_W * CLIP_BACK_T ** 3 / 12) * interf / CLIP_BACK_L ** 3     # cantilever back jaw, N
        lead_edge = FLANGE_CH_B + CLIP_TIP_CH       # the back jaw goes on over the flange's outer edge
        lead_end = FLANGE_CH_F + FLANGE_CH_B        # the clip slides on over the flange's top or bottom end
        fits[f"clip_{d:+.2f}"] = dict(interference=round(interf, 3), strain_pct=round(100 * eps, 2),
                                      lead_in_edge=round(lead_edge, 2), lead_in_end=round(lead_end, 2),
                                      slide_push_N=round(2 * MU_PLA * hold, 1))
        assert interf >= 0.0 and eps <= 0.03
        assert min(lead_edge, lead_end) >= interf + 0.3, "clip lead-in must exceed the worst interference"
        fits[f"stand_slot_{d:+.2f}"] = dict(clearance=round(SLOT_W - d - (DEPTH + d), 3))
        assert SLOT_W - d - (DEPTH + d) >= 0.1
    r["fits"] = fits
    # 2./3. posed: back plate seated in the frame does not intersect it; bumps sit in the grooves
    for v in ("M", "S"):
        bps = back_plate_seated(v)
        r[f"seated_overlap_{v}_mm3"] = round(_vol(fv, bps), 3)
        assert r[f"seated_overlap_{v}_mm3"] < 1.0
    # back plate held: shift it 1 mm backwards and the bump runs into the groove flank
    shifted = Pos(0, 0, -1.0) * back_plate_seated("M")
    r["back_plate_held_overlap_mm3_if_pulled_1mm"] = round(_vol(fv, shifted), 2)
    assert r["back_plate_held_overlap_mm3_if_pulled_1mm"] > 1.0
    # free depth measured on the posed solids
    r["free_depth_mm"] = round((-PLATE_T) - (back_plate_seated("M").bounding_box().max.Z), 2)
    assert abs(r["free_depth_mm"] - FREE_D) < 0.05
    # 6. household items: largest and smallest bean + paper + film
    stack_max = BEAN_THICK_MAX + PAPER_STACK[1] + 2 * FILM
    stack_min = BEAN_THICK_MIN + PAPER_STACK[0] + 2 * FILM
    r["pouch_stack_max_mm"] = round(stack_max, 2)
    r["pocket_margin_largest_bean_mm"] = round(FREE_D - stack_max, 2)
    r["pocket_gap_smallest_bean_mm"] = round(FREE_D - stack_min, 2)
    assert FREE_D - stack_max >= 1.5
    assert 4 * BEAN_LEN_MAX + 5 * 1.5 <= WIN and POUCH_MAX + 2 * 1.0 < POCKET
    # 5. bean line and grid on the solid: bean line is BEAN_LINE below the window's top edge
    r["bean_line_below_top_mm"] = BEAN_LINE
    r["room_below_bean_line_mm"] = WIN - BEAN_LINE
    # clip posed on the flange: jaws straddle the plate, pointer tip reaches the window edge
    x_spine_in = OUT / 2 + FLANGE_W + CLIP_CLEAR
    r["clip_pointer_tip_x_mm"] = round(x_spine_in - CLIP_FRONT_L, 2)
    assert x_spine_in - CLIP_FRONT_L <= WIN / 2 + 0.5
    r["clip_back_jaw_to_ring_mm"] = round(x_spine_in - CLIP_BACK_L - OUT / 2, 2)
    assert r["clip_back_jaw_to_ring_mm"] >= 1.0
    r["clip_length_mm"] = round(clip(1).bounding_box().size.X, 2)
    assert r["clip_length_mm"] >= 35.0
    cp = clip_posed(1)
    front = _vol(cp, Pos(0, 0, 50) * Box(400, 400, 100))                 # the pointer jaw (and part of the tab) in front
    tip = _vol(cp, Pos(x_spine_in - CLIP_FRONT_L + 1, 0, 50) * Box(2, 400, 100))
    r["clip_pointer_in_front"] = tip > 1.0 and front > 0
    r["clip_digit_top_y_mm"] = round(cp.bounding_box().max.Y, 2)         # digit raised above the clip's top side: faces up
    r["clip_underside_y_mm"] = round(cp.bounding_box().min.Y, 2)
    assert r["clip_pointer_in_front"]
    assert abs(r["clip_digit_top_y_mm"] - (CLIP_W / 2 + CLIP_DIGIT_RAISE)) < 0.02 and abs(r["clip_underside_y_mm"] + CLIP_W / 2) < 0.02
    r["clip_flange_overlap_mm3"] = round(_vol(cp, fv), 2)                # the press fit only: interference x back-jaw overlap
    # stand: frame (upright and turned) in the slot, no collision with the slot walls
    st = stand()
    for turned in (False, True):
        f = fv if not turned else Rot(0, 0, 90) * fv
        bb = f.bounding_box()
        # bottom of the frame body on the slot floor; the frame body's depth centred in the slot
        f = Rot(90, 0, 0) * f
        bb2 = f.bounding_box()
        f = Pos(-(bb2.min.X + bb2.max.X) / 2 + (0 if turned else -FLANGE_W / 2), -(bb2.min.Y + bb2.max.Y) / 2, STAND_BASE - bb2.min.Z) * f
        key = "turned" if turned else "upright"
        r[f"stand_overlap_{key}_mm3"] = round(_vol(f, st), 3)
        assert r[f"stand_overlap_{key}_mm3"] < 1.0
    # 7. mass sanity, 8. tipping
    shapes = {"frame": frame(), "back_plate": back_plate("M"), "clip": clip(1), "stand": st}
    r["solid_g"] = {k: round(mass(s), 1) for k, s in shapes.items()}
    m_tot = (mass(shapes["frame"]) + mass(shapes["back_plate"]) + 3 * mass(shapes["clip"]) + POUCH_G) / 1000
    m_stand = mass(st) / 1000
    # forward/back tip about a foot end: lever = FOOT_L/2 minus the frame's centre offset (the pouch sits ~9 mm
    # behind the slot centre line: take 12 mm), push at the frame top
    h_top = STAND_BASE + OUT
    lever = FOOT_L / 2 - 12.0
    r["tip_push_at_top_N"] = round(((m_tot + m_stand) * G * lever) / h_top, 2)
    r["frame_retention"] = f"frame edge sits {STAND_WALL_H:.0f} mm deep in the stand slot; lifts out upwards only"
    r["back_plate_removal"] = "hook a finger in a lattice window and pull: the bumps ride out over the 45-degree groove flanks"
    r["clip_removal"] = "slide the clip off the flange's end"
    return r


def oracle(chk):
    sys.path.insert(0, os.path.dirname(HERE))
    import importlib
    import model
    importlib.reload(model)
    r = model.ASSUMPTIONS["r"]
    return {
        "window": chk["window_measured_mm"],
        "rate_lo": r["range"][0], "rate_hi": r["range"][1],
        "turn_len": model.INPUTS["turn_len"]["value"],
        "grid_mm": [0, WIN], "bean_line_below_top_mm": BEAN_LINE, "room_below_bean_line_mm": WIN - BEAN_LINE,
        "pocket_mm": [POCKET, POCKET, FREE_D], "pouch_max_mm": POUCH_MAX,
        "pocket_margin_largest_bean_mm": chk["pocket_margin_largest_bean_mm"],
        "profile_root": ["root shows (day 2-4)", "grows down", "turned window: tip bends down again within about a day"],
        "evidence_912": {"rate_nominal_mm_day": r["value"], "rate_range_mm_day": list(r["range"]), "turn_at_mm": model.INPUTS["turn_len"]["value"]},
        "note": "window and pocket measured on the frame solid; rates from model.py (assumed, not measured). Model estimates, not bench-tested.",
    }


def features():
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "viewer coordinates: front face z = 0, window centre at the origin, x right, y up, z towards the viewer"}]
    F += [{"part": "frame", "feature": "window", "xyz": [0, 0, 0], "face": f"window {WIN:.0f} x {WIN:.0f} mm"},
          {"part": "frame", "feature": "grid_left_0", "xyz": [-WIN / 2, WIN / 2, 0], "face": "left grid 0 (window top edge)"},
          {"part": "frame", "feature": "grid_left_90", "xyz": [-WIN / 2, -WIN / 2, 0], "face": "left grid 90 (window bottom edge)"},
          {"part": "frame", "feature": "grid_bottom_0", "xyz": [-WIN / 2, -WIN / 2, 0], "face": "bottom grid 0 (left edge)"},
          {"part": "frame", "feature": "grid_bottom_90", "xyz": [WIN / 2, -WIN / 2, 0], "face": "bottom grid 90"},
          {"part": "frame", "feature": "bean_line", "xyz": [WIN / 2 + 5, WIN / 2 - BEAN_LINE, 0], "face": "cut line on the right lip and flange"},
          {"part": "frame", "feature": "up_arrow", "xyz": [0, WIN / 2 + 1.2 + ARROW_H / 2, 0], "face": "cut arrow, top lip"},
          {"part": "frame", "feature": "clip_flange", "xyz": [OUT / 2 + FLANGE_W / 2, 0, -PLATE_T / 2], "face": "right flange, clips slide up and down"},
          {"part": "frame", "feature": "pocket", "xyz": [0, 0, -PLATE_T - FREE_D / 2], "face": f"behind the window, {POCKET:.0f} x {POCKET:.0f} mm, {FREE_D:.0f} mm free depth"},
          {"part": "frame", "feature": "snap_grooves", "xyz": [POCKET / 2, 0, -(PLATE_T + FREE_D + BP_T / 2)], "face": "V grooves left and right inside the ring"},
          {"part": "back_plate", "feature": "finger_window", "xyz": [0, 0, -(PLATE_T + FREE_D + BP_T)], "face": "any lattice window; pull straight back"},
          {"part": "back_plate", "feature": "letter", "xyz": [-letter_xy(), letter_xy(), -(PLATE_T + FREE_D + BP_T)], "face": "letter M or S, back face, top corner on the viewer's left"},
          {"part": "clip", "feature": "pointer_tip", "xyz": [OUT / 2 + FLANGE_W + CLIP_CLEAR - CLIP_FRONT_L, "y of the mark", CLIP_JAW_T / 2], "face": "front jaw tip, at the window's right edge"},
          {"part": "clip", "feature": "digit", "xyz": [OUT / 2 + FLANGE_W + CLIP_CLEAR + CLIP_SPINE + CLIP_TAB_L / 2, "y of the mark + 3.6", -1.0], "face": "raised digit on the grip tab, faces up when the pointer jaw is in front, upright for a reader in front"},
          {"part": "stand", "feature": "slot", "xyz": [0, 0, STAND_BASE], "face": "any edge of the frame (bottom: upright; left: turned, left edge down)"},
          {"part": "eye", "feature": "reading_position", "xyz": [0, 0, 300], "face": "read the grid straight on, eye level with the root tip, about 30 cm away"}]
    return F


PART_INFO = {
    "frame": dict(name="window frame", role="front plate with a 90 x 90 mm window, cut grid in mm, a line every 2 mm (left 0-90 from the top, bottom 0-90 from the left), bean line 25 mm below the top edge, up arrow; ring wall makes the pocket 104 x 104 mm, 16 mm free depth; right flange for the clips",
                  load_path=True, marks=["grid lines 0.8 wide, 0.6 deep, every 2 mm, longer every 10 mm with a stencil number (3.6 mm tall)", "bean line", "up arrow 7 mm"],
                  print_face="front face (grid side) on the bed, pocket up", infill="15 %", walls=3, brim=False),
    "back_plate": dict(name="back plate", role="lattice plate that snaps into the back of the pocket and holds the pouch towards the window; any window is the finger hole",
                       load_path=True, marks=["letter M, 4 mm, cut 0.6 mm"], print_face="flat on the bed", infill="15 %", walls=3, brim=False),
    "back_plate_S": dict(name="S back plate", role="variant: snap bumps 0.15 mm smaller, for a back plate too tight to snap in",
                         load_path=True, marks=["letter S, 4 mm, cut 0.6 mm"], print_face="flat on the bed", infill="15 %", walls=3, brim=False),
    "clip": dict(name="day-marker clip", role="clips 1-7: slide along the frame's right flange, pointer jaw reaches the window edge, stays where left",
                 load_path=False, marks=["raised digit 1-7, 5 mm, 0.6 mm high, tab top"], print_face="flat on the bed (U shape), digit up", infill="15 %", walls=3, brim=False),
    "stand": dict(name="stand", role="slot that holds any edge of the frame: upright, or turned on its side",
                  load_path=True, marks=[], print_face="feet on the bed, slot up", infill="15 %", walls=3, brim=False),
}

PARTS = {"frame": frame, "back_plate": lambda: back_plate("M"), "back_plate_S": lambda: back_plate("S"), "stand": stand}
PARTS.update({f"clip_{n}": (lambda n=n: clip(n)) for n in range(1, 8)})
QTY = {"frame": 1, "back_plate": 1, "back_plate_S": 0, "stand": 1}
QTY.update({f"clip_{n}": 1 for n in range(1, 8)})
MINWALL = {"frame": RING_T, "back_plate": SNAP_BEAM_T, "back_plate_S": SNAP_BEAM_T, "clip": CLIP_BACK_T, "stand": STAND_WALL}
SETTINGS = {"layer_mm": 0.2, "wall_loops": 3, "top_layers": 5, "bottom_layers": 4, "infill": "15 %", "supports": "none",
            "brim": False, "watertight": "not needed: the cling-film pouch holds the water; no printed part touches standing water",
            "note": "model estimate, no slicer"}


def parts_json(shapes):
    out = []
    for k, info in PART_INFO.items():
        s = shapes["clip_1" if k == "clip" else k]
        bb = s.bounding_box()
        e = {"id": k, "name": info["name"], "qty": 7 if k == "clip" else QTY[k],
             "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
             "min_wall_mm": MINWALL[k], "role": info["role"], "load_path": info["load_path"], "small": False,
             "marks": info["marks"], "print_face": info["print_face"],
             "print_settings": dict(SETTINGS, infill=info["infill"], wall_loops=info["walls"], brim=info["brim"]),
             "solid_g_100pc": round(mass(s), 2)}
        if k == "clip":
            e["files"] = [f"clip_{n}" for n in range(1, 8)]
        out.append(e)
    return out


def notes_rows_by_settings():
    """after tools/cad_check.py and tools/notes_table.py: write the grams and hours of each row of print_notes.md with the
    same print-settings estimate as the episode total (notes_table.py prints stock-skin rows, which do not add up to it)."""
    import re
    d = json.load(open(os.path.join(HERE, "check_mesh.json")))
    st = d["summary"]["print_settings"]
    skin = (2 * (0.42 + 0.45 * (st["walls"] - 1)) + (st["top"] + st["bottom"]) * 0.2 / 2) / 3     # tools/cad_check.py settings_skin
    pn = os.path.join(HERE, "print_notes.md")
    t = open(pn, encoding="utf-8").read()
    g_sum = h_sum = 0.0
    for r in d["parts"]:
        vol, sk = r["volume_cm3"] * 1000, r["area_mm2"] * skin
        mm3 = min(vol, sk) + (vol - min(vol, sk)) * st["infill"] / 100
        g, h = mm3 * DENSITY, mm3 / 8 / 3600
        g_sum, h_sum = g_sum + g * r["qty_in_episode"], h_sum + h * r["qty_in_episode"]
        nm = os.path.basename(r["file"])[:-4]
        t, n = re.subn(rf"(\| `out/{nm}` \|.*\| 0\.20 mm \| )[^|]*\|[^|]*\|[^|]*\|", rf"\g<1>15 %, 3 walls | {g:.1f} | {h:.2f} |", t)
        assert n == 1, nm
        print(f"{nm}: {g:.2f} g {h:.3f} h")
    assert abs(g_sum - d["summary"]["total_grams"]) < 0.1, g_sum
    print(f"rows add up to {g_sum:.1f} g, {h_sum:.2f} h without the plate overhead")
    open(pn, "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    if "--notes" in sys.argv:
        notes_rows_by_settings()
        sys.exit(0)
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
    json.dump(parts_json(shapes), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    print("oracle:", o)
