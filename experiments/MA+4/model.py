"""MA+4 expected-result model: does the woven bridge stand, does it carry a pot of water, and what is left when one cross stick goes?
Read by tools/expect.py; imported by cad/ma_plus_4.py, which owns no size of the weave that is not here.

The bridge, seen from the side: three pairs of long sticks and three cross sticks (left, middle, right).
  pair 2 (level, in the middle) lies over the left and the right cross stick and under the middle one;
  pair 1 (left) stands on the table, goes under the left cross stick and over the middle one; pair 3 is its mirror image.
Physics. Rigid sticks. Every contact can only push, never pull, and rubs with the friction number mu. A cross stick in a round-bottomed
notch can also push on the notch's side, up to the lip. The bridge stands if a set of such pushes balances every stick (a linear
programme, solved with scipy). Friction is NOT needed when the sticks have notches; with plain sticks it is the only thing that holds.
"""
import math
import random

import numpy as np
from scipy.optimize import linprog

G0 = 9.81e-3   # N per gram

# ---- sizes of the weave (mm); the CAD reads them from here ----
S = 48.0          # middle notch to end notch, along the stick
OV = 28.0         # end notch to the end of the stick
T_ST = 8.0        # long stick: height
W_ST = 6.0        # long stick: width
D_ROD = 8.0       # cross stick: diameter
DEP = 2.0         # depth of every notch
R_END = 2.5       # rounding of the four corners of a long stick, seen from the side
NOTCH_CLEAR = 0.40   # free fit: notch diameter minus cross-stick diameter
LANES = {2: 14.0, 1: 21.0, 3: 28.0}   # middle of each long stick from the centre line: pair 2 inside, then 1, then 3

META = {
    "exp": "MA+4", "title": "The Bridge That Holds Itself Up",
    "response": "height of the bridge's highest point above the table",
    "unit": "mm",
    "booklet_says": "The bridge of 9 sticks stands and carries a pot with 200 ml of water. Without the middle cross stick all the others drop into a flat pile.",
}

INPUTS = {
    "S": {"value": S, "unit": "mm", "note": "middle notch to end notch (CAD)"},
    "OV": {"value": OV, "unit": "mm", "note": "end notch to stick end (CAD)"},
    "long_g": {"value": 8.7, "unit": "g", "note": "one long stick (CAD, solid volume)"},
    "rod_g": {"value": 4.9, "unit": "g", "note": "one cross stick (CAD, solid volume)"},
    "deck_g": {"value": 17.6, "unit": "g", "note": "deck (CAD, solid volume)"},
    "NOTCH": {"value": 1, "unit": "", "note": "1 = notched sticks, 0 = plain sticks"},
}

ASSUMPTIONS = {
    "t": {"value": T_ST, "range": (T_ST - 0.15, T_ST + 0.15), "unit": "mm", "source": "printer variation of 0.15 mm"},
    "d": {"value": D_ROD, "range": (D_ROD - 0.15, D_ROD + 0.15), "unit": "mm", "source": "printer variation of 0.15 mm"},
    "dep": {"value": DEP, "range": (DEP - 0.15, DEP + 0.15), "unit": "mm", "source": "printer variation of 0.15 mm"},
    "mu": {"value": 0.30, "range": (0.15, 0.45), "unit": "-", "source": "PLA on PLA: assumed, not measured"},
    "mu_table": {"value": 0.30, "range": (0.10, 0.60), "unit": "-", "source": "stick ends on wood, laminate, glass or cloth: assumed, not measured"},
    "tilt": {"value": 0.0, "range": (-1.5, 1.5), "unit": "deg", "source": "table out of level: assumed"},
    "water_ml": {"value": 200.0, "range": (170.0, 230.0), "unit": "ml", "source": "the card asks for 200 ml, poured by a family"},
    "pot_g": {"value": 12.0, "range": (6.0, 25.0), "unit": "g", "source": "empty yoghurt pot: assumed"},
    "off_x": {"value": 0.0, "range": (-9.0, 9.0), "unit": "mm", "source": "pot set down off the middle of the ring on the deck, along the bridge: assumed"},
    "off_y": {"value": 0.0, "range": (-9.0, 9.0), "unit": "mm", "source": "the same, across the bridge: assumed"},
    "touch": {"value": 0.0, "range": (-0.4, 0.4), "unit": "N", "source": "a sideways touch along the bridge while the pot is let go: assumed"},
}

NOISE = {"height": {"sd": 2.0, "unit": "mm", "what": "a child holds a ruler upright beside the bridge and reads the highest point: assumed, not measured"}}


# ---------------------------------------------------------------- geometry (side view: x along the bridge, z up)
def q_of(p):
    """middle line of a long stick to the middle of a cross stick lying at the bottom of its notch"""
    return p["t"] / 2 + p["d"] / 2 - p["NOTCH"] * p["dep"]


def rot(v, a):
    return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))


def pose(p, frames=3):
    """angle and middle of each pair, middle of each cross stick; the table is z = 0.
    frames=2: the bridge that is left when the LEFT cross stick has gone (pairs 2 and 3, middle and right cross stick)."""
    s, q = p["S"], q_of(p)
    b = 2 * math.atan(2 * q / s)
    ang = {1: b, 2: 0.0, 3: -b}
    mid = {2: (0.0, 0.0)}
    C = {"M": (0.0, q), "L": (-s, -q), "R": (s, -q)}
    for k, c in ((1, "L"), (3, "R")):
        o = rot((0.0, q), ang[k])                       # the cross stick lies in the top notch of pair k
        mid[k] = (C[c][0] - o[0], C[c][1] - o[1])
    turn = 0.0
    if frames == 2:                                     # both feet on the table: turn the whole by half an angle
        a = foot_of(p, mid[2], ang[2], -1)
        c = foot_of(p, mid[3], ang[3], 1)
        turn = -math.atan2(c[1] - a[1], c[0] - a[0])
        ang = {k: v + turn for k, v in ang.items() if k != 1}
        mid = {k: rot(v, turn) for k, v in mid.items() if k != 1}
        C = {k: rot(v, turn) for k, v in C.items() if k != "L"}
    foot = foot_of(p, mid[3], ang[3], 1)
    dz = -foot[1]
    mid = {k: (v[0], v[1] + dz) for k, v in mid.items()}
    C = {k: (v[0], v[1] + dz) for k, v in C.items()}
    return ang, mid, C


def foot_of(p, m, a, sg):
    """lowest point of the outer end (sg = -1 left, +1 right) of a long stick with its middle at m, turned by a"""
    c = _w(m, a, (sg * (p["S"] + p["OV"] - R_END), -p["t"] / 2 + R_END))
    return (c[0], c[1] - R_END)


def top_of(p, m, a, sg):
    """highest point of an end of a long stick"""
    c = _w(m, a, (sg * (p["S"] + p["OV"] - R_END), p["t"] / 2 - R_END))
    return (c[0], c[1] + R_END)


def _w(m, a, v):
    r = rot(v, a)
    return (m[0] + r[0], m[1] + r[1])


def tip(p, k, frames=3):
    """highest point of the inner end of pair 1 or 3: the deck lies on these"""
    ang, mid, _ = pose(p, frames)
    sg = 1 if k == 1 else -1
    return top_of(p, mid[k], ang[k], sg)


def height(p):
    return tip(p, 1)[1]


def span(p):
    ang, mid, _ = pose(p)
    return 2 * foot_of(p, mid[3], ang[3], 1)[0]


def headroom(p):
    """table to the underside of the level pair"""
    return pose(p)[1][2][1] - p["t"] / 2


def flat_pile(p):
    """highest point when the middle cross stick is gone: pairs 1 and 3 flat on the table, the two cross sticks on them, pair 2 on top"""
    return 2 * p["t"] + p["d"] - 2 * p["NOTCH"] * p["dep"]


def small_bridge(p):
    ang, mid, _ = pose(p, 2)
    return max(top_of(p, mid[3], ang[3], -1)[1], top_of(p, mid[2], ang[2], 1)[1])


# ---------------------------------------------------------------- does it stand?
OVER = {("L", 2), ("R", 2), ("M", 1), ("M", 3)}      # (cross stick, pair): the pair lies OVER this cross stick
UNDER = {("L", 1), ("R", 3), ("M", 2)}


def stands(p, gone=None, load=True, frames=3, full=False):
    """True if pushes and friction can balance every stick. gone: a cross stick that has been taken out ('M', 'L', 'R')."""
    ang, mid, C = pose(p, frames)
    tl = math.radians(p["tilt"])
    down = lambda g: (g * G0 * math.sin(tl), -g * G0 * math.cos(tl))
    bodies = [k for k in ang] + [c for c in C if c != gone]
    ix = {b: i for i, b in enumerate(bodies)}
    ctr = {**{k: mid[k] for k in ang}, **{c: C[c] for c in C}}
    ext = np.zeros((len(bodies), 3))

    def push(b, pt, f):
        i = ix[b]
        ext[i, 0] += f[0]; ext[i, 1] += f[1]
        ext[i, 2] += (pt[0] - ctr[b][0]) * f[1] - (pt[1] - ctr[b][1]) * f[0]

    for b in bodies:
        push(b, ctr[b], down(2 * p["long_g"] if b in ang else p["rod_g"]))
    if load:                                            # pot and deck on the inner ends of pairs 1 and 3 (lever rule)
        a, c = tip(p, 1), tip(p, 3)
        w = p["water_ml"] + p["pot_g"]
        cg_h = 45.0                                     # middle of the water above the deck
        x = p["off_x"] + cg_h * math.tan(tl)
        sh = (x * w / (w + p["deck_g"]) - c[0]) / (a[0] - c[0])
        tot = w + p["deck_g"]
        if not 0 <= sh <= 1:
            return (False, None) if full else False
        sh += p["touch"] * cg_h / (tot * G0) / (a[0] - c[0])
        if not 0 <= sh <= 1:
            return (False, None) if full else False
        for k, pt, f in ((1, a, sh), (3, c, 1 - sh)):
            g = down(tot * f)
            push(k, pt, (g[0] + p["touch"] / 2, g[1]))
    cols, tag = [], []

    def ray(on, back, pt, f, name):
        col = np.zeros((len(bodies), 3))
        for b, sg in ((on, 1), (back, -1)):
            if b is None:
                continue
            i = ix[b]
            col[i, 0] += sg * f[0]; col[i, 1] += sg * f[1]
            col[i, 2] += sg * ((pt[0] - ctr[b][0]) * f[1] - (pt[1] - ctr[b][1]) * f[0])
        cols.append(col.ravel()); tag.append(name)

    lip = math.acos(1 - p["dep"] / ((p["d"] + NOTCH_CLEAR) / 2)) if p["NOTCH"] else 0.0
    for c, k in sorted(OVER | UNDER):
        if c not in ix or k not in ix:
            continue
        nz = 1 if (c, k) in OVER else -1                # the way the cross stick pushes the pair
        for f in (np.linspace(-lip, lip, 9) if p["NOTCH"] else (0.0,)):
            u = rot((math.sin(f), nz * math.cos(f)), ang[k])
            pt = (C[c][0] + p["d"] / 2 * u[0], C[c][1] + p["d"] / 2 * u[1])
            for m in (-p["mu"], p["mu"]):
                ray(k, c, pt, (u[0] - m * u[1], u[1] + m * u[0]), (c, k))
    feet = [(1, -1), (3, 1)] if frames == 3 else [(2, -1), (3, 1)]
    for k, sg in feet:
        pt = foot_of(p, mid[k], ang[k], sg)
        for m in (-p["mu_table"], p["mu_table"]):
            ray(k, None, pt, (m, 1.0), ("foot", k))
    A = np.array(cols).T
    scale = np.tile([1.0, 1.0, 1 / 20.0], len(bodies))
    r = linprog(np.ones(A.shape[1]), A_eq=A * scale[:, None], b_eq=-ext.ravel() * scale, bounds=(0, None), method="highs")
    if not full:
        return r.status == 0
    F = {}
    if r.status == 0:
        for n, x in zip(tag, r.x):
            F[n] = F.get(n, 0.0) + x
    return r.status == 0, F


def bending(p, load_n):
    """largest bending stress (MPa) in a long stick, load_n (N) pressed on the middle of the deck: at the top notch of pair 1"""
    ang = pose(p)[0][1]
    m = load_n / 4 * math.cos(ang) * (p["S"] + p["OV"])                       # one foot of four, lever foot to middle notch
    h = p["t"] - p["dep"]
    return m / (W_ST * h ** 2 / 6)


def pot_steady(p):
    """the pot and deck stay on the four stick ends: middle of the weight inside them, table tilt and a sideways touch included"""
    x1, x3 = tip(p, 1)[0], tip(p, 3)[0]
    w = (p["water_ml"] + p["pot_g"]) * G0
    lean = 45.0 * (math.tan(math.radians(p["tilt"])) + p["touch"] / w)
    x = (p["off_x"] + lean)
    return x3 < x < x1 and abs(p["off_y"]) < LANES[1]


RESULTS = {
    "height": ("highest point of the bridge above the table", height, "mm"),
    "span": ("foot to foot", span, "mm"),
    "headroom": ("table to the underside of the level pair", headroom, "mm"),
    "flat_pile": ("highest point without the middle cross stick (flat pile)", flat_pile, "mm"),
    "drop": ("how far the top comes down", lambda p: height(p) - flat_pile(p), "mm"),
    "small_bridge": ("highest point of the small bridge left without an END cross stick", small_bridge, "mm"),
    "stick_ends": ("half the distance between the stick ends the deck lies on", lambda p: tip(p, 1)[0], "mm"),
    "stress_50N": ("bending of a long stick at a 50 N push", lambda p: bending(p, 50.0), "MPa"),
}


def homes(p0, seed, n=2000):
    rng, out = random.Random(seed), []
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        plain, ice = dict(p, NOTCH=0), dict(p, mu_table=0.0, mu=0.0, tilt=0.0, touch=0.0)
        grip = dict(plain, mu_table=1.0)
        sd = NOISE["height"]["sd"]
        h, f, sm = height(p), flat_pile(p), small_bridge(p)
        out.append({"notched": stands(p), "no_touch": stands(dict(p, touch=0.0)), "empty": stands(p, load=False), "steady": pot_steady(p), "plain": stands(plain), "plain_grip": stands(grip),
                    "plain_empty": stands(plain, load=False),
                    "no_friction": stands(ice), "no_middle": stands(p, gone="M", load=False), "small": stands(p, frames=2, load=False),
                    "h": h, "f": f, "s": sm, "read_h": h + rng.gauss(0, sd), "read_f": f + rng.gauss(0, sd), "read_s": sm + rng.gauss(0, sd)})
    return out


def extra(ex, p0, seed):
    out = homes(p0, seed)
    n = len(out)
    pct = lambda k: ex.fmt(100.0 * sum(1 for o in out if o[k]) / n, 1)
    q = lambda k, f: str(round(sorted(o[k] for o in out)[int(f * (n - 1))]))
    sd = NOISE["height"]["sd"] * 2 ** 0.5
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    h, f, sm = height(p0), flat_pile(p0), small_bridge(p0)
    for name, e in (("whole bridge against the flat pile", h - f), ("small bridge (an end cross stick gone) against the flat pile", sm - f),
                    ("whole bridge against the small bridge", h - sm)):
        r, v = ex.observable(e, sd)
        L.append(f"| {name} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 1)} mm | {r:.1f} | {v} |")
    ok, F = stands(p0, full=True)
    L += ["", f"## Simulated homes ({n}, every assumption drawn over its range at once)", "",
          "| arrangement | share of homes in which it stands |", "|---|---|",
          f"| **chosen: notched sticks, pot with about 200 ml on the deck** | {pct('notched')} % |",
          f"| the same, nothing on it | {pct('empty')} % |",
          f"| the same, with no friction anywhere (sticks and table like ice, level table, no touch) | {pct('no_friction')} % |",
          f"| smooth round cross sticks and long sticks without notches, with the pot (they roll) | {pct('plain')} % |",
          f"| the same without notches, nothing on them | {pct('plain_empty')} % |",
          f"| the same without notches, feet held by stops, with the pot | {pct('plain_grip')} % |",
          f"| notched sticks, middle cross stick taken out | {pct('no_middle')} % |",
          f"| notched sticks, an end cross stick taken out: the smaller bridge | {pct('small')} % |", "",
          "- The homes that fail with the pot: a very slippery table and a firm sideways touch together. The feet slide along the table. "
          f"Without the touch it stands in {pct('no_touch')} % of homes.",
          f"- Pot steady on the four stick ends: {pct('steady')} % of homes.",
          f"- Read by a child: whole bridge {q('read_h', .05)} to {q('read_h', .95)} mm, flat pile {q('read_f', .05)} to {q('read_f', .95)} mm, "
          f"small bridge {q('read_s', .05)} to {q('read_s', .95)} mm (9 of 10 homes).",
          "- The middle home, with the pot: " + ", ".join(f"{a} on pair {b}: {x:.1f} N" if a != "foot" else f"foot of pair {b}: {x:.1f} N" for (a, b), x in sorted(F.items(), key=str)) + ".",
          "", "All results are modelled, not bench-tested."]
    return L
