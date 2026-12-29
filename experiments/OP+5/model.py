#!/usr/bin/env python3
"""OP+5 expected result: what an eye sees through the slits of the spinning drum, and in how many homes it works.

The child reads no number, so tools/expect.py is not used; this file writes expected.md itself.
Run: .venv/bin/python experiments/OP+5/model.py        (sizes: cad/op_plus_5.py, whose assembly_checks compare them with INPUTS)

1. view(): rays from the eye through the near slits to the paper on the far wall, stepped through one picture's time, seen from above.
   Gives how narrow a drawing looks, how sharp it is, how bright it is and how many stand side by side.
2. slope(): the same from the side: from which heights the whole drawing is visible, and whether the hub is in the way.
3. spin(): friction on the pin slows the drum: how long one push lasts.
4. homes(): everything uncertain varied at once.
Every assumption is marked; none is measured.
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = {   # mm; compared with the CAD
    "n": 12, "slit": 4.0, "r_in": 44.2, "wall": 1.6, "floor": 1.6, "pic_h": 24.0, "slit_z0": 29.0, "slit_z1": 63.0,
    "hub_top": 16.0, "hub_r": 8.2, "height": 69.0, "pitch": 23.0, "ball_w": 14.0, "ball_h": 8.0, "ball_low": 5.5, "ball_high": 18.5,
}
DRUM_G, DRUM_I = 49.8, 8.39e-5        # g, kg m2 about the axle, from the CAD (cad/assembly_checks.json); the CAD sets them again (set_mass)
RANGES = {
    "eye": (200.0, 400.0, "mm, eye to the drum's near side: the card says 'about 30 cm'"),
    "push": (0.8, 2.5, "turns a second right after a push: a finger that sweeps along the rim at 23 to 72 cm a second; assumed"),
    "gap": (0.7, 1.8, "s from one push to the next while somebody keeps the drum going; assumed"),
    "mu": (0.15, 0.45, "friction, plastic on plastic; assumed"),
    "r_rub": (0.4, 1.6, "mm, how far from the middle the drum rubs: it hangs on the pin's small tip (about 0.3 to 1.1) and leans on its side (about 0.1 to 0.5); assumed"),
    "f_min": (5.0, 9.0, "pictures a second from which a child sees one moving thing instead of a row of stills; assumed"),
    "f_max": (30.0, 60.0, "pictures a second above which the pictures melt together; assumed"),
    "c_min": (0.08, 0.20, "contrast a child needs to notice the drawing; assumed"),
    "light": (0.3, 1.5, "light on the paper inside against light on the drum's outside; assumed"),
    "pupil": (2.5, 5.0, "mm; assumed"),
    "head": (0.6, 2.0, "degrees, how far a child's eyes stay off the best height after finding it with the drum still; assumed"),
    "scale": (0.95, 1.02, "size of the home-made strip against the drawn one; assumed"),
    "paper": (0.7, 0.85, "share of light that paper sends back; assumed"),
    "ink": (0.05, 0.35, "the same for the coloured ball; assumed"),
}
DARK, ANY = (0.04, 0.15), (0.04, 0.80)          # share of light the drum's outside sends back: black, dark blue ... / any filament


def ray(px, py, ang, r):
    """near and far crossing (angle on the circle) of a ray from (px, py) in direction ang with a circle of radius r"""
    dx, dy = math.cos(ang), math.sin(ang)
    b = px * dx + py * dy
    q = b * b - (px * px + py * py - r * r)
    if q <= 0:
        return None
    s = math.sqrt(q)
    return [math.atan2(py + t * dy, px + t * dx) for t in (-b - s, -b + s)]


def view(eye, p=INPUTS, pupil=3.5, steps=240, da=0.0006):
    """one picture's time, from above. For every viewing direction: when the slit is open and which spot of paper is seen then."""
    n, ri, ro = p["n"], p["r_in"], p["r_in"] + p["wall"]
    pa = 2 * math.pi / n
    half_slit = p["slit"] / ro / 2
    y0 = -(ro + eye)
    wid = math.asin(ri / -y0) * 0.92
    out = []
    k = int(wid / da)
    for i in range(-k, k + 1):
        a = math.pi / 2 + i * da
        spots = []
        for j in (-0.4, -0.2, 0.0, 0.2, 0.4):           # points of the pupil; the eye is focused on the far wall
            far = ray(0, y0, a, ri)[1]
            fx, fy = ri * math.cos(far), ri * math.sin(far)
            px = j * pupil
            aa = math.atan2(fy - y0, fx - px)
            near = ray(px, y0, aa, ro)[0]
            for t in range(steps):
                turn = pa * t / steps
                q = (near - turn + pa / 2) % pa - pa / 2
                if abs(q) < half_slit:
                    # position on the strip in mm, counted in pictures from the slit that is open: unwrap to the drum
                    slit_no = round((near - turn - q) / pa)
                    spots.append(((far - turn) * ri, slit_no))
        if not spots:
            continue
        m = sum(s for s, _ in spots) / len(spots)
        # one direction can see through two neighbouring slits within the time only at the edges; the spread is then large
        sd = math.sqrt(sum((s - m) ** 2 for s, _ in spots) / len(spots))
        out.append((i * da, m, sd, len(spots) / (5 * steps)))
    return out


def seen(eye, p=INPUTS, pupil=3.5):
    """dict: how wide a drawing looks (1 = true), blur on the paper (mm, full width), share of time open, drawings side by side"""
    v = view(eye, p, pupil)
    ro = p["r_in"] + p["wall"]
    mid = [x for x in v if abs(x[0]) < 0.6 * p["pitch"] / (eye + 2 * ro) and x[2] < 0.25 * p["pitch"]]
    # slope of strip position over viewing direction, inside one sweep (between neighbours that did not jump)
    sl = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(mid, mid[1:]) if abs(b[1] - a[1]) < 2]
    sl = sorted(sl)[len(sl) // 2]
    true = eye + 2 * ro                                  # mm of far wall for each radian when nothing turns
    narrow = abs(true / sl)
    blur = sorted(x[2] for x in mid)[len(mid) // 2] * math.sqrt(12)
    share = sum(x[3] for x in mid) / len(mid)
    wide = 2 * math.asin(p["r_in"] / (eye + ro)) * 0.8       # the middle 80 % of the drum's width
    return {"narrow": narrow, "blur": blur, "open": share, "side_by_side": wide * true / (p["pitch"] * narrow)}


def slope(eye, p=INPUTS):
    """heights (mm above the drum's floor plate) of an eye that sees the ball's whole travel, over 100 mm steps of nothing else.
    returns (lowest, highest, lowest angle, highest angle in degrees); the hub's top limits the highest one"""
    ro = p["r_in"] + p["wall"]
    near, far, mid = eye, eye + ro + p["r_in"], eye + ro
    z0 = p["floor"] + p["ball_low"] - p["ball_h"] / 2
    z1 = p["floor"] + p["ball_high"] + p["ball_h"] / 2
    # ray through (near, zs) and (far, z): eye height h = z + (zs - z) * far / (far - near)
    k = far / (far - near)
    lo = z0 + (p["slit_z0"] - z0) * k                     # the lowest drawing point needs a ray over the slit's lower end
    hi = z1 + (p["slit_z1"] - z1) * k                     # the highest one a ray under the upper end
    hub = []                                              # lowest eye that sees the ball's lowest point over the hub's far edge
    for x in (mid - p["hub_r"], mid + p["hub_r"]):
        hub.append(z0 + (p["hub_top"] - z0) * far / (far - x))
    lo = max([lo] + hub)
    a = lambda h: math.degrees(math.atan2(h - (p["floor"] + 13), far))
    return lo, hi, a(lo), a(hi)


def spin(turns, f_stop, n, mu, r_rub, grams=None, inertia=None):
    """seconds until the drum has slowed from `turns` a second to f_stop pictures a second (steady rubbing)"""
    torque = mu * (grams or DRUM_G) / 1000 * 9.81 * r_rub / 1000
    return max(0.0, 2 * math.pi * (turns - f_stop / n) * (inertia or DRUM_I) / torque)


WAYS = {
    "this card: 12 slits of 4 mm, dark filament": {},
    "the same, but without finding the height first": {"head": (1.0, 5.0)},
    "the same, one push and look": {"keep": False},
    "a drum that rests on a collar round a skewer (prepared plan), kept going": {"r_rub": (3.0, 6.0)},
    "the same drum in any colour": {"outside": ANY},
    "the same drum in white": {"outside": (0.65, 0.80)},
    "a light drum, its outside coloured black with a felt pen": {"outside": (0.05, 0.25)},
    "slits of 3 mm, any colour": {"outside": ANY, "slit": 3.0},
    "slits of 2 mm, dark": {"slit": 2.0},
    "slits of 7 mm, dark": {"slit": 7.0},
    "6 slits and 6 pictures, dark": {"n": 6},
}


def table(p):
    es = [200, 250, 300, 350, 400]
    return es, [seen(e, p) for e in es], [slope(e, p) for e in es]


def lerp(es, vals, e):
    i = min(max(int((e - es[0]) // 50), 0), len(es) - 2)
    f = (e - es[i]) / 50
    return vals[i] * (1 - f) + vals[i + 1] * f


def homes(outside=DARK, slit=None, n=None, count=4000, seed=5, keep=True, **fix):
    rnd = random.Random(seed)
    p = dict(INPUTS)
    p["slit"] = slit or p["slit"]
    if n:
        p["n"], p["pitch"] = n, p["pitch"] * p["n"] / n
    es, S, L = table(p)
    ok, why, alone, rate = 0, {}, [], []
    for _ in range(count):
        x = {k: rnd.uniform(*(fix.get(k) or v[:2])) for k, v in RANGES.items()}
        out = rnd.uniform(*outside)
        s = {k: lerp(es, [q[k] for q in S], x["eye"]) for k in S[0]}
        # contrast of the ball against the paper, both seen through the grey veil of the drum's outside
        pic = s["open"] * x["light"]
        veil = (1 - s["open"]) * out
        c = pic * (x["paper"] - x["ink"]) / (pic * x["paper"] + veil)
        blur = s["blur"] + 0.4 * (x["pupil"] - 3.5)
        c *= min(1.0, p["ball_w"] / math.hypot(p["ball_w"], blur) if blur < p["ball_w"] else p["ball_w"] / blur / 1.5)
        lo, hi = lerp(es, [q[2] for q in L], x["eye"]), lerp(es, [q[3] for q in L], x["eye"])
        good = []
        tries = 3 if keep else 1                         # keep: three goes of six pushes each; else one push and look
        for _ in range(tries):
            t = -0.8                                     # s before the eye has settled
            for _ in range(6 if keep else 1):
                v = max(0.2, min(4.0, x["push"] * rnd.gauss(1, 0.2)))
                rate.append(v * p["n"])
                low = spin(v, x["f_min"], p["n"], x["mu"], x["r_rub"])        # s until it gets jumpy
                fast = spin(v, x["f_max"], p["n"], x["mu"], x["r_rub"])       # s while it is still too fast
                stay = min(low, x["gap"]) if keep else low
                t += max(0.0, min(stay, 60.0) - fast)
            good.append(t / (6 * x["gap"] - 0.8) if keep else t)
            alone.append(low)
        long = max(good)                                 # keep: share of the go in which the pictures run; else seconds
        steps = abs(1 - x["scale"]) * p["pitch"]         # creep of the drawings, mm a picture
        bad = ("too grey" if c < x["c_min"] else "too slow or too short" if long < (0.7 if keep else 1.5) else
               "cannot find the height" if abs(rnd.gauss(0, x["head"])) > (hi - lo) / 2 else "drawings creep" if steps > 2.5 else "")
        if bad:
            why[bad] = why.get(bad, 0) + 1
        else:
            ok += 1
    q = lambda a: [round(sorted(a)[int(len(a) * f)], 1) for f in (0.05, 0.5, 0.95)]
    return {"works": ok / count, "why_not": {k: round(v / count, 3) for k, v in sorted(why.items(), key=lambda z: -z[1])},
            "one_push_seconds": q(alone), "pictures_a_second": q(rate)}


def over_the_top(count=4000, seed=6):
    """looking over the rim: smear on the paper (mm) while the eye gathers one picture. Share of homes where it is 5 mm or more."""
    rnd = random.Random(seed)
    sm = []
    for _ in range(count):
        v = rnd.uniform(*RANGES["push"][:2]) * INPUTS["n"] * INPUTS["pitch"]
        sm.append(v * rnd.uniform(0.04, 0.10) * (1 - rnd.uniform(0.0, 0.7)))      # s the eye gathers light for; share the eye follows: assumed
    sm.sort()
    return {"smear_mm": [round(sm[int(count * f)], 1) for f in (0.05, 0.5, 0.95)], "smeared": sum(s >= 5 for s in sm) / count}


def coast(turns=1.5, count=4000, seed=7):
    """seconds from a brisk push (1.5 turns a second) until the drum stands still, 5 / 50 / 95 % of homes, and the share of 3 s or more"""
    rnd = random.Random(seed)
    t = sorted(spin(turns, 0.0, INPUTS["n"], rnd.uniform(*RANGES["mu"][:2]), rnd.uniform(*RANGES["r_rub"][:2])) for _ in range(count))
    return {"s": [round(t[int(count * f)], 1) for f in (0.05, 0.5, 0.95)], "three": sum(x >= 3 for x in t) / count}


def set_mass(grams, inertia):
    global DRUM_G, DRUM_I
    DRUM_G, DRUM_I = grams, inertia


CHECKS = {
    "lamp only outside the drum (light 0.15 to 0.3)": {"light": (0.15, 0.3)},
    "very gentle pushes, 0.4 to 0.8 turns a second": {"push": (0.4, 0.8)},
    "a rough pin (rubs 1.6 to 3 mm from the middle)": {"r_rub": (1.6, 3.0)},
    "a child who needs 9 to 12 pictures a second": {"f_min": (9.0, 12.0)},
    "strip printed at 90 to 94 %": {"scale": (0.90, 0.94)},
}

def report(path=None):
    """runs everything once, writes expected.md and returns the numbers for oracle.json"""
    pc = lambda x: round(100 * x)
    H = {k: homes(**w) for k, w in WAYS.items()}
    C = {k: homes(**w) for k, w in CHECKS.items()}
    top = over_the_top()
    es, S, L = table(INPUTS)
    card = next(iter(H.values()))
    i = es.index(300)
    lo, hi = L[i][0] - INPUTS["height"], L[i][1] - INPUTS["height"]
    o = {"homes_works_pct": pc(card["works"]), "homes_why_not": card["why_not"], "homes_smear_over_the_top_pct": pc(top["smeared"]),
         "smear_over_the_top_mm_5_50_95": top["smear_mm"], "sharpness_through_slit_mm": round(S[i]["blur"], 1),
         "looks_narrower_share": round(S[i]["narrow"], 2), "balls_side_by_side": round(S[i]["side_by_side"], 1), "slit_open_share_pct": pc(S[i]["open"]),
         "pictures_per_turn": INPUTS["n"], "pictures_a_second_5_50_95": card["pictures_a_second"], "one_push_seconds_5_50_95": card["one_push_seconds"],
         "brisk_push_until_still_s_5_50_95": coast()["s"], "brisk_push_3_s_or_more_pct": pc(coast()["three"]),
         "eye_angle_down_deg": [round(L[i][2], 1), round(L[i][3], 1)], "eye_above_rim_mm": [round(lo), round((lo + hi) / 2), round(hi)],
         "homes_works_pct_other_arrangements": {k: pc(v["works"]) for k, v in list(H.items())[1:]},
         "homes_works_pct_checks": {k: pc(v["works"]) for k, v in C.items()}}
    if path:
        t = ["# OP+5: expected result (model estimate, not a bench test)", "",
             "Written by `cad/op_plus_5.py` from `model.py` (4000 simulated homes for each line). Only a human with printed parts can confirm it.", "",
             "**What the card tells the family to expect:** over the rim the balls are a smear; through the slits they stand still in a row and go up and down.", "",
             "## Through the slits, eye 20, 30 and 40 cm away", "| eye | drawings look this wide | sharp to | slit open | drawings side by side | look down by |", "|---|---|---|---|---|---|"]
        for e in (200, 300, 400):
            j = es.index(e)
            t.append(f"| {e} mm | {S[j]['narrow']:.2f} of the drawing | {S[j]['blur']:.1f} mm | {pc(S[j]['open'])} % | {S[j]['side_by_side']:.0f} | {L[j][2]:.0f} to {L[j][3]:.0f}° |")
        t += ["", f"Over the rim the paper smears over {top['smear_mm'][0]}, {top['smear_mm'][1]}, {top['smear_mm'][2]} mm (5, 50, 95 % of homes); one box is {INPUTS['pitch']:.0f} mm.", "",
              "## Homes in which the balls clearly go up and down", "| arrangement | works in | why not |", "|---|---|---|"]
        for k, v in list(H.items()) + [("check: " + k, v) for k, v in C.items()]:
            t.append(f"| {k} | {pc(v['works'])} % | " + ", ".join(f"{a} {pc(b)} %" for a, b in v["why_not"].items()) + " |")
        t += ["", f"One push alone lasts {card['one_push_seconds'][0]}, {card['one_push_seconds'][1]}, {card['one_push_seconds'][2]} s (5, 50, 95 %) before the motion gets jumpy, so somebody keeps the drum going.",
              "", "\"Works\" means: contrast above what a child needs, the pictures run for 70 % of one of three goes (six pushes each), the ball's whole travel is in view, the drawings creep less than 2.5 mm a picture.", "",
              "## Assumptions (none measured)", "| what | low | high | note |", "|---|---|---|---|"]
        t += [f"| {k} | {v[0]} | {v[1]} | {v[2]} |" for k, v in RANGES.items()]
        t += [f"| outside | {DARK[0]} | {DARK[1]} | share of light a dark drum sends back; any filament: up to {ANY[1]} |"]
        open(path, "w", encoding="utf-8").write("\n".join(t) + "\n")
    return o


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=1))
