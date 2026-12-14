# LO-2 Counting Without Fingers: print notes

The parametric source is `lo_2.py` (build123d + shapely). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); fits, gaps, counts and lift-off in `checks.json`; the booklet numbers in `oracle.json` (counted by turning the CAD model); named points for the figures in `features.json` (use frame: z up from the table, x to the child's right, −y = the child's side; crank axle at x = y = 0); parts in `parts.json`. The family prints from the print pack `dist/print/LO-2/`.

**Printed parts (3 kinds, 6 pieces):** base ×1, crank ×1, wheel ×4 (identical). Marks: digits 0 and 1 on each wheel, numbers 1–4, a dot and four reading arrows on the base, an arrow on the knob. No words on any part.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base: plate, 5 printed-in axles on steps 6/11/16/21 mm, numbers 1-4, crank dot, reading arrows | 1 | `out/base` | 122 × 100 × 30.0 | PLA | underside on the bed | 0.20 mm | stock (15 %) | 24.7 | 0.69 |
| crank: one drive pin, locking disc, knob Ø 30 with arrow | 1 | `out/crank` | 39 × 30 × 32.5 | PLA | pin layer on the bed, knob up | 0.20 mm | stock (15 %) | 8.2 | 0.23 |
| wheel: 4-slot plate, two drive pins, locking disc, digits 1 0 1 0 | 4 | `out/wheel` | 43 × 43 × 7.6 | PLA | slotted plate on the bed | 0.20 mm | stock (15 %) | 4.6 | 0.13 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **51.3 g** (hard cap 90; design ≤ 72) | **1.59 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py`. Caps are those in `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Episode total 51.3 g, 1.59 h on one plate: **light tier**, 20.7 g (29 %) under 72 g. No shrink pass needed.
- Solid mass (100 %, volume × 1.24 g/cm³): base 34.3 g, crank 18.3 g, wheel 6.2 g (`checks.json`). Every estimate is above 0.25 × solid (asserted at export).

## Mesh checks (`check_mesh.json`)
- One body per part, flat on the bed, no supports, no brim; every part passes; 1 plate on a 220 mm bed and 1 on the A1 mini.
- **Overhangs:** the knob stands on a 42-degree cone; the wheel's middle layer bridges its own slots (5.5 mm, flared to 7.5 at the mouth) and the pins stand on it; every other step goes inwards as it rises. **Bridges:** the slots (≤ 7.5 mm) and the crank's Ø 6.4 bore top.
- **First-layer chamfer:** 0.4 mm cone on the wheel bore and the crank bore (both reach the bed).
- **Walls:** wheel lobes and hub ≥ 1.6 mm (wall p05 1.6), crank arm 1.6 mm deck, base 3.0 mm.
- Every part is 30 mm or more across: the smallest is the crank (39 × 30 × 32). The axles are part of the base.

## Fits
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| wheel hub on its axle | free / rotating | `BORE_D` 8.40 on `AXLE_D` 8.0 (`BORE_FREE` 0.40) | +0.40 | +0.25 / +0.55 | loose: one turn of tape round the pin (variant `tape_pin`; tape 0.05–0.10 mm leaves +0.30 / +0.20) |
| crank on its axle | free / rotating | 8.40 on 8.0 (lower 4.6 mm) and `CRANK_BORE2_D` 6.40 on 6.0 (upper) | +0.40 | +0.25 / +0.55 | same tape on the Ø 8 part of the pin |
| drive pin in a slot | free / rotating | `PIN_D` 5.0 in `SLOT_W` 5.5; mouth flared `SLOT_FLARE` 1.0 a side | +0.50 | +0.35 / +0.65 | stiff: pencil lead rubbed on the pins and slots (no printed variant) |
| locking disc in a locking arc | free / rotating | `R_LOCK` 15.0 in an arc of 15.4 (`LOCK_CLEAR`) | +0.40 radial | +0.25 / +0.55 | none needed (the arc only holds a wheel still between steps) |
| wheel above wheel (layers) | free | `LAYER_GAP` 0.4 between the plates of neighbouring wheels | +0.40 | – | a wheel that is not all the way down rubs: push it down |
| turning parts past the axle columns | clearance | `COLUMN_R` 5.0; smallest plan gap 1.21 mm (crank arm to the wheel-1 column), 1.28 mm (wheel arms to the next columns) | ≥ 1.2 | – | none needed |

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** a printer that prints holes tight makes the wheels stiff on their pins: pencil lead first; if still stiff, the grown-up reprints with `BORE_FREE` 0.50.

Every part comes apart by hand: lift it straight up. No snap, no press fit.

## Assembly geometry and use (checked in `assembly_checks()`)
1. The base lies flat; the crank axle is on the left, the steps rise 6 / 11 / 16 / 21 mm: wheel 1 and wheel 2 in the front row (left to right, after the crank), wheel 3 behind wheel 2, wheel 4 behind wheel 1. The numbers 1–4 on the rim name the steps.
2. Put the crank on its axle with the knob arrow at the dot (rest: the crank's pin points away from wheel 1).
3. Put wheel 1 on step 1, digits up. It drops all the way down only when its slots line up; turn it until it drops with a 0 at the arrow on its pin. Then wheel 2 on step 2, wheel 3, wheel 4 the same way: every wheel shows 0. Start reading: 0 0 0 0.
4. Turn the crank by its knob, one full turn = the arrow from the dot round to the dot. Read each wheel at the arrow cut in its pin top: the digit nearest the arrow (a 1 shows a little to the left of it, a 0 a little to the right).
- **Counts (computed by turning the model, `oracle.json`):** wheel 1 changes every turn, wheel 2 every 2, wheel 3 every 4, wheel 4 first shows 1 at turn 8; 1 0 1 1 is turn 11; turn 15 is 1 1 1 1; turn 16 is 0 0 0 0. From a wrong start 0 1 0 0 (wheel 3 on 1), wheel 4 shows 1 after 4 turns.
- **Turning:** a wheel moves only in the middle third of a crank turn and is locked the rest of the time. At turns 8 and 16 all four wheels move at once; wheel 4 then turns up to 32 times as fast as the crank for a moment (model). Turn slowly there.
- **Lift-off:** a wheel is held down by the wheel above it (asserted: lifting wheel 1, 2 or 3 meets the wheel on the next step). Lift wheel 4 first, then 3, 2, 1; put them back 1, 2, 3, 4. Wheel 4 and the crank lift straight off.
- Posed assembly through all 16 turns (480 positions): no two parts touch; smallest gaps 0.20 (bore on axle), 0.25 (pin in slot), 0.40 (locking arc), 1.21 (arm to column).

**Raised loads and retention (model estimate, not bench-tested):** no part carries a raised load. The knob top is 36.5 mm above the table; a sideways push of about 0.66 N there tips the whole counter (51 g) over the nearest base edge. The child holds the base flat with one hand while the other turns the knob. Retention: wheels 1–3 are kept down by the wheel above; wheel 4 and the crank sit on 7.6 and 8.6 mm of axle by their weight (judgement call: no snap, because the wrong-start reset lifts every wheel by hand).

## Print quantities per file
- `base`: ×1; `crank`: ×1; `wheel`: ×4. One plate in `dist/print/LO-2/` (`bed_220mm/`, `bed_180mm/`).

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini
A1 mini: native fit. The largest part is the base (122 × 100 × 30 mm); every part fits 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-402, ledger tag CAND-w5-033, Felix Scharstein, self-similar mechanical binary counter, 2016, no licence, https://skylight.middlebury.edu/~schar/felix/binarygears): no geometry, text or images copied. No outside dimension: the 4-slot Geneva relations are computed in `lo_2.py`.

## Needs a human
- **Slicer run:** slice every part with the stock profile; check that the wheel's middle layer bridges its slots cleanly and that the digits (4 mm, cut 0.6 in the middle layer) are readable; replace the model estimates.
- **Test fit (right after printing, 5 min; grown-up check step, untested fallback fits, lesson 91):** put the crank and the four wheels on, all at 0, and turn the crank 16 full turns: the wheels must step cleanly and end at 0 0 0 0. Then (1) **wobble check**: a wheel that rocks between 0 and 1 on its pin gets one turn of tape round the pin (`tape_pin`; the tape fallback is not tested); (2) **stiff check**: if the crank jams or drags, pencil lead on the pins and slots (not tested); (3) **lift check**: lift wheel 4, 3, 2, 1 off and put them back at 0.
- **Digit legibility (before release, not done):** in the slicer preview, check that every 0 and 1 (4 mm, cut 0.6 mm) shows as a clean groove on the wheel's top face; on the printed wheel, read each digit from straight above at arm's length. The cut cannot go deeper: the middle layer is 1.6 mm and load-bearing. Fallback for the family: the grown-up traces the digits with a soft pencil (booklet page 2 and page 9). Not tested.
- **Bench test (not done):** the turn at 8 and 16, where all four wheels move at once (the model says it turns; the force at the knob is not measured); the tip-over push; that a seated child can see wheel 3 and wheel 4's digits over the front row.
- **Release gate (bench print, before release, not done):** print one set and record here (a) whether a seated child (eye about 30 cm above the table, 40 cm in front) reads every 0 and 1 on wheels 3 and 4 over the front row, traced and untraced, and (b) whether the turns at 8 and 16 step without a skip at slow speed. If the digits fail (a), change `lo_2.py` so the digits sit on a face the top plate does not cover, larger than 4 mm, re-run the asserts and regenerate the figures. The booklet already makes tracing a fixed test-fit step (page 2) and gives the reading rule at step 10 and on page 9. Result: ___
- **Reprints:** a wheel takes about 4.6 g, the crank 8.2 g (model estimate; slicer run open).
