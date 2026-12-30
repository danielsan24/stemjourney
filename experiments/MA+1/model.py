"""MA+1 expected-result model: how many level pointy cups of fine salt fill the box (card).
Read by tools/expect.py and by cad/ma_plus_1.py, which asserts that INPUTS equal the CAD solids. Standard library only.

A cup holds (volume of the cup + what is heaped over its rim) x how tightly its salt lies. A pour loses a little to the tray.
In the box the same salt may lie looser or tighter. So the number of cups that fills the box is
    N = V_box x (1 + settle x pack_box) / [ (V_cup + heap) x (1 + settle x pack_cup) x (1 - spill) ].
The child pours until the salt is nearly at the rim: a gap thinner than a pencil (7 mm) counts as full, and a cup of which a little
is left over still counts as a cup. That rule is run here step by step (counted()).
homes() draws every assumption at once, for one way of filling (WAYS), and gives the share of homes that count 3.
"""
import math
import random

META = {
    "exp": "MA+1", "title": "How Many Pointy Cups Fill the Box?",
    "response": "level pointy cups of fine salt that fill the matching box", "unit": "cups",
    "booklet_says": "Three level cups fill the box, for the square pair and for the round pair. After the third cup the salt is within "
                    "about 5 mm of the rim, a little under or a little over.",
}
INPUTS = {   # from the CAD (asserted by cad/ma_plus_1.py)
    "v_square_box": {"value": 120.0, "unit": "ml", "note": "square box, filled level: 50 x 50 x 48 mm"},
    "v_pyramid": {"value": 40.0, "unit": "ml", "note": "pyramid, filled level: 50 x 50 mm mouth, 48 mm deep"},
    "v_round_box": {"value": 94.2, "unit": "ml", "note": "round box, filled level: 50 mm across, 48 mm deep"},
    "v_cone": {"value": 31.4, "unit": "ml", "note": "cone, filled level: 50 mm across the mouth, 48 mm deep"},
    "width": {"value": 50.0, "unit": "mm", "note": "inside width of every mouth"},
    "depth": {"value": 48.0, "unit": "mm", "note": "inside depth of all four parts"},
    "pencil": {"value": 7.0, "unit": "mm", "note": "a gap thinner than a pencil counts as full"},
}
ASSUMPTIONS = {
    "loose": {"value": 1.22, "range": (1.10, 1.32), "unit": "g/ml", "source": "fine table salt, poured loosely; assumed, not measured"},
    "settle": {"value": 0.12, "range": (0.06, 0.17), "unit": "-", "source": "how much tighter salt lies after hard tapping; assumed, not measured"},
    "pack_cup": {"value": 0.2, "range": (0.0, 0.5), "unit": "-", "source": "spooned in and scraped flat, not tapped: 0 = loose, 1 = tapped hard; assumed, not measured"},
    "pack_box": {"value": 0.2, "range": (0.0, 0.5), "unit": "-", "source": "poured in and smoothed with the back of a spoon, not shaken; assumed, not measured"},
    "heap": {"value": 0.0, "range": (-0.5, 1.0), "unit": "mm", "source": "how far the scraped salt stands above (below) the rim of the cup; assumed, not measured"},
    "spill": {"value": 0.015, "range": (0.0, 0.05), "unit": "-", "source": "share of each pour that misses the box or stays in the cup; assumed, not measured"},
    "size_cup": {"value": 0.0, "range": (-0.25, 0.15), "unit": "mm", "source": "inside width of the cup against the plan (printer); assumed, not measured"},
    "size_box": {"value": 0.0, "range": (-0.25, 0.15), "unit": "mm", "source": "inside width of the box against the plan (printer); assumed, not measured"},
}
NOISE = {"level of the salt judged by eye": {"sd": 1.5, "unit": "mm", "what": "the salt in the box is never quite flat: assumed, not measured"}}

# ways of filling: what changes against ASSUMPTIONS. heap_mm: height of the hill left on the cup (a pyramid or cone of salt on its mouth)
WAYS = {
    "level: spoon in, scrape flat, pour, smooth (the card)": {},
    "level, but the box is shaken to flatten the salt": {"pack_box": (0.5, 1.0)},
    "level, but the cup is tapped hard while it is filled": {"pack_cup": (0.5, 1.0)},
    "heaped: no scraping": {"heap_mm": (5.0, 14.0)},
}
PAIRS = {"square": ("v_square_box", "v_pyramid"), "round": ("v_round_box", "v_cone")}


def cups(p, pair="square"):
    """cups needed, not rounded"""
    vb, vc = p[PAIRS[pair][0]], p[PAIRS[pair][1]]
    vb *= (1 + p["size_box"] / p["width"]) ** 2
    vc *= (1 + p["size_cup"] / p["width"]) ** 2
    mouth = p[PAIRS[pair][0]] / p["depth"]                       # cm2 x 0.1: ml per mm of height, the same for box and cup
    vc += mouth * p["heap"] + mouth * p.get("heap_mm", 0.0) / 3
    return vb * (1 + p["settle"] * p["pack_box"]) / (vc * (1 + p["settle"] * p["pack_cup"]) * (1 - p["spill"]))


def gap(p, n, pair="square"):
    """mm from the salt to the rim of the box after n cups (minus = more salt than fits)"""
    return p["depth"] * (1 - n / cups(p, pair))


def counted(p, pair="square", see=0.0):
    """the child's rule: pour cups until the gap looks thinner than a pencil"""
    n = 1
    while gap(p, n, pair) + see >= p["pencil"]:
        n += 1
    return n


def masses(p):
    """grams of level salt in each part"""
    f = lambda k, pk: p[k] * p["loose"] * (1 + p["settle"] * p[pk])
    return {"square_box": f("v_square_box", "pack_box"), "pyramid": f("v_pyramid", "pack_cup"),
            "round_box": f("v_round_box", "pack_box"), "cone": f("v_cone", "pack_cup")}


RESULTS = {
    "square": ("pyramids that fill the square box", lambda p: cups(p, "square"), "cups"),
    "round": ("cones that fill the round box", lambda p: cups(p, "round"), "cups"),
    "gap2": ("gap to the rim after 2 cups", lambda p: gap(p, 2), "mm"),
    "gap3": ("gap to the rim after 3 cups", lambda p: gap(p, 3), "mm"),
}


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def homes(way=None, n=20000, seed=20261229):
    """n simulated homes: every assumption drawn at once (even chance over its range), both pairs filled"""
    rng, p0, sd = random.Random(seed), base(), list(NOISE.values())[0]["sd"]
    over = WAYS[way] if way else {}
    out = {"three": 0, "both": 0, "g3": [], "N": [], "diff": 0}
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        for k, r in over.items():
            p[k] = rng.uniform(*r)
        a = counted(p, "square", rng.gauss(0, sd))
        p["size_cup"], p["size_box"] = (rng.uniform(*ASSUMPTIONS[k]["range"]) for k in ("size_cup", "size_box"))
        b = counted(p, "round", rng.gauss(0, sd))
        out["three"] += a == 3
        out["both"] += a == b == 3
        out["diff"] += a != b
        out["g3"].append(gap(p, 3)); out["N"].append(cups(p))
    q = lambda xs, f: sorted(xs)[int(f * (len(xs) - 1))]
    return {"three": out["three"] / n, "both": out["both"] / n, "differ": out["diff"] / n,
            "gap3_p05": q(out["g3"], .05), "gap3_p95": q(out["g3"], .95), "N_p05": q(out["N"], .05), "N_p95": q(out["N"], .95),
            "near": sum(abs(g) <= 5 for g in out["g3"]) / n}


def scale_ratio(n=20000, seed=7):
    """9-12: the empty square box stands on the scale at zero; one level pyramid is poured in and read; then the box is filled,
    scraped level and read. Full box / one cup, scale reading to 1 g. (p05, p95)"""
    rng, p0, xs = random.Random(seed), base(), []
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        m = masses(p)
        mouth = p["v_square_box"] / p["depth"] * p["loose"]
        box = round(m["square_box"] * (1 + p["size_box"] / p["width"]) ** 2 + mouth * rng.uniform(-0.5, 1.0))
        cup = round((m["pyramid"] * (1 + p["size_cup"] / p["width"]) ** 2 + mouth * p["heap"]) * (1 - p["spill"]))
        xs.append(box / cup)
    xs.sort()
    return xs[int(.05 * n)], xs[int(.95 * n)]


def extra(ex, p0, seed):
    sd = list(NOISE.values())[0]["sd"]
    L = ["## What the child can see", "", "The three guesses are 2, 3 and 4 cups. One cup is 16 mm of salt in the box.", "",
         "| what | nominal | ratio to the eye's error | verdict |", "|---|---|---|---|"]
    for t, e in (("2 cups are not enough: gap to the rim", gap(p0, 2)), ("no room for a 4th cup: salt that would stand above the rim", -gap(p0, 4))):
        r, v = ex.observable(e, sd)
        L.append(f"| {t} | {e:.1f} mm | {r:.1f} | {v} |")
    L += ["", "## Simulated homes (20000 each, every assumption varied at once)", "",
          "| way of filling | square pair: counts 3 | both pairs count 3 | cups needed (9 of 10 homes) | gap after 3 cups (9 of 10 homes) |",
          "|---|---|---|---|---|"]
    for w in WAYS:
        h = homes(w)
        L.append(f"| {w} | {100 * h['three']:.1f} % | {100 * h['both']:.1f} % | {h['N_p05']:.2f} to {h['N_p95']:.2f} | {h['gap3_p05']:.1f} to {h['gap3_p95']:.1f} mm |")
    lo, hi = scale_ratio()
    m = masses(p0)
    L += ["", "A minus gap is salt left over in the third cup.", "",
          f"9–12, by weight: box {m['square_box']:.0f} g, pyramid {m['pyramid']:.0f} g; box divided by cup {lo:.2f} to {hi:.2f} in 9 of 10 homes "
          "(scale that shows whole grams).", "", "The effect is modelled, not bench-tested."]
    return L
