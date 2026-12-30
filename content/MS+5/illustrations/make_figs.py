#!/usr/bin/env python3
"""The pictures of the card MS+5 "How Tall Is the Courtyard Tree?", drawn with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MS+5/illustrations/make_figs.py [name ...]
The gauge, its string and its weight are the CAD's own parts, posed at the true reading of each picture and placed at the child's eye
(two fingers behind the back window, a named point of features.json). People, wall, floor and tree are simple flat drawings to scale:
world x to the right (0 = the wall), z up (0 = the floor), in mm. The reader sees what the grown-up sees: the marked face, target right.
The child standing at tape B, and the square, are drawn on page 6 only.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MS+5")
M = P.cad("experiments/MS+5/cad/ms_plus_5.py")
N = P.num("nums", lambda: dict(t=M.T, stub=M.STUB_H, hang=M.HANG, wtop=M.W_TOP, tie=M.TIE_Z, sight=M.SIGHT_Y, bx=M.POST_X_BACK, eb=M.EYE_BACK,
                               r=M.R_EDGE, mark=M.T - M.MARK_DEPTH, g0=M.GRIP_X0, g1=M.GRIP_X1, gt=M.GRIP_TOP,
                               sz=M.SIGHT_Z, fx=M.POST_X_FRONT, fw=M.FRONT_WIN, bw=M.BACK_WIN, pl=M.POST_L, pw=M.POST_W, roof=M.POST_ROOF, steep=M.STEEP, bar=M.BAR_H))
EYE, HIGH = 1300.0, 2050.0                # the model's middle child and high tape
S1 = HIGH - EYE                           # one string
SIDE = (0, 0)
WALL, FLOOR, GRASS, TAPE, SKYBG = "#e9e4d8", "#d8c7a6", "#bfdcae", "#f0a030", "#e6f1f8"
BARK, CANOPY = "#94704e", "#5fa36b"
STRING = C.CORAL
INK = C.INK

P.add("gauge", lambda: M.gauge(), C.SUN, marks=[N["mark"]])
P.add("weight", lambda: M.weight(), C.SKY)
P.add("string", lambda: C.cylinder(3.2, 126), STRING, id=None)          # drawn a little thick
P.add("knots", lambda: C.turned([(0, 0), (3.4, 0.8), (4.2, 3.0), (3.0, 5.4), (0, 6.2)]), STRING, id=None)
P.add("tieknot", lambda: C.turned([(0, -3.4), (2.6, -2.2), (3.2, 0), (2.6, 2.2), (0, 3.4)]), STRING, id=None)
P.add("strand", lambda: C.cylinder(2.4, 12.3), STRING, id=None)             # from the neck's edge in to the knot
P.add("side", lambda: C.cylinder(2.4, 5.4), STRING, id=None)
P.add("through", lambda: C.cylinder(2.4, 20.4), STRING, id=None)
P.add("tail", lambda: C.cylinder(2, 1), STRING, id=None)
BOTH = ["gauge", "weight"]


def rig(a, marks=True):
    """gauge at reading a, string and weight, in the CAD's use frame (0 = the string's hole)"""
    sc = C.Scene(P)
    sc.put("gauge", at=(0, N["t"], 0), rz=a, tilt=[("x", 90)], marks=marks)
    sc.put("weight", at=(0, -N["stub"], -N["hang"] - N["wtop"]))
    sc.put("string", at=(0, -N["stub"], -126))
    return sc


def eye_at(a):
    """the child's eye in the use frame at reading a"""
    x, y = N["bx"] - N["eb"], N["sight"]
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return x * c - y * s, x * s + y * c


# ---------------------------------------------------------------- flat drawing to scale
class Map:
    """world mm (x right, z up) -> picture mm: world point (0, 0) lies at (ox, oy)"""

    def __init__(self, k, ox, oy):
        self.k, self.ox, self.oy = k, ox, oy

    def __call__(self, x, z):
        return self.ox + x * self.k, self.oy - z * self.k


def path(pts, fill="none", w=0.4, stroke=INK, close=True, extra=""):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + ("Z" if close else "")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'


def smooth(q, n=8):
    """a closed smooth outline through the points"""
    m, out = len(q), []
    for i in range(m):
        a, b, c, d = (q[(i + j) % m] for j in (-1, 0, 1, 2))
        for u in range(n):
            t = u / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out


def limb(pts, w, col, lw):
    """a limb of width w (picture mm) with an ink edge"""
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for c, v in ((INK, w + 2 * lw), (col, w)))


def elbow(a, b, l1, l2, side):
    """the joint between a and b for two bones; side = +1 or -1"""
    d = math.dist(a, b)
    if d >= l1 + l2 - 1:
        return (a[0] + (b[0] - a[0]) * l1 / (l1 + l2), a[1] + (b[1] - a[1]) * l1 / (l1 + l2))
    u = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(l1 * l1 - u * u, 0))
    ex, ez = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    return a[0] + ex * u - ez * h * side, a[1] + ez * u + ex * h * side


KID = dict(skin=C.SKIN_CHILD, hair="#6b4326", shirt=C.CHILD, legs="#4d6f9e", shoe="#d9583b", style="short")
BIG = dict(skin=C.SKIN, hair="#2b2220", shirt=C.GROWN, legs="#5b5f6b", shoe="#3b3f46", style="bun")


def person(m, x, eye=EYE, look=0.0, face=1, far=None, near=None, cols=KID, lw=0.32, stride=0.0, foot0=0.0, bust=False, size=None):
    """someone standing in profile, eye at (x, eye) over the middle of the foot. look: head turned up by (deg); far / near: world points the
    far / near hand holds; stride: distance between the feet. size: 1 = eyes at 1300 mm"""
    s = size or eye / 1300.0
    W = lambda dx, dz: (x + face * dx * s, eye + dz * s)
    q = lambda dx, dz: m(*W(dx, dz))
    c, sn = math.cos(math.radians(look)), math.sin(math.radians(look))
    h = lambda dx, dz: q(dx * c - dz * sn, dx * sn + dz * c)
    k = m.k * s
    o = []
    sh = (-62, -205)
    Wk = lambda p: ((p[0] - x) / (face * s), (p[1] - eye) / s)
    if far:
        b = Wk(far)
        e = elbow(sh, b, 215, 215, -1)
        o.append(limb([q(*sh), q(*e), q(*b)], 50 * k, cols["skin"], lw))
        t = 0.78
        o.append(limb([q(*sh), q(sh[0] + (e[0] - sh[0]) * t, sh[1] + (e[1] - sh[1]) * t)], 70 * k, cols["shirt"], lw))
    if not bust:
        g = foot0 - eye
        for dx, d2 in ((stride, 16), (0, 0)):
            hip, kn, an = (-35, -650), (-15 + dx * 0.55, (-650 + g / s) / 2), (-52 + dx, g / s + 75)
            o.append(limb([q(*hip), q(*kn), q(*an)], 96 * k, cols["legs"], lw))
            f = [(-105, 0), (-112, 45), (-95, 84), (-12, 84), (30, 52), (95, 40), (122, 18), (120, 0)]
            o.append(path([q(a + dx, b + g / s) for a, b in f], cols["shoe"], lw))
            o.append(path([q(-108 + dx, 12 + g / s), q(121 + dx, 12 + g / s)], w=lw * 0.8, close=False))
    torso = smooth([(-100, -160), (-28, -162), (12, -215), (28, -330), (22, -520), (24, -690), (-35, -712), (-108, -690), (-118, -520), (-138, -330), (-134, -215)])
    neck = [h(-112, -40), q(-112, -170), q(-70, -186), q(-26, -168), h(-24, -80)]
    o.append(path(neck, cols["skin"], lw))
    o.append(path([q(*p) for p in torso], cols["shirt"], lw))
    head = [(4, 62), (12, 34), (12, 12), (6, 0), (15, -14), (33, -36), (28, -45), (13, -48), (17, -60), (12, -68), (13, -78), (8, -98), (-22, -106), (-62, -88), (-92, -60), (-150, -20),
            (-172, 30), (-160, 84), (-110, 122), (-50, 122), (-12, 98)]
    if cols["style"] == "bun":
        b = h(-172, 74)
        o.append(f'<circle cx="{b[0]:.2f}" cy="{b[1]:.2f}" r="{40 * k:.2f}" fill="{cols["hair"]}" stroke="{INK}" stroke-width="{lw}"/>')
    o.append(path([h(*p) for p in smooth(head, 5)], cols["skin"], lw))
    hair = [(10, 66), (-14, 62), (-44, 54), (-56, 20), (-66, -4), (-92, -8), (-104, -52), (-140, -44), (-172, 0), (-184, 50), (-164, 102), (-112, 138), (-48, 136), (-6, 108)]
    o.append(path([h(*p) for p in smooth(hair, 5)], cols["hair"], lw))
    e = h(-78, -20)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{19 * k:.2f}" fill="{cols["skin"]}" stroke="{INK}" stroke-width="{lw}"/>')
    e = h(-9, 2)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{max(6.5 * k, 0.28):.2f}" fill="{INK}"/>')
    if k > 0.02:
        o.append(path([h(-22, 24), h(-10, 29), h(4, 25)], w=max(lw, 5 * k), close=False), )
        o.append(path([h(12, -68), h(-4, -66), h(-14, -60)], w=lw, close=False))
    if near == "down":
        near = W(-10, -640)
    if near:
        b = Wk(near)
        e = elbow(sh, b, 215, 235, 1 if b[1] < -400 else -1)
        o.append(limb([q(*sh), q(*e), q(*b)], 50 * k, cols["skin"], lw))
        t = 0.72
        o.append(limb([q(*sh), q(sh[0] + (e[0] - sh[0]) * t, sh[1] + (e[1] - sh[1]) * t)], 72 * k, cols["shirt"], lw))
        p = q(*b)
        o.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="{31 * k:.2f}" fill="{cols["skin"]}" stroke="{INK}" stroke-width="{lw}"/>')
    return "".join(o)


def looker(pic, m, x, a, eye=EYE, lw=0.3, glw=0.25, marks=False, **k):
    """the child at x looks up by a through the gauge: far hand on the grip, fingers over its top edge. Returns (scene, frame)"""
    ex, ez = eye_at(a)
    sc = rig(a, marks)
    g = sc.items[0]
    O = (x - ex, eye - ez)                                             # world place of the string's hole
    X = lambda p: (O[0] + p[0], O[1] + p[2])
    grip = X(g.pt(((N["g0"] + N["g1"]) / 2, N["gt"] - 14, 0)))
    pic.add(person(m, x, eye, look=a * 0.8, far=grip, near="down", lw=lw, **k))
    pr = C.Proj(sc, SIDE)
    x0, y0, x1, y1 = pr.bounds()
    px, py = m(O[0] + x0, O[1] + y1)
    fr = C.Frame(pr, (x0, y0, x1, y1), (px, py, (x1 - x0) * m.k, (y1 - y0) * m.k))
    pic.add(fr.draw(lw=glw))
    pic.frames.append(fr)
    pic.parts = P
    for i in range(4):                                                 # the fingers of the far hand
        u = N["g0"] + 13 + i * 14.5
        pic.add(limb([fr.w(g.pt((u, N["gt"] + 3, N["t"]))), fr.w(g.pt((u + 1, N["gt"] - 17, N["t"])))], 12.5 * m.k, C.SKIN_CHILD, min(lw, 0.22 if m.k < 0.06 else lw)))
    return sc, fr


def sight(m, x, a, to, eye=EYE, w=0.5):
    """the dashed line of sight from the front window to a world point"""
    d = 150
    s = (x + d * math.cos(math.radians(a)), eye + d * math.sin(math.radians(a)))
    p, q = m(*s), m(*to)
    dd = f"M{p[0]:.2f},{p[1]:.2f}L{q[0]:.2f},{q[1]:.2f}"
    return f'<path d="{dd}" stroke="#ffffff" stroke-width="{w + 0.6}"/><path d="{dd}" stroke="{INK}" stroke-width="{w}" stroke-dasharray="1.7 1.2"/>'


OB = (-0.42, 0.26)                        # how depth is drawn: to the left and up


def ob(m, x, y, z):
    return m(x + y * OB[0], z + y * OB[1])


def room(pic, m, back=-7000, top=2500, tapes=("eye", "high"), floor=(), d0=-260, d1=620, tw=(-130, 130)):
    """a room cut open in front: the floor, the bare wall on the right (seen at a slant), the tapes"""
    slab = 900
    pic.add(path([ob(m, back, d0, 0), ob(m, 0, d0, 0), ob(m, 0, d1, 0), ob(m, back, d1, 0)], FLOOR, 0))
    pic.add(path([ob(m, 0, d0, 0), ob(m, 0, d1, 0), ob(m, 0, d1, top), ob(m, 0, d0, top)], WALL, 0.4))
    pic.add(path([ob(m, back, d1, 0), ob(m, 0, d1, 0)], w=0.35, close=False))
    pic.add(path([ob(m, back, d0, 0), ob(m, 0, d0, 0), ob(m, 0, d0, top), ob(m, 130, d0, top), ob(m, 130, d0, -slab), ob(m, back, d0, -slab)], "#cfc6b4", 0.4))
    a = 130
    for t in tapes:
        z = EYE if t == "eye" else HIGH
        pic.add(path([ob(m, 0, tw[0], z - 22), ob(m, 0, tw[1], z - 22), ob(m, 0, tw[1], z + 22), ob(m, 0, tw[0], z + 22)], TAPE, 0.3))
    for x in floor:
        pic.add(path([ob(m, x - 28, -a, 0), ob(m, x + 28, -a, 0), ob(m, x + 28, a, 0), ob(m, x - 28, a, 0)], TAPE, 0.3))


def tree(m, x, h, w=0.4, seed=0):
    """a tree of height h, its trunk at x"""
    s = h / 7000.0
    t = [(x - 170 * s, 0), (x - 120 * s, 2600 * s), (x + 120 * s, 2600 * s), (x + 170 * s, 0)]
    crown = [(0, 7000), (130, 6650), (330, 6000), (560, 5200), (760, 4350), (860, 3500), (780, 2750), (420, 2330), (0, 2230), (-430, 2340), (-790, 2780), (-850, 3550), (-740, 4400),
             (-540, 5250), (-310, 6050), (-120, 6680)]      # narrow and pointed, as the card asks: no line of 45 or 60 crosses it below the top
    o = path([m(*p) for p in t], BARK, w) + path([m(x + a * s, b * s) for a, b in smooth(crown, 6)], CANOPY, w)
    for a, b, r in ((-230, 4900, 230), (180, 5600, 170), (330, 3900, 270), (-320, 3200, 270)):
        p, q = m(x + (a - r) * s, b * s), m(x + (a + r) * s, b * s)
        o += f'<path d="M{p[0]:.2f},{p[1]:.2f}Q{(p[0] + q[0]) / 2:.2f},{p[1] - r * s * m.k * 1.0:.2f} {q[0]:.2f},{q[1]:.2f}" fill="none" stroke="#2f6b3d" stroke-width="{w}" stroke-linecap="round"/>'
    return o


def sun(x, y, r):
    o = "".join(f'<path d="M{x + r * 1.3 * math.cos(t):.2f},{y + r * 1.3 * math.sin(t):.2f}L{x + r * 1.75 * math.cos(t):.2f},{y + r * 1.75 * math.sin(t):.2f}" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>'
                for t in (i * math.pi / 4 for i in range(8)))
    return o + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C.SUN}" stroke="{INK}" stroke-width="0.5"/>'


def outdoors(pic, y, x0=0.0, w=None):
    w = w or pic.w
    pic.add(f'<rect x="{x0}" y="0" width="{w}" height="{y + 0.1:.2f}" fill="{SKYBG}"/><rect x="{x0}" y="{y:.2f}" width="{w}" height="{pic.h - y + 1:.2f}" fill="{GRASS}"/>'
            f'<path d="M{x0},{y:.2f}h{w}" stroke="{INK}" stroke-width="0.4"/>')


def shadow(m, x, length, sgn=1, dz=-55):
    a = [(x - 60 * sgn, dz + 40), (x + length * 0.8 * sgn, dz + 55), (x + length * sgn, dz + 5), (x + length * 0.8 * sgn, dz - 55), (x - 60 * sgn, dz - 40)]
    return path([m(*p) for p in smooth(a, 6)], "#5f7d58", 0)


def pencil(m, x, L=175.0, z=-30):
    y = z
    t = 13
    return (path([m(x - L / 2, y - t), m(x + L / 2 - 30, y - t), m(x + L / 2 - 30, y + t), m(x - L / 2, y + t)], C.PLUM, 0.25)
            + path([m(x + L / 2 - 30, y - t), m(x + L / 2, y), m(x + L / 2 - 30, y + t)], "#f1d9ae", 0.25))


def letters(pic, m, dy=4.6, r=2.7, which="ABC"):
    for n, x in zip("ABC", (S1 / 2, S1, 2 * S1)):
        if n in which:
            p = ob(m, -x, -150, 0)
            pic.add(C.badge(p[0], p[1] + dy, n, r=r, size=C.LAB, colour=INK))


def rim(pic, fr, sc, a, centre, r, half=48, at=None):
    """a round close-up of the string on the scale"""
    z = pic.zoom(fr, at or (6, 0, -N["r"] + 22), half, centre, r, sc=rig(a), view=SIDE, lw=0.4)
    return z


def windows(pic, c, r, wall, k=1.25):
    """what the child sees at reading 0, from the CAD's numbers: the back window, through it the front window, and through both the eye mark
    on the wall, all in line. k = picture mm per degree; wall = distance of the eye from the wall in mm"""
    eye = N["bx"] - N["eb"]
    q = lambda x, y, z: (c[0] + math.degrees(math.atan((z - N["sz"]) / (x - eye))) * k, c[1] - math.degrees(math.atan((y - N["sight"]) / (x - eye))) * k)
    dia = lambda x, w: [q(x, N["sight"] + a, N["sz"] + b) for a, b in ((-w, 0), (0, -w), (w, 0), (0, w * N["steep"]))]
    bk, fr, h = N["bx"] + N["pl"] / 2, N["fx"] - N["pl"] / 2, N["pw"] / 2
    top = N["sz"] + N["fw"] / math.sqrt(2) + N["roof"]
    y0, y1 = N["sight"] - h, N["sight"] + h
    t = [math.degrees(math.atan(v / wall)) for v in (130, 22)]
    tape = [(c[0] + a * t[0] * k, c[1] - b * t[1] * k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    view = (path([(c[0] - 20, c[1] - 20), (c[0] + 20, c[1] - 20), (c[0] + 20, c[1] + 20), (c[0] - 20, c[1] + 20)], WALL, 0) + path(tape, TAPE, 0.3)
            + path([q(bk, 0, N["t"]), q(bk, N["bar"], N["t"]), q(fr, N["bar"], N["t"]), q(fr, 0, N["t"])], "#c98f00", 0.3))
    ring = lambda out, hole, col, w: (f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in out)}ZM{" ".join(f"{x:.2f},{y:.2f}" for x, y in hole)}Z" fill="{col}" fill-rule="evenodd" '
                                      f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
    view += ring([q(fr, y0, 0), q(fr, y1, 0), q(fr, y1, top), q(fr, y0, top)], dia(fr, N["fw"] / math.sqrt(2)), C.SUN, 0.4)
    big = [(c[0] - 30, c[1] - 30), (c[0] + 30, c[1] - 30), (c[0] + 30, c[1] + 30), (c[0] - 30, c[1] + 30)]
    view += ring(big, dia(N["bx"] - N["pl"] / 2, N["bw"] / math.sqrt(2)), C.SUN, 0.5)
    o = f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}"'
    pic.add(C._clipped(view, o + "/>") + f'{o} fill="none" stroke="{INK}" stroke-width="0.7"/>')


SW, SH = 88.5, 53.0
S3 = (57.2, 42.5)                         # the three small steps at the wall


def lab(x, y, s, tx, ty):
    """a boxed label with a line to a picture point; the box lies over the line's start"""
    return C.leader(x, y, tx, ty) + C.boxed(x, y, s)


# ---------------------------------------------------------------- page 1
def hero():
    pic = C.Picture("hero", "A child holds the yellow gauge by its grip and looks up at a treetop through its two small windows. A string hangs from the gauge, straight down across the scale of numbers, "
                    "pulled by a blue weight.", size=(182, 98), page=1, kind="cover", state=BOTH, shows_answer=False, hides="the string is between 15 and 30; no distance is drawn")
    a = 23
    bg = Map(0.0125, 158, 92)
    outdoors(pic, 88)
    H = (92 - 61.5 + 102 * math.tan(math.radians(a))) / 0.0125           # the treetop lies on the line of sight
    pic.add(tree(bg, 0, H))
    m = Map(0.285, 56, 61.5 + EYE * 0.285)
    top = bg(0, H)
    w = ((top[0] - m.ox) / m.k, (m.oy - top[1]) / m.k)
    pic.add(sight(m, 0, a, w, w=0.7))
    sc, fr = looker(pic, m, 0, a, lw=0.45, glw=0.42, marks=True, bust=True)
    g, wt = sc.items[0], sc.items[1]
    for x, y, s, p in ((84, 13, "grip", g.pt((N["g1"] - 5, N["gt"] - 9, N["t"]))), (124, 42, "front window", g.pt((6, 10, 19))), (48, 12, "back window", g.pt((N["bx"], 7, 19))),
                       (124, 62, "string", (0, -N["stub"] - 1, -112)), (124, 72, "weight", (8, -N["stub"] - 14, -145)), (124, 52, "gauge", g.pt((6, -30, N["t"])))):
        pic.pointer(fr, x, y, s, p)
    pic.add(C.boxed(top[0] - 1, top[1] - 5.0, "treetop"))
    return pic


def parts():
    pic = C.Picture("parts", "The two printed parts. The yellow gauge is a flat quarter circle with a scale from 0 to 75, a grip, two small windows and a small hole. A close-up along the line of sight shows that a window is a hole right through its block. "
                    "The blue weight is a short cylinder with a hole in its neck.",
                    size=(100, 76), page=1, kind="bom", state=BOTH, shows_answer=False)
    sc, s2 = C.Scene(P), C.Scene(P)
    g = sc.put("gauge")
    w = s2.put("weight")
    f = pic.scene(sc, (46, -36), box=(3, 12, 62, 54))
    f2 = pic.scene(s2, (24, 72), box=(76, 13, 17, 23))
    pic.add(C.boxed(17, 6, "gauge ×1"), C.boxed(84, 6, "weight ×1"))
    pic.zoom(None, g.pt((N["bx"], N["sight"], N["sz"])), 12, (84, 58.2), 11, sc=sc, view=(0, -90), ring=False)
    pic.add(C.text(84, 45, "each window:"), C.text(84, 73.6, "a real hole"))
    back = lambda x: (x - N["pl"] / 2, N["sight"], N["sz"])            # the opening, on the side towards the eye
    for x, y, t, p in ((44, 6, "grip", (N["g1"] - 22, N["gt"] - 8, N["t"])), (56, 15, "front window", back(N["fx"])), (17.5, 70, "back window", back(N["bx"])),
                       (66, 38, "small hole", (1.5, -1, 10.2))):
        pic.pointer(f, x, y, t, g.pt(p))
    return pic


# ---------------------------------------------------------------- pages 2 and 3
def adult_hang():
    """back view of the hole with the knots, front view of the hanging weight"""
    pic = C.Picture("adult-hang", "Three pictures. 1: the plain back of the gauge; the string comes out of the small hole and knots on top of each other keep it from slipping through. "
                    "2: the marked side; the string hangs across the scale, and the top of the weight hangs a finger's width below the edge of the scale. 3: the weight turned a quarter turn: the string goes through the hole in the neck and is knotted above it.",
                    size=(82, 64), page=2, kind="inset", state=BOTH, shows_answer=False, hides="the string is at 0")
    sc = rig(0)
    sc.put("knots", at=(0, N["t"], 0), tilt=[("x", -90)])
    pic.zoom(None, (0, N["t"], -2), 27, (17, 14), 11.6, sc=sc, view=(14, 152), ring=False)
    pic.add(C.text(17, 30.2, "back: knots"))
    f = pic.scene(rig(0), SIDE, box=(34, 4, 43, 56), region=(-116, -172, 98, 74))
    a, b = f.w((8, 0, -N["r"])), f.w((8, 0, -N["hang"]))
    x = a[0] + 4.5
    pic.add(path([(a[0] + 1.6, a[1]), (x + 2, a[1])], w=0.4, close=False), path([(b[0] - 1, b[1]), (x + 2, b[1])], w=0.4, close=False))
    pic.add(C.text(x + 2.4, (a[1] + b[1]) / 2 + 1.4, "1 finger", anchor="start"))
    s3 = C.Scene(P)                                                    # the weight, turned so that the hole faces the reader
    wt = s3.put("weight", rz=90)
    z, kz = N["tie"], N["wtop"] + 7                                    # up both sides of the neck, then together in a knot
    for sg in (-1, 1):
        s3.put("side", at=(0, sg * 9.3, z))
        s3.put("strand", at=(0, sg * 9.3, z + 5), tilt=[("x", sg * math.degrees(math.atan2(9.3, 8)))])
    s3.put("through", at=(0, 10.2, z), tilt=[("x", 90)])
    s3.put("string", at=(0, 0, kz))
    s3.put("tieknot", at=(0, 0, kz))
    zf = pic.zoom(None, (0, 0, z + 2), 19, (17, 45), 11.6, sc=s3, view=(12, 24), ring=False)
    pic.add(C.text(17.6, 61.2, "hole in the neck"))
    pic.add(C.arrow(x, a[1] - 4.5, x, a[1], w=0.6, hs=2), C.arrow(x, b[1] + 4.5, x, b[1], w=0.6, hs=2))
    return pic


def adult_wall():
    pic = C.Picture("adult-wall", "A grown-up stands with both feet on the floor and sticks a strip of tape on a bare wall as high as they can reach. The floor in front of the wall is free for 3 m.",
                    size=(82, 48), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="nothing: only the high tape")
    m = Map(0.0182, 68, 40)
    room(pic, m, tapes=("high",), top=2330)
    pic.add(person(m, -330, 1560, look=24, far=(-22, HIGH - 75), near="down", cols=BIG, lw=0.32))
    p = m(-22, HIGH - 75)
    pic.add(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="0.95" fill="{C.SKIN}" stroke="{INK}" stroke-width="0.3"/>')
    pic.add(lab(36, 7, "high tape", *ob(m, 0, 40, HIGH + 5)))
    a, b = m(-3000, 0), m(0, 0)
    pic.add(C.dim(a[0], 44.4, b[0], 44.4, "3 m free"))
    pic.add(lab(24, 23, "feet on the floor", *m(-420, 90)))
    return pic


def adult_stand():
    """from above: who stands where"""
    pic = C.Picture("adult-stand", "Seen from above. The child looks straight ahead through the gauge. The grown-up stands on the child's right side, where the numbers are, and looks at the string.",
                    size=(82, 51), page=3, kind="inset", state=["gauge"], omitted=["weight"], shows_answer=False, hides="nothing: who stands where")
    k = 0.085
    ex, ey = 26, 17.5

    def top(x, y, turn, c, r=1.0):
        o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({turn}) scale({r})">'
        o += f'<ellipse cx="-7" cy="0" rx="6.2" ry="15" fill="{c["shirt"]}" stroke="{INK}" stroke-width="0.45"/>'
        o += f'<path d="M1.2,-1.8L3.2,0L1.2,1.8Z" fill="{c["skin"]}" stroke="{INK}" stroke-width="0.45" stroke-linejoin="round"/>'
        o += f'<ellipse cx="-6.5" cy="0" rx="8.2" ry="6.6" fill="{c["skin"]}" stroke="{INK}" stroke-width="0.45"/>'
        return o + f'<path d="M-2,-5.6A8.2,6.6 0 1 0 -2,5.6Q-4,0 -2,-5.6Z" fill="{c["hair"]}" stroke="{INK}" stroke-width="0.4"/></g>'
    # the child looks to the right; right hand side = down on the paper; the sight line runs through the right eye
    pic.add(top(ex - 2, ey - 2.5, 0, KID))
    sc = rig(0, marks=False)
    del sc.items[1]
    pr = C.Proj(sc, (90, 0))
    x0, y0, x1, y1 = pr.bounds()
    e = pr.p((eye_at(0)[0], -N["stub"], 0))
    fr = C.Frame(pr, (x0, y0, x1, y1), (ex + (x0 - e[0]) * k, ey - (y1 - e[1]) * k, (x1 - x0) * k, (y1 - y0) * k))
    gx, gy = fr.w((0, -N["stub"], 0))
    pic.add(f'<path d="M{gx + 2:.2f},{ey}H79" stroke="{INK}" stroke-width="0.55" stroke-dasharray="1.7 1.2"/>', fr.draw(lw=0.3))
    pic.frames.append(fr)
    pic.parts = P
    pic.add(C.arrow(74, ey, 79.5, ey, w=0.6, hs=2.6))
    pic.add(top(gx - 1, gy + 23.5, -90, BIG, 1.1))
    pic.add(f'<path d="M{gx - 1:.2f},{gy + 18}V{gy + 3}" stroke="{INK}" stroke-width="0.55" stroke-dasharray="1.7 1.2"/>', C.arrow(gx - 1, gy + 7, gx - 1, gy + 2.2, w=0.6, hs=2.4))
    pic.add(lab(9, 39, "child", 17, 29), C.boxed(68, 42, "grown-up"), lab(58, 9, "gauge", *fr.w((-10, 1, 20))))
    return pic


def sunpanel(pic, x0, w, good, base):
    m = Map(0.0092, x0, base)
    c, t = 1250, 3350
    pic.add(tree(m, t - 100, 3300, 0.35))
    pic.add(shadow(m, c, 900, 1 if good else -1))
    pic.add(person(m, c, EYE, look=15, near="down", lw=0.25))
    pic.add(sun(x0 + (6 if good else w - 6), 8 if good else 7, 3.0))
    pic.add(C.tick(x0 + 17, 9, 7) if good else C.cross(x0 + 7, 9, 7))


def adult_sun():
    pic = C.Picture("adult-sun", "Left, right way: the sun is behind the child and the child's shadow points towards the tree. Right, crossed out: the sun is on the tree's side and the shadow points away from the tree: do not look.",
                    size=(82, 47), page=3, kind="inset", state=[], drawn=[], shows_answer=False, hides="nothing: only the sun")
    outdoors(pic, 36.5)
    sunpanel(pic, 0, 41, True, 36.5)
    sunpanel(pic, 41, 41, False, 36.5)
    pic.add(path([(41, 0), (41, 47)], w=0.5, close=False), C.text(20.5, 43.4, "shadow to the tree"), C.text(61.5, 43.4, "do not look"))
    return pic


def adult_tree():
    pic = C.Picture("adult-tree", "How tall the tree may be: a small tree of about 4 m is a little taller than one floor of a house, a tree of about 10 m is as tall as three floors. A grown-up stands on the flat, open ground.",
                    size=(82, 44), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="nothing: only the size of the tree")
    outdoors(pic, 36.5)
    m = Map(0.0032, 5, 36.5)
    for i in range(3):
        x0, x1 = 9700, 14300
        pic.add(path([m(x0, i * 3000), m(x1, i * 3000), m(x1, i * 3000 + 3000), m(x0, i * 3000 + 3000)], "#ead9c0", 0.4))
        for c in (10500, 12000, 13500):
            pic.add(path([m(c - 400, i * 3000 + 900), m(c + 400, i * 3000 + 900), m(c + 400, i * 3000 + 2200), m(c - 400, i * 3000 + 2200)], "#ffffff", 0.3))
    pic.add(path([m(9300, 9000), m(12000, 10300), m(14700, 9000)], C.CORAL, 0.4))
    pic.add(tree(m, 3000, 4000, 0.35), tree(m, 18900, 10000, 0.35))
    pic.add(person(m, 6200, 1560, near="down", cols=BIG, lw=0.16))
    pic.add(C.text(m(3000, 0)[0] + 0.5, 41.8, "4 m"), C.text(m(12000, 0)[0], 41.8, "3 floors"), C.text(m(18900, 0)[0], 41.8, "10 m"))
    return pic


# ---------------------------------------------------------------- page 4: at the wall
def step1():
    pic = C.Picture("step-1", "Step 1: the child stands straight with their back against the wall. A grown-up's hand sticks a tape on the wall level with the child's eyes. An arrow shows the eye height, from the floor up to the tape.",
                    size=S3, page=4, kind="build", step=1, state=[], drawn=[], no_new_parts_reason="only tape and a ruler", shows_answer=False, hides="nothing: no gauge yet")
    m = Map(0.0222, 41, 38.6)
    room(pic, m, top=1900, tapes=("eye",), tw=(-250, 330))
    wall, m = m, Map(m.k, *ob(m, 0, 260, 0))            # the child stands a little further back, so that the tape stays in view
    pic.add(person(m, -190, EYE, face=-1, near="down", lw=0.35))
    e, h = m(-215, EYE), ob(wall, 0, 30, EYE + 26)
    pic.add(C.hand(h[0], h[1], 0.5, 100, "point", cuff=C.GROWN), lab(45, 24, "eye mark", *ob(wall, 0, -170, EYE - 4)))
    a, b, x = m(-190, 0), m(-190, EYE), 15
    pic.add(path([(x - 3, b[1]), (e[0] - 5, b[1])], w=0.45, close=False, extra=' stroke-dasharray="1.5 1.1"'), path([(x - 3, a[1]), (x + 9, a[1])], w=0.4, close=False))
    pic.add(C.arrow(x, a[1] - 14, x, a[1], w=0.9, hs=3))
    pic.arrow(None, (x, a[1] - 14), (x, b[1]), "eye height, level with the eyes", w=0.9, hs=3)
    pic.add(C.boxed(x, 22, "eye height"))
    return pic


def step2():
    pic = C.Picture("step-2", "Step 2: the child stands two big steps from the wall and looks level at the eye mark through the gauge. One close-up shows the string on the line 0. The other shows what the child sees: through the back window the front window, and through both the eye mark, in line.",
                    size=S3, page=4, kind="build", step=2, state=BOTH, new_parts=[{"id": "gauge", "qty": 1}, {"id": "weight", "qty": 1}], shows_answer=False, hides="the string is at 0")
    m = Map(0.0255, 41, 38.6)
    room(pic, m, top=1650, tapes=("eye",))
    pic.add(sight(m, -1160, 0, (-20, EYE)))
    sc, fr = looker(pic, m, -1160, 0)
    pic.zoom(fr, (-7, 0, -N["r"] + 13), 27, (25.4, 21.5), 9.4, sc=rig(0), view=SIDE, lw=0.4)
    windows(pic, (45.8, 21.5), 9.4, 1160.0, k=0.94)
    pic.arrow(None, (25.5, 40.1), (14.8, 40.1), "two steps back, where the child stands", w=1.0, hs=3.2)
    pic.add(C.boxed(25.6, 34.6, "on 0"), C.boxed(45.6, 34.6, "you see"))
    return pic


def step3():
    pic = C.Picture("step-3", "Step 3: a string is stretched up the wall from the eye mark to the high tape. Then the string is laid on the floor, straight out from the wall. Tape A is at half a string, tape B at one string, tape C at two strings.",
                    size=S3, page=4, kind="build", step=3, state=[], drawn=[], no_new_parts_reason="only string and tape", shows_answer=False, hides="nobody stands at a tape")
    m = Map(0.0162, 46, 36.2)
    room(pic, m, top=2330, floor=(-S1 / 2, -S1, -2 * S1), tw=(-250, 330))
    a, b = ob(m, 0, -60, EYE), ob(m, 0, -60, HIGH)
    s = lambda p, q: path([p, q], w=1.3, stroke="#ffffff", close=False) + path([p, q], w=0.8, stroke=STRING, close=False)
    pic.add(s((a[0], a[1] + 1.9), (b[0], b[1] - 1.1)), s(m(0, 0), m(-S1, 0)))
    letters(pic, m, dy=2.8, r=2.6)
    pic.add(C.hand(b[0], b[1] - 1.1, 0.44, 172, "pinch", cuff=C.GROWN), C.hand(a[0], a[1] + 1.9, 0.44, 186, "pinch"))
    pic.arrow(None, (a[0] - 3, a[1] + 5), m(-S1 / 2 - 60, 90), "the string on the floor", bend=-3, w=1.1, hs=3.2)
    pic.add(lab(17, 10, "1 string up", b[0], (a[1] + b[1]) / 2 - 1), lab(18, 28, "1 string along", *m(-S1 * 0.8, 8)))
    return pic


def guess(n, d):
    pic = C.Picture(f"guess-{n.lower()}", f"Guess {n}: the child stands at tape {n}, marked with a question mark, and looks up at the high tape.", size=(29.5, 29.4), page=4, kind="guess", state=[], drawn=[],
                    shows_answer=False, hides="all three guesses are drawn the same way, with a question mark")
    m = Map(0.0108, 25, 23.6)
    room(pic, m, top=2260, floor=(-S1 / 2, -S1, -2 * S1))
    x = -d * S1
    pic.add(sight(m, x - 60, math.degrees(math.atan(1 / d)), (0, HIGH), w=0.45))
    pic.add(person(m, x, EYE, look=math.degrees(math.atan(1 / d)) * 0.7, near="down", lw=0.25))
    p = ob(m, x, -150, 0)
    pic.add(C.badge(p[0], p[1] + 2.7, n, r=2.6, size=C.LAB, colour=INK))
    q = m(x, EYE)
    pic.add(C.text(q[0] - 5.2, q[1] - 0.5, "?", 7, weight=900, colour=C.CORAL))
    return pic


def step5():
    pic = C.Picture("step-5", "Step 5: the child stands behind tape C and looks up at the high tape through the gauge. The close-up shows the string between 15 and 30, and the long 45 line further on. An arrow on the floor points one small step closer.",
                    size=(84, 44), page=4, kind="try", step=5, state=BOTH, drawn=BOTH, shows_answer=False, hides="the child is still behind C; nobody stands at a tape")
    m = Map(0.0172, 75.5, 37.4)
    room(pic, m, top=2130, floor=(-S1 / 2, -S1, -2 * S1))
    letters(pic, m, dy=2.9)
    x = -2.3 * S1
    a = math.degrees(math.atan(S1 / -x))
    pic.add(sight(m, x, a, (-10, HIGH)))
    sc, fr = looker(pic, m, x, a)
    z = pic.zoom(fr, (0, 0, -78), 60, (20, 26.3), 16.2, sc=rig(a), view=SIDE, lw=0.4)
    g = z.P.scene.items[0]
    p = m(x + 130, 0)
    pic.add(C.arrow(p[0] + 1.5, p[1] - 2.4, p[0] + 10, p[1] - 2.4, w=1.1, hs=3.4))
    pic.add(lab(17, 5, "long 45 line", *z.w(g.feat("long 45"))), lab(34, 40.4, "string now", *z.w((0, -N["stub"] - 2, -112))))
    pic.add(lab(51, 5, "high tape", *ob(m, 0, 30, HIGH)))
    return pic


# ---------------------------------------------------------------- page 5: at the tree
def step6():
    pic = C.Picture("step-6", "Step 6: the sun is behind the child. The child's shadow lies on the ground and points towards the tree. The child has no gauge at the eye yet.",
                    size=(SW, 50), page=5, kind="try", step=6, state=[], drawn=[], no_new_parts_reason="the gauge waits until the sun is checked", shows_answer=False, hides="nothing: only the sun check")
    outdoors(pic, 38.5)
    m = Map(0.0150, 0, 40.5)
    pic.add(tree(Map(0.0085, 66, 40.5), 0, 4300))
    pic.add(shadow(m, 1500, 1150, dz=-60))
    pic.add(person(m, 1500, EYE, near="down", lw=0.32))
    pic.add(sun(10, 10, 4.4))
    a = m(2000, -230)
    pic.add(C.arrow(m(1650, 0)[0], 46.4, m(2900, 0)[0], 46.4, w=1.1, hs=3.6))
    pic.add(lab(12, 45.8, "shadow", *m(1580, -62)), C.boxed(37, 9, "sun behind you"))
    return pic


def step7():
    pic = C.Picture("step-7", "Step 7: the child has stopped and looks up at the treetop, which is outside the picture. The close-up shows the string lying on the long 45 line. A pencil lies on the ground at the middle of the child's foot.",
                    size=(SW, 50), page=5, kind="try", step=7, state=BOTH, shows_answer=False, hides="the tree and the distance to it are not drawn")
    outdoors(pic, 40.5)
    m = Map(0.0250, 20, 42.5)
    pic.add(sight(m, 0, 45, (340, EYE + 340)))
    e = m(340, EYE + 340)
    sc, fr = looker(pic, m, 0, 45, lw=0.36)
    pic.add(pencil(m, 0, z=-65))
    z = pic.zoom(fr, (2, 0, -78), 60, (64, 26.5), 16, sc=rig(45), view=SIDE, lw=0.42)
    pic.add(C.boxed(47, 5.8, "to the treetop"), C.arrow(e[0] - 5, e[1] + 5, e[0] - 0.4, e[1] + 0.4, w=0.7, hs=2.6))
    pic.add(lab(62, 46.2, "pencil at mid-foot", *m(90, -65)))
    return pic


def shoe(m, x, L=240.0, col=None, lw=0.35):
    f = [(-105, 0), (-112, 45), (-95, 84), (-12, 84), (30, 52), (95, 40), (122, 18), (120, 0)]
    k = L / 234
    return (path([m(x + (a + 112) * k, b * k) for a, b in f], col or KID["shoe"], lw) + path([m(x + 4 * k, 12 * k), m(x + 233 * k, 12 * k)], w=lw * 0.8, close=False)
            + path([m(x + 60 * k, 82 * k), m(x + 84 * k, 60 * k)], w=lw * 0.8, close=False))


def step8():
    pic = C.Picture("step-8", "Step 8: the child walks from the pencil to the tree trunk, the heel of one shoe touching the toe of the other. The shoes are counted 1, 2, 3 and so on. The close-up shows a ruler under one shoe, from heel to toe.",
                    size=(182, 50), page=5, kind="try", step=8, state=[], drawn=[], no_new_parts_reason="the gauge is put down", shows_answer=False, hides="a gap in the ground hides how many shoes it takes")
    outdoors(pic, 39)
    m = Map(0.0268, 13, 41)
    pic.add(pencil(m, 0, z=-60))
    L = 234
    n = 5
    pic.add(person(m, 112 + (n - 2) * L, EYE, near="down", lw=0.35, stride=L))
    for i in range(n - 2):
        x = i * L
        q = [m(x + (a + 112), b) for a, b in [(-105, 0), (-112, 45), (-95, 84), (-12, 84), (30, 52), (95, 40), (122, 18), (120, 0)]]
        pic.add(path(q, "#ffffff", 0.35, extra=' stroke-dasharray="1 0.7" fill-opacity="0.6"'))
    for i in range(n):
        p = m(i * L + L / 2, 0)
        pic.add(C.text(p[0], p[1] + 5.6, str(i + 1), weight=800))
    pic.add(C.arrow(m(n * L, 0)[0] + 3, 45, m(n * L, 0)[0] + 13, 45, w=1.1, hs=3.6))
    # the trunk, after a gap
    t = 90
    pic.add(f'<path d="M{t - 25},32 l3,4 l-3,4 l3,4 l-3,4 M{t - 21.5},32 l3,4 l-3,4 l3,4 l-3,4" stroke="{INK}" stroke-width="0.5" fill="none"/>')
    pic.add(path([(t - 6.5, 41), (t - 4, 33), (t - 3.4, 0), (t + 5.4, 0), (t + 6, 33), (t + 8.5, 41)], BARK, 0.45))
    pic.add(path([(t - 1, 8), (t - 1.4, 18)], w=0.35, close=False), path([(t + 2.6, 16), (t + 2.8, 27)], w=0.35, close=False))
    pic.add(lab(t - 18, 12, "trunk", t - 2.5, 17), lab(11, 27, "pencil", *m(-20, -60)))
    # one shoe on the ruler
    x0, k = 113.0, 0.23
    pic.add(f'<rect x="106" y="4" width="71" height="42" rx="3" fill="{C.BG}" stroke="{INK}" stroke-width="0.6"/>')
    q = Map(k, x0, 32)
    pic.add(shoe(q, 0, 240, lw=0.5), C.ruler(x0, 32.4, 26, k, h=8.5))
    pic.add(C.text(141, 9.2, "one shoe = ? cm", 4.4))
    for x in (0, 240):
        p = q(x, 0)
        pic.add(path([(p[0], 24 if x else 19), (p[0], 34)], w=0.4, close=False, extra=' stroke-dasharray="1.2 0.8"'))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "The answer: the child stands at tape B and looks up at the high tape. The close-up shows the string on the 45 line. One string goes along the floor from the wall to the child, and one string goes up the wall from eye height to the high tape.",
                    size=(82, 46), page=6, kind="science", state=BOTH, drawn=BOTH, shows_answer=True)
    m = Map(0.0188, 60, 39.3)
    room(pic, m, top=2230, floor=(-S1 / 2, -S1, -2 * S1))
    x = -S1
    pic.add(sight(m, x, 45, (-10, HIGH)))
    a, b = ob(m, 0, 0, EYE), ob(m, 0, 0, HIGH)
    s = lambda p, q: path([p, q], w=1.6, stroke="#ffffff", close=False) + path([p, q], w=1.0, stroke=STRING, close=False)
    pic.add(path([m(x + 140, EYE), a], w=0.4, close=False, extra=' stroke-dasharray="1.2 1"'))
    pic.add(s(a, b))
    letters(pic, m, dy=2.9)
    sc, fr = looker(pic, m, x, 45)
    pic.add(s(m(x, -8), m(0, -8)))
    pic.zoom(fr, (2, 0, -80), 69, (18, 20), 16, sc=rig(45), view=SIDE, lw=0.42)
    pic.add(C.text(b[0] + 6.2, (a[1] + b[1]) / 2 - 0.6, "1 string", anchor="start"), C.text(b[0] + 6.2, (a[1] + b[1]) / 2 + 4.0, "up", anchor="start"))
    p = m(-S1 * 0.42, 0)
    pic.add(lab(62, 30, "1 string along", p[0], p[1] + 0.2))
    return pic


def science():
    pic = C.Picture("science", "A child looks up at a treetop along the slanting line from corner to corner of a square. The square is as wide as it is high. Under the square, from the ground to the child's eyes, is the eye height.",
                    size=(62, 41.5), page=6, kind="science", state=[], drawn=[], shows_answer=True)
    outdoors(pic, 38)
    side, k = 5760.0, 0.0049
    m = Map(k, 11, 38)
    pic.add(tree(m, side, side + EYE, 0.35))
    c = [m(0, EYE), m(side, EYE), m(side, EYE + side), m(0, EYE + side)]
    pic.add(path(c, "#ffffff", 0.6, extra=' fill-opacity="0.35" stroke-dasharray="1.6 1.1"'))
    pic.add(path([c[0], c[2]], w=0.7, close=False), path([c[0], c[1]], w=1.5, stroke=C.SKY, close=False), path([c[1], c[2]], w=1.5, stroke=C.SKY, close=False))
    pic.add(path([m(side, 0), m(side, EYE)], w=1.5, stroke=C.CORAL, close=False))
    pic.add(person(m, 0, EYE, look=30, near="down", lw=0.22))
    pic.add(C.label((c[0][0] + c[1][0]) / 2 + 2, c[0][1] - 2.4, "as far along …"))
    y = (c[1][1] + c[2][1]) / 2
    pic.add(C.label(c[1][0] + 1.2, y, "… as up", anchor="start"), C.label(c[1][0] - 2.4, m(0, EYE / 2)[1] + 1.4, "+ eye height", anchor="end"))
    r = c[0]
    pic.add(C.label(r[0] + 10, r[1] - 19, "45°"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-hang": adult_hang, "adult-wall": adult_wall, "adult-tree": adult_tree, "adult-stand": adult_stand, "adult-sun": adult_sun, "step-1": step1, "step-2": step2, "step-3": step3,
        "guess-a": lambda: guess("A", 0.5), "guess-b": lambda: guess("B", 1.0), "guess-c": lambda: guess("C", 2.0), "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8,
        "answer": answer, "science": science}

if __name__ == "__main__":
    for name, fn in FIGS.items():
        if not ONLY or name in ONLY:
            fn().save(man)
    man.write()
