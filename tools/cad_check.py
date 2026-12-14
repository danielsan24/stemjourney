#!/usr/bin/env python3
"""Validate every mesh of an experiment and total the per-episode load.
  cad_check.py MS-1 '{"beam":1,"pan":2,...}' [--flight part1,part2] [--brim part1,part2]
  cad_check.py print/fit_coupon '{"coupon_marble":1,...}'
Writes experiments/<id>/cad/check_mesh.json (or <dir>/check_mesh.json), or the file given with --out PATH (the hand-written
notes of the old summary are still read from check_mesh.json; make cad-check writes to cad/out/ unless WRITE=1); exits 1 if any part fails or caps are exceeded.
A1 mini rule (HUMAN_DIRECTIVES 15 and 18, 2026-11-26): every part, in its print orientation and with the brim its print
notes ask for (--brim), must fit the whole A1 mini printable area in tools/a1mini.py (180 mm, no edge margin). If one does
not, the episode needs a separate A1 mini version, never scaled meshes: this check builds it through the CAD module's
a1mini_build(target_mm) into cad/out/a1mini/parts/, checks that every rebuilt part fits 180 mm, and fails naming the fit
if any entry of the module's A1MINI_FITS differs from its native value by more than 0.01 mm (experiments/STAGE2A_CAD_BRIEF.md
§3). More plates and hours on the A1 mini are accepted; the caps apply to the reference estimate.
Print settings (LESSONS 80): a line of cad/print_notes.md that names the slicer settings, e.g. "Print settings: wall
loops 5, top shell layers 5, bottom shell layers 5, sparse infill 15 %", sets the mass and hours estimate and the tier
line (the same volume model with a solid skin of (2 x wall width + mean top/bottom shell) / 3, wall width 0.42 + 0.45 x
(loops - 1), 0.2 mm per shell layer; stock 2 / 5 / 3 gives the usual 0.85 mm). Episodes passed before build run 7
(tools/ids.py PASSED_BEFORE_R7) keep the stock estimate and get a NOTE with the settings figure.
  --a1mini-only   exit code from the A1 mini result alone (used for synthetic tests whose native parts break the 170 mm envelope)"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capcheck  # noqa: E402
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import a1mini
exp, qty = sys.argv[1], json.loads(sys.argv[2])
brim = set(sys.argv[sys.argv.index("--brim") + 1].split(",")) if "--brim" in sys.argv else set()
flight = set(sys.argv[sys.argv.index("--flight") + 1].split(",")) if "--flight" in sys.argv else set()
# per-part wall override with a recorded reason (rule 23 deviation): --minwall gear15=1.0
minwall = dict(kv.split("=") for kv in sys.argv[sys.argv.index("--minwall") + 1].split(",")) if "--minwall" in sys.argv else {}
cad = a1mini.cad_dir(exp); out = os.path.join(cad, "out")
rows, G, H, ok = [], 0.0, 0.0, True
for f in sorted(glob.glob(os.path.join(out, "*.stl"))):
    nm = os.path.splitext(os.path.basename(f))[0]
    cmd = [sys.executable, os.path.join(ROOT, "tools", "check_mesh.py"), f, "--envelope", "170x170x170", "--json"]
    if nm in flight:
        cmd.append("--flight")
    if nm in minwall:
        cmd += ["--min-wall", minwall[nm]]
    d = json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout)
    d["file"] = os.path.relpath(f, ROOT); d["qty_in_episode"] = qty.get(nm, 0)
    if nm in minwall:
        d["min_wall_override_mm"] = float(minwall[nm])
    a1 = a1mini.fit(d["bbox_mm"], nm in brim); d["a1mini"] = a1
    rows.append(d); ok &= d["ok"]
    G += qty.get(nm, 0) * d["est_grams"]; H += qty.get(nm, 0) * max(0.0, d["est_hours"] - 0.1)  # per-part overhead removed
    d["_footprint"] = d["bbox_mm"][0] * d["bbox_mm"][1] * qty.get(nm, 0)
    print(f"{nm:22s} x{qty.get(nm,0):<2} ok={d['ok']!s:5} {d['est_grams']:6.1f} g {d['est_hours']:5.2f} h wall p05 {d['wall']['p05_mm']} bbox {d['bbox_mm']} {d['problems']}")
import math, re
import ids as IDS


def print_settings(cad_dir):
    """The settings line of cad/print_notes.md -> {walls, top, bottom, infill, line} or None (LESSONS 80)."""
    try:
        lines = open(os.path.join(cad_dir, "print_notes.md"), encoding="utf-8").read().splitlines()
    except OSError:
        return None
    for ln in lines:
        low = ln.lower()
        if not (re.search(r"print settings\s*:", low) or re.search(r"wall loops\s*\*{0,2}\d", low)):
            continue
        num = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, low))
        st = {"walls": num(r"wall loops\s*\*{0,2}(\d+)") or num(r"(\d+)\s*(?:wall loops|walls|perimeters)"),
              "top": num(r"top(?: shell)?(?: layers)?\s*\*{0,2}(\d+)") or num(r"(\d+)\s*\+\s*\d+\s*shell"),
              "bottom": num(r"bottom(?: shell)?(?: layers)?\s*\*{0,2}(\d+)") or num(r"\d+\s*\+\s*(\d+)\s*shell"),
              "infill": num(r"(?:sparse )?infill\s*\*{0,2}(\d+(?:\.\d+)?)\s*%")}
        if any(v is not None for v in st.values()):
            st["line"] = ln.strip()[:200]
            return st
    return None


def settings_skin(st):
    w = 0.42 + 0.45 * ((st.get("walls") or 2) - 1)
    tb = ((st.get("top") or 5) + (st.get("bottom") or 3)) * 0.2 / 2
    return (2 * w + tb) / 3


def settings_estimate(rows, st):
    skin, inf = settings_skin(st), (st.get("infill") or 20) / 100.0
    g = h = 0.0
    for r in rows:
        vol, area, q = r["volume_cm3"] * 1000.0, r.get("area_mm2"), r["qty_in_episode"]
        if area is None:
            return None
        printed = min(vol, area * skin) + (vol - min(vol, area * skin)) * inf
        g += q * printed / 1000.0 * 1.24
        h += q * printed / 8.0 / 3600.0
    return g, h


SETTINGS = print_settings(cad)
SET_EST = settings_estimate(rows, SETTINGS) if SETTINGS else None
# A1 mini: native fit, or a separate version rebuilt from the parametric source with every fit kept (tools/a1mini.py)
nm_ = lambda r: os.path.basename(r["file"])[:-4]
a1_fit = all(r["a1mini"]["fits"] for r in rows)
a1_scale = 1.0   # kept in the summary for the native case; nothing is ever scaled (HUMAN_DIRECTIVES 18)
a1_version = "native" if a1_fit else "separate"
a1_ok, a1_ver = True, None
if not a1_fit:
    for r in rows:
        a = r["a1mini"]
        if not a["fits"]:
            o = a["overshoot_mm"]
            print(f"A1 mini: native {nm_(r)} footprint {a['footprint_mm'][0]} x {a['footprint_mm'][1]} x {a['height_mm']} mm"
                  f"{' with brim' if a['brim'] else ''} exceeds 180 x 180 x 180 by x {o['x']} / y {o['y']} / z {o['z']} mm: building the separate version")
    a1_ver = a1mini.build_version(exp, brim, {nm_(r): r["qty_in_episode"] for r in rows})
    for fr in a1_ver["fits"]:
        vals = ", ".join(f"{k[:-3]} {fr[k]:.3f}" for k in ("reported_mm", "measured_mm") if k in fr)
        print(f"A1 mini fit {fr['name']:18s} native {fr['native_mm']:.3f} mm; A1 mini {vals or '-'} mm; meets {fr['meets']}; {'ok' if fr['ok'] else 'FAIL'}")
    for n, p in a1_ver["parts"].items():
        print(f"A1 mini part {n:18s} x{p['qty']:<2} bbox {p['bbox_mm']} fits={p['a1mini']['fits']}")
    for msg in a1_ver["problems"]:
        print("FAIL " + msg)
    a1_ok = a1_ver["ok"]
    if not a1_ok:
        ok = False
if a1_fit:
    a1_items = [{"name": f"{nm_(r)}#{i}", "w": r["bbox_mm"][0] * a1_scale, "d": r["bbox_mm"][1] * a1_scale,
                 "brim": nm_(r) in brim} for r in rows for i in range(r["qty_in_episode"])]
else:
    a1_items = [{"name": f"{n}#{i}", "w": p["bbox_mm"][0], "d": p["bbox_mm"][1], "brim": n in brim}
                for n, p in a1_ver["parts"].items() for i in range(p["qty"]) if p["a1mini"]["fits"]]
a1_plates = len(a1mini.pack(a1_items)) if a1_items else None
a1_hours = None
if not a1_fit and a1_items:   # hours of the rebuilt parts, same estimator
    a1_hours = 0.0
    for n, p in a1_ver["parts"].items():
        d2 = json.loads(subprocess.run([sys.executable, os.path.join(ROOT, "tools", "check_mesh.py"), os.path.join(ROOT, p["file"]),
                                        "--envelope", "180x180x180", "--json"], capture_output=True, text=True).stdout)
        a1_hours += p["qty"] * max(0.0, d2["est_hours"] - 0.1)
plates = max(1, math.ceil(sum(r.pop("_footprint") for r in rows) * 1.4 / (220 * 200)))
_exp_id = os.path.basename(os.path.normpath(exp))
if SET_EST:
    _g2, _h2 = SET_EST[0], SET_EST[1] + 0.15 * plates
    _msg = (f"print settings line (walls {SETTINGS.get('walls')}, top {SETTINGS.get('top')}, bottom {SETTINGS.get('bottom')}, "
            f"infill {SETTINGS.get('infill')} %): {_g2:.1f} g / {_h2:.2f} h, tier {capcheck.tier(_g2, _h2)[1]} (model estimate)")
    if IDS.is_id(_exp_id) and not IDS.strict_r7(_exp_id):
        print("NOTE " + _msg + "; stock estimate kept (passed before build run 7)")
        SET_EST = None
    else:
        print("settings " + _msg)
H += 0.15 * plates   # heat-up, levelling and travel overhead per plate (print job)
if SET_EST:   # LESSONS 80: the settings line sets the estimate and the tier line
    G, H = SET_EST[0], SET_EST[1] + 0.15 * plates
# No slicer is available in this environment (QUESTIONS Q-004): estimates are volume-based
# (0.85 mm solid skin over the whole surface + 20 % infill at 8 mm3/s; revised 2026-10-27), so designs aim at the 72 g / 3.6 h target; hard cap 90 g / 5 h (HUMAN_DIRECTIVES 9).
DESIGN = 0.90
summary = {"exp": exp, "total_grams": round(G, 1), "total_hours": round(H, 2), "plates": plates, "all_parts_ok": ok,
           "caps": {"grams": 90, "hours": 5}, "design_target": {"grams": 72, "hours": 3.6},
           "within_caps": G <= 72 and H <= 3.6, "within_hard_caps": G <= 90 and H <= 5,
           "print_tier": capcheck.tier(G, H)[1], "print_points": capcheck.tier(G, H)[0],
           "a1mini": {"all_parts_fit": a1_fit, "version": a1_version, "scale": a1_scale, "plates": a1_plates,
                      "total_hours": (round((H - 0.15 * plates) * a1_scale ** 2 + 0.15 * a1_plates, 2) if a1_fit else
                                      round(a1_hours + 0.15 * a1_plates, 2)) if a1_plates else None,
                      "edge_margin_mm": a1mini.A1MINI["edge_margin_mm"], "more_plates_accepted": True,
                      "printable_mm": [*a1mini.A1MINI["bed_mm"], a1mini.A1MINI["height_mm"]], "brim_parts": sorted(brim),
                      "worst_part": min(((os.path.basename(r["file"])[:-4], min(r["a1mini"]["margin_mm"].values())) for r in rows), key=lambda t: t[1]) if rows else None,
                      "source": a1mini.A1MINI["source"], "checked": a1mini.A1MINI["checked"], "sliced": False,
                      **({} if a1_fit else {"version_ok": a1_ok, "module": a1_ver["module"], "fits": a1_ver["fits"],
                                            "problems": a1_ver["problems"]})},
           **({"print_settings": SETTINGS} if SET_EST else {}),
           "estimator": "tools/check_mesh.py volume model (0.85 mm skin over the whole surface, infill 20 %, 8 mm3/s; revised 2026-10-27 after judge A found the old 0.6 mm-effective skin under-counted) + 0.15 h per plate; not a slicer"}
_prev = os.path.join(cad, "check_mesh.json")
if os.path.exists(_prev):   # keep hand-written notes in the old summary (e.g. MC-3 previous_estimate, caps_note, estimator text)
    try:
        _old = json.load(open(_prev)).get("summary", {})
        summary = {**{k: v for k, v in _old.items() if k not in summary or k == "estimator"}, **{k: v for k, v in summary.items() if k != "estimator" or "estimator" not in _old}}
    except Exception:
        pass
_dest = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(cad, "check_mesh.json")
os.makedirs(os.path.dirname(os.path.abspath(_dest)), exist_ok=True)
json.dump({"summary": summary, "parts": rows}, open(_dest, "w"), indent=1)
print(summary)
print(f"A1 mini: all parts fit = {a1_fit}; version = {a1_version} ({'x1' if a1_fit else ('fits kept' if a1_ok else 'FAILED')}); plates = {a1_plates}; hours on A1 mini plates = {summary['a1mini']['total_hours']}; tightest part {summary['a1mini']['worst_part']}")
if "--a1mini-only" in sys.argv:
    sys.exit(0 if a1_ok and (a1_fit or a1_ver["ok"]) else 1)
# HUMAN_DIRECTIVES 25 (2026-12-03): weight and time are a penalized cost, not a stop. The stop is the bed: every part
# passes the mesh checks and fits (all_parts_ok), and the 180 mm plates or the separate 180 mm design exist.
print(f"print tier: {summary['print_tier']} ({summary['print_points']} point(s)): {summary['total_grams']} g / {summary['total_hours']} h; "
      + (capcheck.tier_record_missing(exp, summary['total_grams'], summary['total_hours']) or "nothing missing in the spec"))
sys.exit(0 if ok and a1_ok and (a1_fit or a1_ver["ok"]) else 1)
