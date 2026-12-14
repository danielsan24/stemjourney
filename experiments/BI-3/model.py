"""BI-3 expected-result model (stage 1, s1-r7b-BI-3, 2026-12-11). Replaces the sugar x warmth candidate of 2026-11-26.
Design: one sachet of dried yeast (7 g) stirred into 100 ml of warm tap water; 30 ml of that mix in each yoghurt pot.
Pot A: nothing added. Pot B: 1 level bottle cap (about 5 ml) of sugar. Pot C (9-12): 1 level bottle cap of salt.
Cling-film lid with an open tube; the tube's end is 10 mm under water in a second pot. Response = bubbles in one minute.
Physics: the mix cools in the pot; carbon dioxide first dissolves (the mix must fill up before bubbles come), then leaves
by the tube. Early on, warm air under the film lid swells a little and pushes a few bubbles out of EVERY tube.
Clock (stage 2C, 2026-12-11): t = 0 is the moment the yeast goes into the warm water; the booklet starts the timer there.
Everything that can be ready is ready before (water pots, powders, film lids, strips of tape). After it come: stir the jug,
6 to 9 fills, stir the pots, then lid, band, bridge, tape and tube for each pot, and the press check. Estimate: the first
count starts at about minute 8 (2 pots) to 10 (3 pots) and is over by about minute 12.
Effect size modelled, not bench-tested.
"""
import math, random

META = {"exp": "BI-3", "title": "Yeast Breathes",
        "response": "bubbles leaving one tube in one minute",
        "unit": "bubbles/min",
        "booklet_says": "What to expect (grown-up only): first count (timer at about 8 to 12 minutes): 0 to about 8 from pots A and C, pot B alike or already ahead; from 20 minutes on, 0 to 5 from pots A and C and about 10 to 60 from pot B"}

INPUTS = {
    "yeast_g": {"value": 7.0 * 30 / 100, "unit": "g", "note": "dried yeast in one pot: 7 g sachet in 100 ml, 30 ml taken"},
    "mix_ml": {"value": 30.0, "unit": "ml", "note": "three fills of a 10 ml syringe"},
    "room_c": {"value": 20.0, "unit": "°C", "note": "kitchen"},
}
ASSUMPTIONS = {
    "q_mmol": {"value": 8.0, "range": (4.0, 14.0), "unit": "mmol CO2 per g dry yeast per hour at 33 °C", "source": "order of magnitude for baker's yeast with plenty of sugar; assumed, not measured"},
    "start_c": {"value": 33.0, "range": (30.0, 36.0), "unit": "°C", "source": "comfortably warm tap water after mixing; assumed, not measured"},
    "cool_min": {"value": 30.0, "range": (20.0, 45.0), "unit": "min", "source": "cooling time constant of 30 ml in a plastic pot under film; assumed, not measured"},
    "q10": {"value": 2.0, "range": (1.8, 3.0), "unit": "–", "source": "rate change per 10 °C, textbook range"},
    "wake_min": {"value": 5.0, "range": (2.0, 10.0), "unit": "min", "source": "dried yeast starts to work; assumed, not measured"},
    "dissolve_mM": {"value": 30.0, "range": (25.0, 40.0), "unit": "mmol/l", "source": "carbon dioxide that stays dissolved at 25–30 °C and 1 atm (textbook about 26–34), a little over for slow bubbling"},
    "bubble_ml": {"value": 0.10, "range": (0.06, 0.18), "unit": "ml", "source": "Tate's law, pi x d x 0.07 N/m / (rho g) with d 3 to 5 mm: 0.07 to 0.11 ml; wider for bubbles that join"},
    "leak": {"value": 0.2, "range": (0.0, 0.5), "unit": "share of the gas", "source": "gas lost at the film, band and tape; assumed, not measured"},
    "own_rate": {"value": 1.0, "range": (0.0, 4.0), "unit": "bubbles/min", "source": "pots without sugar after 20 min: yeast's own small stores; assumed, not measured"},
    "lid_min": {"value": 6.0, "range": (4.0, 8.0), "unit": "min", "source": "time on the timer when a pot gets its film lid: stirring, 6 to 9 fills, then the lids; estimate, not measured"},
    "early_air": {"value": 4.0, "range": (0.0, 8.0), "unit": "bubbles/min, one minute after the lid is on", "source": "a few ml of swelling air and water vapour over the first minutes under the lid, part of it taken up by the slack film; estimate, not measured"},
}
NOISE = {"count": {"sd": 2.0, "unit": "bubbles/min (+ √rate + 10 %)", "what": "one-minute count: chance, jumps between minutes, miscounts; assumed, not measured"}}


def noise(v):
    return math.sqrt(max(v, 0) + NOISE["count"]["sd"] ** 2 + (0.1 * v) ** 2)


def gas(p, t):
    """Bubbles a minute made from sugar, t minutes after mixing."""
    made, dt, r = 0.0, 0.25, 0.0
    need = p["mix_ml"] / 1000 * p["dissolve_mM"]      # mmol that stays dissolved
    s = 0.0
    while s < t:
        s += dt
        c = p["room_c"] + (p["start_c"] - p["room_c"]) * math.exp(-s / p["cool_min"])
        r = p["yeast_g"] * p["q_mmol"] / 60 * p["q10"] ** ((c - 33) / 10) if s > p["wake_min"] else 0.0   # mmol/min
        made += r * dt
    return r * 24.5 * (1 - p["leak"]) / p["bubble_ml"] if made > need else 0.0


def air(p, t):
    return p["early_air"] * math.exp(-(t - p["lid_min"] - 1) / 2.5)


def rate(p, t, sugar):
    own = p["own_rate"] * min(1, max(0, (t - p["wake_min"]) / 10))     # comes on over about 10 minutes
    return air(p, t) + (max(gas(p, t), own) if sugar else own)


FIRST = 10      # minute of the first count on the timer (about 8 to 12)
RESULTS = {
    "a_early": ("pot A (or C), first count, minute 10", lambda p: rate(p, FIRST, False), "bubbles/min"),
    "b_early": ("pot B, first count, minute 10", lambda p: rate(p, FIRST, True), "bubbles/min"),
    "a_20": ("pot A (or C), minute 20", lambda p: rate(p, 20, False), "bubbles/min"),
    "b_20": ("pot B, minute 20", lambda p: rate(p, 20, True), "bubbles/min"),
    "b_25": ("pot B, minute 25", lambda p: rate(p, 25, True), "bubbles/min"),
    "b_30": ("pot B, minute 30", lambda p: rate(p, 30, True), "bubbles/min"),
}


def verdict(x):
    return "clear" if x >= 3 else "marginal" if x >= 1.5 else "not visible"


def extra(ex, p0, seed):
    L = ["## B against A: is the difference visible?", "",
         "Ratio = difference / noise of one family's comparison. 6–8 count each tube twice, at about 20 and 25 minutes (noise × 0.71); taken at minute 20, the earlier and weaker one. 9–12 use the middle of three counts (noise × 0.67).", "",
         "| build | minute 10 (first count) | 6–8, two counts added | 9–12, middle of three |", "|---|---|---|---|"]

    def ratios(p):
        def one(t):
            a, b = rate(p, t, False), rate(p, t, True)
            return (b - a) / math.hypot(noise(a), noise(b))
        return one(FIRST), one(20) * 2 ** 0.5, one(25) / 0.67
    rows = [("nominal", p0)]
    for k, v in ASSUMPTIONS.items():
        rows += [(f"{k} {w} ({x})", dict(p0, **{k: x})) for w, x in zip(("low", "high"), v["range"])]
    for name, p in rows:
        L.append("| " + name + " | " + " | ".join(f"{x:.1f} {verdict(x)}" for x in ratios(p)) + " |")
    rng, n = random.Random(seed), 2000
    tally = [{"clear": 0, "marginal": 0, "not visible": 0} for _ in range(3)]
    for _ in range(n):
        p = dict(p0, **{k: rng.uniform(*v["range"]) for k, v in ASSUMPTIONS.items()})
        for i, x in enumerate(ratios(p)):
            tally[i][verdict(x)] += 1
    L += ["", f"## Simulated homes ({n}, every assumption drawn over its range)", "", "| comparison | clear | marginal | not visible |", "|---|---|---|---|"]
    for name, t in zip(("first count, minute 10", "6–8, two counts added", "9–12, middle of three"), tally):
        L.append(f"| {name} | " + " | ".join(f"{100*t[k]/n:.1f} %" for k in ("clear", "marginal", "not visible")) + " |")
    L += ["", "## The first count, by the minute on the timer", "",
          "Alike = the difference is inside one family's counting noise (ratio under 1.5). Which of the two a family sees depends on how fast the lids go on, on the yeast and on the water; the booklet treats both as a real result.", "",
          "| timer | pot A, p05 / p50 / p95 | pot B, p05 / p50 / p95 | counts look alike | pot B clearly ahead |", "|---|---|---|---|---|"]
    for t in (8, 9, 10, 11, 12):
        A, B, alike, clear = [], [], 0, 0
        rng = random.Random(seed)
        for _ in range(n):
            p = dict(p0, **{k: rng.uniform(*v["range"]) for k, v in ASSUMPTIONS.items()})
            a, b = rate(p, t, False), rate(p, t, True)
            x = (b - a) / math.hypot(noise(a), noise(b))
            A.append(a); B.append(b); alike += x < 1.5; clear += x >= 3
        A.sort(); B.sort()
        q = lambda v: " / ".join(f"{v[int(f * n)]:.1f}" for f in (.05, .5, .95))
        L.append(f"| minute {t} | {q(A)} | {q(B)} | {100*alike/n:.0f} % | {100*clear/n:.0f} % |")
    return L
