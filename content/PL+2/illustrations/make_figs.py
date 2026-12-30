#!/usr/bin/env python3
"""The pictures of the card PL+2 "The Shake Table Towers", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/PL+2/illustrations/make_figs.py [name ...]
World frame of the CAD: x left to right, y away from the child, z up; top of the card z = 0. Towers, card, strips and the way of the
card are the CAD's own numbers. Books, table, pencil and tape are plain solids to scale. A leaning tower is the CAD's own bent tower.
Before page 6 no picture shows the two towers in the second shake: they stand still, with a "?" over each roof.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (36, 10)                           # the one viewpoint of the hero and every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("PL+2")
M = P.cad("experiments/PL+2/cad/pl_plus_2.py")
I = P.num("nums", lambda: dict(tx=M.TOWER_X, ty=M.TOWER_Y, by=M.BOOK_Y, w=M.M.W, lw=M.M.L_WALL, bh=M.M.BASE_H, h=M.HEIGHT, card=M.CARD, s=M.M.STROKE, gap=M.M.GAP_TOWERS,
                               inset=M.INSET, bd=M.BASE_D, roof=M.M.ROOF, sl=M.STRIP_L, sw=M.M.STRIP_W, plank=M.PLANK_T, ww=M.M.W_WALL,
                               sway=M.M.q(M.M.homes()["plain"])[1], cross=M.M.q(M.M.homes()["cross"])[1]))
TX, TY, H, CZ, CW, CD = I["tx"], I["ty"], I["h"], I["card"][2], I["card"][0], I["card"][1]
ZR = H - I["roof"][1] / 2                 # middle of the roof
AMP = I["sway"] / 2                       # middle home: the plain roof goes this far to each side
CARDC, TABLE, TAPE, BOOKC, PAGES = "#cf9f63", "#f3ecdd", "#a9d3ee", C.PLUM, "#fbf7ea"
BW, BD, BH = 150.0, 200.0, 30.0           # a closed hard-cover book


def tower(sway=0.0):
    n = f"tower{sway:.0f}"
    if n not in P.defs:
        P.add(n, lambda s=float(sway): M.stand(M.tower(sway=-s), 0.0), C.SKY, id="tower", label="tower")
    return n


def slab(x, y, z):
    def make():
        from build123d import Align, Box
        return Box(x, y, z, align=(Align.CENTER, Align.MIN, Align.MAX))
    return make


def strip_shape(lean):
    return M.strip(0.0, lean)


tower()
P.add("card", slab(CW, CD, CZ), CARDC, id=None, label="card")
P.add("table", slab(1600, 1500, 20), TABLE, id=None)
P.add("tabletop", slab(1100, 640, 25), "#e6cfa6", id=None)
P.add("cover", lambda: C.block(BW, BD, 3), BOOKC, id=None, label="book")
P.add("spine", lambda: C.block(3, BD, BH), BOOKC, id=None)
P.add("pages", lambda: C.block(BW - 9, BD - 8, BH - 6.2), PAGES, id=None)
P.add("strip1", lambda: strip_shape(1), C.PAPER, id=None, label="paper strip")
P.add("strip2", lambda: strip_shape(-1), C.PAPER, id=None, label="paper strip")
P.add("pencil", lambda: C.turned([(0, 0), (I["s"] / 2, 13), (I["s"] / 2, 170), (0, 170)]), C.LEAF, id=None, label="pencil")


def tape_base(k):
    """a 5 cm piece over the end of the base's plank and down onto the card, on both sides of it; k = -1 left end, 1 right end"""
    def make():
        from build123d import Align, Box, Pos
        y, d, t, p = TY + I["ww"] + 2.5, 15.0, 0.5, I["plank"]
        low = (Align.CENTER, Align.MIN, Align.MIN)
        e = I["w"] / 2
        return Pos(k * (e - 12), y, p) * Box(24 + 2 * t, d, t, align=low) + Pos(k * (e + t / 2), y, 0) * Box(t, d, p + t, align=low) + Pos(k * (e + 13), y, 0) * Box(26, d, t, align=low)
    return make


def tape_strip(k, high):
    """a 5 cm piece across a strip's end on the front, its end round the side; k = the side"""
    def make():
        from build123d import Align, Box, Pos
        zc = ZR if high else I["bh"] / 2
        z, t, e = (13.0 if high else 11.0), 0.5, I["w"] / 2
        side = 14.0 if high else 2.2
        return Pos(k * (e - 17), TY - 0.5 - t, zc) * Box(34 + 2 * t, t, z) + Pos(k * (e + t / 2), TY - 0.5 - t + side / 2 + 0.25, zc) * Box(t, side + 1, z)
    return make


for k in (-1, 1):
    P.add(f"tape{k}", tape_base(k), TAPE, id=None, label="tape")
    for hi in (0, 1):
        P.add(f"grip{k}{hi}", tape_strip(k, hi), TAPE, id=None, label="tape")


# ---------------------------------------------------------------- the set-up
def book(sc, side, gap=None):
    gap = I["s"] / 2 if gap is None else gap
    x = side * (CW / 2 + gap + BW / 2)
    y, z = I["by"], -CZ
    sc.put("cover", at=(x, y + BD / 2, z)); sc.put("pages", at=(x - side * 1.0, y + BD / 2, z + 3.05)); sc.put("cover", at=(x, y + BD / 2, z + BH - 3))
    sc.put("spine", at=(x + side * (BW / 2 - 1.5), y + BD / 2, z))


def rig(left=0.0, right=0.0, books=True, tape=True, cross=0, table=True, dx=0.0, gaps=(None, None), towers=True):
    """cross: how many strips are on the right-hand tower (0, 1, 2)"""
    sc = C.Scene(P)
    if table:
        sc.put("table", at=(0, -600, -CZ))
    sc.put("card", at=(dx, 0, 0))
    if books:
        book(sc, -1, gaps[0]); book(sc, 1, gaps[1])
    tw = []
    if towers:
        for x, s in ((-TX, left), (TX, right)):
            tw.append(sc.put(tower(s), at=(x + dx, 0, 0)))
            if tape:
                for k in (-1, 1):
                    sc.put(f"tape{k}", at=(x + dx, 0, 0))
        strips(sc, TX + dx, cross)
    return sc, tw


def strips(sc, x, n, grips=True):
    if n > 0:
        sc.put("strip1", at=(x, 0, 0))
        if grips:
            sc.put("grip-10", at=(x, 0, 0)); sc.put("grip11", at=(x, 0, 0))
    if n > 1:
        sc.put("strip2", at=(x, 0, 0))
        if grips:
            sc.put("grip10", at=(x, 0, 0)); sc.put("grip-11", at=(x, 0, 0))


def span(x0, x1, y, h=2.4, w=1.1):
    """a swing's true width: a line with a head at each end, exactly from x0 to x1"""
    h = min(h, (x1 - x0) * 0.42)
    k = h * 0.62
    q = f'<path d="M{x0 + h * 0.8:.2f},{y:.2f}H{x1 - h * 0.8:.2f}" stroke="{{}}" stroke-width="{{}}"/>'
    tri = "".join(f'<path d="M{a:.2f},{y:.2f}L{a + d * h:.2f},{y - k:.2f}V{y + k:.2f}Z" fill="{{0}}" stroke="{{0}}" stroke-width="{{1}}" stroke-linejoin="round"/>' for a, d in ((x0, 1), (x1, -1)))
    return q.format("#ffffff", w + 1.2) + tri.format("#ffffff", 1.2) + q.format(C.INK, w) + tri.format(C.INK, 0.01)


def swing(pic, fr, x, amp, y=None, dz=9.0, **k):
    """the double arrow over a roof: from its furthest left to its furthest right"""
    a, b = fr.w((x - amp, TY + 8, H + dz)), fr.w((x + amp, TY + 8, H + dz))
    pic.add(span(a[0], b[0], a[1] if y is None else y, **k))
    return (a[0] + b[0]) / 2, a[1]


def hand2(x, y, s, ang, mirror, **k):
    """a flat hand; mirror: the other hand of the pair (the helper draws one only), so that both thumbs point inwards"""
    if not mirror:
        return C.hand(x, y, s, ang, "flat", **k)
    return f'<g transform="translate({2 * x:.2f},0) scale(-1,1)">{C.hand(x, y, s, 180 - ang, "flat", **k)}</g>'


def child_hands(pic, fr, s=1.0):
    for x in (-62, 62):
        a = fr.w((x, 9, 0))
        pic.add(hand2(a[0], a[1], s, -90 + (8 if x > 0 else -8), x < 0))


def grown_hands(pic, fr, s=1.0, dx=30):
    for k in (-1, 1):
        a = fr.w((k * (CW / 2 + dx), I["by"] + 62, BH - CZ))
        pic.add(hand2(a[0], a[1], s, 90 - k * 10, k > 0, cuff=C.GROWN))


ALL = ["tower0"]
S = (88.5, 47)                            # a step picture of page 5, two to a row
S3 = (57.3, 48)                           # steps 1 to 3 on page 4, three to a row
LOOK = ((0, 0, 152), 172)                 # the crop of steps 1 and 3
LOOK2 = ((0, 0, 113), 214)                 # with the child's hands
SW = AMP * 0.8                            # how far the roofs lean in the pictures of the first shake


# ---------------------------------------------------------------- page 1
def hero():
    sc, t = rig(SW, SW)
    for x in (-TX, TX):
        sc.put(tower(-SW), at=(x, 0, 0), ghost=True)
    pic = C.Picture("hero", "Two equal blue towers stand side by side on a piece of brown card, taped down. Each has a base, two thin walls and a heavy roof. A closed book lies flat on each side of the card. "
                    "A child's hands hold the near edge of the card and slide it; a grown-up's hands lie on the books. Both roofs swing to the right.",
                    size=(182, 95), page=1, kind="cover", state=[tower(SW)], shows_answer=False, hides="both towers are plain and swing alike; no paper strip is drawn")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 113), 262), lw=0.4)
    child_hands(pic, fr, 1.35); grown_hands(pic, fr, 1.35, 44)
    a = fr.w((0, 0, -CZ - 3))
    pic.add(span(a[0] - 11, a[0] + 11, a[1] + 6.5, h=4.4, w=1.8))
    s = SW
    pic.pointer(fr, 81, 23, "roof", (-TX + s + 6, TY, ZR))
    pic.pointer(fr, 93, 38, "thin wall", (-TX + s / 2 + I["w"] / 2 - I["inset"] - 0.4, TY, I["bh"] + I["lw"] / 2))
    pic.pointer(fr, 92, 56, "base", (-TX + 30, TY, 6))
    pic.pointer(fr, 22, 80, "card", (-128, 30, 0))
    pic.pointer(fr, 13, 58, "book", (-CW / 2 - 66, I["by"] + 20, BH - CZ))
    pic.pointer(fr, 164, 87, "table", (192, 55, -CZ))
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("tower0", at=(-55, 0, 0)); sc.put("tower0", at=(55, 0, 0))
    pic = C.Picture("parts", "The two printed parts: two equal towers, each 17 cm tall, with a base, two thin walls and a roof.", size=(98, 74), page=1, kind="bom", state=ALL, shows_answer=False)
    fr = pic.scene(sc, (32, 20), box=(5, 3, 72, 61), lw=0.28)
    pic.add(C.boxed(41, 68.6, "tower ×2"))
    a, b = fr.w((55 + 38, TY + 20, 0)), fr.w((55 + 38, TY + 16, H))
    x = a[0] + 7
    pic.add(C.dim(x, a[1], x, b[1], "17 cm"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def flick(name, alt, size, page, kind, hides, box=None, **k):
    """hold the base, push the roof 2 cm aside"""
    sc = C.Scene(P)
    sc.put(tower(20), at=(0, 0, 0))
    sc.put("tower0", at=(0, 0, 0), ghost=True)
    pic = C.Picture(name, alt, size=size, page=page, kind=kind, state=[tower(20)], shows_answer=False, hides=hides, **k)
    return sc, pic


def adult_test():
    sc, pic = flick("adult-test", "The test of one tower. One hand holds the base down. One finger has pushed the roof 2 cm to the right. A dashed tower shows where it stood.", (82, 62), 2, "inset", "nothing: one plain tower")
    fr = pic.scene(sc, (14, 12), box=(20, 9, 40, 51))
    x, y = fr.w((20 - 38, TY + 8, ZR))
    pic.add(C.hand(x - 0.6, y, 0.85, 172, "point", cuff=C.GROWN))
    x, y = fr.w((8, TY, 9))
    pic.add(C.hand(x, y, 0.85, -12, "flat", cuff=C.GROWN))
    a, b = fr.w((38, TY, H)), fr.w((58, TY, H))
    pic.add(f'<path d="M{a[0]:.2f},{a[1] - 0.6:.2f}V{a[1] - 4.4:.2f}M{b[0]:.2f},{b[1] - 0.6:.2f}V{b[1] - 4.4:.2f}" stroke="{C.INK}" stroke-width="0.4"/>', C.text((a[0] + b[0]) / 2 + 8.6, a[1] - 1.8, "2 cm"),
            span(a[0], b[0], a[1] - 3, h=1.6, w=0.7))
    return pic


def adult_cut():
    k = 0.185
    W, H_ = 300 * k, 210 * k
    pic = C.Picture("adult-cut", "What to cut. A piece of corrugated card, 30 cm by 21 cm. Two paper strips, each 17 cm long and 15 mm wide.", size=(82, 62), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="nothing: card and paper")
    x, y = 6, 4
    pic.add(f'<rect x="{x}" y="{y}" width="{W:.2f}" height="{H_:.2f}" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.5"/>', C.boxed(x + W / 2, y + H_ / 2, "card"),
            C.dim(x, y + H_ + 3.6, x + W, y + H_ + 3.6, "30 cm"), C.dim(x + W + 6.5, y, x + W + 6.5, y + H_, "21 cm"))
    for i in range(2):
        pic.add(f'<rect x="{x}" y="{50.4 + i * 4.6:.2f}" width="{170 * k:.2f}" height="{15 * k:.2f}" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.45"/>')
    pic.add(C.text(x + 170 * k + 3, 53, "2 paper strips:", anchor="start"), C.text(x + 170 * k + 3, 58, "17 cm by 15 mm", anchor="start"))
    return pic


def adult_place():
    """from above: the middle of the table"""
    sc = C.Scene(P)
    sc.put("tabletop", at=(0, -190, -CZ))
    sc.put("card")
    book(sc, -1); book(sc, 1)
    for x in (-TX, TX):
        sc.put("tower0", at=(x, 0, 0))
    pic = C.Picture("adult-place", "The table from above. The card with the two towers lies in the middle, a closed book on each side. From the books and the card to every table edge it is at least 20 cm.",
                    size=(82, 43), page=3, kind="inset", state=ALL, shows_answer=False, hides="nothing: both towers are plain")
    fr = pic.scene(sc, (90, 0), region=(-560, -205, 560, 465), box=(1, 1, 80, 41))
    sy = 340
    a, b = fr.w((-550, sy - 130, 30)), fr.w((-CW / 2 - I["s"] / 2 - BW, sy - 130, 30))
    for (p, q) in ((a, b), (fr.w((CW / 2 + I["s"] / 2 + BW, sy - 130, 30)), fr.w((550, sy - 130, 30)))):
        pic.add(span(p[0], q[0], p[1], h=1.8, w=0.6), C.boxed((p[0] + q[0]) / 2, p[1] - 5, "20 cm"))
    def vert(x, y0, y1, X):
        p, q = fr.w((x, y0, 30)), fr.w((x, y1, 30))
        t = min(p[1], q[1]), max(p[1], q[1])
        pic.add(f'<g transform="translate({p[0]:.2f},{t[0]:.2f}) rotate(90)">{span(0, t[1] - t[0], 0, h=1.8, w=0.6)}</g>', C.boxed(p[0] + X, (t[0] + t[1]) / 2, "20 cm"))
    vert(-60, -190, 0, 10)
    vert(-150, I["by"] + BD, 450, 13)
    a = fr.w((8, 52, 0))
    pic.add(C.boxed(a[0], a[1], "card"))
    pic.pointer(fr, 59.5, 5.4, "book", (CW / 2 + 80, I["by"] + 160, BH))
    return pic


def adult_hands():
    sc, t = rig()
    pic = C.Picture("adult-hands", "Who holds what. The grown-up's hands lie flat on top of the two books. The child's hands hold only the near edge of the card. The two gaps between card and books stay free.",
                    size=(82, 49), page=3, kind="inset", state=ALL, shows_answer=False, hides="nothing: both towers are plain and stand still")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 84), 262), lw=0.3)
    child_hands(pic, fr, 0.7); grown_hands(pic, fr, 0.7)
    pic.pointer(fr, 13.4, 33, "your hands", (-CW / 2 - 33, I["by"] + 52, BH - CZ))
    a = fr.w((62, 0, 0))
    pic.add(C.leader(67, 44.5, a[0] + 0.5, a[1] + 1.5), C.boxed(67, 44.5, "child's hands"))
    return pic


def head(x, y, r):
    """a child's head from the side; its face ends at x"""
    return (f'<circle cx="{x - r + 0.6:.2f}" cy="{y:.2f}" r="{r}" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{x + 0.2:.2f},{y - 0.6:.2f}q1.9,1.1 -0.2,2.2" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{x - 2 * r + 0.8:.2f},{y + 1.5:.2f}A{r},{r} 0 0 1 {x - 1.4:.2f},{y - 4.6:.2f}Q{x - 7:.2f},{y - 5:.2f} {x - 2 * r + 0.8:.2f},{y + 1.5:.2f}Z" fill="#5b4636" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<circle cx="{x - 2.6:.2f}" cy="{y - 0.9:.2f}" r="0.75" fill="{C.INK}"/><path d="M{x - 3.4:.2f},{y + 3.6:.2f}q1.4,0.9 2.6,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>')


def adult_face():
    """from the side: 30 cm between face and towers, to the picture's own scale"""
    sc = rig(books=False, table=False, tape=False, towers=False)[0]
    sc.put("tower0", at=(TX, 0, 0))              # one tower: from the side the second one stands exactly behind it
    for k in (-1, 1):
        sc.put(f"tape{k}", at=(TX, 0, 0))
    pic = C.Picture("adult-face", "The card with the towers, seen from the side. A child's face stays at least 30 cm away from the towers.", size=(82, 33), page=3, kind="inset", state=ALL, shows_answer=False,
                    hides="nothing: both towers are plain and stand still")
    fr = pic.scene(sc, (0, 90), region=(-292, -34, 215, 182), box=(1, 1, 80, 31), lw=0.3)
    y = fr.w((TX, TY, 120))[1]
    x1 = fr.w((TX, TY, 120))[0]
    x0 = x1 - 300 * fr.s
    pic.add(head(x0, y, 6.6), C.dim(x0 + 2.2, y, x1, y, "30 cm"))
    return pic


# ---------------------------------------------------------------- page 4: build it
def step1():
    sc, t = rig(books=False, tape=False)
    pic = C.Picture("step-1", "Step 1: two equal towers stand on the card, their flat fronts towards the child. They stand 11 cm from the near edge of the card and 9 cm apart.",
                    size=S3, page=4, kind="build", step=1, state=ALL, new=[("tower0", 2)], shows_answer=False, hides="nothing: the towers stand still")
    fr = pic.scene(sc, VIEW, crop=LOOK, lw=0.3)
    pic.add(line_dim(fr, (-I["gap"] / 2, TY - 7, 0), (I["gap"] / 2, TY - 7, 0), "9 cm", dy=-5.2), line_dim(fr, (-TX + 20, 0, 0), (-TX + 20, TY, 0), "11 cm", dx=9.6, dy=2.2))
    pic.arrow(fr, (-TX, TY, 128), (-TX, TY, I["bh"] + 3), "base of the left tower (set down on the card)", w=1.3, hs=3.6)
    return pic


def line_dim(fr, p, q, s, dx=0.0, dy=0.0, size=C.LAB):
    """a measured way that lies on the card: a line with two heads and its size beside it"""
    a, b = fr.w(p), fr.w(q)
    L = math.dist(a, b)
    d = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return f'<g transform="translate({a[0]:.2f},{a[1]:.2f}) rotate({d:.2f})">{span(0, L, 0, h=2.0, w=0.8)}</g>' + C.boxed((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, s, size)


def step2():
    sc, t = rig(books=False)
    pic = C.Picture("step-2", "Step 2: the left tower, closer. A piece of tape goes over each end of its base, behind the thin wall, down onto the card. A grown-up's hand holds the roof. The other tower is taped in the same way.",
                    size=S3, page=4, kind="build", step=2, state=ALL, new=[("tape1", 4)], no_new_parts_reason="only tape is added; no printed part", chips_at="right", shows_answer=False, hides="nothing: the towers stand still")
    fr = pic.scene(sc, VIEW, crop=((-TX + 12, 0, 174), 128), lw=0.32)
    x, y = fr.w((-TX - 8, TY + 8, H))
    pic.add(C.hand(x, y + 0.8, 0.85, 158, "pinch", cuff=C.GROWN))
    e = (-TX + 50, TY + 14, 0.8)
    X, Y = fr.w(e)
    pic.arrow(fr, (X, Y - 13), e, "tape on the end of the base", short=0.6, w=1.3, hs=3.6)
    pic.add(C.boxed(X, Y - 15.5, "tape"))
    return pic


def step3():
    sc, t = rig(gaps=(I["s"], 0.05))
    r = I["s"] / 2
    sc.put("pencil", at=(-CW / 2 - r, I["by"] - 28, -CZ + r), tilt=[("x", -90)])
    pic = C.Picture("step-3", "Step 3: a closed book lies flat on each side of the card. A pencil lies in the left gap, between the book and the card. Arrows push both books towards the card. The close-up shows the pencil: it lies along the edge of the card.",
                    size=S3, page=4, kind="build", step=3, state=ALL, new=[("cover", 2), ("pencil", 1)], no_new_parts_reason="two books and a pencil from home; no printed part", shows_answer=False, hides="nothing: the towers stand still")
    fr = pic.scene(sc, VIEW, crop=((8, 0, 143), 238), lw=0.3)
    zc = (11.8, 36.2)
    z = pic.zoom(fr, (-CW / 2, I["by"] - 4, 0), 32, zc, 10.6)
    for k, y, d in ((-1, 90, 40), (1, 30, 46)):
        w = fr.w((k * (CW / 2 + d), I["by"] + y, BH - CZ))
        v = fr.w((k * (CW / 2 + 2), I["by"] + y, BH - CZ))
        pic.arrow(fr, w, v, "book (pushed towards the card)", w=1.2, hs=3.2)
    return pic


def step4():
    s = SW
    sc, t = rig(s, s)
    for x in (-TX, TX):
        sc.put(tower(-s), at=(x, 0, 0), ghost=True)
    pic = C.Picture("step-4", "Step 4: the first shake. The child's hands hold the near edge and slide the card left and right between the books. The grown-up's hands lie flat on the books. Both plain towers swing left and right.",
                    size=(76, 50), page=4, kind="try", step=4, state=[tower(s)], shows_answer=False, hides="both towers are plain and swing alike")
    fr = pic.scene(sc, VIEW, crop=LOOK2, lw=0.3)
    child_hands(pic, fr, 0.85); grown_hands(pic, fr, 0.85)
    a = fr.w((0, 0, -CZ))
    pic.add(span(a[0] - 6, a[0] + 6, a[1] + 5.6, h=3.2, w=1.4))
    return pic


# ---------------------------------------------------------------- page 5
def step56(n):
    sc = C.Scene(P)
    sc.put("table", at=(0, -600, -CZ))
    sc.put("card")
    book(sc, -1); book(sc, 1)
    for x in (-TX, TX):
        sc.put("tower0", at=(x, 0, 0))
        for k in (-1, 1):
            sc.put(f"tape{k}", at=(x, 0, 0))
    strips(sc, TX, n)
    alt = {1: "Step 5: one paper strip is taped on the front of the right-hand tower, from low on the left to high on the right. A piece of tape holds each end. A grown-up's hand holds the roof from behind.",
           2: "Step 6: a second paper strip goes the other way, from low on the right to high on the left. The two strips make a cross. A grown-up's hand holds the roof from behind."}[n]
    pic = C.Picture(f"step-{4 + n}", alt, size=S, page=5, kind="build", step=4 + n, state=ALL, new=[("strip1", 1), ("tape1", 2)], no_new_parts_reason="a paper strip and tape; no printed part", shows_answer=False, hides="nothing: the towers stand still")
    fr = pic.scene(sc, VIEW, crop=((22, 0, 177), 254), lw=0.3)
    x2, y2 = fr.w((TX + 10, TY + 18, H - 3))
    behind(pic, fr, sc, x2, y2)
    if n == 1:
        pic.arrow(fr, fr.w((TX - 38, TY, 14)), fr.w((TX + 2, TY, 134)), "strip 1 (from low on the left to high on the right)", w=1.4, hs=4)
    else:
        pic.arrow(fr, fr.w((TX + 38, TY, 14)), fr.w((TX - 2, TY, 134)), "strip 2 (from low on the right to high on the left)", w=1.4, hs=4)
    return pic


def behind(pic, fr, sc, x, y):
    """a grown-up's hand whose fingers go behind the roof: the hand, then the roof's front drawn over it"""
    pic.add(C.hand(x, y, 0.8, 24, "flat", cuff=C.GROWN))
    top = C.Scene(P)
    top.put("tower0", at=(TX, 0, 0))
    for k in (-1, 1):
        top.put(f"tape{k}", at=(TX, 0, 0))
    strips(top, TX, sum(i.name.startswith("strip") for i in sc.items))
    m, q = 1.0 / fr.s, fr.region                  # a Frame widens its region by 1 mm of paper: take that off, so that both drawings lie exactly on top of each other
    pic.add(C.Frame(C.Proj(top, fr.P.view), (q[0] + m, q[1] + m, q[2] - m, q[3] - m), fr.box).draw(lw=0.3))


def guess(letter, amp, what):
    sc = C.Scene(P)
    sc.put("card")
    for x in (-TX, TX):
        sc.put("tower0", at=(x, 0, 0))
    strips(sc, TX, 2)
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: the tower with the paper cross swings {what} the plain one. Double arrows over the roofs show how wide.", size=(57, 37), page=5, kind="guess", state=ALL,
                    shows_answer=False, hides="three guesses, drawn alike; both towers stand still")
    fr = pic.scene(sc, (0, 0), region=(-160, -8, 160, 208), box=(1, 1, 55, 35), lw=0.3)
    for x, a in ((-TX, 42), (TX, amp)):
        swing(pic, fr, x, a, dz=14, h=2.6, w=1.0)
    c = fr.w((0, TY, 110))
    pic.add(C.text(c[0], c[1], "?", 9, weight=800))
    return pic


def step7():
    sc, t = rig(cross=2)
    pic = C.Picture("step-7", "Step 7: the second shake is about to start. The child's hands hold the near edge of the card, a double arrow shows the way it will slide. The grown-up's hands lie flat on the books. The right-hand tower has the paper cross. A question mark covers each roof.",
                    size=S, page=5, kind="try", step=7, state=ALL, shows_answer=False, hides="the moment before the card moves: both towers stand still, a question mark on each roof")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 110), 276), lw=0.3)
    child_hands(pic, fr, 0.85); grown_hands(pic, fr, 0.85)
    a = fr.w((0, 0, -CZ))
    pic.add(span(a[0] - 6, a[0] + 6, a[1] + 5.6, h=3.2, w=1.4))
    for x in (-TX, TX):
        p = fr.w((x, TY + 4, ZR + 2))
        pic.add(C.badge(p[0], p[1], "?", r=3.6, size=5.6, colour=C.INK))
    return pic


def step8():
    pic = C.Picture("step-8", "Step 8: two hands show how wide a roof swung. A ruler lies on the table between them, its 0 at the left hand. A question mark stands where the number will be.", size=S, page=5, kind="try", step=8, state=[], drawn=[],
                    shows_answer=False, hides="the ruler has no reading: a question mark stands for the number")
    k = 0.2 * 1.35
    x0, x1, y = 21.5, 67.0, 34
    pic.add(f'<rect x="0" y="0" width="{S[0]}" height="{S[1]}" fill="{TABLE}"/>')
    pic.add(f'<rect x="{x0 - 3}" y="{y}" width="{x1 - x0 + 6}" height="9" rx="0.8" fill="#f6dc8c" stroke="{C.INK}" stroke-width="0.5"/>')
    n = 12
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pic.add(f'<path d="M{x:.2f},{y}V{y + (4 if i % 5 == 0 else 2.4)}" stroke="{C.INK}" stroke-width="0.4"/>')
    pic.add(C.text(x0, y + 8, "0"))
    pic.add(span(x0, x1, 24, h=3, w=1.2), C.badge((x0 + x1) / 2, 24, "?", r=4.6, size=7, colour=C.INK))
    for x, a in ((x0, 180), (x1, 0)):
        pic.add(f'<path d="M{x:.2f},12V{y}" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.6 1.1"/>')
    pic.add(edge_hand(x0, 22, -1), edge_hand(x1, 22, 1))
    return pic


def edge_hand(x, y, k):
    """an open hand held upright, its palm at x; k = -1 left hand (palm to the right), 1 right hand"""
    s = C.SKIN_CHILD
    segs = [((3.6, 0), (3.2, -11), 3.0), ((4.6, 1), (4.6, -9), 2.6), ((5, 6), (4.2, 0), 5.4), ((4.2, 4), (1.2, -2.6), 2.2), ((5, 6), (10, 13), 5.0)]
    ln = lambda a, b, w, c: f'<path d="M{a[0]},{a[1]}L{b[0]},{b[1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    o = "".join(ln(a, b, w + 0.9, C.INK) for a, b, w in segs) + "".join(ln(a, b, w, s) for a, b, w in segs)
    o += f'<rect x="-2.6" y="-3.9" width="5.2" height="7.8" rx="1.2" transform="translate(10.9,14.3) rotate(54.5)" fill="{C.CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({k},1)">{o}</g>'


# ---------------------------------------------------------------- page 6
def answer():
    sc = C.Scene(P)
    sc.put("card")
    sc.put(tower(AMP), at=(-TX, 0, 0)); sc.put(tower(-AMP), at=(-TX, 0, 0), ghost=True)
    sc.put("tower0", at=(TX, 0, 0))
    strips(sc, TX, 2)
    pic = C.Picture("answer", "The second shake, an estimate. The plain tower swings far to the left and to the right, about 9 cm in all. The tower with the paper cross moves about 1 cm in all.", size=(76, 41), page=6, kind="science", state=["tower0"], shows_answer=True)
    fr = pic.scene(sc, (0, 0), region=(-172, -14, 172, 220), box=(22, 5, 53, 35))
    for x, a, s in ((-TX, AMP, "about 9 cm"), (TX, I["cross"] / 2, "about 1 cm")):
        c, y = swing(pic, fr, x, a, dz=10, h=2.6, w=1.0)
        pic.add(C.text(c, y - 2.6, s))
    pic.add(C.text(1.6, y - 2.6, "estimate:", anchor="start"))
    return pic


def science():
    """left: the plain tower leans and one line gets longer; right: a strip on that line pulls tight"""
    lean = 45.0
    sc = C.Scene(P)
    sc.put(tower(lean), at=(-76, 0, 0)); sc.put("tower0", at=(-76, 0, 0), ghost=True)
    sc.put("tower0", at=(98, 0, 0))
    strips(sc, 98, 2)
    next(i for i in sc.items if i.name == "strip1").colour = "#f2a593"
    pic = C.Picture("science", "Two towers from the front. Left: a plain tower leans to the right. The line from its low left corner to its high right corner gets longer, the other line gets shorter. "
                    "Right: a tower with the paper cross starts to lean to the right. The strip on the longer line pulls tight and holds the roof.", size=(76, 42), page=6, kind="science", state=["tower0"], shows_answer=True)
    fr = pic.scene(sc, (0, 0), region=(-150, -34, 170, 184), box=(1, 1, 74, 40))
    e = I["w"] / 2 - 7
    z0, z1 = I["bh"] / 2, ZR
    a, b = fr.w((-76 - e, TY, z0)), fr.w((-76 + e + lean, TY, z1 - 5))
    c, d = fr.w((-76 + e, TY, z0)), fr.w((-76 - e + lean, TY, z1 - 5))
    for p, q, w, da in ((a, b, 1.3, ""), (c, d, 0.7, ' stroke-dasharray="1.8 1.2"')):
        s = f'<path d="M{p[0]:.2f},{p[1]:.2f}L{q[0]:.2f},{q[1]:.2f}" stroke="{{}}" stroke-width="{{}}"{{}}/>'
        pic.add(s.format("#ffffff", w + 1, ""), s.format(C.CORAL if not da else C.INK, w, da))
    m = ((a[0] * 0.45 + b[0] * 0.55), (a[1] * 0.45 + b[1] * 0.55))
    pic.add(C.boxed(m[0], m[1], "longer"))
    m2 = (c[0] * 0.8 + d[0] * 0.2, c[1] * 0.8 + d[1] * 0.2)
    pic.add(C.boxed(m2[0] + 3, m2[1], "shorter"))
    p = fr.w((98 - 38, TY, ZR))
    pic.arrow(fr, (p[0] - 7, p[1]), p, "roof (it leans to the right)", w=1.4, hs=3.4)
    pic.add(C.text(p[0] - 4.2, p[1] + 5.6, "lean"))
    p = fr.w((-76 - 38, TY, ZR))
    pic.arrow(fr, (p[0] - 7, p[1]), p, "roof of the plain tower (it leans to the right)", w=1.4, hs=3.4)
    pic.add(C.text(p[0] - 4.2, p[1] + 5.6, "lean"))
    y = fr.w((0, TY, -22))[1]
    pic.add(C.text(fr.w((-76, 0, 0))[0], y, "plain: it leans"), C.text(fr.w((98, 0, 0))[0], y, "cross: it holds"))
    pic.pointer(fr, 69, 21.5, "tight", (98 + 9, TY - 0.5, z0 + (z1 - z0) * (0.5 + 9 / (2 * e))))
    return pic


def further():
    sc, pic = flick("further", "One finger pushes the roof of the plain tower 2 cm to the right. A dashed tower shows where it stood. The base is taped to the card.", (42, 37), 6, "try", "nothing: only the start of the next test")
    for k in (-1, 1):
        sc.put(f"tape{k}")
    fr = pic.scene(sc, (14, 12), box=(9, 6, 31, 30))
    x, y = fr.w((20 - 38, TY + 8, ZR))
    pic.add(C.hand(x - 0.6, y, 0.62, 172, "point"))
    a, b = fr.w((38, TY, H)), fr.w((58, TY, H))
    pic.add(f'<path d="M{a[0]:.2f},{a[1] - 0.6:.2f}V{a[1] - 4.4:.2f}M{b[0]:.2f},{b[1] - 0.6:.2f}V{b[1] - 4.4:.2f}" stroke="{C.INK}" stroke-width="0.4"/>', C.text(a[0] - 1.5, a[1] - 1.8, "2 cm", anchor="end"), span(a[0], b[0], a[1] - 3, h=1.6, w=0.7))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-test": adult_test, "adult-cut": adult_cut, "adult-place": adult_place, "adult-hands": adult_hands, "adult-face": adult_face,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": lambda: step56(1), "step-6": lambda: step56(2),
        "guess-a": lambda: guess("a", 42, "just as far as"), "guess-b": lambda: guess("b", 60, "even further than"), "guess-c": lambda: guess("c", 12, "much less than"),
        "step-7": step7, "step-8": step8, "answer": answer, "science": science, "further": further}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
