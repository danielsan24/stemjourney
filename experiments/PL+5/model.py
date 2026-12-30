"""PL+5 expected-result model: how many turns a hand-held cup rotor makes in 10 seconds (card).
Read by tools/expect.py and by cad/pl_plus_5.py, which asserts that INPUTS equal the CAD solids. Standard library only.

Every cup is a flat mouth that meets the air at the wind's speed minus its own. The air pushes C_open x 1/2 rho A v x v_n on a cup
whose open side meets it and C_back on one whose pointed back meets it. The push of all four cups, averaged over one turn, minus the
rub of the tip gives the spin: I dw/dt = T(V, w) - T_rub. So the start from rest, the slow run-up of a printed rotor (its weight) and
the wind it needs to start at all come out of one equation. A handle that leans more than the hole allows adds the rub of the hub on
the neck.
homes() draws every assumption at once and follows the card: wait 20 seconds, count for 10 seconds, sheltered place and open place.
"""
import math
import random

META = {
    "exp": "PL+5", "title": "Count the Wind",
    "response": "turns of the marked cup in 10 seconds, after 20 seconds of waiting", "unit": "turns",
    "booklet_says": "The pointed backs always go first. On a day when leaves and small twigs keep moving, about 2 to 15 turns in "
                    "10 seconds in the open, and 0 to 3 close behind a wall.",
}
INPUTS = {   # from the CAD (asserted by cad/pl_plus_5.py)
    "mass_g": {"value": 37.25, "unit": "g", "note": "rotor, solid walls"},
    "inertia": {"value": 89446.0, "unit": "g mm2", "note": "rotor round its upright axis"},
    "area": {"value": 1560.0, "unit": "mm2", "note": "open mouth of one cup"},
    "radius": {"value": 54.0, "unit": "mm", "note": "axis to the middle of a mouth"},
    "lean_free": {"value": 10.6, "unit": "deg", "note": "the handle may lean this far before the hub touches the neck (worst print)"},
    "below": {"value": 13.4, "unit": "mm", "note": "centre of mass below the tip"},
    "seat": {"value": 41.0, "unit": "mm", "note": "depth of the hole"},
    "neck": {"value": 4.5, "unit": "mm", "note": "radius of the neck"},
    "wait": {"value": 20.0, "unit": "s", "note": "waiting before the count"},
    "count": {"value": 10.0, "unit": "s", "note": "the count"},
    "rho": {"value": 1.2, "unit": "kg/m3", "note": "air"},
}
ASSUMPTIONS = {
    "wind10": {"value": 4.4, "range": (3.4, 5.4), "unit": "m/s", "source": "wind in the weather report's sense (10 m up) on a day when leaves and small twigs keep moving, Beaufort 3"},
    "rough": {"value": 0.1, "range": (0.03, 0.3), "unit": "m", "source": "how rough the ground is (lawn to gardens): sets how much slower the wind is at a child's height; assumed, not measured"},
    "hand_h": {"value": 1.2, "range": (0.9, 1.5), "unit": "m", "source": "height of the rotor above the ground; assumed"},
    "shelter": {"value": 0.3, "range": (0.1, 0.5), "unit": "-", "source": "wind close behind a wall or thick hedge, as a share of the wind in the open; assumed, not measured"},
    "gust": {"value": 1.0, "range": (0.8, 1.2), "unit": "-", "source": "the wind of these 30 seconds against the usual wind of that place; assumed"},
    "c_open": {"value": 1.2, "range": (1.0, 1.4), "unit": "-", "source": "push number of the open side, with some shadow of one cup on the next; assumed, not measured"},
    "c_back": {"value": 0.52, "range": (0.42, 0.65), "unit": "-", "source": "push number of the pointed back; assumed, not measured"},
    "mu": {"value": 0.2, "range": (0.12, 0.28), "unit": "-", "source": "rub of PLA on PLA with pencil lead on the nib; assumed, not measured"},
    "r_tip": {"value": 0.55, "range": (0.25, 0.9), "unit": "mm", "source": "how far from the axis the printed nib really rubs (its top layer is a small rough spot); assumed, not measured"},
    "weight": {"value": 1.0, "range": (0.9, 1.1), "unit": "-", "source": "rotor's weight against the plan (printer), with the paper strip; assumed"},
    "lean": {"value": 5.0, "range": (0.0, 15.0), "unit": "deg", "source": "how far the child's hand leans the handle; assumed"},
}
NOISE = {"count of the marked cup": {"sd": 0.7, "unit": "turns", "what": "start and stop of the 10 seconds, a turn cut in half or missed: assumed, not measured"}}
G = 9.81
PHASES = [math.radians(7.5 + 15 * k) for k in range(6)]
COS = [math.cos(p + q * math.pi / 2) for p in PHASES for q in range(4)]
SIN2 = [1 - c * c for c in COS]


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def push(p, V, w):
    """N m, averaged over a turn; w > 0: the pointed backs go first"""
    R = p["radius"] / 1000
    k = 0.5 * p["rho"] * p["area"] * 1e-6 * R / len(PHASES)
    t, u = 0.0, w * R
    for c, s2 in zip(COS, SIN2):
        n = V * c - u
        t += (p["c_open"] if n > 0 else p["c_back"]) * n * math.sqrt(n * n + V * V * s2)
    return k * t


def rub(p):
    m = p["mass_g"] / 1000 * p["weight"]
    t = p["mu"] * m * G * p["r_tip"] / 1000
    over = p["lean"] - p["lean_free"]
    if over > 0:     # the hub leans on the neck: side force from the weight that hangs askew
        t += p["mu"] * m * G * p["below"] / p["seat"] * math.sin(math.radians(over)) * p["neck"] / 1000
    return t


def turns(p, V, wait=None, w0=0.0, dt=0.1):
    """turns in the counting time after the wait"""
    I, tr = p["inertia"] * p["weight"] * 1e-9, rub(p)
    n0, n1 = int(round((p["wait"] if wait is None else wait) / dt)), int(round(p["count"] / dt))
    w, a = w0, 0.0
    for i in range(n0 + n1):
        q = push(p, V, w)
        w = 0.0 if (w <= 0 and q <= tr) else max(0.0, w + (q - tr) / I * dt)
        if i >= n0:
            a += w * dt
    return a / (2 * math.pi)


def coast(p, w0=2 * math.pi, dt=0.1):
    """seconds the rotor runs on in still air after a gentle push (one turn a second)"""
    I, tr, w, t = p["inertia"] * p["weight"] * 1e-9, rub(p), w0, 0.0
    while w > 0 and t < 120:
        w += (push(p, 0.0, w) - tr) / I * dt
        t += dt
    return t


def wind_at(p, h):
    """wind at height h, from the 10 m wind over ground of this roughness"""
    return p["wind10"] * math.log(max(h, 1.3 * p["rough"]) / p["rough"]) / math.log(10 / p["rough"])


def V_open(p):
    return wind_at(p, p["hand_h"]) * p["gust"]


def starts_at(p):
    """wind that just turns the rotor from rest, m/s"""
    lo, hi = 0.0, 10.0
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if push(p, m, 0) > rub(p) else (m, hi)
    return hi


RESULTS = {
    "open": ("turns in 10 s in the open", lambda p: turns(p, V_open(p)), "turns"),
    "wall": ("turns in 10 s close behind a wall", lambda p: turns(p, V_open(p) * p["shelter"]), "turns"),
    "difference": ("open minus wall", lambda p: turns(p, V_open(p)) - turns(p, V_open(p) * p["shelter"]), "turns"),
    "walk": ("no wind: turns in 10 s on a quick walk, 1.7 m/s, after 10 s", lambda p: turns(p, 1.7, wait=10), "turns"),
    "starts": ("wind that starts the rotor", starts_at, "m/s"),
    "coast": ("runs on after a gentle push, one turn a second, indoors", coast, "s"),
}
# arrangements: what changes against INPUTS and ASSUMPTIONS
WAYS = {
    "this card: one-piece rotor, 4 pointed cups, walls 1.2 mm straight through": {},
    "the same without pencil lead on the nib": {"mu": (0.15, 0.35)},
    "the same with thinner walls, 0.87 mm straight through (an earlier version)": {"mass_g": 30.0, "inertia": 65058.0, "below": 15.0},
    "prepared design: 4 clipped cups 45 mm across, 1.2 mm walls, cone tip in a narrow hole": {
        "mass_g": 33.0, "inertia": 88000.0, "area": 1590.0, "radius": 57.5, "lean_free": 3.0, "mu": (0.15, 0.35), "seat": 22.0, "neck": 4.0},
    "this card on any day with a light breeze (leaves just move)": {"wind10": (1.6, 3.4)},
}


def draw(rng, over=None):
    p = base()
    for k, v in ASSUMPTIONS.items():
        p[k] = rng.uniform(*v["range"])
    for k, v in (over or {}).items():
        p[k] = rng.uniform(*v) if isinstance(v, tuple) else v
    return p


COAST_OK = 5.0      # the grown-up's spin check indoors: after a gentle push the rotor runs on at least this long


def homes(way=None, n=2000, seed=20261229):
    """share of n simulated homes that see the results"""
    rng, sd = random.Random(seed), list(NOISE.values())[0]["sd"]
    o, w, k, hi, lo, cs = [], [], [], [], [], []
    way_ok = diff_ok = walk_ok = low = 0
    for _ in range(n):
        p = draw(rng, WAYS[way] if way else None)
        cs.append(coast(dict(p, lean=0.0)))
        # each place has its own gust and its own lean of the hand
        q = dict(p, gust=rng.uniform(*ASSUMPTIONS["gust"]["range"]), lean=rng.uniform(*ASSUMPTIONS["lean"]["range"]))
        a, b = turns(p, V_open(p)), turns(q, V_open(q) * q["shelter"])
        c = turns(p, rng.uniform(1.4, 2.0), wait=10)
        ca, cb = max(0, round(a + rng.gauss(0, sd))), max(0, round(b + (rng.gauss(0, sd) if b > 0 else 0)))
        way_ok += a >= 2
        diff_ok += ca - cb >= 3
        low += ca - cb < 1
        walk_ok += c >= 2
        o.append(a); w.append(b); k.append(c)
        # 9-12: at the knee and over the head, in the open, three counts each, middle one
        m3 = lambda h: sorted(turns(p, wind_at(p, h) * rng.uniform(0.85, 1.15)) + rng.gauss(0, sd) for _ in range(3))[1]
        if way is None:
            hi.append(m3(1.8)); lo.append(max(0.0, m3(0.4)))
    f = lambda x, s: sorted(x)[int(s * (len(x) - 1))]
    out = {"direction_seen": way_ok / n, "open_beats_wall_by_3": diff_ok / n, "no_difference": low / n, "walk_turns": walk_ok / n, "spin_check_ok": sum(c >= COAST_OK for c in cs) / n, "coast": [f(cs, .05), f(cs, .5), f(cs, .95)],
           "open": [f(o, .05), f(o, .5), f(o, .95)], "wall": [f(w, .05), f(w, .5), f(w, .95)], "walk": [f(k, .05), f(k, .5), f(k, .95)]}
    if way is None:
        out["high_beats_low_by_2"] = sum(x - y >= 2 for x, y in zip(hi, lo)) / n
        out["high"], out["low"] = [f(hi, .05), f(hi, .5), f(hi, .95)], [f(lo, .05), f(lo, .5), f(lo, .95)]
    return out


def extra(ex, p0, seed):
    sd = list(NOISE.values())[0]["sd"]
    d = RESULTS["difference"][1](p0)
    r, v = ex.observable(d, sd * math.sqrt(2))
    r2, v2 = ex.observable(RESULTS["walk"][1](p0), sd)
    L = ["## What the child can see", "", "| what | nominal | ratio to the error of the count | verdict |", "|---|---|---|---|",
         f"| open place minus sheltered place | {d:.1f} turns | {r:.1f} | {v} |",
         f"| which side goes first, on a quick walk without wind | {RESULTS['walk'][1](p0):.1f} turns | {r2:.1f} | {v2} |",
         "", "## Simulated homes (2000 each, every assumption varied at once)", "",
         "| arrangement | the rotor turns in the open, so the way round is seen | open beats wall by 3 turns or more | turns on a quick walk without wind | open, 9 of 10 homes |",
         "|---|---|---|---|---|"]
    for w in WAYS:
        h = homes(None if w.startswith("this card: ") else w)
        L.append(f"| {w} | {100 * h['direction_seen']:.0f} % | {100 * h['open_beats_wall_by_3']:.0f} % | {100 * h['walk_turns']:.0f} % | {h['open'][0]:.0f} to {h['open'][2]:.0f} turns |")
    a = homes()
    L += ["", f"The spin check of the day before (a gentle push, about one turn a second, indoors): the rotor runs on for {a['coast'][0]:.0f} to {a['coast'][2]:.0f} s in 9 of 10 homes; {100 * a['spin_check_ok']:.0f} % reach {COAST_OK:.0f} s.",
          "", f"Close behind a wall: {a['wall'][0]:.0f} to {a['wall'][2]:.0f} turns. Quick walk without wind (1.4 to 2.0 m/s, count after 10 s): {a['walk'][0]:.0f} to {a['walk'][2]:.0f} turns.",
          "", f"9-12, over the head (1.8 m) against knee height (0.4 m), middle of three counts: {a['high'][1]:.0f} against {a['low'][1]:.0f} turns; two turns or more apart in {100 * a['high_beats_low_by_2']:.0f} % of homes.",
          "", "The effect is modelled, not bench-tested."]
    return L
