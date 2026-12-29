"""EM+5 expected-result model: does a hanging paper strip swing over to the lifted plate, with and without a touch on the pad?
Read by tools/expect.py and by cad/em_plus_5.py, which asserts that INPUTS equal the CAD. Standard library only.

1. The rubbed pad holds a fixed charge per area; the plate rests on it with a mean air gap. While a finger touches the foil, the
   plate is earthed and takes the opposite charge, shared between the plate (above) and the table (below):
   Q = charge per area x plate area x h / (h + gap), h = height of the sheet above the table.
2. In the air the plate has the voltage V = Q / C. It is held beside a strip of thin paper that hangs from the table edge. The torque
   on the strip goes with V squared; the strip swings all the way to the plate when that torque beats weight and stiffness at every
   angle on the way. C and the torques are a boundary-element calculation of this shape (foil plate, earthed strip, table edge, a hand
   as an earthed ball at the knob; 3 mm patches; 2.2 mm patches change the torques by 2 to 5 %).
3. Without a touch the plate has only what it picked up by contact, what its tips lost to the air on the pad, and stray charge.
Original calculation from textbook electrostatics; no outside numbers. homes() draws every assumption at once.
"""
import math
import random

EPS0, G = 8.854e-12, 9.81

META = {
    "exp": "EM+5", "title": "Charge You Can Carry",
    "response": "does the hanging paper strip swing over to the plate, two fingers away", "unit": "yes or no",
    "booklet_says": "Lifted without a touch, the plate leaves the strip hanging. Touched on the pad and then lifted, it makes the strip swing over, again and again from one rubbing.",
}
INPUTS = {   # from the CAD (asserted by cad/em_plus_5.py) and from the card
    "plate_d": {"value": 80.0, "unit": "mm", "note": "plate across"},
    "pad_h": {"value": 5.0, "unit": "mm", "note": "height of the pad frame: air between the bottle sheet and the table"},
    "strip_l": {"value": 100.0, "unit": "mm", "note": "free length of the paper strip"},
    "strip_w": {"value": 10.0, "unit": "mm", "note": "width of the paper strip"},
}
ASSUMPTIONS = {
    "log_sigma": {"value": 0.65, "range": (0.2, 1.1), "unit": "-", "source": "charge that 30 strokes leave on a dry, clean bottle sheet: 10^this uC/m2 (1.6 to 12.6; air itself allows about 26); assumed, not measured"},
    "humidity": {"value": 45.0, "range": (30.0, 60.0), "unit": "%", "source": "air in an ordinary dry room; above 45 % the pad keeps less; assumed, not measured"},
    "gap": {"value": 0.5, "range": (0.1, 1.5), "unit": "mm", "source": "mean air gap between foil and sheet: wrinkles, a sheet that is not quite flat; assumed, not measured"},
    "paper": {"value": 16.0, "range": (13.0, 20.0), "unit": "g/m2", "source": "one layer of toilet paper; assumed, not measured"},
    "log_flex": {"value": 0.1, "range": (-0.3, 0.5), "unit": "-", "source": "bending stiffness of that layer, 10^this x 1e-6 N m (it droops like soft cloth); assumed, not measured"},
    "paper_rs": {"value": 0.0, "range": (-0.8, 0.8), "unit": "-", "source": "surface resistance of the paper: 10^(13 - (humidity - 30) / 10 + this) ohm per square, so 10^11.5 at 45 %, high in dry air; assumed, not measured"},
    "v_tips": {"value": 6.5, "range": (4.0, 9.0), "unit": "kV", "source": "voltage above which foil wrinkles leak into the air; assumed, not measured"},
    "contact": {"value": 0.02, "range": (0.0, 0.06), "unit": "-", "source": "share of the pad's charge that the foil picks up where it really touches; assumed, not measured"},
    "stray": {"value": 0.0, "range": (-1.5, 1.5), "unit": "nC", "source": "charge on the bare plastic of the handle, from hands and wrapping; assumed, not measured"},
    "fingers": {"value": 26.0, "range": (20.0, 34.0), "unit": "mm", "source": "'two fingers wide', child or grown-up; assumed, not measured"},
    "hold_s": {"value": 4.0, "range": (2.0, 6.0), "unit": "s", "source": "time the plate is held beside the strip (count to five); assumed, not measured"},
    "loss": {"value": 0.05, "range": (0.01, 0.12), "unit": "-", "source": "share of its charge the pad loses with each touch-and-lift; assumed, not measured"},
}
NOISE = {"distance plate to strip, by eye": {"sd": 4.0, "unit": "mm", "what": "a hand in the air, a strip that is not quite straight; assumed, not measured"}}
FALSE_YES = 0.04        # share of tries in which a draught moves the strip all the same; assumed, not measured

# boundary elements. Plate across: (C in pF, {gap in mm: torque / V^2 in 1e-12 N m at 5, 30, 50 and 70 % of the way to the plate})
FIELD = {
    60: (2.68, {10: (.887, 1.288, 1.939, 3.778), 15: (.521, .782, 1.199, 2.323), 20: (.343, .533, .843, 1.668), 30: (.176, .292, .496, 1.087), 40: (.103, .181, .328, .831), 50: (.065, .120, .231, .675)}),
    80: (3.56, {10: (.924, 1.294, 1.863, 3.355), 15: (.569, .822, 1.210, 2.175), 20: (.387, .579, .878, 1.620), 30: (.209, .332, .538, 1.096), 40: (.127, .213, .366, .847), 50: (.083, .146, .263, .687)}),
    90: (4.03, {10: (1.005, 1.431, 2.123, 4.078), 15: (.612, .891, 1.334, 2.528), 20: (.417, .623, .954, 1.829), 30: (.227, .358, .579, 1.205), 40: (.139, .230, .393, .925), 50: (.092, .159, .283, .749)}),
}
WAY = (0.05, 0.30, 0.50, 0.70)
# rejected detectors, fixed to the plate: torque / V^2 at 5, 15 ... 85 degrees from hanging
FLAG = (3.31, (.0400, .0351, .0303, .0257, .0212, .0168, .0125, .0084, .0042))     # prepared: foil 5 x 40 mm at the rim
STEM = (4.09, (.0744, .0967, .1198, .1330, .1310, .1223, .1126, .1041, .0978))     # two paper strips 5 x 60 mm on a foil-covered stem


def pad_charge(p):
    """uC/m2 on the pad"""
    damp = 1.0 if p["humidity"] <= 45 else max(0.05, 1 - 0.035 * (p["humidity"] - 45))
    return 10 ** p["log_sigma"] * damp * p.get("_soap", 1.0)


def capacity(p):
    return p["_on_plate"][0] if p.get("_on_plate") else FIELD[int(p["plate_d"])][0]


def carried(p, touch, sigma=None):
    """nC on the plate in the air"""
    s = pad_charge(p) if sigma is None else sigma
    a, c = math.pi / 4 * (p["plate_d"] / 1000) ** 2, capacity(p)
    q = s * a * 1e3                                                   # nC of the pad under the plate
    if touch:
        return q * (p["pad_h"] / (p["pad_h"] + p["gap"]) - p["contact"]) + p["stray"]
    v_on = q / (EPS0 * a / (p["pad_h"] / 1000) * 1e12 + c)            # kV of the untouched plate on the pad (nC / pF)
    return -q * p["contact"] + max(0.0, v_on - p["v_tips"]) * c + p["stray"]     # what leaked away on the pad is missing in the air


def kilovolts(p, touch, sigma=None):
    return min(abs(carried(p, touch, sigma)) / capacity(p), p["v_tips"])


def follows(p, length, width):
    """share of its full charge that the paper has taken up when the child looks"""
    rs = 10 ** (13 - (p["humidity"] - 30) / 10 + p["paper_rs"])
    return 1 - math.exp(-p["hold_s"] / (rs * length / width / 2 * 0.25e-12))


def swing_kv(p, gap):
    """kV that makes the strip swing right over to a plate this many mm away"""
    gap = min(max(gap, 5.0), 60.0)
    field, l, w = FIELD[int(p["plate_d"])][1], p["strip_l"], p["strip_w"]
    known = sorted(field)
    i = max(0, min(len(known) - 2, sum(g <= gap for g in known) - 1))
    g0, g1 = known[i], known[i + 1]
    x = math.log(gap / g0) / math.log(g1 / g0)
    layers = p.get("_layers", 1)
    weight = p["paper"] * layers * 1e-3 * G * w * l * 1e-6 * l / 2000
    stiff = 3e-6 * 10 ** p["log_flex"] * layers ** 2.5 * p.get("_stiff", 1) * w / l
    worst = 0.0
    for k, f in enumerate(WAY):
        torque = math.exp((1 - x) * math.log(field[g0][k]) + x * math.log(field[g1][k])) * 1e-12
        a = f * math.asin(min(1.0, gap / (l - 15)))
        worst = max(worst, (weight * math.sin(a) + stiff * a) / torque)
    return math.sqrt(worst / max(follows(p, l / 3, w), 1e-6)) / 1000  # charge moves only within the lower part of the strip


def reach(p, touch, sigma=None):
    """mm: the plate comes nearer; from how far does the strip swing over (5 = only when it almost touches)"""
    v, g = kilovolts(p, touch, sigma), 60.0
    while g > 5 and swing_kv(p, g) > v:
        g -= 0.5
    return g


def stands_out(p, touch):
    """rejected detectors: degrees a flag on the plate stands out"""
    foil = p.get("_foil", False)
    b, l = (5.0, 40.0) if foil else (5.0, 60.0)
    gsm = 2.7 * p["_foil_um"] if foil else p["paper"]
    flex = 70e9 * (p["_foil_um"] * 1e-6) ** 3 / 12 if foil else 1e-6 * 10 ** p["log_flex"]
    v2 = (kilovolts(p, touch) * 1000) ** 2 * (1.0 if foil else follows(p, l, b))
    weight, stiff = gsm * 1e-3 * G * b * l * 1e-6 * l / 2000, 3 * flex * b / l
    t, a = p["_on_plate"][1], 0
    while a < 85:
        x = max(0.0, min(7.999, (a - 5) / 10))
        torque = t[int(x)] + (t[int(x) + 1] - t[int(x)]) * (x - int(x))
        if v2 * torque * 1e-12 <= weight * math.sin(math.radians(a)) + stiff * math.radians(a):
            break
        a += 1
    return a


def lifts(p, most=60):
    """touch-and-lift rounds from one rubbing until the strip no longer swings over from two fingers away"""
    s, n, need = pad_charge(p), 0, swing_kv(p, p["fingers"])
    while n < most and kilovolts(p, True, s) >= need:
        s *= 1 - p["loss"]
        n += 1
    return n


def spark_mj(p):
    return 0.5 * capacity(p) * 1e-12 * (kilovolts(p, True) * 1000) ** 2 * 1e3


RESULTS = {
    "need": ("voltage that swings the strip over from two fingers away", lambda p: swing_kv(p, p["fingers"]), "kV"),
    "touch": ("voltage of the plate: touch, then lift", lambda p: kilovolts(p, True), "kV"),
    "no_touch": ("voltage of the plate: lift without a touch", lambda p: kilovolts(p, False), "kV"),
    "reach_t": ("the strip swings over from: touch, then lift", lambda p: reach(p, True), "mm"),
    "reach_u": ("the strip swings over from: lift without a touch (5 = only when it almost touches)", lambda p: reach(p, False), "mm"),
    "energy": ("energy of the tick when the plate is emptied", spark_mj, "mJ"),
    "lifts": ("charged lifts from one rubbing (the count stops at 60)", lambda p: float(lifts(p)), "lifts"),
}
WAYS = {
    "**the card: sheet on a 5 mm open frame, one soft strip hung from the table edge**": {},
    "prepared design: 6 mm frame, a foil flag at the rim": {"pad_h": 6.0, "_on_plate": FLAG, "_foil": True},
    "two paper strips on a foil-covered stem": {"_on_plate": STEM},
    "the card, but the sheet taped flat on the table (no frame)": {"_table": True},
    "the card, but a loose, curled sheet on the table": {"_table": True, "_curled": True},
    "the card, strip not split: both layers": {"_layers": 2},
    "the card, strip of one layer of paper towel": {"_towel": True},
    "the card, a pad frame of 3 mm": {"pad_h": 3.0},
    "the card, a pad frame of 15 mm": {"pad_h": 15.0},
    "the card, a plate of 60 mm": {"plate_d": 60.0},
    "the card, a plate of 90 mm": {"plate_d": 90.0},
    "the card on a damp day (60 to 75 %)": {"_damp": True},
}


def draw(rng, way):
    p = base()
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*a["range"])
    p["_foil_um"] = rng.uniform(10, 16)
    damp, soap, slip = rng.uniform(60, 75), rng.random(), rng.random()
    p["_soap"] = 0.2 if soap < 0.05 else 1.0                          # soap left on the sheet lets charge run off
    p["_slip"] = slip < 0.05                                          # the touch misses the foil, or a finger brushes it in the air
    table_gap, curl = rng.uniform(0.05, 0.4), rng.uniform(2, 6)
    p.update(way)
    if way.get("_table"):
        p["pad_h"] = 0.3 / 3.2 + table_gap                               # only the sheet itself and a little air
    if way.get("_curled"):
        p["gap"] = curl
    if way.get("_towel"):
        p.update(paper=p["paper"] * 1.4, _stiff=3.0)
    if way.get("_damp"):
        p["humidity"] = damp
    return p


def tries(p, touch, rng, n=3):
    """in how many of n rounds the child sees the strip swing over"""
    if p["_slip"] and touch:
        return 0
    if p.get("_on_plate"):
        return sum(stands_out(p, touch) + rng.gauss(0, 7) >= 25 for _ in range(n))
    v = kilovolts(p, touch)
    return sum(v >= swing_kv(p, p["fingers"] + rng.gauss(0, NOISE["distance plate to strip, by eye"]["sd"])) or rng.random() < FALSE_YES for _ in range(n))


def homes(way=None, n=4000, seed=5):
    rng = random.Random(seed)
    first = helped = yes_t = no_u = 0
    N, KV, E, RT, RU = [], [], [], [], []
    for _ in range(n):
        p = draw(rng, way or {})
        t, u = tries(p, True, rng), tries(p, False, rng)
        ok = t >= 2 and u <= 1 and t - u >= 2
        first += ok
        yes_t += t >= 2
        no_u += u <= 1
        KV.append(kilovolts(p, True)); E.append(spark_mj(p)); N.append(0 if p["_slip"] else lifts(p))
        if not p.get("_on_plate"):
            RT.append(reach(p, True)); RU.append(reach(p, False))
        if not ok:   # help rows: wipe the sheet with water and dry it, rub 60 strokes, smooth the foil, touch again, one finger away
            q = dict(p, _soap=1.0, _slip=False, gap=min(p["gap"], 0.5), log_sigma=min(1.1, p["log_sigma"] + 0.2), fingers=p["fingers"] - 8)
            t, u = tries(q, True, rng), tries(q, False, rng)
            ok = t >= 2 and u <= 1 and t - u >= 2
        helped += ok
    pick = lambda v, f: sorted(v)[int(f * (len(v) - 1))] if v else 0.0
    return {"first": first / n, "helped": helped / n, "touch_yes": yes_t / n, "no_touch_no": no_u / n,
            "lifts": [pick(N, f) for f in (.1, .25, .5, .9)], "lifts5": sum(x >= 5 for x in N) / n, "lifts10": sum(x >= 10 for x in N) / n,
            "kv": [pick(KV, f) for f in (.05, .5, 1)], "mj": [pick(E, f) for f in (.5, 1)],
            "reach": [pick(RT, f) for f in (.05, .5, .95)], "reach_no": [pick(RU, f) for f in (.05, .5, .95)]}


def base():
    return {**{k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}, "_foil_um": 13.0}


def extra(ex, p0, seed):
    pc = lambda x: f"{100 * x:.0f} %"
    L = ["## The same test in many homes",
         "4000 simulated homes per row, every assumption drawn over its range at once; 5 % leave soap on the sheet, 5 % miss the touch. "
         "\"Clear\": three rounds each; with a touch the strip swings over at least twice, and at least two times more often than without one.", "",
         "| arrangement | clear on the first go | clear after the help rows | with a touch: 2 or 3 of 3 | without: 0 or 1 of 3 |", "|---|---|---|---|---|"]
    for name, way in WAYS.items():
        h = homes(way)
        L.append(f"| {name} | {pc(h['first'])} | {pc(h['helped'])} | {pc(h['touch_yes'])} | {pc(h['no_touch_no'])} |")
    h = homes()
    L += ["", "Help rows: wipe the sheet with water and dry it, rub 60 strokes, smooth the foil, touch the foil again, hold the plate one finger nearer.",
          f"**How near** (5 %, middle, 95 % of homes): with a touch the strip swings over from {h['reach'][0]:.0f}, {h['reach'][1]:.0f}, {h['reach'][2]:.0f} mm; without from {h['reach_no'][0]:.0f}, {h['reach_no'][1]:.0f}, {h['reach_no'][2]:.0f} mm (5 = only when it almost touches, 60 = the model's limit).",
          f"**Charged lifts from one rubbing** (9–12, go further): 10 % of homes {h['lifts'][0]} or fewer, 1 in 4 {h['lifts'][1]} or fewer, middle {h['lifts'][2]}; 5 or more in {pc(h['lifts5'])} of homes, 10 or more in {pc(h['lifts10'])}.",
          f"**The tick:** {h['kv'][1]:.1f} kV in the middle home, at most {h['kv'][2]:.1f} kV; {h['mj'][0]:.2f} mJ, at most {h['mj'][1]:.2f} mJ in one spark.",
          "The effect is modelled, not bench-tested."]
    return L
