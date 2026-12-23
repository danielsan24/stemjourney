"""FL+3 expected-result model: how many beetles each boat carries before water comes over its rim.
Read by tools/expect.py and by cad/fl_plus_3.py, which asserts that INPUTS equal the CAD solids. Standard library only.

A floating boat pushes aside water of its own total mass: draft d = (boat + beetles) / (outline area x water density).
Freeboard = rim height - draft - the tilt at the edge that dips more (small-angle, metacentric height): lengthwise, when the top
layer is not full and the load lies off the middle, or sideways, when the load lies off the middle (matters for the narrow boat).
Water comes over when the freeboard falls below -bulge: the water surface stands a little above a dry plastic rim before
it runs in (surface tension), less when a hand makes ripples. "Carried" is the last number that still floats.
"""
import math

META = {
    "exp": "FL+3", "title": "Beetle Boats",
    "response": "number of beetles a boat carries before it sinks (the one that sinks it does not count)", "unit": "beetles",
    "booklet_says": "The pointed boat carries about 4 to 8 beetles, the round boat about 7 to 12, usually about 3 more.",
}
INPUTS = {   # from the CAD (asserted by cad/fl_plus_3.py)
    "area_round": {"value": 4139.6, "unit": "mm2", "note": "outline of the round boat"},
    "area_pointed": {"value": 2733.1, "unit": "mm2", "note": "outline of the pointed boat"},
    "ix_round": {"value": 1.36368e6, "unit": "mm4", "note": "second moment of the outline, lengthwise tilt"},
    "ix_pointed": {"value": 1.51896e6, "unit": "mm4", "note": "second moment of the outline, lengthwise tilt"},
    "iy_round": {"value": 1.36368e6, "unit": "mm4", "note": "second moment of the outline, sideways tilt"},
    "iy_pointed": {"value": 2.37401e5, "unit": "mm4", "note": "second moment of the outline, sideways tilt"},
    "edge_round": {"value": 36.3, "unit": "mm", "note": "centre to rim"},
    "edge_pointed": {"value": 51.6, "unit": "mm", "note": "centre to tip"},
    "side_round": {"value": 36.3, "unit": "mm", "note": "centre to rim"},
    "side_pointed": {"value": 18.5, "unit": "mm", "note": "centre to the long side"},
    "off_round": {"value": 18.6, "unit": "mm", "note": "centre of a beetle to the boat's centre, 3 in a layer"},
    "off_pointed": {"value": 16.1, "unit": "mm", "note": "centre of a beetle to the boat's centre, 2 in a layer"},
    "vol_round": {"value": 7955.3, "unit": "mm3", "note": "plastic in the round boat"},
    "vol_pointed": {"value": 7739.1, "unit": "mm3", "note": "plastic in the pointed boat"},
    "vol_beetle": {"value": 3084.8, "unit": "mm3", "note": "plastic in one beetle"},
    "rim": {"value": 12.0, "unit": "mm", "note": "outside height of both boats"},
    "beetle_t": {"value": 4.0, "unit": "mm", "note": "beetle thickness"},
    "floor": {"value": 1.5, "unit": "mm", "note": "mean floor thickness"},
}
ASSUMPTIONS = {
    "density": {"value": 1.22, "range": (1.17, 1.24), "unit": "g/cm3",
                "source": "PLA is 1.24; a 100 % print is a little lighter: assumed, not measured"},
    "bulge": {"value": 1.2, "range": (0.0, 2.7), "unit": "mm",
              "source": "water above the rim before it runs in: 0 with ripples; still water on a dry plastic rim at most about "
                        "2 x 2.7 mm x sin(contact angle / 2), about 3 mm: assumed, not measured"},
    "slip": {"value": 0.5, "range": (0.0, 1.5), "unit": "mm",
             "source": "whole load off the middle: the walls hold the first layer within 0.5 mm, upper layers lie by hand: assumed, not measured"},
}
NOISE = {"one beetle more or less from try to try": {"sd": 0.7, "unit": "beetles", "what": "ripples, uneven placing: assumed, not measured"}}


def freeboard(p, boat, n):
    """(draft, tilt at the edge that dips more, freeboard) in mm with n beetles aboard."""
    per = 3 if boat == "round" else 2
    A, Ix = p["area_" + boat], p["ix_" + boat]
    mb = p["vol_beetle"] * p["density"] / 1000; m0 = p["vol_" + boat] * p["density"] / 1000
    m = m0 + n * mb; d = m * 1000 / A
    zs = sum(p["floor"] + p["beetle_t"] * (i // per + 0.5) for i in range(n)) * mb + m0 * p["rim"] * 0.3
    gm = d / 2 + Ix / (m * 1000) - zs / m
    moment = (mb * p["off_" + boat] if n % per else 0.0) + n * mb * p["slip"]
    tilt = moment / (m * gm) * p["edge_" + boat]
    gm_side = d / 2 + p["iy_" + boat] / (m * 1000) - zs / m                # the whole load lies `slip` to one side instead
    side = n * mb * p["slip"] / (m * gm_side) * p["side_" + boat] if gm_side > 0 else p["rim"]
    tilt = max(tilt, side)
    return d, tilt, p["rim"] - d - tilt


def carried(p, boat):
    n = 0
    while n < 30 and freeboard(p, boat, n + 1)[2] > -p["bulge"]:
        n += 1
    return n


RESULTS = {
    "pointed": ("pointed boat: beetles carried", lambda p: carried(p, "pointed"), "beetles"),
    "round": ("round boat: beetles carried", lambda p: carried(p, "round"), "beetles"),
    "diff": ("round - pointed", lambda p: carried(p, "round") - carried(p, "pointed"), "beetles"),
}


def extra(ex, p0, seed):
    sd = list(NOISE.values())[0]["sd"] * math.sqrt(2)
    rows = []
    for den in ASSUMPTIONS["density"]["range"]:
        for b in ASSUMPTIONS["bulge"]["range"]:
            for s in ASSUMPTIONS["slip"]["range"]:
                q = dict(p0, density=den, bulge=b, slip=s)
                rows.append((carried(q, "round") - carried(q, "pointed"), carried(q, "pointed"), carried(q, "round"), den, b, s))
    w = min(rows); eff = RESULTS["diff"][1](p0)
    L = ["## What the child can see", "", "| case | pointed | round | difference | ratio to noise | verdict |", "|---|---|---|---|---|---|"]
    for tag, e, a, c in (("nominal", eff, carried(p0, "pointed"), carried(p0, "round")), ("worst corner", w[0], w[1], w[2])):
        r, v = ex.observable(e, sd)
        L.append(f"| {tag} | {a} | {c} | {e} | {r:.1f} | {v} |")
    L += ["", f"Over all corners of the ranges: pointed {min(r[1] for r in rows)} to {max(r[1] for r in rows)}, round "
          f"{min(r[2] for r in rows)} to {max(r[2] for r in rows)} beetles.", "",
          "Bowl size and water depth do not change the count once the boat floats free. "
          "The effect is modelled, not bench-tested."]
    return L
