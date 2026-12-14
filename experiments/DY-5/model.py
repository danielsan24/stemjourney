"""DY-5 expected-result model (stage 1, build run 7): the Courtyard Glider.
One variable: the nose cap (1, 2 or 3 dots; same outside shape, more fill = more mass at the nose).
Response = path shape (dive / glide / swoop) and the landing distance from the launch line (m).
Physics (point-mass glide with a trim condition, standard model-glider estimate):
  The pitching moment about the balance point is Cm = Cm0 - SM * CL, with SM = x_np - x_cg (static margin, fraction
  of the chord) and Cm0 > 0 from the tail setting. The glider settles at CL_trim = Cm0 / SM.
  - SM below sm_min, or CL_trim above CL_max: the nose rises, it slows below flying speed and drops, again and again
    (swoop). Distance = launch height x a poor effective glide ratio.
  - Otherwise it needs the trim speed v = sqrt(2 m g / (rho S CL_trim)). Released slower (a gentle push), it dips
    dh = (v^2 - v0^2) / 2g to gain speed. If dh >= the launch height it hits the ground still diving (dive):
    distance = v0 * sqrt(2h/g) * lift_factor. Else it glides from h - dh at L/D = CL / (CD0 + k CL^2),
    plus the dip's own run of about 2 x dh.
So: cap 3 (balance far forward, big SM, small CL_trim, high trim speed) dives short; cap 2 glides farthest;
cap 1 (balance near or behind the neutral point) swoops. Effect size modelled, not bench-tested.
Every assumption is assumed, not measured, unless a source is named.
"""
import math
import random

META = {"exp": "DY-5", "title": "The Courtyard Glider",
        "response": "landing distance from the launch line, and the path shape (dive / glide / swoop)", "unit": "m",
        "booklet_says": "not built; cap 3 dives, about 2 to 4 m; cap 2 dips then glides, about 4 to 7 m (LW-PLA) or 3 to 6 m (PLA); cap 1 swoops, short and uneven"}

RHO, G = 1.225, 9.81
CG = {1: 0.423, 2: 0.32, 3: 0.12}         # balance point as built (stage 2A, cad/oracle.json), fraction of the chord from the wing front edge
MASS_LW = {1: 34.2, 2: 37.5, 3: 47.3}     # flying mass with each cap, LW-PLA set, g (stage 2A CAD, model estimate)
MASS_PLA = {1: 41.5, 2: 44.7, 3: 54.5}    # PLA fallback set, g (stage 2A CAD)

INPUTS = {
    "cap": {"value": 2.0, "unit": "dots", "note": "the one variable: cap 1, 2 or 3"},
    "S": {"value": 0.0322, "unit": "m²", "note": "wing area, two 165 × 95 mm panels + joiner (stage 2A CAD)"},
    "span": {"value": 0.352, "unit": "m", "note": "wing span (spec §8)"},
    "pla": {"value": 0.0, "unit": "0/1", "note": "0 = LW-PLA set, 1 = PLA fallback set"},
    "tape_g": {"value": 0.0, "unit": "g", "note": "extra tape on the nose (designed failure: 1 g)"},
}
ASSUMPTIONS = {
    "v0": {"value": 4.5, "range": (3.5, 5.5), "unit": "m/s", "source": "release speed of a gentle, level push: assumed, not measured"},
    "h": {"value": 1.4, "range": (1.1, 1.5), "unit": "m", "source": "launch height, shoulder of a 9-12 child (1.1) to a grown-up (1.5): assumed, not measured"},
    "x_np": {"value": 0.46, "range": (0.42, 0.50), "unit": "chord", "source": "neutral point of wing + tail: assumed, not measured"},
    "Cm0": {"value": 0.06, "range": (0.045, 0.075), "unit": "–", "source": "nose-up moment from the middle tail slot: assumed, not measured"},
    "CL_max": {"value": 0.8, "range": (0.7, 0.9), "unit": "–", "source": "flat-plate wing near the stall at low speed: assumed, not measured"},
    "CD0": {"value": 0.07, "range": (0.05, 0.09), "unit": "–", "source": "flat plate, skewer, tail at low Reynolds number: assumed, not measured"},
    "cg_err": {"value": 0.0, "range": (-0.04, 0.04), "unit": "chord", "source": "build-to-build shift of the balance point (tape, glue, print): assumed, not measured"},
    "lift_dive": {"value": 1.4, "range": (1.1, 1.8), "unit": "×", "source": "how much lift stretches a dive past a dropped stone: assumed, not measured"},
    "ld_swoop": {"value": 2.5, "range": (1.5, 3.5), "unit": "–", "source": "effective glide ratio of a stalling swoop: assumed, not measured"},
}
NOISE = {"distance": {"sd": 0.20, "unit": "× the distance (relative)", "what": "launch-to-launch variation and pacing the landing in steps: assumed, not measured"}}

SM_MIN = 0.03


def _cap(p):
    return int(round(p["cap"]))


def mass_kg(p):
    c = _cap(p)
    return ((MASS_PLA if p["pla"] >= 0.5 else MASS_LW)[c] + p["tape_g"]) / 1000.0


def cg(p):
    c = _cap(p)
    # 1 g of tape at the nose tip (about 85 mm ahead of the wing's front edge, chord 95 mm) moves the balance forward
    m = mass_kg(p) * 1000.0
    shift = p["tape_g"] * (CG[c] + 0.89) / m
    return CG[c] - shift + p["cg_err"]


SLOT_STEP = 0.0375  # change of Cm0 per tail slot (3° of tail setting, stage 2A; 0.025 per 2° as in stage 1): assumed, not measured


def trimmed(p):
    """The grown-up's 3-launch check before the session: with cap 2 on, try the middle, then the other tail slots, and keep
    the slot where cap 2 glides farthest. Every cap then flies with that slot (one variable: the cap)."""
    if "slot" in p:
        return p
    best = None
    for s in (0, -1, 1):
        q = dict(p, slot=s)
        sh, d = _raw(dict(q, cap=2.0, tape_g=0.0))
        score = (sh == "glide", d)
        if best is None or score > best[0]:
            best = (score, s)
    return dict(p, slot=best[1])


def shape_and_distance(p):
    return _raw(trimmed(p))


def _raw(p):
    sm = p["x_np"] - cg(p)
    Cm0 = p["Cm0"] + SLOT_STEP * p.get("slot", 0)
    if sm < SM_MIN:
        return "swoop", p["h"] * p["ld_swoop"]
    cl = Cm0 / sm
    if cl > p["CL_max"]:
        return "swoop", p["h"] * p["ld_swoop"]
    v2 = 2 * mass_kg(p) * G / (RHO * p["S"] * cl)
    dh = max(0.0, (v2 - p["v0"] ** 2) / (2 * G))
    if dh >= p["h"]:
        return "dive", p["v0"] * math.sqrt(2 * p["h"] / G) * p["lift_dive"]
    k = 1.0 / (math.pi * 0.8 * p["span"] ** 2 / p["S"])
    ld = cl / (p["CD0"] + k * cl * cl)
    return "glide", (p["h"] - dh) * ld + 2.0 * dh


def dist(p):
    return shape_and_distance(p)[1]


def trim_speed(p):
    p = trimmed(p)
    sm = p["x_np"] - cg(p)
    cl = (p["Cm0"] + SLOT_STEP * p["slot"]) / sm if sm > 0 else 9.9
    return math.sqrt(2 * mass_kg(p) * G / (RHO * p["S"] * min(cl, p["CL_max"])))


RESULTS = {
    "c1": ("cap 1, LW-PLA", lambda p: dist(dict(p, cap=1.0)), "m"),
    "c2": ("cap 2, LW-PLA", lambda p: dist(dict(p, cap=2.0)), "m"),
    "c3": ("cap 3, LW-PLA", lambda p: dist(dict(p, cap=3.0)), "m"),
    "c3t": ("cap 3 + 1 g tape (designed failure), LW-PLA", lambda p: dist(dict(p, cap=3.0, tape_g=1.0)), "m"),
    "c2p": ("cap 2, PLA set", lambda p: dist(dict(p, cap=2.0, pla=1.0)), "m"),
    "c3p": ("cap 3, PLA set", lambda p: dist(dict(p, cap=3.0, pla=1.0)), "m"),
    "v2": ("trim speed, cap 2, LW-PLA", lambda p: trim_speed(dict(p, cap=2.0)), "m/s"),
    "v3": ("trim speed, cap 3, LW-PLA", lambda p: trim_speed(dict(p, cap=3.0)), "m/s"),
}


def _effect(ex, p, f_lo, f_hi, reps, rng):
    lo, hi = f_lo(p), f_hi(p)
    sd = NOISE["distance"]["sd"]
    est = []
    for _ in range(300):
        a = sum(lo * (1 + rng.gauss(0, sd)) for _ in range(reps)) / reps
        b = sum(hi * (1 + rng.gauss(0, sd)) for _ in range(reps)) / reps
        est.append(b - a)
    return hi - lo, ex.stats(est)["sd"]


def extra(ex, p0, seed):
    rng = random.Random(seed)
    L = ["## Path shapes at the nominal build", "", "| set | cap 1 | cap 2 | cap 3 | cap 3 + tape |", "|---|---|---|---|---|"]
    for pla, name in ((0.0, "LW-PLA"), (1.0, "PLA")):
        cells = []
        for c, t in ((1, 0), (2, 0), (3, 0), (3, 1)):
            s, d = shape_and_distance(dict(p0, cap=float(c), pla=pla, tape_g=float(t)))
            cells.append(f"{s}, {ex.fmt(d)} m")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    comps = [("cap 3 → cap 2 (dive → glide)", lambda p: dist(dict(p, cap=3.0)), lambda p: dist(dict(p, cap=2.0))),
             ("cap 3 + tape → cap 2 (designed failure → fix)", lambda p: dist(dict(p, cap=3.0, tape_g=1.0)), lambda p: dist(dict(p, cap=2.0))),
             ("cap 1 → cap 2 (swoop → glide)", lambda p: dist(dict(p, cap=1.0)), lambda p: dist(dict(p, cap=2.0)))]
    L += ["", "## Distance contrasts (LW-PLA set)", "", "| comparison | band | effect | SE (one family) | ratio | verdict |", "|---|---|---|---|---|---|"]
    for name, flo, fhi in comps:
        for reps, band in ((1, "one launch"), (3, "middle of three")):
            eff, se = _effect(ex, p0, flo, fhi, reps, rng)
            r, v = ex.observable(eff, se)
            L.append(f"| {name} | {band} | {ex.fmt(eff)} m | {ex.fmt(se)} m | {r:.1f} | {v} |")
    L += ["", "## Simulated homes (every assumption drawn over its range at once, 500 homes, three launches per cap)", "",
          "| set | cap 3 dives | cap 3+tape dives | cap 2 glides | cap 1 swoops | cap 3→2 not visible | marginal | clear |", "|---|---|---|---|---|---|---|---|"]
    for pla, name in ((0.0, "LW-PLA"), (1.0, "PLA")):
        n = {"d3": 0, "d3t": 0, "g2": 0, "s1": 0, "not visible": 0, "marginal": 0, "clear": 0}
        for _ in range(500):
            p = dict(p0, pla=pla)
            for k, a in ASSUMPTIONS.items():
                p[k] = rng.uniform(*a["range"])
            n["d3"] += shape_and_distance(dict(p, cap=3.0))[0] == "dive"
            n["d3t"] += shape_and_distance(dict(p, cap=3.0, tape_g=1.0))[0] == "dive"
            n["g2"] += shape_and_distance(dict(p, cap=2.0))[0] == "glide"
            n["s1"] += shape_and_distance(dict(p, cap=1.0))[0] == "swoop"
            eff, se = _effect(ex, p, lambda q: dist(dict(q, cap=3.0)), lambda q: dist(dict(q, cap=2.0)), 3, rng)
            n[ex.observable(eff, se)[1]] += 1
        L.append(f"| {name} | {n['d3']/5:.0f} % | {n['d3t']/5:.0f} % | {n['g2']/5:.0f} % | {n['s1']/5:.0f} % | "
                 f"{n['not visible']/5:.1f} % | {n['marginal']/5:.1f} % | {n['clear']/5:.1f} % |")
    L += ["", "### Worst case for the glide (all assumptions at their worst at once)", ""]
    bad = dict(p0, v0=3.5, h=1.1, x_np=0.42, Cm0=0.075, CL_max=0.7, CD0=0.06, cg_err=0.04, lift_dive=1.8)
    for c in (1, 2, 3):
        s, d = shape_and_distance(dict(bad, cap=float(c)))
        L.append(f"- cap {c}: {s}, {ex.fmt(d)} m")
    L.append("- In this corner cap 2 can swoop: the booklet's help row (move the tail to the other slot, or try the next cap) is the fix; it is trimming, not a failure.")
    return L
