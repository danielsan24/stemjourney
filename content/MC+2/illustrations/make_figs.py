#!/usr/bin/env python3
"""MC+2 technical figures (stage 3): parts tray (page 2), guess pictures (pages 6 and 10), parts strip and steps 1-6
(page 7), steps 7-14 (page 8), steps 15-22 (page 9), the empty bar strip (page 10), the contrast picture (page 11) and
the two science pictures (page 13). Writes illustrations/figures.json, then runs alt_text.py.

Every part is the CAD solid in the CAD's pose (cadfig.py). Arrow tips come from cad/features.json or from a posed part's own
named point; the gap from each tip to its target is recorded. Drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt.
No characters; a hand is cadfig.hand(): light blue cuff = the grown-up, light green cuff = the child.
Before page 11: the bar is at 0 (steps 1 to 3: 34 mm short of it, before any gear is there) or its marks at the pointer are covered; the small gear and the bar are never drawn meshed;
steps 8 to 11 and 15 to 16 are close-ups in which neither the hole's number nor the bar can be seen.

Run: .venv/bin/python content/MC+2/illustrations/make_figs.py [name ...]
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
I, TOP, LAB = C.I, C.TOP, C.LAB
ONLY = set(sys.argv[1:])
MAN = []
BG = "#f5f7f9"
GROWN, CHILD = "#9cc0e4", "#a8d8b9"       # sleeve cuffs of the two hands
IDS = {"gear15": "gear15", "gear30": "gear30", "pin": "pin_M", "knob": "crank", "board": "board", "bar": "bar", "handle": "handle"}
H15, H30 = I["h15"], I["h30"]
MID = (0.0, (H15[1] + H30[1]) / 2)
CLOSE = (40, -18)          # the slanted view of every close-up


def save(name, w, h, body, alt, frame=True, **man):
    if frame:
        body = C.clip(body, 0.3, 0.3, w - 0.6, h - 0.6, r=2.2, fill=BG)
    open(F(name), "w", encoding="utf-8").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": round(LAB * C.PT, 2)}
    e.update(man)
    for k in ("parts_in_state", "parts_drawn", "omitted_named_in_caption"):
        if k in e:
            e[k] = [IDS[x] for x in e[k]]
    MAN.append(e)


def gap(tip, Fr, xyz):
    x, y = Fr.w(xyz)
    return round(math.hypot(tip[0] - x, tip[1] - y), 2)


def new(*ids):
    return [{"id": IDS[i], "qty": q} for i, q in ids]


def tag(Fr, num, x, y, at="tip"):
    """the number of a hole in a white box, with a line to its triangle"""
    b = np_mid(C.feat("board", f"start {num}: tip"), C.feat("board", f"start {num}: middle"))
    return C.leader(x, y, *Fr.w(b)) + C.boxed(x, y, str(num))


def np_mid(a, b):
    return tuple((a + b) / 2)


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 44.0
    o = []

    def tile(x, y, w, h, name, qty):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{BG}" stroke="{C.INK}" stroke-width="0.45"/>')
        o.append(C.text(x + w / 2, y + h - 1.9, f"{name} ×{qty}", size=4.1, weight=800))

    def lab(x, y, s, tx, ty, anchor="middle", dy=1.0, dx=0):
        o.append(C.leader(x + dx, y + dy, tx, ty))
        o.append(C.text(x, y, s, anchor=anchor, weight=500))
    # board
    tile(0.3, 0.3, 54, 43.4, "board", 1)
    Fr = C.frame(C.board(), (1.8, 6.6, 32.6, 30.5))
    o.append(Fr.draw(lw=0.3))
    b = lambda n: C.feat("board", n)
    lab(36.4, 10.2, "triangle", *Fr.w(np_mid(b("start 30: tip"), b("start 30: middle"))), anchor="start", dx=-0.6, dy=-1.3)
    lab(36.4, 21.4, "guide", *Fr.w(b("guide right")), anchor="start", dx=-0.6, dy=1.0)
    o.append(C.text(36.4, 26.0, "holes", anchor="start", weight=500))
    lab(36.4, 34.6, "pointer", *Fr.w(np_mid(b("pointer: tip"), b("pointer: middle"))), anchor="start", dx=-0.6, dy=-1.3)
    # bar
    tile(56, 0.3, 60, 23.2, "bar", 1)
    it = C.bar(0)
    Fr = C.frame(it, (57.6, 5.6, 56.8, 11.8))
    o.append(Fr.draw(lw=0.3))
    lab(74, 4.6, "teeth", *Fr.w(it[0].pt((-20.75, 1.4, 5.2))), dy=0.7)
    lab(101, 4.6, "slot", *Fr.w(it[0].pt((41, -11, 5.2))), dy=0.7)
    # handle
    tile(56, 25, 32, 18.7, "handle", 1)
    it = [C.Item("handle")]
    Fr = C.frame(it, (57.4, 26.6, 15.6, 10.4), view=(14, -30))
    o.append(Fr.draw(lw=0.3))
    lab(75.6, 30.0, "point", *Fr.w((16.6, 0, 3.6)), anchor="start", dx=-0.5, dy=-1.3)
    lab(75.6, 35.8, "key", *Fr.w((10, -1.4, -3.4)), anchor="start", dx=-0.5, dy=-1.3)
    # pin: the flat side to the reader, tail tips down
    tile(89.7, 25, 26.3, 18.7, "pin", 3)
    it = [C.Item("pin", rz=90)]
    Fr = C.frame(it, (91.4, 26.0, 6, 12.6), view=(28, 14))
    o.append(Fr.draw(lw=0.3))
    lab(100.2, 30.2, "flat side", *Fr.w((0, -2.4, -9)), anchor="start", dx=-0.4, dy=-1.2)
    lab(100.2, 35.2, "tail tips", *Fr.w((0.8, 0, -28)), anchor="start", dx=-0.4, dy=-1.2)
    # small gear, knob, big gear
    tile(117.7, 0.3, 34.6, 23.2, "small gear", 1)
    Fr = C.frame([C.Item("gear15", rz=90)], (132, 2.6, 17, 14.8), view=(62, 0))
    o.append(Fr.draw(lw=0.3))
    lab(119.4, 6.4, "arrow", *Fr.w((-1, 11.6, 6)), anchor="start", dx=11.0, dy=-1.2)
    tile(117.7, 25, 34.6, 18.7, "knob", 1)
    Fr = C.frame([C.Item("knob")], (130, 26.2, 10, 12.2), view=(28, 0))
    o.append(Fr.draw(lw=0.3))
    tile(154, 0.3, 27.7, 43.4, "big gear", 1)
    Fr = C.frame([C.Item("gear30", rz=90)], (155.2, 9.5, 25.3, 24), view=(66, 0))
    o.append(Fr.draw(lw=0.3))
    lab(161, 5.6, "arrow", *Fr.w((0, 23, 6)), dx=2, dy=1.0)
    allp = ["board", "bar", "handle", "pin", "gear15", "gear30", "knob"]
    save("bom.svg", W, H, "".join(o), "The seven kinds of printed parts, each drawn alone with its number of pieces. Board: triangles, two guide holes and the "
         "pointer. Bar: a row of teeth on one side, a long slot, numbers 0 to 4. Handle: a point at one end, a key underneath. Three pins: a flat "
         "side, tail tips. Small gear and big gear, each with an arrow. Knob.", frame=False, page=2, kind="bom",
         parts_in_state=allp, parts_drawn=allp, new_parts=new(("board", 1), ("bar", 1), ("handle", 1), ("pin", 3), ("gear15", 1), ("gear30", 1), ("knob", 1)),
         arrows=[], shows_answer=False)


# ================================================================ guess pictures (pages 6 and 10)
CL = 14.5                  # one Coil (30 mm) in the guess pictures


def guess_body(k, W, H, y=None):
    y = y or H - 2.6
    x0 = 4.0
    o = "".join(C.coil(x0 + CL * i, y, CL) for i in range(4))
    o += f'<path d="M0,{y + 0.4:.2f} H{W}" stroke="{C.MIST}" stroke-width="0.4"/>'
    ya = y - 13.2
    o += f'<path d="M{x0:.2f},{ya - 2.6:.2f} V{y:.2f}" stroke="{C.INK}" stroke-width="0.5"/>'
    if k == "a":
        o += C.arrow(x0 + 1, ya, x0 + CL * 0.42, ya, w=1.5, hs=3.4, colour=C.PLUM)
    elif k == "b":
        o += C.arrow(x0 + 1, ya, x0 + CL, ya, w=1.5, hs=4.2, colour=C.PLUM)
    else:
        o += f'<path d="M{x0},{ya:.2f} H{W + 2}" stroke="{C.PLUM}" stroke-width="1.5"/>'
    return o


ALT_G = {"a": "Guess A, a little: a plain arrow, shorter than half a Coil, over a row of Coils.",
         "b": "Guess B, about one Coil: a plain arrow as long as one Coil, over a row of Coils.",
         "c": "Guess C, more than two Coils: a plain arrow over a row of Coils that goes on past the edge of the picture."}


def guesses():
    W, H = 54.0, 20.0
    for k in "abc":
        body = C.clip(guess_body(k, W, H), 0.3, 0.3, W - 0.6, H - 0.6, r=2.2)
        save(f"guess-{k}.svg", W, H, body, ALT_G[k], frame=False, page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
             shows_answer=False, hides="no bar, no pointer, no number; arrow C runs off the edge, so it states no length")
    W, H = 182.0, 27.0
    o = ""
    for i, (k, t) in enumerate((("a", "A: a little"), ("b", "B: about one Coil"), ("c", "C: more than two Coils"))):
        x = i * 63.5
        o += f'<g transform="translate({x:.2f},0)">' + C.clip(guess_body(k, 54, 19), 0.3, 0.3, 54.4, 18.4, r=2.2)
        o += C.tick_box(1.0, 20.4) + C.text(9.0, 25.0, t, anchor="start") + "</g>"
    save("tick-guess.svg", W, H, o, "The three guess pictures again, each with an empty box to tick. A: a little. B: about one Coil. C: more than two Coils.",
         frame=False, page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the same plain arrows as on page 6; no result")


# ================================================================ page 7: strip and steps 1 to 6 (56 x 44 mm)
def parts7():
    W, H = 182.0, 19.0
    o = [f'<rect x="0.3" y="0.3" width="{W - 0.6}" height="{H - 0.6}" rx="2.2" fill="{BG}" stroke="{C.INK}" stroke-width="0.45"/>']
    Fr = C.frame(C.board(), (3, 1.6, 22, 15.6))
    o += [Fr.draw(lw=0.25), C.text(25.6, 11, "board ×1", anchor="start", size=4.2)]
    Fr = C.frame(C.bar(0), (46.5, 3.4, 48, 12))
    o += [Fr.draw(lw=0.25), C.text(96, 11, "bar ×1", anchor="start", size=4.2)]
    for i in range(3):
        Fr = C.frame([C.Item("pin", rz=90)], (112 + 5.4 * i, 2.6, 5, 13.6), view=(28, 14))
        o.append(Fr.draw(lw=0.25))
    o.append(C.text(128.8, 11, "pin ×3", anchor="start", size=4.2))
    Fr = C.frame([C.Item("gear15", rz=90)], (147, 2.6, 14, 14), view=(62, 0))
    o += [Fr.draw(lw=0.25)]
    o += [C.text(163, 8.4, "small", anchor="start", size=4.2), C.text(163, 13.4, "gear ×1", anchor="start", size=4.2)]
    p = ["board", "bar", "pin", "gear15"]
    save("parts-7.svg", W, H, "".join(o), "Parts for this page: one board, one bar, three pins, one small gear.", frame=False, page=7, kind="inset",
         parts_in_state=p, parts_drawn=p, new_parts=new(("board", 1), ("bar", 1), ("pin", 3), ("gear15", 1)), arrows=[], shows_answer=False)


BW, BH = 56.0, 44.0
S0 = 34.0                  # steps 1 to 3: the bar lies anywhere on its slot, not yet at 0, so step 4 has something to move (step 4's dashed outline is the same place)


def chip_r(x1, y, q, name, col):
    """a chip that ends at x1"""
    w = C.chip(0, 0, q, name, col)[1]
    return C.chip(x1 - w, y, q, name, col)[0]


def near(P, s=0.345):
    """steps 2, 3 and 6: a little closer; the bar runs on out of the picture on the right"""
    y0 = C.region(P, only=lambda i: i.name == "board")[1]
    x0 = -69.0
    return C.Frame(P, (x0, y0 - 1.6 / s, x0 + BW / s, y0 - 1.6 / s + BH / s), (0, 0, BW, BH))


def step1():
    P = C.Proj(C.board() + C.bar(S0, dy=-50, dz=16, layer=20))
    Fr = C.Frame(P, C.region(P), (1.6, 7.6, BW - 3.2, BH - 9))
    o = Fr.draw()
    ar = []
    for g in ("guide left", "guide right"):
        h = C.feat("board", g)
        b = Fr.w((h[0], h[1] - 50, TOP + 16 + 5.2))
        t = Fr.w(h)
        tip = (t[0], t[1] + 0.8)
        o += C.arrow(b[0], b[1] - 0.2, *tip, w=0.9, hs=2.8)
        ar.append({"target": "board." + g, "tip_gap_mm": gap(tip, Fr, h)})
    o += tag(Fr, 15, 8.0, 4.6) + tag(Fr, 30, 24, 4.6)
    o += chip_r(BW - 1.8, 1.8, 1, "board", C.SKY) + chip_r(BW - 1.8, 7.6, 1, "bar", C.SUN)
    save("step-1.svg", BW, BH, o, "Step 1: the bar, numbers up and teeth towards the triangles 15 and 30, comes down onto the board. Two arrows go from its slot to the two guide holes. "
         "The board's pointer is nearest the reader.", page=7, kind="build", step="1", parts_in_state=["board", "bar"], parts_drawn=["board", "bar"],
         new_parts=new(("board", 1), ("bar", 1)), arrows=ar, shows_answer=False, hides="nothing: the bar is not on the board yet")


def guide_step(n):
    left = n == 2
    gx = I["guides"][0 if left else 1]
    lift = 50
    items = C.board() + C.bar(S0) + ([] if left else C.guides(1)) + C.pin(gx, I["bar_t"], lift=lift, base=20, whole=True)
    Fr = near(C.Proj(items))
    o = Fr.draw()
    t = Fr.w((gx[0], gx[1], TOP + I["bar_t"]))
    a = Fr.w((gx[0], gx[1], TOP + I["bar_t"] + lift - 28.0))
    o += C.arrow(a[0], a[1], t[0], t[1] + 0.4, w=1.0, hs=3.2)
    ar = [{"target": "board.guide " + ("left" if left else "right"), "tip_gap_mm": gap((t[0], t[1] + 0.4), Fr, (gx[0], gx[1], TOP + 5.2))}]
    o += C.chip(2.0, 2.0, 1, "pin", C.PLUM)[0]
    return Fr, o, ar


def head_zoom(cx, cy, r, i=0):
    """a guide pin's head from straight above, seated: the flat side of the head faces the reader"""
    gx = I["guides"][i]
    P = C.Proj(C.board() + C.bar(S0, marks=False) + C.pin(gx, I["bar_t"]), (90, 0))
    k = 9.4
    Fr = C.Frame(P, (gx[0] - k, gx[1] - k + 0.4, gx[0] + k, gx[1] + k + 0.4), (cx - r, cy - r, 2 * r, 2 * r))
    y = gx[1] - 2.6
    a, b = Fr.w((gx[0] - 5.4, y, TOP + 9)), Fr.w((gx[0] + 5.4, y, TOP + 9))
    return Fr, Fr.draw(lw=0.4) + f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.CORAL}" stroke-width="1.3" stroke-linecap="round"/>', ((a[0] + b[0]) / 2, a[1])


def step2():
    Fr, o, ar = guide_step(2)
    Fz, z, mid = head_zoom(43.6, 11.4, 9.4)
    o += C.zoom(43.6, 11.4, 9.4, z)
    o += C.leader(43.6, 23.0, mid[0], mid[1] + 0.6, dot=False) + C.boxed(43.6, 24.2, "flat side", size=LAB, colour=C.CORAL)
    save("step-2.svg", BW, BH, o, "Step 2: a pin, head up, comes down through the bar's slot into the left guide hole. The round picture shows the pin's head from above: its flat side is "
         "towards the pointer and the reader, so its letter reads the right way up.", page=7, kind="build", step="2", parts_in_state=["board", "bar", "pin"],
         parts_drawn=["board", "bar", "pin"], new_parts=new(("pin", 1)), arrows=ar, shows_answer=False, hides="nothing: the bar is not at 0 yet, and no gear is in the picture")


def step3():
    Fr, o, ar = guide_step(3)
    o += (f'<text x="42" y="14" transform="rotate(-8 42 14)" text-anchor="middle" font-family="{C.FONT}" font-size="7" font-weight="900" fill="{C.CORAL}">Click!</text>')
    save("step-3.svg", BW, BH, o, "Step 3: the second pin comes down through the slot into the right guide hole, its flat side towards the pointer. The first pin is already in. Click!",
         page=7, kind="build", step="3", parts_in_state=["board", "bar", "pin"], parts_drawn=["board", "bar", "pin"], new_parts=new(("pin", 1)), arrows=ar,
         shows_answer=False, hides="nothing: the bar is not at 0 yet, and no gear is in the picture")


def zero_zoom(cx, cy, r, k=10.5):
    """the bar at 0: mark 0 stands at the pointer, seen from straight above"""
    P = C.Proj(C.board() + C.bar(0), (90, 0))
    Fr = C.Frame(P, (-k, I["y_back"] - k - 0.4, k, I["y_back"] + k - 0.4), (cx - r, cy - r, 2 * r, 2 * r))
    return Fr, Fr.draw(lw=0.4)


def step4():
    P = C.Proj(C.state(0))
    r = C.region(P)
    Fr = C.Frame(P, r, (1.6, 14.0, BW - 3.2, BH - 15.4))
    o = Fr.draw()
    # where the bar was: a dashed outline at its left end
    G = C.Proj(C.bar(S0))
    from shapely.geometry import box
    e = P.p((-21.7, 0, TOP))[0]
    gs = G.recs[0]["sil"].intersection(box(-200, -200, e, 200))
    o += f'<path d="{Fr.d(gs)}" fill="{C.SUN}" fill-opacity="0.18" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.2 0.9"/>'
    a, b = Fr.w((72, 9, TOP + 5)), Fr.w((130, 9, TOP + 5))
    o += C.arrow(a[0], a[1], b[0], b[1], w=1.2, hs=3.8)
    Fz, z = zero_zoom(44.6, 11.4, 10.0)
    src = Fr.w((0, I["y_back"], TOP + 2))
    o += C.zoom(44.6, 11.4, 10.0, z, src=src)
    save("step-4.svg", BW, BH, o, "Step 4: the bar slides to the right, along its two pins, until it stops. The round picture shows the pointer at mark 0.", page=7, kind="build", step="4",
         parts_in_state=["board", "bar", "pin"], parts_drawn=["board", "bar", "pin"], new_parts=[], no_new_parts_reason="nothing new: the bar moves",
         arrows=[{"target": "bar.right end (end of the slide)", "tip_gap_mm": round(abs(Fr.w((141.7, 9, TOP + 5))[0] - b[0]) * 0.5, 2)}], shows_answer=False, hides="nothing: the bar is at 0")


def step5():
    v = (26, -20)
    pin = [C.Item("pin", rz=90)]
    it = [C.Item("pin", rz=90, layer=2), C.Item("gear15", at=(0, 0, -52), rz=150, layer=1)]
    Fr = C.frame(it, (4, 8.6, 22, 34), view=v, pad=0.5)
    o = Fr.draw()
    a, b = Fr.w((12.5, 0, -44)), Fr.w((12.5, 0, -12))
    o += C.arrow(a[0], a[1], b[0], b[1], w=1.2, hs=3.8)
    o += C.arrow(27.5, 26, 33.5, 26, w=0.9, hs=2.8, colour=C.MIST)
    it2 = [C.Item("pin", mesh="pin_below", rz=90, layer=0), C.Item("gear15", at=(0, 0, -9), rz=150, layer=1), C.Item("pin", mesh="pin_head", rz=90, layer=2)]
    F2 = C.Frame(C.Proj(it2, v), C.region(C.Proj(it2, v), 0.5), (35, 13, 19.5, 27))
    o += F2.draw()
    x = 2.0
    for q, n, c in ((1, "small gear", C.CORAL), (1, "pin", C.PLUM)):
        s, w = C.chip(x, 2.0, q, n, c)
        o += s
        x += w + 1.4
    t = Fr.w((12.5, 0, -9))
    save("step-5.svg", BW, BH, o, "Step 5: the small gear slides up the third pin from its tail, up against the head. Beside it: the gear on its pin, ready.", page=7, kind="build", step="5",
         parts_in_state=["gear15", "pin"], parts_drawn=["gear15", "pin"], new_parts=new(("gear15", 1), ("pin", 1)),
         arrows=[{"target": "pin.under the head", "tip_gap_mm": round(math.hypot(b[0] - t[0], b[1] - t[1]), 2)}], shows_answer=False)


def step6():
    gx, gy = 43.0, MID[1] + 1
    lift = 26
    Fr = near(C.Proj(C.state(0) + C.gear(15, (gx, gy), 120, lift=lift, layer=20)))
    o = Fr.draw()
    h = Fr.w((gx, gy, TOP + lift + 10))
    o += C.hand(h[0] + 0.3, h[1] - 0.6, 0.78, 48, "pinch", cuff=CHILD)
    for num, hole, x in ((15, H15, 9.0), (30, H30, 24.0)):
        t = Fr.w((hole[0], hole[1], TOP))
        o += C.leader(x, 5.0, *t)
        o += C.boxed(x, 5.0, f"{num} ?", colour=C.PLUM)
    save("step-6.svg", BW, BH, o, "Step 6: a hand holds the small gear on its pin over the board. The two gear holes are marked 15 and 30, each with a question mark of the same size. The bar is at 0.",
         page=7, kind="build", step="6", parts_in_state=["board", "bar", "pin", "gear15"], parts_drawn=["board", "bar", "pin", "gear15"], new_parts=[],
         no_new_parts_reason="nothing new: the gear on its pin comes from step 5",
         arrows=[{"target": "board.hole 15", "tip_gap_mm": 0.0}, {"target": "board.hole 30", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="which hole works: both holes drawn alike, the gear in neither")


# ================================================================ page 8 (42 x 31 mm)
TW, TH = 42.0, 31.0


def step7():
    W, H = TW, TH
    lift = 22
    at = (0, MID[1] - 14)          # in the air a little in front: seen from here the gear stands over both holes
    P = C.Proj(C.board() + C.gear(15, at, 120, lift=lift, layer=20))
    y0 = P.p((0, 8, TOP))[1]
    y1 = P.p((0, 80, TOP))[1]
    Fr = C.Frame(P, (-43, y0, 40, y1), (0, 0, W, H))
    Fr.oy = H
    o = Fr.draw()
    tip = Fr.w(C.Item("gear15", at=(at[0], at[1], TOP + lift), rz=120).pt((10.6, 0, 6)))       # the gear's own arrow, ringed; both dashed arrows leave from the ring
    RR = 2.5
    ring = "".join(f'<circle cx="{tip[0]:.2f}" cy="{tip[1]:.2f}" r="{RR}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in (("#ffffff", 1.6), (C.PLUM, 0.9)))
    ar = []
    for n in (15, 30):
        t3 = C.feat("board", f"start {n}: tip")
        t = Fr.w(t3)
        L = math.hypot(t[0] - tip[0], t[1] - tip[1])
        e = (t[0] - (t[0] - tip[0]) / L * 0.6, t[1] - (t[1] - tip[1]) / L * 0.6)
        o += C.arrow(tip[0] + (t[0] - tip[0]) / L * (RR + 0.9), tip[1] + (t[1] - tip[1]) / L * (RR + 0.9), *e, w=0.9, hs=2.6, colour=C.PLUM, dash="1.3 0.8")
        ar.append({"target": f"board.start {n}", "tip_gap_mm": gap(e, Fr, t3)})
    o += ring + C.boxed(tip[0] - 7.0, tip[1] - 5.4, "or", size=LAB, colour=C.PLUM)
    a, b = Fr.w(C.feat("board", "number 15")), Fr.w(C.feat("board", "number 30"))
    o += C.boxed(a[0] - 1.6, a[1] + 1.2, "15") + C.boxed(b[0] - 2.4, b[1] - 0.2, "30")
    save("step-7.svg", W, H, o, "Step 7: the small gear on its pin, held in the air over the board. A ring marks the gear's own arrow. Two dashed arrows of the same kind go from it to the triangles 15 and 30: point it at your number.",
         page=8, kind="try", step="7", parts_in_state=["board", "gear15", "pin"], parts_drawn=["board", "gear15", "pin"], arrows=ar, shows_answer=False,
         hides="both holes are under the gear; the bar is outside the picture")


def closeup(items, w, h, half, cy=0.0, el=33, centre=H30, dx=0.0):
    """a close-up round the gear, from the front: half = half width in mm"""
    P = C.Proj(items, (el, 0))
    x, y = P.p((centre[0], centre[1], TOP))
    hh = half * h / w
    return C.Frame(P, (x - half + dx, y - hh + cy, x + half + dx, y + hh + cy), (0, 0, w, h))


def down(Fr, xyz0, xyz1, **k):
    a, b = Fr.w(xyz0), Fr.w(xyz1)
    return C.arrow(a[0], a[1], b[0], b[1], **k), b


def click(x, y, s=5.4):
    return (f'<text x="{x}" y="{y}" transform="rotate(-8 {x} {y})" text-anchor="middle" font-family="{C.FONT}" font-size="{s}" font-weight="900" fill="{C.CORAL}" '
            f'stroke="#ffffff" stroke-width="0.9" paint-order="stroke" stroke-linejoin="round">Click!</text>')


def step8():
    lift = 23
    P = C.Proj(C.board() + C.gear(15, H30, 118, lift=lift, layer=20), (30, 0))
    h0 = P.p((0, H30[1], TOP))
    s = 0.70
    Fr = C.Frame(P, (h0[0] - 23, h0[1] - 5.2, h0[0] - 23 + TW / s, h0[1] - 5.2 + TH / s), (0, 0, TW, TH))
    o = Fr.draw()
    h = Fr.w((0, H30[1], TOP))
    e = Fr.w((0, H30[1], TOP + lift - 21))
    o += f'<path d="M{h[0]:.2f},{e[1]:.2f} L{h[0]:.2f},{h[1]:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
    o += C.arrow(34.0, 5.0, 34.0, 16.5, w=1.4, hs=4.4) + click(32.0, 25.0, 5.8)
    save("step-8.svg", TW, TH, o, "Step 8, close up: the gear's pin comes down into a hole of the board. Click! The hole's number is outside the picture.", page=8, kind="try", step="8",
         parts_in_state=["board", "gear15", "pin"], parts_drawn=["board", "gear15", "pin"], arrows=[{"target": "board.the chosen hole (beside it)", "tip_gap_mm": 1.5}],
         shows_answer=False, hides="which hole it is: number, triangle, the other hole and the bar are not in view")


def step9():
    rot, lift = 118, 19
    Fr = closeup(C.board() + C.gear(15, H30, rot) + C.handle(H30, rot, lift=lift, layer=30), TW, TH, 29.5, cy=12.4, dx=11)
    o = Fr.draw()
    hi = C.handle(H30, rot, lift=lift)[0]
    g = C.Item("gear15", at=(H30[0], H30[1], TOP), rz=rot)
    k, t = Fr.w(hi.pt((10.8, 0, -5))), Fr.w(g.pt((10.8, 0, 6)))
    o += C.arrow(k[0], k[1] + 0.3, t[0], t[1], w=1.0, hs=3.0, colour=C.INK)
    # the same handle seen level: its key hangs underneath
    P = C.Proj([C.Item("handle")], (6, -28))
    kx, ky = P.p((8.4, 0, -2.0))
    zr, k = 9.4, 13.0
    zf = C.Frame(P, (kx - k, ky - k + 1.5, kx + k, ky + k + 1.5), (TW - 1.2 - 2 * zr, TH - 1.2 - 2 * zr, 2 * zr, 2 * zr))
    zx, zy = TW - 1.2 - zr, TH - 1.2 - zr
    o += C.zoom(zx, zy, zr, zf.draw(lw=0.4), fill="#ffffff")
    kp = zf.w((8.4, -0.9, -3.6))
    o += C.leader(zx, zy + 5.0, *kp) + C.boxed(zx, zy + 6.0, "key", size=LAB, colour=C.CORAL)
    n = Fr.w(C.feat("board", "number 30"))
    o += C.badge(n[0] - 0.6, n[1], "?", r=3.0)          # the hole's number stays the child's choice
    o += chip_r(TW - 1.4, 1.4, 1, "handle", C.COLOUR["handle"])
    save("step-9.svg", TW, TH, o, "Step 9, close up: the handle comes down on the small gear; an arrow goes from the key under the handle to the arrow cut in the gear. The round picture shows the handle from the side, its key hanging underneath.", page=8, kind="try", step="9",
         parts_in_state=["board", "gear15", "pin", "handle"], parts_drawn=["board", "gear15", "pin", "handle"], arrows=[{"target": "gear15.arrow", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="which hole it is; the bar is outside the picture")


def step10():
    rot, lift = 118, 14
    Fr = closeup(C.board() + C.gear(15, H30, rot) + C.handle(H30, rot) + C.knob(H30, rot, lift=lift, layer=30), TW, TH, 31.5, cy=13.6, dx=10)
    o = Fr.draw()
    a = math.radians(rot + 180)
    hx, hy = H30[0] + 15 * math.cos(a), H30[1] + 15 * math.sin(a)
    t = Fr.w((hx, hy, TOP + 11))
    b = Fr.w((hx, hy, TOP + 11 + lift - 5.4))
    o += C.arrow(b[0], b[1] + 0.2, t[0], t[1], w=1.0, hs=3.0)
    o += C.chip(1.4, 8.2, 1, "knob", C.PLUM)[0]
    save("step-10.svg", TW, TH, o, "Step 10, close up: the knob, its thin peg down, drops into the small round hole at the end of the handle.", page=8, kind="try", step="10",
         parts_in_state=["board", "gear15", "pin", "handle", "knob"], parts_drawn=["board", "gear15", "pin", "handle", "knob"], arrows=[{"target": "handle.hole for the knob", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="which hole it is; the bar is outside the picture")


def turning(cx, cy, r, clockwise=True, hand=True):
    """round close-up: gear, handle and knob from above, an arrow round them, the child's hand on the knob"""
    rot = 118
    P = C.Proj(C.board() + C.gear(15, H30, rot) + C.handle(H30, rot) + C.knob(H30, rot), (62, 0))
    x, y = P.p((H30[0], H30[1], TOP + 11))
    k = 27.5
    Fr = C.Frame(P, (x - k, y - k + 2, x + k, y + k + 2), (cx - r, cy - r, 2 * r, 2 * r))
    o = Fr.draw(lw=0.3)
    c = (H30[0], H30[1], TOP + 11)
    a0, a1 = (270, 8) if clockwise else (-30, 262)
    o += C.turn_arrow(Fr, c, 22.0, a0, a1, w=1.2, hs=4.2)
    if hand:
        a = math.radians(rot + 180)
        kx, ky = Fr.w((H30[0] + 15 * math.cos(a), H30[1] + 15 * math.sin(a), TOP + 36))
        o += C.hand(kx + 0.4, ky + 0.4, 0.72, -38, "pinch", cuff=CHILD)
    return C.zoom(cx, cy, r, o, fill=BG)


def step11():
    P = C.Proj(C.board())
    y1 = P.p((0, 77, TOP))[1]
    s = 0.36
    w = TW / s
    Fr = C.Frame(P, (-w / 2, y1 - (TH - 10.5) / s, w / 2, y1 + 10.5 / s), (0, 0, TW, TH))
    o = Fr.draw()
    e = Fr.w((-34, 74, TOP + 2))
    o += turning(25.6, 18.8, 11.8)
    o += C.hand(e[0], e[1] + 1.2, 0.68, 68, "flat", cuff=GROWN)
    save("step-11.svg", TW, TH, o, "Step 11: a grown-up's hand holds the board flat at its back edge. In the round close-up a child's hand turns the knob; a curved arrow goes once round, clockwise.",
         page=8, kind="try", step="11", parts_in_state=["board", "gear15", "pin", "handle", "knob"], parts_drawn=["board", "gear15", "pin", "handle", "knob"],
         arrows=[{"target": "crank (the arrow runs round the knob's way)", "tip_gap_mm": 1.0}], shows_answer=False, hides="the bar is outside the picture; the round close-up lies over the holes")


def step12():
    P = C.Proj(C.board() + C.bar(60, marks=False) + C.guides(), (56, 0))       # both ends of the bar out of the picture: they would tell the reading
    y = P.p((0, I["y_back"], TOP + 5))[1]
    s = 0.72
    Fr = C.Frame(P, (-TW / 2 / s, y - 10.5 / s, TW / 2 / s, y + (TH - 10.5) / s), (0, 0, TW, TH))
    o = Fr.draw()
    a = Fr.w((0, I["y_back"] + 9.6, TOP + 5.2))
    b = Fr.w((0, I["y_back"] - 1.0, TOP))
    o += (f'<rect x="1.8" y="{a[1]:.2f}" width="38.4" height="{b[1] - a[1]:.2f}" rx="1.6" fill="#f1eaf8" stroke="{C.PLUM}" stroke-width="0.6"/>'
          + C.text(21, (a[1] + b[1]) / 2 + 2.3, "?", size=6.6, weight=800, colour=C.PLUM))
    o += f'<path d="M21,8.6 L21,{a[1] - 0.4:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>' + C.eye(21, 5.4, 1.15)
    p = Fr.w(np_mid(C.feat("board", "pointer: tip"), C.feat("board", "pointer: middle")))
    o += C.leader(30, 27.4, *p) + C.label(31.6, 28.8, "pointer")
    save("step-12.svg", TW, TH, o, "Step 12: an eye looks from straight above at the pointer. The bar's marks there are covered by a question mark: you read them.", page=8, kind="try", step="12",
         parts_in_state=["board", "bar", "pin"], parts_drawn=["board", "bar", "pin"], arrows=[], shows_answer=False, hides="the bar's marks, behind a question mark; both ends of the bar and the gear are outside the picture")


def step13():
    o = turning(11.4, 15.5, 10.2, clockwise=False, hand=False)
    Fz, z = zero_zoom(31.6, 15.5, 9.2)
    o += C.zoom(31.6, 15.5, 9.2, z)
    save("step-13.svg", TW, TH, o, "Step 13: left, a curved arrow turns the knob back the other way. Right, the pointer stands at mark 0 again.", page=8, kind="try", step="13",
         parts_in_state=["board", "bar", "gear15", "pin", "handle", "knob"], parts_drawn=["board", "bar", "gear15", "pin", "handle", "knob"], arrows=[], shows_answer=False,
         hides="nothing: the bar is back at 0")


def num(x, y, s, r=3.2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.4"/>' + C.text(x, y + 1.4, s, weight=800)


def step14():
    o = C.flat_turn(21, 9.4, 8.0, 140, -175, w=1.2, hs=3.8) + num(17.4, 9.4, "11", 3.2) + num(24.6, 9.4, "12", 3.2)
    for x, t in ((9.4, "1st"), (32.6, "2nd")):
        o += C.boxed(x, 21.8, f"{t}: ?", size=LAB + 0.3, colour=C.PLUM)
    o += C.text(21, 29.0, "the same?", size=LAB + 0.3, weight=800, colour=C.PLUM)
    save("step-14.svg", TW, TH, o, "Step 14: a loop arrow round the numbers 11 and 12: do both steps again. Below: two marks, each a question mark: are they the same?", page=8, kind="try", step="14",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="both marks are question marks")


# ================================================================ page 9 (42 x 25 mm)
NW, NH = 42.0, 25.0


def step15():
    rot, lift = 118, 13
    Fr = closeup(C.board() + C.gear(15, H15, rot) + C.handle(H15, rot, lift=lift, layer=30) + C.knob(H15, rot, lift=lift, layer=31), NW, NH, 36, cy=14.4, centre=H15, dx=4)
    o = Fr.draw()
    o += C.arrow(35.5, 17.5, 35.5, 4.5, w=1.4, hs=4.4)
    save("step-15.svg", NW, NH, o, "Step 15, close up: the handle and its knob lift straight up off the small gear.", page=9, kind="try", step="15",
         parts_in_state=["board", "gear15", "pin", "handle", "knob"], parts_drawn=["board", "gear15", "pin", "handle", "knob"], arrows=[{"target": "handle (upwards, beside it)", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="the bar is outside the picture")


def step16():
    # a strip of the board through one hole, seen from the side: the tail tips stick out underneath
    P = C.Proj([C.Item("board", mesh="board_bit", layer=1)] + C.gear(15, H30, 118), (8, 0))
    x, y = P.p((H30[0], H30[1], TOP))
    s = 0.52
    Fr = C.Frame(P, (x - NW / 2 / s, y - 14.0 / s, x + NW / 2 / s, y + 11.0 / s), (0, 0, NW, NH))
    o = Fr.draw()
    t = Fr.w((H30[0], H30[1], TOP - 14.5))
    o += C.hand(t[0] - 2.5, t[1], 0.6, 184, "point", cuff=GROWN) + C.hand(t[0] + 2.5, t[1], 0.6, -4, "point", cuff=GROWN)
    top = Fr.w((H30[0], H30[1], TOP + 10))
    o += C.arrow(top[0], top[1] - 0.3, top[0], 0.9, w=1.4, hs=3.6)
    o += C.label(12.6, 4.8, "pull") + C.label(33.0, 23.6, "squeeze")
    save("step-16.svg", NW, NH, o, "Step 16, close up from the side: under a strip of the board two grown-up fingers squeeze the pin's tail tips together. An arrow pulls the pin and gear up and out.",
         page=9, kind="try", step="16", parts_in_state=["board", "gear15", "pin"], parts_drawn=["board", "gear15", "pin"], arrows=[{"target": "pin.head (upwards)", "tip_gap_mm": 0.3}],
         shows_answer=False, hides="the hole's number and the bar are outside the picture")


def step17():
    v = (50, 0)
    a = [C.Item("gear15", rz=90)]
    b = [C.Item("pin", mesh="pin_below", at=(0, 0, 9), rz=90, layer=0), C.Item("gear30", rz=90, layer=1), C.Item("pin", mesh="pin_head", at=(0, 0, 9), rz=90, layer=2)]
    s = 0.33
    Fa = C.Frame(C.Proj(a, v), (-17, -15, 17, 17), (1.6, 11.0, 34 * s, 32 * s))
    Pb = C.Proj(b, v)
    Fb = C.Frame(Pb, (-32, -28, 32, 30), (18.6, 4.4, 64 * s, 58 * s))
    o = Fa.draw() + Fb.draw()
    o += C.arrow(13.0, 17.2, 18.6, 17.2, w=1.2, hs=3.6)
    t = Fb.w((0, -18, 6))                      # the number itself, opposite the arrow
    o += C.leader(15.4, 22.0, t[0] - 1.3, t[1]) + C.boxed(14.6, 22.0, "30")
    save("step-17.svg", NW, NH, o, "Step 17: the small gear comes off the pin and the big gear goes on it, up against the head, its number 30 on top.", page=9, kind="try", step="17",
         parts_in_state=["gear15", "gear30", "pin"], parts_drawn=["gear15", "gear30", "pin"], new_parts=new(("gear30", 1)), arrows=[{"target": "gear30", "tip_gap_mm": 0.6}], shows_answer=False, hides="nothing: no board and no bar in the picture")


def step18():
    P = C.Proj(C.state(0))
    s = 0.36
    y = P.p((0, I["y_back"], TOP + 5))[1]
    Fr = C.Frame(P, (-34, y - 8.5 / s, -34 + NW / s, y + (NH - 8.5) / s), (0, 0, NW, NH))
    o = Fr.draw()
    a, b = Fr.w((26, 12, TOP + 5)), Fr.w((72, 12, TOP + 5))
    o += C.arrow(a[0], a[1], b[0], b[1], w=1.3, hs=4.0)
    Fz, z = zero_zoom(10.4, 9.6, 8.4)
    o += C.zoom(10.4, 9.6, 8.4, z, src=Fr.w((0, I["y_back"], TOP + 2)))
    save("step-18.svg", NW, NH, o, "Step 18: the bar slides right until it stops. The round picture shows the pointer at mark 0. No gear is on the board.", page=9, kind="try", step="18",
         parts_in_state=["board", "bar", "pin"], parts_drawn=["board", "bar", "pin"], arrows=[{"target": "bar (to the right)", "tip_gap_mm": 1.0}], shows_answer=False, hides="nothing: the bar is at 0")


def step19():
    lift = 22
    at = (0, H30[1] - 15)          # in the air a little in front: seen from here it stands over hole 30
    P = C.Proj(C.board() + C.gear(30, at, 90, lift=lift, layer=20))
    y1 = P.p((0, 78, TOP))[1]
    s = 0.42
    Fr = C.Frame(P, (-NW / 2 / s, y1 - (NH - 1.2) / s, NW / 2 / s, y1 + 1.2 / s), (0, 0, NW, NH))
    o = Fr.draw()
    m = Fr.w(np_mid(C.feat("board", "start 30: tip"), C.feat("board", "start 30: middle")))
    g = C.Item("gear30", at=(at[0], at[1], TOP + lift), rz=90)
    tip = Fr.w(g.pt((24.4, 0, 6)))
    cy, r = (m[1] + tip[1]) / 2 + 0.6, abs(tip[1] - m[1]) / 2 + 2.9
    o += f'<circle cx="{m[0]:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="#ffffff" stroke-width="1.8"/><circle cx="{m[0]:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{C.PLUM}" stroke-width="1.0"/>'
    o += C.boxed(m[0] - r - 6.2, m[1] + 1.4, "30") + C.leader(m[0] - r - 2.6, m[1] + 1.0, m[0] - 0.6, m[1], dot=False)
    save("step-19.svg", NW, NH, o, "Step 19: the big gear on its pin, held over the board, turned so that its arrow points at triangle 30. A ring goes round the arrow's tip and the triangle.", page=9, kind="try", step="19",
         parts_in_state=["board", "gear30", "pin"], parts_drawn=["board", "gear30", "pin"], arrows=[], shows_answer=False,
         hides="the bar is outside the picture")


def step20():
    lift = 25
    v = (32, 0)
    P = C.Proj(C.board() + C.gear(30, H30, 90, lift=lift, layer=20), v)
    x, y = P.p((0, H30[1], TOP))
    s = 0.36
    Fr = C.Frame(P, (-NW / 2 / s, y - 8.0 / s, NW / 2 / s, y + (NH - 8.0) / s), (0, 0, NW, NH))
    o = Fr.draw()
    h = Fr.w((0, H30[1], TOP))
    o += C.arrow(35.6, 9.0, 35.6, 18.6, w=1.3, hs=4.0) + click(9.0, 21.5, 5.2)
    e = Fr.w((0, H30[1], TOP + lift - 20))
    o += f'<path d="M{h[0]:.2f},{e[1]:.2f} L{h[0]:.2f},{h[1]:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
    o += C.leader(28.6, 20.6, h[0] + 0.6, h[1]) + C.boxed(30.2, 21.4, "30")
    save("step-20.svg", NW, NH, o, "Step 20: the big gear's pin comes down into hole 30, the hole triangle 30 points at. Click!", page=9, kind="try", step="20", parts_in_state=["board", "gear30", "pin"],
         parts_drawn=["board", "gear30", "pin"], arrows=[{"target": "board.hole 30 (level with it)", "tip_gap_mm": 1.2}], shows_answer=False, hides="the bar is outside the picture")


def step21():
    lift = 12
    P = C.Proj(C.board() + C.gear(30, H30, 90) + C.knob(H30, 90, big=True, lift=lift, layer=30), (40, 0))
    x, y = P.p((0, H30[1], TOP))
    s = 0.40
    Fr = C.Frame(P, (-44, y - 9.4 / s, -44 + NW / s, y + (NH - 9.4) / s), (0, 0, NW, NH))
    o = Fr.draw()
    t = Fr.w((20, H30[1], TOP + 6))
    b = Fr.w((20, H30[1], TOP + 6 + lift - 5.4))
    o += C.arrow(t[0] + 6.6, 4.0, t[0] + 6.6, t[1] - 1.0, w=1.3, hs=4.0) + C.chip(1.4, 1.4, 1, "knob", C.PLUM)[0]
    save("step-21.svg", NW, NH, o, "Step 21: the knob, its thin peg down, drops into the small round hole of the big gear.", page=9, kind="try", step="21", parts_in_state=["board", "gear30", "pin", "knob"],
         parts_drawn=["board", "gear30", "pin", "knob"], arrows=[{"target": "gear30.hole for the knob (beside it)", "tip_gap_mm": 1.0}], shows_answer=False, hides="the bar is outside the picture")


def step22():
    s_ = 94.04
    P = C.Proj(C.state(s_, big="h30", knob_on=True, pins=0))
    s = 0.385
    y1 = P.p((0, 66, TOP + 6))[1]
    Fr = C.Frame(P, (-60, y1 - NH / s, -60 + NW / s, y1), (0, 0, NW, NH))
    o = Fr.draw()
    o += C.turn_arrow(Fr, (0, H30[1], TOP + 8), 26.0, 82, -82, w=1.3, hs=4.2)
    save("step-22.svg", NW, NH, o, "Step 22: the big gear has turned half round, clockwise, along the curved arrow. Its own arrow now points at the bar. The bar's marks are outside the picture.",
         page=9, kind="try", step="22", parts_in_state=["board", "bar", "gear30", "pin", "knob"], parts_drawn=["board", "bar", "gear30", "pin", "knob"],
         arrows=[{"target": "gear30 (round its edge)", "tip_gap_mm": 1.0}], shows_answer=False, hides="the bar's marks and the pointer are outside the picture")


# ================================================================ page 10: the empty bar strip
def bar_strip():
    W, H = 182.0, 25.0
    it = C.bar(0)
    P = C.Proj(it, (90, 0))
    Fr = C.Frame(P, C.region(P), (22, 0.6, 138, 21))
    o = Fr.draw(lw=0.4)
    save("bar-strip.svg", W, H, o, "The bar from above with its marks 0, 1, 2, 3 and 4. No pointer: you draw it.", frame=False, page=10, kind="device", parts_in_state=["bar"], parts_drawn=["bar"],
         arrows=[], shows_answer=False, hides="the pointer: the child draws it")


# ================================================================ after the reveal
def mesh_scene(box, hole, s, top=54, xc=0, view=(68, 0)):
    rot = I["st15" if hole == "h15" else "st30"] + (C.turn(15, s) if s else 0)
    P = C.Proj(C.bar(s) + C.gear(15, I[hole], rot), view)
    bx, by, bw, bh = box
    y0, y1 = P.p((0, I["y_back"] + 8, TOP + 5))[1], P.p((0, top, TOP + 6))[1]
    k = bh / (y1 - y0)
    Fr = C.Frame(P, (xc - bw / 2 / k, y0, xc + bw / 2 / k, y1), box)
    return Fr, Fr.draw(lw=0.35)


def why():
    """page 11: teeth apart, the bar still / teeth touching, the bar slides"""
    W, H = 92.0, 25.0
    o = ""
    for i, (hole, s) in enumerate((("h30", 0), ("h15", 47.1))):
        x = i * 47.0
        Fr, b = mesh_scene((0, 0, 45, H), hole, s)
        c = I[hole]
        b += C.turn_arrow(Fr, (c[0], c[1], TOP + 6), 20.5, 165, 5, w=1.2, hs=3.8)
        if hole == "h30":
            a, d = Fr.w((0, H30[1] - 16.4, TOP + 6)), Fr.w((0, 1.6, TOP + 5))
            b += C.arrow(a[0] + 9.6, (a[1] + d[1]) / 2, a[0] + 9.6, a[1] + 0.2, w=0.6, hs=1.8) + C.arrow(a[0] + 9.6, (a[1] + d[1]) / 2, a[0] + 9.6, d[1] - 0.2, w=0.6, hs=1.8)
            b += C.label(7.0, 5.4, "apart")
        else:
            y = Fr.w((0, -9, TOP + 5))[1]
            b += C.arrow(30, y, 6.0, y, w=1.6, hs=4.6)
            b += C.label(10.6, 5.4, "touching")
        o += f'<g transform="translate({x},0)">' + C.clip(b, 0.3, 0.3, 44.4, H - 0.6, r=2.2, fill=BG) + "</g>"
    save("why.svg", W, H, o, "Two pictures. Left: the teeth of the small gear and of the bar are apart; the gear turns and the bar stays still. Right: the teeth touch; the gear turns and the bar slides to the left.",
         frame=False, page=11, kind="science", parts_in_state=["bar", "gear15", "pin"], parts_drawn=["bar", "gear15", "pin"], arrows=[{"target": "bar (to the left)", "tip_gap_mm": 1.0}], shows_answer=True)


def sci_push():
    W, H = 80.0, 27.0
    Fr, b = mesh_scene((0, 0, W, H), "h15", 47.1, top=39)
    b += C.turn_arrow(Fr, (H15[0], H15[1], TOP + 6), 20.5, 165, 5, w=1.4, hs=4.6)
    y = Fr.w((0, -9, TOP + 5))[1]
    b += C.arrow(56, y, 14, y, w=1.9, hs=5.4)
    b += C.leader(66, 7.6, *Fr.w((6.0, 1.2, TOP + 5))) + C.label(66, 6.8, "teeth touch")
    save("sci-push.svg", W, H, b, "The small gear and the bar, teeth touching. A curved arrow on the gear, clockwise; a straight arrow on the bar, to the left.", page=13, kind="science",
         parts_in_state=["bar", "gear15", "pin"], parts_drawn=["bar", "gear15", "pin"], arrows=[{"target": "bar (to the left)", "tip_gap_mm": 1.0}], shows_answer=True)


def sci_same():
    W, H = 72.0, 27.0
    s_ = 94.04
    o = ""
    for k, t in enumerate(("one turn", "one more turn, from 0")):
        y = 0.8 + 13.0 * k
        P0, P1 = C.Proj(C.bar(0, ghost=True), (90, 0)), C.Proj(C.bar(s_), (90, 0))
        r0, r1 = C.region(P0), C.region(P1)
        reg = (r1[0], r1[1], r0[2], r1[3])
        box = (2.2, y + 5.6, 67.6, 6.8)
        o += C.Frame(P0, reg, box).draw(lw=0.2)
        Fr = C.Frame(P1, reg, box)
        o += Fr.draw(lw=0.25)
        a, b = Fr.w((r0[2], 0, 0))[0], Fr.w((r1[2], 0, 0))[0]
        yy = Fr.w((0, -11, TOP))[1]
        o += C.arrow(a, yy, b + 0.4, yy, w=1.3, hs=4.0, colour=C.CORAL)
        o += C.text(2.4, y + 4.2, t, anchor="start", weight=600)
    save("sci-same.svg", W, H, o, "The bar before and after one turn of the small gear, drawn twice. The two arrows that show how far it slid are equally long.", page=13, kind="science",
         parts_in_state=["bar"], parts_drawn=["bar"], arrows=[{"target": "bar.right end after the slide", "tip_gap_mm": 0.4}], shows_answer=True)


ALL = [bom, guesses, parts7, step1, step2, step3, step4, step5, step6, step7, step8, step9, step10, step11, step12, step13, step14, step15, step16, step17,
       step18, step19, step20, step21, step22, bar_strip, why, sci_push, sci_same]

if __name__ == "__main__":
    for f in ALL:
        if ONLY and f.__name__ not in ONLY:
            continue
        f()
    mf = F("figures.json")
    if ONLY and os.path.exists(mf):
        old = json.load(open(mf, encoding="utf-8"))
        neu = {e["file"]: e for e in MAN}
        MAN = [neu.pop(e["file"], e) for e in old] + list(neu.values())
    json.dump(MAN, open(mf, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    import alt_text
    alt_text.apply()
    print(f"{len(MAN)} figures")
