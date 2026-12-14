# MS-2 The Dripping Clock: print notes

The parametric source is `ms_2.py` (build123d); its asserts are in `ms_2_checks.py` (`assembly_checks()`, run at every export). Every fit, clearance, wall and travel is a named parameter at the top of `ms_2.py`. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, in print orientation), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `features.json` (named points in assembly coordinates: z = 0 at the middle of the holes, holes towards -x, big bottle at +x, reader at -y), `assembly_poses.json`, `oracle.json`, `assembly_checks.json`. Parts: tank, scale, float, pointer, stopper ×2 (one for each hole; fixer fx-r5-MS-2-1, judge K r1: an open bore cannot be sealed by a fingertip, so both holes are closed by stoppers while the tank is filled, and the timed hole's stopper is pulled out at "go!").

**Water-tight parts: apply to the whole plate.** Before slicing set **wall loops 5, top shell layers 5, bottom shell layers 5, seam position Back** (Bambu Studio and Creality Print "Back", PrusaSlicer "Rear"); sparse infill stays at the stock value. The tank's walls, the wall round each hole and the float's skin are 2.0 to 2.2 mm, which is all perimeters with 5 loops (0.42 + 4 × 0.45 mm lines, about 2.2 mm; the FL-2 rule that judge A accepted), and the 2.0 mm floor (10 layers) is all solid with 5 + 5 shell layers. Stock infill keeps the float light (a solid float would sit 15 mm deep). The plate files carry no per-object settings. A leak test by a human is still needed (below).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tank (with foot, two bottle ribs, two holes with bores, three inside ribs, collar notches) | 1 | `out/tank` | 150 × 136 × 166.0 | PLA | upright, underside on the bed | 0.20 mm | stock (15 %) | 70.5 | 1.97 |
| scale (mast with lines 60, 80, 130, 150 and Fill; bridge with the pointer slot; two feet) | 1 | `out/scale` | 58 × 120 × 7.6 | PLA | back face on the bed, lines up | 0.20 mm | stock (15 %) | 6.3 | 0.18 |
| float (closed, 32 mm wide, pocket for the pointer) | 1 | `out/float` | 32 × 32 × 14.0 | PLA | flat bottom on the bed | 0.20 mm | stock (15 %) | 5.4 | 0.15 |
| pointer (115.8 x 6 x 2.2 mm) | 1 | `out/pointer` | 6 × 116 × 2.2 | PLA | lying on its wide face | 0.20 mm | stock (15 %) | 1.9 | 0.05 |
| stopper (tapered pin, grip tab; one for each hole) | 2 | `out/stopper` | 33 × 8 × 17.6 | PLA | tab on the bed, pin up | 0.20 mm | stock (15 %) | 1.2 | 0.03 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **86.5 g** stock settings; **about 99 g with the water-tight settings (heavy)** | **2.56 h** stock settings; **about 2.9 h water-tight** |

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Target 72 g / 3.6 h, hard cap 90 g / 5 h (`check_mesh.json`).
- **Tier: heavy, about 99 g / 2.9 h with the water-tight settings (model estimate).** The stock-settings table gives 86.5 g / 2.56 h (fixer fx-r5-MS-2-1: the thicker pouring lip, +0.5 g, and the second stopper, +1.2 g; was 84.8 g / 2.52 h). The time is well under; the grams are over the 72 g light line. The weight is the water-tight tank: about 46 g of 2.0 mm wall and floor, and about 20 g of foot (frame, spine, two bottle ribs). Shrink pass (spec section 8): 1.6 mm walls would save only 2.6 g on this estimator and 4 mm frame bars 1.8 g, so even both together stay in the medium tier; neither was taken.
- **With the water-tight settings: about 99 g / 2.9 h (model estimate, not sliced).** 5 wall loops and 5 + 5 shells make every part up to about 2.2 mm all solid (the table counts 0.85 mm of skin): tank about 81 g, float 6.8, scale 6.4, pointer 1.9, 2 stoppers × 1.5 g; hours 79.9 cm³ at 8 mm³/s plus 0.15 h. The cover and page 2 give this figure. Its depth in the water uses the float's 6.8 g (below).
- **Heavy print:** about 99 g, over the 90 g line, because the tank must be water-tight (2.0 mm walls and floor, 5 loops, 5 + 5 shells). Shrink try 2 (fx-r6-MS-2-3): foot frame bars 4 × 2.4 mm and bottle ribs 10 mm high would save about 2.3 g (about 97 g, still heavy); not taken, because the foot carries the full big bottle and the ribs locate it. See spec section 8.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim. No overhang island above 45°: the lip's outside is 43° from vertical, the stopper's neck step 40°.
- **Pouring lip (fixer fx-r5-MS-2-1, judge A r1):** the outside cone now starts at z = 149.6 and meets the collar at z = 156.0, 1.0 mm below the Fill line (`LIP_OUT_LOW`; it met it 0.6 mm above, which left a 1.05 mm wall at the top of the cone). The wall measured normal to the 45° inside cone is now 2.0 mm or more from z = 151 to the Fill line (`lip_wall_min()`, asserted in `assembly_checks()`). check_mesh: tank wall p05 1.99 mm (was thinner on the cone); the samples under 1.6 mm (p01 1.79, min 0.65) are at the edges of the dots, the rib marks and the jet windows, where a ray meets a cut edge, not water-holding walls.
- **Bridges:** the jet windows (4.5 mm roof) and the horizontal holes (1.5 and 2.5 mm) are short bridges. The scale prints on its back, so the pointer slot is not a bridge in print: its 7.0 mm is the slot's width along the bridge, and the printed span check_mesh.json reports for the scale is 3.4 mm (the bridge's height, `BRIDGE_H`).
- **Size:** the tank with its foot is the largest part, 150.2 × 136 × 166 mm (4 mm under the 170 mm envelope). Every part is at least 30 mm long (the stopper 32.6 mm, the float 32 mm).
- **Walls:** water-holding walls 2.0 mm; load-bearing frame bars 5 × 3 mm, ribs 3 mm; the scale's mast 2.4 mm. **`--minwall scale=0.9` (rule-23 deviation):** the 5th-percentile "wall" of the scale, 0.97 mm, is the narrow land between the 0.6 mm-deep cuts of a number's strokes and between a line and its number. These lands are marks, not walls: behind every cut there is 1.8 mm of mast.

## Fits (rule 25)
Clearances are per side unless the row says otherwise. "Worst" applies ±0.15 mm to the printed hole, slot or gap. No S / M / L variants: the stopper's taper adjusts itself, every other fit is free.

| joint | class | parameter(s) | nominal | worst (±0.15 mm) | adjustable feature |
|---|---|---|---|---|---|
| pointer in the scale's slot | free | `SLOT_CLR` (slot 7.0 × 3.2 for 6.0 × 2.2) | 0.50 | 0.35 | none needed; dry the slot |
| pointer foot in the float's pocket | free (rests there) | `FLOAT_POCKET_CLR` (pocket 6.5 × 2.7, 7 mm deep) | 0.25 | 0.10 | none |
| scale foot in a collar notch (y) | free / location | `LEG_CLR`, `LEG_T` (notch 3.5 for a 3.0 foot, 2.0 mm deep) | 0.25 | 0.10 | none; reprint the scale |
| scale tines outside the collar (x) | free / location | `LEG_CLR`, `TINE_W`, `TINE_LEN` | 0.25 | 0.10 | none; reprint the scale |
| float in the tank | free | `FLOAT_D` 32 in `TANK_ID` 38 | 3.0 | 2.85 | none |
| jet through its window | free | `WIN_W`, `WIN_H` 4.5 for a 2.5 mm jet | 1.0 | 0.85 | none |
| stopper in a hole's bore | taper wedge, 7° half-angle | `TAPER_DEG`, `BORE_D0` 5.5, `STOP_Z_TIP` −3.7, `STOP_GAP` 3.0 | seated, tip at −3.7 | seat moves ±1.22 mm along its axis; the tip stays 0.56 mm above the sink floor, the seal reaches 1.22 mm below and 6.75 mm above hole 2; the tab never lands first | the taper itself (±0.15 mm on bore or stopper moves the seat 0.61 mm each) |

- **The holes** (`HOLE_D` 1.5 and 2.5 mm, the factor of the experiment) are printed at nominal and measured on the exported solid (open 0.06 mm inside the edge, plastic 0.06 mm outside, in four directions). They are 2.0 mm long (`ORIFICE_L`, the water-tight wall: l/d 1.33 and 0.80; model.py's `cd_ratio` range covers a long small hole). They print sideways; their roundness is untested (Needs a human). ±0.15 mm is about ±20 % of the 1.5 mm hole's area: the experiment relies on the ratio of the two holes and on T against L with the same hole, not on absolute times. Nothing is pushed into a hole to gauge it (it would change its size, booklet page 2); the adult checks it by eye (round and open, light through it) and by the times: hole 2's T should be well under half of hole 1's T. Judgement call (fixer fx-r5-MS-2-1, judge A r1 row 60 against the page-2 rule): no gauge pin, because the hole is the factor and a pushed gauge can enlarge it.
- **The bore leans out by 7°**, so its inner side is vertical: the wall between the water and the bore is 2.0 mm at every height, and a round stopper can still be turned a little in it.
- **Snap fits:** none. How each part comes off by hand: lift the scale straight up (feet out of the notches); lift the float out; lift the pointer out of the slot; pull the stopper up by its tab (a small twist helps); lift the big bottle off with both hands.

## Assembly geometry (checked in `assembly_checks()`)
1. **Zero:** z = 0 is the middle of both holes. Underside of the foot −6, inside floor −4.0, lip from 151 (inside radius 19 → 25 at 45°) to the Fill line 157, straight collar to the rim 160, notches for the scale's legs at 158 (water above the Fill line spills here first).
2. **Holes:** hole 1 (1 dot) faces −x turned 30° towards the reader (−y), hole 2 (2 dots) 30° the other way; both jets leave past the frame's open end.
3. **Pointer:** its top is exactly 112 mm above the water (asserted on the posed solids at 60, 80, 130, 150 and 157). Scale lines at 12, 32, 82, 102 and 109 mm above the rim (60, 80, 130, 150, Fill). Both stretches are 20 mm.
4. **Float:** 32 × 14 mm, about 10.8 mm deep with the pointer (6.8 + 1.9 g, model estimate; 9.2 to 12.5 mm for ±15 % mass). At L's end (60) its bottom is 3.2 mm above the inside ribs (1.5 mm or more at +15 % mass). Empty, it rests on at least two of the three inside ribs (top 46 mm) wherever it sits, and the pointer's top is still 4.8 mm up in the slot. At the Fill line its top is 3.8 mm under the bridge (2.8 mm if filled to the notches).
5. **The float cannot drop off the pointer or wedge:** the pointer stands in the float's pocket and the float carries it; the scale's slot holds the pointer's top, so its foot cannot leave the pocket (the float moves at most 3 mm). Even fully tilted the float (diagonal 34.9 mm) is narrower than the tank (38 mm). With the scale on, the float cannot come out.
6. **Big bottle (80 to 110 mm wide) lies ALONG the two ribs, in the dip between them** (its length runs the same way as the ribs, across the foot; its ends reach past the foot's long sides; it touches the top inner edge of both ribs). It sits 7.6 mm (80 mm), 6.6 mm (90 mm) and 5.3 mm (110 mm) below the rib tops, 2.6 mm or more from the tank, 3.4 mm or more above the frame. No part intersects another in any state (`assembly_checks.json`).
7. **Stoppers (×2):** in either bore, with its tab pointing away from the tank, a stopper clears the tank, the scale and the other hole's jet. With a stopper in each hole (while filling) the two do not touch (0 mm³), their tabs' ends are 52.7 mm apart, and the stopper left in the other hole, even at its highest seat, leaves the pulled one's jet window clear.

## Tipping (raised load; hand statics on the solids' positions and estimated grams; model estimate, not bench-tested)
The least sideways push that starts to tip the whole clock (rigid foot, flat sink floor), over the weakest edge of its footprint. The bottle's ends, which would touch the sink floor after a small tilt, are not counted. Target 2.0 N at the top of the scale (orchestrator's limit, not GUIDANCE).

| case | at the rim (166 mm above the sink floor) | at the top of the scale (281 mm) | edge |
|---|---|---|---|
| full tank, full 1.5 L bottle | 5.7 N | 3.4 N | the bottle end |
| water at 60 mm, full 1.5 L bottle | 4.9 N | 2.9 N | the bottle end |
| full tank, full 2 L bottle | 7.0 N | 4.1 N | the bottle end |
| all worst: water at 60, prints −10 %, 1.4 L in a 30 g bottle, 15 mm off the middle | 4.6 N | **2.7 N** | the bottle end |
| bottle missing (never allowed) | 0.5 N | 0.3 N | the holes' end |

Positive retention (no part next to a hand is held by gravity alone): the scale by its notches and tines, the float under the bridge, the pointer in the slot, the stopper by its taper, the big bottle in the dip between the ribs (at least 5.3 mm deep).

## Print quantities per file
| file | qty |
|---|---|
| `out/tank` | 1 |
| `out/scale` | 1 |
| `out/float` | 1 |
| `out/pointer` | 1 |
| `out/stopper` | 2 |

One plate on a 220 mm bed (`dist/print/MS-2/bed_220mm/`), two plates on the A1 mini (`bed_180mm/`). `tools/print_pack.py` writes `HOW_TO_PRINT.md` with the stock profile only, so the fixer fx-r5-MS-2-1 (judge A r1) appended the water-tight settings (wall loops 5, top / bottom shells 5 / 5, seam Back) to `dist/print/MS-2/HOW_TO_PRINT.md` after the pack was written; they are also on page 2 of the booklet (`contract.adult_prep` "print_settings"). Re-running `print_pack.py` drops that section: append it again (a shared-tool change to carry per-episode settings is reported, not done).

## After printing (adult; each job is on page 2)
- **Clear the prints:** peel off any first-layer lip with the fingers; no blade.
- **Test fit (2 min), right after printing:** push each stopper into each hole's bore (it stops firmly with its tab above the boss); put the scale's two feet into the collar notches; the pointer must slide freely through the slot and stand in the float's pocket; lay the big bottle along the ribs, in the dip: it must not touch the tank.
- **Leak test (8 min, as on booklet page 2), the same day:** in the empty sink, big bottle on the ribs first, a stopper in each hole; fill to the Fill line and wait 1 minute; look for drops on the walls, under the floor and at the stoppers; pull out one stopper and let the tank run empty; swap the two stoppers and test again. Water coming out of the top of a socket means its stopper is not pushed in. Float: it must not take in water (water reaching the notches before the pointer reaches the Fill line means it has). A part that weeps is reprinted with flow ratio +5 % and the outer and inner wall speed halved; it is never sealed with glue or anything else.

## Printer compatibility
Stock profiles named in `print/compatibility.md` (sources: `print/compatibility.md`, with each profile's URL), 0.4 mm nozzle, 0.20 mm layers, with the water-tight changes above: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M".

## Licence
Redesign from concept (CAND-477, spec section 11); original geometry, no outside numbers or sources.

## Needs a human
- **Slicer run:** slice the plate (A1, Generic PLA @BBL A1, wall loops 5, shells 5 / 5, seam Back) and record grams and hours; about 99 g and 2.9 h (water-tight settings) are model estimates.
- **Leak test of a real print:** tank walls, floor, the wall round each hole, the stopper's seal, and the float. Whether 2.0 mm walls with 5 loops are water-tight is not tested here.
- **The holes:** measure both printed holes (1.5 and 2.5 mm, printed sideways) and time a run against the model.
- **Bench test:** the 2-minute test fit; the stopper's taper (seal, and that fingers can pull it straight out by the tab from a full tank, the other hand on the foot); the pointer sliding wet; the tipping push and any sliding with a real 1.5 L and 2 L bottle on a real sink floor; the bending of the 3 mm frame bars under the bottle.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (the tank, 150 × 136 × 166 mm, is the tightest, 14 mm to spare). Plates: `out/bed_180mm/plate_1.3mf` (tank, pointer, both stoppers, float) and `plate_2.3mf` (scale). Nothing has been sliced.
