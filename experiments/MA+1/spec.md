---
exp_id: MA+1
code: MA+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Many Pointy Cups Fill the Box?"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [9-12]
difficulty: 1
session_minutes: {6-8: null, 9-12: 35}
print_hours: 2.0
filament_grams: 59.6
source_candidates: [CAND-321]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+1: How Many Pointy Cups Fill the Box? (activity card)

## 1. What the card does
Two pairs of open printed parts: a square box with a pyramid, and a round box with a cone. In each pair the mouth is equally wide and the inside equally deep. The child fills the pointy cup with fine salt, scrapes it flat, pours it into its box and counts how many cups fill the box.

- **Question:** Same width, same height. How many pointy cups of salt fill the box?
- **Idea:** a pointy cup holds one third of the box with the same mouth and the same height.
- **One thing to change:** the shape of the mouth, square or round. The number stays 3.
- **The surprise:** many children say 2, because the pointy cup looks like half a box.
- **9–12, go further:** the same by weight. Put the empty square box on a kitchen scale and press zero. Pour in one level pyramid of salt and read the grams. Fill the box, scrape it flat and read again. Divide: about 3.
- **Band:** 9–12, as in the selection record. A younger sibling can fill, pour and count with help.

## 2. Steps (pages 4 and 5)
1. Compare: stand the pyramid, tip up, beside the square box. The same height. Hold the mouths together. The same width.
2. Guess first: 2, 3 or 4 cups?
3. Set the pyramid tip down in the round box. The round box is only the stand now.
4. Spoon in salt until there is a hill. One hand holds the rim. Scrape the salt flat with the card.
5. Lift the pyramid out by its rim. Pour over a corner into the square box, low and slowly, over the tray. Smooth the salt with the back of the spoon. Make a pencil mark for each cup.
6. Again and again, until the gap to the rim is thinner than the pencil. Pour the last cup in two halves and smooth in between. Count the last cup, even if a little salt is left in it. Write the number.
7. Tip all the salt back into the bowl, from both boxes and the tray.
8. Round pair: guess again. The cone sits tip down in the square box; fill the round box. Count and write.

Then the grown-up puts the salt away and sweeps the floor; everybody washes hands.

**Who holds what:** one hand holds the rim, the other fills or scrapes. Pouring takes one or two hands; the box stands on the tray and nobody holds it. How it comes apart: every cup lifts straight out.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | square pair | round pair |
|---|---|---|
| box holds, filled level | 120 ml (5 × 5 × 4.8 cm) | about 94 ml |
| pointy cup holds | 40 ml | about 31 ml |
| cups that fill the box | 3 | 3 |
| salt in the full box | about 150 g (132 to 172 g) | about 118 g (103 to 135 g) |
| salt in one cup | about 50 g (44 to 58 g) | about 39 g (34 to 45 g) |

One cup is 16 mm of salt in the box. After 2 cups the gap to the rim is about 16 mm, so nobody takes 2 for full; a fourth cup has no room. By weight, box divided by cup gives 2.9 to 3.3 in 9 of 10 homes.

**20000 simulated homes** (salt, how tightly it lies in cup and box, scraping, spilling, print size and the child's eye, all varied at once):

| way of filling | both pairs count 3 | gap after 3 cups, 9 of 10 homes (minus: salt left over) |
|---|---|---|
| **scrape flat, pour, smooth with a spoon (this card)** | **99.6 %** | −2.6 to +3.5 mm |
| the box is shaken to flatten the salt | 92.0 % | −0.1 to +6.0 mm |
| cups heaped, not scraped | 81.5 % | −14.2 to −3.6 mm |

So the card scrapes every cup, smooths with a spoon and never shakes the box. The rule "a gap thinner than a pencil is full" makes the count certain. The effect is modelled, not bench-tested; every assumption is listed in `expected.md` as "assumed, not measured".

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): full too early, not full, cup tips over, salt runs over the side, lumpy salt, salt trickles out.

## 5. Time
Print 2.0 h (slicer estimate). Grown-up: 5 minutes for the test fit and the window check, 5 minutes for one trial cup the day before. Session 35 min: set-up 3, compare and guess 4, square pair 8, round pair 8, by weight 7, clean-up 5. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from station MA-1.

## 7. Printing
One plate (220 mm bed), one plate (180 mm bed). OrcaSlicer, Bambu Lab A1, stock profile: **59.6 g, 2.0 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| square box | 1 | 52.6 × 52.6 × 49.2 | is filled; stand for the cone |
| pyramid | 1 | 61 × 61 × 49.2 | pointy cup, square mouth |
| round box | 1 | Ø 52.6 × 49.2 | is filled; stand for the pyramid |
| cone | 1 | Ø 61 × 49.2 | pointy cup, round mouth |

**Needed:** fine table salt, about 300 g (a mug full); a baking tray with a rim; a bowl; a dessert spoon; a piece of stiff card with one straight side, about 10 cm long, such as an old postcard (if it must be cut, a grown-up cuts it); a pencil. **Nice to have:** a kitchen scale that shows single grams (9–12). **Top-up:** none. The fullest box takes at most 172 g, so at least 128 g is left to spoon from.

## 9. Safety
| hazard | rule |
|---|---|
| eating salt | nobody tastes or eats it: a few spoonfuls can make a child very ill; parts never for food or drink; afterwards in a labelled jar with a lid, or in the bin; swallowed salt: a doctor or poison centre at once |
| salt in eyes | salty fingers away from eyes; rinse with clean, lukewarm tap water; wash hands at the end |
| salt on the floor | pour low over the tray; sweep up at once, it is slippery |
| small things | only fine salt goes in, never beans, seeds, beads or rice; every printed part is 49 mm or more on every side |
| points and edges | cup tips are blunt (flat 4.4 mm wide), corners rounded; the grown-up clears strings and first-layer lips |
| tipping | about 0.3 N at the rim tips a full cup and its stand, so one hand holds the rim; it would only spill salt on the tray |
| broken bits | check before every session, bin them; stop if a box, the pyramid or the cone cracks or chips |
| under 3 | salt, parts and broken bits out of reach, during and after the session |
| kitchen scale (9–12) | the grown-up sets it out and puts it away; its battery door stays shut, a small battery can badly hurt a child who swallows it; out of reach of children under 3 |

No water, magnets, heat, pressure, sharp tools, light or noise. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-321: "Tetra volume / tetra measures", https://www.arvindguptatoys.com/toys/Tetravolume.html. Licence not stated: treated as not allowed, cited by URL only. **Redesign from concept: no geometry, text or images copied.** The one-third rule is classical mathematics.

## 11. Not yet known
Nothing has been printed. A bench run must confirm the counts, how much salt misses the box when pouring (the model takes at most 5 %), and that the thin walls have no holes (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **The boxes are the stands, no yoghurt pot.** A pot is often wider than the cup's rim, so the cup would fall in or lean. Now each cup sits in the box of the other pair, at a height set by the CAD.
- **Four parts, not five.** The tall, thin pyramid is out: it had no box of its own to fill, and it was a second thing to change.
- **Blunt tips.** The planned cups ended in a sharp point. The outside now ends in a flat tip; the inside still runs to a point, so the volumes hold.
- **All four parts are equally tall outside too**, so the child can see "same height" by standing them side by side. No raised size labels.
- **Scrape, smooth, do not shake**, and a clear rule for "full": from the simulated homes.
- **By weight in one box**, instead of weighing four parts. The planned 145 g and 48 g are now about 150 g and 50 g.
- **Stronger salt rules:** the plan named only salt in eyes and on the floor.
- **Out:** story sections and stamp. Grams and hours are now the slicer's: 60 g, 1.9 h → 59.6 g, 2.0 h.
