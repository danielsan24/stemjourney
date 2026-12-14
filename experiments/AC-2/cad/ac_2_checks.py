#!/usr/bin/env python3
"""AC-2 assembly checks (stage 2A brief section 2) and the machine-readable outputs (section 3).
Run through ac_2.py; every assert runs at every export. Board coordinates as in ac_2.py (x = 0 the start post's middle,
z = 0 the board's top face, child at -y)."""
import importlib.util
import json
import math
import os

from build123d import Pos, Rot, Vector

import ac_2 as M

CAD = M.HERE
EXP = os.path.dirname(CAD)
TOL = 0.15                       # the +-0.15 mm print tolerance of the brief
BAND_THK = (0.6, 2.0)            # band thickness range, mm (assumed, not measured; household bands)
BAND_AREA = (1.0, 9.0)           # band cross-section, mm^2 (assumed, not measured: 1.6 x 0.6 to 8 x 1.1)
SKIN = 1.2                       # printed perimeters counted in a post's section, mm; sparse infill ignored (stock profile)
PLA_Z_MPA = 20.0                 # PLA tensile strength across layers, MPa: assumed (low end of 20-30), not measured
ROOT_MARGIN_MIN = 3.0            # required margin on the post root (stage 2A r5 revision)


def root_section(z, size=None):
    """printed section of a post (in its rib frame: s towards the pull) at height z: shapely polygon of the skin."""
    from shapely.geometry import Point, Polygon as SPoly
    r = M.POST_D / 2
    sh = Point(0, 0).buffer(r, 256)
    if size is not None and z < size[2]:
        w, l, h = size
        reach = r + l * (1 - z / h)
        sh = sh.union(SPoly([(0, -w / 2), (reach, -w / 2), (reach, w / 2), (0, w / 2)]))
    return sh.difference(sh.buffer(-SKIN, 64))


def section_props(poly, step=0.02):
    """area, centroid s, I about the axis across the pull, and the s extremes, by a fine grid on the skin."""
    import numpy as np
    import shapely
    x0, y0, x1, y1 = poly.bounds
    xs, ys = np.meshgrid(np.arange(x0 + step / 2, x1, step), np.arange(y0 + step / 2, y1, step))
    m = shapely.contains_xy(poly, xs, ys)
    s = xs[m]
    a = step * step
    A = a * s.size
    sb = s.mean()
    I = a * ((s - sb) ** 2).sum() + A * step * step / 12
    return A, sb, I, x0, x1


def root_sections(arm, pull, phi_deg, size):
    """bending (pull along the board at the arm's height) plus the upward part of the pull, on the printed skin, at heights
    from the root to the top of the rib; the band side (back, -s) is in tension."""
    rows, worst, wz = [], 0.0, 0.0
    fv = pull * math.sin(math.radians(phi_deg))
    for z in [i * size[2] / 10 for i in range(11)]:
        A, sb, I, smin, smax = section_props(root_section(z, size))
        sig = pull * (arm - z) * (sb - smin) / I + fv / A
        rows.append({"z_mm": round(z, 2), "area_mm2": round(A, 1), "I_mm4": round(I, 1), "tension_fibre_mm": round(sb - smin, 2),
                     "stress_MPa": round(sig, 2)})
        if sig > worst:
            worst, wz = sig, z
    A, sb, I, smin, smax = section_props(root_section(0.0))
    old = pull * arm * (sb - smin) / I
    return {"rows": rows, "max_MPa": worst, "max_z": wz, "no_rib_root_MPa": old}


def inside(shape, p):
    return shape.is_inside(Vector(*p))


def load_model():
    spec = importlib.util.spec_from_file_location("ac2_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def nominal(mod):
    p = {k: v["value"] for k, v in mod.INPUTS.items()}
    p.update({k: v["value"] for k, v in mod.ASSUMPTIONS.items()})
    return p


def posed_bridge(br, slot_x, turned=False, shift=0.0):
    s = Rot(0, 0, 180) * br if turned else br
    return Pos(slot_x + shift, 0, 0) * s


def assembly_checks(parts):
    board, R = parts["board"], {"fits": [], "checks": [], "poses": []}

    def ok(name, cond, detail):
        R["checks"].append({"check": name, "ok": bool(cond), "detail": detail})
        assert cond, f"{name}: {detail}"

    # ---------------------------------------------------------------- 1. fits, nominal and +-0.15
    for var, foot_t in (("bridge", M.BRIDGE_T), ("bridge_S", M.BRIDGE_T - M.FOOT_S_DELTA)):
        c = M.SLOT_W - foot_t
        lo, hi = c - TOL, c + TOL
        R["fits"].append({"joint": f"{var} foot in a slot (x)", "class": "location" if var == "bridge" else "free",
                          "params": "SLOT_W = BRIDGE_T + SLOT_CLR" + (", FOOT_S_DELTA" if var != "bridge" else ""),
                          "nominal": round(c, 3), "worst_tight": round(lo, 3), "worst_loose": round(hi, 3),
                          "adjust": "bridge S if tight; a folded paper strip if loose"})
        ok(f"{var}_slot_x", c > 0 and lo >= -0.0001, f"slot {M.SLOT_W:.2f} for foot {foot_t:.2f}: clearance {c:.2f} (worst {lo:.2f})")
    c = M.SLOT_L - M.FOOT_L
    R["fits"].append({"joint": "bridge foot along the slot (y)", "class": "free", "params": "SLOT_LEN_CLR", "nominal": c,
                      "worst_tight": round(c - TOL, 3), "worst_loose": round(c + TOL, 3), "adjust": "none needed"})
    ok("slot_y", c - TOL > 0.3, f"slot {M.SLOT_L} for foot {M.FOOT_L}")
    ok("foot_depth", M.FOOT_D + TOL < M.BOARD_T, f"foot {M.FOOT_D} in a {M.BOARD_T} board: never reaches the box")
    ok("bridge_rests_on_ends", M.BRIDGE_W / 2 > M.SLOT_L / 2 + 3.0, f"bridge ends {M.BRIDGE_W / 2 - M.SLOT_L / 2:.2f} mm past the slot each side")
    neck_clr = M.NECK_H - M.BAND_W_MAX
    R["fits"].append({"joint": "rubber band on a post neck (bought: band up to 8 mm wide)", "class": "bought object",
                      "params": "NECK_H, BAND_W_MAX, POST_D", "nominal": neck_clr, "worst_tight": round(neck_clr - TOL, 3),
                      "worst_loose": round(neck_clr + TOL, 3), "adjust": "the band check (at most 8 mm wide)"})
    ok("neck_takes_band", neck_clr - TOL >= 0.5, f"neck {M.NECK_H} for bands up to {M.BAND_W_MAX} wide")
    lip = (M.CAP_D - M.POST_D) / 2
    ok("lip_over_band", lip >= max(BAND_THK), f"lip {lip} mm over the neck >= thickest band {max(BAND_THK)}")
    lip_deg = math.degrees(math.atan2(lip, M.CAP_UNDER_H))
    ok("lip_printable", lip_deg <= 45.0, f"lip underside {lip_deg:.1f} deg from vertical")

    # ---------------------------------------------------------------- 2. holes and interfaces on the exported solids
    for k, xs in M.SLOTS.items():
        ok(f"slot_{k}_open", not inside(board, (xs, 0, -M.BOARD_T / 2)) and not inside(board, (xs, M.SLOT_L / 2 - 0.2, -0.2)),
           f"slot {k} is open through the board at x = {xs}")
        ok(f"slot_{k}_walls", inside(board, (xs + M.SLOT_W / 2 + 0.3, 0, -M.BOARD_T / 2)) and inside(board, (xs - M.SLOT_W / 2 - 0.3, 0, -M.BOARD_T / 2)),
           "plastic just outside the slot")
    for k in M.POST_X:
        x, y = M.POST_X[k], M.POST_Y[k]
        bx, by = -math.cos(math.radians(M.RIB_DIR[k])), -math.sin(math.radians(M.RIB_DIR[k]))   # the back: where the band wraps
        ok(f"post_{k}", inside(board, (x, y, M.NECK_H / 2)) and not inside(board, (x + bx * (M.POST_D / 2 + 0.2), y + by * (M.POST_D / 2 + 0.2), M.NECK_H / 2))
           and inside(board, (x + bx * (M.CAP_D / 2 - 0.3), y + by * (M.CAP_D / 2 - 0.3), M.NECK_H + M.CAP_UNDER_H + M.CAP_TOP_T / 2))
           and not inside(board, (x + bx * (M.POST_D / 2 + 0.3), y + by * (M.POST_D / 2 + 0.3), M.NECK_H - 0.1))
           and not inside(board, (x - bx * (M.POST_D / 2 + 0.3), y - by * (M.POST_D / 2 + 0.3), M.NECK_H - 0.1)),
           f"post {k}: neck {M.POST_D} mm to {M.NECK_H} mm, lip and cap {M.CAP_D} mm")
    for var in ("bridge", "bridge_S"):
        br = parts[var]
        ok(f"{var}_crest", inside(br, (0, 0, M.CREST - 0.05)) and not inside(br, (0, 0, M.CREST + 0.05))
           and not inside(br, (0, M.GROOVE_W / 2 - 0.3, M.CREST + 0.05)) and inside(br, (0, M.BRIDGE_W / 2 - 1.5, M.CREST + M.GROOVE_D - 0.3)),
           f"groove floor (the top edge) at {M.CREST} mm, {M.GROOVE_W} mm wide, cheeks to {M.CREST + M.GROOVE_D}")
        ok(f"{var}_ridge", inside(br, (M.RIDGE_FLAT / 2 - 0.05, 0, M.CREST - 0.02)) and not inside(br, (M.RIDGE_FLAT / 2 + 0.15, 0, M.CREST - 0.05)),
           f"ridge flat {M.RIDGE_FLAT} mm on x = 0")

    # ---------------------------------------------------------------- 3. posed assembly: bridge in every slot, both ways round, M and S
    ridge = {}
    for var in ("bridge", "bridge_S"):
        br = parts[var]
        foot_t = M.BRIDGE_T - (M.FOOT_S_DELTA if var == "bridge_S" else 0.0)
        foot_c = -M.BRIDGE_T / 2 + foot_t / 2          # foot centre relative to the ridge
        play = (M.SLOT_W - foot_t) / 2
        for k, xs in M.SLOTS.items():
            for turned in (False, True):
                fc = -foot_c if turned else foot_c
                for sh in (-play + 0.01, 0.0, play - 0.01):
                    pb = posed_bridge(br, xs - fc + sh, turned)
                    v = (board & pb).volume
                    ok(f"{var}_in_slot_{k}_{'turned' if turned else 'as_drawn'}_{sh:+.2f}", v < 1.0, f"overlap {v:.3f} mm3")
                xr = [xs - fc - play, xs - fc + play]
                ridge.setdefault(k, []).extend(xr)
            R["poses"].append({"state": f"{var} in slot {k}", "ridge_x_range": [round(min(ridge[k]), 3), round(max(ridge[k]), 3)]})
    for k, xs in M.SLOTS.items():
        lo, hi = min(ridge[k]), max(ridge[k])
        ok(f"slot_{k}_length", abs(lo - xs) <= 0.5 and abs(hi - xs) <= 0.5, f"top edge at {lo:.3f}..{hi:.3f} (tolerance 0.5)")

    # ---------------------------------------------------------------- band paths (bought object) and the lip
    mod = load_model()
    p0 = nominal(mod)
    seat_hi = M.NECK_H - min(BAND_THK) / 2          # band climbed to the lip: its edge in the neck-lip corner (thin band: middle ~ here)
    seats = {"foot": M.BAND_SEAT_FOOT, "lip": seat_hi}
    rb = M.POST_D / 2
    worst_phi, worst_clear, groove_need = 0.0, 1e9, 0.0
    for post in ("A", "B"):
        xp, yp = M.POST_X[post], M.POST_Y[post]
        for k, xs in M.SLOTS.items():
            for sn, seat in seats.items():
                rise = M.CREST - seat
                phi = max(math.degrees(math.atan2(rise, xs)), math.degrees(math.atan2(rise, xp - xs)))
                worst_phi = max(worst_phi, phi)
                for t in BAND_THK:
                    for side in (1, -1):
                        y0 = side * (rb + t / 2)
                        y1 = yp + side * (rb + t / 2)
                        yb = y0 + (y1 - y0) * xs / xp
                        groove_need = max(groove_need, abs(yb) + M.BAND_W_MAX / 2)
                        if post == "B":   # strand passing post A (x 114..126): plan distance to A's cap
                            for xa in [M.POST_X["A"] + d for d in (-M.CAP_D / 2, 0, M.CAP_D / 2)]:
                                y = y0 + (y1 - y0) * xa / xp
                                z = seat + rise * (xp - xa) / (xp - xs)
                                dyc = abs(y - M.POST_Y["A"]) - M.CAP_D / 2 - M.BAND_W_MAX / 2
                                worst_clear = min(worst_clear, dyc)
    lip_deg = math.degrees(math.atan2((M.CAP_D - M.POST_D) / 2, M.CAP_UNDER_H))
    ok("lip_push", worst_phi < 90.0 - lip_deg - 5.0,
       f"steepest pull {worst_phi:.1f} deg above the board; the lip's underside is {90 - lip_deg:.1f} deg: the band is pushed back into the neck corner")
    # root ribs: on the front of each post (towards the pull), clear of both strands, the band's side (back) left bare
    rib_clear = 1e9
    for k in M.POST_X:
        x, y = M.POST_X[k], M.POST_Y[k]
        th = math.radians(M.RIB_DIR[k]); ux, uy = math.cos(th), math.sin(th)
        targets = [("A", M.POST_X["A"], M.POST_Y["A"]), ("B", M.POST_X["B"], M.POST_Y["B"])] if k == "start" else [(k, 0.0, 0.0)]
        for _, xt, yt in targets:
            for t in BAND_THK:
                for side in (1, -1):
                    # strand in plan: from this post's side (offset rb + t/2 across the line to the far post) to the far post's side
                    dx, dy = xt - x, yt - y; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
                    o = side * (rb + t / 2)
                    for f in [i / 20 for i in range(21)]:
                        sx = (x + o * nx) + f * (M.RIB[k][1] + rb) * dx / L
                        sy = (y + o * ny) + f * (M.RIB[k][1] + rb) * dy / L
                        lat = abs(-(sx - x) * uy + (sy - y) * ux)          # across the rib's middle line
                        rib_clear = min(rib_clear, lat - t / 2 - M.RIB[k][0] / 2)
        ok(f"rib_{k}_on_solid", inside(board, (x + ux * (rb + 1.0), y + uy * (rb + 1.0), 1.0))
           and not inside(board, (x + ux * (rb + M.RIB[k][1] + 0.3), y + uy * (rb + M.RIB[k][1] + 0.3), 0.2)),
           f"post {k}: rib {M.RIB[k][1]} mm out from the neck towards the pull")
        ok(f"rib_{k}_back_bare", not inside(board, (x - ux * (rb + 0.3), y - uy * (rb + 0.3), 0.5))
           and not inside(board, (x + uy * (rb + 0.3), y - ux * (rb + 0.3), 0.5))
           and not inside(board, (x + ux * (rb + 0.3), y + uy * (rb + 0.3), M.RIB[k][2] + 0.3)),
           f"post {k}: the neck is bare where the band wraps (back and sides) and above the rib")
    ok("rib_clears_strands", rib_clear >= 1.0, f"each strand passes the root ribs with {rib_clear:.2f} mm to spare (bands 0.6-2 mm thick)")
    ok("band_to_B_clears_A", worst_clear > 1.0, f"band to post B passes post A's cap with {worst_clear:.2f} mm to spare (an 8 mm band lying flat)")
    ok("groove_holds_band", groove_need <= M.GROOVE_W / 2, f"band needs |y| <= {groove_need:.2f} on the bridge; groove floor half-width {M.GROOVE_W / 2}")
    R["band"] = {"steepest_pull_deg": round(worst_phi, 1), "lip_underside_deg_from_horizontal": round(90 - lip_deg, 1),
                 "band_to_B_clear_of_A_mm": round(worst_clear, 2), "rib_strand_clear_mm": round(rib_clear, 2), "groove_half_need_mm": round(groove_need, 2)}

    # no bridge: the band lies on the board between start post and post A (the planned thup): nothing in its way
    for xs in M.SLOTS.values():
        ok("flat_band_path_clear", not inside(board, (xs + M.SLOT_W, M.POST_Y["A"] * (xs + M.SLOT_W) / M.POST_X["A"], 0.3)),
           "nothing on the board top between the start post and post A")

    # ---------------------------------------------------------------- 5. mechanism: model numbers on the CAD geometry
    p = dict(p0)
    p.update({"L90": M.SLOTS["90"], "L60": M.SLOTS["60"], "L30": M.SLOTS["30"], "xA": M.POST_X["A"], "xB": M.POST_X["B"],
              "post_d": M.POST_D, "crest": M.CREST, "seat": M.BAND_SEAT_FOOT})
    for kk in ("L90", "L60", "L30", "xA", "xB", "post_d", "crest", "seat"):
        ok(f"model_input_{kk}", abs(p[kk] - p0[kk]) < 1e-9, f"CAD {p[kk]} = model.py {p0[kk]}")
    steps = {}
    for sn, seat in seats.items():
        q = dict(p, seat=seat)
        steps[sn] = {"s90_60": round(mod.step(90, 60, q), 2), "s60_30": round(mod.step(60, 30, q), 2),
                     "s90_30": round(mod.step(90, 30, q), 2),
                     "sAB_60": round(mod.semis(mod.freq(60, q["xB"], q), mod.freq(60, q["xA"], q)), 2),
                     "stretch_A_90": round(mod.stretch(90, q["xA"], q), 3), "stretch_B_90": round(mod.stretch(90, q["xB"], q), 3),
                     "middle_height_mm": {k: round((seat + M.CREST) / 2, 2) for k in M.SLOTS}}
    # sideways offset of posts A and B: share added to a strand (lengths are along the board)
    off = max(math.hypot(M.POST_X[k], M.POST_Y[k]) / M.POST_X[k] - 1 for k in ("A", "B"))
    ok("offset_small", off < 0.005, f"post offset adds {100 * off:.3f} % to a strand")
    R["model"] = {"steps_semitones": steps, "offset_share": round(off, 5)}

    # loads (model estimate): tension per strand, pull on a post, push on the bridge, post root stress
    lam = max(mod.stretch(90, M.POST_X["B"], dict(p, F=60.0)), mod.stretch(30, M.POST_X["B"], dict(p, F=60.0)))
    lam_n = mod.stretch(60, M.POST_X["A"], p)
    T = lambda E, A, l: E / 3.0 * A * (l - 1.0 / l ** 2)      # neo-Hookean, N (E in MPa, A in mm^2)
    T_nom, T_max = T(1.5, 3.0, lam_n), T(3.0, max(BAND_AREA), lam)
    post_pull = 2 * T_max
    # moment arm: the band pushed up into the neck-lip corner (its top edge at NECK_H). A band of width w and cross-section
    # A <= min(BAND_AREA max, w x BAND_THK max) pulls in proportion to A at a middle NECK_H - w/2: the worst product is the
    # narrowest band that still has the largest cross-section (9 mm^2 at 2 mm thick: 4.5 mm wide, middle 6.75 mm up).
    ws = [1.0 + 0.05 * i for i in range(int((M.BAND_W_MAX - 1.0) / 0.05) + 1)]
    w_arm = max(ws, key=lambda w: min(max(BAND_AREA), w * max(BAND_THK)) * (M.NECK_H - w / 2))
    arm = M.NECK_H - w_arm / 2
    roots = {}
    for k in M.POST_X:
        sec = root_sections(arm, post_pull, worst_phi, M.RIB[k])
        top = root_sections(M.NECK_H, post_pull, worst_phi, M.RIB[k])     # the old, harsher arm (pull at the lip), for the record
        roots[k] = {"rib_w_l_h_mm": list(M.RIB[k]), "stress_MPa": round(sec["max_MPa"], 2), "worst_height_mm": round(sec["max_z"], 2),
                    "margin": round(PLA_Z_MPA / sec["max_MPa"], 2), "margin_pull_at_lip_top": round(PLA_Z_MPA / top["max_MPa"], 2),
                    "sections": sec["rows"]}
    sig_old = sec["no_rib_root_MPa"]
    sig_old_top = top["no_rib_root_MPa"]
    worst_k = min(roots, key=lambda k: roots[k]["margin"])
    sig, margin = roots[worst_k]["stress_MPa"], roots[worst_k]["margin"]
    phi1 = math.atan2(M.CREST - M.BAND_SEAT_FOOT, 90.0); phi2 = math.atan2(M.CREST - M.BAND_SEAT_FOOT, M.POST_X["A"] - 90.0)
    down = 2 * T_max * (math.sin(phi1) + math.sin(phi2))
    R["loads"] = {"stretch_nominal_A_60": round(lam_n, 2), "stretch_max": round(lam, 2), "tension_nominal_N": round(T_nom, 1),
                  "tension_max_N": round(T_max, 1), "post_pull_max_N": round(post_pull, 1), "post_root_stress_MPa": round(sig, 1),
                  "post_root_margin": round(margin, 2), "post_root_worst_post": worst_k, "arm_mm": round(arm, 2),
                  "arm_band_width_mm": round(w_arm, 2), "steepest_pull_deg": round(worst_phi, 1),
                  "post_root_stress_without_rib_MPa": round(sig_old, 1), "post_root_margin_without_rib": round(PLA_Z_MPA / sig_old, 2),
                  "post_root_stress_without_rib_pull_at_lip_top_MPa": round(sig_old_top, 1),
                  "pla_across_layers_MPa_assumed": PLA_Z_MPA, "skin_mm": SKIN, "posts": roots,
                  "bridge_down_max_N": round(down, 1), "bridge_down_nominal_N": round(2 * T_nom * (math.sin(phi1) + math.sin(phi2)), 1)}
    for k in M.POST_X:
        ok(f"post_{k}_root_margin", roots[k]["margin"] >= ROOT_MARGIN_MIN,
           f"post {k} root {roots[k]['stress_MPa']:.1f} MPa at the worst band ({post_pull:.0f} N, middle {arm:.2f} mm up, "
           f"pull {worst_phi:.0f} deg up; worst section {roots[k]['worst_height_mm']} mm up; {sig_old:.1f} MPa without a rib): "
           f"margin {roots[k]['margin']:.2f} on {PLA_Z_MPA} MPa across layers (assumed), target >= {ROOT_MARGIN_MIN}")

    # the start post's rib and a pluck: the plucked part starts at the start post. With the swing envelope of model.py
    # (swing x sin(pi x / L), x from the zero), find the smallest swing at the pluck point that brings a strand onto the rib,
    # wherever the rib's top is above the strand's lowest edge (an 8 mm band on edge: (crest - 4) x / L).
    w, l, h = M.RIB["start"]
    a_star = 1e9
    for xs in M.SLOTS.values():
        for t in BAND_THK:
            for tgt in ("A", "B"):
                for i in range(101):
                    xx = rb + l * i / 100
                    if h * (1 - (xx - rb) / l) <= (M.CREST - M.BAND_W_MAX / 2) * xx / xs:
                        continue
                    lat = rb + t / 2 - abs(M.POST_Y[tgt]) * xx / M.POST_X[tgt] - t / 2 - w / 2
                    a_star = min(a_star, lat / math.sin(math.pi * xx / xs))
    sw = mod.ASSUMPTIONS["swing"]
    R["loads"]["start_rib_touch_swing_mm"] = round(a_star, 1)
    ok("rib_start_no_buzz", a_star >= sw["value"] + 1.0,
       f"a strand reaches the start post's rib only with a swing of {a_star:.1f} mm or more towards the other strand "
       f"(model swing {sw['value']} mm nominal, {sw['range'][1]} mm at most; the other strand is 8 mm away)")
    # ---------------------------------------------------------------- 7. mass sanity is in cad_check; 8. retention
    ok("bridge_retained", M.FOOT_D >= 4.0 and (M.SLOT_W - M.BRIDGE_T) / M.FOOT_D < 0.06,
       "the bridge's foot sits 4.5 mm deep in its slot (it leans at most "
       f"{math.degrees(math.atan2(M.SLOT_W - M.BRIDGE_T + TOL, M.FOOT_D)):.1f} deg); the band presses it down")
    R["retention"] = {"bridge": "foot 4.5 mm deep in a through slot, and the band pressing it down; lifted straight up by hand",
                      "band": "round the neck under a 12 mm cap with a 42 deg lip; stretched over the cap by hand to take it off",
                      "board": "lies flat on the box (no raised load); nothing stands on it but the bridge"}
    json.dump(R, open(os.path.join(CAD, "assembly_checks.json"), "w"), indent=1)
    return R


def write_outputs(parts, R):
    cm = os.path.join(CAD, "check_mesh.json")
    cmj = json.load(open(cm)) if os.path.exists(cm) else None
    grams = {os.path.basename(q["file"])[:-4]: q for q in cmj["parts"]} if cmj else {}
    bb = lambda n: [round(v, 2) for v in (lambda b: (b.size.X, b.size.Y, b.size.Z))(M.to_print(n, parts[n]).bounding_box())]
    pj = [
        {"id": "board", "name": "board", "qty": 1, "bbox_mm": bb("board"), "min_wall_mm": M.BOARD_T, "role": "frame",
         "load_path": True, "small": False,
         "marks": ["numbers 0, 30, 60, 90 cut 0.6 mm deep, 5 mm tall, in a row on the child's side (y = -25), each in line with its slot (0 at the start post)",
                   "letter A beside post A (y = +22), letter B in the number row in line with post B",
                   "three through slots (3.8 x 28.5 mm) at 30, 60 and 90 mm from the start post's middle"],
         "print_face": M.PRINT_FACE["board"]},
        {"id": "bridge", "name": "bridge", "qty": 1, "bbox_mm": bb("bridge"), "min_wall_mm": M.BRIDGE_T, "role": "moving (sets the plucked length)",
         "load_path": True, "small": False,
         "marks": ["letter M cut 0.6 mm deep, 5 mm tall, on one big face", "groove 34 mm wide, 1.5 mm deep in its top edge (both sides of the band go in it)"],
         "print_face": M.PRINT_FACE["bridge"]},
    ]
    json.dump(pj, open(os.path.join(CAD, "parts.json"), "w"), indent=1)
    variants = [{"id": "bridge_S", "of": "bridge", "file": "out/bridge_S", "bbox_mm": bb("bridge_S"), "marks": ["letter S"],
                 "differs": "foot 0.15 mm thinner (3.45 mm; free fit 0.35 in a 3.80 slot)",
                 "help_row": "The bridge won't go in (fit: tight) -> never force it; a grown-up prints the bridge S before the next session",
                 "print_face": M.PRINT_FACE["bridge_S"]},
                {"id": "paper_strip", "of": "slot", "file": None, "differs": "a folded strip of paper in the slot (no print)",
                 "help_row": "The bridge leans or falls over (fit: loose) -> fold a strip of paper into the slot"}]
    json.dump(variants, open(os.path.join(CAD, "variants.json"), "w"), indent=1)

    # features (board coordinates; bridge features also in its own frame: ridge on x = 0, board top z = 0)
    fe = []
    add = lambda part, f, xyz, face: fe.append({"part": part, "feature": f, "xyz": [round(v, 2) for v in xyz], "face": face})
    add("board", "zero", (0, 0, 0), "the zero: middle of the start post at the board's top face; every length is along +x from here")
    for k in M.POST_X:
        x, y = M.POST_X[k], M.POST_Y[k]
        nm = "start_post" if k == "start" else f"post_{k}"
        add("board", f"{nm}_foot", (x, y, M.BAND_SEAT_FOOT), f"{nm.replace('_', ' ')}: where the band sits (neck foot, 8 mm neck)")
        add("board", f"{nm}_lip", (x + M.POST_D / 2, y, M.NECK_H), f"{nm.replace('_', ' ')}: corner under the lip (the highest the band can climb)")
        th = math.radians(M.RIB_DIR[k])
        add("board", f"{nm}_rib", (x + math.cos(th) * (M.POST_D / 2 + M.RIB[k][1] / 2), y + math.sin(th) * (M.POST_D / 2 + M.RIB[k][1] / 2), M.RIB[k][2] / 2),
            f"{nm.replace('_', ' ')}: root rib on the front of the post (towards the bridge, between the band's two strands; the band never sits on it)")
        add("board", f"{nm}_cap_top", (x, y, M.NECK_H + M.CAP_UNDER_H + M.CAP_TOP_T), f"{nm.replace('_', ' ')}: top of the 12 mm cap")
    for k, xs in M.SLOTS.items():
        add("board", f"slot_{k}", (xs, 0, 0), f"slot {k}: middle of the slot on the top face (the bridge's top edge stands over this line)")
        add("board", f"number_{k}", (xs, M.NUM_Y, 0), f"cut number {k} on the child's side, in line with slot {k}")
        add("board", f"band_check_mark_{k}", (xs, 0, 0), f"band check: mark {k} is slot {k}")
        add("board", f"pluck_point_{k}", (xs / 2, 0, (M.BAND_SEAT_FOOT + M.CREST) / 2), f"middle of the plucked part with the bridge in slot {k} (pluck here)")
    add("board", "number_0", (0, M.NUM_Y, 0), "cut number 0 in line with the start post")
    add("board", "letter_A", (M.POST_X["A"], M.LETTER_A_Y, 0), "letter A beside post A (far side)")
    add("board", "letter_B", (M.POST_X["B"], M.NUM_Y, 0), "letter B in the number row, in line with post B")
    for nm, (x, y) in {"corner_start_child": (M.BOARD_X0, -M.BOARD_W / 2), "corner_far_child": (M.BOARD_X1, -M.BOARD_W / 2),
                       "corner_far_back": (M.BOARD_X1, M.BOARD_W / 2), "corner_start_back": (M.BOARD_X0, M.BOARD_W / 2)}.items():
        add("board", nm, (x, y, 0), "top corner of the board")
    add("bridge", "top_edge", (0, 0, M.CREST), "bridge's top edge (groove floor) when standing: 20 mm above the board; the band crosses here")
    add("bridge", "groove_ends", (0, M.GROOVE_W / 2, M.CREST), "one end of the groove (the other at -y): both sides of the band lie between")
    add("bridge", "foot", (0, 0, -M.FOOT_D / 2), "foot (drops into a slot)")
    add("bridge", "ends", (0, M.BRIDGE_W / 2, 0), "one end of the bridge resting on the board (the other at -y)")
    add("bridge", "letter", (M.BRIDGE_T / 2, 0, M.BRIDGE_LETTER_Z), "letter M (S on bridge S) on one big face")
    fe.append({"part": "bridge", "feature": "bridge_way_round", "xyz": [0, 0, round(M.CREST, 2)], "face": "how the bridge goes into a slot",
               "text": "foot down, groove up, its long side across the board; either face can look at you"})
    fe.append({"part": "board", "feature": "post_foot", "xyz": [0, 0, M.BAND_SEAT_FOOT], "face": "where the band sits on a post",
               "text": "on the post's neck, under its wide top"})
    json.dump(fe, open(os.path.join(CAD, "features.json"), "w"), indent=1)

    S = R["model"]["steps_semitones"]
    poses = {"frame": "board coordinates, mm: x = 0 the start post's middle (the zero), +x towards posts A and B; z = 0 the board's top face; "
                      "the child sits at -y (numbers read upright from there); the start post is on the child's LEFT",
             "board": {"lies": "flat, posts up, on top of the empty box (box on its biggest side); bottom face on the box",
                       "child_side": "-y (the row of numbers 0, 30, 60, 90 and B)", "start_post_on": "the child's left"},
             "bridge": {"goes_in": "foot down into a slot, groove up, its 44 mm length across the board (along y); either big face can face the start post (both ways round give the same length)",
                        **{f"in_slot_{k}": {"ridge_x": v, "ridge_z": M.CREST} for k, v in M.SLOTS.items()}},
             "band": {"loop": "one band: one end round the start post's neck, the other round post A's neck (Try this too: post B's); both sides of the band run side by side",
                      "seat": f"at the foot of each post ({M.BAND_SEAT_FOOT} mm); it may climb to the lip ({round(M.NECK_H - min(BAND_THK) / 2, 1)} mm) and no higher",
                      "no_bridge": "lies on the board between the posts (the thup)",
                      "with_bridge": "both sides in the bridge's groove, 20 mm up; the plucked part is between the start post and the bridge",
                      "post_A": [M.POST_X["A"], M.POST_Y["A"]], "post_B": [M.POST_X["B"], M.POST_Y["B"]]},
             "print_from_assembly": {"board": "Pos(0, 0, BOARD_T)", "bridge": "Rot(0, -90, 0), then laid on the bed (its -x face down)"}}
    json.dump(poses, open(os.path.join(CAD, "assembly_poses.json"), "w"), indent=1)

    ridge = {pz["state"]: pz["ridge_x_range"] for pz in R["poses"]}
    tot = cmj["summary"]["total_grams"] if cmj else None
    oracle = {
        "zero": "middle (axis) of the start post; every length along the board (x)",
        "slot_90": M.SLOTS["90"], "slot_60": M.SLOTS["60"], "slot_30": M.SLOTS["30"],
        "slot_top_edge_range_mm": {k: ridge[f"bridge in slot {k}"] for k in M.SLOTS},
        "slot_top_edge_range_bridge_S_mm": {k: ridge[f"bridge_S in slot {k}"] for k in M.SLOTS},
        "band_short": M.SLOTS["60"], "band_long": M.SLOTS["90"],
        "band_width": M.BAND_W_MAX, "post_neck_height_mm": M.NECK_H,
        "ear_distance": 30, "ear_distance_note": "not a CAD number: the contract's listening position, kept",
        "mass": round(tot) if tot is not None else None,
        "mass_g": round(tot) if tot is not None else None,
        "print_h": round(cmj["summary"]["total_hours"], 1) if cmj else None,
        "plates_220": 1, "plates_180": cmj["summary"]["a1mini"]["plates"] if cmj else None,
        "post_A_mm": M.POST_X["A"], "post_B_mm": M.POST_X["B"], "post_A_sideways_mm": M.POST_Y["A"], "post_B_sideways_mm": M.POST_Y["B"],
        "post_neck_d_mm": M.POST_D, "post_cap_d_mm": M.CAP_D, "post_height_mm": M.NECK_H + M.CAP_UNDER_H + M.CAP_TOP_T,
        "bridge_top_edge_height_mm": M.CREST, "band_seat_foot_mm": M.BAND_SEAT_FOOT, "band_seat_highest_mm": round(M.NECK_H - min(BAND_THK) / 2, 2),
        "plucked_part_mm": {k: v for k, v in M.SLOTS.items()},
        "pluck_point_mm": {k: v / 2 for k, v in M.SLOTS.items()},
        "plucked_middle_height_mm": round((M.BAND_SEAT_FOOT + M.CREST) / 2, 2),
        "half_of_60": M.SLOTS["60"] / 2 == M.SLOTS["30"],
        "steps_semitones_band_at_foot": S["foot"], "steps_semitones_band_at_lip": S["lip"],
        "procedure": "the child's procedure on the CAD: the bridge posed in each slot (M and S, both ways round, pushed to either side of the slot's play); "
                     "its top edge's x read from the start post's axis; semitones from experiments/AC-2/model.py at nominal assumptions on the CAD "
                     "numbers, with the band at the post foot (model seat) and climbed to the lip",
        "profile_pluck": ["no bridge: band on the board, a thup", "bridge in slot 90: a note", "slot 60: higher", "slot 30: higher again (about the 60 note, one octave up)"],
        "loads_model_estimate": R["loads"],
        "cer_evidence": {"lengths_mm": [90, 60, 30], "half_of_60": "30 is half of 60",
                         "expected_steps_semitones": {"90_to_60": S["foot"]["s90_60"], "60_to_30": S["foot"]["s60_30"]}},
    }
    json.dump(oracle, open(os.path.join(CAD, "oracle.json"), "w"), indent=1)
    rows = {"board": ["board (start post, posts A and B with lipped caps and root ribs, slots 90 / 60 / 30, cut numbers)", "1", "bottom on the bed, posts up"],
            "bridge": ["bridge (fin with foot and grooved top edge, letter M)", "1", "lying flat on its unmarked face"],
            "bridge_S": ["bridge S (fit variant: foot 0.15 mm thinner, letter S), only if the bridge is tight", "0 (1 if needed)", "lying flat on its unmarked face"]}
    json.dump(rows, open(os.path.join(CAD, "notes_rows.json"), "w"), indent=1)
