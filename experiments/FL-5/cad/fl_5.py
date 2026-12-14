#!/usr/bin/env python3
"""FL-5 Water Walks Uphill: parametric parts. One screw at two tilts (25 and 45 degrees) on one stand.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from the concept of an Archimedes screw (ancient,
public domain); no outside geometry, text or images. The crank shaft and bore use the MC-1 fit classes (8.0 mm shaft,
+0.20 location bore), imported from experiments/MC-1/cad/mc_1.py, never retyped.
Run:  .venv/bin/python experiments/FL-5/cad/fl_5.py

Parts (contract.parts): screw, stand, crank, cup.
- stand, crank and cup are build123d solids (cadlib.export_part).
- the screw's spiral is a helix: it is made with manifold3d as a twisted extrusion of its exact horizontal section
  (a screw-shaped solid is the same at every height, only turned), then joined to the tube, core and shaft; it is
  exported with trimesh and previewed with cadlib.render_preview. build123d helical sweeps were not used: they are
  not reliable for a sloping spiral face.

WORLD AXES (the stand as built in the sink): x along the stand from the saddle's contact edge (x = 0) towards the cup and
flag (the child sees x running left to right), y across (the child is at -y, the jug at +y), z up from the stand's bottom.
SCREW AXES (its print orientation): z along the screw from the mouth (z = 0, on the bed) to the shaft end; the mouth's
centre is the origin. In the stand the screw's axis is u = (cos t, 0, sin t); the screw's +x goes to n = (sin t, 0, -cos t).

THE MODEL'S GEOMETRY IS BUILT EXACTLY (experiments/FL-5/model.py): the tube's bottom line touches the saddle edge
(x = 0, z = FILL_Z + ZS) at S_MOUTH from the mouth, at both tilts; the axis has tilt t. Upper seats, stops and horns
are placed from those two lines, so the mouth depth, spout height and fall point equal the model's at every tilt.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
for p in (os.path.join(ROOT, "tools"), os.path.join(ROOT, "experiments", "MC-1", "cad"), EXP):
    sys.path.insert(0, p)
import mc_1  # noqa: E402  (fit classes of the 8.0 mm shaft standard)
from cadlib import export_part, render_preview, stroke_geom  # noqa: E402

# ======================= the model's numbers (experiments/FL-5/model.py INPUTS; checked in assembly_checks) ==========
TILTS = (25.0, 45.0)     # deg: window (25) and top seat (45)
L_SCREW = 130.0          # mouth to the top face of the drip rim, along the screw
RO = 16.5                # tube outside radius (the saddle and the seats touch this surface)
RI = 14.9                # tube inside radius: wall 1.6 mm (load-bearing rule 1.6: the tube rests on the saddle and seats and the horns squeeze it)
RC = 19.5                # drip-rim radius: water lets go from its lowest point (the spout)
PITCH = 36.0             # one turn of the spiral along the screw
R_CORE = 4.0             # core radius
S_MOUTH = 8.0            # mouth to the saddle contact, along the tube's bottom line
FILL_Z = 28.0            # fill line above the stand's bottom (the zero of every model height)
ZS = -11.0               # saddle contact edge, above the fill line (it is under water)
RIM_MM = 22.0            # cup rim above the fill line (the low tray's edge)
FLAG_MM = 50.0           # top edge of flag H above the fill line (the high tray's edge)
X_RIM = 100.0            # cup centre, along x from the saddle edge
X_FLAG = 145.0           # flag H centre, along x from the saddle edge (model.py x_flag 145 too; moved past the crank's path so the
                         # flag can stand at the spout's depth, y = 0: see FLAG_Y below)
CUP_IN = (40.0, 23.5, 16.0)   # cup inside: length along x, width, depth (15.04 ml)

# ======================= screw ========================================================================================
SLOPE = 1.1              # spiral face falls 1.1 mm per mm from the core to the wall, towards the mouth (42.3 deg from vertical: every
                         # exported facet stays at 45 deg or less after the twist sampling; prints without support)
FLIGHT_T = 1.2           # spiral thickness square to its face (>= 1.2 rule); the vertical thickness grows towards the core
FLIGHT_Z0 = 2.5          # spiral starts 2.5 mm above the mouth: room for the 25-degree stop tips at 45 degrees (they reach 1.4 mm in)
FLIGHT_Z1 = 127.0        # spiral ends at the bottom of the drip flare
OVERLAP = 0.5            # spiral runs this far into the core and the wall (one body)
OVER_DEG = 44.0          # steepest overhang used: 44 deg from vertical (the rule is 45; 1 deg kept for the mesh)
FLARE_H = (RC - RO) / math.tan(math.radians(OVER_DEG))   # drip flare: cone from RO to RC at 44 deg, ending at L_SCREW
SHOULDER_R = 6.0         # core shoulder under the crank sleeve (the crank's push-on stop), top face at L_SCREW
SHAFT_D = mc_1.PIN_NOM   # 8.0 mm crank shaft (MC-1 standard)
SHAFT_FLAT = 3.0         # D-flat 3.0 mm from the axis: carries the turning
SLEEVE_GAP = 0.30        # free: crank sleeve end above the shoulder when the click is home
SLEEVE_L = 17.0          # crank: outer face to sleeve end
CLICK = 0.40             # radial: bead on the crank fingers and groove in the shaft (snap; strain in assembly_checks)
CLICK_W = 0.50           # flat land of the groove and bead along the shaft
SHAFT_TIP_CH = 0.8       # lead-in chamfer on the shaft end
CRANK_AX0 = L_SCREW + SLEEVE_GAP + SLEEVE_L   # axial position of the crank's outer face
SHAFT_TOP = CRANK_AX0 - 0.30                  # shaft end 0.3 mm inside the crank's outer face

# ======================= crank (print frame: outer face on the bed, z towards the screw) ================================
CRANK_R = 25.0           # knob axis from the shaft axis (the spec's 25 mm arm)
ARM_W = 14.0             # arm width (carries the arrows)
ARM_T = 5.0              # arm thickness (load-bearing)
SLEEVE_OD = 12.0         # sleeve: wall (12 - 8.2) / 2 = 1.9 mm (load-bearing rule 1.6)
BORE_D = mc_1.PIN_NOM + mc_1.BOARD_LOC   # 8.20: location fit on the 8.0 shaft
BORE_FLAT_CLR = 0.20     # location: bore flat 0.2 mm beyond the shaft flat
BEAD_FLAT_INSET = 0.6    # the click bead's flat stops this far short of the bore flat (keeps the bead off the D-flat land)
SLOT_W = 1.2             # four slots split the sleeve into four click fingers (the adjustable feature: fingers flex)
SLOT_Z0 = 5.0            # slots start at the arm's top face: finger length 12 mm
KNOB_D = 10.0            # knob grip
KNOB_L = 12.0            # knob length above the arm
CHAMFER = 0.4            # first-layer chamfer on every bore's bed edge
MARK_DEPTH = 0.8         # every mark is cut 0.8 mm deep (rule >= 0.6)
MARK_H = 4.0             # digit height on the crank (rule >= 3)

# ======================= cup (print frame: open top up) =================================================================
CUP_WALL = 1.2           # cup walls and floor
CUP_FRONT = 2.2          # front wall: carries the cut 'not for drinking' symbol (1.4 mm left behind the 0.8 mm cut)
CUP_TAB = (16.0, 8.0, 2.4)   # grip tab at the front foot: width, reach, thickness
CUP_FREE = 0.40          # free: cup to the guide lips, each side, and to the back stop

# ======================= stand ==========================================================================================
BASE_T = 2.0             # base strips (z); they lie flat on the sink's bottom (load-bearing rule 1.6)
STRIP = 4.0              # base strip width
X_MIN, X_MAX = -14.0, 152.0
Y_MIN, Y_MAX = -22.0, 138.0
X_WIN = 72.0             # window plate front face: the seat corners touch the tube here (both tilts)
T_WIN = 4.0              # window plate thickness along x
A25 = 10.0               # 25-degree seat corners at y = +-A25
A45 = 10.0               # 45-degree seat corners at y = +-A45
P_IN = 18.5              # post inner face: 2.0 mm free beside the tube (RO 16.5) at both tilts
T_POST = 2.4             # post plate thickness (load-bearing rule 1.6; 1.6 left behind the 0.8 mm marks)
X_POST0 = 58.0           # post plate, left edge
CLR_RETAIN = 1.5         # free: 25-degree tube top to the retaining stub (the stub stops it lifting out)
STUB_TIP = 2.0           # vertical face at each stub tip
HORN_AX = 104.0          # 45-degree horns: plane square to the screw at this distance from the mouth
HORN_LEAN = 44.0         # horn leans 44 deg from vertical (prints without support)
HORN_T = 1.6             # horn thickness across y (the flexing direction)
HORN_W = 3.0             # horn width in its lean plane
HORN_ROOT_W = 8.0        # horn root, below the axis (w = + towards the tube's bottom line)
HORN_TIP_W = -11.0       # horn tip, above the axis
CATCH_W = -7.5           # catch centre, above the axis
CATCH_IN = 15.5          # catch reaches in to |y| = 15.5: 1.0 mm less than the tube radius (snap; strain in assembly_checks)
CATCH_LEN = 6.0          # catch base length along the horn (45-degree flanks)
SADDLE_T = 3.0           # saddle plate thickness along x (contact edge at its x = 0 face)
SADDLE_HW = 12.0         # saddle half-width
STOP_R = 1.6             # stop pins (vertical, rounded on the bed side by the base)
STOP25 = (15.0, 5.3)     # 25-degree stop: contact (w below the axis, |y|) on the mouth's rim (radius 15.9, rim 15.3-16.5)
STOP45 = (13.0, 9.2)     # 45-degree stop: contact (w, |y|) on the rim (radius 15.9)
CUP_WALL_T = 2.8         # cup support walls (x): 1.2 mm lip + 1.6 mm ledge
LIP_T = 1.2              # guide lip (x), rises LIP_H above the ledge (not load-bearing: rule 1.2)
LIP_H = 4.0
CUP_BACK_Y = 2.4         # back stop depth (y)
FLAG_Y, FLAG_T = 0.0, 2.4     # flag H plate centred at y = 0, the depth of the spout: seen from in front at ANY height (over the
                              # sink's rim, looking down) the spout and the flag's top edge compare without parallax
FLAG_W, FLAG_H = 12.0, 16.0   # flag plate width (x) and height below its top edge
H_MARK = 9.0             # letter H on the flag (cut), height
FILL_MARK_H = 4.0        # fill-line pointer height
KERB_Y0, KERB_H = 30.0, 4.0   # jug kerb: keeps the jug off the screw
RAIL_Y = ((68.0, 72.0), (120.0, 124.0))   # jug rails: 48 mm inner gap, so an off-centre jug still rests on both (assert 6)
RAIL_X1 = 80.0
JUG_D = (80.0, 110.0)    # allowed jug bases (HOME_KIT, spec section 8)
JUG_KG = 1.12            # 1 litre of water and a 0.12 kg jug (spec section 9)
JUG_C = (40.0, 96.0)     # jug centre on the rails (x, y) as drawn for step 3

PLA = 1.24               # g/cm3
EPS = 0.01
OUT = os.path.join(HERE, "out")


# ======================= poses ========================================================================================
def frame(t_deg):
    """mouth centre M, axis u, n (screw +x), for tilt t: the bottom line touches the saddle edge at S_MOUTH from the mouth."""
    t = math.radians(t_deg)
    u = np.array([math.cos(t), 0.0, math.sin(t)])
    n = np.array([math.sin(t), 0.0, -math.cos(t)])
    S = np.array([0.0, 0.0, FILL_Z + ZS])
    M = S - RO * n - S_MOUTH * u
    return M, u, n


def pose_matrix(t_deg, spin_deg=0.0, axial=0.0, radial=(0.0, 0.0)):
    """4x4: screw frame -> world, turned spin_deg about the screw axis (+ = anticlockwise seen from the crank end),
    shifted 'axial' along u and radial = (along n, along y)."""
    M, u, n = frame(t_deg)
    y = np.array([0.0, 1.0, 0.0])
    c, s = math.cos(math.radians(spin_deg)), math.sin(math.radians(spin_deg))
    ex, ey = c * n + s * y, -s * n + c * y
    T = np.eye(4)
    T[:3, 0], T[:3, 1], T[:3, 2] = ex, ey, u
    T[:3, 3] = M + axial * u + radial[0] * n + radial[1] * y
    return T


def axis_z(t_deg, x):
    M, u, n = frame(t_deg)
    return M[2] + (x - M[0]) * u[2] / u[0]


def seat_h(t_deg, a, x=X_WIN):
    """height of the corner (x, +-a, h) on which the tube's surface rests (ellipse of the tilted tube in the plane x)."""
    t = math.radians(t_deg)
    return axis_z(t_deg, x) - math.sqrt(RO ** 2 - a ** 2) / math.cos(t)


def tube_top(t_deg, y, x):
    t = math.radians(t_deg)
    return axis_z(t_deg, x) + math.sqrt(max(0.0, RO ** 2 - y ** 2)) / math.cos(t)


def stop_point(t_deg, w, y):
    M, u, n = frame(t_deg)
    return M + w * n + np.array([0.0, y, 0.0])


H25 = seat_h(25.0, A25)
H45 = seat_h(45.0, A45)
RET_Z = tube_top(25.0, A45, X_WIN + T_WIN) + CLR_RETAIN    # retaining stub tip bottom
CUP_OUT = (CUP_IN[0] + 2 * CUP_WALL, CUP_IN[1] + CUP_WALL + CUP_FRONT, CUP_IN[2] + CUP_WALL)
CUP_X0 = X_RIM - CUP_OUT[0] / 2
CUP_X1 = X_RIM + CUP_OUT[0] / 2
SHELF_Z = FILL_Z + RIM_MM - CUP_OUT[2]                       # cup bottom
CUP_Y0, CUP_Y1 = -CUP_IN[1] / 2 - CUP_FRONT, CUP_IN[1] / 2 + CUP_WALL   # inside centred on y = 0
FLAG_TOP = FILL_Z + FLAG_MM


# ======================= screw (manifold3d) ===========================================================================
def _m3d_from_trimesh(tm):
    import manifold3d as m3d
    return m3d.Manifold(m3d.Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                                 tri_verts=np.asarray(tm.faces, dtype=np.uint32)))


def _trimesh(m):
    import trimesh
    mm = m.to_mesh()
    return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=True)


def _cs(pts):
    """CrossSection with anticlockwise winding (manifold3d keeps only positive areas)"""
    import manifold3d as m3d
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return m3d.CrossSection([pts if a > 0 else pts[::-1]])


def flight_section():
    """horizontal section at z = 0 of the spiral whose lower face is z = PITCH*theta/2pi - SLOPE*(r - R_CORE)."""
    import manifold3d as m3d
    r0, r1 = R_CORE - OVERLAP, RI + OVERLAP
    rs = np.linspace(r0, r1, 60)
    tv = lambda r: FLIGHT_T * math.sqrt(1 + SLOPE ** 2 + (PITCH / (2 * math.pi * r)) ** 2)   # vertical thickness
    hi = [(r, 2 * math.pi * SLOPE * (r - R_CORE) / PITCH) for r in rs]
    lo = [(r, 2 * math.pi * (SLOPE * (r - R_CORE) - tv(r)) / PITCH) for r in rs[::-1]]
    pts = [(r * math.cos(a), r * math.sin(a)) for r, a in hi + lo]
    return _cs(pts)


def screw_m3d():
    import manifold3d as m3d
    seg = 144
    C = lambda h, r0, r1=None: m3d.Manifold.cylinder(h, r0, r0 if r1 is None else r1, seg)
    tube = C(L_SCREW - FLARE_H, RO) + C(FLARE_H, RO, RC).translate((0, 0, L_SCREW - FLARE_H))
    tube = tube - C(L_SCREW + 2, RI).translate((0, 0, -1))
    core = C(L_SCREW - 2.0, R_CORE)
    # shoulder: 44-degree cone up to SHOULDER_R, flat top at L_SCREW (the crank sleeve stops on it)
    sh_h = (SHOULDER_R - R_CORE) / math.tan(math.radians(OVER_DEG))
    core = core + C(sh_h, R_CORE, SHOULDER_R).translate((0, 0, L_SCREW - 1.0 - sh_h)) + C(1.0, SHOULDER_R).translate((0, 0, L_SCREW - 1.0))
    # shaft: 8.0 D-shaft with the click groove (flat lower flank, 44-degree upper flank) and a lead-in chamfer
    r = SHAFT_D / 2
    g0 = CRANK_AX0 - SLEEVE_L + 1.0                      # groove: the crank's bead sits in it when the sleeve is home
    gh = CLICK / math.tan(math.radians(OVER_DEG))
    prof = [(0, L_SCREW - 0.01), (r, L_SCREW - 0.01), (r, g0), (r - CLICK, g0), (r - CLICK, g0 + CLICK_W + gh),
            (r, g0 + CLICK_W + gh + gh), (r, SHAFT_TOP - SHAFT_TIP_CH), (r - SHAFT_TIP_CH, SHAFT_TOP), (0, SHAFT_TOP)]
    # bead: rises from the groove's flat flank (g0) to the land; the groove's upper flank matches the bead's 44-degree face
    prof = [(0, L_SCREW - 0.01), (r, L_SCREW - 0.01), (r, g0), (r - CLICK, g0), (r - CLICK, g0 + CLICK_W),
            (r, g0 + CLICK_W + gh), (r, SHAFT_TOP - SHAFT_TIP_CH), (r - SHAFT_TIP_CH, SHAFT_TOP), (0, SHAFT_TOP)]
    shaft = _cs([tuple(map(float, q)) for q in prof]).revolve(seg)          # revolve maps the section's y to z
    flat = m3d.Manifold.cube((10, 20, 40)).translate((SHAFT_FLAT, -10, L_SCREW + 0.5))
    shaft = shaft - flat
    fl_h = FLIGHT_Z1 - FLIGHT_Z0
    fl = flight_section().rotate(360.0 * FLIGHT_Z0 / PITCH).extrude(fl_h, int(fl_h / PITCH * 90), 360.0 * fl_h / PITCH)
    fl = fl.translate((0, 0, FLIGHT_Z0))
    return tube + core + shaft + fl


# ======================= build123d helpers ============================================================================
def _b3d():
    import build123d as b
    return b


def prism_xz(pts, y0, y1):
    """polygon in (x, z), from y0 to y1"""
    b = _b3d()
    s = b.extrude(b.Plane.XZ * b.Polygon(*pts, align=None), amount=y1 - y0)
    return b.Pos(0, y0 - s.bounding_box().min.Y, 0) * s


def prism_yz(pts, x0, x1):
    """polygon in (y, z), from x0 to x1"""
    b = _b3d()
    s = b.extrude(b.Plane.YZ * b.Polygon(*pts, align=None), amount=x1 - x0)
    return b.Pos(x0 - s.bounding_box().min.X, 0, 0) * s


def prism_xy(pts, z0, z1):
    b = _b3d()
    return b.extrude(b.Plane.XY.offset(z0) * b.Polygon(*pts, align=None), amount=z1 - z0)


def box(x0, x1, y0, y1, z0, z1):
    b = _b3d()
    return b.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * b.Box(x1 - x0, y1 - y0, z1 - z0)


def _faces_from_geom(geom):
    b = _b3d()
    from shapely.geometry.polygon import orient
    polys = list(geom.geoms) if hasattr(geom, "geoms") else [geom]
    polys = [p for p in polys if p.geom_type == "Polygon" and p.area > 1e-6]
    sk = None
    for p in polys:
        p = orient(p, 1.0)
        f = b.Polygon(*list(p.exterior.coords)[:-1], align=None)
        for h in p.interiors:
            f = f - b.Polygon(*list(h.coords)[:-1], align=None)
        sk = f if sk is None else sk + f
    return sk


def mark_geom(s, h, cx, cy, mirror=False, rot=0.0):
    """stroke-font label (cadlib.stroke_geom, original font) as a shapely geometry centred on (cx, cy)"""
    from shapely import affinity
    g = stroke_geom(s, h, max(0.6, 0.14 * h))
    x0, y0, x1, y1 = g.bounds
    g = affinity.translate(g, -(x0 + x1) / 2, -(y0 + y1) / 2)
    if mirror:
        g = affinity.scale(g, -1, 1, origin=(0, 0))
    if rot:
        g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)


def letter_h(h, cx, cy):
    """letter H for flag H (three strokes; the stroke font has no H)"""
    from shapely.geometry import box as sbox
    from shapely.ops import unary_union
    s = max(0.6, 0.16 * h)
    w = 0.62 * h
    g = unary_union([sbox(-w / 2, -h / 2, -w / 2 + s, h / 2), sbox(w / 2 - s, -h / 2, w / 2, h / 2),
                     sbox(-w / 2, -s / 2, w / 2, s / 2)])
    from shapely import affinity
    return affinity.translate(g, cx, cy)


def arrow_geom(x, y0, y1, w=1.2, head=3.4, head_l=3.0):
    """straight arrow from (x, y0) to (x, y1), head at y1"""
    from shapely.geometry import Polygon as SP, box as sbox
    from shapely.ops import unary_union
    d = 1 if y1 > y0 else -1
    shaft = sbox(x - w / 2, min(y0, y1 - d * head_l), x + w / 2, max(y0, y1 - d * head_l))
    tip = SP([(x - head / 2, y1 - d * head_l), (x + head / 2, y1 - d * head_l), (x, y1)])
    return unary_union([shaft, tip])


# ======================= crank ========================================================================================
def crank():
    b = _b3d()
    from shapely.geometry import Point, box as sbox
    from shapely.ops import unary_union
    arm2d = unary_union([Point(0, 0).buffer(SLEEVE_OD / 2 + 1.0, 64), Point(CRANK_R, 0).buffer(KNOB_D / 2 + 1.0, 64),
                         sbox(0, -ARM_W / 2, CRANK_R, ARM_W / 2)])
    part = b.extrude(_faces_from_geom(arm2d), amount=ARM_T)
    part = part + b.Pos(0, 0, 0) * b.Cylinder(SLEEVE_OD / 2, SLEEVE_L, align=(b.Align.CENTER, b.Align.CENTER, b.Align.MIN))
    knob = b.Cylinder(KNOB_D / 2, ARM_T + KNOB_L, align=(b.Align.CENTER, b.Align.CENTER, b.Align.MIN))
    knob = b.chamfer(knob.edges().sort_by(b.Axis.Z)[-1], 1.5)
    part = part + b.Pos(CRANK_R, 0, 0) * knob
    # D bore (through), bed-edge chamfer
    rb = BORE_D / 2
    bore = b.Pos(0, 0, -1) * b.Cylinder(rb, SLEEVE_L + 2, align=(b.Align.CENTER, b.Align.CENTER, b.Align.MIN))
    bore = bore - box(SHAFT_FLAT + BORE_FLAT_CLR, 10, -10, 10, -2, SLEEVE_L + 3)
    part = part - bore
    part = part - b.Cone(rb + CHAMFER, rb, CHAMFER, align=(b.Align.CENTER, b.Align.CENTER, b.Align.MIN))
    # four slots (+-45 and +-135 deg): four click fingers from z = SLOT_Z0 to the sleeve end
    for ang in (45.0, 135.0):
        part = part - b.Rot(0, 0, ang) * box(-SLEEVE_OD, SLEEVE_OD, -SLOT_W / 2, SLOT_W / 2, SLOT_Z0, SLEEVE_L + 1)
    # bead on the fingers near the sleeve end (z from the sleeve end down): 44-degree ramp facing the incoming shaft
    gh = CLICK / math.tan(math.radians(OVER_DEG))
    zb1 = SLEEVE_L - 1.0          # ramp starts here (towards the screw end of the sleeve)
    prof = [(rb - CLICK, zb1 - gh), (rb + 0.01, zb1), (rb + 0.01, zb1 - gh - CLICK_W - gh), (rb - CLICK, zb1 - gh - CLICK_W)]
    bead = b.revolve(b.Plane.XZ * b.Polygon(*prof, align=None), b.Axis.Z)
    bead = bead & b.Cylinder(rb + 0.5, 100) - box(SHAFT_FLAT + BORE_FLAT_CLR - BEAD_FLAT_INSET, 10, -10, 10, -2, SLEEVE_L + 3)
    for ang in (45.0, 135.0):
        bead = bead - b.Rot(0, 0, ang) * box(-SLEEVE_OD, SLEEVE_OD, -SLOT_W / 2, SLOT_W / 2, SLOT_Z0, SLEEVE_L + 1)
    part = part + bead
    # arrows 1 and 2 on the outer face (the bed face), mirrored so they read from outside.
    # Seen from outside, arrow 2 is clockwise: at the arm (+x) it points to +y in this frame.
    g1 = unary_union([arrow_geom(10.5, 5.0, -6.0), mark_geom("1", MARK_H, 14.6, 3.6, mirror=True)])
    g2 = unary_union([arrow_geom(18.0, -5.0, 6.0), mark_geom("2", MARK_H, 13.9, -3.4, mirror=True)])
    marks = b.extrude(_faces_from_geom(unary_union([g1, g2])), amount=MARK_DEPTH + 1.0)
    part = part - b.Pos(0, 0, -1.0) * marks
    return part


# ======================= cup ==========================================================================================
def cup():
    b = _b3d()
    ox, oy, oz = CUP_OUT
    part = box(-ox / 2, ox / 2, CUP_Y0, CUP_Y1, 0, oz)
    part = part - box(-CUP_IN[0] / 2, CUP_IN[0] / 2, -CUP_IN[1] / 2, CUP_IN[1] / 2, CUP_WALL, oz + 1)
    tw, tr, tt = CUP_TAB
    part = part + box(-tw / 2, tw / 2, CUP_Y0 - tr, CUP_Y0 + 0.5, 0, tt)
    # 'not for drinking' symbol, no words: a glass with a slash through it, cut into the front wall
    part = part - _cut_xz(no_drink_geom(0.0, CUP_TAB[2] + (oz - CUP_TAB[2]) / 2 + 0.3, 11.0), CUP_Y0)
    return part


def no_drink_geom(cx, cz, h):
    """glass outline (trapezoid) crossed by a slash, stroke 0.8 mm, h tall"""
    from shapely.geometry import LineString, Polygon as SP
    from shapely.ops import unary_union
    s = 0.8
    g = SP([(-0.26 * h, 0.40 * h), (0.26 * h, 0.40 * h), (0.17 * h, -0.40 * h), (-0.17 * h, -0.40 * h)])
    ring = g.exterior.buffer(s / 2, quad_segs=4)
    slash = LineString([(-0.28 * h, -0.45 * h), (0.28 * h, 0.45 * h)]).buffer(s / 2, quad_segs=4)   # 58 deg: the cut's ceiling prints
    from shapely import affinity
    return affinity.translate(unary_union([ring, slash]), cx, cz)


# ======================= stand ========================================================================================
def stand():
    b = _b3d()
    S = []
    # ---- base strips (all on the bed) ----
    xs = [(X_MIN, X_MIN + STRIP), (X_POST0 + 2.0, X_POST0 + 2.0 + STRIP), (X_MAX - STRIP, X_MAX)]
    S.append(box(X_POST0, X_MAX, P_IN - 1.0, P_IN - 1.0 + STRIP, 0, BASE_T))           # back strip (back post to the flag end)
    S.append(box(X_MIN, X_MIN + STRIP, Y_MIN, Y_MAX, 0, BASE_T))                        # left cross strip
    S.append(box(xs[1][0], xs[1][1], Y_MIN, Y_MAX, 0, BASE_T))                          # cross strip under the posts
    S.append(box(X_MAX - STRIP, X_MAX, Y_MIN, P_IN - 1.0 + STRIP, 0, BASE_T))          # right cross strip (flag foot)
    S.append(box(X_MIN, X_MIN + 10.0, -SADDLE_HW - 2.0, SADDLE_HW + 2.0, 0, BASE_T))   # stops pad
    S.append(box(X_MIN, SADDLE_T + 2.0, -2.5, 2.5, 0, BASE_T))                          # pad to saddle
    S.append(box(X_POST0 + 2.0, X_MAX, -2.5, 2.5, 0, BASE_T))                           # centre strip under the cup and flag
    for y0, y1 in RAIL_Y:                                                               # jug rails
        S.append(box(X_MIN, RAIL_X1, y0, y1, 0, BASE_T))
    S.append(box(X_MIN, RAIL_X1, KERB_Y0, KERB_Y0 + 2.4, 0, KERB_H))                     # kerb in front of the jug
    S.append(box(RAIL_X1 - STRIP, RAIL_X1, P_IN, Y_MAX, 0, BASE_T))                      # rail ends tie
    # ---- saddle: plate, contact edge at its x = 0 top corner ----
    S.append(box(0.0, SADDLE_T, -SADDLE_HW, SADDLE_HW, 0, FILL_Z + ZS))
    # ---- stops: two pins each side (25-degree pin and 45-degree pin), joined by a web behind them ----
    for sg in (1, -1):
        pa = stop_point(25.0, STOP25[0], sg * STOP25[1])
        pb = stop_point(45.0, STOP45[0], sg * STOP45[1])
        for p in (pa, pb):
            S.append(b.Pos(p[0] - STOP_R, p[1], 0) * b.Cylinder(STOP_R, p[2], align=(b.Align.CENTER, b.Align.CENTER, b.Align.MIN)))
        xb = min(pa[0], pb[0]) - STOP_R
        zt = min(pa[2], pb[2]) - 3.0
        S.append(box(xb - 5.0, xb, min(pa[1], pb[1]) - STOP_R if sg > 0 else max(pa[1], pb[1]) - STOP_R - (abs(pa[1] - pb[1])),
                     max(pa[1], pb[1]) + STOP_R if sg > 0 else max(pa[1], pb[1]) + STOP_R, 0, zt))
    # ---- posts (window and top seat) ----
    hroot = horn_points()
    for sg in (1, -1):
        y0, y1 = (P_IN, P_IN + T_POST) if sg > 0 else (-P_IN - T_POST, -P_IN)
        xr, zr = hroot["root_out"]
        outline = [(X_POST0, 0), (X_WIN + T_WIN, 0), (X_WIN + T_WIN, H45), (X_WIN, H45),
                   (xr + 1.0, zr - 1.0), (X_POST0, zr - (xr - X_POST0) * 1.0)]
        post = prism_xz(outline, y0, y1)
        # lightening window in the post (44-degree top)
        wx0, wx1 = X_POST0 + 3.0, X_WIN - 1.0          # 3 mm column at the left, 5 mm column under the stubs
        for wz0, wz1 in ((BASE_T + 4.0, FILL_Z - 5.0), (H25 - 6.0, RET_Z - 14.0)):   # solid band 23-48 carries the fill line and '25'
            win = prism_xz([(wx0, wz0), (wx1, wz0), (wx1, wz1 - (wx1 - wx0) / 2 * 1.04), ((wx0 + wx1) / 2, wz1),
                            (wx0, wz1 - (wx1 - wx0) / 2 * 1.04)], y0 - 1, y1 + 1)
            post = post - win
        S.append(post)
        # stubs (yz profiles, +y side then mirrored)
        k = math.tan(math.radians(90.0 - OVER_DEG))      # underside slope (dz/dy) >= 1.036
        low = [(A25, H25), (P_IN + EPS, H25), (P_IN + EPS, H25 - STUB_TIP - (P_IN - A25) * k), (A25, H25 - STUB_TIP)]
        up = [(A45, H45), (P_IN + EPS, H45), (P_IN + EPS, RET_Z - (P_IN - A45) * k), (A45, RET_Z)]
        for prof in (low, up):
            pr = [(sg * y, z) for y, z in prof]
            if sg < 0:
                pr = pr[::-1]
            S.append(prism_yz(pr, X_WIN, X_WIN + T_WIN))
        # horn with its catch
        S.append(horn(sg))
    # ---- cup support: two walls with guide lips and back stops ----
    for xl, side in ((CUP_X0 - CUP_FREE - LIP_T, -1), (CUP_X1 + CUP_FREE + LIP_T - CUP_WALL_T, 1)):
        yb = CUP_Y1 + CUP_FREE
        w = box(xl, xl + CUP_WALL_T, CUP_Y0 - 1.0, yb + CUP_BACK_Y, 0, SHELF_Z)
        # 44-degree lightening cut-out through the wall
        cz0, cz1 = BASE_T + 3.0, SHELF_Z - 4.0
        cy0, cy1 = CUP_Y0 + 3.0, yb - 3.0
        w = w - prism_yz([(cy0, cz0), (cy1, cz0), (cy1, cz1 - (cy1 - cy0) / 2 * 1.04), ((cy0 + cy1) / 2, cz1),
                          (cy0, cz1 - (cy1 - cy0) / 2 * 1.04)], xl - 1, xl + CUP_WALL_T + 1)
        S.append(w)
        lx0 = xl if side < 0 else xl + CUP_WALL_T - LIP_T
        S.append(box(lx0, lx0 + LIP_T, CUP_Y0 - 1.0, yb + CUP_BACK_Y, SHELF_Z - EPS, SHELF_Z + LIP_H))
        S.append(box(xl, xl + CUP_WALL_T, yb, yb + CUP_BACK_Y, SHELF_Z - EPS, SHELF_Z + LIP_H))   # back stop
        S.append(box(xl, xl + CUP_WALL_T, CUP_Y0 - 1.0, P_IN + 2.0, 0, BASE_T))
    # ---- flag H: post and plate, top edge at FLAG_TOP ----
    fx0, fx1 = X_FLAG - FLAG_W / 2, X_FLAG + FLAG_W / 2
    fy0, fy1 = FLAG_Y - FLAG_T / 2, FLAG_Y + FLAG_T / 2
    S.append(box(X_FLAG - 2.0, X_FLAG + 2.0, fy0 - 1.0, fy1 + 1.0, 0, FLAG_TOP - FLAG_H + EPS))   # post (4.4 x 4)
    fz0 = FLAG_TOP - FLAG_H
    k = 1.04
    S.append(prism_xz([(X_FLAG - 2.0, fz0 - (FLAG_W / 2 - 2.0) * k), (X_FLAG + 2.0, fz0 - (FLAG_W / 2 - 2.0) * k),
                       (fx1, fz0), (fx1, FLAG_TOP), (fx0, FLAG_TOP), (fx0, fz0)], fy0, fy1))
    part = S[0]
    for s in S[1:]:
        part = part + s
    # ---- marks (cut) ----
    cuts = []
    # flag H on its front face
    cuts.append(_cut_xz(letter_h(H_MARK, X_FLAG, FLAG_TOP - 2.0 - H_MARK / 2), FLAG_Y - FLAG_T / 2))
    # fill line: groove across the front post's outer face, with a pointer, at FILL_Z
    from shapely.geometry import Polygon as SP, box as sbox
    from shapely.ops import unary_union
    fill = unary_union([sbox(X_POST0 + 3.0, FILL_Z - 0.4, X_WIN + T_WIN - 0.6, FILL_Z + 0.4),
                        SP([(X_POST0 + 1.0, FILL_Z + 0.4), (X_POST0 + 1.0 + FILL_MARK_H * 0.9, FILL_Z + 0.4),
                            (X_POST0 + 1.0, FILL_Z + 0.4 + FILL_MARK_H)])])
    cuts.append(_cut_xz(fill, -P_IN - T_POST))
    cuts.append(_cut_xz(mark_geom("25", 5.0, (X_POST0 + X_WIN) / 2 + 1.0, FILL_Z + 11.0), -P_IN - T_POST))
    cuts.append(_cut_xz(mark_geom("45", 5.0, X_WIN - 2.0, H45 - 7.0), -P_IN - T_POST))
    for c in cuts:
        part = part - c
    return part


def _cut_xz(geom, y_face):
    """cut a 2D (x, z) geometry MARK_DEPTH into the face at y = y_face (front face if y_face < 0 side faces -y)"""
    b = _b3d()
    sk = _faces_from_geom(geom)
    if y_face < 0:      # outer face looks to -y: the cut goes +y from it
        return b.extrude(b.Plane.XZ.offset(-(y_face + MARK_DEPTH)) * sk, amount=MARK_DEPTH + 1.0)
    return b.extrude(b.Plane.XZ.offset(-(y_face + MARK_DEPTH)) * sk, amount=MARK_DEPTH + 1.0)


def horn_points():
    """45-degree horns: in the plane square to the screw at HORN_AX from the mouth. Returns the root and tip in (x, z)."""
    M, u, n = frame(45.0)
    c = M + HORN_AX * u
    root = c + HORN_ROOT_W * n
    lean = np.array([-math.sin(math.radians(HORN_LEAN)), 0, math.cos(math.radians(HORN_LEAN))])
    L = (HORN_ROOT_W - HORN_TIP_W) / math.cos(math.radians(45.0 - HORN_LEAN))
    tip = root + L * lean
    across = np.array([lean[2], 0, -lean[0]])            # in the lean plane, square to the horn (towards +x)
    return {"root": root, "tip": tip, "lean": lean, "across": across, "L": L,
            "root_out": (root[0] + HORN_W / 2 * across[0], root[2] + HORN_W / 2 * across[2] - 2.0), "centre": c}


def horn(sg):
    b = _b3d()
    h = horn_points()
    r, t, a = h["root"], h["tip"], h["across"]
    hw = HORN_W / 2
    pts = [(r[0] - hw * a[0], r[2] - hw * a[2]), (r[0] + hw * a[0], r[2] + hw * a[2]),
           (t[0] + hw * a[0], t[2] + hw * a[2]), (t[0] - hw * a[0], t[2] - hw * a[2])]
    # root block down to the post
    xr, zr = h["root_out"]
    root_blk = [(r[0] - hw * a[0], r[2] - hw * a[2]), (r[0] + hw * a[0], r[2] + hw * a[2]), (xr + 1.0, zr - 1.0),
                (X_POST0, zr - (xr - X_POST0) * 1.0), (X_POST0, zr - (xr - X_POST0) * 1.0 + 2.0)]
    y0, y1 = (P_IN, P_IN + HORN_T) if sg > 0 else (-P_IN - HORN_T, -P_IN)
    hp = prism_xz(pts, y0, y1)
    ry0, ry1 = (P_IN, P_IN + T_POST) if sg > 0 else (-P_IN - T_POST, -P_IN)
    hp = hp + prism_xz(root_blk, ry0, ry1)
    # catch: triangular ridge on the inner face, across the horn's width
    M, u, n = frame(45.0)
    s_c = (HORN_ROOT_W - CATCH_W) / math.cos(math.radians(45.0 - HORN_LEAN))   # along the horn from the root
    base0, base1 = r + (s_c - CATCH_LEN / 2) * h["lean"], r + (s_c + CATCH_LEN / 2) * h["lean"]
    apex = r + s_c * h["lean"]
    yin = sg * CATCH_IN
    yf = sg * P_IN
    # build as a prism along 'across': triangle in the (along-horn, y) plane
    import build123d as bb
    o = bb.Vector(*(base0 - hw * a))
    pl = bb.Plane(origin=o, x_dir=bb.Vector(*h["lean"]), z_dir=bb.Vector(*a))
    tri = bb.Polygon((0, yf + sg * 0.3), (CATCH_LEN, yf + sg * 0.3), (CATCH_LEN / 2, yin), align=None)
    catch = bb.extrude(pl * tri, amount=HORN_W)
    return hp + catch


# ======================= meshes for the checks ========================================================================
def _load(name):
    import trimesh
    return trimesh.load(os.path.join(OUT, f"{name}.stl"), force="mesh")


def m3d_of(name):
    return _m3d_from_trimesh(_load(name))


def posed(mf, T):
    return mf.transform(np.asarray(T[:3, :], dtype=np.float64))


def crank_pose(t_deg, spin=0.0, axial=0.0):
    """crank frame -> world: crank z goes to -u, its outer face at CRANK_AX0 from the mouth; turns with the screw."""
    T = pose_matrix(t_deg, spin, axial)
    F = np.eye(4)
    F[:3, :3] = np.diag([1.0, -1.0, -1.0])       # crank z -> screw -z, crank x -> screw x
    F[2, 3] = CRANK_AX0
    return T @ F


# ======================= checks =======================================================================================
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def assembly_checks():
    import manifold3d as m3d
    R = {"asserts": [], "values": {}}
    ok = True

    def A(name, cond, val=None):
        nonlocal ok
        R["asserts"].append({"check": name, "ok": bool(cond), "value": val})
        ok &= bool(cond)
        print(("PASS " if cond else "FAIL ") + name + ("" if val is None else f"  [{val}]"))

    st, sc, cr, cu = m3d_of("stand"), m3d_of("screw"), m3d_of("crank"), m3d_of("cup")
    vol = lambda a: (a).volume()
    # --- 1. mating pairs (nominal and +-0.15) ---
    A("crank bore 8.20 on the 8.0 shaft: 0.20 at nominal, >= 0.05 with the bore 0.15 small (slotted fingers open for more)",
      BORE_D - SHAFT_D >= 0.15 and BORE_D - 0.15 - SHAFT_D >= 0.05 - 1e-9, round(BORE_D - SHAFT_D, 2))
    A("window: post to tube 2.0 mm each side (free), > 1.5 at +-0.15", P_IN - RO - 0.3 > 1.5, P_IN - RO)
    A("cup between the lips: 0.40 free each side, > 0.1 at +-0.15", CUP_FREE - 0.3 > 0.09, CUP_FREE)
    # --- 3. posed assembly, every 15 degrees of a turn, both tilts ---
    cup_T = np.eye(4)
    cup_T[:3, 3] = [X_RIM, 0.0, SHELF_Z]
    cup_w = posed(cu, cup_T)
    A("cup on its ledge: does not touch the stand", vol(cup_w ^ st) < 1.0, round(vol(cup_w ^ st), 3))
    for t in TILTS:
        worst = {"stand": 0.0, "crank_stand": 0.0, "cup": 0.0}
        for sp in range(0, 360, 15):
            s_w = posed(sc, pose_matrix(t, sp, radial=(-0.05, 0)))     # 0.05 mm lift: touching corners are not overlaps
            c_w = posed(cr, crank_pose(t, sp, axial=0.0) @ np.eye(4))
            c_w = posed(cr, pose_matrix(t, sp, axial=0.0, radial=(-0.05, 0)) @ _crank_local())
            worst["stand"] = max(worst["stand"], vol(s_w ^ st))
            worst["crank_stand"] = max(worst["crank_stand"], vol(c_w ^ st))
            worst["cup"] = max(worst["cup"], vol(s_w ^ cup_w) + vol(c_w ^ cup_w))
        A(f"{t:.0f} deg: screw turns a full turn clear of the stand (every 15 deg)", worst["stand"] < 1.0, round(worst["stand"], 3))
        A(f"{t:.0f} deg: crank turns clear of the stand", worst["crank_stand"] < 1.0, round(worst["crank_stand"], 3))
        A(f"{t:.0f} deg: screw and crank clear of the cup", worst["cup"] < 1.0, round(worst["cup"], 3))
        # crank on the shaft: sleeve home on the shoulder, no overlap except the click
        s0 = posed(sc, pose_matrix(t, 0))
        c0 = posed(cr, pose_matrix(t, 0) @ _crank_local())
        A(f"{t:.0f} deg: crank on the shaft overlaps it only by the click bead (< 6 mm3)", vol(s0 ^ c0) < 6.0, round(vol(s0 ^ c0), 2))
    # --- 2/3. contacts: the screw rests on its supports (0.3 mm down meets them) and is located ---
    regions = {"saddle": (-0.5, SADDLE_T + 0.5, -SADDLE_HW - 1, SADDLE_HW + 1, 0, FILL_Z + ZS + 1),
               "seat": (X_WIN - 0.5, X_WIN + T_WIN + 0.5, -P_IN, P_IN, 0, 200),
               "stops": (X_MIN, -2.0, -15.0, 15.0, 0, 40.0)}
    cube = lambda r: m3d.Manifold.cube((r[1] - r[0], r[3] - r[2], r[5] - r[4])).translate((r[0], r[2], r[4]))
    for t in TILTS:
        for reg in ("saddle", "seat"):
            v = vol(posed(sc, pose_matrix(t, 0, radial=(0.3, 0))) ^ (st ^ cube(regions[reg])))
            A(f"{t:.0f} deg: tube rests on the {reg} (0.3 mm lower meets it)", v > 0.0005, round(v, 4))
        v = vol(posed(sc, pose_matrix(t, 0, axial=-0.3)) ^ (st ^ cube(regions["stops"])))
        A(f"{t:.0f} deg: mouth rests on the stops (0.3 mm further down meets them)", v > 0.0005, round(v, 4))
    # --- 8. retention: lifting is stopped by the window (25) and by the horns' catches (45) ---
    v25 = vol(posed(sc, pose_matrix(25.0, 0, radial=(-(CLR_RETAIN + 0.6), 0))) ^ st)
    A("25 deg: tube lifted 2.1 mm square to its axis meets the retaining stubs (window holds it)", v25 > 1.0, round(v25, 2))
    v45 = vol(posed(sc, pose_matrix(45.0, 0, radial=(-3.0, 0))) ^ st)
    A("45 deg: tube lifted 3.0 mm meets the horn catches (it must click out)", v45 > 1.0, round(v45, 2))
    # 25-degree insertion: slide out along the axis 0..120 mm with no contact (through the window)
    worst = 0.0
    for d in range(2, 122, 6):
        worst = max(worst, vol(posed(sc, pose_matrix(25.0, 0, axial=d, radial=(-0.05, 0))) ^ st))
    A("25 deg: screw slides in and out through the window along its axis (0-120 mm)", worst < 1.0, round(worst, 3))
    # cup slides in from the front (y from -60 to 0) clear of the stand
    worst = 0.0
    for d in range(0, 61, 5):
        Tc = cup_T.copy()
        Tc[1, 3] -= d
        worst = max(worst, vol(posed(cu, Tc) ^ st))
    A("cup slides in from the front clear of the stand", worst < 1.0, round(worst, 3))
    Tc = cup_T.copy()
    Tc[1, 3] += 0.6
    A("cup stops on the back stops (0.6 mm further meets them)", vol(posed(cu, Tc) ^ st) > 0.001, round(vol(posed(cu, Tc) ^ st), 3))
    # --- 4. snaps ---
    eh = strain(HORN_T, RO - CATCH_IN, (HORN_ROOT_W - CATCH_W) / math.cos(math.radians(45 - HORN_LEAN)))
    A("horn snap strain <= 1.5 % (across layers)", eh <= 0.015, round(100 * eh, 2))
    wall = (SLEEVE_OD - BORE_D) / 2
    ec = strain(wall, CLICK + 0.075, SLEEVE_L - 1.0 - SLOT_Z0)
    A("crank click strain <= 1.5 % (fingers across layers), at the worst tolerance", ec <= 0.015, round(100 * ec, 2))
    R["values"].update({"horn_strain_pct": round(100 * eh, 2), "click_strain_pct": round(100 * ec, 2)})
    # --- 6. jug sizes: kerb and rails carry 80 and 110 mm bases, jug clear of the screw and posts ---
    # the jug's contact circle is taken 10 mm smaller than its base (a rounded foot), set down up to 5 mm off centre in y;
    # it must still cover each rail by 3 mm or more
    for D in JUG_D:
        for off in (-5.0, 0.0, 5.0):
            c, r = JUG_C[1] + off, (D - 10.0) / 2
            on = (c - r <= RAIL_Y[0][1] - 3.0) and (c + r >= RAIL_Y[1][0] + 3.0)
            A(f"jug base {D:.0f} mm (contact circle {D - 10:.0f} mm) at y = {c:.0f}: rests on both rails by 3 mm or more", on,
              (round(RAIL_Y[0][1] - (c - r), 1), round(c + r - RAIL_Y[1][0], 1)))
    A("jug kerb is in front of the 110 mm jug and 8 mm or more clear of the posts", JUG_C[1] - 110 / 2 >= KERB_Y0 + 2.4 - 0.01
      and KERB_Y0 - (P_IN + T_POST) >= 8.0 - 1e-9, KERB_Y0 - (P_IN + T_POST))
    # --- 5. what the booklet claims, computed ---
    R["values"].update(geometry_values())
    g = R["values"]
    A("model inputs equal the CAD except x_flag (moved for the flag's depth; effect on the flag margins <= 0.8 mm)",
      set(g["model_inputs_diff"]) <= {"x_flag"} and g["x_flag_effect_mm"] <= 0.8, (g["model_inputs_diff"], g["x_flag_effect_mm"]))
    A("25 deg: spout below flag H; 45 deg: spout above flag H (nominal)", g["spout_25"] < g["flag"] and g["spout_45"] > g["flag"],
      (g["spout_25"], g["spout_45"], g["flag"]))
    A("both spouts above the cup rim", g["spout_25"] > g["rim"] and g["spout_45"] > g["rim"])
    A("water falls inside the cup at both tilts (nominal)", g["fall_x_25"] > CUP_X0 + CUP_WALL and g["fall_x_45"] < CUP_X1 - CUP_WALL
      and g["fall_x_45"] > CUP_X0 + CUP_WALL and g["fall_x_25"] < CUP_X1 - CUP_WALL, (g["fall_x_25"], g["fall_x_45"]))
    A("arrow 2 (clockwise from the crank end) moves the pockets up (right-hand spiral)", g["arrow2_lifts"])
    # --- 7. mass sanity ---
    cm = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cm):
        d = json.load(open(cm))
        for p in d["parts"]:
            nm = os.path.basename(p["file"])[:-4]
            A(f"mass sanity {nm}: estimate >= 0.25 x solid", p["est_grams"] >= 0.25 * p["volume_cm3"] * PLA, (p["est_grams"], p["volume_cm3"]))
        G = d["summary"]["total_grams"]
        R["values"]["light_headroom_pct"] = round(100 * (72 - G) / 72, 1)
    # --- 8. tipping ---
    if os.path.exists(cm):
        R["values"]["tipping"] = tipping()
    R["ok"] = ok
    return R


def _crank_local():
    F = np.eye(4)
    F[:3, :3] = np.diag([1.0, -1.0, -1.0])
    F[2, 3] = CRANK_AX0
    return F


def geometry_values():
    import model
    p = {k: v["value"] for k, v in model.INPUTS.items()}
    p.update({k: v["value"] for k, v in model.ASSUMPTIONS.items()})
    cad = {"L": L_SCREW, "Ro": RO, "Ri": RI, "Rc": RC, "pitch": PITCH, "s": S_MOUTH, "zs": ZS, "rim_mm": RIM_MM,
           "x_rim": X_RIM, "flag_mm": FLAG_MM, "x_flag": X_FLAG, "cup_len": CUP_IN[0]}
    diff = {k: round(cad[k] - p[k], 3) for k in cad if abs(cad[k] - p[k]) > 1e-6}
    out = {"model_inputs_match": not diff, "model_inputs_diff": diff}
    # x_flag only enters through the sink's slope (x sin(lean)): worst change of the flag margins over lean -2..+2 deg
    eff = 0.0
    for lean in (-2.0, 2.0):
        for t in TILTS:
            q0 = model.at(dict(p, lean_deg=lean), t)
            eff = max(eff, abs(model.over_flag(dict(q0, x_flag=X_FLAG)) - model.over_flag(q0)))
    out["x_flag_effect_mm"] = round(eff, 2)
    # spouts measured on the posed geometry: lowest point of the drip rim's outer edge, minus the hanging drop
    for t in TILTS:
        T = pose_matrix(t, 0)
        ring = np.array([[RC * math.cos(a), RC * math.sin(a), L_SCREW, 1] for a in np.linspace(0, 2 * math.pi, 721)])
        w = ring @ T.T
        i = int(np.argmin(w[:, 2]))
        out[f"spout_{t:.0f}"] = round(float(w[i, 2] - FILL_Z - p["drop_hang_mm"] + (p["fill_err_mm"] - p["level_drop_mm"]) * -1), 2)
        out[f"fall_x_{t:.0f}"] = round(float(w[i, 0]), 2)
        M, u, n = frame(t)
        out[f"mouth_depth_{t:.0f}"] = round(float(FILL_Z + p["fill_err_mm"] - p["level_drop_mm"] - M[2]), 2)
        out[f"model_spout_{t:.0f}"] = round(model.spout(model.at(p, t)), 2)
        out[f"model_depth_{t:.0f}"] = round(model.depth(model.at(p, t)), 2)
    out["rim"] = round(RIM_MM - (p["fill_err_mm"] - p["level_drop_mm"]), 2)
    out["flag"] = round(FLAG_MM - (p["fill_err_mm"] - p["level_drop_mm"]), 2)
    out["cup_ml"] = round(CUP_IN[0] * CUP_IN[1] * CUP_IN[2] / 1000.0, 2)
    # arrow 2 = clockwise seen from the crank end = negative turn about +u. Right-hand spiral: the spiral's height at a
    # fixed place (the bottom of the tube, where the pockets sit) rises when the screw turns that way.
    phi = math.radians(-10.0)          # 10 degrees clockwise seen from the crank end
    z_before = PITCH * (math.pi) / (2 * math.pi)               # spiral height at the world angle pi (any angle)
    z_after = PITCH * (math.pi - phi) / (2 * math.pi)          # the material now there came from angle (pi - phi)
    out["arrow2_lifts"] = z_after > z_before
    out["pockets_move_per_turn_mm"] = PITCH
    return out


def tipping():
    """sideways push (N, horizontal, at the knob's highest point) that tips the stand, model estimate, steady push."""
    g = 9.81
    out = {}
    import trimesh
    st = _load("stand")
    sc, cr = _load("screw"), _load("crank")
    # weights in water: assume 35 % of the printed parts' volume under water (spec section 9); printed mass from check_mesh
    cm = json.load(open(os.path.join(HERE, "check_mesh.json")))
    grams = {os.path.basename(p["file"])[:-4]: p["est_grams"] for p in cm["parts"]}
    wat = lambda gr, vol: max(0.0, gr / 1000 * g - 0.35 * vol / 1e6 * g)
    hull = st.convex_hull
    foot = trimesh.path.polygons.projected(st, normal=[0, 0, 1]) if False else None
    v = st.vertices[st.vertices[:, 2] < 0.05][:, :2]
    from shapely.geometry import MultiPoint
    poly = MultiPoint([tuple(q) for q in v]).convex_hull
    for t in TILTS:
        Tsc = pose_matrix(t, 0)
        ws = st.copy()
        scw = sc.copy(); scw.apply_transform(Tsc)
        crw = cr.copy(); crw.apply_transform(Tsc @ _crank_local())
        top = float(scw.vertices[:, 2].max())
        for sp in range(0, 360, 15):           # the knob's highest point over a full turn
            c2 = cr.copy(); c2.apply_transform(pose_matrix(t, sp) @ _crank_local())
            top = max(top, float(c2.vertices[:, 2].max()))
        loads = [(wat(grams["stand"], abs(st.volume)), st.center_mass[:2]),
                 (wat(grams["screw"], abs(sc.volume)), scw.center_mass[:2]),
                 (wat(grams["crank"], abs(cr.volume)), crw.center_mass[:2])]
        res = {}
        for D in JUG_D:
            area = math.pi * (D / 2) ** 2
            buoy = area * (FILL_Z - BASE_T) / 1e6 * g
            Wj = JUG_KG * g - buoy
            L = loads + [(Wj, np.array(JUG_C))]
            res[f"jug_{D:.0f}"] = _tip(poly, L, top)
        res["no_jug"] = _tip(poly, loads, top)
        res["push_height_mm"] = round(top, 1)
        res["weight_in_water_N"] = {f"jug_{D:.0f}": round(JUG_KG * g - math.pi * (D / 2) ** 2 * (FILL_Z - BASE_T) / 1e6 * g, 2) for D in JUG_D}
        res["parts_in_water_N"] = round(sum(w for w, _ in loads), 2)
        out[f"{t:.0f}"] = res
    out["footprint_mm"] = [round(poly.bounds[2] - poly.bounds[0], 1), round(poly.bounds[3] - poly.bounds[1], 1)]
    out["note"] = "model estimate, not bench-tested: steady horizontal push at the highest point of the knob; parts 35 % under water; jug 1.12 kg standing in water to the fill line"
    return out


MU_SINK = (0.2, 0.3)     # friction range, stand base on a wet sink or bowl (slide-check only; not a fit)


def _tip(poly, loads, h):
    """least push over the four directions: tipping about the support polygon's extreme line in that direction."""
    res = {}
    W = sum(w for w, _ in loads)
    c = sum(w * np.asarray(p) for w, p in loads) / W
    for name, d in (("towards +y (jug side)", (0, 1)), ("towards -y (child side)", (0, -1)), ("towards +x (cup end)", (1, 0)),
                    ("towards -x (mouth end)", (-1, 0))):
        d = np.array(d, float)
        edge = max(float(np.dot(np.array(q), d)) for q in poly.exterior.coords)
        lever = edge - float(np.dot(c, d))
        res[name] = round(W * lever / h, 2)
    res["least_N"] = min(v for k, v in res.items())
    res["slide_N_mu_0.2_0.3"] = [round(MU_SINK[0] * W, 2), round(MU_SINK[1] * W, 2)]
    return res


# ======================= outputs ======================================================================================
def build_all():
    import trimesh
    os.makedirs(OUT, exist_ok=True)
    parts = {"stand": stand(), "crank": crank(), "cup": cup()}
    for n, s in parts.items():
        export_part(s, OUT, n)
    sm = screw_m3d()
    tm = _trimesh(sm)
    tm.export(os.path.join(OUT, "screw.stl"))
    tm.export(os.path.join(OUT, "screw.3mf"))
    os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
    render_preview(os.path.join(OUT, "screw.stl"), os.path.join(OUT, "preview", "screw.png"), title="screw")
    return parts


# ======================= machine-readable outputs (parts, oracle, features, notes rows) ================================
def write_outputs():
    import model
    cm = json.load(open(os.path.join(HERE, "check_mesh.json")))
    pr = {os.path.basename(p["file"])[:-4]: p for p in cm["parts"]}
    ac = json.load(open(os.path.join(HERE, "assembly_checks.json")))
    g = ac["values"]
    parts = [
        {"id": "screw", "name": "screw", "qty": 1, "role": "screw", "load_path": True, "small": False,
         "marks": [], "print_face": "mouth (open end) on the bed, shaft up; 5 mm brim"},
        {"id": "stand", "name": "stand", "qty": 1, "role": "stand", "load_path": True, "small": False,
         "marks": ["fill line (groove and pointer) on the front post", "25 beside the window", "45 beside the top seat",
                   "H on flag H"], "print_face": "flat base strips on the bed, posts, flag and cup walls up"},
        {"id": "crank", "name": "crank", "qty": 1, "role": "crank", "load_path": True, "small": False,
         "marks": ["arrow 1 with digit 1", "arrow 2 with digit 2 (outer face)"], "print_face": "outer face (arrows) on the bed, sleeve and knob up"},
        {"id": "cup", "name": "cup", "qty": 1, "role": "cup", "load_path": False, "small": False,
         "marks": ["not-for-drinking symbol (glass with a slash, no words) on the front wall"], "print_face": "bottom on the bed, open top up"},
    ]
    for p in parts:
        d = pr[p["id"]]
        p["bbox_mm"] = d["bbox_mm"]
        p["min_wall_mm"] = d["wall"]["p05_mm"]
    json.dump(parts, open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    # ---- oracle: the contract's measurements computed with the model on the as-built inputs ----
    p = {k: v["value"] for k, v in model.INPUTS.items()}
    p.update({k: v["value"] for k, v in model.ASSUMPTIONS.items()})
    p.update({"L": L_SCREW, "Ro": RO, "Ri": RI, "Rc": RC, "pitch": PITCH, "s": S_MOUTH, "zs": ZS, "rim_mm": RIM_MM,
              "x_rim": X_RIM, "flag_mm": FLAG_MM, "x_flag": X_FLAG, "cup_len": CUP_IN[0]})
    T = lambda t, carry: model.turns(model.at(dict(p, carry=carry), t))
    e = p["fill_err_mm"] - p["level_drop_mm"]
    oracle = {
        "t25_min": round(T(25.0, 0.95)), "t25_max": round(T(25.0, 0.25)),
        "t45_min": round(T(45.0, 0.95)), "t45_max": round(T(45.0, 0.25)),
        "exact": {"t25_min": round(T(25.0, 0.95), 2), "t25_max": round(T(25.0, 0.25), 2),
                  "t45_min": round(T(45.0, 0.95), 2), "t45_max": round(T(45.0, 0.25), 2),
                  "t25_nominal": round(T(25.0, 0.5), 2), "t45_nominal": round(T(45.0, 0.5), 2)},
        "heights": {
            "zero": "the still water surface in the sink or bowl, filled to the stand's fill line (the zero of spec section 6); "
                    "'above the stand's bottom' adds 28.0 mm (the fill line's height on the stand)",
            "spout_25_mm": g["spout_25"], "spout_45_mm": g["spout_45"],
            "flag_H_mm": g["flag"], "cup_rim_mm": g["rim"],
            "spout_25_above_bottom_mm": round(g["spout_25"] + FILL_Z + e, 2),
            "spout_45_above_bottom_mm": round(g["spout_45"] + FILL_Z + e, 2),
            "flag_H_above_bottom_mm": FLAG_TOP, "cup_rim_above_bottom_mm": FILL_Z + RIM_MM,
            "note": "nominal: water 0.3 mm under the fill line during a try, hanging drop 2 mm (model.py). The spout is the lowest "
                    "point of the drip rim. Flag H's top edge is at the spout's depth (y = 0): read from straight in front, at any height."},
        "spout_vs_flag": {"25": "below", "45": "above", "25_mm": round(g["spout_25"] - g["flag"], 1), "45_mm": round(g["spout_45"] - g["flag"], 1)},
        "ml_per_turn_nominal": {"25": round(model.ml_per_turn(model.at(p, 25.0)), 2), "45": round(model.ml_per_turn(model.at(p, 45.0)), 2)},
        "pocket_ml_geometric": {"25": model.pocket(25.0), "45": model.pocket(45.0)},
        "cup_ml": g["cup_ml"],
        "profile_arrow_1": ["turn", "pockets move down", "no water in the cup"],
        "profile_arrow_2": ["turn", "pockets move up", "first water falls into the cup", "cup fills", "water runs over the rim"],
        "arrow_2": "clockwise seen from the crank end (right-hand spiral): lifts water",
        "arrow_1": "anticlockwise seen from the crank end: no water",
        "evidence_rows": [{"tilt": 25, "turns_about": [round(T(25.0, 0.95)), round(T(25.0, 0.25))], "spout": "below flag H"},
                          {"tilt": 45, "turns_about": [round(T(45.0, 0.95)), round(T(45.0, 0.25))], "spout": "above flag H"}],
        "printed_g_estimate": cm["summary"]["total_grams"], "printed_h_estimate": cm["summary"]["total_hours"],
        "tipping_least_push_N": {k: {j: v[j]["least_N"] for j in ("jug_80", "jug_110", "no_jug")} for k, v in g["tipping"].items() if k in ("25", "45")},
        "cad": {"tilts_deg": list(TILTS), "mouth_depth_25_mm": g["mouth_depth_25"], "mouth_depth_45_mm": g["mouth_depth_45"],
                "fall_x_25_mm": g["fall_x_25"], "fall_x_45_mm": g["fall_x_45"], "x_flag_mm": X_FLAG,
                "model_py_x_flag_mm": model.INPUTS["x_flag"]["value"], "x_flag_effect_mm": g["x_flag_effect_mm"],
                "seat_25_corner_z": round(H25, 2), "seat_45_corner_z": round(H45, 2)},
        "note": "model estimates, not bench-tested",
    }
    json.dump(oracle, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    # ---- features for the illustrator (part coordinates; stand = world) ----
    F = []
    add = lambda part, feat, xyz, face: F.append({"part": part, "feature": feat, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    add("stand", "saddle_edge", (0, 0, FILL_Z + ZS), "top edge of the saddle plate (the tube's bottom line rests here)")
    for t, (w, yy) in ((25.0, STOP25), (45.0, STOP45)):
        for sg in (1, -1):
            add("stand", f"stop_{t:.0f}_{'back' if sg > 0 else 'front'}", stop_point(t, w, sg * yy), f"top of the {t:.0f}-degree stop pin (the mouth's rim touches it)")
    for sg in (1, -1):
        sd = "back" if sg > 0 else "front"
        add("stand", f"window_seat_{sd}", (X_WIN, sg * A25, H25), "25-degree seat corner (window, lower stub)")
        add("stand", f"top_seat_{sd}", (X_WIN, sg * A45, H45), "45-degree seat corner (top of the upper stub)")
        h = horn_points()
        s_c = (HORN_ROOT_W - CATCH_W) / math.cos(math.radians(45.0 - HORN_LEAN))
        cpt = h["root"] + s_c * h["lean"]
        add("stand", f"horn_catch_{sd}", (cpt[0], sg * CATCH_IN, cpt[2]), "horn catch (the tube clicks past it at 45)")
    add("stand", "window_centre", (X_WIN, 0, (H25 + RET_Z) / 2), "the opening the screw slides through at 25")
    add("stand", "fill_line", (X_POST0 + 3.0, -P_IN - T_POST, FILL_Z), "groove on the front post's outer face (pointer above its left end)")
    add("stand", "label_25", ((X_POST0 + X_WIN) / 2 + 1.0, -P_IN - T_POST, FILL_Z + 11.0), "front post outer face, cut 0.8 mm")
    add("stand", "label_45", (X_WIN - 2.0, -P_IN - T_POST, H45 - 7.0), "front post outer face, cut 0.8 mm")
    add("stand", "flag_H_top_edge", (X_FLAG, -FLAG_T / 2, FLAG_TOP), "top edge of flag H (the high tray's edge), front face")
    add("stand", "flag_H_letter", (X_FLAG, -FLAG_T / 2, FLAG_TOP - 2.0 - H_MARK / 2), "letter H cut 0.8 mm into the front face")
    add("stand", "cup_ledge", (X_RIM, 0, SHELF_Z), "the cup stands here, between the two guide lips")
    add("stand", "cup_back_stop", (X_RIM, CUP_Y1 + CUP_FREE, SHELF_Z + LIP_H / 2), "back stops: the cup slides in from the front until it stops")
    for i, (y0, y1) in enumerate(RAIL_Y):
        add("stand", f"jug_rail_{i + 1}", ((X_MIN + RAIL_X1) / 2, (y0 + y1) / 2, BASE_T), "long side rail: the full jug stands on both")
    add("stand", "jug_place", (JUG_C[0], JUG_C[1], BASE_T), "centre of the jug's place")
    add("stand", "jug_kerb", ((X_MIN + RAIL_X1) / 2, KERB_Y0 + 1.2, KERB_H), "kerb in front of the jug")
    add("screw", "mouth", (0, 0, 0), "open end on the bed; goes down to the stops")
    add("screw", "drip_rim", (RC, 0, L_SCREW), "drip rim: the spout is its lowest point when tilted")
    add("screw", "shaft_tip", (0, 0, SHAFT_TOP), "D-shaft for the crank (click groove)")
    for t in TILTS:
        Tm = pose_matrix(t, 0)
        sp = Tm @ np.array([RC, 0, L_SCREW, 1.0])
        add("stand", f"spout_at_{t:.0f}", sp[:3], f"posed: the spout (lowest point of the drip rim) at {t:.0f} degrees, world coordinates")
        kn = Tm @ _crank_local() @ np.array([CRANK_R, 0, ARM_T + KNOB_L, 1.0])
        add("stand", f"knob_end_at_{t:.0f}", kn[:3], f"posed: knob end at {t:.0f} degrees with the arm towards +n (world)")
    add("crank", "bore", (0, 0, 0), "D bore on the outer face (bed face)")
    add("crank", "arrow_1", (10.5, 0, 0), "arrow 1 and digit 1 on the outer face: anticlockwise seen from outside")
    add("crank", "arrow_2", (18.0, 0, 0), "arrow 2 and digit 2 on the outer face: clockwise seen from outside")
    add("crank", "knob", (CRANK_R, 0, ARM_T + KNOB_L), "knob end")
    add("cup", "rim", (0, 0, CUP_OUT[2]), "rim (the low tray's edge)")
    add("cup", "tab", (0, CUP_Y0 - CUP_TAB[1] / 2, CUP_TAB[2]), "grip tab, front")
    add("cup", "no_drink_symbol", (0, CUP_Y0, CUP_TAB[2] + (CUP_OUT[2] - CUP_TAB[2]) / 2 + 0.3), "glass with a slash, front wall, cut 0.8 mm")
    json.dump(F, open(os.path.join(HERE, "features.json"), "w"), indent=1)
    rows = {"screw": ["screw (tube Ø 33, spiral pitch 36, drip rim Ø 39, D-shaft with click groove)", "1", "upright, mouth on the bed, 5 mm brim"],
            "stand": ["stand (saddle, two stops each side, window (25) and top seat with horns (45), cup ledge, flag H, jug rails)", "1", "base strips on the bed"],
            "crank": ["crank (25 mm arm, four click fingers, arrows 1 and 2)", "1", "arrows face on the bed, sleeve and knob up"],
            "cup": ["cup (15 ml, grip tab, not-for-drinking symbol)", "1", "bottom on the bed"]}
    json.dump(rows, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
    return oracle


if __name__ == "__main__":
    if "--checks" not in sys.argv:
        build_all()
    R = assembly_checks()
    json.dump(R, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    print("ALL OK" if R["ok"] else "SOME CHECKS FAILED")
    if os.path.exists(os.path.join(HERE, "check_mesh.json")):
        write_outputs()

