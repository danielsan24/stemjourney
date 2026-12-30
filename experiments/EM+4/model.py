"""EM+4 expected-result model: do two foil leaves under a plastic lid push each other apart when a rubbed bottle comes near the foil on top?
Read by tools/expect.py and by cad/em_plus_4.py, which asserts that INPUTS equal the CAD. Standard library only.

1. Rubbing leaves charge on a plastic bottle. Nothing touches the foil, so foil, clip and leaves as a whole stay neutral; but charge
   moves inside them. The leaves get the same kind of charge as the bottle and push each other apart.
2. FIELD is a boundary-element calculation of this shape (foil square 70 mm, clip, two hanging leaves, a lying bottle 90 mm across with
   12 cm of rubbed length over the foil, an earthed hand as a ball at its neck, an earthed table): voltage and turning moment on one
   leaf per (bottle charge)^2. Finer patches change the moments by under 1 %. The thin pot and lid are left out.
3. A leaf hangs loosely by a hole. It opens until moment = weight + friction in the hole; what the child sees is the gap between the tips.
4. The bottle comes down slowly and stops when the leaves move, or one finger above the foil.
Original calculation from textbook electrostatics; no outside numbers. homes() draws every assumption at once.
"""
import math
import random

G = 9.81
META = {
    "exp": "EM+4", "title": "Leaves That Push Apart",
    "response": "gap that opens between the tips of the two foil leaves", "unit": "mm",
    "booklet_says": "Bottle not rubbed: the leaves hang still, even one finger from the foil. Bottle rubbed: the leaves push apart while it is still above the foil and touches nothing.",
}
INPUTS = {   # from the CAD (asserted by cad/em_plus_4.py) and from the card
    "foil_side": {"value": 70.0, "unit": "mm", "note": "foil square on the raised square of the lid"},
    "leaf_l": {"value": 70.0, "unit": "mm", "note": "hanging length of a leaf below its hole"},
    "leaf_w": {"value": 5.0, "unit": "mm", "note": "width of a leaf"},
}
ASSUMPTIONS = {
    "log_sigma": {"value": 0.65, "range": (0.2, 1.1), "unit": "-", "source": "charge that 30 strokes leave on dry bottle plastic: 10^this uC/m2 (1.6 to 12.6); the same range as EM+5; assumed, not measured"},
    "humidity": {"value": 45.0, "range": (30.0, 60.0), "unit": "%", "source": "air in an ordinary dry room; above 45 % the bottle keeps less; assumed, not measured"},
    "bottle_d": {"value": 90.0, "range": (80.0, 108.0), "unit": "mm", "source": "diameter of a 1.5 or 2 litre bottle; assumed, not measured"},
    "rub_l": {"value": 120.0, "range": (90.0, 150.0), "unit": "mm", "source": "length of the bottle that is rubbed; assumed, not measured"},
    "cover": {"value": 0.5, "range": (0.25, 0.75), "unit": "-", "source": "share of that band the paper towel really reaches (ribs, missed sides); assumed, not measured"},
    "aim": {"value": 0.95, "range": (0.85, 1.05), "unit": "-", "source": "how well the rubbed part lies over the foil (field calculation: 3 cm off centre costs 5 to 15 %)"},
    "near": {"value": 15.0, "range": (10.0, 20.0), "unit": "mm", "source": "'one finger above the foil'; assumed, not measured"},
    "foil_um": {"value": 13.0, "range": (10.0, 18.0), "unit": "um", "source": "thickness of kitchen foil; assumed, not measured"},
    "cut_w": {"value": 5.5, "range": (4.0, 8.0), "unit": "mm", "source": "width of a leaf as a child cuts it; assumed, not measured"},
    "stick": {"value": 0.02, "range": (0.0, 0.05), "unit": "-", "source": "friction in the hole, as a share of the leaf's weight moment; assumed, not measured"},
    "v_tips": {"value": 6.5, "range": (4.0, 9.0), "unit": "kV", "source": "voltage above which foil edges leak into the air; assumed, not measured"},
    "stray": {"value": 0.02, "range": (0.0, 0.05), "unit": "-", "source": "charge left on a rinsed bottle that dried in the air, as a share of the rubbed charge; assumed, not measured"},
}
NOISE = {"gap between the leaves, by eye": {"sd": 3.0, "unit": "mm", "what": "crinkled leaves that swing a little, seen through a bottle wall; assumed, not measured"}}
SEEN_MM = 8.0      # an opening of this much counts as seen
FALSE_YES = 0.03   # share of tries in which a knock or a draught opens the leaves

TH = (1.5, 3, 5, 8, 12, 18, 26, 40)       # degrees of one leaf from upright
# {gap bottle to foil in mm: (kV per nC of bottle charge, (turning moment in 1e-3 N m per (uC)^2 at the angles TH))}
FIELD = {
    "card": {5: (0.0908, (2.879, 2.154, 1.562, 1.031, .6034, .2112, -.1175, -.4806)), 10: (0.0838, (2.412, 1.802, 1.305, .8577, .4979, .1667, -.1118, -.4198)),
             15: (0.0776, (2.033, 1.517, 1.097, .7181, .4132, .1319, -.1053, -.3679)), 20: (0.0720, (1.723, 1.285, .927, .6047, .3449, .1046, -.09844, -.3236)),
             30: (0.0625, (1.259, .9365, .6735, .4362, .2445, .06638, -.08489, -.2529)), 45: (0.0514, (.8171, .6059, .4337, .278, .1518, .03396, -.06683, -.1788)),
             60: (0.0431, (.552, .4082, .2909, .1848, .0984, .01734, -.05235, -.1297)), 90: (0.0315, (.278, .2046, .1447, .09036, .04591, .003858, -.03259, -.07291)),
             130: (0.0222, (.13, .09521, .06679, .04093, .01967, -.0006, -.01829, -.03772))},
    "wide": {10: (0.0809, (2.682, 2.111, 1.591, 1.082, .6498, .2433, -.09808, -.4686)), 20: (0.0695, (1.92, 1.508, 1.132, .7642, .4518, .1565, -.09275, -.3639)),
             30: (0.0604, (1.405, 1.101, .8243, .5525, .3214, .1022, -.08358, -.286))},
    "short": {10: (0.0863, (1.473, 1.159, .8771, .6015, .3647, .1342, -.06959, -.3044)), 20: (0.0739, (1.045, .821, .6196, .4225, .2529, .08727, -.05964, -.2286)),
              30: (0.0638, (.7584, .5949, .4478, .3037, .1795, .05785, -.05037, -.1746))},
    # rubbed straws lying across the foil instead of a bottle
    "straw": {10: (0.1226, (5.602, 4.153, 2.97, 1.903, 1.046, .2584, -.4077, -1.178)), 20: (0.1021, (3.762, 2.786, 1.989, 1.27, .6917, .1591, -.2914, -.8074)),
              30: (0.0857, (2.561, 1.894, 1.349, .8573, .4613, .09559, -.2143, -.5665))},
    "prepared": {10: (0.1374, (3.281, 2.682, 2.082, 1.438, .8479, .2523, -.283, -.9125)), 20: (0.1066, (1.819, 1.481, 1.142, .778, .4434, .1046, -.201, -.5584)),
                 30: (0.0855, (1.096, .8894, .6827, .4605, .2558, .04794, -.14, -.3586))},
}
KEPT = (3.9686, (28.05, 21.31, 15.82, 10.91, 7.039, 3.608, .8849, -1.908))    # no bottle, charge on the foil itself: pF, moments


def charge(p):
    """nC on the rubbed bottle (or straws)"""
    damp = 1.0 if p["humidity"] <= 45 else max(0.05, 1 - 0.035 * (p["humidity"] - 45))
    mm2 = p["_straws"] * math.pi * 6.0 * 120 * 0.8 if p.get("_straws") else math.pi * p["bottle_d"] * p["rub_l"] * p["cover"]
    return 10 ** p["log_sigma"] * mm2 * 1e-3 * p["aim"] * damp            # uC/m2 x mm2 = 1e-3 nC


def field(p, mm):
    f = FIELD[p.get("_shape", "card")]
    known = sorted(f)
    mm = min(max(mm, known[0]), 200.0)
    i = max(0, min(len(known) - 2, sum(k <= mm for k in known) - 1))
    a, b = known[i], known[i + 1]
    x = (mm - a) / (b - a)
    if x > 1:                                            # farther than the table: falls on at the same rate
        r = (f[b][0] / f[a][0]) ** x
        return f[a][0] * r, [t * r * r for t in f[a][1]]
    return f[a][0] + x * (f[b][0] - f[a][0]), [s + x * (t - s) for s, t in zip(f[a][1], f[b][1])]


def opened(p, moments):
    """mm between the tips, for turning moments in N m at the angles TH"""
    l, w = p["leaf_l"], p["cut_w"]
    weight = 2.7 * p["foil_um"] * p.get("_layers", 1) * 1e-3 * w * l * 1e-6 * G * l / 2000
    bend = 3 * 70e9 * (p["foil_um"] * 1e-6) ** 3 / 12 * w / l / weight if p.get("_fixed") else 0.0     # cannot turn at its top: has to bend
    f = [m / weight - math.sin(math.radians(t)) - p["stick"] - bend * math.radians(t) for m, t in zip(moments, TH)]
    if f[0] <= 0:
        return 0.0
    for i in range(len(TH) - 1):
        if f[i + 1] <= 0:
            t = TH[i] + (TH[i + 1] - TH[i]) * f[i] / (f[i] - f[i + 1])
            return 2 * l * math.sin(math.radians(t))
    return 2 * l * math.sin(math.radians(TH[-1]))


def gap(p, share=1.0, mm=None):
    """mm that the tips open while a bottle with this share of the rubbed charge is held near"""
    if p.get("_leaky"):
        return 0.0                                       # a cardboard lid lets the charge run off into the pot and the table
    v, m = field(p, p["near"] if mm is None else mm)
    q = min(charge(p) * share, p["v_tips"] / v)
    return opened(p, [t * 1e-3 * (q * 1e-3) ** 2 for t in m])


def height(p, share=1.0):
    """mm: the bottle comes down slowly from 20 cm; where the opening reaches SEEN_MM (0 = not even one finger above)"""
    h = 200.0
    while h >= p["near"] and gap(p, share, h) < SEEN_MM:
        h -= 2
    return h if h >= p["near"] else 0.0


def volts_at_stop(p):
    """kV of the foil where the child stops: at the first movement, or one finger above the foil"""
    h = height(p) or p["near"]
    return min(charge(p) * field(p, h)[0], p["v_tips"])


def gap_kept(p):
    """9-12: bottle near, finger on the foil and off again, bottle away. The foil keeps the charge that the finger let in."""
    q = min(charge(p) * field(p, p["near"])[0], p["v_tips"]) * KEPT[0] * 0.7     # 30 % lost while it is done
    return opened(p, [t * 1e-3 * (q * 1e-3) ** 2 for t in KEPT[1]])


def spark_mj(p):
    """a finger on the foil while the bottle is one finger away"""
    return 0.5 * KEPT[0] * 1e-12 * (min(charge(p) * field(p, p["near"])[0], p["v_tips"]) * 1000) ** 2 * 1e3


RESULTS = {
    "charge": ("charge on the rubbed bottle", charge, "nC"),
    "rubbed_gap": ("tips open: rubbed bottle, one finger above the foil", gap, "mm"),
    "plain_gap": ("tips open: bottle not rubbed, one finger above the foil", lambda p: gap(p, p["stray"]), "mm"),
    "height": ("height of the rubbed bottle at which the leaves visibly open", height, "mm"),
    "kv": ("voltage of the foil where the bottle stops", volts_at_stop, "kV"),
    "kept": ("tips stay open after the finger trick (9-12)", gap_kept, "mm"),
    "energy": ("energy of a tick, finger to foil with the bottle one finger away", spark_mj, "mJ"),
}
WAYS = {
    "**the card: a whole rubbed bottle, two leaves 5 × 70 mm hung loosely by a hole**": {},
    "leaves 1 cm wide": {"_shape": "wide", "_w": 10.0},
    "leaves 5 cm long": {"_shape": "short", "leaf_l": 50.0},
    "leaves of foil folded double": {"_layers": 2},
    "leaves taped or folded over the wire: they have to bend": {"_fixed": True},
    "three straws side by side instead of the bottle": {"_straws": 3, "_shape": "straw"},
    "prepared design: one straw, leaves 8 × 40 mm, foil disc 4 cm": {"_straws": 1, "_shape": "prepared", "_w": 8.0, "leaf_l": 40.0},
    "a cardboard lid instead of the printed one (assumed to let the charge run off at once)": {"_leaky": True},
    "the bottle not rinsed first: old charge on it": {"_dirty": True},
    "the card on a damp day (60 to 75 %)": {"_damp": True},
}


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def draw(rng, way):
    p = base()
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*a["range"])
    damp, jam, old, forgot = rng.uniform(60, 75), rng.random(), rng.uniform(0.05, 0.4), rng.random()
    p["_jam"] = jam < 0.06                                # the leaves cling together, hang crooked or stick to the pot
    p.update(way)
    if way.get("_w"):
        p["cut_w"] = p["cut_w"] / 5.5 * way["_w"]
    if way.get("_damp"):
        p["humidity"] = damp
    if way.get("_dirty") or forgot < 0.05:                # 5 % rub the bottle dry after rinsing it
        p["stray"] = old
    return p


def tries(p, rubbed, rng, n=3):
    sd, hits = NOISE["gap between the leaves, by eye"]["sd"], 0
    for _ in range(n):
        q = dict(p, near=max(6.0, p["near"] + rng.gauss(0, 3)))
        mm = 0.0 if p["_jam"] else gap(q, 1.0 if rubbed else p["stray"])
        hits += (mm > 0 and mm + rng.gauss(0, sd) >= SEEN_MM) or rng.random() < FALSE_YES
    return hits


def homes(way=None, n=4000, seed=4):
    rng = random.Random(seed)
    first = helped = no_plain = kept = 0
    gaps, high, mj, kv = [], [], [], []
    for _ in range(n):
        p = draw(rng, way or {})
        ok = lambda s: tries(s, True, rng) >= 2 and tries(s, False, rng) <= 1
        good = ok(p)
        first += good
        no_plain += tries(p, False, rng) <= 1
        gaps.append(0.0 if p["_jam"] else gap(p)); high.append(0.0 if p["_jam"] else height(p)); mj.append(spark_mj(p)); kv.append(volts_at_stop(p))
        kept += (not p["_jam"]) and gap_kept(p) >= SEEN_MM
        if not good:   # help rows: 60 strokes or a woollen sock, leaves smoothed and hung again, pot and bottle wiped damp and dried in the air
            good = ok(dict(p, log_sigma=min(1.2, p["log_sigma"] + 0.25), stick=min(p["stick"], 0.02), stray=min(p["stray"], 0.05), _jam=False))
        helped += good
    pick = lambda v, f: sorted(v)[int(f * (len(v) - 1))]
    return {"first": first / n, "helped": helped / n, "no_plain": no_plain / n, "kept": kept / n, "gap": [pick(gaps, f) for f in (.05, .5, .95)],
            "high": [pick(high, f) for f in (.05, .25, .5, .75, .95)], "high5": sum(h >= 50 for h in high) / n, "mj": [pick(mj, f) for f in (.5, 1)], "kv": [pick(kv, f) for f in (.5, .95, 1)]}


def extra(ex, p0, seed):
    pc = lambda x: f"{100 * x:.0f} %"
    L = ["## The same test in many homes",
         f"4000 simulated homes per row, every assumption drawn over its range at once; in 6 % the leaves cling or hang crooked at first, 5 % leave old charge on the bottle. An opening of {SEEN_MM:.0f} mm between the tips counts as seen. "
         "\"Clear\": three tries each; the leaves open in at least two with the rubbed bottle and in at most one with the bottle not rubbed.", "",
         "| arrangement | clear on the first go | clear after the help rows | tips open at one finger, middle home (5 % to 95 %) |", "|---|---|---|---|"]
    for name, way in WAYS.items():
        h = homes(way)
        L.append(f"| {name} | {pc(h['first'])} | {pc(h['helped'])} | {h['gap'][1]:.0f} mm ({h['gap'][0]:.0f} to {h['gap'][2]:.0f}) |")
    h = homes()
    L += ["", "Help rows: rub 60 strokes or with a woollen sock, smooth the leaves and hang them again, wipe pot and bottle with a damp paper towel and let them dry in the air.",
          f"**Bottle not rubbed:** no movement seen in {pc(h['no_plain'])} of homes.",
          f"**First movement** while the rubbed bottle comes down: {h['high'][2] / 10:.0f} cm above the foil in the middle home ({h['high'][0] / 10:.0f} to {h['high'][4] / 10:.0f}; half of the homes {h['high'][1] / 10:.0f} to {h['high'][3] / 10:.0f}); 5 cm or more in {pc(h['high5'])}.",
          f"**Voltage where the bottle stops:** {h['kv'][0]:.1f} kV in the middle home, {h['kv'][1]:.1f} kV in 95 %: too low to leak from foil edges, so the leaves fall back when the bottle goes away.",
          f"**9-12, the finger trick:** the leaves stay open after the bottle is gone in {pc(h['kept'])} of homes.",
          f"**A tick, finger to foil:** {h['mj'][0]:.2f} mJ, at most {h['mj'][1]:.2f} mJ.",
          "The effect is modelled, not bench-tested."]
    return L
