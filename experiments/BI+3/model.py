"""BI+3 expected-result model: how many of six woodlice are in the damp room after 4, 8 and 12 minutes (card).
Read by tools/expect.py and by cad/bi_plus_3.py, which asserts that INPUTS equal the CAD. Standard library only.

Each animal either walks or rests, in the damp or in the dry room. A walking animal reaches the other room at the rate
speed / (pi x room length). Woodlice do not steer to the damp: they walk more where it is dry and stop more where it is damp.
In the damp room they stop `pull` times as readily, and start again `pull` times less readily, as in the dry room. A resting
animal makes others stop beside it. Lifting the lid sets some of the resting ones walking again.
`pull` shrinks when the dry room's air gets damp too: air() works out how far the damp spreads, with and without air slots.
homes() draws every assumption at once, for one arrangement (WAYS). The spread between two runs in one home is chance alone.
"""
import math
import random

META = {
    "exp": "BI+3", "title": "Damp or Dry? A Minibeast Choice",
    "response": "woodlice in the damp room, out of six, 12 minutes after they were let in", "unit": "woodlice",
    "booklet_says": "Usually 4, 5 or 6 of the six are in the damp room at the last count. In some homes it is 3 or fewer: the "
                    "second run, with the damp room at the other end, is added up.",
}
INPUTS = {   # from the CAD (asserted by cad/bi_plus_3.py)
    "room_len": {"value": 57.9, "unit": "mm", "note": "one room, from the bar to the end wall"},
    "room_w": {"value": 59.8, "unit": "mm", "note": "inside width"},
    "room_h": {"value": 18.0, "unit": "mm", "note": "from the paper towel to the lid"},
    "slots": {"value": 19, "unit": "-", "note": "air slots in each room"},
    "slot_area": {"value": 8.0, "unit": "mm2", "note": "one slot, 1 mm x 8 mm"},
    "slot_len": {"value": 1.6, "unit": "mm", "note": "wall thickness"},
    "animals": {"value": 6, "unit": "-", "note": "never more"},
}
A = "assumed, not measured"
ASSUMPTIONS = {
    "speed": {"value": 7.0, "range": (3.0, 12.0), "unit": "mm/s", "source": f"walking speed with short pauses, slower when cool; {A}"},
    "rest": {"value": 80.0, "range": (30.0, 180.0), "unit": "s", "source": f"walking time before a lone animal stops in the damp room; {A}"},
    "stay": {"value": 180.0, "range": (80.0, 400.0), "unit": "s", "source": f"how long a lone animal then stays in the damp room; {A}"},
    "pull": {"value": 2.8, "range": (1.5, 4.5), "unit": "x", "source": f"how much more readily they stop on damp than on dry, at full contrast; 1.5 stands for animals fresh from wet soil; {A}; set so that the model stays below the one published result found (about 93 % on the damp side, mean of 50 trials with more animals and more time, weirdscience.eu)"},
    "crowd": {"value": 0.25, "range": (0.0, 0.6), "unit": "-", "source": f"how much each resting neighbour adds to stopping and staying; {A}"},
    "startle": {"value": 0.25, "range": (0.05, 0.5), "unit": "-", "source": f"share of the resting ones that walk again when the lid is lifted; {A}"},
    "air_cue": {"value": 0.5, "range": (0.2, 0.9), "unit": "-", "source": f"part of the pull that comes from the air; the rest from the paper underfoot; {A}"},
    "outside": {"value": 0.6, "range": (0.4, 0.85), "unit": "-", "source": f"relative humidity outdoors in the shade; {A}"},
    "first_damp": {"value": 0.5, "range": (0.3, 0.7), "unit": "-", "source": f"share that lands on the damp side of the bar; {A}"},
}
NOISE = {"one animal counted in the wrong room": {"sd": 0.4, "unit": "woodlice", "what": "one on the bar or moving during the count; " + A}}
COUNTS = (4, 8, 12)     # minutes

# arrangements: what changes against the card
WAYS = {
    "clamped towels, air slots, lid on, count at 4, 8, 12 min (the card)": {},
    "the same without air slots": {"slots": (0, 0)},
    "no lid: both rooms bright": {"bright": (0.3, 0.6)},
    "towels lying loose: the dry one makes a hiding place": {"hide": (1.5, 4.0)},
}


def air(p):
    """how damp the dry room's air is on average: 0 = as outdoors, 1 = as over the damp towel. Diffusion along the room, out through its slots"""
    if p["slots"] < 1:
        return 1.0
    k = p["slots"] * p["slot_area"] / (p["slot_len"] + math.sqrt(p["slot_area"]))    # mm; the root: air crowding at both ends of a slot
    lam = math.sqrt(p["room_w"] * p["room_h"] * p["room_len"] / k)
    x = p["room_len"] / lam
    return math.tanh(x) / x


def pull_now(p):
    cue = (1 - p["air_cue"]) + p["air_cue"] * (1 - air(p)) * min(1.0, (1 - p["outside"]) / 0.5)
    return 1 + (p["pull"] - 1) * cue


def run(p, rng, counts=COUNTS):
    """one session; returns the number in the damp room at each count"""
    n, R, bright, hide, c = int(p["animals"]), pull_now(p), p.get("bright", 1.0), p.get("hide", 1.0), p["crowd"]
    cross = p["speed"] / (math.pi * p["room_len"])
    stop = (bright * hide / (p["rest"] * R), bright / p["rest"])                       # dry, damp
    start = (R / (p["stay"] * hide * bright), 1 / (p["stay"] * bright))
    walk = [0, 0]
    for _ in range(n):
        walk[rng.random() < p["first_damp"]] += 1
    still, t, out = [0, 0], 0.0, []
    for m in counts:
        while True:
            r = [walk[0] * cross, walk[1] * cross] + [walk[i] * stop[i] * (1 + c * still[i]) for i in (0, 1)] \
                + [still[i] * start[i] / (1 + c * max(0, still[i] - 1)) for i in (0, 1)]
            dt = rng.expovariate(sum(r))
            if t + dt > 60 * m:
                t = 60.0 * m
                break
            t += dt
            k = rng.choices(range(6), r)[0]
            i = k % 2
            if k < 2:
                walk[i] -= 1; walk[1 - i] += 1
            elif k < 4:
                walk[i] -= 1; still[i] += 1
            else:
                still[i] -= 1; walk[i] += 1
        out.append(walk[1] + still[1])
        for i in (0, 1):
            up = sum(rng.random() < p["startle"] for _ in range(still[i]))
            still[i] -= up; walk[i] += up
    return out


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def mean_count(p, minute, n=1500):
    rng = random.Random(3)
    return sum(run(p, rng, (minute,))[0] for _ in range(n)) / n


RESULTS = {"pull": ("how much more readily they stop on damp, in the pod", pull_now, "x"),
           "air": ("dampness of the dry room's air (0 as outdoors, 1 as over the damp towel)", air, "-")}


def homes(way=None, n=6000, seed=20261229, animals=6, counts=COUNTS, **fixed):
    rng, p0, over = random.Random(seed), base(), dict(WAYS[way] if way else {})
    o = dict(last=[], total=[], both=[], first=[])
    for _ in range(n):
        p = dict(p0, animals=animals)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        for k, r in over.items():
            p[k] = rng.uniform(*r)
        p.update(fixed)
        a, b = run(p, rng, counts), run(p, rng, counts)
        o["first"].append(a[0]); o["last"].append(a[-1]); o["total"].append(sum(a)); o["both"].append(a[-1] + b[-1])
        o.setdefault("both_total", []).append(sum(a) + sum(b))
    half = {"first": animals / 2, "last": animals / 2, "total": len(counts) * animals / 2, "both": animals, "both_total": len(counts) * animals}
    return {**{k: {"more": sum(x > half[k] for x in v) / n, "tie": sum(x == half[k] for x in v) / n, "less": sum(x < half[k] for x in v) / n,
                   "mean": sum(v) / n, "p05": sorted(v)[int(.05 * n)], "p95": sorted(v)[int(.95 * n)]} for k, v in o.items()},
            "dist_last": [sum(x == i for x in o["last"]) / n for i in range(animals + 1)]}


ROWS = (("last", "last count, one run"), ("total", "three counts added, one run"), ("both", "last counts of two runs added"), ("both_total", "all counts of two runs added"))


def extra(ex, p0, seed):
    L = ["## Simulated homes (6000 each, every assumption varied at once)", "",
         "Share of homes that see more woodlice in the damp room (in brackets: a tie).", "",
         "| arrangement | " + " | ".join(t for _, t in ROWS) + " |", "|---|" + "---|" * len(ROWS)]
    f = lambda d: f"{100 * d['more']:.0f} % ({100 * d['tie']:.0f} %)"
    for w in WAYS:
        h = homes(w)
        L.append(f"| {w} | " + " | ".join(f(h[k]) for k, _ in ROWS) + " |")
    h = homes(counts=(1,))
    L.append(f"| the card's pod, but only one count after 1 minute | {f(h['last'])} | - | {f(h['both'])} | - |")
    for a in (4, 5):
        h = homes(animals=a)
        L.append(f"| the card with only {a} woodlice | " + " | ".join(f(h[k]) for k, _ in ROWS) + " |")
    h = homes(pull=1.0, first_damp=0.5)
    L.append("| check: animals that do not care | " + " | ".join(f(h[k]) for k, _ in ROWS) + " |")
    h = homes()
    L += ["", "Number in the damp room at the last count, share of homes: " + ", ".join(f"{i}: {100 * x:.0f} %" for i, x in enumerate(h["dist_last"])) + ".",
          "", "The effect is modelled, not bench-tested. The numbers rest on assumed animal behaviour: a bench run with real woodlice decides."]
    return L
