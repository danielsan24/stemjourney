"""PL+2 expected-result model: two springy towers on one sliding card; how far does each roof sway, plain and with a paper cross?
Read by tools/expect.py; imported by cad/pl_plus_2.py, which owns no size of the tower that is not here.

One tower, seen from the front: a flat base, two thin upright walls, a heavy roof. The walls bend left and right only.
Physics. Two walls clamped at both ends push the roof back with k = 24 E I / L^3; the roof's own weight on the leaning walls takes
1.2 m g / L away. Roof on this spring: one natural rhythm f0. The card is slid left and right between two books; the motion is stepped
in time (semi-implicit Euler, 1.5 ms) for every simulated home. The paper cross: a strip cannot stretch, so the roof can only move
until one strip is taut (slack / cos of the strip's angle); after that paper and tape act as a stiff spring.
"""
import math

import numpy as np

G = 9.81
# ---- sizes of the tower (mm); the CAD reads them from here ----
W = 76.0          # outside width, left to right
L_WALL = 142.0    # free length of a wall between base and roof
T_WALL = 0.8      # thickness: two printed lines; this is the spring
W_WALL = 5.5      # depth of a wall, front to back
ROOF = (76.0, 16.0, 16.0)   # width, height, depth
BASE_H = 12.0     # height of the base's front edge: the paper strips are taped to it
STROKE = 7.5      # how far the card slides between the books: one pencil, used as a spacer
STRIP_W = 15.0    # paper strip
GAP_TOWERS = 90.0  # clear space between the two towers on the card
THICK = {"t": 1.2, "w": 3.6, "roof_d": 22.4}     # the optional thick tower: walls of 1.2 mm, less deep to keep the swing slow; a deeper and so heavier roof; a pair stays under 90 g

META = {
    "exp": "PL+2", "title": "The Shake Table Towers",
    "response": "how far the roof sways, from its furthest left to its furthest right, seen from the moving card",
    "unit": "mm",
    "booklet_says": "Two equal towers on one card sway alike. With a paper cross on its front, one of them hardly sways while the other still swings.",
}
_ROOF_G = ROOF[0] * ROOF[1] * ROOF[2] * 1.24e-3

INPUTS = {
    "L": {"value": L_WALL, "unit": "mm", "note": "free length of a wall (CAD)"},
    "w": {"value": W_WALL, "unit": "mm", "note": "depth of a wall (CAD)"},
    "roof_g": {"value": round(_ROOF_G, 1), "unit": "g", "note": "roof, printed at 100 % infill (CAD, solid volume)"},
    "stroke": {"value": STROKE, "unit": "mm", "note": "the card slides this far between the books (a pencil laid in the gap sets it)"},
}

ASSUMPTIONS = {
    "t": {"value": T_WALL, "range": (0.74, 0.88), "unit": "mm", "source": "wall of two printed lines on different printers: assumed, not measured"},
    "E": {"value": 3000.0, "range": (2300.0, 3500.0), "unit": "MPa", "source": "stiffness of printed PLA along the lines, brand to brand: assumed, not measured"},
    "fill": {"value": 0.97, "range": (0.90, 1.0), "unit": "-", "source": "real weight against solid at 100 % infill: assumed"},
    "zeta": {"value": 0.03, "range": (0.012, 0.06), "unit": "-", "source": "damping of the plastic, the tape and the card: assumed, not measured"},
    "slack": {"value": 0.8, "range": (0.0, 2.5), "unit": "mm", "source": "how loose a child tapes a paper strip: assumed, not measured"},
    "k_cross": {"value": 1000.0, "range": (300.0, 3000.0), "unit": "N/m", "source": "paper strip with its tape, sideways at the roof: assumed; paper alone is several times stiffer"},
    "stroke_err": {"value": 0.0, "range": (-1.5, 4.0), "unit": "mm", "source": "thinner or thicker pencil, books that shift a little: assumed"},
}

NOISE = {"sway": {"sd": 4.0, "unit": "mm", "what": "a child judges by eye how wide a moving roof swings: assumed, not measured"}}


def inertia(p):
    return p["w"] * p["t"] ** 3 / 12


def mass(p):
    """kg; a little under half of the two walls moves with the roof"""
    return (p["roof_g"] * p["fill"] + 0.37 * 2 * p["L"] * p["w"] * p["t"] * 1.24e-3) / 1000


def k_plain(p):
    """N/m, weight of the roof already taken off"""
    return 24 * p["E"] * inertia(p) / p["L"] ** 3 * 1000 - 1.2 * mass(p) * G / (p["L"] / 1000)


def beat(p):
    k = k_plain(p)
    return math.sqrt(k / mass(p)) / 2 / math.pi if k > 0 else 0.0


def cos_strip():
    """a strip runs from the middle of the base's front edge height to the middle of the roof's, corner to corner"""
    dx, dz = W - 14.0, L_WALL + BASE_H / 2 + ROOF[1] / 2
    return dx / math.hypot(dx, dz)


def strip_length():
    return math.hypot(W - 14.0, L_WALL + BASE_H / 2 + ROOF[1] / 2)


def free_sway(p):
    """left to right, before a strip of the cross is taut"""
    return 2 * p["slack"] / cos_strip()


def strain(p, sway_one_side):
    """largest stretch in a wall, per cent, when the roof is this far to one side"""
    return 100 * 3 * p["t"] * sway_one_side / p["L"] ** 2


def buckling_reserve(p):
    """how many times its roof the plain tower could carry before it slowly folds over"""
    return 24 * p["E"] * inertia(p) / p["L"] ** 3 * 1000 / (1.2 * mass(p) * G / (p["L"] / 1000))


def lean_on_slope(p, deg=1.5):
    k = k_plain(p)
    return 1000 * mass(p) * G * math.sin(math.radians(deg)) / k


RESULTS = {
    "beat": ("natural rhythm of the plain tower", beat, "swings per second"),
    "reserve": ("how many roofs the plain walls could carry before they fold", buckling_reserve, "times"),
    "lean": ("how far the plain tower leans on a table 1.5 degrees out of level", lean_on_slope, "mm"),
    "free": ("sway left with the cross, before a strip is taut", free_sway, "mm"),
    "strain50": ("stretch in a wall with the roof 50 mm to one side", lambda p: strain(p, 50.0), "%"),
}


# ---------------------------------------------------------------- the shaking, many homes at once
def draw(n, seed, **over):
    rng = np.random.default_rng(seed)
    p = {k: np.full(n, float(v["value"])) for k, v in INPUTS.items()}
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*a["range"], n)
    for k, v in over.items():
        p[k] = rng.uniform(*v, n) if isinstance(v, tuple) else np.full(n, float(v))
    p["S"] = np.clip(p["stroke"] + p["stroke_err"], 3, None)
    return rng, p


def rhythm_sweep(rng, n, dur):
    """'slowly at first, then faster and faster': rhythm of the pushing (there and back per second) against time"""
    lo, hi = rng.uniform(0.5, 1.0, n), rng.uniform(2.2, 3.5, n)
    return lambda t: lo + (hi - lo) * min(1.0, t / dur)


def shake(rng, w0, zeta, S, rhythm, dur, gap=None, k_ratio=None, dt=0.0015, beside=None):
    """greatest sway left to right (mm, relative to the card). gap: the roof is free up to +-gap, then a spring k_ratio times the
    tower's mass holds it (the cross). beside: the rhythm of a plain tower to the left on the same card; then the result is
    (sway, how much closer the two roofs came at the worst moment)"""
    n = len(w0)
    x, v = np.zeros(n), np.zeros(n)
    hi, lo = np.zeros(n), np.zeros(n)
    side, t_go, t_next = np.zeros(n), np.full(n, 0.0), np.zeros(n)
    move, half = np.full(n, 0.1), np.full(n, 0.5)
    vg = np.zeros(n)
    xl, vl, near = np.zeros(n), np.zeros(n), np.zeros(n)
    for i in range(int(dur / dt)):
        t = i * dt
        go = t >= t_next
        if go.any():
            f = rhythm(t) * np.clip(1 + rng.normal(0, 0.10, n), 0.7, 1.3)
            h = 0.5 / f
            m = np.minimum(rng.uniform(0.07, 0.18, n), 0.8 * h)      # time the card needs from book to book: assumed
            half, move = np.where(go, h, half), np.where(go, m, move)
            t_go, t_next = np.where(go, t, t_go), np.where(go, t + h, t_next)
            side = np.where(go, 1 - side, side)
        u = (t - t_go) / move
        # smooth start, sudden stop at the book: speed rises as sin over the first 3/4 of the way
        vg_new = np.where(u < 1, (2 * side - 1) * S / move * (math.pi / 2) * np.sin(np.minimum(u, 1) * math.pi), 0.0)
        ag = (vg_new - vg) / dt
        vg = vg_new
        a = -ag - 2 * zeta * w0 * v - w0 ** 2 * x
        if gap is not None:
            over = np.sign(x) * np.maximum(np.abs(x) - gap, 0)
            a = a - k_ratio * over - 2 * 0.08 * np.sqrt(k_ratio) * v * (over != 0)
        v = v + a * dt
        x = x + v * dt
        hi, lo = np.maximum(hi, x), np.minimum(lo, x)
        if beside is not None:
            vl = vl + (-ag - 2 * zeta * beside * vl - beside ** 2 * xl) * dt
            xl = xl + vl * dt
            near = np.maximum(near, xl - x)
    return hi - lo if beside is None else (hi - lo, near)


def omega(p):
    k = 24 * p["E"] * (p["w"] * p["t"] ** 3 / 12) / p["L"] ** 3 * 1000
    m = (p["roof_g"] * p["fill"] + 0.37 * 2 * p["L"] * p["w"] * p["t"] * 1.24e-3) / 1000
    w2 = k / m - 1.2 * G / (p["L"] / 1000)
    return np.sqrt(np.maximum(w2, 0.01)), m, w2 > 0


def homes(n=2000, seed=20261126, dur=12.0, **over):
    rng, p = draw(n, seed, **over)
    w0, m, up = omega(p)
    twin = w0 * (1 + rng.normal(0, 0.03, n))          # the second tower of the same plate
    st = rng.integers(1 << 31)
    run = lambda ww, **k: shake(np.random.default_rng(st), ww, p["zeta"], p["S"], rhythm_sweep(np.random.default_rng(st + 1), n, dur), dur, **k)
    a = run(w0)
    b, near1 = run(twin, beside=w0)
    c, near2 = run(twin, gap=p["slack"] / cos_strip(), k_ratio=p["k_cross"] / m, beside=w0)
    sd = NOISE["sway"]["sd"]
    ra, rb, rc = (np.maximum(x + rng.normal(0, sd, n), 0) for x in (a, b, c))
    clear = up & (ra - rc >= 3 * sd) & (ra >= 2.5 * rc)
    return {"n": n, "f0": w0 / 2 / math.pi, "up": up, "plain": a, "twin": b, "cross": c, "clear": clear,
            "alike": np.maximum(ra, rb) / np.maximum(np.minimum(ra, rb), 1) < 2.0, "crash": np.maximum(near1, near2) > GAP_TOWERS, "near": np.maximum(near1, near2),
            "strain": 300 * p["t"] * a / 2 / p["L"] ** 2}


def own_beat(n=2000, seed=77, **over):
    """9-12: flick the plain tower, tap along, push at that rhythm, then at half of it and at nearly twice"""
    rng, p = draw(n, seed, **over)
    w0, m, up = omega(p)
    f = w0 / 2 / math.pi * (1 + rng.normal(0, 0.07, n))
    out = {}
    for name, k in (("half", 0.5), ("own", 1.0), ("fast", 1.7)):
        out[name] = shake(np.random.default_rng(5), w0, p["zeta"], p["S"], lambda t, k=k: np.minimum(k * f, 4.0), 6.0)
    return {**out, "ok": (out["own"] > out["half"] + 8) & (out["own"] > out["fast"] + 8)}


def straw_tower(n=2000, seed=3):
    """the prepared design: three floors of four 100 mm straws in printed sockets, six coins in the roof box"""
    rng = np.random.default_rng(seed)
    paper = rng.random(n) < 0.6
    d = rng.uniform(5, 8, n)
    wall = np.where(paper, rng.uniform(0.35, 0.6, n), rng.uniform(0.12, 0.2, n))
    E = np.where(paper, rng.uniform(1500, 4000, n), rng.uniform(1200, 1800, n))
    k1 = 4 * 12 * E * math.pi / 8 * d ** 3 * wall / 100 ** 3 * 1000 * rng.uniform(0.3, 1.0, n)   # the sockets give a little
    w0 = np.sqrt(k1 / 3 / rng.uniform(0.035, 0.065, n))
    play = 2 * 300 * rng.uniform(0.0, 0.3, n) / 8       # loose straws lean in 8 mm deep sockets, left to right at the roof
    S = STROKE + rng.uniform(-1.5, 4, n)
    a = shake(np.random.default_rng(4), w0, rng.uniform(0.03, 0.10, n), S, rhythm_sweep(np.random.default_rng(6), n, 12.0), 12.0, dt=0.0008)
    c = np.minimum(a, 2.5) + rng.uniform(0, 5, n)
    tot = a + play
    sd = NOISE["sway"]["sd"]
    ra, rc = tot + rng.normal(0, sd, n), np.maximum(c + rng.normal(0, sd, n), 0)
    return {"f0": w0 / 2 / math.pi, "plain": a, "clear": (ra - rc >= 3 * sd) & (ra >= 2.5 * rc), "paper": paper}


CARD_WALL = {"t": (0.30, 0.60), "E": (1500.0, 5000.0), "w": 15.0, "slack": (0.0, 2.5)}   # walls cut from a cereal box: assumed


def q(a, lo=5, hi=95):
    return [float(x) for x in np.percentile(a, [lo, 50, hi])]


def extra(ex, p0, seed):
    pc = lambda a: f"{100 * np.mean(a):.0f} %"
    r3 = lambda a: "{:.0f} to {:.0f} (middle {:.0f})".format(q(a)[0], q(a)[2], q(a)[1])
    h = homes(seed=seed)
    L = [f"## Simulated homes ({h['n']}, every assumption, the child's pushing and the child's eye drawn at once)", "",
         "The card is pushed slowly at first, then faster and faster, for 12 seconds. Clear means: the plain tower sways at least 12 mm more than the "
         "other (three times a child's error by eye) and at least 2.5 times as far.", "",
         "| arrangement | difference clear in | plain tower sways, mm (9 of 10 homes) | with the cross, mm |", "|---|---|---|---|"]
    row = lambda name, d: L.append(f"| {name} | {pc(d['clear'])} | {r3(d['plain'])} | {r3(d['cross']) if 'cross' in d else ''} |")
    row("**chosen: printed towers, paper cross**", h)
    row("the same, the roof printed at the stock 15 % infill (about 40 % of the weight)", homes(seed=seed, fill=(0.33, 0.45)))
    row("the same, the optional thick towers (1.2 mm walls, deeper roof)", homes(seed=seed, t=(1.13, 1.28), w=THICK["w"], roof_g=_ROOF_G * THICK["roof_d"] / ROOF[2]))
    row("the same, strips taped very loosely (3 to 6 mm)", homes(seed=seed, slack=(3.0, 6.0)))
    c = homes(seed=seed, **CARD_WALL)
    row(f"the same tower with walls cut from a cereal box; {pc(~c['up'])} of them fold under the roof at once", c)
    s = straw_tower()
    row(f"prepared design: 3-floor straw tower, 6 coins in the roof (rhythm {q(s['f0'])[0]:.0f} to {q(s['f0'])[2]:.0f} per second, too fast for a hand)", s)
    o = own_beat()
    L += ["", f"- Both plain towers look alike in the first run (within a factor of 2, by eye): {pc(h['alike'])}.",
          f"- Natural rhythm {q(h['f0'])[0]:.1f} to {q(h['f0'])[2]:.1f} swings per second, middle {q(h['f0'])[1]:.1f}. The plain tower stands by itself in {pc(h['up'])} of homes.",
          f"- The two roofs come up to {q(h['near'])[2]:.0f} mm closer to each other (95 of 100 homes); {GAP_TOWERS:.0f} mm lie between them. They touch in {pc(h['crash'])}. Largest stretch in a wall in any home: {h['strain'].max():.1f} %.",
          f"- 9-12, sway at half the tower's own rhythm {r3(o['half'])} mm, at its own rhythm {r3(o['own'])} mm, at 1.7 times {r3(o['fast'])} mm; "
          f"own rhythm sways most, by 8 mm or more, in {pc(o['ok'])}.",
          "", "All results are modelled, not bench-tested."]
    return L
