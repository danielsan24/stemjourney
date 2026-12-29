"""OP+4 expected-result model: how long the picture of a glowing arrow is on the paper of the OP-1 camera, how bright it is, and how many light
stripes a child counts, with the arrow 20, 40 and 60 cm away. Read by tools/expect.py. Sizes: experiments/OP+4/cad/op_plus_4.py, experiments/OP-1/cad/op_1.py.

Light goes in straight lines through the hole (no lens). Every point of the arrow lights a round spot on the paper, a little wider than the hole:
    spot = d (1 + s / D)          picture length = L s / D          (s = hole to paper, D = hole to arrow)
Brightness of the picture seen from behind, through the paper:  Li = tau * L_phone * (d / 2 s)^2 * fill   (fill < 1 when the arrow's shaft is
narrower than the spot). It does not depend on the distance.
What spoils it: light that falls on the back of the paper from behind the child (dark room + what the arrow itself lights up), light from the arrow
that shines straight past the camera into the child's eyes, and an eye so close to the paper that it cannot focus on the stripes.
A child sees the picture a little longer than L s / D, because the spots stick out at both ends.
Every value marked "assumed" is a planning value. Effect sizes are modelled, not bench-tested.
"""
import math
import random

META = {
    "exp": "OP+4", "title": "How Big Is the Pinhole Picture?",
    "response": "length of the arrow's picture on the paper, counted in light stripes",
    "unit": "stripes of 5 mm",
    "booklet_says": "About 6 stripes at 20 cm, about 3 at 40 cm, about 2 at 60 cm. Twice as far away: half as long.",
}

INPUTS = {
    "arrow": {"value": 90.0, "unit": "mm", "note": "length of the arrow's opening (CAD)"},
    "shaft": {"value": 24.0, "unit": "mm", "note": "height of the arrow's shaft (CAD)"},
    "s": {"value": 65.0, "unit": "mm", "note": "hole to paper (OP-1 CAD, op_1.py S_SCREEN)"},
    "pitch": {"value": 5.0, "unit": "mm", "note": "from one bar of the stripe plate to the next (CAD)"},
    "view": {"value": 46.0, "unit": "mm", "note": "width of paper that can be seen (OP-1 CAD, VIEW_IN)"},
    "tunnel": {"value": 77.0, "unit": "mm", "note": "paper to the open end of the viewer (CAD)"},
}

ASSUMPTIONS = {
    "extra": {"value": 3.0, "range": (-2.0, 10.0), "unit": "mm", "source": "hole to arrow minus the distance on the tape: -1.9 to 3.9 mm by the phone's thickness, up to 3.4 mm more when the camera lies back in the cradle (both CAD), marks and edges 2 mm off"},
    "d": {"value": 2.4, "range": (2.1, 2.6), "unit": "mm", "source": "printed 2.5 mm hole (OP-1 model.py): assumed, not measured"},
    "phone": {"value": 450.0, "range": (250.0, 700.0), "unit": "cd/m2", "source": "white screen of a phone at full brightness, set by hand: assumed"},
    "tau": {"value": 0.25, "range": (0.15, 0.35), "unit": "", "source": "light that comes through thin printer paper (OP-1 model.py): assumed"},
    "rho": {"value": 0.7, "range": (0.6, 0.8), "unit": "", "source": "white paper seen from behind (OP-1 model.py): assumed"},
    "room": {"value": 0.05, "range": (0.005, 0.5), "unit": "cd/m2", "source": "walls behind the child, lamps off and curtains closed, too dark to read a page: assumed"},
    "glow": {"value": 0.05, "range": (0.02, 0.15), "unit": "cd/m2", "source": "child, clothes and walls lit by the arrow itself, with the shield up: assumed; without the shield 10 times as much"},
    "eye": {"value": 300.0, "range": (200.0, 400.0), "unit": "mm", "source": "eye to paper: kneeling at the table edge, about two hands behind the camera: assumed"},
    "focus": {"value": 5.0, "range": (2.0, 9.0), "unit": "dioptres", "source": "how close the eye can focus in the dark, child or grown-up: assumed"},
    "pupil": {"value": 6.0, "range": (4.5, 7.5), "unit": "mm", "source": "pupil in the dark: textbook range, assumed"},
    "side": {"value": 0.0, "range": (-8.0, 8.0), "unit": "mm", "source": "arrow stands left or right of the tape line: assumed"},
    "turn": {"value": 0.0, "range": (-3.0, 3.0), "unit": "degrees", "source": "cradle and camera point past the line: assumed, camera play in the cradle 1 degree (CAD)"},
    "edge": {"value": 0.4, "range": (0.1, 0.8), "unit": "spots", "source": "how much of one spot width the picture looks longer than it should: assumed"},
}

NOISE = {
    "count": {"sd": 0.4, "unit": "stripes", "what": "adding up part stripes at both ends by eye: assumed, not measured"},
}

DIST = (200.0, 400.0, 600.0)
SEEN = 0.01                   # cd/m2: a big shape is seen after two minutes in the dark (as OP-1 model.py; assumed)


def ideal(p, D):
    """length of the picture in stripes, straight lines only"""
    return p["arrow"] * p["s"] / D / p["pitch"]


def spot(p, D):
    return p["d"] * (1 + p["s"] / D)


def looks(p, D):
    """length the child sees, in stripes, before counting errors"""
    o = D + p["extra"]
    return ideal(p, o) + p["edge"] * spot(p, o) / p["pitch"]


def picture(p, D):
    """brightness of the picture, cd/m2"""
    o = D + p["extra"]
    fill = min(1.0, p["shaft"] * p["s"] / o / spot(p, o))
    return p["tau"] * p["phone"] * (p["d"] / (2 * p["s"])) ** 2 * fill


def stray(p, shield=True, pressed=False):
    half = math.atan(p["view"] / 2 / p["tunnel"])
    L = p["room"] + p["glow"] * (1 if shield else 10)
    return p["rho"] * L * math.sin(half) ** 2 * (0.02 if pressed else 1.0)


def glare(p, D, shield=True):
    """veil in the eye from the arrow shining past the camera (Stiles-Holladay: 10 E / angle^2), cd/m2; only without a shield"""
    if shield:
        return 0.0
    far = (D + p["s"] + p["eye"]) / 1000
    lux = p["phone"] * p["arrow"] * p["shaft"] * 1e-6 / far ** 2 / 2
    return 10 * lux / 8.0 ** 2


def smear(p, eye):
    """width on the paper, in stripes, over which an eye that cannot focus so close smears the stripes"""
    need = max(0.0, 1000.0 / eye - p["focus"])
    return need * p["pupil"] / 1000 * eye / p["pitch"]


def fits(p, D):
    """the whole picture lies on the visible paper"""
    o = D + p["extra"]
    mid = p["s"] * abs(p["side"] / o + math.tan(math.radians(p["turn"])))
    return mid + looks(p, D) * p["pitch"] / 2 <= p["view"] / 2


RESULTS = {
    "n20": ("stripes at 20 cm, as the child sees it", lambda p: looks(p, 200.0), "stripes"),
    "n40": ("stripes at 40 cm", lambda p: looks(p, 400.0), "stripes"),
    "n60": ("stripes at 60 cm", lambda p: looks(p, 600.0), "stripes"),
    "bright": ("brightness of the picture", lambda p: picture(p, 400.0), "cd/m2"),
    "stray": ("stray light on the paper", lambda p: stray(p), "cd/m2"),
    "smear": ("smear of the stripes, eye 30 cm away", lambda p: smear(p, p["eye"]), "stripes"),
}

ARRANGEMENTS = [
    ("**this card:** 90 mm arrow, dark room, shield, eye about 30 cm from the paper", {}, {}),
    ("the same without the shield", {}, {"shield": False}),
    ("the same in a dim room (a lamp in the corridor)", {"_room": (0.5, 5.0)}, {}),
    ("eye pressed to the viewer's rim, as at station 13", {"eye": 78.0}, {"pressed": True}),
    ("120 mm arrow", {"arrow": 120.0}, {}),
    ("60 mm arrow (the prepared spec)", {"arrow": 60.0, "shaft": 16.0}, {}),
]


def home(rng, p0, change=None):
    p = dict(p0)
    for k, a in ASSUMPTIONS.items():
        lo, hi = a["range"]
        p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi))) if k in ("room", "glow") else rng.uniform(lo, hi)
    ch = dict(change or {})
    if "_room" in ch:
        lo, hi = ch.pop("_room")
        p["room"] = math.exp(rng.uniform(math.log(lo), math.log(hi)))
    p.update(ch)
    return p


def half(x):
    return max(0.0, round(2 * x) / 2)


def one(rng, p, shield=True, pressed=False):
    o = {}
    st = stray(p, shield, pressed)
    o["seen"] = all(picture(p, D) >= SEEN and picture(p, D) >= 1.0 * (st + glare(p, D, shield and not pressed or pressed)) for D in DIST)
    o["stripes"] = smear(p, p["eye"]) <= 0.7
    o["fits"] = all(fits(p, D) for D in DIST)
    o["n"] = [half(looks(p, D) + rng.gauss(0, NOISE["count"]["sd"])) for D in DIST]
    a, b, c = o["n"]
    base = p["arrow"] / 90.0
    o["half"] = a > 0 and 0.36 <= b / a <= 0.67        # nearer to "half as long" than to the other two guesses (a quarter gone, or the same)
    o["order"] = a > b > c
    o["number"] = abs(a - 5.85 * base) <= 1 and abs(b - 2.93 * base) <= 1 and abs(c - 1.95 * base) <= 1
    return o


def homes(p0, seed, change=None, kw=None, n=6000):
    rng = random.Random(seed)
    return [one(rng, home(rng, p0, change), **(kw or {})) for _ in range(n)]


def works(o):
    return o["seen"] and o["stripes"] and o["fits"] and o["half"]


SEED = 20261229


def nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


def share(out, fn):
    return round(100 * sum(1 for x in out if fn(x)) / len(out), 1)


def summary():
    out = homes(nominal(), SEED)
    q = lambda i, x: sorted(o["n"][i] for o in out)[int(x * (len(out) - 1))]
    return {"homes_works_percent": share(out, works), "homes_within_one_stripe_percent": share(out, lambda o: o["number"]),
            "homes_ever_shorter_percent": share(out, lambda o: o["order"]),
            "counted_p05_p50_p95": {str(int(D / 10)): [q(i, .05), q(i, .5), q(i, .95)] for i, D in enumerate(DIST)}}


def extra(ex, p0, seed):
    f = ex.fmt
    L = ["## What a child can tell apart", "", "| comparison | effect (stripes) | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    n = {D: looks(p0, D) for D in DIST}
    sd = math.sqrt(2) * NOISE["count"]["sd"]
    for name, e in (("20 cm against 40 cm", n[200.0] - n[400.0]), ("40 cm against 60 cm", n[400.0] - n[600.0]),
                    ("half as long against 'a little shorter' (three quarters), at 40 cm", 0.75 * n[200.0] - n[400.0])):
        r, v = ex.observable(e, sd)
        L.append(f"| {name} | {f(e, 2)} | {f(sd, 2)} | {r:.1f} | {v} |")
    L += ["", "## Straight lines only: length of the picture", "", "| arrow away (cm) | picture (mm) | stripes | cm × stripes |", "|---|---|---|---|"]
    for D in (200.0, 300.0, 400.0, 600.0):
        L.append(f"| {D / 10:.0f} | {ideal(p0, D) * p0['pitch']:.1f} | {ideal(p0, D):.1f} | {ideal(p0, D) * D / 10:.0f} |")
    L += ["", "## Simulated homes (6000 each, every assumption drawn over its range at once)", "",
          "Works = the picture is seen at all three distances, the stripes can be told apart, the whole picture fits, and the counts at 20 and 40 cm say 'half' "
          "(0.36 to 0.67) and not 'a little shorter' or 'the same'.", "",
          "| arrangement | works | seen | stripes clear | picture fits | says 'half' | shorter each time |", "|---|---|---|---|---|---|---|"]
    for name, ch, kw in ARRANGEMENTS:
        o = homes(p0, SEED, ch, kw)                     # the seed of summary(): the same homes as in cad/assembly_checks.json
        L.append(f"| {name} | {share(o, works)} % | {share(o, lambda x: x['seen'])} % | {share(o, lambda x: x['stripes'])} % | {share(o, lambda x: x['fits'])} % | "
                 f"{share(o, lambda x: x['half'])} % | {share(o, lambda x: x['order'])} % |")
    s = summary()
    L += ["", f"Counts in 9 of 10 homes (5th percentile, middle, 95th): {s['counted_p05_p50_p95']}. All three counts within one stripe of 6, 3 and 2: {s['homes_within_one_stripe_percent']} %.",
          "", "Effect sizes are modelled, not bench-tested."]
    return L
