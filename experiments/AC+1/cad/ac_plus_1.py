#!/usr/bin/env python3
"""AC+1 The Wave Ladder: parametric parts (build123d) for the activity card. Run:  .venv/bin/python experiments/AC+1/cad/ac_plus_1.py

Original design, redesign from concept: no outside geometry, no outside number.

What it is: twelve flat BARS and two HANDLES hang on one long string that goes down through the left holes and up through the right ones.
Under each hole is a KEYHOLE SLIT that gets narrower towards the bar's flat edge: the string is pressed down into it and jams, whatever its
thickness (0.7 to 1.5 mm). A closed hole: the string cannot leave the bar. Two RACKS, end to end on the table, hold everything upright and
24 mm apart while the string goes through and is pressed in. A roll of tape hangs from the middle hole of the bottom handle and keeps the
strings taut.

Part frames (mm), as printed: bar and handle: x along the part, x = 0 in the middle; y across, y = 0 the flat edge (down in the rack);
z up from the bed. The dot end is at +x.
Rack: x across the ladder, y along the ladder, y = 0 at the end with the wide (handle) slot; z up from the bed.
Ladder frame, hanging: X along the bars, Y across them, Z up; Z = 0 at the middle of the top handle. hang(i) places a part there.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Circle, Cone, Cylinder, Polygon, Pos, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402
import check_mesh as CM  # noqa: E402

OUT = os.path.join(HERE, "out")
RHO = 1.24e-3                   # g/mm3, PLA

# ---------------------------------------------------------------- bought object: the string
STRING_D = (0.7, 1.0, 1.5)      # thinnest, usual and thickest string the card allows
STRING_L = 1200.0               # piece for the ladder
SQUEEZE = 0.85                  # a string jams where the slit is this share of its thickness (assumed)
ROLL_MAX = 120.0                # g, heaviest roll or rolls of tape
TOL = 0.15                      # printer-to-printer variation of an opening

# ---------------------------------------------------------------- the ladder
N_BARS = 12
PITCH = 24.0                    # bar to bar, set by the racks
STRING_X = 6.0                  # each string runs this far from the middle of the bar

# ---------------------------------------------------------------- keyhole: the same in bars and handles
HOLE_D = 3.0                    # free for the thickest string with a turn of tape round its tip (+1.5)
SLIT_TOP = 1.9                  # slit width where it leaves the hole: free for the thickest string (+0.4)
SLIT_END = 0.3                  # slit width at its lower end: narrower than the thinnest string (-0.4): it always jams on the way
SLIT_Y0, SLIT_Y1 = 3.2, 9.6     # lower and upper end of the slit
HOLE_Y = 10.7                   # centre of the hole
TOWER_X0, TOWER_X1 = 2.6, 9.4   # the block round each keyhole, from the middle of the bar
TOWER_Y = 14.0
LEAD = 0.4                      # chamfer on both rims of the holes

# ---------------------------------------------------------------- bar
BAR_L = 140.0
BAR_T = 2.4
BEAM_Y = 5.0
PAD_X, PAD_Y = 16.0, 14.0       # wide ends: their weight makes the wave slow
R_PAD, R_TOWER = 3.0, 1.2
DOT_D, DOT_DEPTH = 7.0, 0.6     # dot cut into the end the child watches

# ---------------------------------------------------------------- handle
HANDLE_T = 4.4
HANDLE_Y = 9.0
R_HANDLE = 3.5
BLOCK_X, BLOCK_Y = 13.0, 19.0   # solid middle: half width and height; carries the load past the two keyholes
MID_HOLE_D = 3.5                # middle hole: free for the roll's string (+2.0)
MID_HOLE_Y = 4.2

# ---------------------------------------------------------------- rack
RACK_BARS = N_BARS // 2
RACK_BASE = 1.6
SLOT_CLEAR = 0.5                # free fit: bar or handle thickness + this
FIN_T, FIN_H = 2.0, 6.0         # each slot stands between two fins
FIN_LEAD = 0.5                  # chamfer at the top of the fins
RAIL_X0, RAIL_X1 = 12.0, 17.0   # rails under the beam, outside the towers
TIE = 6.0
RACK_L = PITCH * (RACK_BARS + 1)

SMALL_PARTS_MM = 30.0


def slit_w(y):
    return SLIT_END + (SLIT_TOP - SLIT_END) * (y - SLIT_Y0) / (SLIT_Y1 - SLIT_Y0)


def jam_y(d, err=0.0):
    """height above the flat edge where a string of thickness d jams; err: the slit is that much wider"""
    return SLIT_Y0 + (SQUEEZE * d - err - SLIT_END) / (SLIT_TOP - SLIT_END) * (SLIT_Y1 - SLIT_Y0)


def _box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def _rounded(x0, x1, y0, y1, t, r):
    b = _box(x0, x1, y0, y1, 0, t)
    return fillet(b.edges().filter_by(Axis.Z), r)


def _top_rounded(x0, x1, y1, t, r):
    """a block standing on the flat edge, only its two upper corners rounded"""
    b = _box(x0, x1, 0, y1, 0, t)
    return fillet(b.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], r)


def _hole(d, x, y, t):
    c = Pos(x, y, t / 2) * Cylinder(d / 2, t + 1)
    low = Pos(x, y, 0) * Cone(d / 2 + LEAD, d / 2, LEAD, align=(Align.CENTER, Align.CENTER, Align.MIN))
    top = Pos(x, y, t - LEAD) * Cone(d / 2, d / 2 + LEAD, LEAD, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return c + low + top


def _keyholes(b, t):
    for s in (-1, 1):
        x = s * STRING_X
        b -= _hole(HOLE_D, x, HOLE_Y, t)
        w0, w1 = SLIT_END / 2, slit_w(HOLE_Y) / 2           # the slit runs on into the hole
        p = Polygon((x - w0, SLIT_Y0), (x + w0, SLIT_Y0), (x + w1, HOLE_Y), (x - w1, HOLE_Y), align=None)
        b -= Pos(0, 0, t / 2) * extrude(p, t, both=True)
    return b


def bar():
    t = BAR_T
    b = _box(-BAR_L / 2 + PAD_X / 2, BAR_L / 2 - PAD_X / 2, 0, BEAM_Y, 0, t)
    for s in (-1, 1):
        x0, x1 = sorted((s * (BAR_L / 2 - PAD_X), s * BAR_L / 2))
        b += _rounded(x0, x1, 0, PAD_Y, t, R_PAD)
        x0, x1 = sorted((s * TOWER_X0, s * TOWER_X1))
        b += _top_rounded(x0, x1, TOWER_Y, t, R_TOWER)
    b = _keyholes(b, t)
    b -= Pos(BAR_L / 2 - PAD_X / 2, PAD_Y / 2, t) * extrude(Circle(DOT_D / 2), DOT_DEPTH, both=True)
    return b


def handle():
    t = HANDLE_T
    b = _rounded(-BAR_L / 2, BAR_L / 2, 0, HANDLE_Y, t, R_HANDLE)
    b += _top_rounded(-BLOCK_X, BLOCK_X, BLOCK_Y, t, R_HANDLE)
    b = _keyholes(b, t)
    return b - _hole(MID_HOLE_D, 0, MID_HOLE_Y, t)


def slot_y(i):
    """middle of slot i of a rack: 0 = the handle's slot, 1 to 6 = bars"""
    return PITCH / 2 + PITCH * i


def rack():
    b = None
    for s in (-1, 1):
        x0, x1 = sorted((s * RAIL_X0, s * RAIL_X1))
        r = _box(x0, x1, 0, RACK_L, 0, RACK_BASE)
        b = r if b is None else b + r
    for y in (0, (RACK_L - TIE) / 2, RACK_L - TIE):
        b += _box(-RAIL_X1, RAIL_X1, y, y + TIE, 0, RACK_BASE)
    for i in range(RACK_BARS + 1):
        g = (HANDLE_T if i == 0 else BAR_T) + SLOT_CLEAR
        for s in (-1, 1):
            x0, x1 = sorted((s * RAIL_X0, s * RAIL_X1))
            for q in (-1, 1):
                y0, y1 = sorted((slot_y(i) + q * g / 2, slot_y(i) + q * (g / 2 + FIN_T)))
                f = _box(x0, x1, y0, y1, 0, RACK_BASE + FIN_H)
                f = chamfer(f.edges().group_by(Axis.Z)[-1].filter_by(Axis.X), FIN_LEAD)
                b += f
    return b


PARTS = {"bar": bar, "handle": handle, "rack": rack}
QTY = {"bar": N_BARS, "handle": 2, "rack": 2}


# ================================================================ in use
def in_rack(i, part, t):
    """bar or handle i of the row (0 = one handle, 1..12 = bars, 13 = the other handle) standing in the two racks, end to end.
    Row frame: x across, y along the row, z up from the table"""
    y = PITCH / 2 + PITCH * i
    return Pos(0, y, RACK_BASE) * Rot(90, 0, 0) * Pos(0, 0, -t / 2) * part


def racks(r):
    """the two racks end to end; the second one is turned half round"""
    return [r, Pos(0, 2 * RACK_L, 0) * Rot(0, 0, 180) * r]


def hang(i, part, t, deg=0.0, d=STRING_D[1]):
    """part i (0 = top handle) hanging on the string, turned by deg about the ladder's middle line. +y of the part looks to +Y.
    The child stands at -Y: the dot end is at the right hand, and a negative deg brings it towards the child (first swing of the card)"""
    return Pos(0, 0, -PITCH * i) * Rot(0, 0, deg) * Pos(0, -jam_y(d), -t / 2) * part


# ================================================================ checks
def model():
    s = importlib.util.spec_from_file_location("ac1_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def inside(p, x, y, z):
    return any(q.is_inside((x, y, z)) for q in p.solids())


def gap(p, y, t, x=STRING_X, n=2000):
    """width of the opening round x at height y, measured on the solid at half thickness"""
    st = 3.0 / n
    a = b = 0
    while not inside(p, x + a * st, y, t / 2):
        a += 1
    while not inside(p, x - b * st, y, t / 2):
        b += 1
    return (a + b) * st


def common(a, b):
    x = a & b
    return sum(q.volume for q in x.solids()) if x is not None and hasattr(x, "solids") else 0.0


def spin(p, y0):
    """moment of inertia (kg m2) of a solid part about the vertical line x = 0, y = y0 (perpendicular to its face), and its mass (g)"""
    import trimesh
    import tempfile
    from build123d import export_stl
    with tempfile.TemporaryDirectory() as td:
        f = os.path.join(td, "p.stl")
        export_stl(p, f, tolerance=0.01, angular_tolerance=0.2)
        m = trimesh.load(f, force="mesh")
    m.density = RHO
    c = m.center_mass
    return (m.moment_inertia[2][2] + m.mass * (c[0] ** 2 + (c[1] - y0) ** 2)) * 1e-9, float(m.mass), [float(v) for v in c]


def assembly_checks(P):
    out = {}
    M = model()
    # 1 the keyhole on the solids, and where every allowed string jams
    for n, t in (("bar", BAR_T), ("handle", HANDLE_T)):
        g = {"hole": gap(P[n], HOLE_Y, t), "slit at its top": gap(P[n], SLIT_Y1 - 0.8, t), "slit near its end": gap(P[n], SLIT_Y0 + 0.5, t)}
        assert abs(g["hole"] - HOLE_D) < 0.05 and abs(g["slit at its top"] - slit_w(SLIT_Y1 - 0.8)) < 0.35 and abs(g["slit near its end"] - slit_w(SLIT_Y0 + 0.5)) < 0.05, (n, g)
        out[f"1 {n}: keyhole measured on the solid, mm"] = {k: round(v, 2) for k, v in g.items()}
        for s in (-1, 1):
            assert not inside(P[n], s * STRING_X, HOLE_Y, 0.05) and not inside(P[n], s * STRING_X, HOLE_Y, t - 0.05)
            assert inside(P[n], s * STRING_X, SLIT_Y0 - 0.5, t / 2) and inside(P[n], s * STRING_X, HOLE_Y + HOLE_D / 2 + 1.0, t / 2), "closed below and above"
    tab = {}
    for d in STRING_D:
        tab[f"{d:g} mm string"] = [round(jam_y(d, e), 1) for e in (-TOL, 0, TOL)]
        for e in (-TOL, 0, TOL):
            assert SLIT_Y0 + 0.2 < jam_y(d, e) < SLIT_Y1, (d, e)
    out["1 string jams this high above the flat edge, mm, slit at -0.15 / nominal / +0.15"] = tab
    half = math.atan((SLIT_TOP - SLIT_END) / 2 / (SLIT_Y1 - SLIT_Y0))
    out["1 slit: degrees to each side; it holds itself when friction is above"] = [round(math.degrees(half), 1), round(math.tan(half), 2)]
    assert math.tan(half) < 0.15
    # 2 bars and handles in the racks: free, upright, evenly apart, nothing touches
    parts = [(0, "handle", HANDLE_T)] + [(i, "bar", BAR_T) for i in range(1, N_BARS + 1)] + [(N_BARS + 1, "handle", HANDLE_T)]
    row = [in_rack(i, P[n], t) for i, n, t in parts]
    R = racks(P["rack"])
    v = max(common(a, r) for a in row for r in R)
    assert v < 1e-3 and common(*R) < 1e-3, v
    out["2 bars and handles against the racks, overlap mm3"] = round(v, 4)
    for t in (BAR_T, HANDLE_T):
        assert SLOT_CLEAR - TOL >= 0.35 - 1e-9 or SLOT_CLEAR >= 0.35
    out["2 slot minus part, mm, at -0.15 / nominal / +0.15"] = [round(SLOT_CLEAR + e, 2) for e in (-TOL, 0, TOL)]
    out["2 a bar can lean in its slot by, degrees"] = round(math.degrees(math.atan(SLOT_CLEAR / min(FIN_H, BEAM_Y))), 1)
    ys = [a.bounding_box().center().Y for a in row]
    assert all(abs(b - a - PITCH) < 1e-6 for a, b in zip(ys, ys[1:]))
    out["2 length of the row in the racks, mm"] = round(2 * RACK_L, 1)
    out["2 room for fingers between two bars, mm"] = round(PITCH - BAR_T, 1)
    path = 2 * PITCH * (N_BARS + 1) + 2 * STRING_X
    out["2 string: path through all holes, and what is left at each end of the piece, mm"] = [round(path), round((STRING_L - path) / 2)]
    assert (STRING_L - path) / 2 > 150, "enough to pull and to tie"
    # 3 hanging: turned bars never touch, at the worst twist
    for a in (0, 15, 30, 60):
        assert common(hang(1, P["bar"], BAR_T, 0), hang(2, P["bar"], BAR_T, a)) < 1e-6
    out["3 free height between two hanging bars, mm"] = round(PITCH - BAR_T, 1)
    out["3 length of the hanging ladder, handle to handle, mm"] = round(PITCH * (N_BARS + 1), 1)
    # 4 weight and swing of the parts: the model uses these numbers
    y0 = jam_y(STRING_D[1])
    sp = {n: spin(P[n], y0) for n in ("bar", "handle")}
    out["4 solid mass g, inertia about the ladder's line (1e-6 kg m2), centre of mass (x, y)"] = {n: [round(v[1], 2), round(v[0] * 1e6, 2), [round(c, 2) for c in v[2][:2]]] for n, v in sp.items()}
    for n, (km, ki) in {"bar": ("m_bar", "I_bar"), "handle": ("m_handle", "I_handle")}.items():
        assert abs(M.INPUTS[km]["value"] / sp[n][1] - 1) < 0.02 and abs(M.INPUTS[ki]["value"] / (sp[n][0] * 1e6) - 1) < 0.02, (n, sp[n])
    for k, v in {"n": N_BARS, "pitch": PITCH, "half": STRING_X, "bar_t": BAR_T}.items():
        assert abs(M.INPUTS[k]["value"] - v) < 1e-9, k
    # tilt: the string's tension keeps the bar flat although its centre of mass is not on the string's line
    Tmin = (M.ASSUMPTIONS["weight_g"]["range"][0] + sp["handle"][1]) * 9.81e-3
    worst = max(abs(jam_y(d, e) - sp["bar"][2][1]) for d in STRING_D for e in (-TOL, 0, TOL))
    tilt = math.degrees(sp["bar"][1] * 9.81e-3 * worst / (Tmin * BAR_T))
    out["4 a bar droops to one side by at most, degrees"] = round(tilt, 1)
    assert tilt < 12
    # 5 strength: a child pulls at the bottom handle while the top one is held at its ends
    F = 30.0
    h = HANDLE_T
    sec = {"middle hole": (0, BLOCK_Y - MID_HOLE_D), "keyholes": (STRING_X, BLOCK_Y - (HOLE_Y + HOLE_D / 2 - SLIT_Y0)), "beside the block": (BLOCK_X, HANDLE_Y)}
    mpa = {k: round(F / 2 * (BAR_L / 2 - x) / (w * h * h / 6), 1) for k, (x, w) in sec.items()}
    out["5 handle, 30 N pull in the middle, held at its ends: MPa at three sections, solid section assumed (assumed limit 40)"] = mpa
    assert max(mpa.values()) < 40, mpa
    # the same with only what the slicer makes solid: 5 top and 3 bottom layers and 2 wall loops on each side; the sparse infill is left out
    top, bot, core, side = 5 * 0.2, 3 * 0.2, h - 8 * 0.2, 2 * (0.42 + 0.45)
    use = (ROLL_MAX + N_BARS * sp["bar"][1] + sp["handle"][1]) * 9.81e-3
    shell = {}
    for k, (x, w) in sec.items():
        bits = [(w * bot, bot / 2, bot), (min(w, side) * core, bot + core / 2, core), (w * top, h - top / 2, top)]
        A = sum(a for a, _, _ in bits)
        c = sum(a * y for a, y, _ in bits) / A
        inertia = sum(a * t * t / 12 + a * (y - c) ** 2 for a, y, t in bits)
        shell[k] = F / 2 * (BAR_L / 2 - x) * max(c, h - c) / inertia
    out["5 the same, shell only (2 wall loops, 5 top and 3 bottom layers, no infill counted)"] = {k: round(v, 1) for k, v in shell.items()}
    out["5 shell only, at the pull in use: MPa at most"] = round(max(shell.values()) * use / F, 1)
    out["5 shell only, pull in the middle that reaches 40 MPa, N"] = round(40 / max(shell.values()) * F, 1)
    assert max(shell.values()) * use / F < 40 / 5
    out["5 the strings carry this much in use, N (120 g roll and the ladder)"] = round((ROLL_MAX + N_BARS * sp["bar"][1] + sp["handle"][1]) * 9.81e-3, 1)
    out["5 no snap fit; the string comes out when it is pushed back up into the hole"] = True
    # 6 least walls
    w = {"beside the slit": round(TOWER_X1 - STRING_X - SLIT_TOP / 2, 2), "beside the hole": round(TOWER_X1 - STRING_X - HOLE_D / 2, 2), "over the hole": round(TOWER_Y - HOLE_Y - HOLE_D / 2, 2),
         "under the slit": SLIT_Y0, "handle round the middle hole": round(MID_HOLE_Y - MID_HOLE_D / 2, 2), "fin of the rack": FIN_T, "floor of the rack": RACK_BASE}
    out["6 walls mm"] = w
    assert min(w.values()) >= 1.6 - 1e-9
    for n, p in P.items():
        assert max(p.bounding_box().size) >= SMALL_PARTS_MM
    out["size of every part mm"] = {n: [round(v, 1) for v in tuple(p.bounding_box().size)] for n, p in P.items()}
    out["7 model"] = M.oracle()
    return out


def mass_checks():
    g = {}
    for nm in QTY:
        m = CM.load(os.path.join(OUT, f"{nm}.stl"))
        vol, skin = abs(m.volume), (2 * (0.42 + 0.45) + 8 * 0.2 / 2) / 3      # the stock settings, as tools/cad_check.py counts them
        solid = min(vol, m.area * skin)
        g[nm] = float((solid + (vol - solid) * 0.15) / 1000 * 1.24)
        assert g[nm] >= 0.25 * vol / 1000 * 1.24, nm
    tot = sum(g[n] * q for n, q in QTY.items())
    assert tot <= 0.9 * 72, tot
    return {"8 grams each (volume model, 15 % infill)": {n: round(v, 2) for n, v in g.items()}, "8 grams in all (volume model)": round(tot, 1)}


# ================================================================ outputs
PRINT = {"bar": ("bar", str(N_BARS), "flat, dot up"), "handle": ("handle", "2", "flat"), "rack": ("rack", "2", "flat, slots up")}
NAMES = {"bar": "bar", "handle": "handle", "rack": "rack"}
ROLES = {"bar": "moving", "handle": "frame", "rack": "jig"}


def features():
    F = []
    add = lambda part, feature, xyz, face: F.append({"part": part, "feature": feature, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for n, t in (("bar", BAR_T), ("handle", HANDLE_T)):
        for s, nm in ((-1, "left"), (1, "right")):
            add(n, f"{nm} hole", (s * STRING_X, HOLE_Y, t), "top as printed")
            add(n, f"{nm} slit, where a 1 mm string jams", (s * STRING_X, jam_y(1.0), t), "through the part")
        add(n, "flat edge (down in the rack)", (0, 0, t / 2), "y = 0")
    add("bar", "dot", (BAR_L / 2 - PAD_X / 2, PAD_Y / 2, BAR_T - DOT_DEPTH), "top as printed")
    add("bar", "dot end", (BAR_L / 2, PAD_Y / 2, BAR_T / 2), "right end")
    add("bar", "end without the dot", (-BAR_L / 2, PAD_Y / 2, BAR_T / 2), "left end")
    add("handle", "middle hole (string of the roll)", (0, MID_HOLE_Y, HANDLE_T), "top as printed")
    for s, nm in ((-1, "left"), (1, "right")):
        add("handle", f"{nm} end: hold here", (s * (BAR_L / 2 - 12), HANDLE_Y / 2, HANDLE_T / 2), "both faces and edges")
    add("rack", "wide slot (handle)", (0, slot_y(0), RACK_BASE), "between the fins")
    for i in range(1, RACK_BARS + 1):
        add("rack", f"narrow slot {i} (bar)", (0, slot_y(i), RACK_BASE), "between the fins")
    add("rack", "narrow-slot end: the two racks meet here", (0, RACK_L, RACK_BASE / 2), "y = %g" % RACK_L)
    for i in range(N_BARS + 2):
        nm = "top handle" if i == 0 else "bottom handle" if i == N_BARS + 1 else f"bar {i}"
        add("ladder (hanging, hang())", nm, (0, 0, -PITCH * i), "middle line; ends at X = -70 and +70")
    return F


def main():
    P = {n: f() for n, f in PARTS.items()}
    for n, p in P.items():
        assert len(p.solids()) == 1, (n, len(p.solids()))
        export_part(p, OUT, n)
    chk = assembly_checks(P)
    chk |= mass_checks()
    dump = lambda o, f: json.dump(o, open(os.path.join(HERE, f), "w"), indent=1, ensure_ascii=False)
    dump(chk, "assembly_checks.json")
    dump({k: list(v) for k, v in PRINT.items()}, "notes_rows.json")
    marks = {"bar": ["dot, 7 mm across, 0.6 mm deep, on the end the child watches"], "handle": [], "rack": []}
    walls = {"bar": TOWER_Y - HOLE_Y - HOLE_D / 2, "handle": MID_HOLE_Y - MID_HOLE_D / 2, "rack": RACK_BASE}
    dump([{"id": n, "name": NAMES[n], "qty": QTY[n], "bbox_mm": [round(v, 2) for v in tuple(P[n].bounding_box().size)], "min_wall_mm": round(walls[n], 2), "role": ROLES[n],
           "load_path": n == "handle", "small": False, "marks": marks[n], "print_face": PRINT[n][2]} for n in P], "parts.json")
    dump(features(), "features.json")
    dump(model().oracle(), "oracle.json")
    print(json.dumps(chk, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
