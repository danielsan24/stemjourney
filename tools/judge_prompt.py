#!/usr/bin/env python3
"""Write the brief for one judge on one item/round: judge_prompt.py MS-1 C 1  -> prints path of brief.
Inputs per judge follow judges/JUDGES.md 'Which judges see what' (rule 30). Verdict goes to
judges/verdicts/<item>/round-N/<L>.json in the §5 shape."""
# 2026-10-27: B, E and F now also get the page PNGs; G, H and P now also see the booklet (rule 30: "the artefact under review"); before, they saw spec/premise/story only.
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import booklet_format as BF
item, L, rnd = sys.argv[1], sys.argv[2].upper(), int(sys.argv[3])
NP, PAGE_MAP = BF.page_count(item), BF.rubric_page_map(item)   # 2026-12-01: 12 or 14 pages, by id (HUMAN_DIRECTIVES 24)
ITEMS = "items 9–11" if BF.legacy(item) else "items 9–11, 24 and 25"
E = f"experiments/{item}"; C = f"content/{item}"
pages = sorted(glob.glob(os.path.join(ROOT, "dist", "preview", item, "page-*.png")))
pages = [os.path.relpath(p, ROOT) for p in pages]
prev = sorted(glob.glob(os.path.join(ROOT, E, "cad", "**", "preview", "*.png"), recursive=True))
prev = [os.path.relpath(p, ROOT) for p in prev]
booklet = f"dist/pdf-a4/{item}.pdf"
common = ["judges/JUDGES.md (read only the section for your letter, plus §0 and the end sections)", "design/GUIDANCE.md"]
X = {
 "A": [f"{E}/spec.md (BOM)", f"{E}/cad/ (sources, meshes, print_notes.md, check_mesh.json)", "print/compatibility.md", "print/fit_coupon/print_notes.md"],
 "B": [f"{E}/spec.md", f"{E}/topups.csv", "release/topup_ledger.csv", f"{booklet} (BOM box)", "pages: " + ", ".join(pages)],
 "C": [f"{E}/spec.md", f"{C}/premise.md", booklet, "pages: " + ", ".join(pages)],
 "D": [booklet, "pages (VIEW THEM with the Read tool): " + ", ".join(pages), "design/STORY_BIBLE.md", "design/comparison_set.md", "design/style/ (assets.svg, contact_sheet.png, style_test.md)"],
 "E": [booklet, "pages (VIEW THEM): " + ", ".join(pages), f"{C}/story.md", "design/STORY_BIBLE.md", "design/comparison_set.md"],
 "F": [f"{E}/spec.md", f"{E}/cad/ (sizes, magnets, print_notes.md)", f"{C}/story.md", booklet, "pages (VIEW THEM): " + ", ".join(pages), f"{E}/bom.md if present"],
 "G": [f"{E}/spec.md", f"{C}/story.md", booklet, "pages (VIEW THEM): " + ", ".join(pages)],
 "H": [f"{E}/spec.md", f"{C}/premise.md", f"{C}/story.md", booklet, "pages (VIEW THEM): " + ", ".join(pages), "design/JOURNEY.md", "content/map/stations.yaml"],
 "K": [f"{E}/spec.md", f"{E}/cad/ (fit parameters, print_notes.md)", "part previews: " + ", ".join(prev), booklet],
 "L": [f"{E}/ (all files)", f"{C}/ (all files)", booklet, "design/STORY_BIBLE.md", "design/comparison_set.md", "NOTICE.md", "research/url_ledger.csv"],
 "M": [f"{E}/spec.md", f"{C}/story.md", f"{C}/premise.md", "pages: " + ", ".join(pages)],
 "N": [f"{E}/spec.md", f"{E}/cad/print_notes.md", booklet, f"{C}/story.md", "pages: " + ", ".join(pages)],
 "P": [f"{E}/spec.md", f"{C}/story.md", f"{C}/premise.md", booklet, "pages: " + ", ".join(pages), "design/JOURNEY.md", "content/map/stations.yaml", "experiments/selection.json", "release/INDEX.md"],
 "Q": ["part previews (VIEW THEM): " + ", ".join(prev), "booklet pages (VIEW THEM): " + ", ".join(pages), f"{E}/spec.md", f"{E}/cad/ (parameter names, print_notes.md orientation)", f"{C}/story.md", f"{C}/illustrations/*.svg", "design/style/assets.svg"],
 "R": [booklet, "pages (VIEW THEM): " + ", ".join(pages), f"{E}/spec.md", f"{C}/story.md", "design/STORY_BIBLE.md (cast)", "templates/booklet-*.css (read-only)"],
}[L]
outdir = f"judges/verdicts/{item}/round-{rnd}"
os.makedirs(os.path.join(ROOT, outdir), exist_ok=True)
txt = f"""You are judge {L}, an independent reviewer for the StemJourney open-source home-science programme.
Project root: {ROOT}. You may write ONLY the file {outdir}/{L}.json.

Item under review: {item}, round {rnd}.
Booklet format (HUMAN_DIRECTIVES 11, from round 9): every booklet is a {NP}-page comic booklet (20–24 panels, 4 per page) laid out per design/BOOKLET_TEMPLATE.md — you may read that file and HUMAN_DIRECTIVES.md {ITEMS} in addition to the inputs below. The old '2–6 pages' rule no longer applies; the print target is 72 g / 3.6 h{"; 90 g / 5 h is the hard cap" if BF.legacy(item) else "; above it the print is allowed and penalized by tier, and the page count comes from the page ladder (HUMAN_DIRECTIVES 25, judges/JUDGES.md Added checks)"}. From round 13 also apply the 'Added checks (HUMAN_DIRECTIVES 12)' section of judges/JUDGES.md (you may read HUMAN_DIRECTIVES.md item 12 and design/PAGE12_ROTATION.md).{chr(10) + PAGE_MAP if PAGE_MAP else ""}
Read exactly these inputs (rule 30) and nothing else of the project (never other verdicts, never earlier rounds, never PROGRESS.md):
""" + "\n".join("- " + p for p in common + X) + f"""

Your remit, questions, 1/3/5 anchors, band differences and pitfalls are in judges/JUDGES.md under your letter ({L}).
{"Judges F and L are PASS/FAIL checklists: score 5 if every checklist item passes, otherwise 1." if L in "FL" else "Score 1-5 as an integer: 4 = ship with minor polish; 5 = nothing to fix on this dimension."}
{"You MUST open and look at every PNG listed (Read tool) and name each file you compared in evidence; a verdict that does not is invalid." if L in "DQR" else ""}

Procedure: first write a provisional verdict file within your first few steps (so it never stays empty), then read carefully and overwrite it with the final verdict.
Verdict JSON shape (MASTER_PROMPT §5):
{{"judge":"{L}","item":"{item}","round":{rnd},"score":4,"carried_from_round":null,
 "evidence":["specific observations with file, section or page"],
 "blocking_fixes":["file + section/page + exact change needed for a 5"],
 "non_blocking":[],"confidence":"high|med|low"{',"checklist":[{"item":"...","result":"PASS|FAIL"}]' if L in "FL" else ""}}}
Every blocking fix must name a file and a section or page. "Make it more engaging" is not a fix.
Be rigorous and honest; a conservative verdict is correct. Reply with one line: score and number of blocking fixes.
"""
p = os.path.join(ROOT, outdir, f"{L}.brief.txt")
open(p, "w").write(txt)
print(p)
