"""DY+1 expected-result model: which higher hole lands a straw rocket nearer the target that hole 30 reached, hole 60 or hole 80?
Read by tools/expect.py. The launch points come from experiments/DY+1/cad/dy_plus_1.py (its main() compares them with this file).

Physics: the point-mass flight with air drag of experiments/DY-1/model.py (same rocket, same launch height, same puff), and four
things that model leaves out: the rocket is lifted along the straw (a steep hole costs a little push), a light wind, a drift of the
puffs over the session (practice or tiredness), and a hole or straw that sits a little off its angle for the whole session.
Response: distance on the ground from the launch line to the rocket's nose where it stops (where the marker goes).
Effect sizes are modelled, not bench-tested. Nothing here was measured.
"""
import numpy as np

G, RHO = 9.81, 1.2
HOLES = (30.0, 60.0, 80.0)
STEP_M = 0.7            # one big step of a grown-up, the yardstick on the card (assumed)

META = {"exp": "DY+1", "title": "Two Paths to the Target (holes 30, 60 and 80; the child's own breath)",
        "response": "distance from the launch line to the rocket's nose where it stops", "unit": "m",
        "booklet_says": "hole 60 lands nearer the target (the middle marker of hole 30) than hole 80; its rocket flies about twice as high as hole 30's"}
INPUTS = {
    "angle_deg": {"value": 30.0, "unit": "°", "note": "the one thing that changes: the hole, 30, 60 or 80 degrees above the ground"},
    "front_m": {"value": 0.130, "unit": "m", "note": "back end of the hole to the straw's tip: 30 mm hole + 100 mm of straw (CAD)"},
    "hole_h_m": {"value": 0.100, "unit": "m", "note": "back end of every hole above the ground (CAD)"},
    "hole_x_m": {"value": -0.040, "unit": "m", "note": "back end of every hole behind the launch line (CAD)"},
    "diam_mm": {"value": 7.9, "unit": "mm", "note": "rocket outside, rolled on the 7.5 mm former"},
    "slide_on_m": {"value": 0.085, "unit": "m", "note": "length of straw inside the rocket: the puff pushes over this length"},
}
ASSUMPTIONS = {
    "energy_j": {"value": 0.015, "range": (0.008, 0.030), "unit": "J", "source": "push of one short, hard puff, as in experiments/DY-1/model.py: assumed, not measured"},
    "mass_g": {"value": 1.3, "range": (1.0, 1.8), "unit": "g", "source": "paper strip 100 x 60 mm and tape, as in DY-1: estimated, not weighed"},
    "cd": {"value": 1.2, "range": (0.8, 3.0), "unit": "–", "source": "drag on the frontal area; the upper end (DY-1 has 2.0) covers a rocket that wobbles: assumed"},
    "slide_keep": {"value": 0.15, "range": (0.0, 0.35), "unit": "–", "source": "share of the forward speed kept as a slide after landing, as in DY-1: assumed"},
    "mu_floor": {"value": 0.45, "range": (0.3, 0.7), "unit": "–", "source": "paper on paving, as in DY-1: assumed"},
    "wind": {"value": 0.0, "range": (-0.5, 0.5), "unit": "m/s", "source": "steady light wind along the lane close to the ground: assumed"},
    "drift": {"value": 0.0, "range": (-0.3, 0.3), "unit": "× the push", "source": "change of the puff from the first to the ninth: assumed"},
}
NOISE = {
    "puff": {"sd": 0.25, "unit": "× the push", "what": "one puff against the next, as in DY-1: assumed"},
    "tilt": {"sd": 2.0, "unit": "°", "what": "straw a little crooked in its hole, each puff, as in DY-1: assumed"},
    "hole": {"sd": 1.5, "unit": "°", "what": "hole or straw off its angle for the whole session: assumed"},
    "gust": {"sd": 0.2, "unit": "m/s", "what": "wind, one puff against the next: assumed"},
    "marker": {"sd": 0.10, "unit": "m", "what": "putting the marker at the nose, as in DY-1: assumed"},
}


def fly(angle, energy, p, wind=None, dt=0.005):
    """arrays or numbers in; returns (stop m, highest point m, time in the air s)"""
    angle, energy, m, cd, w, keep, mu = np.broadcast_arrays(*[np.atleast_1d(np.asarray(v, float)) for v in (
        angle, energy, p["mass_g"] / 1000, p["cd"], p["wind"] if wind is None else wind, p["slide_keep"], p["mu_floor"])])
    th = np.radians(angle)
    e = np.maximum(energy - m * G * p["slide_on_m"] * np.sin(th), 1e-4)
    v = np.sqrt(2 * e / m)
    c = 0.5 * RHO * cd * np.pi * (p["diam_mm"] / 2000) ** 2 / m
    x, y = p["hole_x_m"] + p["front_m"] * np.cos(th), p["hole_h_m"] + p["front_m"] * np.sin(th)
    vx, vy = v * np.cos(th), v * np.sin(th)
    done, xt, vt, tt, top = np.zeros(x.shape, bool), x.copy(), vx.copy(), np.zeros(x.shape), y.copy()

    def acc(vx, vy):
        s = np.hypot(vx - w, vy)
        return -c * s * (vx - w), -G - c * s * vy
    for i in range(1200):
        ax, ay = acc(vx, vy)
        mx, my = vx + ax * dt / 2, vy + ay * dt / 2
        ax, ay = acc(mx, my)
        nx, ny = x + mx * dt, y + my * dt
        hit = ~done & (ny <= 0)
        k = np.where(hit, y / np.where(y - ny == 0, 1, y - ny), 0)
        xt, vt, tt = np.where(hit, x + (nx - x) * k, xt), np.where(hit, vx, vt), np.where(hit, (i + k) * dt, tt)
        done |= hit
        top = np.where(done, top, np.maximum(top, ny))
        x, y, vx, vy = nx, ny, vx + ax * dt, vy + ay * dt
        if done.all():
            break
    return xt + np.sign(vt) * (keep * vt) ** 2 / (2 * mu * G), top, tt


def one(angle, k=0):
    return lambda p: float(fly(angle, p["energy_j"], p)[k][0])


RESULTS = {
    "d30": ("hole 30 (the target)", one(30.0), "m"), "d60": ("hole 60", one(60.0), "m"), "d80": ("hole 80", one(80.0), "m"),
    "d45": ("45° (not on this launcher)", one(45.0), "m"),
    "top30": ("highest point, hole 30", one(30.0, 1), "m"), "top60": ("highest point, hole 60", one(60.0, 1), "m"),
    "top80": ("highest point, hole 80", one(80.0, 1), "m"),
    "t30": ("time in the air, hole 30", one(30.0, 2), "s"), "t60": ("time in the air, hole 60", one(60.0, 2), "s"), "t80": ("time in the air, hole 80", one(80.0, 2), "s"),
}


def homes(p0, seed, holes=HOLES, tries=3, n=4000, soft=1.0, rounds=False, ranges=None, puff=None):
    """n homes, every assumption drawn at once; per hole `tries` puffs, the middle one counts. Returns distances (3, n), tops (3, n)."""
    rng = np.random.default_rng(seed)
    p = dict(p0)
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*(ranges or {}).get(k, a["range"]), n)
    sd = lambda k: NOISE[k]["sd"]
    D, T, last = [], [], len(holes) * tries - 1
    for i, a in enumerate(holes):
        off, d, t = rng.normal(0, sd("hole"), n), [], []
        for j in range(tries):
            at = (j * len(holes) + i if rounds else i * tries + j) / max(last, 1) - 0.5
            e = soft * p["energy_j"] * np.maximum(0.2, 1 + p["drift"] * at + rng.normal(0, puff or sd("puff"), n))
            s, top, _ = fly(a + off + rng.normal(0, sd("tilt"), n), e, p, wind=p["wind"] + rng.normal(0, sd("gust"), n))
            d.append(s + rng.normal(0, sd("marker"), n))
            t.append(top)
        D.append(np.median(d, 0))
        T.append(np.median(t, 0))
    return np.array(D), np.array(T)


def summary(D, T):
    a, b, c = D
    gb, gc = abs(b - a), abs(c - a)
    pc = lambda x: round(100 * float(np.mean(x)), 1)
    q = lambda v: [round(float(x), 2) for x in np.percentile(v, (10, 50, 90))]
    return {"nearer": pc(gb < gc), "nearer_half_m": pc(gc - gb > 0.5), "step": pc(gb < STEP_M), "short80": pc(c < a), "short60": pc(b < a),
            "higher60": pc(T[1] > 1.3 * T[0]), "d": [q(v) for v in D], "top": [q(v) for v in T], "gap60": q(gb), "gap80": q(gc),
            "top_ratio": q(T[1] / T[0]), "share80": q(c / a)}


ARRANGEMENTS = [
    ("**this card:** target from hole 30, then holes 60 and 80, three puffs each", {}),
    ("the same, one puff for each hole", {"tries": 1}),
    ("the same, taking turns between the holes", {"rounds": True}),
    ("the triage's holes: target from hole 30, then 45 and 60", {"holes": (30.0, 60.0, 45.0)}),
    ("holes 30, 55 and 80", {"holes": (30.0, 55.0, 80.0)}),
]
CHECKS = [
    ("very uneven puffs, 40 % instead of 25 %", {"puff": 0.40}),
    ("windy, up to 1.5 m/s along the lane", {"ranges": {"wind": (-1.5, 1.5)}}),
    ("weak puffs only, 0.005 to 0.010 J", {"ranges": {"energy_j": (0.005, 0.010)}}),
    ("soft puffs for all nine, half the push", {"soft": 0.5}),
]


def extra(ex, p0, seed):
    f = lambda t: " / ".join(f"{x:g}" for x in t)
    H = ["| arrangement | hole 60 nearer the target | nearer by over 0.5 m | hole 60 within one big step (0.7 m) | hole 30 / 60 / 80, middle home, m |", "|---|---|---|---|---|"]
    L = ["## Simulated homes (4000 each, every assumption drawn over its range at once, the middle marker of three counts)", ""] + H
    for name, kw in ARRANGEMENTS + CHECKS:
        s = summary(*homes(p0, seed, **kw))
        col = [d[1] for d in s["d"]]
        note = " (here the rival is hole 45, not 80)" if "triage" in name else ""
        L.append(f"| {name}{note} | {s['nearer']:g} % | {s['nearer_half_m']:g} % | {s['step']:g} % | {f(col)} |")
    D, T = homes(p0, seed)
    s = summary(D, T)
    # the older 2-paths plan: do holes 30 and 60 land nearer each other than either to 45?
    a, b, c = homes(p0, seed, holes=(30.0, 60.0, 45.0))[0]
    old = 100 * float(np.mean(abs(a - b) < np.minimum(abs(a - c), abs(b - c))))
    Ds, _ = homes(p0, seed, soft=0.5)
    pf = dict(p0, energy_j=0.045, mass_g=1.0, cd=0.8, slide_keep=0.35, mu_floor=0.3, wind=0.5)
    far = max(float(fly(x, 0.045, pf)[0][0]) for x in (30, 35, 40, 45))
    top = float(fly(86.0, 0.045, pf)[1][0])
    L += ["", "## What the family sees (this card; 1 of 10 homes below / middle home / 1 of 10 above)", "",
          f"- Distance from the launch line: hole 30 {f(s['d'][0])} m, hole 60 {f(s['d'][1])} m, hole 80 {f(s['d'][2])} m.",
          f"- From the target: hole 60 {f(s['gap60'])} m, hole 80 {f(s['gap80'])} m. Hole 60 lands short of the target in {s['short60']:g} % of homes, hole 80 in {s['short80']:g} %.",
          f"- Hole 80 lands at {f(s['share80'])} of the target's distance.",
          f"- Highest point: hole 30 {f(s['top'][0])} m, hole 60 {f(s['top'][1])} m, hole 80 {f(s['top'][2])} m. Hole 60 against hole 30: {f(s['top_ratio'])} times as high; at least 1.3 times in {s['higher60']:g} % of homes.",
          f"- 45° beside 30° and 60° (the triage's three holes): 30 and 60 land nearer each other than either to 45 in only {old:.0f} % of homes.",
          f"- Half the push for all nine: the target moves to {100 * float(np.median(Ds[0] / D[0])):.0f} % of its distance; hole 60 stays nearer than hole 80 in {summary(Ds, T)['nearer']:g} % of homes; "
          f"both 30 and 60 land shorter than before in {100 * float(np.mean((Ds[0] < D[0]) & (Ds[1] < D[1]))):.0f} %.",
          "", "## Lane and height (safety)", "",
          f"- Farthest landing at the most powerful corner (0.030 J and a puff 50 % harder, 1.0 g, little drag, long slide, wind behind): {far:.1f} m.",
          f"- Highest point at the same corner, hole 80 with the straw 6° steeper: {top:.1f} m.", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
