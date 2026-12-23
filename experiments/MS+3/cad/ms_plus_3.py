#!/usr/bin/env python3
"""MS+3 The Stretchy Weighing Scale: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry. No MS-1 part is used (see spec.md section 4).
Run:  .venv/bin/python experiments/MS+3/cad/ms_plus_3.py

Two parts, both printed flat, no supports:
  hanger   lies on a table under a heavy book. Its ridge (down in use) stops at the table edge. A paper strip hangs through
           its slot; the top rubber band hangs round its neck, held in by the wide head.
  pointer  an S-shaped double hook with two pointed tips: rubber band in the upper hook, the pot's string in the lower one.

Print frame of the hanger: x across, y outwards from the table (0 = table edge), z up, ridge on top.
World (use) frame, for figures (seen from the front, tools/cadfig.py view (elevation, 0)): x to the right, y away from the reader, into
the table (0 = table edge), z up, 0 = the hanger's upper face. hanger_in_use() and pointer_in_use(tip_z) give the posed parts.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part  # noqa: E402
import model as MODEL  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15       # +/-0.15 mm machine variation every opening is checked at

# ---------------- hanger (mm) ----------------
T = 4.0                  # plate thickness (load-bearing)
W = 66.0                 # width
TONGUE_L = 100.0         # length on the table, under the book
RIDGE_T, RIDGE_H = 3.0, 6.0   # ridge that stops at the table edge
STRIP_W = 54.0           # widest paper strip: Letter paper 216 / 4 = 54.0; A4 210 / 4 = 52.5
STRIP_T = 1.5            # 4 layers of paper with puffy folds, at most
SLOT_CLEAR_W = 2.0       # generous free fit across (paper, not a printed part)
SLOT_CLEAR_T = 1.5       # generous free fit in thickness
SLOT_W, SLOT_T = STRIP_W + SLOT_CLEAR_W, STRIP_T + SLOT_CLEAR_T
SLOT_Y = 10.5            # middle of the slot in front of the table edge
BAR = 6.0                # bar in front of the slot
NECK_W, NECK_L = 12.0, 6.0    # the band hangs round this
HEAD_W, HEAD_L = 28.0, 7.0    # wide blunt head: the band cannot slide off forwards
HEAD_R = 3.4             # rounded blunt head
CORNER_R = 6.0           # tongue corners
RAIL = 8.0               # frame round the two lightening windows
WIN_R = 4.0
BAND_CHAMFER, BAND_CHAMFER_H = 0.9, 1.2   # bevel of the neck's long edges, wide x high (steeper than 45 deg: prints on the bed face too)

# ---------------- pointer (mm) ----------------
PT = 3.2                 # thickness
HOOK_D = 9.0             # inside width of both hooks
HOOK_H = 14.0            # inside height of both hooks
HOOK_Y = 18.0            # middle of each hook above / below the tips
HOOK_WALL = 5.0
GAP = 4.0                # way in for the band or the string
BAND_W_MAX, BAND_T_MAX = 2.0, 1.1   # bands the card allows: 1-2 mm wide, about 1 mm thick
GAP_CLEAR_MIN = 1.0      # least play of the band (2 mm wide side) in the gap
TIP_HALF = 19.0          # each tip from the middle
TIP_H = 14.0             # height of the arm where it leaves the body
TIP_R = 0.6
TIP_CUT = 0.51           # what the rounding takes off the sharp tip (checked on the solid)
SEAT = HOOK_Y + HOOK_H / 2    # band's seat above the tips
P_W, P_H = HOOK_D + 2 * HOOK_WALL, 2 * (SEAT + HOOK_WALL)

# ---------------- the rest of the set-up (bought or home-kit things, not printed) ----------------
PAPER_L, FLAP = 297.0, 30.0   # A4 strip; its top 30 mm folds over onto the hanger
LOADS, LOAD_G, POT_G = 4, 40.0, 20.0

NECK_Y0 = SLOT_Y + SLOT_T / 2 + BAR
NECK_Y = NECK_Y0 + NECK_L / 2      # the band's place, in front of the table edge
NOSE = NECK_Y0 + NECK_L + HEAD_L


def hanger():
    sk = Pos(0, -TONGUE_L / 2) * RectangleRounded(W, TONGUE_L, CORNER_R)
    sk += Pos(0, (-CORNER_R - 1 + NECK_Y0) / 2) * Rectangle(W, NECK_Y0 + CORNER_R + 1)
    sk = fillet(sk.vertices().sort_by(Axis.Y)[-2:], HEAD_R)
    sk += Pos(0, NECK_Y0 + NECK_L + HEAD_L / 2) * RectangleRounded(HEAD_W, HEAD_L, HEAD_R)
    wl = (TONGUE_L - 3 * RAIL) / 2
    for k in (0, 1):
        sk -= Pos(0, -RAIL - wl / 2 - k * (wl + RAIL)) * RectangleRounded(W - 2 * RAIL, wl, WIN_R)
    sk -= Pos(0, SLOT_Y) * RectangleRounded(SLOT_W, SLOT_T, SLOT_T / 2 - 0.05)
    p = extrude(sk, amount=T)
    # the neck: bevelled long edges, so the band sits on no sharp edge; runs 1 mm into the bar and the head
    w, c, h = NECK_W / 2, BAND_CHAMFER, BAND_CHAMFER_H
    sec = Polygon((-w + c, 0), (w - c, 0), (w, h), (w, T - h), (w - c, T), (-w + c, T), (-w, T - h), (-w, h), align=None)
    p += Pos(0, NECK_Y0 + NECK_L + 1, 0) * extrude(Plane.XZ * sec, amount=NECK_L + 2)
    p += Pos(0, 0, T) * Box(W, RIDGE_T, RIDGE_H, align=(Align.CENTER, Align.MIN, Align.MIN))
    return p


def _hook():
    """the opening of the upper hook with its way in on the right"""
    o = Pos(0, HOOK_Y) * RectangleRounded(HOOK_D, HOOK_H, HOOK_D / 2 - 0.05)
    y = HOOK_Y - HOOK_H / 2 + HOOK_D / 2      # way in, at the end away from the seat
    return o + Pos(P_W / 2, y) * Rectangle(P_W, GAP)


def pointer():
    body = RectangleRounded(P_W, P_H, P_W / 2 - 0.05)
    a = P_W / 2 - 1
    tips = Polygon((-TIP_HALF - TIP_CUT, 0), (-a, -TIP_H / 2), (a, -TIP_H / 2), (TIP_HALF + TIP_CUT, 0), (a, TIP_H / 2), (-a, TIP_H / 2), align=None)
    tips = fillet([v for v in tips.vertices() if abs(v.Y) < 0.01], TIP_R)
    h = _hook()
    sk = body + tips - h - Rot(0, 0, 180) * h
    p = extrude(sk, amount=PT)
    # no sharp edge at the two seats
    e = [x for x in p.edges() if x.geom_type.name == "CIRCLE" and abs(x.radius - (HOOK_D / 2 - 0.05)) < 0.01
         and abs(x.center().Z - PT / 2) > 1 and abs(x.center().Y) > HOOK_Y]
    assert len(e) >= 4, len(e)
    return chamfer(e, 0.6)


# ================================================================ use poses
def hanger_in_use(p=None):
    return Rot(180, 0, 0) * (p or hanger())


def pointer_in_use(tip_z, p=None):
    """tips at height tip_z (negative: below the hanger's upper face), hanging under the neck"""
    return Pos(0, -NECK_Y + PT / 2, tip_z) * Rot(90, 0, 0) * (p or pointer())


def strip_box(length=PAPER_L - FLAP):
    return Pos(0, -SLOT_Y, 0) * Box(STRIP_W, STRIP_T, length, align=(Align.CENTER, Align.CENTER, Align.MAX))


def nominal():
    return EX.nominal_params(MODEL)


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P):
    out = {}
    H, Q = P["hanger"], P["pointer"]
    # 1 openings, nominal and at the machine variation
    assert SLOT_W - MACHINE_VAR > STRIP_W and SLOT_T - MACHINE_VAR > STRIP_T, "paper strip goes through the slot"
    assert GAP - MACHINE_VAR >= BAND_W_MAX + GAP_CLEAR_MIN, "band goes into the hook without force"
    assert NECK_L - MACHINE_VAR >= BAND_W_MAX + 1.0, "band lies flat on the neck"
    # 2 on the solids
    for x in (0, SLOT_W / 2 - 0.5, -SLOT_W / 2 + 0.5):
        assert not H.is_inside((x, SLOT_Y, T / 2)), "slot is open"
    assert H.is_inside((0, NECK_Y, T / 2)) and not H.is_inside((NECK_W / 2 + 1, NECK_Y, T / 2)), "neck"
    assert H.is_inside((HEAD_W / 2 - 1.5, NOSE - HEAD_L / 2, T / 2)), "head is wider than the neck"
    y_in = HOOK_Y - HOOK_H / 2 + HOOK_D / 2
    for s in (1, -1):
        assert not Q.is_inside((s * (P_W / 2 - 1), s * y_in, PT / 2)), "way into the hook is open"
        assert Q.is_inside((s * (HOOK_D / 2 + 2), s * (y_in + GAP / 2 + 1), PT / 2)), "finger of the hook"
        assert Q.is_inside((0, s * (SEAT + 2), PT / 2)) and not Q.is_inside((0, s * (SEAT - 1), PT / 2)), "seat"
    assert abs(Q.bounding_box().size.X - 2 * TIP_HALF) < 0.1, "tips reach TIP_HALF"
    assert abs(H.bounding_box().max.Y - NOSE) < 0.05 and len(H.solids()) == 1 and len(Q.solids()) == 1
    # 3 retention: how far the band must go slack before it can leave
    out["head_beyond_neck_each_side_mm"] = (HEAD_W - NECK_W) / 2
    out["hook_lip_mm"] = SEAT - (y_in + GAP / 2)
    assert out["head_beyond_neck_each_side_mm"] >= 6 and out["hook_lip_mm"] >= 6, "positive retention of band and string"
    # 4 posed assembly: empty pot, 2 and 4 loads
    nom = nominal()
    table = Pos(0, 0, -T) * Box(300, 200, 40, align=(Align.CENTER, Align.MIN, Align.MAX))
    hu, strip = hanger_in_use(H), strip_box()
    assert vol(hu, table) < 1 and vol(hu, strip) < 1 and vol(strip, table) < 1, "hanger, table and strip are clear"
    for n in (0, 2, 4):
        q = pointer_in_use(-MODEL.tip(nom, n), Q)
        assert max(vol(q, hu), vol(q, strip), vol(q, table)) < 1, f"pointer clear with {n} loads"
    out["pointer_to_paper_mm"] = round(NECK_Y - PT / 2 - SLOT_Y, 1)
    turn = math.degrees(math.asin(min(1, (out["pointer_to_paper_mm"] - 1) / TIP_HALF)))
    out["pointer_may_turn_deg"] = round(turn, 1)
    out["paper_seen_beyond_each_tip_mm"] = [(210 / 4) / 2 - TIP_HALF, STRIP_W / 2 - TIP_HALF]
    assert out["paper_seen_beyond_each_tip_mm"][0] >= 6, "room for a mark beside the tip"
    out["eye_5cm_too_high_at_40cm_mm"] = round(out["pointer_to_paper_mm"] * 50 / 400, 1)
    # 5 loads: the full pot, and a child pulling with 20 N
    full = (LOADS * LOAD_G + POT_G) * 9.81e-3
    out["full_load_N"] = round(full, 2)
    book = 1.0 * 9.81
    out["pull_that_lifts_the_hanger_N"] = round(book / 2 * TONGUE_L / NECK_Y, 1)   # half of a 1 kg book on the tongue's far end
    assert out["pull_that_lifts_the_hanger_N"] > 10 * full, "a 1 kg book holds more than ten times the load"
    pull = 20.0
    s_neck = 6 * pull * (NECK_L + BAR) / ((NECK_W - 2 * BAND_CHAMFER) * T ** 2)
    s_bar = 6 * pull * SLOT_W / 8 / (BAR * T ** 2)
    s_hook = 6 * pull * (HOOK_D / 2 + HOOK_WALL / 2) / (PT * HOOK_WALL ** 2)
    out["stress_at_20N_MPa"] = {"neck": round(s_neck, 1), "bar": round(s_bar, 1), "hook": round(s_hook, 1)}
    assert max(s_neck, s_bar, s_hook) < 20, "under half of PLA's strength at 20 N"
    # 6 heights: the pot under a 70 cm table
    low = MODEL.tip(nom, 4)
    out["pot_bottom_below_table_top_mm"] = round(max(low, PAPER_L - FLAP - 20) + SEAT + 100 + 110)   # string 100, pot 110
    assert out["pot_bottom_below_table_top_mm"] < 600, "the pot hangs clear of the floor"
    # 7 sizes and walls
    for k, p in P.items():
        s = sorted((p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
        assert s[1] >= 30, f"{k}: not a small part"
        assert s[2] < 180, k
    assert min(T, RAIL, BAR, HOOK_WALL, RIDGE_T, PT) >= 1.6
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    add("hanger", "ridge (its table side)", (0, 0, T + RIDGE_H / 2), "towards the table")
    add("hanger", "slot (middle)", (0, SLOT_Y, 0), "bed face = up in use")
    add("hanger", "neck, where the band sits", (0, NECK_Y, 0), "bed face = up in use")
    add("hanger", "head, front end", (0, NOSE, T / 2), "front")
    add("hanger", "tongue, where the book lies", (0, -TONGUE_L / 2, 0), "bed face = up in use")
    add("hanger", "tongue, far end", (0, -TONGUE_L, T / 2), "end")
    add("pointer", "right tip", (TIP_HALF, 0, PT / 2), "tip")
    add("pointer", "left tip", (-TIP_HALF, 0, PT / 2), "tip")
    add("pointer", "upper hook seat (rubber band)", (0, SEAT, PT / 2), "inside")
    add("pointer", "lower hook seat (string of the pot)", (0, -SEAT, PT / 2), "inside")
    y = HOOK_Y - HOOK_H / 2 + HOOK_D / 2
    add("pointer", "way into the upper hook (right side)", (P_W / 2, y, PT / 2), "right edge")
    add("pointer", "way into the lower hook (left side)", (-P_W / 2, -y, PT / 2), "left edge")
    nom = nominal()
    A = "assembly"
    add(A, "table edge (upper edge of the table)", (0, 0, -T), "world")
    add(A, "band on the neck", (0, -NECK_Y, 0), "world")
    add(A, "strip, where it leaves the slot", (0, -SLOT_Y, -T), "world")
    add(A, "strip, lower end (A4)", (0, -SLOT_Y, -(PAPER_L - FLAP)), "world")
    for n in range(5):
        z = -MODEL.tip(nom, n)
        add(A, f"tips with {n} loads (model, 2 middle bands)", (0, -NECK_Y, z), "world")
        add(A, f"mark {n} on the strip, right of the tip", (TIP_HALF + 3.5, -SLOT_Y - STRIP_T / 2, z), "world")
    add(A, "eye: level with the tips, 40 cm in front", (0, -NECK_Y - 400, -MODEL.tip(nom, 2)), "world")
    return F


def oracle(res):
    nom = nominal()
    d = [round(MODEL.drop(nom, n), 1) for n in range(5)]
    out, bad, n = MODEL.homes(nom, 20261126)
    q = lambda k, f: round(sorted(o[k] for o in out)[int(f * (len(out) - 1))], 1)
    return {"trial_drop": 25, "load_ml": 40, "max_load_g": 160, "strip_spare": 20,
            "ratio_4_to_2": round(d[4] / d[2], 1),
            "drops_mm_example": d,
            "_note": "example: 2 bands, 70 mm flat, 1.5 x 1.0 mm, E 1.5 MPa (experiments/MS+3/model.py). trial_drop, load_ml, max_load_g and "
                     "strip_spare are set by the design. All movements are model estimates, not bench-tested.",
            "homes": {"trial finds a chain, %": round(100 * (1 - bad / n), 1), "one load moves the pointer, mm (5th, middle, 95th)": [q(1, .05), q(1, .5), q(1, .95)],
                      "four loads, mm": [q(2, .05), q(2, .5), q(2, .95)], "4 loads / 2 loads, marked by a child": [q(3, .05), q(3, .5), q(3, .95)],
                      "error of a mystery reading, g (middle, 90th)": [q(4, .5), q(4, .9)]},
            "eye_position": f"level with the pointer's tips, about 40 cm in front (named point 'eye' in features.json); an eye 5 cm too high or too low moves the "
                            f"reading about {res['eye_5cm_too_high_at_40cm_mm']} mm",
            "session_loads": 4,
            "profile_loads": ["0", "1 lower", "2 lower", "3 lower", "4 about twice as far below 0 as 2, often a little more"]}


MARKS = {"hanger": ["no numbers or letters", "ridge 6 mm high across the plate: down in use, against the table edge"],
         "pointer": ["no numbers or letters", "two pointed tips"]}
ROWS = {"hanger": ["hanger (ridge, slot for the paper strip, neck and head for the band)", "1", "flat, ridge up"],
        "pointer": ["pointer (two hooks, two tips)", "1", "flat"]}
WALLS = {"hanger": 3.0, "pointer": 3.2}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in P.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": k, "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": "frame" if k == "hanger" else "moving", "load_path": True, "small": False, "marks": MARKS[k],
                   "print_face": "the face that is up in use" if k == "hanger" else "either face; both are the same"})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


if __name__ == "__main__":
    parts = {"hanger": hanger(), "pointer": pointer()}
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
