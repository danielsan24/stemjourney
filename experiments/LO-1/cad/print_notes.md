# LO-1 The Secret Wheel: print notes

The parametric source is `lo_1.py` (build123d). The pin section (8.0 mm shaft, 8.20 mm location hole, S / M / L pins 0.15 mm apart) is the MC-1 standard, imported from `mc_1.py`. Every fit dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file). Previews are in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); assembly checks in `checks.json`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| outer disc: A-Z, start dot, hub with 26 notches | 1 | `out/outer_disc` | 120 × 120 × 6.4 | PLA | flat, letters up | 0.20 mm | stock (15 %) | 29.8 | 0.83 |
| inner disc M: A-Z, start dot, 2 spring arms, finger hole, star and ring | 1 | `out/inner_disc` | 92 × 92 × 4.0 | PLA | flat, letters up | 0.20 mm | stock (15 %) | 16.1 | 0.45 |
| pin M: knob Ø36, split snap shaft Ø8.0 | 1 | `out/pin` | 36 × 36 × 15.5 | PLA | knob top on the bed | 0.20 mm | stock (15 %) | 5.7 | 0.16 |
| inner disc S (bore 28.60, bump 0.60: only if the wheel turns too stiffly) | 0 | `out/inner_disc_S` | 92 × 92 × 4.0 | PLA | flat, letters up | 0.20 mm | stock (15 %) | 16.0 | 0.45 |
| inner disc L (bore 28.45, bump 0.90: only if the wheel slips past its clicks) | 0 | `out/inner_disc_L` | 92 × 92 × 4.0 | PLA | flat, letters up | 0.20 mm | stock (15 %) | 16.1 | 0.45 |
| pin S (shaft 7.85: only if the pin will not go in) | 0 | `out/pin_S` | 36 × 36 × 15.5 | PLA | knob top on the bed | 0.20 mm | stock (15 %) | 5.7 | 0.16 |
| pin L (shaft 8.15: only if the pin falls out) | 0 | `out/pin_L` | 36 × 36 × 15.5 | PLA | knob top on the bed | 0.20 mm | stock (15 %) | 5.7 | 0.16 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **51.6 g** (hard cap 90; design ≤ 72) | **1.59 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer:** grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Nothing here is bench-tested.
- **Tier:** light (`check_mesh.json`: 51.6 g, 1.59 h, 1 plate; target 72 g / 3.6 h, hard cap 90 g / 5 h). 28 % headroom under 72 g.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts, no overhang above 45°. The recess under the hub is a 45° cone; its ceiling is a 1.3 mm ring round the pin hole. Measured bridge spans (`check_mesh.json`): outer disc 10.8 mm at z 3.0, pin 4.8 mm (pin S 3.5, pin L 3.3) at z 0.6, all under 20 mm; inner discs none.
- **Size:** the outer disc is the largest part, 120 × 120 mm; every part fits the 170 mm envelope and the A1 mini 180 mm bed. The smallest part is the pin, 36 mm across. Every part is ≥ 30 mm.
- **Walls:** discs 3 mm; spring arms 1.6 mm (load-bearing rule 1.6); slots 1.2 mm; raised letters and cut variant letters use a 1.3 mm stroke (rule ≥ 1.2, not load-bearing). Pin tines 3.0 mm thick; knob plate 3 mm; skirt 12 mm wall.
- **Rule-23 deviation (pin, `--minwall pin=0.4`, also pin_S and pin_L):** the 5th-percentile ray is 0.46 mm because the mesh has many small faces at the split edges and at the 0.25 mm rim of the snap ridge, where rays graze an edge. By area only 0.7 % of the pin's surface reads under 1.2 mm (`scratch/LO-1/s2a-r9-LO-1/`); no wall of the pin is under 3 mm.

## Fits (rule 25)
Clearances are diametral. The ±0.15 mm column applies the machine variation to the printed bore.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| inner disc on the hub | free / rotating (+0.35…+0.50) | `BOSS_D`, `DISC_FREE`, `DISC_FREE_S` | 28.45 bore on 28.0 hub = +0.45 | +0.30 / +0.60 | inner disc variant **S** (bore 28.60, `DISC_FREE_S`; letter S cut in its top): print it only if the wheel turns too stiffly. Inner disc **L** keeps the 28.45 bore |
| click: spring-arm bump in a hub notch | detent | `BUMP_P` M 0.75 / S 0.60 / L 0.90, `BUMP_R` 0.7, `NOTCH_R` 1.0, `ARM_W` 1.6, `SLOT_W` 1.2, `ARM_ANG` 60 | bump reaches 0.53 mm into the notch, 0.075 mm clear of the notch walls with the hub 0.15 fat | S variant: reaches 0.30; L variant: 0.15 deeper, still clear of the notch walls (asserted) | inner disc **S** (bump 0.15 lower: softer click) if the click is too hard; inner disc **L** (bump 0.90, letter L cut in its top: firmer click) if the wheel slips past its clicks or turns with no click. Arm strain 1.06 % (M) and 1.26 % (L) at the worst tolerance (both asserted ≤ 1.5 %) |
| pin in the hub hole | location (+0.15…+0.25) | `PIN_LOC` (= MC-1 `BOARD_LOC`), `PIN_D` | 8.20 hole on 8.0 pin = +0.20 | +0.05 / +0.35 | **pin S / M / L** (7.85 / 8.00 / 8.15, size letter cut in the knob top): S if the pin will not go in, L if it falls out |
| snap ridge under the outer disc | snap | `DETENT_INTERF` 0.25 radial, `PIN_SPLIT` 2.0, `CUP_DEPTH` 7, `RET_L` 0.5, `LEAD_L` 1.0 | each tine closes 0.15 mm to pass the 8.20 hole (0.30 at the worst: L pin in a −0.15 hole); it can close 1.0 | strain 1.49 % at the worst (asserted ≤ 1.5 % across layers) | 1 mm lead-in cone, 0.5 mm retention cone: **pull the knob straight up to undo it**. Loose: one turn of tape round the shaft, or pin L |
| inner disc under the knob | free axial play | `AXIAL_PLAY` 0.4 | knob skirt bears on the hub top, 0.4 mm above the inner disc | always free | none needed: pushing harder cannot clamp the disc, because the knob stops on the hub |
| pin tip above the table | clearance | `REC_TOP_R`, `SNAP_GAP` | tip 0.9 mm above the table | – | – |

No part holds a bought object, so no coupon-ladder variant is needed beyond S / M / L.

## Assembly geometry (for the booklet's steps; checked in `assembly_checks()`)
1. **Inner disc on.** Lay the outer disc flat, letters up. Put the inner disc on its hub, letters up, so the two start dots meet (inner A next to outer A).
2. **Pin.** Push the pin, knob up, through the hub until it clicks under the outer disc. The knob (Ø36) covers the hub and 3.8 mm of the inner disc's solid hub, so the inner disc cannot lift off.
3. **Clicks.** Turn the inner disc with a finger in the finger hole. It clicks 26 times in one full turn (both bumps drop into notches together; computed by turning the model in 0.1° steps).
4. **Ways.** Push the finger hole towards the **star**: the inner disc turns counter-clockwise seen from above (**star way**). Towards the **ring**: clockwise (**ring way**). To read: find the letter on the outer ring and read the inner letter next to it. From the start dots, 3 clicks star way puts inner S next to outer P (PIA → SLD); 3 clicks ring way reads SLD as PIA; 3 clicks star way reads SLD as VOG.
5. **Undo.** Pull the knob straight up; the pin comes out and the discs part.

Checked numerically: no two parts overlap in the pose at 0, +3, −3, +6 and +13 clicks (0.0 mm³); every hole open on the solids; arm slots open and arms solid; the pin tip 0.9 mm above the table; the snap ridge clear of the recess; the coded words SLD, VOG, TEA AT FOUR and BRING A PENCIL (and keys 4 and 6 give no word) read off the disc angles (`oracle.json`).

## Raised loads and loose parts
No raised load: the wheel lies flat on the table, 6.4 mm high without the knob. The only loose part is the pin, held by its snap ridge (asserted on the solids: ridge Ø8.50 over the 8.20 hole); the inner disc is held by the knob (asserted: knob radius 18.0 over the arm slots' 17.0).

## Print quantities per file
- `out/outer_disc`: 1. `out/inner_disc`: 1. `out/pin`: 1. One plate on a 220 mm bed; two plates on the A1 mini.
- `out/inner_disc_S`, `out/inner_disc_L`, `out/pin_S`, `out/pin_L`: 0 (print only if the fit test asks for them). A reprint costs about 16 g / 0.5 h (inner disc) or about 6 g / 0.2 h (pin), model estimates.
- The part table's est. h per part leaves out the 0.15 h per plate that `check_mesh.json` adds to each part's `est_hours`; the episode total counts it once per plate.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print yet)
- A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process. **A1 mini: native fit** (largest part 120 mm); plates in `dist/print/LO-1/bed_180mm/`.

**One colour only?** Raised letters on the same colour read by shadow; for a 6-year-old, print the inner disc in a different colour from the outer disc, or run a marker over the start dots, the star and the ring.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-392): no geometry, text or images copied. Letters use the project's own stroke font (`tools/cadlib.py`), with nine glyphs (D H J O Q U V X Z) added in `lo_1.py` by the same skeleton method. No outside dimensions or sources.

## Needs a human
- A slicer run (grams and hours are model estimates).
- A bench print and the 2-minute test fit: inner disc on, pin pushed in until it clicks, 26 clicks in a full turn, pin pulled out by the knob.
- A check that the click is firm but easy for a 6-year-old's finger (too hard: inner disc S; slips past its clicks: inner disc L).
- Fallback fits, none bench-tested (lesson 91): inner disc S (stiff wheel), inner disc L (slips past its clicks), pin S (pin will not go in), pin L (pin falls out). Each gets the same test fit before the session (page 2 says so); a human confirms on a bench print that each one fixes its fault.
