"""AC+3 expected-result model: how many whispered words come through a string telephone (card).
Read by tools/expect.py; the CAD (cad/ac_plus_3.py) checks that the sizes below are its own.

The chain: whisper in the talking cup -> its floor moves -> a back-and-forth tug runs along the string -> the listening cup's floor
moves -> air in the cup and at the ear. Worked out for 15 third-octave bands, 250 to 6300 Hz.
  floor():   the round floor as a bending plate (ring elements from the middle to the wall, with the thick middle that holds the knot), held at
             the edge by the bending stiffness of the wall. Gives how the middle and the air move for a push at the middle or a pressure.
  string():  a lossy line; the knot is a soft spring at each end. Two things make a floppy string bad, and both are ASSUMED: with
             nearly no pull its twisted fibres and its knot sit loosely (soft and lossy), and it lies on the floor for part of its length.
  words():   speech above the ear's noise, band by band -> share of whispered everyday words understood -> a score out of 5.
The whisper is not a given number: the children set it with the TIGHT string (louder in small steps until 4 or 5 of 5 words come through)
and then keep it (whisper_err: how well they keep it). The whisper that goes through the air is added in every state, so a home where
the child simply hears the whisper across the room counts as a failure. Nothing here is measured. SI units inside; mm and g in INPUTS.
"""
import functools
import math

import numpy as np

RHO_AIR, C_AIR = 1.2, 343.0
BANDS = np.array([250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300], float)
SUB = (0.92, 1.0, 1.09)                     # three tones per band, so that one sharp peak does not decide a band
FREQ = np.concatenate([BANDS * s for s in SUB])
IMPORT = np.array([1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 11, 9, 7, 5, 4], float)
IMPORT /= IMPORT.sum()                      # weight of a band for understanding words; assumed shape, most around 2 kHz
WHISPER = np.array([-6, -5, -4, -2, -1, 0, 1, 1, 1, 0, 0, -1, -2, -4, -6], float)
WHISPER -= 10 * np.log10(np.sum(10 ** (WHISPER / 10)))   # shape of a whisper, dB, sums to 0 dB; assumed
ROOM = np.array([4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -7, -8, -10, -12], float)
ROOM -= 10 * np.log10(np.sum(10 ** (ROOM / 10)))         # shape of the noise of a quiet home; assumed
WORDS = 5
SMALL_ROOM_M = 3.0                          # m of string in a small room
STRONG = dict(t_thin=1.2, boss_t=2.4)       # mm, the spare thin cup (CAD: FLOOR_STRONG, BOSS_STRONG)
FLOPPY_M = 3.5                              # m between the cups with the 4 m string floppy

META = {
    "exp": "AC+3", "title": "The String Telephone",
    "response": "whispered words understood out of 5, string tight and string floppy",
    "unit": "words of 5",
    "booklet_says": "grown-up only: with a tight string 4 or 5 of the 5 whispered words come through, with a floppy string 0 or 1.",
}

INPUTS = {
    "a_mm": {"value": 28.4, "unit": "mm", "note": "inner radius of a cup (CAD: CUP_D / 2 - WALL)"},
    "wall_mm": {"value": 1.6, "unit": "mm", "note": "wall of a cup (CAD)"},
    "depth_mm": {"value": 30.0, "unit": "mm", "note": "height of a cup (CAD)"},
    "t_thin": {"value": 0.8, "unit": "mm", "note": "floor of a thin cup (CAD)"},
    "t_thick": {"value": 3.0, "unit": "mm", "note": "floor of the thick cup (CAD)"},
    "hole_mm2": {"value": 63.0, "unit": "mm2", "note": "round hole and open slot in the floor (CAD)"},
    "boss_r": {"value": 5.0, "unit": "mm", "note": "radius of the thick middle that holds the knot (CAD)"},
    "boss_t": {"value": 2.0, "unit": "mm", "note": "height of the middle above the outside face, thin cup (CAD)"},
    "length_m": {"value": 4.0, "unit": "m", "note": "string from cup to cup"},
}

ASSUMPTIONS = {
    "e_gpa": {"value": 3.0, "range": (2.2, 3.6), "unit": "GPa", "source": "stiffness of printed PLA; assumed, not measured"},
    "eta_floor": {"value": 0.08, "range": (0.03, 0.2), "unit": "", "source": "loss of a floor held in a hand; assumed, not measured"},
    "slot_soft": {"value": 0.8, "range": (0.6, 1.0), "unit": "", "source": "stiffness left in the floor with the slot and the hole in it; assumed"},
    "g_per_m": {"value": 1.2, "range": (0.6, 2.0), "unit": "g/m", "source": "kitchen string 1 to 1.5 mm; assumed, not measured"},
    "c_string": {"value": 1200.0, "range": (600.0, 2000.0), "unit": "m/s", "source": "speed of a tug along tight twisted string; assumed, not measured"},
    "eta_string": {"value": 0.05, "range": (0.02, 0.10), "unit": "", "source": "loss of a tight twisted string; assumed, not measured"},
    "k_knot": {"value": 40.0, "range": (10.0, 150.0), "unit": "N/mm", "source": "stiffness of a knot pulled tight on the floor; assumed, not measured"},
    "pull_n": {"value": 1.5, "range": (0.7, 4.0), "unit": "N", "source": "pull when two children sit with a straight string; assumed"},
    "t0_n": {"value": 0.4, "range": (0.1, 1.0), "unit": "N", "source": "pull at which the fibres and the knot have half their stiffness; assumed"},
    "whisper_err": {"value": 0.0, "range": (-3.0, 3.0), "unit": "dB", "source": "how well a child repeats the whisper that was set with the tight string; assumed"},
    "cup_gain": {"value": 30.0, "range": (24.0, 36.0), "unit": "dB", "source": "mouth 2 to 4 cm from the floor of a cup instead of 1 m away; assumed"},
    "leak_db": {"value": 5.0, "range": (1.0, 12.0), "unit": "dB", "source": "sound lost where the rim does not seal round the ear; assumed"},
    "room_db": {"value": 34.0, "range": (26.0, 42.0), "unit": "dB", "source": "noise of a quiet room; assumed"},
    "shut_db": {"value": 12.0, "range": (6.0, 20.0), "unit": "dB", "source": "how much the cup on one ear and the hand on the other keep out; assumed"},
    "air_drop": {"value": 8.0, "range": (5.0, 12.0), "unit": "dB", "source": "whisper through the air from 1 m to about 4 m in a furnished room; assumed"},
    "mask_db": {"value": 4.0, "range": (0.0, 9.0), "unit": "dB", "source": "the cup round the talker's mouth; assumed"},
    "need": {"value": 0.26, "range": (0.18, 0.36), "unit": "", "source": "speech index at which a child understands half of the everyday words; assumed"},
}

NOISE = {
    "one_word": {"sd": 0.6, "unit": "words of 5", "what": "luck: a word that is hard or easy to guess (4 or 5 words of 5)"},
}

NU, RHO_PLA = 0.35, 1240.0
N_IN, N_OUT = 4, 14


# ---------------------------------------------------------------- the floor of a cup
_GP = [(0.5 + 0.5 * x, 0.5 * w) for x, w in zip(*np.polynomial.legendre.leggauss(4))]


@functools.lru_cache(maxsize=64)
def _mesh(a, b):
    """element shape integrals of an axisymmetric plate: list of (r-dependent) unit matrices; radii in m"""
    r = np.concatenate([np.linspace(0, b, N_IN + 1), np.linspace(b, a, N_OUT + 1)[1:]])
    n = len(r)
    els = []
    for e in range(n - 1):
        L = r[e + 1] - r[e]
        K, M, f = np.zeros((4, 4)), np.zeros((4, 4)), np.zeros(4)
        for s, w in _GP:
            x = r[e] + s * L
            N = np.array([1 - 3 * s**2 + 2 * s**3, L * (s - 2 * s**2 + s**3), 3 * s**2 - 2 * s**3, L * (s**3 - s**2)])
            d1 = np.array([(-6 * s + 6 * s**2) / L, 1 - 4 * s + 3 * s**2, (6 * s - 6 * s**2) / L, 3 * s**2 - 2 * s])
            d2 = np.array([(-6 + 12 * s) / L**2, (-4 + 6 * s) / L, (6 - 12 * s) / L**2, (6 * s - 2) / L])
            t = d1 / x
            K += 2 * math.pi * x * w * L * (np.outer(d2, d2) + np.outer(t, t) + NU * (np.outer(d2, t) + np.outer(t, d2)))
            M += 2 * math.pi * x * w * L * np.outer(N, N)
            f += 2 * math.pi * x * w * L * N
        els.append((K, M, f))
    return n, els


def floor(p, t_mm, boss_mm):
    """compliances of the floor at every tone: middle per force, swept volume per force (= middle per pressure), swept volume per pressure"""
    a, b = p["a_mm"] / 1e3, p["boss_r"] / 1e3
    n, els = _mesh(a, b)
    E = p["e_gpa"] * 1e9
    D = lambda h: E * h**3 / (12 * (1 - NU**2))
    K, M, f = np.zeros((2 * n, 2 * n)), np.zeros((2 * n, 2 * n)), np.zeros(2 * n)
    for e, (Ke, Me, fe) in enumerate(els):
        h = (max(boss_mm, t_mm) if e < N_IN else t_mm) / 1e3
        ix = np.arange(2 * e, 2 * e + 4)
        K[np.ix_(ix, ix)] += D(h) * p["slot_soft"] * Ke
        M[np.ix_(ix, ix)] += RHO_PLA * h * Me
        f[ix] += fe
    hw = p["wall_mm"] / 1e3                                         # the wall as a bent tube holds the floor's edge
    beta = (3 * (1 - NU**2) / ((a + hw / 2)**2 * hw**2)) ** 0.25
    K[-1, -1] += 2 * math.pi * a * 2 * beta * D(hw)
    keep = [i for i in range(2 * n) if i not in (1, 2 * n - 2)]     # flat at the middle, no movement at the wall
    K, M, f = K[np.ix_(keep, keep)], M[np.ix_(keep, keep)], f[keep]
    Kc = np.linalg.cholesky(M)
    Li = np.linalg.inv(Kc)
    lam, Q = np.linalg.eigh(Li @ K @ Li.T)                          # natural movements of the floor
    V = Li.T @ Q
    w2 = (2 * math.pi * FREQ) ** 2
    H = 1 / (lam[None, :] * (1 + 1j * p["eta_floor"]) - w2[:, None])
    c0, cf = V[0, :], V.T @ f
    return (H * c0 * c0).sum(1), (H * c0 * cf).sum(1), (H * cf * cf).sum(1), math.sqrt(lam[0]) / 2 / math.pi


# ---------------------------------------------------------------- the string
ON_FLOOR = 0.5                              # share of the floppy string that lies on the floor; assumed (the CAD checks that it reaches the floor)


def sag_pull(p, tight):
    """pull in the string, N; share of the string that lies on the floor. Floppy: one child sits half a metre nearer (3.5 m for 4 m of string)."""
    return (p["pull_n"], 0.0) if tight else (0.03, p.get("on_floor", ON_FLOOR))


def string(p, tight):
    """(impedance, propagation x length, knot stiffness) at every tone"""
    T, on_floor = sag_pull(p, tight)
    s = T / (T + p["t0_n"])
    c = p["c_string"] * math.sqrt(s)
    eta = min(p["eta_string"] / s, 1.5)
    w = 2 * math.pi * FREQ
    k = w / c * (1 - 0.5j * eta)
    lossfloor = 0.0 if tight else 2.0 * on_floor * p["length_m"]    # neper; lying on the floor or a rug; assumed 2 per metre
    return p["g_per_m"] / 1e3 * c, 1j * k * p["length_m"] + lossfloor, p["k_knot"] * 1e3 * s


def path(p, tight, t_listen=None, boss_listen=None):
    """band levels at the listening ear, dB, that come along the string for a whisper of 0 dB at 1 m (everything is linear)"""
    t1 = p["t_thin"]
    t2 = p["t_thin"] if t_listen is None else t_listen
    w = 2 * math.pi * FREQ
    c11, c12, _, _ = floor(p, t1, p["boss_t"])
    d11, d12, d22, _ = floor(p, t2, p["boss_t"] if boss_listen is None else boss_listen)
    Z, g, kk = string(p, tight)
    a = p["a_mm"] / 1e3
    Vol = math.pi * a**2 * p["depth_mm"] / 1e3
    pr = 2e-5 * 10 ** (np.repeat((p["cup_gain"] + WHISPER)[None, :], 3, 0).ravel() / 20)
    # listening end: string force F2 on the floor's middle; the air in the cup pushes back with S = rho c2 / V,
    # less what the hole in the floor lets out (a small mass of air in the hole)
    A = p["hole_mm2"] / 1e6
    hole = RHO_AIR * (t2 / 1e3 + 1.7 * math.sqrt(A / math.pi)) / A * w**2 * (1 - 0.2j)
    S = 1 / (Vol / (RHO_AIR * C_AIR**2) - 1 / hole)
    q = d12 / (1 + S * d22)                                         # swept volume per force with the air spring
    x2 = d11 - S * d12 * q                                          # middle per force with the air spring
    Y2 = 1j * w * (x2 + 1 / kk)                                     # speed per force seen by the string (floor and knot)
    # line: v at the near end for force there
    zl = 1 / Y2                                                     # load, force per speed
    e1, e2 = np.exp(-g), np.exp(-2 * g)
    zin = Z * (zl * (1 + e2) + Z * (1 - e2)) / (Z * (1 + e2) + zl * (1 - e2))
    f2_per_v1 = 2 * e1 / ((1 + e2) / zl + (1 - e2) / Z)             # force at the far end per speed at the near end
    # talking end: free movement of the middle c12 * p; the string pulls back
    F1 = 1j * w * c12 * pr / (1 / zin + 1j * w * (c11 + 1 / kk))
    v1 = F1 / zin
    F2 = v1 * f2_per_v1
    p_ear = np.abs(S * q * F2)
    band = (p_ear.reshape(3, -1) ** 2).mean(0)
    return 10 * np.log10(band / 4e-10 + 1e-30) - p["leak_db"]


# ---------------------------------------------------------------- the ear
def share(p, along, whisper):
    """share of everyday words understood; along = path() of this state, whisper in dB at 1 m; the whisper through the air is included"""
    air = whisper + WHISPER - p["air_drop"] - p["mask_db"] - p["shut_db"]
    tot = 10 * np.log10(10 ** ((along + whisper) / 10) + 10 ** (air / 10))
    noise = 10 * np.log10(10 ** ((p["room_db"] - p["shut_db"] + ROOM) / 10) + 10 ** (6 / 10))      # 6 dB a band: threshold of the ear
    sii = float((IMPORT * np.clip((tot - noise + 12) / 30, 0, 1)).sum())
    return 1 / (1 + math.exp(-(sii - p["need"]) / 0.055)) if sii > 0.02 else 0.0


LOWEST, LOUDEST, STEP = 28.0, 58.0, 3.0     # softest whisper; quiet talking (the card's upper limit); one "a little louder"
HEARD = 0.88                                # "4 or 5 of 5"


def set_whisper(p, along):
    """the whisper that the children end with, tight string: a little louder until 4 or 5 of 5 words come through"""
    lv = LOWEST
    while lv < LOUDEST and share(p, along, lv) < HEARD:
        lv += STEP
    return lv


@functools.lru_cache(maxsize=4096)
def _score(items):
    p = dict(items)
    tight = path(p, True)
    lv = set_whisper(p, tight)
    thick = path(p, True, p["t_thick"], p["t_thick"])
    e = p["whisper_err"]
    db = lambda L: 10 * np.log10((IMPORT * 10 ** (L / 10)).sum())
    return {"level": lv, "tight": WORDS * share(p, tight, lv), "again": WORDS * share(p, tight, lv - e), "floppy": WORDS * share(p, path(p, False), lv + e),
            "thick": WORDS * share(p, thick, lv + e), "softer_db": float(db(tight) - db(thick))}


def score(p):
    return _score(tuple(sorted((k, float(v)) for k, v in p.items())))


RESULTS = {
    "tight": ("words of 5, string tight, whisper just set", lambda p: score(p)["tight"], "words"),
    "floppy": ("words of 5, string floppy, the same whisper", lambda p: score(p)["floppy"], "words"),
    "thick": ("words of 5, string tight, thick cup at the ear", lambda p: score(p)["thick"], "words"),
    "softer_db": ("how much softer the thick cup sounds", lambda p: score(p)["softer_db"], "dB"),
    "level": ("the whisper they end with", lambda p: score(p)["level"], "dB at 1 m"),
    "f_thin": ("first natural note of a thin floor", lambda p: floor(p, p["t_thin"], p["boss_t"])[3], "Hz"),
    "f_thick": ("first natural note of the thick floor", lambda p: floor(p, p["t_thick"], p["t_thick"])[3], "Hz"),
}


# ---------------------------------------------------------------- many homes
def nominal():
    return {**{k: v["value"] for k, v in INPUTS.items()}, **{k: v["value"] for k, v in ASSUMPTIONS.items()}}


def draws(n, seed, **fixed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        p = nominal()
        for k, v in ASSUMPTIONS.items():
            p[k] = float(rng.uniform(*v["range"]))
        p.update(fixed)
        out.append(p)
    return out


def homes(D, seed=7, whisper=None):
    """share of homes in which the child sees it; every score is five words, each heard or not. whisper: a fixed level drawn over this range
    instead of the one set with the tight string"""
    rng = np.random.default_rng(seed)
    T, F, K = [], [], []
    for p in D:
        if whisper:
            lv = rng.uniform(*whisper)
            m = [WORDS * share(p, path(p, *a), lv) for a in ((True,), (False,), (True, p["t_thick"], p["t_thick"]))]
        else:
            s = score(p)
            m = [s["again"], s["floppy"], s["thick"]]
        for lst, v in zip((T, F, K), m):
            lst.append(rng.binomial(WORDS, min(max(v / WORDS, 0), 1)))
    T, F, K = np.array(T), np.array(F), np.array(K)
    return {"tight_4_or_5": float(np.mean(T >= 4)), "floppy_0_or_1": float(np.mean(F <= 1)), "floppy_3_fewer": float(np.mean(T - F >= 3)),
            "floppy_2_fewer": float(np.mean(T - F >= 2)), "floppy_not_fewer": float(np.mean(F >= T)), "thick_2_fewer": float(np.mean(T - K >= 2)), "thick_3_fewer": float(np.mean(T - K >= 3)),
            "thick_not_fewer": float(np.mean(K >= T))}


def as_played(D, seed=5, start=None, step=None):
    """the card's steps 5 to 8, word by word with luck: start with the softest whisper; list 1: after every missed word a little louder;
    then a new list with that whisper: 4 or 5 right, keep it, fewer, a little louder and a new list. No word is used twice.
    Then list 4 (floppy) and list 5 (straight). Returns the shares of homes."""
    rng = np.random.default_rng(seed)
    step = step or STEP
    n, T, F = [], [], []
    for p in D:
        t, f, lv, lists = path(p, True), path(p, False), start or LOWEST, 1
        for _ in range(WORDS):
            if rng.random() > share(p, t, lv):
                lv = min(lv + step, LOUDEST)
        while True:
            lists += 1
            if rng.binomial(WORDS, share(p, t, lv)) >= 4 or lv >= LOUDEST:
                break
            lv = min(lv + step, LOUDEST)
        e = p["whisper_err"]
        n.append(lists)
        F.append(rng.binomial(WORDS, share(p, f, lv + e)))
        T.append(rng.binomial(WORDS, share(p, t, lv - e)))
    n, T, F = np.array(n), np.array(T), np.array(F)
    return {"found_with_3_lists": float(np.mean(n <= 3)), "straight_4_or_5": float(np.mean(T >= 4)), "straight_3_or_more": float(np.mean(T >= 3)),
            "floppy_0_or_1": float(np.mean(F <= 1)), "floppy_3_fewer": float(np.mean(T - F >= 3))}


def shout_level(p, voice=85.0):
    """dB at the ear when someone shouts (85 dB at 1 m) into the talking cup"""
    return float(10 * np.log10((10 ** ((path(p, True) + voice) / 10)).sum()))


def extra(ex, p0, seed):
    pc = lambda v: f"{100 * v:.0f} %"
    n = 400
    D = draws(n, seed)
    L = ["## The same test in many homes", f"{n} simulated homes, every assumption drawn over its range at once. Every score is five words, each heard or not heard by luck of the draw. "
         "The question is answered when the child counts at least 3 words fewer with the floppy string.", "",
         "| arrangement | tight: 4 or 5 words | floppy: 0 or 1 | floppy: 3 or more fewer | floppy: not fewer | thick cup: 2 or more fewer |", "|---|---|---|---|---|---|"]
    rows = [("prepared design: any whisper (32 to 44 dB), floor 0.6 mm", dict(t_thin=0.6), (32, 44)),
            ("any whisper, floor 0.8 mm", {}, (32, 44)),
            ("quiet talking (47 to 59 dB), floor 0.8 mm", {}, (47, 59)),
            ("**this card: whisper set with the tight string, floor 0.8 mm**", {}, None),
            ("the same, floor 0.6 mm (tears more easily)", dict(t_thin=0.6), None),
            ("the same, floor 1.2 mm (the spare strong thin cups)", STRONG, None),
            ("the same, thick cup 2.0 mm instead of 3.0 mm", dict(t_thick=2.0), None),
            ("the same, 3 m of string", dict(length_m=SMALL_ROOM_M), None),
            ("the same, 6 m of string", dict(length_m=6.0), None)]
    for nm, ch, wh in rows:
        r = homes([dict(p, **ch) for p in D], whisper=wh)
        L.append(f"| {nm} | {pc(r['tight_4_or_5'])} | {pc(r['floppy_0_or_1'])} | {pc(r['floppy_3_fewer'])} | {pc(r['floppy_not_fewer'])} | {pc(r['thick_2_fewer'])} |")
    lv = np.array([score(p)["level"] for p in D])
    st = [string(p, True)[0] ** 2 / (p["g_per_m"] / 1e3) for p in D]
    L += ["", f"The whisper they end with: {np.percentile(lv, 5):.0f} to {np.percentile(lv, 95):.0f} dB at 1 m (5th to 95th percentile); {pc(float(np.mean(lv > 44)))} of homes need more than a whisper: quiet talking.",
          f"Shouting into the cup would give about {shout_level(p0):.0f} dB at the other ear (up to {np.percentile([shout_level(p) for p in D], 95):.0f} dB): never shout.", "",
          "## The whisper found word by word (steps 5 to 8 as the card says them)",
          "Start with the softest whisper. List 1: a little louder after every missed word. Then a new list with that whisper; fewer than 4 right: a little louder, a new list. No word is used twice.",
          "| one step louder | whisper found with 3 lists | then straight: 4 or 5 | straight: 3 or more | floppy: 0 or 1 | floppy: 3 or more fewer |", "|---|---|---|---|---|---|"]
    for st_db in (3.0, 5.0):
        r = as_played(D, step=st_db)
        L.append(f"| {st_db:.0f} dB | " + " | ".join(pc(r[k]) for k in ("found_with_3_lists", "straight_4_or_5", "straight_3_or_more", "floppy_0_or_1", "floppy_3_fewer")) + " |")
    L += ["", "## Three floors instead of two (the prepared 9-12 test)", "Listening cups of 0.6, 1.2 and 2.0 mm, five words each, whisper set with the thinnest."]
    rng = np.random.default_rng(3)
    ok = 0
    for p in D:
        q = dict(p, t_thin=0.6)
        lv1 = set_whisper(q, path(q, True)) + q["whisper_err"]
        w = [rng.binomial(WORDS, share(q, path(q, True, t, max(t, q["boss_t"])), lv1)) for t in (0.6, 1.2, 2.0)]
        ok += w[0] > w[1] > w[2]
    L.append(f"The three scores fall in the right order in {pc(ok / n)} of homes. So the card compares one thin and one very thick floor.")
    L += ["", "## What the floppy string rests on", "| floppy string | floppy: 3 or more fewer |", "|---|---|"]
    for nm, ch in (("as modelled", {}), ("fibres and knot keep their stiffness almost without pull (t0 0.02 N)", dict(t0_n=0.02)),
                   ("the string hangs in the air and touches nothing", dict(on_floor=0.0)),
                   ("both together (the worst guess)", dict(t0_n=0.02, on_floor=0.0))):
        L.append(f"| {nm} | {pc(homes([dict(p, **ch) for p in D])['floppy_3_fewer'])} |")
    L += ["", "So the step makes the string lie on the floor between the children: it must not just hang a little."]
    return L


def oracle(cad=None):
    p = nominal()
    s = score(p)
    D = draws(400, 20261126)
    h, hs = homes(D), homes([dict(q, **STRONG) for q in D])
    return {"words_tight": round(s["tight"]), "words_floppy": round(s["floppy"]), "words_thick": round(s["thick"]), "softer_db": round(s["softer_db"]),
            "homes_percent": {k: round(100 * v) for k, v in h.items()},
            "homes_percent_strong_cups": {k: round(100 * v) for k, v in hs.items()}, "homes_percent_as_played": {k: round(100 * v) for k, v in as_played(D).items()}, **(cad or {}),
            "_note": "experiments/AC+3/model.py; model estimates, not bench-tested. words_*: whole words of 5 at the nominal values."}
