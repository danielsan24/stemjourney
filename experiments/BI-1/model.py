"""BI-1 expected-result model (stage 1, build run 7): A Drop that Magnifies.
One variable: the drop (end 1 of the drop stick makes the wide drop, end 2 the narrow drop).
Response = the stripe gap on the screen: the distance, read with a ruler held on the phone screen, from one dark
stripe of the stripe frame (printed stripes 1 mm apart) to the next dark stripe, in mm.
Physics (thin plano-convex lens, standard water-drop-lens estimate):
  A drop sitting on the screen glass is a spherical cap of base diameter d and contact angle theta:
  R = d / (2 sin theta). Big drops are flattened by gravity (Bond number Bo = (d/2 / 2.7 mm)^2):
  R_top = R * (1 + flat * Bo). Focal length f = R_top / (n - 1), n = 1.333.
  The selfie camera (focused far away) looks through the drop at a sample in the drop's focal plane; the picture on
  the screen is (f_cam / f) x (screen width / sensor width) times bigger = K / f, with K = f_cam * W_screen / w_sensor.
  The film must sit about h_drop + f above the glass to be sharp; h_drop = R (1 - cos theta).
So the narrow (more curved) drop has the shorter f and the bigger picture. Effect size modelled, not bench-tested.
Every assumption is assumed, not measured, unless a source is named.
"""
import math
import random

META = {"exp": "BI-1", "title": "A Drop that Magnifies",
        "response": "stripe gap on the screen (one dark stripe to the next, printed 1 mm apart), read with a ruler held on the screen",
        "unit": "mm",
        "booklet_says": "model estimate, not bench-tested: wide drop (end 1) about 4 to 10 mm, narrow drop (end 2) about 10 to 26 mm; the narrow drop picture is about 1.5 to 4 times bigger (typically 2 to 3)"}

N_WATER = 1.333
CAP_LEN = 2.7  # capillary length of water, mm (textbook value)

INPUTS = {
    "pitch": {"value": 1.0, "unit": "mm", "note": "printed stripe pitch on the stripe frame (stage 2A CAD)"},
    "end": {"value": 2.0, "unit": "end", "note": "the one variable: end 1 (wide drop) or end 2 (narrow drop)"},
    "grain": {"value": 0.4, "unit": "mm", "note": "a table-salt grain, typical (textbook range 0.3 to 0.5 mm)"},
}
ASSUMPTIONS = {
    "d1": {"value": 4.0, "range": (3.0, 5.0), "unit": "mm", "source": "base diameter of the drop left by end 1 (4 mm tip): assumed, not measured"},
    "d2": {"value": 1.8, "range": (1.2, 2.5), "unit": "mm", "source": "base diameter of the drop left by end 2 (1.5 mm tip): assumed, not measured"},
    "theta": {"value": 90.0, "range": (60.0, 110.0), "unit": "deg", "source": "contact angle of water on a phone's coated screen glass (new coating about 100-110, worn about 60-80): assumed, not measured"},
    "flat": {"value": 0.3, "range": (0.1, 0.5), "unit": "×Bo", "source": "gravity flattening of the drop's top: assumed, not measured"},
    "K": {"value": 48.0, "range": (35.0, 60.0), "unit": "mm", "source": "selfie camera focal length x screen width / sensor width (field of view 70-85 deg, screens 62-75 mm wide): assumed, not measured"},
}
NOISE = {"gap": {"sd": 1.5, "unit": "mm", "what": "a child reading a stripe gap with a ruler held on the screen: assumed, not measured"}}


def _d(p):
    return p["d1"] if int(round(p["end"])) == 1 else p["d2"]


def radius(p):
    d = _d(p)
    r = d / (2 * math.sin(math.radians(p["theta"])))
    bo = (d / 2 / CAP_LEN) ** 2
    return r * (1 + p["flat"] * bo)


def focal(p):
    return radius(p) / (N_WATER - 1)


def mag(p):
    return p["K"] / focal(p)


def gap(p):
    return p["pitch"] * mag(p)


def film_height(p):
    d = _d(p)
    r = d / (2 * math.sin(math.radians(p["theta"])))
    return r * (1 - math.cos(math.radians(p["theta"]))) + focal(p)


RESULTS = {
    "g1": ("stripe gap on screen, end 1 (wide drop)", lambda p: gap(dict(p, end=1.0)), "mm"),
    "g2": ("stripe gap on screen, end 2 (narrow drop)", lambda p: gap(dict(p, end=2.0)), "mm"),
    "ratio": ("times bigger, end 2 over end 1", lambda p: gap(dict(p, end=2.0)) / gap(dict(p, end=1.0)), "×"),
    "m1": ("times bigger on screen, end 1", lambda p: mag(dict(p, end=1.0)), "×"),
    "m2": ("times bigger on screen, end 2", lambda p: mag(dict(p, end=2.0)), "×"),
    "salt1": ("salt grain on screen, end 1", lambda p: p["grain"] * mag(dict(p, end=1.0)), "mm"),
    "salt2": ("salt grain on screen, end 2", lambda p: p["grain"] * mag(dict(p, end=2.0)), "mm"),
    "h1": ("film height above the glass for a sharp picture, end 1", lambda p: film_height(dict(p, end=1.0)), "mm"),
    "h2": ("film height above the glass for a sharp picture, end 2", lambda p: film_height(dict(p, end=2.0)), "mm"),
}


def _contrast(ex, p, rng, reps=1):
    a, b = gap(dict(p, end=1.0)), gap(dict(p, end=2.0))
    sd = NOISE["gap"]["sd"]
    est = []
    for _ in range(300):
        x = sum(a + rng.gauss(0, sd) for _ in range(reps)) / reps
        y = sum(b + rng.gauss(0, sd) for _ in range(reps)) / reps
        est.append(y - x)
    return b - a, ex.stats(est)["sd"]


def extra(ex, p0, seed):
    rng = random.Random(seed)
    L = ["## Contrast: narrow drop (end 2) against wide drop (end 1)", "",
         "| reading | effect | SE | ratio | verdict |", "|---|---|---|---|---|"]
    for reps, band in ((1, "one reading (6-8 by eye; 9-12 ruler)"), (2, "two readings")):
        eff, se = _contrast(ex, p0, rng, reps)
        r, v = ex.observable(eff, se)
        L.append(f"| {band} | {ex.fmt(eff)} mm | {ex.fmt(se)} mm | {r:.1f} | {v} |")
    L += ["", "## Worst case (every assumption at its worst for the contrast at once)", ""]
    bad = dict(p0, d1=3.0, d2=2.5, theta=60.0, flat=0.1, K=35.0)
    eff, se = _contrast(ex, bad, rng)
    r, v = ex.observable(eff, se)
    L.append(f"- wide {ex.fmt(gap(dict(bad, end=1.0)))} mm, narrow {ex.fmt(gap(dict(bad, end=2.0)))} mm: ratio {r:.1f}, {v}. "
             "Reported, not a stop (HUMAN_DIRECTIVES 25: judged on the simulated homes below).")
    L += ["", "## Simulated homes (every assumption drawn over its range at once, 1000 homes, one reading per drop)", ""]
    n = {"not visible": 0, "marginal": 0, "clear": 0}
    wrong = 0
    hmin, hmax = 99.0, 0.0
    for _ in range(1000):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        eff, se = _contrast(ex, p, rng)
        n[ex.observable(eff, se)[1]] += 1
        wrong += eff <= 0
        hmin = min(hmin, film_height(dict(p, end=2.0)), film_height(dict(p, end=1.0)))
        hmax = max(hmax, film_height(dict(p, end=2.0)), film_height(dict(p, end=1.0)))
    L.append(f"- not visible {n['not visible']/10:.1f} %, marginal {n['marginal']/10:.1f} %, clear {n['clear']/10:.1f} %; "
             f"narrow drop not bigger in {wrong/10:.1f} % of homes.")
    L.append(f"- film height for a sharp picture over all homes: {hmin:.1f} to {hmax:.1f} mm above the glass "
             "(stage 2A: the focus slider must cover 2 to 15 mm).")
    L += ["", "## Designed failure: the focus slider at its top (film about 15 mm above the glass)", ""]
    for e in (1, 2):
        h = film_height(dict(p0, end=float(e)))
        L.append(f"- end {e}: sharp at {h:.1f} mm; at 15 mm the film is {15 - h:.1f} mm too high: a blur "
                 "(depth of field about f/10, under 1 mm): the picture is blurry for both drops until the child slides down.")
    return L
