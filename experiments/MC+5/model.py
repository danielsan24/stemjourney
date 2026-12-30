"""MC+5 expected-result model: does the tower stand on its four strings, how straight, and what does the top do when one string is missing?
Read by tools/expect.py; imported by cad/mc_plus_5.py, which owns no size of the tower that is not here.

Physics. The top frame is a rigid body held by strings only. A string pulls when it is longer than its free length and does nothing when it is
slack; the bend of the printed arm and legs is counted in the strings' stiffness. The rest position is the lowest energy (strings + weight),
found from the standing position. Solid parts are not in this search: the CAD checks when they would touch.
Order of building, as on the card: three outside strings at the mark, then the middle string is pulled up until the top stops, and pressed in.
"""
import math
import random

import numpy as np
from scipy.optimize import minimize

G0 = 9.81e-3   # N per gram

# ---- sizes (mm); the CAD reads them from here ----
R_LEG = 58.0      # middle of the star to the seat of an outside string
T_PAD = 9.5       # height of a leg end
HOLLOW_W, HOLLOW_SIDE = 7.0, 2.8     # hollow for the knot in a leg end: its width, and the height of its upright side walls
ROOF = 1.05       # slope of the hollow's roof, up over across: a little steeper than 45 degrees, so it prints without a bridge
HOLLOW = round(HOLLOW_SIDE + ROOF * HOLLOW_W / 2, 3)     # height of the roof's ridge
KNOT = 3.5        # usual double knot of a 1.0 mm string, across (assumed)
SLIT_SEAT = 0.85  # width of the slit where a 1.0 mm string jams
KNOT_Z = round(HOLLOW - (math.sqrt(1 + ROOF ** 2) - 1) * KNOT / 2, 2)     # top of that knot when it is pulled up against the roof
MARK_Z = round(HOLLOW - ROOF * SLIT_SEAT / 2, 2)         # where the slit opens into the roof: the pen mark is set here
A_ARM = 83.0      # height of the arm's tip above the star's flat face
V_AXIS = 14.0     # length of the slit at the arm's tip, along the string
MARK = 100.0      # knot to pen mark on an outside string
H = round(MARK + KNOT_Z + MARK_Z, 2)    # flat face to flat face when the tower stands
GAP = round(2 * (A_ARM - V_AXIS) - H, 2)     # clear air between the two arm tips, along the middle string
ANG = {"arm": 90.0, "dot": 210.0, "plain": 330.0}

META = {
    "exp": "MC+5", "title": "The Floating Tower",
    "response": "lean of the top frame (0 = level)",
    "unit": "deg",
    "booklet_says": "With all four strings tight the top stands level. With one outside string missing (the one at the dot) the top tips right over.",
}
INPUTS = {
    "cg_y": {"value": 9.48, "unit": "mm", "note": "centre of mass of the frame, from the middle towards the arm leg (CAD, solid)"},
    "cg_z": {"value": 21.66, "unit": "mm", "note": "centre of mass above the star's flat face (CAD, solid)"},
    "missing": {"value": 0, "unit": "", "note": "0 = all four strings, 1 = outside string at the dot missing"},
}
_A = lambda v, lo, hi, u, s: {"value": v, "range": (lo, hi), "unit": u, "source": s}
ASSUMPTIONS = {
    "mass": _A(15.1, 12.0, 20.0, "g", "one frame: slicer estimate 15.1 g, more or less infill"),
    "e1": _A(0.0, -3.0, 3.0, "mm", "outside string at the dot: mark, knot and pressing in, by a child: assumed"),
    "e2": _A(0.0, -3.0, 3.0, "mm", "the same, string at the plain leg"),
    "e3": _A(0.0, -3.0, 3.0, "mm", "the same, string at the arm leg"),
    "jam_mid": _A(0.0, -1.7, 1.7, "mm", "middle string sits off the middle: thin or thick string, printer variation (CAD)"),
    "EA": _A(300.0, 60.0, 1500.0, "N", "stretch of the string: a pull of 3 N makes it 0.2 to 5 % longer: assumed, not measured"),
    "pull": _A(3.0, 1.0, 8.0, "N", "how hard the child pulls the middle string: assumed"),
    "slip": _A(0.5, 0.0, 3.0, "mm", "how much the middle string gives back when it is pressed in and let go: assumed"),
    "tilt": _A(0.0, -1.5, 1.5, "deg", "table out of level: assumed"),
    "tilt2": _A(0.0, -1.5, 1.5, "deg", "table out of level, the other way: assumed"),
    "pen_g": _A(12.0, 7.0, 25.0, "g", "a marker with its cap on (9-12 step): assumed, not measured"),
    "way": _A(0.0, 0.0, 1.0, "-", "how the top is turned: below 0.5 dot over dot, else dot over the arm leg of the base; both keep the arms apart"),
}
NOISE = {"lean": {"sd": 3.0, "unit": "deg", "what": "a child judges by eye whether the top is level: assumed, not measured"}}


def _R(v):
    a = float(np.linalg.norm(v))
    if a < 1e-12:
        return np.eye(3)
    k = v / a
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K


def flip(p):
    """the top frame hangs upside down: half a turn about the leg that keeps its place (dot leg, or plain leg)"""
    a = math.radians(ANG["dot"] if p["way"] < 0.5 else ANG["plain"])
    return _R(math.pi * np.array([math.cos(a), math.sin(a), 0.0]))


def _strings(p, F):
    """[(name, point on the base, point on the top in part coordinates)], the name is the TOP frame's leg"""
    out = []
    for n, a in ANG.items():
        q = np.array([R_LEG * math.cos(math.radians(a)), R_LEG * math.sin(math.radians(a)), T_PAD])
        w = F @ q
        out.append((n, np.array([w[0], w[1], T_PAD]), q))
    m = np.array([0.0, -p["jam_mid"], A_ARM - V_AXIS])
    out.append(("middle", m, m))
    return out


def rest(p, missing=(), slack=0.0, hang=0.0, mid_len=None, start=None):
    """Rest position of the top. Returns dict: lean (deg), height of its middle, tensions, slack lengths, R and t (world = R x + t).
    missing: names left out; slack: middle string let out by this much; hang: grams hung from the top's leg at the dot."""
    F = flip(p)
    S = _strings(p, F)
    free = {n: MARK - (T_PAD - KNOT_Z) - (T_PAD - MARK_Z) + e for n, e in (("dot", p["e1"]), ("plain", p["e2"]), ("arm", p["e3"]))}
    up = np.array([math.sin(math.radians(p["tilt"])), math.sin(math.radians(p["tilt2"])), 1.0])
    up /= np.linalg.norm(up)
    cg = np.array([0.0, p["cg_y"], p["cg_z"]])
    W = p["mass"] * G0
    q_dot = np.array([R_LEG * math.cos(math.radians(ANG["dot"])), R_LEG * math.sin(math.radians(ANG["dot"])), T_PAD])

    def energy(x, gone, mid):
        R, t = _R(x[:3] / 50.0) @ F, x[3:] + np.array([0, 0, H])
        E, g_t, tau = 0.0, np.zeros(3), np.zeros(3)
        T, S_ = {}, {}

        def push(f, q):                       # force on the top at body point q
            nonlocal g_t, tau
            g_t = g_t - f
            tau = tau - np.cross(R @ q, f)
        for n, b, q in S:
            if n in gone:
                continue
            w = R @ q + t - b
            L = float(np.linalg.norm(w))
            if n == "middle" and mid is None:   # pulled by the child: a constant force
                E += p["pull"] * L
                push(-p["pull"] * w / L, q)
                T[n], S_[n] = p["pull"], L
                continue
            L0 = mid if n == "middle" else free[n]
            ex = L - L0
            T[n], S_[n] = (p["EA"] / L0 * ex if ex > 0 else 0.0), max(0.0, -ex)
            if ex > 0:
                E += p["EA"] / L0 * ex * ex / 2
                push(-T[n] * w / L, q)
        E += W * float(up @ (R @ cg + t))
        push(-W * up, cg)
        if hang:
            E += hang * G0 * float(up @ (R @ q_dot + t))
            push(-hang * G0 * up, q_dot)
        # torque -> gradient in the rotation vector, by the left Jacobian
        v = x[:3] / 50.0
        a = float(np.linalg.norm(v))
        K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        J = np.eye(3) if a < 1e-8 else np.eye(3) + (1 - math.cos(a)) / a ** 2 * K + (a - math.sin(a)) / a ** 3 * K @ K
        return E, np.concatenate([J.T @ tau / 50.0, g_t]), R, t, T, S_

    def solve(gone, mid, x0):
        x = x0
        for _ in range(4):
            r = minimize(lambda y: energy(y, gone, mid)[:2], x, jac=True, method="BFGS", options={"gtol": 1e-5, "maxiter": 600})
            if np.linalg.norm(r.x - x) < 1e-3:
                break
            x = r.x
        return r.x

    x0 = np.array([0.02, -0.015, 0.01, 0.01, 0.01, 0.0])
    if mid_len is None:
        # the card's order: all strings in, pull, press in, a little slips back
        x = solve((), None, x0)
        mid_len = energy(x, (), None)[5]["middle"] / (1 + p["pull"] / p["EA"]) + p["slip"]
        x0 = x
    x = solve(missing, mid_len + slack, (x0 if start is None else start) + np.array([0.02, -0.015, 0.01, 0, 0, 0]))
    E, g, R, t, T, S_ = energy(x, missing, mid_len + slack)
    lean = math.degrees(math.acos(max(-1.0, min(1.0, -float(R[2, 2])))))
    return {"lean": lean, "z": float(t[2]), "T": T, "slack": S_, "R": R, "t": t, "mid_len": mid_len, "x": x}


_last = {}


def _four(p):
    """rest(p) with all four strings, kept for the next result that asks for the same home"""
    k = tuple(sorted((n, v) for n, v in p.items() if n != "missing"))
    if _last.get("k") != k:
        _last.update(k=k, r=rest(p))
    return _last["r"]


def nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


def lean(p):
    return rest(p, ("dot",) if p["missing"] else ())["lean"]


RESULTS = {
    "lean4": ("lean, all four strings", lambda p: _four(p)["lean"], "deg"),
    "lean3": ("lean, string at the dot missing (strings only, solid parts not counted)", lambda p: rest(p, ("dot",), mid_len=_four(p)["mid_len"], start=_four(p)["x"])["lean"], "deg"),
    "height": ("table to the upper face of the top, all four strings", lambda p: _four(p)["z"], "mm"),
    "lean_pen": ("lean, string at the dot off the base, a marker hangs from it (9-12)", lambda p: rest(p, ("dot",), hang=p["pen_g"], mid_len=_four(p)["mid_len"], start=_four(p)["x"])["lean"], "deg"),
    "T_mid": ("pull in the middle string, all four strings", lambda p: _four(p)["T"]["middle"], "N"),
}
STRAIGHT, OVER = 5.0, 25.0      # degrees: looks level / has clearly tipped over


def draw(rng):
    p = nominal()
    for k, a in ASSUMPTIONS.items():
        lo, hi = a["range"]
        p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi))) if k in ("EA", "pull") else rng.uniform(lo, hi)
    return p


def homes(n=400, seed=20261230):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        p = draw(rng)
        a = rest(p)
        r = {"p": p, "four": a["lean"], "z": a["z"], "T": a["T"]}
        r["dot"] = rest(p, ("dot",), mid_len=a["mid_len"], start=a["x"])["lean"]
        r["plain"] = rest(p, ("plain",), mid_len=a["mid_len"], start=a["x"])["lean"]
        r["arm"] = rest(p, ("arm",), mid_len=a["mid_len"], start=a["x"])["lean"]
        r["only_mid"] = rest(p, ("arm", "dot", "plain"), mid_len=a["mid_len"], start=a["x"])["lean"]
        r["pen"] = rest(p, ("dot",), hang=p["pen_g"], mid_len=a["mid_len"], start=a["x"])["lean"]
        # other ways of building: all four strings cut and tied to length beforehand, nothing pulled tight at the end
        L = GAP + rng.uniform(-3, 3)
        r["tied"] = rest(p, mid_len=L)["lean"]
        r["loose10"] = rest(p, slack=10.0, mid_len=a["mid_len"], start=a["x"])["lean"]
        rows.append(r)
    return rows


WAYS = {"four": "**the card: outside strings at a pen mark, middle string pulled tight last**", "tied": "all four strings cut and tied to length first, nothing pulled tight",
        "loose10": "the card's way, but the middle string slips by 10 mm", "dot": "all tight, then the outside string at the dot off", "plain": "all tight, then the other outside string without an arm off",
        "arm": "all tight, then the outside string at the top's own arm off", "only_mid": "only the middle string", "pen": "string at the dot off the base, a marker hangs from it (9-12)"}


def share(rows, k, f):
    return round(100 * sum(1 for r in rows if f(r[k])) / len(rows), 1)


def table(rows):
    q = lambda k, f: sorted(r[k] for r in rows)[int(f * (len(rows) - 1))]
    return {k: {"straight": share(rows, k, lambda v: v < STRAIGHT), "stands": share(rows, k, lambda v: v < 10.0), "over": share(rows, k, lambda v: v > OVER),
                "lean": [round(q(k, f), 1) for f in (.05, .5, .95)]} for k in WAYS}


def extra(ex, p0=None, seed=None):
    rows = homes()
    L = [f"## {len(rows)} simulated homes, every assumption varied at once", "",
         f"Looks level: lean under {STRAIGHT:.0f} degrees. Stands: under 10 degrees. Tipped over: over {OVER:.0f} degrees; the search has no solid parts in it, so its large angles only mean 'right over'.", "",
         "| arrangement | looks level | stands | tips over | lean, 5th / middle / 95th, deg |", "|---|---|---|---|---|"]
    for k, t in table(rows).items():
        L.append(f"| {WAYS[k]} | {t['straight']} % | {t['stands']} % | {t['over']} % | {t['lean'][0]} / {t['lean'][1]} / {t['lean'][2]} |")
    z = sorted(r["z"] for r in rows)
    L += ["", f"Height of the top's upper face, 5th to 95th: {z[int(.05*len(z))]:.0f} to {z[int(.95*len(z))]:.0f} mm.", ""]
    return L


if __name__ == "__main__":
    rows_ = homes(60)
    for k_, v_ in table(rows_).items():
        print(k_, v_)
