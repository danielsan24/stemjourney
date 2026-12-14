"""FL-4 expected-result model, version 5 (s1r5-FL-4, 2026-12-03): one water post pushed by a hand syringe.
Read by tools/expect.py. Planned sizes only: there is no CAD for version 5 yet (stage 2A computes the oracle from it).

THE DESIGN. A 10 ml syringe (the lift syringe) stands upright, tip down, in a printed stand. A printed box rides on its
plunger. A soft tube about 35 cm long (aquarium air tube, 4 mm inside, 6 mm outside, HUMAN_DIRECTIVES 31 / Q-053 (a), build run 8: long enough to reach from the clip into the water of a jug up to about 16 cm tall, short enough to hold under the 5 ml pushed through in step 4) joins its tip to a hand syringe: the thin syringe (5 ml) or the wide syringe (20 ml).
The tube is filled with water from the hand syringe before it is joined to the lift. The child pulls the hand syringe to
line 5 and pushes it right in. The child reads the line the lift's seal reaches. A plastic measuring jug filled to 500 ml
stands on the stand's two rails and keeps it steady.

THE ZERO. Every lift reading is the lift syringe's own line (ml), with 0 = the lift plunger right in (the seal on line 0),
the same zero the child sets at the start. The box's rise (mm) is measured from the same start. A hand syringe's push is
measured from its line 5 to its line 0 (right in).

PHYSICS. Water is taken as incompressible. While the lift rises, the water's pressure above the room's is
    dp = (F_lift + W_box) / A_lift,
because the lift seal rubs and the box is light. A little air is always left in the line (the lift's tip, small bubbles):
it shrinks by V_air dp / (p0 + dp). The soft tube swells by C dp. So the lift receives
    V_lift = V_set - V_air dp / (p0 + dp) - C dp,
and dp does not depend on which hand syringe pushes. The hand syringe sets only how far the thumb goes (V_set / A_hand)
and how hard it pushes (dp A_hand + F_hand). After the hand lets go, the seals' friction can hold the box up and keep some
pressure in the water: allowed (design/GUIDANCE.md 7.1, human 2026-12-03). The child pulls the plunger back to line 5 to
bring the box down, before any join is undone.

PLANNED FAILURE (story, demoted to supporting evidence, LESSONS 58). Teo joins a dry tube: its air (V_tube) goes ahead of
the water into the lift and rises to the seal as a bubble of V_tube p0 / (p0 + dp); the lift falls short by V_tube dp / (p0 + dp).

TIPPING. Hand statics: a steady sideways push at the top of the box, at its highest, across the rails (the short way).
With the jug on the rails, the stand and jug tip together about one rail's outer edge.
"""
import math

META = {
    "exp": "FL-4", "title": "Lift with Water (version 5: one water post, thin or wide hand syringe)",
    "response": "the line (ml) the lift syringe's seal reaches after the hand syringe is pushed from line 5 right in, for the thin "
                "(5 ml) and the wide (20 ml) hand syringe; also how far each hand plunger moves (mm), the push (N) and the "
                "sideways push that tips the stand (N)",
    "unit": "ml, mm, N, kPa",
    "booklet_says": "Grown-up check only (page 10, What to expect): with either hand syringe the lift's seal reaches about line 5 "
                    "(between 4.5 and 5); the box rises about 25 to 29 mm; the thin plunger moves about 38 to 44 mm, the wide one "
                    "about 15 to 17 mm, and the wide push feels harder; with a dry 35 cm tube, a bubble of about 3 to 4 ml. Model estimates, not a bench test.",
}

INPUTS = {
    "v_set_ml": {"value": 5.0, "unit": "ml", "note": "the hand syringe is pulled to line 5 and pushed right in (line 0)"},
    "box_g": {"value": 8.0, "unit": "g", "note": "printed box on the lift plunger: planned, no CAD"},
    "tube_len_mm": {"value": 350.0, "unit": "mm", "note": "tube length asked for in the Needed row (about 35 cm of 4 mm aquarium air tube, cut by the grown-up; build run 8, Q-053 (a): was 50 cm of 3 mm tube; the change of syringe still joins in the jug with the lift in the holder and the tube in the clip, jug up to about 16 cm tall)"},
    "p0_kpa": {"value": 101.3, "unit": "kPa", "note": "room air pressure"},
    "water_ml": {"value": 500.0, "unit": "ml", "note": "the jug is filled to its 500 ml line and stands on the rails"},
    "rail_half_mm": {"value": 50.0, "unit": "mm", "note": "half the outer width across the two rails (100 mm): planned, no CAD"},
    "stand_kit_g": {"value": 65.0, "unit": "g", "note": "stand 44 g + box 8 g + lift syringe 8 g + water in it 5 g: planned"},
    "push_max_n": {"value": 30.0, "unit": "N", "note": "hardest push a grown-up's palm may give if the box is already at the top bar: assumed"},
}

_S = "assumed, not measured (range unchanged from versions 1 to 4)"
ASSUMPTIONS = {
    "bore5_mm": {"value": 12.4, "range": (12.0, 13.0), "unit": "mm", "source": "inside diameter of a 5 ml syringe: " + _S},
    "bore10_mm": {"value": 15.2, "range": (14.5, 15.9), "unit": "mm", "source": "inside diameter of a 10 ml syringe: " + _S},
    "bore20_mm": {"value": 19.7, "range": (19.0, 20.5), "unit": "mm", "source": "inside diameter of a 20 ml syringe: " + _S},
    "fric5_n": {"value": 4.0, "range": (2.0, 6.0), "unit": "N", "source": "5 ml plunger seal friction when wet: " + _S},
    "fric10_n": {"value": 5.0, "range": (3.0, 8.0), "unit": "N", "source": "10 ml plunger seal friction when wet: " + _S},
    "fric20_n": {"value": 8.0, "range": (5.0, 12.0), "unit": "N", "source": "20 ml plunger seal friction when wet: " + _S},
    "air_thin_ml": {"value": 0.15, "range": (0.05, 0.5), "unit": "ml",
                    "source": "air left in the line with the thin syringe (lift tip, small bubbles): assumed, not measured"},
    "air_wide_ml": {"value": 0.2, "range": (0.05, 0.5), "unit": "ml",
                    "source": "air left in the line after the change to the wide syringe (joined under water): assumed, not measured"},
    "tube_c_ml_kpa": {"value": 0.001, "range": (0.0, 0.003), "unit": "ml/kPa",
                      "source": "how much each 20 cm of soft tube swells with pressure (scaled by tube_len_mm / 200): assumed, not measured"},
    "tube_id_mm": {"value": 4.0, "range": (3.9, 4.1), "unit": "mm", "source": "inside diameter of the standard 4/6 mm aquarium air tube (Needed row; build run 8, Q-053 (a)): assumed, not measured; a 35 cm tube must hold less than the 5 ml that steps 4-5 push through"},
    "jug_g": {"value": 110.0, "range": (80.0, 150.0), "unit": "g", "source": "empty plastic 1 litre measuring jug: assumed, not measured"},
    "top_mm": {"value": 150.0, "range": (135.0, 170.0), "unit": "mm",
               "source": "top of the box above the table with the lift at line 5: planned, no CAD"},
}

NOISE = {
    "lift line": {"sd": 0.2, "unit": "ml", "what": "reading the lift's seal against its lines (1 ml is 5 to 6 mm): assumed, not measured"},
    "thin start": {"sd": 0.06, "unit": "ml", "what": "setting the thin syringe's seal on line 5 (1 ml is 7.5 to 8.8 mm): assumed, not measured"},
    "wide start": {"sd": 0.15, "unit": "ml", "what": "setting the wide syringe's seal on line 5 (1 ml is 3.0 to 3.5 mm): assumed, not measured"},
    "ruler": {"sd": 1.0, "unit": "mm", "what": "9-12: measuring a plunger's push with the ruler: assumed, not measured"},
}

G = 9.81


def area(d):
    return math.pi * d * d / 4.0


def dp_kpa(p):
    """water pressure above the room's while the lift rises (kPa); N / mm2 x 1000 = kPa"""
    return (p["fric10_n"] + p["box_g"] / 1000.0 * G) / area(p["bore10_mm"]) * 1000.0


def lift_ml(p, which):
    dp = dp_kpa(p)
    air = p["air_thin_ml"] if which == "thin" else p["air_wide_ml"]
    return p["v_set_ml"] - air * dp / (p["p0_kpa"] + dp) - p["tube_c_ml_kpa"] * p["tube_len_mm"] / 200.0 * dp


def rise_mm(p, which):
    return lift_ml(p, which) * 1000.0 / area(p["bore10_mm"])


def travel_mm(p, which):
    return p["v_set_ml"] * 1000.0 / area(p["bore5_mm"] if which == "thin" else p["bore20_mm"])


def push_n(p, which):
    a = area(p["bore5_mm"] if which == "thin" else p["bore20_mm"])
    f = p["fric5_n"] if which == "thin" else p["fric20_n"]
    return dp_kpa(p) * a / 1000.0 + f


def tube_ml(p):
    return area(p["tube_id_mm"]) * p["tube_len_mm"] / 1000.0


def dry_tube_short_ml(p):
    dp = dp_kpa(p)
    return tube_ml(p) * dp / (p["p0_kpa"] + dp)


def dry_tube_bubble_ml(p):
    dp = dp_kpa(p)
    return tube_ml(p) * p["p0_kpa"] / (p["p0_kpa"] + dp)


def tip_jug_n(p):
    m = (p["stand_kit_g"] + p["jug_g"] + p["water_ml"]) / 1000.0
    return m * G * p["rail_half_mm"] / p["top_mm"]


def tip_alone_n(p):
    return p["stand_kit_g"] / 1000.0 * G * p["rail_half_mm"] / p["top_mm"]


def stays_up_margin_n(p, which):
    """after the hand lets go: friction able to hold the box up, minus the box's weight (positive = it stays up)"""
    a_l = area(p["bore10_mm"])
    a_h = area(p["bore5_mm"] if which == "thin" else p["bore20_mm"])
    f_h = p["fric5_n"] if which == "thin" else p["fric20_n"]
    return p["fric10_n"] + f_h * a_l / a_h - p["box_g"] / 1000.0 * G


def stall_kpa(p, which):
    return p["push_max_n"] / area(p["bore5_mm"] if which == "thin" else p["bore20_mm"]) * 1000.0


RESULTS = {
    "lift_thin": ("line the lift's seal reaches, thin syringe pushed from line 5 right in", lambda p: lift_ml(p, "thin"), "ml"),
    "lift_wide": ("line the lift's seal reaches, wide syringe pushed from line 5 right in", lambda p: lift_ml(p, "wide"), "ml"),
    "lift_diff": ("thin minus wide, lift line (no reading noise)", lambda p: lift_ml(p, "thin") - lift_ml(p, "wide"), "ml"),
    "rise_thin": ("box rise, thin syringe", lambda p: rise_mm(p, "thin"), "mm"),
    "rise_wide": ("box rise, wide syringe", lambda p: rise_mm(p, "wide"), "mm"),
    "travel_thin": ("thin plunger moves (line 5 to right in)", lambda p: travel_mm(p, "thin"), "mm"),
    "travel_wide": ("wide plunger moves (line 5 to right in)", lambda p: travel_mm(p, "wide"), "mm"),
    "push_thin": ("push needed, thin syringe", lambda p: push_n(p, "thin"), "N"),
    "push_wide": ("push needed, wide syringe", lambda p: push_n(p, "wide"), "N"),
    "dp": ("water pressure while the lift rises (above the room's)", dp_kpa, "kPa"),
    "stays_up_thin": ("box stays up after letting go: friction margin, thin (positive = stays up)", lambda p: stays_up_margin_n(p, "thin"), "N"),
    "stays_up_wide": ("box stays up after letting go: friction margin, wide (positive = stays up)", lambda p: stays_up_margin_n(p, "wide"), "N"),
    "stall_thin": ("pressure if a 30 N push meets the top bar, thin", lambda p: stall_kpa(p, "thin"), "kPa"),
    "stall_wide": ("pressure if a 30 N push meets the top bar, wide", lambda p: stall_kpa(p, "wide"), "kPa"),
    "tube_air": ("air in a dry tube (story's planned failure); also the tube's volume, which must stay under the 5 ml pushed through in step 4", tube_ml, "ml"),
    "fail_bubble": ("dry tube: bubble seen under the lift's seal", dry_tube_bubble_ml, "ml"),
    "fail_short": ("dry tube: how much lower the lift reads", dry_tube_short_ml, "ml"),
    "tip_jug": ("sideways push at the top of the box that tips the stand, jug at 500 ml on the rails", tip_jug_n, "N"),
    "tip_alone": ("the same with no jug on the rails", tip_alone_n, "N"),
}


def _ranges():
    return {k: v["range"] for k, v in ASSUMPTIONS.items()}


def extra(ex, p0, seed):
    import random
    rng = random.Random(seed)
    rd, st, sw, ru = (NOISE[k]["sd"] for k in ("lift line", "thin start", "wide start", "ruler"))
    n = 4000
    same_num = within_half = 0
    diffs, trav = [], []
    worst_lo = 9.0
    for _ in range(n):
        p = dict(p0)
        for k, (lo, hi) in _ranges().items():
            p[k] = rng.uniform(lo, hi)
        pt = dict(p); pt["v_set_ml"] = 5.0 + rng.gauss(0, st)
        pw = dict(p); pw["v_set_ml"] = 5.0 + rng.gauss(0, sw)
        rt = lift_ml(pt, "thin") + rng.gauss(0, rd)
        rw = lift_ml(pw, "wide") + rng.gauss(0, rd)
        worst_lo = min(worst_lo, lift_ml(p, "thin"), lift_ml(p, "wide"))
        same_num += (round(rt) == round(rw))
        within_half += (abs(rt - rw) <= 0.5)
        diffs.append(rt - rw)
        trav.append((travel_mm(p, "thin") + rng.gauss(0, ru)) - (travel_mm(p, "wide") + rng.gauss(0, ru)))
    dstat = ex.stats(diffs)
    tstat = ex.stats(trav)
    t_ratio, t_verdict = ex.observable(tstat["mean"], math.sqrt(2) * ru)
    lo_bub = min(dry_tube_bubble_ml({**p0, **{k: v["range"][0] for k, v in ASSUMPTIONS.items()}}),
                 dry_tube_bubble_ml({**p0, **{k: v["range"][1] for k, v in ASSUMPTIONS.items()}}))
    b_ratio, b_verdict = ex.observable(lo_bub, NOISE["lift line"]["sd"])
    # the planned failure's shortfall, lowest and highest corner
    shorts = []
    for fl in ASSUMPTIONS["fric10_n"]["range"]:
        for b in ASSUMPTIONS["bore10_mm"]["range"]:
            for d in ASSUMPTIONS["tube_id_mm"]["range"]:
                q = dict(p0); q["fric10_n"] = fl; q["bore10_mm"] = b; q["tube_id_mm"] = d
                shorts.append(dry_tube_short_ml(q))
    s_lo, s_hi = min(shorts), max(shorts)
    noise_pair = math.sqrt(2) * rd
    r_lo, v_lo = ex.observable(s_lo, noise_pair)
    r_hi, v_hi = ex.observable(s_hi, noise_pair)
    L = ["## The comparison the child makes (thin against wide, one try each)", "",
         f"Simulated families: {n}. Every assumption drawn over its range, plus each reading's noise (lift line sd {rd} ml; "
         f"line 5 set with sd {st} ml on the thin and {sw} ml on the wide syringe).", "",
         "| what the child sees | result |", "|---|---|",
         f"| both readings nearest the same numbered line | {100.0 * same_num / n:.1f} % of families |",
         f"| the two readings at most half a line apart | {100.0 * within_half / n:.1f} % of families |",
         f"| thin minus wide, as read (mean, sd, p05 to p95) | {dstat['mean']:+.2f}, {dstat['sd']:.2f}, {dstat['p05']:+.2f} to {dstat['p95']:+.2f} ml |",
         f"| lowest true lift line at any corner | {worst_lo:.2f} ml |",
         f"| thin plunger's push minus wide plunger's push (9-12, ruler) | {tstat['mean']:.1f} mm (p05 {tstat['p05']:.1f}), ratio {t_ratio:.1f}: **{t_verdict}** |",
         "",
         "The answer is that the two readings are the same. Two wrong guesses predict a clear difference: if the lift followed the "
         "plunger's push, the thin syringe would lift it 2.2 to 2.9 times as high as the wide one; if it followed the syringe's size, "
         "the wide one would. Either would put the readings several lines apart, against a reading noise of about 0.3 ml.",
         "",
         "## The planned failure (story only: a dry tube)", "",
         f"- Bubble of air seen under the lift's seal: at least {lo_bub:.2f} ml (about {lo_bub * 1000 / area(15.9):.0f} mm of barrel), "
         f"ratio {b_ratio:.1f} against the reading noise: **{b_verdict}**.",
         f"- How much lower the lift reads: {s_lo:.2f} to {s_hi:.2f} ml over the friction, bore and tube ranges; against two readings' "
         f"noise ({noise_pair:.2f} ml) that is {r_lo:.1f} (**{v_lo}**) to {r_hi:.1f} (**{v_hi}**).",
         (f"- Verdict: the bubble is clear in every family; the shortfall is {v_lo} at one end of the ranges and {v_hi} at the other, "
          "so a family cannot count on seeing it. The shortfall is demoted to supporting " if v_lo != v_hi else
          f"- Verdict: the bubble is clear in every family; the shortfall is {v_lo} over all the ranges. The shortfall is demoted to supporting ") +
         "evidence (LESSONS 58): the story relies only on the bubble Teo sees, and the help row on page 10 uses the bubble too.",
         ]
    return L
