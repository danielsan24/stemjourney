# MA-3 Where Will the Lentils Fall?: print notes

The parametric source is `ma_3.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); fits, heights, strains and capacities in `checks.json`; the booklet numbers in `oracle.json` (the stage-1 model run with the CAD's 7 rows and 8 bins); named points for the figures in `features.json` (board frame: x across the face, bin 1 at −x; y up the board from its bottom edge; z out of the face towards the child; the table is at y = −5 when the board stands in its feet); parts and per-part settings in `parts.json`. The family prints from the print pack `dist/print/MA-3/`.

**Printed parts (4 kinds, 5 pieces):** board ×1, guard ×1, foot ×2, pointer ×1. Variants guard_L, foot_L and pointer_L are printed only if needed (Fits). No words on any part; the bin numbers 1–8 and the variant letters are cut in.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| board: hopper, 7 rows of pins, 8 bins numbered 1-8, return chutes, peg | 1 | `out/board` | 110 × 169 × 18.7 | PLA | back on the bed | 0.20 mm | stock (15 %) | 55.8 | 1.56 |
| guard: lattice, 6 snap tabs, middle mark (M) | 1 | `out/guard` | 113 × 156 × 11.7 | PLA | top face on the bed, tabs up | 0.20 mm | stock (15 %) | 10.4 | 0.29 |
| foot: slot for the board's end (M) | 2 | `out/foot` | 28 × 64 × 12.0 | PLA | bottom on the bed, slot up | 0.20 mm | stock (15 %) | 5.0 | 0.14 |
| pointer: keyhole, tip (M) | 1 | `out/pointer` | 12 × 60 × 3.0 | PLA | flat | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| guard L (only if the M guard will not snap) | 0 | `out/guard_L` | 114 × 156 × 11.7 | PLA | top face on the bed, tabs up | 0.20 mm | stock (15 %) | 10.4 | 0.29 |
| foot L (only if the M feet will not go on) | 0 | `out/foot_L` | 28 × 64 × 12.0 | PLA | bottom on the bed, slot up | 0.20 mm | stock (15 %) | 5.0 | 0.14 |
| pointer L (only if the M pointer sticks) | 0 | `out/pointer_L` | 12 × 60 × 3.0 | PLA | flat | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **77.5 g** (hard cap 90; design ≤ 72) | **2.47 h** (hard cap 5; design ≤ 3.6) |

Filament: any PLA, a light colour (the lentils show up against it).

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 %, layer height 0.2 mm, no supports, no brim.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` with the settings line above. Caps are those in `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Episode total 77.5 g, 2.47 h: **medium tier** (5.5 g over the 72 g target; well under the 90 g hard cap).
- Solid mass (100 %, volume × 1.24 g/cm³): board 55.8 g, guard 10.4 g, foot 7.2 g, pointer 1.7 g (`checks.json`). The board is thin everywhere (1.2 mm back, 3 mm walls, 3 mm pins, 1.6 mm dividers), so its estimate equals its solid mass. Every estimate is above 0.25 × solid.
- **Shrink pass:** the first build was 88.1 g (medium). Tried: feet changed from hollow blocks to a slot block with two outrigger bars (8.7 → 5.0 g each); guard rim 4 → 3 mm; pockets from the back in the bottom strip (ribs 2.0, skins 1.6) and in the two top corners outside the channel (solid kept round the peg). Result 77.5 g. What is left is the back plate under the channel (about 23 g, 104 × 150 mm at 1.2 mm, the minimum wall) and the 3 mm side walls that carry the snap grooves; neither is made thinner (shrink rule). Every assert was re-run after it; the numbers, the grooves and the peg are in solid material.

## Mesh checks (`check_mesh.json`)
- One body per part, flat on the bed, no supports, no brim; every part passes. 2 plates on a 220 mm bed (board + feet + pointer; guard), 2 on the A1 mini.
- **Overhangs:** the peg head has a 45° cone under it; the snap grooves and beads have 32° flanks off vertical; the foot slot lips have a 45° lead-in. **Bridges:** the pockets in the bottom strip are open to the bed with an 11 mm roof; the corner pockets are under 16 mm across; the keyhole goes through.
- **First-layer chamfer:** 0.4 mm on every bed edge of the board, feet and pointer, and a 0.4 mm cone on both keyhole holes. The guard's top face is on the bed (its marks are cut into it: 1 mm wide, bridged by the first layers).
- **Walls:** side walls 3.0 (2.4 behind the 0.6 mm groove), back 1.2 (not a load path), pins Ø 3.0, dividers 1.6, arms and fences 1.6, guard tabs 1.2 (not a load path), foot slot walls 2.0, pointer 3.0 thick. The thin readings (min 0.13 mm on the board, guard and pointer) are measured across the cut marks, the 0.4 mm chamfers and the groove flanks, not across a wall (not checked one by one on the mesh: Needs a human, slicer run).
- Every part is 60 mm or more across: no small parts. The lentils are under 30 mm and are sealed in by the grown-up.

## Fits
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| board's bottom end in the foot slot | location | `FOOT_CLEAR` 0.20 (slot 9.4 on the 9.2 board), 7 mm deep (`FOOT_SLOT`), end wall 0.3 from the board's side (`FOOT_END_CLEAR`) | +0.20 | +0.05 / +0.35 | loose: one turn of tape round the board's end; tight: print foot_L (`FOOT_CLEAR_L` 0.35, letter L) |
| guard tabs over the side walls | snap | `BEAD` 0.5 − `TAB_CLEAR` 0.15 into a 0.6 groove (`GROOVE_D`, `GROOVE_Z` 1.6); tab 1.2 thick, arm 7.8 | 0.35 radial catch | 0.50 / 0.20 | will not snap: press each clip in turn; still not: print guard_L (`TAB_CLEAR_L` 0.30, catch 0.20; letter L) |
| pointer keyhole slot on the peg neck | free / rotating | `PTR_SLOT` 4.45 on `NECK_D` 4.0 | +0.45 | +0.30 / +0.60 | sticks: print pointer_L (`PTR_SLOT_L` 4.60, letter L; +0.60 is a deliberate loose fallback outside the free class) |
| pointer big hole over the peg head | free | `KEY_D` 7.8 on `HEAD_D` 7.0 | +0.80 | +0.65 / +0.95 | none needed; deliberately loose clearance, not a class fit |
| pointer above the guard | clearance | `PTR_GAP` 1.0 over the guard top with the thickest panel (0.4) | 1.0 | – | none needed |
| lentils through the gate / between pins / down a chute / out of a chute | free (household item) | `GATE_W` 10, pin gap 10.0 across and 8.9 on the diagonal, `CHUTE_W` 11, `EXIT_GAP` 9, channel 8.0 deep, bins 11.4 wide | lentils 3.5–7.0 mm (assumed) | ≥ 1.8 for a 7 mm lentil | none needed; a lentil that sticks is tapped free |

Snap strain (tabs stand up in print, bending across layers, limit 1.5 %): 1.48 % for the M guard at the worst tolerance and the thinnest panel (0.2), 1.04 % for guard_L.

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** if your printer prints holes and slots tight, expect a tight foot: print foot_L straight away.

Every fit comes apart by hand: guard (peel the tape, a thumbnail under each tab in turn, lift), feet (pull straight down off the board's end), pointer (lift it until the head lines up with the big hole, pull it off).

## Assembly geometry and use (checked in `assembly_checks()`)
1. Board: 110 × 168.9 mm, 9.2 mm thick (18.7 with the peg). Channel 8 mm deep. From the bottom: bottom strip 15 mm (numbers 1–8, 4 mm tall, 8–12 mm up), 8 bins 13 mm apart, 11.4 mm wide, 30 mm tall; 7 rows of Ø 3 mm pins (1, 2, … 7 pins, 28 in all; rows 10 mm apart, pins 13 mm apart; the row-7 pins stand over the dividers); the 10 mm gate 8 mm above the row-1 pin; two 35° arms up to 41 mm from the middle, with a 4 mm fence on each end; two side return chutes 11 mm wide; the roof, flat for 60 mm in the middle with 35° corner slopes. Ways down to bins 1–8: 1, 7, 21, 35, 35, 21, 7, 1 (128).
2. Seal: lay the guard on the clear panel, draw round it (not the tabs), cut: about 110 × 156 mm with a 10 × 10.5 mm notch at the top right corner. Count 80 lentils into the hopper, lay the panel on, snap the guard over it (it fits one way up: the up arrow at the top, the notch round the peg), tape all round the edges.
3. Push a foot onto each bottom corner of the board (7 mm in, board's side against the end wall). The board's bottom is 5 mm above the table.
4. Hang the pointer on the peg (big hole over the head, then let it drop). Level: the tip sits on the middle mark on the guard. A side line is cut 4 mm each side of it (about 4° of lean).
5. Reset: pointer off. Turn the board **end over end** (top towards you), never round like a wheel; hold it upside down and count to 5: the lentils slide off the arms' undersides, down the two side chutes and roll down the roof's corner slopes to its flat middle. Turn it back upright and stand it in its feet: the lentils drop onto the arms inside the fences and run through the gate.
- Hopper: 80 of the largest lentils (45 mm³ each, packing 0.6) heap 19.7 mm above the gate, under the fence tops (29.2 mm). Turned over, the heap on the flat roof is 12.5 mm deep, clear of the chute exits.
- Bins: one bin holds 36 of the largest lentils or 82 of the smallest; 25 lentils stand 9–21 mm high (the 30 mm bin is never full in one run; the model's single-run middle bin is 12–27 at p05–p95).
- Book under one foot (feet 86.6 mm apart, centre to centre): 2 cm tilts the board 13°, 3 cm 19°; the pointer tip moves 12.6–18.3 mm, well past the side line. One folded sheet of paper (0.2 mm) moves the tip about 0.13 mm: levelling a sloping table takes a few folds.

**Raised loads and retention (model estimate, not bench-tested):** the board stands 169 mm tall on feet 64 mm deep. With 80 lentils (about 54 g in all, printed parts at 0.6 × solid) a push of about 0.19 N front to back at its centre of mass (89 mm up), 0.10 N at the top, or 0.17 N sideways at the top tips it over. It is light and tall: during the run nobody touches it; to count, one hand holds the board's side while a finger of the other points through the cover. Retention: the pointer hangs on a headed peg through a keyhole (it cannot be knocked off the peg, only lifted off); the guard has 6 snap tabs and tape; the feet hold the board in a 7 mm slot; the lentils are sealed under the panel.

## Print quantities per file
- `board`: ×1; `guard`: ×1; `foot`: ×2; `pointer`: ×1; `guard_L`, `foot_L`, `pointer_L`: ×0 (only if the fit asks for it). Plates in `dist/print/MA-3/` (`bed_220mm/`, `bed_180mm/`).

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`, with the settings line above:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini
A1 mini: native fit. The longest part is the board (168.9 mm, flat); every part fits 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-383: ASU PIRT Galton board demo, Wikipedia "Galton board", read only): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice every part with the settings line; check the peg head and the guard beads print without supports; replace the model estimates.
- **Test fit (right after printing, 3 min):** hang the pointer on its peg: it swings freely (pointer_L if it sticks); snap the guard on with no panel and take it off again (press each clip in turn; guard_L if it will not snap); push the feet on (tape round the board's end if loose; foot_L if tight).
- **Bench test (not done; K r1 asks for it, HUMAN_DIRECTIVES 27: no print test by an agent):** with 80 real lentils of each kind, whole brown or green and split red, on 3 runs: every lentil back in the hopper after one end-over-end turn and a count of 5, no bridging at the gate, the level hill and the book run lean; if one kind fails, name the kind that works in booklet page 2 Needed (e.g. 'whole brown or green lentils, not split red'). Earlier wording: the reset (80 real lentils, red and green: every lentil back in the hopper after the end-over-end turn and a count of 5; none comes down a chute when the board is turned upright), lentils bridging at the gate, the hill and the book run (model estimates), the tip-over push.
- **Clear the prints:** strings or blobs on the pins and in the gate catch lentils; the grown-up trims them before sealing.
