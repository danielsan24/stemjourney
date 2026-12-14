"""DY-3 expected-result model (stage 1, build run 7): rubber-band racer.
One variable: the number of winds (5, 10, 15, 20). Try This Too: big rear wheels (60 -> 76 mm).
Response = distance from the start line to where the racer stops on a smooth hard floor (m).
Physics: the motor band runs from the front peg to the hook collar on the rear axle and is wound round the axle.
Its torque on the axle is a pre-tension part T0 (the band is already stretched when hooked) plus k per wind (each wind
pulls more band onto the axle). While the torque is above what the tyres can pass to the floor (grip x rear weight x R),
the wheels spin and that wind is wasted; below it, each wind unwinds as one wheel turn = pi x D of travel. Once the band
is slack the racer coasts. So distance grows with winds, but the last winds of a big wind count are partly spent on
wheel-spin, and the coast is the same for every count: 20 winds go less than four times as far as 5.
Bare plastic wheels (designed failure) have a much lower grip, so most winds are spent spinning in place.
Effect size modelled, not bench-tested. Every assumption is assumed, not measured.
"""
import math
import random

META = {"exp": "DY-3", "title": "Rubber-band Racer",
        "response": "distance from the start line to where the racer stops", "unit": "m",
        "booklet_says": "not built; 5 winds about 1 m, 20 winds about 3-4 m (less than four times 5 winds); bare wheels a hand's width"}

INPUTS = {
    "winds": {"value": 10.0, "unit": "turns", "note": "the one variable: 5, 10, 15, 20 winds"},
    "wheel_d_mm": {"value": 60.0, "unit": "mm", "note": "rear wheel diameter: 60 mm (Try This Too: 76 mm)"},
    "mass_g": {"value": 62.0, "unit": "g", "note": "racer, planned print 43 g of the racer parts + skewers, straws, bands"},
}
ASSUMPTIONS = {
    "T0": {"value": 2.5, "range": (1.8, 3.4), "unit": "N·mm", "source": "pre-tension torque of two linked bands hooked to the axle collar: assumed, not measured"},
    "k": {"value": 0.12, "range": (0.08, 0.2), "unit": "N·mm per wind", "source": "extra torque per wind: assumed, not measured"},
    "grip": {"value": 0.5, "range": (0.35, 0.7), "unit": "–", "source": "rubber-band tyre on a smooth hard floor: assumed, not measured"},
    "grip_bare": {"value": 0.15, "range": (0.1, 0.22), "unit": "–", "source": "bare PLA wheel on a smooth hard floor: assumed, not measured"},
    "rear_share": {"value": 0.6, "range": (0.5, 0.7), "unit": "–", "source": "share of weight on the rear axle, from the planned layout: assumed, not measured"},
    "coast_m": {"value": 0.2, "range": (0.1, 0.4), "unit": "m", "source": "coasting after the band goes slack: assumed, not measured"},
}
NOISE = {"distance": {"sd": 0.10, "unit": "× the distance (relative)", "what": "run-to-run variation and marking the stop point on the marked string: assumed, not measured"}}


def distance(p, bare=False):
    W = p["mass_g"] / 1000.0 * 9.81
    R = p["wheel_d_mm"] / 2.0
    mu = p["grip_bare"] if bare else p["grip"]
    G = mu * p["rear_share"] * W * R                       # N·mm the rear wheels can pass to the floor
    grip_winds = max(0.0, (G - p["T0"]) / p["k"])          # winds that unwind without spin
    useful = min(p["winds"], grip_winds)
    creep = 0.02 * (p["winds"] - useful) * math.pi * p["wheel_d_mm"] / 1000.0  # a spinning wheel still nudges the car
    return useful * math.pi * p["wheel_d_mm"] / 1000.0 + (p["coast_m"] if useful > 0 else 0.0) + creep


def bare(p):
    return distance(p, bare=True)


RESULTS = {
    "w5": ("5 winds, tyres on", lambda p: distance(dict(p, winds=5.0)), "m"),
    "w10": ("10 winds, tyres on", lambda p: distance(dict(p, winds=10.0)), "m"),
    "w15": ("15 winds, tyres on", lambda p: distance(dict(p, winds=15.0)), "m"),
    "w20": ("20 winds, tyres on", lambda p: distance(dict(p, winds=20.0)), "m"),
    "ratio_20_5": ("20 winds ÷ 5 winds", lambda p: distance(dict(p, winds=20.0)) / distance(dict(p, winds=5.0)), "×"),
    "bare10": ("10 winds, bare wheels (designed failure)", lambda p: bare(dict(p, winds=10.0)), "m"),
    "big20": ("20 winds, big 76 mm wheels (Try This Too)", lambda p: distance(dict(p, winds=20.0, wheel_d_mm=76.0)), "m"),
}


def _effect(ex, p, f_lo, f_hi, reps, rng):
    lo, hi = f_lo(p), f_hi(p)
    sd = NOISE["distance"]["sd"]
    est = []
    for _ in range(300):
        a = sum(lo * (1 + rng.gauss(0, sd)) for _ in range(reps)) / reps
        b = sum(hi * (1 + rng.gauss(0, sd)) for _ in range(reps)) / reps
        est.append(b - a)
    s = ex.stats(est)
    return hi - lo, s["sd"]


def extra(ex, p0, seed):
    rng = random.Random(seed)
    L = ["## One variable: winds (and the designed failure)", "",
         "| comparison | band | effect | SE (one family) | ratio | verdict |", "|---|---|---|---|---|---|"]
    comps = [("5 → 20 winds, tyres on", lambda p: distance(dict(p, winds=5.0)), lambda p: distance(dict(p, winds=20.0))),
             ("5 → 10 winds, tyres on", lambda p: distance(dict(p, winds=5.0)), lambda p: distance(dict(p, winds=10.0))),
             ("bare → tyres, 10 winds", lambda p: bare(dict(p, winds=10.0)), lambda p: distance(dict(p, winds=10.0)))]
    worst = {}
    for name, flo, fhi in comps:
        for reps, band in ((1, "6–8, one try"), (3, "9–12, middle of three")):
            eff, se = _effect(ex, p0, flo, fhi, reps, rng)
            r, v = ex.observable(eff, se)
            L.append(f"| {name} | {band} | {ex.fmt(eff)} m | {ex.fmt(se)} m | {r:.1f} | {v} |")
    L += ["", "### Simulated homes (every assumption drawn over its range at once, 500 homes, one try per run)", "",
          "| comparison | not visible | marginal | clear |", "|---|---|---|---|"]
    for name, flo, fhi in comps:
        cnt = {"not visible": 0, "marginal": 0, "clear": 0}
        for _ in range(500):
            p = dict(p0)
            for k, a in ASSUMPTIONS.items():
                p[k] = rng.uniform(*a["range"])
            eff, se = _effect(ex, p, flo, fhi, 1, rng)
            cnt[ex.observable(eff, se)[1]] += 1
        L.append(f"| {name} | {cnt['not visible'] / 5:.1f} % | {cnt['marginal'] / 5:.1f} % | {cnt['clear'] / 5:.1f} % |")
    L += ["", "### Worst case (all assumptions at their worst for the effect at once)", ""]
    bad = dict(p0, T0=3.4, k=0.2, grip=0.35, rear_share=0.5, coast_m=0.4)
    L.append(f"- winds 5 → 20 with tyres: {ex.fmt(distance(dict(bad, winds=5.0)))} m → {ex.fmt(distance(dict(bad, winds=20.0)))} m")
    badf = dict(p0, grip_bare=0.22, rear_share=0.7, T0=1.8, k=0.08)
    L.append(f"- bare wheels, 10 winds, at the grippiest bare floor: {ex.fmt(bare(dict(badf, winds=10.0)))} m against tyres {ex.fmt(distance(dict(badf, winds=10.0)))} m")
    L2, _ = ex.factorial_report(distance, ("winds", 5.0, 20.0), ("wheel_d_mm", 60.0, 76.0), p0, ASSUMPTIONS,
                                NOISE["distance"]["sd"], "m", rel=True, seed=seed)
    return L + ["", "## Try This Too: winds × wheel size (60 / 76 mm), supporting only", ""] + L2
