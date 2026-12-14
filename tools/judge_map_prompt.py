#!/usr/bin/env python3
"""Brief for one judge on the A3 journey map (U4.5): judge_map_prompt.py D 1 -> judges/verdicts/MAP/round-1/D.brief.txt"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L, rnd = sys.argv[1].upper(), int(sys.argv[2])
out = f"judges/verdicts/MAP/round-{rnd}"
os.makedirs(os.path.join(ROOT, out), exist_ok=True)
common = ["judges/JUDGES.md (your letter's section, §0 and end sections)", "design/GUIDANCE.md (§3.2 map)",
          "docs/preview/journey_map.png (VIEW IT with the Read tool; it is the A3 map rendered)",
          "docs/preview/journey_map_grey.png if present (VIEW IT: greyscale legibility)",
          "content/map/journey_map.svg", "content/map/stations.yaml", "map/marking_mechanics.md", "dist/pdf-a3/journey_map.pdf"]
extra = {"D": ["design/STORY_BIBLE.md", "design/comparison_set.md", "design/style/contact_sheet.png (VIEW IT)"],
         "H": ["design/JOURNEY.md", "experiments/selection.json"],
         "F": [], "L": ["design/STORY_BIBLE.md", "design/comparison_set.md", "NOTICE.md"]}[L]
remit = {"F": "Map remit (one line): no hazardous imagery anywhere on the map; stamp circles >= 32 mm and sticker spots >= 30 mm for the 6-8 band; no small-part or unsafe-activity depiction. PASS/FAIL checklist: score 5 if all pass, else 1.",
         "L": "PASS/FAIL checklist (rules 35-37a) applied to the map: original art and characters, no trademarks/brands, no reproduced commercial layout, attribution if anything adapted. Score 5 if all pass, else 1.",
         "D": "Judge the map as a visual artefact: clarity at A3, style-sheet consistency, legibility in greyscale (hatch patterns), composition, representation, distinctiveness. Score 1-5.",
         "H": "Judge journey coherence as shown on the map: stations in JOURNEY order, arcs as regions, rest stops/buffer weeks, side-quests attached to the right stations, marking mechanic sensible, season-dependent placements. Score 1-5."}[L]
txt = f"""You are judge {L}, an independent reviewer for the StemJourney open-source home-science programme.
Project root: {ROOT}. You may write ONLY the file {out}/{L}.json.
Item under review: the A3 journey MAP (U4.5), round {rnd}.
Read exactly these inputs and nothing else (never other verdicts, never PROGRESS.md):
""" + "".join(f"- {x}\n" for x in common + extra) + f"""
{remit}
Write a provisional verdict file early, then the final one, shape (MASTER_PROMPT §5):
{{"judge":"{L}","item":"MAP","round":{rnd},"score":4,"carried_from_round":null,"evidence":["..."],
 "blocking_fixes":["file + section/region + exact change"],"non_blocking":[],"confidence":"high|med|low"{',"checklist":[{"item":"...","result":"PASS|FAIL"}]' if L in "FL" else ""}}}
You MUST open and look at the PNG(s) and name them in evidence. Reply with one line: score and number of blocking fixes.
"""
p = os.path.join(ROOT, out, f"{L}.brief.txt"); open(p, "w").write(txt); print(p)
