# BI-2 Window on a Seed: print notes

The parametric source is `bi_2.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); assembly results in `checks.json`; the What-to-expect numbers in `oracle.json`; named points for the figures in `features.json` (viewer coordinates: front face z = 0, window centre at the origin, x right, y up, z towards the viewer); the parts and their per-part print settings (with the water line) in `parts.json`. The family prints from the print pack `dist/print/BI-2/`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| window frame: front plate with 90 × 90 mm window, cut grid in mm (a line every 2 mm), bean line, up arrow; ring wall (pocket 104 × 104 mm, 16 mm free depth); right flange for the clips | 1 | `out/frame` | 122 × 110 × 22.2 | PLA | front face (grid) on the bed, pocket up; no supports, no brim | 0.20 mm | 15 %, 3 walls | 43.5 | 1.22 |
| back plate (M): 3 × 3 lattice, two spring beams with snap bumps, letter M | 1 | `out/back_plate` | 105 × 104 × 3.0 | PLA | flat on the bed | 0.20 mm | 15 %, 3 walls | 15.1 | 0.42 |
| S back plate: bumps 0.15 mm smaller, letter S (only if the M plate will not snap in) | 0 (1 if needed) | `out/back_plate_S` | 105 × 104 × 3.0 | PLA | flat on the bed | 0.20 mm | 15 %, 3 walls | 15.1 | 0.42 |
| stand: slot for any frame edge, two feet | 1 | `out/stand` | 90 × 100 × 13.0 | PLA | feet on the bed, slot up | 0.20 mm | 15 %, 3 walls | 16.6 | 0.47 |
| day-marker clip 1: C-clip, pointer jaw, raised digit 1 | 1 | `out/clip_1` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 2: C-clip, pointer jaw, raised digit 2 | 1 | `out/clip_2` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 3: C-clip, pointer jaw, raised digit 3 | 1 | `out/clip_3` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 4: C-clip, pointer jaw, raised digit 4 | 1 | `out/clip_4` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 5: C-clip, pointer jaw, raised digit 5 | 1 | `out/clip_5` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 6: C-clip, pointer jaw, raised digit 6 | 1 | `out/clip_6` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| day-marker clip 7: C-clip, pointer jaw, raised digit 7 | 1 | `out/clip_7` | 35 × 12 × 6.6 | PLA | flat (U shape), digit up | 0.20 mm | 15 %, 3 walls | 1.5 | 0.04 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **85.4 g** (hard cap 90; design ≤ 72) | **2.69 h** (hard cap 5; design ≤ 3.6) |

Print settings: wall loops 3, top shell layers 5, bottom shell layers 4, sparse infill 15 %, layer height 0.2 mm, no supports, no brim. Water: no printed part needs to be watertight; the sealed cling-film pouch holds the water and no printed part touches standing water (wipe the frame dry after use).

## Estimates
- **The rows add up to the total:** window frame 43.5 g + back plate 15.1 g + stand 16.6 g + seven clips 10.2 g (7 × 1.46 g) = 85.4 g, every row with the print settings line above (`bi_2.py --notes`, run after `tools/notes_table.py`). Hours: the rows give 2.39 h; the total adds 0.15 h a plate for 2 plates. The estimator counts 2 plates by area, to be careful; the print pack puts all parts on 1 plate of a 220 mm bed, or on 3 plates of the A1 mini. The S back plate, if you need it, is 15.1 g more.
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` with the print settings line above. Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Every gram and hour here is a model estimate; nothing has been printed.
- **Tier: medium** (85.4 g / 2.69 h, under the 90 g / 5 h hard cap). Shrink pass: back plate lattice 4 × 19 mm windows -> 3 × 27 mm, clips 8 -> 6 mm wide, stand feet 110 -> 100 mm and a 60 mm window in the slot floor: 96.7 g -> 86.0 g (the round-1 fit changes: 85.4 g). Not done (would weaken it): thinner ring wall (it carries the snap grooves), shallower pocket (the 12 mm bean needs the 16 mm free depth).
- **Solid masses** (volume × 1.24 g/cm³, the upper bound): frame 44.4 g, back plate 15.1 g, clip 1.5 g each, stand 17.0 g.

## Mesh checks (`check_mesh.json`)
- Every part one body, watertight mesh, flat on the bed, no supports, no brim. Overhangs: none over 45° (snap bumps, grooves and the window's first-layer chamfer have 39° flanks).
- Walls: front plate and flange 2.4 mm (1.2 mm left at the bevelled flange edge), ring wall 2.8 mm (1.7 mm behind each snap groove), back plate ribs 6 mm, spring beams 2.0 mm, clip jaws 2.0 mm (pointer) and 1.6 mm (back, the spring), stand walls 3 mm. Rule-23 deviations, each with its alternative:
  - `--minwall frame=0.8`: the lands between the cut grid lines and round the digits (1.2 mm between two lines; marks only, no load). The grid has one line every 2 mm, 0.8 mm wide, so no land is narrower than three nozzle lines; the digits are stencil digits, so the first layer has no loose island (checked on the mesh at z = 0.1 mm: one closed region). If a line still fills in, scrape nothing: go over the 10 mm lines and numbers with a fine marker, or tape a strip of paper beside the window and copy the lines from the bottom grid. Stencil bridges in the digits 0, 6, 8 and 9 are now 0.8 mm (were 0.5). What `check_mesh.json` still reports below 0.8 mm (p01 0.74, min 0.12 mm; a sampled ray estimate) is, located on the mesh: (1) the acute inner corners where two cut strokes meet (cut numbers and marks near the frame edges, at at x 53 / y -14, x 52 / y -46, x -44 / y -51, x -13 / y -50, x 37 / y -50, x 53 / y 36 in part coordinates), only in the first 0.4 mm (two layers) on the front face; (2) the ends of the 0.8 mm grid lines where they meet the 0.4 mm first-layer window chamfer. Both are cosmetic: no load passes through them, the slicer merges or drops a tip under one line width, and the worst outcome is a slightly rounded digit corner. The load-carrying walls (front plate 2.4 mm, ring wall 2.8 mm, 1.7 mm behind each groove) are untouched.
  - `back_plate=0.75`: the flat tip of each snap bump, backed by the 2 mm beam. Alternative: a strip of tape on the plate's edge holds it without the bumps. Located on the mesh: the values below 0.75 mm (p01 0.58, min 0.28 mm) are all inside the cut letter M in the plate's corner (part coordinates about x -48 to -51, y -49 to -51, the top 0.4 mm): the acute V where the M's middle strokes meet and the stroke ends. Cosmetic: the letter is 0.6 mm deep, carries no load and only tells M from S; the worst outcome is a filled-in V. The snap beams (2.0 mm) and ribs are untouched. The S plate passes (p01 0.75).
  - `clip_n=0.6`: the raised digit's strokes; no load. Alternative: write the digit on the tab with a marker.
- Every part is at least 35 mm long (smallest: clip 35 × 12 mm).

## Fits (one row per fit in `bi_2.py`)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| back plate in the pocket | location | `BP_CLEAR` 0.20 each side | 0.40 total | 0.70 / 0.10 | S back plate; tape |
| back plate snap (M) | snap, in-plane beam | `SNAP_BUMP` M 0.90, `SNAP_GROOVE` 1.0, `SNAP_L` 40, `SNAP_BEAM_T` 2.0 | 0.70 deflection, strain 0.52 % | 0.40 / 1.00; strain 0.30 / 0.75 % | S back plate (bump 0.75, letter S); a strip of tape on the plate edge if it falls out |
| back plate snap (S) | snap | `SNAP_BUMP` S 0.75 | 0.55, strain 0.41 % | 0.25 / 0.85 | tape strip on the plate edge |
| clip on the flange | spring clip, outside the press class on purpose: the thin back jaw bends, so the clip holds on a loose print and still goes on over a tight one | `CLIP_INTERF` 0.35 (`CLIP_GAP` 2.05 on the 2.4 flange), back jaw 9 mm long, `CLIP_BACK_T` 1.6; lead-in: `FLANGE_CH_B` 0.8 + `CLIP_TIP_CH` 0.8 = 1.6 mm over the flange's edge, `FLANGE_CH_F` 0.4 + `FLANGE_CH_B` 0.8 = 1.2 mm at its ends | 0.35, strain 1.04 %, slide about 5 N | 0.05 / 0.65; strain 0.15 / 1.93 % (along layers, ≤ 3 %); slide about 1 / 10 N | loose: tape inside the back jaw. Tight: start it at the flange's top or bottom corner, where both faces are bevelled (the grown-up does it once; after that it slides); still too tight: reprint the clips with `CLIP_INTERF` 0.20 |
| frame edge in the stand slot | free | `STAND_CLEAR` 0.60 (`SLOT_W` 22.80 on the 22.2 frame depth) | 0.60 | 0.90 / 0.30 | the frame rocks: a folded strip of paper between the frame and the slot wall; tight (not expected, 0.30 mm is left at +0.15): reprint the stand with `STAND_CLEAR` 0.75 |
| pocket for the pouch | clearance (bought items) | `FREE_D` 16.0, pocket 104 | 12 mm bean + 2 mm paper + film = 14.04 mm: 1.96 mm spare | — | a fold of dry kitchen roll behind the pouch for small beans |

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** print and check it first. No part here holds a marble, a straw or another ladder object, so the coupon chooses no size directly; the back plate's test snap does that (M, or S if it will not go in). The coupon still warns you. If your marble or straw needs a hole one step larger than its name says, your printer prints tight: expect the S back plate, and start each clip at the bevelled corner of the flange. If it fits a step smaller, your printer prints loose: use the M back plate, with a strip of tape on its edge if it falls out, and tape inside a clip's back jaw.

Undoing by fingers: the back plate comes out by hooking a finger in any lattice window and pulling straight back (the bumps ride out over the groove flanks); a clip slides off the end of the flange; the frame lifts out of the stand.

## Assembly geometry (checked in `assembly_checks()`)
1. The window is 90 × 90 mm (measured on the solid). The left grid reads 0 at the window's top edge to 90 at the bottom; the bottom grid reads 0 at the left to 90. One line every 2 mm, a longer line and a number every 10 mm; the odd millimetres are read between two lines.
2. The bean line is 25 mm below the window's top edge (65 mm of window below it for the root).
3. The pouch (at most 100 × 100 mm) goes in the pocket behind the window: 104 × 104 mm, 16 mm free depth to the seated back plate. Largest bean (20 × 12 mm soaked; four in a row need 80 of the 90 mm) + paper + film: 14.04 mm, 1.96 mm spare. A small bean (6 mm) leaves about 9 mm: fold dry kitchen roll behind the pouch so the beans stay against the window.
4. The back plate snaps in behind the pouch: posed solids do not intersect; pulled 1 mm back it runs into the groove flanks (held).
5. Clips slide on the right flange; the pointer tip reaches x = 45.1 mm (the window edge is 45.0); the back jaw clears the ring wall by 3.3 mm. With the pointer jaw in front, the raised digit faces up and is upright for a reader in front (`clip_posed()`, checked in `assembly_checks()`).
6. The stand holds the frame upright (bottom edge in the slot) or turned a quarter turn (left edge down): no collision in either pose; the frame edge sits 10 mm deep and lifts out upwards only.
**Raised load and retention (model estimate, not bench-tested):** frame + back plate + pouch (about 25 g, assumed) + 3 clips, in the stand: a push of about 0.35 N at the frame's top edge tips it over a foot end. It holds no water and nothing hot; if it tips, the pouch stays sealed in the pocket (the back plate is snapped). Keep it on a table away from the edge.

## What to expect (`oracle.json`, model estimate)
Window 90 mm (from the solid); root grows about 5 to 15 mm a day (model.py range, assumed, not measured); the window is turned when the root is about 20 mm long.

## Print quantities per file
- `frame`, `back_plate`, `stand`: ×1 each.
- `clip_1` … `clip_7`: ×1 each (seven clips).
- `back_plate_S`: ×0; print it only if the M back plate will not snap in during the test fit.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The longest part, the window frame (121.6 × 109.6 mm), fits the full 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-282: KidsGardening "Seed viewer", licence not stated; Little Bins for Little Hands, ©; Penn State Extension, ©): idea only, no geometry, text or images copied. The three source URLs are in `experiments/BI-2/spec.md` §11. No outside dimension.

## Needs a human
- **Slicer run:** slice the plates in `dist/print/BI-2/` with the settings line; replace the model estimates.
- **Test fit right after printing (2 min):** snap the M back plate into the empty frame and pull it out again by a lattice window. If it will not go in, print the S back plate; if it falls out, put a strip of tape on its edge. Slide each clip on from the flange's top corner and along it: it must stay where it is left (if it slides down, tape inside the back jaw; if it is hard to start, the grown-up starts it at the bevelled corner). Stand the frame in the stand, on its bottom edge and on its left edge: if it rocks, a folded strip of paper in the slot.
- **Bench test:** a sealed pouch with four soaked beans in the frame for a week; check the 16 mm pocket with the largest bean.
