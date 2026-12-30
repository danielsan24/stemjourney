"""MS+2 expected-result model: how much water a stone and three small steel spoons push out of the can, and what the child works out.
Read by tools/expect.py and by cad/ms_plus_2.py, which asserts that INPUTS equal the CAD. Standard library only.

The child weighs a thing, lowers it into the brim-full can on a string, catches the water that runs out, weighs that water, and
divides: weight of the thing / weight of its water = how many times as heavy as water it is. 1 ml of water is taken as 1 g.
Mistakes in the water: the level at which the spout stops dripping differs a little every time (skin of the water, a nudge, a lean of
the can); a child stops waiting too early; drops splash away; a bubble hides between the spoons; the string and band take up room; the
scale shows whole grams; the pot is not quite dry the second time.
rise() computes how high the water climbs above the notch while the thing goes in: over the rim it would be lost.
homes() draws every assumption at once, for one arrangement (WAYS). Nothing here is measured.
"""
import math
import random

META = {
    "exp": "MS+2", "title": "The Overflow Can Detective",
    "response": "weight of the thing divided by the weight of the water it pushed out", "unit": "times",
    "booklet_says": "The stone is about 2 to 3 times as heavy as its water, the three steel spoons about 6 to 10 times.",
}
INPUTS = {   # from the CAD (asserted by cad/ms_plus_2.py)
    "bore_d": {"value": 48.0, "unit": "mm", "note": "inside of the can; the water's surface is 1810 mm2"},
    "freeboard": {"value": 13.7, "unit": "mm", "note": "water level to the rim"},
    "notch_half": {"value": 11.0, "unit": "mm", "note": "half the width of the notch at the rim"},
    "spoons": {"value": 3, "unit": "", "note": "small all-steel spoons in one bundle"},
}
A = "assumed, not measured"
ASSUMPTIONS = {
    "stone_ml": {"value": 38.0, "range": (22.0, 74.0), "unit": "ml", "source": f"a stone at most 42 mm wide and 80 mm long, 60 g or more (80 x 42 x 42 mm, egg-shaped, is 74 ml); {A}"},
    "stone_rho": {"value": 2.65, "range": (2.3, 3.0), "unit": "g/ml", "source": f"smooth, hard stones: sandstone and limestone to basalt; {A}"},
    "spoon_g": {"value": 22.0, "range": (15.0, 32.0), "unit": "g", "source": f"one small all-steel spoon; {A}"},
    "spoon_rho": {"value": 7.85, "range": (7.7, 8.0), "unit": "g/ml", "source": f"stainless steel; {A}"},
    "tie_ml": {"value": 0.5, "range": (0.2, 0.9), "unit": "ml", "source": f"rubber band and wet string under water; they weigh about as much as their water; {A}"},
    "level_mm": {"value": 0.25, "range": (0.1, 0.5), "unit": "mm", "source": f"spread (1 sd) of the level at which the dripping stops; {A}"},
    "early_ml": {"value": 0.3, "range": (0.0, 0.8), "unit": "ml", "source": f"water still to come when the child calls the last drop, on average; {A}"},
    "splash_ml": {"value": 0.2, "range": (0.0, 0.7), "unit": "ml", "source": f"drops that miss the pot; {A}"},
    "bubble_ml": {"value": 0.1, "range": (0.0, 0.4), "unit": "ml", "source": f"air held between the spoons; {A}"},
    "damp_g": {"value": 0.2, "range": (0.0, 0.6), "unit": "g", "source": f"water left in the wiped pot; {A}"},
    "gain": {"value": 1.0, "range": (0.98, 1.02), "unit": "x", "source": f"a kitchen scale's error; {A}"},
    "lower_s": {"value": 5.0, "range": (2.5, 9.0), "unit": "s", "source": f"time to lower the thing into the water, counting to five; {A}"},
}
NOISE = {
    "one reading": {"sd": 0.29, "unit": "g", "what": "a scale that shows whole grams (even spread over 1 g); three readings for each thing"},
}
WAYS = {
    "the card: slim can, three spoons, wait for the last drop": {},
    "one spoon instead of three": {"spoons": 1},
    "a wide can, 80 mm inside": {"bore_d": 80.0},
    "the prepared can, 52.8 mm inside, and one spoon": {"bore_d": 52.8, "spoons": 1},
    "no waiting: the pot is swapped and weighed while water still runs": {"early_ml": (1.5, 5.0)},
    "filled by eye up to the notch, not until it runs over": {"short_mm": (0.0, 3.0)},
    "stone with small holes (pumice, brick)": {"stone_rho": (1.2, 2.2)},
}
CLEAR_GAP = 1.5      # the spoons' number must be at least this many times the stone's, so that no rounding hides it


def area(p):
    return math.pi * p["bore_d"] ** 2 / 4


def true_ratio(kind, p):
    return p["stone_rho"] if kind == "stone" else p["spoon_rho"]


def grams(kind, p):
    return p["stone_ml"] * p["stone_rho"] if kind == "stone" else p["spoons"] * p["spoon_g"]


def water(kind, p):
    """g of water in the pot, middle case (no chance)"""
    v = grams(kind, p) / true_ratio(kind, p) + p["tie_ml"] - p["splash_ml"]
    return v + (p["bubble_ml"] + p["damp_g"] if kind == "spoons" else 0.0) - p.get("short_mm", 0.0) * area(p) / 1000


def ratio(kind, p):
    return (grams(kind, p) + p["tie_ml"]) / max(water(kind, p), 0.5)


def rise(kind, p, dt=0.01):
    """highest the water stands above the notch (mm) while the thing goes in at a steady speed; V-notch formula, Cd 0.58"""
    vol = grams(kind, p) / true_ratio(kind, p)
    tan = p["notch_half"] / p["freeboard"]
    k = 8 / 15 * 0.58 * math.sqrt(2 * 9.81) * tan
    h = top = t = 0.0
    while t < p["lower_s"]:
        out = k * (h / 1000) ** 2.5 * 1e6                      # ml/s
        h = max(0.0, h + (vol / p["lower_s"] - out) * dt * 1000 / area(p))
        top = max(top, h)
        t += dt
    return top


RESULTS = {
    "stone_g": ("weight of the stone", lambda p: grams("stone", p), "g"),
    "stone_water": ("water the stone pushes out, in the pot", lambda p: water("stone", p), "g"),
    "stone_times": ("the stone's number", lambda p: ratio("stone", p), "times"),
    "spoons_g": ("weight of the three spoons", lambda p: grams("spoons", p), "g"),
    "spoons_water": ("water the spoons push out, in the pot", lambda p: water("spoons", p), "g"),
    "spoons_times": ("the spoons' number", lambda p: ratio("spoons", p), "times"),
    "rise": ("highest the water climbs above the notch, stone", lambda p: rise("stone", p), "mm"),
}


def one_try(kind, p, rng):
    """what one child works out: whole grams, both mistakes of the level, drops that came too late"""
    true_v = grams(kind, p) / true_ratio(kind, p)
    late = lambda: min(rng.expovariate(1 / p["early_ml"]), 4 * p["early_ml"]) if p["early_ml"] > 0 else 0.0
    before = late()                                            # water that should have gone before the pot was swapped: too much
    after = late()                                             # water that comes after the pot is taken away: too little
    level = (rng.gauss(0, p["level_mm"]) - rng.gauss(0, p["level_mm"]) - p.get("short_mm", 0.0)) * area(p) / 1000
    tie = p["tie_ml"]
    w = true_v + tie + before - after + level - p["splash_ml"]
    if kind == "spoons":
        w += p["bubble_ml"] + p["damp_g"]
    pot = p["pot_g"]
    read = lambda g: math.floor(g * p["gain"] + rng.random())  # whole grams, the step anywhere
    got = read(pot + max(w, 0.0)) - read(pot)
    return read(grams(kind, p) + tie), got


def homes(way=None, n=5000, seed=20261230, **fixed):
    rng, over = random.Random(seed), dict(WAYS[way] if way else {})
    base = {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}
    o = {k: [] for k in ("stone", "spoons", "stone_w", "spoons_w", "stone_g", "spoons_g", "rise", "order", "clear", "stone_band", "spoon_band", "dry")}
    while len(o["stone"]) < n:
        p = dict(base)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        p["pot_g"] = rng.uniform(5, 15)
        for k, r in over.items():
            p[k] = rng.uniform(*r) if isinstance(r, tuple) else r
        p.update(fixed)
        if grams("stone", p) < max(60.0, grams("spoons", p) + 5):  # the grown-up picks a stone heavier than the spoons, the day before
            continue
        r = {}
        for kind in ("stone", "spoons"):
            g, w = one_try(kind, p, rng)
            r[kind] = g / w if w > 0 else 99.0
            o[kind].append(r[kind]); o[kind + "_w"].append(w); o[kind + "_g"].append(g)
        o["rise"].append(rise("stone", p, 0.05))
        o["order"].append(r["spoons"] > r["stone"])
        o["clear"].append(99 > r["spoons"] >= CLEAR_GAP * r["stone"])
        o["stone_band"].append(1.95 <= r["stone"] <= 3.05)
        o["spoon_band"].append(5.95 <= r["spoons"] <= 10.05)
        o["dry"].append(o["rise"][-1] < p["freeboard"])
    share = {k: sum(o[k]) / n for k in ("order", "clear", "stone_band", "spoon_band", "dry")}
    q = lambda v: [sorted(v)[int(f * (n - 1))] for f in (.05, .5, .95)]
    return {"share": share, **{k: q(v) for k, v in o.items() if k not in share}}


def two_stones(n=5000, seed=20261231):
    """9-12: a second stone of the same kind of rock (its number within 0.1 of the first one's), another size: how far apart are the numbers?"""
    rng, base, d = random.Random(seed), {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}, []
    while len(d) < n:
        p = dict(base)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        p["pot_g"] = rng.uniform(5, 15)
        p2 = dict(p, stone_ml=rng.uniform(*ASSUMPTIONS["stone_ml"]["range"]), stone_rho=p["stone_rho"] + rng.uniform(-0.1, 0.1))
        if min(grams("stone", p), grams("stone", p2)) < 60:
            continue
        a, b = one_try("stone", p, rng), one_try("stone", p2, rng)
        d.append(abs(a[0] / a[1] - b[0] / b[1]))
    d.sort()
    return {"middle": d[n // 2], "p95": d[int(.95 * n)], "within_half": sum(x <= 0.5 for x in d) / n}


def spout_test(n=5000, seed=20270101):
    """the grown-up's test the day before: 20 g of water poured into the full can; share of homes that catch 18 to 22 g"""
    rng, base, ok = random.Random(seed), {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}, 0
    for _ in range(n):
        p = dict(base)
        for k in ("level_mm", "early_ml", "splash_ml", "damp_g"):
            p[k] = rng.uniform(*ASSUMPTIONS[k]["range"])
        late = lambda: min(rng.expovariate(1 / max(p["early_ml"], 1e-6)), 4 * p["early_ml"])
        w = 20 + rng.uniform(-0.7, 0.7) - rng.uniform(0, 0.4) + late() - late() - p["splash_ml"] + (rng.gauss(0, p["level_mm"]) - rng.gauss(0, p["level_mm"])) * area(p) / 1000
        ok += 17.5 <= w + rng.uniform(-0.7, 0.7) <= 22.5
    return ok / n


def extra(ex, p0, seed):
    pc = lambda x: f"{100 * x:.1f} %"
    q = lambda v, d=1: " / ".join("no water" if d and x >= 99 else f"{x:.{d}f}" for x in v)
    h = homes()
    sd = {k: (h[k][2] - h[k][0]) / 3.29 for k in ("stone", "spoons")}
    r, verdict = ex.observable(ratio("spoons", p0) - ratio("stone", p0), math.hypot(*sd.values()))
    L = ["## Can the child tell them apart?", "",
         f"The two numbers differ by {ratio('spoons', p0) - ratio('stone', p0):.1f}; the spread between homes (1 sd, both numbers together) is {math.hypot(*sd.values()):.2f}: ratio {r:.1f}, **{verdict}**.", "",
         "## Simulated homes (5000 for each arrangement, every assumption varied at once)", "",
         f"Clear: the spoons' number is at least {CLEAR_GAP} times the stone's.", "",
         "| arrangement | spoons' number is larger | clear | stone 2 to 3 | spoons 6 to 10 | spoons' number, 5 % / middle / 95 % |", "|---|---|---|---|---|---|"]
    for w in WAYS:
        a = homes(w)
        s = a["share"]
        L.append(f"| {w} | {pc(s['order'])} | {pc(s['clear'])} | {pc(s['stone_band'])} | {pc(s['spoon_band'])} | {q(a['spoons'])} |")
    L += ["", "The card, 5 % / middle / 95 % of homes:", "", "| | weight, g | water, g | number |", "|---|---|---|---|"]
    L += [f"| {k} | {q(h[k + '_g'], 0)} | {q(h[k + '_w'], 0)} | {q(h[k])} |" for k in ("stone", "spoons")]
    f = homes(lower_s=1.0)
    t = two_stones()
    L += ["", f"Two stones of the same rock and different size: their numbers differ by {t['middle']:.2f} in the middle home and by less than {t['p95']:.2f} in 95 of 100; within half in {pc(t['within_half'])}."]
    L += ["", f"The grown-up's spout test (20 g of water poured into the full can): 18 to 22 g come out in {pc(spout_test())} of homes."]
    L += ["", f"The water climbs {q(h['rise'])} mm above the notch while the stone goes in; the rim is {p0['freeboard']} mm above it. It stays inside in {pc(h['share']['dry'])} of homes. "
          f"Dropped in within one second it stays inside in only {pc(f['share']['dry'])}: lower it slowly.",
          f"Half a millimetre of water is {area(p0) * 0.5 / 1000:.1f} ml in this can, {area({'bore_d': 80.0}) * 0.5 / 1000:.1f} ml in one 80 mm wide.", "",
          "Everything here is modelled, not bench-tested: how evenly the spout stops dripping is the first thing to try with a real can."]
    return L


if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
    import expect
    print("\n".join(extra(expect, {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}, 0)))
