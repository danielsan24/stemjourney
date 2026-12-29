"""CH+2 expected-result model: does the tower sort beans, lentils, chia and salt in one go, and only one way round? (card)
Read by tools/expect.py and by cad/ch_plus_2.py, which asserts that INPUTS equal the CAD. Standard library only.

Each thing lies on a sieve and the tower slides left and right. Every time a bit slides one bar and one hole further it gets one try at a
hole. A bit wider than the hole never gets through. A narrower bit gets through with the chance
    (hole - length) / pitch x (hole - thickness) / pitch,
the share of places where a flat bit lies or tips clear of all four bars. Only the lowest layer of a heap can try. The bits of one thing
are not all the same size (cv), so a few small ones can stray one sieve too far. tower() runs this stroke by stroke through three sieves.
homes() draws every assumption at once and gives the share of homes in which the child sees what the card says.
"""
import math
import random

META = {
    "exp": "CH+2", "title": "The Sieve Tower",
    "response": "share of the mix that ends on its own level (beans on 6, lentils on 3, chia on 1, salt in the base)", "unit": "%",
    "booklet_says": "With 1 on top (tower A) beans, lentils and chia stay together on the top sieve and only the salt falls through. With 6 on "
                    "top (tower B) each of the four levels holds one thing.",
}
INPUTS = {   # from the CAD (asserted by cad/ch_plus_2.py)
    "hole_6": {"value": 6.0, "unit": "mm", "note": "width of the square holes, sieve 6"},
    "hole_3": {"value": 3.0, "unit": "mm", "note": "width of the square holes, sieve 3"},
    "hole_1": {"value": 1.0, "unit": "mm", "note": "width of the square holes, sieve 1"},
    "bar_6": {"value": 1.7, "unit": "mm", "note": "width of the bars of sieve 6"},
    "bar_3": {"value": 1.6, "unit": "mm", "note": "width of the bars of sieve 3"},
    "bar_1": {"value": 1.2, "unit": "mm", "note": "width of the bars of sieve 1"},
    "floor_cm2": {"value": 30.7, "unit": "cm2", "note": "floor of a sieve"},
    "base_cm2": {"value": 33.6, "unit": "cm2", "note": "floor of the base"},
}
A = "; assumed, not measured"
ASSUMPTIONS = {
    "bean_w": {"value": 8.0, "range": (6.8, 10.0), "unit": "mm", "source": "width (not length) of a large dried bean or chickpea" + A},
    "lentil_d": {"value": 4.4, "range": (3.8, 5.2), "unit": "mm", "source": "width of a red split lentil" + A},
    "lentil_t": {"value": 1.4, "range": (1.2, 1.6), "unit": "mm", "source": "its thickness: a split lentil is half a lentil" + A},
    "chia_l": {"value": 2.1, "range": (1.9, 2.3), "unit": "mm", "source": "length of a chia seed" + A},
    "chia_w": {"value": 1.30, "range": (1.15, 1.45), "unit": "mm", "source": "its width" + A},
    "chia_t": {"value": 0.82, "range": (0.70, 0.95), "unit": "mm", "source": "its thickness" + A},
    "salt_d": {"value": 0.38, "range": (0.25, 0.55), "unit": "mm", "source": "width of a grain of fine table salt" + A},
    "cv": {"value": 0.07, "range": (0.04, 0.10), "unit": "-", "source": "how much bits of one thing differ in width (standard deviation / mean)" + A},
    "hole_err": {"value": -0.10, "range": (-0.25, 0.05), "unit": "mm", "source": "printed hole against the plan: holes come out a little small" + A},
    "strokes": {"value": 95.0, "range": (70.0, 120.0), "unit": "-", "source": "single slides; the card asks for 50 times left and right = 100, a child does 35 to 60" + A},
    "slip": {"value": 14.0, "range": (6.0, 25.0), "unit": "mm", "source": "how far the bits slide over the sieve in one stroke" + A},
    "blocked": {"value": 0.12, "range": (0.0, 0.35), "unit": "-", "source": "share of holes with something stuck in them" + A},
    "buried": {"value": 0.7, "range": (0.4, 1.0), "unit": "-", "source": "how much of the lowest layer is the thing that can fall (the rest is in its way)" + A},
    "cap_ml": {"value": 5.5, "range": (4.0, 7.0), "unit": "ml", "source": "what the screw cap of a plastic drink bottle holds, level" + A},
    "fill": {"value": 1.0, "range": (0.85, 1.15), "unit": "-", "source": "how full a 'level' cap really is" + A},
}
NOISE = {"how much of a level looks like one thing, judged by eye": {"sd": 8.0, "unit": "%", "what": "assumed, not measured"}}

BEANS = 15                # counted, so no measure is needed
CAPS = {"lentils": 1, "chia": 1, "salt": 1}         # level caps of a plastic drink bottle
PACKED = 0.6              # share of a heap of beans that is bean (assumed)
BULK = {"beans": 0.80, "lentils": 0.85, "chia": 0.70, "salt": 1.25}     # g/ml, for weight only: assumed, not measured
WATER_ML = 30.0           # 9-12: a 10 ml syringe filled three times
SALT_CAPS = 0.5           # 9-12: half a cap of salt in it
BEAN_THICK_MAX = 9.0      # mm, the thickest bean or chickpea lying flat (assumed)
THINGS = ("beans", "lentils", "chia", "salt")
TOWER_A = ("hole_1", "hole_3", "hole_6")            # from the top down
TOWER_B = ("hole_6", "hole_3", "hole_1")
OWN = {"beans": "hole_6", "lentils": "hole_3", "chia": "hole_1", "salt": "base"}

# ways of doing it, tower B: what changes
WAYS = {
    "15 beans, 1 level bottle cap of each other thing, 50 times left and right (the card)": {},
    "the same, and 50 times more if it is not sorted yet (the card's help row)": {"again": True},
    "the same, but 5 times left and right": {"strokes": (8.0, 14.0)},
    "3 tablespoons of beans and of lentils, 3 teaspoons of chia and of salt (the prepared plan)": {"mix": {"beans": 45.0, "lentils": 45.0, "chia": 15.0, "salt": 15.0}},
    "a big cap (8 to 10 ml, from a milk bottle) instead of a drink bottle cap": {"cap_ml": (8.0, 10.0)},
    "poppy seeds instead of chia": {"chia_l": (1.0, 1.3), "chia_w": (0.8, 1.05), "chia_t": (0.6, 0.85)},
    "small white beans, 5 to 6.5 mm wide": {"bean_w": (5.0, 6.5)},
}


def mix_ml(p):
    """ml of each thing as it lies in a heap"""
    l, w, t = sizes(p)["beans"]
    return {"beans": BEANS * math.pi / 6 * l * w * t / 1000 / PACKED, **{k: n * p["cap_ml"] * p["fill"] for k, n in CAPS.items()}}


def biggest_mix_ml():
    """the widest beans and the biggest, fullest caps; the things are taken as four separate layers, so the real heap is lower"""
    return mix_ml({**base(), **{k: ASSUMPTIONS[k]["range"][1] for k in ("bean_w", "cap_ml", "fill")}})


def mix_grams():
    m = biggest_mix_ml()
    return sum(m[k] * BULK[k] for k in m)


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def sizes(p):
    """(length, width, thickness) in mm"""
    return {"beans": (1.5 * p["bean_w"], p["bean_w"], 0.75 * p["bean_w"]), "lentils": (p["lentil_d"], p["lentil_d"], p["lentil_t"]),
            "chia": (p["chia_l"], p["chia_w"], p["chia_t"]), "salt": (p["salt_d"],) * 3}


def fits(size, hole, cv):
    """share of the bits that can get through at all, end first: narrower than the hole, or slim enough to go through corner to corner"""
    _, w, t = size
    need = min(w, max(t, (w + t) / math.sqrt(2)))
    return phi((hole - need) / (cv * need))


def chance(size, hole, pitch):
    """chance per try of a bit that can get through"""
    l, w, t = size
    a = l if l < hole else w                                   # longer than the hole: it must point down first, which is rare
    c = max(0.05 * hole, hole - a) / pitch * max(0.05 * hole, hole - t) / pitch
    return c * (1.0 if l < hole else 0.3)


def tower(p, order, mix=None):
    """ml of each thing on each level after the shaking: {level: {thing: ml}}"""
    mix = {k: v * p["fill"] for k, v in mix.items()} if mix else mix_ml(p)
    sz, lev = sizes(p), list(order) + ["base"]
    out = {k: {} for k in lev}
    n = int(round(p["strokes"]))
    for thing in THINGS:
        layer = p["floor_cm2"] / 10 * max(sz[thing][2], 0.3)   # ml in one layer of this thing on a sieve floor
        rate, can = [], []
        for h in order:
            hole = p[h] + p["hole_err"]
            pitch = p[h] + p[h.replace("hole", "bar")]
            tries = p["slip"] / pitch
            c = chance(sz[thing], hole, pitch)
            rate.append((1 - (1 - c) ** tries) * (1 - p["blocked"]) * p["buried"])
            can.append(fits(sz[thing], hole, p["cv"]))
        # bits that can pass the first k sieves and not the next
        classes, left = [], 1.0
        for k, c in enumerate(can):
            reach = min(can[:k + 1])
            classes.append((k, max(0.0, left - reach)))
            left = min(left, reach)
        classes.append((len(order), left))
        got = [0.0] * len(lev)
        for stop, share in classes:
            if share <= 0:
                continue
            m = [mix[thing] * share] + [0.0] * len(order)
            for _ in range(n):
                for k in reversed(range(stop)):
                    d = rate[k] * min(m[k], layer)
                    m[k] -= d
                    m[k + 1] += d
            got = [a + b for a, b in zip(got, m)]
        for k, name in enumerate(lev):
            out[name][thing] = got[k]
    return out


def right(p, order, mix=None):
    """% of the mix (each of the four things counted equally) that ends on its own level"""
    t = tower(p, order, mix)
    tot = {k: sum(t[l][k] for l in t) for k in THINGS}
    return 25 * sum(t[OWN[k]][k] / tot[k] for k in THINGS)


def looks_sorted(t):
    """what the child must see in tower B: at least 80 % of each thing on its own level, and at least 85 % of every level is one thing"""
    for k in THINGS:
        lv = OWN[k]
        if t[lv][k] < 0.80 * sum(t[x][k] for x in t) or t[lv][k] < 0.85 * sum(t[lv].values()):
            return False
    return True


def looks_unsorted(t):
    """what the child must see in tower A: three things together on the top sieve, hardly anything on the two below, salt in the base"""
    top = t["hole_1"]
    stuck = all(top[k] > 0.85 * sum(t[x][k] for x in t) for k in ("beans", "lentils", "chia"))
    empty = sum(t["hole_3"].values()) + sum(t["hole_6"].values()) < 0.7        # ml: a few strays
    return stuck and empty and t["base"]["salt"] > 0.5 * sum(t[x]["salt"] for x in t)


RESULTS = {
    "b": ("tower B (6 on top): share of the mix on its own level", lambda p: right(p, TOWER_B), "%"),
    "a": ("tower A (1 on top): share of the mix on its own level", lambda p: right(p, TOWER_A), "%"),
    "salt": ("tower B: share of the salt in the base", lambda p: 100 * (lambda t: t["base"]["salt"] / sum(t[x]["salt"] for x in t))(tower(p, TOWER_B)), "%"),
    "chia": ("tower B: share of the chia on sieve 1", lambda p: 100 * (lambda t: t["hole_1"]["chia"] / sum(t[x]["chia"] for x in t))(tower(p, TOWER_B)), "%"),
}


def homes(way=None, n=3000, seed=20261229):
    rng, over = random.Random(seed), dict(WAYS[way]) if way else {}
    mix, again = over.pop("mix", None), over.pop("again", False)
    r = {"b": 0, "a": 0, "both": 0, "s": [], "salt": [], "chia": [], "bean_stray": 0}
    for _ in range(n):
        p = base()
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*over.get(k, v["range"]))
        tb, ta = tower(p, TOWER_B, mix), tower(p, TOWER_A, mix)
        if again and not (looks_sorted(tb) and looks_unsorted(ta)):
            p["strokes"] += rng.uniform(*ASSUMPTIONS["strokes"]["range"])
            tb, ta = tower(p, TOWER_B, mix), tower(p, TOWER_A, mix)
        b, a = looks_sorted(tb), looks_unsorted(ta)
        r["b"] += b; r["a"] += a; r["both"] += a and b
        tot = {k: sum(tb[l][k] for l in tb) for k in THINGS}
        r["s"].append(25 * sum(tb[OWN[k]][k] / tot[k] for k in THINGS))
        r["salt"].append(100 * tb["base"]["salt"] / tot["salt"]); r["chia"].append(100 * tb["hole_1"]["chia"] / tot["chia"])
    q = lambda xs, f: sorted(xs)[int(f * (len(xs) - 1))]
    return {"b": r["b"] / n, "a": r["a"] / n, "both": r["both"] / n,
            **{f"{k}_{t}": q(r[k], f) for k in ("s", "salt", "chia") for t, f in (("p05", .05), ("p50", .5), ("p95", .95))}}


def salt_g():
    """9-12: grams of salt in half a cap (least, middle, most); 30 ml of water can take about 10 g (assumed: 35 g in 100 ml)"""
    c, f = ASSUMPTIONS["cap_ml"], ASSUMPTIONS["fill"]
    return [round(SALT_CAPS * BULK["salt"] * a * b, 1) for a, b in ((c["range"][0], f["range"][0]), (c["value"], f["value"]), (c["range"][1], f["range"][1]))]


def drop(n=20000, seed=11):
    """9-12: a drop of salt water dries on the lid. Hours until dry (p05, p50, p95) and mg of salt left in one drop"""
    rng, xs = random.Random(seed), []
    for _ in range(n):
        ml, wide, still_air = rng.uniform(0.03, 0.08), rng.uniform(6.0, 10.0), rng.uniform(0.05, 0.25)    # ml, mm, mm of water per hour: assumed
        xs.append(ml * 1000 / (math.pi * wide ** 2 / 4) / still_air)
    xs.sort()
    return [xs[int(f * n)] for f in (.05, .5, .95)], [round(1000 * g / WATER_ML * v, 1) for g, v in zip(salt_g()[::2], (0.03, 0.08))]


_H = {}


def cached(way=None):
    if way not in _H:
        _H[way] = homes(way)
    return _H[way]


def oracle():
    p0 = base()
    b, a, h = tower(p0, TOWER_B), tower(p0, TOWER_A), cached()
    hrs, mg = drop()
    pct = lambda t: {l: {k: round(100 * t[l][k] / sum(t[x][k] for x in t)) for k in THINGS} for l in t}
    more = cached("the same, and 50 times more if it is not sorted yet (the card's help row)")
    return {"levels_with_a_pile_tower_A": 2, "levels_with_a_pile_tower_B": 4,
            "things_on_top_sieve_tower_A": 3, "tower_A_pct_of_each_thing": pct(a), "tower_B_pct_of_each_thing": pct(b),
            "homes_tower_B_sorted_pct": round(100 * h["b"], 1), "homes_tower_A_not_sorted_pct": round(100 * h["a"], 1),
            "homes_both_pct": round(100 * h["both"], 1), "homes_both_after_50_more_pct": round(100 * more["both"], 1),
            "salt_in_base_pct_9_of_10_homes": [math.floor(h["salt_p05"]), math.ceil(h["salt_p95"])],
            "beans": BEANS, "level_caps_of_each_other_thing": 1, "mix_ml": {k: round(v, 1) for k, v in mix_ml(p0).items()},
            "biggest_mix_ml": round(sum(biggest_mix_ml().values()), 1), "slides_left_and_right": 50,
            "salt_water": {"water_ml": WATER_ML, "syringe_fills_of_10_ml": 3, "salt_caps": SALT_CAPS, "salt_g_least_middle_most": salt_g()}, "drop_dry_h_p05_p50_p95": [round(x) for x in hrs], "salt_in_one_drop_mg": mg}


def extra(ex, p0, seed):
    sd = list(NOISE.values())[0]["sd"]
    d = right(p0, TOWER_B) - right(p0, TOWER_A)
    r, v = ex.observable(d, sd)
    L = ["## What the child can see", "", f"Tower B against tower A: {d:.0f} points more of the mix on its own level, {r:.1f} times the eye's error: **{v}**. "
         "The child does not measure this; it counts the levels that hold a pile: 2 in tower A (three things together on top, salt in the base), 4 in tower B.", "",
         "## Simulated homes (3000 each, every assumption varied at once)", "",
         "Tower B counts as sorted when at least 80 % of each thing is on its own level and at least 85 % of every level is one thing. Tower A counts as "
         "not sorted when beans, lentils and chia lie together on top, sieves 3 and 6 are as good as empty, and more than half the salt is in the base.", "",
         "| way | tower B sorted | tower A not sorted | both | salt in the base, tower B (9 of 10 homes) |", "|---|---|---|---|---|"]
    for w in WAYS:
        h = cached(w)
        L.append(f"| {w} | {100 * h['b']:.1f} % | {100 * h['a']:.1f} % | {100 * h['both']:.1f} % | {h['salt_p05']:.0f} to {h['salt_p95']:.0f} % |")
    hrs, mg = drop()
    L += ["", "## 9–12: salt water", "", "Salt dissolved in water is far smaller than the holes in paper towel, so all of it goes through with the water. One drop holds "
          f"{mg[0]:.0f} to {mg[1]:.0f} mg of salt and dries in {hrs[0]:.0f} to {hrs[2]:.0f} hours (9 of 10 homes, middle {hrs[1]:.0f}): look the next day, and once more a day later if a drop is still wet.",
          "", "The effect is modelled, not bench-tested."]
    return L
