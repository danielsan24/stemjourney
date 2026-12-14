"""FL-3 expected-result model: open-bottom printed divers in a capped plastic fizzy-drink bottle squeezed by hand
(Task D, 2026-11-26). Read by tools/expect.py; changes nothing in the CAD or booklet. vp_ml, cavity_ml and stem_area_mm2
are the CAD's numbers (Stage 2A, s2a-FL-3, 2026-11-27, cad/oracle.json); cad/fl_3.py feeds the same values into these
functions to write oracle.json.

Physics. A diver is solid PLA (volume Vp, density rho_pla) with an open-bottom cavity that holds an air bubble Va.
Take the plastic plus its bubble as the floating body (the water in the cavity is part of the surrounding water).
It is just neutral, fully under water, when rho_w * (Vp + Va) = rho_pla * Vp, i.e. Va_n = Vp (rho_pla - rho_w) / rho_w.
Trimmed in the jug, the diver floats with its stem out of the water; the "spare air" s is the stem volume above the
water: s = out_len * A_stem, and out_len for "n rings showing" is (n + 0.5) * pitch (the waterline between ring n and
ring n + 1, rings counted down from the tip). So the bubble at the surface is Va = Va_n + s.
A squeeze raises the pressure in the whole bottle by dP. Water hardly squashes; the bubble does (isothermal,
Boyle): Va' = Va * P0 / (P0 + dP). The diver sinks once Va' < Va_n, i.e. dP_sink = P0 * s / Va_n. At depth h the water
adds rho*g*h, so a diver that has started down keeps going; on release, a diver at the bottom rises only if its spare
air exceeds the depth's squash: P0 * s / Va_n > rho g h_bottom. The first-dive order in a slowly rising squeeze is the
order of dP_sink: the fewest rings showing dives first.
"""
import math

META = {
    "exp": "FL-3", "title": "The Diving Squeeze",
    "response": "the extra pressure (kPa) a hand squeeze must reach before each diver dives, for divers trimmed to show 1, 2 "
                "and 3 rings above the water; the first-dive order in a slow squeeze",
    "unit": "kPa (squeeze needed), ml (air in a diver), rings (count)",
    "booklet_says": "in a slow squeeze the diver showing 1 ring dives first, then 2 rings, then 3 rings (3 rings may need a "
                    "very hard two-hand squeeze); a diver full of water sinks and stays down; one with a big bubble will not "
                    "dive; on letting go the 1-3 ring divers rise again (spec §6, §13).",
}

INPUTS = {
    "vp_ml": {"value": 10.03, "unit": "ml", "note": "solid PLA volume of one diver from the CAD (cad/oracle.json vp_ml): body Ø18, 26 mm solid bottom with a Ø6 hole, Ø13 air space with a cone roof, 45° shoulder, Ø7 x 18 stem with 5 rings"},
    "cavity_ml": {"value": 3.44, "unit": "ml", "note": "air the air space holds above the solid bottom, from the CAD (cad/oracle.json cavity_full_ml); 5 ml of air (Try it 1) fills it and the rest bubbles out of the hole"},
    "stem_area_mm2": {"value": 35.79, "unit": "mm²", "note": "effective stem cross-section from the CAD: volume above the 3-ring waterline / its length (Ø7 stem, ring grooves and tip chamfer included; cad/oracle.json stem_area_eff_mm2)"},
    "pitch_mm": {"value": 3.0, "unit": "mm", "note": "ring spacing on the stem, rings counted down from the tip"},
    "p0_kpa": {"value": 101.3, "unit": "kPa", "note": "room air pressure"},
    "rho_w": {"value": 0.998, "unit": "g/ml", "note": "tap water at about 20 °C"},
    "depth_cm": {"value": 24.4, "unit": "cm", "note": "water depth in the named bottle (a 1.5 L fizzy-drink bottle, Ø88 body, 58 mm shoulder, 21 mm neck bore, 32 cm tall: the bottle figlib.py draws) filled to the fill rule: the water just where the bottle starts to narrow (fx-FL-3-5, K r5 #5)"},
    "head_ml": {"value": 220.0, "unit": "ml", "note": "air left at the top of the named bottle at that fill: the shoulder above the water (integrated from the drawn shoulder profile, 0.3 mm wall) plus 18 mm of the 21 mm neck below the cap (fx-FL-3-5, K r5 #5; was 30 ml at '2 cm below the neck', where three divers crowd)"},
}

ASSUMPTIONS = {
    "rho_pla": {"value": 1.24, "range": (1.21, 1.26), "unit": "g/ml", "source": "PLA density 1.24 g/cm³ (datasheet value); a 100 % infill print with a few voids reads lower: assumed, not measured"},
    "squeeze_rosa_kpa": {"value": 8.0, "range": (5.0, 11.0), "unit": "kPa", "source": "soft one-hand squeeze of a 1.5 L PET bottle: assumed, not measured"},
    "squeeze_68_kpa": {"value": 14.0, "range": (8.0, 20.0), "unit": "kPa", "source": "firm two-hand squeeze by a 6-8 child: assumed, not measured"},
    "squeeze_in_ml": {"value": 40.0, "range": (25.0, 60.0), "unit": "ml", "source": "how far a firm two-hand squeeze pushes the sides of a 1.5 L PET bottle in (volume): assumed, not measured"},
    "squeeze_912_kpa": {"value": 20.0, "range": (12.0, 30.0), "unit": "kPa", "source": "firm two-hand squeeze by a 9-12 child: assumed, not measured"},
    "trim_err_mm": {"value": 0.0, "range": (-0.5, 0.5), "unit": "mm", "source": "where the waterline sits between two rings after trimming, read by eye: assumed, not measured"},
    "temp_rise_k": {"value": 0.0, "range": (0.0, 2.0), "unit": "K", "source": "water warmed by hands over a session: assumed, not measured"},
}

NOISE = {
    "ring reading": {"sd": 0.5, "unit": "mm", "what": "a child judging where the waterline sits on the stem (rings 3 mm apart): assumed, not measured"},
    "dive call": {"sd": 0.8, "unit": "kPa", "what": "squeeze change during the moment a child takes to see which diver moved first in a slow squeeze: assumed, not measured"},
}


def va_n(p):
    """bubble (ml) that makes plastic + bubble exactly neutral, fully under water"""
    return p["vp_ml"] * (p["rho_pla"] - p["rho_w"]) / p["rho_w"]


def spare_ml(p, rings):
    out_mm = (rings + 0.5) * p["pitch_mm"] + p["trim_err_mm"]
    return max(0.0, out_mm) * p["stem_area_mm2"] / 1000.0


def air_ml(p, rings):
    """air in the diver at the surface when it shows this many rings"""
    return va_n(p) + spare_ml(p, rings)


def dp_sink(p, rings):
    """extra pressure (kPa) at which a diver with this trim starts to dive (near the surface)"""
    s = spare_ml(p, rings)
    # warming expands the bubble: an extra squeeze of P0 * dT/T
    warm = p["p0_kpa"] * p["temp_rise_k"] / 293.0 * air_ml(p, rings) / va_n(p)
    return p["p0_kpa"] * s / va_n(p) + warm


def dp_depth(p):
    return 0.0981 * p["depth_cm"] * p["rho_w"]          # kPa at the bottom


def rise_margin(p, rings):
    """kPa to spare on release with the diver on the bottom (positive: it comes back up)"""
    return p["p0_kpa"] * spare_ml(p, rings) / va_n(p) - dp_depth(p)


def squeeze_ml(p, dp):
    """ml the hand must push the bottle in to reach dp (air at the top squashed; water and bubbles neglected)"""
    return p["head_ml"] * dp / (p["p0_kpa"] + dp)


def rings_drop(p, dp, rings=3):
    """rings the stem sinks by under a gentle squeeze dp that does not yet make it dive"""
    va = air_ml(p, rings)
    lost = va - va * p["p0_kpa"] / (p["p0_kpa"] + dp)
    return lost * 1000.0 / p["stem_area_mm2"] / p["pitch_mm"]


RESULTS = {
    "va_n": ("air that makes a diver exactly neutral", va_n, "ml"),
    "air_1": ("air in a diver showing 1 ring", lambda p: air_ml(p, 1), "ml"),
    "air_3": ("air in a diver showing 3 rings", lambda p: air_ml(p, 3), "ml"),
    "dp_1": ("squeeze needed to dive, 1 ring showing", lambda p: dp_sink(p, 1), "kPa"),
    "dp_2": ("squeeze needed to dive, 2 rings showing", lambda p: dp_sink(p, 2), "kPa"),
    "dp_3": ("squeeze needed to dive, 3 rings showing", lambda p: dp_sink(p, 3), "kPa"),
    "gap_12": ("extra squeeze from the 1-ring dive to the 2-ring dive", lambda p: dp_sink(p, 2) - dp_sink(p, 1), "kPa"),
    "rise_1": ("rise margin on release from the bottom, 1 ring", lambda p: rise_margin(p, 1), "kPa"),
    "rise_0": ("rise margin on release from the bottom, waterline at the tip (0 rings)", lambda p: rise_margin(p, -0.5), "kPa"),
    "dp_bottom": ("extra pressure of the water at the bottom", dp_depth, "kPa"),
    "squeeze_ml_1": ("ml of squeeze to reach the 1-ring dive (head_ml of air at the top)", lambda p: squeeze_ml(p, dp_sink(p, 1)), "ml"),
    "squeeze_ml_2": ("ml of squeeze to reach the 2-ring dive (head_ml of air at the top)", lambda p: squeeze_ml(p, dp_sink(p, 2)), "ml"),
    "squeeze_ml_3": ("ml of squeeze to reach the 3-ring dive (head_ml of air at the top)", lambda p: squeeze_ml(p, dp_sink(p, 3)), "ml"),
    "drop_5kpa": ("rings a 3-ring diver sinks by under a gentle 5 kPa squeeze", lambda p: rings_drop(p, 5.0, 3), "rings"),
    "full_net": ("net pull down of a diver full of water (no air)", lambda p: p["vp_ml"] * (p["rho_pla"] - p["rho_w"]), "g"),
}


def extra(ex, p0, seed):
    sd_read = NOISE["ring reading"]["sd"]
    sd_call = NOISE["dive call"]["sd"]
    kpa_per_mm = p0["p0_kpa"] * p0["stem_area_mm2"] / 1000.0 / va_n(p0)
    trim_sd = sd_read * kpa_per_mm                       # kPa
    one = math.hypot(trim_sd, sd_call)
    # a race compares two divers in the same bottle at the same moment: both trims vary, the dive call is made once
    pair = math.sqrt(2 * trim_sd ** 2 + sd_call ** 2)
    L = ["## What a child can tell apart", "",
         "| comparison | effect | noise | ratio | verdict |", "|---|---|---|---|---|"]
    rows = [
        ("1 ring vs 2 rings: which dives first (race, neighbours, one run)", dp_sink(p0, 2) - dp_sink(p0, 1), pair, "kPa"),
        ("2 rings vs 3 rings: which dives first (race, neighbours, one run)", dp_sink(p0, 3) - dp_sink(p0, 2), pair, "kPa"),
        ("1 ring vs 2 rings, same order in three runs (9-12; call noise / sqrt 3)", dp_sink(p0, 2) - dp_sink(p0, 1), math.sqrt(2 * trim_sd ** 2 + sd_call ** 2 / 3), "kPa"),
        ("1 ring vs 3 rings (6-8 compare first and last)", dp_sink(p0, 3) - dp_sink(p0, 1), pair, "kPa"),
        ("3-ring diver dives under a firm 6-8 squeeze (14 kPa assumed)", p0["squeeze_68_kpa"] - dp_sink(p0, 3), math.hypot(one, 3.0), "kPa"),
        ("1-ring diver rises again from the bottom on release", rise_margin(p0, 1), trim_sd, "kPa"),
        ("full diver sinks in the jug (net pull down vs zero)", p0["vp_ml"] * (p0["rho_pla"] - p0["rho_w"]), 0.3, "g"),
        ("2-ring diver dives within a firm squeeze-in at the fill rule (ml pushed in, 40 ml assumed)", p0["squeeze_in_ml"] - squeeze_ml(p0, dp_sink(p0, 2)), 10.0, "ml"),
        ("gentle 5 kPa squeeze: 3-ring diver sits lower (rings)", rings_drop(p0, 5.0, 3), sd_read / p0["pitch_mm"] * math.sqrt(2), "rings"),
    ]
    for name, eff, noise, unit in rows:
        r, v = ex.observable(eff, noise)
        L.append(f"| {name} | {ex.fmt(eff)} {unit} | {ex.fmt(noise)} {unit} | {r:.1f} | {v} |")
    L += ["", f"Reading the rows. Each ring of the 7 mm stem holds about {p0['stem_area_mm2'] * p0['pitch_mm'] / 1000:.2f} ml of spare air, and with about {va_n(p0):.1f} ml of air "
          f"making the diver neutral, one ring costs about {dp_sink(p0, 2) - dp_sink(p0, 1):.1f} kPa of extra squeeze. A child's ring reading (about ±0.5 mm on each "
          f"diver) and the moment it takes to see which diver moved first add up to about {pair:.1f} kPa for a pair raced in the same "
          f"bottle, so neighbouring divers are told apart (ratio about {(dp_sink(p0, 2) - dp_sink(p0, 1)) / pair:.1f}, 'clear', and more so over three runs), and first "
          "against last even more clearly. Neighbours are the closest call in the episode: a trim more than half a ring off "
          "can swap two neighbours, which is why the booklet asks for the waterline in the middle between two rings and for "
          f"three runs (9-12). The 3-ring diver needs about {dp_sink(p0, 3):.0f} kPa: a firm two-hand squeeze "
          "by most 9-12 children, and not every 6-8 child (the booklet says it may need the hardest squeeze, or may not dive: "
          "the order still holds). Whether a 6-8 child's firm squeeze "
          "(assumed 8-20 kPa) reaches the 3-ring diver is 'not visible' either way: it may or may not dive, and the booklet says "
          "so. Signora Rosa's soft squeeze (assumed 5-11 kPa) is story only: the 1-ring diver needs the least squeeze of the "
          f"three (about {dp_sink(p0, 1):.0f} kPa), which is all the Story Return claims; the booklet never asks the child to measure a squeeze.",
          "",
          f"Fill rule and headspace (fx-FL-3-5, K r5 #5). Filled so the water is just where the named 1.5 L bottle starts to narrow, about {p0['head_ml']:.0f} ml of air stays "
          "at the top (the shoulder and the neck), and the three 18 mm bodies float in the full 88 mm width, apart. The air at the top "
          f"is squashed first: the 1-ring dive needs about {squeeze_ml(p0, dp_sink(p0, 1)):.0f} ml pushed in, the 2-ring dive about {squeeze_ml(p0, dp_sink(p0, 2)):.0f} ml "
          f"and the 3-ring dive about {squeeze_ml(p0, dp_sink(p0, 3)):.0f} ml, against an assumed 25-60 ml for a firm two-hand squeeze: the 1- and 2-ring dives stay "
          "reachable at this fill, the 3-ring dive is the hardest (as the booklet says). Filling higher, into the narrow shoulder, gives less air to squash "
          "but crowds the divers; so there is one rule, not two opposite fixes.",
          "",
          f"Coming back up. At the bottom of a {p0['depth_cm']:.0f} cm column the water adds about {dp_depth(p0):.1f} kPa, so a diver trimmed with only its tip "
          "showing (waterline above ring 1) may stay down after the squeeze ends: this is Teo's over-full case taken to its "
          "limit, and why the booklet trims to at least 1 ring. A diver full of water has no bubble and sinks at once in the "
          f"jug (about {p0['vp_ml'] * (p0['rho_pla'] - p0['rho_w']):.1f} g net pull down).",
          "",
          "Gentle squeeze. A 5 kPa squeeze that does not yet send the 3-ring diver down makes it sit about one ring lower "
          f"(model: {rings_drop(p0, 5.0, 3):.1f} rings), which a child sees by eye: Teo's after-the-test noticing (with the Looker) that the squeeze makes "
          "the diver take up less room. It needs the water surface where the stem can be seen (bottle filled to where it "
          "starts to narrow: the stems stand in the clear body); it is supporting evidence, the race order is the main evidence.",
          "",
          "Effect size modelled, not bench-tested. All assumptions are assumed, not measured."]
    return L
