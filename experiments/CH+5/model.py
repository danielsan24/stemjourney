"""CH+5 expected-result model: how three salt waters dry in the wells, day by day, and what a child can then see (card).
Read by tools/expect.py and by cad/ch_plus_5.py, which asserts that INPUTS equal the CAD. Standard library only.

Drying: water leaves a well by diffusion through the still air above it (a disc in open air, plus the air inside the well's wall),
faster in a room where air moves. Salt in the water holds it back: a salt well stops drying when the room is damper than the brine.
Crystals start when the water left can no longer hold the salt (plus some delay). Size: the solid that has come out is shared among
the crystals that started. Shapes are taken from published classroom practice (cubes, needles), not computed.
homes() draws every assumption at once, for one arrangement (WAYS).
"""
import math
import random

META = {
    "exp": "CH+5", "title": "The Crystal Garden Tray",
    "response": "days until the first crystals can be seen in the salt well", "unit": "days",
    "booklet_says": "The first crystals show after one to a few days. Kitchen salt grows small cubes, Epsom salt long needles, baking "
                    "soda a white crust. In a damp room it takes longer.",
}
INPUTS = {   # from the CAD (asserted by cad/ch_plus_5.py)
    "well_d": {"value": 40.0, "unit": "mm", "note": "inside a well"},
    "well_depth": {"value": 10.0, "unit": "mm", "note": "floor of the well to its rim"},
    "fill_ml": {"value": 5.0, "unit": "ml", "note": "half a 10 ml syringe"},
    "water_ml": {"value": 10.0, "unit": "ml", "note": "one full 10 ml syringe in each pot"},
    "spoons_salt": {"value": 0.5, "unit": "small spoons", "note": "level"},
    "spoons_epsom": {"value": 1.5, "unit": "small spoons", "note": "level"},
    "spoons_soda": {"value": 0.25, "unit": "small spoons", "note": "level"},
}
A = "assumed, not measured"
SOL = "solubility table, https://en.wikipedia.org/wiki/Solubility_table (read only)"
ASSUMPTIONS = {
    "room_t": {"value": 21.0, "range": (17.0, 26.0), "unit": "°C", "source": f"day and night mean of the room; {A}"},
    "rh": {"value": 0.50, "range": (0.30, 0.72), "unit": "-", "source": f"relative humidity of the room, week mean; {A}"},
    "air": {"value": 1.6, "range": (1.0, 3.0), "unit": "x", "source": f"drying against perfectly still air; {A}"},
    "cool": {"value": 0.85, "range": (0.75, 0.95), "unit": "x", "source": f"slower because drying cools the water; {A}"},
    "spoon": {"value": 5.0, "range": (3.5, 6.0), "unit": "ml", "source": f"what a small kitchen spoon holds, level; {A}"},
    "level": {"value": 1.0, "range": (0.7, 1.35), "unit": "x", "source": f"a child's half and quarter spoons; drawn for each pot; {A}"},
    "pack_salt": {"value": 1.2, "range": (1.0, 1.3), "unit": "g/ml", "source": f"loose salt, coarse to fine; {A}"},
    "pack_epsom": {"value": 0.95, "range": (0.8, 1.1), "unit": "g/ml", "source": f"loose Epsom salt; {A}"},
    "pack_soda": {"value": 1.0, "range": (0.85, 1.15), "unit": "g/ml", "source": f"loose baking soda; {A}"},
    "fill": {"value": 1.0, "range": (0.88, 1.12), "unit": "x", "source": f"a child's 5 ml in the syringe; {A}"},
    "late_salt": {"value": 1.05, "range": (1.0, 1.12), "unit": "x", "source": f"over-full before crystals start; {A}"},
    "late_epsom": {"value": 1.25, "range": (1.0, 1.7), "unit": "x", "source": f"the same for Epsom salt, which is known to hang back; {A}"},
    "late_soda": {"value": 1.10, "range": (1.0, 1.3), "unit": "x", "source": f"the same for baking soda; {A}"},
    "seeds_salt": {"value": 15.0, "range": (2.0, 120.0), "unit": "per cm2", "source": f"salt crystals that start (drawn on a log scale); {A}"},
    "seeds_epsom": {"value": 1.0, "range": (0.1, 12.0), "unit": "per cm2", "source": f"Epsom needles that start (log scale); {A}"},
    "slim": {"value": 12.0, "range": (5.0, 25.0), "unit": "x", "source": f"length of an Epsom needle against its thickness; {A}"},
}
NOISE = {"one look a day": {"sd": 0.29, "unit": "days", "what": "crystals start between two daily looks (even spread over one day)"}}

# salt: g of dry salt per 100 g of water at 10, 20, 30 °C ("sol", SOL; Epsom salt counted without its own water); aw: dampness of the air
# over the full solution (textbook values, rounded); dens: g/ml of the crystal; own: g of water built into 1 g of crystal
SALT = {
    "salt": {"sol": (35.7, 35.9, 36.1), "aw": 0.75, "dens": 2.16, "own": 0.0},
    "epsom": {"sol": (30.4, 35.1, 39.7), "aw": 0.90, "dens": 1.68, "own": 7 * 18.015 / 246.47},
    "soda": {"sol": (8.1, 9.6, 11.1), "aw": 0.965, "dens": 2.2, "own": 0.0},
}
SEE_CUBE = 0.6        # mm: smallest cube whose shape a child sees in an enlarged phone photo; assumed, not measured
SEE_NEEDLE = 4.0      # mm: shortest needle called long; assumed, not measured
SEE_FRACTION = 0.08   # share of a well's salt that must be out before anybody notices; assumed, not measured
WEEK = 7

WAYS = {
    "the card: 40 mm wells, 5 ml, plain salt": {},
    "the prepared wells: 30 mm, 15 mm deep, half full": {"well_d": 30.0, "well_depth": 15.0},
    "the prepared cover: cling film with 3 pinholes": {"holes": 3},
    "table salt with an anti-caking agent (E535, E536, E538)": {"branchy": 0.7},
    "a damp room, 65 to 80 % humidity": {"rh": (0.65, 0.80)},
    "wells filled to the brim": {"fill": (2.2, 2.5)},
}


def vapour(t):
    """g of water in 1 m3 of full (100 %) air, Magnus formula"""
    return 1000 * 611.2 * math.exp(17.62 * t / (243.12 + t)) / (461.5 * (t + 273.15))


def solub(k, t):
    a, b, c = SALT[k]["sol"]
    return (a + (b - a) * (t - 10) / 10 if t < 20 else b + (c - b) * (t - 20) / 10) / 100


def rate(p, aw, depth):
    """g of water lost in a day; aw: dampness right at the water, depth: mm of water"""
    r, D = p["well_d"] / 2000, 2.5e-5
    path = max(0.0, p["well_depth"] - depth) / 1000 + math.pi * r / 4 / p["air"]      # still air inside the wall, then the room
    g = D * math.pi * r * r / path
    if p.get("holes"):
        a = 0.0005                                                                     # pinhole radius 0.5 mm, film 0.01 mm
        g = 1 / (1 / g + 1 / (p["holes"] * D * math.pi * a * a / (1e-5 + math.pi * a / 2)))
    return 86400 * g * p["cool"] * vapour(p["room_t"]) * max(0.0, aw - p["rh"])


def grams(p, k):
    return p["spoons_" + k] * p["spoon"] * p.get("level_" + k, p["level"]) * p["pack_" + k]


def dry(p, k, days=30, dt=0.02):
    """one well: day of the first visible crystals, day it is dry, g of crystal at the end of WEEK"""
    s = SALT[k]
    g, water = grams(p, k), p["water_ml"]
    pure = g * (1 - s["own"])                                                          # without built-in water
    water += g * s["own"]
    top = solub(k, p["room_t"]) * p["late_" + k]
    pure = min(pure, solub(k, max(p["room_t"], 30.0)) * water)                         # what does not dissolve stays in the pot
    vol = water + pure * 0.35                                                          # ml of clear solution, about
    part = min(1.0, p["fill_ml"] * p["fill"] / vol)
    pure, w = pure * part, water * part
    area = math.pi * (p["well_d"] / 20) ** 2
    sat = solub(k, p["room_t"])
    held = s["own"] / (1 - s["own"])                                                   # g of water bound by 1 g of pure salt
    seen = dryday = None
    started, t, week = False, 0.0, 0.0
    while t < days:
        c = pure / max(w, 1e-9)
        started = started or c >= top
        out = 0.0
        if started:                                                                    # x g of pure salt out: (pure - x) = sat (w - held x)
            out = min(pure, max(0.0, (pure - sat * w) / (1 - sat * held)))
        free = w - held * out
        if seen is None and out > SEE_FRACTION * pure:
            seen = t
        if t <= WEEK:
            week = out / (1 - s["own"])
        if free < 0.03 * p["fill_ml"]:
            dryday = t
            break
        full = min(1.0, (pure - out) / free / sat)
        w -= rate(p, 1 - (1 - s["aw"]) * full, 10 * free / area) * dt
        t += dt
    if dryday is not None and dryday <= WEEK:
        week = pure / (1 - s["own"])
    return {"seen": seen, "dry": dryday, "crystal_g": week, "area": area}


def cube(p, r):
    return 10 * (r["crystal_g"] / SALT["salt"]["dens"] / (p["seeds_salt"] * r["area"])) ** (1 / 3)


def needle(p, r):
    v = r["crystal_g"] / SALT["epsom"]["dens"] / (p["seeds_epsom"] * r["area"])
    return min(p["well_d"], 10 * (v * p["slim"] ** 2) ** (1 / 3))


def crust(p, r):
    return 10 * r["crystal_g"] / SALT["soda"]["dens"] / r["area"]


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def _day(k, what):
    return lambda p: (lambda x: 30.0 if x is None else x)(dry(p, k)[what])


RESULTS = {
    "seen_salt": ("first salt crystals", _day("salt", "seen"), "days"),
    "seen_epsom": ("first Epsom crystals", _day("epsom", "seen"), "days"),
    "seen_soda": ("first baking soda crystals", _day("soda", "seen"), "days"),
    "dry_salt": ("salt well dry", _day("salt", "dry"), "days"),
    "dry_epsom": ("Epsom well dry", _day("epsom", "dry"), "days"),
    "dry_soda": ("baking soda well dry", _day("soda", "dry"), "days"),
    "cube": ("edge of a typical salt cube", lambda p: cube(p, dry(p, "salt")), "mm"),
    "needle": ("length of a typical Epsom needle", lambda p: needle(p, dry(p, "epsom")), "mm"),
    "crust": ("thickness of the baking soda crust, if even and solid", lambda p: crust(p, dry(p, "soda")), "mm"),
}
KINDS = ("salt", "epsom", "soda")


def homes(way=None, n=3000, seed=20261229, **fixed):
    rng, p0, over = random.Random(seed), base(), dict(WAYS[way] if way else {})
    o = {k: [] for k in ("cube", "needle", "crust", "all_seen", "shapes", "salt_ok", "epsom_ok", "soda_ok", "last_seen", "undissolved")}
    for k in KINDS:
        o["seen_" + k], o["dry_" + k] = [], []
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            lo, hi = v["range"]
            p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi))) if k.startswith("seeds") else rng.uniform(lo, hi)
        for k in KINDS:
            p["level_" + k] = rng.uniform(*ASSUMPTIONS["level"]["range"])
        plain = rng.random() >= over.get("branchy", 0.0)
        for k, r in over.items():
            p[k] = rng.uniform(*r) if isinstance(r, tuple) else r
        p.update(fixed)
        r = {k: dry(p, k) for k in KINDS}
        for k in KINDS:
            o["seen_" + k].append(99 if r[k]["seen"] is None else r[k]["seen"])
            o["dry_" + k].append(99 if r[k]["dry"] is None else r[k]["dry"])
        c, nd, cr = cube(p, r["salt"]), needle(p, r["epsom"]), crust(p, r["soda"])
        in_week = {k: o["seen_" + k][-1] <= WEEK - 1 for k in KINDS}
        ok = (in_week["salt"] and plain and c >= SEE_CUBE, in_week["epsom"] and nd >= SEE_NEEDLE, in_week["soda"] and cr >= 0.03)
        o["cube"].append(c); o["needle"].append(nd); o["crust"].append(cr)
        for name, x in zip(("salt_ok", "epsom_ok", "soda_ok"), ok):
            o[name].append(x)
        o["all_seen"].append(all(in_week.values()))
        o["shapes"].append(all(ok))
        o["last_seen"].append(max(o["seen_" + k][-1] for k in KINDS))
        o["undissolved"].append(grams(p, "soda") > solub("soda", 30) * p["water_ml"])
    share = {k: sum(o[k]) / n for k in ("all_seen", "shapes", "salt_ok", "epsom_ok", "soda_ok", "undissolved")}
    q = lambda v: [sorted(v)[int(f * (n - 1))] for f in (.05, .5, .95)]
    return {"share": share, **{k: q(v) for k, v in o.items() if k not in share}}


def extra(ex, p0, seed):
    pc = lambda x: f"{100 * x:.0f} %"
    q = lambda v: " / ".join("over 30" if x > 30 else f"{x:.1f}" for x in v)
    L = ["## Simulated homes (3000 for each arrangement, every assumption varied at once)", "",
         "Right shape in time: crystals in all three wells by day 6; a typical salt cube of 0.6 mm or more; a typical Epsom needle of 4 mm or more; "
         "a baking soda crust of 0.03 mm or more.", "",
         "| arrangement | crystals in all wells by day 6 | right shape in time | salt | Epsom salt | baking soda |", "|---|---|---|---|---|---|"]
    for w in WAYS:
        s = homes(w)["share"]
        L.append(f"| {w} | {pc(s['all_seen'])} | {pc(s['shapes'])} | {pc(s['salt_ok'])} | {pc(s['epsom_ok'])} | {pc(s['soda_ok'])} |")
    h = homes()
    L += ["", "The card, 5 % / middle / 95 % of homes:", "", "| | first crystals, days | dry, days |", "|---|---|---|"]
    L += [f"| {k} | {q(h['seen_' + k])} | {q(h['dry_' + k])} |" for k in KINDS]
    L += ["", f"Salt cube {q(h['cube'])} mm; Epsom needle {q(h['needle'])} mm; baking soda crust {q(h['crust'])} mm.",
          f"Some baking soda stays undissolved in the pot in {pc(h['share']['undissolved'])} of homes: the clear water above it is used.", "",
          "The drying is worked out; the number and shape of the crystals are assumed. Nothing here is bench-tested: a week with the real tray decides."]
    return L


if __name__ == "__main__":
    b = base()
    for k, (t, f, u) in RESULTS.items():
        print(f"{t}: {f(b):.2f} {u}")
    print("\n".join(extra(None, b, 0)))
