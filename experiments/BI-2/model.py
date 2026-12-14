"""BI-2 expected-result model (stage 1, build run 7): Window on a Seed.
One variable: how the bean is placed in the sealed pouch (the usual way: scar side down; upside down; on its side).
Responses:
  1. root length (9-12): from the edge of the bean's coat to the tip of the root, read on the frame's grid in mm, mm,
     day by day. L(t) = 0 before the root appears on day t0; then it grows r mm a day.
  2. which way the root grows: the angle of the root tip from straight down. A root tip turns towards down at a
     rate w degrees per hour once it is growing (gravitropism), whatever way it started.
  3. the turned window (9-12): turned 90 degrees when the root is about 20 mm long; the tip is then pointing sideways
     and bends down again within about a day.
  4. the planned failure (character only): beans lying in a puddle (flooded pouch) lack air and rarely sprout.
Textbook ranges for bean/chickpea germination at room temperature (18-24 C); every value is assumed, not measured,
unless a source is named. Effect sizes modelled, not bench-tested.
"""
import math
import random

META = {"exp": "BI-2", "title": "Window on a Seed",
        "response": "root length from the edge of the bean's coat to the root tip on the frame's grid in mm; root tip angle from straight down",
        "unit": "mm",
        "booklet_says": "model estimate, not bench-tested: the root shows on about day 2 to 4; then it grows about 5 to 15 mm a day; "
                        "every root, whichever way the bean lies, turns to grow down within about a day; turned window: the tip bends down again within about a day"}

INPUTS = {
    "grid": {"value": 90.0, "unit": "mm", "note": "window height with the grid in mm, a line every 2 mm (stage 2A CAD)"},
    "bean_top": {"value": 25.0, "unit": "mm", "note": "planned height of the bean's middle below the window's top edge (set-up drawing)"},
    "beans": {"value": 4.0, "unit": "beans", "note": "beans set up in one pouch"},
    "turn_len": {"value": 20.0, "unit": "mm", "note": "least root length when the 9-12 band turns the window; turned on day 5 or later, after the day-5 reading"},
}
ASSUMPTIONS = {
    "t0": {"value": 3.0, "range": (2.0, 4.0), "unit": "day", "source": "day the root shows after soaking, beans at 18-24 C: textbook range, assumed, not measured"},
    "r": {"value": 9.0, "range": (5.0, 15.0), "unit": "mm/day", "source": "young bean root growth at room temperature: textbook range, assumed, not measured"},
    "w": {"value": 8.0, "range": (4.0, 15.0), "unit": "deg/h", "source": "root tip turning rate after being laid sideways (gravitropic bending, typical 2-8 h to show, 12-24 h to finish): assumed, not measured"},
    "p_germ": {"value": 0.85, "range": (0.6, 0.95), "unit": "share", "source": "share of kitchen dried beans that sprout on damp paper: assumed, not measured"},
    "p_flood": {"value": 0.15, "range": (0.0, 0.35), "unit": "share", "source": "share that sprout lying in standing water (no air): assumed, not measured"},
    "shoot": {"value": 6.5, "range": (5.0, 9.0), "unit": "day", "source": "day the shoot shows: textbook range, assumed, not measured"},
}
NOISE = {"len": {"sd": 2.0, "unit": "mm", "what": "a child reading a root length on the printed grid (a line every 2 mm): assumed, not measured"},
         "ang": {"sd": 20.0, "unit": "deg", "what": "a child judging which way a root points by eye: assumed, not measured"}}


def length(p, day):
    return max(0.0, (day - p["t0"]) * p["r"])


def angle_after(p, start_deg, hours):
    """angle of the tip from straight down after growing `hours` from a start angle (0 = down, 180 = up)."""
    return max(0.0, start_deg - p["w"] * hours)


RESULTS = {
    "L3": ("root length on day 3", lambda p: length(p, 3.0), "mm"),
    "L5": ("root length on day 5", lambda p: length(p, 5.0), "mm"),
    "L7": ("root length on day 7", lambda p: length(p, 7.0), "mm"),
    "rate": ("root growth a day once it shows", lambda p: p["r"], "mm/day"),
    "up24": ("upside-down bean: tip angle from down 24 h after the root shows", lambda p: angle_after(p, 180.0, 24.0), "deg"),
    "side24": ("sideways bean or turned window: tip angle from down after 24 h", lambda p: angle_after(p, 90.0, 24.0), "deg"),
    "room": ("room left below the bean for the root (window height minus bean height)", lambda p: p["grid"] - p["bean_top"], "mm"),
    "sprout4": ("beans of 4 expected to sprout, damp paper", lambda p: 4 * p["p_germ"], "beans"),
    "flood4": ("beans of 4 expected to sprout, flooded", lambda p: 4 * p["p_flood"], "beans"),
}


def extra(ex, p0, seed):
    rng = random.Random(seed)
    sd = NOISE["len"]["sd"]
    L = ["## Root growth from one day to the next (one reading a day)", "",
         "| reading | effect | SE | ratio | verdict |", "|---|---|---|---|---|"]
    eff = p0["r"]
    r, v = ex.observable(eff, sd * math.sqrt(2))
    r2, v2 = ex.observable(2 * eff, sd * math.sqrt(2))
    L.append(f"| day 6 against day 4 (two days) | {ex.fmt(2*eff)} mm | {ex.fmt(sd*math.sqrt(2))} mm | {r2:.1f} | {v2} |")
    L.append(f"| day 5 against day 4 | {ex.fmt(eff)} mm | {ex.fmt(sd*math.sqrt(2))} mm | {r:.1f} | {v} |")
    L += ["", "## Root direction: upside-down bean, 24 h after the root shows", ""]
    a = angle_after(p0, 180.0, 24.0)
    r, v = ex.observable(180.0 - a, NOISE["ang"]["sd"])
    L.append(f"- tip angle from down {a:.0f} deg (started 180 deg, pointing up): turned {180-a:.0f} deg; {v}.")
    L += ["", "## Worst case (slow root, slow turning, late start, all at once)", ""]
    bad = dict(p0, t0=4.0, r=5.0, w=4.0)
    L.append(f"- day 7 root {length(bad, 7.0):.0f} mm; upside-down tip after 24 h at {angle_after(bad, 180.0, 24.0):.0f} deg from down "
             f"(down-turn {180-angle_after(bad, 180.0, 24.0):.0f} deg), after 48 h {angle_after(bad, 180.0, 48.0):.0f} deg. "
             "Reported, not a stop: the turn is still seen by day 7.")
    L += ["", "## Simulated homes (every assumption drawn over its range, 1000 homes)", ""]
    n = {"not visible": 0, "marginal": 0, "clear": 0}
    nturn = 0
    over = 0
    nos = 0
    shoot7 = 0
    for _ in range(1000):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        n[ex.observable(2 * p["r"], sd * math.sqrt(2))[1]] += 1
        # turned down well before day 7 (tip within 45 deg of down by 48 h after showing, and day 7 is at least 2 days later)
        if angle_after(p, 180.0, 48.0) <= 45.0 and p["t0"] + 2.0 <= 7.0:
            nturn += 1
        if length(p, 7.0) > p0["grid"] - p0["bean_top"] - 10:
            over += 1
        sprout = sum(rng.random() < p["p_germ"] for _ in range(4))
        if sprout == 0:
            nos += 1
        if p["shoot"] <= 7.0:
            shoot7 += 1
    L.append(f"- root growth over two days (day N+2 against day N, as the Logbook table shows it): not visible {n['not visible']/10:.1f} %, marginal {n['marginal']/10:.1f} %, clear {n['clear']/10:.1f} %.")
    L.append(f"- upside-down root points within 45 deg of down by day 7: {nturn/10:.1f} % of homes.")
    L.append(f"- day 7 root reaches the bottom 10 mm of the window: {over/10:.1f} % of homes (it then curls along the bottom edge: "
             "measure up to the day it touches; stage 2A: bean line 25 mm below the top edge).")
    L.append(f"- no bean of 4 sprouts: {nos/10:.1f} % of homes (help row: the other beans are the back-up; set up again).")
    L.append(f"- shoot shows by day 7: {shoot7/10:.1f} % of homes (so the booklet says 'later, a shoot' and never needs it by day 7).")
    L += ["", "## Planned failure (character only): Teo's flooded pouch, 4 beans in standing water", ""]
    fl = []
    dm = []
    for _ in range(1000):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        fl.append(sum(rng.random() < p["p_flood"] for _ in range(4)))
        dm.append(sum(rng.random() < p["p_germ"] for _ in range(4)))
    fewer = sum(1 for a, b in zip(fl, dm) if a < b) / 10
    L.append(f"- flooded: mean {sum(fl)/1000:.1f} of 4 sprout; damp: mean {sum(dm)/1000:.1f} of 4; flooded fewer in {fewer:.1f} % of pairs. "
             "The story pattern (Teo's flooded pouch sprouts fewer than the damp one) holds in most of the range; the reader never "
             "reproduces it (mould rule), so it is shown only by the characters and nothing the reader does depends on it.")
    return L
