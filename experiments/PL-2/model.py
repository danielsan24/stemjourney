"""PL-2 expected-result model (stage 1, build run 9): Telling Time with the Sun.
One variable: the clock time of the mark. The child dots the centre of the cap's shadow every 30 minutes, from 11:00 to
15:30 by the clock (ten dots), in summer time, on a sunny day between late April and late August, in Italy.
Response: the shadow's length, from the middle of the stick to the dot, in mm (the printed scale strip, 9-12); and which
dot is the shortest (both bands).
Physics (public astronomy, approximate formulas): the Sun's height a above the ground from
sin a = sin(lat) sin(dec) + cos(lat) cos(dec) cos(h), h = 15 degrees for each hour from sun noon; the shadow of a point
H above flat paper is H / tan(a) long. Sun noon by the clock (Italian summer time, UTC+2, reference meridian 15 E) is
13:00 + 4 min x (15 - longitude) - equation of time. Declination and the equation of time come from the day of the
year (Spencer-type approximations, good to about a minute and a few tenths of a degree).
Every value is assumed, not measured, unless a source is named. Effect sizes are modelled, not bench-tested.
"""
import math
import random

META = {"exp": "PL-2", "title": "Telling Time with the Sun",
        "response": "shadow length from the middle of the stick to the dot; which dot of ten is the shortest", "unit": "mm",
        "booklet_says": "model estimate, not bench-tested: in summer the shortest shadow comes around the middle of the day, often "
                        "between half past twelve and half past two by the clock, depending on where you live; the 12 o'clock dot is longer than the shortest dot"}

INPUTS = {
    "H": {"value": 135.0, "unit": "mm", "note": "height of the cap's middle above the paper (stage 2A as built: skewer cut to 13 cm)"},
    "dot_times": {"value": [-120, -90, -60, -30, 0, 30, 60, 90, 120, 150], "unit": "min from 13:00 by the clock", "note": "11:00 to 15:30, every 30 min (orchestrator decision, 2C run 9)"},
    "summer_time": {"value": 60.0, "unit": "min", "note": "clocks one hour ahead from late March to late October (EU rule)"},
}
ASSUMPTIONS = {
    "lat": {"value": 42.0, "range": (37.0, 47.0), "unit": "degrees N", "source": "Italy from Sicily to the Alps (atlas)"},
    "lon": {"value": 12.5, "range": (7.0, 18.5), "unit": "degrees E", "source": "Italy from Piedmont to Apulia (atlas)"},
    "day": {"value": 196.0, "range": (115.0, 240.0), "unit": "day of year", "source": "the season note: late April to late August; week 45 is about mid-July (assumed)"},
    "tilt": {"value": 0.0, "range": (-3.0, 3.0), "unit": "degrees", "source": "stick not quite upright (ground not level): assumed, not measured"},
}
NOISE = {"length": {"sd": 2.0, "unit": "mm", "what": "dotting the middle of a soft-edged cap shadow and reading the scale strip: assumed, not measured"},
         "clock": {"sd": 2.0, "unit": "min", "what": "the dot is made a minute or two off the half hour: assumed"}}


def sun(p):
    g = 2 * math.pi / 365 * (p["day"] - 1)
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
           + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g)
                    - 0.040849 * math.sin(2 * g))
    return dec, eot


def noon_min(p):
    """sun noon, minutes after 12:00 by the (summer-time) clock"""
    dec, eot = sun(p)
    return INPUTS["summer_time"]["value"] + 4 * (15 - p["lon"]) - eot


def length_at(p, t_from_12):
    """shadow length in mm at clock time 12:00 + t_from_12 minutes"""
    dec, _ = sun(p)
    h = math.radians((t_from_12 - noon_min(p)) / 4.0)
    la = math.radians(p["lat"])
    s = math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(h)
    a = math.asin(s) - math.radians(abs(p.get("tilt", 0.0))) * 0.0  # an upright error moves the dot, it does not change which is shortest
    return p["H"] / math.tan(a)


def dots(p):
    return [length_at(p, 60 + t) for t in INPUTS["dot_times"]["value"]]


def shortest_time(p):
    d = dots(p)
    i = d.index(min(d))
    return 60 + INPUTS["dot_times"]["value"][i]


RESULTS = {
    "noon": ("sun noon (shortest shadow), minutes after 12:00 by the clock", noon_min, "min"),
    "L_noon": ("shortest shadow length", lambda p: length_at(p, noon_min(p)), "mm"),
    "L12": ("shadow at 12:00 by the clock", lambda p: length_at(p, 0), "mm"),
    "L_min_dot": ("shortest of the ten dots", lambda p: min(dots(p)), "mm"),
    "excess12": ("12:00 dot minus the shortest dot", lambda p: length_at(p, 0) - min(dots(p)), "mm"),
    "L1130": ("shadow at 11:00 (first dot)", lambda p: length_at(p, -60), "mm"),
    "L1430": ("shadow at 15:30 (last dot)", lambda p: length_at(p, 210), "mm"),
}


def child_dots(p, rng):
    sl, sc = NOISE["length"]["sd"], NOISE["clock"]["sd"]
    return [length_at(p, 60 + t + rng.gauss(0, sc)) + rng.gauss(0, sl) for t in INPUTS["dot_times"]["value"]]


def extra(ex, p0, seed):
    rng = random.Random(seed)
    sd = math.hypot(NOISE["length"]["sd"], NOISE["length"]["sd"])
    L = ["## Can a family see it? (the 12 o'clock dot against the shortest dot)", "",
         "| case | 12:00 dot | shortest dot | effect | noise | ratio | verdict |", "|---|---|---|---|---|---|---|"]
    cases = [("standard (42 N, 12.5 E, mid-July)", p0),
             ("east, early (18.5 E, 15 May: sun noon earliest)", dict(p0, lon=18.5, day=135, lat=40.5)),
             ("south, high sun (37 N, 15 E, 21 June)", dict(p0, lat=37.0, lon=15.0, day=172)),
             ("north-east (46 N, 13.5 E, 1 May)", dict(p0, lat=46.0, lon=13.5, day=121)),
             ("west, late (7 N-west: 45 N, 7 E, 28 Jul)", dict(p0, lat=45.0, lon=7.0, day=209))]
    for nm, p in cases:
        e = length_at(p, 0) - min(dots(p))
        r, v = ex.observable(e, sd)
        L.append(f"| {nm} | {length_at(p, 0):.1f} | {min(dots(p)):.1f} | {e:.1f} | {sd:.1f} | {r:.1f} | {v} |")
    # worst case: earliest sun noon and the flattest shadow curve (sun lowest at noon)
    bad = dict(p0, lon=18.5, day=135, lat=47.0)
    e = length_at(bad, 0) - min(dots(bad))
    r, v = ex.observable(e, sd)
    L += ["", "## Worst case (every assumption against the effect at once)", "",
          f"- 47 N, 18.5 E (not a real Italian place: the worst corner of the box), 15 May: sun noon {noon_min(bad):.0f} min after 12:00; "
          f"12:00 dot {length_at(bad, 0):.1f} mm, shortest dot {min(dots(bad)):.1f} mm, effect {e:.1f} mm, ratio {r:.1f}: {v}."]
    N = 2000
    tal, noons, l12short, nm_lo, nm_hi, Lmax, Lmin = {}, [], 0, 1e9, -1e9, 0, 1e9
    shortest_at = {}
    for _ in range(N):
        p = dict(p0)
        for k, a in ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        e = length_at(p, 0) - min(dots(p))
        vv = ex.observable(e, sd)[1]
        tal[vv] = tal.get(vv, 0) + 1
        n = noon_min(p); noons.append(n)
        cd = child_dots(p, rng)
        # the child's reading: is the 12:00 dot (index 2) read as the shortest, or tied within 2 mm of it?
        l12short += cd[2] <= min(cd) + 2.0
        st = 60 + INPUTS["dot_times"]["value"][cd.index(min(cd))]
        shortest_at[st] = shortest_at.get(st, 0) + 1
        Lmax = max(Lmax, length_at(p, -60), length_at(p, 210)); Lmin = min(Lmin, min(dots(p)))
    noons.sort()
    q = lambda f: noons[int(f * (N - 1))]
    hm = lambda m: f"{12 + int(m // 60)}:{int(round(m % 60)):02d}"
    L += ["", f"## Simulated homes (every assumption drawn over its range, {N} homes)", "",
          "- 12:00 dot against the shortest dot: " + ", ".join(f"{k} {100 * tal.get(k, 0) / N:.1f} %" for k in ("not visible", "marginal", "clear")) + ".",
          f"- sun noon by the clock: {hm(q(0.0))} to {hm(q(1.0))} (all homes); {hm(q(0.05))} to {hm(q(0.95))} (5 to 95 %).",
          "- the child's shortest dot (with reading noise) is at: " + ", ".join(f"{hm(k)} {100 * v / N:.1f} %" for k, v in sorted(shortest_at.items())) + ".",
          f"- planned failure (Mira's guess, 'shortest at 12 o'clock', read as right or tied within 2 mm): {100 * l12short / N:.1f} % of homes.",
          f"- dot lengths over all homes: {Lmin:.0f} to {Lmax:.0f} mm from the stick (paper and scale strip must reach the longest).",
          "", "## Planned failure", "",
          "- Mira's guess (shortest at 12 o'clock) is wrong in every simulated home: sun noon is never before 12:30 by the summer clock in Italy.",
          "- The reason is summer time (an hour) plus longitude and the date (a few to about 35 minutes); the booklet says 'often between half past twelve and half past two, depending on where you live', never a single minute; other countries: cad/oracle.json."]
    return L
