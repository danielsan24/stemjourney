"""MS-2 expected-result model (stage 1, s1r4-MS-2, 2026-12-01; geometry and ballast updated by s1r5-MS-2, 2026-12-03): the water clock as a 2 x 2 design.
Factor A = the hole (1.5 mm = hole 1, 2.5 mm = hole 2). Factor B = the stretch (top T: 150 -> 130 mm, low L: 80 -> 60 mm).
These holes and levels are the accepted ones and have not changed. Response = seconds for the water to fall one 20 mm stretch.

ONE ZERO: z = 0 is the middle of the hole, where the water comes out of the tank wall. Both holes are at z = 0. Every height here is
measured up from it. On the parts: the "0" line cut into the tank through both holes; the foot's underside is at z = -6, the inside
floor at about z = -4.4, the rim at z = 160. The pointer's top is POINTER_UP = 112 mm above the water, and the scale stands on the rim, so the
scale line for water level h is cut h + 112 - 160 = h - 48 mm above the rim (60 -> 12, 80 -> 32, 130 -> 82, 150 -> 102, Fill 157 -> 109 mm).

Set-up: a printed tank (inside width 38 mm, the same all the way from z = -4.4 to 151, then a 45 degree pouring lip up to the rim at 160) stands in an empty
sink. Each run starts at the Fill line (157) and gives T, then L: T and L share a run, so their errors may not be independent
(tested below). Both bands do three runs with each hole and use the middle value.
Physics: Q = Cd a sqrt(2 g z), integrated with the real width at every height, plus a leak that also grows with sqrt(z).
Nothing here is measured. Effect size modelled, not bench-tested.
"""
import itertools
import math
import random

META = {"exp": "MS-2", "title": "The Dripping Clock (2 x 2: hole x stretch)",
        "response": "seconds for the water level to fall one 20 mm stretch (T: 150 → 130 mm, L: 80 → 60 mm above the middle of the hole)",
        "unit": "s",
        "booklet_says": "grown-up only, as ranges: hole 1 T about 9–14 s and L about 12–20 s; hole 2 T about 4–5 s and L about 5–7 s. The child sees no number before the test."}

INPUTS = {
    "hole_mm": {"value": 1.5, "unit": "mm", "note": "factor A: hole 1 = 1.5 mm, hole 2 = 2.5 mm (accepted, unchanged)"},
    "start_mm": {"value": 80.0, "unit": "mm", "note": "factor B: level at the start of the stretch, L = 80 mm, T = 150 mm above the hole (accepted, unchanged)"},
    "drop_mm": {"value": 20.0, "unit": "mm", "note": "one stretch (accepted, unchanged)"},
    "g": {"value": 9810.0, "unit": "mm/s²", "note": ""},
}
ASSUMPTIONS = {
    "cd": {"value": 0.62, "range": (0.55, 0.70), "unit": "–", "source": "flow number of a small sharp hole, same range as the accepted model; assumed, not measured"},
    "cd_ratio": {"value": 1.0, "range": (0.95, 1.20), "unit": "–", "source": "flow number of hole 1 divided by that of hole 2: a hole that is long for its width can flow up to about 20 % better; assumed, not measured"},
    "hole1_err": {"value": 0.0, "range": (-0.15, 0.15), "unit": "mm", "source": "printed hole 1 against 1.5 mm: the project's ±0.15 mm tolerance; assumed, not measured"},
    "hole2_err": {"value": 0.0, "range": (-0.15, 0.15), "unit": "mm", "source": "printed hole 2 against 2.5 mm: ±0.15 mm; assumed, not measured"},
    "tank_d": {"value": 38.0, "range": (37.6, 38.4), "unit": "mm", "source": "inside width of the printed tank, ±0.4 mm (more than the ±0.15 mm tolerance); assumed, not measured"},
    "width_step": {"value": 0.0, "range": (-0.6, 0.6), "unit": "mm", "source": "how much wider the tank is at 150 mm than at 60 mm; printed straight; assumed, not measured"},
    "level_offset": {"value": 0.0, "range": (-3.0, 3.0), "unit": "mm", "source": "real water level minus the level the pointer shows: float mass ±15 % moves it about ±1.2 mm, plus lengths, tilt and parallax; assumed, not measured"},
    "leak": {"value": 0.0, "range": (0.0, 0.10), "unit": "× hole 1's flow", "source": "leak past the stopper in the closed hole and through the walls; the test fit stops a stream; assumed, not measured"},
}
NOISE = {"line": {"sd": 0.5, "unit": "mm at each line", "what": "seeing the pointer's top pass a line (2 lines per stretch); range 0.3–1.0 mm in the tables below; assumed, not measured"},
         "tap": {"sd": 0.2, "unit": "s for each tap", "what": "starting and stopping a phone timer (2 taps per stretch), hand timing as in GUIDANCE 5.6; range 0.15–0.3 s; assumed, not measured"}}
LINE_R, TAP_R = (0.3, 0.5, 1.0), (0.15, 0.2, 0.3)

Z_FLARE, Z_FILL, Z_RIM, Z_FOOT, POINTER_UP = 151.0, 157.0, 160.0, -6.0, 112.0
HOLES, STARTS = (1.5, 2.5), (80.0, 150.0)


def width(p, z):
    return p["tank_d"] + p["width_step"] * (z - 105.0) / 90.0 + max(0.0, 2 * (z - Z_FLARE))


def flow(p, z):
    small = p["hole_mm"] < 2
    d = p["hole_mm"] + (p["hole1_err"] if small else p["hole2_err"])
    v = math.sqrt(2 * p["g"] * max(z, 1e-6))
    own = p["cd"] * (p["cd_ratio"] if small else 1.0) * math.pi * d * d / 4 * v
    return own + p["leak"] * p["cd"] * math.pi * 1.5 ** 2 / 4 * v


def t_between(p, h1, h2, n=40):
    """Seconds for the SHOWN level to fall from h1 to h2 (Simpson's rule over the real width)."""
    a, b = h2 + p["level_offset"], h1 + p["level_offset"]
    f = lambda z: math.pi * width(p, z) ** 2 / 4 / flow(p, z)
    s = (b - a) / n
    return s / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * s) for i in range(1, n)))


def t_fall(p):
    return t_between(p, p["start_mm"], p["start_mm"] - p["drop_mm"])


def cell(p, hole, start):
    return dict(p, hole_mm=hole, start_mm=start)


def saved(p, start):
    return t_fall(cell(p, 1.5, start)) - t_fall(cell(p, 2.5, start))


RESULTS = {
    "h1_T": ("hole 1 (1.5 mm), T (150 → 130 mm)", lambda p: t_fall(cell(p, 1.5, 150.0)), "s"),
    "h1_L": ("hole 1 (1.5 mm), L (80 → 60 mm)", lambda p: t_fall(cell(p, 1.5, 80.0)), "s"),
    "h2_T": ("hole 2 (2.5 mm), T", lambda p: t_fall(cell(p, 2.5, 150.0)), "s"),
    "h2_L": ("hole 2 (2.5 mm), L", lambda p: t_fall(cell(p, 2.5, 80.0)), "s"),
    "saved_T": ("seconds hole 2 saves at T", lambda p: saved(p, 150.0), "s"),
    "saved_L": ("seconds hole 2 saves at L", lambda p: saved(p, 80.0), "s"),
    "interaction": ("interaction: half of (saved at L − saved at T)", lambda p: (saved(p, 80.0) - saved(p, 150.0)) / 2, "s"),
    "ratio_LT": ("hole 1: L time ÷ T time", lambda p: t_fall(cell(p, 1.5, 80.0)) / t_fall(cell(p, 1.5, 150.0)), "×"),
    "gap_h2": ("hole 2: seconds between the end of T and the start of L", lambda p: t_between(cell(p, 2.5, 80.0), 130.0, 80.0), "s"),
    "lead_h1": ("hole 1: seconds from the Fill line to the start of T", lambda p: t_between(cell(p, 1.5, 80.0), Z_FILL, 150.0), "s"),
    "lead_h2": ("hole 2: seconds from the Fill line to the start of T", lambda p: t_between(cell(p, 2.5, 80.0), Z_FILL, 150.0), "s"),
    "run_h1": ("hole 1: one whole run, Fill line to 60 mm", lambda p: t_between(cell(p, 1.5, 80.0), Z_FILL, 60.0), "s"),
    "run_h2": ("hole 2: one whole run, Fill line to 60 mm", lambda p: t_between(cell(p, 2.5, 80.0), Z_FILL, 60.0), "s"),
}


# ---------------------------------------------------------------- noise of one timed stretch
def sd_cell(p, line, tap):
    """sd (s) of one timed stretch: two taps, and two line crossings turned into seconds by the fall speed at that line."""
    out = 2 * tap ** 2
    for h in (p["start_mm"], p["start_mm"] - p["drop_mm"]):
        z = h + p["level_offset"]
        out += (line / (flow(p, z) / (math.pi * width(p, z) ** 2 / 4))) ** 2
    return math.sqrt(out)


def mid3_factor(seed=20261201, n=200000):
    """sd of the middle of three readings, divided by the sd of one reading (normal errors)."""
    r = random.Random(seed)
    v = [sorted(r.gauss(0, 1) for _ in range(3))[1] for _ in range(n)]
    return math.sqrt(sum(x * x for x in v) / n)


def effects(p, line, tap):
    """(value, sd with one run per box) of the three 2 x 2 contrasts."""
    t = {(a, b): t_fall(cell(p, a, b)) for a in HOLES for b in STARTS}
    se = 0.5 * math.sqrt(sum(sd_cell(cell(p, a, b), line, tap) ** 2 for a in HOLES for b in STARTS))
    sm, bg = HOLES
    lo, hi = STARTS
    return {"hole": ((t[bg, lo] + t[bg, hi] - t[sm, lo] - t[sm, hi]) / 2, se),
            "stretch": ((t[sm, hi] + t[bg, hi] - t[sm, lo] - t[bg, lo]) / 2, se),
            "interaction": (((t[sm, lo] - t[bg, lo]) - (t[sm, hi] - t[bg, hi])) / 2, se)}


def strict_report(ex, p0, seed):
    M = mid3_factor()
    f = lambda x: f"{x[0]:.1f} {x[1]}"
    obs = lambda v, s: f(ex.observable(v, s))
    line, tap = NOISE["line"]["sd"], NOISE["tap"]["sd"]
    L = ["## The same 2 × 2 with the stricter noise (this is the one to trust)", "",
         f"Each stretch has 2 taps ({tap} s each) and 2 line crossings ({line} mm each, turned into seconds by the fall speed there). Both bands do three runs with each hole and use "
         f"the middle value (its sd is {M:.3f} × one run's, simulated). \"One run\" is only shown to say why three are needed.", "",
         "| build | effect | size (s) | one run | middle of three (both bands) |", "|---|---|---|---|---|"]
    for k, (v, s) in effects(p0, line, tap).items():
        L.append(f"| nominal | {k} | {v:.2f} | {obs(v, s)} | {obs(v, s * M)} |")
    worst = None
    for k in ASSUMPTIONS:
        for e in ASSUMPTIONS[k]["range"]:
            p = dict(p0); p[k] = e
            v, s = effects(p, line, tap)["interaction"]
            r = ex.observable(v, s * M)
            L.append(f"| {k} = {e:g} | interaction | {v:.2f} | {obs(v, s)} | {f(r)} |")
            if worst is None or r[0] < worst[0]:
                worst = (r[0], r[1], f"{k} = {e:g}")
    L += ["", f"**Worst with one assumption at the end of its range (both bands, middle of three): ratio {worst[0]:.1f}, {worst[1]} (at {worst[2]}).**", "",
          "### Reading error and timing error (nominal build, interaction, middle of three)", "",
          "| reading error at each line | " + " | ".join(f"tap {t:g} s" for t in TAP_R) + " |", "|---|" + "---|" * len(TAP_R)]
    for e in (0.3, 0.5, 0.8, 1.0, 1.5):
        L.append(f"| {e:g} mm | " + " | ".join(obs(effects(p0, e, t)["interaction"][0], effects(p0, e, t)["interaction"][1] * M) for t in TAP_R) + " |")

    # everything at once
    rng = random.Random(seed)
    rs, n = [], 4000
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        v, s = effects(p, rng.uniform(LINE_R[0], LINE_R[-1]), rng.uniform(TAP_R[0], TAP_R[-1]))["interaction"]
        rs.append((ex.observable(v, s * M)))
    q = sorted(r[0] for r in rs)
    share = {k: 100 * sum(r[1] == k for r in rs) / n for k in ("clear", "marginal", "not visible")}
    L += ["", "### Everything at once (interaction, middle of three)", "",
          f"{n} made-up homes, every assumption, the reading error ({LINE_R[0]}–{LINE_R[-1]} mm) and the tap error ({TAP_R[0]}–{TAP_R[-1]} s) drawn evenly over their whole ranges: ratio {q[int(.05*n)]:.1f} (5 % of homes are below this), "
          f"{q[n // 2]:.1f} (middle), {q[int(.95*n)]:.1f} (95 %). Clear in {share['clear']:.0f} %, marginal in {share['marginal']:.0f} %, not visible in {share['not visible']:.1f} %.", ""]

    def corner(line_, tap_):
        best = None
        for combo in itertools.product(*[ASSUMPTIONS[k]["range"] for k in ASSUMPTIONS]):
            p = dict(p0, **dict(zip(ASSUMPTIONS, combo)))
            e = effects(p, line_, tap_)
            v, s = e["interaction"]
            if best is None or v / s < best[0]:
                best = (v / s, v, s, p, e)
        return best
    for tag, a, b in (("nominal reading and tap error", line, tap), ("largest reading and tap error", LINE_R[-1], TAP_R[-1])):
        _, v, s, p, e = corner(a, b)
        where = ", ".join(f"{k} {p[k]:g}" for k in ASSUMPTIONS)
        L.append(f"- **Worst corner, {tag} ({a:g} mm, {b:g} s):** interaction {v:.2f} s, ratio {obs(v, s * M)}; hole effect {obs(e['hole'][0], s * M)}; stretch effect {obs(e['stretch'][0], s * M)} (middle of three; {where}).")
    L += ["- Corners put all eight assumptions at their worst ends together, so they are unlikely, but nothing measured rules them out."]
    return L


def width_report(ex, p0):
    M, line, tap = mid3_factor(), NOISE["line"]["sd"], NOISE["tap"]["sd"]
    L = ["## If the width changes along the way", "",
         "The width changes evenly between 60 mm and 150 mm; the width halfway stays 38 mm. The printed tank is straight, so only ±0.6 mm is assumed for it (bold rows). The wider rows show why a "
         "jug or a bottle that gets narrower cannot be used instead.", "",
         "| wider at 150 mm than at 60 mm by | hole 1 T / L (s) | hole 2 T / L (s) | interaction (s) | middle of three |", "|---|---|---|---|---|"]
    for d in (-6.0, -3.0, -0.6, 0.0, 0.6, 3.0, 6.0, 8.0):
        p = dict(p0, width_step=d)
        t = [t_fall(cell(p, a, b)) for a in HOLES for b in (150.0, 80.0)]
        v, s = effects(p, line, tap)["interaction"]
        r = ex.observable(v, s * M)
        b = "**" if abs(d) <= 0.6 else ""
        L.append(f"| {b}{d:+g} mm{b} | {t[0]:.1f} / {t[1]:.1f} | {t[2]:.1f} / {t[3]:.1f} | {v:.2f} | {r[0]:.1f} {r[1]}{' (reversed)' if v < 0 else ''} |")
    return L


def shared_report(ex, p0, seed, n=6000):
    """T and L of one run share an error (for example a hole that is partly blocked for that run)."""
    line, tap = NOISE["line"]["sd"], NOISE["tap"]["sd"]
    keys = [(a, b) for a in HOLES for b in STARTS]
    t = {k: t_fall(cell(p0, *k)) for k in keys}
    sd = {k: sd_cell(cell(p0, *k), line, tap) for k in keys}
    L = ["## One run gives both T and L", "",
         "One run gives T and then L, so one bad run can spoil both times. The table adds an error shared by T and L of a run, as a share of the time (assumed), to the stricter noise, and takes the middle of three for each box.", "",
         "| shared error of a run | interaction, sd (s) | ratio | stretch effect, ratio |", "|---|---|---|---|"]
    for sh in (0.0, 0.03, 0.06):
        rng = random.Random(seed)
        I, B = [], []
        for _ in range(n):
            m = {}
            for a in HOLES:
                runs = {b: [] for b in STARTS}
                for _r in range(3):
                    c = rng.gauss(0, sh)
                    for b in STARTS:
                        runs[b].append(t[a, b] * (1 + c) + rng.gauss(0, sd[a, b]))
                for b in STARTS:
                    m[a, b] = sorted(runs[b])[1]
            I.append(((m[1.5, 80.0] - m[2.5, 80.0]) - (m[1.5, 150.0] - m[2.5, 150.0])) / 2)
            B.append((m[1.5, 80.0] + m[2.5, 80.0] - m[1.5, 150.0] - m[2.5, 150.0]) / 2)
        i, b = ex.stats(I), ex.stats(B)
        ri, rb = ex.observable(i["mean"], i["sd"]), ex.observable(b["mean"], b["sd"])
        L.append(f"| {sh * 100:g} % | {i['sd']:.2f} | {ri[0]:.1f} {ri[1]} | {rb[0]:.1f} {rb[1]} |")
    L += ["", "A bench test must show whether a shared error exists. Fresh fills for T and L would double the runs and break the time caps."]
    return L


def failure_report(ex, p0):
    """The planned failure: the child times equal 20 mm turns with hole 1 and they are not equal."""
    M = mid3_factor()
    L = ["## The planned failure: two equal drops, hole 1", "",
         "Try it 1 uses T and L, both 20 mm, as two turns that look fair, and times them with hole 1. The turns are not equal. Ratio = (L − T) ÷ its noise; the last column is the chance that a family's three runs give L ≤ T.", "",
         "| case | T (s) | L (s) | L − T (s) | one run | middle of three | L ≤ T with three runs |", "|---|---|---|---|---|---|---|"]
    cases = [("nominal", {}, 0.5, 0.2), ("fastest flow (cd 0.70, hole 1.65 mm, cd_ratio 1.2)", {"cd": .70, "hole1_err": .15, "cd_ratio": 1.2}, 0.5, 0.2),
             ("slowest flow (cd 0.55, hole 1.35 mm, cd_ratio 0.95)", {"cd": .55, "hole1_err": -.15, "cd_ratio": .95}, 0.5, 0.2),
             ("nominal, reading error 1.0 mm, tap 0.3 s", {}, 1.0, 0.3),
             ("fastest flow, +3 mm offset, +0.6 mm width, 1.0 mm, 0.3 s", {"cd": .70, "hole1_err": .15, "cd_ratio": 1.2, "level_offset": 3., "width_step": .6}, 1.0, 0.3)]
    for name, ch, line, tap in cases:
        p = dict(p0, **ch)
        a, b = cell(p, 1.5, 150.0), cell(p, 1.5, 80.0)
        d = t_fall(b) - t_fall(a)
        s = math.hypot(sd_cell(a, line, tap), sd_cell(b, line, tap))
        o = lambda q: "{0:.1f} {1}".format(*ex.observable(d, q))
        wrong = 50 * math.erfc(d / (s * M) / math.sqrt(2))
        L.append(f"| {name} | {t_fall(a):.1f} | {t_fall(b):.1f} | {d:.1f} | {o(s)} | {o(s * M)} | {wrong:.2f} % |")
    return L


# ---------------------------------------------------------------- hand estimates of the set-up (not part of the 2 x 2)
# Run 5: the full jug is replaced by a full 1.5 L or 2 L plastic bottle, cap on, lying across two ribs (50 mm apart, 12 mm high) on the foot.
# x runs along the foot: the outer edge of the pouring lip is x = 0; the foot's frame runs from x = 8 (the tank end, cut away under
# the holes) to x = 150. Tank middle at x = 29.2 (lip radius 19 + 1.2 + 9). The bottle's middle is 3 mm clear of the tank's
# wall even for a 2 L bottle: x = 29.2 + 78.6 = 107.8, whatever the bottle's size. The foot is 136 mm wide (y). The bottle is centred on the foot's middle by two marks (assumed
# at most 15 mm off along its length). Its ends reach past the foot's long sides and would touch the sink floor after a small
# tilt (an outrigger); that help is NOT counted.
FOOT_X0, FOOT_X1, HALF_Y, X_TANK = 8.0, 150.0, 68.0, 29.2
PRINT_G, FLOAT_G, FLOAT_D = 65.0, 6.9, 32.0


def water_g(p, level):
    z, s, dz = Z_FOOT + 1.6, 0.0, 0.1
    while z < level:
        s += math.pi * width(p, z) ** 2 / 4 * dz
        z += dz
    return s / 1000.0


def x_bottle(r):
    """The bottle lies across two ribs 50 mm apart, so its middle is always half-way between them, whatever its size. The ribs are
    placed so that a 2 L bottle (radius 55 mm) is still 3 mm clear of the tank's wall: middle at X_TANK + 20.6 + 3 + 55."""
    return X_TANK + 78.6


def tip_push(tank_n, bot_n, z_push, xb, yb=0.0, parts_n=0.0):
    """Least sideways push (N) at height z_push (from the zero) that starts to tip the foot over one of its edges."""
    h = z_push - Z_FOOT
    xp = (X_TANK + FOOT_X1) / 2  # the scale, float and the rest of the prints: taken half-way, a rough guess
    m = {"long side": tank_n * HALF_Y + bot_n * (HALF_Y - abs(yb)) + parts_n * HALF_Y,
         "tank end": tank_n * (X_TANK - FOOT_X0) + bot_n * (xb - FOOT_X0) + parts_n * (xp - FOOT_X0),
         "bottle end": tank_n * (FOOT_X1 - X_TANK) + bot_n * (FOOT_X1 - xb) + parts_n * (FOOT_X1 - xp)}
    k = min(m, key=m.get)
    return m[k] / 1000.0 / (h / 1000.0), k


def setup_report(p0):
    g = 9.81e-3
    full, low = water_g(p0, Z_FILL), water_g(p0, 60.0)
    top = Z_RIM + 115.0
    # (name, tank water g, tank print share g, other prints g, bottle g, bottle radius mm, y offset mm)
    rows = [("full tank, full 1.5 L bottle (nominal)", full, 50., 15., 1540., 45., 0.),
            ("water down to 60 mm, full 1.5 L bottle", low, 50., 15., 1540., 45., 0.),
            ("full tank, full 2 L bottle", full, 50., 15., 2050., 55., 0.),
            ("all worst together: water at 60 mm, prints −10 %, a 1.5 L bottle only filled to 1.4 L in a 30 g bottle, 15 mm off the middle", low, 45., 13.5, 1430., 45., 15.),
            ("**bottle missing** (never allowed)", full, 50., 15., 0., 45., 0.)]
    L = ["## Hand estimates of the set-up (rigid foot, flat sink floor; nothing measured)", "",
         f"**Least push that tips it.** The foot's frame runs {FOOT_X1 - FOOT_X0:g} mm along the clock and is {2 * HALF_Y:g} mm wide; the tank's middle is {X_TANK - FOOT_X0:g} mm from the frame's tank end. "
         "A full plastic bottle (1.5 L or 2 L, cap on) lies across the foot on two ribs 50 mm apart, so its middle is always half-way between them, 78.6 mm from the tank's middle (a 2 L bottle is still 3 mm clear of the tank). "
         "Push = the sum of (weight × distance to the tipping edge) ÷ the height of the push above the sink floor. The bottle's ends reach past the foot and would touch the sink floor after a small tilt; that help is not counted. "
         "Target: 2.0 N or more everywhere, up to the top of the scale.", "",
         f"| case | at the tank's rim ({Z_RIM - Z_FOOT:g} mm above the sink floor) | at the top of the scale ({top - Z_FOOT:g} mm) | edge |", "|---|---|---|---|"]
    for name, w, pt, po, b, r, yb in rows:
        a, _ = tip_push((w + pt) * g, b * g, Z_RIM, x_bottle(r), yb, po * g)
        c, e = tip_push((w + pt) * g, b * g, top, x_bottle(r), yb, po * g)
        L.append(f"| {name} | {a:.1f} N | {c:.1f} N | {e} |")
    af = math.pi * FLOAT_D ** 2 / 4
    draft = FLOAT_G * 1000 / af
    reach = lambda z: 2 * 0.97 * math.sqrt(z * -Z_FOOT)
    L += ["", "- **The bottle on its own** lies on its side between two ribs, so it cannot tip over; it can only roll off if it is lifted over a rib (a 1.5 L bottle sits about 8 mm down between them).",
          f"- **Float:** {FLOAT_G:g} g with its rod, {FLOAT_D:g} mm wide, sits {draft:.1f} mm deep (±{0.15 * draft:.1f} mm for ±15 % mass). 1 mm too high or low gives a {af * 9.81e-3:.1f} mN push, so about {1.4 / (af * 9.81e-3):.1f} mm of error if a wet rod sticks with 1.4 mN (assumed).",
          f"- **Water:** about {full:.0f} ml for the first fill and {full - low:.0f} ml for each later one: about {(full + 5 * (full - low)) / 1000:.1f} L for six runs, plus the full bottle (1.5 or 2 L), which is never opened during the session.",
          f"- **Jet:** lands about {reach(150):.0f} mm (water at 150 mm) to {reach(60):.0f} mm (at 60 mm) from the tank's wall, inside the sink."]
    return L


def extra(ex, p0, seed):
    L, _ = ex.factorial_report(t_fall, ("hole_mm", 1.5, 2.5), ("start_mm", 80.0, 150.0), p0, ASSUMPTIONS, 0.04, "s", rel=True,
                               bands=((1, "6–8 in the accepted design, one run per box"), (3, "9–12 in the accepted design, three runs per box (average)")), seed=seed)
    out = ["## 2 × 2 with the accepted noise (4 % of each time), to compare with the accepted result", "",
           "The accepted result was 3.6 (one run) and 6.0 (three runs). The tables below test each assumption of the new tank in the same way.", ""] + L + [""]
    for part in (strict_report(ex, p0, seed), width_report(ex, p0), shared_report(ex, p0, seed), failure_report(ex, p0), setup_report(p0)):
        out += part + [""]
    return out
