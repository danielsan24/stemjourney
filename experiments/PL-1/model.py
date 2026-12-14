"""PL-1 expected-result model (stage 1, build run 8): Draw the Shake.
One variable: how fast the child moves the base between two tape marks 2 cm apart (a fast shake, about 3 times a
second, or a slow push, one way in about 2 seconds). The size of the move is the same both times.
Response: the width of the zigzag the hanging pen draws on the paper strip, edge to edge, in mm (ruler, 9-12).
Physics: the pen-weight (bob with coins and a marker) hangs on a string about 12 cm long: a pendulum. In the frame of
the base, the bob's sideways offset x obeys x'' + 2 z w0 x' + w0^2 x = -a_base(t), w0 = sqrt(g / L). The pen draws x on
the paper, which moves with the base. Much faster than the pendulum's own swing, x is about as big as the base's
move (the bob stays nearly still); much slower, x is tiny (the bob goes along). Pen drag on the paper is lumped into
the damping z. The base starts from rest at one mark: x_base = A (1 - cos w t).
Every value is assumed, not measured, unless a source is named. Effect sizes are modelled, not bench-tested.
"""
import math
import random

META = {"exp": "PL-1", "title": "Draw the Shake",
        "response": "zigzag width on the paper strip, edge to edge", "unit": "mm",
        "booklet_says": "model estimate, not bench-tested: the fast shake draws a zigzag about 10 to 30 mm wide; "
                        "the slow push draws an almost straight line, under about 3 mm wide"}

G = 9.81
INPUTS = {
    "gap": {"value": 20.0, "unit": "mm", "note": "distance between the two tape marks (the move, the same for both shakes)"},
    "L": {"value": 0.12, "unit": "m", "note": "hanger notch to the bob's centre (CAD parameter; stage 2A computes it)"},
    "strip": {"value": 50.0, "unit": "mm", "note": "paper strip width"},
}
ASSUMPTIONS = {
    "f_fast": {"value": 3.0, "range": (2.2, 4.5), "unit": "shakes/s", "source": "a child's quick side-to-side shake, both hands on the base: assumed, not measured"},
    "f_slow": {"value": 0.25, "range": (0.15, 0.45), "unit": "back-and-forths/s", "source": "slow push, one way in about 2 s ('one-and-two'): assumed, not measured"},
    "reach_fast": {"value": 0.8, "range": (0.5, 1.0), "unit": "of the gap", "source": "fast shakes fall short of the marks: assumed, not measured"},
    "reach_slow": {"value": 1.0, "range": (0.9, 1.15), "unit": "of the gap", "source": "slow pushes reach the marks: assumed, not measured"},
    "z": {"value": 0.15, "range": (0.05, 0.4), "unit": "damping ratio", "source": "air and felt-tip drag on paper: assumed, not measured"},
    "dL": {"value": 0.0, "range": (-0.015, 0.015), "unit": "m", "source": "string set one notch off, or the marker slid up or down: assumed"},
}
NOISE = {"width": {"sd": 1.5, "unit": "mm", "what": "reading a zigzag's width with a ruler on a hand-pulled strip: assumed, not measured"}}


def w0(p):
    return math.sqrt(G / (p["L"] + p["dL"]))


def swing_time(p):
    return 2 * math.pi / w0(p)


def steady_pp(p, f, A):
    """steady peak-to-peak offset of the pen (mm) for a sinusoidal move of amplitude A (mm) at f (Hz)"""
    w, n = 2 * math.pi * f, w0(p)
    return 2 * A * w * w / math.sqrt((n * n - w * w) ** 2 + (2 * p["z"] * n * w) ** 2)


def run_pp(p, f, A, cycles=3.0, dt=None):
    """largest peak-to-peak of the pen offset over the whole run, start transient included (mm)"""
    n, w, z = w0(p), 2 * math.pi * f, p["z"]
    dt = dt or min(0.01, 1 / (f * 60))
    x = v = 0.0
    lo = hi = 0.0
    t, T = 0.0, cycles / f

    def acc(t, x, v):
        return -A * w * w * math.cos(w * t) - 2 * z * n * v - n * n * x

    while t < T:
        k1x, k1v = v, acc(t, x, v)
        k2x, k2v = v + dt / 2 * k1v, acc(t + dt / 2, x + dt / 2 * k1x, v + dt / 2 * k1v)
        k3x, k3v = v + dt / 2 * k2v, acc(t + dt / 2, x + dt / 2 * k2x, v + dt / 2 * k2v)
        k4x, k4v = v + dt * k3v, acc(t + dt, x + dt * k3x, v + dt * k3v)
        x += dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        v += dt / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += dt
        lo, hi = min(lo, x), max(hi, x)
    return hi - lo


def fast(p):
    return steady_pp(p, p["f_fast"], p["gap"] / 2 * p["reach_fast"])


def slow(p):
    return run_pp(p, p["f_slow"], p["gap"] / 2 * p["reach_slow"], cycles=2.0)


RESULTS = {
    "T0": ("the pen-weight's own swing, there and back", swing_time, "s"),
    "swings10": ("own swings counted in 10 seconds", lambda p: 10 / swing_time(p), "swings"),
    "fast": ("fast shake: zigzag width (steady)", fast, "mm"),
    "slow": ("slow push: line width (start included)", slow, "mm"),
    "diff": ("fast minus slow", lambda p: fast(p) - slow(p), "mm"),
    "fast_start": ("fast shake: widest swing at the start (does the pen stay on the strip?)", lambda p: run_pp(p, p["f_fast"], p["gap"] / 2 * p["reach_fast"], cycles=6.0), "mm"),
}


def extra(ex, p0, seed):
    rng = random.Random(seed)
    s = NOISE["width"]["sd"]
    sd = math.hypot(s, s)
    L = ["## Can a family see it? (one fast shake against one slow push)", "",
         "| comparison | effect | noise | ratio | verdict |", "|---|---|---|---|---|"]
    r, v = ex.observable(fast(p0) - slow(p0), sd)
    L.append(f"| fast shake against slow push | {ex.fmt(fast(p0) - slow(p0))} | {ex.fmt(sd)} | {r:.1f} | {v} |")
    bad = dict(p0, f_fast=2.2, reach_fast=0.5, f_slow=0.45, reach_slow=1.15, z=0.4, dL=0.015)
    r, v = ex.observable(fast(bad) - slow(bad), sd)
    L += ["", "## Worst case (every assumption against the effect at once)", "",
          f"- fast {fast(bad):.1f} mm, slow {slow(bad):.1f} mm, ratio {r:.1f}: {v}."]
    N = 1500
    tal, fs, ss, flat, off, near = {}, [], [], 0, 0, 0
    for _ in range(N):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        d = fast(p) - slow(p)
        vv = ex.observable(d, sd)[1]
        tal[vv] = tal.get(vv, 0) + 1
        fs.append(fast(p)); sl = slow(p); ss.append(sl)
        flat += sl + abs(rng.gauss(0, 1.0)) < 3.0
        st = run_pp(p, p["f_fast"], p["gap"] / 2 * p["reach_fast"], cycles=6.0)
        off += st > p["strip"] - 6
        near += abs(p["f_fast"] - 1 / swing_time(p)) < 0.5
    fs.sort(); ss.sort()
    q = lambda a, f: a[int(f * (N - 1))]
    L += ["", f"## Simulated homes (every assumption drawn over its range, {N} homes)", "",
          "- fast against slow: " + ", ".join(f"{k} {100 * tal.get(k, 0) / N:.1f} %" for k in ("not visible", "marginal", "clear")) + ".",
          f"- fast zigzag {q(fs, .05):.1f} to {q(fs, .95):.1f} mm (5 to 95 %); slow line {q(ss, .05):.1f} to {q(ss, .95):.1f} mm.",
          f"- planned failure (the slow push looks like a straight line, under 3 mm): {100 * flat / N:.1f} % of homes.",
          f"- the pen swings off the 50 mm strip at the start of a fast shake: {100 * off / N:.1f} % of homes (help row: smaller, faster shakes).",
          f"- the fast shake is within 0.5 shakes a second of the pen-weight's own swing: {100 * near / N:.1f} % of homes.",
          "", "## String length at both edges of the notches (one notch = 15 mm)", ""]
    for Lx in (0.105, 0.135):
        pp = dict(p0, L=Lx)
        L.append(f"- L = {Lx * 1000:.0f} mm: own swing {swing_time(pp):.2f} s, fast {fast(pp):.1f} mm, slow {slow(pp):.1f} mm: "
                 f"{ex.observable(fast(pp) - slow(pp), sd)[1]}.")
    L += ["", "## Worked example for the 9-12 page (three fast shakes, take the middle)", "",
          "- 22, 17, 25 mm: in order 17, 22, 25; the middle is 22 mm (an example, not a prediction)."]
    return L
