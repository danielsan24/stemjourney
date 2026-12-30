#!/usr/bin/env python3
"""The pictures of the card LO+5 "Push-Stick Logic Gates", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/LO+5/illustrations/make_figs.py [name ...]
World frame of the CAD: x to the right, y away from the child (the way of a push), z up. Every pose comes from the CAD's own
bar_pose() and slide_way(). Before page 6 no picture shows the bar with a stick pushed in, and a "?" card lies over the window
wherever the child is to read it.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (50, -12)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("LO+5")
M = P.cad("experiments/LO+5/cad/lo_plus_5.py")


def turned_bar():
    from build123d import Rot
    return Rot(0, 180, 0) * M.bar()       # used peg down; its top is at z = 0


I = P.num("nums", lambda: dict(fl=M.FLOOR, wh=M.WALL_H, ax=M.M.ARM_X, push=M.M.PUSH, gap=M.M.GAP, show=M.M.SHOW, bt=M.M.BAR_T, bh=M.M.BAR_HALF, gl=M.GUIDE_L, yf=M.Y_FRONT, yn=M.Y_NOSE,
                               yt=M.Y_TIP, ys=M.Y_SLIDE, yw=M.Y_WIN, far=M.Y_FAR, yl=M.Y_LIP, ph=M.PIECE_H, hw=M.HALF_W, hh=M.HEAD_H, ht=M.HEAD_T, deep=M.MARK_DEEP, st=M.SLIDE_T,
                               s0=M.SLOT_Y0, s1=M.SLOT_Y1, uh=M.U_HALF, ua=M.U_ARM, ud=M.M.U_DEEP, sh=M.STICK_H))
POSE = P.num("poses", lambda: {f"{p} {k}": (M.bar_pose(a, b) if p == "bar" else (0.0, M.Y_NOSE + max(a, b)), M.slide_way(p, a, b), a, b)
                               for p in ("bar", "u_piece") for k, (a, b) in M.STATES.items()})
P.add("tray", lambda: M.tray(), C.SKY, marks=[I["fl"] + I["wh"] - I["deep"], I["fl"] - I["deep"]], halo=C.PAPER)
P.add("stick", lambda: M.stick(), C.SUN, label="push stick")
P.add("slide", lambda: M.slide(), C.CORAL, label="window slide")
P.add("u_piece", lambda: M.u_piece(), C.LEAF, label="U-piece")
P.add("bar", turned_bar, C.PLUM)
P.add("bar_up", lambda: M.bar(), C.PLUM, id="bar", label="bar")
P.add("table", lambda: C.block(400, 400, 4), "#e9dcc6", id=None)
FL, AX = I["fl"], I["ax"]
S3 = (57.5, 50.5)                           # a step picture, three to a row


def machine(piece="u_piece", state="none", sc=None, sticks=True, slide=True, skip=()):
    """the posed tray: {name: item}"""
    sc = sc or C.Scene(P)
    (t, y), w, a, b = POSE[f"{piece or 'u_piece'} {state}"]
    o = {"tray": sc.put("tray")}
    if slide:
        o["slide"] = sc.put("slide", at=(0, I["ys"] + w, FL))
    if sticks:
        o["A"] = sc.put("stick", at=(-AX, I["gl"] + a, FL))
        o["B"] = sc.put("stick", at=(AX, I["gl"] + b, FL))
    if piece == "u_piece":
        o["u_piece"] = sc.put("u_piece", at=(0, y, FL))
    if piece == "bar":
        o["bar"] = sc.put("bar", at=(0, y, FL + I["ph"]), rz=t)
    return sc, o


def head(x, push=0.0, dz=0.6):
    """middle of a stick head's near face"""
    return (x, -(I["push"] + I["ht"]) + push, FL + I["hh"] * dz)


def cover(pic, fr, s="?", grow=0.0):
    """a white "?" card over the window and its channel: what it shows is for the child to find"""
    q = [fr.w((x, y, FL + 5)) for x, y in ((-15 - grow, I["yw"] - 11 - grow), (15 + grow, I["yw"] - 11 - grow), (15 + grow, I["yw"] + 25 + grow / 3), (-15 - grow, I["yw"] + 25 + grow / 3))]
    d = "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in q) + "Z"
    x, y = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
    k = min(9.5, 0.82 * (min(q[0][1], q[1][1]) - max(q[2][1], q[3][1])))        # the sign stays inside the card
    pic.add(f'<path d="{d}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>', C.text(x, y + k * 0.36, s, k, weight=900, colour=C.PLUM))
    return x, y


ALL_U = ["tray", "stick", "slide", "u_piece"]
ALL_B = ["tray", "stick", "slide", "bar"]



def tip(sc, deg=45.0):
    """tips the whole scene about the tray's near bottom edge, which stays on the table"""
    a = math.radians(deg)
    for it in sc.items:
        x, y, z = it.at
        y -= I["yf"]
        it.at = it.at * 0 + [x, I["yf"] + y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)]
        it.tilt = it.tilt + [("x", deg)]
    return sc


def tipped(x, y, z, deg=45.0):
    a = math.radians(deg)
    return (x, I["yf"] + (y - I["yf"]) * math.cos(a) - z * math.sin(a), (y - I["yf"]) * math.sin(a) + z * math.cos(a))


def two_fingers(a, b, s=1.0, cuff=C.CHILD):
    """thumb on point a, finger on point b, the hand below them"""
    skin = C.SKIN if cuff == C.GROWN else C.SKIN_CHILD
    mx, my = (a[0] + b[0]) / 2 + 1.5, max(a[1], b[1]) + 7.5 * s
    seg = [((mx - 1.5, my + 2), (mx + 1.5, my + 2), 11 * s), ((mx - 3, my), ((a[0] + mx) / 2 - 2, (a[1] + my) / 2 + 2.4), 4.6 * s), (((a[0] + mx) / 2 - 2, (a[1] + my) / 2 + 2.4), a, 3.8 * s),
           ((mx + 3, my), ((b[0] + mx) / 2 + 2, (b[1] + my) / 2 + 1.6), 4.2 * s), (((b[0] + mx) / 2 + 2, (b[1] + my) / 2 + 1.6), b, 3.4 * s)]
    ln = lambda p, q, w, c: f'<path d="M{p[0]:.2f},{p[1]:.2f}L{q[0]:.2f},{q[1]:.2f}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>'
    return (f'<rect x="{mx - 5.2 * s:.2f}" y="{my + 5 * s:.2f}" width="{10.4 * s:.2f}" height="12" rx="1.2" fill="{cuff}" stroke="{C.INK}" stroke-width="0.42"/>'
            + "".join(ln(p, q, w + 0.84, C.INK) for p, q, w in seg) + "".join(ln(p, q, w, skin) for p, q, w in seg))


# ---------------------------------------------------------------- page 1
def hero():
    sc, o = machine("u_piece")
    b = sc.put("bar_up", at=(74, 4, 0), rz=70)
    pic = C.Picture("hero", "The machine lies flat on the table. A blue tray holds two yellow push sticks in grooves A and B, a green U-piece and a red window slide. The window shows 0. "
                    "A child's finger is about to push stick A. A purple bar lies beside the tray.",
                    size=(182, 92), page=1, kind="cover", state=ALL_U + ["bar"], shows_answer=False, hides="everything is at home, the bar lies beside the tray")
    fr = pic.scene(sc, (50, -30), room=(1, 14, 1, 40))
    x, y = fr.w(head(-AX))
    pic.add(C.hand(x - 0.4, y + 1.2, 1.3, 205, "point"))
    pic.add(C.leader(26, 33, *fr.w((-8, I["yw"], FL + I["st"]))))
    pic.zoom(None, (0, I["yw"], FL + I["st"]), 15, (26, 33), 15, sc=sc, view=(90, 0))
    pic.add(C.boxed(26, 11, "the window shows 0"))
    for X, Y, n, at in ((24, 60, "U-piece", (-I["uh"] + 3, I["yn"] + 18, FL + I["ph"])), (24, 74, "push stick", (-AX, 6, FL + I["sh"])),
                        (158, 16, "tray", (I["hw"] - 1.5, 88, FL + I["wh"])), (165, 84, "bar", b.pt((-24, 0, I["ph"] - 0.6)))):
        pic.pointer(fr, X, Y, n, at)
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("tray", at=(0, 0, 0))
    sc.put("stick", at=(56, 112, 0)), sc.put("stick", at=(76, 112, 0))
    sc.put("slide", at=(122, 66, 0))
    sc.put("u_piece", at=(118, -4, 0))
    sc.put("bar_up", at=(118, -34, 0))
    pic = C.Picture("parts", "The six printed parts: one tray, two push sticks, one window slide, one U-piece and one bar with its peg up.", size=(98, 80), page=1, kind="bom",
                    state=["tray", "stick", "slide", "u_piece", "bar"], shows_answer=False)
    fr = pic.scene(sc, (62, 0), room=(2, 1, 0, 1), region=None)
    w = fr.w
    for t, x, y in (("1 tray", 0, 131), ("2 push sticks", 74, 131), ("1 window slide", 121, 107), ("1 U-piece", 118, 18), ("1 bar", 118, -18)):
        pic.add(C.boxed(w((x, 0, 0))[0], w((0, y, 0))[1], t))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_peel():
    sc = C.Scene(P)
    sc.put("tray")
    pic = C.Picture("adult-peel", "The empty tray from above. Pointers show where to peel: the two grooves, the long slot and the window slide's channel.", size=(82, 78), page=2, kind="inset",
                    state=["tray"], shows_answer=False, hides="nothing: only the tray")
    fr = pic.scene(sc, (90, 0), room=(0, 0, 0, 0))
    pic.pointer(fr, 13, 12, "channel", (-8, 100, FL))
    pic.pointer(fr, 69, 24, "long slot", (0, 50, 0))
    pic.pointer(fr, 11, 46, "groove", (-AX, 9, FL))
    pic.pointer(fr, 71, 46, "groove", (AX, 9, FL))
    return pic


def raised(pic, box=None, at=(0, 36, 57), half=100):
    """the tray tipped by 45 degrees, seen from its right side"""
    sc, o = machine("u_piece")
    tip(sc)
    sc.put("table", at=(0, 55, -4))
    fr = pic.scene(sc, (16, 62), crop=(at, half))
    pic.turn(fr, (I["hw"], I["yf"], 0), I["far"] - I["yf"], 2, 42.5, "tray.far edge", at=tipped(I["hw"], I["far"], 0), axis="x", w=1.4, hs=4)
    x, y = fr.w(tipped(I["hw"], I["far"], 0))
    g = fr.w((I["hw"], tipped(0, I["far"], 0)[1], 0))
    pic.add(C.dim(x, g[1], x, y + 1, "11 cm"))
    return sc, fr


def adult_fit():
    pic = C.Picture("adult-fit", "The tray with all its parts is tipped: its near edge stays on the table, its far edge is lifted about 11 cm. Everything has slid home, down to the near edge.",
                    size=(82, 66), page=2, kind="inset", state=ALL_U, shows_answer=False, hides="nothing: everything is at home")
    sc, fr = raised(pic, at=(0, 40, 46), half=114)
    pic.pointer(fr, 18, 14, "all slid home", tipped(-AX, -20, FL + I["sh"]))
    return pic


def adult_slot():
    sc, o = machine("bar", "none", slide=False, sticks=False)
    pic = C.Picture("adult-slot", "The bar lies in the tray, its peg down in the long slot. An arrow shows how it runs along the whole slot, away from the near end.", size=(82, 46), page=2, kind="inset",
                    state=["tray", "bar"], shows_answer=False, hides="no sticks and no window slide: only the fit")
    fr = pic.scene(sc, (40, -24), crop=((0, 56, 0), 66))
    pic.arrow(fr, (15, I["s0"] + 6, FL), (15, I["s1"] - 2, FL), "tray.far end of the long slot, beside it", w=1.5, hs=4.2)
    pic.pointer(fr, 13, 38, "peg down", (0, I["s0"], FL + I["ph"]))
    return pic


def adult_table():
    sc, o = machine("u_piece")
    for it in sc.items:
        it.move(dy=-34)
    P.add("table_top", lambda: C.block(400, 400, 4), "#e9dcc6", id=None)
    sc.put("table_top", at=(0, 20, -4))
    pic = C.Picture("adult-table", "Seen from above: the tray lies in the middle of a free piece of table, 40 cm wide and 40 cm deep. The child sits at the near edge, where the stick heads are.",
                    size=(82, 72), page=3, kind="inset", state=ALL_U, shows_answer=False, hides="nothing: everything is at home")
    fr = pic.scene(sc, (90, 0), room=(1, 14, 9, 1))
    a, b = fr.w((200, -180, 0)), fr.w((200, 220, 0))
    pic.add(C.dim(a[0] + 8, a[1], b[0] + 8, b[1], "40 cm"), C.dim(*fr.w((-200, 175, 0)), *fr.w((200, 175, 0)), "40 cm"), C.boxed(fr.w((0, 0, 0))[0], 66.6, "the child sits here"))
    return pic


def adult_pinch():
    sc, o = machine("u_piece")
    pic = C.Picture("adult-pinch", "The two pinch points on the tray. 1: between a stick's head and the tray. 2: between the pieces inside the tray.", size=(82, 72), page=3, kind="inset",
                    state=ALL_U, shows_answer=False, hides="nothing: everything is at home")
    fr = pic.scene(sc, VIEW, room=(0, 0, 0, 0))
    for n, X, Y, pts in (("1", 7, 60, [(-AX - 9, -14, FL)]), ("2", 7, 22, [(-9, I["yn"] + 17, FL)])):
        for q in pts:
            pic.add(C.leader(X, Y, *fr.w(q)))
        pic.add(C.badge(X, Y, n, r=3.6))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc, o = machine(None, slide=False, sticks=False)
    g = sc.put("slide", at=(0, I["ys"], 60))
    pic = C.Picture("step-1", "Step 1: the tray lies flat, A and B nearest to you. The window slide goes straight down into its channel, its round tip towards you. The close-up shows it in place.",
                    size=S3, page=4, kind="build", step=1, state=["tray", "slide"], new=[("tray", 1), ("slide", 1)], shows_answer=False, hides="nothing: no middle piece yet")
    fr = pic.scene(sc, VIEW, room=(0, 0, 0, 0))
    pic.arrow(fr, (0, I["yt"] + 1, 60), (0, I["yt"] + 1, FL), "tray.where the tip lies", w=1.4, hs=4)
    d, _ = machine(None, sticks=False)
    pic.zoom(None, (0, I["yw"] - 6, FL), 24, (46.5, 23), 9, sc=d, view=(90, 0))
    return pic


def step2():
    sc, o = machine(None, sticks=False)
    sc.put("stick", at=(-AX, I["gl"], FL))
    sc.put("stick", at=(AX, I["gl"], 46))
    pic = C.Picture("step-2", "Step 2: one push stick lies in groove A. The other goes straight down into groove B. The thick heads are nearest to you.",
                    size=S3, page=4, kind="build", step=2, state=["tray", "slide", "stick"], new=[("stick", 2)], shows_answer=False, hides="nothing: no middle piece yet")
    fr = pic.scene(sc, VIEW)
    pic.arrow(fr, (AX, -27, 44), (AX, -27, FL + 1), "tray.where head B lies", w=1.4, hs=4)
    pic.pointer(fr, 9.5, 44, "head", (-AX - 3, -I["push"] - 4, FL + I["hh"]))
    return pic


def step3():
    sc, o = machine(None)
    sc.put("u_piece", at=(0, I["yn"], 44))
    pic = C.Picture("step-3", "Step 3: the U-piece goes down between the sticks and the window slide. Its two arms point away from you.",
                    size=S3, page=4, kind="build", step=3, state=ALL_U, new=[("u_piece", 1)], shows_answer=False, hides="nothing: everything is at home")
    fr = pic.scene(sc, VIEW)
    pic.arrow(fr, (0, I["yn"], 44), (0, I["yn"], FL), "tray.yard", w=1.4, hs=4)
    return pic


def push(pic, piece, state, grown=False, right=0):
    sc, o = machine(piece, state)
    fr = pic.scene(sc, VIEW, room=(7, right, 8, 0))
    cover(pic, fr)
    x, y = fr.w((-I["hw"] + 14, I["far"], FL + I["wh"]))
    if grown:
        x, y = fr.w((I["hw"] - 16, I["far"], FL + I["wh"]))
    pic.add(C.hand(x, y - 1.6, 0.9, 62 if grown else 140, "flat", cuff=C.GROWN if grown else C.CHILD))
    return sc, o, fr


def step4():
    pic = C.Picture("step-4", "Step 4: one hand lies flat behind the far edge of the tray and holds it. A finger of the other hand has pushed stick A right in: its head touches the tray. "
                    "A card with a question mark covers the window.", size=S3, page=4, kind="try", step=4, state=ALL_U, omitted=["slide"], no_new_parts_reason="a push, no new part",
                    shows_answer=False, hides="the window: a '?' card")
    sc, o, fr = push(pic, "u_piece", "A")
    a, b = fr.w(head(-AX, I["push"]))
    pic.add(C.hand(a, b + 0.8, 0.95, 246, "point"))
    pic.arrow(fr, (-AX + 14, -34, FL), (-AX + 14, -7, FL), "stick A.head at the tray", w=1.4, hs=4)
    return pic


def step5():
    pic = C.Picture("step-5", "Step 5, seen from the side: the near edge of the tray stays on the table, the far edge is lifted about 11 cm. The sticks and the pieces have slid back towards the near edge.",
                    size=S3, page=4, kind="try", step=5, state=ALL_U, no_new_parts_reason="bringing everything home, no new part", shows_answer=False, hides="nothing: everything is at home")
    sc, fr = raised(pic)
    x, y = fr.w(tipped(-14, I["far"], FL + I["wh"]))
    pic.add(C.hand(x, y - 0.8, 0.95, 70, "flat"))
    return pic


def step6():
    pic = C.Picture("step-6", "Step 6: a child's thumb and finger have pushed sticks A and B right in together. A grown-up's hand holds the far edge of the tray. A card with a question mark covers the window.",
                    size=S3, page=4, kind="try", step=6, state=ALL_U, omitted=["slide"], no_new_parts_reason="a push, no new part", shows_answer=False, hides="the window: a '?' card")
    sc, o, fr = push(pic, "u_piece", "both", grown=True)
    a, b = fr.w(head(-AX, I["push"])), fr.w(head(AX, I["push"]))
    pic.add(two_fingers(a, b, 0.95))
    return pic


G3 = (57.5, 37)


def guess(n, alt, ways, s):
    sc, o = machine("bar", "none")
    pic = C.Picture(n, alt, size=G3, page=5, kind="guess", state=ALL_B, omitted=["slide"], shows_answer=False, hides="the bar is at rest in all three; the card over the window shows the guess")
    fr = pic.scene(sc, VIEW, box=(9, 1.2, 42, 28))
    cover(pic, fr, s, grow=5)
    pic.add(C.tick_box(3, 27.2, 6.8))
    for x in ways:
        pic.arrow(fr, (x, -70, FL + 7), head(x), "stick head", w=1.4, hs=3.6)
    return pic


def guess_a():
    return guess("guess-a", "Guess A: an arrow pushes one stick only, and the card over the window says 1.", (-AX,), "1")


def guess_b():
    return guess("guess-b", "Guess B: two arrows push both sticks, and the card over the window says 1.", (-AX, AX), "1")


def guess_c():
    return guess("guess-c", "Guess C: two arrows push both sticks, and the card over the window says 0.", (-AX, AX), "0")


S2 = (88.5, 52.5)


def step8():
    sc, o = machine(None)
    sc.put("bar", at=(0, I["s0"], 46 + I["ph"]))
    sc.put("u_piece", at=(102, -34, 0))
    pic = C.Picture("step-8", "Step 8: the U-piece lies beside the tray. The bar goes straight down between the sticks and the window slide. The close-up shows the peg under the bar: it goes into the long slot.",
                    size=S2, page=5, kind="build", step=8, state=ALL_B + ["u_piece"], new=[("bar", 1)], shows_answer=False, hides="the bar is not in yet")
    fr = pic.scene(sc, VIEW, room=(0, 0, 0, 0))
    pic.arrow(fr, (0, I["s0"], 46), (0, I["s0"], FL), "tray.long slot", w=1.4, hs=4)
    d = C.Scene(P)
    d.put("bar")
    pic.zoom(None, (0, 0, -I["ph"]), 13, (73, 15), 11.5, sc=d, view=(-28, -24))
    pic.add(C.boxed(73, 30.5, "peg down"))
    return pic


def step9():
    pic = C.Picture("step-9", "Step 9: the bar lies in the tray, everything is at home. One hand holds the far edge of the tray, a finger starts to push stick A. A card with a question mark covers the window. Beside it a table with four empty boxes: nothing, only A, only B, A and B.",
                    size=S2, page=5, kind="try", step=9, state=ALL_B, omitted=["slide"], no_new_parts_reason="the four pushes, no new part", shows_answer=False,
                    hides="the bar is still at rest; the window: a '?' card")
    sc, o, fr = push(pic, "bar", "none", right=30)
    a, b = fr.w(head(-AX))
    pic.add(C.hand(a, b + 0.8, 0.95, 246, "point"))
    pic.arrow(fr, (-AX + 14, -34, FL), (-AX + 14, -7, FL), "where head A stops", w=1.4, hs=4)
    pic.add(C.text(60, 7.6, "sticks in"), C.text(78.6, 7.6, "window"))
    for i, t in enumerate(("nothing", "only A", "only B", "A and B")):
        y = 15 + 10.6 * i
        pic.add(C.text(60, y + 1.6, t, 4.4), C.tick_box(74.2, y - 4.4, 8.8))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "The bar in the tray, four times. Nothing pushed in: the window shows 0. Only A in: the bar leans, 0. Only B in: the bar leans the other way, 0. A and B in: the bar has gone all the way, 1.",
                    size=(182, 44), page=6, kind="science", state=ALL_B, shows_answer=True)
    for i, (k, t) in enumerate((("none", "nothing"), ("A", "only A"), ("B", "only B"), ("both", "A and B"))):
        x = 1.5 + i * 45
        sc, o = machine("bar", k)
        pic.scene(sc, (90, 0), box=(x + 1, 9.5, 33, 33), crop=((0, 66, 0), 43))
        pic.add(C.boxed(x + 16.5, 5.6, t))
        w = POSE[f"bar {k}"][1]
        on = w > I["show"] / 2
        pic.add(C.badge(x + 39, 26, "1" if on else "0", r=5, size=7.6, colour=C.LEAF if on else C.INK))
    return pic


def science(n, alt, piece, mm):
    pic = C.Picture(n, alt, size=(84.4, 43.5), page=6, kind="science", state=["tray", "stick", "slide", piece], shows_answer=True)
    sc, o = machine(piece, "A")
    y0 = I["yn"] + I["bt"]
    fr = pic.scene(sc, (90, 0), crop=((24, 64, 0), 71))
    y1 = POSE[f"{piece} A"][0][1] + (I["bt"] if piece == "u_piece" else I["bt"] / 2 / math.cos(math.radians(POSE[f"{piece} A"][0][0])))
    a, b = fr.w((0, y0, 20)), fr.w((0, y1, 20))
    X = fr.w((50, 0, 0))[0]
    for q in (a, b):
        pic.add(f'<path d="M{fr.w((-40, 0, 0))[0]:.2f},{q[1]:.2f}H{X + 1.5:.2f}" stroke="#ffffff" stroke-width="1.1"/><path d="M{fr.w((-40, 0, 0))[0]:.2f},{q[1]:.2f}H{X + 1.5:.2f}" stroke="{C.INK}" stroke-width="0.45" stroke-dasharray="1.4 1"/>')
    pic.add(C.dim(X, a[1], X, b[1], ""), C.boxed(X + 9.4, (a[1] + b[1]) / 2, mm), C.text(X + 2.5, a[1] + 4.6, "start", anchor="start"))
    if piece == "bar":
        pic.pointer(fr, X + 9.4, 9, "a gap", (0, y1 + 1.4, FL))
    return pic


def science_u():
    return science("science-u", "Seen from above: only stick A is in. The U-piece has stayed straight, its middle has gone 28 mm and has pushed the window slide on to 1.", "u_piece", "28 mm")


def science_bar():
    return science("science-bar", "Seen from above: only stick A is in. The bar leans, its middle has gone about 14 mm. There is still a gap in front of the window slide, and the window shows 0.", "bar", "14 mm")


def rules():
    """two everyday rules, each with a line to write the piece on"""
    pic = C.Picture("rules", "Two cards to fill in. A bell: it rings if someone presses the front button or the back button. A box with a lock: it opens with the key and the code. Under each: piece, and a line to write on.",
                    size=(176, 20.6), frame=False, page=6, kind="inset", state=[], shows_answer=False, hides="the piece each rule needs")
    k = f'stroke="{C.INK}" stroke-width="0.5" stroke-linejoin="round" stroke-linecap="round"'
    for x, w, a, b in ((0.4, 93, "The bell rings if someone presses the", "front button or the back button."), (96, 79.6, "The box opens with", "the key and the code.")):
        pic.add(f'<rect x="{x}" y="0.4" width="{w}" height="19.8" rx="2.2" fill="#ffffff" {k}/>', C.text(x + 19, 5.8, a, 4.0, anchor="start"), C.text(x + 19, 10.8, b, 4.0, anchor="start"),
                C.text(x + 19, 17, "piece:", 4.0, anchor="start"), f'<path d="M{x + 32},17.6H{x + w - 5}" {k}/>')
    pic.add(f'<path d="M9.7,4.2a5,5 0 0 1 5,5v3l1.8,2.6h-13.6l1.8,-2.6v-3a5,5 0 0 1 5,-5Z" fill="{C.SUN}" {k}/>', f'<circle cx="9.7" cy="16.4" r="1.6" fill="{C.SUN}" {k}/>', f'<circle cx="9.7" cy="3.4" r="0.9" fill="{C.SUN}" {k}/>')
    pic.add(f'<rect x="99" y="6.8" width="13" height="10.4" rx="1" fill="{C.CORAL}" {k}/>', f'<path d="M99,6.8l1.6,-3.4h9.8l1.6,3.4Z" fill="{C.CORAL}" {k}/>', f'<circle cx="105.5" cy="10.8" r="1.3" fill="{C.INK}"/>', f'<path d="M105.5,10.8v3.4" {k}/>')
    return pic


FNS = [hero, parts, adult_peel, adult_fit, adult_slot, adult_table, adult_pinch, step1, step2, step3, step4, step5, step6, guess_a, guess_b, guess_c, step8, step9, answer, science_u, science_bar, rules]

if __name__ == "__main__":
    for f in FNS:
        n = f.__name__.replace("_", "-")
        n = n.replace("step", "step-") if n.startswith("step") else n
        if ONLY and n not in ONLY:
            continue
        f().save(man)
    man.write()
