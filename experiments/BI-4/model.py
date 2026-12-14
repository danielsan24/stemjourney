"""BI-4 expected-result model (stage 1, build run 7): Listen to Your Heart.
One variable: what the person has just done (sat still / danced for 1 minute / sat still again for 3 minutes).
Response: beats counted in 15 seconds. One beat = one "lub-dub" pair = one tap; the grown-up counts the taps.
  rate(t) = rest + rise * exp(-t / tau), t in seconds from the end of the dance; a count is the mean rate over its
  15 s window, divided by 4. Resting count = the middle of three counts.
Second part: is the beat loud enough? Level at the ear in dB above what a child can just hear in a quiet room, for
  a T-shirt with the cup flat and for a thick jumper (the planned failure), with the sound lost along the tube.
Every value is a general textbook-size estimate, assumed, not measured, unless a source is named. Effect sizes are
modelled, not bench-tested. The numbers are for planning only: they are not a medical reference, and the booklet
never prints a resting rate or calls a count normal.
"""
import math
import random

META = {"exp": "BI-4", "title": "Listen to Your Heart",
        "response": "heartbeats counted in 15 seconds (one lub-dub = one beat)", "unit": "beats in 15 s",
        "booklet_says": "model estimate, not bench-tested: straight after the dance the count is often about 4 to 13 beats higher "
                        "than the resting count; after 3 minutes of sitting still it is close to the resting count again, often 0 to 3 beats above"}

INPUTS = {
    "win": {"value": 15.0, "unit": "s", "note": "length of one count"},
    "later": {"value": 180.0, "unit": "s", "note": "sitting still before the second count after the dance"},
    "tube_len": {"value": 0.50, "unit": "m", "note": "tube length"},
    "tube_in": {"value": 3.0, "unit": "mm", "note": "inside width of the tube (the FL-4 silicone tube; 3 to 4 mm allowed)"},
}
ASSUMPTIONS = {
    "rest": {"value": 85.0, "range": (65.0, 105.0), "unit": "beats/min", "source": "child sitting still: broad textbook range, assumed, not measured"},
    "rise": {"value": 50.0, "range": (30.0, 75.0), "unit": "beats/min", "source": "rise at the end of 1 minute of dancing or marching at the child's own pace: assumed, not measured"},
    "tau": {"value": 60.0, "range": (35.0, 100.0), "unit": "s", "source": "how quickly the rate falls while sitting: assumed, not measured"},
    "start": {"value": 15.0, "range": (8.0, 30.0), "unit": "s", "source": "time from the end of the move to 'Go' with the run-7 procedure (practise once sitting; a grown-up holds the listener ready by the chair; the mover sits down at once; 'Go!' as soon as the beat is heard): assumed, not measured (script review 2C row 1: 30 to 60 s without this procedure)"},
    "tee": {"value": 18.0, "range": (8.0, 28.0), "unit": "dB", "source": "beat above what can just be heard, T-shirt, cup flat, quiet room: assumed, not measured"},
    "jumper": {"value": 20.0, "range": (10.0, 30.0), "unit": "dB", "source": "lost through a thick jumper (air leaks under the rim, soft layers): assumed, not measured"},
}
NOISE = {"rest1": {"sd": 1.2, "unit": "beats", "what": "one resting 15 s count (start, end, a missed tap): assumed, not measured"},
         "after1": {"sd": 2.0, "unit": "beats", "what": "one 15 s count after the dance (fast taps, loud breathing): assumed, not measured"}}


def count(p, t0):
    """beats in a window of p['win'] seconds that starts t0 s after the dance"""
    w, tau = p["win"], p["tau"]
    mean = p["rest"] + p["rise"] * tau / w * (math.exp(-t0 / tau) - math.exp(-(t0 + w) / tau))
    return mean * w / 60.0


def tube_loss(p, f=100.0):
    """dB lost to the tube wall (wide-tube visco-thermal formula, air at 20 C)"""
    r = p["tube_in"] / 2000.0
    a = (1 / r) * math.sqrt(2 * math.pi * f * 1.81e-5 / (2 * 1.2 * 343.0 ** 2)) * 1.48
    return 8.686 * a * p["tube_len"]


def rest15(p):
    return p["rest"] * p["win"] / 60.0


RESULTS = {
    "rest15": ("resting count", rest15, "beats in 15 s"),
    "after15": ("count straight after the dance", lambda p: count(p, p["start"]), "beats in 15 s"),
    "up15": ("straight after the dance minus resting", lambda p: count(p, p["start"]) - rest15(p), "beats in 15 s"),
    "late15": ("count after 3 minutes of sitting", lambda p: count(p, p["later"]), "beats in 15 s"),
    "left15": ("after 3 minutes of sitting minus resting", lambda p: count(p, p["later"]) - rest15(p), "beats in 15 s"),
    "down15": ("straight after the dance minus after 3 minutes", lambda p: count(p, p["start"]) - count(p, p["later"]), "beats in 15 s"),
    "m1": ("count 1 minute after the dance", lambda p: count(p, 60.0), "beats in 15 s"),
    "m2": ("count 2 minutes after the dance", lambda p: count(p, 120.0), "beats in 15 s"),
    "down2": ("straight after the dance minus 2 minutes later (Try this too)", lambda p: count(p, p["start"]) - count(p, 120.0), "beats in 15 s"),
    "loss": ("sound lost along the tube", tube_loss, "dB"),
    "hear_tee": ("T-shirt: beat above what can just be heard", lambda p: p["tee"] - tube_loss(p), "dB"),
    "hear_jumper": ("thick jumper: beat above what can just be heard", lambda p: p["tee"] - p["jumper"] - tube_loss(p), "dB"),
}


def extra(ex, p0, seed):
    rng = random.Random(seed)
    # standard error of the middle of three resting counts
    xs = [sorted(rng.gauss(0, NOISE["rest1"]["sd"]) for _ in range(3))[1] for _ in range(20000)]
    sr = math.sqrt(sum(x * x for x in xs) / len(xs))
    sa = NOISE["after1"]["sd"]
    s_up, s_dn = math.hypot(sr, sa), math.hypot(sa, sa)
    U, D, Lf = RESULTS["up15"][1], RESULTS["down15"][1], RESULTS["left15"][1]
    L = ["## Can a family see it? (one family, resting = middle of three counts, after = one count)", "",
         "| comparison | effect | noise | ratio | verdict |", "|---|---|---|---|---|"]
    for lab, e, s in (("straight after the dance against resting", U(p0), s_up), ("3 minutes later against straight after", D(p0), s_dn)):
        r, v = ex.observable(e, s)
        L.append(f"| {lab} | {ex.fmt(e)} | {ex.fmt(s)} | {r:.1f} | {v} |")
    bad = dict(p0, rise=30.0, tau=35.0, start=30.0)
    r, v = ex.observable(U(bad), s_up)
    L += ["", "## Worst case (small rise, quick fall, late start, all at once)", "",
          f"- up {U(bad):.1f} beats, ratio {r:.1f}: {v}. Reported, not a stop (steps 13-17: listener held ready, sit down at once, 'Go!' within about 15 seconds)."]
    tal = {"up": {}, "down": {}, "down2": {}}
    D2 = RESULTS["down2"][1]
    ups, lefts, wrong, near, jn, tn, nodrop, small = [], [], 0, 0, 0, 0, 0, 0
    N = 4000
    for _ in range(N):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        for k, f, s in (("up", U, s_up), ("down", D, s_dn), ("down2", D2, s_dn)):
            v = ex.observable(f(p), s)[1]
            tal[k][v] = tal[k].get(v, 0) + 1
        ups.append(U(p)); lefts.append(Lf(p))
        wrong += U(p) + rng.gauss(0, s_up) <= 0
        nodrop += D(p) + rng.gauss(0, s_dn) <= 0
        small += D(p) + rng.gauss(0, s_dn) < 3
        near += Lf(p) <= 3.0
        jn += p["tee"] - p["jumper"] - tube_loss(p) < 6
        tn += p["tee"] - tube_loss(p) < 6
    L += ["", f"## Simulated homes (every assumption drawn over its range, {N} homes)", ""]
    for k, lab in (("up", "straight after against resting"), ("down", "3 minutes later against straight after"), ("down2", "Try this too: 2 minutes later against straight after")):
        L.append("- " + lab + ": " + ", ".join(f"{v} {100*tal[k].get(v,0)/N:.1f} %" for v in ("not visible", "marginal", "clear")) + ".")
    ups.sort(); lefts.sort()
    q = lambda a, f: a[int(f * (N - 1))]
    L += [f"- true rise: {q(ups,.05):.1f} to {q(ups,.95):.1f} beats (5 to 95 %); left after 3 minutes: {q(lefts,.05):.1f} to {q(lefts,.95):.1f} beats; 3 beats or fewer left in {100*near/N:.1f} % of homes.",
          f"- a family counts no rise at all, or a fall: {100*wrong/N:.1f} % of homes.",
          f"- a family's last count is not lower than the one just after the move: {100*nodrop/N:.1f} %; lower by under 3 beats: {100*small/N:.1f} % of homes.",
          "", "## Planned failure: the cup on a thick jumper (6 dB above the hearing limit is taken as 'easy to follow')", "",
          f"- nominal: jumper {RESULTS['hear_jumper'][1](p0):.0f} dB, T-shirt {RESULTS['hear_tee'][1](p0):.0f} dB.",
          f"- simulated homes: jumper too faint to follow in {100*jn/N:.1f} %; T-shirt too faint in {100*tn/N:.1f} % (they feel the beat at the wrist instead).",
          "- The booklet and the story's answer do not rest on the jumper trial: a reader who hears the beat through the jumper goes straight on.",
          "", "## Household tube at both edges of the allowed range", ""]
    for d in (3.0, 4.0):
        L.append(f"- inside {d:.0f} mm, 50 cm long: {tube_loss(dict(p0, tube_in=d)):.1f} dB lost; verdict: no matter.")
    return L
