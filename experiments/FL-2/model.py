"""FL-2 expected-result model: float or sink of a sealed tube whose outside size (volume) the child changes with a
sliding cap while its weight (mass) stays the same (Task D, 2026-11-26). Read by tools/expect.py; changes nothing in
the CAD or booklet. Stage 1 design values (spec §6, §13); Stage 2A replaces the INPUTS with the CAD's numbers
(cad/oracle.json) and re-runs `tools/expect.py FL-2`.

Physics. Fully under water, the water pushes up with the weight of the water the tube's outside pushes aside:
rho * V (g, V in ml). The net pull down is M - rho * V. Positive: it sinks; negative: it rises and floats with part of
the cap above the water (the part above holds (rho*V - M)/rho ml). Near zero it drifts slowly: "hover". The switch mark
is the scale reading where M = rho * V. Drift speed from the drag balance F = 0.5 * rho * Cd * A * v^2 on the cap's end
face (axial motion of a short cylinder). A leak at the seam adds water inside: the mass goes up at the leak rate, the
outside size stays the same.
"""
import math

META = {
    "exp": "FL-2", "title": "Float, Sink or Hover?",
    "response": "whether the tube sinks or floats at a cap setting, and the scale reading (ml) where it changes from sinking to floating",
    "unit": "g (net pull down) and ml (switch mark)",
    "booklet_says": "same two pods at every mark: cap in (about 140 ml) sinks, cap out (about 180 ml) floats; it changes from "
                    "sinking to floating near the mark equal to the tube's grams (160 g, about 160 ml); near that mark it drifts "
                    "slowly, and a leaky seam makes it sink after a while (spec §6, §13).",
}

INPUTS = {
    "mass_g": {"value": 160.0, "unit": "g", "note": "tube + cap + 2 pods + 1 turn of tape, set by the adult on the kitchen scale (spec §7 prep)"},
    "v_in_ml": {"value": 141.9, "unit": "ml", "note": "outside volume, cap pushed fully on (as-built CAD, cad/oracle.json v_in)"},
    "area_mm2": {"value": 1661.9, "unit": "mm²", "note": "cup outside cross-section, Ø46: ml added per mm the cap is pulled out = area / 1000"},
    "travel_mm": {"value": 22.9, "unit": "mm", "note": "cap pull-out from fully on to the top mark (as-built CAD, oracle cap_travel_mm 22.91; 14.7 mm overlap kept)"},
    "end_area_mm2": {"value": 1995.0, "unit": "mm²", "note": "cap end face Ø50.4, for the drift speed"},
    "rho": {"value": 0.998, "unit": "g/ml", "note": "tap water at about 20 °C"},
}

ASSUMPTIONS = {
    "scale_err_g": {"value": 0.0, "range": (-2.0, 2.0), "unit": "g", "source": "kitchen scale reading 1 g steps plus glue and tape added after weighing: assumed, not measured"},
    "vol_err_ml": {"value": 0.0, "range": (-2.5, 2.5), "unit": "ml", "source": "printed diameter ±0.2 mm and length ±0.3 mm on the outside volume: assumed, not measured"},
    "cd": {"value": 1.0, "range": (0.8, 1.2), "unit": "–", "source": "drag coefficient of a short cylinder moving along its axis, Re about 10^3–10^4 (textbook range); assumed, not measured"},
    "leak_ml_min": {"value": 0.5, "range": (0.0, 2.0), "unit": "ml/min", "source": "water through a badly pressed tape seam at 15 cm depth: assumed, not measured"},
}

NOISE = {
    "scale reading": {"sd": 1.0, "unit": "ml", "what": "a child reading the cap edge against marks every 2 ml (about 1.2 mm apart): assumed, not measured"},
    "float or sink call": {"sd": 1.0, "unit": "g", "what": "net pull below which a child cannot tell sinking slowly from floating in 15 s of watching: assumed, not measured"},
}


def vol(p, d_mm):
    return p["v_in_ml"] + p["vol_err_ml"] + p["area_mm2"] * d_mm / 1000.0


def mass(p):
    return p["mass_g"] + p["scale_err_g"]


def net(p, d_mm):
    """net pull down in g (positive: sinks)"""
    return mass(p) - p["rho"] * vol(p, d_mm)


def v_out(p):
    return vol(p, p["travel_mm"])


def switch_ml(p):
    """scale reading where the tube changes from sinking to floating (the scale is labelled with the nominal volume)"""
    return mass(p) / p["rho"] - p["vol_err_ml"]


def speed_cm_s(p, f_g):
    f = abs(f_g) * 9.81e-3                     # N
    a = p["end_area_mm2"] * 1e-6               # m²
    return 100.0 * math.sqrt(2.0 * f / (1000.0 * p["cd"] * a))


def minutes_to_sink(p, margin_g):
    """minutes a tube that floats by margin_g takes to start sinking through a leaking seam"""
    return math.inf if p["leak_ml_min"] <= 0 else margin_g / (p["leak_ml_min"] * p["rho"])


RESULTS = {
    "v_in": ("outside volume, cap in", lambda p: vol(p, 0.0), "ml"),
    "v_out": ("outside volume, cap out (top mark)", v_out, "ml"),
    "net_in": ("net pull down, cap in (positive: sinks)", lambda p: net(p, 0.0), "g"),
    "net_out": ("net pull down, cap out (negative: floats)", lambda p: net(p, p["travel_mm"]), "g"),
    "switch": ("switch mark (sinks below, floats above)", switch_ml, "ml"),
    "speed_in": ("sinking speed, cap in", lambda p: speed_cm_s(p, net(p, 0.0)), "cm/s"),
    "speed_near": ("drift speed 1 g from the switch", lambda p: speed_cm_s(p, 1.0), "cm/s"),
    "leak_near": ("minutes until a tube floating by 2 g sinks through a leaking seam", lambda p: minutes_to_sink(p, 2.0), "min"),
    "leak_out": ("minutes until the cap-out tube sinks through a leaking seam", lambda p: minutes_to_sink(p, -net(p, p["travel_mm"])), "min"),
    "ml_per_mm": ("ml added per mm the cap is pulled out", lambda p: p["area_mm2"] / 1000.0, "ml/mm"),
}


def extra(ex, p0, seed):
    sd_call = NOISE["float or sink call"]["sd"]
    sd_read = NOISE["scale reading"]["sd"]
    spread = math.sqrt(2.0 ** 2 + 2.5 ** 2)          # worst-case mass and volume errors added in quadrature, g
    L = ["## What a child can tell apart", "",
         "| comparison | effect | noise | ratio | verdict |", "|---|---|---|---|---|"]
    rows = [("cap in sinks (net pull down vs zero)", net(p0, 0.0), math.hypot(sd_call, spread), "g"),
            ("cap out floats (net pull up vs zero)", net(p0, p0["travel_mm"]), math.hypot(sd_call, spread), "g"),
            ("cap in vs cap out, same pods (6–8 contrast)", net(p0, 0.0) - net(p0, p0["travel_mm"]), math.sqrt(2) * math.hypot(sd_call, spread), "g"),
            ("switch mark vs the tube's grams (9–12: does the switch sit at the mass?)", 0.0 + 1e-9, sd_read, "ml"),
            ("switch mark vs 'weight alone decides' (no switch inside the scale: distance to the nearer end)",
             min(switch_ml(p0) - vol(p0, 0.0), v_out(p0) - switch_ml(p0)), math.hypot(sd_read, spread), "ml")]
    for name, eff, noise, unit in rows:
        r, v = ex.observable(eff, noise)
        L.append(f"| {name} | {ex.fmt(eff)} {unit} | {ex.fmt(noise)} {unit} | {r:.1f} | {v} |")
    L += ["", "Reading the rows. The cap-in and cap-out results are each about 20 g from the switch, so neither the kitchen scale, the "
          "print's volume error nor a child's call can flip them: 'clear'. The switch-mark row compares the switch with the tube's grams; "
          "its effect is 0 by design (the 9–12 claim is that they are equal), so 'not visible' is the expected answer there, and what "
          "matters is the spread of the switch reading: about ±3 ml (scale error and print error), which the booklet states as "
          "'about 155 to 165 ml'. The last row shows the switch lies well inside the scale, so a child sliding the cap one mark at a "
          "time will meet it.",
          "",
          "Hover. One gram from the switch the tube still drifts at about 10 cm/s (drag on the end face): a true hover needs the "
          "grams and the ml equal to well under 1 g, which 2 ml marks cannot set. The booklet therefore asks the child to find the "
          "pair of marks where it changes from sinking to floating, and calls the slow drift there 'nearly hover'. This is the "
          "designed productive failure: Mira's 'exact' setting drifts, and a leaking seam (about 0.5 ml/min assumed) makes a tube "
          "that only just floats sink within a few minutes, while the cap-out tube (about 20 g to spare) keeps floating for far "
          "longer than the session.",
          "",
          "Effect size modelled, not bench-tested. All assumptions are assumed, not measured."]
    return L
