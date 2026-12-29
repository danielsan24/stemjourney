"""BI+2 expected-result model: how much fatter two film lungs get when the sheet under the bottle is pulled down (card).
Read by tools/expect.py and by cad/bi_plus_2.py, which asserts that INPUTS equal the CAD. Standard library only.

Pulling the sheet makes the room in the bottle bigger. Air can come in by two ways: through the windpipe into the lungs, or through
leaks (creases under the lungs' bands, the cone in the bottle neck, the sheet's edge) into the space round them. Both ways feel the
same small pressure drop p. A lung opens only when p is more than the few pascals it takes to unfold its film.
run() steps through one pull: at each moment p is the value at which windpipe flow and leaks together fill the new room.
homes() draws every assumption at once, for one arrangement (WAYS). Squashing or stretching of the air itself is left out: at 100 Pa it
is 0.1 % of the bottle.
"""
import math
import random

META = {
    "exp": "BI+2", "title": "The Bottle That Breathes",
    "response": "how much wider one lung gets during one pull", "unit": "mm",
    "booklet_says": "Pull the sheet down: the lungs get fatter, in most homes at least one lung about 2.5 to 4 cm wide. "
                    "Hold a thumb on the hole: they stay flat.",
}
INPUTS = {   # from the CAD (asserted by cad/bi_plus_2.py)
    "bore": {"value": 9.0, "unit": "mm", "note": "bore of the windpipe's stem"},
    "bore_lung": {"value": 8.0, "unit": "mm", "note": "bore of each of the two branches"},
    "pipe_len": {"value": 74.0, "unit": "mm", "note": "length of the windpipe"},
    "spigot": {"value": 11.4, "unit": "mm", "note": "diameter under the lung's rubber band"},
    "up": {"value": 32.0, "unit": "mm", "note": "how far the sheet is pushed in when the grip is level with the bottle's edge"},
    "leg": {"value": 90.0, "unit": "mm", "note": "the grown-up cuts the bag's corner at 9 cm along both edges"},
}
A = "assumed, not measured"
ASSUMPTIONS = {
    "bottle_r": {"value": 32.5, "range": (30.0, 35.0), "unit": "mm", "source": f"half the width of a 0.5 litre bottle; {A}"},
    "up_err": {"value": 0.0, "range": (-8.0, 4.0), "unit": "mm", "source": f"the handle is not quite level when the sheet is fixed; {A}"},
    "pull": {"value": 0.8, "range": (0.5, 1.0), "unit": "-", "source": f"how much of the way down a child pulls; {A}"},
    "slack": {"value": 0.15, "range": (0.0, 0.35), "unit": "-", "source": f"share of the new room lost because the loose sheet bends inwards; {A}"},
    "secs": {"value": 1.0, "range": (0.5, 2.0), "unit": "s", "source": f"time for one pull; the card says about one second; {A}"},
    "open_a": {"value": 4.0, "range": (1.0, 20.0), "unit": "Pa", "source": f"pressure that unfolds lung 1, food-bag film; {A}"},
    "open_b": {"value": 4.0, "range": (1.0, 20.0), "unit": "Pa", "source": f"the same for lung 2; {A}"},
    "crease": {"value": 0.25, "range": (0.1, 0.6), "unit": "mm", "source": f"width of the air channel in each crease under a lung's band; {A}"},
    "creases": {"value": 24.0, "range": (12.0, 40.0), "unit": "-", "source": f"open creases for each lung; {A}"},
    "band_w": {"value": 5.0, "range": (2.5, 8.0), "unit": "mm", "source": f"width of the wound rubber band; {A}"},
    "cone_gap": {"value": 0.06, "range": (0.01, 0.15), "unit": "mm", "source": f"gap between the cone and the bottle neck, pulled tight by the nut; {A}"},
    "edge_leak": {"value": 0.3, "range": (0.0, 2.0), "unit": "ml/s/Pa", "source": f"leak at the taped edge of the sheet; {A}"},
    "fullness": {"value": 0.55, "range": (0.35, 0.75), "unit": "-", "source": f"a lung's largest volume as a share of a ball with the same film; {A}"},
    "rest": {"value": 2.5, "range": (1.0, 6.0), "unit": "ml", "source": f"air in a flat, crumpled lung before the pull; {A}"},
}
LOG = ("open_a", "open_b", "crease", "cone_gap")     # drawn evenly on a log scale
NOISE = {"judging a lung's width by eye": {"sd": 2.0, "unit": "mm", "what": A}}
SEE = 8.0            # mm: a lung that gets this much wider is seen to grow (four times the reading error)
MU, RHO = 1.8e-5, 1.2

WAYS = {
    "the card: corners of a food bag, wide printed windpipe, sheet fixed pushed in and taped": {},
    "the same with lungs of cling film (it sticks to itself)": {"open_a": (5.0, 150.0), "open_b": (5.0, 150.0)},
    "the prepared plan: cling-film lungs, a 5 mm straw as windpipe": {"open_a": (5.0, 150.0), "open_b": (5.0, 150.0), "bore": (4.5, 5.5), "pipe_len": (150.0, 200.0)},
    "the card, but the sheet is fixed flat instead of pushed in": {"up": (0.0, 6.0), "up_err": (0.0, 0.0)},
    "the card, but the sheet's edge has a band and no tape": {"edge_leak": (1.0, 15.0)},
}


def flow(p, tubes, d, length):
    """ml/s through round channels at a pressure difference of p pascal: laminar friction plus the loss at the mouth"""
    if p <= 0:
        return 0.0
    d, length = d / 1000, length / 1000
    a = 128 * MU * length / (math.pi * d ** 4)
    b = RHO * 1.5 / (2 * (math.pi * d * d / 4) ** 2)
    return tubes * 1e6 * (-a + math.sqrt(a * a + 4 * b * p)) / (2 * b)


def leaks(p, q):
    gap, w = q["cone_gap"] / 1000, math.pi * 0.0218
    lin = 1e6 * w * gap ** 3 / (12 * MU * 0.001) * p
    cone = min(lin, 1e6 * 0.6 * w * gap * math.sqrt(2 * p / RHO))
    return cone + q["edge_leak"] * p + flow(p, 2 * q["creases"], q["crease"], q["band_w"])


def frustum(d, r_out, r_in=6.5):
    return math.pi * d / 3 * (r_out ** 2 + r_out * r_in + r_in ** 2) / 1000      # ml


def sweep(q):
    up = max(0.0, q["up"] + q["up_err"])
    return (frustum(up, q["bottle_r"]) * (1 + q["pull"])) * (1 - q["slack"])


def full(q):
    film = q["leg"] ** 2 - 2 * 15 * 0.5 * math.pi * q["spigot"]     # two triangles less the strip under the band
    return q["fullness"] * film ** 1.5 / (6 * math.sqrt(math.pi)) / 1000


def width(ml, q):
    """a lung as an egg, as long as the pocket hangs free"""
    hang = q["leg"] / math.sqrt(2) - 12
    return math.sqrt(6000 * ml / (math.pi * hang))


def run(q, steps=30):
    """one pull; returns the two lungs' volumes in ml"""
    v, cap, dt = [q["rest"], q["rest"]], full(q), q["secs"] / steps
    need, r3 = sweep(q) / q["secs"], q["bore_lung"]
    thumb, pmax = q.get("thumb"), q.get("p_max", 1e4)
    for _ in range(steps):
        opening = [q[k] * (1 + 30 * (v[i] / cap) ** 8) for i, k in enumerate(("open_a", "open_b"))]

        def lungs(p, pipe):       # pipe: pressure lost in the shared stem
            return [flow(p - pipe - o, 1, r3, 30.0) for o in opening]

        def inflow(p):
            if p <= min(opening):
                return [0.0, 0.0]
            lo, hi = 0.0, p
            for _ in range(22):
                m = (lo + hi) / 2
                stem = thumb * m if thumb is not None else flow(m, 1, q["bore"], q["pipe_len"])
                if stem < sum(lungs(p, m)):
                    lo = m
                else:
                    hi = m
            return lungs(p, hi)
        lo, hi = 0.0, pmax
        for _ in range(26):
            m = (lo + hi) / 2
            if sum(inflow(m)) + leaks(m, q) < need:
                lo = m
            else:
                hi = m
        f = inflow(hi)
        v = [min(cap, v[i] + f[i] * dt) for i in (0, 1)]
    return v


def growth(q):
    w0 = width(q["rest"], q)
    return [width(x, q) - w0 for x in run(q)]


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


RESULTS = {"wider": ("one lung gets wider by", lambda p: sum(growth(p)) / 2, "mm"),
           "sweep": ("new room under the bottle", sweep, "ml")}


def homes(way=None, n=1500, seed=20261229, **fixed):
    rng, p0, over = random.Random(seed), base(), dict(WAYS[way] if way else {})
    one = both = 0
    big, room, w_end = [], [], []
    for _ in range(n):
        q = dict(p0)
        for k, r in [(k, v["range"]) for k, v in ASSUMPTIONS.items()] + list(over.items()):
            q[k] = math.exp(rng.uniform(math.log(r[0]), math.log(r[1]))) if k in LOG else rng.uniform(*r)
        for k, r in fixed.items():
            q[k] = rng.uniform(*r) if isinstance(r, tuple) else r
        if "force" in q:
            q["p_max"] = q["force"] / (math.pi * (q["bottle_r"] / 1000) ** 2)
        g = growth(q)
        see = [x + rng.gauss(0, 2.0) >= SEE for x in g]
        one += any(see); both += all(see)
        big.append(max(g)); room.append(sweep(q)); w_end.append(max(g) + width(q["rest"], q))
    s = lambda x: [round(sorted(x)[int(f * n)], 1) for f in (.05, .5, .95)]
    return {"one": one / n, "both": both / n, "growth": s(big), "sweep": s(room), "width": s(w_end)}


THUMB = {"thumb": (0.0, 0.01), "force": (1.0, 3.0)}     # ml/s/Pa past the thumb; N of pull that a child uses against the sheet


def extra(ex, p0, seed):
    L = ["## Simulated homes (1500 each, every assumption varied at once)", "",
         f"A lung is seen to grow when it gets at least {SEE:.0f} mm wider, judged by eye.", "",
         "| arrangement | at least one lung grows | both grow | fatter lung gets wider by (5 %, middle, 95 % of homes) |", "|---|---|---|---|"]
    row = lambda w, h: f"| {w} | {100 * h['one']:.0f} % | {100 * h['both']:.0f} % | {h['growth'][0]}, {h['growth'][1]}, {h['growth'][2]} mm |"
    L += [row(w, homes(w)) for w in WAYS]
    L += [row("the card, thumb on the hole (9–12)", homes(**THUMB)), "",
          "The effect is modelled, not bench-tested. The pressures and leaks are assumed: a bench run with a real bag and bottle decides."]
    return L
