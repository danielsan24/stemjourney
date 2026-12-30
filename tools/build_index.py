#!/usr/bin/env python3
"""Write release/INDEX.md: every selected experiment with week, arc, band, difficulty, status and links
(Core in journey order; Optional by branch station; HELD in a separate table). Regenerated at every stop (U4.9)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capcheck import over_cap_ids, OVER_CAP_LABEL
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "experiments", "selection.json")))
import re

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
ARCS = {1: "The Hum Room", 2: "Water Upstairs", 3: "The Stairwell", 4: "The Courtyard", 5: "The Kitchen Lab", 6: "The Rooftop"}
def status(e):
    p = os.path.join(ROOT, "experiments", e, "status.json")
    try:
        return json.load(open(p)).get("status", "prepared")
    except Exception:
        return "prepared"
def held(e):
    return status(e) == "held"
def held_reason(e):
    try:
        return json.load(open(os.path.join(ROOT, "experiments", e, "status.json"))).get("held_reason") or json.load(open(os.path.join(ROOT, "experiments", e, "status.json"))).get("held_note", "held")
    except Exception:
        return "held"
import re, yaml
def front(e):
    try:
        t = open(os.path.join(ROOT, "experiments", e, "spec.md"), encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---", t, re.S)
        return yaml.safe_load(m.group(1)) if m else {}
    except Exception:
        return {}
def minutes(e):
    sm = front(e).get("session_minutes")
    if isinstance(sm, dict):
        return " / ".join(f"{k}: {v}" for k, v in sm.items() if v is not None)     # a card for one band says null for the other
    return str(sm or "")
# Topic codes (Task C, 2026-11-26; design/TOPIC_CODES.md): since 2026-11-26 the code is the id. Every experiment in
# experiments/selection.json must be a well-formed code listed in design/topic_codes.yaml, of the right form for its
# tier, and no retired code may be in use; the check fails the build (exit 1) before INDEX.md is written.
# Changed by hand in the id rename (2026-11-26): the tier comes from design/topic_codes.yaml through tools/ids.py.
import ids as IDS
CODES_FILE = IDS.CODES_FILE
def check_codes(ids):
    d = yaml.safe_load(open(CODES_FILE, encoding="utf-8"))
    topics, ex = d.get("topics", {}), d.get("experiments", {})
    errs = []
    if len(set(ids)) != len(ids):
        errs.append("an id is listed twice in experiments/selection.json")
    for e in ids:
        if e not in ex:
            errs.append(f"{e} is not in design/topic_codes.yaml" + (f" ({IDS.explain(e)})" if IDS.explain(e) else ""))
            continue
        m = re.fullmatch(r"([A-Z]{2})([-+])([1-9][0-9]*)", e)
        if not m:
            errs.append(f"{e}: id is not <TOPIC>-<n> or <TOPIC>+<n>")
        elif m.group(1) not in topics or m.group(1) != ex[e].get("topic"):
            errs.append(f"{e}: id does not match its topic {ex[e].get('topic')}")
        elif (m.group(2) == "-") != (ex[e].get("tier") == "core"):
            errs.append(f"{e}: id uses the wrong form for a {ex[e].get('tier')} experiment (Core '-', Optional '+')")
    for e in ex:
        if e not in ids:
            errs.append(f"{e} is in design/topic_codes.yaml but not in experiments/selection.json")
    for e in ids:   # the spec front matter carries the same code (2026-11-26)
        fm = front(e)
        if fm.get("code") != e:
            errs.append(f"{e}: spec front matter code {fm.get('code')!r} differs from its id")
    for c in (d.get("retired") or {}):
        if c in ids:
            errs.append(f"retired code {c} is in use again")
    if errs:
        print("TOPIC CODE CHECK FAILED:\n  " + "\n  ".join(errs))
        sys.exit(1)
    return {e: e for e in ids}
CODE = check_codes([x["exp"] for x in S["core"]] + [x["exp"] for x in S["optional"]])
def topup(e):
    p = os.path.join(ROOT, "experiments", e, "topups.csv")
    if not os.path.exists(p):
        return "none"
    import csv
    rows = list(csv.DictReader(open(p)))
    tot = sum(float(r.get("line_total") or 0) for r in rows)
    return f"€{tot:.2f}" if tot else "none"
# Public tree: built files are release assets (release/assets.json), not files of the repository. A link then points to
# the release address, the repository slug read from site-src/site.yaml. Without those two files (the working
# repository) the links are the relative paths as before.
def _release():
    try:
        names = {a["name"] for a in json.load(open(os.path.join(ROOT, "release", "assets.json")))["assets"]}
        slug = re.search(r"^repo:\s*(\S+)", open(os.path.join(ROOT, "site-src", "site.yaml"), encoding="utf-8").read(), re.M).group(1)
        return names, f"https://github.com/{slug}/releases/latest/download/"
    except (OSError, KeyError, AttributeError, ValueError):
        return None, None
ASSET_NAMES, ASSET_URL = _release()
def links(e):
    # a built card (Optional episode with a story.md) is linked itself: its premise.md, where one is left, is the old story
    card = "+" in e and os.path.exists(os.path.join(ROOT, "content", e, "story.md"))
    second = "card" if card or not os.path.exists(os.path.join(ROOT, "content", e, "premise.md")) else "premise"
    l = [f"[spec](../experiments/{e}/spec.md)", f"[{second}](../content/{e}/{'premise' if second == 'premise' else 'story'}.md)"]
    if ASSET_NAMES is not None:
        if f"{e}-booklet-en.pdf" in ASSET_NAMES:
            l.append(f"[booklet]({ASSET_URL}{e}-booklet-en.pdf)")
        if f"{e}-print-bed220.zip" in ASSET_NAMES:
            l.append(f"[parts]({ASSET_URL}{e}-print-bed220.zip)")
        return " · ".join(l)
    if os.path.exists(os.path.join(ROOT, "dist", "pdf-a4", f"{e}.pdf")):
        l.append(f"[booklet](../dist/pdf-a4/{e}.pdf)")
    if os.path.isdir(os.path.join(ROOT, "experiments", e, "cad", "out")):
        l.append(f"[parts](../experiments/{e}/cad/out/)")
    return " · ".join(l)
FITURL = ASSET_URL + "fit-coupon.zip" if ASSET_NAMES is not None and "fit-coupon.zip" in ASSET_NAMES else "../print/fit_coupon/out/"
o = ["# Index of experiments", "",
     "This index is generated by `tools/build_index.py`.",
     "- **Core:** 36 episodes, one per week in journey order (`design/JOURNEY.md`).",
     "- **Optional:** 62 side-quests, each branching from a Core station. Side-quests marked *not shippable until re-planned (over 90 g / 5 h cap)* are not printed until their spec is re-planned on the corrected mass model; see release/YEAR_BOM.md, 'Core + side-quest per week (5 h cap)', for which side-quests fit in their station's week and which go to a buffer week.",
     "- **Status:** `prepared` means spec and story premise are done (an Optional episode becomes an activity card, which has no story); `built` means parts, booklet and judging are in progress; `passed` means shipped; `held` means not shipped (see the HELD table).", "",
     "**Bands:** 6–8 and 9–12. **Difficulty:** 1 = easy first build, 2 = moderate, 3 = stretch. **Session:** family session in minutes per band. **To buy:** top-up cost beyond the home kit; everything else is the home kit (each episode's 'What you need' box lists the items).", "",
     "**Code:** the experiment's id, its topic code (`design/TOPIC_CODES.md`): Core `MC-1`, Optional `MC+1`. Old ids (before 2026-11-26): `design/ID_MAP.md`.", "",
     "## Core", "", "| code | week | arc | title | bands | difficulty | session (min) | to buy | status | links |", "|---|---|---|---|---|---|---|---|---|---|",
     f"| fit coupon | 1 | 1 The Hum Room | Fit-gauge coupon (own week-1 item: sets the S/M/L size of later parts, print ≈ 1.2 h) | 6-8, 9-12 | 1 | — | none | ready | [parts]({FITURL}) · [notes](../print/fit_coupon/print_notes.md) |"]
heldrows = []
# a sibling role that is not a band variant (judge C, SET round 3; MS-1 spec §2)
BAND_NOTES = {"MS-1": "9–12: sibling Logbook role"}
OVER = set(over_cap_ids([x["exp"] for x in S["optional"]]))
for x in S["core"]:
    st = status(x["exp"]);
    if held(x["exp"]) and st != "passed":
        heldrows.append(x)
    o.append(f"| {x['exp']} | {x.get('week', '')} | {x['arc']} {ARCS[x['arc']]} | {x['title']} | {', '.join(x['bands'])}{(' (' + BAND_NOTES[x['exp']] + ')') if x['exp'] in BAND_NOTES else ''} | {x['difficulty']} | {minutes(x['exp'])} | {topup(x['exp'])} | {st} | {links(x['exp'])} |")
    sub = next((q for q in S["optional"] if q["exp"] == x.get("held_substitute")), None)
    if sub and st == "held":
        # week substitute on the shipped path while the Core station is HELD (design/JOURNEY.md §2)
        o.append(f"| ↳ {sub['exp']} | {x.get('week', '')} | {sub['arc']} {ARCS[sub['arc']]} | {sub['title']} (Optional; week-{x.get('week', '')} substitute while {x['exp']} is held) | {', '.join(sub['bands'])} | {sub['difficulty']} | {minutes(sub['exp'])} | {topup(sub['exp'])} | {status(sub['exp'])} | {links(sub['exp'])} |")
# 'Held stations: how the trail still works' comes from design/JOURNEY.md §4 (generated by tools/journey.py).
_j = open(os.path.join(ROOT, "design", "JOURNEY.md"), encoding="utf-8").read().split("\n")
_held = []
for _i, _l in enumerate(_j):
    if _l.startswith("- **Held stations: how the trail still works.**"):
        _held.append(_l)
        for _m in _j[_i + 1:]:
            if not _m.startswith("  - "):
                break
            _held.append(_m)
if _held:
    o += ["", "## Held stations: how the trail still works", ""] + [_l[2:] if _l.startswith("- ") else _l[2:] for _l in _held]
o += ["", "## Optional side-quests (by band and difficulty)", "", "| code | branches from | title | bands | difficulty | session (min) | to buy | status | links |", "|---|---|---|---|---|---|---|---|---|"]
# tie-break in journey order (branch station, then the number in the code); was: the id string (id rename, 2026-11-26)
for x in sorted(S["optional"], key=lambda x: (x["bands"] != ["6-8", "9-12"], x["difficulty"], IDS.journey_key(x["exp"]))):
    o.append(f"| {x['exp']} | {x['branches_from']} | {x['title'][:70]}{(' — *' + OVER_CAP_LABEL + '*') if x['exp'] in OVER else ''} | {', '.join(x['bands'])} | {x['difficulty']} | {minutes(x['exp'])} | {topup(x['exp'])} | {status(x['exp'])} | {links(x['exp'])} |")
heldrows += [x for x in S["optional"] if held(x["exp"])]
o += ["", "## HELD: not shipped", "", "| code | title | why | open fixes |", "|---|---|---|---|"]
for x in heldrows:
    o.append(f"| {x['exp']} | {x['title']} | {held_reason(x['exp'])} | {'' if '+' in x['exp'] else 'see `judges/logs/' + x['exp'] + '/judge_log.md` and '}`release/GAPS.md` |")
if not heldrows:
    o.append("| — | none | | |")
os.makedirs(os.path.join(ROOT, "release"), exist_ok=True)
open(os.path.join(ROOT, "release", "INDEX.md"), "w").write("\n".join(o) + "\n")
print("INDEX written", len(S["core"]), len(S["optional"]), "held", len(heldrows))
