"""MC+1 expected-result model: does the bottle stay up when the child lets go of the handle, and does it come down when the click arm is off the teeth?
Read by tools/expect.py; imported by cad/mc_plus_1.py, which takes every size that matters for the effect from here.

Physics. The string goes from the bottle up over a round nose (friction: capstan rule) to a drum of radius R_DRUM. The drum turns on a post.
Lifting: the nose adds friction to the load. Let go: the nose takes some of the load off the drum; what is left tries to turn the winder back.
Click arm on the teeth: the winder turns back until the next tooth stands against the arm (0 to 1 click), then it stops.
Click arm off: it runs back when the string's turning effect beats the friction on the post and under the winder.
"""
import math
import random

G0 = 9.81e-3   # N per gram

# ---- sizes (mm); the CAD reads them from here ----
R_DRUM = 12.0          # drum, bare
R_POST = 7.0           # post the winder turns on
R_THRUST = 9.5         # mean radius of the ring the winder rests on
R_KNOB = 28.0          # middle of the winder to the middle of the handle
Z_PUSH = 56.0          # height above the table where a child pushes the handle
TEETH = 12
R_TIP, R_ROOT = 24.5, 22.0      # toothed wheel
ARM_L, ARM_T, ARM_H = 40.0, 1.6, 9.8    # click arm: length to its tip, thickness, height
ARM_GAP = 0.25         # tip of the arm to the bottom of the gap between two teeth, at rest
WRAP = math.radians(95)         # how far the string bends round the nose
X_EDGE, X_STRING, X_BACK, X_CG, Y_SIDE = 50.0, 60.0, -88.0, -8.0, 38.0   # table edge, hanging string, back of the base, centre of mass, half width
INERTIA = 4500.0       # winder about its axis, g mm2 (assembly_checks compares it with the solid)
WINDER_G, BASE_G = 12.0, 30.0   # from the slicer's total (43 g with the pin), split as in cad/check_mesh.json

META = {
    "exp": "MC+1", "title": "The Click-Click Crane",
    "response": "how far the bottle sinks after the child lets go of the handle",
    "unit": "mm",
    "booklet_says": "With the click arm on the teeth the bottle stays up: it sinks by less than one click. With the click arm off the teeth it goes down.",
}
INPUTS = {
    "arm_off": {"value": 0, "unit": "", "note": "0 = click arm on the teeth, 1 = click arm held off the teeth"},
    "lift_turns": {"value": 2, "unit": "turns", "note": "how far the card lifts the bottle, counted from the moment it leaves the floor"},
}
_A = lambda v, lo, hi, u, s: {"value": v, "range": (lo, hi), "unit": u, "source": s}
ASSUMPTIONS = {
    "water": _A(150, 100, 250, "g", "water in the bottle; the card says about 150 ml"),
    "bottle": _A(20, 10, 35, "g", "empty 0.5 l plastic bottle with its cap: assumed, not measured"),
    "mu_nose": _A(0.28, 0.12, 0.45, "-", "string on printed plastic: assumed, not measured"),
    "mu_post": _A(0.30, 0.15, 0.50, "-", "printed plastic on printed plastic: assumed, not measured"),
    "string_d": _A(1.2, 1.0, 1.5, "mm", "thickness of the string the card allows"),
    "pile": _A(0.5, 0.0, 1.8, "layers", "how many layers of string already lie under the one being wound: assumed"),
    "E": _A(2300, 1600, 3200, "MPa", "stiffness of printed PLA along the layers: assumed"),
    "err": _A(0.0, -0.15, 0.15, "mm", "machine variation of every surface"),
    "play": _A(0.0, -0.3, 0.3, "mm", "the winder sits this much off its middle towards or away from the click arm (play on the post)"),
    "stop": _A(0.5, 0.0, 1.0, "clicks", "where between two teeth the child lets go"),
    "tape": _A(8.0, 3.0, 20.0, "N", "what one strip of tape holds against lifting: assumed, not measured"),
    "hand": _A(10.0, 4.0, 25.0, "N", "how hard the child's other hand presses on the back of the base: assumed"),
}
NOISE = {"sink": {"sd": 5.0, "unit": "mm", "what": "a child sees by eye how far the bottle has moved, a ruler beside it: assumed, not measured"}}


def r_eff(p):
    return R_DRUM + p["string_d"] * (0.5 + p["pile"])


def rise_turn(p):
    """mm the bottle rises in one turn of the handle"""
    return 2 * math.pi * r_eff(p)


def click_mm(p):
    return rise_turn(p) / TEETH


def load(p):
    return (p["water"] + p["bottle"]) * G0


def back_torque(p):
    """N mm that turns the winder back when nobody holds it and the arm is off the teeth; below 0: friction holds it"""
    t = load(p) * math.exp(-p["mu_nose"] * WRAP)
    return t * r_eff(p) - p["mu_post"] * (t * R_POST + WINDER_G * G0 * R_THRUST)


def bite(p):
    """mm of tooth the tip of the arm stands behind"""
    return (R_TIP - R_ROOT) - ARM_GAP - abs(p["play"]) - 2 * max(0.0, p["err"])


def arm_k(p):
    return 3 * p["E"] * (ARM_H * ARM_T ** 3 / 12) / ARM_L ** 3


def push(p):
    """N on the handle while lifting, at the highest point of a click"""
    t = load(p) * math.exp(p["mu_nose"] * WRAP)
    f = arm_k(p) * (R_TIP - R_ROOT - ARM_GAP)
    ramp = math.atan((R_TIP - R_ROOT) / (2 * math.pi * R_TIP / TEETH - 1.5)) + math.atan(p["mu_post"])
    return (t * r_eff(p) + p["mu_post"] * (t * R_POST + WINDER_G * G0 * R_THRUST) + f * math.tan(ramp) * R_TIP) / R_KNOB


def straight_up(p):
    return load(p)


def sink(p):
    whole = p["lift_turns"] * rise_turn(p)
    if back_torque(p) <= 0:
        return 0.0
    if p["arm_off"] or bite(p) < 0.8:
        return whole
    return p["stop"] * click_mm(p)


def lift_reserve(p, tape=0, hand=0):
    """sideways push on the handle (N) that starts to tip the base: over its side, or over the table edge"""
    w = (WINDER_G + BASE_G) * G0
    side = (w * Y_SIDE + load(p) * (Y_SIDE - 12) + tape * p["tape"] * Y_SIDE + hand * p["hand"] * Y_SIDE) / Z_PUSH
    edge = (w * (X_EDGE - X_CG) + (tape * p["tape"] + hand * p["hand"]) * (X_EDGE + 70) - load(p) * (X_STRING - X_EDGE)) / Z_PUSH
    return min(side, edge)


RESULTS = {
    "sink_on": ("bottle sinks after letting go, click arm on the teeth", lambda p: sink({**p, "arm_off": 0}), "mm"),
    "sink_off": ("bottle goes down, click arm off the teeth", lambda p: sink({**p, "arm_off": 1}), "mm"),
    "rise_turn": ("bottle rises in one turn", rise_turn, "mm"),
    "click": ("bottle rises in one click", click_mm, "mm"),
    "push": ("push on the handle while lifting", push, "N"),
    "straight": ("the same bottle pulled straight up", straight_up, "N"),
    "bite": ("tooth behind the tip of the arm", bite, "mm"),
}


def nominal():
    p = {k: v["value"] for k, v in INPUTS.items()}
    p.update({k: v["value"] for k, v in ASSUMPTIONS.items()})
    return p


def draw(rng):
    p = nominal()
    for k, a in ASSUMPTIONS.items():
        p[k] = rng.uniform(*a["range"])
    return p


def homes(n=4000, seed=20261230):
    rng = random.Random(seed)
    return [draw(rng) for _ in range(n)]


def table(rows):
    pct = lambda f: round(100 * sum(1 for p in rows if f(p)) / len(rows), 1)
    q = lambda f: [round(sorted(f(p) for p in rows)[int(x * (len(rows) - 1))], 1) for x in (.05, .5, .95)]
    return {
        "stays, arm on": pct(lambda p: sink(p) <= click_mm(p)),
        "goes down, arm off": pct(lambda p: sink({**p, "arm_off": 1}) > 50),
        "goes down, arm off, all friction doubled": pct(lambda p: sink({**p, "arm_off": 1, "mu_nose": 2 * p["mu_nose"], "mu_post": 2 * p["mu_post"]}) > 50),
        "goes down, arm off, empty bottle": pct(lambda p: sink({**p, "arm_off": 1, "water": 0}) > 50),
        "stays, arm on, but the arm printed 1.5 mm too far out": pct(lambda p: bite(p) - 1.5 >= 0.8),
        "both, a clear difference": pct(lambda p: sink(p) <= click_mm(p) and sink({**p, "arm_off": 1}) - sink(p) > 50),
        "lifting: base alone stays down": pct(lambda p: lift_reserve(p) > 1.5 * push(p)),
        "lifting: base with two strips of tape": pct(lambda p: lift_reserve(p, 2) > 1.5 * push(p)),
        "lifting: two strips of tape and a hand": pct(lambda p: lift_reserve(p, 2, 1) > 1.5 * push(p)),
        "nobody touches it: the base does not tip over the edge": pct(lambda p: lift_reserve(p) > 0),
        "handle needs less push than the bare string": pct(lambda p: push(p) < load(p)),
        "sink mm": q(sink), "one turn mm": q(rise_turn), "two turns mm": q(lambda p: 2 * rise_turn(p)), "one click mm": q(click_mm),
        "push N": q(push), "bite mm": q(bite), "back torque N mm": q(back_torque),
        "push that tips the base, two strips and a hand N": q(lambda p: lift_reserve(p, 2, 1)),
    }


def runaway(p=None):
    """nobody holds the handle and the arm is held off: speed of the handle (m/s) when the bottle lands, and the energy of the winder (J)"""
    p = p or nominal()
    h = p["lift_turns"] * rise_turn(p)
    inertia = INERTIA
    m = p["water"] + p["bottle"]
    a = back_torque(p) / (inertia + m * r_eff(p) ** 2) * 1e6       # rad/s2 (N mm / (g mm2) = 1e6 /s2)
    w = math.sqrt(2 * a * h / r_eff(p))
    return w * R_KNOB / 1000, 0.5 * inertia * 1e-9 * w * w


def extra(ex, p0=None, seed=None):
    rows = homes()
    L = [f"## {len(rows)} simulated homes, every assumption varied at once", "", "| what | result |", "|---|---|"]
    for k, v in table(rows).items():
        L.append(f"| {k} | {v} % |" if isinstance(v, float) else f"| {k}, 5th / middle / 95th | {v[0]} / {v[1]} / {v[2]} |")
    v, e = runaway()
    L += ["", f"Handle let go with the arm held off (the card never does this): the handle passes at up to {v:.1f} m/s, the winder carries {e*1000:.0f} mJ.", ""]
    return L


if __name__ == "__main__":
    for k_, v_ in table(homes()).items():
        print(k_, v_)
    print("runaway m/s, J", runaway())
