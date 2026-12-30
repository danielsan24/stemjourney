---
exp_id: MS+2
code: MS+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Overflow Can Detective"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 45}
print_hours: 2.7
filament_grams: 67
source_candidates: [CAND-201]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+2 — The Overflow Can Detective

An activity card (`design/CARD_TEMPLATE.md`), 6 pages, English only. The words to print are in `contract.json`.

## 1. Concept
A thing under water pushes out exactly as much water as the room it takes. Weigh the thing, weigh that water, divide: now you know how heavy it is for its size.

- **Question:** Which is heavier for its size: the stone or the steel spoons?
- **One thing changes:** what goes into the can.
- **Answer:** the spoons, about 6 to 10 times as heavy as their water. The stone is only about 2 to 3 times as heavy as its water, although it weighs more.
- **Only a scale:** the water is weighed, not read in a syringe. 1 ml of water weighs 1 g, so the two weights compare the same room filled with stone and with water.

## 2. How it works, and the numbers
All water above the notch runs down the spout and drips from its nose into a pot. The can is slim: half a millimetre of water is 0.9 ml here, 2.5 ml in a can 80 mm wide. It is tall, so that small spoons go right under.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**; every assumption is varied at once over 5000 simulated homes.

| arrangement | spoons' number at least 1.5 times the stone's | spoons 6 to 10 |
|---|---|---|
| **this card:** slim can, three spoons, wait for the last drop | 100.0 % | 92.8 % |
| one spoon instead of three | 93.8 % | 51.0 % |
| a can 80 mm wide | 99.0 % | 68.4 % |
| the prepared can (52.8 mm), one spoon | 92.0 % | 47.9 % |
| no waiting for the last drop | 90.6 % | 50.1 % |
| filled by eye up to the notch | 99.6 % | 48.3 % |

| 5 % / middle / 95 % of homes | weight | its water | number |
|---|---|---|---|
| stone | 79 / 135 / 196 g | 29 / 51 / 72 g | 2.3 / 2.7 / 3.0 |
| three spoons | 48 / 69 / 93 g | 6 / 9 / 13 g | 6.0 / 7.3 / 9.4 |

- **True values:** stainless steel 7.7 to 8.0, hard stones about 2.3 to 3.0 (assumed range). The middle home reads a little low for the spoons: the string, the band and a bubble push out water too.
- **Lowering:** the water climbs about 9 mm above the notch; the rim is 13.7 mm above it. Lowered in 2.5 to 9 seconds it stays inside in 98.8 % of homes, dropped in within one second in only 11.3 %. So the child counts to five.
- **What the grown-up tries the day before:** the spout test, with the can taped in the tray. Full can, 20 g of water in, 18 to 22 g out: 94.5 % of homes. Both water tests end with the can (and the pots) emptied into the sink straight away and dried.
- **9–12, go further:** a second stone of the same kind, another size. The numbers differ by 0.08 in the middle home and by less than 0.25 in 95 of 100.

## 3. Ages
9–12 only: two divisions and exact waiting. A younger brother or sister can watch for the last drop; the hazards and rules are the same.

## 4. Reuse of MS-1 parts: none
The prepared spec used four MS-1 snail blocks and said they float (0.7 to 0.8 g/ml). The CAD says otherwise: one block is 1.77 cm³ and about 2.0 g (`experiments/MS-1/cad/check_mesh.json`, `block.stl`), so about 1.1 g/ml: it sinks. The blocks are gone. From station 1 the card takes the idea only: bigger is not always heavier.

## 5. Steps (pages 4 and 5)
Before the session the grown-up has tied the string to the stone and to the bundle of spoons, tried both in the dry can, tested the spout, and taped the can's foot to the tray.

Page 4:
1. Weigh the stone and the spoons, dry, with their strings. Write both down.
2. Weigh one empty, dry pot. Write its weight on it. The other pot goes under the nose.
3. Pour until water runs out of the spout. Stop. Wait until no drop has fallen for 10 seconds.
4. **Guess:** which is heavier for its size?

Page 5:
5. Swap the pots: the weighed, dry pot goes under the nose.
6. Lower the stone by its string, slowly, counting to five, until it stands on the bottom. Hold the string. Wait until no drop has fallen for 10 seconds.
7. Weigh the pot. Take away the weight of the empty pot: that is the water.
8. Stone out, pot emptied and dried, the other pot under the nose, can filled again to the last drop. Then the same with the spoons, handles down.
9. Divide: weight ÷ weight of its water. (Example on the card: 60 ÷ 15 = 4.)

**It comes apart again:** stone and spoons come out by the string; the grown-up peels off the tape and empties the can.
**Hands:** the child pours with both hands; the grown-up steadies the jug if asked. The taped can needs no hand. While the stone goes in, one hand of the child holds the string.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| water runs down the outside of the can | strings in the spout; dropped in too fast | clear the spout; count to five |
| drops never stop | table nudged; a leak | wait longer; else stop, and a new can before the next session |
| water hangs at the nose | the water's skin | touch the drop with the rim of the pot, the same way every time |
| spoons' number under 5 or over 11 | wet pot; can not full to the last drop | do the spoons again |
| one thing, done twice: its water differs by 4 g or more | greasy or dusty plastic | one small drop of dish soap, by the grown-up |
| scale shows 0 for the pot | pot too light for the scale | weigh it with one dry spoon, both times |
| spoons stick out | too long or crooked | lift and lower again; shorter spoons |
| stone's number under 2 | holes with air in it | a real result; also try a smooth, hard stone |
| stone or spoons slip off | band too loose | the grown-up empties the can and winds the band tighter |

## 7. Time
- **Printing:** 1 plate, about 2.7 h, about 67 g (slicer estimate: 67.1 g, 2.71 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 20 min, and one hour of leak test. **Session:** about 45 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| can ×1 | 110 × 90 × 169, 48 inside | holds 244 ml up to the notch; spout and nose drip into a pot |

**Needed, from home:** a smooth, hard stone, 3 to 4 cm wide and at most 8 cm long, heavier than the spoons and 60 g or more; 3 small spoons all of steel, at most 14 cm long; 2 or 3 rubber bands; 2 pieces of string of 40 cm; a kitchen scale that shows single grams; 2 light plastic pots (yoghurt pots), 6 to 10 cm across, at most 12 cm tall; a plastic measuring jug; about 500 ml of tap water; a tray with a rim or a washing-up bowl with a flat bottom, at least 25 cm long; tape, 2 short strips; a dry cloth; a marker; a pencil and paper; scissors (grown-up only, for the two strings).
**Nice to have:** a calculator, such as the one on a phone; a second stone of another size.
**For the grown-up's tests, only if asked for:** kitchen paper, one drop of dish soap.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** coins, washers, marbles and the cork (a wine cork is about 24 mm across) are gone; no bottle is cut; no syringe. The can is taped to a tray that holds all its water.
- **Water:** about 500 ml, over the tray, a grown-up stays while the can stands full; spills are wiped at once; everything is emptied straight away.
- **Tipping:** untaped, about 0.8 N at the rim tips the full can (model estimate). Hence tape and tray.
- **Stone:** up to about 200 g, on a string, only over the tray, never swung or thrown. At least 3 cm wide.
- **Rubber bands and strings:** the grown-up puts them on; out of reach of children under 3.
- **Scale:** beside the tray, dry hands. **Mouth:** nobody drinks from the can or the pots.
- **Small parts:** the can is 169 mm tall; no small printed part.
- **Scissors:** only the grown-up cuts the two strings, the day before, and puts the scissors away before the child comes.
- No heat, chemicals, magnets, pressure or launched parts.

## 10. Science
- A sunken thing that soaks up no water pushes out its own volume. Weight ÷ weight of its water is its density compared with water.
- "Heavy" and "heavy for its size" are kept apart: the stone weighs more, the steel is denser.
- A thing that is lighter than its own size in water floats. The can does not measure it: part of it stays above the water, and it pushes out only its own weight of water (number about 1).
- NGSS 5-PS1-3 (identify materials by their properties); using mathematics. Indicazioni Nazionali: properties of materials, density, measuring instruments, division.

## 11. Licence provenance
CAND-201: https://www.homesciencetools.com/product/density-measurement-kit/ is a commercial page: read for understanding only. The overflow can is a classical public method. Redesign from concept: no geometry, text, picture or number copied. No outside source was used for the CAD.

## 12. Needs a human
No part has been printed. Not tried by anyone: whether the can holds water, how evenly the dripping stops, whether the drops fall from the nose, whether the bands hold. The leak test, the dry fit and the spout test are the check in each home.

## 13. Changes from the prepared spec
- **Samples:** ten washers, ten coins, five marbles, four blocks → one stone and three small steel spoons. The triage's big spoon does not fit a can that prints in one piece, and one small spoon gives a number between 6 and 10 in only half of the homes; three do in 93 %.
- **Cork dropped** (triage: keep): too thin to be safe near small children, and it needs a second way of working, held under with a pencil. "What floats?" stays as one sentence of science.
- **Basket and lid dropped:** a string and a rubber band do the job.
- **Syringe and cut bottle dropped:** the water is caught in a pot and weighed.
- **Can:** 56 × 62 mm → 48 mm inside and 169 mm tall. The old spout, sloping down from an upright can, could not be printed without supports; this can prints upside down. A V-shaped notch and a drip nose make the dripping stop at one level.
- **Print:** 36 g and 1.2 h planned, now 67 g and 2.7 h (slicer).
- **Dropped:** the one-washer failure, story sections, stamps, the row for ages 6–8.
