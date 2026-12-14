# DY-3 Rubber-band Racer: print notes

The parametric source is `dy_3.py` (build123d). Every fit, wall and clearance is a named parameter at the top of the file. Meshes in `out/` (`.stl` + `.3mf`, print orientation), previews in `out/preview/`. Validation in `check_mesh.json`; asserts in `assembly_checks.json`; What-to-expect numbers in `oracle.json`; named points in `features.json` (chassis points in the use frame: chassis underside z = 0, +x = front); parts and per-part print settings (infill, brim, pause) in `parts.json`. Print pack: `dist/print/DY-3/`.

**Five printed parts, nine pieces:** chassis (clips M), four wheels, hook collar, gauge, two big wheels (Try this too). Variants chassis S / L (0 printed unless the test fit asks). Letters S/M/L, an arrow, "15" and "110" only.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| chassis | 1 | `out/chassis` | 150 × 58 × 16.0 | PLA | underside on the bed, clips and peg up | 0.20 mm | stock (15 %) | 18.9 | 0.53 |
| wheel | 4 | `out/wheel` | 60 × 60 × 15.0 | PLA | rim face on the bed, hub up | 0.20 mm | stock (15 %) | 5.0 | 0.14 |
| hook collar | 1 | `out/hook_collar` | 32 × 32 × 12.0 | PLA | ring face on the bed, hub and post up | 0.20 mm | stock (15 %) | 2.2 | 0.06 |
| gauge | 1 | `out/gauge` | 125 × 45 × 3.0 | PLA | flat, marks up | 0.20 mm | stock (15 %) | 4.1 | 0.11 |
| big wheel | 2 | `out/wheel_big` | 76 × 76 × 15.0 | PLA | rim face on the bed, hub up | 0.20 mm | stock (15 %) | 6.4 | 0.18 |
| chassis S (variant, print only if the straw is loose in clip M) | 0 | `out/chassis_S` | 150 × 58 × 16.0 | PLA | as chassis | 0.20 mm | stock (15 %) | 18.7 | 0.52 |
| chassis L (variant, print only if the straw is squeezed in clip M) | 0 | `out/chassis_L` | 150 × 58 × 16.0 | PLA | as chassis | 0.20 mm | stock (15 %) | 19.2 | 0.54 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **58.0 g** (hard cap 90; design ≤ 72) | **1.92 h** (hard cap 5; design ≤ 3.6) |


## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` (+0.15 h per plate). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. **Print tier: light.** About 58 g and 1.9 h on 2 plates (stage 1 plan 56 g / 1.9 h). Racer alone (chassis, 4 wheels, collar) about 41 g; gauge 4 g; big wheels 13 g. No shrink pass needed.
- Every part at stock infill (15 %), no brim, no pausing (also in `parts.json`).

## Mesh checks
- Every part watertight, one body, no supports, no raft, no brim. Overhangs ≤ 45° (clip lips have a 36° underside ramp; the peg head flares at 45°). No bridges.
- Size: chassis 150 × 58 × 16, wheel Ø60 × 15, big wheel Ø76 × 15, collar Ø32 × 12, gauge 125 × 45 × 3. Every part ≥ 30 mm.
- Walls: load-bearing walls 1.6 mm (clip arms, collet fingers). The gauge numerals are cut 5.4 mm tall with 0.6 mm strokes (fix-r7-DY-3-r1), so the ribs between strokes pass the default 1.2 mm wall check (gauge p05 1.32 mm); no `--minwall` override. The thin values of chassis_S (min 0.11, p01 0.47 mm) sit on the clip-lip ramps, which taper to their tip by design.

## Fits (rule 25)
Clearances diametral; ±0.15 applies the printer variation to the opening.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| straw bushing in a clip | location + snap lips | `CLIP_BORE` = `LADDER` (S 6.0 / M 6.75 / L 7.5, fit coupon straw ladder #3/#4/#5) + `BOUGHT_CLEAR` 0.15; `LIP` 0.5 (mouth = bore − 1.0) | +0.15 | 0.00 / +0.30 | **chassis S / M / L** (letter on the label pad); strain 1.08–1.23 % (≤ 1.5 across layers) |
| 3 mm skewer in a wheel or collar hub | location → press with tape | `HUB_BORE` 3.15, `FINGER_T` 1.6, three slits, fingers 9.5 mm | +0.15 | 0.00 / +0.30 | **one turn of tape** on the skewer (`TAPE_T` 0.075: +0.15 → 0.00) |
| 4 mm skewer in a hub | press (collet fingers open 0.425 each) | same | −0.85 | −1.00 / −0.70 | finger strain 1.33 % at the worst (≤ 1.5) |
| skewer in the straw | free | straw ≥ 5 mm (bore ≥ 4.4) against skewer ≤ 4.0 | ≥ +0.4 | – | – |
| band on the collar | – | `HOOK_X`, hook post 3 × 3 beside the hub, 0.8 gap; winding zone z 6–12 above the ring | band wraps on hub + post (radius ≤ 7.0 mm), never on the 32 mm ring | – | – |

**Retention.** Straws: snap lips (positive); lift out with a fingernail. Wheels, collar: collet press on the skewer, twist and pull off. Skewers kept in the straws by the wheel hubs both sides. Nothing relies on gravity. **Raised loads:** none (floor racer).

## Assembly geometry (checked in `assembly_checks()`)
1. Grown-up snaps four 15 mm straw pieces into the clips (axles at x = ±60 mm, 11.85 mm above the chassis underside, clip M).
2. Skewer (110 mm) through each pair of straws; hook collar on the rear skewer at the middle, hook post on it.
3. Wheels pushed on, hub outward; rim 1.5 mm outside the rail; ground clearance 18 mm.
4. Band loop over the front peg, other loop over the collar's hook post (through the ring's gap); turning the rear wheels backwards winds the band on the hub.
Checked: holes open on the exported solids, posed assembly with no overlaps (0 mm³) for S, M, L, collar swinging a full turn clear of the chassis.
**One wind** = one turn of the rear axle = the racer rolled backwards one wheel turn ≈ π × 60 mm = 188 mm (about 19 cm).

## What to expect (`oracle.json`, model estimate)
`model.py` nominal with the CAD's 60 mm wheel: 5 winds 1.14 m, 10 winds 2.09 m, 15 winds 3.03 m, 20 winds 3.97 m (20 ÷ 5 = 3.5); bare wheels at 10 winds about 0.04 m (they spin in place). Not bench-tested.

## Print quantities per file
- `chassis` ×1, `wheel` ×4, `hook_collar` ×1, `gauge` ×1, `wheel_big` ×2 (2 plates).
- `chassis_S`, `chassis_L` ×0; one only if the test fit asks (`variants.3mf`).

## Printer compatibility
Stock profile at 0.20 mm (names from `print/compatibility.md`): Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (profile verified; no reported print); A1 mini **Generic PLA @BBL A1M** with `0.20mm Standard @BBL A1M`.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Longest part the chassis (150 mm); 2 plates. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-181), no geometry, text or images copied. No outside dimension (straw sizes from the project's fit coupon).

## Needs a human
- **Slicer run** of `dist/print/DY-3/bed_220mm/` and replace the model estimates.
- **Test fit (right after printing, 2 min):** snap a straw piece into a clip: it clicks in and turns nothing; loose → chassis S; squeezed so the skewer binds → chassis L. Push a wheel on a skewer: loose → one turn of tape on the skewer.
- **Bench test:** 5/10/15/20 winds on a smooth floor (`expected.md`).
