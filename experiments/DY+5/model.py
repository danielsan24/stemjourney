"""DY+5 expected-result model: how much ice melts in two equal yoghurt pots, one bare and one under the printed coat.
Read by tools/expect.py and by cad/dy_plus_5.py, which asserts that INPUTS equal the CAD solid. Standard library only.

Water is frozen in the pot, so the ice touches the pot. Heat reaches it through the pot's side, its open top and its foot.
Bare pot: room air (convection), warmth radiated by the room, dampness of the room condensing on the cold pot.
Under the coat: the same heat must first pass into the coat, then cross the still air between coat and pot (conduction,
radiation, weak convection). Both pots stand on the same tray. First the ice warms from freezer cold to 0 C, then it melts.
The coat starts at room temperature and gives up its own warmth too. One step every 20 s. 1 ml of melted ice = 1 g.
"""
import math
import random

META = {
    "exp": "DY+5", "title": "The Ice Cube Race",
    "response": "water poured off after 30 minutes, read on a syringe", "unit": "ml",
    "booklet_says": "After 30 minutes the bare pot gives about 10 ml (5 to 18), the pot under the coat about 2 ml (0 to 5).",
}
INPUTS = {
    "coat_id": {"value": 102.0, "unit": "mm", "note": "inside width of the coat (CAD)"},
    "coat_h": {"value": 82.0, "unit": "mm", "note": "inside height of the coat (CAD)"},
    "coat_g": {"value": 63.7, "unit": "g", "note": "plastic in the coat (CAD volume x 1.24 g/cm3)"},
    "water": {"value": 60.0, "unit": "ml", "note": "frozen in each pot: three full 20 ml syringes"},
    "minutes": {"value": 30.0, "unit": "min", "note": "waiting time with the coat on one pot"},
}
A = "assumed, not measured"
ASSUMPTIONS = {
    "room": {"value": 21, "range": (17, 29), "unit": "C", "source": "a cool to a hot kitchen: " + A},
    "damp": {"value": 0.5, "range": (0.3, 0.7), "unit": "share", "source": "relative humidity: " + A},
    "freezer": {"value": -18, "range": (-22, -12), "unit": "C", "source": "home freezers: " + A},
    "pot_base": {"value": 56, "range": (44, 72), "unit": "mm", "source": "width of the pot's base: " + A},
    "taper": {"value": 5, "range": (2, 8), "unit": "mm per 20 mm", "source": "how the pot widens upwards: " + A},
    "draught": {"value": 1.0, "range": (0, 4), "unit": "W/m2K", "source": "extra from moving air: " + A},
    "table": {"value": 8, "range": (4, 15), "unit": "W/m2K", "source": "tray and table under the pots, plastic to metal: " + A},
    "foot": {"value": 1.5, "range": (0, 3), "unit": "mm", "source": "air under the pot's hollow foot: " + A},
    "leak": {"value": 0.006, "range": (0, 0.02), "unit": "W/K", "source": "air exchange by the two holes and the hem: " + A},
    "used": {"value": 0.7, "range": (0.45, 1.0), "unit": "share", "source": "share of the coat's outside that takes part: " + A},
    "stir": {"value": 1.3, "range": (1.0, 1.8), "unit": "factor", "source": "slow air movement in the gap: " + A},
    "conv": {"value": 1.0, "range": (0.8, 1.3), "unit": "factor", "source": "spread of the convection formula: " + A},
    "film": {"value": 200, "range": (100, 300), "unit": "W/m2K", "source": "melted water between pot and ice: " + A},
    "handling": {"value": 150, "range": (0, 400), "unit": "J", "source": "warmth of hands and carrying, each pot: " + A},
    "d_water": {"value": 0, "range": (-2, 2), "unit": "ml", "source": "coat pot minus bare pot when filling: " + A},
    "d_freezer": {"value": 0, "range": (-2, 2), "unit": "C", "source": "coat pot minus bare pot in the freezer: " + A},
    "loss_bare": {"value": 0.8, "range": (0.2, 1.5), "unit": "ml", "source": "water left in pot and jug: " + A},
    "loss_coat": {"value": 0.8, "range": (0.2, 1.5), "unit": "ml", "source": "water left in pot and jug: " + A},
}
NOISE = {"one pouring and reading": {"sd": 0.8, "unit": "ml", "what": "drops left behind, bubble in the syringe: " + A}}

FUSE, C_ICE, C_PLA, C_AIR, K_AIR, SIGMA = 334.0, 2.1, 1.3, 1200.0, 0.026, 5.67e-8     # J/g, J/gK, J/gK, J/m3K, W/mK, W/m2K4
E_PLASTIC = 0.92
FIN = 4.0            # mm of pot wall above the ice that also feeds it


def rad(t):
    return E_PLASTIC * 4 * SIGMA * (273 + t / 2) ** 3


def vapour(t, rh=1.0):
    return rh * 611.2 * math.exp(17.62 * t / (243.12 + t)) / (461.5 * (273.15 + t))


def damp_h(h, t, rh):
    """heat from dampness condensing on a surface near 0 C, as W/m2K"""
    return h / C_AIR * 2.5e6 * max(0.0, vapour(t, rh) - vapour(0)) / t


def areas(p, ml):
    d, h = p["pot_base"], 10.0
    for _ in range(60):
        top = d + p["taper"] * h / 20
        h = ml * 1000 / (math.pi / 12 * (d * d + top * top + d * top))
    return math.pi * d * d / 4e6, math.pi * (d + top) / 2 * (h + FIN) / 1e6, math.pi * top * top / 4e6, top


def ser(*h):
    return 1 / sum(1 / x for x in h)


def foot_h(p):
    return ser(K_AIR / (0.0005 + p["foot"] / 1000) + rad(p["room"]), p["table"], p["film"])


def melted(p, kind, minutes=None):
    """ml melted. kind: bare, coat, coat2 (a second skin, 4 mm of air between), towel (8 mm of dry cloth round and over the pot)"""
    minutes = minutes or p["minutes"]
    own = kind != "bare"
    ml, t = p["water"] + (p["d_water"] if own else 0), p["room"]
    base, side, top, wide = areas(p, ml)
    hc = 1.42 * (t / 0.03) ** 0.25 * p["conv"] + p["draught"]
    ht = 1.5 * p["conv"] + 0.4 * p["draught"]                                      # cold air lies still in an open pot
    side_h, top_h = hc + rad(t) + damp_h(hc, t, p["damp"]), ht + rad(t) + damp_h(ht, t, p["damp"])
    g_foot = base * foot_h(p)
    e = ml * C_ICE * (p["freezer"] + (p["d_freezer"] if own else 0)) + p["handling"]     # J, 0 = ice at 0 C
    if kind.startswith("coat"):
        gap = (p["coat_id"] - wide) / 2000
        gi = side * ser(K_AIR / gap * p["stir"] + rad(t), p["film"]) + top * (K_AIR / 0.03 * p["stir"] + rad(t))
        out = (math.pi * p["coat_id"] * p["coat_h"] + math.pi * p["coat_id"] ** 2 / 4) / 1e6 * p["used"]
        go = out * (1.42 * (5 / 0.08) ** 0.25 * p["conv"] + p["draught"] + rad(t))
        if kind == "coat2":
            go = ser(go, out * (K_AIR / 0.004 + rad(t)))
        go += p["leak"]
        heat = p["coat_g"] * C_PLA
    else:
        cloth = (1 / 0.16,) if kind == "towel" else ()
        gi, go, heat = side * ser(side_h, p["film"], *cloth) + top * ser(top_h, *cloth), None, None
    coat, dt = t, 20.0
    for _ in range(int(round(minutes * 60 / dt))):
        ice = min(0.0, e / (ml * C_ICE))
        if go is None:
            q = gi * (t - ice)
        else:
            q = gi * (coat - ice)
            coat += (go * (t - coat) - q) / heat * dt
        e += (q + g_foot * (t - ice)) * dt
    return max(0.0, min(ml, e / FUSE))


def read(p, kind, minutes=None):
    return max(0.0, melted(p, kind, minutes) - p["loss_bare" if kind == "bare" else "loss_coat"])


RESULTS = {
    "bare": ("bare pot: water read", lambda p: read(p, "bare"), "ml"),
    "coat": ("pot under the coat: water read", lambda p: read(p, "coat"), "ml"),
    "diff": ("bare - coat", lambda p: read(p, "bare") - read(p, "coat"), "ml"),
}


# ---------------------------------------------------------------- the prepared spec: one ice cube each in a pot and in a printed box
def cube(p, r, where, minutes):
    side = r.uniform(24, 28) / 1000
    m = (side * 1000) ** 3 * 0.917e-3 * r.uniform(0.85, 1.0)
    t = p["room"]
    faces, sole = 5 * side ** 2, side ** 2
    if where == "pot":                                                             # yoghurt pot with cling film
        g = 1 / (1 / (faces * (5 * p["conv"] + rad(t))) + 1 / (0.020 * (6 * p["conv"] + p["draught"] + rad(t)))) + sole * foot_h(p)
    else:                                                                          # 40 x 40 x 38 mm box, 2.6 mm air in the wall
        wall = K_AIR / 0.0026 + rad(t)
        g = 1 / (1 / (faces * (6 * p["conv"] + rad(t))) + 1 / (0.0065 * wall) + 1 / (0.0077 * (6 * p["conv"] + p["draught"] + rad(t)))) \
            + sole * ser(wall, p["table"])
    e = m * C_ICE * p["freezer"] + p["handling"] / 3
    for _ in range(int(minutes * 3)):
        e += g * (t - min(0.0, e / (m * C_ICE))) * 20
    return max(0.0, min(m, e / FUSE) - r.uniform(0.2, 1.5))


# ---------------------------------------------------------------- simulated homes
SEEN_ML, SEEN_RATIO = 3.0, 1.4       # "seen": bare pot at least 3 ml more and at least 1.4 times as much


def homes(p0, n, seed, minutes=30.0, plan="coat"):
    """every assumption drawn at once, plus a reading error on each pot; returns (share seen, bare list, other list, share order right)"""
    r = random.Random(seed)
    sd = list(NOISE.values())[0]["sd"]
    a_, b_, seen, order = [], [], 0, 0
    for _ in range(n):
        p = dict(p0)
        for k in sorted(ASSUMPTIONS):
            p[k] = r.uniform(*ASSUMPTIONS[k]["range"])
        if plan == "cubes":
            a, b = cube(p, r, "pot", minutes), cube(p, r, "box", minutes)
        else:
            a, b = read(p, "bare", minutes), read(p, plan, minutes)
        a, b = max(0.0, a + r.gauss(0, sd)), max(0.0, b + r.gauss(0, sd))
        a_.append(a); b_.append(b)
        seen += a - b >= SEEN_ML and a >= SEEN_RATIO * b
        order += a - b >= 1.0
    return seen / n, sorted(a_), sorted(b_), order / n


def band(v):
    return v[int(0.05 * (len(v) - 1))], v[len(v) // 2], v[int(0.95 * (len(v) - 1))]


def extra(ex, p0, seed):
    n = 4000
    L = ["## Simulated homes", "",
         f"Each row: {n} homes, every assumption drawn at once, a reading error on each pot. \"Seen\": the first pot gives at least "
         f"{SEEN_ML:.0f} ml more and at least {SEEN_RATIO} times as much water.", "",
         "| arrangement | wait | first, ml (5 % / middle / 95 %) | second, ml (5 % / middle / 95 %) | seen | at least 1 ml more |", "|---|---|---|---|---|---|"]
    for tag, plan, mins, w in (("prepared spec: one cube in a yoghurt pot / one cube in a 40 mm double-wall box", "cubes", 30, 0),
                               ("**this card: 60 ml frozen in each pot, bare / under the coat**", "coat", 30, 60),
                               ("this card, 20 minutes only", "coat", 20, 60), ("this card, 15 minutes more", "coat", 45, 60),
                               ("this card with 40 ml of water", "coat", 30, 40),
                               ("this card, a coat with two skins (much more plastic)", "coat2", 30, 60),
                               ("bare / wrapped and covered with a dry towel", "towel", 30, 60)):
        s, a, b, o = homes(dict(p0, water=float(w)), n, seed, mins, plan)
        f = lambda v: " / ".join(f"{x:.1f}" for x in band(v))
        L.append(f"| {tag} | {mins} min | {f(a)} | {f(b)} | {100 * s:.1f} % | {100 * o:.1f} % |")
    sd = list(NOISE.values())[0]["sd"] * math.sqrt(2)
    d = RESULTS["diff"][1](p0)
    r_, v = ex.observable(d, sd)
    L += ["", f"Nominal difference {d:.1f} ml against a reading error of {sd:.1f} ml on a difference: ratio {r_:.1f}, {v}. "
          "The effect is modelled, not bench-tested."]
    return L
