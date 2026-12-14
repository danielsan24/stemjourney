# MC-1 Gear Teeth Count: print notes

The parametric source is `mc_1.py` (build123d). The involute gear outline comes from `tools/cadlib.involute_gear_points`. Every fit dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file). Previews are in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`).

**The gear standard frozen here** is reused in MC-2, MC-3, MA-2, FL-4, DY-3, LO-1 and LO-2:
- module 2, 20° pressure angle
- `TIP_RELIEF` 0.4 mm, `BACKLASH` 0.25 mm
- 6 mm face
- 8.0 mm axle pin, gear bore 8.45 mm, board hole 8.20 mm
- crank hole 6.3 mm (through, `CRANK_HOLE`); crank knob peg Ø 6.0 × 4.0 mm long (`CRANK_PEG`, `CRANK_PEG_L`) with a 1 mm fillet at its root (`CRANK_PEG_FILLET`), a **slip fit**: the peg is 2 mm shorter than the 6 mm gear, so it never drags on the board. Variant `crank_L`, peg 6.15 (`CRANK_PEG_TIGHT`), only if the knob falls out too easily. (Redesigned 2026-11-18, HUMAN_DIRECTIVES 12: the old Ø 4.45 × 5.5 press-fit peg in a 4.5 hole broke in a printed MC-2; a knob that pops out now and then is better than one that snaps.) The pen hole for MA-2 stays 4.5 mm (`PEN_HOLE`).
- direction arrow cut through every gear, pointing along the gear's local +X (a tooth is centred on that line)
- centre distance = 2 × (z₁ + z₂) / 2 mm: 15–45 = 60, 15–30 = 45, 30–45 = 75

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| peg board (round holes 45 / 15 / T30 / T15, through-cut start triangles with debossed labels, ribbed lightening windows, hollow feet) | 1 | `out/board` | 150 × 110 × 22.0 | PLA | face down, feet up (labels print on the first layer) | 0.20 mm | stock (15 %) | 34.7 | 0.97 |
| gear 45 teeth (through-cut arrow, 4 lightening windows, crank hole r = 30) | 1 | `out/gear45` | 93 × 93 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 15.1 | 0.42 |
| gear 30 teeth (through-cut arrow, 4 lightening windows, crank hole r = 20) | 1 | `out/gear30` | 63 × 63 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 8.9 | 0.25 |
| gear 15 teeth (through-cut arrow, flag slot) | 1 | `out/gear15` | 33 × 33 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 3.1 | 0.09 |
| gear 15 "easy" (teeth 0.30 mm thinner: only if a mesh binds) | 0 | `out/gear15_easy` | 33 × 33 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 3.1 | 0.09 |
| gear 30 "easy" (teeth 0.30 mm thinner: only if a mesh binds) | 0 | `out/gear30_easy` | 63 × 63 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 8.8 | 0.25 |
| axle pin M (default) | 3 | `out/pin_M` | 30 × 12 × 8.6 | PLA | flat on its D-flat | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| axle pin S (gear stiff on the pin) | 0 | `out/pin_S` | 30 × 12 × 8.6 | PLA | flat on its D-flat | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| axle pin L (gear wobbles / pin loose in the board) | 0 | `out/pin_L` | 30 × 12 × 8.6 | PLA | flat on its D-flat | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| crank knob M (peg Ø 6.0 × 4.0 mm, 1 mm root fillet; slip fit in the 6.3 mm hole) | 1 | `out/crank` | 12 × 12 × 31.5 | PLA | upright, peg up | 0.20 mm | stock (15 %) | 1.9 | 0.05 |
| crank knob L (peg Ø 6.15 mm: only if the M knob falls out too easily) | 0 | `out/crank_L` | 12 × 12 × 31.5 | PLA | upright, peg up | 0.20 mm | stock (15 %) | 1.9 | 0.05 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **67.6 g** (hard cap 90; design ≤ 72) | **2.2 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model:** grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, **20 % infill**, 8 mm³/s, plus 0.15 h per plate; corrected 2026-10-27, `QUESTIONS.md` Q-009). It errs heavy compared with the 15 % stock profiles. Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part.
- **No slicer:** none is installed in the build environment (`QUESTIONS.md` Q-004), so the episode is designed to the 72 g / 3.6 h target (hard cap 90 g / 5 h, HUMAN_DIRECTIVES 9).
- **Week 2:** no other print that week.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts, no overhang above 45°.
- **Bridges:** the longest is 3.4 mm (board, over the debossed label strokes at z = 1.0 mm on the first-layer face). The feet are hollow tubes printed upright: no bridge.
- **Size:** the largest part is the board, 150 × 110 mm. Every part fits the 170 mm envelope. The smallest part is the crank knob, 31.5 mm long; the 15-tooth gear is 33 mm across.
- **Walls:**
  - The board is 4.0 mm thick: a 5 mm frame, ribs 4.0 mm wide (no window spans more than 26 mm), a solid ring ≥ 4.0 mm round every hole with four ribs joining it to the grid, and ≥ 4 mm of solid round every start triangle and label (p05 2.4 mm at the label and triangle edges).
  - The gears are 6 mm thick; the arrow windows leave ≥ 1.6 mm to the bore and to the tooth roots. The 30 and 45 gears have 4 lightening windows: rim 3.5 mm under the tooth roots, hub ≥ 6 mm round the bore, 2.5 mm ring round the 6.3 mm crank hole (rule ≥ 1.6), ≥ 2 mm round the arrow, every window corner filleted 1.5 mm.
  - The pins have a solid 8.0 mm D-section shaft; the tail tines are ≈ 3.6 mm wide each.
- **No rule-23 deviation** in this version: every part passes the 1.2 mm wall floor (p05). The sub-1 mm minima are grazing rays at tangent edges (tooth tips, D-flat edges, label strokes), not walls.

## Mass redesign (2026-10-27)
The corrected grams model (0.85 mm skin) put the first version at 86.2 g, 2.73 h, over the then 80 g cap (since raised to 90 g / 5 h, HUMAN_DIRECTIVES 9). Mass was taken out of non-interface material only; every interface dimension (module, tooth counts, pitch geometry, 8.0 mm pins and click stack, `BOARD_T`, `FOOT_H`, hole positions, crank hole) is unchanged.
- **Board:** the square pockets became a ribbed grid of windows (`board_windows()`: `BOARD_RIM` 5, `BOARD_BOSS` 4, `BOARD_RIB` 4, `BOARD_KEEP` 4, rib lines `BOARD_RIB_X` / `BOARD_RIB_Y`). 44.2 → 34.7 g.
- **Gear 45 and gear 30:** 4 windows between spokes (`gear_windows()`: `WEB_RIM` 3.5, `WEB_HUB` 4, `WEB_BOSS` 2.5, `WIN_R` 1.5); the spokes carry the arrow, the label and the crank hole. 22.6 → 15.0 g and 10.6 → 8.9 g. The 15 gear, pins and knob were unchanged. (2026-11-18: the crank hole grew 4.5 → 6.3 mm; the crank spoke widened with it, `CRANK_HOLE / 2 + WEB_BOSS`, so the 2.5 mm ring stays; 45 gear 15.0 → 15.1 g, 30 gear 8.9 g.)
- **Total:** 86.2 g, 2.73 h → 67.4 g, 2.20 h.
- `window_checks()` (called by `assembly_checks()`) measures the real window shapes: rim, hub, crank boss, arrow and label margins on the gears; boss, rib, frame, triangle/label and foot margins and the longest unribbed span on the board; and checks on the built solids that each window is open, the rim and bosses are solid, and every hole is open.

## Fits (rule 25)

**Week 1 fit coupon (rule 28).** The coupon (`print/fit_coupon/`) has ladders only for a marble, a straw and a 10 ml syringe, so it is used as a printer check, not for a direct size. If your coupon holes ran small (each object needed a hole one or more steps larger than its nominal size, i.e. your printer over-extrudes), start with the S variant; if they ran large, the L variant. Here that means the pin S / M / L (a gear turns stiffly → S, a pin falls out of the board → L). No part holds a bought object.
Clearances are diametral. The ±0.15 mm column applies `INTER_MACHINE_VARIATION_MM` to the printed bore or tooth.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| gear on axle pin | free / rotating (+0.35…+0.50) | `PIN_NOM`, `GEAR_FREE`, `PIN_D` | 8.45 bore on 8.0 pin = +0.45 | +0.30 / +0.60 | pin variants S / M / L (7.85 / 8.00 / 8.15), 0.15 mm apart = the machine variation: S if the gear is stiff, L if it wobbles |
| axle pin in board | location (+0.15…+0.25) | `BOARD_LOC` | 8.20 hole = +0.20 | +0.05 / +0.35 | the same S / M / L pins: one size choice adjusts the gear bore and the board hole together (both are vertical holes printed flat, so machine error moves them the same way). Gear stiff but pin loose in the board: the S pin plus a firm push (fx2-9, judge A r9) |
| pin detent below the board | snap | `DETENT_INTERF` 0.35 radial, `PIN_SPLIT` 0.8 | each tine closes 0.25 mm to pass the 8.20 hole (0.20 mm to pass a gear bore); it can close 0.40 | passes at both extremes | 2 mm lead-in cone on the tail side, 0.6 mm retention cone (pulls out by hand); the bulge is clipped to ±`PIN_FLAT` in Z, so it is proud only at the sides, where the split flexes (asserted) |
| gear mesh (15–45, 15–30, 30–45) | running clearance | `BACKLASH` 0.25 total, `TIP_RELIEF` 0.4, `BACKLASH_EASY` 0.85 | exact centre distances 60 / 45 / 75; radial tip clearance 0.9 | a tight mesh can bind at −0.15 (teeth 0.15 fat on both gears eats 0.3 of backlash) | **"easy" gear variants** `gear15_easy` and `gear30_easy`, teeth 0.30 mm thinner (+0.30 backlash): print only if two gears are stiff together but free one by one. A mesh cannot skip at these fixed centres (working depth 3.2 mm against 0.25 backlash) |
| paper flag in 15T slot | free (paper ≈ 0.1 mm in a 1.2 mm slot) | `FLAG_SLOT_W`, `FLAG_SLOT_L` | 1.2 × 8.0 mm | always free | a strip of tape holds the flag; any paper thickness works |
| crank knob in the 6.3 mm crank hole (30 and 45 gears; also the MC-2 crank disc) | slip (+0.25…+0.35) | `CRANK_HOLE`, `CRANK_PEG`, `CRANK_PEG_L`, `CRANK_PEG_FILLET`; variant `CRANK_PEG_TIGHT` | 6.30 on 6.00 = +0.30 | +0.15 / +0.45 | **slip fit on purpose** (2026-11-18, HUMAN_DIRECTIVES 12; was a 4.45 press in 4.5, which snapped): the short, thick peg (Ø 6.0 × 4.0, 1 mm root fillet) drops in by hand and lifts out, so a knob that is pulled sideways pops out instead of breaking; gravity holds it while the gear lies flat. The root fillet stands the knob body 0.47 mm off the gear face (no rubbing), leaving 3.5 mm of peg in the hole. **If the knob falls out too easily, wrap one turn of tape round the peg**, or print `crank_L` (peg 6.15 = `CRANK_PEG_TIGHT`, one 0.15 mm step larger: +0.15 nominal, still +0.10 or more on a loose printer). Hole too small (−0.15 printer): the M knob still slides in (+0.15). MC-2 imports and checks these values |

No part holds a bought object, so this episode needs no coupon-ladder variant. The slotted hole and wedge of the first build were removed: with the gear on, the wedge pocket was under the gear and could not be reached.

## Assembly geometry (for the booklet's Build steps; checked in `assembly_checks()`)
1. **Gears on pins.** Slide the 45 gear onto an M pin, arrow side up, until it touches the head. Do the same with the 15 gear. The pin head (12 mm) is wider than the bore (8.45 mm), so the gear is held between the head and the board. **This must come first:** with the pin already in the board, the head stops the gear going on.
2. **Pins in the board.** Push the 45 pin into the round hole that the triangle marked **45** points at, and the 15 pin into the hole the triangle marked **15** points at. Each clicks under the board. The teeth mesh (centre distance 60).
3. **Start marks.** Tape a paper flag into the small gear's slot. Turn the big gear until its arrow points at its triangle. The marks are cut at the meshing phase (`ROT` in `mc_1.py`, from the involute geometry), so the small gear's arrow then points exactly at its own triangle. Recovery if a child seats it a tooth round: lift the small pin out, point its arrow at its triangle and push it back in.
4. **Crank.** Drop the crank knob's peg into the big gear's small hole (it slides in; it is meant to lift out again). Turn the big gear once, arrow back to its triangle, and count the small arrow's returns to its triangle (the start does not count; the last return, when the big arrow stops on its triangle, does).
5. **9–12 train.** Pins in **45**, **T30** and **T15** (the 15 hole stays empty). Gears 45, 30 and 15. All three arrows sit on their triangles together. For the 30-drives-15 row, take the 45 out and put the knob in the 30 gear's hole.

Checked numerically: centre distances; the train's 15 gear 80.5 mm from the 45 (no contact); every triangle and label outside its own gear and outside every gear it meshes with; labels ≥ 16 mm apart; knob path clear of the other pin heads; peg 4.0 mm, 2 mm shorter than the gear, so it never touches the board; on the built solids (`crank_checks()`): the M and L pegs' diameters and root fillet, the 6.3 mm crank holes open and ≥ 1.6 mm of solid all round them (2.5 mm to the windows, 4.35 mm to the 30 gear's tooth roots); pin tail 1.6 mm above the table.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (Creality Print system preset, verified 2026-10-27 in `print/compatibility.md`; no reported print yet, because the printer was pre-order only)
- A1 mini (HUMAN_DIRECTIVES 15): stock profile **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process (vendor slicer presets, verified 2026-11-26 in `print/compatibility.md`); printable area 180 × 180 × 180 mm, smaller than the reference beds, so this episode uses the plates in `out/a1mini/` (see the A1 mini section below).

Every reference bed is ≥ 250 × 220 mm; the A1 mini (180 × 180 × 180 mm) is covered by the A1 mini line above and the section below.

**One colour only?** If every part is printed in the same filament colour, the small gear's through-cut arrow over the board reads only by shadow: outline it with a marker (booklet p2, Before), or print the gears in a colour that contrasts with the board (judge K r9). The board's triangles are cut through, so the table shows in them whatever the colour.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Gears are generated by our own code from the involute definition. No geometry was taken from CAND-124 (redesign from concept, rule 35).

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (no edge margin). Plate layouts: `out/a1mini/plate_*.3mf` (2 plates; the S/L variants on `out/a1mini/variants.3mf`), top views `plate_*.svg`. More plates than on the reference printers are expected and accepted. Not sliced (Q-004): import each plate in the slicer with the A1 mini 0.4 nozzle profile and check the positions.
