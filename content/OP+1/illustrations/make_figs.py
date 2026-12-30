#!/usr/bin/env python3
"""The pictures of the card OP+1 "The Turn-Dark Window", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/OP+1/illustrations/make_figs.py [name ...]
The window's brightness is cos^2 of the dial's angle (perfect films, as in experiments/OP+1/model.py). No picture before the result
page shows a dark window, or the pointer beyond the first lines: a "?" covers the window instead.
A film piece on its own is drawn as one uncut oblong: through the round window the light tints it, it is never as white as the bare screen.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (52, 0)                            # page 4, taking apart and putting back: the child's own place, 12 far away
DOWN = (70, 0)                            # page 5, turning: from higher up, so that the pointer hides no number
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("OP+1")
M = P.cad("experiments/OP+1/cad/op_plus_1.py")
N = P.num("dims", lambda: dict(floor=M.FLOOR, pocket=M.POCKET_T, well=M.WELL_Z, top=M.BASE_H, mark=M.MARK_DEPTH, dial_h=M.DIAL_H, ptr=M.PTR_R, dial_d=M.DIAL_D,
                               l=M.FILM_L, w=M.FILM_W, hole=M.HOLE_D, base_d=M.BASE_D, tape=M.TAPE_IN + M.TAPE_STRIP[0] / 2, strip_w=M.TAPE_STRIP[0], strip_l=M.TAPE_STRIP[1], cup=M.CUP_D))
FT = 0.3                                  # the film as drawn: 0.3 mm thick
DARKFILM, TABLE, PHONE, WHITE, TAPE = "#8b96a3", "#e8d5b5", "#3c444e", "#ffffff", "#f3ead2"
ON_WHITE, ON_TABLE, ON_PAPER = "#b7bfc9", "#a59f97", "#a3adb8"     # one film piece in front of the lit screen, the table, plain paper
STATE = ["base", "dial"]

P.add("base", lambda: M.base(), C.SKY, marks=[N["top"] - N["mark"]], halo=C.PAPER)
tip = [(-5.2, 33.0, N["dial_h"] + 0.02), (5.2, 33.0, N["dial_h"] + 0.02), (0.75, N["ptr"] - 0.9, N["dial_h"] + 0.02), (-0.75, N["ptr"] - 0.9, N["dial_h"] + 0.02)]
P.add("dial", lambda: M.dial(), C.SUN, decals=[(tip, C.INK)])       # the pointer is inked with the pen


def _round(x, y, z, r):
    from build123d import Axis, fillet
    b = C.block(x, y, z)
    return fillet(b.edges().filter_by(Axis.Z), r)


P.add("phone", lambda: _round(74, 158, 8, 9), PHONE, id=None)
P.add("screen", lambda: _round(69, 153, 0.3, 6), WHITE, id=None)
P.add("table", lambda: C.block(1600, 700, 6), TABLE, id=None)
P.add("film", lambda: C.block(45, 35, 0.3), DARKFILM, id=None)
P.add("glow", lambda: C.cylinder(29.6, 0.06), WHITE, id=None)
P.add("tape", lambda: C.block(N["strip_w"], N["strip_l"], 0.08), TAPE, id=None)
P.add("sheet", lambda: C.block(100, 100, 0.3), DARKFILM, id=None)
P.add("lid", lambda: C.block(110, 90, 1.2), "#cfe3ee", id=None)


def light(hour):
    """grey of the window with the pointer at a number: cos^2, a little room light always left"""
    k = 0.10 + 0.90 * math.cos(math.radians(30 * hour)) ** 2
    lo, hi = (31, 36, 46), (255, 252, 238)
    return "#%02x%02x%02x" % tuple(round(a + (b - a) * k) for a, b in zip(lo, hi))


def film_in(sc, z=0.0, hour=0.0, at=(0, 0), glow=None, tapes=True):
    """a film piece in its pocket, with its two bits of tape and the light that comes through the round window"""
    c, s = math.cos(math.radians(-30 * hour)), math.sin(math.radians(-30 * hour))
    k = dict(rz=-30 * hour)
    f = sc.put("film", at=(*at, z + N["floor"]), **k)
    if glow:
        sc.put("glow", at=(*at, z + N["floor"] + FT + 0.01), colour=glow)
    if tapes:
        for t in (-N["tape"], N["tape"]):
            sc.put("tape", at=(at[0] + t * c, at[1] + t * s, z + N["floor"] + N["pocket"]), **k)
    return f


def window(sc, hour=0.0, lift=None, phone=True, table=True, glow=True, base_film=None):
    """base (on a phone) and dial with the pointer at `hour`; lift: the dial that many mm above its place"""
    if table:
        sc.put("table", at=(0, 0, -14.3))
    if phone:
        sc.put("phone", at=(0, 0, -8.3))
        sc.put("screen", at=(0, 0, -0.3))
    b = sc.put("base")
    z = N["well"] + (lift or 0)
    if lift is not None:
        film_in(sc, 0, 0, glow=ON_WHITE)
    d = sc.put("dial", at=(0, 0, z), rz=-30 * hour)
    film_in(sc, z, hour, glow=(light(hour) if lift is None else ON_WHITE) if glow else None)
    return b, d


def rim(hour, r, z):
    a = math.radians(30 * hour)
    return (r * math.sin(a), r * math.cos(a), z)


def turn(pic, fr, h0, h1, target, r=59.0, z=6.2, **k):
    """a clockwise turning arrow round the window, from one number to another"""
    pic.turn(fr, (0, 0, z), r, 90 - 30 * h0, 90 - 30 * h1, target, **k)


def hold(pic, fr, s=1.0, dx=0):
    """the left hand on the base, near the 7, where the phone lies under it"""
    x, y, z = rim(7, 50.0, N["top"])
    x, y = fr.w((x + dx, y, z))
    pic.add(C.hand(x, y, s, 218, "flat"))


def grip(pic, fr, d, s=1.0, hour=3.6, ang=-28):
    """the right hand on the dial's ring"""
    x, y = fr.w(rim(hour, 34, d.at[2] + N["dial_h"] - 3))
    pic.add(C.hand(x, y, s, ang, "pinch"))


S2 = (88, 51)
S3 = (57.3, 44)


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    b, d = window(sc, 0.0)
    pic = C.Picture("hero", "The finished window lies on the white screen of a phone. The blue base has the numbers 1 to 12 like a clock. The yellow dial sits in it, its pointer at 12. One hand holds the base, the other turns the dial.",
                    size=(182, 90), page=1, kind="cover", state=STATE, shows_answer=False, hides="the pointer stands at 12 and the window is bright")
    fr = pic.scene(sc, (80, -8), crop=((2, 0, 4), 112))
    turn(pic, fr, 1.2, 2.5, "path clockwise from 12", w=1.7, hs=5.4)
    hold(pic, fr, 1.75)
    grip(pic, fr, d, 1.75)
    pic.pointer(fr, 38, 5, "pointer", d.pt((0, 37, N["dial_h"])))
    pic.pointer(fr, 28, 33, "base", rim(9.5, 45, N["top"]))
    pic.pointer(fr, 28, 58, "window", d.pt((-8, -7, N["floor"] + 0.4)))
    pic.pointer(fr, 152, 80, "phone or tablet", (30, -54, 0))
    pic.pointer(fr, 152, 27, "dial", d.pt(rim(2.35, 33.0, N["dial_h"])))
    return pic


def parts():
    sc = C.Scene(P)
    b = sc.put("base", at=(-53, 0, 0))
    d = sc.put("dial", at=(47, -3, 0))
    pic = C.Picture("parts", "The two printed parts: the base with the numbers 1 to 12, and the dial with its pointer.", size=(98, 57), page=1, kind="bom", state=STATE, new=[], shows_answer=False)
    fr = pic.scene(sc, (60, 0), room=(8.5, 0, 0, 0))
    pic.pointer(fr, 27, 6, "base ×1", b.pt((0, 51.5, N["top"])))
    pic.pointer(fr, 73, 6, "dial ×1", d.pt((14, 30, N["dial_h"])))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    b = sc.put("base")
    d = sc.put("dial", at=(0, 0, N["well"] + 20))
    pic = C.Picture("adult-fit", "The dial goes straight down into the round well of the base.", size=(82, 48), page=2, kind="inset", state=STATE, shows_answer=False)
    fr = pic.scene(sc, (34, 0), room=(0, 16, 0, 16))
    x, y = fr.w((62, 0, N["well"] + 40))
    u, v = fr.w((62, 0, N["top"] + 4))
    pic.add(C.arrow(x, y, u, v))
    pic.pointer(fr, 8.5, 9, "dial", d.pt((-33, 0, N["dial_h"])))
    pic.pointer(fr, 8.5, 36, "base", rim(8.5, 48, N["top"]))
    return pic


def adult_cut():
    pic = C.Picture("adult-cut", "A sheet of film, at least 10 by 10 cm. Two pieces, 4.5 by 3.5 cm each, are drawn side by side. Their long sides lie along the same edge of the sheet.",
                    size=(82, 44), page=2, kind="inset", state=[], shows_answer=False)
    k, x0, y0 = 0.36, 3, 3                          # 1 mm of film = 0.36 mm on paper
    pic.add(f'<rect x="{x0}" y="{y0}" width="{100 * k}" height="{100 * k}" fill="#c3cad2" stroke="{C.INK}" stroke-width="0.6"/>')
    for i in (0, 1):
        x = x0 + (2 + 49 * i) * k
        pic.add(f'<rect x="{x:.2f}" y="{y0 + 62 * k:.2f}" width="{45 * k:.2f}" height="{35 * k:.2f}" fill="#8b96a3" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1"/>',
                C.boxed(x + 22.5 * k, y0 + 79.5 * k, str(i + 1)))
    xr = x0 + 96 * k
    pic.add(C.text(x0 + 50 * k, y0 + 30 * k, "sheet of film"))
    pic.add(C.leader(52, 19, xr - 3, y0 + 62 * k + 0.2, dot=True), C.label(46.5, 20.2, "long side 4.5 cm", anchor="start", size=C.LAB))
    pic.add(C.leader(52, 30, xr, y0 + 80 * k, dot=True), C.label(46.5, 31.4, "short side 3.5 cm", anchor="start"))
    pic.add(C.leader(52, 39, x0 + 100 * k, y0 + 100 * k, dot=True), C.label(46.5, 40.1, "the same edge", anchor="start"))
    return pic


def adult_film():
    sc = C.Scene(P)
    b = sc.put("base", at=(-56, 0, 0))
    film_in(sc, at=(-56, 0), glow=ON_PAPER)
    d = sc.put("dial", at=(48, 0, 0))
    film_in(sc, at=(48, 0), glow=ON_PAPER)
    pic = C.Picture("adult-film", "From above: one oblong piece of film lies in the pocket of the base, one in the pocket of the dial. The film covers the whole round window. A bit of tape holds each short end, clear of the window.",
                    size=(82, 47), page=2, kind="inset", state=STATE, shows_answer=False)
    fr = pic.scene(sc, (90, 0), room=(3.5, 0, 4.5, 0))
    pic.pointer(fr, 44, 5, "tape", (-56 + N["tape"], 11, 3))
    pic.over.insert(0, C.leader(44, 5, *fr.w((48 - N["tape"], 11, 3))))
    pic.pointer(fr, 72, 42.6, "film", (48 + 9, -15.6, 2.3))
    pic.pointer(fr, 48, 42.6, "window", (-56 + 9, -9, 2.3))
    return pic


def adult_align():
    sc = C.Scene(P)
    b, d = window(sc, 0.0)
    pic = C.Picture("adult-align", "The base and the dial lie on the white screen of a phone, the pointer at 12. Two hands turn the base with the dial in it, both together.", size=(82, 43), page=3, kind="inset",
                    state=STATE, shows_answer=False, hides="the pointer stays at 12")
    fr = pic.scene(sc, DOWN, crop=((0, 5, 4), 118))
    for h, a in ((8.7, 172), (3.3, 8)):
        x, y = fr.w(rim(h, 50, N["top"]))
        pic.add(C.hand(x, y, 1.0, a, "flat", cuff=C.GROWN))
    turn(pic, fr, 0.6, 2.3, "path of base and dial, together", r=61)
    turn(pic, fr, 11.4, 9.7, "path back", r=61)
    return pic


def adult_safe():
    """allowed: the screen on the table; never: the sun, a lamp"""
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -14.3))
    sc.put("phone", at=(0, 0, -8.3)); sc.put("screen", at=(0, 0, -0.3))
    b = sc.put("base"); d = sc.put("dial", at=(0, 0, N["well"]))
    film_in(sc, N["well"], 0, glow=light(0))
    pic = C.Picture("adult-safe", "Left, with a tick: an eye looks down at the window on a phone on the table. Right, with a cross: the window is held up to the sun.", size=(82, 38), page=3, kind="inset",
                    state=STATE, shows_answer=False, hides="the pointer stands at 12")
    fr = pic.scene(sc, (24, 0), region=(-105, -45, 105, 190), box=(0.6, 0.6, 40.4, 36.8))
    x, y = fr.w((0, 0, 5))
    pic.add(f'<path d="M{x:.2f},13V{y - 3:.2f}" stroke="{C.INK}" stroke-width="0.7" stroke-dasharray="1.6 1.1"/>', C.eye(x, 9.5, 1.15), C.tick(34, 8, 7))
    pic.add(f'<path d="M41,0V38" stroke="{C.INK}" stroke-width="0.6"/>')
    pic.under.append(f'<rect x="41" y="0" width="41" height="38" fill="{C.BG}"/>')
    z = C.Scene(P)
    zd = z.put("base", tilt=[("x", 62)]); zz = z.put("dial", tilt=[("x", 62)])
    zz.at = C.np.array(zd.pt((0, 0, N["well"])))
    z.put("film", tilt=[("x", 62)], at=zz.pt((0, 0, N["floor"]))); z.put("glow", tilt=[("x", 62)], at=zz.pt((0, 0, N["floor"] + FT + 0.01)), colour=light(0))
    for t in (-N["tape"], N["tape"]):
        z.put("tape", tilt=[("x", 62)], at=zz.pt((t, 0, N["floor"] + N["pocket"])))
    f2 = pic.scene(z, (8, 0), region=(-125, -120, 125, 160), box=(41.6, 0.6, 40, 36.8))
    q = f2.w(zd.pt((0, 0, 8)))
    sx, sy = 72, 10
    rays = "".join(f"M{sx + 6.4 * math.cos(a):.2f},{sy + 6.4 * math.sin(a):.2f}L{sx + 8.6 * math.cos(a):.2f},{sy + 8.6 * math.sin(a):.2f}" for a in (math.pi * i / 5 for i in range(10)))
    pic.add(f'<circle cx="{sx}" cy="{sy}" r="5" fill="#ffd65a" stroke="{C.INK}" stroke-width="0.6"/><path d="{rays}" stroke="{C.INK}" stroke-width="0.8" stroke-linecap="round"/>')
    hx, hy = f2.w(zd.pt((0, -50, 3)))
    pic.add(C.hand(hx, hy, 0.9, 250, "pinch"), C.cross(50, 9, 10))
    return pic


# ---------------------------------------------------------------- page 4: meet the window
def step1():
    sc = C.Scene(P)
    b, d = window(sc, 0.0, lift=38)
    pic = C.Picture("step-1", "Step 1: the base lies on the phone. The left hand holds it flat. The right hand lifts the dial straight up, out of the base.", size=S2, page=4, kind="build", step=1,
                    state=STATE, new=[("base", 1), ("dial", 1)], shows_answer=False, hides="the pointer points to 12")
    fr = pic.scene(sc, VIEW, crop=((-16, 14, 6), 114))
    hold(pic, fr, 1.05)
    grip(pic, fr, d, 1.05, 3.4, -10)
    a, t = fr.w((-60, 0, 14)), fr.w((-60, 0, 56))
    pic.arrow(fr, (a[0], a[1]), (t[0], t[1]), "dial, lifted straight up", w=1.3, hs=4)
    return pic


def step2():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -14.3))
    sc.put("phone", at=(-46, 0, -8.3)); sc.put("screen", at=(-46, 0, -0.3))
    b = sc.put("base", at=(-46, 0, 0)); film_in(sc, at=(-46, 0), glow=ON_WHITE)
    d = sc.put("dial", at=(58, -6, -8.3)); film_in(sc, -8.3, at=(58, -6), glow=ON_TABLE)
    pic = C.Picture("step-2", "Step 2: the base on the phone and the dial beside it on the table. Each has an oblong piece of grey film in the middle, held by two bits of tape.", size=S2, page=4, kind="build", step=2,
                    state=STATE, new=[], no_new_parts_reason="the same two parts, side by side", shows_answer=False, hides="the dial is out of the base")
    fr = pic.scene(sc, VIEW, crop=((2, 4, 0), 112))
    pic.pointer(fr, 58, 7, "grey film", (-46 + 15, 14.5, 2))
    pic.over.insert(0, C.leader(58, 7, *fr.w((58 - 13, -6 + 15, -6))))
    hold(pic, fr, 1.0, dx=-46)
    pic.arrow(fr, (4, -52, 0), d.pt((-22, -30, 4)), "dial, set down beside the phone", bend=-3.5, w=1.3, hs=4)
    return pic


def step3():
    sc = C.Scene(P)
    b, d = window(sc, 0.0, lift=38)
    pic = C.Picture("step-3", "Step 3: the dial goes straight down into the base. The round close-up, from above, shows the pointer at 12.", size=S2, page=4, kind="build", step=3,
                    state=STATE, new=[], no_new_parts_reason="the dial goes back", shows_answer=False, hides="the pointer stands at 12")
    fr = pic.scene(sc, VIEW, crop=((26, 5, 6), 114))
    hold(pic, fr, 1.05)
    grip(pic, fr, d, 1.05, 4.0, -24)
    a, t = fr.w((-60, 0, 56)), fr.w((-60, 0, 14))
    pic.arrow(fr, (a[0], a[1]), (t[0], t[1]), "base, well", w=1.3, hs=4)
    z = C.Scene(P)
    window(z, 0.0, table=False)
    pic.zoom(None, (0, 36, 0), 21, (72, 16.5), 14, sc=z, view=(90, 0), ring=False)
    return pic


def step4():
    sc = C.Scene(P)
    b, d = window(sc, 0.0)
    pic = C.Picture("step-4", "Step 4: an eye looks straight down at the window from a ruler's length, 30 cm, above it. The round close-up shows the bright window with the pointer at 12.", size=S2, page=4, kind="try", step=4,
                    state=STATE, new=[], no_new_parts_reason="only looking", shows_answer=False, hides="the pointer stands at 12 and the window is bright")
    k = 0.12
    fr = pic.scene(sc, (14, 0), region=(-17 / k, -9.5 / k, 71 / k, 41.5 / k), box=(0, 0, 88, 51))
    x, y = fr.w((0, 0, 15))
    y1 = y - 300 * k * math.cos(math.radians(14))
    pic.add(f'<path d="M{x:.2f},{y1 + 4:.2f}V{y - 1:.2f}" stroke="{C.INK}" stroke-width="0.8" stroke-dasharray="1.8 1.2"/>', C.eye(x, y1 + 1.4, 1.35))
    pic.add(C.dim(x + 14, y1, x + 14, y, "30 cm"))
    z = C.Scene(P)
    window(z, 0.0, table=False, phone=False)
    pic.zoom(None, (0, 0, 0), 56, (64.5, 25.5), 21, sc=z, view=(90, 0), ring=False)
    return pic


# ---------------------------------------------------------------- page 5: guess and try
def cover_q(pic, fr, size=9):
    """a white disc with a question mark over the window: the answer stays hidden"""
    x, y = fr.w((0, 0, N["well"] + N["floor"]))
    r = 17.5 * fr.s
    pic.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>', C.text(x, y + size * 0.36, "?", size, weight=900))


def guess(letter):
    h, words = {"a": (1, "1, a tiny turn"), "b": (3, "3, a quarter of the way round"), "c": (6, "6, upside down")}[letter]
    sc = C.Scene(P)
    b, d = window(sc, 0.0, phone=False, table=False)
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: from above, the pointer is at 12. An arrow goes from 12 to {words}. A question mark covers the window.", size=(57.3, 41), page=5, kind="guess",
                    state=STATE, shows_answer=False, hides="a question mark covers the window")
    fr = pic.scene(sc, (90, 0), region=(-94, -67.3, 94, 67.3), box=(0, 0, 57.3, 41))
    cover_q(pic, fr)
    turn(pic, fr, 0.12, h, f"base.number {h}", r=58, w=1.5, hs=4.2)
    return pic


def step5():
    sc = C.Scene(P)
    b, d = window(sc, 0.35)
    pic = C.Picture("step-5", "Step 5: the left hand holds the base flat on the phone. The right hand turns the dial clockwise. The pointer has just left 12.", size=S3, page=5, kind="try", step=5,
                    state=STATE, new=[], no_new_parts_reason="the dial turns", shows_answer=False, hides="the pointer has only just left 12")
    fr = pic.scene(sc, DOWN, crop=((0, 1, 4), 76))
    turn(pic, fr, 0.5, 2.2, "path clockwise from 12", r=58)
    hold(pic, fr, 0.95)
    grip(pic, fr, d, 0.95)
    return pic


def step6():
    sc = C.Scene(P)
    b, d = window(sc, 0.0, table=False)
    pic = C.Picture("step-6", "Step 6: a close-up of the pointer from above. One arrow goes a little past it, one comes back. A question mark covers the number.", size=S3, page=5, kind="try", step=6,
                    state=STATE, new=[], no_new_parts_reason="the dial turns", shows_answer=False, hides="the number under the pointer is covered by a question mark")
    fr = pic.scene(sc, (90, 0), crop=((0, 40, 0), 19.6))
    x, y = fr.w((0, 47, 6))
    pic.add(C.boxed(x, y, "?", size=9))
    def bow(x0, x1, yy, t):
        pic.arrow(None, (x0, yy), (x1, yy), t, w=1.4, hs=4)
    bow(33, 51, 30, "a little past the darkest place")
    bow(51, 33, 38.5, "back to the darkest place")
    pic.add(C.label(12, 31.3, "past it"), C.label(12, 39.8, "and back"))
    return pic


def step7():
    sc = C.Scene(P)
    b, d = window(sc, 0.0)
    pic = C.Picture("step-7", "Step 7: the pointer is back at 12. A clockwise arrow shows the last part of the turn, up the left side to 12. A question mark covers the window.", size=S3, page=5, kind="try", step=7,
                    state=STATE, new=[], no_new_parts_reason="the dial turns", shows_answer=False, hides="a question mark covers the window")
    fr = pic.scene(sc, DOWN, crop=((0, 1, 4), 76))
    turn(pic, fr, 6.6, 11.6, "base.number 12, back again", r=58.5)
    cover_q(pic, fr, 8)
    return pic


def record():
    pic = C.Picture("record", "A clock face to fill in: an empty circle beside each number from 1 to 12.", size=(74, 64), page=5, kind="inset", state=[], shows_answer=False, hides="all circles are empty")
    cx, cy = 37, 32
    pic.add(f'<circle cx="{cx}" cy="{cy}" r="30.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/><circle cx="{cx}" cy="{cy}" r="14.4" fill="{C.BG}" stroke="{C.INK}" stroke-width="0.5"/>')
    for h in range(1, 13):
        a = math.radians(30 * h)
        pic.add(C.text(cx + 27.0 * math.sin(a), cy - 27.0 * math.cos(a) + 1.9, str(h), 5.2, weight=800))
        x, y = cx + 19.4 * math.sin(a), cy - 19.4 * math.cos(a)
        pic.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.4" fill="#ffffff" stroke="{C.INK}" stroke-width="0.55"/>')
    pic.add(C.text(cx, cy - 1.2, "my window", 4.4), C.text(cx, cy + 4.6, "clock", 4.4))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Four windows from above. Pointer at 12: bright. Pointer at 3: dark. Pointer at 6: bright. Pointer at 9: dark.", size=(128, 36), page=6, kind="science", state=STATE, shows_answer=True)
    for i, (h, w) in enumerate(((0, "at 12: bright"), (3, "at 3: dark"), (6, "at 6: bright"), (9, "at 9: dark"))):
        sc = C.Scene(P)
        window(sc, h, phone=False, table=False)
        pic.scene(sc, (90, 0), region=(-54, -54, 54, 54), box=(2.7 + 31.6 * i, 1.4, 27.8, 27.8))
        pic.add(C.text(16.6 + 31.6 * i, 33.7, w, 3.95, weight=800))
    return pic


def _pt(cx, cy, k=0.29):
    """a simple slanted view: x to the right, y into the page, z up"""
    return lambda x, y, z: (cx + k * (x + 0.45 * y), cy - k * (0.42 * y + z))


def science():
    pic = C.Picture("science", "Light goes up from the screen through two films. Left, at 12, both films point the same way: the wobbling light gets through both. Right, at 3, the upper film points across the lower one: the light stops there.",
                    size=(66, 45.5), page=6, kind="science", state=[], shows_answer=True)
    Z1, Z2, ZT = 30, 72, 108

    def wave(f, z0, z1, w=1.0, amp=14):
        n = 80
        ps = [f(amp * math.sin((z - z0) / 20 * math.tau), 0, z) for z in (z0 + (z1 - z0) * i / n for i in range(n + 1))]
        d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in ps)
        pic.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9}"/><path d="{d}" fill="none" stroke="{C.CORAL}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')

    def film(f, z, across):
        a, b = (17.5, 22.5) if across else (22.5, 17.5)
        q = [f(x, y * 1.35, z) for x, y in ((-a, -b), (a, -b), (a, b), (-a, b))]
        pic.add('<path d="M' + "L".join(f"{x:.2f},{y:.2f}" for x, y in q) + f'Z" fill="#a9b3be" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>')
        m, ends = (f(9, 0, z), ((9, -25, z), (9, 25, z))) if across else (f(0, -14, z), ((-17, -14, z), (17, -14, z)))
        for e in ends:
            pic.add(C.arrow(*m, *f(*e), w=0.9, hs=2.6))

    for cx, across, head in ((14.5, False, "at 12"), (51.5, True, "at 3")):
        f = _pt(cx, 39.6)
        q = [f(x, y, 0) for x, y in ((-26, -16), (26, -16), (26, 16), (-26, 16))]
        pic.add('<path d="M' + "L".join(f"{x:.2f},{y:.2f}" for x, y in q) + f'Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>')
        pic.add(C.arrow(*f(0, 0, 0), *f(0, 0, Z1 - 9), w=1.6, hs=3.6, colour=C.CORAL))
        film(f, Z1, False)
        wave(f, Z1 + 1, Z2 - 1)
        film(f, Z2, across)
        if across:
            pic.add(C.cross(*f(0, 0, Z2 + 18), 6))
        else:
            wave(f, Z2 + 1, ZT)
        pic.add(C.text(cx, 5.6, head, 4.6, weight=800))
    pic.add(C.text(33, 42.2, "screen"), C.text(33, 37.2, "light"), C.text(33, 27.8, "film in"), C.text(33, 32, "the base"), C.text(33, 15.6, "film in"), C.text(33, 19.8, "the dial"))
    return pic


def tape():
    sc = C.Scene(P)
    sc.put("table", at=(0, 0, -14.3))
    sc.put("phone", at=(0, 0, -8.3)); sc.put("screen", at=(0, 0, -0.3))
    b = sc.put("base")
    film_in(sc, glow=ON_WHITE)
    sc.put("lid", at=(0, 0, 30), see=True)
    P.add("strip", lambda: C.block(20, 80, 0.4), "#fff3c4", id=None)
    for i in range(3):
        for j in range(i + 1):
            sc.put("strip", at=(-24 + 24 * i + j * 1.6, 0, 31.3 + 0.5 * j), colour=("#fbf3da", "#f1e2b4", "#e4cd88")[j])
    z = 31.3 + 40
    up = C.Scene(P)                         # drawn on top of the see-through lid
    d = up.put("dial", at=(0, 0, z), rz=-90)
    film_in(up, z, 3, glow=ON_WHITE)
    pic = C.Picture("tape", "The base lies on the phone. Above it a see-through lid with three strips of tape: 1, 2 and 3 layers. Above the lid the dial, its pointer at 3. Arrows show that the lid goes on the base and the dial on the lid.",
                    size=(60, 45), page=6, kind="try", state=STATE, shows_answer=True)
    fr = pic.scene(sc, (48, 0), region=(-93, -47.6, 93, 91.9), box=(0, 0, 60, 45))
    fu = pic.scene(up, (48, 0), region=(-93, -47.6, 93, 91.9), box=(0, 0, 60, 45))
    for i in range(3):
        x, y = fr.w((-24 + 24 * i + i * 0.8, -33, 32.5))
        pic.add(C.boxed(x, y, str(i + 1)))
    for x0, z0, z1, t in ((-46, 78, 40, "lid.top"), (62, 38, 4, "base.top")):
        a, b_ = fr.w((x0, 0, z0)), fr.w((x0, 0, z1))
        pic.arrow(fr, (a[0], a[1]), (b_[0], b_[1]), t, w=1.3, hs=3.6)
    pic.pointer(fu, 52.5, 5.5, "dial", d.pt((-20, 28, N["dial_h"])))
    pic.pointer(fr, 6.5, 37, "lid", (-52, -38, 31.2))
    pic.pointer(fr, 52.5, 41, "base", rim(4.6, 50, N["top"]))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-cut": adult_cut, "adult-film": adult_film, "adult-align": adult_align, "adult-safe": adult_safe,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
        "step-5": step5, "step-6": step6, "step-7": step7, "record": record, "answer": answer, "science": science, "tape": tape}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
