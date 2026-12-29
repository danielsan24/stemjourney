---
exp_id: CH+2
code: CH+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Sieve Tower"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 1.8
filament_grams: 54.1
source_candidates: [CAND-301]
licence_provenance: redesign-from-concept
status: prepared
---

# CH+2: The Sieve Tower (activity card)

## 1. What the card does
Five round parts stack into a tower: a base, three sieves with square holes 6, 3 and 1 mm wide, and a lid. A mix of beans, lentils, chia seeds and salt goes in at the top. The child slides the closed tower left and right on a tray, then the grown-up opens it.

- **Question:** Same three sieves, two towers. Which one sorts the mix in one go?
- **Idea:** a sieve stops the bits that are too wide for its holes. A stack sorts by size only when the holes get smaller on the way down.
- **One thing to change:** the order of the sieves. Tower A has 1 on top, tower B has 6 on top.
- **The surprise:** "small holes on top, so nothing escapes" sorts almost nothing: only the salt falls through.
- **9–12, go further:** salt stirred into water goes through sieve 1 and through paper towel. A drop dries on the lid and the salt is back.

## 2. Steps (pages 4 and 5)
1. The grown-up counts 15 beans into the bowl and adds 1 level bottle cap each of lentils, chia seeds and salt, then stirs with the cap. The child looks at the three empty sieves: the number is the width of the holes in mm.
2. Guess first: tower A, tower B, or no difference?
3. The child stacks tower A: base, 6, 3, 1 on top.
4. The grown-up scoops the mix into the top sieve with the bottle cap, tips in the last bits over the tray, and puts the lid on.
5. The child slides the tower on the tray, one hand on the lid, one on the base: 50 times left and right, quickly, each time as far as a hand is wide.
6. The grown-up opens tower A from the top and stands the parts side by side. The child looks and writes or draws what lies on every level.
7. The grown-up tips everything back into the bowl, taps the sieves empty and looks that no bit is left in them. The child stacks tower B: base, 1, 3, 6 on top.
8. The same mix, lid on, 50 slides. Not sorted, or salt still on sieve 1? The grown-up stacks the same tower again, lid on; a quarter turn on the tray, then 50 slides more.
9. The grown-up opens tower B. The child writes or draws, and counts the levels that hold one thing.

Then the grown-up counts the beans (all 15 must be there) and puts the mix in the bin; everybody washes hands.

**Who holds what:** the child touches empty parts and the closed tower only. Opening takes the grown-up two hands: one holds the lower part still, one lifts.

**9–12 (page 6):** the grown-up rinses sieve 1 and the base and checks that no seed is left. Fill the syringe to 10 ml three times and empty it into the mug. The grown-up adds half a bottle cap of salt. Swirl the mug until no grains are left. Lay a piece of paper towel, about 10 cm by 10 cm, in sieve 1, its edges up the side, and put sieve 1 on the base. Guess: will the paper keep the salt? Pour slowly. Lift sieve 1 off. Pull a little water from the base into the syringe, point it down and push slowly: 5 drops on the inside of the upturned lid, apart from each other. Look the next day.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | tower A, 1 on top | tower B, 6 on top |
|---|---|---|
| top sieve | beans, lentils and chia seeds | beans |
| middle sieve (3) | nothing, or a few strays | lentils |
| lowest sieve | nothing, or a few strays | chia seeds |
| base | salt | salt |
| levels that hold a pile | 2 | 4 |

**3000 simulated homes** (size of beans, lentils, seeds and salt, printed hole size, blocked holes, size and filling of the bottle cap, number and length of the slides, all varied at once):

| way | both towers as above |
|---|---|
| **15 beans, 1 level bottle cap of each other thing, 50 slides (this card)** | **97.3 %** |
| the same, and 50 slides more if it is not sorted yet (help row) | 100.0 % (rounded) |
| 5 slides | 1.8 % |
| 3 tablespoons of beans and lentils, 3 teaspoons of chia seeds and salt (the prepared amounts, on this tower) | 48.8 % |
| a milk bottle cap, 8 to 10 ml, instead of a drink bottle cap, 4 to 7 ml | 88.0 % |
| poppy seeds instead of chia seeds | 74.3 % |
| small white beans, 5 to 6.5 mm wide | 59.4 % |

"As above" means: in tower B at least 80 % of each thing is on its own level and every level is at least 85 % one thing; in tower A the two lower sieves are as good as empty. So the card uses small amounts, the cap of a drink bottle, 50 slides and beans wider than a pencil. The day before, the grown-up tries each thing on its own sieve over the tray, then lifts the sieve and looks at the tray: that rules out bits that are too small.

Water test: half a cap is 2.1 to 5.0 g of salt, and 30 ml of water can take about 10 g (assumed). A drop holds 2 to 13 mg of salt and dries in 3 to 22 hours. The effect is modelled, not bench-tested; every assumption is listed in `expected.md` as "assumed, not measured".

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): still mixed, a level too low, bits stuck in holes, damp salt, a crooked part, no salt on the lid, water that stays in the sieve, torn paper towel.

## 5. Time
Print 1.8 h (slicer estimate). Grown-up: 5 minutes for the test fit, 5 minutes for the trial the day before. Session 30 min (6–8): set-up 3, look and guess 4, tower A 8, tower B 8, talk 4, clean-up 3. For 9–12 add 15 min for the water test, and one minute the next day. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from station CH-1.

## 7. Printing
One plate (220 mm bed), two plates (180 mm bed). OrcaSlicer, Bambu Lab A1, stock profile: **54.1 g, 1.8 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Ordinary PLA in any colour but white, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| base | 1 | Ø 67.8 × 20 | stands under the tower, catches what falls through |
| sieve 6 | 1 | Ø 67.8 × 24.2 | holes 6 mm wide |
| sieve 3 | 1 | Ø 67.8 × 24.2 | holes 3 mm wide |
| sieve 1 | 1 | Ø 67.8 × 24.2 | holes 1 mm wide |
| lid | 1 | Ø 69 × 6.6 | closes the tower; upside down, a dish for drops (9–12) |

**Needed:** 15 large dried beans, each wider than a pencil, such as kidney or borlotti beans; 1 level bottle cap each of small red split lentils, chia seeds and fine table salt; the screw cap of a plastic drink bottle, not a wide milk bottle cap; a baking tray with a rim; a bowl; a pencil. **Nice to have:** a marker, for the numbers on the sieves. 9–12: 30 ml of tap water, half a bottle cap of fine table salt, a mug, a clean 10 ml syringe that never had a needle, a sheet of paper towel, a phone with a torch. **Top-up:** none.

**What each sieve catches:** 6 mm the beans, 3 mm the lentils, 1 mm the chia seeds; fine salt reaches the base. Chia was chosen for the 1 mm sieve because it is wider than the holes (about 1.2 to 1.4 mm, assumed), while poppy seeds are not. Sesame and mustard seeds would fit too, but more people are allergic to them.

## 9. Safety
| hazard | rule |
|---|---|
| beans, lentils, chia seeds and the bottle cap are small | only the grown-up handles them; the lid stays on until the grown-up opens the tower; anything on the floor is picked up at once |
| tower coming apart | each foot sits 5.7 mm deep in the part below; the tower stays on the tray, one hand on the lid, one on the base |
| eating | nobody tastes or eats anything: raw beans and salt can make a child ill; parts, bottle cap and syringe never for food, drink or medicine afterwards; swallowed: a doctor or poison centre at once |
| allergy | ask first; leave out what somebody is allergic to (tower B then fills 3 levels) |
| salt in eyes | salty fingers away from eyes; rinse with clean, lukewarm tap water |
| broken bars | do not push fingers or a pencil into the holes; look over all parts before every session; stop if a part or a bar cracks |
| water (9–12), 30 ml | the grown-up stays beside it; on the tray; spills wiped at once; poured away straight after; nobody drinks it |
| syringe (9–12) | it never had a needle; never in a mouth; pointed down, never at anyone; pushed slowly |
| under 3 | food, bottle cap, syringe, parts and broken bits out of reach, during and after the session; the lid too while it dries |
| clean-up | the grown-up counts the beans, all 15 must be there; the mix goes in the bin, not down the sink: chia seeds swell |

Every printed part is more than 67 mm wide. No magnets, heat, pressure, sharp tools, light or noise. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-301: Royal Society of Chemistry, "Separation techniques", https://edu.rsc.org/primary-science/separation-techniques/4011589.article, © RSC, cited by URL only. **Redesign from concept: no geometry, text or images copied.**

## 11. Not yet known
Nothing has been printed. A bench run must confirm both towers with 50 slides, the real width of the 1 mm holes, that a quarter turn of the tower helps the extra slides, that water runs through sieve 1, and that the base holds 30 ml of water for a few minutes (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **A question with two towers.** The plan's wrong order was a side failure; it is now the one thing the child changes, with the same mix both times.
- **Something for the 1 mm sieve:** chia seeds. The plan named only beans, one smaller seed and salt, so its third sieve would have stayed empty.
- **A printed base and lid.** The plan rested the tower on a yoghurt pot with a card lid. Pots differ in width and a tall, narrow pot tips; the printed base makes a closed tower that stands wide and cannot slide apart.
- **No separate dark tile:** the upturned lid takes the drops.
- **Slide on the tray instead of shaking in the hands,** 50 times, so loose beans stay inside.
- **Much less food:** 15 beans and 3 bottle caps instead of 3 spoons of each. The simulated homes show that thick heaps sort badly.
- **Smaller and closer to the print rules:** Ø 80 → Ø 67.8 mm, so all five parts fit one 220 mm plate; sieve bars 1.2 to 1.7 mm wide instead of 0.8 mm, so that they do not break off as small bits.
- **The wet test is the 9–12 extra,** with 30 ml of water and half a bottle cap of salt, through sieve 1 and paper towel only.
- **Measures from the home kit:** spoons are not in the kit list. The beans are counted; one level cap of a plastic drink bottle measures the rest; a 10 ml syringe measures the water and makes the drops. `model.py` was run again with these amounts. The printed parts did not change.
- **Out:** story sections, lidded pot, measuring jug, extra cups. Grams and hours are now the slicer's: 38 g, 1.2 h → 54.1 g, 1.8 h, with two parts more.
