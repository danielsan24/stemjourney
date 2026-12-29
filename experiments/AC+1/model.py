#!/usr/bin/env python3
"""AC+1 The Wave Ladder: expected-result model.  .venv/bin/python tools/expect.py AC+1

Bars hang on two strings, a small distance apart. Turn one bar and the taut strings pull the next one round, then the next: a wave of
turning runs down the ladder. Each link acts as a soft spring k = T r^2 / (free length), T = the weight that hangs below it, r = half the
distance between the strings. Time per bar = sqrt(I / k).

The child holds the top handle, turns it one way and back and then holds it still. The bottom handle hangs free, or a helper keeps it from
turning between the fingers. The child watches the middle bar: first swing = the wave going down, second swing = the wave coming back.
simulate() solves the equation of motion of every bar, for many homes at once. Everything is a model estimate; no ladder has been made.
"""
import math

import numpy as np

META = {"exp": "AC+1", "title": "The Wave Ladder", "response": "time between the two swings of the middle bar, and the side of the second swing", "unit": "s",
        "booklet_says": "grown-up only: the wave is down and back in between 1 and 2 seconds; bottom free: it comes back on the same side; bottom held: on the other side."}

G = 9.81
INPUTS = {
    "n": {"value": 12, "unit": "", "note": "bars (CAD)"},
    "pitch": {"value": 24.0, "unit": "mm", "note": "bar to bar (CAD)"},
    "half": {"value": 6.0, "unit": "mm", "note": "each string from the middle (CAD)"},
    "bar_t": {"value": 2.4, "unit": "mm", "note": "thickness of a bar: that much string cannot twist (CAD)"},
    "m_bar": {"value": 3.15, "unit": "g", "note": "solid bar (CAD)"},
    "I_bar": {"value": 6.52, "unit": "1e-6 kg m2", "note": "solid bar, turning about the ladder's middle line (CAD)"},
    "m_handle": {"value": 8.00, "unit": "g", "note": "solid handle (CAD)"},
    "I_handle": {"value": 11.18, "unit": "1e-6 kg m2", "note": "solid handle (CAD)"},
}
_A = "assumed, not measured"
ASSUMPTIONS = {
    "weight_g": {"value": 80.0, "range": (50.0, 120.0), "unit": "g", "source": "the roll or rolls of tape, weighed by the grown-up"},
    "solid": {"value": 0.95, "range": (0.85, 1.0), "unit": "", "source": f"how solid the thin parts come out of the printer; {_A}"},
    "half_err": {"value": 0.0, "range": (-0.4, 0.4), "unit": "mm", "source": f"strings a little off their place; {_A}"},
    "stiff": {"value": 0.05, "range": (0.0, 0.3), "unit": "", "source": f"the string's own stiffness, as a share added to each link; {_A}"},
    "fade_s": {"value": 3.5, "range": (1.5, 8.0), "unit": "s", "source": f"time in which a swing fades to 37 % (air, rubbing in the strings); {_A}"},
    "turn_deg": {"value": 45.0, "range": (30.0, 60.0), "unit": "deg", "source": f"how far the child turns the handle; {_A}"},
    "turn_s": {"value": 0.55, "range": (0.35, 0.8), "unit": "s", "source": f"time for there and back with the hands; {_A}"},
    "back_deg": {"value": 0.0, "range": (-8.0, 8.0), "unit": "deg", "source": f"where the hands stop, instead of the middle; {_A}"},
    "shake_deg": {"value": 1.0, "range": (0.0, 2.0), "unit": "deg", "source": f"trembling hands, 1 to 4 times a second; {_A}"},
    "slack_deg": {"value": 2.0, "range": (0.0, 5.0), "unit": "deg", "source": f"play of the held handle between the helper's fingers; {_A}"},
    "touch_n": {"value": 0.0, "range": (-0.25, 0.5), "unit": "N", "source": f"how much the helper's fingers lift (-) or pull down (+); {_A}"},
}
NOISE = {"eye": {"sd": 3.0, "unit": "deg", "what": "judging by eye how far a bar turns (assumed)"}}

SEE = math.radians(8.0)          # least swing an eye sees: the end of a bar moves 10 mm
SHARE = 0.3                      # the second swing counts when it is at least this share of the first
APART = 0.5                      # s: least time between two swings an eye tells apart (assumed)
START, DT, TEND = 0.1, 0.002, 5.0
PER_HOME = ("back_deg", "shake_deg", "touch_n")   # these change from try to try


def nominal():
    return {**{k: v["value"] for k, v in INPUTS.items()}, **{k: v["value"] for k, v in ASSUMPTIONS.items()}}


def link(p, held=False):
    """stiffness of the links 0..n (link i sits under part i), N m, one row per home"""
    n = int(np.atleast_1d(p["n"])[0])
    m = np.array([p["m_handle"] * p["solid"] + (n - i) * p["m_bar"] * p["solid"] for i in range(n + 1)])
    T = (m + p["weight_g"]) * G * 1e-3
    if held:
        T = np.maximum(T + p["touch_n"], 0.02)
    return T * ((p["half"] + p["half_err"]) * 1e-3) ** 2 / ((p["pitch"] - p["bar_t"]) * 1e-3) * (1 + p["stiff"])


def one_way(p):
    """s, from the top handle to the bottom handle"""
    k = link(p)
    I = np.array([p["I_bar"]] * int(np.atleast_1d(p["n"])[0]) + [p["I_handle"]]) * 1e-6
    if I.ndim < k.ndim:
        I = I[:, None]
    I = I * p["solid"]
    return np.sum(np.sqrt(I / k), axis=0)


def simulate(p, bottom="free", spots=None, seed=1):
    """angles (rad) [time, home, part 0..n+1]. p: numbers or arrays, one value per home. spots: uneven spacing, mm, [home, link]"""
    p = {k: np.atleast_1d(np.asarray(v, float)) for k, v in p.items()}
    H = max(len(v) for v in p.values())
    p = {k: np.broadcast_to(v, H) for k, v in p.items()}
    n = int(p["n"][0])
    k = link({**p, "n": n}, bottom != "free").T.copy()
    if spots is not None:
        k *= (p["pitch"] - p["bar_t"])[:, None] / (p["pitch"][:, None] - p["bar_t"][:, None] + spots[:, :n + 1])
    J = np.repeat((p["I_bar"] * p["solid"] * 1e-6)[:, None], n + 1, 1)
    J[:, -1] = p["I_handle"] * p["solid"] * 1e-6
    r = np.random.default_rng(seed)
    f, ph = r.uniform(1, 4, H), r.uniform(0, 2 * math.pi, H)
    th, om, out = np.zeros((H, n + 1)), np.zeros((H, n + 1)), np.zeros((int(TEND / DT), H, n + 2))
    rad = np.radians
    for q in range(len(out)):
        t = q * DT
        x = np.clip((t - START) / p["turn_s"], 0, 1)
        top = rad(p["turn_deg"]) * np.sin(math.pi * x) ** 2 + rad(p["back_deg"]) * x * x * (3 - 2 * x) + rad(p["shake_deg"]) * np.sin(2 * math.pi * f * t + ph)
        tq = k * np.sin(np.clip(np.concatenate([top[:, None], th[:, :-1]], 1) - th, -1.5, 1.5))
        net = tq.copy()
        net[:, :-1] -= tq[:, 1:]
        if bottom != "free":                                     # stiff fingers beyond the play
            e = th[:, -1]
            over = np.sign(e) * np.maximum(np.abs(e) - rad(p["slack_deg"]), 0)
            net[:, -1] -= 0.05 * over + 2e-4 * om[:, -1] * (over != 0)
        om += DT * (net / J - 2 * om / p["fade_s"][:, None])
        th = th + DT * om
        out[q, :, 0], out[q, :, 1:] = top, th
    return out


def swings(v):
    """the clear swings of one bar: [(peak angle, time)]"""
    s = np.where(v > SEE, 1, np.where(v < -SEE, -1, 0))
    ch = np.flatnonzero(np.diff(np.concatenate([[0], s, [0]])))
    out = []
    for a, b in zip(ch[:-1], ch[1:]):
        if s[a] and b - a > 20:
            q = a + int(np.argmax(np.abs(v[a:b])))
            out.append((float(v[q]), q * DT))
    return out


def two_swings(v):
    """(first peak, second peak, time between) as the child sees the watched bar; zeros when there is none"""
    w = swings(v)
    i = next((i for i, x in enumerate(w) if x[0] > math.radians(15)), None)
    if i is None:
        return 0.0, 0.0, 0.0
    nx = [x for x in w[i + 1:] if abs(x[0]) >= SHARE * w[i][0]]
    return (w[i][0], nx[0][0], nx[0][1] - w[i][1]) if nx else (w[i][0], 0.0, 0.0)


def middle(p):
    return (int(np.atleast_1d(p["n"])[0]) + 1) // 2


def draws(N=600, seed=20261126, **ch):
    """N homes, every assumption drawn over its range at once (the fading time on a log scale)"""
    r = np.random.default_rng(seed)
    p = {k: np.full(N, float(v["value"])) for k, v in INPUTS.items()}
    for k, v in ASSUMPTIONS.items():
        lo, hi = v["range"]
        p[k] = np.exp(r.uniform(math.log(lo), math.log(hi), N)) if k == "fade_s" else r.uniform(lo, hi, N)
    for k, v in ch.items():
        p[k] = r.uniform(*v, N) if isinstance(v, tuple) else np.full(N, float(v))
    return p, r.uniform(-1.5, 1.5, (N, 40))


def tries(p, spots, bottom, k=3, seed=5):
    """k tries in every home: [(first, second, between)] arrays [try, home, 3]"""
    out = []
    N = len(p["n"])
    for t in range(k):
        r = np.random.default_rng([seed, t, len(bottom)])
        q = dict(p)
        for name in PER_HOME:
            q[name] = r.permutation(p[name])
        q["turn_deg"] = p["turn_deg"] * r.uniform(0.8, 1.2, N)
        q["turn_s"] = p["turn_s"] * r.uniform(0.85, 1.15, N)
        o = simulate(q, bottom, spots, seed=100 + t)
        out.append([two_swings(o[:, j, middle(q)]) for j in range(N)])
    return np.array(out)


def homes(p, spots):
    """share of homes in which at least 2 of 3 tries show the right side, with the two swings far enough apart"""
    res = {}
    good = np.ones(len(p["n"]), bool)
    for b, sg in (("free", 1), ("held", -1)):
        R = tries(p, spots, b)
        right = (R[..., 0] > 0) & (R[..., 1] * sg > 0)
        ok = (right & (R[..., 2] >= APART)).sum(0) >= 2
        good &= ok
        seen = R[..., 2][right]
        res[b] = {"works": float(ok.mean()), "side": float((right.sum(0) >= 2).mean()), "between": float(np.median(seen)) if seen.size else 0.0,
                  "between_p05": float(np.percentile(seen, 5)) if seen.size else 0.0, "between_p95": float(np.percentile(seen, 95)) if seen.size else 0.0,
                  "second": float(np.degrees(np.median(np.abs(R[..., 1][right])))) if seen.size else 0.0}
    res["both"] = float(good.mean())
    return res


def third(p, spots, bottom, seed=5):
    """go further: share of homes in which at least 2 of 3 tries show the third swing of the middle bar on the side the rule says
    (the child's still hands hold the top: the wave turns over there)"""
    want = -1 if bottom == "free" else 1
    N, hit, size = len(p["n"]), np.zeros(len(p["n"])), []
    for t in range(3):
        r = np.random.default_rng([seed, t, len(bottom)])
        q = {**p, **{name: r.permutation(p[name]) for name in PER_HOME}}
        o = simulate(q, bottom, spots, seed=100 + t)
        for j in range(N):
            w = swings(o[:, j, middle(q)])
            i = next((i for i, x in enumerate(w) if x[0] > math.radians(15)), None)
            nx = [] if i is None else [x for x in w[i + 1:] if abs(x[0]) >= SHARE * w[i][0]]
            if nx:
                late = [x for x in w if x[1] > nx[0][1] + APART / 2]
                if late and late[0][0] * want > 0 and nx[0][0] * want < 0:
                    hit[j] += 1
                    size.append(abs(late[0][0]))
    return float(np.mean(hit >= 2)), math.degrees(np.median(size))


def bounce_free(p):
    o = simulate(p, "free")
    a, b, dt = two_swings(o[:, 0, middle(p)])
    return math.degrees(a), math.degrees(b), dt, float(np.degrees(np.max(o[: int(2.6 / DT), 0, -1])))


RESULTS = {
    "down": ("wave from the top handle to the bottom handle", lambda p: float(one_way(p)), "s"),
    "round": ("wave down and back up", lambda p: 2 * float(one_way(p)), "s"),
    "speed": ("bars passed in a second", lambda p: (p["n"] + 1) / float(one_way(p)), "bars/s"),
}

SPEC = dict(n=25, pitch=25.0, half=6.0, bar_t=10.0, m_bar=1.8, I_bar=1.4, m_handle=4.8, I_handle=4.0)
ARR = [("prepared spec: 25 light bars, a 500 g bottle", dict(SPEC, weight_g=(480.0, 530.0))),
       ("the same with about 100 g (triage)", dict(SPEC, weight_g=(90.0, 110.0))),
       ("**this card: 12 bars with wide ends, 50 to 120 g**", {})]


def extra(ex, p0, seed):
    pc = lambda v: f"{100 * v:.0f} %"
    L = ["## The same test in many homes",
         "600 simulated homes, every assumption drawn over its range at once, three tries with the bottom free and three with it held. \"Works\" = at least 2 of 3 tries show the "
         f"second swing on the right side, clear to the eye (8 degrees or more), at least {APART:g} s after the first, for both ends.", "",
         "| arrangement | works in | right side seen, free / held | between the two swings, free: middle (5 to 95 %) | second swing, free / held |", "|---|---|---|---|---|"]
    more = [("the same, 30 to 50 g", dict(weight_g=(30.0, 50.0))), ("the same, 120 to 200 g", dict(weight_g=(120.0, 200.0))), ("the same, 200 to 300 g", dict(weight_g=(200.0, 300.0))),
            ("the same, a helper who pulls down 1 to 3 N", dict(touch_n=(1.0, 3.0))), ("the same, a hasty turn (0.2 to 0.35 s)", dict(turn_s=(0.2, 0.35))),
            ("the same, a slow turn (0.8 to 1.2 s)", dict(turn_s=(0.8, 1.2))), ("the same, small turns (15 to 30 degrees)", dict(turn_deg=(15.0, 30.0))), ("the same, turns of 50 to 80 degrees", dict(turn_deg=(50.0, 80.0))),
            ("the same, strings 5 mm from the middle", dict(half=5.0)), ("the same, 10 bars", dict(n=10))]
    for nm, ch in ARR + more:
        p, s = draws(600, seed, **ch)
        r = homes(p, s)
        f, h = r["free"], r["held"]
        L.append(f"| {nm} | {pc(r['both'])} | {pc(f['side'])} / {pc(h['side'])} | {f['between']:.2f} s ({f['between_p05']:.2f} to {f['between_p95']:.2f}) | {f['second']:.0f} / {h['second']:.0f} deg |")
    p, s = draws(600, seed)
    L += ["", "## Go further: the third swing", "The hands hold the top still, so the wave turns over there. Bottom free: same side, then other side. Bottom held: other side, then the first side again.", ""]
    for b in ("free", "held"):
        w, z = third(p, s, b)
        L.append(f"- bottom {b}: the third swing is seen on the right side in {pc(w)} of homes (at least 2 of 3 tries), {z:.0f} degrees")
    a, b, dt, e = bounce_free(p0)
    L += ["", "## The usual home, bottom free", f"Middle bar: first swing {a:.0f} degrees, second {b:.0f} degrees, {dt:.2f} s later. The bottom handle swings out to {e:.0f} degrees."]
    return L


def oracle():
    p = nominal()
    a, b, dt, e = bounce_free(p)
    D, s = draws()
    r = homes(D, s)
    o1 = one_way(D)
    f = lambda v, k=1: round(float(v), k)
    return {"down_s": f(one_way(p)), "round_s": f(2 * one_way(p)), "round_s_p05_p95": [f(np.percentile(2 * o1, 5)), f(np.percentile(2 * o1, 95))],
            "bars_per_s": f((p["n"] + 1) / one_way(p), 0), "between_s": f(dt), "first_swing_deg": f(a, 0), "second_swing_deg": f(b, 0), "bottom_handle_deg": f(e, 0),
            "second_side": {"free": "same", "held": "other"}, "works_percent": f(100 * r["both"], 0),
            "third_side": {"free": "other", "held": "same"}, "third_works_percent": {b: f(100 * third(D, s, b)[0], 0) for b in ("free", "held")}}
