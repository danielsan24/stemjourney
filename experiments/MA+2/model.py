"""MA+2 expected-result model: how many turns of the big gear bring the pen back to its start, and what does the other hole change?
Read by tools/expect.py; imported by cad/ma_plus_2.py, which owns no size of the mechanism that is not here.

The machine: the 45- and the 30-tooth gear of MC-1 mesh on the MC-1 board. The long arm turns on the big gear's crank hole, the short
arm on the small gear's; the short arm's peg sits in hole 1 or 2 of the long arm, and the pen stands at the long arm's far end. The place
of the pen follows from the two gear angles alone. Frame: MC-1's board (x right, y away from the reader, middle of the board 0).
"""
import math
import random

# ---- MC-1 (experiments/MC-1/cad/mc_1.py: A line 78, B line 79, crank holes line 61, gears line 510); asserted in the CAD ----
Z_BIG, Z_SMALL = 45, 30
AX = (-30.0, -8.0)                                                                   # axle of the big gear
BX = (AX[0] + 75 * math.cos(math.radians(38)), AX[1] + 75 * math.sin(math.radians(38)))   # axle of the small gear
R_BIG, R_SMALL = 30.0, 20.0                                                          # crank holes
ARROW_TO_CRANK = -90.0                                                               # the crank hole lies 90 degrees clockwise of the arrow
MESH_SMALL = 86.0                                                                    # arrow of the small gear when the big one points to 90
TOOTH = 360.0 / Z_SMALL                                                              # one tooth further round
TIP_BIG, TIP_SMALL, BOARD_W, BOARD_D = 46.6, 31.6, 150.0, 110.0
# ---- sizes of the new parts that set the drawing (mm); the CAD reads them from here ----
HOLE = {"1": 72.0, "2": 90.0}       # long arm: handle to hole 1 / hole 2
PEN = 152.0                         # long arm: handle to the pen (nominal marker)
SHORT = 72.0                        # short arm: small gear's crank hole to its peg
MARKER_NOM = 9.0                    # nominal marker barrel; 8 to 14 mm fit the V
FOOT_IN, FOOT_OUT, FOOT_Y = 31.0, 20.0, 22.0        # pen stand on the paper: towards the board, away from it, half its width
BORE_FREE = 0.45                    # gear on axle pin, arm on handle, peg in an arm hole
CRANK_FREE = 0.30                   # crank hole 6.3, peg 6.0 (MC-1's slip fit)
KEY_FREE = 0.40                     # long arm over the key of the pen stand
KEY_L = 10.0

META = {
    "exp": "MA+2", "title": "The Two-Arm Drawing Machine",
    "response": "distance between the pen and its starting dot when the big gear's arrow is back on its mark",
    "unit": "mm",
    "booklet_says": "After one turn of the big gear the pen is about 12 cm from its starting dot in hole 1 and about 10 cm in hole 2. After two turns it is back within a few millimetres. The other hole changes the drawing, not the number of turns.",
}
INPUTS = {
    "h1": {"value": HOLE["1"], "unit": "mm", "note": "handle to hole 1 (CAD)"},
    "h2": {"value": HOLE["2"], "unit": "mm", "note": "handle to hole 2 (CAD)"},
    "pen": {"value": PEN, "unit": "mm", "note": "handle to pen (CAD)"},
    "short": {"value": SHORT, "unit": "mm", "note": "length of the short arm between its pegs (CAD)"},
}
ASSUMPTIONS = {
    "scale": {"value": 1.0, "range": (0.996, 1.002), "unit": "-", "source": "shrinkage of the printed arms: assumed, not measured"},
    "fit": {"value": 0.0, "range": (-0.15, 0.15), "unit": "mm", "source": "printer variation of 0.15 mm on every fit"},
    "marker": {"value": 9.0, "range": (8.0, 14.0), "unit": "mm", "source": "barrel of a felt-tip marker: assumed, not measured"},
    "teeth_off": {"value": 0.0, "range": (-1.0, 1.0), "unit": "teeth", "source": "small gear set one tooth to either side: a tooth is 12 degrees; rounded to whole teeth"},
    "backlash": {"value": 0.25, "range": (0.1, 0.6), "unit": "mm", "source": "play of the teeth (mc_1.py:26, 0.25 nominal); range assumed"},
    "stop": {"value": 0.0, "range": (-6.0, 6.0), "unit": "deg", "source": "how exactly a child stops the arrow on its mark: assumed, not measured"},
    "creep": {"value": 0.0, "range": (-1.5, 1.5), "unit": "mm", "source": "the taped board creeps during one drawing: assumed"},
}
NOISE = {"look": {"sd": 3.0, "unit": "mm", "what": "a child judges by eye how far the pen is from its dot: assumed, not measured"}}


def place(p, k, turns, teeth=0, j=None):
    """(pen, handle, small crank, joint) after `turns` of the big gear (it turns anticlockwise, the small one clockwise).
    j = small displacements of the handle, the small crank and the joint (play)."""
    j = j or ((0, 0), (0, 0), (0, 0))
    s = p["scale"]
    a = math.radians(90.0 + ARROW_TO_CRANK + 360.0 * turns)
    b = math.radians(MESH_SMALL + TOOTH * teeth + ARROW_TO_CRANK - 360.0 * turns * Z_BIG / Z_SMALL)
    q1 = (AX[0] + R_BIG * math.cos(a) + j[0][0], AX[1] + R_BIG * math.sin(a) + j[0][1])
    q2 = (BX[0] + R_SMALL * math.cos(b) + j[1][0], BX[1] + R_SMALL * math.sin(b) + j[1][1])
    L, S = p["h" + k] * s, p["short"] * s
    dx, dy = q2[0] - q1[0], q2[1] - q1[1]
    d = math.hypot(dx, dy)
    x = (L * L - S * S + d * d) / (2 * d)
    h2 = L * L - x * x
    if h2 <= 0:
        return None                                            # the arms cannot reach each other
    h = math.sqrt(h2)
    jt = (q1[0] + dx / d * x - dy / d * h + j[2][0], q1[1] + dy / d * x + dx / d * h + j[2][1])
    n = math.hypot(jt[0] - q1[0], jt[1] - q1[1])
    ux, uy = (jt[0] - q1[0]) / n, (jt[1] - q1[1]) / n
    far = (p["pen"] - MARKER_NOM / math.sqrt(2)) * s + p["marker"] / math.sqrt(2)          # a thick marker stands further out in the V
    return (q1[0] + ux * far, q1[1] + uy * far), q1, q2, jt


def path(p, k, teeth=0, n=240, turns=2):
    pts = [place(p, k, turns * i / n, teeth) for i in range(n + 1)]
    return None if any(q is None for q in pts) else pts


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def away(p, k, turns, teeth=0):
    return dist(place(p, k, turns, teeth)[0], place(p, k, 0, teeth)[0])


def size(p, k, teeth=0):
    q = [r[0] for r in path(p, k, teeth)]
    xs, ys = [v[0] for v in q], [v[1] for v in q]
    return max(xs) - min(xs), max(ys) - min(ys)


def joint_angles(p, k, teeth=0):
    """smallest and largest angle between the two arms; near 0 or 180 degrees the machine would jam or flip over"""
    a = []
    for _, q1, q2, j in path(p, k, teeth):
        u, v = (j[0] - q1[0], j[1] - q1[1]), (j[0] - q2[0], j[1] - q2[1])
        a.append(math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v))))
    return min(a), max(a)


def stand_gap(p, k, teeth=0):
    """smallest distance, seen from above, between the pen stand's foot and the board or a gear; 0 or less = they hit"""
    g = 1e9
    edge = [(x, y) for x in (-FOOT_IN, FOOT_OUT) for y in range(-22, 23, 4)] + [(x, y) for x in range(-31, 21, 7) for y in (-FOOT_Y, FOOT_Y)]
    for pen, q1, _, _ in path(p, k, teeth, 120):
        n = dist(pen, q1)
        u = ((pen[0] - q1[0]) / n, (pen[1] - q1[1]) / n)
        for ex, ey in edge:
            x, y = pen[0] + u[0] * ex - u[1] * ey, pen[1] + u[1] * ex + u[0] * ey
            bx, by = abs(x) - BOARD_W / 2, abs(y) - BOARD_D / 2
            g = min(g, math.hypot(max(bx, 0), max(by, 0)) if max(bx, by) > 0 else max(bx, by),
                    dist((x, y), AX) - TIP_BIG, dist((x, y), BX) - TIP_SMALL)
    return g


RESULTS = {
    "one_1": ("hole 1: pen to its dot after 1 turn", lambda p: away(p, "1", 1), "mm"),
    "two_1": ("hole 1: pen to its dot after 2 turns (no play)", lambda p: away(p, "1", 2), "mm"),
    "one_2": ("hole 2: pen to its dot after 1 turn", lambda p: away(p, "2", 1), "mm"),
    "two_2": ("hole 2: pen to its dot after 2 turns (no play)", lambda p: away(p, "2", 2), "mm"),
    "w1": ("hole 1: drawing, left to right", lambda p: size(p, "1")[0], "mm"),
    "t1": ("hole 1: drawing, near to far", lambda p: size(p, "1")[1], "mm"),
    "w2": ("hole 2: drawing, left to right", lambda p: size(p, "2")[0], "mm"),
    "t2": ("hole 2: drawing, near to far", lambda p: size(p, "2")[1], "mm"),
}


def homes(p0, seed, n=1000):
    rng, out = random.Random(seed), []
    memo = {}
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        t = round(p["teeth_off"])
        f = p["fit"]

        def play(r):
            q, a = r * rng.random(), rng.uniform(0, 2 * math.pi)
            return q * math.cos(a), q * math.sin(a)

        def look(k, turns):
            j = (play((2 * BORE_FREE + CRANK_FREE + 3 * f) / 2), play((BORE_FREE + CRANK_FREE + 2 * f) / 2 + p["backlash"]), play((BORE_FREE + f) / 2))
            stop = rng.uniform(-abs(p["stop"]), abs(p["stop"])) / 360.0 if turns else 0.0
            q = place(p, k, turns + stop, t, j)[0]
            yaw = (KEY_FREE + f) / KEY_L * 21.0 * rng.uniform(-1, 1)                 # the stand can turn a little on its key
            c = p["creep"] * turns / 2
            return q[0] + yaw + c, q[1] + c

        o = {"ok": True}
        for k in HOLE:
            s = look(k, 0)
            o["one" + k], o["two" + k] = dist(look(k, 1), s), dist(look(k, 2), s)
            key = (k, t, round(p["marker"]))
            if key not in memo:
                q = dict(p0, marker=float(key[2]))
                lo, hi = joint_angles(q, k, t)
                memo[key] = (lo, hi, stand_gap(q, k, t), size(q, k, t))
            lo, hi, gap, sz = memo[key]
            o["ok"] = o["ok"] and lo > 20 and hi < 155 and gap > 1.5
            o["gap" + k], o["ratio" + k] = gap, sz[1] / sz[0]
        sd = NOISE["look"]["sd"]
        far = lambda v: v + rng.gauss(0, sd) > 30
        near = lambda v: v + rng.gauss(0, sd) < 15
        o["seen1"] = o["ok"] and far(o["one1"]) and near(o["two1"])
        o["seen"] = o["seen1"] and far(o["one2"]) and near(o["two2"]) and o["ratio1"] / o["ratio2"] > 1.25
        # MC-1's own start marks for both gears (small arrow at -10 degrees = 8 teeth back)
        key = ("marks", t)
        if key not in memo:
            bad = False
            for k in HOLE:
                if path(p0, k, t - 8) is None or joint_angles(p0, k, t - 8)[0] < 20 or stand_gap(p0, k, t - 8) < 1.5:
                    bad = True
            memo[key] = not bad
        o["marks"] = memo[key]
        # the marker clamped to the arm with no stand: it leans until the play of handle and crank hole is used up
        o["lean"] = 35.0 * ((BORE_FREE + f) / 4.0 + (CRANK_FREE + f) / 4.4)
        out.append(o)
    return out


def extra(ex, p0, seed):
    out = homes(p0, seed)
    n = len(out)
    pct = lambda k: ex.fmt(100.0 * sum(1 for o in out if o[k]) / n, 1)
    q = lambda k, x: sorted(o[k] for o in out)[int(x * (n - 1))]
    sd = NOISE["look"]["sd"] * 2 ** 0.5
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    for name, e in (("hole 1: pen after 1 turn against its dot", away(p0, "1", 1)), ("hole 2: pen after 1 turn against its dot", away(p0, "2", 1)),
                    ("near-to-far size, hole 1 against hole 2", size(p0, "1")[1] - size(p0, "2")[1])):
        ra, v = ex.observable(e, sd)
        L.append(f"| {name} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 1)} mm | {ra:.1f} | {v} |")
    L += ["", f"## Simulated homes ({n}, every assumption drawn over its range at once)", "",
          "Seen = the machine turns freely; after one turn the pen looks more than 30 mm from its dot, after two turns less than 15 mm, in both holes; and the two drawings differ in shape by more than a quarter.", "",
          "| arrangement | share of homes in which it is seen |", "|---|---|",
          f"| **chosen: both arrows point the same way at the start, pen in a stand, holes 1 and 2** | {pct('seen')} % |",
          f"| the first drawing alone | {pct('seen1')} % |",
          f"| the small gear on MC-1's own start mark instead (arms too close to a straight line, or the stand hits the board) | {pct('marks')} % |", "",
          f"- After one turn, 9 of 10 homes: hole 1 {q('one1', .05):.0f} to {q('one1', .95):.0f} mm from the dot, hole 2 {q('one2', .05):.0f} to {q('one2', .95):.0f} mm.",
          f"- After two turns: middle home {q('two1', .5):.1f} mm (hole 1) and {q('two2', .5):.1f} mm (hole 2); 19 of 20 homes under {q('two1', .95):.1f} and {q('two2', .95):.1f} mm.",
          f"- Smallest gap between the pen stand and the board or a gear in any home: {min(q('gap1', 0), q('gap2', 0)):.1f} mm.",
          f"- Without a stand (marker clamped to the arm) the marker could lean until its tip lags {q('lean', .5):.1f} mm in the middle home. The stand has its own foot, so this play does not reach the pen.",
          "", "All results are modelled, not bench-tested. The model does not know a child's hands, the ink, or a stand that is knocked over."]
    return L
