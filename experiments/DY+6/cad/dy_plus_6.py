#!/usr/bin/env python3
"""DY+6 The Card-Plate Glider: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry, no part of another episode.
Run:  .venv/bin/python experiments/DY+6/cad/dy_plus_6.py

Four parts, no supports:
  clip_light, clip_middle, clip_heavy   the same outside: a ball nose 34 mm high, cut flat on both sides, with two springy fingers that
                                        hold the front edge of the card. Only the hole through the ball differs: big, small, none.
  post                                  an A-shaped stand with a 4 mm wide top edge: the glider balances on it, upside down.

Flight frame (clips, card, figures): x = 0 at the front edge of the card, + towards the back; y to the side, 0 = centre line; z up,
0 = middle of the card. The clips print lying on a flat side: flight y is the print height. The post prints lying on its side.
card_glider(), clip_on() and on_post() give the posed parts for the pictures.
"""
import json
import math
import os
import sys

from build123d import Axis, Box, Plane, Polygon, Polyline, Pos, Rot, ThreePointArc, extrude, make_face, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part  # noqa: E402
import model as MODEL  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
PLA = 1.24e-3            # g/mm3; the clips are printed at 100 % infill
MACHINE_VAR = 0.15       # +/-0.15 mm machine variation every opening is checked at

# ---------------- clips (mm) ----------------
BALL_R = 17.0            # blunt nose: a ball (rule: radius at least 12)
SIDE = 9.5               # flat sides at +/-9.5: the ball leaves the bed at 34 degrees from upright
BALL_X = -BALL_R         # middle of the ball: its back touches the card's edge
STOP_X = 0.0             # the card's front edge goes in up to here
FINGER_L = 16.0          # fingers over the card
FINGER_T = 1.6           # springy: load-bearing wall
SLOT = 1.2               # slot between the fingers at their root
GRIP_GAP = 0.35          # between the two grip ridges, empty (adjustable feature: strips of tape round the card's edge)
GRIP_X = 12.5            # ridges, behind the card's edge
RIDGE_L = 2.4            # length of a ridge at its foot
RIDGE_TOP = 0.3          # half the length of its flat top
BED_CHAMFER = 0.4        # the ridges' edge on the bed side: a squashed first layer cannot bridge the grip gap
LEAD = 1.4               # fingers open outwards at the mouth, each
NOTCH, NOTCH_D = 2.5, 2.0  # notch in the middle of both fingers, half width and depth: the centre line shows in it
ROOT_X = -4.0            # the fingers start inside the ball
ROOT_BACK = 3.0          # solid block between the ball and the card's edge starts this far inside the ball
WALL = 1.6               # light clip: wall of the hollow ball (it takes the bumps)
CAV_R = {"light": BALL_R - WALL, "middle": 13.12, "heavy": 0.0}      # radius of the hollow
RIM = 0.8                # the last bit of the hole is straight: no knife edge round it
CAV_STEEP = 43.0         # the hollow never leans further than this from upright (rule: 45)
CLIPS = ("light", "middle", "heavy")
CLIP_NO = {"light": 1, "middle": 2, "heavy": 3}

# ---------------- card (mm), cut by the grown-up from a cereal box ----------------
CARD_T = (0.35, 0.60)    # thickness the card allows (assumed for cereal boxes)
CARD_NOM = 0.5
TAPE_T = 0.05            # one layer of sticky tape
TAPE_TURNS = 1           # strips folded round the front edge: one layer above, one below
CARD_W, CARD_L = 260.0, 170.0       # one flat piece
FOLD = 30.0              # each side folds up along a line 3 cm in
CORNER = 100.0           # the corner cut off each side starts 10 cm behind the front edge
KEEL_L, KEEL_W, KEEL_H, KEEL_X = 100.0, 70.0, 20.0, 50.0    # keel strip 10 x 7 cm; it hangs down 2 cm; starts 5 cm behind the front edge
CARD_E = 2000.0          # N/mm2, stiffness of box card: assumed

# ---------------- post (mm) ----------------
POST_H = 46.0            # higher than the folded sides (30) hang down
POST_W = 36.0            # along the top edge = print height
POST_FOOT = 54.0         # over both feet
POST_T = 1.8             # legs
POST_TOP = 4.0           # width of the top edge
POST_TOP_T = 4.0         # solid bar under the top edge
TIE_Z, TIE_T = 14.0, 1.8 # cross-bar


def finger(sign):
    """profile in the x-z plane of one finger with its grip ridge; sign = +1 upper, -1 lower"""
    a, b, g = SLOT / 2, SLOT / 2 + FINGER_T, GRIP_GAP / 2
    pts = [(ROOT_X, a), (GRIP_X - RIDGE_L / 2, a), (GRIP_X - RIDGE_TOP, g), (GRIP_X + RIDGE_TOP, g), (FINGER_L, LEAD), (FINGER_L, LEAD + FINGER_T),
           (GRIP_X, b), (ROOT_X, b)]
    return Polygon(*[(x, sign * z) for x, z in pts], align=None)


def cavity_edge(r):
    """angle (degrees) where the round hollow turns into a straight hole, and the hole's radius there"""
    lo = min(CAV_STEEP, math.degrees(math.asin(min(1.0, (SIDE - RIM) / r))))
    return lo, r * math.cos(math.radians(lo))


def cavity(r):
    """hole through the ball along y: hollow like a ball inside, no roof flatter than 45 degrees, open at both sides"""
    lo, k = cavity_edge(r)
    y, e = r * math.sin(math.radians(lo)), SIDE + 1
    w = Polyline((k, y), (k, e), (0, e), (0, -e), (k, -e), (k, -y)) + ThreePointArc((k, -y), (r, 0), (k, y))
    return Pos(BALL_X, 0, 0) * revolve(make_face(w), Axis.Y)


def ball():
    """the nose, cut flat on both sides; turned about y, so that the front has no seam point"""
    k = math.sqrt(BALL_R ** 2 - SIDE ** 2)
    w = Polyline((k, SIDE), (0, SIDE), (0, -SIDE), (k, -SIDE)) + ThreePointArc((k, -SIDE), (BALL_R, 0), (k, SIDE))
    return Pos(BALL_X, 0, 0) * revolve(make_face(w), Axis.Y)


def slab(pts, half):
    """a profile in the x-z plane, made `half` wide to both sides"""
    return extrude(Plane.XZ * Polygon(*pts, align=None), amount=half, both=True)


def clip(kind):
    """in the flight frame"""
    r = CAV_R[kind]
    b = ball()
    f = extrude(Plane.XZ * (finger(1) + finger(-1)), amount=SIDE, both=True)
    x0, h = BALL_X + BALL_R - ROOT_BACK, SLOT / 2 + FINGER_T
    f += slab([(x0, -h), (STOP_X, -h), (STOP_X, h), (x0, h)], SIDE)
    if r:
        b -= cavity(r)
        f -= cavity(r)
    p = b + f
    x1 = GRIP_X - RIDGE_L
    p -= slab([(STOP_X, -SLOT / 2), (x1, -SLOT / 2), (x1, SLOT / 2), (STOP_X, SLOT / 2)], SIDE + 1)
    e = FINGER_L + 0.01
    g, c = GRIP_GAP / 2, BED_CHAMFER                            # +SIDE is the bed side: see to_print()
    p -= extrude(Plane.YZ.offset(x1) * Polygon((SIDE + 0.1, g + c + 0.1), (SIDE - c, g), (SIDE - c, -g), (SIDE + 0.1, -g - c - 0.1), align=None), amount=e - x1)
    return p - extrude(Polygon((e, -NOTCH), (FINGER_L - NOTCH_D, 0), (e, NOTCH), align=None), amount=10, both=True)


def post():
    """use frame: x across the top edge, y along it, z up from the table; middle of the feet at x = y = 0"""
    a, t, h = POST_FOOT / 2, POST_TOP / 2, POST_H
    k = (a - t) / h                                             # slope of the legs
    dx = POST_T * math.sqrt(1 + k * k)
    zi = h - POST_TOP_T                                         # solid bar under the top edge
    wi = a - dx - k * zi                                        # half the opening there; the legs meet below the bar if it is negative
    top = [(wi, zi), (-wi, zi)] if wi > 0 else [(0, (a - dx) / k)]
    out = Polygon((-a, 0), (-t, h), (t, h), (a, 0), (a - dx, 0), *top, (-a + dx, 0), align=None)
    w = lambda z: a - k * z - 0.2
    tie = Polygon((-w(TIE_Z), TIE_Z), (w(TIE_Z), TIE_Z), (w(TIE_Z + TIE_T), TIE_Z + TIE_T), (-w(TIE_Z + TIE_T), TIE_Z + TIE_T), align=None)
    return extrude(Plane.XZ * (out + tie), amount=POST_W / 2, both=True)


# ================================================================ print orientation
def to_print(name, p):
    if name == "post":
        return Pos(0, 0, POST_W / 2) * (Rot(-90, 0, 0) * p)
    return Pos(0, 0, SIDE) * (Rot(-90, 0, 0) * p)


# ================================================================ card and poses
def card_parts(t=CARD_NOM):
    """the folded card glider as solids: plate, two sides, keel"""
    b = CARD_W / 2 - FOLD
    plate = Pos(CARD_L / 2, 0, 0) * Box(CARD_L, 2 * b, t)
    sides = [extrude(Plane.XZ.offset(-s * b) * Polygon((0, 0), (CARD_L, 0), (CARD_L, FOLD), (CORNER, FOLD), align=None), amount=t / 2, both=True) for s in (1, -1)]
    fl = (KEEL_W - 2 * KEEL_H) / 2
    xm = KEEL_X + KEEL_L / 2
    keel = Pos(xm, 0, -t / 2 - KEEL_H / 2) * Box(KEEL_L, 2 * t, KEEL_H) + Pos(xm, 0, -t) * Box(KEEL_L, 2 * fl, t)
    return {"plate": plate, "sides": sides, "keel": keel}


def card_glider(t=CARD_NOM):
    c = card_parts(t)
    return c["plate"] + c["sides"][0] + c["sides"][1] + c["keel"]


def clip_on(kind, P=None):
    """the clip on the card: the flight frame is already its place"""
    return P[f"clip_{kind}"] if P else clip(kind)


def on_post(shape, x_bal):
    """glider parts turned upside down, balanced x_bal mm behind the front edge over the middle of the post"""
    return Pos(0, 0, POST_H + CARD_NOM / 2) * Rot(180, 0, 0) * (Pos(-x_bal, 0, 0) * shape)


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def mass(p):
    """g, and mm of its balance point in front of the card's edge"""
    c = p.center()
    return p.volume * PLA, -c.X, c.Y, c.Z


def nominal():
    return EX.nominal_params(MODEL)


def assembly_checks(P):
    out, Q = {}, nominal()
    inside = lambda p, x, y, z: p.is_inside((x, y, z))
    # 1 one body each; blunt nose
    assert all(len(p.solids()) == 1 for p in P.values())
    assert BALL_R >= 12
    out["nose_radius_mm"] = BALL_R
    # 2 grip on the card, over the allowed thickness and the machine variation
    t = lambda c, strips=TAPE_TURNS: c + 2 * TAPE_T * strips
    k = 3 * 3000 * (2 * SIDE * FINGER_T ** 3 / 12) / (GRIP_X - STOP_X) ** 3          # N/mm per finger
    worst = t(CARD_T[1]) - (GRIP_GAP - MACHINE_VAR)
    strain = 1.5 * FINGER_T * (worst / 2) / (GRIP_X - STOP_X) ** 2
    assert strain <= 0.015, "fingers bend far below the limit"
    pull = lambda c, dv=0.0, n=TAPE_TURNS: round(max(0.0, t(c, n) - GRIP_GAP - dv) / 2 * k * 2 * 0.3, 2)
    out["finger_strain_worst_pct"] = round(100 * strain, 2)
    out["grip_N"] = {"thin card": pull(CARD_T[0]), "middle card": pull(CARD_NOM), "thick card": pull(CARD_T[1]),
                     "thick card, tight print": pull(CARD_T[1], -MACHINE_VAR), "thin card, loose print": pull(CARD_T[0], MACHINE_VAR),
                     "thin card, loose print, 3 strips of tape": pull(CARD_T[0], MACHINE_VAR, 3)}
    heavy = mass(P["clip_heavy"])[0] / 1000 * 9.81
    assert pull(CARD_T[0]) > 1.5 * heavy and pull(CARD_T[0], MACHINE_VAR, 3) > 1.5 * heavy, "holds more than the heavy clip weighs"
    assert out["grip_N"]["thick card, tight print"] < 8, "a child can slide it on and off"
    assert SLOT - MACHINE_VAR >= t(CARD_T[1], 2) + 0.15, "card with two strips goes in up to the stop"
    assert GRIP_GAP - MACHINE_VAR >= 0.15, "the two fingers print apart"
    # 3 on the solids: slot open, stop behind it, holes as named
    for n in CLIPS:
        p = P[f"clip_{n}"]
        for x in (0.5, 5.0, GRIP_X, FINGER_L - 3):
            for y in (-SIDE + 1, 4.0, SIDE - 1):
                assert not inside(p, x, y, 0.0), "slot is open"
        zr = GRIP_GAP / 2 + 0.2                                     # inside a ridge, 0.2 mm deep
        assert inside(p, GRIP_X, 0.0, zr) and inside(p, GRIP_X, -SIDE + 0.1, zr) and not any(inside(p, GRIP_X, SIDE - 0.1, q) for q in (zr, -zr)), "ridges chamfered on the bed side only"
        q = to_print(f"clip_{n}", p)
        assert not inside(q, GRIP_X, zr, 0.1) and inside(q, GRIP_X, zr, 1.0), "the chamfer lies on the bed"
        assert inside(p, STOP_X - 0.2, 4.0, 0.0) and inside(p, STOP_X - WALL + 0.1, 0.0, 0.0), "card meets a stop as thick as the wall"
        assert not inside(p, FINGER_L - 0.5, 0.0, LEAD + 0.5) and inside(p, FINGER_L - 0.5, 4.0, LEAD + 0.5), "notch at the centre line"
        assert inside(p, BALL_X, 0, 0) == (n == "heavy"), "hole through the ball"
        assert inside(p, BALL_X - BALL_R + 0.5, 0, 0) and inside(p, BALL_X, 0, BALL_R - 0.5)
        bb = p.bounding_box()
        assert abs(bb.min.X - (BALL_X - BALL_R)) < 0.01 and abs(bb.max.Z - BALL_R) < 0.01, "the same outside"
    r = {n: cavity_edge(CAV_R[n])[1] for n in ("light", "middle")}
    out["ridge_gap_on_the_bed_mm"] = round(GRIP_GAP + 2 * BED_CHAMFER, 2)
    out["hole_at_the_side_mm"] = {n: round(2 * v, 1) for n, v in r.items()}
    assert r["light"] - r["middle"] > 2, "the two holes look different"
    # 4 masses: the model flies these parts
    for n in CLIPS:
        m, d, y, z = mass(P[f"clip_{n}"])
        out[f"clip_{n}_g"], out[f"clip_{n}_balance_in_front_mm"] = round(m, 2), round(d, 1)
        cm, cd = MODEL.CLIPS[CLIP_NO[n]]
        assert abs(cm - m) < 0.1 and abs(cd - d) < 0.3, (n, m, d)
        assert abs(y) < 0.05 and abs(z) < 0.05, "balanced left to right and up to down"
    I = MODEL.INPUTS
    for key, v in (("flat", CARD_W - 2 * FOLD), ("long", CARD_L), ("side", FOLD), ("cut", CORNER), ("keel_x", KEEL_X + KEEL_L / 2)):
        assert abs(I[key]["value"] * 1000 - v) < 1e-6, key
    assert abs(I["keel_a"]["value"] * 1e6 - KEEL_L * KEEL_W) < 1e-6
    # 5 posed: clip on the card, card on the post, for every clip
    c = card_parts()
    body = card_glider()
    for n in CLIPS:
        p = P[f"clip_{n}"]
        ridge = vol(p, c["plate"])
        assert ridge < 2 * 2 * SIDE * RIDGE_L * CARD_NOM, "only the ridges press into the card"
        assert vol(p, c["keel"]) < 0.01 and sum(vol(p, s) for s in c["sides"]) < 0.01
        x = MODEL.balance(dict(Q, clip=CLIP_NO[n]))[1] * 10
        assert vol(on_post(p, x), P["post"]) < 0.01, f"clip {n} clear of the post"
        assert vol(on_post(body, x), P["post"]) < 0.01, "card rests on the top edge"
        assert on_post(body + p, x).bounding_box().min.Z > 5, "the sides hang clear of the table"
        out[f"balance_{n}_cm"] = round(x / 10, 1)
    out["finger_room_clip_to_keel_mm"] = KEEL_X - FINGER_L
    # upside down on the post: balance point of the whole thing under the top edge
    g = Q["gsm"] * 1e-3
    b = CARD_W / 2 - FOLD
    a_s = 2 * (FOLD * CARD_L - 0.5 * FOLD * CORNER)
    z_s = (CARD_L * FOLD ** 2 / 2 - 0.5 * FOLD * CORNER * FOLD * 2 / 3) / (FOLD * CARD_L - 0.5 * FOLD * CORNER)
    z = (a_s * g * z_s - 2 * KEEL_H * KEEL_L * g * KEEL_H / 2) / (MODEL.card(Q)[0] * 1e6 * g)
    out["card_balance_point_below_top_edge_mm"] = round(z, 1)
    assert z > 0, "hanging, not standing on the edge"
    # 6 it weathercocks: the sides sit behind the balance point (share of the usual tail measure; 0.02 or more is common practice)
    xs = (FOLD * CARD_L ** 2 / 2 - 0.5 * FOLD * CORNER * CORNER / 3) / (FOLD * CARD_L - 0.5 * FOLD * CORNER)
    for n in CLIPS:
        x = MODEL.balance(dict(Q, clip=CLIP_NO[n]))[1] * 10
        v = a_s * (xs - x) / (2 * b * CARD_L * 2 * b)
        out[f"sides_behind_balance_{n}"] = round(v, 3)
        assert v > 0.02
    # 7 card strength (estimate): the heavy clip on the free 5 cm in front of the keel; pushed by the keel
    i = 2 * b * CARD_NOM ** 3 / 12
    out["card_droop_heavy_clip_mm"] = round(heavy * KEEL_X ** 3 / (3 * CARD_E * i), 1)
    out["card_buckles_at_N"] = round(math.pi ** 2 * CARD_E * i / (4 * KEEL_X ** 2), 1)
    out["push_on_the_front_at_60_m_s2_N"] = round(mass(P["clip_heavy"])[0] / 1000 * 60, 1)
    assert out["card_buckles_at_N"] > 1.5 * out["push_on_the_front_at_60_m_s2_N"]
    # 8 what flies
    m3 = MODEL.balance(dict(Q, clip=3))[2]
    out["flying_mass_g"] = {n: round(MODEL.balance(dict(Q, clip=CLIP_NO[n]))[2]) for n in CLIPS}
    out["energy_heavy_at_5_m_s_J"] = round(0.5 * m3 / 1000 * 25, 2)
    # 9 post: sideways push at the top that tips it (rests on its feet, 10 g on top)
    mp = P["post"].volume * PLA
    out["post_g_solid"] = round(mp, 1)
    out["post_tips_at_N"] = round(mp / 1000 * 9.81 * (POST_FOOT / 2) / POST_H, 3)
    out["post_with_heavy_glider_tips_at_N"] = round((mp + m3) / 1000 * 9.81 * (POST_FOOT / 2) / POST_H, 2)
    assert all(inside(P["post"], x, 0, POST_H - d) for x in (0, 1.5) for d in (0.3, POST_TOP_T - 0.3)), "solid bar under the top edge"
    # 10 sizes and walls
    for n, p in P.items():
        s = sorted(tuple(p.bounding_box().size))
        assert s[2] >= 30 and s[2] <= 180, n
    assert min(WALL, FINGER_T, POST_T) >= 1.6
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for n in CLIPS:
        c = f"clip_{n}"
        add(c, "tip of the nose", (BALL_X - BALL_R, 0, 0), "front, flight frame")
        add(c, "middle of the ball, on the flat side" if n == "heavy" else "middle of the hole, on the flat side", (BALL_X, -SIDE, 0), "flat side towards -y")
        add(c, "upper finger, end", (FINGER_L, 4, LEAD + FINGER_T), "top")
        add(c, "lower finger, end", (FINGER_L, 4, -LEAD - FINGER_T), "bottom")
        add(c, "notch for the centre line", (FINGER_L - NOTCH_D, 0, LEAD + FINGER_T), "top")
        add(c, "slot: the card stops here", (STOP_X, 0, 0), "inside")
    add("post", "top edge, middle", (0, 0, POST_H), "top, use frame")
    add("post", "foot, front", (-POST_FOOT / 2, 0, 0), "table, use frame")
    b, A = CARD_W / 2 - FOLD, "card"
    add(A, "front edge, middle", (0, 0, 0), "flight frame")
    add(A, "back edge, middle: flat, not bent", (CARD_L, 0, 0), "flight frame")
    for s, n in ((1, "left"), (-1, "right")):
        add(A, f"folded-up side, {n}, top at the back", (CARD_L, s * b, FOLD), "flight frame")
        add(A, f"fold line, {n}, front end (corner rounded off)", (0, s * b, 0), "flight frame")
        add(A, f"corner cut, {n}, back end", (CORNER, s * b, FOLD), "flight frame")
    add(A, "keel, where thumb and finger pinch", (KEEL_X + KEEL_L / 2, 0, -KEEL_H / 2 - 2), "flight frame")
    add(A, "keel, front end", (KEEL_X, 0, -KEEL_H), "flight frame")
    add(A, "tape round the front edge", (6, 0, CARD_NOM / 2), "flight frame")
    for n in CLIPS:
        add(A, f"balance point with the {n} clip", (MODEL.balance(dict(nominal(), clip=CLIP_NO[n]))[1] * 10, 0, CARD_NOM / 2), "top face, flight frame")
    return F


def oracle(res):
    Q = nominal()
    s = MODEL.summary(MODEL.homes(Q, 20261126))
    paths = {}
    for n in CLIPS:
        w = []
        d, ang, st = MODEL.fly(dict(Q, clip=CLIP_NO[n]), path=w)
        paths[n] = {"first_touch_m": round(d, 2), "path_t_x_z_nose": w[::15] + [w[-1]]}
    return {"middle_near_m": round(s["d"][1][0]), "middle_far_m": round(s["d"][1][2]), "shorter_m": round(sum(s["gap"]) / 2),
            "lane_m": 6,
            "check_flat_card_cm": {str(g): round(MODEL.balance(dict(Q, clip=2, gsm=g, keel_a=0.0))[1], 1) for g in (0.28, 0.45)},
            "_note": "model estimates (experiments/DY+6/model.py), not bench-tested",
            "homes": s, "balance_cm": {n: res[f"balance_{n}_cm"] for n in CLIPS}, "flying_mass_g": res["flying_mass_g"],
            "profile_light": ["nose up", "slows", "flutters down"], "profile_middle": ["glides"], "profile_heavy": ["nose down", "dives"],
            "paths_for_figures": paths}


MARKS = {"clip_light": ["big hole through the ball", "notch in both fingers"], "clip_middle": ["small hole through the ball", "notch in both fingers"],
         "clip_heavy": ["no hole", "notch in both fingers"], "post": ["no marks"]}
ROWS = {"clip_light": ["light clip (big hole)", "1", "lying on a flat side"], "clip_middle": ["middle clip (small hole)", "1", "lying on a flat side"],
        "clip_heavy": ["heavy clip (no hole)", "1", "lying on a flat side"], "post": ["post (A-shaped stand)", "1", "lying on its side"]}
NAMES = {"clip_light": "light clip", "clip_middle": "middle clip", "clip_heavy": "heavy clip", "post": "post"}


def write_outputs(PP, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in PP.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": NAMES[k], "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)],
                   "min_wall_mm": POST_T if k == "post" else FINGER_T, "role": "frame" if k == "post" else "moving", "load_path": k != "post",
                   "small": False, "marks": MARKS[k], "print_face": "one side (the profile lies on the bed)" if k == "post" else "one flat side"})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


def build():
    """all parts in the use frames"""
    P = {f"clip_{n}": clip(n) for n in CLIPS}
    P["post"] = post()
    return P


if __name__ == "__main__":
    parts = build()
    checks = assembly_checks(parts)
    printed = {n: to_print(n, p) for n, p in parts.items()}
    for n_, p_ in printed.items():
        assert abs(p_.bounding_box().min.Z) < 1e-6, n_
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(printed, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
