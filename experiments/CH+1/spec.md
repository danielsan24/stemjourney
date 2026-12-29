---
exp_id: CH+1
code: CH+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Goo That Fights Back"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.9
filament_grams: 17.0
source_candidates: [CAND-280]
licence_provenance: redesign-from-concept
status: prepared
---

# CH+1: The Goo That Fights Back (activity card)

## 1. What the card does
The child mixes cornstarch and water in a yoghurt pot until a tap feels hard but the goo still runs. A printed pull disc is pushed to the bottom and pulled out twice: slowly, then fast.

- **Question:** Pull the disc out slowly, then fast. What will the pot do?
- **Result:** slowly, the disc slides out and the pot stays on the tray. Fast, the goo locks stiff, holds the disc, and the pot comes up with it for a moment.
- **Idea:** goo is a crowd of tiny solid grains with water between them. Moved slowly, the grains slide past each other; moved fast, they jam.
- **One thing to change:** how fast you pull.
- **9–12, go further:** the second recipe. Stir in 3 more spoons of water, guess, and pull fast again: the pot stays down.

## 2. Steps (pages 4 and 5)
1. Spoon 6 level dessert spoons of water into the pot. Dry the spoon.
2. Stir in 8 level spoons of cornstarch, one at a time, slowly.
3. Tap the goo with the back of the spoon. Soft or splashing: one more spoon, tap again. Hard, but it still runs off the spoon: ready.
4. Push the pull disc slowly down to the bottom. The goo covers the disc.
5. Guess first. Then the slow pull: straight up, count slowly to ten until the disc is out of the goo. Look at the pot and tick.
6. Stir slowly, right down to the bottom. Push the disc down again.
7. Fast pull: one quick pull, straight up; stop a hand's width up. Look at the pot and tick. Lower it onto the tray.
8. Do both pulls two more times, and stir before each one.

Then the grown-up bins the goo; everybody washes hands.

**Who holds what:** one hand on the knob, fingers under its slope; nobody holds the pot. How it comes apart: the disc lifts out of the goo; nothing is joined.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | |
|---|---|
| cornstarch to 6 level dessert spoons of water | 9 to 14 level spoons (9 of 10 homes) |
| cornstarch in one batch | 46 to 86 g (9 of 10 homes), at most 109 g |
| pot and goo weigh | about 105 to 177 g |
| slow pull: the pot stays on the tray | 99 % of homes |
| fast pull: the pot comes up, first go | 86 % of homes ("about 17 of 20") |
| both, after the help row (pull quicker, then one more spoon of cornstarch, up to three; the model counts the spoons only) | 99 % |
| 9–12: the pot stays down after 1, 2, 3 more spoons of water | 55 %, 96 %, 100 % |

**6000 simulated homes**, everything varied at once (spoon size, packed or fluffy powder, make of cornstarch, pot, speed of the hand, how hard the goo grips):

| arrangement | works first go | after the help row |
|---|---|---|
| **a spoon at a time until a tap feels hard, 40 mm disc with ribs (this card)** | **85 %** | **99 %** |
| the same with a plain flat disc: it sticks to the bottom | 61 % | 72 % |
| the same with the prepared 45 mm disc | 89 % | 97 % |
| fixed recipe 3 to 2 (prepared) | 45 % | |
| fixed recipe 2 to 1 (prepared) | 68 % | |
| a narrow pot, 43 to 55 mm wide | 73 % | 73 % |
| goo not stirred before the slow pull: only 62 % of pots stay down | | |

So the tap sets the recipe, not a fixed number; the goo is stirred before every pull; a finger must fit beside the disc. The grown-up tries one batch the day before and writes down the number of spoons. The effect is modelled, not bench-tested; every assumption is in `expected.md`. The model does not say how high or how long the pot comes up.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): pot stays down in the fast pull, pot comes up in the slow pull, crumbly goo, spoon will not go in, disc sticks, disc not covered, pot tips, disc cracks. In the model, one spoon of water cures 241 of the 246 slow pulls that failed in 20000 homes.

## 5. Time
Print 1.9 h (slicer estimate). Grown-up: 5 minutes for the test fit, 15 minutes for the trial the day before. Session 6–8: 35 min (set-up 3, mix and tap 12, guess 2, pulls 10, result 3, clean-up 5). 9–12: 45 min (10 more for the second recipe). Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from station CH-1.

## 7. Printing
One part on one plate (220 mm bed and 180 mm bed). OrcaSlicer, Bambu Lab A1, stock profile: **17.0 g, 1.9 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| pull disc | 1 | Ø 40 × 130, knob Ø 34 | is pushed into the goo and pulled out |

**Needed:** cornstarch, about 250 g for the trial and the session (also sold as cornflour or maize starch); a cup of tap water, 6 level dessert spoons (9–12: 3 more) and some to rinse; a clean, empty plastic yoghurt pot, 7 to 10 cm tall, at least 200 ml, with room for a finger beside the disc; a dessert spoon; a tray with a rim; paper towel; a pencil; a bin bag. **Nice to have:** old clothes or an apron. **Top-up:** none. Pot sizes were not measured; the finger check rules out a pot that is too narrow.

## 9. Safety
| hazard | rule |
|---|---|
| powder and goo | only cornstarch and tap water; nobody tastes or eats them; the pull disc never for food or drink; not with a maize allergy in the family |
| dust | spoon low and gently, do not breathe it in, keep it away from flames and hot hobs |
| splashing goo | faces back; the fast pull stops a hand's width up, about 7 cm, so the disc stays at or below the rim of even the lowest pot; nobody holds the pot, so no pull can build up and jerk free; rinse eyes with clean, lukewarm tap water, and get medical advice if it still hurts |
| wet, slippery floor | work over the tray, wipe up at once |
| blocked drain | goo goes in the bin, never down a sink or toilet; wipe first, then rinse |
| spoiled goo | not kept: in the bin straight after the session |
| small things | no marbles, coins or beads; disc 40 mm, knob 34 mm |
| broken bits | check before every session, bin them; stop if the disc, the stem, the knob or the pot cracks |
| under 3 | powder, goo, pull disc and broken bits out of reach, during and after the session |

No magnets, heat, pressure, sharp tools, light or noise. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
- CAND-280: https://www.scientificamerican.com/article/oobleck-bring-science-home/ (©), https://www.funwithmama.com/how-to-make-goop-with-cornstarch-and-water/ (©), https://kitchenlab4kids.ignatianum.edu.pl/eksperyment/making-slime-with-cornstarch/ (licence not stated). **Redesign from concept: no geometry, text or images copied.** Cornstarch goo is a public classroom recipe. The book character's name associated with it is not used in the title or in child-facing text.
- Read for the model, numbers only, cited by URL: https://arxiv.org/pdf/1711.02196 (how the goo locks), https://arxiv.org/abs/1603.02247 (a 25 mm plate pulled out of cornstarch goo: about 50 Pa slowly, up to about 70 kPa fast). Licence as found on both arXiv pages: arXiv non-exclusive distribution licence 1.0, which gives no right to adapt; nothing is copied or adapted.
- Read as evidence that the effect exists: https://beam.ucla.edu/files/oobleck.pdf, a lesson plan that lets a light bowl or cup of goo rise for a moment with a quickly lifted hand or spoon (licence not stated; nothing is copied or adapted).

## 11. Not yet known
Nothing has been printed and no goo has been mixed. A bench run must confirm the spoons, both pulls in two pots and with two makes of cornstarch, how high the pot comes up, and how much goo splashes (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **Out:** the drop tower, the marble (choking hazard) and the pot ring. One printed part is left.
- **Disc 40 mm, not 45 mm, without holes, with channels underneath.** A flat disc sticks to the bottom even in a slow pull; a smaller one leaves room for the goo to flow past.
- **A knob instead of a finger ring:** no finger is caught when the hand pulls fast.
- **The tap test sets the recipe.** The fixed 3 to 2 recipe works in 45 % of the simulated homes. The second recipe is now 3 more spoons of water, for 9–12.
- **The fast pull has a stop height,** nobody holds the pot, and the goo is stirred before every pull.
- **New safety lines:** dust, eyes, maize allergy, slippery floor.
- **Out:** story sections and food colouring (it stains). Grams and hours are the slicer's: 38 g, 1.7 h → 17.0 g, 1.9 h.
