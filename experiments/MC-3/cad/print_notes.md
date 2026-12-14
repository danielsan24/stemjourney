# MC-3 Pulleys: Can a Wheel Help?: print notes

The parametric source is `mc_3.py` (build123d). Every fit dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file). Previews are in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`). `assembly_checks()` and `physics()` in `mc_3.py` print the numeric assembly and pull checks.

**Frozen interfaces reused, not redesigned:**
- **MC-1 axle pin** (`import mc_1`): 8.0 mm D-flat pin, split snap tail with the bulge clipped to ±`PIN_FLAT` (proud only where the split flexes, the MS-1 lesson), 8.45 free bore, 8.20 location hole, and the head-to-bulge stack `GEAR_T + GEAR_WASHER + BOARD_T` = 10.6 mm. The block cheeks and the gauge walls are built to that stack. **No pins are printed for this episode**: the family uses the 3 M pins from MC-1 (2 wheel axles + 1 band peg).
- **MS-1** (`import ms_1`): the snap rule above, and the "check the zero line first" habit (the gauge's 0 line, like the balance's middle line).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each, on the shared plate) |
|---|---|---|---|---|---|---|---|---|---|
| pulley wheel (50 mm, V groove 2.08 deep, 44-degree flanks, 8.45 bore) | 2 | `out/wheel` | 50 × 50 × 6.7 | PLA | flat, web down | 0.20 mm | stock (15 %) | 6.5 | 0.18 |
| pulley block (C-frame: open side, hook end, string ring; keyed pin hole) | 2 | `out/block` | 104 × 19 × 14.0 | PLA | on its side: strap height up (cheeks print as walls) | 0.20 mm | stock (15 %) | 5.4 | 0.15 |
| bottle hook M (collar slot 25.65 for the ~25 mm neck under the ring) | 1 | `out/bottle_hook_M` | 44 × 39 × 75.4 | PLA | upright, collar on the bed | 0.20 mm | stock (15 %) | 7.0 | 0.19 |
| bottle hook S (slot 25.15: print only if M is loose) | 0 | `out/bottle_hook_S` | 44 × 39 × 75.4 | PLA | upright, collar on the bed | 0.20 mm | stock (15 %) | 7.0 | 0.20 |
| bottle hook L (slot 26.15: print only if M is tight) | 0 | `out/bottle_hook_L` | 44 × 39 × 75.4 | PLA | upright, collar on the bed | 0.20 mm | stock (15 %) | 6.9 | 0.19 |
| string hook (tied to the string's free end) | 1 | `out/string_hook` | 22 × 44 × 4.0 | PLA | flat | 0.20 mm | stock (15 %) | 1.4 | 0.04 |
| stretch-gauge tube (pointer slot, paper wing, end-wall stop, peg holes) | 1 | `out/gauge_body` | 165 × 23 × 14.0 | PLA | roof (slot side) down | 0.20 mm | stock (15 %) | 16.5 | 0.46 |
| gauge slider M (band post, pointer tab, string post) | 1 | `out/gauge_slider` | 32 × 7 × 13.8 | PLA | plate down, pointer up | 0.20 mm | stock (15 %) | 1.4 | 0.04 |
| gauge slider S (0.15 smaller: print only if M drags) | 0 | `out/gauge_slider_S` | 32 × 7 × 13.7 | PLA | plate down, pointer up | 0.20 mm | stock (15 %) | 1.4 | 0.04 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **50.1 g** (hard cap 90; target ≤ 72) | **1.54 h** (hard cap 5; target ≤ 3.6) |

## Estimates
- **Model:** grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface (revised 2026-10-27; earlier: an effective 0.6 mm), **20 % infill**, 8 mm³/s, plus 0.15 h per plate). It errs heavy compared with the 15 % stock profiles. Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part (fx5-9, judge A r9: so the table has one consistent column, every part's hours are its share on the shared plate; `check_mesh.json` `est_hours` = this column + 0.1 h, e.g. block 0.15 h here, 0.25 h there, which is what a part printed alone would take). The episode total = the sum of the column × qty + 0.15 h per plate.
- **No slicer:** none is installed in the build environment (`QUESTIONS.md` Q-004), so the episode is designed to the 72 g / 3.6 h target (hard cap 90 g / 5 h, HUMAN_DIRECTIVES 9). It uses about half of them. No slicer estimate is given anywhere in this episode and none is invented: a slicer run needs a human (`QUESTIONS.md` Q-004, Q-007).
- **Reused:** the 3 MC-1 M pins (1.1 g each, already printed in week 2) are not counted. If one is missing, print `experiments/MC-1/cad/out/pin_M` (≈ 10 min).
- **Week 5:** no other print that week.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts, no overhang above 45° (`overhang_area_mm2` 0 on every part).
- **Overhangs designed near the limit:**
  - wheel: the upper flank of the V groove is 44° from vertical (`GROOVE_FLANK`; was 45.0° before round 1, now 1° of margin; the groove is 2.08 deep and still guides string 1–2 mm thick, `assembly_checks()` §3); the lower flank faces up;
  - bottle hook: the arch roof, eye roof and head are 41° from vertical (`ROOF_K` 1.15);
  - block and gauge tube: the keyed pin hole is printed with its flat on top. Its upper arcs, under the flat, are ≤ 41°, then a 6.2 mm flat bridge closes the hole.
- **Bridges** (as `check_mesh.json` reports them; its span is the shorter side of each bridged area): gauge tube: the floor over the 7.4 mm cavity (span 7.4 mm, 1184 mm², printed roof-down, the longest); the string slot top in the end wall (2.4 mm); the keyed hole flats in both walls (two areas of 9.9 mm², reported span 1.6 mm = the wall thickness; the flat itself is 6.2 mm long). Block: the keyed hole flats in both cheeks (two areas of 9.9 mm², span 1.6 mm, 6.2 mm long, at z 9.7).
- **Size:** the largest part is the gauge tube, 165 × 23 × 14 mm. Every part fits the 170 mm envelope, and every part is ≥ 30 mm in its largest dimension.
- **Walls:** load-bearing walls are ≥ 1.6 mm (block cheeks, gauge walls round the peg, collar 3.6 mm, eye bar ≥ 5 mm). Groove lips are 1.2 mm (non-load-bearing). The minimum wall `check_mesh.json` reports is ≥ 1.6 mm on every part (bottle hooks 2.6 mm). Before round 1 the bottle hooks reported 1.05 mm (L), 1.22 mm (M) and 1.37 mm (S): the thin spot was the tip of each collar prong at the mouth, where the old 4 mm lead-in chamfer ended almost on the 22 mm rim and left a 55° sliver (found by ray-casting every face of the mesh). The lead-in now starts 7 mm inside the rim (`LEAD_IN`), meets the rim at more than 90°, and the prong tips are blunt; the collar ring that carries the bottle was never thin. **No rule-23 deviation.**

## Fits (rule 25)

**Week 1 fit coupon (rule 28).** The coupon (`print/fit_coupon/`) has ladders only for a marble, a straw and a 10 ml syringe. None of this episode's bought objects (the bottle neck, string, rubber band) is on it, and the pins come from adventure 2, with their own S/M/L. So the coupon is used as a printer check, not for a direct size:
- **Your coupon holes ran small** (each object needed a hole one or more steps larger than nominal, so your printer over-extrudes): start with the **S slider** and, if the wheel turns stiffly, the adventure 2 **pin S**.
- **Your coupon holes ran large** (one or more steps smaller than nominal): keep slider M; if the slider wobbles in the tube, wrap one turn of tape on the slider.
- **The bottle hook S/M/L is chosen by trial on your own bottle**, because neck sizes vary by brand and the neck is not on the coupon. Start with M; looser → S; too tight → L.
Clearances are diametral. The ±0.15 mm column applies `INTER_MACHINE_VARIATION_MM` to the printed bore, slot or hole.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| wheel on MC-1 pin | free / rotating (+0.35…+0.50) | `WHEEL_BORE` = `PIN_NOM` + `GEAR_FREE` | 8.45 on 8.0 = +0.45 | +0.30 / +0.60 | MC-1 pin variants S / M / L (7.85 / 8.00 / 8.15) |
| pin in block cheeks and gauge walls (keyed D hole) | location (+0.15…+0.25) | `PLATE_HOLE`, `D_FLAT_CLEAR` | 8.20 round, flat 2.70 on the 2.60 pin flat = +0.20 | +0.05 / +0.35 | the same S / M / L pins; the D key stops the pin turning, so the wheel turns on the pin's round side |
| pin snap past the far cheek / wall | snap | MC-1 `DETENT_INTERF` 0.35, `PIN_SPLIT` 0.8; `SNAP_RELIEF` 0 | tines close 0.25 each (< split / 2) | 0.10 / 0.33 | S pin if too hard to click |
| wheel between cheeks (axial) | free | `WHEEL_GAP` 0.35 per face, `WHEEL_T` 6.7 | 0.7 total float | 0.55 / 0.85 | none needed (rule 23): the stack is fixed by the frozen MC-1 pin; axial float is clearance only, no fit to hold |
| bottle-hook collar on the bottle neck (bought object, ~25.0 mm under the support ring of a 28 mm cap, ring ~33 mm) | free + 0.15 bought-object compensation | `SLOT`, `NECK_NOM`, `RING_NOM` | M 25.65 = 25.0 + 0.50 + 0.15 | 25.50 / 25.80 | **S / M / L** = 25.15 / 25.65 / 26.15 (one 10 ml-syringe ladder step, 0.5 mm, because bottle brands differ by more than the 0.15 machine step); a **tape shim** inside the collar; a **lead-in chamfer** at the mouth. **Elephant's foot:** the hook prints upright with the collar on the bed, so a squashed first layer narrows the slot at the bed face; the grown-up snips the first-layer lip off the collar's flat bottom edge with nail clippers or flush cutters, or sands it, before the fit check (fx5-9, judge A r9; fx5-11, judge N r11: no knife). **fx5-13 (judges B, N r13): this trim is a grown-up fallback here only, untested, not in the booklet; the booklet offers the S/L hook only, as spec.md §6/§8.** |
| collar mouth (click-in) | snap | `SNAP_PINCH` 1.2 | mouth 24.45 on a 25.0 neck: 0.27 per prong | 0.20 / 0.35 per prong | S / M / L as above; the ring seat (`SEAT_D` 35, 1.0 deep) keeps the bottle centred even if the click is weak |
| gauge slider in tube | sliding (spec: +0.4) | `SLIDE_CLEAR` | 7.4 × 10.8 cavity, slider 7.0 × 10.4 = +0.40 | +0.25 / +0.55 | **S slider** (0.15 smaller, +0.55) if M drags; a **tape shim** on the slider sides if it rattles. **Most likely reason to need the S slider:** the tube prints roof-down, so the cavity floor is a 7.4 mm bridge that may sag 0.1–0.3 mm into the cavity and eat into the +0.40 vertical sliding clearance (fx5-9, judge A r9); check the slider slides before assembling |
| pointer tab in roof slot | free | `G_SLOT` 3.0, `FIN_W` 2.4 | +0.6 | +0.45 / +0.75 | none needed (rule 23): the tab only guides, it carries no load |
| gauge zero (band just straight) | adjustment | stop knot outside the end wall, `G_STRING_SLOT` 2.4 | band just straight at rest (no pre-stretch, so light loads still move the pointer; the knot fixes the zero whichever way up the gauge is held) | — | the grown-up re-ties the knot and re-marks; if the full bottle takes the pointer to the end wall or moves it < 15 mm, swap the band (shorter/wider or longer/thinner) and re-mark. Looping twice is withdrawn: it does not fit round the peg (`assembly_checks()` §8b) |

## Assembly geometry (for the booklet's Build steps and set-ups)
1. **Wheels into blocks.** Slide a wheel edgewise between the two cheeks of a block, then push an M pin through the keyed hole, the wheel and the far cheek until the tail clicks. The head goes on the open (short-cheek) side. Make two. (`assembly_checks`: stack = 10.6 = MC-1 board stack; bulge clears the far cheek by 0.2.)
2. **Bottle hook.** Slide the collar onto the neck under the support ring until the neck clicks past the mouth into the seat. The arch goes over the cap (doorway 35 mm, 3.9 mm clearance over a 30 mm cap); the eye sits on the bottle's axis.
3. **Gauge zero** (the grown-up has assembled it: band on the slider's round post, slider into the open end with the pointer in the slot, an M pin clicked through the peg holes and the band, string tied to the other post and laid in the end-wall slot, stop knot outside). Hold it string end up: the pointer must sit on 0.
4. **Top block.** The grown-up hangs one block, hook end up, on the anchor loop (hook about 60 cm above the floor; gauge string 85 cm cut, 70 cm from the gauge end wall to the string hook, `GAUGE_STRING`). The string is laid over its wheel from the open side (19.5 mm gap between the rim and the hook tip; the short cheek ends 9 mm above the pin, below the string).
- **Set-up A (straight):** string hook into the bottle-hook eye; lift with the gauge (string end down).
- **Set-up B (fixed wheel):** string over the top wheel; string hook into the bottle eye; pull the gauge out to the side (with the 70 cm string the gauge starts 18–25 cm above the floor, too low to pull down; the tension, and so the reading, does not depend on the direction of the pull).
- **Set-up C (moving wheel):** bottle hook on the second block's hook (hook end down; the eye takes the 10 × 4.75 hook bar); its wheel rests in the string; string hook hangs from the top block's string ring. String path: ring → down under the moving wheel → up over the top wheel → gauge.
- **Setting the height (round 1, judge K).** One string length cannot fit all three set-ups at a fixed anchor height, because C uses two strands from the floor to the top. So the grown-up sets the top block **with set-up C**: bottle on the floor, gauge end one hand (about 10 cm) below the top wheel's axle. `setup_geometry()` (asserted in `assembly_checks()` §11) gives, for bottles whose neck ring is 14 / 17.5 / 21 cm up: top hook 57.9 / 61.4 / 64.9 cm; the gauge starts 42–49 cm up and still clears the floor after a 20 cm pull (29–99 mm); the moving block stays 23 mm below the top block's string hook at a 12 cm lift; in B the gauge starts 18–25 cm up (so B is pulled out to the side); in A the top of the gauge is 124–131 cm up at a 10 cm lift (6–8 children lift a little less).
- **Fixed references for measuring (round-4 judge K: the flag does not start at the wheel, so the start gap must cancel):** string pulled = the distance from where the gauge-side string leaves the top wheel to a tape flag, measured **after minus before** the lift. The flag is taped one snail-length (30 mm, `FLAG_START`) below the wheel; the 6–8 child counts snail-lengths after the lift and takes away the 1 it started with; 9–12 measures in cm, after − before. Expected (geometry, exact): C, 2 snail-lengths up → 4 pulled (the flag goes from 1 to 5 snail-lengths); 10 cm up → 20 cm pulled; 4 snail-lengths up → 8 pulled (`assembly_checks()` §12). In A the gauge rises as far as the bottle. Bottle rise = from the floor to the bottle's bottom.
- **Household sizes:** string 1–2 mm thick (groove and the 2.4 mm end-wall slot, `assembly_checks()` §3); **thin rubber band, 60–90 mm long laid flat and about 1.5–3 mm wide, about 0.8 mm thick (an ordinary office band); it must lie flat in the gauge channel** (§8b: width ≤ 5.4 mm across the 7.4 mm cavity at the peg; one strand above and below the 8 mm peg needs 9.6 of the 10.8 mm cavity). Travel from rest to the end wall is 57 / 42 / 27 mm for 60 / 75 / 90 mm bands (§8). Estimated full-bottle stretch (`band_stretch()`, linear, rubber modulus 1.5–3 MPa; **calculated, not measured**): 60 × 3 mm 12–25 mm; 75 × 3 mm 16–31 mm (recommended: passes over the whole modulus range); 90 × 3 mm 19–37 mm; 60 × 1.5 mm 25–50 mm; 75 × 1.5 mm 31–62 mm; 90 × 1.5 mm 37–75 mm. **Family acceptance check** (booklet Grown-up check, 'Scale'): with the full bottle hanging, the pointer moves ≥ 15 mm and stops short of the end wall; hits the end → a shorter or wider band; < 15 mm → a longer or thinner band; then re-tie the stop knot to 0 and re-mark 0, ½ (half full, about 140 ml) and 1. **Looping the band twice is withdrawn** (round 2): two strands each side of the peg need 8 + 4 × 0.8 = 11.2 mm in the 10.8 mm cavity.

**Expected pulls: calculated predictions, not measurements; nothing here has been measured yet** (`physics()`, asserted in `assembly_checks()` §10; 300 g bottle + 7.0 g hook, moving block + wheel + pin 13.2 g (masses from the revised model), bore friction μ 0.15–0.35; string bending stiffness is not modelled and would add a little): straight ≈ 307 g; fixed ≈ 323–345 g; moving ≈ 173–190 g = 0.56–0.62 of straight (ideal 153 g); half-full bottle 0.58–0.63; string pulled = 2 × lift (geometry). The booklet claims only the robust part: B is not easier, C is clearly easier, about half, and needs twice the string.

## Bench test (pending: needs a human print, `QUESTIONS.md` Q-004/Q-005 pattern)
1. **Fit check, before the session** (booklet Grown-up check, round-4 judge K): the M bottle hook clicks onto the family's own bottle and holds the neck; each wheel spins on its M pin. If the hook is loose print the S hook, if too tight the L hook; if a wheel sticks, an S pin; print them before the session.
2. Assemble the gauge with a household band (record its flat length and width); hang the full bottle: the pointer must move ≥ 15 mm and stay ≥ 5 mm short of the end wall (else swap the band as in the booklet and re-mark; record which bands passed). Pull at about 30° off the string line and note whether the reading changes (the booklet says to keep the gauge in line). Hold the gauge string end up, then down: the zero must not move by more than 1 mm.
3. Wheel on an M pin: spins freely by a flick; string stays in the groove under load.
4. Set-ups A, B, C, three pulls each, slowly: record the readings. Pass: B ≥ A − 5 %; C between 0.5 and 0.7 of A; 20 cm of string for a 10 cm lift (± 1 cm).
5. Bottle hook M on three different 28 mm-cap bottles: clicks on and carries the full bottle; note which need S or L.
6. Try This Too with the half-full bottle: C/A still between 0.5 and 0.75.
7. Set the top block with set-up C as above, with a 330 ml and a 500 ml bottle: the bottle sits on the floor, the gauge starts a hand below the top wheel, and a 10 cm lift does not make the blocks touch.

**Measured results** (left blank for the human bench test; do not fill from the calculation):

| bottle + hook (g, scale) | A reading | B reading | C reading | C ÷ A | string pulled for a 10 cm lift (cm) | band (flat length, mm) |
|---|---|---|---|---|---|---|
| pending | pending | pending | pending | pending | pending | pending |

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*

Creality K3: stock profile **Generic PLA @Creality K3** (Creality Print system preset, verified 2026-10-27 in `print/compatibility.md`; no reported print yet, because the printer was pre-order only). Every bed is ≥ 250 × 220 mm; all parts fit one plate.
A1 mini (HUMAN_DIRECTIVES 15): stock profile **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process (vendor slicer presets, verified 2026-11-26 in `print/compatibility.md`); printable area 180 × 180 × 180 mm, smaller than the reference beds, so this episode uses the plates in `out/a1mini/` (see the A1 mini section below).

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (rule 35): no geometry, text or images were taken from CAND-178 (thing:1713315, licence reported as CC BY 3.0 but not verified at the source) or any other source. Nothing is adapted, so no `NOTICE.md` row is needed.

## Fallbacks: what the booklet keeps (round 2, judges B and K)
Nothing here has been print-tested (no printer in the build environment; bench test pending, `QUESTIONS.md` Q-005 pattern). The booklet keeps only what the CAD and `assembly_checks()` verify geometrically, described as **size variants**: the S/L bottle hook (§7), the S slider (+0.55 sliding clearance, §8) and the MC-1 S pin (rule 25). The band recovery is the family's own check before the session (swap the band and re-mark), with the band range chosen by calculation (§8b). **Removed from the booklet** because they rely on untested behaviour: the band looped twice (also does not fit round the peg, §8b), the heavy-chair-back anchor (the door handle stays), and the tape shim inside the collar (kept below only as a grown-up option).
- Grown-up option, untested: one layer of tape inside the collar if even the S hook is loose; one turn of tape on the slider if it rattles.
- To bench-test and record (pass/fail with the bottle's cap/neck size and brand): S and L bottle hook on one 28 mm-cap and one lightweight 26 mm-cap bottle; the S slider; three household bands through the family check. Remove from the booklet any variant that fails.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (no edge margin). Plate layouts: `out/a1mini/plate_*.3mf` (1 plate; the S/L variants on `out/a1mini/variants.3mf`), top views `plate_*.svg`. More plates than on the reference printers are expected and accepted. Not sliced (Q-004): import each plate in the slicer with the A1 mini 0.4 nozzle profile and check the positions.
