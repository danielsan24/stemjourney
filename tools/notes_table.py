#!/usr/bin/env python3
"""Regenerate the parts table in experiments/<id>/cad/print_notes.md from check_mesh.json and
cad/notes_rows.json ({"part": ["label", "qty", "orientation"], ...}).  notes_table.py MS-1"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exp = sys.argv[1]; cad = os.path.join(ROOT, "experiments", exp, "cad")
d = json.load(open(os.path.join(cad, "check_mesh.json"))); S = d["summary"]
parts = {os.path.basename(p["file"])[:-4]: p for p in d["parts"]}
rows = json.load(open(os.path.join(cad, "notes_rows.json")))
t = "| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |\n|---|---|---|---|---|---|---|---|---|---|\n"
for k, (nm, q, o) in rows.items():
    p = parts[k]; b = p["bbox_mm"]; fil = rows.get("_filament", {}).get(k, "PLA") if isinstance(rows.get("_filament"), dict) else "PLA"
    t += f"| {nm} | {q} | `out/{k}` | {b[0]:.0f} × {b[1]:.0f} × {b[2]:.1f} | {fil} | {o} | 0.20 mm | stock (15 %) | {p['est_grams']} | {max(0, p['est_hours'] - 0.1):.2f} |\n"
t += f"| **episode total** ({S['plates']} plate{'s' if S['plates'] != 1 else ''}, +0.15 h each) | | | | | | | | **{S['total_grams']} g** (hard cap {S.get('caps',{}).get('grams',90)}; design ≤ {S.get('design_target',{}).get('grams',72)}) | **{S['total_hours']} h** (hard cap {S.get('caps',{}).get('hours',5)}; design ≤ {S.get('design_target',{}).get('hours',3.6)}) |\n"
pn = os.path.join(cad, "print_notes.md"); s = open(pn).read()
s = re.sub(r"\| part \| qty \|.*?\n\n", t + "\n", s, count=1, flags=re.S)
open(pn, "w").write(s)
print(exp, S["total_grams"], S["total_hours"], S["within_caps"])
