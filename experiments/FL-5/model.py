"""FL-5 expected-result model: one screw, two tilts (25 and 45 degrees), two results for each tilt.
Result 1: how many turns fill the 15 ml cup (the count starts when the first water falls in).
Result 2: is the spout (the lowest point of the screw's top rim, where water lets go) above flag H?

ONE ZERO FOR EVERY HEIGHT: the still water surface in the sink or bowl, filled to the stand's fill line.
Height of the place where the water lets go (the hanging drop), in mm above that zero:
  spout = L sin(t) - d - Rc cos(t) - drop_hang          t = tilt of the screw as it really sits
  d     = e - zs + s sin(t) - Ro cos(t)                 d = depth of the centre of the mouth (+ = under water)
  L screw length; Rc radius of the drip rim (it replaces the chute); Ro tube radius; s = distance along the screw from the
  mouth to the saddle; zs = height of the saddle's contact point (negative: it is under water); e = how much
  the water really stands above the fill line (filling error minus the drop in level during a try).
Simplification: in d, the tube touches the saddle at one sharp edge; CAD must confirm.
Points fixed to the stand (cup rim at x = 100 mm, flag H at x = 145 mm): height = z cos(lean) + x sin(lean) - e.
x is measured along the stand from the saddle, where the fill line is. The lean tips the stand and the screw together.
Where the water falls: x = L cos(t) + Rc sin(t) - Ro sin(t) - s cos(t); the cup is 40 mm long, centred at x = 100 mm.
Water per turn = geometric pocket x carry x mouth x speed. The pocket table is the static geometry check in
judges/logs/FL-5/stage1_draft/pocket.py, pocket(15.3, 4, 36, 1.7, tilt, -1.0, N=360): the most one turn can hold.
The carry, mouth and speed factors are assumed, not measured. Effect sizes are modelled, not bench-tested.
"""
import itertools
import math
import random

META = {"exp": "FL-5", "title": "Water Walks Uphill (two tilts, two results)",
        "response": "turns needed to fill the 15 ml cup to its rim, counted from the first water that falls in; and whether the spout is above flag H",
        "unit": "turns",
        "booklet_says": "25: fewer turns, spout below flag H. 45: more turns, spout above flag H. Numbers appear only in the grown-up's What to expect box"}

INPUTS = {
    "tilt_deg": {"value": 25.0, "unit": "°", "note": "25° with the block out, 45° with the block in"},
    "way": {"value": 1.0, "unit": "+1 or -1", "note": "+1 = arrow 2 (lifts water); -1 = arrow 1 (the planned failure)"},
    "L": {"value": 130.0, "unit": "mm", "note": "screw length, mouth to drip rim (the shaft for the crank is extra)"},
    "Ro": {"value": 16.5, "unit": "mm", "note": "outside radius of the tube (inside 15.3)"},
    "Ri": {"value": 14.9, "unit": "mm", "note": "inside radius of the tube"},
    "Rc": {"value": 19.5, "unit": "mm", "note": "radius of the drip rim at the top end"},
    "pitch": {"value": 36.0, "unit": "mm", "note": "one turn of the spiral along the screw"},
    "s": {"value": 8.0, "unit": "mm", "note": "mouth to saddle, along the screw"},
    "zs": {"value": -11.0, "unit": "mm above the water", "note": "saddle contact point (11 mm under water)"},
    "rim_mm": {"value": 22.0, "unit": "mm above the water", "note": "rim of the cup = the low tray's edge"},
    "x_rim": {"value": 100.0, "unit": "mm", "note": "cup centre, along the stand from the saddle"},
    "flag_mm": {"value": 50.0, "unit": "mm above the water", "note": "top edge of flag H = the high tray's edge"},
    "x_flag": {"value": 145.0, "unit": "mm", "note": "flag, past the cup and clear of the crank, along the stand from the saddle; at the spout's depth (stage 2A, cad/oracle.json x_flag_mm 145; set in the 16-page re-layout s2b2-r5-FL-5)"},
    "cup_len": {"value": 40.0, "unit": "mm", "note": "inside length of the cup, along the stand"},
    "cap_turns": {"value": 100.0, "unit": "turns", "note": "the booklet stops a try here and writes 100+"},
}
ASSUMPTIONS = {
    "carry": {"value": 0.5, "range": (0.25, 0.95), "unit": "share of the geometric pocket", "source": "assumed, not measured (the stopped draft used 0.25 to 0.75; the top end is raised here, so the fastest filling is covered too)"},
    "steep_rel": {"value": 1.0, "range": (0.75, 1.25), "unit": "× the carry, at 45° only", "source": "the carry may differ at the two tilts, and at 45° water falls further into the cup: assumed, not measured"},
    "turns_per_s": {"value": 1.0, "range": (0.5, 2.0), "unit": "turns per second", "source": "a child's turning speed: assumed, not measured"},
    "speed_loss": {"value": 0.1, "range": (0.0, 0.3), "unit": "share lost per extra turn per second above 0.5", "source": "sloshing at faster turning: assumed, not measured"},
    "fill_err_mm": {"value": 0.0, "range": (-3.0, 3.0), "unit": "mm of water above the fill line", "source": "how exactly a grown-up fills to the line: assumed, not measured"},
    "level_drop_mm": {"value": 0.3, "range": (0.0, 0.6), "unit": "mm", "source": "geometry: 15 ml in the cup plus about 15 ml in the screw, from a 260 × 200 mm bowl (52,000 mm²) at most; about 0.15 mm in a 500 × 400 mm sink. The cup is tipped back after each try"},
    "lean_deg": {"value": 0.0, "range": (-2.0, 2.0), "unit": "° (+ = the outlet end is higher)", "source": "slope of a sink floor: assumed, not measured"},
    "angle_err_deg": {"value": 0.0, "range": (-1.0, 1.0), "unit": "° (screw against stand)", "source": "printed seats and clearances: assumed, not measured"},
    "drop_hang_mm": {"value": 2.0, "range": (0.0, 4.0), "unit": "mm below the drip rim", "source": "a hanging drop before it falls: assumed, not measured"},
    "cup_ml": {"value": 15.0, "range": (14.0, 17.0), "unit": "ml", "source": "planned cup 40 × 23.5 × 16 mm inside (15.0 ml); water can bulge over the rim: assumed, not measured"},
}
NOISE = {"turns counted": {"sd": 1.0, "unit": "turns, plus 15 % of the count, plus 1.5 ml of cup-full error", "what": "start and stop up to about a turn late, uneven turning, and judging when the cup is full: assumed, not measured"},
         "spout against the flag": {"sd": 3.0, "unit": "mm", "what": "a child looking from the side: assumed, not measured"}}

POCKET = [(20, 7.26), (22, 6.54), (25, 5.55), (28, 4.73), (30, 4.29), (35, 3.37), (40, 2.53), (42, 2.16), (45, 1.55), (48, 1.06), (50, 0.80)]
D_FULL = {25: 6.6, 45: 10.0}    # mm: least depth of the mouth's centre that still fills a whole pocket (geometry)
ANGLES = ("lean_deg", "angle_err_deg")


def rad(a):
    return math.radians(a)


def real_tilt(p):
    return p["tilt_deg"] + p["lean_deg"] + p["angle_err_deg"]


def pocket(t):
    for (a, va), (b, vb) in zip(POCKET, POCKET[1:]):
        if a <= t <= b:
            return va + (vb - va) * (t - a) / (b - a)
    raise ValueError(t)


def e_mm(p):
    return p["fill_err_mm"] - p["level_drop_mm"]


def depth(p):
    t = rad(real_tilt(p))
    return e_mm(p) - p["zs"] + p["s"] * math.sin(t) - p["Ro"] * math.cos(t)


def spout(p):
    t = rad(real_tilt(p))
    return p["L"] * math.sin(t) - depth(p) - p["Rc"] * math.cos(t) - p["drop_hang_mm"]


def fixed(p, z, x):
    return z * math.cos(rad(p["lean_deg"])) + x * math.sin(rad(p["lean_deg"])) - e_mm(p)


def over_rim(p):
    return spout(p) - fixed(p, p["rim_mm"], p["x_rim"])


def over_flag(p):
    return spout(p) - fixed(p, p["flag_mm"], p["x_flag"])


def mouth_open(p):
    """mm of the mouth's height still above the water (must stay above 0, so that air gets in)."""
    return p["Ri"] * math.cos(rad(real_tilt(p))) - depth(p)


def in_cup(p):
    """mm between the place where the water falls and the nearer end of the cup (must stay above 0)."""
    t = rad(real_tilt(p))
    x = p["L"] * math.cos(t) + p["Rc"] * math.sin(t) - p["Ro"] * math.sin(t) - p["s"] * math.cos(t)
    x += (spout(p) - fixed(p, p["rim_mm"], p["x_rim"])) * math.sin(rad(p["lean_deg"]))   # it falls straight down, the stand leans
    return p["cup_len"] / 2 - abs(x - p["x_rim"])


def ml_per_turn(p):
    if p["way"] < 0 or over_rim(p) <= 0:
        return 0.0
    t = real_tilt(p)
    wet = p["Ri"] * math.cos(rad(t))
    full = D_FULL[25] if p["tilt_deg"] < 35 else D_FULL[45]
    mouth = max(0.0, min(1.0, (depth(p) + wet) / (full + wet)))
    rel = p["steep_rel"] if p["tilt_deg"] > 35 else 1.0
    speed = 1.0 - p["speed_loss"] * max(0.0, p["turns_per_s"] - 0.5)
    return pocket(t) * min(1.0, p["carry"] * rel) * mouth * speed


def turns(p):
    q = ml_per_turn(p)
    return p["cup_ml"] / q if q > 0 else math.inf


def noise(p):
    n = turns(p)  # not cut off at 100: the cut-off is applied to each simulated count
    return math.sqrt(1.0 + (0.15 * n) ** 2 + (1.5 / ml_per_turn(p)) ** 2)


def at(p, tilt, **k):
    return dict(p, tilt_deg=tilt, **k)


RESULTS = {
    "turns_25": ("25°: turns to fill the cup", lambda p: turns(at(p, 25.0)), "turns"),
    "turns_45": ("45°: turns to fill the cup", lambda p: turns(at(p, 45.0)), "turns"),
    "ml_25": ("25°: water per turn", lambda p: ml_per_turn(at(p, 25.0)), "ml"),
    "ml_45": ("45°: water per turn", lambda p: ml_per_turn(at(p, 45.0)), "ml"),
    "backwards": ("arrow 1 (planned failure), either tilt: water per turn", lambda p: max(ml_per_turn(at(p, 25.0, way=-1.0)), ml_per_turn(at(p, 45.0, way=-1.0))), "ml"),
    "spout_25": ("25°: spout above the water", lambda p: spout(at(p, 25.0)), "mm"),
    "spout_45": ("45°: spout above the water", lambda p: spout(at(p, 45.0)), "mm"),
    "rim": ("cup rim (low tray) above the water", lambda p: fixed(p, p["rim_mm"], p["x_rim"]), "mm"),
    "flag": ("flag H (high tray) above the water", lambda p: fixed(p, p["flag_mm"], p["x_flag"]), "mm"),
    "rim_25": ("25°: spout above the cup rim", lambda p: over_rim(at(p, 25.0)), "mm"),
    "rim_45": ("45°: spout above the cup rim", lambda p: over_rim(at(p, 45.0)), "mm"),
    "flag_25": ("25°: spout above flag H (minus = below)", lambda p: over_flag(at(p, 25.0)), "mm"),
    "flag_45": ("45°: spout above flag H", lambda p: over_flag(at(p, 45.0)), "mm"),
    "mouth_25": ("25°: part of the mouth above the water", lambda p: mouth_open(at(p, 25.0)), "mm"),
    "mouth_45": ("45°: part of the mouth above the water", lambda p: mouth_open(at(p, 45.0)), "mm"),
    "depth_25": ("25°: centre of the mouth under the water (minus = above)", lambda p: depth(at(p, 25.0)), "mm"),
    "depth_45": ("45°: centre of the mouth under the water", lambda p: depth(at(p, 45.0)), "mm"),
}


def corners(p0, names):
    for vals in itertools.product(*[ASSUMPTIONS[n]["range"] for n in names]):
        yield dict(p0, **dict(zip(names, vals)))


def compare(p, tries, seed, n=3000):
    """Difference in turns (45 minus 25) for one family: mean, sd, and how often the family's own result is wrong or equal.
    tries = 1 (one count), 2 (the two counts added, shown here as their mean), 3 (the middle value). Counts stop at 100."""
    rng = random.Random(seed)
    a, b = at(p, 25.0), at(p, 45.0)
    cap = p["cap_turns"]

    def family(q):
        v = sorted(min(cap, max(0.0, rng.gauss(turns(q), noise(q)))) for _ in range(tries))
        return (sum(v) / 2 if tries == 2 else v[tries // 2]), v[0], v[-1]
    d, unsure = [], 0
    for _ in range(n):
        x, y = family(a), family(b)
        d.append(y[0] - x[0])
        unsure += x[2] >= y[1]      # a try at 25 needed as many turns as a try at 45, or more: "Not sure yet"
    m = sum(d) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in d) / (n - 1))
    return m, sd, 100.0 * sum(v <= 0 for v in d) / n, 100.0 * unsure / n


def extra(ex, p0, seed):
    f = ex.fmt
    L = ["## Result 1: does the child see that 25° fills the cup in fewer turns?", "",
         "Difference = turns at 45° minus turns at 25°; each count stops at 100. The two columns with turn counts are the model's counts before noise and before that cut-off. Noise = the spread of that difference for one family "
         "(3000 simulated families). One assumption at a time, then all of them at once."]
    flow = list(ASSUMPTIONS)
    for tries, label in ((1, "One try at each tilt (for comparison; the booklet does not use it)"), (2, "6–8: two tries at each tilt, the two counts added (the table shows half of the sum)"), (3, "9–12: three tries at each tilt, the middle value of each")):
        L += ["", f"### {label}", "", "| case | 25° (turns) | 45° (turns) | difference | noise | ratio | verdict | wrong or equal | says \"Not sure yet\" |", "|---|---|---|---|---|---|---|---|---|"]
        cases = [("nominal", p0)] + [(f"{k} {tag} ({f(v)})", dict(p0, **{k: v})) for k in flow
                                     for tag, v in zip(("low", "high"), ASSUMPTIONS[k]["range"])]
        worst = None
        for tag, p in cases:
            d, sd, bad, uns = compare(p, tries, seed)
            r, v = ex.observable(d, sd)
            L.append(f"| {tag} | {turns(at(p, 25.0)):.1f} | {turns(at(p, 45.0)):.1f} | {d:.1f} | {sd:.1f} | {r:.1f} | {v} | {bad:.1f} % | {uns:.1f} % |")
            if worst is None or r < worst[0]:
                worst = (r, v, tag)
        # every combination of range ends (1024) is simulated: 300 families each, then the 20 lowest again with 3000
        allc = list(corners(p0, flow))

        def ratio(p, n):
            d, sd, _, _ = compare(p, tries, seed, n)
            return ex.observable(d, sd)[0]
        low = sorted(range(len(allc)), key=lambda i: ratio(allc[i], 300))[:20]
        pw = allc[min(low, key=lambda i: ratio(allc[i], 3000))]
        d, sd, bad, uns = compare(pw, tries, seed)
        r, v = ex.observable(d, sd)
        L.append(f"| all assumptions at their worst together | {turns(at(pw, 25.0)):.1f} | {turns(at(pw, 45.0)):.1f} | {d:.1f} | {sd:.1f} | {r:.1f} | {v} | {bad:.1f} % | {uns:.1f} % |")
        L += ["", f"**Worst with one assumption at a time:** ratio {worst[0]:.1f}, {worst[1]} (at {worst[2]}). "
              f"**Worst with all {len(allc)} combinations of range ends:** ratio {r:.1f}, {v} ("
              + ", ".join(f"{k} {f(pw[k])}" for k in flow) + ")."]
    L += ["", "**Turn counts over all combinations of range ends:** 25°: "
          f"{min(turns(at(p, 25.0)) for p in allc):.1f} to {max(turns(at(p, 25.0)) for p in allc):.1f}; 45°: "
          f"{min(turns(at(p, 45.0)) for p in allc):.1f} to {max(turns(at(p, 45.0)) for p in allc):.1f} turns."]
    L += ["", "## Result 2: heights and margins (zero = the still water surface)", "",
          "Lowest and highest over every combination of range ends of the five height assumptions (filling, level drop, lean, "
          "seat angle, hanging drop). The cup and the flag are fixed to the stand, so they move with it.", "",
          "| quantity | lowest (mm) | nominal (mm) | highest (mm) | design says | margin at the worst end (mm) | verdict |", "|---|---|---|---|---|---|---|"]
    geo = list(corners(p0, ["fill_err_mm", "level_drop_mm", "lean_deg", "angle_err_deg", "drop_hang_mm"]))
    rows = [("spout above the water", 25.0, spout, None), ("spout above the water", 45.0, spout, None),
            ("spout above the cup rim", 25.0, over_rim, 1), ("spout above the cup rim", 45.0, over_rim, 1),
            ("spout above flag H", 25.0, over_flag, -1), ("spout above flag H", 45.0, over_flag, 1),
            ("water falls inside the cup's end", 25.0, in_cup, 1), ("water falls inside the cup's end", 45.0, in_cup, 1),
            ("part of the mouth above the water", 25.0, mouth_open, 1), ("part of the mouth above the water", 45.0, mouth_open, 1)]
    for name, tilt, fn, sign in rows:
        v = [fn(at(p, tilt)) for p in geo]
        nom = fn(at(p0, tilt))
        if sign is None:
            says, mar, ver = "–", "–", "–"
        else:
            m = min(v) if sign > 0 else -max(v)
            says = ("inside" if fn is in_cup else "above") if sign > 0 else "below"
            mar = f"{m:.1f}"
            ver = "OK" if m > 0 else "FAILS"
            if fn is over_flag:
                r, w = ex.observable(m, NOISE["spout against the flag"]["sd"])
                ver += f"; seen by eye: ratio {r:.1f}, {w}"
        L.append(f"| {tilt:.0f}°: {name} | {min(v):.1f} | {nom:.1f} | {max(v):.1f} | {says} | {mar} | {ver} |")
    for name, z, x in (("cup rim above the water", p0["rim_mm"], p0["x_rim"]), ("flag H above the water", p0["flag_mm"], p0["x_flag"])):
        v = [fixed(p, z, x) for p in geo]
        L.append(f"| {name} | {min(v):.1f} | {fixed(p0, z, x):.1f} | {max(v):.1f} | above | {min(v):.1f} | {'OK' if min(v) > 0 else 'FAILS'} |")
    for name, z in (("cup rim (low tray), fixed at its nominal height above the water", "rim_mm"), ("flag H (high tray), fixed at its nominal height above the water", "flag_mm")):
        L.append("")
        lo25, hi25 = min(spout(at(p, 25.0)) for p in geo), max(spout(at(p, 25.0)) for p in geo)
        lo45 = min(spout(at(p, 45.0)) for p in geo)
        if z == "rim_mm":
            L.append(f"**Harder check, {name} ({f(p0[z])} mm):** 25° clears it by {lo25 - p0[z]:.1f} mm at worst, 45° by {lo45 - p0[z]:.1f} mm.")
        else:
            L.append(f"**Harder check, {name} ({f(p0[z])} mm):** 25° stays at least {p0[z] - hi25:.1f} mm below it, 45° clears it by at least {lo45 - p0[z]:.1f} mm.")
    return L
