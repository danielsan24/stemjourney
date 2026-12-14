#!/usr/bin/env python3
"""AC-1 Straws that Sing: the holder (build123d). One printed part, variants S / M / L.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-244): no outside geometry.
No gears and no pins (MC-1's standard is not touched). Run:  .venv/bin/python experiments/AC-1/cad/ac_1.py

THE HOLDER is a bar printed flat (bottom face on the bed). Seen from the front (the child's side, -y):
- along the front, a V GROOVE (90 degrees) runs from an END WALL at the left end (-x) out through the right end. A straw
  laid in the groove with its factory end against the end wall reaches cut MARKS 1 to 8. Each mark is a line cut across
  the groove, over the front lip and down the front face, with its digit on the front face under the line.
  THE ZERO: the end wall's inside face. Mark k is LENGTHS[k-1] mm from it.
- behind the groove, 8 blind SOCKETS in a row, socket 1 on the left (the end-wall end) to socket 8 on the right. Each
  socket has its digit and that many dots cut into the top face in front of it. The socket floor closes the straw's
  bottom end: the end that touched the end wall goes down, so the air inside runs from the socket floor (the zero again)
  to the cut top. Three small CRUSH RIBS in each socket grip any straw of the variant's band.
- variant letter (S, M or L) on the top face at the right end. No words on the part.
World axes (as printed and as used): x along the bar (end wall at -x), y front (-) to back (+), z up from the bed/table.
Every dimension that sets a fit, a clearance, a wall or a mark is a named constant below with its fit class.
"""
import json
import math
import os
import random
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, chamfer, extrude, fillet, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
for _p in (os.path.join(ROOT, "tools"), os.path.join(HERE, "..")):
    sys.path.insert(0, _p)
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- objects we do not print ----------------
LADDER_HOLE = {2: 5.25, 3: 6.00, 4: 6.75, 5: 7.50}   # Week 1 straw ladder holes (print/fit_coupon/coupon.py: 4.5 + 0.75 steps)
LADDER_STEP = 0.75       # straw ladder step (print/fit_coupon/print_notes.md)
FREE_CLASS = (0.35, 0.50)  # the coupon's free fit: the family's hole is the straw + 0.35 to 0.50 (fit_coupon print_notes)
STRAW_SQUEEZE_MAX = 0.80  # most a soft straw is squeezed across the ribs (diametral) and still slides in by hand: NOT VERIFIED
STRAW_LEN_BOUGHT = (170.0, 210.0)  # straight part of a straight drinking straw: retail about 19-21 cm; NOT MEASURED here
LENGTHS = (164.0, 146.0, 130.0, 123.0, 109.0, 97.0, 87.0, 82.0)   # straw 1 ... straw 8 (mm, from the zero); = model.py LENGTHS
CUT_ROOM = 5.0           # the straw must reach this far past mark 1 to be held and cut (assumed)
VARIANT_STRAW = {"S": 3, "M": 4, "L": 5}   # holder letter -> Week 1 straw number (spec section 8)

# ---------------- fits (class in the comment; +/-0.15 mm is applied in assembly_checks) ----------------
# socket: the bore is FREE for the largest straw of the band, the three crush ribs make it a LOCATION / light squeeze fit
# for every straw of the band (soft straw). The coupon hole already measured this straw on this printer, so no extra
# bought-object allowance (Judgement call in spec section 16).
SOCKET_UNDER = 0.10      # bore = the family's free ladder hole - 0.10 (free for the band's largest straw: hole - 0.35)
SOCKET_D = {k: round(LADDER_HOLE[n] - SOCKET_UNDER, 2) for k, n in VARIANT_STRAW.items()}   # S 5.90, M 6.65, L 7.40
RIB_H = 0.40             # location / squeeze: each crush rib stands this far into the bore (inscribed circle = bore - 0.80)
RIB_W = 0.80             # rib width (tangential), two extrusion lines on a 0.4 nozzle
RIB_N = 3                # ribs per socket, 120 degrees apart
RIB_ROOT = 0.30          # rib root buried in the bore wall (fuses the rib; not a fit)
OVERCUT = 1.0            # cutters run this far past a face (not a fit)
RIB_TOP_GAP = 1.5        # ribs stop this far below the top face (under the mouth chamfer)
SOCKET_DEPTH = 10.0      # blind socket depth from the top face = how far each straw stands in (model.py socket_depth)
FLOOR_T = 2.5            # socket floor under each straw (closes the straw bottom end; 12 layers, carries no load)
MOUTH_CHAMFER = 0.6      # 45-degree lead-in at each socket mouth (enters a bore)
SOCKET_PITCH = 19.0      # socket centre to centre (x)
# groove
GROOVE_DEPTH = 6.0       # 90-degree V: depth below the top face (top width = 2 x depth)
GROOVE_W = 2 * GROOVE_DEPTH
END_WALL_T = 2.0         # end wall at the left end of the groove (straw stop, the zero); wall >= 1.6 although it carries no load
# marks (geometry the booklet relies on)
MARK_W = 0.8             # mark line width (x)
MARK_DEPTH = 0.6         # every cut mark is 0.6 deep
DIGIT_H = 5.0            # digits on the front face (marks) and on the top face (sockets), >= 3 mm
LETTER_H = 6.0           # variant letter
DOT_D = 1.6              # socket dots
DOT_PITCH = 2.6
DIGIT_GAP = 1.0            # gap between a mark line and its digit (not a fit)
LINE_Z0 = 7.5            # mark line on the front face runs from here up to the top
# body
BAR_L = 169.0            # length (x): end wall + mark 1 + 3 mm; within the 170 mm envelope
BAR_W = 36.0             # depth (y)
BAR_H = FLOOR_T + SOCKET_DEPTH   # 14.0
CORNER_R = 2.0           # vertical edges rounded (hands)
BED_CHAMFER = 0.4        # first-layer chamfer on the bed-face perimeter
LIP_T = 2.0              # front lip in front of the groove
# y layout (front -y)
Y_FRONT = -BAR_W / 2
Y_GROOVE = Y_FRONT + LIP_T + GROOVE_W / 2          # groove centre line
Y_DIGIT = Y_GROOVE + GROOVE_W / 2 + 1.0 + DIGIT_H / 2   # socket digits (centre)
Y_DOTS = (Y_DIGIT + DIGIT_H / 2 + 1.0 + DOT_D / 2, Y_DIGIT + DIGIT_H / 2 + 1.0 + DOT_D / 2 + DOT_PITCH * 0.85)
Y_SOCKET = BAR_W / 2 - 2.2 - SOCKET_D["L"] / 2 - MOUTH_CHAMFER   # back wall >= 1.6 behind the widest mouth
X_WALL = -BAR_L / 2 + END_WALL_T                    # THE ZERO: inside face of the end wall
X_SOCKET = [-(SOCKET_PITCH * 3.5) + SOCKET_PITCH * i for i in range(8)]   # socket 1 ... 8, left to right
X_MARK = [X_WALL + L for L in LENGTHS]
Z_TOP = BAR_H
Z_FLOOR = BAR_H - SOCKET_DEPTH
Z_APEX = BAR_H - GROOVE_DEPTH

LIGHT_G, LIGHT_H = 72.0, 3.6   # light tier (tools/capcheck.py); quoted in print_notes from check_mesh.json


def _groove(depth_extra=0.0, x0=X_WALL, x1=BAR_L / 2 + 1.0):
    """the V groove (or, with depth_extra, its 0.6-deep offset for a mark line) as a solid from x0 to x1"""
    top = BAR_H + OVERCUT
    apex = Z_APEX - depth_extra * math.sqrt(2)
    half = top - apex
    pts = [(Y_GROOVE - half, top), (Y_GROOVE + half, top), (Y_GROOVE, apex)]
    pl = Plane.YZ.offset(x0)
    return extrude(pl * Polygon(*pts, align=None), amount=x1 - x0, dir=(1, 0, 0))


def _rib(r_bore):
    """one crush rib, as a solid in socket coordinates (axis = z), standing at +x of the axis"""
    z0, z1 = Z_FLOOR - 0.01, Z_TOP - RIB_TOP_GAP
    r_in, r_out = r_bore - RIB_H, r_bore + RIB_ROOT
    zs = z1 - (r_out - r_in)          # top of the rib slopes up to the wall at 45 degrees (lead-in; faces up, no overhang)
    prof = [(r_out, z0), (r_in, z0), (r_in, zs), (r_out, z1)]
    return extrude(Plane.XZ * Polygon(*prof, align=None), amount=RIB_W / 2, both=True)


def holder(variant="M"):
    d = SOCKET_D[variant]
    r = d / 2
    body = Box(BAR_L, BAR_W, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    body = fillet(body.edges().filter_by(Axis.Z), radius=CORNER_R)
    body = chamfer(body.edges().group_by(Axis.Z)[0], length=BED_CHAMFER)
    # groove with its end wall
    body -= _groove()
    # sockets: bore, mouth lead-in, crush ribs
    for x in X_SOCKET:
        bore = Pos(x, Y_SOCKET, Z_FLOOR) * Cylinder(r, SOCKET_DEPTH + OVERCUT, align=(Align.CENTER, Align.CENTER, Align.MIN))
        body -= bore
        zc = Z_TOP - MOUTH_CHAMFER
        lead = revolve(Plane.XZ * Polygon((0, zc), (r, zc), (r + MOUTH_CHAMFER + OVERCUT, Z_TOP + OVERCUT),
                                          (0, Z_TOP + OVERCUT), align=None), Axis.Z)
        body -= Pos(x, Y_SOCKET, 0) * lead
        for k in range(RIB_N):
            body += Pos(x, Y_SOCKET, 0) * Rot(0, 0, 90 + 120 * k) * _rib(r)
    # socket digits and dots on the top face, in front of each socket
    for i, x in enumerate(X_SOCKET):
        t = stroke_text(str(i + 1), height=DIGIT_H)
        body -= extrude(Plane.XY.offset(Z_TOP) * (Pos(x, Y_DIGIT) * t), amount=MARK_DEPTH, both=True)
        n = i + 1
        rows = [min(n, 4), n - min(n, 4)]
        for row, cnt in enumerate(rows):
            for j in range(cnt):
                dx = (j - (cnt - 1) / 2) * DOT_PITCH
                body -= Pos(x + dx, Y_DOTS[row], Z_TOP) * Cylinder(DOT_D / 2, 2 * MARK_DEPTH)
    # cut marks: across the groove (0.6 below its flanks), over the lip, down the front face; digit under each line
    for i, xm in enumerate(X_MARK):
        body -= _groove(MARK_DEPTH, xm - MARK_W / 2, xm + MARK_W / 2)
        body -= Pos(xm, Y_FRONT + LIP_T / 2, Z_TOP) * Box(MARK_W, LIP_T + OVERCUT, 2 * MARK_DEPTH)
        body -= Pos(xm, Y_FRONT, (LINE_Z0 + Z_TOP + OVERCUT) / 2) * Box(MARK_W, 2 * MARK_DEPTH, Z_TOP + OVERCUT - LINE_Z0)
        t = stroke_text(str(i + 1), height=DIGIT_H)
        body -= extrude(Plane.XZ.offset(-Y_FRONT) * (Pos(xm, LINE_Z0 - DIGIT_GAP - DIGIT_H / 2) * t), amount=MARK_DEPTH, both=True)
    # variant letter, right end of the top face
    t = stroke_text(variant, height=LETTER_H)
    body -= extrude(Plane.XY.offset(Z_TOP) * (Pos(X_LETTER, Y_SOCKET) * t), amount=MARK_DEPTH, both=True)
    return body


X_LETTER = BAR_L / 2 - (BAR_L / 2 - (X_SOCKET[-1] + SOCKET_D["L"] / 2 + MOUTH_CHAMFER)) / 2


# ---------------- checks ----------------
def _inside(part, p):
    from build123d import Vector
    return part.is_inside(Vector(*p))


def band(n):
    """straws of Week 1 number n under the coupon's own classes: they pass hole n freely (0.35-0.50) but not hole n-1"""
    hi = LADDER_HOLE[n] - FREE_CLASS[0]
    lo = LADDER_HOLE[n] - LADDER_STEP - FREE_CLASS[0]
    return lo, hi


def assembly_checks(P):
    c = {}
    # 1. every mating pair at nominal and +/-0.15: socket (bore, ribs) against the band of straws of its number
    fits = {}
    for v, n in VARIANT_STRAW.items():
        lo, hi = band(n)
        rows = {}
        for e in (-0.15, 0.0, 0.15):
            bore = SOCKET_D[v] + e
            ins = bore - 2 * RIB_H
            rows[f"{e:+.2f}"] = {"bore": round(bore, 2), "inscribed": round(ins, 2),
                                 "largest_straw_clear_of_bore": round(bore - hi, 2),
                                 "largest_straw_squeeze_on_ribs": round(hi - ins, 2),
                                 "smallest_straw_play": round(ins - lo, 2)}
            assert bore - hi >= 0.05 - 1e-9, (v, e, "largest straw must clear the bore itself (only the ribs squeeze)")
            assert hi - ins <= STRAW_SQUEEZE_MAX + 1e-9, (v, e, "squeeze on the ribs")
            assert ins - lo <= 0.50 + 1e-9, (v, e, "loosest straw: at most 0.5 play (tape)")
        fits[v] = {"straw_band_mm": [round(lo, 2), round(hi, 2)], "rows": rows}
    c["socket_fits"] = fits
    # 2. holes and interfaces on the exported solids
    for v, part in P.items():
        letter = v.split("_")[1] if "_" in v else "M"
        for i, x in enumerate(X_SOCKET):
            assert not _inside(part, (x, Y_SOCKET, Z_FLOOR + 5.0)), (v, i, "socket axis is open")
            assert _inside(part, (x, Y_SOCKET, Z_FLOOR - 1.0)), (v, i, "socket floor is solid")
            r = SOCKET_D[letter] / 2
            # a rib stands at 90 degrees (+y side of the axis)
            assert _inside(part, (x, Y_SOCKET + r - RIB_H / 2, Z_FLOOR + 4.0)), (v, i, "rib present")
            assert not _inside(part, (x, Y_SOCKET - r + 0.1, Z_FLOOR + 4.0)), (v, i, "bore wall between ribs")
        # groove: open above the apex along its whole length; the end wall closes it at the zero
        for x in (X_WALL + 1.0, 0.0, BAR_L / 2 - 1.0):
            assert not _inside(part, (x, Y_GROOVE, Z_APEX + 0.5)), (v, x, "groove open")
        assert _inside(part, (X_WALL - 0.5, Y_GROOVE, Z_APEX + 3.0)), (v, "end wall")
        assert not _inside(part, (X_WALL + 0.3, Y_GROOVE, Z_APEX + 3.0)), (v, "zero face")
        # marks: the line is cut 0.6 into the groove flank, the material beside it is not
        for i, xm in enumerate(X_MARK):
            fl = (xm, Y_GROOVE - 2.0, Z_APEX + 2.0 - 0.3)    # 0.3 below the flank surface, on the line
            assert not _inside(part, fl), (v, i, "mark line cut")
            assert _inside(part, (xm + MARK_W, fl[1], fl[2])), (v, i, "flank beside the line")
            assert not _inside(part, (xm, Y_FRONT + 0.3, Z_TOP - 1.0)), (v, i, "mark line on the front face")
    # 3. posed: 8 straws (largest of the M band) in their sockets: they stand apart; a straw in the groove meets the end wall
    from build123d import Cylinder as Cy
    lo, hi = band(VARIANT_STRAW["M"])
    straws = [Pos(x, Y_SOCKET, Z_FLOOR) * Cy(hi / 2, L, align=(Align.CENTER, Align.CENTER, Align.MIN))
              for x, L in zip(X_SOCKET, LENGTHS)]
    gaps = [round(X_SOCKET[i + 1] - X_SOCKET[i] - hi, 2) for i in range(7)]
    assert min(gaps) > 10.0, gaps
    c["straw_gap_mm"] = min(gaps)
    holderM = P["holder"]
    for i, s in enumerate(straws):
        bore_only = Pos(X_SOCKET[i], Y_SOCKET, Z_FLOOR) * Cy(SOCKET_D["M"] / 2 - 2 * RIB_H - 0.3, SOCKET_DEPTH,
                                                         align=(Align.CENTER, Align.CENTER, Align.MIN))
        assert (holderM & bore_only).volume < 1.0, (i, "straw core clear of the holder")
    groove_straw = {}
    for nm, dia in (("smallest", band(3)[0]), ("largest", band(5)[1])):
        rr = dia / 2
        zc = Z_APEX + rr * math.sqrt(2)
        groove_straw[nm] = {"dia": round(dia, 2), "centre_z": round(zc, 2), "below_top_face": round(Z_TOP - zc, 2),
                            "end_wall_covers_mm": round(min(Z_TOP, zc + rr) - (zc - rr), 2)}
        assert zc < Z_TOP, (nm, "straw centre below the top of the end wall: the wall stops it")
        st = Pos(X_WALL + 0.05, Y_GROOVE, zc) * Rot(0, 90, 0) * Cy(rr - 0.05, LENGTHS[0] + CUT_ROOM,
                                                                     align=(Align.CENTER, Align.CENTER, Align.MIN))
        assert (holderM & st).volume < 1.0, (nm, "straw lies in the groove")
    c["groove_straw"] = groove_straw
    # 4. snaps: none. Straws come out by pulling (fingers).
    c["snaps"] = "none; each straw is held by three crush ribs and pulled out by hand"
    # 5. what the booklet claims: lengths from the zero (measured on the solid by probing the mark lines)
    measured = []
    for i, xm in enumerate(X_MARK):
        z, y = Z_APEX + 2.0 - 0.3, Y_GROOVE - 2.0
        xs = [xm - 1.0 + 0.01 * k for k in range(201)]
        cut = [x for x in xs if not _inside(holderM, (x, y, z))]
        centre = (min(cut) + max(cut)) / 2
        zx = [X_WALL - 1.0 + 0.01 * k for k in range(201)]
        wall = min(x for x in zx if not _inside(holderM, (x, Y_GROOVE, Z_APEX + 3.0)))
        measured.append(round(centre - wall, 2))
        assert abs(measured[-1] - LENGTHS[i]) <= 0.05, (i, measured[-1])
    c["mark_lengths_measured_mm"] = measured
    c["lip_gap_mm"] = {f"straw {i + 1}": round(L - SOCKET_DEPTH, 1) for i, L in enumerate(LENGTHS)}
    assert min(c["lip_gap_mm"].values()) >= 70.0
    # 6. household item ends: the straight part, and the band edges (done in 1)
    assert STRAW_LEN_BOUGHT[0] >= LENGTHS[0] + CUT_ROOM, "a straight straw of 17 cm reaches past mark 1"
    return c


# ---------------- tipping (rule 8): the holder put down on the table with 8 straws standing ----------------
def tipping(g):
    m_holder = g / 1000.0
    m_straw = 0.0006   # about 0.6 g per cut straw (assumed)
    W = 9.81 * (m_holder + 8 * m_straw)
    out = {}
    for name, half in (("front/back", BAR_W / 2), ("end", BAR_L / 2)):
        h = Z_FLOOR + LENGTHS[0]      # push at the top of straw 1
        out[name] = float(round(W * half / h, 3))
    return {"push_at_top_of_straw_1_N": out, "assumed": {"straw_g": 0.6, "holder_g": g},
            "note": "model estimate, not bench-tested: a light knock tips the holder over front or back; nothing breaks, "
                    "spills or pinches (no load, no liquid). The child plays it held below the chin and puts it down "
                    "between turns."}


# ---------------- outputs ----------------
QTY = {"holder": 1, "holder_S": 0, "holder_L": 0}
NAMES = {"holder": "holder M", "holder_S": "holder S", "holder_L": "holder L"}


def oracle(checks, g, h):
    import model as M
    p = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    d18 = M.semis(M.f_closed(LENGTHS[0], p), M.f_closed(LENGTHS[7], p))
    octaves = round(d18 / 12.0)
    notes_up = 1 + 7 * octaves     # an octave counted inclusively (C to C') is 8 notes of the scale
    lens = checks["mark_lengths_measured_mm"]
    lip_mm = lens[7] - SOCKET_DEPTH
    o = {
        "len_1": round(lens[0]), "len_8": round(lens[7]), "len_table_2": round(lens[1]),
        "shortest_straw": round(min(lens)),
        "lip_gap": math.floor(lip_mm / 10.0), "lip_gap_mm": round(lip_mm, 1),
        "straw_straight": math.ceil((lens[0] + CUT_ROOM) / 10.0),
        "straw_width_max": int(round(band(5)[1])),
        "mass": int(math.floor(g + 0.5)),
        "octave_steps": notes_up,
        "lengths_mm": [round(x) for x in lens],
        "lengths_table": {f"straw {i + 1}": round(x) for i, x in enumerate(lens)},
        "semitones_8_vs_1_nominal": round(d18, 2),
        "printed_g_estimate": g, "printed_h_estimate": h, "printed_h_rounded": round(h, 1),
        "plates_220mm": 1,
        "socket_depth_mm": SOCKET_DEPTH,
        "straw_width_min": round(band(3)[0], 1),
        "holder_size_map": {"3": "S", "4": "M", "5": "L"},
        "evidence_rows": [{"straw": i + 1, "length_mm": round(x), "air_from_socket_floor_mm": round(x),
                           "note_Hz_nominal": round(M.f_closed(x, p))} for i, x in enumerate(lens)],
        "profile_blow_across": ["blow a thin stream across the top", "the air inside wobbles", "a clear note"],
        "profile_blow_into": ["lips round the top", "air goes in and comes back out round the lips", "only a puff"],
        "_note": "Computed by experiments/AC-1/cad/ac_1.py: lengths measured on the exported holder from the end wall's inside "
                 "face (the zero) to the middle of each mark line; lip_gap = shortest straw minus the 10 mm socket, rounded "
                 "down (cm); straw_straight = mark 1 + 5 mm to hold and cut, rounded up (cm); straw_width_max = the largest "
                 "straw of Week 1 number 5 (hole 7.5 - 0.35), rounded; octave_steps from model.py (11.8 semitones = one "
                 "octave = 8 notes counted inclusively). mass/hours: tools/check_mesh.py summary (check_mesh.json), not a "
                 "slicer. Model estimate: not sliced, printed or bench-tested.",
    }
    return o


def parts_json(P, walls):
    rows = []
    for k, part in P.items():
        v = k.split("_")[1] if "_" in k else "M"
        bb = part.bounding_box().size
        row = {"id": k, "name": NAMES[k] if k != "holder" else "holder", "qty": QTY[k],
               "bbox_mm": [round(bb.X, 2), round(bb.Y, 2), round(bb.Z, 2)], "min_wall_mm": walls[k],
               "role": "frame", "load_path": False, "small": False,
               "marks": [f"socket digits 1-8 ({DIGIT_H:.0f} mm) and 1-8 dots in front of each socket, top face, 0.6 deep",
                         f"cut marks 1-8: lines across the groove, the lip and the front face, digits {DIGIT_H:.0f} mm on the "
                         "front face under each line, 0.6 deep", "groove end wall (the zero)",
                         f"variant letter {v}, {LETTER_H:.0f} mm, top face right end, 0.6 deep"],
               "print_face": "bottom face on the bed (flat, sockets and groove open upwards)",
               "variant_letter": v, "socket_bore_mm": SOCKET_D[v], "for_straw_number": VARIANT_STRAW[v]}
        if QTY[k] == 0:
            row["variant"] = True
            row["for"] = {"holder_S": "Week 1 straw number 3 (straws about 5 mm wide)",
                          "holder_L": "Week 1 straw number 5 (straws about 7 mm wide)"}[k]
        rows.append(row)
    return rows


def features():
    f = []
    add = lambda name, xyz, face: f.append({"part": "holder", "feature": name, "xyz": [round(c, 2) for c in xyz], "face": face})
    add("zero_end_wall", (X_WALL, Y_GROOVE, Z_APEX + 2.0), "inside face of the groove's end wall: THE ZERO (the straw's end touches it)")
    add("groove_start", (X_WALL, Y_GROOVE, Z_TOP), "top of the groove at the end wall")
    add("groove_end_open", (BAR_L / 2, Y_GROOVE, Z_TOP), "groove runs out through the right end (straws longer than mark 1 stick out)")
    add("groove_apex_mid", (0.0, Y_GROOVE, Z_APEX), "bottom of the V groove, middle")
    for i, xm in enumerate(X_MARK):
        add(f"mark_{i + 1}_groove", (xm, Y_GROOVE, Z_APEX + 1.0), f"mark {i + 1} line in the groove, {LENGTHS[i]:.0f} mm from the end wall")
        add(f"mark_{i + 1}_lip_top", (xm, Y_FRONT + LIP_T / 2, Z_TOP), f"mark {i + 1} line on the front lip's top")
        add(f"mark_{i + 1}_digit", (xm, Y_FRONT, LINE_Z0 - DIGIT_GAP - DIGIT_H / 2), f"digit {i + 1} on the front face under its line")
    for i, x in enumerate(X_SOCKET):
        add(f"socket_{i + 1}_mouth", (x, Y_SOCKET, Z_TOP), f"socket {i + 1} opening, top face")
        add(f"socket_{i + 1}_floor", (x, Y_SOCKET, Z_FLOOR), f"socket {i + 1} floor (closes the straw's bottom end), {SOCKET_DEPTH:.0f} mm below the top")
        add(f"socket_{i + 1}_digit", (x, Y_DIGIT, Z_TOP), f"digit {i + 1}, top face in front of socket {i + 1}")
        add(f"socket_{i + 1}_dots", (x, sum(Y_DOTS) / 2 if i >= 4 else Y_DOTS[0], Z_TOP), f"{i + 1} dots, top face, between the digit and the socket")
    add("variant_letter", (X_LETTER, Y_SOCKET, Z_TOP), "S, M or L, top face, right end")
    add("grip_left", (-(BAR_L / 2) + 6.0, 0.0, Z_TOP / 2), "left end: hold here (no socket, no mark)")
    add("grip_right", (BAR_L / 2 - 6.0, 0.0, Z_TOP / 2), "right end: hold here")
    add("front_face_centre", (0.0, Y_FRONT, Z_TOP / 2), "front face (the child's side; mark digits)")
    add("top_face_centre", (0.0, 0.0, Z_TOP), "top face")
    poses = {
        "frame": "x along the bar, the groove's end wall and socket 1 at the LEFT (-x) as seen from the front; y: front (-, the "
                 "child's side, groove and mark digits) to back (+, sockets); z up from the table. As printed = as used.",
        "zero": {"x": round(X_WALL, 2), "what": "end wall's inside face; every length is measured from here (in the groove) or "
                                                 "from the socket floor (in the holder): the same end of the straw"},
        "straw_in_groove": [{"straw": i + 1, "from": [round(X_WALL, 2), round(Y_GROOVE, 2)], "to_x": round(xm, 2), "mark": i + 1}
                            for i, xm in enumerate(X_MARK)],
        "straw_in_groove_centre_z": {"5 mm straw": round(Z_APEX + band(3)[0] / 2 * math.sqrt(2), 2),
                                     "7 mm straw": round(Z_APEX + band(5)[1] / 2 * math.sqrt(2), 2)},
        "straw_in_socket": [{"straw": i + 1, "axis_xy": [round(x, 2), round(Y_SOCKET, 2)], "bottom_z": Z_FLOOR,
                             "top_z": round(Z_FLOOR + L, 2), "top_above_holder_top_mm": round(Z_FLOOR + L - Z_TOP, 2)}
                            for i, (x, L) in enumerate(zip(X_SOCKET, LENGTHS))],
        "straw_end_rule": "the end that touched the end wall (the factory end) goes down into the socket; the cut end is the top",
        "playing_pose": "holder level, held by its two ends (grip_left, grip_right) below the chin, groove towards the child; "
                        "the top end of the straw played is just under the lower lip; the holder's top face is then "
                        "(straw length - 10 mm) below the lips: 72 mm for straw 8, 154 mm for straw 1",
        "order": "left to right: socket 1 (longest straw, 164 mm) ... socket 8 (shortest, 82 mm); tops step down to the right",
        "cutting_pose": "holder flat on the table, groove up and towards the grown-up; straw in the groove, end against the end "
                        "wall; cut at the mark, the holding hand on the wall side (left) of the cut",
    }
    return f, poses


def grams_hours(out_dir):
    cmp_ = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cmp_):
        d = json.load(open(cmp_))
        for p in d["parts"]:
            if os.path.basename(p["file"]) == "holder.stl":
                return float(p["est_grams"]), float(d["summary"]["total_hours"])
    import check_mesh
    m = check_mesh.load(os.path.join(out_dir, "holder.stl"))
    return float(round(abs(m.volume) / 1000 * 1.24 * 0.45, 1)), 1.3


def main():
    out_dir = os.path.join(HERE, "out")
    P = {"holder": holder("M"), "holder_S": holder("S"), "holder_L": holder("L")}
    for n, s in P.items():
        bb = s.bounding_box()
        assert abs(bb.min.Z) < 0.02, f"{n} sits on the bed ({bb.min.Z})"
        assert max(bb.size.X, bb.size.Y, bb.size.Z) >= 30.0 - 1e-6, n
        assert max(bb.size.X, bb.size.Y) <= 170.0, n
        assert len(s.solids()) == 1, (n, "one body")
    checks = assembly_checks(P)
    import check_mesh
    walls = {}
    for n, s in P.items():
        export_part(s, out_dir, n)
        walls[n] = check_mesh.wall_thickness(check_mesh.load(os.path.join(out_dir, f"{n}.stl")))[0]["p05_mm"]
    g, h = grams_hours(out_dir)
    vol = P["holder"].volume / 1000.0
    assert g >= 0.25 * vol * 1.24, ("mass sanity", g, vol)
    checks["grams"] = {"holder": g, "solid_volume_cm3": round(vol, 2), "headroom_under_72_g_percent": round(100 * (1 - g / LIGHT_G), 1)}
    checks["hours_estimate"] = h
    assert g <= 0.9 * LIGHT_G and h <= LIGHT_H, (g, h)
    checks["tipping"] = tipping(g)
    orc = oracle(checks, g, h)
    feats, poses = features()
    for nm, d in (("assembly_checks", checks), ("oracle", orc), ("features", feats), ("assembly_poses", poses),
                  ("parts", parts_json(P, walls))):
        with open(os.path.join(HERE, f"{nm}.json"), "w") as fh:
            json.dump(d, fh, indent=1)
            fh.write("\n")
    print(json.dumps({k: checks[k] for k in ("socket_fits", "grams", "hours_estimate", "mark_lengths_measured_mm", "groove_straw")}, indent=1))
    print("tipping", checks["tipping"]["push_at_top_of_straw_1_N"])
    print("oracle", {k: orc[k] for k in orc if not k.startswith(("_", "evidence", "profile", "lengths"))})


if __name__ == "__main__":
    main()
