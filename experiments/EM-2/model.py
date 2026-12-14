"""EM-2 expected-result model (stage 1, build run 8): a stroked paper clip floating on water lines up north-south.
A steel paper clip (unbent, held in the float's channel under one strip of tape) is stroked 30 times, one way, with the
EM-1 wand (one Ø 25 × 5 mm N42 disc behind a 1.0 mm skin). It keeps a remanent magnetic moment m along its length.
Floating, it feels the Earth's horizontal field Bh: torque m·Bh·sin(theta). Water gives no static friction, only a
slow drag, so the float settles where the magnetic torque beats the small stray torques (a draught, the water's edge
pulling the float, a tilt of the clip): resting error = asin(tau_stray / (m Bh)).
The half-turn test (the child turns the float so the dot end faces the other way and lets go): a magnetised clip
swings all the way back (its torque at 180 deg is unstable, any wobble starts it); a plain clip has only the moment the
Earth's field induces in it, which has no preferred end: turned round, it stays turned round. That is the control.
The wand on the table: a dipole of moment m_w = Br V / mu0 makes B = mu0 m_w /(4 pi r^3) (side-on, 1x; end-on 2x);
close to the bowl it beats the Earth's field and the clip points at the wand (the designed productive failure).
Effect sizes modelled, not bench-tested.
"""
import math

MU0 = 4e-7 * math.pi

META = {"exp": "EM-2", "title": "Which Way is North?",
        "response": "spread of the rim mark the dot end stops at, over three half-turn nudges (9-12 reads it to the nearest 10-degree tick)",
        "unit": "deg",
        "booklet_says": "9-12 Logbook: the dot end stops at the same rim mark each time, give or take one tick (10 deg); the plain clip "
                        "stays turned round; with the wand next to the bowl the clip points at the wand; with the wand 2 m away it comes back"}

INPUTS = {
    "Br_w": {"value": 1.30, "unit": "T", "note": "EM-1 wand magnet, N42 (1.29-1.32 T)"},
    "V_w": {"value": 2454.0, "unit": "mm3", "note": "Ø 25 × 5 mm disc"},
    "wire_d": {"value": 0.9, "unit": "mm", "note": "steel wire of a 45-55 mm paper clip (0.8-1.0 mm), HOME_KIT 'paper clips'"},
    "wire_len": {"value": 70.0, "unit": "mm", "note": "wire length that lies along the clip's long axis (two long legs of a 50 mm clip, the bends excluded)"},
    "Bh": {"value": 23.0, "unit": "uT", "note": "horizontal Earth field, Italy about 22-25 uT (NOAA WMM, 2025 epoch)"},
    "wand_far": {"value": 200.0, "unit": "cm", "note": "the booklet's rule: wand on its shelf, 2 m or more from the bowl"},
    "wand_near": {"value": 15.0, "unit": "cm", "note": "Try it: the wand lies on the table next to the bowl"},
}
ASSUMPTIONS = {
    "Br_clip": {"value": 0.10, "range": (0.04, 0.25), "unit": "T", "source": "remanence left in a low-carbon steel wire after 30 one-way strokes with an N42 magnet (long thin shape, little self-demagnetising): assumed, not measured"},
    "chi_ind": {"value": 100.0, "range": (30.0, 300.0), "unit": "-", "source": "effective susceptibility of a thin steel wire along its length in the Earth's field (shape-limited): assumed, not measured"},
    "tau_stray": {"value": 3e-9, "range": (1e-9, 8e-9), "unit": "N m", "source": "stray torques on a 50 mm float in a 130 mm bowl (draught, edge pull, clip tilt): assumed, not measured"},
}
NOISE = {"read": {"sd": 5.0, "unit": "deg", "what": "reading the rim mark beside the dot end, to the nearest 10-degree tick: assumed, not measured"}}


def V_clip(p):
    return math.pi * (p["wire_d"] / 2) ** 2 * p["wire_len"] * 1e-9


def m_clip(p):
    return p["Br_clip"] / MU0 * V_clip(p)


def torque(p):
    return m_clip(p) * p["Bh"] * 1e-6


def rest_err(p):
    r = p["tau_stray"] / torque(p)
    return 90.0 if r >= 1 else math.degrees(math.asin(r))


def m_w(p):
    return p["Br_w"] * p["V_w"] * 1e-9 / MU0


def B_w(p, r_cm, axial=False):
    return MU0 * m_w(p) / (4 * math.pi * (r_cm / 100) ** 3) * (2 if axial else 1) * 1e6


def defl(p, r_cm):
    """largest pull-off of the clip by the wand at r (worst placement), deg"""
    b = B_w(p, r_cm, axial=True)
    return math.degrees(math.atan(b / p["Bh"]))


def r_equal(p):
    return 100 * (MU0 * m_w(p) * 2 / (4 * math.pi * p["Bh"] * 1e-6)) ** (1 / 3)


RESULTS = {
    "m_clip": ("magnetic moment of the stroked clip", lambda p: m_clip(p) * 1e3, "mA m2"),
    "torque_90": ("turning push on the stroked clip at 90 deg off north", lambda p: torque(p) * 1e9, "nN m"),
    "rest_err": ("how far off north-south the stroked clip can stop (stray torques)", rest_err, "deg"),
    "spread_3": ("9-12: spread of three resting readings (2 × resting error + reading)", lambda p: 2 * rest_err(p), "deg"),
    "return_margin": ("half-turn test: turning push over stray push (returns if > 1)", lambda p: torque(p) / p["tau_stray"], "x"),
    "plain_end_pref": ("plain clip: preference for one end (induced moment has none)", lambda p: 0.0, "x"),
    "r_wand_equal": ("distance where the wand's field equals the Earth's (worst, end-on)", r_equal, "cm"),
    "defl_near": ("pull-off by the wand next to the bowl (15 cm)", lambda p: defl(p, p["wand_near"]), "deg"),
    "defl_far": ("pull-off by the wand on its shelf (2 m)", lambda p: defl(p, p["wand_far"]), "deg"),
}


def extra(ex, p0, seed):
    import random
    rng = random.Random(seed)
    n = 4000
    sd = NOISE["read"]["sd"]
    tally = {"stroked clip returns after a half turn": [0, 0, 0],
             "3 readings within one tick (spread <= 20 deg)": [0, 0, 0],
             "wand at 15 cm pulls the clip off by > 45 deg": [0, 0, 0],
             "wand at 2 m pulls it off by < 3 deg": [0, 0, 0]}
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        rm = torque(p) / p["tau_stray"]
        t = tally["stroked clip returns after a half turn"]
        t[0 if rm >= 3 else 1 if rm >= 1.5 else 2] += 1
        s = 2 * rest_err(p) + 2 * sd
        t = tally["3 readings within one tick (spread <= 20 deg)"]
        t[0 if s <= 20 else 1 if s <= 30 else 2] += 1
        rw = rng.uniform(5, 25)
        d = math.degrees(math.atan(B_w(p, rw, axial=rng.random() < 0.5) / p["Bh"]))
        t = tally["wand at 15 cm pulls the clip off by > 45 deg"]
        t[0 if d > 45 else 1 if d > 20 else 2] += 1
        d2 = defl(p, rng.uniform(150, 300))
        t = tally["wand at 2 m pulls it off by < 3 deg"]
        t[0 if d2 < 3 else 1 if d2 < 10 else 2] += 1
    L = ["## Simulated homes (every assumption drawn over its range at once, 4000 homes; the wand 5-25 cm away near, 1.5-3 m far)", "",
         "| test | clear | marginal | not visible |", "|---|---|---|---|"]
    for k, t in tally.items():
        L.append(f"| {k} | " + " | ".join(f"{100 * v / n:.1f} %" for v in t) + " |")
    L += ["", "Clear: turning push at least 3 × the stray push; spread at most 20 deg (two ticks); pull-off over 45 deg near, under 3 deg far.",
          "", "Planned failure (wand on the table next to the bowl): the wand's field at 15 cm is "
          + ex.fmt(B_w(p0, 15)) + " to " + ex.fmt(B_w(p0, 15, True)) + " uT against the Earth's " + ex.fmt(p0["Bh"])
          + " uT: the clip points at the wand. Plain clip (control): no preferred end at any assumption, so after a half turn it stays turned round."]
    return L
