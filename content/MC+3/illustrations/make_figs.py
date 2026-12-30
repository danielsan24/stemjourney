#!/usr/bin/env python3
"""The pictures of the card MC+3 "The Screw That Turns a Wheel", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MC+3/illustrations/make_figs.py [name ...]
Posing: `t` = degrees the disc has turned clockwise, seen from the child, from the start (hollow at the top, arrow on the
triangle). The wheel follows by t / 12, clockwise from above. Before page 6 no picture shows what the disc does in the twist test.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (38, -28)                          # the one viewpoint of every step: the child's side, disc in front
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MC+3")
M = P.cad("experiments/MC+3/cad/mc_plus_3.py")
I = P.num("nums", lambda: dict(
    cd=M.CD, az=M.AXIS_Z, zm=M.Z_MID, start=M.START, wz=M.WHEEL_Z - M.WHEEL_LIFT, kt=M.KNOB_TOP, dr=M.DISC_R, dt=M.DISC_T, bt=M.BASE_T,
    hol=[M.HOLLOW_AT * math.cos(math.radians(M.HOLLOW_DIR)), M.HOLLOW_AT * math.sin(math.radians(M.HOLLOW_DIR))], hat=M.HOLLOW_AT, hd=M.HOLLOW_DEPTH,
    rp=M.M.RP, tip=M.M.RW_TIP, kl=M.KNOB_L, kw=M.KNOB_W, wt=M.WHEEL_T, box=[M.BX0, M.BX1, M.BY0, M.BY1], sx=M.SX, sz=M.SZ, ind=M.IN_D,
    ya=M.Y_A, yb=M.Y_B, bear=M.BEAR_T, tri=M.TRI, sl=M.SCREW_L, pr=M.POST_R, ut=M.TUBE_TOP))
DEV = "device, start position"
FEAT = dict(P._feat[DEV])



class DrawnScrew:
    """the CAD's screw with a clean mesh for drawing: the CAD's own ends, and between them the same thread, computed from the CAD's own
    flank lines on a grid that follows the thread (the CAD's twisted surface gives thousands of stray lines). check() compares both."""

    N_TURN = 32

    def thread(self):
        """(points, triangles) of the side between Z_CONE and Z_THREAD"""
        m, tau = M.M, 2 * math.pi
        a = lambda s: -tau * s / m.P
        rs = lambda k: [m.RW_ROOT + (m.RW_TIP - m.RW_ROOT) * i / k for i in range(k + 1)]
        prof = [(a(m.flank_up(r)), r) for r in rs(6)]                      # about one point every 10 degrees round the screw
        a0, a1 = prof[-1][0], a(m.flank_down(m.RW_TIP))
        k = max(2, round((a1 - a0) / 0.18))
        prof += [(a0 + (a1 - a0) * i / k, m.RW_TIP) for i in range(1, k)] + [(a(m.flank_down(r)), r) for r in reversed(rs(17))]
        b0, b1 = prof[-1][0], prof[0][0] + tau
        k = max(2, round((b1 - b0) / 0.18))
        prof += [(b0 + (b1 - b0) * i / k, m.RW_ROOT) for i in range(1, k)]
        grow = m.RW_TIP + 1 - M.JR_A
        env = [(M.Z_CONE, M.JR_A), (M.Z_CONE + M.UP * grow, M.JR_A + grow), (M.Z_THREAD - 3, M.JR_A + grow), (M.Z_THREAD, m.RW_ROOT - 0.5)]

        def lim(z):
            for (z0, r0), (z1, r1) in zip(env, env[1:]):
                if z <= z1:
                    return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        n = round((M.Z_THREAD - M.Z_CONE) / m.P * self.N_TURN)
        k = len(prof)
        V, F = [], []
        for j in range(n + 1):
            z = M.Z_CONE + (M.Z_THREAD - M.Z_CONE) * j / n
            for t, r in prof:
                r, t = min(r, lim(z)), t + tau * z / m.P
                V.append((r * math.cos(t), r * math.sin(t), z))
        for j in range(n):
            for i in range(k):
                p, q = j * k + i, j * k + (i + 1) % k
                F += [(p, q, p + k), (q, q + k, p + k)]
        return V, F

    def tessellate(self, tol, ang):
        from build123d import Align, Box, Pos, Vector
        s = M.screw()
        A = (Align.CENTER, Align.CENTER, Align.MIN)
        V, F = self.thread()
        for lo, hi in ((-1, M.Z_CONE), (M.Z_THREAD, M.SCREW_L + 1)):
            v, t = (s & Pos(0, 0, lo) * Box(80, 80, hi - lo, align=A)).tessellate(tol, ang)
            n = len(V)
            V += [(q.X, q.Y, q.Z) for q in v]
            F += [tuple(i + n for i in f) for f in t]
        return [Vector(*v) for v in V], F


def check():
    """the drawn thread against the CAD's own mesh: distance of every drawn point from it"""
    import numpy as np
    import trimesh
    m = trimesh.load(os.path.join(C.ROOT, "experiments", "MC+3", "cad", "out", "screw.stl"))
    d = np.abs(trimesh.proximity.closest_point(m, np.array(DrawnScrew().thread()[0])[::7])[1])
    print("drawn thread to CAD mesh, mm: largest", d.max().round(3), "mean", d.mean().round(4))


P.add("base", lambda: M.base(), C.SKY)
P.add("screw", lambda: DrawnScrew(), C.SUN, tol=0.03, ang=0.151)
P.add("wheel", lambda: M.wheel(), C.CORAL)


def screw(sc, t=0.0, dx=0.0, dy=0.0, dz=0.0, **k):
    return sc.put("screw", at=(I["cd"] + dx, -I["zm"] + dy, I["az"] + dz), rz=I["start"] + t, tilt=[("x", -90)], **k)


def wheel(sc, t=0.0, dz=0.0, off=0.0, **k):
    return sc.put("wheel", at=(0, 0, I["wz"] + dz), rz=180 - t / 12 + off, **k)


def tape_strip():
    """a strip of tape 100 x 18 mm along the x axis: its near part (y < 0) lies on the plate, the rest goes down to the table (z = 0 is the plate's top)"""
    from build123d import Plane, Polygon, Pos, extrude
    t, b = 0.35, I["bt"]
    pr = Polygon((-3.6, 0), (0.4, 0), (4.5, -b), (13, -b), (13, t - b), (4.7, t - b), (0.6, t), (-3.6, t), align=None)
    return Pos(-50, 0, 0) * extrude(Plane.YZ * pr, amount=100)


P.add("tape", tape_strip, "#f3ead2", id=None)
P.add("tape1", tape_strip, "#f3ead2", id=None)


def taped(sc):
    x0, x1, y0, y1 = I["box"]
    sc.put("tape", at=(x0 + 50, y1, I["bt"]))
    sc.put("tape1", at=(x0, y1 - 4.5 - 50, I["bt"]), rz=90)


def device(t=0.0, tape=True):
    sc = C.Scene(P)
    b = sc.put("base")
    if tape:
        taped(sc)
    return sc, b, screw(sc, t), wheel(sc, t)


ALL = ["base", "screw", "wheel"]
S = (88.5, 52)                              # a step picture, two to a row
AIM, HALF = (8, -4, 29), 69                 # the crop of the steps
DISC = (I["cd"], -I["zm"], I["az"])         # middle of the disc's face
HOL = (I["cd"], -I["zm"], I["az"] + I["hat"])
KZ = I["wz"] + I["kt"]                      # top of the knob


def tip(t, r=None, z=KZ):
    a = math.radians(180 - t / 12)
    r = I["kl"] if r is None else r
    return (r * math.cos(a), r * math.sin(a), z)


def ring(x, y, r, col=C.CORAL):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="#ffffff" stroke-width="1.8"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="{col}" stroke-width="0.9"/>')


def disc_turn(pic, fr, a0, a1, r=24.5, **k):
    """a turning arrow on the face of the disc; 0 = top, more = clockwise for the child"""
    pic.turn(fr, (DISC[0], DISC[1] - 0.2, DISC[2]), r, a0, a1, "screw (turns, clockwise)", axis="y", w=k.pop("w", 1.5), hs=k.pop("hs", 4.6), **k)


# ---------------------------------------------------------------- page 1
def hero():
    sc, b, s, w = device(0, tape=False)
    pic = C.Picture("hero", "The finished machine: a big yellow screw lies in a blue base against a red toothed wheel. A child's fingertip is in the hollow of the "
                    "disc on the screw. The pointed knob on the wheel is its arrow; it points at a triangle in the base.",
                    size=(182, 80), page=1, kind="cover", state=ALL, shows_answer=False, hides="nothing is turned yet")
    fr = pic.scene(sc, VIEW, crop=((7, -6, 24), 108))
    x, y = fr.w(HOL)
    pic.add(C.hand(x + 0.5, y + 1, 1.6, -8, "point"))
    pic.pointer(fr, 36, 24, "wheel", (-9, -14, I["wz"] + I["wt"]))
    pic.pointer(fr, 119, 7.5, "screw", (I["cd"] - 2, 2, I["az"] + I["tip"] - 0.5))
    pic.pointer(fr, 27, 60, "base", (-22, 10, I["bt"]))
    return pic


def parts():
    sc = C.Scene(P)
    b = sc.put("base")
    s = screw(sc, 0, dx=14, dz=48)
    w = wheel(sc, 0, dz=52)
    sc.line((0, 0, 45), (0, 0, I["wz"] + 52))
    pic = C.Picture("parts", "The three parts above their places: the base with two slots and a post, the screw with its thread, disc and hollow, and the wheel with its teeth and its pointed knob.",
                    size=(98, 92), page=1, kind="bom", state=ALL, shows_answer=False)
    fr = pic.scene(sc, VIEW, room=(3, 1, 1, 1))
    a, c = fr.w((I["cd"] - 3, I["yb"], 28))
    pic.add(C.leader(86, 71, a, c))
    for t, X, Y, q in (("knob = arrow", 17, 6, (-6, 0, KZ + 52)), ("1 wheel", 12, 42, (-15, -8, I["wz"] + 52 + I["wt"])), ("1 screw", 62, 5, (I["cd"] + 14, -9, I["az"] + 48 + I["tip"] - 1)),
                       ("disc", 90, 54, (I["cd"] + 14 + 16, -I["zm"], I["az"] + 48 - 14)), ("hollow", 86.5, 12, (HOL[0] + 14, HOL[1] + 4, HOL[2] + 48)),
                       ("post", 14, 57, (-3.0, -5.6, 41.3)), ("1 base", 48, 87, (6, -27, I["bt"])), ("2 slots", 86, 71, (I["cd"] - 3, I["ya"], 28)), ("triangle", 14, 84, (-24.4, 0.4, I["bt"]))):
        pic.pointer(fr, X, Y, t, q)
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc, b, s, w = device(0, tape=False)
    pic = C.Picture("adult-fit", "The test fit: one fingertip in the hollow turns the disc round and round, until the arrow of the wheel has gone once round, back to the triangle.",
                    size=(82, 48), page=2, kind="inset", state=ALL, shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=((6, -4, 36), 68))
    disc_turn(pic, fr, 32, 338)
    pic.turn(fr, (0, 0, KZ + 3), 20, 172, -160, "wheel (once round)", w=1.3, hs=4.0)
    x, y = fr.w(HOL)
    pic.add(C.hand(x + 0.3, y + 0.6, 1.2, -5, "point", cuff=C.GROWN))
    return pic


def adult_table():
    sc, b, s, w = device()
    pic = C.Picture("adult-table", "The base from above, taped to the table along its far edge and its left edge. The triangle stays free. The disc is on the child's side.",
                    size=(82, 66), page=2, kind="inset", state=ALL, shows_answer=False, hides="the start position")
    fr = pic.scene(sc, (90, 0), box=(4, 3, 74, 53))
    pic.pointer(fr, 69, 12, "tape", (40, 54, 0.3))
    pic.pointer(fr, 9.5, 22, "tape", (-41, 5, 0.3))
    pic.add(C.text(41, 62.5, "the child sits here"))
    return pic


def adult_pinch():
    sc, b, s, w = device()
    pic = C.Picture("adult-pinch", "A hand holds the knob near its top, above the thread. A ring marks the place that can pinch: where the teeth meet the thread.",
                    size=(82, 60), page=3, kind="inset", state=ALL, shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=((6, -4, 34), 52))
    x, y = fr.w((0, 0, KZ - 2))
    pic.add(C.hand(x, y, 1.35, 100, "pinch"))
    a, c = fr.w((18, -6, I["az"] + 6))
    pic.add(ring(a, c, 4.6))
    pic.add(C.leader(66, 8, a + 3.6, c - 2.9, dot=False), C.boxed(66, 8, "can pinch"))
    return pic


def adult_apart():
    sc = C.Scene(P)
    sc.put("base"); taped(sc)
    s = screw(sc, 0, dx=-I["ind"] * I["sx"], dz=I["ind"] * I["sz"] + 26)
    w = wheel(sc, 0, dz=62, off=0)
    pic = C.Picture("adult-apart", "Taking it apart: 1, the wheel goes straight up by its knob; 2, the screw is lifted out of its slots.",
                    size=(82, 66), page=3, kind="inset", state=ALL, shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=((8, 0, 62), 84))
    pic.arrow(fr, (0, 0, KZ + 62), (0, 0, KZ + 82), "wheel (straight up)", w=1.5, hs=4.4)
    q = s.pt((0, 0, 34))
    pic.arrow(fr, (q[0] + 4, q[1], q[2] + 15), (q[0] + 4, q[1], q[2] + 38), "screw (up)", w=1.5, hs=4.4)
    a, c = fr.w((0, 0, KZ + 74)); d, e = fr.w((q[0] + 4, q[1], q[2] + 28))
    pic.add(C.badge(a - 6, c, "1"), C.badge(d + 6, e, "2"))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = C.Scene(P)
    b = sc.put("base"); taped(sc)
    s = screw(sc, 0, dz=36)
    pic = C.Picture("step-1", "Step 1: the screw comes down into the two slots of the base, its disc outside. The close-up, seen from the disc's side, shows the thin end of the screw pushed away from the post until it stops.",
                    size=S, page=4, kind="build", step=1, state=["base", "screw"], new=[("base", 1), ("screw", 1)], shows_answer=False, hides="nothing: no wheel yet")
    fr = pic.scene(sc, VIEW, crop=((-4, -2, 50), 97))
    for y, z0 in ((I["yb"] + 5, 58), (I["ya"] + 5, 50)):
        pic.arrow(fr, (I["cd"] - 3, y, z0), (I["cd"] - 3, y, 29), "base.slot", w=1.3, hs=3.8)
    z = C.Scene(P)
    z.put("base"); screw(z, 0)
    z.cut((0, I["yb"] + 5, 0), (0, -1, 0))
    zf = pic.zoom(None, (I["cd"] - 2, I["yb"] + 5, 33), 17, (15.5, 23), 13.5, sc=z, view=(0, 0), ring=False)
    pic.arrow(zf, (I["cd"] - 17, I["yb"], 33), (I["cd"] - 6.5, I["yb"], 31), "screw (away from the post)", w=1.4, hs=3.8)
    return pic


def step2():
    sc = C.Scene(P)
    b = sc.put("base"); taped(sc); screw(sc, 0)
    w = wheel(sc, 0, dz=37)
    pic = C.Picture("step-2", "Step 2: a hand holds the wheel by its knob over the post; the wheel goes straight down. The close-up from above shows its teeth in the thread of the screw.",
                    size=S, page=4, kind="build", step=2, state=ALL, new=[("wheel", 1)], shows_answer=False, hides="nothing is turned")
    fr = pic.scene(sc, VIEW, crop=((-2, -2, 58), 103))
    pic.arrow(fr, (0, 0, I["wz"] + 38), (0, 0, 45), "base.post", w=1.4, hs=4.2)
    x, y = fr.w((7, 0, KZ + 35))
    pic.add(C.hand(x, y, 0.95, 60, "pinch"), C.word(75, 14, "Click!"))
    pic.pointer(fr, 11.5, 46, "triangle", (-27.2, 1.8, I["bt"]))
    z = C.Scene(P)
    z.put("base"); screw(z, 0); wheel(z, 0)
    pic.zoom(None, (17, 0, 31), 14, (15.5, 23), 13.5, sc=z, view=(90, 0), ring=False)
    return pic


def step3():
    sc, b, s, w = device()
    pic = C.Picture("step-3", "Step 3: a fingertip in the hollow has turned the disc. The hollow is at the top and the pointed end of the knob points to the triangle.",
                    size=S, page=4, kind="try", step=3, state=ALL, shows_answer=False, hides="the start position")
    fr = pic.scene(sc, VIEW, crop=(AIM, HALF))
    disc_turn(pic, fr, -150, -28)
    x, y = fr.w(HOL)
    pic.add(C.hand(x + 0.3, y + 0.6, 1.2, -5, "point"))
    pic.arrow(fr, tip(0, 15.5), (-22.2, 0, I["bt"]), "base.triangle", w=0.9, hs=3.0, dash="1.6 1.1")
    pic.pointer(fr, 11.5, 37, "triangle", (-27.2, 1.8, I["bt"]))
    return pic


def step4():
    sc, b, s, w = device(360)
    pic = C.Picture("step-4", "Step 4: a fingertip has turned the disc once, clockwise, all the way round. The hollow is at the top again. A question mark hides how far the arrow went.",
                    size=S, page=4, kind="try", step=4, state=ALL, shows_answer=False, hides="a question mark covers the pointed end of the knob")
    fr = pic.scene(sc, VIEW, crop=(AIM, HALF))
    disc_turn(pic, fr, 32, 338)
    x, y = fr.w(HOL)
    pic.add(C.hand(x + 0.3, y + 0.6, 1.2, -5, "point"))
    a, c = fr.w(tip(360, 11, KZ - 4))
    pic.add(C.boxed(a, c, "?", size=7.5))
    return pic


def step6():
    sc, b, s, w = device(360)
    pic = C.Picture("step-6", "Step 6: finger and thumb hold the knob near its top and twist it one way, then the other. An eye watches the disc. Nobody touches the disc. A question mark stands on it.",
                    size=S, page=5, kind="try", step=6, state=ALL, shows_answer=False, hides="a question mark on the disc: what it does is not shown")
    fr = pic.scene(sc, VIEW, crop=((8, -4, 34), HALF))
    c = (0, 0, KZ - 5)
    pic.turn(fr, c, 23, 215, 262, "wheel (one way)", w=1.4, hs=4.2)
    pic.turn(fr, c, 23, 205, 158, "wheel (the other way)", w=1.4, hs=4.2)
    x, y = fr.w((0, 0, KZ - 1))
    pic.add(C.hand(x, y, 1.3, 105, "pinch"))
    x, y = fr.w(DISC)
    pic.add(C.boxed(x, y + 3, "?", size=9), C.eye(77, 14, 1.5))
    return pic


def step7():
    sc, b, s, w = device(720)
    pic = C.Picture("step-7", "Step 7: the fingertip is back in the hollow and turns the disc again. A question mark stands beside the wheel.",
                    size=S, page=5, kind="try", step=7, state=ALL, shows_answer=False, hides="a question mark covers the pointed end of the knob")
    fr = pic.scene(sc, VIEW, crop=((8, -4, 34), HALF))
    disc_turn(pic, fr, 32, 338)
    x, y = fr.w(HOL)
    pic.add(C.hand(x + 0.3, y + 0.6, 1.2, -5, "point"))
    a, c = fr.w(tip(720, 11, KZ - 4))
    pic.add(C.boxed(a, c, "?", size=7.5))
    return pic


def guess(letter):
    alts = {"a": "A: two round arrows on the disc: it spins fast.", "b": "B: one short arrow on the disc: it turns slowly.", "c": "C: a big cross on the disc and no arrow: it does not turn."}
    sc, b, s, w = device(360)
    pic = C.Picture("guess-" + letter, "Guess " + alts[letter] + " A hand twists the knob of the wheel.", size=(57, 39), page=5, kind="guess", state=ALL, shows_answer=False, hides="three guesses, drawn alike")
    fr = pic.scene(sc, (12, 0), crop=((9, -39, 38), 53))
    x, y = fr.w((0, 0, KZ - 1))
    pic.add(C.hand(x, y, 0.95, 160, "pinch"))
    cx, cy = fr.w(DISC)
    if letter == "a":
        disc_turn(pic, fr, 25, 340, r=25, w=1.5, hs=4.4)
        disc_turn(pic, fr, 30, 335, r=12, w=1.5, hs=4.4)
    elif letter == "b":
        disc_turn(pic, fr, 28, 80, r=21, w=1.5, hs=4.4)
    else:
        pic.add(C.cross(cx, cy + 3.5, 13))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sc, b, s, w = device(360)
    pic = C.Picture("answer", "What happened: the twisted wheel only wiggles a little, shown by two short arrows. The disc does not turn.",
                    size=(84, 41), page=6, kind="science", state=ALL, shows_answer=True)
    fr = pic.scene(sc, VIEW, crop=((8, -4, 34), 67))
    c = (0, 0, KZ - 1)
    pic.turn(fr, c, 18.5, 153, 190, "wheel (wiggles)", w=1.1, hs=3.0)      # the pointed end is at 150 degrees
    pic.turn(fr, c, 18.5, 147, 110, "wheel (wiggles)", w=1.1, hs=3.0)
    pic.pointer(fr, 66, 6, "only wiggles", tip(360, -4))
    pic.pointer(fr, 65, 36.5, "does not turn", (I["cd"] + 3, DISC[1], I["az"] - 6))
    return pic


def slope():
    """the thread unrolled: a ramp of the CAD's own rise and way round, to one scale, with the wheel's tooth on it as a block"""
    W, H = 72.0, 38.0
    way, rise = P.num("way", lambda: 2 * math.pi * M.M.RW), P.num("rise", lambda: M.M.P)
    k = 62.0 / way
    pic = C.Picture("slope", "The thread, unrolled flat: a long, gentle ramp, about 82 mm long and 9 mm high. A tooth of the wheel stands on it like a block. It pushes down, and it does not slide.",
                    size=(W, H), page=6, kind="science", state=[], drawn=[], shows_answer=True)
    x0, y0, y1 = 5.0, 27.5, 27.5 - rise * k
    x1 = x0 + way * k
    at = 0.42
    bx, by = x0 + at * way * k, y0 - at * rise * k
    a = -math.degrees(math.atan2(rise, way))
    pic.add(f'<path d="M{x0},{y0}L{x1:.2f},{y0}L{x1:.2f},{y1:.2f}Z" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>',
            f'<g transform="translate({bx:.2f},{by:.2f}) rotate({a:.2f})"><path d="M-8,0L-6,-9.5H6L8,0Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/></g>')
    pic.add(C.arrow(bx - 0.6, by - 21, bx - 0.6, by - 10.2, w=1.6, hs=4.4))
    pic.arrows.append({"target": "tooth (the push)", "tip_gap_mm": 0.7})
    pic.add(C.text(bx + 3, by - 16, "push", anchor="start"), C.text(bx - 11, by - 4.5, "tooth", anchor="end"))
    pic.add(C.dim(x0, y0 + 1.5, x1, y0 + 1.5, "once round: about 82 mm", off=-5.0))
    pic.add(C.text(x1 - 1, y1 - 2, "9 mm high", anchor="end"))
    return pic


def round_():
    sc, b, s, w = device(0, tape=False)
    pic = C.Picture("round", "The wheel from above at the start. A long arrow goes once round it, clockwise, from the triangle back to the triangle.",
                    size=(56, 32), page=6, kind="try", state=ALL, shows_answer=False, hides="no number is shown")
    fr = pic.scene(sc, (90, 0), crop=((0, 0, 20), 46))
    pic.turn(fr, (0, 0, KZ), 23.5, 168, -168, "once round (back to the triangle)", w=1.5, hs=4.4)
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-table": adult_table, "adult-pinch": adult_pinch, "adult-apart": adult_apart, "step-1": step1, "step-2": step2, "step-3": step3,
        "step-4": step4, "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-6": step6, "step-7": step7, "answer": answer,
        "slope": slope, "round": round_}

if __name__ == "__main__":
    if ONLY == {"check"}:
        check()
        sys.exit()
    if ONLY == {"views"}:
        for n, v in {"a": (38, -28), "b": (45, -20), "c": (35, 25), "d": (50, 0), "e": (40, -45), "f": (90, 0)}.items():
            sc, b, s, w = device()
            pic = C.Picture("v-" + n, n, size=(90, 70), page=1, kind="cover", state=["base", "screw", "wheel"])
            pic.scene(sc, v)
            pic.save(None, os.path.join(C.ROOT, "scratch", "MC+3"))
        sys.exit()
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
