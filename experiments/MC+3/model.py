"""MC+3 expected-result model: does one turn of the screw move the wheel by one tooth, and can the wheel turn the screw?
Read by tools/expect.py; imported by cad/mc_plus_3.py, which owns no size of the thread or the teeth that is not here.
"""
import math

P = 9.0                   # thread pitch along the screw (one start: one turn = one pitch)
Z = 12                    # teeth on the wheel
RW = 13.0                 # pitch radius of the screw
A_UP, A_DOWN = 20.0, 47.0    # flank angles: the flank that looks up in the print is steep, the one that looks down prints without supports
LASH = 0.70               # play between thread and teeth, along the screw's axis (thread and tooth each give half)
EASY = 0.35               # the "E" wheel: its teeth are this much thinner
ADD_W, ADD_G, ROOT_C = 2.05, 1.9, 0.5       # tooth height above the pitch line on the screw / the wheel; air at the roots
FREE = 0.45               # running fits, on the diameter: screw in its slots, wheel on its tube
R_FINGER, R_ARROW = 17.5, 14.2      # screw axis to the fingertip hollow; wheel axis to the tip of the knob
RP = P * Z / (2 * math.pi)
CD = round(RP + RW, 2)
RW_TIP, RW_ROOT = RW + ADD_W, RW - ADD_G - ROOT_C
RG_TIP, RG_ROOT = RP + ADD_G, RP - ADD_W - ROOT_C
LEAD = math.atan(P / (2 * math.pi * RW))
TU, TD = math.tan(math.radians(A_UP)), math.tan(math.radians(A_DOWN))
HALF = P / 4 - LASH / 4


def flank_up(r, grow=0.0):
    """place of the up flank along the axis, from the middle of the thread, at radius r"""
    return HALF + grow - (r - RW) * TU


def flank_down(r, grow=0.0):
    return -HALF - grow + (r - RW) * TD


def _rack(grow, tip):
    """the thread cut along the screw's axis, as a cutter: (x, y), x from the wheel's middle"""
    from shapely.geometry import Polygon
    ri = RW - 6.0
    return Polygon([(CD - ri, flank_down(ri, grow)), (CD - tip, flank_down(tip, grow)), (CD - tip, flank_up(tip, grow)), (CD - ri, flank_up(ri, grow))])


def wheel_outline(thin=0.0, step=0.4):
    """middle section of the wheel, [(x, y)], made by rolling the thread along it; a gap is centred on +x"""
    from shapely.affinity import rotate, translate
    from shapely.geometry import Point
    from shapely.ops import unary_union
    cut = _rack(LASH / 2 + thin / 2, RW_TIP + ROOT_C)
    n = int(40 / step)
    one = unary_union([rotate(translate(cut, 0, RP * math.radians(i * step)), -i * step, origin=(0, 0)) for i in range(-n, n + 1)])
    g = Point(0, 0).buffer(RG_TIP, quad_segs=90)
    g = g.difference(unary_union([rotate(one, k * 360 / Z, origin=(0, 0)) for k in range(Z)]))
    g = g.simplify(0.012)
    assert g.geom_type == "Polygon"
    return list(g.exterior.coords)[:-1]


# ---------------------------------------------------------------- the model
import random  # noqa: E402

META = {
    "exp": "MC+3", "title": "The Screw That Turns a Wheel",
    "response": "how far the arrow on the wheel moves",
    "unit": "deg",
    "booklet_says": "Turn the screw once: the wheel moves on by one tooth (30 degrees). Twist the wheel: it only wiggles, and the screw does not turn.",
}
INPUTS = {
    "starts": {"value": 1, "unit": "", "note": "threads on the screw"},
    "teeth": {"value": Z, "unit": "", "note": "teeth on the wheel"},
    "r_thrust": {"value": 8.5, "unit": "mm", "note": "mean radius of the shoulder that takes the push along the screw (CAD)"},
    "r_journal": {"value": 7.0, "unit": "mm", "note": "radius of the screw's thicker bearing (CAD)"},
    "end_play": {"value": 0.6, "unit": "mm", "note": "play of the screw along its axis (CAD)"},
    "r_arrow": {"value": R_ARROW, "unit": "mm", "note": "wheel axis to the tip of the knob (CAD)"},
    "r_finger": {"value": R_FINGER, "unit": "mm", "note": "screw axis to the fingertip hollow (CAD)"},
}
_A = lambda v, lo, hi, u, s: {"value": v, "range": (lo, hi), "unit": u, "source": s}
ASSUMPTIONS = {
    "mu": _A(0.28, 0.12, 0.50, "-", "rubbing of printed PLA on PLA, dry, smooth to rough: assumed, not measured"),
    "grow": _A(0.02, -0.08, 0.10, "mm", "how much too fat a printer makes each flank: assumed (+-0.15 mm on a thickness, a little more on the fat side)"),
    "d_cd": _A(0.0, -0.15, 0.15, "mm", "error of the distance between the two axes: assumed"),
    "d_free": _A(0.0, -0.15, 0.15, "mm", "error of the two running fits, on the diameter: assumed"),
    "twist": _A(300.0, 100.0, 800.0, "N mm", "how hard a child twists the knob between finger and thumb: assumed, not measured"),
    "drag": _A(3.0, 0.5, 15.0, "N mm", "rubbing of the turning wheel on its post, with nobody holding it: assumed"),
}
NOISE = {"arrow": {"sd": 4.0, "unit": "deg", "what": "a child judges by eye how far the arrow has moved: assumed, not measured"}}


def lash(p, away=None):
    """play between thread and teeth along the screw's axis (mm), when the screw and the wheel are pushed `away` from each other (mm);
    default: half of what the running fits allow"""
    free = max(0.0, FREE + p["d_free"])            # two fits of 0.45 on the diameter: 0.225 each way for screw and wheel
    a = free / 2 if away is None else away * free
    return LASH - 4 * p["grow"] + (p["d_cd"] + a) * (TU + TD)


def back_torque(p, alpha):
    """torque on the screw (N mm) that is left over when the wheel is twisted: > 0 = the screw starts to turn. Flank angle alpha."""
    F = p["twist"] / RP
    lam = math.atan(p["starts"] * P / (2 * math.pi * RW))
    an = math.atan(math.tan(math.radians(alpha)) * math.cos(lam))
    drive = F * RW * (math.cos(an) * math.sin(lam) - p["mu"] * math.cos(lam)) / (math.cos(an) * math.cos(lam) + p["mu"] * math.sin(lam))
    return drive - p["mu"] * F * p["r_thrust"] - p["mu"] * F * math.tan(an) * p["r_journal"]


def crit_mu(starts=1, alpha=A_UP, ends=False):
    """rubbing below which the wheel would turn the screw; ends=False: only the thread counted (the careful figure)"""
    lo, hi = 0.0, 1.5
    q = nominal(); q.update(starts=starts, twist=100.0)
    if not ends:
        q.update(r_thrust=0.0, r_journal=0.0)
    for _ in range(50):
        q["mu"] = (lo + hi) / 2
        lo, hi = (q["mu"], hi) if back_torque(q, alpha) > 0 else (lo, q["mu"])
    return (lo + hi) / 2


def turns_back(p, ends=True):
    q = dict(p)
    if not ends:
        q.update(r_thrust=0.0, r_journal=0.0)
    return max(back_torque(q, A_UP), back_torque(q, A_DOWN)) > 0


def wiggle(p):
    """how far the arrow moves when the wheel is twisted to and fro and the screw holds (deg)"""
    return math.degrees((max(0.0, lash(p)) + p["end_play"]) / RP)


def finger_force(p):
    """push of the fingertip at the hollow (N) that turns the screw"""
    lam = math.atan(p["starts"] * P / (2 * math.pi * RW))
    F = p["drag"] / RP
    phi = math.atan(p["mu"] / math.cos(math.radians(A_DOWN)))
    T = F * RW * math.tan(lam + phi) + p["mu"] * F * p["r_thrust"] + p["mu"] * (0.45 + F) * p["r_journal"]      # 0.45 N: the screw's weight, rounded up
    return T / p["r_finger"]


def nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


RESULTS = {
    "step": ("arrow after one turn of the screw", lambda p: 360.0 * p["starts"] / p["teeth"], "deg"),
    "turns": ("turns of the screw for one round of the wheel", lambda p: p["teeth"] / p["starts"], "turns"),
    "wiggle": ("arrow when the wheel is twisted to and fro", wiggle, "deg"),
    "finger": ("push of the fingertip that turns the screw", finger_force, "N"),
}


def draw(rng):
    p = nominal()
    for k, a in ASSUMPTIONS.items():
        lo, hi = a["range"]
        p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi))) if k in ("twist", "drag", "mu") else rng.uniform(lo, hi)
    return p


def homes(n=2000, seed=20261230):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        p = draw(rng)
        noise = [rng.gauss(0, NOISE["arrow"]["sd"]) for _ in range(2)]
        r = {"p": p, "jam": lash(p, 1.0) <= 0.05, "wiggle": wiggle(p), "finger": finger_force(p)}
        for s in (1, 2, 4):
            q = dict(p, starts=s)
            r[f"back{s}"] = turns_back(q)
            r[f"back{s}t"] = turns_back(q, ends=False)
        # what the child sees: one tooth moved after one turn; far less than half a tooth when the wheel is twisted
        r["works"] = (not r["jam"] and r["finger"] < 2.0 and not r["back1"] and abs(noise[0]) < 15.0 and r["wiggle"] + abs(noise[1]) < 15.0)
        rows.append(r)
    return rows


def share(rows, f):
    return round(100.0 * sum(1 for r in rows if f(r)) / len(rows), 1)


def summary(rows):
    q = lambda k, f: sorted(r[k] for r in rows)[int(f * (len(rows) - 1))]
    return {"homes": len(rows), "works": share(rows, lambda r: r["works"]), "jam": share(rows, lambda r: r["jam"]),
            **{f"wheel turns the screw, {s} start": share(rows, lambda r: r[f"back{s}"]) for s in (1, 2, 4)},
            **{f"the same, thread rubbing only, {s} start": share(rows, lambda r: r[f"back{s}t"]) for s in (1, 2, 4)},
            "wiggle_deg": [round(q("wiggle", f), 1) for f in (.05, .5, .95)], "finger_N": [round(q("finger", f), 2) for f in (.05, .5, .95)]}


def extra(ex, p0=None, seed=None):
    s = summary(homes())
    L = [f"## {s['homes']} simulated homes, every assumption varied at once", "",
         "| arrangement | the wheel can turn the screw | the same, with rubbing in the thread only |", "|---|---|---|"]
    for k, n in ((1, "**the card: one thread, 6.3 degrees**"), (2, "two threads, 12.4 degrees (dropped)"), (4, "four threads, 23.8 degrees")):
        L.append(f"| {n} | {s[f'wheel turns the screw, {k} start']} % | {s[f'the same, thread rubbing only, {k} start']} % |")
    L += ["", f"- The card works in {s['works']} % of homes: the screw turns with a push under 2 N, one tooth per turn is seen, the twisted wheel moves less than half a tooth and the screw stays still.",
          f"- Too tight to turn (then the E wheel, teeth {EASY} mm thinner): {s['jam']} %.",
          f"- Wiggle of the arrow, 5th / middle / 95th: {' / '.join(map(str, s['wiggle_deg']))} degrees; one tooth is 30 degrees.",
          f"- Push of the fingertip, 5th / middle / 95th: {' / '.join(map(str, s['finger_N']))} N.",
          f"- Rubbing (friction coefficient) below which the wheel would turn the screw: {crit_mu():.3f} with the thread alone, {crit_mu(ends=True):.3f} with the shoulders and bearings. Oil could bring it there: the card uses no oil.", ""]
    return L


if __name__ == "__main__":
    print(summary(homes()), crit_mu(), crit_mu(alpha=A_DOWN), crit_mu(ends=True))
