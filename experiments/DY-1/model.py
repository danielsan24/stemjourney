"""DY-1 expected-result model (stage 1, run 7, s1-r7-DY-1, 2026-12-10): Straw Rocket Range, one factor, NO bottle
(HUMAN_DIRECTIVES 29, Q-043 (c)). The child blows one short, hard puff through their own drinking straw; the long arm of a
bendy straw lies in one of three holes of the printed launcher: hole 5, hole 45 or hole 80 (5°, 45°, 80° above the ground).
Response = distance from the launch line (the tape line on the ground that the front edge of the launcher's foot
touches) to the nose of the rocket where it stops (where the child puts the paper marker).
Physics: point-mass flight with quadratic air drag (tools/expect.rk4); one puff gives the rocket about the same
kinetic energy E whichever hole is used, so the launch speed is sqrt(2E/m); after it touches the ground the rocket
slides a little (a fraction e of its forward speed is kept, then stopped by friction).
Effect size modelled, not bench-tested. Nothing here was measured.
"""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import expect

META = {"exp": "DY-1", "title": "Straw Rocket Range (one launcher, three holes: 5°, 45°, 80°; the child blows through their own straw)",
        "response": "distance from the launch line to the rocket's nose where it stops on the floor", "unit": "m",
        "booklet_says": "hole 45 lands farthest; holes 5 and 80 both land shorter (What to expect, grown-up only)"}

INPUTS = {
    "angle_deg": {"value": 45.0, "unit": "°", "note": "the hole the straw lies in: 5, 45 or 80 (the straw's angle above the ground)"},
    "front_m": {"value": 0.130, "unit": "m", "note": "from the back end of the hole to the straw's tip: 30 mm hole + 100 mm of straw in front (the rocket, about 85 mm, sits on it; planned)"},
    "hole_h_m": {"value": 0.100, "unit": "m", "note": "height of the back end of each hole above the ground (the bendy straw's bend sits just behind it; planned CAD value)"},
    "hole_x_m": {"value": -0.040, "unit": "m", "note": "the back end of each hole behind the launch line (the foot's front edge touches the line; planned)"},
    "diam_mm": {"value": 7.9, "unit": "mm", "note": "rocket outside diameter: rolled on the 7.5 mm former, two layers of paper"},
}
ASSUMPTIONS = {
    "energy_j": {"value": 0.015, "range": (0.008, 0.030), "unit": "J",
                 "source": "kinetic energy one short, hard puff of a child gives the rocket (about 2-6 kPa of mouth pressure on the rocket's 44 mm2 over about 85 mm of straw, less the air that leaks past the paper): assumed, not measured"},
    "mass_g": {"value": 1.3, "range": (1.0, 1.8), "unit": "g",
               "source": "printer paper strip 100 x 60 mm (about 0.5 g) + tape for seam, nose and two tape fins (0.5-1.2 g): estimated, not weighed"},
    "cd": {"value": 1.2, "range": (0.8, 2.0), "unit": "–",
           "source": "drag coefficient on the frontal area, tape fins and a folded nose included: assumed, not measured"},
    "slide_keep": {"value": 0.15, "range": (0.0, 0.35), "unit": "–",
                   "source": "fraction of the forward speed kept as a slide after the nose touches (0 on grass): assumed, not measured"},
    "mu_floor": {"value": 0.45, "range": (0.3, 0.7), "unit": "–", "source": "paper on paving sliding friction: assumed, not measured"},
}
NOISE = {
    "squeeze": {"sd": 0.25, "unit": "× the energy (relative)", "what": "puff-to-puff variation of one child's 'one short, hard puff' (key kept from run 5): assumed, not measured"},
    "tilt": {"sd": 2.0, "unit": "°", "what": "the straw sits a little crooked in its hole (play of a thin straw): assumed, not measured"},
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
    x0 = p["hole_x_m"] + p["front_m"] * math.cos(th)
    y0 = p["hole_h_m"] + p["front_m"] * math.sin(th)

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
    "d5": ("hole 5", d_at(5.0), "m"),
    "d15": ("15° (not printed; for the curve)", d_at(15.0), "m"),
    "d45": ("hole 45", d_at(45.0), "m"),
    "d80": ("hole 80", d_at(80.0), "m"),
    "d30": ("30° (not printed; for the curve)", d_at(30.0), "m"),
    "d60": ("60° (not printed; for the curve)", d_at(60.0), "m"),
    "apex75": ("highest point, hole 80", lambda p: flight(p, angle=80.0)[2], "m"),
    "touch45": ("hole 45, where the nose first touches", lambda p: flight(p, angle=45.0)[0], "m"),
    "open_nose": ("open nose (the planned failure), hole 45, 6 % of the push", lambda p: _open_nose(dict(p, angle_deg=45.0), OPEN_NOSE_FRAC[1]), "m"),
}


def _ranges():
    return {k: v["range"] for k, v in ASSUMPTIONS.items()}


def _try(p, angle, rng, read_sd):
    e = p["energy_j"] * max(0.2, 1 + rng.gauss(0, NOISE["squeeze"]["sd"]))
    a = angle + rng.gauss(0, NOISE["tilt"]["sd"])
    return flight(p, angle=a, energy=e)[1] + rng.gauss(0, read_sd)


def _home_effect(p, rng, tries, read_sd, n=60):
    """Effect = d45 - the longer of d5 and d80 (true values); noise = sd of (one reading of 45 - one reading of the other),
    each reading the middle value of `tries` tries. Returns ratio and the share of simulated sessions where 45 is seen farthest."""
    t = {a: flight(p, angle=a)[1] for a in (5.0, 45.0, 80.0)}
    rival = 5.0 if t[5.0] >= t[80.0] else 80.0
    eff = t[45.0] - t[rival]
    diffs, wins = [], 0
    for _ in range(n):
        r = {}
        for a in (5.0, 45.0, 80.0):
            xs = sorted(_try(p, a, rng, read_sd) for _ in range(tries))
            r[a] = xs[len(xs) // 2]
        diffs.append(r[45.0] - r[rival])
        wins += (r[45.0] > r[5.0] and r[45.0] > r[80.0])
    st = expect.stats(diffs)
    return eff, st["sd"], wins / n, t


def extra(ex, p0, seed):
    rng = random.Random(seed)
    L = ["## The comparison the child makes: does hole 45 land farthest?", ""]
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
              f"- Nominal home: hole 5 {tn[5.0]:.2f} m, hole 45 {tn[45.0]:.2f} m, hole 80 {tn[80.0]:.2f} m; "
              f"hole 45 minus the longer of the other two = {effn:.2f} m against a noise (sd of the difference as read) of {sdn:.2f} m: ratio {rn:.1f}, **{vn}**; "
              f"hole 45 is seen farthest of the three in {100 * winn:.0f} % of sessions.",
              f"- Simulated homes ({n_homes}, every assumption drawn over its range at once): clear {100.0 * cl / n_homes:.1f} %, "
              f"marginal {100.0 * mg / n_homes:.1f} %, not visible {100.0 * nv / n_homes:.1f} % "
              f"(rule: not visible under 5 %, clear in at least two thirds; HUMAN_DIRECTIVES 25, Q-042.3).",
              f"- Hole 45 seen farthest of the three, averaged over the simulated homes: {100 * sum(win_all) / len(win_all):.0f} % of sessions.",
              f"- Worst simulated home: ratio {worst[0]:.1f} ({worst[1]}) at {worst[2]}; true distances 5/45/80: "
              f"{worst[3][5.0]:.2f} / {worst[3][45.0]:.2f} / {worst[3][80.0]:.2f} m.", ""]
    # every assumption at its worst at once (for the 45-vs-rival effect: low energy, heavy, high drag, long slide)
    pw = dict(p0, energy_j=0.008, mass_g=1.8, cd=2.0, slide_keep=0.35, mu_floor=0.3)
    effw, sdw, winw, tw = _home_effect(pw, rng, 3, NOISE["marker"]["sd"], n=400)
    rw, vw = ex.observable(effw, sdw)
    L += ["### Every assumption at its worst at the same time (6–8, three tries, the middle marker)", "",
          f"- energy 0.008 J, 1.8 g, cd 2.0, slide 0.35 on mu 0.3: 5/45/80 = {tw[5.0]:.2f} / {tw[45.0]:.2f} / {tw[80.0]:.2f} m; "
          f"effect {effw:.2f} m, noise {sdw:.2f} m, ratio {rw:.1f}: **{vw}**; hole 45 seen farthest in {100 * winw:.0f} % of sessions.", ""]
    # the lane and the ceiling: the farthest and highest any home can see
    pf = dict(p0, energy_j=0.030 * 1.5, mass_g=1.0, cd=0.8, slide_keep=0.35, mu_floor=0.3)
    far = max(flight(pf, angle=a)[1] for a in (5.0, 30.0, 45.0))
    hi = flight(pf, angle=80.0 + 6.0)[2]
    L += ["## The lane and the ceiling (safety sizes)", "",
          f"- Farthest landing any simulated home can see (energy 0.030 J and a puff 50 % harder than that, 1.0 g, cd 0.8, long slide): {far:.2f} m.",
          f"- Highest point, hole 80 with the straw 6° steeper, same corner: {hi:.2f} m above the floor.",
          f"- Nominal highest point, hole 80: {flight(dict(p0), angle=80.0)[2]:.2f} m.", ""]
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
          f"- Open nose, hole 45: {min(lo_o):.2f} to {worst_open:.2f} m from the launch line (the launch line is at 0; the straw's tip is about {(p0['hole_x_m'] + p0['front_m'] * math.cos(math.radians(45))):.2f} m).",
          f"- Closed nose, hole 45, shortest corner (low energy, heavy, cd 2.0): {closed_lo:.2f} m.",
          f"- Simulated homes ({nh}; one open-nose try against one taped try, puff and tilt noise on both): clear {100.0 * cl / nh:.1f} %, "
          f"marginal {100.0 * mg / nh:.1f} %, not visible {100.0 * nv / nh:.1f} %.",
          ""]
    return L
