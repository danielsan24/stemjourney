"""OP-3 expected-result model: a slit-and-grating viewer (the rainbow catcher) on the OP-1 tube.

The child points the slit at a phone screen and looks into the eye cap. A diffraction grating (a piece of linear
grating glasses, 500 lines/mm, taped inside the eye cap) sends each colour off at its own angle, so the line of the
slit is seen with a band of colours to its left and to its right. The one variable: the page the screen shows
(white, then red, green and blue pages). The child finds where each coloured page's stripe sits in the white page's
band: blue at the near end (next to the line), green in the middle, red at the far end, so all three are in the white.

What the child reads by eye, for each page: where its light is in the band (near end, middle, far end), and whether
that place is lit in the white page's band. Places, not colour names alone, so a colour-blind child can do it too.
(Stage 1 first modelled torch against screen, judged by a dark gap between green and red: not visible in about 20 %
of simulated homes, the older broad-band LCD screens; see spec 13. The page design replaced it.)

ONE ZERO FOR EVERY LENGTH: the slit, i.e. the outer face of the slit cap on the tube's front end.
  slit cap face 1.2 mm -> tube front end at 1.2; OP-1 tube 63.8 mm long -> tube back end at 65.0;
  the lens card (about 0.3 mm) lies on the back end inside the eye cap: grating film at 65.3;
  the eye cap face (1.2 mm) rests on the card: outer face at 66.5; hood 12 mm -> rim at 78.5;
  the pupil sits behind the rim plane when the rim rests round the eye (pupil set-back, assumed).
  The light: the slit end is held about 5 cm from the bright spot or the screen (distance from the slit).

Physics used (first order of a transmission grating, light arriving along the tube axis):
  sin(theta) = lambda / d, d = 1 mm / lines_per_mm.  500 lines/mm: 400 nm at 11.5 deg, 700 nm at 20.5 deg.
  The slit's width blurs the band: d_theta = w / L (rad), i.e. d_lambda = d cos(theta) w / L (about 23 nm here).
  Brightness seen along the band: spectral power x eye sensitivity V(lambda) (photopic luminance), smoothed by the
  slit blur. Gap darkness = 1 - (darkest point between the green and the red maxima) / (the dimmer of those maxima);
  0 when there is no red maximum apart from green (a smooth band).
  What the eye can see through the window: a ray leaving the film at angle theta reaches a pupil e mm behind the film
  only if it crosses the film inside the window: |s + e tan(theta)| <= W/2 (s = pupil off the axis).
Every value marked "assumed, not measured" is a planning value; the effect sizes are modelled, not bench-tested.
"""
import math
import random

META = {"exp": "OP-3", "title": "Rainbow Catcher (white light from the phone torch on paper against the phone's white screen)",
        "response": "position of each coloured page's stripe in the white page's band (share of the band from its near end); "
                    "whether the white page's band is lit there (brightness there / its brightest); and, for the planned "
                    "failure, the share of the colour band (400-700 nm) the eye can see",
        "unit": "fraction (0-1)",
        "booklet_says": "white page: a band of colours on each side of the line, blue nearest the line, red farthest; blue "
                        "page: one stripe at the near end; green page: one in the middle; red page: one at the far end; each "
                        "place is lit in the white page's band, so the white holds all three. Looking in from a hand away: "
                        "only the line. No number is shown to the child; the grown-up's What to expect box says this."}

INPUTS = {
    "L_film": {"value": 65.3, "unit": "mm", "note": "slit (zero) to the grating film: slit cap face 1.2 + OP-1 tube 63.8 + card 0.3 (experiments/OP-1/cad/parts.json tube 63.8)"},
    "slit_len": {"value": 20.0, "unit": "mm", "note": "slit length (vertical), CAD planning value"},
    "W": {"value": 30.0, "unit": "mm", "note": "window in the eye cap face, across (the way the colours spread); 20 mm tall"},
    "film_to_rim": {"value": 13.2, "unit": "mm", "note": "grating film (65.3, on the card that lies on the tube back end) to the eye cap rim (78.5): eye cap face 1.2 + hood 12.0"},
    "hand_away": {"value": 100.0, "unit": "mm", "note": "planned failure: the eye a hand (about 10 cm) behind the rim"},
    "src_dist": {"value": 50.0, "unit": "mm", "note": "slit to the screen (booklet: about 5 cm, two fingers); patch seen = slit_len (src_dist + L_film) / L_film = 35 mm tall"},
    "lam_lo": {"value": 400.0, "unit": "nm", "note": "violet end of what the eye sees"},
    "lam_hi": {"value": 700.0, "unit": "nm", "note": "red end of what the eye sees"},
}

ASSUMPTIONS = {
    "lines_mm": {"value": 500.0, "range": (480.0, 530.0), "unit": "lines/mm", "source": "linear grating glasses sold as 500 lines/mm (Rainbow Symphony listing, search 2026-12-04); spread assumed, not measured"},
    "slit_w": {"value": 0.8, "range": (0.6, 1.05), "unit": "mm", "source": "printed 0.8 mm slit, +-0.15 machine variation (GUIDANCE 5.3) and a little squish; assumed, not measured"},
    "pupil_back": {"value": 6.0, "range": (3.0, 10.0), "unit": "mm", "source": "pupil behind the rim plane when a square rim rests round one eye; assumed, not measured"},
    "pupil_off": {"value": 0.0, "range": (-4.0, 4.0), "unit": "mm", "source": "pupil off the tube axis (the child centres the white line); assumed, not measured"},
    # phone screen (OLED or LCD): three bands
    "scr_g": {"value": 530.0, "range": (520.0, 545.0), "unit": "nm", "source": "screen green peak; typical OLED/LCD values, assumed, not measured"},
    "scr_gw": {"value": 40.0, "range": (25.0, 80.0), "unit": "nm", "source": "screen green width (FWHM): OLED about 25-40, LCD 40-80; assumed, not measured"},
    "scr_r": {"value": 620.0, "range": (610.0, 632.0), "unit": "nm", "source": "screen red peak; assumed, not measured"},
    "scr_rw": {"value": 35.0, "range": (15.0, 60.0), "unit": "nm", "source": "screen red width (FWHM): narrow-red LCD 15, OLED 25-35, older LCD 50-60; assumed, not measured"},
    "scr_rg": {"value": 1.0, "range": (0.7, 1.4), "unit": "", "source": "screen red peak power / green peak power on a white page; assumed, not measured"},
    "scr_b": {"value": 455.0, "range": (445.0, 462.0), "unit": "nm", "source": "screen blue peak (blue LED or OLED blue); assumed, not measured"},
    "scr_bw": {"value": 22.0, "range": (18.0, 30.0), "unit": "nm", "source": "screen blue width (FWHM); assumed, not measured"},
    "vis": {"value": 0.01, "range": (0.005, 0.03), "unit": "share", "source": "dimmest part of the band a child still sees as coloured, as a share of its brightest (eye adapted to the dark tube; blue light looks strong though it is dim to the eye's brightness sense); assumed, not measured"},
    "scr_bg": {"value": 1.0, "range": (0.7, 1.6), "unit": "", "source": "screen blue peak power / green peak power; assumed, not measured"},
}

NOISE = {
    "place": {"sd": 0.12, "unit": "share of the band", "what": "a child judging where a stripe sits along the band (near end, middle, far end) by eye (assumed, not measured)"},
    "seen": {"sd": 0.15, "unit": "fraction", "what": "a child judging how much of the colour band is in view (assumed, not measured)"},
}


# ---------------------------------------------------------------- spectra
def V(lam):
    """photopic eye sensitivity, Gaussian fit (peak 1 at 559 nm)."""
    return 1.019 * math.exp(-285.4 * (lam / 1000.0 - 0.559) ** 2)


def gauss(lam, mu, fwhm):
    return math.exp(-4.0 * math.log(2.0) * ((lam - mu) / fwhm) ** 2)


PAGES = {"white": "bgr", "red": "r", "green": "g", "blue": "b", "yellow": "gr", "magenta": "br"}


def S_screen(lam, p, page="white"):
    on = PAGES[page]; v = 0.0
    if "b" in on:
        v += p["scr_bg"] * gauss(lam, p["scr_b"], p["scr_bw"])
    if "g" in on:
        v += gauss(lam, p["scr_g"], p["scr_gw"])
    if "r" in on:
        v += p["scr_rg"] * gauss(lam, p["scr_r"], p["scr_rw"])
    return v


def blur_nm(p, lam=550.0):
    d = 1e6 / p["lines_mm"]  # nm
    th = math.asin(lam / d)
    return d * math.cos(th) * p["slit_w"] / p["L_film"]


def band(page, p, step=1.0):
    """luminance along the band, lambda 400-700 nm, smoothed by the slit (a box of blur_nm)."""
    lams = [400.0 + i * step for i in range(int(300 / step) + 1)]
    raw = [S_screen(l, p, page) * V(l) for l in lams]
    h = max(1, int(round(blur_nm(p) / step / 2)))
    sm = []
    for i in range(len(raw)):
        a, b = max(0, i - h), min(len(raw), i + h + 1)
        sm.append(sum(raw[a:b]) / (b - a))
    return lams, sm


def white_ends(p):
    lams, L = band("white", p)
    m = max(L)
    idx = [i for i in range(len(L)) if L[i] >= p["vis"] * m]
    return lams[idx[0]], lams[idx[-1]]


def place(page, p):
    """centre of the page's stripe as a share of the white band, 0 = near end (next to the line), 1 = far end.
    Measured in angle, as the eye sees it."""
    lams, L = band(page, p)
    c = sum(l * w for l, w in zip(lams, L)) / sum(L)
    a, b = white_ends(p)
    ta, tb, tc = theta_deg(a, p), theta_deg(b, p), theta_deg(c, p)
    return (tc - ta) / (tb - ta)


def lit_in_white(page, p):
    """brightness of the white page's band at the centre of this page's stripe, as a share of the white band's brightest."""
    lams, L = band(page, p)
    c = sum(l * w for l, w in zip(lams, L)) / sum(L)
    lw, Lw = band("white", p)
    i = min(range(len(lw)), key=lambda k: abs(lw[k] - c))
    return Lw[i] / max(Lw)


def stripe_brightness(page, p):
    """the page's brightest point along the band, as a share of the white band's brightest."""
    return max(band(page, p)[1]) / max(band("white", p)[1])


def theta_deg(lam, p, order=1):
    s = order * lam / (1e6 / p["lines_mm"])
    return math.degrees(math.asin(s)) if s < 1 else None


def seen_share(p, extra_back):
    """share of 400-700 nm (first order) the pupil can see on at least one side, the pupil extra_back mm behind the rim."""
    e = p["film_to_rim"] + p["pupil_back"] + extra_back
    s = p["pupil_off"]; half = p["W"] / 2.0
    n = ok = 0
    for i in range(301):
        lam = 400.0 + i
        th = math.radians(theta_deg(lam, p))
        n += 1
        x = e * math.tan(th)
        ok += (abs(s + x) <= half) or (abs(s - x) <= half)
    return ok / n




RESULTS = {
    "place_blue": ("blue page: place of its stripe in the white band (0 near end, 1 far end)", lambda p: place("blue", p), "share"),
    "place_green": ("green page: place of its stripe", lambda p: place("green", p), "share"),
    "place_red": ("red page: place of its stripe", lambda p: place("red", p), "share"),
    "lit_blue": ("white band's brightness where the blue stripe is (share of its brightest)", lambda p: lit_in_white("blue", p), "share"),
    "lit_green": ("white band's brightness where the green stripe is", lambda p: lit_in_white("green", p), "share"),
    "lit_red": ("white band's brightness where the red stripe is", lambda p: lit_in_white("red", p), "share"),
    "bright_blue": ("blue page's stripe brightness / white band's brightest", lambda p: stripe_brightness("blue", p), "share"),
    "th_violet": ("angle of violet (400 nm) from the line", lambda p: theta_deg(400.0, p), "deg"),
    "th_red": ("angle of red (700 nm) from the line", lambda p: theta_deg(700.0, p), "deg"),
    "blur": ("slit blur along the band", lambda p: blur_nm(p), "nm"),
    "seen_rim": ("share of the colour band seen, rim resting round the eye", lambda p: seen_share(p, 0.0), "fraction"),
    "seen_hand": ("planned failure: share seen, eye a hand (10 cm) behind the rim", lambda p: seen_share(p, p["hand_away"]), "fraction"),
}

SCREEN_KINDS = (  # (name, share of homes, green width, red width, red peak ranges) — assumed, not measured
    ("OLED phone", 0.55, (25.0, 40.0), (22.0, 35.0), (615.0, 630.0)),
    ("LCD phone, narrow red", 0.25, (35.0, 55.0), (12.0, 25.0), (625.0, 632.0)),
    ("LCD phone or tablet, older broad bands", 0.20, (55.0, 80.0), (45.0, 60.0), (610.0, 620.0)),
)


def _verdict(r):
    return "clear" if r >= 3 else "marginal" if r >= 1.5 else "not visible"


def _home(rng, p0):
    u = rng.random(); acc = 0.0
    for kind in SCREEN_KINDS:
        acc += kind[1]
        if u <= acc:
            break
    p = dict(p0)
    for k in ("lines_mm", "slit_w", "scr_g", "scr_rg", "scr_b", "scr_bw", "scr_bg", "vis"):
        p[k] = rng.uniform(*ASSUMPTIONS[k]["range"])
    p["scr_gw"] = rng.uniform(*kind[2]); p["scr_rw"] = rng.uniform(*kind[3]); p["scr_r"] = rng.uniform(*kind[4])
    return kind[0], p


def homes(p0, n, seed):
    """per simulated home: red against blue place (6-8 and 9-12), green against blue and red (9-12), whether every
    stripe is in a lit part of the white band (lit >= 0.2), and whether the child's three places come out in order."""
    rng = random.Random(seed)
    nz = math.sqrt(2) * NOISE["place"]["sd"]
    T = {k: {"clear": 0, "marginal": 0, "not visible": 0} for k in ("red-blue", "green-blue", "red-green")}
    per = {k[0]: {"clear": 0, "marginal": 0, "not visible": 0, "n": 0} for k in SCREEN_KINDS}
    lit_all = order = 0
    for _ in range(n):
        kind, p = _home(rng, p0)
        b, g, r = place("blue", p), place("green", p), place("red", p)
        for key, e in (("red-blue", r - b), ("green-blue", g - b), ("red-green", r - g)):
            T[key][_verdict(abs(e) / nz)] += 1
        v = _verdict(abs(r - b) / nz); per[kind][v] += 1; per[kind]["n"] += 1
        lit_all += min(lit_in_white(c, p) for c in ("blue", "green", "red")) >= p["vis"]
        sb, sg, sr = (x + rng.gauss(0, NOISE["place"]["sd"]) for x in (b, g, r))
        order += sb < sg < sr
    return T, per, lit_all / n, order / n


def extra(ex, p0, seed):
    nz = math.sqrt(2) * NOISE["place"]["sd"]
    L = ["## What a child can tell apart", "",
         "Noise of one comparison = the place-judgement noise of two looks (sd × √2).", "",
         "| comparison | nominal effect | ratio | verdict |", "|---|---|---|---|"]
    b, g, r = place("blue", p0), place("green", p0), place("red", p0)
    for name, e in (("red page against blue page: where the stripe sits (both bands)", r - b),
                    ("green page against blue page (9-12)", g - b), ("red page against green page (9-12)", r - g)):
        rr, v = ex.observable(e, nz)
        L.append(f"| {name} | {e:+.2f} of the band | {rr:.1f} | {v} |")
    pw = dict(p0, scr_gw=80.0, scr_rw=60.0, scr_r=610.0, scr_g=545.0, slit_w=1.05, lines_mm=480.0, scr_b=462.0, scr_bw=30.0)
    e = place("red", pw) - place("blue", pw)
    rr, v = ex.observable(e, nz)
    L.append(f"| worst corner (older broad-band LCD, widest slit, 480 lines/mm): red against blue | {e:+.2f} | {rr:.1f} | {v} |")
    e2 = min(place("green", pw) - place("blue", pw), place("red", pw) - place("green", pw))
    rr2, v2 = ex.observable(e2, nz)
    L.append(f"| worst corner: the closer pair of green against its neighbour | {e2:+.2f} | {rr2:.1f} | {v2} (reported; HUMAN_DIRECTIVES 25 judges the simulated homes) |")
    N = 4000
    T, per, lit_all, order = homes(p0, N, seed)
    L += ["", f"## Simulated homes ({N}; screen kind drawn by share, every other assumption uniform over its range)", "",
          "| comparison | clear | marginal | not visible |", "|---|---|---|---|"]
    for k in ("red-blue", "green-blue", "red-green"):
        L.append(f"| {k} | {100 * T[k]['clear'] / N:.1f} % | {100 * T[k]['marginal'] / N:.1f} % | {100 * T[k]['not visible'] / N:.1f} % |")
    L += ["", "| screen kind (share assumed, not measured) | share | red against blue clear | marginal | not visible |", "|---|---|---|---|---|"]
    for kind in SCREEN_KINDS:
        q = per[kind[0]]; m = max(1, q["n"])
        L.append(f"| {kind[0]} | {100 * kind[1]:.0f} % | {100 * q['clear'] / m:.1f} % | {100 * q['marginal'] / m:.1f} % | {100 * q['not visible'] / m:.1f} % |")
    L += ["", f"Every coloured page's stripe sits where the white band is lit (at least vis, the dimmest part a child still sees): {100 * lit_all:.1f} % of homes.",
          f"The child's three places come out in the order blue, green, red (one look each, with noise): {100 * order:.1f} % of homes.", ""]
    L += ["## Planned failure: looking in from a hand away", "",
          "| eye | share of the colour band seen (nominal) | worst over the ranges |", "|---|---|---|"]
    for name, back in (("rim resting round the eye", 0.0), ("2 cm behind the rim", 20.0), ("5 cm behind the rim", 50.0),
                       ("7 cm behind the rim (short hand)", 70.0), ("a hand, 10 cm behind the rim (booklet)", 100.0),
                       ("15 cm behind the rim", 150.0)):
        vals = [seen_share(dict(p0, pupil_back=pb, pupil_off=po, lines_mm=lm), back)
                for pb in ASSUMPTIONS["pupil_back"]["range"] for po in ASSUMPTIONS["pupil_off"]["range"]
                for lm in ASSUMPTIONS["lines_mm"]["range"]]
        worst = min(vals) if back == 0.0 else max(vals)
        L.append(f"| {name} | {seen_share(p0, back):.2f} | {worst:.2f} |")
    e = seen_share(p0, 0.0) - seen_share(p0, 100.0)
    nzs = math.sqrt(2) * NOISE["seen"]["sd"]
    rr, v = ex.observable(e, nzs)
    worst_e = min(seen_share(dict(p0, pupil_back=pb, pupil_off=po, lines_mm=lm), 0.0)
                  - seen_share(dict(p0, pupil_back=pb, pupil_off=po, lines_mm=lm), h)
                  for pb in ASSUMPTIONS["pupil_back"]["range"] for po in ASSUMPTIONS["pupil_off"]["range"]
                  for lm in ASSUMPTIONS["lines_mm"]["range"] for h in (70.0, 150.0))
    rw, vw = ex.observable(worst_e, nzs)
    L += ["", f"Planned failure as met (a hand away, then the rim round the eye): {e:+.2f} of the band, ratio {rr:.1f}, **{v}**; "
          f"worst corner (pupil set-back, offset, lines/mm at their ends, hand 7 to 15 cm): {worst_e:+.2f}, ratio {rw:.1f}, {vw}.", ""]
    p1000 = dict(p0, lines_mm=1000.0)
    lo, hi = white_ends(p0)
    L += ["## Checks for the booklet", "",
          f"- Colour band, 500 lines/mm: violet {theta_deg(400, p0):.1f}° to red {theta_deg(700, p0):.1f}° from the line, on both sides "
          f"(the white page's band, where it is at least vis of its brightest: {lo:.0f} to {hi:.0f} nm, {theta_deg(lo, p0):.1f}° to {theta_deg(hi, p0):.1f}°). "
          f"A second, fainter band starts at {theta_deg(400, p0, 2):.1f}°, outside the first: no overlap.",
          f"- Places, nominal: blue {b:.2f}, green {g:.2f}, red {r:.2f} of the band (near end 0, far end 1). "
          f"White band lit there: blue {lit_in_white('blue', p0):.2f}, green {lit_in_white('green', p0):.2f}, red {lit_in_white('red', p0):.2f} of its brightest.",
          f"- The blue page's stripe is dim: {stripe_brightness('blue', p0):.2f} of the white band's brightest (green {stripe_brightness('green', p0):.2f}, red {stripe_brightness('red', p0):.2f}); "
          "the booklet says to turn the screen to full brightness and dim the room for the blue page.",
          f"- Yellow page (9-12 Try this too): stripes at {place('green', p0):.2f} and {place('red', p0):.2f}; nothing at the blue place.",
          f"- Eye at the rim sees up to {math.degrees(math.atan((p0['W'] / 2) / (p0['film_to_rim'] + p0['pupil_back']))):.1f}° on each side: the whole first band.",
          f"- A 1000 lines/mm grating (other glasses): violet {theta_deg(400, p1000):.1f}°, red {theta_deg(700, p1000):.1f}°; "
          f"share seen at the rim {seen_share(p1000, 0.0):.2f} (the red end is cut off): the booklet asks for 500 lines/mm.",
          f"- Slit blur along the band: {blur_nm(p0):.0f} nm (slit 0.8 mm); with a 1.05 mm slit {blur_nm(dict(p0, slit_w=1.05)):.0f} nm.",
          f"- Patch of the screen seen through the slit at 5 cm: {p0['slit_len'] * (p0['src_dist'] + p0['L_film']) / p0['L_film']:.0f} mm tall (inside any phone screen).",
          "", "Reading. Each coloured page lights one part of the band, and the white page lights all of those parts at once: "
          "a screen's white is its red, green and blue light together. Red against blue (the 6-8 comparison) is far apart on "
          "every kind of screen. Green in the middle is closer to its neighbours, most of all on older broad-band LCD screens. "
          "Looking in from a hand away, the window passes only rays within a few degrees of the axis: the line, never the "
          "colours. Effect sizes modelled, not bench-tested; every spectrum is assumed, not measured."]
    return L
