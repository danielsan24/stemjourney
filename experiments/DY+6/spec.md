---
exp_id: DY+6
code: DY+6            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Card-Plate Glider"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.8
filament_grams: 45
source_candidates: [CAND-453]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+6 — The Card-Plate Glider

An activity card (`design/CARD_TEMPLATE.md`), 6 pages (`pages.json`), English only. The words to print are in `contract.json`.

## 1. Concept
A flat card glides only when it balances at the right place. A little weight on its nose moves the balance point: too far back and the nose tips up, too far forward and it dives.

- **Question:** Which clip makes the glider fly farthest: light, middle or heavy?
- **One thing changes:** the weight of the clip on the nose. The outside of the three clips is the same.
- **Answer:** the middle clip.

## 2. How it works, and the numbers
Air pushes up on a flat card. When the card flies almost level, the push acts about a fifth of the way back; the steeper the card meets the air, the further back it acts. If the card balances just behind that place, a nose that tips up is pushed down again: a steady glide, with a **flat** back edge.

`model.py` steps each flight through time; results in `expected.md`. All are **model estimates, not bench-tested**; the air's numbers are assumed, not measured. Every assumption (card, push, height, bend of the card, drag, stall, turning) is varied at once over 4000 simulated homes, three flights for each clip, the middle one counts.

| arrangement | middle clip flies farthest |
|---|---|
| **this card:** clips of 5, 10 and 20 g, flat back edge | 93.1 % of homes |
| the same, one flight for each clip | 88 % |
| the same, back edge bent up a little | 65.2 % |
| prepared spec: 16.5 cm card, clips of 1, 2 and 3 g, back edge bent up | 3.7 % |
| prepared spec with a blunt 5 g bumper round each clip, flat back edge | 27.8 % |

| clip | first touches the floor at (1 of 10 / middle home / 9 of 10) | how it comes down | balances behind the front edge |
|---|---|---|---|
| light | 1.6 / 2.0 / 2.5 m | nose up, slows, flutters | 6.8 cm |
| middle | 2.2 / 2.9 / 4.0 m | glides | 5.3 cm |
| heavy | 1.7 / 2.1 / 2.7 m | nose down, dives | 3.3 cm |

- The middle clip lands 0.94 m beyond the light one and 0.76 m beyond the heavy one in the middle home; it beats both by more than 20 cm in 85 % of homes. The card says "about 1 m".
- **Weak spots:** very gentle pushes (2 to 2.8 m/s) 80.5 %; thin card (0.22 to 0.28 kg/m²) 63 %; thick card (0.45 to 0.55) 73.9 %; card bent twice as much 87.3 %.
- **What the grown-up tries once, the day before:** the middle clip on the flat card, across the post, must balance 4 to 5.5 cm behind the front edge (model: 4.1 to 5.3 cm for card of 0.28 to 0.45 kg/m²). That rules out card that is too thin or too thick.
- **Clips not printed at 100 % infill** (model: 5.1, 6.7 and 8.0 g) turn the result round: the middle clip wins in only 14.8 % of homes, and the balance check does not always show it. So the grown-up weighs the clips first: about 5, 10 and 20 g. Without a scale: on a ruler across the post the heavy clip must outweigh the other two together (solid 20.5 against 15.1 g; stock infill 8.0 against 11.8 g).
- Longest flight: under 5.4 m in 99 of 100 homes; the lane is 6 m.
- **9–12:** with the back edge bent up a little, the heavy clip flies farther than before in 99 % of homes.

## 3. Ages
Both ages do the same steps. 6–8: a grown-up helps with the keel and may launch together with the child. 9–12: the back-edge test, and writing down the three balance points.

## 4. Reuse: none
No part of DY-1 or DY-5 is used, and no size from the week 1 coupon. From station 19 (DY-1) comes the way of working: gentle launch, "clear", three tries, the middle one counts. The blunt ball nose follows the idea of DY-5's cap (`experiments/DY-5/cad/dy_5.py`, `CAP_R` = 14 mm); here the radius is 17 mm and the clip holds card, not a skewer.

## 5. Steps
**The day before, grown-up:** print, clean and weigh the parts; cut the card (26 × 17 cm) and the strip (10 × 7 cm) from a cereal box; draw the lines; cut off the two front corners; round every corner; score the folds; press the card flat; one strip of tape round the front edge; test fit; balance check.

Page 4, build:
1. Fold both sides straight up along their lines. Leave the back edge flat.
2. Fold the strip along the middle, then both long edges out: a **keel** shaped like a T. Tape it under the glider on the centre line, 5 cm behind the front edge.
3. Push a clip on until the card stops, the centre line in the notch.
4. **Guess:** light, middle or heavy?

Page 5, fly:
5. Pinch the keel near its front end, at shoulder height, level. "Clear." Push gently and let go. A few practice flights with any clip.
6. Three flights with the first clip. After each, a paper slip where it first touched the floor. Leave the middle slip, with the clip's name on it.
7. The same with the other two clips. Which slip is farthest? How did each one come down?
8. Turn the glider upside down on the post. Slide it until it lies level; mark the spot. Do this for each clip.

Page 6: the answer, the three marks, help, 9–12.

**It comes apart again:** pull the clip off forwards. Keel and folds stay.
**Hands:** one hand launches; no step needs more than two. No spring, no stored force.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| clip slides off or sits loose | thin card, loose print | one more strip of tape round the front edge |
| always turns to one side | sides uneven, card bent, clip off centre | both sides straight up; press the card flat; centre line in the notch |
| flutters with every clip | push too weak or upwards; clip not fully on | push a little harder, level; clip on until the card stops |
| all three land at the same place | push too gentle or too low | a little harder, from shoulder height; look at how it comes down; three more flights each |
| light clip flies farthest | card too thin | check the balance again; thicker card |
| heavy clip flies farthest | back edge bent up, card too thick, or clips not printed at 100 % infill | flatten the back edge; thinner card; print the clips again at 100 % infill, before the next session |
| will not balance on the post | right way up, or a draught | upside down, sides hanging; hold your breath; slide a little at a time |
| card bent or soft | crashes | press flat, or cut a new one |

## 7. Time
- **Printing:** 1 plate, about 1.8 h, about 45 g (slicer estimate: 44.9 g, 1.79 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 25 min, and a night under books. **Session:** 40 min (6–8), 50 min (9–12). **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| light clip ×1 | 50 × 34 × 19 | big hole, 5.1 g |
| middle clip ×1 | 50 × 34 × 19 | small hole, 10.0 g |
| heavy clip ×1 | 50 × 34 × 19 | no hole, 20.5 g |
| post ×1 | 54 × 46 × 36 | the glider balances on its top edge, 46 mm up |

**Needed, from home:** a big cereal box with a flat front of at least 26 × 17 cm (card 0.35 to 0.6 mm); about 50 cm of tape; a 30 cm ruler; pencil; 9 paper slips as big as a hand; an empty ballpoint pen; scissors (grown-up only); 6 × 2 m of free floor without wind.
**Nice to have:** markers, heavy books.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Launched part:** 23 to 38 g, 0.48 J with the heavy clip at 5 m/s (model). Designed out: the nose is a ball of radius 17 mm (rule: at least 12 mm) on every flight, and every card corner is rounded. The glider never flies without a clip.
- **Lane:** 6 × 2 m, everyone behind the launcher, "clear" before every launch, nobody walks in until the glider lies still. Never towards a person, an animal or a face; never thrown hard. The rules stand on page 3, at the launch on page 5, and on page 6, which sends the family to launch again.
- **Scissors:** grown-up only, for both ages, the day before.
- **Small parts:** every printed part is at least 30 mm across in two directions. Clips, tape, scraps and broken bits stay out of reach of children under 3.
- **Slips:** paper on the floor is picked up before the family goes on.
- No water, magnets, batteries, heat, pressure or glass; no spring that stores force.

## 10. Science
- Balance point = centre of gravity. The place where the push acts moves back as the angle to the air grows (thin-plate theory; assumed values in `model.py`).
- The three effects are different: light, balance too far back; middle, just behind the push; heavy, in front of it.
- NGSS: 3-PS2-1, 3-5-ETS1-3; planning investigations. Indicazioni Nazionali: forces, balance, air; build and improve an object.

## 11. Licence provenance
CAND-453: https://www.exploring.org/activity/introductory-fpg-9-build-and-fly/ and https://www.amaflightschool.org/diy/quick-projects-fpg-9, all rights reserved; https://en.wikipedia.org/wiki/FPG-9, CC BY-SA. Read for understanding and cited only. Redesign from concept: no geometry, pattern, text, picture or number copied. No outside source was used for the CAD.

## 12. Needs a human
No part has been printed and nothing has flown. Open: whether real card, real pushes and real air behave as in the model; how straight it flies (turning is assumed, not simulated); whether the light clip survives crashes; the grip on real card, above all the fallback of two extra strips of tape on thin card. The test fit and the balance check are the checks in each home.

## 13. Changes from the prepared spec
- **Clips of 1, 2 and 3 g → 5, 10 and 20 g.** In the model the old set worked in 3.7 % of homes: all three were far too light for a card of this size.
- **Bent-up back edge dropped**, with its slits and slot gauge. It hides the effect; a flat card steadies itself. It is now the 9–12 extra.
- **Printed 165 mm template dropped** (triage): a ruler draws 26 × 17 cm.
- **Fin clip dropped** (triage): the two folded-up sides keep it straight. This also takes in the bent-up tips of DY+7.
- **Keel added**, from the same box: a flat card gives the hand nothing to hold, and it would bend when pushed from behind.
- **No flight without a clip:** a bare card edge is not a blunt nose. "0 g" is gone.
- **Cone-topped post → straight top edge, glider upside down.** On a cone the glider would have to stand on a point below its balance point and fall off.
- **Dropped:** loops, turning by bent flaps, story sections.
- **Print:** 30 g and 1.6 h planned, now 45 g and 1.8 h (slicer).
