#!/usr/bin/env python3
"""The pictures of the card EM+1 "How Far Does the Magnet Reach?", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/EM+1/illustrations/make_figs.py [name ...]
The stand (printed on its back) is turned up; the wand is the real part of EM-1 in the place the CAD gives it. World axes here: x to the
right, y away from the reader, z up; 0 is the top of the base. A paper clip (33 mm) and its string hang on the magnet's axis.
No picture before page 6 shows the gap at which the clip falls, or what a sheet does.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import numpy as np  # noqa: E402
import shapely  # noqa: E402
import cadfig as C  # noqa: E402

VIEW = (6, 17)                            # the one viewpoint of the stand
LOW = (-24, 17)                           # the same side, seen from below
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("EM+1")
M = P.cad("experiments/EM+1/cad/em_plus_1.py")
O = json.load(open(os.path.join(ROOT, "experiments", "EM+1", "cad", "oracle.json"), encoding="utf-8"))
N = P.num("dims", lambda: dict(depth=M.DEPTH, room=M.ROOM, floor=M.FLOOR_Y, ax=M.AXIS_Z, half=M.HALF, foot=M.FOOT_W, foot_t=M.FOOT_T, base=M.BASE_T, lift=M.LIFT,
                               face=M.SCALE_FACE, mark=M.MARK_DEPTH, sl=M.SCALE_L, sr=M.SCALE_R, inside=M.INSIDE, over=M.RIDGE + M.OVER / 2, wh=M.WAND_H, wl=M.EM1.WAND_L,
                               hd=M.EM1.HEAD_D, dot=M.EM1.DOT_DEPTH, md=M.EM1.MAGNET_D, mt=M.EM1.MAGNET_T, skin=M.EM1.SKIN))
ROOM, AX, FRONT = N["room"], -N["ax"], -N["depth"]       # AX: how far the magnet's axis is behind the origin plane, as y
TABLE = -N["base"] - N["lift"]
CLIP_L, WIRE = 33.0, 1.5                  # length of the clip as in model.py; its wire is drawn a little thicker than it is
STAND = "#8cc6ea"
STEEL, STRING, TAPE, WOOD, FOIL = "#d5dbe1", "#f0a13c", "#fbf3c4", "#ead9bd", "#dfe5ea"
SHEET = {"paper": "#ffffff", "card": "#d9b27c", "foil": "#c3ccd6"}


def _clip():
    """a paper clip in the x-z plane, its top at z = 0, 8 mm wide"""
    from build123d import Plane, Polygon, extrude
    r = WIRE / 2
    arc = lambda x, z, q, a0, a1: [(x + q * math.cos(math.radians(a0 + (a1 - a0) * i / 24)), z + q * math.sin(math.radians(a0 + (a1 - a0) * i / 24))) for i in range(25)]
    R1, R2, R3 = 4 - r + 0.25, 3.15, 2.0
    pts = [(-R1, -23)] + arc(0, -r - R1, R1, 180, 0) + arc(R1 - R2, -CLIP_L + r + R2, R2, 0, -180) + arc(R1 - 2 * R2 + R3, -9.5, R3, 180, 0) + [(R1 - 2 * R2 + 2 * R3, -24)]
    g = shapely.LineString(pts).buffer(r, quad_segs=5).simplify(0.01)
    f = Plane.XZ * Polygon(*list(g.exterior.coords)[:-1], align=None)
    s = extrude(f, r, both=True)
    for q in g.interiors:
        s -= extrude(Plane.XZ * Polygon(*list(q.coords)[:-1], align=None), WIRE, both=True)
    return s


def _tape_foot():
    from build123d import Pos
    x1 = N["half"] + N["foot"]
    top = TABLE + N["foot_t"]
    return Pos((38 + x1) / 2, 0, top) * C.block(x1 - 38 + 0.5, 20, 0.5) + Pos(x1 + 0.25, 0, TABLE) * C.block(0.5, 20, N["foot_t"] + 0.5) + Pos(x1 + 9, 0, TABLE) * C.block(18, 20, 0.5)


P.add("stand", lambda: M.stand(), STAND, marks=[N["face"] - N["mark"]])
P.add("wand", lambda: M.EM1.wand(), C.CORAL, marks=[("-z", N["dot"])])
P.add("clip", _clip, STEEL, id=None, label="clip on its string")
P.add("tape_foot", _tape_foot, TAPE, id=None)
P.add("table", lambda: C.block(620, 700, 6), WOOD, id=None)
P.features("experiments/EM+1/cad/features.json")


def whole(name):
    """Known fault of cadfig: the union of coplanar triangles can lose a face. Compare every plane of the mesh with its drawn faces,
    put a lost face back, and stop if any area is still missing."""
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    nor = cr / np.maximum(2 * ar, 1e-12)[:, None]
    todo, extra = set(np.flatnonzero(ar > 1e-6)), []
    while todo:
        i = max(todo, key=lambda j: ar[j])
        n0, o = nor[i], tri[i][0]
        same = [j for j in todo if nor[j] @ n0 > 0.999999 and abs((tri[j] - o) @ n0).max() < 0.002]
        todo -= set(same)
        near = [f for f in faces if f[4] @ n0 > 0.999999 and abs((f[1] - o) @ n0) < 0.002]
        if ar[same].sum() - sum(f[0].area for f in near) < 0.5:
            continue
        u = (tri[i][1] - o) / np.linalg.norm(tri[i][1] - o)
        w = np.cross(n0, u)
        g = shapely.union_all(shapely.polygons(np.stack([(tri[same] - o) @ u, (tri[same] - o) @ w], axis=-1)))
        drawn = []
        for f in near:
            flat = lambda c: np.stack([(f[1] + np.array(c) @ np.array([f[2], f[3]]) - o) @ u, (f[1] + np.array(c) @ np.array([f[2], f[3]]) - o) @ w], axis=-1)
            drawn += [shapely.Polygon(flat(q.exterior.coords), [flat(h.coords) for h in q.interiors]) for q in getattr(f[0], "geoms", [f[0]])]
        if drawn:
            g = shapely.difference(g, shapely.union_all(drawn))
        for q in getattr(g, "geoms", [g]):
            if q.area > 0.5:
                extra.append((q, o, u, w, n0, max(f[5] for f in faces) + 1 + len(extra), "face"))
    P._mesh[name] = (V, F, faces + extra)
    gap = ar.sum() - sum(f[0].area for f in P._mesh[name][2])
    if extra:
        print(f"{name}: {len(extra)} lost face(s) put back")
    if abs(gap) > 1.0:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


for _n in ("stand", "wand", "clip"):
    whole(_n)

UP = [("x", 90)]                          # from the printed pose to the pose in use


def rig(wand=True, tape=True, table=True, gap=None):
    """the stand on the table; gap: mm from its underside to the tip of the clip (None: no clip). Returns (scene, items)"""
    sc, it = C.Scene(P), {}
    if table:
        it["table"] = sc.put("table", at=(20, -260, TABLE - 6.02))
    it["stand"] = sc.put("stand", tilt=UP)
    if tape:
        it["tape"] = sc.put("tape_foot", at=(0, FRONT / 2, 0))
        it["tape2"] = sc.put("tape_foot", at=(0, FRONT / 2, 0), rz=180)
        it["tape2"].at = np.array([0, FRONT / 2, 0], float)
    if wand:
        it["wand"] = sc.put("wand", at=(0, AX, N["floor"]))
    if gap is not None:
        it["clip"] = sc.put("clip", at=(0, AX, ROOM - gap))
    return sc, it


def yarn(pic, fr, pts, w=0.75):
    """the string through world points, drawn over the scene where no part hides it (in a round close-up: inside its circle)"""
    run, runs = [], []
    circle = getattr(fr, "clip_r", None)
    for a, b in zip(pts, pts[1:]):
        a, b = np.array(a, float), np.array(b, float)
        n = max(2, int(np.linalg.norm(b - a) / 0.4))
        for i in range(n + 1):
            q = a + (b - a) * i / n
            x = fr.w(q)
            ok = not fr.P.hides(q, 0.4) and (circle is None or math.hypot(x[0] - circle[0], x[1] - circle[1]) < circle[2] - 0.5)
            if ok:
                if not run:
                    runs.append(run)
                run.append(x)
                runs[-1] = run
            else:
                run = []
    d = "".join("M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in r) for r in runs if len(r) > 1)
    pic.add("".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v}" stroke-linejoin="round"/>' for c, v in ((C.INK, w + 0.62), (STRING, w))))


HOLE = (0, AX, TABLE + 1.6)
EDGE = (0, FRONT - 0.5, TABLE + 1.0)


def way(gap, to=(-16, -104), up=0.6):
    """the string: lower end of the clip, hole, under the base, out to the front, along the table to `to`"""
    return [(0, AX, ROOM - gap - CLIP_L + WIRE), HOLE, EDGE, (to[0], to[1], TABLE + up)]


def two_heads(x0, y0, x1, y1, w=0.6, hs=2.4):
    """a size: one line with a head at each end"""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    q = hs * 0.5
    head = lambda x, y, a, b: f"M{x:.2f},{y:.2f}L{x - a * hs - b * q:.2f},{y - b * hs + a * q:.2f}L{x - a * hs + b * q:.2f},{y - b * hs - a * q:.2f}Z"
    d = f"M{x0 + ux * hs * 0.8:.2f},{y0 + uy * hs * 0.8:.2f}L{x1 - ux * hs * 0.8:.2f},{y1 - uy * hs * 0.8:.2f}"
    h = head(x1, y1, ux, uy) + head(x0, y0, -ux, -uy)
    return (f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 0.9}" fill="none"/><path d="{h}" fill="#ffffff" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{C.INK}" stroke-width="{w}" fill="none"/><path d="{h}" fill="{C.INK}"/>')


def upright(x, y0, y1):
    return two_heads(x, y0, x, y1)


def across(x0, x1, y):
    return two_heads(x0, y, x1, y)


def smooth(pts, n=10):
    """a soft curve through world points"""
    p = [np.array(q, float) for q in pts]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [p[-2]]


def finger(x, y, d, L, s=1):
    """one straight finger from the side: its tip at (x, y), d thick, L long, off to the right (s = 1) or the left (-1)"""
    r = d / 2
    p = f'M{x + s * r:.2f},{y - r:.2f}H{x + s * L:.2f}V{y + r:.2f}H{x + s * r:.2f}A{r:.2f},{r:.2f} 0 0 {1 if s > 0 else 0} {x + s * r:.2f},{y - r:.2f}Z'
    n = f'M{x + s * 0.35 * r:.2f},{y - r * 0.25:.2f}q{s * r * 0.7:.2f},{-r * 0.55:.2f} {s * r * 1.35:.2f},{-r * 0.5:.2f}'
    return f'<path d="{p}" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.42"/><path d="{n}" fill="none" stroke="{C.INK}" stroke-width="0.3"/>'


def resting(sc, pic, fr, to, z=None):
    """the clip lies on the base; its string runs down the hole and out at the front"""
    it = [i for i in sc.items if i.name == "clip"][0]
    e = it.pt((0, 0, -CLIP_L + 1))
    slack = smooth([e, (20, e[1] + 1, 1), (22, -27, 1), (11, -19, 1.2), (0, AX, 1)])
    yarn(pic, z or fr, slack)
    if z is None and to:
        yarn(pic, fr, [HOLE, EDGE, (*to, TABLE + 0.6)])


def flag(pic, fr, at, ang):
    """the tape flag at the end of the string, flat on the table"""
    a, c, n = math.radians(ang), np.array([*at, TABLE + 0.8]), []
    for u, v in ((-2, -6), (18, -6), (18, 6), (-2, 6)):
        n.append(fr.w(c + np.array([u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a), 0])))
    pic.add('<path d="M' + "L".join(f"{u:.2f},{v:.2f}" for u, v in n) + f'Z" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.42" stroke-linejoin="round"/>')


REST = dict(at=(-23, -36, 0.8), tilt=[("x", 90), ("z", -84)])
ALL = ["stand", "wand"]
S = (88, 59)                              # a step picture, two to a row
CROP = ((19, -40, 53), 107)               # the same crop for every step
FRONT_ON = (0, 0)                         # close-ups that are read against the scale: straight from the front
PULL = (-26, -104)                       # where the hand holds the string, on the table


def near(pic, sc, z, half, centre, r, x=3.0):
    """a round close-up straight from the front, at height z on the magnet's axis"""
    return pic.zoom(None, (x, AX, z), half, centre, r, sc=sc, view=FRONT_ON, ring=False)


def pull_hand(pic, fr, to=PULL, s=1.15):
    x, y = fr.w((to[0], to[1], TABLE + 1))
    pic.add(C.hand(x + 0.6, y - 0.2, s, 197, "pinch"))
    return x, y


# ---------------------------------------------------------------- page 1
def hero():
    sc, it = rig(gap=9)
    pic = C.Picture("hero", "The blue stand is taped to a table. The red wand with the magnet lies in its drawer. Under it a paper clip floats in the air, on a string. A child's hand holds the string at the front.",
                    size=(104, 120), page=1, kind="cover", state=ALL, shows_answer=False, hides="a small gap, not the widest one; no number is named")
    fr = pic.scene(sc, VIEW, crop=((24, -40, 53), 87))
    to = (-24, -112)
    yarn(pic, fr, way(9, to), 0.95)
    pull_hand(pic, fr, to, 1.4)
    pic.pointer(fr, 80, 15, "magnet wand", it["wand"].pt((40, -8, 6)))
    pic.pointer(fr, 27, 15, "drawer", it["stand"].pt((-14, N["floor"] + 13.0, N["depth"])))
    pic.pointer(fr, 84, 54, "paper clip", it["clip"].pt((3.0, -0.75, -20)))
    pic.pointer(fr, 80, 73, "string", (0, AX, 30))
    pic.pointer(fr, 88, 89, "stand", it["stand"].pt((N["half"], 14, 34)))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("stand", tilt=UP)
    b = sc.put("wand", at=(74, -20, 84), tilt=[("x", -78)])
    pic = C.Picture("parts", "The two printed parts. The stand has a drawer on top, a scale behind the gap, a base with a hole and two flat feet. The wand has a round head, and three dots on its flat side.",
                    size=(82, 64), page=1, kind="bom", state=ALL, new=[], shows_answer=False)
    fr = pic.scene(sc, VIEW, room=(7.5, 0, 1, 0))
    pic.pointer(fr, 14, 5, "stand ×1", a.pt((-14, N["floor"] + 13.0, N["depth"])))
    pic.pointer(fr, 62, 8, "wand ×1", b.pt((2, 0, 0)))
    pic.pointer(fr, 64, 37, "three dots", b.pt((33, -2.2, 0)))
    pic.pointer(fr, 58, 47, "scale", a.pt((11, 32, N["face"])))
    pic.pointer(fr, 64, 58, "foot", a.pt((45, TABLE + N["foot_t"], 30)))
    return pic


# ---------------------------------------------------------------- page 2: the grown-up, before the day
def slide_in(pic, fr, sc, it, hand=C.CHILD, s=1.2):
    w = it["wand"]
    pic.arrow(fr, w.pt((-3, -10, N["wh"])), w.pt((-3, 42, N["wh"] + 3)), "stand.drawer (wand slides in)", tip=None)
    x, y = fr.w(w.pt((95, -4, 5)))
    pic.add(C.hand(x, y, s, 0, "pinch", cuff=hand))


def adult_fit():
    sc, it = rig(tape=False)
    it["wand"].move(dy=-46, dz=N["over"])
    pic = C.Picture("adult-fit", "The wand, three dots down and handle to the right, is lifted over the low ridge and slides into the drawer from the front. A round close-up shows the ridge in front of the wand.", size=(83, 42), page=2, kind="inset",
                    state=ALL, shows_answer=False, hides="no clip")
    fr = pic.scene(sc, (26, 17), crop=((33, -40, 92), 92))
    slide_in(pic, fr, sc, it, C.GROWN, 1.1)
    z, zi = rig(tape=False, table=False)
    zf = pic.zoom(None, (4, -40, N["floor"] + 4), 13, (61, 31), 9.8, sc=z, view=(24, 17), ring=False)
    pic.add(C.leader(31, 36.6, *zf.w((2, FRONT + 1.5, N["floor"] + 1.2))), C.boxed(31, 36.6, "low ridge"))
    return pic


def adult_string():
    sc, it = rig(wand=True, tape=False, gap=64)
    pic = C.Picture("adult-string", "The stand cut open, seen from the side. The string is tied to the lower end of the paper clip. It runs down through the hole in the base, under the base and out at the front. A flag of tape, 2 cm wide, is folded round its end.",
                    size=(83, 40), page=2, kind="inset", state=["stand"], shows_answer=False, hides="the clip hangs low, no gap is shown")
    sc.cut((0, 0, 0), (-1, 0, 0))
    it["clip"].cut = False
    fr = pic.scene(sc, (0, -90), crop=((0, -62, 16), 62))
    end = (0, -100, TABLE + 1.0)
    yarn(pic, fr, [(0, AX, ROOM - 64 - CLIP_L + 1), HOLE, EDGE, end], 0.9)
    x, y = fr.w(end)
    pic.add(f'<rect x="{x - 1:.2f}" y="{y - 3.2:.2f}" width="{20 * fr.s:.2f}" height="6.4" rx="0.6" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.42"/>')
    pic.add(C.leader(68, 18.8, x + 7, y - 1.5), C.boxed(68, 18.8, "flag of tape"))
    pic.add(C.leader(47, 26, *fr.w((0, AX, 0.4 - N["base"]))), C.boxed(47, 26, "hole in the base"))
    pic.add(C.leader(48, 4.6, *fr.w((0, AX, ROOM - 64 - 12))), C.boxed(48, 4.6, "paper clip"))
    pic.add(C.leader(46, 12.8, *fr.w((0, AX, ROOM - 64 - CLIP_L + 1))), C.boxed(46, 12.8, "double knot"))
    return pic


def strip(n, x, y, w, h):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.4" fill="{SHEET[n]}" stroke="{C.INK}" stroke-width="0.45"/>'
    if n == "foil":
        o += "".join(f'<path d="M{x + w * a:.2f},{y + h * b:.2f}l{w * 0.16:.2f},{-h * 0.12:.2f}l{w * 0.1:.2f},{h * 0.07:.2f}" fill="none" stroke="#ffffff" stroke-width="0.7"/>' for a, b in ((0.12, 0.3), (0.5, 0.22), (0.3, 0.6), (0.62, 0.72), (0.12, 0.88)))
    return o


def adult_sheets():
    pic = C.Picture("adult-sheets", "Three sheets, one of paper, one of card and one of foil, each 6 cm wide and 15 cm long.", size=(83, 33), page=2, kind="inset", state=[], shows_answer=False, hides="the sheets only")
    for i, n in enumerate(("paper", "card", "foil")):
        x = 23 + i * 19
        pic.add(strip(n, x, 7.6, 8, 20), C.text(x + 4, 31.4, n))
    pic.add(across(23, 31, 6), C.text(27, 4.4, "6 cm"))
    pic.add(upright(19, 7.6, 27.6), C.text(17, 19, "15 cm", anchor="end"))
    return pic


def adult_table():
    sc, it = rig(wand=False, tape=False)
    sc.put("clip", **REST)
    w = sc.put("wand", at=(88, -84, TABLE))
    for i, n in enumerate(("paper", "card", "foil")):
        P.add("flat_" + n, lambda: C.block(60, 150, 0.6), SHEET[n], id=None)
        sc.put("flat_" + n, at=(120 + i * 42, 30 - i * 5, TABLE + i * 0.7), rz=-8)
    pic = C.Picture("adult-table", "The table is ready: the stand with the clip on its string, the wand, and the three sheets of paper, card and foil.", size=(83, 50), page=3, kind="inset", state=ALL, shows_answer=False, hides="nothing built yet")
    fr = pic.scene(sc, (24, 17), crop=((76, -40, 42), 142))
    resting(sc, pic, fr, PULL)
    flag(pic, fr, PULL, 250)
    pic.pointer(fr, 58, 5.5, "3 sheets", (130, 40, TABLE + 0.7))
    pic.pointer(fr, 50, 27, "wand", w.pt((2, 0, N["wh"])))
    pic.pointer(fr, 27, 45.4, "string", (-14, -83, TABLE + 0.6))
    return pic


def adult_away():
    sc = C.Scene(P)
    w = sc.put("wand")
    pic = C.Picture("adult-away", "From above: the wand lies at least 10 cm away from a phone and a bank card.", size=(83, 38), page=3, kind="inset", state=["wand"], shows_answer=False, hides="only the wand")
    k = 0.25
    x1 = 26.0                             # right edge of the phone and the card
    x0 = x1 + 100 * k + 16 * k            # the wand's own zero, its head 100 mm from them
    fr = pic.scene(sc, (90, 0), region=(-x0 / k, -19 / k, (83 - x0) / k, 19 / k), box=(0, 0, 83, 38))
    a = fr.w((-16, 0, 10))
    pic.under.insert(0, f'<rect x="0" y="0" width="83" height="38" fill="{WOOD}"/>')
    pic.add(f'<rect x="{x1 - 75 * k:.2f}" y="-16" width="{75 * k:.2f}" height="36" rx="2.4" fill="#39424f" stroke="{C.INK}" stroke-width="0.5"/><rect x="{x1 - 75 * k + 1.2:.2f}" y="-16" width="{75 * k - 2.4:.2f}" height="34.4" rx="1.2" fill="#c3d2e0"/>')
    pic.add(C.text(x1 - 75 * k / 2, 11.5, "phone"))
    pic.add(f'<rect x="{x1 - 85.6 * k:.2f}" y="22.4" width="{85.6 * k:.2f}" height="{54 * k:.2f}" rx="1" fill="#8fd0ae" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(C.text(x1 - 85.6 * k / 2, 28.2, "bank"), C.text(x1 - 85.6 * k / 2, 32.8, "card"))
    pic.add(across(x1 + 0.3, a[0] - 0.3, a[1]), C.text((x1 + a[0]) / 2, a[1] - 2.4, "at least"), C.text((x1 + a[0]) / 2, a[1] + 5.4, "10 cm"))
    pic.add(C.leader(69, 8, *fr.w((60, 4, 10))), C.boxed(69, 8, "wand"))
    return pic


# ---------------------------------------------------------------- page 4: build it
def step1():
    sc, it = rig(wand=False)
    sc.put("clip", **REST)
    pic = C.Picture("step-1", "Step 1: a grown-up's hand sticks a piece of tape over the right foot of the stand. The left foot is taped already. The paper clip lies on the base; its string runs down through the hole and out at the front, with a flag of tape at its end.", size=S, page=4, kind="build", step=1,
                    state=["stand"], new=[("stand", 1), ("clip", 1)], shows_answer=False, hides="no wand, no clip yet")
    fr = pic.scene(sc, VIEW, crop=CROP)
    resting(sc, pic, fr, PULL)
    flag(pic, fr, PULL, 250)
    t = it["tape"].pt((45, 0, TABLE + N["foot_t"] + 0.5))
    x, y = fr.w(t)
    pic.arrow(fr, (x, y - 15), t, "stand.foot_right (tape)")
    pic.add(C.hand(*fr.w(it["tape"].pt((65, -4, TABLE + 1))), 1.2, 14, "flat", cuff=C.GROWN))
    t2 = it["tape2"].pt((61, 0, TABLE + 0.5))
    pic.add(C.leader(9, 44, *fr.w(t2)), C.boxed(9, 44, "tape"))
    return pic


def step2():
    sc, it = rig()
    it["wand"].move(dy=-46, dz=N["over"])
    sc.put("clip", **REST)
    pic = C.Picture("step-2", "Step 2: a child's hand slides the wand into the drawer from the front, handle to the right. The round close-up, seen from below, shows the wand in its place: one dot is visible under the handle, just beside the stand.",
                    size=S, page=4, kind="build", step=2, state=ALL, new=[("wand", 1)], shows_answer=False, hides="no clip yet")
    fr = pic.scene(sc, VIEW, crop=CROP)
    resting(sc, pic, fr, PULL)
    flag(pic, fr, PULL, 250)
    w = it["wand"]
    pic.arrow(fr, w.pt((-10, -16, N["wh"] - 3)), w.pt((-10, 42, N["wh"] + 1.5)), "stand.drawer (wand slides in)", w=1.3, hs=3.8)
    pic.add(C.hand(*fr.w(w.pt((93, -4, 5))), 1.2, 0, "pinch"))
    z, zi = rig(tape=False, table=False)
    dot = zi["wand"].pt((42, 0, 0))
    zf = pic.zoom(None, (dot[0] + 1, dot[1], dot[2] - 3), 24, (71, 34), 14.5, sc=z, view=(-52, 14), ring=False)
    pic.add(C.leader(74, 53.6, *zf.w(zi["wand"].pt((42.6, -2.0, 0)))), C.boxed(71, 53.6, "one dot"))
    return pic


def step3():
    sc, it = rig(gap=0)
    pic = C.Picture("step-3", "Step 3: a child's hand lifts the clip by its lower end up to the stand's underside, straight above the hole in the base. A round close-up shows the clip's top touching the underside.", size=S, page=4, kind="build", step=3,
                    state=ALL, new=[], no_new_parts_reason="the clip is there from step 1", shows_answer=False, hides="the clip touches: no gap yet")
    fr = pic.scene(sc, VIEW, crop=CROP)
    yarn(pic, fr, way(0, PULL))
    flag(pic, fr, PULL, 250)
    x, y = fr.w((0, AX, ROOM - CLIP_L + 2))
    pic.add(C.hand(x, y, 1.1, -42, "pinch"))
    pic.arrow(fr, (x - 8.5, y + 14), (x - 8.5, y - 6), "stand.underside (clip goes up)")
    z, zi = rig(tape=False, table=False, gap=0)
    zf = near(pic, z, ROOM - 6, 17, (73, 30), 12.5)
    pic.add(C.leader(70, 49, *zf.w((-0.5, AX, ROOM - 0.9))), C.boxed(70, 49, "it touches"))
    return pic


def guess(k):
    gap = {"a": 0, "b": 10, "c": 25}[k]
    alt = {"a": "Guess A: the clip touches the underside of the stand; there is no gap.", "b": "Guess B: one finger fits in the gap between the stand and the clip.", "c": "Guess C: two fingers fit in the gap between the stand and the clip."}[k]
    sc, it = rig(tape=False, table=False, gap=gap)
    pic = C.Picture("guess-" + k, alt, size=(57, 37), page=4, kind="guess", state=ALL, shows_answer=False, hides="three guesses, drawn alike")
    fr = pic.scene(sc, FRONT_ON, crop=((9, AX, 85), 37))
    yarn(pic, fr, [(0, AX, ROOM - gap - CLIP_L + 1), (0, AX, 40)], 0.9)
    n = {"a": 0, "b": 1, "c": 2}[k]
    for i in range(n):
        d = gap / n
        x, y = fr.w((-7, AX, ROOM - d * (i + 0.5)))
        pic.add(finger(x, y, d * fr.s - 0.3, 60 * fr.s + 10))
    return pic


# ---------------------------------------------------------------- page 5: try it
S5 = (88, 57)
CROP5 = ((16, -40, 46.5), 114)


def pulling(pic, fr, gap, s=1.15, move=True):
    yarn(pic, fr, way(gap, PULL))
    x, y = fr.w((*PULL, TABLE + 1))
    if move:
        u, v = fr.w((0, FRONT, TABLE + 1))
        pic.arrow(fr, (u - 0.5, v + 3.6), (x + 7.6, y + 2.6), "string (pull to the front)", w=1.2, hs=3.4)
    pic.add(C.hand(x + 0.6, y - 0.2, s, 192, "pinch"))
    return x, y


def step5():
    sc, it = rig(gap=8)
    pic = C.Picture("step-5", "Step 5: a child's hand pulls the string at the front, the other hand rests on the right foot of the stand. The clip has let go of the stand. The round close-up shows a small gap of air above the clip.", size=S5, page=5, kind="try", step=5,
                    state=ALL, new=[], no_new_parts_reason="nothing new: the string is pulled", shows_answer=False, hides="a small gap only")
    fr = pic.scene(sc, VIEW, crop=CROP5)
    pulling(pic, fr, 8)
    pic.add(C.hand(*fr.w((50, FRONT / 2 - 6, TABLE + 4)), 1.1, -4, "flat"))
    zf = near(pic, sc, ROOM - 9, 18, (73, 25), 12.5)
    pic.add(C.leader(71, 41, *zf.w((-7, AX, ROOM - 2.6))), C.boxed(71, 41, "gap of air"))
    return pic


def step6():
    sc, it = rig()
    it["clip"] = sc.put("clip", **REST)
    pic = C.Picture("step-6", "Step 6: the clip has fallen and lies on the base of the stand. The child's hand holds the string still. A question mark stands where the clip was.", size=S5, page=5, kind="try", step=6,
                    state=ALL, new=[], no_new_parts_reason="nothing new", shows_answer=False, hides="a question mark stands for the gap at which the clip fell")
    fr = pic.scene(sc, VIEW, crop=CROP5)
    resting(sc, pic, fr, PULL)
    x, y = fr.w((*PULL, TABLE + 1))
    pic.add(C.hand(x + 0.6, y - 0.2, 1.15, 192, "pinch"))
    qx, qy = fr.w((0, AX, 72))
    pic.arrow(fr, (qx, qy + 5), (-6, AX, 5), "stand.base (the clip fell)", dash="2 1.2")
    pic.add(C.boxed(qx + 2, qy, "?", size=9))
    pic.add(C.boxed(57, 53, "string still"))
    z = pic.zoom(None, (0, -29, 2), 27, (71, 36), 14.5, sc=sc, view=(42, 17), ring=False)
    resting(sc, pic, fr, None, z)
    return pic


EX = 12                                   # the example reading of step 7: not the reach


def step7():
    sc, it = rig(gap=EX)
    pic = C.Picture("step-7", "Step 7: one hand holds the string still. The other lifts the clip by its lower end until the string is tight. A question mark covers the scale. An eye is level with the top of the clip. The round close-up is only an example: a clip whose top is between the lines for 10 and 15 is at 12.",
                    size=S5, page=5, kind="try", step=7, state=ALL, new=[], no_new_parts_reason="nothing new", shows_answer=False, hides="a question mark covers the number; the example is a much smaller gap")
    fr = pic.scene(sc, VIEW, crop=CROP5)
    tx, ty = fr.w((0, AX, ROOM - EX))
    pulling(pic, fr, EX, move=False)
    x, y = fr.w((0, AX, ROOM - EX - CLIP_L + 3))
    pic.add(C.hand(x, y, 1.05, -42, "pinch"))
    pic.arrow(fr, (x - 8.5, y + 19), (x - 8.5, y + 3), "clip (lift until the string is tight)")
    d = f"M13.6,{ty:.2f}H{tx - 0.8:.2f}"
    pic.add(f'<path d="{d}" stroke="#ffffff" stroke-width="1.5"/><path d="{d}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.6 1"/>', C.eye(8.6, ty, 1.0))
    pic.add(C.boxed(tx + 6.6, ty + 1.5, "?", size=8))
    z, zi = rig(tape=False, table=False, gap=EX)
    zf = near(pic, z, ROOM - 12, 13, (72, 27), 14)
    a, b = zf.w((-9, AX, ROOM - EX)), zf.w((3.6, AX, ROOM - EX))
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}H{b[0]:.2f}" stroke="#ffffff" stroke-width="1.3"/><path d="M{a[0]:.2f},{a[1]:.2f}H{b[0]:.2f}" stroke="{C.CORAL}" stroke-width="0.7"/>')
    pic.add(C.boxed(70, 45.5, "example: 12"))
    return pic


P.add("strip", lambda: C.block(60, 150, 0.6), SHEET["paper"], id=None)


def step8():
    sc, it = rig(gap=15)
    b = sc.put("strip", at=(0, -40 - 75, 96))
    pic = C.Picture("step-8", "Step 8: the clip floats with its top at 15. Tape holds the string on the table. A hand slides a sheet of paper in flat from the front, close under the stand. The round close-up shows the clip's top at the short line for 15 and the sheet above it.",
                    size=S5, page=5, kind="try", step=8, state=ALL, new=[], no_new_parts_reason="home things only: sheets of paper, card and foil", shows_answer=False, hides="the sheet is on its way in: no result yet")
    fr = pic.scene(sc, VIEW, crop=CROP5)
    yarn(pic, fr, way(15, PULL))
    c = np.array([-12, -80, TABLE + 1])
    q = [fr.w(c + np.array(v, float)) for v in ((-14, -15, 0), (14, -15, 0), (14, 15, 0), (-14, 15, 0))]
    pic.add('<path d="M' + "L".join(f"{u:.2f},{v:.2f}" for u, v in q) + f'Z" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.42" stroke-linejoin="round"/>')
    pic.add(C.leader(48, 52.4, *fr.w(c)), C.boxed(48, 52.4, "tape"))
    pic.arrow(fr, b.pt((6, -50, 0.6)), b.pt((6, 45, 0.6)), "gap (the sheet slides in)", w=1.3, hs=3.8)
    pic.add(C.hand(*fr.w(b.pt((-14, -72, 0))), 1.1, 205, "flat"))
    zf = near(pic, sc, ROOM - 10, 17, (73, 29), 13)
    pic.add(C.leader(74, 46.5, *zf.w((-4.5, AX, ROOM - 15))), C.boxed(71, 46.5, "top at 15"))
    pic.add(C.leader(74, 11.5, *zf.w((9, AX, ROOM - 3.6))), C.boxed(74, 11.5, "paper"))
    return pic


# ---------------------------------------------------------------- page 6: the result
def half_view(pic, gap, box, k, centre, tag=None, sheet=None):
    """the gap straight from the front, in a panel of its own (k: half width in world mm); returns its frame"""
    sc, it = rig(tape=False, table=False, gap=gap)
    pr = C.Proj(sc, FRONT_ON)
    x, y = pr.p((centre[0], AX, centre[1]))
    h = k * box[3] / box[2]
    fr = C.Frame(pr, (x - k, y - h, x + k, y + h), box)
    pic.parts = P
    body = fr.draw(lw=0.38, crop=True)
    pic.under.append(C.clip(body, *box))
    pic.frames.append(fr)
    fr.clip_r = None
    if sheet:                             # the strip edge-on, drawn thicker than it is
        a, b = fr.w((-30, AX, ROOM - 4)), fr.w((30, AX, ROOM - 4))
        pic.add(f'<rect x="{box[0] + 1.2:.2f}" y="{a[1] - 0.95:.2f}" width="{box[2] - 2.4:.2f}" height="1.9" rx="0.5" fill="{SHEET[sheet]}" stroke="{C.INK}" stroke-width="0.42"/>')
    if gap is not None:
        z0 = max(centre[1] - h + 0.5, 0)
        yarn(pic, fr, [(0, AX, ROOM - gap - CLIP_L + 1), (0, AX, z0)], 0.8)
    return fr


def answer():
    pic = C.Picture("answer", "Left: the clip floats across a gap about as wide as two fingers; its top is between 22 and 28 mm. Right: at a gap of 15 mm the clip still floats with a sheet of paper, of card or of foil in the gap.", size=(182, 38), frame=False,
                    page=6, kind="result", state=ALL, shows_answer=True)
    fr = half_view(pic, 25, (0.4, 0.4, 70, 37.2), 44, (16, 86))
    a, b = fr.w((14, AX, ROOM - 22)), fr.w((14, AX, ROOM - 28))
    x0 = fr.w((-9.5, AX, 0))[0]
    pic.add(f'<rect x="{x0:.2f}" y="{a[1]:.2f}" width="{a[0] - x0:.2f}" height="{b[1] - a[1]:.2f}" fill="{C.SUN}" fill-opacity="0.45" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>')
    pic.add(C.leader(54, 26, a[0], (a[1] + b[1]) / 2), C.boxed(54, 23.4, "often 22"), C.boxed(54, 29, "to 28 mm"))
    for i, n in enumerate(("paper", "card", "foil")):
        q = half_view(pic, 15, (74 + i * 36.2, 0.4, 34.8, 37.2), 23, (4, 86), sheet=n)
        pic.add(C.boxed(74 + i * 36.2 + 28.4, 33, n))
    return pic


def science():
    """the arrows are to scale: 5.8 times the clip's weight at 15 mm (oracle: sheet_pull_times_weight), the same as the weight at the reach"""
    pic = C.Picture("science", "Left, a gap of 15 mm: the magnet's pull up is about 6 times as long as the weight arrow down. Right, a gap of about 25 mm: both arrows are equally long.", size=(72, 46), frame=False, page=6, kind="science", state=ALL, shows_answer=True)
    unit = 3.4
    for i, (gap, f, t) in enumerate(((15, O["sheet_pull_times_weight"][1], "15 mm"), (O["reach_middle"], 1.0, "25 mm"))):
        bx = 0.4 + i * 36.4
        fr = half_view(pic, gap, (bx, 0.4, 34.8, 45.2), 27, (8, 73))
        x, y = fr.w((22.4, AX, ROOM - 24 - 16))
        pic.add(C.arrow(x, y, x, y - unit * f, w=1.6, hs=3.4, colour=C.CORAL), C.arrow(x, y + 0.8, x, y + 0.8 + unit, w=1.6, hs=3.4, colour=C.PLUM))
        pic.add(C.label(x + 0.5, y + unit + 5.6, "weight"), C.label(x + 0.5, y - unit * f - 1.6, "pull"))
        pic.add(C.boxed(bx + 10.5, 41.6, t))
    return pic


def further():
    sc, it = rig(tape=False, table=False, gap=0)
    c2 = sc.put("clip", at=(0.6, AX, ROOM - CLIP_L + WIRE + 1.2), rz=62)
    pic = C.Picture("further", "The first clip sticks to the stand's underside. A grown-up's hand hooks a second clip onto its lower end.", size=(57, 40), page=6, kind="try", state=ALL, shows_answer=False, hides="the start only: both clips up, no gap")
    fr = pic.scene(sc, VIEW, crop=((12, -25, 70), 46))
    x, y = fr.w(c2.pt((0, 0, -CLIP_L + 5)))
    yarn(pic, fr, smooth([(-1.5, AX - 1.2, ROOM - CLIP_L + 1.6), (-9, AX - 3, 60), (-10, AX - 3, 42), (-6, AX - 2, 20), (0, AX, 5)]))
    pic.add(C.hand(x, y, 1.35, -20, "pinch", cuff=C.GROWN))
    pic.arrow(fr, (x + 8.6, y - 6), (x + 8.6, y - 17), "clip (the second one hooks on)", w=1.4)
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-string": adult_string, "adult-sheets": adult_sheets, "adult-table": adult_table, "adult-away": adult_away,
        "step-1": step1, "step-2": step2, "step-3": step3, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
        "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "answer": answer, "science": science, "further": further}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
