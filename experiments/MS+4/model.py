"""MS+4 expected-result model: how far a clicking wheel rolls in one turn, and does it click without skidding?
Read by tools/expect.py; cad/ms_plus_4.py checks that the sizes below are its own.

Physics. A wheel that rolls without slipping moves on by its own edge length in one turn: pi x 159.15 mm = 500 mm.
The click: a leaf spring on the fork rides up a ring ramp on the wheel's side (4.2 mm in most of a turn) and drops off a
step; it slaps the wheel once per turn. The leaf is a cantilever: k = 3 E I / L^3. It rubs on the ramp, so it brakes the
wheel; the floor must grip better than that brake, or the wheel skids and counts too few turns.
peg_strip() is the prepared design (a strip flicked by a peg), for the comparison in extra().
The click also depends on the lean of the handle: the leaf sits on the fork, the arrow points at the floor. So the step is set for
a steep handle (80 degrees): at any normal lean the click comes a little before the arrow points down again, never just after the
start (that would be a false first click). The child rolls on from the click until the arrow points down.
Nothing here is measured. Units: mm, N, mJ (N mm = mJ).
"""
import math

META = {
    "exp": "MS+4", "title": "The Clicking Measuring Wheel",
    "response": "how far the wheel moves along the floor in one turn, from the arrow down on the start line to the arrow down again",
    "unit": "mm",
    "booklet_says": "one turn, one click, is about 50 cm, a bit more than 3 times the wheel's height; 2 clicks are about 1 metre; two runs of the same path agree within 1 click.",
}

INPUTS = {
    "R": {"value": 500 / (2 * math.pi), "unit": "mm", "note": "wheel radius: edge length 500 mm (CAD)"},
    "leaf_t": {"value": 1.9, "unit": "mm", "note": "leaf thickness (CAD)"},
    "leaf_b": {"value": 14.0, "unit": "mm", "note": "leaf width (CAD)"},
    "leaf_l": {"value": 61.0, "unit": "mm", "note": "leaf, root to nub (CAD)"},
    "lift": {"value": 4.2, "unit": "mm", "note": "height of the step (CAD)"},
    "pre": {"value": 1.0, "unit": "mm", "note": "bend of the leaf at the low end of the ramp (CAD)"},
    "r_cam": {"value": 23.0, "unit": "mm", "note": "nub's distance from the axle (CAD)"},
    "lean0": {"value": 80.0, "unit": "deg", "note": "handle lean above the floor for which click and arrow agree (CAD)"},
    "weight": {"value": 0.7, "unit": "N", "note": "wheel, fork, pin and half the handle resting on the floor (CAD masses, rounded down)"},
}

ASSUMPTIONS = {
    "E": {"value": 2700.0, "range": (2000.0, 3500.0), "unit": "MPa", "source": "stiffness of printed PLA: assumed, not measured"},
    "mu_leaf": {"value": 0.3, "range": (0.2, 0.45), "unit": "", "source": "PLA rubbing on PLA: assumed, not measured"},
    "mu_floor": {"value": 0.35, "range": (0.15, 0.6), "unit": "", "source": "PLA on tiles, wood, pavement: assumed, not measured"},
    "press": {"value": 2.0, "range": (0.0, 5.0), "unit": "N", "source": "how hard a child's hands lean on the wheel through the handle (0 = held up): assumed"},
    "lean": {"value": 55.0, "range": (42.0, 70.0), "unit": "deg", "source": "how a child holds the handle: assumed"},
    "lost": {"value": 0.3, "range": (-0.2, 0.9), "unit": "mm", "source": "bend lost to play, tilt and creep of the leaf: from the CAD's play, the rest assumed"},
    "sink": {"value": 0.3, "range": (0.0, 1.5), "unit": "mm", "source": "how far the wheel sinks into the floor (thin carpet at most): assumed"},
    "late": {"value": 5.0, "range": (-10.0, 20.0), "unit": "mm", "source": "how far past 'arrow down' a child stops: assumed"},
}

NOISE = {
    "place": {"sd": 8.0, "unit": "mm", "what": "arrow put on the start line, by eye: assumed"},
    "mark": {"sd": 8.0, "unit": "mm", "what": "tape put where the wheel touches the floor: assumed"},
}
ROLL = 0.03          # rolling and axle drag as a share of the load on the wheel: assumed
HEAR = (0.3, 2.0)    # mJ: the slap a child hears while walking: assumed (like 1 g dropped 3 to 20 cm on a table)


def stiffness(p):
    return 3 * p["E"] * p["leaf_b"] * p["leaf_t"] ** 3 / 12 / p["leaf_l"] ** 3


def leaf_force(p):
    """pull of the leaf at the top of the ramp"""
    return stiffness(p) * max(p["lift"] + p["pre"] - p["lost"], 0)


def slap(p):
    """energy set free at the step"""
    k, low = stiffness(p), max(p["pre"] - p["lost"], 0)
    return 0.5 * k * ((p["lift"] + p["pre"] - p["lost"]) ** 2 - low ** 2)


def brake(p):
    """push at the floor that the leaf needs just before the step"""
    slope = p["lift"] / (2 * math.pi * p["r_cam"] * 0.85)
    return leaf_force(p) * (p["mu_leaf"] + slope) * p["r_cam"] / p["R"]


def load(p):
    return p["weight"] + p["press"]


def grip_margin(p):
    return p["mu_floor"] * load(p) / (brake(p) + ROLL * load(p))


def turn(p):
    return 2 * math.pi * (p["R"] - p["sink"])


def first_turn(p):
    """start line to where the child stops with the arrow down again"""
    return turn(p) + p["late"]


def early(p):
    """how far before 'arrow down' the click comes"""
    return turn(p) * (p["lean0"] - p["lean"]) / 360


RESULTS = {
    "turn": ("one turn, click to click", turn, "mm"),
    "first": ("start line to where the child stops, arrow down again", first_turn, "mm"),
    "early": ("the click comes this far before the arrow points down", early, "mm"),
    "heights": ("the same in wheel heights", lambda p: first_turn(p) / (2 * p["R"]), "wheels"),
    "slap": ("energy of one slap", slap, "mJ"),
    "force": ("force of the leaf at the top of the ramp", leaf_force, "N"),
    "brake": ("brake of the leaf at the floor", brake, "N"),
    "grip": ("grip of the floor ÷ what the wheel needs (over 1: it rolls)", grip_margin, "times"),
}


def peg_strip(p, t, over):
    """the prepared design: a strip 40 x 10 mm flicked by a peg 22 mm from the axle; over = overlap in mm.
    returns (energy, brake at the floor); a strip that swings free strikes nothing, so its energy counts in full only at best"""
    l, b, r = 40.0, 10.0, 22.0
    d = math.sqrt(max(over, 0) / (1 / (2 * r) + 0.6 / l))
    k = 3 * p["E"] * b * t ** 3 / 12 / l ** 3
    return 0.5 * k * d * d, k * d * (1 + p["mu_leaf"] * d / l) * r / p["R"]


def draw(rng, p0):
    p = dict(p0)
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*a["range"])
    return p


def homes(p0, seed, n=5000, **change):
    import random
    rng, out = random.Random(seed), []
    for _ in range(n):
        p = draw(rng, dict(p0, **change))
        hear = rng.uniform(*HEAR)
        d = first_turn(p) + rng.gauss(0, NOISE["place"]["sd"]) + rng.gauss(0, NOISE["mark"]["sd"])
        # one path of 3 to 12 m twice: the arrow put down anew, the handle held up to 8 degrees differently, a wobbly line up to 2 % longer
        path = rng.uniform(3000, 12000)
        runs = [math.floor(path * (1 + rng.uniform(0, 0.02)) / turn(p) + rng.gauss(0, 12) / 500 + (p["lean0"] - p["lean"] + rng.uniform(-8, 8)) / 360) for _ in (0, 1)]
        # the arrow is put down up to about 10 degrees wrong: if the step has not passed the nub yet, a click comes at once
        false = p["lean"] + rng.gauss(0, 5) > p["lean0"]
        out.append({"false": false, "early": early(p), "off": runs[0] * 0.5 / (path / 1000) - 1, "err": abs(runs[0] * 500 - path), "rolls": grip_margin(p) > 1, "margin": grip_margin(p), "hears": slap(p) > hear, "d": d, "h": d / (2 * p["R"]), "runs": runs, "turn": turn(p)})
    return out


def peg_homes(p0, seed, t, n=5000):
    import random
    rng, roll, hear, both = random.Random(seed), 0, 0, 0
    for _ in range(n):
        p = draw(rng, p0)
        e, b = peg_strip(p, t, rng.uniform(0.2, 2.2))     # overlap 1.2 mm planned, +/-1 mm for play and prints
        a, h = p["mu_floor"] * load(p) > b + ROLL * load(p), e > rng.uniform(*HEAR)
        roll += a; hear += h; both += a and h
    return [100 * x / n for x in (roll, hear, both)]


def extra(ex, p0, seed):
    out = homes(p0, seed)
    n = len(out)
    pct = lambda f, o=out: ex.fmt(100.0 * sum(map(f, o)) / len(o), 1)
    q = lambda k, f: sorted(o[k] for o in out)[int(f * (n - 1))]
    one, two = 2 * p0["R"], 4 * p0["R"]
    sd = math.hypot(NOISE["place"]["sd"], NOISE["mark"]["sd"])
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    for name, e in (("one turn against the guess 'as far as the wheel is tall'", first_turn(p0) - one), ("one turn against the guess 'two wheels'", first_turn(p0) - two),
                    ("one turn against exactly three wheels (the 'bit more')", first_turn(p0) - 3 * one), ("the same, stopping exactly at 'arrow down'", turn(p0) - 3 * one)):
        r, v = ex.observable(e, sd)
        L.append(f"| {name} | {ex.fmt(e, 0)} mm | {ex.fmt(sd, 1)} mm | {r:.1f} | {v} |")
    L += ["", "The 'bit more' alone is small: the card says 'a bit more than 3', and the 9-12 part measures it with a string round the edge, not with one roll.", "",
          f"## Simulated homes ({n}, every assumption drawn over its range at once)", "",
          f"- The wheel rolls without skidding at the click in {pct(lambda o: o['rolls'])} % of homes; the slap is loud enough in {pct(lambda o: o['hears'])} %; both in {pct(lambda o: o['rolls'] and o['hears'])} %.",
          f"- One turn: {q('d', .05) / 10:.0f} to {q('d', .95) / 10:.0f} cm from the start line (middle {q('d', .5) / 10:.0f}); the child counts 3 whole wheel strips and a bit in {pct(lambda o: 3 <= o['h'] < 4)} % of homes, closer to 3 than to 2 in {pct(lambda o: o['h'] > 2.5)} %.",
          f"- The click comes {q('early', .05) / 10:.0f} to {q('early', .95) / 10:.0f} cm before the arrow points down (middle {q('early', .5) / 10:.0f}); a false click right after the start in {pct(lambda o: o['false'])} % of homes. With the step set for a lean of 55 degrees instead of 80 it would be {pct(lambda o: o['false'], homes(p0, seed, lean0=55.0))} %.",
          f"- One turn, click to click: {q('turn', .05):.0f} to {q('turn', .95):.0f} mm.",
          f"- One path of 3 to 12 m, twice: the two counts agree exactly in {pct(lambda o: o['runs'][0] == o['runs'][1])} % and within 1 click in {pct(lambda o: abs(o['runs'][0] - o['runs'][1]) <= 1)} % of homes. Whole clicks x 50 cm are off by up to {q('err', .5) / 10:.0f} cm in half of the homes and up to {q('err', .95) / 10:.0f} cm in 95 %: at most about one click, because the last part of a turn is not counted.",
          "", "## Which clicker?", "", "| arrangement | rolls without skidding | slap heard | both |", "|---|---|---|---|"]
    for t in (0.8, 1.2):
        a = peg_homes(p0, seed, t)
        L.append(f"| prepared design: {t} mm strip flicked by a peg | " + " | ".join(f"{ex.fmt(x, 1)} %" for x in a) + " |")
    for t in (1.5, 1.9, 2.4):
        o = homes(p0, seed, leaf_t=t)
        L.append(f"| ramp and step, leaf {t} mm{' (chosen)' if t == p0['leaf_t'] else ''} | {pct(lambda x: x['rolls'], o)} % | {pct(lambda x: x['hears'], o)} % | {pct(lambda x: x['rolls'] and x['hears'], o)} % |")
    weak = [o for o in homes(p0, seed, weight=p0["weight"] + 2.0)]
    L += ["", f"Where it skids the floor is smooth and the hands are light: with 2 N (200 g) more push down on the handle {pct(lambda x: x['rolls'], weak)} % roll. That is the first help row.",
          "The peg design is flattered here: its strip swings free and strikes nothing, but all its energy is counted as sound. Its click hangs on an overlap of about 1 mm, as large as the play of the prints, and its strip is a loose thin part. The ramp stores its energy over a whole turn, the leaf strikes the wheel, and the leaf is one piece with the fork.", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
