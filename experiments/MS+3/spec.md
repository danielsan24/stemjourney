---
exp_id: MS+3
code: MS+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Stretchy Weighing Scale"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 25, 9-12: 40}
print_hours: 0.7
filament_grams: 16
source_candidates: [CAND-471]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+3 — The Stretchy Weighing Scale

An activity card (`design/CARD_TEMPLATE.md`), 6 pages, English only. The words to print are in `contract.json`.

## 1. Concept
A hanging rubber band stretches further when more weight hangs on it: twice the weight, about twice the stretch. Marks drawn for known loads turn it into a weighing scale.

- **Question:** You have seen the pull of 2 loads. How far down will 4 loads pull? (One load is 40 ml of water, about 40 g.)
- **One thing changes:** the number of loads in the pot.
- **Answer:** about twice as far below 0 as 2 loads, often a little more. Then a mystery thing goes in the empty, dry pot and the child reads its weight between the marks.
- **Honest wording:** rubber is only roughly even. In the model the steps grow a little (4 loads against 2: 2.2 to 2.5 times). So the card says "about twice, often a little more", never "exactly twice" and never "equal steps". That is also why every load gets its own mark. The scale feels weight; marked with water it can be read in grams (1 ml of water is about 1 g).

## 2. How it works, and the numbers
The **hanger** lies on a table under a heavy book, its ridge against the table edge. A folded paper strip hangs through its slot. A chain of 2 thin rubber bands hangs round its neck, 11 mm in front of the paper. The **pointer** hangs in the chain and the pot hangs in the pointer. Nothing slides in a guide, so nothing rubs. The child draws a mark at the pointer's tip.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**; the stiffness of household bands is the assumption of Core AC-2 (1.5 MPa, range 1 to 3).

| | middle band | simulated homes, after the grown-up's trial |
|---|---|---|
| one load moves the pointer | 13 mm | 6 to 16 mm |
| four loads | 69 mm | 28 to 87 mm |
| 4 loads ÷ 2 loads, from a child's marks | 2.4 | 2.0 to 2.6 |
| mystery thing of 40 to 150 g | | wrong by about 5 g in the middle home, under 13 g in 9 of 10 |

- **Any household band:** the card asks for thin bands (1 to 2 mm wide, 5 to 9 cm long laid flat). The grown-up's trial with 4 loads fits the chain to the bands: it must drop **at least 25 mm**, with the tips still **at least 2 cm above the paper's end**. Too little: add a third band. Too far: take one off. Neither works: other bands. A chain that works is found in 99 % of simulated homes (2 bands 67 %, 1 band 28 %, 3 bands 5 %).
- **Paper and pot:** with a 40 cm string the pot's rim hangs 100 mm below the pointer's lower hook in the CAD pose (about 145 mm if less string goes into the knots). With one band the empty pot's rim is then above the paper's end in most homes (CAD pose: by up to 63 mm), so the paper would hang in the pot. With 60 cm of string the rim clears the paper's end in every simulated home, and the pot's bottom stays at least 7 cm above the floor under a 70 cm table. The card says so in the grown-up's preparation.
- **Why 40 ml:** with 20 ml loads the same trial works in only about half of the homes, with 30 ml in about nine of ten. 50 ml is no better than 40 ml, and heavier.
- **Reading:** eyes level with the pointer. An eye 5 cm too high or low moves the reading about 1 mm.
- **Time to settle:** wait until the pot hangs still, then count slowly to 5.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | builds, marks 0 to 4, weighs mystery things in loads ("between 2 and 3") | the same, then measures each mark in mm, reads grams between the marks and checks on the kitchen scale |
| guess | points at one of three pictures, puts a cross on the strip | the same, with a reason |
| session | about 25 min | about 40 min |

## 4. Reuse of MS-1 parts: none
The card needs **no MS-1 part**. A family that has not done MS-1 prints the same two files as everybody else: `hanger` and `pointer`, about 16 g, about 0.7 h (slicer estimate). Checked against the real CAD, `experiments/MS-1/cad/ms_1.py`:
- **Pan with bail:** its floor has six 13 mm holes (line 60, `PAN_HOLES`, `PAN_HOLE_D`; cut in `pan()`, line 187), so it cannot hold water. Mystery things go in the pot that made the marks: no second zero is needed.
- **Snail blocks:** about 2 g each (`experiments/MS-1/cad/print_notes.md`, parts table). One block moves the pointer less than 1 mm: too little to see.
- From station 1 the card takes the idea only: count equal loads, start at zero.

## 5. Steps (pages 4 and 5; the same for both ages)
Before the session the grown-up has joined the bands, tied the string to the pot, folded the strip, done the trial and taken everything apart.
1. Hanger on the table, ridge down, pushed on until the ridge touches the table edge. The grown-up lays the heavy book on it, about 3 cm behind the table edge: the taped paper ends 19 mm behind it (CAD), so the tape has about 1 cm to spare.
2. Paper strip down through the slot; the top 3 cm folds over onto the hanger and is taped.
3. Top rubber band round the neck, behind the wide head. The bottom band goes into the pointer's upper hook.
4. Pot into the lower hook, over the bowl. Wait until it is still. The strip hangs free: the child holds its edge between finger and thumb and draws a short line at the pointer's tip, eyes level, without touching the pointer: 0.
5. One load in. Still? Count to 5. Mark 1. Another load: mark 2.
6. Guess: a cross on the strip where 4 will be.
7. Loads 3 and 4, each with its mark.
8. Pot off, emptied, dried, back on. Is it at 0? If not, the strip is moved. A mystery thing goes in: read between the marks.

**It comes apart again:** pot off, pointer off, band off the neck, tape off, strip up, book off, hanger away.
**Hands:** the grown-up holds the pot still by its rim while the child presses the syringe with both hands. Then all hands are off before a mark is read. The grown-up lifts the full pot off.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| pointer hardly moves | thick or short bands | add one more thin band to the chain, take a new strip |
| pointer goes past the end of the paper | soft or long bands | take the pot off, take one band off the chain, take a new strip, start again at 0 |
| paper swings when you draw | the strip hangs free | hold its edge between finger and thumb, let the pointer come to rest, then draw |
| tip rubs on the paper | strip or chain is twisted | turn the pointer flat to you; smooth the strip |
| empty pot stops a little below 0 | rubber does not spring back all the way | normal: untape the strip and move it down until 0 meets the tip, then tape it again |
| marks jump about | pot still swings, eyes too high or low | wait, count to 5, eyes level |
| mystery thing goes past 4 | probably heavier than 160 g | take it out; choose a lighter one |

## 7. Time
- **Printing:** 1 plate, about 0.7 h, about 16 g (slicer estimate: 15.6 g, 0.68 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 20 min. **Session:** 25 or 40 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| hanger ×1 | 66 × 131 × 10 | lies under the book, holds the strip and the band |
| pointer ×1 | 38 × 60 × 3.2 | two hooks and two tips |

**Needed, from home:** thin rubber bands, 1 to 2 mm wide and 5 to 9 cm long laid flat, ×5 (1 to 3 are used); a yoghurt pot of 250 to 500 ml; a needle-free 20 ml syringe (one load = 2 fulls; a 10 ml one: 4 fulls); 200 ml of water in a jug; 60 cm of string (40 cm is mostly enough); 1 sheet of A4 paper (Letter also fits); tape; a pencil; a ruler; a wooden skewer (grown-up only); a heavy book, 1 kg or more; a plastic washing-up bowl; a table at least 70 cm high; 2 or 3 mystery things.
**Nice to have:** a kitchen scale (9–12 needs it for the check); a towel.
**Mystery things:** at least 30 mm across, dry, unbreakable, not over 160 g, and they fit in the pot: a tennis ball, a lemon, a dry sponge, a metal spoon, a small toy. No coins, marbles, beads or beans.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
A hanging load of at most about 180 g (160 g and the pot), 1.8 N. The old limit of 60 g is gone, so the rules for the load are new. In full in `contract.json`, `required_lines`.
- **Designed out:** the load hangs from a plate under a book that lies flat and wholly on the table; with a 1 kg book it takes about 23 N, 13 times the load, to lift the plate (model estimate; it counts only half of the book at the plate's far end. With the book's front 3 cm behind the table edge, books 145 to 300 mm deep give 30 to 45 N, so the 3 cm take nothing from the 23 N). A wide head keeps the band on the neck; both hooks open away from the pull, with a lip of 7.5 mm. Bands are stretched only by the pot's weight, never by hand. The bowl stands under the pot, so no foot can.
- **Rubber band snaps:** the grown-up looks for cracks before every session and loads the chain first, alone. Faces stay an arm's length away and never above or below the chain.
- **Pot or book falls:** nobody sits or reaches under the table edge; feet out from under; nobody pulls on the pot.
- **Water:** at most 160 ml in the pot, over the bowl; spills wiped at once; pot, jug and bowl emptied afterwards. Nobody drinks it; the syringe never goes in a mouth.
- **Hanger at eye height for a small child:** it sticks out 31 mm from the table edge with a rounded head. It comes off the table when the session ends and is never left alone.
- **Skewer:** grown-up only, before the session.
- **Small parts:** both printed parts are over 30 mm. Rubber bands, string and broken bits stay out of reach of children under 3.
- No magnets, batteries, heat, pressure, glass or launched parts.

## 10. Science
- "Twice the weight, about twice the stretch" holds for small stretches. In the model the full pot stretches the chain to about 1.4 times its rest length, in most homes to less than 2.2.
- Rubber gives a little more per gram as it stretches (until it is very long), so the later steps are often a little longer. It also creeps and does not spring back all the way.
- NGSS: planning and carrying out investigations; analysing data; 3-PS2-2. Indicazioni Nazionali: simple measuring instruments; elasticity of materials.

## 11. Licence provenance
CAND-471: "Measuring Force: Build a Spring Scale", https://www.teachengineering.org/activities/cub_hangingaround, and "Rubber-band Newton scale", https://www.howtosmile.org/resource/rubber-band-newton-scale: read for understanding only. Redesign from concept: no geometry, text, picture or number copied. No outside source was used for the CAD. Licences: How to Smile page: Exploratorium 2009, all rights reserved (`research/candidates.jsonl`, CAND-471); TeachEngineering page: licence not stated in our record. Neither is an allowed inbound licence here, so both are cited only.

## 12. Needs a human
No part has been printed. The stretch of real bands, the feel of the hooks and the hanging strip are untested. The grown-up's trial on the day is the check in each home.

## 13. Changes from the prepared spec
- **The stretch was wrong.** The spec promised 6 to 12 mm for 10 ml. With Core's stiffness one 70 mm band gives about 1.7 mm. Now: a chain of bands and loads of 40 ml. The 60 g limit became 160 g, with new safety text.
- **The board could not hold it.** A 165 mm board has about 25 mm of travel left after band and carrier. The board, guide rails and carrier are gone; an A4 strip gives the length and nothing rubs.
- **Door handle dropped:** a door moves. Now a table edge under a book.
- **A clearer question.** "Are the steps equal?" has no clean answer with rubber. "How far with 4?" does: twice against "hardly further" or "four times".
- **Dropped:** MS-1 pan and blocks, the two-band test, readings going down, the graph, tray and plumb line, the story sections.
- **Print:** 39 g and 1.3 h planned, now 16 g and 0.7 h (slicer).
