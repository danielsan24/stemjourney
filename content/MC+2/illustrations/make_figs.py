#!/usr/bin/env python3
"""The pictures of the card MC+2 "Turn It, Slide It", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MC+2/illustrations/make_figs.py [name ...]
Bar states: s = mm the bar has slid from its 0 stop (it moves to the left). Before page 6 the bar stands at 0, or 34 mm short
of the stop in steps 1 and 2; step 8 shows the true reading after one turn, its number covered by a "?".
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (48, -18)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MC+2")
M = P.cad("experiments/MC+2/cad/mc_plus_2.py")
P.cad("experiments/MC-1/cad/mc_1.py")


def arrow30():
    r0, r1, hw, sw = M.g.arrow_dims(30)
    m = r0 + (r1 - r0) * 0.55
    return [(r0, -sw), (m, -sw), (m, -hw), (r1, 0), (m, hw), (m, sw), (r0, sw)]


I = P.num("nums", lambda: dict(
    top=M.TOP, bt=M.BAR_T, gt=M.g.GEAR_T, ht=M.g.PIN_HEAD_T, hh=M.HANDLE_T, tr=M.TRAVEL, h15=M.HOLE15, h30=M.HOLE30, gd=M.GUIDES,
    kr=M.KNOB_R, bkr=M.BIG_KNOB_R, bl=M.g.CRANK_BODY_L, seat=M.g.crank_seat(), md=M.MARK_D, ld=M.g.LABEL_DEPTH, sd=M.g.SIZE_MARK_D,
    ad=M.ARROW_D, yb=M.Y_BACK, fd=M.FRONT_D, a15=M.arrow_points(), a30=arrow30(), pitch=M.PITCH, back=M.BOARD_Y0 + M.BOARD_D,
    num=[M.number_pos(k * 30) for k in range(5)]))
TOP, ONE = I["top"], 15 * I["pitch"]      # ONE: the slide of one turn, 94.2 mm
S15, S30 = 150.0, 90.0                    # directions of the two start triangles


def pin():
    from build123d import Pos, Rot
    return Rot(0, 90, 0) * Pos(0, 0, -M.g.PIN_FLAT) * M.g.pin("M")


def knob():
    from build123d import Rot
    return Rot(180, 0, 0) * M.g.crank()


P.add("board", lambda: M.board(), C.SKY, marks=[TOP - I["ld"]], halo=C.PAPER)
P.add("bar", lambda: M.bar(), C.SUN, marks=[I["bt"] - I["md"], ("-y", I["yb"] + I["fd"])])
P.add("handle", lambda: M.handle(), C.GREY, marks=[I["hh"] - I["ad"]])
P.add("gear15", lambda: M.gear(15), C.CORAL, marks=[I["gt"] - I["ld"]], decals=[([(x, y, I["gt"]) for x, y in I["a15"]], C.PAPER)], label="small gear")
P.add("gear30", lambda: M.gear(30), C.LEAF, marks=[I["gt"] - I["ld"]], decals=[([(x, y, I["gt"]) for x, y in I["a30"]], C.PAPER)], label="big gear")
P.add("pin", pin, C.PLUM, marks=[-I["sd"]], id="pin_M")
P.add("knob", knob, C.PLUM, marks=[-I["sd"]], id="crank")


# ---------------------------------------------------------------- the device, posed with the CAD's own numbers
def guide(sc, i, lift=0):
    x, y = I["gd"][i]
    return sc.put("pin", at=(x, y, TOP + I["bt"] + I["ht"] + lift), rz=90)


def bar(sc, s=0, dy=0, dz=0, **k):
    return sc.put("bar", at=(I["tr"] / 2 - s, dy, TOP + dz), **k)


def gear(sc, z, rot, lift=0, **k):
    """a gear on its pin, over its hole"""
    x, y = I["h15"] if z == 15 else I["h30"]
    return (sc.put(f"gear{z}", at=(x, y, TOP + lift), rz=rot, **k), sc.put("pin", at=(x, y, TOP + I["gt"] + I["ht"] + lift), rz=90, **k))


def handle(sc, rot, lift=0, klift=0):
    x, y = I["h15"]
    a = math.radians(rot + 180)
    return (sc.put("handle", at=(x, y, TOP + I["gt"] + lift), rz=rot),
            sc.put("knob", at=(x + I["kr"] * math.cos(a), y + I["kr"] * math.sin(a), TOP + I["gt"] + I["hh"] + I["bl"] + I["seat"] + lift + klift)))


def big_knob(sc, rot, lift=0):
    x, y = I["h30"]
    a = math.radians(rot - 90)
    return sc.put("knob", at=(x + I["bkr"] * math.cos(a), y + I["bkr"] * math.sin(a), TOP + I["gt"] + I["bl"] + I["seat"] + lift))


def base(s=0, pins=2):
    sc = C.Scene(P)
    b = sc.put("board")
    r = bar(sc, s)
    for i in range(pins):
        guide(sc, i)
    return sc, b, r


def ring(x, y, r, col=C.INK):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="#ffffff" stroke-width="1.8"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="{col}" stroke-width="0.8"/>')


ALL = ["board", "bar", "pin", "gear15", "handle", "knob"]
S = (88.5, 41)                              # a step picture, two to a row


# ---------------------------------------------------------------- page 1
def hero():
    sc, b, r = base()
    gear(sc, 15, S15)
    h, k = handle(sc, S15)
    pic = C.Picture("hero", "The finished machine: a small red gear with a handle and a knob on a blue board. Its teeth touch the teeth of a long yellow bar, "
                    "which stands at 0. A child's hand is on the knob. A grown-up's hand holds the back edge of the board.",
                    size=(182, 80), page=1, kind="cover", state=ALL, shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, (40, -18), room=(6, 0, 0, 0))
    x, y = fr.w(k.pt((0, 0, 0)))
    gx, gy = fr.w((-30, I["back"], TOP))
    pic.add(C.hand(gx, gy, 1.35, 115, "flat", cuff=C.GROWN), C.hand(x, y + 3, 1.5, 28, "pinch"))
    return pic


def parts():
    sc = C.Scene(P)
    b = sc.put("board")
    r = bar(sc, 0, dz=34)
    qs = [guide(sc, i, 64) for i in (0, 1)]
    for q in qs:
        sc.line((q.at[0], q.at[1], TOP), q.pt((0, 0, -30.5)))
    x, y = I["h15"]
    g, p = gear(sc, 15, 175, 98)
    h, k = handle(sc, 175, 124, 24)
    sc.line((x, y, TOP), (x, y, p.at[2] - 30.5))
    sc.line((x, y, p.at[2] + 5.5), (x, y, h.at[2] - 0.5))
    sc.line((k.at[0], k.at[1], h.at[2] + I["hh"]), (k.at[0], k.at[1], k.pt((0, 0, -32))[2]))
    pic = C.Picture("parts", "The parts above their places: board, bar, 3 pins, small gear, handle and knob. Beside them lies the big gear, for ages 9 to 12.",
                    size=(98, 78), page=1, kind="bom", state=ALL + ["gear30"], new=[], shows_answer=False)
    fr = pic.scene(sc, (32, -8), room=(0, 1, 0, 1))
    s2 = C.Scene(P)
    big = s2.put("gear30", at=(0, 0, 0), rz=200)
    q = C.Proj(s2, (32, -8))
    x0, y0, x1, y1 = q.bounds()
    w, hh = (x1 - x0) * fr.s, (y1 - y0) * fr.s
    f2 = pic.scene(s2, (32, -8), box=(95 - w, 76 - hh, w, hh))
    for t, X, Y, w in (("board", 10, 71, (-55, -37, TOP - 2)), ("bar", 88, 27, (131, -19, TOP + 34 + 5.2)), ("3 pins", 11, 46, (qs[0].at[0] - 2, qs[0].at[1] - 2.7, qs[0].at[2] - 13)),
                       ("small gear", 15, 31, g.pt((8, 8.5, 6))), ("handle", 17, 19, h.pt((11, 5.6, 2.5))), ("knob", 60, 8, k.pt((1.5, -5.8, -9))),
                       ):
        pic.pointer(fr, X, Y, t, w)
    pic.pointer(f2, 53, 73, "big gear (9–12)", big.pt((29, 3, 6)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_knob():
    sc = C.Scene(P)
    h = sc.put("handle", at=(0, 0, 0), rz=180)
    k = sc.put("knob", at=(I["kr"], 0, I["hh"] + I["bl"] + I["seat"] + 34))
    pic = C.Picture("adult-knob", "The knob, thin peg down, goes into the small round hole of the handle.", size=(82, 36), page=2, kind="inset",
                    state=["handle", "knob"], shows_answer=False, hides="nothing: no bar")
    fr = pic.scene(sc, (35, -20), room=(0, 30, 0, 0))
    pic.arrow(fr, k.pt((0, 0, -37)), (I["kr"], 0, I["hh"]), "handle.small round hole")
    pic.pointer(fr, 68, 10, "knob", k.pt((1.5, -5.8, -10)))
    pic.pointer(fr, 66, 29, "handle", (12, -6.3, 2.5))
    return pic


def adult_big():
    sc, b, r = base()
    g, p = gear(sc, 30, S30)
    k = big_knob(sc, S30)
    pic = C.Picture("adult-big", "The big gear on its pin in hole 30. Its arrow points at triangle 30 and the knob stands in the gear's own hole. The bar is at 0.",
                    size=(82, 46), page=2, kind="inset", state=["board", "bar", "pin", "gear30", "knob"], shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((6, 35, TOP), 70))
    pic.pointer(fr, 68, 9, "knob", k.pt((1, -5.9, -9)))
    return pic


def adult_table():
    sc, b, r = base()
    gear(sc, 15, S15)
    handle(sc, S15)
    pic = C.Picture("adult-table", "The machine from above in the middle of a clear strip of table, 40 cm from side to side. The pointer is on the child's side.",
                    size=(82, 37), page=3, kind="inset", state=ALL, shows_answer=False, hides="the bar stands at 0")
    W = 76.0
    k = W / 400.0
    fr = pic.scene(sc, (90, 0), region=(-200, -58, 200, 90), box=(3, 2, W, 148 * k))
    fr_l, fr_r = fr.w((-200, 0, 0))[0], fr.w((200, 0, 0))[0]
    pic.add(C.dim(fr_l, 28.7, fr_r, 28.7, "40 cm clear"), C.text(41, 35.0, "child sits here"))
    pic.add(f'<path d="M{fr_l:.2f},3.5V29.5M{fr_r:.2f},3.5V29.5" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.4 1.1"/>')
    return pic


def adult_hold():
    sc, b, r = base()
    gear(sc, 15, S15)
    h, k = handle(sc, S15)
    pic = C.Picture("adult-hold", "Hold the board flat at its back edge, by triangle 30. Three pinch points are ringed: 1 where the gear meets the bar, 2 between the slot and a pin, 3 under the turning handle.",
                    size=(82, 52), page=3, kind="inset", state=ALL, shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((6, 29, TOP), 66))
    gx, gy = fr.w((-26, I["back"], TOP))
    pic.add(C.hand(gx, gy + 1, 1.0, 120, "flat", cuff=C.GROWN))
    for n, w, X, Y in (("1", (-5, 0, TOP + 5.6), 40, 47), ("2", (20, -11, TOP + 5), 76, 43), ("3", h.pt((14, 6, 1)), 8, 34)):
        a, c = fr.w(w)
        pic.add(ring(a, c, 2.6, C.CORAL))
        d = math.hypot(X - a, Y - c)
        pic.add(C.leader(X, Y, a + (X - a) / d * 2.6, c + (Y - c) / d * 2.6, dot=False), C.badge(X, Y, n))
    return pic


def adult_tail():
    sc, b, r = base()
    g, p = gear(sc, 15, S15)
    pic = C.Picture("adult-tail", "The board from below: the split tail of a pin sticks out of its hole. Two arrows squeeze its two tips together.",
                    size=(82, 46), page=3, kind="inset", state=["board", "bar", "pin", "gear15"], omitted=["bar", "gear15"], shows_answer=False, hides="the bar's marks are on the other side")
    fr = pic.scene(sc, (-38, 160), crop=((-2, 8, TOP - 8), 32))
    tip = p.pt((0, 0, -28.5))
    x, y = fr.w(tip)
    pic.arrow(fr, (x - 15, y), (x - 5.4, y), "pin_M.tail tip, left")
    pic.arrow(fr, (x + 15, y), (x + 5.4, y), "pin_M.tail tip, right")
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = C.Scene(P)
    b = sc.put("board")
    bar(sc, 34, dy=-36, dz=14)
    pic = C.Picture("step-1", "Step 1: the bar comes down onto the board, numbers up, its teeth towards 15 and 30. Two arrows go from its slot to the two guide holes.",
                    size=S, page=4, kind="build", step=1, state=["board", "bar"], new=[("board", 1), ("bar", 1)], chips_at="right", shows_answer=False, hides="nothing: the bar is not on the board yet")
    fr = pic.scene(sc, VIEW, crop=((6, 11, TOP), 100))
    for g in ("guide left", "guide right"):
        h = b.feat(g)
        pic.arrow(fr, (h[0], h[1] - 36, TOP + 19.2), h, "board." + g)
    return pic


def step2():
    sc, b, r = base(34, pins=1)
    q = guide(sc, 1, 44)
    h = b.feat("guide right")
    pic = C.Picture("step-2", "Step 2: a hand pushes the second pin down through the slot of the bar into the right guide hole. The flat side of its head is towards you. The first pin is in.",
                    size=S, page=4, kind="build", step=2, state=["board", "bar", "pin"], new=[("pin", 2)], shows_answer=False, hides="nothing: no gear yet")
    fr = pic.scene(sc, VIEW, crop=((4, 8, TOP + 8), 52))
    pic.arrow(fr, q.pt((0, 0, -31)), h, "board.guide right (through the slot)")
    x, y = fr.w(q.pt((0, 0, 0)))
    pic.add(C.hand(x + 1.5, y + 1.0, 1.0, 30, "pinch"), C.word(75, 25, "Click!"))
    pic.pointer(fr, 14, 35.5, "flat side", (I["gd"][0][0], I["gd"][0][1] - 2.7, TOP + I["bt"] + 1.6))
    return pic


def step3():
    sc, b, r = base(0)
    pic = C.Picture("step-3", "Step 3: the bar has slid to the right until it stopped. The close-up shows the pointer of the board at the 0 of the bar.",
                    size=S, page=4, kind="build", step=3, state=["board", "bar", "pin"], new=[], no_new_parts_reason="the bar slides; no part is added",
                    shows_answer=False, hides="the start: the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((33, 9, TOP), 84))
    pic.arrow(fr, (30, -35, TOP), (84, -35, TOP), "bar (along it, to the right)", w=1.5, hs=4.4)
    z = pic.zoom(fr, (0, -24.5, TOP + 3), 11, (74, 13.8), 12.5, view=(90, 0))
    return pic


def step4():
    sc = C.Scene(P)
    g = sc.put("gear15", at=(0, 0, 0), rz=S15)
    p = sc.put("pin", at=(0, 0, I["gt"] + I["ht"] + 44), rz=90)
    g2 = sc.put("gear15", at=(62, 0, 14), rz=S15)
    p2 = sc.put("pin", at=(62, 0, 14 + I["gt"] + I["ht"]), rz=90)
    pic = C.Picture("step-4", "Step 4: the third pin goes down through the small gear. Beside it, the finished pair: the gear sits up against the head of the pin.",
                    size=S, page=4, kind="build", step=4, state=["gear15", "pin"], new=[("gear15", 1), ("pin", 1)], shows_answer=False, hides="nothing: no board and no bar")
    fr = pic.scene(sc, (35, -18), room=(0, 0, 1, 0))
    pic.arrow(fr, p.pt((0, 0, -31)), (0, 0, I["gt"]), "gear15.hole")
    a, c = fr.w((25, 0, 14)), fr.w((38, 0, 14))
    pic.add(C.text((a[0] + c[0]) / 2, a[1], "=", 9))
    return pic


def step5():
    sc, b, r = base(0)
    g, p = gear(sc, 15, S15, 38)
    pic = C.Picture("step-5", "Step 5: the small gear on its pin comes down to hole 15. The close-up from above shows the white arrow of the gear pointing at triangle 15.",
                    size=S, page=4, kind="build", step=5, state=["board", "bar", "pin", "gear15"], new=[], no_new_parts_reason="the gear and pin put together in step 4", shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((8, 19, TOP + 13), 64))
    pic.arrow(fr, p.pt((0, 0, -31)), b.feat("hole 15"), "board.hole 15")
    z = C.Scene(P)
    z.put("board"); bar(z, 0); gear(z, 15, S15)
    at = (-19.5, 23, TOP + 3)
    pic.add(ring(*fr.w(at), 18 * fr.s))                     # no line to the close-up: it would cross the arrow and hole 15
    pic.zoom(None, at, 18, (72, 28), 14.5, sc=z, view=(90, 0))
    return pic


def step6():
    sc, b, r = base(0)
    g, p = gear(sc, 15, S15)
    h, k = handle(sc, S15, 21)
    pic = C.Picture("step-6", "Step 6: the handle with its knob comes down onto the small gear. The key under the handle goes into the arrow of the gear.",
                    size=S, page=4, kind="build", step=6, state=ALL, new=[("handle", 1), ("knob", 1)], shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((14, 16, TOP + 27), 70))
    a = math.radians(S15)
    w = (12 * math.cos(a), 15 + 12 * math.sin(a), TOP + I["gt"])
    pic.arrow(fr, (w[0], w[1], w[2] + 16), w, "gear15.arrow")
    z = C.Scene(P)
    gear(z, 15, S15)
    h2 = handle(z, S15, 11)[0]
    zf = pic.zoom(None, (w[0], w[1], w[2] + 6), 13, (72, 28.5), 14, sc=z, view=(24, -62), ring=False)
    km = (8.5 * math.cos(a) - 0.3, 15 + 8.5 * math.sin(a) + 0.5, w[2] + 7.3)      # the middle of the key, seen side on
    pic.pointer(zf, 53, 36, "key", (km[0] - 0.9 * math.cos(math.radians(60)), km[1] - 0.9 * math.sin(math.radians(60)), km[2]))
    return pic


def step7():
    sc, b, r = base(0)
    gear(sc, 15, S15)
    h, k = handle(sc, S15)
    pic = C.Picture("step-7", "Step 7: a child's hand turns the knob clockwise, once all the way round. A grown-up's hand holds the board flat at its back edge.",
                    size=(88.5, 48), page=5, kind="try", step=7, state=ALL, shows_answer=False, hides="the bar stands at 0; no result")
    fr = pic.scene(sc, VIEW, crop=((4, 27, TOP + 6), 66))
    a0 = S15 + 180
    pic.turn(fr, h.pt((0, 0, I["hh"])), 25, a0 - 38, a0 - 285, "once round (back to the knob)", w=1.5, hs=4.6)
    x, y = fr.w(k.pt((0, 0, 0)))
    gx, gy = fr.w((-26, I["back"], TOP))
    pic.add(C.hand(gx, gy + 1, 1.0, 120, "flat", cuff=C.GROWN), C.hand(x + 0.5, y + 1.5, 1.15, -14, "pinch"))
    return pic


def step8():
    sc, b, r = base(ONE)
    pic = C.Picture("step-8", "Step 8: an eye looks straight down at the pointer of the board and at the mark of the bar beside it. The number is covered by a question mark.",
                    size=(88.5, 48), page=5, kind="try", step=8, state=ALL, omitted=["gear15", "handle", "knob", "pin"], shows_answer=False,
                    hides="the number at the pointer is covered by a question mark; the other numbers are outside the picture")
    fr = pic.scene(sc, (90, 0), crop=((0, -21, TOP + 3), 22))
    tip = b.feat("pointer: tip")
    x, y = fr.w((0, -24.2, TOP + 5.2))
    n = fr.w((90 - ONE, I["num"][3][1], TOP + 5.2))          # the number 3 stands this far left of the pointer
    pic.add(C.boxed(n[0], n[1] + 1.0, "?", size=7.5))
    pic.add(C.eye(x, 8, 1.7))
    pic.pointer(fr, 71, 43, "pointer", (0.4, -31, TOP))
    return pic


def guess(letter, lo, hi):
    """the bar from above, its numbers under it; the arrow starts at 0 and ends inside the framed stretch"""
    names = {"a": "A: the arrow from 0 ends before 1.", "b": "B: the arrow from 0 ends between 1 and 2.", "c": "C: the arrow from 0 ends somewhere after 2."}
    sc = C.Scene(P)
    sc.put("bar")
    pic = C.Picture("guess-" + letter, "Guess " + names[letter], size=(57, 28), page=5, kind="guess", state=["bar"], shows_answer=False, hides="three guesses, drawn alike")
    fr = pic.scene(sc, (90, 0), box=(2, 10.5, 53, 9))
    X = [fr.w((I["num"][i][0], I["num"][i][1], 5.2))[0] for i in range(5)]
    b0, c = X[0] + (X[1] - X[0]) * lo, X[0] + (X[1] - X[0]) * hi
    m = (b0 + c) / 2
    pic.add(f'<rect x="{b0:.2f}" y="9.5" width="{c - b0:.2f}" height="11" rx="1.2" fill="none" stroke="{C.INK}" stroke-width="0.9"/>')
    pic.add(C.arrow(X[0], 5.6, m, 5.6, w=1.4, hs=min(4.0, m - X[0] - 0.6)), f'<path d="M{X[0]:.2f},2.6V8.8" stroke="{C.INK}" stroke-width="0.9"/>', C.text(m + 3.2, 7.6, "?", 5.6))
    pic.add(*[C.text(x, 25.6, str(i), 4.6) for i, x in enumerate(X)])
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sc, b, r = base(ONE)
    gear(sc, 15, S15)
    handle(sc, S15)
    pic = C.Picture("answer", "After one turn, seen from above: the bar has slid to the left. From its 0 to the pointer it is about 94 mm. The close-up shows the pointer a little past mark 3.",
                    size=(182, 38), page=6, kind="science", state=ALL, shows_answer=True)
    fr = pic.scene(sc, (90, 0), region=(-140, -43, 70, 36.5), box=(2, 1.5, 132, 36))
    y = fr.w((0, -24.2, TOP))[1]
    x0, x1 = fr.w((-ONE, 0, 0))[0], fr.w((0, 0, 0))[0]
    pic.add(C.dim(x0, y, x1, y, "about 94 mm", off=-6))
    at = (0, -22, TOP + 3)
    a, c = fr.w(at)
    q = 14 * fr.s
    pic.add(C.leader(158, 17, a + q * 0.75, c - q * 0.66, dot=False), ring(a, c, q))      # above the bar's numbers
    pic.zoom(None, at, 14, (158, 19.5), 17.5, sc=sc, view=(90, 0))
    return pic


def science():
    sc = C.Scene(P)
    sc.put("board", marks=False); r = bar(sc, 0); guide(sc, 0); guide(sc, 1)
    gear(sc, 15, S15)
    pic = C.Picture("science", "The gear and the bar from above. The gear turns clockwise. Its tooth pushes a tooth of the bar to the left.",
                    size=(66, 32), page=6, kind="science", state=["board", "bar", "pin", "gear15"], shows_answer=True)
    fr = pic.scene(sc, (90, 0), crop=((3, 8, TOP + 3), 31))
    pic.turn(fr, (0, 15, TOP + 6), 9.6, 225, 158, "gear15 (turns clockwise)", w=1.5, hs=4.4)
    pic.arrow(fr, (24, -4.4, TOP + 5.2), (2, -4.4, TOP + 5.2), "bar (along it, to the left)", w=1.4, hs=3.8)
    pic.pointer(fr, 53, 16, "gear tooth", (0.3, 1.0, TOP + 6))
    pic.pointer(fr, 12.6, 17, "bar tooth", (-I["pitch"] / 2, -0.6, TOP + 5.2))
    return pic


def swap():
    sc, b, r = base()
    g, p = gear(sc, 30, S30)
    k = big_knob(sc, S30)
    pic = C.Picture("big-gear", "The big gear in hole 30, its arrow at triangle 30, the knob in the gear's own small round hole. A curved arrow shows half a turn, clockwise. A grown-up's hand holds the board at its back edge.",
                    size=(66, 47), page=6, kind="try", state=["board", "bar", "pin", "gear30", "knob"], shows_answer=False, hides="the bar stands at 0")
    fr = pic.scene(sc, VIEW, crop=((2, 27, TOP + 6), 60))
    pic.turn(fr, (0, 30, TOP + I["gt"]), 36, -14, -166, "half round", w=1.5, hs=4.6)
    gx, gy = fr.w((-28, I["back"], TOP))
    pic.add(C.hand(gx, gy + 1, 1.0, 120, "flat", cuff=C.GROWN))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-knob": adult_knob, "adult-big": adult_big, "adult-table": adult_table, "adult-hold": adult_hold,
        "adult-tail": adult_tail, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7,
        "step-8": step8, "guess-a": lambda: guess("a", 0, 1), "guess-b": lambda: guess("b", 1, 2), "guess-c": lambda: guess("c", 2, 4),
        "answer": answer, "science": science, "big-gear": swap}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
    man.write()
