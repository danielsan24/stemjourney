#!/usr/bin/env python3
"""DY-5 The Courtyard Glider: wing panels (LW-PLA set and PLA set), joiner S/M/L, clamp, caps 1/2/3, tail, fin,
tail holder, test strip (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-427, OpenVSPGlider, no licence:
idea only, a dense nose mass sets the balance point). No geometry, text or images copied; no outside dimension.
Run:  .venv/bin/python experiments/DY-5/cad/dy_5.py

Flight frame (used for the balance model, oracle and features): x along the skewer from the nose tip backwards (mm),
y across (span, + = left wing), z up; the skewer axis is y = z = 0.
Part files are exported in print orientation:
- wing panels, tail, fin, test strip: flat, skin on the bed, ribs and root block up.
- joiner: on its leading-edge face (the V profile lies on the bed, the chord is the print height).
- clamp and tail holder: on their side (flight y is the print height), so hooks, slots and the skewer bore print without
  supports (skewer bores are teardrops, 45-degree roof).
- caps: dome up, the socket opens on the bed face.

Design changes in stage 2A (run 7), against the stage-1 spec, to meet HUMAN_DIRECTIVES 25 (Q-042.3) for cap 2's glide:
  chord 80 -> 95 mm (wing area 0.0273 -> 0.0323 m2), tail slots -3 / 0 / +3 degrees (was -2 / 0 / +2), caps solid with a
  hidden void that sets the mass (no reliance on slicer infill), LW-PLA set is the default and the PLA set the fallback.
"""
import json
import math
import os
import random
import sys

from build123d import Align, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, Sphere, extrude, mirror

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "DY-5"))
from cadlib import export_part, stroke_text  # noqa: E402

PLA_RHO = 1.24e-3                 # g/mm3 PLA (project mass model)
LW_RHO = 0.60e-3                  # g/mm3 foamed LW-PLA as deposited (spec 7: density the round-2 6 g panels imply; model)
BAMBOO_RHO = 0.70e-3              # g/mm3 bamboo skewer (assumed, not measured)
MACHINE_VAR = 0.15                # +-0.15 printer variation used in the checks
BED_CH = 0.4                      # first-layer chamfer on bed-face bore edges
MARK_D = 0.6                      # every cut mark 0.6 mm deep
MARK_H = 4.0                      # mark height >= 3 mm
EPS = 0.01
TEAR_DEG = 40.0                   # teardrop roof: tangent 40 deg above the horizontal (overhang 40 < 45)

# ---- bought objects
SKEWER_D = (2.5, 4.0)             # wooden skewer allowed (spec: 2.5-4 mm; booklet asks 3-4 mm)
SKEWER_NOM = 3.5
SKEWER_LEN = 240.0                # adult cuts the skewer to 24 cm (card gauge)
BAND_FLAT = (40.0, 60.0)          # rubber band laid flat, 4-6 cm -> loop 80-120 mm
BAND_PATH = (90.0, 140.0)         # stage 1: hook-to-hook loop path over the joiner
BAND_G = 0.6                      # one band, g (assumed)
TAPE_T = 0.06                     # one turn of tape, thickness (assumed); the tape shim is the adjustable feature

# ---- skewer bores (all: location for a 4.0 skewer; thinner skewers take tape turns)
BOUGHT_CLEAR = 0.15               # +0.15 on any bore that receives a bought object
BORE_D = SKEWER_D[1] + BOUGHT_CLEAR   # 4.15 mm

# ---- wing (flat plate, segmented: left and right panel on a V joiner)
CHORD = 95.0                      # stage 2A: 80 -> 95 mm (glide rule)
PANEL_SPAN = 165.0                # each panel inside the 170 mm envelope (rule 28a)
SKIN = {"lw": 0.56, "pla": 0.40}  # single-perimeter flight skin (rule 26/28a, >= 0.4): LW 2 x 0.28 mm, PLA 2 x 0.20 mm
SPAR_W = {"lw": 1.2, "pla": 0.8}  # spar ridge width at 30 % chord
SPAR_H = {"lw": 3.0, "pla": 2.5}
RIB_W = {"lw": 0.8, "pla": 0.0}   # chordwise ribs (LW set only: PLA set is lightened, rule 28a mass limit)
RIB_H = 2.0
RIB_Y = (60.0, 110.0, 155.0)
SPAR_X = 0.30                     # spar and socket centre, fraction of chord
ARROW_X = 0.32                    # "the small arrow on the wing": cap 2's balance target

# ---- wing socket / joiner tongue (location fit; adjustable feature = joiner S / M / L)
SOCK_W = 10.30                    # socket opening along the chord
SOCK_T = 4.30                     # socket opening, thickness
SOCK_D = 22.0                     # socket depth (span)
SOCK_WALL = 1.2                   # socket side and floor walls (LW-PLA, not load-bearing in bending: the joiner carries it)
SOCK_ROOF = 1.6                   # roof: the 0.6 mm marks are cut into it, 1.0 mm stays
KEY = 2.0                         # chamfered corner (trailing-top) on socket and tongue: the wing fits one way only
TONGUE = {"S": 0.30, "M": 0.15, "L": 0.00}   # diametral clearance in the socket: S loose, M location, L snug (LW-PLA shrink)
TONGUE_LEN = 21.0                 # tongue length (socket depth - 1 mm)
DIHEDRAL = 6.0                    # degrees per side
J_CORE_SPAN = 22.0                # joiner centre block, span
J_CORE_CHORD = 12.0               # joiner centre block, chord (sits in the clamp saddle)
J_MARK_H = 5.0                    # joiner size letter (bigger: the S strokes keep >= 1.2 mm between them)
J_CORE_H = 7.0                    # joiner centre block, height

# ---- clamp (slides on the skewer; saddle for the joiner; two band hooks)
CLAMP_W = 10.0                    # across (flight y) = print height
BODY_L = 26.0                     # body along the skewer
BODY_ZB, BODY_ZT = -8.0, 4.0      # hook-arm bottom / body top (skewer axis z = 0)
SADDLE_CLEAR = 0.30               # joiner centre block in the saddle: free (+0.35 nominal would rattle; 0.30 at mid-tolerance)
SADDLE_WALL = 2.0
SADDLE_H = 5.0                    # saddle walls rise above the body top
HOOK_X = 28.5                     # hook lips at x = +-HOOK_X from the clamp centre (sets the band path)
HOOK_Z = -6.0                     # band seat on the hook arms (below the skewer)
HOOK_ARM = 2.4                    # hook arm thickness (load-bearing >= 1.6)
HOOK_LIP = 3.0                    # lip rises above the band seat; its top stays under the skewer
SKEWER_GAP = 0.9                  # lip top to the underside of a 4 mm skewer (free)

# ---- caps (same outside, mass set by a hidden void; printed solid, 100 % infill)
CAP_R = 14.0                      # blunt nose radius (>= 12 mm, rule 28a)
CAP_L = 32.0
CAP_SOCK = 20.0                   # skewer socket depth
CAP_WALL = 1.2                    # wall around the void (outside, socket tube, bottom)
DOT_D = 3.0                       # embossed dot diameter
DOT_H = 0.8
DOT_Z = 9.0                       # dot ring height above the cap's back face
DOT_STEP = 26.0                   # degrees between dots

# ---- tail holder (on the skewer's back end; tail slots -3/0/+3 deg; fin slot)
TH_SOCK = 15.0                    # skewer socket depth
TAB_T = 2.0                       # tail and fin tab thickness
SLOT_CLEAR = 0.20                 # tab in slot: location +0.20
SLOT_W = TAB_T + SLOT_CLEAR
TAIL_SLOT_DEG = (-3.0, 0.0, 3.0)  # stage 2A: +-3 deg (was +-2): the grown-up's trim range
TAIL_SLOT_Z = (3.5, 8.0, 12.5)
TAIL_SLOT_X = (15.0, 34.0)        # slot length along the skewer
FIN_SLOT_DEPTH = 5.5
TH_W = 7.0                       # holder width (flight y) = print height
TH_TOP = 21.5
TH_R = 4.5                        # socket body half-height round the skewer bore (wall 2.4 at a 4.15 bore)
TH_WEB = 1.6                      # web under the lowest tail slot (load-bearing)

# ---- tail and fin
TAIL_SPAN, TAIL_CHORD = 110.0, 45.0
FIN_L, FIN_H = 50.0, 45.0
TAB_L = 18.0
TAB_WIDE = 10.0                   # tail tab width (across, >= TH_W so the tab fills the slot)
FIN_TAB_H = FIN_SLOT_DEPTH + 1.0
TAB_RAIL = 1.6                    # PLA-set tab frame rail (load-bearing)

# ---- test strip
STRIP = (100.0, 20.0, 15.0)
STRIP_WALL = 0.45

# ---- layout along the skewer
SKEWER_X0 = CAP_L - CAP_SOCK      # skewer front end 12 mm behind the nose tip
TH_X0 = SKEWER_X0 + SKEWER_LEN - TH_SOCK   # tail holder front face


def side(pts, w):
    """Profile in the flight x-z plane extruded +-w/2 along y."""
    return Pos(0, w / 2, 0) * (Rot(90, 0, 0) * extrude(Polygon(*pts, align=None), w))


def teardrop_x(x0, x1, d):
    """Bore along x (x0..x1) of diameter d with a pointed roof towards +y (print up for parts printed on their side).
    The roof lines are tangent to the bore at TEAR_DEG above the horizontal, so no face overhangs more than TEAR_DEG."""
    L, r = x1 - x0, d / 2
    cyl = Pos((x0 + x1) / 2, 0, 0) * (Rot(0, 90, 0) * Cylinder(r, L))
    a = math.radians(TEAR_DEG)
    h = r / math.sin(a)
    roof = Pos(x0, 0, 0) * (Rot(0, 90, 0) * extrude(Polygon((0, 0), (r * math.cos(a), r * math.sin(a)), (0, h), (-r * math.cos(a), r * math.sin(a)), align=None), L))
    return cyl + roof


# ============================================================ parts
def wing(setname="lw", hand="l"):
    """Print frame: x chordwise (LE at 0), y spanwise (root at 0), skin on the bed z = 0."""
    t = SKIN[setname]
    w = Box(CHORD, PANEL_SPAN, t, align=(Align.MIN, Align.MIN, Align.MIN))
    xs = SPAR_X * CHORD
    w += Pos(xs, (PANEL_SPAN + SOCK_D) / 2, 0) * Box(SPAR_W[setname], PANEL_SPAN - SOCK_D - 2, SPAR_H[setname], align=(Align.CENTER, Align.CENTER, Align.MIN))
    if RIB_W[setname]:
        for y in RIB_Y:
            w += Pos(CHORD / 2, y, 0) * Box(CHORD - 6, RIB_W[setname], RIB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    bw, bh = SOCK_W + 2 * SOCK_WALL, SOCK_T + SOCK_WALL + SOCK_ROOF
    w += Pos(xs, 0, 0) * Box(bw, SOCK_D + 2, bh, align=(Align.CENTER, Align.MIN, Align.MIN))
    cav = Pos(xs, -1, SOCK_WALL) * Box(SOCK_W, SOCK_D + 1, SOCK_T, align=(Align.CENTER, Align.MIN, Align.MIN))
    # key: fill the trailing-top corner of the socket (45-degree underside, prints without support)
    k = Pos(xs + SOCK_W / 2, -1, SOCK_WALL + SOCK_T) * (Rot(-90, 0, 0) * extrude(Polygon((0, 0), (-KEY, 0), (0, KEY), align=None), SOCK_D + 1))
    cav -= k
    w -= cav
    if hand == "r":   # mirror image, root still at y = 0 (marks are cut after the mirror so they read right)
        w = mirror(w, Plane.XZ)
        w = Pos(0, 0, 0) * w
    sgn = 1 if hand == "l" else -1
    # marks on the root block roof: the arrow (its tip on the chord line ARROW_X) and the hand letter
    ztop = bh
    ax = ARROW_X * CHORD
    arrow = Pos(ax, 0, ztop - MARK_D) * extrude(Polygon((0, sgn * (18.5 + MARK_H)), (-2.6, sgn * 18.5), (2.6, sgn * 18.5), align=None), MARK_D + 1)
    stem = Pos(ax, sgn * 14.5, ztop - MARK_D) * Box(0.9, 5.0, MARK_D + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    lab = Pos(ax, sgn * 7.0, ztop - MARK_D) * extrude(stroke_text(hand.upper(), height=MARK_H), MARK_D + 1)
    w -= arrow + stem + lab
    if hand == "r":
        w = Pos(0, PANEL_SPAN, 0) * w
    return w


def joiner(v="M"):
    """V joiner in the flight y-z plane (span, height), extruded along the chord; print: flight x up."""
    tw = SOCK_W - TONGUE[v]
    tt = SOCK_T - TONGUE[v]
    k = KEY + TONGUE[v] / 2

    def tongue(sgn):
        prof = Polygon((0, -tt / 2), (TONGUE_LEN, -tt / 2), (TONGUE_LEN, tt / 2), (0, tt / 2), align=None)
        t = extrude(prof, tw)                       # x-y profile (span, height), extruded along print z = chord
        # key: chamfer the trailing-top edge (print top, flight z top)
        t -= Pos(0, tt / 2, tw) * (Rot(0, 90, 0) * extrude(Polygon((0, 0), (k, 0), (0, -k), align=None), TONGUE_LEN))
        t = Rot(0, 0, sgn * DIHEDRAL) * t
        return Pos(sgn * (J_CORE_SPAN / 2 - 1.0), 0, 0) * t if sgn > 0 else Pos(-J_CORE_SPAN / 2 + 1.0, 0, 0) * mirror(t, Plane.YZ)
    core = Pos(0, 0, 0) * Box(J_CORE_SPAN, J_CORE_H, J_CORE_CHORD, align=(Align.CENTER, Align.CENTER, Align.MIN))
    j = core + tongue(1) + tongue(-1)
    j -= Pos(0, J_CORE_H / 2 - MARK_D, J_CORE_CHORD / 2) * (Rot(-90, 0, 0) * extrude(stroke_text(v, height=J_MARK_H), MARK_D + 1))
    return j


def clamp():
    """Flight frame (x along the skewer, clamp centre x = 0); exported rotated so flight y is the print height."""
    sg = J_CORE_CHORD + SADDLE_CLEAR
    hx, za, lip = HOOK_X, HOOK_Z, HOOK_LIP
    pts = [(-hx - HOOK_ARM, BODY_ZB), (-hx - HOOK_ARM, za + lip), (-hx, za + lip), (-hx, za),
           (-BODY_L / 2, za), (-BODY_L / 2, BODY_ZT),
           (-sg / 2 - SADDLE_WALL, BODY_ZT), (-sg / 2 - SADDLE_WALL, BODY_ZT + SADDLE_H), (-sg / 2, BODY_ZT + SADDLE_H), (-sg / 2, BODY_ZT),
           (sg / 2, BODY_ZT), (sg / 2, BODY_ZT + SADDLE_H), (sg / 2 + SADDLE_WALL, BODY_ZT + SADDLE_H), (sg / 2 + SADDLE_WALL, BODY_ZT),
           (BODY_L / 2, BODY_ZT), (BODY_L / 2, za), (hx, za), (hx, za + lip), (hx + HOOK_ARM, za + lip), (hx + HOOK_ARM, BODY_ZB)]
    c = side(pts, CLAMP_W)
    c -= teardrop_x(-BODY_L / 2 - 1, BODY_L / 2 + 1, BORE_D)
    return c


def cap(n):
    """Print frame: socket face on the bed (z = 0), dome up; the nose tip at z = CAP_L."""
    zc = CAP_L - CAP_R
    c = Cylinder(CAP_R, zc, align=(Align.CENTER, Align.CENTER, Align.MIN)) + Pos(0, 0, zc) * Sphere(CAP_R)
    c -= Cylinder(BORE_D / 2, CAP_SOCK, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c -= Cone(BORE_D / 2 + BED_CH, BORE_D / 2, BED_CH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c -= Pos(0, 0, CAP_SOCK) * Cone(BORE_D / 2, 0.01, BORE_D / 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    L = CAP_VOID[n]
    if L > 0:   # annular pocket round the socket tube, open on the back face (bed), 45-degree roof
        ro, ri = CAP_R - CAP_WALL, BORE_D / 2 + CAP_WALL
        z0 = 0.0
        v = Pos(0, 0, z0) * Cylinder(ro, L, align=(Align.CENTER, Align.CENTER, Align.MIN))
        v += Pos(0, 0, z0 + L) * Cone(ro, ri, ro - ri, align=(Align.CENTER, Align.CENTER, Align.MIN))
        v -= Cylinder(ri, CAP_L, align=(Align.CENTER, Align.CENTER, Align.MIN))
        c -= v
    # dots raised on the side (diamond bumps: 45-degree undersides, no support), on a ring at DOT_Z
    for i in range(n):
        a = -DOT_STEP * (n - 1) / 2 + DOT_STEP * i
        bump = Pos(CAP_R - 0.4, 0, DOT_Z) * (Rot(45, 0, 0) * Box(DOT_H + 0.4, DOT_D / math.sqrt(2), DOT_D / math.sqrt(2), align=(Align.MIN, Align.CENTER, Align.CENTER)))
        c += Rot(0, 0, a) * bump
    return c


def tail_holder():
    """Flight frame, front face at x = 0 (skewer socket), exported on its side."""
    x1 = TAIL_SLOT_X[1] + 3.0
    zb = TAIL_SLOT_Z[0] - SLOT_W / 2 - 0.5 - TH_WEB    # behind the socket the bottom rises to one web under slot 1
    pts = [(0, -TH_R), (TH_SOCK + TH_WEB, -TH_R), (TH_SOCK + TH_WEB + 3, zb), (x1, zb), (x1, TH_TOP), (TAIL_SLOT_X[0] - 2, TH_TOP),
           (TAIL_SLOT_X[0] - 10, TH_R), (0, TH_R)]
    h = side(pts, TH_W)
    h -= teardrop_x(-1, TH_SOCK, BORE_D)
    xm = sum(TAIL_SLOT_X) / 2
    for deg, z in zip(TAIL_SLOT_DEG, TAIL_SLOT_Z):
        h -= Pos(xm, 0, z) * (Rot(0, -deg, 0) * Box(TAIL_SLOT_X[1] - TAIL_SLOT_X[0], TH_W + 2, SLOT_W))
    h -= Pos(xm, 0, TH_TOP - FIN_SLOT_DEPTH / 2 + 0.5) * Box(TAIL_SLOT_X[1] - TAIL_SLOT_X[0], SLOT_W, FIN_SLOT_DEPTH + 1)
    return h


def tail(setname="lw"):
    t = SKIN[setname]
    p = Box(TAIL_CHORD, TAIL_SPAN, t, align=(Align.MIN, Align.CENTER, Align.MIN))
    p += Pos(TAIL_CHORD * 0.3, 0, 0) * Box(SPAR_W[setname], TAIL_SPAN - 4, 1.2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p += Pos(TAIL_CHORD / 2, 0, 0) * Box(TAB_L, TAB_WIDE, TAB_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if setname == "pla":   # PLA set: the tab is an open frame (same outside, rule 28a mass limit)
        p -= Pos(TAIL_CHORD / 2, 0, t) * Box(TAB_L - 2 * TAB_RAIL, TAB_WIDE - 2 * TAB_RAIL, TAB_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


def fin(setname="lw"):
    t = SKIN[setname]
    p = extrude(Polygon((0, 0), (FIN_L, 0), (FIN_L, FIN_H), (FIN_L - 18, FIN_H), align=None), t)
    p += Pos(FIN_L / 2, 0, 0) * Box(TAB_L, FIN_TAB_H, TAB_T, align=(Align.CENTER, Align.MIN, Align.MIN))
    if setname == "pla":
        p -= Pos(FIN_L / 2, TAB_RAIL, t) * Box(TAB_L - 2 * TAB_RAIL, FIN_TAB_H - 2 * TAB_RAIL, TAB_T, align=(Align.CENTER, Align.MIN, Align.MIN))
    p += Pos(FIN_L - 6, FIN_H / 2, 0) * Box(SPAR_W[setname], FIN_H - 4, 1.2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


def flow_strip():
    a, b, c = STRIP
    return Box(a, b, c, align=(Align.MIN, Align.MIN, Align.MIN)) - Pos(STRIP_WALL, STRIP_WALL, 0) * Box(a - 2 * STRIP_WALL, b - 2 * STRIP_WALL, c + 1, align=(Align.MIN, Align.MIN, Align.MIN))


CAP_VOID = {1: 0.0, 2: 0.0, 3: 0.0}   # set by solve_caps()


# ============================================================ balance model (flight frame)
def printed_mass(shape, rho, infill=None, skin=0.85):
    """Mass and centroid x (shape frame). infill None = solid (100 % infill or a flight skin). Else the project volume
    model: a skin of `skin` mm over the surface, the rest at the infill fraction (centroid taken as the solid's)."""
    vol, area = shape.volume, shape.area
    if infill is not None:
        sk = min(vol, area * skin)
        vol = sk + (vol - sk) * infill
    c = shape.center()
    return vol * rho, c


HW_INFILL = 0.15                  # clamp, joiner, tail holder: stock 15 %, 2 walls


def airframe(setname="lw", skewer_d=SKEWER_NOM):
    """[(name, mass g, x of its centre of mass in the flight frame)], without the cap; the wing LE position follows
    from the clamp centre xc (solved)."""
    t_hold = tail_holder()
    m_th, c_th = printed_mass(t_hold, PLA_RHO, HW_INFILL)
    m_cl, _ = printed_mass(clamp(), PLA_RHO, HW_INFILL)
    m_jo, _ = printed_mass(joiner("M"), PLA_RHO, HW_INFILL)
    rho = LW_RHO if setname == "lw" else PLA_RHO
    wl = wing(setname, "l")
    m_w, c_w = printed_mass(wl, rho)
    m_t, c_t = printed_mass(tail(setname), rho)
    m_f, c_f = printed_mass(fin(setname), rho)
    m_sk = math.pi * (skewer_d / 2) ** 2 * SKEWER_LEN * BAMBOO_RHO
    tail_x = TH_X0 + (TAIL_SLOT_X[0] + TAIL_SLOT_X[1]) / 2 - TAB_L / 2 - (TAIL_CHORD - TAB_L) / 2   # tail LE
    return {"skewer": (m_sk, SKEWER_X0 + SKEWER_LEN / 2), "tail_holder": (m_th, TH_X0 + c_th.X),
            "tail": (m_t, tail_x + c_t.X), "fin": (m_f, tail_x + c_f.X),
            "clamp": (m_cl, None), "joiner": (m_jo, None), "band": (BAND_G, None),
            "wings": (2 * m_w, ("wing", c_w.X))}


def cap_mass(n=None, void=None):
    c = cap(n) if void is None else None
    if void is not None:
        old = CAP_VOID.get(0)
        CAP_VOID[0] = void
        c = cap(0)
    m, cc = printed_mass(c, PLA_RHO)
    return m, CAP_L - cc.Z          # flight x of the cap's centre of mass (nose tip at x = 0)


LE_FROM_CLAMP = -(J_CORE_CHORD / 2) - SPAR_X * CHORD + (SOCK_W - TONGUE["M"]) / 2   # wing LE relative to the clamp centre


def balance(af, xc, cap_m, cap_x, extra=()):
    le = xc + LE_FROM_CLAMP
    M = cap_m
    S = cap_m * cap_x
    for k, (m, x) in af.items():
        if x is None:
            x = xc
        elif isinstance(x, tuple):
            x = le + x[1]
        M += m
        S += m * x
    for m, x in extra:
        M += m
        S += m * x
    return (S / M - le) / CHORD, M


def solve_x(f, lo, hi, target):
    for _ in range(60):
        mid = (lo + hi) / 2
        if (f(mid) - target) * (f(lo) - target) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


VOID_MAX = CAP_L - CAP_R + (CAP_R - CAP_WALL) - (CAP_R - CAP_WALL - BORE_D / 2 - CAP_WALL) - CAP_WALL - 2.0   # pocket roof >= CAP_WALL under the dome
TARGET = {1: 0.50, 2: 0.32, 3: 0.12}   # cap 1's 0.50 is not reachable (see solve_caps); cap 2 0.30 -> 0.32 (glide rule)


def cap_table():
    """mass and centroid of a cap for a grid of void lengths (void 0 = solid)."""
    rows = []
    for i in range(0, 41):
        L = VOID_MAX * i / 40
        CAP_VOID[0] = L
        rows.append((L,) + cap_mass(0))
    return rows


def solve_caps():
    """Cap 3 = solid (the heaviest the shared outside allows): the LW-set clamp position xc puts its balance at 0.12.
    Cap 1 = the largest void (the lightest cap): its balance is wherever that lands (0.43, the physical limit of the
    shared outside; the stage-1 0.50 needs a lighter cap than a 1.2 mm shell). Cap 2 gets the void that puts its balance
    at 0.30. The PLA set gets its own clamp position, cap 2 at 0.30."""
    af = airframe("lw")
    CAP_VOID[3] = 0.0
    CAP_VOID[1] = round(VOID_MAX, 2)
    m3, x3 = cap_mass(3)
    xc = solve_x(lambda x: balance(af, x, m3, x3)[0], 40.0, 220.0, TARGET[3])

    def g(L):
        CAP_VOID[0] = L
        return balance(af, xc, *cap_mass(0))[0]
    CAP_VOID[2] = round(solve_x(g, 0.0, VOID_MAX, TARGET[2]), 2)
    afp = airframe("pla")
    m2, x2 = cap_mass(2)
    xp = solve_x(lambda x: balance(afp, x, m2, x2)[0], 40.0, 220.0, TARGET[2])
    return xc, xp


# ============================================================ glide model (experiments/DY-5/model.py with the as-built numbers)
def flight_numbers(xc_lw, xc_pla):
    out = {}
    for setname, xc in (("lw", xc_lw), ("pla", xc_pla)):
        af = airframe(setname)
        d = {}
        for n in (1, 2, 3):
            m, x = cap_mass(n)
            cg, M = balance(af, xc, m, x)
            d[n] = {"cap_g": round(m, 2), "cg_chord": round(cg, 3), "flight_g": round(M, 1)}
        cg_t, M_t = balance(af, xc, *cap_mass(3), extra=[(1.0, 6.0)])
        d["3t"] = {"cg_chord": round(cg_t, 3), "flight_g": round(M_t, 1)}
        out[setname] = d
    return out


def run_model(fn, n_homes=2000, seed=20261210):
    import model as MD
    S = 2 * PANEL_SPAN * CHORD * 1e-6 + J_CORE_SPAN * CHORD * 1e-6 * 0.4
    MD.INPUTS["S"]["value"] = round(S, 4)
    MD.SLOT_STEP = 0.025 * 3.0 / 2.0          # Cm0 per tail slot: 0.025 per 2 deg in stage 1 -> 3 deg slots
    for n in (1, 2, 3):
        MD.CG[n] = fn["lw"][n]["cg_chord"]
        MD.MASS_LW[n] = fn["lw"][n]["flight_g"]
        MD.MASS_PLA[n] = fn["pla"][n]["flight_g"]
    cg_pla = {n: fn["pla"][n]["cg_chord"] for n in (1, 2, 3)}
    rng = random.Random(seed)
    res = {}
    for setname in ("lw", "pla"):
        cnt = {"cap3_dives": 0, "cap3_tape_dives": 0, "cap2_glides": 0, "cap1_swoops": 0, "cap2_dives": 0, "cap2_swoops": 0}
        for _ in range(n_homes):
            p = {k: v["value"] for k, v in MD.INPUTS.items()}
            p["pla"] = 1.0 if setname == "pla" else 0.0
            for k, a in MD.ASSUMPTIONS.items():
                p[k] = rng.uniform(*a["range"])
            if setname == "pla":
                saved = dict(MD.CG)
                MD.CG.update(cg_pla)
            s3 = MD.shape_and_distance(dict(p, cap=3.0))[0]
            s3t = MD.shape_and_distance(dict(p, cap=3.0, tape_g=1.0))[0]
            s2 = MD.shape_and_distance(dict(p, cap=2.0))[0]
            s1 = MD.shape_and_distance(dict(p, cap=1.0))[0]
            if setname == "pla":
                MD.CG.clear()
                MD.CG.update(saved)
            cnt["cap3_dives"] += s3 == "dive"
            cnt["cap3_tape_dives"] += s3t == "dive"
            cnt["cap2_glides"] += s2 == "glide"
            cnt["cap2_dives"] += s2 == "dive"
            cnt["cap2_swoops"] += s2 == "swoop"
            cnt["cap1_swoops"] += s1 == "swoop"
        res[setname] = {k: round(100.0 * v / n_homes, 1) for k, v in cnt.items()}
    nom = {}
    for setname in ("lw", "pla"):
        p0 = {k: v["value"] for k, v in MD.INPUTS.items()}
        p0.update({k: a["value"] for k, a in MD.ASSUMPTIONS.items()})
        p0["pla"] = 1.0 if setname == "pla" else 0.0
        if setname == "pla":
            saved = dict(MD.CG)
            MD.CG.update(cg_pla)
        nom[setname] = {f"cap{c}" + ("_tape" if t else ""): [MD.shape_and_distance(dict(p0, cap=float(c), tape_g=float(t)))[0],
                                                             round(MD.shape_and_distance(dict(p0, cap=float(c), tape_g=float(t)))[1], 2)]
                        for c, t in ((1, 0), (2, 0), (3, 0), (3, 1))}
        if setname == "pla":
            MD.CG.clear()
            MD.CG.update(saved)
    return res, nom, S


# ============================================================ checks
def band_loop(hx=HOOK_X):
    """Loop length of a band hooked on both hooks and stretched over the joiner centre block (both strands over the top):
    2 x (hook seat -> top front corner of the block -> top back corner -> other hook seat)."""
    ztop = BODY_ZT + J_CORE_H                 # joiner block top (it sits on the clamp body top)
    cx = J_CORE_CHORD / 2
    one = 2 * math.hypot(hx - cx, ztop - HOOK_Z) + 2 * cx
    return 2 * one


def assembly_checks():
    res = {}
    fits = []
    # 1. mating pairs at nominal and +-0.15
    for v, cl in TONGUE.items():
        for var in (-MACHINE_VAR, 0.0, MACHINE_VAR):
            gap = cl + var                    # socket printed var larger/smaller
            fits.append({"joint": f"tongue {v} in wing socket", "clearance_mm": round(gap, 3), "at": var})
        assert cl + MACHINE_VAR <= 0.5 and cl >= 0.0
    assert TONGUE["M"] == 0.15 and abs(TONGUE["S"] - TONGUE["M"] - 0.15) < 1e-9 and abs(TONGUE["M"] - TONGUE["L"] - 0.15) < 1e-9
    for d in SKEWER_D:
        assert BORE_D - d >= BOUGHT_CLEAR - 1e-9, "every allowed skewer enters the bore"
    res["tape_turns"] = {f"{d} mm skewer": math.ceil((BORE_D - d) / 2 / TAPE_T - 0.5) for d in (3.0, 3.5, 4.0)}
    assert SLOT_W - TAB_T - MACHINE_VAR >= 0.0, "tab enters a slot printed 0.15 tight"
    assert SADDLE_CLEAR - MACHINE_VAR >= 0.0, "joiner block enters a saddle printed 0.15 tight"
    res["fits"] = fits
    # 2. holes on the exported solids
    from build123d import Vector
    c = clamp()
    assert not c.is_inside(Vector(0, 0, 0)), "clamp bore open"
    assert HOOK_Z + HOOK_LIP + SKEWER_GAP <= -SKEWER_D[1] / 2 + 1e-9, "hook lips stay under the skewer"
    th = tail_holder()
    assert not th.is_inside(Vector(5, 0, 0)), "tail holder socket open"
    xm = sum(TAIL_SLOT_X) / 2
    for z in TAIL_SLOT_Z:
        assert not th.is_inside(Vector(xm, 0, z)), f"tail slot at z {z} open"
    assert not th.is_inside(Vector(xm, 0, TH_TOP - 1)), "fin slot open"
    for n in (1, 2, 3):
        cp = cap(n)
        assert not cp.is_inside(Vector(0, 0, CAP_SOCK - 2)), "cap socket open"
        assert cp.is_inside(Vector(0, 0, CAP_L - 1)), "cap nose solid"
    for hand in ("l", "r"):
        w = wing("lw", hand)
        yroot = 5.0 if hand == "l" else PANEL_SPAN - 5.0
        assert not w.is_inside(Vector(SPAR_X * CHORD, yroot, SOCK_WALL + SOCK_T / 2)), "wing socket open"
    # web between tail slots (worst: the tilted ends)
    half = (TAIL_SLOT_X[1] - TAIL_SLOT_X[0]) / 2
    webs = []
    for (d0, z0), (d1, z1) in zip(zip(TAIL_SLOT_DEG, TAIL_SLOT_Z), list(zip(TAIL_SLOT_DEG, TAIL_SLOT_Z))[1:]):
        for sgn in (-1, 1):
            za = z0 + sgn * half * math.tan(math.radians(d0)) + SLOT_W / 2
            zb = z1 + sgn * half * math.tan(math.radians(d1)) - SLOT_W / 2
            webs.append(round(zb - za, 2))
    res["tail_slot_webs_mm"] = webs
    assert min(webs) >= 1.6, webs
    fin_floor = TH_TOP - FIN_SLOT_DEPTH
    top_slot = TAIL_SLOT_Z[2] + half * math.tan(math.radians(abs(TAIL_SLOT_DEG[2]))) + SLOT_W / 2
    res["fin_slot_to_top_tail_slot_mm"] = round(fin_floor - top_slot, 2)
    assert fin_floor - top_slot >= 1.6
    # 3. posed: joiner block in the saddle, tongues clear the hooks and the clamp
    sg = J_CORE_CHORD + SADDLE_CLEAR
    assert sg > J_CORE_CHORD
    res["joiner_in_saddle_gap_mm"] = SADDLE_CLEAR
    jo = Rot(-90, 0, 0) * joiner("M")          # posed check in a common frame: print z (chord) -> flight -y ... volume test
    cl_posed = clamp()
    j_posed = Pos(-J_CORE_CHORD / 2, 0, BODY_ZT + J_CORE_H / 2) * (Rot(0, 0, 0) * (Rot(90, 0, 90) * joiner("M")))
    inter = (cl_posed & j_posed).volume
    res["posed_joiner_clamp_overlap_mm3"] = round(inter, 3)
    assert inter < 1.0, inter
    # 5. band path
    loop = band_loop()
    res["band_loop_mm"] = round(loop, 1)
    res["band_stretch"] = {f"{int(b)} mm band": round(loop / (2 * b), 2) for b in BAND_FLAT}
    assert BAND_PATH[0] <= loop <= BAND_PATH[1], loop
    assert loop / (2 * BAND_FLAT[1]) >= 1.1 and loop / (2 * BAND_FLAT[0]) <= 1.8
    # 7. mass sanity is in check_mesh; rule 28a: PLA panel <= 1.5 x LW panel, PLA tail+fin <= 1.5 x LW
    m_lw = printed_mass(wing("lw", "l"), LW_RHO)[0]
    m_pla = printed_mass(wing("pla", "l"), PLA_RHO)[0]
    t_lw = printed_mass(tail("lw"), LW_RHO)[0] + printed_mass(fin("lw"), LW_RHO)[0]
    t_pla = printed_mass(tail("pla"), PLA_RHO)[0] + printed_mass(fin("pla"), PLA_RHO)[0]
    res["rule_28a_mass_ratio"] = {"wing_panel": round(m_pla / m_lw, 2), "tail_and_fin": round(t_pla / t_lw, 2),
                                  "wing_panel_g": [round(m_lw, 1), round(m_pla, 1)], "tail_and_fin_g": [round(t_lw, 1), round(t_pla, 1)]}
    assert m_pla <= 1.5 * m_lw and t_pla <= 1.5 * t_lw, res["rule_28a_mass_ratio"]
    assert CAP_R >= 12.0, "blunt nose radius (rule 28a)"
    # 8. raised loads: none (hand-launched glider). Retention
    res["retention"] = ("cap: push fit on the taped skewer end; clamp: tape shim on the skewer under the clamp (push fit); wing: band over the joiner "
                        "(pops off in a crash by design); tail and fin: tab in slot plus one turn of tape round the holder")
    res["undo_by_fingers"] = "everything pulls off by hand; nothing is glued"
    return res


def oracle(xc, xp, fn, homes, nom, S):
    le = xc + LE_FROM_CLAMP
    lep = xp + LE_FROM_CLAMP
    o = {
        "mass_lw": 38, "mass_pla": 47,
        "c3": 4, "c2": 7, "skewer_len": 24,
        "note": "model estimates (experiments/DY-5/cad/dy_5.py with experiments/DY-5/model.py); not bench-tested, nothing printed",
        "balance_chord": {s: {f"cap {n}": fn[s][n]["cg_chord"] for n in (1, 2, 3)} | {"cap 3 + 1 g tape": fn[s]["3t"]["cg_chord"]} for s in ("lw", "pla")},
        "cap_g": {f"cap {n}": fn["lw"][n]["cap_g"] for n in (1, 2, 3)},
        "cap_void_mm": {f"cap {n}": CAP_VOID[n] for n in (1, 2, 3)},
        "flight_g": {s: {f"cap {n}": fn[s][n]["flight_g"] for n in (1, 2, 3)} for s in ("lw", "pla")},
        "wing_area_m2": round(S, 4), "chord_mm": CHORD, "span_mm": round(2 * PANEL_SPAN + J_CORE_SPAN, 0),
        "clamp_centre_from_nose_tip_mm": {"lw": round(xc, 1), "pla": round(xp, 1)},
        "clamp_front_from_nose_tip_mm": {"lw": round(xc - BODY_L / 2, 1), "pla": round(xp - BODY_L / 2, 1)},
        "wing_front_edge_from_nose_tip_mm": {"lw": round(le, 1), "pla": round(lep, 1)},
        "balance_arrow_chord": ARROW_X,
        "simulated_homes_pct": homes,
        "nominal_flights": nom,
        "tail_slots_deg": list(TAIL_SLOT_DEG),
        "band_loop_mm": round(band_loop(), 1),
        "rule_HD25": {s: {"cap 1 swoops": homes[s]["cap1_swoops"], "cap 2 glides": homes[s]["cap2_glides"], "cap 3 dives": homes[s]["cap3_dives"],
                          "meets_two_thirds": min(homes[s]["cap1_swoops"], homes[s]["cap2_glides"], homes[s]["cap3_dives"]) >= 66.7,
                          "not_visible_under_5pct": 100 - min(homes[s]["cap1_swoops"], homes[s]["cap2_glides"], homes[s]["cap3_dives"]) < 5.0}
                      for s in ("lw", "pla")},
        "profile_cap1": ["dip", "nose up", "slow", "drop", "nose up again"],
        "profile_cap2": ["dip", "smooth glide", "belly landing"],
        "profile_cap3": ["nose down", "fast", "nose-first into the ground"],
    }
    return o


def distances(fn, n_homes=2000, seed=7):
    """p05-p95 landing distance per cap over simulated homes (LW set), for What to expect."""
    import model as MD
    rng = random.Random(seed)
    out = {1: [], 2: [], 3: []}
    for _ in range(n_homes):
        p = {k: v["value"] for k, v in MD.INPUTS.items()}
        for k, a in MD.ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        for c in (1, 2, 3):
            s, d = MD.shape_and_distance(dict(p, cap=float(c)))
            out[c].append(d)
    q = {}
    for c, v in out.items():
        v.sort()
        q[f"cap {c}"] = [round(v[int(0.05 * len(v))], 1), round(v[int(0.95 * len(v))], 1)]
    return q


PARTS = {
    "flow_strip": (flow_strip, "lw"), "wing_l": (lambda: wing("lw", "l"), "lw"), "wing_r": (lambda: wing("lw", "r"), "lw"),
    "tail": (lambda: tail("lw"), "lw"), "fin": (lambda: fin("lw"), "lw"),
    "wing_l_pla": (lambda: wing("pla", "l"), "pla"), "wing_r_pla": (lambda: wing("pla", "r"), "pla"),
    "tail_pla": (lambda: tail("pla"), "pla"), "fin_pla": (lambda: fin("pla"), "pla"),
    "joiner": (lambda: joiner("M"), "hw"), "joiner_S": (lambda: joiner("S"), "hw"), "joiner_L": (lambda: joiner("L"), "hw"),
    "clamp": (lambda: Rot(90, 0, 0) * clamp(), "hw"), "tail_holder": (lambda: Rot(90, 0, 0) * tail_holder(), "hw"),
    "cap_1": (lambda: cap(1), "cap"), "cap_2": (lambda: cap(2), "cap"), "cap_3": (lambda: cap(3), "cap"),
}


def to_bed(p):
    bb = p.bounding_box()
    return Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * p


def features(xc, xp):
    le = xc + LE_FROM_CLAMP
    f = [
        {"part": "wing_l", "feature": "balance_arrow_tip", "xyz": [ARROW_X * CHORD, 18.5 + MARK_H, SOCK_WALL + SOCK_T + SOCK_ROOF], "face": "root block top (print frame): arrow tip on the 32 % chord line; the fingertip goes under the wing on this line"},
        {"part": "wing_l", "feature": "socket_mouth", "xyz": [SPAR_X * CHORD, 0.0, SOCK_WALL + SOCK_T / 2], "face": "root face; the joiner tongue goes in here, chamfered corner trailing-top"},
        {"part": "wing_l", "feature": "letter_L", "xyz": [ARROW_X * CHORD, 7.0, SOCK_WALL + SOCK_T + SOCK_ROOF], "face": "root block top"},
        {"part": "wing_r", "feature": "letter_R", "xyz": [ARROW_X * CHORD, PANEL_SPAN - 7.0, SOCK_WALL + SOCK_T + SOCK_ROOF], "face": "root block top"},
        {"part": "joiner", "feature": "size_letter", "xyz": [0.0, J_CORE_H / 2, J_CORE_CHORD / 2], "face": "centre block, top face in flight (letter S/M/L)"},
        {"part": "clamp", "feature": "front_hook", "xyz": [-HOOK_X, 0.0, HOOK_Z], "face": "flight frame; band loop sits here"},
        {"part": "clamp", "feature": "back_hook", "xyz": [HOOK_X, 0.0, HOOK_Z], "face": "flight frame"},
        {"part": "clamp", "feature": "saddle", "xyz": [0.0, 0.0, BODY_ZT], "face": "joiner centre block sits here"},
        {"part": "clamp", "feature": "front_face", "xyz": [-BODY_L / 2, 0.0, 0.0], "face": "card gauge measures nose tip -> this face"},
        {"part": "tail_holder", "feature": "tail_slot_low", "xyz": [sum(TAIL_SLOT_X) / 2, 0.0, TAIL_SLOT_Z[0]], "face": f"flight frame, {TAIL_SLOT_DEG[0]} deg"},
        {"part": "tail_holder", "feature": "tail_slot_middle", "xyz": [sum(TAIL_SLOT_X) / 2, 0.0, TAIL_SLOT_Z[1]], "face": "flight frame, 0 deg (start here)"},
        {"part": "tail_holder", "feature": "tail_slot_high", "xyz": [sum(TAIL_SLOT_X) / 2, 0.0, TAIL_SLOT_Z[2]], "face": f"flight frame, +{TAIL_SLOT_DEG[2]} deg"},
        {"part": "tail_holder", "feature": "fin_slot", "xyz": [sum(TAIL_SLOT_X) / 2, 0.0, TH_TOP], "face": "flight frame, top"},
        {"part": "tail_holder", "feature": "skewer_socket", "xyz": [0.0, 0.0, 0.0], "face": "front face"},
    ]
    for n in (1, 2, 3):
        f.append({"part": f"cap_{n}", "feature": "dots", "xyz": [CAP_R + DOT_H, 0.0, DOT_Z], "face": f"side, {n} raised dot(s)"})
        f.append({"part": f"cap_{n}", "feature": "nose_tip", "xyz": [0.0, 0.0, CAP_L], "face": "blunt dome, radius 14"})
    f.append({"part": "assembly", "feature": "wing_front_edge_LW", "xyz": [round(le, 1), 0.0, BODY_ZT], "face": "flight frame, from the nose tip"})
    f.append({"part": "assembly", "feature": "clamp_front_face_LW", "xyz": [round(xc - BODY_L / 2, 1), 0.0, 0.0], "face": "card gauge mark, LW-PLA set"})
    f.append({"part": "assembly", "feature": "clamp_front_face_PLA", "xyz": [round(xp - BODY_L / 2, 1), 0.0, 0.0], "face": "card gauge mark, PLA set"})
    f.append({"part": "assembly", "feature": "balance_point_cap2_LW", "xyz": [round(le + ARROW_X * CHORD, 1), 0.0, 0.0], "face": "flight frame"})
    return f


if __name__ == "__main__":
    xc, xp = solve_caps()
    print("clamp centre LW", round(xc, 1), "PLA", round(xp, 1), "voids", CAP_VOID)
    chk = assembly_checks()
    for k, v in chk.items():
        print(f"  {k}: {v}")
    fn = flight_numbers(xc, xp)
    homes, nom, S = run_model(fn, 4000, seed=20261210)
    print(json.dumps(fn), homes, nom)
    if "--no-export" not in sys.argv:
        out = os.path.join(HERE, "out")
        info = {}
        for nm, (f, kind) in PARTS.items():
            p = to_bed(f())
            stl = export_part(p, out, nm, **({"tol": 0.004, "ang": 0.1} if kind == "cap" else {}))
            if kind == "cap":   # the tessellator leaves one zero-area sliver at the dome's pole: drop it
                import trimesh
                m = trimesh.load(stl)
                m.update_faces(m.nondegenerate_faces(height=1e-6))
                m.remove_unreferenced_vertices()
                m.merge_vertices()
                assert m.is_watertight and len(m.split(only_watertight=False)) == 1, nm
                m.export(stl)
            bb = p.bounding_box()
            info[nm] = {"bbox": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)], "vol_cm3": round(p.volume / 1000, 3), "solids": len(p.solids())}
            print(nm, info[nm])
            assert len(p.solids()) == 1, nm
        json.dump(info, open(os.path.join(HERE, "out", "bbox.json"), "w"), indent=1)
    o = oracle(xc, xp, fn, homes, nom, S)
    o["landing_p05_p95_m_lw"] = distances(fn)
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(xc, xp), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(chk, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, default=str)
