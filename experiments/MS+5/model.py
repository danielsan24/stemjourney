"""MS+5 expected-result model: where a child stands when the string reads 45, and how well that measures a tree.
Read by tools/expect.py. Sizes: experiments/MS+5/cad/ms_plus_5.py.

Geometry. The string hangs straight down, so it shows how steeply the line of sight goes up. From an eye a level distance d
from the wall, a target S above the eye is seen at the angle a with tan(a) = S / d. At 45 degrees d = S.
Every error that turns the gauge or the string against its marks is an angle error e: the child then stands at d = S / tan(45 + e).

A tree's crown has a width. From close by the line of sight touches the near edge of the leaves, not the real top above the trunk. The
crown is modelled as an upright ellipse, half as high as b and half as wide as r: a line that rises at the angle a and touches it from the
child's side stands over the trunk at sqrt(b^2 + r^2 tan(a)^2) - b above the real top. So a wide, round tree comes out too tall, more at 60
than at 45, and a narrow one hardly. The card asks for a tree with a narrow or pointed top.
"""
import math

RHO_AIR, G = 1.2, 9.81

META = {
    "exp": "MS+5", "title": "How Tall Is the Courtyard Tree?",
    "response": "level distance from the wall to the middle of the child's foot when the string reads 45, in strings "
                "(1 string = height of the target above the child's eyes)",
    "unit": "strings",
    "booklet_says": "At 45 you stand about one string from the wall: just as far away as the target is above your eyes. "
                    "A tree's height = the distance to the trunk + your eye height.",
}

INPUTS = {
    "weight_g": {"value": 26.5, "unit": "g", "note": "weight at 100 % infill (CAD volume x 1.24 g/cm3)"},
    "weight_d": {"value": 32.0, "unit": "mm", "note": "width of the weight (CAD)"},
    "weight_h": {"value": 38.0, "unit": "mm", "note": "height of the weight (CAD)"},
    "string_l": {"value": 122.0, "unit": "mm", "note": "string between the gauge and the weight (CAD)"},
}

ASSUMPTIONS = {
    "eye": {"value": 1.30, "range": (1.15, 1.45), "unit": "m", "source": "eye height of a standing child of 9 to 12: assumed, not measured"},
    "target": {"value": 2.05, "range": (1.90, 2.25), "unit": "m", "source": "tape on the wall as high as a grown-up reaches, feet on the floor: assumed"},
    "gauge": {"value": 0.0, "range": (-1.0, 1.0), "unit": "degrees", "source": "sight windows against marks: print tolerance, pull of the string's knot: assumed"},
    "rub": {"value": 0.0, "range": (-1.0, 1.0), "unit": "degrees", "source": "string touching the plate when the gauge leans sideways: assumed"},
    "foot": {"value": 0.0, "range": (-0.05, 0.05), "unit": "m", "source": "eye in front of or behind the middle of the foot when looking up: assumed"},
    "wind": {"value": 0.7, "range": (0.0, 1.5), "unit": "m/s", "source": "outdoors, leaves nearly still, straight along the line of sight: assumed"},
    "string_d": {"value": 1.5, "range": (1.0, 2.0), "unit": "mm", "source": "the card asks for string 1 to 2 mm thick"},
    "tree": {"value": 7.0, "range": (4.0, 10.0), "unit": "m", "source": "the card asks for a tree of about 4 to 10 m"},
    "slope": {"value": 0.0, "range": (-1.5, 1.5), "unit": "degrees", "source": "ground that looks flat: assumed"},
    "lean": {"value": 0.0, "range": (-0.5, 0.5), "unit": "m", "source": "treetop not straight above the trunk: assumed"},
    "crown_r": {"value": 0.075, "range": (0.0, 0.15), "unit": "share of the tree's height", "source": "half the width of the crown; the card asks for a narrow or pointed top: assumed at most 0.3 of the height wide"},
    "crown_b": {"value": 0.30, "range": (0.25, 0.35), "unit": "share of the tree's height", "source": "half the height of the crown: assumed"},
    "shoe_gap": {"value": 0.01, "range": (0.0, 0.03), "unit": "share of a shoe", "source": "small gaps in heel-to-toe steps: assumed"},
    "shoe": {"value": 0.24, "range": (0.21, 0.27), "unit": "m", "source": "outside length of a child's shoe, 9 to 12: assumed"},
}

NOISE = {
    "sight": {"sd": 1.2, "unit": "degrees", "what": "holding the target in the middle of the front window, by hand: assumed, not measured"},
    "read": {"sd": 1.2, "unit": "degrees", "what": "the grown-up calls 'there' with the string close to the 45 line, still swinging a little: assumed"},
    "place": {"sd": 0.03, "unit": "m", "what": "middle of the foot judged against the tapes: assumed"},
    "string": {"sd": 0.015, "unit": "m", "what": "string stretched from the eye mark to the target and laid on the floor: assumed"},
    "count": {"sd": 0.7, "unit": "shoes", "what": "counting shoes to the trunk, last part of a shoe, half the trunk's width: assumed"},
}


def above(p):
    return p["target"] - p["eye"]


def wind_deg(p, v=None):
    """how far the breeze pushes the string from straight down (weight and string, drag factor 1.0)"""
    v = p["wind"] if v is None else v
    q = 0.5 * RHO_AIR * v * v
    area = (p["weight_d"] * p["weight_h"] + 0.5 * p["string_l"] * p["string_d"]) * 1e-6
    return math.degrees(math.atan(q * area / (p["weight_g"] * 1e-3 * G)))


def spot(p, e=0.0):
    """distance of the middle of the foot from the wall, in strings"""
    return (above(p) / math.tan(math.radians(45 + p["gauge"] + p["rub"] + e)) + p["foot"]) / above(p)


TIMES = {30: 0.6, 45: 1.0, 60: 1.7}       # the card's table: distance times this, then add the eye height


def crown_excess(p, a):
    """how far above the real top the line of sight passes over the trunk when it touches the near edge of the crown, m"""
    r, b = p["crown_r"] * p["tree"], p["crown_b"] * p["tree"]
    return math.sqrt(b * b + (r * math.tan(math.radians(a))) ** 2) - b


def tree_found(p, e=0.0, wrong_count=0.0, forget_eye=False, reading=45):
    """height a child works out for the tree, standing where the string reads `reading`"""
    a = reading + p["gauge"] + p["rub"] + e
    top = p["tree"] - p["eye"] + crown_excess(p, a)
    # the ground rises by the slope towards the tree; the top leans towards or away from the child
    d = (top - p["lean"] * math.tan(math.radians(a))) / (math.tan(math.radians(a)) - math.tan(math.radians(p["slope"])))
    n = round(d / (p["shoe"] * (1 + p["shoe_gap"])) + wrong_count)
    return n * p["shoe"] * TIMES[reading] + (0 if forget_eye else p["eye"])


RESULTS = {
    "above": ("target above the child's eyes = 1 string", lambda p: above(p), "m"),
    "spot": ("where the child stands at 45", lambda p: spot(p), "strings"),
    "angle_half": ("string reading at half a string (tape A)", lambda p: math.degrees(math.atan(2.0)), "degrees"),
    "angle_two": ("string reading at two strings (tape C)", lambda p: math.degrees(math.atan(0.5)), "degrees"),
    "wind_deg": ("string pushed aside by the breeze", lambda p: wind_deg(p), "degrees"),
    "tree_found": ("height worked out for the tree", lambda p: tree_found(p, wind_deg(p)), "m"),
    "tree_no_eye": ("the same, eye height forgotten", lambda p: tree_found(p, wind_deg(p), forget_eye=True), "m"),
    "crown_45": ("line of sight above the real top at 45, near edge of the crown", lambda p: crown_excess(p, 45), "m"),
    "crown_60": ("line of sight above the real top at 60, near edge of the crown", lambda p: crown_excess(p, 60), "m"),
}

ARRANGEMENTS = [
    ("this card: solid weight, string held 7 mm clear of the plate", {}),
    ("the same, a tall child: eyes only 35 to 50 cm under the target", {"_s": (0.35, 0.50)}),
    ("string flat on the plate: it rubs, up to 6 degrees", {"_rub": 6.0}),
    ("prepared spec's bob: 12 g, 30 x 36 mm", {"weight_g": 12.0, "weight_d": 30.0, "weight_h": 36.0}),
]


WIDE = (0.20, 0.40)       # a wide, round tree: crown 0.4 to 0.8 of the height wide. The card tells the family not to choose it


def homes(p0, seed, change=None, n=5000, reading=45):
    import random
    rng, out = random.Random(seed), []
    while len(out) < n:
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        ch = dict(change or {})
        if "_s" in ch:
            p["target"] = p["eye"] + rng.uniform(*ch.pop("_s"))
        if "_rub" in ch:
            r = ch.pop("_rub")
            p["rub"] = rng.uniform(-r, r)
        if "_crown" in ch:
            p["crown_r"] = rng.uniform(*ch.pop("_crown"))
        p.update(ch)
        g = lambda k: rng.gauss(0, NOISE[k]["sd"])
        s = spot(p, g("sight") + g("read")) + (g("place") - g("string")) / above(p)
        near = min(((abs(math.log(max(s, 0.05) / t)), t) for t in (0.5, 1.0, 2.0)))[1]
        w = wind_deg(p) * rng.choice((-1, 1))
        h = tree_found(p, g("sight") + g("read") + w, g("count"), reading=reading)
        out.append((s, near, (h - p["tree"]) / p["tree"], h - p["tree"], above(p), abs(w)))
    return out


def example():
    """the worked example of the card: 24 shoes of 24 cm, eyes at 1.30 m"""
    shoes, shoe_cm, eye_cm = 24, 24, 130
    return {"example_shoes": shoes, "example_shoe_cm": shoe_cm, "example_eye_cm": eye_cm, "example_distance_cm": shoes * shoe_cm,
            "example_tree_cm": shoes * shoe_cm + eye_cm}


def extra(ex, p0, seed):
    f = ex.fmt
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    out = homes(p0, seed)
    m = sum(o[0] for o in out) / len(out)
    sd = (sum((o[0] - m) ** 2 for o in out) / (len(out) - 1)) ** 0.5
    for name, e in (("standing at one string against the guess 'half a string'", 0.5), ("standing at one string against the guess 'two strings'", 1.0)):
        r, v = ex.observable(e, sd)
        L.append(f"| {name} | {f(e, 2)} strings | {f(sd, 3)} strings | {r:.1f} | {v} |")
    L += ["", "The noise is the spread over all simulated homes: every assumption and every reading error at once.", "",
          f"## Simulated homes ({len(out)} each, every assumption drawn over its range)", "",
          "| arrangement | nearest tape is B (one string) | stands at (5th to 95th), strings | tree height wrong by less than (middle home / 9 of 10) | breeze pushes the string (95th) |", "|---|---|---|---|---|"]
    for name, ch in ARRANGEMENTS:
        o = homes(p0, seed, ch)
        q = lambda xs, x: sorted(xs)[int(x * (len(xs) - 1))]
        L.append(f"| {name} | {f(100 * sum(1 for i in o if i[1] == 1.0) / len(o), 1)} % | {f(q([i[0] for i in o], .05), 2)} to {f(q([i[0] for i in o], .95), 2)} "
                 f"| {f(100 * q([abs(i[2]) for i in o], .5), 1)} % / {f(100 * q([abs(i[2]) for i in o], .9), 1)} % | {f(q([i[5] for i in o], .95), 1)} degrees |")
    for v in (3.0, 5.0):
        for name, ch in (("this card", {}), ("12 g bob", ARRANGEMENTS[3][1])):
            L.append(f"| {name}, breeze up to {v:g} m/s | | | | {f(wind_deg(dict(p0, **ch), v), 1)} degrees at {v:g} m/s |")
    q = lambda k, x: sorted(abs(i[k]) for i in out)[int(x * (len(out) - 1))]
    L += ["", "## The tree's crown: height worked out against the real height", "",
          "| tree | string reads | in the middle, too tall by | wrong by less than, middle home / 9 of 10 | wrong by at most 1 m in |", "|---|---|---|---|---|"]
    for name, ch in (("narrow or pointed top (the card's tree)", {}), ("wide, round tree", {"_crown": WIDE})):
        for a in (30, 45, 60):
            d = [i[3] for i in homes(p0, seed, ch, reading=a)]
            s, m = sorted(abs(x) for x in d), sorted(d)
            L.append(f"| {name} | {a} | {f(m[len(m) // 2], 2)} m | {f(s[len(s) // 2], 2)} m / {f(s[int(.9 * (len(s) - 1))], 2)} m | {f(100 * sum(x <= 1 for x in s) / len(s), 0)} % |")
    L += ["", f"- Tree of 4 to 10 m, narrow or pointed top, at 45: the height is wrong by {f(q(3, .5), 2)} m in the middle home and by less than {f(q(3, .9), 2)} m in 9 of 10.",
          f"- Eye height forgotten: the tree comes out {f(p0['eye'], 2)} m too short (range 1.15 to 1.45 m).", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
