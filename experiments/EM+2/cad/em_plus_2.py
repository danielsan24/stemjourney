#!/usr/bin/env python3
"""EM+2 Weighing an Invisible Pull: stand, nut and screw, parametric.

stand (build123d): stands on the kitchen scale. Three slots, one above the other, take the handle of the EM-1 magnet wand, dots down; the
wand's head sticks out beyond the edge of the scale. A full water bottle on the frame behind keeps it from tipping.
nut and screw (round parts: every surface is a radius r(angle, height), swept once round the axis into one closed mesh, no booleans): a jack
that stands on the table under the wand's head. The coin capsule R of EM-1 sits inside the screw, floor up, under a closed lid. One turn = PITCH.

World axes in use: x = 0, y = 0 the middle of the magnet, +x along the handle towards the scale, z = 0 the platform for the stand and the table
for the jack. Print frames: stand and nut as used; the screw upside down, lid on the bed.
Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-336): no outside geometry.
Run:  .venv/bin/python experiments/EM+2/cad/em_plus_2.py
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
import trimesh
from build123d import Box, Pos, Rot

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, render_preview  # noqa: E402


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = _load("em_plus_2_model", "experiments", "EM+2", "model.py")
EM1 = _load("em_1", "experiments", "EM-1", "cad", "em_1.py")          # the real wand and capsule R

INTER_MACHINE_VARIATION_MM = 0.15
PLA = 1.24
# ---------------- thread (mm) ----------------
PITCH = 4.0                     # one turn; right-handed: clockwise from above = down
TH_D = 1.2                      # thread depth
FLANK = 1.3                     # axial length of a flank: atan(1.2 / 1.3) = 42.7 deg from vertical, prints without support
CREST = 0.7
R_ROOT = 21.8                   # screw, bottom of the thread
CLEAR_R = 0.35                  # free fit, radial
CLEAR_AX = 0.30                 # free fit, along the axis, each flank: 0.6 mm play in all
NUT_WALL = 1.65                 # behind the nut's groove
LOOSER = 0.10                   # nut_L, printed only if the test fit fails: this much more than CLEAR_R and CLEAR_AX
# ---------------- screw ----------------
LID_T = 3.0                     # closed lid: the magnet can never come nearer to the coin
RIM_R, RIM_H = 26.0, 7.0
BORE_R = 20.2                   # hollow inside: wall 1.6 behind the thread
SCREW_L = 40.0                  # thread below the rim
CAP_PLAY = 0.35                 # free fit, radial: capsule R between the ribs
RIB_W, RIB_H = 3.0, 9.0
POINT_R, POINT_W = 31.0, 7.0    # pointer
RING_R, RING_W, MARK, DASHES = 17.0, 1.0, 0.6, 12     # dashed aiming ring cut into the lid: the wand's head stands inside it
GRIPS, GRIP_DEEP = 20, 1.0      # shallow grips round the rim
# ---------------- nut ----------------
NUT_H = 42.0
ENGAGE = 15.0                   # threaded length, at the top of the nut
ENGAGE_MIN = 10.0
BASE_R, BASE_T = 30.0, 2.4
TAB_L, TAB_W = 92.0, 30.0
# ---------------- stand ----------------
FRONT = 62.0                    # middle of the magnet to the front of the stand
HANDLE_END = EM1.WAND_L - EM1.HEAD_D / 2
SLOT_PLAY = 0.4                 # free fit: handle to each side wall
SLOT_OVER = 0.6                 # free fit: over the handle
END_PLAY = 0.5                  # free fit: behind the handle's end
WALL, SHELF_T = 1.6, 1.6
SLOTS = 3
SLOT_1 = 26.0                   # lowest shelf above the platform
SLOT_STEP = round(EM1.HEAD_H + SLOT_OVER + SHELF_T + 0.05, 1)
PLATE_T, PLATE_W = 2.4, 40.0
FRAME_L, FRAME_W, WIN_L, WIN_W = 70.0, 70.0, 48.0, 50.0
BOTTLE_D = (60.0, 70.0)         # full 0.5 litre plastic bottle
PAPER = MODEL.ASSUMPTIONS["paper"]["value"]
TURNS = 4

TRAVEL = SCREW_L - ENGAGE_MIN   # rim off the nut
JACK_MIN = NUT_H + RIM_H
JACK_MAX = JACK_MIN + TRAVEL
BACK = HANDLE_END + END_PLAY


def block(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def shelf_z(k):
    return SLOT_1 + k * SLOT_STEP


def stand():
    hw = EM1.HANDLE_W / 2 + SLOT_PLAY
    top = shelf_z(SLOTS)
    s = block(FRONT, BACK + WALL, -PLATE_W / 2, PLATE_W / 2, 0, PLATE_T)
    s += block(BACK, BACK + FRAME_L, -FRAME_W / 2, FRAME_W / 2, 0, PLATE_T)
    m = BACK + FRAME_L / 2 + WALL / 2
    s -= block(m - WIN_L / 2, m + WIN_L / 2, -WIN_W / 2, WIN_W / 2, -1, PLATE_T + 1)
    for a, b in ((-hw - WALL, -hw), (hw, hw + WALL)):
        s += block(FRONT, BACK + WALL, a, b, 0, top)
    s += block(BACK, BACK + WALL, -hw - WALL, hw + WALL, 0, top)
    s += block(FRONT, FRONT + WALL, -hw - WALL, hw + WALL, 0, SLOT_1 - 6.0)      # closed below the lowest slot but for a 4 mm crack: only three ways in
    for k in range(SLOTS + 1):
        s += block(FRONT, BACK + WALL, -hw - 0.1, hw + 0.1, shelf_z(k) - SHELF_T, shelf_z(k))
    return s


# ---------------- thread, screw, nut: closed meshes from r(angle, height)
R_MAJOR = R_ROOT + TH_D
CREST_N = CREST + 2 * (CLEAR_AX - CLEAR_R * FLANK / TH_D)      # groove in the nut, wider by CLEAR_AX on each flank
NUT_R = R_MAJOR + CLEAR_R + NUT_WALL
FLANK_SIN = TH_D / math.hypot(TH_D, FLANK)      # room between two flanks = the room along the axis x this
N_TURN = 180                    # facets round
DZ = PITCH / 32
EPS = 1e-6


def thread(rmin, crest, q, z):
    """radius of a right-handed thread at angle q (rad) and height z"""
    u = np.mod(z - PITCH * q / (2 * np.pi), PITCH)
    u = np.maximum(0.0, np.minimum(u, PITCH - u) - crest / 2)
    return rmin + TH_D - np.minimum(TH_D, u * TH_D / FLANK)


def angles(steps):
    """evenly spaced angles, and a close pair at every edge of a rib or grip"""
    q = [2 * math.pi * i / N_TURN for i in range(N_TURN)] + [s + e for s in steps for e in (-1e-3, 1e-3)]
    return np.array(sorted({round(x % (2 * math.pi), 6) for x in q}))


def clean(V, T):
    """one vertex for each place, no faces without area"""
    v, i = np.unique(np.round(np.array(V), 4), axis=0, return_inverse=True)
    t = i.reshape(-1)[np.array(T)]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    return trimesh.Trimesh(v, t, process=False)


def sweep(q, prof):
    """closed mesh: prof = [(r, z), ...] from the axis round the cut face back to the axis; r a number or one value for each angle"""
    n, V, rows = len(q), [], []
    for r, z in prof:
        r = np.broadcast_to(np.asarray(r, float), (n,))
        if r.max() < EPS:
            rows.append([len(V)] * n); V.append((0.0, 0.0, z))
        else:
            rows.append(list(range(len(V), len(V) + n)))
            V += [(a * math.cos(t), a * math.sin(t), h) for a, t, h in zip(r, q, np.broadcast_to(np.asarray(z, float), (n,)))]
    T = []
    for A, B in zip(rows, rows[1:]):
        for i in range(n):
            j = (i + 1) % n
            for t in ((A[i], A[j], B[j]), (A[i], B[j], B[i])):
                if len(set(t)) == 3:
                    T.append(t)
    m = clean(V, T)
    if m.volume < 0:
        m.invert()
    return m


def ring_mesh(q, outer, inner):
    """closed mesh of a tube: outer and inner are lists of (r, z), both from low to high"""
    prof = outer + inner[::-1] + outer[:1]
    n = len(q)
    V = np.array([(a * math.cos(t), a * math.sin(t), z) for r, z in prof[:-1] for a, t in zip(np.broadcast_to(np.asarray(r, float), (n,)), q)])
    k, T = len(prof) - 1, []
    for i in range(k):
        for j in range(n):
            a, b, c, d = i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + (j + 1) % n, ((i + 1) % k) * n + j
            T += [(a, b, c), (a, c, d)]
    m = clean(V, T)
    if m.volume < 0:
        m.invert()
    return m


def zs(a, b):
    return np.linspace(a, b, max(2, int(round((b - a) / DZ)) + 1))


def screw_r(q, z):
    """outside of the threaded part, print frame"""
    z1 = RIM_H + SCREW_L
    lead = np.interp(z, (z1 - 1.5, z1), (R_MAJOR + 0.05, R_ROOT - 0.1))
    r = thread(R_ROOT, CREST, q, z)
    return np.minimum(r, lead) if z > z1 - 1.5 else r


RIB_AT = [math.radians(45 + 90 * i) for i in range(4)]
CAP_R = EM1.CAP_D / 2 + CAP_PLAY


def screw():
    """print frame: the lid (top in use) on the bed"""
    z1, half = RIM_H + SCREW_L, math.asin(RIB_W / 2 / CAP_R)
    q = angles([a + e for a in RIB_AT for e in (-half, half)] + [math.asin(POINT_W / 2 / RIM_R) * e for e in (-1, 1)] + [0.0]
               + [2 * math.pi * (i + e) / DASHES for i in range(DASHES) for e in (0.0, 0.7)])
    # rim: shallow grips, and a pointer at angle 0
    d = np.mod(q * GRIPS / (2 * math.pi), 1.0)
    rim = RIM_R - GRIP_DEEP * (1 - np.cos(2 * np.pi * d)) / 2
    qq = np.where(q > math.pi, q - 2 * math.pi, q)
    # straight edge from (RIM_R, POINT_W / 2) to the tip (POINT_R, 0)
    x0, y0 = math.sqrt(RIM_R ** 2 - (POINT_W / 2) ** 2), POINT_W / 2
    tip = np.where(np.abs(qq) <= math.asin(y0 / RIM_R) + 2e-3, POINT_R * y0 / (np.sin(np.abs(qq)) * (POINT_R - x0) + np.cos(qq) * y0), 0.0)
    rim = np.maximum(rim, tip)
    rib = np.where(np.min([np.abs(np.angle(np.exp(1j * (q - a)))) for a in RIB_AT], axis=0) < half, CAP_R, BORE_R)
    dash = np.where(np.mod(q * DASHES / (2 * math.pi), 1.0) < 0.7, MARK, 0.0)
    prof = [(0, 0), (RING_R, 0), (RING_R, dash), (RING_R + RING_W, dash), (RING_R + RING_W, 0), (rim - 0.4, 0), (rim, 0.4), (rim, RIM_H)]
    prof += [(screw_r(q, z), z) for z in zs(RIM_H, z1)]
    prof += [(BORE_R, z1), (BORE_R, LID_T + RIB_H), (rib, LID_T + RIB_H), (rib, LID_T), (0, LID_T)]
    return sweep(q, prof)


LOW_R = R_MAJOR + CLEAR_R + 0.05        # below the nut's thread
CONE_H = 2.0


def nut_r(q, z, loose=0.0):
    """inside of the nut; loose: this much more room, across and at each flank (nut_L)"""
    zt, low, clear = NUT_H - ENGAGE, LOW_R + loose, CLEAR_R + loose
    if z <= zt:
        return np.full_like(q, low)
    r = thread(R_ROOT + clear, CREST_N + 2 * loose * (1 - FLANK / TH_D), q, z)
    r = np.maximum(r, low - 0.9 * (z - zt))                                 # 42 degree start of the thread, no overhang
    return np.maximum(r, np.interp(z, (NUT_H - 1.4, NUT_H), (0.0 + R_ROOT + clear - 0.05, R_MAJOR + clear)) if z > NUT_H - 1.4 else 0.0)


def nut(loose=0.0):
    half, ht = TAB_L / 2, TAB_W / 2
    corners = [math.atan2(half, ht), math.pi - math.atan2(half, ht), math.pi + math.atan2(half, ht), 2 * math.pi - math.atan2(half, ht)]
    e = math.acos(ht / BASE_R)
    q = angles(corners + [e, math.pi - e, math.pi + e, 2 * math.pi - e])
    c, s = np.maximum(np.abs(np.cos(q)), 1e-9), np.maximum(np.abs(np.sin(q)), 1e-9)
    foot = np.maximum(BASE_R, np.minimum(half / s, ht / c))
    outer = [(foot - 0.4, 0), (foot, 0.4), (foot, BASE_T), (NUT_R + loose, BASE_T), (NUT_R + loose, NUT_H)]
    inner = [(LOW_R + loose + 0.4, 0), (LOW_R + loose, 0.4)] + [(nut_r(q, z, loose), z) for z in zs(NUT_H - ENGAGE, NUT_H)]
    return ring_mesh(q, outer, inner)


def b_vol(a, b):
    c = a & b
    return 0.0 if c is None else (c.volume if hasattr(c, "volume") else sum(x.volume for x in c))


def thread_gap(up, spin=0.0, dz=0.0, extra=0.0, loose=0.0):
    """least radial room between screw and nut, rim `up` mm above the nut (negative: they collide). The screw's print frame is turned over."""
    q = np.linspace(0, 2 * np.pi, 361)[:-1]
    best = 9.0
    for z in np.arange(NUT_H - ENGAGE, NUT_H, 0.1):
        zp = RIM_H + (NUT_H + up + dz) - z                 # height in the screw's print frame
        if not RIM_H <= zp <= RIM_H + SCREW_L:
            continue
        ang = -(q - math.radians(PHASE + spin + 360.0 * up / PITCH))        # turned 180 degrees about x: angle changes sign
        best = min(best, float((nut_r(q, z, loose) - extra - screw_r(np.mod(ang, 2 * np.pi), zp)).min()))
    return best


PHASE = 0.0


def find_phase():
    """turn of the screw at which both flanks have the same room, and the free play up and down"""
    global PHASE
    free = [a for a in range(360) if thread_gap(10.0, a) > 0]
    assert free, "screw does not fit the nut"
    PHASE = float(np.degrees(np.angle(sum(np.exp(1j * np.radians(free))))))
    return len(free) / 360 * PITCH


def assembly_checks(St, S, N):
    out = {}
    # 1 thread: free over the whole travel, free play as designed, right-handed, holds at the top of its travel
    play = find_phase()
    out["axial_play_mm"] = round(play, 1)
    assert 0.5 <= play <= 0.7, play
    for up in np.arange(0.0, TRAVEL + 0.1, 3.0):
        assert thread_gap(float(up)) > 0.2, up
        assert thread_gap(float(up), extra=INTER_MACHINE_VARIATION_MM) > 0.05, ("tight printer", up)
        assert thread_gap(float(up), dz=1.0) < -0.3 and thread_gap(float(up), dz=-1.0) < -0.3, ("thread does not hold", up)
    # anticlockwise from above lifts: a quarter turn anticlockwise fits only a quarter of a pitch higher
    assert thread_gap(10.0, spin=90.0, dz=PITCH / 4) > 0.2 and thread_gap(10.0, spin=-90.0, dz=PITCH / 4) < 0
    out["thread_clear_radial_mm_low_nominal_high"] = [round(CLEAR_R + e, 2) for e in (-INTER_MACHINE_VARIATION_MM, 0, INTER_MACHINE_VARIATION_MM)]
    out["thread_clear_axial_each_flank_mm_low_nominal_high"] = [round(CLEAR_AX + e, 2) for e in (-INTER_MACHINE_VARIATION_MM, 0, INTER_MACHINE_VARIATION_MM)]
    out["thread_flank_to_flank_mm"] = round(CLEAR_AX * FLANK_SIN, 2)
    # nut_L: freer than nut on every printer, and the thread still holds
    for up in np.arange(0.0, TRAVEL + 0.1, 3.0):
        assert thread_gap(float(up), loose=LOOSER) > thread_gap(float(up)) + 0.05, ("nut_L is not looser", up)
        assert thread_gap(float(up), dz=1.0, loose=LOOSER) < -0.3 and thread_gap(float(up), dz=-1.0, loose=LOOSER) < -0.3, ("nut_L does not hold", up)
    free = [a for a in range(360) if thread_gap(10.0, a, loose=LOOSER) > 0]
    out["nut_L"] = {"radial_mm_each_side": round(CLEAR_R + LOOSER, 2), "axial_mm_each_flank": round(CLEAR_AX + LOOSER, 2), "flank_to_flank_mm": round((CLEAR_AX + LOOSER) * FLANK_SIN, 2),
                    "axial_play_mm": round(len(free) / 360 * PITCH, 1)}
    # 2 capsule R goes in from the open end, floor against the lid, between the ribs
    assert EM1.CAP_D / 2 + INTER_MACHINE_VARIATION_MM < CAP_R < BORE_R
    out["capsule_free_each_side_mm"] = CAP_PLAY
    out["capsule_back_to_open_end_mm"] = round(RIM_H + SCREW_L - LID_T - EM1.cap_h("R") - EM1.LETTER_RAISE, 1)
    # 3 the real wand in each slot, dots down, clear at nominal and 0.15 mm tighter; held on all sides but the front
    W = EM1.wand()
    for k in range(SLOTS):
        w = lambda x=0.0, y=0.0, z=0.0: Pos(x, y, shelf_z(k) + 0.02 + z) * W
        assert b_vol(w(), St) < 0.5, k
        for dy in (-1, 1):
            assert b_vol(w(0, dy * INTER_MACHINE_VARIATION_MM, INTER_MACHINE_VARIATION_MM), St) < 0.5
        for v in ((0, 2, 0), (0, -2, 0), (2, 0, 0), (0, 0, 2)):
            assert b_vol(w(*v), St) > 5, (k, v)
        for d in (10, 25, 45):
            assert b_vol(w(-d), St) < 0.5
    out["handle_in_slot_mm"] = round(HANDLE_END - FRONT, 1)
    out["head_hangs_down_mm_at_the_magnet"] = round(SLOT_OVER / (HANDLE_END - FRONT) * FRONT, 1)
    # 4 heights: platform of the scale above the table, for each slot, so that the paper gap and four turns down fit
    need = TURNS * PITCH
    rng = []
    for k in range(SLOTS):
        lo, hi = JACK_MIN + need + PAPER - shelf_z(k), JACK_MAX + PAPER - shelf_z(k)
        rng.append([round(lo, 1), round(hi, 1)])
    out["platform_height_for_slot_mm"] = {f"slot {k + 1}": r for k, r in enumerate(rng)}
    assert all(rng[k][0] <= rng[k + 1][1] for k in range(SLOTS - 1)), rng
    out["platform_height_mm"] = [rng[-1][0], rng[0][1]]
    out["gap_with_the_screw_right_down_mm"] = [round(need + PAPER, 1), round(TRAVEL + PAPER, 1)]
    # 5 jack beside the scale
    out["room_from_stand_front_to_nut_foot_mm"] = round(FRONT - BASE_R, 1)
    out["room_from_stand_front_to_pointer_mm"] = round(FRONT - POINT_R, 1)
    assert FRONT - POINT_R >= 30
    # 6 the ring shows outside the wand's head
    assert RING_R >= EM1.HEAD_D / 2 + 0.5 and LID_T - MARK >= 2.0
    # 7 magnet to coin
    out["magnet_to_coin_least_mm"] = round(EM1.SKIN + LID_T + EM1.FLOOR, 1)
    # 8 steady: pull at its largest at the middle of the magnet, bottle on the frame
    h = MODEL.homes()
    F = h["max_g"] * 9.81e-3
    wand_g = 12.1 + 18.4
    tip = F * FRONT + wand_g * 9.81e-3 * (FRONT - 20)
    hold = 480 * 9.81e-3 * (BACK + WALL + BOTTLE_D[0] / 2 - FRONT)
    out["tips_at_times_the_largest_pull_with_full_bottle"] = round((hold - wand_g * 9.81e-3 * (FRONT - 20)) / (F * FRONT), 1)
    assert hold > 1.4 * tip
    out["largest_pull_g"], out["largest_pull_N"] = h["max_g"], round(F, 1)
    com = St.volume * PLA / 1000
    out["without_bottle_the_stand_tips_at_g"] = round((com * (St.center().X - FRONT) - wand_g * (FRONT - 20)) / FRONT, 0)
    # 9 the pull lifts the jack if its foot is not taped
    out["jack_with_capsule_g_solid"] = round((S.volume + N.volume) * PLA / 1000 + 6.9, 0)
    # 10 bending of the wand's handle under the largest pull
    I = EM1.HANDLE_W * EM1.HEAD_H ** 3 / 12
    out["handle_bends_mm"] = round(F * FRONT ** 3 / (3 * 1500 * I), 2)
    return out, h


def main():
    os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
    chk_in = {"skin": EM1.SKIN, "lid": LID_T, "floor": EM1.FLOOR, "pitch": PITCH, "play": 2 * CLEAR_AX, "drop": EM1.CAPSULE_POCKET_H - EM1.COIN_T["2c"]}
    for k, v in chk_in.items():
        assert abs(MODEL.INPUTS[k]["value"] - v) < 1e-6, ("model.py INPUTS differ from the CAD", k, v)
    St, S, N, NL = stand(), screw(), nut(), nut(LOOSER)
    assert len(St.solids()) == 1
    chk, h = assembly_checks(St, S, N)
    bbox = {}
    m = trimesh.load(export_part(St, OUT, "stand"), force="mesh")
    bbox["stand"] = m.bounds[1] - m.bounds[0]
    for n, t in (("screw", S), ("nut", N), ("nut_L", NL)):
        assert t.is_watertight and len(t.split()) == 1, n
        t.export(os.path.join(OUT, n + ".stl")); t.export(os.path.join(OUT, n + ".3mf"))
        render_preview(os.path.join(OUT, n + ".stl"), os.path.join(OUT, "preview", n + ".png"), title=n)
        bbox[n] = t.bounds[1] - t.bounds[0]
    bbox = {k: [round(float(x), 2) for x in v] for k, v in bbox.items()}
    ru, wr = MODEL.homes(how="ruler"), MODEL.homes(how="wrong")
    r = lambda t: [round(x) for x in t]
    pc = lambda q, k: round(100 * q[k])
    orc = {**{f"g{t}_{n}": r(h[f"g{t}"])[i] for t in MODEL.TURNS for i, n in enumerate(("low", "middle", "high"))},
           "left_after_turn_pct": {k[-1]: r(h[k]) for k in ("left1", "left2", "left3")}, "first_turn_share_of_all_lost_pct": r(h["first_share"]),
           "tries_differ_g": {"turn 0": r(h["spread0"]), "turn 1": r(h["spread1"])}, "largest_pull_g": h["max_g"],
           "homes_pct": {k: pc(h, k) for k in ("first_turn_most", "less_than_half_1_2", "shrinks_1_to_3", "nearly_gone_at_4", "all")},
           "homes_all_pct_gaps_set_with_a_ruler": pc(ru, "all"), "homes_all_pct_capsule_wrong_way": pc(wr, "all"),
           "turn_mm": PITCH, "turns": TURNS, "platform_low_mm": math.ceil(chk["platform_height_mm"][0]), "platform_high_mm": math.floor(chk["platform_height_mm"][1]),
           "gap_screw_down_low_mm": math.ceil(chk["gap_with_the_screw_right_down_mm"][0]), "gap_screw_down_high_mm": math.floor(chk["gap_with_the_screw_right_down_mm"][1]),
           "magnet_to_coin_least_mm": chk["magnet_to_coin_least_mm"], "size_mm": bbox,
           "eye": "in front of the scale's display; for the pointer, in front of the jack, looking down at about 30 degrees"}
    print(json.dumps(chk, indent=1)); print(json.dumps(orc, indent=1))
    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    for k in range(SLOTS):
        f("stand", f"slot_{k + 1}", (FRONT, 0, shelf_z(k) + EM1.HEAD_H / 2), f"slot {k + 1} from below: the wand's handle goes in here, dots down")
        f("stand", f"wand_origin_slot_{k + 1}", (0, 0, shelf_z(k)), "place of the wand's own origin (middle of the magnet, dotted face) in this slot; the wand is not turned")
    f("stand", "bottle", (BACK + FRAME_L / 2 + WALL / 2, 0, PLATE_T), "middle of the frame: the full bottle stands here")
    f("stand", "front", (FRONT, 0, PLATE_T), "front of the stand: level with the edge of the scale's platform")
    f("screw", "pointer", (POINT_R, 0, RIM_H / 2), "tip of the pointer on the rim")
    f("screw", "ring", (0, RING_R + RING_W / 2, 0), "ring cut into the lid: the wand's head stands inside it")
    f("screw", "rim", (0, RIM_R, RIM_H / 2), "ridged rim: turn here")
    f("screw", "capsule_place", (0, 0, LID_T), "inside of the lid: the capsule's floor lies here, its letter R towards the open end")
    f("screw", "open_end", (0, 0, RIM_H + SCREW_L), "open end (bottom in use)")
    f("nut", "thread", (0, 0, NUT_H), "the screw goes in here from above")
    f("nut", "tab_left", (0, -TAB_L / 2 + 6, BASE_T), "foot: tape goes over it")
    f("nut", "tab_right", (0, TAB_L / 2 - 6, BASE_T), "foot: tape goes over it")
    f("nut", "mark", (NUT_R, 0, NUT_H - 8), "tape with a pencil line goes here, under the pointer")
    f("nut", "screw_pose", (0, 0, 0), f"screw in use: turn 180 degrees about x, then lift by {NUT_H + RIM_H:.0f} mm + the opening between rim and nut (0 to {TRAVEL:.0f} mm); "
      f"turn it about z by {PHASE:.1f} + {360 / PITCH:.0f} x opening degrees")
    face = {"stand": "its base on the bed, slots up", "nut": "its foot on the bed", "screw": "its lid on the bed, open end up"}
    role = {"stand": "stands on the scale; holds the wand's handle in one of three slots, the bottle on its frame", "nut": "stands on the table, taped down; the screw turns in it",
            "screw": "holds coin capsule R under a closed lid; one turn moves it 4 mm"}
    marks = {"stand": ["none"], "nut": ["none"], "screw": ["pointer on the rim", f"ring {2 * RING_R:.0f} mm across, {MARK} mm deep, in the lid"]}
    wall = {"stand": WALL, "nut": NUT_WALL, "screw": round(R_ROOT - BORE_R, 2)}
    pj = [{"id": k, "name": k, "qty": 1, "bbox_mm": bbox[k], "min_wall_mm": wall[k], "role": role[k], "load_path": True, "small": False, "marks": marks[k],
           "print_face": face[k]} for k in ("stand", "nut", "screw")]
    pj.append({"id": "nut_L", "name": "nut_L", "qty": 0, "bbox_mm": bbox["nut_L"], "min_wall_mm": NUT_WALL, "load_path": True, "small": False, "marks": ["none"], "print_face": face["nut"],
               "role": f"looser nut, {LOOSER:.2f} mm more room on each side; only if the screw is still stiff in the nut after ten turns", "variant": "nut"})
    rows = {k: [k, "1", face[k]] for k in face}
    rows["nut_L"] = ["nut_L (looser nut, only if the test fit asks for it)", "0 (spare)", face["nut"]]
    for n, d in (("oracle", orc), ("features", feats), ("parts", pj), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
