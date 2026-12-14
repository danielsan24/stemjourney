#!/usr/bin/env python3
"""PL-2 Telling Time with the Sun: stand, cap, scale strip (build123d), stage 2A, build run 9 (s2a-r9-PL-2).

Original design, redesign from concept (spec section 11, CAND-363): no outside geometry. The skewer sizes, the skewer bore
clearance, the collet slit and the one-turn tape shim are the project's own standard from DY-3
(experiments/DY-3/cad/dy_3.py), imported, never retyped. Run:
    .venv/bin/python experiments/PL-2/cad/pl_2.py

Use frame: z = 0 is the paper, the stick axis is x = y = 0.
  stand        x1  round foot (disc, flat on the paper) with a central socket boss. Inside the boss: a guide bore for the
                   skewer down to a floor (sets the height), and on top a collet of three fingers that grips a 3-4 mm
                   skewer. Printed foot down (= use orientation).
  cap          x1  flat round disc (casts a round shadow whose middle is dotted) with a collet tube under it for the
                   skewer's top. Printed disc down on the bed (in use it is upside down: disc on top).
  scale_strip  x1  flat strip; a half-round notch at one end fits round the socket boss, so the scale reads from the stick
                   axis (0). Ticks every 5 mm, numbers every 10 mm from 20 to 170 (cut 0.6 mm), a straight groove along it
                   and a square end for the upright check. Printed flat.
The cap's shadow middle is the shadow of the disc centre: a horizontal disc casts a round shadow of its own size at any
sun height, so its middle is well defined (H = height of the disc mid-plane above the paper).
"""
import importlib.util
import json
import math
import os
import random
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Pos, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "DY-3", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
import dy_3  # noqa: E402  skewer standard (one standard, read-only)

OUT = os.path.join(HERE, "out")


def load_model():
    spec = importlib.util.spec_from_file_location("pl2_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = load_model()

# ---------------------------------------------------------------- from DY-3 (never retyped)
SKEWER_D = dy_3.SKEWER_D                  # (3.0, 4.0) wooden skewer, smallest and largest allowed
BOUGHT_CLEAR = dy_3.BOUGHT_CLEAR          # +0.15 on any bore that receives a bought object
TAPE_T = dy_3.TAPE_T                      # one turn of tape: +0.15 on the diameter (adjustable feature)
SLIT_W = dy_3.SLIT_W                      # 0.8 collet slit
N_SLITS = dy_3.N_SLITS                    # 3 fingers
FINGER_T = dy_3.FINGER_T                  # 1.6 finger wall (load-bearing >= 1.6)
MACHINE_VAR = dy_3.MACHINE_VAR            # +-0.15 printer variation
strain = dy_3.strain                      # 1.5 t y / L^2
CH = 0.4                                  # first-layer chamfer and bore lead-in
MARK_D = 0.6                              # every cut mark 0.6 mm deep
EXT = 1.0
FUSE = 0.5                                # a collet tube starts 0.5 mm inside the solid it rises from (one fused body)
STEP_Z = 0.6                              # the guide bore ends 0.6 mm under the boss top; a 45 deg cone leads to the finger bore
PLA = 1.24                                # g/cm3

# ---------------------------------------------------------------- household objects
SKEWER_CUT = 130.0                        # the grown-up cuts the skewer to 13 cm (sets H; spec 13)
SKEWER_CUT_TOL = 5.0                      # a cut within +-0.5 cm
WOOD = 0.70                               # g/cm3, bamboo skewer (assumed, not measured)

# ---------------------------------------------------------------- fits and clearances (named; fit class in comment)
GUIDE_BORE = SKEWER_D[1] + BOUGHT_CLEAR   # 4.15: location + bought object for the 4 mm skewer; the lower bore that leads it to the floor
FINGER_BORE = SKEWER_D[0] - 0.05          # 2.95: press (-0.05) on the 3 mm skewer; the fingers open for 4 mm (strain asserted)
CAP_BORE = FINGER_BORE                    # 2.95: the cap's collet, the same press on the 3 mm skewer
NOTCH_CLEAR = 0.40                        # free +0.40 (diametral): the strip's notch round the socket boss
TAPE_TURNS_FALLBACK = 1                   # adjustable feature: one turn of tape on the skewer where it is loose

# ---------------------------------------------------------------- part sizes (not fits)
FOOT_D = 52.0                             # foot disc; radius 26 < the shortest dot (29 mm: Spain 36 N, June, H 130) so no dot falls on it
FOOT_T = 3.0
BOSS_D = 22.0                             # socket boss (the strip notch fits round it)
BOSS_H = 14.0                             # solid boss top above the paper; the collet rises above it
SOCKET_FLOOR = 3.5                        # skewer foot rests here (solid under it, 17 layers)
FINGER_L = 12.0                           # stand collet fingers (slits from the boss top to the collet top)
COLLET_OD = FINGER_BORE + 2 * FINGER_T    # 6.15
STAND_H = BOSS_H + FINGER_L               # 26.0
CAP_D, CAP_DISC_T = 30.0, 3.0             # cap disc; the shadow is a 30 mm circle
CAP_FINGER_L = 11.0                       # cap collet fingers, rooted on the disc
CAP_COLLET_OD = CAP_BORE + 2 * FINGER_T
STRIP_W, STRIP_T = 30.0, 3.0
SCALE_MAX = 165                           # last tick (mm from the stick axis); the strip stays inside the 170 mm envelope
STRIP_L = SCALE_MAX + 3.0                 # 168 (envelope 170, A1 mini native)
NOTCH_D = BOSS_D + NOTCH_CLEAR            # 22.4
TICK_W, TICK_L5, TICK_L10 = 0.8, 5.0, 8.0
NUM_H = 3.5                               # numbers 3.5 mm tall, cut 0.6 mm (>= 3 mm rule)
GROOVE_W = 1.0                            # the straight groove along the strip

# ---------------------------------------------------------------- derived: height of the cap's middle
SKEWER_TOP = SOCKET_FLOOR + SKEWER_CUT    # the skewer top meets the cap disc's underside
H = SKEWER_TOP + CAP_DISC_T / 2           # 135.0 mm: middle of the cap disc above the paper
H_RANGE = (H - SKEWER_CUT_TOL, H + SKEWER_CUT_TOL)


def _bore(d, z0, z1):
    return Pos(0, 0, z0) * Cylinder(d / 2, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def _slits(od, z0, z1):
    c = None
    for i in range(N_SLITS):
        s = Rot(0, 0, 90 + 120 * i) * Pos(od / 2, 0, z0) * Box(od, SLIT_W, z1 - z0 + EXT, align=(Align.CENTER, Align.CENTER, Align.MIN))
        c = s if c is None else c + s
    return c


def _lead(d, z_top):
    """0.4 mm 45 deg lead-in where the skewer enters a bore at z_top."""
    return Pos(0, 0, z_top - CH) * Cone(d / 2, d / 2 + CH + 0.01, CH + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN))


def stand():
    s = Pos(0, 0, FOOT_T / 2) * Cylinder(FOOT_D / 2, FOOT_T)
    s = chamfer(s.edges().group_by(Axis.Z)[0], CH)
    s += _bore(BOSS_D, 0, BOSS_H)
    s += _bore(COLLET_OD, BOSS_H - FUSE, STAND_H)
    s -= _bore(GUIDE_BORE, SOCKET_FLOOR, BOSS_H - STEP_Z)
    # 45 deg step from the guide bore to the finger bore (no flat overhang)
    s -= Pos(0, 0, BOSS_H - STEP_Z) * Cone(GUIDE_BORE / 2, FINGER_BORE / 2, (GUIDE_BORE - FINGER_BORE) / 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s -= _bore(FINGER_BORE, BOSS_H - STEP_Z, STAND_H + EXT)
    s -= _lead(FINGER_BORE, STAND_H)
    s -= _slits(COLLET_OD, BOSS_H, STAND_H)
    return s


def cap():
    """print frame: disc on the bed (z 0..3), collet up. In use it is turned over onto the skewer's top."""
    c = Pos(0, 0, CAP_DISC_T / 2) * Cylinder(CAP_D / 2, CAP_DISC_T)
    c = chamfer(c.edges().group_by(Axis.Z)[0], CH)
    top = CAP_DISC_T + CAP_FINGER_L
    c += _bore(CAP_COLLET_OD, CAP_DISC_T - FUSE, top)
    c -= _bore(CAP_BORE, CAP_DISC_T, top + EXT)
    c -= _lead(CAP_BORE, top)
    c -= _slits(CAP_COLLET_OD, CAP_DISC_T, top)
    return c


def strip():
    """print frame: flat; x along the scale, x = 0 = stick axis (notch centre), y = 0 the strip middle."""
    s = Pos(STRIP_L / 2, 0, STRIP_T / 2) * Box(STRIP_L, STRIP_W, STRIP_T)
    s = chamfer(s.edges().group_by(Axis.Z)[0], CH)
    s -= _bore(NOTCH_D, -EXT, STRIP_T + EXT)
    y_edge = STRIP_W / 2
    for mm in range(15, SCALE_MAX + 1, 5):
        L = TICK_L10 if mm % 10 == 0 else TICK_L5
        s -= Pos(mm, y_edge - L / 2 + 0.01, STRIP_T) * Box(TICK_W, L + 0.02, 2 * MARK_D)
    for mm in range(20, SCALE_MAX, 10):
        s -= Pos(mm, y_edge - TICK_L10 - 1.5 - NUM_H / 2, STRIP_T - MARK_D) * extrude(stroke_text(str(mm), height=NUM_H), 2 * MARK_D)
    gy = -y_edge + 4.0
    s -= Pos((NOTCH_D / 2 + 3 + STRIP_L - 1.5) / 2, gy, STRIP_T) * Box(STRIP_L - 1.5 - NOTCH_D / 2 - 3, GROOVE_W, 2 * MARK_D)
    return s


def build():
    return {"stand": stand(), "cap": cap(), "scale_strip": strip()}


def posed(parts, skewer_d):
    """use pose: stand as printed, skewer on the socket floor, cap turned over onto the skewer top, strip on the foot."""
    sk = _bore(skewer_d, SOCKET_FLOOR, SKEWER_TOP)
    cp = Pos(0, 0, SKEWER_TOP + CAP_DISC_T) * Rot(180, 0, 0) * parts["cap"]
    st = Pos(0, 0, FOOT_T) * Rot(0, 0, 90) * parts["scale_strip"]
    return {"stand": parts["stand"], "skewer": sk, "cap": cp, "strip": st}


# ---------------------------------------------------------------- assembly checks
def assembly_checks(parts):
    res = {}
    S, C, T = parts["stand"], parts["cap"], parts["scale_strip"]
    # 1 mating pairs, nominal and +-0.15
    fits = {}
    for e in (-MACHINE_VAR, 0.0, MACHINE_VAR):
        g = GUIDE_BORE + e
        assert g >= SKEWER_D[1] - 1e-9, ("4 mm skewer reaches the floor", e)
        n = NOTCH_D + e
        assert n >= BOSS_D + 0.25 - 1e-9, ("notch stays free", e)
        fits[f"{e:+.2f}"] = {"guide_minus_4mm": round(g - SKEWER_D[1], 3), "finger_bore_minus_3mm": round(FINGER_BORE + e - SKEWER_D[0], 3),
                             "notch_minus_boss": round(n - BOSS_D, 3)}
    res["fits"] = fits
    # 2 interfaces on the exported solids
    assert not S.is_inside((0, 0, SOCKET_FLOOR + 2)) and S.is_inside((0, 0, SOCKET_FLOOR - 1)), "socket floor"
    assert not S.is_inside((0, 0, STAND_H - 2)), "finger bore"
    assert S.is_inside((FINGER_BORE / 2 + FINGER_T / 2, 0, STAND_H - 2)) or S.is_inside((0, FINGER_BORE / 2 + FINGER_T / 2, STAND_H - 2)), "finger wall"
    assert not S.is_inside((GUIDE_BORE / 2 - 0.2, 0, SOCKET_FLOOR + 5)), "guide bore"
    assert S.is_inside((BOSS_D / 2 - 1, 0, BOSS_H - 1)) and S.is_inside((FOOT_D / 2 - 2, 0, FOOT_T / 2)), "boss / foot"
    assert not C.is_inside((0, 0, CAP_DISC_T + 3)) and C.is_inside((0, 0, CAP_DISC_T / 2)), "cap bore blind on the disc"
    assert C.is_inside((CAP_D / 2 - 1, 0, CAP_DISC_T / 2)), "cap disc"
    assert not T.is_inside((0, 0, STRIP_T / 2)) and not T.is_inside((NOTCH_D / 2 - 0.1, 0, STRIP_T / 2)), "notch"
    assert T.is_inside((NOTCH_D / 2 + 1, 0, STRIP_T / 2)), "strip"
    for mm in (20, 100, SCALE_MAX):
        assert not T.is_inside((mm, STRIP_W / 2 - 1, STRIP_T - MARK_D / 2)) and T.is_inside((mm, STRIP_W / 2 - 1, STRIP_T - MARK_D - 0.3)), ("tick", mm)
    # 3 posed assembly: no intersections (each skewer size)
    for d in SKEWER_D:
        P = posed(parts, d)
        ks = list(P)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                v = (P[ks[i]] & P[ks[j]]).volume
                if "skewer" in (ks[i], ks[j]):
                    continue    # the skewer presses the fingers (that is the fit); checked by the strain rows
                assert v < 1.0, (ks[i], ks[j], v)
    # the skewer clears the guide-to-finger step only for <= finger bore + finger opening (it is pushed through)
    # 4 collet strain: worst case = the 4 mm skewer in a bore printed 0.15 tight
    sn = {}
    for nm, L, b in (("stand_collet", FINGER_L, FINGER_BORE), ("cap_collet", CAP_FINGER_L, CAP_BORE)):
        y = (SKEWER_D[1] - (b - MACHINE_VAR)) / 2
        e = strain(FINGER_T, y, L)
        assert e <= 0.015, (nm, e)
        y3 = (SKEWER_D[0] - (b + MACHINE_VAR)) / 2
        sn[nm] = {"t": FINGER_T, "L": L, "y_4mm_tight": round(y, 3), "strain_pct": round(100 * e, 2),
                  "3mm_in_loose_print": round(y3 * 2, 3), "3mm_loose_print_plus_one_turn_tape": round(y3 * 2 + 2 * TAPE_T, 3)}
        assert y3 * 2 + 2 * TAPE_T >= -1e-9, "one turn of tape grips a 3 mm skewer in a loose print"
    res["collet_strain"] = sn
    res["undo"] = "the cap pulls off the skewer and the skewer pulls out of the stand by hand; nothing glued; the strip lies loose"
    # fallback (spec 8, lesson 91): 2.5 mm skewer with one turn of tape
    fb = 2.5 + 2 * TAPE_T * TAPE_TURNS_FALLBACK
    res["fallback_2_5mm_one_turn"] = {"diameter": round(fb, 3), "finger_bore": FINGER_BORE, "grips": fb >= FINGER_BORE,
                                      "turns_needed": math.ceil((FINGER_BORE - 2.5) / (2 * TAPE_T) - 1e-9)}
    # uprightness: the stick axis = the boss axis; tilt in the collet (diametral play over the finger length)
    res["tilt_deg_max_3mm_loose_print"] = round(math.degrees(math.atan(max(0.0, FINGER_BORE + MACHINE_VAR - SKEWER_D[0]) / FINGER_L)), 2)
    # 5 the reading: H and the scale reach
    assert abs(H - 135.0) < 1e-6, H
    res["H_mm"] = H
    res["H_range_mm"] = list(H_RANGE)
    # 6 household: shortest dot clears the foot (dot on paper, not on the foot)
    b = bands(H_RANGE[0], 1500, 7)
    lmin = min(r["dot_len_mm"][0] for r in b["by_country"].values())
    assert lmin - FOOT_D / 2 >= 2.0, ("shortest dot over the foot", lmin)
    res["shortest_dot_any_country_mm"] = lmin
    # 7 mass sanity (filled in after check_mesh)
    res["solid_g"] = {k: round(v.volume / 1000 * PLA, 2) for k, v in parts.items()}
    # 8 raised load: the cap on the stick; tipping force at the cap middle, foot not taped
    m_stand = S.volume / 1000 * PLA
    m_cap = C.volume / 1000 * PLA
    tip = {}
    for d in SKEWER_D:
        m_sk = math.pi * (d / 20) ** 2 * SKEWER_CUT / 10 * WOOD
        mt = m_stand + m_cap + m_sk
        F = mt / 1000 * 9.81 * (FOOT_D / 2) / H
        tip[f"{d:.0f}mm_skewer"] = round(F, 3)
    res["tip_push_N_untaped"] = tip
    res["retention"] = ("cap: collet on the skewer (pull to undo); stand: two pieces of tape across the foot edge on the sunny side "
                        "(foot rim 15 mm wide outside the boss); the 0.03 N tipping push says gravity alone is not enough")
    assert FOOT_D / 2 - BOSS_D / 2 >= 12.0, "tape room on the foot"
    return res


# ---------------------------------------------------------------- oracle: the five countries (37-54 N; Spain from 36 N)
COUNTRIES = {   # lat range, (local longitude - time-zone meridian) range in degrees (east +), summer time 60 min in all
    "US": {"lat": (37.0, 49.0), "dlon": (-13.0, 8.0), "note": "Eastern/Central/Mountain/Pacific zones, DST; Maine 67 W (+8) to the Texas panhandle 103 W in Central (-13); Arizona (no DST) and places south of 37 N not modelled"},
    "IT": {"lat": (37.0, 47.0), "dlon": (-8.0, 3.5), "note": "CEST, meridian 15 E; 7 to 18.5 E"},
    "FR": {"lat": (42.3, 51.1), "dlon": (-19.8, -6.8), "note": "CEST; Brest 4.8 W to Strasbourg 8.2 E"},
    "ES": {"lat": (36.0, 43.8), "dlon": (-24.3, -11.7), "note": "CEST, peninsula; Galicia 9.3 W to Catalonia 3.3 E; Canary Islands not modelled"},
    "DE": {"lat": (47.3, 55.1), "dlon": (-9.1, 0.0), "note": "CEST; 5.9 to 15.0 E"},
}
DAY_RANGE = (115.0, 240.0)
DOTS = ["11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"]  # 2C run 9: orchestrator window 11:00-15:30
I12 = DOTS.index("12:00")
LAT_BANDS = [(36.0, 42.0), (42.0, 48.0), (48.0, 55.1)]


def _hm(m):
    return f"{12 + int(m // 60)}:{int(round(m % 60)):02d}" if round(m % 60) < 60 else f"{13 + int(m // 60)}:00"


def bands(Hh=None, N=2000, seed=20261213):
    Hh = H if Hh is None else Hh
    rng = random.Random(seed)
    sl, sc = MODEL.NOISE["length"]["sd"], MODEL.NOISE["clock"]["sd"]

    def run(lat_r, dlon_r):
        noons, exc, lens, short, fail, last = [], [], [], {}, 0, 0
        for _ in range(N):
            p = {"H": Hh, "lat": rng.uniform(*lat_r), "lon": 15.0 + rng.uniform(*dlon_r), "day": rng.uniform(*DAY_RANGE)}
            ds = MODEL.dots(p)
            noons.append(MODEL.noon_min(p))
            exc.append(ds[I12] - min(ds))
            lens += [min(ds), max(ds)]
            cd = [MODEL.length_at(p, 60 + t + rng.gauss(0, sc)) + rng.gauss(0, sl) for t in MODEL.INPUTS["dot_times"]["value"]]
            k = DOTS[cd.index(min(cd))]
            short[k] = short.get(k, 0) + 1
            fail += cd[I12] <= min(cd) + 2.0
            last += cd.index(min(cd)) == len(DOTS) - 1
        noons.sort(); exc.sort(); lens.sort()
        q = lambda a, f: a[int(f * (len(a) - 1))]
        return {"sun_noon_clock": [_hm(noons[0]), _hm(noons[-1])], "sun_noon_clock_p05_p95": [_hm(q(noons, .05)), _hm(q(noons, .95))],
                "shortest_dot_pct": {k: round(100 * short.get(k, 0) / N, 1) for k in DOTS if short.get(k)},
                "excess12_mm_p05_p95": [round(q(exc, .05), 1), round(q(exc, .95), 1)], "excess12_mm_min": round(exc[0], 1),
                "dot_len_mm": [round(lens[0]), round(lens[-1])], "dot_len_mm_p02_p98": [round(q(lens, .02)), round(q(lens, .98))],
                "twelve_read_shortest_or_tied_pct": round(100 * fail / N, 1),
                "shortest_is_last_dot_pct": round(100 * last / N, 1)}

    out = {"by_country": {}, "by_country_and_lat_band": {}}
    for c, d in COUNTRIES.items():
        out["by_country"][c] = run(d["lat"], d["dlon"]) | {"lat": list(d["lat"]), "dlon_deg": list(d["dlon"]), "note": d["note"]}
        for lo, hi in LAT_BANDS:
            a, b = max(lo, d["lat"][0]), min(hi, d["lat"][1])
            if b - a >= 1.0:
                out["by_country_and_lat_band"][f"{c} {a:.0f}-{b:.0f} N"] = run((a, b), d["dlon"])
    return out


def oracle():
    b = bands()
    allc = b["by_country"]
    o = {
        "_note": ("model estimates (experiments/PL-2/model.py run on the as-built H), not bench-tested; 2000 simulated homes per "
                  "country and per band, uniform over latitude, (longitude - time-zone meridian) and day 115-240 (late April to "
                  "late August), child noise 2 mm / 2 min; summer time in every row"),
        "skewer_len": SKEWER_CUT / 10,
        "first_dot": DOTS[0],
        "dot_step": 30,
        "H_mm": H, "H_range_mm_with_cut_tol": list(H_RANGE),
        "excess12_lo": min(r["excess12_mm_p05_p95"][0] for r in allc.values()),
        "excess12_hi": max(r["excess12_mm_p05_p95"][1] for r in allc.values()),
        "len_lo": min(r["dot_len_mm"][0] for r in allc.values()),
        "len_hi": max(r["dot_len_mm"][1] for r in allc.values()),
        "_top_level": "excess12_lo/hi and len_lo/hi are the union over the five countries (p05/p95 for excess, min/max for length); per-country rows below are what each edition prints",
        "scale_strip_reads_to_mm": SCALE_MAX,
        "reading": "length from the stick axis (the notch centre, 0) to the dot at the middle of the cap's round shadow, read on the strip laid from the boss to the dot",
        "eye_position": "straight above the dot, looking down on the strip (features.json 'eye')",
        "profile_shadow_length": ["falls (dots come nearer)", "shortest near sun noon", "rises (dots go further)"],
        "cer_evidence": "the ten lengths in mm against the clock time; the shortest dot's time against 12:00",
    } | b
    return o


PRINT = {
    "stand": (f"stand (foot Ø {FOOT_D:.0f}, boss Ø {BOSS_D:.0f}, collet for 3-4 mm skewers)", "1", "foot on the bed, collet up"),
    "cap": (f"cap (disc Ø {CAP_D:.0f}, collet)", "1", "disc on the bed, collet up"),
    "scale_strip": (f"scale strip ({STRIP_L:.0f} × {STRIP_W:.0f}, ticks to {SCALE_MAX} mm, notch)", "1", "flat, marks up"),
}


def write_outputs(parts, res, orc):
    names = {"stand": "stand", "cap": "cap", "scale_strip": "scale strip"}
    marks = {"stand": ["none (the boss is the strip's reference; tape goes across the foot edge on the sunny side)"],
             "cap": ["none"],
             "scale_strip": ["ticks every 5 mm from 15 to 165 mm (cut 0.6 mm, 10 mm ticks longer)", "numbers 20 to 160 every 10 mm, 3.5 mm tall, cut 0.6 mm",
                             "straight groove along the strip, 1 mm wide, cut 0.6 mm (upright check, with the square end)",
                             "half-round notch Ø 22.4 at the 0 end (fits round the boss: 0 = stick axis)"]}
    walls = {"stand": FINGER_T, "cap": FINGER_T, "scale_strip": (STRIP_W - NOTCH_D) / 2}
    pj = []
    for n, s in parts.items():
        bb = s.bounding_box()
        pj.append({"id": n, "name": names[n], "qty": 1,
                   "bbox_mm": [round(bb.max.X - bb.min.X, 2), round(bb.max.Y - bb.min.Y, 2), round(bb.max.Z - bb.min.Z, 2)],
                   "min_wall_mm": walls[n], "role": {"stand": "frame", "cap": "marker", "scale_strip": "measure"}[n],
                   "load_path": n == "stand", "small": False, "marks": marks[n], "print_face": PRINT[n][2]})
    json.dump({"parts": pj, "_note": "names and counts equal contract.json parts; grams and hours are model estimates (tools/check_mesh.py)"},
              open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(orc, open(os.path.join(HERE, "oracle.json"), "w"), indent=1, ensure_ascii=False)
    feats = [
        {"part": "stand", "feature": "socket collet top (push the skewer in here)", "xyz": [0, 0, STAND_H], "face": "top"},
        {"part": "stand", "feature": "socket floor (skewer foot)", "xyz": [0, 0, SOCKET_FLOOR], "face": "inside"},
        {"part": "stand", "feature": "boss (the strip's notch fits round it)", "xyz": [BOSS_D / 2, 0, BOSS_H / 2], "face": "side"},
        {"part": "stand", "feature": "foot edge, tape here (sunny side)", "xyz": [0, -(FOOT_D / 2 - 4), FOOT_T], "face": "top"},
        {"part": "stand", "feature": "foot edge, tape here (sunny side, second piece)", "xyz": [FOOT_D / 2 - 4, -8, FOOT_T], "face": "top"},
        {"part": "cap", "feature": "disc middle (its shadow's middle is the dot), use frame", "xyz": [0, 0, H], "face": "disc"},
        {"part": "cap", "feature": "collet mouth (print frame)", "xyz": [0, 0, CAP_DISC_T + CAP_FINGER_L], "face": "top"},
        {"part": "scale_strip", "feature": "0 = notch centre = stick axis", "xyz": [0, 0, STRIP_T], "face": "top"},
        {"part": "scale_strip", "feature": "number 100", "xyz": [100, STRIP_W / 2 - TICK_L10 - 1.5 - NUM_H / 2, STRIP_T], "face": "top"},
        {"part": "scale_strip", "feature": "last tick 165", "xyz": [SCALE_MAX, STRIP_W / 2 - TICK_L10 / 2, STRIP_T], "face": "top"},
        {"part": "scale_strip", "feature": "straight groove (upright check)", "xyz": [100, -STRIP_W / 2 + 4, STRIP_T], "face": "top"},
        {"part": "scale_strip", "feature": "square end (stand the strip on it beside the stick)", "xyz": [STRIP_L, 0, STRIP_T / 2], "face": "end"},
        {"part": "scale_strip", "feature": "eye: straight above the dot when reading", "xyz": [100, 0, 300.0], "face": "above"},
    ]
    json.dump(feats, open(os.path.join(HERE, "features.json"), "w"), indent=1, ensure_ascii=False)
    json.dump({k: list(v) for k, v in PRINT.items()}, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(res, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    parts = build()
    res = assembly_checks(parts)
    orc = oracle()
    for n, s in parts.items():
        export_part(s, OUT, n)
    write_outputs(parts, res, orc)
    print("assembly_checks: all passed", json.dumps(res, default=str))
