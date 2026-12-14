"""DY-1 expected-result model (stage 1, run 5, s1r5-DY-1, 2026-12-04): Straw Rocket Range, one factor.
Factor = launch angle, set by which printed top is pushed into the bottle: top 10, top 45 or top 75 (10°, 45°, 75°).
Response = distance from the launch line (the tape line on the floor that the front of the bottle touches) to the
nose of the rocket where it stops on the floor (where the child puts the paper marker).
Physics: point-mass flight with quadratic air drag (tools/expect.rk4); one squeeze gives the rocket about the same
kinetic energy E whichever top is used, so the launch speed is sqrt(2E/m); after it touches the floor the rocket slides
a little (a fraction e of its forward speed is kept, then stopped by friction).
Effect size modelled, not bench-tested. Nothing here was measured.
"""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import expect

META = {"exp": "DY-1", "title": "Straw Rocket Range (three tops: 10°, 45°, 75°)",
        "response": "distance from the launch line to the rocket's nose where it stops on the floor", "unit": "m",
        "booklet_says": "top 45 lands farthest; tops 10 and 75 both land shorter (Grown-up check What to expect: about 2 to 5 m for top 45)"}

INPUTS = {
    "angle_deg": {"value": 45.0, "unit": "°", "note": "the top in the bottle: 10, 45 or 75 (the angle of its launch tube above the floor)"},
    "tube_free_m": {"value": 0.075, "unit": "m", "note": "launch tube length outside the top's head (planned CAD value)"},
    "head_m": {"value": 0.018, "unit": "m", "note": "height of the top's head above the bottle mouth (planned)"},
    "bottle_r_m": {"value": 0.032, "unit": "m", "note": "half the width of a 500 ml bottle (the front of the bottle touches the launch line)"},
    "diam_mm": {"value": 8.4, "unit": "mm", "note": "rocket outside diameter: rolled on the 8.0 mm former, two layers of paper"},
}
ASSUMPTIONS = {
    "energy_j": {"value": 0.030, "range": (0.018, 0.050), "unit": "J",
                 "source": "kinetic energy one firm two-hand squeeze gives the rocket (about 5-15 kPa on the rocket's 50 mm2 over the 75 mm tube, less the air that leaks past): assumed, not measured"},
    "mass_g": {"value": 1.3, "range": (1.0, 1.8), "unit": "g",
               "source": "printer paper strip 100 x 60 mm (about 0.5 g) + tape for seam, nose and two tape fins (0.5-1.2 g): estimated, not weighed"},
    "cd": {"value": 1.2, "range": (0.8, 2.0), "unit": "–",
           "source": "drag coefficient on the frontal area, tape fins and a folded nose included: assumed, not measured"},
    "bottle_h_m": {"value": 0.20, "range": (0.17, 0.23), "unit": "m",
                   "source": "height of a 500 ml water or drinks bottle to its mouth: typical range, not measured"},
    "slide_keep": {"value": 0.15, "range": (0.0, 0.35), "unit": "–",
                   "source": "fraction of the forward speed kept as a slide after the nose touches (0 on grass or a rug): assumed, not measured"},
    "mu_floor": {"value": 0.45, "range": (0.3, 0.7), "unit": "–", "source": "paper on floor sliding friction: assumed, not measured"},
}
NOISE = {
    "squeeze": {"sd": 0.15, "unit": "× the energy (relative)", "what": "squeeze-to-squeeze variation of one child's 'one hard clap': assumed, not measured"},
    "tilt": {"sd": 3.0, "unit": "°", "what": "the bottle leans a little while it is squeezed: assumed, not measured"},
    "marker": {"sd": 0.10, "unit": "m", "what": "6-8: the paper marker put by the rocket's nose"},
    "feet": {"sd": 0.15, "unit": "m", "what": "9-12: counting heel-to-toe steps from the launch line to the marker (about half a foot either way)"},
}
G = 9.81
RHO = 1.2


def flight(p, angle=None, energy=None):
    """Returns (x_touch, x_stop, apex_h, vx_touch, t_flight), all from the launch line on the floor."""
    th_deg = p["angle_deg"] if angle is None else angle
    E = p["energy_j"] if energy is None else energy
    m = p["mass_g"] / 1000.0
    v0 = math.sqrt(2 * E / m)
    A = math.pi * (p["diam_mm"] / 2000.0) ** 2
    c = 0.5 * RHO * p["cd"] * A / m
    th = math.radians(th_deg)
    x0 = -p["bottle_r_m"] + p["tube_free_m"] * math.cos(th)
    y0 = p["bottle_h_m"] + p["head_m"] + p["tube_free_m"] * math.sin(th)

    def f(y):
        v = math.hypot(y[2], y[3])
        return (y[2], y[3], -c * v * y[2], -G - c * v * y[3])
    # classic RK4 (the same scheme as tools/expect.rk4), stopped at the floor so the simulated homes run fast
    dt = 0.002
    y = (x0, y0, v0 * math.cos(th), v0 * math.sin(th))
    t, apex = 0.0, y0
    while t < 6.0:
        k1 = f(y)
        k2 = f(tuple(y[i] + dt / 2 * k1[i] for i in range(4)))
        k3 = f(tuple(y[i] + dt / 2 * k2[i] for i in range(4)))
        k4 = f(tuple(y[i] + dt * k3[i] for i in range(4)))
        yn = tuple(y[i] + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(4))
        apex = max(apex, yn[1])
        if y[1] >= 0 > yn[1]:
            k = y[1] / (y[1] - yn[1])
            xt = y[0] + (yn[0] - y[0]) * k
            vx = y[2] + (yn[2] - y[2]) * k
            slide = (p["slide_keep"] * vx) ** 2 / (2 * p["mu_floor"] * G)
            return xt, xt + slide, apex, vx, t + dt * k
        y, t = yn, t + dt
    return y[0], y[0], apex, y[2], 6.0


def distance(p):
    return flight(p)[1]


def d_at(a):
    return lambda p: flight(p, angle=a)[1]


def _open_nose(p, frac):
    """Open nose: the air rushes through the rocket; it gets only a small push (frac of E) and drops near the bottle."""
    return flight(p, energy=frac * p["energy_j"])[1]


OPEN_NOSE_FRAC = (0.01, 0.06)   # share of the closed-nose energy with an open nose: assumed, not measured

RESULTS = {
    "d10": ("top 10", d_at(10.0), "m"),
    "d15": ("15° (not printed; for the curve)", d_at(15.0), "m"),
    "d45": ("top 45", d_at(45.0), "m"),
    "d75": ("top 75", d_at(75.0), "m"),
    "d30": ("30° (not printed; for the curve)", d_at(30.0), "m"),
    "d60": ("60° (not printed; for the curve)", d_at(60.0), "m"),
    "apex75": ("highest point, top 75", lambda p: flight(p, angle=75.0)[2], "m"),
    "touch45": ("top 45, where the nose first touches", lambda p: flight(p, angle=45.0)[0], "m"),
    "open_nose": ("open nose (the planned failure), top 45, 6 % of the push", lambda p: _open_nose(dict(p, angle_deg=45.0), OPEN_NOSE_FRAC[1]), "m"),
}


def _ranges():
    return {k: v["range"] for k, v in ASSUMPTIONS.items()}


def _try(p, angle, rng, read_sd):
    e = p["energy_j"] * max(0.2, 1 + rng.gauss(0, NOISE["squeeze"]["sd"]))
    a = angle + rng.gauss(0, NOISE["tilt"]["sd"])
    return flight(p, angle=a, energy=e)[1] + rng.gauss(0, read_sd)


def _home_effect(p, rng, tries, read_sd, n=60):
    """Effect = d45 - the longer of d10 and d75 (true values); noise = sd of (one reading of 45 - one reading of the other),
    each reading the middle value of `tries` tries. Returns ratio and the share of simulated sessions where 45 is seen farthest."""
    t = {a: flight(p, angle=a)[1] for a in (10.0, 45.0, 75.0)}
    rival = 10.0 if t[10.0] >= t[75.0] else 75.0
    eff = t[45.0] - t[rival]
    diffs, wins = [], 0
    for _ in range(n):
        r = {}
        for a in (10.0, 45.0, 75.0):
            xs = sorted(_try(p, a, rng, read_sd) for _ in range(tries))
            r[a] = xs[len(xs) // 2]
        diffs.append(r[45.0] - r[rival])
        wins += (r[45.0] > r[10.0] and r[45.0] > r[75.0])
    st = expect.stats(diffs)
    return eff, st["sd"], wins / n, t


def extra(ex, p0, seed):
    rng = random.Random(seed)
    L = ["## The comparison the child makes: does top 45 land farthest?", ""]
    for band, tries, read_sd in (("6–8, three tries per top, the middle paper marker of three", 3, NOISE["marker"]["sd"]),
                                 ("9–12, three tries per top, the middle value, heel-to-toe steps", 3, NOISE["feet"]["sd"])):
        n_homes = 200
        cl = mg = nv = 0
        win_all = []
        worst = None
        for _ in range(n_homes):
            p = dict(p0)
            for k, (lo, hi) in _ranges().items():
                p[k] = rng.uniform(lo, hi)
            eff, sd, win, t = _home_effect(p, rng, tries, read_sd, n=30)
            r, v = ex.observable(eff, sd)
            cl += v == "clear"; mg += v == "marginal"; nv += v == "not visible"
            win_all.append(win)
            if worst is None or r < worst[0]:
                worst = (r, v, {k: round(p[k], 3) for k in ASSUMPTIONS}, t)
        effn, sdn, winn, tn = _home_effect(dict(p0), rng, tries, read_sd, n=400)
        rn, vn = ex.observable(effn, sdn)
        L += [f"### {band}", "",
              f"- Nominal home: top 10 {tn[10.0]:.2f} m, top 45 {tn[45.0]:.2f} m, top 75 {tn[75.0]:.2f} m; "
              f"top 45 minus the longer of the other two = {effn:.2f} m against a noise (sd of the difference as read) of {sdn:.2f} m: ratio {rn:.1f}, **{vn}**; "
              f"top 45 is seen farthest of the three in {100 * winn:.0f} % of sessions.",
              f"- Simulated homes ({n_homes}, every assumption drawn over its range at once): clear {100.0 * cl / n_homes:.1f} %, "
              f"marginal {100.0 * mg / n_homes:.1f} %, not visible {100.0 * nv / n_homes:.1f} % "
              f"(rule: not visible under 5 %, clear in at least two thirds; HUMAN_DIRECTIVES 25, Q-042.3).",
              f"- Top 45 seen farthest of the three, averaged over the simulated homes: {100 * sum(win_all) / len(win_all):.0f} % of sessions.",
              f"- Worst simulated home: ratio {worst[0]:.1f} ({worst[1]}) at {worst[2]}; true distances 10/45/75: "
              f"{worst[3][10.0]:.2f} / {worst[3][45.0]:.2f} / {worst[3][75.0]:.2f} m.", ""]
    # every assumption at its worst at once (for the 45-vs-rival effect: low energy, heavy, high drag, long slide)
    pw = dict(p0, energy_j=0.018, mass_g=1.8, cd=2.0, slide_keep=0.35, mu_floor=0.3, bottle_h_m=0.23)
    effw, sdw, winw, tw = _home_effect(pw, rng, 3, NOISE["marker"]["sd"], n=400)
    rw, vw = ex.observable(effw, sdw)
    L += ["### Every assumption at its worst at the same time (6–8, three tries, the middle marker)", "",
          f"- energy 0.018 J, 1.8 g, cd 2.0, slide 0.35 on mu 0.3, bottle 0.23 m: 10/45/75 = {tw[10.0]:.2f} / {tw[45.0]:.2f} / {tw[75.0]:.2f} m; "
          f"effect {effw:.2f} m, noise {sdw:.2f} m, ratio {rw:.1f}: **{vw}**; top 45 seen farthest in {100 * winw:.0f} % of sessions.", ""]
    # the lane and the ceiling: the farthest and highest any home can see
    pf = dict(p0, energy_j=0.050 * 1.3, mass_g=1.0, cd=0.8, slide_keep=0.35, mu_floor=0.3, bottle_h_m=0.23)
    far = max(flight(pf, angle=a)[1] for a in (10.0, 30.0, 45.0))
    hi = flight(pf, angle=75.0 + 6.0)[2]
    L += ["## The lane and the ceiling (safety sizes)", "",
          f"- Farthest landing any simulated home can see (energy 0.050 J and a squeeze 30 % harder than that, 1.0 g, cd 0.8, long slide): {far:.2f} m.",
          f"- Highest point, top 75 leaning 6° back, same corner: {hi:.2f} m above the floor.",
          f"- Nominal highest point, top 75: {flight(dict(p0), angle=75.0)[2]:.2f} m.", ""]
    # the planned failure: open nose
    lo_o, hi_o = [], []
    for e in ASSUMPTIONS["energy_j"]["range"]:
        for m in ASSUMPTIONS["mass_g"]["range"]:
            q = dict(p0, energy_j=e, mass_g=m)
            lo_o.append(_open_nose(dict(q, angle_deg=45.0), OPEN_NOSE_FRAC[0]))
            hi_o.append(_open_nose(dict(q, angle_deg=45.0), OPEN_NOSE_FRAC[1]))
    closed_lo = min(flight(dict(p0, energy_j=e, mass_g=m, cd=2.0), angle=45.0)[1]
                    for e in ASSUMPTIONS["energy_j"]["range"] for m in ASSUMPTIONS["mass_g"]["range"])
    worst_open = max(hi_o)
    # simulated homes: the story's first try (open nose, one try) against the next try with the nose taped (one try)
    rng2 = random.Random(seed + 7)
    cl = mg = nv = 0
    nh = 200
    for _ in range(nh):
        p = dict(p0)
        for k, (lo, hi) in _ranges().items():
            p[k] = rng2.uniform(lo, hi)
        frac = rng2.uniform(*OPEN_NOSE_FRAC)
        eff = flight(p, angle=45.0)[1] - flight(p, angle=45.0, energy=frac * p["energy_j"])[1]
        ds = []
        for _ in range(30):
            ds.append(_try(p, 45.0, rng2, NOISE["marker"]["sd"])
                      - (flight(p, angle=45.0 + rng2.gauss(0, NOISE["tilt"]["sd"]),
                                energy=frac * p["energy_j"] * max(0.2, 1 + rng2.gauss(0, NOISE["squeeze"]["sd"])))[1]
                         + rng2.gauss(0, NOISE["marker"]["sd"])))
        v = ex.observable(eff, expect.stats(ds)["sd"])[1]
        cl += v == "clear"; mg += v == "marginal"; nv += v == "not visible"
    L += ["## The planned failure: an open nose", "",
          f"- With the nose open the air rushes out of the front; the rocket keeps {OPEN_NOSE_FRAC[0]:.0%} to {OPEN_NOSE_FRAC[1]:.0%} of the push (assumed, not measured).",
          f"- Open nose, top 45: {min(lo_o):.2f} to {worst_open:.2f} m from the launch line (the bottle's front is at 0; the tube tip is about {(-p0['bottle_r_m'] + p0['tube_free_m'] * math.cos(math.radians(45))):.2f} m).",
          f"- Closed nose, top 45, shortest corner (low energy, heavy, cd 2.0): {closed_lo:.2f} m.",
          f"- Simulated homes ({nh}; one open-nose try against one taped try, squeeze and tilt noise on both): clear {100.0 * cl / nh:.1f} %, "
          f"marginal {100.0 * mg / nh:.1f} %, not visible {100.0 * nv / nh:.1f} %.",
          ""]
    return L
