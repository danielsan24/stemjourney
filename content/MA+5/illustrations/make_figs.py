#!/usr/bin/env python3
"""The pictures of the card MA+5 "The Oval-Drawing Machine", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MA+5/illustrations/make_figs.py [name ...]
World frame of the CAD: x along the long side of the paper, the child at -y, z up, paper z = 0, middle of the cross 0.
Every pose is the CAD's own: slider A at (d cos t, 0), slider B at (0, -d sin t), pencil at (PB cos t, PA sin t).
Before page 6 the second oval is drawn only as its first few centimetres; the three guesses are plain shapes, not to scale.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (50, 10)                           # the one viewpoint of the machine
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MA+5")
M = P.cad("experiments/MA+5/cad/ma_plus_5.py")
N = P.num("nums", lambda: dict(PB=M.M.PB, PA=dict(M.M.PA), floor=M.FLOOR, h=M.CROSS_H, armz=M.ARM_Z, armt=M.ARM_T, top=M.M.GUIDE_TOP, e=M.M.CROSS_HALF,
                               mark=M.MARK_DEEP, blk=M.BLOCK_H, peg=M.PEG_H, key=M.KEY, keytop=M.KEY_TOP, foot=M.FOOT_OUT, rail=M.RAIL_W))
PB, PA = N["PB"], N["PA"]
P.add("cross", lambda: M.cross(), C.SKY, marks=[N["h"] - N["mark"]], halo=C.PAPER)
P.add("slider", lambda: M.slider(), C.CORAL)
P.add("arm", lambda: M.arm(), C.SUN, marks=[N["armt"] - N["mark"]], halo=C.PAPER)
P.add("holder", lambda: M.holder(), C.LEAF, label="pencil holder")

# ---------------------------------------------------------------- household things (to scale)
SHEET = (297.0, 210.0)
GRAPHITE, PURPLE, FOLD, TAPE, TABLE = "#30343a", "#7b3fa0", "#9aa7b5", "#f1d98a", "#ead9bd"
PEN_L, PEN_D, CONE = 120.0, 7.6, 21.0


def pencil_parts(tag, col):
    P.add("body" + tag, lambda: C.turned([(0, CONE), (PEN_D / 2, CONE), (PEN_D / 2, PEN_L), (0, PEN_L)]), col, id=None, label="pencil")
    P.add("wood" + tag, lambda: C.turned([(0, 5), (0.9, 5), (PEN_D / 2, CONE), (0, CONE)]), "#e9c79a", id=None)
    P.add("lead" + tag, lambda: C.turned([(0, 0), (0.25, 0), (0.95, 5), (0, 5)]), GRAPHITE if tag == "1" else col, id=None)


pencil_parts("1", "#8a93a0")
pencil_parts("2", PURPLE)


def pencil(sc, at, which="1", tilt=()):
    return [sc.put(n + which, at=at, tilt=tilt) for n in ("wood", "lead", "body")][2]


def strip():
    """a strip of tape 4 cm long, from a thin corner of the cross (1.6 mm) down onto the paper"""
    from build123d import Plane, Polygon, extrude
    low = [(22, 1.62), (38.5, 1.62), (41, 0.06), (62, 0.06)]
    return extrude(Plane.XZ * Polygon(*low, *[(x, z + 0.3) for x, z in low[::-1]], align=None), amount=6.5, both=True)


P.add("strip", strip, TAPE, id=None, label="tape")
P.add("tape", lambda: C.block(40, 13, 0.3), TAPE, id=None, label="tape")
P.add("table", lambda: C.block(1400, 1000, 8), TABLE, id=None)
P.add("table_edge", lambda: M.Pos(0, 500 - 105 - 100, 0) * C.block(1400, 1000, 30), TABLE, id=None)


def oval_pts(hole, a0=0, a1=360, step=4):
    n = max(2, int(abs(a1 - a0) / step))
    return [(PB * math.cos(math.radians(a0 + (a1 - a0) * i / n)), PA[hole] * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def paper(sc, lines=(), folds=True):
    """the sheet; lines = [(hole, from, to, colour)]"""
    if "paper" not in P.defs:
        P.add("paper", lambda: M.Pos(0, 0, -0.35) * C.block(SHEET[0], SHEET[1], 0.35), "#ffffff", id=None)
    sc.on_paper = ([[(-148, 0), (148, 0)], [(0, -104.5), (0, 104.5)]] if folds else [], [(oval_pts(h, a, b), col) for h, a, b, col in lines])
    return sc.put("paper")


def ground(sc, lines=(), folds=True, table="table"):
    sc.put(table, at=(0, 0, -8.5 if table == "table" else -30.5))
    p = paper(sc, lines, folds)
    for x in (-1, 1):
        for y in (-1, 1):
            sc.put("tape", at=(x * 146, y * 102, 0.05), rz=45 * x * y * -1)
    return p


def ink(fr, pts, colour, w, dash=""):
    """a line on the paper, hidden where a part lies over it"""
    fr._see()
    fine = [(x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * i / 12) for (x0, y0), (x1, y1) in zip(pts, pts[1:]) for i in range(12)] + [pts[-1]]
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        fine = [(x0 + (x1 - x0) * i / 600, y0 + (y1 - y0) * i / 600) for i in range(601)]
    runs, run = [], []
    for x, y in fine:
        if fr.P.hides((x, y, 0.0), 0.05):
            run = []
            continue
        if not run:
            runs.append(run)
        run.append(fr.w((x, y, 0.0)))
    d = "".join("M" + " ".join(f"{a:.2f},{b:.2f}" for a, b in q) for q in runs if len(q) > 1)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linejoin="round"{da}/>'


def drawn(fr, w=1.0):
    """everything that is drawn or folded on the sheet of this frame"""
    folds, ovals = fr.P.scene.on_paper
    return "".join(ink(fr, q, FOLD, 0.45, "2 1.4") for q in folds) + "".join(ink(fr, q, col, w) for q, col in ovals)


def view(pic, sc, w=1.0, v=VIEW, **k):
    """the scene with the lines on its paper"""
    fr = pic.scene(sc, v, **k)
    pic.under.append(C._clipped(drawn(fr, w), f'<rect width="{pic.w}" height="{pic.h}"/>'))
    return fr


def white_rim(pic, fr, item, w=0.75, under=None):
    """a white rim round the visible part of one item, so that it stands clear of a dark part in greyscale.
    under: the item is an old place, now partly under that other item: it is made paler and dashed, and gets no rim across the other one"""
    import shapely
    def seen(it):
        k = next(i for i, q in enumerate(fr.P.scene.items) if q is it)
        return shapely.unary_union([shapely.buffer(f["v"], 0.03) for f in fr._see() if f["item"] == k])
    g = seen(item)
    if under is not None:
        g = shapely.difference(g, shapely.buffer(seen(under), 0.6 / fr.s))
        g = shapely.MultiPolygon([q for q in getattr(g, "geoms", [g]) if q.area * fr.s ** 2 > 0.6])
        pic.over.append(f'<path d="{fr.d(g)}" fill="{C.PAPER}" fill-opacity="0.6" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.2 0.8" fill-rule="evenodd"/>')
        return
    ring = shapely.difference(shapely.buffer(g, (w + 0.2) / fr.s), shapely.buffer(g, 0.2 / fr.s))
    pic.over.append(f'<path d="{fr.d(ring)}" fill="{C.PAPER}" fill-rule="evenodd"/>')


def close_up(pic, fr, at, half, centre, r, **k):
    z = pic.zoom(fr, at, half, centre, r, **k)
    pic.over.append(C._clipped(drawn(z, 1.4), f'<circle cx="{centre[0]}" cy="{centre[1]}" r="{r - 0.35}"/>'))
    return z


def span(x0, y0, x1, y1, col=C.INK):
    """an arrow with two heads, no text"""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    return "".join(C.arrow(mx, my, x, y, w=0.7, hs=2.8, colour=col) for x, y in ((x0, y0), (x1, y1))) + f'<path d="M{mx - (x1 - x0) * .1},{my - (y1 - y0) * .1}L{mx + (x1 - x0) * .1},{my + (y1 - y0) * .1}" stroke="{col}" stroke-width="0.7"/>'


def machine(sc, hole="1", t=0.0, cross=True, sliders=True, holder=True, arm=True, pen=None):
    d, r = PB - PA[hole], math.radians(t)
    c, s = math.cos(r), math.sin(r)
    o = {}
    if cross:
        o["cross"] = sc.put("cross")
        for k in range(4):
            sc.put("strip", rz=45 + 90 * k)
    if sliders:
        o["a"] = sc.put("slider", at=(d * c, 0, N["floor"]))
        o["b"] = sc.put("slider", at=(0, -d * s, N["floor"]), rz=90)
    if holder:
        o["holder"] = sc.put("holder", at=(PB * c, PA[hole] * s, 0), rz=t)
    if arm:
        o["arm"] = sc.put("arm", at=(0, -d * s, N["armz"]), rz=t)
    o["p"] = (PB * c, PA[hole] * s)
    if pen:
        o["pen"] = pencil(sc, (*o["p"], 0), pen)
    return o


ALL = ["cross", "slider", "arm", "holder"]
S = (88.5, 42.5)                            # a step picture, two to a row
FULL = ((4, 10, 0), 194)                   # crop: the whole sheet
NEAR = ((52, 0, 0), 112)                  # crop: the machine from slider B to the pencil holder


def along(fr, hole, a0, a1, out=0.0):
    """picture points along the oval, `out` mm outside it"""
    return [fr.w((x * (1 + out / PB), y * (1 + out / PA[hole]), 0)) for x, y in oval_pts(hole, a0, a1, 2)]


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    ground(sc, [("1", 0, 305, GRAPHITE)])
    o = machine(sc, "1", 305, pen="1")
    pic = C.Picture("hero", "The machine lies on a sheet of paper. Two red sliders sit in the crossed grooves of a blue cross. They carry a yellow arm. At the arm's end a green "
                    "holder keeps a pencil upright. The pencil has drawn most of a large oval round the machine.",
                    size=(182, 91), page=1, kind="cover", state=ALL, shows_answer=False, hides="the first oval only")
    fr = view(pic, sc, crop=((0, 4, 0), 206))
    x, y = o["p"]
    pic.pointer(fr, 162, 50, "pencil", fr.w((x, y, 85)))
    pic.pointer(fr, 162, 68, "pencil holder", fr.w((x, y, 26)))
    pic.pointer(fr, 20, 56, "cross", (-45, -7.6, 8))
    pic.pointer(fr, 20, 74, "arm", o["arm"].pt((70, -4, 4)))
    pic.pointer(fr, 20, 16, "paper", (-110, 84, 0))
    pic.pointer(fr, 162, 26, "slider A", fr.w(o["a"].pt((0, 0, 15.5))))
    pic.pointer(fr, 162, 12, "slider B", fr.w(o["b"].pt((0, 0, 15.5))))
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("cross")
    sc.put("arm", at=(-58, -92, 0))
    s = [sc.put("slider", at=(98, y, 0)) for y in (46, -8)]
    h = sc.put("holder", at=(112, -92, 0))
    pic = C.Picture("parts", "The five printed parts: one blue cross with letters A and B, two red sliders with a peg, one yellow arm with holes B, 1, 2 and 3, and one green pencil holder.",
                    size=(100, 80), page=1, kind="bom", state=ALL, shows_answer=False, hides="nothing: only parts")
    fr = pic.scene(sc, VIEW, room=(6, 1, 8, 1))
    pic.pointer(fr, 14, 6, "cross ×1", (-40, 7.6, 8))
    pic.pointer(fr, 84, 6, "slider ×2", s[0].pt((8, 0, 8)))
    pic.pointer(fr, 20, 74, "arm ×1", (-40, -97, 4))
    pic.pointer(fr, 78, 74, "pencil holder ×1", h.pt((8, -11, 10)))
    pic.pointer(fr, 92, 29, "peg", s[1].pt((0, 0, 16)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    o = machine(sc, "1", 0, arm=False)
    sc.items = [i for i in sc.items if i.name != "strip"]
    sc.put("arm", at=(0, 0, 84))
    pic = C.Picture("adult-fit", "The test fit: the arm goes straight down over the pegs of both sliders and over the pencil holder.", size=(82, 45), page=2, kind="inset", state=ALL,
                    shows_answer=False, hides="nothing: no paper, no oval")
    fr = pic.scene(sc, (32, 14), room=(1, 1, 1, 1))
    for x, z, n in ((0, 18, "slider.peg B"), (32, 18, "slider.peg A"), (122, 44, "holder.tube")):
        pic.arrow(fr, (x, -11, 82), (x, 0, z), n, short=0.6, w=1.2, hs=3.4)
    return pic


def adult_trial():
    sc = C.Scene(P)
    ground(sc)
    machine(sc, "1", 25)
    pic = C.Picture("adult-trial", "The machine stands on the taped sheet without a pencil. An arrow shows the arm being pushed once all the way round.", size=(82, 56), page=2, kind="inset", state=ALL,
                    shows_answer=False, hides="no pencil, no line")
    fr = view(pic, sc, crop=((4, 4, 0), 170))
    pic.over.append(C.poly_arrow(along(fr, "1", 50, 335, 0), w=1.3, hs=4.2))
    pic.add(C.label(41, 51.5, "once round, no pencil"))
    return pic


def adult_hold():
    sc = C.Scene(P)
    ground(sc, [("1", -38, 0, GRAPHITE)])
    o = machine(sc, "1", 0, pen="1")
    pic = C.Picture("adult-hold", "Where the hand goes: thumb and fingers hold the pencil upright just above its holder, fingertips on the tube. A cross marks the arm, the sliders and the cross: no fingers there.",
                    size=(82, 62), page=3, kind="inset", state=ALL, shows_answer=False, hides="only a piece of the first oval")
    fr = view(pic, sc, crop=((66, 14, 0), 106))
    x, y = fr.w((*o["p"], 45))
    pic.add(C.hand(x, y, 1.25, -38, "pinch"))
    pic.add(C.tick(x + 9, y - 9, 7))
    X, Y = fr.w((20, 0, 15))
    pic.add(C.cross(X, Y, 11))
    pic.add(C.label(24, 57.5, "no fingers here"), C.leader(24, 53.8, X, Y + 4.6, dot=False))
    return pic


def adult_sleeve():
    pic = C.Picture("adult-sleeve", "A strip of paper, 4 cm wide, is rolled round a pencil just above its sharpened part.", size=(82, 40), page=2, kind="inset", state=[],
                    shows_answer=False, hides="nothing: a pencil and paper")
    y, r = 13, 4.0
    q = f'stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"'
    pic.add(f'<rect x="22" y="{y - r}" width="62" height="{2 * r}" fill="#8a93a0" {q}/><path d="M22,{y - r}L7,{y - 0.9}V{y + 0.9}L22,{y + r}Z" fill="#e9c79a" {q}/>'
            f'<path d="M7,{y - 0.9}L4,{y}L7,{y + 0.9}Z" fill="{GRAPHITE}" {q}/>')
    pic.add(f'<path d="M24,{y + r - 0.6}V{y + 17}H60V{y + r - 0.6}Z" fill="#ffffff" {q}/><rect x="24" y="{y - r - 0.9}" width="36" height="{2 * r + 1.8}" rx="1" fill="#ffffff" {q}/>')
    pic.add(C.curve_arrow(65, y + 12, 65, y - 6, -5, w=1.1, hs=3.2), span(24, y + 13.4, 60, y + 13.4), C.label(42, y + 11, "4 cm"), C.label(42, y + 24, "roll it round, then tape it"))
    return pic


def adult_eyes():
    sc = C.Scene(P)
    ground(sc)
    o = machine(sc, "1", 0, pen="1")
    pic = C.Picture("adult-eyes", "The pencil stands upright. An eye beside it, well away, has a tick. An eye right above it has a cross.", size=(82, 46), page=3, kind="inset", state=ALL,
                    shows_answer=False, hides="empty paper")
    fr = view(pic, sc, v=(16, 10), crop=((52, 0, 86), 154))
    x, y = fr.w((*o["p"], 150))
    pic.add(C.eye(x, y, 1.5), C.cross(x + 11, y, 7), C.eye(20, 21, 1.5), C.tick(31, 20.5, 7))
    return pic


def adult_bag():
    sc = C.Scene(P)
    sc.put("cross")
    sc.put("arm", at=(-58, -92, 0))
    for y in (46, -8):
        sc.put("slider", at=(98, y, 0))
    sc.put("holder", at=(112, -92, 0))
    pic = C.Picture("adult-bag", "The five parts counted into a bag: 1 cross, 2 sliders, 1 arm and 1 pencil holder.", size=(82, 60), page=3, kind="inset", state=ALL, shows_answer=False, hides="nothing: only parts")
    pic.add("")
    fr = pic.scene(sc, VIEW, box=(16, 12, 50, 42))
    pic.under.insert(0, f'<path d="M7,8H75V54a3,3 0 0 1 -3,3H10a3,3 0 0 1 -3,-3Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/><rect x="5" y="4" width="72" height="4.6" rx="1" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.6"/>')
    for t, x, y in (("1", 13, 18), ("2", 70, 18), ("1", 13, 47), ("1", 70, 47)):
        pic.add(C.badge(x, y, t, r=3.4, size=5))
    return pic


# ---------------------------------------------------------------- page 4: build it
def step1():
    sc = C.Scene(P)
    ground(sc, table="table_edge")
    pic = C.Picture("step-1", "Left: a sheet is folded in half left to right, then bottom to top. Right: the open sheet lies on the table with two crossed folds and tape on its corners, at least 10 cm from the edge.",
                    size=S, page=4, kind="build", step=1, state=[], new=[], no_new_parts_reason="paper and tape only", shows_answer=False, hides="nothing: empty paper")
    fr = view(pic, sc, crop=((-80, -62, 0), 258))
    # the two folds, drawn flat
    def fold(x, y, w, h, up):
        a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
        d = f"M{x + w / 2},{y}v{h}" if not up else f"M{x},{y + h / 2}h{w}"
        return a + f'<path d="{d}" stroke="{C.INK}" stroke-width="0.45" stroke-dasharray="1.4 1"/>'
    pic.add(f'<rect x="0.5" y="0.5" width="27" height="41.5" fill="{C.BG}"/><path d="M27.5,0.5V42" stroke="{C.INK}" stroke-width="0.45"/>')
    pic.add(fold(4, 7, 19, 12, False), C.curve_arrow(7, 12, 20.5, 12, 4.6, w=0.9, hs=2.8))
    pic.add(fold(4, 27.5, 19, 12, True), C.curve_arrow(13.5, 38.5, 13.5, 29, -5, w=0.9, hs=2.8))
    pic.add(C.text(13.5, 5.4, "fold 1"), C.text(13.5, 25.8, "fold 2"))
    pic.arrows.append({"target": "paper (half onto half)", "tip_gap_mm": 0.0})
    x0, y0 = fr.w((0, -105, 0))
    x1, y1 = fr.w((0, -205, 0))
    pic.add(span(x0, y0, x1, y1), C.label(x1 + 3, (y0 + y1) / 2 + 1.4, "10 cm or more", anchor="start"))
    return pic


def step2():
    sc = C.Scene(P)
    ground(sc)
    machine(sc, sliders=False, holder=False, arm=False)
    pic = C.Picture("step-2", "The cross lies in the middle of the sheet, a fold in the notch at each end, letters A left and right. Four strips of tape hold its thin corners. A close-up of the near end, letter B, shows the fold running into the notch.",
                    size=S, page=4, kind="build", step=2, state=["cross"], new=[("cross", 1), ("strip", 4)], shows_answer=False, hides="nothing: empty paper")
    fr = view(pic, sc, crop=((30, 14, 0), 132))
    z = close_up(pic, fr, (2, -57, 3), 12, (73, 22), 14.5)
    pic.arrow(fr, (0, 0, 72), (0, 0, 2), "cross.middle of the crossing", short=0.6, w=1.3, hs=3.8)
    pic.pointer(z, 72, 38.6, "fold in notch", (0, -(N["e"] - 1.5), 0))
    pic.pointer(fr, 12, 37.4, "tape", (-35, -35, 0.4))
    return pic


def step3():
    sc = C.Scene(P)
    ground(sc)
    o = machine(sc, holder=False, arm=False)
    pic = C.Picture("step-3", "Both sliders sit in the grooves, pegs up: slider B in the middle in groove B, slider A in groove A to its right.", size=S, page=4, kind="build", step=3,
                    state=["cross", "slider"], new=[("slider", 2)], shows_answer=False, hides="nothing: empty paper")
    fr = view(pic, sc, crop=((16, 6, 0), 76))
    for k, X, n in (("b", 20, "slider B"), ("a", 72, "slider A")):
        p = o[k].pt((0, 0, N["blk"] + N["peg"]))
        pic.arrow(fr, (p[0], p[1], p[2] + 34), p, f"slider.peg ({n})", short=0.8, w=1.3, hs=3.8)
    pic.pointer(fr, 14, 37.4, "slider B", o["b"].pt((-11, 0, 8)))
    pic.pointer(fr, 74, 14, "slider A", o["a"].pt((11, 0, 8)))
    return pic


def step4():
    sc = C.Scene(P)
    ground(sc)
    o = machine(sc, arm=False)
    pic = C.Picture("step-4", "The pencil holder stands on the fold at the right. A close-up from the outer side shows its two slanted corners. An arrow in each view points the same way: away from the cross.", size=S, page=4, kind="build", step=4,
                    state=["cross", "slider", "holder"], new=[("holder", 1)], shows_answer=False, hides="nothing: empty paper")
    fr = view(pic, sc, crop=((47, 6, 0), 118))
    h = o["holder"]
    z = close_up(pic, fr, h.pt((2, 0, 16)), 15, (17.5, 24.5), 14.5, view=(38, 82))
    k = N["key"] / 2 - 2
    for q in (-k, k):
        pic.add(C.leader(19, 38.6, *z.w(h.pt((k, q, 13)))))
    pic.add(C.boxed(19, 38.6, "slanted corners"))
    pic.arrow(z, h.pt((-3, 11.5, 10)), h.pt((12.5, 11.5, 10)), "paper.fold (the same way in the close-up)", w=1.2, hs=3.4)
    pic.arrow(fr, (138, 0, 0), (160, 0, 0), "paper.fold (the slanted corners point this way)", w=1.2, hs=3.4)
    pic.add(C.boxed(66, 38.4, "away from the cross"))
    pic.arrow(fr, h.pt((0, 0, 92)), h.pt((0, 0, N["top"])), "holder.bore (put it down on the fold)", short=0.8, w=1.3, hs=3.8)
    return pic


def step5():
    sc = C.Scene(P)
    ground(sc)
    o = machine(sc)
    pic = C.Picture("step-5", "The arm lies over the pencil holder and over both pegs, letters up. The close-up shows peg B in hole B and the other peg in hole 1.", size=S, page=4, kind="build", step=5,
                    state=ALL, new=[("arm", 1)], shows_answer=False, hides="nothing: empty paper")
    fr = view(pic, sc, crop=((32, 6, 0), 118))
    z = close_up(pic, fr, (22, 1, 14), 29, (17.8, 26), 15.2)
    pic.pointer(z, 24, 38.6, "hole 1", (PB - PA["1"], -3.9, 14))
    pic.arrow(fr, (80, 0, 70), (80, 0, 14), "arm (straight down)", short=0.6, w=1.3, hs=3.8)
    return pic


def step6():
    sc = C.Scene(P)
    ground(sc, [("1", 0, 360, GRAPHITE)])
    o = machine(sc, pen="1")
    pic = C.Picture("step-6", "The pencil stands upright in its holder. A hand holds the pencil and the tube of the holder. An arrow runs once round. A whole oval is on the paper.", size=S, page=4,
                    kind="try", step=6, state=ALL, new=[("body1", 1)], shows_answer=False, hides="the first oval only")
    fr = view(pic, sc, crop=FULL)
    x, y = fr.w((*o["p"], 46))
    pic.over.append(C.poly_arrow(along(fr, "1", 58, 172, 10), w=1.2, hs=3.8))
    pic.add(C.hand(x, y, 0.95, -40, "pinch"))
    return pic


# ---------------------------------------------------------------- page 5: guess and try again
def guess(name, rx, ry, words):
    pic = C.Picture(name, words, size=(56, 32), page=5, kind="guess", state=[], shows_answer=False, hides="three choices drawn alike, not to scale")
    cx, cy = 28, 16
    o = lambda a, b, col, w, dash: f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b}" fill="none" stroke="{col}" stroke-width="{w}"{dash}/>'
    pic.add(o(20, 13.8, "#6b7480", 0.7, ' stroke-dasharray="2 1.5"'), o(rx, ry, PURPLE, 1.3, ""))
    return pic


def step7():
    sc = C.Scene(P)
    ground(sc, [("1", 0, 360, GRAPHITE)])
    o = machine(sc, "3", arm=False)
    old = sc.put("slider", at=(PB - PA["1"], 0, N["floor"]), ghost=True)
    arm = sc.put("arm", at=(-30, 82, 0.1), rz=0)
    pencil(sc, (28, -76, 3.8), "1", tilt=[("y", 90), ("z", 8)])
    pic = C.Picture("step-7", "The arm is off and lies behind the machine. The pencil is out. Slider A has moved about 2 cm outwards in its groove; its old place is dashed. A white rim sets slider A off from the groove. Slider B stays in the middle.", size=S,
                    page=5, kind="try", step=7, state=ALL, new=[], no_new_parts_reason="slider A moves", shows_answer=False, hides="the first oval only")
    fr = view(pic, sc, crop=((36, 11, 0), 156))
    white_rim(pic, fr, old, under=o["a"])
    white_rim(pic, fr, o["a"])
    a = o["a"].pt((0, 0, 16))
    pic.arrow(fr, (a[0] - 20, 0, 27), (a[0], 0, 27), "slider A (about 2 cm outwards)", w=1.2, hs=3.4)
    x, y = fr.w((a[0], 0, 27))
    pic.add(C.boxed(x + 15.5, y - 5, "about 2 cm"))
    pic.pointer(fr, 16.5, 37.6, "slider B stays", o["b"].pt((-11, 0, 8)))
    pic.pointer(fr, 55, 31.6, "slider A", o["a"].pt((10, 0, 8)))
    return pic


def step8():
    sc = C.Scene(P)
    ground(sc, [("1", 0, 360, GRAPHITE)])
    machine(sc, "3")
    pic = C.Picture("step-8", "The arm is on again. The close-up shows hole B on the peg of slider B and hole 3 on the peg of slider A.", size=S, page=5, kind="try", step=8,
                    state=ALL, new=[], no_new_parts_reason="the arm goes on again", shows_answer=False, hides="the first oval only")
    fr = view(pic, sc, crop=((32, 6, 0), 118))
    z = close_up(pic, fr, (28, 1, 14), 33, (17.8, 26), 15.2)
    pic.pointer(z, 24, 38.6, "hole 3", (PB - PA["3"], -3.9, 14))
    pic.arrow(fr, (84, 0, 70), (84, 0, 14), "arm (straight down)", short=0.6, w=1.3, hs=3.8)
    return pic


def step9():
    sc = C.Scene(P)
    ground(sc, [("1", 0, 360, GRAPHITE), ("3", 0, 30, PURPLE)])
    o = machine(sc, "3", 30, pen="2")
    pic = C.Picture("step-9", "The second oval has just begun: a short purple line. A hand holds the coloured pencil and the tube of the holder. A question mark stands where the line will go.", size=S, page=5,
                    kind="try", step=9, state=ALL, new=[], no_new_parts_reason="the same machine", shows_answer=False, hides="the rest of the second oval, behind a '?'")
    fr = view(pic, sc, crop=FULL)
    x, y = fr.w((*o["p"], 46))
    pic.add(C.hand(x, y, 0.95, -40, "pinch"))
    X, Y = fr.w((-60, 76, 0))
    pic.add(C.badge(X, Y, "?", r=4.2, size=6.2))
    return pic


def flat_sheet(pic, ovals, x0, y0, s, folds=True):
    """the sheet seen from straight above, s picture mm per real mm; returns a function world (x, y) -> picture"""
    w, h = SHEET[0] * s, SHEET[1] * s
    f = lambda x, y: (x0 + w / 2 + x * s, y0 + h / 2 - y * s)
    o = f'<rect x="{x0}" y="{y0}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
    if folds:
        (a, b), (c, d) = f(0, 105), f(-148.5, 0)
        o += f'<path d="M{a:.2f},{b:.2f}v{h:.2f}M{c:.2f},{d:.2f}h{w:.2f}" stroke="{FOLD}" stroke-width="0.4" stroke-dasharray="2 1.3"/>'
    for hole, col in ovals:
        (cx, cy) = f(0, 0)
        o += f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{PB * s:.2f}" ry="{PA[hole] * s:.2f}" fill="none" stroke="{col}" stroke-width="0.9"/>'
    pic.add(o)
    return f


def step10():
    pic = C.Picture("step-10", "Only the first oval is shown, from above, the machine gone. A 30 cm ruler lies along the left-to-right fold: its 0 is on the middle of the line, its other end runs past the sheet. An arrow along the other fold shows the height.", size=S,
                    page=5, kind="try", step=10, state=[], omitted=[], new=[], no_new_parts_reason="only the paper and a ruler", shows_answer=False, hides="the second oval and every number")
    s = 0.172                                  # a 30 cm ruler, to scale with the A4 sheet, runs past the sheet's right edge
    f = flat_sheet(pic, [("1", GRAPHITE)], 28.6, 3.2, s)
    a, b = f(0, PA["1"]), f(0, -PA["1"])
    pic.add(span(*a, *b))
    x, y = f(-PB, 0)
    pic.add(C.ruler(x, y, 30, s, 6.2, numbers=False))
    pic.add(C.label(a[0] + 2.4, a[1] + 11, "height?", anchor="start"), C.label(f(-55, 0)[0], y - 1.8, "width?"))
    pic.add(C.text(14.4, 6.6, "only the first"), C.text(14.4, 11.4, "oval is shown"))
    # close-up: 0 of the ruler on the middle of the line
    cx, cy, r = 14.4, 28.8, 12.2
    pic.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.4" fill="none" stroke="{C.INK}" stroke-width="0.5"/><path d="M{x - 1.1:.2f},{y + 2.2:.2f}L{cx + 4.5},{cy - 11.7}" stroke="{C.INK}" stroke-width="0.5"/>')
    zx, zy = cx - 3, cy - 1
    body = f'<rect x="{cx - 14}" y="{cy - 14}" width="28" height="28" fill="#ffffff"/><path d="M{zx},{cy - 14}V{cy + 14}" stroke="{GRAPHITE}" stroke-width="2.2"/>'
    body += f'<rect x="{zx - 5}" y="{zy}" width="30" height="16" fill="#fbf3d5" stroke="{C.INK}" stroke-width="0.4"/>'
    body += "".join(f'<path d="M{zx + i * 1.6:.2f},{zy}v{3.6 if i % 5 == 0 else 2.2}" stroke="{C.INK}" stroke-width="{0.5 if i % 5 == 0 else 0.3}"/>' for i in range(12))
    body += C.text(zx, zy + 8, "0")
    q = f'<circle cx="{cx}" cy="{cy}" r="{r}"'
    pic.add(C._clipped(body, q + "/>"), q + f' fill="none" stroke="{C.INK}" stroke-width="0.7"/>')
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Both ovals on the sheet, from above. They touch at the left and at the right: both are about 24 cm wide. The first is about 18 cm high, the second about 14 cm.",
                    size=(64, 45), page=6, kind="science", state=[], shows_answer=True)
    s = 0.2
    f = flat_sheet(pic, [("1", GRAPHITE), ("3", PURPLE)], 2.3, 1.5, s)
    for hole, x, col, anchor in (("1", -24, GRAPHITE, "end"), ("3", -8, PURPLE, "start")):
        q = math.sqrt(1 - (x / PB) ** 2) * PA[hole] - 1.6
        a, b = f(x, q), f(x, -q)
        pic.add(span(*a, *b, col=col), C.label(f(7, 0)[0] if anchor == "start" else a[0] - 1.8, f(0, 24)[1], "18 cm" if hole == "1" else "14 cm", anchor=anchor))
    pic.add(span(*f(-PB + 1.6, 0), *f(PB - 1.6, 0)), C.text(f(47, 0)[0], f(0, -16)[1] + 1.4, "both 24"), C.text(f(47, 0)[0], f(0, -37)[1] + 1.4, "cm wide"))
    for n, hole, x, col in (("1", "1", -72, GRAPHITE), ("2", "3", 58, PURPLE)):
        pic.add(C.badge(*f(x, math.sqrt(1 - (x / PB) ** 2) * PA[hole]), n, r=2.9, colour=col, size=4.4))
    return pic


def science(which):
    top = which == "top"
    sc = C.Scene(P)
    paper(sc, [("3", 0, 360, PURPLE)])
    t = 90 if top else 0
    o = machine(sc, "3", t, pen="2")
    sc.items = [i for i in sc.items if i.name != "strip"]
    pic = C.Picture("science-" + which, ("Pencil at the top: slider A is exactly in the middle of the cross. " if top else "Pencil at the far right: slider B is exactly in the middle of the cross. ")
                    + "An arrow runs from the middle to the pencil: half the " + ("height." if top else "width."), size=(83, 28), page=6, kind="science", state=ALL, shows_answer=True)
    fr = view(pic, sc, v=(90, 0), crop=((0, 2, 0), 259))
    c, p = fr.w((0, 0, 30)), fr.w((*o["p"], 30))
    dx, dy = (4.2, 0) if top else (0, 4.2)
    pic.add(span(c[0] + dx, c[1] + dy, p[0] + dx, p[1] + dy))
    if top:
        pic.add(C.label(c[0] + 6.4, 7.4, "half the", anchor="start"), C.label(c[0] + 6.4, 12, "height", anchor="start"))
        pic.pointer(fr, 12, 23.5, "slider A", (-13, 0, N["floor"] + N["blk"]))
    else:
        pic.add(C.label(c[0] + 14, c[1] + 9.4, "half the width"))
        pic.pointer(fr, 12, 23.5, "slider B", (0, -13, N["floor"] + N["blk"]))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-trial": adult_trial, "adult-hold": adult_hold, "adult-sleeve": adult_sleeve, "adult-eyes": adult_eyes, "adult-bag": adult_bag, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4,
        "step-5": step5, "step-6": step6,
        "guess-a": lambda: guess("guess-a", 15, 10.35, "Guess A: the new oval is smaller all round."),
        "guess-b": lambda: guess("guess-b", 13.4, 13.8, "Guess B: the new oval is narrower, but stays as high."),
        "guess-c": lambda: guess("guess-c", 20, 9.2, "Guess C: the new oval is lower, but stays as wide."),
        "step-7": step7, "step-8": step8, "step-9": step9, "step-10": step10, "answer": answer, "science-top": lambda: science("top"), "science-side": lambda: science("side")}

if __name__ == "__main__":
    for n, fn in FIGS.items():
        if not ONLY or n in ONLY:
            fn().save(man)
            print("ok", n)
    man.write()
