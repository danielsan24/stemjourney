"""FL-1 expected-result model: the time for about 1 litre of water to pass from the top bottle to the bottom bottle
through the 10 mm hole of the printed connector, without a swirl (glugging: air and water take turns at the hole)
and with a swirl (a tornado with an air tunnel down the middle: water goes down round the edge, air comes up the middle).
Read by tools/expect.py; changes nothing in the CAD or booklet. Written at stage 1 (s1-FL-1, 2026-11-27) before any CAD:
Stage 2A replaces HOLE_D_MM and the head offset with the CAD values and re-runs it.

With a swirl: draining through the ring of water around the air tunnel, Torricelli with an effective coefficient c
(the ring area and the discharge losses together): S dh/dt = -c A sqrt(2 g h), so
T = 2 S / (c A sqrt(2 g)) * (sqrt(h0) - sqrt(h1)), h0 = V/S + h1, h1 = the head that is left when the cylinder is empty.
Without a swirl: water leaves only as each air bubble enters; the flow is bubble volume x glug rate, taken here as one
assumed range (no published figure for this hole and bottle was used). A full stop (stall) is possible and is not modelled;
the booklet treats it as the designed failure and gives a stop rule at 120 s.
Nothing here is pumped or squeezed: the small pressure differences inside the joined bottles come only from the weight
of the water.
"""
import math

META = {
    "exp": "FL-1", "title": "A Tornado in a Bottle",
    "response": "time for about 1 litre to empty from the top bottle into the bottom bottle, hand-timed with a phone (9-12), "
                "or which way empties first (6-8)",
    "unit": "s",
    "booklet_says": "With a swirl the top bottle empties clearly faster than without one. Grown-up check (model estimate): "
                    "with a swirl about 15 to 25 s; without a swirl about 40 s to 2 minutes, and it may stop. Mira's worked "
                    "example: no swirl 41, 38, 44 s (middle value 41 s); swirl 17, 15, 19 s (middle value 17 s). "
                    "Try this too: swirling the other way gives about the same time (spec §6).",
}

INPUTS = {
    "V_l": {"value": 1.0, "unit": "L", "note": "water in the top bottle (measuring jug, or two-thirds of a 1.5 L bottle)"},
    "hole_d_mm": {"value": 10.0, "unit": "mm", "note": "hole in the connector's middle wall (planned; Stage 2A: cad/fl_1.py HOLE_D)"},
    "h_end_m": {"value": 0.06, "unit": "m", "note": "height of the bottle's shoulder and neck plus the connector half above the hole "
                                                   "(planned; Stage 2A from the CAD and a 1.5 L bottle drawing)"},
}

ASSUMPTIONS = {
    "c_swirl": {"value": 0.45, "range": (0.30, 0.60), "unit": "-",
                "source": "effective flow coefficient of the water ring around the air tunnel: assumed, not measured"},
    "glug_ml_s": {"value": 18.0, "range": (8.0, 30.0), "unit": "mL/s",
                  "source": "glugging flow = bubble volume (about 3-5 mL) x glug rate (about 3-7 a second): assumed, not measured"},
    "bottle_d_mm": {"value": 88.0, "range": (82.0, 95.0), "unit": "mm",
                    "source": "inside diameter of a 1.5 L clear plastic drinks bottle: assumed, not measured (bottles vary)"},
}

NOISE = {
    "hand timing (phone, start when upright, stop when the top bottle is empty)": {
        "sd": 0.4, "unit": "s", "what": "reaction at start and stop, 9-12: assumed, not measured"},
    "swirl strength from try to try (with a swirl)": {
        "sd": 2.5, "unit": "s", "what": "more or fewer, stronger or weaker circles: assumed, not measured"},
    "glugging from try to try (no swirl)": {
        "sd": 8.0, "unit": "s", "what": "about 15 % of a 55 s glug; a short stall adds more: assumed, not measured"},
}


def _area_m2(d_mm):
    return math.pi * (d_mm / 1000.0) ** 2 / 4.0


def t_swirl(p):
    S = _area_m2(p["bottle_d_mm"]); A = _area_m2(p["hole_d_mm"])
    h1 = p["h_end_m"]; h0 = p["V_l"] / 1000.0 / S + h1
    return 2 * S / (p["c_swirl"] * A * math.sqrt(2 * 9.81)) * (math.sqrt(h0) - math.sqrt(h1))


def t_noswirl(p):
    return p["V_l"] * 1000.0 / p["glug_ml_s"]


RESULTS = {
    "T_swirl": ("with a swirl: time to empty", t_swirl, "s"),
    "T_noswirl": ("no swirl: time to empty (if it does not stop)", t_noswirl, "s"),
    "ratio": ("no swirl ÷ swirl", lambda p: t_noswirl(p) / t_swirl(p), "-"),
    "diff": ("no swirl − swirl", lambda p: t_noswirl(p) - t_swirl(p), "s"),
}


def _sd(*names):
    return math.sqrt(sum(NOISE[n]["sd"] ** 2 for n in names))


def extra(ex, p0, seed):
    k = list(NOISE)
    tim, sw, gl = k[0], k[1], k[2]
    sd_one = math.sqrt(_sd(sw, tim) ** 2 + _sd(gl, tim) ** 2)        # one try each way
    sd_med = 0.67 * sd_one                                            # middle of three: sd ≈ 0.67 sd (normal)
    corners = []
    for c in ASSUMPTIONS["c_swirl"]["range"]:
        for g in ASSUMPTIONS["glug_ml_s"]["range"]:
            for b in ASSUMPTIONS["bottle_d_mm"]["range"]:
                q = dict(p0, c_swirl=c, glug_ml_s=g, bottle_d_mm=b)
                corners.append((t_noswirl(q) - t_swirl(q), c, g, b))
    worst = min(corners)
    eff = t_noswirl(p0) - t_swirl(p0)
    L = ["## What the child can see", "",
         "| comparison | effect (nominal) | noise (sd) | ratio | verdict | worst corner of the ranges |", "|---|---|---|---|---|---|"]
    for tag, sd in (("6-8: one try each way, which empties first", sd_one), ("9-12: middle value of three tries each way", sd_med)):
        r, v = ex.observable(eff, sd)
        rw, vw = ex.observable(worst[0], sd)
        L.append(f"| {tag} | {ex.fmt(eff)} s | {ex.fmt(sd)} s | {r:.1f} | {v} | {ex.fmt(worst[0])} s, ratio {rw:.1f}, {vw} "
                 f"(c {worst[1]}, glug {worst[2]} mL/s, bottle {worst[3]} mm) |")
    # Try this too (9-12): swirl the other way. The physics does not depend on the direction: true effect 0.
    sd_dir = 0.67 * math.sqrt(2) * _sd(sw, tim)
    L += ["", f"**Try this too, swirl the other way:** true difference 0 s (the direction of the swirl does not change the flow "
          f"in a bottle this size). The middle values of three tries each way differ only by noise, sd about {ex.fmt(sd_dir)} s, "
          f"so a child sees 'about the same' (within about {ex.fmt(2 * sd_dir)} s).", "",
          "**6-8 choice (1, 3 or 5 circles):** whether the tornado starts is not modelled. One weak circle may give no tornado "
          "(then the bottle glugs as with no swirl); 4-5 smooth circles usually start one. The booklet presents this as the child's "
          "own finding, never as a number.", "",
          "**Reading.** At nominal values the swirl empties the bottle about "
          f"{ex.fmt(t_noswirl(p0) / t_swirl(p0), 2)} times faster ({ex.fmt(t_swirl(p0))} s against {ex.fmt(t_noswirl(p0))} s): "
          "a clear effect for one try each way and for the middle value of three. At the worst corner of the assumed ranges "
          "(fast glugging at 30 mL/s together with a weak tornado, c 0.3) the gap falls to a few seconds and is not visible: "
          "that corner is the open risk for the bench test (spec §6, §13). The 5th-95th percentile spread of the ratio stays above "
          "1.6, and a stall (not modelled) only widens the gap. If the bench test finds glugging that fast, the lever is the hole: "
          "Stage 2A keeps HOLE_D a named parameter. Mira's worked example (41 s and 17 s) lies inside the modelled spread. "
          "Effect size modelled, not bench-tested: the human bench test (print_notes 'Needs a human') decides the Grown-up "
          "check ranges."]
    return L
