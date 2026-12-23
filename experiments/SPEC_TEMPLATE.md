---
exp_id: <id>
code: XX-n               # topic code from design/topic_codes.yaml (Core XX-n, Optional XX+n); add the id there first
title: ""                 # child-facing title, no trademarks
tier: core | optional
week: 0                   # core only; optional: null
arc: 1-6                  # optional: the arc of its branch station
branches_from: <id>    # optional only: the core episode it branches from
row: R01..R12
bands: [6-8, 9-12]
difficulty: 1|2|3
session_minutes: {6-8: 45, 9-12: 60}
print_hours: 0.0
filament_grams: 0
source_candidates: [CAND-###]
licence_provenance: redesign-from-concept | adapted (licence, author, URL)
status: prepared
---

# <id> — Title

## 1. Concept
Name one science idea, in one sentence. Add one sentence each for the 6–8 level and the 9–12 level.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | | |
| reading | read-aloud by the adult | reads alone |
| steps the child does | | |
| prediction form | pick a picture | sentence + reason |
| why-it-works | contrast picture + ≤ 2 sentences | Claim–Evidence–Reasoning |

## 3. Pedagogical devices used
List each device by name, as it is defined in `design/GUIDANCE.md` §4: POE, 5E, CER (9–12), productive failure, dialogic prompts. For each, say where in the episode it appears and where it was first introduced.

## 4. Builds on
- **Earlier episodes:** concepts, parts or skills this episode reuses, with their ids. Write "none" for entry points.
- **Prerequisites for an optional entry:** what a family needs to have done first.

## 5. Episode premise
Two to three sentences: the puzzle in the world and the place in the arc. The full premise is in `content/<id>/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** what the child should see.
- **Designed expected failure (productive failure):** what goes wrong first, and why. The designed expected failure is set up so the reader's own build can hit it first: Try It says "try it" before the characters' failure panel, and the fix appears in the If-it-doesn't-work box or the Story Return, not in the step text.
- **Failure modes:** one table with three columns: symptom → cause → recovery. Include at least 4 rows: the designed failure, one row per fit variant (S/M/L), and the most likely household-item problem. No recovery uses a blade, sanding, or a tool outside the kit; a recovery that needs a new part says "ask a grown-up to print …".

## 7. Time
- **Printing:** estimated hours. Design target ≤ 3.6 h and ≤ 72 g (plan for ≤ 65 g so a fix has headroom); above that the print is allowed and penalized by tier, with a `Shrink pass:` line (over 72 g / 3.6 h) and a `Heavy print:` line (over 90 g / 5 h) here (HUMAN_DIRECTIVES 9 and 25). The weekly cap is 5 hours.
- **A1 mini:** one line, either `A1 mini: native fit` or `A1 mini: separate version, fits kept` followed by the parts that differ (for example `A1 mini: separate version, fits kept: base (196 → 180 mm long)`). Every printed part of every episode, in its stated print orientation and with the brim or skirt its print notes ask for, must fit the verified A1 mini printable area of 180 × 180 × 180 mm, and on the A1 mini the whole 180 mm is used (no edge margin). If the native design already fits, the episode says so ("A1 mini: native fit") and ships A1 mini plate layouts. If any part does not fit, the episode ships a separate A1 mini version ("A1 mini: separate version, fits kept", followed by the parts that differ), with its own plate layouts and fit checks, and names it in the booklet's printing note. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. The per-episode caps are checked on the reference estimate. An episode without a native fit or a separate version is not ready for judging.
- **Fits with objects we do not print:** one line listing every printed feature that meets a bought or household object (hole, bore, socket, slot, clip, pocket, peg, snap or any size that must fit it): the part and feature, the object, and the size in mm (for example `skewer holes Ø 4.3 in the side-stand heads (wooden skewers, about 4 mm)`). These fits never change in an A1 mini version (HUMAN_DIRECTIVES 18); the CAD module lists them in `A1MINI_FITS` with `meets: "bought: <object>"`.
- **Family session:** minutes for each band, which must be ≤ 45 for 6–8 and ≤ 60 for 9–12.
- **Adult prep:** minutes needed before the session, including the 2-minute test fit.
- **Sum:** prep + session + tidy for each band, written out, against the cap.

## 8. Bill of materials
- **Printed parts:** a table with the columns name · function · rough size (mm) · filament class (PLA / PETG + reason / LW-PLA) · S/M/L variant if it holds a bought object.
- **Home kit, Needed:** only items without which the experiment fails, each with quantity and allowed size range. Every item must be in HOME_KIT under its exact name. "None" is the best answer. If the result depends on the item's shape or size, the range is measured or marked "not measured", the model runs at its edges (§13), and the row carries the family's check that rules out an item that will not work (LESSONS 57).
- **Home kit, Nice to have:** pencil (or say it), the A3 journey map, coloured pencils or markers, a pot to store the parts, and any spare or decoration, each with a three-word reason.
- **Top-up:** list each item with its cost in € and a justification. If there is none, write "none". Any top-up must also be added to `release/topup_ledger.csv`.

## 9. Safety notes (feeds the Grown-up check)
Give one table: every printed part (including parts reused from another booklet and optional parts) and every home item × smallest dimension class (≥ 30 mm / captive in … / adult-only) × thin or loaded (inspect each session: yes/no) × pinch or rotating point. The Grown-up check sentences are generated from this table.

Cover every hazard under rules 17–22 (`docs/how-this-was-made.md`; the full text is `design/GUIDANCE.md` §7): magnets, small parts, launched or rotating parts, water, and tools. For each, say what the adult does and what the child does.

## 10. Curriculum fit
- **Indicazioni Nazionali:** the area or the goal it supports.
- **NGSS:** the practice it uses, for grades K–6.

## 11. Licence provenance
Give the source candidate URLs and their licences. Then state either "redesign from concept: no geometry, text or images copied", or the attribution line for allowed adaptations.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** the result of the experiment in one sentence.
- **Give-away list:** the words, shapes, readings and picture states that would reveal it. None of them may appear in child-facing text or pictures before the result page; answer-bearing parts get neutral names (a colour, a letter, a number).
- **Story need:** the hook problem, the result that resolves it, and the page where it resolves. If the story ends the same way without the experiment, change the hook.
- **Guesses:** who guesses what, with the child's reason; which are wrong.
- **Recall sentence:** the one plain sentence that restates the earlier idea (no adventure number, no title).

## 13. Measurement procedure and expected values
For each thing the child measures or counts: start reference, end reference, tool (in this booklet's kit), who holds, who reads, what is said or written. For each number the adult is told to expect: its id, unit and tolerance. The CAD stage computes every one of them from the model (`cad/oracle.json`); none is typed.

**Expected-result model:** An episode whose result is a measured quantity ships `experiments/<id>/model.py` and its `experiments/<id>/expected.md` (`$P tools/expect.py <id>`). An effect rated "not visible" must be redesigned before any CAD is drawn. Name the file and quote the verdict of every effect the child must see (clear / marginal / not visible) with its ratio, and add: "effect size modelled, not bench-tested".
- **One zero per comparison** (LESSONS 60; FL-5 stage 1): every height or length in the model is measured from a named zero (the water surface, the table, the hole, the base), and it is the same zero as the mark or rim it is compared with. Name the zero next to each input.
- **Household items that set the result** (LESSONS 57): when the result depends on the shape or size of a household item, give its measured range (what, how many) or write "not measured", quote the model's verdict at both edges of the range, and write the check that lets the family rule out an item that will not work.
- **The planned failure** (LESSONS 58): quote its verdict from the same model, with the child's reading error and over the assumption ranges. A marginal planned failure is redesigned or demoted to supporting evidence.
- **Recomputed when an input changes** (LESSONS 60): when a design input changes (a size, a count, a part), the mass (§8) and the session time (§7) are computed again, and the model is run again; write the new figures, never the old ones.

## 14. Page plan
For each of the 14 pages (`tools/booklet_format.py <id>`; plan: `design/BOOKLET_TEMPLATE.md`): the blocks it carries in reading order, each `required` or `optional (priority n)`. List the required lines of pages 2 and 3 by id. Nothing sends the reader back to an earlier page: what a step needs is repeated on its page. Plan every page at ≤ 85 % full (a target). Put the `tools/page_skeleton.py` table here: every page must fit 267 mm at full type size (the stop); 10 % free is a target, and each miss is reported with its mm.

## 15. What depends on what
For each CAD dimension, count or name that a sentence or a picture relies on: the quantity and every place that uses it. A later change to the quantity must visit every place in this list.

<!-- Judges read this file. Never write in it (or in contract.json) which judge or round asked for a change: say what is true and why. The history belongs in the pull request. -->
