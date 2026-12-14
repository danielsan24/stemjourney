# BI-1 A Drop that Magnifies: print notes

The parametric source is `bi_1.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); assembly results in `checks.json`; the What-to-expect numbers in `oracle.json`; named points for the figures in `features.json` (use frame: phone glass z = 0, camera dot at the origin, +y towards the phone's top edge); the parts and their per-part print settings in `parts.json`. The family prints from the print pack `dist/print/BI-1/`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stage: plate with a 28 mm window, two feet (the plate's sides), slider rails, two end walls, two posts | 1 | `out/stage` | 71 × 82 × 22.5 | PLA | feet (plate underside) on the bed; no supports, no brim | 0.20 mm | stock (15 %) | 15.2 | 0.43 |
| focus slider (M): U, two arms with two ramp lanes each, bridge with letter M | 1 | `out/focus_slider` | 65 × 92 × 14.6 | PLA | bottom on the bed, lanes up; no supports | 0.20 mm | stock (15 %) | 12.3 | 0.34 |
| S slider: arms 0.15 mm narrower, letter S (only if the M slider sticks) | 0 (1 if needed) | `out/focus_slider_S` | 65 × 92 × 14.6 | PLA | bottom on the bed, lanes up; no supports | 0.20 mm | stock (15 %) | 12.2 | 0.34 |
| frame 1: plate, boss with 20 mm film window, four bumps, one dot | 1 | `out/frame_1` | 65 × 32 × 6.0 | PLA | top on the bed, boss and bumps up | 0.20 mm | stock (15 %) | 4.0 | 0.11 |
| frame 2: the same, two dots | 1 | `out/frame_2` | 65 × 32 × 6.0 | PLA | top on the bed, boss and bumps up | 0.20 mm | stock (15 %) | 4.0 | 0.11 |
| stripe frame: the same, 19 ribs 1.0 mm apart across the window | 1 | `out/stripe_frame` | 65 × 32 × 6.0 | PLA | top on the bed, ribs up (they bridge 20 mm) | 0.20 mm | stock (15 %) | 4.4 | 0.12 |
| drop stick: 90 mm, end 1 round 4 mm tip (one dot), end 2 1.5 mm tip (two dots) | 1 | `out/drop_stick` | 90 × 8 × 4.0 | PLA | flat on the bed | 0.20 mm | stock (15 %) | 2.2 | 0.06 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **41.3 g** (hard cap 90; design ≤ 72) | **1.31 h** (hard cap 5; design ≤ 3.6) |

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 %, layer height 0.2 mm. The frames and the drop stick are thin, so they come out solid at these settings; per-part settings are in `parts.json`.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` with the print settings line above. Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Every gram and hour here is a model estimate; nothing has been printed.
- **Solid masses** (volume × 1.24 g/cm³, the upper bound): stage 19.1 g, focus slider 16.9 g, frames 4.3 / 4.3 / 4.4 g, drop stick 2.9 g.

## Mesh checks (`check_mesh.json`)
- Every part one body, watertight, flat on the bed, no supports, no brim.
- Overhangs: none over 45°. Bridges: the stripe frame's ribs span the 20 mm window (the cap); the dot marks on the frames' bed face are 3.2 mm spans; the stage window is open to the bed.
- Walls: stage plate 2.4 mm, end walls and posts 3 mm, rails 1.6 mm, slider base 1.6 mm under 3.5 mm lanes (focus slider M: the mesh check's 0.38 mm minimum is not a wall: it is the narrow wedge between two strokes of the letter M, inside the 0.8 mm deep cut on the bridge top, located by ray at x ±1.0 to 1.3 mm, y −5.3 to −6.7 mm, z 3.2 to 4.0 mm; named rule-23 deviation, cosmetic, no load, and the S slider's letter has none, min 1.01 mm; every load-bearing wall of the slider is 1.6 mm or more), frame plate 2 mm, boss wall 3 mm, stripe ribs one 0.5 mm line, 0.6 mm thick (rule-23 deviation, `--minwall stripe_frame=0.5`: the ribs are the 1 mm scale itself and carry no load; the frame around them is 2 to 3 mm). Drop stick end 2 is 1.5 × 1.5 mm for 6 mm: the one part that can snap (inspect before every session; a snapped tip is a small piece: bin it, reprint the stick).
- Every part is at least 30 mm long (smallest: drop stick 90 × 8 mm; frames 64 × 32 mm).

## Fits (one row per fit in `bi_1.py`)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| slider arm between its rails | free (sliding) | `ARM_CLEAR` 0.45 total; `VARIANT_STEP` 0.15 | M 0.45 mm, S 0.60 mm | M 0.30 / 0.60; S 0.45 / 0.75 | S slider (arm 0.15 narrower, letter S) |
| frame between the end walls (x) | free | `FRAME_CLEAR` 0.45 each side | 0.45 | 0.30 / 0.60 | tape shim on the frame end if it rattles |
| frame between the posts (y) | free | `FRAME_CLEAR` 0.45 each side | 0.45 | 0.30 / 0.60 | tape shim |
| boss in the stage window | clearance only | `WIN_CLEAR` 1.0 each side | 1.0 | 0.85 / 1.15 | none needed |
| frame pads over the lanes | clearance | `BUMP_H` 2.0 | 1.375 min over the travel (asserted ≥ 0.5) | — | none needed |
No snap fit, no press fit: every part lifts off by hand.

## Assembly geometry and the mechanism (checked in `assembly_checks()`)
1. The phone lies flat, screen up. Put the stage on the screen so the camera dot shows in the middle of the window and both feet (the plate's two sides) lie on the glass. On a 62 mm phone each foot lies 15.5 mm on the glass (85 mm: 21.7 mm); the camera dot may sit up to 7.5 mm off the phone's centre line on a 62 mm phone.
2. Slide the focus slider's arms between the rails from the -y side (the side away from the phone's top edge), letter up.
3. Put a frame in, dots up, boss down, between the end walls and the posts. Its four bumps sit on the lanes; lane B is lane A shifted 12 mm, so the frame stays level at every push (asserted on the solids at five positions).
4. Slider all the way out: film 2.0 mm above the glass. All the way in (the bridge stops against the post): film 15.0 mm. Lift 0.25 mm per mm of push, 52 mm of push (stage 1 planned 0.12 mm per mm; see spec §8).
5. Model (`model.py`, nominal): sharp at 9.0 mm (end 1) and 3.7 mm (end 2), inside the 2–15 mm range; all the way in, both are blurred (the designed failure).
6. Stripe frame: 19 ribs, pitch measured on the solid 1.00 mm.
7. Drop stick tips from the solid: end 1 round 4.0 mm, end 2 1.5 × 1.5 mm.
8. The screen picture stays visible (K r2): the plate covers the screen from 22 mm above to 24 mm below the camera dot; below it the screen is open 42.3 mm wide between the rails, except the slider's 11 mm bridge band (82.5 to 71.5 mm below the dot all the way out, 30.5 to 19.5 mm all the way in). At the end 2 sharp position the open band between the plate and the bridge is 40.7 mm tall, more than one stripe gap (end 2 up to 26 mm). The same on 62 and 85 mm phones: the stage and slider do not change with the phone; a wider phone only adds screen outside the rails. Not measured on a phone (model).
**Raised load and retention (model estimate, not bench-tested):** the frame rides up to 15 mm above the glass; it is held sideways by the end walls and posts, which stand at least 1.5 mm above the frame top at full lift, and lifts out upwards only. A sideways push of about 0.56 N at the frame top (full lift, 62 mm phone) tips the whole set over a foot's outer edge. The set's centre of mass stays on the phone side of the top edge (y = −25 mm out, −3 mm in; top edge assumed ≥ 6 mm from the camera dot); the slider's centre of mass stays over the stage's plate and strips at both ends of the travel.

## What to expect (`oracle.json`, model estimate)
Stripe gap with end 1: about 5 to 10 mm (nominal 6.9); with end 2: about 12 to 26 mm (nominal 17.2); stripes printed 1 mm apart. Each assumption of `model.py` over its range, one at a time.

## Print quantities per file
- `stage`, `focus_slider`, `frame_1`, `frame_2`, `stripe_frame`, `drop_stick`: ×1 each.
- `focus_slider_S`: ×0; print it only if the M slider sticks in the test fit.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The longest part, the drop stick (90 mm) and the focus slider (92 mm), fit the full 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-267: Kitware blog "DIY microscopy: water drop on an iPad", licence not stated; The Naked Scientists "Drop magnifier", ©): idea only, no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice the plates in `dist/print/BI-1/` with the settings line; replace the model estimates.
- **Test fit right after printing (2 min):** slide the M slider all the way in and out with a frame on it; it must move with one finger and the frame must rise without tilting. If it sticks, print the S slider.
- **Bench test:** a drop from each end of the drop stick on a phone's camera, focused with the slider; check the stripe gaps against the oracle.
