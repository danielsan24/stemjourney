"""MS+3 expected-result model: how far a hanging chain of thin rubber bands stretches per 40 ml load of water.
Read by tools/expect.py. Sizes: experiments/MS+3/cad/ms_plus_3.py. Stiffness: the assumption of experiments/AC-2/model.py.

Physics. Each band is a closed loop, two strands side by side: rubber area A = 2 x width x thickness. Rubber in simple
tension (neo-Hookean): pull / A = (E / 3) (s - 1 / s^2), s = stretched length / rest length. For small pulls this is a
straight line; for larger pulls the rubber gives a little more per gram. Bands joined end to end all carry the same pull.
"""
G0 = 9.81e-3  # N per gram

META = {
    "exp": "MS+3", "title": "The Stretchy Weighing Scale",
    "response": "how far the pointer has moved down from mark 0",
    "unit": "mm",
    "booklet_says": "4 loads of water pull the pointer about twice as far down as 2 loads, often a little more; "
                    "the grown-up's trial: from the empty pot to 4 loads the pointer drops at least 25 mm.",
}

INPUTS = {
    "load_g": {"value": 40.0, "unit": "g", "note": "one load = 40 ml of water = two full 20 ml syringes"},
    "pointer_g": {"value": 3.0, "unit": "g", "note": "pointer and string (CAD, rounded)"},
    "strip_end": {"value": 267.0, "unit": "mm", "note": "end of the A4 paper strip below the hanger's top: 297 - 30 mm flap (CAD)"},
    "seat_to_tip": {"value": 25.0, "unit": "mm", "note": "band's seat in the pointer to the pointer's tips (CAD)"},
}

ASSUMPTIONS = {
    "bands": {"value": 2, "range": (2, 2), "unit": "bands", "source": "the card starts with 2; the grown-up's trial changes it to 3 or 1"},
    "E": {"value": 1.5, "range": (1.0, 3.0), "unit": "MPa", "source": "stiffness of household bands, as in AC-2/model.py: assumed, not measured"},
    "width": {"value": 1.5, "range": (1.0, 2.0), "unit": "mm", "source": "the card asks for thin bands, 1 to 2 mm wide"},
    "thick": {"value": 1.0, "range": (0.8, 1.1), "unit": "mm", "source": "assumed, not measured"},
    "flat": {"value": 70.0, "range": (50.0, 90.0), "unit": "mm", "source": "band laid flat, the card asks for 5 to 9 cm"},
    "joint": {"value": 8.0, "range": (4.0, 12.0), "unit": "mm", "source": "length lost where two bands are looped together: assumed"},
    "pot_g": {"value": 12.0, "range": (6.0, 20.0), "unit": "g", "source": "empty 250 to 500 ml yoghurt pot: assumed"},
}

NOISE = {
    "mark": {"sd": 1.0, "unit": "mm", "what": "one mark drawn at the pointer's tip, 9 mm in front of the paper: assumed, not measured"},
    "memory": {"sd": 0.04, "unit": "share of the stretch", "what": "the band does not spring back all the way, and creeps: assumed, not measured"},
}


def ratio_s(q):
    """s with s - 1/s^2 = q"""
    s = 1.0
    for _ in range(40):
        s -= (s - 1 / s ** 2 - q) / (1 + 2 / s ** 3)
    return s


def chain(p, loads):
    """length of the hanging chain, from the hanger's top to the pointer's band seat"""
    pull = (p["pointer_g"] + p["pot_g"] + loads * p["load_g"]) * G0
    rest = p["bands"] * p["flat"] - (p["bands"] - 1) * p["joint"]
    return rest * ratio_s(pull / (2 * p["width"] * p["thick"]) / (p["E"] / 3))


def drop(p, loads):
    return chain(p, loads) - chain(p, 0)


def tip(p, loads):
    return chain(p, loads) + p["seat_to_tip"]


def trial(p, need=25.0, spare=20.0):
    """the grown-up's trial: 2 bands; a drop under 25 mm -> add a third; too near the paper's end -> take one off"""
    for n in (2, 3, 1):
        q = dict(p, bands=n)
        if drop(q, 4) >= need and tip(q, 4) <= p["strip_end"] - spare:
            return n
    return 0


RESULTS = {
    "drop_1": ("pointer below 0, 1 load (40 g)", lambda p: drop(p, 1), "mm"),
    "drop_2": ("2 loads (80 g)", lambda p: drop(p, 2), "mm"),
    "drop_3": ("3 loads (120 g)", lambda p: drop(p, 3), "mm"),
    "drop_4": ("4 loads (160 g)", lambda p: drop(p, 4), "mm"),
    "ratio_4_2": ("drop with 4 loads ÷ drop with 2 loads", lambda p: drop(p, 4) / drop(p, 2), "times"),
    "tip_0": ("pointer tips below the hanger's top, empty pot", lambda p: tip(p, 0), "mm"),
}


def homes(p0, seed, n=5000):
    import random
    rng, out, bad = random.Random(seed), [], 0
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            if k != "bands":
                p[k] = rng.uniform(*a["range"])
        b = trial(p)
        if not b:
            bad += 1
            continue
        p["bands"] = b
        sd = NOISE["mark"]["sd"]
        zero = rng.gauss(0, sd)
        m = [zero] + [drop(p, i) + rng.gauss(0, sd) for i in (1, 2, 3, 4)]
        # a mystery thing of 40 to 150 g, read by eye between two marks, the band a little longer than before
        g = rng.uniform(40, 150)
        y = drop(p, g / p["load_g"]) + rng.gauss(0, NOISE["mark"]["sd"]) + abs(rng.gauss(0, NOISE["memory"]["sd"])) * drop(p, 4)
        i = next((j for j in range(4) if y <= m[j + 1]), 3)
        read = p["load_g"] * (i + (y - m[i]) / max(m[i + 1] - m[i], 1.0))
        out.append((b, drop(p, 1), drop(p, 4), (m[4] - m[0]) / max(m[2] - m[0], 1.0), abs(read - g), min(m[j + 1] - m[j] for j in range(4))))
    return out, bad, n


def extra(ex, p0, seed):
    out, bad, n = homes(p0, seed)
    pct = lambda f: ex.fmt(100.0 * sum(map(f, out)) / len(out), 1)
    q = lambda k, f: ex.fmt(sorted(o[k] for o in out)[int(f * (len(out) - 1))], 1)
    sd = 2 ** 0.5
    d2, d4 = drop(p0, 2), drop(p0, 4)
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    for name, e in (("one load against none", drop(p0, 1)), ("4 loads against the guess 'hardly further than 2 loads'", d4 - 1.2 * d2),
                    ("4 loads against the guess 'four times as far as 2 loads'", 4 * d2 - d4), ("the extra beyond exactly twice", d4 - 2 * d2)):
        s = sd if "against none" in name else 3.0
        r, v = ex.observable(e, s)
        L.append(f"| {name} | {ex.fmt(e, 1)} mm | {ex.fmt(s, 1)} mm | {r:.1f} | {v} |")
    L += ["", "The last row is the bend of real rubber: with soft bands a child can see it, with stiff bands (E at 3 MPa) not. So the card says 'about twice, often a little more', never 'exactly twice', and does not ask the child to find the extra.", "",
          f"## Simulated homes ({n}, every assumption drawn over its range, the grown-up's trial done)", "",
          f"- The trial finds a chain that works in {ex.fmt(100 * (1 - bad / n), 1)} % of homes: 2 bands {pct(lambda o: o[0] == 2)} %, 3 bands "
          f"{pct(lambda o: o[0] == 3)} %, 1 band {pct(lambda o: o[0] == 1)} %. The others need other bands, and the trial says so before the child starts.",
          f"- One load moves the pointer {q(1, .05)} to {q(1, .95)} mm (middle {q(1, .5)}); four loads {q(2, .05)} to {q(2, .95)} mm (middle {q(2, .5)}).",
          f"- Marked drop with 4 loads ÷ with 2 loads: {q(3, .05)} to {q(3, .95)} (middle {q(3, .5)}); between 1.6 and 3 in {pct(lambda o: 1.6 < o[3] < 3)} % of homes.",
          f"- Smallest gap between two marks: over 3 mm in {pct(lambda o: o[5] > 3)} % of homes.",
          f"- A mystery thing of 40 to 150 g, read between the marks: wrong by {q(4, .5)} g in the middle home, by less than {q(4, .9)} g in 90 % of homes.", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
