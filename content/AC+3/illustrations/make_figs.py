#!/usr/bin/env python3
"""The pictures of the card AC+3 "The String Telephone", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/AC+3/illustrations/make_figs.py [name ...]
Every cup is the CAD solid, posed as in place_cup(): round hole at the top, the string leaves the middle of the floor. The
children are plain figures drawn in real mm (ear 0.55 m above the floor, as in the CAD); where the 4 m of string would not
fit, the string has a break (two slanted lines). Before page 6 no picture shows what comes through a floppy string.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("AC+3")
M = P.cad("experiments/AC+3/cad/ac_plus_3.py")
N = P.num("nums", lambda: dict(h=M.CUP_H, d=M.CUP_D, hy=M.HOLE_Y, seat=M.BOSS_T - M.DENT_DEEP, seat3=M.FLOOR_THICK - M.DENT_DEEP))
STR = C.CORAL
P.add("cup_thin", lambda: M.cup("thin"), C.SUN, label="thin cup")
P.add("cup_thick", lambda: M.cup("thick"), C.PLUM, label="thick cup")
KNOT = 5.4                                                     # 1.2 mm string, 4.5 widths across (the CAD's assumption)


def _knot():
    from build123d import Pos, Rot, Sphere, Torus
    k = Sphere(KNOT * 0.36)
    for r in (Rot(25, 0, 0), Rot(80, 0, 40), Rot(80, 0, -50)):
        k += r * Torus(KNOT / 2 - 1.1, 1.1)
    return k


P.add("knot", _knot, STR, id=None)
_n = [0]


def tube(sc, pts, d=1.6, **k):
    """string as a solid tube through world points"""
    from build123d import Circle, Plane, Spline, sweep
    q = tuple(tuple(round(float(v), 3) for v in p) for p in pts)

    def make(q=q, d=d):
        path = Spline(*q)
        return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(d / 2), path=path)
    _n[0] += 1
    nm = f"str{_n[0]}_{abs(hash((q, d))) % 10**8}"
    P.add(nm, make, STR, id=None)
    return sc.put(nm, **k)


def cup(sc, kind="cup_thin", at=(0, 0, 0), side=-1, **k):
    """the CAD's place_cup(): side -1 = rim to the left, the string leaves the middle of the floor to the right"""
    return sc.put(kind, at=at, rz=90, tilt=[("y", -90)] + ([("z", 180)] if side > 0 else []), **k)


# ================================================================ people, in real mm (origin: on the floor under the hips; y down)
KIDS = {"a": dict(skin="#e9b98f", hair="#5b3d2b", top=C.LEAF, legs="#4b5c78", long=True),
        "b": dict(skin="#a8704a", hair="#26211f", top="#3f86c8", legs="#6b5a4a", long=False),
        "g": dict(skin=C.SKIN, hair="#7b7f86", top="#b9c2cc", legs="#3e4a5a", long=False)}


TALK_X = 150                                      # the middle of the talker's cup floor: 24 mm from the lips to the rim, a finger-width that can be seen


class Kid:
    """under: behind the cup; over: the hand on the cup. at: where the middle of the cup's floor is, in picture mm"""

    def __init__(self, x, y, s, who, flip=False):
        self.x, self.y, self.s, self.flip, self.k = x, y, s, flip, KIDS[who]
        self.lw = 0.40 / s
        self.u, self.o = [], []

    def limb(self, pts, w, col, to=None):
        d = "M" + " ".join(f"{a},{b}" for a, b in pts)
        (self.u if to is None else to).extend(
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            for c, v in ((C.INK, w + 2 * self.lw), (col, w)))

    def shape(self, d, col, to=None, line=True):
        (self.u if to is None else to).append(f'<path d="{d}" fill="{col}"' + (f' stroke="{C.INK}" stroke-width="{self.lw:.1f}" stroke-linejoin="round"/>' if line else "/>"))

    def stroke(self, d, w=1.0, to=None):
        (self.u if to is None else to).append(f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="{self.lw * w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    def dot(self, x, y, r, col=C.INK, to=None):
        (self.u if to is None else to).append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')

    def pt(self, x, y):
        return self.x + (-x if self.flip else x) * self.s, self.y + y * self.s

    def g(self, body):
        return f'<g transform="translate({self.x:.2f},{self.y:.2f}) scale({-self.s if self.flip else self.s:.5f},{self.s:.5f})">' + "".join(body) + "</g>"

    # a hand that holds a cup by its wall, from below: palm under the cup, two fingers in front of the wall, thumb behind.
    # (cx, cy): the middle of the cup's floor; the cup reaches 30 mm to the rim at `d` (-1: rim to the left)
    def grip(self, cx, cy, elbow, shoulder, d=-1):
        k, m = self.k, cx + d * 15
        self.limb([shoulder, elbow, (m, cy + 62)], 56, k["top"], self.o)
        self.limb([(m, cy + 60), (m, cy + 52)], 40, k["skin"], self.o)
        for q in (-8, 8):
            self.limb([(m + q, cy + 48), (m + q, cy + 12)], 13, k["skin"], self.o)

    def side(self, pose="chest", eyes=True):
        """sits cross-legged, seen from the side, facing right. chest: the cup in front of the chest; talk: the cup a finger-width from the lips"""
        k = self.k
        if k["long"]:
            self.shape("M-105,-600Q-150,-480 -120,-380L-30,-380L-20,-600Z", k["hair"])
        self.limb([(-60, -70), (150, -110), (215, -50)], 92, k["legs"])
        self.limb([(215, -44), (60, -40)], 74, k["legs"])
        self.limb([(62, -34), (118, -30)], 58, k["skin"])
        self.shape("M-125,-40Q-150,-230 -105,-370Q-70,-425 -5,-415Q60,-400 70,-320Q85,-180 60,-45Q-30,-20 -125,-40Z", k["top"])
        self.limb([(-15, -440), (-10, -410)], 62, k["skin"])
        # head, facing right
        self.shape("M-90,-560Q-95,-670 0,-675Q88,-670 90,-590L108,-560Q110,-548 92,-546Q96,-470 20,-452Q-85,-450 -90,-560Z", k["skin"])
        self.shape("M-98,-520Q-125,-690 5,-698Q95,-692 94,-618Q40,-610 5,-640Q-10,-590 -40,-585Q-45,-520 -98,-520Z", k["hair"])
        self.stroke("M-28,-565q18,-22 32,2q4,24 -22,28", 0.9)
        if eyes:
            self.dot(58, -582, 9)
        if pose == "talk":
            self.shape("M70,-514Q92,-522 96,-514Q94,-504 72,-502Z", "#8c2f2a")
            c = (TALK_X, -512)
            self.grip(*c, elbow=(110, -330), shoulder=(-20, -355))
        else:
            self.stroke("M58,-506Q74,-494 90,-506")
            c = (232, -300)
            self.grip(*c, elbow=(60, -205), shoulder=(-20, -350))
        self.at = self.pt(*c)
        return self

    def front(self, ear=True, eyes="open", kind="listen"):
        """sits cross-legged, seen from the front. The cup is on the ear at the left of the picture, a flat hand over the other ear"""
        k = self.k
        if k["long"]:
            self.shape("M-104,-590Q-125,-440 -108,-390L108,-390Q125,-440 104,-590Z", k["hair"])
        self.shape("M-118,-50Q-125,-240 -132,-350Q-120,-412 -40,-418L40,-418Q120,-412 132,-350Q125,-240 118,-50Z", k["top"])
        self.limb([(110, -62), (225, -62), (20, -36)], 84, k["legs"])
        self.limb([(-110, -62), (-225, -62), (-20, -34)], 84, k["legs"])
        self.limb([(20, -30), (70, -30)], 52, k["skin"])
        self.limb([(0, -440), (0, -414)], 66, k["skin"])
        for q in (-1, 1):
            self.shape(f"M{q * 82},-585q{q * 24},-6 {q * 22},24q{-q * 2},26 {-q * 22},26Z", k["skin"])
        self.shape("M-86,-580Q-88,-672 0,-676Q88,-672 86,-580Q88,-452 0,-448Q-88,-452 -86,-580Z", k["skin"])
        self.shape("M-92,-572Q-104,-700 0,-704Q104,-700 92,-572Q76,-585 70,-628Q10,-600 -44,-640Q-72,-610 -92,-572Z", k["hair"])
        if eyes == "open":
            self.dot(-34, -562, 10)
            self.dot(34, -562, 10)
        self.stroke("M-26,-497Q0,-476 26,-497")
        self.stroke("M-4,-540q12,14 -4,18", 0.8)
        c = (-101 - N["h"], -556)
        self.grip(*c, elbow=(-205, -330), shoulder=(-108, -350), d=1)
        self.limb([(108, -350), (228, -372), (136, -486)], 56, k["top"], self.o)
        self.limb([(122, -504), (104, -540)], 42, k["skin"], self.o)
        for a, b in ((118, -596), (104, -612), (89, -614), (75, -602)):
            self.limb([(100 + (a - 96) * 0.4, -552), (a, b)], 13, k["skin"], self.o)
        self.limb([(110, -528), (99, -548)], 34, k["skin"], self.o)
        self.o[-2:] = self.o[-1:]                               # the palm runs into the fingers: no line between them
        self.at = self.pt(*c)
        return self


def set_cup(pic, kid, side, view, kind="cup_thin"):
    """the CAD cup at the kid's hand, at the kid's scale; body behind it, hand in front"""
    pic.under.append(kid.g(kid.u))
    X, Y = kid.at
    sc = C.Scene(P)
    it = cup(sc, kind, side=side)
    r = 75.0
    q = C.Proj(sc, view).p((0, 0, 0))
    fr = pic.scene(sc, view, box=(X - r * kid.s, Y - r * kid.s, 2 * r * kid.s, 2 * r * kid.s), region=(q[0] - r, q[1] - r, q[0] + r, q[1] + r), lw=0.32)
    pic.under.append(kid.g(kid.o))
    return fr, it


VL, VR = (10, 24), (10, -24)                     # the left cup shows its floor to the right, the right cup to the left


def cord(pts, w=1.0, gap=None, ground=C.BG):
    """string in the picture: a line through picture points; gap = (x, y): the break in a string that is too long for the page"""
    d = pts if isinstance(pts, str) else "M" + " ".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    o = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for c, v in ((C.INK, w + 0.55), (STR, w)))
    if gap:
        (x, y), k = gap, 0.45 + 0.55 * w
        q = [(x + a * k, y + b * k) for a, b in ((-2.6, 3.4), (-0.4, -3.4), (2.6, -3.4), (0.4, 3.4))]
        t = [f"{a:.2f},{b:.2f}" for a, b in q]
        o += (f'<path d="M{t[0]}L{t[1]}L{t[2]}L{t[3]}Z" fill="{ground}" stroke="{ground}" stroke-width="0.6"/>'
              f'<path d="M{t[0]}L{t[1]}M{t[3]}L{t[2]}" stroke="{C.INK}" stroke-width="{0.3 + 0.3 * w:.2f}" stroke-linecap="round"/>')
    return o


def ground(y, w, h):
    return (f'<rect x="0" y="{y:.2f}" width="{w}" height="{h - y + 1:.2f}" fill="#ece5d6"/><path d="M0,{y:.2f}H{w}" stroke="{C.INK}" stroke-width="0.4"/>')


def bubble(x, y, s, tail, ok=True, w=None, size=C.LAB):
    """a word in a speech bubble, centre (x, y); tail = the point it comes from. ok False: an empty dashed bubble"""
    w = w or C.tw(s, size) + 5
    h = 7.0
    a = "" if ok else ' stroke-dasharray="1.3 1.1"'
    o = f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h}" rx="3" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"{a}/>'
    if tail:
        tx, ty = tail
        L = math.hypot(tx - x, ty - y)
        k = max(-w / 2 + 3.4, min(w / 2 - 3.4, (tx - x) * 0.7))
        e = h / 2 * (1 if ty > y else -1)
        o += (f'<path d="M{x + k - 1.4:.2f},{y + e:.2f}L{tx:.2f},{ty:.2f}L{x + k + 1.4:.2f},{y + e:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5" stroke-linejoin="round"/>'
              f'<path d="M{x + k - 1.1:.2f},{y + e:.2f}H{x + k + 1.1:.2f}" stroke="#ffffff" stroke-width="0.9"/>')
    return o + (C.text(x, y + size * 0.36, s, size) if s else "")


WORDS = ("dog", "seven", "apple", "moon", "bus")


def heard(x, y, n, dx=11.6):
    """five words that were whispered: a full bubble with a dot = heard, an empty dashed ring = not heard. (x, y): the middle of the row"""
    o = ""
    for i in range(5):
        cx = x + (i - 2) * dx
        if i < n:
            o += f'<circle cx="{cx:.2f}" cy="{y:.2f}" r="4.1" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.5"/>' + C.tick(cx, y, 4.6, colour="#ffffff").replace('stroke="#ffffff" stroke-width="1.75"', 'stroke="none"')
        else:
            o += f'<circle cx="{cx:.2f}" cy="{y:.2f}" r="4.1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.3 1.1"/>'
    return o


def straight(pic, a, b, **k):
    pic.under.append(cord([a, b], **k))


def floppy(a, b, y, w=1.0, gap=False):
    """from cup to cup, lying on the floor (y) in between; gap: with the break of a string that is too long for the page"""
    d = 0.42 * (y - a[1])
    ax, bx = a[0] + d + 2, b[0] - d - 2
    m, k, e = (ax + bx) / 2, (bx - ax) / 6, 0.7
    s = (f"M{a[0]:.2f},{a[1]:.2f}C{a[0] + 3:.2f},{a[1] + 1:.2f} {ax - d * 0.5:.2f},{y:.2f} {ax:.2f},{y:.2f}"
         f"C{ax + k:.2f},{y:.2f} {m - 2 * k:.2f},{y + e:.2f} {m - k:.2f},{y + e:.2f}S{m:.2f},{y - e:.2f} {m + k:.2f},{y - e:.2f}S{bx - k:.2f},{y:.2f} {bx:.2f},{y:.2f}"
         f"C{bx + d * 0.5:.2f},{y:.2f} {b[0] - 3:.2f},{b[1] + 1:.2f} {b[0]:.2f},{b[1]:.2f}")
    return cord(s, w, (m, y) if gap else None, FLOOR)


FLOOR = "#ece5d6"
ALL = ["cup_thin"]
S = (88.5, 50.0)


# ================================================================ page 1
def hero():
    W, H, s, fl = 182.0, 96.0, 0.112, 88.0
    pic = C.Picture("hero", "Two children sit on the floor. The left child whispers into a thin yellow cup. A straight string runs from the cup to a second thin cup, which the right child holds on one ear. "
                    "The string is drawn with a break: it is about 4 m long. A round close-up shows the floor of a cup with the string in its middle.",
                    size=(W, H), page=1, kind="cover", state=ALL, shows_answer=False, hides="only the straight string, which the steps show too; no words, no score")
    pic.under.append(ground(80, W, H))
    a, b = Kid(29, fl, s, "a").side("talk"), Kid(151, fl, s, "b").front()
    a.y += b.at[1] - a.at[1] if abs(b.at[1] - a.at[1]) < 6 else 0
    a.at = a.pt(TALK_X, -512)
    y = b.at[1]
    straight(pic, a.at, b.at, w=1.2, gap=(112, y))
    fa, ia = set_cup(pic, a, -1, VL)
    fb, ib = set_cup(pic, b, 1, VR)
    sc = C.Scene(P)
    cup(sc, side=-1)
    tube(sc, [(-1, 0, 0), (30, 0, 0), (90, 0, 0)], 1.8)
    z = pic.zoom(fa, (0, 0, 0), 38, (76, 59), 21, sc=sc, view=(14, 52), ring=False)
    pic.pointer(z, 113, 50, "round hole", (0, 0, 10))
    pic.pointer(z, 113, 60, "slot", (0, 0, 4))
    pic.pointer(z, 113, 70, "string", (26, -0.7, 0.4))
    pic.add(C.label(91, y - 3.4, "about 4 m"))
    pic.pointer(fa, 60, 12, "thin cup", (-14, -9, 28.6))
    pic.pointer(fb, 118, 12, "thin cup", (12, -9, 28.6))
    return pic


def parts():
    sc = C.Scene(P)
    for n, x in (("cup_thin", 0), ("cup_thin", 72), ("cup_thick", 148)):
        sc.put(n, at=(x, 0, 0), rz=0)
    pic = C.Picture("parts", "The parts: two thin yellow cups, one thick purple cup with six ribs outside, and one long string with a knot at each end.", size=(98, 66), page=1,
                    kind="bom", state=["cup_thin", "cup_thick"], shows_answer=False)
    fr = pic.scene(sc, (48, 0), box=(2.5, 4, 93, 32))
    for x in (0, 72):
        pic.add(C.leader(fr.w((36, 0, 0))[0], 41, *fr.w((x + (12 if x == 0 else -12), -30, 9))))
    pic.add(C.boxed(fr.w((36, 0, 0))[0], 41, "2 thin cups"))
    pic.pointer(fr, fr.w((148, 0, 0))[0], 41, "1 thick cup", (148 + 15.6, -26.8, 9))
    y = 53
    d = f"M12,{y}C24,{y - 5} 30,{y + 5} 42,{y}S62,{y - 5} 70,{y}S82,{y + 3} 86,{y}"
    pic.add(cord(d, 1.1))
    for x in (12, 86):
        pic.add(knot2(x, y, 1.5))
    pic.add(C.boxed(49, 60.5, "string with 2 knots"))
    return pic


def knot2(x, y, r):
    """a knot in a flat drawing"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 1.25:.2f}" fill="{STR}" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<path d="M{x - r * 0.9:.2f},{y - r * 0.5:.2f}Q{x:.2f},{y + r * 0.3:.2f} {x + r * 0.7:.2f},{y - r * 0.9:.2f}M{x - r * 0.7:.2f},{y + r * 0.9:.2f}Q{x:.2f},{y:.2f} {x + r * 1.0:.2f},{y + r * 0.5:.2f}" '
            f'stroke="{C.INK}" stroke-width="0.35" fill="none" stroke-linecap="round"/>')


# ================================================================ pages 2 and 3: the grown-up
def adult_string():
    pic = C.Picture("adult-string", "The finished string: a double knot at each end with one more knot on top, about 4 m between the knots, the knots' ends cut to 1 cm.", size=(82, 26), page=2, kind="inset", state=[],
                    shows_answer=False, hides="only string")
    y = 14
    for x, k in ((14, -1), (68, 1)):
        pic.add(cord([(x, y), (x + k * 4.6, y + 1.4)], 1.0))
    pic.add(cord([(14, y), (68, y)], 1.0, gap=(41, y)), knot2(14, y, 2.0), knot2(68, y, 2.0))
    pic.add(C.dim(16.5, 5.4, 65.5, 5.4, "about 4 m"))
    pic.add(C.text(41, 23.4, "double knot and 1 more"), C.leader(17.5, 20.6, 14.4, y + 3, dot=False), C.leader(64.5, 20.6, 67.6, y + 3, dot=False))
    return pic


def path_scene(sc, kind="cup_thin"):
    cup(sc, kind)


def adult_fit():
    sc = C.Scene(P)
    cup(sc)
    pic = C.Picture("adult-fit", "The outside of a cup's floor. The knot goes in through the round hole near the top, down along the slot, and stops in the dent in the middle.", size=(82, 38), page=2, kind="inset",
                    state=["cup_thin"], shows_answer=False, hides="only a cup")
    fr = pic.scene(sc, (0, 90), crop=((0, 0, 3), 32), lw=0.42)
    pic.arrow(fr, (0, 0, 10), (0, 0, 0.5), "cup_thin.middle", w=1.2, hs=3.4)
    for x, y, t, at in ((20, 7, "1 round hole", (0, -2.6, 10.8)), (64, 14, "2 slot", (0, 0.95, 4.6)), (20, 30, "3 middle", (0, -0.6, -0.4))):
        pic.pointer(fr, x, y, t, at)
    return pic


def adult_room():
    """to scale: 4 m of string, everybody on the floor"""
    W, H = 82.0, 34.0
    s, y = 0.0148, 23.8
    pic = C.Picture("adult-room", "The room, drawn to scale. Two children sit on the floor with 4 m of string between them. The grown-up sits on the floor beside the middle of the string.", size=(W, H), page=3, kind="inset",
                    state=[], shows_answer=False, hides="only the places")
    pic.under.append(ground(18.3, W, H))
    a, b, g = (Kid2(k) for k in ((8.5, y, s, "a", "side"), (8.5 + 273 * s + 4000 * s, y, s, "b", "front"), (41, y - 2.2, s * 1.28, "g", "sit")))
    a.y += b.at[1] - a.at[1]
    a.at = (a.at[0], b.at[1])
    pic.under.append(g.g(g.u))
    pic.under.append(cord([a.at, b.at], 0.5))
    for k in (a, b):
        r = N["d"] / 2 * s
        cx, cy = k.at
        dx = -N["h"] * s if k is a else N["h"] * s
        pic.under.append(k.g(k.u) + f'<rect x="{min(cx, cx + dx):.2f}" y="{cy - r:.2f}" width="{abs(dx):.2f}" height="{2 * r:.2f}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.2"/>' + k.g(k.o))
    pic.add(C.dim(a.at[0], 29.6, b.at[0], 29.6, "4 m"))
    pic.add(C.text(41, 5.6, "you, beside the middle"))
    return pic


def Kid2(t):
    x, y, s, who, pose = t
    k = Kid(x, y, s, who)
    k.lw = 0.22 / s
    if pose == "side":
        return k.side("talk")
    k.front()
    if pose == "sit":                                         # arms down, hands on the knees
        k.o = []
        for q in (-1, 1):
            k.limb([(q * 112, -350), (q * 170, -210), (q * 150, -110)], 56, k.k["top"])
            k.limb([(q * 150, -104), (q * 146, -96)], 44, k.k["skin"])
    return k


# ================================================================ page 4: build
VF = (20, 56)                                                 # onto the outside of the floor


def held_cup(pic, fr):
    """a hand holds the cup by its wall, from the left"""
    x, y = fr.w((-15, -29, 0))
    pic.add(C.hand(x + 2.5, y, 1.1, 188, "flat"))


def step1():
    sc = C.Scene(P)
    cup(sc)
    q = (30, 0, 10)
    sc.put("knot", at=q)
    tube(sc, [(31, 0, 10), (42, 0, 9), (58, 4, -4), (74, 8, -34)], 1.5)
    pic = C.Picture("step-1", "Step 1: one hand holds a thin cup by its wall, round hole at the top. The other hand holds the string just behind the knot. An arrow shows the knot going into the round hole.",
                    size=S, page=4, kind="build", step=1, state=["cup_thin"], new=[("cup_thin", 2)], shows_answer=False, hides="nothing: no test yet")
    fr = pic.scene(sc, VF, crop=((12, 0, 4), 63))
    pic.arrow(fr, (26, 0, 10), (0, 0, 10), "cup_thin.round hole, outside", w=1.5, hs=4.2)
    held_cup(pic, fr)
    x, y = fr.w((40, 0, 9.0))
    pic.add(C.hand(x, y, 1.25, 14, "pinch"))
    pic.pointer(fr, 62, 12, "round hole", (0, 2.6, 12.0))
    return pic


def step2():
    sc = C.Scene(P)
    cup(sc)
    tube(sc, [(-1, 0, 0), (6, 0, -2), (30, 0, -20), (150, 0, -110)], 1.5)
    pic = C.Picture("step-2", "Step 2: the string now sits in the middle of the cup's floor. An arrow shows the way from the round hole down the slot to the middle. A close-up shows the cup cut open: the knot sits in the dent inside.",
                    size=S, page=4, kind="build", step=2, state=["cup_thin"], no_new_parts_reason="the knot moves in the same cup", shows_answer=False, hides="nothing: no test yet")
    fr = pic.scene(sc, VF, crop=((24, 0, 0), 66))
    held_cup(pic, fr)
    pic.arrow(fr, (0, 0, 10), (0, 0, 1.4), "cup_thin.middle, outside", w=1.3, hs=3.4)
    z = C.Scene(P)
    cup(z)
    z.put("knot", at=(-N["seat"] - KNOT / 2 + 0.2, 0, 0), cut=False)
    tube(z, [(-3, 0, 0), (4, 0, 0), (30, 0, 0)], 1.5, cut=False)
    z.cut((0, 0, 0), (0, -1, 0))
    fz = pic.zoom(None, (-3, 0, 1), 15, (69, 20), 16.5, sc=z, view=(0, 0), ring=False)
    pic.pointer(fz, 55, 8, "knot", (-N["seat"] - KNOT / 2, -KNOT / 2 + 0.4, 1.5))
    pic.pointer(fz, 55, 32, "dent", (-N["seat"] - 0.4, 0, -M.DENT_R + 0.1))
    return pic


def pair(name, alt, step, up, size=S, s=0.059, y=47.0, xa=14.0, xb=74.5, fig=("side", "side"), page=4, kind="build", new=(), dim=None, **k):
    """both children on the floor. up: the string is straight; else it lies on the floor"""
    W, H = size
    pic = C.Picture(name, alt, size=size, page=page, kind=kind, step=step, state=ALL, new=list(new), shows_answer=False, **k)
    pic.under.append(ground(y - 6, W, H))
    a = Kid(xa, y, s, "a")
    a.side("talk" if fig[0] == "talk" else "chest")
    b = Kid(xb, y, s, "b", flip=fig[1] == "side")
    b.side("chest") if fig[1] == "side" else b.front()
    if fig[0] == "talk":
        a.y += b.at[1] - a.at[1]
        a.at = (a.at[0], b.at[1])
    if up:
        straight(pic, a.at, b.at, w=s * 15, gap=((a.at[0] + b.at[0]) / 2, a.at[1]))
    else:
        pic.under.append(floppy(a.at, b.at, y - 1.5, s * 15, gap=step > 3))
    fa, _ = set_cup(pic, a, -1, VL)
    fb, _ = set_cup(pic, b, 1, VR)
    pic.a, pic.b, pic.fa, pic.fb = a, b, fa, fb
    return pic


def step3():
    pic = pair("step-3", "Step 3: the two children sit on the floor, face to face. Each holds a thin cup by its wall. The string lies on the floor between them.", 3, False,
                no_new_parts_reason="the same two cups", hides="cups in the hands, nobody whispers yet", y=47)
    m = (pic.a.at[0] + pic.b.at[0]) / 2
    pic.arrow(None, (m, 27), (m, 44.1), "string: it lies on the floor", w=1.4, hs=4)
    return pic


def step4():
    pic = pair("step-4", "Step 4: both children have scooted back. The string between the two cups is straight and touches nothing. Arrows show that each child moved away from the other. The string has a break: it is about 4 m long.",
               4, True, no_new_parts_reason="the children only move apart", hides="cups in the hands, nobody whispers yet", y=43.2)
    y = pic.a.at[1]
    m = (pic.a.at[0] + pic.b.at[0]) / 2
    pic.add(C.label(m, y - 5.4, "straight, about 4 m"))
    for x, d in ((pic.a.at[0] + 9, -1), (pic.b.at[0] - 9, 1)):
        pic.add(C.arrow(x - d * 5, 45.6, x + d * 7, 45.6, 1.4, 4))
        pic.arrows.append({"target": "child: scoot back", "tip_gap_mm": 0.0})
    return pic


# ================================================================ page 5: try it
def step5():
    W, H, s = 84.0, 56.0, 0.102
    pic = C.Picture("step-5", "Step 5: the string is straight. The left child whispers the word dog into the cup, lips a finger-width away. The right child has the other cup on one ear and a hand over the other ear, and says: dog!",
                    size=(W, H), page=5, kind="try", step=5, state=ALL, no_new_parts_reason="the same two cups", shows_answer=False, hides="only the straight string, which sets the whisper")
    b = Kid(64.5, 88, s, "b").front()
    a = Kid(14, 88, s, "a").side("talk")
    a.y += b.at[1] - a.at[1]
    a.at = (a.at[0], b.at[1])
    straight(pic, a.at, b.at, w=1.1, gap=((a.at[0] + b.at[0]) / 2, b.at[1]))
    set_cup(pic, a, -1, VL)
    set_cup(pic, b, 1, VR)
    pic.add(bubble(39, 9, "psst … dog", a.pt(120, -545)))
    pic.add(bubble(64.5, 51, "dog!", b.pt(0, -478)))
    return pic


def listener(name, n, alt):
    W, H, s = 56.0, 32.0, 0.066
    pic = C.Picture(name, alt, size=(W, H), page=5, kind="guess", state=ALL, shows_answer=False, hides="a guess: one of three rows of five words")
    k = Kid(30, 58.8, s, "b").front()
    x, y = k.at
    pic.under.append(cord(f"M{x:.2f},{y:.2f}C{x - 4:.2f},{y + 1:.2f} {x - 11:.2f},{y + 10:.2f} {x - 13:.2f},{H + 2}", 1.1))
    set_cup(pic, k, 1, VR)
    pic.add(heard(28, 5.8, n, 10.4))
    return pic


def step6():
    pic = pair("step-6", "Step 6: the right child has scooted half a metre nearer. The string lies on the floor between the children. The cups stay at the mouth and at the ear.", 6, False, size=(56, 42), s=0.038, y=38, xa=7.5, xb=46.2,
               fig=("talk", "front"), page=5, kind="try", no_new_parts_reason="only the string changes", hides="nobody whispers in this picture")
    pic.add(C.arrow(52, 39.9, 41, 39.9, 1.2, 3.4))
    pic.arrows.append({"target": "child: scoot nearer", "tip_gap_mm": 0.0})
    pic.add(C.text(28, 7, "half a metre nearer"))
    return pic


def step7():
    pic = pair("step-7", "Step 7: the string lies on the floor. The left child whispers. A question mark stands over the listening child.", 7, False, size=(56, 42), s=0.038, y=38, xa=7.5, xb=46.2, fig=("talk", "front"), page=5, kind="try",
               no_new_parts_reason="the same two cups", hides="what is heard: a question mark")
    pic.add(bubble(23, 5, "psst …", pic.a.pt(118, -550)), C.boxed(45.8, 5.6, "?", size=5.6))
    return pic


def step8():
    pic = pair("step-8", "Step 8: the right child has scooted back. The string is straight again and touches nothing. The left child whispers. A question mark stands over the listening child.", 8, True, size=(56, 42), s=0.038, y=37, xa=7.5, xb=46.2,
               fig=("talk", "front"), page=5, kind="try", no_new_parts_reason="only the string changes", hides="what is heard: a question mark")
    pic.add(C.arrow(41, 39.6, 52, 39.6, 1.2, 3.4))
    pic.arrows.append({"target": "child: scoot back", "tip_gap_mm": 0.0})
    pic.add(bubble(23, 5, "psst …", pic.a.pt(118, -550)), C.boxed(45.8, 5.6, "?", size=5.6))
    return pic


# ================================================================ page 6
def answer():
    W, H, s = 116.0, 44.0, 0.038
    pic = C.Picture("answer", "What came through. Left: string straight, four of five words arrive. Right: string on the floor, one of five words arrives.", size=(W, H), page=6, kind="science", state=ALL, shows_answer=True)
    pic.under.append(ground(35, W, H))
    for x0, up, n, t in ((0, True, 4, "straight"), (58, False, 1, "on the floor")):
        a = Kid(x0 + 8, 41, s, "a").side("talk")
        b = Kid(x0 + 48, 41, s, "b").front()
        a.y += b.at[1] - a.at[1]
        a.at = (a.at[0], b.at[1])
        if up:
            straight(pic, a.at, b.at, w=0.57, gap=((a.at[0] + b.at[0]) / 2, a.at[1]))
        else:
            pic.under.append(floppy(a.at, b.at, 39.6, 0.57, gap=True))
        set_cup(pic, a, -1, VL)
        set_cup(pic, b, 1, VR)
        pic.add(heard(x0 + 29, 6, n, 9.6), C.text(x0 + 28.6, 15.4, t))
    pic.add(f'<path d="M58,3V41" stroke="{C.INK}" stroke-width="0.4"/>')
    return pic


def cutcup(pic, X, Y, s, kind, side, floor_push=0.0, d=1.6):
    """a cup cut open along the string, its floor's middle at (X, Y)"""
    sc = C.Scene(P)
    cup(sc, kind, side=side)
    seat = N["seat"] if kind == "cup_thin" else N["seat3"]
    sc.put("knot", at=(side * (seat + KNOT / 2 - 0.2), 0, 0), cut=False)
    sc.cut((0, 0, 0), (0, -1, 0))
    r = 36.0
    return pic.scene(sc, (0, 0), box=(X - r * s, Y - r * s, 2 * r * s, 2 * r * s), region=(-r, -r, r, r), lw=0.34)


def bow(x, y, h, k, dash=True):
    """the shaking floor: two dashed bows beside it"""
    return "".join(f'<path d="M{x:.2f},{y - h:.2f}Q{x + q * k:.2f},{y:.2f} {x:.2f},{y + h:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.55" stroke-dasharray="1.4 1.1"/>' for q in (-1, 1))


def waves(x, y, side, n=3, r=4.0):
    o = ""
    for i in range(n):
        q = r + i * 3.0
        a = 0.62
        o += f'<path d="M{x + side * q * math.cos(a):.2f},{y - q * math.sin(a):.2f}A{q},{q} 0 0 {1 if side > 0 else 0} {x + side * q * math.cos(a):.2f},{y + q * math.sin(a):.2f}" fill="none" stroke="{C.SKY}" stroke-width="0.9" stroke-linecap="round"/>'
    return o


def tug(x, y, k=1.0):
    """a to-and-fro arrow, k: how strong"""
    L = 4.6 * k
    return C.arrow(x, y, x - L, y, 0.5 + 0.5 * k, 1.2 + 1.5 * k) + C.arrow(x, y, x + L, y, 0.5 + 0.5 * k, 1.2 + 1.5 * k)


def science():
    W, H, s = 164.0, 34.0, 0.29
    pic = C.Picture("science", "Why it works, with the cups cut open. Left: a straight string passes small to-and-fro tugs from the shaking floor of the talker's cup to the floor of the listener's cup, which shakes the air at the ear. "
                    "Right: the string lies floppy on the floor; the tugs get smaller and smaller and the other floor stays still.", size=(W, H), page=6, kind="science", state=ALL, shows_answer=True)
    y = 17.4
    for x0, up in ((0, True), (82, False)):
        xa, xb = x0 + 22, x0 + 60
        if up:
            pic.under.append(cord([(xa - 1, y), (xb + 1, y)], 1.0))
        else:
            pic.under.append(ground(28.4, W, H).replace('x="0"', 'x="82"').replace("M0,", "M82,"))
            pic.under.append(floppy((xa - 1, y), (xb + 1, y), 29.2, 1.0, gap=True))
        cutcup(pic, xa, y, s, "cup_thin", -1)
        cutcup(pic, xb, y, s, "cup_thin", 1)
        pic.add(bow(xa, y, 8.6, 5), waves(xa - 22, y, 1))
        if up:
            pic.add(*(tug(x0 + x, y - 4) for x in (30.5, 41, 51.5)), bow(xb, y, 8.6, 5), waves(xb + 8.5, y, 1))
        else:
            pic.add(tug(xa + 9, 16.8, 0.95), tug(xa + 11.5, 23, 0.5))
        pic.add(C.text(x0 + 41, 5.8, "straight: tugs go through" if up else "floppy: tugs die out"))
    pic.add(f'<path d="M82,3V31" stroke="{C.INK}" stroke-width="0.4"/>', C.text(13, 31.4, "whisper"), C.text(69, 31.4, "ear"))
    return pic


def thick():
    W, H, s = 62.0, 36.0, 0.29
    pic = C.Picture("thick", "Both cups cut open. The thin cup has a floor 0.8 mm thick. The thick cup has a floor 3 mm thick and ribs outside. The string's knot sits in the middle of each.", size=(W, H), page=6, kind="try", step="9-12",
                    state=["cup_thin", "cup_thick"], new=[("cup_thick", 1)], shows_answer=False, hides="only the two floors")
    y = 18.0
    for X, kind, t in ((20, "cup_thin", "thin floor"), (50, "cup_thick", "thick floor")):
        pic.under.append(cord([(X - 0.5, y), (X + 9, y)], 1.0))
        cutcup(pic, X, y, s, kind, -1)
        pic.add(C.leader(X - 6, 31.6, X - (0.4 if kind == "cup_thin" else 1.5) * s, y + 6), C.boxed(X - 6, 31.6, t))
    return pic


FIGS = [hero, parts, adult_string, adult_fit, adult_room, step1, step2, step3, step4, step5, step6, step7, step8, answer, science, thick]
G = "The listening child with the cup on one ear. The string hangs down to the floor. Five rings stand for the five words: "
GUESS = [("guess-a", 5, G + "all five are ticked."), ("guess-b", 3, G + "three are ticked, two are empty."), ("guess-c", 1, G + "one is ticked, four are empty.")]

if __name__ == "__main__":
    for f in FIGS:
        if not ONLY or f.__name__.replace("_", "-") in ONLY or f.__name__ in ONLY:
            f().save(man)
    for nm, n, alt in GUESS:
        if not ONLY or nm in ONLY or "guess" in ONLY:
            listener(nm, n, alt).save(man)
    man.write()
