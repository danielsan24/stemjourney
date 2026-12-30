"""PL+1 expected-result model: do seven holes close together show as one smudge or as seven dots on the ceiling (card)?
Read by tools/expect.py and by cad/pl_plus_1.py, which asserts that INPUTS equal the CAD. Standard library only.

A lamp of width S shines up through star holes of width h, a height d above it, onto a ceiling a height D above the holes. A point
of the ceiling sees the lamp only through a hole: the light it gets is the overlap of the lamp's disc with the hole's outline drawn
back onto the lamp, times the lamp's brightness, over the distance squared. Spots of neighbouring holes add up. With the cap on,
the lamp is the cap's small hole, lit from below by the torch a small gap under it.
homes() draws every assumption at once (torch width, light, gaps, hole sizes, rooms, dark, a crooked phone) and asks two things:
without the cap, is there no dip between two neighbours; with the cap, is the dip plain and the light strong enough.
"""
import math
import random

META = {
    "exp": "PL+1", "title": "Stars on the Ceiling",
    "response": "depth of the dark gap between two neighbouring dots of the ring, as a share of a dot's own light", "unit": "%",
    "booklet_says": "Without the cap the seven close holes make one smudge. With the cap they make seven separate dots.",
}
INPUTS = {   # from the CAD (asserted by cad/pl_plus_1.py)
    "hole": {"value": 1.6, "unit": "mm", "note": "star holes, as drawn"},
    "cap_hole": {"value": 1.6, "unit": "mm", "note": "hole of the cap, as drawn"},
    "pitch": {"value": 2.6, "unit": "mm", "note": "middle to middle of two neighbours in the ring"},
    "skin": {"value": 0.8, "unit": "mm", "note": "plastic left round every light hole: it shades slanting light"},
    "plate_z": {"value": 78.0, "unit": "mm", "note": "table to the outer face of the star plate"},
    "far_star": {"value": 23.1, "unit": "mm", "note": "middle of the plate to the furthest star hole"},
}
ASSUMPTIONS = {
    "torch": {"value": 4.0, "range": (2.2, 6.0), "unit": "mm", "source": "width of the bright patch of a phone's torch; assumed, not measured"},
    "lumens": {"value": 30.0, "range": (15.0, 50.0), "unit": "lm", "source": "light of a phone's torch at its brightest setting; assumed, not measured"},
    "beam": {"value": 2.5, "range": (1.5, 4.0), "unit": "-", "source": "how fast the torch fades to the side (power of the cosine); assumed, not measured"},
    "led_z": {"value": 11.0, "range": (8.0, 15.0), "unit": "mm", "source": "table to the torch, phone lying on its screen, with or without a case; assumed"},
    "gap": {"value": 1.5, "range": (0.3, 3.0), "unit": "mm", "source": "torch to the cap's hole: the cap lies on the camera bump; assumed, not measured"},
    "off_cap": {"value": 0.5, "range": (0.0, 1.0), "unit": "mm", "source": "cap's hole beside the middle of the torch; assumed"},
    "off_box": {"value": 5.0, "range": (0.0, 10.0), "unit": "mm", "source": "torch beside the middle of the box; assumed"},
    "shrink": {"value": 0.2, "range": (0.05, 0.35), "unit": "mm", "source": "a small upright hole comes out this much too narrow; assumed, not measured"},
    "ceiling": {"value": 1.65, "range": (1.4, 2.1), "unit": "m", "source": "table (0.75 m) and box to a ceiling at 2.3 to 2.9 m; assumed"},
    "dark": {"value": 0.05, "range": (0.01, 0.2), "unit": "lx", "source": "light left on the ceiling in a dark room; moonlight is about 0.1 to 0.3; assumed, not measured"},
}
NOISE = {"dips are seen from about": {"sd": 5.0, "unit": "%", "what": "smallest dip that an eye picks out in dim light, one standard step: assumed, not measured"}}
SEE_DIP, SMUDGE, SEE_LIGHT = 0.30, 0.20, 0.5     # a plain dip; no dip worth counting; dot at least this share of the light round it


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


def overlap(a, b, s):
    """area shared by two discs of width a and b whose middles are s apart"""
    r, q = max(a, b) / 2, min(a, b) / 2
    if s >= r + q:
        return 0.0
    if s <= r - q:
        return math.pi * q * q
    x = (s * s + q * q - r * r) / (2 * s * q)
    y = (s * s + r * r - q * q) / (2 * s * r)
    x, y = max(-1, min(1, x)), max(-1, min(1, y))
    k = max(0.0, (-s + q + r) * (s + q - r) * (s - q + r) * (s + q + r))
    return q * q * math.acos(x) + r * r * math.acos(y) - 0.5 * math.sqrt(k)


def light(p, u, holes, cap, D=None):
    """lux at the ceiling point that the straight line from the lamp's middle through plate point u reaches; holes, u in mm on the plate"""
    D = 1000 * p["ceiling"] if D is None else D
    d = p["plate_z"] - p["led_z"] - (p["gap"] if cap else 0.0)
    h, S = p["hole"] - p["shrink"], (p["cap_hole"] - p["shrink"] if cap else p["torch"])
    cd = p["lumens"] * (p["beam"] + 1) / (2 * math.pi)
    lum = cd / (math.pi / 4 * p["torch"] ** 2)          # candela per mm2 of the torch
    k = (D + d) / D                                     # a hole drawn back from the ceiling point onto the lamp
    ux, uy = u[0] + p["off_box"], u[1]
    c = d / math.hypot(d, math.hypot(ux, uy))
    a = sum(overlap(S, h * k, math.hypot(u[0] - x, u[1] - y) * k) for x, y in holes)
    t = math.hypot(ux, uy) / d
    a *= overlap(h, h, t * p.get("plate_skin", p["skin"])) / (math.pi / 4 * h * h)             # the plate's own thickness shades slanting light
    if cap:     # the cap's thickness, and how much of its hole sees the torch from there
        a *= overlap(S, S, t * p["skin"]) / (math.pi / 4 * S * S)
        a *= overlap(p["torch"], S, t * p["gap"] + p["off_cap"]) / (math.pi / 4 * S * S)
    return lum * a * c ** (3 + p["beam"]) / ((D + d) / 1000) ** 2


def ring(p):
    q = p["pitch"]
    return [(0.0, 0.0)] + [(q * math.cos(math.pi / 3 * i), q * math.sin(math.pi / 3 * i)) for i in range(6)]


def dip(p, cap):
    """dark gap between two neighbours, as a share of what the eye gets from the fainter of the two dots"""
    H = ring(p)
    c = min(light(p, H[1], H, cap), light(p, H[2], H, cap))
    m = light(p, ((H[1][0] + H[2][0]) / 2, (H[1][1] + H[2][1]) / 2), H, cap)
    return max(0.0, (c - m) / (c + p["dark"]))


def shows(p, cap, far=False):
    """light of a dot against the light that is left in the room"""
    x = p["far_star"] if far else p["pitch"]
    return light(p, (x, 0.0), [(x, 0.0)], cap) / (p["dark"] + 0.005)


def width(p, cap, D, level=0.2):
    """mm across the dot of one lone hole on a paper D mm above the plate, out to `level` of its middle"""
    H, top = [(0.0, 0.0)], light(p, (0.0, 0.0), [(0.0, 0.0)], cap, D)
    lo, hi = 0.0, 20.0
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if light(p, (0.0, m), H, cap, D) > level * top else (lo, m)
    d = p["plate_z"] - p["led_z"] - (p["gap"] if cap else 0.0)
    return 2 * lo * (D + d) / d


RESULTS = {
    "bare": ("dip between two dots of the ring, no cap", lambda p: 100 * dip(p, False), "%"),
    "cap": ("dip between two dots of the ring, with the cap", lambda p: 100 * dip(p, True), "%"),
    "lux_bare": ("light in a lone star, no cap", lambda p: light(p, (10.0, 0.0), [(10.0, 0.0)], False), "lx"),
    "lux_cap": ("light in a lone star, with the cap", lambda p: light(p, (10.0, 0.0), [(10.0, 0.0)], True), "lx"),
    "star_bare": ("width of a star on the ceiling, no cap", lambda p: width(p, False, 1000 * p["ceiling"]) / 10, "cm"),
    "star_cap": ("width of a star on the ceiling, with the cap", lambda p: width(p, True, 1000 * p["ceiling"]) / 10, "cm"),
    "paper_10": ("9-12: dot on a paper 10 cm above the box, cap on", lambda p: width(p, True, 100.0), "mm"),
    "paper_30": ("9-12: dot on a paper 30 cm above the box, cap on", lambda p: width(p, True, 300.0), "mm"),
}
WAYS = {
    "this card": {},
    "ring holes further apart, 3.6 mm": {"pitch": 3.6},
    "ring holes closer, 2.3 mm": {"pitch": 2.3},
    "cap hole 1.0 mm": {"cap_hole": 1.0},
    "cap hole 3 mm": {"cap_hole": 3.0},
    "star holes 1.0 mm": {"hole": 1.0},
    "thick star box: 1.2 mm of plastic at every hole": {"plate_skin": 1.2, "pitch": 2.8},
    "a room that is only half dark (0.5 to 3 lx)": {"dark": (0.5, 3.0)},
    "that same room, a white paper 30 cm above the box": {"dark": (0.5, 3.0), "ceiling": 0.3},
    "phones with a very small torch, 2 to 2.6 mm": {"torch": (2.0, 2.6)},
    "small torch under a scrap of thin white paper, dots caught on a white paper 30 cm above the box": {"torch": (6.0, 10.0), "lumens": (1.5, 12.0), "beam": (0.8, 1.2), "ceiling": 0.3},
}


def draw(rng, over=None):
    p = base()
    for k, v in ASSUMPTIONS.items():
        p[k] = rng.uniform(*v["range"])
    for k, v in (over or {}).items():
        p[k] = rng.uniform(*v) if isinstance(v, tuple) else v
    return p


def homes(way=None, n=2000, seed=20261230):
    rng, sd = random.Random(seed), list(NOISE.values())[0]["sd"] / 100
    c = dict(smudge=0, seven=0, both=0, all_stars=0)
    keep = {k: [] for k in ("lux_cap", "star_bare", "star_cap", "ratio", "p10", "p30", "grow")}
    grow_ok = 0
    for _ in range(n):
        p = draw(rng, WAYS[way] if way else None)
        e = rng.gauss(0, sd)
        bright = shows(p, False) >= SEE_LIGHT
        a = bright and dip(p, False) + e < SMUDGE
        b = shows(p, True) >= SEE_LIGHT and dip(p, True) + e >= SEE_DIP
        c["smudge"] += a; c["seven"] += b; c["both"] += a and b
        c["all_stars"] += shows(p, True, far=True) >= SEE_LIGHT
        keep["lux_cap"].append(RESULTS["lux_cap"][1](p))
        w0, w1 = RESULTS["star_bare"][1](p), RESULTS["star_cap"][1](p)
        keep["star_bare"].append(w0); keep["star_cap"].append(w1); keep["ratio"].append(w0 / w1)
        x, y = (width(p, True, D * rng.uniform(0.93, 1.07)) + rng.gauss(0, 1.0) for D in (100.0, 300.0))
        keep["p10"].append(x); keep["p30"].append(y); keep["grow"].append(y / x)
        grow_ok += y - x >= 3
    f = lambda x, s: sorted(x)[int(s * (len(x) - 1))]
    out = {k: v / n for k, v in c.items()}
    out["paper_grows"] = grow_ok / n
    out.update({k: [f(v, .05), f(v, .5), f(v, .95)] for k, v in keep.items()})
    return out


def extra(ex, p0, seed):
    r, v = ex.observable(100 * (dip(p0, True) - dip(p0, False)), 5 * math.sqrt(2))
    L = ["## What the child can see", "", f"Dip with the cap minus dip without it: {100 * (dip(p0, True) - dip(p0, False)):.0f} points, {r:.1f} times the eye's own step: {v}.",
         "", "## Simulated homes (2000 each, every assumption varied at once)", "",
         "| arrangement | no cap: one smudge | cap: seven dots | both, so the change is seen | furthest star of the Plough shows with the cap |", "|---|---|---|---|---|"]
    for w in WAYS:
        h = homes(None if w == "this card" else w)
        L.append(f"| {w} | {100 * h['smudge']:.0f} % | {100 * h['seven']:.0f} % | {100 * h['both']:.0f} % | {100 * h['all_stars']:.0f} % |")
    a = homes()
    t = lambda k, n=1: f"{a[k][0]:.{n}f} to {a[k][2]:.{n}f}"
    L += ["", f"9 of 10 homes: a star on the ceiling is {t('star_bare')} cm across without the cap and {t('star_cap')} cm with it, {t('ratio')} times narrower. Light in a star with the cap: {t('lux_cap', 2)} lx.",
          "", f"9-12, paper above the box, cap on: {t('p10', 0)} mm at 10 cm, {t('p30', 0)} mm at 30 cm, {t('grow')} times as wide; 3 mm or more wider in {100 * a['paper_grows']:.0f} % of homes.",
          "", "The effect is modelled, not bench-tested."]
    return L
