#!/usr/bin/env python3
"""The pictures of the card OP+4 "How Big Is the Pinhole Picture?", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/OP+4/illustrations/make_figs.py [name ...]
Set-up frame of the CAD: z up from the table, +y from the child to the arrow, x to the child's right, y = 0 the front edge of the cradle.
The camera is the real one of station 13; its parts are drawn in their own frame (z from the hole to the eye) and posed here.
Before page 6 no picture shows the arrow's picture inside the camera, its length or its count.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (24, 52)                           # the set-up on the table: from behind the child's right shoulder
UP = (24, 32)                             # the camera standing on lid 1, steps 1 to 3
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("OP+4")
M = P.cad("experiments/OP+4/cad/op_plus_4.py")
N = P.num("dims", lambda: dict(hy=M.HOLE_Y, ah=M.AXIS_H, face=M.CAM.LID_FACE_T, screen=M.CAM.S_SCREEN(), paper=M.CAM.PAPER_T, tl=M.CAM.TUBE_L, to=M.CAM.TUBE_OUT,
                               vz=M.CAM.S_SCREEN() + M.CAM.PAPER_T + M.CAM.stop_depth() - M.CAM.SLEEVE_L + M.plate_shift(), vt=M.CAM.VIEW_TOTAL, view=M.CAM.VIEW_IN,
                               bar=M.BAR_W, pitch=M.PITCH, bars=M.BARS, tie=M.TIE_Y, crl=M.CR_L, wing=M.CR_IN / 2 + M.CR_WALL + M.CR_WING / 2, crl1=M.CR_L1,
                               arrow=M.ARROW_L, hl=M.HEAD_L, hh=M.HEAD_H, sh=M.SHAFT_H, am=M.arrow_middle(), rim=-M.camera_in_use()["viewer"].bounding_box().min.Y,
                               sw=M.SHIELD_W, shh=M.SHIELD_H, cw=M.SHIELD_CUT_W, ch=M.SHIELD_CUT_H, foot=M.FOOT, std=M.ST_D, stt=M.ST_T, lean=M.lean(9.0)))
TABLE, CARD, TAPE, WHITE, PHONE = "#e8d5b5", "#c9985a", "#f6efd6", "#ffffff", "#2a3040"
DARK, LAMP_OFF, TABLE_OFF = "#59626f", "#7d8898", "#a3937c"
CAMERA = ["lid_1", "tube", "viewer", "stripe_plate"]

P.add("arrow_plate", lambda: M.plate_in_use(), DARK, label="arrow plate")
P.add("arrow_flat", lambda: M.arrow_plate(), DARK, id="arrow_plate", label="arrow plate")
P.add("phone_stand", lambda: M.phone_stand(), C.PLUM, label="phone stand")
P.add("cradle", lambda: M.cradle(), C.SKY)
P.add("stripe_plate", lambda: M.stripe_plate(), DARK, label="stripe plate")
P.add("tube", lambda: M.CAM.tube(), "#d5dbe1")
P.add("viewer", lambda: M.CAM.viewer(), C.LEAF)
P.add("lid_1", lambda: M.CAM.lid(1), C.SUN, label="lid 1")


def _phone():
    from build123d import RectangleRounded, extrude, Pos
    b = Pos(0, -M.PLATE_H / 2 + 36, 0) * extrude(RectangleRounded(150, 72, 8), amount=8.6)
    return M.on_stand(b, 9.0, 0.4, 9 * math.tan(math.radians(M.lean(9.0))))


def _screen():
    from build123d import RectangleRounded, extrude, Pos
    b = Pos(0, -M.PLATE_H / 2 + 36, 0) * extrude(RectangleRounded(145, 67, 6), amount=0.3)
    return M.on_stand(b, 9.0, 0.05, 9 * math.tan(math.radians(M.lean(9.0))))


def _leg_tape():
    """tape from the cradle's wing up the back of the shield's leg"""
    from build123d import Align, Box, Pos
    a = (Align.CENTER, Align.MAX, Align.MIN)
    return Box(12, 15, 0.4, align=a) + Pos(0, 0, 0) * Box(12, 0.4, 15, align=a)


P.add("phone", lambda: _phone(), PHONE, id=None)
P.add("screen", lambda: _screen(), WHITE, id=None)
P.add("shield", lambda: M.shield(), CARD, id=None)
P.add("paper", lambda: C.block(80, 80, 0.3), WHITE, id=None, label="paper square")
P.add("table", lambda: C.block(900, 1400, 24), TABLE, id=None)
P.add("tape", lambda: C.block(19, 750, 0.15), TAPE, id=None)
P.add("mark", lambda: C.block(19, 2.2, 0.1), C.INK, id=None)
P.add("bit", lambda: C.block(19, 34, 0.3), TAPE, id=None)
P.add("leg_tape", lambda: _leg_tape(), TAPE, id=None)
P.add("fold", lambda: C.block(50.5, 50.5, 5), WHITE, id=None)            # the paper's edge, folded down over the tube, below the viewer


def whole(name):
    """The union of coplanar triangles in cadfig can come back empty for a face with many corners (GEOS), and the face is then not
    drawn: it happened to the top of the phone stand's base. Compare every plane of the mesh with its faces, put a lost face back, and stop if any area is still missing."""
    import numpy as np
    import shapely
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    nor = cr / np.maximum(2 * ar, 1e-12)[:, None]
    todo = set(np.flatnonzero(ar > 1e-6))
    extra = []
    while todo:
        i = max(todo, key=lambda j: ar[j])
        N0, O = nor[i], tri[i][0]
        same = [j for j in todo if nor[j] @ N0 > 0.999999 and abs((tri[j] - O) @ N0).max() < 0.002]
        todo -= set(same)
        there = sum(f[0].area for f in faces if f[4] @ N0 > 0.999999 and abs((f[1] - O) @ N0) < 0.002)
        if ar[same].sum() - there < 0.5:
            continue
        U = (tri[i][1] - O) / np.linalg.norm(tri[i][1] - O)
        W = np.cross(N0, U)
        g = shapely.union_all(shapely.polygons(np.stack([(tri[same] - O) @ U, (tri[same] - O) @ W], axis=-1)))
        drawn = [shapely.Polygon(np.stack([(f[1] + np.array(r.coords) @ np.array([f[2], f[3]]) - O) @ U, (f[1] + np.array(r.coords) @ np.array([f[2], f[3]]) - O) @ W], axis=-1))
                 for f in faces if f[4] @ N0 > 0.999999 and abs((f[1] - O) @ N0) < 0.002 for q in getattr(f[0], "geoms", [f[0]]) for r in [q.exterior]]
        if drawn:
            g = shapely.difference(g, shapely.union_all(drawn))
        for q in getattr(g, "geoms", [g]):
            if q.area > 0.5:
                extra.append((q, O, U, W, N0, max(f[5] for f in faces) + 1 + len(extra), "face"))
    P._mesh[name] = (V, F, faces + extra)
    gap = ar.sum() - sum(f[0].area for f in P._mesh[name][2])
    if abs(gap) > 0.5:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


for _n in ("arrow_plate", "arrow_flat", "phone_stand", "cradle", "stripe_plate", "tube", "viewer", "lid_1"):
    whole(_n)


def camera(sc, lift=0.0, viewer=True, y=0.0):
    """the camera lying level, the hole at the height of the arrow; lift: that far above the cradle"""
    k = dict(tilt=[("x", 90)])
    at = lambda z: (0, N["hy"] - z + y, N["ah"] + lift)
    out = [sc.put("lid_1", at=at(0), **k), sc.put("tube", at=at(N["face"]), **k), sc.put("stripe_plate", at=at(N["screen"] + 0.3), **k)]
    p = sc.put("paper", at=at(N["screen"]), **k)
    P.add("paper_in", lambda: C.block(49, 49, 0.2), WHITE, id=None)
    p.name = "paper_in"
    if viewer:
        sc.put("fold", at=at(N["screen"] - 15), **k)
        out.append(sc.put("viewer", at=at(N["vz"]), **k))
    return out


def table(sc, off=False, bare=False):
    sc.put("table", at=(0, 700 - N["crl"], -24.4), colour=TABLE_OFF if off else TABLE)
    if not bare:
        sc.put("tape", at=(0, 375 - N["crl"], -0.35))
        for d in (200, 400, 600):
            sc.put("mark", at=(0, d, -0.2))


def cradle(sc):
    c = sc.put("cradle")
    for s in (1, -1):
        sc.put("bit", at=(s * (N["wing"] + 8), -31, 2.1), rz=90)
    return c


def stand(sc, d, x=0, up=0.0, **k):
    s = sc.put("phone_stand", at=(x, d, 0))
    ph = [sc.put(n, at=(x, d, up), **k) for n in ("phone", "screen", "arrow_plate")]
    return [s] + ph


def shield(sc, lift=0.0, tapes=True):
    s = sc.put("shield", at=(0, 0, lift))
    if tapes:
        for i in (1, -1):
            sc.put("leg_tape", at=(i * N["wing"], -0.1, 2.1))
    return s


def arrow_pt(d, u, v=0.0):
    """a point of the arrow's opening, seen by the hole: u mm along it, v mm up"""
    y, h = N["am"]
    a = math.radians(N["lean"])
    return (u, d + y + v * math.sin(a) - 1.2, h + v * math.cos(a))


def dark(pic, col=LAMP_OFF):
    pic.under.insert(0, f'<rect x="0" y="0" width="{pic.w}" height="{pic.h}" fill="{col}"/>')


def go(pic, fr, a, b, target, **k):
    k = {"w": 1.4, "hs": 4.2, **k}
    pic.arrow(fr, fr.w(a), fr.w(b), target, **k)


ALL = CAMERA + ["cradle", "phone_stand", "arrow_plate"]


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    table(sc); cradle(sc); camera(sc); shield(sc); stand(sc, 200)
    pic = C.Picture("hero", "The whole set-up on a table. At the table edge the camera lies in its cradle. A card shield stands across it. In front, on a line of tape, a phone with a white screen stands in the phone stand. "
                    "The dark arrow plate in front of it lets only a white arrow show.", size=(182, 66), page=1, kind="cover", state=ALL, omitted=["stripe_plate", "lid_1"], shows_answer=False, hides="the picture inside the camera cannot be seen")
    fr = pic.scene(sc, VIEW, crop=((0, 62, 47), 272))
    pic.pointer(fr, 24, 12, "card shield", (-78, 0, 120))
    pic.pointer(fr, 15, 44, "camera", (24, -108, 48))
    pic.pointer(fr, 98, 59, "cradle", (27.4, -14, 18))
    pic.pointer(fr, 160, 58, "phone stand", (56, 192, 2.4))
    pic.pointer(fr, 112, 6, "phone, screen white", arrow_pt(200, -25))
    pic.pointer(fr, 160, 20, "arrow plate", arrow_pt(200, 70, 20))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("arrow_flat", at=(0, 52, 0))
    s = sc.put("phone_stand", at=(-14, -66, 0))
    c = sc.put("cradle", at=(136, 34, 0))
    g = sc.put("stripe_plate", at=(212, 60, 0))
    pic = C.Picture("parts", "The four printed parts: the arrow plate with an arrow cut through it, the phone stand, the cradle and the stripe plate.", size=(101, 51), page=1, kind="bom",
                    state=["arrow_plate", "phone_stand", "cradle", "stripe_plate"], shows_answer=False)
    fr = pic.scene(sc, (46, 0), room=(7.5, 0, 7.5, 0))
    pic.pointer(fr, 26, 5.6, "arrow plate ×1", a.pt((-60, 30, 1.2)))
    pic.pointer(fr, 83, 5.6, "stripe plate ×1", g.pt((0, 24, 1.2)))
    pic.pointer(fr, 24, 46, "phone stand ×1", s.pt((-20, 12, 2.4)))
    pic.pointer(fr, 74, 46, "cradle ×1", c.pt((10, -94.5, 10)))
    return pic


def camera_parts():
    sc = C.Scene(P)
    sc.put("lid_1", at=(-78, 0, 26.5), rz=180, tilt=[("x", -90)])
    t = sc.put("tube", at=(0, 0, 0))
    v = sc.put("viewer", at=(80, 0, 0))
    pic = C.Picture("camera-parts", "The three parts of the camera from station 13: lid 1 with the small hole and the number 1, the tube and the viewer.", size=(77, 51), page=1, kind="bom",
                    state=["lid_1", "tube", "viewer"], shows_answer=False)
    fr = pic.scene(sc, (28, 0), room=(7, 0, 8, 0))
    pic.add(C.text(38.5, 7, "from station 13", weight=800))
    for s, x in (("lid 1", -78), ("tube", 0), ("viewer", 80)):
        pic.add(C.text(fr.w((x, 0, 0))[0], 47, s, weight=800))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_cut():
    pic = C.Picture("adult-cut", "The shield: a piece of card 20 cm wide and 15 cm high. In the middle of the lower long edge is a slot, 5.2 cm wide and 6.6 cm high.", size=(82, 41), page=2, kind="inset", state=[], shows_answer=False)
    k = 0.205
    w, h, a, b = N["sw"] * k, N["shh"] * k, N["cw"] * k, N["ch"] * k
    x, y = 11, 3
    m = x + w / 2
    pic.add(f'<path d="M{x},{y}H{x + w}V{y + h}H{m + a / 2:.2f}V{y + h - b:.2f}H{m - a / 2:.2f}V{y + h}H{x}Z" fill="{CARD}" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>')
    pic.add(C.dim(x + w + 10, y, x + w + 10, y + h, "15 cm"))
    pic.add(C.dim(x, y + h + 4.2, x + w, y + h + 4.2, "20 cm"))
    pic.add(C.leader(m, y + 12, m, y + h - b + 3), C.label(m, y + 5.6, "slot 5.2 cm wide,"), C.label(m, y + 10.6, "6.6 cm high"))
    return pic


def adult_table():
    """from above, true to scale"""
    sc = C.Scene(P)
    table(sc); c = cradle(sc)
    pic = C.Picture("adult-table", "The table from above. A line of tape starts at the table edge. The cradle stands on it, its back edge level with the table edge, a bit of tape on each side wing. From the cradle's front edge three marks lie at 20, 40 and 60 cm.",
                    size=(82, 45), page=2, kind="inset", state=["cradle"], shows_answer=False)
    k = 0.096
    fr = pic.scene(sc, (90, 90), region=(-130, -215, -130 + 82 / k, -215 + 45 / k), box=(0, 0, 82, 45))
    y0 = fr.w((0, 0, 0))[1]
    zero = fr.w((0, 0, 0))[0]
    for i, d in enumerate((200, 400, 600)):
        x = fr.w((0, d, 0))[0]
        yy = y0 + 5.4 + 5.2 * i
        pic.add(f'<path d="M{x:.2f},{y0 + 1.5:.2f}V{yy + 1:.2f}" stroke="{C.INK}" stroke-width="0.3"/>', C.dim(zero, yy, x, yy, f"{d // 10} cm"))
    pic.add(f'<path d="M{zero:.2f},{y0 + 4:.2f}V{y0 + 17:.2f}" stroke="{C.INK}" stroke-width="0.3"/>')
    pic.pointer(fr, 60, 6, "line of tape, 75 cm", (0, 500, 0))
    pic.pointer(fr, 30, 14, "cradle", (-39, -7, 2))
    pic.pointer(fr, 14, 6, "table edge", (-90, -100, 0))
    return pic


def adult_phone():
    sc = C.Scene(P)
    table(sc, bare=True)
    stand(sc, 0)
    pic = C.Picture("adult-phone", "Left: the phone lies on its long side in the phone stand, its screen white, the arrow plate in front of it. Right, from the side: plate and phone lean back against the two posts.", size=(82, 37), page=3, kind="inset",
                    state=["phone_stand", "arrow_plate"], shows_answer=False)
    fr = pic.scene(sc, (20, 24), region=(-98, -44, 98, 110.3), box=(0, 0, 47, 37))
    pic.add(f'<path d="M47.5,0V37" stroke="{C.INK}" stroke-width="1.3"/>')
    f2 = pic.scene(sc, (0, 90), region=(-40, -24.4, 82, 108.4), box=(47.7, 0, 34, 37))
    pic.pointer(fr, 16, 5, "arrow plate", arrow_pt(0, -66, -8))
    pic.pointer(fr, 26, 32.4, "phone stand", (22, 1, 2.4))
    pic.pointer(f2, 68, 6, "phone", (75, 24, 62))
    pic.pointer(f2, 72, 32.4, "post", (30, 33, 14))
    return pic


def side(name, size, page, kind, alt, span, lw=0.38, **k):
    sc = C.Scene(P)
    table(sc, off=True); cradle(sc); camera(sc); shield(sc); stand(sc, 200)
    pic = C.Picture(name, alt, size=size, page=page, kind=kind, state=ALL, omitted=["stripe_plate"], shows_answer=False, hides="the picture inside the camera cannot be seen", **k)
    s = (span[1] - span[0]) / size[0]
    fr = pic.scene(sc, (0, 90), region=(span[0], -40, span[1], -40 + s * size[1]), box=(0, 0, *size), lw=lw)
    dark(pic)
    ex, ey = fr.w((0, N["hy"] - N["screen"] - 300, N["ah"]))
    rx, _ = fr.w((0, -N["rim"], N["ah"]))
    pic.add(f'<path d="M{ex + 5.4:.2f},{ey:.2f}H{rx - 0.6:.2f}" stroke="#ffffff" stroke-width="0.8" stroke-dasharray="1.8 1.2"/>', C.eye(ex, ey, 1.15))
    pic.add(C.dim(ex, ey - 8, rx, ey - 8, "20 cm"))
    sx, top = fr.w((0, 0.25, 150))                             # the card, drawn thicker than it is: 0.9 mm
    pic.add(f'<rect x="{sx - 0.45:.2f}" y="{top:.2f}" width="0.9" height="{fr.w((0, 0, 0.5))[1] - top:.2f}" fill="{CARD}" stroke="{C.INK}" stroke-width="0.3"/>')
    pic.pointer(None, sx, 5, "shield", (sx, top + 6))
    pic.pointer(fr, size[0] - 12, 12, "arrow", (84, 214, 70))
    return pic


# ---------------------------------------------------------------- page 4: build it
S2 = (88, 39)


def up_scene():
    sc = C.Scene(P)
    sc.put("table", at=(0, 300, -24.1))
    sc.put("lid_1"); sc.put("tube", at=(0, 0, N["face"]))
    return sc


Z0 = 65.0                                 # the tube's top end, the paper lies here


def step1():
    sc = up_scene()
    p = sc.put("paper", at=(0, 0, Z0 + 28))
    v = sc.put("viewer", at=(112, 48, 0))
    pic = C.Picture("step-1", "Step 1: the tube stands on lid 1. The viewer stands beside it. The white paper square goes down onto the open end of the tube.", size=S2, page=4, kind="build", step=1,
                    state=["lid_1", "tube", "viewer"], new=[("lid_1", 1), ("tube", 1), ("viewer", 1)], shows_answer=False, chips_at="left")
    fr = pic.scene(sc, UP, crop=((46, 0, 75), 200))
    go(pic, fr, (-70, 0, Z0 + 18), (-70, 0, Z0 - 42), "tube, open end")
    pic.pointer(fr, 12, 33.6, "lid 1", (-20, -27, 5))
    pic.pointer(fr, 72, 12.5, "paper square", p.pt((36, -20, 0.3)))
    return pic


def step2():
    sc = up_scene()
    p = sc.put("paper", at=(0, 0, Z0))
    g = sc.put("stripe_plate", at=(0, 0, Z0 + 32))
    pic = C.Picture("step-2", "Step 2: the paper square lies on the tube. The stripe plate goes down onto the middle of the paper. A round close-up from above shows the plate lying on the paper.", size=S2, page=4, kind="build", step=2,
                    state=["lid_1", "tube", "stripe_plate"], new=[("stripe_plate", 1)], shows_answer=False)
    fr = pic.scene(sc, UP, crop=((46, 0, 78), 190))
    go(pic, fr, (-72, 0, Z0 + 18), (-72, 0, Z0 - 38), "paper on the tube")
    z = C.Scene(P)
    z.put("table", at=(0, 300, -24.1)); z.put("lid_1"); z.put("tube", at=(0, 0, 1.2)); z.put("paper", at=(0, 0, Z0)); z.put("stripe_plate", at=(0, 0, Z0 + 0.3))
    pic.zoom(None, (0, 0, Z0), 46, (68, 19.5), 17, sc=z, view=(90, 0), ring=False)
    return pic


def step3():
    sc = up_scene()
    p = sc.put("paper", at=(0, 0, Z0))
    sc.put("stripe_plate", at=(0, 0, Z0 + 0.3))
    v = sc.put("viewer", at=(0, 0, N["vz"] + 34))
    pic = C.Picture("step-3", "Step 3: the viewer goes down over the stripe plate, the paper and the end of the tube.", size=S2, page=4, kind="build", step=3,
                    state=["lid_1", "tube", "stripe_plate", "viewer"], new=[], no_new_parts_reason="the viewer goes back on", shows_answer=False)
    fr = pic.scene(sc, UP, crop=((44, 0, 100), 232))
    x, y = fr.w((0, 0, N["vz"] + 34 + 55))
    pic.add(C.hand(fr.w((26, 0, 0))[0], y, 1.0, 12, "flat"))
    go(pic, fr, (-58, 0, 160), (-58, 0, 92), "viewer, down over the tube")
    z = C.Scene(P)
    z.put("lid_1"); z.put("tube", at=(0, 0, 1.2)); z.put("viewer", at=(0, 0, N["vz"]))
    z.put("fold", at=(0, 0, N["screen"] - 15))
    pic.scene(z, UP, region=(-46, -14, 46, 150), box=(60, 1.5, 26, 36.5))
    pic.add(C.tick(82, 9, 6))
    return pic


def step4():
    sc = C.Scene(P)
    table(sc); cradle(sc); camera(sc, lift=52)
    pic = C.Picture("step-4", "Step 4: the camera goes down into the cradle, lid 1 towards the marks on the tape. The round close-up looks into the viewer: the long bars stand upright.", size=S2, page=4, kind="build", step=4,
                    state=["cradle"] + CAMERA, new=[("cradle", 1)], drawn=["cradle"] + CAMERA, shows_answer=False)
    fr = pic.scene(sc, VIEW, crop=((58, -36, 60), 172))
    pic.arrow(fr, (5, 11.5), (5, 27), "cradle, straight down", w=1.4, hs=4.2)
    z = C.Scene(P)
    camera(z)
    pic.zoom(None, (0, -60, N["ah"]), 27.5, (73, 16), 13.4, sc=z, view=(0, 0), ring=False)
    pic.add(C.label(72, 34.6, "bars upright"))
    pic.pointer(fr, 53.6, 21, "lid 1", (26.4, 4, 84))
    return pic


def step5():
    sc = C.Scene(P)
    table(sc); cradle(sc); camera(sc); s = shield(sc, lift=66, tapes=False)
    pic = C.Picture("step-5", "Step 5: the card shield goes down over the tube, between lid 1 and the cradle. The round close-up shows one leg of the shield taped to the cradle's wing.", size=S2, page=4, kind="build", step=5,
                    state=["cradle"] + CAMERA, omitted=["stripe_plate"], new=[], no_new_parts_reason="the card shield is made at home", shows_answer=False)
    fr = pic.scene(sc, VIEW, crop=((52, -20, 108), 214))
    go(pic, fr, (-116, 0, 136), (-116, 0, 62), "shield, straight down")
    z = C.Scene(P)
    table(z); cradle(z); camera(z); shield(z)
    pic.zoom(None, (44, -10, 14), 30, (70, 23.6), 13.8, sc=z, view=VIEW, ring=False)
    pic.add(C.label(69, 6.5, "tape both legs"))
    return pic


def step6():
    sc = C.Scene(P)
    table(sc); cradle(sc); camera(sc); shield(sc); stand(sc, 200)
    pic = C.Picture("step-6", "Step 6: the phone and the arrow plate stand in the phone stand. The front edge of the stand lies on the 20 cm mark, its notch in the middle of the tape. The phone stands behind the arrow plate; its white screen shows through the arrow.", size=S2, page=4, kind="build", step=6,
                    state=ALL, omitted=["stripe_plate", "lid_1"], new=[("phone_stand", 1), ("arrow_plate", 1)], shows_answer=False, hides="the picture inside the camera cannot be seen")
    fr = pic.scene(sc, VIEW, crop=((52, 140, 62), 225))
    z = C.Scene(P)
    table(z); stand(z, 200)
    zf = pic.zoom(fr, (0, 200, 0), 17, (72.5, 25.8), 12, sc=z, view=(62, 0))
    pic.arrow(fr, (33, 9.6), (33, 18), "phone stand, on the mark", w=1.4, hs=4.2)
    pic.pointer(fr, 17.5, 34.6, "phone behind", arrow_pt(200, -30))
    pic.pointer(None, 46.8, 34.6, "20 cm mark", zf.w((-8.5, 199.2, 0)))
    return pic


# ---------------------------------------------------------------- page 5: try it
def step7():
    pic = side("step-7", (88, 38), 5, "try", "Step 7, from the side, in the dark: the child's eye is level with the camera and about 20 cm behind it. The shield stands between the eye and the bright arrow.", span=(-430, 285), step=7,
               new=[], no_new_parts_reason="only looking")
    return pic


def paper_view(x, y, k, length=None, dirn=-1, lit="#fff6cf", ground="#8f99a8", bars=C.INK, clip_h=None):
    """what the eye sees: the paper behind the stripe plate, k picture mm per mm; length: the arrow's picture in mm, to scale"""
    v = N["view"]
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{v * k:.2f}" height="{v * k:.2f}" fill="{ground}"/>'
    cx, cy = x + v * k / 2, y + v * k / 2
    if length:
        s = length / N["arrow"] * k
        a, h, t, hl = N["arrow"] / 2 * s, N["hh"] / 2 * s, N["sh"] / 2 * s, N["hl"] * s
        q = [(-a, -t), (a - hl, -t), (a - hl, -h), (a, 0), (a - hl, h), (a - hl, t), (-a, t)]
        d = "M" + "L".join(f"{cx + dirn * u:.2f},{cy + w:.2f}" for u, w in q) + "Z"
        o += f'<path d="{d}" fill="{lit}" stroke="{lit}" stroke-width="{0.5 * k:.2f}" stroke-opacity="0.45"/>'
    for i in range(-(N["bars"] // 2), N["bars"] // 2 + 1):
        o += f'<rect x="{cx + (i * N["pitch"] - N["bar"] / 2) * k:.2f}" y="{y:.2f}" width="{N["bar"] * k:.2f}" height="{v * k:.2f}" fill="{bars}"/>'
    for s in (1, -1):
        o += f'<rect x="{x:.2f}" y="{cy + (s * N["tie"] - N["bar"] / 2) * k:.2f}" width="{v * k:.2f}" height="{N["bar"] * k:.2f}" fill="{bars}"/>'
    return o + f'<rect x="{x:.2f}" y="{y:.2f}" width="{v * k:.2f}" height="{v * k:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.9"/>'


def step8():
    pic = C.Picture("step-8", "Step 8, how to count: light stripes lie between dark bars. At each end of the picture a stripe is only partly lit. The two part stripes together make one. A question mark covers the rest.", size=(88, 38), page=5, kind="try", step=8,
                    state=["stripe_plate"], drawn=["stripe_plate"], new=[], no_new_parts_reason="only counting", shows_answer=False, hides="a question mark covers all but the two ends; no count is shown")
    k, x0, y0, h = 2.0, 5, 10.2, 17.6
    n = 8
    g = N["pitch"] * k
    o = f'<rect x="{x0}" y="{y0}" width="{n * g}" height="{h}" fill="#8f99a8"/>'
    lit = "#fff6cf"
    o += f'<rect x="{x0 + 0.55 * g:.2f}" y="{y0 + 5}" width="{6.9 * g:.2f}" height="{h - 10}" fill="{lit}"/>'
    for i in range(n + 1):
        o += f'<rect x="{x0 + i * g - N["bar"] * k / 2:.2f}" y="{y0 - 1}" width="{N["bar"] * k:.2f}" height="{h + 2}" fill="{C.INK}"/>'
    a, b = x0 + g * 2 + 1.2, x0 + g * 6 - 1.2
    o += f'<rect x="{a:.2f}" y="{y0 - 2.2}" width="{b - a:.2f}" height="{h + 4.4}" rx="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>' + C.text((a + b) / 2, y0 + h / 2 + 4, "?", 11, weight=900)
    pic.add(o)
    pic.pointer(None, 15, 5.2, "light stripe", (x0 + 1.5 * g, y0 + 7))
    pic.pointer(None, 71, 5.2, "dark bar", (x0 + 7 * g, y0 + 1.6))
    m = x0 + 4 * g
    pic.add(C.leader(m - 18, 33.2, x0 + 0.75 * g, y0 + 9.5), C.leader(m + 18, 33.2, x0 + 7.25 * g, y0 + 9.5))
    pic.add(C.boxed(m, 33.2, "part + part = 1 stripe"))
    return pic


def guess(letter):
    f, w = {"a": (1.0, "just as long"), "b": (0.77, "a little shorter"), "c": (0.5, "only half as long")}[letter]
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: a bar for the length of the picture at 20 cm. Below it, for 40 cm, a dashed bar with a question mark that is {w}.", size=(57.3, 25), page=5, kind="guess", state=[], shows_answer=False,
                    hides="a guess drawn as a plain bar with a question mark, the same way in all three")
    L, x = 32.0, 21
    pic.add(f'<rect x="{x}" y="4" width="{L}" height="6.6" rx="1" fill="#fff0ad" stroke="{C.INK}" stroke-width="0.6"/>', C.text(3, 8.7, "20 cm", anchor="start"))
    pic.add(f'<rect x="{x}" y="14.4" width="{L * f:.2f}" height="6.6" rx="1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.1"/>', C.text(3, 19.1, "40 cm", anchor="start"), C.text(x + L * f / 2, 19.6, "?", 5, weight=900))
    pic.add(f'<path d="M{x + L},2V23" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.2 1"/>')
    return pic


def step9():
    sc = C.Scene(P)
    table(sc, off=True); cradle(sc); camera(sc); shield(sc); s = stand(sc, 400)
    pic = C.Picture("step-9", "Step 9, in the dark: the grown-up's hand holds the base of the phone stand and slides it away from the camera, from the 20 cm mark to the 40 cm mark. The 60 cm mark comes next. The round close-up shows the hand on the base, not on the phone.", size=(104, 58), page=5, kind="try", step=9,
                    state=ALL, omitted=["stripe_plate", "lid_1"], new=[], no_new_parts_reason="the stand moves", shows_answer=False, hides="the picture inside the camera cannot be seen")
    fr = pic.scene(sc, VIEW, crop=((10, 262, 34), 330))
    dark(pic)
    go(pic, fr, (-104, 200, 0), (-104, 375, 0), "phone stand, front edge, on the 40 cm mark", tip=fr.w((-104, 395, 0)))
    pic.pointer(fr, 37, 52, "20 cm", (0, 200, 0)); pic.pointer(fr, 90, 9, "60 cm", (5, 600, 0)); pic.pointer(fr, 60, 52, "40 cm", (0, 399, 0))
    z = C.Scene(P)
    table(z, off=True); stand(z, 400)
    zf = pic.zoom(fr, (62, 440, 6), 28, (88.5, 43), 13, sc=z, view=VIEW)
    x, y = zf.w((57, 452, 3))
    pic.add(C.hand(x, y, 0.8, -28, "flat", cuff=C.GROWN))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sizes = P.num("pics", lambda: {d: M.MODEL.ideal(M.MODEL.nominal(), float(d)) * M.PITCH for d in (200, 400, 600)})
    pic = C.Picture("answer", "What the eye sees in the camera, to scale. Arrow at 20 cm: the picture is about 6 light stripes long. At 40 cm: about 3. At 60 cm: about 2. The picture points the other way from the arrow.", size=(106, 38), page=6, kind="science",
                    state=["stripe_plate"], drawn=["stripe_plate"], shows_answer=True)
    k = 0.56
    for i, (d, n) in enumerate(((200, 6), (400, 3), (600, 2))):
        x = 4.9 + 35.2 * i
        pic.add(paper_view(x, 6.6, k, sizes[d]), C.text(x + 12.9, 5.1, f"at {d // 10} cm", weight=800), C.text(x + 12.9, 36.4, f"about {n} stripes", weight=800))
    return pic


def science():
    """from above, true to scale: both ends of the arrow, the hole, the paper"""
    pic = C.Picture("science", "From above, to scale. Two straight lines of light come from the two ends of the arrow, cross at the hole and land on the paper. The arrow at 20 cm: a long picture. The arrow at 40 cm: the lines come in closer together, and the picture is half as long.",
                    size=(90, 39), page=6, kind="science", state=[], shows_answer=True)
    k, xh, s = 0.155, 20, N["screen"]

    def panel(cy, d, name):
        a, p = N["arrow"] / 2 * k, N["arrow"] / 2 * k * s / d
        xa, xp = xh + d * k, xh - s * k
        for sg, col, dash in ((-1, C.CORAL, ""), (1, C.SKY, ' stroke-dasharray="2.4 1.1"')):
            pic.add(f'<path d="M{xa:.2f},{cy + sg * a:.2f}L{xp:.2f},{cy - sg * p:.2f}" stroke="{col}" stroke-width="0.8" fill="none"{dash}/>')
        pic.add(f'<path d="M{xh},{cy - 7}V{cy - 0.55}M{xh},{cy + 0.55}V{cy + 7}" stroke="{C.INK}" stroke-width="1"/>')
        pic.add(f'<path d="M{xp:.2f},{cy - 5}V{cy + 5}" stroke="{C.INK}" stroke-width="0.5"/>')
        def ar(x, half, up, w):          # an arrow standing across the light: its tip up or down in the drawing
            sg = -1 if up else 1
            pic.add(C.arrow(x, cy - sg * half, x, cy + sg * half, w=w, hs=min(3.4, half * 0.9), colour=C.INK))
        ar(xa, a, True, 1.5)
        ar(xp - 1.6, p, False, 0.9)
        pic.add(C.text(xa - 3.5, cy + 1.4, name, anchor="end", weight=800))
    panel(12.6, 200, "at 20 cm")
    panel(29.4, 400, "at 40 cm")
    pic.add(C.text(xh + 1, 4.6, "hole"), C.text(7.4, 6.6, "paper"), C.text(1.6, 21, "picture", anchor="start"), C.text(1.6, 37.6, "picture", anchor="start"), C.text(xh + 200 * k + 8, 13.5, "arrow"))
    return pic


FIGS = {"hero": hero, "parts": parts, "camera-parts": camera_parts, "adult-cut": adult_cut, "adult-table": adult_table, "adult-phone": adult_phone,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-9": step9, "answer": answer, "science": science}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
