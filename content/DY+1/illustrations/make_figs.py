#!/usr/bin/env python3
"""The pictures of the card DY+1 "Two Paths to the Target", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/DY+1/illustrations/make_figs.py [name ...]
World frame = the CAD's: x down the lane (x = 0 the launch line), +y on the left seen from behind, z up. Straw, rocket, tents and
the lying child are simple shapes to scale, posed with the numbers of cad/dy_1.py and cad/oracle.json. The two paths of page 6 come from
experiments/DY+1/model.py. No picture before page 6 shows a flight path, a distance or the middle markers of two holes.
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

INK = C.INK
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("DY+1")
M = P.cad("experiments/DY+1/cad/dy_plus_1.py")
O = json.load(open(os.path.join(ROOT, "experiments", "DY+1", "cad", "oracle.json"), encoding="utf-8"))
N = P.num("dims", lambda: {k: float(getattr(M.D, k)) for k in ("HOLE_BACK_X", "HOLE_BACK_Z", "HOLE_L", "STRAW_FRONT", "ROCKET_L", "FOOT_X", "FOOT_Y", "FOOT_T", "KNOB_D", "KNOB_H", "FORMER_D", "FORMER_FREE", "MARK_DEPTH")})
Y = {30: 30.0, 60: 0.0, 80: -30.0}
PAPER_C, TAPE, STRAW, WOOD = "#ffffff", "#f4c542", C.CORAL, "#ead9bd"

ARROW_FEAT = (-16.0, -15.0, 3.0)          # features.json "arrow": cut in the foot, in front of the cross wall
# Seen from behind, a web hides all but a scrap of the foot's arrow: "launcher" inks the numbers only, "launcher_a" the arrow too (step 5 shows it whole).
P.add("launcher", lambda: M.launcher(), C.SKY, marks=[lambda n, c: n[2] > 0.99 and abs(c[2] - 2.2) < 0.05 and c[0] < -45], halo=C.PAPER)
P.add("launcher_a", lambda: M.launcher(), C.SKY, id="launcher", label="launcher", marks=[N["FOOT_T"] - N["MARK_DEPTH"]], halo=C.PAPER)
P.add("former", lambda: M.former(), C.PLUM)

# ---------------------------------------------------------------- household things, simple and to scale
STRAW_D, ARM = 6.0, 40.0


def _tube(pts, d, bend):
    """a round tube along a line with one rounded corner, in the x-z plane"""
    from build123d import BuildLine, BuildSketch, BuildPart, Polyline, FilletPolyline, Plane, Circle, sweep, Vector
    with BuildPart() as p:
        with BuildLine() as l:
            FilletPolyline(*pts, radius=bend)
        t = l.line ^ 0
        with BuildSketch(Plane(origin=l.line @ 0, z_dir=l.line % 0)):
            Circle(d / 2)
        sweep()
    return p.part


MOUTH = {30: (-90, 0, 90), 60: (-90, 0, 90), 80: (-90, 0, 80)}


def corner(a):
    t = math.radians(a)
    return (-40 - 9 * math.cos(t), 0, 100 - 9 * math.sin(t))


def straw_solid(a, far=130.0):
    """the bent straw in hole a: from its tip (far = mm in front of the hole's back end) to the bend just behind the hole, then the short end back to the mouth"""
    t = math.radians(a)
    return _tube([(-40 + far * math.cos(t), 0, 100 + far * math.sin(t)), corner(a), MOUTH[a]], STRAW_D, 7.0)


def name_tape(a):
    """a tape round the short end, clear of the lips"""
    from build123d import Plane, Circle, extrude
    b, m = corner(a), MOUTH[a]
    d = [m[i] - b[i] for i in range(3)]
    L = math.hypot(*d)
    d = [v / L for v in d]
    o = [b[i] + d[i] * (L - 25) for i in range(3)]
    return extrude(Plane(origin=o, z_dir=d) * Circle(STRAW_D / 2 + 0.6), 11)


for _a in (30, 60, 80):
    P.add(f"straw_{_a}", (lambda a: lambda: straw_solid(a))(_a), STRAW, id=None, label="straw")
    P.add(f"straw_{_a}r", (lambda a: lambda: straw_solid(a, 116.0))(_a), STRAW, id=None, label="straw")      # its tip is inside a rocket
    P.add(f"name_{_a}", (lambda a: lambda: name_tape(a))(_a), TAPE, id=None)


def rocket_paper():
    """the paper: a tube 70 mm long, pressed flat towards the nose; tail at z = 0, nose at z = 85"""
    from build123d import Circle, Cylinder, Align, Plane, Rectangle, loft, Sketch
    lo = (Align.CENTER, Align.CENTER, Align.MIN)
    body = Cylinder(3.95, 68, align=lo) - Cylinder(3.7, 60, align=lo)
    return body + loft([Plane.XY.offset(68) * Circle(3.95), Plane.XY.offset(76) * Rectangle(3.4, 11.6)])


def rocket_nose():
    from build123d import Box, Pos, Align, fillet, Axis
    b = Pos(0, 0, 75) * Box(4.6, 12.6, 10, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return fillet(b.edges().filter_by(Axis.X).group_by(Axis.Z)[-1], 2.5)


def fin(side):
    from build123d import Polygon, Plane, extrude
    pts = [(3.6, 1), (3.6, 27), (8, 25), (13, 13), (13, 1)]
    return extrude(Plane.YZ.offset(-0.4) * Polygon(*[(side * u, v) for u, v in pts], align=None), 0.8)


P.add("r_paper", rocket_paper, PAPER_C, id=None, label="rocket")
P.add("r_nose", rocket_nose, TAPE, id=None)
P.add("r_fin1", lambda: fin(1), TAPE, id=None)
P.add("r_fin2", lambda: fin(-1), TAPE, id=None)


def _seam():
    from build123d import Box, Pos, Align
    return Pos(-3.9, 0, 6) * Box(0.7, 3.4, 58, align=(Align.CENTER, Align.CENTER, Align.MIN))


P.add("r_seam", _seam, TAPE, id=None)
P.add("line", lambda: C.block(19, 420, 0.4), TAPE, id=None)


def rocket(sc, at, tilt=(), rz=0.0, nose=True, fins=2):
    its = [sc.put("r_paper", at=at, tilt=tilt, rz=rz), sc.put("r_seam", at=at, tilt=tilt, rz=rz)]
    if nose:
        its.append(sc.put("r_nose", at=at, tilt=tilt, rz=rz))
    for i in range(fins):
        its.append(sc.put(f"r_fin{i + 1}", at=at, tilt=tilt, rz=rz))
    return its


def on_straw(sc, a, back=0.0):
    """the rocket on the straw of hole a; back: that far short of its place, up the axis"""
    t = math.radians(a)
    d = 130 - 85 + back
    return rocket(sc, (-40 + d * math.cos(t), Y[a], 100 + d * math.sin(t)), [("y", 90 - a)])


def straw(sc, a, rk=False, at=None, tilt=(), rz=0.0):
    at = at or (0, Y[a], 0)
    s = sc.put(f"straw_{a}" + ("r" if rk else ""), at=at, tilt=tilt, rz=rz)
    sc.put(f"name_{a}", at=at, tilt=tilt, rz=rz)
    return s


def launch(sc, a=None, rk=False, line=True):
    L = sc.put("launcher")
    if line:
        sc.put("line", at=(0, 0, -0.5))
    s = straw(sc, a, rk) if a else None
    return L, s, (on_straw(sc, a) if rk else None)


# ---------------------------------------------------------------- a marker: half a sheet of A4 folded into a tent, 148 mm wide, 105 mm slope
TB, TH = 42.0, 96.2


def _tent():
    from build123d import Polygon, Plane, extrude
    k = 1.6
    s = Plane.XZ * Polygon((-TB, 0), (0, TH), (TB, 0), (TB - k, 0), (0, TH - 2.4 * k), (-TB + k, 0), align=None)
    return extrude(s, 74, both=True)


P.add("tent", _tent, PAPER_C, id=None, label="marker")


def tent(sc, x, y=0.0, z=0.0, **k):
    return sc.put("tent", at=(x, y, z), **k)


def number(pic, fr, it, s, mm=78):
    """the number a child writes on a tent: laid on the face that looks back at the launcher"""
    g = math.hypot(TB, TH)
    f = lambda u, v: fr.w(it.pt((-TB + v * TB / g, -u, v * TH / g)))
    o, a, b = f(0, 0), f(1, 0), f(0, 1)
    m = [a[0] - o[0], a[1] - o[1], -(b[0] - o[0]), -(b[1] - o[1])]
    pic.add(f'<g transform="matrix({m[0]:.5f} {m[1]:.5f} {m[2]:.5f} {m[3]:.5f} {o[0]:.3f} {o[1]:.3f})"><text x="0" y="{-(g - mm * 0.72) / 2:.2f}" text-anchor="middle" font-family="{C.FONT}" '
            f'fill="{INK}" font-weight="800" font-size="{mm}">{s}</text></g>')


# ---------------------------------------------------------------- flat drawing: a child lying on the tummy, in profile, to scale
def path(pts, fill="none", w=0.4, stroke=INK, close=True):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + ("Z" if close else "")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def smooth(q, n=8):
    m, out = len(q), []
    for i in range(m):
        a, b, c, d = (q[(i + j) % m] for j in (-1, 0, 1, 2))
        for u in range(n):
            t = u / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out


def limb(pts, w, col, lw):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for c, v in ((INK, w + 2 * lw), (col, w)))


TROUSERS, HAIR = "#3d5a80", "#6b4326"
LIP = (20, -52)                           # the lips, from the eye (mm); the ground is 90 mm under them


def lying(lips, k, hand, ground, lw=0.4, blow=True, back=0.0):
    """a child on the tummy, propped on the elbows, drawn to scale k (paper mm per mm), lips at the paper point `lips` and one hand at the
    paper point `hand`; ground = paper y of the ground under the child. back: the head drawn back that many mm (mouth off the straw). Returns (body, arm)"""
    q = lambda dx, dz: (lips[0] + (dx - LIP[0] - back) * k, lips[1] - (dz - LIP[1]) * k)
    g = LIP[1] - (ground - lips[1]) / k                          # the ground in the same frame
    o = [limb([q(-560, g + 62), q(-930, g + 44), q(-1240, g + 34)], 92 * k, TROUSERS, lw), limb([q(-1250, g + 40), q(-1345, g + 26)], 56 * k, INK, 0.1)]
    torso = smooth([(-128, -58), (-108, -104), (-150, g + 34), (-240, g + 14), (-420, g + 4), (-640, g + 4), (-690, g + 60), (-640, g + 132), (-430, g + 136), (-236, g + 142), (-166, g + 126)])
    neck = [q(-120, -30), q(-172, -62), q(-150, -122), q(-60, -112), q(-24, -76)]
    o += [path(neck, C.SKIN_CHILD, lw), path([q(*p) for p in torso], C.CHILD, lw)]
    head = [(4, 62), (12, 34), (12, 12), (6, 0), (15, -14), (28, -34), (25, -43), (14, -45), (20, -51), (20, -58), (13, -62), (11, -80), (6, -98), (-22, -106), (-62, -90), (-92, -60), (-150, -20),
            (-172, 30), (-160, 84), (-110, 122), (-50, 122), (-12, 98)]
    o.append(path([q(*p) for p in smooth(head, 6)], C.SKIN_CHILD, lw))
    hair = [(10, 66), (-14, 62), (-44, 54), (-56, 20), (-66, -4), (-92, -8), (-104, -52), (-140, -44), (-172, 0), (-184, 50), (-164, 102), (-112, 138), (-48, 136), (-6, 108)]
    o.append(path([q(*p) for p in smooth(hair, 6)], HAIR, lw))
    e = q(-80, -20)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{19 * k:.2f}" fill="{C.SKIN_CHILD}" stroke="{INK}" stroke-width="{lw}"/>')
    e = q(-10, 2)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{max(9 * k, 0.4):.2f}" fill="{INK}"/>')
    o.append(path([q(-24, 25), q(-11, 30), q(4, 26)], w=max(4.5 * k, 0.4), close=False))
    if blow:
        c = q(-22, -52)
        o.append(f'<ellipse cx="{c[0]:.2f}" cy="{c[1]:.2f}" rx="{15 * k:.2f}" ry="{13 * k:.2f}" fill="#e58f78" fill-opacity="0.55"/>')
    else:
        o.append(path([q(17, -55), q(4, -56), q(-8, -50)], w=max(0.4, 4.5 * k), close=False))
    sh, el = q(-190, g + 92), q(-150, g + 26)
    arm = limb([sh, el, hand], 34 * k, C.SKIN_CHILD, lw)
    arm += limb([sh, el, (el[0] + (hand[0] - el[0]) * 0.3, el[1] + (hand[1] - el[1]) * 0.3)], 50 * k, "#8cc4a0", lw)
    return "".join(o), arm


def fingers(at, k, lw=0.36):
    """a hand laid flat on the foot of the launcher, fingers down the lane; at: the paper point of the knuckles"""
    x, y = at
    return limb([(x - 26 * k, y - 5 * k), (x, y - 7 * k)], 30 * k, C.SKIN_CHILD, lw) + "".join(limb([(x, y + (i * 8 - 14) * k), (x + (34 - 4 * abs(i - 1)) * k, y + (i * 8 - 10) * k)], 8.5 * k, C.SKIN_CHILD, lw * 0.8) for i in range(3))


def speech(x, y, s, tail, col=INK):
    """a round speech bubble centred at (x, y); tail: the paper point it comes from"""
    w, h = C.tw(s, 4.2, 800) + 5, 7.6
    d = -1 if tail[0] < x else 1
    bx = min(max(tail[0], x - w / 2 + 5), x + w / 2 - 5)
    yy = y + h / 2 if tail[1] > y else y - h / 2
    t = f"M{bx - 1.8:.2f},{yy:.2f}L{tail[0]:.2f},{tail[1]:.2f}L{bx + 1.8:.2f},{yy:.2f}"
    e = 0.5 if tail[1] > y else -0.5
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h}" rx="3.8" fill="#ffffff" stroke="{col}" stroke-width="0.5"/>'
            f'<path d="{t}" fill="#ffffff" stroke="{col}" stroke-width="0.5" stroke-linejoin="round"/><path d="M{bx - 1.55:.2f},{yy - e:.2f}h3.1v{e * 1.2:.2f}h-3.1z" fill="#ffffff"/>'
            + C.text(x, y + 1.5, s, 4.2, weight=800))


def ground(pic, fr, x0=-3000, z=0.0):
    """grass-grey ground under a side view: drawn first"""
    y = fr.w((0, 300, z))[1]
    pic.under.insert(0, f'<rect x="0" y="{y:.2f}" width="{pic.w}" height="{pic.h - y:.2f}" fill="#e3e8df"/>' + path([(0, y), (pic.w, y)], w=0.4, close=False))


VIEW = (28, -46)                          # the one viewpoint of the launcher in the steps
SIDE = (14, -20)                          # the child behind the launcher
S = (57, 37)                              # page 4
T5 = (57, 32)                             # page 5
REST = {"shows_answer": False}


def side_scene(name, alt, a, size, crop, at_lips=None, rk=True, back=0.0, blow=True, **k):
    """child, launcher, straw in hole a, rocket"""
    sc = C.Scene(P)
    L, s, r = launch(sc, a, rk)
    pic = C.Picture(name, alt, size=size, state=["launcher"], **k)
    fr = pic.scene(sc, SIDE, crop=crop)
    m = MOUTH[a]
    lips = fr.w((m[0] + 6, Y[a], m[2]))
    gy = fr.w((-90, Y[a], 0))[1]
    foot = fr.w(L.pt((-66, -26, 3)))
    body, arm = lying(lips, fr.s, (foot[0] - 20 * fr.s, foot[1] - 6 * fr.s), gy, lw=0.45 if fr.s > 0.2 else 0.36, back=back, blow=blow)
    dev = pic.under.pop()
    pic.under += [body, dev]
    ground(pic, fr)
    pic.add(arm, fingers(foot, fr.s))
    return pic, fr, L, s, r, lips


# ---------------------------------------------------------------- page 1
def hero():
    pic, fr, L, s, r, lips = side_scene("hero", "A child lies on the tummy behind the blue launcher and blows into the short end of a bent straw. One hand holds the launcher's foot. The straw lies in one of three holes. A paper rocket with two tape fins sits on its long end and points up and down the empty lane.",
                                        30, (182, 75), ((-90, 0, 118), 322), page=1, kind="cover", new=[], hides="no flight path, no marker, no landing", **REST)
    pic.pointer(fr, 150, 55, "launcher", L.pt((-39, -31.2, 30)))
    pic.pointer(fr, 156, 34, "paper rocket", r[0].pt((1.2, -3.75, 40)))
    pic.pointer(fr, 113, 11, "your own straw", s.pt((-62, -2.9, 94.8)))
    pic.pointer(fr, 158, 71, "launch line", (4, -75, 0))
    return pic


def flat_straw(sc, x, y, rz=0.0, ghost=False):
    """a bent straw lying on the table (the straw of hole 60, laid on its side)"""
    k = dict(at=(x, y, 3.6), tilt=[("x", 90), ("z", rz)])
    s = sc.put("straw_60", **k)
    sc.put("name_60", **k)
    return s


def parts():
    sc = C.Scene(P)
    a = sc.put("launcher", at=(0, 0, 0))
    b = sc.put("former", at=(-30, -105, 0))
    pic = C.Picture("parts", "The printed parts: one blue launcher with three holes and the numbers 30, 60 and 80 on its foot, and one purple former, a rod on a round knob.", size=(98, 74), page=1, kind="bom",
                    state=["launcher", "former"], hides="the parts only", **REST)
    fr = pic.scene(sc, VIEW, room=(1, 26, 8, 14))
    pic.pointer(fr, 14.4, 38, "launcher ×1", a.pt((-31.2, 15, 50)))
    pic.pointer(fr, 83, 45, "former ×1", b.pt((0, -3.7, 45)))
    pic.pointer(fr, 82, 62, "knob", b.pt((3, -14.6, 6)))
    pic.pointer(fr, 32, 69, "numbers 30, 60, 80", a.pt((-70.5, 0, 3)))
    z = C.Scene(P)
    h = z.put("launcher")
    zf = pic.zoom(None, (-29, 0, 123), 43, (82, 21.5), 14.6, sc=z, view=(60, 90), ring=False)
    for (y, x, zz), u in zip(((30, -14.0, 115.0), (0, -25.0, 126.0), (-30, -34.8, 129.5)), (88, 82, 76)):
        q = zf.w((x, y, zz))                                    # the line ends on the rim of the bore, so that the opening stays in sight
        g = math.hypot(u - q[0], 5.4 - q[1])
        pic.add(C.leader(u, 5.4, q[0] + (u - q[0]) / g * 1.4, q[1] + (5.4 - q[1]) / g * 1.4, dot=False))
    pic.add(C.boxed(82, 5.4, "3 holes"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    L, s, _ = launch(sc, 60, line=False)
    pic = C.Picture("adult-fit", "The test fit: a straw, bent like an L, has gone into the middle hole of the launcher from behind, up to its bend. A grown-up's hand holds the foot. A round close-up shows a thin straw: tape is wrapped round its long end, right in front of the bend, as long as the hole.", size=(80, 60), page=2, kind="inset", state=["launcher"], hides="no rocket, no landing", **REST)
    fr = pic.scene(sc, VIEW, crop=((-6, 0, 88), 178))
    x, y = fr.w(L.pt((-22, -42, 3)))
    pic.add(C.hand(x, y, 0.95, -8, "flat", cuff=C.GROWN))
    push_arrow(pic, fr, L, 60)
    pic.pointer(fr, 12, 9, "long end", s.pt((-2, -3, 165.8)))
    pic.pointer(fr, 10, 31, "bend", s.pt((-45.5, -2.9, 91.8)))
    pic.pointer(fr, 12, 20, "short end", s.pt((-86, -1, 93)))
    z = C.Scene(P)
    for n in ("straw_60", "name_60", "snug"):
        z.put(n, tilt=[("y", 60)])
    g = z.items[2]
    m = lambda d: g.pt((-40 + d * math.cos(math.radians(60)), -3.8, 100 + d * math.sin(math.radians(60))))
    zf = pic.zoom(None, m(12), 26, (64, 26), 13.5, sc=z, view=(16, 0), ring=False)
    q = zf.w(m(15))
    pic.add(C.leader(60.5, 7, *q), C.boxed(60.5, 7, "thin straw: tape"))
    return pic


def adult_paper():
    """flat, to scale: a strip with its sizes; half a sheet and the tent it makes"""
    pic = C.Picture("adult-paper", "Left: a paper strip, 100 mm long and 60 mm wide. Right: a half sheet of paper is folded in the middle and stands like a tent: a marker.", size=(80, 31), page=2, kind="inset", state=[], new=[], hides="no numbers on a distance", **REST)
    k = 0.235
    x, y = 15, 8.6
    pic.add(path([(x, y), (x + 100 * k, y), (x + 100 * k, y + 60 * k), (x, y + 60 * k)], PAPER_C, 0.5))
    pic.add(C.dim(x, y - 3.8, x + 100 * k, y - 3.8, "100 mm"))
    pic.add(C.arrow(x - 3, y + 30 * k, x - 3, y, w=0.6, hs=2.2), C.arrow(x - 3, y + 30 * k, x - 3, y + 60 * k, w=0.6, hs=2.2), C.label(x + 1.6, y + 30 * k + 1.3, "60 mm", anchor="start"))
    pic.add(C.label(x + 50 * k, 28, "strip ×3"))
    sc = C.Scene(P)
    tent(sc, 0)
    fr = pic.scene(sc, VIEW, box=(50, 2, 26, 21))
    pic.add(C.label(63, 28, "marker ×9"))
    return pic


def _wrap(r0, r1, z0, h):
    return lambda: C.cylinder(2 * r1, h, hole=2 * r0).moved(_loc(0, 0, z0))


def _loc(x, y, z):
    from build123d import Location
    return Location((x, y, z))


def _box(x, y, z, at):
    return lambda: C.block(x, y, z).moved(_loc(*at))


P.add("wrap", _wrap(3.75, 4.5, N["KNOB_H"], 100), PAPER_C, id=None, label="paper")
P.add("wrap_tape", _box(0.8, 4.2, 98, (-4.5, 0, N["KNOB_H"] + 1)), TAPE, id=None)
P.add("loose", _wrap(3.75, 4.5, 0, 100), PAPER_C, id=None)
P.add("loose_tape", _box(0.8, 4.2, 98, (-4.5, 0, 1)), TAPE, id=None)


def top_child(x, y, k):
    """a lying child from above, face at (x, y), feet to the left"""
    o = limb([(x - 62 * k, y - 7 * k), (x - 112 * k, y - 9 * k)], 13 * k, TROUSERS, 0.35) + limb([(x - 62 * k, y + 7 * k), (x - 112 * k, y + 9 * k)], 13 * k, TROUSERS, 0.35)
    o += limb([(x - 26 * k, y), (x - 58 * k, y)], 30 * k, C.CHILD, 0.35) + limb([(x - 24 * k, y - 15 * k), (x - 8 * k, y - 17 * k), (x + 5 * k, y - 7 * k)], 8 * k, C.SKIN_CHILD, 0.3)
    return o + f'<circle cx="{x - 9 * k:.2f}" cy="{y:.2f}" r="{10 * k:.2f}" fill="{HAIR}" stroke="{INK}" stroke-width="0.4"/>'


def top_person(x, y, k, shirt, hair, legs=True):
    o = f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{13 * k:.2f}" ry="{23 * k:.2f}" fill="{shirt}" stroke="{INK}" stroke-width="0.4"/>'
    return o + f'<circle cx="{x + 1 * k:.2f}" cy="{y:.2f}" r="{10 * k:.2f}" fill="{hair}" stroke="{INK}" stroke-width="0.4"/>'


def _snug():
    from build123d import Plane, Circle, extrude
    t = math.radians(60)
    return extrude(Plane(origin=(-40, 0, 100), z_dir=(math.cos(t), 0, math.sin(t))) * Circle(3.7), 30)


P.add("snug", _snug, TAPE, id=None)


def adult_lane():
    pic = C.Picture("adult-lane", "From above: an empty lane, 10 m long and 3 m wide. A tape line, 1 m long, lies in the middle of its start: the launch line. The launcher stands behind that line.", size=(80, 32), page=2, kind="inset", state=["launcher"], drawn=["launcher"], new=[],
                    hides="no markers, no distance of a landing", **REST)
    k, x0, y0 = 6.0, 7.0, 8.2                                  # k: paper mm for 1 m
    h = 3 * k
    pic.add(f'<rect x="{x0}" y="{y0}" width="{10 * k}" height="{h:.2f}" fill="#e3e8df" stroke="{INK}" stroke-width="0.45" stroke-dasharray="2 1.2"/>')
    pic.add(f'<rect x="{x0 - 0.7}" y="{y0 + h / 2 - k / 2}" width="1.4" height="{k}" fill="{TAPE}" stroke="{INK}" stroke-width="0.3"/>')
    pic.add(C.dim(x0, y0 - 4, x0 + 10 * k, y0 - 4, "10 m"))
    xr = x0 + 10 * k + 2.4
    pic.add(C.arrow(xr, y0 + h / 2, xr, y0, w=0.6, hs=2.2), C.arrow(xr, y0 + h / 2, xr, y0 + h, w=0.6, hs=2.2), C.label(xr + 1.4, y0 + h / 2 + 1.4, "3 m", anchor="start"))
    pic.add(f'<rect x="{x0 - 2.9}" y="{y0 + h / 2 - 1.3:.2f}" width="2.2" height="2.6" fill="{C.SKY}" stroke="{INK}" stroke-width="0.35"/>')
    pic.add(C.label(x0 + 6 * k, y0 + h / 2 - 1.4, "empty lane"))
    pic.pointer(None, 40, 27.4, "launch line", (x0, y0 + h / 2 + 2))
    return pic


def adult_people():
    pic = C.Picture("adult-people", "From above, who is where: the child lies behind the launcher, the grown-up kneels beside the child, everyone else stands behind the launch line, a big step to one side. Nobody is in the lane.", size=(80, 43), page=3, kind="inset", state=["launcher"], drawn=["launcher"], new=[],
                    hides="no markers, no distance of a landing", **REST)
    x0, m, k = 43.0, 23.5, 0.15
    pic.add(f'<rect x="{x0}" y="6" width="37" height="33" fill="#e3e8df"/>', path([(80, 6), (x0, 6), (x0, 39), (80, 39)], w=0.45, close=False))
    pic.add(path([(x0, 1), (x0, 40)], w=0.45, close=False).replace("/>", ' stroke-dasharray="2 1.2"/>'))
    pic.add(f'<rect x="{x0 - 0.8}" y="{m - 6.3}" width="1.6" height="12.6" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>')
    lx = x0 - 7.5 * k * 1.9
    pic.add(f'<rect x="{x0 - 3.2}" y="{m - 2.0:.2f}" width="3.0" height="4" fill="{C.SKY}" stroke="{INK}" stroke-width="0.4"/>', C.arrow(x0 + 3, m, x0 + 14, m))
    pic.add(top_child(x0 - 5.4, m, k), top_person(27, 34, k, C.GROWN, "#2b2220"), top_person(35.5, 8, k * 0.85, "#d8c3e8", "#2b2220"), top_person(28.0, 8, k * 0.85, "#f2c9a8", "#6b4326"))
    pic.add(C.label(x0 + 19, m + 6.8, "nobody here"))
    pic.pointer(None, 12, 14.5, "child", (22, 22.5))
    pic.pointer(None, 13.4, 39.0, "grown-up", (25.4, 34.5))
    pic.pointer(None, 12, 5.5, "others", (26, 8))
    pic.pointer(None, 61, 36.5, "launch line", (x0, m + 4.5))
    return pic


# ---------------------------------------------------------------- page 4: build it
TABLE = f'<rect x="0" y="0" width="200" height="200" fill="{WOOD}"/>'


def step1():
    sc = C.Scene(P)
    ts = [tent(sc, 0, 165 - 165 * i) for i in range(3)]
    pic = C.Picture("step-1", "Step 1: paper tents, the markers, with the numbers 30, 60 and 80, three of each. Below lies the bent straw. A tape with a name goes round its short end.", size=S, page=4, kind="build", step=1, state=[], new=[],
                    no_new_parts_reason="paper, tape and the straw: no printed part", hides="the markers are not in the lane yet", **REST)
    fr = pic.scene(sc, (24, -86), box=(2, 5.2, 53, 14))
    for t, n in zip(ts, ("30", "60", "80")):
        number(pic, fr, t, n)
        x, y = fr.w(t.pt((0, 0, TH)))
        pic.add(C.text(x, y - 1.3, "×3"))
    z = C.Scene(P)
    s = z.put("straw_60", tilt=[("y", 52)])
    z.put("name_60", tilt=[("y", 52)])
    fz = pic.scene(z, (16, -8), region=None, box=(5, 17.6, 48, 12))
    b, m = corner(60), MOUTH[60]
    d = [m[i] - b[i] for i in range(3)]
    L = math.hypot(*d)
    c = [b[i] + d[i] / L * (L - 19.5) for i in range(3)]
    x, y = fz.w(s.pt(c))
    pic.arrow(fz, (x + 0.6, y + 8.8), (x, y), "straw.short_end (name tape)", tip=(x + 0.2, y + 2.2))
    pic.add(C.boxed(x + 6.6, y + 9.7, "your name"))
    return pic


P.add("roll", _wrap(3.75, 4.5, N["KNOB_H"], 100), PAPER_C, id=None)
P.add("sheet", _box(30, 0.5, 100, (15, 4.2, N["KNOB_H"])), PAPER_C, id=None)


def step2():
    sc = C.Scene(P)
    T = [("x", 90)]                                             # the former's axis points towards -y
    f = sc.put("former", tilt=T)
    for n in ("roll", "sheet"):
        sc.put(n, tilt=T)
    pic = C.Picture("step-2", "Step 2: the former lies on its side. A paper strip starts at the knob and rolls round the rod. The round close-up shows the finished roll with a tape along the join.", size=S, page=4, kind="build", step=2, state=["former"], new=[("former", 1)],
                    hides="nothing: only paper", **REST)
    fr = pic.scene(sc, (30, -62), crop=((4, -66, -9), 92))
    c = [fr.w((17 * math.sin(math.radians(u)), -66, 17 * math.cos(math.radians(u)))) for u in range(70, -100, -6)]
    pic.add(C.poly_arrow(c, w=1.1, hs=3.4))
    pic.arrows.append({"target": "former.rod (the paper rolls round it)", "tip_gap_mm": 0.0})
    z = C.Scene(P)
    T2 = [("x", 90), ("y", 90)]
    for n in ("former", "wrap", "wrap_tape"):
        z.put(n, tilt=T2)
    zf = pic.zoom(None, (0, -70, 0), 15, (11.5, 26.4), 9.3, sc=z, view=(38, -62), ring=False)
    x, y = zf.w((0, -70, 4.4))
    pic.add(C.leader(33, 32.6, x + 1.5, y - 0.4), C.boxed(33, 32.6, "tape"))
    return pic


def tube(sc, at=(0, 0, 0), tilt=(), rz=0.0, fins=2):
    k = dict(at=at, tilt=tilt, rz=rz)
    its = [sc.put("loose", **k), sc.put("loose_tape", **k)]
    return its + [sc.put(f"r_fin{i + 1}", **k) for i in range(fins)]


LYING = [("y", 90)]                       # a part's own z turned to +x


def step3():
    sc = C.Scene(P)
    r = tube(sc, tilt=LYING)
    f = sc.put("former", at=(-8, 62, 15), tilt=LYING)
    pic = C.Picture("step-3", "Step 3: the paper tube is off the former. Two pieces of tape are pinched onto one end of it, one on each side: the fins. A hand pinches the second fin.", size=S, page=4, kind="build", step=3, state=["former"], new=[],
                    no_new_parts_reason="only paper and tape", hides="nothing: no launch", **REST)
    fr = pic.scene(sc, (40, -12), crop=((48, 18, 8), 78))
    x, y = fr.w(r[3].pt((0, -12, 9)))
    pic.add(C.hand(x - 0.6, y + 1.2, 0.8, 236, "pinch"))
    pic.pointer(fr, 36, 32.6, "fin", r[3].pt((-0.5, -9, 14)))
    pic.pointer(fr, 37, 15.8, "former", f.pt((0.5, -3.75, 70)))
    a = r[2].pt((-0.4, 13, 12))
    q = fr.w(a)
    pic.arrow(fr, (q[0], q[1] - 9.5), a, "rocket.back_end (first fin)", tip=(q[0], q[1] - 0.6))
    return pic


def step4():
    pic = C.Picture("step-4", "Step 4, three small pictures: the open end of the paper tube is pressed flat and folded over once; then folded over again; then tape closes it, soft and blunt.", size=S, page=4, kind="build", step=4, state=[], new=[],
                    no_new_parts_reason="only paper and tape", hides="nothing: no launch", **REST)
    for i in range(3):
        y, x1, w = 7.9 + i * 11.1, (36, 30, 26)[i], 7.6
        pic.add(f'<path d="M-2,{y - 2.7}H{x1 - 11}L{x1 - 6},{y - w / 2}H{x1}V{y + w / 2}H{x1 - 6}L{x1 - 11},{y + 2.7}H-2Z" fill="{PAPER_C}" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')
        pic.add(C.badge(6.2, y, "ABC"[i], r=3.0, size=4.4))
        if i < 2:
            pic.add(path([(x1 - 5.3, y - w / 2), (x1 - 5.3, y + w / 2)], w=0.45, close=False).replace("/>", ' stroke-dasharray="1.2 0.9"/>'))
            if i == 1:
                pic.add(f'<rect x="{x1 - 5.3}" y="{y - w / 2}" width="5.3" height="{w}" fill="#dfe3e8" stroke="{INK}" stroke-width="0.5"/>')
            pic.add(C.curve_arrow(x1 + 3.2, y + 0.6, x1 - 8.4, y - 0.4, bend=-6.2, w=0.9, hs=2.9))
            pic.add(C.label(x1 + 5.4, y + 2.0, ("fold", "fold again")[i], anchor="start"))
        else:
            pic.add(f'<rect x="{x1 - 6.4}" y="{y - w / 2 - 0.7}" width="7.4" height="{w + 1.4}" rx="1.8" fill="{TAPE}" stroke="{INK}" stroke-width="0.5"/>')
            pic.add(C.label(x1 + 3.4, y + 1.4, "tape it shut", anchor="start"))
    pic.arrows.append({"target": "rocket.nose (fold line)", "tip_gap_mm": 0.5})
    return pic


def dev_step(name, alt, a, rk, page, step, crop=((-8, 0, 80), 182), new=(), **k):
    sc = C.Scene(P)
    L, s, r = launch(sc, a, rk)
    pic = C.Picture(name, alt, size=k.pop("size", S), page=page, step=step, state=["launcher"], new=list(new), **k, **REST)
    fr = pic.scene(sc, VIEW, crop=crop)
    return pic, fr, sc, L, s, r


def number_zoom(pic, fr, sc, a, centre=(46.5, 31), r=8.8):
    """a round close-up of the number behind the hole"""
    x, y = fr.w((-60, Y[a], 3))
    pic.add(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="2.6" ry="2" fill="none" stroke="#ffffff" stroke-width="1.2"/><ellipse cx="{x:.2f}" cy="{y:.2f}" rx="2.6" ry="2" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    return pic.zoom(None, (-60, Y[a], 3), 10, centre, r, sc=sc, view=(62, -78), ring=False)


def step5():
    pic, fr, sc, L, s, r = dev_step("step-5", "Step 5: the launcher stands on the ground. The front edge of its foot is on the tape, the launch line. The arrow on the foot points down the empty lane.", None, False, 4, 5, kind="build", new=[("launcher", 1)], hides="no straw, no rocket", crop=((-26, 0, 66), 182))
    a, b = fr.w((14, 0, 0)), fr.w((95, 0, 0))
    pic.arrow(fr, a, (95, 0, 0), "launch lane (down the lane)")
    pic.pointer(fr, 13.5, 33, "launch line", (0, 108, 0))
    z = C.Scene(P)
    z.put("launcher_a")
    pic.zoom(None, ARROW_FEAT, 17, (47, 13), 8.4, sc=z, view=(89, VIEW[1]), ring=False)
    pic.add(C.boxed(45.2, 4.4, "its arrow"))
    pic.add(C.boxed(b[0] + 6.4, b[1] + 1.6, "lane"))
    return pic


def push_arrow(pic, fr, L, a, side=3.4, gap=2.0, length=8.5):
    """the push, along the hole's own axis; drawn `side` mm below that axis, so that the bend, the short end and its name tape stay in sight"""
    th = math.radians(a)
    q = lambda d: fr.w((-40 - d * math.cos(th), Y[a], 100 - d * math.sin(th)))
    (x0, y0), (x1, y1) = q(50), q(gap / fr.s)
    g = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / g, (y1 - y0) / g
    x1, y1 = x1 - uy * side, y1 + ux * side
    pic.add(C.arrow(x1 - ux * length, y1 - uy * length, x1, y1))
    pic.arrows.append({"target": f"straw in launcher.hole_{a}_back_end (the push from behind, drawn beside the straw)", "tip_gap_mm": round(side - STRAW_D / 2 * fr.s, 2)})


def foot_hand(pic, fr, L):
    x, y = fr.w(L.pt((-20, -43, 3)))
    pic.add(C.hand(x, y, 0.8, -14, "flat"))


def step6():
    pic, fr, sc, L, s, r = dev_step("step-6", "Step 6: a child's hand holds the launcher's foot. The bent straw has gone into the hole with the number 30 from behind, up to its bend. The short end points back.", 30, False, 4, 6, kind="build", hides="no rocket yet", no_new_parts_reason="only the straw")
    push_arrow(pic, fr, L, 30)
    foot_hand(pic, fr, L)
    number_zoom(pic, fr, sc, 30, (9.8, 9.8), 8.0)
    return pic


def step7():
    pic, fr, sc, L, s, r = dev_step("step-7", "Step 7: the rocket sits on the long end of the straw in hole 30. Its two fins are at the lower end, towards the launcher.", 30, True, 4, 7, kind="build", hides="nothing in the air, no landing", no_new_parts_reason="only the rocket")
    foot_hand(pic, fr, L)
    n, q = fr.w(r[0].pt((0, 0, 92))), fr.w(r[0].pt((0, 0, 30)))
    g = math.hypot(q[0] - n[0], q[1] - n[1])
    ux, uy = (q[0] - n[0]) / g, (q[1] - n[1]) / g
    o = (-uy * -6.2, ux * -6.2)
    pic.add(C.arrow(n[0] + o[0], n[1] + o[1], q[0] + o[0], q[1] + o[1]))
    pic.arrows.append({"target": "straw.long_end (the rocket slides down beside this arrow)", "tip_gap_mm": 0.0})
    pic.pointer(fr, 12, 9, "fins", r[2].pt((-0.9, 9, 14)))
    return pic


def guess(letter):
    a = {"a": (60,), "b": (80,), "c": (60, 80)}[letter]
    alt = {"a": "Guess A: the launcher with the straw and the rocket in the middle hole, number 60.", "b": "Guess B: the launcher with the straw and the rocket in the steepest hole, number 80.",
           "c": "Guess C: both launchers side by side, hole 60 and hole 80, with an equals sign between them."}[letter]
    pic = C.Picture("guess-" + letter, alt, size=(57, 27), page=4, kind="guess", state=["launcher"], hides="three guesses, drawn alike; no flight, no landing", **REST)
    cx = (28.5,) if len(a) == 1 else (15, 42)
    for x, h in zip(cx, a):
        sc = C.Scene(P)
        launch(sc, h, True, line=False)
        fr = pic.scene(sc, VIEW, region=(-72, 72, 72, 236), box=(x - 13.7, 0.4, 27.4, 26.2))
        pic.add(C.boxed(x - 8.0, 5.4, str(h), size=5))
    if len(a) == 2:
        pic.add(C.text(28.5, 16, "=", 8))
    return pic


# ---------------------------------------------------------------- page 5: try it
def step8():
    pic, fr, L, s, r, lips = side_scene("step-8", "Step 8: the child lies behind the launcher, one hand on its foot, the lips on the short end of the straw. The child asked: Lane clear? A voice from above, the grown-up beside the child, answers: Clear! The rocket is still on the straw.",
                                        30, T5, ((-85, 0, 134), 310), page=5, step=8, kind="try", new=[], no_new_parts_reason="all parts are in place", hides="the rocket is still on the straw", **REST)
    pic.add(speech(41.1, 5.4, "Lane clear?", (lips[0] + 1.0, lips[1] - 0.7)))
    pic.add(speech(10.8, 7.6, "Clear!", (5.5, 0.4)))
    return pic


def step9():
    sc = C.Scene(P)
    r = rocket(sc, (-90, 0, 4.5), LYING)
    t = tent(sc, 42)
    pic = C.Picture("step-9", "Step 9: the rocket lies on the ground where it stopped. A child's hand stands a marker with the number 30 right at its nose.", size=T5, page=5, step=9, kind="try", state=[], new=[], no_new_parts_reason="only paper", hides="no distance: the launcher is out of the picture", **REST)
    fr = pic.scene(sc, (30, -56), crop=((-6, 0, 41), 164))
    pic.under.insert(0, f'<rect width="{T5[0]}" height="{T5[1]}" fill="#e3e8df"/>')
    number(pic, fr, t, "30")
    x, y = fr.w(t.pt((0, -40, TH)))
    pic.add(C.hand(x + 0.5, y + 0.6, 0.85, 40, "pinch"))
    n = fr.w((-5, 0, 6))
    pic.arrow(fr, (n[0] - 3, n[1] + 11), (-5, 0, 4.5), "rocket.nose", tip=(n[0] - 0.6, n[1] + 2.6))
    return pic


def step10():
    sc = C.Scene(P)
    ts = [tent(sc, x, y) for x, y in ((330, 40), (0, -30), (-300, 20))]
    pic = C.Picture("step-10", "Step 10: three markers with the number 30 stand in the lane. Arrows lift away the nearest one and the farthest one. The middle one stays: it is the target.", size=T5, page=5, step=10, kind="try", state=[], new=[], no_new_parts_reason="only paper", hides="three markers of one hole; no launcher, no distance", **REST)
    fr = pic.scene(sc, (30, -56), crop=((10, 0, 122), 480))
    pic.under.insert(0, f'<rect width="{T5[0]}" height="{T5[1]}" fill="#e3e8df"/>')
    for t in ts:
        number(pic, fr, t, "30", 84)
    for t in (ts[0], ts[2]):
        x, y = fr.w(t.pt((0, 0, TH + 4)))
        pic.add(C.arrow(x, y, x, y - 7.5))
    pic.arrows.append({"target": "nearest and farthest marker (taken away)", "tip_gap_mm": 0.0})
    pic.pointer(fr, 44, 28.8, "the target", ts[1].pt((-TB * 0.86, -62, TH * 0.14)))
    return pic


def hole_step(n, a, alt, step):
    pic, fr, sc, L, s, r = dev_step(n, alt, a, True, 5, step, kind="try", size=T5, crop=((-8, 0, 92), 218), hides="the rocket is still on the straw; no marker, no landing", no_new_parts_reason="only the hole changes")
    push_arrow(pic, fr, L, a, *{60: (3.0, 2.0, 7.0), 80: (1.0, 4.4, 5.6)}[a])
    foot_hand(pic, fr, L)
    number_zoom(pic, fr, sc, a, (9.8, 9.8), 8.0)
    pic.add(C.boxed(44.5, 6, "3 puffs"))
    return pic


# ---------------------------------------------------------------- page 6
def flight():
    """the middle home of the model: the push that sends hole 30 to the oracle's target; per hole the path and the stop"""
    spec = importlib.util.spec_from_file_location("dy_plus_1_model_f", os.path.join(ROOT, "experiments", "DY+1", "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    p = {k: v["value"] for k, v in {**m.INPUTS, **m.ASSUMPTIONS}.items()}
    lo, hi = 0.008, 0.03
    for _ in range(40):
        e = (lo + hi) / 2
        lo, hi = (e, hi) if float(m.fly(30.0, e, p)[0][0]) < O["target_m"] else (lo, e)
    out = {}
    for a in (30, 60, 80):
        stop, top, _ = (float(v[0]) for v in m.fly(float(a), e, p))
        th = math.radians(a)
        v = math.sqrt(2 * (e - p["mass_g"] / 1000 * m.G * p["slide_on_m"] * math.sin(th)) / (p["mass_g"] / 1000))
        c = 0.5 * m.RHO * p["cd"] * math.pi * (p["diam_mm"] / 2000) ** 2 / (p["mass_g"] / 1000)
        x, y, vx, vy, pts = p["hole_x_m"] + p["front_m"] * math.cos(th), p["hole_h_m"] + p["front_m"] * math.sin(th), v * math.cos(th), v * math.sin(th), []
        while y > 0:
            pts.append((x, y))
            s = math.hypot(vx, vy)
            x, y, vx, vy = x + vx * 0.005, y + vy * 0.005, vx - c * s * vx * 0.005, vy - (m.G + c * s * vy) * 0.005
        out[a] = (pts + [(x, 0.0)], stop, top)
    return out


def small_launcher(pic, x, y, k):
    """the launcher from the side at k paper mm for 1 mm, its front edge at (x, y)"""
    sc = C.Scene(P)
    sc.put("launcher")
    pr = C.Proj(sc, (0, 0)).p((0, 0, 0))
    pic.scene(sc, (0, 0), region=(pr[0] - 80, pr[1] - 5, pr[0] + 10, pr[1] + 140), box=(x - 80 * k, y - 140 * k, 90 * k, 145 * k), lw=0.25)


def flat_tent(x, y, s, w=9.6, h=7.2, fill=PAPER_C):
    return path([(x - w / 2, y), (x - w / 2 + 1.6, y - h), (x + w / 2 - 1.6, y - h), (x + w / 2, y)], fill, 0.5) + C.text(x, y - 2.1, s, 4.4, weight=800)


COL = {30: (C.SKY, None), 60: (C.CORAL, "2.6 1.6"), 80: (C.PLUM, "0.4 1.7")}


def paths(name, alt, size, k, x0, y0, tents=True, **kw):
    F = flight()
    pic = C.Picture(name, alt, size=size, page=6, kind="science", state=["launcher"], new=[], shows_answer=True, **kw)
    gy = size[1] - y0
    pic.under.append(f'<rect x="0" y="{gy}" width="{size[0]}" height="{y0}" fill="#e3e8df"/>' + path([(0, gy), (size[0], gy)], w=0.45, close=False))
    small_launcher(pic, x0, gy, k / 1000)
    q = lambda p: (x0 + p[0] * k, gy - p[1] * k)
    for a in (80, 60, 30):
        pts, stop, top = F[a]
        col, dash = COL[a]
        d = "M" + " ".join(f"{u:.2f},{v:.2f}" for u, v in (q(p) for p in pts))
        cap = ' stroke-linecap="round"' if a == 80 else ""
        pic.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="2"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{1.2 if a != 80 else 1.4}"' + (f' stroke-dasharray="{dash}"' if dash else "") + cap + "/>")
    return pic, F, q, gy


def answer():
    pic, F, q, gy = paths("answer", "The lane from the side, to scale, as the model expects it. The rocket from hole 30 flies low and lands far down the lane: the target. The rocket from hole 60 flies about twice as high and comes down near the target. The rocket from hole 80 flies highest and lands near the launcher.",
                          (112, 66), 29.5, 9, 16.2)
    for a, dx in ((30, 2.5), (60, -2.5), (80, 0)):
        x = q((F[a][1], 0))[0]
        pic.add(flat_tent(x + dx, gy + 9.6, str(a)), C.leader(x + dx, gy + 2.6, x, gy + 0.2))
    for a, i, dx, dy, s in ((30, 0.5, 0, -4, "30"), (60, 0.42, 0, -4, "60"), (80, 0.45, 0, -4, "80")):
        pts = F[a][0]
        j = max(range(len(pts)), key=lambda n: pts[n][1])
        x, y = q(pts[j])
        pic.add(C.boxed(x, y - 4.2, f"hole {s}"))
    x = q((F[30][1], 0))[0]
    pic.add(C.text(x + 3.5, gy + 13.9, "target"), C.text(109, 5.6, "model estimate", anchor="end", weight=500))
    return pic


def science():
    """how one puff is shared: forward and up, to scale (cos and sin of the hole's angle)"""
    pic = C.Picture("science", "The same puff from each hole, shared into an arrow forward and an arrow up. Hole 30: much forward, a little up. Hole 60: less forward, much up. Hole 80: hardly forward, almost all up.", size=(66, 47), page=6, kind="science", state=[], drawn=[], new=[], shows_answer=True)
    R = 17.5
    for a, x in ((30, 5.0), (60, 29.5), (80, 52.5)):
        y = 30.5
        t = math.radians(a)
        ex, ey = x + R * math.cos(t), y - R * math.sin(t)
        pic.add(path([(ex, y), (ex, ey), (x, ey)], w=0.35, close=False).replace("/>", ' stroke-dasharray="1 0.9"/>'))
        pic.add(C.arrow(x, y, ex, ey, w=1.5, hs=3.6, colour=COL[a][0]))
        pic.add(C.poly_arrow([(x, y), (ex, y)], w=0.9, hs=min(3.0, 0.9 * (ex - x))), C.arrow(x, y, x, ey, w=0.9, hs=3.0))
        pic.add(C.boxed(x + (8.0, 4.5, 2.4)[(30, 60, 80).index(a)], 41.5, f"hole {a}"))
    pic.add(C.label(5.6, 18.0, "up"), C.label(12.6, 35.6, "forward"), C.label(33.0, 5.6, "one puff, three holes"))
    return pic


def steps912():
    pic = C.Picture("heel-toe", "From above: heels on the launch line, then one foot right in front of the other, heel to toe, up to a marker.", size=(66, 27), page=6, kind="try", state=[], new=[], shows_answer=True, no_new_parts_reason="only feet and a marker")
    y = 12.0
    pic.under.append('<rect width="66" height="27" fill="#e3e8df"/>')
    pic.add(f'<rect x="5" y="2" width="1.8" height="19" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>')
    for i in range(4):
        x = 7.2 + i * 10.2
        s = 1 if i % 2 else -1
        q = lambda u, v: (x + u, y + s * (2.6 + v))
        pic.add(path(smooth([q(0.2, 0), q(1.6, -1.9), q(5, -1.5), q(8.4, -2.1), q(10, 0.2), q(8.4, 2.1), q(5, 1.4), q(1.6, 1.8)]), ("#4f6f99", TROUSERS)[i % 2], 0.4))
        pic.add(C.text(x + 5, y + s * 2.6 + 1.4, str(i + 1), weight=800, colour="#ffffff"))
    pic.add(path([(50.5, 5.5), (61, 5.5), (61, 18.5), (50.5, 18.5)], PAPER_C, 0.5), path([(55.7, 5.5), (55.7, 18.5)], w=0.35, close=False))
    pic.add(C.label(16.0, 25.0, "launch line"), C.label(55, 25.0, "marker"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-paper": adult_paper, "adult-lane": adult_lane, "adult-people": adult_people,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-8": step8, "step-9": step9, "step-10": step10,
        "step-11": lambda: hole_step("step-11", 60, "Step 11: the straw with the rocket now sits in the middle hole, number 60, pushed in from behind. A child's hand holds the foot. Three puffs.", 11),
        "step-12": lambda: hole_step("step-12", 80, "Step 12: the straw with the rocket now sits in the steepest hole, number 80, pushed in from behind. A child's hand holds the foot. Three puffs.", 12),
        "answer": answer, "science": science, "heel-toe": steps912}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
