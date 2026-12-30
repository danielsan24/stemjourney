#!/usr/bin/env python3
"""The pictures of the card CH+4 "Molecules You Can Hold", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/CH+4/illustrations/make_figs.py [name ...]
Every ball, peg and link stands where cad/ch_plus_4.py puts it (arms and depths of ../model.py). No picture before page 6 shows the
finished shape of a molecule: a cloud with a "?" hides the place, and the middle ball of water or carbon dioxide never shows both of its holes.
"""
import math
import os
import sys

import numpy as np
import shapely

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("CH+4")
K = P.cad("experiments/CH+4/cad/ch_plus_4.py")
N = P.num("sizes", lambda: {k: float(getattr(K.M, k)) for k in ("R_H", "R_O", "R_C", "DEEP", "PEG_L", "PEG_T", "LINK_T", "ARM_W", "ARM_C", "ARM_M", "WATER_DEG")}
          | {"LEVEL": float(K.LEVEL), "FLOOR": float(K.PAD + K.LETTER_DEEP), "BED_H": float(K.bed_level(K.M.R_H)), "BED_O": float(K.bed_level(K.M.R_O)), "BED_C": float(K.bed_level(K.M.R_C))})
RH, RO, RC, LEVEL = N["R_H"], N["R_O"], N["R_C"], N["LEVEL"]
HC, OC, CC, PEGC, LINKC = "#f1ecdf", C.CORAL, "#9fb0c3", C.SUN, C.LEAF
WOOD, SHEET, CARD = "#eadcc6", "#ffffff", "#d8b98c"


def _sides(n, c):
    """the three letters C of the four-hole carbon"""
    for a in (60, 180, 300):
        d = np.array([math.cos(math.radians(8)) * math.cos(math.radians(a)), math.cos(math.radians(8)) * math.sin(math.radians(a)), math.sin(math.radians(8))])
        if n @ d > 0.99 and abs(c @ d - 16.3) < 0.05:
            return True
    return False


# every ball with its middle at the origin; peg and link lie along x with their middle at the origin
BALL = dict(tol=0.02, ang=0.12)
P.add("hydrogen", lambda: K.hydrogen()[0], HC, marks=[("-x", -(RH - N["FLOOR"]))], label="hydrogen ball", **BALL)
P.add("oxygen_water", lambda: K.oxygen_water()[0], OC, marks=[RO - N["FLOOR"]], label="water oxygen", **BALL)
P.add("oxygen_double", lambda: K.oxygen_double()[0], OC, marks=[("-x", -(RO - N["FLOOR"]))], label="slot oxygen", **BALL)
P.add("carbon_double", lambda: K.carbon_double()[0], CC, marks=[RC - N["FLOOR"]], label="slot carbon", **BALL)
P.add("carbon_four", lambda: K.carbon_four()[0], CC, marks=[_sides], label="four-hole carbon", **BALL)
P.add("peg", lambda: K.Pos(0, 0, -K.M.PEG_T / 2) * K.peg(), PEGC)
P.add("link", lambda: K.Pos(0, 0, -K.M.LINK_T / 2) * K.link(), LINKC)


def whole(name):
    """Known fault of cadfig: the union of coplanar triangles can lose a face or a corner of it. Look up every triangle of the mesh
    in the drawn faces, put a lost one back, and stop if any area is still missing."""
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    area = {}                             # a sliver of the round surface gets a patch of its own, and so a ring of ink: give it to the round surface
    for f in faces:
        area[f[5]] = area.get(f[5], 0) + f[0].area
    big = max(area, key=area.get)
    if name not in ("peg", "link"):
        faces = [f[:5] + (big, f[6]) if f[6] == "face" and area[f[5]] < 0.3 else f for f in faces]
    N0, O0 = np.array([f[4] for f in faces]), np.array([f[1] for f in faces])
    off, extra = np.einsum("ij,ij->i", N0, O0), []
    for t, c, a in zip(tri, cr, ar):
        if a < 1e-4:
            continue
        n, m = c / (2 * a), t.mean(0)
        near = [faces[k] for k in np.flatnonzero((N0 @ n > 0.9999) & (np.abs(N0 @ m - off) < 0.01))]
        if any(f[0].buffer(0.003).contains(shapely.Point((m - f[1]) @ f[2], (m - f[1]) @ f[3])) for f in near):
            continue
        u = C._unit(t[1] - t[0])
        w = np.cross(n, u)
        g = shapely.Polygon([((q - t[0]) @ u, (q - t[0]) @ w) for q in t])
        extra.append((g, t[0], u, w, n, near[0][5] if near else big, "face"))
    P._mesh[name] = (V, F, faces + extra)
    gap = ar.sum() - sum(f[0].area for f in P._mesh[name][2])
    if extra:
        print(f"{name}: {len(extra)} lost triangle(s) put back, {sum(q[0].area for q in extra):.2f} mm2")
    if gap > 0.5:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


for _n in ("hydrogen", "oxygen_water", "oxygen_double", "carbon_double", "carbon_four", "peg", "link"):
    whole(_n)


for _n, _p in (("peg", 7.0), ("link", 7.0)):      # what a ball hides is left out: the end of a peg deep in its hole
    P.sub(_n + "_in", _n, [((-N["PEG_L"] / 2 + _p, 0, 0), (-1, 0, 0))], label=_n)
    P.sub(_n + "_both", _n, [((-N["PEG_L"] / 2 + _p, 0, 0), (-1, 0, 0)), ((N["PEG_L"] / 2 - _p, 0, 0), (1, 0, 0))], label=_n)


# ---------------------------------------------------------------- poses
V3 = lambda *a: np.array(a, float)
X, Y, Z, FRONT = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1), V3(0, -1, 0)


def unit(v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def rot(axis, deg):
    k, a = unit(axis), math.radians(deg)
    S = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(a) * S + (1 - math.cos(a)) * S @ S


def put(sc, name, R, at, **k):
    """a part turned by the matrix R (own axes -> world), its middle at `at`"""
    b = math.degrees(math.acos(max(-1.0, min(1.0, R[2, 2]))))
    if abs(math.sin(math.radians(b))) > 1e-6:
        a, c = math.degrees(math.atan2(R[1, 2], R[0, 2])), math.degrees(math.atan2(R[2, 1], -R[2, 0]))
    else:
        a, c = 0.0, math.degrees(math.atan2(R[1, 0], R[1, 1]))
    it = sc.put(name, rz=c, tilt=[("y", b), ("z", a)], at=tuple(at), **k)
    assert np.abs(it.R - R).max() < 1e-6, (name, R, it.R)
    return it


def end(sc, name, at, hole=Z, letter=FRONT, **k):
    """hydrogen or slot oxygen: its hole looks along `hole`, its letter along `letter`"""
    h, x = unit(hole), -unit(letter)
    return put(sc, name, np.stack([x, np.cross(h, x), h], axis=1), at, **k)


def stick(sc, name, at, d, letter, **k):
    """a peg or a link along d, turned as it sits in a ball whose letter looks along `letter`"""
    d, v = unit(d), unit(letter)
    if name.startswith("peg"):
        n = unit(np.cross(v, d) + v)
        return put(sc, name, np.stack([d, np.cross(n, d), n], axis=1), at, **k)
    return put(sc, name, np.stack([d, v, np.cross(d, v)], axis=1), at, **k)


TURNS = {"oxygen_water": [rot(Z, -N["WATER_DEG"] / 2) @ X, rot(Z, N["WATER_DEG"] / 2) @ X], "carbon_double": [X, -X],
         "carbon_four": [Z] + [V3(math.cos(math.radians(a)) * math.cos(math.radians(-19.4712206)), math.sin(math.radians(a)) * math.cos(math.radians(-19.4712206)), math.sin(math.radians(-19.4712206))) for a in (0, 120, 240)]}
KIND = {"water": ("oxygen_water", RO, N["ARM_W"], "peg", "hydrogen"), "co2": ("carbon_double", RC, N["ARM_C"], "link", "oxygen_double"),
        "methane": ("carbon_four", RC, N["ARM_M"], "peg", "hydrogen")}


def mol(sc, kind, R=np.eye(3), at=(0, 0, 0), sticks=(0, 1), ends=(0, 1), pull=0.0, **k):
    """a molecule, or part of one: its middle ball turned by R at `at`; the sticks and end balls named by number. pull: the end balls off by so many mm"""
    mid, r, arm, st, en = KIND[kind]
    at, out = np.array(at, float), {}
    out["mid"] = put(sc, mid, R, at, **k)
    for i, d0 in enumerate(TURNS[mid]):
        d = R @ d0
        up = R @ (Z if kind != "methane" else (-X if i == 0 else unit(np.cross(d0, unit(np.cross(Z, d0))))))
        if i in sticks:
            out[f"stick{i}"] = stick(sc, st + ("_both" if i in ends and not pull else ""), at + d * (r - N["DEEP"] + N["PEG_L"] / 2), d, up, **k)
        if i in ends:
            out[f"end{i}"] = end(sc, en, at + d * (arm + pull), -d, up, **k)
    return out


def stand(sc, name, x, y=0.0, peg=None, letter=FRONT, full=False, cut=True):
    """a hydrogen ball or slot oxygen on the table, hole up; peg: mm the peg or link still has to go down (0: home, None: none)"""
    r, bed, st = (RH, N["BED_H"], "peg") if name == "hydrogen" else (RO, N["BED_O"], "link")
    b = end(sc, name, (x, y, bed), Z, letter)
    s = None if peg is None else stick(sc, st + ("" if peg or full else "_in"), (x, y, bed + r - N["DEEP"] + N["PEG_L"] / 2 + peg), Z, letter, cut=cut)
    return b, s


def shadow(pic, fr, *spots):
    """soft shadows on the table under (x, y, radius)"""
    k = math.sin(math.radians(fr.P.view[0]))
    o = ""
    for x, y, r in spots:
        u, v = fr.w((x, y, 0))
        o += f'<ellipse cx="{u + 0.12 * r * fr.s:.2f}" cy="{v:.2f}" rx="{r * fr.s:.2f}" ry="{r * fr.s * k:.2f}" fill="#cfd6dd"/>'
    pic.under.insert(0, o)


def cloud(x, y, w, h, s="?", size=11):
    """hides an answer: a white cloud with a question mark, (x, y) its middle"""
    n = max(8, int(round((w + h) / 4.2)))
    pts = [(x + w / 2 * math.cos(2 * math.pi * i / n), y + h / 2 * math.sin(2 * math.pi * i / n)) for i in range(n)]
    d = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    for i in range(n):
        q = pts[(i + 1) % n]
        r = math.dist(pts[i], q) * 0.56
        d += f"A{r:.2f},{r:.2f} 0 0 1 {q[0]:.2f},{q[1]:.2f}"
    return f'<path d="{d}Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>' + (C.text(x, y + size * 0.36, s, size, weight=800, colour=C.PLUM) if s else "")


def hint(x, y, s, ok):
    """a small tick or cross with its word"""
    w = C.tw(s) + 7
    return (C.tick if ok else C.cross)(x - w / 2 + 2, y - 1.4, 5) + C.label(x - w / 2 + 6, y, s, anchor="start")


TURN = rot(Z, -32)                        # slot balls are turned a little, so that both bars of a link can be seen
VIEW = (24, 0)                            # the one viewpoint of every building step
LAID = (52, 0)                            # a molecule that lies on the table, letters up
ABOVE = (90, 0)                           # looking straight down on the paper
LIFT = 30                                 # mm a peg or a ball still has to go down
SKIN2 = "#a8704a"                         # two children take turns: two skin tones across the steps
S2 = (84, 50)                             # a step picture, two to a row


DESK = '<rect x="0" y="0" width="84" height="50" fill="#d3dde8"/>'      # the table under a white sheet of paper


# ---------------------------------------------------------------- the building steps
def pushing(name, ball, step, page, alt, **k):
    """steps 1 and 5: one peg (link) goes in, the other one is home"""
    st, r, bed = ("peg", RH, N["BED_H"]) if ball == "hydrogen" else ("link", RO, N["BED_O"])
    face = FRONT if st == "peg" else TURN @ FRONT
    sc = C.Scene(P)
    stand(sc, ball, -50, 0, LIFT, letter=face)
    stand(sc, ball, 6, 0, 0, letter=face)
    pic = C.Picture(name, alt, size=S2, page=page, kind="build", step=step, state=[ball, st], new=[(ball, 2), (st, 2)], shows_answer=False, **k)
    fr = pic.scene(sc, VIEW, crop=((8, 0, 49), 91))
    shadow(pic, fr, (-50, 0, 14), (6, 0, 14))
    x, y = fr.w((-50, 0, bed + r + LIFT + 15))
    pic.add(C.hand(x - 1.5, y, 1.15, 168, "pinch", skin=SKIN2 if step == 5 else None))
    pic.arrow(fr, (-50, 0, bed + r + LIFT - N["DEEP"] - 1), (-50, 0, bed + r), f"{ball}.{'hole' if st == 'peg' else 'slot'}", short=1.6)
    z = C.Scene(P)                        # the close-up: the ball turned so that the slit (or the flat link) faces the reader
    stand(z, ball, 0, 0, 0, letter=rot(Z, 45 if st == "peg" else -65) @ FRONT)
    zf = pic.zoom(None, (0, 0, bed + r + 1), 9.0 if st == "peg" else 11.5, (69, 28.5), 12.5, sc=z, view=(16, 0))
    u, v = fr.w((6 + 5, 0, bed + r + 2))
    d = f"M{u:.2f},{v:.2f}L56.5,28.5"
    pic.over.insert(0, f'<path d="{d}" stroke="#ffffff" stroke-width="1.2"/><path d="{d}" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic, fr, zf


def step1():
    pic, fr, zf = pushing("step-1", "hydrogen", 1, 4, "Step 1: two white hydrogen balls stand on the table, hole up. A child's hand pushes a yellow peg straight down into the left ball. The right ball has its peg. The close-up shows that only the last bit of the slit still shows.",
                          hides="no middle ball yet")
    x, y = zf.w((0, -5, N["BED_H"] + RH + 0.6))
    pic.add(C.leader(66.5, 45, x, y), C.boxed(66.5, 45, "last bit of slit"))
    return pic


def step5():
    pic, fr, zf = pushing("step-5", "oxygen_double", 5, 5, "Step 5: two red slot oxygens stand on the table, slot up. A child's hand pushes a green link straight down into the left one. The right one has its link. The close-up shows the flat link in the flat slot.",
                          hides="no middle ball yet")
    pic.add(C.boxed(66.0, 45, "link in its slot"))
    return pic


def onto(name, kind, step, page, alt, **k):
    """steps 2 and 6: the middle ball comes down onto the first peg (link), the second one waits"""
    ball, st, bed, r = ("hydrogen", "peg", N["BED_H"], RH) if kind == "water" else ("oxygen_double", "link", N["BED_O"], RO)
    mid, face = KIND[kind][0], FRONT if kind == "water" else TURN @ FRONT
    sc = C.Scene(P)
    x1, x2, top = 25, -52, bed + r - N["DEEP"] + N["PEG_L"]
    stand(sc, ball, x1, 0, 0, letter=face)
    stand(sc, ball, x2, 0, 0, letter=face)
    d1 = TURNS[mid][0]           # this hole looks down, the letter looks to the front
    R = np.stack([-Z, np.cross(face, -Z), face], axis=1) @ np.stack([d1, np.cross(Z, d1), Z], axis=1).T
    c = put(sc, mid, R, (x1, 0, top + KIND[kind][1] + 17))
    pic = C.Picture(name, alt, size=S2, page=page, kind="build", step=step, state=[ball, st, mid], new=[(mid, 1)], shows_answer=False, **k)
    fr = pic.scene(sc, VIEW, crop=((8, 0, 57), 100))
    shadow(pic, fr, (x1, 0, 14), (x2, 0, 14))
    pic.arrow(fr, (x1, 0, top + 16.5), (x1, 0, top + 1.5), st + ".tip")
    for x0, t in ((x1, "1st"), (x2, "2nd")):
        u, v = fr.w((x0 + 17, 0, 0))
        pic.add(C.boxed(u + 5, v - 2.5, t))
    return pic, fr, c, R


def step2():
    pic, fr, c, R = onto("step-2", "water", 2, 4, "Step 2: a child's hand holds the red water oxygen over the peg of the first hydrogen ball. An arrow points straight down. The second hydrogen ball with its peg waits beside it.",
                         hides="the hand covers the second hole; the second hydrogen is not on yet")
    d2 = R @ TURNS["oxygen_water"][1]
    assert d2[0] > 0.9, d2
    x, y = fr.w(np.array(c.at) + d2 * 13)
    pic.add(C.hand(x, y, 1.45, 6, "flat", skin=SKIN2))
    return pic


def step6():
    pic, fr, c, R = onto("step-6", "co2", 6, 5, "Step 6: a child's hand holds the grey slot carbon over the link of the first slot oxygen. An arrow points straight down. The second slot oxygen with its link waits beside it.",
                         hides="the hand covers the second slot; the second oxygen is not on yet")
    x, y = fr.w(np.array(c.at) + V3(4, 0, 13))
    pic.add(C.hand(x, y, 1.4, 6, "flat"))
    return pic


def step3():
    """laid down: letters up (it lies still), or one ball turned a quarter (it rocks)"""
    pic = C.Picture("step-3", "Step 3: on the left, letter up: H and O both look up, with a tick. On the right the letter H looks sideways, with a cross and a turning arrow. A cloud with a question mark hides the rest of each molecule.",
                    size=S2, page=4, kind="build", step=3, state=["hydrogen", "peg", "oxygen_water"], new=[], no_new_parts_reason="nothing new: the molecule is laid down", shows_answer=False,
                    hides="the second hydrogen is behind the question mark")
    for i, x0 in enumerate((0.0, 42.0)):
        sc = C.Scene(P)
        lean = rot(Y, 0 if i == 0 else math.degrees(math.asin((RH - LEVEL) / N["ARM_W"])))
        d1 = TURNS["oxygen_water"][0]
        R = lean @ rot(Z, 180 - math.degrees(math.atan2(d1[1], d1[0])))
        m = mol(sc, "water", R, (0, 0, LEVEL), sticks=(0,), ends=() if i else (0,))
        d, up = R @ d1, R @ Z
        if i:
            end(sc, "hydrogen", V3(0, 0, LEVEL) + d * N["ARM_W"], -d, rot(d, -62) @ up)
        fr = lay(pic, sc, (x0, 0, 42, 50), (-22, -2, LEVEL), 50)
        shadow(pic, fr, (0, 0, 15), (-N["ARM_W"], 0, 14))
        x, y = fr.w((3, -34, LEVEL))
        pic.add(cloud(x, y, 18, 17))
        if i:
            u, v = fr.w(V3(0, 0, LEVEL) + d * N["ARM_W"] + V3(0, 0, RH))
            pic.arrow(fr, (u - 6.5, v + 17), (u - 1.5, v + 1.2), "hydrogen.top (its letter comes up here)", bend=5.5)
        pic.add(hint(x0 + 21, 8, "letters up" if i == 0 else "sideways", i == 0))
    pic.add(f'<path d="M42,1V49" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic


def lay(pic, sc, box, centre, half):
    """a scene drawn into a part of the picture, cut at its edges"""
    p = C.Proj(sc, LAID)
    x, y = p.p(centre)
    h = half * box[3] / box[2]
    pic.parts = sc.parts
    fr = C.Frame(p, (x - half, y - h, x + half, y + h), box)
    pic.under.append(fr.draw(crop=True))
    pic.frames.append(fr)
    return fr


def paper(sc, x0, y0, x1, y1, z):
    n = f"paper_{x0:.0f}_{y0:.0f}_{x1:.0f}_{y1:.0f}"
    P.add(n, lambda: C.block(x1 - x0, y1 - y0, 0.3), SHEET, id=None)
    return sc.put(n, at=((x0 + x1) / 2, (y0 + y1) / 2, z))


def step4():
    sc = C.Scene(P)
    d1 = TURNS["oxygen_water"][0]
    R = rot(Z, 180 - math.degrees(math.atan2(d1[1], d1[0])))
    mol(sc, "water", R, (0, 0, LEVEL), sticks=(0,), ends=(0,))
    top = LEVEL + RO - 1 + 0.2
    paper(sc, -297, -210, 0, 0, top)
    pic = C.Picture("step-4", "Step 4, seen from straight above: the corner of the sheet of paper sits on the middle of the O. Its edge runs over the middle of one H. A cloud with a question mark hides where the other H is.",
                    size=S2, page=4, kind="try", step=4, state=["hydrogen", "peg", "oxygen_water"], new=[], no_new_parts_reason="only the sheet of paper", shows_answer=False,
                    hides="the second hydrogen is behind the question mark, on both sides of the paper's edge")
    fr = pic.scene(sc, ABOVE, crop=((-10, -6, 0), 72))
    x, y = fr.w((14, -30, top))
    pic.add(cloud(x, y, 34, 16.5))
    u, v = fr.w((0, 0, top))
    pic.arrow(fr, (u + 15, v - 11), (u + 0.4, v - 0.4), "paper corner on the O", )
    pic.add(C.boxed(u + 20, v - 13.5, "corner on O"))
    u, v = fr.w((-47, 0, top))
    pic.pointer(fr, u + 1, v - 14.5, "edge over H", (-66, 0, top))
    pic.add(C.text(u - 6, v + 12, "paper", 5))
    pic.add(C.eye(6.8, 44.5, 0.95), C.text(12.5, 45.8, "from above", anchor="start"))
    pic.under.insert(0, DESK)
    return pic


def step7():
    sc = C.Scene(P)
    mol(sc, "co2", np.eye(3), (0, 0, LEVEL), sticks=(1,), ends=(1,))
    top = LEVEL + RC - 1 + 0.2
    paper(sc, -190, -210, 107, 0, top)
    pic = C.Picture("step-7", "Step 7, seen from straight above: the long edge of the sheet of paper runs over the middle of one O and the middle of the C. A cloud with a question mark hides where the other O is.",
                    size=(84, 41), page=5, kind="try", step=7, state=["oxygen_double", "link", "carbon_double"], new=[], no_new_parts_reason="only the sheet of paper", shows_answer=False,
                    hides="the second oxygen is behind the question mark, on both sides of the paper's edge")
    fr = pic.scene(sc, ABOVE, crop=((3, -2, 0), 72))
    x, y = fr.w((43, 0, top))
    pic.add(cloud(x, y, 33, 30))
    u, v = fr.w((-24, 0, top))
    pic.arrow(fr, (u, v + 14), (u, v + 0.6), "long edge of the paper on the O and the C")
    pic.add(C.text(u - 3, v + 8, "long edge", anchor="end"))
    pic.add(C.eye(7.5, 36, 0.95), C.text(14, 37.3, "from above", anchor="start"))
    pic.under.insert(0, DESK)
    return pic


def step8():
    """water comes apart: one hydrogen off, straight; the other ball stays under the hand"""
    sc = C.Scene(P)
    d1, z0 = TURNS["oxygen_water"][0], 34
    R = np.stack([-X, np.cross(FRONT, -X), FRONT], axis=1) @ np.stack([d1, np.cross(Z, d1), Z], axis=1).T
    m = mol(sc, "water", R, (22, 0, z0), sticks=(0,), ends=(0,), pull=17)
    pic = C.Picture("step-8", "Step 8: two children's hands pull the hydrogen ball and the water oxygen straight away from each other. The peg stays in one of them. The close-up shows a sideways pull with a cross.",
                    size=(84, 41), page=5, kind="build", step=8, state=["hydrogen", "peg", "oxygen_water"], new=[], no_new_parts_reason="water comes apart; its pieces are used again", shows_answer=False,
                    hides="the hand covers the second hole; the second hydrogen is not drawn")
    fr = pic.scene(sc, VIEW, crop=((12, 0, z0 + 3), 92))
    x, y = fr.w(m["mid"].at)
    pic.add(C.hand(x + 5.5, y + 0.5, 1.4, 0, "flat", skin=SKIN2))
    u, v = fr.w(m["end0"].at)
    pic.add(C.hand(u - 4.5, v + 0.5, 1.4, 180, "flat", skin=SKIN2))
    pic.add(C.arrow(u + 4, v + 14.2, u - 9, v + 14.2), C.arrow(x - 4, v + 14.2, x + 9, v + 14.2), C.text((u + x) / 2, v + 15.6, "straight"))
    pic.arrows.append({"target": "hydrogen and water oxygen, pulled apart along the peg", "tip_gap_mm": 0.0})
    z = C.Scene(P)
    mz = mol(z, "water", R, (22, 0, z0), sticks=(0,), ends=())
    end(z, "hydrogen", (22 - N["ARM_W"] - 1, 0, z0 - 9), rot(Y, 22) @ X, FRONT)
    zf = pic.zoom(None, (-3, 0, z0 - 3), 41, (31.2, 10.2), 9.2, sc=z, view=VIEW)
    pic.add(C.cross(35.7, 15.5, 5.5))
    return pic


def step9():
    """the four-hole carbon goes onto its third peg; two hydrogen balls are on, one still waits"""
    sc = C.Scene(P)
    x1, x2, bed = -10, 62, N["BED_H"]
    top = bed + RH - N["DEEP"] + N["PEG_L"]
    stand(sc, "hydrogen", x1, 0, 0)
    stand(sc, "hydrogen", x2, 0, 0)
    R = rot(Z, 180 - 28) @ rot(X, 180)
    at = V3(x1, 0, top + RC + 17)
    m = mol(sc, "methane", R, at, sticks=(1, 2), ends=(1, 2))
    pic = C.Picture("step-9", "Step 9: the grey four-hole carbon already carries two hydrogen balls. A child's hand holds it over the peg of a third one. An arrow points straight down. A fourth hydrogen ball with its peg waits.",
                    size=(84, 59), page=5, kind="build", step=9, state=["hydrogen", "peg", "carbon_four"], new=[("carbon_four", 1), ("hydrogen", 4), ("peg", 4)], shows_answer=False, hides="one ball is still missing")
    fr = pic.scene(sc, VIEW, crop=((8, 0, 79), 122))
    shadow(pic, fr, (x1, 0, 14), (x2, 0, 14))
    pic.arrow(fr, (x1, 0, top + 16.5), (x1, 0, top + 1.0), "peg.tip")
    x, y = fr.w(at + V3(15, 0, -3))
    pic.add(C.hand(x, y, 1.2, -8, "flat"))
    return pic


def step10():
    sc = C.Scene(P)
    R = rot(X, 14) @ rot(Y, 38) @ rot(Z, 25)
    at = V3(-6, 0, 98)
    m = mol(sc, "methane", R, at, sticks=(0, 1, 2, 3), ends=(0, 1, 2, 3))
    pic = C.Picture("step-10", "Step 10: a child's hand holds the finished methane in the air over the table. An arrow points down to the table, where a cloud with a question mark hides how it will stand.",
                    size=(84, 59), page=5, kind="try", step=10, state=["hydrogen", "peg", "carbon_four"], new=[], no_new_parts_reason="methane is finished", shows_answer=False,
                    hides="methane is still in the air; a question mark hides how it stands")
    fr = pic.scene(sc, VIEW, crop=((8, 0, 69), 114))
    x, y = fr.w((-6, 0, 0))
    pic.under.insert(0, f'<rect x="0" y="{y - 9:.2f}" width="84" height="40" fill="#dde4ec"/><path d="M0,{y - 9:.2f}H84" stroke="{C.INK}" stroke-width="0.4"/>')
    pic.add(cloud(x, y - 2.2, 44, 10, "?", 8))
    lo = min(m.values(), key=lambda q: q.at[2])
    u, v = fr.w(np.array(lo.at) - V3(0, 0, RH))
    pic.add(C.arrow(x + 20, y - 24, x + 20, y - 8.4))
    top = max((q for k, q in m.items() if k.startswith("end")), key=lambda q: q.at[0] + 0.5 * q.at[2])
    u, v = fr.w(top.at)
    pic.add(C.hand(u + 2, v, 1.4, 10, "flat", skin=SKIN2))
    return pic


# ---------------------------------------------------------------- the three guesses: plain round shapes, no letters
def guess(letter, a, b, alt):
    pic = C.Picture("guess-" + letter, alt, size=(56, 27), page=4, kind="guess", state=[], shows_answer=False, hides="three guesses drawn alike, without names or letters")
    o = ""
    for x, bent in ((14.5, a), (41.5, b)):
        h = 4.6 if bent else 0.0
        mid, l, r = (x, 13.5 + h), (x - (7.6 if bent else 9.2), 13.5 - h), (x + (7.6 if bent else 9.2), 13.5 - h)
        for q in (l, r):
            o += f'<path d="M{mid[0]},{mid[1]}L{q[0]},{q[1]}" stroke="{C.INK}" stroke-width="2.2"/>'
        for (u, v), rr, c in ((l, 3.2, "#ffffff"), (r, 3.2, "#ffffff"), (mid, 3.8, "#c9b6e4")):
            o += f'<circle cx="{u}" cy="{v}" r="{rr}" fill="{c}" stroke="{C.INK}" stroke-width="0.6"/>'
    pic.add(o, f'<path d="M28,4V23" stroke="{C.INK}" stroke-width="0.3" stroke-dasharray="1.2 1"/>')
    return pic


# ---------------------------------------------------------------- page 1
def loose(sc, name, x, y, hole, el=8, r=None, z=0.0):
    """a ball that lies on the table as it rolled: its letter looks at the reader (el degrees up), one hole at `hole` degrees
    (0 = right, 90 = up). The second hole of a middle ball points down behind the ball: it is not seen"""
    r = r or {"hydrogen": RH, "oxygen_water": RO, "oxygen_double": RO}.get(name, RC)
    L = rot(X, -el) @ FRONT
    h = math.cos(math.radians(hole)) * X + math.sin(math.radians(hole)) * np.cross(L, X)
    at = (x, y, r + z)
    if name in ("hydrogen", "oxygen_double"):
        return end(sc, name, at, h, L)
    d1 = TURNS[name][0]
    R = np.stack([h, np.cross(L, h), L], axis=1) @ np.stack([d1, np.cross(Z, d1), Z], axis=1).T
    return put(sc, name, R, at)


def lying(sc, name, x, y, rz):
    h = N["PEG_T"] if name == "peg" else N["LINK_T"]
    return sc.put(name, rz=rz, at=(x, y, h / 2))


def hero():
    pic = C.Picture("hero", "Loose pieces on a table. On the left, water: one red ball with the letter O, two white balls with the letter H and two yellow pegs. On the right, carbon dioxide: one grey ball with the letter C, two red balls with the letter O and two green links. Between the balls of each group stands a question mark: what shape will they make?",
                    size=(182, 90), page=1, kind="cover", state=["hydrogen", "oxygen_water", "peg", "oxygen_double", "carbon_double", "link"], shows_answer=False, hides="loose pieces; only one hole of each middle ball can be seen")
    sc = C.Scene(P)
    # water
    loose(sc, "hydrogen", -109, 30, 62)
    loose(sc, "hydrogen", -35, 30, 118)
    loose(sc, "oxygen_water", -72, -34, 160)
    lying(sc, "peg", -113, -32, 38)
    lying(sc, "peg", -31, -32, -32)
    # carbon dioxide
    loose(sc, "oxygen_double", 35, 30, 62)
    loose(sc, "oxygen_double", 109, 30, 118)
    loose(sc, "carbon_double", 72, -34, 90)
    lying(sc, "link", 31, -32, 36)
    lying(sc, "link", 113, -32, -36)
    fr = pic.scene(sc, (38, 0), crop=((0, 5, 16), 135))
    shadow(pic, fr, *[(i.at[0], i.at[1], 15.5) for i in sc.items if i.name not in ("peg", "link")])
    pic.under.insert(0, f'<rect x="0" y="0" width="182" height="90" fill="#e8eef4"/>')
    for x, t in ((-72, "water"), (72, "carbon dioxide")):
        u, v = fr.w((x, 40, 16))
        pic.add(cloud(u, v + 2, 27, 21, "?", 14))
        pic.add(C.boxed(u, 8.5, t, size=6))
    pic.add(f'<path d="M91,6V84" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.6 1.4"/>')
    return pic


def parts():
    pic = C.Picture("parts", "The 15 printed pieces: four white hydrogen balls and a red water oxygen with square holes, one grey four-hole carbon, two red slot oxygens and one grey slot carbon with flat slots, four yellow pegs and two green links.",
                    size=(98, 84), page=1, kind="bom", state=["hydrogen", "oxygen_water", "carbon_four", "oxygen_double", "carbon_double", "peg", "link"], new=[], shows_answer=False, hides="only one hole of the middle balls of water and carbon dioxide can be seen; the four-hole carbon shows two")
    sc = C.Scene(P)
    for i in range(4):
        stand(sc, "hydrogen", -75 + 38 * i, 120)
    loose(sc, "oxygen_water", 80, 120, 90, el=0, z=-5)
    for x in (-52, -10):
        stand(sc, "oxygen_double", x, 32, letter=TURN @ FRONT)
    loose(sc, "carbon_double", 56, 32, 90, el=0, z=-6)
    put(sc, "carbon_four", rot(Z, -70), (-60, -52, N["BED_C"]))
    for i in range(4):
        lying(sc, "peg", -6 + 15 * i, -52, 74)
    for i in range(2):
        lying(sc, "link", 63 + 24 * i, -52, 74)
    fr = pic.scene(sc, (38, 0), region=None, crop=((0, 25, 8), 102))
    for x, y, t in ((36, 120, "hydrogen ball ×4"), (80.3, 120, "water oxygen ×1"), (34, 32, "slot oxygen ×2"), (76, 32, "slot carbon ×1"), (20.5, -52, "four-hole carbon ×1"), (57, -52, "peg ×4"), (85, -52, "link ×2")):
        pic.add(C.text(x, fr.w((0, y, 0))[1] + 10.2, t))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    pic = C.Picture("adult-fit", "Two hydrogen balls, cut open. Left, with a cross: the peg stops too high and a long bit of its slit shows. Right, with a tick: the peg stands on the bottom of the hole and only the last bit of the slit shows.",
                    size=(82, 50), page=2, kind="inset", state=["hydrogen", "peg"], shows_answer=False, hides="one ball only")
    sc = C.Scene(P)
    for x, up in ((-34, 6), (34, 0)):
        stand(sc, "hydrogen", x, 0, up, letter=rot(Z, 45) @ FRONT, full=True, cut=False)
    sc.cut((0, 0, 0), FRONT)
    fr = pic.scene(sc, (10, 0), crop=((0, 0, 26), 72))
    pic.add(hint(*(fr.w((-34, 0, 0))[0] - 0.5, 46.5), "not far enough", False), hint(fr.w((34, 0, 0))[0], 46.5, "all the way in", True))
    u, v = fr.w((34, -4, N["BED_H"] + RH - 0.3))
    pic.add(C.leader(43, 14, u, v), C.boxed(41, 14, "last bit of slit"))
    return pic


def adult_pull():
    pic = C.Picture("adult-pull", "Left, with a tick: two balls are pulled straight apart along the peg. Right, with a cross: one ball is bent sideways on the peg.",
                    size=(82, 42), page=2, kind="inset", state=["hydrogen", "peg", "oxygen_water"], shows_answer=False, hides="one hydrogen ball only")
    d1 = TURNS["oxygen_water"][0]
    R = np.stack([-X, np.cross(FRONT, -X), FRONT], axis=1) @ np.stack([d1, np.cross(Z, d1), Z], axis=1).T
    for i, x0 in enumerate((0, 41)):
        sc = C.Scene(P)
        m = mol(sc, "water", R, (22, 0, 0), sticks=(0,), ends=() if i else (0,), pull=0 if i else 8)
        if i:
            end(sc, "hydrogen", (22 - N["ARM_W"] - 2, 0, -9), rot(Y, 22) @ X, FRONT)
        p = C.Proj(sc, (10, 0))
        a, b = p.p((-3, 0, -7))
        pic.parts = P
        fr = C.Frame(p, (a - 50, b - 50 * 42 / 41, a + 50, b + 50 * 42 / 41), (x0, 0, 41, 42))
        pic.under.append(fr.draw(crop=True))
        pic.frames.append(fr)
        u, v = fr.w((-3, 0, 0))
        if i:
            pic.add(C.curve_arrow(u - 13.5, v - 5.5, u - 17.5, v + 6, -2.5))
        else:
            pic.add(C.arrow(u - 6, v - 10.5, u - 16, v - 10.5), C.arrow(u + 6, v - 10.5, u + 16, v - 10.5))
        pic.add(hint(x0 + 20.5, 38, "sideways" if i else "straight", not i))
    pic.add(f'<path d="M41,1V41" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic


def adult_table():
    P.add("box", lambda: C.block(170, 120, 70), CARD, id=None)
    P.add("lid", lambda: C.block(176, 126, 22), "#c9a676", id=None)
    P.add("sheet", lambda: C.block(297, 210, 0.4), SHEET, id=None)
    pic = C.Picture("adult-table", "A clear table with a white sheet of paper and a closed cardboard box beside it.", size=(82, 46), page=3, kind="inset", state=[], shows_answer=False, hides="the pieces are in the closed box")
    sc = C.Scene(P)
    sc.put("sheet", at=(-90, 0, 0), rz=4)
    sc.put("box", at=(180, 30, 0), rz=-8)
    sc.put("lid", at=(180, 30, 50), rz=-8)
    fr = pic.scene(sc, (36, 0), crop=((20, 0, 22), 286))
    pic.under.insert(0, '<rect x="0" y="0" width="82" height="46" fill="#d3dde8"/>')
    u, v = fr.w((-90, 0, 0))
    pic.add(C.text(u, v + 1.4, "sheet of paper"))
    u, v = fr.w((180, -30, 73))
    pic.add(C.boxed(u, v + 11.5, "15 pieces"))
    return pic


def adult_look():
    pic = C.Picture("adult-look", "Where to look for cracks: the two halves at each end of a peg, and the bars of a link.", size=(82, 46), page=3, kind="inset", state=["peg", "link"], shows_answer=False, hides="peg and link only")
    sc = C.Scene(P)
    a, b = lying(sc, "peg", -25, 0, -14), lying(sc, "link", 25, 0, -14)
    fr = pic.scene(sc, (46, 0), crop=((0, 0, 3), 48))
    t, w = N["PEG_T"] / 2, N["LINK_T"] / 2
    x, y = 21, 7
    for q in ((-14, 2.2, t), (-14, -2.2, t)):
        pic.add(C.leader(x, y, *fr.w(a.pt(q))))
    pic.add(C.boxed(x, y, "two halves"))
    x = 62
    for q in ((9, 4.8, w), (9, -4.8, w)):
        pic.add(C.leader(x, y, *fr.w(b.pt(q))))
    pic.add(C.boxed(x, y, "bars"), C.text(20, 41.5, "peg: both ends"), C.text(61.5, 41.5, "link"))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Three finished molecules. Water, from above: the paper's corner is on the O and its edge over one H; the other H lies outside, about 1 cm away: bent. Carbon dioxide, from above: O, C and O lie along the paper's long edge: straight. Methane, from the side: it stands on three hydrogen balls, a fourth is on top: a pyramid.",
                    size=(174, 48), page=6, kind="result", state=["hydrogen", "peg", "oxygen_water", "oxygen_double", "link", "carbon_double", "carbon_four"], shows_answer=True)
    d1 = TURNS["oxygen_water"][0]
    top = LEVEL + RC + 0.2

    def panel(sc, view, centre, half, box):
        p = C.Proj(sc, view)
        a, b = p.p(centre)
        h = half * box[3] / box[2]
        fr = C.Frame(p, (a - half, b - h, a + half, b + h), box)
        pic.parts = P
        pic.under.append(fr.draw(crop=True))
        pic.frames.append(fr)
        return fr
    sc = C.Scene(P)
    mol(sc, "water", rot(Z, 180 - math.degrees(math.atan2(d1[1], d1[0]))), (0, 0, LEVEL))
    P.add("film", lambda: C.block(297, 210, 0.3), SHEET, id=None)
    sc.put("film", at=(-148.5, -105, top), see=True)
    f1 = panel(sc, ABOVE, (-14, -19, 0), 71, (0, 0, 58, 48))
    a, b = f1.w((0, -68, top)), f1.w((11.8, -68, top))
    q = f1.w((11.8, -45, top))
    pic.add(f'<path d="M{b[0]:.2f},{q[1] + 3.6:.2f}V{b[1] + 1.4:.2f}" stroke="{C.INK}" stroke-width="0.4"/>', C.arrow(a[0] - 5, a[1], a[0], a[1], w=0.7, hs=2.4), C.arrow(b[0] + 5, b[1], b[0], b[1], w=0.7, hs=2.4),
            C.text(a[0] - 6, a[1] + 1.4, "about 1 cm", anchor="end"))
    sc = C.Scene(P)
    mol(sc, "co2", np.eye(3), (0, 0, LEVEL))
    sc.put("film", at=(0, -105, top), see=True)
    f2 = panel(sc, ABOVE, (0, 4, 0), 72, (58, 0, 66, 48))
    sc = C.Scene(P)
    low = N["ARM_M"] * math.sin(math.radians(19.4712206))
    R = rot(Z, 45)
    m = mol(sc, "methane", R, (0, 0, 0), sticks=(0, 1, 2, 3), ends=(0, 1, 2, 3))
    base = min(i.verts()[:, 2].min() for i in m.values())
    assert sum(m[f"end{i}"].verts()[:, 2].min() - base < 0.05 for i in range(4)) == 3
    f3 = panel(sc, (24, 0), (0, 0, base + 40), 86, (124, 0, 50, 48))
    for x, w, t in ((29, 58, "water: bent"), (91, 66, "carbon dioxide: straight"), (149, 50, "methane: a pyramid")):
        pic.add(C.boxed(x, 5.2, t))
    pic.under.insert(0, '<rect x="0" y="0" width="124" height="48" fill="#d3dde8"/>')
    spots = [(q.at[0], q.at[1]) for k, q in m.items() if k.startswith("end") and k != "end0"]
    k = math.sin(math.radians(24))
    pic.under.insert(1, "".join(f'<ellipse cx="{f3.w((x, y, base))[0] + 0.6:.2f}" cy="{f3.w((x, y, base))[1]:.2f}" rx="{15 * f3.s:.2f}" ry="{15 * f3.s * k:.2f}" fill="#cfd6dd"/>' for x, y in spots))
    pic.add(C.text(149, 45.4, "3 balls touch"))
    pic.add(*[f'<path d="M{x},1V47" stroke="{C.INK}" stroke-width="0.45"/>' for x in (58, 124)])
    return pic


def science():
    pic = C.Picture("science", "Flat drawings. Water: the O has two bonds to H below and two purple clouds above, two more pairs of electrons without a bond. Carbon dioxide: the C has two double bonds that point opposite ways.",
                    size=(42, 52), page=6, kind="science", state=[], drawn=[], shows_answer=True)
    o, x, y = "", 21, 23
    ball = lambda u, v, r, c, t: f'<circle cx="{u:.2f}" cy="{v:.2f}" r="{r}" fill="{c}" stroke="{C.INK}" stroke-width="0.6"/>' + C.text(u, v + 1.7, t, 4.8, weight=800)
    bond = lambda a, b, off=0.0: f'<path d="M{a[0]:.2f},{a[1] + off:.2f}L{b[0]:.2f},{b[1] + off:.2f}" stroke="{C.INK}" stroke-width="1.5"/>'
    h = math.radians(N["WATER_DEG"] / 2)
    ends = [(x + s * 15 * math.sin(h), y + 15 * math.cos(h)) for s in (-1, 1)]
    for s in (-1, 1):
        o += f'<ellipse cx="0" cy="-9" rx="4.6" ry="7.4" fill="#d9c9ef" stroke="{C.PLUM}" stroke-width="0.6" stroke-dasharray="1.4 0.9" transform="translate({x},{y}) rotate({s * 36})"/>'
        for k in (-1.5, 1.5):
            a = math.radians(s * 36)
            o += f'<circle cx="{x + 11.6 * math.sin(a) + k * math.cos(a):.2f}" cy="{y - 11.6 * math.cos(a) + k * math.sin(a):.2f}" r="0.95" fill="{C.PLUM}"/>'
    for e in ends:
        o += bond((x, y), e)
    o += "".join(ball(*e, 4.2, HC, "H") for e in ends) + ball(x, y, 5.2, OC, "O")
    o += C.text(21, 5.0, "2 more pairs")
    yy = 44.5
    for s in (-1, 1):
        o += bond((21, yy), (21 + s * 14, yy), -1.2) + bond((21, yy), (21 + s * 14, yy), 1.2)
    o += ball(7, yy, 4.6, OC, "O") + ball(35, yy, 4.6, OC, "O") + ball(21, yy, 5.2, CC, "C")
    o += f'<path d="M1,37.6H41" stroke="{C.INK}" stroke-width="0.3" stroke-dasharray="1.2 1"/>'
    pic.add(o)
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-pull": adult_pull, "adult-table": adult_table, "adult-look": adult_look, "answer": answer, "science": science,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "step-9": step9, "step-10": step10,
        "guess-a": lambda: guess("a", False, False, "Guess A: two shapes of three balls each. Both are a straight row."),
        "guess-b": lambda: guess("b", True, True, "Guess B: two shapes of three balls each. Both are bent like a V."),
        "guess-c": lambda: guess("c", False, True, "Guess C: two shapes of three balls each. One is a straight row, one is bent like a V.")}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
