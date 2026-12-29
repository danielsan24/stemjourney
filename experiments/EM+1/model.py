"""EM+1 expected-result model: how wide a gap of air a steel paper clip can float across (card).
Read by tools/expect.py and by cad/em_plus_1.py, which asserts that INPUTS equal the CAD. Needs numpy (requirements.txt).

The magnet: two evenly charged discs (Br / mu0), the usual picture of an axially magnetised disc magnet. Steel: nodes joined by links;
every link carries the magnetisation the total field gives it (susceptibility CHI, levelling off at MS), so the clip's own shape, its
length in a fading field, and saturation all come out of one set of equations. The pull is the sum over the clip's magnetic charges.
The clip floats while pull > nudge x weight; "reach" is the widest gap of air, from the stand's underside to the tip of the clip.
homes() draws every assumption at once. Steel sheets in the gap use the same equations. Effect sizes modelled, not bench-tested.
"""
import math
import random

import numpy as np

MU0 = 4e-7 * math.pi
CHI, MS = 300.0, 1.6      # soft steel: susceptibility and saturation (T); the force hardly depends on CHI: assumed, not measured
G = 9.81

META = {
    "exp": "EM+1", "title": "How Far Does the Magnet Reach?",
    "response": "widest gap of air (stand's underside to the tip of the clip) across which one paper clip still floats", "unit": "mm",
    "booklet_says": "One clip floats across a gap of up to about 22 to 28 mm. Paper, card and foil in a 15 mm gap change nothing. "
                    "Two clips: only about 4 mm less, not half.",
}
INPUTS = {   # the first four from the CAD (asserted by cad/em_plus_1.py)
    "skin": {"value": 1.0, "unit": "mm", "note": "wand skin over the magnet (EM-1/cad/em_1.py SKIN)"},
    "floor": {"value": 2.0, "unit": "mm", "note": "floor of the stand's drawer, under the wand"},
    "room": {"value": 100.0, "unit": "mm", "note": "height inside the stand, underside to base"},
    "sheet_gap": {"value": 15.0, "unit": "mm", "note": "gap set for the sheet test"},
    "R": {"value": 12.5, "unit": "mm", "note": "magnet radius (EM-1)"},
    "L": {"value": 5.0, "unit": "mm", "note": "magnet thickness (EM-1)"},
}
ASSUMPTIONS = {
    "Br": {"value": 1.28, "range": (1.17, 1.32), "unit": "T", "source": "strength of the magnet, N35 to N42: maker's classes"},
    "slack": {"value": 0.3, "range": (0.0, 0.8), "unit": "mm", "source": "magnet loose in its pocket, wand not quite flat, print error: assumed"},
    "clip_L": {"value": 33.0, "range": (30.0, 35.0), "unit": "mm", "source": "length of the clip; the card asks for 30 to 35 mm"},
    "wire": {"value": 0.9, "range": (0.8, 1.0), "unit": "mm", "source": "wire of a clip that size: assumed, not measured"},
    "steel": {"value": 0.9, "range": (0.65, 1.1), "unit": "-", "source": "real pull against this model (steel, bends, tilt): assumed, not measured"},
    "extra": {"value": 0.05, "range": (0.01, 0.12), "unit": "g", "source": "knot, hanging string, plastic coat: assumed, not measured"},
    "nudge": {"value": 1.15, "range": (1.0, 1.5), "unit": "-", "source": "the clip lets go early when the hand jerks: pull / weight at that moment; assumed"},
}
NOISE = {"gap": {"sd": 1.5, "unit": "mm", "what": "reading the tip against the lines, eye not level, string not quite still: assumed, not measured"}}


# ---------------------------------------------------------------- magnet and steel
def magnet(Br, R=12.5, L=5.0, nr=8):
    P, Q = [], []
    for z, s in ((0.0, 1), (L, -1)):
        for k in range(nr):
            r0, r1 = R * k / nr, R * (k + 1) / nr
            n = max(6, int(2 * math.pi * (r0 + r1) / 2 / (R / nr)))
            for t in range(n):
                th = 2 * math.pi * (t + 0.5 * (k % 2)) / n
                P.append(((r0 + r1) / 2 * math.cos(th), (r0 + r1) / 2 * math.sin(th), z))
                Q.append(s * Br / MU0 * math.pi * (r1 ** 2 - r0 ** 2) * 1e-6 / n)
    return np.array(P) * 1e-3, np.array(Q)


class Steel:
    """steel below the magnet's face (z = 0, millimetres, z down is negative)"""
    def __init__(self):
        self.N, self.own, self.links, self.tag = [], [], [], []

    def node(self, p, own, tag):
        self.N.append(p); self.own.append(own); self.tag.append(tag)
        return len(self.N) - 1

    def clip(self, top, L=33.0, d=0.9, w=8.0, h=3.0, tag="clip"):
        """a paper clip hanging upright, tip at `top` mm below the magnet's face; returns its grams"""
        s = L / 33.0
        p = [(-w / 2, 10 * s), (-w / 2, 33 * s - 2), (-w / 2 + 2, 33 * s), (w / 2 - 2, 33 * s), (w / 2, 33 * s - 2), (w / 2, 2), (w / 2 - 2, 0),
             (-w / 2 + 3, 0), (-w / 2 + 1.5, 2), (-w / 2 + 1.5, 25 * s), (-w / 2 + 3, 27 * s), (w / 2 - 3, 27 * s), (w / 2 - 1.5, 25 * s),
             (w / 2 - 1.5, 14 * s)]
        P = np.array([(x, 0.0, z - L - top) for x, z in p])
        pts, ln = [P[0]], 0.0
        for a, b in zip(P[:-1], P[1:]):
            q = float(np.linalg.norm(b - a)); ln += q
            n = max(1, int(round(q / h)))
            pts += [a + (b - a) * k / n for k in range(1, n + 1)]
        ids = [self.node(q, 2 / h * math.log(1.2 * h / (d / 2)), tag) for q in pts]
        self.links += [(a, b, math.pi * d * d / 4) for a, b in zip(ids[:-1], ids[1:])]
        return ln * math.pi * d * d / 4 * 7.85e-3

    def disc(self, across, z, t, h=5.0, tag="sheet"):
        """a round steel sheet, level, z mm below the magnet's face"""
        n, at = int(round(across / h)), {}
        for i in range(n):
            for j in range(n):
                x, y = -across / 2 + (i + 0.5) * h, -across / 2 + (j + 0.5) * h
                if math.hypot(x, y) <= across / 2:
                    at[i, j] = self.node((x, y, -z), 3.525 / h, tag)
        for (i, j), a in at.items():
            for b in (at.get((i + 1, j)), at.get((i, j + 1))):
                if b is not None:
                    self.links.append((a, b, t * h))

    def solve(self, mag, rounds=40):
        N = np.array(self.N) * 1e-3
        D = np.linalg.norm(N[:, None] - N[None], axis=2); np.fill_diagonal(D, 1.0)
        K0 = 1 / D; np.fill_diagonal(K0, np.array(self.own) * 1e3); K0 /= 4 * math.pi
        psi = (mag[1] / np.linalg.norm(N[:, None] - mag[0][None], axis=2)).sum(1) / (4 * math.pi)
        a, b = np.array([k[0] for k in self.links]), np.array([k[1] for k in self.links])
        A = np.array([k[2] for k in self.links]) * 1e-6
        ln, m = np.linalg.norm(N[a] - N[b], axis=1), len(a)
        C = np.zeros((len(N), m)); C[a, np.arange(m)] -= 1; C[b, np.arange(m)] += 1
        K, he, c, f = C.T @ K0 @ C, psi[a] - psi[b], np.full(m, CHI), np.zeros(m)
        for _ in range(rounds):
            f1 = np.linalg.solve(K + np.diag(ln / (c * A)), he)
            done = np.max(np.abs(f1 - f)) < 1e-3 * np.max(np.abs(f1))
            f = f1
            if done:
                break
            c = np.sqrt(c * CHI / (1 + CHI * np.abs(f / A) / c / (MS / MU0)))
        self.pos, self.q = N, C @ f
        return self

    def pull(self, mag, tag="clip"):
        """upward pull on the steel with this tag, N, from the magnet and all other steel"""
        t = np.array([x == tag for x in self.tag])
        src, q = np.vstack([mag[0], self.pos[~t]]), np.concatenate([mag[1], self.q[~t]])
        d = self.pos[t][:, None] - src[None]
        return float(MU0 / (4 * math.pi) * (self.q[t][:, None] * q[None] * d[..., 2] / np.linalg.norm(d, axis=2) ** 3).sum())


def clip_pull(z, L=33.0, d=0.9, n=1, Br=1.25, sheet=None):
    """(pull N, grams) of one clip or two hooked together, tip z mm below the magnet's face; sheet = (depth, thickness, across)"""
    s, g = Steel(), 0.0
    for k in range(n):
        g += s.clip(z + k * (L - 3), L, d)
    if sheet:
        s.disc(sheet[2], sheet[0], sheet[1])
    m = magnet(Br)
    return s.solve(m).pull(m), g


# ---------------------------------------------------------------- tables, then fast look-up for thousands of homes
LS, DS, ZS, BR0 = (30.0, 32.5, 35.0), (0.8, 0.9, 1.0), [8.0 + 2.0 * k for k in range(24)], 1.25
_T = {}


def _table(n):
    if n not in _T:
        _T[n] = {(i, j): ([math.log(clip_pull(z, L, d, n)[0]) for z in ZS], clip_pull(20.0, L, d, n)[1])
                 for i, L in enumerate(LS) for j, d in enumerate(DS)}
    return _T[n]


def _mix(p, n):
    """log pull at each ZS, and grams, for this clip"""
    T = _table(n)
    u = min(1.999, max(0.0, (p["clip_L"] - LS[0]) / 2.5)); v = min(1.999, max(0.0, (p["wire"] - DS[0]) / 0.1))
    i, j = int(u), int(v); a, b = u - i, v - j
    w = {(i, j): (1 - a) * (1 - b), (i + 1, j): a * (1 - b), (i, j + 1): (1 - a) * b, (i + 1, j + 1): a * b}
    return [sum(q * T[k][0][m] for k, q in w.items()) for m in range(len(ZS))], sum(q * T[k][1] for k, q in w.items())


def under(p):
    """magnet's face to the stand's underside"""
    return p["skin"] + p["floor"] + p["slack"]


def ratio(p, gap, n=1):
    """pull / weight with the tip `gap` mm of air below the stand's underside"""
    lf, g = _mix(p, n)
    z = min(ZS[-1] - 1e-6, max(ZS[0], gap + under(p))); m = int((z - ZS[0]) / 2.0); t = (z - ZS[m]) / 2.0
    return math.exp(lf[m] * (1 - t) + lf[m + 1] * t) * p["steel"] * (p["Br"] / BR0) ** 2 / ((g + p["extra"]) * G * 1e-3)


def reach(p, n=1):
    lf, g = _mix(p, n)
    need = math.log((g + p["extra"]) * G * 1e-3 * p["nudge"] / (p["steel"] * (p["Br"] / BR0) ** 2))
    for m in range(len(ZS) - 1):
        if lf[m] >= need > lf[m + 1]:
            return ZS[m] + 2.0 * (lf[m] - need) / (lf[m] - lf[m + 1]) - under(p)
    return 0.0 if lf[0] < need else ZS[-1] - under(p)


def base():
    return {k: v["value"] for k, v in {**INPUTS, **ASSUMPTIONS}.items()}


RESULTS = {
    "reach1": ("widest gap, one clip", reach, "mm"),
    "reach2": ("widest gap, two clips hooked together", lambda p: reach(p, 2), "mm"),
    "less": ("two clips: how much less", lambda p: reach(p) - reach(p, 2), "mm"),
    "sheet": ("pull / weight at the gap of the sheet test", lambda p: ratio(p, p["sheet_gap"]), "times"),
    "low": ("clip's lower end above the base at the widest gap", lambda p: p["room"] - reach(p) - p["clip_L"], "mm"),
    "low2": ("the same with two clips", lambda p: p["room"] - reach(p, 2) - 2 * p["clip_L"] + 3, "mm"),
}
NUDGED = 2.0      # a clip pulled with twice its weight stays up when a sheet or a breath moves it a little: assumed


def homes(n=4000, seed=20261229):
    rng, sd = random.Random(seed), NOISE["gap"]["sd"]
    o = {k: [] for k in ("reach1", "reach2", "less", "sheet", "near", "shaky", "low", "low2", "spread")}
    ok = {k: 0 for k in ("floats_past_15", "guess", "sheets_stay", "sheets_stay_near_the_end", "two_less", "two_not_half")}
    for _ in range(n):
        p = base()
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        r = lambda m: [reach(dict(p, nudge=rng.uniform(*ASSUMPTIONS["nudge"]["range"])), m) + rng.gauss(0, sd) for _ in range(3)]
        a3, b3 = sorted(r(1)), sorted(r(2))
        a, b, s = a3[1], b3[1], ratio(p, p["sheet_gap"])
        near = ratio(p, a - 3)
        for k, v in (("reach1", a), ("reach2", b), ("less", a - b), ("sheet", s), ("near", near), ("spread", a3[2] - a3[0]),
                     ("low", p["room"] - a - p["clip_L"]), ("low2", p["room"] - b - 2 * p["clip_L"] + 3)):
            o[k].append(v)
        ok["floats_past_15"] += a > 15
        ok["guess"] += a > 17.5                 # nearest of the three guesses 0, 10 and 25 mm is 25
        ok["sheets_stay"] += s >= NUDGED
        ok["sheets_stay_near_the_end"] += near >= NUDGED
        ok["two_less"] += a - b >= 1.5
        ok["two_not_half"] += b > 0.6 * a
    f = lambda x, q: sorted(x)[int(q * (len(x) - 1))]
    return {**{k: (f(v, .05), f(v, .5), f(v, .95)) for k, v in o.items() if v}, "low2_min": min(o["low2"]), "low_min": min(o["low"]),
            **{k: v / n for k, v in ok.items()}}


def steel_lid(n=150, seed=5):
    """the prepared card's last test: a steel jar lid 70 mm across, 0.15 to 0.25 mm thick, halfway up a gap of 3/4 of the reach. Share of homes
    in which the clip falls, and the pull / weight that is left (5 %, middle, 95 %)"""
    rng, left = random.Random(seed), []
    for _ in range(n):
        p = base()
        for k, v in ASSUMPTIONS.items():
            p[k] = rng.uniform(*v["range"])
        z = 0.75 * reach(p) + under(p)
        F, g = clip_pull(z, p["clip_L"], p["wire"], 1, p["Br"], sheet=(under(p) + 0.375 * reach(p), rng.uniform(0.15, 0.25), 70.0))
        left.append(F * p["steel"] / ((g + p["extra"]) * G * 1e-3))
    s = sorted(left)
    return sum(x < p_n for x, p_n in ((x, 1.0) for x in left)) / n, (s[int(.05 * n)], s[n // 2], s[int(.95 * n)])


def extra(ex, p0, seed):
    h = homes(); share, left = steel_lid()
    t = lambda k: " / ".join(f"{x:.1f}" for x in h[k])
    pc = lambda k: f"{100 * h[k]:.0f} %"
    return ["## Simulated homes (every assumption drawn over its range at once, 4000 homes; three tries, middle number)", "",
            "| what | 5 % / middle / 95 % |", "|---|---|",
            f"| widest gap, one clip, mm | {t('reach1')} |", f"| widest gap, two clips, mm | {t('reach2')} |", f"| two clips: less by, mm | {t('less')} |",
            f"| largest minus smallest of the three tries, mm | {t('spread')} |",
            f"| pull / weight in the 15 mm gap | {t('sheet')} |", f"| pull / weight 3 mm before the end of the reach | {t('near')} |", "",
            "| arrangement | works in |", "|---|---|",
            f"| the clip floats across more than 15 mm | {pc('floats_past_15')} |",
            f"| 'about 25 mm' is the nearest of the three guesses (0, 10, 25 mm) | {pc('guess')} |",
            f"| **this card:** paper, card and foil in a 15 mm gap, the clip stays up although it is nudged (pull at least {NUDGED:.0f} x weight) | {pc('sheets_stay')} |",
            f"| the same test 3 mm before the end of the reach | {pc('sheets_stay_near_the_end')} |",
            f"| the prepared card: a steel jar lid at 3/4 of the reach makes the clip fall | {100 * share:.0f} % |",
            f"| go further: two clips reach at least 1.5 mm less | {pc('two_less')} |",
            f"| go further: two clips still reach more than 0.6 of the gap | {pc('two_not_half')} |", "",
            f"Steel jar lid: the clip is still pulled with {left[0]:.1f} / {left[1]:.1f} / {left[2]:.1f} times its weight (5 % / middle / 95 %). The thin lid is full of "
            "magnetism (saturated) and lets most of this strong magnet's pull through. So the promise 'the lid drops the clip at once' is dropped."]
