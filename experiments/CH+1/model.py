"""CH+1 expected-result model: does the pot come up with the disc, pulled slowly and pulled fast (card).
Read by tools/expect.py and by cad/ch_plus_1.py, which asserts that INPUTS equal the CAD. Standard library only.

The goo: a Wyart-Cates suspension. At low stress its grains slide past each other on a film of water; above a stress SIGMA they
touch and rub, and the fullness at which the goo locks falls from phi_free to phi_rub:
    share rubbing f = exp(-sigma_on / s),  phi_lock = phi_rub f + phi_free (1 - f),  s = eta x rate / (1 - phi / phi_lock)^2.
Followed upwards from rest, the stress jumps when the rate passes a limit; a locked goo carries at most `grip`.
source: Han, Wyart, Peters, Jaeger, "Shear fronts in shear-thickening suspensions" (phi_free 0.593, phi_rub 0.452, sigma_on 20.4 Pa,
    fullness from the weights, equation 11), https://arxiv.org/pdf/1711.02196, numbers only
source: Majumdar, Peters, Han, Jaeger, "Dynamic shear jamming in dense granular suspensions under extension" (a 25 mm plate pulled
    up out of cornstarch goo: about 50 Pa at 0.5 mm/s, up to about 70 kPa at 8 mm/s, in a liquid thicker than water),
    https://arxiv.org/abs/1603.02247, numbers only
The pull: goo must stream round the disc, past its edge and through the ring between disc and pot. The pot leaves the tray when
the disc pulls harder than pot and goo weigh (plus what speeding them up takes). homes() draws every assumption at once.
"""
import math
import random

G, RHO_STARCH, RHO_WATER, DAMP, PORES = 9.81, 1630.0, 1000.0, 0.13, 0.31      # last three: source 1

META = {
    "exp": "CH+1", "title": "The Goo That Fights Back",
    "response": "does the pot come up with the disc", "unit": "yes or no",
    "booklet_says": "Pulled out slowly, the disc slides out and the pot stays on the tray. Tugged fast, the pot comes up with the disc.",
}
INPUTS = {   # from the CAD (asserted by cad/ch_plus_1.py) and from the recipe
    "disc": {"value": 40.0, "unit": "mm", "note": "disc across"},
    "edge": {"value": 8.0, "unit": "mm", "note": "height of the disc's edge"},
    "land_w": {"value": 3.0, "unit": "mm", "note": "width of one rib under the disc (0 = plain flat disc)"},
    "land_l": {"value": 86.8, "unit": "mm", "note": "length of all ribs together"},
    "water": {"value": 6.0, "unit": "spoons", "note": "level dessert spoons of water"},
    "starch": {"value": 8.0, "unit": "spoons", "note": "level dessert spoons of cornstarch to start with"},
}
ASSUMPTIONS = {
    "spoon": {"value": 10.0, "range": (7.0, 13.0), "unit": "ml", "source": "a level dessert spoon; assumed, not measured"},
    "bulk": {"value": 0.60, "range": (0.48, 0.74), "unit": "g/ml", "source": "cornstarch in a level spoon, fluffy to pressed; assumed, not measured"},
    "miscount": {"value": 0.0, "range": (-0.08, 0.08), "unit": "-", "source": "spoons not quite level, starch against water; assumed, not measured"},
    "phi_rub": {"value": 0.452, "range": (0.43, 0.475), "unit": "-", "source": "source 1; range for other makes of cornstarch assumed, not measured"},
    "phi_free": {"value": 0.593, "range": (0.57, 0.61), "unit": "-", "source": "source 1; range assumed, not measured"},
    "sigma_on": {"value": 20.4, "range": (8.0, 30.0), "unit": "Pa", "source": "source 1; range assumed, not measured"},
    "log_eta": {"value": 0.5, "range": (0.0, 1.2), "unit": "-", "source": "the liquid between the grains is 10^this times as thick as water (fine starch, air); assumed, not measured"},
    "log_grip": {"value": 3.3, "range": (2.7, 4.0), "unit": "-", "source": "most stress locked goo carries before it slips or cracks, 10^this Pa (500 Pa to 10 kPa); assumed, not measured; source 2 has up to 70 kPa"},
    "tap": {"value": 0.015, "range": (-0.01, 0.04), "unit": "-", "source": "the tap test says 'hard' when the goo is this much fuller than phi_rub; assumed, not measured"},
    "pot": {"value": 66.0, "range": (55.0, 80.0), "unit": "mm", "source": "inside width of the pot at the goo; the card asks for room for a finger beside the disc; assumed, not measured"},
    "pot_g": {"value": 13.0, "range": (6.0, 25.0), "unit": "g", "source": "empty plastic yoghurt pot; assumed, not measured"},
    "v_slow": {"value": 4.0, "range": (2.0, 9.0), "unit": "mm/s", "source": "slow pull: out of the goo in a count of ten; assumed, not measured"},
    "v_fast": {"value": 250.0, "range": (100.0, 600.0), "unit": "mm/s", "source": "quick tug by a child; assumed, not measured"},
    "film": {"value": 0.10, "range": (0.04, 0.30), "unit": "mm", "source": "goo left between the disc and the bottom of the pot; assumed, not measured"},
}
NOISE = {"is the pot off the tray": {"sd": 2.0, "unit": "mm", "what": "seen from the side; assumed, not measured"}}
TUG_MM = 20.0          # way over which a tug gets up to speed
MAX_STARCH = 16        # a home that needs more has gone wrong


def fullness(starch_g, water_g):
    """share of the goo's volume taken by swollen grains (source 1, equation 11)"""
    s, w = (1 - DAMP) * starch_g / RHO_STARCH, water_g / RHO_WATER + DAMP * starch_g / RHO_WATER
    return s / (s + w) / (1 - PORES)


def recipe(p, starch, water=None):
    """(fullness, goo in g, goo in ml)"""
    w = (p["water"] if water is None else water) * p["spoon"]
    s = starch * p["spoon"] * p["bulk"] * (1 + p["miscount"])
    return fullness(s, w), s + w, s * (1 - DAMP) / 1.63 + w + DAMP * s


def stress(p, phi, rate):
    """Pa in the goo at this shear rate, coming from rest"""
    eta, cap, s = 0.001 * 10 ** p["log_eta"], 10 ** p["log_grip"], 0.01
    while s < cap:
        f = math.exp(-p["sigma_on"] / s)
        lock = p["phi_rub"] * f + p["phi_free"] * (1 - f)
        if phi < lock and s * (1 - phi / lock) ** 2 / eta >= rate:
            return s
        s *= 1.06
    return cap


def pull(p, phi, v):
    """N that the goo holds the disc with at speed v (mm/s)"""
    r, gap = p["disc"] / 2, max((p["pot"] - p["disc"]) / 2, 1.0)
    area = math.pi * r * r * 1e-6
    through = v * p["disc"] ** 2 / (p["pot"] ** 2 - p["disc"] ** 2)          # speed of the goo in the ring
    return area * (16 / math.pi * stress(p, phi, v / r) + 2 * stress(p, phi, 6 * (through + v) / gap) * (p["edge"] + gap) / gap)


def unstick_s(p, phi, force):
    """seconds until a disc resting on the bottom comes free under this force: goo must creep in under it"""
    eta = 0.001 * 10 ** p["log_eta"] / max(1 - phi / p["phi_free"], 0.02) ** 2
    h = p["film"] * 1e-3
    if p["land_w"]:
        w, l = p["land_w"] * 1e-3, p["land_l"] * 1e-3
        force = min(force, p["sigma_on"] * w / h * w * l / 3)                   # faster than this and the film itself would lock
        return eta * l * w ** 3 / (2 * force * h * h)
    r = p["disc"] / 2e3
    force = min(force, p["sigma_on"] * r / h * math.pi * r * r / 2)
    return 3 * math.pi * eta * r ** 4 / (4 * force * h * h)


def weight(p, goo_g, v=0.0):
    a = (v / 1000) ** 2 / (2 * TUG_MM / 1000)
    return (goo_g + p["pot_g"]) / 1000 * (G + a)


def tuned(p, rng=None):
    """the child's recipe: add a level spoon, stir, tap; stop when a tap feels hard. None: never"""
    n = int(p["starch"])
    while n <= MAX_STARCH:
        if recipe(p, n)[0] >= p["phi_rub"] + p["tap"] + (rng.gauss(0, 0.005) if rng else 0):
            return n
        n += 1
    return None


def trial(p, starch, water=None):
    """(slow pull leaves the pot down, fast pull lifts it, slow N, fast N, weight N, fullness)"""
    phi, g, ml = recipe(p, starch, water)
    if phi >= p["phi_free"] - 0.01:
        return False, True, 99.0, 99.0, weight(p, g), phi                       # crumbly: it does not flow at all
    w, slow, fast = weight(p, g), pull(p, phi, p["v_slow"]), pull(p, phi, p["v_fast"])
    return slow < w and unstick_s(p, phi, 0.7 * w) < 5, fast > weight(p, g, p["v_fast"]), slow, fast, w, phi


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


RESULTS = {
    "spoons": ("spoons of cornstarch until a tap feels hard (6 of water)", lambda p: float(tuned(p) or 99), "spoons"),
    "weight": ("weight of pot and goo", lambda p: weight(p, recipe(p, tuned(p) or MAX_STARCH)[1]), "N"),
    "slow": ("pull of the goo on the disc, slow", lambda p: trial(p, tuned(p) or MAX_STARCH)[2], "N"),
    "fast": ("pull of the goo on the disc, fast", lambda p: trial(p, tuned(p) or MAX_STARCH)[3], "N"),
    "depth": ("depth of the goo", lambda p: recipe(p, tuned(p) or MAX_STARCH)[2] * 1000 / (math.pi / 4 * p["pot"] ** 2), "mm"),
}

WAYS = {   # what changes against the card; "fixed": (cornstarch, water) without the tap test
    "the card: a spoon at a time until a tap feels hard, 40 mm disc with ribs": {},
    "the same, plain flat disc without ribs": {"land_w": 0.0},
    "the same, 45 mm disc (the prepared size)": {"disc": 45.0, "land_l": 100.0},
    "the same, 34 mm disc": {"disc": 34.0, "land_l": 72.0},
    "fixed recipe, 9 cornstarch to 6 water (3 to 2)": {"fixed": (9, 6)},
    "fixed recipe, 12 cornstarch to 6 water (2 to 1)": {"fixed": (12, 6)},
    "the card, any small pot (43 to 55 mm wide)": {"_pot": (43.0, 55.0)},
    "the card, slow pull done in a count of three": {"_v_slow": (9.0, 20.0)},
    "the card, goo left to settle and not stirred": {"_settle": (0.03, 0.09)},
}


def draw(rng, way):
    p = base()
    for k, v in ASSUMPTIONS.items():
        p[k] = rng.uniform(*v["range"])
    for k, v in way.items():
        if k.startswith("_"):
            p[k[1:]] = rng.uniform(*v)
        elif k != "fixed":
            p[k] = v
    if p["pot"] < p["disc"] + 3:
        p["pot"] = p["disc"] + 3
    return p


def homes(way=None, n=6000, seed=20261229, more_water=(1, 2, 3)):
    """n simulated homes: every assumption drawn at once. first: slow pull leaves the pot down and fast pull lifts it, first go.
    helped: the same after the help row (pot stays down in the fast pull: one more spoon of cornstarch, up to 3 times)."""
    way = WAYS[way] if way else {}
    rng = random.Random(seed)
    n_ok = {"slow": 0, "fast": 0, "first": 0, "helped": 0}
    thin, lists = dict.fromkeys(more_water, 0), {k: [] for k in ("spoons", "starch_g", "goo_ml", "depth_mm", "weight_N", "slow_N", "fast_N")}
    for _ in range(n):
        p = draw(rng, way)
        k, water = way["fixed"] if "fixed" in way else (tuned(p, rng), p["water"])
        k = k or MAX_STARCH
        if "settle" in p:                                                        # goo at the bottom has grown fuller; no tug modelled
            phi, g, _ml = recipe(p, k, water)
            w, ph = weight(p, g), phi + p["settle"]
            down, up = ph < p["phi_free"] - 0.01 and pull(p, ph, p["v_slow"]) < w and unstick_s(p, ph, 0.7 * w) < 5, True
        else:
            down, up, s, f, w, phi = trial(p, k, water)
        n_ok["slow"] += down; n_ok["fast"] += up; n_ok["first"] += down and up
        if "settle" in p:
            continue
        tries = 0
        while not up and tries < 3 and "fixed" not in way:
            k += 1; tries += 1
            down, up, s, f, w, phi = trial(p, k, water)
        n_ok["helped"] += down and up
        phi, g, ml = recipe(p, k, water)
        for name, x in (("spoons", k), ("starch_g", k * p["spoon"] * p["bulk"] * (1 + p["miscount"])), ("goo_ml", ml),
                        ("depth_mm", ml * 1000 / (math.pi / 4 * p["pot"] ** 2)), ("weight_N", w), ("slow_N", s), ("fast_N", f)):
            lists[name].append(x)
        if down and up and "fixed" not in way:
            for x in more_water:
                thin[x] += not trial(p, k, water + x)[1]
    out = {k: v / n for k, v in n_ok.items()}
    out["thin"] = {x: v / max(n_ok["helped"], 1) for x, v in thin.items()}
    for k, xs in lists.items():
        xs.sort()
        out[k] = [xs[int(q * (len(xs) - 1))] for q in (.05, .5, .95, 1)] if xs else []
    return out


def extra(ex, p0, seed):
    L = ["## Simulated homes (6000 each, every assumption varied at once)", "",
         "| way | slow pull: pot stays down | fast pull: pot comes up | both, first go | both, after the help row |", "|---|---|---|---|---|"]
    for w in WAYS:
        h = homes(w)
        fixed = "fixed" in WAYS[w] or "_settle" in WAYS[w]
        fast = "not modelled" if "_settle" in WAYS[w] else f"{100 * h['fast']:.0f} %"
        first = "-" if "_settle" in WAYS[w] else f"{100 * h['first']:.0f} %"
        L.append(f"| {w} | {100 * h['slow']:.0f} % | {fast} | {first} | {'-' if fixed else format(100 * h['helped'], '.0f') + ' %'} |")
    h = homes()
    r = lambda k, d=1: f"{h[k][0]:.{d}f} to {h[k][2]:.{d}f}"
    L += ["", "Help row: the pot stays down in the fast pull, so one more spoon of cornstarch goes in, up to three times.", "",
          f"9 of 10 homes: {r('spoons', 0)} level spoons of cornstarch ({r('starch_g', 0)} g) to 6 of water; goo {r('depth_mm', 0)} mm deep; pot and goo weigh "
          f"{r('weight_N')} N; the goo holds the disc with {r('slow_N', 4)} N (slow) and {r('fast_N')} N (fast).", "",
          "9-12, go further: the fast pull no longer lifts the pot after 1, 2 or 3 more spoons of water in "
          + ", ".join(f"{100 * v:.0f} %" for v in h["thin"].values()) + " of the homes where it lifted before.", "",
          "The effect is modelled, not bench-tested."]
    return L


if __name__ == "__main__":
    for w in WAYS:
        h = homes(w)
        print(w, {k: round(h[k], 3) for k in ("slow", "fast", "first", "helped")}, {k: round(v, 2) for k, v in h["thin"].items()})
    print(homes())
