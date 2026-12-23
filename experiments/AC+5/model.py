"""AC+5 expected-result model: which tooth of a hanging comb answers when one tooth is started (card).
Read by tools/expect.py; the CAD (cad/ac_plus_5.py) checks that the masses and lengths below are its own.

The rig. A bar hangs from two hooks by two short loops of string and can move from side to side. Three teeth hang from the
bar by the same loops: long, short, long. Everything swings in one plane. Unknowns: the bar's angle b (it stays level: a
parallelogram), and for each tooth the angle a of its loop and the angle t of the tooth itself. Seven swinging parts.

What pulls them back is gravity, so the stiffness of the plastic does not matter at all. What is not known: how stiff and how
lossy the string is where it bends, all other losses, how equal the loops are, how far the frame gives. Each has a range.
  linear():     small swings, exact solution by eigenvectors, fast; used for every table.
  nonlinear():  the same rig with real angles and with dry rubbing at every string seat, stepped in time; a check of linear().
strip_comb() is the prepared design (one printed comb of springy strips), for the comparison in extra().
Nothing here is measured. Units: mm, s, g; forces in g mm/s2 (1 N = 1e6).
"""
import functools
import math

import numpy as np

G = 9810.0
T_END, N_T = 24.0, 1200
TOL = 1e-9

META = {
    "exp": "AC+5", "title": "The Copycat Comb",
    "response": "how far the tip of each tooth swings to one side after one long tooth is pushed out and let go",
    "unit": "mm, s",
    "booklet_says": "grown-up only: within about 3 seconds the other long tooth swings clearly, about 13 mm to each side (6 to 18 mm is fine), for about 5 seconds; "
                    "the short tooth only about 5 mm; the pushed tooth calms down to about a third. With the bar held still no other tooth answers.",
}

INPUTS = {
    "m_long": {"value": 13.27, "unit": "g", "note": "long tooth: CAD solid x 0.97 (100 % infill)"},
    "d_long": {"value": 52.5, "unit": "mm", "note": "string seat to its centre of mass (CAD)"},
    "i_long": {"value": 12673.0, "unit": "g mm2", "note": "turning inertia about its centre of mass (CAD)"},
    "tip_long": {"value": 95.0, "unit": "mm", "note": "string seat to tip"},
    "m_short": {"value": 6.71, "unit": "g", "note": "short tooth"},
    "d_short": {"value": 19.9, "unit": "mm", "note": ""},
    "i_short": {"value": 1684.0, "unit": "g mm2", "note": ""},
    "tip_short": {"value": 42.0, "unit": "mm", "note": ""},
    "m_bar": {"value": 5.28, "unit": "g", "note": "bar"},
    "h_up": {"value": 28.0, "unit": "mm", "note": "hook to bar, from the loop's perimeter (CAD drops())"},
    "h_dn": {"value": 26.7, "unit": "mm", "note": "bar to tooth seat, the same loop"},
}

ASSUMPTIONS = {
    "start_mm": {"value": 26.0, "range": (20.0, 29.0), "unit": "mm", "source": "how far the tip is pushed out: until it touches the foot or leg (26 to 29 by the CAD), or a cautious child's 20; assumed, not measured"},
    "tau_s": {"value": 20.0, "range": (8.0, 40.0), "unit": "s", "source": "time for a swing to shrink to a third by air and rubbing, without the bending of the string; assumed, not measured (AC-3 assumes 15 to 60 for lighter bobs)"},
    "string_ei": {"value": 0.12, "range": (0.02, 0.35), "unit": "N mm2", "source": "bending stiffness of one strand of thin, soft string that passes the droop check (see droop_limit()); assumed, not measured"},
    "string_dry": {"value": 0.05, "range": (0.02, 0.08), "unit": "1/mm", "source": "the fibres rub on each other when string bends: a dry torque of string_dry x string_ei at every bend; assumed, not measured"},
    "bend_share": {"value": 0.4, "range": (0.1, 0.8), "unit": "-", "source": "a loop is a loose hoop that pivots on its cross-strand; this share of its strands bends instead where they leave an edge; assumed, not measured"},
    "seat_rub": {"value": 0.04, "range": (0.0, 0.10), "unit": "mm", "source": "string turning on a hook or in a tooth's seat: a dry torque of seat_rub x load (friction number x the radius it slides on; it mostly rolls); assumed, not measured"},
    "loop_all": {"value": 0.0, "range": (-3.0, 3.0), "unit": "mm", "source": "all loops hang longer or shorter than planned (knot, stretch); assumed, not measured"},
    "loop_twin": {"value": 0.0, "range": (-4.0, 4.0), "unit": "mm", "source": "the second long tooth hangs lower or higher than the first (uneven knots); assumed, not measured"},
    "mass_twin": {"value": 1.0, "range": (0.95, 1.05), "unit": "x", "source": "weight of the second long tooth against the first; assumed, not measured"},
    "frame_k": {"value": 1.5, "range": (0.5, 5.0), "unit": "N/mm", "source": "how stiff arch and feet are from side to side (two 9 x 5 mm legs, bending modulus 2.5 GPa: about 1.8); assumed, not measured"},
}

NOISE = {
    "seeing": {"sd": 1.5, "unit": "mm", "what": "how well a child judges the size of a swing by eye at arm's length: assumed, not measured"},
}


# ================================================================ the hanging comb
def _col(p, k, n):
    return np.broadcast_to(np.asarray(p[k], float), (n,))


def _rows(p):
    return max(np.size(v) for v in p.values())


def _teeth(p, n):
    """m, d, I, tip, loop drop of teeth 1, 2, 3, each (n, 3)"""
    c = lambda k: _col(p, k, n)
    ft = c("mass_twin")
    m = np.stack([c("m_long"), c("m_short"), c("m_long") * ft], 1)
    d = np.stack([c("d_long"), c("d_short"), c("d_long")], 1)
    i = np.stack([c("i_long"), c("i_short"), c("i_long") * ft], 1)
    tip = np.stack([c("tip_long"), c("tip_short"), c("tip_long")], 1)
    l = np.stack([c("h_dn") + c("loop_all")] * 3, 1)
    l[:, 2] += c("loop_twin")
    return m, d, i, tip, l


def _bend(ei, tension, strands):
    """turning stiffness (g mm2/s2 per rad) of strands that bend where they leave an edge: sqrt(EI x pull) each"""
    return strands * np.sqrt(ei * 1e6 * tension / strands)


W_REF = 2 * math.pi * 1.6       # the swing's own rate, to turn a loss per swing into a rate
PHI = 0.04                      # rad: the angle at which linear() counts the dry losses; chosen so that it agrees with nonlinear() (extra())
STRAND_LOSS = 0.1               # springy part of the string: loss factor, assumed


def _dry(p, n, load, strands):
    """dry torque (g mm2/s2) of `strands` bends under this load"""
    return _col(p, "bend_share", n) * strands * _col(p, "string_dry", n) * _col(p, "string_ei", n) * 1e6 + _col(p, "seat_rub", n) * load


def droop_limit(reach=60.0, grams_per_m=(0.4, 0.7, 1.2)):
    """Peirce's cantilever test for cloth and yarn: a strip whose free end has sunk to 41.5 degrees below level has a bending length of half
    the reach, and bending length^3 = stiffness / weight per mm. Returns the stiffest string (N mm2) that droops that far, per weight."""
    return [(reach / 2) ** 3 * g / 1e6 * 9.81 for g in grams_per_m]


def linear(p, start=0, hold=None, T=T_END, n_t=N_T):
    """Tip and bar displacement (n, 4, n_t) after tooth `start` is held out by start_mm and let go.
    hold: stiffness (N/mm) of the fingers that hold the bar, or None."""
    n = _rows(p)
    m, d, I, tip, l = _teeth(p, n)
    c = lambda k: _col(p, k, n)
    ei, eta, tau, mb = c("string_ei"), STRAND_LOSS, c("tau_s"), c("m_bar")
    share = c("bend_share")
    eq = 4 / (math.pi * W_REF * PHI)                          # dry torque -> the viscous rate that loses as much per swing
    h = c("h_up") + c("loop_all")
    N = 7
    M, C, K = (np.zeros((n, N, N)) for _ in range(3))
    outv = np.zeros((n, 4, N))
    W = (m.sum(1) + mb) * G
    kb = _bend(ei, W, 8 * share)                                      # two loops, two strands each, both ends
    k_link = W / h + kb / h ** 2
    kf = c("frame_k") * 1e6
    K[:, 0, 0] = 1 / (1 / k_link + 1 / kf) + (hold * 1e6 if hold else 0.0)
    M[:, 0, 0] = mb
    C[:, 0, 0] = (eta * kb / W_REF + eq * _dry(p, n, 2 * W, 8)) / h ** 2 + 2 / tau * mb + (0.3 * hold * 1e6 / W_REF if hold else 0.0)
    for i in range(3):
        a, t = 1 + 2 * i, 2 + 2 * i
        g = np.zeros((n, N)); g[:, 0] = 1; g[:, a] = l[:, i]; g[:, t] = d[:, i]
        gg = g[:, :, None] * g[:, None, :]
        M += m[:, i, None, None] * gg
        C += (2 / tau * m[:, i])[:, None, None] * gg
        M[:, t, t] += I[:, i]
        w = m[:, i] * G
        K[:, a, a] += w * l[:, i]; K[:, t, t] += w * d[:, i]
        kb = _bend(ei, w, 2 * share)
        r = np.zeros(N); r[a], r[t] = 1, -1
        e = np.zeros(N); e[a] = 1
        for v in (np.outer(r, r), np.outer(e, e)):
            K += kb[:, None, None] * v; C += (eta * kb / W_REF + eq * _dry(p, n, w, 2))[:, None, None] * v
        outv[:, i, 0] = 1; outv[:, i, a] = l[:, i]; outv[:, i, t] = tip[:, i]
    outv[:, 3, 0] = 1
    # start: a finger holds the tip out by start_mm, everything else hangs still
    F = outv[:, start]
    x = np.linalg.solve(K, F[..., None])[..., 0]
    x0 = x * (c("start_mm") / (F * x).sum(1))[:, None]
    return _free(M, C, K, x0, outv, T, n_t)


def _free(M, C, K, x0, outv, T, n_t):
    n, N = x0.shape
    Mi = np.linalg.inv(M)
    A = np.zeros((n, 2 * N, 2 * N))
    A[:, :N, N:] = np.eye(N); A[:, N:, :N] = -Mi @ K; A[:, N:, N:] = -Mi @ C
    w, V = np.linalg.eig(A)
    s0 = np.concatenate([x0, np.zeros_like(x0)], 1).astype(complex)
    co = np.linalg.solve(V, s0[..., None])[..., 0]
    t = np.linspace(0, T, n_t)
    y = np.einsum("bmk,bk,bkt->bmt", outv.astype(complex) @ V[:, :N, :], co, np.exp(w[:, :, None] * t), optimize=True).real
    return t, y


def envelope(t, y, period):
    """the largest swing to one side within one swing's time: what the eye takes as 'how far it swings'"""
    k = max(2, int(math.ceil(period / (t[1] - t[0]))))
    return np.abs(np.lib.stride_tricks.sliding_window_view(y, k, axis=-1)).max(-1)


def period(p, kind="long"):
    """swing time of a tooth on a still bar: tooth and loop as one stiff pendulum (s)"""
    r = p["d_" + kind] + p["h_dn"] + p["loop_all"]
    return 2 * math.pi * math.sqrt((p["i_" + kind] / p["m_" + kind] + r * r) / (G * r))


def summary(p, start=0, hold=None):
    """dict of arrays: twin / short / pushed peaks and times"""
    t, y = linear(p, start, hold)
    e = envelope(t, y, 0.65)
    dt = t[1] - t[0]
    o = 2 if start != 2 else 0
    late = t[:e.shape[-1]] > 0.65
    twin = e[:, o].max(1)
    tp = t[e[:, o].argmax(1)]
    ip = e[:, o].argmax(1)
    return {"twin": twin, "t_peak": tp, "short": e[:, 1].max(1), "bar": e[:, 3].max(1), "over5": (e[:, o] > 5).sum(1) * dt,
            "over5_first": np.array([_first_run(r > 5) * dt for r in e[:, o]]),
            "pushed_at_peak": np.array([e[k, start, max(0, i - 25): i + 25].min() for k, i in enumerate(ip)]),
            "first_seen": np.array([t[np.argmax(r > 5)] if (r > 5).any() else np.nan for r in e[:, o]]),
            "others": e[:, [k for k in range(3) if k != start]].max((1, 2)), "late": late}


def _first_run(b):
    if not b.any():
        return 0
    i = int(np.argmax(b)); r = b[i:]
    return int(len(r) if r.all() else np.argmin(r))


@functools.lru_cache(maxsize=4096)
def _one(items, start, hold):
    return {k: float(v[0]) for k, v in summary(dict(items), start, hold).items() if k != "late"}


def one(p, key, start=0, hold=None):
    return _one(tuple(sorted((k, float(v)) for k, v in p.items())), start, hold)[key]


HOLD_K = 1.0                    # N/mm, fingers holding the bar's two ends: assumed, not measured

RESULTS = {
    "twin_mm": ("long tooth pushed: the other long tooth's largest swing to one side", lambda p: one(p, "twin"), "mm"),
    "short_mm": ("long tooth pushed: the short tooth's largest swing to one side", lambda p: one(p, "short"), "mm"),
    "t_peak_s": ("time until the other long tooth swings most", lambda p: one(p, "t_peak"), "s"),
    "over5_s": ("how long the other long tooth swings more than 5 mm to one side, first time", lambda p: one(p, "over5_first"), "s"),
    "pushed_left_mm": ("what is left of the pushed tooth's swing at that moment", lambda p: one(p, "pushed_at_peak"), "mm"),
    "short_pushed_mm": ("short tooth pushed (12 mm): the largest swing of a long tooth", lambda p: one(dict(p, start_mm=12.0), "others", 1), "mm"),
    "held_mm": ("bar held still: the other long tooth's largest swing", lambda p: one(p, "twin", 0, HOLD_K), "mm"),
}


# ================================================================ real angles and dry rubbing
def nonlinear(p, T=16.0, dt=0.002, start=0):
    """One rig or many (arrays in p). Real angles, frame rigid, dry losses at every bend and seat as real dry torques. Returns t, tips, bar and the angles, every 5th step."""
    n = _rows(p)
    m, d, I, tip, l = _teeth(p, n)
    c = lambda k: _col(p, k, n)
    ei, eta, tau, mb, h = c("string_ei"), np.full(n, STRAND_LOSS), c("tau_s"), c("m_bar"), c("h_up") + c("loop_all")
    W = (m.sum(1) + mb) * G
    share = c("bend_share")
    kB, kT = _bend(ei, W, 8 * share), np.stack([_bend(ei, m[:, i] * G, 2 * share) for i in range(3)], 1)
    dB, dT = _dry(p, n, 2 * W, 8), np.stack([_dry(p, n, m[:, i] * G, 2) for i in range(3)], 1)
    ia, it = np.array([1, 3, 5]), np.array([2, 4, 6])
    soft = 0.05                                               # rad/s: rubbing is smoothed below this speed

    def acc(q, v):
        b, a, th = q[:, 0], q[:, ia], q[:, it]
        M = np.zeros((n, 7, 7)); f = np.zeros((n, 7))
        M[:, 0, 0] = (mb + m.sum(1)) * h ** 2
        f[:, 0] = -W * h * np.sin(b)
        vb, va, vt = v[:, 0], v[:, ia], v[:, it]
        ca, ct, cc = np.cos(b[:, None] - a), np.cos(b[:, None] - th), np.cos(a - th)
        sa, st, sc = np.sin(b[:, None] - a), np.sin(b[:, None] - th), np.sin(a - th)
        A, Bm, D = m * h[:, None] * l, m * h[:, None] * d, m * l * d
        M[:, 0, ia] = M[:, ia, 0] = A * ca
        M[:, 0, it] = M[:, it, 0] = Bm * ct
        M[:, ia, ia] = m * l ** 2; M[:, it, it] = m * d ** 2 + I
        M[:, ia, it] = M[:, it, ia] = D * cc
        f[:, 0] += -(A * sa * va ** 2 + Bm * st * vt ** 2).sum(1)
        f[:, ia] = A * sa * vb[:, None] ** 2 - D * sc * vt ** 2 - m * G * l * np.sin(a)
        f[:, it] = Bm * st * vb[:, None] ** 2 + D * sc * va ** 2 - m * G * d * np.sin(th)
        # losses: air and the rest (rate 2/tau on every moving mass), bending string, dry rubbing
        f -= (2 / tau)[:, None] * np.einsum("bij,bj->bi", M, v)
        e = (eta / W_REF)[:, None]
        f[:, 0] -= kB * b + e[:, 0] * kB * vb + dB * np.tanh(vb / soft)
        ra, rt = kT * a + e * kT * va + dT * np.tanh(va / soft), kT * (th - a) + e * kT * (vt - va) + dT * np.tanh((vt - va) / soft)
        f[:, ia] += -ra + rt; f[:, it] -= rt
        return np.linalg.solve(M, f[..., None])[..., 0]

    # start angles: the small-swing shape of a tip held out by a finger, from linear()'s first instant
    s = c("start_mm")
    q = np.zeros((n, 7))
    w = m[:, start] * G
    Fx = s / (h / W + l[:, start] / w + tip[:, start] ** 2 / (w * d[:, start]))
    q[:, 0] = Fx / W; q[:, 1 + 2 * start] = Fx / w; q[:, 2 + 2 * start] = Fx * tip[:, start] / (w * d[:, start])
    v = np.zeros_like(q)
    rec = {"t": [], "beta": [], "alpha": [], "theta": [], "tips": [], "bar": []}
    for k in range(int(T / dt) + 1):
        if k % 5 == 0:
            X = h * np.sin(q[:, 0])
            rec["t"].append(k * dt); rec["beta"].append(q[:, 0].copy()); rec["alpha"].append(q[:, ia].copy()); rec["theta"].append(q[:, it].copy())
            rec["tips"].append(X[:, None] + l * np.sin(q[:, ia]) + tip * np.sin(q[:, it])); rec["bar"].append(X)
        k1 = acc(q, v); k2 = acc(q + dt / 2 * v, v + dt / 2 * k1)
        k3 = acc(q + dt / 2 * v + dt * dt / 4 * k1, v + dt / 2 * k2); k4 = acc(q + dt * v + dt * dt / 2 * k2, v + dt * k3)
        q = q + dt * v + dt * dt / 6 * (k1 + k2 + k3); v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    r = {k: np.array(x) for k, x in rec.items()}
    if n == 1:
        r = {k: (x if k == "t" else x[:, 0]) for k, x in r.items()}
    return r


# ================================================================ the other candidates
def draws(n, seed, wide=1.0, keys=None):
    """n simulated homes: every assumption drawn over its range (wide > 1 stretches the ranges about their middle)"""
    rng = np.random.default_rng(seed)
    p = {k: v["value"] for k, v in INPUTS.items()}
    for k, v in ASSUMPTIONS.items():
        lo, hi = v["range"]
        p[k] = rng.uniform(lo, hi, n)
    return p


def strip_comb(n, seed, support, stiff=(1500.0, 3500.0), loss=(0.008, 0.04), match=0.04, base_g=15.0, start=15.0):
    """The prepared design without tip weights: six strips 10 x 1.2 mm, 130 / 100 / 70 mm, one printed base. Each strip is a clamped
    beam in its first bending shape; the base moves sideways and rocks. PETG to PLA stiffness (N/mm2) and loss factor, thickness
    of each strip within +-match: assumed. support: 'strings' (hung from two 150 mm strings), 'soft' (towel or foam), 'firm' (held or on a hard table)."""
    rng = np.random.default_rng(seed)
    U = lambda a, b, s=None: rng.uniform(a, b, s or n)
    L6 = (130.0, 100.0, 70.0, 130.0, 100.0, 70.0)
    b, h0, rho, W0 = 10.0, 1.2, 1.25e-3, 2 * math.pi * 14
    E, eta = U(*stiff) * 1e6, U(*loss)
    z = np.linspace(0, 1, 401); bl = 1.8751
    s = (math.cosh(bl) + math.cos(bl)) / (math.sinh(bl) + math.sin(bl))
    ph = (np.cosh(bl * z) - np.cos(bl * z) - s * (np.sinh(bl * z) - np.sin(bl * z))) / 2
    J0, J1, J2 = (float(np.trapezoid(f, z)) for f in (ph, ph * z, ph * ph))
    N = 8
    M, C, K = (np.zeros((n, N, N)) for _ in range(3))
    M[:, 6, 6] += base_g; M[:, 7, 7] += base_g * (20.0 ** 2 + 4 ** 2) / 12
    for i, L in enumerate(L6):
        t = h0 * (1 + U(-match, match)); ms = rho * b * t * L; k = 3.0915 * E * b * t ** 3 / 12 / L ** 3
        M[:, i, i] += ms * J2; K[:, i, i] += k; C[:, i, i] += eta * np.sqrt(k * ms * J2)
        a, r = ms * J0, ms * (J1 * L + J0 * 10)
        M[:, i, 6] += a; M[:, 6, i] += a; M[:, i, 7] += r; M[:, 7, i] += r
        M[:, 6, 6] += ms; q = ms * (L / 2 + 10); M[:, 6, 7] += q; M[:, 7, 6] += q
        M[:, 7, 7] += ms * (L * L / 3 + L * 10 + 100)
    w = M[0, 6, 6] * G
    ky, kr, es = {"strings": (np.full(n, w / 150), np.full(n, w * 30), np.full(n, 0.1)),
                  "soft": (U(0.5e6, 5e6), U(0.5e6, 5e6) * 150, U(0.2, 0.5)),
                  "firm": (U(50e6, 500e6), U(50e6, 500e6) * 300, U(0.05, 0.2))}[support]
    K[:, 6, 6] += ky; K[:, 7, 7] += kr; C[:, 6, 6] += es * ky / W0; C[:, 7, 7] += es * kr / W0
    x0 = np.zeros((n, N)); x0[:, 0] = start
    outv = np.zeros((n, 6, N)); outv[:, np.arange(6), np.arange(6)] = 1
    t, y = _free(M, C, K, x0, outv, 6.0, 3000)
    e = envelope(t, y, 0.08)
    f = np.sqrt(K[:, 0, 0] / M[:, 0, 0]) / 2 / math.pi
    return {"twin": e[:, 3].max(1), "over5_first": np.array([_first_run(r > 5) for r in e[:, 3]]) * (t[1] - t[0]), "short": e[:, [1, 2, 4, 5]].max((1, 2)),
            "t_peak": t[e[:, 3].argmax(1)], "f": f}


GOOD = "the other long one swings 5 mm or more to one side, for more than 1 s, and at least twice as far as any other"


def nl_summary(p, start=0):
    o = nonlinear(p, start=start)
    y = o["tips"][..., None, :] if o["tips"].ndim == 2 else o["tips"]
    e = envelope(o["t"], np.moveaxis(y, 0, -1), 0.65)
    dt = o["t"][1] - o["t"][0]
    return {"twin": e[:, 2].max(1), "short": e[:, 1].max(1), "over5_first": np.array([_first_run(x > 5) for x in e[:, 2]]) * dt, "t_peak": e[:, 2].argmax(1) * dt,
            "first_seen": np.array([np.argmax(x > 5) * dt if (x > 5).any() else np.nan for x in e[:, 2]]), "others": e[:, [i for i in range(3) if i != start]].max((1, 2))}


def good(r):
    return 100.0 * float(np.mean((r["twin"] >= 5) & (r["over5_first"] > 1) & (r["short"] <= r["twin"] / 2)))


def oracle(R, tr):
    P0 = {**{k: v["value"] for k, v in INPUTS.items()}, **{k: v["value"] for k, v in ASSUMPTIONS.items()}}
    tips, t = tr["tips"], tr["t"]
    e = envelope(t, tips.T, 0.65)
    return {**{k: round(float(v), 1) for k, v in R.items()},
            "loop_flat_mm": 37, "period_long_s": round(period(P0), 2), "period_short_s": round(period(P0, "short"), 2),
            "swings_in_10_s_long_short": [round(10 / period(P0)), round(10 / period(P0, "short"))], "bar_mm": round(float(np.abs(tr["bar"]).max()), 1),
            "nonlinear_twin_mm": round(float(e[2].max()), 1), "nonlinear_short_mm": round(float(e[1].max()), 1), "nonlinear_t_peak_s": round(float(t[e[2].argmax()]), 1),
            "profile": ["left long tooth swings, the others hang", "the right long tooth's swing grows, the left one's shrinks", "the right one swings, the left one only about a third as far as at the start", "the swing goes back"],
            "_note": "experiments/AC+5/model.py at its nominal values; swings are to one side of the hanging position, at the tooth's tip. Model estimates, not bench-tested."}


def extra(ex, p0, seed):
    q = lambda v, d=1: " / ".join(ex.fmt(float(x), d) for x in np.percentile(v, [5, 50, 95]))
    L = ["## Candidates compared", "",
         f"Simulated homes, every assumption drawn over its range at once. 'Works' = {GOOD}. Three numbers = 5th / 50th / 95th percentile. Strips: exact small-swing model. Teeth: real angles and real dry rubbing.", "",
         "| candidate | swings per second | the other long one, mm | longer than 5 mm for, s | largest of the rest, mm | works in |", "|---|---|---|---|---|---|"]
    n = 1500
    for sup, txt in (("strings", "comb of springy strips, hung from two strings"), ("soft", "the same comb on a towel or foam"), ("firm", "the same comb held or on a hard table")):
        for bg, bt in ((15.0, "light base"), (60.0, "heavy base")):
            r = strip_comb(n, seed, sup, base_g=bg)
            L.append(f"| {txt}, {bt} | {q(r['f'], 0)} | {q(r['twin'])} | {q(r['over5_first'], 2)} | {q(r['short'])} | {good(r):.0f} % |")
    fr = 1 / period(p0)
    k = 200
    p = draws(k, seed); pick = nl_summary(p)
    rows = [("**three printed teeth on a bar on two loops (this card)**", pick),
            ("the same, a shorter way to swing for the bar (loops of 15 mm)", nl_summary(dict(p, h_up=15.0))),
            ("the same teeth on one string pulled between two posts (sag 3 to 15 mm, by how tight it is tied; taken as a bar on links of that length)",
             nl_summary(dict(p, h_up=np.random.default_rng(seed).uniform(3, 15, k), loop_all=0.0))),
            ("this card, teeth printed with 15 % infill by mistake (half the weight)", nl_summary(dict(p, m_long=p0["m_long"] / 2, i_long=p0["i_long"] / 2, m_short=p0["m_short"] / 2, i_short=p0["i_short"] / 2)))]
    for txt, r in rows:
        L.append(f"| {txt} | {ex.fmt(fr, 1)} | {q(r['twin'])} | {q(r['over5_first'], 2)} | {q(r['short'])} | {good(r):.0f} % |")
    L += ["", "The strips do copy when the comb hangs free, but at 13 to 19 swings a second it is a blur that is over in well under a second; held, or on a hard table, nothing copies. A heavier base changes nothing. "
          "Hanging teeth do the same slowly. Their speed comes from gravity and length, not from the plastic.", "",
          "## Can a child see it?", "", "| comparison | effect | noise (1 sd) | ratio | verdict |", "|---|---|---|---|---|"]
    s2 = NOISE["seeing"]["sd"] * math.sqrt(2)
    R = {k: fn(p0) for k, (_, fn, _) in RESULTS.items()}
    lo = float(np.percentile(pick["twin"] - pick["short"], 5))
    for nm, e, sd in (("other long tooth against the short tooth, nominal", R["twin_mm"] - R["short_mm"], s2), ("the same, 5th percentile of all homes", lo, s2),
                      ("other long tooth against no swing at all", R["twin_mm"], NOISE["seeing"]["sd"]), ("bar free against bar held, the other long tooth", R["twin_mm"] - R["held_mm"], s2)):
        ra, v = ex.observable(e, sd)
        L.append(f"| {nm} | {ex.fmt(e, 1)} mm | {ex.fmt(sd, 1)} mm | {ra:.1f} | {v} |")
    ratio = (pick["twin"] - pick["short"]) / s2
    L += ["", f"Over {k} homes: clear in {100 * np.mean(ratio >= 3):.0f} %, not visible in {100 * np.mean(ratio < 1.5):.1f} %. "
          f"The other long tooth swings at least 5 mm for more than 1 s in {100 * np.mean((pick['twin'] >= 5) & (pick['over5_first'] > 1)):.0f} %.", "",
          "## How unequal may the two long teeth hang?", "", "All else nominal. Second tooth lower (+) or higher (-) than the first.", "", "| difference, mm | the other long tooth, mm | short tooth, mm |", "|---|---|---|"]
    for dl in (-15, -10, -5, 0, 5, 10, 15):
        r = nl_summary(dict(p0, loop_twin=float(dl)))
        L.append(f"| {dl} | {ex.fmt(float(r['twin'][0]), 1)} | {ex.fmt(float(r['short'][0]), 1)} |")
    r = nl_summary(dict(p, loop_twin=np.random.default_rng(seed + 1).uniform(-10, 10, k)))
    L += ["", f"The {k} homes again, with the second long tooth anywhere from 10 mm higher to 10 mm lower: {q(r['twin'])} mm, works in {good(r):.0f} %. So the loops need no fine tuning."]
    L += ["", "## Check with real angles and dry rubbing", ""]
    o = nonlinear(p0); e = envelope(o["t"], o["tips"].T, 0.65)
    L.append(f"- Nominal: the other long tooth {ex.fmt(float(e[2].max()), 1)} mm after {ex.fmt(float(o['t'][e[2].argmax()]), 1)} s, the short tooth {ex.fmt(float(e[1].max()), 1)} mm.")
    lin = summary(p)
    L += [f"- {k} homes, every assumption over its range: {q(pick['twin'])} mm, the short tooth {q(pick['short'])} mm (first row 'this card' above). The fast model of the tables gives {q(lin['twin'])} and {q(lin['short'])} mm.",
          f"- Short tooth pushed 12 mm: the long teeth swing {q(nl_summary(dict(p, start_mm=12.0), 1)['others'])} mm at most.", "",
          "## Which string?", "", "String that is too stiff takes the swing away where it bends. The other long tooth, all else nominal, with real dry losses:", "",
          "| one strand's stiffness, N mm2 | the other long tooth, mm | longer than 5 mm for, s | short tooth, mm |", "|---|---|---|---|"]
    for ei in (0.02, 0.1, 0.35, 0.7, 1.5, 3.0):
        r = nl_summary(dict(p0, string_ei=ei))
        L.append(f"| {ei} | {ex.fmt(float(r['twin'][0]), 1)} | {ex.fmt(float(r['over5_first'][0]), 1)} | {ex.fmt(float(r['short'][0]), 1)} |")
    lim = droop_limit()
    L += ["", f"The droop check: let 6 cm of the string stick out sideways between two fingers. If its end sinks to about 45 degrees or lower, one strand is at most about "
          f"{lim[0]:.2f} / {lim[1]:.2f} / {lim[2]:.2f} N mm2 for string of 0.4 / 0.7 / 1.2 g per metre (Peirce's bending length: stiffness = weight per mm x (half the reach)^3).", "",
          "Effect size modelled, not bench-tested."]
    return L
