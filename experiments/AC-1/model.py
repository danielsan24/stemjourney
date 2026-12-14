"""AC-1 expected-result model: the note a drinking straw sings when it is blown across its top, its bottom end
closed by the floor of a socket in the printed holder (stage 1, s1r5-AC-1, 2026-12-04). Read by tools/expect.py;
changes nothing in the CAD or the booklet.

Physics. A straw closed at the bottom and open at the top is a closed pipe. Blown across the top edge, its air
column sings at its lowest resonance, f = v / (4 * (L + e)), where L is the length of the air column (from the
socket floor, which closes the bottom end, to the top end of the straw) and e is the end correction at the open
top (about 0.61 x the inner radius for a free open end; more when the lower lip shades part of the opening).
The same straw out of its socket, open at both ends, sings f = v / (2 * (L + 2e)): about twice as high.
Pitch is compared in semitones: 12 * log2(f_b / f_a). Halving L raises the note by about 12 semitones (an octave:
"the same note, only higher").

Zero for every length: the closed bottom end of the straw, which is the floor of its socket. The straws are cut in
the holder's groove with their end against the groove's end wall, so the cut marks are measured from that wall,
which is the same end of the straw. Lengths 164, 146, 130, 123, 109, 97, 87 and 82 mm make about a major scale
(C D E F G A B C) with the end correction for a 6 mm straw.

The designed failure (blowing INTO the straw like a whistle) is not a number: with the lips round a closed pipe
there is no edge for the air jet to split on, the air has nowhere to go and comes back out round the lips, and no
note forms. That holds for every straw and every assumption below (categorical, not modelled as a number).

What the child does: compares two notes by ear, one straight after the other, three times. The child's "noise" is
how small a pitch difference they can reliably hear (their pitch-discrimination threshold), in semitones.
Effect size modelled, not bench-tested. Every value nobody here has measured says "assumed, not measured".
"""
import math
import random

META = {
    "exp": "AC-1", "title": "Straws that Sing",
    "response": "how many semitones higher the second straw sings than the first, compared by ear, one straight after the other",
    "unit": "semitones",
    "booklet_says": "What to expect (page 10, upside down): blowing into the straw gives only a puff; blown across the top, the "
                    "shorter the straw, the higher the note; straw 8 sounds like straw 1, only higher (the same note, about 8 notes "
                    "up); straws 3 and 4 and straws 7 and 8 are close, so some children hear them as the same.",
}

LENGTHS = (164.0, 146.0, 130.0, 123.0, 109.0, 97.0, 87.0, 82.0)   # straw 1 ... straw 8, mm, from the closed end

INPUTS = {
    "L1": {"value": LENGTHS[0], "unit": "mm", "note": "straw 1, cut at mark 1 (CAD cut mark, from the groove's end wall)"},
    "L3": {"value": LENGTHS[2], "unit": "mm", "note": "straw 3, mark 3"},
    "L4": {"value": LENGTHS[3], "unit": "mm", "note": "straw 4, mark 4 (the closest pair with straw 3: one semitone)"},
    "L7": {"value": LENGTHS[6], "unit": "mm", "note": "straw 7, mark 7"},
    "L8": {"value": LENGTHS[7], "unit": "mm", "note": "straw 8, mark 8, half of straw 1"},
    "socket_depth": {"value": 10.0, "unit": "mm", "note": "the straw stands in its socket this deep (CAD SOCKET_DEPTH); it does not change the air column, which runs from the socket floor"},
}

ASSUMPTIONS = {
    "v": {"value": 343.0, "range": (337.0, 349.0), "unit": "m/s",
          "source": "speed of sound in air, 10 to 30 degrees C (standard physics)"},
    "r_in": {"value": 2.8, "range": (2.3, 3.3), "unit": "mm",
             "source": "inner radius of a drinking straw 5 to 7 mm wide (straw ladder 3 to 5): assumed, not measured"},
    "e_factor": {"value": 0.8, "range": (0.6, 1.5), "unit": "x inner radius",
                 "source": "end correction at the open top: 0.61 for a free open end; larger when the lower lip shades the opening (assumed, not measured)"},
    "cut_err": {"value": 0.0, "range": (-2.0, 2.0), "unit": "mm",
                "source": "how far a grown-up's scissor cut lands from the mark: assumed, not measured"},
    "leak_shift": {"value": 0.0, "range": (0.0, 1.0), "unit": "semitones",
                   "source": "a small leak at a socket that is not quite tight raises a straw's note a little: assumed, not measured"},
}

NOISE = {
    "pitch_68": {"sd": 0.5, "unit": "semitones", "what": "smallest pitch step a child of 6 to 8 reliably hears, two notes one straight after the other (about 3 %): assumed, not measured"},
    "pitch_912": {"sd": 0.3, "unit": "semitones", "what": "the same for a child of 9 to 12 (about 2 %): assumed, not measured"},
}


def f_closed(L_mm, p):
    e = p["e_factor"] * p["r_in"]
    return p["v"] * 1000.0 / (4.0 * (L_mm + p["cut_err"] + e))


def f_open(L_mm, p):
    e = p["e_factor"] * p["r_in"]
    return p["v"] * 1000.0 / (2.0 * (L_mm + p["cut_err"] + 2.0 * e))


def semis(fa, fb):
    return 12.0 * math.log2(fb / fa)


RESULTS = {
    "f1": ("straw 1 (164 mm), closed: its note", lambda p: f_closed(p["L1"], p), "Hz"),
    "f8": ("straw 8 (82 mm), closed: its note", lambda p: f_closed(p["L8"], p), "Hz"),
    "d18": ("straw 8 against straw 1 (the main result)", lambda p: semis(f_closed(p["L1"], p), f_closed(p["L8"], p)), "semitones"),
    "d34": ("straw 4 against straw 3 (closest pair)", lambda p: semis(f_closed(p["L3"], p), f_closed(p["L4"], p)), "semitones"),
    "d78": ("straw 8 against straw 7 (closest pair)", lambda p: semis(f_closed(p["L7"], p), f_closed(p["L8"], p)), "semitones"),
    "d_open1_vs_8": ("straw 1 open at both ends against straw 8 in its socket (Try this too)", lambda p: semis(f_closed(p["L8"], p), f_open(p["L1"], p)), "semitones"),
    "d_open_closed1": ("straw 1 open against straw 1 closed", lambda p: semis(f_closed(p["L1"], p), f_open(p["L1"], p)), "semitones"),
}


def _nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


def _verdict(effect, sd):
    r = abs(effect) / sd
    return r, ("clear" if r >= 3 else "marginal" if r >= 1.5 else "not visible")


def extra(ex, p_nominal=None, seed=None):
    """Every comparison at the ends of every assumption, then simulated homes."""
    L = []
    p0 = _nominal()
    L += ["", "## The comparisons the booklet relies on, at the ends of every assumption", "",
          "Each straw's own cut error and leak are drawn separately in the simulated homes below; here one assumption at a time "
          "is moved to an end and applied to the higher straw of the pair (the worst case for the pair).", "",
          "| comparison | band | nominal | worst single end | verdict (worst) |", "|---|---|---|---|---|"]
    def pair(La, Lb, p, worst_side):
        pa, pb = dict(p), dict(p)
        if worst_side:
            pa["cut_err"] = -abs(p["cut_err"]); pb["cut_err"] = abs(p["cut_err"])
        return semis(f_closed(La, pa), f_closed(Lb, pb))
    for nm, (La, Lb) in (("straw 1 then straw 8", (LENGTHS[0], LENGTHS[7])),
                         ("straw 3 then straw 4", (LENGTHS[2], LENGTHS[3])),
                         ("straw 7 then straw 8", (LENGTHS[6], LENGTHS[7])),
                         ("straw 6 then straw 8 (closest pair not next to each other, step 10)", (LENGTHS[5], LENGTHS[7]))):
        nominal = pair(La, Lb, p0, False)
        worst = nominal
        for k, a in ASSUMPTIONS.items():
            for end in a["range"]:
                p = dict(p0); p[k] = end
                d = pair(La, Lb, p, True)
                if k == "leak_shift":
                    d = nominal - end       # a leak in the LONGER straw raises it towards the shorter one
                worst = min(worst, d)
        for band, sd in (("6–8", NOISE["pitch_68"]["sd"]), ("9–12", NOISE["pitch_912"]["sd"])):
            r, v = _verdict(worst, sd)
            L.append(f"| {nm} | {band} | {nominal:+.2f} | {worst:+.2f} (ratio {r:.1f}) | {v} |")
    # the 9-12 open-straw match: judged "the same note" when the gap is under the child's threshold
    L += ["", "## Try this too (9–12): straw 1 open at both ends against straw 8 in its socket", ""]
    gaps = []
    for k, a in ASSUMPTIONS.items():
        for end in a["range"]:
            p = dict(p0); p[k] = end
            gaps.append((k, end, semis(f_closed(LENGTHS[7], p), f_open(LENGTHS[0], p))))
    g0 = semis(f_closed(LENGTHS[7], p0), f_open(LENGTHS[0], p0))
    gmax = max(gaps, key=lambda t: abs(t[2]))
    L.append(f"Nominal gap {g0:+.2f} semitones; the largest at one end of one assumption {gmax[2]:+.2f} ({gmax[0]} = {gmax[1]}). "
             f"Under the 9–12 threshold ({NOISE['pitch_912']['sd']} semitones) means the child hears the same note. The open "
             "straw is weaker and harder to start; the booklet asks \"what do you notice?\" and does not rely on it.")
    # simulated homes
    rng = random.Random(20261204)
    n = 4000
    ok18 = {"6–8": 0, "9–12": 0}; scale_ok = {"6–8": 0, "9–12": 0}; close_same = {"6–8": 0, "9–12": 0}
    for _ in range(n):
        p = dict(p0)
        for k in ("v", "r_in", "e_factor"):
            p[k] = rng.uniform(*ASSUMPTIONS[k]["range"])
        fs = []
        for Lk in LENGTHS:
            q = dict(p); q["cut_err"] = rng.uniform(*ASSUMPTIONS["cut_err"]["range"])
            f = f_closed(Lk, q) * 2 ** (rng.uniform(*ASSUMPTIONS["leak_shift"]["range"]) / 12.0 if rng.random() < 0.25 else 0.0)
            fs.append(f)
        for band, sd in (("6–8", NOISE["pitch_68"]["sd"]), ("9–12", NOISE["pitch_912"]["sd"])):
            d = semis(fs[0], fs[7])
            if d / sd >= 3:
                ok18[band] += 1
            steps = [semis(fs[i], fs[i + 1]) for i in range(7)]
            if all(s > 0 for s in steps):
                scale_ok[band] += 1
            if min(steps[2], steps[6]) / sd < 1.5:
                close_same[band] += 1
    L += ["", "## Simulated homes (4000; every assumption drawn over its range, each straw its own cut error, one straw in four with a small leak)", "",
          "| band | straw 1 against straw 8 clear | every step of the scale goes up | the closest pair heard as the same (not visible) |",
          "|---|---|---|---|"]
    for band in ("6–8", "9–12"):
        L.append(f"| {band} | {100 * ok18[band] / n:.1f} % | {100 * scale_ok[band] / n:.1f} % | {100 * close_same[band] / n:.1f} % |")
    L += ["", "The booklet's result (the shorter straw sings higher; straw 1 against straw 8) rests only on the first column. "
          "The scale and the closest pairs are supporting: the What to expect box says some children hear straws 3 and 4, "
          "or 7 and 8, as the same. Step 10 asks for two straws that are not next to each other."]
    return L
