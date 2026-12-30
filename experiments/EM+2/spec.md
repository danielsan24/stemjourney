---
exp_id: EM+2
code: EM+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Weighing an Invisible Pull"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 3
session_minutes: {9-12: 45}
print_hours: 2.3
filament_grams: 66.7
source_candidates: [CAND-336]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+2: Weighing an Invisible Pull (activity card)

English only, six pages (`pages.json`). The words to print are in `contract.json`.

## 1. What the card does
A small stand on the kitchen scale holds the magnet wand of station 21, its head out beyond the scale's edge. Below it, on the table, stands a big printed screw with a steel coin sealed inside (capsule R of station 21). The screw does not touch the wand, and still the scale shows more: the coin pulls the magnet down. Every full turn of the screw makes the gap 4 mm wider. The child reads the grams after 0, 1, 2, 3 and 4 turns.

- **Question:** How fast does the magnet's pull fade as the gap grows?
- **Result:** the first turn takes away the most. After the first turn less than half of the pull is left, often about a third. The second turn does the same again. After four turns almost nothing is left. The last numbers are so small that one gram more or less changes a lot.
- **Idea:** magnet and steel pull each other equally hard, so a scale under the magnet can weigh the pull. The pull fades very fast with the gap.
- **One thing to change:** the gap.
- **Guesses:** the same number of grams each turn; the first turn the most; almost nothing at first, then suddenly gone.
- **Go further (9–12):** draw the five dots and a smooth curve through them. Use it to guess the number for one and a half turns, then test it.
- **Band:** 9–12.

## 2. Steps
1. Set the stand on the scale, its front level with the edge of the platform. A grown-up puts the full bottle on its frame.
2. Slide the wand into the slot chosen the day before: three dots down, as far as it goes.
3. Switch the scale on and press tare: 0.
4. Turn the screw right down in its nut. Slide it under the wand: the head stands inside the ring on the lid. A grown-up tapes both feet of the nut.
5. Lay the paper strip, cut by the grown-up the day before, on the lid. Turn the rim to the left until the strip only just slides. Pull it out. The thread decides where the pointer ends up: if it is not at the front, a small bit of tape on the front of the rim is the pointer. Tape on the nut, a line under the pointer: this is turn 0.
6. Guess first.
7. Hands off the table. Read the scale and write the number down.
8. One full turn to the right, until the pointer is over the line again. Hands off, read, write. Do this four times.
9. Turn back up four turns, check with the paper strip (if it does not only just slide: turn the rim until it does, draw a new line) and do it all again, three times in all. Take the middle number.

**Who holds what:** one hand turns the rim, the other steadies the nut; nobody touches anything during a reading. **Taking apart:** screw right down, wand out, bottle off, tape off.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | 9 of 10 simulated homes | middle |
|---|---|---|
| paper gap (turn 0) | 68 to 202 g | 117 g |
| 1 turn | 19 to 55 g | 36 g |
| 2 turns | 7 to 16 g | 11 g |
| 3 turns | 2 to 6 g | 4 g |
| 4 turns (if the coin stays up against the capsule floor: 0 to 3 g, at most 5; the card says "a few grams or less") | 0 to 2 g | 1 g |
| left after turn 1 / turn 2, of the reading before | 25 to 35 % / 26 to 37 % | 30 % / 29 % |
| first turn's share of all that is lost | 66 to 75 % | 70 % |
| three tries differ, turn 0 / turn 1 | 1 to 17 g / 1 to 8 g | 6 g / 3 g |
| one and a half turns | 12 to 32 g | 18 g |

**4000 simulated homes** (coin, magnet, steel, print error, paper gap, place under the magnet, hanging head, bending, scale and turning error, all varied at once):

| what must be seen | this card | every gap set with a ruler (±1.5 mm) | capsule the wrong way round |
|---|---|---|---|
| the first turn takes away the most | 100 % | 83 % | 92 % |
| less than half left after turn 1 and after turn 2 | 100 % | 73 % | 73 % |
| turns 1, 2 and 3 each show a smaller number | 100 % | 96 % | 48 % |
| a tenth or less after 4 turns | 100 % | 100 % | 97 % |
| **all four** | **100 %** | 67 % | 32 % |

The 100 % are the model's, over the ranges it assumes; no bench run has checked them. The largest unknown is the coin's steel (65 to 110 % of the model's pull, assumed); it moves all numbers together and leaves the pattern as it is. **The day before,** the grown-up tries steps 3 to 8 once.

**Never on the card:** "double the gap" or an exact law. The coin always lies at least 5 mm below the magnet (wand 1, lid 3, capsule 1), so the gap that the child sees is not the distance to the steel.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): small numbers, a number that drops while the screw goes up, more than about 5 g left after four turns, scale switches off, nut lifts or turns, rim comes down too early, numbers far apart.

## 5. Time
Print 2.3 h (slicer estimate). Grown-up: 5 minutes for clearing and test fit, 10 minutes the day before for capsule, paper strip, slot and one try. Session 45 min: set-up 10, guess 3, three series 15, result and talk 10, clean-up 7. The graph takes about 10 minutes more (said on page 3). Estimates.

## 6. Reuse, checked against the CAD
`cad/em_plus_2.py` imports `experiments/EM-1/cad/em_1.py` and takes every size from it.
- **Wand:** head Ø 32, handle 16 wide, length 120 (`em_1.py:85`), height 10.5 (`:86`), skin 1.0 (`:43`), dots on the magnet's face (`:125-136`). It is posed in all three slots, nominal and 0.15 mm tighter.
- **Capsule R:** Ø 36 (`:87`), floor 1.0 (`:44`), pocket 5.2 high (`:66`), so a 1.67 mm coin can shift by 3.5 mm. The capsule lies with its floor up against the lid. The magnet lifts the coin to the floor; when the pull is weaker than the coin's weight (after about four turns) the coin drops. The model includes this.
- **EM+1's stand is not used:** its room is 66 mm wide with a scale post in the middle, too narrow for a capsule of 36 mm under the magnet. This card does not need EM+1.

A family without wand and capsule prints both alone (12.1 g and 5.2 g, model estimate) with one pause at 6.2 mm, one disc magnet and one steel 1, 2 or 5 euro cent coin.

**The pull was worked out anew.** `EM-1/model.py` gives 93 g at 4 mm with a formula made for sorting coins. It leaves out the magnetism that runs sideways through the coin. The equations of EM+1's model, with the coin as two layers, give about twice as much close to the magnet and about the same at 16 mm.

## 7. Printing
One plate on both beds. OrcaSlicer, Bambu Lab A1, stock profile: **66.7 g, 2.3 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| part | count | size (mm) | what it does |
|---|---|---|---|
| stand (printed) | 1 | 112.5 × 70 × 64.4 | on the scale; three slots for the wand, frame for the bottle |
| nut (printed) | 1 | 60 × 92 × 42 | on the table, two feet for tape; the screw turns in it |
| nut_L (printed, spare) | 0 | 60 × 92 × 42 | looser nut, 0.10 mm more room on each side; only if the screw is still stiff after ten turns (`fit_variants.3mf`) |
| screw (printed) | 1 | 57 × 52 × 47 | closed lid with a ring, rim with a pointer, room for capsule R; 4 mm a turn |
| wand (from EM-1) | 1 | 120 × 32 × 10.5 | holds the one magnet, sealed inside |
| capsule R (from EM-1) | 1 | Ø 36 × 9.7 | holds the steel coin, sealed inside |

**Needed:** a flat kitchen scale that shows single grams, its platform at least 12 cm long, 8 cm wide and 16 to 50 mm above the table; a plastic drinks bottle, 0.5 litre, full of water, cap shut tight; tape; 1 sheet of paper; a ruler; a pencil. **Nice to have:** squared paper for the graph. **Top-up:** none; the magnet, Ø 25 × 5 mm, is the one bought for EM-1.

## 9. Safety
| hazard | rule |
|---|---|
| magnet | one only, Ø 25 mm, sealed in the wand; no other magnet out; never opened. at least 10 cm from phones and bank cards, at least 15 cm from anyone with a pacemaker or other implant |
| pinch | designed out at the coin: lid and capsule keep the magnet 5 mm from it. Then: no finger between the wand and any steel, or between head and lid; scissors away |
| small parts | the coin is sealed in capsule R (36 mm), the capsule taped inside the screw; no loose coins on the table |
| stand tips | without the bottle it does. Full bottle on first, off last; 1.7 times the largest pull (model estimate) |
| nut lifts | both feet taped before the screw goes up |
| water | bottle full, cap shut tight, dry outside; wipe drips at once, wet floors are slippery; keep water off the scale |
| scale's battery | its door stays shut |
| broken bits | check all parts before every session; bin bits; a wand or capsule that opens is never used again |
| under 3 | wand, capsule, screw, scale and broken bits out of reach, during and after the session |
| sealing a new wand or capsule | grown-up alone, at the print pause; hot nozzle and bed; loose magnet and coin never in a child's hand |

No heat, chemicals, pressure, noise, light, blades, or thrown or fast parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-336: Pineida, Dominguez, Zavala, Cubillos, open-source rig for measuring the force between permanent magnets, ASEE 2026 (https://nemo.asee.org/public/conferences/374/papers/53784/view); licence not named, so treated as not allowed and cited by URL only. **Redesign from concept: no geometry, text or images copied.** Stand, nut and screw are original designs. The wand and capsule are the project's own parts. No outside source was used for the CAD.

## 11. Not yet known
Nobody has made this design yet. A bench run must confirm the grams, that the screw turns easily, that tape holds the nut, and that common kitchen scales keep their zero and follow a few grams after tare (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **The magnet is on the scale, the steel on the table.** Before, it was the other way round. Now the reading goes up, not below zero, and the steel inside the scale pulls with a steady force that tare takes away. The "control run" and its tall pot are no longer needed.
- **A screw under the coin sets the gap,** not a tower with a lead screw over the scale. The triage asked for gaps on a ruler stand: a gap set with a ruler shows the pattern in 67 % of homes, a counted turn in 100 %. Turn 0 is found with a strip of paper, so the height of the scale does not matter.
- **Out:** tower, lead screw, carriage and clamp, stop ring, the yoghurt pot, the 1 mm gap, the 6–8 sibling role, the story sections.
- **The curve:** "a few hundred grams at 1 mm" and "doubling the gap" are gone. The numbers are those of section 3.
- **Five readings** at steps of 4 mm instead of eight or more gaps.
- **The bottle stays** as ballast. 58 g, 1.8 h (planned) → 66.7 g, 2.3 h (slicer).
