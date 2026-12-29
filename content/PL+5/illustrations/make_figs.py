#!/usr/bin/env python3
"""The pictures of the card PL+5 "Count the Wind", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/PL+5/illustrations/make_figs.py [name ...]
World frame of a scene: mm, z up; the wind always blows towards +y. The device is the real CAD; the child, the grown-up and the wall
are plain solids to the same scale (child 1.25 m, grown-up 1.70 m), so the rotor is as small as it really is and has a close-up.
Before page 6 no picture shows which way the rotor goes: it is drawn at rest, and the three guesses are drawn alike.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (22, -28)                          # the device in the hand
OUT = (13, 66)                            # the child at the wall: the wind crosses the picture from left to right
SIDE = (13, 32)                           # the child in the open, seen half from the front: the arm is clearly out to the side
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("PL+5")
M = P.cad("experiments/PL+5/cad/pl_plus_5.py")
P.features("experiments/PL+5/cad/features.json")
N = P.num("nums", lambda: dict(lift=M.GUARD_TOP + M.RUN_GAP, tip=M.TIP_Z, seat=M.SEAT_Z, r=M.CUP_R, mh=M.MOUTH_HALF, mz=M.MOUTH_Z, dep=M.CUP_DEPTH, rise=M.CUP_RISE,
                               wall=M.WALL_CORNER, cut=M.CORNER_CUT, wl=M.WALL_LEVEL, grip=M.GRIP_R, ga=M.FOOT_H + 6, gb=M.GUARD_Z))
WIND = "#7fb8e6"
STRIP = C.PLUM
P.add("rotor", lambda: M.rotor(), C.SUN)
P.add("handle", lambda: M.handle(), C.SKY)


# ---------------------------------------------------------------- the paper strip: 2 x 6 cm, folded over the roof edge of a cup
def strip(y0, w, s0, s1, off, t=0.45):
    """a band that lies on both roof sides of cup 1: from y0 back over w mm; from s0 to s1 mm down each side. With s0 = 0 it is one piece that
    runs over the roof edge: near the mouth the edge is cut flat, and there the band lies on the flat"""
    from build123d import Align, Box, Plane, Polygon, Pos, Vector, extrude
    k, T = 1 / math.sqrt(2), t * 1.4
    slope = (N["rise"] - N["mh"]) / N["dep"]
    z = N["mz"] + N["mh"] + N["wall"] + slope * y0 + off                       # the roof edge at y0, before the corner is cut
    flat = N["mz"] + N["mh"] - N["cut"] + N["wl"] + off                        # the flat of the cut corner
    d = Vector(0, 1, slope)

    def sweep(pts):
        f = Plane(origin=(N["r"], y0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(*pts, align=None)
        return extrude(f, amount=w * d.length, dir=d.normalized())
    if s0 > 0:
        side = lambda sg: [(sg * s0 * k, z - s0 * k), (sg * s1 * k, z - s1 * k), (sg * s1 * k, z - s1 * k + T), (sg * s0 * k, z - s0 * k + T)]
        return sweep(side(1)) + sweep(side(-1))
    a = s1 * k
    below = lambda h: Pos(N["r"], 0, h) * Box(200, 200, 200, align=(Align.CENTER, Align.CENTER, Align.MAX))
    outer = sweep([(-a, z - a), (a, z - a), (a, z - a + T), (0, z + T), (-a, z - a + T)]) & below(flat + t)
    inner = sweep([(-a - 5, z - a - 5), (a + 5, z - a - 5), (0, z)]) & below(flat)
    return outer - inner


P.add("strip", lambda: strip(1.0, 20.0, 0, 30.0, 0.1), STRIP, id=None, label="paper strip")
P.add("tape", lambda: strip(5.0, 12.0, 23.0, 36.0, 0.9), "#f4e3a6", id=None)
P.add("cup", lambda: M.cup_outer() - M.cup_inner(), C.SUN, id=None)
P.add("pencil", lambda: C.turned([(0, 0), (3.6, 16), (3.6, 90), (0, 90)]), C.LEAF, id=None)
P.add("lead", lambda: C.turned([(0, -0.1), (1.15, 5), (0, 5)]), C.INK, id=None)
P.add("wood", lambda: C.turned([(0, 4.9), (1.2, 5), (3.7, 16.05), (0, 16.05)]), "#ecd3a4", id=None)


def device(sc, at=(0, 0, 0), rz=0.0, lift=0.0, marked=True, rotor=True, handle=True):
    """handle with its foot at `at`, the rotor hanging on its tip (lift: held this much higher)"""
    h = sc.put("handle", at=at) if handle else None
    r = None
    if rotor:
        a = (at[0], at[1], at[2] + N["lift"] + lift)
        r = sc.put("rotor", at=a, rz=rz)
        if marked:
            sc.put("strip", at=a, rz=rz)
            sc.put("tape", at=a, rz=rz)
    return h, r


# ---------------------------------------------------------------- hands on the grip, in mm of the picture
def fist(fr, at, side=1, cuff=C.CHILD, skin=None, drop=0.35):
    """a hand closed round the upright grip, drawn to scale: four fingers across the front, the arm off to `side`"""
    s, (x, y) = fr.s, fr.w(at)
    skin = skin or (C.SKIN if cuff == C.GROWN else C.SKIN_CHILD)
    k = s * (1.18 if cuff == C.GROWN else 1.0)
    seg = lambda a, b, w: (a, b, w)
    arm = [seg((26, 4), (58, 4 + 32 * drop), 36), seg((20, -12), (34, 6), 34)]
    fing = [seg((16, -23 + 14.5 * i), (-11 + (1.5 if i in (0, 3) else 0), -23 + 14.5 * i), 13.6) for i in range(4)]
    thumb = [seg((20, -20), (6, -36), 13)]
    L = lambda q, w, c: f'<path d="M{q[0][0]},{q[0][1]}L{q[1][0]},{q[1][1]}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
    lw = 0.42 / k
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({side * k:.4f},{k:.4f})" fill="none">']
    o += [L(q, q[2] + 2 * lw, C.INK) for q in arm + thumb] + [L(q, q[2], skin) for q in arm + thumb]
    o += [L(q, q[2] + 2 * lw, C.INK) + L(q, q[2], skin) for q in fing]
    o.append(L(((22, -16), (22, 14), 0), 17, skin))
    a = math.degrees(math.atan(drop))
    o.append(f'<g transform="translate(58,{4 + 32 * drop}) rotate({a:.1f})"><rect x="0" y="-22" width="60" height="44" rx="5" fill="{cuff}" stroke="{C.INK}" stroke-width="{lw:.2f}"/>'
             f'<path d="M10,-22V22" stroke="{C.INK}" stroke-width="{lw * 0.8:.2f}"/></g></g>')
    return "".join(o)


# ---------------------------------------------------------------- people, wall, ground: plain solids, mm
def capsule(p, q, r0, r1=None):
    from build123d import Align, Cone, Cylinder, Plane, Sphere, Vector
    r1 = r0 if r1 is None else r1
    p, q = Vector(*p), Vector(*q)
    d = q - p
    pl = Plane(origin=p, z_dir=d.normalized())
    a = (Align.CENTER, Align.CENTER, Align.MIN)
    body = Cylinder(r0, d.length, align=a) if abs(r0 - r1) < 0.01 else Cone(r0, r1, d.length, align=a)
    from build123d import Pos
    return pl * body + Pos(p) * Sphere(r0) + Pos(q) * Sphere(r1)


def ball(p, r):
    from build123d import Pos, Sphere
    return Pos(*p) * Sphere(r)


SOFT = dict(tol=2.0, ang=0.3)


def person(key, H, shirt, trousers, skin, hair, arm, kneel=False, other=None):
    """parts of a standing (or kneeling) person that looks towards -y; arm: where the +x hand is; other: the -x hand"""
    u = H / 1250
    hip = (330 if kneel else 600) * u
    sh = hip + 385 * u
    hd = sh + 150 * u
    X = lambda x, y, z: (x * u, y * u, z)
    other = other or X(-165, -40, hip - 10 * u)

    def limb(s, h):
        s, h = np.array(s, float), np.array(h, float)
        return tuple(float(v) for v in s + (h - s) * 0.52)
    A0, B0 = X(105, 0, sh - 25 * u), X(-105, 0, sh - 25 * u)
    if kneel:
        legs = lambda: (capsule(X(60, 0, hip), X(65, -230, hip - 10 * u), 58 * u, 48 * u) + capsule(X(65, -230, hip - 10 * u), X(65, -215, 60 * u), 47 * u, 38 * u)
                        + capsule(X(-60, 0, hip), X(-62, -60, 60 * u), 58 * u, 50 * u) + capsule(X(-62, -60, 60 * u), X(-62, 230, 50 * u), 47 * u, 36 * u))
        shoes = lambda: capsule(X(65, -215, 32 * u), X(66, -300, 28 * u), 36 * u, 32 * u) + capsule(X(-62, 270, 60 * u), X(-62, 290, 36 * u), 34 * u, 30 * u)
    else:
        legs = lambda: capsule(X(58, 0, hip), X(66, 0, 90 * u), 62 * u, 42 * u) + capsule(X(-58, 0, hip), X(-66, 0, 90 * u), 62 * u, 42 * u)
        shoes = lambda: capsule(X(66, 15, 38 * u), X(68, -75, 34 * u), 40 * u, 36 * u) + capsule(X(-66, 15, 38 * u), X(-68, -75, 34 * u), 40 * u, 36 * u)
    P.add(key + "_shoes", shoes, C.INK if key == "adult" else "#5a6270", id=None, **SOFT)
    P.add(key + "_legs", legs, trousers, id=None, **SOFT)
    P.add(key + "_shirt", lambda: capsule(X(50, 0, hip + 30 * u), X(42, 0, sh - 30 * u), 88 * u, 76 * u) + capsule(X(-50, 0, hip + 30 * u), X(-42, 0, sh - 30 * u), 88 * u, 76 * u)
          + capsule(X(0, 0, hip + 30 * u), X(0, 0, sh - 30 * u), 90 * u, 80 * u) + capsule(A0, limb(A0, arm), 46 * u, 40 * u) + capsule(B0, limb(B0, other), 46 * u, 40 * u), shirt, id=None, **SOFT)
    P.add(key + "_skin", lambda: capsule(limb(A0, arm), arm, 32 * u, 28 * u) + ball(arm, 40 * u) + capsule(limb(B0, other), other, 32 * u, 28 * u) + ball(other, 40 * u)
          + capsule(X(0, 0, sh), X(0, 0, hd), 40 * u) + ball(X(0, 0, hd), 108 * u) + ball(X(0, -108, hd - 8 * u), 17 * u)
          + ball(X(108, 0, hd - 5 * u), 22 * u) + ball(X(-108, 0, hd - 5 * u), 22 * u), skin, id=None, **SOFT)
    P.add(key + "_hair", lambda: ball(X(0, 24, hd + 22 * u), 106 * u), hair, id=None, **SOFT)
    P.add(key + "_eyes", lambda: ball(X(44, -91, hd + 8 * u), 15 * u) + ball(X(-44, -91, hd + 8 * u), 15 * u), C.INK, id=None, **SOFT)
    return arm


BITS = ("shoes", "legs", "shirt", "skin", "hair", "eyes")
CH = dict(shirt=C.LEAF, trousers="#7d8fb3", skin=C.SKIN_CHILD, hair="#7a4a2b")
HAND = person("child", 1250, arm=(520, 70, 900), **CH)
HIGH = person("high", 1250, arm=(330, 50, 1370), **CH)
LOW = person("low", 1250, arm=(430, 150, 330), kneel=True, **CH)
person("adult", 1700, shirt=C.SKY, trousers="#5b6472", skin=C.SKIN, hair="#2b2422", arm=(230, -300, 1130), other=(-190, -60, 780))
P.add("phone", lambda: C.block(75, 10, 150), C.INK, id=None)
P.add("wall", lambda: C.block(2500, 220, 1700), "#d9a48b", id=None)
P.add("cap", lambda: C.block(2560, 280, 70), C.GREY, id=None)


def put(sc, key, at=(0, 0, 0), rz=0.0, hand=None, spin=0.0):
    """a person, with the device in the +x hand when `hand` is given; returns the world point of the rotor's middle"""
    its = [sc.put(f"{key}_{b}", at=at, rz=rz) for b in BITS]
    if not hand:
        return None
    p = its[0].pt(hand)
    base = (p[0], p[1], p[2] - (N["ga"] + N["gb"]) / 2)
    device(sc, at=base, rz=spin)
    return base[0], base[1], base[2] + N["lift"] + 28


# ---------------------------------------------------------------- flat drawing
def wind(x, y, L=17.0, w=5.2, op=1.0, tilt=0.0):
    """a broad pale wind arrow, from left to right (only the wind is drawn like this)"""
    h, n = w * 1.15, w * 0.42
    return (f'<path transform="rotate({-tilt} {x:.2f} {y:.2f})" d="M{x:.2f},{y - n:.2f}q{L * .25:.2f},{-w * .28:.2f} {L * .45:.2f},0t{L * .55 - h * .9:.2f},0v{-(h * .75 - n):.2f}l{h * .95:.2f},{h * .75:.2f}l{-h * .95:.2f},{h * .75:.2f}'
            f'v{-(h * .75 - n):.2f}q{-(L * .55 - h * .9) / 2:.2f},{w * .28:.2f} {-(L * .55 - h * .9):.2f},0t{-L * .45:.2f},0Z" fill="{WIND}" stroke="{C.WATER_LINE}" stroke-width="0.4" stroke-linejoin="round" fill-opacity="{op}"/>')


def ground(fr, z=0.0, col="#cfe3b8"):
    """grass up to a horizon behind the feet; drawn under everything"""
    w, h = PIC.w, PIC.h
    y = fr.w((0, 900, z))[1]
    y = min(y, fr.w((0, 0, z))[1] - 6)
    return (f'<rect x="0" y="0" width="{w}" height="{h}" fill="#e6f1fa"/>'
            f'<path d="M0,{y + 1.5:.2f}Q{w * .25:.2f},{y - 2.5:.2f} {w * .5:.2f},{y:.2f}T{w:.2f},{y - .5:.2f}V{h}H0Z" fill="{col}" stroke="{C.INK}" stroke-width="0.3"/>')


def qmark(x, y, r=4.6):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.6"/>' + C.text(x, y + r * 0.5, "?", r * 1.45, weight=900))


def tree(x, y, s, bend, leaves):
    """trunk and crown, with loose leaves blown to the right; bend: how far the top is pushed over (mm)"""
    T = lambda u, v: (x + s * u + bend * (max(v, 0) / 24) ** 1.6, y - s * v)
    pt = lambda u, v: "%.2f,%.2f" % T(u, v)
    o = f'<path d="M{pt(-1.6, 0)}Q{pt(-1.2, 7)} {pt(-1, 14)}L{pt(1, 14)}Q{pt(1.2, 7)} {pt(1.6, 0)}Z" fill="#8a6244" stroke="{C.INK}" stroke-width="0.4"/>'
    for a, b in (((0, 9), (-7, 19)), ((0, 11), (7, 20)), ((0, 12), (0, 23))):
        o += f'<path d="M{pt(*a)}L{pt(*b)}" stroke="{C.INK}" stroke-width="{1.7 * s:.2f}" stroke-linecap="round"/><path d="M{pt(*a)}L{pt(*b)}" stroke="#8a6244" stroke-width="{1.7 * s - .8:.2f}" stroke-linecap="round"/>'
    for u, v in ((-9, 17), (-7, 21), (-3.5, 24), (0.5, 26), (4.5, 23.5), (8, 21), (9.5, 17.5), (-4, 18.5), (4, 18.5), (0, 21.5)):
        X, Y = T(u, v)
        tilt = -90 + min(90, bend * 9)
        o += f'<g transform="translate({X:.2f},{Y:.2f}) rotate({-tilt + (u * 3 if bend < 1 else 0) - 90 + (90 if bend >= 1 else 90):.1f})"><path d="M0,0Q{1.9 * s:.2f},{-2.0 * s:.2f} {4.6 * s:.2f},0Q{1.9 * s:.2f},{2.0 * s:.2f} 0,0Z" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.3"/></g>'
    for dx, dy in leaves:
        o += f'<path d="M{x + dx:.2f},{y - dy:.2f}q1.7,-1.6 3.6,0q-1.8,1.4 -3.6,0Z" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.3"/>'
    return o


def clock(x, y, r, a, txt):
    """a stopwatch: the first `a` parts of the dial are filled"""
    X = lambda f, q: (x + q * math.sin(2 * math.pi * f), y - q * math.cos(2 * math.pi * f))
    p = X(a, r * .86)
    o = f'<rect x="{x - 1.4}" y="{y - r - 3}" width="2.8" height="3.4" rx="0.7" fill="{C.GREY}" stroke="{C.INK}" stroke-width="0.4"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{C.INK}" stroke-width="0.8"/>'
    o += f'<path d="M{x},{y}V{y - r * .86:.2f}A{r * .86:.2f},{r * .86:.2f} 0 {int(a > .5)} 1 {p[0]:.2f},{p[1]:.2f}Z" fill="#ffd98a" stroke="{C.INK}" stroke-width="0.35"/>'
    for i in range(12):
        q0, q1 = X(i / 12, r * .86), X(i / 12, r * .95)
        o += f'<path d="M{q0[0]:.2f},{q0[1]:.2f}L{q1[0]:.2f},{q1[1]:.2f}" stroke="{C.INK}" stroke-width="0.4"/>'
    return o + C.label(x, y + r * .55, txt)


FIG = {}


def roof(i, y, dx):
    """rotor frame: a point on the roof of cup i (1 to 4), y mm behind the mouth, dx mm beside the roof edge (minus: towards the hub)"""
    z = N["mz"] + N["rise"] * y / N["dep"] + N["mh"] * (1 - y / N["dep"]) + N["wall"] - abs(dx) + 0.2
    x, y = N["r"] + dx, y
    for _ in range(i - 1):
        x, y = -y, x
    return x, y, z




def fig(f):
    FIG[f.__name__.replace("_", "-")] = f
    return f


def want(n):
    return not ONLY or n in ONLY


def picture(name, alt, **k):
    global PIC
    PIC = C.Picture(name, alt, **k)
    return PIC


NOANS = "the rotor stands still; nothing shows which side goes first"


# ================================================================ page 1
@fig
def hero():
    sc = C.Scene(P)
    h, r = device(sc, rz=20)
    p = picture("hero", "A child's hand holds a blue handle under its wide disc. On top hangs a yellow rotor with four pointed cups; one cup carries a purple paper strip.",
                size=(174, 82), page=1, kind="cover", shows_answer=False, hides=NOANS)
    fr = p.scene(sc, VIEW, room=(1.5, 22, -3, 22))
    y = 62
    bg = f'<rect width="174" height="82" fill="#e6f1fa"/>'
    for cx, cy, k in ((30, 16, 1.0), (146, 13, 1.1)):
        bg += f'<g transform="translate({cx},{cy}) scale({k})"><path d="M-13,5a5,5 0 0 1 1,-9.5a7.5,7.5 0 0 1 14,-1.5a5.5,5.5 0 0 1 9,5a3.2,3.2 0 0 1 0,6Z" fill="#fff" stroke="{C.INK}" stroke-width="0.35"/></g>'
    bg += f'<path d="M0,{y - 6}Q40,{y - 18} 90,{y - 8}T174,{y - 12}V82H0Z" fill="#b9d79c" stroke="{C.INK}" stroke-width="0.4"/><path d="M0,{y + 6}Q60,{y - 5} 120,{y + 3}T174,{y}V82H0Z" fill="#cfe3b8" stroke="{C.INK}" stroke-width="0.4"/>'
    bg += tree(26, y + 9, 1.3, 4.5, ((20, 36), (25, 27), (21, 16)))
    bg += tree(150, y + 5, 1.05, 3.6, ((13, 31), (16, 20)))
    p.under.insert(0, bg)
    p.add(fist(fr, h.feat("grip"), side=1))
    p.save(man)


@fig
def parts():
    sc = C.Scene(P)
    r = sc.put("rotor", rz=20, at=(0, 0, 150))
    h = sc.put("handle", at=(28, 0, -62))
    p = picture("parts", "The two printed parts with their names: the rotor with four cups, and the handle.", size=(94, 83), page=1, kind="bom", shows_answer=False, hides=NOANS)
    fr = p.scene(sc, VIEW, room=(8, 5, 0, 5))
    p.pointer(fr, 80, 40, "open side", r.pt((4, -54, 22)))
    p.pointer(fr, 17, 46, "pointed back", r.pt(roof(2, 33, -2.5)))
    p.pointer(fr, 13, 6, "4 cups", r.pt(roof(2, 14, -8)))
    p.pointer(fr, 47, 6, "hub", r.pt((0, 0, 43.4)))
    p.pointer(fr, 27, 57, "tip", h.feat("nib"))
    p.pointer(fr, 23, 68, "wide disc", h.pt((-22, -12, 104)))
    p.pointer(fr, 27, 78, "grip", h.pt((-3, -8.5, 50)))
    p.add(C.boxed(80, 68, "handle", fill="#dbe8f6"), C.boxed(82, 6, "rotor", fill="#fbeac2"))
    p.save(man)


# ================================================================ pages 2 and 3
@fig
def adult_fit():
    sc = C.Scene(P)
    h, _ = device(sc, rotor=False)
    tip = (0, 0, N["tip"])
    for n in ("pencil", "lead", "wood"):
        sc.put(n, at=(1.0, -0.4, N["tip"] + 0.1), tilt=[("y", 48), ("x", 8)])
    p = picture("adult-fit", "Left: a pencil rubs its lead on the small round tip of the handle. Right: the rotor hangs on the upright handle.", size=(78, 52), page=2, kind="inset",
                state=["handle", "rotor"], shows_answer=False, hides=NOANS)
    fr = p.scene(sc, (12, -20), crop=((8, 0, N["tip"] - 9), 34))
    p.add(f'<rect x="41" y="0" width="37" height="52" fill="{C.BG}"/>')
    s2 = C.Scene(P)
    h2, r2 = device(s2, rz=20, marked=False)
    f2 = p.scene(s2, VIEW, box=(42.5, 1.5, 34, 52))
    p.over.append(p.under.pop())
    p.add(f'<path d="M41,0V52" stroke="{C.INK}" stroke-width="0.6"/>', fist(f2, h2.feat("grip"), side=1, cuff=C.GROWN, drop=0.2))
    p.pointer(fr, 13, 6.5, "round tip", h.pt((-0.75, -0.6, N["tip"] - 0.5)))
    p.save(man)


@fig
def adult_day():
    p = picture("adult-day", "Three trees. Leaves hang still: too little wind. Leaves and small twigs move: good. Big branches move: go inside.", size=(78, 52), page=2, kind="inset",
                state=[], shows_answer=False, hides="no rotor drawn", no_new_parts_reason="weather only")
    o = f'<rect width="78" height="52" fill="#e6f1fa"/><rect y="39" width="78" height="13" fill="#fff"/><path d="M0,39H78M24,0V52M49,0V52" stroke="{C.INK}" stroke-width="0.5"/>'
    o += tree(12, 39, 1.0, 0, ()) + tree(35, 39, 1.0, 2.6, ((9, 31), (10, 7))) + tree(57, 39, 1.0, 8, ((13, 7), (11, 33)))
    for x, a, b, ok in ((12, "leaves", "hang still", 0), (36.5, "small twigs", "move", 1), (63.5, "big branches", "move: inside!", 0)):
        o += C.text(x, 44.3, a) + C.text(x, 49.1, b)
        o += C.tick(x - 8.6, 5.4) if ok else C.cross(x - 8.6, 5.4)
    p.add(o)
    p.save(man)


def wall_at(sc, y=-600, x=-560):
    sc.put("wall", at=(x, y, 0))
    sc.put("cap", at=(x, y, 1700))


@fig
def adult_hold():
    sc = C.Scene(P)
    h, r = device(sc, rz=20)
    p = picture("adult-hold", "A hand holds the grip under the wide disc, well below the cups.", size=(78, 66), page=3, kind="inset", state=["rotor", "handle"], shows_answer=False, hides=NOANS)
    fr = p.scene(sc, VIEW, room=(0, 14, 0, 14))
    p.add(fist(fr, h.feat("grip"), side=1, drop=0.35))
    p.pointer(fr, 13, 33, "wide disc", h.pt((-21, -12, 104)))
    p.add(C.boxed(14, 51, "hand here"), C.arrow(25.4, 51, fr.w(h.feat("grip"))[0] - 6.4, 51, 0.9, 2.8))
    p.save(man)


@fig
def adult_place():
    sc = C.Scene(P)
    wall_at(sc)
    put(sc, "child", hand=HAND, spin=20)
    put(sc, "child", at=(0, -4600, 0), hand=HAND, spin=20)
    p = picture("adult-place", "A child stands close behind a wall. The open spot is well away from the wall, on the windy side: there another child stands in the wind.", size=(78, 50), page=2, kind="inset",
                shows_answer=False, hides=NOANS)
    fr = p.scene(sc, OUT, room=(3, 3, 13, 9))
    p.under.insert(0, ground(fr))
    p.add(wind(3, 6.5, 20), wind(27, 6.5, 20))
    x0, x1 = fr.w((0, -4600, 0))[0], fr.w((0, 0, 0))[0]
    p.add(C.boxed(max(x0, 12.5), 45.5, "open spot"), C.boxed(min(x1, 57), 45.5, "behind the wall"))
    p.save(man)


# ================================================================ page 4: build it
@fig
def step_1():
    sc = C.Scene(P)
    r = sc.put("rotor", rz=20)
    sc.put("strip", rz=20)
    sc.put("tape", rz=20)
    p = picture("step-1", "The rotor lies on the table. A purple paper strip is folded over the roof edge of one cup and taped down on both sides.", size=(84, 50), page=4, kind="build", step=1,
                state=["rotor"], new=[("rotor", 1), ("strip", 1)], shows_answer=False, hides=NOANS)
    fr = p.scene(sc, (30, VIEW[1]), room=(8, 20, 0, 0))
    top = r.pt((54, 4, 56.5))
    a = fr.w(top)
    p.arrow(fr, (a[0], a[1] - 9), top, "rotor.roof_1", short=0.6)
    z = p.zoom(None, r.pt((54, 10, 43)), 29, (69, 35.2), 13.2, sc=sc, view=(48, 20))
    p.pointer(None, 74, 16.6, "tape", z.w(r.pt((54 + 21, 11, 36))))
    p.save(man)


@fig
def step_2():
    sc = C.Scene(P)
    h, r = device(sc, rz=110, lift=66)                       # turned a quarter: the hand does not hide the paper strip
    p = picture("step-2", "One hand holds the handle upright under the wide disc. The other hand lowers the rotor on to the tip.", size=(84, 50), page=4, kind="build", step=2,
                state=["rotor", "handle"], new=[("handle", 1)], chips_at="right", shows_answer=False, hides=NOANS)
    fr = p.scene(sc, VIEW, room=(-1, 24, -9, -3))
    p.add(fist(fr, h.feat("grip"), side=1, drop=0.1))
    t = fr.w(r.feat("hub_top"))
    p.add(C.hand(t[0], t[1] - .4, 1.15, ang=62))
    n = fr.w((0, 0, N["tip"]))
    q = fr.w((0, 0, N["lift"] + 66))
    p.arrow(fr, (q[0], n[1] - 8.0), (0, 0, N["tip"]), "handle.nib", short=0.4, w=0.9, hs=2.8)
    s2 = C.Scene(P)
    h2, r2 = device(s2, rz=0, marked=False)
    s2.cut((0, 0, 0), (0, -1, 0))
    p.zoom(None, (0, 0, N["tip"] - 14), 27, (69, 35.2), 13.2, sc=s2, view=(0, 0), ring=False)
    p.add(C.label(69, 19.6, "look inside"))
    p.save(man)


def guess(name, alt, arrows, q=False):
    sc = C.Scene(P)
    c = sc.put("cup")
    p = picture(name, alt, size=(56, 26), page=4, kind="guess", state=[], drawn=[], shows_answer=False, hides="all three guesses are drawn alike: a cup and an arrow or a question mark")
    fr = p.scene(sc, (12, 68), room=(4, 15, 4, 15))
    m, b = fr.w(c.pt((0, 0, 0))), fr.w(c.pt((0, 37.5, 11.2)))
    for a in arrows:
        x0, y0 = (m[0] - 5.5, m[1]) if a < 0 else (b[0] + 1.5, m[1])
        p.add(C.arrow(x0, y0, x0 + a * 11, y0, 2.0, 5.5))
    if q:
        p.add(qmark((m[0] + b[0]) / 2 - 1, 6.0, 4.2))
    p.save(man)


@fig
def guess_a():
    guess("guess-a", "A cup with an arrow out of its open side: open side first.", (-1,))


@fig
def guess_b():
    guess("guess-b", "A cup with an arrow out of its pointed back: pointed side first.", (1,))


@fig
def guess_c():
    guess("guess-c", "A cup with an arrow on each side and a question mark: it changes.", (-1, 1), True)


# ================================================================ page 5: try it
def outdoors(name, alt, step, rz, size=(84, 57), spin=20, room=(0, 2, 0, 16), winds=(), zoom=None, wall=False, adult=None, key="child", hand=HAND, page=5, view=OUT, tilt=0, **k):
    sc = C.Scene(P)
    if wall:
        wall_at(sc)
    c = put(sc, key, rz=rz, hand=hand, spin=spin)
    if adult:
        put(sc, "adult", at=adult[0], rz=adult[1])
        ph = sc.items[-1].pt((230 , -335, 1100))
        sc.put("phone", at=ph, rz=adult[1])
    p = picture(name, alt, size=size, page=page, kind="try", state=["rotor", "handle"], shows_answer=False, hides=NOANS, no_new_parts_reason="same device", **({"step": step} if step else {}), **({"drawn": ["rotor", "handle"]} if zoom else {}), **k)
    fr = p.scene(sc, view, room=room)
    p.under.insert(0, ground(fr))
    for w in winds:
        p.under.insert(1, wind(*w, tilt=tilt))
    if zoom:
        p.zoom(fr, c, 98, zoom[:2], zoom[2], ring=True)
        if len(zoom) > 3:
            p.add(qmark(zoom[0] + zoom[2] * .78, zoom[1] - zoom[2] * .78, 4.0))
    return p, fr, c


@fig
def step_3():
    p, fr, c = outdoors("step-3", "A child stands on open grass. The wind blows in the child's face. The child holds the handle out to the side. A close-up shows the rotor with a question mark.", 3, 0,
                        size=(84, 49), room=(1, 32, 3, 10), winds=((2, 17, 14), (2, 38, 14)), zoom=(67.5, 23, 14.5, 1), view=SIDE, spin=80, tilt=14)
    p.add(C.label(9.5, 26.5, "wind"))
    p.save(man)


@fig
def step_4():
    p, fr, c = outdoors("step-4", "The child has turned right round. The wind now blows on the child's back. The handle is held out to the side again. A close-up shows the rotor with a question mark.", 4, 180,
                        size=(84, 49), room=(1, 32, 3, 10), winds=((2, 17, 14), (2, 38, 14)), zoom=(67.5, 23, 14.5, 1), view=SIDE, spin=80, tilt=14)
    p.add(C.label(9.5, 26.5, "wind"))
    f = [fr.w(C._ring((0, 0, 0), 330, a)) for a in range(200, 401, 5)]
    p.add(C.poly_arrow(f))
    p.save(man)


@fig
def step_5():
    p, fr, c = outdoors("step-5", "The child stands close behind a wall and holds the handle out to the side. The wind blows over the wall.", 5, 0, size=(56, 44), room=(9, 15, 0, 1), wall=True, spin=114, zoom=(45.6, 21, 8.6))
    p.add(wind(2, 5.5, 16), wind(26, 5.5, 16))
    p.save(man)


@fig
def step_6():
    sc = C.Scene(P)
    h, r = device(sc, rz=20)
    p = picture("step-6", "First wait while the grown-up counts to 20. Then count the marked cup for 10 seconds.", size=(56, 44), page=5, kind="try", step=6, state=["rotor", "handle"], shows_answer=False,
                hides=NOANS, no_new_parts_reason="same device")
    fr = p.scene(sc, VIEW, room=(0, 20, -5, -1))
    p.add(fist(fr, h.feat("grip"), side=1, drop=0.9))
    p.add(C.boxed(43, 7, "wait: 20"), C.arrow(43, 11, 43, 17, .9, 2.8), clock(43, 29, 8.2, 1 / 6, "10 s"))
    p.save(man)


@fig
def step_7():
    p, fr, c = outdoors("step-7", "The child stands in the open wind and holds the handle out to the side. The grown-up stands on the other side of the child, away from the rotor, and times.", 7, 0, size=(56, 44), room=(9, 6, 2, 2),
                        winds=((2, 15, 12), (2, 32, 12)), adult=((-1100, 500, 0), 0), view=SIDE, spin=80, zoom=(46, 11, 9), tilt=14)
    p.save(man)


# ================================================================ page 6
@fig
def answer():
    sc = C.Scene(P)
    h, r = device(sc, rz=20)
    p = picture("answer", "The rotor turns with the pointed backs of the cups in front.", size=(76, 36), page=6, kind="science", state=["rotor", "handle"], shows_answer=True)
    fr = p.scene(sc, (40, -28), crop=((21, 12, N["lift"] + 25), 138))
    p.pointer(fr, 60, 5.2, "pointed back", r.pt(roof(4, 33, 2.5)))
    p.turn(fr, (0, 0, N["lift"] + 26), 104, -56, -24, "the way it turns", w=1.6, hs=4.6)
    p.turn(fr, (0, 0, N["lift"] + 26), 104, 122, 154, "the way it turns", w=1.6, hs=4.6)
    p.save(man)


@fig
def science():
    sc = C.Scene(P)
    r = sc.put("rotor")
    sc.cut((0, 0, N["mz"]), (0, 0, 1))
    p = picture("science", "The rotor from above, cut open. On the right the wind is caught in an open side and pushes hard. On the left it slips past a pointed back and pushes less.", size=(70, 50), page=6,
                kind="science", shows_answer=True)
    fr = p.scene(sc, (90, 0), room=(-1, 14, 6, 14))
    up = lambda x, y0, y1, bend=0: C.poly_arrow([(x, y0), (x, y1)], 1.5, 3.6, C.WATER_LINE)
    a, b = fr.w((54, -2, 29)), fr.w((-54, -30, 29))
    for x in (41, 55, 69):                                   # they end in the mouth, in front of the inner walls
        q = fr.w((x, 1, 29))
        p.add(C.poly_arrow([(q[0], q[1] + 11), (q[0], q[1])], 1.0, 2.8, C.WATER_LINE))
    B = lambda q, t: tuple(sum(c * v[k] for c, v in zip(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3), q)) for k in (0, 1))
    for sg in (-1, 1):
        x, y = b
        q = [(x + sg * 1.4, y + 10), (x + sg * 1.6, y + 1), (x + sg * 9.8, y - 1), (x + sg * 9.6, y - 11)]
        p.add(C.poly_arrow([B(q, t / 30) for t in range(31)], 1.0, 2.8, C.WATER_LINE))
    p.turn(fr, (0, 0, 29), 92, 22, 58, "rotor.back_1", w=1.6, hs=4.4)
    p.add(C.label(54.5, 46.6, "wind is caught"), C.label(16.5, 46.6, "wind slips past"), f'<rect x="1.2" y="1.6" width="25" height="11" rx="1.4" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.5"/>',
          C.text(13.7, 6.2, "from above,"), C.text(13.7, 11, "cut open"))
    p.save(man)


@fig
def heights():
    p = picture("heights", "Two pictures. Left: the child holds the handle as high as it can reach. Right: the child kneels and holds the handle at knee height.", size=(46, 42), page=6, kind="try",
                state=["rotor", "handle"], shows_answer=False, hides=NOANS, no_new_parts_reason="same device")
    for i, (key, hand) in enumerate((("high", HIGH), ("low", LOW))):
        sc = C.Scene(P)
        put(sc, key, hand=hand, spin=20)
        pr = C.Proj(sc, OUT)
        k = 42 / 1950
        x0 = 23 * i
        cx = pr.p((90, 0, 0))[0]
        yb = pr.p((0, 0, 0))[1]
        ys = sorted([pr.p((0, 0, 0))[1], pr.p((0, 0, 1000))[1]])
        up = pr.p((0, 0, 1000))[1] - yb
        w = 23 / k
        reg = (cx - w / 2, yb - 150, cx + w / 2, yb - 150 + 42 / k) if up > 0 else (cx - w / 2, yb + 150 - 42 / k, cx + w / 2, yb + 150)
        fr = C.Frame(pr, reg, (x0, 0, 23, 42))
        p.parts = P
        p.frames.append(fr)
        y = fr.w((0, 0, 0))[1] - 7
        p.under.append(f'<rect x="{x0}" width="23" height="42" fill="#e6f1fa"/><rect x="{x0}" y="{y:.2f}" width="23" height="30" fill="#cfe3b8" stroke="{C.INK}" stroke-width="0.3"/>' + fr.draw())
    p.add(f'<path d="M23,0V42" stroke="{C.INK}" stroke-width="0.6"/>', C.boxed(6.8, 4.6, "high"), C.boxed(29.2, 4.6, "low"))
    p.save(man)


PIC = None
if __name__ == "__main__":
    for n, f in FIG.items():
        if want(n):
            f()
            print("ok", n)
    if not ONLY:
        man.write()
