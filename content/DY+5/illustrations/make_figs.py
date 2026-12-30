#!/usr/bin/env python3
"""The pictures of the card DY+5 "The Ice Cube Race", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/DY+5/illustrations/make_figs.py [name ...]
World frame: the child sits at -y, z up, the floor of the tray at z = 0. The coat is the CAD's, turned over as it stands in use. Pots, jug,
syringe, tray and towel are plain solids to scale: a pot has the base and the taper of the middle home of model.py, and the ice in it is 60 ml of
water, frozen. Water in a tipped vessel is cut level by its volume. Before page 6 no picture shows how much water a pot gave.
"""
import functools
import json
import math
import os
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (30, -12)                          # the one viewpoint of the hero and of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("DY+5")
M = P.cad("experiments/DY+5/cad/dy_plus_5.py")
O = json.load(open(os.path.join(ROOT, "experiments", "DY+5", "cad", "oracle.json"), encoding="utf-8"))
COAT_H, COAT_OD, HEM_D = P.num("sizes", lambda: (M.H, M.OD, M.HEM_D))

P.add("coat", lambda: M.coat(), C.CORAL, marks=[("-z", 0.6)], halo=C.PAPER)

# ---------------------------------------------------------------- household things, to scale
PH, PB = 70.0, 56.0                       # a common small pot: base and taper of the middle home in model.py
PD = PB + 5.0 * PH / 20
PW = 1.2
ICE, TRAY, TABLE, POT, TOWEL, SEAL = "#f1fafe", "#dbe2e8", "#ead9bd", "#e6eef3", "#d9cdec", "#3a3f46"


def cone_ml(z0, z1, d0, dz):
    """ml in a round vessel between two heights; d0: inside width at z = 0, dz: how much wider it gets for each mm"""
    a, b = (d0 + dz * z0) / 2, (d0 + dz * z1) / 2
    return math.pi * (z1 - z0) * (a * a + a * b + b * b) / 3000


def level_for(ml, d, h, db, wall):
    lo, hi = wall, h
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if cone_ml(wall, m, db - 2 * wall, (d - db) / h) < ml else (lo, m)
    return lo


ICE_Z = level_for(O["water_frozen_ml"] / 0.917, PD, PH, PB, PW)       # ice takes about 9 % more room than its water
P.add("pot", lambda: C.cup(PD, PH, PW, d_bottom=PB), POT, id=None)
P.add("ice", lambda: C.cup_water(PD, PH, ICE_Z, PW, d_bottom=PB), ICE, id=None)
JD, JH, JB, JW = 92.0, 105.0, 78.0, 2.0


def _jug():
    from build123d import Align, Box, Pos
    c = C.cup(JD, JH, JW, d_bottom=JB)
    a = (Align.MIN, Align.CENTER, Align.MIN)
    h = Pos(JB / 2 + 1, 0, 24) * Box(34, 11, 66, align=a) - Pos(JB / 2 - 1, 0, 34) * Box(27, 12, 46, align=a)
    return c + (h - C.turned([(0, 0), (JB / 2 - 0.5, 0), (JD / 2 - 0.5, JH), (0, JH)]))


P.add("jug", _jug, C.GLASS, id=None)


def _tray(x=350.0, y=210.0):
    from build123d import Pos
    return Pos(0, 0, -3) * C.block(x, y, 12) - C.block(x - 6, y - 6, 20)


P.add("tray", _tray, TRAY, id=None)
P.add("table", lambda: C.block(900, 420, 10), TABLE, id=None)

ML = 1000 / (math.pi * 20.0 ** 2 / 4)     # a 20 ml syringe, 20 mm wide inside: mm of travel for 1 ml
Z0 = 10.0                                 # the inside end of its barrel, above the tip
TOP = Z0 + 20 * ML + 12
P.add("barrel", lambda: C.turned([(0, 0), (1.3, 0), (2.3, Z0 - 2), (11, Z0 - 1), (11, TOP), (17, TOP), (17, TOP + 2), (10, TOP + 2), (10, Z0), (0, Z0)]), "#e8f1f7", id=None)
P.add("seal", lambda: C.cylinder(19.6, 6), SEAL, id=None)
P.add("rod", lambda: C.cylinder(10, 74), "#f3f5f7", id=None)
P.add("thumb", lambda: C.cylinder(24, 2.6), "#f3f5f7", id=None)


def _drape(r0, r1, z0, z1, a0, a1):
    """a piece of cloth round a pot: a ring from angle a0 to a1"""
    from build123d import Pos, Rot
    ring = C.turned([(r0(z0), z0), (r1(z0), z0), (r1(z1), z1), (r0(z1), z1)])
    keep = None
    for k in range(int((a1 - a0) // 60)):
        w = Rot(0, 0, a0 + 60 * k) * _wedge(60)
        keep = w if keep is None else keep + w
    return ring & keep


def _wedge(deg, r=200.0, h=200.0):
    from build123d import Plane, Polygon, extrude
    a = math.radians(deg)
    return extrude(Plane.XY * Polygon((0, 0), (r, 0), (r * math.cos(a), r * math.sin(a)), align=None), h)


POT_R = lambda z: (PB + (PD - PB) * z / PH) / 2
P.add("cloth", lambda: _drape(lambda z: POT_R(z) + 0.4, lambda z: POT_R(z) + 4.4, 4, 47, 180, 360), TOWEL, id=None)


# ---------------------------------------------------------------- scenes
XB, XC = -77.0, 77.0                      # the bare pot and the coat's pot: a hand's width of air between the rims


def base(tray=True):
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -13), layer=-2)
    if tray:
        sc.put("tray", layer=-1)
    return sc


def pot(sc, x, y=0.0, z=0.0, ice=True, tilt=(), cut=True):
    p = sc.put("pot", at=(x, y, z), see=True, tilt=tilt, cut=cut)
    if ice:
        sc.put("ice", at=(x, y, z), tilt=tilt, cut=cut)
    return p


def coat(sc, x, y=0.0, z=0.0, **k):
    """the coat as it stands in use, its hem at height z"""
    return sc.put("coat", at=(x, y, z + COAT_H), tilt=[("x", 180)], **k)


def _posed(shape, it):
    from build123d import Axis, Pos
    if it.rz:
        shape = shape.rotate(Axis.Z, it.rz)
    for ax, deg in it.tilt:
        shape = shape.rotate({"x": Axis.X, "y": Axis.Y}[ax], deg)
    return Pos(*[float(v) for v in it.at]) * shape


def _level(it, d, h, db, wall, ml):
    """`ml` of water lying level in a round vessel that is posed like `it`"""
    from build123d import Pos
    inside = _posed(C.turned([(0, wall + 0.05), (db / 2 - wall, wall + 0.05), (d / 2 - wall - 0.05, h), (0, h)]), it)
    lo, hi = inside.bounding_box().min.Z, inside.bounding_box().max.Z
    base_z, w = lo, None
    for _ in range(16):
        m = (lo + hi) / 2
        w = inside & (Pos(float(it.at[0]), float(it.at[1]), base_z - 1) * C.block(600, 600, m - base_z + 1))
        v = w.volume if hasattr(w, "volume") else sum(s.volume for s in w)
        lo, hi = (m, hi) if v < ml * 1000 else (lo, m)
    return w


def jug_water(sc, it, ml):
    key = zlib.crc32(repr((it.at.tolist(), it.rz, it.tilt, ml)).encode())
    return sc.water(functools.partial(_level, it, JD, JH, JB, JW, ml), name=f"jw_{key:x}")


def syringe(sc, at, ml, pull=None, tilt=(), rz=0.0):
    """tip down at `at`; ml of water in it, the black ring `pull` ml up. Returns: height along the syringe -> world point"""
    k = dict(tilt=list(tilt), rz=rz)
    pull = ml if pull is None else pull
    b = sc.put("barrel", at=at, see=True, **k)
    if ml:
        P.add(f"syr{ml}", functools.partial(C.cylinder, 19.6, ml * ML - 0.1), C.WATER, id=None)
        sc.put(f"syr{ml}", at=b.pt((0, 0, Z0 + 0.05)), water=True, **k)
    z = Z0 + pull * ML + 0.1
    for n, h in (("seal", z), ("rod", z + 6), ("thumb", z + 80)):
        sc.put(n, at=b.pt((0, 0, h)), **k)
    return lambda h, x=0.0, y=0.0: b.pt((x, y, h))


def marks(fr, at, numbers=True, size=C.LAB, lo=0, hi=20):
    """the marks of the syringe on its front: a short line for each ml, a long one for each 5"""
    o = ""
    for i in range(lo, hi + 1):
        h = Z0 + i * ML
        q = [fr.w(at(h, 11 * math.cos(math.radians(d)), 11 * math.sin(math.radians(d)))) for d in range(-160 if i % 5 == 0 else -135, -84, 6)]
        o += f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in q)}" fill="none" stroke="{C.INK}" stroke-width="{0.5 if i % 5 == 0 else 0.3}"/>'
        if numbers and i % 5 == 0 and i:
            x, y = fr.w(at(h, 5.4, -9.6))
            o += C.text(x, y + size * 0.36, str(i), size)
    return o


def stream(x0, y0, x1, y1, w=1.8):
    """falling water, flat on the picture"""
    d = f"M{x0:.2f},{y0:.2f}Q{x1:.2f},{y0:.2f} {x1:.2f},{y1:.2f}"
    return (f'<path d="{d}" fill="none" stroke="{C.WATER_LINE}" stroke-width="{w + 0.6}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{C.WATER_TOP}" stroke-width="{w}" stroke-linecap="round"/>')


def drop(x, y, s=1.0):
    return (f'<path d="M{x:.2f},{y - 1.5 * s:.2f}C{x + 1.3 * s:.2f},{y + 0.2 * s:.2f} {x + 0.9 * s:.2f},{y + 1.3 * s:.2f} {x:.2f},{y + 1.3 * s:.2f}'
            f'C{x - 0.9 * s:.2f},{y + 1.3 * s:.2f} {x - 1.3 * s:.2f},{y + 0.2 * s:.2f} {x:.2f},{y - 1.5 * s:.2f}Z" fill="{C.WATER_TOP}" stroke="{C.WATER_LINE}" stroke-width="0.35"/>')


def sun(x, y, r=4.0):
    o = "".join(f'<path d="M{x + r * 1.35 * math.cos(a):.2f},{y + r * 1.35 * math.sin(a):.2f}L{x + r * 1.9 * math.cos(a):.2f},{y + r * 1.9 * math.sin(a):.2f}" '
                f'stroke="{C.INK}" stroke-width="0.9" stroke-linecap="round"/>' for a in (math.pi * k / 4 for k in range(8)))
    return o + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.5"/>'


def clock(x, y, r):
    """a round clock; the shaded half is the 30 minutes"""
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.9"/>'
    o += f'<path d="M{x},{y - r * 0.86:.2f}A{r * 0.86:.2f},{r * 0.86:.2f} 0 0 1 {x},{y + r * 0.86:.2f}Z" fill="{C.SUN}" fill-opacity="0.75"/>'
    for k in range(12):
        a = math.pi * k / 6
        q = 0.7 if k % 3 == 0 else 0.8
        o += f'<path d="M{x + r * q * math.sin(a):.2f},{y - r * q * math.cos(a):.2f}L{x + r * 0.9 * math.sin(a):.2f},{y - r * 0.9 * math.cos(a):.2f}" stroke="{C.INK}" stroke-width="{0.7 if k % 3 == 0 else 0.4}"/>'
    return o


def frost(pic, fr, *items):
    """thin crack lines on the top of the ice, only where it can be seen: ice, not water"""
    k = (PB - 2 * PW + (PD - PB) * ICE_Z / PH) / 2
    for it in items:
        o = ""
        for pts in (((-0.72, -0.1), (-0.35, 0.12), (-0.1, -0.05), (0.2, 0.3), (0.42, 0.62)), ((-0.1, -0.05), (0.1, -0.45), (0.42, -0.62)), ((0.2, 0.3), (0.55, 0.12), (0.78, 0.2)), ((-0.35, 0.12), (-0.42, 0.5))):
            q = [it.pt((x * k, y * k, ICE_Z)) for x, y in pts]
            if all(fr.shows(v) for v in q):
                o += "M" + " ".join("%.2f,%.2f" % fr.w(v) for v in q)
        if o:
            pic.add(f'<path d="{o}" fill="none" stroke="#6fa9cc" stroke-width="0.45" stroke-linejoin="round" stroke-linecap="round"/>')


def ask(pic, fr, x, y=0.0, z=20.0, size=9):
    a, b = fr.w((x, y, z))
    pic.add(C.boxed(a, b, "?", size=size))


def two_hands(pic, fr, it, s=1.5, cuff=C.CHILD):
    """a hand flat on each side of the coat"""
    for f, a in (("hand_left", 186), ("hand_right", -6)):
        x, y = fr.w(it.feat(f))
        pic.add(C.hand(x, y, s, a, "flat", cuff=cuff))


S2 = (87, 52)                             # a step picture, two to a row
S5 = (87, 42.5)                             # the same on page 5, which holds six


# ---------------------------------------------------------------- page 1
def hero():
    sc = base()
    a, b = pot(sc, XB), pot(sc, XC)
    c = coat(sc, XC, z=64)
    pic = C.Picture("hero", "A tray with two equal yoghurt pots, a thick round of ice in each. Two child's hands hold a round red coat with a snowflake on top over the right pot. The left pot stays bare.",
                    size=(182, 84), page=1, kind="cover", state=["coat"], shows_answer=False, hides="both pots are full of ice, nothing has melted")
    fr = pic.scene(sc, VIEW, crop=((8, 0, 80), 214))
    frost(pic, fr, a, b)
    two_hands(pic, fr, c, 1.7)
    return pic


def parts():
    sc = C.Scene(P)
    c = coat(sc, -66, 66)
    a = sc.put("pot", at=(44, 104, 0), see=True)
    sc.put("pot", at=(128, 104, 0), see=True)
    j = sc.put("jug", at=(70, -92, 0), see=True)
    at = syringe(sc, (-124, -104, 11), 0, 6, tilt=[("y", 90)])
    pic = C.Picture("parts", "The printed coat with a snowflake and two small air holes on top. From home: two equal yoghurt pots, a syringe without a needle and a measuring jug with marks on its side. Below, in small pictures that are not to scale: a tray, a towel, a clock, a pencil and paper.",
                    size=(98, 92), page=1, kind="bom", state=["coat"], shows_answer=False)
    fr = pic.scene(sc, (40, 0), box=(1.8, 10, 94.4, 47.5))
    flat = math.sin(math.radians(40))
    for n in ("air_hole_1", "air_hole_2"):
        x, y = fr.w(c.feat(n))
        pic.add(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{2 * fr.s:.2f}" ry="{2 * fr.s * flat:.2f}" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.3"/>')
    hole_pointer(pic, fr, 26, 5.6, "air hole ×2", c.feat("air_hole_2"), flat)
    x, y = fr.w(c.pt((0, HEM_D / 2, COAT_H)))                # turned over: the CAD's back is the front in use
    pic.pointer(fr, x, y + 6.5, "coat ×1", c.pt((0, COAT_OD / 2, COAT_H * 0.6)))
    pic.pointer(fr, 72, 5.6, "yoghurt pots ×2", a.pt((8, PD / 2 - 0.6, PH)))
    pic.pointer(fr, 27, 61, "syringe", at(12 + 6 * ML, 0, 10))
    pic.pointer(fr, 74, 61, "measuring jug", j.pt((0, -40, 12)))
    pic.add(jug_marks(fr, j), small_things(68))
    return pic


def hole_pointer(pic, fr, x, y, s, at, squash=1.0):
    """a label whose line ends at the edge of a 4 mm air hole: the hole stays in sight. squash: how flat the round hole looks"""
    u, v = fr.w(at)
    a, b = 2 * fr.s, 2 * fr.s * squash
    k = 1 / math.hypot((x - u) / a, (y - v) / b)
    pic.add(C.leader(x, y, u + (x - u) * k, v + (y - v) * k, dot=False), C.boxed(x, y, s))


def jug_marks(fr, j):
    """four short measuring marks on the front of the jug"""
    o = ""
    for h in (28, 44, 60, 76):
        r = (JB + (JD - JB) * h / JH) / 2
        q = [fr.w(j.pt((r * math.cos(math.radians(d)), r * math.sin(math.radians(d)), h))) for d in range(-118, -92, 4)]
        o += f'<path d="M{" ".join(f"{a:.2f},{b:.2f}" for a, b in q)}" fill="none" stroke="{C.INK}" stroke-width="0.55" stroke-linecap="round"/>'
    return o


def small_things(y):
    """tray, towel, clock, pencil and paper as small flat pictures, each with its name"""
    k = f'stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"'
    o = f'<path d="M4,{y - 1.5}H94" stroke="{C.INK}" stroke-width="0.25"/>'
    o += (f'<path d="M5.5,{y + 12}L8.5,{y + 4}H22.5L25.5,{y + 12}Z" fill="{TRAY}" {k}/><path d="M8,{y + 10.6}L10,{y + 5.4}H21L23,{y + 10.6}Z" fill="#eef2f5" {k}/>'
          f'<path d="M5.5,{y + 12}v1.8H25.5v-1.8" fill="{TRAY}" {k}/>')
    o += "".join(f'<rect x="31" y="{y + 10.4 - 3.4 * i}" width="16" height="3.4" rx="1.6" fill="{TOWEL}" {k}/>' for i in range(3))
    o += clock(60, y + 8, 6.2) + f'<path d="M60,{y + 8}V{y + 4.4}M60,{y + 8}L62.6,{y + 9.5}" stroke="{C.INK}" stroke-width="0.8" stroke-linecap="round"/>'
    o += f'<path d="M74,{y + 2}H85V{y + 14}H74Z" fill="#ffffff" {k}/>' + "".join(f'<path d="M76,{y + 5 + 2.6 * i}H83" stroke="#9aa3ab" stroke-width="0.35"/>' for i in range(3))
    o += (f'<g transform="translate(88.6,{y + 13.6}) rotate(-62)"><path d="M0,0L2.6,-1.1H12V1.1H2.6Z" fill="{C.SUN}" {k}/><path d="M0,0L1.1,-0.47V0.47Z" fill="{C.INK}"/></g>')
    for x, s in ((15.5, "tray"), (39, "towel"), (60, "clock"), (82, "pencil, paper")):
        o += C.text(x, y + 20, s)
    return o


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    sc.put("tray", layer=-1)
    c = coat(sc, 0)
    LD, LH = O["pot_max_width_mm"], O["pot_max_height_mm"]   # the largest pot the coat takes, with the taper of the usual one
    P.add("limit_pot", lambda: C.cup(LD, LH, PW, d_bottom=LD - 5.0 * LH / 20), POT, id=None)
    sc.put("limit_pot", at=(0, 0, 0))
    sc.cut((0, 0, 0), (0, -1, 0))
    pic = C.Picture("adult-fit", "The coat over an empty pot, both cut open. The largest pot is drawn, and a thin gap of air is left all round it: the coat touches it nowhere. The hem lies flat on the tray. The pot is at most 95 mm wide and at most 78 mm tall.",
                    size=(82, 62), page=2, kind="inset", state=["coat"], shows_answer=False)
    k = 0.53
    fr = pic.scene(sc, (0, 0), region=(-41 / k, 39 - 31 / k, 41 / k, 39 + 31 / k), box=(0, 0, 82, 62))
    x0, y0 = fr.w((-LD / 2, 0, LH))
    x1, _ = fr.w((LD / 2, 0, LH))
    _, y1 = fr.w((0, 0, 0))
    pic.add(C.dim(41, y0 + 0.2, 41, y1, f"at most {LH:.0f} mm"), C.dim(x0 + 0.8, y0 + 7, x1 - 0.8, y0 + 7, f"at most {LD:.0f} mm"))
    pic.pointer(fr, 15.5, 4.4, "air all round", (-(LD / 2 - 5.0 * (LH - 30) / 40 + 5), 0, 30))
    pic.pointer(fr, 69.5, 57, "hem flat", c.pt((53.5, 0, COAT_H - 1)))
    return pic


def adult_fill():
    sc = base(False)
    for x in (XB + 14, XC - 14):
        sc.put("pot", at=(x, 0, 0), see=True)
    lv = level_for(60, PD, PH, PB, PW)
    sc.water(lambda: _two_waters(lv, 14), name="fills")
    at = syringe(sc, (XB + 14, 0, 66), 9, 9)
    pic = C.Picture("adult-fill", "Two pots stand level, side by side, with the same water in each. A grown-up's hand empties a syringe into the left pot. A label under each pot says 3 times 20 ml.",
                    size=(82, 62), page=2, kind="inset", state=[], shows_answer=False)
    fr = pic.scene(sc, (20, 0), crop=((14, 0, 80), 150))
    x, y = fr.w(at(-1))
    _, v = fr.w((XB + 14, 0, lv))
    pic.add(stream(x, y + 0.6, x, v, 1.1))
    X, Y = fr.w(at(Z0 + 9 * ML + 84))
    pic.add(C.hand(X + 0.5, Y - 0.6, 0.95, 18, "point", cuff=C.GROWN))
    for x in (XB + 14, XC - 14):
        a, b = fr.w((x, -40, 0))
        pic.add(C.boxed(a, b + 1.8, "3 × 20 ml"))
    return pic


def _two_waters(lv, inwards):
    from build123d import Pos
    w = C.cup_water(PD, PH, lv, PW, d_bottom=PB)
    return Pos(XB + inwards, 0, 0) * w + Pos(XC - inwards, 0, 0) * w


def adult_level():
    sc = C.Scene(P)
    lv = level_for(60, PD, PH, PB, PW)
    sc.put("shelf", at=(0, 0, -6), layer=-2)
    for x in (-112, -24):
        sc.put("pot", at=(x, 0, 0), see=True)
    a = math.radians(14)
    t = sc.put("pot", at=(98, 0, PB / 2 * math.sin(a)), tilt=[("y", 14)], see=True)
    sc.water(lambda: _three_waters(lv, t), name="level")
    pic = C.Picture("adult-level", "On a freezer shelf: two pots stand level, side by side, marked with a tick. A third pot leans to one side and is marked with a cross.",
                    size=(82, 42), page=2, kind="inset", state=[], shows_answer=False)
    k = 0.255
    y0 = C.Proj(sc, (14, 0)).p((0, 0, 44))[1]
    fr = pic.scene(sc, (14, 0), region=(-41 / k, y0 - 21 / k, 41 / k, y0 + 21 / k), box=(0, 0, 82, 42))
    pic.add(C.tick(fr.w((-68, 0, 0))[0], 8, 7), C.cross(fr.w((46, 0, 0))[0], 12, 7), C.text(fr.w((-68, 0, 0))[0], 37.4, "level"), C.text(fr.w((98, 0, 0))[0], 37.4, "leaning"))
    return pic


def _three_waters(lv, t):
    from build123d import Pos
    w = C.cup_water(PD, PH, lv, PW, d_bottom=PB)
    return Pos(-112, 0, 0) * w + Pos(-24, 0, 0) * w + _level(t, PD, PH, PB, PW, 60)


P.add("shelf", lambda: C.block(420, 260, 6), "#dfe9f0", id=None)


def adult_rim():
    sc = base()
    a, b = pot(sc, XB), pot(sc, XC, z=30)
    pic = C.Picture("adult-rim", "A grown-up's dry hand holds a frozen pot by the rim and stands it on the tray, a hand's width from the other pot.",
                    size=(82, 54), page=3, kind="inset", state=[], shows_answer=False)
    fr = pic.scene(sc, VIEW, crop=((12, 0, 46), 158))
    frost(pic, fr, a, b)
    x, y = fr.w(b.pt((PD / 2, 0, PH)))
    pic.add(C.hand(x, y, 1.05, 28, "pinch", cuff=C.GROWN))
    p, q = fr.w((XB + PD / 2, -50, 0)), fr.w((XC - PD / 2, -50, 0))
    y, m = (p[1] + q[1]) / 2, (p[0] + q[0]) / 2
    pic.add(C.arrow(m, y, p[0], y, w=0.7, hs=2.4), C.arrow(m, y, q[0], y, w=0.7, hs=2.4), C.label(m, y + 6, "a hand's width"))
    return pic


def adult_holes():
    sc = C.Scene(P)
    c = coat(sc, 0)
    pic = C.Picture("adult-holes", "The top of the coat, seen from above: a snowflake and, between its arms, two small round air holes that go right through.", size=(82, 34), page=2, kind="inset", state=["coat"], shows_answer=False)
    fr = pic.scene(sc, (90, 0), crop=((0, 0, COAT_H), 62))
    for n, y in (("air_hole_1", 27), ("air_hole_2", 10)):
        x, v = fr.w(c.feat(n))
        pic.add(f'<circle cx="{x:.2f}" cy="{v:.2f}" r="{2 * fr.s:.2f}" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.45"/>')
    hole_pointer(pic, fr, 71, 28.5, "air hole", c.feat("air_hole_1"))
    hole_pointer(pic, fr, 11, 5.5, "air hole", c.feat("air_hole_2"))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = base()
    a, b = pot(sc, XB), pot(sc, XC, z=46)
    pic = C.Picture("step-1", "Step 1: one frozen pot stands on the tray. A grown-up's hand holds the other by its rim and sets it down on the right.", size=S2, page=4, kind="build", step=1,
                    state=[], new=[], no_new_parts_reason="only the two frozen pots", shows_answer=False, hides="both pots are frozen, nothing has melted")
    fr = pic.scene(sc, VIEW, crop=((10, 0, 58), 162))
    frost(pic, fr, a, b)
    x, y = fr.w(b.pt((PD / 2, 0, PH)))
    pic.add(C.hand(x, y, 1.15, 28, "pinch", cuff=C.GROWN))
    t = fr.w((XC, 0, 0))
    pic.arrow(fr, (t[0], fr.w(b.pt((0, -28, 0)))[1] + 1), (XC, 0, 0), "tray, right place", tip=(t[0], t[1] + 2))
    return pic


def step2():
    sc = base()
    a, b = pot(sc, XB), pot(sc, XC)
    c = coat(sc, XC, z=56)
    pic = C.Picture("step-2", "Step 2: two child's hands lower the red coat over the right pot. The round close-up shows the coat down: its hem lies flat on the tray.", size=S2, page=4, kind="build", step=2,
                    state=["coat"], new=[("coat", 1)], shows_answer=False, hides="both pots are frozen, nothing has melted")
    fr = pic.scene(sc, VIEW, crop=((16, 0, 76), 182))
    frost(pic, fr, a, b)
    two_hands(pic, fr, c, 1.15)
    x, y = fr.w((XC - 66, 0, 58))
    u, v = fr.w((XC - 66, 0, 0))
    pic.arrow(fr, (x, y), (u, v), "coat.open_end (down to the tray)")
    z = base()
    zc = coat(z, 0)
    zf = pic.zoom(None, (-14, -HEM_D / 2, 12), 32, (12, 18.6), 9.6, sc=z, view=(20, -12), ring=False)
    pic.frames.append(zf)
    return pic


def guess(letter):
    alt = {"a": "Guess A: the coat beside a small sun.", "b": "Guess B: the coat drawn see-through, with the pot of ice inside it.", "c": "Guess C: the coat and the bare pot with an equals sign between them."}[letter]
    sc = C.Scene(P)
    pic = C.Picture("guess-" + letter, alt, size=(57, 31), page=4, kind="guess", state=["coat"], shows_answer=False, hides="three guesses, drawn alike; no water")
    if letter == "a":
        coat(sc, 34)
    elif letter == "b":
        ice = pot(sc, 0, cut=False)
        coat(sc, 0)
        sc.cut((0, -4, 0), (0.1, -1, 0))
    else:
        coat(sc, -64)
        ice = pot(sc, 76)
    k = 57 / 262
    y0 = C.Proj(sc, VIEW).p((0, 0, 40))[1]
    fr = pic.scene(sc, VIEW, region=(-131, y0 - 15.5 / k, 131, y0 + 15.5 / k), box=(0, 0, 57, 31))
    if letter == "a":
        pic.add(sun(12, 13, 4.2))
    else:
        frost(pic, fr, ice)
    if letter == "c":
        x, y = fr.w((14, 0, 40))
        pic.add(C.text(x, y + 3, "=", 9))
    return pic


def step3():
    sc = base()
    a = pot(sc, XB)
    coat(sc, XC)
    pic = C.Picture("step-3", "Step 3: the bare pot and the coat stand on the tray. A clock with one half shaded shows 30 minutes.", size=S2, page=4, kind="try", step=3,
                    state=["coat"], new=[], no_new_parts_reason="only the clock starts", shows_answer=False, hides="the start of the wait")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 74), 172))
    frost(pic, fr, a)
    x, y, r = 12.5, 12.5, 10
    pic.add(clock(x, y, r))
    pts = [(x + (r * 0.5) * math.sin(math.radians(t)), y - (r * 0.5) * math.cos(math.radians(t))) for t in range(4, 173, 4)]
    pic.add(C.poly_arrow(pts, w=0.9, hs=2.8), C.boxed(x + 24, y - 5, "30 minutes"))
    return pic


def step4():
    sc = base()
    p = sc.put("pot", at=(XB, 0, 0), see=True)
    sc.put("cloth", at=(XB, 0, 0))
    pic = C.Picture("step-4", "Step 4: one child's hand holds the bare pot by the rim. The other wipes the outside of the pot dry with a towel. Drops sit on the pot above the towel.", size=S5, page=5, kind="try", step=4,
                    state=[], new=[], no_new_parts_reason="only the pot is wiped", shows_answer=False, hides="the towel covers the ice and the water")
    fr = pic.scene(sc, VIEW, crop=((XB, 0, 40), 104))
    for d, z in ((236, 52), (262, 56), (284, 51), (305, 57)):
        r = POT_R(z)
        x, y = fr.w(p.pt((r * math.cos(math.radians(d)), r * math.sin(math.radians(d)), z)))
        pic.add(drop(x, y, 0.95))
    x, y = fr.w(p.pt((-PD / 2, 0, PH)))
    pic.add(C.hand(x, y, 1.35, 172, "pinch"))
    x, y = fr.w(p.pt((POT_R(26) * 0.7 + 3, -POT_R(26) * 0.75, 26)))
    pic.add(C.hand(x, y, 1.35, -8, "flat"))
    q = [fr.w(p.pt(((POT_R(18) + 5) * math.cos(math.radians(d)), (POT_R(18) + 5) * math.sin(math.radians(d)), 16))) for d in range(222, 284, 3)]
    pic.add(C.poly_arrow(q[::-1], w=1.1, hs=3.4))
    pic._aim(fr, q[0], q[0], "pot (wipe round)")
    return pic


def pour(name, alt, step, with_coat=False, jx=18, **k):
    """a pot tipped over the jug: only the water runs out, the ice stays"""
    sc = base()
    j = sc.put("jug", at=(jx, 0, 0), see=True)
    jug_water(sc, j, 4)
    if with_coat:
        coat(sc, 119, 48)
    d = 86
    a = math.radians(d)
    lip = (PD / 2 * math.cos(a) + PH * math.sin(a), 0, -PD / 2 * math.sin(a) + PH * math.cos(a))
    p = pot(sc, jx - 16 - lip[0], 0, JH + 9 - lip[2], tilt=[("y", d)])
    pic = C.Picture(name, alt, size=S5, page=5, kind="try", step=step, state=["coat"] if with_coat else [], new=[],
                    no_new_parts_reason="only a pot is tipped", shows_answer=False, hides="the water runs; no amount can be read", **k)
    fr = pic.scene(sc, VIEW, crop=((jx + 56 if with_coat else 10, 0, 96), 210 if with_coat else 186))
    q0, q1 = fr.w(p.pt((POT_R(ICE_Z) - 2, 0, ICE_Z + 1))), fr.w(p.pt((PD / 2 - 1, 0, PH)))
    u, v = fr.w((jx - 4, 0, 6))
    pic.add(f'<path d="M{q0[0]:.2f},{q0[1]:.2f}L{q1[0]:.2f},{q1[1]:.2f}" stroke="{C.WATER_LINE}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M{q0[0]:.2f},{q0[1]:.2f}L{q1[0]:.2f},{q1[1]:.2f}" stroke="{C.WATER_TOP}" stroke-width="1" stroke-linecap="round"/>', stream(q1[0], q1[1], u, v, 1.2))
    x, y = fr.w(p.pt((-10, -20, 6)))
    pic.add(C.hand(x + 1, y, 1.15, 184, "flat"))
    x, y = fr.w(j.pt((JB / 2 + 30, 0, 58)))
    pic.add(C.hand(x, y, 1.0, -56 if with_coat else -14, "flat", cuff=C.GROWN))
    x, y = fr.w(p.pt((-PD / 2, 0, PH * 0.45)))
    pts = [(x - 2 + 13 * math.sin(math.radians(t)), y + 9.5 - 13 * math.cos(math.radians(t))) for t in range(-42, 40, 4)]
    pic.add(C.poly_arrow(pts, w=1.1, hs=3.4))
    pic._aim(fr, pts[-1], pts[-1], "pot (tip it to the jug)")
    return pic


def step5():
    return pour("step-5", "Step 5: a child's hand tips the bare pot over the jug. The water runs into the jug and the ice stays in the pot. A grown-up's hand holds the jug by its handle.", 5)


def step6():
    sc = base()
    d = 35
    a = math.radians(d)
    j = sc.put("jug", at=(0, 0, JB / 2 * math.sin(a)), tilt=[("y", -d)], see=True)
    jug_water(sc, j, 9)
    at = syringe(sc, j.pt((-25, 0, JW + 1.0)), 4, 4, tilt=[("y", -d)])
    pic = C.Picture("step-6", "Step 6: a grown-up's hand tilts the jug by its handle, so that the water runs into one corner. The tip of the syringe is in that corner. A child's hand pulls the plunger up.", size=S5, page=5, kind="try", step=6,
                    state=[], new=[], no_new_parts_reason="only the syringe and the jug", shows_answer=False, hides="no marks on the syringe: no amount can be read")
    fr = pic.scene(sc, VIEW, crop=((-24, 0, 80), 156))
    x, y = fr.w(j.pt((JB / 2 + 30, 0, 58)))
    pic.add(C.hand(x, y, 1.0, 12, "flat", cuff=C.GROWN))
    x, y = fr.w(at(Z0 + 4 * ML + 82))
    pic.add(C.hand(x, y, 1.1, 170, "pinch"))
    p, q = fr.w(at(Z0 + 4 * ML + 26, 26)), fr.w(at(Z0 + 4 * ML + 72, 26))
    pic.arrow(fr, p, q, "syringe plunger (pull up)")
    return pic


def step7():
    sc = base()
    j = sc.put("jug", at=(0, 0, 0), see=True)
    ml = 14
    at = syringe(sc, (0, 0, 78), ml, ml + 2.5)
    pic = C.Picture("step-7", "Step 7: the syringe hangs over the jug with its tip down. An eye looks at it from the side, at the height of the water. The round close-up shows the top of the water between the marks, with a little air above it and then the black ring.", size=S5, page=5, kind="try", step=7,
                    state=[], new=[], no_new_parts_reason="only the syringe is read", shows_answer=False, hides="the marks carry no numbers")
    fr = pic.scene(sc, VIEW, crop=((-4, 0, 122), 156))
    pic.add(marks(fr, at, numbers=False))
    h = Z0 + ml * ML
    x, y = fr.w(at(h, -11))
    pic.add(f'<path d="M15,{y:.2f}H{x - 0.6:.2f}" stroke="{C.INK}" stroke-width="0.7" stroke-dasharray="1.8 1.3"/>', C.eye(10, y, 1.25))
    x, y = fr.w(at(TOP, -15))
    pic.add(C.hand(x, y, 1.0, 160, "pinch"))
    zf = pic.zoom(fr, at(h), 15, (68.5, 18), 15.6, view=(4, -12), ring=False)
    pic.add(_clipped_marks(zf, at))
    q = zf.w(at(h, 9.0, -6.0))
    pic.add(C.leader(68, 39.4, q[0], q[1]), C.boxed(68, 39.4, "read here"))
    return pic


def step8():
    sc = base()
    a, b = pot(sc, XB), pot(sc, XC)
    c = coat(sc, XC, z=56)
    pic = C.Picture("step-8", "Step 8: two child's hands lift the coat straight up from the right pot. Question marks cover both pots.", size=S5, page=5, kind="try", step=8,
                    state=["coat"], new=[], no_new_parts_reason="the coat comes off", shows_answer=False, hides="question marks cover the ice and the water in both pots")
    fr = pic.scene(sc, VIEW, crop=((16, 0, 76), 182))
    two_hands(pic, fr, c, 1.15)
    ask(pic, fr, XB, 0, 24, 9)
    ask(pic, fr, XC, 0, 16, 9)
    x, y = fr.w((XC - 66, 0, 0))
    u, v = fr.w((XC - 66, 0, 58))
    pic.arrow(fr, (x, y), (u, v), "coat (straight up)")
    return pic


def _clipped_marks(zf, at):
    cx, cy, r = zf.clip_r
    return C._clipped(marks(zf, at, numbers=False), f'<circle cx="{cx}" cy="{cy}" r="{r - 0.4}"/>')


def step9():
    return pour("step-9", "Step 9: the coat stands on the tray, off its pot. A child's hand tips the pot from under the coat over the empty jug. A grown-up's hand holds the jug by its handle, clear of the coat.", 9, True, -74)


# ---------------------------------------------------------------- page 6
def answer():
    sc = C.Scene(P)
    a = syringe(sc, (-34.5, 0, 0), 10, 10)
    b = syringe(sc, (46.5, 0, 0), 2, 2)
    pic = C.Picture("answer", "Two syringes side by side with their marks. The water from the bare pot stands at about 10 ml, the water from the pot under the coat at about 2 ml.",
                    size=(80, 50), page=6, kind="science", state=[], shows_answer=True)
    k = 0.47
    fr = pic.scene(sc, (4, 0), region=(-40 / k, -27, 40 / k, -27 + 50 / k), box=(0, 0, 80, 50))
    for at, ml, t, x in ((a, 10, "bare pot", 23.8), (b, 2, "under the coat", 61.8)):
        pic.add(marks(fr, at, numbers=False))
        for n in (5, 10, 15, 20):
            q = fr.w(at(Z0 + n * ML, -11))
            pic.add(C.text(q[0] - 1.2, q[1] + 1.4, str(n), anchor="end"))
        pic.add(C.text(x, 41.4, t), C.boxed(x, 45.8, f"about {ml} ml"))
    return pic


def heat(x0, y0, x1, y1, w=1.5):
    return C.arrow(x0, y0, x1, y1, w=w, hs=w * 2.3, colour=C.SUN)


def science():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -10), layer=-2)
    L, R = -80, 77
    for x in (L, R):
        sc.put("pot", at=(x, 0, 0))
        sc.put("ice", at=(x, 0, 0))
    coat(sc, R)
    sc.cut((0, 0, 0), (0, -1, 0))
    pic = C.Picture("science", "Both pots cut open. Left, the bare pot: three thick arrows of warmth from the room reach the ice. Right, the pot under the coat: thin arrows reach the coat, and thin arrows cross the still air to the ice. Under each pot the same small arrow comes up through the tray.",
                    size=(96, 46), page=6, kind="science", state=["coat"], shows_answer=True)
    k = 0.312
    fr = pic.scene(sc, (0, 0), region=(-48 / k, 55 - 23 / k, 48 / k, 55 + 23 / k), box=(0, 0, 96, 46))
    w = lambda x, z: fr.w((x, 0, z))
    ri = POT_R(12) + 1
    pic.add(heat(*w(L - ri - 36, 14), *w(L - ri, 14)), heat(*w(L + ri + 36, 14), *w(L + ri, 14)), heat(*w(L, 108), *w(L, ICE_Z + 1)))
    g = COAT_OD / 2 + 4
    pic.add(heat(*w(R - g - 20, 34), *w(R - g, 34), 0.7), heat(*w(R + g + 16, 34), *w(R + g, 34), 0.7), heat(*w(R, 108), *w(R, COAT_H + 2), 0.7))
    pic.add(heat(*w(R - 49, 14), *w(R - ri, 14), 0.7), heat(*w(R + 49, 14), *w(R + ri, 14), 0.7), heat(*w(R, 74), *w(R, ICE_Z + 1), 0.7))
    for x in (L, R):
        pic.add(heat(*w(x, -15), *w(x, 3), 0.7))
        a, b = w(x, ICE_Z / 2 + 2)
        pic.add(C.text(a, b + 1.6, "ice", 4.4))
    a, b = w(L, 113)
    pic.add(C.text(a, b, "warmth from the room"))
    pic.pointer(fr, 86.5, 5, "still air", (R + 45, 0, 62))
    return pic


def towel():
    sc = base()
    p = sc.put("pot", at=(XB, 0, 0), see=True)
    P.add("wrap", lambda: _drape(lambda z: POT_R(z) + 0.4, lambda z: POT_R(z) + 6, 0, PH, 0, 360) + _lid(), TOWEL, id=None)
    sc.put("wrap", at=(XB, 0, 0))
    coat(sc, XC)
    pic = C.Picture("towel", "The towel race: on the tray one pot is wrapped all round and over the top in a dry towel; the other stands under the coat.", size=(54, 36), page=6, kind="try", state=["coat"], shows_answer=False)
    fr = pic.scene(sc, VIEW, crop=((0, 0, 46), 150))
    x, y = fr.w((0, 0, 50))
    pic.add(C.text(x, y, "?", 9))
    return pic


def _lid():
    from build123d import Pos
    return Pos(0, 0, PH) * C.cylinder(PD + 12, 7)


FIGS = {k: v for k, v in {
    "hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-fill": adult_fill, "adult-level": adult_level, "adult-rim": adult_rim, "adult-holes": adult_holes,
    "step-1": step1, "step-2": step2, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-3": step3, "step-4": step4,
    "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "step-9": step9, "answer": answer, "science": science, "towel": towel}.items()}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
