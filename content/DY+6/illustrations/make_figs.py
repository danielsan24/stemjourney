#!/usr/bin/env python3
"""The pictures of the card DY+6 "The Card-Plate Glider", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/DY+6/illustrations/make_figs.py [name ...]
Flight frame of the CAD: x = 0 at the front edge of the card, + towards the back; y to the side; z up. The glider flies to the
RIGHT of every picture, so it is seen from +y (azimuth near 180). The card is the CAD's card with the rounded corners the grown-up cuts.
Before page 6 no picture shows a flight path or how far a clip goes.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("DY+6")
M = P.cad("experiments/DY+6/cad/dy_plus_6.py")
O = json.load(open(os.path.join(ROOT, "experiments/DY+6/cad/oracle.json"), encoding="utf-8"))
BAL = {k: 10 * v for k, v in O["balance_cm"].items()}                       # mm behind the front edge
KINDS = ("light", "middle", "heavy")

CARD, TAPE, WOOD = "#e2bd85", "#f7f1c4", "#efe3cf"
L, B, F, CUT, T = 170.0, 100.0, 30.0, 100.0, 0.8                             # the CAD's card; drawn 0.8 mm thick so that its edge reads
assert P.num("card", lambda: (M.CARD_L, M.CARD_W / 2 - M.FOLD, M.FOLD, M.CORNER, M.KEEL_X, M.KEEL_L, M.KEEL_H, M.KEEL_W)) == (L, B, F, CUT, 50.0, 100.0, 20.0, 70.0)


# ---------------------------------------------------------------- card solids with rounded corners
def arc(p, a, b, r, n=7):
    """corner p between neighbours a and b, rounded: points"""
    u = lambda q: ((q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q))
    (ax, ay), (bx, by) = u(a), u(b)
    s, e = (p[0] + ax * r, p[1] + ay * r), (p[0] + bx * r, p[1] + by * r)
    return [((1 - t) ** 2 * s[0] + 2 * t * (1 - t) * p[0] + t * t * e[0], (1 - t) ** 2 * s[1] + 2 * t * (1 - t) * p[1] + t * t * e[1]) for t in (i / n for i in range(n + 1))]


def outline(pts, r):
    out = []
    for i, p in enumerate(pts):
        k = r[i] if isinstance(r, (list, tuple)) else r
        out += arc(p, pts[i - 1], pts[(i + 1) % len(pts)], k) if k else [p]
    return out


def flat(pts, t=T, z=0.0):
    from build123d import Polygon, Pos, extrude
    return Pos(0, 0, z - t / 2) * extrude(Polygon(*pts, align=None), amount=t)


def upright(pts, y, t=T):
    from build123d import Plane, Polygon, extrude
    return extrude(Plane.XZ.offset(-y) * Polygon(*pts, align=None), amount=t / 2, both=True)


def plate():
    return flat(outline([(0, -B), (L, -B), (L, B), (0, B)], [7, 0, 0, 7]))


SIDE = [(6, 0), (L, 0), (L, F), (CUT, F)]


def side(s, back=0.0):
    return lambda: upright(outline(SIDE, [0, 0, 7, 10]), s * B)


def side_flat(s):
    """the same side before it is folded up"""
    return lambda: flat([(x, s * (B + z)) for x, z in outline(SIDE, [0, 0, 7, 10])][::-1 if s > 0 else 1])


def blank():
    """the big piece as the grown-up cuts it"""
    w = B + F
    return flat(outline([(0, -B), (CUT, -w), (L, -w), (L, w), (CUT, w), (0, B)], [7, 10, 7, 7, 10, 7]))


def strip_flat():
    return flat(outline([(0, -35), (100, -35), (100, 35), (0, 35)], 5))


def keel(z0=-T / 2):
    web = [(50, -20), (150, -20), (150, 0), (50, 0)]
    return lambda: (upright([(x, z + z0) for x, z in outline(web, [3, 3, 0, 0])], 0, 1.4)
                    + flat(outline([(50, -15), (150, -15), (150, 15), (50, 15)], 4), z=z0 - T / 2))


def line(x0, y0, x1, y1, z, w=1.1, up=True):
    """a drawn line as a flat shape on a face"""
    n = math.hypot(x1 - x0, y1 - y0)
    a, b = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2
    return [(x0 + a, y0 + b, z), (x1 + a, y1 + b, z), (x1 - a, y1 - b, z), (x0 - a, y0 - b, z)]


Z = T / 2 + 0.01
P.add("plate", plate, CARD, id=None, label="card", decals=[(line(0.5, 0, L - 0.5, 0, Z), C.INK), (line(0.5, 0, L - 0.5, 0, -Z), C.INK)])
P.add("plate_bent", lambda: plate() & flat([(-1, -B - 1), (L - 10, -B - 1), (L - 10, B + 1), (-1, B + 1)], t=9), CARD, id=None, decals=[(line(0.5, 0, L - 10.5, 0, Z), C.INK)])
for s_, n_ in ((1, "l"), (-1, "r")):
    P.add("side_" + n_, side(s_), CARD, id=None, label="side")
    P.add("sideflat_" + n_, side_flat(s_), CARD, id=None)
FOLDS = [(line(1, s * B, L - 1, s * B, Z), "#6b5640") for s in (1, -1)]
P.add("blank", blank, CARD, id=None, decals=[(line(0.5, 0, L - 0.5, 0, Z), C.INK)] + FOLDS)
P.add("strip", strip_flat, CARD, id=None, label="strip", decals=[(line(0.5, y, 99.5, y, Z), "#6b5640") for y in (0, 20, -20)])
P.add("keel", keel(), CARD, id=None, label="keel")
P.add("nosetape", lambda: flat([(0, -24), (14, -24), (14, 24), (0, 24)], t=T + 0.5), TAPE, id=None, label="tape", decals=[(line(0.5, 0, 13.5, 0, T / 2 + 0.26), "#6f6b57"), (line(0.5, 0, 13.5, 0, -T / 2 - 0.26), "#6f6b57")])
P.add("keeltape", lambda: flat([(48, 8), (152, 8), (152, 24), (48, 24)], t=0.3, z=-T / 2 - T - 0.4) + flat([(48, -24), (152, -24), (152, -8), (48, -8)], t=0.3, z=-T / 2 - T - 0.4), TAPE, id=None, label="tape")
COL = {"light": C.SKY, "middle": C.LEAF, "heavy": C.PLUM}
P.add("clip_light", lambda: M.clip("light"), COL["light"], label="light clip")
P.add("clip_middle", lambda: M.clip("middle"), COL["middle"], label="middle clip")
P.add("clip_heavy", lambda: M.clip("heavy"), COL["heavy"], label="heavy clip")
P.add("post", lambda: M.post(), "#d9dde2", label="post")
CARDS = ("plate", "side_l", "side_r", "keel", "keeltape", "nosetape")


def glider(sc, kind=None, at=(0, 0, 0), tilt=(), parts=CARDS, ghost=False, **k):
    out = {n: sc.put(n, at=at, tilt=tilt, ghost=ghost, **k) for n in parts}
    if kind:
        out["clip"] = sc.put("clip_" + kind, at=at, tilt=tilt, ghost=ghost, **k)
    return out



ON, SIDE_ON, UNDER, POSTV = (22, 205), (4, 180), (-13, 200), (13, 232)       # from above for building, from the side, from below, at the post
S, S5 = (88.5, 54), (88.5, 46)                                                               # a step picture, two to a row


def pinch(pic, x, y, deg, s, cuff=C.CHILD, skin=C.SKIN_CHILD):
    """a hand from below that pinches the keel at the picture point (x, y): palm and forefinger are drawn under the scene, so that the
    forefinger goes behind the keel; the thumb is drawn on top, on the near face. s = 1: about 17 mm long, the arm goes off along deg"""
    ln = lambda pts, w, c: '<path d="M' + "L".join(f"{a},{b}" for a, b in pts) + f'" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    lw = 0.42 / s
    g = f'<g transform="translate({x:.2f},{y:.2f}) rotate({-deg:.1f}) scale({s:.3f})">'
    back = [([(8.6, 0), (12.6, 0)], 6.4), ([(8.4, 2.4), (5.6, 3.7), (6.8, 4.0)], 2.3), ([(8.0, 1.2), (3.4, 2.2), (-0.9, 1.2)], 2.3)]
    thumb = [(8.8, -2.0), (4.6, -2.3), (0.2, -0.5)]
    o = [ln(q, w + 2 * lw, C.INK) for q, w in back] + [ln(q, w, skin) for q, w in back]
    o.append(f'<rect x="12.6" y="-4.3" width="5.2" height="8.6" rx="1.2" fill="{cuff}" stroke="{C.INK}" stroke-width="{lw:.2f}"/>')
    pic.under.insert(0, g + "".join(o) + "</g>")
    pic.add(g + ln(thumb, 2.7 + 2 * lw, C.INK) + ln(thumb, 2.7, skin) + ln([(8.6, -1.2), (10.4, -0.8)], 3.6, skin) + "</g>")


def gauge(a, b):
    """a double arrow without words, from a to b"""
    return C.dim(*a, *b, "@").split('<rect')[0]


def folded(sc, parts=("plate", "side_l", "side_r", "nosetape"), **k):
    return glider(sc, None, parts=parts, **k)


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    g = glider(sc, "light")
    pic = C.Picture("hero", "The finished glider, seen from a little below: a flat card with both sides folded up, a round clip on the nose, and a keel under the middle. "
                    "A child's thumb lies on the near side of the keel, near its front end; the forefinger goes behind it.", size=(182, 85), page=1, kind="cover", state=["clip_light"], shows_answer=False, hides="nothing flies yet")
    fr = pic.scene(sc, UNDER, room=(-3, 24, 5, 24))
    x, y = fr.w((66, 0.8, -12))
    pinch(pic, x, y, -112, 2.1)
    for X, Y, t, at in ((156, 9, "clip: the round nose", (-17, 9.4, 15.6)), (22, 58, "keel", (138, 0.8, -12)), (24, 11, "side, folded up", (130, B + 0.4, 20)), (24, 34, "back edge: flat", (L, 40, -0.3))):
        pic.pointer(fr, X, Y, t, at)
    return pic


def parts():
    sc = C.Scene(P)
    for i, k in enumerate(KINDS):
        sc.put("clip_" + k, at=(60 - 60 * i, 0, 0), rz=-14)
    sc.put("post", at=(-138, 0, -17), rz=-26)
    pic = C.Picture("parts", "The four printed parts: the light clip with a big hole, the middle clip with a small hole, the heavy clip with no hole, and the post, an A-shaped stand.",
                    size=(98, 54), page=1, kind="bom", state=["clip_light", "clip_middle", "clip_heavy", "post"], shows_answer=False)
    fr = pic.scene(sc, (14, 180), room=(2, 1, 13, 1))
    for i, (k, t) in enumerate(zip(KINDS, ("big hole", "small hole", "no hole"))):
        x = fr.w((50 - 60 * i, 0, 0))[0]
        pic.add(C.text(x, 42, k, weight=800), C.text(x, 47.8, t, weight=600))
    pic.add(C.text(fr.w((-138, 0, 0))[0], 42, "post", weight=800))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_cut():
    sc = C.Scene(P)
    sc.put("blank")
    pic = C.Picture("adult-cut", "The big piece from above: 26 cm wide, 17 cm long. A centre line runs from front to back. A fold line runs 3 cm in from each short side. "
                    "Both front corners are cut off, from the fold line to a point 10 cm back. Every corner is round.", size=(82, 46), page=2, kind="inset", state=[], shows_answer=False)
    fr = pic.scene(sc, (90, 90), room=(5.5, 14, 6, 13))
    w = lambda x, y: fr.w((x, y, 0.4))
    for s in (1, -1):                                              # the corners that go away
        a, b, c = w(3, s * B), w(0, s * (B + F)), w(CUT - 5, s * (B + F))
        pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}L{c[0]:.2f},{c[1]:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.2 0.9"/>')
    f, b = sorted((w(0, 0)[1], w(L, 0)[1]))
    x0, x1 = sorted((w(0, -B - F)[0], w(0, B + F)[0]))
    xs, xf = x1, max(w(0, B)[0], w(0, -B)[0])
    top = w(0, 0)[1] < w(L, 0)[1]
    yF, yB = w(0, 0)[1], w(L, 0)[1]
    pic.add(C.dim(x0, yB, x1, yB, "26 cm", off=-4.2 if top else 4.2))
    pic.add(C.dim(x1, min(yF, yB), x1, max(yF, yB), "17 cm", off=7))
    yc = w(CUT, 0)[1]
    pic.add(C.dim(x0, yF, x0, yc, "10 cm", off=-7))
    ym = w(150, 0)[1]
    pic.add(gauge((xf, ym), (x1, ym)), C.label(xf - 1.6, ym + 1.4, "3 cm", anchor="end"))
    xc = w(0, 0)[0]
    pic.add(C.text(xc, yF - 1.6, "front edge", weight=800))
    pic.pointer(fr, xc + 11, w(80, 0)[1], "centre", (104, 0, 0.5))
    pic.pointer(fr, xc - 9, w(118, 0)[1], "fold", (142, B, 0.5) if w(0, B)[0] < xc else (142, -B, 0.5))
    return pic


def adult_fit():
    sc = C.Scene(P)
    sc.put("blank")
    sc.put("nosetape")
    c = sc.put("clip_middle", at=(-34, 0, 0))
    pic = C.Picture("adult-fit", "One strip of tape lies round the middle of the front edge. The clip slides onto it, the centre line in its notch.", size=(82, 33), page=2, kind="inset", state=["clip_middle"], shows_answer=False)
    fr = pic.scene(sc, (34, 215), crop=((-22, 0, -4), 84))
    pic.arrow(fr, (-15, 0, 1.0), (3, 0, 0.7), "nosetape, at the centre line (the clip slides on)", w=1.2, hs=3.2)
    pic.pointer(fr, 66, 6, "strip of tape", (7, -17, 0.7))
    pic.pointer(fr, 14, 15, "centre line", (32, 0, 0.5))
    pic.pointer(fr, 20, 27.4, "notch", c.pt((13.8, 0, 2.6)))
    return pic


def adult_balance():
    sc = C.Scene(P)
    x = 48.0                                                       # flat card, no keel: model 4.1 to 5.3 cm; drawn in the middle of 4 to 5.5
    k = dict(at=(-x, 0, 46.4))
    sc.put("post")
    sc.put("blank", **k), sc.put("nosetape", **k), sc.put("clip_middle", **k)
    pic = C.Picture("adult-balance", "The flat card with the middle clip lies level across the top edge of the post. The place where it rests is 4 to 5.5 cm behind the front edge.",
                    size=(82, 33), page=2, kind="inset", state=["clip_middle", "post"], shows_answer=False)
    fr = pic.scene(sc, (3, 180), room=(6.5, 0, 0, 0))
    a, b = fr.w((-x, 0, 47)), fr.w((0, 0, 47))
    y = a[1] - 5.5
    for p in (a, b):
        pic.add(f'<path d="M{p[0]:.2f},{p[1] - 1:.2f}V{y - 1.5:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    pic.add(gauge((a[0], y), (b[0], y)), C.boxed(min(a[0], b[0]) - 15.5, y, "4 to 5.5 cm"))
    pic.pointer(fr, 14, 27, "post", (13, 17.9, 21))
    return pic


def head_top(x, y, s, shirt, hair):
    """a person from above, looking to the right"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{C.INK}" stroke-width="{0.4 / s:.2f}"><ellipse cx="0" cy="0" rx="1.7" ry="4" fill="{shirt}"/>'
            f'<circle r="2" fill="{hair}"/><path d="M1.75,-0.6L2.7,0L1.75,0.6Z" fill="{C.SKIN_CHILD if shirt == C.CHILD else C.SKIN}"/></g>')


def adult_lane():
    pic = C.Picture("adult-lane", "The lane from above: 6 m long and 2 m wide, empty. The child stands behind the start line. The grown-up stands behind the child.", size=(82, 34), page=3, kind="inset", state=[], shows_answer=False)
    k = 9.4                                                        # mm for 1 m
    x0, y0 = 23.4, 10.6
    pic.add(f'<rect x="{x0}" y="{y0}" width="{6 * k}" height="{2 * k}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.6 1.1"/>',
            f'<path d="M{x0},{y0}v{2 * k}" stroke="{C.CORAL}" stroke-width="1.3"/>',
            C.dim(x0, y0, x0 + 6 * k, y0, "6 m", off=3.6), C.dim(x0 + 6 * k - 3, y0, x0 + 6 * k - 3, y0 + 2 * k, "2 m"))
    pic.add(head_top(x0 - 4, y0 + k, 0.95, C.CHILD, "#5a3a26"), head_top(x0 - 11, y0 + k, 1.15, C.GROWN, "#2f2a28"))
    pic.add(C.arrow(x0 + 4, y0 + k, x0 + 17, y0 + k), C.text(x0 + 32, y0 + k + 1.4, "nobody here"), C.leader(11.6, 5.2, x0, y0 + 0.8), C.boxed(11.6, 5.2, "start line"))
    return pic


# ---------------------------------------------------------------- page 4: build
def adult_clear():
    pic = C.Picture("adult-clear", "From the side: the child stands behind the start line and holds the glider level. The grown-up stands behind the child, looks down the empty lane and says clear.",
                    size=(82, 42), page=3, kind="inset", state=[], shows_answer=False)
    fl = 39.5
    pic.add(f'<path d="M2,{fl}H80" stroke="{C.INK}" stroke-width="0.5"/>', f'<path d="M33,{fl - 0.2}h3" stroke="{C.CORAL}" stroke-width="1.4"/>')
    pic.add(person(13, fl, 35, C.GROWN, "#2f2a28", C.SKIN, (17, fl - 19)))
    pic.add(person(27, fl, 28, C.CHILD, "#5a3a26", C.SKIN_CHILD, (35, fl - 21)), sil(37, fl - 22, 0, 28 / 1200 * 1.4, C.SKY))
    pic.add(C.leader(25, 5.5, 17.5, 8.5, dot=False), C.boxed(29, 5.5, '"Clear!"'), C.arrow(47, fl - 21.6, 60, fl - 21.6))
    pic.add(C.leader(47, 32, 35.5, fl - 0.4), C.boxed(53, 31, "start line"), C.text(62, 14, "empty lane"))
    return pic


def step1():
    sc = C.Scene(P)
    folded(sc)
    for n in ("sideflat_l", "sideflat_r"):
        sc.put(n, ghost=True)
    pic = C.Picture("step-1", "Both sides of the card are folded straight up along their lines. Dashed shapes show where they lay flat. The back edge stays flat.", size=S, page=4, kind="build", step=1, state=[], no_new_parts_reason="only the card, the strip and tape: no printed part yet", shows_answer=False, hides="no result yet")
    fr = pic.scene(sc, ON, room=(0, 0, 0, 0))
    for s, bend in ((1, -4),):
        pic.arrow(fr, (136, s * (B + F - 2), 1), (136, s * (B + 1.5), F - 3), f"side {'left' if s > 0 else 'right'}, top", bend=bend, w=1.2, hs=3.4)
    pic.pointer(fr, 19.5, 9, "back edge: flat", (L, -30, 0.4))
    pic.pointer(fr, 72, 9, "this side too", (96, -B + 0.5, 22))
    return pic


def step2():
    pic = C.Picture("step-2", "Left: the flat strip with its three lines. Right: the strip folded into a T, the keel. Two layers hang down in the middle, two flaps point outwards.", size=S, page=4, kind="build", step=2, state=[], no_new_parts_reason="only the card, the strip and tape: no printed part yet", shows_answer=False, hides="no result yet")
    a, b = C.Scene(P), C.Scene(P)
    a.put("strip", at=(0, 0, 0))
    k = b.put("keel", tilt=[("x", 180)])
    pic.scene(a, (38, 215), box=(3, 8, 34, 38))
    fr = pic.scene(b, (24, 218), box=(47, 9, 38, 36))
    pic.arrow(fr, (37, 29), k.pt((150, -13, -T / 2)), "keel, back end", tip=(47, 29))
    pic.pointer(fr, 60, 9, "2 cm high", k.pt((112, 0.7, -12)))
    a, b = fr.w(k.pt((84, -11, -T / 2))), fr.w(k.pt((50.8, 12, -T / 2)))
    pic.add(C.leader(66, 47.6, *a), C.leader(66, 47.6, *b), C.boxed(66, 47.6, "2 flaps"))
    return pic


def step3():
    sc = C.Scene(P)
    up = dict(tilt=[("x", 180)])
    g = glider(sc, None, **up)
    pic = C.Picture("step-3", "The card lies upside down. The keel stands on the centre line, 5 cm behind the front edge. Two strips of tape hold its flaps.", size=S, page=4, kind="build", step=3, state=[], no_new_parts_reason="only the card, the strip and tape: no printed part yet", shows_answer=False, hides="no result yet")
    fr = pic.scene(sc, (30, 215), room=(3, 0, 0, 0))
    w = lambda x, y, z=1.2: g["plate"].pt((x, y, -z))
    pic.arrow(fr, tuple(a + b for a, b in zip(w(128, 0, 20), (0, 0, 34))), w(128, 0, 21), "keel, bottom edge", w=1.3, hs=3.6)
    a, b = fr.w(w(0, 34)), fr.w(w(50, 34))
    pic.add(gauge(a, b))
    pic.add(C.leader(74, 9, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, dot=False), C.boxed(74, 9, "5 cm"))
    pic.pointer(fr, 15, 9, "tape", (120, 19, 1.8))
    return pic


def step4():
    sc = C.Scene(P)
    glider(sc, None)
    c = sc.put("clip_light")
    P.defs["clip_light"]["label"] = "clip"                         # the badge: the child chooses which one
    pic = C.Picture("step-4", "The clip is pushed onto the middle of the front edge. A close-up shows the centre line in the notch of the clip.", size=S, page=4, kind="build", step=4, state=["clip_light"], new=[("clip_light", 1)], shows_answer=False, hides="any clip; no result yet")
    fr = pic.scene(sc, ON, room=(0, 33, 0, 0))
    pic.arrow(fr, (-78, 0, 0), (-36, 0, 0), "clip, tip of the nose", w=1.3, hs=3.6)
    z = pic.zoom(fr, (12, 0, 2), 17, (69.5, 24), 16, view=(48, 205))
    pic.pointer(z, 68, 47.5, "line in the notch", c.pt((15.2, 0, 0.5)))
    return pic


def guess(kind, name, alt):
    def f():
        sc = C.Scene(P)
        glider(sc, kind)
        pic = C.Picture(name, alt, size=(58, 40), page=4, kind="guess", state=["clip_" + kind], shows_answer=False, hides="a question mark instead of the flight")
        fr = pic.scene(sc, (8, 192), crop=((-9, 0, -5), 60))
        x, y = fr.w((-36, 0, 0))
        pic.add(C.arrow(x + 1.2, y, x + 6.6, y, w=1.1, hs=3), C.badge(x + 10.6, y, "?", r=3.4))
        pic.add(C.boxed(29, 34, kind))
        return pic
    return f


# ---------------------------------------------------------------- page 5: fly
def person(x, floor, h, shirt, hair, skin, arm):
    """a child from the side, feet at (x, floor), h mm tall; arm = hand point. The head looks to the right"""
    r = h * 0.095
    y = floor - h
    sh = y + h * 0.25                                               # shoulder
    o = []
    seg = lambda a, b, wd, c: [f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" stroke="{q}" stroke-width="{v:.2f}" stroke-linecap="round"/>' for q, v in ((C.INK, wd + 0.8), (c, wd))]
    hip = floor - h * 0.44
    o += seg((x - 1, hip), (x - h * 0.05, floor - 1.6), h * 0.085, "#55606d") + seg((x, hip), (x + h * 0.045, floor - 1.6), h * 0.085, "#55606d")
    o += seg((x - 0.4, sh + h * 0.05), (x - 0.4, hip), h * 0.17, shirt)
    o += seg((x, sh + 1), arm, h * 0.06, skin)
    o.append(f'<circle cx="{x + 0.6:.2f}" cy="{y + r:.2f}" r="{r:.2f}" fill="{skin}" stroke="{C.INK}" stroke-width="0.4"/>')
    o.append(f'<path d="M{x + 0.6 + r * 0.55:.2f},{y + r * 0.2:.2f}A{r:.2f},{r:.2f} 0 1 0 {x + 0.6 - r * 0.45:.2f},{y + 1.88 * r:.2f}Q{x - r * 0.1:.2f},{y + r * 0.7:.2f} {x + 0.6 + r * 0.55:.2f},{y + r * 0.2:.2f}Z" fill="{hair}" stroke="{C.INK}" stroke-width="0.35"/>')
    o.append(f'<circle cx="{x + 0.6 + r * 0.5:.2f}" cy="{y + r:.2f}" r="0.42" fill="{C.INK}"/>')
    return "".join(o)


def step6():
    sc = C.Scene(P)
    glider(sc, "light")
    pic = C.Picture("step-6", "A child stands behind the start line and holds the glider level at shoulder height. A close-up shows the pinch near the front end of the keel: the thumb on the near side, the forefinger behind it. The arrow points straight ahead.",
                    size=S5, page=5, kind="try", step=6, state=["clip_light"], shows_answer=False, hides="a level arrow, no flight path")
    fl, k, x = 43, 38.0, 10.5
    sh = fl - k * 0.75
    pic.add(f'<path d="M2,{fl}H86" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(person(x, fl, k, C.CHILD, "#5a3a26", C.SKIN_CHILD, (x + 9, sh)))
    pic.add(f'<path d="M{x + 6},{fl - 0.2}h4.5" stroke="{C.CORAL}" stroke-width="1.4"/>')
    s = k / 1200.0                                                 # a child of 1.2 m
    pic.add(sil(x + 10, sh - 1.0, 0, s * 1.25, C.SKY))
    fr = pic.scene(sc, (-9, 194), box=(33, 1.5, 52, 27))
    a = fr.w((66, 0.8, -12))
    pinch(pic, a[0], a[1], -115, 1.05)
    b = fr.w((-34, 0, 0))
    pic.arrow(fr, (b[0] - 17, 31), (b[0] - 1, 31), "level, straight ahead")
    pic.add(C.text(b[0] - 9, 37, "level", weight=800), C.leader(26, 38, x + 9, fl - 0.4), C.boxed(29, 37, "line"))
    return pic


def step7():
    sc = C.Scene(P)
    sc.parts.add("slip", lambda: C.block(100, 70, 0.6), "#ffffff", id=None)
    g = glider(sc, "light", at=(-150, 0, 20.8))
    glider(sc, "light", at=(158, 0, 24), tilt=[("y", -9)], ghost=True, parts=("plate", "side_l", "side_r"))
    sl = sc.put("slip", at=(116, 0, 0), rz=4)
    pic = C.Picture("step-7", "A dashed glider shows where the nose first touched the floor. A paper slip lies right there. The real glider slid on and lies further to the right.",
                    size=S5, page=5, kind="try", step=7, state=["clip_light"], shows_answer=False, hides="no distance is shown")
    fr = pic.scene(sc, (30, 200), room=(4, 0, 0, 0))
    x, y = fr.w((78, 10, 0.6))
    pic.add(C.boxed(58, 8, "slip: it first touched here"))
    pic.arrow(fr, (x + 1, 11.6), (78, 10, 0.6), "slip", w=1.3, hs=3.6)
    pic.pointer(fr, 27, 41, "it slid on", (4, B + 0.5, 30))
    return pic


def step8():
    sc = C.Scene(P)
    glider(sc, None)
    c = sc.put("clip_light", at=(-58, 0, 0))
    m, h = sc.put("clip_middle", at=(-118, 92, -10)), sc.put("clip_heavy", at=(-168, 0, -10))
    pic = C.Picture("step-8", "The light clip is pulled off forwards. The middle clip and the heavy clip lie ready.", size=S5, page=5, kind="try", step=8, state=["clip_light", "clip_middle", "clip_heavy"], shows_answer=False, hides="no result")
    fr = pic.scene(sc, (26, 205), crop=((-86, 34, -4), 124))
    pic.arrow(fr, (4, 38, 0), (-52, 38, 0), "the clip comes off forwards", w=1.3, hs=3.6)
    pic.pointer(fr, 70, 41, "middle", m.pt((-29, 9.5, -8)))
    pic.pointer(fr, 74, 10, "heavy", h.pt((-17, 0, 17)))
    pic.pointer(fr, 40, 8, "light", c.pt((-17, 0, 17)))
    return pic


def step9():
    x = BAL["light"]
    sc = C.Scene(P)
    sc.put("post")
    up = dict(at=(-x, 0, 46.8), tilt=[("x", 180)])
    g = glider(sc, "light", **up)
    P.add("mark", lambda: flat([(-1, 27), (1, 27), (1, 52), (-1, 52)], t=0.5), C.CORAL, id=None)
    sc.put("mark", at=(0, 0, 47.4))
    pic = C.Picture("step-9", "The glider lies upside down and level across the top edge of the post, its sides hanging down. A short pencil line on the card marks the place right above the post.",
                    size=S5, page=5, kind="try", step=9, state=["clip_light", "post"], new=[("post", 1)], shows_answer=False, hides="one clip only; the three marks are not compared")
    fr = pic.scene(sc, (14, 228), room=(0, 0, 0, 0))
    a = fr.w((0, 50, 47.6))
    pic.arrow(fr, (a[0] - 19, a[1] - 12), (0, 47, 47.6), "mark above the post's top edge", w=1.3, hs=3.6)
    pic.add(C.boxed(a[0] - 20, a[1] - 14, "mark"))
    pic.pointer(fr, 74, 40.5, "post", (-20, 6, 12))
    return pic


# ---------------------------------------------------------------- page 6
def sil(x, y, deg, s, col, op=1.0):
    """the glider from the side, nose to the right: front edge of the card at (x, y); s = picture mm per real mm"""
    p = lambda pts: "M" + "L".join(f"{-a * s:.2f},{-b * s:.2f}" for a, b in pts) + "Z"
    lw = 0.35
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({-deg:.1f})" stroke="{C.INK}" stroke-width="{lw}" stroke-linejoin="round" opacity="{op}">'
            f'<path d="{p([(50, 0), (150, 0), (150, -20), (50, -20)])}" fill="#cfa96d"/><path d="{p([(0, 0), (170, 0), (170, 30), (100, 30)])}" fill="{CARD}"/>'
            f'<circle cx="{17 * s:.2f}" cy="0" r="{17 * s:.2f}" fill="{col}"/></g>')


def answer():
    W, H = 122, 49
    pic = C.Picture("answer", "Three flights from the same hand, seen from the side. With the light clip the nose goes up and the glider flutters down after about 2 metres. "
                    "With the middle clip it glides to more than 3 metres. With the heavy clip the nose goes down and it dives after about 2 metres.", size=(W, H), page=6, kind="science",
                    state=["clip_light", "clip_middle", "clip_heavy"], drawn=["clip_light", "clip_middle", "clip_heavy"], shows_answer=True)
    k, x0, fl = 31.5, 8.0, 41.0
    X, Y = (lambda v: x0 + k * v), (lambda z: fl - k * z)
    pic.add(f'<path d="M2,{fl}H{W - 2}" stroke="{C.INK}" stroke-width="0.6"/>')
    for m in range(1, 4):
        pic.add(f'<path d="M{X(m):.2f},{fl}v2" stroke="{C.INK}" stroke-width="0.5"/>', C.text(X(m), fl + 6.2, f"{m} m"))
    dash = {"light": "0.4 1.9", "middle": "", "heavy": "3 1.5"}
    show = {"light": (1.86,), "middle": (2.75,), "heavy": (1.45,)}           # places where no glider lies on another clip's path
    GS = 0.06                                                      # picture mm for one real mm of the glider
    body, tops = [], []
    for n in ("light", "heavy", "middle"):
        path = O["paths_for_figures"][n]["path_t_x_z_nose"]
        d = "M" + "L".join(f"{X(p[1]):.2f},{Y(p[2]):.2f}" for p in path)
        for c, w_, da in (("#ffffff", 2.0, ""), (COL[n], 0.95, dash[n])):
            body.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w_}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{da}"' if da else "") + "/>")
        for v in show[n]:
            q = min(path, key=lambda p: abs(p[1] - v))
            tops.append(sil(X(q[1]) + BAL[n] * GS * math.cos(math.radians(q[3])), Y(q[2]) - BAL[n] * GS * math.sin(math.radians(q[3])), q[3], GS, COL[n]))
    pic.add(*body, *tops)
    end = {n: X(O["paths_for_figures"][n]["first_touch_m"]) for n in KINDS}
    for n in KINDS:
        pic.add(f'<path d="M{end[n] - 1.7:.2f},{fl - 0.5:.2f}h3.4" stroke="#ffffff" stroke-width="1.4"/><path d="M{end[n] - 1.7:.2f},{fl - 1.0:.2f}h3.4v1h-3.4z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>')
    pic.add(C.text(X(0) - 4, Y(1.15) + 8, "you let go", anchor="start"))
    pic.add(C.leader(66, 6, X(1.311), Y(0.975), dot=False), C.boxed(68, 6, "light flutters"))
    pic.add(C.leader(98, 16, X(2.263), Y(0.58), dot=False), C.boxed(98, 16, "middle glides"))
    pic.add(C.leader(28, 31, X(1.10), Y(0.88), dot=False), C.boxed(28, 31, "heavy dives"))
    return pic


def science():
    W, H = 174, 35
    pic = C.Picture("science", "The front of the glider from the side, three times. The air pushes up at the same place, near the front. A triangle marks the balance point. It is far behind it with the light clip, just behind it with the middle clip, and in front of it with the heavy clip.",
                    size=(W, H), page=6, kind="science", state=["clip_light", "clip_middle", "clip_heavy"], shows_answer=True)
    push = P.num("push", lambda: M.nominal()["x0"] * M.CARD_L)
    for i, (n, t) in enumerate(zip(KINDS, ("nose tips up", "steady", "nose goes down"))):
        sc = C.Scene(P)
        glider(sc, n, parts=("plate", "keel"))
        bx = 1.5 + i * 57.3
        fr = pic.scene(sc, (0, 180), box=(bx, 10, 56, 19), region=(-92, -21, 35, 18.5))
        u, b = fr.w((push, 0, -0.6)), fr.w((BAL[n], 0, 0.6))
        pic.arrow(fr, (u[0], u[1] + 12.5), (push, 0, -0.6), f"air push, {n}", w=1.3, hs=3.6, colour=C.SKY)
        pic.add(f'<path d="M{b[0]:.2f},{b[1] - 0.2:.2f}l-2.5,-4.4h5Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/>')   # a mark, not a force
        pic.add(C.boxed(bx + 28, 5.4, f"{n}: {t}"))
        if i == 0:
            pic.add(C.text(u[0] + 3, u[1] + 11.6, "air pushes up", anchor="start"), C.text(b[0] + 3.4, b[1] - 1.8, "balance point", anchor="start"))
        if i:
            pic.add(f'<path d="M{bx - 0.7:.2f},2V{H - 2}" stroke="{C.INK}" stroke-width="0.35"/>')
    return pic


def bend():
    sc = C.Scene(P)
    P.add("flap", lambda: M.extrude(M.Plane.XZ * M.Polygon((160, -T / 2), (170, 5 - T / 2), (170, 5 + T / 2), (160, T / 2), align=None), amount=B - 1, both=True), CARD, id=None)
    glider(sc, "heavy", parts=("plate_bent", "side_l", "side_r", "nosetape"))
    sc.put("flap")
    pic = C.Picture("bend", "The glider with the heavy clip. A close-up from the side shows the back edge bent up 5 mm above the flat card.", size=(62, 40), page=6, kind="science", state=["clip_heavy"], shows_answer=False)
    fr = pic.scene(sc, (30, 150), box=(1.5, 1.5, 38, 22))
    cut = C.Scene(P)
    cut.put("plate_bent"), cut.put("flap")
    z = pic.zoom(fr, (163.5, 0, 2), 10, (47.5, 25.5), 13, sc=cut, view=(0, 180), lw=0.6)
    a, b, c = z.w((170, 0, -T / 2)), z.w((160, 0, -T / 2)), z.w((170, 0, 5 - T / 2))
    pic.add(f'<path d="M{b[0]:.2f},{b[1]:.2f}L{a[0]:.2f},{a[1]:.2f}" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.1 0.8"/>')
    pic.arrow(z, a, (170, 0, 5 - T / 2), "back edge, bent up 5 mm", w=1.1, hs=3)
    pic.add(C.leader(17, 34, c[0], (a[1] + c[1]) / 2, dot=False), C.boxed(17, 34, "5 mm up"))
    return pic


FIGS = [hero, parts, adult_cut, adult_fit, adult_balance, adult_lane, adult_clear, step1, step2, step3, step4,
        guess("light", "guess-a", "The glider's nose with the light clip: a big hole goes through it. A question mark stands in front."),
        guess("middle", "guess-b", "The glider's nose with the middle clip: a small hole goes through it. A question mark stands in front."),
        guess("heavy", "guess-c", "The glider's nose with the heavy clip: it has no hole. A question mark stands in front."),
        step6, step7, step8, step9, answer, science, bend]


if __name__ == "__main__":
    pics = []
    for f in FIGS:
        if ONLY and f.__name__ not in ONLY and f.__name__ != "f":
            continue
        p = f()
        p.save(man)
        pics.append(p)
    man.write()
    os.makedirs(os.path.join(ROOT, "scratch", "DY+6"), exist_ok=True)
    W_, H_, b_ = C.sheet(pics, cols=2)
    out = os.path.join(ROOT, "scratch", "DY+6", "sheet")
    open(out + ".svg", "w", encoding="utf-8").write(C.svg(W_, H_, b_))
    import render
    render.svg_to_png(out + ".svg", out + ".png", 2000)
