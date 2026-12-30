# A1 mini: verification, fit table and plate layouts (HUMAN_DIRECTIVES 15)

Date: 2026-11-26. Brand names are factual compatibility references only. **Nothing here was sliced or printed:** no slicer is installed in this environment (QUESTIONS Q-004). Every hour below is the project's volume model (`tools/check_mesh.py`), not a slicer estimate.

## 1. What was verified, and where
All pages read on 2026-11-26 in the in-app browser (plain fetching returns 403/402 on the vendor site and wiki; HUMAN_DIRECTIVES 4). Logged in `research/url_ledger.csv`.

| fact | figure | source |
|---|---|---|
| build volume | 180 × 180 × 180 mm | https://bambulab.com/en/a1-mini/tech-specs ("Build Volume: 180mm*180mm*180mm") |
| printable area in the vendor slicer's printer profile | x 0–180, y 0–180; printable height 180 mm | `resources/profiles/BBL/machine/Bambu Lab A1 mini 0.4 nozzle.json` in the vendor's slicer repository (raw.githubusercontent.com/bambulab/BambuStudio) |
| excluded bed area | **none** (`bed_exclude_area: []`; the A1 mini overrides the parent profile's 28 × 28 mm corner exclusion, which belongs to the 256 mm machines) | same file; parent `fdm_bbl_3dp_001_common.json` |
| purge / prime line | runs at y = −4 and y = −2.5 mm, x 68–115: in front of the printable area, not on it | `Bambu Lab A1 mini 0.4 nozzle template machine_start_gcode.json` |
| nozzle wipe | wiper strip on the heatbed, wiped at x ≤ 0 and at the back edge before the print starts; nothing is printed there | same start G-code; wiki https://wiki.bambulab.com/en/a1-mini/manual/intro-a1-mini ("Heatbed nozzle wiper and Purge wiper") |
| clips | none: flexible plate held by magnets | wiki intro page above |
| nozzle-clumping detection corner | x 156–180, y 152–180 (`head_wrap_detect_zone`). Not an exclusion; our layouts keep it empty so the detection is not disturbed | printer profile above |
| brim | default 5 mm wide, 0.1 mm gap to the part; skirt off. The A1 mini 0.20 mm process (`0.20mm Standard @BBL A1M`) does not override it | `process/fdm_process_common.json`, `process/0.20mm Standard @BBL A1M.json` |

The figures are kept once, as the constant `A1MINI` in `tools/a1mini.py`. `tools/cad_check.py` and `tools/precheck.py` read them from there.

**Fit rule (HUMAN_DIRECTIVES 15 and 18, 2026-11-26).** A part fits if its footprint in its print orientation, plus 2 × 5.1 mm when its print notes ask for a brim, is ≤ 180 × 180 mm (it may turn 90° on the bed, never tip over), and its height is ≤ 180 mm. **On the A1 mini the whole 180 mm is used: the plate layouts have no edge margin** (human: "at 180mm we really use all of it"); parts keep 6 mm between them, and the detection corner is left empty when the parts allow. **If any part does not fit, the episode ships a separate A1 mini version, never scaled meshes (HUMAN_DIRECTIVES 18, 2026-11-26):** "An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print." `tools/cad_check.py` builds it through the CAD module's `a1mini_build()` into `cad/out/a1mini/parts/` and checks every fit in the module's `A1MINI_FITS` (± 0.01 mm); spec line `A1 mini: separate version, fits kept` followed by the parts that differ. **A smaller bed needing more plates and more print time is accepted;** the caps apply to the reference estimate.

**Brims asked for in the print notes.** Only MS-1's pans ("if the bail top wobbles on your machine, add the slicer's default brim"); it is counted in the check below, although it is optional. Every other part and the fit coupon print without a brim or skirt.

## 2. Fit table: every part of the five built episodes and the fit coupon
Bounding boxes are measured on the exported STL in its print orientation (`cad/print_notes.md`). Room per side = (180 − footprint) / 2 (the A1 mini uses the full bed). Parts with qty 0 are the S/L/easy variants, printed only if the fit test asks for them.

| episode | part | qty | bbox x × y × z (mm, print orientation) | brim | footprint on the bed (mm) | fits | margin per side x / y (mm) | headroom z (mm) |
|---|---|---|---|---|---|---|---|---|
| MS-1 | beam | 1 | 160.0 × 95.0 × 8.8 | – | 160.0 × 95.0 | yes | 10.0 / 42.5 | 171.2 |
| MS-1 | block | 8 | 31.0 × 31.0 × 4.0 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 176.0 |
| MS-1 | lid | 1 | 30.4 × 30.4 × 1.2 | – | 30.4 × 30.4 | yes | 74.8 / 74.8 | 178.8 |
| MS-1 | lid_S | 0 | 30.2 × 30.2 × 1.2 | – | 30.2 × 30.2 | yes | 74.9 / 74.9 | 178.8 |
| MS-1 | pan | 2 | 51.9 × 56.8 × 118.0 | 5 mm | 62.1 × 67.0 | yes | 58.9 / 56.5 | 62.0 |
| MS-1 | pin_L | 0 | 40.0 × 12.0 × 7.8 | – | 40.0 × 12.0 | yes | 70.0 / 84.0 | 172.2 |
| MS-1 | pin_M | 1 | 40.0 × 12.0 × 7.8 | – | 40.0 × 12.0 | yes | 70.0 / 84.0 | 172.2 |
| MS-1 | pin_S | 0 | 40.0 × 12.0 × 7.8 | – | 40.0 × 12.0 | yes | 70.0 / 84.0 | 172.2 |
| MS-1 | rider | 2 | 8.6 × 23.6 × 30.0 | – | 8.6 × 23.6 | yes | 85.7 / 78.2 | 150.0 |
| MS-1 | stand_column | 1 | 100.0 × 150.0 × 10.0 | – | 100.0 × 150.0 | yes | 40.0 / 15.0 | 170.0 |
| MS-1 | stand_foot | 1 | 100.0 × 32.0 × 3.0 | – | 100.0 × 32.0 | yes | 40.0 / 74.0 | 177.0 |
| MC-1 | board | 1 | 150.0 × 110.0 × 22.0 | – | 150.0 × 110.0 | yes | 15.0 / 35.0 | 158.0 |
| MC-1 | crank | 1 | 12.0 × 12.0 × 31.5 | – | 12.0 × 12.0 | yes | 84.0 / 84.0 | 148.5 |
| MC-1 | crank_L | 0 | 12.0 × 12.0 × 31.5 | – | 12.0 × 12.0 | yes | 84.0 / 84.0 | 148.5 |
| MC-1 | gear15 | 1 | 33.0 × 33.1 × 6.0 | – | 33.0 × 33.1 | yes | 73.5 / 73.4 | 174.0 |
| MC-1 | gear15_easy | 0 | 33.0 × 33.1 × 6.0 | – | 33.0 × 33.1 | yes | 73.5 / 73.4 | 174.0 |
| MC-1 | gear30 | 1 | 63.2 × 63.0 × 6.0 | – | 63.2 × 63.0 | yes | 58.4 / 58.5 | 174.0 |
| MC-1 | gear30_easy | 0 | 63.2 × 63.0 × 6.0 | – | 63.2 × 63.0 | yes | 58.4 / 58.5 | 174.0 |
| MC-1 | gear45 | 1 | 93.1 × 93.2 × 6.0 | – | 93.1 × 93.2 | yes | 43.4 / 43.4 | 174.0 |
| MC-1 | pin_L | 0 | 30.0 × 12.0 × 8.6 | – | 30.0 × 12.0 | yes | 75.0 / 84.0 | 171.4 |
| MC-1 | pin_M | 3 | 30.0 × 12.0 × 8.6 | – | 30.0 × 12.0 | yes | 75.0 / 84.0 | 171.4 |
| MC-1 | pin_S | 0 | 30.0 × 12.0 × 8.6 | – | 30.0 × 12.0 | yes | 75.0 / 84.0 | 171.4 |
| MC-2 | base | 1 | 109.8 × 80.0 × 9.0 | – | 109.8 × 80.0 | yes | 35.1 / 50.0 | 171.0 |
| MC-2 | bridge | 1 | 66.0 × 24.0 × 18.0 | – | 66.0 × 24.0 | yes | 57.0 / 78.0 | 162.0 |
| MC-2 | bushing_L | 0 | 31.0 × 31.0 × 8.0 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 172.0 |
| MC-2 | bushing_M | 2 | 31.0 × 31.0 × 8.0 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 172.0 |
| MC-2 | bushing_S | 0 | 31.0 × 31.0 × 8.0 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 172.0 |
| MC-2 | cam_egg | 1 | 45.0 × 35.0 × 6.0 | – | 45.0 × 35.0 | yes | 67.5 / 72.5 | 174.0 |
| MC-2 | cam_round | 1 | 44.0 × 44.0 × 6.0 | – | 44.0 × 44.0 | yes | 68.0 / 68.0 | 174.0 |
| MC-2 | cam_snail | 1 | 50.3 × 42.3 × 6.0 | – | 50.3 × 42.3 | yes | 64.9 / 68.8 | 174.0 |
| MC-2 | crank_disc | 1 | 60.0 × 60.0 × 10.0 | – | 60.0 × 60.0 | yes | 60.0 / 60.0 | 170.0 |
| MC-2 | follower_L | 0 | 72.0 × 16.0 × 18.1 | – | 72.0 × 16.0 | yes | 54.0 / 82.0 | 161.8 |
| MC-2 | follower_M | 1 | 72.0 × 16.0 × 18.0 | – | 72.0 × 16.0 | yes | 54.0 / 82.0 | 162.0 |
| MC-2 | follower_S | 0 | 72.0 × 16.0 × 17.9 | – | 72.0 × 16.0 | yes | 54.0 / 82.0 | 162.2 |
| MC-2 | shaft_L | 0 | 77.6 × 20.0 × 16.0 | – | 77.6 × 20.0 | yes | 51.2 / 80.0 | 164.0 |
| MC-2 | shaft_M | 1 | 77.6 × 20.0 × 16.0 | – | 77.6 × 20.0 | yes | 51.2 / 80.0 | 164.0 |
| MC-2 | shaft_S | 0 | 77.6 × 20.0 × 16.0 | – | 77.6 × 20.0 | yes | 51.2 / 80.0 | 164.0 |
| MC-2 | side_plate | 2 | 70.0 × 83.6 × 4.0 | – | 70.0 × 83.6 | yes | 55.0 / 48.2 | 176.0 |
| MA-1 | gate | 1 | 96.0 × 66.0 × 5.0 | – | 96.0 × 66.0 | yes | 42.0 / 57.0 | 175.0 |
| MA-1 | insert_L | 1 | 31.0 × 31.0 × 12.8 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 167.2 |
| MA-1 | insert_M | 1 | 31.0 × 31.0 × 12.8 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 167.2 |
| MA-1 | insert_S | 1 | 31.0 × 31.0 × 12.8 | – | 31.0 × 31.0 | yes | 74.5 / 74.5 | 167.2 |
| MA-1 | roller_round | 3 | 40.0 × 40.0 × 32.0 | – | 40.0 × 40.0 | yes | 70.0 / 70.0 | 148.0 |
| MA-1 | roller_tri | 3 | 40.0 × 40.0 × 32.0 | – | 40.0 × 40.0 | yes | 70.0 / 70.0 | 148.0 |
| MC-3 | block | 2 | 103.5 × 19.0 × 14.0 | – | 103.5 × 19.0 | yes | 38.2 / 80.5 | 166.0 |
| MC-3 | bottle_hook_L | 0 | 44.0 × 38.7 × 75.4 | – | 44.0 × 38.7 | yes | 68.0 / 70.6 | 104.6 |
| MC-3 | bottle_hook_M | 1 | 44.0 × 38.9 × 75.4 | – | 44.0 × 38.9 | yes | 68.0 / 70.6 | 104.6 |
| MC-3 | bottle_hook_S | 0 | 44.0 × 39.0 × 75.4 | – | 44.0 × 39.0 | yes | 68.0 / 70.5 | 104.6 |
| MC-3 | gauge_body | 1 | 165.0 × 22.6 × 14.0 | – | 165.0 × 22.6 | yes | 7.5 / 78.7 | 166.0 |
| MC-3 | gauge_slider | 1 | 32.0 × 7.0 × 13.8 | – | 32.0 × 7.0 | yes | 74.0 / 86.5 | 166.2 |
| MC-3 | gauge_slider_S | 0 | 32.0 × 6.8 × 13.7 | – | 32.0 × 6.8 | yes | 74.0 / 86.6 | 166.3 |
| MC-3 | string_hook | 1 | 22.0 × 44.0 × 4.0 | – | 22.0 × 44.0 | yes | 79.0 / 68.0 | 176.0 |
| MC-3 | wheel | 2 | 50.0 × 50.0 × 6.7 | – | 50.0 × 50.0 | yes | 65.0 / 65.0 | 173.3 |
| fit coupon | coupon_marble | 1 | 159.0 × 30.0 × 4.0 | – | 159.0 × 30.0 | yes | 10.5 / 75.0 | 176.0 |
| fit coupon | coupon_straw | 1 | 110.0 × 30.0 × 4.0 | – | 110.0 × 30.0 | yes | 35.0 / 75.0 | 176.0 |
| fit coupon | coupon_syringe | 1 | 166.0 × 30.0 × 4.0 | – | 166.0 × 30.0 | yes | 7.0 / 75.0 | 176.0 |

**Result: every part fits.** The three tightest are the parts named in the task: the syringe ladder of the fit coupon (166 mm: 7.0 mm per side), the MC-3 gauge body (165 mm: 7.5 mm per side) and the MS-1 beam (160 mm: 10.0 mm per side). No episode needs a separate A1 mini version. The five passed episodes and the fit coupon are **A1 mini: native fit**; their specs, print notes and booklets say so (2026-11-26).

## 3. Plates per episode
Layouts by `tools/a1mini.py` (max-rects packer, bottom-left, 90° turns allowed, brim included where asked, the full 180 mm with no edge margin) in `experiments/<id>/cad/out/a1mini/` and `print/fit_coupon/out/a1mini/`: one `.3mf` per plate (one object per part, bed at z = 0, coordinates 0–180 mm), a top-view `.svg` and `plates.json`. Hours use the project's estimator (`tools/cad_check.py`: per-part volume model + 0.15 h per plate); the reference column is the old 220 × 200 mm plate estimate, which stays the figure printed in the booklets.

| episode | plates on 220 × 200 (estimator) | hours (estimator) | A1 mini plates (layout) | hours on A1 mini plates | default plates | variant plate (print only if the fit test asks) |
|---|---|---|---|---|---|---|
| MS-1 | 2 | 2.3 | 3 | 2.45 | `plate_1.3mf`: beam, stand_foot, pin_M, block#1, block#2, block#3, block#4, block#5, rider#1, rider#2; `plate_2.3mf`: stand_column, pan#1, pan#2, block#6; `plate_3.3mf`: block#7, block#8, lid | `variants.3mf`: pin_L, pin_S, lid_S |
| MC-1 | 2 | 2.2 | 2 | 2.2 | `plate_1.3mf`: board, gear30, gear15, pin_M#1, pin_M#2, pin_M#3, crank; `plate_2.3mf`: gear45 | `variants.3mf`: gear30_easy, gear15_easy, pin_L, pin_S, crank_L |
| MC-2 | 2 | 2.21 | 2 | 2.21 | `plate_1.3mf`: base, side_plate#1, side_plate#2, shaft_M, follower_M, bridge; `plate_2.3mf`: crank_disc, cam_snail, cam_egg, cam_round, bushing_M#1, bushing_M#2 | `variants.3mf`: shaft_L, shaft_S, follower_L, follower_S, bushing_L, bushing_S |
| MA-1 | 1 | 2.11 | 1 | 2.11 | `plate_1.3mf`: gate, roller_tri#1, roller_tri#2, roller_tri#3, roller_round#1, roller_round#2, roller_round#3, insert_L, insert_M, insert_S | – |
| MC-3 | 1 | 1.54 | 1 | 1.54 | `plate_1.3mf`: gauge_body, block#1, block#2, wheel#1, wheel#2, string_hook, bottle_hook_M, gauge_slider | `variants.3mf`: bottle_hook_S, bottle_hook_L, gauge_slider_S |
| fit coupon | 1 | 1.07 | 1 | 1.07 | `plate_1.3mf`: coupon_syringe, coupon_marble, coupon_straw | – |

MS-1 needs **one more plate on the A1 mini** (3 instead of 2: the beam and the stand column cannot share a 180 mm plate, even with no edge margin), so +0.15 h of plate overhead: 2.45 h instead of 2.30 h. More plates and hours on a smaller bed are accepted (HUMAN_DIRECTIVES 15). Every other episode and the coupon keep their plate count and hours.

## 4. Check output (`tools/cad_check.py`, 2026-11-26)
The A1 mini line printed by the check for each item (full output: the `a1mini` block of each `check_mesh.json`; per-part `a1mini` entries hold the footprint, margins and overshoot):

```
MS-1  A1 mini: all parts fit = True; version = native (x1); plates = 3; hours on A1 mini plates = 2.45; tightest part ('beam', 10.0)
MC-1  A1 mini: all parts fit = True; version = native (x1); plates = 2; hours on A1 mini plates = 2.2; tightest part ('board', 15.0)
MC-2  A1 mini: all parts fit = True; version = native (x1); plates = 2; hours on A1 mini plates = 2.21; tightest part ('base', 35.09)
MA-1  A1 mini: all parts fit = True; version = native (x1); plates = 1; hours on A1 mini plates = 2.11; tightest part ('gate', 42.02)
MC-3  A1 mini: all parts fit = True; version = native (x1); plates = 1; hours on A1 mini plates = 1.54; tightest part ('gauge_body', 7.5)
coupon  A1 mini: all parts fit = True; version = native (x1); plates = 1; hours on A1 mini plates = 1.07; tightest part ('coupon_syringe', 7.0)
```
All six runs exited 0 (re-run 2026-11-26 after the rule update: full 180 mm, no edge margin). The reference summaries (grams, hours, plates on the 220 × 200 plate) are unchanged from before the check was added; only an `a1mini` block was added to each `check_mesh.json` (and to the new `print/fit_coupon/check_mesh.json`). A part that does not fit natively is reported (`A1 mini: native <part> footprint 230.0 x 14.0 x 6.0 mm exceeds 180 x 180 x 180 by x 50.0 / y 0.0 / z 0.0 mm: building the separate version`), and the check then builds and tests the separate version (§7); a fit off its native value fails like this: `A1 mini version: fit 'skewer_hole' is 4.930 mm (measured) but its native value is 6.300 mm (meets bought: bamboo skewer)`. Re-run on 2026-11-26 after the rule change (HUMAN_DIRECTIVES 18): the six outputs above, the `check_mesh.json` files and the plate layouts are unchanged (plate 3MFs differ only in their random object UUIDs and were kept as committed).

## 5. Prepared episodes (spec, no CAD) whose stated sizes the A1 mini would break
Read from every `experiments/<id>/spec.md` (every Core id after batch 1 and every Optional id) for printed parts over 165 mm and for plate assumptions:

| episode | part as stated in the spec | A1 mini | note |
|---|---|---|---|
| AC-3 | ~~cleat strips ×2, 230 × 14 × 3 mm~~ → **cleat strips ×4, 115 × 14 × 3 mm** (redesigned 2026-11-26: two half-strips per skewer, tongue and notch, cleat spacing kept) | **native fit (planned)** | closed 2026-11-26 (HUMAN_DIRECTIVES 18): every part ≤ 170 mm natively, so no separate version is needed; was "scaled ×0.782" (Q-020, superseded) |
| BI-3 | ~~bottle tray with tube clips, 230 × 80 × 20 mm~~ → **three linked tray sections, 78 × 80 × 20 mm each** (redesigned 2026-11-26: one socket, label and tube clip per section, tongue and notch, socket spacing kept) | **native fit (planned)** | closed 2026-11-26 (HUMAN_DIRECTIVES 18): every part ≤ 170 mm natively; was "scaled ×0.782" (Q-020, superseded) |
| AC-1, AC-3 (side stands 170 × 100), MC+2 (as built: bar 163.4 × 25.8, board 130 × 114), FL+2 (as built: frame 140 × 115), MA+2 (as built: long arm 149 × 16) | parts at the 170 mm envelope limit | fits, 5 mm per side; a 5 mm brim would leave −0.1 mm | print without a brim; if a brim were needed, the part would be redesigned to fit natively or the episode would need a separate version with every fit kept (HUMAN_DIRECTIVES 18), never a scaled one |
| DY-5 | wing panels 165 × 80 mm (LW-PLA) | fits, 7.5 mm per side; a 5 mm brim leaves 2.4 mm | fits even with a brim |
| all prepared specs | plate counts in §7 were planned for a 220 × 200 mm plate | may need one more plate (+0.15 h) | recomputed by `cad_check.py` when the CAD exists |

## 6. What a human must still check in a slicer
1. Import each `cad/out/a1mini/plate_N.3mf` into the vendor slicer with the `Bambu Lab A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process; check that the slicer keeps the positions (some slicers re-centre or re-arrange an imported 3MF) and that no object is flagged outside the plate.
2. Slice each plate and compare time and grams with the table in §3 (Q-004). The A1 mini prints at bed-slinger speeds similar to the A1; the estimate does not model speed differences.
3. MS-1 pans (118 mm tall, upright, on a bed-slinger): check that the bail top does not wobble; if it does, turn on the default brim (it fits, §2). Keep the bail plane parallel to the Y travel as the print notes say: the layout keeps the CAD orientation of the pans (not turned).
4. Tall parts and the A1 mini's lighter Y axis: the MC-3 bottle hook (75 mm) and the MS-1 pans are the tallest; watch for wobble.
5. Print the fit coupon on an A1 mini and confirm the S/M/L choices as on any other printer.
6. The PLA stock profile for the A1 mini is **Generic PLA @BBL A1M** (verified 2026-11-26 in the vendor's profile repository, `print/compatibility.md`); confirm it appears in your slicer.

## 7. Test of the A1 mini version rule on a synthetic part (2026-11-26, HUMAN_DIRECTIVES 18)
Files: `scratch/a1mini_test/` (`synth_lib.py`, `good/synth_good.py`, `wrong/synth_wrong.py`). The part is a bar **230 × 14 × 6 mm** with a **6.3 mm hole** for a bought bamboo skewer and a slot that holds a printed 3.0 mm tab with **0.30 mm clearance**, plus the tab. Both modules offer `a1mini_build()` and the same `A1MINI_FITS`, whose `measure` functions read the hole diameter and the slot clearance from the built geometry. The good version rebuilds the bar at 180 mm from the parameters; the wrong one scales the native shapes by 180 ÷ 230 (the withdrawn rule). Command: `$P tools/cad_check.py scratch/a1mini_test/<good|wrong> '{"bar":1,"tab":1}' --a1mini-only` (`--a1mini-only`: the native 230 mm bar also breaks the 170 mm envelope, which is not what is tested here).

**Result:** the good version is 180.0 mm long, hole 6.300 mm and clearance 0.300 mm as native, exit 0. The scaled version fails with the fits' names: `skewer_hole` 4.930 mm and `tab_slot_clearance` 0.235 mm, exit 1. `tools/a1mini.py` lays out the good version (1 plate) and stops with the rule for the wrong one and for a module without the interface.

```
===== good
bar                    x1  ok=False   12.7 g  0.46 h wall p05 3.91 bbox [230.0, 14.0, 6.0] ['bounding box [230.0, 14.0, 6.0] exceeds envelope [170.0, 170.0, 170.0]']
tab                    x1  ok=True     0.6 g  0.12 h wall p05 3.0 bbox [3.0, 9.4, 20.0] []
A1 mini: native bar footprint 230.0 x 14.0 x 6.0 mm exceeds 180 x 180 x 180 by x 50.0 / y 0.0 / z 0.0 mm: building the separate version
A1 mini fit skewer_hole        native 6.300 mm; A1 mini reported 6.300, measured 6.300 mm; meets bought: bamboo skewer; ok
A1 mini fit tab_slot_clearance native 0.300 mm; A1 mini reported 0.300, measured 0.300 mm; meets printed: tab; ok
A1 mini part bar                x1  bbox [180.0, 14.0, 6.0] fits=True
A1 mini part tab                x1  bbox [3.0, 9.4, 20.0] fits=True
{… summary dict: see check_mesh.json …}
A1 mini: all parts fit = False; version = separate (fits kept); plates = 1; hours on A1 mini plates = 0.45; tightest part ('bar', -25.0)
exit 0
===== wrong
bar                    x1  ok=False   12.7 g  0.46 h wall p05 3.91 bbox [230.0, 14.0, 6.0] ['bounding box [230.0, 14.0, 6.0] exceeds envelope [170.0, 170.0, 170.0]']
tab                    x1  ok=True     0.6 g  0.12 h wall p05 3.0 bbox [3.0, 9.4, 20.0] []
A1 mini: native bar footprint 230.0 x 14.0 x 6.0 mm exceeds 180 x 180 x 180 by x 50.0 / y 0.0 / z 0.0 mm: building the separate version
A1 mini fit skewer_hole        native 6.300 mm; A1 mini measured 4.930 mm; meets bought: bamboo skewer; FAIL
A1 mini fit tab_slot_clearance native 0.300 mm; A1 mini measured 0.235 mm; meets printed: tab; FAIL
A1 mini part bar                x1  bbox [180.0, 10.957, 4.696] fits=True
A1 mini part tab                x1  bbox [2.348, 7.357, 15.652] fits=True
FAIL A1 mini version: fit 'skewer_hole' is 4.930 mm (measured) but its native value is 6.300 mm (meets bought: bamboo skewer); every fit keeps its native value (HUMAN_DIRECTIVES 18)
FAIL A1 mini version: fit 'tab_slot_clearance' is 0.235 mm (measured) but its native value is 0.300 mm (meets printed: tab); every fit keeps its native value (HUMAN_DIRECTIVES 18)
{… summary dict: see check_mesh.json …}
A1 mini: all parts fit = False; version = separate (FAILED); plates = 1; hours on A1 mini plates = 0.36; tightest part ('bar', -25.0)
exit 1
```
```
===== a1mini.py good
A1 mini: separate version, fits kept
plate_1.3mf plate bar, tab
exit 0
===== a1mini.py wrong
A1 mini: scaled meshes are no longer made. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. (human, 2026-11-26; HUMAN_DIRECTIVES 18) Offer a1mini_build() and A1MINI_FITS in the CAD module (experiments/STAGE2A_CAD_BRIEF.md §3) and run tools/cad_check.py.
exit 1
===== cad_check none
A1 mini: native bar footprint 230.0 x 14.0 x 6.0 mm exceeds 180 x 180 x 180 by x 50.0 / y 0.0 / z 0.0 mm: building the separate version
FAIL A1 mini: scratch/a1mini_test/none/synth_none.py offers no A1 mini version (needs a1mini_build(target_mm) and A1MINI_FITS; experiments/STAGE2A_CAD_BRIEF.md §3). An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. (human, 2026-11-26; HUMAN_DIRECTIVES 18)
{… summary dict …}
A1 mini: all parts fit = False; version = separate (FAILED); plates = None; hours on A1 mini plates = None; tightest part ('bar', -25.0)
exit 1
===== a1mini.py none
A1 mini: scaled meshes are no longer made. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. (human, 2026-11-26; HUMAN_DIRECTIVES 18) Offer a1mini_build() and A1MINI_FITS in the CAD module (experiments/STAGE2A_CAD_BRIEF.md §3) and run tools/cad_check.py.
exit 1

```

## 8. Printed features that meet an object we do not print (survey of all 98 specs, 2026-11-26)
Why: an A1 mini version keeps every such fit at its native value (HUMAN_DIRECTIVES 18), and `experiments/SPEC_TEMPLATE.md` §7 now asks every spec to list them. Method: four read-only agents each read about a quarter of the 98 specs in full and listed every printed feature that meets a bought or household object, with the size **as the spec names it** (no size invented: "not stated" where the spec gives none). Rows only; nothing in the specs was changed by the survey (AC-3 and BI-3 were edited in Task 1 step 5 and list their fits in §7).

**Result:** 334 rows; **91 of the 98 specs** have at least one such feature; 7 have none (CH+3, DY-4, LO-2, MA+3, MA+4, MC+2, MC-1). This is more than the "roughly 46" of the earlier text scan because the survey was inclusive: it also lists features that only rest on or touch a household object (a rim on a yoghurt pot, feet in a shoebox lid, a clamp on a table edge, marks measured against a cup). Rows with no figure ("not stated", or a ladder step without millimetres) are a to-do for each spec's CAD stage: the size must be fixed and listed in `A1MINI_FITS` before the CAD is judged.

The rows of MS+3, FL+3 and AC+5 describe the prepared specs. Their activity cards (2026-12-23) were redesigned: see each `experiments/<id>/spec.md`. All three fit the 180 mm bed.

The rows of the 37 activity cards that passed on 2026-12-29 and 2026-12-30 (listed in `experiments/OPTIONAL_TRIAGE.md`, "Built") were replaced on 2026-12-30 with the final design of each card (its `spec.md`, `cad/print_notes.md` and `cad/parts.json`). All 37 fit the 180 mm bed. The counts in the result above are those of the survey of 2026-11-26.

Known ambiguities reported by the surveyors (not resolved here): MA-2 §4 still names MC-1's old 4.5 mm crank holes (MC-1 now has 6.3 mm); MC+1 §4 still mentions a paper flag on the MC-1 15-tooth gear, which MC-1 no longer uses (settled 2026-12-30: the built MC+1 uses no part of MC-1); MS-1's row lists the week-1 fit coupon (a separate print); FL-3's divers are listed because their 18 mm width must pass a bottle neck of about 21 mm.

| experiment | printed feature | bought object | size named in the spec |
|---|---|---|---|
| MS-1 | Beam: sealed coin housing in the pointer (coin pocket, closed by the printed 30.4 mm coin lid) | two coins | coins 22–26 mm across, each ≥ 5.6 g and ≤ 2.9 mm thick; coin lid 30.4 × 30.4 × 1.2 |
| MS-1 | Pan with bail: basket that must hold the test objects | drink-bottle cap (salt cap), cork, child's own object | Ø 52, 12 mm deep; about 5 cm inside; objects ≥ 30 mm (cap ≥ 30 mm) |
| MS-1 | Pan with bail: gap between the two bail legs that the foil ball sits between | aluminium foil ball | about 4 cm across (38 mm in the CAD figures) |
| MS-1 | Fit-gauge coupon (week 1, print/fit_coupon/, not an MS-1 part) | marble, straw, 10 ml needle-free syringe | not stated |
| MC-1 | none | – | – |
| MC-2 | Follower: paper slit for the paper dancer | paper (paper dancer, about 3 × 4 cm strip) | not stated |
| MA-1 | Pencil inserts S/M/L, pencil bore (snaps into roller hub) | wooden pencil | bores 7.7 / 8.2 / 8.7 (pencils 7.0–8.5 mm across the corners; fat 10 mm pencils do not fit) |
| MC-3 | Pulley wheel: V groove | string | V groove 2.08 deep with 44° flanks; string 1–2 mm thick |
| MC-3 | Bottle hook: collar slot under the neck ring + click-in mouth + ring seat | plastic bottle neck (330–500 ml, 28 mm cap) | S/M/L slot 25.15 / 25.65 / 26.15 for the ≈ 25.0 neck (+0.15) |
| MC-3 | Stretch-gauge tube: band channel/cavity (band fully inside, end wall stop) | thin rubber band | 10.8 mm cavity; band 60–90 mm long laid flat, 1.5–3 mm wide, about 0.8 mm thick; travel 57 / 42 / 27 mm for 60 / 75 / 90 mm bands |
| MC-3 | Gauge slider: band post and string post | rubber band, string | not stated |
| MC-3 | Stretch-gauge tube: paper-scale wing | paper strip | about 3 × 15 cm |
| MC-3 | String hook: J hook tied to the string's free end | string | not stated |
| MC-3 | Pulley block: hook end on the anchor loop, string ring | string (anchor loop) | not stated |
| MA-2 | Wheel 24T, three pen holes at r = 6, 10, 15 mm | ballpoint or fine felt pen | 4.5 mm |
| MA-2 | Wheel 18T, three pen holes at r = 5, 8, 11 mm | ballpoint or fine felt pen | not stated |
| MA-2 | Ring gear, four tape tabs | tape strips | not stated |
| MA-2 | Reused MC-1 30T and 45T gears, crank holes used as pen holes | ballpoint or fine felt pen | 4.5 mm (§4, "4.5 mm crank holes") |
| FL-1 | Tornado connector (10 mm): double internal thread, one bottle neck each side | 1.5 L drinks bottle neck (common 28 mm drinks cap) | S/M/L internal thread for the common 28 mm drinks-bottle neck (nominal thread outside ≈ 27.4 mm; variants +0.3 / +0.5 / +0.7 mm) |
| FL-1 | Small-hole connector (6 mm): double internal thread, one bottle neck each side | 1.5 L drinks bottle neck (common 28 mm drinks cap) | as above (S/M/L internal thread, nominal thread outside ≈ 27.4 mm; variants +0.3 / +0.5 / +0.7 mm) |
| FL-1 | Fill-mark card: 1-litre fill height gauge | 1.5 L clear drinks bottle | not stated (card 150 × 30 × 2) |
| FL-2 | Ballast cartridges, coin bore | coins (up to 2-euro) | S/M/L bore for coins up to 25.75 mm (2-euro coin): 26.2 / 26.4 / 26.6 |
| FL-2 | Cup, lift loop | wooden spoon handle | not stated |
| FL-3 | Divers: 18 mm body to pass the bottle neck | fizzy-drink bottle 1–1.5 L (neck) | Ø 18 × 42; neck about 21 mm |
| FL-3 | Depth-scale strip: rubber-band slots | rubber bands ×2 (and bottle) | not stated |
| FL-4 | Syringe cradle, two saddles holding the barrel (cradle bore) | 10 ml needle-free syringe | S/M/L e.g. 16.4 / 16.9 / 17.4 mm; barrel outside 15.96–17.2 mm depending on brand |
| FL-4 | Syringe cradle, finger-flange slot | 10 ml needle-free syringe (finger flange) | not stated |
| FL-4 | Syringe cradle, rubber-band strap slot | rubber band | not stated |
| FL-4 | Sliding foot + pusher, face the lift syringe's plunger presses on | 10 ml needle-free syringe (plunger) | 45 × 25 × 8 (part size; no plunger fit stated) |
| FL-4 | Platform, rim for the bottle | MC-3 bottle or any 200–300 g capped bottle | 4 mm rim |
| FL-5 | Stand upright: cup-height marks L and H | cup or yoghurt pot (≤ 50 mm tall); book 20–40 mm thick raises it to H | L and H 25 and 50 mm above the fill line |
| FL-5 | Stand upright: bowl fill-line tick | bowl with ≈ 500 ml water | not stated |
| MS-2 | Orifice caps ×3, thread onto bottle neck | 0.5 L plastic bottle neck | S/M/L thread as FL-1 (+0.3 / +0.5 / +0.7 mm); tape wrap as the adjustable seal |
| MS-2 | Jug-top stand, two rim slots | jug or wide glass rim | rims 70–90 and 90–110 mm |
| MS-2 | Scale rail, paper-strip window | paper strip | not stated |
| MS-2 | Scale rail, hold on the bottle | rubber bands ×2 (and 0.5 L bottle) | not stated |
| OP-1 | Inner tube with screen frame: snap frame that clamps the paper screen at the front end | thin white printer paper | not stated |
| OP-1 | Hole plate: 10 mm window for foil | aluminium foil (3 × 3 cm) and tape | 10 mm window; foil 3 × 3 cm |
| OP-2 | Turntable, seat holding the paper disc (windows outside the drawing circle) | paper disc | Ø 75 mm (disc, §7 adult prep); turntable Ø 90 × 15 |
| OP-2 | Mirror backers ×2, smooth face that carries the foil | aluminium foil | backer 120 × 28 × 1.2; foil pieces 125 × 30 mm |
| OP-2 | Slotted end caps ×2, rim the dark paper sleeve wraps round (third side) | dark paper sleeve (held with tape) | 8 mm rim; sleeve 130 × 40 mm strip |
| OP-2 | Slotted end caps, slots (paper shim folded in if loose) | paper shim | not stated |
| AC-1 | Pipe holder: 8 blind sockets 10 mm deep (socket floor closes each straw's bottom end) | drinking straw | S/M/L sockets from the Week 1 straw ladder (location fit, one ladder step apart); drinking straw, 5–8 mm depending on brand; sockets 10 mm deep |
| AC-1 | Cutting jig: grooved channel with end stop the straw lies in for a straight cut | drinking straw | not stated (groove fits the measured straw size; tape shim) |
| AC-2 | Band board, anchor posts | rubber bands | not stated |
| AC-2 | Band board, fixed nut groove | rubber band | not stated |
| AC-2 | Band board, two box clips (slot range) | cardboard box wall | card 2–6 mm thick |
| AC-2 | Sliding bridge, top (two heights) | rubber band | not stated |
| AC-2 | Tuning pegs, band winding with click notches and stop | rubber band | not stated (stop at 1½ turns) |
| AC-3 | Side stands: two skewer holes in the head | wooden skewers (about 4 mm, ≥ 25 cm) | Ø 4.3, 50 mm apart; tape shim for thinner skewers |
| AC-3 | Cleat strips: snap onto the skewer | wooden skewers | not stated |
| AC-3 | Cleat strips: thread cleats (two-thread V) | strong thread or thin string | not stated (cleats at 34 mm spacing, V 50 mm wide) |
| AC-3 | Bobs: washer pocket between the snap halves | washers (M6–M8) | S/M/L for washers 16–22 mm outer diameter; tape shim |
| AC-3 | Bobs: thread hole | strong thread or thin string | not stated |
| OP-3 | Grating frame, two snap frames clamping the film square | diffraction-grating film (lens cut from cardboard grating glasses) | 15 × 15 mm film square; frame 30 × 30 × 4 |
| OP-3 | Phone clip, window on the eye wedge's window | phone (camera lens) | not stated |
| OP-3 | Phone clip, slots for the rubber-band strap | rubber band | not stated |
| DY-1 | Neck adapter: tapered plug pushed into the bottle mouth | 500 ml plastic bottle (28 mm-cap neck) | nominal inner neck of a 28 mm-cap bottle ≈ 21.7 mm; adapter Ø 24 × 30 |
| DY-1 | Neck adapter: straw bore through the plug | drinking straw | bore S/M/L = straw ladder #3/#4/#5 (6.00/6.75/7.50 mm + 0.15 mm compensation); any ladder number #1–#7 |
| DY-1 | Neck adapter: tape-shim groove on the taper | tape (wrap in the bottle neck) | not stated |
| DY-1 | Launcher arm: open-top cradle the bottle lies in, neck forward | 500 ml plastic bottle (smooth-sided, squeezable) | not stated (arm 150 × 60 × 40) |
| DY-1 | Rocket former: rod the paper rocket is rolled round, must slide over the straw | paper (rolled rocket) on the drinking straw | diameter = straw outer diameter + 1.0 mm; Ø 7–9 × 120; S/M/L matched to the straw ladder |
| DY-1 | Rocket former: groove marking the rocket length | paper (rocket tube, paper rectangles about 12 × 8 cm) | 8 cm rocket length |
| DY-1 | Fin jig: ring with three slots at 120° and four slots at 90° holding the rocket while fins are taped | paper rocket and card fins | not stated (ring Ø 45 × 15) |
| DY-2 | Spindle, winding groove | string (60 cm) | not stated |
| DY-2 | String starter, hole for the string end | string | not stated |
| EM-1 | Rim frame: holds the card maze floor; legs leave room for the wand underneath | card 140 × 140 mm | 146 × 146 × 27, 7 mm rim, card overlaps by 4 mm a side; legs 25 mm high |
| EM-1 | Magnet wand: closed tip cavity | neodymium disc magnet Ø 25 × 5 mm | cavity Ø 25.3 (location fit +0.15 + 0.15 compensation); 1.0 mm skin; tape-shim turn if loose |
| EM-1 | Runner puck: cup pocket + snap lid | steel washer or copper-coloured 1, 2 or 5 cent coin | pocket Ø 33 × 7 with a foam/paper shim |
| EM-1 | Sample capsules ×5: cup pocket + snap lid | paper clip, 10 cent coin, foil ball, bottle-cap disc, cork slice | pocket Ø 33 × 7 (as the runner puck); paper clip ≤ 32 mm, foil ball ≤ 25 mm, cork slice ≤ 6 mm thick |
| DY-3 | Chassis, two pairs of snap clips holding straw pieces as axle bushings | straw (four 15 mm pieces) | straw clips S/M/L = straw ladder #3/#4/#5; pieces 15 mm |
| DY-3 | Chassis, front anchor peg for the band | rubber band (motor) | not stated |
| DY-3 | Wheels ×4, split-collet hub bore | wooden skewer (cut to 110 mm) | nominal 3.0 mm skewer bore + 0.15 mm compensation; fits skewers 2.5–4 mm |
| DY-3 | Wheels ×4, hub collet clamp | small rubber band (hub clamp) | not stated |
| DY-3 | Wheels ×4, groove for the tyre | rubber band (tyre) | not stated |
| DY-3 | Hook collar, split collar clamping on the rear skewer | wooden skewer | not stated |
| DY-3 | Hook collar, hooked notch for the band | rubber band (motor) | not stated |
| DY-3 | Axle-square gauge, mark for the straw length | straw | 15 mm |
| DY-3 | Big rear wheels (Ø 76), same hub | wooden skewer | same hub (nominal 3.0 mm + 0.15 mm) |
| DY-4 | none | – | – |
| DY-5 | Wing saddle, split bore on the boom | wooden skewer (boom, 240 mm) | split bore for 2.5–4 mm skewers + tape shim |
| DY-5 | Wing saddle, joiner hold | rubber band | not stated |
| DY-5 | Nose caps ×3, skewer socket | wooden skewer | 20 mm skewer socket; split bore for 2.5–4 mm skewers + one tape-shim turn |
| DY-5 | Tail mount, clip at the boom's end | wooden skewer | not stated |
| CH-1 | Scale-card holder: slotted stand that holds the paper strip upright | paper strip (scale card) | not stated |
| CH-1 | Syringe rack: open-sided barrel slots with tape-shim lip, gripped by a rubber band | 5 ml needle-free syringes; rubber band | not stated (barrel slots S/M/L for 5 ml syringes; not on the coupon ladder) |
| BI-1 | Stage bridge, top plate sitting across the phone's top edge (width parameter, spacer feet) | smartphone | spacer feet adjust for phones 65–85 mm wide; bridge 110 × 45 × 4 |
| BI-1 | Stage bridge, notch over the selfie camera | smartphone (front camera) | not stated |
| BI-1 | Legs ×2, clip-on legs holding the bridge above the phone | smartphone | 10 mm above the phone |
| BI-1 | Sample frames ×3, window with cling film stretched across and taped | cling film (and tape) | 20 × 20 window; frame 70 × 30 × 2 |
| CH-2 | Strip clips (×5): spring clips holding a paper strip from the top, two height notches so the strip end dips into water | paper strip (kitchen roll / paper towel) | strips 20 × 120 mm; strip end dips 5 mm into water; clips 35 × 22 × 8 |
| BI-2 | Viewer frame, window | cling-film pouch with kitchen paper | 90 × 90 mm window (paper folded to 90 × 90 mm) |
| BI-2 | Back plate, presses pouch flat against the window | cling-film pouch | not stated |
| BI-3 | Collector bridge: barrel bore holding the syringe barrel upside down | 10 ml syringe barrel | S/M/L = syringe ladder #3/#4/#5 (16.2/16.7/17.2 mm, + 0.15 mm compensation) |
| BI-3 | Collector bridge: bar resting across the rim | yoghurt pot or bowl | not stated |
| BI-3 | Collector bridge: tube hook guiding the tube end under the barrel mouth | flexible tubing | not stated |
| BI-3 | Bottle tray sections: round bottle socket | 500 ml plastic bottle (base) | not stated |
| BI-3 | Bottle tray sections: open C-clip tube clips with rubber-band closure | flexible tubing; rubber band | adjustable for 4–8 mm tubing |
| BI-4 | Large bell, barbed tube socket | flexible tubing (≈ 60 cm) | barb Ø 5.0 for common 4–6 mm bore tubing, + tape shim |
| BI-4 | Small bell, barbed tube socket | flexible tubing | as above (barb Ø 5.0 for 4–6 mm bore tubing) |
| BI-4 | Ear cup, barbed tube socket | flexible tubing | as above (barb Ø 5.0 for 4–6 mm bore tubing) |
| BI-4 | Tube holder, clip keeping the tube from kinking over the shoulder | flexible tubing | not stated |
| EM-2 | Float: straight channel with grip ribs holding a straightened clip across its middle | paper clip (straightened) | not stated (clip ≈ 45 mm rod; channel width is the adjustable fit with a tape strip; float Ø 50 × 6) |
| EM-2 | Stroking guide: raised groove rail the straightened clip lies in | paper clip (straightened) | 8 mm groove rail (plate 80 × 30 × 3) |
| PL-1 | Base with paper guides, pencil holes (roller) | round pencil (≈ 7 mm) | pencil holes Ø 8.0 with a tape shim |
| PL-1 | Base, slotted guide rails | paper strip | 50 mm wide strip (50 mm paper path) |
| PL-1 | Crank handle, hub bore | round pencil | hub bore Ø 7.4 for a round pencil, tape shim if loose |
| PL-1 | Pen bob, marker bore and slit collar | felt-tip marker | fits felt-tips 8–15 mm |
| PL-1 | Pen bob, slit collar closure | rubber band | not stated |
| PL-1 | Pen bob, coin cup | coins (≈ 40–60 g) | cup Ø 45 × 30 (1.2 mm walls) |
| PL-1 | Top beam, V-hanger slider with four height notches; bob two-point hanger | string (≈ 40 cm) | not stated |
| LO-1 | Key-holder card frame: holds the paper key card | paper key card | not stated (frame 60 × 40 × 3) |
| MA-3 | Bean board, hopper gate | dried lentils (80) | 10 mm gate |
| MA-3 | Bean board, pin field and bins (8 mm-deep channel) the lentils run through | dried lentils | Ø 3 mm pins at 13 mm spacing; bins 30 mm tall; 8 mm-deep channel |
| MA-3 | Bean board, front face covered by cling film (taped on all four edges) | cling film (two layers) | 110 × 165 mm board |
| MA-3 | Bean board / lattice guard, rigid clear panel over the film | clear panel cut from a smooth 2 L plastic bottle | about 110 × 165 mm panel |
| MA-3 | Lattice guard, clips holding the bottle panel flat (tape turn if loose) | bottle panel, tape | 2 mm bars, 27 mm squares; guard 110 × 165 × 2 |
| MA-3 | Bean board, marble groove in the base edge (level check) | marble | not stated |
| MA-3 | Stand feet ×2, paper shims under a foot | paper shim | not stated |
| LO-2 | none | – | – |
| PL-2 | Stand, spare upright socket (6–8 shadow stick) | wooden skewer | not stated |
| PL-2 | Gnomon collar, split bore | wooden skewer (150 mm) | split bore for 2.5–4 mm skewers + tape shim |
| MS+1 | Stand: 100° scale arc with raised edge to tape a paper strip on | paper strip, tape | not stated |
| MS+1 | Pan with bail (reused from MS-1): holds the mystery objects | letter/envelope, pencil, cork, teaspoon, folded sock | objects ≥ 30 mm |
| MS+2 | Can, inside: the stone, then the bundle of spoons, go in under the notch | smooth stone; 3 steel spoons; string | 48 mm across for a stone up to 42 mm wide; 151.7 mm deep under the notch for spoons up to 140 mm long |
| MS+2 | Can, spout with drip nose over a pot | yoghurt pot | pots 60–100 mm across, at most 120 mm tall |
| MS+3 | Backboard: door-handle hook at the top | door handle (or cupboard knob) | hook bar 40 × 12 × 4 |
| MS+3 | Backboard: band peg | rubber band | not stated (band about 2 mm wide, 60–80 mm long) |
| MS+3 | Backboard: paper-strip slot (slides to re-zero) | paper scale strip | not stated |
| MS+3 | Pointer carrier: band hook on top | rubber band | not stated (band about 2 mm wide, 60–80 mm long) |
| MS+3 | Pointer carrier: V-notch bar underneath for the pot's string bail | string bail of a yoghurt pot (20 cm string) | 6 mm V-notch bar |
| MS+4 | Fork, spigot for the handle | thin card (160–220 g/m²) rolled into a tube and taped | spigot 20 × 14 mm; the card is rolled tight round it, so any tube fits |
| MS+5 | Gauge, string's hole | string 1–2 mm | 2.6 mm; more knots on top of each other if the string is thin |
| MS+5 | Weight, hole in its neck | string 1–2 mm | 4.0 mm; the string is tied round the plastic above the hole |
| MC+1 | Winder, string hole in the drum | string 1.0–1.5 mm | 2.4 mm; drum 24 mm across |
| MC+1 | Base, groove in the nose the string runs through | string 1.0–1.5 mm | 3.0 mm |
| MC+1 | Base, plate taped down at the table's edge | table with a straight edge, tape | no fit; only the nose sticks out |
| MC+2 | none | – | – |
| MC+3 | none (the base is taped to the table) | – | – |
| MC+4 | Wheels: tyre groove on the rim | rubber band (tyre) | not stated (Ø 70 rim 3 × 5 mm) |
| MC+4 | Axle frame: pencil socket (cart handle) | pencil | not stated |
| MC+5 | Frames ×2, open tapered slits that jam the string | string 0.7–1.2 mm | slit 0.3 mm at its closed end to 1.9 mm |
| MC+5 | Frames ×2, hollow under each leg end for the knot | knot in the same string | 7.0 mm wide; knot up to 4.8 mm |
| MA+1 | none: no bought object; each cup rests in the other pair's box | – | – |
| MA+2 | Pen stand, V that holds the marker upright | washable felt-tip marker, thin rubber band | markers 8–14 mm; the rubber band takes up the size |
| MA+3 | Frames ×2 on the tapered pins of the bases: the cling film is caught between pin and hole | cling film | hole 5.2 mm, pin 6.0 mm thinning to 4.4 mm; the taper takes up the film |
| MA+3 | Bases ×2, stand in the soap mix | washing-up bowl with a flat bottom | bases 100 × 64 and 100 × 72 mm; bowl bottom 160–250 mm across |
| MA+4 | Deck, rings the pot is centred on | yoghurt pot of 250–500 ml | rings 50 and 65 mm across; pot bottom 50–70 mm |
| MA+5 | Pencil holder, bore holding the pencil upright | pencil | bore 8.7 mm for pencils of 7.0–8.5 mm; paper sleeve round a thin pencil |
| MA+5 | Cross, four thin corner webs for the tape | paper sheet and tape | no fit; cross 120 × 120 mm |
| FL+1 | Base plate console, two master cradles | 10 ml needle-free syringe barrel | barrel outside 15.96–17.2 mm by brand; S/M/L (no figures); tape wrap |
| FL+1 | Base plate console, flange slots and 8 ml stops | 10 ml syringe flange / plunger | 8 ml stop |
| FL+1 | Boom link, slave cradle | 5 ml needle-free syringe barrel | ≈ 12.5–13.5 mm outside by brand; S/M/L (no figures); tape wrap |
| FL+1 | Gripper jaws, slave cradle | 5 ml syringe | slave cradle S/M/L as boom |
| FL+1 | Turntable, slave plunger push seat | 5 ml syringe plunger | not stated |
| FL+1 | Cradles, strap | rubber bands ×4 | not stated |
| FL+2 | Frame, two open seats for the claw syringe | 10 ml needle-free syringe barrel, rubber band | seat 17.9 mm for barrels of 15.96–17.20 mm; the rubber band pulls the barrel to the bottom |
| FL+2 | Frame, wing slot | 10 ml syringe wings (finger flange) | 3.6 mm for wings up to 3.0 mm thick |
| FL+2 | Slider, thumb slot | 10 ml syringe thumb rest | 4.6 mm for thumb rests up to 4.0 mm thick |
| FL+2 | Slider, opening round the plunger rod | 10 ml syringe plunger rod | 16.8 mm for rods up to 15.9 mm |
| FL+2 | Fixed jaw (frame) and moving jaw (slider): grip the ball | paper ball made from an A4 sheet | not stated |
| FL+3 | Hull moulds ×3, top outline the foil square is pressed over (same outline length so the square fits) | aluminium foil square | 10 × 10 cm squares (100 × 100 mm card template); moulds 70 × 70 × 20 each |
| FL+3 | Beetle pods ×8, inner pocket filled at a print pause | steel washers or coins (plus salt) | pocket fits washers or coins up to Ø 28 mm; pod Ø 32 × 10, to 6.3 g of cargo (10 g total) |
| FL+4 | Pump body: U-shaped track slot the tube lies against (rollers pinch it) | flexible tubing (soft, 4–6 mm bore, ≈ 60 cm) | track slot fits tubing 5–8 mm outside; track inner radius 40 mm; shim strips 0.6 / 1.0 mm as the adjustable feature |
| FL+4 | Pump body: entry and exit clamp slots | flexible tubing | not stated (tubing 5–8 mm outside) |
| FL+5 | Fish shells, threaded neck (funnel rest) | plastic bottle-top funnel | Ø 28 neck (Ø 32 / 28 × 10 threaded neck) |
| OP+1 | Base, pocket for film piece 1 | polarising film, hand-cut piece | pocket 46 × 36 mm, 0.9 mm deep, for a piece of 45 × 35 mm, at most 0.8 mm thick |
| OP+1 | Dial, pocket for film piece 2 | polarising film, hand-cut piece | pocket 46 × 36 mm, 0.9 mm deep, for a piece of 45 × 35 mm, at most 0.8 mm thick |
| OP+1 | Base, lies on the lit screen | phone or tablet | base 106 mm across; screen at least 60 mm wide |
| OP+2 | Stretch clamp, fixed jaw and sliding jaw (on a 2 mm-step rack) gripping the strip | cling-film strip or clear drinks-bottle strip | bottle strips 20 × 100 mm (adult prep); rack 2 mm steps; strip thickness not stated |
| OP+2 | Jaw wedges ×2, press the strip into each jaw (adjustable for strip thickness) | cling-film or bottle strip | 35 × 10 × 6 (wedge size; strip thickness not stated) |
| OP+2 | Specimen tray, shallow tray holding a lid, strip or tape picture flat | clear yoghurt-pot or food-tray lid, bottle strip, clear tape | not stated (tray 90 × 90 × 6) |
| OP+3 | Slot foot (lens): upright slot with wedge holding the card lens | flat plastic card magnifier (PVC Fresnel lens, about 83 × 52 mm) | slot 2.4 × 8 deep; wedge 40 × 8 × 2.2 |
| OP+3 | Slot foot (screen): upright slot with wedge holding the card screen | card 80 × 80 mm with white paper glued on | slot 2.4 × 8 deep; wedge 40 × 8 × 2.2 |
| OP+3 | Slot feet ×2: table-edge lip hooking the table edge | table with a straight edge | lip 60 × 10 × 2 (table thickness not stated) |
| OP+3 | Slot feet ×2 and phone foot: index notch over the tape scale | tape strip marked 0–600 mm every 10 mm | not stated |
| OP+3 | Phone foot: front ledge for the phone's lower edge | smartphone (leaning on a book) | 5 × 5 front ledge |
| OP+3 | Phone foot: table-edge lip | table with a straight edge | not stated (foot 80 × 30 × 2) |
| OP+4 | Phone stand, trough that holds the phone and the arrow plate | smartphone, with or without its case | trough 20 mm for phones of 7–14 mm; phone 64–80 mm wide, 130–168 mm long |
| OP+4 | Cradle, room for the card shield between lid 1 and the cradle | stiff thin card | card 0.5 mm; 3.35 mm of play |
| OP+5 | Drum, inside wall the picture strip lies against | paper strip in two halves | halves 144 × 24 mm; 1.3 mm of room for the 12 boxes, the last tab takes it up; 12 slits 4 × 34 mm |
| AC+1 | Bars ×12 and handles ×2, keyholes: hole, then a tapered slit that jams the string | string 0.7–1.5 mm | hole 3.0 mm; slit 1.9 mm narrowing to 0.3 mm |
| AC+1 | Bottom handle, middle hole for the string of the hanging roll | string 0.7–1.5 mm; roll of tape of 50–120 g | 3.5 mm |
| AC+2 | Big whistle (100 %): tapered straw hole | drinking straw 5–8 mm (own straw) | 9.4 mm narrowing to 4.5 mm, 28 mm deep; one turn of tape if loose |
| AC+2 | Small whistle (75 %): tapered straw hole, the same size | drinking straw 5–8 mm (own straw) | 9.4 mm narrowing to 4.5 mm, 28 mm deep; one turn of tape if loose |
| AC+3 | Cups ×3, centre keyhole for the string and its knot | kitchen string 1–1.5 mm | 8 mm round hole, 2.0 mm slot; knot of 3–6.75 mm |
| AC+3 | Cups ×3, dent the knot sits in | knot in the same string | 7 mm across, 0.8 mm deep |
| AC+4 | Ridged tubes: Ø 22 inlet socket | rolled-card mouthpiece (card 80 × 60 mm) | Ø 22 socket; guide 16 mm; tape wrap |
| AC+4 | Ridged tube 4 mm: bore the smooth-control liner slides into | paper strip 140 × 45 mm | Ø 16 bore, 140 mm long, ridges 1.5 mm deep |
| AC+4 | Bottle adapter: cone pushed into the bottle neck | empty 1.5 L plastic bottle | cone fits 21–25 mm neck bores; Ø 26 × 42; tape wrap |
| AC+5 | Soft stand with pluck gate, cradle holding the comb base on the soft pad | folded towel or kitchen-sponge-sized foam pad | not stated |
| DY+1 | Launcher, three straw holes (30, 60 and 80 degrees) | bendy drinking straw 5–7 mm | 7.4 mm, 30 mm long; tape round a thin straw |
| DY+1 | Former, rod the paper rocket is rolled round | paper strip 100 × 60 mm | 7.5 mm rod |
| DY+2 | A-frame towers, pivot and tie bores | wooden skewers (110 mm) | skewers Ø 3–4 mm: free fit + tape-shim sleeve; pivot free fit +0.40 mm |
| DY+2 | Arm, pivot boss | wooden skewer | not stated |
| DY+2 | Arm, three angled release-pin holes | 40 mm skewer piece | not stated |
| DY+2 | Arm, sling-length mark | string sling | ≈ 80 % of arm length |
| DY+2 | Left tower, trigger latch | trigger string | not stated |
| DY+2 | Counterweight box with snap lid | coins (up to 8) | Ø 40 × 35 |
| DY+3 | Drum gear (48 T): string drum and moulded start slot | string (60 cm) | Ø 20 drum; slot not stated |
| DY+3 | Launcher body legs: stand in the arena | soup plate in a cardboard box | not stated (box ≥ 50 mm deep, 250 mm wide) |
| DY+4 | Wheel, blind hole that turns on the skewer | wooden skewer 3–4 mm | 4.4 mm |
| DY+4 | Wheel, 12 slots for the tongues of the card blades | thin card 0.25–0.6 mm | slot 1.4 × 14.6 mm for a tongue 14 mm wide; tape round the tongue of thin card |
| DY+4 | Wheel, drum that winds the string | thin string or sewing thread, 80 cm | 8 mm drum |
| DY+4 | Stand, V groove and tail pocket that hold the skewer still | wooden skewer 3–4 mm, cut to 120 mm | pocket 5.6 mm; takes a skewer cut to 118–122 mm; tape over the skewer |
| DY+4 | Stand, foot taped at the table's edge | table with a straight edge, tape | no fit; stand 80 × 60 mm |
| DY+5 | Coat, stands loosely over the pot | yoghurt pot up to 95 × 78 mm | inside 102 × 82 mm |
| DY+6 | Clips ×3, two grip ridges on the front edge of the card | card (cereal box) 0.35–0.6 mm, with one strip of tape | gap 0.35 mm, slot 1.2 mm; more strips of tape on thin card |
| DY+7 | Launch rail: clamp wedge that clamps to a table edge or chair back | table edge or chair back | clamp wedge for 15–30 mm edges |
| EM+1 | Stand, hole in the base for the string | string or sewing thread | 4.0 mm |
| EM+1 | Stand, gap in which the clip hangs and the sheets are held | steel paper clip; paper, card and foil | scale 0–50 mm; clip 30–35 mm long |
| EM+2 | Stand, foot on the scale platform | kitchen scale that shows single grams | foot 112.5 × 70 mm; platform at least 120 × 80 mm |
| EM+2 | Stand, frame for the bottle that is the ballast | full 0.5 l plastic drinks bottle | frame 70 × 70 mm; bottles 60–70 mm across |
| EM+3 | Tower, wand clamp split collar | rubber band | not stated |
| EM+3 | Base, tether peg | thin string (≈ 30 cm) with paper clip | not stated |
| EM+3 | Sheet test-card frame | paper, card, foil, cling-film pouch, plastic lid | plastic lid ≥ 50 mm; frame 80 × 50 |
| EM+3 | 1-cap and 4-cap frames, cap pockets | steel crown bottle caps | cap pockets Ø 33 with tape shim (caps vary 26–32 mm) |
| EM+3 | Coin frame, coin pockets | coins (1/2/5 and 10/20/50 cent) | coin pockets Ø 26 |
| EM+4 | Lid, laid and taped on the cut bottle or pot; arcs underneath | plastic bottle or straight pot | lid 120 mm for 80–110 mm; arcs at 80, 90, 100 and 110 mm |
| EM+4 | Lid, slot for the hanging half of the clip | bare metal paper clip | slot 5 × 12 mm for a loop up to 8 mm wide, wire up to 1.2 mm |
| EM+4 | Lid, groove for the flat half of the clip | bare metal paper clip; aluminium foil on top | groove 12 mm wide, 0.4 mm deep, for clips up to 10 mm wide |
| EM+5 | Pad frame, carries the taped bottle sheet and is the template for cutting it | smooth wall of a 1.5–2 l plastic bottle | frame 110 × 100 × 5 mm; sheet 0.2–0.5 mm; tape at least 15 mm wide |
| EM+5 | Plate, wrapped in foil | aluminium foil, a square of 140 mm | 80 mm across |
| CH+1 | Pull disc, goes into the goo with room for a finger beside it | yoghurt pot | disc 40 mm in a pot at least 55 mm wide inside, 70–100 mm tall |
| CH+2 | Sieves ×3, square holes | dried beans, split lentils, chia seeds, fine salt | 6, 3 and 1 mm holes |
| CH+2 | Sieve 1, carries a piece of paper towel (9–12) | paper towel | piece about 100 × 100 mm; sieve 67.8 mm across |
| CH+3 | none | – | – |
| CH+4 | none | – | – |
| CH+5 | none | – | – |
| BI+1 | Stage, drop hole covered by cling film | cling film | Ø 12 mm hole |
| BI+1 | Tilting mirror holder, foil frame | aluminium foil square | 50 × 50 frame (one 50 mm foil square) |
| BI+1 | Sample slides ×3, window | cling film | 15 × 15 cling-film window |
| BI+1 | Phone clip, width wedge | smartphone | phones 65–85 mm |
| BI+2 | Windpipe, cone drawn into the bottle's neck by the nut | 0.5 l plastic drinks bottle | cone 19–27 mm for necks of 21–25 mm inside |
| BI+2 | Windpipe, two branches with a groove and a lip for the lungs | food-bag film, rubber bands | 11.4 mm groove, lip 0.8 mm all round |
| BI+2 | Handle, head that holds the sheet without a hole in it | food-bag film, rubber band | sheet 200 × 200 mm; head 5.5 mm wider than the shaft all round |
| BI+3 | Base and wall, hold the edges of the damp and the dry paper square | kitchen paper | squares 65 × 65 mm, at least 63 mm |
| BI+4 | Pointer arm with foot: straw socket on the long side | drinking straw (one full, one cut to half) | straw socket S/M/L = straw ladder #3/#4/#5 + tape shim |
| BI+5 | Window cover frame, clip wedges | clear strip cut from a plastic bottle | strips 0.2–0.5 mm |
| BI+5 | Window cover frame, clip wedges | foil-wrapped card shade flap | card 150 × 40 mm |
| BI+5 | Nesting trays stack, inside the rain sleeve | 1.5 L plastic bottle | not stated (trays 150 × 30 × 8; sleeve overhangs 3 cm) |
| BI+5 | Wall saddle, cradle arms | 1.5 L plastic bottle sleeve | bottles Ø 85–95 |
| BI+5 | Wall saddle, string slots | string | not stated |
| BI+5 | Wall saddle, nail keyhole | nail | not stated |
| PL+1 | Star box, gap under the two short walls for the phone | smartphone, with its case | 20 mm for phones up to 13 mm thick (camera bump not counted) |
| PL+1 | Cap, taped over the torch | phone torch | 44 mm across; one 1.6 mm hole |
| PL+2 | Towers ×2, base taped to the card | corrugated card from a box, tape | base 26 mm deep; card 300 × 210 mm; no fit |
| PL+2 | Towers ×2, one gets the paper cross taped on | paper strips, tape | strips 170 × 15 mm; no fit |
| PL+3 | Axle sleeves (×6): split sleeves adjusting skewer fit in the hubs | wooden skewer (adult-cut axles, points removed) | Ø 8 × 12 sleeves; S/M/L sleeve set (skewer size not stated) |
| PL+3 | Bearing bar: axle bosses (central, crank, slotted Venus idler) holding the skewer axles at fixed centre distances | wooden skewer (fixed axles glued in) | not stated |
| PL+3 | Earth arm: axle for the Moon arm (skewer glued in) | wooden skewer | not stated |
| PL+3 | Bearing bar: glued across the card base disc, stars pointer at the rim | corrugated card disc with paper stars-and-months ring | Ø 160 card disc; bar 150 mm |
| PL+4 | Clamp ring, rim wedge | rigid yoghurt pot rim | pots Ø 70–85 |
| PL+4 | Clamp ring, clamps film over the rim | cling film | not stated |
| PL+4 | Pusher disc, taped to film centre | cling film | Ø 20 |
| PL+5 | none (a paper strip is taped to one cup) | – | – |
| LO+1 | Rockers ×3, marble cup (tape-shim lip) | glass marbles, 16 mm nominal | S/M/L cups by marble ladder step |
| LO+1 | Rocker cells ×3, entry lip and two exit lips | glass marbles, 16 mm nominal | lip gap by marble ladder (+0.5 mm free fit) |
| LO+1 | Release block, neck socket taped onto the upturned hopper bottle | dry, empty 500 ml plastic bottle (neck) | neck socket + tape shim (size not stated) |
| LO+1 | Release block, marble passage | glass marbles, 16 mm nominal | 18 mm marble passage |
| LO+1 | Release slider, marble pocket carrying one marble per push | glass marbles, 16 mm nominal | marble pocket S/M/L by marble ladder |
| LO+2 | Toggles (×3): marble channel | marble (16 mm nominal, one size) | marble channel S/M/L by marble ladder (marbles 16 mm nominal) |
| LO+2 | Toggles (×3): pivot hub on a skewer stub | wooden skewer stub (40 mm, glued upright, points removed) | not stated (stubs 40 mm long) |
| LO+2 | Program switches (×3): pivot hub on a skewer stub | wooden skewer stub (40 mm) | not stated (stubs 40 mm long) |
| LO+2 | Release gate: rocker turning on a skewer stub, lets one marble through each time | wooden skewer stub (40 mm); marbles | not stated; gate wedge notch (adjustable) |
| LO+2 | Trigger lever: marble cup | marble (16 mm nominal) | Ø 22 marble cup |
| LO+2 | Trigger lever: socket for the skewer push rod; hub on a skewer stub | wooden skewer (250 mm push rod; 40 mm stub) | not stated (push rod 250 mm) |
| LO+2 | Neck adapter: neck socket taped onto the upturned hopper bottle | 500 ml plastic bottle neck | not stated (adapter Ø 31 × 34); neck socket + tape shim |
| LO+2 | Neck adapter: tube stacking marbles single-file onto the release gate | marble (16 mm nominal) | 18 mm tube |
| LO+3 | Cheeks, skewer tie-rod holes | wooden skewers (150 mm) | not stated |
| LO+3 | Slides, peg holes | straw pegs (32 mm) | S/M/L by straw ladder (no figures) |
| LO+3 | Rod comb, six rod notches | wooden skewers (120 mm) | not stated |
| LO+3 | Clock lever arms, hub for push bar | wooden skewer (150 mm) | not stated |
| LO+4 | none | – | – |
| LO+5 | none | – | – |
