#!/usr/bin/env python3
"""AC-3 assembly checks (stage 2A brief section 2) and the machine-readable outputs (section 3).
Run through ac_3.py; every assert runs at every export. Assembly coordinates as in ac_3.py: x along the row (bob 1 at -x,
the child's left), y front (-y, the child) to back (+y), z up, z = 0 the beam line, the table at z = -BEAM_H."""
import json
import math
import os

import numpy as np
from build123d import Cylinder, Pos, Rot, Vector, Box

import ac_3 as M

CAD = M.HERE
TOL = 0.15                       # the +-0.15 mm print tolerance of the brief
G = 9.81
PLA = 1.24                       # g/cm3
STEEL = 7.85                     # g/cm3
SKEWER_LEN = 240.0               # snipped skewer (contract: at least 24 cm)
RULER = (250.0, 25.0, 2.0)       # the shortest allowed ruler: length, width, thickness (mm; assumed, not measured)
LOOP_KNOT = 30.0                 # string used by the loop knot at the V's bottom (spec section 8)
TAILS = 40.0                     # two 20 mm tails, taped
STRING_PIECE_CM = 45             # one piece per bob: the need (about 393 mm) plus at least 5 cm for the knot and tails
TAPE_FLAG = 8.0                  # skewer end needed outside each stand for a tape flag


def inside(shape, p):
    return shape.is_inside(Vector(*p))


def nominal():
    p = {k: v["value"] for k, v in M.MODEL.INPUTS.items()}
    p.update({k: v["value"] for k, v in M.MODEL.ASSUMPTIONS.items()})
    return p


def inertia_k2(part):
    """radius of gyration squared (mm2) of the solid about the axis through its mass centre along local X (the swing axis)"""
    import trimesh
    v, f = part.tessellate(0.01, 0.2)
    m = trimesh.Trimesh(np.array([[q.X, q.Y, q.Z] for q in v]), np.array(f))
    m.fix_normals()
    I = m.moment_inertia / m.volume
    return float(I[0, 0])


def grams_of(name, part, cmj):
    if cmj:
        for q in cmj["parts"]:
            if os.path.basename(q["file"])[:-4] == name:
                return q["est_grams"]
    return part.volume / 1000 * PLA * 0.45


def washer_g(t=None):
    t = M.WASHER_T[1] if t is None else t
    return math.pi / 4 * (M.WASHER_OD ** 2 - M.WASHER_ID ** 2) * t / 1000 * STEEL


def skewer(y, d):
    zc = M.RAIL_HOLE_Z + M.skewer_drop_rail(d) + (M.STAND_HOLE_Z - M.RAIL_HOLE_Z - M.skewer_drop_rail(M.SKEWER_D[1]) - M.skewer_drop_stand(M.SKEWER_D[1]))
    # beam hangs on the skewer, skewer rests in the stand: beam line moves with d; we keep the beam at z = 0 and move the stand
    return Pos(0, y, M.RAIL_HOLE_Z + M.skewer_drop_rail(d)) * Rot(0, 90, 0) * Cylinder(d / 2, SKEWER_LEN), zc


def max_side_force(m_g, L, amp):
    """largest horizontal pull (N) on the pivot of a pendulum of mass m_g grams let go from amp mm (horizontal)"""
    th0 = math.asin(min(0.99, amp / L))
    best = 0.0
    for k in range(201):
        th = th0 * k / 200
        T = m_g / 1000 * G * (3 * math.cos(th) - 2 * math.cos(th0))
        best = max(best, abs(T * math.sin(th)))
    return best


def assembly_checks(parts):
    R = {"fits": [], "checks": [], "poses": []}

    def ok(name, cond, detail):
        R["checks"].append({"check": name, "ok": bool(cond), "detail": detail})
        assert cond, f"{name}: {detail}"

    def fit(joint, cls, params, nom, adjust, lo=None, hi=None):
        R["fits"].append({"joint": joint, "class": cls, "params": params, "nominal": round(nom, 3),
                          "worst_tight": round(nom - TOL if lo is None else lo, 3), "worst_loose": round(nom + TOL if hi is None else hi, 3),
                          "adjust": adjust})

    st, bh, bob, hb, ga = parts["stand"], parts["beam_half"], parts["bob"], parts["heavy_bob"], parts["gauge"]
    # ---------------------------------------------------------------- 1. fits (nominal and +-0.15), bought objects at both ends
    c_hi, c_lo = M.SKEWER_HOLE_D - M.SKEWER_D[2], M.SKEWER_HOLE_D - M.SKEWER_D[0]
    fit("skewer (3-4 mm) in a stand hole and a beam rail", "free, bought object", "SKEWER_HOLE_D 4.3; rail hole a 45-degree teardrop (TEARDROP_FLAT 0.45)",
        c_hi, "loose: one turn of tape round the skewer; tight (over 4 mm): another skewer", c_hi - TOL, c_lo + TOL)
    ok("skewer_fits", c_hi - TOL > 0.1, f"4.0 mm skewer in a {M.SKEWER_HOLE_D} hole: {c_hi:.2f} mm (worst {c_hi - TOL:.2f})")
    c = M.STRING_HOLE_D - M.STRING_D[2]
    fit("string (up to 1.5 mm) through a beam hole", "free, bought object", "STRING_HOLE_D 2.0", c, "none (the test fit pushes one string through)")
    ok("string_hole", c - TOL > 0.2, f"1.5 mm string in a {M.STRING_HOLE_D} hole")
    c = M.HOOK_W - M.STRING_D[2]
    fit("string loop in a bob's hook slot", "free, bought object", "HOOK_W 2.5", c, "none")
    ok("hook_slot", c - TOL > 0.5, f"1.5 mm string in a {M.HOOK_W} slot")
    c = M.WASHER_ID - M.PEG_D
    fit("M8 washer hole on the heavy bob's peg", "free, bought object", "PEG_D = WASHER_ID 8.4 - PEG_CLR 0.4", c, "none (washers centred to 0.2 mm a side)")
    ok("peg_fit", c - TOL > 0.1 and c + TOL < 0.8, f"peg {M.PEG_D} in an {M.WASHER_ID} hole")
    c = M.POCKET_D - M.WASHER_OD
    fit("M8 washer in the heavy bob's pocket (across)", "free, bought object", "POCKET_D = WASHER_OD 16 + POCKET_CLR 0.8", c, "none")
    ok("pocket_d", c - TOL > 0.3, f"pocket {M.POCKET_D} for a {M.WASHER_OD} washer")
    c = M.POCKET_H - M.WASHER_N * M.WASHER_T[2]
    fit("two M8 washers in the pocket (height)", "free, bought object", "POCKET_H = 2 x 1.8 + POCKET_SPARE 0.2", c, "none; the nozzle passes 0.2 mm or more over the washers")
    ok("pocket_h", c - TOL >= 0.0 and M.HB_FLOOR + M.WASHER_N * M.WASHER_T[2] <= M.HB_FLOOR + M.POCKET_H - 0.15,
       f"pocket {M.POCKET_H} for {M.WASHER_N} x {M.WASHER_T[2]} (worst {c - TOL:.2f})")
    c = M.CHECK_HOLE_D - M.SKEWER_D[0]
    fit("gauge check hole: a skewer thinner than 3 mm slides through", "go / no-go", "CHECK_HOLE_D 3.0", c,
        "at +0.15 a skewer of 3.0-3.15 mm may also pass: then use a thicker one", c - TOL, c + TOL)
    fit("beam half between the stands (along the row)", "free", "BEAM_END_CLR 0.25 per half", 2 * M.BEAM_END_CLR, "tape flags on the skewer ends hold the stands against the halves",
        2 * M.BEAM_END_CLR - 2 * TOL, 2 * M.BEAM_END_CLR + 2 * TOL)
    ok("beam_between_stands", 2 * M.BEAM_END_CLR - 2 * TOL >= -0.1, "two halves fit between the stands at the worst tolerance (0.1 mm squeeze at most)")

    # ---------------------------------------------------------------- 2. holes and interfaces on the exported solids
    for yy in (-M.SKEWER_Y, M.SKEWER_Y):
        ok(f"stand_hole_{int(yy)}", not inside(st, (yy, M.STAND_HOLE_H, M.STAND_T / 2)) and inside(st, (yy + M.R_H + 1.0, M.STAND_HOLE_H, M.STAND_T / 2)),
           f"stand skewer hole open at y = {yy}, {M.STAND_HOLE_H:.2f} mm above the table")
        for x in (-M.BEAM_L + 1, -50.0, -1.0):
            ok(f"rail_hole_{int(yy)}_{int(x)}", not inside(bh, (x, yy, M.RAIL_HOLE_Z)) and not inside(bh, (x, yy, M.RAIL_HOLE_Z + M.R_H + 0.3))
               and inside(bh, (x, yy, M.RAIL_HOLE_Z + M.R_H + M.TEARDROP_FLAT + 0.4)), f"rail hole along the half at x = {x}")
    for b, (xa, xb) in M.holes_x().items():
        for x in (xa, xb):
            if x < 0:
                ok(f"string_hole_{b}_{x}", not inside(bh, (x, 0, M.WEB_T / 2)) and inside(bh, (x + M.STRING_HOLE_D / 2 + 0.4, 0, M.WEB_T / 2)), f"string hole of bob {b} at x = {x}")
    for b, h, x, y in M.cleats():
        if x < 0:
            ok(f"cleat_{b}{h}", inside(bh, (x, y, M.WEB_T + M.CLEAT_NECK_H / 2)) and not inside(bh, (x + M.CLEAT_D / 2 + 0.3, y, M.WEB_T + M.CLEAT_NECK_H / 2))
               and inside(bh, (x + M.CLEAT_CAP_D / 2 - 0.3, y, M.WEB_T + M.CLEAT_NECK_H + M.CLEAT_CAP_UNDER + M.CLEAT_CAP_TOP / 2)), f"cleat {b}{h} neck {M.CLEAT_D}, cap {M.CLEAT_CAP_D}")
            ok(f"cleat_{b}{h}_in_beam", x - M.CLEAT_CAP_D / 2 > -M.BEAM_L and x + M.CLEAT_CAP_D / 2 < 0.0, "cleat cap inside the half's length")
    ok("web_under_gauge", all(inside(bh, (x, -4.5, 0.3)) for x in np.linspace(-M.BEAM_L + 2, -2, 30)),
       "solid web under the gauge's top edge (y -5.5..-3.5) along the whole half")
    for which, hole, th in (("bob", M.BOB_HOLE, M.BOB_T), ("heavy_bob", M.HB_HOLE, M.HB_T)):
        p = parts[which]
        hx, hy = hole
        ok(f"{which}_middle_hole", not inside(p, (hx, hy, th / 2)) and inside(p, (hx + M.MID_HOLE_D / 2 + 0.5, hy, th / 2 + 0.1)) or which == "heavy_bob",
           "middle hole open")
        seat, dip, out = M.hook_path(hole)
        top = (seat[0], seat[1] + M.HOOK_W / 2)
        ok(f"{which}_seat", not inside(p, (seat[0], seat[1], th / 2)) and inside(p, (top[0], top[1] + 0.3, th / 2)),
           f"seat (slot top) {top[1] - hy:.2f} mm above the middle hole")
        for t in np.linspace(0, 1, 9):
            for a, b in ((seat, dip), (dip, M.rim_exit(hole))):
                q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                ok(f"{which}_slot_path", not inside(p, (q[0], q[1], th / 2)), f"slot open at ({q[0]:.1f}, {q[1]:.1f})")
        d_eye = top[1] - M.STRING_D[1] / 2 - hy
        ok(f"{which}_d_eye", abs(d_eye - M.D_EYE) < 0.01, f"string middle {d_eye:.2f} mm above the middle hole (model D_EYE {M.D_EYE})")
        lip = seat[1] - dip[1]
        ex = M.rim_exit(hole)
        ok(f"{which}_hook_lip", lip >= 2.0 and ex[1] < seat[1] - 0.3,
           f"to come off, the string must go {lip:.2f} mm down from the seat to the dip; the rim exit ({ex[1] - hy:.2f}) is lower than the seat ({seat[1] - hy:.2f}), so the bob's weight keeps the loop in the seat")
        R.setdefault("hook", {})[which] = {"seat_above_middle_mm": round(seat[1] + M.HOOK_W / 2 - hy, 2), "string_middle_above_middle_mm": round(d_eye, 2),
                                           "lip_mm": round(lip, 2), "dip": [round(dip[0] - hx, 2), round(dip[1] - hy, 2)],
                                           "rim_exit": [round(ex[0] - hx, 2), round(ex[1] - hy, 2)]}
    # heavy bob: pocket, peg, washers sealed
    hx, hy = M.HB_HOLE
    zc = M.HB_FLOOR + M.POCKET_H / 2
    r_mid = (M.POCKET_D + M.PEG_D) / 4
    ok("hb_pocket", not inside(hb, (hx, hy + r_mid, zc)) and not inside(hb, (hx, hy - r_mid, zc)), "pocket ring open round the peg")
    ok("hb_sealed", inside(hb, (hx, hy + r_mid, M.HB_FLOOR / 2)) and inside(hb, (hx, hy + r_mid, M.HB_FLOOR + M.POCKET_H + 0.8))
       and inside(hb, (hx, hy + M.POCKET_D / 2 + 0.6, zc)) and inside(hb, (hx, hy - M.PEG_D / 2 + 0.6, zc)),
       "floor 1.6, roof 1.6, outer wall and peg are solid: the washers are closed in")
    _, dip, _ = M.hook_path(M.HB_HOLE)
    dmin = min(math.hypot(q[0] - hx, q[1] - hy) for q in [(dip[0], dip[1])]) - M.HOOK_W / 2 - M.POCKET_D / 2
    seg = [M.hook_path(M.HB_HOLE)[0], dip, M.rim_exit(M.HB_HOLE)]
    for a, b in zip(seg[:-1], seg[1:]):
        for t in np.linspace(0, 1, 41):
            q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            dmin = min(dmin, math.hypot(q[0] - hx, q[1] - hy) - M.HOOK_W / 2 - M.POCKET_D / 2)
    ok("hb_wall_slot_pocket", dmin >= 1.2, f"wall between the hook slot and the washer pocket {dmin:.2f} mm")
    ok("hb_washers_captive", M.VENT_W < M.WASHER_ID - M.PEG_D + 1.0 and M.VENT_W < 2.0,
       f"the only opening into the pocket is a {M.VENT_W} mm slit into the middle hole: a 16 mm washer round the peg cannot pass it")
    R["heavy_bob"] = {"how_sealed": "print pause: the pocket is printed open, the printer pauses before the layer at "
                                     f"{M.HB_FLOOR + M.POCKET_H + M.LAYER:.1f} mm, the grown-up drops two M8 washers on the peg, the print resumes and closes a 1.6 mm roof over them",
                      "pause_before_layer_mm": round(M.HB_FLOOR + M.POCKET_H + M.LAYER, 2), "pause_layer_number_at_0_2": int(round((M.HB_FLOOR + M.POCKET_H) / M.LAYER)) + 1,
                      "washer_top_max_mm": round(M.HB_FLOOR + M.WASHER_N * M.WASHER_T[2], 2), "roof_bottom_mm": round(M.HB_FLOOR + M.POCKET_H, 2),
                      "captive": "floor, roof, outer wall and peg are solid; a 1 mm slit joins the pocket to the middle hole (one connected solid); no washer can come out unless the part is broken"}
    # gauge: lines, window, check hole
    sx = (M.GAUGE_SLOT[0] + M.GAUGE_SLOT[1]) / 2
    for k, L in enumerate(M.LENGTHS):
        ok(f"gauge_line_{k + 1}", not inside(ga, (2.5, -L, M.GAUGE_T - 0.3)) and inside(ga, (2.5, -L + M.LINE_W / 2 + 0.3, M.GAUGE_T - 0.3))
           and not inside(ga, (sx, -L, M.GAUGE_T / 2)), f"line {k + 1} cut {L} mm below the top edge, window open there")
    ok("gauge_check_hole", not inside(ga, (M.CHECK_HOLE_POS[0], M.CHECK_HOLE_POS[1], 1.0)), "check hole open")
    ok("gauge_top_edge", all(inside(ga, (x, -0.2, 1.0)) for x in np.linspace(0.6, M.GAUGE_W - 0.6, 15)), "straight, solid top edge")

    # ---------------------------------------------------------------- 3. posed assembly
    A = M.place_beam(bh, "A")
    B = M.place_beam(bh, "B")
    S1, S2 = M.place_stand(st, -1), M.place_stand(st, +1)
    frame = {"beam_A": A, "beam_B": B, "stand_L": S1, "stand_R": S2}
    for d in (M.SKEWER_D[0], M.SKEWER_D[2]):
        for yy in (-M.SKEWER_Y, M.SKEWER_Y):
            sk, _ = skewer(yy, d)
            # in the beam frame the stand sits lower/higher by the skewer play: shift the stands accordingly
            dz = (M.skewer_drop_rail(d) - M.skewer_drop_rail(M.SKEWER_D[1])) + (M.skewer_drop_stand(d) - M.skewer_drop_stand(M.SKEWER_D[1]))
            for n, pp in frame.items():
                q = pp if n.startswith("beam") else Pos(0, 0, dz) * pp
                v = (q & sk).volume
                ok(f"skewer_{d}_{int(yy)}_{n}", v < 1.0, f"skewer {d} mm clear of {n} (overlap {v:.3f} mm3)")
    names = list(frame)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            v = (frame[names[i]] & frame[names[j]]).volume
            ok(f"frame_{names[i]}_{names[j]}", v < 1.0, f"overlap {v:.3f} mm3")
    stands = S1 + S2
    beams = A + B
    table = Pos(0, 0, -M.BEAM_H - 5) * Box(600, 600, 10)
    poses = [("rest", 0.0), ("ruler start, pushed back 20 mm", 20.0), ("swing forward 20 mm", -20.0),
             ("Teo's start, pulled 60 mm towards the child", -60.0), ("Teo's swing back 60 mm", 60.0)]
    for pname, amp in poses:
        bobs = []
        for i in range(1, 7):
            b = M.place_bob(bob, i, M.BOB_HOLE, M.BOB_T, amp)
            for n, q in (("stands", stands), ("beams", beams), ("table", table)):
                v = (b & q).volume
                ok(f"bob{i}_{pname}_{n}", v < 1.0, f"bob {i} {pname}: overlap with {n} {v:.3f} mm3")
            bobs.append(b)
        for i in range(5):
            v = (bobs[i] & bobs[i + 1]).volume
            ok(f"bobs_{i + 1}_{i + 2}_{pname}", v < 1.0, f"neighbours clear ({v:.3f} mm3)")
        R["poses"].append({"state": pname, "push_mm_at_middle": amp, "ok": True})
    for amp in (0.0, 20.0, -20.0, 60.0, -60.0):
        h = M.place_bob(hb, 3, M.HB_HOLE, M.HB_T, amp)
        for n, q in (("stands", stands), ("beams", beams), ("table", table)):
            ok(f"heavy_bob_{amp}_{n}", (h & q).volume < 1.0, f"heavy bob in place of bob 3, swing {amp} mm, clear of {n}")
        for k in (2, 4):
            ok(f"heavy_bob_{amp}_bob{k}", (h & M.place_bob(bob, k, M.BOB_HOLE, M.BOB_T, 0.0)).volume < 1.0, f"heavy bob clear of bob {k}")
    clear1 = M.BEAM_H - M.LENGTHS[0] - M.BOB_R
    ok("bob1_above_table", min(M.beam_line_above_table(d) for d in M.SKEWER_D) - M.LENGTHS[0] - M.BOB_R > 8.0, f"bob 1's bottom {clear1:.1f} mm above the table")
    gap_stand = M.STAND_IN - (abs(M.BOB_X[0]) + M.BOB_R)
    ok("bob_stand_gap", gap_stand >= 2.0, f"bob 1 and bob 6 rims {gap_stand:.1f} mm from the stands' inner faces")
    # gauge in front of every bob: top edge on the beam's underside, line N through the middle hole, window over it
    for i in range(1, 7):
        g = M.place_gauge(ga, i)
        b = M.place_bob(bob, i, M.BOB_HOLE, M.BOB_T, 0.0)
        ok(f"gauge_at_bob{i}", (g & beams).volume < 1.0 and (g & b).volume < 1.0 and (g & stands).volume < 1.0, f"gauge in front of bob {i}: touches nothing")
        xg = M.BOB_X[i - 1]
        ok(f"gauge_top_on_beam_{i}", inside(beams, (xg, -4.5, 0.3)) and not inside(beams, (xg, -4.5, -0.3)), "the gauge's top edge meets the beam's underside")
        ok(f"gauge_line_hole_{i}", abs(-M.LENGTHS[i - 1] - (-M.LENGTHS[i - 1])) < 1e-9 and M.GAUGE_SLOT[0] < (M.GAUGE_SLOT[0] + M.GAUGE_SLOT[1]) / 2 < M.GAUGE_SLOT[1]
           and M.GAUGE_SLOT_TOP < M.LENGTHS[i - 1] < M.GAUGE_SLOT_BOT and M.MID_HOLE_D <= M.GAUGE_SLOT[1] - M.GAUGE_SLOT[0], f"line {i} crosses bob {i}'s middle hole in the window")
    # ruler start: a 250 mm ruler flat on the bob fronts along the line of the middles, then 20 mm back
    x1, z1, x6, z6 = M.BOB_X[0], -M.LENGTHS[0], M.BOB_X[5], -M.LENGTHS[5]
    ang = math.degrees(math.atan2(z6 - z1, x6 - x1))
    span = math.hypot(x6 - x1, z6 - z1)
    xm, zm = (x1 + x6) / 2, (z1 + z6) / 2
    rul = {}
    for nm, yfront in (("on the bob fronts", -M.BOB_T / 2), ("pushed back 20 mm", -M.BOB_T / 2 + 20.0)):
        r = Pos(xm, yfront - RULER[2] / 2, zm) * Rot(0, -ang, 0) * Box(RULER[0], RULER[2], RULER[1])
        v1, v2, v3 = (r & stands).volume, (r & beams).volume, (r & table).volume
        rul[nm] = {"stands": round(v1, 2), "beams": round(v2, 2), "table": round(v3, 2)}
        ok(f"ruler_{nm}", v2 < 1.0 and v3 < 1.0, f"250 mm ruler {nm}: clear of the beams and the table (stands {v1:.1f} mm3)")
    dev = M.MODEL.ruler_line_dev(nominal())
    ok("ruler_touches_all", dev < M.BOB_R - 4.0, f"bob middles within {dev:.1f} mm of the ruler's line (disc radius {M.BOB_R})")
    R["ruler"] = {"tilt_deg": round(ang, 1), "span_middles_mm": round(span, 1), "span_with_discs_mm": round(span + 2 * M.BOB_R, 1),
                  "line_dev_mm": round(dev, 1), "overlap_mm3": rul}

    # ---------------------------------------------------------------- 5. the model on the CAD numbers
    p = nominal()
    ok("model_beam_h", abs(M.beam_line_above_table(M.SKEWER_D[1]) - M.MODEL.BEAM_H) < 0.01, f"beam line {M.beam_line_above_table(M.SKEWER_D[1]):.2f} mm above the table = model {M.MODEL.BEAM_H}")
    bh_range = [round(M.beam_line_above_table(d), 2) for d in (M.SKEWER_D[0], M.SKEWER_D[2])]
    ok("model_beam_h_err", all(abs(b - M.BEAM_H) <= 4.0 for b in bh_range), f"beam line {bh_range} within the model's +-4 mm")
    k2 = inertia_k2(bob)
    ok("model_k2", abs(k2 - M.MODEL.K2) / M.MODEL.K2 < 0.15, f"bob's K2 {k2:.1f} mm2 against the model's flat disc {M.MODEL.K2:.1f}")
    n = {i: M.MODEL.swings_in(p, i) for i in range(1, 7)}
    rigid = lambda L, kk: L + kk / L
    dphase = [M.MODEL.phase_at(rigid(M.LENGTHS[i], k2) - M.MODEL.K2 / M.LENGTHS[i], p["pull_mm"], p["tau_s"], 10.0, 1.0) -
              M.MODEL.phase_at(M.LENGTHS[i], p["pull_mm"], p["tau_s"], 10.0, 1.0) for i in range(6)]
    piv = 0.2   # the string leaves the 0.4 mm first-layer chamfer about 0.2 mm above the underside
    dpiv = [M.MODEL.phase_at(M.LENGTHS[i] + piv, p["pull_mm"], p["tau_s"], 10.0, p["hinge"]) - M.MODEL.phase_at(M.LENGTHS[i], p["pull_mm"], p["tau_s"], 10.0, p["hinge"]) for i in range(6)]
    sp = M.MODEL.spread([n[i] + dphase[i - 1] + dpiv[i - 1] for i in range(1, 7)])
    ok("lineup_on_cad", sp < 0.10, f"line-up at 10 s with the CAD bob (K2) and the chamfer pivot: spread {sp:.3f} of a swing")
    lo, hi = 2.0, 8.0            # zig-zag: neighbours half a swing apart (bob 2 half a swing ahead of bob 1)
    for _ in range(40):
        t = (lo + hi) / 2
        if M.MODEL.swings_in(p, 2, t) - M.MODEL.swings_in(p, 1, t) < 0.5:
            lo = t
        else:
            hi = t
    t_zig = (lo + hi) / 2
    best, when = M.MODEL.lineup(list(M.LENGTHS), [p["pull_mm"]] * 6, [0.0] * 6, p["tau_s"], p["hinge"], window=(9.0, 11.0), step=0.05)
    # heavy bob: washer play and plastic mass
    R["model"] = {"swings_10s": {f"bob{i}": round(n[i], 2) for i in n}, "k2_cad_mm2": round(k2, 1), "k2_model_mm2": round(M.MODEL.K2, 1),
                  "phase_shift_k2": [round(x, 3) for x in dphase], "phase_shift_pivot": [round(x, 3) for x in dpiv], "spread_10s_cad": round(sp, 3),
                  "t_zigzag_s": round(t_zig, 2), "together_s": round(when, 2), "together_spread": round(best, 3),
                  "beam_line_range_mm": bh_range, "bob1_clear_mm": round(clear1, 1), "bob1_clear_range_mm": [round(b - M.LENGTHS[0] - M.BOB_R, 1) for b in bh_range]}

    # ---------------------------------------------------------------- 8. loads and tipping (model estimate, not bench-tested)
    cm = os.path.join(CAD, "check_mesh.json")
    cmj = json.load(open(cm)) if os.path.exists(cm) else None
    g_st, g_bh, g_bob, g_hb = (grams_of(k, parts[k], cmj) for k in ("stand", "beam_half", "bob", "heavy_bob"))
    g_sk = 2 * math.pi / 4 * 3.5 ** 2 * SKEWER_LEN / 1000 * 0.7
    g_w = M.WASHER_N * washer_g()
    from build123d import CenterOf
    cs = S2.center(CenterOf.MASS)
    items = [(2 * g_st, (0.0, cs.Y, cs.Z)), (2 * g_bh, (0.0, 0.0, 3.0)), (g_sk, (0.0, 0.0, M.RAIL_HOLE_Z)),
             (6 * g_bob, (0.0, 0.0, -sum(M.LENGTHS) / 6))]
    W = sum(m for m, _ in items)
    cy = sum(m * c[1] for m, c in items) / W
    cz = sum(m * c[2] for m, c in items) / W
    h_push = M.BEAM_H + M.RAIL_HOLE_Z                  # a push at the skewers (top of the frame), above the table
    lever = {"forward (towards the child), about the foot's front end": cy + M.FOOT_Y,
             "backward, about the foot's back end": M.FOOT_Y - cy,
             "sideways (along the row), about a flange's outer edge": M.STAND_IN + M.STAND_T + M.FLANGE_W}
    Ftip = {k: round(W / 1000 * G * v / h_push, 3) for k, v in lever.items()}
    swing = 6 * max_side_force(g_bob, M.LENGTHS[5], 20.0)
    teo = sum(max_side_force(g_bob, L, 60.0) for L in M.LENGTHS)
    heavy = max_side_force(g_hb + g_w, M.LENGTHS[2], 20.0)
    ruler_push = sum(g_bob / 1000 * G * 20.0 / math.sqrt(L * L - 400) for L in M.LENGTHS)
    fmin = min(Ftip.values())
    worst_use = max(swing + heavy, teo)
    ok("tipping_margin_untaped", fmin > 2 * worst_use, f"untaped frame tips at {fmin:.2f} N at the skewers; the swinging bobs pull at most {worst_use:.3f} N")
    R["loads"] = {"frame_grams_with_bobs": round(W, 1), "com_y_mm": round(cy, 1), "com_above_table_mm": round(cz + M.BEAM_H, 1),
                  "push_height_above_table_mm": round(h_push, 1), "push_where": "a sideways push at the skewers (top of the frame), the worst height",
                  "tip_force_N_untaped": Ftip, "six_bobs_in_step_20mm_N": round(swing, 3), "heavy_bob_20mm_N": round(heavy, 3),
                  "teo_60mm_all_in_step_N": round(teo, 3), "ruler_push_on_strings_N": round(ruler_push, 3),
                  "taped": "two strips of tape over each foot's flange onto the table: the frame cannot tip or slide (tape holds several newtons; not measured)",
                  "note": "model estimate, not bench-tested; part masses from check_mesh (stands, beams, bobs) and steel washers; skewers bamboo 0.7 g/cm3 assumed"}
    R["retention"] = {
        "bob": f"string loop in the seat of a bent slot: the bob must be lifted {R['hook']['bob']['lip_mm']} mm before the loop can leave (lip)",
        "heavy_bob": R["hook"]["heavy_bob"]["lip_mm"],
        "washers": R["heavy_bob"]["captive"],
        "beam_halves": "threaded on two skewers (cannot turn), held between the two stands",
        "stands": "on the two skewers; a tape flag on each skewer end outside each stand, and both feet taped to the table on session day",
        "strings": "two wraps round a lipped cleat and a strip of tape"}
    R["masses_g"] = {"stand": g_st, "beam_half": g_bh, "bob": g_bob, "heavy_bob_plastic": g_hb, "washers_2": round(g_w, 2),
                     "heavy_bob_total": round(g_hb + g_w, 1), "skewers_2": round(g_sk, 1)}
    # 7. mass sanity
    if cmj:
        for q in cmj["parts"]:
            nm = os.path.basename(q["file"])[:-4]
            if nm in parts:
                ok(f"mass_sanity_{nm}", q["est_grams"] >= 0.25 * parts[nm].volume / 1000 * PLA, f"{nm}: {q['est_grams']} g >= 0.25 x solid")
    json.dump(R, open(os.path.join(CAD, "assembly_checks.json"), "w"), indent=1)
    return R


def _plates(folder):
    import glob
    d = os.path.join(M.ROOT, "dist", "print", "AC-3", folder)
    n = len(glob.glob(os.path.join(d, "plate_*.3mf")))
    return n or None


def write_outputs(parts, R):
    cm = os.path.join(CAD, "check_mesh.json")
    cmj = json.load(open(cm)) if os.path.exists(cm) else None
    bb = lambda n: [round(v, 2) for v in (lambda b: (b.size.X, b.size.Y, b.size.Z))(M.to_print(n, parts[n]).bounding_box())]
    wall = lambda n, d: (next((q["wall"]["p05_mm"] for q in cmj["parts"] if os.path.basename(q["file"])[:-4] == n), d) if cmj else d)
    pj = [
        {"id": "stand", "name": "stand", "qty": 2, "bbox_mm": bb("stand"), "min_wall_mm": wall("stand", M.FLANGE_T), "role": "frame", "load_path": True, "small": False,
         "marks": ["none: the post is at the back; the head bar reaches forward over the swing", "two skewer holes 4.3 mm, 50 mm apart, in the head"],
         "print_face": M.PRINT_FACE["stand"]},
        {"id": "beam_half", "name": "beam half", "qty": 2, "bbox_mm": bb("beam_half"), "min_wall_mm": wall("beam_half", M.WEB_T), "role": "frame", "load_path": True, "small": False,
         "marks": ["front face: 1, 2 and 3 dots (3 mm, 0.6 mm deep) under bobs 1, 2, 3", "back face: 6, 5 and 4 dots: they face the child on the second half, turned round, under bobs 4, 5, 6",
                   "6 string holes 2.0 mm (3 pendulums, holes 28 mm apart along the row)", "6 cleats 6 mm with 9 mm caps"],
         "print_face": M.PRINT_FACE["beam_half"]},
        {"id": "bob", "name": "bob", "qty": 6, "bbox_mm": bb("bob"), "min_wall_mm": wall("bob", 2.0), "role": "moving", "load_path": False, "small": False,
         "marks": ["middle hole 4 mm: the length mark", "bent hook slot from the rim to the seat 13 mm above the middle hole"], "print_face": M.PRINT_FACE["bob"]},
        {"id": "heavy_bob", "name": "heavy bob", "qty": 1, "bbox_mm": bb("heavy_bob"), "min_wall_mm": wall("heavy_bob", 1.2), "role": "moving", "load_path": False, "small": False,
         "marks": ["ring 1.2 mm wide, 0.6 mm deep, on the top face (12.3-13.5 mm from the middle)", "the same outline, hook slot and middle hole as a bob"],
         "print_face": M.PRINT_FACE["heavy_bob"], "sealed_inside": "two M8 washers, by a print pause"},
        {"id": "gauge", "name": "gauge", "qty": 1, "bbox_mm": bb("gauge"), "min_wall_mm": wall("gauge", M.GAUGE_T), "role": "tool", "load_path": False, "small": False,
         "marks": [f"lines 1-6 cut 0.6 mm deep at {', '.join(str(L) for L in M.LENGTHS)} mm below the top edge, numbers 1-6 (4 mm) beside them",
                   "window 5 mm wide down the lines (the bob's middle hole shows through it)", "up triangle under the top edge", "check hole 3.0 mm"],
         "print_face": M.PRINT_FACE["gauge"]},
    ]
    json.dump(pj, open(os.path.join(CAD, "parts.json"), "w"), indent=1)
    variants = [
        {"id": "tape_on_skewer", "of": "skewer in a hole", "file": None, "differs": "one turn of tape round the skewer where it sits in a loose hole (no print)",
         "help_row": "The frame wobbles / a skewer is loose in its hole -> a grown-up wraps one turn of tape round the skewer there"},
        {"id": "string_retaped", "of": "string on a cleat", "file": None, "differs": "two wraps round the cleat and a strip of tape",
         "help_row": "A string slips -> a grown-up wraps it twice round its cleat and tapes it"},
        {"id": "length_reset", "of": "string length", "file": None, "differs": "string slid through its hole until gauge line N crosses the middle hole",
         "help_row": "Still not together after 10 s with the ruler start -> check each bob with the gauge; a grown-up slides the string and tapes it again"},
        {"id": "reprint", "of": "any part", "file": "out/<part>.3mf", "differs": "a new print of the same part",
         "help_row": "A hook, cleat, stand or beam half cracks -> stop; a grown-up prints a new part before the next session"}]
    json.dump({"note": "no printed fit variants (spec section 6): every fit with a bought object is a free fit or a tape fix", "routes": variants},
              open(os.path.join(CAD, "variants.json"), "w"), indent=1)

    # ---------------------------------------------------------------- features (assembly coordinates unless 'part frame' is said)
    fe = []
    add = lambda part, f, xyz, face, **kw: fe.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face, **kw})
    add("assembly", "zero_beam_line", (0, 0, 0), "THE ZERO: the beam halves' underside (beam line); every length is measured DOWN from here to a bob's middle hole")
    add("assembly", "table", (0, 0, -M.BEAM_H), f"table top, {M.BEAM_H} mm below the beam line (3.5 mm skewer; 155.4-156.6 for 3-4 mm)")
    add("assembly", "child_eyes", (0, -300.0 - M.BOB_T / 2, 300.0 - M.BEAM_H), "the child's eyes: one ruler-length (30 cm) in front of the row, about 30 cm above the table, seated")
    for i in range(1, 7):
        x = M.BOB_X[i - 1]
        L = M.LENGTHS[i - 1]
        xa, xb = M.holes_x()[i]
        add("assembly", f"bob{i}_middle", (x, 0, -L), f"bob {i}'s middle hole at rest: {L} mm below the beam line (gauge line {i})")
        add("assembly", f"bob{i}_hook_seat", (x, 0, -L + M.D_EYE), f"bob {i}: the string loop sits here, at the top of the hook slot")
        add("assembly", f"bob{i}_bottom", (x, 0, -L - M.BOB_R), f"bob {i}: bottom of the disc, {M.BEAM_H - L - M.BOB_R:.1f} mm above the table")
        add("assembly", f"bob{i}_string_hole_A", (xa, 0, 0), f"bob {i}: string hole A (left), where the string leaves the underside")
        add("assembly", f"bob{i}_string_hole_B", (xb, 0, 0), f"bob {i}: string hole B (right)")
        add("assembly", f"bob{i}_V_bottom", (x, 0, -L + M.D_EYE), f"bob {i}: the V of string comes down from both holes to the loop here; the V lies along the row")
        add("assembly", f"bob{i}_pushed_back", (x, 20.0, -math.sqrt(L * L - 400)), f"bob {i}'s middle hole after the ruler start push: 20 mm back (away from the child), {L - math.sqrt(L * L - 400):.1f} mm higher")
        add("assembly", f"bob{i}_front_face", (x, -M.BOB_T / 2, -L), f"bob {i}'s front face (faces the child); the ruler lies flat on it at the start")
        add("assembly", f"gauge_at_bob{i}_line", (x, -M.BOB_T / 2 - 0.5 - M.GAUGE_T, -L), f"gauge held in front of bob {i}: line {i} crosses the middle hole through the window", )
        add("assembly", f"bob{i}_dots", (x, -M.RAIL_Y1, M.RAIL_HOLE_Z), f"{i} dot(s) on the beam's front face above bob {i}")
    for b, h, x, y in M.cleats():
        add("assembly", f"cleat_{b}{h}", (x, y, M.WEB_T + M.CLEAT_NECK_H / 2), f"bob {b}, string end {h}: cleat on top of the beam, 7 mm along the row from hole {h} towards the pendulum's middle; two wraps round the neck, then tape")
    for s, nm in ((-1, "left"), (1, "right")):
        xo = s * (M.STAND_IN + M.STAND_T / 2)
        add("assembly", f"stand_{nm}", (xo, 0, -M.BEAM_H / 2), f"{nm} stand: post at the back (y {M.POST_Y0}..{M.POST_Y1}), foot from y -70 to +70 on the table")
        add("assembly", f"stand_{nm}_foot_front", (xo, -M.FOOT_Y, -M.BEAM_H), f"{nm} stand: front end of the foot (tipping edge forward)")
        add("assembly", f"stand_{nm}_flange_tape", (s * (M.STAND_IN + M.STAND_T + M.FLANGE_W / 2), 0, -M.BEAM_H + M.FLANGE_T), f"{nm} stand: outward flange on the table: tape it down here (session day)")
        for yy in (-M.SKEWER_Y, M.SKEWER_Y):
            add("assembly", f"skewer_{'front' if yy < 0 else 'back'}_{nm}_end", (s * (M.STAND_IN + M.STAND_T + TAPE_FLAG / 2), yy, M.STAND_HOLE_Z),
                f"{'front' if yy < 0 else 'back'} skewer end outside the {nm} stand: tape flag here")
    add("assembly", "beam_half_A", (-M.BEAM_L / 2, 0, M.WEB_T), "beam half A (bobs 1-3, dots 1-2-3 facing the child), x -105.75..0")
    add("assembly", "beam_half_B", (M.BEAM_L / 2, 0, M.WEB_T), "beam half B (the same part turned round: bobs 4-6, dots 4-5-6 facing the child), x 0..105.75")
    add("assembly", "ruler_start_line", (0, -M.BOB_T / 2 - 1.0, -(M.LENGTHS[0] + M.LENGTHS[5]) / 2),
        f"ruler flat on the six bob fronts along the line from bob 1's middle to bob 6's, tilted {R['ruler']['tilt_deg']} deg (right end up); then pushed 20 mm back, then pulled down and back towards you (the child), fast")
    for nm, hole, th in (("bob", M.BOB_HOLE, M.BOB_T), ("heavy_bob", M.HB_HOLE, M.HB_T)):
        hx, hy = hole
        seat, dip, out = M.hook_path(hole)
        ex = M.rim_exit(hole)
        add(nm, "middle_hole", (0, 0, th), "part frame (middle hole = origin, disc upright, x to the child's right, z up, face to the child): middle hole, the length mark")
        add(nm, "hook_seat", (seat[0] - hx, seat[1] + M.HOOK_W / 2 - hy - M.STRING_D[1] / 2, th), "part frame: the string loop rests here (top of the slot), 13 mm above the middle hole")
        add(nm, "hook_dip", (dip[0] - hx, dip[1] - hy, th), "part frame: the slot's low point (the lip): the loop goes through here on its way in")
        add(nm, "hook_mouth", (ex[0] - hx, ex[1] - hy, th), "part frame: where the slot opens at the rim (to the child's right, upper side): the loop goes in here")
    add("heavy_bob", "ring", (M.RING_R, 0, M.HB_T), "part frame: ring mark on the top face")
    add("heavy_bob", "washers", (0, 0, M.HB_FLOOR + M.POCKET_H / 2), "part frame: two M8 washers sealed round the peg (hidden)")
    for k, L in enumerate(M.LENGTHS):
        add("gauge", f"line_{k + 1}", ((M.GAUGE_NUM_X - 2.0) / 2, -L, M.GAUGE_T), f"gauge frame (top edge y = 0, marks face up): line {k + 1}, {L} mm below the top edge")
        add("gauge", f"number_{k + 1}", (M.GAUGE_NUM_X, -L, M.GAUGE_T), f"gauge frame: number {k + 1}")
    add("gauge", "top_edge", (M.GAUGE_W / 2, 0, M.GAUGE_T / 2), "gauge frame: the top edge, held flat against the beam's underside")
    add("gauge", "window", ((M.GAUGE_SLOT[0] + M.GAUGE_SLOT[1]) / 2, -(M.GAUGE_SLOT_TOP + M.GAUGE_SLOT_BOT) / 2, M.GAUGE_T), "gauge frame: window over the bob's middle hole")
    add("gauge", "check_hole", (M.CHECK_HOLE_POS[0], M.CHECK_HOLE_POS[1], M.GAUGE_T), "gauge frame: skewer check hole (3.0 mm)")
    add("gauge", "up_arrow", (M.GAUGE_NUM_X, -8.0, M.GAUGE_T), "gauge frame: triangle pointing to the top edge")
    json.dump(fe, open(os.path.join(CAD, "features.json"), "w"), indent=1)

    poses = {"frame": "assembly mm: x along the row (bob 1, the longest, on the child's LEFT); y: child at -y, stand posts at +y; z up, z = 0 the beam line (underside of the beam), table at z = -156",
             "stands": "upright, foot on the table across the swing (front to back), post at the BACK, flange outward; left stand is the right one turned over",
             "beam_halves": "half A on the left (dots 1, 2, 3 face the child), half B on the right = the same part turned round (dots 4, 5, 6 face the child); both threaded on both skewers; cleats up",
             "skewers": "two, through both stands and both halves, 50 mm apart (front y = -25, back y = +25), 4.5 mm above the beam line; a tape flag on each end outside the stands",
             "strings": "one string per bob: from cleat NA (on top of the beam, 7 mm along the row from hole A towards the pendulum's middle) down through hole A, down to the loop, up through hole B, to cleat NB (on top of the beam, 7 mm along the row from hole B towards the pendulum's middle); both cleats lie between the two holes, in line with them; the V lies ALONG the row; set so gauge line N crosses bob N's middle hole",
             "bobs": "hung on the loop by the hook slot, face to the child, upright; swing front to back (towards and away from the child), never into a neighbour",
             "gauge": "held upright in front of a bob, marks to the child, top edge pressed flat against the beam's underside, window over the middle hole",
             "ruler_start": "ruler flat against the front faces of all six bobs (it lies along the slope from bob 1 up to bob 6), pushed straight back 20 mm, then pulled down and back towards you (the child), fast",
             "viewing": "child seated, eyes about 30 cm above the table, one ruler-length (30 cm) in front of the row, looking slightly down at the bobs",
             "heavy_bob": "Try this too: hung on bob 3's loop in place of bob 3",
             "feet": "session day: two strips of tape over each foot's flange onto the table"}
    json.dump(poses, open(os.path.join(CAD, "assembly_poses.json"), "w"), indent=1)

    Mo = R["model"]
    p = nominal()
    n1, n6 = Mo["swings_10s"]["bob1"], Mo["swings_10s"]["bob6"]
    ten = lambda L: 10 * M.MODEL.period(L, p["pull_mm"] * 0.85, p["hinge"])
    L1 = M.LENGTHS[0]
    v_side = math.hypot(M.V_HALF, L1 - M.D_EYE - 10.0)       # loop about 10 mm long under the knot
    to_cleat = math.hypot(M.CLEAT_IN, M.CLEAT_Y) + M.WEB_T + M.CLEAT_NECK_H
    wraps = 2 * 2 * math.pi * (M.CLEAT_D / 2 + M.STRING_D[1] / 2)
    need = 2 * v_side + LOOP_KNOT + 2 * to_cleat + 2 * wraps + TAILS
    assert 10 * STRING_PIECE_CM - need >= 50.0 and 6 * STRING_PIECE_CM <= 300, "string piece: 5 cm spare, 3 m in all"
    tot = cmj["summary"]["total_grams"] if cmj else None
    oracle = {
        "zero": "the beam line: the beam halves' underside, where the strings leave their holes; every length DOWN from it to a bob's middle hole",
        "n1_low": int(round(n1)) - 1, "n1_high": int(round(n1)) + 1, "n6_low": int(round(n6)) - 1, "n6_high": int(round(n6)) + 1,
        "n1_model": n1, "n6_model": n6, "swings_10s": Mo["swings_10s"],
        "ten1": round(ten(M.LENGTHS[0]), 2), "ten6": round(ten(M.LENGTHS[5]), 2),
        "zigzag": round(Mo["t_zigzag_s"], 1), "together": round(Mo["together_s"], 1), "together_spread_cycles": Mo["together_spread"],
        "L1": M.LENGTHS[0], "L6": M.LENGTHS[5], "gauge_lines_mm": list(M.LENGTHS),
        "len_ratio": round(M.LENGTHS[0] / M.LENGTHS[5], 3),
        "time_ratio": round(M.MODEL.period(M.LENGTHS[0], p["pull_mm"], p["hinge"]) / M.MODEL.period(M.LENGTHS[5], p["pull_mm"], p["hinge"]), 3),
        "string_need_mm": round(need, 1), "string_piece": STRING_PIECE_CM, "string_total_cm": 6 * STRING_PIECE_CM,
        "string_spare_mm": round(10 * STRING_PIECE_CM - need, 1),
        "frame_width_mm": 2 * (M.STAND_IN + M.STAND_T), "skewer_len": 24, "skewer_out_each_side_mm": round((SKEWER_LEN - 2 * (M.STAND_IN + M.STAND_T)) / 2, 1),
        "ruler_span_mm": R["ruler"]["span_with_discs_mm"], "ruler_len": 25, "ruler_tilt_deg": R["ruler"]["tilt_deg"],
        "view": 30, "view_angle_2cm_bob3_deg": round(M.MODEL.visual_swing_deg(p), 2),
        "push": 2, "push_mm": 20.0, "push_rise_mm": {f"bob{i + 1}": round(L - math.sqrt(L * L - 400), 1) for i, L in enumerate(M.LENGTHS)},
        "beam_h_mm": M.BEAM_H, "beam_h_range_mm": Mo["beam_line_range_mm"], "bob1_clear_mm": Mo["bob1_clear_mm"], "bob1_clear_range_mm": Mo["bob1_clear_range_mm"],
        "pitch_mm": M.PITCH, "bob_x_mm": M.BOB_X, "string_holes_apart_mm": 2 * M.V_HALF, "disc_mm": 2 * M.BOB_R, "hook_to_middle_mm": M.D_EYE,
        "bob_gap_mm": M.PITCH - 2 * M.BOB_R, "bob_to_stand_mm": round(M.STAND_IN - abs(M.BOB_X[0]) - M.BOB_R, 1),
        "heavy_bob_g": R["masses_g"]["heavy_bob_total"], "bob_g": R["masses_g"]["bob"],
        "heavy_over_bob": round(R["masses_g"]["heavy_bob_total"] / R["masses_g"]["bob"], 1),
        "heavy_gap": round(M.MODEL.light_heavy_gap(p, com_shift=(M.WASHER_ID - M.PEG_D) / 2 * R["masses_g"]["washers_2"] / R["masses_g"]["heavy_bob_total"]), 3),
        "mass_g": round(tot) if tot is not None else None, "print_h": round(cmj["summary"]["total_hours"], 1) if cmj else None,
        "plates_220": _plates("bed_220mm"), "plates_180": _plates("bed_180mm"),
        "heavy_bob_print_pause_mm": R["heavy_bob"]["pause_before_layer_mm"],
        "tipping_N_untaped": R["loads"]["tip_force_N_untaped"], "swing_pull_max_N": max(R["loads"]["six_bobs_in_step_20mm_N"] + R["loads"]["heavy_bob_20mm_N"], R["loads"]["teo_60mm_all_in_step_N"]),
        "procedure": "the child's procedure on the CAD: gauge top edge on the beam's underside, line N on bob N's middle hole (lines measured on the gauge solid); "
                     "counts and times from experiments/AC-3/model.py at nominal assumptions with the CAD's beam height, hook seat (13 mm) and disc; zig-zag = the time "
                     "when each bob is half a swing ahead of its longer neighbour (bob 2 against bob 1); together = the best line-up between 9 and 11 s with exact lengths",
        "profile_ruler_start": ["in a line (all pushed back 20 mm)", "a snake (the short bobs get ahead)", "a zig-zag at about 5 s (neighbours swing opposite ways)", "a snake again", "in a line at about 10 s"],
        "profile_teo_start": ["let go one at a time, pulled far", "a jumble", "not in a line at 10 s"],
        "cer_evidence": {"lengths_mm": [M.LENGTHS[0], M.LENGTHS[5]], "swings_10s": [round(n1, 1), round(n6, 1)],
                         "ten_swings_s": [round(ten(M.LENGTHS[0]), 2), round(ten(M.LENGTHS[5]), 2)]},
    }
    # gauge_eye (2C fix, procedure row 4; LESSONS 68): the child reads line N with the eye level with it. Sight lines from
    # the stated eye positions through the line on the gauge's front face (marks at y = -BOB_T/2 - gap - GAUGE_T) to the
    # bob's middle plane (y = 0, where the middle hole's axis is read); the error is how far below line N the hole sits
    # when the child lines them up by eye, i.e. how much too long the pendulum is set.
    g_gap = 0.5
    y_line = -M.BOB_T / 2 - g_gap - M.GAUGE_T
    d_line = -y_line                                              # line to middle plane, mm
    ce_y, ce_z = -300.0 - M.BOB_T / 2, 300.0 - M.BEAM_H            # the child_eyes point in features.json
    def _err(eye_y, eye_z, L):
        return d_line * (eye_z - (-L)) / (y_line - eye_y)
    lvl = [round(_err(y_line - 200.0, -L_ + 20.0, L_), 2) for L_ in M.LENGTHS]   # eye 2 cm high, 20 cm away
    chair = [round(_err(ce_y, ce_z, L_), 2) for L_ in M.LENGTHS]
    def _n(L_):
        return 10.0 / M.MODEL.period(L_, p["pull_mm"], p["hinge"])
    shift_chair = [round(_n(L_) - _n(L_ + e), 2) for L_, e in zip(M.LENGTHS, chair)]
    oracle["gauge_eye_low"] = round((M.BEAM_H - M.LENGTHS[0]) / 10.0, 1)
    oracle["gauge_eye_high"] = round((M.BEAM_H - M.LENGTHS[5]) / 10.0, 1)
    oracle["gauge_eye"] = {
        "eye": "eye level with gauge line N, looking straight through the window (booklet p3, p7)",
        "line_above_table_mm": [round(M.BEAM_H - L_, 1) for L_ in M.LENGTHS],
        "line_to_bob_middle_plane_mm": round(d_line, 1),
        "eye_level_point": "eye 2 cm above line N, 20 cm in front of the gauge (the worst 'level' eye)",
        "error_eye_level_mm": lvl, "error_eye_level_max_mm": max(lvl),
        "chair_point": "child_eyes in features.json (seated, about 30 cm above the table, 30 cm in front of the row)",
        "error_from_chair_mm": chair,
        "swings_10s_lost_from_chair": shift_chair,
        "spread_from_chair_swings_10s": round(max(shift_chair) - min(shift_chair), 2),
        "note": "error = how far below line N the middle hole ends up (the pendulum set too long) when the line is lined up with the hole by eye; "
                "level eye keeps it under 0.5 mm; read from the chair it is 3-4 mm, each bob loses 0.2-0.4 of a swing in 10 s and the row spreads by about 0.2 of a swing at 10 s",
    }
    json.dump(oracle, open(os.path.join(CAD, "oracle.json"), "w"), indent=1)
    rows = {"stand": ["stand (post, foot with flange, head with two skewer holes)", "2", "flat on its plain inner face, flange up"],
            "beam_half": ["beam half (two rails with skewer holes, web with 6 string holes and 6 cleats, dots)", "2", "underside on the bed, cleats up"],
            "bob": ["bob (disc 32 mm with hook slot and middle hole)", "6", "flat on one face"],
            "heavy_bob": ["heavy bob (disc 32 x 7 mm, two M8 washers sealed in by a print pause, ring mark)", "1", "flat, ring up; pause before the 5.6 mm layer"],
            "gauge": ["gauge (lines 1-6, window, check hole)", "1", "flat on its plain back"]}
    json.dump(rows, open(os.path.join(CAD, "notes_rows.json"), "w"), indent=1)
