#!/usr/bin/env python3
"""BI-3 Yeast Breathes: the bridge (one part, printed six times), build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-302, Kitchen Lab 4 Kids and
K5 Learning yeast activities, read for understanding only): no geometry, text or images copied. No outside dimension.
Run:  .venv/bin/python experiments/BI-3/cad/bi_3.py [--no-export]

Frame (= print frame): bar flat on the bed, z = 0; leg up. x along the bar, y across it, the tube axis is x = y = 0 and
the leg is open towards +y (the tube is pressed in from +y).
- Bar BAR_L x BAR_W x BAR_T. It lies across a pot's rim.
- Leg, hollow and open along its whole front. Lower COLLAR_H: a wide channel for the taped film collar on the tube.
  Above it the grip: a round channel with a narrow mouth (the tube is pressed past two lips) and three low bumps, left,
  right, left, so that the tube makes a slight wave and stays. Never a closed ring: nothing can seal the tube.
- Water line: a raised ridge round the leg, LINE_UP from the leg's tip.
Use: LEG DOWN on a water pot (turned over: use z = -print z), the tube's end TUBE_PEEK past the tip, water to the line.
LEG UP on a yeast pot, on top of the film lid, bar ends taped to the pot.
"""
import json
import math
import os
import sys

from build123d import (Axis, Box, Circle, Cylinder, Plane, Polygon, Pos, Rectangle, Rot, Vector, chamfer, extrude, fillet)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
EXP = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---- bought objects (household ranges, not measured)
TUBE_D = (5.0, 6.0)      # soft flexible tubing, outside, smallest and largest allowed
TUBE_WALL = 1.0          # usual wall (assumed); 1.5 is the thickest checked
TUBE_WALL_MAX = 1.5
TUBE_L = 300.0           # one piece of tubing
TUBE_IN_POT = 20.0       # the tube reaches 2 cm through the film lid
POT_D = (60.0, 90.0)     # yoghurt pot, across the top
POT_H = 70.0             # shortest pot allowed
POT_RIM = 3.0            # rim bead + wall, each side (assumed)
COLLAR_D = 10.0          # film gathered round the tube + 3 turns of tape (6 + film + tape, assumed, largest)
BOWL = (280.0, 200.0)    # washing-up bowl, flat bottom
BAR_TURN = 27.0          # degrees: every bar lies a little slantwise to the row of pots, so that no two bars meet
BAR_TURN_WIDE = 45.0     # the widest pots (90 mm): turned further, so that the bars stay inside a 28 cm bowl
# ---- bar
BAR_L, BAR_W, BAR_T = 110.0, 22.0, 3.0   # BAR_L: 10 mm past the rim of the widest pot at each end
BAR_Y0 = -13.0           # back edge of the bar (the tube axis is 2 mm forward of the bar's middle: stronger back strip)
BAR_END_W = 17.0         # the bar narrows to this at its ends (lighter; still wide enough for a piece of tape)
BAR_WIDE = 18.0          # half length of the full-width middle
BAR_R = 4.0              # corner radius
BED_CH, BED_CH_IN = 0.6, 0.5   # height, depth (40 degrees from vertical); first-layer chamfer, also the edge that lies on the film: no sharp edge
TOP_CH = 0.6
# ---- leg
LEG_L = 40.0             # bar face to tip
WALL = 2.0               # leg wall (load-bearing >= 1.6)
LEG_FRONT = 5.0          # front face of the leg, y
FOOT = 2.0               # widening where the leg meets the bar (spreads the load over the layers)
TAPER = 40.0             # degrees from vertical: every sloped ceiling prints without support
# ---- fit 1, free: the film collar in the wide channel
COLLAR_CLEAR = 1.0       # on the diameter (film and tape are uneven)
COLLAR_W = COLLAR_D + COLLAR_CLEAR
COLLAR_H = 20.0          # height of the wide channel from the bed (tape up to 19 mm wide)
# ---- fit 2, location: the tube in the round grip channel
BORE_CLEAR = 0.30        # on the largest tube: 6.3 mm, the tube is not squashed by the channel itself
BORE_D = TUBE_D[1] + BORE_CLEAR
# ---- fit 3, snap (the soft tube gives, the leg does not): the mouth
MOUTH_W = 4.4            # 0.6 under the smallest tube, 1.6 under the largest
MOUTH_FLAT = 0.6         # straight part of the lips
MOUTH_LEAD = 7.6         # width of the 45 degree lead-in at the front face
# ---- fit 4, grip: three bumps
BUMP_H = 0.9
BUMP_Z = (26.5, 32.5, 38.5)   # left, right, left (centres)
BUMP_FLAT = 0.8
BUMP_RUN = 1.1           # flank run for BUMP_H: 39 degrees from vertical
# ---- water line
LINE_UP = 5.0            # from the tip to the middle of the ridge
TUBE_PEEK = 5.0          # tube end past the tip ("just peeks out")
LINE_H, LINE_RUN, LINE_FLAT = 1.0, 1.2, 0.6   # ridge height, flank run, flat
TIP_CH = 0.5
Z_TIP = BAR_T + LEG_L
Z_LINE = Z_TIP - LINE_UP
TOL = 0.15               # printer tolerance checked on every wall face
FAR = 30.0


def u_shape(half):
    """channel outline: half circle behind the tube axis, straight and open towards +y."""
    return Circle(half) + Pos(0, FAR / 2) * Rectangle(2 * half, FAR)


def slab(sketch, z0, h, taper=0.0):
    return Pos(0, 0, z0) * extrude(sketch, h, taper=taper)


def front_cut(y):
    return Pos(0, y + FAR, Z_TIP / 2) * Box(4 * FAR, 2 * FAR, 4 * Z_TIP)


def leg_outer():
    up, low = BORE_D / 2 + WALL, COLLAR_W / 2 + WALL
    rise = (low - up) / math.tan(math.radians(TAPER))
    s = slab(u_shape(low), 0, COLLAR_H) + slab(u_shape(low), COLLAR_H, rise, TAPER)
    s += slab(u_shape(up), 0, Z_TIP - TIP_CH) + slab(u_shape(up), Z_TIP - TIP_CH, TIP_CH, 45.0)
    s += slab(u_shape(low + FOOT), BAR_T, FOOT, 45.0)
    z = Z_LINE - LINE_FLAT / 2
    ang = math.degrees(math.atan(LINE_H / LINE_RUN))
    s += slab(u_shape(up), z - LINE_RUN, LINE_RUN, -ang) + slab(u_shape(up + LINE_H), z, LINE_FLAT)
    s += slab(u_shape(up + LINE_H), z + LINE_FLAT, LINE_RUN, ang)
    return s - front_cut(LEG_FRONT)


def channel():
    """everything that is cut: collar channel, its sloped ceiling, bore, mouth, lead-in (minus the bumps)."""
    r, m, c = BORE_D / 2, MOUTH_W / 2, COLLAR_W / 2
    t = math.tan(math.radians(TAPER))
    cut = slab(u_shape(c), -1.0, COLLAR_H + 1.0) + slab(u_shape(c), COLLAR_H, (c - r) / t, TAPER)
    y_lip = math.sqrt(r * r - m * m)
    h_lip = (c - m) / t          # under the lips the slope runs on until the mouth width: no flat ceiling
    wedge = Plane.XZ * Polygon((-c, COLLAR_H), (c, COLLAR_H), (m, COLLAR_H + h_lip), (-m, COLLAR_H + h_lip), align=None)
    wedge = extrude(wedge, -FAR)                                    # towards +y from y = 0
    cut += wedge - Pos(0, 0, 0) * Box(2 * FAR, 2 * y_lip, 4 * Z_TIP)
    grip_h = Z_TIP + 1.0 - COLLAR_H
    cut += Pos(0, 0, COLLAR_H + grip_h / 2) * Cylinder(r, grip_h)
    cut += Pos(0, FAR / 2, COLLAR_H + grip_h / 2) * Box(MOUTH_W, FAR, grip_h)
    y1, run = y_lip + MOUTH_FLAT, (MOUTH_LEAD - MOUTH_W) / 2
    lead = Polygon((-m, y1), (m, y1), (m + run, y1 + run), (m + run, FAR), (-m - run, FAR), (-m - run, y1 + run), align=None)
    cut += slab(lead, COLLAR_H, grip_h)
    for i, z in enumerate(BUMP_Z):                                  # bumps stay solid: take them out of the cutter
        s = -1 if i % 2 == 0 else 1
        x0, x1 = s * (r + 1.0), s * (r - BUMP_H)
        h, f = BUMP_FLAT / 2, BUMP_RUN * (1.0 + BUMP_H) / BUMP_H
        prof = Plane.XZ * Polygon((x0, z - h - f), (x1, z - h), (x1, z + h), (x0, z + h + f), align=None)
        b = extrude(prof, FAR / 2, both=True)
        cut -= b & (Pos(0, y_lip - FAR / 2, z) * Box(2 * FAR, FAR, FAR))
    cut += slab(Circle(r + TIP_CH), Z_TIP, 1.0) + slab(Circle(r), Z_TIP - TIP_CH, TIP_CH, -45.0)   # tip: no sharp edge on the tube
    return cut


def bridge():
    y_mid = BAR_Y0 + BAR_W / 2
    ln, w, e = BAR_L / 2, BAR_W / 2, BAR_END_W / 2
    q = [(-ln, -e), (-BAR_WIDE, -w), (BAR_WIDE, -w), (ln, -e), (ln, e), (BAR_WIDE, w), (-BAR_WIDE, w), (-ln, e)]
    out = Polygon(*q, align=None)
    out = fillet([v for v in out.vertices() if abs(v.X) > BAR_WIDE + 1], BAR_R)
    ang = math.degrees(math.atan(BED_CH_IN / BED_CH))
    low = Plane.XY.offset(BED_CH) * out
    bar = extrude(low, -BED_CH, taper=ang) + Pos(0, 0, BED_CH) * extrude(out, BAR_T - BED_CH)
    bar = Pos(0, y_mid, 0) * bar
    bar = chamfer(bar.edges().group_by(Axis.Z)[-1], TOP_CH)
    p = bar + leg_outer()
    p -= channel()
    p -= slab(u_shape(COLLAR_W / 2 + BED_CH_IN), 0, BED_CH, math.degrees(math.atan(BED_CH_IN / BED_CH)))      # bed-face chamfer round the channel
    return p.solids().sort_by(lambda s: s.volume)[-1] if len(p.solids()) == 1 else p


# ------------------------------------------------------------------ checks
def tube_fit(d, wall, tol):
    """tol > 0: printed walls grow by tol on every face (tight channel); tol < 0: channel wider."""
    mouth, bore = MOUTH_W - 2 * tol, BORE_D - 2 * tol
    one = bore - BUMP_H                       # free width beside one bump
    wave = d - (bore - 2 * BUMP_H)            # sideways wave between a left and a right bump
    squash_in = max(0.0, d - min(bore, one))  # what the fitted tube can be squashed at most, the rest is wave
    return {"mouth_squash_mm": round(d - mouth, 2), "bore_clear_mm": round(bore - d, 2), "wave_mm": round(wave, 2),
            "squash_seated_mm": round(squash_in, 2), "open_inside_mm": round(d - 2 * wall - squash_in, 2)}


def pots_layout(d, deg=BAR_TURN):
    """six touching pots, 3 pairs (yeast pot behind its water pot), bars turned deg: gap between the bars, outer size."""
    from shapely.geometry import box
    from shapely import affinity
    bars = []
    for i in range(3):
        for j in range(2):
            b = box(-BAR_L / 2, BAR_Y0, BAR_L / 2, BAR_Y0 + BAR_W)     # full width to the ends: on the safe side
            b = affinity.rotate(b, deg, origin=(0, 0))
            bars.append(affinity.translate(b, (i - 1) * d, (j - 0.5) * d))
    gap = min(a.distance(b) for k, a in enumerate(bars) for b in bars[k + 1:])
    from shapely.ops import unary_union
    x0, y0, x1, y1 = unary_union(bars).bounds
    return gap, (max(x1 - x0, 3 * d), max(y1 - y0, 2 * d))


def tube_path(pitch):
    """tube from inside the yeast pot, up the leg, half a circle, down to 5 mm past the tip of the other leg."""
    return TUBE_IN_POT + Z_TIP + math.pi * pitch / 2 + Z_TIP + LEG_L + TUBE_PEEK


def assembly_checks(p):
    res = {}
    bb = p.bounding_box()
    res["bbox_mm"] = [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)]
    assert len(p.solids()) == 1 and p.is_valid
    assert abs(bb.min.Z) < 1e-6 and abs(bb.max.Z - Z_TIP) < 1e-3
    ins = lambda x, y, z: p.is_inside(Vector(x, y, z))
    # 1. channel on the solid: open along the whole leg and the whole front, so the tube can never be closed in
    for k in range(0, int(Z_TIP) + 1):
        z = min(k + 0.01, Z_TIP - 0.01)
        for y in (0.0, 2.5, 4.9, 8.0):
            assert not ins(0, y, z), ("channel blocked", y, z)
    res["channel"] = "open through the bar, the leg and the whole front side (checked every 1 mm on the solid): no part closes the tube"
    # 2. widths measured on the solid
    def width(y, z):
        o = []
        for s in (-1, 1):
            x = 0.0
            while x < 12 and not ins(s * x, y, z):
                x += 0.02
            o.append(x)
        return o
    wm = width(math.sqrt((BORE_D / 2) ** 2 - (MOUTH_W / 2) ** 2) + MOUTH_FLAT / 2, 35.5)
    wb, wc = width(0, 29.5), width(0, 10.0)
    res["measured_mm"] = {"mouth": round(sum(wm), 2), "bore": round(sum(wb), 2), "collar_channel": round(sum(wc), 2),
                          "beside_bumps": [round(sum(width(0, z)), 2) for z in BUMP_Z]}
    assert abs(sum(wm) - MOUTH_W) < 0.06 and abs(sum(wb) - BORE_D) < 0.06 and abs(sum(wc) - COLLAR_W) < 0.06
    for w in res["measured_mm"]["beside_bumps"]:
        assert abs(w - (BORE_D - BUMP_H)) < 0.06
    # 3. tube fit for both tube sizes, both walls, at -0.15 / 0 / +0.15 mm on every wall face
    res["tube_fit"] = {}
    for d in TUBE_D:
        for tol in (-TOL, 0.0, TOL):
            f = tube_fit(d, TUBE_WALL, tol)
            res["tube_fit"][f"{d:.0f} mm, {tol:+.2f}"] = f
            assert f["mouth_squash_mm"] >= 0.25, f             # needs a push past the lips: it cannot fall out
            assert f["mouth_squash_mm"] <= 0.35 * d, f
            assert f["bore_clear_mm"] >= -1e-6, f              # the channel itself never squeezes the tube
            assert f["wave_mm"] >= 0.15, f                     # held at every tolerance
            assert tube_fit(d, TUBE_WALL_MAX, tol)["open_inside_mm"] >= 1.2, "tube pinched"
            assert f["open_inside_mm"] >= 2.0, f
    assert COLLAR_W - 2 * TOL - COLLAR_D >= 0.5
    # push-in force (ring squashed between two lines, soft tubing E 5 to 10 MPa assumed, 8 mm pressed in at a time)
    def push(d, e, tol):
        r = (d - TUBE_WALL) / 2
        return e * TUBE_WALL ** 3 / (12 * 0.149 * r ** 3) * tube_fit(d, TUBE_WALL, tol)["mouth_squash_mm"] * 8.0   # ok (ring formula)
    res["push_in_N"] = [round(push(TUBE_D[0], 5, 0), 1), round(push(TUBE_D[1], 10, TOL), 1)]
    assert res["push_in_N"][1] < 15
    # 4. pots: the bar lies on every rim, the leg hangs free, nothing touches the floor
    for d in POT_D:
        reach = math.sqrt((d / 2) ** 2 - max(abs(BAR_Y0), BAR_Y0 + BAR_W) ** 2)
        assert BAR_L / 2 - d / 2 >= 8.0 and BAR_L / 2 > reach
    leg_r = max(COLLAR_W / 2 + WALL + FOOT, LEG_FRONT)
    res["leg_to_pot_wall_mm"] = round(POT_D[0] / 2 - POT_RIM - leg_r, 1)
    assert res["leg_to_pot_wall_mm"] > 10
    res["tube_end_above_floor_mm"] = POT_H - POT_RIM - LEG_L - TUBE_PEEK
    assert res["tube_end_above_floor_mm"] >= 15
    res["tube_end_under_water_mm"] = LINE_UP + TUBE_PEEK
    assert res["tube_end_under_water_mm"] == 10.0
    res["back_pressure_Pa"] = round(1000 * 9.81 * (LINE_UP + TUBE_PEEK) / 1000)
    res["water_line_below_rim_mm"] = LEG_L - LINE_UP
    # ridge on the solid
    assert ins(0, -(BORE_D / 2 + WALL + LINE_H - 0.2), Z_LINE) and not ins(0, -(BORE_D / 2 + WALL + LINE_H - 0.2), Z_LINE - 3)
    # 5. seeing the line and the tube end from above: over the pot's rim, under the bar's front edge
    eye = {}
    for d in POT_D:
        lo = math.degrees(math.atan((LEG_L - LINE_UP) / (d / 2 - POT_RIM - LEG_FRONT)))
        hi = math.degrees(math.atan((LEG_L - LINE_UP) / (BAR_Y0 + BAR_W - LEG_FRONT)))
        eye[f"{d:.0f}"] = [round(lo), round(hi)]
        assert lo < 70 < hi
    res["line_visible_deg_down"] = eye
    # 6. six touching pots in the bowl: bars turned BAR_TURN do not meet (straight bars would)
    res["pots"] = {}
    for d in (60.0, 75.0, 90.0):
        turn = BAR_TURN_WIDE if d > 80 else BAR_TURN
        gap, size = pots_layout(d, turn)
        gap0, _ = pots_layout(d, 0.0)
        res["pots"][f"{d:.0f}"] = {"turn_deg": turn, "bar_gap_turned_mm": round(gap, 1), "bar_gap_straight_mm": round(gap0, 1), "outer_mm": [round(v) for v in size],
                                   "tube_needed_mm": round(tube_path(d))}
        assert gap >= 4.0 and size[0] <= BOWL[0] and size[1] <= BOWL[1], (d, gap, size)
        assert tube_path(d) <= TUBE_L, (d, tube_path(d))
        assert d / 2 >= 5 * TUBE_D[1] - 1e-6        # bend radius: no kink
    # posed solids: leg down beside leg up at the tightest pitch
    up = Rot(0, 0, BAR_TURN) * p
    down = Pos(0, POT_D[0], 0) * Rot(0, 0, BAR_TURN) * (Rot(0, 180, 0) * p)
    side = Pos(POT_D[0], 0, 0) * Rot(0, 0, BAR_TURN) * p
    for a, b in ((up, down), (up, side), (side, down)):
        inter = a & b
        v = 0.0 if inter is None else getattr(inter, "volume", 0.0)
        assert v < 1.0, ("bridges meet", v)
    res["posed"] = "three neighbouring bridges at 60 mm pitch, turned 27 degrees, leg up and leg down: no intersection"
    # 7. strength (10 N finger push, PLA 50 MPa along layers, 20 MPa across layers assumed)
    strip = -BAR_Y0 - COLLAR_W / 2
    bar_mpa = 10 * POT_D[1] / 4 / (strip * BAR_T ** 2 / 6)
    leg_w = COLLAR_W + 2 * WALL
    z_leg = 2 * WALL * leg_w ** 2 / 6                 # two side walls only (lower bound)
    leg_mpa = 10 * LEG_L / z_leg
    res["stress_MPa"] = {"bar_middle": round(bar_mpa, 1), "leg_foot": round(leg_mpa, 1)}
    assert bar_mpa < 25 and leg_mpa < 8 and strip >= 7
    # 8. loads and retention (model estimate, not bench-tested)
    g = 9.81 / 1000
    h_top = POT_H + Z_TIP
    yeast_g = 8 + 30 + 6 + p.volume / 1000 * 1.24      # empty pot, mix, tube + lid, bridge
    r_base = 22.0                                      # foot of a 60 mm pot (assumed)
    res["tip_push_yeast_pot_N"] = round(yeast_g * g * r_base / h_top, 2)
    water_g = 8 + math.pi * (POT_D[0] / 2 - 4) ** 2 * (POT_H - LEG_L + LINE_UP - 3) / 1000 + 10
    res["tip_push_water_pot_N"] = round(water_g * g * r_base / (POT_H + BAR_T), 2)
    ei = 5.0 * math.pi / 64 * (TUBE_D[1] ** 4 - (TUBE_D[1] - 2 * TUBE_WALL) ** 4)
    res["tube_spring_Nmm"] = [round(ei / (d / 2), 1) for d in POT_D[::-1]]
    res["bridge_holds_itself_Nmm"] = round(p.volume / 1000 * 1.24 * g * (BAR_W / 2 - 2), 1)
    res["retention"] = ("leg down: the leg hangs 40 mm inside the pot, so it cannot slide off; a springy tube can tilt the untaped bar "
                        "(tube spring larger than the bar's own weight moment), so tape on both bar ends. Leg up: tape on both bar ends. "
                        "Tube: pressed past the lips, bumps stop it sliding.")
    res["solid_g"] = round(p.volume / 1000 * 1.24, 1)
    return res


def results():
    """numbers for What to expect: model.py over 2000 simulated homes, rounded as the booklet prints them."""
    import random
    sys.path.insert(0, EXP)
    import model as M
    p0 = {k: v["value"] for d in (M.INPUTS, M.ASSUMPTIONS) for k, v in d.items()}
    rng = random.Random(3)
    out = {k: [] for k in M.RESULTS}
    for _ in range(2000):
        p = dict(p0, **{k: rng.uniform(*v["range"]) for k, v in M.ASSUMPTIONS.items()})
        for k, (_, f, _u) in M.RESULTS.items():
            out[k].append(f(p))
    q = lambda k, x: round(sorted(out[k])[int(x * 1999)], 1)
    return {k: {"p05": q(k, .05), "p50": q(k, .5), "p95": q(k, .95)} for k in out}


def print_estimate():
    """grams and hours of the last tools/cad_check.py run (run this file again after it)."""
    f = os.path.join(HERE, "check_mesh.json")
    if not os.path.exists(f):
        return {}
    S, n = json.load(open(f))["summary"], 6
    return {"printed_g_estimate": S["total_grams"], "printed_h_estimate": S["total_hours"], "plates_220": S["plates"],
            "g_each": round(S["total_grams"] / n, 1), "h_each": round((S["total_hours"] - 0.15 * S["plates"]) / n, 2),
            "g_ages_6_8": round(S["total_grams"] / n * 4)}


def oracle(chk):
    r = results()
    lo = min(r["b_20"]["p05"], r["b_25"]["p05"]); hi = max(r["b_20"]["p95"], r["b_25"]["p95"])
    n5 = lambda v: int(round(v / 5.0) * 5)
    n10 = lambda v: int(round(v / 10.0) * 10)
    return {"warm_water": 100, "fill": 10, "first_wait": 20,
            "early_hi": n5(r["a_early"]["p95"]), "b_lo": n5(lo), "b_hi": n10(hi),
            "model_percentiles": r,
            "fills_per_pot": 3, "tube_end_under_water_mm": chk["tube_end_under_water_mm"],
            "water_line_to_tip_mm": LINE_UP, "tube_peeks_out_mm": TUBE_PEEK, "water_line_below_rim_mm": chk["water_line_below_rim_mm"],
            "back_pressure_Pa": chk["back_pressure_Pa"],
            **print_estimate(),
            "bar_length_mm": BAR_L, "leg_length_mm": LEG_L, "bridge_mm": chk["bbox_mm"],
            "tube_needed_mm": {k: v["tube_needed_mm"] for k, v in chk["pots"].items()},
            "eye_for_water_line": {"above_rim_cm": 30, "back_from_leg_cm": 11, "degrees_down": 70, "side": "the leg's open side",
                                   "sees": "the line on the leg and the tube end, over the pot's rim and past the bar's edge, for pots 6 to 9 cm"},
            "profile_bubbles": {"pot_A": ["a few", "hardly any"], "pot_B": ["a few", "many"], "pot_C": ["a few", "hardly any"]},
            "note": "Bubble counts come from experiments/BI-3/model.py (5th to 95th percentile of 2000 simulated homes, rounded); amounts and times are the booklet's procedure. Modelled, not bench-tested."}


def features():
    up = BORE_D / 2 + WALL
    P = [("tip_centre", (0, 0, Z_TIP), "leg tip, middle of the channel; the tube end is 5 mm further (z 48)"),
         ("tube_end_leg_down", (0, 0, Z_TIP + TUBE_PEEK), "end of the tube when the bridge is used leg down (10 mm under the water line)"),
         ("water_line_back", (0, -(up + LINE_H), Z_LINE), "raised ridge, back of the leg"),
         ("water_line_left", (-(up + LINE_H), 0, Z_LINE), "raised ridge, -x side of the leg"),
         ("water_line_right", (up + LINE_H, 0, Z_LINE), "raised ridge, +x side of the leg"),
         ("water_line_front_left", (-(up + LINE_H), LEG_FRONT, Z_LINE), "end of the ridge at the leg's open front, -x side"),
         ("water_line_front_right", (up + LINE_H, LEG_FRONT, Z_LINE), "end of the ridge at the leg's open front, +x side"),
         ("mouth_grip", (0, LEG_FRONT, (COLLAR_H + Z_TIP) / 2), "open front of the grip: the tube is pressed in here, towards -y"),
         ("collar_channel", (0, LEG_FRONT, COLLAR_H / 2 + BAR_T / 2), "open front of the wide channel: room for the taped film collar"),
         ("leg_foot_back", (0, -(COLLAR_W / 2 + WALL + FOOT), BAR_T), "foot of the leg on the bar, back"),
         ("bar_end_left", (-BAR_L / 2, BAR_Y0 + BAR_W / 2, BAR_T), "bar end, tape goes here"),
         ("bar_end_right", (BAR_L / 2, BAR_Y0 + BAR_W / 2, BAR_T), "bar end, tape goes here"),
         ("slot_bar_front", (0, BAR_Y0 + BAR_W, BAR_T / 2), "open slot in the bar's front edge: slides round the tube from the side"),
         ("bar_flat_face", (-BAR_L / 4, BAR_Y0 + BAR_W / 2, 0), "flat face (bed face): on the film lid when the leg is up, on top when the leg is down")]
    F = [{"part": "bridge", "feature": n, "xyz": [round(c, 2) for c in q], "face": t} for n, q, t in P]
    F.append({"part": "note", "feature": "frame", "xyz": [0, 0, 0],
              "face": "print frame: bar on z = 0, leg up +z, tube axis x = y = 0, leg open towards +y. Leg down = turned half round the y axis: (x, y, z) -> (-x, y, -z), left and right change places. "
                      "In the bowl every bar is turned about 27 degrees to the row of pots (BAR_TURN), all the same way"})
    F.append({"part": "note", "feature": "eye_for_water_line", "xyz": [0, 110, -300],
              "face": "leg-down bridge, print coordinates (z negative = above the rim): the eye 30 cm above the rim, 11 cm in front of the leg's open side"})
    return F


def feature_checks(p, F):
    """every label point lies on the solid's surface (or on the open channel / tube axis it names)."""
    free = {"tip_centre", "tube_end_leg_down", "mouth_grip", "collar_channel", "slot_bar_front"}
    from build123d import Vertex
    for f in F:
        if f["part"] != "bridge":
            continue
        d = p.distance_to(Vertex(*f["xyz"]))
        assert (d > 1.0) if f["feature"] in free else (d < 0.9), (f["feature"], d)   # corner points sit off the chamfer


SETTINGS = {"layer_mm": 0.2, "wall_loops": 3, "top_shell_layers": 5, "bottom_shell_layers": 4, "sparse_infill_pct": 15,
            "brim": False, "supports": False, "filament": "PLA, any colour"}


def parts_json(chk):
    return [{"id": "bridge", "name": "bridge", "qty": 6, "qty_6_8": 4, "bbox_mm": chk["bbox_mm"], "min_wall_mm": WALL,
             "role": "holds the tube: leg down on a water pot, leg up on a yeast pot", "load_path": True, "small": False,
             "marks": [f"water line: ridge {LINE_H:.0f} mm proud round the back and sides of the leg, {LINE_UP:.0f} mm from the tip"],
             "print_face": "flat face of the bar on the bed, leg up; no supports, no brim",
             "watertight": "no: it does not need to be watertight. It holds no water and no gas; the leg is open along one side and its tip only stands in water. Shake the water out and let it dry after use",
             "settings": SETTINGS, "infill": "15 %", "brim": False,
             "print_note": "wall loops 3, top shell layers 5, bottom shell layers 4; print all six the same way; pull strings out of the channel with your fingers", "solid_g_100pc": chk["solid_g"]}]


PARTS = {"bridge": bridge}

if __name__ == "__main__":
    part = bridge()
    chk = assembly_checks(part)
    F = features()
    feature_checks(part, F)
    for k, val in chk.items():
        print(f"  {k}: {val}")
    if "--no-export" not in sys.argv:
        export_part(part, os.path.join(HERE, "out"), "bridge")
    w = lambda n, o: json.dump(o, open(os.path.join(HERE, n), "w"), indent=1, default=str)
    w("checks.json", {"checks": chk}); w("oracle.json", oracle(chk)); w("features.json", F); w("parts.json", parts_json(chk))
    w("notes_rows.json", {"bridge": ["bridge: bar with one hollow leg, open along the front, water line ridge", "6 (ages 6–8: 4)",
                                     "bar flat on the bed, leg up; no supports, no brim"]})
    print({k: v for k, v in json.load(open(os.path.join(HERE, "oracle.json"))).items() if k != "note"})
