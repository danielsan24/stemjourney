#!/usr/bin/env python3
"""Re-estimate grams and hours in experiments/<id>/cad/check_mesh.json with the current
tools/check_mesh.estimate() model, keeping every other field (walls, overhangs, problems) as it is.

Usage: mass_recheck.py MS-1 [MC-1 ...]
Written 2026-10-27 when the estimator's skin model was corrected (judge A, MA-1 round 8).
"""
import json
import os
import sys

import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from check_mesh import estimate  # noqa: E402

CAP_G, CAP_H = 90, 5          # hard caps (HUMAN_DIRECTIVES 9)
TARGET_G, TARGET_H = 72, 3.6  # design target

for exp in sys.argv[1:]:
    p = os.path.join(ROOT, "experiments", exp, "cad", "check_mesh.json")
    d = json.load(open(p))
    g_tot = h_tot = 0.0
    for part in d["parts"]:
        m = trimesh.load(os.path.join(ROOT, part["file"]))
        g, h, _ = estimate(m, 1.24, 0.2)
        part["est_grams"], part["est_hours"] = g, h
        q = part.get("qty_in_episode", 0) or 0
        g_tot += g * q
        h_tot += (h - 0.1) * q          # per-part overhead removed; per-plate overhead added below
    s = d["summary"]
    old = (s.get("total_grams"), s.get("total_hours"))
    s["total_grams"] = round(g_tot, 1)
    s["total_hours"] = round(h_tot + 0.15 * s.get("plates", 1), 2)
    s["within_caps"] = bool(s["total_grams"] <= TARGET_G and s["total_hours"] <= TARGET_H)
    s["within_hard_caps"] = bool(s["total_grams"] <= CAP_G and s["total_hours"] <= CAP_H)
    s["estimator"] = ("tools/check_mesh.py volume model (0.85 mm skin over the whole surface, infill 20 %, "
                      "8 mm3/s) + 0.15 h per plate; revised 2026-10-27; not a slicer")
    s["previous_estimate"] = {"grams": old[0], "hours": old[1], "model": "0.6 mm effective skin (pre-2026-10-27)"}
    json.dump(d, open(p, "w"), indent=1)
    print(exp, "old", old, "new", s["total_grams"], s["total_hours"],
          "within 90%:", s["within_caps"], "within hard caps:", s["within_hard_caps"])
