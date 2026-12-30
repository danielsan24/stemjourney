#!/usr/bin/env python3
"""AC+2 Two Sizes of Whistle: expected-result model.  .venv/bin/python tools/expect.py AC+2

A printed whistle is a tube with one closed end. Breath goes through a straw, a small square hole (the breath limiter) and a flat
slot; the flat jet crosses the window and meets the edge. The air in the tube swings at its own rate: a quarter wave, made a little
longer by the air in the window. The small whistle has every inside length at 3/4 of the big one; only the straw's hole is the same.

Chain: mouth pressure -> losses in straw, limiter and slot -> jet speed U -> reduced jet speed theta = U / (f x window length).
The real note sounds while theta is between two limits; below it is only air, above it the note jumps up (a squeak).
Everything is a model estimate; no whistle has been made.
"""
import math
import random

META = {"exp": "AC+2", "title": "Two Sizes of Whistle", "response": "note of the big and of the small whistle", "unit": "Hz",
        "booklet_says": "grown-up only: the small whistle plays higher, about 1.33 times the number of the big one (a clear step up by ear)."}

INPUTS = {
    "H": {"value": 10.0, "unit": "mm", "note": "inside height: width of slot, window and tube, big whistle (CAD)"},
    "h": {"value": 1.1, "unit": "mm", "note": "slot gap, big whistle (CAD)"},
    "W": {"value": 4.4, "unit": "mm", "note": "window, from the slot's end to the edge, big whistle (CAD)"},
    "D": {"value": 12.0, "unit": "mm", "note": "tube depth, big whistle (CAD)"},
    "L": {"value": 100.0, "unit": "mm", "note": "tube length from the slot's end to the closed end, big whistle (CAD)"},
    "Lw": {"value": 10.0, "unit": "mm", "note": "slot length, big whistle (CAD)"},
    "lim": {"value": 2.6, "unit": "mm", "note": "side of the square limiter hole, big whistle (CAD); 0 = no limiter"},
    "scale": {"value": 0.75, "unit": "", "note": "small whistle / big whistle, every inside length (CAD)"},
}

_A = "assumed, not measured"
ASSUMPTIONS = {
    "mouth_pa": {"value": 1500.0, "range": (600.0, 3500.0), "unit": "Pa", "source": f"a gentle, steady blow through a straw (6 to 35 cm of water); {_A}"},
    "straw_id": {"value": 5.5, "range": (4.0, 7.5), "unit": "mm", "source": f"inside of a drinking straw 5 to 8 mm wide; {_A}"},
    "leak_mm2": {"value": 1.5, "range": (0.0, 5.0), "unit": "mm2", "source": f"gap round the straw in its hole (0.2 x its radius squared in the peak, CAD, less when it is squeezed); {_A}"},
    "cd": {"value": 0.68, "range": (0.6, 0.8), "unit": "", "source": f"flow number of the short square limiter hole; {_A}"},
    "slot_err": {"value": 0.0, "range": (-0.15, 0.20), "unit": "mm", "source": "how much too narrow the printer makes gaps; the project's fit rule is 0.15 mm (GUIDANCE 5.3), a little more here"},
    "end_corr": {"value": 0.85, "range": (0.65, 1.05), "unit": "", "source": f"air that swings in and outside the window, share of two flanged ends; {_A}"},
    "pull": {"value": 0.03, "range": (0.0, 0.06), "unit": "", "source": f"how far blowing harder pulls the note up, per e-fold of jet speed; {_A}"},
    "theta_lo": {"value": 3.5, "range": (2.5, 5.0), "unit": "", "source": f"least reduced jet speed for a steady note; {_A}"},
    "theta_hi": {"value": 11.0, "range": (9.0, 14.0), "unit": "", "source": f"reduced jet speed where the note jumps up; {_A}"},
    "eff": {"value": 0.01, "range": (0.003, 0.02), "unit": "", "source": f"share of the jet's power that becomes sound; {_A}"},
    "room_c": {"value": 21.0, "range": (16.0, 27.0), "unit": "C", "source": "room and breath in the tube"},
}

NOISE = {"app": {"sd": 0.01, "unit": "of the reading", "what": "reading a peak from a phone's sound app"},
         "ear": {"sd": 1.0, "unit": "semitone", "what": "an untrained ear telling which of two notes is higher (assumed)"}}

RHO, NU = 1.19, 1.5e-5
CD_LEAK = 0.65
STRAW_L = 0.20
SOUND_AT = 0.30          # m, window to the blower's own ear, 20 cm straw


def nominal():
    return {**{k: v["value"] for k, v in INPUTS.items()}, **{k: v["value"] for k, v in ASSUMPTIONS.items()}}


def rate(p, s=1.0):
    """own rate of the air in the tube, Hz: cot(kL) = k dL, dL = mass of the air in the window seen by the tube"""
    H, D, L, W = p["H"] * s, p["D"] * s, p["L"] * s, p["W"] * s - p["slot_err"]
    Sm = W * H
    dL = H * D * p["end_corr"] * 2 * 0.85 * math.sqrt(Sm / math.pi) / Sm
    lo, hi = 1e-9, math.pi / 2 / L * (1 - 1e-9)
    for _ in range(50):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if math.cos(k * L) > k * dL * math.sin(k * L) else (lo, k)
    return k * 1000 * (331.3 + 0.606 * p["room_c"]) / (2 * math.pi)


def jet(p, s=1.0, pa=None):
    """(jet speed m/s, flow l/s) for a mouth pressure"""
    pa = p["mouth_pa"] if pa is None else pa
    H, h, Lw = p["H"] * s, p["h"] * s - p["slot_err"], p["Lw"] * s
    lim = max(p["lim"] * s - p["slot_err"], 0.3) if p["lim"] else 0
    As = math.pi * (p["straw_id"] / 2) ** 2 * 1e-6
    Dh = 2 * H * h / (H + h) * 1e-3
    lo, hi = 0.0, 200.0
    for _ in range(45):
        U = (lo + hi) / 2
        Q = U * H * h * 1e-6
        Re = max(U * Dh / NU, 1.0)
        fr = 96 / Re if Re < 1500 else max(96 / Re, 0.3164 / Re ** 0.25)
        up = 0.5 * RHO * U * U * (1.2 + fr * Lw * 1e-3 / Dh)
        if lim:
            up += 0.5 * RHO * (Q / (p["cd"] * lim * lim * 1e-6)) ** 2
        Qs = Q + CD_LEAK * p["leak_mm2"] * 1e-6 * math.sqrt(2 * up / RHO)
        if up + 0.5 * RHO * (Qs / As) ** 2 * (1.5 + 0.035 * STRAW_L / (p["straw_id"] * 1e-3)) < pa:
            lo = U
        else:
            hi = U
    return U, Q * 1000


def theta(p, s=1.0, pa=None):
    return jet(p, s, pa)[0] / (rate(p, s) * (p["W"] * s - p["slot_err"]) * 1e-3)


def note(p, s=1.0, pa=None):
    """(state, Hz): 'air', 'note' or 'squeak'"""
    th = theta(p, s, pa)
    f = rate(p, s) * (1 + p["pull"] * math.log(max(th, 0.1) / 6.0))
    return ("air", 0.0) if th < p["theta_lo"] else ("squeak", 3 * f) if th > p["theta_hi"] else ("note", f)


def loud(p, s=1.0, pa=None, r=SOUND_AT):
    """dB at r metres, no room echo"""
    U, Q = jet(p, s, pa)
    return 10 * math.log10(p["eff"] * 0.5 * RHO * U * U * Q / 1000 / 1e-12) - 10 * math.log10(4 * math.pi * r * r)


def hz(p, s):
    return rate(p, s) * (1 + p["pull"] * math.log(theta(p, s) / 6.0))


def weakest(p, s):
    """mouth pressure where the note starts, Pa"""
    return _solve(p, s, p["theta_lo"])


def strongest(p, s):
    return _solve(p, s, p["theta_hi"])


def _solve(p, s, th):
    lo, hi = 10.0, 60000.0
    for _ in range(30):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if theta(p, s, m) < th else (lo, m)
    return m


RESULTS = {
    "big_hz": ("big whistle", lambda p: hz(p, 1.0), "Hz"),
    "small_hz": ("small whistle", lambda p: hz(p, p["scale"]), "Hz"),
    "ratio": ("small / big", lambda p: hz(p, p["scale"]) / hz(p, 1.0), "times"),
    "flow": ("breath for the big whistle", lambda p: jet(p)[1], "l/s"),
    "loud_gentle": ("big whistle, gentle blow, at the blower's own ear (30 cm)", lambda p: loud(p), "dB"),
    "loud_hard": ("big whistle, as hard as a child can (8000 Pa), 30 cm", lambda p: loud(p, 1.0, 8000.0), "dB"),
}


def draws(n=1000, seed=20261126, **ch):
    r = random.Random(seed)
    base = {k: v["value"] for k, v in INPUTS.items()}
    out = []
    for _ in range(n):
        p = dict(base)
        for k, v in ASSUMPTIONS.items():
            lo, hi = v["range"]
            p[k] = math.exp(r.uniform(math.log(lo), math.log(hi))) if k in ("mouth_pa", "eff") else r.uniform(lo, hi)
        out.append({**p, **ch})
    return out


def play(p, r, sd=0.25):
    """one home as the card says it: find the note on the big whistle (a little harder when it is only air, softer when it squeaks, at most
    5 puffs), then three puffs on each whistle with the same breath, each puff off by sd (log). Returns puffs and the three notes of each."""
    pa, n = p["mouth_pa"], 0
    for n in range(1, 6):
        st, _ = note(p, 1.0, pa)
        if st == "note":
            break
        pa *= 1.5 if st == "air" else 1 / 1.5
    big = [note(p, 1.0, pa * math.exp(r.gauss(0, sd))) for _ in range(3)]
    small = [note(p, p["scale"], pa * math.exp(r.gauss(0, sd))) for _ in range(3)]
    return n, big, small


def homes(D, seed=7):
    r = random.Random(seed)
    first = ok = pred = 0
    for p in D:
        n, b, s = play(p, r)
        gb, gs = [f for st, f in b if st == "note"], [f for st, f in s if st == "note"]
        first += n == 1
        if len(gb) >= 2 and len(gs) >= 2:
            q = (sum(gs) / len(gs)) / (sum(gb) / len(gb))
            ok += q >= 1.12                                      # two semitones: clear by ear
            q *= (1 + r.gauss(0, 0.01)) / (1 + r.gauss(0, 0.01))
            pred += abs(q * p["scale"] - 1) <= 0.05
    N = len(D)
    lh = sorted(loud(p, 1.0, 8000.0) for p in D)
    return {"works": ok / N, "first_puff": first / N, "rule_5pc": pred / N, "loud_med": lh[N // 2], "loud_p95": lh[int(0.95 * N)]}


ARR = [("short, wide whistle about as in the prepared spec (tube 22 × 14 mm, slot 15 × 1.2 mm), no limiter", dict(H=15.0, h=1.2, W=5.0, D=14.0, L=22.0, lim=0)),
       ("long tube of this card, no limiter", dict(lim=0)),
       ("**this card: long tube with the 2.6 mm limiter**", {})]


def extra(ex, p0, seed):
    pc = lambda v: f"{100 * v:.0f} %"
    L = ["## The same test in many homes",
         "1000 simulated homes, every assumption drawn over its range at once. The child looks for the note on the big whistle (at most 5 puffs), then blows each whistle three "
         "times, every puff a little different (25 %). \"Works\" = both whistles give their real note at least 2 times of 3 and the small one is at least two semitones higher.", "",
         "| arrangement | works in | note on the first puff | small / big within 5 % of 4/3 | blown as hard as a child can, 30 cm: middle / 95 % of homes |", "|---|---|---|---|---|"]
    for nm, ch in ARR + [("the same, limiter 2.0 mm", dict(lim=2.0)), ("the same, limiter 3.2 mm", dict(lim=3.2)), ("the same, window 3.6 mm", dict(W=3.6)),
                         ("the same, window 5.2 mm", dict(W=5.2)), ("the same, a very leaky straw (8 mm2)", dict(leak_mm2=8.0))]:
        r = homes(draws(1000, seed, **ch))
        L.append(f"| {nm} | {pc(r['works'])} | {pc(r['first_puff'])} | {pc(r['rule_5pc'])} | {r['loud_med']:.0f} / {r['loud_p95']:.0f} dB |")
    s = p0["scale"]
    L += ["", "## Breath that gives the real note (nominal)", "| whistle | from | up to |", "|---|---|---|"]
    for nm, k in (("big", 1.0), ("small", s)):
        L.append(f"| {nm} | {weakest(p0, k) / 1000:.1f} kPa | {strongest(p0, k) / 1000:.1f} kPa |")
    L += ["", "Every inside length is scaled, so both whistles want nearly the same breath.",
          f"One puff of 2 seconds takes about {2 * jet(p0)[1]:.1f} litres on the big whistle and {2 * jet(p0, s)[1]:.1f} on the small one."]
    return L


def oracle():
    p = nominal()
    s = p["scale"]
    r = homes(draws())
    return {"big_hz": round(hz(p, 1.0)), "small_hz": round(hz(p, s)), "ratio": round(hz(p, s) / hz(p, 1.0), 2),
            "db_gentle": round(loud(p)), "db_hard": round(loud(p, 1.0, 8000.0)), "db_hard_p95": round(r["loud_p95"]),
            "db_gentle_1m": round(loud(p, r=1.0)), "db_hard_1m": round(loud(p, 1.0, 8000.0, 1.0)), "db_hard_5cm": round(loud(p, 1.0, 8000.0, 0.05)),
            "puff_litres_big": round(2 * jet(p)[1], 2), "puff_litres_small": round(2 * jet(p, s)[1], 2),
            "homes_percent": {k: round(100 * r[k]) for k in ("works", "first_puff", "rule_5pc")}}
