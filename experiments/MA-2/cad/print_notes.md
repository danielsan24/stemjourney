# MA-2 Spinning Patterns: print notes

The parametric source is `ma_2.py` (build123d). Every fit, clearance, wall and travel is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file). Previews are in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the model's answers are in `oracle.json`, the parts list in `parts.json`, the named points for the figures in `features.json` (all written by `ma_2.py`).

**Gear standard: MC-1's, imported, not redefined** (`import mc_1`): module 2, 20° pressure angle, `TIP_RELIEF` 0.4, `BACKLASH` 0.25, `GEAR_T` 6 mm face, `PEN_HOLE` 4.5, `CRANK_HOLE` 6.3. The wheels' outline is the same `involute_gear_points` call as `mc_1.gear()`; the ring's tooth spaces are the involutes of the ring's base circle (the internal-gear form of the same standard), each ring tooth thinned by `BACKLASH / 2` as each MC-1 gear is.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each, excl. 0.1 h single-part overhead) |
|---|---|---|---|---|---|---|---|---|---|
| ring, 72 teeth inside (internal gear, module 2; start triangle cut through at one tooth space, debossed 72, four 2 mm tape tabs) | 1 | `out/ring` | 158 × 165 × 6.0 | PLA | flat, tabs on the bed | 0.20 mm | stock (15 %) | 20.9 | 0.59 |
| wheel 24 (24 teeth; arrow cut through, pointing at one tooth; outer pen hole r = 14, inner r = 7; debossed 24) | 1 | `out/wheel_24` | 51 × 51 × 6.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 7.1 | 0.20 |
| wheel 18 (18 teeth; arrow cut through, pointing at one tooth; outer pen hole r = 10, inner r = 4.5; debossed 18) | 1 | `out/wheel_18` | 39 × 39 × 6.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 4.3 | 0.12 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **32.3 g** (hard cap 90; design ≤ 72) | **1.06 h** (hard cap 5; design ≤ 3.6) |

**Reused, not printed here:** **gear 30** and **gear 45** (`gear30`, `gear45`) are reused from MC-1, not printed here (MC-1's `out/gear30`, `out/gear45`; 63 and 93 mm across). In this episode the marker goes in their 6.3 mm crank hole (r = 20 and r = 30, measured on MC-1's meshes) and their through-cut arrow is the start arrow. A family without the MC-1 gear set does both bands with wheel 24 and wheel 18.

## Estimates
- **Model estimate, no slicer:** grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Nothing was sliced or printed (`QUESTIONS.md` Q-004). Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part.
- **Caps** (from `check_mesh.json`): design target 72 g / 3.6 h, hard cap 90 g / 5 h. This episode: **32.3 g, 1.06 h** on one plate of a 220 mm bed (`within_caps: True`), 55 % headroom on grams. No shrink pass was needed.
- **Mass sanity** (`ma_2.py --post`, stage-2A rule 7): every estimate is above 0.25 × solid volume × 1.24 g/cm³ (ring 20.9 g against 28.7 g solid, wheel 24 7.1 / 12.1, wheel 18 4.3 / 6.5).
- **Week 6:** no other print that week. Gear 30 and gear 45 are not reprinted.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts, no overhang above 45° (the first-layer chamfers are 45°; the pen-hole counterbores are open to the top, so their floors are printed on solid layers). No bridges.
- **Size:** the largest part is the ring, 158 × 165 mm (the boss that carries the triangle and the 72 makes the second size); every part fits the 170 mm envelope. The smallest part is wheel 18, 39 mm across: no part is under 30 mm.
- **Walls (p05 on the mesh: ring 2.0, wheel 24 2.83, wheel 18 2.81 mm; `min_mm` ring 2.0, wheel 24 0.94, wheel 18 0.96 mm):** the minimum on each wheel sits in the debossed number (between the strokes of the label, a mark 0.6 mm deep), not in a load-bearing wall. The labels are built glyph by glyph (`LABEL_GAP` 1.0 mm between glyph outlines) and their outline is closed by `LABEL_CLOSE` 0.35 mm, so the tiny counter of the 4 and the wedge inside the 1 are debossed with the glyph; no rib under 0.4 mm is left (checked with 60 000 ray samples on each wheel, fx-MA-2-1, after judge A r1 found 0.16 mm in the old '24').
  - Ring: 4.5 mm solid wall outside the tooth roots (`RING_WALL`), 1.6 mm between the roots and the triangle tip (`MARK_GAP_RING`), ring tooth tips 1.91 mm thick; tabs 2.0 mm thick (`TAB_T`), 20 mm wide.
  - Wheels: the outer pen hole's counterbore keeps 3.7 mm (wheel 24) and 1.7 mm (wheel 18) to the tooth roots, ≥ 1.6 load-bearing; 3.0 mm floor round each 4.5 mm hole; the arrows keep 1.6 mm to the tooth roots and ≥ 1.6 mm to every counterbore.
- **No rule-23 deviation:** every part passes the 1.2 mm wall floor (p05).

## Fits (rule 25)
No part holds a bought object in a press, location or slip fit, and nothing is snapped, so there is no S / M / L variant and no coupon step. The Week 1 fit-gauge coupon (`print/fit_coupon/print_notes.md`) is not needed here and no ladder number is read from it, because no hole of this episode is bored to fit something we do not print: the marker is a cone resting in a hole, and the wheel's centre is held by the child's hand, not by an axle. Clearances are diametral; the ±0.15 mm column applies the inter-machine variation (`INTER_MACHINE`) to the printed hole or tooth.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| wheel in the ring (internal mesh, 18 / 24 / MC-1 30 / 45 teeth) | running clearance, centre free (hand-held) | `BACKLASH` 0.25, `TIP_RELIEF` 0.4 (MC-1), `Z_RING` 72, `RING_WALL`; checked in `internal_mesh_checks()` | no tooth overlap at the pitch centre distance (72 − z mm); pushed outward the wheel sits 0.33–0.34 mm deeper, tips 0.56 mm from the ring roots, working depth 3.53 mm; radial bump while rolling ≤ 0.003 mm (no binding spot) | tight (every tooth 0.15 fat): the wheel sits 0.07 mm shallower, depth 3.13 mm, bump ≤ 0.003 mm, no binding (the centre is free). Loose: 0.69–0.72 mm deeper, tips 0.18–0.21 mm from the roots (never bottom), depth 3.89–3.92 mm | none needed: the free centre cannot bind (the gear standard's `BACKLASH_EASY` wheel is not added). A slip needs the wheel pulled 3.1–3.9 mm towards the centre: the designed failure "press hard and it jumps a tooth" |
| marker in a wheel's pen hole | resting cone (no fit class) | `PEN_HOLE` 4.5 (MC-1), `PEN_FLOOR` 3.0, `PEN_RECESS_D` 7.6, assumed marker `MARKER_L45` 5.5 / `MARKER_L63` 8.5 | the cone seats on the 3 mm floor; the point reaches 2.5 mm below the underside (≥ 1.5 required); counterbore 0.65 mm clear of the cone at the top face | 2.25 / 2.75 mm reach | one turn of tape round the marker just above its tip (wobble); a thinner marker or a sharp pencil (no line) |
| marker in MC-1's crank hole (gear 30, gear 45) | resting cone | `CRANK_HOLE` 6.3 through `GEAR_T` 6 (MC-1) | the cone seats at the top face; the point reaches 2.5 mm below | 2.25 / 2.75 mm | the same tape wrap; the 6.3 mm hole wobbles more with a thin marker (failure row "wobble") |
| ring on the paper | tape | `TAB_T` 2.0, `TAB_W` 20, `TAB_R_OUT` 98 | four tabs, one strip of household tape each | — | tape on all four tabs; cardboard under the paper |

**Marker size class assumed (not measured):** a thin felt-tip marker whose conical tip is no wider than 4.5 mm for its last 5.5 mm and no wider than 6.3 mm for its last 8.5 mm. Any marker or pencil draws if its tip is no wider than 4.5 mm for at least its last 3.0 mm (wheels: the floor) and no wider than 6.3 mm for at least its last 6.0 mm (MC-1 gears: the full face); a sharpened pencil (about 22° point) reaches 8.6 mm and 10.2 mm below. Chisel-tip and broad markers will not reach. Bench line under **Needs a human**.

## Assembly geometry (for the booklet's Build and Try-it steps; checked in `assembly_checks()`)
1. **Paper down, ring on, triangle at the top.** The start triangle is cut through the boss on the ring's wall and points at one tooth space (tooth space 0 on +Y in `ma_2.py`, `RING_SPACE0_DEG`).
2. **Tape the four tabs** (45°, 135°, 225°, 315°; 2 mm thick, so a strip of tape lies over each and onto the paper).
3. **Wheel in, arrow at the triangle.** Each wheel's through-cut arrow points at one of its teeth; that tooth goes into the tooth space under the triangle. The wheel's tips stay ≥ 1.0 mm inside the triangle tip, so the triangle is never covered (also for gear 30 and gear 45, whose MC-1 arrow points at a tooth in the same way).
4. **Marker in the outer hole** (wheel 24: r = 14; wheel 18: r = 10; on −Y of the wheel). The inner hole (r = 7 and r = 4.5, on +Y) is the Try this too. Gear 30 / gear 45: the 6.3 mm crank hole (r = 20 / 30).
5. **Push the wheel along the teeth** with the marker, pressing it lightly outward into the teeth, until the arrow points at the triangle again: 1 lap for wheels 24 and 18, 5 laps for gears 30 and 45 (`oracle.json`, computed from the tooth counts counted on the meshes and the hole radii measured on them). The marker path stays ≥ 2.6 mm inside the ring's tooth tips.

Checked numerically: the ring is a valid internal gear for 18, 24, 30 and 45 teeth (tooth difference ≥ 27, tips outside the base circle, tips clear the roots); 2D overlap of the real outlines over one ring pitch at nominal and ±0.15 (table above); posed solids (wheel 24, wheel 18, MC-1 gear 30 and gear 45 in the ring, at the start pose and half a pitch on) intersect 0 mm³; every tooth space open and every ring tooth solid on the exported ring; triangle and arrows cut through; pen holes and counterbores open, floors solid; the 0.4 mm first-layer chamfer present on the ring's and the wheels' tooth flanks and on the pen holes' bed-face edges.

## Print quantities per file
- `out/ring` ×1, `out/wheel_24` ×1, `out/wheel_18` ×1 (one plate on a 220 mm bed: `dist/print/MA-2/bed_220mm/plate_1.3mf`).
- Nothing else: no fit variants. Gear 30 and gear 45: reused from MC-1, not printed here.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (system preset verified in `print/compatibility.md`; no reported print yet)
- A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process; see the A1 mini section.

**After printing:** peel off any strings and any loose first-layer edge by hand (the 0.4 mm chamfers keep the tooth edges free of elephant's foot; no blade is used). The ring stands on its four 2 mm tabs with no brim: a tab corner that lifts a little is cosmetic (the tape holds it flat on the paper); on a cold bed a 5 mm brim is optional (the ring still fits the 180 mm bed with 7.5 mm to spare without it; with a brim, re-run `tools/cad_check.py MA-2 ... --brim ring`). **One colour only?** The triangle and the arrows are cut through, so the paper shows in them whatever the colour; the numbers are debossed and read by shadow.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-387, licence not stated, treated as not allowed): no geometry, text or images copied; gears generated by our own code from the involute definition on the MC-1 standard.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (no edge margin; tightest part the ring, 7.5 mm to spare). Plate layouts: `out/bed_180mm/plate_1.3mf` (the ring) and `out/bed_180mm/plate_2.3mf` (wheel 24, wheel 18), top views `plate_*.svg`; about 1.21 h on the two A1 mini plates (model estimate). Print pack: `dist/print/MA-2/` (`bed_220mm/` 1 plate, `bed_180mm/` 2 plates, `single_parts/`).

## Needs a human
- **Slicer run:** import `dist/print/MA-2/bed_220mm/plate_1.3mf` (and the A1 mini plates) with the stock profiles above; replace the model estimates (32.3 g, 1.06 h) with the slicer's.
- **Bench test, marker reach** (judges K and B, r1: not done here, no bench): put two common thin felt-tip markers and a sharpened HB pencil in the outer hole of wheel 18 and wheel 24 and in gear 30's crank hole (crank knob taken out); each must draw a line with the wheel flat on the paper. If a marker does not reach, note its tip length (the model assumes the class above) and say which markers to name in the booklet.
- **Bench test, mesh:** roll every wheel (18, 24, and MC-1's 30 and 45) once round the taped ring with a light hand: no sticking spot, no jump; then press hard and confirm that the wheel jumps a tooth (the designed failure). If a downward press does not make it jump, change the page-7 Try-it instruction to the action that does (judge K r1, for example "pull the marker towards the middle as you go").
- **The 2-minute test fit** (booklet page 2, right after printing, before the child joins): tape the ring to a sheet and roll wheel 18 once round with a marker in its outer hole; the line must be there and the wheel must not stick. No line: try a thinner marker or a sharp pencil. Sticks at one spot every time: reprint the ring now.
