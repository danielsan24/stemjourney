"""MC-1 expected-result model: turn ratios of a meshed pair and of the three-gear train from the tooth counts
(Task D, 2026-11-26): the simplest exact case. Read by tools/expect.py; changes nothing in the CAD or booklet.
Tooth counts and module from cad/mc_1.py (module 2; 15, 30, 45 teeth; backlash 0.25 mm).

Physics. Meshed teeth pass the contact point one for one, so turns_out = turns_in × T_in / T_out exactly; an idler
(middle gear) reverses the direction twice and cancels out of the ratio. Backlash only delays the small arrow by
backlash / pitch circumference of a turn when the turning direction changes.
"""
import math

META = {
    "exp": "MC-1", "title": "Gear Teeth Count",
    "response": "turns of the small gear for one turn of the turning gear, counted by the small arrow returning to its triangle",
    "unit": "turns",
    "booklet_says": "opposite ways; big gear once, small gear 3 times (45 ÷ 15). Middle gear in: still 3, the same way as the big gear. "
                    "Knob in the 30: small gear 2 (content/MC-1/story.md, Expect).",
}

INPUTS = {
    "t_big": {"value": 45, "unit": "teeth", "note": "gear 45"},
    "t_mid": {"value": 30, "unit": "teeth", "note": "gear 30"},
    "t_small": {"value": 15, "unit": "teeth", "note": "gear 15"},
    "module": {"value": 2.0, "unit": "mm", "note": "pitch diameter = module × teeth"},
    "turns_in": {"value": 1.0, "unit": "turns", "note": "the child turns the knob once"},
}

ASSUMPTIONS = {
    "backlash_mm": {"value": 0.25, "range": (0.1, 0.55), "unit": "mm",
                    "source": "design backlash 0.25 mm (cad/mc_1.py); range for ±0.15 mm machine variation: assumed, not measured"},
}

NOISE = {
    "turn count": {"sd": 0.3, "unit": "turns", "what": "missing or double-counting one return of the arrow in about 1 count in 10: assumed, not measured"},
}


def ratio(p, a, b):
    return p["turns_in"] * p[a] / p[b]


def lag_deg(p):
    """angle the small arrow lags when the turning direction reverses (degrees)"""
    return 360.0 * p["backlash_mm"] / (math.pi * p["module"] * p["t_small"])


RESULTS = {
    "pair_45_15": ("pair 45 → 15: small gear turns", lambda p: ratio(p, "t_big", "t_small"), "turns"),
    "pair_30_15": ("pair 30 → 15: small gear turns", lambda p: ratio(p, "t_mid", "t_small"), "turns"),
    "train_45_15": ("train 45 → 30 → 15: small gear turns", lambda p: ratio(p, "t_mid", "t_small") * ratio(dict(p, turns_in=1.0), "t_big", "t_mid"), "turns"),
    "train_mid": ("train: middle gear turns", lambda p: ratio(p, "t_big", "t_mid"), "turns"),
    "lag": ("arrow lag on reversing (backlash)", lag_deg, "degrees"),
}


def extra(ex, p0, seed):
    sd = NOISE["turn count"]["sd"]
    L = ["## What a child's count can tell apart", "",
         "| comparison | effect | noise of one comparison | ratio | verdict |", "|---|---|---|---|---|"]
    rows = [("45 → 15 count vs 'same as the big gear' (1)", ratio(p0, "t_big", "t_small") - 1.0),
            ("45 → 15 count vs 30 → 15 count", ratio(p0, "t_big", "t_small") - ratio(p0, "t_mid", "t_small")),
            ("train vs pair (does the middle gear change the count?)",
             ratio(p0, "t_mid", "t_small") * ratio(dict(p0, turns_in=1.0), "t_big", "t_mid") - ratio(p0, "t_big", "t_small"))]
    for name, eff in rows:
        r, v = ex.observable(eff, math.sqrt(2) * sd)
        L.append(f"| {name} | {ex.fmt(eff)} turns | {ex.fmt(math.sqrt(2) * sd)} turns | {r:.1f} | {v} |")
    L += ["", "The middle gear's effect on the count is exactly 0: a 'not visible' verdict here is the right answer (the story's point: "
          "a middle gear changes the direction, not the count). Backlash moves the small arrow by about 1–3 degrees when the turning "
          "direction reverses, far below a whole turn; it cannot change a count. "
          "Telling 3 from 2 is only 'marginal' with the assumed counting noise (0.3 turn); turning slowly and counting aloud, as the "
          "booklet asks, is what makes the count reliable. The count noise is assumed, not measured."]
    return L
