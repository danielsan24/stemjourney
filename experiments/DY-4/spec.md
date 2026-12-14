---
exp_id: DY-4
code: DY-4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Stubborn Spinner"
tier: core
week: 28
arc: 4
row: R06
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 1.1
filament_grams: 35
mass_model: corrected
source_candidates: [CAND-162]
licence_provenance: redesign-from-concept
status: stage1
---

# DY-4 — The Stubborn Spinner

## 1. Concept
A spinner whose two bumps sit crosswise on its curved belly rocks when spun one way, and the hard table's grip turns that rocking into a spin back the other way; a spinner with its bumps in line does not.
- **One variable:** which spinner (spinner 1: bumps in line; spinner 2: bumps crosswise), each spun both ways. Kept the same: size, weight, table, a gentle spin.
- **6–8:** spinner 2's crosswise bumps make it rock when spun to the left, and the table pushes it back.
- **9–12:** the bumps put the mass on a slant to the curve of the belly; grip at the table couples rocking and spinning; the left spin feeds rocking and the rocking, through the table's grip, drives spin to the right. No energy is made: the back spin is always slower than the start.

Science note (judge M): targets "it has a motor or a magnet inside" and "it makes its own energy". The booklet says only what the model supports (contract `model_checks`); the paper-pad test says "seldom", not "never".

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | meets both spinners; spins each both ways and taps an end; ticks the card | the same, 4 spins per spinner per way, a full tick grid, CER |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–6 look and press; Try it 1: spin both to the right (designed failure); Try it 2: 4 left spins each, tap an end | the same; the 9–12 Logbook adds right spins of spinner 2 as a check |
| 6–8 choice (changes the outcome) | chooses the way to spin next after the first spins fail (the If-it-doesn't-work hint asks "what else could you change?"); their choice makes the result | chooses the order of tests and predicts each tick |
| show someone | asks someone to spin spinner 2 the "wrong" way and watches their face | explains to someone why it turns back, and why the back spin is slower |
| prediction form | pick a picture: stops, keeps spinning, turns back | sentence + reason for each spinner |
| why-it-works | contrast picture (spinner 1: spins, stops; spinner 2: rocks, turns back) + ≤ 2 sentences | Claim–Evidence–Reasoning with the tick grid |

## 3. Pedagogical devices used
- **POE**, **5E** spine, **CER (9–12)**, **dialogic prompts** ("What do you notice just before it turns back?"), **fair test with a control** (spinner 1: same size and weight, bumps in line).
- **Productive failure (Try it first):** Try it 1 spins both spinners to the right; nothing turns back (model: 0 of 4). The reader's own spins fail first; the recovery (a question: "What else could you change about the spin? Choose one thing and try it.") is only in the If-it-doesn't-work box and the Story Return.
- **Difficulty:** stays 1. No new device, skill or method: spinning by hand and ticking a card; the soft-surface test of the prepared spec moved to Try this too, and the rocking timer was dropped.

## 4. Builds on
- **Earlier episodes:** DY-2 (spin; the same weight in a different place changes the spin). DY-1 is not recalled (it is being redesigned without a squeezed bottle, HUMAN_DIRECTIVES 29; nothing here mentions one).
- **Prerequisites for an optional entry:** not optional.

## 5. Episode premise
Rain keeps the club in the Hum Room. Signora Ines wants one surprise for her mystery shelf: a card that tells visitors which spinner to spin and which way, so it turns back on them. The two printed spinners look the same. Full premise: `content/DY-4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model estimate, not bench-tested; `expected.md`):** on a bare, hard, level table, spinner 2 spun gently to the left rocks end to end and turns back on about 3 of 4 spins (3.39, spread p05–p95 1.81–3.71); spun to the right it slows and stops (0 of 4). Spinner 1 never turns back. Tapping an end of spinner 2 starts it turning to the right. A hard flick can carry it past.
- **Designed expected failure:** Try it 1 spins both to the right: nothing turns back. Recovery: the other way.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| nothing turns back (designed) | spun the happy way (to the right) | the child chooses one thing to change (the way is what they find) |
| it keeps spinning and never rocks | spun too fast | spin more gently, less than one turn each second |
| it slides away while it rocks | table not level | pencil level check; another table or a tray |
| rocks a little, then stops | a cloth or mat damps the rocking | bare, hard table |
| both do the same every way | spinners mixed up | look at the moulded number on top |
| a spinner or a bump cracks | damage | stop; reprint before the next session |

No fits, so no fit variants. No recovery uses a tool or a blade.

## 7. Time
- **Printing:** ≈ 1.1 h, 35 g (cad_check model estimate with the print settings line: 100 % infill, 0.12 mm layers; solid masses 17.5 g each; a slicer will likely give more hours at 0.12 mm). Light tier. CAD done (stage 2A, run 7).
- **Adult prep:** check the spinners 3 min (day before) + set-up 2 min + clean-up 2 min = 7 min. **Session:** 30 min (6–8) / 45 min (9–12). Sum ≤ the session cap (45 / 60 min).
- **Judgement call:** the prepared spec's adult sanding is dropped (sandpaper is not in HOME_KIT). Stage 2A prints the belly with fine layers (variable layer height or 0.12 mm) so it rocks smoothly; a rough belly is reprinted.
- A1 mini: native fit (no part over 170 mm; `tools/cad_check.py` confirms). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | planned |
|---|---|---|---|---|
| spinner 1 | half-ellipsoid hull 85 × 24 × 11 with a flat deck; two round bumps (20 mm across, 5 mm thick, level with the deck) straight across from each other at the middle; "1" cut in the deck | 85 × 52 × 11 | PLA, 100 % infill, 0.12 mm layers | 17.5 g solid (model estimate) |
| spinner 2 | same hull and same mass (17.5 g); the two bumps at opposite diagonal corners (x = ±26 mm), mass axes 10.5° off the hull axis (as built), skewed so it turns back when spun to the left (anticlockwise seen from above; rolling simulation in cad/dy_4.py); "2" cut in the deck | 85 × 47 × 11 | PLA, 100 % infill, 0.12 mm layers | 17.5 g solid (model estimate) |

Neutral names: the numbers carry no answer; no arrow or "~" mark is moulded (an arrow would give away the direction). Both print deck on the bed, belly up (the bumps are level with the deck, so the deck is flat), no supports, no brim. Skew direction is one CAD parameter.

**Home kit (HOME_KIT names):** Needed: a smooth hard table (a place: bare, level, ≥ 40 × 40 cm, no cloth or mat); pencils (1, round, level check). Nice to have: pencils (write, or say it), paper (journey map; 4 sheets for Try this too), markers, yoghurt pots. The result depends on the surface: not measured; the family check is the pencil level test and "bare, hard". **Top-up:** none (yearly Core top-up cap EUR 40, HUMAN_DIRECTIVES 28: untouched).

## 9. Safety notes (feeds the Grown-up check)
GUIDANCE §7.1, word for word: "Printing is a grown-up job. Print in a ventilated room; children stay away from the running printer."; "any part under 30 mm is trapped inside a printed part or handled by the adult"; "anything that spins or flies is guarded and never aimed at a person". The spinners turn slowly on the table and cannot fly; the booklet adds "never throw a spinner" (story-world hazard, §7.3). Both parts 85 mm long, no small parts; bumps solid, 20 × 5 mm (a snapped bump is a small piece: bin it). §7.3 lines used: check before every session, younger children (snapped bump), who does what, stop condition, story-world hazards, clean-up. No water, magnets, batteries, heat, pressure, tools. No orchestrator limit differs from GUIDANCE. `load_steps` is empty: no loaded or stored-energy part.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — observe, describe and compare motion; formulate hypotheses and test them.
- **NGSS:** planning investigations with a control; constructing explanations. 3-PS2-2 (patterns of motion).

## 11. Licence provenance
- CAND-162 (rattleback seed, printables model 455579, https://www.printables.com/model/455579-rattleback, not fetched, URL from research/seeds.jsonl SEED-162; licence not established). **Redesign from concept: no geometry, text or images copied.**

## 12. Stage 1 decisions (s1-r7-DY-4, 2026-12-10)
- **Answer:** spinner 2 spun gently to the left turns back (about 3 of 4); to the right it stops; spinner 1 never. Tokens in contract.
- **Story need:** the mystery-shelf card must say which spinner and which way (set up pages 4–5); only the tick card answers it (page 12: "spinner 2, to the left").
- **Guesses (surface reasons):** Teo "neither: same size, both just stop" (wrong); Mira "both turn back if you spin them hard enough" (wrong); Pia "spinner 2: its bumps look crooked" (right, no mechanism).
- **Recall (DY-2):** "With the tops, the same weight in a different place changed the spin." Next Pull to DY-5 (glider).
- **Stations:** 23 → 24 (`tools/ids.py`).
- **Figures:** `make_figs.py` will set `L10N_LABELS = True`.
- **Changed from the prepared spec (judgement calls):** (1) designed failure is now the right-way spin, not the tablecloth: a cloth is not in HOME_KIT, and the soft-surface failure modelled 11 % "not visible" in simulated homes (rule: < 5 %), so it is demoted to Try this too (paper pad, "seldom"); (2) "~"/"=" marks and the moulded arrow replaced by numbers 1 / 2; (3) adult sanding dropped (no sandpaper in HOME_KIT); (4) timer and ruler dropped (counts only).
- **Difficulty:** 1 → 1.

## 13. Expected-result model (`model.py`, `expected.md`; modelled, not bench-tested)
Reduced rattleback: rocking growth = gain × sin 2δ × grip − surface damping; a try turns back when growth exceeds a threshold, less a share of too-fast spins.
- spinner 1 → 2 on the table: clear (ratio 4.8); homes 2.0 % not visible, 81.8 % clear.
- designed failure, right → left (spinner 2): clear (4.5 / 5.0); homes 3.0 % not visible, 78.2 % clear.
- paper pad → table (Try this too): clear nominal, homes 11.2 % not visible: supporting only.
- Worst case, all at once: spinner 2 turns back 0.07 of 4 (not visible). Reported, not a stop (homes < 5 % not visible, ≥ 2/3 clear).

## 14. Measured page fit (`tools/page_skeleton.py`, scratch/DY-4/s1-r7-DY-4/skel.md)
Pages: 14 (page ladder: adult 303.8 mm, instructions 660.0 mm)

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 193.3 | 73.7 | 27.6 | yes | met |
| 3 | 110.5 | 156.5 | 58.6 | yes | met |
| 7 | 190.7 | 76.3 | 28.6 | yes | met |
| 8 | 177.6 | 89.4 | 33.5 | yes | met |
| 9 | 129.3 | 137.7 | 51.6 | yes | met |
| 10 | 162.4 | 104.6 | 39.2 | yes | met |

SKELETON OK. Translations run 10–30 % longer; page 2 and page 7 have the least room (≈ 74–76 mm). The spinning safety line is printed in full on pages 3, 7, 8 and 9; nothing points back.
