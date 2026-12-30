"""EM+2 expected-result model: grams a magnet pulls on a sealed steel coin, turn by turn of a screw (card).
Read by tools/expect.py and by cad/em_plus_2.py, which asserts that INPUTS equal the CAD. Needs numpy (requirements.txt).

Magnet and steel equations: experiments/EM+1/model.py (two charged discs for the magnet; steel as nodes joined by links that carry flux).
Here the steel is a flat coin: two layers of nodes (its two faces), linked along each face and through the coin. The older figure of
EM-1/model.py (a formula for sorting coins: 93 g at 4 mm) leaves out the flux that runs sideways through the coin and is about half as large.
The wand rests on the scale, the coin stands on the table: magnet and coin pull each other equally hard, so after tare the scale shows the
pull itself. The magnet never moves against the scale, so the steel inside the scale adds a constant that tare removes.
homes() draws every assumption at once. Modelled, not bench-tested.
"""
import importlib.util
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("em_plus_1_model_for_2", os.path.join(HERE, "..", "EM+1", "model.py"))
M1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M1)

META = {
    "exp": "EM+2", "title": "Weighing an Invisible Pull",
    "response": "grams the scale shows after 0, 1, 2, 3 and 4 turns of the screw (4 mm each)", "unit": "g",
    "booklet_says": "The first turn takes away the most. After the first turn less than half of the pull is left, often about a third. The second turn does the same again.",
}
INPUTS = {   # from the CAD (asserted by cad/em_plus_2.py)
    "skin": {"value": 1.0, "unit": "mm", "note": "wand skin over the magnet (EM-1/cad/em_1.py SKIN)"},
    "lid": {"value": 3.0, "unit": "mm", "note": "closed top of the screw, over the coin capsule"},
    "floor": {"value": 1.0, "unit": "mm", "note": "capsule R floor, turned up against the lid (EM-1/cad/em_1.py FLOOR)"},
    "pitch": {"value": 4.0, "unit": "mm", "note": "one turn of the screw"},
    "play": {"value": 0.6, "unit": "mm", "note": "up-and-down play of the screw in the nut"},
    "drop": {"value": 3.53, "unit": "mm", "note": "room in capsule R below the coin (pocket 5.2 mm, coin 1.67 mm)"},
    "screw_g": {"value": 27.0, "unit": "g", "note": "screw with its capsule: a stronger pull lifts it through its play"},
}
ASSUMPTIONS = {
    "coin": {"value": 18.75, "range": (16.25, 21.25), "unit": "mm", "source": "1, 2 or 5 cent coin in capsule R (EM-1); homes draw one of the three"},
    "Br": {"value": 1.28, "range": (1.17, 1.32), "unit": "T", "source": "strength of the magnet, N35 to N42: maker's classes"},
    "steel": {"value": 0.9, "range": (0.65, 1.1), "unit": "-", "source": "real pull against this model (coin steel, plating): assumed, not measured"},
    "slack": {"value": 0.3, "range": (0.0, 0.8), "unit": "mm", "source": "magnet loose in its pocket, print error of the lid: assumed"},
    "paper": {"value": 0.3, "range": (0.1, 0.8), "unit": "mm", "source": "gap at turn 0, when a paper strip just slides: assumed"},
    "off": {"value": 2.5, "range": (0.0, 5.0), "unit": "mm", "source": "screw not quite under the middle of the magnet: assumed"},
    "tilt": {"value": 0.4, "range": (0.0, 1.0), "unit": "mm", "source": "wand's head hangs a little lower on one side: assumed"},
    "sag": {"value": 0.3, "range": (0.0, 0.8), "unit": "mm/100 g", "source": "stand, wand and scale bend under the pull and spring back when it fades: assumed"},
}
NOISE = {"scale": {"sd": 1.0, "unit": "g", "what": "a kitchen scale that shows single grams, its drift, a touched table: assumed, not measured"},
         "turn": {"sd": 12.0, "unit": "deg", "what": "stopping the pointer at the line: assumed, not measured"}}
TURNS = (0, 1, 2, 3, 4)
COIN_T, COIN_G = 1.67, {16.25: 2.30, 18.75: 3.06, 21.25: 3.92}     # public coin specification (EM-1/cad/em_1.py COIN_T)
G2N = 9.81e-3
ZS, BR0 = [3.5, 4, 4.5, 5, 6, 7, 8, 10, 12, 14, 16, 18, 20, 23, 26, 30, 36], 1.28
_T = {}


def coin_pull(z, D=18.75, t=COIN_T, Br=BR0, off=0.0, h=1.9):
    """pull in grams on a level coin, its near face z mm from the magnet's face, `off` mm beside the middle"""
    S, n, at = M1.Steel(), int(round(D / h)), {}
    for lay, zz in enumerate((-z, -z - t)):
        for i in range(n):
            for j in range(n):
                x, y = -D / 2 + (i + 0.5) * D / n, -D / 2 + (j + 0.5) * D / n
                if math.hypot(x, y) <= D / 2:
                    at[i, j, lay] = S.node((x + off, y, zz), 3.525 * n / D, "clip")
    for (i, j, lay), a in at.items():
        for q in ((i + 1, j, lay), (i, j + 1, lay)):
            if q in at:
                S.links.append((a, at[q], t * D / n / 2))
        if lay == 0:
            S.links.append((a, at[i, j, 1], (D / n) ** 2))
    m = M1.magnet(Br, nr=12)
    return S.solve(m).pull(m) / G2N


def table(D, off):
    if (D, off) not in _T:
        _T[D, off] = [math.log(max(coin_pull(z, D, off=off), 1e-3)) for z in ZS]
    return _T[D, off]


def F(p, z):
    """grams at coin distance z (magnet's face to the coin), this home's magnet, coin and place"""
    z = min(ZS[-1] - 1e-6, max(ZS[0], z))
    m = max(i for i in range(len(ZS)) if ZS[i] <= z)
    t = (z - ZS[m]) / (ZS[m + 1] - ZS[m])
    Ds = sorted(COIN_G)
    k = 0 if p["coin"] <= Ds[1] else 1
    u = (p["coin"] - Ds[k]) / (Ds[k + 1] - Ds[k])
    v = (p["off"] / 5.0) ** 2
    f = 0.0
    for D, w in ((Ds[k], 1 - u), (Ds[k + 1], u)):
        for o, q in ((0.0, 1 - v), (5.0, v)):
            if w * q > 0:
                T = table(D, o)
                f += w * q * (T[m] * (1 - t) + T[m + 1] * t)
    return math.exp(f) * p["steel"] * (p["Br"] / BR0) ** 2


def coin_g(p):
    return min(COIN_G.items(), key=lambda kv: abs(kv[0] - p["coin"]))[1]


def pull_at(p, turn, far=0.0):
    """grams after `turn` turns down from the paper gap; far = extra plastic between lid and coin (capsule put in the wrong way round)"""
    z0 = p["skin"] + p["slack"] + p["paper"] + p["tilt"] / 2 + p["lid"] + p["floor"] + p["pitch"] * turn + far
    z = z0
    if turn:                                              # turn 0 is set with the paper while the magnet pulls; with less pull the stand springs up
        F0 = F(p, z0 - p["pitch"] * turn)
        for _ in range(8):
            z = z0 + p["sag"] * (F0 - F(p, z)) / 100
    f = F(p, z)
    if f < p["screw_g"]:                                  # the screw no longer hangs from the magnet: it sits down by its play
        z += p["play"]; f = F(p, z)
    if f < coin_g(p) and not far:                         # the coin falls to the back of its pocket
        f = F(p, z + p["drop"])
    return f


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


RESULTS = {f"g{t}": (f"scale after {t} turns", (lambda p, t=t: pull_at(p, t)), "g") for t in TURNS}
RESULTS["left1"] = ("share of the pull left after the first turn", lambda p: 100 * pull_at(p, 1) / pull_at(p, 0), "%")
RESULTS["left2"] = ("share left after the second turn, of the first", lambda p: 100 * pull_at(p, 2) / pull_at(p, 1), "%")
RESULTS["first_drop"] = ("first turn's share of everything lost in four turns", lambda p: 100 * (pull_at(p, 0) - pull_at(p, 1)) / (pull_at(p, 0) - pull_at(p, 4)), "%")


def draw(rng):
    p = base()
    for k, v in ASSUMPTIONS.items():
        p[k] = rng.uniform(*v["range"])
    p["coin"] = rng.choice(sorted(COIN_G))
    return p


def series(p, rng, how="screw"):
    """five readings, whole grams, middle of three tries. how: 'screw' = this card; 'ruler' = the triage's sketch: the coin on the scale, the wand held in
    a stand and every gap set again with a ruler (+-1.5 mm); 'wrong' = this card with the capsule's letter against the lid"""
    tries = []
    for _ in range(3):
        row, z_err0 = [], rng.gauss(0, 0.1)
        for t in TURNS:
            if how == "ruler":
                dt = max(-1.0 * t - 0.05, rng.gauss(0, 1.5) / p["pitch"])
            else:
                dt = z_err0 / p["pitch"] + (rng.gauss(0, NOISE["turn"]["sd"]) / 360 if t else 0.0)
            f = pull_at(p, t + dt, far=6.05 if how == "wrong" else 0.0)
            row.append(max(0, round(f + rng.gauss(0, NOISE["scale"]["sd"]))))
        tries.append(row)
    return [sorted(c)[1] for c in zip(*tries)], tries


def judge(r):
    d = [a - b for a, b in zip(r, r[1:])]
    return {"first_turn_most": d[0] >= 1.5 * max(d[1:]) and d[0] - max(d[1:]) >= 5,
            "less_than_half_1_2": r[1] < 0.5 * r[0] and r[2] < 0.5 * r[1],
            "shrinks_1_to_3": d[0] >= 3 and d[1] >= 3 and d[2] >= 2,
            "nearly_gone_at_4": r[4] <= 0.1 * r[0]}


def homes(n=4000, seed=20261230, how="screw"):
    rng, cols, ok = random.Random(seed), {f"g{t}": [] for t in TURNS}, {}
    ex = {k: [] for k in ("left1", "left2", "left3", "first_share", "spread0", "spread1")}
    for _ in range(n):
        p = draw(rng)
        r, tries = series(p, rng, how)
        for t in TURNS:
            cols[f"g{t}"].append(r[t])
        for k in (1, 2, 3):
            if r[k - 1]:
                ex[f"left{k}"].append(100 * r[k] / r[k - 1])
        if r[0] > r[4]:
            ex["first_share"].append(100 * (r[0] - r[1]) / (r[0] - r[4]))
        for k in (0, 1):
            ex[f"spread{k}"].append(max(x[k] for x in tries) - min(x[k] for x in tries))
        for k, v in judge(r).items():
            ok[k] = ok.get(k, 0) + v
        ok["all"] = ok.get("all", 0) + all(judge(r).values())
    f = lambda x, q: sorted(x)[int(q * (len(x) - 1))]
    return {**{k: (f(v, .05), f(v, .5), f(v, .95)) for k, v in {**cols, **ex}.items() if v}, "max_g": max(cols["g0"]), **{k: v / n for k, v in ok.items()}}


def extra(exmod, p0, seed):
    h, ru, wr = homes(), homes(how="ruler"), homes(how="wrong")
    t3 = lambda q: " / ".join(f"{x:.0f}" for x in q)
    L = ["## Simulated homes (every assumption drawn over its range at once, one of three coins, 4000 homes; three tries, middle number)", "",
         "| what | 5 % / middle / 95 % |", "|---|---|"]
    L += [f"| scale after {t} turns, g | {t3(h[f'g{t}'])} |" for t in TURNS]
    L += [f"| left after turn {k}, % of the reading before | {t3(h[f'left{k}'])} |" for k in (1, 2, 3)]
    L += [f"| first turn's share of all that is lost, % | {t3(h['first_share'])} |",
          f"| largest minus smallest of three tries, turn 0 / turn 1, g | {t3(h['spread0'])} ; {t3(h['spread1'])} |", "",
          "| what must be seen | this card | every gap set with a ruler | capsule the wrong way round |", "|---|---|---|---|"]
    names = {"first_turn_most": "the first turn takes away the most (1.5 times any other turn and 5 g more)", "less_than_half_1_2": "less than half is left after turn 1 and after turn 2",
             "shrinks_1_to_3": "turns 1, 2 and 3 each show a smaller number", "nearly_gone_at_4": "after 4 turns a tenth or less is left", "all": "**all four**"}
    L += [f"| {v} | {100 * h[k]:.0f} % | {100 * ru[k]:.0f} % | {100 * wr[k]:.0f} % |" for k, v in names.items()]
    L += ["", f"Largest pull at turn 0 in 4000 homes: {h['max_g']:.0f} g."]
    return L


if __name__ == "__main__":
    for r in extra(None, None, 0):
        print(r)
