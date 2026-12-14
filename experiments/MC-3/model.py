"""MC-3 expected-result model: the pull on the stretch gauge with no pulley, one fixed pulley and a moving pulley,
with bore friction at each wheel as an assumed range (Task D, 2026-11-26). Read by tools/expect.py; changes nothing
in the CAD or booklet. Same physics as physics() in cad/mc_3.py, re-stated here so it can be varied:
friction torque per wheel mu × N × r_bore with bearing load N ≈ 2T, so the string tension rises by a factor (1 + kf)
over each wheel, kf = 2 mu r_bore / R_string.
"""
import math

META = {
    "exp": "MC-3", "title": "Pulleys: Can a Wheel Help?",
    "response": "the pull read on the calibrated stretch gauge while lifting the bottle slowly",
    "unit": "g (grams-force)",
    "booklet_says": "B (one fixed wheel) is not easier; C (moving wheel, two strings) is clearly easier and 'about half'; the string "
                    "pulled is 2 × the lift; Mira's reading is near 180 g, not exactly 150 g, because the wheels rub and the moving "
                    "wheel has its own weight (spec §6; story p10).",
}

INPUTS = {
    "load_g": {"value": 300.0, "unit": "g", "note": "bottle with 280 ml water (≈ 300 g with the cap), weighed by the 9–12 child"},
    "hook_g": {"value": 7.0, "unit": "g", "note": "bottle hook M (check_mesh.json)"},
    "r_bore_mm": {"value": 4.225, "unit": "mm", "note": "wheel bore 8.45 / 2 (cad/mc_3.py)"},
    "R_string_mm": {"value": 24.0, "unit": "mm", "note": "string radius in the V groove: 25 − 2.08 + 0.75√2 ≈ 24.0 (cad/mc_3.py)"},
}

ASSUMPTIONS = {
    "mu": {"value": 0.25, "range": (0.15, 0.35), "unit": "–", "source": "PLA wheel on a PLA pin: assumed, not measured (CAD range)"},
    "block_g": {"value": 13.2, "range": (12.0, 15.0), "unit": "g", "source": "moving block + wheel + pin, volume model 13.2 g; range assumed"},
}

NOISE = {
    "gauge reading (9–12, grams written by the pointer)": {"sd": 15.0, "unit": "g", "what": "pointer against a hand-marked paper scale, ~1/20 of full scale: assumed, not measured"},
    "pulling (jerky or slow)": {"sd": 10.0, "unit": "g", "what": "pointer moves while pulling; read when steady: assumed, not measured"},
}


def kf(p):
    return 2 * p["mu"] * p["r_bore_mm"] / p["R_string_mm"]


def straight(p):
    return p["load_g"] + p["hook_g"]


def fixed(p):
    return straight(p) * (1 + kf(p))


def moving(p):
    wm = straight(p) + p["block_g"]
    t1 = wm / (2 + kf(p))
    return t1 * (1 + kf(p)) ** 2


def noise_sd():
    return math.sqrt(sum(v["sd"] ** 2 for v in NOISE.values()))


RESULTS = {
    "A": ("A, straight lift", straight, "g"),
    "B": ("B, one fixed wheel", fixed, "g"),
    "C": ("C, moving wheel (two strings)", moving, "g"),
    "C_over_A": ("C ÷ A", lambda p: moving(p) / straight(p), "–"),
    "C_minus_ideal": ("C − ideal half (A ÷ 2)", lambda p: moving(p) - straight(p) / 2, "g"),
}


def extra(ex, p0, seed):
    n1 = noise_sd(); n2 = math.sqrt(2) * n1
    L = [f"## What the child can see (one reading each; noise of a difference {ex.fmt(n2)} g)", "",
         "| comparison | effect (nominal) | effect over the μ range | ratio (nominal) | verdict (worst over the ranges) |", "|---|---|---|---|---|"]
    comps = [("C easier than A", lambda p: straight(p) - moving(p)),
             ("B harder than A", lambda p: fixed(p) - straight(p)),
             ("C above the ideal half (the '150 vs 180' gap)", lambda p: moving(p) - straight(p) / 2)]
    for name, fn in comps:
        vals = []
        for mu in (0.15, 0.25, 0.35):
            for bg in (12.0, 15.0):
                vals.append(fn(dict(p0, mu=mu, block_g=bg)))
        r, v = ex.observable(fn(p0), n2)
        worst = ex.observable(min(vals, key=abs), n2)
        L.append(f"| {name} | {ex.fmt(fn(p0))} g | {ex.fmt(min(vals))} – {ex.fmt(max(vals))} g | {r:.1f} | {v} ({worst[1]} at worst) |")
    # the same comparison averaged over 3 repeats (9-12 may repeat each pull)
    n3 = n2 / math.sqrt(3)
    r3 = ex.observable(moving(p0) - straight(p0) / 2, n3)
    L += ["", f"With three pulls averaged per set-up (noise of the difference {ex.fmt(n3)} g), the gap above the ideal half is "
          f"{ex.fmt(moving(p0) - straight(p0) / 2)} g: ratio {r3[0]:.1f}, {r3[1]}.", "",
          "**Reading.** C being easier than A is a clear effect for every friction value in the range. B being harder than A is "
          "small and not reliably visible in one reading, which matches the booklet ('B is not easier', never 'B is harder'). "
          "The gap between C and the ideal half (Mira's 150 g vs 180 g) is NOT visible in one reading with the assumed gauge noise, "
          "and only marginal with three pulls averaged: a child's own gauge may well read close to half. The booklet gives the gap "
          "as Mira's reading in the story; if a 9–12 text asks the child to find it in their own reading, see QUESTIONS Q-021. Model ratio C ÷ A = "
          f"{ex.fmt(moving(p0) / straight(p0), 2)} nominal (CAD physics(): 0.56–0.62)."]
    return L
