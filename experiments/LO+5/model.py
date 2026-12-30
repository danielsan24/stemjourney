"""LO+5 expected-result model: does the little window show the right 0 or 1 in all eight tries (four pushes with each middle piece)?
Read by tools/expect.py; imported by cad/lo_plus_5.py, which owns no size of the mechanism that is not here.

The tray lies flat. Two push sticks, A and B, push a middle piece; the middle piece pushes the window slide after a gap.
  U-piece: its two long arms run along the side walls, so it stays straight: one stick or two, its middle goes the full push.
  bar:     a peg in a slot keeps its middle on the centre line, but it can turn: one stick moves one end, the middle goes half as far.
The gap lies between "half a push" and "a full push". Nothing returns by itself: the tray is tipped to bring everything home.
"""
import math
import random

# ---- sizes of the mechanism (mm); the CAD reads them from here ----
PUSH = 28.0                 # travel of a push stick, stop to stop
GAP = 18.0                  # way the middle piece goes before it meets the window slide
SHOW = PUSH - GAP           # 10: travel of the window slide = distance between the figures 0 and 1
SHOW_MAX = SHOW + 1.0       # the slide's far stop
ARM_X = 27.0                # push stick beside the centre line
NOSE_R = 3.0                # round nose of a stick
TIP_R = 3.0                 # round tip of the window slide
BAR_T = 6.0                 # bar and back of the U-piece, along the push
BAR_HALF = 36.0             # half the bar's length
U_DEEP = 38.0               # guided length of the U-piece
U_FREE = 0.50               # play of the U-piece between the side walls
MASS = {"stick": 7.0, "bar": 4.0, "slide": 3.0}      # g, checked against the CAD (within 40 %)
G = 9810.0                  # mm/s2

META = {
    "exp": "LO+5", "title": "Push-Stick Logic Gates",
    "response": "how far the window slide has moved from 0 (10 mm = the figure 1 stands in the window)",
    "unit": "mm",
    "booklet_says": "With the U-piece one stick is enough for a 1. With the bar one stick leaves a 0; only both sticks give a 1.",
}
INPUTS = {
    "PUSH": {"value": PUSH, "unit": "mm", "note": "travel of a push stick (CAD)"},
    "GAP": {"value": GAP, "unit": "mm", "note": "gap before the window slide moves (CAD)"},
    "ARM_X": {"value": ARM_X, "unit": "mm", "note": "push stick beside the centre line (CAD)"},
}
ASSUMPTIONS = {
    "fit": {"value": 0.0, "range": (-0.6, 0.6), "unit": "mm", "source": "sum of the printing errors along the push (4 lengths of 0.15 mm)"},
    "mu": {"value": 0.30, "range": (0.15, 0.50), "unit": "-", "source": "PLA on PLA, sliding: assumed, not measured"},
    "short": {"value": 1.0, "range": (0.0, 3.0), "unit": "mm", "source": "a child stops short of the stop: assumed"},
    "speed": {"value": 80.0, "range": (20.0, 250.0), "unit": "mm/s", "source": "speed of the push when the stick meets its stop: assumed"},
    "share": {"value": 0.51, "range": (0.50, 0.565), "unit": "-", "source": "way of the bar's middle for one stick, as a share of the push: 0.5 if the far end rests on the other stick, 36/(36+27) - 0.006 if a bent bar rubs on its two ends only"},
    "tip": {"value": 50.0, "range": (35.0, 65.0), "unit": "deg", "source": "how steeply the child tips the tray to bring all home: assumed"},
    "rough": {"value": 1.15, "range": (1.0, 1.5), "unit": "-", "source": "sticking against sliding friction, strings, layer lines: assumed"},
}
NOISE = {"window": {"sd": 1.0, "unit": "mm", "what": "a child judges which figure stands in the window: assumed, not measured"}}


def tilt_extra(push):
    """a turned bar and two round noses reach a little further on the centre line than a straight one"""
    return (NOSE_R + BAR_T + TIP_R) * (1 / math.cos(math.atan(push / (2 * ARM_X))) - 1)


def coast(v, mu):
    """a piece that is let go at the speed v slides on until friction stops it"""
    return v * v / (2 * mu * G)


def slide(way, gap, stop):
    return min(max(way - gap, 0.0), stop)


def u_one(p, short=None):
    s = p["PUSH"] - (p["short"] if short is None else short)
    skew = U_FREE / U_DEEP * p["ARM_X"]                                   # the U-piece may stand askew by its play
    return slide(s - skew + p["fit"] + coast(p["speed"], p["mu"]), p["GAP"], p["PUSH"] - p["GAP"] + 1)


def bar_one(p, short=None):
    s = p["PUSH"] - (p["short"] if short is None else short)
    return slide(s * p["share"] + tilt_extra(s) + p["fit"] + coast(p["speed"] / 2, p["mu"]), p["GAP"], p["PUSH"] - p["GAP"] + 1)


def both(p, sa=None, sb=None):
    sa, sb = p["short"] if sa is None else sa, p["short"] if sb is None else sb
    return slide(p["PUSH"] - (sa + sb) / 2 + p["fit"] + coast(p["speed"], p["mu"]), p["GAP"], p["PUSH"] - p["GAP"] + 1)


def u_force(mu, drag=0.2):
    """push (N) at one stick that moves the U-piece: like a drawer pushed at one side. None = it locks"""
    q = 1 - 2 * mu * ARM_X / U_DEEP
    return drag / q if q > 0 else None


def margin(p):
    return p["GAP"] - (p["PUSH"] * p["share"] + tilt_extra(p["PUSH"]))


RESULTS = {
    "u_one": ("U-piece, one stick: the slide moves", u_one, "mm"),
    "u_both": ("U-piece, both sticks: the slide moves", both, "mm"),
    "bar_one": ("bar, one stick: the slide moves", bar_one, "mm"),
    "bar_both": ("bar, both sticks: the slide moves", both, "mm"),
    "margin": ("bar, one stick pushed right in: gap that is left", margin, "mm"),
    "push": ("push that moves the U-piece with one stick", lambda p: u_force(p["mu"]), "N"),
}


def reads(mm, show, rng):
    """the figure a child sees; None = between the two"""
    x = (mm + rng.gauss(0, NOISE["window"]["sd"])) / show
    return 0 if x < 0.42 else 1 if x > 0.58 else None


def homes(p0, seed, n=4000, push=PUSH, gap=GAP, together=True):
    """per home, eight tries: (nothing, A, B, both) with the U-piece, then with the bar"""
    rng, out = random.Random(seed), []
    for _ in range(n):
        h = dict(p0, PUSH=push, GAP=gap)
        for k in ("fit", "mu", "share", "rough"):
            h[k] = rng.uniform(*ASSUMPTIONS[k]["range"])
        o = {"lock": u_force(h["mu"] * 1.15) is None, "u": True, "bar": True, "home": True, "left": []}
        for piece in ("u", "bar"):
            for row in (0, 1, 1, 2):
                p = dict(h)
                for k in ("short", "speed", "tip"):
                    p[k] = rng.uniform(*ASSUMPTIONS[k]["range"])
                back = math.tan(math.radians(p["tip"])) > h["mu"] * h["rough"]
                if not back:                                              # the child sees it and tips again, steeper
                    p["tip"] = 65.0
                    back = math.tan(math.radians(65.0)) > h["mu"] * h["rough"]
                o["home"] &= back
                if row == 0:
                    mm = 0.0
                elif row == 1:
                    mm = u_one(p) if piece == "u" else bar_one(p)
                    if piece == "bar":
                        o["left"].append(mm)
                else:
                    sa, sb = p["short"], rng.uniform(*ASSUMPTIONS["short"]["range"])
                    if not together and piece == "bar":
                        # the second stick turns the bar about the first one, which only its own friction holds
                        f = lambda m: h["mu"] * rng.uniform(0.7, 1.3) * m
                        if f(MASS["bar"]) / 2 + f(MASS["slide"]) / 2 > f(MASS["stick"]):
                            sa += rng.uniform(2.0, 12.0)
                    mm = both(p, sa, sb)
                want = 0 if row == 0 else 1 if row == 2 or piece == "u" else 0
                o[piece] &= reads(mm, push - gap, rng) == want
        o["all"] = o["u"] and o["bar"] and o["home"] and not o["lock"]
        out.append(o)
    return out


ARRANGE = {
    "chosen: push 28 mm, gap 18 mm, both sticks pushed together": {},
    "the same, for \"both\" one stick after the other": {"together": False},
    "prepared spec's sizes: push 10 mm, gap 5 mm": {"push": 10.0, "gap": 5.0},
    "push 28 mm, gap 14 mm (just half)": {"gap": 14.0},
}


def shares(p0, seed, n=4000):
    pct = lambda o, k: round(100 * sum(1 for x in o if x[k]) / len(o), 1)
    return {a: {k: pct(homes(p0, seed, n, **kw), k) for k in ("u", "bar", "all")} for a, kw in ARRANGE.items()}


def extra(ex, p0, seed):
    s = shares(p0, seed)
    o = homes(p0, seed)
    left = sorted(max(x["left"]) for x in o)
    m = ASSUMPTIONS["mu"]["range"][1]
    need = math.degrees(math.atan(m * ASSUMPTIONS["rough"]["range"][1]))
    L = ["## Simulated homes (4000, every assumption drawn over its range at once, new hands at every try)", "",
         "Right = the window shows the right figure, with a child's reading error, in every try.", "",
         "| arrangement | U-piece, 4 tries right | bar, 4 tries right | all 8 right, nothing sticks |", "|---|---|---|---|"]
    L += [f"| {'**' if a.startswith('chosen: ') else ''}{a}{'**' if a.startswith('chosen: ') else ''} | {v['u']} % | {v['bar']} % | {v['all']} % |" for a, v in s.items()]
    L += ["", f"- Bar, one stick: worst of a home's two tries, the slide creeps {left[len(left) // 2]:.1f} mm in the middle home, under {left[int(.95 * (len(left) - 1))]:.1f} mm in 19 of 20 (10 mm is a full 1).",
          f"- Gap left with one stick right in, nominal: {margin(p0):.1f} mm.",
          f"- Tipping: the steepest tray needed in any simulated home is {need:.0f} degrees.",
          f"- Push at one stick with the U-piece: {u_force(0.3):.2f} N at friction 0.3, {u_force(0.5):.2f} N at 0.5; it would lock only above friction {U_DEEP / 2 / ARM_X:.2f}.",
          "- A knock-on limit: a stick flicked in at 0.5 m/s can throw the bar on by " + f"{coast(250, 0.3):.0f} mm at its middle. The card says: push slowly.",
          "", "All results are modelled, not bench-tested."]
    return L
