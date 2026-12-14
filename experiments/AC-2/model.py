"""AC-2 expected-result model: how much higher a plucked rubber band sounds when the bridge makes the plucked part
shorter (stage 1, s1r5-AC-2, 2026-12-04). Read by tools/expect.py; changes nothing in the CAD or booklet.

Set-up (stage 1 design, sizes to be confirmed by the CAD). A flat printed board stands on an empty cardboard box. A
household rubber band is hooked as a loop round the start post at one end and post A (or post B, Try this too) at the
other; its two strands lie on the board between the posts. A printed bridge, dropped into slot 90, 60 or 30, lifts
the band to its top edge. The plucked part is the band between the start post and the bridge's top edge.

ONE ZERO for every length: the middle of the start post (the band leaves the post there). The slot numbers are the
distance in mm from that zero to the bridge's top edge, measured along the board. Post A and post B are measured
from the same zero (their middles). Heights are measured from the board's top face.

Physics. A stretched band fixed at both ends of its plucked part vibrates at f = (1 / 2L) * sqrt(T / mu): L the
plucked length, T the tension, mu the mass per length. For rubber (neo-Hookean, volume kept): stretching a band of
unstretched cross-section A0 by the factor lam gives T = A0 * (E/3) * (lam - 1/lam^2) and mu = rho * A0 / lam, so
T / mu = (E / 3 rho) * (lam^2 - 1/lam): A0 cancels (a thick or a thin band of the same rubber at the same stretch has
the same note). lam = the loop's stretched length / its unstretched length (2 x the flat length F). The stretched loop
runs post-to-post twice (each strand rises from the post seat to the bridge top and falls to the far post) and half
round each post. Moving the bridge changes the loop only by a millimetre or two, so the tension hardly changes and
f is close to proportional to 1 / L. Friction on the bridge top may leave the two sides at slightly different
tension: assumption `mismatch`. The cardboard box makes the note louder; it does not enter f.

Pitch is compared in semitones (12 per doubling of f). A child's comparison of two plucks played one right after the
other is modelled as normal noise with sd `pitch_sd` semitones on the difference (a direction judgement: higher /
lower / the same). "Clear" means |effect| / sd >= 3 (tools/expect.py).

Planned failure (LESSONS 58): plucked before the bridge is in, the band lies on the board along its whole length;
any pluck rubs it on the board, so it gives a dull "thup", not a note. With the bridge in, the plucked part's middle
is (seat + crest) / 2 above the board, far more than a pluck's swing.

Effect size modelled, not bench-tested. E, rho, F, mismatch, pitch_sd and the pluck swing are assumed, not measured.
"""
import math
import random

META = {
    "exp": "AC-2", "title": "Stretch a Note",
    "response": "the note of the plucked part of the band (start post to the bridge's top edge), compared by ear between two slots, plucked one right after the other with the same small sideways pull",
    "unit": "semitones (12 = the same note, one octave higher)",
    "booklet_says": "Grown-up check, What to expect (upside down, page 10): each shorter setting sounds higher: 90, then 60, "
                    "then 30 goes up. 30 is about the same note as 60, only higher (9-12). Post B, the same slot: a little higher. "
                    "Before the bridge is in: a dull thup, no note.",
}

INPUTS = {
    "L90": {"value": 90.0, "unit": "mm", "note": "slot 90: zero (middle of the start post) to the bridge's top edge (CAD)"},
    "L60": {"value": 60.0, "unit": "mm", "note": "slot 60, same zero (CAD)"},
    "L30": {"value": 30.0, "unit": "mm", "note": "slot 30, same zero (CAD); half of slot 60"},
    "xA": {"value": 120.0, "unit": "mm", "note": "middle of post A from the zero (CAD)"},
    "xB": {"value": 150.0, "unit": "mm", "note": "middle of post B from the zero (CAD; Try this too)"},
    "post_d": {"value": 8.0, "unit": "mm", "note": "diameter of every post where the band sits (CAD)"},
    "seat": {"value": 1.0, "unit": "mm", "note": "height of the band's middle above the board's top face at the posts (it sits at the post's foot) (CAD)"},
    "crest": {"value": 20.0, "unit": "mm", "note": "height of the bridge's top edge above the board's top face (CAD)"},
}

ASSUMPTIONS = {
    "E": {"value": 1.5e6, "range": (1.0e6, 3.0e6), "unit": "Pa",
          "source": "small-strain modulus of household rubber bands: assumed, not measured (natural rubber is about 1-2 MPa; bands vary)"},
    "rho": {"value": 1100.0, "range": (950.0, 1250.0), "unit": "kg/m3", "source": "density of band rubber with fillers: assumed, not measured"},
    "F": {"value": 75.0, "range": (60.0, 90.0), "unit": "mm",
          "source": "the band's flat length (laid flat, not stretched): the family's check keeps it between mark 60 and mark 90; real bands not measured"},
    "mismatch": {"value": 0.0, "range": (-0.10, 0.10), "unit": "share of the tension",
                 "source": "friction on the bridge top leaves the plucked side up to 10 % tighter or slacker than the other after a move: assumed, not measured"},
    "pitch_sd": {"value": 1.5, "range": (0.7, 3.0), "unit": "semitones",
                 "source": "a 6-12 year old's error in saying which of two notes played one after the other is higher, with naming mix-ups (high/loud): assumed, not measured (children's pitch-discrimination thresholds are a few per cent, about 0.3-2 semitones; naming adds more)"},
    "swing": {"value": 4.0, "range": (2.0, 8.0), "unit": "mm",
              "source": "how far a small sideways pluck moves the band's middle: assumed, not measured"},
    "lam_note": {"value": 1.4, "range": (1.25, 1.6), "unit": "stretch factor",
                 "source": "least stretch that gives a clear ringing note instead of a floppy one: assumed, not measured"},
}

NOISE = {
    "pitch": {"sd": 1.5, "unit": "semitones", "what": "error in judging higher / lower / the same between two plucks played one right after the other (= ASSUMPTIONS pitch_sd, nominal): assumed, not measured"},
}


def strand(L, x_post, p):
    """length of one strand from the start post's middle, up over the bridge top at L, down to the far post's middle"""
    rise = p["crest"] - p["seat"]
    return math.hypot(L, rise) + math.hypot(x_post - L, rise)


def stretch(L, x_post, p):
    loop = 2.0 * strand(L, x_post, p) + math.pi * p["post_d"]
    return loop / (2.0 * p["F"])


def stretch_flat(x_post, p):
    """no bridge: the band lies straight on the board"""
    return (2.0 * x_post + math.pi * p["post_d"]) / (2.0 * p["F"])


def freq(L, x_post, p, side=1.0):
    lam = stretch(L, x_post, p)
    c2 = p["E"] / (3.0 * p["rho"]) * (lam ** 2 - 1.0 / lam)
    c2 *= (1.0 + side * p["mismatch"])
    return math.sqrt(c2) / (2.0 * L / 1000.0)


def semis(f_hi, f_lo):
    return 12.0 * math.log2(f_hi / f_lo)


def step(La, Lb, p):
    """semitones from slot La to slot Lb (post A). The tension mismatch is taken at its full size on the second slot
    only (the worst case: the bridge was moved, the first note was fresh)."""
    q = dict(p); q["mismatch"] = 0.0
    return semis(freq(Lb, p["xA"], p), freq(La, p["xA"], q))


RESULTS = {
    "f90": ("slot 90, post A: note", lambda p: freq(p["L90"], p["xA"], p), "Hz"),
    "f30": ("slot 30, post A: note", lambda p: freq(p["L30"], p["xA"], p), "Hz"),
    "s90_60": ("90 to 60: how much higher", lambda p: step(p["L90"], p["L60"], p), "semitones"),
    "s60_30": ("60 to 30: how much higher (12 = the same note, one octave up; 9-12)", lambda p: step(p["L60"], p["L30"], p), "semitones"),
    "s90_30": ("90 to 30: how much higher", lambda p: step(p["L90"], p["L30"], p), "semitones"),
    "sAB": ("Try this too: post A to post B at slot 60: how much higher", lambda p: semis(freq(p["L60"], p["xB"], p), freq(p["L60"], p["xA"], dict(p, mismatch=0.0))), "semitones"),
    "lamA": ("stretch with the bridge in, post A, slot 90", lambda p: stretch(p["L90"], p["xA"], p), "x"),
    "lamB": ("stretch with the bridge in, post B, slot 90 (largest)", lambda p: stretch(p["L90"], p["xB"], p), "x"),
    "gap": ("bridge in: height of the plucked part's middle above the board, less the swing", lambda p: (p["seat"] + p["crest"]) / 2.0 - p["swing"], "mm"),
}


def homes(p0, fn, n, seed):
    """simulated homes: every assumption drawn uniformly over its range; the child's sd is pitch_sd of that home.
    Returns shares (%) clear / marginal / not visible and the share whose single comparison came out the right way."""
    rng = random.Random(seed)
    tally = {"clear": 0, "marginal": 0, "not visible": 0}
    right = right3 = 0
    for _ in range(n):
        p = dict(p0, **{k: rng.uniform(*v["range"]) for k, v in ASSUMPTIONS.items()})
        e = fn(p)
        r = abs(e) / p["pitch_sd"]
        tally["clear" if r >= 3 else "marginal" if r >= 1.5 else "not visible"] += 1
        right += (e + rng.gauss(0.0, p["pitch_sd"])) > 0.5
        votes = sum((e + rng.gauss(0.0, p["pitch_sd"])) > 0.5 for _ in range(3))
        right3 += votes >= 2
    return {k: 100.0 * v / n for k, v in tally.items()}, 100.0 * right / n, 100.0 * right3 / n


def extra(ex, p0, seed):
    f = ex.fmt
    sd = NOISE["pitch"]["sd"]
    L = ["## What a child's ear can tell apart", "",
         "Noise of one comparison = pitch_sd (two plucks played one right after the other). Worst corner: every assumption "
         "at the end of its range that makes the effect smallest, and pitch_sd at 3.0. Simulated homes: every assumption "
         "drawn over its range at once (4000 homes); 'right way' = one noisy comparison heard as higher by more than half a semitone.", "",
         "| comparison | nominal | ratio | verdict | worst corner | ratio there | verdict there | homes clear / marginal / not visible | right way, one try | right way, best of three (fair test) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    comps = [
        ("both bands: 90 against 30", lambda p: step(p["L90"], p["L30"], p)),
        ("both bands: 90 against 60 (the smallest step)", lambda p: step(p["L90"], p["L60"], p)),
        ("both bands: 60 against 30 (9-12: the octave)", lambda p: step(p["L60"], p["L30"], p)),
        ("Try this too: post A against post B, slot 60", RESULTS["sAB"][1]),
    ]
    for i, (name, fn) in enumerate(comps):
        e = fn(p0)
        r, v = ex.observable(e, sd)
        worst = None
        keys = [k for k in ("E", "rho", "F", "mismatch") ]
        import itertools
        for combo in itertools.product(*[ASSUMPTIONS[k]["range"] for k in keys]):
            p = dict(p0, **dict(zip(keys, combo)))
            ew = fn(p)
            if worst is None or ew < worst[0]:
                worst = (ew, combo)
        rw, vw = ex.observable(worst[0], ASSUMPTIONS["pitch_sd"]["range"][1])
        h, right, right3 = homes(p0, fn, 4000, seed + 10 + i)
        L.append(f"| {name} | {e:+.1f} st | {r:.1f} | {v} | {worst[0]:+.1f} st (E {f(worst[1][0])}, rho {f(worst[1][1])}, F {f(worst[1][2])}, mismatch {f(worst[1][3])}) | {rw:.1f} | {vw} | "
                 f"{h['clear']:.1f} / {h['marginal']:.1f} / {h['not visible']:.1f} % | {right:.1f} % | {right3:.1f} % |")

    # the octave (9-12): how far from exactly 12 semitones (slot 60 against slot 30: half the length)
    rng = random.Random(seed + 99)
    errs = []
    for _ in range(4000):
        p = dict(p0, **{k: rng.uniform(*v["range"]) for k, v in ASSUMPTIONS.items()})
        errs.append(abs(step(p["L60"], p["L30"], p) - 12.0))
    within = 100.0 * sum(e <= 0.5 for e in errs) / len(errs)
    within1 = 100.0 * sum(e <= 1.0 for e in errs) / len(errs)
    L += ["", "## The octave (9-12)", "",
          f"60 against 30 at nominal: {step(p0['L60'], p0['L30'], p0):.2f} semitones (12.00 = exactly one octave). "
          f"Over the simulated homes the step is within 0.5 semitone of an octave in {within:.1f} % and within 1 semitone in {within1:.1f} % "
          "(friction on the bridge top is the main cause). The booklet says 'about the same note, only higher' and asks the 9-12 "
          "child whether it sounds like the same note; it does not rely on a perfect octave."]

    # band range edges (LESSONS 57)
    L += ["", "## Household item that sets the note: the rubber band (LESSONS 57)", "",
          "The band's flat length F sets how far it is stretched (and so the note itself), not the steps between slots. "
          "The family's check keeps F between mark 60 and mark 90.", "",
          "| band | stretch, post A, slot 90 | stretch, post B, slot 90 | clear note at post A? (stretch >= lam_note 1.4; 1.6 at the strict end) | 90 to 60 | 60 to 30 | post A to B, slot 60 | f at slot 90 |",
          "|---|---|---|---|---|---|---|---|"]
    for F in (55.0, 60.0, 75.0, 90.0, 100.0):
        p = dict(p0, F=F)
        la, lb = stretch(p["L90"], p["xA"], p), stretch(p["L90"], p["xB"], p)
        ok = "yes" if la >= 1.6 else ("yes (nominal), no at the strict end" if la >= 1.4 else "no: floppy")
        L.append(f"| F {f(F)} mm{' (outside the check)' if F < 60 or F > 90 else ''} | {la:.2f} | {lb:.2f} | {ok} | {step(p['L90'], p['L60'], p):+.1f} st | "
                 f"{step(p['L60'], p['L30'], p):+.1f} st | {RESULTS['sAB'][1](p):+.1f} st | {freq(p['L90'], p['xA'], p):.0f} Hz |")
    L += ["", "Most stretch anywhere (shortest band, post B): "
          f"{stretch(p0['L90'], p0['xB'], dict(p0, F=60.0)):.2f} x its unstretched length; household bands break far beyond that "
          "(assumed, not measured: new bands stretch to several times their length), so the check also keeps the stretch low. "
          "Bands longer than mark 90 hang floppy at post A; shorter than mark 60 are stretched more than needed."]

    # planned failure (LESSONS 58)
    L += ["", "## Planned failure: plucked before the bridge is in (LESSONS 58)", ""]
    worst_gap = (p0["seat"] + p0["crest"]) / 2.0 - ASSUMPTIONS["swing"]["range"][1]
    L += [f"- Without the bridge the band lies on the board (height {f(p0['seat'])} mm at its middle, the band's own half-width); a pluck "
          f"swings it {f(ASSUMPTIONS['swing']['range'][0])} to {f(ASSUMPTIONS['swing']['range'][1])} mm, so it rubs the board in every home and every "
          "assumption: a dull thup, no ringing note (contact is certain, not a ratio). Stretch without the bridge, post A: "
          f"{stretch_flat(p0['xA'], dict(p0, F=90.0)):.2f} to {stretch_flat(p0['xA'], dict(p0, F=60.0)):.2f}, so it is the board, not slack, that stops the note.",
          f"- With the bridge in: the plucked part's middle is {f((p0['seat'] + p0['crest']) / 2.0)} mm above the board; with the biggest assumed swing "
          f"({f(ASSUMPTIONS['swing']['range'][1])} mm) it still clears by {f(worst_gap)} mm in every home: a ringing note. "
          "Failure (no note) against fix (a note): clear in 100 % of the simulated homes; the story pattern (Teo plucks first, thup; "
          "Pia sees it lying on the board) holds over the whole range.",
          "- Near the start post the band is lowest. At slot 30 a point 3 mm from the zero sits "
          f"{p0['seat'] + (p0['crest'] - p0['seat']) * 3.0 / 30.0:.1f} mm up and swings at most "
          f"{ASSUMPTIONS['swing']['range'][1] * math.sin(math.pi * 3.0 / 30.0):.1f} mm (sideways pluck): no buzz expected."]
    return L
