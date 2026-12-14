"""EM-1 expected-result model (stage 1, build run 7): how far the wand's pull reaches through a gap.
The wand holds one Ø 25 × 5 mm N42 disc magnet behind a 1.0 mm skin. Under the card it drags the runner puck (a printed
cup with a copper-plated steel 2 cent coin, or a steel washer, sealed in). The puck follows while the sideways pull of the
magnet beats the sliding friction, and the friction grows with the downward pull too:
    follows  <=>  k * Fz  >=  mu * (Fz + m g)
Fz is the downward pull on the coin: the on-axis field of a uniformly magnetised cylinder, B(z), and a soft steel coin
lying flat (thin disc in a field normal to it: induced magnetisation ~ B/mu0, scaled by chi_eff), so
    Fz = chi_eff * V * B * |dB/dz| / mu0.
k (the largest sideways pull as a share of Fz) is assumed, not measured. The gap z runs from the magnet face to the
bottom of the coin: wand skin + card + puck floor + the stack of tiles under the puck.
The productive failure: the gold-coloured 10 cent coin (Nordic gold, a copper alloy) is not magnetic: chi_eff = 0, so
the puck never follows at any gap. Effect sizes modelled, not bench-tested.
"""
import math

MU0 = 4e-7 * math.pi

META = {"exp": "EM-1", "title": "The Invisible Pull Maze",
        "response": "largest gap (magnet face to coin) at which the runner puck still follows the wand across a 60 mm tile top",
        "unit": "mm",
        "booklet_says": "Grown-up check only: the puck follows on 1 tile, does not follow on 4 tiles; the gap where it lets go is "
                        "about 13 to 21 mm from the magnet face (stack height about 10 to 17 mm); the 10 cent capsule never follows"}

INPUTS = {
    "Br": {"value": 1.30, "unit": "T", "note": "N42 remanence (vendor class N42: 1.29-1.32 T)"},
    "R": {"value": 12.5, "unit": "mm", "note": "magnet radius (Ø 25 mm, top-up)"},
    "L": {"value": 5.0, "unit": "mm", "note": "magnet thickness"},
    "skin": {"value": 1.0, "unit": "mm", "note": "wand skin over the magnet face (CAD, stage 2A)"},
    "floor": {"value": 1.0, "unit": "mm", "note": "puck floor under the coin (CAD, stage 2A)"},
    "tile": {"value": 6.0, "unit": "mm", "note": "one spacer tile (CAD, stage 2A)"},
    "coin_V": {"value": 461.0, "unit": "mm3", "note": "2 cent coin Ø 18.75 × 1.67 mm (copper-plated steel)"},
    "puck_m": {"value": 6.9, "unit": "g", "note": "printed puck about 3.8 g (model estimate) + 2 cent coin 3.06 g"},
}
ASSUMPTIONS = {
    "card": {"value": 1.5, "range": (1.0, 2.0), "unit": "mm", "source": "cereal-box or shoebox card: assumed, not measured"},
    "chi_eff": {"value": 0.8, "range": (0.6, 1.0), "unit": "-", "source": "thin soft-steel disc in a normal field (demagnetising factor near 1); plating and coin steel vary: assumed, not measured"},
    "k_side": {"value": 0.75, "range": (0.6, 0.9), "unit": "-", "source": "largest sideways pull as a share of the downward pull: assumed, not measured"},
    "mu": {"value": 0.32, "range": (0.25, 0.40), "unit": "-", "source": "PLA sliding on card or PLA: textbook range 0.2-0.4, assumed, not measured"},
}
NOISE = {"gap": {"sd": 1.5, "unit": "mm", "what": "card sag, wand held off flat or at an angle, judging 'it follows': assumed, not measured"},
         "ruler": {"sd": 1.0, "unit": "mm", "what": "9-12: ruler reading of the stack height (± 1 mm)"}}


def B(z, p):
    R, L = p["R"], p["L"]
    return p["Br"] / 2 * ((z + L) / math.hypot(z + L, R) - z / math.hypot(z, R))


def dB(z, p):
    R, L = p["R"], p["L"]
    return p["Br"] / 2 * (R * R / ((z + L) ** 2 + R * R) ** 1.5 - R * R / (z * z + R * R) ** 1.5)


def fz(z, p, chi=None):
    """downward pull on the coin, N, at gap z mm"""
    c = p["chi_eff"] if chi is None else chi
    return c * p["coin_V"] * 1e-9 * B(z, p) * abs(dB(z, p)) * 1e3 / MU0


def base(p):
    return p["skin"] + p["card"] + p["floor"]


def zlim(p):
    mg = p["puck_m"] * 9.81e-3
    lo, hi = 0.2, 80.0
    ok = lambda z: p["k_side"] * fz(z, p) >= p["mu"] * (fz(z, p) + mg)
    if not ok(lo):
        return 0.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ok(m) else (lo, m)
    return lo


RESULTS = {
    "zlim": ("largest gap where the puck follows (magnet face to coin)", zlim, "mm"),
    "stack_at_stop": ("9-12: stack height under the puck where it lets go", lambda p: zlim(p) - base(p), "mm"),
    "margin_1tile": ("1 tile: how far inside the reach (follows if > 0)", lambda p: zlim(p) - (base(p) + p["tile"]), "mm"),
    "margin_2tile": ("2 tiles: how far inside the reach (follows if > 0)", lambda p: zlim(p) - (base(p) + 2 * p["tile"]), "mm"),
    "margin_4tile": ("4 tiles: how far beyond the reach (stays if > 0)", lambda p: (base(p) + 4 * p["tile"]) - zlim(p), "mm"),
    "pull_base_N": ("downward pull on the 2 cent coin, puck on the card", lambda p: fz(base(p), p), "N"),
    "pull_4tile_N": ("downward pull on the 2 cent coin, 4 tiles", lambda p: fz(base(p) + 4 * p["tile"], p), "N"),
    "pull_10c_N": ("downward pull on the 10 cent coin (Nordic gold), puck on the card", lambda p: fz(base(p), p, chi=0.0), "N"),
}


def extra(ex, p0, seed):
    import random
    rng = random.Random(seed)
    sd = NOISE["gap"]["sd"]
    n = 4000
    tally = {k: {"clear": 0, "marginal": 0, "not visible": 0, "wrong": 0} for k in ("1 tile follows", "4 tiles stays", "2 tiles follows")}
    for _ in range(n):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        z = zlim(p)
        for key, m in (("1 tile follows", z - (base(p) + p["tile"])), ("4 tiles stays", base(p) + 4 * p["tile"] - z),
                       ("2 tiles follows", z - (base(p) + 2 * p["tile"]))):
            if m <= 0:
                tally[key]["wrong"] += 1
            else:
                tally[key][ex.observable(m, sd)[1]] += 1
    L = ["## Simulated homes (every assumption drawn over its range at once, 4000 homes)", "",
         f"A test is 'clear' when the stack is at least 3 × {sd} mm (the gap noise) inside or beyond the reach.", "",
         "| test | clear | marginal | not visible | opposite result |", "|---|---|---|---|---|"]
    for k, t in tally.items():
        L.append(f"| {k} | " + " | ".join(f"{100 * t[c] / n:.1f} %" for c in ("clear", "marginal", "not visible", "wrong")) + " |")
    m1 = zlim(p0) - (base(p0) + p0["tile"]); m4 = base(p0) + 4 * p0["tile"] - zlim(p0)
    L += ["", f"Nominal: 1 tile {ex.fmt(m1)} mm inside the reach ({ex.observable(m1, sd)[1]}); 4 tiles {ex.fmt(m4)} mm beyond it "
          f"({ex.observable(m4, sd)[1]}). The 2-tile stack is near the edge of the reach: the booklet never says what it does.",
          "", "Planned failure (10 cent capsule): pull 0 N at every gap against the puck's weight 0.068 N: it never follows; "
          "the 2 cent coin on the card is pulled with " + ex.fmt(fz(base(p0), p0)) + " N (about "
          + ex.fmt(fz(base(p0), p0) / 0.068, 2) + " × the puck's weight): clear in every home."]
    return L
