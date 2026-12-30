#!/usr/bin/env python3
"""The pictures of the card CH+1 "The Goo That Fights Back", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/CH+1/illustrations/make_figs.py [name ...]
The pull disc is the CAD part; pot, tray, spoon and goo are simple solids to scale. The pot and the goo are drawn see-through, so
that the disc can be seen. The goo is as deep as cad/oracle.json expects. Before page 6 the pot never leaves the tray in a drawing
of a pull, except as a dashed guess with a "?"; no goo hangs from the disc.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (20, -14)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("CH+1")
M = P.cad("experiments/CH+1/cad/ch_plus_1.py")
O = json.load(open(os.path.join(ROOT, "experiments", "CH+1", "cad", "oracle.json"), encoding="utf-8"))
TUG = O["tug_mm"]
DISC = "pull_disc"
P.add(DISC, lambda: M.pull_disc(), C.CORAL, label="pull disc")
P.sub("knob", DISC, [((0, 0, 104), (0, 0, -1))], id=None, label="knob")

# ---- household things, to scale: a yoghurt pot 85 mm tall, 80 mm across the rim, 64 mm at the bottom; a dessert spoon; a tray with a rim
POT_H, POT_D, POT_B, WALL = 85.0, 80.0, 64.0, 1.2
GOO, GOO_TOP, GOO_LINE = "#f7dd92", "#fff3c9", "#a9853a"
WET = (C.WATER, C.WATER_TOP, C.WATER_LINE)
DEPTH = 30.0                              # goo in the pot (oracle: 18 to 46 mm)
TRAY_T, TABLE = 3.0, "#e4dcf0"
STEEL, POWDER = "#cfd6dd", "#ffffff"
P.add("pot", lambda: C.cup(POT_D, POT_H, WALL, d_bottom=POT_B), C.GLASS, id=None)


def _tray():
    from build123d import Pos
    return C.block(300, 200, 14) - Pos(0, 0, TRAY_T) * C.block(290, 190, 14)


P.add("tray", _tray, "#dfe4ea", id=None)
P.add("table", lambda: C.block(2400, 2400, 4), TABLE, id=None)
SX, SY, SZ = 25.0, 16.5, 10.0             # half length, half width and depth of the spoon's bowl


def _bowl(k):
    """the lower half of an egg shape, k mm smaller all round; its rim lies at z = 0"""
    from build123d import Pos, Sphere, scale
    return scale(Sphere(1), by=(SX - k, SY - k, SZ - k)) - Pos(0, 0, 0) * C.block(200, 200, 200)


def _spoon():
    from build123d import Cylinder, Pos, Rot
    h = Pos(72, 0, -1.6) * C.block(104, 7, 1.8) + Pos(124, 0, -1.6) * C.cylinder(13, 1.8)
    return (_bowl(0) - _bowl(1.2)) + Rot(0, -7, 0) * h - _bowl(1.2)


def _heap():
    from build123d import Sphere, scale
    return scale(Sphere(1), by=(SX - 1.3, SY - 1.3, SZ + 3))


P.add("spoon", _spoon, STEEL, id=None, ang=0.15)
P.add("level", lambda: _bowl(1.3), POWDER, id=None, ang=0.15)
P.add("heap", _heap, POWDER, id=None, ang=0.15)
P.add("dish", lambda: C.cup(120, 48, 3, d_bottom=70), C.LEAF, id=None)
P.add("starch", lambda: C.cup_water(120, 48, 38, 3, d_bottom=70), POWDER, id=None)
P.add("glass", lambda: C.cup(66, 90, 2, d_bottom=56), C.GLASS, id=None)
P.add("roll", lambda: C.cylinder(105, 210, hole=42), "#ffffff", id=None)


# ---------------------------------------------------------------- scenes
def goo_colours(on=True):
    C.WATER, C.WATER_TOP, C.WATER_LINE = (GOO, GOO_TOP, GOO_LINE) if on else WET


def fill(sc, depth, z0=0.0, at=(0, 0), name=None):
    """what is in the pot up to `depth` above its floor; at, z0: where the pot stands"""
    x, y = at

    def make():
        from build123d import Pos
        return Pos(x, y, z0) * C.cup_water(POT_D, POT_H, WALL + depth, WALL, d_bottom=POT_B)
    return sc.water(make, name=name or f"fill_{depth:g}_{x:g}_{y:g}_{z0:g}", layer=0)


def pot(sc, depth=DEPTH, lift=0.0, at=(0, 0), tray=True):
    """the pot on the tray, with goo or water in it"""
    if tray:
        sc.put("table", at=(0, 0, -4 - TRAY_T))
        sc.put("tray", at=(0, 0, -TRAY_T))
    p = sc.put("pot", at=(*at, lift), see=True)
    if depth:
        fill(sc, depth, lift, at)
    return p


def disc(sc, up=0.0, at=(0, 0)):
    return sc.put(DISC, at=(*at, WALL + up))


def spoon(sc, at, load=None, rz=0, tilt=()):
    s = sc.put("spoon", at=at, rz=rz, tilt=tilt)
    if load:
        sc.put(load, at=at, rz=rz, tilt=tilt)
    return s


# ---------------------------------------------------------------- flat things
def eye_on(pic, fr, x, y, at):
    """an eye that looks at the bottom of the pot"""
    u, v = fr.w(at)
    L = math.hypot(u - x, v - y)
    a, b = (x + (u - x) / L * 5.2, y + (v - y) / L * 5.2), (u, v)
    d = f"M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}"
    pic.add(f'<path d="{d}" stroke="#ffffff" stroke-width="1.4"/><path d="{d}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.4 1"/>', C.eye(x, y, 0.95))


def drops(pts, r=0.75, col=GOO):
    return "".join(f'<path d="M{x:.2f},{y - 1.9 * r:.2f}Q{x + 1.3 * r:.2f},{y - 0.2 * r:.2f} {x + r:.2f},{y + 0.5 * r:.2f}A{r},{r} 0 0 1 {x - r:.2f},{y + 0.5 * r:.2f}Q{x - 1.3 * r:.2f},{y - 0.2 * r:.2f} {x:.2f},{y - 1.9 * r:.2f}Z" '
                   f'fill="{col}" stroke="{C.INK}" stroke-width="0.35"/>' for x, y in pts)


def face(x, y, r=7.6, gaze=1):
    """a child's head seen from the side, looking to the right"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{x + r - 0.4:.2f},{y - 0.6:.2f}q1.9,1.1 -0.2,2.2" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{x - r + 0.2:.2f},{y + 1.5:.2f}A{r},{r} 0 0 1 {x + r - 2:.2f},{y - 4.6:.2f}Q{x + r - 7.6:.2f},{y - 5:.2f} {x - r + 0.2:.2f},{y + 1.5:.2f}Z" fill="#5b4636" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<circle cx="{x + r - 3.2:.2f}" cy="{y - 0.9:.2f}" r="0.75" fill="{C.INK}"/><path d="M{x + r - 4:.2f},{y + 3.6:.2f}q1.4,0.9 2.6,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>')


def stream(x0, y0, x1, y1, w=1.8, col=None, edge=None):
    d = f"M{x0:.2f},{y0:.2f}Q{x1:.2f},{y0 + (y1 - y0) * 0.2:.2f} {x1:.2f},{y1:.2f}"
    return (f'<path d="{d}" fill="none" stroke="{edge or C.INK}" stroke-width="{w + 0.8}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col or GOO_TOP}" stroke-width="{w}" stroke-linecap="round"/>')


UNDER = next(f["xyz"] for f in json.load(open(os.path.join(ROOT, "experiments", "CH+1", "cad", "features.json"), encoding="utf-8")) if f["feature"] == "knob_under")


def _flesh(k, segs, skin, base=(0, 0), creases=()):
    """rounded limbs (a, b, thickness), all in mm of the scene, up is +; one outline round them all. base: a paper point; k: paper mm per mm"""
    lw = 0.42
    pt = lambda p: f"{base[0] + p[0] * k:.2f},{base[1] - p[1] * k:.2f}"
    path = lambda q, w, c: f'<path d="M{"L".join(pt(p) for p in q)}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    return "".join([path(q, w * k + 2 * lw, C.INK) for q, w in segs] + [path(q, w * k, skin) for q, w in segs] + [path(q, lw, C.INK) for q in creases])


def _cuff(k, base, at, ang, cuff=C.CHILD):
    x, y = base[0] + at[0] * k, base[1] - at[1] * k
    return f'<rect x="{-9 * k:.2f}" y="{-20 * k:.2f}" width="{24 * k:.2f}" height="{40 * k:.2f}" rx="1.2" fill="{cuff}" stroke="{C.INK}" stroke-width="0.42" transform="translate({x:.2f},{y:.2f}) rotate({-ang})"/>'


def knob_hand(pic, fr, d, box=None):
    """a child's hand on the knob from the right, to the scale of the picture: two fingers lie under the sloping underside
    (features.json knob_under) and touch it, the thumb lies on the top. box: (x, y, w, h) to clip the hand to"""
    b, k = fr.w(d.pt(UNDER)), fr.s
    fingers = [([(-9, -5.0), (5, -5.6), (20.5, 5.0), (36, 9)], 11.5), ([(-6, -16.0), (8, -16.6), (24, -7), (38, 0)], 11.5)]
    thumb = [([(3, 17.5), (16, 21.5), (36, 14)], 12.0)]
    palm = [([(40, 5), (58, 9)], 32), ([(58, 9), (74, 12)], 25)]
    s = _flesh(k, palm + fingers + thumb, C.SKIN_CHILD, b, creases=[[(4, -11.2), (10, -10.6), (22, -1.5), (31, 2)]]) + _cuff(k, b, (80, 13), 10)
    pic.add(C.clip(s, *box, r=0, border=False, fill="none") if box else s)


def pot_hand(pic, fr, z=58, cuff=C.CHILD):
    """the other hand, from the left: it holds the outside of the pot, four fingers round the front, the thumb behind"""
    b, k = fr.w((-POT_D / 2 - 3, -8, z)), fr.s
    fingers = [([(-14, 15 - 9.6 * i), (4, 15.5 - 9.6 * i), (24 - 3 * abs(i - 1), 13.5 - 9.6 * i)], 10.0) for i in range(4)]
    palm = [([(-22, 0), (-14, 0)], 34), ([(-46, -4), (-24, -1)], 25)]
    thumb = [([(-20, 12), (-9, 26), (-3, 31)], 11)]
    pic.add(_flesh(k, thumb + palm + fingers, C.SKIN_CHILD, b, creases=[[(-4, 10.6 - 9.6 * i), (18, 9.4 - 9.6 * i)] for i in range(3)]) + _cuff(k, b, (-52, -5), 6, cuff))


def speed(x, y, n=3, h=6.0, gap=2.2):
    """speed lines under a quick movement"""
    return "".join(f'<path d="M{x + (i - (n - 1) / 2) * gap:.2f},{y + (1.2 if i % 2 == 0 else 0):.2f}v{h}" stroke="{C.INK}" stroke-width="0.6" stroke-linecap="round"/>' for i in range(n))


# ---------------------------------------------------------------- page 1
def hero():
    goo_colours()
    sc = C.Scene(P)
    pot(sc)
    d = disc(sc)
    b = sc.put("dish", at=(-98, 34, 0))
    sc.put("starch", at=(-98, 34, 0))
    s = spoon(sc, (44, -66, 11), "level", rz=2)
    pic = C.Picture("hero", "A yoghurt pot of pale goo stands on a tray. The red pull disc stands in the goo, its disc at the bottom of the pot. A child's hand is on the knob, two fingers under its slope. A bowl of white cornstarch and a spoon lie beside the pot.",
                    size=(182, 98), page=1, kind="cover", state=[DISC], shows_answer=False, hides="the disc rests at the bottom, nothing is pulled yet")
    fr = pic.scene(sc, (24, -14), crop=((4, 0, 58), 158))
    knob_hand(pic, fr, d)
    pic.pointer(fr, 60, 12, "pull disc", d.pt((-3, -6.3, 72)))
    pic.pointer(fr, 128, 58, "goo", (20, -14, WALL + DEPTH))
    pic.pointer(fr, 34, 30, "cornstarch", b.pt((0, 0, 38)))
    pic.pointer(fr, 134, 34, "yoghurt pot", (35, -14, 70))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put(DISC, at=(-34, 0, 0))
    b = sc.put(DISC, at=(52, 0, 30), tilt=[("x", -62)], rz=0)
    pic = C.Picture("parts", "The printed part: one pull disc, 13 cm tall, with a knob on a stem and a disc at the bottom. Seen from below, three channels run under the disc.",
                    size=(92, 70), page=1, kind="bom", state=[DISC], shows_answer=False)
    fr = pic.scene(sc, (16, 0), room=(8.5, 14, 1, 20))
    pic.pointer(fr, 27, 6, "pull disc ×1", a.feat("knob_top"))
    pic.add(C.label(66, 7.4, "from below"))
    pic.pointer(fr, 13, 40, "stem", a.pt((-4, -5.7, 55)))
    pic.pointer(fr, 13, 22, "knob", a.pt((-14.7, -8.5, 125)))
    pic.pointer(fr, 13, 60, "disc", a.pt((-17, -10, 6)))
    pic.pointer(fr, 77, 65.5, "channel", b.pt((8, 12.7, 4)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_plate():
    sc = C.Scene(P)
    P.add("bed", lambda: C.block(180, 120, 3), "#aeb6bf", id=None)
    sc.put("bed", at=(0, 0, -3))
    d = sc.put(DISC)
    pic = C.Picture("adult-plate", "The pull disc stands on the printer's plate, disc down and knob up.", size=(82, 54), page=2, kind="inset", state=[DISC], shows_answer=False)
    fr = pic.scene(sc, (20, -20), crop=((0, 0, 58), 122))
    pic.pointer(fr, 17, 10, "knob up", d.pt((-14.7, -8.5, 125)))
    pic.pointer(fr, 17, 34, "disc down", d.pt((-17, -10, 6)))
    pic.pointer(fr, 68, 32, "plate", (62, 10, 0))
    return pic


def adult_clear():
    sc = C.Scene(P)
    d = sc.put(DISC, tilt=[("x", -64)], rz=0)
    pic = C.Picture("adult-clear", "The pull disc seen from below. Three open channels run between four ribs. A grown-up's hand pulls a loose string out of a channel.", size=(82, 50), page=2, kind="inset", state=[DISC], shows_answer=False)
    fr = pic.scene(sc, (8, -16), crop=(d.pt((4, 0, 3)), 44))
    a = fr.w(d.pt((19, 0, 3)))
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}q5,-3.5 9,-0.5" fill="none" stroke="#ffffff" stroke-width="1.6"/><path d="M{a[0] - 2:.2f},{a[1] + 0.2:.2f}q6,-3.7 11,-0.7" fill="none" stroke="{C.CORAL}" stroke-width="0.9"/>',
            C.hand(a[0] + 9, a[1] - 0.5, 1.15, 8, "pinch", cuff=C.GROWN))
    pic.pointer(fr, 13, 8, "channel", d.pt((-10, -10, 4)))
    pic.pointer(fr, 13, 41, "rib", d.pt((-10, 5, 0)))
    pic.pointer(fr, 64, 43, "loose string", (a[0] + 4.6, a[1] - 1.7))
    return pic


def adult_fit():
    sc = C.Scene(P)
    pot(sc, 0, tray=False)
    d = disc(sc, at=(-10.6, 0))
    pic = C.Picture("adult-fit", "The pull disc stands in the empty pot, right against the left side. A finger fits between the disc and the right side. The knob stands well above the rim.",
                    size=(82, 58), page=2, kind="inset", state=[DISC], shows_answer=False)
    fr = pic.scene(sc, (14, 0), region=(-112, -4, 112, 152))
    x, y = fr.w((20.5, -2, 9))
    k = fr.s
    w = 15 * k
    yt = fr.w((20, 0, 118))[1]
    # a finger, 15 mm wide, reaching down to the bottom beside the disc
    pic.add(f'<path d="M{x - w / 2:.2f},{yt:.2f}V{y - w / 2:.2f}A{w / 2:.2f},{w / 2:.2f} 0 0 0 {x + w / 2:.2f},{y - w / 2:.2f}V{yt:.2f}Z" fill="{C.SKIN}" stroke="{C.INK}" stroke-width="0.45"/>',
            f'<path d="M{x - w / 2:.2f},{yt + 0.1:.2f}q-0.4,-5 2.4,-7.4L{x + 9:.2f},{yt - 9:.2f}L{x + 13:.2f},{yt - 1:.2f}q-4,5 -8.6,4.4q-1.4,-0.6 {w / 2 - 4.4:.2f},-0.6Z" fill="{C.SKIN}" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>',
            f'<g transform="translate({x + 9:.2f},{yt - 5:.2f}) rotate(-24)"><rect x="1" y="-5.4" width="7.4" height="10.8" rx="1.2" fill="{C.GROWN}" stroke="{C.INK}" stroke-width="0.45"/></g>')
    pic.pointer(fr, 14, 14, "well above", d.pt((-14.7, -8.5, 125)))
    pic.pointer(fr, 14, 26, "rim", (-38.5, -10, POT_H))
    pic.pointer(fr, 66.5, 46, "a finger fits", (x + w * 0.2, y - w * 0.45))
    pic.pointer(fr, 14, 48, "touches", d.pt((-17.3, -10, 6)))
    return pic


def adult_table():
    goo_colours(False)
    sc = C.Scene(P)
    pot(sc, 0)
    sc.put("dish", at=(-98, 30, 0))
    sc.put("starch", at=(-98, 30, 0))
    g = sc.put("glass", at=(96, 40, 0), see=True)

    def w():
        from build123d import Pos
        return Pos(96, 40, 0) * C.cup_water(66, 90, 55, 2, d_bottom=56)
    sc.water(w, name="glass_water")
    s = spoon(sc, (28, -68, 11), rz=0)
    r = sc.put("roll", at=(12, 138, 52.5 - TRAY_T), tilt=[("y", 90), ("z", 28)])
    pic = C.Picture("adult-table", "On a table stands a tray with a rim. On the tray: the empty pot in the middle, a bowl of cornstarch, a cup of water and a spoon. A roll of paper towel lies behind the tray.", size=(82, 44), page=3, kind="inset", state=[], shows_answer=False)
    fr = pic.scene(sc, (32, 0), crop=((8, 0, 78), 206))
    pic.pointer(fr, 13.8, 13.6, "cornstarch", (-98, 30, 38))
    pic.pointer(fr, 39.5, 30.5, "pot", (0, -39, POT_H))
    pic.pointer(fr, 74, 30, "water", (96, 66, 55))
    pic.pointer(fr, 13, 39.5, "tray", (-62, -66, 0))
    pic.pointer(fr, 14.8, 5.4, "paper towel", r.pt((-37, -37, 14)))
    return pic


def adult_face():
    goo_colours()
    pic = C.Picture("adult-face", "Two pictures. With a tick: a child's face is well back, at the side of the pot. With a cross: a face over the pot.", size=(82, 34), page=3, kind="inset", state=[DISC], shows_answer=False)
    for k, bx in enumerate((0, 41)):
        sc = C.Scene(P)
        pot(sc, tray=False)
        disc(sc)
        fr = pic.scene(sc, (12, 0), box=(bx + (23 if k == 0 else 7), 15.5, 16, 17.5), lw=0.3)
        if k:
            x, y = fr.w((0, 0, 131))
            pic.add(f'<g transform="rotate(62 {x - 3.4:.2f} {y - 7.6:.2f})">{face(x - 3.4, y - 7.6, 5.6)}</g>', C.cross(75.5, 27, 7))
        else:
            pic.add(face(9.5, 11.5, 5.6), C.tick(8, 27, 7))
            a, b = 18.6, fr.w((-14, 0, 122))[0] - 0.6
            pic.add(C.text(28, 7.2, "well back"))
    pic.add(f'<path d="M41,1V33" stroke="{C.INK}" stroke-width="0.45"/>', C.text(68.5, 7.2, "not over"))
    return pic


# ---------------------------------------------------------------- page 4: mix the goo
BIG = (84, 56)


def tick_mark(pic, x, y, ok=True, s=5):
    pic.add(C.tick(x, y, s) if ok else C.cross(x, y, s))


def spoon_zoom(pic, centre, r, load, half=33):
    z = C.Scene(P)
    spoon(z, (0, 0, 0), load, rz=0)
    pic.zoom(None, (4, 0, -1), half, centre, r, sc=z, view=(14, -10), ring=False)


def step1():
    goo_colours(False)
    sc = C.Scene(P)
    pot(sc, 13)
    s = spoon(sc, (0, 0, POT_H + 34), rz=-8, tilt=[("x", 28)])
    pic = C.Picture("step-1", "Step 1: a child's hand tips a spoon of water into the pot. Six level spoons go in.", size=BIG, page=4, kind="build", step=1, state=[], new=[], no_new_parts_reason="only water, spoon and pot",
                    shows_answer=False, hides="no goo yet")
    fr = pic.scene(sc, VIEW, crop=((18, 0, 76), 130))
    a, b = fr.w((-1, -15, POT_H + 26)), fr.w((-1, -4, 14))
    pic.add(stream(a[0], a[1], b[0], b[1], 1.7, C.WATER_TOP, C.WATER_LINE))
    pic.arrow(fr, (a[0] + 7, a[1] + 5), (a[0] + 7, a[1] + 16), "pot (water pours in)", tip=(a[0] + 7, a[1] + 16))
    x, y = fr.w(s.pt((108, 0, 12)))
    pic.add(C.hand(x, y, 1.5, 12, "pinch"))
    pic.add(C.boxed(14, 49.8, "6 × water", 4.2))
    return pic


def step2():
    goo_colours()
    sc = C.Scene(P)
    pot(sc, 22)
    s = spoon(sc, (0, 0, POT_H + 22), "level", rz=-8)
    pic = C.Picture("step-2", "Step 2: a child's hand holds a level spoon of white cornstarch low over the pot. The other hand holds the outside of the pot. Close-ups: a flat, level spoon is right; a heaped spoon is wrong.", size=BIG, page=4, kind="build", step=2, state=[], new=[],
                    no_new_parts_reason="only cornstarch", shows_answer=False, hides="the goo is still runny")
    fr = pic.scene(sc, VIEW, crop=((18, 0, 76), 130))
    x, y = fr.w(s.pt((108, 0, 12)))
    pic.add(C.hand(x, y, 1.5, 12, "pinch"))
    a, b = fr.w((8, -16, POT_H + 10)), fr.w((8, -16, 40))
    pic.arrow(fr, a, b, "pot (powder goes in)", tip=b)
    pic.add(C.boxed(20.5, 9, "8 × cornstarch", 4.4))
    pot_hand(pic, fr, 50)
    spoon_zoom(pic, (58.6, 45.6), 7.8, "level")
    spoon_zoom(pic, (75.3, 45.6), 7.8, "heap")
    pic.add(C.tick(58.6, 34.6, 5.6), C.cross(75.3, 34.6, 5.6))
    return pic


def step3():
    goo_colours()
    W, H = 174, 57
    pic = C.Picture("step-3", "Step 3, three pictures. One: the back of a spoon taps the goo and it splashes: soft, so one more spoon of cornstarch. Two: the back of the spoon stops on top of the goo: hard. Three: goo runs off a tipped spoon in a stream: ready.",
                    size=(W, H), page=4, kind="build", step=3, state=[], new=[], no_new_parts_reason="only a tap", shows_answer=False, hides="a tap, no pull")
    w = W / 3
    for k in range(3):
        sc = C.Scene(P)
        x0 = k * w
        if k < 2:
            pot(sc, DEPTH)
            # soft: the bowl sinks in. hard: the lowest point of its back lies on the surface, nothing is below it
            q = math.radians(42)
            rest = math.hypot(SX * math.sin(q), SZ * math.cos(q))
            z = WALL + DEPTH + (SZ - 3.5 if k == 0 else rest + 0.3)
            s = spoon(sc, (-14 if k == 0 else -8, -4, z), rz=0, tilt=[("y", -42)])
        else:
            pot(sc, DEPTH)
            s = spoon(sc, (0, 0, POT_H + 26), rz=-6, tilt=[("x", 62)])
        fr = pic.scene(sc, VIEW, box=(x0, 9, w, H - 9), crop=((12, 0, 66), 82))
        if k < 2:
            x, y = fr.w(s.pt((112, 0, 13)))
            pic.add(C.hand(x, y, 1.45, 30, "pinch"))
            t = fr.w((-14, -8, WALL + DEPTH))
            q = (t[0] + 1.5, t[1] - 16), (t[0] + 1.5, t[1] - 6.5)
            pic.arrow(fr, q[0], q[1], "goo (the spoon taps)", tip=q[1])
            if k == 0:
                pic.add(drops([(t[0] - 9.5, t[1] - 5), (t[0] - 5, t[1] - 8), (t[0] - 3.5, t[1] - 13), (t[0] - 10, t[1] - 12)]))
            else:
                for a in (150, 180, 210):
                    c, q = math.cos(math.radians(a)), -math.sin(math.radians(a))
                    pic.add(f'<path d="M{t[0] - 1 + 7.5 * c:.2f},{t[1] - 1 + 5 * q:.2f}L{t[0] - 1 + 11 * c:.2f},{t[1] - 1 + 7.5 * q:.2f}" stroke="{C.INK}" stroke-width="0.8" stroke-linecap="round"/>')
        else:
            x, y = fr.w(s.pt((62, 0, 6)))
            pic.add(C.hand(x, y, 1.35, 12, "pinch"))
            a, b = fr.w((-3, -9, POT_H + 14)), fr.w((-3, -5, WALL + DEPTH))
            pic.add(stream(a[0], a[1], b[0], b[1], 2.2))
    pic.add(f'<rect x="0" y="0" width="{W}" height="9.4" fill="#ffffff"/><path d="M0,9.4H{W}M{w:.2f},0V{H}M{2 * w:.2f},0V{H}" stroke="{C.INK}" stroke-width="0.45"/>')
    for k, t in enumerate(("soft? + 1 spoon", "hard?", "and it still runs?")):
        pic.add(C.text(k * w + (w / 2 if k < 2 else w / 2 - 3), 6.4, t, 4.6, weight=800))
    pic.add(C.tick(W - 7, 4.8, 6))
    return pic


# ---------------------------------------------------------------- page 5: guess, then pull
S = (56, 44)


def step(name, n, alt, **k):
    return C.Picture(name, alt, size=S, page=5, kind="try", step=n, state=[DISC], shows_answer=False, **k)


REG = ((6, 0, 80), 110)                    # the same crop in steps 4 to 7


def step4():
    goo_colours()
    sc = C.Scene(P)
    pot(sc)
    d = disc(sc)
    pic = step("step-4", 4, "Step 4: the pull disc stands on the bottom of the pot. The goo covers the disc; stem and knob stick out. A child's hand is on the knob, the other hand holds the outside of the pot. A small picture shows a spoon that stirs right down to the bottom first.",
               new=[(DISC, 1)], hides="the disc rests at the bottom")
    fr = pic.scene(sc, VIEW, crop=REG)
    knob_hand(pic, fr, d)
    pot_hand(pic, fr, 58)
    a, b = fr.w((-30, -10, 128)), fr.w((-30, -10, 96))
    pic.arrow(fr, a, b, "pull disc (pushed down)", tip=b)
    z = C.Scene(P)
    pot(z, tray=False)
    spoon(z, (-4, -8, 24), rz=0, tilt=[("y", -68)])
    zf = pic.zoom(None, (0, 0, 40), 50, (45.6, 33.4), 9.4, sc=z, view=VIEW, ring=False)
    c = zf.w((0, 0, WALL + DEPTH))
    pic.add(C.poly_arrow([(c[0] + 7.4 * math.cos(math.radians(a)), c[1] - 2.6 * math.sin(math.radians(a))) for a in range(200, 371, 6)], 0.9, 2.8))
    return pic


def step5():
    goo_colours()
    sc = C.Scene(P)
    pot(sc)
    d = disc(sc, 12)
    pic = step("step-5", 5, "Step 5, the slow pull: a child's hand lifts the knob straight up while it counts from 1 to 10. No hand holds the pot. An eye looks at the bottom of the pot.", new=[], no_new_parts_reason="the same disc",
               hides="the disc is still in the goo; the result is not shown")
    fr = pic.scene(sc, VIEW, crop=REG)
    knob_hand(pic, fr, d)
    x, y0, y1 = 14.0, 22.5, 3.0
    pic.arrow(fr, (x, y0), (x, y1), "knob (slowly up)", tip=(x, y1))
    for i, t in enumerate(("1", "2", "…", "10")):
        pic.add(C.text(x - 6, y0 - 0.2 - i * 4.8, t, 4.4, weight=800))
    pic.add(C.boxed(48, 38.6, "slow", 4.6))
    eye_on(pic, fr, 8, 36.5, (-33, -8, 1))
    return pic


def step6():
    goo_colours()
    sc = C.Scene(P)
    pot(sc)
    d = sc.put(DISC, at=(-120, -58, 20.2), tilt=[("y", 90), ("z", 62)])
    s = spoon(sc, (-4, -8, 24), rz=0, tilt=[("y", -68)])
    pic = step("step-6", 6, "Step 6: the pull disc lies on the tray. A child's hand stirs the goo with a spoon, right down to the bottom of the pot. A small picture shows what comes next: the disc is pushed down again.", new=[], no_new_parts_reason="only a stir", hides="nothing is pulled")
    fr = pic.scene(sc, VIEW, crop=((-28, 0, 62), 112))
    x, y = fr.w(s.pt((112, 0, 13)))
    pic.add(C.hand(x, y, 1.3, 20, "pinch"))
    c = fr.w((0, 0, WALL + DEPTH))
    k = fr.s
    pts = [(c[0] + 31 * k * math.cos(math.radians(a)), c[1] - 31 * k * 0.36 * math.sin(math.radians(a))) for a in range(190, 361, 6)]
    pic.add(C.poly_arrow(pts, 1.0, 3.2))
    pic.add(C.boxed(48, 38.6, "stir", 4.6))
    z = C.Scene(P)                                                # what comes after the stir: the disc goes down again
    pot(z, tray=False)
    disc(z)
    zf = pic.zoom(None, (0, 0, 66), 78, (11.4, 11.4), 9.8, sc=z, view=VIEW, ring=False)
    a, b = zf.w((-26, -10, 132)), zf.w((-26, -10, 84))
    pic.add(C.arrow(*a, *b, w=1.0, hs=2.8))
    return pic


def step7():
    goo_colours()
    sc = C.Scene(P)
    pot(sc, 0)
    fill(sc, DEPTH)
    d = disc(sc)
    g = sc.put("knob", at=(0, 0, WALL + TUG), ghost=True)
    pic = step("step-7", 7, "Step 7, the fast pull: a child's hand is on the knob. An arrow goes straight up to a dashed knob, one hand's width higher: stop there. A question mark covers the pot. No hand holds the pot.", new=[],
               no_new_parts_reason="the same disc", hides="only the start and the stop height are drawn; a question mark covers the pot")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 103), 132))
    knob_hand(pic, fr, d)
    a, b = fr.w(d.pt((-27, 0, 121))), fr.w(d.pt((-27, 0, 121 + TUG)))
    pic.arrow(fr, a, b, "knob, a hand's width up", tip=b)
    for z in (0, TUG):
        p, q = fr.w(d.pt((-36, 0, 121 + z))), fr.w(d.pt((-14, 0, 121 + z)))
        pic.add(f'<path d="M{p[0]:.2f},{p[1]:.2f}H{q[0]:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    m = (a[1] + b[1]) / 2
    pic.add(C.label(a[0] - 2.4, m - 0.6, "a hand's", anchor="end"), C.label(a[0] - 2.4, m + 4.2, "width", anchor="end"))
    pic.add(C.boxed(41, 5.6, "stop!", 4.4), C.boxed(48, 38.6, "fast", 4.6))
    x, y = fr.w((0, -34, 45))
    pic.add(C.boxed(x, y, "?", 9))
    eye_on(pic, fr, 7, 39, (-33, -8, 1))
    return pic


def _icon(x, y, up, k=0.105, ghost=False):
    """a small flat pot with the pull disc on a tray line, on the tray or above it; (x, y) = middle of the tray line"""
    lift = 22 * k if up else 0
    b, r, h = POT_B / 2 * k, POT_D / 2 * k, POT_H * k
    st = f'stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"'
    yy = y - lift
    return (f'<path d="M{x - 6.4:.2f},{y - 1:.2f}V{y:.2f}H{x + 6.4:.2f}V{y - 1:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.7" stroke-linejoin="round"/>'
            f'<rect x="{x - 0.75:.2f}" y="{yy - 10.2:.2f}" width="1.5" height="4" fill="{C.CORAL}" {st}/><path d="M{x - 1.8:.2f},{yy - 11.4:.2f}h3.6v0.9l-1.1,1.1h-1.4l-1.1,-1.1z" fill="{C.CORAL}" {st}/>'
            f'<path d="M{x - b:.2f},{yy - 0.4:.2f}L{x - r:.2f},{yy - 0.4 - h:.2f}H{x + r:.2f}L{x + b:.2f},{yy - 0.4:.2f}Z" fill="{C.GLASS}" {st}/>'
            f'<path d="M{x - b:.2f},{yy - 0.4:.2f}L{x - b - (r - b) * 0.5:.2f},{yy - 0.4 - h * 0.5:.2f}H{x + b + (r - b) * 0.5:.2f}L{x + b:.2f},{yy - 0.4:.2f}Z" fill="{GOO}" {st}/>')


def step8():
    W, H = 115, 45.5
    pic = C.Picture("step-8", "Step 8: a table to tick. Two columns, slow pull and fast pull; three rows, try 1, 2 and 3. In each cell two boxes: the pot stays on the tray, or the pot comes up.", size=(W, H), page=5, kind="try", step=8,
                    state=[], shows_answer=False, hides="empty boxes, both results drawn alike", no_new_parts_reason="a table to tick", new=[])
    x0, y0, rh = 17, 27.4, 6.0
    xs = [x0 + 12.25 + 24.5 * i for i in range(4)]
    o = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>', f'<rect x="{x0}" y="0" width="49" height="{H}" fill="{C.BG}"/>']
    o += [C.text(x0 + 24.5, 5.2, "slow pull", 4.4, weight=800), C.text(x0 + 73.5, 5.2, "fast pull", 4.4, weight=800)]
    for i, x in enumerate(xs):
        o.append(f'<g>{_icon(x, 21.8, i % 2 == 1, 0.08)}</g>')
        o.append(C.text(x, 25.5, ("stays", "comes up")[i % 2]))
    for r in range(3):
        y = y0 + r * rh
        o.append(f'<path d="M0,{y - 0.6:.2f}H{W}" stroke="{C.INK}" stroke-width="0.3"/>')
        o.append(C.text(x0 / 2, y + 3.7, f"try {r + 1}", 4.2))
        o += [C.tick_box(x - 2.3, y + 0.1, 4.6) for x in xs]
    o.append(f'<path d="M{x0},0V{H}M{x0 + 49},0V{H}" stroke="{C.INK}" stroke-width="0.6"/>')
    pic.add(*o)
    return pic


def guess(letter):
    up = {"a": (False, False), "b": (False, True), "c": (True, False)}[letter]
    words = {"a": "Guess A: the pot stays on the tray in the slow pull and in the fast pull.", "b": "Guess B: the pot stays down in the slow pull and comes up in the fast pull.",
             "c": "Guess C: the pot comes up in the slow pull and stays down in the fast pull."}[letter]
    goo_colours()
    W, H = 57, 28.5
    pic = C.Picture("guess-" + letter, words, size=(W, H), page=5, kind="guess", state=[DISC], shows_answer=False, hides="three guesses, drawn alike, dashed and with a question mark")
    for k in (0, 1):
        sc = C.Scene(P)
        sc.put("tray", at=(0, 0, -TRAY_T))
        P.add("mini_tray", lambda: C.block(110, 90, 3), "#dfe4ea", id=None)
        sc.items.clear()
        sc.put("mini_tray", at=(0, 0, -3))
        lift = 34 if up[k] else 0
        sc.put("pot", at=(0, 0, lift), ghost=True)
        sc.put(DISC, at=(0, 0, WALL + 34))
        fr = pic.scene(sc, (14, 0), box=(k * W / 2 + 1, 7, W / 2 - 2, H - 8.2), region=(-60, -14, 60, 172), lw=0.32)
        x, y = fr.w((0, -36, 40 + lift))
        pic.add(C.text(x, y + 1.5, "?", 6.5, weight=800, extra=' stroke="#ffffff" stroke-width="1" paint-order="stroke"'))
        pic.add(C.text((k + 0.5) * W / 2, 5.6, ("slow", "fast")[k], 4.2, weight=800))
        if up[k]:
            for q in (-50, 50):
                a, b = fr.w((q, 0, 2)), fr.w((q, 0, 36))
                pic.add(C.arrow(*a, *b, w=0.9, hs=2.6))
    pic.add(f'<path d="M{W / 2},1V{H - 1}" stroke="{C.INK}" stroke-width="0.4"/>')
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    goo_colours()
    W, H = 84, 40
    pic = C.Picture("answer", "What happened. Slow pull: the disc slides up out of the goo and the pot stays on the tray. Fast pull: the pot comes up off the tray with the disc.", size=(W, H), page=6, kind="science", state=[DISC], shows_answer=True)
    for k in (0, 1):
        sc = C.Scene(P)
        lift = 30 if k else 0
        P.add("half_tray", lambda: C.block(150, 110, 3), "#dfe4ea", id=None)
        sc.put("half_tray", at=(0, 0, -3))
        pot(sc, DEPTH, lift, tray=False)
        d = disc(sc, 33 if k == 0 else lift + 1)
        fr = pic.scene(sc, VIEW, box=(k * W / 2, 7.5, W / 2, H - 7.5), crop=((0, 0, 86), 120))
        knob_hand(pic, fr, d, box=(k * W / 2, 0, W / 2, H))
        if k:
            a, b = fr.w((-54, 0, 2)), fr.w((-54, 0, 40))
            pic.arrow(fr, a, b, "pot (comes up)", tip=b)
        else:
            a, b = fr.w((-54, 0, 100)), fr.w((-54, 0, 150))
            pic.arrow(fr, a, b, "disc (slides out)", tip=b)
    pic.add(f'<rect x="0" y="0" width="{W}" height="7.6" fill="#ffffff"/><path d="M0,7.6H{W}M{W / 2},0V{H}" stroke="{C.INK}" stroke-width="0.45"/>',
            C.text(W / 4, 5.4, "slow: it stays", 4.2, weight=800), C.text(3 * W / 4, 5.4, "fast: it comes up", 4.2, weight=800))
    return pic


def science():
    """the same 40 grains in the same box: apart and sliding, or a jammed crowd that fills the gap from the disc to the pot"""
    W, H = 74, 42
    pic = C.Picture("science", "The goo seen very close, not to scale. Slow: the round grains lie apart with water between them and slide past each other. Fast: the same number of grains is pushed together: a jammed crowd of touching grains fills the whole gap between the disc and the pot.",
                    size=(W, H), page=6, kind="science", state=[], shows_answer=True)
    w = W / 2
    top, bot = 14.6, 35.6
    rows = 6
    r = (bot - top) / (2 + (rows - 1) * math.sqrt(3))              # six rows of touching grains fill the gap from disc to pot
    grain = lambda x, y, c="#ffffff": f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.3f}" fill="{c}" stroke="{C.INK}" stroke-width="0.4"/>'
    holes = {(0, 2), (0, 4), (0, 6), (1, 8), (2, 0), (2, 5), (2, 7), (3, 2), (3, 8), (4, 0), (4, 4), (4, 7), (5, 2), (5, 5)}   # little pools of water in the crowd
    jam = [(r - 0.2 + j * 2 * r + (r if i % 2 else 0), top + r + i * r * math.sqrt(3)) for i in range(rows) for j in range(9) if (i, j) not in holes]
    for a in jam:                                                  # every grain of the crowd touches at least two others
        assert sum(abs(math.dist(a, b) - 2 * r) < 0.01 for b in jam) >= 2, a
    pitch = (bot - top - 2 * r - 0.8) / 4
    loose = [(r + 0.5 + j * 4.55 + (2.27 if i % 2 else 0), top + r + 0.4 + i * pitch) for i in range(5) for j in range(8)]
    assert min(math.dist(a, b) for a in loose for b in loose if a != b) > 2 * r + 0.4, "the slow grains lie apart"
    assert len(jam) == len(loose) == 40, (len(jam), len(loose))
    for k in (0, 1):
        x0 = k * w
        pic.add(f'<rect x="{x0}" y="{top}" width="{w}" height="{bot - top}" fill="{WET[1]}"/>', *[grain(x0 + x, y, C.SUN if k else "#ffffff") for x, y in (jam if k else loose)],
                f'<rect x="{x0}" y="8" width="{w}" height="{top - 8}" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.45"/>',
                f'<rect x="{x0}" y="{bot}" width="{w}" height="{H - bot}" fill="#9fc6e6" stroke="{C.INK}" stroke-width="0.45"/>')
    ar = lambda x, y, u, v: C.arrow(x, y, u, v, w=0.9, hs=2.8)
    pic.add(ar(9, top + r + 0.4 + pitch, 21, top + r + 0.4 + pitch), ar(28, top + r + 0.4 + 3 * pitch, 16, top + r + 0.4 + 3 * pitch))
    pic.add(f'<rect x="0" y="0" width="{W}" height="8" fill="#ffffff"/><path d="M0,8H{W}M{w},0V{H}" stroke="{C.INK}" stroke-width="0.45"/>',
            C.text(w / 2, 5.6, "slow: they slide", 3.95, weight=800), C.text(1.5 * w, 5.6, "fast: they jam", 3.95, weight=800))
    for k in (0, 1):
        pic.add(C.text((k + 0.5) * w, 12.8, "disc", 4.0, weight=800, colour="#ffffff"), C.text((k + 0.5) * w, 40.2, "pot", 4.0, weight=800))
    return pic


def thin():
    goo_colours()
    sc = C.Scene(P)
    pot(sc, 34)
    s = spoon(sc, (0, 0, POT_H + 17), rz=-8, tilt=[("x", 28)])
    pic = C.Picture("thin", "A child's hand tips a spoon of water into the pot of goo. Three spoons go in.", size=(56, 42), page=6, kind="try", state=[], shows_answer=True)
    fr = pic.scene(sc, VIEW, crop=((34, 0, 66), 100))
    a, b = fr.w((-1, -15, POT_H + 9)), fr.w((-1, -4, 36))
    pic.add(stream(a[0], a[1], b[0], b[1], 1.7, WET[1], WET[2]))
    x, y = fr.w(s.pt((100, 0, 12)))
    pic.add(C.hand(x, y, 1.35, 12, "pinch"), C.boxed(15, 5.6, "3 × water", 4.4))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-plate": adult_plate, "adult-clear": adult_clear, "adult-fit": adult_fit, "adult-table": adult_table, "adult-face": adult_face,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "answer": answer, "science": science, "thin": thin}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
