"""DY-4 expected-result model (stage 1, build run 7): the stubborn spinner (a rattleback).
Two printed spinners of the same hull and mass: spinner 1 (bumps on the centre line, no skew) and spinner 2
(bumps at opposite diagonal corners, mass axes skewed about 12 degrees from the hull's long axis).
Response = how many of 4 gentle "wrong-way" spins (anticlockwise, seen from above) end with the spinner turning back.
Physics, reduced: on a hard surface, rolling contact with grip couples spin and rocking; for a skewed body the
wrong-way spin feeds rocking that grows by a factor exp(g x t) while the spin lasts, and the rocking, through the grip
of the surface, drives spin the other way. The growth rate g rises with the skew (sin 2 delta) and the grip, and is
cut by the surface's damping (a soft pad of folded paper sinks under the belly and eats the rocking). A try turns
back when the rocking grows through enough e-folds before the spin dies; a hard flick (too fast) can carry it past.
Spinner 1 has no skew: g = 0, it never turns back. Effect sizes modelled, not bench-tested. Every assumption is
assumed, not measured.
"""
import math
import random

META = {"exp": "DY-4", "title": "The Stubborn Spinner",
        "response": "wrong-way spins out of 4 that end turning back", "unit": "of 4",
        "booklet_says": "not built; spinner 2 turns back on most wrong-way spins on a hard table, spinner 1 never; on the paper pad spinner 2 hardly ever"}

INPUTS = {
    "tries": {"value": 4.0, "unit": "spins", "note": "wrong-way spins per spinner per surface"},
    "skew_deg": {"value": 10.5, "unit": "deg", "note": "mass axes off the hull axis, spinner 2, as built (cad/dy_4.py: 10.48); spinner 1 = 0"},
    "hull_mm": {"value": 85.0, "unit": "mm", "note": "hull length; belly width 24, depth 11 (cad/dy_4.py)"},
}
ASSUMPTIONS = {
    "gain": {"value": 9.0, "range": (5.0, 14.0), "unit": "e-folds per (sin 2 delta) per unit grip", "source": "rocking growth over one gentle spin, reduced rattleback model: assumed, not measured"},
    "grip_table": {"value": 0.5, "range": (0.3, 0.7), "unit": "–", "source": "PLA belly on a hard smooth table: assumed, not measured"},
    "damp_table": {"value": 0.2, "range": (0.05, 0.4), "unit": "e-folds", "source": "rocking lost on a hard table over one spin: assumed, not measured"},
    "damp_pad": {"value": 2.5, "range": (1.5, 4.0), "unit": "e-folds", "source": "rocking lost on a pad of 4 sheets of paper folded twice (16 layers): assumed, not measured"},
    "need": {"value": 0.6, "range": (0.4, 0.9), "unit": "e-folds", "source": "growth needed before the rocking turns the spin: assumed, not measured"},
    "p_fast": {"value": 0.15, "range": (0.05, 0.3), "unit": "–", "source": "share of a child's spins that are too fast and carry past: assumed, not measured"},
}
NOISE = {"spin": {"sd": 0.35, "unit": "e-folds", "what": "try-to-try difference in a child's gentle spin (speed and wobble at the start): assumed, not measured"}}


def p_back(p, skew=True, pad=False):
    """Chance that one wrong-way spin ends turning back."""
    if not skew:
        return 0.0
    grip = p["grip_table"]
    damp = p["damp_pad"] if pad else p["damp_table"]
    growth = p["gain"] * math.sin(2 * math.radians(p["skew_deg"])) * grip - damp
    z = (growth - p["need"]) / NOISE["spin"]["sd"]
    phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    return (1 - p["p_fast"]) * phi


def count(p, skew=True, pad=False):
    return p["tries"] * p_back(p, skew, pad)


RESULTS = {
    "s2_table": ("spinner 2, hard table: turns back (of 4)", lambda p: count(p), "of 4"),
    "s2_right": ("spinner 2, hard table, spun the happy way (clockwise; designed failure): turns back (of 4)", lambda p: 0.0, "of 4"),
    "s1_table": ("spinner 1, hard table: turns back (of 4)", lambda p: count(p, skew=False), "of 4"),
    "s2_pad": ("spinner 2, paper pad (designed failure): turns back (of 4)", lambda p: count(p, pad=True), "of 4"),
    "growth_table": ("spinner 2 rocking growth on the table", lambda p: p["gain"] * math.sin(2 * math.radians(p["skew_deg"])) * p["grip_table"] - p["damp_table"], "e-folds"),
}


def _effect(ex, p, pa, pb, n_tries, rng):
    """Count difference b - a over n_tries spins each, binomial; SE over 300 simulated families."""
    est = []
    for _ in range(300):
        a = sum(rng.random() < pa for _ in range(n_tries))
        b = sum(rng.random() < pb for _ in range(n_tries))
        est.append(b - a)
    s = ex.stats(est)
    return n_tries * (pb - pa), max(s["sd"], 1e-9)


def extra(ex, p0, seed):
    rng = random.Random(seed)
    comps = [("spinner 1 → spinner 2, hard table", lambda p: p_back(p, skew=False), lambda p: p_back(p)),
             ("clockwise → anticlockwise, spinner 2, hard table (designed failure: the first spins go the happy way)", lambda p: 0.0, lambda p: p_back(p)),
             ("paper pad → hard table, spinner 2 (Try this too, supporting only)", lambda p: p_back(p, pad=True), lambda p: p_back(p))]
    L = ["## Effects (counts of 4 wrong-way spins)", "",
         "| comparison | band | effect | SE (one family) | ratio | verdict |", "|---|---|---|---|---|---|"]
    for name, fa, fb in comps:
        for n, band in ((4, "6–8, 4 spins"), (4, "9–12, 4 spins (grid)")):
            eff, se = _effect(ex, p0, fa(p0), fb(p0), n, rng)
            r, v = ex.observable(eff, se)
            L.append(f"| {name} | {band} | {ex.fmt(eff)} | {ex.fmt(se)} | {r:.1f} | {v} |")
    L += ["", "### Simulated homes (every assumption drawn over its range at once, 500 homes, 4 spins)", "",
          "| comparison | not visible | marginal | clear |", "|---|---|---|---|"]
    for name, fa, fb in comps:
        cnt = {"not visible": 0, "marginal": 0, "clear": 0}
        for _ in range(500):
            p = dict(p0)
            for k, a in ASSUMPTIONS.items():
                p[k] = rng.uniform(*a["range"])
            eff, se = _effect(ex, p, fa(p), fb(p), 4, rng)
            cnt[ex.observable(eff, se)[1]] += 1
        L.append(f"| {name} | {cnt['not visible'] / 5:.1f} % | {cnt['marginal'] / 5:.1f} % | {cnt['clear'] / 5:.1f} % |")
    L += ["", "### Worst case (all assumptions at their worst for the effect at once)", ""]
    bad = dict(p0, gain=5.0, grip_table=0.3, damp_table=0.4, need=0.9, p_fast=0.3)
    L.append(f"- spinner 2 on the table: {ex.fmt(count(bad))} of 4 turn back; spinner 1: 0 of 4")
    badf = dict(p0, gain=14.0, grip_table=0.7, damp_pad=1.5, need=0.4, p_fast=0.05)
    L.append(f"- designed failure at its weakest (strong skew, thin pad): spinner 2 on the pad {ex.fmt(count(badf, pad=True))} of 4 against table {ex.fmt(count(badf))} of 4")
    L.append(f"- skew range (CAD may land 8 to 16 deg): table {ex.fmt(count(dict(p0, skew_deg=8.0)))} / {ex.fmt(count(dict(p0, skew_deg=16.0)))} of 4")
    return L
