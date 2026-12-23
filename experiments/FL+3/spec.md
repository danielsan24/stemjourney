---
exp_id: FL+3
code: FL+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Beetle Boats"
tier: optional
week: null
arc: 2
branches_from: FL-1
row: R02
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 20, 9-12: 30}
print_hours: 1.94
filament_grams: 63.4
source_candidates: [CAND-196]
licence_provenance: redesign-from-concept
status: prepared
---

# FL+3: Beetle Boats (activity card)

## 1. What the card does
Two printed boats have the same height, the same length of wall and about the same plastic. One is round, one is pointed. The child lays flat printed beetles in each boat, one at a time, until water comes over the rim, and counts.

- **Question:** Two boats, about the same amount of plastic. Which one carries more beetles?
- **Idea:** a boat floats while the water it pushes aside weighs as much as the boat and its load. The round boat has more room, so it can push aside more water before its rim goes under.
- **One thing to change:** the shape of the boat.
- **The surprise:** many children pick the pointed boat, because real boats are pointed. A pointed shape helps a boat slip through water; it does not help it carry.
- **9–12, go further:** put a boat on a kitchen scale, press zero and fill it to the rim with a small spoon. Then dry it and pile up beetles on the scale until they weigh the same as that water. That number predicts what the boat carries.

## 2. Steps (page 3)
1. The grown-up puts the bowl on a towel and pours in tap water, about 5 cm deep.
2. Float both empty boats. What do you see at the rims?
3. Guess first: pointed, round or the same?
4. Pointed boat: lay one beetle left, one right. Let go. Wait until the water is still. Tricky? The child points to the place and a grown-up lays the beetle there.
5. Add beetles one by one, the next layer on top, always where the boat stays level. Watch the rim.
6. Water comes over the rim and the boat sinks. Write how many it carried. The beetle that sinks the boat does not count.
7. Lift the boat out, tip the water back into the bowl. On a towel, dry the boat and the beetles.
8. Round boat: the same again, three beetles side by side in each layer, layers added as in step 4. Write the number.

Then the grown-up empties the bowl into the sink and wipes up. Time to repeat? Do both boats once more.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | pointed boat | round boat |
|---|---|---|
| beetles carried, middle estimate | 6 | 9 |
| range over all assumptions | 4 to 8 | 7 to 12 |
| boat | 9.4 g | 9.7 g |
| water pushed aside when level with the rim | about 33 g | about 50 g |
| sinks deeper with each beetle | 1.4 mm | 0.9 mm |
| water it holds inside | about 25 g, as heavy as 6 or 7 beetles | about 42 g, as heavy as 11 beetles |

One beetle weighs 3.8 g, all twelve 45 g. **In every corner of the assumed ranges the round boat wins by 3 beetles or more**; a child's counting error is about 1 beetle, so the effect is "clear" (ratio 3.0, just at the limit of that rating). The assumptions are the density of the print, how far water bulges above the rim before it runs in (0 to 2.7 mm), and how far the load lies off the middle. A load off the middle also tilts the narrow pointed boat sideways: about 1 mm at the rim in the middle estimate, up to about 4 mm at the worst; the model takes the side that dips more, and the ranges stay the same. The card tells adults "usually about 3 more": the model gives 3 to 5 at the ends of the ranges. An uneven top layer tilts the boat about 2 mm at the rim, so boats often sink on an odd beetle. The bowl does not change the result: any bowl at least 25 cm across with 5 cm of water lets both boats float free (longest boat 103 mm; a loaded boat floats at most about 15 mm deep).

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): sinks with 1 to 3 beetles, a little water inside, tips, count changes, all 12 aboard, wet inside when empty.

## 5. Time
Print 1.94 h (slicer estimate). Grown-up right after printing: 10 minutes for the test fit and float check. Session: 20 min (6–8), 30 min (9–12), with 5 minutes of set-up and 5 of clean-up in it.

## 6. Reuse
No Core part is reused. The card needs nothing from station FL-1.

## 7. Printing
One plate (220 mm bed), two plates (180 mm bed). OrcaSlicer, Bambu Lab A1 profile with this card's settings: **63.4 g, 1.94 h**; all plates load and slice cleanly for the A1, P2S and A1 mini profiles. A1 mini: native fit. Ordinary PLA, 0.20 mm layers. Settings: wall loops 3, infill 100 %, top and bottom shell layers 10, seam at the back, no supports, no brim (`print/settings.yaml`).

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| round boat | 1 | Ø 72.6 × 12 | carries beetles |
| pointed boat | 1 | 103 × 37 × 12 | carries beetles |
| beetle | 12 | Ø 32 × 4, solid | the cargo |

**Needed:** tap water, about 5 cm deep (about 3 litres); a washing-up bowl or wide pot, at least 25 cm across inside; two towels; a pencil. **Nice to have:** a kitchen scale and a small spoon (9–12). **Top-up:** none.

## 9. Safety
| hazard | rule |
|---|---|
| water | about 5 cm deep, on a steady table; the grown-up stays within arm's reach, never leaves a child alone with it, and empties the bowl into the sink straight after the session, and after the 5-minute float check |
| kitchen scale (9–12) | on a dry towel, away from the bowl; its battery door stays shut |
| spills | bowl on a towel; wipe at once, a wet floor is slippery |
| small parts | every printed part is 32 mm or more; nothing is hollow or sealed in; no coins, beads, beans or marbles as cargo |
| broken bits | check before every session, bin them straight away; stop if a part cracks or the bowl leaks |
| under 3 | bowl, beetles, boats and broken bits out of reach during and after the session |
| edges | rims and beetle edges are chamfered, boat tips rounded; the grown-up clears strings and first-layer lips and bins them straight away |

No magnets, batteries, heat, pressure, chemicals or sharp tools. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-196: "Boat and the Beetle", https://tryengineering.org/teacher/boat-and-beetle, and "Clay Boats", https://www.teachengineering.org/activities/cub_clayboats. Not an allowed licence: read for understanding and cited by URL only. **Redesign from concept: no geometry, text or images copied.**

## 11. Not yet known
Nothing has been printed. A bench run must confirm the counts, that the boats stay dry inside for 5 minutes, and how far water bulges above the rim (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **Printed boats instead of foil on moulds.** Thin foil walls can fold in under load, folds can leak and cut foil is sharp. A V hull of the planned size also needs more than a 100 mm square. Printed boats give every family the same boat.
- **Two boats, not three.** Same height, wall length and plastic, so only the shape differs.
- **Solid beetles, not pods with coins and salt.** No print pause, no small parts inside, nothing to leak. Loose salt by the small spoon was weighed up: it is hard to count evenly, is lost at each sinking, makes a mess and is not safe for a toddler to eat.
- **The foil ball is gone.** Loosely scrunched foil holds air and often floats.
- **Water 5 cm deep, not 8 cm.** Less water to spill and to watch.
- **Out:** story sections, adult foil cutting, cornstarch, the free-design fourth hull. Session 40 to 45 min → 20 to 30 min.
