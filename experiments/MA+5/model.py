"""MA+5 expected-result model: how wide and how high is the oval, and what changes when slider A goes into another hole of the arm?
Read by tools/expect.py; imported by cad/ma_plus_5.py, which owns no size of the mechanism that is not here.

The machine (a trammel, a classical construction): slider A runs in the left-right groove, slider B in the up-down groove. The arm lies
over both pegs; the pencil is on the arm beyond A. With the arm at angle t: B = (0, -d sin t), A = (d cos t, 0) and the pencil is at
(PB cos t, PA sin t), where PB and PA are its distances to peg B and peg A and d = PB - PA. That is an ellipse, 2 PB wide and 2 PA high.
Moving A along the arm changes PA only. No force enters the shape; forces only decide whether the arm turns freely (drive()).
"""
import math
import random

# ---- sizes of the mechanism (mm); the CAD reads them from here ----
PB = 122.0                                    # pencil to peg B: half the width of every oval
PA = {"1": 90.0, "2": 80.0, "3": 70.0}        # pencil to peg A in arm hole 1, 2, 3: half the height
CROSS_HALF = 60.0                             # middle of the cross to the end of a groove
BLOCK_L, BLOCK_W = 31.0, 8.0                  # slider block
GROOVE_FREE = 0.40                            # groove width minus block width: free fit
PEG_FREE = 0.40                               # arm hole minus peg: free fit
PENCIL_NOM = 8.2                              # thickest nominal pencil of MA-1 (cad/ma_1.py:46-49, insert L)
PENCIL_FREE = 0.35 + 0.15                     # free fit + bought object
BORE = PENCIL_NOM + PENCIL_FREE               # 8.7: one bore for every ordinary pencil; a paper sleeve takes up the play
GUIDE_TOP = 44.0                              # top of the pencil holder above the paper

META = {
    "exp": "MA+5", "title": "The Oval-Drawing Machine",
    "response": "height of the oval, measured along the paper's fold",
    "unit": "mm",
    "booklet_says": "Slider A moves from hole 1 to hole 3, 2 cm nearer the pencil. The oval stays about 24 cm wide; its height goes from about 18 to about 14 cm.",
}
INPUTS = {
    "PB": {"value": PB, "unit": "mm", "note": "pencil to peg B (CAD)"},
    "PA1": {"value": PA["1"], "unit": "mm", "note": "pencil to peg A in hole 1 (CAD)"},
    "PA2": {"value": PA["2"], "unit": "mm", "note": "pencil to peg A in hole 2 (CAD)"},
    "PA3": {"value": PA["3"], "unit": "mm", "note": "pencil to peg A in hole 3 (CAD)"},
}
ASSUMPTIONS = {
    "scale": {"value": 1.0, "range": (0.996, 1.002), "unit": "-", "source": "shrinkage of the printed arm: assumed, not measured"},
    "fit": {"value": 0.0, "range": (-0.15, 0.15), "unit": "mm", "source": "printer variation of 0.15 mm on every fit"},
    "pencil": {"value": 7.6, "range": (7.0, 8.5), "unit": "mm", "source": "ordinary pencil across the corners (range of MA-1): assumed, not measured"},
    "cone": {"value": 21.0, "range": (15.0, 26.0), "unit": "mm", "source": "length of the sharpened part: assumed, not measured"},
    "turn": {"value": 0.0, "range": (-3.0, 3.0), "unit": "deg", "source": "cross laid crooked on the folds: assumed"},
    "dx": {"value": 0.0, "range": (-3.0, 3.0), "unit": "mm", "source": "cross beside the fold, left-right: assumed"},
    "dy": {"value": 0.0, "range": (-3.0, 3.0), "unit": "mm", "source": "cross beside the fold, up-down: assumed"},
    "creep": {"value": 0.0, "range": (-1.5, 1.5), "unit": "mm", "source": "the taped cross creeps between the two ovals: assumed"},
    "mu": {"value": 0.30, "range": (0.15, 0.50), "unit": "-", "source": "PLA on PLA: assumed, not measured"},
    "drag": {"value": 0.6, "range": (0.2, 1.5), "unit": "N", "source": "pencil point on paper and the weight of the parts: assumed, not measured"},
    "aim": {"value": 0.0, "range": (-40.0, 40.0), "unit": "deg", "source": "the hand does not push exactly along the oval: assumed"},
}
NOISE = {"length": {"sd": 2.0, "unit": "mm", "what": "a child lays a ruler along the fold and reads line to line: assumed, not measured"}}


def chord(half_w, half_h, turn, off, vertical):
    """length of the fold line inside an ellipse whose own axes are turned and whose middle lies `off` beside the fold"""
    t = math.radians(turn) + (math.pi / 2 if vertical else 0.0)
    ux, uy, nx, ny = math.cos(t), math.sin(t), -math.sin(t), math.cos(t)
    A = (ux / half_w) ** 2 + (uy / half_h) ** 2
    B = 2 * off * (ux * nx / half_w ** 2 + uy * ny / half_h ** 2)
    C = off ** 2 * ((nx / half_w) ** 2 + (ny / half_h) ** 2) - 1
    return math.sqrt(B * B - 4 * A * C) / A


def wander(p, sleeve=False):
    """how far (mm) the point can stray to one side: play of pegs and grooves, and the pencil leaning in its bore"""
    gap = max(BORE + p["fit"] - p["pencil"], 0.05)
    if sleeve:                                                    # paper rolled round the pencil until it just slides
        gap = min(gap, 0.4)
    lean = gap / (GUIDE_TOP - p["cone"])                          # touches the bore at the top and where the sharpened part starts
    parts = (GROOVE_FREE + p["fit"]) / 2 * (1 + 4.0 / 6.0) + (PEG_FREE + p["fit"]) / 2    # the block may also tilt in its groove
    return parts, gap / 2 + lean * p["cone"]


def width(p, k="1"):
    return 2 * p["PB"] * p["scale"]


def height(p, k="1"):
    return 2 * p["PA" + k] * p["scale"]


def gap_of_blocks(d, length=BLOCK_L, wid=BLOCK_W):
    """smallest gap between the two slider blocks over a full turn; negative = they hit each other"""
    g = 1e9
    for i in range(721):
        t = math.radians(i / 2)
        x, y = abs(d * math.cos(t)), abs(d * math.sin(t))
        g = min(g, max(x, y) - (length + wid) / 2)
    return g


def drive(p, k):
    """largest push at the pencil (N) over a turn that keeps the arm moving, or None if it locks somewhere. The hand pushes `aim`
    degrees off the oval's own direction; both sliders rub with mu; drag works against the pencil."""
    a, b = p["PB"], p["PA" + k]
    d, worst = a - b, 0.0
    for i in range(0, 360, 3):
        t = math.radians(i + 0.5)
        c, s = math.cos(t), math.sin(t)
        v = (-a * s, b * c)
        n = math.hypot(*v)
        v = (v[0] / n, v[1] / n)
        q = math.radians(p["aim"])
        f = (v[0] * math.cos(q) - v[1] * math.sin(q), v[0] * math.sin(q) + v[1] * math.cos(q))
        sa, sb = math.copysign(1, -d * s), math.copysign(1, -d * c)     # directions in which A (x) and B (y) move
        P, A, B = (a * c, b * s), (d * c, 0.0), (0.0, -d * s)
        best = None
        for ga in (1, -1):
            for gb in (1, -1):
                # unknown F, NA >= 0 (push ga*y on A), NB >= 0 (push gb*x on B)
                fa, fb = (-p["mu"] * sa, ga), (gb, -p["mu"] * sb)
                m = [[f[0], fa[0], fb[0]], [f[1], fa[1], fb[1]],
                     [P[0] * f[1] - P[1] * f[0], A[0] * fa[1] - A[1] * fa[0], B[0] * fb[1] - B[1] * fb[0]]]
                r = [p["drag"] * v[0], p["drag"] * v[1], p["drag"] * (P[0] * v[1] - P[1] * v[0])]
                x = _solve(m, r)
                if x and x[0] > 0 and x[1] >= -1e-9 and x[2] >= -1e-9:
                    best = x[0] if best is None else min(best, x[0])
        if best is None:
            return None
        worst = max(worst, best)
    return worst


def _solve(m, r):
    det = lambda q: (q[0][0] * (q[1][1] * q[2][2] - q[1][2] * q[2][1]) - q[0][1] * (q[1][0] * q[2][2] - q[1][2] * q[2][0])
                     + q[0][2] * (q[1][0] * q[2][1] - q[1][1] * q[2][0]))
    D = det(m)
    if abs(D) < 1e-9:
        return None
    return [det([[r[i] if j == k else m[i][j] for j in range(3)] for i in range(3)]) / D for k in range(3)]


RESULTS = {
    "width_1": ("width, slider A in hole 1", width, "mm"),
    "height_1": ("height, slider A in hole 1", lambda p: height(p, "1"), "mm"),
    "width_3": ("width, slider A in hole 3", width, "mm"),
    "height_3": ("height, slider A in hole 3", lambda p: height(p, "3"), "mm"),
    "height_2": ("9-12: height, slider A in hole 2", lambda p: height(p, "2"), "mm"),
    "change_h": ("change of the height, hole 1 to hole 3", lambda p: height(p, "3") - height(p, "1"), "mm"),
    "change_w": ("change of the width, hole 1 to hole 3", lambda p: 0.0, "mm"),
    "push": ("push at the pencil, hole 3 (the harder one)", lambda p: drive(p, "3") or float("nan"), "N"),
}


def measure(p, rng, a, b, off=(0.0, 0.0), sleeve=False):
    """what a child reads along the two folds: each end of each line strays by the play of the parts and the leaning pencil"""
    parts, lean = wander(p, sleeve)
    e = lambda: rng.uniform(-parts, parts) + rng.uniform(-lean, lean)
    sd = NOISE["length"]["sd"]
    w = chord(a * p["scale"], b * p["scale"], p["turn"], p["dy"] + off[1], False) + e() + e() + rng.gauss(0, sd)
    h = chord(a * p["scale"], b * p["scale"], p["turn"], p["dx"] + off[0], True) + e() + e() + rng.gauss(0, sd)
    return w, h


def homes(p0, seed, n=2000):
    rng, out = random.Random(seed), []
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        cr = (p["creep"], rng.uniform(-1.5, 1.5))
        o = {}
        o["w1"], o["h1"] = measure(p, rng, PB, PA["1"])
        o["w3"], o["h3"] = measure(p, rng, PB, PA["3"], cr)
        o["w2"], o["h2"] = measure(p, rng, PB, PA["2"], cr)
        turns = drive(p, "1") is not None and drive(p, "3") is not None
        o["push"] = drive(p, "3")
        o["turns"] = turns
        seen = lambda w1, h1, w2, h2: abs(w1 - w2) <= 10 and h1 - h2 >= 25
        o["seen"] = turns and seen(o["w1"], o["h1"], o["w3"], o["h3"])
        a, b = measure(p, rng, PB, PA["1"], sleeve=True), measure(p, rng, PB, PA["3"], cr, sleeve=True)
        o["sleeve"] = turns and seen(*a, *b)
        o["stray"] = sum(wander(p))
        o["predict"] = turns and abs(o["h2"] - 2 * PA["2"]) <= 8      # 9-12: twice the ruler's 8 cm
        # the pencil moves 20 mm along the arm instead of slider A: both sizes change
        q = measure(p, rng, PB - 20, PA["1"] - 20, cr)
        o["pencil_moves"] = turns and seen(o["w1"], o["h1"], *q)
        # the prepared spec: spacing 30 or 45 mm, blocks 30 x 12, pen at 60
        o["old"] = gap_of_blocks(30.0, 30.0, 12.0) + rng.uniform(-0.8, 0.0) > 0
        out.append(o)
    return out


def extra(ex, p0, seed):
    out = homes(p0, seed)
    n = len(out)
    pct = lambda k: ex.fmt(100.0 * sum(1 for o in out if o[k]) / n, 1)
    q = lambda f, x: sorted(f(o) for o in out)[int(x * (n - 1))]
    r = lambda k: f"{q(lambda o: o[k], .05):.0f} to {q(lambda o: o[k], .95):.0f} mm"
    pu = sorted(o["push"] for o in out if o["push"])
    sd = NOISE["length"]["sd"] * 2 ** 0.5
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    for name, e in (("height, hole 1 against hole 3", height(p0, "1") - height(p0, "3")), ("height, hole 1 against hole 2", height(p0, "1") - height(p0, "2")),
                    ("width, hole 1 against hole 3 (should look the same)", 0.0)):
        ra, v = ex.observable(e, sd)
        L.append(f"| {name} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 1)} mm | {ra:.1f} | {v} |")
    st = sorted(o["stray"] for o in out)
    L += ["", f"## Simulated homes ({n}, every assumption drawn over its range at once)", "",
          "Seen = the arm turns, the two widths read within 10 mm of each other and the second oval reads at least 25 mm lower.", "",
          "| arrangement | share of homes in which it is seen |", "|---|---|",
          f"| **chosen: slider A from hole 1 to hole 3, one 8.7 mm bore for every ordinary pencil** | {pct('seen')} % |",
          f"| the same, with a paper sleeve round the pencil | {pct('sleeve')} % |",
          f"| slider A stays, the pencil moves 20 mm along the arm (both sizes shrink) | {pct('pencil_moves')} % |",
          f"| prepared spec, sliders 30 x 12 mm and 30 mm apart: the arm gets round at all | {pct('old')} % |", "",
          f"- The arm turns without locking: {pct('turns')} % of homes. Push at the pencil in hole 3: middle home {pu[len(pu) // 2]:.1f} N, 19 of 20 homes under {pu[int(.95 * (len(pu) - 1))]:.1f} N.",
          f"- 9-12, slider A in hole 2: the height reads within 8 mm of twice the distance on the arm (160 mm) in {pct('predict')} % of homes.",
          f"- Farthest the point can stray to one side: middle home {st[n // 2]:.1f} mm, 19 of 20 homes under {st[int(.95 * (n - 1))]:.1f} mm.",
          f"- Read by a child, 9 of 10 homes: hole 1 width {r('w1')}, height {r('h1')}; hole 3 width {r('w3')}, height {r('h3')}; hole 2 height {r('h2')}.",
          f"- Difference of the two widths, 9 of 10 homes: {q(lambda o: o['w1'] - o['w3'], .05):.0f} to {q(lambda o: o['w1'] - o['w3'], .95):.0f} mm; "
          f"of the two heights: {q(lambda o: o['h1'] - o['h3'], .05):.0f} to {q(lambda o: o['h1'] - o['h3'], .95):.0f} mm.",
          f"- Smallest gap between the slider blocks over a turn: hole 1 {gap_of_blocks(PB - PA['1']):.1f} mm, hole 3 {gap_of_blocks(PB - PA['3']):.1f} mm; prepared spec {gap_of_blocks(30, 30, 12):.1f} mm.",
          "", "All results are modelled, not bench-tested."]
    return L
