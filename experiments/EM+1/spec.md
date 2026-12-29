---
exp_id: EM+1
code: EM+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Far Does the Magnet Reach?"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 40}
print_hours: 1.8
filament_grams: 58.7
source_candidates: [CAND-333]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+1: How Far Does the Magnet Reach? (activity card)

## 1. What the card does
The magnet wand of station 21 lies in the drawer of a small stand. A steel paper clip on a string sticks to the stand's underside, right below the magnet. The child pulls the string slowly: the clip lets go and floats in the air. Pull on, and the gap grows, until the clip falls. A scale behind the clip shows how wide the gap was.

- **Question:** How far away can the magnet still hold up a paper clip?
- **Idea:** a magnet pulls steel across a gap without touching it, and the pull fades very fast as the gap grows.
- **One thing to change:** the gap.
- **Then, at a gap of 15 mm:** paper, card and foil slid into the gap. Many children expect the foil, a metal, to drop the clip. The pull goes through all three.
- **Go further:** a second clip hooked under the first. Twice the weight, but the gap is only about 4 mm smaller, not half.
- **Band:** 9–12.

## 2. Steps
1. A grown-up tapes both feet of the stand to the table.
2. Slide the wand into the drawer: three dots down, handle to the right. One dot shows from below, under the handle, beside the stand.
3. Lift the clip to the stand's underside, over the hole in the base. It sticks.
4. Guess first: how wide can the gap get before the clip falls?
5. One hand on a foot of the stand. Pull the string slowly until the clip lets go. It floats!
6. Pull on, slowly. The clip falls? Keep the string still.
7. With the other hand, lift the clip until the string is tight. Read the number at its top, eyes level. Three times, middle number.
8. Set the clip to 15 and stick the string to the table with tape. Guess, then slide paper, card and foil into the gap, one at a time, flat and close under the stand, without touching the clip.

**Who holds what:** one hand pulls the string, the other holds the foot, later the clip. The grown-up can hold the string still. It comes apart by sliding the wand out of the front; the clip stays on its string.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | 9 of 10 simulated homes |
|---|---|
| widest gap, one clip | about 22 to 28 mm, often about 25 |
| largest minus smallest of three tries | 1 to 6 mm, often about 3 |
| pull at a gap of 15 mm | 4 to 8 times the clip's weight, often about 6 |
| widest gap, two clips | about 19 to 24 mm; about 4 mm less than one clip |
| pull that takes the clip off the underside | about 0.4 N |

**4000 simulated homes** (strength of the magnet, play of the wand, length and wire of the clip, steel, knot and string, a jerky hand and the reading, all varied at once):

| arrangement | works in |
|---|---|
| the clip floats across more than 15 mm | 100 % |
| "about 25 mm" is the nearest of the three guesses (0, 10, 25 mm) | 100 % |
| **this card: sheets in a 15 mm gap,** the clip is pulled with at least twice its weight, so a small nudge does not drop it | **100 %** |
| the same sheets 3 mm before the end of the reach | 40 % |
| the prepared card: a steel jar lid at 3/4 of the reach drops the clip (150 homes) | 18 % |
| two clips: at least 1.5 mm less | 93 % |

The 100 % are the model's, over the ranges it assumes; no bench run has checked them. The model works out the pull from the shape of the magnet and the clip; its largest unknown is the real steel (65 to 110 % of the model's pull, assumed). The pull fades so fast that this moves the reach by only about 4 mm. **The day before,** the grown-up tries steps 3 to 6 once.

**Never on the card:** that steel "blocks" the pull or drops the clip. See section 12.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): does not stick, falls at once, will not sink, numbers far apart, falls when a sheet goes in.

## 5. Time
Print 1.8 h (slicer estimate). Grown-up: 5 minutes for clearing, test fit and scale, 10 minutes the day before for string, sheets and one try. Session 40 min: set-up 5, guess 3, first float 5, three tries 10, sheets 10, clean-up 7. The go-further takes about 10 minutes more. Estimates.

## 6. Reuse, checked against the CAD
From station 21 (EM-1): the wand. `cad/em_plus_1.py` imports `experiments/EM-1/cad/em_1.py` and poses the real part. Checked there: head Ø 32, handle 16 wide, length 120 (line `HEAD_D, HANDLE_W, WAND_L`), height 10.5 (`HEAD_H`), skin over the magnet 1.0 (`SKIN`), three dots on the skin face (`wand()`). The magnet's face is on the flat side, so the wand lies flat, dots down. The prepared ring for an upright wand could not hold it.
A family without the wand prints it alone (12.1 g, model estimate) with a pause at 6.2 mm and one disc magnet.

## 7. Printing
One plate on both beds. OrcaSlicer, Bambu Lab A1, stock profile: **58.7 g, 1.8 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| part | count | size (mm) | what it does |
|---|---|---|---|
| stand (printed) | 1 | 102 × 122.3 × 46 | drawer for the wand, gap with a scale from 0 to 50 mm, hole for the string, two feet for tape |
| wand (from EM-1) | 1 | 120 × 32 × 10.5 | holds the one magnet, sealed inside |

**Needed:** 1 paper clip, plain steel, 30 to 35 mm long; string, thin, or sewing thread, 50 cm; tape; paper, card and aluminium foil, a piece of each about 10 × 15 cm; a pencil and paper to write on. **Nice to have:** a second paper clip of the same size (go further); a marker for the lines of the scale. **Top-up:** none; the magnet, Ø 25 × 5 mm, is the one bought for EM-1.

## 9. Safety
| hazard | rule |
|---|---|
| magnet | one only, Ø 25 mm, sealed in the wand, the wand held in a drawer; no other magnet out; never opened. 10 cm from phones, bank cards, pacemakers and other implants |
| pinch | designed out: no steel sheet goes near the magnet any more, and the drawer's floor keeps the clip 3 mm from it. Then: no finger between the wand and any steel; scissors away |
| small parts | the clip is at least 30 mm long, tied to its string, and a tape flag keeps the string in the base. The second clip is the grown-up's |
| stand tips | light, so both feet are taped down before the wand goes in |
| cutting | the grown-up cuts string and sheets |
| broken bits | check wand, drawer, columns, base and feet before every session; bin bits; a wand that opens is never used again |
| under 3 | wand, clips, string and broken bits out of reach, during and after the session |
| sealing a new wand | grown-up alone, at the print pause; hot nozzle and bed; loose magnet never in a child's hand |

No water, heat, chemicals, pressure, batteries, light, noise, or thrown or spinning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-333: "'Tuneable' levitating pencil", workshop contribution (L. Dvořák, World Conference on Physics Education 2024; licence not stated), https://indico.cern.ch/event/1162407/contributions/5930470, cited by URL only. **Redesign from concept: no geometry, text or images copied.** The floating paper clip is a long-standing public classroom demonstration. The wand is the project's own part.

## 11. Not yet known
Nobody has made this design yet. A bench run must confirm the reach, the three sheets and the second clip, and that the lines of the scale read well (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **One printed part, not four.** Out: ruler, ruler foot, sliding carriage and two wedges. The magnet stays still and the string moves the clip, so nothing heavy slides and nothing must be wedged. The scale is part of the stand.
- **The wand lies flat in a drawer,** dots down, as the triage asks.
- **The clip starts stuck and is pulled away.** The prepared card lowered the magnet until the clip jumped; "it jumps up and sticks" was its main failure. Now that is the start.
- **The steel lid is out.** The prepared card promised that it drops the clip at once. By the model it does so in 18 % of homes: a thin lid cannot carry all the field of this strong magnet, so the clip still floats. It was also the pinch hazard, and not in the home kit.
- **The sheet test (from EM+3) stays with paper, card and foil,** at 15 mm and not at 3/4 of the reach, so that a nudge does not drop the clip.
- **The gap:** "10 to 25 mm" is now about 22 to 28 mm.
- **Two clips** became the go-further.
- **Out:** story sections, bar scale, card paddles. 33 g, 1.1 h (planned) → 58.7 g, 1.8 h (slicer).
- EM+2 was to use this card's ruler stand. It gets a fixed drawer and a 0 to 50 mm gap instead; its spec must be checked against this CAD.
