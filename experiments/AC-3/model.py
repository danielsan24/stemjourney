"""AC-3 expected-result model (stage 1, s1r5-AC-3, 2026-12-04): six pendulums of different lengths, the pendulum wave.
Read by tools/expect.py; changes nothing in the CAD or the booklet. Effect size modelled, not bench-tested.

ONE ZERO: z = 0 is the BEAM LINE, the underside of the beam where each string comes out of its hole (the two holes of one
pendulum are 28 mm apart along the row, so the pendulum turns about the line through them). Every length here is measured
DOWN from the beam line to the MIDDLE of the bob (the centre of the bob's middle hole). The length gauge's top edge is held
flat against the beam's underside, so the gauge marks are measured from the same zero. The table is at z = -BEAM_H
(BEAM_H = 156 mm planned: the stand is 170 mm tall; stage 2A sets the real value and re-runs this model).

Set-up: two side stands, two wooden skewers through them 50 mm apart (front and back), two beam halves threaded on both
skewers. Six pendulums hang in a row along the beam, 36 mm apart. Each pendulum is ONE string: from a cleat on top of the
beam, down through hole A, down to a loop, up through hole B (28 mm along the row from A), to a second cleat. The string's
V lies along the row, so each bob swings FRONT-TO-BACK (across the row) and never towards its neighbour. A bob is a flat
printed disc, 32 mm across and 6 mm thick, hanging by a hook at its rim on the loop; its face looks at the child.
The six lengths are set so that in 10 s the pendulums make 14, 15, 16, 17, 18 and 19 swings (a swing = there and back):
they start in a line, spread into a snake, make a zig-zag at about 5 s and line up again at about 10 s.

Physics: the string V is a massless upper link of length l1 = L - D_EYE (beam line to the loop); the disc hangs from the loop
by its hook (a hinge D_EYE above its middle) and has its own turning inertia (k^2 = r^2/4 + t^2/12 about a line across its
face). The slow mode of this double pendulum gives the swing time; HINGE blends it with a rigid bob (L + k^2/L), because a
string loop in a hook is neither a free hinge nor rigid. Finite swings are slower by (1 + th^2/16 + 11 th^4/3072); the swing
dies away with time constant TAU, so the slowing fades. Phases are integrated over time (0.01 s steps).
Nothing here is measured; every assumption says so.
"""
import functools
import math
import random

G = 9810.0             # mm/s^2
R_BOB, T_BOB = 16.0, 4.0  # disc radius and thickness, mm (thickness 4.0 as built by stage 2A, shrink pass; was 6)
D_EYE = 13.0           # hook (loop) to the middle of the disc, mm (the eye centre 3 mm inside the rim)
K2 = R_BOB ** 2 / 4 + T_BOB ** 2 / 12   # disc turning about a line across its face, mm^2
PITCH = 35.0           # pendulum spacing along the row, mm (stage 2A, s2a-r5-AC-3: 35, so bob 1 and bob 6 clear the stands by 2.5 mm)
BEAM_H = 156.0         # beam line above the table, mm (as built, stage 2A: stand skewer holes 161.47 mm up; 155.4-156.6 for 3-4 mm skewers)
CYCLE = 10.0           # s: the time after which the row lines up again
COUNTS = (14, 15, 16, 17, 18, 19)   # swings in CYCLE seconds, bob 1 (longest) to bob 6 (shortest)
LENGTHS = (126.0, 109.5, 96.0, 84.5, 75.5, 67.0)   # gauge marks, beam line to the middle of the bob, mm (from design below)

META = {
    "exp": "AC-3", "title": "The Dancing Pendulums",
    "response": "swings each bob makes in 10 s (a swing = there and back); time for 10 swings; how closely the six bobs line up again at about 10 s",
    "unit": "swings, s, cycles",
    "booklet_says": "grown-up only, as ranges: bob 1 about 13-15 swings in 10 s, bob 6 about 18-20; 10 swings of bob 1 about 7 s, of bob 6 about 5 s; "
                    "with the ruler start the six bobs make a snake, a zig-zag at about 5 s and are together again at about 10 s (and again at about 20 s); "
                    "with Teo's start (by hand, one at a time, pulled far back) they are not together again. A heavy bob in place of bob 3 keeps the same time.",
}

INPUTS = {
    "L1": {"value": LENGTHS[0], "unit": "mm", "note": "bob 1, beam line to the middle of the bob (gauge mark 1)"},
    "L2": {"value": LENGTHS[1], "unit": "mm", "note": "bob 2 (gauge mark 2)"},
    "L3": {"value": LENGTHS[2], "unit": "mm", "note": "bob 3 (gauge mark 3)"},
    "L4": {"value": LENGTHS[3], "unit": "mm", "note": "bob 4 (gauge mark 4)"},
    "L5": {"value": LENGTHS[4], "unit": "mm", "note": "bob 5 (gauge mark 5)"},
    "L6": {"value": LENGTHS[5], "unit": "mm", "note": "bob 6 (gauge mark 6)"},
    "beam_h": {"value": BEAM_H, "unit": "mm", "note": "beam line above the table (as built by stage 2A with a 3.5 mm skewer; 155.4-156.6 for 3-4 mm skewers)"},
    "view_dist": {"value": 300.0, "unit": "mm", "note": "the child's eyes: one ruler-length (30 cm) in front of the row"},
    "view_h": {"value": 300.0, "unit": "mm", "note": "the child's eyes about 30 cm above the table (sitting at the table): assumed, not measured"},
}

ASSUMPTIONS = {
    "pull_mm": {"value": 20.0, "range": (10.0, 30.0), "unit": "mm", "source": "ruler start: how far the ruler pushes the bobs back (booklet: about 2 cm, less than one snail-length); assumed, not measured"},
    "tau_s": {"value": 30.0, "range": (15.0, 60.0), "unit": "s", "source": "time for a swing to shrink to about a third (air on a 2.4 g disc, the string loop rubbing in the hook); assumed, not measured"},
    "hinge": {"value": 0.5, "range": (0.0, 1.0), "unit": "-", "source": "0 = the bob turns freely in the loop (hinged), 1 = bob and string move as one; assumed, not measured"},
    "len_err": {"value": 1.0, "range": (0.5, 1.5), "unit": "mm", "source": "how far the grown-up's setting can be from each gauge mark (each bob drawn evenly within +-len_err); assumed, not measured"},
    "release_sd": {"value": 0.02, "range": (0.0, 0.05), "unit": "s", "source": "ruler start: the bobs leave the ruler a little apart in time; assumed, not measured"},
    "beam_h_err": {"value": 0.0, "range": (-4.0, 4.0), "unit": "mm", "source": "beam line height against the plan (print and skewer play); assumed, not measured"},
}

NOISE = {
    "count": {"sd": 1.0, "unit": "swings", "what": "counting a bob's swings aloud for 10 s (missing or adding one); range 0.5-1.5 in the tables below; assumed, not measured"},
    "tap": {"sd": 0.2, "unit": "s for each tap", "what": "starting and stopping a phone timer (2 taps per reading), hand timing as in GUIDANCE 5.6"},
    "line": {"sd": 0.05, "unit": "cycles", "what": "how well an eye judges whether six bobs are 'in a line' (about 18 degrees of a swing); assumed, not measured"},
}


# ---------------------------------------------------------------- physics
@functools.lru_cache(maxsize=None)
def _l_eff(L, hinge):
    """Equivalent simple-pendulum length (mm) for a bob whose middle is L below the beam line."""
    l1 = L - D_EYE
    f = lambda x: x * (l1 + D_EYE * D_EYE / (D_EYE - x * K2)) - 1.0
    a, b = 1e-7, 0.999 * D_EYE / K2
    for _ in range(100):
        m = (a + b) / 2
        if f(m) > 0:
            b = m
        else:
            a = m
    hinged = 1.0 / m
    rigid = L + K2 / L
    return hinge * rigid + (1 - hinge) * hinged


def l_eff(L, hinge):
    """Equivalent simple-pendulum length (mm) for a bob whose middle is L below the beam line."""
    return _l_eff(round(L, 4), round(hinge, 4))


def period(L, amp_mm, hinge):
    th = math.asin(min(0.99, amp_mm / L))
    return 2 * math.pi * math.sqrt(l_eff(L, hinge) / G) * (1 + th ** 2 / 16 + 11 * th ** 4 / 3072)


def _rate(T0, L, amp):
    th = math.asin(min(0.99, amp / L))
    return 1.0 / (T0 * (1 + th ** 2 / 16 + 11 * th ** 4 / 3072))


def phase_at(L, amp0, tau, t_end, hinge, t_start=0.0, dt=0.05):
    """swings (cycles) made from t_start to t_end, the swing shrinking with time constant tau (midpoint rule)"""
    T0 = 2 * math.pi * math.sqrt(l_eff(L, hinge) / G)
    ph, t = 0.0, t_start
    while t < t_end - 1e-9:
        h = min(dt, t_end - t)
        ph += h * _rate(T0, L, amp0 * math.exp(-(t + h / 2 - t_start) / tau))
        t += h
    return ph


def phase_series(L, amp0, tau, hinge, t_start, grid):
    """phases at each time of grid (sorted); 0 before t_start"""
    T0 = 2 * math.pi * math.sqrt(l_eff(L, hinge) / G)
    out, ph, t = [], 0.0, t_start
    for tg in grid:
        while t < tg - 1e-9:
            h = min(0.05, tg - t)
            ph += h * _rate(T0, L, amp0 * math.exp(-(t + h / 2 - t_start) / tau))
            t += h
        out.append(ph)
    return out


def swings_in(p, i, secs=CYCLE):
    return phase_at(p[f"L{i}"], p["pull_mm"], p["tau_s"], secs, p["hinge"])


def spread(phases):
    """largest distance (cycles, 0-0.5) of any bob's phase from the circular mean of the six"""
    c = sum(math.cos(2 * math.pi * x) for x in phases); s = sum(math.sin(2 * math.pi * x) for x in phases)
    mean = math.atan2(s, c) / (2 * math.pi)
    return max(abs(((x - mean + 0.5) % 1.0) - 0.5) for x in phases)


def lineup(lengths, amps, starts, tau, hinge, window=(9.0, 11.0), step=0.1):
    """best line-up (smallest spread, cycles) the watcher can see between 8.5 and 11.5 s after the first bob is let go;
    also returns when it happens. Each bob i is let go at starts[i] from amps[i] mm."""
    n = int(round((window[1] - window[0]) / step))
    grid = [window[0] + k * step for k in range(n + 1)]
    series = [phase_series(L, A, tau, hinge, s0, grid) for L, A, s0 in zip(lengths, amps, starts)]
    best, when = 1.0, None
    for k, t in enumerate(grid):
        sp = spread([s[k] for s in series])
        if sp < best:
            best, when = sp, t
    return best, when


def ruler_start(p, rng=None):
    rng = rng or random.Random(0)
    e = p["len_err"]
    Ls = [p[f"L{i}"] + (rng.uniform(-e, e) if rng else 0.0) for i in range(1, 7)]
    amps = [max(5.0, p["pull_mm"] + rng.uniform(-3, 3)) for _ in Ls]
    starts = [abs(rng.gauss(0, p["release_sd"])) for _ in Ls]
    return Ls, amps, starts


def teo_start(p, rng):
    """Teo's start (the booklet's Try it step): by hand, one bob at a time, each pulled far back (40-60 mm), let go one
    after the other over about 3 s"""
    e = p["len_err"]
    Ls = [p[f"L{i}"] + rng.uniform(-e, e) for i in range(1, 7)]
    amps = [rng.uniform(40.0, 60.0) for _ in Ls]
    starts = sorted(rng.uniform(0.0, 3.0) for _ in Ls)
    return Ls, amps, starts


def light_heavy_gap(p, com_shift=0.5, tau_heavy_factor=3.0):
    """Try this too: the heavy bob (two washers inside) in place of bob 3. Its middle may sit up to com_shift mm off the
    light disc's middle (washers not centred), and its swing dies away more slowly. Returns the phase gap at 10 s (cycles)
    between bob 3 heavy and bob 3 light."""
    light = phase_at(p["L3"], p["pull_mm"], p["tau_s"], CYCLE, p["hinge"])
    heavy = phase_at(p["L3"] - com_shift, p["pull_mm"], p["tau_s"] * tau_heavy_factor, CYCLE, p["hinge"])
    return heavy - light


def visual_swing_deg(p):
    """how big a 'pull_mm' swing of the middle bob looks from the child's eyes (degrees of view)"""
    z_bob = p["beam_h"] - p["L3"]                       # bob 3 height above the table
    dy, dz = p["view_dist"], p["view_h"] - z_bob
    dist = math.hypot(dy, dz)
    return math.degrees(p["pull_mm"] * (dz / dist) / dist) if dist else 0.0


def ruler_line_dev(p):
    """largest distance (mm) of a bob's middle from the straight line through the middles of bob 1 and bob 6: the ruler
    (about 25-30 mm wide) must touch every disc's face, so this must stay well under the disc radius (16 mm)"""
    xs = [PITCH * k for k in range(6)]; zs = [-p[f"L{i}"] for i in range(1, 7)]
    s = (zs[5] - zs[0]) / (xs[5] - xs[0])
    return max(abs(z - (zs[0] + s * (x - xs[0]))) for x, z in zip(xs, zs))


RESULTS = {
    "T1": ("bob 1: one swing", lambda p: period(p["L1"], p["pull_mm"], p["hinge"]), "s"),
    "T6": ("bob 6: one swing", lambda p: period(p["L6"], p["pull_mm"], p["hinge"]), "s"),
    "n1": ("bob 1: swings in 10 s", lambda p: swings_in(p, 1), "swings"),
    "n6": ("bob 6: swings in 10 s", lambda p: swings_in(p, 6), "swings"),
    "ten1": ("bob 1: time for 10 swings", lambda p: 10 * period(p["L1"], p["pull_mm"] * 0.85, p["hinge"]), "s"),
    "ten6": ("bob 6: time for 10 swings", lambda p: 10 * period(p["L6"], p["pull_mm"] * 0.85, p["hinge"]), "s"),
    "len_ratio": ("length bob 1 ÷ length bob 6", lambda p: p["L1"] / p["L6"], "×"),
    "time_ratio": ("swing time bob 1 ÷ bob 6", lambda p: period(p["L1"], p["pull_mm"], p["hinge"]) / period(p["L6"], p["pull_mm"], p["hinge"]), "×"),
    "time_ratio_sq": ("(swing-time ratio) × (swing-time ratio)", lambda p: (period(p["L1"], p["pull_mm"], p["hinge"]) / period(p["L6"], p["pull_mm"], p["hinge"])) ** 2, "×"),
    "half": ("swing-count gap bob 6 − bob 1 after 5 s (0.5 = the zig-zag)", lambda p: (swings_in(p, 6, 5.0) - swings_in(p, 1, 5.0)) % 1.0, "cycles"),
    "spread10": ("line-up at 10 s, exact lengths, ruler start: largest phase gap", lambda p: spread([swings_in(p, i) for i in range(1, 7)]), "cycles"),
    "heavy_gap": ("Try this too: heavy bob 3 − light bob 3 after 10 s", lambda p: light_heavy_gap(p), "cycles"),
    "clear1": ("bob 1: bottom of the bob above the table", lambda p: p["beam_h"] + p["beam_h_err"] - p["L1"] - R_BOB, "mm"),
    "ruler_dev": ("bob middles off the ruler's straight line (largest)", ruler_line_dev, "mm"),
    "view": ("a 2 cm swing of bob 3 seen from the child's eyes", visual_swing_deg, "degrees"),
}


# ---------------------------------------------------------------- noisy families
def homes(ex, p0, seed, n=300):
    """Simulated homes: every assumption drawn evenly over its range at once, then one ruler start and one Teo start."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        Ls, amps, starts = ruler_start(p, rng)
        r_sp, r_t = lineup(Ls, amps, starts, p["tau_s"], p["hinge"])
        Ls2, amps2, starts2 = teo_start(p, rng)
        h_sp, h_t = lineup(Ls2, amps2, [s - starts2[0] for s in starts2], p["tau_s"], p["hinge"])
        out.append((r_sp, r_t, h_sp))
    return out


def extra(ex, p0, seed):
    L = []
    # 1. counting (6-8) and timing (9-12)
    n1, n6 = swings_in(p0, 1), swings_in(p0, 6)
    t1 = 10 * period(p0["L1"], p0["pull_mm"] * 0.85, p0["hinge"]); t6 = 10 * period(p0["L6"], p0["pull_mm"] * 0.85, p0["hinge"])
    tap = NOISE["tap"]["sd"]; one = math.sqrt(2) * tap
    med3 = 1.2533 * one / math.sqrt(3)
    L += ["## What a child's count and timing can tell apart", "",
          "| comparison | effect | noise of one comparison | ratio | verdict |", "|---|---|---|---|---|"]
    for sd in (0.5, 1.0, 1.5):
        r, v = ex.observable(n6 - n1, math.sqrt(2) * sd)
        L.append(f"| 6–8: swings in 10 s, bob 6 − bob 1 (count noise {sd} swing) | {ex.fmt(n6 - n1)} swings | {ex.fmt(math.sqrt(2) * sd)} | {r:.1f} | {v} |")
    r, v = ex.observable(t1 - t6, math.sqrt(2) * one)
    L.append(f"| 9–12: time for 10 swings, bob 1 − bob 6, one try each | {ex.fmt(t1 - t6)} s | {ex.fmt(math.sqrt(2) * one)} s | {r:.1f} | {v} |")
    r, v = ex.observable(t1 - t6, math.sqrt(2) * med3)
    L.append(f"| 9–12: the same, middle of three tries | {ex.fmt(t1 - t6)} s | {ex.fmt(math.sqrt(2) * med3)} s | {r:.1f} | {v} |")
    # ratio check (9-12): time ratio squared against length ratio, with the timing noise of the middle of three
    tr = (t1 / t6); err = tr * math.sqrt((med3 / t1) ** 2 + (med3 / t6) ** 2)
    L += ["", f"9–12 check of the rule: length ratio {p0['L1'] / p0['L6']:.2f}; swing-time ratio {tr:.3f} ± {err:.3f} (one sd, middle of three); "
          f"its square {tr * tr:.2f} ± {2 * tr * err:.2f}. The square lands on the length ratio within about {2 * tr * err / (p0['L1'] / p0['L6']) * 100:.0f} %, "
          f"while 'the time grows as much as the length' ({p0['L1'] / p0['L6']:.2f}) is {(p0['L1'] / p0['L6'] - tr) / err:.0f} sd away from what the child measures."]
    # 2. line-up: ruler vs Teo, in simulated homes
    H = homes(ex, p0, seed)
    thr = 0.15
    r_ok = sum(1 for r_sp, _, _ in H if r_sp <= thr) / len(H)
    h_ok = sum(1 for _, _, h_sp in H if h_sp <= thr) / len(H)
    r_vals = sorted(x[0] for x in H); h_vals = sorted(x[2] for x in H)
    times = sorted(x[1] for x in H if x[0] <= thr)
    q = lambda v, f: v[int(f * (len(v) - 1))]
    line_sd = NOISE["line"]["sd"]
    verdicts = {"clear": 0, "marginal": 0, "not visible": 0}
    for r_sp, _, h_sp in H:
        _, v = ex.observable(h_sp - r_sp, line_sd)
        verdicts[v] += 1
    L += ["", "## The line-up after about 10 s: ruler start against Teo's start (the planned failure)", "",
          f"{len(H)} simulated homes; in each, every assumption is drawn evenly over its range at once (worse than any one home), "
          "each bob's length is off its gauge mark by up to ±len_err, and the watcher looks for the best line-up between 9 and 11 s (the grown-up calls out 10 s from the timer). "
          f"'In a line' = every bob within {thr} of a swing (54 degrees) of the others.", "",
          "| start | largest phase gap at the best moment: median (p05 – p95) | homes where the six are in a line |", "|---|---|---|",
          f"| ruler start (all six together, about 2 cm) | {q(r_vals, .5):.3f} ({q(r_vals, .05):.3f} – {q(r_vals, .95):.3f}) cycles | {r_ok * 100:.0f} % |",
          f"| Teo's start (by hand, one at a time, 4–6 cm, over about 3 s) | {q(h_vals, .5):.3f} ({q(h_vals, .05):.3f} – {q(h_vals, .95):.3f}) cycles | {h_ok * 100:.0f} % |", "",
          f"What the child sees (yes / no): together at about 10 s with the ruler start AND not together with Teo's start in "
          f"{sum(1 for r_sp, _, h_sp in H if r_sp <= thr and h_sp > thr) * 100 / len(H):.0f} % of homes.", "",
          f"Ruler start, when the line-up is best: {q(times, .05):.1f} – {q(times, .95):.1f} s (median {q(times, .5):.1f} s).", "",
          f"Difference ruler vs Teo, per home, against the eye's judgement noise ({line_sd} cycles): clear in {verdicts['clear'] * 100 / len(H):.0f} % of homes, "
          f"marginal in {verdicts['marginal'] * 100 / len(H):.0f} %, not visible in {verdicts['not visible'] * 100 / len(H):.0f} %."]
    # 3. lengths: what each mm of setting error costs
    L += ["", "## How exact the lengths must be", "",
          "| bob | gauge mark (mm) | swings in 10 s | phase change at 10 s per 1 mm too long |", "|---|---|---|---|"]
    for i in range(1, 7):
        base = swings_in(p0, i); p1 = dict(p0); p1[f"L{i}"] += 1.0
        L.append(f"| {i} | {p0[f'L{i}']} | {base:.2f} | {swings_in(p1, i) - base:+.3f} cycles |")
    # 4. pull-back: why 'about 2 cm'
    L += ["", "## Why the start is small (about 2 cm)", "", "| pull back | spread at 10 s, exact lengths | bob 6 swing angle |", "|---|---|---|"]
    for a in (10.0, 20.0, 30.0, 40.0, 60.0):
        p1 = dict(p0); p1["pull_mm"] = a
        L.append(f"| {a:.0f} mm | {spread([swings_in(p1, i) for i in range(1, 7)]):.3f} cycles | {math.degrees(math.asin(min(0.99, a / p0['L6']))):.0f} degrees |")
    # 5. the heavy bob
    L += ["", "## Try this too: the heavy bob (two washers inside) in place of bob 3", "",
          "| washers off-centre (mm up) | swing dies away | heavy − light after 10 s |", "|---|---|---|"]
    for cs in (0.0, 0.5, 1.0):
        for f in (1.0, 3.0):
            L.append(f"| {cs} | {f:.0f}× slower | {light_heavy_gap(p0, cs, f):+.3f} cycles |")
    L += ["", "The heavy bob's gap is a few hundredths of a swing: far under the eye's 0.05 and under one count. 'Not visible' is the right answer here "
          "(the story's point: the weight doesn't change the swing time). A washer stack 1 mm off the middle moves it by about 0.08 of a swing, still in line.", "",
          "Effect sizes modelled, not bench-tested. Every assumption is assumed, not measured; a human with printed parts decides."]
    return L


if __name__ == "__main__":
    # design helper: the gauge length that gives exactly N swings in CYCLE s at the nominal start
    p = {k: v["value"] for k, v in INPUTS.items()}; p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    for N in COUNTS:
        lo, hi = 40.0, 200.0
        for _ in range(50):
            m = (lo + hi) / 2
            if phase_at(m, p["pull_mm"], p["tau_s"], CYCLE, p["hinge"]) > N:
                lo = m
            else:
                hi = m
        print(N, round(m, 2))
