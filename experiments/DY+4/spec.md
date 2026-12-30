---
exp_id: DY+4
code: DY+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Windmill Lifter"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.87
filament_grams: 33.7
source_candidates: [CAND-044]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+4: The Windmill Lifter (activity card)

An activity card (`design/CARD_TEMPLATE.md`), 6 pages (`pages.json`), English only. The words to print are in `contract.json`.

## 1. What the card does
A windmill stands at the edge of a table. Four card blades sit in its wheel. The child fans it with a big card. If the wheel turns, it winds up a string and lifts a card passenger. The wheel has three kinds of slots: flat to the wind, slanted, edge-on. The child tries all three.

- **Question:** Which way must the blades sit to lift the passenger: flat, slanted or edge-on?
- **Idea:** wind pushes a slanted blade sideways, so a wheel of slanted blades turns and can lift a load.
- **One thing changes:** the slots the blades sit in. Same blades, same wheel, same child, same fan, same line, count to 30.
- **Answer:** slanted. Flat blades are pushed hard, but straight back; edge-on blades are hardly pushed.
- **The surprise:** many children say flat, because it catches the most wind.

## 2. Steps (pages 4 and 5)
The day before, grown-up: print, clean, cut the skewer and the card, test fits, one trial with each kind of slot. On the day: clear the table edge, tape the fan line.
1. Grown-up: stand on the table, its front edge on the table edge, fork towards the room. One strip of tape across the back of its foot.
2. Child: draw the passenger. Tape one end of the string to the drum, between the two rings. Fold 8 cm of tape round the string as a flag, 40 cm from the drum. Tape the passenger on 60 cm from the drum.
3. Slide the wheel onto the skewer, up to its closed end.
4. Grown-up: hold the wheel up a little, push the skewer's tail into the pocket, lower the wheel's neck into the fork. Second strip of tape over the skewer, across the stand. Tap the wheel: it turns.
5. Guess. Push four blades into the flat slots.
6. Stand behind the fan line, 50 cm away. Fan while you count to 30. Does the passenger rise?
7. Stop if the flag reaches the drum; hands off until the wheel stands still. Passenger still up? Turn the wheel back by hand until the passenger hangs low again. Then blades into the slanted slots. Fan again.
8. The same again: wheel still, passenger down, blades into the edge slots. Fan again.

How the slots look: the flat ones lie along the wheel's closed front; the slanted ones stand just behind them, at the same places; the edge ones stand between them.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`)
All are **model estimates, not bench-tested**; the wind of a hand-held card is assumed.

- Slanted blades: the flag reaches the drum in about 6 to 17 s (1 of 10 homes below / above; middle home 9 s). Flat and edge-on: the passenger stays where it is, or nearly.
- The wheel is 27.6 cm across. The string winds 2.8 cm per turn: 14.5 turns to the flag.
- 9–12: four blades lift more extra cards than two in 83.2 % of homes, the same number in 15.6 %. So the card says "usually". Middle home: 3 against 1.

**Proof over 4000 simulated homes.** Wind (0.8 to 1.8 m/s), how much of it reaches the blades, card, friction, passenger, string, crooked blades and uneven fanning are all drawn at once.

| arrangement | only the slanted blades reach the flag | slanted, within a count of 30 |
|---|---|---|
| **this card:** wheel 276 mm across, 8 mm drum, one card passenger | 94 % | 92.9 % |
| blades 80 mm long instead of 110 | 79.1 % | 78.8 % |
| a 20 mm drum | 85.7 % | 85.8 % |
| the prepared spec: 150 mm rotor, 20 mm drum, bucket and one ring | 0 % | 0 % |
| this card, weak fanning (0.6 to 1.0 m/s) | 53.3 % | 46.1 % |
| this card, strong fanning (1.8 to 2.5 m/s) | 94.5 % | 100 % |

- **Weakest point:** the wind. Weak fanning lifts in only about half of the homes. **What the grown-up tries, the day before:** all three kinds of slot; with one kind the flag must reach the drum. If not: bigger strokes, or a second person fanning beside the child.

## 4. If it doesn't work
Rows in `contract.json` (`failure_rows`): on page 4 the wheel will not turn, the stand tips or slides; on page 5 nothing lifts, more than one kind of slot lifts, the passenger stays up, a blade slides out, the string does not wind.

## 5. Time
Print 1.87 h (slicer estimate), one plate. The day before: skewer and test fits 5 min, card 10 min, trial 10 min. Set-up 5 min, session 35 min (6–8) or 45 min (9–12), clean-up 5 min.

## 6. Reuse, checked against the CAD
No part of another episode is reused. The skewer range, 3 to 4 mm, is the one of `experiments/AC-3/cad/ac_3.py:56` (`SKEWER_D`). `cad/dy_plus_4.py` compares its sizes with `model.py` at every export.

## 7. Printing
One plate on both bed sizes. OrcaSlicer, Bambu Lab A1 profile, stock settings: **33.7 g, 1.87 h**; the plates slice without a warning for the A1, P2S and A1 mini profiles. A1 mini: native fit. PLA, 0.20 mm layers, no supports, no brim.

## 8. What you need
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| wheel | 1 | Ø 56, 78.7 long | 12 slots for four card blades; an 8 mm drum winds the string; turns on the skewer |
| stand | 1 | 80 × 60 × 24.5 | holds the skewer still at the table edge; its fork keeps the wheel on |

**Needed, from home:** card: one large cereal box, or thin flat card of 0.25 to 0.6 mm, not wavy cardboard (4 blades of 56 × 122 mm with a tongue of 14 × 12 mm, 1 passenger of 60 × 80 mm, 1 fan about A4; 9–12 also 4 pieces of 80 × 120 mm, for which a second box may help); 1 wooden skewer, 3 to 4 mm thick, cut to 12 cm; thin, soft string or sewing thread, 80 cm; about 2 m of tape, 12 to 25 mm wide; kitchen scissors (grown-up only), ruler, pencil; a table at least 70 cm high with a free edge. **Nice to have:** coloured pencils. **Top-up:** none.

## 9. Safety
In full in `contract.json`, `required_lines`.

| hazard | rule |
|---|---|
| spinning wheel | blades of card only, blade tips at most 3.2 m/s (model, no load); round closed front; the fan line keeps the child 50 cm away; faces, fingers and hair away; touch it only when it stands still |
| skewer | the grown-up cuts it, both ends blunt, point in the bin; its front end sits inside the closed wheel, its tail inside the pocket, so no end sticks out |
| wheel or stand coming off | end ring behind the fork, tape over the skewer, tape across the foot; nobody pulls or leans |
| wind source | by hand only; never an electric fan or a hair-dryer; indoors only |
| string | 80 cm; for the wheel only, never round a neck, a finger or a wrist; put away after the session |
| height | feet stay on the floor |
| scissors | grown-up only |
| small parts, broken bits | wheel 78.7 mm, stand 80.2 mm, passenger 60 × 80 mm, flag 4 cm; no coins or beads as a load; under 3: everything out of reach |

No band, spring, water, magnet, battery, heat, pressure or anything in the mouth.

## 10. Science and curriculum
Sentences and truth table: `contract.json`, `science_statements`. The card does not say that 45 degrees is best: only three ways are tried. NGSS: 4-PS3-4, 3-5-ETS1-3. Indicazioni Nazionali: energy and its transformations, air in motion, simple machines.

## 11. Licence provenance
CAND-044: "Wind Generator" kit (`research/seeds.jsonl`, SEED-044; title only, no URL). Commercial kit, not an allowed licence; nothing was read beyond the title. **Redesign from concept: no geometry, text or images copied.** The parts are original designs.

## 12. Needs a human
Nobody has built this. Open: how much wind a child's fanning makes; how well thin and thick card hold in the slots; friction of the skewer (`cad/print_notes.md`).

## 13. Changes from the prepared spec
- **Bucket, six rings and ratchet are gone** (triage). The load is one card passenger. There is no ratchet, but in the model the wheel's rubbing holds the passenger up when the fanning stops in 99.9 % of homes (`model.py`, `down()`). So the card says that it may come down or stay up, and the wheel is turned back by hand, once it stands still, before every new try.
- **A card passenger, not a paper cup:** a paper cup is not in the kit list.
- **40 cm up, not 50:** the passenger then hangs clear of the floor under a 70 cm table and stays below the blades.
- **The rotor grew from 150 to 276 mm and the drum shrank from 20 to 8 mm:** in the model the prepared rotor lifts its load in no home.
- **No bottle tower.** Bottle caps differ too much, and a big wheel needs height. The stand sits at the table edge and the blades turn in front of it.
- **The skewer stands still and the wheel turns on it:** half the rubbing, and no turning point near a face.
- **Fixed slots, not clips with seven angles:** a blade cannot be set wrong, and nothing small can come off. Three kinds of slot for both ages.
- **Yes or no, not a table of loads and times.** 9–12 add load cards and compare four blades with two.
- **Story sections out.** Print: 59 g and 1.8 h planned, now 33.7 g and 1.87 h (slicer).
