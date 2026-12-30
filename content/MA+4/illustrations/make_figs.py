#!/usr/bin/env python3
"""The pictures of the card MA+4 "The Bridge That Holds Itself Up", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MA+4/illustrations/make_figs.py [name ...]
World frame of the CAD: x along the bridge, the child at -y, z up, table top z = 0. Every pose is a pose of experiments/MA+4/model.py
(pose, stage of ma_plus_4.py); the two "lifted" pictures turn that pose stiffly about the feet that stay on the table, until the
held cross stick is as high as the step says. Before page 6 no picture shows the bridge after the hands let go in the test.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (38, -30)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MA+4")
CAD = P.cad("experiments/MA+4/cad/ma_plus_4.py")


_draw = C.Frame.draw


def draw_all(self, lw=0.38, crop=False):
    """cadfig's drawing over a plain fill of every visible facet: its union of the facets of one colour can drop a face (here the
    top of a leaning long stick, which then showed the background)"""
    items, o = self.P.scene.items, []
    for f in self._see():
        i = items[f["item"]]
        if not (i.see or i.ghost or i.water) and f["v"].area * self.s ** 2 > 0.3:
            o.append(f'<path d="{self.d(f["v"])}" fill="{f["col"]}" fill-rule="evenodd"/>')
    bx, by, bw, bh = self.box
    return C._clipped("".join(o), f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}"/>') + _draw(self, lw=lw, crop=crop)


C.Frame.draw = draw_all


def poses():
    """{state: {cross stick: (x, z), pair: (x, z, angle)}} from the model"""
    M, p = CAD.M, CAD.nominal()
    q, lie, h, S = M.q_of(p), M.D_ROD / 2 * math.sin(math.radians(CAD.FLAT_ANGLE)), p["t"] / 2, M.S
    pack = lambda ang, mid, C_: {**{k: tuple(map(float, v)) for k, v in C_.items()}, **{k: (float(mid[k][0]), float(mid[k][1]), float(ang[k])) for k in ang}}
    out = {"whole": pack(*M.pose(p))}
    out["one"] = {"L": (-S, lie), "R": (S, lie), "M": (0.0, lie + 2 * q), 2: (0.0, lie + q, 0.0)}
    a, m, c = M.pose(p, 2)
    out["small"] = pack(a, m, c)
    f = out["small"]
    two = {1: (-f[3][0], f[3][1], -f[3][2]), 2: (-f[2][0], f[2][1], -f[2][2]), "L": (-f["R"][0], f["R"][1]), "M": (-f["M"][0], f["M"][1])}
    out["two"] = {**two, "R": (M._w(two[2][:2], two[2][2], (S, -q))[0], lie)}
    out["pile"] = {1: (-S, h, 0.0), 3: (S, h, 0.0), 2: (0.0, h + 2 * q, 0.0), "L": (-S, h + q), "R": (S, h + q)}
    return out


I = P.num("nums", lambda: dict(p=poses(), lanes=dict(CAD.M.LANES), w=CAD.M.W_ST, hr=CAD.M.D_ROD / 2 * math.sin(math.radians(CAD.FLAT_ANGLE)),
                               tip=CAD.M.tip(CAD.nominal(), 1), dt=CAD.DECK_T, lr=CAD.L_ROD, ll=CAD.L_LONG, half=CAD.L_LONG / 2, t=CAD.M.T_ST,
                               re=CAD.M.R_END, lip=CAD.LIP_H, dmin=CAD.DECK_MIN, cut=CAD.CUT_DEEP, ry=CAD.RING_Y))
PO, LANE, TIP = I["p"], I["lanes"], I["tip"]
TOPZ = TIP[1] + I["dt"]                   # the pot side of the deck
WOOD = "#f1e6d2"

P.add("long_stick", lambda: CAD.long_stick(), C.SUN, label="long stick")
P.add("cross_stick", lambda: CAD.cross_stick(), C.PLUM, label="cross stick")
P.add("deck", lambda: CAD.deck(), C.SKY, marks=[lambda n, c: 0.05 < c[2] < 1.02 and abs(n[2]) < 0.9 and abs(n[2]) > 0.3 and (c[0] ** 2 + c[1] ** 2) ** 0.5 < 34], halo=C.PAPER)
P.add("table", lambda: C.block(1000, 320, 3), WOOD, id=None)
P.add("pot", lambda: C.cup(84, 75, wall=1.6, d_bottom=56), C.PAPER, id=None)
P.add("ruler", lambda: C.block(20, 1.6, 122), "#fbf3d5", id=None)
WATER_Z = 57.0                            # 200 ml in this pot (its wall left out of account)


# ---------------------------------------------------------------- the bridge
def long(sc, pose, y, **k):
    x, z, a = pose
    return sc.put("long_stick", at=(x, y + I["w"] / 2, z), tilt=[("x", 90), ("y", -math.degrees(a))], **k)


def rod(sc, c, y=0.0, **k):
    return sc.put("cross_stick", at=(c[0], y, c[1] - I["hr"]), rz=90, **k)


def lay(sc, st, skip=(), table=True):
    """puts a state into a scene; returns {name: item}: L, M, R, 1n, 1f, 2n ... (n = near the child)"""
    if table:
        sc.put("table", at=(0, -65, -3), marks=False)
    out = {}
    for k, v in st.items():
        if isinstance(k, str):
            if k not in skip:
                out[k] = rod(sc, v)
        else:
            for tag, s in (("n", -1), ("f", 1)):
                if f"{k}{tag}" not in skip and k not in skip:
                    out[f"{k}{tag}"] = long(sc, v, s * LANE[k])
    return out


def turned(st, about, d, keys):
    """the same state with the named sticks turned stiffly by d (rad) about a point of the side view"""
    c, s = math.cos(d), math.sin(d)
    out = dict(st)
    for k in keys:
        v = st[k]
        x, z = v[0] - about[0], v[1] - about[1]
        n = (about[0] + x * c - z * s, about[1] + x * s + z * c)
        out[k] = n if isinstance(k, str) else (*n, v[2] + d)
    return out


def lifted(st, about, keys, stick, height, sg):
    """turned() by the angle that brings the middle of cross stick `stick` to `height`"""
    lo, hi = 0.0, 0.6
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if turned(st, about, sg * m, keys)[stick][1] < height else (lo, m)
    return turned(st, about, sg * lo, keys)


def on_foot(foot_x, a, sg):
    """a long stick that stands on the table with its outer end (sg = -1 left, 1 right) at foot_x, leaning by |a|: (x, z, angle)"""
    a = -sg * abs(a)
    ex, ez = sg * (I["half"] - I["re"]), -I["t"] / 2 + I["re"]
    X, Z = ex * math.cos(a) - ez * math.sin(a), ex * math.sin(a) + ez * math.cos(a)
    return (foot_x - X, I["re"] - Z, a)


def ready(st, c, sg):
    """an outer long stick pushed right in, foot on the table: its middle notch right under the held cross stick c, its end notch side
    on the middle cross stick. sg = -1 left, 1 right"""
    r_, half = I["hr"] / math.sin(math.radians(45)), I["t"] / 2
    lo, hi = math.radians(5), math.radians(50)
    for _ in range(50):
        a = (lo + hi) / 2
        X, Z, b = on_foot(0.0, a, sg)
        X = st[c][0] + half * math.sin(b)                        # the notch, not the middle line, is under the cross stick
        under = Z + math.tan(b) * (st["M"][0] - X) - half / math.cos(b)
        lo, hi = (a, hi) if under < st["M"][1] + r_ - 2.0 else (lo, a)      # 2 mm: the depth of the notch
    return (X, Z, b)


def along(pose, u, v, y):
    """world point u mm along a long stick from its middle and v mm above its middle line"""
    x, z, a = pose
    return (x + u * math.cos(a) - v * math.sin(a), y, z + u * math.sin(a) + v * math.cos(a))


def deck(sc, dz=0.0):
    return sc.put("deck", at=(0, 0, TOPZ + dz), tilt=[("x", 180)])


def pot(sc, dz=0.0):
    p = sc.put("pot", at=(0, 0, TOPZ + dz), see=True)
    w = sc.water(lambda: C.cup_water(84, 75, WATER_Z, wall=1.6, d_bottom=56))
    w.at = w.at + [0, 0, TOPZ + dz]
    return p


def near(st, c, y=-1, out=0.0):
    """near (y = -1) or far end of a cross stick"""
    return (st[c][0], y * (I["lr"] / 2 + out), st[c][1])


ALL = ["long_stick", "cross_stick"]


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    b = lay(sc, PO["whole"])
    d = deck(sc)
    pt = pot(sc)
    pic = C.Picture("hero", "The finished bridge of nine sticks stands on a table. A blue deck lies on its top and carries a pot of water. No glue and no string.",
                    size=(182, 100), page=1, kind="cover", state=ALL + ["deck"], shows_answer=False, hides="the whole bridge; nothing is taken out")
    fr = pic.scene(sc, (20, -26), crop=((0, 0, 74), 174))
    w = PO["whole"]
    pic.pointer(fr, 24, 13, "pot of water", (-30, -20, TOPZ + 40))
    pic.pointer(fr, 160, 34, "deck", (34, -34.5, TOPZ - 1.2))
    pic.pointer(fr, 21, 45, "long stick", along(w[1], -44, 1, -LANE[1] - 3.0))
    pic.pointer(fr, 158, 59, "cross stick", (w["R"][0], -39, w["R"][1] + 4))
    return pic


def parts():
    sc = C.Scene(P)
    ls = [sc.put("long_stick", at=(0, i * 15, 0), tilt=[("x", 90)]) for i in range(6)]
    cs = [sc.put("cross_stick", at=(-32, -24 - i * 16, 0)) for i in range(3)]
    d = sc.put("deck", at=(64, -58, 6.4), tilt=[("x", 180)])
    pic = C.Picture("parts", "The printed parts: six long sticks, each with one notch in the middle of its top edge and two near the ends of its lower edge; three cross sticks with two ring marks; one deck with rings for the pot.",
                    size=(100, 72), page=1, kind="bom", state=ALL + ["deck"], new=[], shows_answer=False)
    fr = pic.scene(sc, (48, -10), room=(8, 0, 9, 0))
    pic.pointer(fr, 20, 6, "6 long sticks", (-44, 72, 4))
    pic.pointer(fr, 72, 6, "notch", (0, 73, 2.6))
    pic.pointer(fr, 27, 66, "3 cross sticks", (-62, -55, 7))
    pic.pointer(fr, 79, 66, "deck", (38, -88, 6.4))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    s = long(sc, (0, 4, 0), 0)
    r = sc.put("cross_stick", at=(0, 0, 6 + 17), rz=90)
    pic = C.Picture("adult-fit", "Test fit: a cross stick comes down into the middle notch of a long stick by its own weight.", size=(82, 34), page=2, kind="inset",
                    state=ALL, shows_answer=False, hides="nothing: two loose sticks")
    fr = pic.scene(sc, (24, -30), crop=((0, 0, 17), 78))
    pic.arrow(fr, (0, -3, 22), (0, -3, 6.2), "long_stick.middle notch", w=1.4)
    pic.pointer(fr, 66, 8, "cross stick", (0, 26, 29.9))
    pic.pointer(fr, 64, 28, "long stick", (36, -3, 4))
    return pic


def adult_table():
    sc = C.Scene(P)
    lay(sc, PO["whole"], table=False)
    pic = C.Picture("adult-table", "The table from above. The bridge stands in the middle, at least 20 cm from every edge.", size=(82, 64), page=2, kind="inset",
                    state=ALL, shows_answer=False, hides="the whole bridge")
    k = 74 / 640
    W, H = 640, 500
    fr = pic.scene(sc, (90, 0), region=(-W / 2, -H / 2, W / 2, H / 2), box=(4, 3.2, 74, H * k))
    x0, y0 = fr.w((-W / 2, H / 2, 0))
    x1, y1 = fr.w((W / 2, -H / 2, 0))
    pic.under.insert(0, f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="1.5" fill="{WOOD}" stroke="{C.INK}" stroke-width="0.5"/>')
    foot = fr.w((-111, 0, 0))
    cy = fr.w((0, 0, 0))[1]
    pic.add(C.dim(x0, cy, foot[0], cy, "20 cm"), C.dim(fr.w((111, 0, 0))[0], cy, x1, cy, "20 cm"))
    t, u = fr.w((0, 46, 0)), fr.w((0, -46, 0))
    pic.add(C.dim(t[0], y0, t[0], t[1], "20 cm"), C.dim(u[0], u[1], u[0], y1, "20 cm"))
    return pic


def adult_hold():
    sc = C.Scene(P)
    w = PO["whole"]
    lay(sc, w)
    pic = C.Picture("adult-hold", "For the test the grown-up holds the outer long sticks at the top, where they cross: the front two in one hand, the back two in the other.",
                    size=(82, 43), page=3, kind="inset", state=ALL, shows_answer=False, hides="the bridge is held; nothing is taken out")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 52), 90))
    hold_hands(pic, fr, 1.05)
    return pic


def adult_solo():
    st = PO["two"]
    foot = along(st[2], I["half"] - I["re"], -I["t"] / 2 + I["re"], 0)
    lf = lifted(st, (foot[0], foot[2] - I["re"]), [2, "L", "M"], "L", 50.0, -1)
    lf[1] = ready(lf, "L", -1)
    sc = C.Scene(P)
    lay(sc, lf, skip=("1f",))
    pic = C.Picture("adult-solo", "Building alone: one hand holds the left cross stick in its middle, between the two inner long sticks. The other hand pushes a long stick in, under the left cross stick and over the middle one.",
                    size=(82, 54), page=2, kind="inset", state=ALL, shows_answer=False, hides="nothing: half a bridge")
    fr = pic.scene(sc, VIEW, crop=((-34, 0, 34), 104))
    a, b = fr.w((lf["L"][0], 2, lf["L"][1] + 3)), fr.w(along(lf[1], -56, 0, -LANE[1] - 3))
    pic.add(C.hand(a[0], a[1], 0.95, 105, "pinch", cuff=C.GROWN), C.hand(b[0], b[1], 0.95, 215, "pinch", cuff=C.GROWN))
    y = -LANE[1] - 3
    pic.arrow(fr, along(lf[1], -34, -16, y), along(lf[1], 16, -16, y), "long_stick (along it, to the right)", w=1.5)
    return pic


def hold_hands(pic, fr, s):
    a, b = fr.w((0, LANE[3] + 3, 62)), fr.w((0, -LANE[3] - 3, 65))
    pic.add(arm(fr, a[0], a[1], s, 112), arm(fr, b[0] - 1, b[1], s, 62))


def arm(fr, x, y, s, ang):
    """a grown-up's pinching hand whose sleeve runs on to the edge of the picture"""
    p = lambda u, v: (x + s * (u * math.cos(math.radians(ang)) + v * math.sin(math.radians(ang))), y - s * (u * math.sin(math.radians(ang)) - v * math.cos(math.radians(ang))))
    q = [p(14, -4.0), p(90, -5.0), p(90, 5.0), p(14, 4.0)]
    bx, by, bw, bh = fr.box
    sleeve = '<path d="M' + "L".join(f"{u:.2f},{v:.2f}" for u, v in q) + f'Z" fill="{C.GROWN}" stroke="{C.INK}" stroke-width="{0.42:.2f}"/>'
    return C._clipped(sleeve + C.hand(x, y, s, ang, "pinch", cuff=C.GROWN), f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}"/>')


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = C.Scene(P)
    st = PO["one"]
    b = lay(sc, st, skip=("M",))
    m = rod(sc, (0, st["M"][1] + 26))
    pic = C.Picture("step-1", "Step 1: two long sticks lie across two cross sticks, just outside the ring marks, with the single middle notch up. The third cross stick comes down into the two middle notches.",
                    size=(84, 39.5), page=4, kind="build", step=1, state=ALL, new=[("cross_stick", 3), ("long_stick", 2)], shows_answer=False, hides="nothing: no bridge yet")
    fr = pic.scene(sc, VIEW, crop=((5, 0, 26), 112))
    pic.arrow(fr, (0, -LANE[2], st["M"][1] + 22), (0, -LANE[2], st[2][1] + 2), "long_stick.middle notch", w=1.4)
    x, y = fr.w((0, -44, st["M"][1] + 26))
    pic.add(C.hand(x, y, 1.05, -42, "pinch"))
    pic.pointer(fr, 19, 13, "middle notch up", (2.5, LANE[2] - 1, st[2][1] + 2.6))
    pic.pointer(fr, 70, 13, "ring mark", (0, -I["ry"], st["M"][1] + 26 + 3.9))
    pic.zoom(fr, (st["R"][0], -I["lr"] / 2, st["R"][1] + 1.6), 7.0, (74.5, 24.5), 7.5, view=(0, 0), ring=False)
    pic.add(C.boxed(73, 35.6, "flat side"))
    return pic


def grips(pic, fr, st, c, s=1.0, a=(-50, 128), out=1):
    """the grown-up's hands on the two tips of a cross stick, the arms in line with it: the crossings stay free"""
    for sg, ang in ((-1, a[0]), (1, a[1])):
        x, y = fr.w(near(st, c, sg, out if sg < 0 else -1))
        pic.add(C.hand(x, y, s, ang, "pinch", cuff=C.GROWN))


def top_at(pose, x, y):
    """point on the top face of a leaning long stick at the world x"""
    X, Z, a = pose
    return (x, y, Z + math.tan(a) * (x - X) + I["t"] / 2 / math.cos(a))


def on_face(pose, x, y):
    """point on the near side face of a leaning long stick, at mid height, at the world x"""
    X, Z, a = pose
    return (x, y - I["w"] / 2, Z + math.tan(a) * (x - X))


def step2():
    st = PO["two"]
    foot = along(st[2], I["half"] - I["re"], -I["t"] / 2 + I["re"], 0)
    lf = lifted(st, (foot[0], foot[2] - I["re"]), [2, "L", "M"], "L", 50.0, -1)
    lf[1] = ready(lf, "L", -1)
    sc = C.Scene(P)
    b = lay(sc, lf, skip=("1f",))
    pic = C.Picture("step-2", "Step 2: two grown-up hands hold up the left cross stick by its two ends. A child's hand has pushed the first long stick in from the left, its middle notch up: under the left cross stick and over the middle one.",
                    size=(88.5, 39), page=4, kind="build", step=2, state=ALL, new=[("long_stick", 1)], chips_at="right", shows_answer=False, hides="nothing: half a bridge")
    fr = pic.scene(sc, VIEW, crop=((-42, -8, 28), 134))
    grips(pic, fr, lf, "L", 0.85)
    y = -LANE[1]
    x0 = fr.w(along(lf[1], -I["half"] + 6, 0, y))
    pic.add(C.hand(x0[0], x0[1], 0.9, 215, "pinch"))
    pic.arrow(fr, along(lf[1], -64, -15, y - 3), along(lf[1], -14, -15, y - 3), "long_stick (along it, to the right)", w=1.5)
    pic.pointer(fr, 13, 14, "under", on_face(lf[1], lf["L"][0], y))
    pic.pointer(fr, 76, 13, "over", on_face(lf[1], lf["M"][0], y))
    return pic


def step3():
    st = PO["two"]
    sc = C.Scene(P)
    b = lay(sc, st)
    pic = C.Picture("step-3", "Step 3: the second long stick is in on the far side and the left cross stick is lowered. This half stands by itself. Two close-ups, cut through the near long stick, show how it sits: the left cross stick lies in its middle notch, its end notch sits on the middle cross stick. The inner sticks are left out of the close-ups.",
                    size=(88.5, 39), page=4, kind="build", step=3, state=ALL, new=[("long_stick", 1)], chips_at="right", shows_answer=False, hides="nothing: half a bridge")
    fr = pic.scene(sc, VIEW, crop=((-48, 0, 38), 120))
    e = near(st, "L", -1, -3)
    pic.arrow(fr, (e[0], e[1], e[2] + 30), (e[0], e[1], e[2] + 5), "cross_stick (the left one, down)", w=1.5)
    pic.pointer(fr, 14.6, 27, "second stick", along(st[1], -66, 3, LANE[1] - 3))
    seat_zooms(pic, fr, st)
    return pic


def seat_zooms(pic, fr, st):
    cs = C.Scene(P)
    lay(cs, st, skip=(2, 3, "1f", "R"), table=False)
    cs.cut((0, -LANE[1], 0), (0, -1, 0))
    for c, xy in (("L", (10.4, 13.5)), ("M", (31, 10.4))):
        pic.zoom(fr, (st[c][0], -LANE[1], st[c][1]), 9.6, xy, 8.6, sc=cs, view=(0, 0), ring=False)


def step4():
    st = PO["whole"]
    foot = along(st[1], -(I["half"] - I["re"]), -I["t"] / 2 + I["re"], 0)
    lf = lifted(st, (foot[0], foot[2] - I["re"]), [1, 2, "L", "M", "R"], "R", 60.0, 1)
    lf[3] = ready(lf, "R", 1)
    sc = C.Scene(P)
    b = lay(sc, lf)
    pic = C.Picture("step-4", "Step 4: two grown-up hands hold up the right cross stick by its two ends. Two long sticks have gone in from the right, outermost, middle notch up: under the right cross stick and over the middle one.",
                    size=(88.5, 39), page=4, kind="build", step=4, state=ALL, new=[("long_stick", 2)], chips_at="left", shows_answer=False, hides="the bridge is still held")
    fr = pic.scene(sc, VIEW, crop=((15, 0, 53), 124))
    grips(pic, fr, lf, "R", 0.8, a=(-72, 128), out=2)
    y = -LANE[3]
    pic.arrow(fr, along(lf[3], 106, 0, y), along(lf[3], I["half"] + 3, 0, y), "long_stick (along it, to the left)", w=1.5)
    pic.pointer(fr, 79, 14, "under", on_face(lf[3], lf["R"][0], y))
    pic.pointer(fr, 12, 17, "over", on_face(lf[3], lf["M"][0], y))
    return pic


def step5():
    st = PO["whole"]
    sc = C.Scene(P)
    b = lay(sc, st)
    sc.put("ruler", at=(33.5, -36, 0))
    pic = C.Picture("step-5", "Step 5: the bridge stands by itself. Two fingers press straight down on the middle cross stick. A ruler stands upright on the table beside the highest stick end; a question mark covers the height.",
                    size=(88.5, 39), page=4, kind="build", step=5, state=ALL, new=[], no_new_parts_reason="press and measure; no part is added", shows_answer=False,
                    hides="the height is covered by a question mark: the child reads it")
    crop = ((4, 0, 48), 123)
    fr = pic.scene(sc, VIEW, crop=crop)
    x, y = fr.w((0, 0, st["M"][1] + 4))
    pic.add(C.hand(x - 1.3, y - 0.2, 0.9, 88, "point"), C.hand(x + 1.5, y + 0.2, 0.9, 88, "point"))
    front = C.Scene(P)                                      # the near sticks stand in front of the fingers: drawn again over the hand
    long(front, st[1], -LANE[1])
    long(front, st[3], -LANE[3])
    f2 = C.Frame(C.Proj(front, VIEW), (0, 0, 1, 1), (0, 0, 1, 1))
    f2.__dict__.update({k: v for k, v in fr.__dict__.items() if k not in ("P", "vis")})
    pic.add(C._clipped(f2.draw(crop=True), f'<rect x="{x - 7:.2f}" y="{y - 9:.2f}" width="14" height="18"/>'))
    pic.arrow(fr, (x - 6.2, y - 9.5), (x - 6.2, y - 0.6), "cross_stick (the middle one, straight down)", tip=None, w=1.5)
    for i in range(1, 25):                                  # the ruler's marks, 5 mm apart
        p, q = fr.w((23.5, -36.8, i * 5)), fr.w((23.5 + (7 if i % 2 == 0 else 4), -36.8, i * 5))
        pic.add(f'<path d="M{p[0]:.2f},{p[1]:.2f}L{q[0]:.2f},{q[1]:.2f}" stroke="{C.INK}" stroke-width="{0.4 if i % 2 == 0 else 0.25}"/>')
    q = fr.w((40, -36.8, TIP[1]))
    pic.add(C.badge(q[0] + 1, q[1], "?"))
    return pic


def step6():
    st = PO["whole"]
    sc = C.Scene(P)
    b = lay(sc, st)
    d = deck(sc, 30)
    pic = C.Picture("step-6", "Step 6: the deck comes down onto the four top ends of the long sticks, its lip down and its rings up.",
                    size=(88.5, 34), page=5, kind="try", step=6, state=ALL + ["deck"], new=[("deck", 1)], shows_answer=False, hides="the whole bridge")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 82), 144))
    e = (TIP[0], -LANE[1] - 3, TIP[1])
    pic.arrow(fr, (e[0], e[1] - 6, TIP[1] + 26), e, "long_stick.top end", w=1.4)
    pic.pointer(fr, 75, 8, "rings up", (24.2, 0, TOPZ + 30))
    pic.pointer(fr, 13, 19, "lip down", (-20, -35.5, TOPZ + 30 - 4.4))
    return pic


def step7():
    st = PO["whole"]
    sc = C.Scene(P)
    b = lay(sc, st)
    d = deck(sc)
    pot(sc)
    pic = C.Picture("step-7", "Step 7: two grown-up hands have set the pot of water on the middle of the deck. The bridge carries it.",
                    size=(88.5, 34), page=5, kind="try", step=7, state=ALL + ["deck"], shows_answer=False, hides="the whole bridge")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 98), 194))
    a, c = fr.w((-38, 0, TOPZ + 50)), fr.w((38, 0, TOPZ + 50))
    pic.add(C.hand(a[0], a[1], 0.95, 200, "flat", cuff=C.GROWN), C.hand(c[0], c[1], 0.95, -20, "flat", cuff=C.GROWN))
    return pic


def step9():
    st = PO["whole"]
    sc = C.Scene(P)
    b = lay(sc, st, skip=("M",))
    m = rod(sc, st["M"], y=-52)
    pic = C.Picture("step-9", "Step 9: two grown-up hands hold the outer long sticks at the top, the front two and the back two. A child's hand slides the middle cross stick out sideways, towards the child.",
                    size=(74, 40), page=5, kind="try", step=9, state=ALL, shows_answer=False, hides="the grown-up still holds the bridge")
    fr = pic.scene(sc, VIEW, crop=((0, -14, 47), 100))
    hold_hands(pic, fr, 1.0)
    e = (0, -52 - 44, st["M"][1])
    x, y = fr.w((0, -92, st["M"][1]))
    pic.add(C.hand(x, y, 1.05, -44, "pinch"))
    pic.arrow(fr, (-14, -50, st["M"][1]), (-14, -96, st["M"][1]), "cross_stick (the middle one, out sideways)", w=1.5)
    return pic


def guess(letter):
    names = {"a": "It stays up.", "b": "One side drops, the other side stays up.", "c": "All the other sticks drop down."}
    if letter == "a":
        st = {k: v for k, v in PO["whole"].items() if k != "M"}
    elif letter == "b":
        s = PO["small"]
        st = {2: s[2], 3: s[3], "R": s["R"], 1: (-62.0, PO["pile"][1][1], 0.0), "L": (-62.0, PO["pile"]["L"][1])}
    else:
        st = PO["pile"]
    sc = C.Scene(P)
    lay(sc, st, table=False)
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: {names[letter]}", size=(57, 20.5), page=5, kind="guess", state=ALL, shows_answer=False, hides="three guesses, drawn alike")
    fr = pic.scene(sc, (8, 0), region=(-134, -14, 134, 90), box=(2, -0.4, 53, 20.2))
    x0, y = fr.w((-122, 0, 0))
    x1 = fr.w((122, 0, 0))[0]
    pic.under.insert(0, f'<path d="M3,{y + 1.2:.2f}H54" stroke="{C.INK}" stroke-width="0.6"/>')
    pic.add(C.badge(50.5, 6.2, "?"))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Before: the whole bridge, about 8 cm high. After: without the middle cross stick the other eight sticks lie in a flat pile, about 2 cm high.",
                    size=(182, 35), page=6, kind="science", state=ALL, shows_answer=True)
    y0 = None
    for st, x, h, s in (("whole", 2, TIP[1], "about 8 cm"), ("pile", 97, 20.0, "about 2 cm")):
        sc = C.Scene(P)
        lay(sc, PO[st], table=False)
        fr = pic.scene(sc, (8, 0), region=(-134, -14, 134, 92), box=(x, 0.5, 84, 34))
        e, y = (-122, -LANE[1] - 3) if st == "whole" else (-133, -LANE[2] - 3)      # the level line runs from the arrow to the top stick
        a, b = fr.w((e, y, 0)), fr.w((e, y, h))
        top = fr.w((TIP[0], y, TIP[1])) if st == "whole" else fr.w((-I["half"], y, h))
        pic.add(f'<path d="M{a[0] - 1.6:.2f},{b[1]:.2f}L{top[0]:.2f},{top[1]:.2f}" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.4 0.9"/>')
        pic.add(vdim(a[0], a[1], b[1]), C.label(a[0] + (14.5 if st == "whole" else 13), b[1] + (5.4 if st == "whole" else -5), s, 5.0))
    pic.add(C.arrow(82, 25, 93, 25, w=1.8, hs=4.6))
    return pic


def vdim(x, y0, y1):
    k = min(1.6, abs(y0 - y1) * 0.35)
    return (f'<path d="M{x:.2f},{y0:.2f}V{y1:.2f}M{x - 1.6:.2f},{y0:.2f}h3.2M{x - 1.6:.2f},{y1:.2f}h3.2" stroke="{C.INK}" stroke-width="0.5"/>'
            f'<path d="M{x:.2f},{y1:.2f}l-0.9,{k:.2f}h1.8ZM{x:.2f},{y0:.2f}l-0.9,{-k:.2f}h1.8Z" fill="{C.INK}"/>')


def science():
    st = PO["whole"]
    sc = C.Scene(P)
    for k, i in lay(sc, st, table=False).items():
        if k[0] in "23":
            i.colour = "#f6e7bd"
    pic = C.Picture("science", "The bridge from the side, the left pair of long sticks darker. Under the middle cross stick an arrow points up: the left pair lies on it. Over the left cross stick an arrow points down: it presses the left pair down.",
                    size=(78, 33), page=6, kind="science", state=ALL, shows_answer=True)
    fr = pic.scene(sc, (0, 0), crop=((0, 0, 46.5), 130))
    y = fr.w((0, 0, 0))[1]
    pic.under.insert(0, f'<path d="M2,{y + 0.3:.2f}H76" stroke="{C.INK}" stroke-width="0.6"/>')
    L, M = st["L"], st["M"]
    pic.arrow(fr, (L[0], -45, L[1] + 30), (L[0], -45, L[1] + 4), "cross_stick (the left one, presses down)", w=1.4)
    pic.arrow(fr, (M[0], -45, M[1] - 30), (M[0], -45, M[1] - 4), "cross_stick (the middle one, holds up)", w=1.4)
    a, c = fr.w((L[0], 0, L[1] + 30)), fr.w((M[0], 0, M[1] - 30))
    pic.add(C.boxed(a[0] - 8.5, a[1] - 3.2, "presses down"), C.boxed(c[0], c[1] + 3.2, "holds up"))
    return pic


def further():
    st = PO["whole"]
    sc = C.Scene(P)
    b = lay(sc, st, skip=("L",))
    rod(sc, st["L"], y=-46)
    pic = C.Picture("further", "The whole bridge again. Two grown-up hands hold up the left ends of the two inner sticks, one hand on each. The left cross stick slides out sideways.",
                    size=(60, 42), page=6, kind="try", state=ALL, shows_answer=False, hides="the grown-up still holds the bridge")
    fr = pic.scene(sc, VIEW, crop=((-26, -16, 38), 96))
    a = along(st[2], -I["half"] + 5, 0, 0)
    for s, ang in ((1, 128), (-1, 180)):                    # one hand on each inner stick
        x, y = fr.w((a[0], s * LANE[2], a[2]))
        pic.add(arm(fr, x, y, 0.8, ang))
    x, y = fr.w((st["L"][0], -46 - 42, st["L"][1]))
    pic.arrow(fr, (st["L"][0] - 14, -50, st["L"][1]), (st["L"][0] - 14, -92, st["L"][1]), "cross_stick (the left one, out sideways)", w=1.4)
    pic.add(C.hand(x, y, 0.95, -44, "pinch"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-table": adult_table, "adult-hold": adult_hold, "adult-solo": adult_solo, "step-1": step1,
        "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-9": step9,
        **{f"guess-{k}": (lambda k=k: guess(k)) for k in "abc"}, "answer": answer, "science": science, "further": further}

if __name__ == "__main__":
    for n, f in FIGS.items():
        if ONLY and n not in ONLY:
            continue
        f().save(man)
    man.write()
