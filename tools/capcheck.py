#!/usr/bin/env python3
"""Which items are over the hard 90 g / 5 h per-episode caps (HUMAN_DIRECTIVES 9) on the corrected mass model.

Same rule as tools/build_release.py (YEAR_BOM 'not shippable until re-planned'): built items use
cad/check_mesh.json; prepared items use spec front matter, × 1.25 g and × 1.22 h unless `mass_model: corrected`.
Imported by tools/journey.py, tools/build_index.py and tools/build_map.py so JOURNEY, INDEX and the map key
carry the same list as YEAR_BOM (judge K, SET round 3)."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP_G, CAP_H = 90.0, 5.0          # hard per-episode caps (HUMAN_DIRECTIVES 9, 2026-10-27)
TARGET_G, TARGET_H = 72.0, 3.6    # design target
OVER_CAP_LABEL = "not shippable until re-planned (over 90 g / 5 h cap)"
NEEDS_SHRINK_LABEL = "above the 72 g / 3.6 h target: shrink pass not yet recorded"


# Print weight and time are a cost, not a stop (HUMAN_DIRECTIVES 25, 2026-12-03). Tiers by the larger of the two:
#   light   <= 72 g and <= 3.6 h    0 points   nothing to record
#   medium  <= 90 g and <= 5 h      1 point    one shrink pass recorded in spec section 8 ("Shrink pass:")
#   heavy   <= 150 g and <= 8 h     2 points   a second shrink try and one sentence on why the experiment needs it ("Heavy print:")
#   very heavy  above               3 points   as heavy, and the sentence says what would be lost by making it smaller
# The hard limit is the bed: every part fits the standard bed and the episode has its 180 mm plates (tools/cad_check.py).
TIERS = (("light", 72.0, 3.6, 0), ("medium", 90.0, 5.0, 1), ("heavy", 150.0, 8.0, 2))


def tier(g, h):
    """(penalty points, label) of a print of g grams and h hours"""
    for name, tg, th, pts in TIERS:
        if (g or 0) <= tg and (h or 0) <= th:
            return pts, name
    return 3, "very heavy"


def tier_record_missing(e, g, h):
    """what spec.md must record for this tier and does not, or '' """
    pts, name = tier(g, h)
    p = os.path.join(ROOT, "experiments", e, "spec.md")
    txt = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    if pts >= 1 and "Shrink pass:" not in txt:
        return f"{name} print ({g} g / {h} h): spec section 8 needs a 'Shrink pass:' line (what was tried, grams before and after)"
    if pts >= 2 and "Heavy print:" not in txt:
        return f"{name} print ({g} g / {h} h): spec section 8 needs a 'Heavy print:' line (the second shrink try, and why the experiment needs this much)"
    return ""


def _front(e, key):
    p = os.path.join(ROOT, "experiments", e, "spec.md")
    if not os.path.exists(p):
        return None
    m = re.search(rf"^{key}:\s*([^\n]+)", open(p, encoding="utf-8").read(), re.M)
    return m.group(1).strip() if m else None


def corrected(e):
    p = os.path.join(ROOT, "experiments", e, "cad", "check_mesh.json")
    if os.path.exists(p):
        s = json.load(open(p))["summary"]
        return s["total_grams"], s["total_hours"]
    corr_model = (_front(e, "mass_model") or "") == "corrected"
    try:
        g = round(float(_front(e, "filament_grams")) * (1 if corr_model else 1.25), 1)
    except (TypeError, ValueError):
        g = None
    try:
        h = round(float(_front(e, "print_hours")) * (1 if corr_model else 1.22), 2)
    except (TypeError, ValueError):
        h = None
    return g, h


def over_cap(e):
    g, h = corrected(e)
    return (g is not None and g > CAP_G) or (h is not None and h > CAP_H)


def over_cap_ids(ids):
    return [e for e in ids if over_cap(e)]


def above_target(e):
    g, h = corrected(e)
    return (g is not None and g > TARGET_G) or (h is not None and h > TARGET_H)


def has_shrink_pass(e):
    p = os.path.join(ROOT, "experiments", e, "spec.md")
    return os.path.exists(p) and "Shrink pass:" in open(p, encoding="utf-8").read()


def needs_shrink(e):
    """Above the design target and no `Shrink pass:` line in spec §8 (HUMAN_DIRECTIVES 9): not ready."""
    return above_target(e) and not has_shrink_pass(e)
