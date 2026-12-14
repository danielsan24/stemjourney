---
exp_id: EM+4
code: EM+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Leaves That Push Apart"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.8
filament_grams: 40
source_candidates: [CAND-086]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+4 — Leaves That Push Apart

## 1. Concept
Rubbing a plastic straw gives it an electric charge, and charge spreading onto two foil leaves makes them push each other apart, because like charges repel.
- **6–8:** a rubbed straw has an invisible "static" push and pull; when it comes near the top of the box, the two foil leaves inside spring apart.
- **9–12:** rubbing moves tiny charged particles (electrons) between materials, leaving the straw charged. Near the electroscope, the straw pushes like charges down into the leaves (they spread without being touched); touching shares charge so the leaves stay apart after the straw leaves. Two leaves with the same charge repel. Moist air leaks charge away, so the effect is best on dry days.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | rubs the straw on hair or paper, brings it near the top plate, watches the leaves; touches the plate with a finger to "empty" it | compares rubbing materials (hair, paper towel, cling film); compares "near but not touching" with "touch then take away"; scores leaf spread on the printed angle scale |
| reading | read-aloud by the adult | reads alone |
| steps the child does | rub → bring near → watch → finger-touch to reset, 3 times | 3 rubbing materials × 2 ways (near / touch), each scored 0–4 on the angle scale; one "humid breath" test |
| prediction form | pick a picture: leaves together or apart | sentence + reason for each test, with a guessed score |
| why-it-works | contrast picture: un-rubbed straw (leaves hang) vs rubbed straw (leaves apart, same-sign marks on both) + ≤ 2 sentences | Claim–Evidence–Reasoning with their score table |

## 3. Pedagogical devices used
- **POE:** predict leaf spread → test → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the score table.
- **Productive failure:** Pia's first leaves are cut from thick, double-folded foil and do not move; thin single strips swing apart (introduced MS-1). A second, natural failure: on a humid day or after breathing on the straw, nothing happens, which leads to the "dry air" explanation.
- **Dialogic prompts:** "What changed when you rubbed it?", "Why do the leaves stay apart after the straw has gone?", "What does your finger do to the charge?"
- **Guided-discovery fading:** build pictured; the 9–12 materials comparison is planned by the child.

## 4. Builds on
- **Earlier episodes:** EM-1 (an invisible pull and push that acts across a gap; testing which materials respond). This episode contrasts magnetism with a different invisible force.
- **Prerequisites for an optional entry:** EM-1 done (the idea of a force without touching). No part from EM-1 is needed.

## 5. Episode premise
On a dry winter morning, Teo's hair stands up after he pulls off his woolly hat, and the door handle gives Pia a tiny tick. Is it the magnet again? The children build a clear-window box with two foil leaves to catch the invisible push. Side-quest off the Invisible Pull Maze. Full premise: `content/EM+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** an un-rubbed straw does nothing. A straw rubbed 10 times on dry hair or a paper towel, brought within 2–5 cm of the top plate, makes the leaves spread (score 1–3); taking it away lets them fall. Touching and dragging the straw on the plate, then removing it, leaves the leaves apart; a finger on the plate makes them drop at once. The magnet wand does nothing to the leaves (aluminium foil is not pulled). Results are much weaker on humid days.
- **Designed expected failure (productive failure):** thick folded foil leaves stay still; thin single-layer strips 8 × 40 mm work. Recovery: re-cut lighter leaves.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| leaves never move | humid air or a damp straw; leaves too heavy | do it on a dry day (heating on, windows shut); dry the straw; use single-layer foil strips |
| leaves move once, then never again | the box has collected charge, or the straw has lost it | touch the plate with a finger to reset; re-rub the straw 10 times |
| leaves stick to the window | the cling-film window is charged | wipe the window with a slightly damp finger, then let it dry; or roll the film edge tighter |
| leaves touch the clip and tangle | leaves hung crooked | rehang both from the one hook so they hang flat against each other |
| straw sparks or "ticks" | strong rubbing on a very dry day | nothing to fear (a tiny static tick, like a door handle); rub less |

## 7. Time
- **Printing:** ≈ 1.8 h (housing 1.1 h, lid with plate collar 0.4 h, angle-scale card holder 0.3 h). Under the 4 h cap.
- **Family session:** 6–8: 35 min; 9–12: 45 min.
- **Adult prep:** 10 min: straighten one paper clip into a hook-rod and push it through the lid (sharp end trimmed by bending into a loop); cut the foil leaves (6–8) or supervise cutting (9–12).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| housing | square open box with a large front window frame (cling film stretched and taped) and a moulded angle scale behind the leaves (0–4 marks) | 90 × 60 × 100 | PLA | — |
| lid with plate collar | insulating lid; a central bore holds the paper-clip rod; on top, a collar holds a 40 mm foil-covered card disc as the top plate | 90 × 60 × 15 | PLA | rod bore 1.2 mm with a split-collar pinch (adjustable for clips 0.9–1.2 mm) |
| angle-scale card holder | slot behind the window for a printed paper scale card (alternative to the moulded scale, for larger marks) | 80 × 20 × 10 | PLA | — |

All parts print without supports: the housing prints open side down with the window as a frame; the lid prints flat. PLA is a good insulator, so no extra insulation is needed. Walls ≥ 1.2 mm (not load-bearing).

**Home kit:** 2 plastic straws; 1 paper clip; aluminium foil (two strips 8 × 40 mm, plus a 40 mm disc on card); card; cling film; tape; a paper towel; the child's own hair (or a cling-film scrap) to rub on.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Electricity (rule 17, F2):** static only, made by rubbing; no batteries, no mains, no stored charge (no jar or capacitor is built). Any spark is a tiny tick like a door handle.
- **Small parts (rule 21, F13):** the paper clip is bent and fixed through the lid by the adult and stays captive inside the 90 mm housing; foil leaves are inside the box. Younger children in the house: the box is safe to handle; spare clips are put away.
- **Tools (F14):** the adult bends the clip (pliers or fingers) and turns its cut end into a loop so no point sticks out; 6–8: the adult cuts foil; 9–12: child-safe scissors with the adult present.
- **Magnets:** none are used (the EM-1 wand is shown only as a contrast check, if the family wants; it stays sealed).
- **Heat, chemicals, water, pressure, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** bends and fits the rod; cuts or supervises cutting; chooses a dry day; asks "what does your finger do?"
- **What the child does:** builds the box, hangs the leaves, rubs, tests, scores, records.
- **Clean-up:** recycle foil scraps; keep the electroscope for EM+5 if the family does it.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — electrical phenomena in everyday life (static), materials and their properties; technology — build and use a simple detector.
- **NGSS (K–6 practices):** asking questions; planning and carrying out investigations; constructing explanations. Content pointer: 3-PS2-3 (cause-and-effect of electric interactions between objects not in contact).

## 11. Licence provenance
- Source candidate CAND-086 (seed): "Physics kit family: Electrostatics", from the seed catalogue (`research/seeds.jsonl`, SEED-086; kit-family title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The leaf electroscope is a public-domain classroom instrument (18th century); the housing, window frame, plate collar and scale are original designs.
