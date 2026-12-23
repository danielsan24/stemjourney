"""MC+2 expected-result model: how far a toothed bar slides for a turn of a module-2 gear (stage 1).
Read by tools/expect.py. Tooth counts, module, clearances: experiments/MC-1/cad/mc_1.py. Bar and stops: spec.md section 8.

Physics. The pitch circle rolls on the bar's pitch line without slip: slide = turns x teeth x pi x module, until the
slot's end meets a guide pin. Zero of every length: the bar resting on its 0 stop, with the pointer at its mark 0.
Lost motion: the mesh backlash plus the play of the slot on the guide pins, taken up once at the start.
"""
import math

META = {
    "exp": "MC+2", "title": "Turn It, Slide It",
    "response": "how far the bar has slid from its 0 stop, read on the bar at the board's pointer",
    "unit": "mm",
    "booklet_says": "small gear in hole 15, one turn: about 94 mm, a little past mark 3; small gear in hole 30: the bar stays still; "
                    "big gear in hole 30, half a turn: about 94 mm; big gear, a whole turn: stops at 120 mm (Grown-up check only).",
}

INPUTS = {
    "module": {"value": 2.0, "unit": "mm", "note": "MODULE in mc_1.py"},
    "t_small": {"value": 15, "unit": "teeth", "note": "small gear (MC-1 gear15)"},
    "t_big": {"value": 30, "unit": "teeth", "note": "big gear (MC-1 gear30)"},
    "travel": {"value": 120.0, "unit": "mm", "note": "end stops: slot 153 mm - guide pins 25 mm apart - pin 8 mm"},
    "gap_wrong": {"value": 11.8, "unit": "mm", "note": "tooth tips of the small gear in hole 30 to tooth tips of the bar: 30 - 16.6 - 1.6"},
}

ASSUMPTIONS = {
    "lost_mm": {"value": 0.4, "range": (0.1, 0.9), "unit": "mm",
                "source": "backlash 0.25 + 2 tan 20° x half the 0.45 slot clearance; range for ±0.15 mm machine variation: assumed, not measured"},
    "scale": {"value": 1.0, "range": (0.995, 1.005), "unit": "x",
              "source": "printed length of the marks and teeth against the design: assumed, not measured"},
}

NOISE = {
    "stopping the turn": {"sd": 5.0, "unit": "degrees", "what": "handle or arrow not quite on its triangle: assumed, not measured"},
    "reading": {"sd": 1.5, "unit": "mm", "what": "a pointer read against marks every 5 mm: assumed, not measured"},
}


def slide(p, teeth, turns):
    return min(p["travel"], max(0.0, turns * math.pi * p["module"] * teeth * p["scale"] - p["lost_mm"]))


def noise_mm(teeth, module=2.0):
    """1 sd of one reading: the stopping angle turned into mm, plus the reading"""
    a = NOISE["stopping the turn"]["sd"] / 360 * math.pi * module * teeth
    return math.hypot(a, NOISE["reading"]["sd"])


RESULTS = {
    "slide_small_1": ("small gear, hole 15, 1 turn", lambda p: slide(p, p["t_small"], 1.0), "mm"),
    "slide_big_half": ("big gear, hole 30, ½ turn", lambda p: slide(p, p["t_big"], 0.5), "mm"),
    "slide_big_1": ("big gear, hole 30, 1 turn asked (end stop)", lambda p: slide(p, p["t_big"], 1.0), "mm"),
    "turns_big_stop": ("big gear: turns done when the bar reaches its end", lambda p: (p["travel"] + p["lost_mm"]) / (math.pi * p["module"] * p["t_big"] * p["scale"]), "turns"),
    "slide_wrong_hole": ("small gear in hole 30, 1 turn (no contact)", lambda p: 0.0 if p["gap_wrong"] > 0 else slide(p, p["t_small"], 1.0), "mm"),
}


def extra(ex, p0, seed):
    import random
    ns, nb, rd = noise_mm(p0["t_small"]), noise_mm(p0["t_big"]), NOISE["reading"]["sd"]
    s = slide(p0, p0["t_small"], 1.0)
    L = ["## What a child's reading can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    rows = [("6–8: one turn against Teo's guess (15 mm, 'a little')", s - 15, ns),
            ("6–8: one turn against one snail-length (30 mm)", s - 30, ns),
            ("one turn against Mira's guess (60 mm)", s - 60, ns),
            ("planned surprise: right hole against wrong hole (0 mm)", s, math.hypot(ns, rd)),
            ("one turn against 4 snail-lengths, the end (120 mm)", 120 - s, ns),
            ("'a little past' mark 3 (90 mm)", s - 90, ns),
            ("big gear: end stop (120 mm) against a guess of a full 188 mm", math.pi * 2 * 30 - 120, rd),
            ("small gear 1 turn against big gear ½ turn", s - slide(p0, p0["t_big"], 0.5), math.hypot(ns, nb))]
    for n, e, sd in rows:
        r, v = ex.observable(e, sd)
        L.append(f"| {n} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 2)} mm | {r:.1f} | {v} |")
    rng, n = random.Random(seed), 5000
    lost, sc = ASSUMPTIONS["lost_mm"]["range"], ASSUMPTIONS["scale"]["range"]
    v = [slide(dict(p0, lost_mm=rng.uniform(*lost), scale=rng.uniform(*sc)), 15, 1.0) + rng.gauss(0, ns) for _ in range(n)]
    pc = lambda f: ex.fmt(100.0 * sum(map(f, v)) / n, 1)
    L += ["", f"Simulated homes ({n}, every assumption drawn over its range): the reading is between marks 2 and 4 (60–120 mm, what the story "
          f"needs) in {pc(lambda x: 60 < x < 120)} % of homes; above 90 mm in {pc(lambda x: x > 90)} %; within 91–97 mm in {pc(lambda x: 91 <= x <= 97)} %.", "",
          "The last row is 'not visible' on purpose: the two slides are equal, because the same 15 teeth pass. 'A little past mark 3' is only "
          "marginal, so neither the story nor the 6–8 answer relies on it: both need only 'more than 2 and less than 4 snail-lengths'.", "",
          "Effect size modelled, not bench-tested."]
    return L
