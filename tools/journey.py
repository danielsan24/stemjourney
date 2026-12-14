#!/usr/bin/env python3
"""U4.3: weeks, dependencies, arcs -> design/JOURNEY.md, experiments/BATCHES.md, content/map/stations.yaml.
Reads experiments/selection.json. Dependencies are curated below."""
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
ARCS = {1: ("The Hum Room", "Things we make can measure, lift and push for us."),
        2: ("Water Upstairs", "Water pushes back, and we can make it work."),
        3: ("The Stairwell", "Light and sound travel, bounce and bend, and we can catch them."),
        4: ("The Courtyard", "Energy changes form, and things move because of it."),
        5: ("The Kitchen Lab", "Everyday stuff changes, grows and reacts if we look closely."),
        6: ("The Rooftop", "Patterns in the sky and in numbers help us predict.")}
# id -> (builds_on list, what is reused). Changed by hand in the id rename (2026-11-26): keyed by id, was keyed by
# the number in the old id.
DEPS = {
 "MS-1": ([], "entry: Guess-then-Go, snail-lengths, the map stamp (the fit coupon is its own week-1 item)"),
 "MC-1": (["MS-1"], "fair comparison by counting (MS-1)"),
 "MC-2": (["MC-1"], "axle and turning wheel; the crank knob (MC-1)"),
 "MA-1": (["MS-1", "MC-2"], "snail-lengths and the snail-length height check, a block held on its edge (MS-1); a cam's near and far edge (MC-2)"),
 "MC-3": (["MS-1", "MC-1"], "checking the zero and snail-lengths (MS-1); wheel on an axle pin (MC-1)"),
 "MA-2": (["MC-1", "MA-1"], "gear teeth ratio (MC-1); shapes that roll (MA-1)"),
 "FL-1": (["MS-1"], "measure and compare (MS-1); water arc entry; introduces the fair test and repeated trials (the middle value of three)"),
 "FL-2": (["MS-1", "FL-1"], "weighing (MS-1); water moves and pushes (FL-1)"),
 "FL-3": (["FL-2"], "float and sink, volume and weight (FL-2)"),
 "FL-4": (["FL-1", "FL-3", "MC-3"], "squeezing air makes it smaller (FL-3); the fair test with three tries (FL-1); lifting a load (MC-3)"),
 "FL-5": (["MA-1", "FL-1"], "turning shapes (MA-1); the fair test and the middle value of three (FL-1), here with one factor (two tilts) and two results"),
 "MS-2": (["MS-1", "FL-1"], "measuring (MS-1); the fair test and the middle value of three (FL-1), extended to the first two-factor (2 × 2) design: factor, level, interaction"),
 "OP-1": (["FL-1"], "the fair test, one change at a time (FL-1); light arc entry"),
 "OP-2": (["OP-1"], "light travels in straight lines (OP-1)"),
 "AC-1": (["MS-2"], "length changes things (MS-2 water level); sound entry"),
 "AC-2": (["AC-1"], "length and pitch (AC-1)"),
 "AC-3": (["AC-2", "MS-2"], "swing timing (MS-2) and frequency (AC-2)"),
 "OP-3": (["OP-1", "OP-2"], "straight-line light and the OP-1 outer tube as the spectroscope body (OP-1); reflection (OP-2)"),
 "DY-1": (["FL-4"], "a push makes motion (FL-4); fair test of distance"),
 "DY-2": (["MA-2", "DY-1"], "turning (MA-2); fair test (DY-1)"),
 "DY-4": (["DY-2"], "spin and balance (DY-2)"),
 "DY-3": (["MC-1", "DY-1"], "axles and gears (MC-1); stored push (DY-1)"),
 "EM-1": (["MS-1"], "magnetism entry; uses the year's one 25 mm magnet"),
 "DY-5": (["MS-1", "DY-1", "DY-3"], "balance point (MS-1 beam, or two fingertips); launch fair test (DY-1, DY-3)"),
 "CH-1": (["FL-4", "FL-3"], "measuring ml with the syringe (FL-4, FL-3); kitchen arc entry"),
 "CH-2": (["CH-1"], "colours in mixtures (CH-1)"),
 "BI-1": (["OP-1", "OP-3"], "light travels in straight lines (OP-1); light splits into colours (OP-3)"),
 "BI-2": (["BI-1"], "looking closely with a magnifier (BI-1)"),
 "BI-3": (["BI-2", "CH-1"], "living things (BI-2); kitchen measures (CH-1)"),
 "BI-4": (["AC-1", "AC-2", "BI-3"], "sound travels through tubes (AC-1, AC-2); bodies (BI-3)"),
 "EM-2": (["EM-1"], "the same magnet (EM-1)"),
 "PL-1": (["AC-3", "EM-2"], "pendulum (AC-3); direction (EM-2)"),
 "LO-1": (["MC-1"], "turning wheels and counting teeth (MC-1)"),
 "MA-3": (["LO-1", "MS-1"], "chance and counting (LO-1); balance (MS-1)"),
 "LO-2": (["LO-1", "MA-3", "MC-1"], "codes (LO-1); marbles and paths (MA-3); gears (MC-1)"),
 "PL-2": (["OP-1", "EM-2"], "shadows from straight light (OP-1); finding north with the EM-2 compass (EM-2)"),
}
CORE_ENTRY = "MS-1"
# Band notes where a sibling role is not a band variant (judge C, SET round 3: MS-1 spec §2 is 6–8 only).
BAND_NOTES = {"MS-1": "9–12: sibling Logbook role"}
def bands_txt(x):
    return ",".join(x["bands"]) + (f" ({BAND_NOTES[x['exp']]})" if x["exp"] in BAND_NOTES else "")
# Notes on particular rest stops (judge C, SET round 3: week 11 breaks the Arc 2 water run).
BUFFER_NOTES = {11: "a dry week: try side-quest MS+4 *The Clicking Measuring Wheel* (outdoors, on a warm day) or MA+2 *The Two-Arm Drawing Machine* (once it is re-planned under the 90 g / 5 h cap); or catch up, repeat a favourite"}
BUFFER = [7, 11, 15, 22, 23, 30, 31, 38, 39, 46, 47, 48, 49, 50, 51, 52]
core = S["core"]
def _status(e):
    try:
        return json.load(open(os.path.join(ROOT, "experiments", e, "status.json"))).get("status", "prepared")
    except Exception:
        return "prepared"
# Fallbacks so the trail still works while a station is HELD (whole-year judge H, U4.8).
HELD_FALLBACKS = {
 "MS-1": ["MC-1 (passed) is the first shipped Core booklet (after the week-1 substitute MS+3). Before it, the grown-up reads: \"Guess first (?) means say what you think will happen before you try; the Explorer's question is the big question we answer at the end.\"",
             "DY-5: balance the glider on two fingertips instead of the beam",
             "MA-3: level the board with a marble (it should not roll)",
             "FL-4: the load is any 200–300 g capped bottle",
             "snail-lengths: FL-3, FL-4, OP-1, AC-3, DY-1 and EM-1 define the unit where they use it ('A snail-length is 3 cm, the width of one snail block (adventure 1); no blocks? Mark 3 cm steps on a paper strip.'), so a family that skipped MS-1 still meets it explained",
             "measurement row R11: while MS-1 is held, R11 has one shippable Core item (MS-2), below the floor of two, until MS-1 ships or Optional MS+3 is promoted (QUESTIONS.md Q-010)"],
 "MC-1": ["MC-2: its 12-page booklet carries its own bridges for families who skipped adventure 2 (page 2 \"No adventure 2 yet?\" line and a one-line recap of the crank in the story)",

             "MC-2, MA-2 and MC+5: the MC-1 parts they reuse (crank knob; 30T/45T gears; axle pins) are printed from `experiments/MC-1/cad/out/` (STL/3MF, checked by `tools/cad_check.py` within the target; the hold is about booklet pictures, not the parts), so these stations do not wait on the MC-1 booklet",
             "the gear-ratio idea: MA-2 counts teeth itself (ring 72, wheel 24, so 3 points), so a family that skipped the MC-1 booklet still meets the idea there"],
 "MA-1": ["MA-2: the 6–8 version is told in one line what a rolling shape does (spec §4), no MA-1 needed",
             "FL-5: the premise recaps the rollers' idea in one line (a point on a turning shape goes round and round)"],
 "MC-3": ["FL-4: the load is any 200–300 g capped bottle, not the MC-3 bucket",
             "Arc 1 difficulty: Optional MC+5 *The Floating Tower* (R01, both bands, difficulty 2, builds on MC-1, 2.93 h corrected) is the week-5 substitute on the shipped path, so the shipped Arc 1 still reaches difficulty 2; MC-3 stays the week-5 station and replaces it when it ships"],
}
# Week substitutes while a Core station is HELD (selection.json: core "held_substitute", optional "substitute_for").
OPT = {x["exp"]: x for x in S["optional"]}
def substitute(x):
    sub = x.get("held_substitute")
    return OPT.get(sub) if sub and _status(x["exp"]) == "held" else None
SUB_DEPS = {"MS+3": ([], "none needed: counting identical units and zeroing first are taught in its own booklet (recap line); the MS-1 pan and blocks are optional extras (judge C, SET round 4)"),
            "MC+2": ([], "the 15T and 30T gears and two axle pins, printed from `experiments/MC-1/cad/out/` (the MC-1 parts are released; only its booklet is held) (judge C, SET round 4)"),
            "MC+5": (["MC-1"], "fitting printed parts by hand and pushing pins into holes (MC-1); the 9–12 load test uses equal loads (the MS-1 snail blocks, or 5 identical toy bricks)")}
def held_paragraph():
    held = [x["exp"] for x in core if _status(x["exp"]) == "held"]
    if not held:
        return []
    out = [f"- **Held stations: how the trail still works.** {len(held)} Core station(s) are HELD (not shipped): {', '.join(held)}. The trail still works:",
           "  - **Week 1** starts with the **fit-gauge coupon** (`print/fit_coupon/`), listed as its own week-1 item. It ships on its own and sets the S/M/L variants for the year.",
           "  - **Held stations** stay on the map with the held mark; a family skips them and continues to the next station."]
    for e in held:
        for f in HELD_FALLBACKS.get(e, []):
            out.append(f"  - **{e} held →** {f}.")
    # Build-check fallback (judge K, SET round 4): DY-5 has a flight budget and a 3-launch check at its first build.
    out.append("  - **DY-5 fails its 3-launch check →** Optional DY+6 *The Card-Plate Glider* (both bands, difficulty 1) is the week-29 Core substitute for both bands until DY-5 is re-planned; it teaches the same balance-point idea with a gentler launch (DY-5 spec §7 flight budget: medium-cap flying mass ≤ 35 g LW-PLA / ≤ 42 g PLA, wing 2.73 dm², minimum flying speed ≈ 5.2 / 5.7 m/s).")
    return out
week, weeks = 1, {}
for x in core:
    while week in BUFFER:
        week += 1
    weeks[x["exp"]] = week
    week += 1
assert max(weeks.values()) <= 52 and len(BUFFER) == 16
for x in core:
    n = x["exp"]
    x["week"] = weeks[x["exp"]]
    x["builds_on"] = list(DEPS[n][0])
    x["reuses"] = DEPS[n][1]
    for d in DEPS[n][0]:
        assert weeks[d] < weeks[x["exp"]], (n, d)
for x in core:
    if x.get("held_substitute"):
        sub = OPT[x["held_substitute"]]
        assert sub.get("substitute_for") == x["exp"], x["exp"]
        for d in SUB_DEPS[sub["exp"]][0]:
            assert weeks[d] < weeks[x["exp"]], (sub["exp"], d)
json.dump(S, open(os.path.join(ROOT, "experiments", "selection.json"), "w"), indent=1, ensure_ascii=False)
o = ["# Journey design (U4.3)", "",
     "This is the year as one path through six places (`design/STORY_BIBLE.md` §6). It has 52 generic weeks: 36 Core episode weeks and 16 buffer weeks. There are no calendar dates. A family can follow it exactly or choose its own path (§4).", "",
     "## 1. Arcs", "", "| arc | place | theme sentence | Core episodes |", "|---|---|---|---|"]
for a, (nm, th) in ARCS.items():
    eps = [x["exp"] for x in core if x["arc"] == a]
    o.append(f"| {a} | {nm} | {th} | {', '.join(eps)} ({len(eps)}) |")   # was: first–last id, a range of old numbers (id rename, 2026-11-26)
o += ["", "## 2. Weeks", "", "| week | episode | title | arc | row | bands | difficulty | builds on (concept / part / skill) |",
      "|---|---|---|---|---|---|---|---|"]
bymap = {x["week"]: x for x in core}
for w in range(1, 53):
    if w in bymap:
        x = bymap[w]
        extra = ""
        if x["exp"] == CORE_ENTRY:
            o.append(f"| {w} | **fit-gauge coupon** (own week-1 item, `print/fit_coupon/`) | Fit-gauge coupon: three strips test a marble, a straw and a 10 ml syringe and set the S/M/L size of later parts (print ≈ 1.2 h) | {x['arc']} | — | 6-8,9-12 | 1 | —: ships on its own, whether or not MS-1 ships |")
        note = " *(seasonal: week 45 or any later sunny rest stop, weeks 46–52; if moved before week 40, use the phone compass)*" if x["season_flag"] not in (None, "none", "sunny day", "rainy-day") else ""
        o.append(f"| {w} | {x['exp']}{extra} | {x['title']}{note} | {x['arc']} | {x['row']} | {bands_txt(x)} | {x['difficulty']} | {', '.join(x['builds_on']) or '—'}: {x['reuses']} |")
        sub = substitute(x)
        if sub:
            sd = SUB_DEPS[sub["exp"]]
            o.append(f"| {w} | ↳ {sub['exp']} (Optional; week-{w} substitute while {x['exp']} is HELD) | {sub['title']} | {sub['arc']} | {sub['row']} | {','.join(sub['bands'])} | {sub['difficulty']} | {(', '.join(sd[0]) + ': ') if sd[0] else ''}{sd[1]} |")
    else:
        o.append(f"| {w} | *buffer* | {BUFFER_NOTES.get(w, 'catch up, repeat a favourite, try a side-quest, or a seasonal episode')} | | | | | |")
o += ["", "## 3. Rules checked",
      "- **No forward dependencies:** every episode builds only on earlier ones. This is checked by `tools/journey.py`, which asserts it.",
      "- **Buffer weeks:** 16 (range 10–16). The single season-flagged Core episode, PL-2 (sundial, needs sun and warmth outdoors), has its default slot in week 45. It can move to any later sunny rest stop (weeks 46–52); if it is moved before week 40, it uses the phone compass instead of the EM-2 compass; the 'do this one when…' note is in its premise. OP-1 (pinhole camera) and OP-2 (kaleidoscope) carry *weather notes* only (a bright window helps; a good rainy-day activity). They work indoors on any day, so they are not season-flagged. Six Optional side-quests are season-flagged (MS+4, MS+5, FL+5, BI+3, BI+5, PL+5) and are done in a matching buffer week.",
      "- **Difficulty:** each arc opens at difficulty 1 and reaches difficulty 2 (or more) by its last two weeks (Arc 1: MC-3; while MC-3 is HELD, Optional MC+5 *The Floating Tower*, difficulty 2, both bands, is the week-5 substitute on the shipped path, so the shipped Arc 1 still reaches difficulty 2; Arc 2: FL-4/FL-5; Arc 3: AC-3/OP-3; Arc 4: DY-5, difficulty 3; Arc 5: BI-3; Arc 6: PL-1, LO-1, MA-3, LO-2, PL-2). Core DY-5 is the one difficulty-3 Core item; the other difficulty-3 stretch items (9–12) are Optional.",
      "- **Rows alternate within arcs:** no more than two consecutive weeks share a matrix row, with three named exceptions. **Arc 2, weeks 8–10 and 12–13** (FL-1 to FL-3, then FL-4 and FL-5, all R02 fluids): water is that arc's theme, and each of the five uses a different phenomenon (vortex, buoyancy, compressibility, hydraulics, screw pumping). The rest stop in week 11 (a dry week, with a non-water side-quest suggested) breaks the run, so the Arc 2 R02 run is now at most three weeks in a row, and the arc finale, MS-2 (the water clock, week 14), is a measuring episode (row R11). **Arc 4, weeks 27–29** (DY-3, DY-4, DY-5, all R06 forces and motion): five of the arc's six items are R06, so a run of three cannot be avoided; the order keeps the two spinner weeks apart (DY-2 week 25, DY-4 week 28) with the magnet maze (R05, week 26) and the racer (week 27) between them, and puts the spinner between the two launch-and-mark weeks (racer week 27, glider week 29). **Arc 5, weeks 35–37** (BI-2, BI-3, BI-4, all R08 living things): four of the six items are R08; R07 and R08 alternate in weeks 32–35 (CH-1, BI-1, CH-2, BI-2), and the last three are a growing–breathing–body sequence.",
      "- **Reused printed parts appear early:**",
      "  - the fit-coupon results (week 1) set the S/M/L variant of every part that holds a marble, straw or syringe;",
      "  - the MC-1 crank knob is reused in MC-2 (week 3); the MC-1 axle pins are reused in MC-3 and the 30T/45T gears in MA-2 (DY-3, LO-1 and LO-2 print their own parts);",
      "  - the OP-1 outer tube is reused in OP-3 (week 21) as the spectroscope body;",
      "  - the MS-1 balance beam is reused as the balance check in DY-5 (two fingertips if MS-1 is not printed);",
      "  - the EM-1 magnet wand is reused in EM-2, and the EM-2 bowl, float and clip in PL-2 (week 45).",
      "- **Print load:** each episode has a design target of 72 g / 3.6 h and a hard cap of 90 g / 5 h, and each week is capped at 5 h; an episode above the target needs one recorded shrink pass (HUMAN_DIRECTIVES 9). Week 1 is the coupon (≈ 1.2 h, revised volume model) plus MS-1, so MS-1's parts must stay under about 3.8 h (as built: 2.30 h on the revised model, so the week totals about 3.5 h). Measured hours per item go into `spec.md` and `print_notes.md`, and `release/YEAR_BOM.md` sums them. Prepared specs whose old estimate × 1.25 (the corrected mass model, Q-009) exceeds 72 g carry `mass_at_risk: true` and are flagged in `release/YEAR_BOM.md`.",
      "", "## 4. Choose your own path (Core + Optional)",
      "- **Core only:** 36 weeks, as above. This is enough for a full year.",
      "- **Core + side-quests:** each Optional episode (the 62 ids with a `+`, `MC+1` … `LO+5`) branches from a Core station (`branches_from`) and can be done in any week after it, usually in a buffer week, **only if that week's Core print time plus the side-quest's stays within the 5 h week cap** (release/YEAR_BOM.md lists both). Side-quests marked *mass at risk* or over a cap in YEAR_BOM are not ready to print until they are re-planned at build time. The map shows side-quests as small dots off their station.",
      "- **By age:** filter by band. A 6–8 path skips items marked 9–12 only: Core LO-2, whose 6–8 alternative in week 44 is Optional LO+4 *The Five-and-One Bead Counter* (R12). DY-5 (the glider) and PL-2 (the sundial) have real 6–8 roles: in DY-5 the 6–8 child chooses the next nose cap and predicts dive / glide / swoop with a picture before each adult launch (Optional DY+6 *The Card-Plate Glider*, 6–8, difficulty 1, is a gentler week-29 option); in PL-2 the 6–8 child predicts where the shadow tip will be at the next mark and marks it every 30 min. For R09 and R12, which a 6–8 Core-only path meets once each, the recommended buffer-week side-quests are PL+5 *Count the Wind* and LO+4. A 9–12 path can add the difficulty-3 Optional items.",
      "- **Magnet:** the year's single 25 mm magnet (EM-1, reused in EM-2) holds for the whole year: Optional EM+1, EM+2 and EM+3 reuse the EM-1 wand, so no second magnet is ever bought.",
      "- **By difficulty:** difficulty 1 = an easy first build with a sure result; 2 = moderate; 3 = stretch. A family that wants a lighter year can do only difficulty-1 Core episodes (", ]
d1 = [x["exp"] for x in core if x["difficulty"] == 1]
o[-1] += f"{len(d1)} of them) plus any buffer-week side-quests."
o += ["- **Shorter year:** any arc can be done on its own. Each arc's first episode is an entry point that needs only MS-1 (or nothing), except Arc 3, whose entry OP-1 builds on FL-1 (the fair test, since run 5), and Arc 6, whose entry EM-2 needs the EM-1 magnet wand (0.4 h print plus the 3.02 EUR magnet)."] + held_paragraph() + ["",
      "## 5. Optional side-quests by branch station", ""]
OVER = over_cap_ids([x["exp"] for x in S["optional"]])
o += [(f"{len(OVER)} side-quests are over the 90 g / 5 h per-episode cap on the corrected mass model and are **{OVER_CAP_LABEL}**: "
       ", ".join(OVER) + " (release/YEAR_BOM.md lists them, with each week's 5 h headroom). ")
      if OVER else
      ("Every side-quest is within the 90 g / 5 h hard cap and, after one recorded shrink pass each (HUMAN_DIRECTIVES 9), within the 72 g / 3.6 h design target on the corrected model; "
       "prepared items stay *mass at risk* until their CAD confirms it (release/YEAR_BOM.md lists each week's 5 h headroom). "), "",
      "| side-quest | branches from | title | bands | difficulty |", "|---|---|---|---|---|"]
for x in S["optional"]:
    o.append(f"| {x['exp']} | {x['branches_from']} | {x['title'][:70]}{(' — *' + OVER_CAP_LABEL + '*') if x['exp'] in OVER else ''} | {','.join(x['bands'])} | {x['difficulty']} |")
open(os.path.join(ROOT, "design", "JOURNEY.md"), "w").write("\n".join(o) + "\n")
# batches
b = ["# Batches (U4.3)", "", "The Core set is cut into consecutive batches of 5 in journey order. Batch 1 includes the coupon's host episode (MS-1) and covers three matrix rows (R11, R01, R10). Optional episodes are prepared, not built, in this run.", ""]
for i in range(0, len(core), 5):
    grp = core[i:i + 5]
    b.append(f"- **Batch {i // 5 + 1}:** " + ", ".join(f"{x['exp']} {x['title']} ({x['row']})" for x in grp))
open(os.path.join(ROOT, "experiments", "BATCHES.md"), "w").write("\n".join(b) + "\n")
# stations
y = ["# Journey map stations (canonical; the map SVG is generated from this file)", "stations:"]
for x in core:
    y.append(f"  - {{id: {x['exp']}, week: {x['week']}, arc: {x['arc']}, title: \"{x['title']}\", row: {x['row']}, bands: [{', '.join(x['bands'])}], difficulty: {x['difficulty']}, icon: arc-{x['arc']}, mark: stamp-circle-32mm, season: {x.get('season_flag') or 'none'}, {('band_note: \"' + BAND_NOTES[x['exp']] + '\", ') if x['exp'] in BAND_NOTES else ''}{('substitute: ' + x['held_substitute'] + ', ') if x.get('held_substitute') else ''}status: prepared}}")
y.append("side_quests:")
for x in S["optional"]:
    y.append(f"  - {{id: {x['exp']}, branches_from: {x['branches_from']}, bands: [{', '.join(x['bands'])}], difficulty: {x['difficulty']}, mark: dot-12mm, season: {x.get('season_flag') or 'none'}, {('substitute_for: ' + x['substitute_for'] + ', ') if x.get('substitute_for') else ''}{'over_cap: true, ' if x['exp'] in OVER else ''}status: prepared}}")
y.append("buffer_weeks: [" + ", ".join(map(str, BUFFER)) + "]")
open(os.path.join(ROOT, "content", "map", "stations.yaml"), "w").write("\n".join(y) + "\n")
print("ok; last core week", max(weeks.values()), "difficulty-1 core", len(d1))
