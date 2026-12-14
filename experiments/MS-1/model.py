"""MS-1 expected-result model: torque balance on the beam and the smallest mass difference the pointer shows,
given friction at the pivot pin (Task D, 2026-11-26). Read by tools/expect.py; changes nothing in the CAD or booklet.
Geometry from cad/ms_1.py (NOTCH_X, PIVOT_Z, BEAM_H, POINTER_L, COIN_Y, PIN_NOM, MARK_SIDE) and its assembly_checks().

Physics. A mass difference dm on the outer notches (arm L) gives a torque dm*L (g*mm). The beam's restoring
stiffness is k = coins_g*coin_drop + beam_moment (g*mm per radian: centre of mass below the pivot). Without
friction the pointer tip moves s = tip_r * atan(dm*L/k). Pin friction gives a torque band +/- f = mu*N*r_pin in which
the beam stays wherever it stopped, so the resting tip lies anywhere within +/- tip_r*f/k of s (uniform); the
booklet's "tap the stand once, then read" shrinks that band to the fraction `stick_fraction`.
"""
import math

META = {
    "exp": "MS-1", "title": "The Guess-then-Weigh Balance",
    "response": "pointer-tip movement against the scale marks behind it, for a mass difference between the pans",
    "unit": "mm at the pointer tip",
    "booklet_says": "the heavier pan goes down and the pointer swings the other way; zero first (pointer on the centre mark); "
                    "count blocks until it is level; read only when the swinging has stopped, after one tap on the stand "
                    "(spec §6; CAD assert: one block moves the tip past a side mark 9 mm from the centre).",
}

INPUTS = {
    "arm_mm": {"value": 70.0, "unit": "mm", "note": "outer notch from the pivot (NOTCH_X[0])"},
    "tip_r_mm": {"value": 89.0, "unit": "mm", "note": "pivot to pointer tip: PIVOT_Z 4 + BEAM_H/2 10 + POINTER_L 75"},
    "coin_drop_mm": {"value": 52.0, "unit": "mm", "note": "coin centre below the pivot (PIVOT_Z - COIN_Y)"},
    "beam_moment_gmm": {"value": 76.5, "unit": "g·mm", "note": "beam's own centre of mass below the pivot (8.5 g × 9 mm, CAD estimate)"},
    "pin_r_mm": {"value": 2.8, "unit": "mm", "note": "pivot pin radius (PIN_NOM 5.60 / 2)"},
    "block_g": {"value": 1.9, "unit": "g", "note": "one light block (CAD's lower value; the adult weighs the real ones)"},
    "side_mark_mm": {"value": 9.0, "unit": "mm", "note": "side marks either side of the centre mark (MARK_SIDE)"},
    "pan_g": {"value": 9.5, "unit": "g", "note": "one pan, volume model (Try this too)"},
    "inner_arm_mm": {"value": 56.0, "unit": "mm", "note": "inner notch (NOTCH_X[1])"},
}

ASSUMPTIONS = {
    "mu": {"value": 0.3, "range": (0.2, 0.4), "unit": "–", "source": "PLA on PLA pin friction: assumed, not measured (CAD uses 0.3)"},
    "pin_load_g": {"value": 60.0, "range": (50.0, 90.0), "unit": "g",
                   "source": "beam + coins + 2 pans + contents on the pin; 60 g in the CAD, range assumed, not measured"},
    "coins_g": {"value": 11.2, "range": (11.2, 17.0), "unit": "g",
                "source": "two sealed coins: lightest accepted 2 × 5.6 g, heaviest 2 × 8.5 g (CAD assembly_checks)"},
    "stick_fraction": {"value": 0.5, "range": (0.2, 1.0), "unit": "–",
                       "source": "share of the friction band left after one tap on the stand: assumed, not measured (1.0 = no tap)"},
}

NOISE = {
    "pointer reading": {"sd": 1.0, "unit": "mm", "what": "where the tip sits against 1.6 mm slot marks, read by eye from the front: assumed ±1 mm"},
}


def k(p):
    return p["coins_g"] * p["coin_drop_mm"] + p["beam_moment_gmm"]


def tip_move(p, dm):
    return p["tip_r_mm"] * math.atan(dm * p["arm_mm"] / k(p))


def band(p):
    """half-width of the resting-position band at the tip after the tap (mm)"""
    return p["stick_fraction"] * p["tip_r_mm"] * (p["mu"] * p["pin_load_g"] * p["pin_r_mm"]) / k(p)


def noise_sd(p):
    return math.sqrt(NOISE["pointer reading"]["sd"] ** 2 + band(p) ** 2 / 3.0)


def smallest_clear_g(p):
    """smallest mass difference whose mean tip movement is >= 3 x the reading noise (observable 'clear')"""
    return k(p) * math.tan(3 * noise_sd(p) / p["tip_r_mm"]) / p["arm_mm"]


def one_block_ratio(p):
    return tip_move(p, p["block_g"]) / noise_sd(p)


def try_too_level(p):
    """Try this too, 2 blocks far out: frictionless level count on the inner notch (CAD oracle: 3.75)"""
    far = 2 * p["block_g"] * p["arm_mm"] + p["pan_g"] * p["arm_mm"]
    return (far - p["pan_g"] * p["inner_arm_mm"]) / (p["block_g"] * p["inner_arm_mm"])


RESULTS = {
    "one_block": ("tip movement for one block (mean)", lambda p: tip_move(p, p["block_g"]), "mm"),
    "band": ("friction band at the tip after one tap (±)", band, "mm"),
    "noise": ("reading noise at the tip (1 sd: eye + friction band)", noise_sd, "mm"),
    "ratio": ("one block: effect / noise", one_block_ratio, "–"),
    "smallest": ("smallest clearly visible mass difference", smallest_clear_g, "g"),
    "try_too": ("Try this too, 2 blocks far out: level at (blocks, frictionless)", try_too_level, "blocks"),
}


def extra(ex, p0, seed):
    L = ["## Can the child see one block?", "",
         "| build | one block moves the tip | noise (1 sd) | ratio | verdict | past the 9 mm side mark? |", "|---|---|---|---|---|---|"]
    builds = [("nominal", {}), ("heavy coins, high friction, no tap", {"coins_g": 17.0, "mu": 0.4, "pin_load_g": 90.0, "stick_fraction": 1.0}),
              ("heavy coins, high friction, one tap", {"coins_g": 17.0, "mu": 0.4, "pin_load_g": 90.0}),
              ("light coins, low friction, one tap", {"coins_g": 11.2, "mu": 0.2, "pin_load_g": 50.0})]
    for name, ch in builds:
        p = dict(p0); p.update(ch)
        s, n = tip_move(p, p["block_g"]), noise_sd(p)
        r, v = ex.observable(s, n)
        L.append(f"| {name} | {ex.fmt(s)} mm | {ex.fmt(n)} mm | {r:.1f} | {v} | {'yes, every time' if s - band(p) > p['side_mark_mm'] else ('not always' if s + band(p) > p['side_mark_mm'] else 'no')} (resting anywhere {ex.fmt(s - band(p))}–{ex.fmt(s + band(p))} mm) |")
    # simulated single readings of one block, nominal build: how often does a child see the tip past the side mark?
    r = ex.run_noisy(lambda p: tip_move(p, p["block_g"]) + (2 * _u(p) - 1) * band(p), dict(p0, _u=0.5),
                     {"_u": (0.0, 1.0), "_out": ("normal", NOISE["pointer reading"]["sd"])}, 2000, seed + 101)
    past = sum(1 for v in r["values"] if v > p0["side_mark_mm"]) / len(r["values"])
    L += ["", f"Simulated single readings of one block on the nominal build (2000 runs): mean {ex.fmt(r['mean'])} mm, sd {ex.fmt(r['sd'])} mm; "
          f"the tip rests past the 9 mm side mark in {past * 100:.0f} % of readings.", "",
          "**Reading.** One block is a clear signal on the nominal build. With the heaviest coins and high pin friction it is marginal "
          "unless the stand is tapped, which is why the booklet's 'tap once, then read' rule matters. The frictionless Try-this-too level "
          "point reproduces the CAD oracle (3.75 blocks)."]
    return L


def _u(p):
    return p["_u"]
