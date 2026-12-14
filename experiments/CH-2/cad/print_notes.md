# CH-2 Hidden Colours in Ink: print notes

The parametric source is `ch_2.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); heights, volume and fits in `checks.json` and `oracle.json`; named points for the figures in `features.json` (use frame: z up from the table, x along the trough, places 1–5 left to right seen from the front, −y = the child's side); the parts and their per-part print settings (and whether each must be watertight) in `parts.json`. The family prints from the print pack `dist/print/CH-2/`.

**Printed parts (4 kinds, 9 pieces):** trough ×1, upright ×2 (identical), top bar ×1, clip ×5. No words on any part.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each, mesh model, alone; the total uses the settings line and +0.15 h per plate) |
|---|---|---|---|---|---|---|---|---|---|
| trough: about 50 ml to the fill-line rib, 2 sockets, feet, not-for-food symbol | 1 | `out/trough` | 157 × 110 × 18.0 | PLA | feet on the bed, open top up | 0.20 mm | stock (15 %) | 27.1 | 0.86 |
| upright: mm scale 0-100, foot and top tenon | 2 | `out/upright` | 14 × 129 × 3.0 | PLA | back face on the bed, scale up | 0.20 mm | stock (15 %) | 5.4 | 0.25 |
| top bar: places 1-5, two tenon slots | 1 | `out/top_bar` | 160 × 10 × 3.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 4.7 | 0.23 |
| clip: jaws + two notches (arrow = 5 mm lower) | 5 | `out/strip_clip` | 32 × 16 × 12.0 | PLA | on its side, arrow up | 0.20 mm | stock (15 %) | 2.6 | 0.17 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **60.6 g** (hard cap 90; design ≤ 72) | **1.85 h** (hard cap 5; design ≤ 3.6) |

Filament: **white PLA** (the strips are read against white; any light colour works).

Print settings: wall loops 3, top shell layers 5, bottom shell layers 6, sparse infill 15 %, layer height 0.2 mm, no supports, no brim.

## Watertight (the trough holds water)
- **Must it be watertight?** The trough: yes (about 50 ml of tap water for 15–20 minutes in a washing-up bowl). Uprights, top bar and clips: no (they never touch the water).
- **How (geometry):** the trough's walls and floor are 1.2 mm with no hole and no cut: the two upright sockets are blind pockets in lugs outside the back wall, and the not-for-food symbol is cut in the top of the left foot, in front of the trough (asserted in `ch_2.py`).
- **How (settings):** 3 wall loops are about 1.3 mm of perimeters, so each 1.2 mm wall is printed as solid perimeters with no infill; 6 bottom shell layers make the 1.2 mm floor all solid. Use the settings line above; do not lower the wall loops or the bottom shell layers.
- **Check (adult, right after printing, 10 min):** fill the trough with tap water up to the fill line and stand it on a dry paper towel for 10 minutes: no wet spot. A trough that leaks is binned and reprinted (a new part is printed before the next session, never during it). Not tested on a print (no print test in this run).

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py`, set by the print settings line above. Caps are those in `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h.
- Solid mass (100 %, volume × 1.24 g/cm³): trough 19.9 g, upright 6.4 g each, top bar 5.8 g, clip 3.0 g each (all model, `checks.json`).

## Mesh checks (`check_mesh.json`)
- One body per part, flat on the bed, no supports, no brim. Episode total (settings line): 60.6 g, 1.85 h, 1 plate on a 220 mm bed, 2 plates on the A1 mini: **light tier** (model estimate). Stage 1 planned 47 g / 1.6 h.
- **Rule-23 deviation, recorded:** `--minwall trough=0.6,upright=0.5,top_bar=1.0`. The thin 5th-percentile values are surface relief, not walls: on the upright the 0.5 mm lands between 1 mm scale ticks; on the top bar the lands between the strokes of the cut numbers (2.4 mm of bar stays under them); on the trough the tapering tip of the 45° fill-line rib and the lands of the symbol cut in the 3 mm left foot. The watertight walls and floor are 1.2 mm with nothing cut in them.
- **Overhangs:** the fill-line rib has a 45° underside; the clip's jaw flares are 45°. **Bridges:** none over 20 mm (the bar slots and the trough sockets are open to the top).
- **First-layer chamfer:** 0.4 mm on the bed edges of the trough, the top bar, the uprights (the long edges of foot and tip too) and along the clip's slots.
- **Walls:** trough 1.2 mm (non-structural, watertight); socket walls 1.6 mm; clip fingers 1.75 mm, legs 2.0 mm; bar 3.4 mm beside each slot.
- **Scale ticks:** 0.5 mm wide on a 1 mm pitch, cut 0.6 mm in the upright's top face (as printed): check in the slicer preview that the ticks stay separate (see Needs a human).
- Every part is 32 mm or more: no small parts.

## Fits
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| upright foot in trough socket | location | `SOCK_X`, `SOCK_Y` (14.2 × 3.2 for 14 × 3) | +0.20 each way | +0.05 / +0.35 | one turn of tape round a loose foot |
| upright tenon in bar slot | location | `SLOT_X`, `SLOT_Y` (6.2 × 3.2 for 6 × 3) | +0.20 | +0.05 / +0.35 | tape on the tenon |
| clip notch on the bar | location | `NOTCH_H` 3.25 on the 3.0 bar | +0.25 | +0.10 / +0.40 | the two notches (normal / 5 mm lower) |
| clip snap lip over the bar's back edge | snap | `LIP_H` 0.6, interference 0.35 | 0.35 | 0.20 / 0.50 | none needed (strain 0.48 %, along layers) |
| paper in the jaws | household | `JAW_GAP` 0.5, mouth 2.3 mm (`JAW_FLARE` 0.9); kitchen roll 0.3–0.6 thick (assumed, not measured) | 0.5 | 0.35 / 0.65 | at −0.15 thick roll is pressed flat with the fingers first, then pushed in (the legs spring: strain 0.92 % at 0.7 mm extra); at +0.15, or with thin paper, a little tape wrapped round the strip's top end if it slips (never a fold: a 120 mm strip folded 1 cm hangs 10 mm higher, out of the water) |

**Jaws printed fused?** The bed side of the jaw slot and of both notches has a 0.4 mm chamfer (`CLIP_BED_CH`), so first-layer squash cannot close them. If a slot is still closed, the grown-up slides a strip of stiff card along it; if it does not open, print that clip again with the first layer a little higher. Never a blade.

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** print and check the coupon first. No bought object goes into a bore in this episode, so no S / M / L size is chosen here. The coupon still warns you: if your marble or straw needs a hole one step larger than its nominal size, your printer prints holes tight. Then expect tight sockets (`SOCK_X`, `SOCK_Y`) and bar slots (`SLOT_X`, `SLOT_Y`): try one upright first, and raise `SOCK_CLEAR` and `SLOT_CLEAR` from 0.2 to 0.3 if it does not go in by hand.

Every fit comes apart by hand: pull a clip forward off the bar (the lip rides over), lift the bar off the tenons, pull an upright up out of its socket.

## Assembly geometry and use (checked in `assembly_checks()`)
1. Stand the trough flat in the washing-up bowl (bottom at least 17 × 12 cm; the trough is 157 × 110 mm with its feet and lugs).
2. Push an upright into each socket at the back, scale to the front (identical parts). Lay the top bar on the two tenons, numbers up.
3. Pour tap water up to the fill-line rib: 12 mm deep, 52 ml (volume of the solid below the rib top; the booklet says about 50 ml). The basin floor is flat from end to end: the feet stand only outside it.
4. Clip a strip: push its top end 10 mm into the jaws, up to the stop. Push the clip backwards onto the bar at a place 1–5 (bar in the notch nearer the jaws). Place pitch 28 mm, 8 mm between 20 mm strips, strips 7.8 mm from the end walls and 3.65 mm from the back rib.
5. Heights (normal notch): strip end 5 mm under the fill line; start line (15 mm from the end) 10 mm above the water; a 3 mm dot's lower edge 8.5 mm above it; scale 0 level with the start line, 100 mm under the bar. The clip jaws hide the strip above 95 mm on the scale.
6. "Lower notch" (the notch nearer the clip top, marked with a cut down-arrow): the clip hangs 5 mm lower; strip end 10 mm under the fill line, 2.0 mm above the floor at every place 1–5 (measured on the solid, `checks.json`; 7.0 mm in the normal notch); start line 5 mm above the water; scale zero then sits 5 mm above the start line.
7. Practice strip (dot at the very end): the dot is 3.5 mm under the water.

**Raised loads and retention (model estimate, not bench-tested):** the bar top is 133 mm up on a 110 mm deep base (the end feet reach 54 mm in front of the trough and 35 mm behind the back lugs; run 7 r2, judge K). A sideways push at the bar top of about 0.33 N tips the stand with 50 ml of water in it (0.12 N empty; pivot a foot edge, 55 mm from the centre of mass); before the change it was 0.12 N. So: **snap the clips onto the top bar in the hand, then lower the bar onto the uprights' tips, while a grown-up holds both uprights**, never push a clip onto the bar while it stands on the trough; to change a notch, lift the bar off first. In the washing-up bowl the bowl's sides also stop a fall. Retention: uprights 14 mm deep in blind sockets; bar on two tenons through its slots; clips held by the snap lip (positive, not gravity).

## Print quantities per file
- `trough`: ×1; `upright`: ×2; `top_bar`: ×1; `strip_clip`: ×5. Plates in `dist/print/CH-2/`.

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`, with the settings line above:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The longest part is the top bar (160 mm); every part fits 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-276, kitchen-roll paper chromatography): no geometry, text or images copied. No outside dimension. The not-for-food symbol is reused from CH-1 (at 0.9 size).

## Needs a human
- **Slicer run:** slice every part with the settings line; check that the trough walls are all perimeters and the floor all solid; check that the 1 mm scale ticks print as separate lines (0.5 mm cuts with 0.5 mm lands, about one nozzle line). If they merge, read the longer 5 and 10 mm ticks and measure with the ruler, as page 10 does; replace the model estimates.
- **Leak test (right after printing, 10 min; booklet p2):** fill the trough to the fill line, 10 minutes on a dry paper towel: no wet spot.
- **Test fit (right after printing, 2 min):** open and close each clip once on the bar (snap on, pull off) and push a strip into its jaws; stand both uprights in the sockets and lay the bar on the tenons. Tape round a loose joint; a cracked clip is reprinted.
- **Bench test (not done):** grip of thin and thick kitchen-roll strips in the 0.5 mm jaws; tip-over push.
