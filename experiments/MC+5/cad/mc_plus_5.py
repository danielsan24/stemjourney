#!/usr/bin/env python3
"""MC+5 The Floating Tower: one parametric part (build123d), printed twice. Run:  .venv/bin/python experiments/MC+5/cad/mc_plus_5.py

Original design, Apache-2.0 (The StemJourney contributors), redesign from concept: no outside geometry, no outside number.

The FRAME is a flat star of three legs with an arm that rises from one leg and leans to the middle. One frame stands on the table (the base),
the same frame upside down is the top. Three OUTSIDE strings join the leg ends; one short MIDDLE string joins the two arm tips.
Four slits, all the same, open at the end and narrower inside: a string is slid in from the side and jams, whatever its thickness
(0.7 to 1.2 mm). A knot sits behind the slit; in the leg ends it lies in a hollow with a
roof like a tent, so that the base stands flat and nothing has to be bridged in the print.

Part frame (mm), as printed: star flat on the bed, z up, axis x = y = 0; arm leg along +y; dot leg at 210 degrees, plain leg at 330 degrees.
World frame, for figures: the base frame as printed on the table; tower(P) places the top. The sizes live in ../model.py.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, Sphere, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part  # noqa: E402
import model as M  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15              # +/-0.15 mm machine variation every opening is checked at

# ---------------- bought object: the string ----------------
STRING_D = (0.7, 1.0, 1.2)      # thinnest, usual, thickest string the card allows
SQUEEZE = 0.85                  # a string jams where the slit is this share of its thickness (assumed, as in AC+1)
KNOT_K = (3.0, 4.0)             # a double knot is this many string thicknesses across, at least and at most (assumed)
# ---------------- slit (press fit by taper; the same taper as the slits of AC+1) ----------------
SLIT_END = 0.3                  # width at the closed end: narrower than the thinnest string (-0.4), so the string always jams on the way
SLIT_WIDE = 1.9                 # width where the taper ends: free for the thickest string (+0.7)
SLIT_TAPER = 6.4                # length of the taper
SLIT_FLARE = 5.0                # width at the open mouth
SLIT_OUT = 3.6                  # length of the flared mouth
SEAT = 2.2                      # closed end of the slit to the place where a 1.0 mm string jams
MOUTH = SLIT_TAPER + SLIT_OUT - SEAT    # seat to the open end
# ---------------- hollow for the knot in the leg ends ----------------
HOLLOW_W, HOLLOW_H = M.HOLLOW_W, M.HOLLOW   # free round and under the knot of the thickest string (4.8); height of the ridge
HOLLOW_SIDE, ROOF = M.HOLLOW_SIDE, M.ROOF   # upright side walls, then a roof that rises 1.05 for every 1 across to the slit
KNOT_Z, MARK_Z = M.KNOT_Z, M.MARK_Z         # top of a usual knot under the roof; where the slit opens into the roof
HOLLOW_IN = 4.0                 # how far it reaches past the seat, towards the middle
# ---------------- star ----------------
R_LEG = M.R_LEG                 # middle to the seat of an outside string
T_PAD, T_LEG = M.T_PAD, 6.0
W_PAD, L_PAD = 13.4, 17.0       # leg end: 3.2 mm wall beside the hollow
R_PAD = 2.0                     # rounding of its corners: not more, the hollow is open at this end and a wall must stay beside it
W_LEG = 10.0
HUB_D = 24.0
# ---------------- arm ----------------
A = M.A_ARM                     # height of the arm's tip above the bed
R_COL, T_ARM, W_ARM = 32.0, 12.0, 10.0   # middle of the upright from the axis, its depth, its width
V_ARM = 17.0                    # height of the leaning part, measured straight up (12 mm across the lean)
V_AXIS = M.V_AXIS               # height of the slit where the middle string sits
LEAN = 1.05                     # slope of the lean, up over across: a little steeper than 45 degrees, so it prints without supports
DOT_D, DOT_DEEP = 6.0, 0.8      # dot in the bed face of one leg: up in use on the top frame
EDGE = 0.4                      # first-layer chamfer
GUSSET = 4.0                    # 45 degree foot where the arm meets its leg
R_TIP = 2.0                     # rounding of the arm's upper corners: a blunt tip
ANG = {"arm": 90.0, "dot": 210.0, "plain": 330.0}


def slit_poly():
    """outline of a slit, seat at the origin, open towards +x"""
    x0, x1, x2 = -SEAT, -SEAT + SLIT_TAPER, MOUTH + 0.01
    e, w, f = SLIT_END / 2, SLIT_WIDE / 2, SLIT_FLARE / 2
    return Polygon((x0, -e), (x1, -w), (x2, -f), (x2, f), (x1, w), (x0, e), align=None)


def jam_x(d, err=0.0):
    """where a string of thickness d jams, from the closed end of the slit; err: the slit is that much wider"""
    return (SQUEEZE * d - err - SLIT_END) / (SLIT_WIDE - SLIT_END) * SLIT_TAPER


def hollow_profile():
    """end view of a hollow: s = across the leg, v = height; upright walls, then the roof up to its ridge"""
    w = HOLLOW_W / 2
    return Polygon((-w, -1), (w, -1), (w, HOLLOW_SIDE), (0, HOLLOW_H), (-w, HOLLOW_SIDE), align=None)


def knot_low(r, err=0.0):
    """height of the lowest point of a knot of radius r pulled up against the roof; err: every opening is that much wider"""
    return HOLLOW_SIDE + err + ROOF * (HOLLOW_W + err) / 2 - r * (1 + math.sqrt(1 + ROOF ** 2))


def arm_profile():
    """side view of the arm: u = distance from the axis, v = height; all corners rounded in the drawing itself"""
    ri, ro = R_COL - T_ARM / 2, R_COL + T_ARM / 2
    low = lambda u: A - V_AXIS - LEAN * u   # underside of the lean
    tip = -MOUTH
    pts = [(ri - GUSSET, 0), (ro + GUSSET, 0), (ro + GUSSET, T_LEG), (ro, T_LEG + GUSSET), (ro, low(ro) + V_ARM), ((V_ARM - V_AXIS) / LEAN, A),
           (tip, A), (tip, low(tip)), (ri, low(ri)), (ri, T_LEG + GUSSET), (ri - GUSSET, T_LEG)]
    pg = Polygon(*pts, align=None)
    far = [v for v in pg.vertices() if v.Y > A - 0.01 or v.Y > low(ri) - 0.01]
    return fillet(far, R_TIP)


def frame():
    p = Pos(0, 0, T_LEG / 2) * Cylinder(HUB_D / 2, T_LEG)
    for a in ANG.values():
        leg = Pos(R_LEG / 2, 0, T_LEG / 2) * Box(R_LEG, W_LEG, T_LEG)
        x1 = R_LEG + MOUTH
        pad = Pos(x1 - L_PAD / 2, 0, T_PAD / 2) * Box(L_PAD, W_PAD, T_PAD)
        pad = fillet(pad.edges().filter_by(Axis.Z), R_PAD)
        p += Rot(0, 0, a) * (leg + pad)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    p += extrude(Plane.YZ * arm_profile(), W_ARM / 2, both=True) & Pos(0, 0, EDGE) * Box(300, 300, 300, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # slits and hollows
    for a in ANG.values():
        cut = Pos(R_LEG, 0, 0) * extrude(slit_poly(), T_PAD + 1)
        x0, x1 = R_LEG - HOLLOW_IN, R_LEG + MOUTH + 1
        hol = Pos(x0, 0, 0) * extrude(Plane.YZ * hollow_profile(), x1 - x0)
        p -= Rot(0, 0, a) * (cut + hol)
    p -= Pos(0, 0, A - 30) * Rot(0, 0, -90) * extrude(slit_poly(), 31)
    a = math.radians(ANG["dot"])
    p -= Pos(DOT_R * math.cos(a), DOT_R * math.sin(a), DOT_DEEP / 2) * Cylinder(DOT_D / 2, DOT_DEEP)
    return p


MIN_WALL = (W_PAD - HOLLOW_W) / 2 - R_PAD    # beside the hollow at the end face of a leg, where the corners are rounded
DOT_R = 36.0                    # middle of the dot from the axis

FALL = {0: 0.0, 1: 240.0}       # degrees: the way the top falls without the string at the dot, straight away from the dot's side: along the
                                # line across the leg that is neither the dot leg nor the top's own arm leg; that leg stays level


# ================================================================ use poses (world: the base as printed, on the table)
def top_place(way=0, fall=0.0):
    """Location of the top frame. way 0: dot over dot; way 1: dot over the base's arm. fall: tipped by this many degrees about the
    lower end of the middle string, as it goes when the string at the dot is off."""
    a = ANG["dot"] if way == 0 else ANG["plain"]
    loc = Pos(0, 0, M.H) * Rot(0, 0, a) * Rot(180, 0, 0) * Rot(0, 0, -a)
    if fall:
        z = M.H - (A - V_AXIS)
        loc = Pos(0, 0, z) * Rot(0, 0, FALL[way]) * Rot(0, fall, 0) * Rot(0, 0, -FALL[way]) * Pos(0, 0, -z) * loc
    return loc


def world(way, q, fall=0.0):
    v = (top_place(way, fall) * Pos(*q)).position
    return (v.X, v.Y, v.Z)


def seat(n, z):
    a = math.radians(ANG[n])
    return (R_LEG * math.cos(a), R_LEG * math.sin(a), z)


def string_lines(way=0, fall=0.0):
    """{name: (knot, ..., end at the slit)} in the world; the outside strings are named after the TOP frame's leg.
    The outside knot is under the roof of the hollow in the base, the pen mark where the slit of the top opens into its hollow; the middle knot is under the tip of the top's arm."""
    out = {}
    for n in ANG:
        t = world(way, seat(n, MARK_Z), fall)
        b = seat(min(ANG, key=lambda m: math.dist(world(way, seat(n, 0))[:2], seat(m, 0)[:2])), KNOT_Z)
        out[n] = [b, t]
    out["middle"] = [world(way, (0, 0, A), fall), world(way, (0, 0, A - V_AXIS), fall), (0, 0, A - V_AXIS), (0, 0, A)]
    return out


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(x.volume for x in r) if isinstance(r, (list, tuple)) else r.volume


def tower(P, way=0, fall=0.0):
    return {"base": P["frame"], "top": top_place(way, fall) * P["frame"]}


def table_angle(P, way=0):
    """degrees the top tips before one of its leg ends lies on the table"""
    lo, hi = 0.0, 90.0
    assert top_z(P, hi, way) < 0
    for _ in range(12):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if top_z(P, m, way) > 0 else (lo, m)
    return lo


def top_z(P, fall, way=0):
    return (top_place(way, fall) * P["frame"]).bounding_box().min.Z


def width(p, x, z, ang, r0):
    """slit width measured on the solid, x from the seat towards the mouth"""
    a = math.radians(ang)
    f = lambda s: p.is_inside(((r0 + x) * math.cos(a) - s * math.sin(a), (r0 + x) * math.sin(a) + s * math.cos(a), z))
    w = []
    for sg in (-1, 1):
        s = 0.0
        while not f(sg * s) and s < 5:
            s += 0.01
        w.append(s)
    return sum(w)


def assembly_checks(P):
    out, f = {}, P["frame"]
    # 1 the slits, on the solid, and where every allowed string jams
    for n, ang, r0, z in [(k, a, R_LEG, (HOLLOW_H + T_PAD) / 2) for k, a in ANG.items()] + [("arm tip", -90.0, 0.0, A - V_AXIS / 2)]:
        for x in (-SEAT + 1.0, 0.0, SLIT_TAPER - SEAT):
            want = SLIT_END + (SLIT_WIDE - SLIT_END) * (x + SEAT) / SLIT_TAPER
            assert abs(width(f, x, z, ang, r0) - want) < 0.05, (n, x)
        a = math.radians(ang)
        assert f.is_inside(((r0 - SEAT - 1) * math.cos(a), (r0 - SEAT - 1) * math.sin(a), z)), "closed inside"
    tab = {}
    for d in STRING_D:
        tab[f"{d:g} mm string"] = [round(jam_x(d, e) - SEAT, 1) for e in (-MACHINE_VAR, 0, MACHINE_VAR)]
        for e in (-MACHINE_VAR, 0, MACHINE_VAR):
            assert 0.2 < jam_x(d, e) < SLIT_TAPER, (d, e)
    out["string jams this far outside the seat, mm, slit at -0.15 / nominal / +0.15"] = tab
    assert max(abs(v) for r in tab.values() for v in r) <= max(map(abs, M.ASSUMPTIONS["jam_mid"]["range"])) + 0.05, "model range"
    t = (SLIT_WIDE - SLIT_END) / 2 / SLIT_TAPER
    out["slit: degrees to each side; it holds itself when friction is above"] = [round(math.degrees(math.atan(t)), 1), round(t, 2)]
    # 2 the knot: cannot pass the slit, lies in the hollow, base flat on the table
    for d in STRING_D:
        assert KNOT_K[0] * d > SQUEEZE * d + 2 * MACHINE_VAR and knot_low(KNOT_K[1] * d / 2, -MACHINE_VAR) > 0.3 and KNOT_K[1] * d < HOLLOW_W - 2 * MACHINE_VAR
    for a in ANG.values():
        r, c, s = R_LEG, math.cos(math.radians(a)), math.sin(math.radians(a))
        assert not f.is_inside((r * c, r * s, 0.1)) and not f.is_inside(((R_LEG + MOUTH - .5) * c, (R_LEG + MOUTH - .5) * s, 1.0)), "hollow open below and at the end"
        for x in (jam_x(STRING_D[2], MACHINE_VAR) - SEAT, jam_x(STRING_D[2], -MACHINE_VAR) - SEAT):   # the biggest knot on the solid, against the roof
            k = KNOT_K[1] * STRING_D[2] / 2
            ball = lambda up: Pos((r + x) * c, (r + x) * s, knot_low(k) + k + up) * Sphere(k)
            assert vol(f, ball(-0.02)) < 0.02 and vol(f, ball(0.3)) > 0.1, "the biggest knot rests against the roof, not before"
    k = KNOT_K[1] * STRING_D[2] / 2
    out["biggest knot, ridge of the hollow, mm"] = [2 * k, HOLLOW_H]
    out["air under the biggest knot, pulled up against the roof, mm, at -0.15 / nominal / +0.15"] = [round(knot_low(k, e), 2) for e in (-MACHINE_VAR, 0, MACHINE_VAR)]
    out["roof of the hollow, degrees from the bed"] = round(math.degrees(math.atan(ROOF)), 1)
    assert ROOF >= 1 and T_PAD - HOLLOW_H >= 3.0, "no bridge over the hollow; 3 mm of slit above its ridge"
    assert abs(M.SLIT_SEAT - (SLIT_END + (SLIT_WIDE - SLIT_END) * SEAT / SLIT_TAPER)) < 0.001, "model: width of the slit at the seat"
    tops = [knot_low(a_ * d / 2) + a_ * d for d in STRING_D for a_ in KNOT_K]
    out["top of the knot under the roof, mm: lowest, usual, highest"] = [round(min(tops), 2), KNOT_Z, round(max(tops), 2)]
    assert max(abs(v - KNOT_Z) for v in tops) < 0.5, "far inside the +/-3 mm the model allows for mark and knot"
    # 3 the tower: nothing touches, both ways round, also when it leans or sways
    for way in (0, 1):
        T = tower(P, way)
        d = T["base"].distance_to(T["top"])
        out[f"way {way}: least air between the two frames mm"] = round(d, 1)
        assert d > 12
        for n, (b, t_) in ((k, v) for k, v in string_lines(way).items() if k != "middle"):
            assert math.dist(b[:2], t_[:2]) < 0.01 and abs(math.dist(b, t_) - M.MARK) < 0.01, "outside strings upright, slit to slit = the mark"
    assert abs(M.GAP - (string_lines()["middle"][2][2] - string_lines()["middle"][1][2])) < 0.01
    out["clear air between the arm tips along the middle string mm"] = M.GAP
    out["height of the tower mm"] = M.H
    top = tower(P)["top"]
    assert top.bounding_box().max.Z <= M.H + 0.01
    # 4 the string at the dot is off: it swings free until a leg end lies on the table
    c = f.center()
    for way in (0, 1):
        ang = table_angle(P, way)
        lift = world(way, seat("dot", 0), 20)[2] - world(way, seat("dot", 0))[2]
        assert lift == max(world(way, seat(n, 0), 20)[2] - world(way, seat(n, 0))[2] for n in ANG) > 0, "the leg with the dot goes up"
        for k in range(0, int(ang) + 1, 5):
            assert vol(f, top_place(way, k) * f) < 1.0, f"way {way}: touches the base at {k}"
        out[f"way {way}, string at the dot off: the top tips this far before a leg end lies on the table, deg"] = round(ang)
        cx = world(way, (c.X, c.Y, c.Z), ang)
        both = [(c.X + cx[0]) / 2, (c.Y + cx[1]) / 2]
        edge = min(both[0] * math.cos(math.radians(b)) + both[1] * math.sin(math.radians(b)) + (R_LEG + MOUTH) / 2 for b in (90, 210, 330))
        out[f"way {way}: centre of mass of both frames then stays inside the feet by, mm"] = round(edge, 1)
        assert edge > 0, "the base does not go over by itself"
    push = M.ASSUMPTIONS["mass"]["value"] * 2 * M.G0 * (R_LEG + MOUTH) / 2 / M.H
    out["sideways push at the top that tips the tower when its base is not taped down, N"] = round(push, 2)
    # 5 strength of the arm where it leaves the leg: solid section, and shell only (2 wall loops)
    sh = 0.87
    def mod(b, h, shell):
        i = b * h ** 3 / 12 - ((b - 2 * sh) * (h - 2 * sh) ** 3 / 12 if shell else 0)
        return i / (h / 2)
    z = A - T_LEG
    for lab, m, b, h in (("pull of 20 N on the middle string", 20 * R_COL, W_ARM, T_ARM), ("sideways push of 20 N on the arm's tip", 20 * z, T_ARM, W_ARM)):
        v = [round(m / mod(b, h, q), 1) for q in (False, True)]
        out[f"{lab}: MPa across the layers, solid / walls only"] = v
        assert v[1] < 20, "assumed limit across the layers 20 MPa"
    out["sideways push on the arm's tip that reaches 20 MPa, walls only, N"] = round(20 * mod(T_ARM, W_ARM, True) / z)
    # 6 sizes, model numbers
    bb = f.bounding_box().size
    assert max(bb.X, bb.Y) > 30 and len(f.solids()) == 1
    assert abs(c.Y - M.INPUTS["cg_y"]["value"]) < 0.05 and abs(c.Z - M.INPUTS["cg_z"]["value"]) < 0.05, (c.Y, c.Z)
    g = f.volume * 1.24e-3
    out["one frame, solid, g"] = round(g, 1)
    assert 0.4 * g <= M.ASSUMPTIONS["mass"]["value"] <= g, "slicer weight against solid weight"
    out["walls mm: beside a hollow, beside a slit at a leg end, beside the arm's slit, over the ridge of the hollow, beside the hollow at the rounded end face"] = [round((W_PAD - HOLLOW_W) / 2, 1), round((W_PAD - SLIT_WIDE) / 2, 1), round((W_ARM - SLIT_WIDE) / 2, 1), round(T_PAD - HOLLOW_H, 1), round(MIN_WALL, 1)]
    out["no snap fit; a string comes out when it is slid towards the open end"] = True
    return out


def features(P):
    F = []
    add = lambda part, n, xyz, face: F.append({"part": part, "feature": n, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for n in ANG:
        add("frame", f"slit, {n} leg", seat(n, T_PAD), "upper face in print")
        add("frame", f"hollow for the knot, {n} leg", seat(n, HOLLOW_H), "bed face")
        add("frame", f"open end of the slit, {n} leg", [v * (R_LEG + MOUTH) / R_LEG for v in seat(n, 0)[:2]] + [T_PAD], "end of the leg")
    a = math.radians(ANG["dot"])
    add("frame", "dot", (DOT_R * math.cos(a), DOT_R * math.sin(a), 0), "bed face (up on the top frame)")
    add("frame", "slit at the arm's tip", (0, 0, A), "tip")
    add("frame", "middle of the star (hold here)", (0, 0, 0), "bed face (up on the top frame)")
    for lab, fall in (("tower", 0.0), ("tower, string at the dot off", table_angle(P))):
        w = lambda q: world(0, q, fall)
        add(lab, "dot on the top", w((DOT_R * math.cos(a), DOT_R * math.sin(a), 0)), "world")
        add(lab, "middle of the top (hold here)", w((0, 0, 0)), "world")
        for n in ANG:
            add(lab, f"slit of the top, {n} leg", w(seat(n, MARK_Z)), "world")
            add(lab, f"slit of the base, {n} leg", seat(n, T_PAD), "world")
        for n, pts in string_lines(0, fall).items():
            if fall and n == "dot":
                continue
            for i, q in enumerate(pts):
                add(lab, f"{n} string, point {i}", q, "world")
        add(lab, "tip of the base's arm", (0, 0, A), "world")
        add(lab, "tip of the top's arm", w((0, 0, A)), "world")
    return F


def oracle(res, P):
    rows = M.homes()
    T = M.table(rows)
    z = sorted(r["z"] for r in rows)
    tm = sorted(r["T"]["middle"] for r in rows)
    pct = lambda s, q: s[int(q * (len(s) - 1))]
    return {"mark_cm": M.MARK / 10, "string_piece_cm": STRING_PIECE / 10, "strings": 4, "height_cm": round(M.H / 10), "gap_cm": round(M.GAP / 10), "frames": 2,
            "height_mm": M.H, "height_read_mm (5th, 95th)": [round(pct(z, .05)), round(pct(z, .95))], "gap_mm": M.GAP,
            "homes_percent": {k: {m: v[m] for m in ("straight", "stands", "over")} for k, v in T.items()},
            "lean_deg (5th, middle, 95th)": {k: v["lean"] for k, v in T.items()},
            "pull_in_the_middle_string_N (5th, middle, 95th)": [round(pct(tm, q), 1) for q in (.05, .5, .95)],
            "tips_until_a_leg_end_lies_on_the_table_deg": res["way 0, string at the dot off: the top tips this far before a leg end lies on the table, deg"],
            "sequence": ["only laid in: the top is held by hand", "middle string tight: it stands", "string at the dot off: it tips right over", "9-12, a marker hangs from the dot leg instead: it stands"],
            "_note": "model estimates (experiments/MC+5/model.py), not bench-tested; mark, piece and counts are set by the design"}


STRING_PIECE = 300.0            # each of the four pieces of string


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    s = P["frame"].bounding_box().size
    dump([{"id": "frame", "name": "frame", "qty": 2, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": round(MIN_WALL, 2), "role": "frame",
           "load_path": True, "small": False, "marks": ["one round dot, 6 mm across, 0.8 mm deep, in the flat face of one leg without the arm", "a hollow with a tent-shaped roof for the knot under each leg end", "no letters or numbers"],
           "print_face": "the flat face of the star, with the dot; arm up"}], "parts.json")
    dump(features(P), "features.json"); dump(oracle(res, P), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"frame": ["frame (star with three legs and an arm; one is the base, one the top; both are the same)", "2", "star flat, arm up"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"frame": frame()}
    checks = assembly_checks(parts)
    export_part(parts["frame"], OUT, "frame")
    print("frame", parts["frame"].bounding_box().size, round(parts["frame"].volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
