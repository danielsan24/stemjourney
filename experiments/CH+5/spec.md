---
exp_id: CH+5
code: CH+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Crystal Garden Tray"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 1.15
filament_grams: 40.5
source_candidates: [CAND-297]
licence_provenance: redesign-from-concept
status: prepared
---

# CH+5: The Crystal Garden Tray (activity card)

## 1. What the card does
A flat tray with three wells, S, E and B. The child stirs three white salts into warm tap water until the water is clear, puts 5 ml of each into its own well, and looks once a day for a week.

- **Question:** Three waters, all clear. What is left in each well when the water has dried away?
- **Idea:** a dissolved salt is still there. When the water dries away it comes back as crystals, and each kind of salt builds its own shape: small cubes (kitchen salt), long needles (Epsom salt), a fine white crust (baking soda).
- **One thing to change:** what is dissolved. Wells, 5 ml, place and time are the same.
- **9–12, go further:** measure the longest crystal in each well against the 10 mm bar. Then dissolve the crystals in their wells with 5 ml of warm tap water and let them grow again, stirred with the clean handle of the spoon. Does the shape come back? Does the size?

## 2. Steps (both ages)
1. With a dry spoon: half a level small spoon of kitchen salt in pot S, one and a half of Epsom salt in pot E, a quarter of baking soda in pot B.
2. One full syringe (10 ml) of warm tap water into each pot.
3. Stir each pot for one minute; rinse and dry the spoon in between. A little baking soda may stay at the bottom.
4. Guess first: all the same, each its own shape, or nothing?
5. Tilt pot S, pull up 5 ml of clear water, push it slowly into well S. Rinse the syringe twice. Then E, then B.
6. The grown-up carries the plate with the tray, level, to its place for the week, and empties the pots. Hands washed.
7. Every day: look, do not touch; photo from straight above, or a drawing.
8. After a week: compare the three wells.

**Who holds what:** everything takes one or two hands of one person. Only the grown-up carries the plate: above a tilt of about 15° a well spills. The salts are spooned before the water, so the spoon stays dry.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
- All three wells show their own shape within a week in **about 9 of 10 homes** (89 %).
- First crystals in the middle home: salt after 1.8 days, Epsom salt after 2.0, baking soda on the first day. Card: "after about 2 days".
- Dry in the middle home: salt after 7.0 days, Epsom salt 3.2, baking soda 4.0. In 5 % of homes the salt well takes more than 30.
- Typical sizes: salt cube 0.4 to 2.5 mm (middle 1.2); Epsom needle 11 mm to right across the well.

**3000 simulated homes for each arrangement** (temperature, humidity, moving air, spoons, a child's measuring, how densely the salts lie in the spoon, how late crystals start and how many: all varied at once):

| arrangement | right shape in all three wells within a week |
|---|---|
| **40 mm wells, 5 ml, salt with nothing added (this card)** | **89 %** |
| the prepared wells, 30 mm wide, 15 mm deep, half full | 70 % |
| wells filled to the brim | 74 % |
| table salt with an anti-caking agent | 27 % |
| damp room, 65 to 80 % humidity | 23 % |
| cling film with three pinholes, the prepared 9–12 test | 0 % |

So: wide, shallow wells, little water, a dry room, and salt whose label names nothing but salt.

**How far to trust this:** the drying is worked out from the physics of evaporation and a solubility table. The number, size and shape of the crystals are assumed. The shapes follow published classroom practice, which uses the same method, a thin layer in a flat dish, and reports cubes for table salt and needles for Epsom salt (section 10). For the baking soda crust no such report was found. A real week decides.

**The day before, the grown-up:** checks the leak test, reads the salt label, chooses a dry place.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): nothing after three days; salt still wet; water on the tray floor; branches instead of cubes; Epsom salt without needles; needles gone white; a crust up the wall; water that does not cover the floor; wet paper under the tray.

## 5. Time
Print 1.15 h (slicer estimate). Grown-up: 5 minutes for the leak test and the night it takes, 5 minutes the day before. Session 30 min: spoon and stir 12, guess 3, fill 8, carry, empty and wash 7. Then 2 minutes a day for a week. For 9–12 add 10 min for measuring and dissolving at the end, and a second week of looks. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from station CH-1. The CH-1 plate cannot stand in: its wells are 21 mm wide and 6.6 mm deep (`experiments/CH-1/cad/ch_1.py`, `WELL_D`, `WELL_DEPTH`) and it is white.

## 7. Printing
One plate on both bed sizes. OrcaSlicer, Bambu Lab A1: **40.5 g, 1.15 h** with 3 wall loops, 6 top and 6 bottom shell layers, which make the wells solid plastic. The plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Dark PLA, 0.20 mm layers, no supports, no brim.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| tray | 1 | 160 × 71 × 12 | three wells 40 mm wide and 10 mm deep; letters S, E, B; a 10 mm scale bar in front of each; a rim that holds more than all three wells |

**Needed:** kitchen salt with nothing but salt on the label (iodine is fine), about 3 g; plain Epsom salt (magnesium sulfate), about 7 g; baking soda (sodium bicarbonate), about 1 g; a small spoon that holds about 5 ml; warm tap water, 30 ml and some for rinsing; a 10 ml syringe that never had a needle; 3 clean plastic yoghurt pots; a marker; a large plate with a flat middle at least 18 cm wide (the tray's corners lie on a circle of 170 mm); kitchen paper; a bowl; a pencil and paper. **Nice to have:** a phone with a camera. **Top-up:** none.

## 9. Safety
| hazard | rule |
|---|---|
| swallowing salts | very small batches: 10 ml in each pot; nobody tastes; leftovers poured away at once; more than a taste swallowed: a doctor or poison centre at once; no food, drink or medicine from tray, pots or syringe |
| other chemicals | only the three salts, one in each pot; no bath salts, no cleaning product |
| syringe | never had a needle; never in a mouth; points down, never at anyone; pushed slowly |
| salt in eyes or cuts | fingers away from eyes; cover cuts; rinse with clean, lukewarm tap water |
| heat | warm tap water only; no kettle, pan, microwave, hair dryer, oven or radiator |
| spills | on a plate with kitchen paper; wiped at once; only the grown-up carries it; not above or beside anything electrical |
| crystals, small and sharp | never picked out; at the end the grown-up dissolves them in warm tap water |
| mould | only salts and water in the wells; anything fuzzy: tray into a bag, closed, in the bin unopened |
| cracks and leaks | overnight leak test; look over before every session; stop if the tray, rim or a well wall cracks or the paper gets wet |
| under 3 | packets, pots, syringe, tray, crystals and broken bits out of reach, all week |

No small printed part, no magnets, pressure, noise, light, launched or turning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-297: "How to make your own crystal-growing kit", https://aaroncelestian.substack.com/p/how-to-make-your-own-crystal-growing, licence not stated: treated as not allowed, cited by URL only. **Redesign from concept: no geometry, text or images copied.** Growing crystals by drying is public knowledge.

Read only, for facts: solubility values, https://en.wikipedia.org/wiki/Solubility_table (text CC BY-SA 4.0); cubes and needles from a thin layer in a dish, https://serc.carleton.edu/sp/mnstep/activities/38027.html (CC BY-NC-SA 4.0, as the page states). Nothing copied from either: facts only.

## 11. Not yet known
Nobody has made this tray or grown crystals in it. A bench run must confirm that it holds salt water for a week, the days, and the shapes (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **One printed part instead of seven.** Thread bar, threads and label clips are out; the letters are cut into the tray.
- **Three wells instead of five, 40 mm wide and 10 mm deep** instead of 30 and 15 mm: water dries faster from a wide, shallow well, and more homes see all three shapes in a week.
- **Each well has a wall of its own,** with an empty strip round it, so creeping salt water cannot reach the next well.
- **10 ml of water in each pot instead of 25 ml.** Less salt water stands about, and the amount left over is small. Salts: ½, 1½ and ¼ level small spoons instead of 1½, 3 and ½.
- **No cling film with pinholes.** Under three pinholes the wells would not dry within a week in any simulated home. The 9–12 extra now lets the same crystals grow a second time.
- **Salt with nothing added.** Anti-caking agents can make salt grow as branches; the plan did not mention them.
- **The leak test lasts a night,** not ten minutes, and the print settings make the wells solid.
- **Crystals are dissolved at the end,** not tipped into the bin: nobody handles them.
- **Out:** story sections. Grams and hours are now the slicer's: 52 g, 2.2 h → 40.5 g, 1.15 h.
