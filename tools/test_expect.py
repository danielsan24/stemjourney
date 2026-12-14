#!/usr/bin/env python3
"""Tests for tools/expect.py against closed-form answers. No test framework needed:
  P=.venv/bin/python; $P tools/test_expect.py      exits 1 if any check fails."""
import math, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import expect as ex

RESULTS = []


def check(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")


def crossings(traj, idx=0):
    """times at which y[idx] crosses zero going upwards, linearly interpolated"""
    out = []
    for (t0, y0), (t1, y1) in zip(traj, traj[1:]):
        if y0[idx] < 0 <= y1[idx]:
            out.append(t0 + (t1 - t0) * (-y0[idx]) / (y1[idx] - y0[idx]))
    return out


# 1. small-angle pendulum period, within 0.5 %
g, L = 9.81, 0.50
T0 = 2 * math.pi * math.sqrt(L / g)
tr = ex.rk4(lambda t, y: [y[1], -(g / L) * math.sin(y[0])], [0.0, 0.05 * math.sqrt(g / L)], 0.0, 10 * T0, T0 / 400)
c = crossings(tr)
T = (c[-1] - c[0]) / (len(c) - 1)
err = abs(T - T0) / T0
check("pendulum period (small angle)", err < 0.005, f"T = {T:.5f} s, 2π√(L/g) = {T0:.5f} s, error {err * 100:.3f} %")

# 2. drag-free projectile range, within 0.5 %
v0, ang = 6.0, math.radians(35)
tr = ex.rk4(lambda t, y: [y[2], y[3], 0.0, -g], [0.0, 0.0, v0 * math.cos(ang), v0 * math.sin(ang)], 0.0, 2.0, 0.001)
R = None
for (t0, y0), (t1, y1) in zip(tr[1:], tr[2:]):
    if y0[1] >= 0 > y1[1]:
        R = y0[0] + (y1[0] - y0[0]) * y0[1] / (y0[1] - y1[1]); break
R0 = v0 ** 2 * math.sin(2 * ang) / g
err = abs(R - R0) / R0
check("projectile range (no drag)", err < 0.005, f"R = {R:.5f} m, v²sin2θ/g = {R0:.5f} m, error {err * 100:.3f} %")

# 3. RK4 energy conservation, frictionless oscillator over 10 periods, within 0.1 %
k_, m_ = 4.0, 0.25
w = math.sqrt(k_ / m_); P = 2 * math.pi / w
tr = ex.rk4(lambda t, y: [y[1], -(k_ / m_) * y[0]], [0.1, 0.0], 0.0, 10 * P, P / 100)
E = [0.5 * k_ * y[0] ** 2 + 0.5 * m_ * y[1] ** 2 for _, y in tr]
drift = max(abs(e - E[0]) for e in E) / E[0]
check("RK4 energy, frictionless oscillator, 10 periods", drift < 0.001, f"max energy drift {drift * 100:.4f} %")

# 4. 2x2 with a known built-in interaction, recovered within its noise
def toy(p):
    return 10.0 + 3.0 * p["a"] + 2.0 * p["b"] + 4.0 * p["a"] * p["b"]
res = ex.factorial_2x2(toy, ("a", 0.0, 1.0), ("b", 0.0, 1.0), {"a": 0.0, "b": 0.0}, noise_sd=0.8, repeats=3, n=600, seed=7)
true_ab = ((toy({"a": 1, "b": 1}) - toy({"a": 0, "b": 1})) - (toy({"a": 1, "b": 0}) - toy({"a": 0, "b": 0}))) / 2   # = 2.0
r = res["AB"]
ok = abs(r["mean_estimate"] - true_ab) <= 3 * r["se_one_family"] / math.sqrt(600) + 1e-9 and abs(r["true"] - true_ab) < 1e-12
check("2x2 built-in interaction recovered", ok and r["verdict"] == "clear",
      f"true {true_ab}, mean estimate {r['mean_estimate']:.3f} ± {r['se_one_family']:.3f} (one family), verdict {r['verdict']}")

# 5. 2x2 with no interaction reported as "not visible"
def additive(p):
    return 10.0 + 3.0 * p["a"] + 2.0 * p["b"]
res0 = ex.factorial_2x2(additive, ("a", 0.0, 1.0), ("b", 0.0, 1.0), {"a": 0.0, "b": 0.0}, noise_sd=0.8, repeats=3, n=600, seed=7)
check("2x2 without interaction is 'not visible'", res0["AB"]["verdict"] == "not visible" and res0["A"]["verdict"] == "clear",
      f"interaction {res0['AB']['true']:.3f}, ratio {res0['AB']['ratio']:.2f}, verdict {res0['AB']['verdict']}; main effect A {res0['A']['verdict']}")

# 6. same seed, byte-identical output
def once():
    r1 = ex.run_noisy(lambda p: p["x"] * 2 + p["y"], {"x": 1.0, "y": 0.0}, {"x": (0.9, 1.1), "y": ("normal", 0.1), "_out": ("normal", 0.05)}, 500, 42)
    r2 = ex.factorial_2x2(toy, ("a", 0.0, 1.0), ("b", 0.0, 1.0), {"a": 0.0, "b": 0.0}, 0.8, 3, 200, 42)
    return repr((r1, r2)).encode()
a, b = once(), once()
check("same seed gives byte-identical results (in-process)", a == b, f"{len(a)} bytes compared")
outs = [subprocess.run([sys.executable, os.path.join(ROOT, "tools", "expect.py"), "MC-1"], capture_output=True).stdout for _ in range(2)]
check("same seed gives byte-identical output (command line, MC-1)", outs[0] == outs[1] and len(outs[0]) > 100, f"{len(outs[0])} bytes compared")

# 7. observable thresholds
check("observable thresholds", [ex.observable(e, 1.0)[1] for e in (3.0, 2.99, 1.5, 1.49)] == ["clear", "marginal", "marginal", "not visible"],
      "3 → clear, 1.5–3 → marginal, < 1.5 → not visible")

fails = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(fails)} of {len(RESULTS)} checks passed")
sys.exit(1 if fails else 0)
