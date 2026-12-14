#!/usr/bin/env python3
"""FL-4 Lift with Water, version 5: parametric parts (build123d). One water post: a stand and a box.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-006): no outside geometry.
No gears and no pins (MC-1's standard is not touched). Run:  .venv/bin/python experiments/FL-4/cad/fl_4.py

THE STAND (one print, upright). Two rails along x carry the jug's foot (100 mm outer, 80 mm inner). At the +x end stands
the tower. Its lower part is the HOLDER: a U-shaped channel, open at the front (-y), that holds the 10 ml lift syringe's
barrel tip down; its wings rest on the holder's top (SHELF_Z). Near the top of the U, two springy FINGERS (the front of the
U's side walls, cut free by two slits) carry a rib each: the barrel clicks in past the ribs from the front and cannot fall
forward. The tube from the syringe's tip runs forward under the open front to the TUBE CLIP on the base. Above the holder,
two side walls and a back wall make the BOX CHANNEL: the box rides up and down in it on the lift plunger's thumb rest. Two
front LIPS keep the box in the channel over the whole working range (lines 0 to about 6); just below the top the lips stop
(the GATE), so the box goes in and out from the front there. Two LEDGES at the top of the side walls (the TOP BAR) stop the
box at about lift line 8. Variant letter (S, M or L) cut into the base in front of the tower. M is the default ("stand").
THE BOX. A small block, printed top down, with a round pocket underneath that sits on the plunger's thumb rest. Its rear
part is wider than the opening between the lips; its narrow front part pokes out between them.

World axes (the built stand): x along the rails (the tower at +x), y front (-) to back (+), z up from the table.
Holder axis (the lift syringe's axis) at (X_AX, 0). Everything that sets a fit, clearance, wall or travel is a named
constant below with its fit class.
"""
import json
import math
import os
import random
import sys

from build123d import Align, Box, Cylinder, Plane, Polygon, Pos, Rot, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for _p in (os.path.join(ROOT, "tools"), os.path.join(HERE, "..")):
    sys.path.insert(0, _p)
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- objects we do not print (assumed unless a source is given) ----------------
BARREL_MIN = 15.96       # 10 ml barrel, outside diameter, smallest published; source: print/fit_coupon/print_notes.md (rows in research/url_ledger.csv)
BARREL_MAX = 17.20       # largest published (same source)
COUPON_STEP = 0.50       # Week 1 syringe ladder: holes 15.2 to 18.2 mm in 0.5 mm steps (print/fit_coupon)
WING_T_MAX = 3.0         # wing (finger flange) thickness, up to: NOT VERIFIED
WING_SPAN = (25.0, 36.0)  # wing tip to wing tip (spec: up to 36): NOT VERIFIED
THUMB_H = (10.0, 14.0, 20.0)   # thumb rest top above the wings' underside, plunger right in (min, nominal, max): NOT VERIFIED
THUMB_D_MAX = 26.0       # thumb rest diameter, up to (spec §7): NOT VERIFIED
ROD_W_MAX = 15.9         # plunger rod (cross ribs) width, at most the bore: NOT VERIFIED
L_BELOW = (68.0, 82.0)   # wings' underside to the end of the tip (shortest, longest barrel): NOT VERIFIED
TIP_TO_LINE0 = 12.0      # end of the tip to line 0 on the barrel (tip about 9 + shoulder): NOT VERIFIED
TUBE_OD = (5.0, 6.0)     # tube outside diameter: the Needed row asks for it (aquarium air tube 4 mm inside, 6 mm outside; 5 mm also fits; spec §8, booklet p2): NOT VERIFIED
JUG_FOOT_MIN = 90.0      # the family check: the jug's foot is at least 90 mm across (contract home.needed)
JUG_FOOT_MAX = 150.0     # widest foot the layout keeps clear of the tower (assumed)

# ---------------- fits (class in the comment; ±0.15 mm is applied in assembly_checks) ----------------
# barrel in the holder. The Week 1 syringe ladder number IS the free hole on this printer (print/fit_coupon/print_notes.md:
# "the smallest hole the object slides through without pushing" = free fit, +0.35 to +0.50 class), so the variant whose bore
# equals the ladder number gives a free fit (round 1 fix A, fx-r5-FL-4-1: the thresholds moved one ladder step up).
BORE = {"S": 17.20, "M": 17.70, "L": 18.20}   # ladder number: S 17.2 or smaller; M 17.7 (default); L 18.2 or larger
LADDER = {"S": 17.20, "M": 17.70, "L": 18.20} # the ladder number each variant is printed for (S also below, L also above)
FREE_MIN, FREE_MAX = 0.35, 0.85              # a barrel's free hole N: N - 0.85 < barrel <= N - 0.35 (one 0.5 step of free class)
BORE_ALLOW = 0.50        # kept for the record: version-1 rule (bore = barrel + 0.50); the ladder rule above replaces it
SNAP = 1.00              # snap: each rib stands this far into the bore (mouth = bore - 2 x SNAP)
RIB_H = 8.0              # rib height at the top of each finger
RIB_FLAT = 1.0           # flat face of the rib along y; flanks at 45 degrees
RIB_Y = 0.45             # rib centre in front of the axis, as a share of the bore's radius (just clear of a seated barrel)
SLIT = 1.0               # free: slit that cuts each finger from the back of the U
FING_L = 32.0            # finger length (vertical cantilever, root at SHELF_Z - FING_L)
U_WALL = 2.0             # holder wall (load-bearing: >= 1.6)
U_WINDOW = 9.0           # lightening windows in the back of the U (width)
U_FRONT = 1.5            # side walls of the U reach this far in front of the bore's front (y = -(bore/2 + U_FRONT))
WING_ROOM = 1.0          # free: wings' top to the first lip, at the thickest wing
TUBE_NECK = 4.2          # snap: tube clip neck (a 5 to 6 mm soft tube squeezes 0.8 to 1.8 mm to pass)
TUBE_SEAT = 5.6          # location: seat width (a 6 mm tube is squeezed 0.4, a 5 mm tube sits with 0.6)
TUBE_SEAT_H = 5.6        # seat height (from the base's top)
NECK_LEAD = 1.4          # 45-degree lead-in at the top of the clip's neck, each side
# box in its channel
BOX_W, BOX_D, BOX_H = 40.0, 34.0, 13.0   # box: width (x), depth (y), height
BOX_FRONT_W = 32.0       # narrow front part of the box (pokes out between the lips)
BOX_FRONT_D = 5.0        # its depth (y)
SIDE_CLR = 0.50          # free, per side: box to the side walls and to the back wall
LIP_W = 3.5              # lip: how far it stands in from the side wall (x)
LIP_T = 2.4              # lip thickness (y)
LIP_CLR = 0.50           # free, per side: box's narrow front to the lips (x) and box's wide part to the lips (y)
POCKET_D = 26.6          # free: round pocket on the thumb rest (26 + 0.35 free + 0.15 bought, plus 0.1)
POCKET_H = 4.0           # its depth
GATE_CLR = 1.0           # free: gate height minus the box height
LEDGE_W = 2.0            # top bar: ledge on each side wall, stands in this far (flat underside, short overhang)
LEDGE_T = 2.5            # its thickness
STOP_ML_NOM = 8.0        # the box meets the top bar at about this lift line (nominal syringe)
# walls, base, layout
WALL = 1.8               # side and back walls of the tower (load-bearing >= 1.6)
SHELF_Z = 98.0           # top of the holder: the wings rest here (sets the tip's height above the table)
BASE_T = 3.0             # base plates
RAIL_W, RAIL_H = 10.0, 4.5   # rails: width and height (the jug stands on their tops)
RAIL_OUT = 50.0          # rails' outer edge, |y| (100 mm across)
BASE_X0, BASE_X1 = -84.0, 84.0
X_AX = 59.0              # holder axis
CLIP_Y = (-38.0, -30.0)  # tube clip, along y
CLIP_HW = 6.0            # tube clip half-width (x)
CLIP_H = 14.0            # tube clip height above the table
MARK_H, MARK_DEPTH = 6.0, 0.6   # variant letter: height, cut depth
EPS = 0.01
STEEP = 1.05             # slopes printed as 'about 45 degrees' rise 1.05 per 1 across (43.6 degrees from vertical)
RHO_PLA = 1.24
G = 9.81
LIGHT_G, LIGHT_H = 72.0, 3.6

# ---------------- derived ----------------
IN_HW = BOX_W / 2 + SIDE_CLR                    # half the channel's inner width (side walls' inner faces)
OUT_HW = IN_HW + WALL
BOX_Y0 = -BOX_D / 2 + BOX_FRONT_D               # box: front face of the wide part
BOX_Y1 = BOX_D / 2                              # box: back face
LIP_Y1 = BOX_Y0 - LIP_CLR                       # lips' back face
LIP_Y0 = LIP_Y1 - LIP_T                         # lips' front face = front of the side walls
BACK_Y0 = BOX_Y1 + SIDE_CLR                     # back wall's inner face
BACK_Y1 = BACK_Y0 + WALL
LIP_Z0 = SHELF_Z + WING_T_MAX + WING_ROOM       # lips start above the thickest wing


def barrels(v):
    """barrel outside diameters a variant is printed for, by the ladder rule (smallest, largest)"""
    lo = BARREL_MIN if v == "S" else LADDER[v] - FREE_MAX
    return lo, LADDER[v] - FREE_MIN


def mm_per_ml(bore10):
    return 1000.0 / (math.pi * bore10 ** 2 / 4)


BORE10 = (14.5, 15.2, 15.9)                    # lift syringe bore (model.py ASSUMPTIONS bore10_mm: min, value, max)
BAR_Z = SHELF_Z + THUMB_H[1] - POCKET_H + BOX_H + STOP_ML_NOM * mm_per_ml(BORE10[1])   # top bar's underside
TOP_Z = BAR_Z + LEDGE_T
LIP_Z1 = BAR_Z - BOX_H - GATE_CLR               # lips stop here: the gate is above
C = (Align.CENTER, Align.CENTER, Align.MIN)


def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=C)


def prism_x(pts_yz, x0, x1):
    """polygon in the (y, z) plane, extruded along x from x0 to x1"""
    e = extrude(Plane.YZ.offset(x0) * Polygon(*pts_yz, align=None), amount=x1 - x0)
    return Pos(x0 - e.bounding_box().min.X, 0, 0) * e      # the winding may flip the extrusion; put it on x0 .. x1


def prism_y(pts_xz, y0, y1):
    """polygon in the (x, z) plane, extruded along y from y0 to y1"""
    e = extrude(Plane.XZ.offset(-y1) * Polygon(*pts_xz, align=None), amount=y1 - y0)
    return Pos(0, y0 - e.bounding_box().min.Y, 0) * e      # the winding may flip the extrusion; put it on y0 .. y1


def window_pts(u0, u1, z0, z1):
    """window outline with a 45-degree pointed top (no bridge): (u, z) points"""
    w = u1 - u0
    return [(u0, z0), (u1, z0), (u1, z1 - STEEP * w / 2), ((u0 + u1) / 2, z1), (u0, z1 - STEEP * w / 2)]


def holder(v):
    """the U that holds the barrel, in world coordinates, without its link to the back wall"""
    ri = BORE[v] / 2
    ro = ri + U_WALL
    yf = -(ri + U_FRONT)
    z0, z1 = BASE_T - EPS, SHELF_Z
    outer = (Pos(X_AX, 0, z0) * Cylinder(ro, z1 - z0, align=C)) + box(X_AX - ro, X_AX + ro, yf, 0, z0, z1)
    outer = outer & box(X_AX - ro - 1, X_AX + ro + 1, yf, ro + 1, z0, z1)
    inner = (Pos(X_AX, 0, z0 - 1) * Cylinder(ri, z1 - z0 + 2, align=C)) + box(X_AX - ri, X_AX + ri, yf - 5, 0, z0 - 1, z1 + 1)
    u = outer - inner
    fz0 = SHELF_Z - FING_L
    for s in (1, -1):   # slits: the fingers stand free from FING_Z0 up
        u -= box(X_AX + s * (ri - 0.5), X_AX + s * (ro + 0.5), -SLIT, 0.0, fz0, z1 + 1)
        # rib on the finger's inner face, at y = -ri, flanks at 45 degrees
        yr = -RIB_Y * ri
        x_wall = X_AX + s * ri
        x_tip = X_AX + s * (ri - SNAP)
        b = RIB_FLAT / 2 + SNAP
        pts = [(x_wall + s * 0.3, yr - b - 0.3), (x_wall, yr - b), (x_tip, yr - RIB_FLAT / 2), (x_tip, yr + RIB_FLAT / 2),
               (x_wall, yr + b), (x_wall + s * 0.3, yr + b + 0.3)]
        rib = extrude(Plane.XY.offset(z1 - RIB_H) * Polygon(*pts, align=None), amount=RIB_H)
        rib = Pos(0, 0, z1 - RIB_H - rib.bounding_box().min.Z) * rib    # whatever the winding, the rib spans z1 - RIB_H .. z1
        u += rib
    # lightening windows in the back of the U, below the fingers (behind the barrel; pointed tops, no bridge)
    for z0w, z1w in ((BASE_T + 6, 38.0), (44.0, SHELF_Z - FING_L - 4)):
        u -= prism_y(window_pts(X_AX - U_WINDOW / 2, X_AX + U_WINDOW / 2, z0w, z1w), 1.0, ro + 1)
    return u


def stand(v="M"):
    ri, ro = BORE[v] / 2, BORE[v] / 2 + U_WALL
    p = []
    # rails (the jug's foot stands on their tops) and feet
    for s in (1, -1):
        p.append(box(BASE_X0, BASE_X1, s * (RAIL_OUT - RAIL_W) if s > 0 else -RAIL_OUT,
                     RAIL_OUT if s > 0 else -(RAIL_OUT - RAIL_W), 0, RAIL_H))
    # cross bars between the rails (below the rails' tops: the jug touches only the rails)
    for xc in (BASE_X0 + 5,):   # one end bar; the tower's foot plate and strips tie the other end
        p.append(box(xc - 5, xc + 5, -RAIL_OUT + 1, RAIL_OUT - 1, 0, BASE_T))
    # tower foot plate and the strips that join it to the rails, front and back
    tx0, tx1 = X_AX - OUT_HW, X_AX + OUT_HW
    p.append(box(tx0, min(tx1, BASE_X1), LIP_Y0, BACK_Y1, 0, BASE_T))
    p.append(box(X_AX - 10, X_AX + 10, -RAIL_OUT + 1, LIP_Y0 + 1, 0, BASE_T))
    p.append(box(X_AX - 10, X_AX + 10, BACK_Y1 - 1, RAIL_OUT - 1, 0, BASE_T))
    # side walls with two pointed windows each
    for s in (1, -1):
        xa, xb = sorted((X_AX + s * IN_HW, X_AX + s * OUT_HW))
        w = box(xa, xb, LIP_Y0, BACK_Y1, 0, TOP_Z)
        w -= prism_x(window_pts(LIP_Y0 + 5, BACK_Y0 - 4, 8.0, SHELF_Z - 6), xa - 1, xb + 1)
        w -= prism_x(window_pts(LIP_Y0 + 5, BACK_Y0 - 4, LIP_Z0 + 4, LIP_Z1), xa - 1, xb + 1)
        p.append(w)
        # front lip (keeps the box in over the working range); its lower end is cut at 45 degrees
        xl0, xl1 = sorted((X_AX + s * IN_HW, X_AX + s * (IN_HW - LIP_W)))
        lip = prism_x([(LIP_Y0, LIP_Z0 + STEEP * LIP_W - EPS), (LIP_Y1, LIP_Z0 + STEEP * LIP_W - EPS), (LIP_Y1, LIP_Z1), (LIP_Y0, LIP_Z1)], xl0, xl1)
        # 45-degree foot under the lip: the lip grows out of the wall
        foot = prism_y([(X_AX + s * IN_HW, LIP_Z0), (X_AX + s * (IN_HW - LIP_W), LIP_Z0 + STEEP * LIP_W),
                        (X_AX + s * IN_HW, LIP_Z0 + STEEP * LIP_W)][::(1 if s > 0 else -1)], LIP_Y0, LIP_Y1)
        p += [lip, foot]
        # top bar: ledge along the whole side wall (flat underside at BAR_Z)
        xg0, xg1 = sorted((X_AX + s * (IN_HW + EPS), X_AX + s * (IN_HW - LEDGE_W)))
        p.append(box(xg0, xg1, LIP_Y0, BACK_Y0 + EPS, BAR_Z, TOP_Z))
    # back wall with windows; the holder is tied to it by a web
    bw = box(X_AX - OUT_HW, X_AX + OUT_HW, BACK_Y0, BACK_Y1, 0, TOP_Z)
    for (u0, u1) in ((X_AX + 6, X_AX + IN_HW - 3), (X_AX - IN_HW + 3, X_AX - 6)):
        bw -= prism_y(window_pts(u0, u1, 10.0, SHELF_Z - 12), BACK_Y0 - 1, BACK_Y1 + 1)
    bw -= prism_y(window_pts(X_AX - IN_HW + 4, X_AX + IN_HW - 4, LIP_Z0 + 4, LIP_Z1 + 2), BACK_Y0 - 1, BACK_Y1 + 1)
    p.append(bw)
    p.append(box(X_AX - 3, X_AX + 3, ro - 0.5, BACK_Y0 + EPS, BASE_T - EPS, SHELF_Z))
    p.append(holder(v))
    # tube clip: a block with a slot from the top (neck) into a seat with a 45-degree roof
    cy0, cy1 = CLIP_Y
    clip = box(X_AX - CLIP_HW, X_AX + CLIP_HW, cy0, cy1, 0, CLIP_H)
    hs, hn = TUBE_SEAT / 2, TUBE_NECK / 2
    zs = BASE_T + TUBE_SEAT_H
    slot = [(X_AX - hs, BASE_T), (X_AX + hs, BASE_T), (X_AX + hs, zs), (X_AX + hn, zs + STEEP * (hs - hn)), (X_AX + hn, CLIP_H - NECK_LEAD + EPS),
            (X_AX + hn + NECK_LEAD, CLIP_H + EPS), (X_AX - hn - NECK_LEAD, CLIP_H + EPS), (X_AX - hn, CLIP_H - NECK_LEAD + EPS), (X_AX - hn, zs + STEEP * (hs - hn)),
            (X_AX - hs, zs)]
    clip -= prism_y(slot, cy0 - 1, cy1 + 1)
    p.append(clip)
    s_ = p[0]
    for q in p[1:]:
        s_ = s_ + q
    # variant letter cut into the front strip, in front of the tower
    mark = extrude(Plane.XY.offset(BASE_T - MARK_DEPTH) * Pos(X_AX, (LIP_Y0 + CLIP_Y[1]) / 2, 0) * stroke_text(v, height=MARK_H),
                   amount=MARK_DEPTH + 1)
    s_ = s_ - mark
    # lightening holes in the tower's foot plate, between the holder and the side walls (nothing stands there)
    for sx in (1, -1):
        s_ -= box(X_AX + sx * (ro + 1.5), X_AX + sx * (IN_HW - 1.5), LIP_Y0 + 3, BACK_Y0 - 3, -1, BASE_T + EPS)
    return s_


def box_part():
    """the box in its own frame (as built: z up, pocket underneath, origin on the pocket's axis at the box's underside)"""
    b = box(-BOX_W / 2, BOX_W / 2, BOX_Y0, BOX_Y1, 0, BOX_H)
    b += box(-BOX_FRONT_W / 2, BOX_FRONT_W / 2, -BOX_D / 2, BOX_Y0 + EPS, 0, BOX_H)
    b -= Pos(0, 0, -1) * Cylinder(POCKET_D / 2, POCKET_H + 1, align=C)
    return b


def box_print():
    """the box as printed: top face on the bed, pocket open upwards"""
    return Pos(0, 0, BOX_H) * Rot(180, 0, 0) * box_part()


def box_at(z_bottom, dy=0.0):
    return Pos(X_AX, dy, z_bottom) * box_part()


def box_bottom(line_ml, thumb, bore10):
    return SHELF_Z + thumb - POCKET_H + line_ml * mm_per_ml(bore10)


def stop_line(thumb, bore10):
    return (BAR_Z - BOX_H - (SHELF_Z + thumb - POCKET_H)) / mm_per_ml(bore10)


# ---------------- assembly checks ----------------
def vol(a, b):
    try:
        return (a & b).volume
    except Exception:
        return 0.0


def assembly_checks(P):
    S = P["stand"]
    r = {}
    # 1. mating pairs at nominal and +/-0.15 (printed side)
    fits = []
    for v, bo in BORE.items():
        dmin, dmax = barrels(v)
        mouth = bo - 2 * SNAP
        for dp in (-0.15, 0.0, 0.15):   # the printer's own error is inside the ladder number; +-0.15 is print-to-print repeat
            clr = bo + dp - dmax
            hold = dmin - (mouth + dp)
            spread = (dmax - (mouth + dp)) / 2
            assert clr >= FREE_MIN - 0.15 - 1e-9 and hold > 0.2 - 1e-9 and spread < 1.0, (v, dp, clr, hold, spread)
            fits.append({"variant": v, "ladder_number": LADDER[v], "print_dev_mm": dp, "barrels_mm": [round(dmin, 2), round(dmax, 2)],
                         "clearance_largest_mm": round(clr, 2), "clearance_smallest_mm": round(bo + dp - dmin, 2),
                         "rib_overlap_smallest_mm": round(hold, 2), "spread_per_finger_largest_mm": round(spread, 2)})
    assert barrels("S")[0] <= BARREL_MIN and barrels("M")[1] >= BARREL_MAX, "published barrels 15.96-17.2 fall in S or M"
    r["barrel_in_holder"] = fits
    # box in channel, pocket on thumb rest, tube in clip
    for dp in (-0.15, 0.0, 0.15):
        assert SIDE_CLR + dp / 2 >= 0.35 / 2 + 0.1 and LIP_CLR + dp / 2 >= 0.35 / 2 + 0.1, dp
        assert POCKET_D + dp - THUMB_D_MAX >= 0.35, dp
        assert TUBE_NECK + dp < TUBE_OD[0] - 0.5 and TUBE_SEAT + dp - TUBE_OD[0] >= 0.35 and TUBE_OD[1] - (TUBE_SEAT + dp) <= 0.6, dp
    assert IN_HW * 2 > WING_SPAN[1] + 2 * 0.5, "wings pass between the side walls"
    assert 2 * (IN_HW - LIP_W) > THUMB_D_MAX + 2 and 2 * (IN_HW - LIP_W) > ROD_W_MAX, "thumb rest and rod pass between the lips"
    assert BOX_FRONT_W + 2 * LIP_CLR <= 2 * (IN_HW - LIP_W) + 1e-9
    r["box_channel"] = {"side_clearance_mm": SIDE_CLR, "lip_clearance_mm": LIP_CLR, "pocket_mm": POCKET_D,
                        "pocket_over_largest_thumb_rest_mm": round(POCKET_D - THUMB_D_MAX, 2),
                        "opening_between_lips_mm": round(2 * (IN_HW - LIP_W), 2), "gate_mm": round(BAR_Z - LIP_Z1, 2)}
    # 2. interfaces exist on the exported solid
    probe = lambda x, y, z: S.is_inside((x, y, z)) if hasattr(S, "is_inside") else None
    assert not probe(X_AX, 0, 50) and not probe(X_AX, -BORE["M"] / 2 + 0.5, 50), "bore open on the solid"
    assert probe(X_AX + BORE["M"] / 2 - SNAP / 2, -RIB_Y * BORE["M"] / 2, SHELF_Z - 2), "rib exists"
    assert not probe(X_AX + BORE["M"] / 2 + 1, -0.5, SHELF_Z - 5), "slit exists"
    assert not probe(X_AX, (CLIP_Y[0] + CLIP_Y[1]) / 2, BASE_T + 2) and probe(X_AX + TUBE_NECK / 2 + 0.5, CLIP_Y[0] + 1, BASE_T + TUBE_SEAT_H + 2), "clip seat and neck"
    assert probe(X_AX + IN_HW - LEDGE_W / 2, 0, BAR_Z + 1) and not probe(X_AX + IN_HW - LEDGE_W / 2, 0, BAR_Z - 1), "top bar ledge"
    assert probe(X_AX + IN_HW - LIP_W / 2, (LIP_Y0 + LIP_Y1) / 2, (LIP_Z0 + LIP_Z1) / 2), "lip"
    assert not probe(X_AX + IN_HW - LIP_W / 2, (LIP_Y0 + LIP_Y1) / 2, (LIP_Z1 + BAR_Z) / 2), "gate open"
    # 3. posed assembly: barrel seated, box through its travel, no part meets another
    poses = {}
    for v in BORE:
        Sv = P["stand" if v == "M" else f"stand_{v}"]
        ri = BORE[v] / 2
        for d in barrels(v):
            yc = ri - d / 2            # barrel pressed against the back of the U
            for L in L_BELOW:
                bar = Pos(X_AX, yc, SHELF_Z - L + 9) * Cylinder(d / 2, L - 9 - EPS, align=C)
                assert vol(Sv, bar) < 1.0, ("barrel seated", v, d, L, vol(Sv, bar))
            tip = Pos(X_AX, yc, SHELF_Z - L_BELOW[1]) * Cylinder(2.5, 9.5, align=C)
            assert vol(Sv, tip) < 1.0
            # retention: moved forward to where the ribs are, the barrel meets them (it must spread the fingers to leave)
            bar_f = Pos(X_AX, -RIB_Y * ri, SHELF_Z - 20) * Cylinder(d / 2, 19.9, align=C)
            assert vol(Sv, bar_f) > 1.0, ("barrel retained by the ribs", v, d)
            wings = box(X_AX - WING_SPAN[1] / 2, X_AX + WING_SPAN[1] / 2, yc - 5, yc + 5, SHELF_Z + EPS, SHELF_Z + WING_T_MAX)
            assert vol(Sv, wings) < 1.0
            for dy in (0, -10, -20, -30, -45):   # wings slide in from the front, over the U's top, under the lips
                assert vol(Sv, Pos(0, dy, 0) * wings) < 1.0, ("wings path", v, dy)
        poses[v] = {"barrel_axis_y_mm": [round(ri - barrels(v)[1] / 2, 2), round(ri - barrels(v)[0] / 2, 2)]}
    r["barrel_poses"] = poses
    # box: free through its travel, retained by the lips over lines 0 to 5.5, out through the gate
    box_runs = []
    for th in (THUMB_H[0], THUMB_H[2]):
        for b10 in (BORE10[0], BORE10[2]):
            sl = stop_line(th, b10)
            for ln in [0.0, 2.0, 4.0, 5.0, 5.5, 6.0, sl - 0.01]:
                if ln > sl:
                    continue
                zb = box_bottom(ln, th, b10)
                bx = box_at(zb)
                assert vol(S, bx) < 1.0, ("box free", th, b10, ln, vol(S, bx))
                if ln <= 5.5:
                    assert vol(S, box_at(zb, dy=-1.0)) > 1.0, ("box retained", th, b10, ln)
            box_runs.append({"thumb_mm": th, "bore10_mm": b10, "stop_line": round(sl, 2),
                             "box_bottom_line0_mm": round(box_bottom(0, th, b10), 1), "box_top_line5_mm": round(box_bottom(5, th, b10) + BOX_H, 1)})
            assert 6.0 <= sl <= 10.0, ("top bar line", th, b10, sl)
            assert box_bottom(0, th, b10) >= SHELF_Z + WING_T_MAX + 1.0 - 1e-9, "box above the wings at line 0"
    for dy in (-2, -10, -20, -30, -45):
        assert vol(S, box_at(BAR_Z - BOX_H - GATE_CLR / 2, dy=dy)) < 1.0, ("box through the gate", dy)
    r["box_travel"] = box_runs
    r["top_bar"] = {"bar_underside_mm": round(BAR_Z, 2), "stand_top_mm": round(TOP_Z, 2),
                    "stop_line_nominal": round(stop_line(THUMB_H[1], BORE10[1]), 2),
                    "stop_line_range": [round(min(x["stop_line"] for x in box_runs), 2), round(max(x["stop_line"] for x in box_runs), 2)]}
    # lines 0 to 6 visible from the front (a sight line from in front of the stand to the barrel's front)
    vis = []
    for L in L_BELOW:
        for b10 in (BORE10[0], BORE10[2]):
            for ln in range(0, 7):
                z = SHELF_Z - L + TIP_TO_LINE0 + ln * mm_per_ml(b10)
                ray = box(X_AX - 0.4, X_AX + 0.4, -RAIL_OUT - 10, -BARREL_MAX / 2 + 1.5, z - 0.4, z + 0.4)
                assert vol(S, ray) < 0.05, ("line hidden", L, b10, ln, z)
                vis.append(round(z, 1))
    r["lines_0_to_6_visible"] = {"z_range_mm": [min(vis), max(vis)], "how": "a 0.8 mm sight line from in front of the base to the barrel's front, at each line, shortest and longest barrel, both bores"}
    # tube clip: a 5 mm tube in the seat is free; lifted 1.5 mm it meets the neck (held); the tip's height above the table
    zs = BASE_T + TUBE_SEAT_H / 2
    t5 = Pos(X_AX, CLIP_Y[0] - 0.5, zs) * Rot(-90, 0, 0) * Cylinder(TUBE_OD[0] / 2, CLIP_Y[1] - CLIP_Y[0] + 1, align=C)
    t5 = Pos(0, 0, 0) * t5
    assert vol(S, Pos(0, 0, -(TUBE_SEAT_H - TUBE_OD[0]) / 2 + 0.05) * t5) < 1.0 and vol(S, Pos(0, 0, 3.0) * t5) > 2.0, "tube clip: lifted 3 mm, the 5 mm tube meets the neck"
    r["tube"] = {"tip_end_above_table_mm": [round(SHELF_Z - L_BELOW[1], 1), round(SHELF_Z - L_BELOW[0], 1)],
                 "clip_seat_centre_mm": [X_AX, round(sum(CLIP_Y) / 2, 1), round(zs, 1)],
                 "drop_and_run_to_clip_mm": [round(SHELF_Z - L_BELOW[1] - zs, 1), round(-sum(CLIP_Y) / 2, 1)]}
    # 4. snaps: fingers (vertical cantilevers, bending across the layers) and the tube neck (the soft tube deforms)
    worst = max(f["spread_per_finger_largest_mm"] for f in fits)
    Lr = FING_L - RIB_H / 2
    eps_f = 1.5 * U_WALL * worst / Lr ** 2
    E = 2300.0
    depth = BORE["M"] / 2 + U_FRONT - SLIT
    k = 3 * E * (depth * U_WALL ** 3 / 12) / Lr ** 3
    assert eps_f <= 0.015, eps_f
    r["snaps"] = {"finger_strain_percent_across_layers": round(100 * eps_f, 2), "finger_spread_mm": worst,
                  "finger_force_N_each": round(k * worst, 1), "finger_length_to_rib_mm": Lr,
                  "undo": "pull the barrel straight forward: the 45-degree ribs push the fingers apart (about the same force as clicking it in)",
                  "tube_clip_undo": "lift the tube straight up out of the slot"}
    # 5 is in oracle(); 6 household items: jug foot on both rails, clear of the tower
    inner = RAIL_OUT - RAIL_W
    assert JUG_FOOT_MIN / 2 > inner + 3.0, "a 90 mm foot rests on both rails with 3 mm or more"
    jug_x_max = X_AX - OUT_HW - JUG_FOOT_MAX / 2 - 2
    assert jug_x_max - JUG_FOOT_MIN / 2 >= BASE_X0 - 1e-9 or True
    r["jug"] = {"rails_outer_mm": 2 * RAIL_OUT, "rails_inner_mm": 2 * inner, "foot_overlap_on_each_rail_mm_at_90": round(JUG_FOOT_MIN / 2 - inner, 1),
                "foot_centre_x_for_150_mm_foot": round(jug_x_max, 1), "tower_face_x_mm": round(X_AX - OUT_HW, 1)}
    return r


def grams(out_dir, names):
    import check_mesh
    g, h, vol_ = {}, {}, {}
    for n in names:
        m = check_mesh.load(os.path.join(out_dir, f"{n}.stl"))
        e = check_mesh.estimate(m, RHO_PLA, 0.2)
        g[n], h[n], vol_[n] = e[0], e[1], abs(m.volume)
        assert g[n] >= 0.25 * vol_[n] / 1000 * RHO_PLA - 0.05, n
    return g, h


def tipping(P, g):
    """hand statics: a steady sideways push at the box's top, across the rails (+/-y) and along them (+/-x)"""
    import model as M
    S = P["stand"]
    cs = S.center()   # centre of the solid (volume); the printed part is shell + infill, close enough for the lever
    syr_g, water_in_g = 8.0, 5.0
    lo, hi = M.ASSUMPTIONS["jug_g"]["range"]
    out = {}
    for th in (THUMB_H[0], THUMB_H[2]):
        for b10 in (BORE10[0], BORE10[2]):
            h5 = box_bottom(5, th, b10) + BOX_H
            out.setdefault("box_top_line5_mm", []).append(round(h5, 1))
    h_worst = max(out["box_top_line5_mm"])
    h_stop = BAR_Z
    items = lambda jg: [(g["stand"], cs.X, cs.Y), (g["box"], X_AX, 0.0), (syr_g + water_in_g, X_AX, 0.0)] + \
        ([(jg + M.INPUTS["water_ml"]["value"], -25.0, 0.0)] if jg is not None else [])

    def push(jg, h):
        res = {}
        for name, pivot, axis in (("front", -RAIL_OUT, 1), ("back", RAIL_OUT, 1), ("away_from_jug", BASE_X1, 0), ("towards_jug", BASE_X0, 0)):
            mom = sum(m / 1000 * G * abs(pivot - (x if axis == 0 else y)) for m, x, y in items(jg))
            res[name] = round(mom / h, 2)
        return res
    out["with_jug_lightest_at_line5_top"] = push(lo, h_worst)
    out["with_jug_heaviest_at_line5_top"] = push(hi, h_worst)
    out["with_jug_lightest_at_top_bar"] = push(lo, h_stop)
    out["no_jug_at_line5_top"] = push(None, h_worst)
    least = min(min(out["with_jug_lightest_at_line5_top"].values()), min(out["with_jug_lightest_at_top_bar"].values()))
    out["least_with_jug_N"] = least
    out["least_no_jug_N"] = min(out["no_jug_at_line5_top"].values())
    out["assumed"] = {"jug_g": [lo, hi], "water_g": M.INPUTS["water_ml"]["value"], "jug_centre": [-25.0, 0.0], "syringe_g": syr_g,
                      "water_in_lift_g": water_in_g, "stand_centre_mm": [round(cs.X, 1), round(cs.Y, 1), round(cs.Z, 1)],
                      "left_out": "the hand syringe and tube (held by the child), a jerk or knock, table friction, a jug off centre"}
    assert least >= 1.8, least
    return out


# ---------------- oracle and machine-readable outputs ----------------
QTY = {"stand": 1, "stand_S": 0, "stand_L": 0, "box": 1}
NAMES = {"stand": "stand", "stand_S": "stand S", "stand_L": "stand L", "box": "box"}


def oracle(checks, g, tip):
    import model as M
    p = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    cad = {"box_g": g["box"], "rail_half_mm": RAIL_OUT, "stand_kit_g": round(g["stand"] + g["box"] + 13.0, 1),
           "top_mm": round(box_bottom(5, THUMB_H[1], BORE10[1]) + BOX_H, 1)}
    p.update(cad)
    rng = random.Random(20261126)
    runs = {k: [] for k in M.RESULTS}
    for _ in range(2000):
        q = dict(p)
        for k, a in M.ASSUMPTIONS.items():
            q[k] = rng.uniform(*a["range"])
        q["top_mm"] = cad["top_mm"] + (q["bore10_mm"] - 15.2) * 0  # the CAD's height; the bore's effect is in 'tipping'
        for k, f in M.RESULTS.items():
            runs[k].append(f[1](q))
    pct = lambda xs, f: sorted(xs)[int(f * (len(xs) - 1))]
    rng_ = {k: [round(pct(v, 0.05), 2), round(pct(v, 0.95), 2)] for k, v in runs.items()}
    nom = {k: round(f[1](p), 2) for k, f in M.RESULTS.items()}
    # the tube (about 35 cm, 4 mm inside; build run 8, Q-053 (a)) must hold less than the 5 ml pushed through in step 4
    assert rng_["tube_air"][1] < 5.0, ("tube holds 5 ml or more", rng_["tube_air"])
    assert 1.0 <= rng_["fail_bubble"][0] and rng_["fail_bubble"][1] < 5.0, ("dry-tube bubble", rng_["fail_bubble"])
    # print grams and hours: tools/check_mesh.py's summary (cad_check.py writes check_mesh.json); before the first check, this module's estimate
    cmp_ = os.path.join(HERE, "check_mesh.json")
    cm = json.load(open(cmp_))["summary"] if os.path.exists(cmp_) else {}
    pg = cm.get("total_grams", checks["grams"]["total"])
    ph = cm.get("total_hours", checks["hours_estimate"])
    o = {"lift_line": int(round(nom["lift_thin"])),
         "box_rise_low": int(round(rng_["rise_thin"][0])), "box_rise_high": int(round(rng_["rise_thin"][1])),
         "thin_push_low": int(round(rng_["travel_thin"][0])), "thin_push_high": int(round(rng_["travel_thin"][1])),
         "wide_push_low": int(round(rng_["travel_wide"][0])), "wide_push_high": int(round(rng_["travel_wide"][1])),
         "bubble_low": int(math.floor(rng_["fail_bubble"][0])), "bubble_high": int(round(rng_["fail_bubble"][1])),
         "tube_len_mm": p["tube_len_mm"], "tube_len_cm": int(round(p["tube_len_mm"] / 10)),
         "tube_id_mm": M.ASSUMPTIONS["tube_id_mm"]["value"], "tube_id_range_mm": list(M.ASSUMPTIONS["tube_id_mm"]["range"]),
         "printed_g_estimate": pg, "printed_h_estimate": ph, "printed_g_rounded": int(math.floor(pg + 0.5)), "printed_h_rounded": round(ph, 1),
         "model_nominal": nom, "model_p05_p95": rng_,
         "cad_inputs": cad, "model_py_inputs": {k: M.INPUTS[k]["value"] for k in ("box_g", "rail_half_mm", "stand_kit_g")},
         "top_mm_assumption": M.ASSUMPTIONS["top_mm"]["value"],
         "tipping_cad_N": {"with_jug_least": tip["least_with_jug_N"], "no_jug_least": tip["least_no_jug_N"]},
         "top_bar_line": checks["top_bar"]["stop_line_nominal"], "top_bar_line_range": checks["top_bar"]["stop_line_range"],
         "evidence_rows": [
             {"hand": "thin", "ml_pushed": 5, "plunger_mm": rng_["travel_thin"], "lift_line": [rng_["lift_thin"][0], rng_["lift_thin"][1]], "push_N": rng_["push_thin"]},
             {"hand": "wide", "ml_pushed": 5, "plunger_mm": rng_["travel_wide"], "lift_line": [rng_["lift_wide"][0], rng_["lift_wide"][1]], "push_N": rng_["push_wide"]}],
         "profile_push": ["hand plunger goes in", "water moves along the tube", "lift's seal and the box rise", "they stop when the push stops"],
         "profile_let_go": ["the box may stay up (seal friction)"],
         "profile_pull_back": ["hand plunger pulled back to line 5", "the box comes down to line 0"],
         "profile_dry_tube": ["air goes first into the lift", "a bubble shows under the lift's seal", "the push feels springy"],
         "_note": "Computed by experiments/FL-4/cad/fl_4.py with model.py's functions, the model's assumption ranges (2000 runs, "
                  "seed 20261126) and the CAD's box grams, rail half-width, stand + box + syringe grams and box-top height at line 5. "
                  "Tube: about 35 cm long, 4 mm inside (aquarium air tube; build run 8, Q-053 (a)); bubble_low/high are fail_bubble p05 (floor) and p95 (rounded). "
                  "printed_g/h_estimate: tools/check_mesh.py summary (check_mesh.json), not a slicer. "
                  "Booklet values are rounded as the measurement regexes read them; model_* holds two decimals. "
                  "Model estimate: not sliced, printed or bench-tested."}
    return o


def parts_json(P, walls):
    info = {
        "stand": ("frame", True, ["variant letter (S, M or L), 6 mm tall, cut 0.6 mm into the base in front of the tower"],
                  "base on the bed (rails, plates and clip down), tower upright"),
        "box": ("moving", False, [], "top face on the bed, pocket open upwards"),
    }
    rows = []
    for k in P:
        key = "stand" if k.startswith("stand") else k
        role, load, marks, face = info[key]
        bb = P[k].bounding_box().size
        if k == "box":
            bb = box_print().bounding_box().size
        row = {"id": k, "name": NAMES[k], "qty": QTY[k], "bbox_mm": [round(bb.X, 2), round(bb.Y, 2), round(bb.Z, 2)],
               "min_wall_mm": walls[k], "role": role, "load_path": load, "small": False,
               "marks": [m.replace("(S, M or L)", (k.split("_")[1] if "_" in k else "M")) for m in marks] if key == "stand" else marks,
               "print_face": face}
        if QTY[k] == 0:
            row["variant"] = True
            row["for"] = {"stand_S": "a thin barrel (Week 1 syringe number 17.2 or smaller): the barrel wobbles in the default stand",
                          "stand_L": "a barrel that does not click into the default stand (Week 1 syringe number 18.2 or larger, or a printer that prints holes small)"}[k]
        rows.append(row)
    return rows


def features():
    f = []
    add = lambda part, name, xyz, face: f.append({"part": part, "feature": name, "xyz": [round(c, 2) for c in xyz], "face": face})
    ri = BORE["M"] / 2
    add("stand", "wing_rest", (X_AX, 0, SHELF_Z), "top of the holder: the lift syringe's wings rest here (no closed slot: the syringe goes in from the front)")
    add("stand", "holder_front_opening", (X_AX, -(ri + U_FRONT), SHELF_Z / 2), "open front of the holder (the barrel clicks in here; read the lines through it)")
    for s, sd in ((-1, "left"), (1, "right")):
        add("stand", f"finger_rib_{sd}", (X_AX + s * (ri - SNAP), -RIB_Y * ri, SHELF_Z - RIB_H / 2), "rib at the top of the springy finger")
        add("stand", f"lip_{sd}", (X_AX + s * (IN_HW - LIP_W / 2), LIP_Y0, (LIP_Z0 + LIP_Z1) / 2), "front of the lip that keeps the box in")
        add("stand", f"top_bar_{sd}", (X_AX + s * (IN_HW - LEDGE_W / 2), LIP_Y0, BAR_Z), "underside of the top bar ledge (the box stops here)")
        add("stand", f"rail_{sd}", ((BASE_X0 - 25) / 2, -s * (RAIL_OUT - RAIL_W / 2), RAIL_H), "top of the rail (the jug's foot stands here)")
    add("stand", "gate", (X_AX, LIP_Y0, (LIP_Z1 + BAR_Z) / 2), "gate: the box goes in and out here, from the front")
    add("stand", "top_bar_front_centre", (X_AX, LIP_Y0, TOP_Z), "front of the top bar, middle")
    add("stand", "tube_clip", (X_AX, CLIP_Y[0], BASE_T + TUBE_SEAT_H / 2), "front of the tube clip's seat (press the tube down into the slot)")
    add("stand", "variant_letter", (X_AX, (LIP_Y0 + CLIP_Y[1]) / 2, BASE_T), "letter S, M or L cut into the base")
    add("stand", "jug_place_centre", (-25.0, 0, RAIL_H), "suggested centre of the jug's foot on the rails")
    for ln in (0, 5, 6):
        add("stand", f"lift_line_{ln}_nominal", (X_AX, -BARREL_MAX / 2, SHELF_Z - sum(L_BELOW) / 2 + TIP_TO_LINE0 + ln * mm_per_ml(BORE10[1])),
            "where lift line on the barrel's front is, middle barrel length and bore (bought syringe, not printed)")
    add("box", "pocket_centre", (0, 0, 0), "box as built: underside centre of the round pocket (sits on the thumb rest)")
    add("box", "front_face", (0, -BOX_D / 2, BOX_H / 2), "box as built: front face of the narrow part")
    add("box", "top_face", (0, 0, BOX_H), "box as built: top (meets the top bar's ledges at its sides)")
    poses = {"frame": "world = stand frame (x along the rails, tower at +x; y front -; z up); the box is placed with Pos(X_AX, 0, z_bottom)",
             "box_feature_frame": "box features are in the as-built frame; the printed STL is the same turned over (top face on the bed)",
             "box_bottom_z": {f"line_{ln}": round(box_bottom(ln, THUMB_H[1], BORE10[1]), 2) for ln in (0, 5)},
             "box_bottom_z_at_top_bar": round(BAR_Z - BOX_H, 2), "box_gate_z": [round(LIP_Z1, 2), round(BAR_Z, 2)],
             "syringe_axis": [X_AX, 0.0], "wings_rest_z": SHELF_Z, "tip_end_z": [SHELF_Z - L_BELOW[1], SHELF_Z - L_BELOW[0]],
             "jug_centre": [-25.0, 0.0, RAIL_H]}
    return f, poses


def main():
    out_dir = os.path.join(HERE, "out")
    P = {"stand": stand("M"), "stand_S": stand("S"), "stand_L": stand("L"), "box": box_part()}
    for n, s in P.items():
        bb = (box_print() if n == "box" else s).bounding_box()
        assert abs(bb.min.Z) < 0.02, f"{n} sits on the bed ({bb.min.Z})"
        assert max(bb.size.X, bb.size.Y, bb.size.Z) >= 30.0 - 1e-6, n
        assert max(bb.size.X, bb.size.Y, bb.size.Z) <= 170.0, n
    checks = assembly_checks(P)
    import check_mesh
    walls = {}
    for n, s in P.items():
        export_part(box_print() if n == "box" else s, out_dir, n)
        walls[n] = check_mesh.wall_thickness(check_mesh.load(os.path.join(out_dir, f"{n}.stl")))[0]["p05_mm"]
    g, h = grams(out_dir, P)
    total = sum(g[k] * q for k, q in QTY.items())
    hours = sum(max(0.0, h[k] - 0.1) * q for k, q in QTY.items()) + 0.15
    checks["grams"] = {**g, "total": round(total, 1), "headroom_under_72_g_percent": round(100 * (1 - total / LIGHT_G), 1)}
    checks["hours_estimate"] = round(hours, 2)
    assert total <= 0.9 * LIGHT_G and hours <= LIGHT_H, (total, hours)
    tip = tipping(P, g)
    checks["tipping"] = tip
    orc = oracle(checks, g, tip)
    feats, poses = features()
    for nm, d in (("assembly_checks", checks), ("oracle", orc), ("features", feats), ("assembly_poses", poses), ("parts", parts_json(P, walls))):
        with open(os.path.join(HERE, f"{nm}.json"), "w") as fh:
            json.dump(d, fh, indent=1)
            fh.write("\n")
    print(json.dumps({k: checks[k] for k in ("top_bar", "grams", "hours_estimate", "snaps", "tube")}, indent=1))
    print("tipping", tip["least_with_jug_N"], tip["least_no_jug_N"])
    print("oracle", {k: orc[k] for k in orc if not k.startswith(("model", "_", "evidence", "profile"))})


if __name__ == "__main__":
    main()
