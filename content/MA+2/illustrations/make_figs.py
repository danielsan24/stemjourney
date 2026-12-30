#!/usr/bin/env python3
"""The pictures of the card MA+2 "The Two-Arm Drawing Machine", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MA+2/illustrations/make_figs.py [name ...]
Every pose comes from experiments/MA+2/model.py: place(params, hole, turns). Before page 6 the machine stands at its start, or
within the first three quarters of a turn with the line drawn so far; hole 2 is shown only at its start.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MA+2"))
import cadfig as C  # noqa: E402
import model as K  # noqa: E402

VIEW = (46, -16)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MA+2")
M = P.cad("experiments/MA+2/cad/ma_plus_2.py")
P.cad("experiments/MC-1/cad/mc_1.py")
PEN = "#1f4f8f"                           # the marker and its line
TAPE = "#f1e3b4"
PAR = {k: v["value"] for k, v in list(K.INPUTS.items()) + list(K.ASSUMPTIONS.items())}


def arrow_pts(z):
    r0, r1, hw, sw = M.G.arrow_dims(z)
    m = r0 + (r1 - r0) * 0.55
    return [(r0, -sw), (m, -sw), (m, -hw), (r1, 0), (m, hw), (m, sw), (r0, sw)]


I = P.num("nums", lambda: dict(
    top=M.G.FOOT_H + M.G.BOARD_T, gt=M.G.GEAR_T, wt=M.WHEEL_TOP, pt=M.PIN_TOP, az=M.ARM_Z, at=M.ARM_T, sz=M.SHORT_Z, pf=M.G.PIN_FLAT, fl=M.FLAT,
    ld=M.G.LABEL_DEPTH, sd=M.G.SIZE_MARK_D, md=M.MARK_DEEP, bw=M.G.BOARD_W, bd=M.G.BOARD_D, a45=arrow_pts(45), a30=arrow_pts(30), tri=M.G.mark_tri("A"),
    ax=M.APEX_X, cb=M.COL_BACK, cy=M.COL_Y, vd=M.V_DEEP, bz=M.BAND_Z, bh=M.BAND_H, bi=M.BAND_DEEP, kx=M.KEY_X, ch=M.COL_H, col=M.COLLAR_H, gl=M.GRIP_L))
TOP, WT = I["top"], I["wt"]
NEAR = I["bd"] / 2 - 4                    # the near edge of the paper, against the two far feet
AX, BX = K.AX, K.BX


def plate(w, d, z0, h, x=0.0, y=0.0):
    from build123d import Align, Box, Pos
    return Pos(x, y, z0) * Box(w, d, h, align=(Align.CENTER, Align.CENTER, Align.MIN))


def paper(w=297.0, d=210.0):
    return plate(w, d, -0.3, 0.3, y=d / 2)


def band():
    """a rubber band round the column of the pen stand and the marker, wound three times"""
    from build123d import Polygon as BP, Pos, extrude
    from shapely.geometry import MultiPoint, Point
    b, f, y = I["ax"] - I["cb"] + I["bi"], I["ax"] + I["vd"], I["cy"] - I["bi"]
    hull = MultiPoint([(b, -y), (b, y), (f, y), (f, -y)]).union(Point(0, 0).buffer(K.MARKER_NOM / 2, 24)).convex_hull
    face = lambda e: BP(*list(hull.buffer(e, 6).simplify(0.01).exterior.coords)[:-1], align=None)
    out = None
    for k in range(3):
        r = Pos(0, 0, I["bz"] + 1.6 + 2.1 * k) * (extrude(face(1.0), amount=1.7) - extrude(face(0.02), amount=1.7))
        out = r if out is None else out + r
    return out


def tape_fold(w=14.0):
    """a strip 8 cm long that starts on the board (x < 0), slants down beside it and ends on the table; z = 0 is the table"""
    from build123d import Plane, Polygon as BP, extrude
    t, top = 0.4, TOP + 0.05
    prof = [(-15, top), (0.4, top), (22, 0.05), (50, 0.05)]
    up = [(-15, top + t), (0.7, top + t), (22.3, 0.05 + t), (50, 0.05 + t)]
    return extrude(Plane.XZ * BP(*prof, *up[::-1], align=None), amount=w / 2, both=True)


def strip(w=34.0, d=12.0):
    return plate(w, d, 0.05, 0.3)


def pin():
    from build123d import Pos, Rot
    return Rot(0, 90, 0) * Pos(0, 0, -M.G.PIN_FLAT) * M.G.pin("M")


def handle_up():
    from build123d import Pos, Rot
    return Rot(0, -90, 0) * Pos(0, 0, -M.FLAT) * M.handle()


def short_use():
    """in use: plain face up at z = 0, pegs down; the thin peg at x = 0"""
    from build123d import Rot
    return Rot(180, 0, 0) * M.short_arm()


def marker():
    """a felt-tip of 9 mm, tip at z = 0, its cap on the other end"""
    r = K.MARKER_NOM / 2
    return C.turned([(0, 0), (0.5, 0), (1.1, 1.2), (1.1, 5), (2.4, 6), (r, 15), (r, 104), (r + 0.7, 104), (r + 0.7, 132), (0, 132)])


def marker_open():
    r = K.MARKER_NOM / 2
    return C.turned([(0, 0), (0.5, 0), (1.1, 1.2), (1.1, 5), (2.4, 6), (r, 15), (r, 116), (0, 116)])


def dec(pts, z, col=C.PAPER):
    return ([(x, y, z) for x, y in pts], col)


P.add("board", lambda: M.G.board(), C.SKY, marks=[TOP - I["ld"]], halo=C.PAPER)
P.add("gear45", lambda: M.G.gear(45, crank_r=30), C.LEAF, marks=[I["gt"] - 0.6], decals=[dec(I["a45"], I["gt"])], label="big gear")
P.add("gear30", lambda: M.G.gear(30, crank_r=20), C.CORAL, marks=[I["gt"] - 0.6], decals=[dec(I["a30"], I["gt"])], label="small gear")
P.add("pin", pin, C.PLUM, marks=[-I["sd"]], id="pin_M")
P.add("handle", handle_up, C.PLUM)
P.add("stand", lambda: M.stand(), C.GREY, label="pen stand")
P.add("long_arm", lambda: M.long_arm(), C.SUN, marks=[I["at"] - I["md"]], label="long arm")
P.add("short_arm", short_use, "#c9b6e4", label="short arm")
P.add("marker", marker, PEN, id=None)
P.add("marker_open", marker_open, PEN, id=None)
P.add("cap", lambda: C.cylinder(K.MARKER_NOM + 1.4, 28), PEN, id=None)
P.add("band", band, C.CORAL, id=None, label="rubber band")
P.add("paper", paper, C.PAPER, id=None)
P.add("tape", tape_fold, TAPE, id=None)
P.add("strip", strip, TAPE, id=None)


# ---------------------------------------------------------------- the machine, posed with the model's numbers
def pose(k="1", turns=0.0):
    pen, q1, q2, j = K.place(PAR, k, turns)
    t1 = math.degrees(math.atan2(pen[1] - q1[1], pen[0] - q1[0]))
    t2 = math.degrees(math.atan2(j[1] - q2[1], j[0] - q2[0]))
    return pen, q1, q2, j, t1, t2


def angles(turns):
    return 90.0 + 360.0 * turns, K.MESH_SMALL - 540.0 * turns


def gears(sc, turns=0.0, big=0, small=0, big_pin=0, small_pin=0):
    """both gears on their pins; big, small: lifted this high (None: not there)"""
    a, b = angles(turns)
    out = []
    for n, o, r, up in (("gear45", AX, a, big), ("gear30", BX, b, small)):
        if up is not None:
            out += [sc.put(n, at=(*o, TOP + up), rz=r), sc.put("pin", at=(*o, I["pt"] + up), rz=0)]
    return out


def tapes(sc, up=0, names=("l", "r", "e")):
    w, d = I["bw"] / 2, I["bd"] / 2
    pos = {"l": ((-w, -d), 225), "r": ((w, -d), 315), "e": ((w, 0), 0)}
    return [sc.put("tape", at=(*pos[n][0], up), rz=pos[n][1]) for n in names]


def sheet(sc, dy=0, corners=True):
    s = sc.put("paper", at=(AX[0], NEAR + dy, 0))
    if corners:
        for sx in (-1, 1):
            for sy, y in ((-1, 0), (1, 210)):
                sc.put("strip", at=(AX[0] + sx * 146, NEAR + y - sy * 2.5, 0), rz=45 * sx * sy * -1)
    return s


def line(pic, fr, k, t0, t1, w=0.9):
    """the line drawn from turn t0 to turn t1: only the stretches no part hides"""
    n = max(20, int(700 * (t1 - t0)))
    run, runs = [], []
    for i in range(n + 1):
        q = (*K.place(PAR, k, t0 + (t1 - t0) * i / n)[0], 0.0)
        if fr.shows(q):
            if not run:
                runs.append(run)
            run.append(fr.w(q))
        else:
            run = []
    d = "".join("M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in r) for r in runs if len(r) > 1)
    pic.under.append(C._clipped(f'<path d="{d}" fill="none" stroke="{PEN}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>',
                                f'<rect x="0" y="0" width="{pic.w}" height="{pic.h}"/>'))


def dot(pic, fr, k="1", r=1.0):
    x, y = fr.w((*K.place(PAR, k, 0)[0], 0))
    pic.under.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{PEN}" stroke="#ffffff" stroke-width="0.3"/>')
    return x, y


def base(turns=0.0, tape=True, page=True):
    sc = C.Scene(P)
    b = sc.put("board")
    gears(sc, turns)
    if tape:
        tapes(sc)
    if page:
        sheet(sc)
    return sc, b


def arms(sc, k="1", turns=0.0, short=0, long_=0, stand=0, handle=0, pen=0, rubber=0, open_pen=False):
    """each value: lifted this many mm; None: not there"""
    p, q1, q2, j, t1, t2 = pose(k, turns)
    o = {}
    if handle is not None:
        o["handle"] = sc.put("handle", at=(*q1, WT + handle), rz=0)
    if stand is not None:
        o["stand"] = sc.put("stand", at=(*p, stand), rz=t1)
    if long_ is not None:
        o["long_arm"] = sc.put("long_arm", at=(*q1, I["az"] + long_), rz=t1)
    if short is not None:
        o["short_arm"] = sc.put("short_arm", at=(*q2, I["sz"] + I["at"] + short), rz=t2)
    if pen is not None:
        o["marker"] = sc.put("marker_open" if open_pen else "marker", at=(*p, pen), rz=t1)
    if rubber is not None:
        o["band"] = sc.put("band", at=(*p, rubber), rz=t1)
    return o


def ring(x, y, r, col=C.INK, dash=""):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="#ffffff" stroke-width="1.8"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="{col}" stroke-width="0.8"{dash}/>')


ALL = ["board", "gear45", "gear30", "pin", "handle", "stand", "long_arm", "short_arm"]
S2, S3 = (88.5, 35), (56.7, 48)           # a step picture, two or three to a row


# ---------------------------------------------------------------- page 1
def hero():
    t = 0.7
    sc, b = base(t)
    o = arms(sc, "1", t)
    pic = C.Picture("hero", "The finished machine. Two gears stand on a blue board. Each gear moves one arm. The two arms are joined, and a marker at the end of the long arm "
                    "draws a curved line on white paper. A child's hand holds the handle on the big gear.",
                    size=(182, 85), page=1, kind="cover", state=ALL, shows_answer=False, hides="less than three quarters of the first turn, only the line drawn so far")
    fr = pic.scene(sc, (40, -44), crop=((-10, 62, 45), 214))
    line(pic, fr, "1", 0, t, 0.9)
    x, y = fr.w(o["handle"].pt((0, 0, 28)))
    pic.add(C.hand(x, y + 1.2, 1.15, -20, "pinch"))
    return pic


def parts():
    v = (40, -16)
    pic = C.Picture("parts", "The parts. New for this card: pen stand, long arm with holes 1 and 2, short arm with two pegs, handle. From station 2: board, big gear, small gear and two pins.",
                    size=(98, 82), page=1, kind="bom", state=ALL, new=[], shows_answer=False)

    def one(name, box, at=(0, 0, 0), **k):
        s = C.Scene(P)
        it = s.put(name, at=at, **k)
        return pic.scene(s, v, box=box), it
    f1, a = one("long_arm", (3, 6, 56, 15))
    f2, s = one("stand", (73, 2.5, 24, 28))
    f3, h = one("short_arm", (3, 26, 32, 11), tilt=[("x", 180)])
    f4, d = one("handle", (42, 24, 14, 14.5), tilt=[("x", -62)])      # tilted, so that its thin peg is seen below the collar
    pic.add(C.label(3.5, 6.6, "New for this card", anchor="start"))
    pic.pointer(f1, 60, 19.5, "long arm", (110, -8, 2))
    pic.pointer(f2, 83, 36, "pen stand", s.pt((4, -20, 5)))
    pic.pointer(f3, 19, 41, "short arm", h.pt((45, 3, -4)))
    pic.pointer(f4, 62, 41, "handle", d.pt((3, -5.5, 2.5)))
    pic.add(f'<path d="M3,45.5H95" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.5 1.2"/>', C.label(3.5, 51, "From station 2", anchor="start"))
    g1, b = one("board", (3, 52.5, 38, 22))
    g2, g = one("gear45", (42, 47.5, 24, 21), rz=60)
    g3, q = one("gear30", (66, 58, 15, 13), rz=60)
    s2 = C.Scene(P)
    s2.put("pin", at=(0, 0, 0))
    p2 = s2.put("pin", at=(16, 0, 0))
    g4 = pic.scene(s2, v, box=(82, 55, 13, 15))
    pic.pointer(g1, 13, 77.5, "board", (-50, -55, 20))
    pic.pointer(g2, 38, 77.5, "big gear", g.pt((-28, 32, 6)))
    pic.pointer(g3, 66, 77.5, "small gear", q.pt((-26, 10, 6)))
    pic.pointer(g4, 89, 77.5, "2 pins", p2.pt((1, -3.6, -22)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    h = sc.put("handle", at=(0, 0, 0))
    s = sc.put("stand", at=(K.PEN, 0, -5 - WT + WT), rz=0)
    s.at = np.array([K.PEN, 0, h.at[2] + I["col"] - I["az"]], float)
    a = sc.put("long_arm", at=(0, 0, 66))
    r = sc.put("short_arm", at=(K.HOLE["1"] - K.SHORT * 0 + 0, 0, 100), rz=180)
    r.at = np.array([K.HOLE["1"] + K.SHORT, 0, 100], float)
    for p, q in (((K.HOLE["1"], 0, 92), (K.HOLE["1"], 0, 70)), ((K.PEN + I["kx"], 0, 66), (K.PEN + I["kx"], 0, 17))):
        sc.line(p, q)
    pic = C.Picture("adult-fit", "Test fit: the long arm drops over the handle and over the pen stand. The thick peg of the short arm drops into hole 1.",
                    size=(82, 54), page=2, kind="inset", state=["handle", "stand", "long_arm", "short_arm"], shows_answer=False, hides="nothing: no gears")
    fr = pic.scene(sc, (30, -16), room=(1, 1, 6, 1))
    pic.arrow(fr, (0, 0, 53), (0, 0, 36), "handle.top")
    pic.pointer(fr, 14, 49.5, "handle", (0, -6.9, 2))
    pic.pointer(fr, 44, 49.5, "pen stand", s.pt((-15, -22, 2.5)))
    pic.pointer(fr, 22, 9, "short arm", r.pt((60, 7, -2.5)))
    pic.pointer(fr, 38, 39, "long arm", (54, -8, 68))
    return pic


def adult_table():
    sc, b = base(0)
    arms(sc, "1", 0)
    pic = C.Picture("adult-table", "The table from above: 50 by 55 cm free. The board lies nearest to the child, with three strips of tape. The paper lies behind it, 10 cm or more from the edge of the table.",
                    size=(82, 75), page=2, kind="inset", state=ALL, shows_answer=False, hides="the start: no line yet")
    k = 70.0 / 600
    fr = pic.scene(sc, (90, 0), region=(-290, -214, 230, 386), box=(10.7, 1.5, 520 * k, 70))
    x0, y0, x1, y1 = *fr.w((-280, 378, 0))[:2], *fr.w((220, -172, 0))[:2]
    pic.add(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="1.5" fill="none" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="2 1.2"/>')
    pic.add(C.dim(x0, y0 + 5, x1, y0 + 5, "50 cm free"), C.text(41, 72.2, "child sits here"))
    pic.add(C.arrow(x0 + 4, 46, x0 + 4, y0 + 0.4, w=0.5, hs=2.2), C.arrow(x0 + 4, 46, x0 + 4, y1 - 0.4, w=0.5, hs=2.2), C.text(x0 + 5.6, 51.5, "55 cm", anchor="start"))
    e = fr.w((AX[0] + 148.5, 150, 0))
    pic.add(C.arrow((e[0] + x1) / 2, e[1], e[0] + 0.3, e[1], w=0.5, hs=2.2), C.arrow((e[0] + x1) / 2 - 0.2, e[1], x1 - 0.3, e[1], w=0.5, hs=2.2), C.label((e[0] + x1) / 2 - 0.9, e[1] + 5.8, "10 cm"))
    for w, X, Y in (((-107.5, -87.5, 1), 26, 62.3), ((121, 0, 1), 63.2, 51.3)):
        pic.pointer(fr, X, Y, "tape", w)
    return pic


def adult_pinch():
    sc, b = base(0.45)
    o = arms(sc, "1", 0.45, pen=0)
    pic = C.Picture("adult-pinch", "Two pinch points are ringed: 1 where the gears meet, 2 between the two arms. The hand holds only the handle.",
                    size=(82, 58), page=3, kind="inset", state=ALL, shows_answer=False, hides="less than half of the first turn; the drawing is outside the picture")
    fr = pic.scene(sc, VIEW, crop=((-6, 20, 30), 84))
    x, y = fr.w(o["handle"].pt((0, 0, 28)))
    pic.add(C.hand(x, y + 1, 1.0, 190, "pinch"))
    m = (AX[0] + 45 * math.cos(math.radians(38)), AX[1] + 45 * math.sin(math.radians(38)), WT)
    j = pose("1", 0.45)[3]
    for n, w, X, Y in (("1", m, 74, 50), ("2", (j[0] + 9, j[1] - 6, I["az"] + 4), 40, 7)):
        a, c = fr.w(w)
        d = math.hypot(X - a, Y - c)
        pic.add(ring(a, c, 3.4, C.CORAL), C.leader(X, Y, a + (X - a) / d * 3.4, c + (Y - c) / d * 3.4, dot=False), C.badge(X, Y, n))
    return pic


def adult_tail():
    sc = C.Scene(P)
    b = sc.put("board")
    q = gears(sc)
    pic = C.Picture("adult-tail", "The board from below: the split tail of a pin sticks out of its hole. Its slit is seen as an upright gap. Two arrows squeeze the left and the right tip together.",
                    size=(82, 25), page=2, kind="inset", state=["board", "pin", "gear45", "gear30"], omitted=["gear30", "gear45"], shows_answer=False, hides="nothing: no drawing")
    fr = pic.scene(sc, (-38, 90), crop=((AX[0], AX[1], TOP - 11), 30))
    x, y = fr.w(q[1].pt((0, 0, -28.5)))
    pic.arrow(fr, (x - 15, y), (x - 5.4, y), "pin_M.tail tip, left")
    pic.arrow(fr, (x + 15, y), (x + 5.4, y), "pin_M.tail tip, right")
    return pic


# ---------------------------------------------------------------- page 4: build
def above(big=True, small=True):
    z = C.Scene(P)
    z.put("board")
    gears(z, big=0 if big else None, small=0 if small else None)
    return z


def step1():
    sc = C.Scene(P)
    b = sc.put("board")
    g, p = gears(sc, big=47, small=None)
    pic = C.Picture("step-1", "Step 1: the big gear on its pin comes down to hole 45. The close-up from above shows the gear in its place: its white arrow points at the triangle beside 45.",
                    size=S2, page=4, kind="build", step=1, state=["board", "gear45", "pin"], new=[("gear45", 1), ("pin", 1)], shows_answer=False, hides="nothing: one gear only")
    fr = pic.scene(sc, VIEW, crop=((44, 13, TOP + 42), 154))
    pic.arrow(fr, p.pt((0, 0, -31)), (*AX, TOP), "board.hole 45")
    pic.zoom(None, (AX[0] - 4, 32, TOP), 21, (70.8, 18.5), 16, sc=above(small=False), view=(90, 0))
    return pic


def step2():
    sc = C.Scene(P)
    b = sc.put("board")
    g = gears(sc, small=46.6)
    pic = C.Picture("step-2", "Step 2: the small gear on its pin comes down to hole T30, beside the big gear. The close-up from above shows both gears in place: both white arrows point the same way.",
                    size=S2, page=4, kind="build", step=2, state=["board", "gear45", "gear30", "pin"], new=[("gear30", 1), ("pin", 1)], shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=((44, 13, TOP + 52), 154))
    pic.arrow(fr, g[3].pt((0, 0, -31)), (*BX, TOP), "board.hole T30")
    pic.pointer(fr, 13, 19, "T30", (BX[0] - 5.5, BX[1] - 3, TOP))
    pic.zoom(None, (0, 24, TOP), 58, (70.8, 18.5), 16, sc=above(), view=(90, 0))
    return pic


def step3():
    sc = C.Scene(P)
    b = sc.put("board")
    gears(sc)
    tapes(sc, 0)
    pic = C.Picture("step-3", "Step 3: three strips of tape hold the board on the table: 1 and 2 over the two corners nearest to you, 3 over the right-hand edge.",
                    size=S2, page=4, kind="build", step=3, state=["board", "gear45", "gear30", "pin"], new=[], no_new_parts_reason="only tape from home is added", shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=((8, -10, 10), 172))
    w, d = I["bw"] / 2, I["bd"] / 2
    e = (w + 9, 0, 14)
    a = fr.w(e)
    pic.arrow(fr, (a[0], a[1] - 13), e, "board.right-hand edge (tape)")
    for n, q, dx, dy in (("1", (-w - 22, -d - 22, 0), -7, -6), ("2", (w + 22, -d - 22, 0), 8, 0), ("3", (w + 44, 0, 0), 6, -1)):
        x, y = fr.w(q)
        pic.add(C.badge(x + dx, y + dy, n))
    return pic


def step4():
    sc, b = base(0)
    pic = C.Picture("step-4", "Step 4: the long edge of the paper goes under the far side of the board. The close-up from above shows the fold in the paper in line with the triangle beside 45.",
                    size=S2, page=4, kind="build", step=4, state=["board", "gear45", "gear30", "pin"], new=[], no_new_parts_reason="only paper from home is added", shows_answer=False, hides="the paper is empty")
    fr = pic.scene(sc, VIEW, crop=((34, 92, 0), 232))
    pic.arrow(fr, (AX[0] - 72, NEAR + 140, 0), (AX[0] - 72, NEAR + 34, 0), "paper (towards the board)", w=1.5, hs=4.4)
    z = pic.zoom(None, (AX[0], NEAR + 2, 0), 20, (70.8, 18.5), 16, sc=sc, view=(90, 0))
    x0, y0 = z.w((AX[0], NEAR + 4, 0))
    y1 = z.w((AX[0], NEAR + 21, 0))[1]
    pic.add(f'<path d="M{x0:.2f},{y0:.2f}V{y1:.2f}" stroke="#77818c" stroke-width="0.7" stroke-dasharray="1.8 1"/>')
    pic.pointer(z, 48, 7, "fold", (AX[0], NEAR + 14, 0))
    return pic


FIT = dict(crop=((7, 57, 28), 104))       # the three tall pictures of steps 5 to 7: one place, one size


def step5():
    sc, b = base(0)
    o = arms(sc, "1", 0, long_=None, short=None, pen=None, rubber=None, handle=None)
    p, q1 = pose()[:2]
    sc.put("handle", at=(q1[0], q1[1] + 5, WT + 33), tilt=[("x", -48)])       # held at a slant, so that the thin peg is seen below the collar
    pic = C.Picture("step-5", "Step 5: the thin peg of the handle goes down into the small round hole of the big gear. The pen stand stands on the paper. Its side for the marker faces away from the board.",
                    size=S3, page=4, kind="build", step=5, state=["board", "gear45", "gear30", "pin", "handle", "stand"], new=[("stand", 1), ("handle", 1)], chips_at="right", shows_answer=False, hides="the start: the paper is empty")
    fr = pic.scene(sc, VIEW, **FIT)
    pic.arrow(fr, (*q1, WT + 21), (*q1, WT), "gear45.small round hole")
    pic.pointer(fr, 38.5, 18.2, "marker's side", o["stand"].pt((I["ax"] - 2, -7, I["ch"])))
    return pic


def step6():
    sc, b = base(0)
    o = arms(sc, "1", 0, short=None, pen=None, rubber=None, long_=54)
    p, q1 = pose()[:2]
    pic = C.Picture("step-6", "Step 6: the long arm, numbers up, comes down over the handle and over the pen stand.",
                    size=S3, page=4, kind="build", step=6, state=["board", "gear45", "gear30", "pin", "handle", "stand", "long_arm"], new=[("long_arm", 1)], chips_at="right", shows_answer=False, hides="the start: the paper is empty")
    fr = pic.scene(sc, VIEW, **FIT)
    k = o["long_arm"].pt((K.PEN + I["kx"], 0, 0))
    pic.arrow(fr, (k[0], k[1], I["az"] + 50), (k[0], k[1], I["az"] + 11), "stand.key")
    pic.arrow(fr, (*q1, I["az"] + 51), (*q1, WT + 35), "handle.top")
    return pic


def step7():
    sc, b = base(0)
    o = arms(sc, "1", 0, short=54, pen=None, rubber=None)
    o["short_arm"].tilt = [("x", -34)]                          # its far edge up: both pegs are seen below it
    p, q1, q2, j, t1, t2 = pose()
    pic = C.Picture("step-7", "Step 7: the short arm comes down. Its long foot goes to the small round hole of the small gear, its thick peg to hole 1 of the long arm.",
                    size=S3, page=4, kind="build", step=7, state=ALL, new=[("short_arm", 1)], shows_answer=False, hides="the start: the paper is empty")
    fr = pic.scene(sc, VIEW, **FIT)
    pic.arrow(fr, (*q2, WT + 37), (*q2, WT), "gear30.small round hole")
    pic.arrow(fr, (*j, I["az"] + 26), (*j, I["az"] + 4), "long_arm.hole 1")
    return pic


# ---------------------------------------------------------------- page 5: try
def step8():
    sc, b = base(0)
    o = arms(sc, "1", 0, rubber=None)
    p = pose()[0]
    pic = C.Picture("step-8", "Step 8: the marker stands upright in the groove of the pen stand. Its cap is on the other end, at the top. The close-up shows the tip just on the paper.",
                    size=(88.5, 31), page=5, kind="try", step=8, state=ALL, omitted=["board", "gear45", "gear30", "pin", "handle", "short_arm"], shows_answer=False, hides="the start: the paper is empty")
    fr = pic.scene(sc, (30, 60), crop=((p[0] + 26, p[1] + 14, 69), 158))
    x, y = fr.w((*p, 118))
    pic.pointer(fr, x - 18, 8, "cap", fr.w((*p, 118)))
    pic.arrow(fr, (x + 9, y - 1), (x + 9, y + 13), "marker (down, along it)", w=1.4, hs=4.0)
    pic.zoom(fr, (*p, 7), 14, (71.5, 15.5), 14.2, view=(22, 196))
    return pic


def step9():
    sc, b = base(0)
    o = arms(sc, "1", 0)
    p = pose()[0]
    pic = C.Picture("step-9", "Step 9: the rubber band is wound tightly round the marker and the pen stand, in the groove. One hand holds the marker at the top, a grown-up's hand winds the band.",
                    size=(88.5, 31), page=5, kind="try", step=9, state=ALL, omitted=["board", "gear45", "gear30", "pin", "handle", "short_arm"], shows_answer=False, hides="the start: the paper is empty")
    fr = pic.scene(sc, (30, 60), crop=((p[0], p[1], 58), 84))
    x, y = fr.w((*p, 92))
    pic.add(C.hand(x, y, 1.0, 20, "pinch"))
    s = o["stand"]
    gx, gy = fr.w(s.pt((I["ax"] + 9, 3, I["bz"] + 4)))
    pic.add(C.hand(gx + 3.5, gy - 0.5, 1.0, -8, "pinch", cuff=C.GROWN))
    pic.turn(fr, (*p, I["bz"] + 4.7), 19, -140, -45, "rubber band (round and round)", w=1.3, hs=3.8)
    pic.pointer(fr, 66, 27.2, "rubber band", s.pt((-6.5, -I["cy"] + I["bi"] - 1.0, I["bz"] + 4.6)))
    return pic


def step10():
    t = 0.12
    sc, b = base(t)
    o = arms(sc, "1", t)
    pic = C.Picture("step-10", "Step 10: a child's hand holds only the handle and turns the big gear. An arrow shows the way. The marker has left its starting dot and draws a line. An eye at the left side of the paper shows where to look from. The close-up from above shows where to stop: the big arrow points at its triangle.",
                    size=(74, 40), page=5, kind="try", step=10, state=ALL, shows_answer=False, hides="only the beginning of the first turn")
    fr = pic.scene(sc, (46, -44), crop=((38, 38, 27), 176))
    line(pic, fr, "1", 0, t, 1.0)
    dx, dy = dot(pic, fr)
    pic.pointer(fr, 7, 8, "dot", (dx, dy))
    ex, ey = fr.w((*K.place(PAR, "1", t)[0], 0))
    pic.add(f'<path d="M9.6,27.2L{ex - 0.8:.2f},{ey + 1.2:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>', C.eye(9, 29.8, 1.2), C.boxed(9.5, 36, "look"))
    x, y = fr.w(o["handle"].pt((0, 0, 28)))
    pic.add(C.hand(x, y + 1, 1.0, -25, "pinch"))
    pic.turn(fr, (*AX, WT + 8), 54, 60, 150, "gear45 (turns this way)", w=1.4, hs=4.0)
    pic.zoom(None, (AX[0] - 4, 32, TOP), 21, (59.5, 14.0), 12.6, sc=above(small=False), view=(90, 0))
    pic.add(C.boxed(60, 30.4, "Stop here"))
    return pic


def step11():
    sc, b = base(0)
    arms(sc, "2", 0, short=46, pen=None, rubber=None)
    j = pose("2")[3]
    pic = C.Picture("step-11", "Step 11: the short arm comes down again. Its thick peg now goes to hole 2 of the long arm. A new, empty sheet of paper lies behind the board.",
                    size=(55, 38), page=5, kind="try", step=11, state=ALL, shows_answer=False, hides="hole 2 at its start: the paper is empty")
    fr = pic.scene(sc, VIEW, crop=((6, 62, 30), 82))
    pic.arrow(fr, (*j, I["az"] + 42), (*j, I["az"] + 4), "long_arm.hole 2", bend=4, short=1.3)
    a, c = fr.w((j[0], j[1], I["az"] + 4))
    pic.add(C.leader(10, c + 13, a - 1.6, c + 1.2, dot=False), C.boxed(10, c + 13, "hole 2"))
    return pic


def guess(letter, n):
    names = {1: "once", 2: "twice", 3: "three times"}
    sc = C.Scene(P)
    sc.put("gear45", at=(0, 0, 0), rz=90)
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: the big gear from above. An arrow runs round it {names[n]}, from the triangle back to the triangle.",
                    size=(57, 17), page=5, kind="guess", state=["gear45"], shows_answer=False, hides="three guesses, drawn alike")
    r, cx, cy = 3.0, 19.0, 9.1
    pic.scene(sc, (90, 0), region=(-47, -47, 47, 47), box=(cx - r, cy - r, 2 * r, 2 * r), lw=0.25)
    pts = [(cx + (3.9 + 1.3 * u) * math.cos(math.radians(90 + 360 * u)), cy - (3.9 + 1.3 * u) * math.sin(math.radians(90 + 360 * u))) for u in (i / 90 for i in range(90 * n - 2))]
    pic.add(C.poly_arrow(pts, w=0.9, hs=2.6), C.text(37, 12.4, str(n), 10), C.text(49, 12.2, "turn?" if n == 1 else "turns?", 4.4))
    return pic


# ---------------------------------------------------------------- page 6
def curve(k, ox, oy, s, turns=2.0):
    pts = [K.place(PAR, k, turns * i / 480)[0] for i in range(481)]
    return [(ox + x * s, oy - y * s) for x, y in pts]


def answer():
    pic = C.Picture("answer", "The two whole drawings, side by side and to the same scale. With hole 1 the drawing is about 17 cm wide and 11 cm high, with hole 2 about 18 cm wide and 7 cm high. "
                    "In both, a round dot marks the start, where the line closes after 2 turns, and a square marks the pen after 1 turn, far away.",
                    size=(114, 31), page=6, kind="science", state=[], shows_answer=True)
    s = 0.222
    round_ = lambda x, y: f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.7" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.5"/>'
    square = lambda x, y: f'<rect x="{x - 1.6:.2f}" y="{y - 1.6:.2f}" width="3.2" height="3.2" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.5"/>'
    for k, ox, oy, lab in (("1", 40, 41.7, "hole 1"), ("2", 91, 42.2, "hole 2")):
        q = curve(k, ox, oy, s)
        pic.add('<path d="M' + "L".join(f"{x:.2f},{y:.2f}" for x, y in q) + f'Z" fill="none" stroke="{PEN}" stroke-width="0.9" stroke-linejoin="round"/>')
        pic.add(square(*q[240]), round_(*q[0]), C.text(12 if k == "1" else 66, 6.6, lab, 4.4))
    pic.add(round_(65, 23.2), C.text(68, 24.6, "start, and after 2 turns", anchor="start"), square(65, 27.6), C.text(68, 29.0, "after 1 turn", anchor="start"))
    return pic


def science():
    pic = C.Picture("science", "The two gears from above, three times. At the start both arrows point up. After 1 turn of the big gear its arrow points up again, but the arrow of the small gear points down: it has made one and a half turns. "
                    "After 2 turns of the big gear and 3 of the small gear both arrows point up again.", size=(103, 31.5), page=6, kind="science", state=["gear45", "gear30", "pin"], shows_answer=True)
    for i, (t, big, small) in enumerate(((0, "start", ""), (1, "big: 1 turn", "small: 1½ turns"), (2, "big: 2 turns", "small: 3 turns"))):
        sc = C.Scene(P)
        gears(sc, t)
        x = 0.8 + 34 * i
        pic.scene(sc, (90, 0), region=(-78, -56, 62, 72), box=(x, 0.8, 33.5, 21), lw=0.3)
        if i:
            pic.add(C.text(x + 16.5, 25.4, big), C.text(x + 16.5, 30.0, small))
        else:
            pic.add(C.text(x + 16.5, 27.6, "start"))
    for x in (34.0, 68.0):
        pic.add(C.arrow(x - 2.6, 8, x + 3.4, 8, w=1.2, hs=3.4))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-table": adult_table, "adult-pinch": adult_pinch, "adult-tail": adult_tail,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "step-9": step9, "step-10": step10, "step-11": step11,
        "guess-a": lambda: guess("a", 1), "guess-b": lambda: guess("b", 2), "guess-c": lambda: guess("c", 3), "answer": answer, "science": science}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
    man.write()
