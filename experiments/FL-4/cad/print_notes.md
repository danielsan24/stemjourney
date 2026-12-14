# FL-4 Lift with Water: print notes (version 5, stage 2A s2a-r5-FL-4, 2026-12-03)

The parametric source is `fl_4.py` (build123d). Every fit, clearance, wall and travel is a named constant at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `features.json` (named points), `assembly_poses.json` (where the box and syringe sit), `oracle.json`, `assembly_checks.json` (asserted values). Parts: stand (default M; variants S and L) and box. No gears, no pins.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand M (default: rails, holder with two springy fingers, box channel with lips and gate, top bar, tube clip; letter M) | 1 | `out/stand` | 168 × 100 × 167.6 | PLA | base on the bed, tower upright | 0.20 mm | stock (15 %) | 56.7 | 1.59 |
| stand S (thin barrel: Week 1 syringe number 17.2 or smaller; letter S) | 0 | `out/stand_S` | 168 × 100 × 167.6 | PLA | base on the bed, tower upright | 0.20 mm | stock (15 %) | 56.4 | 1.58 |
| stand L (barrel does not click in: number 18.2 or larger, or no number and the barrel will not click into M; letter L) | 0 | `out/stand_L` | 168 × 100 × 167.6 | PLA | base on the bed, tower upright | 0.20 mm | stock (15 %) | 56.9 | 1.59 |
| box (pocket underneath) | 1 | `out/box` | 40 × 34 × 13.0 | PLA | top face on the bed, pocket up | 0.20 mm | stock (15 %) | 7.8 | 0.22 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **64.5 g** (hard cap 90; design ≤ 72) | **1.96 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Per-part hours:** this table gives each part's hours on a shared plate (`check_mesh.json` `est_hours` minus its 0.10 h single-part overhead: stand 1.69 − 0.10 = 1.59, box 0.32 − 0.10 = 0.22); the total adds 0.15 h per plate (1.59 + 0.22 + 0.15 = 1.96 h), as `tools/cad_check.py` does. A part printed alone from `single_parts/` takes its `check_mesh.json` figure.
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). One plate on a 220 mm bed (stand M + box). Print tier: **light (0 points)**, 10.4 % under the 72 g target (`check_mesh.json`).
- Heavier than the stage-1 plan (52 g / 1.8 h): the tower is 167.6 mm tall so the box can reach line 8 above a 98 mm holder, and the jug's rails are 168 mm long. Lightening already in the part: pointed windows in both side walls and the back wall, two windows in the back of the holder, one cross bar only, holes in the tower's foot plate, 1.8 mm walls.

## Mesh checks (`check_mesh.json`)
- Every part is watertight, one body, no supports, no brim, no `--minwall` override (5th-percentile wall 1.8 mm on the stand, 4.0 mm on the box). Every slope is 43.6° from vertical (window tops, the foot of each lip, the roof of the tube clip's seat).
- **Short flat overhangs:** the two top-bar ledges stand 2.0 mm in from the side walls with a flat underside (the tool reports them as 2.0 mm bridges); the ribs' undersides are 1.0 mm. No other bridge.
- **Size:** the stand is the longest and tallest part (168 × 100 × 167.6 mm): it fits the 170 mm envelope and the A1 mini's 180 mm with 6 mm to spare. **A1 mini: native fit.** Every part is 30 mm or more; no small parts.
- The tower stands 167.6 mm tall on a 168 × 100 mm base (rails, foot plate, end bar): no brim is asked for; whether a tall tower prints without wobble at speed needs a slicer and a print.

## Fits (one row per fit in the source)
Clearances are diametral unless the row says otherwise. ±0.15 mm is applied to the printed side.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| lift syringe barrel in the holder (not printed) | free (the Week 1 ladder number is the free hole on this printer) | `BORE`, `LADDER`, `FREE_MIN`, `FREE_MAX` | bore = ladder number: S 17.2 (number 17.2 or smaller), M 17.7, L 18.2 (18.2 or larger). A number N means a barrel of N − 0.85 to N − 0.35: S 15.96–16.85, M 16.85–17.35, L 17.35–17.85. Bore minus barrel: M and L 0.35–0.85, S 0.35–1.24 | the printer's own error is inside the ladder number; ±0.15 print-to-print: 0.20–1.00 (M, L), 0.20–1.39 (S) | S / M / L stands; one strip of paper once round the barrel (about 0.2 mm off the diameter) takes up the loose end of each range |
| barrel past the ribs (snap) | snap, two springy fingers | `SNAP`, `RIB_Y`, `RIB_H`, `FING_L`, `SLIT` | mouth = bore − 2.0 (S 15.2, M 15.7, L 16.2); overlap on the smallest barrel 0.76–1.0 | overlap 0.61 at +0.15; spread 0.83 per finger for the largest at −0.15 | S / M / L |
| wings on the holder's top (not printed) | rest, no clearance | `SHELF_Z`, `WING_T_MAX`, `WING_SPAN` | wings 25–36 across, up to 3.0 thick: **not verified**; they pass between the side walls (41.0) and under the lips (1.0 above the thickest wing) | not a clearance | none |
| box in its channel | free, per side (1.0 diametral, wider than the free class on purpose) | `SIDE_CLR`, `BOX_W`, `BOX_D` | 0.50 to each side wall and to the back wall. Why 1.0 and not 0.35–0.50: the box rides on a plunger that is not guided by the stand; the rod wanders up to about 0.5 mm in its barrel and the barrel up to 0.4 mm in the holder (M), and a box that touches a wall would hang and give a false reading | 0.425 / 0.575 | none needed: the clearance takes ±0.15 and the plunger's wander; if the box rubs, the help row lifts it out and puts it back narrow end in front; if it still rubs, reprint the box (never sand it) |
| box behind the lips | free, per side (1.0 diametral, same reason as the channel) | `LIP_CLR`, `LIP_W`, `LIP_T`, `BOX_FRONT_W` | 0.50 (x) and 0.50 (y) | 0.425 / 0.575 | none needed (as the channel row) |
| box through the gate | free (1.0: the box is put in by hand, at a slant, from the front) | `GATE_CLR` | gate 14.0 for a 13.0 box | 13.85 / 14.15 | none needed: a child tips the box in; 1.0 leaves room for the tilt and for an elephant's foot on the box's first layer |
| box pocket on the thumb rest (not printed) | free +0.35, bought +0.15, +0.1 (0.6 in all) | `POCKET_D`, `POCKET_H`, `THUMB_D_MAX` | 26.6 on up to 26: **thumb rest not verified**; the extra 0.1 lets the box sit flat when the thumb rest is a little oval or has a moulding flash | +0.45 / +0.75 | the test fit (box sits flat on the dry syringe's thumb rest); if it does not, use another 10 ml syringe |
| tube in the tube clip (not printed) | snap through the neck, located in the seat | `TUBE_NECK`, `TUBE_SEAT`, `TUBE_SEAT_H` | neck 4.2, seat 5.6 × 5.6; tube 5–6 outside: **not verified** | neck 4.05 / 4.35 (still 0.65 under a 5 mm tube) | push the tube down into the slot; a soft tube squeezes |
| top bar (box stops) | travel | `BAR_Z`, `LEDGE_W`, `STOP_ML_NOM` | the box meets the ledges at lift line 8.0 (nominal), 6.3–9.6 over the thumb-rest and bore ranges | not a clearance | none |
| jug's foot on the rails (not printed) | rest | `RAIL_OUT`, `RAIL_W` | rails 100 outer, 80 inner; a 90 mm foot rests 5 mm on each rail | not a clearance | the family check (another plastic jug) |

- **Why S / M / L:** the published 10 ml barrels run 15.96 to 17.2 mm. The Week 1 syringe ladder number is already the free hole on the family's printer (`print/fit_coupon/print_notes.md`: the smallest hole the barrel slides through without pushing), so each variant's bore equals the ladder number it is printed for: **number 17.2 or smaller: S; 17.7: M; 18.2 or larger: L** (round 1 fix A, fx-r5-FL-4-1: the version-2A rule added 0.5 on top of the free hole and so sent each number one step too loose). No number: print M (plate 1); it takes barrels 16.85 to 17.35 with a free fit and every published barrel down to 15.96 with play (up to 1.74 mm at nominal, `assembly_checks.json`): a thin barrel wobbles, so the paper strip, then S. L is for a barrel that does not click into M.
- **Sources:** the barrel range (15.96 mm and 17.2 mm) is from the fit coupon's notes, rows in `research/url_ledger.csv`: https://lab.vanderbilt.edu/wp-content/uploads/sites/59/2025/08/Syringe-Diameters.pdf (15.96) and https://pmc.ncbi.nlm.nih.gov/articles/PMC6687218/table/db_ds_table-wrap1_reqid_ (17.2). No new outside number is used. **Not sourced, not measured:** wings (`WING_T_MAX` 3.0, `WING_SPAN` 25–36), thumb rest (`THUMB_H` 10–20, `THUMB_D_MAX` 26), barrel length (68–82 mm from wings to tip end), tip-to-line-0 (12 mm); one search for a maker's drawing of a 10 ml syringe's flange and thumb rest (2026-12-04, fx-r5-FL-4-1) found none. Each of them has a family check in the 3-minute test fit on page 2 (wings rest on the holder's top, the box sits flat and moves freely on the dry syringe's thumb rest) and a recovery (another 10 ml syringe). **Tube outside diameter** (`TUBE_OD` 5–6): not a source but a requirement: the Needed row on page 2 and spec §8 ask for aquarium air tube, 4 mm inside and 6 mm outside (build run 8, Q-053 (a)); the clip holds 5 to 6 mm outside (a 6 mm tube is squeezed 0.4 mm in the 5.6 mm seat). **Needs a human:** measure two common 10 ml syringes (wing span and thickness, thumb rest diameter and height) and one 4 × 6 mm aquarium air tube.

## Assembly geometry (for the booklet; checked in `assembly_checks()`)
1. **Holder:** a U open at the front, top at 98 mm. Push the lift syringe (plunger right in, tube already on its tip) straight back into it from the front, wings level, lines to the front: the barrel clicks past the two ribs (each finger opens up to 0.8 mm, about 1.6 N, strain 0.32 % across the layers). The wings rest on the holder's top. To take it out, pull it straight forward (the 45° ribs open the fingers again).
2. **Tube:** from the tip (16 to 30 mm above the table) it runs forward through the open front and is pressed down into the **tube clip** (centre x 59, y −34, seat 5.8 mm above the table), so a pull on the tube does not reach the syringe. Lift it straight up to free it.
3. **Box:** goes in from the front through the **gate** (between the lips' top at 151.1 mm and the top bar at 165.1 mm), then slides down the channel until its pocket sits on the thumb rest. At line 0 its underside is 104–114 mm above the table.
4. **Lips:** from 102 mm to 151.1 mm they keep the box in: at every line from 0 to 5.5, for both thumb-rest heights and both bores, the box moved 1 mm forward meets them (checked on the solids).
5. **Top bar:** two ledges along the top of the side walls; the box's top meets their flat undersides at lift line 8.0 (nominal; 6.3 to 9.6 over the ranges), so the reading at line 5 is never blocked and the seal stays in its barrel.
6. **Lines 0 to 6** are 28 to 78 mm above the table (shortest and longest barrel, both bores); a sight line from in front of the stand reaches the barrel's front at every line without touching the stand.
7. **No two parts meet:** barrel (smallest and largest of each variant, shortest and longest), wings, box (lines 0 to the top bar) and tube, each checked against the stand on the solids (< 1 mm³).

## Strength (hand formulas, not a simulation or a test)
- Over-push: a 30 N palm on the thin syringe against the top bar gives about 250 kPa, about 45 N on the lift plunger (model). The box presses 1.5 mm of each ledge over 29 mm (about 0.5 MPa); each 2.0 × 2.5 mm ledge bends at about 0.8 MPa; the side walls carry it in tension (about 0.3 MPa). The wings put the same 45 N on the holder's top (about 0.5 MPa).

## Tipping (hand statics on the solid's centre and estimated grams; model estimate, not bench-tested)
A steady sideways push at the box's top (at its highest at line 5, 157.3 mm; and at the top bar, 165.1 mm), with stand 56.7 g, box 7.8 g, lift syringe 8 g and its 5 g of water:
- **With the jug at 500 ml on the rails** (jug 80 to 150 g, assumed): at least **1.94 N** (towards the back, box at the top bar); 2.0 to 2.3 N towards the front or back at line 5; 2.6 to 4.6 N along the rails.
- **Without the jug:** about **0.2 N**. This is why the booklet says: push only when the jug stands on both rails.
- Left out: the hand syringe and tube, a jerk or a knock, table friction, a jug off centre.

## Print quantities per file
Plate 1 (220 mm bed, also the A1 mini): `stand` ×1 and `box` ×1. `stand_S` and `stand_L`: none, unless the Week 1 number or the test fit asks. Files: in `out/`, `stand_S.3mf` / `stand_L.3mf` (single parts), `out/bed_180mm/variants.3mf` (stand_L) and `out/bed_180mm/variants_2.3mf` (stand_S); in the print pack `dist/print/FL-4/`, `bed_220mm/fit_variants.3mf` (stand_L and stand_S on one plate), `bed_180mm/fit_variants.3mf` (stand_L) and `bed_180mm/fit_variants_2.3mf` (stand_S), and `single_parts/stand_S.3mf`, `single_parts/stand_L.3mf`. A reprint of stand S or L is about 56 g and 1.7 h.

## Printer compatibility
Standard PLA profile, 0.4 mm nozzle, 0.20 mm layers, on all four reference printers in `print/compatibility.md`. No supports, no brim. A1 mini: native fit.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-006): no geometry, text or images copied. No outside numbers other than the barrel range already sourced in the fit coupon (`print/fit_coupon/print_notes.md`; URLs in the Sources line above and in `research/url_ledger.csv`).

## Needs a human
- A bench test of the tube's bend under the holder (round 2, judge K): with stand S, M and L and the shortest 10 ml barrel (16 mm clearance under the holder), a 4 × 6 mm aquarium air tube on the lift's tip and pressed into the clip must not kink flat; the booklet checks it in the test fit (page 3) and page 10 has the recovery row ("Very hard to push, and the box hardly rises?").
- A slicer run (grams, hours, the 2.0 mm ledges and the 167.6 mm tower). When it runs (Q-004), record whether the 167.6 mm tower on 1.8 mm windowed walls needs a lower outer-wall speed or a brim on the A1 mini and other bed-slingers, and write it in the Printer compatibility line.
- A bench test: the barrel clicks in and out of the holder (S/M/L), and a click-in/out cycle test of the springy fingers (vertical cantilevers printed upright, bending across the layers; strain 0.32 % by hand formula): 50 cycles, record any whitening or crack here; the box slides freely and stops at the top bar; the tube stays in the clip; the tipping push with a real jug.
- The 2-minute adult test fit right after printing: syringe into the slot (clicks in, no wobble), box through the gate and down the channel, tube into the clip, the jug's foot on both rails.
