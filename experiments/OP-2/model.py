"""OP-2 expected-result model: how many drawings a child can count between two foil mirrors standing at 90, 60
and 45 degrees (stage 1, s1r5-OP-2, 2026-12-03). Read by tools/expect.py; changes nothing in the CAD or booklet.

Physics. Two flat mirrors meeting at an angle A (A divides 360 exactly here) make the drawing and its reflections
fill the circle in n = 360 / A slices: the real drawing plus n - 1 copies. A copy that sits k slices away from the
real drawing (going round either way) is made by k reflections, so the copies come in pairs with k = 1 ... n/2 - 1,
and the one opposite the real drawing (k = n/2) is a single copy. Each reflection on foil keeps only a share R of
the light (and adds a little blur), so a copy made by k reflections has brightness R^k of the real drawing. A child
counts a copy when its brightness is at least the threshold T. So the deepest countable copy is
d = floor(ln T / ln R), and the count is 1 + 2 * min(d, n/2 - 1) + (1 if d >= n/2 else 0).

Sight line (added in stage 2A revision s2a2-r5-OP-2). A copy only counts if the child's eye can see it: unfolded round the
corner, the straight line from the eye to the copy must cross every mirror it bounces off INSIDE the mirror (no further
than the mirror's length from the corner, above the slot floor, below the mirror's top edge, and above the stand where the
stand covers the mirror), and no part of the path may pass through the stand (12 mm high, about 40 mm out from the corner).
The arrow is a 20 mm line across the V, sampled at 5 points; a copy counts when at least 3 of the 5 points are seen (more
than half the arrow). The count is then the copies that are both seen and bright enough. sight_mask() does this; the CAD
module (cad/op_2.py) runs it with the exported sizes and asserts the counts at the stated eye position.

Zero for every count: the real drawing is drawing 1 (the child starts there).
Effect size modelled, not bench-tested. R and T are assumed, not measured; a human with printed parts and foil decides.
"""
import math
import random

META = {
    "exp": "OP-2", "title": "Infinite Patterns",
    "response": "drawings the child counts in the mirrors, the real drawing too, starting from the real one (the one between the mirrors), one eye just above the mirror tops",
    "unit": "drawings",
    "booklet_says": "Grown-up check, What to expect (upside down, page 10): 90: 4 drawings; 60: 6; 45: 8, the real one too. "
                    "Smaller angle, more drawings. With dull or wrinkled foil the farthest ones may be too dim to count.",
}

INPUTS = {
    "angle_wide": {"value": 90.0, "unit": "degrees", "note": "slot 90 of the stand (CAD)"},
    "angle_mid": {"value": 60.0, "unit": "degrees", "note": "slot 60 of the stand (CAD)"},
    "angle_narrow": {"value": 45.0, "unit": "degrees", "note": "slot 45 of the stand (CAD)"},
    "mirror_l": {"value": 90.0, "unit": "mm", "note": "mirror length from the corner (CAD MIRROR_L)"},
    "mirror_h": {"value": 80.0, "unit": "mm", "note": "mirror height (CAD MIRROR_H); its top edge is mirror_h + slot_floor above the paper"},
    "slot_floor": {"value": 1.6, "unit": "mm", "note": "the mirror stands on the slot floor (CAD SLOT_FLOOR)"},
    "stand_h": {"value": 12.0, "unit": "mm", "note": "stand height: it hides the mirrors below it and blocks low paths (CAD STAND_H)"},
    "stand_e": {"value": 4.4, "unit": "mm", "note": "stand outline: quarter disc centred at (-e, -e) behind the corner (CAD slot width + WALL_OUT)"},
    "stand_rq": {"value": 44.4, "unit": "mm", "note": "radius of that quarter disc (CAD R_SLOT + e): the stand reaches about 39 mm along the V's middle line"},
    "arrow_r": {"value": 65.0, "unit": "mm", "note": "the real arrow's middle, on the V's middle line, re-centred for every slot (features.json drawing_spot_*): halfway from the stand's round edge to the mirrors' far ends"},
    "arrow_len": {"value": 20.0, "unit": "mm", "note": "the arrow, about 2 cm, drawn across the V"},
}

ASSUMPTIONS = {
    "R_flat": {"value": 0.70, "range": (0.50, 0.85), "unit": "share of light",
               "source": "mirror-like reflection of kitchen foil wrapped round a flat printed plate and rubbed flat with a cloth: assumed, not measured"},
    "T": {"value": 0.10, "range": (0.05, 0.15), "unit": "share of the real drawing's brightness",
          "source": "dimmest copy a child still counts as a drawing, in room light: assumed, not measured"},
    "eye_h": {"value": 95.0, "range": (85.0, 110.0), "unit": "mm above the paper",
              "source": "the booklet's eye position: one eye just above the tops of the mirrors (top edge 81.6 mm), so 0.5 to 3 cm above them: assumed, not measured"},
    "eye_r": {"value": 110.0, "range": (95.0, 130.0), "unit": "mm from the corner, along the V's middle line",
              "source": "the booklet's eye position: about 2 cm past the mirrors' far ends (90 mm), so 0.5 to 4 cm past them: assumed, not measured"},
    "eye_side": {"value": 0.0, "range": (-15.0, 15.0), "unit": "mm off the V's middle line",
                 "source": "how far the open eye sits to one side of the middle line (the other eye closed): assumed, not measured"},
    "R_wrinkled": {"value": 0.25, "range": (0.15, 0.35), "unit": "share of light",
                   "source": "mirror-like reflection of foil wrapped without rubbing it flat (wrinkles scatter the light): assumed, not measured"},
}

NOISE = {
    "count": {"sd": 0.4, "unit": "drawings", "what": "missing the dimmest drawing or counting the real one twice, after counting round once from the real arrow and checking with a second look: assumed, not measured"},
}


# ---------------------------------------------------------------- sight line
GEOM_KEYS = ("mirror_l", "mirror_h", "slot_floor", "stand_h", "stand_e", "stand_rq", "arrow_r", "arrow_len")
GEOM = {k: INPUTS[k]["value"] for k in GEOM_KEYS}


def _refl(p, th):
    c, s = math.cos(2 * th), math.sin(2 * th)
    return (c * p[0] + s * p[1], s * p[0] - c * p[1])


def _in_stand(x, y, g):
    e, rq = g["stand_e"], g["stand_rq"]
    return x >= -e and y >= -e and (x + e) ** 2 + (y + e) ** 2 <= rq * rq


def _rim(th, g):
    """distance from the corner along the ray at angle th to the stand's round edge"""
    e, rq = g["stand_e"], g["stand_rq"]
    b = e * (math.cos(th) + math.sin(th))
    return -b + math.sqrt(b * b - (2 * e * e - rq * rq))


def _fold(x, y, a):
    """an unfolded point back in the real V (polar angle between 0 and a)"""
    r = math.hypot(x, y)
    psi = math.atan2(y, x)
    m = math.floor(psi / a)
    loc = psi - m * a
    if m % 2:
        loc = a - loc
    return r * math.cos(loc), r * math.sin(loc)


def _path_seen(E, P, j, a, g):
    """True if the eye E (x, y, z) sees the unfolded image P (x, y on the paper) of sector j, i.e. after |j| bounces."""
    top = g["slot_floor"] + g["mirror_h"]
    dx, dy = P[0] - E[0], P[1] - E[1]
    for k in (range(1, j + 1) if j > 0 else range(0, j, -1)):
        u = (math.cos(k * a), math.sin(k * a))
        den = dx * u[1] - dy * u[0]
        if abs(den) < 1e-12:
            return False
        t = (E[1] * u[0] - E[0] * u[1]) / den
        if not 0.0 < t < 1.0:
            return False
        r = (E[0] + t * dx) * u[0] + (E[1] + t * dy) * u[1]
        z = E[2] * (1.0 - t)
        if r <= 0.0 or r > g["mirror_l"] or z > top or z < g["slot_floor"]:
            return False                                  # past the mirror's end, over its top, or under it
        if r < _rim(0.0 if k % 2 == 0 else a, g) and z < g["stand_h"]:
            return False                                  # that part of the mirror is inside the stand
    n = 100
    for i in range(1, n):
        t = i / n
        z = E[2] * (1.0 - t)
        if z < g["stand_h"] and _in_stand(*_fold(E[0] + t * dx, E[1] + t * dy, a), g):
            return False                                  # the path runs into the stand
    return True


_SIGHT_CACHE = {}


def sight_mask(angle, eye_h, eye_r, eye_side=0.0, g=None, arrow_phi=None):
    """{k: seen} for every copy, k = number of bounces (0 = the real arrow; copies k and -k are separate, the one opposite
    the real arrow is k = n/2). The eye sits eye_r from the corner along the V's middle line, eye_side to one side of it,
    eye_h above the paper. The arrow's middle is arrow_r from the corner at polar angle arrow_phi (default: the middle
    line, i.e. re-centred for this slot); it lies across the V."""
    g = GEOM if g is None else g
    key = (round(angle, 3), round(eye_h), round(eye_r), round(eye_side), None if arrow_phi is None else round(arrow_phi, 4),
           tuple(round(g[k], 3) for k in GEOM_KEYS))
    if key in _SIGHT_CACHE:
        return _SIGHT_CACHE[key]
    a = math.radians(angle)
    n = int(round(360.0 / angle))
    h = a / 2
    E = (eye_r * math.cos(h) - eye_side * math.sin(h), eye_r * math.sin(h) + eye_side * math.cos(h), eye_h)
    ph = h if arrow_phi is None else arrow_phi
    c = (g["arrow_r"] * math.cos(ph), g["arrow_r"] * math.sin(ph))
    v = (-math.sin(ph), math.cos(ph))
    ns = 5
    pts = [(c[0] + v[0] * s, c[1] + v[1] * s) for s in (g["arrow_len"] * (i / (ns - 1) - 0.5) for i in range(ns))]
    hits = {}
    for i, p in enumerate(pts):
        im = {0: p}
        q = p
        for j in range(1, n // 2 + 1):
            q = _refl(q, j * a)
            im[j] = q
        q = p
        for j in range(-1, -(n // 2) - 1, -1):
            q = _refl(q, (j + 1) * a)
            im[j] = q
        for j, P in im.items():
            k = j if abs(j) < n // 2 else n // 2           # the opposite copy is reached either way round
            hits.setdefault(k, set())
            if _path_seen(E, P, j, a, g):
                hits[k].add(i)
    out = {k: len(s) * 2 > ns for k, s in sorted(hits.items())}
    _SIGHT_CACHE[key] = out
    return out


def sight_count(angle, eye_h, eye_r, eye_side=0.0, g=None, arrow_phi=None):
    """arrows seen from that eye, the real one too, with perfect mirrors (no dimming)"""
    return sum(sight_mask(angle, eye_h, eye_r, eye_side, g, arrow_phi).values())


def _geom(p):
    return {k: p[k] for k in GEOM_KEYS} if all(k in p for k in GEOM_KEYS) else GEOM


def n_slices(angle):
    return 360.0 / angle


def depth(R, T):
    """deepest number of reflections whose copy is still bright enough to count"""
    if R <= 0.0 or R >= 1.0:
        return 99
    return int(math.floor(math.log(T) / math.log(R) + 1e-9))


def count(angle, R, T, p=None):
    """drawings counted: bright enough (at most d bounces) and, if p is given, seen from the eye in p (sight line)."""
    n = int(round(n_slices(angle)))
    d = depth(R, T)
    half = n // 2
    if p is None:
        return 1 + 2 * min(d, half - 1) + (1 if d >= half else 0)
    m = sight_mask(angle, p["eye_h"], p["eye_r"], p.get("eye_side", 0.0), _geom(p))
    return sum(1 for k, seen in m.items() if seen and abs(k) <= d)


RESULTS = {
    "c90": ("90, foil rubbed flat, eye as the booklet says: drawings counted", lambda p: count(p["angle_wide"], p["R_flat"], p["T"], p), "drawings"),
    "c60": ("60, foil rubbed flat, eye as the booklet says: drawings counted", lambda p: count(p["angle_mid"], p["R_flat"], p["T"], p), "drawings"),
    "c45": ("45, foil rubbed flat, eye as the booklet says: drawings counted", lambda p: count(p["angle_narrow"], p["R_flat"], p["T"], p), "drawings"),
    "s45": ("45, perfect mirrors: arrows the eye can see (sight line only)", lambda p: sight_count(p["angle_narrow"], p["eye_h"], p["eye_r"], p["eye_side"], _geom(p)), "drawings"),
    "n45": ("45: slices in the full circle (360 / angle)", lambda p: n_slices(p["angle_narrow"]), "drawings"),
    "w90": ("90, wrinkled foil (planned failure): drawings counted", lambda p: count(p["angle_wide"], p["R_wrinkled"], p["T"], p), "drawings"),
    "w45": ("45, wrinkled foil (planned failure): drawings counted", lambda p: count(p["angle_narrow"], p["R_wrinkled"], p["T"], p), "drawings"),
}


def homes(p0, rkey, a_lo, a_hi, n, seed, sd):
    """simulated homes: R and T drawn uniformly over their ranges; one count at each angle with the child's noise,
    rounded to a whole drawing. Returns the share of homes whose difference is clear / marginal / not visible
    (true difference against the noise of one comparison), and the share that saw more at the narrower angle."""
    rng = random.Random(seed)
    lo_r, hi_r = ASSUMPTIONS[rkey]["range"]
    lo_t, hi_t = ASSUMPTIONS["T"]["range"]
    tally = {"clear": 0, "marginal": 0, "not visible": 0}
    more = 0
    noise = math.sqrt(2) * sd
    for _ in range(n):
        R = rng.uniform(lo_r, hi_r); T = rng.uniform(lo_t, hi_t)
        pe = dict(p0, **{k: rng.uniform(*ASSUMPTIONS[k]["range"]) for k in ("eye_h", "eye_r", "eye_side")})
        a, b = count(a_lo, R, T, pe), count(a_hi, R, T, pe)
        r = abs(b - a) / noise
        tally["clear" if r >= 3 else "marginal" if r >= 1.5 else "not visible"] += 1
        seen_a = round(a + rng.gauss(0, sd)); seen_b = round(b + rng.gauss(0, sd))
        more += seen_b > seen_a
    return {k: 100.0 * v / n for k, v in tally.items()}, 100.0 * more / n


def extra(ex, p0, seed):
    f = ex.fmt
    sd = NOISE["count"]["sd"]
    noise = math.sqrt(2) * sd
    L = ["## What a child's count can tell apart", "",
         "Noise of one comparison = the count noise of two counts (sd × √2). Corners: every combination of the ends of the "
         "two ranges that matter (R and T).", "",
         "| comparison | nominal effect | ratio | verdict | worst corner (R, T) | effect there | verdict there |",
         "|---|---|---|---|---|---|---|"]

    def row(name, a, b, rkey):
        eff = count(b, p0[rkey], p0["T"], p0) - count(a, p0[rkey], p0["T"], p0)
        r, v = ex.observable(eff, noise)
        worst = None
        for R in ASSUMPTIONS[rkey]["range"]:
            for T in ASSUMPTIONS["T"]["range"]:
                e = count(b, R, T, p0) - count(a, R, T, p0)
                if worst is None or abs(e) < abs(worst[0]):
                    worst = (e, R, T)
        rw, vw = ex.observable(worst[0], noise)
        L.append(f"| {name} | {eff:+d} drawings | {r:.1f} | {v} | {f(worst[1])}, {f(worst[2])} | {worst[0]:+d} | {vw} |")

    row("6–8 and 9–12: 45 against 90, foil rubbed flat", 90.0, 45.0, "R_flat")
    row("9–12: 60 against 90, foil rubbed flat", 90.0, 60.0, "R_flat")
    row("45 against 60, foil rubbed flat", 60.0, 45.0, "R_flat")
    row("planned failure: 45 against 90, wrinkled foil", 90.0, 45.0, "R_wrinkled")

    # the planned failure as the child meets it: the same 45 setting, wrinkled foil first, then rubbed flat
    eff = count(45.0, p0["R_flat"], p0["T"], p0) - count(45.0, p0["R_wrinkled"], p0["T"], p0)
    r, v = ex.observable(eff, noise)
    worst = min(count(45.0, Rf, T, p0) - count(45.0, Rw, T, p0) for Rf in ASSUMPTIONS["R_flat"]["range"]
                for Rw in ASSUMPTIONS["R_wrinkled"]["range"] for T in ASSUMPTIONS["T"]["range"])
    rw, vw = ex.observable(worst, noise)
    L.append(f"| planned failure as met: 45, wrinkled foil, then the same foil rubbed flat | {eff:+d} drawings | {r:.1f} | {v} | all ends of R_flat, R_wrinkled, T | {worst:+d} | {vw} |")
    L += ["", "## Simulated homes (R and T drawn over their ranges, 4000 homes)", "",
          "| case | clear | marginal | not visible | saw more drawings at the narrower angle |", "|---|---|---|---|---|"]
    for name, a, b, rk in (("45 against 90, foil rubbed flat", 90.0, 45.0, "R_flat"),
                           ("60 against 90, foil rubbed flat", 90.0, 60.0, "R_flat"),
                           ("planned failure: 45 against 90, wrinkled foil", 90.0, 45.0, "R_wrinkled")):
        t, m = homes(p0, rk, a, b, 4000, seed, sd)
        L.append(f"| {name} | {t['clear']:.1f} % | {t['marginal']:.1f} % | {t['not visible']:.1f} % | {m:.1f} % |")
    rng2 = random.Random(seed + 3); tally = {"clear": 0, "marginal": 0, "not visible": 0}; N2 = 4000
    for _ in range(N2):
        Rf = rng2.uniform(*ASSUMPTIONS["R_flat"]["range"]); Rw = rng2.uniform(*ASSUMPTIONS["R_wrinkled"]["range"])
        T = rng2.uniform(*ASSUMPTIONS["T"]["range"])
        e = abs(count(45.0, Rf, T, p0) - count(45.0, Rw, T, p0)) / noise
        tally["clear" if e >= 3 else "marginal" if e >= 1.5 else "not visible"] += 1
    L.append(f"| planned failure as met: 45, wrinkled foil, then rubbed flat | {100.0 * tally['clear'] / N2:.1f} % | "
             f"{100.0 * tally['marginal'] / N2:.1f} % | {100.0 * tally['not visible'] / N2:.1f} % | (fewer drawings with wrinkled foil) |")

    # the full rule (9–12 predicts 8 at 45): share of homes whose foil shows every slice at each angle
    rng = random.Random(seed + 7)
    full = {90.0: 0, 60.0: 0, 45.0: 0}
    N = 4000
    for _ in range(N):
        R = rng.uniform(*ASSUMPTIONS["R_flat"]["range"]); T = rng.uniform(*ASSUMPTIONS["T"]["range"])
        pe = dict(p0, **{k: rng.uniform(*ASSUMPTIONS[k]["range"]) for k in ("eye_h", "eye_r", "eye_side")})
        for a in full:
            full[a] += count(a, R, T, pe) == int(round(n_slices(a)))
    L += ["", "**Every slice countable (the count equals 360 ÷ angle), foil rubbed flat:** "
          + ", ".join(f"{a:.0f}: {100.0 * v / N:.1f} % of homes" for a, v in full.items()) + ".",
          "", "Reading. With flat foil the narrower angle shows more drawings in almost every simulated home, so the 6–8 "
          "comparison (45 against 90) and the 9–12 rule are carried by the shallow copies (at most 4 reflections at 45). "
          "Where the foil is dull, the farthest copy at 45 is the first to drop out; the booklet's help row and the What to "
          "expect box say so, and the rule (360 ÷ angle) is checked on the slices, which the child can also see as the "
          "pie pieces between the mirror lines. Wrinkled foil (the planned failure) blurs and dims every copy after the "
          "first, so 45 and 90 look almost the same: the failure holds over the whole assumed range. Effect size modelled, "
          "not bench-tested; R and T are assumed, not measured."]
    L += [""] + sight_lines(p0)
    return L


EYE_TRIES = (("booklet: one eye just above the mirror tops, 2 cm past their ends", 95.0, 110.0),
             ("about level with the mirror tops, 1 cm past the ends", 85.0, 100.0),
             ("3 cm above the tops, 4 cm past the ends", 110.0, 130.0),
             ("a ruler-length (30 cm) above the paper, 2 cm past the ends", 300.0, 110.0),
             ("15 cm above the paper, 2 cm past the ends", 150.0, 110.0),
             ("5 cm above the paper (below the mirror tops), 2 cm past the ends", 50.0, 110.0),
             ("just above the tops, 10 cm past the ends", 95.0, 190.0))


def sight_lines(p0):
    """markdown: arrows seen per slot from several eye positions (perfect mirrors, sight line only)."""
    g = _geom(p0)
    L = ["## Sight line: arrows the eye can see (perfect mirrors)", "",
         f"Mirror {g['mirror_l']:.0f} × {g['mirror_h']:.0f} mm, top edge {g['mirror_h'] + g['slot_floor']:.1f} mm above the paper; "
         f"arrow {g['arrow_len']:.0f} mm across the V, its middle {g['arrow_r']:.0f} mm from the corner on the V's middle line "
         "(re-centred for every slot). Eye on the middle line unless stated. A copy counts when more than half the arrow is seen.", "",
         "| eye position | height (mm) | from the corner (mm) | 90 | 60 | 45 |", "|---|---|---|---|---|---|"]
    for name, eh, er in EYE_TRIES:
        c = [sight_count(a, eh, er, 0.0, g) for a in (90.0, 60.0, 45.0)]
        L.append(f"| {name} | {eh:.0f} | {er:.0f} | {c[0]} | {c[1]} | {c[2]} |")
    phi = math.radians(22.5)
    c = [sight_count(a, p0["eye_h"], p0["eye_r"], 0.0, g, arrow_phi=phi) for a in (90.0, 60.0, 45.0)]
    L.append(f"| booklet eye, arrow NOT re-centred (left where it was for 45, 22.5° from mirror A) | {p0['eye_h']:.0f} | {p0['eye_r']:.0f} | {c[0]} | {c[1]} | {c[2]} |")
    ok = tot = 0
    for eh in range(85, 111, 5):
        for er in range(95, 131, 5):
            for side in (-15.0, 0.0, 15.0):
                tot += 1
                ok += [sight_count(a, eh, er, side, g) for a in (90.0, 60.0, 45.0)] == [4, 6, 8]
    L += ["", f"**Over the booklet's eye window** (height 85–110 mm, 95–130 mm from the corner, up to 15 mm off the middle "
          f"line; {tot} positions): 4 / 6 / 8 seen in {ok} ({100.0 * ok / tot:.0f} %). Below about 8 cm the stand hides the copy "
          "in the corner (the path back to the arrow runs into the stand); higher than about 12 cm or further back than about "
          "4 cm past the ends the first copies' lines pass over the mirror tops or past the mirrors' ends. Geometry, not a bench test."]
    return L
