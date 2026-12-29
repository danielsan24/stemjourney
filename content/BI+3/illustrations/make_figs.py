#!/usr/bin/env python3
"""The pictures of the card BI+3 "Damp or Dry?", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/BI+3/illustrations/make_figs.py [name ...]
World frame of the CAD: x from room A (damp) to room B (dry), the child at -y, z up; the base stands on z = 0.
The woodlice are flat drawings laid on the floor of the scene, 15 mm long at the scale of the scene (grown ones are 8 to 18 mm).
Before page 6 no picture shows more woodlice in one room than in the other, except the three guesses, which are dashed.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (50, -16)                          # the one viewpoint of the pod
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("BI+3")
M = P.cad("experiments/BI+3/cad/bi_plus_3.py")
I = P.num("nums", lambda: dict(floor=M.FLOOR, wh=M.WALL_H, lt=M.LID_T, tab=M.TAB_T, deep=M.LETTER_DEEP, tw=M.TOWEL, bl=M.BASE_L, bw=M.BASE_W, rim=M.RIM_T,
                               tl=M.TAB_L, wl=M.WALL_L, ww=M.WALL_W, wt=M.WALL_T, foot=M.FOOT, bar=M.BAR_W, barh=M.BAR_H, rib=M.RIB_W, liph=M.LIP_H))
T = 0.6                                   # pressed paper, mm: inside the CAD's range 0.3 to 1.2
TX = I["rib"] / 2 + I["tw"] / 2 + 0.4     # middle of a paper square
WZ = I["floor"] + T                       # the wall stands on the paper
LZ = WZ + I["wh"] + I["lt"] + 0.01        # the lid, turned over
TABX = I["bl"] / 2 + I["rim"] + I["tl"] / 2
ROOMX = I["bar"] / 2 + (I["wl"] / 2 - I["wt"] - I["bar"] / 2) / 2
DAMP, DRY, CLAY, GRASS, SOIL = "#a9cfe8", "#ffffff", "#c9754c", "#e6eedd", "#b59a80"
LOUSE = "#7d8794"

P.add("base", lambda: M.base(), C.SKY, marks=[lambda N, c: N[2] > 0.95 and abs(c[2] - 1.2) < 0.05 and abs(c[0]) > 69], halo=C.PAPER)
P.add("wall", lambda: M.wall(), C.SUN)
P.add("lid", lambda: M.lid(), C.PLUM)


def drop_pts(x, y, s):
    return [(x + s * 0.55 * math.sin(a), y - s * 0.55 * math.cos(a) - s * 0.2, T) for a in [math.radians(d) for d in range(-130, 131, 26)]] + [(x, y + s, T)]


def paper(damp):
    n = 5
    k = I["tw"] / n
    out = []
    for i in range(n):
        for j in range(n):
            x, y = (i - (n - 1) / 2) * k, (j - (n - 1) / 2) * k
            if damp:
                out.append((drop_pts(x, y, 2.9), "#2f6fb0"))
            else:
                out.append(([(x + 0.9 * math.cos(a), y + 0.9 * math.sin(a), T) for a in [math.radians(d) for d in range(0, 360, 45)]], "#b9c1ca"))
    return out


P.add("damp", lambda: C.block(65, 65, 0.6), DAMP, id=None, label="damp paper", decals=paper(True))
P.add("dry", lambda: C.block(65, 65, 0.6), DRY, id=None, label="dry paper", decals=paper(False))
P.add("flowerpot", lambda: C.turned([(0, 0), (42, 0), (54, 78), (60, 78), (61, 100), (54, 100), (53, 84), (0, 84)]), CLAY, id=None)
P.add("yoghurt", lambda: C.cup(70, 80, 1.6, d_bottom=52), "#e9eef6", id=None)
P.add("card", lambda: C.block(1.4, 100, 80), "#f6e3b4", id=None)
P.add("bowl", lambda: C.cup(130, 55, 3, d_bottom=70), C.LEAF, id=None)


# ---------------------------------------------------------------- drawn things
def louse(fr, at, ang=0.0, L=15.0, ghost=False, lift=0.0, rest=False):
    """a woodlouse lying on the scene's floor at world point `at`, its head along `ang` (deg from +x)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    k = L / 12.0

    def mat(z):
        o = fr.w((at[0], at[1], at[2] + z))
        u = fr.w((at[0] + ca * k, at[1] + sa * k, at[2] + z))
        v = fr.w((at[0] - sa * k, at[1] + ca * k, at[2] + z))
        return f"matrix({u[0] - o[0]:.4f},{u[1] - o[1]:.4f},{v[0] - o[0]:.4f},{v[1] - o[1]:.4f},{o[0]:.3f},{o[1]:.3f})"
    w = 1 / (fr.s * k)                      # one paper mm in the drawing's own units
    return louse_svg(mat(0.3 + lift), mat(1.6 + lift), w, ghost, rest)


def louse_flat(x, y, s=1.0, ang=0.0, rest=False):
    """the same woodlouse seen from above, 12 s mm long"""
    a = math.radians(ang)
    m = f"matrix({s * math.cos(a):.4f},{-s * math.sin(a):.4f},{-s * math.sin(a):.4f},{-s * math.cos(a):.4f},{x:.2f},{y:.2f})"
    return louse_svg(m, m, 1 / s, False, rest)


def louse_svg(low, top, w, ghost, rest=False):
    legs = ""
    for i in range(7):
        x = 3.3 - i * 1.15
        lean = 0.5 - i * 0.28
        for s in (-1, 1):
            legs += f"M{x:.2f},{s * 2.2:.2f}L{x + lean:.2f},{s * (3.5 if not rest else 3.2):.2f}"
    feel = "M5.0,0.8L6.8,2.0L8.2,1.7M5.0,-0.8L6.8,-2.0L8.2,-1.7" if not rest else "M5.0,0.8L6.4,1.9L7.2,2.6M5.0,-0.8L6.4,-1.9L7.2,-2.6"
    tail = "M-5.4,0.7L-6.8,1.2M-5.4,-0.7L-6.8,-1.2"
    body = "M5.6,0C5.6,1.2 5.0,1.6 4.4,1.7C3.0,2.9 -2.4,3.1 -4.2,1.9C-5.4,1.2 -5.8,0.6 -5.8,0C-5.8,-0.6 -5.4,-1.2 -4.2,-1.9C-2.4,-3.1 3.0,-2.9 4.4,-1.7C5.0,-1.6 5.6,-1.2 5.6,0Z"
    if ghost:
        return (f'<g transform="{top}"><path d="{body}" fill="#ffffff" fill-opacity="0.75" stroke="{C.INK}" stroke-width="{0.42 * w:.3f}" stroke-dasharray="{1.0 * w:.2f} {0.7 * w:.2f}"/>'
                f'<path d="{feel}" fill="none" stroke="{C.INK}" stroke-width="{0.35 * w:.3f}"/></g>')
    seg = "".join(f"M{x:.2f},{-h:.2f}Q{x - 0.9:.2f},0 {x:.2f},{h:.2f}" for x, h in ((3.9, 1.8), (2.6, 2.3), (1.3, 2.6), (0.0, 2.7), (-1.3, 2.65), (-2.6, 2.4), (-3.8, 1.95)))
    return (f'<g transform="{low}"><path d="{legs}{feel}{tail}" fill="none" stroke="{C.INK}" stroke-width="{0.3 * w:.3f}" stroke-linecap="round" stroke-linejoin="round"/></g>'
            f'<g transform="{top}"><path d="{body}" fill="{LOUSE}" stroke="{C.INK}" stroke-width="{0.38 * w:.3f}" stroke-linejoin="round"/>'
            f'<path d="{seg}" fill="none" stroke="{C.INK}" stroke-width="{0.2 * w:.3f}"/>'
            f'<path d="M2.2,1.0C0.5,1.5 -1.8,1.5 -3.2,1.0" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="{0.35 * w:.3f}" stroke-linecap="round"/></g>')


def ground(pic, tufts=(), colour=GRASS):
    o = f'<rect x="0" y="0" width="{pic.w}" height="{pic.h}" fill="{colour}"/>'
    for x, y in tufts:
        o += f'<path d="M{x},{y}q-0.6,-2.4 -2.2,-3.4M{x},{y}q0,-2.8 0.3,-4.4M{x},{y}q0.8,-2.2 2.4,-3" fill="none" stroke="#7fa06c" stroke-width="0.6" stroke-linecap="round"/>'
    pic.under.insert(0, o)


def patch(fr, c, rx, ry, colour=SOIL, z=0.0, edge=True):
    """a flat round patch on the ground"""
    q = [fr.w((c[0] + rx * math.cos(a) * (1 + 0.04 * math.sin(3 * a)), c[1] + ry * math.sin(a) * (1 + 0.05 * math.cos(4 * a)), z)) for a in [2 * math.pi * i / 60 for i in range(60)]]
    return f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in q)}Z" fill="{colour}"' + (f' stroke="{C.INK}" stroke-width="0.3" stroke-opacity="0.5"/>' if edge else "/>")


def leaves(fr, at, s=1.0):
    """a plant that grows out of the flowerpot"""
    x, y = fr.w(at)
    o = ""
    for a, L in ((152, 15), (28, 15), (122, 19), (58, 19), (90, 21), (196, 17), (-14, 17)):
        o += f'<g transform="translate({x:.2f},{y:.2f}) rotate({90 - a}) scale({s})"><path d="M0,0C-4.6,{-L * 0.4:.1f} -3.2,{-L * 0.8:.1f} 0,{-L}C3.2,{-L * 0.8:.1f} 4.6,{-L * 0.4:.1f} 0,0Z" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="{0.4 / s:.2f}"/><path d="M0,0V{-L * 0.8:.1f}" stroke="{C.INK}" stroke-width="{0.25 / s:.2f}"/></g>'
    return o


def clock(x, y, r, minute=None, word=None):
    """a kitchen timer: the dark slice is the time gone, of 12 minutes shown on a 60-minute face"""
    o = f'<rect x="{x - 1.1:.2f}" y="{y - r - 1.8:.2f}" width="2.2" height="2" fill="{C.INK}"/><circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.7"/>'
    if minute:
        a = math.radians(minute * 6)
        o += f'<path d="M{x:.2f},{y:.2f}V{y - r * 0.86:.2f}A{r * 0.86:.2f},{r * 0.86:.2f} 0 0 1 {x + r * 0.86 * math.sin(a):.2f},{y - r * 0.86 * math.cos(a):.2f}Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/>'
    for i in range(12):
        a = math.radians(30 * i)
        o += f'<path d="M{x + r * 0.84 * math.sin(a):.2f},{y - r * 0.84 * math.cos(a):.2f}L{x + r * 0.95 * math.sin(a):.2f},{y - r * 0.95 * math.cos(a):.2f}" stroke="{C.INK}" stroke-width="0.35"/>'
    if minute is None:
        o += f'<path d="M{x:.2f},{y:.2f}V{y - r * 0.7:.2f}" stroke="{C.INK}" stroke-width="0.8" stroke-linecap="round"/>'
    o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{C.INK}"/>'
    return o + (C.text(x, y + r + 4.4, word) if word else "")


def pod(wall=0.0, lid=None, swap=False, sc=None, at=(0, 0, 0), damp=0.0, paper_in=True, base=True):
    """the pod; wall / lid / damp: how far that thing is lifted (None: not there)"""
    sc = sc or C.Scene(P)
    o = {}
    X, Y, Z = at
    if base:
        o["base"] = sc.put("base", at=at)
    if paper_in:
        a, b = ("dry", "damp") if swap else ("damp", "dry")
        o[a] = sc.put(a, at=(X - TX, Y, Z + I["floor"] + damp))
        o[b] = sc.put(b, at=(X + TX, Y, Z + I["floor"]))
    if wall is not None:
        o["wall"] = sc.put("wall", at=(X, Y, Z + WZ + wall))
    if lid is not None:
        o["lid"] = sc.put("lid", at=(X, Y, Z + LZ + lid), tilt=[("x", 180)])
    return sc, o


FL = I["floor"] + T                         # the floor the woodlice walk on
BAR = WZ + I["barh"]
three = ((-17, 12, 30), (-40, 2, 200), (-24, -9, 120)), ((20, 10, -40), (43, 6, 80), (30, -8, 160))     # (x, y, heading): three in each room


def in_rooms(fr, sets=three, dx=0, **k):
    return "".join(louse(fr, (x + dx, y, FL), a, **k) for s in sets for x, y, a in s)


# ---------------------------------------------------------------- page 1
def hero():
    sc, o = pod(lid=62)
    sc.put("flowerpot", at=(172, 40, 0))
    sc.put("yoghurt", at=(-140, 35, 0))
    pic = C.Picture("hero", "The finished pod on the ground beside a flowerpot. A blue base with hand tabs marked A and B, a yellow wall with a middle bar, a purple lid held above it. "
                    "Damp paper lies in room A, dry paper in room B. Six woodlice are inside, three in each room. A yoghurt pot stands beside it.",
                    size=(182, 88), page=1, kind="cover", state=["base", "wall", "lid"], shows_answer=False, hides="three woodlice in each room")
    fr = pic.scene(sc, VIEW, region=None, room=(0, 0, 0, 0), crop=((14, 26, 2), 172))
    ground(pic, ((14, 84), (52, 88), (133, 87), (174, 78), (60, 10), (40, 24)))
    pic.under.insert(1, patch(fr, (172, 40), 70, 60))
    pic.add(C._clipped(patch(fr, (172, 40), 53, 53, "#6b4a35", 84.2), "<rect x='0' y='0' width='182' height='100'/>"))
    pic.add(leaves(fr, (172, 40, 84), 1.15), in_rooms(fr))
    pic.add(C.hand(*fr.w((-66, -10, LZ + 60)), 1.35, 170, "flat"))
    b, w, l = o["base"], o["wall"], o["lid"]
    for X, Y, n, at in ((25, 78, "room A: damp paper", (-46, -13, FL)), (112, 83.5, "room B: dry paper", (50, -15, FL)), (76, 83.5, "middle bar", (0, -14, BAR)),
                        (100, 11, "lid", l.pt((30, -8, 0))), (146, 76, "wall", (I["wl"] / 2 - 9, -I["ww"] / 2, WZ + 7)), (158, 63, "base", (TABX + 5, -15, 2)),
                        (22, 11, "yoghurt pot", (-150, 1, 62)), (160, 51.5, "flowerpot", (166, -8, 40))):
        pic.pointer(fr, X, Y, n, at)
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("base", at=(0, 0, 0))
    sc.put("wall", at=(168, 0, 0))
    sc.put("lid", at=(320, 0, 0))
    pic = C.Picture("parts", "The three printed parts side by side: the base with the letters A and B on its hand tabs, the wall with its middle bar and air slots, and the lid.", size=(182, 35.5), page=1,
                    kind="bom", state=["base", "wall", "lid"], shows_answer=False, hides="nothing: only parts")
    fr = pic.scene(sc, (58, 0), room=(0, 4, 7, 4))
    for X, n, at in ((-34, "base ×1", (-34, -8, 1.2)), (36, "rib", (0, -20, 2.4)), (134, "wall ×1", (134, -31.5, 4)), (208, "air slots", (204, -31.5, 9)), (320, "lid ×1", (320, -8, 1.2))):
        pic.pointer(fr, fr.w((X, 0, 0))[0], 30.8, n, at)
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc, o = pod(wall=34, lid=72, paper_in=False)
    pic = C.Picture("adult-fit", "The wall goes down onto the base, inside the rim, with its middle bar over the rib. The lid goes on top.", size=(82, 48), page=2, kind="inset",
                    state=["base", "wall", "lid"], shows_answer=False, hides="nothing: no paper, no woodlice")
    fr = pic.scene(sc, VIEW, room=(0, 13, 0, 9))
    pic.arrow(fr, (0, -20, WZ + 34), (0, -20, 2.4), "base.rib", w=1.2, hs=3.2)
    x = 74
    pic.pointer(fr, x, 9, "lid", o["lid"].pt((58, 5, 0)))
    pic.pointer(fr, x, 28, "wall", (56, -I["ww"] / 2, WZ + 34 + 9))
    pic.pointer(fr, x, 41, "rim", (60, -(I["bw"] / 2 + 0.8), 5.2))
    pic.pointer(fr, 9, 42.5, "rib", (0, -30, 2.4))
    return pic


def adult_fold():
    pic = C.Picture("adult-fold", "A piece of kitchen paper, 13 cm by 6.5 cm, is folded once in the middle. It becomes a square of 6.5 cm, two layers thick.", size=(82, 35), page=2, kind="inset",
                    state=[], shows_answer=False, hides="nothing: only paper")
    k = 0.28
    w, h = 130 * k, 65 * k
    x, y = 7, 9
    q = lambda x, y, w, h: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
    dots = lambda x, y, n: "".join(f'<circle cx="{x + (i + 0.5) * 3.64:.2f}" cy="{y + (j + 0.5) * 3.64:.2f}" r="0.35" fill="#b9c1ca"/>' for i in range(n) for j in range(5))
    pic.add(q(x, y, w, h), dots(x, y, 10), f'<path d="M{x + w / 2:.2f},{y - 1}V{y + h + 1:.2f}" stroke="{C.INK}" stroke-width="0.45" stroke-dasharray="1.4 1"/>')
    pic.add(C.curve_arrow(x + w - 5, y + 5, x + 6, y + 5, 3.5, w=1.0, hs=3.2))
    pic.add(C.dim(x, y + h + 4.6, x + w, y + h + 4.6, "13 cm"), C.text(x + w / 2, 5.4, "fold here"))
    pic.add(C.arrow(48, y + h / 2, 55, y + h / 2))
    X = 58.5
    pic.add(q(X + 0.9, y - 0.9, h, h), q(X, y, h, h), dots(X, y, 5), C.dim(X, y + h + 4.6, X + h, y + h + 4.6, "6.5 cm"), C.text(X + h / 2, 5.4, "2 layers"))
    return pic


def adult_louse():
    pic = C.Picture("adult-louse", "A woodlouse from above, drawn larger than life: grey, with bands across its back, two feelers and many legs. Below it a line of 8 mm at real size.", size=(82, 31), page=2, kind="inset",
                    state=[], shows_answer=False, hides="nothing: only a woodlouse")
    pic.add(louse_flat(26, 12.5, 2.3, 0))
    pic.add(C.leader(56, 5.5, 42.6, 8.1), C.boxed(65, 5.5, "2 feelers"), C.leader(56, 15, 32, 11.2), C.boxed(65, 15, "grey bands"), C.leader(56, 24.5, 28.3, 19.4), C.boxed(65, 24.5, "many legs"))
    pic.add(f'<path d="M8,26.6H16M8,25.2V28M16,25.2V28" stroke="{C.INK}" stroke-width="0.6"/>', C.text(18, 28, "8 mm, real size", anchor="start"))
    return pic


def adult_time():
    pic = C.Picture("adult-time", "The woodlice's 20 minutes as a bar: catch for at most 5 minutes, test for 12 minutes, let go in 3 minutes.", size=(82, 30), page=3, kind="inset",
                    state=[], shows_answer=False, hides="nothing: only times")
    x0, k, y, h = 5, 72 / 20, 11, 8.5
    for a, b, col, t in ((0, 5, C.SUN, "catch 5"), (5, 17, C.SKY, "test 12"), (17, 20, C.LEAF, "3")):
        pic.add(f'<rect x="{x0 + a * k:.2f}" y="{y}" width="{(b - a) * k:.2f}" height="{h}" fill="{C._mix(col, 0.35)}" stroke="{C.INK}" stroke-width="0.45"/>', C.text(x0 + (a + b) / 2 * k, y + 5.7, t))
    pic.add(C.text(x0, 7.6, "first one caught", anchor="start"), C.text(x0 + 72, 7.6, "all back home", anchor="end"))
    for m in (0, 5, 17, 20):
        pic.add(f'<path d="M{x0 + m * k:.2f},{y + h}v1.6" stroke="{C.INK}" stroke-width="0.45"/>', C.text(x0 + m * k + (0 if m < 20 else -1.4), y + h + 5.6, str(m) if m < 20 else "20"))
    pic.add(C.text(x0 + 11 * k, y + h + 5.6, "minutes"))
    return pic


# ---------------------------------------------------------------- page 4: build
S = (88.5, 50)


def step1():
    sc, o = pod(wall=None, paper_in=False)
    pic = C.Picture("step-1", "Step 1: two hands hold the blue base by its hand tabs and set it on the flat ground. Letter A is on the left, letter B on the right.",
                    size=S, page=4, kind="build", step=1, state=["base"], new=[("base", 1)], shows_answer=False, hides="nothing: no woodlice yet")
    fr = pic.scene(sc, VIEW, room=(5, 13, 1, 13))
    ground(pic, ((8, 47), (80, 14), (44, 48.5)))
    for s, a in ((-1, 196), (1, -16)):
        pic.add(C.hand(*fr.w((s * (TABX + 6), 13, 2)), 1.0, a if s > 0 else 164, "pinch"))
    x, y = fr.w((0, 0, 0))
    pic.arrow(fr, (x, 10), (0, 0, 2.4), "base (down onto the ground)", w=1.4, hs=4)
    return pic


def step2():
    sc, o = pod(wall=None, damp=30)
    pic = C.Picture("step-2", "Step 2: the dry paper lies flat in room B. The damp paper goes down into room A. A close-up shows a hand that squeezes the wet paper over a bowl.",
                    size=S, page=4, kind="build", step=2, state=["base"], new=[("dry", 1), ("damp", 1)], no_new_parts_reason="two paper squares; no printed part is added", shows_answer=False, hides="nothing: no woodlice yet")
    fr = pic.scene(sc, VIEW, room=(1, 1, 0, 27))
    ground(pic, ((82, 47), (34, 48)))
    pic.arrow(fr, (-TX, -12, 1.2 + 30), (-TX, -12, 1.2), "base.room A", w=1.4, hs=4, short=0)
    pic.pointer(fr, 40, 46, "damp", (-60, -28, 1.2 + 30 + T))
    pic.pointer(fr, 74, 45, "dry", (46, -16, FL))
    cx, cy, r = 16.5, 29, 14.5
    b = f'<rect x="{cx - 9}" y="{cy + 7}" width="18" height="12" fill="{C.WATER}" fill-opacity="0.6"/>'
    crumple = f'<path d="M{cx - 3.6},{cy + 0.8}l-1.2,3.2l2.4,-0.6l1,2l1.8,-1.8l2,1.6l0.8,-2.2l2.4,0.4l-1.4,-3z" fill="{DAMP}" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/>'
    drops = "".join(f'<path d="M{x},{y}c-1.1,1.6 -1.1,2.6 0,2.6s1.1,-1 0,-2.6z" fill="{C.WATER_LINE}"/>' for x, y in ((cx - 1, cy + 6.4), (cx + 1.6, cy + 7.6)))
    bowl = f'<path d="M{cx - 11},{cy + 7.6}Q{cx - 9},{cy + 15} {cx},{cy + 15}Q{cx + 9},{cy + 15} {cx + 11},{cy + 7.6}" fill="none" stroke="{C.INK}" stroke-width="3.2"/><path d="M{cx - 11},{cy + 7.6}Q{cx - 9},{cy + 15} {cx},{cy + 15}Q{cx + 9},{cy + 15} {cx + 11},{cy + 7.6}" fill="none" stroke="{C.LEAF}" stroke-width="2.4"/>'
    ring = f'<circle cx="{cx}" cy="{cy}" r="{r}"'
    fist = C.hand(cx - 0.6, cy, 1.0, 62, "pinch")
    pic.add(f'{ring} fill="{C.BG}"/>', C._clipped(b.replace('height="12"', 'height="7"').replace(f'y="{cy + 7}"', f'y="{cy + 9.4}"') + bowl + crumple + drops + fist, ring + "/>"), f'{ring} fill="none" stroke="{C.INK}" stroke-width="0.7"/>')
    return pic


def step3():
    sc, o = pod(wall=32)
    pic = C.Picture("step-3", "Step 3: the yellow wall goes straight down onto the base, inside the rim. The close-up, cut open, shows the foot of the wall standing on the edge of the paper.",
                    size=S, page=4, kind="build", step=3, state=["base", "wall"], new=[("wall", 1)], shows_answer=False, hides="nothing: no woodlice yet")
    fr = pic.scene(sc, VIEW, room=(0, 28.5, 0, 0))
    ground(pic, ((7, 47), (52, 48.5)))
    pic.arrow(fr, (0, -26, WZ + 32), (0, -26, 2.4), "base.rib", w=1.4, hs=4)
    z, _ = pod()
    z.cut((0, -25, 0), (0, -1, 0))
    zf = pic.zoom(fr, (I["wl"] / 2 - 3, -25, 5.2), 8.2, (73.5, 27), 14.2, sc=z, view=(0, 0))
    pic.add(C.leader(66, 44.8, *zf.w((I["wl"] / 2 - 6.5, -25, 1.5))), C.boxed(66, 45, "paper edge"), C.leader(70, 11, *zf.w((I["wl"] / 2 - 0.8, -25, 9))), C.boxed(70, 10, "wall"))
    return pic


def top(name, alt, a, b, ghost, **k):
    sc, o = pod()
    pic = C.Picture(name, alt, size=k.pop("size", (57, 33)), **k)
    fr = pic.scene(sc, (90, 0), room=(0, 0, 6, 0))
    ground(pic)
    pic.add("".join(louse(fr, (x, y, FL), g, ghost=ghost, L=15, rest=not ghost and x < 0) for x, y, g in a + b))
    return pic, fr


SIX = [(18, 17, 20), (37, 19, 200), (52, 8, 100), (20, -12, 60), (38, -4, 330), (50, -17, 170)]
neg = lambda q: [(-x, y, 180 - g) for x, y, g in q]


def guess(n, a, b, what):
    pic, fr = top(f"guess-{n}", what, a, b, True, page=4, kind="guess", state=["base", "wall"], shows_answer=False, hides="a guess: dashed woodlice")
    for x, t in ((-ROOMX, "damp"), (ROOMX, "dry")):
        pic.add(C.label(fr.w((x, 0, 0))[0], 30.8, t))
    return pic


# ---------------------------------------------------------------- page 5: try
S3 = (57, 33)
S9 = (88.5, 32)


def step4():
    sc = C.Scene(P)
    sc.put("flowerpot", at=(0, 0, 70))
    pic = C.Picture("step-4", "Step 4: a grown-up lifts the flowerpot with two hands. An eye looks at the ground under it, where some woodlice and a worm are.", size=S3, page=5, kind="try", step=4,
                    state=[], shows_answer=False, hides="nothing: the pod is not there")
    fr = pic.scene(sc, (32, 0), crop=((0, -18, 60), 122))
    ground(pic, ((6, 41), (53, 40)))
    pic.under.insert(1, patch(fr, (0, 0), 62, 56))
    x, y = fr.w((0, 0, 0))
    pic.add("".join(louse(fr, (a, b, 0), g, L=16) for a, b, g in ((-34, 6, 30), (-8, -30, 200), (20, -12, 80), (34, -34, 340), (-30, -34, 130))))
    wx, wy = fr.w((-4, -2, 0))
    d = f"M{wx - 3},{wy - 1}q2,-2.4 4,0t4,0"
    pic.add(f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="2" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#e3a49b" stroke-width="1.2" stroke-linecap="round"/>')
    for s in (-1, 1):
        hx, hy = fr.w((s * 47, -14, 112))
        h = C.hand(hx, hy, 1.15, 180 if s < 0 else 0, "flat", cuff=C.GROWN)
        pic.add(h if s < 0 else f'<g transform="translate(0,{2 * hy:.2f}) scale(1,-1)">{h}</g>')
    pic.arrow(fr, (29, 21), (29, 8), "flowerpot (up)", w=1.3, hs=3.6)
    pic.add(C.eye(7.5, 25, 0.95))
    return pic


def step5():
    sc = C.Scene(P)
    sc.put("yoghurt", at=(112, 0, 31), tilt=[("y", -93)])
    sc.put("card", at=(-60, 0, 0), tilt=[("y", 14)])
    pic = C.Picture("step-5", "Step 5: a yoghurt pot lies on its side on the ground. A hand holds a piece of card upright behind the woodlice and guides them into the pot.", size=S3, page=5, kind="try", step=5,
                    state=[], shows_answer=False, hides="nothing: the pod is not there")
    fr = pic.scene(sc, (42, -34), room=(0, 0, 0, 0), crop=((22, 0, 24), 108))
    ground(pic, ((50, 41), (24, 6)))
    pic.add("".join(louse(fr, (a, b, 0), g, L=16) for a, b, g in ((20, 25, 5), (12, 0, 350), (18, -27, 15))))
    pic.arrow(fr, (0, -50, 0), (50, -50, 0), "yoghurt pot (into it)", tip=(50, -50, 0), w=1.3, hs=3.6)
    pic.add(C.hand(*fr.w((-46, 14, 78)), 1.15, 165, "pinch"))
    pic.add(C.label(12, 30.4, "card"))
    return pic


def step6():
    sc, o = pod()
    th = math.radians(112)
    d = (0, -math.sin(th), math.cos(th))
    m = (0, -2, 57)
    sc.put("yoghurt", at=tuple(a - 80 * b for a, b in zip(m, d)), tilt=[("x", 112)])
    pic = C.Picture("step-6", "Step 6: a hand holds the yoghurt pot low, with its open side down over the middle bar. The woodlice land on the bar between room A and room B.", size=S3, page=5, kind="try", step=6,
                    state=["base", "wall"], shows_answer=False, hides="the woodlice are on the middle bar")
    fr = pic.scene(sc, VIEW, crop=((0, 12, 26), 110))
    ground(pic)
    pic.add(louse(fr, (-1, 2, BAR), 255, L=14), louse(fr, (1, -9, BAR), 285, L=14))
    x, y = fr.w((34, 30, 66))
    pic.add(C.hand(x - 1, y, 1.25, 8, "pinch"))
    pic.arrow(fr, (-24, 6, 46), (-5, -4, BAR), "wall.bar", bend=-2.5, w=1.2, hs=3.4)
    return pic


def step7():
    sc, o = pod(lid=46)
    pic = C.Picture("step-7", "Step 7: the lid goes down gently onto the wall. A timer beside it starts.", size=S3, page=5, kind="try", step=7,
                    state=["base", "wall", "lid"], new=[("lid", 1)], shows_answer=False, hides="the lid covers the rooms")
    fr = pic.scene(sc, VIEW, crop=((0, 4, 22), 106))
    ground(pic)
    x, y = fr.w((-40, -31, WZ + 18))
    pic.arrow(fr, (-20, -33, LZ + 42), (-20, -31, WZ + 18), "wall.top edge", w=1.3, hs=3.6)
    pic.add(C.hand(*fr.w((62, -6, LZ + 46)), 1.15, 20, "flat"), clock(50, 26.4, 4.8))
    pic.add(C.label(43.6, 30.4, "start", anchor="end"))
    return pic


def step8():
    sc, o = pod(lid=46)
    pic = C.Picture("step-8", "Step 8: the lid is lifted straight up. A question mark stands in each room: how many woodlice are there? A timer says: 4, 8 and 12 minutes.", size=S3, page=5, kind="try", step=8,
                    state=["base", "wall", "lid"], shows_answer=False, hides="the numbers: a question mark in each room")
    fr = pic.scene(sc, VIEW, crop=((0, 4, 22), 106))
    ground(pic)
    return pic, fr, o


def build_8():
    pic, fr, o = step8()
    for s in (-1, 1):
        x, y = fr.w((s * ROOMX, 4, FL))
        pic.add(C.badge(x, y, "?", r=3.6))
    pic.arrow(fr, (0, -33, WZ + 20), (0, -33, LZ + 44), "lid (straight up)", w=1.3, hs=3.6)
    pic.add(C.hand(*fr.w((62, -6, LZ + 46)), 1.1, 20, "flat"), C.label(54.5, 30.8, "4, 8, 12 min", anchor="end"))
    return pic


def step9():
    sc, o = pod(lid=0)
    pic = C.Picture("step-9", "Step 9: the lid is on. Two hands hold the closed pod by its hand tabs and carry it level towards the flowerpot.",
                    size=S9, page=5, kind="try", step=9, state=["base", "wall", "lid"], shows_answer=False, hides="the lid covers the rooms")
    sc.put("flowerpot", at=(192, 50, 0))
    fr = pic.scene(sc, VIEW, crop=((36, 6, 12), 164))
    ground(pic, ((8, 8), (30, 38)))
    pic.under.insert(1, patch(fr, (188, 40), 76, 62))
    for s in (-1, 1):
        pic.add(C.hand(*fr.w((s * (TABX + 4), 0, 2)), 1.0, 180 if s < 0 else 0, "pinch"))
    pic.arrow(fr, (0, 52, 21), (62, 52, 21), "flowerpot (towards it)", w=1.3, hs=3.6)
    return pic


def step10():
    sc, q = pod(wall=58)
    pic = C.Picture("step-10", "Step 10: the lid lies on the grass beside the pod. Two hands lift the wall straight up by its two ends. The woodlice walk out over both open ends of the base, beside the flowerpot.",
                    size=S9, page=5, kind="try", step=10, state=["base", "wall", "lid"], shows_answer=False, hides="three woodlice leave at each end")
    sc.put("flowerpot", at=(192, 50, 0))
    sc.put("lid", at=(-128, 62, I["lt"] + I["liph"]), tilt=[("x", 180)], rz=0)
    fr = pic.scene(sc, VIEW, crop=((10, 8, 24), 190))
    ground(pic, ((8, 8), (52, 40)))
    pic.under.insert(1, patch(fr, (188, 40), 76, 62))
    for x, y, a in ((-62, 8, 180), (-86, -9, 190), (-110, 4, 170), (58, -6, 0), (86, 9, 10), (112, -4, 350)):
        pic.add(louse(fr, (x, y, FL if abs(x) < 65 else 2.0 if abs(x) < 90 else 0), a, L=15))
    for s in (-1, 1):
        pic.add(C.hand(*fr.w((s * 64, 0, WZ + 70)), 1.0, 172 if s < 0 else 8, "pinch"))
    pic.arrow(fr, (0, -33, 14), (0, -33, 58 + 16), "wall (straight up)", w=1.3, hs=3.6)
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    a = [(-18, 15, 40), (-35, 18, 190), (-49, 6, 100), (-20, -14, 300), (-42, -15, 160)]
    pic, fr = top("answer", "The pod from above at the last count, as in many homes: five woodlice sit on the damp paper in room A, one walks on the dry paper in room B.", a, [(38, 2, 30)], False,
                  size=(80, 38), page=6, kind="science", state=["base", "wall"], shows_answer=True)
    pic.add(C.label(fr.w((-ROOMX, 0, 0))[0], 35.4, "damp: often 4, 5 or 6"), C.label(fr.w((ROOMX, 0, 0))[0], 35.4, "dry"))
    return pic


def science():
    pic = C.Picture("science", "Two woodlice. In the damp room one sits still, with a round full drop beside it. In the dry room one walks on along a long winding path, and small drops leave its body and fade, with the words loses water.", size=(70, 28), page=6, kind="science",
                    state=[], shows_answer=True)
    pic.add(f'<rect x="0" y="0" width="35" height="28" fill="{DAMP}"/><rect x="35" y="0" width="35" height="28" fill="#ffffff"/>')
    dr = lambda x, y, s, c=C.WATER_LINE: f'<path d="M{x},{y - s}c{-s * 0.75:.2f},{s * 1.0:.2f} {-s * 0.75:.2f},{s * 1.8:.2f} 0,{s * 1.8:.2f}s{s * 0.75:.2f},{-s * 0.8:.2f} 0,{-s * 1.8:.2f}z" fill="{c}"/>'
    for i in range(3):
        for j in range(4):
            pic.add(dr(5.5 + i * 12, 4 + j * 7, 1.0, "#6fa8d3") if not (0 < j < 3 and i == 1) else "")
    pic.add(louse_flat(17.5, 13.5, 1.3, 20, rest=True), C.label(17.5, 25.6, "damp: stops"), C.label(52.5, 25.6, "dry: walks on"))
    p = "M37.5,20C40,10 45,23 49,17S52,13 54,15"
    pic.add(f'<path d="{p}" fill="none" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.6 1.2"/>', louse_flat(60.5, 15.5, 0.95, 0), C.label(52.5, 5.2, "loses water"))
    # water leaves the body: three trails of drops, smaller and paler the farther they are
    for x, up in ((57.2, -1), (61.2, -1), (57.2, 1), (61.2, 1)):
        for d, z, o in ((4.4, 0.75, 0.95), (6.4, 0.5, 0.5)):
            pic.add(f'<g opacity="{o}">{dr(x, 15.5 + up * d - z * 0.4, z)}</g>')
    pic.add(f'<path d="M35,0V28" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic


def swap():
    pic = C.Picture("swap", "The second run: now the damp paper lies in room B and the dry paper in room A. An arrow shows that the damp paper changed ends.", size=(56, 36), page=6, kind="science", state=["base", "wall"], shows_answer=False, hides="nothing: no woodlice")
    sc, o = pod(swap=True)
    fr = pic.scene(sc, (90, 0), room=(4, 0, 6, 0))
    ground(pic)
    a, b = fr.w((-ROOMX, 10, 0)), fr.w((ROOMX, 10, 0))
    pic.add(C.badge(*fr.w((-ROOMX, 0, 0)), "?", r=3.4), C.badge(*fr.w((ROOMX, 0, 0)), "?", r=3.4))
    pic.add(C.label(a[0], 33.4, "dry"), C.label(b[0], 33.4, "damp"))
    pic.add(C.curve_arrow(a[0] + 4, 5.4, b[0], 6.4, 1.8), "")
    return pic


PICS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-fold": adult_fold, "adult-louse": adult_louse, "adult-time": adult_time,
        "step-1": step1, "step-2": step2, "step-3": step3,
        "guess-a": lambda: guess("a", [], SIX, "A guess: six dashed woodlice in the dry room, none in the damp room."),
        "guess-b": lambda: guess("b", neg(SIX), [], "A guess: six dashed woodlice in the damp room, none in the dry room."),
        "guess-c": lambda: guess("c", neg(SIX[1:5:2] + SIX[5:]), SIX[1:5:2] + SIX[5:], "A guess: three dashed woodlice in each room."),
        "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": build_8, "step-9": step9, "step-10": step10,
        "answer": answer, "science": science, "swap": swap}

if __name__ == "__main__":
    pics = []
    for n, f in PICS.items():
        if ONLY and n not in ONLY:
            continue
        p = f()
        p.save(man)
        pics.append(p)
    man.write()
    if os.environ.get("SHEET"):
        W, H, body = C.sheet(pics, cols=int(os.environ["SHEET"]))
        p = os.path.join(C.ROOT, "scratch", "BI+3", "sheet.svg")
        open(p, "w", encoding="utf-8").write(C.svg(W, H, body))
        import render
        render.svg_to_png(p, p[:-4] + ".png", 2000)
