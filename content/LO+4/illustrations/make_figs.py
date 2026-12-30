#!/usr/bin/env python3
"""The pictures of the card LO+4 "The Five-and-One Bead Counter", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/LO+4/illustrations/make_figs.py [name ...]   (SHEET=3: a contact sheet too)
World frame of the CAD: x to the right, y away from the child, z up; the middle bar lies from y = 0 to 7.
Every bead stands where the CAD's own positions(number) puts it. Before page 6 no picture shows 10 except as one of three equal guesses.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (56, 0)                            # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("LO+4")
M = P.cad("experiments/LO+4/cad/lo_plus_4.py")
I = P.num("nums", lambda: dict(h=M.BEAD_H, bl=M.BEAD_L, bw=M.BEAD_W, low=M.LOW_LEN, up=M.UP_LEN, bar=M.BAR_L, end=M.END_L, fw=M.FRAME_W,
                               md=M.MARK_DEPTH, win=M.window_y(), xs=[M.rod_x(i) for i in range(3)], rt=M.ROD_TOP))
MARK = [I["h"] - I["md"]]
BEAD = "#45a870"                          # a lighter leaf green: in greyscale the 1-beads stand off from the frame


class Whole:
    """a solid whose drawn faces are all there. tools/cadfig.py can lose a long thin face when it joins the triangles of the face
    (here: one slope of each long rod); which corner of a triangle comes first decides it. Every order is tried, and the area
    of the drawn faces must equal the area of the solid."""

    def __init__(self, solid):
        self.solid = solid

    def tessellate(self, tol, ang):
        vs, ts = self.solid.tessellate(tol, ang)
        V = C.np.array([[v.X, v.Y, v.Z] for v in vs], float)
        for k in range(3):
            F = C.np.roll(C.np.array(ts, int), k, axis=1)
            t = V[F]
            whole = C.np.linalg.norm(C.np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1).sum() / 2
            if abs(sum(f[0].area for f in C._planes_faces(V, F, [])[2]) - whole) < 1.0:
                return vs, F.tolist()
        raise ValueError("a face of the part is lost in the drawing")


P.add("frame", lambda: Whole(M.frame()), C.SKY, marks=MARK, halo=C.PAPER)
P.add("bead_1", lambda: Whole(M.bead("1")), BEAD, marks=MARK, label="1-bead", halo=C.PAPER)
P.add("bead_5", lambda: Whole(M.bead("5")), C.SUN, marks=MARK, label="5-bead", halo=C.PAPER)
P.add("box", lambda: C.block(118, 124, 20) - __import__("build123d").Pos(0, 0, 3) * C.block(112, 118, 40), "#e9d9bb", id=None)
X1 = I["xs"][2]
P.sub("tens_rod", "frame", [((-17, 0, 0), (-1, 0, 0)), ((17, 0, 0), (1, 0, 0)), ((0, I["bar"], 0), (0, 1, 0)), ((0, -45, 0), (0, -1, 0))], label="rod marked 10")
P.sub("near_rod", "frame", [((X1 - 14, 0, 0), (-1, 0, 0)), ((X1 + 14, 0, 0), (1, 0, 0)), ((0, -0.5, 0), (0, 1, 0)), ((0, -48, 0), (0, -1, 0))], label="rod marked 1")
P.add("table", lambda: C.block(130, 120, 8), "#ead9bd", id=None)
X = I["xs"]
ALL = ["frame", "bead_1", "bead_5"]
LOW0, LOW1 = I["win"][0]
UP0, UP1 = I["win"][1]
YN1 = (LOW0 + LOW1 - I["bl"]) / 2          # a bead's lower edge when it stands over the narrow place, child's side
YN5 = (UP0 + UP1 - I["bl"]) / 2


def pos(n):
    return P.num(f"pos{n}", lambda n=n: [(k, i, j, bool(b), (float(p[0]), float(p[1]))) for k, i, j, b, p in M.positions(n)])


def counter(n=0, sc=None, only=lambda k, i, j: True, ghost=None):
    """the counter showing n, with the CAD's own bead places; returns the scene and the beads by (kind, rod, k)"""
    sc = sc or C.Scene(P)
    sc.put("frame")
    b = {}
    for k, i, j, _, (x, y) in pos(n):
        if only(k, i, j):
            b[(k, i, j)] = sc.put("bead_" + k, at=(x, y, 0))
    return sc, b


def top(it, dx=0.0, dy=0.0):
    return it.pt((dx, I["bl"] / 2 + dy, I["h"]))


# ---------------------------------------------------------------- page 1
def hero():
    sc, b = counter(9)
    pic = C.Picture("hero", "The finished bead counter lies flat. A blue frame has three rods and a middle bar marked 100, 10 and 1. On each rod sit one yellow bead marked 5 behind the bar "
                    "and four green beads marked 1 in front of it. On the rod marked 1 all five beads touch the bar: it shows 9.",
                    size=(182, 100), page=1, kind="cover", state=ALL, shows_answer=False, hides="it shows 9, the number the question starts from")
    fr = pic.scene(sc, (46, -20), room=(0, 22, 0, 30))
    for x, y, t, at in ((21, 17, "5-bead", top(b[("5", 0, 0)], -11)), (21, 40, "middle bar", (-I["fw"] / 2 + 5, 3.5, I["h"])), (21, 58, "rod", (X[0], -5, I["rt"])),
                        (21, 78, "1-bead", top(b[("1", 0, 2)], -11))):
        pic.pointer(fr, x, y, t, at)
    pic.add(C.hand(*fr.w(top(b[("1", 2, 3)], 4.5, -2)), 1.35, -24, "point"))
    pic.add(C.boxed(161, 20, "This is 9.", size=5.6))
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("frame", at=(0, 0, 0))
    for r in range(6):
        for c in range(2):
            sc.put("bead_1", at=(76 + 38 * c, -66 + 16 * r, 0))
    for c in range(3):
        sc.put("bead_5", at=(-38 + 38 * c, -92, 0))
    pic = C.Picture("parts", "The printed parts laid out: one frame with three rods, twelve beads marked 1 and three beads marked 5.", size=(98, 80), page=1, kind="bom", state=ALL, shows_answer=False)
    fr = pic.scene(sc, (72, 0), room=(8.5, 1, 1, 1))
    pic.add(C.boxed(fr.w((0, 0, 0))[0], 6.4, "1 frame"), C.boxed(fr.w((95, 0, 0))[0], 6.4, "12 × 1-bead"), C.boxed(*fr.w((97, -86, 0)), "3 × 5-bead"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
A = 82


def adult_clean():
    sc = C.Scene(P)
    it = sc.put("bead_1", at=(0, 0, 10), tilt=[("x", 180)])
    pic = C.Picture("adult-clean", "A bead turned over. Its groove runs across the underside, from one long side to the other.", size=(A, 46), page=2, kind="inset", state=["bead_1"], shows_answer=False, hides="nothing: one bead")
    fr = pic.scene(sc, (46, -28), room=(8, 9, 1, 9))
    pic.pointer(fr, 41, 5.5, "groove: peel strings and lips here", it.pt((0.6, 7, 5.6)))
    return pic


def adult_fit():
    sc = C.Scene(P)
    sc.put("frame")
    bd = sc.put("bead_1", at=(X[2], YN1, LIFT))
    pic = C.Picture("adult-fit", "A bead marked 1 is held over the narrow place of the rod marked 1. An arrow points straight down. Each rod has two narrow places, one on each side of the middle bar.", size=(A, 66), page=2, kind="inset",
                    state=["frame", "bead_1"], shows_answer=False, hides="nothing: one bead")
    fr = pic.scene(sc, VIEW, room=(0, 0, 0, 20))
    pic.arrow(fr, bd.pt((0, 0, -2)), (X[2], YN1 + 2, I["rt"]), "frame.narrow place, 1-beads, 1 rod", w=1.5, hs=4.2)
    for y in ((UP0 + UP1) / 2, (LOW0 + LOW1) / 2):
        pic.add(C.leader(13, 33, *fr.w((X[0], y, I["rt"]))))
    pic.add(C.boxed(12, 30.4, "narrow"), C.boxed(12, 35.9, "places"))
    return pic


def adult_count():
    sc = C.Scene(P)
    for r in range(4):
        for c in range(3):
            sc.put("bead_1", at=(36 * c, -16 * r, 0))
    for r in range(3):
        sc.put("bead_5", at=(36 * 3 + 12, -16 * r, 0))
    pic = C.Picture("adult-count", "Fifteen beads in rows: twelve marked 1 and three marked 5.", size=(A, 45), page=3, kind="inset", state=["bead_1", "bead_5"], shows_answer=False, hides="nothing: loose beads")
    fr = pic.scene(sc, (62, 0), room=(7, 0, 0, 0))
    pic.add(C.boxed(fr.w((36, 0, 0))[0], 6, "12"), C.boxed(fr.w((120, 0, 0))[0], 6, "3"))
    return pic


def drop(sc):
    """thin dashed lines from the ends of the held bead straight down to where it lands"""
    for s in (-1, 1):
        x = X[2] + s * (I["bw"] / 2 - 0.5)
        sc.line((x, YN1, LIFT), (x, YN1, 0))


def adult_off():
    sc, b = counter(0)
    it = b[("1", 2, 0)]
    it.at = it.at * 0 + [X[2], YN1, LIFT]
    pic = C.Picture("adult-off", "A bead marked 1 is lifted straight up from the narrow place of the rod marked 1. Dashed lines show where it came from. An arrow points straight up to it.", size=(A, 62), page=2, kind="inset", state=ALL, shows_answer=False, hides="it shows 0")
    drop(sc)
    fr = pic.scene(sc, VIEW)
    pic.arrow(fr, (X[2] + 9.5, YN1, 1), it.pt((9.5, 0, -0.5)), "bead_1 (straight up)", w=1.5, hs=4.2)
    return pic


def adult_table():
    sc = C.Scene(P)
    sc.put("table", at=(0, -14, -8.02))
    counter(0, sc)
    pic = C.Picture("adult-table", "The counter lies flat on a hard table. The longer rods point to the child.", size=(A, 70), page=3, kind="inset", state=ALL, shows_answer=False, hides="it shows 0")
    fr = pic.scene(sc, (52, 0), room=(0, 0, 7.5, 0))
    pic.add(C.boxed(41, 64.5, "the child sits here"))
    return pic


def adult_store():
    sc = C.Scene(P)
    sc.put("box", at=(0, -14, -3.05))
    counter(0, sc)
    pic = C.Picture("adult-store", "The counter lies flat in a box, all 15 beads on its rods.", size=(A, 63), page=3, kind="inset", state=ALL, shows_answer=False, hides="it shows 0")
    pic.scene(sc, (62, 0))
    return pic


# ---------------------------------------------------------------- page 4: build
S = (88.5, 66)
LIFT = 31                                 # a held bead hangs this far above the table


def region(v=VIEW, z=LIFT + I["h"]):
    """the same frame for steps 1 to 4: the whole counter and the air a held bead needs"""
    sc, _ = counter(0)
    sc.put("bead_1", at=(X[2], YN1, z - I["h"]))
    sc.put("bead_5", at=(X[2], YN5, z - I["h"]))
    b = C.Proj(sc, v).bounds()
    return (b[0] - 1, b[1] - 1, b[2] + 1, b[3] + 1)


def step_pic(name, alt, sc, n, state, new=(), **k):
    pic = C.Picture(name, alt, size=S, page=4, kind="build", step=n, state=state, new=new, shows_answer=False, hides=k.pop("hides", "no number yet"))
    fr = pic.scene(sc, VIEW, box=(1.6, 6.4, 57.5, 58), region=region())
    return pic, fr


def step1():
    sc = C.Scene(P)
    sc.put("frame")
    pic, fr = step_pic("step-1", "Step 1: the frame lies flat, 100, 10 and 1 the right way up. An arrow points from the longer rods to the child.", sc, 1, ["frame"], [("frame", 1)])
    pic.arrow(fr, (17.5, -18, 0), (17.5, -I["low"] - 1, 5), "frame.end bar near the child", w=1.6, hs=4.6)
    pic.add(C.text(75, 46, "longer rods"), C.text(75, 51, "to you"))
    return pic


def step2():
    sc = C.Scene(P)
    sc.put("frame")
    bd = sc.put("bead_1", at=(X[2], YN1, LIFT))
    drop(sc)
    pic, fr = step_pic("step-2", "Step 2: a child's hand holds a bead marked 1 over the narrow place of the rod marked 1. An arrow points straight down. Dashed lines show where the bead lands. A close-up from the front shows the groove in the underside of the bead, just above the narrow place of the rod.",
                       sc, 2, ["frame", "bead_1"], [("bead_1", 1)])
    pic.add(C.hand(*fr.w(bd.pt((I["bw"] / 2 - 2, 6, 5))), 0.95, 30, "pinch"))
    pic.arrow(fr, bd.pt((0, 0, -2.5)), (X[2], LOW0 + 1, I["rt"]), "frame.narrow place, 1-beads, 1 rod", w=1.5, hs=4)
    z = C.Scene(P)
    z.put("near_rod")                     # only the child's side of the rod, seen lower than in the main view: the groove shows against the air
    zb = z.put("bead_1", at=(X[2], YN1, 17))
    c = pic.zoom(None, (X[2], YN1, 14), 17.5, (73, 43.6), 14, sc=z, view=(30, 0))
    pic.add(C.leader(80, 28, *c.w(zb.pt((0, 0, 3.2)))), C.boxed(78.6, 28, "groove"))
    pic.add(C.leader(73.4, 60.5, *c.w((X[2], LOW0 + 4, I["rt"]))), C.boxed(72.9, 61, "narrow place"))
    return pic


def step3():
    sc, b = counter(0, only=lambda k, i, j: k == "1")
    pic, fr = step_pic("step-3", "Step 3: four beads marked 1 lie on each rod, on the child's side of the middle bar, all slid towards the child. An arrow shows the way they slide.",
                       sc, 3, ["frame", "bead_1"], [("bead_1", 11)])
    pic.arrow(fr, (X[2] + 9, 0, I["h"]), top(b[("1", 2, 0)], 9, 1), "bead_1 (towards the child)", w=1.4, hs=3.6)
    pic.add(C.text(75, 45, "4 on"), C.text(75, 50, "each rod"))
    return pic


def step4():
    sc, b = counter(0)
    pic, fr = step_pic("step-4", "Step 4: one bead marked 5 lies on each rod behind the middle bar, slid away from the bar. No bead touches the bar. A label points to the narrow place of the rod, behind the bar.",
                       sc, 4, ALL, [("bead_5", 3)], hides="it shows 0")
    pic.arrow(fr, (X[2] - 10, I["bar"], I["h"]), top(b[("5", 2, 0)], -10, -2), "bead_5 (away from the bar)", w=1.4, hs=3.6)
    pic.pointer(fr, 72.6, 34, "narrow place", (X[2], UP0 + 3, I["rt"]))
    pic.add(C.text(75, 24, "1 on"), C.text(75, 29, "each rod"))
    return pic


# ---------------------------------------------------------------- page 5: try
T = (57, 57.5)


def show(name, n, alt, page=5, size=T, box=None, view=VIEW, **k):
    sc, b = counter(n)
    pic = C.Picture(name, alt, size=size, page=page, state=ALL, **k)
    fr = pic.scene(sc, view, box=box or (1.6, 1.6, size[0] - 3.2, size[1] - 3.2))
    return pic, fr, b


def pushed(pic, fr, b):
    """a finger on the lowest bead of the rod marked 1, and the arrow of its way up to the bar"""
    it = b[("1", 2, 3)]
    pic.add(C.hand(*fr.w(top(it, 4.5, -1)), 0.8, -72, "point"))
    pic.arrow(fr, (X[2] - 9, -I["low"] - 2, 5), top(it, -9, -5), "bead_1 (up to the bar)", w=1.4, hs=4)


def shows(pic, n):
    pic.add(C.boxed(28.5, 6.2, f"This is {n}.", size=4.6))


TB = (1.6, 10.4, 53.8, 45.6)


def step5():
    pic, fr, b = show("step-5", 4, "Step 5: on the rod marked 1 the four beads marked 1 touch the middle bar. A finger pushed the lowest one up. All other beads stay away from the bar. It shows 4.", box=TB, kind="try", step=5, shows_answer=False, hides="it shows 4")
    pushed(pic, fr, b)
    shows(pic, 4)
    return pic


def step6():
    pic, fr, b = show("step-6", 5, "Step 6: on the rod marked 1 only the bead marked 5 touches the middle bar. The four beads marked 1 are back near the child. It shows 5.", box=TB, kind="try", step=6, shows_answer=False, hides="it shows 5")
    pic.arrow(fr, (X[2] + 9, I["bar"] + I["up"] + 1, 5), top(b[("5", 2, 0)], 9, 1), "bead_5 (to the bar)", w=1.4, hs=4)
    pic.arrow(fr, (X[2] + 9, 0, I["h"]), top(b[("1", 2, 0)], 9, 0), "bead_1 (back to the child)", w=1.4, hs=4)
    shows(pic, 5)
    return pic


def step7():
    pic, fr, b = show("step-7", 9, "Step 7: on the rod marked 1 the bead marked 5 and all four beads marked 1 touch the middle bar. It shows 9.", box=TB, kind="try", step=7, shows_answer=False, hides="it shows 9: the rod is full")
    pushed(pic, fr, b)
    shows(pic, 9)
    return pic


G = (57, 50)


def guess(ch, n, alt):
    pic, fr, b = show("guess-" + ch, n, alt, size=G, kind="guess", shows_answer=False, hides="one of three equal guesses; no number and no mark says which is right")
    return pic, fr, b


def guess_a():
    pic, fr, b = guess("a", 9, "Guess A: all five beads on the rod marked 1 touch the bar. A question mark stands below them, with an arrow up: more beads?")
    up(pic, fr, b[("1", 2, 3)], "bead_1 (more beads up)")
    pic.add(C.badge(*fr.w((X[2] + 9, -I["low"] + 5, 4)), "?", r=2.9))
    return pic


def up(pic, fr, it, what):
    pic.arrow(fr, (it.at[0] - 10, it.at[1] - 17, 5), top(it, -10, -2), what, w=1.4, hs=3.8)


def guess_b():
    pic, fr, b = guess("b", 19, "Guess B: all five beads on the rod marked 1 touch the bar, and one bead marked 1 on the rod marked 10 touches it too.")
    up(pic, fr, b[("1", 1, 0)], "bead_1 (up on the rod marked 10)")
    return pic


def guess_c():
    pic, fr, b = guess("c", 10, "Guess C: no bead on the rod marked 1 touches the bar. One bead marked 1 on the rod marked 10 touches it. On the rod marked 1 an arrow points up at the bead marked 5 and one points down at the beads marked 1: all go away from the bar.")
    up(pic, fr, b[("1", 1, 0)], "bead_1 (up on the rod marked 10)")
    pic.arrow(fr, (X[2] + 10, 0, I["h"]), top(b[("1", 2, 0)], 10, 0), "bead_1 (back to the child)", w=1.4, hs=3.8)
    pic.arrow(fr, (X[2] + 10, I["bar"] + 1, I["h"]), top(b[("5", 2, 0)], 10, -1), "bead_5 (away from the bar)", w=1.2, hs=3.2)
    return pic


def step9():
    sc, b = counter(0)
    pic = C.Picture("step-9", "Step 9: the counter with a question-mark card over its beads. Two labels point to the marks 10 and 1 on the middle bar. Rod 10: a 1-bead is worth 10. Rod 1: a 1-bead is worth 1.",
                    size=(88.5, 51), page=5, kind="try", step=9, state=ALL, shows_answer=False, hides="a question-mark card covers what the child finds")
    fr = pic.scene(sc, VIEW, box=(1.6, 1.8, 54, 47.4))
    for ya, yb, zb, q in ((I["bar"] + I["up"] + 1, I["bar"] + 4, I["h"], 9), (-7, -I["low"] + 1, 0, 14)):      # behind the bar, and in front of it
        (x0, y0), (x1, y1) = fr.w((-I["fw"] / 2 - 1, ya, I["h"])), fr.w((I["fw"] / 2 + 1, yb, zb))
        pic.add(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="1.6" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>', C.text((x0 + x1) / 2, (y0 + y1) / 2 + q * 0.36, "?", q, weight=800))
    for y, i, dx, t in ((11, 1, 6, "10"), (37, 2, 3, "1")):
        pic.add(C.leader(73, y, *fr.w((X[i] + dx, 3.5, I["h"]))), f'<rect x="58.6" y="{y - 8.4}" width="28.4" height="16.8" rx="1.6" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>')
        pic.add(*(C.text(72.8, y - 3.6 + 5.2 * k, s) for k, s in enumerate((f"rod {t}:", "a 1-bead is", f"worth {t}"))))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic, fr, b = show("answer", 10, "The counter shows 10: one bead marked 1 on the rod marked 10 touches the middle bar. The rod marked 1 is clear.", page=6, size=(84, 50),
                      box=(1.6, 1.6, 57, 46.8), kind="science", shows_answer=True)
    pic.pointer(fr, 72, 14, "one ten", top(b[("1", 1, 0)], 12))
    pic.pointer(fr, 72, 26, "clear", (X[2], -5, I["rt"]))
    pic.add(C.text(72, 43, "10", 11, weight=900))
    return pic


def torn(fr, p, q, out):
    """a break line from world point p to q: the part goes on past it. out: the picture direction (dx, dy) of the missing piece"""
    (x0, y0), (x1, y1) = fr.w(p), fr.w(q)
    z = [(x0 + (x1 - x0) * t + out[0] * d, y0 + (y1 - y0) * t + out[1] * d) for t, d in ((0, 0), (0.38, 0), (0.46, -0.9), (0.54, 0.9), (0.62, 0), (1, 0))]
    far = [(x1 + 2.2 * out[0], y1 + 2.2 * out[1]), (x0 + 2.2 * out[0], y0 + 2.2 * out[1])]
    j = lambda ps: " ".join(f"{a:.2f},{b:.2f}" for a, b in ps)
    return (f'<polygon points="{j(z + far)}" fill="{C.BG}"/><polyline points="{j(z)}" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round" stroke-linecap="round"/>')


def science():
    sc = C.Scene(P)
    for r, n in enumerate((4, 3, 3)):
        for c in range(n):
            sc.put("bead_1", at=(-141.5 + 34 * c + (4 - n) * 17, -20 - 14 * r, 0))
    sc.put("tens_rod", at=(22, -8, 0))
    sc.put("bead_1", at=(22, -20, 0))
    pic = C.Picture("science", "Ten beads marked 1, ten ones, are swapped for one bead marked 1 on the rod marked 10, one ten.", size=(88.5, 37), page=6, kind="science", state=["bead_1", "frame"], shows_answer=True)
    fr = pic.scene(sc, (78, 0), box=(1.8, 9.6, 84.9, 25), region=(-157, -48, 41, 4))
    pic.add(C.boxed(fr.w((-90.5, 0, 0))[0], 6, "ten ones"), C.boxed(min(fr.w((22, 0, 0))[0], 77.6), 6, "one ten"))
    pic.add(torn(fr, (22 - 7, -51, I["rt"]), (22 + 7, -51, I["rt"]), (0, 1)))
    a, b = fr.w((-21, -31, 4)), fr.w((3, -31, 4))
    pic.add(C.arrow(a[0], a[1], b[0], b[1], w=1.7, hs=4.6), C.text((a[0] + b[0]) / 2, a[1] - 3.2, "swap", 3.9))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-clean": adult_clean, "adult-fit": adult_fit, "adult-count": adult_count, "adult-off": adult_off, "adult-table": adult_table, "adult-store": adult_store,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7,
        "guess-a": guess_a, "guess-b": guess_b, "guess-c": guess_c, "step-9": step9, "answer": answer, "science": science}
if __name__ == "__main__":
    pics = []
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
            pics.append(r)
    man.write()
    if os.environ.get("SHEET"):
        W, H, body = C.sheet(pics, cols=int(os.environ["SHEET"]))
        p = os.path.join(C.ROOT, "scratch", "LO+4", "sheet.svg")
        open(p, "w", encoding="utf-8").write(C.svg(W, H, body))
        import render
        render.svg_to_png(p, p[:-4] + ".png", 2000)
