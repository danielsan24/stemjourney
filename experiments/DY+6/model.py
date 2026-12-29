"""DY+6 expected-result model: how far a flat card glider flies with a light, a middle and a heavy nose clip.
Read by tools/expect.py. Sizes and clip masses: experiments/DY+6/cad/dy_plus_6.py (its assembly_checks compare them with this file).

Physics: a flight in the vertical plane (forward, up, pitch), stepped through time from the hand to the floor.
- The card is a flat plate. The air's push on it stands square to the plate. At a small angle to the airflow it acts near the front (x0, about
  a fifth of the way back); the steeper the plate meets the air, the further back it acts, up to the middle when the plate is square to the air.
- So a plate steadies itself when it balances where that push can reach, between x0 and the middle: that is a glide, with a FLAT back edge.
  Balance too far back (light clip): the nose is pushed up, the plate stops flying and flutters down. Balance in front of x0 (heavy clip):
  the push always turns the nose down, so it dives.
- Low, wide plate: linear part Kp and vortex part Kv of the push (Polhamus-type formula for low, wide wings), stall, drag, damping of the
  pitching, air carried along by the plate (added mass). Every coefficient is a textbook-size assumption, none is measured.
Turning to the side is not simulated: a random share of the distance is taken off instead (turn).
"""
import math
import random

RHO, G = 1.2, 9.81

META = {
    "exp": "DY+6", "title": "The Card-Plate Glider",
    "response": "level distance from the hand to the spot where the glider first touches the floor", "unit": "m",
    "booklet_says": "The middle clip flies farthest: about 2 to 4 m. The light and the heavy clip land about 1 m shorter: the light one swoops and "
                    "flutters down, the heavy one dives.",
}

INPUTS = {
    "clip": {"value": 2.0, "unit": "1/2/3", "note": "the one thing that changes: 1 light, 2 middle, 3 heavy"},
    "flat": {"value": 0.20, "unit": "m", "note": "width between the two folded-up sides"},
    "long": {"value": 0.17, "unit": "m", "note": "front edge to back edge"},
    "side": {"value": 0.03, "unit": "m", "note": "height of each folded-up side"},
    "cut": {"value": 0.10, "unit": "m", "note": "length of the corner cut off each side, from the front"},
    "keel_a": {"value": 0.0070, "unit": "m²", "note": "card of the keel: 10 cm × 7 cm, folded"},
    "keel_x": {"value": 0.10, "unit": "m", "note": "middle of the keel behind the front edge"},
    "flap": {"value": 0.0, "unit": "–", "note": "downward push of a bent-up back edge; 0 = flat (this card), 0.1 = bent up a little"},
}
CLIPS = {1: (5.14, 10.6), 2: (9.95, 13.7), 3: (20.51, 15.4)}      # g, mm of its balance point in front of the card's edge (CAD, 100 % infill)
NAMES = {1: "light clip", 2: "middle clip", 3: "heavy clip"}

ASSUMPTIONS = {
    "gsm": {"value": 0.365, "range": (0.28, 0.45), "unit": "kg/m²", "source": "cereal-box card, about 0.35 to 0.6 mm: assumed, not measured"},
    "v0": {"value": 4.1, "range": (3.2, 5.0), "unit": "m/s", "source": "speed of a gentle, level push: assumed, not measured"},
    "h": {"value": 1.15, "range": (0.90, 1.45), "unit": "m", "source": "shoulder of a child of 6 (0.9) to a grown-up (1.45): assumed"},
    "up": {"value": -1.0, "range": (-8.0, 6.0), "unit": "degrees", "source": "path of the hand, up or down: assumed"},
    "nose": {"value": 2.0, "range": (-2.0, 6.0), "unit": "degrees", "source": "glider's nose above the path of the hand: assumed"},
    "x0": {"value": 0.215, "range": (0.18, 0.25), "unit": "length", "source": "where the air pushes at a small angle; thin-plate theory 0.25, less for a low, wide plate: assumed"},
    "kp": {"value": 0.98, "range": (0.85, 1.10), "unit": "×", "source": "linear push against the low-wide-wing formula: assumed"},
    "kv": {"value": 0.83, "range": (0.60, 1.05), "unit": "×", "source": "vortex push against pi: assumed"},
    "stall": {"value": 29.0, "range": (24.0, 34.0), "unit": "degrees", "source": "angle where a low, wide plate stops flying: assumed"},
    "c90": {"value": 1.25, "range": (1.1, 1.4), "unit": "–", "source": "push on a plate square to the air: assumed"},
    "cd": {"value": 0.06, "range": (0.04, 0.08), "unit": "–", "source": "drag along the plate: card, sides, keel and clip: assumed"},
    "warp": {"value": 0.0, "range": (-0.06, 0.06), "unit": "–", "source": "push from a card that is not quite flat (about 1.5 mm): assumed"},
    "damp": {"value": 0.22, "range": (0.10, 0.35), "unit": "–", "source": "damping of the pitching: assumed"},
    "air": {"value": 0.60, "range": (0.40, 0.80), "unit": "×", "source": "air carried along, share of the 2-D value: assumed"},
    "turn": {"value": 0.0, "range": (0.0, 0.25), "unit": "share", "source": "distance lost at most because the path curves to one side: assumed"},
}

NOISE = {
    "push": {"sd": 0.09, "unit": "× the speed", "what": "one push against the next: assumed, not measured"},
    "up": {"sd": 4.0, "unit": "degrees", "what": "path of the hand, one push against the next: assumed"},
    "nose": {"sd": 3.0, "unit": "degrees", "what": "nose against the path, one push against the next: assumed"},
    "height": {"sd": 0.04, "unit": "m", "what": "height of the hand: assumed"},
    "mark": {"sd": 0.08, "unit": "m", "what": "seeing where it first touched and putting the marker there: assumed"},
}


def card(p):
    """area of all card (m²) and its balance point behind the front edge (m)"""
    a1 = p["flat"] * p["long"]
    tri = 0.5 * p["side"] * p["cut"]
    a2 = 2 * (p["side"] * p["long"] - tri)
    x2 = 2 * (p["side"] * p["long"] ** 2 / 2 - tri * p["cut"] / 3) / a2
    a = a1 + a2 + p["keel_a"]
    return a, (a1 * p["long"] / 2 + a2 * x2 + p["keel_a"] * p["keel_x"]) / a


def balance(p):
    """(share of the length, cm) behind the front edge, and the whole mass in g"""
    a, x = card(p)
    m = a * p["gsm"] * 1000
    c, d = clip(p)
    b = (m * x - c * d / 1000) / (m + c)
    return b / p["long"], b * 100, m + c


def clip(p):
    return p["clips"][int(p["clip"])] if "clips" in p else CLIPS[int(round(p["clip"]))]


def fly(p, dt=0.004, path=None):
    """one flight. Returns level distance (m), angle of the path at the floor (degrees), steepest angle to the air on the way (degrees)"""
    B, c = p["flat"], p["long"]
    a_card, xw = card(p)
    M = a_card * p["gsm"]
    mc, dc = clip(p)[0] / 1000, clip(p)[1] / 1000
    W = M + mc
    xg = (M * xw - mc * dc) / W
    S = B * c
    ma = p["air"] * RHO * math.pi / 4 * c * c * B
    I = M * c * c / 12 + M * (xw - xg) ** 2 + mc * (xg + dc) ** 2 + mc * 0.015 ** 2 + ma * c * c * (1 / 32 + (0.5 - xg / c) ** 2)
    AR = B / c
    Kp = 2 * math.pi * AR / (2 + math.sqrt(AR * AR + 4)) * p["kp"]
    Kv = math.pi * p["kv"]
    st = math.radians(p["stall"])
    x0, c90, cd, damp, cw, cf = p["x0"], p["c90"], p["cd"], p["damp"], p["warp"], p["flap"]

    def acc(u, w, q, th):
        V = math.sqrt(u * u + w * w + 1e-6)
        s, co = w / V, u / V
        al = math.atan2(abs(s), co)
        g = 1 / (1 + math.exp((al - st) / 0.09))
        lin, vor, sq = Kp * s * abs(co), Kv * s * abs(s), c90 * s
        fl = co * abs(co)
        N = g * (lin + vor) + (1 - g) * sq + (cw - cf) * fl
        Mx = g * (lin * x0 + vor * 0.5) + (1 - g) * sq * (0.5 - 0.17 * co) + (0.5 * cw - 0.68 * cf) * fl
        Q = 0.5 * RHO * V * V * S
        mom = Q * (N * xg - Mx * c) - 0.5 * RHO * V * S * c * c * damp * q - 0.5 * RHO * S * c ** 3 * 0.04 * q * abs(q)
        return -q * w - G * math.sin(th) - Q * cd * fl / W, (W * q * u + W * G * math.cos(th) - Q * N) / (W + ma), mom / I

    ao = math.radians(p["nose"])
    th = math.radians(p["up"]) + ao
    u, w, q, x, z, t = p["v0"] * math.cos(ao), p["v0"] * math.sin(ao), 0.0, 0.0, p["h"], 0.0
    amax = vx = vz = 0.0
    while z > 0 and t < 4:
        du, dw, dq = acc(u, w, q, th)
        u2, w2, q2, t2 = u + dt / 2 * du, w + dt / 2 * dw, q + dt / 2 * dq, th + dt / 2 * q
        du, dw, dq = acc(u2, w2, q2, t2)
        u, w, th, q = u + dt * du, w + dt * dw, th + dt * q2, q + dt * dq
        vx, vz = u * math.cos(th) + w * math.sin(th), u * math.sin(th) - w * math.cos(th)
        x, z, t = x + dt * vx, z + dt * vz, t + dt
        if z > 0.1:
            amax = max(amax, abs(math.degrees(math.atan2(w, u))))
        if path is not None:
            path.append((round(t, 3), round(x, 3), round(max(z, 0), 3), round(math.degrees(th), 1)))
    return x, math.degrees(math.atan2(-vz, vx)), amax


def dist(p, k):
    return fly(dict(p, clip=k))[0]


RESULTS = {
    "d1": ("light clip", lambda p: dist(p, 1), "m"),
    "d2": ("middle clip", lambda p: dist(p, 2), "m"),
    "d3": ("heavy clip", lambda p: dist(p, 3), "m"),
    "b1": ("balance point behind the front edge, light clip", lambda p: balance(dict(p, clip=1))[1], "cm"),
    "b2": ("balance point behind the front edge, middle clip", lambda p: balance(dict(p, clip=2))[1], "cm"),
    "b3": ("balance point behind the front edge, heavy clip", lambda p: balance(dict(p, clip=3))[1], "cm"),
    "m2": ("glider with the middle clip", lambda p: balance(dict(p, clip=2))[2], "g"),
}

SPEC = {"flat": 0.12, "long": 0.165, "side": 0.0225, "cut": 0.05, "keel_a": 0.0, "flap": 0.1}
ARRANGEMENTS = [
    ("this card: clips of 5, 10 and 20 g, flat back edge", {}, {}),
    ("the same, one push for each clip", {"_throws": 1}, {}),
    ("the same, back edge bent up a little", {"flap": 0.1}, {}),
    ("prepared spec: 16.5 cm card, clips of 1, 2 and 3 g, back edge bent up", dict(SPEC, clips={1: (1.0, 10.5), 2: (2.0, 10.5), 3: (3.0, 10.5)}), {}),
    ("prepared spec with a blunt 5 g bumper round each clip, flat back edge", dict(SPEC, flap=0.0, clips={1: (6.0, 10.5), 2: (7.0, 10.5), 3: (8.0, 10.5)}), {}),
]
CHECKS = [
    ("very gentle pushes, 2.0 to 2.8 m/s", {}, {"v0": (2.0, 2.8)}),
    ("gentle pushes, 2.8 to 3.5 m/s", {}, {"v0": (2.8, 3.5)}),
    ("hard throws, 5.5 to 7 m/s (not allowed)", {}, {"v0": (5.5, 7.0)}),
    ("thin card, 0.22 to 0.28 kg/m²", {}, {"gsm": (0.22, 0.28)}),
    ("thick card, 0.45 to 0.55 kg/m²", {}, {"gsm": (0.45, 0.55)}),
    ("card twice as bent", {}, {"warp": (-0.12, 0.12)}),
    ("push point less certain, 0.16 to 0.28", {}, {"x0": (0.16, 0.28)}),
]


def homes(p0, seed, change=None, ranges=None, n=4000):
    """n homes, every assumption drawn at once; per clip three pushes, the middle distance counts.
    Returns rows (distances 1..3, path angle at the floor 1..3, steepest angle to the air 1..3, balance cm 1..3, longest single flight)."""
    rng, out = random.Random(seed), []
    ch = dict(change or {})
    throws = ch.pop("_throws", 3)
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*((ranges or {}).get(k, a["range"])))
        p.update(ch)
        row, far = [], 0.0
        for k in (1, 2, 3):
            s = []
            for _t in range(throws):
                g = lambda n_: rng.gauss(0, NOISE[n_]["sd"])
                q = dict(p, clip=k, v0=p["v0"] * (1 + g("push")), up=p["up"] + g("up"), nose=p["nose"] + g("nose"), h=p["h"] + g("height"))
                d, ang, am = fly(q)
                d = d * (1 - p["turn"] * rng.random()) + g("mark")
                s.append((d, ang, am))
                far = max(far, d)
            row.append(sorted(s)[throws // 2] + (balance(dict(p, clip=k))[1],))
        out.append((*[r[0] for r in row], *[r[1] for r in row], *[r[2] for r in row], *[r[3] for r in row], far))
    return out


def summary(o):
    n = len(o)
    share = lambda f: round(100 * sum(1 for r in o if f(r)) / n, 1)
    q = lambda k, f: sorted(r[k] for r in o)[int(f * (n - 1))]
    return {"best": share(lambda r: r[1] > r[0] and r[1] > r[2]), "beats_light": share(lambda r: r[1] > r[0]), "beats_heavy": share(lambda r: r[1] > r[2]),
            "clear": share(lambda r: r[1] > r[0] + .2 and r[1] > r[2] + .2),
            "d": [[round(q(k, f), 1) for f in (.1, .5, .9)] for k in (0, 1, 2)], "ang": [round(q(3 + k, .5)) for k in range(3)],
            "steep": [round(q(6 + k, .5)) for k in range(3)], "bal": [[round(q(9 + k, f), 1) for f in (.05, .5, .95)] for k in range(3)],
            "gap": [round(sorted(r[1] - r[k] for r in o)[n // 2], 2) for k in (0, 2)], "far": round(q(12, .99), 1), "farthest": round(q(12, 1.0), 1)}


def extra(ex, p0, seed):
    f = lambda t: " / ".join(f"{x:g}" for x in t)
    H = ["| arrangement | middle clip farthest | farther than light / heavy | farther than both by over 20 cm | light, m (1 of 10 / middle home / 9 of 10) | middle, m | heavy, m |", "|---|---|---|---|---|---|---|"]
    L = ["## Simulated homes (4000 each, every assumption drawn over its range at once, three pushes for each clip, the middle one counts)", ""] + H
    first = None
    for i, (name, ch, rg) in enumerate(ARRANGEMENTS + CHECKS):
        o = homes(p0, seed, ch, rg)
        s = summary(o)
        first = first or (s, o)
        if i == len(ARRANGEMENTS):
            L += ["", "The same card, with one assumption pushed out of its range:", ""] + H
        L.append(f"| {name} | {s['best']:g} % | {s['beats_light']:g} % / {s['beats_heavy']:g} % | {s['clear']:g} % | {f(s['d'][0])} | {f(s['d'][1])} | {f(s['d'][2])} |")
    s, o = first
    bent = homes(p0, seed, {"flap": 0.1})
    up = lambda k, sign: 100 * sum(1 for a, b in zip(bent, o) if sign * (a[k] - b[k]) > 0) / len(o)
    sd = lambda k: ex.stats([r[1] - r[k] for r in o])["sd"]
    L += ["", "## What a child can see (this card)", ""]
    L += [f"- Path at the floor, middle home: light {s['ang'][0]}, middle {s['ang'][1]}, heavy {s['ang'][2]} degrees below level.",
          f"- Steepest angle of the plate to the air on the way, middle home: light {s['steep'][0]} (it flutters), middle {s['steep'][1]}, heavy {s['steep'][2]} degrees.",
          f"- Middle clip farther than light by {s['gap'][0]} m and than heavy by {s['gap'][1]} m in the middle home (spread over homes, 1 sd: {sd(0):.2f} and {sd(2):.2f} m).",
          "- Balance point behind the front edge, cm (5th / middle / 95th): " + "; ".join(f"{NAMES[k + 1]} {f(s['bal'][k])}" for k in range(3)) + ".",
          "- The grown-up's check the day before (flat card, middle clip, no keel yet) balances at " + ", ".join(
              f"{balance(dict(p0, clip=2, gsm=g, keel_a=0.0))[1]:.1f} cm for card of {g:g} kg/m²" for g in (0.25, 0.28, 0.365, 0.45, 0.50)) + ".",
          f"- 9-12, back edge bent up a little: the heavy clip flies farther than before in {up(2, 1):.0f} % of homes, the middle clip less far in {up(1, -1):.0f} %.",
          f"- Longest single flight: {s['far']} m in 99 of 100 homes at most, {s['farthest']} m in all 4000.", "",
          "Effect sizes are modelled, not bench-tested."]
    return L
