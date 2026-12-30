#!/usr/bin/env python3
"""PL+2 The Shake Table Towers: one part, printed twice (build123d).

tower        x2: base, two thin upright walls and a heavy roof in one piece. It prints lying on its front, so every wall is a tall thin
             line of plastic on the bed: nothing to put together, no fit, no bridge, no overhang.
tower_thick  optional reprint, always as a pair: walls of 1.2 mm instead of 0.8, a deeper roof, a T cut into the roof's back.

The sizes that set the swaying live in ../model.py (W, L_WALL, T_WALL, W_WALL, ROOF, BASE_H, THICK) and are read from there.
Print frame: x across, y up the tower, z from the front face (z = 0, on the bed) to the back.
Use frame, for figures: x left to right, y away from the reader, z up; card top z = 0. scene(...) gives the posed parts of every picture.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-101): no outside geometry, no outside number.
Run:  .venv/bin/python experiments/PL+2/cad/pl_plus_2.py
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, RectangleRounded, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

_s = importlib.util.spec_from_file_location("pl_plus_2_model", os.path.join(HERE, "..", "model.py"))
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)

PLA = 1.24                 # g/cm3
LOW = (Align.CENTER, Align.MIN, Align.MIN)
# ---------------- tower (mm) ----------------
INSET = 4.0                # outer face of a wall to the side of base and roof: room for the outer fillet
FILLET = 2.0               # inner corners where a wall meets base and roof: no sharp notch where it bends most
BASE_D = 26.0              # depth of the base, front to back
PLANK_T = 2.4              # the flat plank of the base; its front edge stands up M.BASE_H high, for the paper strips
FRONT_T = 2.4              # thickness of that front edge
CORNER = 3.0               # rounded roof corners
EDGE = 0.4                 # first-layer bevel of base and roof
ROOT = 1.0                 # a wall, with its fillets, runs this far into the roof at full depth: the roof's bevel does not cut across the wall's end
MARK_H, MARK_DEEP = 9.0, 0.6
HEIGHT = M.BASE_H + M.L_WALL + M.ROOF[1]
# ---------------- from home, for the pictures and the checks ----------------
CARD = (300.0, 210.0, 4.0)     # corrugated card from a box: an A4 sheet
TOWER_X = (M.W + M.GAP_TOWERS) / 2     # middle of each tower from the middle of the card
TOWER_Y = 110.0            # front face of the towers from the near edge of the card
BOOK = (150.0, 80.0, 30.0)     # the piece of a closed book that the pictures show
BOOK_Y = 120.0             # the books start this far from the near edge: hands hold the near edge
BOOK_THICK_MIN = 20.0
PENCIL = (6.5, 8.5)        # pencil across: assumed; the spacer between card and book
TAPE_W = 15.0              # narrowest sticky tape
STRIP_L = 170.0            # paper strip


def _bevel(p):
    f = p.faces().sort_by(Axis.Z)[0]
    return chamfer(f.edges(), EDGE)


def _wall_path(sway, y0, y1, n=40):
    """middle line of a wall clamped at both ends whose top has moved sideways by sway"""
    return [(sway * (3 * u * u - 2 * u ** 3), y0 + (y1 - y0) * u) for u in (i / n for i in range(n + 1))]


def tower(t=M.T_WALL, w=M.W_WALL, roof_d=M.ROOF[2], mark=None, sway=0.0):
    """print frame. sway: roof moved sideways, walls bent (for pictures only, never exported)"""
    y0, y1 = M.BASE_H, M.BASE_H + M.L_WALL
    drop = 0.6 * sway * sway / M.L_WALL            # a leaning wall is a little less tall
    base = _bevel(Box(M.W, M.BASE_H, FRONT_T, align=LOW)) + Box(M.W, PLANK_T, BASE_D, align=LOW)
    roof = _bevel(extrude(RectangleRounded(M.W, M.ROOF[1], CORNER), amount=roof_d))
    roof = Pos(sway, y1 + M.ROOF[1] / 2 - drop, 0) * roof
    # the plank carries on to the front edge's height behind the walls, as deep as the wall: the wall is clamped there
    p = base + roof
    for s in (-1, 1):
        x = s * (M.W / 2 - INSET - t / 2)
        p += Pos(x, 0, 0) * Box(t + 2 * FILLET, M.BASE_H, w, align=LOW)
        p += Pos(x + sway, y1 - drop, 0) * Box(t + 2 * FILLET, ROOT, w, align=LOW)
        c = _wall_path(sway, y0 - 0.01, y1 + 0.01 - drop)
        p += Pos(x, 0, 0) * extrude(Polygon(*[(a + t / 2, b) for a, b in c], *[(a - t / 2, b) for a, b in reversed(c)], align=None), amount=w)
        for sx in (-1, 1):
            for y, sy, dx in ((y0, 1, 0.0), (y1 - drop, -1, sway)):
                q = Pos(x + dx + sx * t / 2, y, 0)
                p += q * (Pos(sx * FILLET / 2, sy * FILLET / 2, 0) * Box(FILLET, FILLET, w, align=(Align.CENTER, Align.CENTER, Align.MIN))
                          - Pos(sx * FILLET, sy * FILLET, -1) * Cylinder(FILLET, w + 2, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    if mark:
        p -= Pos(sway, y1 + M.ROOF[1] / 2, roof_d - MARK_DEEP) * extrude(Rot(0, 0, 0) * stroke_text(mark, height=MARK_H, stroke=1.4), amount=2)
    return p


# ================================================================ use poses
def stand(part, x, y=TOWER_Y):
    """print frame to use frame: the front face looks at the reader"""
    return Pos(x, y, 0) * Rot(0, 0, 180) * Rot(90, 0, 0) * part


def strip(x, lean, y=TOWER_Y):
    """one paper strip of the cross on the front of the tower at x; lean +1: low on the left, high on the right"""
    dz = M.L_WALL + M.BASE_H / 2 + M.ROOF[1] / 2
    a = math.degrees(math.atan2(dz, lean * (M.W - 14.0)))
    lift = 0.15 if lean > 0 else 0.35
    return Pos(x, y - lift, M.BASE_H / 2 + dz / 2) * Rot(0, -a, 0) * Box(STRIP_L, 0.15, M.STRIP_W)


def card(dx=0.0):
    return Pos(dx, 0, -CARD[2]) * Box(*CARD, align=LOW)


def book(side, gap=M.STROKE / 2):
    """left (-1) or right (+1) book, lying on the table"""
    return Pos(side * (CARD[0] / 2 + gap + BOOK[1] / 2), BOOK_Y, -CARD[2]) * Box(BOOK[1], BOOK[0], BOOK[2], align=LOW)


def scene(dx=0.0, sway_left=0.0, sway_right=0.0, cross=None):
    """{name: solid}. dx: card moved; cross: None, 'left' or 'right'"""
    out = {"card": card(dx), "book_left": book(-1), "book_right": book(1),
           "tower_left": stand(tower(sway=-sway_left), dx - TOWER_X), "tower_right": stand(tower(sway=-sway_right), dx + TOWER_X)}
    if cross:
        x = dx + (TOWER_X if cross == "right" else -TOWER_X)
        out["strip_1"], out["strip_2"] = strip(x, 1), strip(x, -1)
    return out


def _vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def assembly_checks(P):
    out = {}
    tw = P["tower"]
    cx = M.W / 2 - INSET - M.T_WALL / 2
    # 1 the springs are what the model says, on the solid, at half height and near both ends
    for y in (M.BASE_H + 5, M.BASE_H + M.L_WALL / 2, M.BASE_H + M.L_WALL - 5):
        for s in (-1, 1):
            sec = tw & Pos(s * cx, y, 0) * Box(10, 0.2, 60)
            b = sec.bounding_box().size
            assert abs(b.X - M.T_WALL) < 1e-3 and abs(b.Z - M.W_WALL) < 1e-3, (y, b)
    out["wall_mm"] = [M.T_WALL, M.W_WALL]
    # 1b the first-layer bevel leaves no notch at a wall's ends: near the bed the tower is one piece, and wall and fillets meet base and roof in full width
    for n, t in (("tower", M.T_WALL), ("tower_thick", M.THICK["t"])):
        for z in (0.02, 0.1, 0.2, 0.39):
            assert len((P[n] & Pos(0, 0, z) * Box(200, 400, 0.01)).solids()) == 1, (n, z)
            for s in (-1, 1):
                x = s * (M.W / 2 - INSET - t / 2)
                for y in (M.BASE_H - 0.1, M.BASE_H + M.L_WALL + 0.1):
                    full = (t + 2 * FILLET) * 0.02 * 0.01
                    assert abs(_vol(P[n] & Pos(x, y, z) * Box(t + 2 * FILLET, 0.02, 0.01)) - full) < 0.01 * full, (n, z, s, y)
        out[f"{n}_section_at_0.1mm_pieces"] = len((P[n] & Pos(0, 0, 0.1) * Box(200, 400, 0.01)).solids())
    # 2 weights: the roof of the model, the whole tower
    roof = tw & Pos(0, M.BASE_H + M.L_WALL + 0.02, -1) * Box(200, 100, 100, align=LOW)
    out["roof_g_solid"] = round(_vol(roof) * PLA / 1000, 1)
    assert abs(out["roof_g_solid"] - M.INPUTS["roof_g"]["value"]) < 0.6
    out["tower_g_solid"] = round(tw.volume * PLA / 1000, 1)
    out["tower_thick_g_solid"] = round(P["tower_thick"].volume * PLA / 1000, 1)
    out["tower_thick_pair_g_solid"] = round(2 * P["tower_thick"].volume * PLA / 1000, 1)
    assert out["tower_thick_pair_g_solid"] <= 88          # the fallback pair keeps the 90 g cap, with room for a slicer's figure
    # 3 it stands before it is taped: how far the weight lies inside the front edge
    c = tw.center()
    out["weight_behind_front_edge_mm"], out["weight_height_mm"] = round(c.Z, 1), round(c.Y, 1)
    out["tips_forward_at_deg"] = round(math.degrees(math.atan(c.Z / c.Y)), 1)
    out["push_forward_that_tips_untaped_tower_N"] = round(tw.volume * PLA * 1e-6 * M.G * c.Z / HEIGHT, 3)
    assert out["tips_forward_at_deg"] >= 3
    # 4 the scene: nothing touches in any picture; the card reaches both books and no further
    n = 0
    for dx in (-M.STROKE / 2, 0, M.STROKE / 2):
        for sl, sr, cr in ((0, 0, None), (30, 30, None), (-45, -45, None), (45, 0, "right"), (0, -45, "left")):
            s = scene(dx, sl, sr, cr)
            k = [a for a in s if not a.startswith("strip")]
            for i, a in enumerate(k):
                for b in k[:i]:
                    assert _vol(s[a] & s[b]) < 1.0, (dx, a, b)
            for a in s:
                if a.startswith("strip"):
                    assert all(_vol(s[a] & s[b]) < 1.0 for b in k), a
            n += 1
    out["scenes_checked"] = n
    out["roofs_apart_mm"] = M.GAP_TOWERS
    # 5 the paper strips lie on plastic at both ends: tape has the front edge and the roof to hold on to
    s = strip(0, 1, 0).bounding_box()
    out["strip_top_mm"], out["strip_bottom_mm"] = round(s.max.Z, 1), round(s.min.Z, 1)
    assert s.max.Z <= HEIGHT + 1 and s.min.Z >= -1.5
    out["strip_angle_from_level_deg"] = round(math.degrees(math.acos(M.cos_strip())), 1)
    out["strip_centres_apart_mm"] = round(M.strip_length(), 1)
    assert M.strip_length() < STRIP_L
    # 6 tape on the base: the plank's ends stand free of the walls
    out["plank_end_free_for_tape_mm"] = round(BASE_D - M.W_WALL, 1)
    assert out["plank_end_free_for_tape_mm"] >= TAPE_W
    # 7 hands: near edge of the card to the front of the towers and to the books
    out["hands_to_towers_mm"], out["hands_to_books_mm"] = TOWER_Y, BOOK_Y
    # 8 strength: roof 60 mm to one side; a push from the front at which a wall starts to give (50 MPa, assumed)
    p = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    out["wall_stretch_at_60mm_pct"] = round(M.strain(p, 60), 2)
    sec = 2 * M.T_WALL * M.W_WALL ** 2 / 6
    out["push_from_the_front_that_bends_it_for_good_N"] = round(50 * sec / M.L_WALL, 1)
    out["the_same_for_the_thick_tower_N"] = round(50 * 2 * M.THICK["t"] * M.THICK["w"] ** 2 / 6 / M.L_WALL, 1)
    out["thick_wall_stretch_at_60mm_pct"] = round(M.strain({**p, "t": M.THICK["t"]}, 60), 2)
    out["roof_moves_back_then_mm"] = round(50 * M.L_WALL ** 2 / (3 * 3000 * M.W_WALL / 2), 0)
    assert out["wall_stretch_at_60mm_pct"] < 1.0
    # 9 it does not topple with its card: card and towers, sideways
    out["lean_on_uneven_table_mm"] = round(M.lean_on_slope(p), 1)
    return out


def main():
    import trimesh
    import numpy as np
    P = {"tower": tower(), "tower_thick": tower(M.THICK["t"], M.THICK["w"], M.THICK["roof_d"], "T")}
    assert all(len(x.solids()) == 1 for x in P.values())
    chk = assembly_checks(P)
    out, bbox = os.path.join(HERE, "out"), {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        assert m.is_watertight
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
        assert max(bbox[n]) <= 170.001
    h, o = M.homes(), M.own_beat()
    thick = M.homes(t=(1.13, 1.28), w=M.THICK["w"], roof_g=M._ROOF_G * M.THICK["roof_d"] / M.ROOF[2])
    light = M.homes(fill=(0.33, 0.45))
    loose = M.homes(slack=(3.0, 6.0))
    pc = lambda a: round(100 * float(np.mean(a)))
    cm = lambda a: [round(x / 10, 1) for x in M.q(a)]
    orc = {"homes_clear_pct": pc(h["clear"]), "homes_alike_pct": pc(h["alike"]), "homes_thick_clear_pct": pc(thick["clear"]), "thick_beat_per_s": [round(x, 1) for x in M.q(thick["f0"])],
           "homes_light_roof_clear_pct": pc(light["clear"]), "homes_loose_strips_clear_pct": pc(loose["clear"]),
           "homes_own_beat_pct": pc(o["ok"]), "homes_roofs_touch_pct": pc(h["crash"]),
           "plain_sway_cm": cm(h["plain"]), "cross_sway_cm": cm(h["cross"]), "beat_per_s": [round(x, 1) for x in M.q(h["f0"])],
           "own_beat_cm": cm(o["own"]), "half_beat_cm": cm(o["half"]), "fast_beat_cm": cm(o["fast"]),
           "plain_sway_low_cm": round(M.q(h["plain"])[0] / 10), "plain_sway_high_cm": round(M.q(h["plain"])[2] / 10),
           "cross_sway_max_cm": math.ceil(M.q(h["cross"])[2] / 10), "tower_height_cm": round(HEIGHT / 10),
           "towers_apart_cm": round(M.GAP_TOWERS / 10), "strip_length_cm": round(STRIP_L / 10), "strip_width_mm": round(M.STRIP_W),
           "card_cm": [round(CARD[0] / 10), round(CARD[1] / 10)], "towers_from_near_edge_cm": round(TOWER_Y / 10), "books_from_near_edge_cm": round(BOOK_Y / 10)}
    print(json.dumps(chk, indent=1)); print(json.dumps(orc, indent=1))
    assert orc["homes_clear_pct"] >= 90

    hx, ym = M.W / 2, M.BASE_H + M.L_WALL + M.ROOF[1] / 2
    feats = []
    for n, d, w, t in (("tower", M.ROOF[2], M.W_WALL, M.T_WALL), ("tower_thick", M.THICK["roof_d"], M.THICK["w"], M.THICK["t"])):
        f = lambda name, x, y, z, face: feats.append({"part": n, "feature": name, "xyz": [round(float(c), 2) for c in (x, y, z)], "face": face})
        f("roof_front", 0, ym, 0, "middle of the roof's front face")
        f("roof_back", 0, ym, d, "middle of the roof's back: the grown-up holds here while the strips are taped")
        f("roof_top", 0, HEIGHT, d / 2, "top of the roof")
        f("roof_side", hx, ym, d / 2, "side of the roof: push here with one finger")
        f("base_front", 0, M.BASE_H / 2, 0, "middle of the base's front edge")
        for s, a in ((-1, "xneg"), (1, "xpos")):
            f(f"strip_low_{a}", s * (hx - 7), M.BASE_H / 2, 0, "tape spot for a strip on the base's front edge")
            f(f"strip_high_{a}", s * (hx - 7), ym, 0, "tape spot for a strip on the roof")
            f(f"plank_end_{a}", s * (hx - 4), PLANK_T, (w + BASE_D) / 2, "end of the base's plank: tape goes over it onto the card")
            f(f"wall_{a}", s * (hx - INSET - t / 2), M.BASE_H + M.L_WALL / 2, w / 2, "middle of a thin wall")
    with open(os.path.join(HERE, "features.json"), "w", encoding="utf-8") as fh:
        json.dump(feats, fh, indent=1); fh.write("\n")
    pj = lambda i, name, qty, wall, role, marks: {"id": i, "name": name, "qty": qty, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role,
                                                  "load_path": True, "small": False, "marks": marks, "print_face": "front face on the bed: the tower lies on its front"}
    pp = [pj("tower", "tower", 2, M.T_WALL, "base, two thin springy walls and a heavy roof in one piece; both are the same", []),
          dict(pj("tower_thick", "thick tower", 0, M.THICK["t"], "optional reprint, always as a pair, only if a wall of the tower comes out with gaps or breaks", ["T in the back of the roof"]), variant=True, print_qty=2)]
    rows = {p["id"]: [p["name"], str(p["qty"]), "lying on its front"] for p in pp}
    for n, d in (("oracle", orc), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False); fh.write("\n")


if __name__ == "__main__":
    main()
