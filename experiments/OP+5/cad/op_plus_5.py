#!/usr/bin/env python3
"""OP+5 The Spinning Picture Drum: parametric parts (build123d).

Two parts, and a looser base (`base_easy`, thinner pin) that is made only if the test fit asks for it. The base is a flat plate with a pin and a tab to hold it by. The drum has a blind hub: it hangs on the pin's small tip, so it
turns easily, and the pin's side keeps it upright. Twelve slits in the upper half of the wall; a paper strip with twelve boxes stands
inside, under the slits, on the other side from the eye. No skewer, no cap, no loose small part.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-078): no outside geometry.
Run:  .venv/bin/python experiments/OP+5/cad/op_plus_5.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json, ../expected.md, ../strip.svg.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Compound, Cone, Cylinder, Pos, Rot, chamfer, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
TOL = 0.15                # machine-to-machine variation
EDGE = 0.4                # first-layer chamfer
RHO = 1.24e-3             # g/mm3, PLA
# the strip: 12 boxes, drawn as two halves of 6 (A and B), each with a tab that goes behind the next half
N = 12
PITCH = 23.0              # one box
PIC_H = 24.0              # height of the strip
TAB = 6.0                 # overlap
PAPER_T = 0.12            # ordinary paper
RING_GAP = 1.0            # room left when the 12 boxes stand round the wall (free fit; the tab closes it)
BALL_W, BALL_H = 14.0, 8.0            # drawn wide: it looks narrower through the slits
BALL_LOW, BALL_HIGH = 5.5, 18.5       # middle of the ball above the strip's lower edge
# drum
R_IN = 44.2
WALL = 1.6
R_OUT = R_IN + WALL
FLOOR = 1.6
SLIT_W = 4.0
SLIT_Z0, SLIT_Z1 = 29.0, 63.0
DRUM_H = 69.0
HUB_D = 16.4
HUB_TOP = 16.0
HUB_CEIL = 1.6
# pin and bore
PIN_D = 10.0
TURN_CLEAR = 0.40         # free, rotating: bore minus pin
PIN_EASY = 0.30           # the spare base `base_easy`: its pin is this much thinner, for a printer that makes holes tight
BORE_D = PIN_D + TURN_CLEAR
BORE_DEPTH = HUB_TOP - HUB_CEIL
TIP_D = 2.0               # small tip: rubs close to the middle
TIP_H = (PIN_D - TIP_D) / 2          # 45 degrees
DENT_D, DENT_H, DENT_X = 8.0, 0.8, 100.0           # round dent in the tab of base_easy: the mark that tells it from the base
GAP = 4.0                 # air between base plate and drum
FOOT_D, FOOT_H = 14.0, 2.0           # 45 degree cone at the pin's root
# base
PLATE_T = 3.0
DISC_D = 64.0
TAB_W = 36.0
TAB_END = 112.0
RIDGE_X, RIDGE_W, RIDGE_H = 52.0, 5.0, 2.0          # fingers stay behind it
PIN_H = GAP + BORE_DEPTH
Z_DRUM = PLATE_T + GAP    # the drum's underside above the table

UP = (Align.CENTER, Align.CENTER, Align.MIN)


def cyl(d, h, z=0.0):
    return Pos(0, 0, z) * Cylinder(d / 2, h, align=UP)


def con(d0, d1, h, z=0.0):
    return Pos(0, 0, z) * Cone(d0 / 2, d1 / 2, h, align=UP)


def drum(clear=TURN_CLEAR):
    bore = PIN_D + clear
    b = cyl(2 * R_OUT, DRUM_H) - cyl(2 * R_IN, DRUM_H, FLOOR)
    b = chamfer(b.edges().filter_by(lambda e: abs(e.center().Z - DRUM_H) < 1e-3), EDGE)
    b = chamfer(b.edges().group_by(Axis.Z)[0], EDGE)
    b += cyl(HUB_D, HUB_TOP - FLOOR, FLOOR)
    b -= cyl(bore, BORE_DEPTH)
    b -= con(bore + 2 * EDGE, bore, EDGE)
    slit = Pos(R_IN + WALL / 2, 0, SLIT_Z0) * Box(4 * WALL, SLIT_W, SLIT_Z1 - SLIT_Z0, align=UP)
    for k in range(N):
        b -= Rot(0, 0, 360 / N * k) * slit
    return b


def base(pin=PIN_D, dent=False):
    tip_h = (pin - TIP_D) / 2
    p = cyl(DISC_D, PLATE_T) + Pos(TAB_END / 2, 0, 0) * Box(TAB_END, TAB_W, PLATE_T, align=UP)
    p = fillet(p.edges().filter_by(Axis.Z).filter_by(lambda e: e.center().X > TAB_END - 1), 10.0)
    p = chamfer(p.edges().group_by(Axis.Z)[-1], EDGE)
    p = chamfer(p.edges().group_by(Axis.Z)[0], EDGE)
    ridge = Pos(RIDGE_X, 0, PLATE_T) * Box(RIDGE_W, TAB_W - 4 * EDGE, RIDGE_H, align=UP)
    ridge = chamfer(ridge.edges().group_by(Axis.Z)[-1].filter_by(Axis.Y), RIDGE_H * 0.9)
    p += ridge
    p += con(FOOT_D, pin, FOOT_H, PLATE_T)
    p += cyl(pin, PIN_H - tip_h, PLATE_T) + con(pin, TIP_D, tip_h, PLATE_T + PIN_H - tip_h)
    if dent:
        p -= Pos(DENT_X, 0, 0) * cyl(DENT_D, 2 * DENT_H, PLATE_T - DENT_H)
    return p


def base_easy():
    return base(PIN_D - PIN_EASY, dent=True)


def paper_ring():
    r = R_IN - 0.05
    return cyl(2 * r, PIC_H) - cyl(2 * (r - PAPER_T), PIC_H)


def _vol(s):
    return float(getattr(s, "volume", 0.0) or 0.0)


def inside(s, x, y, z):
    return s.is_inside((x, y, z))


def load_model():
    sp = importlib.util.spec_from_file_location("op5_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def assembly_checks(P):
    D, B = P["drum"], P["base"]
    c = {}
    # 1 fit: pin in bore, nominal and both parts 0.15 off in the same sense (2 x TOL on the clearance)
    c["turn_clear_mm"] = {"nominal": TURN_CLEAR, "tight": round(TURN_CLEAR - 2 * TOL, 2), "loose": round(TURN_CLEAR + 2 * TOL, 2)}
    assert 0.35 <= TURN_CLEAR <= 0.50 and TURN_CLEAR - 2 * TOL > 0.05
    # base_easy is made only when the base is stiff, so when the real clearance is at or under nominal
    easy = TURN_CLEAR + PIN_EASY
    c["turn_clear_easy_mm"] = {"nominal": round(easy, 2), "tight": round(easy - 2 * TOL, 2)}
    guide = BORE_DEPTH - TIP_H
    c["guide_mm"] = guide
    dip = {k: R_OUT * (TURN_CLEAR + d) / guide for k, d in (("nominal", 0.0), ("loose", 2 * TOL), ("easy_nominal", PIN_EASY))}
    c["rim_dips_mm"] = {k: round(v, 2) for k, v in dip.items()}
    assert max(dip.values()) < GAP - 2 * TOL, dip
    # 2 holes on the exported solids
    assert not inside(D, 0, 0, BORE_DEPTH / 2) and inside(D, 0, 0, HUB_TOP - HUB_CEIL / 2)
    for k in range(N):
        a = 2 * math.pi * k / N
        q = lambda ang, z: (math.cos(ang) * (R_IN + WALL / 2), math.sin(ang) * (R_IN + WALL / 2), z)
        assert not inside(D, *q(a, (SLIT_Z0 + SLIT_Z1) / 2)), "slit closed"
        assert inside(D, *q(a + math.pi / N, (SLIT_Z0 + SLIT_Z1) / 2)), "bar missing"
        assert inside(D, *q(a, SLIT_Z1 + 2)) and inside(D, *q(a, SLIT_Z0 - 2))
    c["slits"] = N
    c["bar_between_slits_mm"] = round(2 * math.pi * R_OUT / N - SLIT_W, 1)
    # 3 posed assembly: turned through one slit pitch, upright and leaning as far as the bore allows
    lean = math.degrees(TURN_CLEAR / guide)
    worst = 0.0
    for turn in (0, 10, 20):
        for t in (0.0, lean * 0.45):       # half to each side
            posed = Pos(0, 0, Z_DRUM + 0.02 + (0.12 if t else 0)) * Rot(0, t, 0) * Rot(0, 0, turn) * D
            worst = max(worst, _vol(posed & B))
    c["overlap_mm3"] = round(worst, 3)
    assert worst < 1.0
    E = P["base_easy"]
    c["overlap_easy_mm3"] = round(max(_vol(Pos(0, 0, Z_DRUM + 0.02) * Rot(0, 0, t) * D & E) for t in (0, 20)), 3)
    assert c["overlap_easy_mm3"] < 1.0
    zp = PLATE_T + PIN_H / 2
    assert inside(B, PIN_D / 2 - 0.05, 0, zp) and not inside(E, PIN_D / 2 - 0.05, 0, zp) and inside(E, (PIN_D - PIN_EASY) / 2 - 0.05, 0, zp), "the easy pin is thinner"
    assert inside(B, DENT_X, 0, PLATE_T - DENT_H / 2) and not inside(E, DENT_X, 0, PLATE_T - DENT_H / 2) and inside(E, DENT_X, 0, PLATE_T - DENT_H - 0.3), "the dent marks base_easy only"
    ring = Pos(0, 0, FLOOR) * paper_ring()
    assert _vol(ring & D) < 1.0
    # 4 the strip
    room = 2 * math.pi * (R_IN - PAPER_T / 2) - N * PITCH
    c["strip_room_mm"] = {"nominal": round(room, 2), "small_drum": round(room - math.pi * TOL, 2)}
    assert room - math.pi * TOL > 0 and room < TAB
    assert FLOOR + PIC_H < SLIT_Z0 - 2
    # 5 fingers: slit and gap are narrower than a child's finger; every part is large
    c["slit_width_mm"], c["gap_under_drum_mm"] = SLIT_W, GAP
    assert max(SLIT_W, GAP) <= 4.0 + 1e-6
    # 6 loads
    vol = {k: _vol(v) for k, v in P.items()}
    c["solid_g"] = {k: round(v * RHO, 1) for k, v in vol.items()}
    com = D.center()
    c["drum_balance_point_mm"] = round(com.Z, 1)
    ix = 0.0       # inertia about the axle from its parts (thin wall, floor, hub), slits taken off
    m_w = math.pi * (R_OUT ** 2 - R_IN ** 2) * (DRUM_H - FLOOR) * RHO - N * SLIT_W * WALL * (SLIT_Z1 - SLIT_Z0) * RHO
    ix += m_w * (R_OUT ** 2 + R_IN ** 2) / 2
    ix += math.pi * R_OUT ** 2 * FLOOR * RHO * R_OUT ** 2 / 2
    m_h = math.pi * (HUB_D ** 2 / 4) * (HUB_TOP - FLOOR) * RHO
    ix += m_h * HUB_D ** 2 / 8
    c["drum_inertia_kg_m2"] = float(f"{ix * 1e-9:.3g}")
    side = 5.0             # N, a rough push at the rim
    lever = GAP + DRUM_H
    c["pin_stress_MPa_at_5N"] = round(side * lever / (math.pi * PIN_D ** 3 / 32), 1)
    c["pin_stress_easy_MPa_at_5N"] = round(side * lever / (math.pi * (PIN_D - PIN_EASY) ** 3 / 32), 1)
    assert max(c["pin_stress_MPa_at_5N"], c["pin_stress_easy_MPa_at_5N"]) < 12
    w = (vol["drum"] + 0.7 * vol["base"]) * RHO / 1000 * 9.81
    c["tips_at_N_if_nobody_holds_the_tab"] = round(w * DISC_D / 2 / (Z_DRUM + DRUM_H), 2)
    c["pin_inside_drum_mm"] = BORE_DEPTH
    c["model_estimate"] = "not bench-tested"
    return c


def strip_svg():
    """the two half strips at true size, ball by ball. One bounce in 12 boxes; the loop closes whichever half comes first."""
    w, x0 = 6 * PITCH + TAB, 3.0
    H = 2 * PIC_H + 22
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 6}mm" height="{H}mm" viewBox="0 0 {w + 6} {H}">',
         "<title>Picture strip for the drum, two halves, true size</title>"]
    for h, name in enumerate("AB"):
        y = 7 + h * (PIC_H + 9)
        o.append(f'<g id="half-{name}"><rect x="{x0}" y="{y}" width="{w}" height="{PIC_H}" fill="#fff" stroke="#1f2328" stroke-width="0.35"/>')
        for i in range(6):
            k = h * 6 + i
            z = ball_z(k)
            cx = x0 + (i + 0.5) * PITCH
            o.append(f'<line x1="{x0 + (i + 1) * PITCH}" y1="{y}" x2="{x0 + (i + 1) * PITCH}" y2="{y + PIC_H}" stroke="#8c959f" stroke-width="0.2" stroke-dasharray="1 1"/>')
            o.append(f'<ellipse cx="{cx}" cy="{y + PIC_H - z:.2f}" rx="{BALL_W / 2 - 0.3}" ry="{BALL_H / 2 - 0.3}" fill="#fff" stroke="#1f2328" stroke-width="0.6"/>')
            o.append(f'<text x="{cx}" y="{y - 1.5}" font-size="3.9" font-family="sans-serif" text-anchor="middle" fill="#1f2328">{k + 1}</text>')
        o.append(f'<text x="{x0 + 6 * PITCH + TAB / 2}" y="{y + PIC_H / 2 + 1.4}" font-size="3.9" font-family="sans-serif" text-anchor="middle" fill="#1f2328">{name}</text></g>')
    o.append("</svg>")
    open(os.path.join(EXP, "strip.svg"), "w", encoding="utf-8").write("\n".join(o) + "\n")


def ball_z(k):
    """height of the ball's middle in box k (0 to 11): a throw upwards and back"""
    return BALL_LOW + (BALL_HIGH - BALL_LOW) * (1 - ((k - 6) / 6) ** 2)


def main():
    P = {"drum": drum(), "base": base(), "base_easy": base_easy()}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    out = os.path.join(HERE, "out")
    for k, s in P.items():
        export_part(s, out, k)
    ring = Pos(0, 0, Z_DRUM + FLOOR) * paper_ring()
    export_part(Compound([P["base"], Pos(0, 0, Z_DRUM) * P["drum"], ring]), os.path.join(ROOT, "scratch", "OP+5"), "assembled")
    strip_svg()

    M = load_model()
    want = {"n": N, "slit": SLIT_W, "r_in": R_IN, "wall": WALL, "floor": FLOOR, "pic_h": PIC_H, "slit_z0": SLIT_Z0, "slit_z1": SLIT_Z1, "hub_top": HUB_TOP,
            "hub_r": HUB_D / 2, "height": DRUM_H, "pitch": PITCH, "ball_w": BALL_W, "ball_h": BALL_H, "ball_low": BALL_LOW, "ball_high": BALL_HIGH}
    bad = {k: (M.INPUTS.get(k), v) for k, v in want.items() if abs(M.INPUTS.get(k, -1) - v) > 1e-6}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"
    M.set_mass(chk["solid_g"]["drum"], chk["drum_inertia_kg_m2"])
    orc = M.report(os.path.join(EXP, "expected.md"))
    orc.update({"strip_half_mm": 6 * PITCH, "strip_half_with_tab_mm": 6 * PITCH + TAB, "strip_height_mm": PIC_H, "boxes": N,
                "biggest_ball_step_mm": round(max(abs(ball_z(k + 1) - ball_z(k)) for k in range(N)), 1),
                "ball_heights_mm": [round(ball_z(k), 1) for k in range(N)],
                "viewing_position": "eye 300 mm from the drum's near side, at the height given in eye_above_rim_mm; one eye"})
    print(json.dumps(orc, indent=1))
    assert orc["homes_works_pct"] >= 85 and orc["homes_smear_over_the_top_pct"] >= 85

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    a = math.radians(180 / N)
    f("drum", "rim", (R_OUT, 0, DRUM_H), "top rim: push here with one finger, along the rim")
    f("drum", "slit", (0, -R_OUT, (SLIT_Z0 + SLIT_Z1) / 2), "slit nearest the eye (outside face)")
    f("drum", "bar", (R_OUT * math.sin(a), -R_OUT * math.cos(a), (SLIT_Z0 + SLIT_Z1) / 2), "wall between two slits, outside: dark")
    f("drum", "strip_place", (0, R_IN, FLOOR + PIC_H / 2), "inside of the far wall: the strip stands here, under the slits")
    f("drum", "floor", (R_IN * 0.6, 0, FLOOR), "floor inside: the strip's lower edge stands on it")
    f("drum", "hub_top", (0, 0, HUB_TOP), "closed top of the hub, inside")
    f("drum", "hub_hole", (0, 0, 0), "hole for the pin, underside")
    f("base", "pin_tip", (0, 0, PLATE_T + PIN_H), "small tip of the pin: the drum hangs on it")
    f("base", "pin", (PIN_D / 2, 0, PLATE_T + PIN_H / 2), "pin, side")
    f("base", "tab", ((RIDGE_X + TAB_END) / 2, 0, PLATE_T), "tab: one hand holds it flat on the table")
    f("base", "ridge", (RIDGE_X, 0, PLATE_T + RIDGE_H), "ridge: fingers stay behind it")
    f("base_easy", "dent", (DENT_X, 0, PLATE_T - DENT_H), "round dent: the mark of the easy base")
    f("assembled", "drum_origin", (0, 0, Z_DRUM), "the drum's own origin when it hangs on the pin")
    f("assembled", "eye", (0, -(R_OUT + 300), Z_DRUM + DRUM_H + orc["eye_above_rim_mm"][1]), "best eye position at 30 cm: looks a little down through the near slits")

    bbox = {k: [round(v, 2) for v in (s.bounding_box().size.X, s.bounding_box().size.Y, s.bounding_box().size.Z)] for k, s in P.items()}
    pp = [{"id": "drum", "name": "drum", "qty": 1, "bbox_mm": bbox["drum"], "min_wall_mm": WALL, "role": "carries the strip; its 12 slits give short looks", "load_path": True,
           "small": False, "marks": [], "print_face": "floor on the bed, open side up"},
          {"id": "base", "name": "base", "qty": 1, "bbox_mm": bbox["base"], "min_wall_mm": PLATE_T, "role": "the pin the drum turns on, and the tab to hold", "load_path": True,
           "small": False, "marks": [], "print_face": "flat plate on the bed, pin up"},
          {"id": "base_easy", "name": "easy base", "qty": 0, "bbox_mm": bbox["base_easy"], "min_wall_mm": PLATE_T - DENT_H, "role": "the base with a pin 0.3 mm thinner", "load_path": True,
           "small": False, "marks": [f"round dent {DENT_D:.0f} mm wide, {DENT_H} mm deep, on top of the tab near its end"], "print_face": "flat plate on the bed, pin up", "variant": True,
           "for": "drum still stiff on the pin after clearing the hole and rubbing the tip with a soft pencil"}]
    rows = {p["id"]: [p["name"], str(p["qty"]), p["print_face"]] for p in pp}
    for k, x in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, k + ".json"), "w", encoding="utf-8") as fh:
            json.dump(x, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
