# FL-3 The Diving Squeeze: print notes

The parametric source is `fl_3.py` (build123d). Every fit, wall and mark dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/` (plus `diver_1_section.png`, a cut through the axis), validation in `check_mesh.json` (`tools/cad_check.py`). Machine-readable outputs for the booklet: `parts.json`, `features.json` (named points for the figures), `oracle.json` (every number the adult is told to expect), `assembly_checks.json` (the asserted values).

**Solid, air-tight divers: wall loops 5, sparse infill 100 %, top and bottom shell layers ≥ 10, seam Back, brim 5 mm; apply to the whole plate.** The diver's weight is what its air balances, and air must not leak through the walls. In the table below the *infill* column is written by the shared `tools/notes_table.py` and says "stock (15 %)": for every diver read **"100 %, 5 wall loops"**; the grams and hours in the table are the stock-infill model, the solid estimate is under *Estimates*.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| diver 1 (1 dot, ring stem) | 1 | `out/diver_1` | 18 × 18 × 74.0 | PLA | standing on its solid bottom, stem up; wall loops 5, sparse infill 100 % | 0.20 mm | stock (15 %) | 7.2 | 0.20 |
| diver 2 (2 dots, ring stem) | 1 | `out/diver_2` | 18 × 18 × 74.0 | PLA | standing on its solid bottom, stem up; wall loops 5, sparse infill 100 % | 0.20 mm | stock (15 %) | 7.2 | 0.20 |
| diver 3 (3 dots, ring stem) | 1 | `out/diver_3` | 18 × 18 × 74.0 | PLA | standing on its solid bottom, stem up; wall loops 5, sparse infill 100 % | 0.20 mm | stock (15 %) | 7.2 | 0.20 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **21.6 g** (hard cap 90; design ≤ 72) | **0.75 h** (hard cap 5; design ≤ 3.6) |
| **solid print (use this)**: 100 %, 5 wall loops (model estimate, no slicer; fx-FL-3-1, judge A r1) | | | | | | | | **37.3 g** (12.4 g each) | **about 1.2 h** |

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004). The divers are printed solid, so their grams are the CAD volume × 1.24 g/cm³: **12.4 g each, 37.3 g for the three** (`oracle.json` `printed_g_estimate`, `solid_grams_each`). Hours at the `tools/check_mesh.py` flow of 8 mm³/s plus 0.15 h for the plate: **about 1.2 h** (`printed_h_estimate` 1.19). Small, tall parts often print slower than the flow model (minimum layer time), so the slicer may say more; a human records it. The stock-infill volume model in `check_mesh.json` (21.6 g, 0.75 h) under-counts a solid print and is not used. Design target 72 g / 3.6 h; hard cap 90 g / 5 h (from `check_mesh.json`).
- **One plate** on a bed of 220 × 220 mm or more holds the three divers; one plate on the 180 mm bed too.

## Water-tightness and solidity
- **Wall loops 5** (about 2.2 mm of perimeters with 0.42 / 0.45 mm lines: the 2.5 mm side wall and the 2.0 mm roof wall are all or nearly all perimeters), **sparse infill 100 %**, top and bottom shell layers at least 10, **seam position Back** (Bambu Studio and Creality Print "Back", PrusaSlicer "Rear"; the dots face the front, +X). No ironing, stock temperature and flow.
- **Adult leak test, right after printing (2 min, then 10 minutes of waiting):** in the jug, push in air until the diver floats with 3 rings showing, leave it 10 minutes and look again. Still 3 rings: sealed. It shows fewer rings or sinks: air leaks through the print. Reprint with flow ratio +5 % and the outer and inner wall speed halved. It is never sealed with glue or anything else.

## Mesh checks (`check_mesh.json`)
- **Basics:** every diver is watertight and one body. No supports, no raft. **Brim 5 mm** (the 18 mm foot carries a 74 mm part, ratio about 4; the brim keeps it on the bed). The brim is peeled off by the adult with the fingers ("Clear the prints"); no blade.
- **Overhangs:** none over 45° (`check_mesh.json` overhang area 0.1 mm², no islands, no bridges). The air-space roof is a cone 40° from vertical ending in a 1.2 mm flat (a 1.2 mm bridge); the outer shoulder narrows upward at 45° (not an overhang); each ring groove's downward flank is 40° from vertical; the dots are 45° conical dimples.
- **Size:** each diver 18 × 18 × 74 mm (`parts.json`). Every part fits the 170 mm envelope and the 180 mm bed.
- **Walls:** side wall 2.5 mm round the air space (`check_mesh` wall p05 2.16 mm: rays across the stem core under the ring grooves, Ø5.8); roof to shoulder 2.0 mm (least, square to both, asserted); solid bottom 26 mm with 6 mm of wall round the Ø6 hole (5.2 mm under each dot); stem Ø7 (5.8 mm under the rings).

## Fits (rule 25)
No printed part meets another printed part. Both fits are with objects we do not print. Clearances are diametral; the ±0.15 mm column applies `INTER_MACHINE_VARIATION_MM` to the printed side. **Week 1 fit-gauge coupon** (`print/fit_coupon/print_notes.md`): no ladder result or S/M/L variant is needed here, because the clearances (+2.0 and +3.0 mm) are an order of magnitude above `INTER_MACHINE_VARIATION_MM` 0.15 and above the free class; a printer that printed the coupon's holes one step small still passes both fits (fx-FL-3-1, judge A r1).

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| diver body through the bottle neck (object we do not print: fizzy-drink bottle, 28 mm PCO neck) | free (+3.0) | `BODY_D` 18.0, `NECK_BORE_MIN` 21.0 | +3.0 | +3.15 / +2.85 | use another fizzy-drink bottle; test fit before session day (the 2-minute test fit drops each diver through the empty bottle's neck) |
| syringe tip under or in the bottom hole (object we do not print: needle-free 5 or 10 ml syringe, Luer slip tip about 4 mm) | free (+2.0) | `HOLE_D` 6.0, `SYRINGE_TIP_D` 4.0 | +2.0 | +1.85 / +2.15 | none: the tip only has to reach the hole; the air rises through it |
| the air in the diver | adjustable | the syringe and the rings | 2.4 ml neutral (`oracle.json` `va_n_ml`) | — | the air itself: push in more, or, under the water, turn the diver on its side with the hole a little up to let one bubble out ("set it again") |

- **Source of the outside sizes** (also in `fl_3.py`, spec §11): syringe tip about 4 mm: "Luer connector", Universität Bremen, Sedimentology & Geochemistry, https://www.sedgeochem.uni-bremen.de/luer%20connector.html (a fact; no text or geometry copied). Bottle neck inside about 21–22 mm: Stage 1 design value for a 28 mm PCO 1881 / 1810 fizzy-drink neck; **not verified** (no public drawing found); the design keeps 3 mm of room over the 21 mm assumed and the test fit checks it.
- **First-layer chamfers:** 0.4 mm on the bed-face outer edge and on the hole's bed-face edge (the hole is a bed-face bore). 0.6 mm on the stem tip.

## Assembly geometry (for the booklet; checked in `assembly_checks()`)
1. **Diver, upright as it floats** (z from the bottom face): solid bottom 0–26 mm with the Ø6 hole through it; air space Ø13 from 26 to 49.3 mm, then a 40° cone roof to its 1.2 mm flat at 56.3 mm (inside the stem base); outer shoulder 50.5–56 mm; stem Ø7 56–74 mm. Dots (1, 2 or 3, Ø4, 0.8 deep) at 8 mm on the +X side.
2. **Rings:** 5 grooves, centred 3, 6, 9, 12 and 15 mm below the tip (71, 68, 65, 62, 59 mm), 0.6 deep, 1.3 mm wide. "n rings showing" = the waterline in the middle between ring n and ring n + 1: 69.5, 66.5, 63.5, 60.5 mm for 1–4 rings.
3. **Air** (`oracle.json`, from the CAD volume 10.03 ml and PLA 1.24 g/cm³): 2.43 ml makes a diver just neutral under water; 2.59 / 2.70 / 2.81 ml show 1 / 2 / 3 rings; each ring is about 0.11 ml. "Push in about 2 ml" (`air_start` 2, rounded down) then small pushes.
4. **The air space holds 3.44 ml** above the solid bottom. Try it 1's 5 ml fills it and the rest bubbles out of the hole: the diver floats high with the whole stem and about 4 mm of the body out (`big_bubble_body_out_mm` 3.8) and would need about 42 kPa to dive, more than any hand squeeze in the model (≤ 30 kPa).
5. **Floats upright (asserted):** the diver is tilted 5°, 10° and 20°, the bubble moved to the top of the tilted air space and the waterline found again on the CAD solids; the righting arm is positive in every state the booklet shows: neutral under water 0.28 / 0.55 / 1.08 mm, 1 ring 0.24 / 0.47 / 0.92, 3 rings 0.18 / 0.36 / 0.71, 4 rings 0.16 / 0.32 / 0.62, air space full 0.08 / 0.17 / 0.33 mm. This is why the solid bottom is 26 mm (14 mm in the Stage 1 design: a full air space then floated on its side).
6. **Bottle:** the body (18 mm) passes the neck (≥ 21 mm) one diver at a time; the jug's 10 cm of water covers the 74 mm diver with room to sink.

What the model then gives (`oracle.json`, `experiments/FL-3/model.py`, model estimate): squeeze to dive about 6.7, 11.2 and 15.6 kPa for 1, 2 and 3 rings (first dive: diver 3, then 2, then 1); a 1-ring diver on the bottom of a 27 cm column has about 4.1 kPa to spare and comes back up; a gentle 5 kPa squeeze lowers a 3-ring diver by about 1.2 rings (`rings_drop` 1); a diver full of water pulls down about 2.4 g and sinks.

## Print quantities per file
| file | print | when |
|---|---|---|
| `diver_1` | 1 | always |
| `diver_2` | 1 | always |
| `diver_3` | 1 | always |

No fit variants (no S / M / L). The print pack `dist/print/FL-3/` has the three divers as one plate in `bed_220mm/` and one plate in `bed_180mm/`, plus `single_parts/` for a reprint.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, with the changes above (wall loops 5, infill 100 %, shells ≥ 10, seam at the back, brim 5 mm):
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print yet)
- A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

**One colour only?** The rings and dots are cut 0.6 and 0.8 mm deep; in one colour they read by shadow only. The evening before, run a marker over the rings and into the dots and wipe the surface, so the cut marks stay dark.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-420): no geometry, text or images copied. No letters or numbers on the parts (dots and rings only). Outside facts: the syringe tip size (source above); the bottle-neck size is a Stage 1 design value, not from a source.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, standing on its bottom with a 5 mm brim, fits the full 180 × 180 × 180 mm printable area (no edge margin; each diver with its brim is 28.2 × 28.2 × 74 mm). Plate layout: `out/bed_180mm/` (written by `tools/a1mini.py --brim diver_1,diver_2,diver_3`), and in the print pack `dist/print/FL-3/bed_180mm/`. Not sliced.

## Needs a human
- **Slicer run:** slice the plate (A1, Generic PLA @BBL A1, wall loops 5, infill 100 %, brim 5 mm) and record grams and hours; 37.3 g and 1.2 h are model estimates.
- **Bench run (fx-FL-3-4, K r4 #3; not done here: nothing can be printed in this pass). Needs a human.** The fit, the float and the dive in the booklet and in spec §6/§13 are model results, not yet bench-tested. With three printed divers, in a named 1.5 L fizzy-drink bottle filled by the booklet's rule (nearly full; with the divers in, add or pour out until they float side by side, not touching; cap tight), record: (1) slicer grams and hours for the plate; (2) the air in ml that gives 1, 2 and 3 rings at rest in the jug; (3) for each diver, the rings showing at rest and under a gentle squeeze; (4) the race order in three runs; (5) whether the 1-ring diver rises from the bottom when let go; (6) how many step-19/20 cycles and how many minutes it took to set the three divers. Then update p8 What to expect and the p2 "about 10 min" from these numbers. No measurement is invented here.
- **Bench test of the result:** set three divers to 3, 2 and 1 rings in the jug; in a capped 1.5 L fizzy-drink bottle filled by the booklet rule above, squeeze slowly and record the order (model: 1 ring first) and whether a 6–8 child's squeeze sends the 3-ring diver down (model: about 16 kPa, not certain). Check that each diver floats upright with 1–4 rings showing and with a full air space (model: yes, asserted on the CAD), and that a 1-ring diver comes back up from the bottom. Check that the three divers float apart at the fill line (not crowded or held under one another in the shoulder).
- **Neutral air and density:** a real 100 % print may be a little lighter than 1.24 g/cm³; the neutral air (model 2.4 ml) changes with it, which is why the booklet says "about 2 ml" and then small pushes.
- **2-minute test fit (adult, right after printing, so a reprint is done before session day):** drop each diver, stem first, into the empty bottle and shake it out again through the neck. It goes in and comes out → keep it. It sticks → the bottle's neck is narrower than 21 mm: use another fizzy-drink bottle.
- **Leak test (right after printing, 2 min plus 10 minutes of waiting):** as above; a diver that loses rings is reprinted with the changes above.
- **Bottle-neck size:** measure the inside of the necks of a few 1.5 L fizzy-drink bottles (the design assumes at least 21 mm).
