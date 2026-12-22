#!/usr/bin/env python3
"""Expected-result models: a light simulation layer (Task D, 2026-11-26).

  P=.venv/bin/python; $P tools/expect.py <id>      print the report and write experiments/<id>/expected.md

What it is for: before anyone prints, estimate how large an experiment's effect is and whether a child can see it
above the noise of a child's measurement. These are estimates with stated assumptions; a human bench test decides
(design/GUIDANCE.md §5.6, design/SIMULATION.md). Standard library only (random, math): results repeat exactly
for a given seed on any machine.

An episode's model is experiments/<id>/model.py. It declares:
  META         {"exp", "title", "response", "unit", "booklet_says"}   the measured response and what the booklet claims
  INPUTS       {name: {"value", "unit", "note"}}                       fixed inputs (counts, sizes from the CAD)
  ASSUMPTIONS  {name: {"value", "range": (lo, hi), "unit", "source"}}  every assumption; source or "assumed, not measured"
  NOISE        {name: {"sd", "unit", "what"}}                          a child's measurement noise
  RESULTS      {name: (label, fn(p) -> float, unit)}                   the expected results, p = inputs + assumptions
  extra(ex)    optional: returns markdown lines (comparisons, factorial designs) using this module's helpers
"""
import importlib.util, math, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAR, MARGINAL = 3.0, 1.5


# ---------------------------------------------------------------- integrator
def rk4(f, y0, t0, t1, dt):
    """Fixed-step classic Runge-Kutta for y' = f(t, y), y a list of floats. Returns [(t, y), ...] including t0.
    The last step is shortened to land on t1."""
    t, y = float(t0), [float(v) for v in y0]
    out = [(t, list(y))]
    n = int(math.ceil((t1 - t0) / dt - 1e-9))
    for i in range(n):
        h = min(dt, t1 - t)
        k1 = f(t, y)
        k2 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k1)])
        k3 = f(t + h / 2, [a + h / 2 * b for a, b in zip(y, k2)])
        k4 = f(t + h, [a + h * b for a, b in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
        t += h
        out.append((t, list(y)))
    return out


# ---------------------------------------------------------------- noise
def _draw(rng, spec):
    """spec: (lo, hi) uniform, or ("normal", sd), or ("normal_rel", rel_sd) applied by the caller."""
    if isinstance(spec, tuple) and len(spec) == 2 and not isinstance(spec[0], str):
        return rng.uniform(spec[0], spec[1])
    raise ValueError(spec)


def stats(xs):
    n = len(xs); m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else 0.0
    s = sorted(xs)
    return {"n": n, "mean": m, "sd": sd, "min": s[0], "max": s[-1], "p05": s[int(0.05 * (n - 1))], "p95": s[int(0.95 * (n - 1))]}


def run_noisy(model, params, noise, n, seed):
    """Evaluate model(p) n times. noise maps a parameter name to a (lo, hi) range drawn uniformly (a part tolerance or an
    unmeasured value) or to ("normal", sd) added to that parameter; the key "_out" adds ("normal", sd) measurement noise to
    the output. A fixed seed gives exactly the same results. Returns stats() plus "values"."""
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        p = dict(params)
        out_sd = 0.0
        for k in sorted(noise):
            spec = noise[k]
            if k == "_out":
                out_sd = spec[1]
            elif spec[0] == "normal":
                p[k] = p[k] + rng.gauss(0.0, spec[1])
            else:
                p[k] = _draw(rng, spec)
        y = model(p)
        if out_sd:
            y += rng.gauss(0.0, out_sd)
        vals.append(y)
    r = stats(vals); r["values"] = vals
    return r


def observable(effect, noise_sd):
    """Ratio of |effect| to the noise and a verdict: 'clear' >= 3, 'marginal' 1.5-3, 'not visible' < 1.5."""
    ratio = abs(effect) / noise_sd if noise_sd > 0 else math.inf
    return ratio, ("clear" if ratio >= CLEAR else "marginal" if ratio >= MARGINAL else "not visible")


def factorial_2x2(model, factor_a, factor_b, params, noise_sd, repeats=3, n=400, seed=1, rel=False):
    """2 x 2 design. factor_a / factor_b = (name, low, high). Each simulated family runs the four combinations `repeats`
    times; every reading gets normal noise (sd = noise_sd, or noise_sd x value if rel, or noise_sd(value) if it is a
    function). Over n simulated families:
    the four cell means, the two main effects and the interaction (half-differences, the usual 2 x 2 contrasts),
    the standard error of each estimate for ONE family, and observable() of each. The build is held at `params`;
    vary assumptions by calling this again with other params (see sensitivity_2x2)."""
    rng = random.Random(seed)
    (na, a0, a1), (nb, b0, b1) = factor_a, factor_b
    cells = {}
    for la, va in (("low", a0), ("high", a1)):
        for lb, vb in (("low", b0), ("high", b1)):
            p = dict(params); p[na] = va; p[nb] = vb
            cells[(la, lb)] = model(p)
    est = {"A": [], "B": [], "AB": []}
    means = {k: [] for k in cells}
    for _ in range(n):
        m = {}
        for k in sorted(cells):
            true = cells[k]
            sd = noise_sd(true) if callable(noise_sd) else (noise_sd * abs(true) if rel else noise_sd)
            m[k] = sum(true + rng.gauss(0.0, sd) for _ in range(repeats)) / repeats
            means[k].append(m[k])
        ll, lh, hl, hh = m[("low", "low")], m[("low", "high")], m[("high", "low")], m[("high", "high")]
        est["A"].append(((hl + hh) - (ll + lh)) / 2)
        est["B"].append(((lh + hh) - (ll + hl)) / 2)
        est["AB"].append(((hh - lh) - (hl - ll)) / 2)
    true_ll, true_lh, true_hl, true_hh = cells[("low", "low")], cells[("low", "high")], cells[("high", "low")], cells[("high", "high")]
    truth = {"A": ((true_hl + true_hh) - (true_ll + true_lh)) / 2, "B": ((true_lh + true_hh) - (true_ll + true_hl)) / 2,
             "AB": ((true_hh - true_lh) - (true_hl - true_ll)) / 2}
    res = {"factor_a": factor_a, "factor_b": factor_b, "repeats": repeats,
           "cells": {f"A {k[0]}, B {k[1]}": cells[k] for k in sorted(cells)},
           "cell_means": {f"A {k[0]}, B {k[1]}": sum(v) / n for k, v in sorted(means.items())}}
    for k in ("A", "B", "AB"):
        s = stats(est[k])
        ratio, verdict = observable(truth[k], s["sd"])
        res[k] = {"true": truth[k], "mean_estimate": s["mean"], "se_one_family": s["sd"], "ratio": ratio, "verdict": verdict}
    return res


def sensitivity_2x2(model, factor_a, factor_b, params, assumptions, noise_sd, repeats=3, n=400, seed=1, rel=False):
    """Run factorial_2x2 at the nominal build and with each assumption at the low and the high end of its range.
    Returns [(label, result)], nominal first; the verdict to trust is the worst one."""
    out = [("nominal", factorial_2x2(model, factor_a, factor_b, params, noise_sd, repeats, n, seed, rel))]
    for k in sorted(assumptions):
        lo, hi = assumptions[k]["range"]
        for tag, v in (("low", lo), ("high", hi)):
            p = dict(params); p[k] = v
            out.append((f"{k} {tag} ({fmt(v)})", factorial_2x2(model, factor_a, factor_b, p, noise_sd, repeats, n, seed, rel)))
    return out


# ---------------------------------------------------------------- report
def fmt(x, d=3):
    if isinstance(x, (int,)) or (isinstance(x, float) and x.is_integer() and abs(x) < 1e6):
        return str(int(x))
    if isinstance(x, float):
        s = f"{x:.{d}g}" if abs(x) < 1e-3 or abs(x) >= 1e4 else f"{x:.{d}f}".rstrip("0").rstrip(".")
        return s if s not in ("-0", "") else "0"
    return str(x)


def factorial_table(res, unit):
    (na, a0, a1), (nb, b0, b1) = res["factor_a"], res["factor_b"]
    L = [f"Factor A = {na} ({fmt(a0)} / {fmt(a1)}), factor B = {nb} ({fmt(b0)} / {fmt(b1)}), {res['repeats']} repeat(s) per run.", "",
         f"| | B low ({fmt(b0)}) | B high ({fmt(b1)}) |", "|---|---|---|",
         f"| A low ({fmt(a0)}) | {fmt(res['cells']['A low, B low'])} {unit} | {fmt(res['cells']['A low, B high'])} {unit} |",
         f"| A high ({fmt(a1)}) | {fmt(res['cells']['A high, B low'])} {unit} | {fmt(res['cells']['A high, B high'])} {unit} |", "",
         "| effect | size | noise (one family, SE) | ratio | verdict |", "|---|---|---|---|---|"]
    for k, nm in (("A", "main effect A"), ("B", "main effect B"), ("AB", "interaction A × B")):
        r = res[k]
        L.append(f"| {nm} | {fmt(r['true'])} {unit} | {fmt(r['se_one_family'])} {unit} | {r['ratio']:.1f} | {r['verdict']} |")
    return L


def factorial_report(model, factor_a, factor_b, params, assumptions, noise_sd, unit, rel=False, bands=((1, "6–8, one try per run"), (3, "9–12, three tries per run")), n=400, seed=1):
    """Markdown for a 2 x 2 design: the nominal table per band, then the interaction verdict with every assumption at the
    low and the high end of its range. The verdict to trust is the worst one (last line)."""
    L = []
    worst = {}
    for reps, label in bands:
        L += [f"### {label}", ""] + factorial_table(factorial_2x2(model, factor_a, factor_b, params, noise_sd, reps, n, seed, rel), unit) + [""]
        L += ["| build | interaction | SE (one family) | ratio | verdict |", "|---|---|---|---|---|"]
        for tag, r in sensitivity_2x2(model, factor_a, factor_b, params, assumptions, noise_sd, reps, n, seed, rel):
            L.append(f"| {tag} | {fmt(r['AB']['true'])} {unit} | {fmt(r['AB']['se_one_family'])} {unit} | {r['AB']['ratio']:.1f} | {r['AB']['verdict']} |")
            if label not in worst or r["AB"]["ratio"] < worst[label][0]:
                worst[label] = (r["AB"]["ratio"], r["AB"]["verdict"], tag)
        L.append("")
    L.append("**Interaction, worst case over the assumption ranges:** " + "; ".join(
        f"{lab}: ratio {w[0]:.1f}, {w[1]} (at {w[2]})" for lab, w in worst.items()) + ".")
    return L, worst


def load_model(exp):
    path = os.path.join(ROOT, "experiments", exp, "model.py")
    spec = importlib.util.spec_from_file_location(f"model_{exp.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def nominal_params(mod):
    p = {k: v["value"] for k, v in mod.INPUTS.items()}
    p.update({k: v["value"] for k, v in mod.ASSUMPTIONS.items()})
    return p


def report(exp, seed=20261126, n=2000):
    mod = load_model(exp)
    M = mod.META; p0 = nominal_params(mod)
    L = [f"# {exp} — expected result (model estimate, not a bench test)", "",
         f"Generated by `tools/expect.py {exp}` from `experiments/{exp}/model.py` (seed {seed}, {n} noisy runs). "
         "These numbers are estimates with stated assumptions; only a human with printed parts can confirm them (design/GUIDANCE.md §5.6).", "",
         f"**Measured response:** {M['response']} ({M['unit']}).", "",
         f"**What the booklet tells the child to expect:** {M['booklet_says']}", "",
         "## Inputs", "| input | value | unit | note |", "|---|---|---|---|"]
    for k, v in mod.INPUTS.items():
        L.append(f"| {k} | {fmt(v['value'])} | {v['unit']} | {v.get('note', '')} |")
    L += ["", "## Assumptions", "| assumption | value | range | unit | source |", "|---|---|---|---|---|"]
    for k, v in mod.ASSUMPTIONS.items():
        L.append(f"| {k} | {fmt(v['value'])} | {fmt(v['range'][0])} – {fmt(v['range'][1])} | {v['unit']} | {v['source']} |")
    L += ["", "## A child's measurement noise", "| measurement | noise (1 sd) | unit | what |", "|---|---|---|---|"]
    for k, v in mod.NOISE.items():
        L.append(f"| {k} | {fmt(v['sd'])} | {v['unit']} | {v['what']} |")
    L += ["", "## Expected results and their sensitivity",
          "Nominal: every assumption at its value. Spread: every assumption drawn uniformly over its range at once (5th–95th percentile). "
          "Sensitivity: the result with one assumption at the low / high end of its range, the others nominal.", "",
          "| result | nominal | spread (p05 – p95) | unit |", "|---|---|---|---|"]
    ranges = {k: v["range"] for k, v in mod.ASSUMPTIONS.items()}
    for i, (rk, (label, fn, unit)) in enumerate(mod.RESULTS.items()):
        r = run_noisy(fn, p0, ranges, n, seed + i)
        L.append(f"| {label} | {fmt(fn(p0))} | {fmt(r['p05'])} – {fmt(r['p95'])} | {unit} |")
    if mod.ASSUMPTIONS:
        L += ["", "| result | " + " | ".join(f"{k} low / high" for k in mod.ASSUMPTIONS) + " |", "|---|" + "---|" * len(mod.ASSUMPTIONS)]
        for rk, (label, fn, unit) in mod.RESULTS.items():
            cells = []
            for k, v in mod.ASSUMPTIONS.items():
                lo = dict(p0); lo[k] = v["range"][0]; hi = dict(p0); hi[k] = v["range"][1]
                cells.append(f"{fmt(fn(lo))} / {fmt(fn(hi))}")
            L.append(f"| {label} | " + " | ".join(cells) + " |")
    if hasattr(mod, "extra"):
        L += [""] + mod.extra(sys.modules[__name__], p0, seed)
    return "\n".join(L) + "\n"


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__); return 2
    exp = sys.argv[1]
    # added in the id rename (2026-11-26): a clear message for an unknown id or an experiment without a model
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import ids as IDS
    why = IDS.explain(exp)
    if why:
        print(f"expect.py: {why}"); return 2
    if not os.path.exists(os.path.join(ROOT, "experiments", exp, "model.py")):
        print(f"expect.py: {exp} ({IDS.tier(exp)}, status {IDS.status(exp)}) has no expected-result model "
              f"(experiments/{exp}/model.py); nothing to compute"); return 2
    txt = report(exp)
    out = os.path.join(ROOT, "experiments", exp, "expected.md")
    open(out, "w").write(txt)
    print(txt, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
