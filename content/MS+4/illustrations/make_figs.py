#!/usr/bin/env python3
"""The pictures of the card MS+4 "The Clicking Measuring Wheel", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MS+4/illustrations/make_figs.py [name ...]
World frame of the CAD: x the way the wheel rolls, y away from the reader, z up, 0 = the floor; seen from the walker's right. Wheel, fork and pin are
the CAD's own parts in the CAD's own poses: `rolled` is the turn in degrees since the arrow pointed down, and the wheel stands at x = 500 mm x
rolled / 360. The card handle, its tape, the floor tape and the paper strips are simple solids of the real sizes. People are flat drawings to scale.
Before page 6 no picture shows how far one turn goes: the second floor tape is cut off or in a picture of its own.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

INK = C.INK
VIEW = (18, 24)                           # the one viewpoint of the steps
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MS+4")
M = P.cad("experiments/MS+4/cad/ms_plus_4.py")
N = P.num("nums", lambda: dict(R=M.R, edge=M.EDGE, lean=M.LEAN, mark=M.DISC_T + M.MARK_H, xm=M.X_MID, x0=M.X0, x1=M.X1, y0=M.CROWN_Y0 + M.CROWN_T, tw=M.TREAD_W,
                               r1=math.hypot(M.SPIG_W / 2, M.H / 2 - M.SPIG_C) + M.CARD_WALL + 0.3, len2=M.handle_len(2), card=M.CARD_L, over=M.CARD_OVER,
                               zax=M.Z_AX, arml=M.X_ARM_L, xleaf=M.X_LEAF, nub=M.NUB_R, h=M.H, click=360 - (M.LEAN0 - M.LEAN), headt=M.PIN_HEAD_T,
                               putin=M.TREAD_W + M.X_NUB, plen=M.PIN_LEN))
R, EDGE, LEAN = N["R"], N["edge"], N["lean"]
D = 2 * R
CA, SA = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
YELLOW, CARD, CLEAR, FLOOR, FTAPE, PAPERS = "#ffd34d", "#f3ead6", "#bcdcf0", "#e6dfd0", C.LEAF, "#ffffff"
SLIT = "#1b1030"
YF = -(N["mark"]) - N["xm"]                # world y of the marks' faces
YC = -N["xm"] - N["tw"] / 2                # world y of the middle of the wheel's edge


# ---------------------------------------------------------------- parts
def fork_w(bend):
    return M.fork_in_use(M.LEAN, 0, M.fork(bend))


def tube(y0, y1, r, wall=1.0):
    """a rolled card tube in the fork frame"""
    from build123d import Align, Cylinder, Pos, Rot
    a = (Align.CENTER, Align.CENTER, Align.MIN)
    return Pos(M.X_MID, y0, M.Z_AX) * Rot(-90, 0, 0) * (Cylinder(r, y1 - y0, align=a) - Cylinder(r - wall, y1 - y0, align=a))


def slit_dark():
    """fills the slit of the pin's tail (pin frame), a hair below its faces"""
    from build123d import Align, Box, Pos
    n = M.SPLIT_L - 0.4
    return Pos(M.PIN_LEN - M.SPLIT_L + 0.2, 0, 0.2) * Box(n, M.SPLIT_W - 0.02, 2 * M.PIN_FLAT - 0.4, align=(Align.MIN, Align.CENTER, Align.MIN))


def ring_string():
    """a string laid once round the wheel's edge, wheel frame, drawn 3 mm thick"""
    from build123d import Pos, Torus
    return Pos(0, 0, M.TREAD_W / 2) * Torus(M.R + 1.5, 1.5)


def end_cap(y1, r):
    """the folded and taped, blunt top end"""
    from build123d import Align, Axis, Cylinder, Pos, Rot, fillet
    c = Cylinder(r, 26, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c = fillet(c.edges().group_by(Axis.Z)[-1], 7)
    return Pos(M.X_MID, y1 - 24, M.Z_AX) * Rot(-90, 0, 0) * c


def arm_tape(side, thick=0.7):
    """a strip of tape from the arm's outer face over the shoulder onto the card tube; thick: drawn thickness (thicker where it is seen edge-on)"""
    from build123d import Pos, extrude
    s = -1 if side == "leaf" else 1
    xa = M.X0 if side == "leaf" else M.X1
    xt = M.X_MID + s * (N["r1"] + 0.2)
    t = thick * s
    y = N["y0"]
    p = [(xa, 58), (xa, y + 1), (xt, y + 7), (xt, y + 42), (xt + t, y + 42), (xt + t, y + 7.4), (xa + t, y + 1.4), (xa + t, 58)]
    return Pos(0, 0, 1.5) * extrude(M.poly(*p), amount=11)


Y0 = N["y0"]
Y1 = Y0 + N["card"]
Y2 = Y1 - N["over"]
YE = Y0 + N["len2"]
RT = N["r1"]
P.add("wheel", lambda: M.wheel_in_use(0), YELLOW, marks=[("-y", YF)])
P.add("fork", lambda: fork_w(M.PRE), C.SKY)                                    # leaf at the low end of the ramp
P.add("fork_top", lambda: fork_w(M.PRE + M.LIFT), C.SKY, id="fork", label="fork")
P.add("fork_open", lambda: fork_w(M.TREAD_W + M.X_NUB + 0.4), C.SKY, id="fork", label="fork")   # leaf held back
P.add("fork_open_f", lambda: M.fork(M.TREAD_W + M.X_NUB + 0.4), C.SKY, id="fork", label="fork")
P.add("fork_flat", lambda: M.fork(), C.SKY, id="fork", label="fork")
P.add("wheel_flat", lambda: M.wheel(), YELLOW, id="wheel", label="wheel", marks=[N["mark"]])
P.add("pin", lambda: M.pin_in_use(M.LEAN), C.PLUM)
P.add("pin_flat", lambda: M.pin(), C.PLUM, id="pin", label="pin")
P.add("slit", lambda: M._world(M.LEAN) * M.pin_in_fork(slit_dark()), SLIT, id=None)      # the gap in the pin's tail, drawn dark so that it reads as a gap
P.add("slit_flat", lambda: slit_dark(), SLIT, id=None)
W = lambda f: (lambda: M._world(M.LEAN) * f())
T1, T2 = lambda: tube(Y0, Y1, RT), lambda: tube(Y2, YE - 2, RT + 1.2)
JB = lambda: tube(Y2 - 9, Y2 + 9, RT + 1.7, 1.6)
CAP = lambda: end_cap(YE, RT + 1.6)
TL, TR = lambda: arm_tape("leaf"), lambda: arm_tape("plain")
for n, f, c in (("card1", T1, CARD), ("card2", T2, "#e9dcc0"), ("joint", JB, CLEAR), ("cap", CAP, CLEAR), ("tapeL", TL, CLEAR), ("tapeR", TR, CLEAR)):
    P.add(n, (lambda f=f: M._world(M.LEAN) * f()), c, id=None)
    P.add(n + "_f", f, c, id=None)
for n, side, th in (("tapeL_f", "leaf", 2.8), ("tapeR_f", "plain", 2.8), ("tapeL_s", "leaf", 6), ("tapeR_s", "plain", 6)):             # seen edge-on on page 2: thick enough to show its colour
    P.add(n, (lambda side=side, th=th: arm_tape(side, th)), CLEAR, id=None)
P.add("sheet1", lambda: tube(Y0, Y1, RT + 0.4, 1.4), CARD, id=None)
P.add("floor", lambda: C.block(4000, 700, 6), FLOOR, id=None)
P.add("linetape", lambda: C.block(20, 190, 0.5), FTAPE, id=None)
P.add("shadow", lambda: C.block(120, 16, 0.2), "#b9b09c", id=None)
P.add("strip", lambda: C.block(D, 28, 0.6), PAPERS, id=None)
P.add("string", lambda: ring_string(), C.CORAL, id=None)
HANDLE = ["card1", "card2", "joint", "cap", "tapeL", "tapeR"]
ALL = ["wheel", "fork", "pin"]


def fdir(d):
    """a move of d mm along the fork towards the handle, in the world"""
    return (-CA * d, 0.0, SA * d)


def fw(x, y, z):
    """fork frame -> world (M._world)"""
    zz = z - N["zax"]
    return (-CA * y + SA * zz, x - N["xm"], R + SA * y + CA * zz)


def ground(sc, tapes=(), floor=True):
    if floor:
        sc.put("floor", at=(800, 60, -6))
    for x in tapes:
        sc.put("linetape", at=(x, YC - 12, 0))


def rig(sc, rolled=0.0, x=None, up=0.0, fork="fork", handle=True, pin=True, wheel=True):
    """the finished wheel after a turn of `rolled` degrees; returns the wheel item"""
    x = EDGE * rolled / 360 if x is None else x
    w = None
    if wheel:                                                # turn round the axle: clockwise seen from -y
        a = math.radians(rolled)
        # the item turns about the world's y axis through (0, 0, R)
        w = sc.put("wheel", tilt=[("y", rolled)], at=(x - R * math.sin(a), 0, up + R - R * math.cos(a)))
    if fork:
        sc.put(fork, at=(x, 0, up))
    if pin:
        sc.put("pin", at=(x, 0, up))
        sc.put("slit", at=(x, 0, up))
    if handle:
        for n in HANDLE:
            sc.put(n, at=(x, 0, up))
    return w


def edge_pt(deg, x=0.0, up=0.0, r=R, y=YC):
    """a point of the wheel's edge; deg: 0 = front, 90 = top"""
    return (x + r * math.cos(math.radians(deg)), y, up + R + r * math.sin(math.radians(deg)))


# ---------------------------------------------------------------- flat drawing
class Map:
    """world mm (x right, z up) -> picture mm: world point (0, 0) lies at (ox, oy)"""

    def __init__(self, k, ox, oy):
        self.k, self.ox, self.oy = k, ox, oy

    def __call__(self, x, z):
        return self.ox + x * self.k, self.oy - z * self.k


def path(pts, fill="none", w=0.4, stroke=INK, close=True, extra=""):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + ("Z" if close else "")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'


def rect(x, y, w, h, fill, lw=0.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"' + (f' stroke="{INK}" stroke-width="{lw}"/>' if lw else "/>")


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


def person(m, x, eye, look=0.0, far=None, near=None, cols=KID, lw=0.32, stride=260.0, part="all"):
    """someone walking to the right in profile, eye at (x, eye). look: head turned up by (deg); far / near: world points the far / near hand holds.
    part: "body" (all but the near arm) or "arm" (the near arm alone, drawn over what it holds)"""
    s = eye / 1300.0
    q = lambda dx, dz: m(x + dx * s, eye + dz * s)
    c, sn = math.cos(math.radians(look)), math.sin(math.radians(look))
    h = lambda dx, dz: q(dx * c - dz * sn, dx * sn + dz * c)
    k = m.k * s
    sh = (-62, -205)
    Wk = lambda p: ((p[0] - x) / s, (p[1] - eye) / s)

    def arm(to, side):
        b = Wk(to)
        e = elbow(sh, b, 215, 235, side)
        t = 0.74
        p = q(*b)
        return (limb([q(*sh), q(*e), q(*b)], 50 * k, cols["skin"], lw) + limb([q(*sh), q(sh[0] + (e[0] - sh[0]) * t, sh[1] + (e[1] - sh[1]) * t)], 72 * k, cols["shirt"], lw)
                + f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="{31 * k:.2f}" fill="{cols["skin"]}" stroke="{INK}" stroke-width="{lw}"/>')
    if part == "arm":
        return arm(near, 1)
    o = []
    g = -1300
    for dx, lift, d2 in ((stride * 0.62, 0, 0), (-stride * 0.55, 34, 1)):          # far leg in front, near leg behind, its heel up
        hip, kn, an = (-45, -650), (-28 + dx * 0.62, (-650 + g) / 2 + 12), (-52 + dx, g + 75 + lift)
        o.append(limb([q(*hip), q(*kn), q(*an)], 96 * k, cols["legs"], lw))
        a = math.radians(-14 if d2 else 0)
        f = [(-105, 0), (-112, 45), (-95, 84), (-12, 84), (30, 52), (95, 40), (122, 18), (120, 0)]
        o.append(path([q(dx + 122 + (u - 122) * math.cos(a) - v * math.sin(a), g + (u - 122) * math.sin(a) + v * math.cos(a)) for u, v in f], cols["shoe"], lw))
    torso = smooth([(-100, -160), (-28, -162), (12, -215), (28, -330), (22, -520), (24, -690), (-35, -712), (-108, -690), (-118, -520), (-138, -330), (-134, -215)])
    o.append(path([h(-112, -40), q(-112, -170), q(-70, -186), q(-26, -168), h(-24, -80)], cols["skin"], lw))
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
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{max(6.5 * k, 0.3):.2f}" fill="{INK}"/>')
    o.append(path([h(12, -68), h(-4, -66), h(-14, -60)], w=lw, close=False))
    if far:
        o.append(arm(far, 1))
    if near == "down":
        o.append(arm((x - 30 * s, eye - 650 * s), 1))
    return "".join(o)


def flat_rig(pic, m, x, rolled=0.0, lw=0.3, marks=True):
    """the finished wheel from the side, at world place x of a flat map"""
    sc = C.Scene(P)
    rig(sc, rolled, x=0)
    pr = C.Proj(sc, (0, 0))
    x0, y0, x1, y1 = pr.bounds()
    px, py = m(x + x0, y1)
    fr = C.Frame(pr, (x0, y0, x1, y1), (px, py, (x1 - x0) * m.k, (y1 - y0) * m.k))
    pic.add(fr.draw(lw=lw))
    pic.frames.append(fr)
    pic.parts = P
    return fr


KID_EYE = 1130.0                          # a child of about 1.22 m
HAND1, HAND2 = 75, 135                    # the two hands, mm below the handle's top end
HX, HZ = -CA * YE, R + SA * YE            # the hand end of the handle, for a wheel at x = 0


def on_handle(back):
    """a point of the handle, `back` mm below its top end"""
    return HX + CA * back, HZ - SA * back


def walker(pic, m, x, rolled=0.0, lw=0.3, grown=True, look=-8):
    """the child walks with the wheel (its axle at world x) on the left side, the far side here: the numbers face the child. The handle end is beside
    the body, hidden by it; both hands hold it just in front. The grown-up walks behind, on the far side"""
    if grown:
        pic.add(person(m, x + HX - 330, 1560, look=-10, near="down", cols=BIG, lw=lw, stride=330))
    a, b = on_handle(HAND1), on_handle(HAND2)
    px = x + HX + 22
    fr = flat_rig(pic, m, x, rolled, lw=lw)
    pic.add(person(m, px, KID_EYE, look=look, far=(x + b[0], b[1]), lw=lw))
    f = m(x + b[0], b[1])                                      # the fingers of the far hand round the handle
    pic.add(limb([(f[0] - 9 * m.k, f[1] - 13 * m.k), (f[0] + 9 * m.k, f[1] + 13 * m.k)], 30 * m.k, C.SKIN_CHILD, lw))
    pic.add(person(m, px, KID_EYE, near=(x + a[0], a[1]), lw=lw, part="arm"))
    return fr


FIGS = {}


def fig(f):
    FIGS[f.__name__.replace("_", "-")] = f
    return f


# ---------------------------------------------------------------- page 1
@fig
def hero():
    pic = C.Picture("hero", "The finished measuring wheel: a yellow wheel with an arrow and numbers, in a blue fork with a long card handle. In the round picture a child walks with it, both hands at the top of the handle, "
                    "beside a grown-up.", size=(174, 92), page=1, kind="cover", state=ALL, shows_answer=False, hides="no distance and no second tape")
    sc = C.Scene(P)
    ground(sc, [0])
    rig(sc)
    fr = pic.scene(sc, VIEW, crop=((92, 0, 112), 222))
    x, y, r = 132, 46, 39
    m = Map(2 * r / 2150, x + 11, y + 29)
    tmp = C.Picture("tmp", "", size=(174, 92))
    walker(tmp, m, 160, 60, lw=0.28)
    bg = rect(x - r, y - r, 2 * r, 2 * r, C.BG) + rect(x - r, m(0, 0)[1], 2 * r, r, FLOOR) + path([(x - r, m(0, 0)[1]), (x + r, m(0, 0)[1])], w=0.35, close=False)
    pic.add(C._clipped(bg + "".join(tmp.over), f'<circle cx="{x}" cy="{y}" r="{r}"/>') + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.7"/>')
    pic.pointer(fr, 4, 34, "card handle", front_of_tube(Y0 + 54), anchor="start")
    pic.pointer(fr, 4, 80, "start line", (0, -60, 0.5), anchor="start")
    pic.save(man)


def front_of_tube(y, up=0.0, o=(0, 0, 0)):
    """a point on the near side of the lower card tube, y along the fork"""
    a = fw(N["xm"] - RT * 0.8, y, N["zax"] + RT * 0.6)
    return tuple(u + v for u, v in zip(a, (o[0], o[1], o[2] + up)))


@fig
def parts():
    pic = C.Picture("parts", "The three printed parts with their names: wheel, fork and pin.", size=(98, 66), page=1, kind="bom", state=ALL, shows_answer=False, hides="parts only")
    sc = C.Scene(P)
    w = sc.put("wheel_flat", at=(0, 0, 0))
    f = sc.put("fork_flat", at=(118, -62, 0))
    p = sc.put("pin_flat", at=(162, -62, 0), rz=70)
    sc.put("slit_flat", at=(162, -62, 0), rz=70)
    fr = pic.scene(sc, (48, -12), room=(7, 1, 7.5, 1))
    pic.pointer(fr, 15, 6, "wheel ×1", w.pt((-50, 55, 1.2)))
    pic.pointer(fr, 50, 60, "arrow", w.pt((2, -66, 2)))
    pic.pointer(fr, 71, 60, "fork ×1", f.pt((N["x0"] + 2, 4, N["h"])))
    pic.pointer(fr, 89, 60, "pin ×1", p.pt((11, 0, 6.6)))
    pic.pointer(fr, 80, 6, "stub", f.pt((N["xm"], Y0 + 25, N["h"])))
    pic.pointer(fr, 90, 22, "leaf", f.pt((N["xleaf"] - 1, 60, N["h"])))
    pic.save(man)


# ---------------------------------------------------------------- pages 2 and 3, the grown-up
def number_side(i, off):
    """world point on the number side, `off` mm inside number i, towards the axle (arrow down)"""
    a, r = math.radians(-90 + 36 * i), M.R - M.TREAD_T - 12 - off
    return (r * math.cos(a), YF, R + r * math.sin(a))


@fig
def adult_fit():
    pic = C.Picture("adult-fit", "The wheel goes into the fork. The numbers look towards the leaf. The pin waits beside the hole.", size=(77, 46), page=2, kind="inset",
                    state=ALL, shows_answer=False, hides="nothing: no roll yet")
    sc = C.Scene(P)
    d = 64
    rig(sc, fork=None, handle=False, pin=False)
    o = fdir(d)
    add = lambda q: tuple(u + v for u, v in zip(o, q))
    sc.put("fork", at=o)
    sc.put("pin", at=(o[0], -62, o[2]))
    sc.put("slit", at=(o[0], -62, o[2]))
    fr = pic.scene(sc, (24, 40), box=(15, 1.2, 46, 43))
    pic.pointer(fr, 2, 6, "stub", add(fw(N["xm"], Y0 + 28, N["h"])), anchor="start")
    pic.pointer(fr, 2, 23, "pin", add((0, -62 + N["x0"] - N["headt"] - N["xm"], R)), anchor="start")
    pic.pointer(fr, 75, 8, "leaf", add(fw(N["xleaf"] - 1.5, 58, N["h"])), anchor="end")
    x, y = fr.w(number_side(2, 0))                              # a ring round the number 2, so that the line ends at a number
    w = C.tw("numbers", C.LAB) + 2.4
    pic.add(C.leader(75 - w / 2, 39, x + 1.6, y + 0.6, dot=False), f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.7" fill="none" stroke="{INK}" stroke-width="0.4"/>')
    pic.pointer(None, 75, 39, "numbers", (75 - w / 2, 39), anchor="end")
    pic.save(man)


@fig
def adult_handle():
    W_, H_ = 77, 57
    pic = C.Picture("adult-handle", "Above: the first tube of card sits on the stub, taped to both arms of the fork. Below: the second tube goes 10 cm over the first, with tape round the joint. The top end is folded in and taped.",
                    size=(W_, H_), page=2, kind="inset", state=["fork"], shows_answer=False, hides="nothing: no roll yet")
    v = (90, 90)
    sc = C.Scene(P)
    sc.put("fork_flat")
    for n in ("card1_f", "tapeL_f", "tapeR_f"):
        sc.put(n)
    up = -N["xm"]                                               # in this view the picture's up is -x of the fork frame
    a = pic.scene(sc, v, box=(0.3, 5.2, W_ - 0.6, 24), region=(-14, up - 30, 163, up + 30))
    pic.under[-1] = C._clipped(pic.under[-1], f'<rect x="0.5" y="0" width="{W_ - 1}" height="30.5"/>')
    s2 = C.Scene(P)
    s2.put("fork_flat")
    for n in HANDLE:
        s2.put(n + ("_s" if n.startswith("tape") else "_f"))
    b = pic.scene(s2, v, box=(3, 39.6, 71, 10))
    pic.add(path([(0.5, 31), (W_ - 0.5, 31)], w=0.35, close=False))
    pic.pointer(a, 25, 4.8, "tape on both arms", (N["x0"] - 1.6, 75, 12.5))
    c = a.w((N["x1"] + 0.7, 75, 7))
    pic.pointer(None, 56, 26.8, "card, rolled tight", a.w((N["xm"] + 6, 142, 20)))
    y = b.w((N["xm"], Y2, 20))[1] - 4.6
    l, q = b.w((N["xm"], Y2, 20))[0], b.w((N["xm"], Y1, 20))[0]
    pic.add(path([(l, y - 1.4), (l, y + 2)], w=0.35, close=False), path([(q, y - 1.4), (q, y + 2)], w=0.35, close=False),
            C.arrow((l + q) / 2, y, l, y, w=0.5, hs=2), C.arrow((l + q) / 2, y, q, y, w=0.5, hs=2), C.label((l + q) / 2, y - 2.4, "10 cm over"))
    pic.pointer(None, 34, 52.6, "tape all round", b.w((N["xm"] + 6, Y2, 20)))
    pic.pointer(None, 64, 52.6, "soft end", b.w((N["xm"] + 5, YE - 9, 20)))
    pic.save(man)
    return pic, a, b


@fig
def adult_hold():
    pic = C.Picture("adult-hold", "The child walks with the wheel. Both hands are at the top of the handle. The wheel is on the child's left side, its numbers towards the child. The grown-up walks beside the child and watches the path.", size=(77, 54), page=3, kind="inset",
                    state=ALL, omitted=["pin"], shows_answer=False, hides="no distance: no tape on the floor")
    m = Map(0.0282, 47, 51.4)
    pic.add(rect(0, m(0, 0)[1], 77, 10, FLOOR), path([(0, m(0, 0)[1]), (77, m(0, 0)[1])], w=0.35, close=False))
    walker(pic, m, 160, 60, lw=0.28)
    h = m(160 + on_handle(HAND1)[0], on_handle(HAND1)[1])
    pic.pointer(None, 75, 24, "both hands", (h[0] + 1.0, h[1]), anchor="end")
    pic.save(man)


@fig
def adult_store():
    pic = C.Picture("adult-store", "A finger and thumb pinch the split tail of the pin. Then the pin is pushed back through the arm.", size=(77, 36), page=3, kind="inset", state=ALL, shows_answer=False, hides="nothing: clean-up")
    sc = C.Scene(P)
    rig(sc)
    fr = pic.scene(sc, (20, 150), crop=(fw(N["x1"], 4, N["zax"]), 34))
    t = fw(N["x1"] + 3, 0, N["zax"])
    x, y = fr.w(t)
    u, v = fr.w(fw(N["x1"] + 3, 0, N["zax"] + 4)), fr.w(fw(N["x1"] + 3, 0, N["zax"] - 4))
    L = math.dist(u, v)
    ux, uy = (u[0] - v[0]) / L, (u[1] - v[1]) / L
    for k in (1, -1):                                          # thumb and finger, one on each half of the tail
        pic.add(limb([(x + k * ux * 20 - (16 if k * ux < 0 else 0), y + k * uy * 20 + 5), (x + k * ux * 8.6, y + k * uy * 8.6)], 8.2, C.SKIN, 0.42))
    pic.pointer(fr, 74, 7, "split tail", (x + ux * 2.6, y + uy * 2.6), anchor="end")
    pic.save(man)


# ---------------------------------------------------------------- page 4
S = (84, 49)


@fig
def step_1():
    pic = C.Picture("step-1", "Step 1: the child holds the wheel upright by its edge with both hands. The fork comes down over it from above. The leaf is on the side of the numbers. In the round picture a grown-up's finger and thumb press the leaf "
                    "against its arm.", size=S, page=4, kind="build", step=1, state=["wheel", "fork"], new=[("wheel", 1), ("fork_open", 1)], chips_at="right", shows_answer=False, hides="nothing: no roll yet")
    sc = C.Scene(P)
    ground(sc)
    o = fdir(66)
    rig(sc, fork=None, handle=False, pin=False)
    sc.put("fork_open", at=o)
    for n in HANDLE:
        sc.put(n, at=o)
    fr = pic.scene(sc, VIEW, crop=((40, 0, 96), 172))
    x, y = fr.w(edge_pt(-22))
    pic.add(C.hand(x - 1, y - 0.5, 1.0, -20, "flat"))
    x, y = fr.w(edge_pt(196))
    pic.add(C.hand(x + 1, y, 1.0, 194, "flat"))
    a, b = (tuple(u + v for u, v in zip(o, fw(N["x0"] - 4, yy, N["zax"]))) for yy in (62, 20))
    p, q = fr.w(a), fr.w(b)
    pic.arrow(fr, (p[0] - 6, p[1] + 3), (q[0] - 6, q[1] + 3), "wheel edge, into the fork")
    z = C.Scene(P)
    z.put("fork_open_f")
    P2 = C.Proj(z, (90, 0))
    cx, cy, r, hf = 68.5, 21.5, 13.0, 27.0
    zz = C.Frame(P2, (N["xm"] - hf, 46 - hf, N["xm"] + hf, 46 + hf), (cx - r, cy - r, 2 * r, 2 * r))
    lx, ly = zz.w((N["xleaf"] - 5.6 * 0.6, 50, 14))
    ax, ay = zz.w((N["x0"], 50, 14))
    inner = zz.draw(lw=0.45) + limb([(ax - 12, ay + 5), (ax - 3.6, ay + 0.8)], 6.4, C.SKIN, 0.42) + limb([(lx + 13, ly - 5), (lx + 3.6, ly - 0.6)], 6.0, C.SKIN, 0.42)
    circ = f'<circle cx="{cx}" cy="{cy}" r="{r}"'
    t = fr.w(tuple(u + v for u, v in zip(o, fw(N["xleaf"], 52, N["h"]))))
    pic.add(C.leader(cx - r * 0.95, cy - r * 0.3, *t, dot=False), circ + f' fill="{C.BG}"/>' + C._clipped(inner, circ + "/>") + circ + f' fill="none" stroke="{INK}" stroke-width="0.7"/>')
    pic.pointer(None, 76, 38.6, "leaf", zz.w((N["xleaf"] - 5.2, 32, 14)))
    pic.save(man)


@fig
def step_2():
    pic = C.Picture("step-2", "Step 2: a grown-up's hand pushes the pin through the first arm, the wheel and the second arm. The round picture shows the other side: the split tail has clicked in behind the arm.", size=S, page=4, kind="build", step=2,
                    state=ALL, new=[("pin", 1)], chips_at="right", shows_answer=False, hides="nothing: no roll yet")
    sc = C.Scene(P)
    ground(sc)
    rig(sc, pin=False)
    p = sc.put("pin", at=(0, -58, 0))
    sc.put("slit", at=(0, -58, 0))
    fr = pic.scene(sc, VIEW, crop=((40, 0, 96), 172))
    h = (0, -58 + N["x0"] - N["headt"] - N["xm"], R)
    x, y = fr.w(h)
    pic.add(C.hand(x - 1.6, y + 1.0, 1.05, 200, "pinch", cuff=C.GROWN))
    x, y = fr.w(edge_pt(-24))
    pic.add(C.hand(x - 1, y - 0.5, 1.0, -20, "flat"))
    s = fr.w((0, -46, R))
    e = fr.w((0, N["x0"] - N["xm"], R))
    dx, dy = 2.0, 5.2
    pic.arrow(fr, (s[0] + dx - 3, s[1] + dy + 1.3), (e[0] + dx, e[1] + dy), "fork.hole in the leaf arm")
    z = C.Scene(P)
    rig(z)
    pic.zoom(None, fw(N["x1"], 5, N["zax"]), 17, (68.5, 21.5), 13.0, sc=z, view=(20, 150))
    pic.add(C.word(74, 39.6, "Click!"), C.label(72.5, 46.6, "other side"))
    pic.save(man)


def grip(fr, up, y=None):
    """the grown-up's fist closed round the card tube, y mm along the fork: past the end of the arm tape, 6 cm and more above the fork's crown"""
    y = Y0 + 94 if y is None else y
    c = lambda d: fr.w(fw(N["xm"], y + d, N["zax"]))
    (x, yy), (x1, y1) = c(0), c(10)
    L = math.dist((x, yy), (x1, y1))
    k = L / 10                                                  # picture mm per mm along the tube
    ux, uy = (x1 - x) / L, (y1 - yy) / L                         # up the tube
    vx, vy = uy, -ux                                             # across it
    if vx > 0:
        vx, vy = -vx, -vy                                        # towards the arm, on the left
    q = lambda a, b: (x + ux * a * k + vx * b * k, yy + uy * a * k + vy * b * k)
    r = RT + 1.5
    o = limb([q(0, r + 16), q(0, r + 62)], 46 * k, C.SKIN, 0.42)                       # wrist
    o += limb([q(0, r + 60), q(0, r + 160)], 62 * k, C.GROWN, 0.42)                    # sleeve
    o += limb([q(-14, r + 12), q(14, r + 12)], 50 * k, C.SKIN, 0.42)                    # back of the hand
    for a in (-28, -9.5, 9.5, 28):                                                      # four fingers across the tube
        o += limb([q(a, r + 10), q(a, -r + 1)], 17 * k, C.SKIN, 0.36)
    return o


@fig
def step_3():
    pic = C.Picture("step-3", "Step 3: a grown-up's hand holds the handle, the wheel is off the floor. A child's flat hand turns the wheel by its front edge, the way of the curved arrow. The arrow points straight down.", size=S, page=4, kind="build", step=3,
                    state=ALL, shows_answer=False, no_new_parts_reason="the finished wheel is turned", hides="the wheel turns in the air: no distance")
    sc = C.Scene(P)
    ground(sc)
    up = 34
    rig(sc, up=up)
    sc.put("shadow", at=(0, YC, 0))
    fr = pic.scene(sc, VIEW, crop=((30, 0, 139), 248))
    x, y = fr.w(edge_pt(8, up=up))
    pic.add(C.hand(x - 0.8, y, 1.05, 4, "flat"))
    pts = [fr.w(edge_pt(a, up=up, r=R + 13)) for a in range(72, 27, -2)]
    pic.add(C.poly_arrow(pts))
    pic._aim(fr, pts[-1], edge_pt(28, up=up, r=R + 13), "wheel.edge, clockwise")
    pic.add(grip(fr, up))
    a = fr.w((0, YC, 0))
    pic.add(C.label(a[0] + 29, 46.4, "off the floor"))
    pic.add(C.word(70, 12, "Click!"))
    pic.save(man)


@fig
def step_4():
    pic = C.Picture("step-4", "Step 4: the wheel stands on a strip of tape on the floor. Its arrow points straight down at the tape.", size=S, page=4, kind="build", step=4,
                    state=ALL, shows_answer=False, no_new_parts_reason="the finished wheel is set on the line", hides="only the start line: no second tape")
    sc = C.Scene(P)
    ground(sc, [0])
    rig(sc)
    fr = pic.scene(sc, VIEW, crop=((40, 0, 78), 172))
    a = fr.w((0, YF, 0))
    pic.add(C.arrow(a[0] - 13, a[1] - 11, a[0] - 13, a[1] + 1))
    pic.arrows.append({"target": "start line, straight down", "tip_gap_mm": 0})
    pic.zoom(fr, (0, YF, 13), 21, (67, 19), 14.0)
    pic.pointer(fr, 58, 42.5, "start line", (4, -60, 0.5))
    pic.save(man)


def guess(n, name, alt, lab):
    pic = C.Picture(name, alt, size=(55, 28), page=4, kind="guess", step=5, state=ALL, shows_answer=False, no_new_parts_reason="a guess", hides="one of three guesses; nothing says which is right")
    sc = C.Scene(P)
    ground(sc, [0] + ([n * D] if n else []))
    for i in range(n):
        sc.put("strip", at=((i + 0.5) * D, YC - 62, 0))
    rig(sc)
    v = (24, 0)
    fr = pic.scene(sc, v, crop=((125, 0, 64), 218))
    if not n:
        y = YC - 62
        pic.add(C.arrow(*fr.w((12, y, 0)), 53, fr.w((12, y, 0))[1], dash="2.4 1.5"))
        pic.arrows.append({"target": "out of the picture", "tip_gap_mm": 0})
    pic.add(C.boxed(38 if n else 34.5, 6, lab))
    pic.save(man)


@fig
def guess_a():
    guess(1, "guess-a", "Guess A: one wheel strip lies on the floor between the start line and the second tape.", "1 strip")


@fig
def guess_b():
    guess(2, "guess-b", "Guess B: two wheel strips lie end to end between the start line and the second tape.", "2 strips")


@fig
def guess_c():
    guess(0, "guess-c", "Guess C: a dashed arrow runs from the start line out of the picture.", "more than 3")


# ---------------------------------------------------------------- page 5
S5 = (84, 40)
@fig
def step_6():
    W_, H_ = S5
    pic = C.Picture("step-6", "Step 6, two pictures. Left: the wheel rolls and clicks; its arrow does not point straight down yet. Right: the wheel has rolled on a little, the arrow points straight down. A new tape lies under it.", size=S5, page=5, kind="try", step=6,
                    state=ALL, shows_answer=False, no_new_parts_reason="the finished wheel rolls", hides="the start line is outside both pictures: no distance to see")
    for k, (rolled, tape) in enumerate(((N["click"] + 2, None), (360, EDGE))):
        sc = C.Scene(P)
        X = EDGE * rolled / 360
        ground(sc, [tape] if tape else [])
        rig(sc, rolled)
        w = W_ / 2
        P2 = C.Proj(sc, VIEW)
        cx, cy = P2.p((X + 4, 0, 74))
        hw = 109
        reg = (cx - hw, cy - hw * H_ / w, cx + hw, cy + hw * H_ / w)
        fr = C.Frame(P2, reg, (k * w, 0, w, H_))
        pic.parts = P
        pic.under.append(fr.draw(crop=True))
        pic.frames.append(fr)
        if k == 0:
            a, b = fr.w((X - 10, YC - 46, 0)), fr.w((X + 78, YC - 46, 0))
            pic.arrow(fr, a, b, "the way it rolls")
            pic.add(C.word(27, 7.4, "Click!"))
        else:
            pic.add(C.boxed(k * w + 29, 6, "Stop!"))
            pic.pointer(fr, k * w + 30, 37, "tape", (X + 3, -62, 0.5))
    pic.add(f'<path d="M{W_ / 2},0V{H_}" stroke="{INK}" stroke-width="0.45"/>')
    pic.save(man)


@fig
def step_7():
    pic = C.Picture("step-7", "Step 7: the wheel strip lay with its end on the middle of the start line; its first place is dashed. Now it lies one strip further. One finger marks the place where the two meet.", size=S5, page=5, kind="try", step=7,
                    state=[], shows_answer=False, no_new_parts_reason="paper and tape only", hides="the second tape is outside the picture; only two places of the strip")
    sc = C.Scene(P)
    ground(sc, [0])
    y = YC - 30
    sc.put("strip", at=(D / 2, y, 0), ghost=True)
    s = sc.put("strip", at=(1.5 * D, y, 0))
    fr = pic.scene(sc, (48, 0), crop=((163, y, 0), 205))
    x, yy = fr.w((D, y - 14, 0))
    pic.add(C.hand(x, yy + 0.6, 1.1, -68, "point"))
    x, yy = fr.w((1.86 * D, y, 0))
    pic.add(C.hand(x, yy, 1.1, 40, "pinch"))
    a, b = fr.w((D * 0.5, y + 14, 0)), fr.w((D * 1.42, y + 14, 0))
    pic.arrow(fr, (a[0], a[1] - 2.6), (b[0], b[1] - 2.0), "strip, its next place", bend=5.0)
    pic.pointer(fr, 14, 36, "start line", (0, YC - 85, 0.5))
    pic.pointer(fr, 68, 36, "wheel strip", s.pt((D * 0.18, -5, 0.6)))
    pic.save(man)


@fig
def step_8():
    pic = C.Picture("step-8", "Step 8: the child walks along a path with the wheel, the wheel on the left side, both hands at the top of the handle, and counts the clicks aloud. The grown-up walks beside. The start line is behind them, a second tape marks the end of the path in front.", size=S5, page=5, kind="try", step=8,
                    state=ALL, omitted=["pin"], shows_answer=False, no_new_parts_reason="the finished wheel rolls along a path", hides="the distance: no length and no total of the clicks is shown")
    m = Map(0.021, 46, 37.4)
    pic.add(rect(0, m(0, 0)[1], 84, 10, FLOOR), path([(0, m(0, 0)[1]), (84, m(0, 0)[1])], w=0.35, close=False))
    X = 380                                                     # four clicks after the start line: 3 turns and the way to the click
    gone = 3 * EDGE + EDGE * (N["click"] + 2) / 360
    a, b = m(X - gone - 40, 0), m(X - gone + 40, 0)
    c, d = m(1320, 0), m(1400, 0)
    for p, q in ((a, b), (c, d)):
        pic.add(rect(p[0], p[1] - 0.2, q[0] - p[0], 1.4, FTAPE, 0.3))
    walker(pic, m, X, 360 * gone / EDGE % 360, lw=0.26)
    pic.pointer(None, 2, 28.5, "start", ((a[0] + b[0]) / 2, a[1] + 0.4), anchor="start")
    pic.pointer(None, 82, 28.5, "end", ((c[0] + d[0]) / 2, c[1] + 0.4), anchor="end")
    x, y = m(X, 150)
    pic.add(C.word(x + 10, y - 11, "Click!"))
    h = m(HX + X + 90, KID_EYE - 60)
    pic.add(path([(h[0] + 3.2, h[1] + 0.4), (h[0] + 9, h[1] - 3), (h[0] + 9, h[1] + 0.6)], C.PAPER, 0.45), C.boxed(h[0] + 18, h[1] - 3, "3 … 4 …"))
    pic.arrow(None, (x + 4, y + 1.2), (x + 17, y + 1.2), "the way it rolls", tip=(x + 17, y + 1.2))
    pic.save(man)


@fig
def step_9():
    pic = C.Picture("step-9", "Step 9: the wheel comes down on the start line again, its arrow points straight down. A note has two rows for the clicks: first time and second time, both empty.", size=S5, page=5, kind="try", step=9,
                    state=ALL, shows_answer=False, no_new_parts_reason="the same wheel, the same path", hides="the note is empty")
    sc = C.Scene(P)
    ground(sc, [0])
    up = 40
    rig(sc, up=up)
    fr = pic.scene(sc, VIEW, crop=((60, 0, 100), 212))
    a = fr.w((0, YF, up))
    b = fr.w((0, YF, 0))
    x = a[0] - 12
    pic.arrow(fr, (x, b[1] - 13), (x, b[1] - 1), "start line")
    X, Y = 48, 5
    pic.add(rect(X, Y, 33, 29, C.PAPER, 0.45), C.text(X + 16.5, Y + 6.2, "Clicks"), path([(X + 2, Y + 8.6), (X + 31, Y + 8.6)], w=0.3, close=False),
            C.text(X + 3, Y + 16, "1st time", anchor="start"), C.text(X + 3, Y + 25, "2nd time", anchor="start"),
            path([(X + 22, Y + 16.6), (X + 31, Y + 16.6)], w=0.4, close=False), path([(X + 22, Y + 25.6), (X + 31, Y + 25.6)], w=0.4, close=False))
    pic.save(man)


# ---------------------------------------------------------------- page 6
@fig
def answer():
    pic = C.Picture("answer", "The wheel at the start line, pale, and after one whole turn. Between the two tapes lie three wheel strips and a bit. One turn is about 50 cm.", size=(174, 43.5), page=6, kind="science",
                    state=ALL, shows_answer=True, hides="nothing: this is the answer")
    sc = C.Scene(P)
    ground(sc, [0, EDGE])
    y = YC - 62
    for i in range(3):
        sc.put("strip", at=((i + 0.5) * D, y, 0))
    sc.put("wheel", at=(0, 0, 0), ghost=True)
    rig(sc, 360)
    k = 388.0
    fr = pic.scene(sc, (24, 0), crop=((EDGE / 2, 0, 41), k))
    for i in range(3):
        pic.add(C.badge(*fr.w(((i + 0.5) * D, y, 0)), str(i + 1), r=2.9, size=4.2))
    a = fr.w((3 * D, y - 14, 0))
    b = fr.w((EDGE, y - 14, 0))
    e = fr.w((EDGE, y + 14, 0))
    pic.add(rect(a[0], e[1], b[0] - a[0], a[1] - e[1], C.CORAL, 0.4))
    pic.pointer(None, 122, 24.8, "and a bit", ((a[0] + b[0]) / 2, (a[1] + e[1]) / 2))
    p, q = fr.w((0, 0, 0)), fr.w((EDGE, 0, 0))
    pic.add(C.dim(p[0], 40.4, q[0], 40.4, "one turn: about 50 cm"))
    m = fr.w((EDGE / 2 - 25, 0, 2 * R))
    pic.arrow(fr, (m[0] - 20, m[1] + 8), (m[0] + 18, m[1] + 8), "the way it rolls")
    pic.save(man)


@fig
def science():
    pic = C.Picture("science", "The wheel has turned halfway. A red band shows its edge: half of it lies flat on the floor behind the wheel, the other half is still on the wheel, at the front.", size=(84, 28), page=6, kind="science",
                    state=ALL, shows_answer=True, hides="nothing: after the answer")
    sc = C.Scene(P)
    ground(sc)
    rolled = 180
    x = EDGE / 2
    rig(sc, rolled, handle=True)
    fr = pic.scene(sc, (6, 0), crop=((205, 0, 78), 262))
    z = lambda p: fr.w((p[0], YF, p[2]))
    band = [z(edge_pt(a, x=x, r=R - 1)) for a in range(90, -91, -3)]
    for col, w in ((INK, 2.5), (C.CORAL, 1.7)):
        pic.add(path(band, w=w, stroke=col, close=False), path([z((0, 0, 1)), z((x, 0, 1))], w=w, stroke=col, close=False))
    f = z((x * 0.42, 0, 1))
    pic.pointer(None, 15, 17, "laid down", f)
    pic.pointer(None, 73, 8, "not yet", z(edge_pt(35, x=x, r=R - 1)))
    pic.save(man)


@fig
def pi():
    pic = C.Picture("pi", "A string lies once round the edge of the wheel: round. A line with two heads goes across its middle: across.", size=(56, 33.5), page=6, kind="science", state=["wheel"], shows_answer=True, hides="nothing: after the answer")
    sc = C.Scene(P)
    w = sc.put("wheel_flat")
    sc.put("string")
    fr = pic.scene(sc, (90, 0), box=(2, 1.25, 31, 31))
    a, b = fr.w((-R, 0, 14)), fr.w((R, 0, 14))
    pic.add(C.dim(a[0], a[1], b[0], b[1], "across"))
    pic.pointer(fr, 45, 6, "round", (R * 0.80 + 0.9, R * 0.62 + 0.4, 5))
    pic.save(man)


def draw():
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f()
            print("drawn", n, flush=True)
    man.write()


if __name__ == "__main__":
    draw()
