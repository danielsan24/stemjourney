#!/usr/bin/env python3
"""The pictures of the card EM+5 "Charge You Can Carry", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/EM+5/illustrations/make_figs.py [name ...]
World frame: the table top is z = 0 and ends at x = 0; the table lies at x < 0. The pad lies on it at PAD; the paper strip hangs
from the edge x = 0. The plate comes to the strip from the side away from the table. Before page 6 the strip always hangs straight.
Foil, bottle sheet, tape and paper are simple solids at the sizes of the CAD file's own constants.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (22, 34)                            # the one viewpoint of every step
BESIDE = (22, 14)                          # the plate beside the strip: nearly from the front, so that the gap reads as two fingers
EDGE = (22, 24)                            # the pictures at the table edge: a little more from the front, so that the gap shows its size
ONLY = set(sys.argv[1:])
TONES = ("#e9b98f", "#8d5b3d", "#c68642", "#f3cfb0")      # skin of the hands: one person per picture, not the same one in every picture
TONE_OF = {"hero": 1, "step-1": 0, "step-2": 2, "step-3": 3, "step-4": 1, "step-5": 2, "guess-a": 0, "guess-b": 0, "guess-c": 0,
           "step-6": 1, "step-7": 1, "step-8": 3, "step-9": 2, "answer": 0, "science": 2}
tone = TONES[0]


def hand(x, y, s=1.0, ang=0.0, kind="pinch", cuff=C.CHILD):
    return C.hand(x, y, s, ang, kind, cuff=cuff, skin=tone)


man = C.Manifest(HERE)
P = C.Parts("EM+5")
M = P.cad("experiments/EM+5/cad/em_plus_5.py")
I = P.num("nums", lambda: dict(L=M.FRAME_L, W=M.FRAME_W, H=M.FRAME_H, cr=M.CORNER_R, D=M.PLATE_D, T=M.PLATE_T, ph=M.PLATE_H, sd=M.STEM_D, kd=M.KNOB_D,
                               kz=M.KNOB_Z, sheet=M.SHEET_T[1], tape=M.TAPE_ON_SHEET, sq=M.FOIL_SQUARE, sl=M.STRIP_L, sw=M.STRIP_W, st=M.STRIP_TAPED))
FINGERS = P.num("fingers", lambda: M.MODEL.ASSUMPTIONS["fingers"]["value"])      # mm, "two fingers"
WOOD, FOIL, PAPER_COL, TAPE_COL = "#e0c9a4", "#cdd5de", "#ffffff", "#f3e2a0"
FT = 0.3                                   # drawn thickness of the foil under the plate
PAD_Z = I["H"] + I["sheet"]                # top of the bottle sheet
TABLE_T = 22.0


class Mesh:
    """triangles in the form cadfig expects from a solid"""

    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        class V:
            __slots__ = ("X", "Y", "Z")

            def __init__(s, p):
                s.X, s.Y, s.Z = map(float, p)
        return [V(p) for p in self.v], self.t

    def grid(self, rows, flip=False, close=False):
        """a surface through rows of points; close: each row is a ring"""
        k0, n = len(self.v), len(rows[0])
        for r in rows:
            self.v += [np.array(p, float) for p in r]
        for i in range(len(rows) - 1):
            for j in range(n if close else n - 1):
                a, b = k0 + i * n + j, k0 + i * n + (j + 1) % n
                c, d = a + n, b + n
                self.t += [(a, c, b), (b, c, d)] if flip else [(a, b, c), (b, d, c)]
        return self


def foil_wrap():
    """the foil round the disc: smooth below, a little crumpled on top, its inner edge uneven; closed ring"""
    rng = np.random.default_rng(5)
    n, R, T = 60, I["D"] / 2 + 0.6, I["T"]
    ang = [2 * math.pi * j / n for j in range(n)]
    ring = lambda r, z: [(r_ * math.cos(a), r_ * math.sin(a), z_) for a, r_, z_ in zip(ang, np.broadcast_to(r, n), np.broadcast_to(z, n))]
    inner = 13.4 + rng.uniform(-0.4, 1.2, n)
    rows = [ring(inner, T + 0.05)]
    rows.append(ring(inner, T + 0.5 + rng.uniform(0, 0.08, n)))
    for r, j in ((18, 0.12), (22, 0.35), (26, 0.45), (30, 0.45), (34, 0.45), (37.5, 0.25)):
        rows.append(ring(r, T + 0.6 + rng.uniform(-j, j, n)))
    rows += [ring(R - 0.5, T + 0.35), ring(R, T - 0.4), ring(R, 0.4), ring(R - 0.7, -FT)]
    m = Mesh()
    m.grid(rows, flip=True, close=True)
    k0 = len(m.v)                                                      # smooth underside
    m.v += [np.array(p) for p in ring(R - 0.7, -FT)] + [np.array((0, 0, -FT))]
    m.t += [(k0 + n, k0 + (j + 1) % n, k0 + j) for j in range(n)]
    return m


def rrect(x, y, z, r):
    from build123d import Axis, fillet
    return fillet(C.block(x, y, z).edges().filter_by(Axis.Z), r)


def tape_ring():
    """tape on all four sides: 8 mm on the sheet, down the side, a little under the frame"""
    from build123d import Pos
    e, L, W, H = 0.35, I["L"], I["W"], I["H"] + I["sheet"]
    t = I["tape"]
    out = Pos(0, 0, -0.1) * rrect(L + 2 * e, W + 2 * e, H + 0.1 + e, I["cr"] + e)
    return out - Pos(0, 0, -1) * rrect(L - 2 * t, W - 2 * t, H + 9, 3) - Pos(0, 0, -1) * rrect(L + 0.02, W + 0.02, H + 1, I["cr"])


def tape_bar(side):
    """one piece of tape on a straight side of the pad: 'short' at +x, 'long' at -y"""
    from build123d import Pos
    e, H, t = 0.35, I["H"] + I["sheet"], I["tape"]
    n = (I["W"] if side == "short" else I["L"]) - 2
    half = (I["L"] if side == "short" else I["W"]) / 2
    top = Pos(half - t / 2 + e / 2, 0, H) * C.block(t + e, n, e)
    down = Pos(half + e / 2, 0, 0) * C.block(e, n, H + e)
    b = top + down
    if side == "long":
        from build123d import Rot
        b = Rot(0, 0, -90) * b
    return b


def strip_mesh(way):
    """a paper strip along way = [(x, z), ...], thin, as wide as the CAD says"""
    m, w, d = Mesh(), I["sw"] / 2, 0.35
    q = np.array(way, float)
    tan = np.gradient(q, axis=0)
    tan /= np.linalg.norm(tan, axis=1)[:, None]
    nor = np.stack([-tan[:, 1], tan[:, 0]], 1)
    a, b = q + nor * d / 2, q - nor * d / 2
    rows = [[(a[i, 0], -w, a[i, 1]), (a[i, 0], w, a[i, 1]), (b[i, 0], w, b[i, 1]), (b[i, 0], -w, b[i, 1])] for i in range(len(q))]
    m.grid(rows, close=True)
    n = len(m.v)
    m.t += [(0, 2, 1), (0, 3, 2), (n - 4, n - 3, n - 2), (n - 4, n - 2, n - 1)]
    return m


def strip_way(lean=0.0):
    """2 cm on the table, round the edge, 10 cm down; lean: mm its end has swung away from the table"""
    top = [(-I["st"], 0.35), (-1.2, 0.35), (0.1, 0.1), (0.55, -1.0)]
    down = []
    x, z, n = 0.55, -1.0, 40
    ds = I["sl"] / n
    k = 0.0
    if lean:                                                           # find the bend whose end is `lean` mm out
        lo, hi = 0.0, 1.5
        for _ in range(40):
            k = (lo + hi) / 2
            X = sum(ds * math.sin(k * min(1, (i + 0.5) / n / 0.45)) for i in range(n))
            lo, hi = (k, hi) if X < lean else (lo, k)
    for i in range(n):
        a = k * min(1, (i + 0.5) / n / 0.45)
        x, z = x + ds * math.sin(a), z - ds * math.cos(a)
        down.append((x, z))
    return top + down


P.add("pad_frame", lambda: M.pad_frame(), C.SKY, label="pad frame")
P.add("plate", lambda: M.plate(), C.PLUM, label="plate", tol=0.02, ang=0.12)
P.add("foil", foil_wrap(), FOIL, id=None, label="foil")
P.add("sheet", lambda: rrect(I["L"] - 0.6, I["W"] - 0.6, I["sheet"], I["cr"]), C.GLASS, id=None, label="bottle sheet")
P.add("tape_ring", tape_ring, TAPE_COL, id=None, label="tape")
P.add("tape_short", lambda: tape_bar("short"), TAPE_COL, id=None, label="tape")
P.add("tape_long", lambda: tape_bar("long"), TAPE_COL, id=None, label="tape")
P.add("strip", strip_mesh(strip_way()), PAPER_COL, id=None, label="paper strip")
P.add("table", lambda: C.block(900, 420, TABLE_T), WOOD, id=None)
P.add("table_end", lambda: C.block(300, 700, TABLE_T), WOOD, id=None)
P.add("tape_bit", lambda: C.block(15, 26, 0.3), TAPE_COL, id=None, label="tape")
P.add("foil_flat", lambda: C.block(I["sq"], I["sq"], 0.2), FOIL, id=None, label="foil")


P.add("pad_new", None, TAPE_COL, id="pad_frame", label="pad")


def pad(sc, at=(0, 0, 0), taped=True, sheet=True):
    out = [sc.put("pad_frame", at=at)]
    if sheet:
        for _ in (0, 1):                                               # twice: clear plastic, but not invisible
            out.append(sc.put("sheet", at=(at[0], at[1], at[2] + I["H"]), see=True))
    if taped:
        out.append(sc.put("tape_ring", at=at))
    return out


def glare(fr, at=(0, 0, 0), where=((-34, -26, 22), (28, -34, 15))):
    """light on the clear plastic: pale streaks at (x, y, length) on the sheet"""
    o = ""
    for x, y, n in where:
        for d, w in ((0, 5), (8, 2)):
            q = [fr.w((at[0] + x + d + a, at[1] + y + b, at[2] + PAD_Z)) for a, b in ((0, 0), (w, 0), (w + n * 0.6, n), (n * 0.6, n))]
            o += '<path d="M' + " ".join(f"{a:.2f},{b:.2f}" for a, b in q) + 'Z" fill="#ffffff" fill-opacity="0.6"/>'
    return o


def wrapped(sc, at, **k):
    """the plate in its foil; `at` = the middle of the foil's underside"""
    a = (at[0], at[1], at[2] + FT)
    return sc.put("plate", at=a, **k), sc.put("foil", at=a, **k)


def table(sc, mid, whole=False):
    if whole:
        return sc.put("table", at=(-450, 0, -TABLE_T))
    return sc.put("table_end", at=(mid, 0, -TABLE_T))


STRIP_Z = -I["sl"] + 6                     # height of the plate beside the bottom of the strip
AT_STRIP = (I["D"] / 2 + 0.6 + 0.7 + FINGERS, 0, STRIP_Z)


def edge(sc, lean=0.0):
    """the table edge with the strip taped to it"""
    t = table(sc, -150)
    if lean:
        P.add("strip_lean", strip_mesh(strip_way(lean)), PAPER_COL, id=None, label="paper strip")
    s = sc.put("strip_lean" if lean else "strip")
    b = sc.put("tape_bit", at=(-12, 0, 0.6), layer=1)
    return t, s, b


def question(x, y, r=4.4):
    return C.badge(x, y, "?", r=r, size=6)


S2, S3 = (88.5, 44), (57.4, 40)
T2 = (88.5, 42)


# ---------------------------------------------------------------- page 1
def hero():
    pic = C.Picture("hero", "Left: the pad lies on a table: a clear bottle sheet taped on a blue frame. A child's hand lifts a purple plate, wrapped in foil, off the pad by its knob. "
                    "Right, an arm's length away: a strip of thin paper hangs straight down from the table edge.",
                    size=(182, 82), page=1, kind="cover", state=["pad_frame", "plate"], shows_answer=False, hides="the strip hangs straight, a ? beside it")
    a = C.Scene(P)
    a.put("table", at=(0, 0, -TABLE_T))
    pad(a)
    pl, fo = wrapped(a, (0, 0, PAD_Z + 34))
    f1 = pic.scene(a, VIEW, box=(0, 0, 112, 82), crop=((2, 0, 74), 126))
    b = C.Scene(P)
    edge(b)
    f2 = pic.scene(b, EDGE, box=(116, 0, 66, 82), crop=((8, 0, -40), 126 * 66 / 112))
    zig = [(112 + (2.0 if i % 2 else -0.6), i * 6.9) for i in range(13)]
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in zig) + " " + " ".join(f"{x + 5:.2f},{y:.2f}" for x, y in reversed(zig)) + "Z"
    pic.add(f'<path d="{d}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/>')
    pic.add(glare(f1, where=((-34, -30, 14), (22, -36, 16))))
    x, y = f1.w(pl.pt((0, 0, I["ph"] - 4)))
    pic.add(hand(x + 5.5, y, 1.75, 14, "pinch"))
    pic.arrow(f1, (29, 55), (29, 35), "plate (up)", w=1.6, hs=4.6)
    pic.add(C.arrow(96, 75.5, 82, 75.5), C.arrow(132, 75.5, 146, 75.5), C.boxed(114, 75.5, "an arm's length"))
    pic.pointer(f1, 21, 21, "plate in foil", fo.pt((-30, 8, 3.8)))
    pic.pointer(f1, 14, 74, "pad", (-50, -40, PAD_Z + 0.4))
    pic.pointer(f2, 164, 14, "paper strip", (0.9, 0, -30))
    pic.pointer(f2, 133, 8, "table", (-45, -35, 0))
    X, Y = f2.w((40, 0, -70))
    pic.add(question(X, Y, 6))
    return pic


def surface(rows):
    """a thin sheet of paper through rows of points, seen from both sides"""
    m = Mesh()
    m.grid(rows)
    m.grid([[np.array(p) - (0, 0, 0.12) for p in r] for r in rows], flip=True)
    return m


def double(a, b, w=1.4, hs=3.6):
    """one movement to and fro: an arrow with two heads"""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    e = lambda p, q: (q[0] + (p[0] - q[0]) * 0.2, q[1] + (p[1] - q[1]) * 0.2)
    c = lambda p, q: (q[0] + (p[0] - q[0]) * 0.6, q[1] + (p[1] - q[1]) * 0.6)
    return [C.arrow(*e(b, m), *a, w=w, hs=hs), C.arrow(*e(a, m), *b, w=w, hs=hs), f'<path d="M{c(b, m)[0]:.2f},{c(b, m)[1]:.2f}L{c(a, m)[0]:.2f},{c(a, m)[1]:.2f}" stroke="{C.INK}" stroke-width="{w}"/>']


def inside(box, *svgs):
    """drawings cut off at the edge of one panel (x, y, w, h)"""
    x, y, w, h = box
    return C._clipped("".join(svgs), f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/>')


def spot(fr, pic, item, s=1.5, ang=14, dx=5.0, cuff=C.CHILD, box=None):
    """a hand that holds the knob of a posed plate"""
    x, y = fr.w(item.pt((0, 0, I["ph"] - 5)))
    pic.add(inside(box or fr.box, hand(x + dx, y, s, ang, "pinch", cuff=cuff)))


def finger(fr, pic, item, s=1.5, ang=-150, at=(-20, -17, 3.6), gap=0.0):
    """a finger on (gap = 0) or off the foil; returns the touch point in the picture"""
    x, y = fr.w(item.pt(at))
    a = math.radians(ang)
    pic.add(inside(fr.box, hand(x + math.cos(a) * (gap + 0.6 * s), y - math.sin(a) * (gap + 0.6 * s), s, ang, "point")))
    return x, y


def parts():
    sc = C.Scene(P)
    sc.put("pad_frame", at=(0, 0, 0))
    sc.put("plate", at=(118, 0, 0))
    pic = C.Picture("parts", "The two printed parts. A flat blue frame with a grid inside. A purple plate with a long stem and a round knob on top, all in one piece.",
                    size=(98, 66), page=1, kind="bom", state=["pad_frame", "plate"], shows_answer=False)
    fr = pic.scene(sc, (32, 12), room=(1, 2, 8, 2))
    pic.pointer(fr, 24, 60, "pad frame ×1", (-24, -47, 5))
    pic.pointer(fr, 75, 60, "plate ×1", (112, -30, 3))
    pic.pointer(fr, 54, 9, "knob", (103.5, -6, 114))
    pic.pointer(fr, 54, 20, "stem", (112, -4, 62))
    return pic


# ---------------------------------------------------------------- page 2: the grown-up
def adult_cut():
    d, h = 88.0, 300.0
    prof = [(0, 0), (36, 0), (d / 2, 14), (d / 2, 205), (40, 228), (16, 272), (16, 280), (17, 281), (17, h), (0, h)]
    P.add("bottle", lambda: C.turned(prof), C.GLASS, id=None)
    P.add("tube_flat", lambda: C.block(math.pi * d, 172, 0.4), C.GLASS, id=None)
    pic = C.Picture("adult-cut", "Left: a plastic bottle with three dashed cutting lines: round below the shoulder, round above the bottom, and up the side. Right: the opened tube lies flat. "
                    "The pad frame lies on it with its short side along the bottle, and a felt pen line runs round it.",
                    size=(82, 40), page=2, kind="inset", state=["pad_frame"], shows_answer=False, hides="nothing: only the sheet")
    a = C.Scene(P)
    a.put("bottle")
    f1 = pic.scene(a, (0, 0), box=(3, 2, 20, 36))
    for z in (199, 24):
        (x0, y), (x1, _) = f1.w((-d / 2 - 14, 0, z)), f1.w((d / 2 + 14, 0, z))
        pic.add(f'<path d="M{x0:.2f},{y:.2f}H{x1:.2f}" stroke="{C.CORAL}" stroke-width="0.9" stroke-dasharray="2 1.1"/>')
    x, y0 = f1.w((14, 0, 199))
    pic.add(f'<path d="M{x:.2f},{y0:.2f}V{f1.w((0, 0, 24))[1]:.2f}" stroke="{C.CORAL}" stroke-width="0.9" stroke-dasharray="2 1.1"/>')
    b = C.Scene(P)
    b.put("tube_flat", at=(0, 0, -0.5))
    b.put("pad_frame", at=(-52, 0, 0))
    f2 = pic.scene(b, (90, 0), box=(33, 8, 46, 29))
    k = f2.s
    x, y = f2.w((-52 - I["L"] / 2, I["W"] / 2, 0))
    pic.add(f'<rect x="{x - 0.5:.2f}" y="{y - 0.5:.2f}" width="{I["L"] * k + 1:.2f}" height="{I["W"] * k + 1:.2f}" rx="{I["cr"] * k + 0.5:.2f}" fill="none" stroke="{C.CORAL}" stroke-width="1.3"/>')
    X = f2.w((56, 0, 0))[0]
    pic.add(C.dim(X, f2.w((0, 50, 0))[1], X, f2.w((0, -50, 0))[1], "10 cm"))
    pic.add(C.arrow(25, 22, 32, 22), C.text(56, 6.6, "sheet, laid flat"))
    pic.pointer(f2, 47, 35.6, "felt pen line", (-70, -I["W"] / 2 - 0.5 / k, 0))
    return pic


def adult_tape():
    P.add("tape_hook", lambda: tape_hook(), TAPE_COL, id=None)
    pic = C.Picture("adult-tape", "The bottle sheet lies on the pad frame. Tape already holds both short sides. An arrow shows the tape for a long side coming down. A round close-up, cut open, "
                    "shows the tape over the edge of the sheet, down the side and under the frame.",
                    size=(82, 38), page=2, kind="inset", state=["pad_frame"], shows_answer=False, hides="nothing: only the pad")
    sc = C.Scene(P)
    pad(sc, taped=False)
    sc.put("tape_short")
    sc.put("tape_short", rz=180)
    t = sc.put("tape_long", at=(0, 0, 34))
    fr = pic.scene(sc, VIEW, box=(1.5, 5, 50, 32))
    pic.arrow(fr, (-6, -51, 33), (-6, -51, 6), "pad_frame.long_side", w=1.2, hs=3.4)
    z = C.Scene(P)
    z.put("pad_frame"), z.put("sheet", at=(0, 0, I["H"])), z.put("tape_hook")
    z.cut((0, 12, 0), (0, -1, 0))
    f = pic.zoom(fr, (52, 0, 3), 8.4, (65.5, 23.4), 13.4, sc=z, view=(4, 0), ring=False)
    pic.add(C.boxed(20, 5.5, "short sides first"))
    pic.pointer(f, 65.5, 4.8, "tape", (50, 12, I["H"] + I["sheet"] + 0.3))
    return pic


def tape_hook():
    """the tape round one short side, drawn a little thicker, with its end under the frame"""
    from build123d import Pos
    e, H, n, half = 0.45, I["H"] + I["sheet"], 60, I["L"] / 2
    t, u = I["tape"], 1.5
    return Pos(half - t / 2 + e / 2, 0, H) * C.block(t + e, n, e) + Pos(half + e / 2, 0, -e) * C.block(e, n, H + 2 * e) + Pos(half - u / 2 + e / 2, 0, -e) * C.block(u + e, n, e)


PAD_FAR = (-610, 0, 0)


def adult_table():
    P.add("table_long", lambda: C.block(720, 330, TABLE_T), WOOD, id=None)
    sc = C.Scene(P)
    sc.put("table_long", at=(-360, 0, -TABLE_T))
    pad(sc, PAD_FAR)
    sc.put("strip")
    sc.put("tape_bit", at=(-12, 0, 0.6))
    pic = C.Picture("adult-table", "A bare table. The pad lies at the left end. The paper strip hangs from the edge at the right end, an arm's length away.",
                    size=(82, 38), page=3, kind="inset", state=["pad_frame"], shows_answer=False, hides="the strip hangs straight")
    fr = pic.scene(sc, (26, 20), room=(0, 0, 0, 0), lw=0.22)
    pic.add(*double(fr.w((PAD_FAR[0] + 62, -70, 0)), fr.w((-26, -70, 0)), w=1.1, hs=3.2))
    a, b = fr.w((PAD_FAR[0] + 62, -70, 0)), fr.w((-26, -70, 0))
    pic.add(C.boxed((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, "an arm's length"))
    pic.pointer(fr, 11, 5, "pad", (PAD_FAR[0], 46, PAD_Z + 0.4))
    pic.pointer(fr, 54, 33.6, "paper strip", (0.9, 0, -70))
    return pic


# ---------------------------------------------------------------- page 4: build
def step_1():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -TABLE_T))
    sc.put("foil_flat")
    pl = sc.put("plate", at=(0, 0, 0.2))
    pic = C.Picture("step-1", "The purple plate stands in the middle of a square of foil. Curved arrows fold the foil up over the edge. Close-up: the foil is pressed down on top of the plate.",
                    size=S2, page=4, kind="build", step=1, state=["plate"], new=[("plate", 1), ("foil", 1)], shows_answer=False, hides="nothing: no test yet")
    fr = pic.scene(sc, VIEW, crop=((52, 0, 45), 128))
    pic.arrow(fr, (-64, 14, 1), (-30, 8, 3.2), "plate (top of the disc, left)", bend=-5, w=1.3)
    pic.arrow(fr, (34, -64, 1), (12, -30, 3.2), "plate (top of the disc, front)", bend=5, w=1.3)
    z = C.Scene(P)
    z.put("table", at=(0, 0, -TABLE_T))
    p2, fo = wrapped(z, (0, 0, 0))
    f = pic.zoom(None, (0, 0, 14), 50, (66.5, 23), 20.5, sc=z, view=VIEW, ring=False)
    x, y = f.w(p2.pt((-20, -20, 3.8)))
    pic.add(C._clipped(hand(x - 0.8, y + 0.4, 1.35, -120, "point"), '<circle cx="66.5" cy="23" r="20.2"/>'))
    pic.add(C.arrow(41.5, 23, 46.8, 23, w=0.9, hs=2.8))
    return pic


def step_2():
    sc = C.Scene(P)
    tilt = [("x", 202)]
    pl = sc.put("plate", at=(0, 0, 0), tilt=tilt)
    fo = sc.put("foil", at=(0, 0, 0), tilt=tilt)
    pic = C.Picture("step-2", "The wrapped plate is turned over: knob down, held by the knob. A finger strokes the foil on the flat underside smooth.",
                    size=S2, page=4, kind="build", step=2, state=["plate"], shows_answer=False, hides="nothing: no test yet",
                    no_new_parts_reason="the wrapped plate is only turned over")
    fr = pic.scene(sc, VIEW, crop=((0, -20, -32), 142))
    x, y = fr.w(pl.pt((0, 0, I["ph"] - 6)))
    pic.add(hand(x - 5.5, y, 1.6, 184, "pinch"))
    a, b = fr.w(pl.pt((-24, 2, -FT))), fr.w(pl.pt((22, -6, -FT)))
    pic.add(hand(b[0] + 1.4, b[1] - 1.2, 1.6, 30, "point"))
    pic.arrow(fr, a, (b[0] - 3, b[1] - 0.2), "plate.underside", w=1.3)
    pic.pointer(fr, 17, 9, "underside", pl.pt((-30, 0, -FT)))
    return pic


def step_3():
    pic = C.Picture("step-3", "Left: two sheets of toilet paper, still joined. A hand pulls the upper layer off the lower layer. Right: round-tip scissors and the finished strip, 12 cm long and 1 cm wide.",
                    size=S2, page=4, kind="build", step=3, state=[], no_new_parts_reason="only paper", new=[("strip", 1)], shows_answer=False, hides="nothing: only paper",
                    parts_drawn=[])
    n = 26
    low = [[(-110 + 220 * i / n, y, 0.4) for y in (-50, 50)] for i in range(n + 1)]
    up, x, z = [], -110.0, 0.9
    for i in range(n + 1):
        up.append([(x, y, z) for y in (-50, 50)])
        a = max(0.0, (i / n - 0.56)) * 2.9
        x, z = x + 220 / n * math.cos(a), z + 220 / n * math.sin(a)
    P.add("low", surface(low), PAPER_COL, id=None)
    P.add("up", surface(up), PAPER_COL, id=None)
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -TABLE_T))
    sc.put("low"), sc.put("up")
    fr = pic.scene(sc, VIEW, box=(0, 0, 45, 44), crop=((10, 0, 34), 118))
    X, Y = fr.w(tuple((np.array(up[-1][0]) + np.array(up[-1][1])) / 2))
    pic.add(inside((0, 0, 45, 44), hand(X + 0.5, Y - 0.2, 1.2, 52, "pinch")))
    a, b = fr.w((0, -50, 1)), fr.w((0, 50, 1))
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1 0.8"/>')
    pic.add(f'<path d="M45,0.5V43.5" stroke="{C.INK}" stroke-width="0.45"/>')
    k = 0.29
    x0, y0 = 49.4, 15.5
    pic.add(f'<rect x="{x0}" y="{y0}" width="{120 * k:.2f}" height="{10 * k:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>')
    pic.add(C.dim(x0, y0, x0 + 120 * k, y0, "12 cm", off=5))
    pic.add(f'<path d="M{x0 + 6},{y0 + 10 * k + 0.4:.2f}V{y0 + 7:.2f}" stroke="{C.INK}" stroke-width="0.42"/>', C.text(x0 + 1, y0 + 10.6, "1 cm wide", anchor="start"))
    pic.add(scissors(66, 35.4, 172, 0.95))
    pic.arrow(fr, (X - 17, Y + 5), (X - 12, Y - 5), "upper layer (up)", w=1.2, hs=3.2)
    pic.add(C.label(22, 40.6, "one layer comes off"))
    return pic


def scissors(x, y, ang, s=1.0, open_=26):
    """round-tip scissors; the tips point along `ang` (0 = right), pivot at (x, y)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang}) scale({s})">'
    for k in (-1, 1):
        o += (f'<g transform="rotate({k * open_ / 2}) scale(1,{k})"><path d="M-3,-1.6L13,-1.3A1.5,1.5 0 0 1 13,1.7L-3,1.8Z" fill="#dfe3e8" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>'
              f'<path d="M-3,0L-7,2.2" stroke="{C.INK}" stroke-width="3.2"/><path d="M-3,0L-7,2.2" stroke="{C.CORAL}" stroke-width="2.4"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.INK}" stroke-width="2.5" transform="rotate(-20 -10.6 4.2)"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.CORAL}" stroke-width="1.7" transform="rotate(-20 -10.6 4.2)"/></g>')
    return o + f'<circle r="0.8" fill="{C.INK}"/></g>'


def step_4():
    sc = C.Scene(P)
    edge(sc)
    pic = C.Picture("step-4", "The strip lies 2 cm on the table under a piece of tape. The other 10 cm hang straight down from the table edge.",
                    size=S2, page=4, kind="build", step=4, state=[], shows_answer=False, hides="the strip hangs straight", no_new_parts_reason="only paper and tape")
    fr = pic.scene(sc, EDGE, crop=((14, 0, -28), 146))
    a, b = fr.w((1, 5, 0)), fr.w((1, 5, -I["sl"]))
    pic.add(C.dim(a[0] + 21, a[1], b[0] + 21, b[1], "10 cm hang free"))
    t = fr.w((-12, 0, 1))
    pic.add(hand(t[0] + 1.2, t[1] - 1.0, 1.3, 48, "point"))
    pic.arrow(fr, (t[0] - 3, t[1] - 11), (-15, -4, 1), "tape", w=1.3)
    pic.pointer(fr, 20, 25, "2 cm on the table", (-17.5, -9, 1))
    return pic


def step_5():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -TABLE_T))
    pad(sc)
    pic = C.Picture("step-5", "One hand grips the outer side of the pad. The other hand rubs the clear sheet to and fro with a pad of dry paper towel.",
                    size=S2, page=4, kind="build", step=5, state=["pad_frame"], new=[("pad_new", 1)], shows_answer=False, hides="nothing: no test yet")
    fr = pic.scene(sc, VIEW, crop=((6, 0, 14), 100))
    pic.add(glare(fr))
    x, y = fr.w((6, 6, PAD_Z))
    pic.add(f'<g transform="translate({x:.2f},{y:.2f}) scale(1.15)"><path d="M-9,1.5Q-10.5,-3.5 -5.5,-5Q-1,-8 3.5,-5.6Q9.5,-5.5 9,-0.5Q10,4 4,4Q-1,6 -5,4.2Q-9,4.6 -9,1.5Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<path d="M-5.5,-1.5q2,2 1,4.4M1,-0.6q-1,2 0.6,3.8M5.6,-0.6q0.6,1.6 -0.4,3" fill="none" stroke="{C.INK}" stroke-width="0.25"/></g>')
    pic.add(hand(x + 1.5, y - 4.4, 1.7, 42, "flat"))
    q = fr.w((-I["L"] / 2, -6, 3))
    pic.add(hand(q[0] - 3.4, q[1] + 0.4, 1.5, 192, "pinch"))
    m = fr.w((4, -36, PAD_Z))
    c = fr.w((-14, -36, PAD_Z)), fr.w((30, -36, PAD_Z))
    pic.add(*double(c[0], c[1]))
    pic._aim(fr, c[1], (30, -36, PAD_Z), "sheet (to and fro)")
    pic.pointer(fr, 71, 38.4, "paper towel", (x + 8.5, y + 3))
    pic.add(C.boxed(15, 38.4, "30 strokes"))
    return pic


# ---------------------------------------------------------------- page 5: guess and try
def mini(pic, box, touch, ok):
    sc = C.Scene(P)
    pad(sc)
    pl, fo = wrapped(sc, (0, 0, PAD_Z + (0 if touch else 26)))
    fr = pic.scene(sc, VIEW, box=box, region=None, crop=((0, 0, 70), 102), lw=0.24)
    bx = box[0] + box[2]
    pic.add(C.tick_box(bx - 8, 3, 6.4), C.tick(bx - 4.8, 6.2, 5) if ok else C.cross(bx - 4.8, 6.2, 5.6))
    if touch:
        x, y = fr.w(fo.pt((-22, -18, 3.8)))
        pic.add(inside(box, hand(x - 0.5, y + 0.2, 0.75, -165, "point")))
    else:
        a, b = fr.w((-60, 0, 14)), fr.w((-60, 0, 74))
        pic.add(C.arrow(*a, *b, w=0.9, hs=2.6))
    pic.add(C.text(box[0] + box[2] / 2, box[1] + box[3] + 4.2, "touch first" if touch else "just lift"))


def guess(letter, a, b, alt):
    pic = C.Picture("guess-" + letter, alt, size=(57.4, 31.5), page=5, kind="guess", state=["pad_frame", "plate"], shows_answer=False, hides="one of three guesses, all drawn alike")
    mini(pic, (1, 1, 27.2, 24), False, a)
    mini(pic, (29.2, 1, 27.2, 24), True, b)
    pic.add(f'<path d="M28.7,2V29.5" stroke="{C.INK}" stroke-width="0.35"/>')
    return pic


def guess_a():
    return guess("a", True, True, "Guess A: a tick for just lifting and a tick for touching first.")


def guess_b():
    return guess("b", False, True, "Guess B: a cross for just lifting and a tick for touching first.")


def guess_c():
    return guess("c", True, False, "Guess C: a tick for just lifting and a cross for touching first.")


def step_6():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -TABLE_T))
    pad(sc)
    pl, fo = wrapped(sc, (0, 0, PAD_Z + 40))
    pic = C.Picture("step-6", "A hand holds the wrapped plate only by its knob and lifts it straight up off the pad.", size=T2, page=5, kind="try", step=6, state=["pad_frame", "plate"],
                    shows_answer=False, hides="nothing: the strip is not shown", no_new_parts_reason="pad and plate are ready")
    fr = pic.scene(sc, VIEW, crop=((10, 0, 80), 206))
    pic.add(glare(fr, where=((-34, -32, 12), (22, -38, 14))))
    spot(fr, pic, pl, 1.15, 12, 3.4)
    a, b = fr.w((-62, 0, 20)), fr.w((-62, 0, 100))
    pic.arrow(fr, a, b, "plate (straight up)", w=1.4, hs=4)
    pic.pointer(fr, 71, 26, "only the knob", pl.pt((I["kd"] / 2 * math.sin(math.radians(20)), -I["kd"] / 2 * math.cos(math.radians(20)), I["ph"] - 4)))
    return pic


def at_strip(pic, box, lean=0.0, half=100, mid=(38, 0, -34), hs=1.3):
    sc = C.Scene(P)
    edge(sc, lean)
    pl, fo = wrapped(sc, AT_STRIP)
    fr = pic.scene(sc, BESIDE, box=box, crop=(mid, half))
    spot(fr, pic, pl, hs, 14, 3.0 * hs)
    return fr, pl, fo


def step_7():
    pic = C.Picture("step-7", "The plate hangs in the air beside the bottom of the paper strip, two fingers away from it. The strip still hangs straight. A question mark: what will it do?",
                    size=T2, page=5, kind="try", step=7, state=["plate"], shows_answer=False, hides="the strip hangs straight, a ? stands beside it", no_new_parts_reason="the plate goes to the strip")
    fr, pl, fo = at_strip(pic, (0, 0, *T2), 0, 172, (32, 0, -44), 1.05)
    c, e = math.cos(math.radians(BESIDE[1])), math.sin(math.radians(BESIDE[1]))
    R = I["D"] / 2 + 0.6                                   # the rim of the plate nearest to the strip in this view
    a, b = fr.w((1, 5, -I["sl"])), fr.w((AT_STRIP[0] - R * c, -R * e, STRIP_Z))
    y = max(a[1], b[1]) + 4.8
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}V{y + 1:.2f}M{b[0]:.2f},{b[1]:.2f}V{y + 1:.2f}" stroke="{C.INK}" stroke-width="0.35"/>',
            C.arrow(a[0] - 6, y, a[0], y, w=0.9, hs=2.6), C.arrow(b[0] + 6, y, b[0], y, w=0.9, hs=2.6))
    pic.add(C.boxed(a[0] - 19, y - 1, "two fingers"))
    pic.add(question(a[0] - 13, a[1] - 13, 4.6))
    return pic


def step_8():
    sc = C.Scene(P)
    pl, fo = wrapped(sc, (0, 0, 0))
    pic = C.Picture("step-8", "One hand holds the plate in the air by its knob. One finger of the other hand touches the foil.", size=S3, page=5, kind="try", step=8, state=["plate"],
                    shows_answer=False, hides="nothing: no strip here", no_new_parts_reason="the same plate, in the air")
    fr = pic.scene(sc, VIEW, crop=((2, 0, 56), 112))
    spot(fr, pic, pl, 1.15, 14, 3.8)
    finger(fr, pic, fo, 1.15, -158, (-24, -14, 3.8))
    return pic


def step_9():
    W, H = 119.8, 40
    pic = C.Picture("step-9", "Three pictures in a row. One: the plate stands on the pad and one finger touches the foil on top. Two: the finger goes away. Three: a hand lifts the plate straight up by its knob.",
                    size=(W, H), page=5, kind="try", step=9, state=["pad_frame", "plate"], shows_answer=False, hides="nothing: the strip is not shown", no_new_parts_reason="pad and plate again")
    w = W / 3
    for i, t in enumerate(("touch", "finger away", "then lift")):
        sc = C.Scene(P)
        sc.put("table", at=(0, 0, -TABLE_T))
        pad(sc)
        pl, fo = wrapped(sc, (0, 0, PAD_Z + (34 if i == 2 else 0)))
        fr = pic.scene(sc, VIEW, box=(i * w, 0, w, H), crop=((0, 0, 54), 112))
        if i < 2:
            finger(fr, pic, fo, 1.1, -160, (-24, -14, 3.8), gap=0 if i == 0 else 5.5)
        if i == 1:
            x, y = fr.w(fo.pt((-24, -14, 3.8)))
            pic.add(C.arrow(x + 1, y - 5, x - 9, y - 1.4, w=1.2))
        if i == 2:
            spot(fr, pic, pl, 1.0, 14, 3.0)
            a, b = fr.w((-62, 0, 24)), fr.w((-62, 0, 84))
            pic.arrow(fr, a, b, "plate (straight up)", w=1.3, hs=3.6)
        pic.add(C.boxed(i * w + w / 2 + 1, H - 4.6, t))
    for i in (1, 2):
        pic.add(f'<path d="M{i * w:.2f},0.5V{H - 0.5}" stroke="{C.INK}" stroke-width="0.5"/>')
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    W, H = 100, 34
    pic = C.Picture("answer", "Left: the plate was just lifted. The paper strip beside it hangs straight. Right: the plate was touched on the pad, then lifted. The strip has swung over and touches the plate.",
                    size=(W, H), page=6, kind="inset", state=["plate"], shows_answer=True)
    at_strip(pic, (0, 0, W / 2, H), 0, 117, (36, 0, -50), 0.85)
    at_strip(pic, (W / 2, 0, W / 2, H), FINGERS + 0.6, 117, (36, 0, -50), 0.85)
    pic.add(f'<path d="M{W / 2},0.5V{H - 0.5}" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(C.boxed(13, H - 4.4, "just lifted"), C.boxed(W / 2 + 22, H - 4.4, "touched, then lifted"))
    return pic


def flow(x, y):
    """minus on its way from the foil at (x, y) through the fingertip and along the hand: thin, blue and dashed, unlike a lift arrow"""
    blue = "#1f5f99"
    a = math.radians(160)
    q = lambda d: (x - 0.9 + math.cos(a) * d, y - 3.0 - math.sin(a) * d)
    e, m = q(12.6), q(5.6)
    way = f"M{x:.2f},{y:.2f}Q{q(0)[0]:.2f},{q(0)[1]:.2f} {q(10.6)[0]:.2f},{q(10.6)[1]:.2f}"
    n = (-math.sin(a), -math.cos(a))
    b = q(10.2)
    tip = f"M{e[0]:.2f},{e[1]:.2f}L{b[0] + n[0] * 1.5:.2f},{b[1] + n[1] * 1.5:.2f}L{b[0] - n[0] * 1.5:.2f},{b[1] - n[1] * 1.5:.2f}Z"
    dot = lambda c: f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="1.5" fill="#ffffff" stroke="{blue}" stroke-width="0.35"/>' + C.text(c[0], c[1] + 1.2, "−", size=4.0, weight=900, colour=blue)
    return (f'<path d="{way}" fill="none" stroke="#ffffff" stroke-width="1.7"/><path d="{way}" fill="none" stroke="{blue}" stroke-width="0.8" stroke-dasharray="1.3 0.7"/>'
            f'<path d="{tip}" fill="{blue}" stroke="#ffffff" stroke-width="0.35"/>' + dot((x, y)) + dot(m))


def science():
    """a slice through sheet, foil and plate, in the proportions of the CAD (the foil is drawn much thicker)"""
    W, H = 174, 33.4
    pic = C.Picture("science", "Four slices through the plate and the sheet, with plus and minus signs for the two kinds of charge. One: on the pad, minus is pushed to the top of the foil and plus is left over at the bottom. "
                    "Two: just lifted, minus has spread back. Three: a finger touches the foil, and a dashed arrow shows minus flowing from the foil through the fingertip into the hand. Four: lifted after the touch, only plus is left over.",
                    size=(W, H), page=6, kind="science", state=["plate"], drawn=["plate"], shows_answer=True)
    w, k = W / 4, 0.34
    sign = lambda x, y, s, c: C.text(x, y + 1.45, s, size=4.4, weight=900, colour=c)
    MINUS, PLUS = "#1f5f99", "#a83a22"
    for i, t in enumerate(("on the pad", "just lifted", "touched", "then lifted")):
        cx, up = i * w + w / 2, 0 if i in (0, 2) else 7.4
        ys = 27.0                                          # top of the sheet
        r = I["D"] / 2 * k
        o = f'<rect x="{cx - 18:.2f}" y="{ys}" width="36" height="4.6" fill="{C.GLASS}" stroke="{C.INK}" stroke-width="0.35"/>'
        o += "".join(sign(cx - 15 + 6 * j, ys + 2.3, "−", MINUS) for j in range(6))
        yb = ys - 0.4 - up                                 # underside of the foil
        th = 9.0
        o += f'<rect x="{cx - r - 1.5:.2f}" y="{yb - th:.2f}" width="{2 * r + 3:.2f}" height="{th}" rx="1.6" fill="{FOIL}" stroke="{C.INK}" stroke-width="0.4"/>'
        o += f'<rect x="{cx - r + 1.4:.2f}" y="{yb - 5.6:.2f}" width="{2 * r - 2.8:.2f}" height="2.2" rx="0.6" fill="{C.PLUM}" stroke="{C.INK}" stroke-width="0.3"/>'
        o += f'<path d="M{cx - 2.4:.2f},{yb - 5.4:.2f}V8.2H{cx + 2.4:.2f}V{yb - 5.4:.2f}Z" fill="{C.PLUM}" stroke="{C.INK}" stroke-width="0.35"/>'
        top, bot = yb - th + 1.8, yb - 1.8
        xs = [cx - 11.5, cx - 5.8, cx + 5.8, cx + 11.5]
        if i == 0:
            o += "".join(sign(x, bot, "+", PLUS) + sign(x, top, "−", MINUS) for x in xs)
        elif i == 1:
            o += "".join(sign(x, bot if j % 2 else top, "+", PLUS) + sign(x, top if j % 2 else bot, "−", MINUS) for j, x in enumerate(xs))
        elif i == 2:
            o += "".join(sign(x, bot, "+", PLUS) for x in xs)
        else:
            o += "".join(sign(x, bot if j in (1, 2) else top, "+", PLUS) for j, x in enumerate(xs))
        pic.add(o)
        if i == 2:
            pic.add(inside((i * w, 0, w, H), hand(cx - 7.6, yb - th - 0.9, 1.05, 160, "point")), flow(cx - 6.6, yb - th + 1.9))
        if i in (1, 3):
            pic.add(C.arrow(cx + 18.2, yb - 1, cx + 18.2, yb - 13, w=1.0, hs=3))
        pic.add(C.badge(i * w + 4.6, 4.9, str(i + 1), r=2.9, size=4.4), C.text(i * w + 8.6, 6.4, t, anchor="start"))
        if i:
            pic.add(f'<path d="M{i * w:.2f},0.5V{H - 0.5}" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic


FIGS = [hero, parts, adult_cut, adult_tape, adult_table, step_1, step_2, step_3, step_4, step_5, guess_a, guess_b, guess_c, step_6, step_7, step_8, step_9, answer, science]


def main():
    global tone
    import render
    for fn in FIGS:
        name = fn.__name__.replace("_", "-")
        if ONLY and name not in ONLY:
            continue
        tone = TONES[TONE_OF.get(name, 0)]
        path = fn().save(man)
        if os.environ.get("PNG"):
            render.svg_to_png(path, os.path.join(os.environ["PNG"], name + ".png"), 1600)
    man.write()


if __name__ == "__main__":
    main()
