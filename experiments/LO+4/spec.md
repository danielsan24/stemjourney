---
exp_id: LO+4
code: LO+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Five-and-One Bead Counter"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 25, 9-12: 40}
print_hours: 1.6
filament_grams: 37
source_candidates: [CAND-396]
licence_provenance: redesign-from-concept
status: prepared
---

# LO+4 — The Five-and-One Bead Counter

An activity card (`design/CARD_TEMPLATE.md`), 6 pages (`pages.json`), English only. The words to print are in `contract.json`.

## 1. Concept
Each rod of a bead counter is one place: ones, tens, hundreds. A rod holds at most 9. For ten, swap the ten ones for one bead on the next rod.

- **Question:** The rod marked 1 is full at 9. How can you show 10?
- **One thing changes:** the number you show.
- **Answer:** clear the rod marked 1 and push one bead to the bar on the rod marked 10. Ten ones make one ten. This is the "carry" of written sums.
- **How to read it:** only beads pushed to the middle bar count. A 5-bead (behind the bar) is worth 5, a 1-bead (on the child's side) is worth 1; on the rod marked 10 each is worth ten times as much, on the rod marked 100 a hundred times.

## 2. The numbers, and does it work in every home
`model.py` (run it for the full list; `cad/oracle.json` holds what the card may quote).

- **Counting is arithmetic, the same in every home.** The counter has 1000 patterns and shows every number from 0 to 999 exactly once. One rod shows 9 at most.
- **The three guesses can be checked by the child**, by counting what the counter shows: A, more beads on the rod marked 1: none is left, it still shows 9. B, keep the 9 and add a bead on the rod marked 10: 19. C, clear and add: 10.
- **Sums for the last page:** 9 + 3 = 12, 8 + 5 = 13, 47 + 38 = 85 (one swap each); 58 + 67 = 125 and 99 + 1 = 100 (two swaps each).
- **Handling is what can go wrong.** 20,000 simulated homes varied print error, friction, a leaning or knocked table, and a child who stops short of the bar or drags the next bead along. A home counts when every bead goes on, stays on, slides, stays put, and counted beads can be told from waiting ones. All ranges are assumed, not measured; this is a model estimate, not a bench test.

| free way of the beads | all conditions met |
|---|---|
| 8 mm | 59 % of homes |
| 11 mm | 88 % |
| **14 mm (chosen)** | **99.5 %** |

- **The grown-up's check** is the test fit right after printing: all 15 beads run freely.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | puts the beads on, shows 0, 4, 5, 9, guesses 10 and checks it; then 9 + 3 and numbers called out | the same, then 47 + 38, 58 + 67 and 99 + 1, and the same sums on paper |
| guess | points at one of three pictures | the same, with a reason |
| session | about 25 min | about 40 min |

## 4. Reuse of Core parts: none
Nothing from LO-1 or another station is needed. From LO-1 the card takes only the idea of counting round and starting again.

## 5. Steps (pages 4 and 5; the same for both ages)
1. Frame flat on a hard table, 100, 10 and 1 the right way up. The longer rods point to the child.
2. The first 1-bead: groove down, over the narrow place on the child's side of the bar, straight down.
3. Slide it towards the child. The other eleven the same way: four on each rod.
4. Three 5-beads the same way behind the bar, one on each rod; slide them away from the bar. No bead touches the bar: this is 0.
5. On the rod marked 1, push four 1-beads up to the bar: 4.
6. Pull the four back, bring the 5-bead to the bar: 5.
7. Push the four up again: 9. The rod is full.
8. Guess: A, B or C?
9. Make the guess on the counter and count what it shows.

**It comes apart again:** slide a bead to the narrow place of its rod and lift it straight up. It may also stay together.
**Hands:** one hand holds the frame, the other presses or slides.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| a bead will not go on | not over the narrow place, or upside down | groove down, over the narrow place; do not force it |
| a bead sticks or scrapes | strings or a first-layer lip | the grown-up takes it off and cleans groove and rod; if it still sticks, print that bead again before the next session |
| beads slide by themselves | the counter is on a lap, a cloth or a slope | lay it flat on a hard table |
| not sure which beads count | beads stopped half-way | counting beads pushed to the middle bar, the others slid away |
| you count 19, not 10 | the 9 is still there | clear the rod marked 1 |
| 9 + 3 gives 13, not 12 | the swap from 9 to 10 already added 1 | add only 2 more |
| every bead sticks at one spot | strings or a lip on the rod there | the grown-up cleans the rod there; if beads still stick, print the frame again before the next session |
| a bead came off | it stood at the narrow place when the counter was lifted | put it back there, straight down |

## 7. Time
- **Printing:** 1 plate, about 1.6 h, about 37 g (slicer estimate: 36.8 g, 1.58 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 10 min (clean, test fit, take the beads off, count them). **Session:** 25 or 40 min. **Clearing up:** 2 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| frame ×1 | 104 × 108 × 7.8 | three rods, a middle bar marked 100, 10, 1, two end bars, in one piece |
| 1-bead ×12 | 32 × 12 × 7.8 | marked 1; four on each rod |
| 5-bead ×3 | 32 × 12 × 7.8 | marked 5; one on each rod |

**Needed, from home:** a hard, flat table. **Nice to have:** pencil and paper (9–12). **Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no skewers and so nothing to cut; no glue; no loose part under 30 mm. The prepared 18 mm beads were safe only while glue held them. Now every bead is 32 mm long, so it meets the 30 mm rule even when it is off the counter, and the child may build. The rods hold the beads on in use: the groove's mouth is 2.6 mm narrower than the rod (2.3 mm at the worst of both parts).
- **Under 3:** a bead is a bar, 32 × 12 × 7.8 mm. It meets the project's 30 mm rule, but a toddler could still choke on it. So the beads, the counter and broken bits stay out of reach of children under 3, the 15 beads are counted before and after, and a bead on the floor is picked up at once (also a slip hazard).
- **Breaking:** no thin snap or fin. A cracked frame, rod or bead goes in the bin; stop if a bead is missing.
- **Printing:** grown-up only, ventilated room, children away from the running printer.
- No magnets, batteries, heat, pressure, water, chemicals, glass, sharp tools, launched or spinning parts, noise or raised loads.

## 10. Curriculum
Indicazioni Nazionali: place value, the decimal system, addition with carrying. Grades 1 to 4: place value and addition. NGSS practices: using mathematics and computational thinking; using models.

## 11. Licence provenance
CAND-396: "Popsicle-stick abacus", Edward Barinque, https://www.ee.torontomu.ca/~elf/abacus/popsicle-abacus.html, licence not stated; https://www.iknowit.com/blog/make-your-own-abacus.html, ©. Cited only. Redesign from concept: no geometry, text, picture or number copied. The five-and-one bead counter is an old public tool: the Roman hand abacus had one five-bead and four one-beads in most of its slots (https://en.wikipedia.org/wiki/Roman_abacus), and the Japanese soroban has the same five beads on each rod (https://en.wikipedia.org/wiki/Soroban); both pages opened 2026-12-29, cited only; the rods with narrow places and the grooved beads are original. No outside source was used for the CAD.

## 12. Needs a human
No part has been printed. Open until then: whether a stock first-layer lip rubs in the groove, and how easily a six-year-old finds the narrow place and pushes one bead without its neighbour.

## 13. Changes from the prepared spec
- **Beads 18 mm round → 32 mm wide bars.** The small-part hazard is designed out instead of glued in. This also answers open doubt 6 of the triage: the frame did not need to grow (130 mm wide before, 104 × 108 mm now).
- **No skewers, no glue, no snap frame, no S/M/L bores.** Rods and frame are one piece; the beads drop on at a narrow place. So the triage's "grown-up threads and glues all 20 beads" is no longer needed: the child puts the beads on.
- **Four rods → three**, 20 beads → 15. Every sum on the card stays under 1000.
- **The place marks are on the middle bar and the bead values on the beads,** so nothing has to be remembered.
- **A question the child can check** by counting: three guesses that show 9, 19 and 10.
- **Dropped:** the race against pencil, the thousands, the long list of sums, the story sections.
- **Print:** 47 g and 1.6 h planned, now 37 g and 1.6 h (slicer).
