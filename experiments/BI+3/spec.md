---
exp_id: BI+3
code: BI+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Damp or Dry? A Minibeast Choice"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 60}
print_hours: 1.55
filament_grams: 50.1
source_candidates: [CAND-289]
licence_provenance: redesign-from-concept
status: prepared
---

# BI+3: Damp or Dry? A Minibeast Choice (activity card)

## 1. What the card does
A small pod with two equal rooms. One has damp kitchen paper on the floor, the other dry. The child lets six woodlice in over the middle bar, closes the lid and counts three times how many are in each room. Then the woodlice go home.

- **Question:** Six woodlice, one damp room, one dry room. Where will most of them be?
- **Idea:** woodlice lose water easily. They walk more where it is dry and stop more where it is damp, so more of them end up in the damp room.
- **One thing to change:** the paper, damp or dry. Size, dark, air slots and paper are the same in both rooms.
- **9–12, go further:** let the six go, catch six others, take new paper, and put the damp square in room B. Add up both runs. Was it the room, or the damp?
- **Season:** mild and dry, about 10 to 25 °C, outdoors in the shade.

## 2. Steps (both ages)
1. Set the base on flat ground in the shade. Lay the dry square in room B.
2. Wet the other square, squeeze it until it stops dripping, lay it flat in room A.
3. Set the wall on: it holds every paper edge down. Keep the lid beside it.
4. Guess first: damp room, dry room, or three in each? (Before the first woodlouse is caught: the 20 minutes hold only catching 5, test 12, letting go 3.)
5. The grown-up lifts the flowerpot and looks first. The child guides six woodlice with the card into the yoghurt pot. The grown-up puts the flowerpot back.
6. Hold the pot low and tip the woodlice out over the middle bar. Lid on. Start the clock.
7. After 4, 8 and 12 minutes: lid straight up, count both rooms, write, lid back when no woodlouse sits on the top edge.
8. Let them go beside their flowerpot: lid off, wall straight up. They walk out over the open ends. Look under both papers.
9. Wash hands. Add up the three counts for each room, out of 18 with six woodlice (15 with five, 12 with four).

**Who holds what:** the grown-up alone lifts the flowerpot, stone or log, with two hands; the child stays clear. All else takes one or two hands of one person. The pod stays on the ground and is not carried with woodlice in it; to let them go it is slid, or carried level by both hand tabs with the lid on.

**The time limit:** at most 20 minutes from the first woodlouse caught until they are back: catching 5 (then stop looking; four or five will do), test 12, letting go 3.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
- At the last count 4, 5 or 6 of the six are in the damp room in **about 8 of 10 homes** (80 %); three and three in 12 %, fewer in 9 %.
- The three counts added up show more on the damp side in 87 % of homes; two runs added up in 93 %.
- After one minute only 46 % show it: that is why the card counts three times.
- A typical home: 3.4, then 4.4, 4.9 and 5.1 of six in the damp room after 1, 4, 8 and 12 minutes.

**6000 simulated homes for each arrangement** (walking speed, how long they walk and rest, pull of the damp, crowding, startle, humidity outdoors, where they land: all varied at once):

| arrangement | 4 or more of 6 at the last count | three counts added |
|---|---|---|
| **paper held down, air slots, lid on (this card)** | **80 %** | **87 %** |
| the same without air slots: the dry room's air gets damp too | 75 % | 81 % |
| no lid, both rooms bright | 59 % | 72 % |
| paper lying loose: the dry one is a hiding place | 30 % | 34 % |

So the paper must be held down all round. A result of three and three, or fewer, is a real result: the card says so, and offers the second run.

**How far to trust this:** the behaviour of the animals is assumed, not measured. The one published result found (read only: https://www.weirdscience.eu/The%20Common%20Rough%20Woodlouse%20in%20a%20Choice%20Chamber:%20Animal%20Experiments.html) gives about 93 % of the animals on the damp side, mean of 50 trials with 10 to 20 animals and 15 to 45 minutes. The model stays below that on purpose. A bench run decides.

**Paper:** four squares of 6.5 cm, up to 2 mm smaller (two for the test, two spares); six for 9–12 with the second run. All go outdoors. Out of three sheets, with one sheet left to wipe the base.

**No garden, or no way to be outdoors:** a park, a schoolyard or a neighbour's garden, where looking is allowed. The woodlice are never taken home, because they must be back within 20 minutes: the pod and the guess can be done indoors, the test waits for a day outdoors.

**The day before, the grown-up tries once:** the pod with both paper squares (does the wall hold every edge?), and whether there are woodlice.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): they do not move; three and three or more in the dry room; one under the paper; water in the dry room; one on the wall or lid; fewer than six; a part does not sit flat.

## 5. Time
Print 1.55 h (slicer estimate). Grown-up: 10 minutes the day before (test fit, paper, look for woodlice). Session 35 min: build 5, guess and get set 3, catch 5, counts 12, let go 3, wash and add up 7. The second run (9–12) adds 25 min and can wait for another day: paper 3, catch 5, counts 12, let go 3, add up 2. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from station BI-1.

## 7. Printing
One plate (220 mm bed), two plates (180 mm bed). OrcaSlicer, Bambu Lab A1, stock profile: **50.1 g, 1.55 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| base | 1 | 167.2 × 69.2 × 5.2 | floor, rib between the papers, hand tabs A and B, open ends as the way out |
| wall | 1 | 131 × 63 × 18 | walls, middle bar, 19 air slots for each room; holds the paper down |
| lid | 1 | 134.4 × 66.4 × 5.2 | keeps both rooms equally dark |

**Needed:** three sheets of white kitchen paper; a bowl with a little tap water; a clean, empty yoghurt pot, at least 6 cm wide; stiff card, about 10 × 8 cm; a clock or timer; pencil and paper; scissors (grown-up only); a shady place where woodlice live. **Nice to have:** a phone with a camera (count from a photo); gloves. **Top-up:** none. The animals are borrowed, never bought.

## 9. Safety
| hazard | rule |
|---|---|
| lifting a flowerpot, stone or log | only the grown-up; the child's hands and feet stay clear |
| animals that sting or bite, dirt, broken glass | the grown-up looks first; only woodlice go in; where scorpions, venomous snakes or dangerous spiders live, the card is not done |
| dirt and germs | card instead of fingers; hands away from mouth and eyes, no eating; soap at the end; paper in the bin the same day, so nothing grows |
| allergy (shellfish, insects, mould), cuts | that child only looks; cover cuts or wear gloves |
| water | a little in a bowl; wipe spills at once; empty the bowl straight after wetting the paper |
| place | shade, flat ground, away from roads, ponds and wasps; never in hot sun |
| small things | nothing a child handles is under 30 mm; no small stones, seeds or beads in the pod |
| scissors | grown-up only, the day before |
| broken bits | check before every session, bin them; stop if the base, the wall or the lid cracks |
| under 3 | woodlice, pot, bowl, parts and broken bits out of reach |
| **the woodlice** | at most six, at most 20 minutes, in the shade; no squeezing; the flowerpot goes back before the test, so nothing is set down on them later; they walk out by themselves where they were found |

No magnets, heat, pressure, light, noise, launched or turning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-289: Earth Rangers "Bug observation pod" (https://earthrangers.com/EN/CA/creative-corner/bug-observation-pod, https://earthrangers.com/EN/US/?p=599109) and Teach Beside Me (https://teachbesideme.com/?p=20915). Licence not stated: treated as not allowed, cited by URL only. **Redesign from concept: no geometry, text or images copied.** Giving woodlice a damp and a dry side is a long-standing classroom investigation.

## 11. Not yet known
Nobody has made this pod or run it with woodlice. A bench run must confirm the counts, that no woodlouse gets under the paper, and that they leave by themselves (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **The wall is a part of its own and stands on the paper.** In the plan the paper lay loose in a tray. A dry sheet lifts at the edges, woodlice hide under it, and in the model only 30 % of homes then see the damp side win.
- **No door.** Without the wall, the base is open at both ends and the woodlice walk out. They are let in over the middle bar.
- **A printed lid instead of a frame with cling film, tape and two card shades.** Fewer things to make; both rooms are equally dark; nothing blows away.
- **Air slots in both rooms** instead of two grille bars: they keep the dry room's air drier.
- **A rib between the papers**, so the damp cannot creep across.
- **Squeezed paper instead of 5 ml from a syringe:** no syringe, no puddle.
- **One test for both ages**, with three counts instead of ten. Dark against light is out: it was a second thing to change. The second run swaps the ends with six other woodlice, because the first six have had their 20 minutes.
- **A yoghurt pot and a piece of card** instead of a folded scoop.
- **Stronger rules:** the grown-up looks first, regions with dangerous animals, allergies, hands and mouth, the 20 minutes counted from the first catch.
- **Out:** story sections. Grams and hours are now the slicer's: 35 g, 1.2 h → 50.1 g, 1.55 h.
