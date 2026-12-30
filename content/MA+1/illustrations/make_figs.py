#!/usr/bin/env python3
"""The pictures of the card MA+1 "How Many Pointy Cups Fill the Box?", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MA+1/illustrations/make_figs.py [name ...]
A cup is in its print position in the CAD (mouth down). In use it is turned over: tilt ("x", 180). It sits in its stand at the height
the CAD's own seat_height() gives. Salt levels are the model's (features.json). No picture before page 6 shows the salt after the
second or the last cup, or three cups beside one box. Tray, bowl, spoon, card, pencil, jar and scale are plain solids to scale.
"""
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (40, -22)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MA+1")
M = P.cad("experiments/MA+1/cad/ma_plus_1.py")
O = json.load(open(os.path.join(ROOT, "experiments", "MA+1", "cad", "oracle.json"), encoding="utf-8"))
N = P.num("nums", lambda: dict(h=M.HEIGHT, floor=M.FLOOR, depth=M.DEPTH, mouth=M.MOUTH, wall=M.BOX_WALL, rim=M.CUP_OUT / 2 + M.LEDGE,
                               seat={"pyramid": M.seat_height("square"), "cone": M.seat_height("round")}, ledge=M.LEDGE_T))
H, FL, DEPTH, MOUTH = N["h"], N["floor"], N["depth"], N["mouth"]
THIRD = DEPTH / 3
KIND = {"pyramid": "square", "cone": "round"}
SKIN_B = "#a8704a"                        # a second child: the hands on the card have more than one skin tone
SALT, TRAY, WOOD, BOWL, STEEL, CARDCOL = "#fbfaf3", "#c3ccd6", "#e6cfa6", "#8fb8c9", "#cfd6dd", "#b9a6d3"

P.add("square_box", lambda: M.box("square"), C.SKY, label="square box")
P.add("round_box", lambda: M.box("round"), C.LEAF, label="round box")
P.add("pyramid", lambda: M.cup("square"), C.CORAL, label="pyramid")
P.add("cone", lambda: M.cup("round"), C.SUN, label="cone")


# ---------------------------------------------------------------- household things and salt
def _tray():
    from build123d import Pos
    return C.block(380, 260, 18) - Pos(0, 0, 2.5) * C.block(368, 248, 18)


def _spoon():
    """a dessert spoon, 180 mm long; its bowl 46 x 33 mm in the middle of the frame, handle along +x"""
    from build123d import Pos, scale
    b = C.turned([(0, 0), (9, 1.4), (14.5, 5), (16.5, 9), (15.2, 9), (13.2, 6), (8.4, 2.7), (0, 1.4)])
    return scale(b, by=(1.4, 1, 1)) + Pos(88, 0, 7.2) * C.block(134, 7, 1.8)


P.add("tray", _tray, TRAY, id=None)
P.add("bowl", lambda: C.cup(124, 56, 3, d_bottom=84), BOWL, id=None)
P.add("bowl_salt", lambda: C.turned([(0, 3.2), (39.5, 3.2), (51, 32), (28, 40), (0, 44)]), SALT, id=None)
P.add("spoon", _spoon, STEEL, id=None)
P.add("card", lambda: C.block(100, 1.0, 46), CARDCOL, id=None)
P.add("pencil", lambda: C.turned([(0, 0), (0.6, 2), (3.5, 14), (3.5, 150), (0, 150)]), C.SUN, id=None)
P.add("scale", lambda: C.block(150, 170, 18), C.GREY, id=None)
P.add("display", lambda: C.block(70, 42, 0.6), "#ffffff", id=None)
P.add("jar", lambda: C.cup(76, 104, 2.4), C.GLASS, id=None)
P.add("jar_salt", lambda: C.cylinder(70, 62), SALT, id=None)
P.add("lid", lambda: C.cylinder(80, 13), C.PLUM, id=None)
P.add("plate", lambda: C.block(220, 220, 4), "#dfe4ea", id=None)


def salt_cup(name, hill=0.0):
    """the salt in a full cup, in the cup's own frame (mouth at z = 0, so a hill has negative z)"""
    def make():
        from build123d import Circle, Pos, Rectangle, Rot, loft
        k = 0.997
        end = Pos(0, 0, DEPTH * 0.98)
        m, e = (Rectangle(MOUTH * k, MOUTH * k), Rectangle(1, 1)) if name == "pyramid" else (Circle(MOUTH / 2 * k), Circle(0.5))
        s = loft([m, end * e])
        if hill:
            r = MOUTH / 2 * 0.985
            s = s + Rot(180, 0, 0) * C.turned([(0, -1), (r, -1), (r, 0), (r * 0.62, hill * 0.52), (r * 0.25, hill * 0.92), (0, hill)])
        return s
    return P.add(f"salt_{name}_{hill:g}", make, SALT, id=None)


def salt_box(name, z0, z1, hill=0.0):
    """salt in a box from height z0 to z1 above its inside floor"""
    def make():
        from build123d import Pos
        w = MOUTH - 0.1
        b = C.block(w, w, z1 - z0) if name == "square_box" else C.cylinder(w, z1 - z0)
        if hill:
            b = b + Pos(0, 0, z1 - z0) * C.turned([(0, -1), (23, -1), (23, 0), (13, hill * 0.5), (5, hill * 0.93), (0, hill)])
        return Pos(0, 0, FL + z0) * b
    return P.add(f"salt_{name}_{z0:.1f}_{z1:.1f}_{hill:g}", make, SALT, id=None)


# ---------------------------------------------------------------- poses
def seated(sc, cup, stand, at=(0, 0), salt=None, z=0.0, lift=0.0):
    """a cup, tip down, in its stand; salt: None, or the height of its hill (0 = flat). Returns (cup, stand)"""
    b = sc.put(stand, at=(*at, z)) if stand else None
    p = (*at, z + H + N["seat"][cup] + lift)
    c = sc.put(cup, at=p, tilt=[("x", 180)])
    if salt is not None:
        sc.put(salt_cup(cup, salt), at=p, tilt=[("x", 180)])
    return c, b


def pouring(sc, cup, corner, deg=-74):
    """a full cup, turned so that one corner of its rim (or any place of a round rim) is at the world point `corner` and points down to -x"""
    t = dict(rz=45 if cup == "pyramid" else 0, tilt=[("x", 180), ("y", deg)])
    r = 41.0 if cup == "pyramid" else N["rim"]
    it = sc.put(cup, **t)
    it.at = C.np.array(corner, float) - it.R @ C.np.array([-r, 0, 0]) if cup == "cone" else C.np.array(corner, float) - it.R @ C.np.array([-r / math.sqrt(2), r / math.sqrt(2), 0])
    if (it.pt((0, 0, H))[2]) < corner[2]:
        raise ValueError("the tip should be up")
    sc.put(salt_cup(cup), at=tuple(it.at), **t)
    return it


def stream(x0, y0, x1, y1, w=2.6, seed=3):
    """falling salt, flat on the picture: a pale ribbon with grains"""
    d = f"M{x0:.2f},{y0:.2f}Q{x1:.2f},{y0 + 1:.2f} {x1:.2f},{y1:.2f}"
    o = (f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="{w + 0.7}" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="{SALT}" stroke-width="{w}" stroke-linecap="round"/>')
    rnd = random.Random(seed)
    for i in range(int(abs(y1 - y0) * 1.6)):
        t = rnd.uniform(0.12, 0.98)
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * x1 + t * t * x1 + rnd.uniform(-0.38, 0.38) * w
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * (y0 + 1) + t * t * y1
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.17" fill="#8a8f98"/>'
    return o


def grains(fr, name, pts, r=0.17):
    """a few grains on a flat salt surface, only where they can be seen"""
    return "".join('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#8a8f98"/>' % (*fr.w(p), r) for p in pts if fr.shows(p))


def flat_pts(cx, cy, z, kind, n=46, seed=5, k=0.93):
    rnd, out = random.Random(seed), []
    while len(out) < n:
        x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
        if kind == "square" or math.hypot(x, y) < 1:
            out.append((cx + x * MOUTH / 2 * k, cy + y * MOUTH / 2 * k, z))
    return out


def dash(a, b, w=0.5, col=C.INK):
    d = f"M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}"
    return f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 0.8}"/><path d="{d}" stroke="{col}" stroke-width="{w}" stroke-dasharray="1.8 1.2"/>'


def bowl(sc, at, spoon=False):
    sc.put("bowl", at=(*at, 2.5))
    sc.put("bowl_salt", at=(*at, 2.5))
    if spoon:
        sc.put("spoon", at=(at[0] + 12, at[1] + 4, 52), rz=28, tilt=[("x", 0), ("y", -14)])


def tray(sc, at=(0, 0)):
    return sc.put("tray", at=(*at, -2.5))


S2 = (88, 52)                             # a step picture, two to a row
S5 = (88, 42)
S3 = (57, 39)                             # three to a row


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    tray(sc, (60, 10))
    b = sc.put("square_box", at=(0, 0, 0))
    r = sc.put("round_box", at=(82, -38, 0))
    k = sc.put("cone", at=(160, -30, 0))
    bowl(sc, (132, 66))
    c = pouring(sc, "pyramid", (8, 0, 74))
    pic = C.Picture("hero", "On a baking tray stand an open blue square box, an open green round box, a yellow cone, tip up, and a bowl of salt with a spoon. A child's hand holds a red pyramid by its rim and pours salt from it over one corner into the square box.",
                    size=(182, 86), page=1, kind="cover", state=["square_box", "round_box", "pyramid", "cone"], shows_answer=False, hides="one cup only; the salt level in the box is out of sight")
    fr = pic.scene(sc, (32, -14), crop=((72, 0, 61), 188))
    a, e = fr.w((7, 0, 73)), fr.w((-4, 0, H - 6))
    pic.add(clip_stream(fr, a, e))
    hold_pour(pic, fr, c, 1.45)
    return pic


def clip_stream(fr, a, e, w=None, at=(0, 0, 0)):
    """a stream into the square box at `at`: in front of its back edges, behind its two front edges"""
    l, m, r = [fr.w((at[0] + x, at[1] + y, at[2] + H)) for x, y in ((-25, 25), (-25, -25), (25, -25))]
    up = f"M-50,-50H400V{r[1]:.2f}H{r[0]:.2f}L{m[0]:.2f},{m[1]:.2f}L{l[0]:.2f},{l[1]:.2f}H-50Z"
    return C._clipped(stream(*a, *e, w=w or 6 * fr.s), f'<path d="{up}"/>')


def hold_pour(pic, fr, c, s, cuff=C.CHILD, skin=None):
    """the hand on the rim, at the corner that is up"""
    x, y = fr.w(c.pt((26, -26, 1)))
    pic.add(C.hand(x + 0.6 * s, y + 1.2 * s, s, 38, "pinch", cuff=cuff, skin=skin))


def parts():
    sc = C.Scene(P)
    a = sc.put("square_box", at=(-42, 66, 0))
    b = sc.put("pyramid", at=(42, 66, 0))
    c = sc.put("round_box", at=(-42, -62, 0))
    d = sc.put("cone", at=(42, -62, 0))
    pic = C.Picture("parts", "The four printed parts: square box, pyramid, round box and cone. The boxes stand open side up, the pyramid and the cone tip up.", size=(98, 82), page=1, kind="bom",
                    state=["square_box", "pyramid", "round_box", "cone"], shows_answer=False)
    fr = pic.scene(sc, (32, -12), room=(9.5, 1, 9.5, 1))
    pic.pointer(fr, 25, 6.5, "square box", a.pt((-10, 25.6, H)))
    pic.pointer(fr, 73, 6.5, "pyramid", b.pt((0, 0, H)))
    pic.pointer(fr, 25, 75.5, "round box", c.pt((0, -26.2, 8)))
    pic.pointer(fr, 73, 75.5, "cone", d.pt((-4, -23, 8)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_plate():
    sc = C.Scene(P)
    sc.put("plate", at=(0, 0, -4))
    for n, x, y in (("square_box", -38, 36), ("pyramid", 38, 36), ("round_box", -38, -38), ("cone", 38, -38)):
        sc.put(n, at=(x, y, 0))
    pic = C.Picture("adult-plate", "The four parts on the printer's plate: both boxes open side up, the pyramid and the cone tip up.", size=(80, 52), page=2, kind="inset",
                    state=["square_box", "round_box", "pyramid", "cone"], shows_answer=False, hides="empty parts")
    pic.scene(sc, (38, -14), crop=((0, 0, 14), 126))
    return pic


def adult_fit():
    sc = C.Scene(P)
    a, s = seated(sc, "pyramid", "round_box", (-46, 0))
    b, t = seated(sc, "cone", "square_box", (46, 0))
    pic = C.Picture("adult-fit", "The pyramid sits tip down in the round box and stands high. The cone sits tip down in the square box, its rim just above the box. Both rims are level.", size=(80, 54), page=2, kind="inset",
                    state=["square_box", "round_box", "pyramid", "cone"], shows_answer=False, hides="empty cups")
    fr = pic.scene(sc, (20, -14), room=(1, 4, 8, 4))
    for x, s_ in ((-46, "round box"), (46, "square box")):
        pic.add(C.text(fr.w((x, 0, 0))[0], 51, s_))
    return pic


def adult_trial():
    sc = C.Scene(P)
    for x, h in ((-48, 14.0), (48, 0.0)):
        seated(sc, "pyramid", "round_box", (x, 0), salt=h)
    pic = C.Picture("adult-trial", "Left, crossed out: a pyramid with a hill of salt on top. Right, ticked: a pyramid filled flat to its rim.", size=(80, 56), page=2, kind="inset",
                    state=["pyramid", "round_box"], shows_answer=False, hides="one cup only")
    fr = pic.scene(sc, (24, 0), room=(1, 4, 8, 4))
    l, r = fr.w((-48, 0, 0))[0], fr.w((48, 0, 0))[0]
    z = H + N["seat"]["pyramid"]
    pic.add(grains(fr, "s", flat_pts(48, 0, z, "square")))
    pic.add(C.text(l + 3, 52.6, "a hill: too much"), C.text(r + 3, 52.6, "flat: right"))
    pic.add(C.cross(l + 3 - C.tw("a hill: too much") / 2 - 3.6, 51.2, 5), C.tick(r + 3 - C.tw("flat: right") / 2 - 3.6, 51, 5))
    return pic


def adult_table():
    sc = C.Scene(P)
    tray(sc)
    a, s = sc.put("square_box", at=(-135, -78, 0), rz=28), sc.put("round_box", at=(-55, -78, 0))
    p, c = sc.put("pyramid", at=(30, -78, 0)), sc.put("cone", at=(118, -78, 0))
    bowl(sc, (-100, 42))
    sp = sc.put("spoon", at=(-2, 84, 0), rz=-4)
    k = sc.put("card", at=(80, 44, 0.6), tilt=[("x", 90)])
    pic = C.Picture("adult-table", "The baking tray from above at an angle: at the back the bowl with salt, the spoon and the card; in front the square box, the round box, the pyramid and the cone.", size=(80, 58), page=3, kind="inset",
                    state=["square_box", "round_box", "pyramid", "cone"], shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, (46, 0), room=(6.5, 0, 0, 0))
    pic.pointer(fr, 17, 5.2, "salt", (-100, 42, 46.6))
    pic.pointer(fr, 42, 5.2, "spoon", sp.pt((40, 0, 9)))
    pic.pointer(fr, 65, 5.2, "card", (105, 26, 1.2))
    return pic


def adult_jar():
    sc = C.Scene(P)
    sc.put("jar_salt", at=(0, 0, 2.5))
    sc.put("jar", see=True)
    sc.put("lid", at=(0, 0, 104))
    pic = C.Picture("adult-jar", "A jar of salt with its lid on. Its label says: Experiment salt, not for eating.", size=(80, 40), page=3, kind="inset", state=[], shows_answer=False, hides="no parts")
    fr = pic.scene(sc, (12, 0), box=(4, 2, 30, 36))
    x, y = fr.w((0, -38, 46))
    for i, t in enumerate(("Experiment salt,", "not for eating")):
        pic.add(C.text(57, 17.5 + 5.4 * i, t))
    pic.add(f'<rect x="38.5" y="11.6" width="37" height="14.6" rx="1.2" fill="none" stroke="{C.INK}" stroke-width="0.5"/>', C.leader(38.5, 19, x + 4, y))
    return pic


# ---------------------------------------------------------------- page 4: get the first cup ready
def step1():
    sc = C.Scene(P)
    b, p = sc.put("square_box", at=(-30, 0, 0)), sc.put("pyramid", at=(31, 0, 0))
    pic = C.Picture("step-1", "Step 1, two views. Side by side: the square box and the pyramid, tip up, are equally tall. From above, looking into both: their open sides are equally wide.", size=S2, page=4, kind="build", step=1,
                    state=["square_box", "pyramid"], new=[("square_box", 1), ("pyramid", 1)], shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, (0, 0), box=(2.5, 10, 39.5, 32))
    yt = fr.w((0, 0, H))[1]
    pic.add(dash((2.5, yt), (41.5, yt)), C.text(22, 48.5, "same height"))
    pic.arrow(fr, (41, 41), (26, 41), "pyramid (stand it beside the box)")
    s2 = C.Scene(P)
    s2.put("square_box", at=(-30, 0, 0))
    s2.put(P.add("inside", lambda: C.block(MOUTH - 0.4, MOUTH - 0.4, 0.2), "#1f4f80", id=None), at=(-30, 0, FL))
    s2.put("pyramid", at=(31, 0, H), tilt=[("x", 180)])
    f2 = pic.scene(s2, (90, 0), box=(46, 10, 39.5, 32))
    for y in (-25, 25):
        a, e = f2.w((-58, y, H)), f2.w((60, y, H))
        pic.add(dash((a[0] + 1.2, a[1]), (e[0] - 1.2, e[1])))
    pic.add(C.text(65.5, 48.5, "same width"), f'<path d="M44,11V50" stroke="{C.INK}" stroke-width="0.35"/>')
    return pic


def step2():
    sc = C.Scene(P)
    tray(sc, (0, 0))
    c, b = seated(sc, "pyramid", "round_box", (0, 0), lift=52)
    pic = C.Picture("step-2", "Step 2: a child's hand lowers the pyramid, tip down, into the open round box on the tray.", size=S2, page=4, kind="build", step=2,
                    state=["pyramid", "round_box"], new=[("round_box", 1)], shows_answer=False, hides="empty cup")
    fr = pic.scene(sc, VIEW, crop=((26, 0, 68), 112))
    x, y = fr.w(c.pt((N["rim"], 0, 1)))
    pic.add(C.hand(x - 0.6, y, 1.35, 20, "pinch"))
    pic.arrow(fr, (-44, 0, H + 48), (-22, -4, H), "round_box.rim (tip goes in)", bend=0)
    z = C.Scene(P)
    seated(z, "pyramid", "round_box")
    pic.zoom(None, (0, 0, 36), 44, (71, 35), 14.5, sc=z, view=(16, -22), ring=False)
    return pic


def step3():
    sc = C.Scene(P)
    tray(sc, (30, 0))
    c, b = seated(sc, "pyramid", "round_box", (0, 0), salt=13.0)
    top = H + N["seat"]["pyramid"]
    bowl(sc, (128, 44))
    s = sc.put("spoon", at=(6, 2, top + 34), rz=8, tilt=[("y", -6)])
    sc.put(P.add("spoon_salt", lambda: C.turned([(0, 3), (13, 6), (10, 11), (4, 14), (0, 14.5)]), SALT, id=None), at=s.pt((0, 0, 1.5)))
    pic = C.Picture("step-3", "Step 3: the pyramid stands tip down in the round box. One hand holds its rim. The other hand brings a spoon of salt. The salt stands in a hill above the rim.", size=S2, page=4, kind="build", step=3,
                    state=["pyramid", "round_box"], new=[], no_new_parts_reason="only salt is added", shows_answer=False, hides="one cup only")
    fr = pic.scene(sc, VIEW, crop=((28, 0, 82), 114))
    x, y = fr.w((-N["rim"] + 1, -6, top))
    pic.add(C.hand(x, y, 1.35, 180, "pinch", skin=SKIN_B))
    x, y = fr.w(s.pt((92, 0, 8)))
    pic.add(C.hand(x, y, 1.35, 14, "pinch", skin=SKIN_B))
    a = fr.w((10, -6, top + 11))
    pic.arrow(fr, (a[0], a[1] - 10), (10, -6, top + 11), "salt in the pyramid", bend=0)
    pic.pointer(fr, 13.5, 14, "hill", (-14, -2, top + 7.5))
    return pic


def step4():
    sc = C.Scene(P)
    tray(sc, (30, 0))
    c, b = seated(sc, "pyramid", "round_box", (0, 0), salt=0.0)
    top = H + N["seat"]["pyramid"]
    k = sc.put("card", at=(8, 0, top + 0.4), rz=90, tilt=[("y", 14)])
    ridge = P.add("ridge", lambda: C.turned([(0, 0), (7, 0), (4, 4.4), (0, 6)]), SALT, id=None)
    for y in (-19, -10, 0, 10, 19):
        sc.put(ridge, at=(15.5, y, top))
    pic = C.Picture("step-4", "Step 4: one hand holds the rim of the pyramid. The other hand pushes a stiff card, standing on its long side, across the rim. Behind the card the salt is flat, in front of it the card pushes the hill off.", size=S2, page=4, kind="build", step=4,
                    state=["pyramid", "round_box"], new=[], no_new_parts_reason="the salt is scraped flat", shows_answer=False, hides="one cup only")
    fr = pic.scene(sc, VIEW, crop=((26, 0, 72), 110))
    x, y = fr.w((-N["rim"] + 1, -6, top))
    pic.add(grains(fr, "s", [q for q in flat_pts(0, 0, top, "square") if q[0] < 4]))
    pic.add(C.hand(x, y, 1.35, 180, "pinch", skin=SKIN_B))
    x, y = fr.w(k.pt((0, 0, 44)))
    pic.add(C.hand(x, y + 1, 1.35, 60, "pinch", skin=SKIN_B))
    pic.arrow(fr, (22, -50, top + 5), (62, -50, top + 5), "the way of the card")
    pic.pointer(fr, 14, 9, "card", k.pt((36, 0.6, 26)))
    return pic


# ---------------------------------------------------------------- page 5
def guess(letter):
    n = {"a": 2, "b": 3, "c": 4}[letter]
    sc = C.Scene(P)
    for i in range(n):
        sc.put("pyramid", at=(66 * (i - (n - 1) / 2), 0, H), tilt=[("x", 180)])
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: {n} pyramids, tip down.", size=(57, 17), page=5, kind="guess", state=["pyramid"], shows_answer=False, hides="three guesses, drawn alike; no box and no salt")
    k = 0.2
    pic.scene(sc, (34, 0), region=(-28.5 / k, 27 - 8.5 / k, 28.5 / k, 27 + 8.5 / k), box=(0, 0, 57, 17))
    return pic


def step5():
    sc = C.Scene(P)
    tray(sc, (0, 10))
    sc.put("square_box")
    r = sc.put("round_box", at=(-92, 30, 0))
    c = pouring(sc, "pyramid", (8, 0, 72))
    pic = C.Picture("step-5", "Step 5: a child's hand holds the pyramid by its rim, low over the square box, and tips it. The salt runs over one corner into the box. The empty round box stands beside it on the tray.", size=S5, page=5, kind="try", step=5,
                    state=["pyramid", "square_box", "round_box"], new=[], no_new_parts_reason="all three parts are known from steps 1 and 2", shows_answer=False, hides="the first cup only")
    fr = pic.scene(sc, VIEW, crop=((-4, 0, 80), 154))
    a, e = fr.w((7, 0, 71)), fr.w((-4, 0, H - 8))
    pic.add(clip_stream(fr, a, e))
    hold_pour(pic, fr, c, 1.05)
    x, y = fr.w((-13, 0, H))
    pic.arrow(fr, (x, y - 14), (-13, 0, H), "square_box.mouth")
    return pic


def step6():
    sc = C.Scene(P)
    tray(sc, (0, 10))
    sc.put("square_box")
    sc.put(salt_box("square_box", 0, THIRD), cut=False)
    sc.cut((0, -20, 0), (0, -1, 0))
    sc.items[0].cut = False
    s = sc.put("spoon", at=(-3, 2, FL + THIRD + 0.4), tilt=[("y", -50)], cut=False)
    pic = C.Picture("step-6", "Step 6: the square box, its front wall cut away so that you can see inside. The back of a spoon slides over the salt of the first cup. Beside it, a pencil makes one mark in the table of this page.", size=S5, page=5, kind="try", step=6,
                    state=["square_box"], new=[], no_new_parts_reason="the salt is smoothed", shows_answer=False, hides="the salt of the first cup only")
    fr = pic.scene(sc, (24, -22), crop=((-12, 0, 54), 100))
    x, y = fr.w(s.pt((72, 0, 8)))
    pic.add(C.hand(x, y, 1.15, 34, "pinch"))
    pic.arrow(fr, (-20, -21, FL + THIRD + 9), (12, -21, FL + THIRD + 9), "the salt")
    # the tally paper
    pic.add(f'<rect x="5" y="10" width="22" height="26" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>', C.text(16, 16, "table"),
            f'<path d="M11,20.5v9" stroke="{C.INK}" stroke-width="0.9" stroke-linecap="round"/>')
    pic.add('<g transform="translate(11,30) rotate(48)">' + pencil2d() + "</g>")
    return pic


def pencil2d(L=20):
    return (f'<path d="M0,0L-1.2,-3.6V-{L}H1.2V-3.6Z" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round"/>'
            f'<path d="M0,0L-1.2,-3.6H1.2Z" fill="{WOOD}" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round"/><path d="M0,0L-0.45,-1.4H0.45Z" fill="{C.INK}"/>')


def step7():
    """only the top edge of the box, cut open: the gap beside a pencil"""
    gap = 3.0
    sc = C.Scene(P)
    sc.put("square_box")
    sc.put(salt_box("square_box", 0, DEPTH - gap), cut=True)
    sc.put("pencil", at=(-11, 0, H + 3.6), tilt=[("y", 90)], cut=False)
    sc.cut((0, 0, 0), (0, -1, 0))
    pic = C.Picture("step-7", "Step 7: a close-up of the box's top edge, cut open. A pencil lies across the rim. The gap between the salt and the rim is thinner than the pencil: the box is full.", size=S3, page=5, kind="try", step=7,
                    state=["square_box"], new=[], no_new_parts_reason="the same box, close up", shows_answer=False, hides="only the top edge is drawn; no count and no number of cups")
    fr = pic.scene(sc, (0, 0), crop=((-8, 0, H - 1), 22))
    a, b = fr.w((-14, 0, H)), fr.w((-14, 0, H - gap))
    pic.add(gap_marks(fr, H, H - gap, -17), C.boxed(17.5, 33.4, "gap"), C.text(42, 32, "salt"), C.leader(17.5, 30.5, fr.w((-17, 0, 0))[0], fr.w((0, 0, H - gap / 2))[1]))
    pic.pointer(fr, 40, 7, "pencil", (2, -3.5, H + 4.4))
    pic.pointer(fr, 9.5, 7, "rim", (-25.6, 0, H - 0.6))
    return pic


def gap_marks(fr, z1, z0, x):
    X, a, b = fr.w((x, 0, 0))[0], fr.w((0, 0, z1))[1], fr.w((0, 0, z0))[1]
    return (dash((fr.w((-25, 0, 0))[0], a), (fr.w((14, 0, 0))[0], a), 0.35))


def step8():
    sc = C.Scene(P)
    tray(sc, (0, 0))
    bowl(sc, (0, 0))
    t = dict(tilt=[("y", -108), ("z", 50)])
    b = sc.put("square_box", **t)
    b.at = C.np.array((10, 2, 84)) - b.R @ C.np.array([-26.3, 0, H])
    sc.put(P.add("salt_tipped", lambda: C.block(15, MOUTH - 0.6, DEPTH - 1), SALT, id=None), at=tuple(b.pt((-17.3, 0, FL + 0.4))), **t)
    pic = C.Picture("step-8", "Step 8: a child's hand tips the square box over the bowl. You look into its open side: the salt runs out over the rim, back into the bowl.", size=S3, page=5, kind="try", step=8,
                    state=["square_box"], new=[], no_new_parts_reason="the box is emptied", shows_answer=False, hides="no count")
    fr = pic.scene(sc, VIEW, crop=((14, 0, 84), 118))
    a, e = fr.w((9, 1, 87)), fr.w((-4, -12, 44))
    pic.add(stream(*a, *e, w=3.4))
    x, y = fr.w(b.pt((26.3, -6, 20)))
    pic.add(C.hand(x, y + 0.6, 1.0, 25, "flat", skin=SKIN_B))
    pic.arrow(fr, (e[0] - 6, e[1] - 13), (e[0] - 6, e[1]), "bowl")
    return pic


def step9():
    sc = C.Scene(P)
    tray(sc, (0, 0))
    c, s = seated(sc, "cone", "square_box", (-46, 0), salt=0.0)
    r = sc.put("round_box", at=(48, 0, 0))
    pic = C.Picture("step-9", "Step 9: the cone, full of flat salt, stands tip down in the square box. A child's hand holds its rim. An arrow goes from the cone to the empty round box beside it.", size=S3, page=5, kind="try", step=9,
                    state=["cone", "square_box", "round_box"], new=[("cone", 1)], shows_answer=False, hides="one full cone; the round box is empty")
    fr = pic.scene(sc, VIEW, crop=((-14, 0, 38), 120))
    pic.add(grains(fr, "s", flat_pts(-46, 0, H + N["seat"]["cone"], "round", n=26), 0.14))
    x, y = fr.w((-46 - N["rim"] + 1, -4, H + N["seat"]["cone"]))
    pic.add(C.hand(x, y, 0.95, 180, "pinch", skin=SKIN_B))
    pic.arrow(fr, (-34, 0, H + 14), (44, 0, H - 4), "round_box.mouth", bend=5)
    return pic


# ---------------------------------------------------------------- page 6
def cut_box(sc, name, at, layers):
    sc.put(name, at=(*at, 0))
    for i in range(layers):
        sc.put(salt_box(name, THIRD * i + (0.15 if i else 0), THIRD * (i + 1)), at=(*at, 0))


def answer():
    pic = C.Picture("answer", "Three pyramids of salt fill the square box. Three cones of salt fill the round box. Both boxes are cut open and show three equal layers of salt.", size=(100, 48), page=6, kind="science",
                    state=["square_box", "round_box", "pyramid", "cone"], shows_answer=True)
    for row, (cup, box) in enumerate((("pyramid", "square_box"), ("cone", "round_box"))):
        sc = C.Scene(P)
        for i in range(3):
            p = (-140 + 64 * i, 0, H)
            sc.put(cup, at=p, tilt=[("x", 180)], cut=False)
            sc.put(salt_cup(cup), at=p, tilt=[("x", 180)], cut=False)
        cut_box(sc, box, (92, 0), 3)
        sc.cut((0, 0, 0), (0, -1, 0))
        fr = pic.scene(sc, (24, 0), box=(3, 1.5 + 23 * row, 94, 22))
        for i in range(3):
            pic.add(grains(fr, "s", flat_pts(-140 + 64 * i, 0, H, KIND[cup], n=22, seed=i), 0.14))
            pic.add(grains(fr, "s", [q for q in flat_pts(92, 0, FL + DEPTH, KIND[cup], n=22, seed=i) if q[1] > 1.5], 0.14))
            x, y = fr.w((92, 0, FL + THIRD * (i + 0.5)))
            pic.add(C.text(x, y + 1.4, str(i + 1), 3.9, weight=800))
        a, b = fr.w((22, 0, 24)), fr.w((58, 0, 24))
        pic.add(C.arrow(a[0], a[1], b[0], b[1], w=1.4, hs=4.4))
    return pic


def science():
    """box and pyramid cut open; a slice at the top and a slice halfway down, in both"""
    sc = C.Scene(P)
    zs = [(DEPTH - 3, DEPTH), (DEPTH / 2 - 1.5, DEPTH / 2 + 1.5)]
    col = "#7b61b3"
    sc.put("square_box", at=(-46, 0, 0), see=True)
    sc.put("pyramid", at=(40, 0, H), tilt=[("x", 180)], see=True)
    for i, (a, b) in enumerate(zs):
        sc.put(P.add(f"slab_box{i}", lambda a=a, b=b: C.block(MOUTH - 0.6, MOUTH - 0.6, b - a), SALT, id=None), at=(-46, 0, FL + a))
        w = MOUTH * (a + b) / 2 / DEPTH
        sc.put(P.add(f"slab_cup{i}", lambda w=w, a=a, b=b: C.block(w - 0.4, w - 0.4, b - a), SALT, id=None), at=(40, 0, FL + a))
    pic = C.Picture("science", "The square box and the pyramid with see-through walls. A thin slice of salt at the top is equally big in both. Halfway down, the slice in the box is as big as before; in the pyramid it is half as wide and half as deep.",
                    size=(66, 43), page=6, kind="science", state=["square_box", "pyramid"], shows_answer=True)
    fr = pic.scene(sc, (34, -14), room=(5.5, 0, 5.5, 0))
    x = fr.w((40, 0, 0))[0]
    pic.add(C.text(fr.w((-46, 0, 0))[0], 6.2, "box"), C.text(x, 6.2, "pyramid"))
    pic.pointer(fr, 47, 39.2, "half as wide", (40, -12.4, FL + DEPTH / 2))
    return pic


def scale():
    sc = C.Scene(P)
    sc.put("scale")
    sc.put("display", at=(0, -57, 18))
    b = sc.put("square_box", at=(0, 20, 18))
    pic = C.Picture("scale", "The empty square box stands on a kitchen scale. A child's hand pours a full pyramid of salt into it.", size=(56, 44), page=6, kind="try",
                    state=["square_box", "pyramid"], shows_answer=True)
    c = pouring(sc, "pyramid", (8, 20, 18 + 72))
    fr = pic.scene(sc, (36, -14), crop=((14, 0, 80), 146))
    x, y = fr.w((0, -57, 18.6))
    pic.add(f'<g transform="rotate(-8 {x:.2f} {y:.2f})">' + C.text(x, y + 1.1, "? g") + '</g>')
    a, e = fr.w((7, 20, 18 + 71)), fr.w((-4, 20, 18 + H - 6))
    pic.add(clip_stream(fr, a, e, at=(0, 20, 18)))
    hold_pour(pic, fr, c, 1.0, skin=SKIN_B)
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-plate": adult_plate, "adult-fit": adult_fit, "adult-trial": adult_trial, "adult-table": adult_table, "adult-jar": adult_jar,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
        "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "step-9": step9, "answer": answer, "science": science, "scale": scale}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
