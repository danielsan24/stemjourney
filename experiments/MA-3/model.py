"""MA-3 expected-result model (stage 1, build run 9): Where Will the Lentils Fall?
One variable: how many lentils the child looks at: the FIRST lentil to land (one lentil) or ALL 80 (the pile).
Response = lentils counted in each of the 8 bins (bins 1-8, left to right) after one run of 80 lentils, read through
the clear cover; and the bin of the first lentil to land.
Physics (a Galton board with 7 rows of pins, a model of the lentil's path, not of its bounce dynamics):
  At each of the 7 rows a lentil goes one half-gap left or right. Lentils are flat and roll, so a step may repeat the
  last step more often than chance (persistence r; r = 0.5 is a fair coin each row). A sideways tilt (a book under one
  foot) adds a bias b towards the low side to every step. The bin probabilities are computed exactly by a small
  Markov chain over (position, last step). With r = 0.5 and b = 0 they are the path numbers of row 7 of Pascal's
  triangle / 128: 1, 7, 21, 35, 35, 21, 7, 1.
A run of 80 lentils is a multinomial draw; a child's count of a bin has counting noise. Effect size modelled, not
bench-tested. Every assumption is assumed, not measured.
"""
import math
import random

META = {"exp": "MA-3", "title": "Where Will the Lentils Fall?",
        "response": "lentils in each bin after one run of 80 (counted through the cover), and the bin of the first lentil to land",
        "unit": "lentils",
        "booklet_says": "model estimate, not bench-tested: level board, one run of 80: the two middle bins hold about 18 to 25 lentils each, the two edge bins 0 to 3 each, every run a little different; the first lentil lands in a different bin from run to run; a book under one foot moves the tallest pile to the low side"}

ROWS = 7
BINS = ROWS + 1

INPUTS = {
    "n": {"value": 80, "unit": "lentils", "note": "lentils sealed in the board by the grown-up"},
    "rows": {"value": ROWS, "unit": "rows", "note": "rows of pins (stage 2A CAD); 8 bins"},
    "tilt": {"value": 0.0, "unit": "0/1", "note": "the productive failure: 0 = level (pointer on the middle mark), 1 = a book under one foot"},
}
ASSUMPTIONS = {
    "r": {"value": 0.55, "range": (0.45, 0.70), "unit": "probability",
          "source": "chance that a lentil's step repeats its last step (flat lentils roll on): assumed, not measured"},
    "b": {"value": 0.15, "range": (0.08, 0.25), "unit": "probability",
          "source": "extra chance per row of stepping to the low side with a 20-30 mm book under one foot (tilt about 10-15 deg): assumed, not measured"},
}
NOISE = {"count": {"sd": 1.5, "unit": "lentils", "what": "a child counting the lentils in one bin through the cover (up to about 25): assumed, not measured"}}


def bin_probs(p):
    """Exact bin probabilities (bin 0 = far left, the low side when tilted)."""
    r = min(max(p["r"], 0.0), 1.0)
    b = p["b"] * p["tilt"]
    # state: (rights so far, last step) ; last step: +1 right, -1 left, 0 none
    dist = {(0, 0): 1.0}
    for _ in range(int(p["rows"])):
        new = {}
        for (k, last), pr in dist.items():
            if last == 0:
                pr_right = 0.5
            elif last == 1:
                pr_right = r
            else:
                pr_right = 1 - r
            pr_right = min(max(pr_right - b, 0.0), 1.0)  # tilt pushes towards the left (low) side
            for step, q in ((1, pr_right), (-1, 1 - pr_right)):
                key = (k + (step == 1), step)
                new[key] = new.get(key, 0.0) + pr * q
        dist = new
    out = [0.0] * (int(p["rows"]) + 1)
    for (k, _), pr in dist.items():
        out[k] += pr
    return out


def expected_counts(p):
    return [p["n"] * q for q in bin_probs(p)]


def middle_two(p):
    c = expected_counts(p); m = len(c) // 2
    return (c[m - 1] + c[m]) / 2


def edge_two(p):
    c = expected_counts(p)
    return (c[0] + c[-1]) / 2


def left_half(p):
    c = expected_counts(p)
    return sum(c[:len(c) // 2])


def peak_bin(p):
    c = expected_counts(p)
    return 1 + max(range(len(c)), key=lambda i: c[i])


def first_same_3(p):
    """Chance that the first lentil lands in the same bin in 3 runs."""
    return sum(q ** 3 for q in bin_probs(p))


RESULTS = {
    "mid": ("lentils in each middle bin (bins 4 and 5), level, one run", lambda p: middle_two(dict(p, tilt=0.0)), "lentils"),
    "edge": ("lentils in each edge bin (bins 1 and 8), level, one run", lambda p: edge_two(dict(p, tilt=0.0)), "lentils"),
    "b2": ("lentils in bin 2 (and bin 7), level", lambda p: expected_counts(dict(p, tilt=0.0))[1], "lentils"),
    "b3": ("lentils in bin 3 (and bin 6), level", lambda p: expected_counts(dict(p, tilt=0.0))[2], "lentils"),
    "left_level": ("lentils in the left half (bins 1-4), level", lambda p: left_half(dict(p, tilt=0.0)), "lentils"),
    "left_tilt": ("lentils in the low half (bins 1-4), book under one foot", lambda p: left_half(dict(p, tilt=1.0)), "lentils"),
    "peak_tilt": ("tallest bin, book under one foot (1 = low edge)", lambda p: peak_bin(dict(p, tilt=1.0)), "bin"),
    "same3": ("chance the first lentil lands in the same bin 3 runs running, level", lambda p: first_same_3(dict(p, tilt=0.0)), "probability"),
}


def _multinomial(rng, n, probs):
    out = [0] * len(probs)
    for _ in range(n):
        u = rng.random(); acc = 0.0
        for i, q in enumerate(probs):
            acc += q
            if u < acc:
                out[i] += 1; break
        else:
            out[-1] += 1
    return out


def homes(ex, p, seed, n_homes=1000, count_sd=1.5):
    """Simulated homes: each home draws its own r and b over the ranges, runs 80 lentils level and tilted, and the
    child counts with noise. Returns the share of homes where (a) the level pile is a hill: the two middle bins together
    hold at least 3 x the counting noise more than the two edge bins together, and (b) the tilted pile leans: the low half
    holds at least 12 more lentils than the high half, and (c) the tallest level bin is 3, 4, 5 or 6."""
    rng = random.Random(seed)
    hill = lean = mid_peak = lean_marginal = 0
    for _ in range(n_homes):
        q = dict(p)
        q["r"] = rng.uniform(*ASSUMPTIONS["r"]["range"]); q["b"] = rng.uniform(*ASSUMPTIONS["b"]["range"])
        lv = [c + rng.gauss(0, count_sd) for c in _multinomial(rng, int(q["n"]), bin_probs(dict(q, tilt=0.0)))]
        tl = [c + rng.gauss(0, count_sd) for c in _multinomial(rng, int(q["n"]), bin_probs(dict(q, tilt=1.0)))]
        if (lv[3] + lv[4]) - (lv[0] + lv[7]) >= 3 * count_sd * math.sqrt(4):
            hill += 1
        d = sum(tl[:4]) - sum(tl[4:])
        if d >= 12:
            lean += 1
        elif d >= 4:
            lean_marginal += 1
        if 2 <= max(range(8), key=lambda i: lv[i]) <= 5:
            mid_peak += 1
    return hill / n_homes, lean / n_homes, lean_marginal / n_homes, mid_peak / n_homes


def extra(ex, p0, seed):
    L = ["## Effects the booklet relies on (simulated homes)", ""]
    pr = bin_probs(dict(p0, tilt=0.0))
    L.append("Bin chances, level, nominal: " + ", ".join(f"{q:.3f}" for q in pr) +
             "; Pascal row 7 / 128: " + ", ".join(f"{c / 128:.3f}" for c in (1, 7, 21, 35, 35, 21, 7, 1)) + ".")
    L.append("")
    # one family, one run: middle pair minus edge pair
    mid = 2 * middle_two(dict(p0, tilt=0.0)); edge = 2 * edge_two(dict(p0, tilt=0.0))
    var = 80 * ((pr[3] + pr[4]) * (1 - pr[3] - pr[4]) + (pr[0] + pr[7]) * (1 - pr[0] - pr[7]) + 2 * (pr[3] + pr[4]) * (pr[0] + pr[7])) + 4 * 1.5 ** 2
    ratio, verdict = ex.observable(mid - edge, math.sqrt(var))
    L.append(f"- Hill, one level run: two middle bins {ex.fmt(mid)} vs two edge bins {ex.fmt(edge)} lentils; difference / noise = {ratio:.1f}: **{verdict}**.")
    lt = left_half(dict(p0, tilt=1.0)); prt = bin_probs(dict(p0, tilt=1.0)); qq = sum(prt[:4])
    sd = math.sqrt(4 * 80 * qq * (1 - qq) + 8 * 1.5 ** 2)
    ratio, verdict = ex.observable(2 * lt - 80, sd)
    L.append(f"- Productive failure, book under one foot (nominal b): low half {ex.fmt(lt)} vs high half {ex.fmt(80 - lt)} lentils; difference / noise = {ratio:.1f}: **{verdict}**.")
    for tag, b in (("b low", ASSUMPTIONS["b"]["range"][0]), ("b high", ASSUMPTIONS["b"]["range"][1])):
        for rt, r in (("r low", ASSUMPTIONS["r"]["range"][0]), ("r high", ASSUMPTIONS["r"]["range"][1])):
            q = dict(p0, b=b, r=r, tilt=1.0); prt = bin_probs(q); qq = sum(prt[:4]); lt = 80 * qq
            sd = math.sqrt(4 * 80 * qq * (1 - qq) + 8 * 1.5 ** 2)
            ratio, verdict = ex.observable(2 * lt - 80, sd)
            L.append(f"  - {tag}, {rt}: low half {ex.fmt(lt)} of 80, tallest bin {peak_bin(q)}; ratio {ratio:.1f}: {verdict}")
    for tag, r in (("r low", ASSUMPTIONS["r"]["range"][0]), ("r high", ASSUMPTIONS["r"]["range"][1])):
        q = dict(p0, r=r, tilt=0.0); prq = bin_probs(q)
        m2 = 80 * (prq[3] + prq[4]); e2 = 80 * (prq[0] + prq[7])
        L.append(f"  - hill at {tag}: middle pair {ex.fmt(m2)}, edge pair {ex.fmt(e2)} lentils; per bin " + ", ".join(ex.fmt(80 * x, 2) for x in prq))
    hill, lean, lean_m, midpk = homes(ex, p0, seed)
    L += ["", f"Simulated homes (1000, r and b drawn over their ranges, 80 lentils, counting sd 1.5):",
          f"- level pile is a clear hill (middle pair beats edge pair by 3 x noise): {hill:.1%} of homes",
          f"- tallest level bin is one of bins 3-6: {midpk:.1%} of homes",
          f"- tilted pile clearly leans (low half at least 12 more than high half): {lean:.1%}; marginal (4-11 more): {lean_m:.1%}; not visible: {1 - lean - lean_m:.1%}",
          f"- first lentil in the same bin 3 runs running (level, nominal): {first_same_3(dict(p0, tilt=0.0)):.1%}, so it changes in about {1 - first_same_3(dict(p0, tilt=0.0)):.0%} of homes",
          "", "Effect size modelled, not bench-tested."]
    return L
