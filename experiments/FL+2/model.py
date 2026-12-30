"""FL+2 expected-result model: a hand-held claw on one water line, two equal 10 ml syringes. Read by tools/expect.py and by
cad/fl_plus_2.py, which asserts that INPUTS equal the CAD. Standard library only.

The claw syringe lies in the frame. Its wings sit in a slot, its thumb rest sits in a slot of the slider. The frame's wall is the
fixed jaw, the slider's wall is the moving jaw. A push on the hand syringe sends water across: the claw plunger comes out and the
jaws open. A pull lowers the pressure in the water below the room's; the room's air pushes the claw plunger back in and the jaws close.

Water is taken as incompressible. A little air left in the line shrinks on a push and swells on a pull; the soft tube swells and
narrows. So the claw plunger moves a little less than the hand plunger. The slider rubs on its rail: the ball sits beside the rail,
so the grip twists the slider and part of the pull is lost. The pull can never be stronger than the room's air: that caps the grip.
"""
import math
import random

META = {
    "exp": "FL+2", "title": "The Claw Game",
    "response": "how wide the jaws stand after a push of 6 ml, how far they close on a pull, and whether they hold a paper ball",
    "unit": "mm, ml, N",
    "booklet_says": "Push from line 6 right in: the jaws open to about 58 mm (51 to 65). Pull back to about line 5: they close on a 40 mm ball. "
                    "Jaws empty, pull 4 lines: the claw plunger goes back 3 to 4 lines.",
}
INPUTS = {
    "wing_slot": {"value": 3.6, "unit": "mm", "note": "slot in the frame for the wings (CAD)"},
    "thumb_slot": {"value": 4.6, "unit": "mm", "note": "slot in the slider for the thumb rest (CAD)"},
    "stop_gap": {"value": 16.7, "unit": "mm", "note": "jaws' distance when the slider meets the frame: they never close further (CAD)"},
    "lip": {"value": 2.5, "unit": "mm", "note": "each jaw tip turns in this far (CAD)"},
    "guide_l": {"value": 40.0, "unit": "mm", "note": "length of the slider on its rail (CAD)"},
    "arm_y": {"value": 37.0, "unit": "mm", "note": "ball's middle, sideways from the syringe and rail (CAD)"},
    "arm_z": {"value": 16.9, "unit": "mm", "note": "syringe above the rail (CAD)"},
    "ball_z": {"value": 13.8, "unit": "mm", "note": "ball's middle above the rail when the claw lies flat (CAD)"},
    "hand_ml": {"value": 6.0, "unit": "ml", "note": "hand syringe full to this line at the start"},
    "claw_ml": {"value": 2.0, "unit": "ml", "note": "claw syringe set to this line at the start"},
    "tube_mm": {"value": 500.0, "unit": "mm", "note": "aquarium air tube, 4 mm inside, 6 mm outside"},
    "p0": {"value": 101.3, "unit": "kPa", "note": "room air pressure"},
}
A = "assumed, not measured"
F4 = "same range as experiments/FL-4: " + A
ASSUMPTIONS = {
    "bore": {"value": 15.2, "range": (14.5, 15.9), "unit": "mm", "source": "inside width of a 10 ml syringe: " + F4},
    "thumb": {"value": 14.0, "range": (10, 20), "unit": "mm", "source": "wings' tip side to the top of the thumb rest, plunger right in: " + F4},
    "wing_t": {"value": 2.0, "range": (1.5, 3.0), "unit": "mm", "source": "wings' thickness: " + F4},
    "disc_t": {"value": 2.5, "range": (1.5, 4.0), "unit": "mm", "source": "thumb rest's thickness: " + A},
    "fric_claw": {"value": 5.0, "range": (3, 8), "unit": "N", "source": "wet seal of the claw syringe: " + F4},
    "fric_hand": {"value": 5.0, "range": (3, 8), "unit": "N", "source": "wet seal of the hand syringe: " + F4},
    "mu": {"value": 0.3, "range": (0.15, 0.4), "unit": "", "source": "slider on its rail, plastic on plastic: " + A},
    "pull": {"value": 24.0, "range": (16, 35), "unit": "N", "source": "steady pull of a child of 9 to 12, one hand on the barrel, one on the thumb rest: " + A},
    "air": {"value": 0.25, "range": (0.05, 0.8), "unit": "ml", "source": "air left in the line, and air that creeps in on a pull: " + A},
    "swell": {"value": 0.001, "range": (0, 0.003), "unit": "ml/kPa", "source": "each 20 cm of soft tube: " + F4},
    "d_hand": {"value": 0.0, "range": (-0.4, 0.4), "unit": "ml", "source": "setting the hand syringe on line 6: " + A},
    "d_claw": {"value": 0.0, "range": (-0.5, 0.5), "unit": "ml", "source": "setting the claw syringe on line 2: " + A},
    "ball": {"value": 40.0, "range": (36, 44), "unit": "mm", "source": "paper ball made to 40 mm with a ruler: " + A},
    "squeeze": {"value": 2.0, "range": (1, 5), "unit": "mm", "source": "how far the ball gives before it is held: " + A},
    "ball_g": {"value": 5.5, "range": (4, 9), "unit": "g", "source": "one sheet of A4 and some tape: " + A},
    "mu_ball": {"value": 0.3, "range": (0.2, 0.5), "unit": "", "source": "paper on printed jaws: " + A},
}
NOISE = {"reading a seal": {"sd": 0.2, "unit": "ml", "what": "a seal against its lines, 1 ml is 5 to 6 mm: " + F4}}
G, DP_CAP = 9.81, 80.0      # DP_CAP kPa: below this the water would bubble and the seals leak air (assumed)
GRIP_MIN = 0.5              # N, enough to press the ball by its give (assumed)


def area(p):
    return math.pi * p["bore"] ** 2 / 4


def mm_ml(p):
    return 1000 / area(p)


def rub_free(p):
    """the slider alone, pushed at the height of the syringe: small tilt, its weight about 0.3 N"""
    return p["mu"] * 0.3 + 0.3


def open_line(p):
    """the claw syringe's line after the hand plunger is pushed right in"""
    dp = (p["fric_claw"] + rub_free(p)) / area(p) * 1000
    lost = p["air"] * dp / (p["p0"] + dp) + p["swell"] * p["tube_mm"] / 200 * dp
    return p["claw_ml"] + p["d_claw"] + p["hand_ml"] + p["d_hand"] - lost


def open_gap(p):
    return max(p["stop_gap"], p["thumb"] + open_line(p) * mm_ml(p))


def grip_line(p, ball=None):
    """the claw syringe's line when the jaws hold the ball (the thumb rest and the wings have changed sides in their slots)"""
    play = p["wing_slot"] - p["wing_t"] + p["thumb_slot"] - p["disc_t"]
    return ((ball or p["ball"]) - p["squeeze"] - play - p["thumb"]) / mm_ml(p)


def lag_ml(p):
    """ml the hand plunger moves back before the claw plunger follows: from water pushed to water pulled"""
    dp = (p["fric_claw"] + rub_free(p)) / area(p) * 1000
    return p["air"] * (dp / (p["p0"] - dp) + dp / (p["p0"] + dp)) + p["swell"] * p["tube_mm"] / 200 * 2 * dp


def hand_at_grip(p):
    """the hand syringe's line when the ball is held"""
    return open_line(p) - grip_line(p) + lag_ml(p)


def grip_n(p):
    """squeeze on the ball at a steady pull"""
    at_claw = min(p["pull"] - p["fric_hand"], DP_CAP * area(p) / 1000) - p["fric_claw"]
    k = 2 * p["mu"] / p["guide_l"]
    return max(0.0, at_claw * (1 - k * p["arm_z"]) / (1 + k * (p["arm_y"] - p["ball_z"])))


def grip_most(p):
    """squeeze if a strong grown-up pulls: capped by the room's air"""
    return grip_n(dict(p, pull=200.0))


def follow_ml(p, back=4.0):
    """lines the claw plunger goes back when the hand plunger is pulled back by 'back' ml, jaws empty"""
    stop = max(0.0, (p["stop_gap"] - p["thumb"]) / mm_ml(p))
    return max(0.0, min(back - lag_ml(p), open_line(p) - stop))


def works(p, ball_wide=None):
    b = ball_wide or p["ball"]
    opens = open_gap(p) - 2 * p["lip"] >= b + 1
    closes = grip_line(p, b) >= 0 and hand_at_grip(p) <= 9.5
    holds = grip_n(p) >= GRIP_MIN and 2 * p["mu_ball"] * grip_n(p) >= 3 * p["ball_g"] / 1000 * G
    return opens, closes, holds


RESULTS = {
    "open_gap": ("jaws open after the push", open_gap, "mm"),
    "hand_at_grip": ("hand syringe's line when the ball is held", hand_at_grip, "ml"),
    "grip_line": ("claw syringe's line when the ball is held", grip_line, "ml"),
    "grip_n": ("squeeze on the ball", grip_n, "N"),
    "grip_most": ("squeeze if a grown-up pulls as hard as possible", grip_most, "N"),
    "follow": ("claw plunger goes back when the hand plunger is pulled back 4 ml", follow_ml, "ml"),
}


def draw(p0, r):
    p = dict(p0)
    for k in sorted(ASSUMPTIONS):
        p[k] = r.uniform(*ASSUMPTIONS[k]["range"])
    return p


def homes(p0, n, seed, change=None):
    """every assumption drawn at once. change: a function that alters one home. Returns shares and sorted results."""
    r = random.Random(seed)
    c = {"opens": 0, "closes": 0, "holds": 0, "all": 0}
    v = {k: [] for k in RESULTS}
    for _ in range(n):
        p = draw(p0, r)
        if change:
            change(p)
        o = works(p)
        for k, x in zip(("opens", "closes", "holds"), o):
            c[k] += x
        c["all"] += all(o)
        for k in v:
            v[k].append(RESULTS[k][1](p))
    return {k: x / n for k, x in c.items()}, {k: sorted(x) for k, x in v.items()}


def band(v):
    return v[int(0.05 * (len(v) - 1))], v[len(v) // 2], v[int(0.95 * (len(v) - 1))]


def _set(**kw):
    return lambda p: p.update(kw)


PLANS = (("**this card: 6 ml, claw set to line 2, a 40 mm ball**", None),
         ("hand syringe filled to line 4 only", _set(hand_ml=4.0)),
         ("claw plunger right in at the start (line 0)", _set(claw_ml=0.0)),
         ("a ball 50 mm across", _set(ball=50.0)),
         ("a wine cork across, 24 mm", _set(ball=24.0, squeeze=0.0)),
         ("3 ml of air left in the line", _set(air=3.0)),
         ("stiff syringes: both seals 12 N", _set(fric_claw=12.0, fric_hand=12.0)))


def extra(ex, p0, seed):
    n = 4000
    L = ["## Simulated homes", "",
         f"Each row: {n} homes, every assumption drawn at once. \"Opens\": the jaw tips clear the ball. \"Closes\": the jaws reach it before a "
         "plunger is at its end. \"Holds\": friction alone carries three times the ball's weight (the turned-in jaw tips come on top).", "",
         "| arrangement | opens | closes | holds | all three |", "|---|---|---|---|---|"]
    for tag, ch in PLANS:
        c, _ = homes(p0, n, seed, ch)
        L.append(f"| {tag} | " + " | ".join(f"{100 * c[k]:.1f} %" for k in ("opens", "closes", "holds", "all")) + " |")
    _, v = homes(p0, n, seed)
    L += ["", "| this card | 5 % | middle | 95 % |", "|---|---|---|---|"]
    for k, (lab, _f, u) in RESULTS.items():
        a, b, c = band(v[k])
        L.append(f"| {lab} | {a:.1f} {u} | {b:.1f} {u} | {c:.1f} {u} |")
    d = follow_ml(p0)
    sd = NOISE["reading a seal"]["sd"] * math.sqrt(2)
    r_, w = ex.observable(d, sd)
    L += ["", f"If a pull did nothing, the claw plunger would stay on its line. It goes back {d:.1f} ml when the hand goes back 4 ml: "
          f"{r_:.0f} times the reading error on a difference ({sd:.2f} ml): {w}. Modelled, not bench-tested."]
    return L
