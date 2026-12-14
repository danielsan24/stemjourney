# OP-1 Upside-down Window: print notes

The parametric source is `op_1.py` (build123d). Every fit, wall and clearance is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`, the named points for the figures in `features.json`, the parts in `parts.json`. The family prints from the print pack `dist/print/OP-1/` (written by `tools/print_pack.py`).

**Four parts:** the tube (a plain square tube, 50 × 50 mm outside, open both ends; a later station reuses it as a body), the viewer (a sleeve that holds the paper screen on the tube's back end, a viewing tube and a rounded rim for one eye), lid 1 (2.5 mm hole, numeral 1) and lid 2 (8 mm hole, numeral 2). No words on any part: numerals and size letters only.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tube: plain square tube, open both ends (kept for a later station) | 1 | `out/tube` | 50 × 50 × 63.8 | PLA | on end, either end down (no supports) | 0.20 mm | stock (15 %) | 18.1 | 0.51 |
| viewer: sleeve over the paper, viewing tube, rounded rim | 1 | `out/viewer` | 60 × 60 × 90.0 | PLA | sleeve down, rim up (no supports) | 0.20 mm | stock (15 %) | 32.3 | 0.90 |
| lid 1: 2.5 mm hole, numeral 1 | 1 | `out/lid_1` | 53 × 53 × 9.2 | PLA | outer face down, skirt up (no supports) | 0.20 mm | stock (15 %) | 6.8 | 0.19 |
| lid 2: 8 mm hole, numeral 2 | 1 | `out/lid_2` | 53 × 53 × 9.2 | PLA | outer face down, skirt up (no supports) | 0.20 mm | stock (15 %) | 6.8 | 0.19 |
| viewer L (L set: only if the viewer will not slide on) | 0 | `out/viewer_L` | 60 × 60 × 90.0 | PLA | sleeve down, rim up | 0.20 mm | stock (15 %) | 32.5 | 0.91 |
| lid 1 L (L set: only if a lid will not slide on) | 0 | `out/lid_1_L` | 53 × 53 × 9.2 | PLA | outer face down | 0.20 mm | stock (15 %) | 6.9 | 0.19 |
| lid 2 L (L set: only if a lid will not slide on) | 0 | `out/lid_2_L` | 53 × 53 × 9.2 | PLA | outer face down | 0.20 mm | stock (15 %) | 6.8 | 0.19 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **64.0 g** (hard cap 90; design ≤ 72) | **1.94 h** (hard cap 5; design ≤ 3.6) |

**Filament:** black or another dark PLA for every part (spec 7): a pale tube or viewer lets light through its 1.2 mm walls and greys the picture (help row "A glow through the walls").

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). No slicer is installed in the build environment (`QUESTIONS.md` Q-004). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. **Print tier: light** (0 points), about 64.0 g and 1.94 h, 11.1 % under 72 g (fx-r5-OP-1-3: the lid pads widened to carry the size letter beside the numeral, +0.3 g in all; tier unchanged). Stage 1's hand estimate was 59 g / 1.7 h; the difference is the viewer (32 g, not 27 g: a 1.6 mm sleeve wall that carries the rib and the letter, and the taller inside step that keeps its corners at 45°) and the ribs and pads. No shrink pass was needed.
- Every wall is already at the minimum (1.2 mm, 1.6 at the sleeve); the parts are thin shells, so there is nothing to window out without letting light in.
- Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part. The L set, if the test fit asks for it, adds about 46 g and 1.3 h (viewer L and both L lids; print only the one that is tight).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim.
- **Overhangs:** none over 45°. The viewer's inside step (sleeve 50.65 → viewing tube 46) rises `STEP_K` = √2 mm per mm inwards, so the flats are at 35° and the corners at 45° (a plain 45° step put the corners at 55°: the first export failed on this and was changed). The rim's outer flare is 45° on the flats and the corners (its corner radius grows with it). The ribs have 45° lead-ins at the bed end. Hole countersinks and the rim's inside open upwards (no overhang).
- **Bridges:** the only flat ceilings are over the cut numerals on the lids' outer faces. `check_mesh.json` measures the widest bridge span at 3.7 mm (lid 1) and 6.0 mm (lid 2), both at z 0.6 mm and far under 20 mm.
- **Size:** largest part the viewer, 60 × 60 × 90 mm. Inside the 170 mm envelope; every part ≥ 30 mm in two directions (lids 53 × 53 × 9.2), so no small part.
- **Walls:** p05 1.2 mm on every part (tube, lids, viewer). All walls are 1.2 mm except the viewer sleeve (1.6) and the rim band (4 mm at the top, rounded). Nothing carries load (GUIDANCE 5.3: ≥ 1.2 for walls that carry no load). No rule-23 deviation. The lid face is 1.2 mm; under the numeral an inside pad (`PAD_T` 0.8, 22 × 14 mm) keeps 1.4 mm of plastic under the 0.6 mm cut, so the numeral does not let light in. The size letter (M or L, 5 mm) is cut 0.6 mm into the same pad from the inside, beside the numeral (`VAR_X` 7.5 mm from its centre; the numeral strokes reach 3.0 mm, the letter starts at 5.5 mm), so no point of the face has a cut on both sides: 1.4 mm under every cut (fx-r5-OP-1-3; round 3 found the letter over the numeral, 0.81 mm left). `check_mesh.json` lid wall p01: 1.2 mm on all four lids (was 0.81); the few thinner readings are sideways rays across the 0.6 mm-deep strokes of the cut marks and the rib tips, not the face. The viewer's size letter is cut 0.6 mm into the 1.6 mm sleeve wall, which leaves 1.0 mm there; it is below the stop, not on a light path to the screen, and it prints as a normal cut mark.

## Fits (rule 25)
Clearances are diametral, across the flats of the square. The ±0.15 mm columns apply the printer variation to the opening and, separately, to the tube. Paper is a household object: 80 gsm printer paper, `PAPER_T` 0.10 mm per layer (spec 7). **Fit coupon:** the Week 1 fit-gauge coupon (`print/fit_coupon/print_notes.md`) sets no size here: no part receives a bought object in a bore; every fit is printed-to-printed (spec §8), so the variants are the L set and the tape shim, not S/M/L. **Paper and the +0.15 mm bought-object compensation:** not added. The paper is a sandwiched sheet whose thickness is counted in `VIEW_CLEAR` (2 × `PAPER_T`), not a part pushed into a bore; thin card at 0.25 mm still leaves +0.15 mm at nominal. Paper weights up to about 120 gsm (0.15 mm a layer) keep the worst-corner rib press within the 1.5 % strain check (0.275 + 0.05 mm per side: about 0.9 %); heavier card is not used (the Needed row says thin printer paper).

| joint | class | parameter(s) | nominal (M) | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| lid skirt over the tube (front end) | free/sliding (+0.35…+0.50), with a light rib press | `TUBE_OUT` 50.0, `LID_CLEAR` 0.45 (skirt inside 50.45), `RIB_H` 0.35, `RIB_W` 4, `LID_SKIRT` 8 | +0.45; ribs press 0.125 mm per side | opening −0.15: +0.30, ribs 0.20; +0.15: +0.60, ribs 0.05. Tube +0.15 with opening −0.15: +0.15, ribs 0.275 (still goes on; the L set if it is too stiff) | **L set** (+0.20: skirt 50.65); **tape**: one layer round the tube end if a lid falls off |
| viewer sleeve over the tube + paper (back end) | free/sliding (+0.35…+0.50) over tube and one paper layer each side, light rib press | `VIEW_CLEAR` = 0.45 + 2 × `PAPER_T` (sleeve inside 50.65), `RIB_H` 0.35, `SLEEVE_L` 12 | +0.45 after the paper; ribs press 0.125 per side (they also hold the paper flat) | as the lid row, with the paper counted. Thin card (0.25 mm) instead of paper still leaves +0.15 at nominal | **L set** (+0.20: sleeve 50.85); **tape** on the tube end if loose |
| paper corners in the sleeve | corner relief, not a fit | `INNER_R` 1.0 (skirt and sleeve inside corners) against `TUBE_R` 3.0 (tube outside corners), `PAPER_PLEAT` 3 | 1.08 mm of room along the diagonal at the worst printer, for a 3-layer folded paper corner (0.3 mm) | lid corners 0.93 mm | – |
| viewer stop | stop | 45-degree inside step, `STEP_K` √2 | the tube's end (with the paper) rests on the step 0.3 mm above the sleeve's end: hole to screen 65.0 mm (`S_SCREEN`), eye (rim top) to screen 77.7 mm | – | – |
| lid stop | stop | `LID_FACE_T` 1.2 | the tube's end rests on the lid's face round the inside pad (the pad sits inside the tube's bore) | – | – |
| the holes (not fits: they are the variable) | – | `HOLE_1` 2.5, `HOLE_2` 8.0, `HOLE_LAND` 0.4, `BED_CH` 0.4 | 2.5 / 8.0 mm at a 0.4 mm land just inside the outer face; 0.4 mm bed chamfer outside, 45° countersink inside (thin edge) | first-layer squish closes a printed hole by up to 0.4 mm (`model.py` d_small 2.1–2.6): the sharpness difference stays clear in every case (`expected.md`) | – |

**Ribs (retention, brief §2.8): a compliant rib feature, not a rule-25 press-fit class.** The worst-corner press (0.275 mm a side, 0.55 mm diametral) lies outside every rule-25 fit class by design: it is a flexing rib on a thin wall, checked by strain, not a class violation. The lids and the viewer are removable parts next to the child's hands and face, so a loose slide alone is not enough: two thin vertical ribs (0.35 mm high, 4 mm wide) on opposite inside walls of each skirt and sleeve press lightly on the tube; the 1.2 mm skirt wall flexes. Strain at the largest press (0.275 mm, tube large and opening small): 0.77 % (≤ 1.5 % across layers). The ribs touch the tube in every printer corner except opening large with tube small, where the lid is a plain slide and the tape is the fix. **Undone by fingers:** pull the lid or the viewer straight off. No snap fits.

## Assembly geometry (booklet steps 1–4; checked in `assembly_checks()`)
1. Lay one paper square flat over one end of the tube (the back end).
2. Push the viewer, sleeve first, over the paper and the tube end until it stops; the paper folds down the four sides of the tube under the sleeve (about 3 mm shows below it).
3. Check the paper is flat across the tube end: that is the screen.
4. Push lid 1 or lid 2 over the other end (the front end) until it stops.
Checked numerically: every fit at nominal and ±0.15 for M and L; rib press and strain; corner relief for the paper; the tube bore open and its walls solid; each hole open at its drawn size with solid round it; the ribs present on the exported solids; the inside pad clear of every line from the hole to the screen's edge; the posed assembly (lid, tube, viewer) without overlaps (ribs excluded: they press by design, 0.125 mm per side); mass sanity against `check_mesh.json` (64.0 g, ≥ 10 % under 72 g); the lid's size letter clear of the numeral's footprint (≥ 1 mm) and on the pad.

**Raised loads (brief §2.8):** none. The camera is held in the hands; nothing stands on anything, so there is no tipping push to compute.

## What to expect (from `oracle.json`, model estimate)
`oracle.json` runs `experiments/OP-1/model.py` at its nominal values with s (65.0 mm) and the holes (2.5 and 8.0 mm) from `op_1.py`, the same as planned, so the stage-1 numbers stand: a 1.2 m window 4 m away gives a picture about 19.5 mm tall, 1 m away about 78 mm, with both lids; one point of the window lights a spot about 2.5 mm wide with lid 1 and 8.2 mm with lid 2; lid 2 is about 10.8 times brighter. Every length from the hole (the lid's outer face). The CAD's eye-to-screen distance is 77.7 mm, so the viewer's back opening is seen at 16.5° from the screen (`model.py` assumes 17°, slightly more stray light: its numbers are on the safe side). Effect size modelled, not bench-tested.

## Print quantities per file
- `tube`, `viewer`, `lid_1`, `lid_2`: ×1 each, always (one plate on a 220 mm bed: `dist/print/OP-1/bed_220mm/plate_1.3mf`; the print pack is the only copy of the 220 mm plate, `cad/out/` holds the 180 mm plates in `bed_180mm/`).
- `viewer_L`, `lid_1_L`, `lid_2_L`: ×0; only the part that the test fit finds too tight (`dist/print/OP-1/bed_220mm/fit_variants.3mf` holds all three; the single files are in `dist/print/OP-1/single_parts/`).
- Print pack: `dist/print/OP-1/` — `bed_220mm/` 1 plate, `bed_180mm/` 1 plate, `single_parts/`, `HOW_TO_PRINT.md`.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, at 0.20 mm layers and the profile's default walls:
- Bambu Lab A1 (https://bambulab.com/en/a1/tech-specs): **Generic PLA @BBL A1**
- Bambu Lab P2S (https://bambulab.com/en/p2s/specs): **Generic PLA @BBL P2S**
- Prusa CORE One+ (https://www.prusa3d.com/product/prusa-core-one/): **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3 (https://store.creality.com/products/k3-multi-material-multicolor-3d-printer): **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini (https://bambulab.com/en/a1-mini/tech-specs): **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

Print each part as in the files: tube on end, viewer sleeve down and rim up (the rim is the last layers, so it is smooth), lids outer face down. No supports, no brim. The walls are 1.2 mm: keep the profile's default of at least two wall lines.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini (https://bambulab.com/en/a1-mini/tech-specs): native fit. The largest part, the viewer (60 × 60 × 90 mm), fits the A1 mini's full 180 × 180 × 180 mm printable area; all four parts fit one plate: `dist/print/OP-1/bed_180mm/plate_1.3mf` and `fit_variants.3mf`. Not sliced. (The CAD export writes the L set as `cad/out/bed_*/variants.3mf`; the print pack renames it `fit_variants.3mf`, the name the booklet uses.)

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-233, see spec.md §11: ANU Science "Make a pinhole camera" (https://science.anu.edu.au/engagement/science-lab-experiments-home-school/make-pinhole-camera) and KiwiCo "Wearable solar viewer" (https://www.kiwico.com/diy/stem/quick-easy-experiments/wearable-solar-viewer) were read for understanding only): no geometry, text or images copied. No outside dimension or method is used in `op_1.py`.

## Needs a human
- **Slicer run (round 2, judge A; Q-004):** slice `cad/out/bed_180mm/plate_1.3mf` and `dist/print/OP-1/bed_220mm/plate_1.3mf` with Generic PLA @BBL A1 / @BBL A1M at 0.20 mm, in the declared orientations, and replace the model estimates (grams, hours) in `check_mesh.json`, this file's Estimates, the spec and the booklet with the sliced figures. Until then every gram and hour is a model estimate.
- **The 2-minute adult test fit (booklet p2, right after printing, so a reprint is done before session day):** push lid 1 and lid 2 onto one end of the tube, then the viewer over a paper square on the other end. Each should slide on by hand and stay on when the tube is tipped. Too tight to push on by hand: never force; print that part's L version. Falls off: one layer of tape round that end of the tube.
- **Bench test of the fit (round 2, judge A):** the compliant-rib press (0.125 mm per side) sits outside the rule-25 fit classes, so it is modelled, not verified. Print the lids and the viewer once and record: the printer, whether M or L was needed, and for each part whether it slides on by hand and stays on when tipped, with and without the paper square.
- **Light-tightness:** look into the viewer with the lid on and the room lit, tube pointed at a dark wall: the screen should be dark. A glow means the filament is too pale (wrap the tube and viewer in foil with the ends bare, or reprint darker; pale lids are always reprinted dark).
- **Bench test of the effect:** with lid 1 and lid 2, at a window from 1 to 4 m, rim round one eye, other eye covered, after about 20 s: lid 1 dimmer and sharper, lid 2 brighter and fuzzier, both upside down and the same size (`expected.md`). Also the planned failure: grey from a hand away.
- **Rim comfort:** rest the rounded rim round a child-sized eye socket; it should not press on the nose. The rim is 60 × 60 mm outside, the opening 52 mm at the top. **Rim seal (round 1, judge K):** with a child's face, does the flat square rim close round the eye, or does light come in at the side near the nose? Record it. If light gets in on most faces, add a nose notch in `cad/op_1.py` (viewer rim); until then the booklet's recovery is a grown-up's hand cupped round the rim (page 9 row 'Light at the side of the rim?', page 3).
- **Foil on a pale print (round 1, judge B):** print a pale tube and viewer, wrap them in one layer of foil (ends bare), and check that lid 1's picture is seen as with dark parts (`model.py` glow() predicts contrast 3.2 against 3.1 dark). Check that the lids and viewer still slide on over the bare ends. Untested model fix (round 3, judge B #9): until this test is recorded here, the page 9 foil row rests on `model.py` only; if the picture is not seen, replace the row with the reprint-dark rule and drop foil from page 2 and spec §8.
- **Hole check at the test fit:** each lid's hole is open and round when held to the light; a closed or ragged hole is reprinted, never poked open (booklet page 2).
