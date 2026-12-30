#!/usr/bin/env python3
"""The pictures of the card MA+3 "Soap Film Shortcuts", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MA+3/illustrations/make_figs.py [name ...]
World frame of the CAD: x to the right, the child at -y, z up, middle of the board 0. Every assembled board is the CAD's own pose: the
frame sits at frame_z(). The soap films' roads are the CAD's film_road(); they are drawn on page 6 only (and as one of the three
guesses, all drawn alike). Before that a "?" covers the window of a dipped board.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (40, 2)                            # the one viewpoint of the steps
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MA+3")
M = P.cad("experiments/MA+3/cad/ma_plus_3.py")
N = P.num("nums", lambda: dict(fz=M.frame_z(), bt=M.BASE_T, ft=M.FRAME_T, gap=M.GAP, tip=M.TIP_Z, pins={k: [tuple(map(float, q)) for q in v] for k, v in M.PINS.items()},
                               road={k: [tuple(tuple(map(float, e)) for e in s) for s in M.film_road(k)] for k in M.PINS},
                               turned=[tuple(tuple(map(float, e)) for e in s) for s in M.film_road("square", True)], half=M.SIDE / 2 + M.RIM_R + M.EAR_L, eary=dict(M.EAR_Y)))
FZ, BT, FT, PINS, ROAD = N["fz"], N["bt"], N["ft"], N["pins"], N["road"]
KINDS = ("triangle", "square")
BASE = {"triangle": C.LEAF, "square": C.PLUM}
FRAME = {"triangle": C.SUN, "square": C.CORAL}
P.add("base_triangle", lambda: M.base("triangle"), BASE["triangle"], label="triangle base")
P.add("base_square", lambda: M.base("square"), BASE["square"], label="square base")
P.add("frame_triangle", lambda: M.frame("triangle"), FRAME["triangle"], label="triangle frame")
P.add("frame_square", lambda: M.frame("square"), FRAME["square"], label="square frame")
P.features("experiments/MA+3/cad/features.json")

# ---------------------------------------------------------------- household things (to scale)
TOWEL, TAPE, PAPERW, TABLE, FILM = "#e4dcf0", "#fbf3d5", "#ffffff", "#ead9bd", "#dff1fb"
BOWL_D, BOWL_H, BOWL_B = 300.0, 95.0, 220.0           # a washing-up bowl with a flat bottom 22 cm across


def _level():
    """how deep 2.2 litres stand in this bowl"""
    v, z, r = 0.0, 3.0, lambda z: BOWL_B / 2 + (BOWL_D - BOWL_B) / 2 * z / BOWL_H - 3
    while v < 2.2e6:
        v += math.pi * r(z) ** 2 * 0.05
        z += 0.05
    return z


LEVEL = _level()
P.add("bowl", lambda: C.cup(BOWL_D, BOWL_H, 3, d_bottom=BOWL_B), C.GLASS, id=None)
P.add("towel", lambda: C.block(420, 340, 4), TOWEL, id=None)
P.add("towel_s", lambda: C.block(230, 150, 4), TOWEL, id=None)
P.add("towel_b", lambda: C.block(300, 300, 4), TOWEL, id=None)
P.add("towel_t", lambda: C.block(118, 116, 4), "#cfe3d8", id=None)
P.add("table", lambda: C.block(1500, 1100, 8), TABLE, id=None)
P.add("sheet", lambda: C.block(148, 105, 0.3), PAPERW, id=None)


def _pane(kind):
    from build123d import Pos, extrude
    s = extrude(M.outline(kind, M.RIM_R - 0.5), 0.12)
    for x, y in M.PINS[kind]:
        s -= Pos(x, y, -1) * C.cylinder(5.4, 3)
    return s


def _tapes(kind):
    """the tape that holds the folded film, one strip on every bar of the frame"""
    from build123d import Pos, Rot
    out, p = None, M.PINS[kind]
    for (x0, y0), (x1, y1) in zip(p, p[1:] + p[:1]):
        L = math.dist((x0, y0), (x1, y1))
        nx, ny = (y1 - y0) / L, -(x1 - x0) / L                    # outwards: the pins run anticlockwise
        t = Pos((x0 + x1) / 2 + nx * 0.4, (y0 + y1) / 2 + ny * 0.4, M.FRAME_T) * Rot(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))) * C.block(36, 8.4, 0.3)
        out = t if out is None else out + t
    return out


for _k in KINDS:
    P.add("pane_" + _k, (lambda: _pane("triangle")) if _k == "triangle" else (lambda: _pane("square")), FILM, id=None, label="clear top")
    P.add("tapes_" + _k, (lambda: _tapes("triangle")) if _k == "triangle" else (lambda: _tapes("square")), TAPE, id=None, label="tape")


def posed(at, tilt, xyz):
    it = C.Item(P, "base_square", at=at, tilt=tilt)
    return it.pt(xyz)


def board(sc, kind, at=(0, 0, 0), tilt=(), film=True, lift=0.0, base=True, see=False):
    """one board as the CAD poses it; lift: the frame held that much higher"""
    o = {}
    if base:
        o["base"] = sc.put("base_" + kind, at=at, tilt=list(tilt))
    f = lambda z: posed(at, list(tilt), (0, 0, z + lift))
    o["frame"] = sc.put("frame_" + kind, at=f(FZ), tilt=list(tilt), see=see)
    if film:
        sc.put("pane_" + kind, at=f(FZ - 0.14), tilt=list(tilt), see=True)
        sc.put("tapes_" + kind, at=f(FZ), tilt=list(tilt))
    return o


def bowl(sc, towel="towel", at=(0, 0)):
    if towel:
        sc.put(towel, at=(at[0], at[1], -4))
        sc.put("table", at=(at[0], at[1], -12.2))
    b = sc.put("bowl", at=(at[0], at[1], 0), see=True)
    sc.water(lambda: C.cup_water(BOWL_D, BOWL_H, LEVEL, 3, d_bottom=BOWL_B), name="mix").at = C.np.array([at[0], at[1], 0.0])
    return b


# ---------------------------------------------------------------- 2D helpers
def grip(x, y, side, s=1.0, ang=0.0, cuff=C.CHILD):
    """a hand that holds an ear: (x, y) is the outer edge of the ear, the thumb lies on top of it, the fingers are below.
    side 1: the hand comes from the right, -1: from the left; ang: the arm sinks by that many degrees"""
    skin = C.SKIN if cuff == C.GROWN else C.SKIN_CHILD
    st = f'stroke="{C.INK}" stroke-width="{0.42 / s:.2f}" stroke-linejoin="round" stroke-linecap="round"'
    a = math.radians(ang)                                          # the thumb's middle lies on the ear's middle line, the fingers start at its edge
    x, y = x + side * 0.9 * s, y + s * (1.9 * math.cos(a) + 2.6 * math.sin(a))
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({side * s:.3f},{s:.3f}) rotate({ang})">'
    o += f'<rect x="13.2" y="-3.9" width="5.4" height="8.6" rx="1.2" fill="{cuff}" {st}/>'
    o += f'<path d="M14,-3.1Q9,-4.2 5,-3.3Q0.6,-2.6 0.2,0.8Q-0.6,1.2 -0.8,2.4Q-0.8,3.9 0.8,4.1Q2,5.3 4.6,5Q9,4.9 14,3.7Z" fill="{skin}" {st}/>'
    o += f'<path d="M0.4,1.3Q2.4,1 3.6,1.6M0.8,4Q2.4,3.4 3.8,3.6" fill="none" {st}/>'
    o += f'<path d="M7.6,-0.3Q3.4,0.2 -2.2,-0.3Q-5.2,-0.8 -5.1,-2.1Q-5,-3.4 -2.2,-3.3Q3.4,-3.1 7.8,-3.7" fill="{skin}" {st}/>'
    o += f'<path d="M-4.8,-1.7Q-3.8,-1.2 -3.1,-1.7Q-2.8,-2.4 -3.5,-3" fill="none" {st}/></g>'
    return o


def fingers(x, y, s=1.0, cuff=C.CHILD, side=1, turn=0.0):
    """two flat fingers that press down on (x, y); the arm goes off up and outwards; turn: that many degrees flatter"""
    skin = C.SKIN if cuff == C.GROWN else C.SKIN_CHILD
    line = lambda a, b, w, c: f'<path d="M{a[0]},{a[1]}L{b[0]},{b[1]}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>'
    lw = 0.42 / s
    segs = [((-0.2, -1.4), (3.6, -7.2), 2.5), ((2.6, -1.0), (6.0, -7.2), 2.5), ((6.4, -9.2), (9.2, -12.4), 6.8), ((3.4, -9.6), (1.0, -7.2), 2.2)]
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({side * s:.3f},{s:.3f}) rotate({turn})">'
    o += "".join(line(a, b, w + 2 * lw, C.INK) for a, b, w in segs) + "".join(line(a, b, w, skin) for a, b, w in segs)
    o += f'<path d="M2.2,-3.2L4.5,-6.8" stroke="{C.INK}" stroke-width="{lw:.2f}" stroke-linecap="round"/>'
    return o + f'<g transform="translate(9.6,-12.8) rotate(-49)"><rect x="1.6" y="-4.4" width="5" height="8.8" rx="1.2" fill="{cuff}" stroke="{C.INK}" stroke-width="{lw:.2f}"/></g></g>'


def pencil(x, y, L=26.0, ang=52.0, col=C.SKY, w=2.2):
    """a pencil with its point at (x, y); it leans off along `ang` (deg, 90 = up)"""
    st = f'stroke="{C.INK}" stroke-width="0.38" stroke-linejoin="round"'
    h = w / 2
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang:.1f})"><path d="M0,0L4.2,{-h}V{h}Z" fill="#e9c79a" {st}/><path d="M0,0L1.4,{-h / 3:.2f}V{h / 3:.2f}Z" fill="{C.INK}"/>'
            f'<rect x="4.2" y="{-h}" width="{L - 4.2:.2f}" height="{w}" fill="{col}" {st}/><rect x="{L - 2.4:.2f}" y="{-h}" width="2.4" height="{w}" fill="{C.GREY}" {st}/></g>')


def pencil_hand(x, y, s=1.0, L=27.0, ang=52.0, cuff=C.CHILD, col=C.SKY, arm=18):
    a = math.radians(ang)
    k = 9.5 * s
    return pencil(x, y, L * s, ang, col, 2.2 * s) + C.hand(x + k * math.cos(a), y - k * math.sin(a), 0.95 * s, arm, "pinch", cuff=cuff)


def line2(pts, col, w, halo=C.INK, extra=0.9, dash=""):
    d = "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return ((f'<path d="{d}" fill="none" stroke="{halo}" stroke-width="{w + extra:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' if halo else "")
            + f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"{da}/>')


def net(segs, col, w, halo=C.INK, extra=0.9):
    """several pieces that meet, drawn as one line: first every rim, then every fill"""
    d = "".join(f"M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" for a, b in segs)
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.2f}" stroke-linecap="round"/>' for c, v in ((halo, w + extra), (col, w)) if c)


def updown(x, y0, y1, w=0.6, hs=1.8):
    """a height: an upright line with two heads"""
    m = (y0 + y1) / 2
    return C.arrow(x, m, x, y0, w=w, hs=hs) + C.arrow(x, m, x, y1, w=w, hs=hs) + f'<path d="M{x:.2f},{m - 1:.2f}V{m + 1:.2f}" stroke="{C.INK}" stroke-width="{w}"/>'


def drip(x, y, s=1.0):
    return f'<path d="M{x:.2f},{y - 2.2 * s:.2f}Q{x + 1.5 * s:.2f},{y:.2f} {x:.2f},{y + 0.9 * s:.2f}Q{x - 1.5 * s:.2f},{y:.2f} {x:.2f},{y - 2.2 * s:.2f}Z" fill="{C.WATER_TOP}" stroke="{C.WATER_LINE}" stroke-width="0.4"/>'


def dots(x, y, k, kind, r=1.05):
    """the dots of a frame's holes on paper; (x, y) the middle, k = picture mm for one real mm"""
    return "".join(f'<circle cx="{x + a * k:.2f}" cy="{y - b * k:.2f}" r="{r}" fill="{C.INK}"/>' for a, b in PINS[kind])


def paper(x, y, w, h):
    return f'<rect x="{x + 0.8:.2f}" y="{y + 0.9:.2f}" width="{w}" height="{h}" rx="0.5" fill="#cfd5dc"/><rect x="{x:.2f}" y="{y:.2f}" width="{w}" height="{h}" rx="0.5" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'


def shine(fr, kind, put, k=1.0):
    """two short bright strokes on the clear top; put: own point -> world point"""
    out = ""
    for a, b in (((-13, -4), (-3, 8)), ((-8, -7), (-3, -1))):
        p, q = fr.w(put((*a, FZ))), fr.w(put((*b, FZ)))
        out += f'<path d="M{p[0]:.2f},{p[1]:.2f}L{q[0]:.2f},{q[1]:.2f}" stroke="#ffffff" stroke-width="{0.9 * k}" stroke-linecap="round"/>'
    return out


def ears(it, kind):
    y = N["eary"][kind]
    return it.pt((-N["half"], y, BT)), it.pt((N["half"], y, BT))


def both(*k):
    return [p + q for q in k for p in ("base_", "frame_")]


ALL = both("triangle", "square")
S = (88.5, 39.5)                            # a step picture, two to a row
S4 = (88.5, 37.0)                           # the same on page 4, where the help box needs the height


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    bowl(sc, "towel_b", at=(76, 30))
    a = board(sc, "square", at=(76, -14, LEVEL + 32))
    sc.put("towel_t", at=(-138, -10, -4))
    b = board(sc, "triangle", at=(-138, -10, 0))
    pic = C.Picture("hero", "A child's two hands hold the square board by its two ears, flat above a bowl of soapy water. Water drips from it. A question mark covers its clear top. "
                    "The triangle board stands on a towel beside the bowl.", size=(182, 70), page=1, kind="cover", state=ALL, shows_answer=False, hides="a question mark covers the window of the dipped board; the other board is dry")
    fr = pic.scene(sc, (31, 0), crop=((8, 0, 38), 206))
    l, r = (fr.w(q) for q in ears(a["base"], "square"))
    pic.add(shine(fr, "triangle", b["base"].pt, 0.8))
    pic.add(grip(*l, -1, 1.45, 12), grip(*r, 1, 1.45, 12))
    for x, z in ((-32, -10), (-10, -26), (14, -14), (30, -30)):
        pic.add(drip(*fr.w(a["base"].pt((x, -36, z))), 1.0))
    x, y = fr.w(a["base"].pt((0, 0, FZ)))
    pic.add(C.boxed(x, y, "?", size=7))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("base_triangle", at=(-58, 44, 0))
    b = sc.put("frame_triangle", at=(-58, -46, 0))
    c = sc.put("base_square", at=(58, 44, 0))
    d = sc.put("frame_square", at=(58, -46, 0))
    pic = C.Picture("parts", "The four printed parts: a green triangle base with three pins, a yellow triangle frame with three holes, a purple square base with four pins and a red square frame with four holes.",
                    size=(98, 84), page=1, kind="bom", state=ALL, shows_answer=False, hides="nothing: only parts")
    fr = pic.scene(sc, (52, 0), room=(8, 1, 9, 1))
    pic.pointer(fr, 20, 6, "triangle base ×1", a.pt((-9, 4, BT)))
    pic.pointer(fr, 73.5, 6, "square base ×1", c.pt((0, 28, BT)))
    pic.pointer(fr, 25, 78, "triangle frame ×1", b.pt((8, -17.6, FT)))
    pic.pointer(fr, 73.5, 78, "square frame ×1", d.pt((8, -30, FT)))
    pic.pointer(fr, 49, 20, "pin", fr.w(c.pt((-30, 30, 18))))
    pic.pointer(fr, 50, 43, "ear", c.pt((-43, 0, BT)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    a = board(sc, "triangle", at=(-72, 0, 0), film=False, lift=30)
    b = board(sc, "triangle", at=(72, 0, 0), film=False)
    pic = C.Picture("adult-fit", "Left: the bare triangle frame above the pins of its base, with an arrow down. Right: the frame sits near the top of the pins; the pin tips stand out above it.", size=(82, 32), page=2, kind="inset", state=both("triangle"), shows_answer=False, hides="no films")
    fr = pic.scene(sc, (30, -14), room=(1, 1, 1, 1))
    p = a["frame"].pt((0, -17.8, 0))
    pic.arrow(fr, p, a["base"].pt((0, -17.8, BT)), "base_triangle (frame goes down over the pins)", tip=fr.w((p[0], p[1], BT + 6)))
    x, y = fr.w((0, 0, 14))
    pic.add(C.text(x, y + 2, "=", 8))
    return pic


def adult_dots():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -8.4))
    sc.put("sheet", at=(0, 0, -0.3))
    f = sc.put("frame_square", at=(-8, 0, 0))
    pic = C.Picture("adult-dots", "The bare square frame lies on a sheet of paper. A pencil stands in one of its holes and draws a dot.", size=(82, 34), page=2, kind="inset", state=["frame_square"], shows_answer=False, hides="only the holes")
    fr = pic.scene(sc, (52, -14), crop=((14, 7, 0), 97))
    x, y = fr.w(f.pt((30, 30, 0)))
    pic.add(pencil_hand(x, y + 0.3, 1.0, 27, 38, cuff=C.GROWN))
    return pic


def adult_film():
    """the clear top in the making: film flat, frame in the middle, two sides folded and taped"""
    w, h = 82, 46
    pic = C.Picture("adult-film", "Left: the square frame lies in the middle of a larger piece of cling film; arrows show the four sides folding up over the frame. Right: the finished frame, taped on all four bars.", size=(w, h), page=2, kind="inset", state=["frame_square"], shows_answer=False, hides="no films")
    P.add("cling", lambda: C.block(110, 110, 0.15), FILM, id=None, label="cling film")
    sc = C.Scene(P)
    f = sc.put("frame_square", at=(-66, 0, 0.2))
    sc.put("cling", at=(-66, 0, 0))
    f2 = sc.put("frame_square", at=(56, 0, 0.2))
    sc.put("pane_square", at=(56, 0, 0.02), see=True)
    sc.put("tapes_square", at=(56, 0, 0.2))
    fr = pic.scene(sc, (90, 0), room=(1, 2, 1, 1))
    for a, b in (((-53, 0), (-32, 0)), ((53, 0), (32, 0)), ((0, 53), (0, 32)), ((0, -53), (0, -32))):
        u, v = fr.w(f.pt((*a, 4))), fr.w(f.pt((*b, 4)))
        pic.arrow(fr, u, f.pt((*b, FT)), "frame_square bar (film folds over it)", tip=v)
    u, v = fr.w(f.pt((-14, -10, 0))), fr.w(f2.pt((0, 0, 0)))
    pic.pointer(fr, 54, 5, "cling film", f.pt((46, 44, 0)))
    x = (fr.w((-11, 0, 0))[0] + fr.w((20, 0, 0))[0]) / 2
    pic.add(C.text(x, v[1] + 2.6, "=", 8))
    q = f2.pt((6, -30.4, FT + 0.3))
    pic.pointer(fr, fr.w((56, 0, 0))[0], h - 5, "tape", q)
    return pic


def adult_table():
    sc = C.Scene(P)
    bowl(sc)
    pic = C.Picture("adult-table", "The bowl of soapy water stands on a towel in the middle of the table. The water is at least 4 cm deep.", size=(82, 31), page=2, kind="inset", state=[], shows_answer=False, hides="no boards")
    fr = pic.scene(sc, (12, 0), box=(0, 0, 82, 31), region=(-245, -62, 245, 125))
    y0, y1 = fr.w((0, -107, 3)), fr.w((0, -128, LEVEL))
    m = (y0[1] + y1[1]) / 2
    pic.add(updown(y0[0], y0[1], y1[1]), C.label(y0[0] + 2.4, m + 1.4, "at least 4 cm", anchor="start"))
    return pic


def adult_foot():
    sc = C.Scene(P)
    b = sc.put("base_square")
    pic = C.Picture("adult-foot", "The square base with its four pins. A round close-up shows the foot of one pin, where it joins the base.", size=(82, 42), page=3, kind="inset", state=["base_square"], shows_answer=False, hides="only the base")
    fr = pic.scene(sc, (34, -14), box=(2, 3, 48, 36))
    z = pic.zoom(fr, b.pt((30, -30, 4.5)), 8.5, (65, 21), 15)
    x, y = z.w(b.pt((30 + 1.2, -34.2, BT + 0.8)))
    pic.add(C.leader(65, 32.3, x, y), C.boxed(65, 32.3, "foot"))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def press(name, kind, step, page, new):
    """left: the frame over the pins; right: pressed on"""
    n = {"triangle": "three", "square": "four"}[kind]
    X = 76
    sc = C.Scene(P)
    a = board(sc, kind, at=(-X, 0, 0), lift=30)
    b = board(sc, kind, at=(X, 0, 0))
    pic = C.Picture(name, f"Step {step}. Left: the {kind} frame, tape side up, above the {n} pins of the {kind} base. Right: a child's flat fingers press the frame down beside a pin; it sits near the top of the pins.",
                    size=S4 if page == 4 else (80, 38), page=page, kind="build", step=step, state=both(kind), new=[("base_" + kind, 1), ("frame_" + kind, 1)], shows_answer=False, hides="a dry board, no films")
    fr = pic.scene(sc, VIEW, room=(1.5, 6 if kind == "square" else 1.5, 1, 0.5))
    pic.add(shine(fr, kind, a["frame"].pt if False else (lambda q: (q[0] - X, q[1], q[2] + 30)), 0.8), shine(fr, kind, b["base"].pt, 0.8))
    px, py = PINS[kind][0]
    p, t = a["frame"].pt((px + 14, py - 6, 0)), a["base"].pt((px + 14, py - 6, BT))
    pic.arrow(fr, p, t, "base (the frame goes straight down over the pins)", tip=fr.w((t[0], t[1], BT + 3)))
    x, y = fr.w((-4, -30 if kind == "square" else -8, 0))
    pic.add(C.text(x, y + 2, "=", 8))
    fx, fy = {"triangle": (15.0, 8.0), "square": (32.0, -8.0)}[kind]      # on the side bars, clear of every hole and pin tip
    for sd in (1, -1):
        q = fr.w(b["frame"].pt((sd * fx, fy, FT)))
        pic.add(fingers(q[0], q[1], 0.95, side=sd, turn=32))
    return pic


TILT = 13.0
DIP = (40, 13)                             # the dip is seen a little more from the right: so the frame does not hide the right ear


def dip(name, kind, step, page):
    """the board slides in on a slant; close-up: it lies flat on the bottom"""
    sc = C.Scene(P)
    bowl(sc)
    s = math.sin(math.radians(TILT))
    at = (4.3, 0.37, LEVEL - 1 + N["half"] * s)                    # the right ear leads and just enters the water
    o = board(sc, kind, at=at, tilt=[("y", TILT)])
    pic = C.Picture(name, f"Step {step}: a child's two hands hold the {kind} board by its ears and slide it into the soapy water on a slant, one ear first. The round close-up shows it a moment later: flat on the bottom of the bowl, under water.",
                    size=S4 if page == 4 else S, page=page, kind="try", step=step, state=both(kind), new=[], no_new_parts_reason="the board is complete", shows_answer=False, hides="the board goes in; no films yet")
    fr = pic.scene(sc, DIP, crop=((-20, 0, LEVEL + 18), 124))
    l, r = (fr.w(q) for q in ears(o["base"], kind))
    pic.add(grip(*l, -1, 1.05, 16), grip(r[0] + 0.6, r[1], 1, 1.05, -4))
    y = PINS[kind][0][1] - (26 if kind == "triangle" else 19)
    pic.arrow(fr, o["base"].pt((-18, y, 0)), o["base"].pt((30, y, 0)), "water (the board slides in on a slant)")
    z = C.Scene(P)
    bowl(z, None)
    board(z, kind, at=(0, 0, 3.1))
    rr = 13.5
    c = (rr + 2.2, rr + 2.2)
    pic.zoom(None, (0, 0, 16), 60, c, rr, sc=z, view=DIP, ring=False, lw=0.38)
    pic.add(C.boxed(c[0], c[1] + rr + 1.0, "then flat"))
    return pic


def lift(name, kind, step, page):
    sc = C.Scene(P)
    bowl(sc)
    o = board(sc, kind, at=(-2, 0, LEVEL + 34))
    pic = C.Picture(name, f"Step {step}: a child's two hands lift the {kind} board straight up out of the water. It stays flat. Water drips off. A question mark covers its clear top.",
                    size=S4 if page == 4 else S, page=page, kind="try", step=step, state=both(kind), new=[], no_new_parts_reason="the board is complete", shows_answer=False, hides="a question mark covers the window")
    fr = pic.scene(sc, VIEW, crop=((-2, 0, LEVEL + 38), 112))
    l, r = (fr.w(q) for q in ears(o["base"], kind))
    pic.add(grip(*l, -1, 1.2, 12), grip(*r, 1, 1.2, 12))
    y0 = PINS[kind][0][1] - 6
    for x, z in ((-28, -8), (-8, -17), (14, -9), (27, -20)):
        pic.add(drip(*fr.w(o["base"].pt((x, y0, z))), 0.9))
    x, y = fr.w(o["base"].pt((0, 0, FZ)))
    pic.add(C.boxed(x, y, "?", size=5 if kind == "triangle" else 6.5))
    q = o["base"].pt((-66, 24, 6))
    a, b = fr.w(q), fr.w((q[0], q[1], q[2] + (26 if page == 4 else 36)))
    pic.arrow(fr, a, b, "board (straight up)", tip=b)
    pic.add(C.boxed(S[0] - 16, 6.4, "1 2 3 4 5"))
    return pic


def look(name, kind, step, page):
    """left: where the eye is, to scale; right: the child's sheet with its dots"""
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -12.2))
    sc.put("towel_s", at=(0, 0, -4))
    board(sc, kind)
    n = {"triangle": "three dots", "square": "four dots, drawn three times"}[kind]
    pic = C.Picture(name, f"Step {step}. Left: an eye looks straight down on the {kind} board from about 30 cm above; the board stands on the towel. Right: a child's hand with a pencil over a sheet with {n}.",
                    size=S4 if page == 4 else S, page=page, kind="try", step=step, state=both(kind), new=[], no_new_parts_reason="the board is complete", shows_answer=False, hides="a question mark stands between the dots; no roads")
    W, H = S4 if page == 4 else S
    k = H / 396
    fr = pic.scene(sc, (16, -14), box=(0, 0, W, H), region=(-15.5 / k, -34, (W - 15.5) / k, 362), lw=0.26)
    x, y = fr.w((0, 0, FZ))
    top = fr.w((0, 0, FZ + 300))[1]
    pic.add(C.eye(x, top - 1.5, 1.05), f'<path d="M{x:.2f},{top + 2.2:.2f}V{y - 6:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.6 1.2"/>')
    pic.arrow(fr, (x, y - 9), (0, 0, FZ), "clear top (look straight down)", tip=(x, y - 1.2))
    pic.add(C.label(x, (top + y) / 2 - 2, "about 30 cm"))
    return pic


def step4():
    pic = look("step-4", "triangle", 4, 4)
    pic.add(paper(33.5, 1.6, 40, 31.6), dots(50, 20.6, 0.4, "triangle"))
    pic.add(C.text(50, 23, "?", 7), pencil_hand(50 + 30 * 0.4 + 0.4, 20.6 + 17.32 * 0.4 - 0.4, 1.0, 26, 50))
    return pic


def step8():
    pic = look("step-8", "square", 8, 5)
    pic.add(paper(33, 3.6, 50, 29))
    k = 0.155
    for i in range(3):
        cx = 41.5 + 16.4 * i
        pic.add(dots(cx, 12.6, k, "square", 0.95), C.text(cx, 14.2, "?", 4.4))
    pic.add(pencil_hand(41.5 + 30 * k + 0.1, 12.6 + 30 * k + 0.5, 0.9, 24, -78, arm=-38))
    return pic


def road_view(pic, kind, segs, box, col="#ffffff", w=1.7, pad=4, see=True, frame=False):
    """the base from above with roads from pin to pin"""
    sc = C.Scene(P)
    sc.put("base_" + kind)
    if frame:
        sc.put("frame_" + kind, at=(0, 0, FZ), see=True)
    fr = pic.scene(sc, (90, 0), box=box)
    pic.add(net([(fr.w((*a, BT)), fr.w((*b, BT))) for a, b in segs], col, w))
    pic.add("".join(f'<circle cx="{fr.w((*q, 0))[0]:.2f}" cy="{fr.w((*q, 0))[1]:.2f}" r="{3 * fr.s:.2f}" fill="{BASE[kind]}" stroke="{C.INK}" stroke-width="0.5"/>' for q in PINS[kind]))
    return fr


def guess(letter):
    p = PINS["square"]
    segs = {"a": list(zip(p, p[1:] + p[:1])), "b": [(p[0], p[2]), (p[1], p[3])], "c": ROAD["square"]}[letter]
    alt = {"a": "Guess A: roads along the four sides of the square, from pin to pin.", "b": "Guess B: two straight roads that cross in the middle.", "c": "Guess C: two Ys, joined in the middle."}[letter]
    pic = C.Picture("guess-" + letter, "The square base from above. " + alt, size=(57, 24.5), page=5, kind="guess", state=["base_square"], shows_answer=False, hides="three guesses, drawn alike")
    road_view(pic, "square", segs, (2, 1.2, 53, 22.1))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Both boards from above, without their frames; white lines are the soap films. Three pins: three films meet in one fork in the middle. Four pins: two forks, joined by a short bridge.",
                    size=(112, 47), page=6, kind="science", state=["base_triangle", "base_square"], omitted=["frame_triangle", "frame_square"], shows_answer=True)
    a = road_view(pic, "triangle", ROAD["triangle"], (2, 8.4, 50, 28.5))
    b = road_view(pic, "square", ROAD["square"], (57, 8.4, 53, 28.5))
    pic.add(C.text(27, 5.8, "three pins"), C.text(83.5, 5.8, "four pins"), C.text(55.5, 41, "drawn without"), C.text(55.5, 45.4, "the frames"))
    f = [b.w((*q, BT)) for q in ROAD["square"][-1]]
    mid = b.w((0, 0, BT))
    pic.pointer(a, 27, 42, "one fork", (0, 0, BT))
    pic.add(C.leader(mid[0], 42, *f[0]), C.leader(mid[0], 42, *f[1]), C.boxed(mid[0], 42, "two forks"))
    pic.add(C.leader(mid[0], 13, *mid), C.boxed(mid[0], 12.9, "bridge"))
    return pic


def _wall(p, q):
    """one soap film, a thin upright sheet from fork to fork"""
    from build123d import Pos, Rot
    L = math.dist(p, q)
    return Pos((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, M.BASE_T) * Rot(0, 0, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))) * C.block(L, 0.5, M.GAP)


def science():
    pic = C.Picture("science", "Left: the square board without its frame. Five soap films, all equally high, stand on the base like walls and run from pin to pin; three films meet at each fork. Right: a big X pulls apart into two forks.",
                    size=(71, 43), page=6, kind="science", state=["base_square"], shows_answer=True)
    sc = C.Scene(P)
    sc.put("base_square")
    for i in range(5):
        P.add(f"film{i}", (lambda i=i: _wall(*N["road"]["square"][i])), "#e6f4fc", id=None, label="soap film")
        sc.put(f"film{i}")
    pic.scene(sc, (44, -14), box=(1.5, 0.5, 47, 36))
    pic.add(C.text(24, 40.8, "without the frame"))
    k = 0.27
    c = PINS["square"]
    for cy, segs in ((11, [(c[0], c[2]), (c[1], c[3])]), (32, ROAD["square"])):
        m = lambda q: (59 + q[0] * k, cy - q[1] * k)
        pic.add(net([(m(a), m(b)) for a, b in segs], C.WATER_LINE, 0.9, None))
        pic.add("".join(f'<circle cx="{m(q)[0]:.2f}" cy="{m(q)[1]:.2f}" r="1.1" fill="{C.PLUM}" stroke="{C.INK}" stroke-width="0.35"/>' for q in c))
    pic.add(C.arrow(59, 18.8, 59, 24.2, w=1.0, hs=3.0))
    return pic


def measure():
    """9-12: the ruler on one piece of the child's drawing, to scale"""
    pic = C.Picture("measure", "A child's drawing of the four pins with its five pieces of road, numbered 1 to 5. A ruler lies along piece 1, its zero at the dot.", size=(66, 46), page=6, kind="science", state=[], shows_answer=True)
    k = 0.58
    cx, cy = 33, 23.6
    pic.add(paper(3, 2.6, 59, 40.4))
    m = lambda q: (cx + q[0] * k, cy - q[1] * k)
    rd = ROAD["square"]
    pic.add(net([(m(a), m(b)) for a, b in rd], C.INK, 0.9, None), dots(cx, cy, k, "square", 1.2))
    a, b = m(rd[3][0]), m(rd[3][1])                             # upper left pin to the left fork
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    h, o = 6.6, ""
    for i in range(41):
        t = 2.4 if i % 10 == 0 else 1.7 if i % 5 == 0 else 1.0
        o += f'<path d="M{i * k:.2f},0v{-t}" stroke="{C.INK}" stroke-width="{0.32 if i % 10 == 0 else 0.18}"/>'
    o += "".join(C.text(j * 10 * k, -h + 3.6, str(j)) for j in range(5))
    pic.add(f'<g transform="translate({a[0]:.2f},{a[1]:.2f}) rotate({ang:.2f}) translate(0,-0.7)"><rect x="-1.8" y="{-h}" width="{40 * k + 3.6:.2f}" height="{h}" rx="0.7" fill="#fbf3d5" stroke="{C.INK}" stroke-width="0.4"/>{o}</g>')
    for n, i, dx, dy in ((1, 3, -4.6, 1.5), (2, 0, -4.6, -1.5), (3, 4, 3, 4.2), (4, 2, 4.6, 1.5), (5, 1, 4.6, -1.5)):
        (x0, y0), (x1, y1) = m(rd[i][0]), m(rd[i][1])
        pic.add(C.badge((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, str(n), r=2.7, size=3.9))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-dots": adult_dots, "adult-film": adult_film, "adult-table": adult_table, "adult-foot": adult_foot,
        "step-1": lambda: press("step-1", "triangle", 1, 4, None), "step-2": lambda: dip("step-2", "triangle", 2, 4), "step-3": lambda: lift("step-3", "triangle", 3, 4), "step-4": step4,
        "step-5": lambda: press("step-5", "square", 5, 5, None), "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
        "step-6": lambda: dip("step-6", "square", 6, 5), "step-7": lambda: lift("step-7", "square", 7, 5), "step-8": step8,
        "answer": answer, "science": science, "measure": measure}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
