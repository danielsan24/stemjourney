---
exp_id: MA+4
code: MA+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Bridge That Holds Itself Up"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 1.7
filament_grams: 49
source_candidates: [CAND-119]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+4: The Bridge That Holds Itself Up (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
Nine sticks, woven over and under each other, make a bridge with no glue and no string. It carries a pot with 200 ml of water. Then the pot comes off, the middle cross stick slides out, and the child sees what the other eight sticks do.

- **Question:** The bridge carries a pot of water. What if the middle cross stick goes?
- **One thing changes:** the middle cross stick, in or out.
- **Answer:** the whole bridge comes down. The other eight sticks drop into a flat pile, about 2 cm high instead of 8.
- **Idea:** each long stick is held up by cross sticks and pressed down by another, all the way round. Take one out of the circle and the others lose their hold.
- **Honest wording:** it is not magic. The weave and the notches work together: the notches stop the cross sticks from rolling and sliding. Weight on top presses the sticks harder into their notches; it does not push them apart.

## 2. How it works, and the numbers
From the side: the **level pair** lies over the left and the right cross stick and under the middle one. The **left pair** stands on the table, goes under the left cross stick and over the middle one. The **right pair** is its mirror image. Every contact only has to push.

Model: `model.py` (rigid sticks, contacts that push and rub), results `expected.md`. All are **model estimates, not bench-tested**.

| | model | read by a child, 9 of 10 homes |
|---|---|---|
| whole bridge, highest point | 77 mm | 73 to 81 mm |
| without the middle cross stick: flat pile | 20 mm | 17 to 23 mm |
| 9–12, without the left cross stick: smaller bridge | 44 mm | 40 to 47 mm |
| foot to foot | 219 mm | |

**2000 simulated homes** (print size, rubbing of sticks and table, table out of level, water, pot, where the pot stands and a sideways touch, all varied at once):

| arrangement | stands in |
|---|---|
| **chosen: notched sticks, with the full pot** | 99 % |
| the same, with no friction anywhere | 100 % |
| smooth round cross sticks, long sticks without notches | 0 % (they roll) |
| the same without notches, feet held by stops | 0 % |
| chosen sticks, middle cross stick out | 0 % |
| chosen sticks, left cross stick out: the smaller bridge | 100 % |

The last 1 % is a very slippery table and a firm sideways touch together: the feet slide. Building it on a flat towel helps. The model does not know a child's hands: the build itself is the least certain part, so the grown-up builds it once the day before.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | pushes the sticks in, presses, measures the height, guesses, pulls out the cross stick | the same, then the "go further" |
| guess | points at one of three pictures | the same, with a reason: "What was that stick holding up?" |
| go further | | Build it again. Which sticks still hold if the **left** cross stick goes? The grown-up lifts the left ends of the level pair a little, the child slides the left cross stick out, the grown-up lowers them. A smaller bridge, about 4 cm high, still stands |
| session | about 30 min | about 40 min |

## 4. Reuse of other parts: none
The card needs no part of another station. The prepared spec asked for ten MS-1 blocks as loads. Checked against `experiments/MS-1/cad/ms_1.py`, lines 87 and 88: there are 8, about 2 g each, about 16 g in all. That is too little to load a bridge. A pot with 200 ml of water weighs about 210 g.

## 5. Steps (pages 4-5; the same for both ages)
1. **Level pair:** two cross sticks on the table. Two long sticks across them, single middle notch up, just outside the ring marks. The third cross stick in the two middle notches, on top.
2. **Left pair:** the grown-up lifts the left cross stick by both ends, about 5 cm. The child, middle notch up, pushes a long stick under it and over the middle cross stick, just outside the level stick, until its middle notch is under the left cross stick and its end notch is on the middle one; then one on the other side. The grown-up lowers it. This half stands by itself.
3. **Right pair:** the same with the right cross stick, about 6 cm up, outermost.
4. **Let go.** Press straight down with two fingers. Measure the height.
5. **Deck** on, lip down over the four top ends, rings up: the child, or the grown-up if it is tricky. The grown-up sets the pot with 200 ml of water on the rings. Count to ten.
6. **Guess first.** The grown-up takes the pot off, then the deck. Which of the three pictures?
7. **Test:** the grown-up holds the outer long sticks at the top, two in each hand, and lifts them a very little. The child slides the middle cross stick out sideways. Hands out. 3, 2, 1: the grown-up lets go.

**Why the grown-up holds and lets go:** if the child pulled the stick out alone, it would drag the light bridge along, and nobody could say what brought it down.
**It comes apart again:** pot off, deck off, then the sticks lift apart. Nothing clicks or sticks.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| a stick will not go in, or pops out | wrong over or under | under the outer cross stick, over the middle one |
| sticks slide about, cross sticks roll away | long sticks upside down | turn them over: the single middle notch faces up |
| it falls or slips when you let go | a stick sits beside its notch, or only one of the pair is in | the grown-up lifts the cross stick again and holds it up; slide both long sticks until the cross sticks sit in their notches |
| the bridge rocks | a stick lies beside its notch | take the pot off first; lift the cross stick and slide the long stick until the cross stick sits in its notch |
| the feet slide | shiny table | take the pot off first, then the deck; take the bridge apart, lay a flat towel on the table and build it again on the towel |
| the deck leans | a stick end is outside the lip | take the pot off first; all four top ends go inside the lip |
| the middle cross stick will not slide out | weight on it | the grown-up lifts the outer sticks a little more; do not pull hard |
| the cross stick is too hard to grip | small or stiff fingers | the child pushes the far end with one finger, as far as the long sticks, never under the bridge; the near end then sticks out 26 mm, not 13: pull it with the whole hand. Or a second helper slides it out |
| it drops before the count | the grown-up let go, or a stick slipped, during the pull | build it again; the grown-up holds on until the cross stick is right out |

## 7. Time
- **Printing:** 1 plate, about 1.7 h, about 49 g (slicer estimate: 49.0 g, 1.72 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 15 min, with one build the day before. **Session:** 30 or 40 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| long stick ×6 | 152 × 8 × 6 | three notches; all six are the same |
| cross stick ×3 | 88 long, 8 across | round with one flat; two ring marks; all three are the same |
| deck ×1 | 72 × 72 × 6.4 | lip on one side, two rings for the pot on the other |

**Needed, from home:** a yoghurt pot of 250 to 500 ml, low and wide, its bottom 5 to 7 cm across; 200 ml of water; a measuring jug; a ruler; a pencil; 1 sheet of paper; two towels, one for spills and one to lay under the bridge if its feet slide; a firm, level table with 60 cm free.
**Nice to have:** a smartphone to film the test in slow motion, once the pot is off the table; kitchen paper to dry the sticks.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no launched, spinning, hot or magnetic part, no pressure, no glass. The falling test is done with nothing on the bridge: no water falls. The deck has a lip that holds it on the four stick ends. All stick ends and edges are rounded or bevelled.
- **Pot of water:** at most 200 ml, poured away from the bridge, set down and taken off by the grown-up, in the middle of a level table, 20 cm from every edge, away from phones and plugs. A push of about 0.9 N at the water's middle tips pot and deck (model estimate), so all hands are off. Spills are wiped at once.
- **Falling sticks:** from 8 cm, about 5 g each (sliced weight below 9 g solid). Hands and faces are out from under before the grown-up lets go.
- **Overload:** two fingers only. At 50 N (5 kg) a long stick sees 23 MPa; a child's whole weight would break it and leave a sharp edge.
- **Eyes and mouths:** long, thin sticks: nobody runs with them, points them at a face or puts them in the mouth.
- **Small parts:** every printed part is at least 7 cm long; nothing from home is under 30 mm. Sticks and broken bits stay out of reach of children under 3.

## 10. Curriculum
- NGSS: 3-PS2-1 (balanced and unbalanced forces), 3-5-ETS1-3 (fair tests on a model). Indicazioni Nazionali: Tecnologia (build and describe the steps), Matematica (shapes, symmetry), Scienze (balance in everyday things).

## 11. Licence provenance
CAND-119: a commercial kit-family title only; no URL, contents or instructions were read. Licence status: commercial kit, no open licence established, so treated as all rights reserved; nothing was adapted from it. The over-and-under stick bridge is a centuries-old public idea. Redesign from concept: no geometry, text or picture copied; no outside source or number was used for the CAD.

## 12. Needs a human
No part has been printed. Still to try on a bench: the build by a child of 6 with one helper, the drop into a flat pile (do sticks catch on each other?), the pull without a knock, the breaking push. The grown-up's build the day before is the check in each home.

## 13. Changes from the prepared spec
- **The 5-bay bridge is gone** (it needed 16 sticks; the set has fewer) and so are the ten blocks: a pot of water is the load.
- **The bank stops are gone, and with them the planned "feet slide flat" test.** With notched sticks the bridge stands even with no friction, so taking stops away would show nothing. Without notches, round cross sticks roll and the bridge falls even with stops.
- **New question:** the middle cross stick, in or out. It falls from 77 to 20 mm: 20 times a child's reading error.
- **One cross stick less** (3, not 4) and round, not square: turned any way, it sits in its notch.
- **Longer long sticks** (152, not 110 mm): the four top ends stand far enough apart to carry a deck. **New deck** with a lip, so that the pot stands level.
- **No plain-side build, no rubber bands.** The story sections went out.
- **Print:** 52 g and 1.6 h planned, now 49 g and 1.7 h (slicer).
