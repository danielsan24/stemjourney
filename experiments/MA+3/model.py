"""MA+3 expected-result model: the shape and the length of soap films between two plates with three or four pins.
Read by tools/expect.py and by cad/ma_plus_3.py, which asserts that INPUTS equal the CAD.

Films stand upright between the base and the clear top, so their area is (height of the gap) x (length of the road), and a
film network is a set of roads in the plane. It settles where the area is least NEAR where it starts.

How the films come about (argument, not simulated): the board is lifted flat. The soapy water under the clear top is one
connected body that clings to every pin. As the level falls, air comes in from the sides and that body gets thinner until its
opposite faces meet. What is left is one connected set of films with no closed ring in it, tied to every pin. An air bubble
caught under the top is the exception: it leaves a closed cell.

What is simulated in many homes: the relaxing of that network when the clear top is wrinkled, sags or sits askew and when the
wet film edges stick a little (homes()), and whether a child sees a whole network in five dips. No printed part exists yet.
"""
import math

import numpy as np

META = {
    "exp": "MA+3", "title": "Soap Film Shortcuts",
    "response": "length of a road, pin middle to pin middle, measured on the child's drawing", "unit": "mm",
    "booklet_says": "Four pins: two forks joined by a short bridge, about 16 cm; along three sides it is 18 cm.",
}
INPUTS = {
    "side": {"value": 60.0, "unit": "mm", "note": "from pin middle to pin middle, both boards (CAD)"},
    "gap": {"value": 18.0, "unit": "mm", "note": "height of the films: base to clear top (CAD)"},
    "pin_d": {"value": 6.0, "unit": "mm", "note": "pin, across (CAD)"},
}
A = "assumed, not measured"
ASSUMPTIONS = {
    "dot_err": {"value": 0.0, "range": (-1.0, 1.0), "unit": "mm", "source": "side drawn through the frame's holes, too long or short: " + A},
    "fork_err": {"value": 3.0, "range": (0.0, 7.0), "unit": "mm", "source": "how far off a child draws each fork: " + A},
}
NOISE = {"one road, up to five ruler readings": {"sd": 2.2, "unit": "mm", "what": "1 mm for each of five pieces: " + A}}


def forks(a, off=0.0):
    """length of the two-fork road on a square of side a; each fork drawn `off` mm too far out along the bridge"""
    j = a / (2 * math.sqrt(3)) - off                      # fork to the near side
    return 4 * math.hypot(a / 2, j) + (a - 2 * j)


def fork3(a, off=0.0):
    r = a / math.sqrt(3)
    return (r + off) + 2 * math.sqrt((a / 2) ** 2 + (r / 2 - off) ** 2)


def _s(p):
    return p["side"] + p["dot_err"]


RESULTS = {
    "forks": ("4 pins: the film's road, drawn", lambda p: forks(_s(p), p["fork_err"]), "mm"),
    "sides3": ("4 pins: along three sides", lambda p: 3 * _s(p), "mm"),
    "gain4": ("4 pins: three sides - film's road", lambda p: 3 * _s(p) - forks(_s(p), p["fork_err"]), "mm"),
    "gain_x": ("4 pins: big X - film's road", lambda p: 2 * math.sqrt(2) * _s(p) - forks(_s(p), p["fork_err"]), "mm"),
    "gain3": ("3 pins: two sides - film's road", lambda p: 2 * _s(p) - fork3(_s(p), p["fork_err"]), "mm"),
}

# ---------------------------------------------------------------- simulated homes: relax the road under an uneven clear top
SEG = 10                 # pieces per road
SEE_BRIDGE = 10.0        # mm: a shorter bridge looks like an X
GAMMA, RHO, G = 0.027, 1000.0, 9.81


def sag(side_window, puddle, tension):
    """middle of the clear top sinks (mm) under a puddle (mm), stretched with `tension` N/m; 10 um film, 150 MPa (typical, assumed)"""
    a, q = side_window / 1000, RHO * G * puddle / 1000
    Et, w = 1500.0, 1e-4
    for _ in range(200):                                  # membrane: q a^2 = 13.6 T w + 31 Et w^3 / a^2
        f = 13.6 * tension * w + 31 * Et * w ** 3 / a ** 2 - q * a ** 2
        w -= f / (13.6 * tension + 93 * Et * w ** 2 / a ** 2)
    return w * 1000


def homes(n, seed, side=60.0, gap=18.0, wrinkle=(0.0, 1.0), sag_mm=(0.0, 1.0), tilt=(0.0, 2.0), stick=(0.0, 0.12), rounds=9000):
    """relax n four-pin networks. wrinkle: depth mm of folds, 15 to 40 mm apart, any direction; sag_mm: middle of the top
    lower by; tilt: one side of the top higher by; stick: share of the films' pull that the wet edges can hold back.
    Every network starts almost as an X (2 mm bridge), in one of its two directions. Returns bridge length, smallest and
    largest angle at the forks, and total length."""
    r = np.random.default_rng(seed)
    u = lambda lo, hi: r.uniform(lo, hi, n)[:, None]
    wr, lam, wa, wp = u(*wrinkle) / 2, u(15, 40), u(0, math.pi), u(0, 2 * math.pi)
    sg, tl, ta, st = u(*sag_mm), u(*tilt), u(0, 2 * math.pi), u(*stick)

    def h_grad(x, y):
        k = 2 * math.pi / lam
        ph = k * (x * np.cos(wa) + y * np.sin(wa)) + wp
        s2 = side * side / 2
        bowl = 1 - (x * x + y * y) / s2
        h = gap + wr * np.sin(ph) - sg * bowl + tl / side * (x * np.cos(ta) + y * np.sin(ta))
        c = wr * k * np.cos(ph)
        return h, c * np.cos(wa) + sg * 2 * x / s2 + tl / side * np.cos(ta), c * np.sin(wa) + sg * 2 * y / s2 + tl / side * np.sin(ta)

    s = side / 2 + r.normal(0, 0.2, (n, 8))
    pins = np.stack([np.stack([-s[:, 0], -s[:, 1]], 1), np.stack([-s[:, 2], s[:, 3]], 1),
                     np.stack([s[:, 4], -s[:, 5]], 1), np.stack([s[:, 6], s[:, 7]], 1)], 1)
    J = np.zeros((n, 2, 2))
    J[:, 0, 0], J[:, 1, 0] = -1, 1
    J += r.normal(0, 0.5, J.shape)
    ends = [(0, 0), (1, 0), (2, 1), (3, 1)]
    t = np.linspace(0, 1, SEG + 1)[None, :, None]
    arms = [pins[:, i, None] * (1 - t) + J[:, j, None] * t for i, j in ends]
    arms.append(J[:, 0, None] * (1 - t) + J[:, 1, None] * t)
    X = np.stack(arms, 1)                                 # n, 5 roads, SEG+1, 2
    dt = 0.12

    for it in range(rounds):
        d = X[:, :, 1:] - X[:, :, :-1]
        L = np.maximum(np.linalg.norm(d, axis=3), 1e-3)
        m = (X[:, :, 1:] + X[:, :, :-1]) / 2
        h, gx, gy = (q.reshape(n, 5, SEG) for q in h_grad(m[..., 0].reshape(n, -1), m[..., 1].reshape(n, -1)))
        T = (h / gap / L)[..., None] * d
        S = np.stack([gx, gy], -1) / gap * L[..., None] / 2
        F = np.zeros_like(X)
        F[:, :, :-1] += T - S
        F[:, :, 1:] += -T - S
        Lb = np.maximum(L.mean(2), 0.5)
        inner = F[:, :, 1:-1]
        lim = st[:, :, None] * Lb[..., None] / (2 * gap)          # edge pull held back, per piece, against the film's pull
        mag = np.linalg.norm(inner, axis=3)
        X[:, :, 1:-1] += dt * np.minimum(Lb, 3.0)[:, :, None, None] * inner * np.clip(1 - lim / np.maximum(mag, 1e-9), 0, 1)[..., None]
        f0 = F[:, 0, -1] + F[:, 1, -1] + F[:, 4, 0]
        f1 = F[:, 2, -1] + F[:, 3, -1] + F[:, 4, -1]
        for f in (f0, f1):
            mg = np.linalg.norm(f, axis=1, keepdims=True)
            f *= np.clip(1 - st / np.maximum(mg, 1e-9), 0, 1) * dt
        X[:, 0, -1] += f0; X[:, 1, -1] += f0; X[:, 4, 0] += f0
        X[:, 2, -1] += f1; X[:, 3, -1] += f1; X[:, 4, -1] += f1
        if it % 20 == 0:                                  # keep the pieces of each road equally long
            d = np.linalg.norm(X[:, :, 1:] - X[:, :, :-1], axis=3)
            X[:, :, 1:-1] = 0.5 * X[:, :, 1:-1] + 0.25 * (X[:, :, :-2] + X[:, :, 2:]) if it < rounds // 2 else X[:, :, 1:-1]
    bridge = np.linalg.norm(X[:, 4, 0] - X[:, 4, -1], axis=1)
    K = 4                                                 # a child judges the angle over the first 4 pieces of a road
    A0 = [X[:, 0, -1 - K] - X[:, 0, -1], X[:, 1, -1 - K] - X[:, 1, -1], X[:, 4, K] - X[:, 4, 0]]
    ang = []
    for i in range(3):
        a, b = A0[i], A0[(i + 1) % 3]
        c = (a * b).sum(1) / np.maximum(np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1), 1e-9)
        ang.append(np.degrees(np.arccos(np.clip(c, -1, 1))))
    total = np.linalg.norm(X[:, :, 1:] - X[:, :, :-1], axis=3).sum((1, 2))
    return bridge, np.min(ang, 0), np.max(ang, 0), total


HAND = {  # per home; every range assumed, not measured
    "whole": (0.4, 0.95),        # chance that one dip leaves films on all four pins and no trapped bubble
    "life_s": (6.0, 60.0),       # typical life of the films in this home (log-spaced)
    "look_s": (4.0, 10.0),       # what a child needs to see and point at the shape
}


def dips(shape_ok, seed, tries=5, **over):
    """share of homes where a child sees a whole, readable network in `tries` dips, and share on the first dip"""
    h = {**HAND, **over}
    r = np.random.default_rng(seed)
    n = len(shape_ok)
    whole = r.uniform(*h["whole"], n)
    life = np.exp(r.uniform(math.log(h["life_s"][0]), math.log(h["life_s"][1]), n))
    look = r.uniform(*h["look_s"], n)
    good = (r.random((tries, n)) < whole) & (life * r.lognormal(0, 0.6, (tries, n)) > look) & shape_ok
    return good.any(0).mean(), good[0].mean(), 1 + np.median(np.argmax(good, 0)[good.any(0)])


ARR = [  # name, homes() settings, dips() settings
    ("chosen: pins 60 mm apart, clear top pulled smooth", {}, {}),
    ("pins 40 mm apart", {"side": 40.0}, {}),
    ("clear top left loose: folds 2 to 4 mm deep, sinking 1 to 4 mm", {"wrinkle": (2.0, 4.0), "sag_mm": (1.0, 4.0)}, {}),
]


def table(n=2000, seed=20261126):
    out = {}
    for name, a, d in ARR:
        b, lo, hi, tot = homes(n, seed, **a)
        ok = b >= SEE_BRIDGE
        s5, s1, med = dips(ok, seed + 1, **d)
        q = lambda v: [round(float(x), 1) for x in np.percentile(v, (5, 50, 95))]
        out[name] = {"shape": float(ok.mean()), "five": float(s5), "first": float(s1), "median_dip": float(med), "bridge": q(b), "ang_lo": q(lo), "ang_hi": q(hi), "len": q(tot)}
    return out


def extra(ex, p0, seed):
    t = table(2000, seed)
    nd = math.sqrt(2) * NOISE["one road, up to five ruler readings"]["sd"]
    seen = [(k, RESULTS[k][1](p0)) for k in ("gain4", "gain3", "gain_x")]
    word = lambda q: "clear" if q >= ex.CLEAR else "marginal" if q >= ex.MARGINAL else "not visible"
    L = ["## Can a child measure it?", "", f"Difference of two measured roads, against its noise of {nd:.1f} mm:", ""]
    L += [f"- {RESULTS[k][0]}: {v:.1f} mm, {v / nd:.1f} times the noise: {word(v / nd)}" for k, v in seen]
    L += ["", "The card asks only for the comparison with the sides. The big X is ruled out by eye: the bridge is far longer than the 10 mm a child needs to see it.", ""]
    L += ["## Many simulated homes (2000 each, every assumption varied at once)", "",
         "| arrangement | two forks with a bridge of at least 10 mm | bridge, mm (5 / 50 / 95 %) | angles at a fork, degrees (5 % smallest, 95 % largest) | seen whole at the first dip | seen in five dips |", "|---|---|---|---|---|---|"]
    for k, v in t.items():
        L.append(f"| {k} | {100*v['shape']:.0f} % | {v['bridge'][0]} / {v['bridge'][1]} / {v['bridge'][2]} | {v['ang_lo'][0]:.0f} to {v['ang_hi'][2]:.0f} | {100*v['first']:.0f} % | {100*v['five']:.0f} % |")
    L += ["| the prepared spec: an open ring as the top | 0 %: a soap film cannot end in the air, it needs the clear top to hold its upper edge | | | 0 % | 0 % |", "",
          f"The clear top sinks {sag(50, 1.5, 20):.1f} mm under a 1.5 mm puddle when it is pulled smooth (20 N/m), {sag(50, 1.5, 0.5):.1f} mm when it is slack.",
          "", "Ranges for the dips (all assumed, not measured): a dip leaves all films whole in 40 to 95 % of tries; films live 6 to 60 s; a child needs 4 to 10 s."]
    return L


if __name__ == "__main__":
    for k, v in table(400).items():
        print(k, v)
