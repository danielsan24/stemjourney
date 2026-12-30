#!/usr/bin/env python3
"""Write release/YEAR_BOM.md and print/print_queue.md from the episode files (U4.9).

Sources: experiments/selection.json (journey order), experiments/<id>/status.json,
experiments/<id>/cad/check_mesh.json (built items: grams, hours, parts),
experiments/<id>/spec.md front matter (prepared items: estimates), release/topup_ledger.csv.
"""
import csv
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capcheck import has_shrink_pass, NEEDS_SHRINK_LABEL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUDGET = 40.0  # HUMAN_DIRECTIVES 28 (was 25.0)
MARGIN_H = 3.6   # design target (HUMAN_DIRECTIVES 9)
H_FACTOR = 1.22  # corrected/old hours ratio seen on the built items
MARGIN_G = 72.0  # design target (HUMAN_DIRECTIVES 9)
CAP_G, CAP_H = 90.0, 5.0  # hard per-episode caps (HUMAN_DIRECTIVES 9; GUIDANCE §5.3)
WEEK_CAP_H = 5.0  # hard per-week cap (GUIDANCE §5.3; JOURNEY §4: Core + side-quest)
S = json.load(open(os.path.join(ROOT, "experiments", "selection.json")))

# Item titles come from each spec's front matter (original names). selection.json keeps the research-stage
# candidate titles, which can contain source or product names (licence review U4.8, rule 37).
def _spec_title(e):
    try:
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', open(os.path.join(ROOT, "experiments", e, "spec.md"), encoding="utf-8").read(), re.M)
        return m.group(1) if m else None
    except OSError:
        return None
for _k in ("core", "optional"):
    for _x in S.get(_k, []):
        _x["title"] = _spec_title(_x["exp"]) or _x["title"]


def status(e):
    try:
        return json.load(open(os.path.join(ROOT, "experiments", e, "status.json"))).get("status", "prepared")
    except Exception:
        return "prepared"


def mesh(e):
    p = os.path.join(ROOT, "experiments", e, "cad", "check_mesh.json")
    return json.load(open(p)) if os.path.exists(p) else None


def spec_front(e, key):
    p = os.path.join(ROOT, "experiments", e, "spec.md")
    if not os.path.exists(p):
        return None
    m = re.search(rf"^{key}:\s*([^\n]+)", open(p, encoding="utf-8").read(), re.M)
    return m.group(1).strip() if m else None


def has_booklet(e):
    # 2026-11-30: CAD alone is not "built". FL-4 was held before drawing, with meshes but no booklet, and was listed
    # as built and in the print queue.
    return os.path.exists(os.path.join(ROOT, "dist", "pdf-a4", e + ".pdf"))


items = [("core", x) for x in S["core"]] + [("optional", x) for x in S["optional"]]

# ---------------------------------------------------------------- YEAR_BOM
_sl = os.path.join(ROOT, "release", "slicer.json")         # tools/slice_check.py --write
SLICED = json.load(open(_sl, encoding="utf-8"))["episodes"] if os.path.exists(_sl) else {}
rows, g_built, h_built = [], 0.0, 0.0
for tier, x in items:
    e, st = x["exp"], status(x["exp"])
    m = mesh(e)
    risk = ""
    if m:
        g, h = m["summary"]["total_grams"], m["summary"]["total_hours"]
        src = "volume model (revised 2026-10-27), not a slicer"
        if e in SLICED:
            g, h, src = SLICED[e]["grams"], SLICED[e]["hours"], "sliced (OrcaSlicer, Bambu Lab A1, own settings); not printed"
        if has_booklet(e):
            g_built += g
            h_built += h
        else:
            src = "volume model of CAD that has no booklet (held before drawing, not built), not a slicer"
        corr, corr_h = g, h
        if g > MARGIN_G:
            risk = "over the 72 g margin (as built)"
        if h > MARGIN_H:
            risk = (risk + "; " if risk else "") + "over the 3.6 h margin (as built)"
    else:
        g, h = spec_front(e, "filament_grams"), spec_front(e, "print_hours")
        corrected_model = (spec_front(e, "mass_model") or "") == "corrected"
        try:
            gv = float(g)
            corr = round(gv if corrected_model else gv * 1.25, 1)
        except (TypeError, ValueError):
            corr = None
        try:
            corr_h = round(float(h) if corrected_model else float(h) * H_FACTOR, 2)
        except (TypeError, ValueError):
            corr_h = None
        flagged = (spec_front(e, "mass_at_risk") or "").lower() == "true"
        if corrected_model:
            src = "spec estimate on the corrected model (prepared, not built)"
            if flagged or (corr is not None and corr > MARGIN_G):
                risk = "mass at risk (re-planned ≤ 72 g; CAD must confirm)" if corr is not None and corr <= MARGIN_G else "mass at risk (over 72 g on the corrected model)"
        else:
            src = "spec estimate, pre-Q-009 model (prepared, not built)"
            if flagged or (corr is not None and corr > MARGIN_G):
                risk = "mass at risk (pre-Q-009 estimate)"
        if not m and corr_h is not None and corr_h > MARGIN_H:
            risk = (risk + "; " if risk else "") + f"time at risk ({corr_h} h > 3.6 h margin)"
    if ((corr is not None and corr > MARGIN_G) or (corr_h is not None and corr_h > MARGIN_H)) and not has_shrink_pass(e):
        risk = (risk + "; " if risk else "") + NEEDS_SHRINK_LABEL
    rows.append((tier, e, x.get("week", x.get("branches_from", "")), x["title"][:60], st, g, h, corr, corr_h, risk, src))

def over_cap(corr, corr_h):
    return (corr is not None and corr > CAP_G) or (corr_h is not None and corr_h > CAP_H)


def over_caps(tier):
    return [r for r in rows if r[0] == tier and over_cap(r[7], r[8])]


def over_line(tier):
    """Judge K, SET round 3: one clear line naming every item whose corrected value breaks a hard cap."""
    bad = over_caps(tier)
    name = "Optional side-quests" if tier == "optional" else "Core episodes"
    if not bad:
        return f"**{name} over the hard caps (90 g or 5 h, corrected model): none.**"
    lst = ", ".join(f"{r[1]} ({r[7]} g, {r[8]} h)" for r in bad)
    return (f"**{name} not shippable until re-planned (over 90 g / 5 h cap): {len(bad)}** of "
            f"{sum(1 for r in rows if r[0] == tier)}: {lst}. Each needs its spec's Printing plan re-done on the corrected model "
            "(≤ 72 g, ≤ 3.6 h, per-part mass plan) before it is printed.")


def unbooked():
    """a passed Optional card with a bought item (its topups.csv) that is not in the ledger: said, never added to the total"""
    out = []
    for tier, x in items:
        p = os.path.join(ROOT, "experiments", x["exp"], "topups.csv")
        if tier != "optional" or status(x["exp"]) != "passed" or not os.path.exists(p) or any(r["exp_id"] == x["exp"] for r in top):
            continue
        out += [f"{x['exp']}: {r['item']}, about {float(r['line_total']):.2f} EUR (estimate)" for r in csv.DictReader(open(p, encoding="utf-8")) if float(r["line_total"] or 0)]
    return ["**Needed by an Optional card, not booked in the ledger and not in the total:** " + "; ".join(out) + ".", ""] if out else []


top = list(csv.DictReader(open(os.path.join(ROOT, "release", "topup_ledger.csv"))))
spent = sum(float(r["line_total"]) for r in top)

o = ["# Year bill of materials", "",
     "Regenerated by `tools/build_release.py` at every stop. Grams and hours of built items come from a slicer "
     "(`release/slicer.json`, made by `tools/slice_check.py`); where that has no row, from the volume model in `tools/check_mesh.py`. Nothing has been weighed or timed on a printer (Q-007). The booklets still print the volume model's figures.", "",
     "## Home kit", "",
     "Every episode uses only the home kit (`design/GUIDANCE.md` §5.4) plus printed parts and the top-ups below. Each booklet's *What you need* box lists the exact items.", "",
     "## Top-ups (items not in the home kit)", "",
     "| id | item | qty | cost (EUR) | running total |", "|---|---|---|---|---|"]
for r in top:
    o.append(f"| {r['exp_id']} | {r['item'][:90]} | {r['qty']} | {float(r['line_total']):.2f} | {float(r['running_total']):.2f} |")
o += ["", f"**Total: {spent:.2f} EUR of the {BUDGET:.0f} EUR year budget** ({'within' if spent <= BUDGET else 'OVER'} budget).", ""] + unbooked() + [
      "## Filament and print time", "",
      f"Built items so far: **{g_built:.0f} g, {h_built:.1f} h** (plus the Week 1 fit coupon, about 33 g and 1.2 h).", "",
      "Prepared items carry spec estimates. Estimates made before the mass model was corrected (QUESTIONS.md Q-009) under-count by about 25 %, so the "
      "**corrected g** column shows estimate × 1.25 and the **corrected h** column estimate × 1.22 for them (the built items' hours rose by 20–24 % under the corrected model). A row is flagged **mass at risk** when that corrected value exceeds the 72 g design margin "
      "or the spec sets `mass_at_risk: true` (re-planned on the corrected model, not yet confirmed by CAD). Flagged rows are not within caps until their CAD passes `tools/check_mesh.py`.", "",
      f"Flagged rows: **{sum(1 for r in rows if r[9])}** ({sum(1 for r in rows if r[9] and r[0] == 'core')} Core, {sum(1 for r in rows if r[9] and r[0] == 'optional')} Optional).", "",
      over_line("optional"), ""] + ([over_line("core"), ""] if over_caps("core") else []) + [
      "| tier | id | week / branch | title | status | grams | hours | corrected g | corrected h | check | source |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for tier, e, wk, t, st, g, h, corr, corr_h, risk, src in rows:
    o.append(f"| {tier} | {e} | {wk} | {t} | {st} | {g if g is not None else '—'} | {h if h is not None else '—'} | {corr if corr is not None else '—'} | {corr_h if corr_h is not None else '—'} | {risk or 'ok'} | {src} |")
# per-week totals (judge K, SET round 2): Core episode (corrected h) + any same-week fallback reprint
FALLBACK_REPRINT_H = {"OP-3": (0.7, "reprint the OP-1 outer tube if the cardboard-tube fallback was used"),
                      "MS-1": (1.2, "the Week 1 fit-gauge coupon, printed the same week")}  # judge K r3: week 1 = coupon + MS-1
o += ["", "### Printing per week (Core)", "",
      "Each Core week's corrected hours plus any other print in the same week (the Week 1 fit coupon, or a fallback reprint the specs allow). A week is flagged when it is over 5 h. "
      "PL-2's compass fallback no longer prints the EM-2 bowl in the sundial week (a phone compass or a bottle-cap compass instead).", "",
      "| week | id | corrected h | same-week extra print | week total h | check |", "|---|---|---|---|---|---|"]
for tier, e, wk, t, st, g, h, corr, corr_h, risk, src in rows:
    if tier != "core" or corr_h is None:
        continue
    add, why = FALLBACK_REPRINT_H.get(e, (0.0, ""))
    tot = round(corr_h + add, 2)
    o.append(f"| {wk} | {e} | {corr_h} | {f'+{add} h ({why})' if add else '—'} | {tot} | {'over 5 h' if tot > 5 else 'ok'} |")
    # week substitute while the Core station is HELD (selection.json held_substitute; JOURNEY §2, INDEX)
    xc = next((c for c in S["core"] if c["exp"] == e), {})
    sub = xc.get("held_substitute")
    if sub and st == "held":
        sr = next((r for r in rows if r[1] == sub), None)
        if sr and sr[8] is not None:
            stot = round(sr[8], 2)
            o.append(f"| {wk} | ↳ {sub} (Optional; week-{wk} substitute while {e} is held) | {sr[8]} | — | {stot} | {'over 5 h' if stot > 5 else 'ok'} |")
# Core + side-quest weekly check (judge K, SET round 3): headroom of each Core week under the 5 h cap
# next to the corrected hours of the side-quests that branch from that week's station (selection.json branches_from).
core_week = {}
for tier, e, wk, t, st, g, h, corr, corr_h, risk, src in rows:
    if tier == "core":
        add = FALLBACK_REPRINT_H.get(e, (0.0, ""))[0]
        core_week[e] = (wk, None if corr_h is None else round(corr_h + add, 2))
by_station = {}
for r in rows:
    if r[0] == "optional":
        by_station.setdefault(r[2], []).append(r)
counts = {"fits in its week": 0, "buffer week only": 0, "not shippable until re-planned (over 90 g / 5 h cap)": 0, "no estimate": 0}
sq = []
# tie-breaks in journey order (tools/ids.py); was: the id strings, which only matched it for the old ids (id rename, 2026-11-26)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import ids as IDS
for e_core, (wk, wk_h) in sorted(core_week.items(), key=lambda kv: (kv[1][0] if isinstance(kv[1][0], int) else 99, IDS.journey_key(kv[0]))):
    for tier, e, br, t, st, g, h, corr, corr_h, risk, src in sorted(by_station.get(e_core, []), key=lambda r: IDS.journey_key(r[1])):
        head = None if wk_h is None else round(WEEK_CAP_H - wk_h, 2)
        if over_cap(corr, corr_h):
            v = "not shippable until re-planned (over 90 g / 5 h cap)"
        elif corr_h is None or head is None:
            v = "no estimate"
        elif corr_h <= head:
            v = "fits in its week"
        else:
            v = "buffer week only"
        counts[v] += 1
        sq.append(f"| {wk} | {e_core} | {wk_h if wk_h is not None else '—'} | {head if head is not None else '—'} | {e} {t[:40]} | "
                  f"{corr if corr is not None else '—'} | {corr_h if corr_h is not None else '—'} | {v} |")
o += ["", "### Core + side-quest per week (5 h cap)", "",
      "A side-quest is printed and done in a buffer (rest-stop) week, or in a Core week only if that week's Core hours plus the side-quest hours stay ≤ 5 h "
      "(JOURNEY §4). **Headroom** = 5 h − the Core week total above (corrected Core hours plus any same-week extra print). Each side-quest is listed under the "
      "Core week of the station it branches from. **fits in its week**: its corrected hours are within that headroom. **buffer week only**: within the "
      "90 g / 5 h caps but over the headroom, so it goes in a buffer week (or any later Core week whose headroom covers it). "
      "**not shippable until re-planned**: its corrected value is over 90 g or 5 h, so it is not printed in any week until its spec is re-planned.", "",
      f"Side-quests: **{counts['fits in its week']} fit in their week**, **{counts['buffer week only']} buffer week only**, "
      f"**{counts['not shippable until re-planned (over 90 g / 5 h cap)']} not shippable until re-planned**"
      + (f", {counts['no estimate']} without an estimate" if counts["no estimate"] else "") + ".", "",
      "| week | station | Core week total h | headroom h | side-quest | corrected g | corrected h | check |", "|---|---|---|---|---|---|---|---|"] + sq
open(os.path.join(ROOT, "release", "YEAR_BOM.md"), "w").write("\n".join(o) + "\n")

# ---------------------------------------------------------------- print queue
q = ["# Print queue", "",
     "All built parts in journey order. Filament: PLA (standard profile on all four reference printers, `print/compatibility.md`). "
     "Quantities are per family; parts marked *only if needed* are printed only when the booklet's fix box asks for them.", "",
     "| week | id | status | part | qty | grams each | hours each | file |", "|---|---|---|---|---|---|---|---|",
     "| 1 | coupon | — | fit-gauge coupon (3 strips) | 1 | about 33 total | about 1.2 total | `print/fit_coupon/out/` |"]
for tier, x in items:
    if tier != "core":
        continue
    e = x["exp"]
    m = mesh(e)
    if not m or not has_booklet(e):
        continue
    for p in m["parts"]:
        nm = os.path.basename(p["file"])[:-4]
        qty = p.get("qty_in_episode", 0)
        q.append(f"| {x.get('week', '')} | {e} | {status(e)} | {nm}{'' if qty else ' (only if needed)'} | {qty} | {p['est_grams']} | {p['est_hours']} | `{os.path.relpath(p['file'], 'experiments') if p['file'].startswith('experiments') else p['file']}` |")
open(os.path.join(ROOT, "print", "print_queue.md"), "w").write("\n".join(q) + "\n")
print("YEAR_BOM and print_queue written; built grams", round(g_built, 1), "hours", round(h_built, 2), "top-ups", round(spent, 2))

# Q-032 (HUMAN_DIRECTIVES 24): no release with a wrong map circle or trail in any booklet of any edition
import subprocess  # noqa: E402
import check_stations  # noqa: E402
if subprocess.run([sys.executable, os.path.join(ROOT, "tools", "test_check_stations.py")]).returncode:
    sys.exit("build_release: tools/check_stations.py no longer passes its own tests")
if check_stations.main([]):
    sys.exit("build_release: wrong map circle or trail numbers (see FAIL lines above)")
