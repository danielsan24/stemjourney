#!/usr/bin/env python3
"""The pictures of the card EM+4 "Leaves That Push Apart", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/EM+4/illustrations/make_figs.py [name ...]
World frame = the lid's own frame: underside of the lid z = 0, the person who looks sits at +x and reads LOOK, the leaves open along y.
The table top is at z = -POT_H. The pot, the bottle, the paper clip, the foil and the tape are simple solids at the sizes of the CAD file's
own constants; wire and foil are drawn a little thicker than they are, so that they read. Before page 6 the leaves always hang straight.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (17, 58)                            # the pot, in every picture
NEAR = (6, 58)                             # the bottle one finger above the foil: from lower down, so that the gap shows
TOPVIEW = (44, 58)                         # the lid alone, from higher up, the same side
ONLY = set(sys.argv[1:])
TONES = ("#e9b98f", "#8d5b3d", "#c68642", "#f3cfb0")      # skin of the child's hands: they differ from picture to picture
TONE_OF = {"hero": 1, "step-1": 0, "step-2": 2, "step-3": 3, "step-4": 1, "step-6": 1, "step-7": 1, "step-8": 1, "guess-a": 0, "guess-b": 0, "guess-c": 0, "answer": 3}
tone = TONES[0]
man = C.Manifest(HERE)
P = C.Parts("EM+4")
M = P.cad("experiments/EM+4/cad/em_plus_4.py")
I = P.num("nums", lambda: dict(D=M.LID_D, T=M.LID_T, top=M.TOP, pad=M.PAD, gd=M.GROOVE_D, mark=M.LID_T - M.MARK_D, ph=M.POT_H, ll=M.LEAF_L, lw=M.LEAF_W, lt=M.LEAF_TOP, hole=M.HOLE_D, wx=M.WORD_X))
GAP = json.load(open(os.path.join(C.ROOT, "experiments", "EM+4", "cad", "oracle.json"), encoding="utf-8"))["tips_open_mm_5_50_95"][1]      # mm between the tips, middle home
# the posed() numbers of the CAD: wire 1.0, clip 8 mm wide and 31 mm long, inner loop 5.5 mm, hook 25 mm under the top, pot 90 mm across
WIRE, CW, CL, HW, HANG, POT_D = 1.0, 8.0, 31.0, 5.5, 25.0, 90.0
FINGER = 15.0                              # "one finger above the foil"
WOOD, FOIL, TAPE_COL, METAL, PET = "#e0c9a4", "#cdd5de", "#f3e2a0", "#8c949e", "#d0e6f0"
Z_WIRE = I["top"] - I["gd"] + WIRE / 2     # axis of the flat half
Z_HOOK = I["top"] - HANG + WIRE / 2        # axis of the bottom of the hook
Z_FOIL = I["top"] + 0.45
Z_HOLE = Z_HOOK + WIRE / 2 - I["hole"] / 2
OPEN = math.degrees(math.asin(GAP / 2 / I["ll"]))      # lean of each leaf in the middle home
B_D, B_LEN, B_MID = 90.0, 300.0, 112.0     # the whole bottle: across, long, middle of its straight wall


def hand(x, y, s=1.0, ang=0.0, kind="pinch", cuff=C.CHILD):
    return C.hand(x, y, s, ang, kind, cuff=cuff, skin=None if cuff == C.GROWN else tone)


class Mesh:
    """triangles in the form cadfig expects from a solid"""

    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        class V:
            __slots__ = ("X", "Y", "Z")

            def __init__(s, p):
                s.X, s.Y, s.Z = map(float, p)
        return [V(p) for p in self.v], self.t


def ring_mesh(rings):
    """a closed solid through rings of points (counter-clockwise seen from the end), with flat caps"""
    m, n = Mesh(), len(rings[0])
    for r in rings:
        m.v += [np.array(p, float) for p in r]
    for i in range(len(rings) - 1):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            m.t += [(a, b, a + n), (b, b + n, a + n)]
    k = (len(rings) - 1) * n
    m.t += [(0, j + 1, j) for j in range(1, n - 1)] + [(k, k + j, k + j + 1) for j in range(1, n - 1)]
    return m


def tube(path, r, n=12):
    p = np.array(path, float)
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    u = np.cross(t[0], (0.31, 0.52, 0.79))
    rings = []
    for q, d in zip(p, t):
        u = u - (u @ d) * d
        u /= np.linalg.norm(u)
        w = np.cross(d, u)
        rings.append([q + r * (math.cos(a) * u + math.sin(a) * w) for a in (2 * math.pi * j / n for j in range(n))])
    return ring_mesh(rings)


def band(way, width, th=0.35):
    """a strip along way = [(x, z), ...], `width` wide along y"""
    q = np.array(way, float)
    tan = np.gradient(q, axis=0)
    tan /= np.linalg.norm(tan, axis=1)[:, None]
    nor = np.stack([-tan[:, 1], tan[:, 0]], 1)
    a, b, w = q + nor * th / 2, q - nor * th / 2, width / 2
    return ring_mesh([[(a[i, 0], -w, a[i, 1]), (b[i, 0], -w, b[i, 1]), (b[i, 0], w, b[i, 1]), (a[i, 0], w, a[i, 1])][::-1] for i in range(len(q))])


def arc(c, u, v, r, a0, a1, n=9):
    c, u, v = (np.array(k, float) for k in (c, u, v))
    return [c + r * (math.cos(math.radians(a)) * u + math.sin(math.radians(a)) * v) for a in np.linspace(a0, a1, n)]


def clip_path(bent=True):
    """the paper clip, wire axis. bent: outer loop flat (z = 0, from x = 0 to +x), inner loop hanging down at x = 0, its short end bent out.
    not bent: the inner loop lies in the outer loop"""
    w, h, r = CW / 2 - WIRE / 2, HW / 2 - WIRE / 2, 1.2
    X, Y = (1, 0, 0), (0, 1, 0)
    end = CL - WIRE / 2 - w
    p = [np.array((q, w, 0.0)) for q in np.linspace(CL * 0.35, end, 6)]
    p += arc((end, 0, 0), Y, X, w, 0, 180, 17)
    k = (w + h) / 2                                        # the bend at x = 0 leads from the outer side to the inner loop
    p += [np.array((q, -w, 0.0)) for q in np.linspace(end - 2, k, 8)]
    p += arc((k, -w + k, 0), Y, X, k, 180, 270, 9)[1:]
    dn = HANG - (I["top"] - Z_WIRE) - WIRE / 2             # depth of the hook under the flat half
    if bent:
        q = arc((0, h - r, -r), Y, (0, 0, 1), r, 90, 0, 7)
        q += [np.array((0, h, z)) for z in np.linspace(-r - 1, -dn + h, 8)]
        q += arc((0, 0, -dn + h), Y, (0, 0, -1), h, 0, 180, 13)[1:]
        up = -Z_WIRE - 6.0
        q += [np.array((0, -h, z)) for z in np.linspace(-dn + h + 1, up - 5, 5)]
        q += [np.array((-(t ** 1.5) * 4.0, -h, up - 5 + 5 * t)) for t in np.linspace(0.2, 1, 6)]
    else:
        q = arc((k, h - k, 0), Y, X, k, 270, 360, 9)[1:]
        q += [np.array((x, h, 0.0)) for x in np.linspace(k + 1, dn - h, 8)]
        q += arc((dn - h, 0, 0), Y, X, h, 0, 180, 13)[1:]
        q += [np.array((x, -h + 0.0, 0.0)) for x in np.linspace(dn - h - 1, 9, 5)]
    return p + q


def leaf():
    from build123d import Cylinder, Pos, Rot
    b = Pos(0, 0, -I["ll"]) * C.block(I["lw"], 0.4, I["ll"] + I["lt"])
    return b - Rot(90, 0, 0) * Cylinder(I["hole"] / 2, 2)


def bottle():
    d = B_D / 2
    k = [(0, 0), (33, 0), (d - 2, 7), (d, 16)]
    for z in (52, 172):                                    # two shallow ribs
        k += [(d, z - 3), (d - 1.6, z), (d, z + 3)]
    return C.turned(k + [(d, 206), (38, 230), (22, 258), (14.5, 272), (14.5, 280), (17, 281), (17, 284), (14, 285), (14, B_LEN), (11.5, B_LEN), (11.5, 270), (0, 262)])


def pot():
    d, w = POT_D / 2, 0.5
    return C.turned([(0, 9), (20, 5), (30, 0), (36, 0), (d - 2, 6), (d, 15), (d, I["ph"]), (d - w, I["ph"]), (d - w, 15.2), (d - 2.4, 6.6), (35.6, 1), (30.4, 1), (20.2, 6), (0, 10)])


def tape_lid():
    """tape over the rim of the lid, down to the wall of the pot (at +x)"""
    d, D = POT_D / 2, I["D"] / 2
    return band([(D - 13, I["T"] + 0.3), (D - 1, I["T"] + 0.3), (D + 0.35, 1.2), (D + 0.2, -0.6), (d + 0.7, -13), (d + 0.5, -16), (d + 0.5, -32)], 16)


def tape_foil():
    """tape along the right side of the foil (at +y): half on the foil, half on the lid"""
    from build123d import Rot
    h, zf, zl = I["pad"] / 2, Z_FOIL + 0.6, I["T"] + 0.25
    m = band([(h - 8, zf), (h - 0.5, zf), (h + 0.8, zf - 0.7), (h + 2.5, zl), (h + 10, zl)], 54)
    m.v = [np.array((-p[1], p[0], p[2])) for p in m.v]     # turned by 90 degrees about z
    return m


P.add("lid", lambda: M.lid(), C.SKY, marks=[I["mark"]], halo=C.PAPER)
P.add("clip", tube([p + (0, 0, Z_WIRE) for p in map(np.array, clip_path())], 0.62), METAL, id=None, label="paper clip")
P.add("clip_bold", tube([p + (0, 0, Z_WIRE) for p in map(np.array, clip_path())], 0.95), "#a9b1ba", id=None, label="paper clip")     # small pictures: the grey must show between the outlines
P.add("clip_flat", tube(clip_path(False), 0.62), METAL, id=None, label="paper clip")
P.add("foil", lambda: C.block(I["pad"], I["pad"], 0.3), FOIL, id=None, label="foil square")
P.add("leaf", leaf, FOIL, id=None, label="leaf")
P.add("bottle", bottle, PET, id=None, label="bottle", ang=0.12)
P.add("pot", pot, PET, id=None, label="pot", ang=0.12)
P.add("edge_tape", lambda: C.cylinder(POT_D + 1, 9, hole=POT_D - 2), TAPE_COL, id=None, label="tape")
P.add("tape_lid", tape_lid(), TAPE_COL, id=None, label="tape")
P.add("tape_foil", tape_foil(), TAPE_COL, id=None, label="tape")
P.add("tape_bit", lambda: C.block(46, 17, 0.4), TAPE_COL, id=None, label="tape")
P.add("table", lambda: C.block(900, 900, 20), WOOD, id=None)


def lid(sc, at=(0, 0, 0), clip="clip", foil=True, tape=True, leaves=0, spread=0.0, **k):
    """the lid with what is on it; leaves: how many hang on the hook"""
    x, y, z = at
    out = {"lid": sc.put("lid", at=at, **k)}
    if clip:
        out["clip"] = sc.put(clip, at=at)
    if foil:
        out["foil"] = sc.put("foil", at=(x, y, z + Z_FOIL))
    if tape:
        sc.put("tape_foil", at=at), sc.put("tape_foil", at=at, rz=180)
    for n in range(leaves):
        s = -1 if n == 0 else 1
        out["leaf" + "LR"[n]] = sc.put("leaf", at=(x, y + s * 1.3, z + Z_HOLE), tilt=[("x", s * spread)])
    return out


def table(sc, z, rz=None, back=165):
    """a table top at height z, its far edge level in the picture"""
    a = math.radians(VIEW[1] if rz is None else rz)
    d = 450 - back                                        # the far edge is `back` mm behind the pot
    return sc.put("table", at=(d * math.sin(a), -d * math.cos(a), z - 20), rz=VIEW[1] if rz is None else rz)


def pot_on_table(sc, feet=True):
    z = -I["ph"]
    table(sc, z)
    sc.put("pot", at=(0, 0, z), see=True)
    out = sc.put("pot", at=(0, 0, z), see=True)              # twice: clear plastic, but not invisible
    sc.put("edge_tape", at=(0, 0, -9))
    if feet:
        for a in (-90, 90):
            sc.put("tape_foot", at=(0, 0, z), rz=a)
    return out


P.add("tape_foot", band([(POT_D / 2 + 0.5, 32), (POT_D / 2 + 0.5, 16), (POT_D / 2 + 1.2, 6), (POT_D / 2 + 5, 0.4), (POT_D / 2 + 30, 0.4)], 17), TAPE_COL, id=None, label="tape")


def device(sc, spread=0.0, leaves=2, taped=True):
    pot_on_table(sc)
    out = lid(sc, leaves=leaves, spread=spread)
    if taped:
        for a in (-90, 90, 180):
            sc.put("tape_lid", rz=a)
    return out


def lying(sc, gap, ghost=False, dy=0.0):
    """the whole bottle lying in the air, `gap` mm above the foil, its neck to the right"""
    z = Z_FOIL + 0.3 + gap + B_D / 2
    its = [sc.put("bottle", at=(0, -B_MID + dy, z), tilt=[("x", -90)], ghost=ghost)]
    return its[0]


def shine(fr, b, ang=-52):
    """light on the clear bottle: two pale streaks along its wall"""
    o = ""
    for z0, z1, a, w in ((62, 160, ang, 6), (24, 44, ang, 6), (182, 204, ang, 6), (62, 120, ang + 11, 3)):
        q = [fr.w(b.pt((B_D / 2 * math.cos(math.radians(t)), B_D / 2 * math.sin(math.radians(t)), z))) for z, t in ((z0, a), (z1, a), (z1, a + w), (z0, a + w))]
        o += '<path d="M' + " ".join(f"{x:.2f},{y:.2f}" for x, y in q) + 'Z" fill="#ffffff" fill-opacity="0.85"/>'
    return o


def inside(box, *svgs):
    x, y, w, h = box
    return C._clipped("".join(svgs), f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/>')


def neck_hand(pic, fr, b, s, ang=8):
    x, y = fr.w(b.pt((0, 0, 287)))
    pic.add(inside(fr.box, hand(x + 1.0 * s, y, s, ang, "pinch")))
    return x, y


def question(x, y, r=4.6):
    return C.badge(x, y, "?", r=r, size=r * 1.4)


def vline(x, h):
    return f'<path d="M{x:.2f},0.5V{h - 0.5:.2f}" stroke="{C.INK}" stroke-width="0.5"/>'


S2 = (88.5, 35.5)


# ---------------------------------------------------------------- page 1
def hero():
    W, H = 182, 80
    pic = C.Picture("hero", "A clear pot stands on a table with a blue lid on top. A square of foil lies on the lid. Two thin foil leaves hang straight down inside the pot. "
                    "A child's hand holds a clear drinks bottle by its neck, lying in the air above the foil. Close-up: a wire hook under the lid carries the two leaves.",
                    size=(W, H), page=1, kind="cover", state=["lid"], shows_answer=False, hides="the leaves hang straight, a ? beside them")
    sc = C.Scene(P)
    device(sc)
    b = lying(sc, 42)
    fr = pic.scene(sc, VIEW, crop=((52, 86, -7), 348))
    pic.add(shine(fr, b))
    neck_hand(pic, fr, b, 1.8)
    z = pic.zoom(fr, (0, 0, -26), 31, (146, 54.5), 23, sc=under(), view=(4, 64), ring=False)
    pic.pointer(z, 160, 27, "wire hook", (0.4, HW / 2 - 0.5, -9))
    pic.pointer(z, 164.5, 74.5, "foil leaves", (I["lw"] / 2, 1.5, Z_HOLE - 24))
    x, y = fr.w((0, 0, 62))
    pic.arrow(fr, (x - 38, y - 7), (x - 38, y + 12), "bottle (down)", tip=(x - 38, y + 12), w=1.6, hs=4.6)
    pic.pointer(fr, 118, 29, "drinks bottle", b.pt((36, 20, 200)))
    pic.pointer(fr, 20, 49, "foil", (12, -22, Z_FOIL + 0.3))
    pic.pointer(fr, 20, 59.5, "lid", (30, -45, I["T"]))
    pic.pointer(fr, 20, 73, "clear pot", (POT_D / 2 * 0.5, -POT_D / 2 * 0.85, -70))
    x, y = fr.w((0, 22, -78))
    pic.add(question(x, y, 3.6))
    return pic


def under(leaves=2, spread=0.0):
    sc = C.Scene(P)
    lid(sc, leaves=leaves, spread=spread)
    return sc


def parts():
    pic = C.Picture("parts", "The printed lid, flat side down: a round blue plate with a raised square in the middle. The square has a slot in its middle and a shallow groove. "
                    "The word LOOK and a small arrow are cut in near the edge.", size=(80, 55), page=1, kind="bom", state=["lid"], shows_answer=False)
    sc = C.Scene(P)
    l = lid(sc, clip=False, foil=False, tape=False)["lid"]
    fr = pic.scene(sc, TOPVIEW, room=(7, 0, 7, 0))
    pic.pointer(fr, 16.5, 5, "raised square", l.pt((-20, -20, I["top"])))
    pic.pointer(fr, 64, 5, "slot", l.pt((-1.6, 5.6, I["top"] - 1.6)))
    pic.pointer(fr, 69.5, 38, "groove", l.pt((22, 4, I["top"] - I["gd"])))
    pic.add(C.boxed(12, 50, "lid ×1"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_cut():
    pic = C.Picture("adult-cut", "Left: a bottle stands on the table. A dashed line runs round it 15 cm above the table. Right: the lower part is the pot. Close-up of its cut edge: tape is folded over it, outside and inside.",
                    size=(82, 34.5), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only the pot")
    a = C.Scene(P)
    a.put("bottle")
    f = pic.scene(a, (0, 0), box=(6, 1.5, 17, 31.5))
    (x0, y), (x1, _) = f.w((-B_D / 2 - 10, 0, I["ph"])), f.w((B_D / 2 + 10, 0, I["ph"]))
    pic.add(f'<path d="M{x0:.2f},{y:.2f}H{x1:.2f}" stroke="{C.CORAL}" stroke-width="1" stroke-dasharray="2 1.1"/>')
    yb = f.w((0, 0, 0))[1]
    pic.add(f'<path d="M{f.w((40, 0, 0))[0]:.2f},{yb:.2f}H{x1 + 8:.2f}" stroke="{C.INK}" stroke-width="0.3"/>')
    pic.add(C.dim(x1 + 5.5, y, x1 + 5.5, yb, "15 cm"))
    b = C.Scene(P)
    b.put("pot", see=True), b.put("pot", see=True)
    b.put("edge_tape", at=(0, 0, I["ph"] - 9))
    f2 = pic.scene(b, (17, 0), box=(39, 11, 17, 22))
    P.add("wall", lambda: C.block(40, 1.0, 60), PET, id=None)
    P.add("fold", lambda: fold(), TAPE_COL, id=None)
    z = C.Scene(P)
    z.put("wall", at=(0, 0, -60)), z.put("fold")
    z.cut((8, 0, 0), (1, 0, 0))
    q = pic.zoom(f2, (POT_D / 2, 0, I["ph"]), 11, (67, 14.5), 12.5, ring=False, sc=recentre(z, (POT_D / 2, 0, I["ph"])), view=(14, 62))
    pic.add(C.text(47, 7, "pot"))
    pic.pointer(q, 67, 30.5, "tape", (POT_D / 2 + 6, -1.3, I["ph"] - 6))
    return pic


def recentre(sc, at):
    for i in sc.items:
        i.at = i.at + np.array(at, float)
    sc.cuts = [(p + np.array(at, float), n) for p, n in sc.cuts]
    return sc


def fold():
    """tape folded over an edge: outside, over the top, inside (drawn thicker)"""
    from build123d import Pos
    return Pos(0, 0, -9) * C.block(40, 2.6, 9.7) - Pos(0, 0, -60) * C.block(41, 1.02, 60.02)


def adult_clip():
    pic = C.Picture("adult-clip", "Left: a paper clip as you buy it, its inner loop inside its outer loop. Right: the inner loop is bent out and stands straight up from the outer loop, like an L. Its short end is bent out a little: the tip is free, with a gap between it and the long wire. "
                    "Below: the inner loop goes down through the slot of the lid; the outer loop will lie in the groove, towards the word LOOK.",
                    size=(82, 57), page=2, kind="inset", state=["lid"], shows_answer=False, hides="nothing: only the clip")
    a = C.Scene(P)
    a.put("clip_flat", rz=-60)
    pic.scene(a, (52, 0), box=(2.5, 5, 17, 23), lw=0.3)
    b = C.Scene(P)
    c = b.put("clip", tilt=[("x", 180)], rz=147)
    f2 = pic.scene(b, (24, 0), box=(27.5, 1.5, 29, 30), lw=0.3)
    pic.add(C.arrow(20.5, 12, 28, 12))
    pic.pointer(f2, 68.6, 6, "inner loop", c.pt((0, HW / 2 - 0.5, -14)))
    pic.pointer(f2, 68.6, 16, "short end", c.pt((-1.4, -HW / 2 + 0.5, -8.6)))
    pic.pointer(f2, 68.6, 27, "outer loop", c.pt((12, -3.5, Z_WIRE)))
    pic.add(f'<path d="M0.5,32.5H81.5" stroke="{C.INK}" stroke-width="0.5"/>')
    d = C.Scene(P)
    l = lid(d, clip=False, foil=False, tape=False)["lid"]
    k = d.put("clip_bold", at=(0, 0, 26))
    f3 = pic.scene(d, (34, 58), box=(0, 32.8, 82, 24.2), crop=((19, 0, 11), 104), lw=0.3)
    pic.pointer(f3, 14, 51.5, "slot", l.pt((-2.4, -4.6, I["top"] - 0.7)))
    pic.pointer(f3, 69, 43, "groove", l.pt((24, 4.5, I["top"] - I["gd"])))
    x, y = f3.w(k.pt((0, -HW / 2, Z_HOOK)))
    pic.arrow(f3, (x - 5, y - 8.5), (x - 5, y + 0.5), "slot (down)", tip=(x - 5, y + 0.5), w=1.2, hs=3.2)
    return pic


def adult_table():
    pic = C.Picture("adult-table", "The foot of the empty pot on a bare table. Two strips of tape, left and right, hold it to the table top.",
                    size=(82, 21), page=3, kind="inset", state=[], shows_answer=False, hides="nothing: an empty pot")
    sc = C.Scene(P)
    pot_on_table(sc)
    fr = pic.scene(sc, VIEW, crop=((0, 0, -118), 200))
    pic.pointer(fr, 14, 15.5, "tape", (0, -POT_D / 2 - 20, -I["ph"] + 0.7))
    pic.pointer(fr, 68, 13, "tape", (0, POT_D / 2 + 20, -I["ph"] + 0.7))
    return pic


# ---------------------------------------------------------------- page 4: build
def scissors(x, y, ang, s=1.0, open_=26):
    """round-tip scissors; the tips point along `ang` (0 = right), pivot at (x, y)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang}) scale({s})">'
    for k in (-1, 1):
        o += (f'<g transform="rotate({k * open_ / 2}) scale(1,{k})"><path d="M-3,-1.6L13,-1.3A1.5,1.5 0 0 1 13,1.7L-3,1.8Z" fill="#dfe3e8" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>'
              f'<path d="M-3,0L-7,2.2" stroke="{C.INK}" stroke-width="3.2"/><path d="M-3,0L-7,2.2" stroke="{C.CORAL}" stroke-width="2.4"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.INK}" stroke-width="2.5" transform="rotate(-20 -10.6 4.2)"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.CORAL}" stroke-width="1.7" transform="rotate(-20 -10.6 4.2)"/></g>')
    return o + f'<circle r="0.8" fill="{C.INK}"/></g>'


def step_1():
    pic = C.Picture("step-1", "A square of foil, 7 cm on each side. Beside it two thin strips of foil, half a centimetre wide and 7 and a half centimetres long. Round-tip scissors.",
                    size=S2, page=4, kind="build", step=1, state=[], new=[("foil", 1), ("leaf", 2)], shows_answer=False, hides="nothing: only foil", no_new_parts_reason="only foil, no printed part", parts_drawn=[])
    pic.parts = P
    k = 0.265                                              # picture mm for one real mm
    x, y, a = 6, 14, I["pad"] * k
    rect = lambda x, y, w, h: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{FOIL}" stroke="{C.INK}" stroke-width="0.4"/>'
    pic.add(rect(x, y, a, a), C.dim(x, y, x + a, y, "7 cm", off=3.2), C.dim(x + a, y, x + a, y + a, "7 cm", off=4.6))
    L, w = (I["ll"] + I["lt"]) * k, I["lw"] * k
    X = 41
    for i in (0, 1):
        pic.add(rect(X + 4.4 * i, y, w, L))
    pic.add(C.dim(X + 4.4 + w, y, X + 4.4 + w, y + L, "7½ cm", off=6.5))
    pic.add(C.text(X + 16.5, y - 3.2, "½ cm wide"), C.leader(X + 5.4, y - 3.8, X + w / 2, y + 1.6))
    pic.add(scissors(76.5, 20, 118, 0.8))
    pic.arrow(None, (65.5, 33), (65.5, 20), "cutting line (up)", w=1.2, hs=3.2)
    return pic


def step_2():
    pic = C.Picture("step-2", "A leaf lies on a folded paper towel on the table. A hand pushes the point of a pencil through it near one end. Close-up: the hole is half a centimetre from the end.",
                    size=S2, page=4, kind="build", step=2, state=[], shows_answer=False, hides="nothing: only foil", no_new_parts_reason="the same leaves", parts_drawn=[])
    P.add("towel", lambda: towel(), "#ffffff", id=None)
    P.add("pencil", lambda: C.turned([(0, 0), (1.0, 4.5), (3.6, 17), (3.6, 120), (0, 120)]), C.SUN, id=None)
    sc = C.Scene(P)
    table(sc, -6)
    sc.put("towel", at=(0, 0, -6))
    sc.put("leaf", at=(0, 26, 0.3), tilt=[("x", -90)])
    pc = sc.put("pencil", at=(0, 26, -0.4), tilt=[("y", 26), ("x", -14)])
    fr = pic.scene(sc, TOPVIEW, box=(0, 0, 59, S2[1]), crop=((2, 0, 14), 90))
    x, y = fr.w(pc.pt((0, 0, 40)))
    pic.add(inside(fr.box, hand(x + 1, y, 1.5, 28, "pinch")))
    q = fr.w((0, 26, 0.6))
    pic.arrow(fr, (q[0] - 14, q[1] - 13), (0, 26, 0.6), "leaf (hole)", tip=(q[0] - 2.2, q[1] - 2), w=1.2, hs=3.2)
    pic.pointer(fr, 16, 31, "paper towel", (34, -22, 0))
    k = 2.3
    cx, cy, w = 67, 11, I["lw"] * k
    pic.add(f'<rect x="59" y="0" width="30" height="{S2[1]}" fill="{C.BG}"/>', vline(59, S2[1]))
    pic.add(f'<path d="M{cx - w / 2:.2f},33V{cy}h{w:.2f}V33" fill="{FOIL}" stroke="{C.INK}" stroke-width="0.45"/><circle cx="{cx}" cy="{cy + I["lt"] * k:.2f}" r="{I["hole"] / 2 * k:.2f}" fill="{C.BG}" stroke="{C.INK}" stroke-width="0.45"/>')
    pic.add(f'<path d="M{cx:.2f},{cy + I["lt"] * k:.2f}H{cx + w / 2 + 3:.2f}M{cx + w / 2:.2f},{cy}h3" stroke="{C.INK}" stroke-width="0.3"/>')
    pic.add(dims_side(cx + w / 2 + 2, cy, cy + I["lt"] * k, "½ cm"), C.text(73.5, 6.6, "one leaf"))
    return pic


def dims_side(x, y0, y1, s):
    """a short upright dimension with its size beside it"""
    o = f'<path d="M{x:.2f},{y0 + 2:.2f}V{y1 - 2:.2f}" stroke="{C.INK}" stroke-width="0.45"/>'
    for y, d in ((y0, 1), (y1, -1)):
        o += f'<path d="M{x:.2f},{y:.2f}l-1,{2.2 * d}h2Z" fill="{C.INK}"/>'
    return o + C.text(x + 1.6, (y0 + y1) / 2 + 1.4, s, anchor="start")


def towel():
    from build123d import Pos
    return C.block(92, 116, 2.8) + Pos(-1.2, -1.2, 2.8) * C.block(89.6, 113.6, 0.4) + Pos(0, 0, 3.2) * C.block(92, 116, 2.8)


def step_3():
    pic = C.Picture("step-3", "Left: the paper clip lies in the groove of the lid. The foil square comes down on the raised square. Right: the foil lies over the wire, taped down along its left side and its right side.",
                    size=S2, page=4, kind="build", step=3, state=["lid"], new=[("lid", 1)], shows_answer=False, hides="nothing: no leaves yet")
    h = S2[1]
    for i in (0, 1):
        sc = C.Scene(P)
        l = lid(sc, clip="clip" if i else "clip_bold", foil=False, tape=bool(i))["lid"]
        fo = sc.put("foil", at=(0, 0, Z_FOIL + (0 if i else 46)))
        table(sc, 0)
        f = pic.scene(sc, TOPVIEW, box=(44.25 * i, 0, 44.25, h), crop=((0, 0, 0 if i else 17), 75), lw=0.45 if i else 0.28)
        if i == 0:
            pic.arrow(f, (18, -20, 44), (18, -20, I["top"]), "lid.raised_square", w=1.2, hs=3.2)
            pic.pointer(f, 37.5, 25, "wire", (18, CW / 2 - 0.5, Z_WIRE + 0.6))
        else:
            pic.pointer(f, 53, 5, "tape", (-4, -37, 2.6))
            pic.pointer(f, 79, 5, "tape", (-14, 37, 2.6))
            x, y = f.w((6, 2, Z_FOIL + 0.3))
            pic.add(hand(x, y, 0.95, -52, "point"))
    pic.add(vline(44.25, h))
    return pic


def step_4():
    pic = C.Picture("step-4", "A grown-up's hand holds the lid in the air. The wire hook points down below it, with one leaf on it. A child's hand brings the second leaf. Close-up from just below: the short end of the hook is free, with a gap under the lid. The hole of the leaf slips over it.",
                    size=S2, page=4, kind="build", step=4, state=["lid"], shows_answer=False, hides="the leaves hang straight", no_new_parts_reason="the leaves were cut in step 1")
    v = (-1, 58)                                           # from just below the lid, so that the gap over the free end shows
    sc = C.Scene(P)
    lid(sc, leaves=1)
    l2 = sc.put("leaf", at=(-1, -30, -14))
    fr = pic.scene(sc, v, box=(0, 0, *S2), crop=((0, 40, -34), 130))
    x, y = fr.w((0, 59, 1))                               # the edge of the lid lies between the fingers (above) and the thumb (below)
    pic.add(inside(fr.box, hand(x - 2.6, y - 0.2, 1.15, 6, "pinch", cuff=C.GROWN)))
    x, y = fr.w(l2.pt((0, 0, -22)))
    pic.add(inside(fr.box, hand(x - 0.5, y, 1.15, 200, "pinch")))
    z = C.Scene(P)
    lid(z, leaves=1)
    z.get("leaf").move(dy=2.4)
    n = z.put("leaf", at=(-4, -17, -17), tilt=[("x", -14)])
    f = pic.zoom(fr, (0, -4, -13), 21, (68.5, 20), 14.7, sc=z, view=v, ring=False)
    a, t = f.w(n.at), f.w((-3.6, -HW / 2 + 0.5, Z_WIRE - Z_WIRE - 6.6))
    pic.arrow(f, (a[0] + 0.4, a[1] - 1.9), t, "hook (short end)", bend=1.6, w=1.0, hs=2.8)
    return pic


def step_5():
    pic = C.Picture("step-5", "The lid lies on the pot with the foil on top. Three strips of tape hold it: left, right and at the back. The leaves hang straight. An eye looks at the leaves from the side with the word LOOK.",
                    size=S2, page=4, kind="build", step=5, state=["lid"], shows_answer=False, hides="the leaves hang straight", no_new_parts_reason="lid and pot are ready")
    sc = C.Scene(P)
    device(sc)
    fr = pic.scene(sc, (24, 58), crop=((0, 0, -38), 176))
    pic.pointer(fr, 13, 13, "tape", (0, -52, I["T"] + 0.6))
    pic.pointer(fr, 17, 5, "tape", (-52, 0, I["T"] + 0.6))
    pic.pointer(fr, 76, 6, "tape", (0, 52, I["T"] + 0.6))
    pic.pointer(fr, 76, 18, "LOOK", (I["wx"] + 2, 9, I["T"]))
    x, y = fr.w((0, 0, Z_FOIL))
    pic.arrow(fr, (x, y - 8.5), (0, 0, Z_FOIL + 0.3), "lid (down on the pot)", w=1.2, hs=3.2)
    x, y = fr.w((2, 3, -62))
    pic.add(f'<path d="M69,31L{x + 1:.2f},{y:.2f}" stroke="#ffffff" stroke-width="1.2"/><path d="M69,31L{x + 1:.2f},{y:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.6 1.1"/>', C.eye(74, 32, 1.1))
    return pic


# ---------------------------------------------------------------- page 5: guess and try
def mini(pic, box, rubbed, ok):
    sc = C.Scene(P)
    device(sc)
    b = lying(sc, FINGER)
    fr = pic.scene(sc, NEAR, box=box, crop=((0, 22, -14), 186), lw=0.24)
    neck_hand(pic, fr, b, 0.6)
    pic.add(shine(fr, b))
    bx = box[0] + box[2]
    y = box[1] + box[3] - 7.5
    pic.add(C.tick_box(bx - 8, y, 6.4), C.tick(bx - 4.8, y + 3.2, 5) if ok else C.cross(bx - 4.8, y + 3.2, 5.6))
    pic.add(C.text(box[0] + box[2] / 2, box[1] + box[3] + 4.2, "rubbed" if rubbed else "not rubbed"))


def guess(letter, a, b, alt):
    pic = C.Picture("guess-" + letter, alt, size=(57.4, 31), page=5, kind="guess", state=["lid"], shows_answer=False, hides="one of three guesses, all drawn alike")
    mini(pic, (0.6, 0.6, 27.9, 24.4), False, a)
    mini(pic, (28.9, 0.6, 27.9, 24.4), True, b)
    pic.add(vline(28.7, 31))
    return pic


def guess_a():
    return guess("a", False, False, "Guess A: a cross for the bottle that is not rubbed and a cross for the rubbed bottle.")


def guess_b():
    return guess("b", False, True, "Guess B: a cross for the bottle that is not rubbed and a tick for the rubbed bottle.")


def guess_c():
    return guess("c", True, True, "Guess C: a tick for the bottle that is not rubbed and a tick for the rubbed bottle.")


T2 = (88.5, 40.5)


def test(pic):
    sc = C.Scene(P)
    device(sc)
    b = lying(sc, 84)
    fr = pic.scene(sc, VIEW, crop=((0, 58, 30), 272))
    pic.add(shine(fr, b))
    neck_hand(pic, fr, b, 1.15)
    x, y = fr.w((0, 26, -50))
    pic.add(question(x, y, 3.6))
    return fr, b


def step_6():
    pic = C.Picture("step-6", "A hand holds the bottle by its neck, lying, high above the foil. An arrow shows it coming down slowly. Close-up: it stops one finger above the foil; a finger just fits between. The leaves hang straight, a question mark beside them.",
                    size=T2, page=5, kind="try", step=6, state=["lid"], shows_answer=False, hides="the leaves hang straight, a ? beside them", no_new_parts_reason="the bottle is a home item")
    fr, b = test(pic)
    pic.arrow(fr, (8, 14), (8, 32), "bottle (down)", tip=(8, 32), w=1.5, hs=4.2)
    z = C.Scene(P)
    lid(z, leaves=0)
    lying(z, FINGER)
    f = pic.zoom(None, (0, 0, Z_FOIL + 8), 25, (71, 25), 14.5, sc=z, view=(3, 58), ring=False)
    x, y = f.w((0, -4, Z_FOIL + 0.3 + FINGER / 2))
    pic.add(C._clipped(hand(x, y, FINGER * f.s / 2.75, 0, "point"), '<circle cx="71" cy="25" r="14.2"/>'))
    pic.add(C.boxed(71, 36.8, "one finger"))
    return pic


def step_7():
    pic = C.Picture("step-7", "One hand holds the bottle by its neck. The other hand rubs its wall to and fro with dry paper towel; an arrow with two heads along the wall shows the strokes. The pot is small in the distance, two big steps away.",
                    size=T2, page=5, kind="try", step=7, state=["lid"], shows_answer=False, hides="the leaves hang straight, far away", no_new_parts_reason="only the bottle and paper towel")
    sc = C.Scene(P)
    b = lying(sc, 0)
    fr = pic.scene(sc, VIEW, crop=((0, 30, 38), 208))
    pic.add(shine(fr, b, -34))
    neck_hand(pic, fr, b, 1.35)
    x, y = fr.w(b.pt((B_D / 2 * math.cos(math.radians(-50)), B_D / 2 * math.sin(math.radians(-50)), 100)))
    pic.add(f'<g transform="translate({x:.2f},{y:.2f}) scale(1.05)"><path d="M-9,1.5Q-10.5,-3.5 -5.5,-5Q-1,-8 3.5,-5.6Q9.5,-5.5 9,-0.5Q10,4 4,4Q-1,6 -5,4.2Q-9,4.6 -9,1.5Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<path d="M-5.5,-1.5q2,2 1,4.4M1,-0.6q-1,2 0.6,3.8M5.6,-0.6q0.6,1.6 -0.4,3" fill="none" stroke="{C.INK}" stroke-width="0.25"/></g>')
    pic.add(hand(x + 1.0, y - 2.6, 1.4, 62, "flat"))
    q = [fr.w(b.pt((B_D / 2 * math.cos(math.radians(8)), B_D / 2 * math.sin(math.radians(8)), z))) for z in (64, 160)]
    pic.add(*double(*q, w=1.3, hs=3.6))
    pic._aim(fr, q[1], b.pt((B_D / 2 * math.cos(math.radians(8)), B_D / 2 * math.sin(math.radians(8)), 160)), "bottle wall (to and fro)")
    pic.pointer(fr, 15, 6, "paper towel", (x - 7, y - 1))
    d = C.Scene(P)
    device(d)
    f2 = pic.scene(d, VIEW, box=(1, 22.5, 14, 17.5), crop=((0, 0, -66), 84), lw=0.2)
    pic.add(*double((17, 32.6), (62, 32.6), w=1.1, hs=3), C.boxed(39.5, 37.2, "two big steps away"))
    return pic


def double(a, b, w=1.4, hs=3.6):
    """one movement or one distance: an arrow with two heads"""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    e = lambda p, q, k: (q[0] + (p[0] - q[0]) * k, q[1] + (p[1] - q[1]) * k)
    c, d = e(b, m, 0.6), e(a, m, 0.6)
    return [C.arrow(*e(b, m, 0.2), *a, w=w, hs=hs), C.arrow(*e(a, m, 0.2), *b, w=w, hs=hs), f'<path d="M{c[0]:.2f},{c[1]:.2f}L{d[0]:.2f},{d[1]:.2f}" stroke="{C.INK}" stroke-width="{w}"/>']


def step_8():
    pic = C.Picture("step-8", "The rubbed bottle, lying, held by its neck. One arrow goes down to the foil, one goes up again: three times. The leaves are drawn before the bottle is near: straight, with a question mark. An eye watches them.",
                    size=T2, page=5, kind="try", step=8, state=["lid"], shows_answer=False, hides="the leaves hang straight, a ? beside them", no_new_parts_reason="the same bottle, now rubbed")
    fr, b = test(pic)
    pic.arrow(fr, (6.5, 13), (6.5, 30), "bottle (down)", tip=(6.5, 30), w=1.5, hs=4.2)
    pic.arrow(fr, (12, 30), (12, 13), "bottle (up again)", tip=(12, 13), w=1.5, hs=4.2)
    pic.add(C.boxed(10, 36, "3 times"))
    x, y = fr.w((2, 3, -66))
    pic.add(f'<path d="M66,37L{x + 1:.2f},{y:.2f}" stroke="#ffffff" stroke-width="1.2"/><path d="M66,37L{x + 1:.2f},{y:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.6 1.1"/>', C.eye(71, 37.2, 1.1))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    W, H = 90, 25.5
    pic = C.Picture("answer", "Left: the bottle that is not rubbed is one finger above the foil; the two leaves hang straight down. Right: the rubbed bottle is one finger above the foil; the two leaves have pushed apart like an upside-down V.",
                    size=(W, H), page=6, kind="science", state=["lid"], shows_answer=True)
    for i in (0, 1):
        sc = C.Scene(P)
        device(sc, spread=OPEN * i)
        b = lying(sc, FINGER)
        fr = pic.scene(sc, NEAR, box=(W / 2 * i, 0, W / 2, H - 6), crop=((0, 22, 5), 218), lw=0.3)
        pic.add(shine(fr, b))
        neck_hand(pic, fr, b, 0.85)
        pic.add(C.text(W / 2 * i + W / 4, H - 1.9, "rubbed" if i else "not rubbed"))
    pic.add(vline(W / 2, H))
    return pic



def sign(x, y, s, r=1.75):
    """a charge: a round + or -"""
    col = C.CORAL if s == "+" else "#2f6fb0"
    d = f"M{x - 0.95:.2f},{y:.2f}h1.9" + (f"M{x:.2f},{y - 0.95:.2f}v1.9" if s == "+" else "")
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#ffffff" stroke="{col}" stroke-width="0.35"/><path d="{d}" stroke="{col}" stroke-width="0.75"/>'


def science():
    """a plain diagram: + stays where it is, 4 of the - go from the foil into the leaves and come back"""
    W, H = 106, 37
    pic = C.Picture("science", "Two pictures. 1, bottle away: foil and leaves hold as many + as −; the leaves hang straight. 2, the rubbed bottle is near: its − pushes − from the foil down the wire. "
                    "The foil keeps its +, both leaves have too much − and push apart.", size=(W, H), page=6, kind="science", state=[], shows_answer=True, parts_drawn=[])
    w = W / 2
    for i, t in enumerate((("bottle away",), ("rubbed", "bottle near"))):
        x0 = i * w
        cx, yf = x0 + w / 2 + (5.5 if i else 6.5), 11.9
        near = i == 1
        pic.add(C.badge(x0 + 5, 17.5, str(i + 1), r=3, size=4.6), *[C.text(x0 + 2, 24.6 + 4.6 * k, u, anchor="start") for k, u in enumerate(t)])
        if near:
            pic.add(f'<rect x="{cx - 19}" y="1.4" width="38" height="7.2" rx="3" fill="{PET}" stroke="{C.INK}" stroke-width="0.4"/>', *[sign(cx - 15 + 5 * k, 5, "−") for k in range(7)])
        a = 17 if near else 0
        off = 3.0 if not near else 2.6
        pic.add(f'<path d="M{cx:.2f},{yf}V20.4M{cx - off:.2f},20.4H{cx + off:.2f}" stroke="{METAL}" stroke-width="1.1"/>')
        pic.add(f'<rect x="{cx - 18}" y="{yf - 2.4}" width="36" height="4.8" rx="0.8" fill="{FOIL}" stroke="{C.INK}" stroke-width="0.4"/>')
        for k in range(4):
            u = cx - 13.2 + 8.8 * k
            if near:
                pic.add(sign(u, yf, "+"))
            else:
                pic.add(sign(u - 2.1, yf, "+"), sign(u + 2.1, yf, "−"))
        for s in (-1, 1):
            body = f'<rect x="-2.3" y="-1.5" width="4.6" height="16.6" rx="0.6" fill="{FOIL}" stroke="{C.INK}" stroke-width="0.4"/>'
            body += "".join(sign(0, 1.6 + 3.9 * k, c) for k, c in enumerate("−−+−" if near else "+−"))
            pic.add(f'<g transform="translate({cx + s * off:.2f},20.4) rotate({-s * a})">{body}</g>')
        if near:
            for s in (-1, 1):
                x, y = cx + s * 11.5, 32.6
                pic.add(C.arrow(x, y, x + s * 7, y, w=1.3, hs=3.4))
            for s in (-1, 1):
                pic.add(C.arrow(cx + s * 4.2, 14.9, cx + s * 4.2, 20, w=0.9, hs=2.6, colour="#2f6fb0"))
        if i:
            pic.add(vline(x0, H))
    return pic


FIGS = [hero, parts, adult_cut, adult_clip, adult_table, step_1, step_2, step_3, step_4, step_5, guess_a, guess_b, guess_c, step_6, step_7, step_8, answer, science]
if __name__ == "__main__":
    for f in FIGS:
        n = f.__name__.replace("_", "-")
        if ONLY and n not in ONLY:
            continue
        tone = TONES[TONE_OF.get(n, 0)]
        f().save(man)
    man.write()
