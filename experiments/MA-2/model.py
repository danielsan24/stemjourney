"""MA-2 expected-result model: points and laps of the pattern drawn by a toothed wheel rolling inside the 72-tooth
ring (stage 1, s1-MA-2, 2026-11-27). Read by tools/expect.py; changes nothing in the CAD or the booklet.
Tooth counts and module from the MC-1 gear standard (experiments/MC-1/cad/mc_1.py: module 2); gear 30 and gear 45
crank-hole radii 20 and 30 mm from the same file; the new wheels' hole radii are the stage-1 plan (spec §8), which
stage 2A may move (the point counts do not depend on them).

Physics. Teeth that do not slip roll past each other one for one. The wheel's centre goes round at radius
R - r (pitch radii); the marker at distance d from the wheel's centre draws a hypotrochoid. The marker is farthest
from the ring's centre each time all z_w wheel teeth have rolled along the ring, so one point per z_w ring teeth.
The pattern closes when a whole number of wheel teeth and ring teeth have passed together: after lcm(72, z_w) ring
teeth, i.e. points = 72 / gcd(72, z_w) and laps = z_w / gcd(72, z_w). The model checks that count on the drawn
curve itself (local maxima of the marker's distance from the ring centre over the closed curve).
"""
import math

META = {
    "exp": "MA-2", "title": "Spinning Patterns",
    "response": "points of the finished pattern, counted with a tick by each one, and laps of the wheel until its arrow is back at the start triangle",
    "unit": "points",
    "booklet_says": "wheel 24: 3 points in 1 lap; wheel 18: 4 points in 1 lap; gear 30: 12 points in 5 laps; gear 45: 8 points in 5 laps; "
                    "the inner hole makes smaller, rounder points, the same number (spec §6, §13; Grown-up check only before page 9).",
}

INPUTS = {
    "ring_teeth": {"value": 72, "unit": "teeth", "note": "ring (internal gear)"},
    "module": {"value": 2.0, "unit": "mm", "note": "MC-1 standard: pitch diameter = module × teeth"},
    "w24": {"value": 24, "unit": "teeth", "note": "wheel 24"},
    "w18": {"value": 18, "unit": "teeth", "note": "wheel 18"},
    "g30": {"value": 30, "unit": "teeth", "note": "gear 30 (MC-1, reused)"},
    "g45": {"value": 45, "unit": "teeth", "note": "gear 45 (MC-1, reused)"},
    "d_w24_outer": {"value": 14.0, "unit": "mm", "note": "wheel 24 outer hole radius (stage-1 plan)"},
    "d_w24_inner": {"value": 7.0, "unit": "mm", "note": "wheel 24 inner hole radius (stage-1 plan)"},
    "d_w18_outer": {"value": 10.0, "unit": "mm", "note": "wheel 18 outer hole radius (stage-1 plan)"},
    "d_w18_inner": {"value": 4.5, "unit": "mm", "note": "wheel 18 inner hole radius (stage-1 plan)"},
    "d_g30": {"value": 20.0, "unit": "mm", "note": "gear 30 crank hole radius (MC-1)"},
    "d_g45": {"value": 30.0, "unit": "mm", "note": "gear 45 crank hole radius (MC-1)"},
}

ASSUMPTIONS = {
    "count_sd_base": {"value": 0.10, "range": (0.05, 0.20), "unit": "points",
                      "source": "miscount of a finished, ticked drawing that can be re-checked: assumed, not measured"},
    "count_sd_per_point": {"value": 0.03, "range": (0.02, 0.06), "unit": "points per point",
                           "source": "more points, more chance of a double tick or a missed one: assumed, not measured"},
    "line_wobble_mm": {"value": 1.0, "range": (0.5, 2.0), "unit": "mm",
                       "source": "marker line width plus the play of the marker in the hole: assumed, not measured"},
}

NOISE = {
    "point count": {"sd": 0.10 + 0.03 * 4, "unit": "points",
                    "what": "sd = count_sd_base + count_sd_per_point × points (0.19 for 3 points, 0.46 for 12): assumed, not measured"},
    "seeing 'smaller'": {"sd": 3.0, "unit": "mm", "what": "eye comparison of two point depths on paper, side by side: assumed, not measured"},
}


def points_formula(p, zw):
    return p["ring_teeth"] / math.gcd(int(p["ring_teeth"]), int(zw))


def laps_formula(p, zw):
    return zw / math.gcd(int(p["ring_teeth"]), int(zw))


def curve_points(p, zw, d, steps_per_lap=3600):
    """Count the points on the drawn curve: local maxima of the marker's distance from the ring centre over the closed
    curve (the closing length comes from the arrow returning to the triangle, laps_formula)."""
    R, r = p["module"] * p["ring_teeth"] / 2, p["module"] * zw / 2
    laps = laps_formula(p, zw)
    n = int(steps_per_lap * laps)
    rad = []
    for i in range(n):
        t = 2 * math.pi * laps * i / n
        x = (R - r) * math.cos(t) + d * math.cos((R - r) / r * t)
        y = (R - r) * math.sin(t) - d * math.sin((R - r) / r * t)
        rad.append(math.hypot(x, y))
    return sum(1 for i in range(n) if rad[i] > rad[i - 1] and rad[i] >= rad[(i + 1) % n])


def depth(p, zw, d):
    """how far each point stands out: farthest minus nearest distance of the marker from the ring centre (mm)"""
    R, r = p["module"] * p["ring_teeth"] / 2, p["module"] * zw / 2
    return (R - r + d) - abs(R - r - d)


def spacing(p, zw, d):
    """distance between neighbouring points along the outside of the pattern (mm)"""
    R, r = p["module"] * p["ring_teeth"] / 2, p["module"] * zw / 2
    return 2 * math.pi * (R - r + d) / points_formula(p, zw)


def span(p, zw, d):
    """widest size of the pattern on the paper (mm)"""
    R, r = p["module"] * p["ring_teeth"] / 2, p["module"] * zw / 2
    return 2 * (R - r + d)


def count_sd(p, pts):
    return p["count_sd_base"] + p["count_sd_per_point"] * pts


RESULTS = {
    "points_w24": ("wheel 24 (outer hole): points", lambda p: points_formula(p, p["w24"]), "points"),
    "laps_w24": ("wheel 24: laps until the arrow is back", lambda p: laps_formula(p, p["w24"]), "laps"),
    "points_w18": ("wheel 18 (outer hole): points", lambda p: points_formula(p, p["w18"]), "points"),
    "laps_w18": ("wheel 18: laps", lambda p: laps_formula(p, p["w18"]), "laps"),
    "points_g30": ("gear 30: points", lambda p: points_formula(p, p["g30"]), "points"),
    "laps_g30": ("gear 30: laps", lambda p: laps_formula(p, p["g30"]), "laps"),
    "points_g45": ("gear 45: points", lambda p: points_formula(p, p["g45"]), "points"),
    "laps_g45": ("gear 45: laps", lambda p: laps_formula(p, p["g45"]), "laps"),
    "depth_w24_outer": ("wheel 24 outer hole: how far each point stands out", lambda p: depth(p, p["w24"], p["d_w24_outer"]), "mm"),
    "depth_w24_inner": ("wheel 24 inner hole: how far each point stands out", lambda p: depth(p, p["w24"], p["d_w24_inner"]), "mm"),
    "depth_w18_outer": ("wheel 18 outer hole: how far each point stands out", lambda p: depth(p, p["w18"], p["d_w18_outer"]), "mm"),
    "depth_w18_inner": ("wheel 18 inner hole: how far each point stands out", lambda p: depth(p, p["w18"], p["d_w18_inner"]), "mm"),
    "spacing_g30": ("gear 30: distance between neighbouring points", lambda p: spacing(p, p["g30"], p["d_g30"]), "mm"),
    "span_max": ("widest pattern (wheel 18 outer hole)", lambda p: span(p, p["w18"], p["d_w18_outer"]), "mm"),
}


def extra(ex, p0, seed):
    L = ["## The count checked on the drawn curve", "",
         "| wheel | hole radius | points (formula) | points on the drawn curve | laps |", "|---|---|---|---|---|"]
    rows = [("wheel 24", "w24", "d_w24_outer"), ("wheel 24", "w24", "d_w24_inner"), ("wheel 18", "w18", "d_w18_outer"),
            ("wheel 18", "w18", "d_w18_inner"), ("gear 30", "g30", "d_g30"), ("gear 45", "g45", "d_g45")]
    for name, zk, dk in rows:
        z, d = p0[zk], p0[dk]
        L.append(f"| {name} | {ex.fmt(d)} mm | {ex.fmt(points_formula(p0, z))} | {curve_points(p0, z, d)} | {ex.fmt(laps_formula(p0, z))} |")
    L += ["", "## What a child's count can tell apart", "",
          "| comparison | effect | noise of one comparison | ratio | verdict |", "|---|---|---|---|---|"]
    def cmp(name, a, b, unit="points"):
        n = math.sqrt(count_sd(p0, a) ** 2 + count_sd(p0, b) ** 2)
        r, v = ex.observable(a - b, n)
        L.append(f"| {name} | {ex.fmt(a - b)} {unit} | {ex.fmt(n)} {unit} | {r:.1f} | {v} |")
    P = lambda k: points_formula(p0, p0[k])
    cmp("wheel 18 vs wheel 24 (the main result)", P("w18"), P("w24"))
    cmp("gear 30 vs Mira's guess of 2 (9–12 surprise)", P("g30"), 2)
    cmp("gear 30 vs gear 45 (9–12 rule check)", P("g30"), P("g45"))
    cmp("inner vs outer hole, wheel 18 (does the hole change the count?)", P("w18"), P("w18"))
    for name, zk, dk in (("wheel 24 inner hole", "w24", "d_w24_inner"), ("wheel 18 inner hole", "w18", "d_w18_inner"),
                         ("gear 30", "g30", "d_g30")):
        eff = depth(p0, p0[zk], p0[dk])
        r, v = ex.observable(eff, p0["line_wobble_mm"])
        L.append(f"| a point stands out from the line's wobble: {name} | {ex.fmt(eff)} mm | {ex.fmt(p0['line_wobble_mm'])} mm | {r:.1f} | {v} |")
    for name, zk, a, b in (("wheel 24", "w24", "d_w24_outer", "d_w24_inner"), ("wheel 18", "w18", "d_w18_outer", "d_w18_inner")):
        eff = depth(p0, p0[zk], p0[a]) - depth(p0, p0[zk], p0[b])
        sd = NOISE["seeing 'smaller'"]["sd"]
        r, v = ex.observable(eff, sd)
        L.append(f"| outer vs inner hole, {name}: points look smaller (Try this too) | {ex.fmt(eff)} mm | {ex.fmt(sd)} mm | {r:.1f} | {v} |")
    L += ["", "The hole's effect on the count is exactly 0: 'not visible' is the right answer there (Pia's what-if, the Try this too). "
          "The main result (4 against 3 points) rates 'clear' only because a finished drawing can be ticked and re-counted; "
          "the counting noise is assumed, not measured. A tooth that slips breaks the pattern (it does not close), which a child sees "
          "at once; that is the designed failure, not a counting error. Effect sizes modelled, not bench-tested."]
    return L
