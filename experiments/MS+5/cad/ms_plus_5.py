#!/usr/bin/env python3
"""MS+5 How Tall Is the Courtyard Tree?: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry. No MS-1 part is used (see spec.md section 4).
Run:  .venv/bin/python experiments/MS+5/cad/ms_plus_5.py

Two parts, both printed flat, no supports:
  gauge   a flat plate: a quarter-circle scale (0 to 75), a grip above it, two windows to look through and a stub with the string's hole.
  weight  a solid cylinder with a neck; the string is tied through the hole in its neck.

Print frame of the gauge: z up from the bed, marks on top. Level pose: x along the line of sight, towards the target; y up; the
string's hole at x = y = 0. The eye is behind the back window, at -x. At a reading a the gauge is turned up by a; the string then lies
along (-sin a, -cos a) in the gauge's own frame.
World (use) frame, for figures: X level, towards the target; Y away from the reader; Z up; 0 = the string's hole, on the marked face. The
reader sees the marked face with the target on the right. gauge_in_use(a) and weight_in_use() give the posed parts.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Circle, Cone, Cylinder, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import model as MODEL  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15       # +/-0.15 mm machine variation every opening is checked at
STRING_D = (1.0, 2.0)    # string the card allows

# ---------------- gauge (mm) ----------------
T = 3.2                  # plate thickness
R_EDGE = 105.0           # scale's outer edge, from the string's hole
FRONT = 12.0             # plate in front of the string's hole
BAR_H = 21.0             # bar under the windows, from y = 0 up
BACK = 112.0             # back end of the bar
CORNER_R = 7.0
GRIP_X0, GRIP_X1, GRIP_TOP, GRIP_R = -88.0, -18.0, 54.0, 12.0    # grip: 70 long, 33 above the bar
RIM = 34.0               # width of the scale's rim
SPOKE = 14.0             # width of the plate under the 45 line
SPOKE_LABEL = 14.0       # extra width on the 60 side, for the number 45
WEB_UNDER = 6.0          # plate left under the bar and behind the front edge strip
HUB_R = 26.0             # plate left round the string's hole
WIN_R = 5.0
# string's hole
STUB_D, STUB_H = 11.0, 7.0    # the string leaves 7 mm above the marks, so it swings clear of the plate
HOLE_CLEAR = 0.6         # free fit on a 2 mm string (bought object)
HOLE_D = STRING_D[1] + HOLE_CLEAR
HOLE_CH = 0.5
# windows
SIGHT_Y, SIGHT_Z = 10.5, T + 7.0        # line of sight above the string's hole, and above the bed
POST_X_FRONT, POST_X_BACK = 6.0, -105.0
POST_L, POST_W, POST_R, POST_CH = 8.0, 18.0, 3.2, 1.4
FRONT_WIN, BACK_WIN = 8.0, 6.0          # width of the square windows, standing on a corner (sloping walls: no bridge)
STEEP = 1.08                            # upper half of the windows a little steeper than 45 degrees: prints without support
POST_ROOF = 3.0                         # plastic above the front window's top corner
# marks
MARK_DEPTH = 0.8
TICK_R = R_EDGE - 3.0
TICKS = {5: (7.0, 1.0), 15: (12.0, 1.2), 45: (62.0, 2.0)}       # length, width
LABEL_R, LABEL_H = R_EDGE - 23.0, 7.5
LABELS = (0, 15, 30, 45, 60, 75)
LABEL_SIDE_0 = 7.0       # the 0 and the 45 stand beside the string's line
LABEL_45 = (62.0, -11.0, 9.5)    # distance from the string's hole, side, height: the biggest number, on the spoke
NOTCH = 4.0              # notch in the edge at 45, to be felt

# ---------------- weight (mm) ----------------
W_D, W_H = 32.0, 20.0    # solid body
W_CONE = 8.0             # 45 degree shoulder
NECK_D, NECK_H = 16.0, 10.0
TIE_CLEAR = 2.0          # generous free fit: the string goes through easily
TIE_D = STRING_D[1] + TIE_CLEAR
W_CH = 1.5
DENSITY = 1.24

HANG = 122.0             # from the string's hole to the weight's top: a finger's width past the edge of the scale


def sdir(a):
    """direction of the string in the gauge's own frame at reading a"""
    return -math.sin(math.radians(a)), -math.cos(math.radians(a))


def at(a, r, side=0.0):
    x, y = sdir(a)
    return x * r - y * side, y * r + x * side


def sector(r):
    """the quarter circle between readings 0 and 90"""
    return Circle(r) & Pos(-r, -r) * Rectangle(2 * r, 2 * r)


def outline():
    sk = sector(R_EDGE)
    sk += Pos(FRONT / 2, -R_EDGE / 2 + BAR_H / 2) * Rectangle(FRONT, R_EDGE + BAR_H)
    sk += Pos((FRONT - BACK) / 2, BAR_H / 2) * Rectangle(FRONT + BACK, BAR_H)
    corners = [v for v in sk.vertices() if (v.X > FRONT - 0.1) or (v.X < -BACK + 0.1)]
    sk = fillet(corners, CORNER_R)
    gw, gh = GRIP_X1 - GRIP_X0, GRIP_TOP - 2
    sk += Pos((GRIP_X0 + GRIP_X1) / 2, 2 + gh / 2) * RectangleRounded(gw, gh, GRIP_R)
    # lightening: two windows between hub, rim and the 45 spoke
    ri = R_EDGE - RIM
    ring = sector(ri)
    ring -= Rectangle(400, 2 * WEB_UNDER)                              # under the bar
    ring -= Rectangle(2 * WEB_UNDER, 400)                              # front strip: FRONT + WEB_UNDER wide
    ring -= Circle(HUB_R)
    ring -= _spoke()
    sk -= fillet(ring.vertices(), WIN_R)
    n = [at(45, R_EDGE + 1, -NOTCH - 0.5), at(45, R_EDGE + 1, NOTCH + 0.5), at(45, R_EDGE - NOTCH + 0.5)]
    return sk - Polygon(*n, align=None)


def _spoke():
    a, b = -SPOKE / 2 - SPOKE_LABEL, SPOKE / 2
    p = [at(45, 0, a), at(45, 0, b), at(45, 200, b), at(45, 200, a)]
    return Polygon(*p, align=None)


def tick(a):
    k = 45 if a == 45 else (15 if a % 15 == 0 else 5)
    ln, w = TICKS[k]
    r0 = R_EDGE - ln - 3 if k == 45 else TICK_R - ln
    r1 = R_EDGE - NOTCH if k == 45 else TICK_R
    return Polygon(at(a, r0, -w / 2), at(a, r1, -w / 2), at(a, r1, w / 2), at(a, r0, w / 2), align=None)


def label_pos(a):
    if a == 45:
        return at(a, LABEL_45[0], LABEL_45[1])
    return at(a, LABEL_R, LABEL_SIDE_0 if a == 0 else 0.0)


def marks():
    m = None
    for a in range(0, 80, 5):
        m = tick(a) if m is None else m + tick(a)
    for a in LABELS:
        x, y = label_pos(a)
        m += Pos(x, y) * Rot(0, 0, -a) * stroke_text(str(a), LABEL_45[2] if a == 45 else LABEL_H, stroke=1.6 if a == 45 else 1.2)
    return m


def post(x, win):
    h = SIGHT_Z + FRONT_WIN / math.sqrt(2) + POST_ROOF
    b = extrude(RectangleRounded(POST_L, POST_W, POST_R), amount=h)
    b = chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), POST_CH)
    b = Pos(x, SIGHT_Y, 0) * b
    w = win / math.sqrt(2)
    hole = extrude(Plane.YZ * Polygon((-w, 0), (0, -w), (w, 0), (0, w * STEEP), align=None), amount=POST_L * 1.5, both=True)
    return b - Pos(x, SIGHT_Y, SIGHT_Z) * hole


def gauge():
    p = extrude(outline(), amount=T)
    p -= Pos(0, 0, T - MARK_DEPTH) * extrude(marks(), amount=MARK_DEPTH + 1)
    p += Cylinder(STUB_D / 2, T + STUB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p += post(POST_X_FRONT, FRONT_WIN) + post(POST_X_BACK, BACK_WIN)
    top = T + STUB_H
    p -= Cylinder(HOLE_D / 2, 4 * top)
    p -= Cone(HOLE_D / 2 + HOLE_CH, HOLE_D / 2, HOLE_CH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p -= Pos(0, 0, top - HOLE_CH) * Cone(HOLE_D / 2, HOLE_D / 2 + HOLE_CH, HOLE_CH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


W_TOP = W_H + W_CONE + NECK_H
TIE_Z = W_H + W_CONE + 4.0


def weight():
    b = Cylinder(W_D / 2, W_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b = chamfer(b.faces().sort_by(Axis.Z)[0].edges(), W_CH)
    b += Pos(0, 0, W_H) * Cone(W_D / 2, W_D / 2 - W_CONE, W_CONE, align=(Align.CENTER, Align.CENTER, Align.MIN))
    n = Cylinder(NECK_D / 2, NECK_H + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    n = fillet(n.faces().sort_by(Axis.Z)[-1].edges(), 2.0)
    b += Pos(0, 0, W_H + W_CONE - 1) * n
    r = TIE_D / 2
    c = r / math.sqrt(2)
    hole = Circle(r) + Polygon((-c, c), (c, c), (0, c + c * STEEP), align=None)      # drop-shaped: no overhang over 45 degrees
    return b - Pos(0, 0, TIE_Z) * extrude(Plane.YZ * hole, amount=30, both=True)


# ================================================================ use poses
Z_STRING = T + STUB_H     # the string's plane above the bed


def gauge_in_use(a=0.0, p=None):
    """turned up by a; world X = towards the target, Z = up, marked face towards the reader (-Y)"""
    return Rot(90, 0, 0) * Rot(0, 0, a) * (Pos(0, 0, -T) * (p or gauge()))


def weight_in_use(p=None):
    return Pos(0, -STUB_H, -HANG - W_TOP) * (p or weight())


def string_in_use():
    return Pos(0, -STUB_H, 0) * Cylinder(STRING_D[1] / 2, HANG + (W_TOP - TIE_Z), align=(Align.CENTER, Align.CENTER, Align.MAX))


def world(a, x, y, z):
    """a point of the gauge (print frame) in the world at reading a"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return x * c - y * s, -(z - T), x * s + y * c


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


EYE_BACK = 30.0           # eye behind the back window: two fingers


def assembly_checks(P):
    out = {}
    Q, W = P["gauge"], P["weight"]
    assert len(Q.solids()) == 1 and len(W.solids()) == 1
    # 1 openings, nominal and at the machine variation
    assert HOLE_D - MACHINE_VAR >= STRING_D[1] + 0.35, "2 mm string goes through the string's hole"
    assert TIE_D - MACHINE_VAR >= STRING_D[1] + 0.35, "string goes through the weight"
    out["string_hole_mm"] = HOLE_D
    # 2 on the solids
    for z in (0.2, T, T + STUB_H - 0.2):
        assert not Q.is_inside((0, 0, z)), "string's hole is open"
        assert Q.is_inside((HOLE_D / 2 + 1.5, 0, z)), "stub is solid"
    for x in (POST_X_FRONT, POST_X_BACK):
        assert not Q.is_inside((x, SIGHT_Y, SIGHT_Z)) and Q.is_inside((x, SIGHT_Y + POST_W / 2 - 1, SIGHT_Z)), "window is open"
        assert Q.is_inside((x, SIGHT_Y, SIGHT_Z + FRONT_WIN / math.sqrt(2) + POST_ROOF / 2)), "roof above the window"
    # nothing of the gauge stands in the line of sight, along its whole length
    ray = Pos(-40, SIGHT_Y, SIGHT_Z) * Rot(0, 90, 0) * Cylinder(BACK_WIN / 2 - 0.3, 260)
    assert vol(Q, ray) < 0.01, "clear line of sight"
    for x in (-10, 0, 10):
        assert not W.is_inside((x, 0, TIE_Z)), "hole in the neck is open"
    assert W.is_inside((0, 0, TIE_Z + TIE_D / 2 + 1.5)), "plastic above the string"
    # 3 marks: on solid plate, at the right angle seen from the string's hole, line parallel to the sight at 0 = square to it
    for a in range(0, 80, 5):
        r = TICK_R - 3 if a != 45 else R_EDGE - 20
        x, y = at(a, r)
        assert not Q.is_inside((x, y, T - MARK_DEPTH / 2)) and Q.is_inside((x, y, T - MARK_DEPTH - 0.3)), f"mark {a}"
        assert abs(math.degrees(math.atan2(-x, -y)) - a) < 1e-6
    out["mm_per_degree_at_the_edge"] = round(TICK_R * math.pi / 180, 2)
    # 4 posed: string and weight clear of the gauge at every reading
    for a in range(-10, 76, 5):
        g = gauge_in_use(a, Q)
        assert vol(g, weight_in_use(W)) < 0.01, f"weight clear at {a}"
        s = Pos(0, -STUB_H, -8) * Cylinder(STRING_D[1] / 2, HANG - 10, align=(Align.CENTER, Align.CENTER, Align.MAX))
        assert vol(g, s) < 0.01, f"string clear at {a}"
    out["weight_top_beyond_edge_mm"] = HANG - R_EDGE
    lean = math.degrees(math.atan((STUB_H - STRING_D[0] / 2) / R_EDGE))
    out["gauge_may_lean_sideways_deg"] = round(lean, 1)
    assert lean >= 3.0, "string swings clear when the gauge leans a little"
    out["reading_error_when_read_10_deg_from_the_side_deg"] = round(math.degrees(STUB_H * math.tan(math.radians(10)) / TICK_R), 2)
    # 5 the view: eye two fingers behind the back window
    L = POST_X_FRONT - POST_X_BACK
    half = FRONT_WIN / 2
    out["front_window_half_view_deg"] = round(math.degrees(math.atan(half / (L + EYE_BACK))), 2)
    out["back_window_shows_at_the_front_mm"] = round(BACK_WIN * (L + EYE_BACK) / EYE_BACK, 1)
    assert out["back_window_shows_at_the_front_mm"] > FRONT_WIN * math.sqrt(2) + 2, "the whole front window is seen through the back one"
    eye_off = (BACK_WIN / 2) * 0.4
    out["eye_1.2mm_off_middle_deg"] = round(math.degrees(eye_off / (L + EYE_BACK)), 2)
    # where the weight is, seen from the eye: beside the cheek, never in front of the eye
    for a in (45, 60):
        ex, _, ez = world(a, POST_X_BACK - EYE_BACK, SIGHT_Y, SIGHT_Z)
        out[f"weight_top_below_eye_at_{a}_mm"] = round(ez + HANG, 1)
        out[f"weight_level_distance_from_eye_at_{a}_mm"] = round(-ex, 1)
        assert -ex - W_D / 2 > 35, "the weight hangs in front of the face, not against it"
    # 6 strength (estimates): a 10 N knock on the top of a window post
    h = SIGHT_Z + FRONT_WIN / math.sqrt(2) + POST_ROOF - T
    s_post = 6 * 10.0 * h / (POST_W * POST_L ** 2)
    out["post_stress_at_10N_MPa"] = round(s_post, 2)
    assert s_post < 6, "a knock does not snap a window post off (a quarter of the strength across layers)"
    # 7 sizes, walls, mass
    for k, p in P.items():
        s = sorted((p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
        assert s[1] >= 30 and s[2] <= 180, f"{k}: {s}"
    assert min(T, RIM, SPOKE, FRONT + WEB_UNDER, (STUB_D - HOLE_D) / 2) >= 1.6 and T - MARK_DEPTH >= 1.6
    m = W.volume / 1000 * DENSITY
    out["weight_solid_g"] = round(m, 1)
    I = MODEL.INPUTS
    assert abs(I["weight_g"]["value"] - m) < 1.5 and I["weight_d"]["value"] == W_D and abs(I["weight_h"]["value"] - W_TOP) < 0.6 and abs(I["string_l"]["value"] - HANG) < 3, (m, W_TOP, HANG)
    out["swing_time_there_and_back_s"] = round(2 * math.pi * math.sqrt((HANG + W_TOP - W_H / 2) / 9810), 2)
    # 8 the readings the card quotes
    for f, a in ((0.5, 63), (1.0, 45), (2.0, 27)):
        assert round(math.degrees(math.atan(1 / f))) == a
    out["times_table"] = {str(a): round(math.tan(math.radians(a)), 2) for a in (30, 45, 60)}
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    g = "gauge"
    add(g, "string's hole", (0, 0, T + STUB_H), "marked face")
    add(g, "string's hole, back (the knot sits here)", (0, 0, 0), "back = bed face")
    add(g, "front window, middle", (POST_X_FRONT, SIGHT_Y, SIGHT_Z), "along the line of sight")
    add(g, "back window, middle", (POST_X_BACK, SIGHT_Y, SIGHT_Z), "along the line of sight")
    add(g, "grip, middle", ((GRIP_X0 + GRIP_X1) / 2, (BAR_H + GRIP_TOP) / 2, T), "marked face")
    for a in LABELS:
        add(g, f"number {a}", (*label_pos(a), T), "marked face")
        add(g, f"line {a}, outer end", (*at(a, TICK_R), T), "marked face")
    add(g, "long 45 line, middle", (*at(45, R_EDGE - 34), T), "marked face")
    add(g, "notch at 45", (*at(45, R_EDGE - NOTCH), T / 2), "edge")
    add("weight", "hole for the string", (0, 0, TIE_Z), "neck")
    add("weight", "top of the neck", (0, 0, W_TOP), "top")
    add("weight", "bottom", (0, 0, 0), "bed face = down in use")
    A = "assembly"
    add(A, "string leaves the gauge (all readings)", (0, -STUB_H, 0), "world")
    add(A, "weight, top (all readings)", (0, -STUB_H, -HANG), "world")
    add(A, "weight, bottom", (0, -STUB_H, -HANG - W_TOP), "world")
    for a in (0, 45):
        add(A, f"eye at reading {a}: two fingers behind the back window", world(a, POST_X_BACK - EYE_BACK, SIGHT_Y, SIGHT_Z), "world")
        add(A, f"front window at reading {a}", world(a, POST_X_FRONT, SIGHT_Y, SIGHT_Z), "world")
        add(A, f"grip at reading {a}", world(a, (GRIP_X0 + GRIP_X1) / 2, (BAR_H + GRIP_TOP) / 2, T), "world")
    return F


def oracle(res):
    nom = EX.nominal_params(MODEL)
    out = MODEL.homes(nom, 20261126)
    q = lambda k, f, s=1.0: round(sorted(abs(o[k]) for o in out)[int(f * (len(out) - 1))] * s, 2)
    ex = MODEL.example()
    return {"tree_error_m": 1, **ex, "times_30": 0.6, "times_60": 1.7,
            "_note": "model estimates (experiments/MS+5/model.py), not bench-tested",
            "homes": {"child stands nearest tape B, %": round(100 * sum(1 for o in out if o[1] == 1.0) / len(out), 1),
                      "tree wrong by, m (middle, 9 of 10)": [q(3, .5), q(3, .9)], "tree wrong by, % (middle, 9 of 10)": [q(2, .5, 100), q(2, .9, 100)]},
            "eye_position": f"{EYE_BACK:.0f} mm (two fingers) behind the back window, named points 'eye at reading 0' and 'eye at reading 45' in features.json",
            "readings_at_tapes_deg": {"A, half a string": 63, "B, one string": 45, "C, two strings": 27},
            "profile_walk_closer": ["reading grows"], "profile_walk_away": ["reading shrinks"]}


MARKS = {"gauge": ["a line every 5, longer every 15, the longest at 45", "numbers 0, 15, 30, 45, 60, 75, upright when the string hangs there", "notch in the edge at 45"],
         "weight": ["no numbers or letters"]}
ROWS = {"gauge": ["gauge (scale, grip, two windows, hole for the string)", "1", "flat, marks up"],
        "weight": ["weight (cylinder with a neck)", "1", "standing, neck up"]}
WALLS = {"gauge": T, "weight": 4.0}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in P.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": k, "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": "frame" if k == "gauge" else "moving", "load_path": k == "weight", "small": False, "marks": MARKS[k],
                   "print_face": "the plain back" if k == "gauge" else "the flat bottom"})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


if __name__ == "__main__":
    parts = {"gauge": gauge(), "weight": weight()}
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
