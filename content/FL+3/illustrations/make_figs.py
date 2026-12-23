#!/usr/bin/env python3
"""The pictures of the card FL+3 "Beetle Boats", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/FL+3/illustrations/make_figs.py [name ...]
Every boat floats as deep as cad/oracle.json says for the beetles aboard (empty_draft + n * sinks_per_beetle) and leans as far as its
freeboard says. The water has a hole where the boat is, so the waterline on the hull is exact. No picture before page 4 shows a full count.
"""
import json
import math
import os
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (34, -14)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("FL+3")
M = P.cad("experiments/FL+3/cad/fl_plus_3.py")
O = json.load(open(os.path.join(ROOT, "experiments", "FL+3", "cad", "oracle.json"), encoding="utf-8"))

P.add("round_boat", lambda: M.boat("round"), C.SUN, label="round boat")
P.add("pointed_boat", lambda: M.boat("pointed"), C.LEAF, label="pointed boat")
P.add("beetle", lambda: M.beetle(), C.CORAL, marks=[3.2])
P.features("experiments/FL+3/cad/features.json")
SEATS = P.num("seats", lambda: {k: [tuple(map(float, q)) for q in M.seats(k)] for k in ("round", "pointed")})
RIM, BT, FLOOR = 12.0, 4.0, {"round": 1.2, "pointed": 1.8}
EDGE = {"round": 36.3, "pointed": 51.6}

# household things, simple and to scale: a bowl 30 cm across with 5 cm of water, a towel, a jug, a kitchen scale, a small spoon
LEVEL, BOWL_D, BOWL_H, BOWL_B = 53.0, 300.0, 80.0, 250.0
TOWEL = "#e4dcf0"
P.add("bowl", lambda: C.cup(BOWL_D, BOWL_H, 3, d_bottom=BOWL_B), C.GLASS, id=None)
P.add("towel", lambda: C.block(400, 330, 4), TOWEL, id=None)
P.add("jug", lambda: C.cup(90, 120, 3, d_bottom=76), "#c9d3dc", id=None)
P.add("scale", lambda: C.block(150, 170, 18), C.GREY, id=None)
P.add("display", lambda: C.block(64, 30, 0.6), "#ffffff", id=None)


def _spoon():
    from build123d import Pos
    return C.turned([(0, 0), (8, 1.5), (14, 6), (15, 9), (13.6, 9), (12.8, 6.8), (7.4, 2.8), (0, 1.4)]) + Pos(60, 0, 7.4) * C.block(94, 6, 1.6)


P.add("spoon", _spoon, "#cfd6dd", id=None)


# ---------------------------------------------------------------- a boat afloat
def draft(kind, n):
    return O["empty_draft_mm_" + kind] + n * O["sinks_per_beetle_mm_" + kind]


def lean(kind, n):
    """how far the boat leans with an uneven top layer, in degrees (from the model's freeboard)"""
    if not n:
        return 0.0
    return math.degrees(math.asin(max(0.0, RIM - draft(kind, n) - O["freeboard_mm_" + kind][str(n)]) / EDGE[kind]))


def boat(sc, kind, n=0, at=(0, 0), level=LEVEL, deg=None, deep=None, tilt=None):
    """the boat with n beetles, floating; returns (boat item, beetle items). It leans towards the odd beetles of the top layer."""
    d = draft(kind, n) if deep is None else deep
    seats, per = SEATS[kind], len(SEATS[kind])
    odd = seats[:n % per]
    if tilt is None:
        tilt = []
        if odd:
            sx, sy = (sum(q[i] for q in odd) for i in (0, 1))
            L = math.hypot(sx, sy)
            a = lean(kind, n) if deg is None else deg
            tilt = [("y", a * sx / L), ("x", -a * sy / L)]       # small angles: their order hardly matters
    b = sc.put(kind + "_boat", tilt=tilt)
    b.at = C.np.array([at[0], at[1], level]) - b.R @ C.np.array([0, 0, d])
    bs = []
    for i in range(n):
        x, y = seats[i % per]
        bs.append(sc.put("beetle", at=b.pt((x, y, FLOOR[kind] + BT * (i // per))), tilt=tilt))
    return b, bs


def place(kind, bt, i):
    """world point of the top of seat i (the middle of beetle number i + 1 when it lies there)"""
    x, y = SEATS[kind][i % len(SEATS[kind])]
    return bt.pt((x, y, FLOOR[kind] + BT * (i // len(SEATS[kind]) + 1)))


def _posed(shape, it):
    from build123d import Axis, Pos
    for ax, deg in it.tilt:
        shape = shape.rotate({"x": Axis.X, "y": Axis.Y}[ax], deg)
    return Pos(*[float(v) for v in it.at]) * shape


def water(sc, name, boats, size=None, level=LEVEL, y0=0.0, flood=()):
    """the bowl's water, or a block of water size=(x, y, z) under `level`, with a hole for every boat; flood: solids that stand in the water"""
    def make():
        from build123d import Pos, extrude
        w = Pos(0, y0, level - size[2]) * C.block(*size) if size else C.cup_water(BOWL_D, BOWL_H, level, 3, d_bottom=BOWL_B)
        for b in boats:
            w -= _posed(extrude(M.outline(b.name.split("_")[0]), 60), b)
        for it in flood:
            w -= _posed(M.beetle() if it.name == "beetle" else M.boat(it.name.split("_")[0]), it)
        return w
    pose = [(b.name, *b.at, *b.tilt) for b in list(boats) + list(flood)] + [size, level, y0, BOWL_D, BOWL_H, BOWL_B]
    key = f"{name}_water_{zlib.crc32(repr(pose).encode()):x}"
    return sc.water(make, name=key)


def bowl(sc, towel=False):
    if towel:
        sc.put("towel", at=(0, 0, -4))
    return sc.put("bowl", see=True)


def upright(x, y0, y1):
    """a height: an upright line with two heads"""
    a, b = min(y0, y1), max(y0, y1)
    return C.arrow(x, (a + b) / 2, x, a, w=0.6, hs=2.2) + C.arrow(x, (a + b) / 2, x, b, w=0.6, hs=2.2)


def stream(x0, y0, x1, y1, w=1.8):
    """falling water, flat on the picture"""
    d = f"M{x0:.2f},{y0:.2f}Q{x1:.2f},{y0:.2f} {x1:.2f},{y1:.2f}"
    return (f'<path d="{d}" fill="none" stroke="{C.WATER_LINE}" stroke-width="{w + 0.6}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{C.WATER_TOP}" stroke-width="{w}" stroke-linecap="round"/>')


BOATS = ["round_boat", "pointed_boat"]
S = (57, 39)                              # a step picture, three to a row


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    bowl(sc, True)
    a, _ = boat(sc, "pointed", at=(-52, 0))
    b, _ = boat(sc, "round", at=(62, 34))
    water(sc, "hero", [a, b])
    q = sc.put("beetle", at=(-52, 0, LEVEL + 48))
    pic = C.Picture("hero", "Two empty boats float in a bowl of water: a green pointed one and a yellow round one. A child's hand holds a red beetle over the pointed boat.",
                    size=(182, 96), page=1, kind="cover", state=BOATS + ["beetle"], shows_answer=False, hides="both boats are empty")
    fr = pic.scene(sc, (36, -10), crop=((0, 0, LEVEL + 4), 158))
    x, y = fr.w(q.pt((14, 0, 2)))
    pic.add(C.hand(x - 1, y - 0.5, 1.5, 24, "pinch"))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("pointed_boat", at=(-62, 34, 0))
    b = sc.put("round_boat", at=(48, 38, 0))
    bs = [sc.put("beetle", at=(-95 + 38 * (i % 6), -28 - 40 * (i // 6), 0)) for i in range(12)]
    pic = C.Picture("parts", "The printed parts: one pointed boat, one round boat and 12 beetles.", size=(98, 74), page=1, kind="bom",
                    state=BOATS + ["beetle"], new=[], shows_answer=False)
    fr = pic.scene(sc, (52, 0), room=(10, 1, 9, 1))
    pic.pointer(fr, 27, 6.5, "pointed boat ×1", a.pt((0, 17.9, 12)))
    pic.pointer(fr, 72, 6.5, "round boat ×1", b.pt((12, 33.5, 12)))
    pic.pointer(fr, 49, 68.5, "beetle ×12", bs[8].pt((8, -12, 4)))
    return pic


# ---------------------------------------------------------------- page 2: the grown-up
def adult_fit():
    sc = C.Scene(P)
    for k, x in (("round", -52), ("pointed", 50)):
        sc.put(k + "_boat", at=(x, 0, 0))
        for u, v in SEATS[k]:
            sc.put("beetle", at=(x + u, v, FLOOR[k]))
    pic = C.Picture("adult-fit", "From above: three beetles lie flat side by side in the round boat, two in the pointed boat.", size=(82, 32), page=2, kind="inset",
                    state=BOATS + ["beetle"], shows_answer=False, hides="the first layer only")
    pic.scene(sc, (90, 0))
    return pic


def adult_setup():
    sc = C.Scene(P)
    bowl(sc, True)
    water(sc, "bowl", [])
    pic = C.Picture("adult-setup", "The bowl stands on a towel. It is at least 25 cm across inside and the water is about 5 cm deep.", size=(82, 37), page=2, kind="inset",
                    state=[], shows_answer=False, hides="no boats")
    fr = pic.scene(sc, (9, 0), region=(-200, -34, 200, 152))
    a, b = fr.w((-147, 0, BOWL_H)), fr.w((147, 0, BOWL_H))
    pic.add(C.dim(a[0], 5.0, b[0], 5.0, "at least 25 cm"))
    p, q = fr.w((-40, -118, 3)), fr.w((-40, -135, LEVEL))
    pic.add(upright(p[0], p[1], q[1]), C.label(p[0] + 2.5, (p[1] + q[1]) / 2 + 1.4, "about 5 cm", anchor="start"))
    return pic


# ---------------------------------------------------------------- page 3: the steps
def step1():
    sc = C.Scene(P)
    bowl(sc, True)
    water(sc, "bowl", [])
    j = sc.put("jug", at=(150, 20, 160), tilt=[("y", -68)])
    pic = C.Picture("step-1", "Step 1: the bowl stands on a towel. A grown-up's hand pours tap water from a jug. The water is about 5 cm deep.", size=S, page=3, kind="build", step=1,
                    state=[], new=[], no_new_parts_reason="only water and a bowl", shows_answer=False, hides="no boats yet")
    fr = pic.scene(sc, (20, -10), region=(-205, -72, 230, 233))
    x, y = fr.w(j.pt((-45, 0, 120)))
    u, v = fr.w((25, 20, LEVEL))
    pic.add(stream(x + 0.4, y, u, v))
    pic.arrow(fr, (x + 4.6, y + 1.5), (u + 4.6, v - 1.0), "bowl (water pours in)", tip=(u + 4.6, v - 1.0))
    hx, hy = fr.w(j.pt((30, -20, 50)))
    pic.add(C.hand(hx, hy, 0.85, 20, "flat", cuff=C.GROWN))
    p, q = fr.w((-60, -108, 3)), fr.w((-60, -124, LEVEL))
    pic.add(upright(p[0], p[1], q[1]), C.label(p[0] + 1.6, (p[1] + q[1]) / 2 + 1.4, "about 5 cm", anchor="start"))
    return pic


def step2():
    sc = C.Scene(P)
    a, _ = boat(sc, "pointed", at=(-34, -10))
    b, _ = boat(sc, "round", at=(46, 40))
    bowl(sc)
    water(sc, "both", [a, b])
    pic = C.Picture("step-2", "Step 2: both empty boats float in the bowl. Most of each wall is above the water.", size=S, page=3, kind="build", step=2,
                    state=BOATS, new=[("pointed_boat", 1), ("round_boat", 1)], shows_answer=False, hides="both boats are empty")
    fr = pic.scene(sc, VIEW, crop=((4, 14, LEVEL + 34), 98))
    for b, n in ((a, "pointed_boat"), (b, "round_boat")):
        x, y = fr.w(b.pt((0, 0, FLOOR[n.split("_")[0]])))
        pic.arrow(fr, (x, y - 8.5), b.feat("floor"), n + ".floor (set down on the water)")
    return pic


def top_view(pic, kind, n, centre, r, half):
    """a round close-up from above: how the beetles of one layer lie"""
    z = C.Scene(P)
    z.put(kind + "_boat")
    for i in range(n):
        z.put("beetle", at=(*SEATS[kind][i], FLOOR[kind]))
    return pic.zoom(None, (0, 0, 0), half, centre, r, sc=z, view=(90, 0), ring=False, lw=0.38)


def load(name, kind, n, alt, crop, lift=34, **k):
    """n beetles aboard, the next one comes down to its place"""
    sc = C.Scene(P)
    b, _ = boat(sc, kind, n)
    bowl(sc)
    water(sc, name, [b])
    t = place(kind, b, n)
    q = sc.put("beetle", at=(t[0], t[1], t[2] - BT + lift))
    pic = C.Picture(name, alt, size=S, page=3, kind="try", state=[kind + "_boat", "beetle"], shows_answer=False, **k)
    fr = pic.scene(sc, VIEW, crop=crop)
    return pic, fr, b, q, t


def step3():
    pic, fr, b, q, t = load("step-3", "pointed", 1, "Step 3: one beetle lies in the left half of the pointed boat. A child's hand lowers a second one into the right half. The round close-up shows both from above, side by side.",
                            ((-12, 0, LEVEL + 22), 75), step=3, new=[("beetle", 2)], hides="the first layer only")
    pic.arrow(fr, q.pt((0, -16, 0)), (t[0], t[1] - 10, t[2]), "pointed_boat.seat_2")
    x, y = fr.w(q.pt((14, 0, 2)))
    pic.add(C.hand(x, y, 0.95, 24, "pinch"))
    top_view(pic, "pointed", 2, (11, 18), 9.5, 54)
    return pic


def step4():
    pic, fr, b, q, t = load("step-4", "pointed", 3, "Step 4: a second layer goes on top of the first. A child's hand lowers a beetle. The round close-up, from the side, shows the rim of the boat just above the water.",
                            ((-12, 0, LEVEL + 22), 75), step=4, new=[], no_new_parts_reason="the label says more beetles: the number is for the child to find", hides="four beetles, not a full boat")
    pic.arrow(fr, q.pt((0, -16, 0)), (t[0], t[1] - 10, t[2]), "beetle.top, second layer, right")
    x, y = fr.w(q.pt((14, 0, 2)))
    pic.add(C.hand(x, y, 0.95, 24, "pinch"))
    z = C.Scene(P)
    zb, _ = boat(z, "pointed", 3)
    water(z, "side3", [zb], size=(300, 120, 40))
    tip = zb.pt((-51.6, 0, RIM))
    zf = pic.zoom(None, (tip[0] + 7, 0, LEVEL), 13, (11, 18), 9.5, sc=z, view=(0, 0), ring=False)
    zx, zy = zf.w((tip[0] + 6, 0, tip[2] - 0.3))
    pic.add(C.leader(12, 12.2, zx, zy), C.boxed(12, 12.2, "rim"), C.boxed(16.8, 4.6, "more beetles"))
    return pic


def step5():
    sc = C.Scene(P)
    b, bs = boat(sc, "pointed", 7, deg=4.0, deep=11.5)
    bowl(sc)
    water(sc, "sink", [], flood=[b] + bs)
    pic = C.Picture("step-5", "Step 5: the pointed boat leans to the left, where the last beetle lies, and its left end is under water. Water runs in over the rim. A question mark covers the beetles.", size=S, page=3, kind="try", step=5,
                    state=["pointed_boat", "beetle"], new=[], no_new_parts_reason="the last beetle is aboard; no new part", shows_answer=False, hides="the pile of beetles is covered by a question mark")
    fr = pic.scene(sc, VIEW, crop=((-18, 0, LEVEL + 8), 74))
    pic.arrow(fr, (-82, -20, LEVEL), (-45, 0, LEVEL), "pointed_boat.tip_left (water runs in)", bend=-2.0)
    x, y = fr.w((4, 0, LEVEL + 10))
    pic.add(C.boxed(x, y, "?", size=11))
    return pic


def step6():
    sc = C.Scene(P)
    bowl(sc)
    water(sc, "bowl", [])
    b = sc.put("pointed_boat", at=(10, 0, LEVEL + 50), tilt=[("x", 105)])
    pic = C.Picture("step-6", "Step 6: a child's hand holds the empty pointed boat over the bowl and tips it. The water runs back into the bowl. The round close-up shows the boat and two of its beetles drying on a towel.", size=S, page=3, kind="try", step=6,
                    state=["pointed_boat", "beetle"], new=[], no_new_parts_reason="the boat is emptied", shows_answer=False, hides="no full count: two beetles stand for all")
    fr = pic.scene(sc, VIEW, crop=((6, 0, LEVEL + 24), 78))
    for dx in (-22, 0, 22):
        x, y = fr.w(b.pt((dx, -18.5, 12)))
        u, v = fr.w((10 + dx, -28, LEVEL))
        pic.add(stream(x, y, u, v, 1.3))
    x, y = fr.w(b.pt((48, 0, 8)))
    pic.add(C.hand(x - 1, y, 0.95, 8, "pinch"))
    z = C.Scene(P)
    z.put("towel", at=(0, 0, -4))
    z.put("pointed_boat", at=(0, 24, 0))
    for dx in (-19, 19):
        z.put("beetle", at=(dx, -20, 0))
    zf = pic.zoom(None, (0, 2, 0), 57, (11.3, 28.6), 10, sc=z, view=(50, 0), ring=False)
    pic.frames.append(zf)
    return pic


def step7():
    pic, fr, b, q, t = load("step-7", "round", 2, "Step 7: two beetles lie in the round boat. A child's hand lowers a third one beside them. The round close-up shows all three from above, side by side.",
                            ((-14, 0, LEVEL + 26), 76), step=7, new=[("beetle", 3)], hides="the first layer only")
    pic.arrow(fr, q.pt((0, -16, 0)), (t[0], t[1] - 6, t[2]), "round_boat.seat_3")
    x, y = fr.w(q.pt((14, 0, 2)))
    pic.add(C.hand(x, y, 0.95, 24, "pinch"))
    top_view(pic, "round", 3, (11, 18), 9.2, 39)
    return pic


def guess(letter):
    names = {"a": "Guess A: the pointed boat, from the front.", "b": "Guess B: the round boat, from the front.", "c": "Guess C: both boats with an equals sign between them."}
    st = {"a": ["pointed_boat"], "b": ["round_boat"], "c": ["pointed_boat", "round_boat"]}[letter]
    sc = C.Scene(P)
    if letter == "c":
        sc.put("pointed_boat", at=(-58, 0, 0))
        sc.put("round_boat", at=(72, 0, 0))
    else:
        sc.put(st[0])
    pic = C.Picture("guess-" + letter, names[letter], size=(57, 20), page=3, kind="guess", state=st, shows_answer=False, hides="three guesses, drawn alike; no beetles")
    k = 0.235
    fr = pic.scene(sc, (50, 0), region=(-28.5 / k, 4 - 10 / k, 28.5 / k, 4 + 10 / k), box=(0, 0, 57, 20))
    if letter == "c":
        x, y = fr.w((14.4, 0, 0))
        pic.add(C.text(x, y + 2.8, "=", 8))
    return pic


# ---------------------------------------------------------------- page 4
def science():
    sc = C.Scene(P)
    a, sa = boat(sc, "pointed", 6, at=(-44, 0))
    b, sb = boat(sc, "round", 9, at=(56, 0))
    water(sc, "science", [a, b], size=(260, 300, 40))
    pic = C.Picture("science", "Both boats float with their full load. The water stands just under the rim of each boat. The pointed boat carries about 6 beetles, the wider round boat about 9.",
                    size=(66, 33), page=4, kind="science", state=BOATS + ["beetle"], shows_answer=True)
    fr = pic.scene(sc, (42, 0), crop=((-3, 0, LEVEL + 18.5), 102))
    for bt, load6, t in ((a, sa, "about 6"), (b, sb, "about 9")):
        xs = [fr.w((q.at[0] + dx, q.at[1], q.at[2] + BT))[0] for q in load6 for dx in (-16, 16)]
        top = min(fr.w((q.at[0], q.at[1] + 16, q.at[2] + BT))[1] for q in load6) - 1.6
        x0, x1 = min(xs), max(xs)
        d = f"M{x0:.2f},{top:.2f}v-2.2H{x1:.2f}v2.2M{(x0 + x1) / 2:.2f},{top - 2.2:.2f}v-3"
        pic.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.7"/><path d="{d}" fill="none" stroke="{C.INK}" stroke-width="0.6"/>',
                C.boxed((x0 + x1) / 2, top - 7.4, t))
    return pic


def scale():
    sc = C.Scene(P)
    sc.put("towel", at=(0, 0, -4))
    sc.put("scale")
    sc.put("display", at=(0, -64, 18))
    b = sc.put("round_boat", at=(0, 20, 18))

    def fill():
        from build123d import Pos, extrude
        return Pos(0, 20, 18 + 1.25) * extrude(M.inside("round"), 8.5)
    sc.water(fill, name="fill")
    s = sc.put("spoon", at=(8, 20, 62), rz=20)
    pic = C.Picture("scale", "The round boat stands on a kitchen scale on a dry towel. A child's hand fills it with water from a small spoon.", size=(46, 46), page=4, kind="try",
                    state=["round_boat"], shows_answer=True)
    fr = pic.scene(sc, (36, -14), crop=((26, 0, 34), 108))
    x, y = fr.w((0, -64, 18.6))
    pic.add(C.text(x, y + 0.8, "? g", 4.4))
    p, q = fr.w(s.pt((-14, 0, 4))), fr.w((-14, 12, 28))
    pic.add(stream(p[0] + 0.6, p[1] + 1, p[0] - 0.6, q[1], 1.1))
    x, y = fr.w(s.pt((92, 0, 8)))
    pic.add(C.hand(x - 1, y, 0.95, 10, "pinch"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-setup": adult_setup, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4,
        "step-5": step5, "step-6": step6, "step-7": step7, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
        "science": science, "scale": scale}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
