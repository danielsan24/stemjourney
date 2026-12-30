#!/usr/bin/env python3
"""The pictures of the card BI+2 "The Bottle That Breathes", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/BI+2/illustrations/make_figs.py [name ...]
World frame: the bottle's neck begins to widen at z = 0 (the ring under the thread), its cut edge is 150 mm lower, as in cad/bi_plus_2.py.
The film (lungs, sheet) is a thin closed mesh made here: its lengths are the CAD's (90 mm corners, a 200 mm square). A flat lung is about
11 mm wide; a full one takes the middle width of cad/oracle.json. No fat lung is drawn before page 6, only the dashed outline of guess B.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

np = C.np
VIEW = (14, 0)                            # the one viewpoint of the building steps: from the front, a little from above
UP = (-8, 0)                              # the bottle the right way up: a little from below, so that the handle's grip can be seen
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("BI+2")
M = P.cad("experiments/BI+2/cad/bi_plus_2.py")
O = json.load(open(os.path.join(ROOT, "experiments", "BI+2", "cad", "oracle.json"), encoding="utf-8"))
N = P.num("n", lambda: dict(seat=float(M.contact(M.NECK_NOM)), pipe=float(M.PIPE_H), grip=M.GRIP_H, shaft=M.SHAFT_L, flare=float(M.HEAD_FLARE), head=M.HEAD_H,
                            hand=float(M.HANDLE_H), up=M.UP, off=M.SPIG_OFF, cut=M.CUT_BELOW_RING, sheet=M.SHEET, leg=M.LEG, nut=M.NUT_H))
P.add("windpipe", lambda: M.windpipe(), C.SKY, ang=0.3)        # at 0.2 the mesher gives up on one face
P.add("nut", lambda: M.nut(), C.SUN)
P.add("handle", lambda: M.handle(), C.PLUM)

CUT, RIM, R = -N["cut"], 20.0, 32.5       # cut edge, top of the neck, inside of the bottle
FILM, LUNG, BAND, TAPE, CLEAR = "#3fa796", "#f0a39a", "#c98b4b", "#f1dd94", "#d9a520"
FULL = O["fatter_lung_width_mm_5_50_95"][1]


# ---------------------------------------------------------------- the bottle and the tape
def bottle(z1=CUT, bottom=False):
    a = [(10.9, RIM), (12.1, RIM), (12.1, 15), (13.6, 14), (13.6, 12.4), (12.1, 11.4), (12.1, 9), (13.6, 8), (13.6, 6.4), (12.1, 5.4), (12.1, 2), (16.5, 1.6), (16.5, -0.4), (12.6, -1)]
    out = [(R - 4.6, -28.2), (R - 1.9, -34), (R + 0.2, -40), (R + 0.8, -47), (R + 0.8, z1)]
    inn = [(R, z1), (R, -47), (R - 0.6, -40), (R - 2.7, -34), (R - 5.4, -28.2), (10.9, 0)]
    if bottom:
        out = out[:-1] + [(R + 0.8, z1 + 8), (R - 5, z1), (0, z1)]
        inn = [(0, z1 + 1), (R - 5.5, z1 + 1), (R, z1 + 8.6)] + inn[1:]
    return C.turned(a + out + inn)


P.add("bottle", lambda: bottle(), C.GLASS, id=None, ang=0.12)
P.add("whole_bottle", lambda: bottle(-185.0, True), C.GLASS, id=None, ang=0.12)
P.add("edge_tape", lambda: C.turned([(R + 0.9, CUT + 10), (R + 1.6, CUT + 10), (R + 1.6, CUT - 0.7), (R - 0.8, CUT - 0.7), (R - 0.8, CUT + 10), (R - 0.1, CUT + 10), (R - 0.1, CUT), (R + 0.9, CUT)]), TAPE, id=None, ang=0.12)
P.add("line_tape", lambda: C.turned([(R + 0.9, CUT - 9.5), (R + 1.4, CUT - 9.5), (R + 1.4, CUT + 9.5), (R + 0.9, CUT + 9.5)]), TAPE, id=None, ang=0.12)


def ring(r, w, h):
    return C.turned([(r + (w / 2) * (1 + math.cos(math.radians(a))) * 1.0, h / 2 * (1 + math.sin(math.radians(a)))) for a in range(0, 360, 45)])


P.add("lung_band", lambda: ring(6.1, 1.7, 4.6), BAND, id=None, ang=0.25)
P.add("head_band", lambda: ring(6.9, 1.9, 4.6), BAND, id=None, ang=0.25)
P.add("sheet_band", lambda: ring(R + 2.0, 1.6, 5.0), BAND, id=None, ang=0.12)


# ---------------------------------------------------------------- film: closed meshes
class Mesh:
    """a triangle mesh that cadfig takes like a solid"""

    def __init__(self, V, F):
        self.V, self.F = V, F

    def tessellate(self, *_):
        from build123d import Vector
        return [Vector(*map(float, v)) for v in self.V], self.F


def tube(line, a, b, n=22, wrinkle=0.0):
    """a bag along `line` (points in the x-z plane), a and b: its half widths across, in the plane and along y"""
    L = np.array(line, float)
    t = np.gradient(L, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    V = []
    for i, (p, d) in enumerate(zip(L, t)):
        u = np.array([-d[1], d[0]])
        for k in range(n):
            q = 2 * math.pi * k / n
            w = 1 + wrinkle * math.cos(5 * q + 0.6) * math.sin(math.pi * i / (len(L) - 1))
            x = p + u * a[i] * math.cos(q) * w
            V.append((x[0], b[i] * math.sin(q) * w, x[1]))
    m = len(L)
    V += [(L[0][0], 0, L[0][1]), (L[-1][0], 0, L[-1][1])]
    F = []
    for i in range(m - 1):
        for k in range(n):
            j = (k + 1) % n
            A, B, D, E = i * n + k, i * n + j, (i + 1) * n + k, (i + 1) * n + j
            F += [(A, B, E), (A, E, D)]
    for k in range(n):
        j = (k + 1) % n
        F += [(m * n, j, k), (m * n + 1, (m - 1) * n + k, (m - 1) * n + j)]
    return _outward(V, F)


def _outward(V, F):
    V = np.array(V, float)
    T = V[np.array(F)]
    vol = np.einsum("ij,ij->i", T[:, 0], np.cross(T[:, 1], T[:, 2])).sum()
    return Mesh(V, F if vol > 0 else [(a, c, b) for a, b, c in F])


def spline(pts, n):
    from scipy.interpolate import PchipInterpolator
    p = np.array(pts, float)
    s = np.linspace(0, 1, n)
    k = np.linspace(0, 1, len(p))
    return [PchipInterpolator(k, p[:, i])(s) for i in range(p.shape[1])]


def lung(kind, s=1):
    """in the windpipe's own frame, for the branch at s * N[off]; the film's top end is above the band, its point hangs 51.6 mm below"""
    x0, low = N["off"], N["leg"] / math.sqrt(2) - 12
    if kind == "flat":                    # limp, about 11 mm wide
        rows = [(x0, 13.5, 7.6, 7.6), (x0, 9, 6.3, 6.3), (x0, 4, 6.4, 6.4), (x0, 1.4, 7.4, 7.4), (x0, -.6, 7.4, 7.3), (x0 + .3, -12, 5.6, 3.0), (x0 + .8, -26, 5.8, 2.4), (x0 + .4, -40, 4.2, 2.0), (x0 - .4, -low, 0.7, 0.7)]
    elif kind == "flop":                  # windpipe upside down (drawn turned over): the bag falls over to the side
        rows = [(x0, 13.5, 7.6, 7.6), (x0, 9, 6.3, 6.3), (x0, 4, 6.4, 6.4), (x0, 1.4, 7.4, 7.4), (x0, -.6, 7.4, 7.3), (x0 + 1, -4, 6.0, 4.8), (x0 + 4, -9, 5.0, 4.0), (x0 + 10.5, -9, 4.6, 4.0), (x0 + 14, 0, 4.6, 3.4), (x0 + 14.2, 13, 4.8, 3), (x0 + 13.6, 30, .7, .7)]
    elif kind == "tuck":                  # windpipe upside down and seated: the limp bag leans on the bottle's side, all of it inside the bottle
        rows = [(x0, 13.5, 7.6, 7.6), (x0, 9, 6.3, 6.3), (x0, 4, 6.4, 6.4), (x0, 1.4, 7.4, 7.4), (x0, -.6, 7.4, 7.3), (x0 + .3, -8, 5.0, 4.6), (x0 + 1.5, -15, 4.2, 4.0), (x0 + 6.5, -20.5, 4.0, 3.8), (x0 + 12, -17, 3.8, 3.6), (x0 + 14, -9, 3.8, 3.2), (x0 + 13.6, -1, 2.6, 2.4), (x0 + 12.6, 5, .7, .7)]
    elif kind == "thin":                  # guess A: film over the branch, then pressed flat
        rows = [(x0, 13.5, 7.6, 7.6), (x0, 9, 6.3, 6.3), (x0, 4, 6.4, 6.4), (x0, 1.4, 7.4, 7.4), (x0, -.6, 7.4, 7.3), (x0, -7, 3.0, 3.0), (x0, -14, 2.0, 1.5), (x0, -30, 1.9, 1.4), (x0, -low + 2, 1.9, 1.4), (x0, -low, .7, .7)]
    else:                                 # full of air: width from oracle.json
        w = FULL / 2
        c = w + 0.4
        rows = [(x0, 13.5, 7.6, 7.6), (x0, 9, 6.3, 6.3), (x0, 4, 6.4, 6.4), (x0, 1.4, 7.4, 7.4), (x0 + .8, -1, 7.9, 7.9), (c - 1, -9, w * .82, w * .82), (c, -18, w * .99, w), (c, -26, w, w), (c - .3, -35, w * .8, w * .82), (c - 1.5, -43, w * .42, w * .45), (c - 3, -low + 2, .8, .8)]
    x, z, a, b = spline(rows, 30)
    return tube(list(zip(s * x, z)), a, b, wrinkle={"flat": .13, "flop": .13, "tuck": .1}.get(kind, .03))


def tucked(s=1):
    """the lung of a seated windpipe; checked: every point of the film is inside the bottle"""
    m = lung("tuck", s)
    wall = [(0, 10.9), (28.2, R - 5.4), (34, R - 2.7), (40, R - 0.6), (47, R), (150, R)]        # depth below the neck, inside radius: as in bottle()
    room = np.interp(N["seat"] - m.V[:, 2], *zip(*wall)) - np.hypot(m.V[:, 0], m.V[:, 1])
    assert room.min() > 0.2, f"film outside the bottle: {room.min():.2f} mm"
    return m


for _k in ("flat", "flop", "fat", "thin"):
    for _s, _q in ((-1, "l"), (1, "r")):
        P.add(f"lung_{_k}_{_q}", (lambda k=_k, s=_s: lung(k, s)), LUNG, id=None, label="lung")
for _s, _q in ((-1, "l"), (1, "r")):
    P.add(f"lung_tuck_{_q}", (lambda s=_s: tucked(s)), LUNG, id=None, label="lung")


def reach(q, folded=None):
    """how far the square sheet goes from its middle in the direction q. folded: length to the outside of the bottle; there the four
    corners lie in folds, so they are drawn shorter than they are (the middles of the sides are true)"""
    a = N["sheet"] / 2
    L = a / max(abs(math.cos(q)), abs(math.sin(q)))
    return L if folded is None else a + (L - a) * 0.3


def film(path, h=0.35, n=72, ruffle=None, folded=False):
    """the square sheet: `path` = the (r, z) line from its middle outwards; cut at the square's edge.
    ruffle(s, q) -> (dr, dz)"""
    pr = np.array(path, float)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(pr, axis=0).T))]
    knots = list(seg)
    V, m = [], 0
    rows = []
    for k in range(n):
        q = 2 * math.pi * k / n
        L = reach(q, folded or None)
        # the same number of stations at every angle: the inner knots stay, the free end is shared out
        free = 72.0
        ss = [s for s in knots if s < free] + list(np.linspace(free, L, 9))
        rows.append((q, ss))
    m = len(rows[0][1])
    top, bot = [], []
    for q, ss in rows:
        for s in ss:
            r, z = np.interp(s, seg, pr[:, 0]), np.interp(s, seg, pr[:, 1])
            e = 0.4
            d = np.array([np.interp(s + e, seg, pr[:, 0]) - np.interp(s - e, seg, pr[:, 0]), np.interp(s + e, seg, pr[:, 1]) - np.interp(s - e, seg, pr[:, 1])])
            d = d / (np.linalg.norm(d) or 1)
            if ruffle:
                dr, dz = ruffle(s, q)
                r, z = r + dr, z + dz
            for sign, out in ((1, top), (-1, bot)):
                rr, zz = max(0.0, r - sign * d[1] * h / 2) if s > 0 else 0.0, z + sign * d[0] * h / 2
                out.append((rr * math.cos(q), rr * math.sin(q), zz))
    V = top + bot
    K = n * m
    F = []
    for k in range(n):
        j = (k + 1) % n
        for i in range(m - 1):
            A, B, D, E = k * m + i, j * m + i, k * m + i + 1, j * m + i + 1
            F += [(A, D, E), (A, E, B), (K + A, K + E, K + D), (K + A, K + B, K + E)]
        a, b = k * m + m - 1, j * m + m - 1
        F += [(a, K + a, K + b), (a, K + b, b)]
    return _outward(V, F)


def over_head(z0):
    """the film over the handle's head and in under it; z0 = the top of the grip"""
    f = z0 + N["shaft"]
    return [(0, f + N["flare"] + N["head"] + .3), (9.6, f + N["flare"] + N["head"] + .3), (12.3, f + N["flare"] + 2.4), (12.3, f + N["flare"]), (6.9, f), (6.9, z0 + N["up"])]


def sheet_path(z0, free=False):
    """z0: the top of the grip, seen from the cut edge (0 = level). free: the edge is not folded back yet"""
    inn = over_head(z0)
    (r, z), e = inn[-1], (R - 1.0, 0.0)
    sag = 3.0 if z0 > -30 else 1.0
    mid = [(r + (e[0] - r) * t, z + (e[1] - z) * t - (sag if z > 0 else -sag) * math.sin(math.pi * t) * .8) for t in (.2, .4, .6, .8)]
    if free:
        return inn + mid + [e, (R + 2, -1.6), (R + 9, -.5), (R + 20, 5), (R + 32, 16), (R + 44, 34), (R + 52, 60)]
    return inn + mid + [e, (R + 0.4, -1.4), (R + 2.1, -.4), (R + 2.2, 100)]


def wavy(s, q, n=9, amp=.12, s0=72):
    k = max(0.0, s - s0) * amp
    return k * math.cos(n * q + .5) * .5, k * math.cos(n * q + .5) * .8


DOWN = -2 * N["up"]                       # pulled down until the sheet is tight: the film leaves the shaft as far below the edge as it was above
P.add("sheet_in", lambda: film(sheet_path(0), folded=True), FILM, id=None, label="sheet")
P.add("sheet_down", lambda: film(sheet_path(DOWN), folded=True), FILM, id=None, label="sheet")
P.add("sheet_loose", lambda: film(sheet_path(0, True), ruffle=wavy), FILM, id=None, label="sheet")
P.add("sheet_skirt", lambda: film([(r, z + N["grip"]) for r, z in over_head(0)] + [(9, 30), (14, 21), (22, 12), (33, 5.5), (46, 2.6), (120, 2.0)], ruffle=lambda s, q: wavy(s, q, 8, .07, 45)), FILM, id=None, label="sheet")
P.add("sheet_flat", lambda: C.block(N["sheet"], N["sheet"], .5), FILM, id=None, label="sheet")


def _film_tape():
    """tape along the whole edge of the folded-back film: it follows the square's four corners"""
    n, w, r0, r1 = 96, 7.0, R + 2.5, R + 3.0
    s0 = sum(math.dist(a, b) for a, b in zip(sheet_path(0), sheet_path(0)[1:-1]))
    V = []
    for k in range(n):
        q = 2 * math.pi * k / n
        h = reach(q, True) - s0
        for r, z in ((r1, h - w), (r1, h + w), (r0, h + w), (r0, h - w)):
            V.append((r * math.cos(q), r * math.sin(q), z))
    F = []
    for k in range(n):
        j = (k + 1) % n
        for i in range(4):
            a, b, c, d = 4 * k + i, 4 * k + (i + 1) % 4, 4 * j + i, 4 * j + (i + 1) % 4
            F += [(a, c, d), (a, d, b)]
    return _outward(V, F)


P.add("film_tape", lambda: _film_tape(), CLEAR, id=None)
# ---------------------------------------------------------------- the device, upright or turned over
class Set:
    """puts the device into a scene. flip: the bottle is upside down, its cut edge at the top"""

    def __init__(self, sc, at=(0, 0, 0), flip=False):
        self.sc, self.o, self.flip = sc, np.array(at, float), flip

    def w(self, p):
        x, y, z = p
        return tuple(self.o + (np.array([x, -y, -z]) if self.flip else np.array([x, y, z])))

    def put(self, name, z=0.0, x=0.0, **k):
        return self.sc.put(name, at=self.w((x, 0, z)), tilt=[("x", 180)] if self.flip else [], **k)

    def bottle(self):
        self.put("bottle", see=True)
        self.put("edge_tape")

    def pipe(self, lungs="flat", z=None):
        z = -N["seat"] if z is None else z
        a = self.put("windpipe", z)
        for q, s in (("l", -1), ("r", 1)):
            if lungs:
                self.put(f"lung_{lungs}_{q}", z)
                self.put("lung_band", z + 3.6, s * N["off"])
        return a

    def nut(self, z=RIM):
        return self.put("nut", z)

    def handle(self, z0=0.0, sheet=None, closed=True):
        """z0: the top of the grip from the cut edge"""
        h = self.put("handle", CUT + z0 - N["grip"])
        if sheet:
            self.put(sheet, CUT, see=True)
            self.put("head_band", CUT + z0 + N["shaft"] - 5.3)
        if closed:
            self.put("sheet_band", CUT + 12)
            self.put("film_tape", CUT, see=True)
        return h

    def all(self, down=False, lungs="flat"):
        self.bottle()
        self.pipe(lungs)
        self.nut()
        return self.handle(DOWN if down else 0.0, "sheet_down" if down else "sheet_in")


ALL = ["windpipe", "nut", "handle"]


def q_box(pic, fr, pts, size=11):
    """a white cover with a question mark over the lungs: the answer stays hidden"""
    xy = [fr.w(p) for p in pts]
    x0, x1, y0, y1 = min(a[0] for a in xy), max(a[0] for a in xy), min(a[1] for a in xy), max(a[1] for a in xy)
    pic.add(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>',
            C.text((x0 + x1) / 2, (y0 + y1) / 2 + size * .36, "?", size, weight=900))


LUNGS_BOX = [(x, 0, z) for x in (-31, 31) for z in (-39, -93)]


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    S = Set(sc)
    S.all()
    pic = C.Picture("hero", "The finished bottle, held by the neck by a grown-up's hand. Two flat pink lungs hang inside it from a blue windpipe with a yellow nut. A film sheet closes the bottom. A child's hand holds the purple handle under it.",
                    size=(182, 71), page=1, kind="cover", state=ALL, shows_answer=False, hides="the lungs hang flat; the handle is in its starting place")
    fr = pic.scene(sc, UP, crop=((40, 0, -63), 278))
    x, y = fr.w((-14, 0, 6))
    pic.add(C.hand(x, y, 1.0, 172, "flat", cuff=C.GROWN))
    x, y = fr.w((17, 0, CUT - 3))
    pic.add(C.hand(x, y, 1.0, -14, "pinch"))
    z = C.Scene(P)
    Z = Set(z)
    Z.bottle(), Z.pipe(), Z.nut()
    zf = pic.zoom(fr, (0, 0, RIM + 9), 25, (147, 23.5), 21, sc=z, view=(48, 0), ring=False)
    pic.pointer(zf, 147, 49, "hole at the top", (1, -4.6, N["pipe"] - N["seat"]))
    pic.pointer(fr, 108, 34, "windpipe", (5, -7, -24))
    pic.pointer(fr, 30, 34, "two lungs", (-N["off"], -2.5, -62))
    pic.pointer(fr, 109, 50, "bottle", (R, 0, -80))
    pic.pointer(fr, 30, 50, "film sheet", (-R - 2, 0, CUT + 24))
    pic.pointer(fr, 30, 65, "handle", (-14, -11.5, CUT - 3.2))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("windpipe", at=(-54, 0, 0))
    b = sc.put("handle", at=(56, 0, 0))
    c = sc.put("nut", at=(2, 0, 0))
    pic = C.Picture("parts", "The printed parts: one windpipe, one nut and one handle.", size=(98, 48), page=1, kind="bom", state=ALL, new=[], shows_answer=False)
    fr = pic.scene(sc, (24, 0), room=(1, 2, 8.5, 2))
    for it, s in ((a, "windpipe ×1"), (c, "nut ×1"), (b, "handle ×1")):
        x = fr.w(it.pt((0, 0, 0)))[0]
        pic.add(C.boxed(x, 42.6, s))
    return pic


# ---------------------------------------------------------------- page 2: the grown-up
def adult_cut():
    sc = C.Scene(P)
    t = [("y", 90)]
    sc.put("whole_bottle", tilt=t, see=True)
    sc.put("line_tape", tilt=t)
    pic = C.Picture("adult-cut", "The whole bottle, lying down. Tape goes round it. The cut line is 15 cm from the ring under the thread.", size=(82, 26.5), page=2, kind="inset", state=[], shows_answer=False, hides="no result")
    fr = pic.scene(sc, (8, 0), room=(1, 1, 7.5, 1))
    a, b = fr.w((0, 0, -16.5)), fr.w((CUT, 0, -R))
    y = 22.2
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}V{y + 1.5}M{b[0]:.2f},{b[1]:.2f}V{y + 1.5}" stroke="{C.INK}" stroke-width="0.25"/>', C.dim(b[0], y, a[0], y, "15 cm"))
    p, q = fr.w((CUT, 0, R + 1.4)), fr.w((CUT, 0, -R - 1.4))
    pic.add(f'<path d="M{p[0]:.2f},{p[1] - 1.6:.2f}V{q[1] + 1.4:.2f}" stroke="#ffffff" stroke-width="1.3"/><path d="M{p[0]:.2f},{p[1] - 1.6:.2f}V{q[1] + 1.4:.2f}" stroke="{C.INK}" stroke-width="0.7" stroke-dasharray="1.6 1"/>')
    pic.pointer(fr, 72, 5, "ring", (.6, 0, 15.2))
    pic.pointer(fr, 40, 10, "cut here", (CUT, -R - 1.4, 2))
    return pic


def adult_tape():
    sc = C.Scene(P)
    S = Set(sc, flip=True)
    S.bottle()
    pic = C.Picture("adult-tape", "The cut end of the bottle, seen from above. Tape is folded over the whole edge, outside and inside.", size=(82, 23.5), page=2, kind="inset", state=[], shows_answer=False, hides="no result")
    fr = pic.scene(sc, (34, 0), crop=((0, 0, 143), 72))
    pic.pointer(fr, 12, 6, "inside", (-22, 23, 145))
    pic.pointer(fr, 12, 17.5, "outside", (-22, -26.2, 145))
    return pic


def adult_film():
    """flat: the bag 22 x 32 cm, to scale"""
    pic = C.Picture("adult-film", "The food bag, lying flat with its bottom seam at the bottom. Two corners of 9 cm by 9 cm are cut off for the lungs. Above them a single square of 20 cm by 20 cm is cut from one side.",
                    size=(82, 58), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="no result")
    k = 0.147
    w, h = 220 * k, 320 * k
    x, y = 9.0, 4.0
    X, Y = lambda a: x + a * k, lambda b: y + h - b * k
    st = f'stroke="{C.INK}" stroke-width="0.5" stroke-linejoin="round"'
    da = f'stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.1"'
    pic.add(f'<path d="M{X(0)},{Y(0)}H{X(220)}V{Y(320)}H{X(0)}Z" fill="#e6f1ef" {st}/>',
            f'<path d="M{X(0)},{Y(0)}H{X(90)}L{X(0)},{Y(90)}Z" fill="{LUNG}" {da}/><path d="M{X(220)},{Y(0)}H{X(130)}L{X(220)},{Y(90)}Z" fill="{LUNG}" {da}/>',
            f'<path d="M{X(10)},{Y(105)}H{X(210)}V{Y(305)}H{X(10)}Z" fill="#a9d6cd" {da}/>',
            f'<path d="M{X(0)},{Y(0)}H{X(220)}" stroke="{C.INK}" stroke-width="1.3"/>')
    pic.add(C.text(X(110), Y(225), "sheet", 5), C.text(X(110), Y(195), "one layer only"), C.dim(X(10), Y(145), X(210), Y(145), "20 cm"))
    pic.add(C.leader(X(110), Y(68), X(38), Y(26)), C.leader(X(110), Y(68), X(182), Y(26)), C.boxed(X(110), Y(68), "2 lungs"))
    pic.add(C.dim(X(0), Y(0) + 4.2, X(90), Y(0) + 4.2, "9 cm"), C.dim(X(220) + 4, Y(0), X(220) + 4, Y(90), ""), C.label(X(220) + 6, Y(45) + 1.3, "9 cm", anchor="start"))
    pic.add(C.dim(X(220) + 4, Y(105), X(220) + 4, Y(305), ""), C.label(X(220) + 6, Y(205) + 1.3, "20 cm", anchor="start"))
    pic.add(C.leader(X(220) + 9, Y(0) + 3.2, X(196), Y(0)), C.label(X(220) + 9, Y(0) + 4.6, "bottom seam", anchor="start"))
    return pic


def adult_apart():
    sc = C.Scene(P)
    S = Set(sc, flip=True)
    S.bottle()
    S.nut(RIM + 34)
    S.pipe("flop", CUT - 40)
    pic = C.Picture("adult-apart", "Taking it apart: the bottle is upside down. The nut comes off below, and the windpipe comes out at the open end above, with its two lungs and their rubber bands still on.", size=(82, 50), page=3, kind="inset", state=["windpipe", "nut"], shows_answer=False, hides="the lungs are limp")
    fr = pic.scene(sc, VIEW, region=(-80, -72, 80, 212), room=(0, 0, 0, 0))
    a, b = fr.w((46, 0, 170)), fr.w((46, 0, 205))
    pic.arrow(fr, a, b, "windpipe (comes out)", tip=b)
    a, b = fr.w((-30, 0, -28)), fr.w((-30, 0, -64))
    pic.arrow(fr, a, b, "nut (comes off)", tip=b)
    pic.pointer(fr, 17.4, 18.5, "2nd: windpipe", S.w((-2.5, 7.4, CUT - 40 + 68)))
    pic.pointer(fr, 66, 45, "1st: nut", (16, -8, -58))
    return pic


# ---------------------------------------------------------------- page 4: build
B = (84, 34.5)


def step1():
    """a film corner pulled open: a bag with an oval mouth"""
    pic = C.Picture("step-1", "Step 1: two child's hands pull a film corner open. Its mouth is round now, and its closed point hangs down.", size=B, page=4, kind="build", step=1,
                    state=[], drawn=[], no_new_parts_reason="only a film corner", shows_answer=False, hides="nothing: no result yet")
    I = C.INK
    # left: flat triangle; right: open pocket
    pic.add(f'<path d="M3,8H37L20,25Z" fill="{LUNG}" stroke="{I}" stroke-width="0.5" stroke-linejoin="round"/>', C.text(20, 31, "flat corner"))
    pic.arrow(None, (33, 24), (48, 24), "film corner, opened")
    # one scale: a 9 cm corner is 127 mm across its cut and 64 mm deep; open, its mouth is 127 x 2 / pi = 81 mm wide and it is no deeper
    k = 34 / (N["leg"] * math.sqrt(2))
    a, dp, x, y = N["leg"] * math.sqrt(2) / math.pi * k, 60 * k, 61.0, 9.0
    pic.add(f'<path d="M{x - a:.2f},{y}Q{x - a * .75:.2f},{y + dp * .62:.2f} {x},{y + dp:.2f}Q{x + a * .75:.2f},{y + dp * .62:.2f} {x + a:.2f},{y}Z" fill="{LUNG}" stroke="{I}" stroke-width="0.5" stroke-linejoin="round"/>',
            f'<path d="M{x - 6},{y + 6}Q{x - 4.5},{y + 9} {x - 1.4},{y + 12.5}M{x + 6},{y + 6}Q{x + 4.2},{y + 9} {x + 1.8},{y + 11.5}" fill="none" stroke="{I}" stroke-width="0.25"/>',
            f'<ellipse cx="{x}" cy="{y}" rx="{a:.2f}" ry="4.2" fill="#f9d6d1" stroke="{I}" stroke-width="0.5"/>')
    pic.add(C.hand(x - a + .8, y + 1, .6, 192, "pinch"), C.hand(x + a - .8, y + 1, .6, -12, "pinch"))
    return pic


def step2():
    sc = C.Scene(P)
    a = sc.put("windpipe")
    sc.put("lung_flat_l"), sc.put("lung_band", at=(-N["off"], 0, 3.6))
    r = sc.put("lung_flat_r", at=(0, 0, -34))
    pic = C.Picture("step-2", "Step 2: the windpipe, held at its thread. One lung hangs on the left branch, tied with a rubber band. The second goes up over the right branch. The round close-up shows the band above the little rim.", size=B, page=4, kind="build", step=2,
                    state=["windpipe"], new=[("windpipe", 1)], chips_at="right", shows_answer=False, hides="the lungs hang flat")
    fr = pic.scene(sc, VIEW, crop=((-14, 0, 13), 122))
    pic.arrow(fr, (N["off"] + 13, 0, -36), (N["off"] + 13, 0, 1), "windpipe.branch_right")
    x, y = fr.w((-5, 0, 60))
    pic.add(C.hand(x, y - .5, .8, 172, "pinch"))
    z = C.Scene(P)
    zw = z.put("windpipe")
    z.put("lung_flat_l", see=True), z.put("lung_band", at=(-N["off"], 0, 3.6))
    zf = pic.zoom(fr, (-N["off"] - 1, -6, 4.5), 12, (16, 21), 15, sc=z, view=VIEW)
    pic.pointer(zf, 19, 30.4, "little rim", (-N["off"] + 3, -5.8, .8))
    pic.pointer(zf, 9, 5, "band", (-N["off"] - 3, -7, 6))
    return pic


def _flip():
    sc = C.Scene(P)
    S = Set(sc, flip=True)
    S.bottle()
    return sc, S


def step3():
    sc, S = _flip()
    S.pipe("flop", CUT - 71)
    pic = C.Picture("step-3", "Step 3: the bottle is upside down. A grown-up's hand holds it just under the taped end. The windpipe, with its thread first, goes down into the open end. The round close-up shows the thread sticking out of the neck below.", size=B, page=4, kind="build", step=3,
                    state=["windpipe"], new=[], no_new_parts_reason="the windpipe with its lungs from step 2", shows_answer=False, hides="the lungs are limp")
    fr = pic.scene(sc, VIEW, crop=((26, 0, 168), 136))
    pic.arrow(fr, (0, 0, 142), (0, 0, 118), "bottle, inside (the windpipe slides down)")
    x, y = fr.w((-32, 0, 128))
    pic.add(C.hand(x, y, .95, 180, "flat", cuff=C.GROWN))
    z = C.Scene(P)
    Z = Set(z, flip=True)
    Z.bottle(), Z.pipe("tuck")
    zf = pic.zoom(None, Z.w((0, 0, 1)), 46, (63, 17.6), 16.5, sc=z, view=VIEW, ring=False)
    pic.pointer(zf, 76, 29, "neck", Z.w((12, 3, 10)))
    pic.pointer(zf, 51.6, 30.4, "thread", Z.w((.5, 7.9, 30)))
    return pic


def step4():
    sc, S = _flip()
    S.pipe("tuck")
    S.nut()
    pic = C.Picture("step-4", "Step 4: the bottle is still upside down. One child's hand holds the end of the thread, which comes out below the nut. The other hand turns the nut until it sits snug on the bottle's neck.", size=B, page=4, kind="build", step=4,
                    state=["windpipe", "nut"], new=[("nut", 1)], shows_answer=False, hides="the lungs are limp")
    return pic, sc, S


def _step4():
    pic, sc, S = step4()
    fr = pic.scene(sc, VIEW, crop=(S.w((4, 0, 26)), 66))
    c = S.w((0, 0, RIM + 5))
    pic.turn(fr, c, 25, 235, 330, "nut", at=None)
    x, y = fr.w((-17, 0, c[2]))
    pic.add(C.hand(x, y, .95, 176, "pinch"))
    end = S.w((0, 0, N["pipe"] - N["seat"] - 3))
    x, y = fr.w((5, 0, end[2] - 4.5))
    pic.add(C.hand(x, y, .95, -28, "pinch"))
    pic.pointer(fr, 71, 13, "nut", (15.5, -8.5, c[2] + 2.5))
    pic.pointer(fr, 71, 4.5, "neck", S.w((12.1, -3, 10)))
    pic.pointer(fr, 17, 30.2, "hold here", (-4, -6.2, end[2]))
    return pic


def step5():
    sc = C.Scene(P)
    h = sc.put("handle")
    sc.put("sheet_skirt", see=True)
    sc.put("head_band", at=(0, 0, N["grip"] + N["shaft"] - 5.3))
    pic = C.Picture("step-5", "Step 5: the handle stands on its grip. The middle of the film sheet lies on its head. A rubber band holds the film right under the head. The rest of the sheet hangs down all round.", size=B, page=4, kind="build", step=5,
                    state=["handle"], new=[("handle", 1)], shows_answer=False, hides="nothing: no result yet")
    fr = pic.scene(sc, (20, 0), room=(0, 0, 0, 0), crop=((8, 0, 22), 88))
    top = h.feat("band")
    pic.turn(fr, (0, 0, top[2]), 19, 200, 340, "handle.band (the rubber band goes round)")
    pic.pointer(fr, 71, 7, "head", h.pt((8, -9.2, N["hand"] - 3.6)))
    pic.pointer(fr, 71, 17, "band", (7.5, -4.5, top[2]))
    pic.pointer(fr, 13, 14, "sheet", (-30, -20, 7))
    return pic


def step6():
    pic = C.Picture("step-6", "Step 6, left: the bottle is upside down. The handle with the sheet is pushed in head first until the top of its grip is level with the taped edge. Right: the sheet is folded down over the outside, with a rubber band and tape all the way round.",
                    size=B, page=4, kind="build", step=6, state=["handle"], new=[], no_new_parts_reason="the handle with its sheet from step 5; the bottle with windpipe and nut from step 4", shows_answer=False, hides="the lungs are limp")
    for i, closed in enumerate((False, True)):
        sc, S = _flip()
        S.pipe("tuck"), S.nut()
        S.handle(0, "sheet_in" if closed else "sheet_loose", closed)
        box = (0.5 + 41.5 * i, 0.5, 41.5, 33.5)
        P2 = C.Proj(sc, VIEW)
        x, y = P2.p(S.w((0, 0, CUT + 22)))
        kx = 66
        fr = C.Frame(P2, (x - kx, y - kx * box[3] / box[2], x + kx, y + kx * box[3] / box[2]), box)
        pic.parts = P
        pic.under.append(fr.draw(crop=True))
        pic.frames.append(fr)
        if not closed:
            a = fr.w(S.w((0, -4, CUT - 6)))
            pic.arrow(fr, (a[0], a[1] - 10), S.w((0, 0, CUT - 6)), "handle.grip (push in)")
        else:
            pic.pointer(fr, 50, 30.6, "tape", S.w((-24, 25.9, CUT + 33.5)))
            pic.pointer(fr, 75, 30.4, "band", S.w((22, 28.5, CUT + 14)))
    pic.add(f'<path d="M42,0.5V34" stroke="{C.INK}" stroke-width="0.45"/>')
    pic.add(C.boxed(5, 5, "a"), C.boxed(46.8, 5, "b"))
    return pic


# ---------------------------------------------------------------- page 5: guess and try
def guess(letter):
    """drawn alike: the bottle with the handle pulled down; the lungs as a dashed guess"""
    names = {"a": "Guess A: the lungs are pressed flat and thin, and air goes out at the top.", "b": "Guess B: the lungs are fat, a dashed outline, and air comes in at the top.",
             "c": "Guess C: the lungs stay as they are. No air moves."}
    sc = C.Scene(P)
    S = Set(sc)
    S.bottle(), S.pipe(None), S.nut()
    kind = {"a": "thin", "b": "fat", "c": "flat"}[letter]
    for q, s in (("l", -1), ("r", 1)):
        S.put(f"lung_{kind}_{q}", -N["seat"], ghost=True), S.put("lung_band", -N["seat"] + 3.6, s * N["off"])
    pic = C.Picture("guess-" + letter, names[letter], size=(57, 30), page=5, kind="guess", state=["windpipe", "nut"], shows_answer=False, hides="three guesses, drawn alike, as dashed outlines")
    fr = pic.scene(sc, VIEW, crop=((0, 0, -26), 136))
    x, y = fr.w((0, 0, N["pipe"] - N["seat"]))
    if letter == "a":
        pic.add(C.arrow(x + 9, y + 4.4, x + 9, y - 3))
    if letter == "b":
        pic.add(C.arrow(x + 9, y - 3, x + 9, y + 4.4))
    if letter != "c":
        pic.add(C.label(x + 12, y + 2, "air", anchor="start"))
    return pic


T = (57, 54)


def _try(name, n, alt, down, **k):
    sc = C.Scene(P)
    S = Set(sc)
    h = S.all(down)
    pic = C.Picture(name, alt, size=T, page=5, kind="try", step=n, state=ALL, new=[], shows_answer=False, no_new_parts_reason="the same bottle", **k)
    fr = pic.scene(sc, UP, crop=((0, 0, -95), 152))
    x, y = fr.w((-13, 0, 5))
    pic.add(C.hand(x, y, .85, 176, "flat", cuff=C.GROWN))
    return pic, fr, S, h


def step7():
    pic, fr, S, h = _try("step-7", 7, "Step 7: the bottle is the right way up. A grown-up's hand holds it by the neck. The handle's grip is level with the taped edge. The lungs hang down flat.", False, hides="the lungs hang flat: nobody has pulled yet")
    pic.add(C.tick(48, 9, 7))
    pic.pointer(fr, 47, 16, "neck", (12, -3, 5))
    pic.pointer(fr, 11, 49.5, "level", (-R - 1, -9, CUT - .4))
    pic.pointer(fr, 45, 49.5, "handle", (13, -12, CUT - 3))
    return pic


def step8():
    pic, fr, S, h = _try("step-8", 8, "Step 8: a child's hand pulls the handle down until the sheet is tight. A question mark covers the lungs.", True, hides="a question mark covers the lungs")
    q_box(pic, fr, LUNGS_BOX)
    x, y = fr.w(h.pt((16, 0, 3)))
    pic.add(C.hand(x, y, .92, -12, "pinch"))
    a, b = fr.w((-26, 0, CUT - 18)), fr.w((-26, 0, CUT - 66))
    pic.arrow(fr, a, b, "handle.grip (pulled down)", tip=b)
    pic.add(C.boxed(11.5, 50, "1 second"))
    return pic


def step9():
    pic, fr, S, h = _try("step-9", 9, "Step 9: a child's hand pushes the handle back up until its grip is level with the edge. A question mark covers the lungs. Five times down and up.", False, hides="a question mark covers the lungs")
    q_box(pic, fr, LUNGS_BOX)
    x, y = fr.w(h.pt((16, 0, 3)))
    pic.add(C.hand(x, y, .92, -12, "pinch"))
    a, b = fr.w((-26, 0, CUT - 62)), fr.w((-26, 0, CUT - 12))
    pic.arrow(fr, a, b, "handle.grip (pushed up)", tip=b)
    pic.add(C.boxed(10.5, 47, "5 times"))
    return pic


def _child(cx, k=1.0, x_ray=False):
    """a child from the front, head to belly, flat; (cx, 0) is the top of the head, k = scale"""
    I, s = C.INK, 0.5 / k
    sk = f'stroke="{I}" stroke-width="{s}" stroke-linejoin="round"'
    o = f'<g transform="translate({cx},0) scale({k})">'
    o += f'<path d="M-3.4,16V22H3.4V16Z" fill="{C.SKIN_CHILD}" {sk}/>'
    o += f'<path d="M-3.4,20.5Q-14,22 -16.5,27L-19,58H19L16.5,27Q14,22 3.4,20.5Q0,23.5 -3.4,20.5Z" fill="{C.CHILD}" {sk}/>'
    o += f'<ellipse cx="0" cy="10" rx="7.4" ry="8.6" fill="{C.SKIN_CHILD}" {sk}/><path d="M-7.6,9Q-8,0 0,0Q8,0 7.6,9Q4,4.6 -1,5Q-5,5.4 -7.6,9Z" fill="#4a3528" {sk}/>'
    o += f'<circle cx="-2.7" cy="10.4" r=".8" fill="{I}"/><circle cx="2.7" cy="10.4" r=".8" fill="{I}"/><path d="M-2.4,14.2Q0,16 2.4,14.2" fill="none" stroke="{I}" stroke-width="{s}" stroke-linecap="round"/>'
    return o, sk


def step10():
    pic = C.Picture("step-10", "Step 10: a child stands with one hand flat on the belly.", size=(57, 32), page=5, kind="try", step=10, state=[], drawn=[], no_new_parts_reason="only your own body", shows_answer=False, hides="no lungs are drawn")
    o, sk = _child(28.5, .82)
    o = o.replace("L-19,58H19L", "L-18,58H18L")
    o += "</g>"
    I = C.INK
    arm = f'<path d="M42,22Q50,31 43.5,34.5L36,34.8" fill="none" stroke="{I}" stroke-width="6.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M42,22Q50,31 43.5,34.5L36,34.8" fill="none" stroke="{C.CHILD}" stroke-width="5.7" stroke-linejoin="round" stroke-linecap="round"/>'
    pic.add(f'<g transform="translate(6.3,.8) scale(.78)">{o}{arm}<g transform="translate(0,71.1) scale(1,-1)">{C.hand(24.5, 36.3, .62, 0, "flat")}</g></g>')
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Left: the handle is up and both lungs hang flat. Right: the handle is pulled down, air has come in at the top and both lungs are fat.", size=(90, 41), page=6, kind="science", state=ALL, shows_answer=True)
    pic.parts = P
    for i, down in enumerate((False, True)):
        sc = C.Scene(P)
        S = Set(sc)
        S.all(down, "fat" if down else "flat")
        box = (0.5 + 44.5 * i, .5, 44.5, 40)
        P2 = C.Proj(sc, UP)
        x, y = P2.p((-26, 0, -80))
        kx = 172
        fr = C.Frame(P2, (x - kx, y - kx * box[3] / box[2], x + kx, y + kx * box[3] / box[2]), box)
        pic.under.append(fr.draw(crop=True))
        pic.frames.append(fr)
        if down:
            a = fr.w((0, 0, N["pipe"] - N["seat"]))
            pic.arrow(fr, (a[0], a[1] - 6.4), (0, 0, N["pipe"] - N["seat"]), "windpipe.hole (air comes in)", short=.8)
            pic.add(C.label(a[0] + 3, a[1] - 1.5, "air", anchor="start"))
            p, q = fr.w((26, 0, CUT - 16)), fr.w((26, 0, CUT - 66))
            pic.arrow(fr, p, q, "handle.grip (pulled down)", tip=q)
        t = "down: fat" if down else "up: flat"
        pic.add(C.boxed(box[0] + 11.6, 36, t))
    pic.add(f'<path d="M45,0.5V40.5" stroke="{C.INK}" stroke-width="0.45"/>')
    return pic


def science():
    """a child's chest: the diaphragm moves down, the lungs fill"""
    pic = C.Picture("science", "Inside a child's chest: a windpipe goes to two big lungs. Under them lies the diaphragm, a thin wide muscle. An arrow shows that it moves down when the child breathes in.", size=(66, 47), page=6, kind="science", state=[], drawn=[], shows_answer=True)
    o, sk = _child(22, 1.0)
    I = C.INK
    o += f'<path d="M-1.4,19H1.4V29L6.5,33L5,35L0,31.6L-5,35L-6.5,33L-1.4,29Z" fill="{C.SKY}" {sk}/>'
    for s in (-1, 1):
        o += f'<path d="M{3.4 * s},34.4Q{3 * s},27 {6.5 * s},25.4Q{12 * s},26 {13.6 * s},36Q{14.4 * s},42 {14.2 * s},46.4Q{8 * s},43 {3 * s},43.6Q{3.8 * s},39 {3.4 * s},34.4Z" fill="{LUNG}" {sk}/>'
    o += f'<path d="M-15.4,49.2Q0,41.2 15.4,49.2" fill="none" stroke="{I}" stroke-width="2.4" stroke-linecap="round"/><path d="M-15.4,49.2Q0,41.2 15.4,49.2" fill="none" stroke="{FILM}" stroke-width="1.5" stroke-linecap="round"/></g>'
    pic.add(f'<g transform="translate(0,-5)">{o}</g>')
    pic.arrow(None, (22, 39.4), (22, 45.6), "diaphragm (moves down)")
    pic.add(C.leader(53, 14, 22.6, 19), C.boxed(53, 14, "windpipe"), C.leader(54, 27, 32, 31.6), C.boxed(54, 27, "lung"), C.leader(53, 38, 34.6, 42.7), C.boxed(52.8, 37, "diaphragm"))
    return pic


def thumb_hand(x, y, s, cuff=C.CHILD, skin=C.SKIN_CHILD):
    """a fist above (x, y), its thumb pressed straight down on that point; the arm goes off up to the right"""
    I, lw = C.INK, 0.42 / s
    st = f'stroke="{I}" stroke-width="{lw:.2f}" stroke-linejoin="round" stroke-linecap="round"'
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">'
    o += f'<g transform="rotate(-6 6 -9)"><rect x="15.5" y="-13.6" width="5.4" height="9" rx="1.2" fill="{cuff}" {st}/><rect x="11" y="-12.6" width="6" height="7" fill="{skin}" {st}/></g>'
    o += f'<rect x="2.2" y="-15.6" width="12" height="11.6" rx="3.6" fill="{skin}" {st}/>'
    for k in range(3):                    # the curled fingers
        o += f'<path d="M7.4,{-12.7 + 2.9 * k:.1f}H13.4" {st} fill="none"/>'
    o += f'<path d="M-2.1,-1.9Q-2.1,0 0,0Q2.1,0 2.1,-1.9L2.5,-6.4Q6.6,-8 6.2,-11.4Q5.6,-14.6 1.6,-14Q-2.6,-13 -2.5,-7.4Z" fill="{skin}" {st}/>'
    o += f'<path d="M-1.2,-1.6Q-1.2,-3.9 0,-3.9Q1.2,-3.9 1.2,-1.6" fill="#ffffff" fill-opacity=".55" {st}/></g>'
    return o


def thumb():
    sc = C.Scene(P)
    S = Set(sc)
    h = S.all(True, "flat")
    pic = C.Picture("thumb", "9 to 12: a grown-up's hand holds the neck. A child's thumb lies on the hole of the windpipe. The other hand pulls the handle down gently. A question mark covers the lungs.", size=(50, 42), page=6, kind="try", state=ALL, shows_answer=False, hides="a question mark covers the lungs")
    fr = pic.scene(sc, UP, crop=((0, 0, -58), 216))
    x, y = fr.w((-13, 0, 5))
    pic.add(C.hand(x, y, .56, 176, "flat", cuff=C.GROWN))
    q_box(pic, fr, LUNGS_BOX, 7)
    x, y = fr.w((0, 0, N["pipe"] - N["seat"]))
    pic.add(thumb_hand(x, y + .3, .6))
    x, y = fr.w(h.pt((16, 0, 3)))
    pic.add(C.hand(x, y, .58, -12, "pinch"))
    a, b = fr.w((-36, 0, CUT - 18)), fr.w((-36, 0, CUT - 66))
    pic.arrow(fr, a, b, "handle.grip (pulled down gently)", tip=b)
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-cut": adult_cut, "adult-tape": adult_tape, "adult-film": adult_film, "adult-apart": adult_apart, "step-1": step1, "step-2": step2, "step-3": step3,
        "step-4": _step4, "step-5": step5, "step-6": step6, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-7": step7, "step-8": step8,
        "step-9": step9, "step-10": step10, "answer": answer, "science": science, "thumb": thumb}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
