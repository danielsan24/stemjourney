"""CH+4 expected-result model: do the pegs hold in every home, and can a child see that water is bent and carbon dioxide straight?
Read by tools/expect.py; imported by cad/ch_plus_4.py, which owns no size of a joint, an atom or an angle that is not here.

The angles are put into the printed atoms: the holes point where scientists have measured the bonds. The model therefore checks two
things: that a built molecule keeps its angle well enough to be seen under the corner of a sheet of paper, and that one size of
peg goes in by hand and holds on every printer. A peg is slit at both ends: each half is a small spring that closes in the hole.
"""
import math
import random

# ---- angles between the bonds (degrees); outside numbers ----
# source: NIST Computational Chemistry Comparison and Benchmark Database, SRD 101, experimental geometries,
# https://cccbdb.nist.gov/exp2x.asp?casno=7732185 (water), 124389 (carbon dioxide), 74828 (methane); facts, cited only
WATER_DEG, CO2_DEG, METHANE_DEG = 104.5, 180.0, math.degrees(math.acos(-1 / 3))

# bond lengths (angstrom = 0.1 millionth of a mm), same pages: only for "how many times bigger"
BOND_OH, BOND_CO, BOND_CH = 0.958, 1.162, 1.087

# ---- atoms (mm) ----
R_H, R_O, R_C = 16.0, 17.0, 18.0              # radius of hydrogen, oxygen, carbon
DEEP = 11.0                                   # depth of every hole and slot, from the round surface
SHOWS = 14.0                                  # length of a peg or link seen between two atoms
PEG_L = 2 * DEEP + SHOWS                      # 36
# ---- single joint: square peg in a square hole (a side-lying hole stands on its corner, so its roof prints without support;
# all four ways of turning the peg are alike) ----
HOLE = 7.0                                    # side of the square hole
PEG_W, PEG_T = 6.5, 6.6                       # peg body: width (across the slit) x thickness (as it lies on the bed)
PEG_CH = 0.6                                  # bevel along the four long edges
SLIT, SLIT_L = 2.4, 12.0                      # slit in each end
BULGE = 7.5                                   # width over the two bumps near each tip: wider than the hole
BUMP = 2.5                                    # bumps to the end of the peg
# ---- double joint: link with two bars in a flat slot ----
SLOT_W, SLOT_T = 12.4, 4.4                    # slot
LINK_W, LINK_T = 12.0, 4.0                    # link body
BAR_W = 3.2                                   # each of its two bars
WEB = 4.0                                     # the bridge between the bars, in the middle
LINK_BULGE = 13.0                             # width over the bumps near each tip

META = {
    "exp": "CH+4", "title": "Molecules You Can Hold",
    "response": "how far the second hydrogen sits outside the corner of a sheet of paper",
    "unit": "mm",
    "booklet_says": "Water is bent, a little wider than the corner of a sheet of paper. Carbon dioxide is straight.",
}
INPUTS = {
    "water": {"value": WATER_DEG, "unit": "deg", "note": "angle between the two holes of the water oxygen (CAD)"},
    "co2": {"value": CO2_DEG, "unit": "deg", "note": "angle between the two slots of the carbon dioxide carbon (CAD)"},
}
ASSUMPTIONS = {
    "fit": {"value": 0.0, "range": (-0.15, 0.15), "unit": "mm", "source": "printer variation of 0.15 mm: hole wider (+) or tighter (-) than drawn"},
    "peg": {"value": 0.0, "range": (-0.10, 0.10), "unit": "mm", "source": "printed peg wider (+) or thinner (-) than drawn: assumed, not measured"},
    "e_mod": {"value": 2800.0, "range": (2000.0, 3500.0), "unit": "MPa", "source": "stiffness of printed PLA along its lines: assumed, not measured"},
    "mu": {"value": 0.30, "range": (0.15, 0.50), "unit": "-", "source": "PLA on PLA: assumed, not measured"},
    "relax": {"value": 0.8, "range": (0.5, 1.0), "unit": "-", "source": "part of the spring force left after the peg has sat in its hole: assumed, not measured"},
    "tilt1": {"value": 0.0, "range": (-1.0, 1.0), "unit": "-", "source": "where the first peg sits in its free play (-1 to 1 = all of it): assumed"},
    "tilt2": {"value": 0.0, "range": (-1.0, 1.0), "unit": "-", "source": "the same for the second peg: assumed"},
    "lay": {"value": 0.0, "range": (-3.0, 3.0), "unit": "deg", "source": "paper's edge laid askew over the first outer atom: assumed"},
    "corner": {"value": 0.0, "range": (-4.0, 4.0), "unit": "mm", "source": "paper laid beside the middle of the middle atom's letter: assumed"},
}
NOISE = {"see": {"sd": 2.0, "unit": "mm", "what": "a child judges where a letter lies against the edge of the paper: assumed, not measured"}}

ARM_W = R_O + SHOWS + R_H                     # middle of oxygen to middle of hydrogen, 47
ARM_C = R_C + SHOWS + R_O                     # carbon to oxygen, 49
ARM_M = R_C + SHOWS + R_H                     # carbon to hydrogen, 48


def bigger():
    """how many million times bigger the models are than the molecules, bond by bond (1 mm = 10 million angstrom)"""
    return [10 * a / b for a, b in ((ARM_W, BOND_OH), (ARM_C, BOND_CO), (ARM_M, BOND_CH))]


# ---------------------------------------------------------------- joints
def squeeze(p, kind="peg"):
    """how far each half of the peg (or each bar of the link) is pushed in, mm"""
    bulge, room = (BULGE, HOLE) if kind == "peg" else (LINK_BULGE, SLOT_W)
    return max(0.0, (bulge + p["peg"] - room - p["fit"]) / 2)


def spring(p, y, kind="peg"):
    """sideways force of one half, N, and its strain, % (cantilever, load at the bump)"""
    if kind == "peg":
        t, w, L = (PEG_W - SLIT) / 2, PEG_T - PEG_CH, SLIT_L - BUMP
    else:
        t, w, L = BAR_W, LINK_T - 0.4, (PEG_L - WEB) / 2 - BUMP
    return 3 * p["e_mod"] * w * t ** 3 / 12 * y / L ** 3, 150 * t * y / L ** 2


def push(p, kind="peg"):
    """push that seats one end, N: two halves ride up a 20 degree lead-in"""
    f, a = spring(p, squeeze(p, kind), kind)[0], math.radians(20)
    return 2 * f * (p["mu"] + math.tan(a)) / (1 - p["mu"] * math.tan(a))


def hold(p, kind="peg"):
    """pull that draws one end out again, N"""
    return 2 * p["mu"] * p["relax"] * spring(p, squeeze(p, kind), kind)[0]


def slack(p):
    """largest tilt of one peg end in its hole, degrees: the worse of the two ways the peg can lie. Across the spring the bumps
    keep the tip in the middle and the body touches at the mouth; the other way the plain thickness has its play."""
    room = HOLE + p["fit"] - p["peg"]
    return math.degrees(math.atan(max(0.0, (room - PEG_W) / 2 / (DEEP - BUMP), (room - PEG_T) / DEEP)))


def slack_link(p):
    return math.degrees(math.atan(max(0.0, SLOT_T + p["fit"] - LINK_T - p["peg"]) / DEEP))


# ---------------------------------------------------------------- what the eye sees
def offset(p, angle, arm, against):
    """The paper lies on top of the molecule: its corner (against = 90) or its straight edge (180) on the letter of the middle atom,
    the edge over the letter of the first outer atom. Distance of the second outer atom's letter from the paper's edge, mm;
    + = opened wider. The paper touches the balls beside the letters, so where the eye is hardly matters."""
    s = slack(p) if against == 90 else slack_link(p)
    a = angle - against + s * (p["tilt1"] + p["tilt2"]) + p["lay"]
    return arm * math.sin(math.radians(a)) + p["corner"]


RESULTS = {
    "water_off": ("water: second hydrogen outside the paper's corner", lambda p: offset(p, p["water"], ARM_W, 90), "mm"),
    "co2_off": ("carbon dioxide: second oxygen beside the straight edge", lambda p: offset(p, p["co2"], ARM_C, 180), "mm"),
    "push_peg": ("push that seats a peg", lambda p: push(p), "N"),
    "hold_peg": ("pull that draws a peg out", lambda p: hold(p), "N"),
    "push_link": ("push that seats a link", lambda p: push(p, "link"), "N"),
    "hold_link": ("pull that draws a link out", lambda p: hold(p, "link"), "N"),
    "strain_peg": ("strain in a peg", lambda p: spring(p, squeeze(p))[1], "%"),
    "strain_link": ("strain in a link", lambda p: spring(p, squeeze(p, "link"), "link")[1], "%"),
}
NEED = 1.0        # N: a peg must hold at least this; the heaviest thing that hangs from one peg weighs about 0.3 N (cad: assembly_checks)
CAN = 40.0        # N: push that a child of 9 gives with one hand on a part standing on the table: assumed, not measured


def homes(p0, seed, n=2000):
    rng, out = random.Random(seed), []
    for _ in range(n):
        p = dict(p0)
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        see = lambda: rng.gauss(0, NOISE["see"]["sd"])
        o = {"push": push(p), "hold": hold(p), "push2": push(p, "link"), "hold2": hold(p, "link"),
             "strain": max(spring(p, squeeze(p))[1], spring(p, squeeze(p, "link"), "link")[1])}
        o["peg_ok"] = o["push"] <= CAN and o["hold"] >= NEED
        o["link_ok"] = o["push2"] <= CAN and o["hold2"] >= NEED
        o["w"], o["c"] = offset(p, WATER_DEG, ARM_W, 90) + see(), offset(p, CO2_DEG, ARM_C, 180) + see()
        o["bent"] = o["w"] < ARM_W / 2                            # nowhere near a straight row
        o["wider"] = 4.0 <= o["w"]                                # the whole letter H (8 mm) lies outside the paper
        o["straight"] = abs(o["c"]) <= 8.0                        # the edge still touches the letter or passes right beside it
        o["seen"] = o["peg_ok"] and o["link_ok"] and o["bent"] and o["straight"]
        o["all"] = o["seen"] and o["wider"]
        # a plain peg without a slit: M only, and the best of S, M, L (0.15 mm steps)
        def plain(d):
            play = p["fit"] - p["peg"] - d                        # hole minus peg; holds at -0.10 to 0.02, goes in by hand above -0.10
            return -0.10 <= play <= 0.02
        o["plain"], o["sml"] = plain(0.04), any(plain(0.04 + d) for d in (-0.15, 0.0, 0.15))
        out.append(o)
    return out


def extra(ex, p0, seed):
    out = homes(p0, seed)
    n = len(out)
    pct = lambda k: ex.fmt(100.0 * sum(1 for o in out if o[k]) / n, 1)
    q = lambda k, x: sorted(o[k] for o in out)[int(x * (n - 1))]
    r = lambda k, d=0: f"{q(k, .05):.{d}f} to {q(k, .95):.{d}f}"
    sd = NOISE["see"]["sd"]
    L = ["## What a child can tell apart", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    straight = ARM_W                                              # a straight row would put the second atom a whole arm away from the corner line
    w = offset(p0, WATER_DEG, ARM_W, 90)
    for name, e in (("water against a straight row", straight - w), ("water against the paper's corner", w), ("carbon dioxide against a straight edge (should look the same)", offset(p0, CO2_DEG, ARM_C, 180))):
        ra, v = ex.observable(e, sd)
        L.append(f"| {name} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 1)} mm | {ra:.1f} | {v} |")
    L += ["", f"## Simulated homes ({n}, every assumption drawn over its range at once)", "",
          f"Works = every peg and link goes in with at most {CAN:.0f} N and holds at least {NEED:.0f} N, water looks bent, carbon dioxide looks straight.", "",
          "| arrangement | share of homes in which it works |", "|---|---|",
          f"| **chosen: one size of slit peg and link** | {pct('seen')} % |",
          f"| plain peg without a slit, one size (joint only) | {pct('plain')} % |",
          f"| plain peg without a slit, the best of S, M and L, 0.15 mm apart (joint only) | {pct('sml')} % |", "",
          f"- Water also looks a little wider than the corner of the paper (its whole letter H outside the edge, 4 mm or more): {pct('wider')} % of homes; works and looks wider: {pct('all')} %.",
          f"- Peg: push {r('push')} N, pull {r('hold', 1)} N in 9 of 10 homes. Link: push {r('push2')} N, pull {r('hold2', 1)} N. Largest strain {q('strain', 1):.1f} %.",
          f"- Second hydrogen of water outside the corner: {r('w')} mm; second oxygen of carbon dioxide beside the edge: {r('c')} mm (9 of 10 homes).",
          "- A plain peg is taken to hold with 0.02 mm of play or less, and to go in by hand with 0.10 mm of overlap or less (press-fit class): assumed.",
          "", "All results are modelled, not bench-tested."]
    return L
