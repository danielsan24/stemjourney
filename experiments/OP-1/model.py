"""OP-1 expected-result model: a lensless camera with two lids, a small hole (lid 1) and a big hole (lid 2).

The child looks at a paper screen inside the camera, aimed at a window with daylight, and compares the two lids.
Two things are read by eye, with each lid: how sharp the picture is, and how bright it is.
The planned failure: looking with the eye a hand away from the hood (room light falls on the back of the screen).

ONE ZERO FOR EVERY LENGTH: the hole (the outer face of the lid, where the hole is). The screen is s mm behind it
(the paper lies on the back end of the camera tube); the window is o mm in front of it.

Ray model (light goes in straight lines; no lens). One point of the scene lights a spot on the screen that is the
shape of the hole, of width
    blur = d (1 + s/o) + 2.44 lambda s / d          (geometric spot + diffraction spot; the second is tiny here)
The picture of a window of height Hw is Hw s / o tall, the same for both lids (the hole changes the spot, not the size).
Brightness: a hole of diameter d lights the screen with E = pi L_s (d / 2s)^2 (small angles), so the
picture seen through the paper has luminance  Li = tau L_s (d / 2s)^2  (tau = paper's forward diffuse transmission).
Stray light: with the eye away, room light of luminance L_room reaches the back of the screen through the back
opening (half-angle a, fraction sin^2 a) and is reflected (rho):  Lb = rho L_room sin^2 a.
With the eye pressed to the hood only a leak fraction k of that gets in:  Lb_pressed = k Lb.
Contrast seen = Li / Lb. A picture is "seen" when the contrast is at least 1 and Li >= 0.01 cd/m2 (dark-adapted
eye after about 20 s); "faint" from 0.5 and 0.003; otherwise grey. These two thresholds are assumed, not measured.
Every value marked "assumed, not measured" is a planning value; the effect sizes are modelled, not bench-tested.
"""
import math
import random

META = {"exp": "OP-1", "title": "Upside-down Window (two lids: small hole and big hole)",
        "response": "width of the blurred spot that one point of the window makes on the paper screen, with each lid; "
                    "and whether the picture can be seen (contrast against stray light)",
        "unit": "mm",
        "booklet_says": "lid 1 (small hole): a sharper, dimmer picture; lid 2 (big hole): a brighter, fuzzier picture; "
                        "both upside down and the same size. Looking from a hand away: grey, no picture. "
                        "No number is shown to the child; the grown-up's What to expect box gives the spot widths as 'about'."}

INPUTS = {
    "s": {"value": 65.0, "unit": "mm", "note": "hole (outer face of the lid) to the paper screen on the back end of the camera tube"},
    "d_small_nom": {"value": 2.5, "unit": "mm", "note": "lid 1 hole as drawn in the CAD (chamfered inside so the edge is thin)"},
    "d_big_nom": {"value": 8.0, "unit": "mm", "note": "lid 2 hole as drawn in the CAD"},
    "Hw": {"value": 1200.0, "unit": "mm", "note": "height of a typical window pane area (planning value; any window works)"},
    "view_open": {"value": 46.0, "unit": "mm", "note": "inside of the viewer's viewing part: the most of the screen the eye can see (cad/oracle.json, spec)"},
    "back_half_angle": {"value": 17.0, "unit": "°", "note": "back opening of the viewer (47.6 mm square) seen from the screen 80 mm in front of the hood rim"},
    "lam": {"value": 0.00055, "unit": "mm", "note": "green light, 550 nm"},
}

ASSUMPTIONS = {
    "d_small": {"value": 2.4, "range": (2.1, 2.6), "unit": "mm", "source": "printed 2.5 mm hole: first-layer squish closes small holes by up to 0.4 mm; assumed, not measured"},
    "d_big": {"value": 7.9, "range": (7.6, 8.1), "unit": "mm", "source": "printed 8.0 mm hole, same squish; assumed, not measured"},
    "o": {"value": 2000.0, "range": (2000.0, 4000.0), "unit": "mm", "source": "child stands 2 to 4 m from the window (booklet step 5: four big steps back; stage 2C fix: closer than 2 m a 1.2 m window overflows the 46 mm viewing opening); assumed"},
    "L_s": {"value": 2000.0, "range": (400.0, 8000.0), "unit": "cd/m2", "source": "daylight scene through a window: overcast street ~400, bright sky ~8000 (textbook orders of magnitude); assumed, not measured"},
    "L_room": {"value": 30.0, "range": (8.0, 80.0), "unit": "cd/m2", "source": "room surfaces behind the child with the room lights off, as the booklet asks: dull day (8) to a sunny room (80); assumed, not measured"},
    "k_leak": {"value": 0.02, "range": (0.005, 0.05), "unit": "", "source": "share of stray light that still gets in with the eye pressed to the hood and the other eye covered; assumed, not measured"},
    "tau": {"value": 0.25, "range": (0.15, 0.35), "unit": "", "source": "forward diffuse transmission of thin printer paper (80 gsm ~ 0.2-0.3); assumed, not measured"},
    "rho": {"value": 0.7, "range": (0.6, 0.8), "unit": "", "source": "reflectance of white paper seen from the back; assumed, not measured"},
}

NOISE = {
    "blur_judgement": {"sd": 1.0, "unit": "mm", "what": "a child comparing the fuzziness of two pictures by eye, one after the other (assumed, not measured)"},
}


def blur(d, p):
    return d * (1 + p["s"] / p["o"]) + 2.44 * p["lam"] * p["s"] / d


def lum(d, p):
    return p["tau"] * p["L_s"] * (d / (2 * p["s"])) ** 2


def stray(p, pressed):
    lb = p["rho"] * p["L_room"] * math.sin(math.radians(p["back_half_angle"])) ** 2
    return lb * (p["k_leak"] if pressed else 1.0)


def contrast(d, p, pressed):
    return lum(d, p) / stray(p, pressed)


def seen(d, p, pressed):
    c, li = contrast(d, p, pressed), lum(d, p)
    if c >= 1.0 and li >= 0.01:
        return "seen"
    if c >= 0.5 and li >= 0.003:
        return "faint"
    return "grey"


RESULTS = {
    "blur_small": ("lid 1: spot width from one point (small hole)", lambda p: blur(p["d_small"], p), "mm"),
    "blur_big": ("lid 2: spot width from one point (big hole)", lambda p: blur(p["d_big"], p), "mm"),
    "blur_diff": ("difference in spot width, lid 2 minus lid 1", lambda p: blur(p["d_big"], p) - blur(p["d_small"], p), "mm"),
    "window_img": ("height of the window's picture (same for both lids)", lambda p: p["Hw"] * p["s"] / p["o"], "mm"),
    "bright_ratio": ("lid 2 brightness ÷ lid 1 brightness", lambda p: (p["d_big"] / p["d_small"]) ** 2, "×"),
    "lum_small": ("lid 1 picture luminance", lambda p: lum(p["d_small"], p), "cd/m2"),
    "c_small_pressed": ("lid 1 contrast, eye pressed to the hood", lambda p: contrast(p["d_small"], p, True), "ratio"),
    "c_small_away": ("lid 1 contrast, eye a hand away (planned failure)", lambda p: contrast(p["d_small"], p, False), "ratio"),
    "c_big_away": ("lid 2 contrast, eye a hand away", lambda p: contrast(p["d_big"], p, False), "ratio"),
}


def _home(rng, p0):
    """one simulated home: every assumption drawn over its range (log-uniform for the light levels)"""
    p = dict(p0)
    for k, v in ASSUMPTIONS.items():
        lo, hi = v["range"]
        if k in ("L_s", "L_room", "k_leak"):
            p[k] = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        else:
            p[k] = rng.uniform(lo, hi)
    return p


def extra(ex, p0, seed):
    f = ex.fmt
    nsd = NOISE["blur_judgement"]["sd"]
    L = ["## Effect 1: lid 2 (big hole) is fuzzier than lid 1 (small hole)", "",
         "Effect = spot width with lid 2 minus spot width with lid 1, against a child's by-eye judgement of fuzziness "
         f"(sd {f(nsd)} mm). One assumption at a time, then all of them at their worst together.", "",
         "| case | lid 1 spot (mm) | lid 2 spot (mm) | difference (mm) | ratio | verdict |", "|---|---|---|---|---|---|"]
    cases = [("nominal", p0)] + [(f"{k} {t} ({f(v)})", dict(p0, **{k: v})) for k in ("d_small", "d_big", "o")
                                 for t, v in zip(("low", "high"), ASSUMPTIONS[k]["range"])]
    worst = dict(p0, d_small=2.1, d_big=7.6, o=4000.0)
    cases.append(("all at their worst together (d_small 2.1, d_big 7.6, o 4000)", worst))
    for tag, p in cases:
        d = blur(p["d_big"], p) - blur(p["d_small"], p)
        r, v = ex.observable(d, nsd)
        L.append(f"| {tag} | {blur(p['d_small'], p):.2f} | {blur(p['d_big'], p):.2f} | {d:.2f} | {r:.1f} | {v} |")
    L += ["", "The picture is the same height with both lids (window_img above): the hole changes the spot, not the size. "
          f"Lid 2 is about {(p0['d_big'] / p0['d_small']) ** 2:.0f} times brighter (bright_ratio).", ""]

    rng = random.Random(seed)
    N = 20000
    counts = {"pressed1": {"seen": 0, "faint": 0, "grey": 0}, "away1": {"seen": 0, "faint": 0, "grey": 0},
              "pressed2": {"seen": 0, "faint": 0, "grey": 0}, "away2": {"seen": 0, "faint": 0, "grey": 0}}
    sharp = {"clear": 0, "marginal": 0, "not visible": 0}
    for _ in range(N):
        p = _home(rng, p0)
        counts["pressed1"][seen(p["d_small"], p, True)] += 1
        counts["away1"][seen(p["d_small"], p, False)] += 1
        counts["pressed2"][seen(p["d_big"], p, True)] += 1
        counts["away2"][seen(p["d_big"], p, False)] += 1
        sharp[ex.observable(blur(p["d_big"], p) - blur(p["d_small"], p), nsd)[1]] += 1

    def pc(x):
        return f"{100.0 * x / N:.1f} %"
    L += ["## Simulated homes (HUMAN_DIRECTIVES 25, Q-042.3)", "",
          f"{N} homes, every assumption drawn over its range at once (light levels and leak log-uniform). "
          "'seen' = contrast ≥ 1 and luminance ≥ 0.01 cd/m2; 'faint' = contrast ≥ 0.5 and ≥ 0.003 cd/m2; else grey.", "",
          "| case | seen | faint | grey |", "|---|---|---|---|"]
    for key, label in (("pressed1", "lid 1, eye pressed to the hood (the test)"), ("pressed2", "lid 2, eye pressed to the hood (the test)"),
                       ("away1", "lid 1, eye a hand away (the planned failure)"), ("away2", "lid 2, eye a hand away")):
        c = counts[key]
        L.append(f"| {label} | {pc(c['seen'])} | {pc(c['faint'])} | {pc(c['grey'])} |")
    L += ["", f"Sharpness difference (Effect 1) in the same homes: clear {pc(sharp['clear'])}, marginal {pc(sharp['marginal'])}, "
          f"not visible {pc(sharp['not visible'])}.", "",
          "Rule (HUMAN_DIRECTIVES 25, Q-042.3): an effect the booklet relies on must be 'not visible' in under 5 % of homes and "
          "'clear' in at least two thirds. For the picture with lid 1, 'seen' counts as clear and 'grey' as not visible.", ""]
    L += story_setup(p0, seed)
    L += glow(p0)
    return L


# Light through the walls (judge B, round 1, fx-r5-OP-1-1): a pale print lets room light through its 1.2 mm walls.
# Glowing inside walls light the paper from the tube side as the picture does; seen through the paper the glow adds
# Lg = tau T L_out F  (T = wall transmission, L_out = light on the outside of that wall, F = share of the paper's view
# filled by that wall). The lid face is lit by the window scene itself (L_s); the tube and viewer walls by the room.
# Every value is assumed, not measured; it sets which parts need the foil, not a number for the booklet.
GLOW = {
    "T_dark": {"value": 0.0002, "range": (0.00005, 0.001), "source": "black or dark PLA, 1.2 mm wall (near opaque); assumed, not measured"},
    "T_pale": {"value": 0.2, "range": (0.1, 0.3), "source": "white or natural PLA, 1.2 mm wall; assumed, not measured"},
    "T_foil": {"value": 0.0001, "range": (0.0, 0.001), "source": "one layer of kitchen foil over a pale wall (pinholes and seams); assumed"},
    "F_tube": {"value": 0.8, "source": "tube side walls seen from the paper: 65 mm deep, 47.6 mm wide, most of the half-sphere"},
    "F_lid": {"value": 0.15, "source": "lid face (47.6 mm square at 65 mm) seen from the paper, cosine-weighted"},
    "F_viewer": {"value": 0.3, "source": "viewer walls lighting the eye side of the paper, times the paper's reflectance"},
    "room_on_tube": {"value": 3.0, "source": "outside of the tube near the window: about 3 x the room surfaces behind the child; assumed"},
}


def glow(p0):
    g = {k: v["value"] for k, v in GLOW.items()}
    li = lum(p0["d_small"], p0)
    base = stray(p0, True)

    def lg(t_tube, t_view, t_lid):
        return (p0["tau"] * t_tube * p0["L_room"] * g["room_on_tube"] * g["F_tube"]
                + p0["rho"] * t_view * p0["L_room"] * g["F_viewer"]
                + p0["tau"] * t_lid * p0["L_s"] * g["F_lid"])
    D, Pl, Fo = g["T_dark"], g["T_pale"], g["T_foil"]
    cases = [("all four parts dark (as page 2 asks)", D, D, D),
             ("pale tube and viewer, dark lids, no foil", Pl, Pl, D),
             ("pale tube and viewer wrapped in one layer of foil, dark lids", Fo, Fo, D),
             ("pale lids only (tube and viewer dark)", D, D, Pl),
             ("pale lids wrapped in foil except the hole (not asked: tearing the foil changes the hole)", D, D, Fo)]
    L = ["## Light through the walls: which parts a pale print spoils, and whether foil fixes it", "",
         "Glow seen through the paper Lg = tau T L_out F, added to the stray light with the rim at the eye. Lid 1, nominal "
         f"values (picture {li:.3f} cd/m2, stray with the rim at the eye {base:.4f} cd/m2). Assumed, not measured.", "",
         "| input | value | source |", "|---|---|---|"]
    for k, v in GLOW.items():
        L.append(f"| {k} | {v['value']:g} | {v['source']} |")
    L += ["", "| case | glow (cd/m2) | lid 1 contrast | verdict |", "|---|---|---|---|"]
    for tag, a, b, c in cases:
        x = lg(a, b, c)
        con = li / (base + x)
        v = "seen" if con >= 1 and li >= 0.01 else ("faint" if con >= 0.5 else "grey")
        L.append(f"| {tag} | {x:.4f} | {con:.2f} | {v} |")
    L += ["", "Verdict: a pale tube and viewer grey the lid-1 picture; one layer of foil round them brings it back. A pale "
          "lid face is lit by the window itself and greys the picture whatever the tube is made of, and foil over a lid "
          "would have to be torn round the hole, which changes the hole: pale lids are reprinted dark, never wrapped. "
          "Foil needed: about 30 cm of a kitchen roll (tube about 20 x 5 cm, viewer about 25 x 8 cm), the ends left bare "
          "where the lids and the viewer slide on.", ""]
    return L


# The story's own set-up (stage 2C fix, s2cfix-r5-OP-1): the landing shutter throws a street picture on the wall
# opposite. A wall is a diffuse (matt) screen: its picture has luminance  Lw = rho_wall L_s (d / 2 s_wall)^2.
# Best case for the wall picture: the landing is fully dark, so no stray light at all; only the luminance threshold
# of 'seen' (0.01 cd/m2) and 'faint' (0.003 cd/m2) applies. All values below are assumed, not measured.
STORY = {
    "d_coin": {"value": 20.0, "unit": "mm", "source": "the knot hole in the shutter, 'a hole like a coin'; assumed"},
    "d_shutter_small": {"value": 2.5, "unit": "mm", "source": "a shutter lid with a hole the size of lid 1's"},
    "s_wall": {"value": 2500.0, "range": (2000.0, 3000.0), "unit": "mm", "source": "shutter to the landing wall opposite; assumed"},
    "o_street": {"value": 15000.0, "range": (8000.0, 30000.0), "unit": "mm", "source": "shutter to the houses across Spindle Street; assumed"},
    "rho_wall": {"value": 0.7, "range": (0.5, 0.8), "unit": "", "source": "a pale painted wall; assumed"},
}


def wall_lum(d, s_wall, L_s, rho):
    return rho * L_s * (d / (2 * s_wall)) ** 2


def wall_seen(li):
    return "seen" if li >= 0.01 else ("faint" if li >= 0.003 else "grey")


def story_setup(p0, seed):
    S = {k: v["value"] for k, v in STORY.items()}
    L = ["## The story's own set-up: the landing wall picture and Rosa's camera", "",
         "Wall picture luminance Lw = rho_wall L_s (d / 2 s_wall)^2, the landing fully dark (best case: no stray light). "
         "Thresholds as above: 'seen' at 0.01 cd/m2, 'faint' at 0.003 cd/m2. Assumed, not measured.", "",
         "| input | value | range | unit | source |", "|---|---|---|---|---|"]
    for k, v in STORY.items():
        r = v.get("range")
        L.append(f"| {k} | {v['value']:g} | {f'{r[0]:g} – {r[1]:g}' if r else ''} | {v['unit']} | {v['source']} |")
    L += ["", "| case | hole (mm) | spot on the wall (mm) | picture of a 10 m tall house (mm) | wall luminance, nominal (cd/m2) | verdict, nominal |",
          "|---|---|---|---|---|---|"]
    for tag, d in (("coin-sized shutter hole (the hook)", S["d_coin"]), ("shutter lid with a lid-1-sized hole", S["d_shutter_small"])):
        li = wall_lum(d, S["s_wall"], p0["L_s"], S["rho_wall"])
        L.append(f"| {tag} | {d:g} | {d * (1 + S['s_wall'] / S['o_street']):.1f} | {10000 * S['s_wall'] / S['o_street']:.0f} | "
                 f"{li:.5f} | {wall_seen(li)} |")
    ratio = (S["d_coin"] / S["d_shutter_small"]) ** 2
    rng = random.Random(seed + 1)
    N = 20000
    cnt = {"coin": {"seen": 0, "faint": 0, "grey": 0}, "small": {"seen": 0, "faint": 0, "grey": 0}}
    for _ in range(N):
        Ls = math.exp(rng.uniform(math.log(ASSUMPTIONS["L_s"]["range"][0]), math.log(ASSUMPTIONS["L_s"]["range"][1])))
        sw = rng.uniform(*STORY["s_wall"]["range"])
        rw = rng.uniform(*STORY["rho_wall"]["range"])
        cnt["coin"][wall_seen(wall_lum(S["d_coin"], sw, Ls, rw))] += 1
        cnt["small"][wall_seen(wall_lum(S["d_shutter_small"], sw, Ls, rw))] += 1
    pc = lambda x: f"{100.0 * x / N:.1f} %"
    L += ["", f"The lid-1-sized hole makes the wall picture (20 / 2.5)^2 = {ratio:.0f} times dimmer than the coin hole.", "",
          f"{N} landings (L_s, s_wall, rho_wall drawn over their ranges; the landing fully dark):", "",
          "| wall picture | seen | faint | grey |", "|---|---|---|---|"]
    for key, label in (("coin", "coin-sized shutter hole"), ("small", "shutter lid with a 2.5 mm hole")):
        c = cnt[key]
        L.append(f"| {label} | {pc(c['seen'])} | {pc(c['faint'])} | {pc(c['grey'])} |")
    L += ["", "Verdict: a shutter lid with a lid-1-sized hole does NOT give a visible wall picture, even on a fully dark "
          "landing, so the story's ending cannot rest on it. The ending rests on what the child saw instead: Rosa looks "
          "through a camera with a lid-1 hole at a window in daylight, the room lights off, the rim at her eye. That is "
          "the case 'lid 1, eye pressed to the hood (the test)' in the simulated homes above.", ""]
    return L
