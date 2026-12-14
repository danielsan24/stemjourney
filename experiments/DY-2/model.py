"""DY-2 expected-result model: how long two tops of the same mass spin, top A (mass packed in a middle hub) and top B
(mass out in an edge ring), started with the printed string starter (fair) or with a finger flick (the planned
failure). Stage 1 (s1-r6-DY-2, 2026-12-05): planned geometry, no CAD yet; stage 2A (s2a-r6-DY-2) put in
the CAD's masses, inertias and heights. Read by tools/expect.py; changes nothing in the CAD or booklet. Estimates only: nothing printed or timed.

Physics. Spin about the spindle: I dw/dt = -tau0 - k w  (tip rubbing, constant torque tau0 = mu m g r_c; air, linear in w).
Closed form: the time to slow from w0 to the speed w_c where the top falls over is
    T = (I / k) ln((tau0 + k w0) / (tau0 + k w_c)).
The start. A steady pull on the wound string gives each top about the same work, so w0 ~ I^-1/2 (alpha = 0.5);
a pull that is limited by how fast the hand moves gives the same w0 to both (alpha = 1). Between: w0 = W (I_A / I)^(1-alpha).
The fall. A top falls when w drops below w_c = 2 sqrt(m g h I_tip) / I (fast-top stability limit; I_tip = tilt inertia
about the tip ~ m h^2 + I/2), so a larger I falls later too.
The flick. A finger flick on the spindle is a short twist: an angular impulse J (w0 = J / I) or a twist speed; the
child's flicks scatter widely (relative sd 40 %, assumed), much more than the steady string pull (12 %).
"""
import math

G = 9.81

META = {
    "exp": "DY-2", "title": "The Longest Spin",
    "response": "spin time: from letting go of the string (or the flick) until the top's edge touches the table (s)",
    "unit": "s",
    "booklet_says": "with the string starter, top B (weight out at the edge) spins clearly longer than top A (weight in the middle hub), "
                    "every race; both weigh the same (14 g, within 1 g on the kitchen scale); flick starts give times that jump "
                    "around (What to expect: top A about 5 to 20 s; top B about two to three times as long as top A, often 15 to 50 s).",
}

INPUTS = {
    "m_top_g": {"value": 14.4, "unit": "g", "note": "each top, 100 % infill (CAD dy_2.py: A 14.41 g, B 14.39 g, equal within 0.02 g)"},
    "m_spindle_g": {"value": 2.5, "unit": "g", "note": "spindle M, 7 mm D-flat, 60 mm long (CAD 2.52 g solid)"},
    "I_A_gmm2": {"value": 3647.0, "unit": "g·mm²", "note": "top A: 1.2 mm web 64 mm across + hub 31.2 mm across, 12 mm tall (CAD dy_2.py, solid, about the spin axis; planned 3520)"},
    "I_B_gmm2": {"value": 9334.0, "unit": "g·mm²", "note": "top B: 1.6 mm web 64 mm across + ring 64/48 mm, 6 mm tall + 13 mm boss (CAD dy_2.py; planned 9390)"},
    "h_A_mm": {"value": 15.4, "unit": "mm", "note": "centre of mass of top A + spindle above the tip (CAD; tip 8 mm below the body; planned 12.5)"},
    "h_B_mm": {"value": 13.6, "unit": "mm", "note": "centre of mass of top B + spindle above the tip (CAD; planned 10.7)"},
}

ASSUMPTIONS = {
    "alpha": {"value": 0.75, "range": (0.5, 1.0), "unit": "–",
              "source": "how the string pull shares out: 0.5 = same work to each top, 1 = same start speed: assumed, not measured"},
    "W_rad_s": {"value": 150.0, "range": (90.0, 220.0), "unit": "rad/s",
                "source": "start speed of top A with one steady pull of the wound string (about 1400 rpm): assumed, not measured"},
    "mu": {"value": 0.3, "range": (0.2, 0.45), "unit": "–", "source": "PLA tip on a table or card: assumed, not measured"},
    "r_c_mm": {"value": 0.6, "range": (0.4, 1.0), "unit": "mm",
               "source": "effective rubbing radius of the 1.5 mm rounded tip (it wanders as the top wobbles): assumed, not measured"},
    "k_air": {"value": 2.0e-8, "range": (1.0e-8, 4.0e-8), "unit": "N·m·s",
              "source": "linear air drag of a 64 mm top: assumed, not measured; the same for both tops (top B's taller edge ring would add a little drag: covered by the range)"},
}

NOISE = {
    "string pull (12 % of the time, at about 20 s)": {"sd": 2.4, "unit": "s",
        "what": "same string length wound to the line and one steady pull, but a child's pull still varies: assumed, not measured"},
    "start/stop on the timer": {"sd": 0.7, "unit": "s", "what": "reaction at letting go and at the edge touching: assumed, not measured"},
    "surface and tip wander": {"sd": 1.0, "unit": "s", "what": "where on the lid the top runs, dust: assumed, not measured"},
}
PULL_REL_SD = 0.12
FLICK_REL_SD = 0.40


def noise_sd():
    return math.sqrt(sum(v["sd"] ** 2 for v in NOISE.values()))


def spin_time(p, I_gmm2, h_mm, w0=None):
    I = I_gmm2 * 1e-9                      # kg m²
    m = (p["m_top_g"] + p["m_spindle_g"]) * 1e-3
    h = h_mm * 1e-3
    tau0 = p["mu"] * m * G * p["r_c_mm"] * 1e-3
    k = p["k_air"]
    if w0 is None:
        w0 = p["W_rad_s"] * (p["I_A_gmm2"] / I_gmm2) ** (1 - p["alpha"])
    I_tip = m * h * h + I / 2
    wc = 2 * math.sqrt(m * G * h * I_tip) / I
    if w0 <= wc:
        return 0.0
    return (I / k) * math.log((tau0 + k * w0) / (tau0 + k * wc))


def t_A(p):
    return spin_time(p, p["I_A_gmm2"], p["h_A_mm"])


def t_B(p):
    return spin_time(p, p["I_B_gmm2"], p["h_B_mm"])


def wc(p, which):
    I = p[f"I_{which}_gmm2"] * 1e-9; m = (p["m_top_g"] + p["m_spindle_g"]) * 1e-3; h = p[f"h_{which}_mm"] * 1e-3
    return 2 * math.sqrt(m * G * h * (m * h * h + I / 2)) / I


RESULTS = {
    "t_A": ("top A (weight in the middle), string start", t_A, "s"),
    "t_B": ("top B (weight at the edge), string start", t_B, "s"),
    "B_minus_A": ("B − A", lambda p: t_B(p) - t_A(p), "s"),
    "B_over_A": ("B ÷ A", lambda p: t_B(p) / t_A(p), "–"),
    "I_B_over_I_A": ("spin inertia B ÷ A", lambda p: p["I_B_gmm2"] / p["I_A_gmm2"], "–"),
    "wc_A": ("top A falls below", lambda p: wc(p, "A"), "rad/s"),
    "wc_B": ("top B falls below", lambda p: wc(p, "B"), "rad/s"),
}


def _grid(ex, p0):
    keys = sorted(ASSUMPTIONS)
    out = [dict(p0)]
    import itertools
    for combo in itertools.product(*[ASSUMPTIONS[k]["range"] for k in keys]):
        out.append(dict(p0, **dict(zip(keys, combo))))
    return out


def extra(ex, p0, seed):
    import random, statistics
    rng = random.Random(seed)
    n1 = noise_sd()
    L = ["## What the child can see: top B against top A, string start", "",
         f"One reading has noise {ex.fmt(n1)} s (1 sd). 6–8: two races (B and A once each per race); 9–12: the middle value of three tries per top.", "",
         "| case | t_A | t_B | B − A | ratio, 1 try | verdict, 1 try | ratio, middle of 3 | verdict, middle of 3 |",
         "|---|---|---|---|---|---|---|---|"]
    grid = _grid(ex, p0)
    worst = None; vis = {"clear": 0, "marginal": 0, "not visible": 0}
    for i, p in enumerate(grid):
        a, b = t_A(p), t_B(p)
        sd1 = math.sqrt(2) * n1
        sd3 = sd1 * 1.2 / math.sqrt(3)     # median of 3 ~ 1.2 x the SE of a mean of 3
        r1, v1 = ex.observable(b - a, sd1)
        r3, v3 = ex.observable(b - a, sd3)
        vis[v1] += 1
        if worst is None or r1 < worst[0]:
            worst = (r1, v1, r3, v3, a, b, p)
        if i == 0:
            L.append(f"| nominal | {ex.fmt(a)} s | {ex.fmt(b)} s | {ex.fmt(b - a)} s | {r1:.1f} | {v1} | {r3:.1f} | {v3} |")
    r1, v1, r3, v3, a, b, p = worst
    tag = ", ".join(f"{k} {ex.fmt(p[k])}" for k in sorted(ASSUMPTIONS))
    L.append(f"| worst corner ({tag}) | {ex.fmt(a)} s | {ex.fmt(b)} s | {ex.fmt(b - a)} s | {r1:.1f} | {v1} | {r3:.1f} | {v3} |")
    L += ["", f"Over all {len(grid)} corners of the assumption ranges (one try): " + ", ".join(f"{k} {v}" for k, v in vis.items()) + ".", ""]

    # simulated homes: every assumption drawn in its range, each home races once (6-8) and three times (9-12)
    homes = 2000; win1 = win2 = win3 = 0; nv = clear = 0
    for _ in range(homes):
        p = dict(p0, **{k: rng.uniform(*ASSUMPTIONS[k]["range"]) for k in ASSUMPTIONS})
        a, b = t_A(p), t_B(p)
        r, v = ex.observable(b - a, math.sqrt(2) * n1)
        nv += v == "not visible"; clear += v == "clear"
        def one(t):
            return t * (1 + rng.gauss(0, PULL_REL_SD)) + rng.gauss(0, 0.7) + rng.gauss(0, 1.0)
        races = [one(b) > one(a) for _ in range(2)]
        win1 += races[0]; win2 += all(races)
        med = lambda t: statistics.median(one(t) for _ in range(3))
        win3 += med(b) > med(a)
    L += ["## Simulated homes (every assumption drawn in its range; 2000 homes)", "",
          f"- effect rated clear (one try) in {100 * clear / homes:.1f} % of homes, not visible in {100 * nv / homes:.1f} %.",
          f"- top B wins one race: {100 * win1 / homes:.1f} %; wins both races (6–8): {100 * win2 / homes:.1f} %; "
          f"B's middle value beats A's (9–12): {100 * win3 / homes:.1f} %.", ""]

    # the planned failure: finger flicks
    L += ["## The planned failure: finger-flick starts (modelled)", "",
          f"A flick is a short twist with a scatter of {int(FLICK_REL_SD * 100)} % (1 sd, assumed) in its strength. As an angular impulse "
          "(w0 = J / I) the friction-only spin time J / tau0 does not depend on where the weight sits, so the flick hides the effect; "
          "as a twist speed it favours B. Both are modelled.", "",
          "| flick model | top A times, 2 flicks: typical spread | P(B wins a flick race) | P(the two flick races have different winners) |",
          "|---|---|---|---|"]
    for name, mode in (("angular impulse (same J on average)", "J"), ("twist speed (same w0 on average)", "w")):
        spreads = []; bw = 0; diff = 0; N = 4000
        for _ in range(N):
            p = dict(p0, **{k: rng.uniform(*ASSUMPTIONS[k]["range"]) for k in ASSUMPTIONS})
            J = p["W_rad_s"] * p["I_A_gmm2"] * 1e-9
            def flick(which):
                f = max(0.15, 1 + rng.gauss(0, FLICK_REL_SD))
                I = p[f"I_{which}_gmm2"]
                w0 = (J * f) / (I * 1e-9) if mode == "J" else p["W_rad_s"] * f
                return spin_time(p, I, p[f"h_{which}_mm"], w0)
            a1, a2 = flick("A"), flick("A")
            spreads.append(abs(a1 - a2) / max(1e-6, (a1 + a2) / 2))
            r1 = flick("B") > flick("A"); r2 = flick("B") > a2
            bw += r1; diff += r1 != r2
        L.append(f"| {name} | {100 * statistics.median(spreads):.0f} % of the time | {100 * bw / N:.0f} % | {100 * diff / N:.0f} % |")
    L += ["", "Verdict on the planned failure: the flick times of one top jump around (a typical gap of about half the time or more "
          "between two flicks, against about 15 % with the string): clear in both flick models. 'The winner changes' holds only in "
          "part of the range (about half the time with an impulse-like flick, less with a twist), so the booklet relies on the "
          "scatter ('the times jump around'; 'was that a fair race?'), not on a changed winner. The comic may show one changed "
          "winner as a story event; the reader is never told to expect one.", ""]
    return L
