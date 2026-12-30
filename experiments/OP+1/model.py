"""OP+1 expected-result model: how dark the window gets when the top film is turned, and at which number a child finds the darkest place.
Read by tools/expect.py. Sizes: experiments/OP+1/cad/op_plus_1.py.

Light from a white screen goes through film 1 (in the base), then film 2 (in the dial), to the eye. Film 1 lies still, so everything in front of
it only changes how bright the window is, not where it is darkest.
A film passes the share k1 of light that wobbles along its own direction and k2 = k1 / quality of light that wobbles across it.
Between two films turned by d the light along film 1's direction splits as cos^2 d (passed by film 2) and sin^2 d (stopped): Malus's law.
A screen's light may already wobble one way (share `dop`, direction `screen_dir`): if film 1 lies across it, the window stays dark whatever the
dial does. So the whole window is first turned on the screen until it is brightest. (Compared: white paper on the screen, which mixes the light.)
Room light mirrored by the top film is added to everything the eye sees, so a bright room washes the dark out.
Seen brightness is CIE lightness L* (0 black, 100 = the lit screen beside the window).
"""
import cmath
import math
import random

META = {
    "exp": "OP+1", "title": "The Turn-Dark Window",
    "response": "clock number at which the window looks darkest, dial turned clockwise from 12 to 6",
    "unit": "numbers on the clock (1 = 30 degrees)",
    "booklet_says": "Darkest at 3 and at 9, a quarter turn from 12. Brightest at 12 and at 6.",
}

INPUTS = {
    "step": {"value": 30.0, "unit": "degrees", "note": "one number on the base (CAD)"},
}

ASSUMPTIONS = {
    "k1": {"value": 0.80, "range": (0.70, 0.88), "unit": "share", "source": "polarising film, light along its direction that gets through: assumed for ordinary plastic film, not measured"},
    "quality": {"value": 300.0, "range": (50.0, 2000.0), "unit": "times", "source": "along / across, from poor to good film: assumed, not measured"},
    "cut": {"value": 0.0, "range": (-4.0, 4.0), "unit": "degrees", "source": "the two pieces cut askew to each other, with scissors along pencil lines: assumed"},
    "askew_base": {"value": 0.0, "range": (-4.5, 4.5), "unit": "degrees", "source": "film 1 lying askew in its pocket: 2.4 at most in the CAD for a piece 0.8 mm small, 4.5 allowed here"},
    "askew_dial": {"value": 0.0, "range": (-4.5, 4.5), "unit": "degrees", "source": "film 2 lying askew in its pocket: as film 1"},
    "screen": {"value": 450.0, "range": (250.0, 700.0), "unit": "cd/m2", "source": "white screen of a phone or tablet at full brightness, indoors: assumed"},
    "paper": {"value": 0.20, "range": (0.12, 0.30), "unit": "share", "source": "light that comes through one sheet of white printer paper: assumed"},
    "paper_keeps": {"value": 0.15, "range": (0.0, 0.30), "unit": "share", "source": "one-way wobble that survives the paper: assumed"},
    "dop": {"value": 0.7, "range": (0.0, 1.0), "unit": "share", "source": "how much of the bare screen's light wobbles one way. Homes: half have 0.9 to 1 (many flat LCD screens), half 0 to 0.6: assumed"},
    "screen_dir": {"value": 45.0, "range": (0.0, 180.0), "unit": "degrees", "source": "direction of that wobble to the 12. Homes: 0, 45, 90 or 135, 5 either way: assumed"},
    "set_off": {"value": 10.0, "range": (0.0, 25.0), "unit": "degrees", "source": "how far from its brightest place the whole window is left on the screen: assumed"},
    "room": {"value": 100.0, "range": (30.0, 400.0), "unit": "lux", "source": "a room with the curtains drawn or the lamp off, up to an ordinary lit room: assumed"},
    "mirror": {"value": 0.07, "range": (0.04, 0.10), "unit": "share", "source": "room light mirrored by the film's faces: assumed"},
}

NOISE = {
    "see": {"sd": 3.0, "unit": "L*", "what": "comparing two brightnesses from memory while turning: assumed, not measured"},
    "turn": {"sd": 4.0, "unit": "degrees", "what": "stopping the dial and reading the pointer: assumed"},
}

BRIGHT_ROOM = (1000.0, 4000.0)       # lux beside a sunny window


def through(p, turn, films=2, paper=False, align=True):
    """share of the screen's light that gets through, dial turned by `turn` degrees from 12"""
    P = p["dop"] * (p["paper_keeps"] if paper else 1.0)
    k1, k2 = p["k1"], p["k1"] / p["quality"]
    a = p["askew_base"] if films == 2 else turn + p["askew_dial"]
    off = p["set_off"] if align else a - p["screen_dir"]
    along = 0.5 * (1 + P * math.cos(2 * math.radians(off)))
    A, B = k1 * along, k2 * (1 - along)
    if films == 2:
        c = math.cos(math.radians(turn + p["cut"] + p["askew_dial"] - p["askew_base"])) ** 2
        A, B = A * (k1 * c + k2 * (1 - c)), B * (k1 * (1 - c) + k2 * c)
    return (A + B) * (p["paper"] if paper else 1.0)


def veil(p):
    """room light mirrored into the eye: a white ceiling (share 0.7) seen in the film, cd/m2"""
    return 0.7 * p["room"] / math.pi * p["mirror"]


def seen(p, turn, **kw):
    return p["screen"] * through(p, turn, **kw) + veil(p)


def lightness(y, white):
    r = min(1.0, max(0.0, y / white))
    return 116 * r ** (1 / 3) - 16 if r > 0.008856 else 903.3 * r


def white(p, paper=False):
    return p["screen"] * (p["paper"] if paper else 1.0) + veil(p)


def shade(p, turn, **kw):
    return lightness(seen(p, turn, **kw), white(p, kw.get("paper", False)))


def darkest(p, **kw):
    """angle from 12 of the darkest place in the first half turn, no noise"""
    return min(range(0, 181), key=lambda t: seen(p, t, **kw))


def ideal(turn):
    """share of the brightest light, perfect films"""
    return math.cos(math.radians(turn)) ** 2


def numbers():
    """the numbers the card quotes, on the clock"""
    n = {h: ideal(30.0 * h) for h in range(1, 13)}
    lo, hi = min(n.values()), max(n.values())
    dark = [h for h in n if n[h] < lo + 1e-9]
    bright = [h for h in n if n[h] > hi - 1e-9]
    return {"dark": dark, "bright": bright, "dark_first": dark[0], "dark_second": dark[1], "bright_far": bright[0],
            "percent_at_1": round(100 * n[1]), "percent_at_2": round(100 * n[2]), "percent_half_way": round(100 * ideal(45.0))}


RESULTS = {
    "bright": ("lightness at 12", lambda p: shade(p, 0), "L*"),
    "at1": ("lightness at 1", lambda p: shade(p, 30), "L*"),
    "at2": ("lightness at 2", lambda p: shade(p, 60), "L*"),
    "dark": ("lightness at 3", lambda p: shade(p, 90), "L*"),
    "again": ("lightness at 6", lambda p: shade(p, 180), "L*"),
    "ratio": ("times less light at the darkest place than at 12", lambda p: seen(p, 0) / seen(p, darkest(p)), "times"),
    "where": ("darkest place", lambda p: darkest(p) / 30.0, "clock number"),
}

ARRANGEMENTS = [
    ("**this card:** two films, whole window first turned to its brightest place", {}, {}),
    ("the same beside a sunny window", {"_room": BRIGHT_ROOM}, {}),
    ("two films, window put down once, any way round", {}, {"align": False}),
    ("two films, white paper on the screen", {}, {"paper": True, "align": False}),
    ("two films, white paper, beside a sunny window", {"_room": BRIGHT_ROOM}, {"paper": True, "align": False}),
    ("one film on the bare screen (the prepared spec's first test)", {}, {"films": 1, "align": False}),
]


def home(rng, p0, change=None):
    p = dict(p0)
    for k, a in ASSUMPTIONS.items():
        lo, hi = a["range"]
        p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi))) if k in ("quality", "room") else rng.uniform(lo, hi)
    p["dop"] = rng.uniform(0.9, 1.0) if rng.random() < 0.5 else rng.uniform(0.0, 0.6)
    p["screen_dir"] = rng.choice((0.0, 45.0, 90.0, 135.0)) + rng.uniform(-5.0, 5.0)      # along, across or slantwise on the phone
    ch = dict(change or {})
    if "_room" in ch:
        p["room"] = rng.uniform(*ch.pop("_room"))
    p.update(ch)
    return p


def homes(p0, seed, change=None, kw=None, n=4000):
    """each home: a child turns from 12 to 6 in small steps, remembers the darkest place and reads the number"""
    rng, kw, out = random.Random(seed), kw or {}, []
    for _ in range(n):
        p = home(rng, p0, change)
        best = min(range(0, 181, 5), key=lambda t: shade(p, t, **kw) + rng.gauss(0, NOISE["see"]["sd"]))
        got = best + rng.gauss(0, NOISE["turn"]["sd"])
        ys = [seen(p, t, **kw) for t in range(0, 181, 5)]
        ls = [shade(p, t, **kw) for t in range(0, 181, 5)]
        out.append({"number": round(got / 30.0), "angle": got, "ratio": max(ys) / min(ys), "drop": max(ls) - min(ls), "bright": max(ys), "p": p})
    return out


def works(h):
    """clearly dark (at least 4 times less light, 25 steps of lightness), bright enough to see, and darkest nearest to 3"""
    return h["ratio"] >= 4 and h["drop"] >= 25 and h["bright"] >= 5 and h["number"] == 3


# ------------------------------------------------------------------ 9-12 extra: layers of clear tape on a clear lid
TAPE = {"per_layer": (100.0, 500.0), "plain": 0.15, "lid": (0.0, 300.0)}
TAPE_SOURCE = ("one layer of shiny clear tape delays one half of the light by 100 to 500 nm, 15 % of tapes by almost nothing (0 to 20 nm), the lid by 0 to 300 nm "
               "in any direction: assumed, not measured")
WAVES = {"R": (590, 610, 630), "G": (520, 540, 560), "B": (445, 460, 475)}


def retarder(delay, angle, wave):
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    e = cmath.exp(1j * math.pi * delay / wave)
    f = e.conjugate()
    return ((e * c * c + f * s * s, (e - f) * c * s), ((e - f) * c * s, e * s * s + f * c * c))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def colour(layers, delay, angle, lid, lid_angle, haze):
    """Lab colour between two films at the dark setting"""
    rgb = []
    for ws in WAVES.values():
        v = 0.0
        for w in ws:
            m = mul(retarder(layers * delay, angle, w), retarder(lid, lid_angle, w))
            v += abs(m[1][0]) ** 2
        rgb.append(min(1.0, v / len(ws) + haze))
    r, g, b = rgb
    X, Y, Z = (.4124 * r + .3576 * g + .1805 * b) / .9505, .2126 * r + .7152 * g + .0722 * b, (.0193 * r + .1192 * g + .9505 * b) / 1.089
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return 116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))


def tape_homes(p0, seed, n=3000):
    rng, ok2, ok3, col = random.Random(seed + 7), 0, 0, 0
    for _ in range(n):
        p = home(rng, p0)
        d = rng.uniform(*TAPE["per_layer"]) if rng.random() > TAPE["plain"] else rng.uniform(0, 20)
        lid, la = rng.uniform(*TAPE["lid"]), rng.uniform(0, 180)
        haze = min(1.0, veil(p) / (p["screen"] * p["k1"] ** 2 / 2))
        best = None
        for turn in range(0, 90, 15):          # the child turns the lid until the colours are strongest
            c = [colour(k, d, turn, lid, la + turn, haze) for k in (0, 1, 2, 3)]
            dist = lambda i, j: math.dist(c[i], c[j])
            s = min(dist(1, 2), dist(2, 3), dist(1, 3))
            chroma = max(math.hypot(x[1], x[2]) for x in c[1:])
            two = max(dist(1, 2), dist(2, 3), dist(1, 3))
            if best is None or two > best[1]:
                best = (s, two, chroma)
        ok3 += best[0] >= 20
        ok2 += best[1] >= 20
        col += best[1] >= 20 and best[2] >= 20
    return {"two_differ": 100 * ok2 / n, "all_three_differ": 100 * ok3 / n, "coloured": 100 * col / n}


SEED = 20261126


def nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


def summary():
    out = homes(nominal(), SEED)
    t = tape_homes(nominal(), SEED)
    q = lambda k, x: sorted(o[k] for o in out)[int(x * (len(out) - 1))]
    return {"homes_works_percent": round(100 * sum(map(works, out)) / len(out), 1),
            "times_less_light_p05_p50": [round(q("ratio", .05), 1), round(q("ratio", .5), 1)],
            "darkest_found_at_p05_p95": [round(q("angle", .05) / 30, 2), round(q("angle", .95) / 30, 2)],
            "tape_homes_percent": {k: round(v, 1) for k, v in t.items()}}


def extra(ex, p0, seed):
    f = ex.fmt
    out = homes(p0, seed)
    drop = sorted(o["drop"] for o in out)
    sd = math.sqrt(2) * NOISE["see"]["sd"]
    ang = [o["angle"] / 30 for o in out]
    m = sum(ang) / len(ang)
    s = (sum((a - m) ** 2 for a in ang) / (len(ang) - 1)) ** 0.5
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    for name, e, n, u in (("brightest against darkest, middle home", drop[len(drop) // 2], sd, "L*"), ("brightest against darkest, 5th percentile home", drop[int(.05 * len(drop))], sd, "L*"),
                          ("darkest at 3 against the guess '1'", 2.0, s, "numbers"), ("darkest at 3 against the guess '6'", 3.0, s, "numbers")):
        r, v = ex.observable(e, n)
        L.append(f"| {name} | {f(e, 1)} {u} | {f(n, 2)} {u} | {r:.1f} | {v} |")
    L += ["", f"## Simulated homes ({len(out)} each, every assumption drawn over its range at once)", "",
          "Works = at least 4 times less light at the darkest place, a drop of 25 steps of lightness or more, bright enough (5 cd/m2), and the child's darkest number is 3.", "",
          "| arrangement | works | clearly dark somewhere | child's darkest number is 3 | times less light (5th percentile / middle) |", "|---|---|---|---|---|"]
    for name, ch, kw in ARRANGEMENTS:
        o = homes(p0, seed, ch, kw)
        pc = lambda fn: f(100 * sum(1 for x in o if fn(x)) / len(o), 1)
        r = sorted(x["ratio"] for x in o)
        L.append(f"| {name} | {pc(works)} % | {pc(lambda x: x['ratio'] >= 4 and x['drop'] >= 25 and x['bright'] >= 5)} % | {pc(lambda x: x['number'] == 3)} % | {f(r[int(.05 * len(r))], 1)} / {f(r[len(r) // 2], 1)} |")
    n = numbers()
    L += ["", "## Perfect films: share of the brightest light", "", "| 12 | 1 | half-way between 1 and 2 | 2 | 3 |", "|---|---|---|---|---|",
          f"| 100 % | {n['percent_at_1']} % | {n['percent_half_way']} % | {n['percent_at_2']} % | 0 % |", ""]
    t = tape_homes(p0, seed)
    L += ["## 9–12 extra: 1, 2 and 3 layers of clear tape on a clear lid, dial at the dark setting", "", f"Assumption: {TAPE_SOURCE}. Colours count as different from a CIE Lab distance of 20.", "",
          "| two layer counts look clearly different | and at least one is clearly coloured | all three look clearly different |", "|---|---|---|", f"| {f(t['two_differ'], 1)} % | {f(t['coloured'], 1)} % | {f(t['all_three_differ'], 1)} % |", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
