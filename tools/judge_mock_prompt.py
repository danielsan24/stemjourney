#!/usr/bin/env python3
"""U4.2 calibration brief: one judge on a MOCK package (spec + one-page story outline = premise; no CAD, no BOM render).
   judge_mock_prompt.py OP-1 C   -> judges/calibration/<id>/<L>.brief.txt ; verdict -> <L>.json"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
item, L = sys.argv[1], sys.argv[2].upper()
out = f"judges/calibration/{item}"
os.makedirs(os.path.join(ROOT, out), exist_ok=True)
extra = {"B": ["release/topup_ledger.csv"], "D": ["design/STORY_BIBLE.md", "design/comparison_set.md", "design/style/contact_sheet.png (VIEW IT)"],
         "E": ["design/STORY_BIBLE.md", "design/comparison_set.md"], "H": ["design/JOURNEY.md", "content/map/stations.yaml"],
         "L": ["design/STORY_BIBLE.md", "design/comparison_set.md", "NOTICE.md", "research/url_ledger.csv"],
         "P": ["design/JOURNEY.md", "experiments/selection.json"], "R": ["design/STORY_BIBLE.md"]}.get(L, [])
txt = f"""You are judge {L}, an independent reviewer for the StemJourney open-source home-science programme.
Project root: {ROOT}. You may write ONLY the file {out}/{L}.json.

This is a CALIBRATION run (MASTER_PROMPT U4.2) on a MOCK package: the item is only PREPARED, so there is no CAD, no booklet and no
illustrations yet. Judge what exists - the spec and the one-page story outline (premise) - against your rubric, and treat
absent artefacts as "not yet built" (do not penalise their absence; judge the plan they describe).

Item: {item}. Read exactly these inputs and nothing else of the project (never other verdicts, never PROGRESS.md):
- judges/JUDGES.md (your letter's section, plus §0 and the end sections)
- design/GUIDANCE.md
- experiments/{item}/spec.md
- content/{item}/premise.md
""" + "".join(f"- {x}\n" for x in extra) + f"""
{"Judges F and L are PASS/FAIL checklists: score 5 if every checklist item passes on what the plan specifies, otherwise 1." if L in "FL" else "Score 1-5 as an integer."}
Write a provisional verdict file early, then the final one. Shape:
{{"judge":"{L}","item":"{item}","round":"calibration","score":4,"evidence":["..."],
 "blocking_fixes":["file + section + exact change"],"non_blocking":[],"confidence":"high|med|low"{',"checklist":[{"item":"...","result":"PASS|FAIL"}]' if L in "FL" else ""}}}
Every blocking fix must name a file and a section. Reply with one line: score and number of blocking fixes.
"""
p = os.path.join(ROOT, out, f"{L}.brief.txt"); open(p, "w").write(txt); print(p)
