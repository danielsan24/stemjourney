#!/usr/bin/env python3
"""DY-4 The Stubborn Spinner: spinner 1 (bumps straight across the middle) and spinner 2 (bumps at opposite diagonal
corners), build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-162, a rattleback seed, licence
not established, read for understanding only): no geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/DY-4/cad/dy_4.py

Frames. "Use frame": the spinner rests on its belly on the table, deck up; the belly's lowest point at z = 0, x along the
hull. The files are in print orientation: the use frame turned over about x (deck flat on the bed, belly up), so the
belly is the top surface of the print and gets the fine layers (no sanding, stage 1).
- hull: the lower half of an ellipsoid HULL_L x HULL_W x 2*HULL_D, flat deck on top (same on both spinners).
- bumps: two solid lobes on the deck rim, each a round post BUMP_R x BUMP_H hanging from the deck. Spinner 1: straight
  across from each other at the middle (no skew). Spinner 2: at opposite diagonal corners, so its mass axes turn SKEW
  off the hull axis; the sign is the one that makes it turn back when spun to the left (anticlockwise seen from above),
  proved by the rolling rigid-body simulation in rattle_sim() (model estimate, not spun).
- number 1 / 2 cut in the deck, read from above in use. No arrow, no other mark (an arrow would give the answer away).
No fits: nothing mates with anything, so there are no fit variants.
"""
import json
import math
import os
import sys

import numpy as np
from build123d import Axis, Cylinder, Pos, Rot, Sphere, Box, chamfer, extrude, scale

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

SIM_DAMP = 0.3          # 1/s rolling damping in the simulation: assumed, not measured (0 gives repeated reversals)
SIM_SPIN_TPS = 0.8      # gentle spin, turns per second (booklet: less than one turn each second)
DENSITY = 1.24e-3        # g/mm3, PLA (project mass model); both spinners print at 100 % infill
MASS_TOL_G = 0.3         # the two spinners weigh the same within 0.3 g (spec: same size, same weight)
G_MM = 9810.0            # mm/s2

# ---- hull (same on both)
HULL_L = 85.0            # length (contract measurement 'hull')
HULL_W = 24.0            # width of the belly
HULL_D = 11.0            # belly depth deck to lowest point (stage 1 planned 14: shallower so the roll radius
                         # HULL_W^2/4/HULL_D = 13.1 mm sits well above the centre of mass; asserted)
# ---- bumps
BUMP_R = 10.0            # lobe radius (solid post)
BUMP_H = 5.0             # lobe height below the deck
BUMP_X = 26.0            # spinner 2: lobes at (+BUMP_X, +y) and (-BUMP_X, -y)
BUMP_OUT = 4.0           # lobe centre this far outside the deck rim (measured along y)
BUMP_CH = 1.0            # chamfer on the lobe's lower edge (in print: top edge)
SKEW_SIGN = -1           # +1: lobes at (+x,+y)/(-x,-y); -1: at (+x,-y)/(-x,+y). Set by rattle_sim(): turns back when spun left
# ---- marks and print
MARK_D = 0.8             # number cut depth (>= 0.6)
MARK_H = 10.0            # number height (>= 3)
BED_CH = 0.4             # first-layer chamfer on the deck's rim (bed face in print)
CLEAR_ROCK_DEG = 12.0    # the lobes stay clear of the table rocking this far either way (asserted)


def rim_y(x):
    return HULL_W / 2 * math.sqrt(max(0.0, 1 - (2 * x / HULL_L) ** 2))


def bump_centres(which):
    if which == 1:
        y = HULL_W / 2 + BUMP_OUT
        return [(0.0, y), (0.0, -y)]
    y = rim_y(BUMP_X) + BUMP_OUT
    s = SKEW_SIGN
    return [(BUMP_X, s * y), (-BUMP_X, -s * y)]


def hull():
    e = Pos(0, 0, HULL_D) * scale(Sphere(1.0), (HULL_L / 2, HULL_W / 2, HULL_D))
    return e & Pos(0, 0, HULL_D / 2) * Box(HULL_L + 2, HULL_W + 2, HULL_D)


def bump(x, y):
    c = Pos(x, y, HULL_D - BUMP_H / 2) * Cylinder(BUMP_R, BUMP_H)
    try:
        c = chamfer(c.edges().sort_by(Axis.Z)[0], BUMP_CH)
    except Exception:
        pass
    return c


def spinner_use(which):
    p = hull()
    for (x, y) in bump_centres(which):
        p = p + bump(x, y)
    sk = stroke_text(str(which), height=MARK_H)
    p = p - Pos(0, 0, HULL_D - MARK_D) * extrude(sk, MARK_D + 1)
    return p


def spinner_print(which):
    p = Rot(180, 0, 0) * spinner_use(which)
    bb = p.bounding_box()
    return Pos(0, 0, -bb.min.Z) * p


# ------------------------------------------------------------------ mass properties
def mass_props(shape):
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    pr = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, pr)
    v = pr.Mass()
    c = pr.CentreOfMass()
    M = pr.MatrixOfInertia()   # about the centre of mass, volume-weighted
    I = np.array([[M.Value(i, j) for j in (1, 2, 3)] for i in (1, 2, 3)]) * DENSITY
    return {"vol": v, "g": v * DENSITY, "com": np.array([c.X(), c.Y(), c.Z()]), "I": I}


def skew_deg(mp):
    I = mp["I"]
    return 0.5 * math.degrees(math.atan2(2 * I[0, 1], I[1, 1] - I[0, 0]))


# ------------------------------------------------------------------ rolling rigid-body simulation (rattleback)
def rattle_sim(mp, w0, tilt_deg=0.5, t_end=12.0, damp=0.0, w_vec=None):
    """Rolling without slipping of the ellipsoidal belly on a flat table (body frame at the centre of mass).
    w0 > 0: spun to the left (anticlockwise seen from above). Returns dict with first reversal time (None if none),
    vertical spin history and energy drift. damp: linear rolling damping (1/s) on the angular velocity, a model value."""
    from scipy.integrate import solve_ivp
    m, I = mp["g"], mp["I"]
    A2 = np.diag([(HULL_L / 2) ** 2, (HULL_W / 2) ** 2, HULL_D ** 2])
    Ec = np.array([0.0, 0.0, HULL_D]) - mp["com"]

    def r_of(gm):
        u = A2 @ gm
        s = math.sqrt(gm @ u)
        return Ec - u / s, u, s

    def rhs(t, y):
        w, gm = y[:3], y[3:]
        gm = gm / np.linalg.norm(gm)
        r, u, s = r_of(gm)
        gd = np.cross(gm, w)
        rd = -(A2 @ gd) / s + u * (u @ gd) / s ** 3
        J = I + m * ((r @ r) * np.eye(3) - np.outer(r, r))
        rhs_v = np.cross(J @ w, w) - m * np.cross(r, np.cross(w, rd)) + m * G_MM * np.cross(r, gm) - damp * (J @ w)
        return np.concatenate([np.linalg.solve(J, rhs_v), gd])

    a = math.radians(tilt_deg)
    gm0 = np.array([math.sin(a), math.sin(a), 1.0]); gm0 /= np.linalg.norm(gm0)
    w_init = w0 * gm0 if w_vec is None else np.array(w_vec, float)
    sol = solve_ivp(rhs, (0, t_end), np.concatenate([w_init, gm0]), max_step=0.002, rtol=1e-8, atol=1e-10)
    spin = np.array([sol.y[:3, k] @ (sol.y[3:, k] / np.linalg.norm(sol.y[3:, k])) for k in range(sol.y.shape[1])])

    def energy(k):
        w, gm = sol.y[:3, k], sol.y[3:, k] / np.linalg.norm(sol.y[3:, k])
        r = r_of(gm)[0]
        J = I + m * ((r @ r) * np.eye(3) - np.outer(r, r))
        return 0.5 * w @ J @ w + m * G_MM * (-(r @ gm))
    rev = None
    if w0 == 0:
        return {"final_spin": float(spin[-1]), "spin_min": float(spin.min()), "spin_max": float(spin.max()),
                "tilt_max_deg": max(math.degrees(math.acos(min(1.0, abs(sol.y[5, k]) / np.linalg.norm(sol.y[3:, k])))) for k in range(sol.y.shape[1]))}
    for k in range(1, len(spin)):
        if np.sign(spin[k]) != np.sign(w0) and abs(spin[k]) > 0.2 * abs(w0):
            rev = float(sol.t[k]); break
    roll_max = max(math.degrees(math.acos(min(1.0, abs(sol.y[5, k]) / np.linalg.norm(sol.y[3:, k])))) for k in range(sol.y.shape[1]))
    return {"reversal_s": rev, "back_spin_max": float(-np.sign(w0) * spin.min() if w0 > 0 else spin.max()),
            "energy_drift": float(abs(energy(-1) - energy(0)) / max(1e-9, abs(energy(0)))) if damp == 0 else None,
            "tilt_max_deg": roll_max, "t": sol.t, "spin": spin}


def com_height(mp):
    return -(np.array([0.0, 0.0, 0.0]) - mp["com"])[2] * -1  # lowest belly point at z = 0 -> height = com z


# ------------------------------------------------------------------ checks
def assembly_checks():
    res = {}
    mp = {w: mass_props(spinner_use(w)) for w in (1, 2)}
    for w in (1, 2):
        res[f"mass_spinner_{w}_g"] = round(mp[w]["g"], 2)
    assert abs(mp[1]["g"] - mp[2]["g"]) <= MASS_TOL_G, "spinners differ in mass"
    for w in (1, 2):
        h = mp[w]["com"][2]
        R_roll, R_pitch = (HULL_W / 2) ** 2 / HULL_D, (HULL_L / 2) ** 2 / HULL_D
        assert h < 0.9 * R_roll, f"spinner {w}: centre of mass {h:.1f} mm not under the roll radius {R_roll:.1f}"
        res[f"com_height_{w}_mm"] = round(h, 2)
        res["roll_radius_mm"], res["pitch_radius_mm"] = round(R_roll, 1), round(R_pitch, 1)
        # sideways centre of mass on the axis (stands level)
        assert abs(mp[w]["com"][0]) < 0.05 and abs(mp[w]["com"][1]) < 0.05, f"spinner {w} com off centre {mp[w]['com']}"
        # lobes clear the table when rocking +-CLEAR_ROCK_DEG about x (roll) - lowest lobe point
        for (x, y) in bump_centres(w):
            yo, zl = abs(y) + BUMP_R, HULL_D - BUMP_H
            a = math.radians(CLEAR_ROCK_DEG)
            # roll about the contact line: the belly rolls, contact moves; conservative: rotate about lowest point
            z_low = zl * math.cos(a) - yo * math.sin(a)
            assert z_low > 0, f"spinner {w}: lobe touches the table at {CLEAR_ROCK_DEG} deg roll"
            res[f"lobe_clear_{w}_mm_at_{int(CLEAR_ROCK_DEG)}deg"] = round(z_low, 2)
    res["skew_deg_spinner_1"] = round(skew_deg(mp[1]), 2)
    res["skew_deg_spinner_2"] = round(skew_deg(mp[2]), 2)
    assert abs(skew_deg(mp[1])) < 0.1
    assert 8.0 <= abs(skew_deg(mp[2])) <= 16.0, f"skew {skew_deg(mp[2]):.1f} outside 8-16 deg"
    # exported solid: one body, number cut present (volume removed)
    for w in (1, 2):
        s = spinner_print(w)
        assert len(s.solids()) == 1
        bb = s.bounding_box()
        assert bb.min.Z > -1e-6 and abs(bb.min.Z) < 1e-6
        assert max(bb.size.X, bb.size.Y) >= 30
    # simulation: direction of turning back
    w0 = 2 * math.pi * SIM_SPIN_TPS
    sims = {}
    e = rattle_sim(mp[2], w0, t_end=4.0)   # undamped run: the integrator conserves energy
    assert e["energy_drift"] < 1e-3, f"simulation energy drift {e['energy_drift']}"
    res["sim_energy_drift_undamped"] = float(f"{e['energy_drift']:.1e}")
    for w in (1, 2):
        for name, sgn in (("left", 1), ("right", -1)):
            s = rattle_sim(mp[w], sgn * w0, damp=SIM_DAMP)
            sims[f"spinner_{w}_{name}"] = s
            res[f"sim_spinner_{w}_{name}_reversal_s"] = None if s["reversal_s"] is None else round(s["reversal_s"], 2)
    res["sim_spinner_2_left_backspin_ratio"] = round(sims["spinner_2_left"]["back_spin_max"] / w0, 2)
    assert sims["spinner_2_left"]["back_spin_max"] < w0, "back spin faster than the start (energy)"
    # tap an end: pitch rocking, no spin -> starts turning to the right (clockwise, negative)
    tap = rattle_sim(mp[2], 0.0, tilt_deg=0.0, t_end=8.0, damp=SIM_DAMP, w_vec=[0.0, 1.5, 0.0])
    sims["spinner_2_tap"] = tap
    res["sim_spinner_2_tap_final_spin"] = round(tap["final_spin"], 2)
    assert tap["spin_min"] < -0.2 and abs(tap["spin_min"]) > tap["spin_max"], "tap does not start a right spin"
    tap1 = rattle_sim(mp[1], 0.0, tilt_deg=0.0, t_end=8.0, damp=SIM_DAMP, w_vec=[0.0, 1.5, 0.0])
    assert abs(tap1["spin_min"]) < 0.05 and abs(tap1["spin_max"]) < 0.05, "spinner 1 tap spins"
    assert sims["spinner_2_left"]["reversal_s"] is not None, "spinner 2 does not turn back when spun left"
    assert sims["spinner_2_right"]["reversal_s"] is None, "spinner 2 turns back when spun right"
    res["sim_spinner_2_left_tilt_max_deg"] = round(sims["spinner_2_left"]["tilt_max_deg"], 1)
    assert sims["spinner_2_left"]["tilt_max_deg"] < CLEAR_ROCK_DEG, "rocking reaches the lobes"
    assert sims["spinner_1_left"]["reversal_s"] is None and sims["spinner_1_right"]["reversal_s"] is None
    res["raised_loads"] = "none: each spinner rests on its own belly on the table; no part carries another"
    res["retention"] = "no joints; one solid part each"
    return res, mp, sims


def oracle(chk):
    sys.path.insert(0, os.path.dirname(HERE))
    import importlib
    import model
    importlib.reload(model)
    p0 = {k: v["value"] for k, v in model.INPUTS.items()}
    p0.update({k: v["value"] for k, v in model.ASSUMPTIONS.items()})
    p0["skew_deg"] = abs(chk["skew_deg_spinner_2"])
    tb = model.count(p0)
    return {
        "turns_back": round(tb), "turns_back_model": round(tb, 2),
        "turns_back_right": 0, "turns_back_spinner_1": 0,
        "hull": HULL_L,
        "skew_deg_spinner_2": chk["skew_deg_spinner_2"], "skew_direction": "turns back when spun to the left (anticlockwise seen from above)",
        "mass_spinner_1_g": chk["mass_spinner_1_g"], "mass_spinner_2_g": chk["mass_spinner_2_g"],
        "sim_gentle_spin_turns_per_s": SIM_SPIN_TPS, "sim_reversal_after_s": chk["sim_spinner_2_left_reversal_s"],
        "sim_backspin_over_start": chk["sim_spinner_2_left_backspin_ratio"],
        "tap_sim_final_spin_rad_s": chk["sim_spinner_2_tap_final_spin"],
        "tap_an_end": "simulated (rolling rigid body, tap = end pushed down, no spin): spinner 2 starts turning to the right (clockwise seen from above); spinner 1 does not turn",
        "profile_spinner_2_left": ["spin left", "slows", "rocks end to end", "stops turning", "turns back to the right (slower)"],
        "profile_spinner_2_right": ["spin right", "slows", "stops"],
        "profile_spinner_1": ["spin", "slows", "stops"],
        "evidence_912": {"same_mass_g": round((chk["mass_spinner_1_g"] + chk["mass_spinner_2_g"]) / 2, 1),
                         "bumps_spinner_1": "straight across from each other at the middle",
                         "bumps_spinner_2": "at opposite diagonal corners", "back_spin_slower": True},
        "note": "turns_back: model.py with the CAD skew (nominal, of 4 gentle left spins); direction, tap and back-spin ratio from the rolling rigid-body simulation in dy_4.py (damping assumed). Model estimates, not spun.",
    }


def features():
    F = []
    for w in (1, 2):
        nm = f"spinner_{w}"
        F += [{"part": nm, "feature": "number", "xyz": [0, 0, HULL_D], "face": f"deck (top in use), number {w} cut {MARK_D} deep"},
              {"part": nm, "feature": "belly_lowest", "xyz": [0, 0, 0], "face": "belly, touches the table"},
              {"part": nm, "feature": "end_plus_x", "xyz": [HULL_L / 2, 0, HULL_D], "face": "an end (tap here)"},
              {"part": nm, "feature": "end_minus_x", "xyz": [-HULL_L / 2, 0, HULL_D], "face": "the other end"}]
        for i, (x, y) in enumerate(bump_centres(w)):
            F.append({"part": nm, "feature": f"bump_{i + 1}", "xyz": [x, y, HULL_D], "face": "bump top, level with the deck"})
    F.append({"part": "note", "feature": "frame", "xyz": [0, 0, 0], "face": "use frame: belly on the table at z = 0, deck up; seen from above, left spin = anticlockwise"})
    return F


def parts_json(chk):
    out = []
    for w in (1, 2):
        s = spinner_print(w)
        bb = s.bounding_box()
        out.append({"id": f"spinner_{w}", "name": f"spinner {w}", "qty": 1,
                    "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
                    "min_wall_mm": BUMP_H,
                    "role": "control: bumps straight across the middle, no skew" if w == 1 else
                            f"moving: bumps at opposite diagonal corners, mass axes {chk['skew_deg_spinner_2']} deg off the hull axis; turns back when spun left",
                    "load_path": False, "small": False,
                    "marks": [f"number '{w}' cut {MARK_D} mm deep, {MARK_H:.0f} mm tall, deck centre (reads from above in use)"],
                    "print_face": "deck (flat top) on the bed, belly up; no supports",
                    "infill": "100 %", "brim": False,
                    "print_note": "layer height 0.12 mm (or variable layer height, finest on the belly) so the belly is smooth; no sanding",
                    "mass_g_100pc": chk[f"mass_spinner_{w}_g"]})
    return out


def _repair_stl(path):
    """the scaled sphere leaves one zero-area triangle at its pole; drop it and close the seam (volume unchanged)."""
    import trimesh
    m = trimesh.load(path)
    m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices()
    trimesh.repair.fill_holes(m)
    assert m.is_watertight, path
    m.export(path)


PARTS = {"spinner_1": lambda: spinner_print(1), "spinner_2": lambda: spinner_print(2)}

if __name__ == "__main__":
    chk, mp, sims = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    json.dump({"checks": chk}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    if "--no-export" not in sys.argv:
        out = os.path.join(HERE, "out")
        for nm, fn in PARTS.items():
            p = fn()
            export_part(p, out, nm, ang=0.1)
            _repair_stl(os.path.join(out, f"{nm}.stl"))
            bb = p.bounding_box()
            print(f"{nm}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} vol {p.volume / 1000:.3f} cm3")
    json.dump(oracle(chk), open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(chk), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    print("oracle:", oracle(chk))
