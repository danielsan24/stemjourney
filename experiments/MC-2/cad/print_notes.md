# MC-2 The Cam That Makes Things Dance: print notes

The parametric source is `mc_2.py` (build123d). Every fit dimension is a named parameter at the top of the file, with its fit class in a comment. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file). Previews are in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`). `assembly_checks()` in `mc_2.py` asserts every clearance below and writes `assembly_checks.json` (cam radii, lifts, the 8 expected readings and the pressure angles).

**Interfaces reused:** the crank knob from MC-1 (`mc_1.crank()`: Ø12 body, peg Ø 6.0 × `CRANK_PEG_L` = 4.0 mm with a 1 mm root fillet) is a slip fit in the crank disc's 6.3 mm blind hole, the same hole as the MC-1 gears (`CRANK_HOLE`, `CRANK_PEG`, `CRANK_PEG_TIGHT`, `CRANK_PEG_L`; redesigned 2026-11-18, HUMAN_DIRECTIVES 12: the old Ø 4.45 × 5.5 press-fit peg in a 4.5 hole broke). `assembly_checks()` imports `mc_1.py` and asserts that the four values still agree, so a change to the knob cannot silently break this fit. No gears are used in this episode, so no second gear standard is introduced. The knob is printed as in MC-1 (`experiments/MC-1/cad/print_notes.md`, crank knob row: upright, peg up), so the peg's layers stack along its length; pulled sideways it pops out of the slip-fit hole before the peg is loaded across its layers.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base (two plate slots with rails, open frame, same 110 × 80 footprint) | 1 | `out/base` | 110 × 80 × 9.0 | PLA | flat, rails up | 0.20 mm | stock (15 %) | 12.1 | 0.34 |
| side plate (bearing hole 16.45, index tooth, top and bottom tongues) | 2 | `out/side_plate` | 70 × 84 × 4.0 | PLA | flat | 0.20 mm | stock (15 %) | 6.9 | 0.19 |
| bridge (follower sleeve 18.45 × 6.45, tongue slots) | 1 | `out/bridge` | 66 × 24 × 18.0 | PLA | flat, sleeve up | 0.20 mm | stock (15 %) | 6.2 | 0.17 |
| bushing M (default; tube Ø16.00, square hole 8.20) | 2 | `out/bushing_M` | 31 × 31 × 8.0 | PLA | flange down | 0.20 mm | stock (15 %) | 2.6 | 0.07 |
| bushing S (shaft stiff to turn; tube Ø15.85) | 0 | `out/bushing_S` | 31 × 31 × 8.0 | PLA | flange down | 0.20 mm | stock (15 %) | 2.6 | 0.07 |
| bushing L (shaft rattles; tube Ø16.15) | 0 | `out/bushing_L` | 31 × 31 × 8.0 | PLA | flange down | 0.20 mm | stock (15 %) | 2.6 | 0.07 |
| shaft M (default; 8.00 square, finger tab, centre line) | 1 | `out/shaft_M` | 78 × 20 × 16.0 | PLA | flat, tab up | 0.20 mm | stock (15 %) | 4.2 | 0.12 |
| shaft S (cams too tight; 7.85 square) | 0 | `out/shaft_S` | 78 × 20 × 16.0 | PLA | flat, tab up | 0.20 mm | stock (15 %) | 4.2 | 0.12 |
| shaft L (cams loose; 8.15 square) | 0 | `out/shaft_L` | 78 × 20 × 16.0 | PLA | flat, tab up | 0.20 mm | stock (15 %) | 4.3 | 0.12 |
| crank disc (numbers 1–8, arrow, knob boss for the adventure 2 crank, two windows) | 1 | `out/crank_disc` | 60 × 60 × 10.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 8.4 | 0.23 |
| follower M (default; blade 18.0 × 6.0, tip r 3, scale 10–32, paper slit) | 1 | `out/follower_M` | 72 × 16 × 18.0 | PLA | on its side (scale face vertical) | 0.20 mm | stock (15 %) | 6.1 | 0.17 |
| follower S (sticks in the sleeve; 17.85 × 5.85) | 0 | `out/follower_S` | 72 × 16 × 17.9 | PLA | on its side | 0.20 mm | stock (15 %) | 6.1 | 0.17 |
| follower L (wobbles; 18.15 × 6.15) | 0 | `out/follower_L` | 72 × 16 × 18.1 | PLA | on its side | 0.20 mm | stock (15 %) | 6.2 | 0.17 |
| round cam (Ø44, 8 off centre; through-cut arrow, windows) | 1 | `out/cam_round` | 44 × 44 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 4.6 | 0.13 |
| egg cam (r 15 rest, harmonic rise to r 30; through-cut arrow, windows) | 1 | `out/cam_egg` | 45 × 35 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 3.6 | 0.10 |
| snail cam (r 14 → 30 over one turn, one step; through-cut arrow, windows) | 1 | `out/cam_snail` | 50 × 42 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 4.8 | 0.13 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **69.0 g** (hard cap 90; design ≤ 72) | **2.21 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model:** grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, **20 % infill**, 8 mm³/s, plus 0.15 h per plate; corrected 2026-10-27, `QUESTIONS.md` Q-009). It errs heavy compared with the 15 % stock profiles. Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part.
- **No slicer:** none is installed in the build environment (`QUESTIONS.md` Q-004), so the episode is designed to the 72 g / 3.6 h target (hard cap 90 g / 5 h, HUMAN_DIRECTIVES 9).
- **S / L variants** are printed only when the booklet's "If it doesn't work" box calls for them; each is under 6.5 g and 0.2 h.
- **Week 3:** no other print that week.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts. No overhang island above 45° and no bridge is reported on any part.
- **Print orientations were chosen to remove overhangs:**
  - The **shaft** is a plain square bar printed flat (every face vertical or horizontal). Its round bearing surfaces are on the **bushings** instead, which print flange-down with a vertical tube and a vertical hole, so both bearing surfaces are truly round.
  - The **follower** prints on its side, so its rounded r 3 tip lies in the bed plane (no overhang) and the scale is on a vertical face.
  - The follower S/M/L checks report `overhang_area_mm2` 16.55 with no islands: these are the small ceilings of the engraved scale digits and ticks (0.5 mm deep) on the vertical scale face, each under 4.5 mm wide, which the printer bridges without support.
  - The finger tab on the shaft and the T-head on the follower stand on the bed; the shaft's end chamfer is cut on the top and side edges only (no downward-facing chamfer).
  - **Elephant's foot:** every square hole (bushings, cams, crank disc) and both bridge tongue slots have a 0.4 mm × 45° relief chamfer on the bed face (`FIRST_LAYER_CHAMFER`), so a squashed first layer cannot close the hole or slot; the 45° face prints without support. The top faces keep their larger lead-ins (0.6 mm square holes, 0.8 mm sleeve).
- **Size:** the largest part is the base, 110 × 80 mm. Every part fits the 170 mm envelope.
- **Mass redesign (2026-10-27, corrected estimator: 80.1 g → 69.0 g):** lightening only; no fit, cam profile, reading or child-handled size changed.
  - **Base:** an open frame on the same 110 × 80 footprint (four corner feet): a solid strip under each slot (rails plus a `BASE_WEB` 2 mm web outside each rail, so rails and tongue roots stay solid), 5 mm side strips (`BASE_EDGE`), open-ended notches at both ends; window corners r 3 (`WIN_R`), prong tips r 1.5.
  - **Cams:** windows inside a 3.5 mm edge band (`CAM_BAND`, asserted ≥ 3), outside a Ø20 hub (`CAM_HUB_R`) and a 2 mm web round each through-cut arrow (`CAM_WEB`); the round and snail cams keep a 4 mm spoke through the arrow; corners rounded r 1. Each cam stays one piece (asserted).
  - **Crank disc:** two 110° windows between r 8.5 and r 19 (`DISC_WIN_*`), clear of the arrow (1.9 mm), the knob boss (2.6 mm), the square hole (1.8 mm) and the numbers ring (2.25 mm); all asserted ≥ 1.6 and written to `assembly_checks.json` (`cam_windows`, `disc_windows`).
  - Windows are through-cuts with vertical walls: no overhang, no bridge.
- **Walls:** the side plates, the base and the shaft are 4 mm; the bridge sleeve walls 2.4 mm; the bushing tube is 2.2 mm thick at the square hole's corners (asserted ≥ 1.6).
- **Smallest part:** the bushing, Ø31 flange (31.0 × 31.0 × 8 mm as meshed; asserted ≥ 30.5 so faceting cannot take it under 30 mm).
- **Deviation (rule 23):** the follower's wall reading (5th percentile 0.7 mm) is below the 1.2 mm floor and is checked with `--minwall follower_S=0.6,follower_M=0.6,follower_L=0.6`.
  - **Reason:** the reading comes from rays crossing the engraved scale numbers (0.5 mm deep, 4.5 mm bold digits) on the blade's face; the checker samples by facet, and the digits hold most of the follower's facets. With the numbers removed the same part reads 1.4 mm (checked in development). The blade itself is a solid 6 × 18 mm section.
  - The ticks are staggered (even mm from the left edge, odd mm from the right) so that grooves on each edge are 2 mm apart and leave 1.4 mm lands.
  - The crank disc's 1.41 mm reading (above the floor) comes from the same kind of engraved numbers.

## Fits (rule 25)

**Week 1 fit coupon (rule 28).** The coupon (`print/fit_coupon/`) has ladders only for a marble, a straw and a 10 ml syringe, so it is used as a printer check, not for a direct size. If your coupon holes ran small (each object needed a hole one or more steps larger than its nominal size, i.e. your printer over-extrudes), start with the S variant; if they ran large, the L variant. Here that means the S / L variants of the shaft, follower and bushings: print the S shaft, S bushings and S follower first if your holes ran small, the L variants if they ran large (a part sticks → S, it wobbles → L). No part holds a bought object.
Clearances are diametral. The ±0.15 mm column applies `INTER_MACHINE_VARIATION_MM` to the printed bore, slot or sleeve. No part holds a bought object, so no +0.15 bought-object compensation and no coupon-ladder variant is needed; the S / M / L variants below are the adjustable features, one ladder step (0.15 mm) apart.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| bushing tube turning in the side-plate hole | free / rotating (+0.35…+0.50) | `BUSH_NOM`, `BEARING_FREE` | 16.45 hole on 16.00 tube = +0.45 | +0.30 / +0.60 | **bushing S / M / L** (15.85 / 16.00 / 16.15) |
| shaft in the square holes of the bushings, cams and crank disc | location (+0.15…+0.25) | `SHAFT_NOM`, `KEY_LOC`, `KEY_CHAMFER`, `FIRST_LAYER_CHAMFER` | 8.20 on 8.00 = +0.20 | +0.05 / +0.35 | **shaft S / M / L** (7.85 / 8.00 / 8.15), lead-in on both faces of every square hole (0.6 mm on the top face, 0.4 mm `FIRST_LAYER_CHAMFER` on the bed face, so the shaft also enters easily from the bed side: left bushing flange, crank disc inner face); a cam or the disc too tight or hard to pull off → the S shaft (never force it); a wrap of tape on the shaft if a cam or the disc is loose |
| follower blade in the bridge sleeve | free / sliding (+0.35…+0.50) | `FOLLOW_W`, `FOLLOW_T`, `SLEEVE_FREE` | 18.45 × 6.45 on 18.0 × 6.0 = +0.45 | +0.30 / +0.60 | **follower S / M / L** (−0.15 / 0 / +0.15 on both sizes); 0.8 mm lead-in chamfer at the sleeve top |
| plate tongues in the base slots and the bridge slots | location (+0.15…+0.25) | `PLATE_T`, `TONGUE_LOC`, `TONGUE_W`, `TOP_TONGUE_W`, `TONGUE_CHAMFER`, `FIRST_LAYER_CHAMFER` | 4.20 slot on 4.0 plate = +0.20 | +0.05 / +0.35 | 1 mm lead-in chamfers on the tongue corners and a 0.4 mm lead-in on the bridge slots' bed face (the bridge underside, where the tongues enter); a tongue that still won't seat: check it for a first-layer lip; a strip of tape on the tongue if it wobbles; base rails make the socket 9 mm deep |
| MC-1 crank knob in the disc's knob hole | slip (+0.25…+0.35; not one of the three GUIDANCE §5.3 classes: a rule-23 deviation set by HUMAN_DIRECTIVES 12, Ø 6.0 peg in a Ø 6.3 hole, the same as MC-1) | `CRANK_HOLE`, `CRANK_PEG`, `CRANK_PEG_L`, `KNOB_HOLE_D`, `KNOB_BOSS_D` | 6.30 on 6.00 = +0.30 | +0.15 / +0.45 | **slip fit on purpose:** the knob drops in by hand and lifts out; pulled sideways it pops out instead of snapping. **If the knob falls out too easily, wrap one turn of tape round the peg**, or print the MC-1 `crank_L` (peg 6.15). No tool is needed; without the knob the child turns the disc by its rim (the knob is optional). The hole is blind, 5 mm deep (`KNOB_HOLE_D`) with a 5 mm floor, so the 4.0 mm peg seats fully (asserted) and the knob's Ø12 body rests on the Ø12 boss (`KNOB_BOSS_D`, wall 2.85 mm round the hole), about 0.5 mm proud on the peg's root fillet. The boss sits at r 15 (`KNOB_R`, was 16), so its outer edge stays at r 21, clear of the number 5. Checked on the built disc with `is_inside` probes: hole open all round, ≥ 1.6 mm of boss wall, solid floor |
| shaft axial play | clearance | `SHAFT_PLAY` | 0.6 mm between the finger tab and the left bushing flange | — | none needed (rule 23): play, not a fit; the crank disc and the tab trap the shaft |

## Mechanism checks (`assembly_checks()`)
- **Lift:** round cam r 14 → 30 (lift 16); egg cam rests at r 15 for 160°, then a smooth (harmonic) rise to r 30 and fall, 100° each (lift 15); snail cam r 14 → 30 over one turn with one radial step (lift 16). The follower's rounded tip is modelled exactly: the expected readings at crank numbers 1–8, turning forward, are in `assembly_checks.json` (`readings_crank_1_to_8`). Round 20.7, 15.7, 14.0, 15.7, 20.7, 27.0, 30.0, 27.0; egg 15.5, 15.0, 15.0, 15.0, 15.5, 24.0, 30.0, 24.0; snail 17, 19, 21, 23, 25, 27, 29, then 15 (2 mm per number, then the drop). The drop falls between numbers 7 and 8, so the 8 numbered readings give a snail lift of only 14; just before and just after the drop the reading is 30.0 and 14.5 (`just_before_drop`, `just_after_drop`, lift 15.5), which the booklet asks the 9–12 child to read. A cam put on the square a quarter turn round gives the same list starting 2 numbers later.
- **Pressure angle** (forward direction): round 18.9°, egg 28.4°, snail 8.2°; asserted < 35°. Sleeve friction (μ ≤ 0.4, centred blade, no tilting couple) is under half the follower's weight, so the follower always falls back onto the cam by gravity.
- **Designed jam:** the snail's radial step faces the follower at 90° when turned backwards, so it jams; forwards, the follower falls off the step.
- **The step sits half-way between two key flats** (`SNAIL_STEP_A` = 22.5°), so no numbered crank position puts the step exactly under the tip.
- **Clearances:** every cam clears the base (≥ 6 mm) and the bridge (≥ 10 mm); the crank disc clears the base rails; the shaft tab clears the base while turning; the follower's T-head stays ≥ 8 mm above the sleeve even with no cam (it then rests on the shaft); every scale mark 10–32 is on the blade.
- **Hand room at the crank:** at the bottom of its turn the knob's Ø12 body is 15 mm above the base top (asserted ≥ 12) and 19 mm above the table beyond the base's end, so a hand holding the knob by its outer end clears both; without the knob the child turns the Ø60 disc by its rim.
- **Cam swap:** the shaft (diagonal 11.3 mm) passes through the 16.45 mm plate hole when pulled out; pulling it 44.5 mm by its tab frees the cam.

## Assembly geometry (for the booklet's Build steps)
1. **Frame.** Push both side plates (identical; the little tooth at the top) into the base slots, between the rails. Press the bridge onto the plates' top tongues.
2. **Shaft and cam.** Push a bushing into each plate's hole, flange outside. Hold the round cam between the plates; push the shaft in from the left (tab stays outside the left bushing) through the left bushing, the cam and the right bushing.
3. **Crank disc.** Push the crank disc on the right end, numbers outside, against the right bushing's flange. Slide the cam to the line on the shaft (the follower is 18 mm wide, so ±6 mm is fine).
4. **Follower.** Drop the follower into the bridge's sleeve, numbers to the front; its tip rests on the cam. A one-layer paper dancer goes in the 1.2 mm slit in its head.
- **Reading (9–12):** the number on the follower level with the sleeve top equals the distance from the shaft's centre to the tip, i.e. the cam radius under the tip. Number 1 of the crank disc is read under the plate's index tooth.
- **Forward direction:** clockwise seen from the crank side. Each cam's through-cut arrow reads correctly from either face; it must turn the same way as the crank disc's arrow.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*

Creality K3: stock profile **Generic PLA @Creality K3** (Creality Print system preset, verified 2026-10-27 in `print/compatibility.md`; no reported print yet, because the printer was pre-order only). The grams and hours in §Estimates come from the 0.85 mm-skin volume model and do not depend on the printer; a K3 print report is still outstanding. Every bed is ≥ 250 × 220 mm; the episode fits on 2 plates.
A1 mini (HUMAN_DIRECTIVES 15): stock profile **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process (vendor slicer presets, verified 2026-11-26 in `print/compatibility.md`); printable area 180 × 180 × 180 mm, smaller than the reference beds, so this episode uses the plates in `out/a1mini/` (see the A1 mini section below).

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (rule 35): CAND-174's cardboard box, hot glue and straw bearings are replaced by an original printed frame, square keyed shaft, rotating bushings and printed cams; no geometry, text or images were copied.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (no edge margin). Plate layouts: `out/a1mini/plate_*.3mf` (2 plates; the S/L variants on `out/a1mini/variants.3mf`), top views `plate_*.svg`. More plates than on the reference printers are expected and accepted. Not sliced (Q-004): import each plate in the slicer with the A1 mini 0.4 nozzle profile and check the positions.
