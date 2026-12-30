"""DY+4 expected-result model: which way must the card blades sit so that fanned air winds up the string and lifts the passenger?
Read by tools/expect.py. Sizes come from experiments/DY+4/cad/dy_plus_4.py (its main() compares them with this file).

Physics: each blade is cut into strips. A strip meets the wind and its own turning speed, and the air pushes it square to its face
(normal-force curve of a flat plate, scaled for a short blade). The part of that push that points round the circle turns the wheel;
it must beat the weight on the drum and the rubbing of the hub on the skewer. Then the wheel speeds up and the string winds.
Response: seconds of fanning until the tape flag on the string reaches the drum (a lift of LIFT_M).
The wind made by a hand-held card is assumed, not measured. Nothing here was built or measured.
"""
import numpy as np

G, RHO = 9.81, 1.2
LIFT_M = 0.40           # drum to tape flag (contract)
GIVE_UP_S = 60.0        # one try is one minute of fanning at most
FLAT, SLANTED, EDGE = 90.0, 45.0, 0.0     # degrees between the blade and the wind

META = {"exp": "DY+4", "title": "The Windmill Lifter (card blades flat, slanted or edge-on to a fanned wind)",
        "response": "time to lift the passenger 40 cm with slanted blades", "unit": "s",
        "booklet_says": "slanted blades lift the passenger to the flag; flat and edge-on blades do not"}
INPUTS = {
    "blade_deg": {"value": SLANTED, "unit": "°", "note": "the one thing that changes: flat 90, slanted 45, edge-on 0, measured from the wind"},
    "n_blades": {"value": 4, "unit": "blades", "note": "9–12: 2 or 4"},
    "r_in_m": {"value": 0.028, "unit": "m", "note": "hub radius: the blade starts here (CAD)"},
    "r_out_m": {"value": 0.138, "unit": "m", "note": "hub radius + 110 mm of blade (CAD)"},
    "chord_m": {"value": 0.056, "unit": "m", "note": "blade width (CAD: BLADE_W)"},
    "drum_mm": {"value": 4.0, "unit": "mm", "note": "drum radius (CAD)"},
    "bore_mm": {"value": 2.2, "unit": "mm", "note": "radius of the hub's hole, where it rubs on the skewer (CAD)"},
    "hub_g": {"value": 20.9, "unit": "g", "note": "printed wheel hub with drum (the wheel, solid: 16.9 cm³ of PLA)"},
}
ASSUMPTIONS = {
    "wind": {"value": 1.2, "range": (0.8, 1.8), "unit": "m/s", "source": "wind at the wheel from an A4 card fanned at 50 cm, averaged over the strokes: assumed, not measured"},
    "cover": {"value": 0.8, "range": (0.6, 1.0), "unit": "–", "source": "share of the blades' area the fanned air really reaches, and air that goes round the wheel: assumed"},
    "cn": {"value": 0.6, "range": (0.45, 0.75), "unit": "–", "source": "push on a short blade against an endless flat plate (1/(0.222 + 0.283/sin a), a general-knowledge formula; no source was consulted): assumed"},
    "mu": {"value": 0.30, "range": (0.2, 0.45), "unit": "–", "source": "wooden skewer in a printed hole: assumed, not measured"},
    "card_gsm": {"value": 330.0, "range": (230.0, 480.0), "unit": "g/m²", "source": "postcard to cereal box: assumed"},
    "passenger_g": {"value": 2.2, "range": (1.5, 3.2), "unit": "g", "source": "card 80 x 60 mm (1.1 to 2.3 g by card_gsm), 60 cm of string and tape: estimated"},
    "string_mm": {"value": 0.8, "range": (0.3, 1.5), "unit": "mm", "source": "string thickness; it makes the drum fatter: assumed"},
}
NOISE = {
    "slot": {"sd": 2.0, "unit": "°", "what": "one blade off its angle in the slot (card play, bent card): assumed"},
    "aim": {"sd": 1.5, "unit": "°", "what": "all four blades off the same way (a bend from the packet, a skewed wind): assumed"},
    "try": {"sd": 0.12, "unit": "× the wind", "what": "one try of fanning against the next: assumed"},
    "watch": {"sd": 0.5, "unit": "s", "what": "starting and stopping the timer: assumed"},
}


def cn_plate(sin_a, scale):
    s = np.maximum(np.abs(sin_a), 1e-3)
    return scale / (0.222 + 0.283 / s)


def torque(v, om, off, p, blade=None, n=8):
    """turning push of the air, N m. off: (blades, homes) error of each blade in degrees"""
    r0, r1 = p["r_in_m"], p["r_out_m"]
    dr = (r1 - r0) / n
    nb = int(p["n_blades"])
    b = np.radians((p["blade_deg"] if blade is None else blade) + off[:nb])[:, None, :]     # blades, strips, homes
    r = (r0 + (np.arange(n) + 0.5) * dr)[None, :, None]
    u = om * r
    w2 = v * v + u * u
    sb, cb = np.sin(b), np.cos(b)
    wn = v * sb - u * cb
    f = 0.5 * RHO * p["chord_m"] * dr * cn_plate(wn / np.sqrt(w2 + 1e-9), p["cn"]) * w2 * np.sign(wn) * cb * r
    return f.sum(axis=(0, 1)) * p["cover"]


def loads(p):
    nb = int(p["n_blades"])
    blade_kg = p["card_gsm"] / 1000 * (p["chord_m"] * (p["r_out_m"] - p["r_in_m"]) + 0.014 * 0.012)
    mass = p["hub_g"] / 1000 + nb * blade_kg
    pas = p["passenger_g"] / 1000
    r_drum = (p["drum_mm"] + p["string_mm"] / 2) / 1000
    rub = p["mu"] * (mass + pas) * G * p["bore_mm"] / 1000
    return {"weight": pas * G * r_drum, "rub": rub, "r_drum": r_drum,
            "inertia": nb * blade_kg * (p["r_out_m"] ** 2 + p["r_out_m"] * p["r_in_m"] + p["r_in_m"] ** 2) / 3 + p["hub_g"] / 1000 * 0.018 ** 2 + pas * r_drum ** 2}


def lift(p, v=None, off=None, blade=None, lift_m=LIFT_M, dt=0.1, stiction=1.3):
    """seconds to lift_m (inf: not in GIVE_UP_S) and the height reached, m. Either way round winds the string up."""
    v = np.atleast_1d(np.asarray(p["wind"] if v is None else v, float))
    nb = int(p["n_blades"])
    off = np.zeros((nb,) + v.shape) if off is None else off
    L = loads(p)
    q0 = torque(v, 0.0, off, p, blade)
    s = np.sign(q0)
    go = np.abs(q0) > L["weight"] + stiction * L["rub"]
    om, h, t = np.zeros_like(v), np.zeros_like(v), np.full(v.shape, np.inf)
    if not go.any():
        return t, h
    for i in range(int(GIVE_UP_S / dt)):
        a = (s * torque(v, s * om, off, p, blade) - L["weight"] - L["rub"]) / L["inertia"]
        om = np.where(go, np.maximum(om + a * dt, 0.0), 0.0)
        h = h + om * L["r_drum"] * dt
        t = np.where(np.isinf(t) & (h >= lift_m), (i + 1) * dt, t)
        if np.all(~go | np.isfinite(t)):
            break
    return t, np.minimum(h, lift_m)


def down(p, stiction=1.0):
    """the passenger's pull on the drum against the rubbing of the hub, no wind. Below 1 the passenger stays up when the fanning stops
    and somebody turns the wheel back by hand (stiction 1.3: from standstill)"""
    L = loads(p)
    return L["weight"] / (stiction * L["rub"])


def one(blade, **kw):
    def f(p):
        q = dict(p, **kw)
        t, _ = lift(q, blade=blade)
        return float(min(t[0], GIVE_UP_S))
    return f


def spare(p):
    L = loads(p)
    return float(torque(np.array([p["wind"]]), 0.0, np.zeros((4, 1)), p, SLANTED)[0] / (L["weight"] + 1.3 * L["rub"]))


RESULTS = {
    "slanted": ("time to the flag, slanted blades (60 = never)", one(SLANTED), "s"),
    "flat": ("time to the flag, flat blades (60 = never)", one(FLAT), "s"),
    "edge": ("time to the flag, edge-on blades (60 = never)", one(EDGE), "s"),
    "two": ("time to the flag, 2 slanted blades (60 = never)", one(SLANTED, n_blades=2), "s"),
    "spare": ("push at the start against what it must beat, slanted", spare, "times"),
    "down": ("passenger's pull against the rubbing when the fanning stops (below 1 = it stays up)", lambda p: float(down(p)), "times"),
}


def homes(p0, seed, n=4000, tries=1, ranges=None, **change):
    rng = np.random.default_rng(seed)
    p = dict(p0, **change)
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*(ranges or {}).get(k, a["range"]), n)
    if "passenger_g" in change:
        p["passenger_g"] = np.full(n, change["passenger_g"])
    aim = rng.normal(0, NOISE["aim"]["sd"], n)
    off = aim + rng.normal(0, NOISE["slot"]["sd"], (4, n))
    out = {}
    for nm, b in (("flat", FLAT), ("slanted", SLANTED), ("edge", EDGE)):
        T = []
        for _ in range(tries):
            v = p["wind"] * np.maximum(0.3, 1 + rng.normal(0, NOISE["try"]["sd"], n))
            t, h = lift(p, v, off, b)
            T.append(t + rng.normal(0, NOISE["watch"]["sd"], n))
        out[nm] = np.median(T, 0)
        out[nm + "_h"] = h
    return out, p, off


def summary(o):
    pc = lambda x: round(100 * float(np.mean(x)), 1)
    up = np.isfinite(o["slanted"])
    q = [round(float(x)) for x in np.percentile(o["slanted"][up], (10, 50, 90))] if up.any() else None
    return {"lifts": pc(up), "flat": pc(np.isfinite(o["flat"])), "edge": pc(np.isfinite(o["edge"])),
            "flat_moves": pc(o["flat_h"] > 0.05), "edge_moves": pc(o["edge_h"] > 0.05),
            "right": pc(up & ~np.isfinite(o["flat"]) & ~np.isfinite(o["edge"])),
            "fastest": pc(up & (o["slanted"] < 0.6 * np.minimum(o["flat"], o["edge"]))), "t": q}


ARRANGEMENTS = [
    ("**this card:** wheel 276 mm across, 8 mm drum, one card passenger", {}),
    ("blades 80 mm long instead of 110", {"r_out_m": 0.108}),
    ("a 20 mm drum", {"drum_mm": 10.0}),
    ("the prepared spec: 150 mm rotor, blades 50 mm wide, 20 mm drum, bucket and one ring (13 g)", {"r_out_m": 0.075, "chord_m": 0.05, "drum_mm": 10.0, "passenger_g": 13.0}),
]
CHECKS = [
    ("weak fanning, 0.6 to 1.0 m/s", {"ranges": {"wind": (0.6, 1.0)}}),
    ("strong fanning or a breeze, 1.8 to 2.5 m/s", {"ranges": {"wind": (1.8, 2.5)}}),
    ("two slanted blades, not four", {"n_blades": 2}),
]
COUNT_S = 30.0          # the card: fan while somebody counts to 30


def in_count(o, k):
    return round(100 * float(np.mean(o[k] <= COUNT_S)), 1)


def most_cards(p0, seed, n=4000, steps=(0, 1, 2, 3, 4)):
    """9-12: folded cards of 12 x 8 cm are taped to the passenger, one more each time. The most extra cards that reach the flag within the count: four slanted blades against two"""
    o, p, off = homes(p0, seed)
    up = o["slanted"] <= COUNT_S
    best = {}
    rng = np.random.default_rng(seed + 1)
    for nb in (4, 2):
        b, alive = np.full(n, -1.0), np.ones(n, bool)
        for k in steps:
            q = dict(p, n_blades=nb, passenger_g=p["passenger_g"] + k * (p["card_gsm"] * 0.0096 + 0.1))
            t, _ = lift(q, p["wind"] * np.maximum(0.3, 1 + rng.normal(0, NOISE["try"]["sd"], n)), off, SLANTED)
            alive &= t <= COUNT_S
            b = np.where(alive, k, b)
        best[nb] = b[up]
    f, t = best[4], best[2]
    pc = lambda x: round(100 * float(np.mean(x)), 1)
    return {"four_more": pc(f > t), "same": pc(f == t), "two_more": pc(f < t), "both_all": pc((f == 4) & (t == 4)),
            "four": [int(x) for x in np.percentile(f, (10, 50, 90))], "two": [int(x) for x in np.percentile(t, (10, 50, 90))]}


def two_or_four(p0, seed, n=4000):
    """9-12: same home, middle of three tries, four slanted blades against two"""
    a, _, _ = homes(p0, seed, tries=3)
    b, _, _ = homes(p0, seed, tries=3, n_blades=2)
    up = np.isfinite(a["slanted"])
    x, y = np.minimum(a["slanted"], GIVE_UP_S)[up], np.minimum(b["slanted"], GIVE_UP_S)[up]
    return {"slower": round(100 * float(np.mean(y > x)), 1), "clearly": round(100 * float(np.mean(y > 1.2 * x)), 1), "never": round(100 * float(np.mean(~np.isfinite(b["slanted"][up]))), 1),
            "ratio": [round(float(v), 1) for v in np.percentile(y / x, (10, 50, 90))]}


def oracle():
    p0 = {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}
    o, p, off = homes(p0, 20261126)
    s = summary(o)
    v, om = np.array([1.8 * 1.3]), np.linspace(0, 60, 1201)            # strongest fanning, one try 30 % above it, no load, no rubbing
    free = max(w for w in om if torque(v, w, np.zeros((4, 1)), p0, SLANTED)[0] > 0)
    return {"seconds_to_flag": s["t"], "lift_lo_s": s["t"][0], "lift_hi_s": s["t"][2], "homes_slanted_lifts_in_count_percent": in_count(o, "slanted"),
            "homes_flat_lifts_in_count_percent": in_count(o, "flat"), "homes_edge_lifts_in_count_percent": in_count(o, "edge"),
            "homes_flat_moves_5cm_percent": s["flat_moves"], "homes_edge_moves_5cm_percent": s["edge_moves"],
            "homes_only_slanted_reaches_flag_percent": s["right"], "homes_passenger_stays_up_percent": round(100 * float(np.mean(down(p) < 1)), 1), "count_s": COUNT_S, "two_blades": two_or_four(p0, 20261126), "most_cards": most_cards(p0, 20261126),
            "blade_tip_speed_at_most_m_s": round(float(free * p0["r_out_m"]), 1),
            "_note": "model estimate, experiments/DY+4/model.py, 4000 simulated homes, seed 20261126; [1 of 10 below, middle home, 1 of 10 above]; not bench-tested"}


def extra(ex, p0, seed):
    L = ["## Simulated homes (4000 each, every assumption drawn over its range at once, one try with each kind of slot)", "",
         "| arrangement | slanted blades reach the flag | within a count of 30 | flat blades reach it | edge-on blades reach it | only slanted | seconds to the flag, 1 of 10 / middle / 9 of 10 |", "|---|---|---|---|---|---|---|"]
    for nm, kw in ARRANGEMENTS + CHECKS:
        o, _, _ = homes(p0, seed, **kw)
        s = summary(o)
        L.append(f"| {nm} | {s['lifts']:g} % | {in_count(o, 'slanted'):g} % | {s['flat']:g} % | {s['edge']:g} % | {s['right']:g} % | {' / '.join(map(str, s['t'])) if s['t'] else '–'} |")
    o, _, _ = homes(p0, seed)
    s = summary(o)
    t, c = two_or_four(p0, seed), most_cards(p0, seed)
    _, p, _ = homes(p0, seed)
    d = np.percentile(down(p), (10, 50, 90))
    L += ["", f"- When the fanning stops, the passenger's pull is {d[0]:.2f} / {d[1]:.2f} / {d[2]:.2f} of the rubbing (1 of 10 homes / middle / 9 of 10): it stays up in {100 * float(np.mean(down(p) < 1)):.1f} % of homes. "
          "Rubbing is assumed, so the card says it may come down or stay up, and the wheel is turned back by hand before each try.",
          f"- Flat blades lift the passenger more than 5 cm in {s['flat_moves']:g} % of homes, edge-on blades in {s['edge_moves']:g} %.",
          f"- 9–12, two slanted blades against four (middle of three tries): slower in {t['slower']:g} % of homes where four lift; at least a fifth slower in {t['clearly']:g} %; never up in {t['never']:g} %. Times as long: {t['ratio'][0]:g} / {t['ratio'][1]:g} / {t['ratio'][2]:g}.",
          f"- 9–12, the most extra cards lifted within the count (0 to 4 extra folded cards of 12 x 8 cm; -1: not even the passenger): four blades {' / '.join(map(str, c['four']))}, two blades {' / '.join(map(str, c['two']))}. Four lift more in {c['four_more']:g} % of homes, the same in {c['same']:g} % (all four with both: {c['both_all']:g} %).",
          "- The wind of a hand-held card is the weakest assumption. The grown-up tries it once the day before: slanted blades must reach the flag.", "", "Effect sizes are modelled, not bench-tested."]
    return L
