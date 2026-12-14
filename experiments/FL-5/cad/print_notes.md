# FL-5 Water Walks Uphill: print notes

The parametric source is `fl_5.py`. The stand, crank and cup are build123d solids; the screw's spiral is a twisted extrusion of its exact horizontal section (manifold3d), joined to the tube, core and shaft. Every fit, clearance, wall and travel is a named constant at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/`, mesh checks in `check_mesh.json` (written by `tools/cad_check.py`), the posed assembly checks in `assembly_checks.json`. Run `fl_5.py`, then `tools/cad_check.py FL-5 '{"screw":1,"stand":1,"crank":1,"cup":1}' --brim screw`, then `fl_5.py --checks` (writes `parts.json`, `oracle.json`, `features.json`).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| screw (tube Ø 33, spiral pitch 36, drip rim Ø 39, D-shaft with click groove) | 1 | `out/screw` | 39 × 39 × 147.0 | PLA | upright, mouth on the bed, 5 mm brim | 0.20 mm | stock (15 %) | 39.3 | 1.10 |
| stand (saddle, two stops each side, window (25) and top seat with horns (45), cup ledge, flag H, jug rails) | 1 | `out/stand` | 167 × 160 × 105.6 | PLA | base strips on the bed | 0.20 mm | stock (15 %) | 28.1 | 0.79 |
| crank (25 mm arm, four click fingers, arrows 1 and 2) | 1 | `out/crank` | 38 × 14 × 17.0 | PLA | arrows face on the bed, sleeve and knob up | 0.20 mm | stock (15 %) | 3.2 | 0.09 |
| cup (15 ml, grip tab, not-for-drinking symbol) | 1 | `out/cup` | 42 × 35 × 17.2 | PLA | bottom on the bed | 0.20 mm | stock (15 %) | 6.0 | 0.17 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **76.6 g** (hard cap 90; design ≤ 72) | **2.3 h** (hard cap 5; design ≤ 3.6) |

Table notes (fx-r5-FL-5-1): the table is written by `tools/notes_table.py`. Its 'est. h (each)' column is each part's time without the per-plate start (`check_mesh.json` est_hours less 0.1 h); the total adds 0.15 h per plate. '1 plates' in the total row is the tool's wording: one plate on a 220 mm bed. Every part is original work, Apache-2.0 (see Licence): screw, stand, crank and cup alike.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). No slicer is installed here (`QUESTIONS.md` Q-004); nothing was sliced or printed.
- **Print tier (`tools/capcheck.py`): medium, 1 point** (72–90 g / 3.6–5 h). The total is 76.6 g / 2.3 h (fx-r5-FL-5-2, round 2: the screw's tube wall went from 1.2 to 1.6 mm, `RI` 15.3 → 14.9, because the tube is load-bearing; +4.7 g on the screw, now 39.3 g). 13.4 g below the medium/heavy line.
- **Shrink pass (medium tier, fx-r5-FL-5-2):** one pass was tried for the 4.7 g the thicker tube adds. Nothing more comes off without breaking a rule: the stand's strips, posts and horns are already at the load-bearing minimum (2.0, 2.4 and 1.6 mm), the cup at 1.2 mm carries no load, the spiral is at 1.2 mm, and the screw's length, pitch and radii are the model's inputs (spout, flag and fill heights). Shortening the rails would weaken the jug's seat (assert 6). So the print stays at 76.6 g, medium tier, 1 point. If a slicer reads more than 90 g, the heavy tier applies (2 points) and a second shrink try is due.
- **Shrink pass (done in CAD):** 78.7 g → 71.6 g. Base strips 5 × 2.4 mm → 4 × 2.0 mm, post plates 3.0 → 2.4 mm with two windows each, cup walls 3.6 → 2.8 mm, the front base strip and part of the centre strip removed, spiral 1.25 → 1.2 mm. Then the jug's place was moved 14 mm right and 20 mm back (longer rails, +1.6 g) so the least tipping push at the knob's highest point went from about 2.5 N to 2.8 N, and the rails (4 mm), kerb (4 mm high) and stops pad were trimmed to come back to 71.9 g. Every assert was run again after the pass; every mark is in solid material (probed).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no rafts; the steepest overhang is 44° from vertical, apart from the one short bridge below.
- **Bridges:** longest about 10.9 mm (screw: the flat start of the spiral, 2.5 mm above the mouth, between the core (radius 4) and the wall (radius 14.9), held at both ends; 35 mm² of flat ceiling). Crank 3.4 mm (the arrow and digit cuts on the bed face), cup and stand 0.8 mm (ceilings of the 0.8 mm mark cuts).
- **Overhang area (fx-r5-FL-5-2):** `SLOPE` is now 1.1 (was 1.0): the spiral face falls 1.1 mm per mm towards the wall, 42.3° from vertical radially and steeper along the turn. A face-angle check on the exported `screw.stl` (every downward facet above the bed, by its normal): 421 mm² at 44–45°, **0 mm² between 45° and 60°**, and only the 35 mm² flat bridge at the spiral's start (above) steeper. `check_mesh.json` now reports 0.0 mm² overhang for the screw (it was 833 mm², of which about 833 mm² lay at 45–47° after the twist sampling).
- **Size:** the stand is the largest part, 166.7 × 160.0 × 105.6 mm; every part fits the 170 mm envelope. The screw stands 147 mm tall (39 mm across, 49 mm with its 5 mm brim). The smallest part is the crank, 38 mm long.
- **Walls (p05):** screw 1.19 mm (the 1.2 mm spiral, mesh sampling; the tube is 1.6 mm), stand 1.6 mm, crank 1.9 mm, cup 1.2 mm. Load-bearing walls are 1.6 mm or more (screw tube 1.6 mm, stand strips 2.0 mm thick, posts 2.4 mm, horn 1.6 mm, crank sleeve 1.9 mm); the cup's walls (1.2 mm) carry no load. No `--minwall` override.
- **The screw's tube is load-bearing, so its wall is 1.6 mm (fx-r5-FL-5-2, orchestrator decision, round 2):** the tube rests on the saddle and the seat stubs and is squeezed by the horn catches, so GUIDANCE 5.3's load-bearing minimum (1.6 mm) applies; `RI` = 14.9. The round-1 judgement call that kept 1.2 mm is withdrawn. The pockets are a little smaller (the bore's cross-section is about 5 % less); the model's turn ranges in the What to expect box do not change after rounding (`oracle.json`: 5–18 and 14–55).

## Fits (one row per fit in the source)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| crank bore on the shaft | location (+0.20, MC-1 `BOARD_LOC`) | `SHAFT_D` 8.0, `BORE_D` 8.20, flat `SHAFT_FLAT` 3.0 + `BORE_FLAT_CLR` 0.20 | 0.20 mm | 0.05 / 0.35 | four slotted click fingers open for a tight print |
| crank click | snap | `CLICK` 0.40 bead and groove, `CLICK_W` 0.50, fingers 12 mm, wall 1.9 mm | strain 1.12 % (with +0.075 worst bead) | ≤ 1.5 % | fingers flex; pull straight off to undo |
| crank sleeve to shoulder | free | `SLEEVE_GAP` 0.30 | 0.30 mm | 0.15 / 0.45 | – |
| tube in the window (each side) | free | `P_IN` 18.5 − `RO` 16.5 | 2.0 mm | 1.85 / 2.15 | – |
| 25-degree tube to the retaining stubs | free | `CLR_RETAIN` 1.5 | 1.5 mm | 1.35 / 1.65 | – |
| 45-degree horn catches | snap | `CATCH_IN` 15.5 (1.0 mm inside the tube), horn 1.6 mm thick, 18.5 mm to the catch | strain 1.0 % | 0.85 / 1.15 mm interference | horns flex; press the tube out between them with two hands |
| cup between the guide lips (each side) | free | `CUP_FREE` 0.40 | 0.40 mm | 0.25 / 0.55 | – |
| cup to the back stops | free | `CUP_FREE` 0.40 | 0.40 mm | 0.25 / 0.55 | – |
| spiral start above the mouth | clearance | `FLIGHT_Z0` 2.5 (the 25-degree stop tips reach about 1.4 mm into the mouth at 45) | 1.1 mm | – | – |
| seat corners, saddle edge, stop pins | contact (geometry) | `A25`, `A45` 10.0; `STOP25` (15.0, 5.3), `STOP45` (13.0, 9.2); `SADDLE_T` 3.0 | 0 (touching) | the printed corner rounding is inside the model's ±1° seat range | – |

The fit-gauge coupon of Week 1 (`print/fit_coupon`): if your coupon's location fit was one hole tighter or looser than nominal, the crank's slotted fingers take up the 0.20 mm bore. A crank that will not click on, or slips, is reprinted (help row "The crank slips or won't click on"). `SLEEVE_GAP` 0.30 is not a fit between touching faces: it is the axial gap between the crank's sleeve and the screw's shoulder, so nothing rubs there.

No S/M/L variants (contract `variants` stays empty): the only fits that grip are snaps (crank fingers, horns), and a tight or loose print is reprinted, as the test fit on page 2 says.

## Assembly geometry (checked in `assembly_checks()`; all asserts pass)
1. **Saddle and stops.** The tube's bottom line rests on the saddle edge (x = 0, 17.0 mm above the stand's bottom, 11 mm under the fill line) 8 mm from the mouth, at both tilts. The mouth rests on two stops each side: the 25-degree pin and the 45-degree pin; each pin touches the rim (radius 15.9) at its own tilt and stays clear of the tube at the other. Asserted: 0.3 mm lower or further down meets saddle, seat and stops at both tilts.
2. **25 degrees (window).** The screw slides mouth first through the window (x 72–76) and rests on the two lower stub corners (y ± 10, 54.3 mm up). The upper stubs stop it lifting out (1.5 mm gap; lifted 2.1 mm it meets them). Asserted: the screw slides 0–120 mm along its axis without touching the stand.
3. **45 degrees (top seat).** The screw rests on the top of the upper stubs (y ± 10, 93.8 mm up) and clicks past two horn catches (1.0 mm); lifted 3.0 mm it meets them.
4. **Turning.** At both tilts the screw and crank turn a full turn (every 15°) without touching the stand or the cup. The crank overlaps the shaft only by the click bead (1.9 mm³).
5. **Cup.** Slides in from the front between two guide lips and stops on two back stops; its rim is 22.0 mm above the fill line (50.0 mm above the bottom). Water falls 11.8 mm right (25°) and 11.6 mm left (45°) of its centre, inside its 40 mm length.
6. **Flag H.** Top edge 50.0 mm above the fill line (78.0 mm above the bottom), centred at x = 145 and **at the spout's depth (y = 0)**, so the spout and the flag's top edge compare without parallax from straight in front at any eye height, including from above the sink's rim. (`model.py` uses x_flag 145 too; `oracle.json` x_flag_effect_mm 0.0.)
7. **Arrows.** Arrow 2 is clockwise seen from the crank end: with a right-hand spiral the pockets move up. Arrow 1 (anticlockwise) moves them down.
8. **Jug.** Kerb at y 30–32.4 mm, 4 mm high; rails at y 68–72 and 120–124 mm (48 mm apart inside; moved inwards in fx-r5-FL-5-2), from x −14 to 80. Asserted: a jug base of 80 or 110 mm, taken as a contact circle 10 mm smaller than the base (a rounded foot), set down at y = 91, 96 or 101 (up to 5 mm off the centre at (40, 96)), covers each rail by 6 mm or more (80 mm base) and 21 mm or more (110 mm base); the kerb is 8.6 mm from the posts. A jug whose top is up to 130 mm across stays about 15 mm from the knob's path at 45° (hand estimate).

### Tipping (model estimate, not bench-tested)
Steady horizontal push at the knob's highest point over a full turn (119 mm above the bottom at 25°, 149 mm at 45°); printed parts 35 % under water (0.49 N in water); jug 1.12 kg standing in water to the fill line (9.71 N for an 80 mm base, 8.56 N for 110 mm).

| tilt | 80 mm jug | 110 mm jug | no jug | weakest direction |
|---|---|---|---|---|
| 25° | 4.0 N | 3.6 N | 0.12 N | towards the jug side |
| 45° | 3.2 N | **2.8 N** | 0.09 N | towards the jug side |

With friction 0.2–0.3 the stand usually slides first, at 1.8–3.1 N. Why the jug range has an upper limit: the jug's weight in water falls as its base grows (more of it is pushed up by the water: 9.7 N at 80 mm, 8.6 N at 110 mm), the least tipping push falls with it (2.8 N at 110 mm, 45°), and a base wider than 110 mm no longer clears the kerb and the stand's back edge (y 32.4 to 138: 105.6 mm of room, the jug may hang over the back edge by a few mm). The 200 mm height limit keeps the jug bottom-heavy (judgement); the knob never comes nearer the jug's place than about 10 mm in plan (knob at y ≤ 31 mm, front of a 110 mm base at y 41 mm), at any height. **Fallback ballast (fx-r6-FL-5-3, judges B and R, round 2):** a 1.5 litre plastic bottle, full and capped (1.53 kg, about 90 mm across), standing in the jug's place: weight in water 13.4 N, least tipping push 5.3 N at 25° and **4.2 N at 45°** (towards the jug side), from `tipping()` with JUG_KG 1.53 and JUG_D 90 (same model). It is taller than 200 mm (about 300 mm), so it is the one exception to the height limit: it is clear of the knob, and the bottle itself tips over at about 2 N at its top (13.4 N × 40 mm / 300 mm), away from the child; the Stop-if line ("the jug slips or tips") covers it. Without the jug, about 0.1 N tips it: the full jug is required. Retention: the screw is held by the window (25°) and the horn catches (45°), the crank by its click, the jug by the kerb; the cup is held sideways by the lips and the back stops and is lifted out by hand on purpose (it is a container, not a raised load).

## Print quantities per file
| file | qty |
|---|---|
| `out/screw.3mf` | 1 (5 mm brim) |
| `out/stand.3mf` | 1 |
| `out/crank.3mf` | 1 |
| `out/cup.3mf` | 1 |

Plates: `dist/print/FL-5/bed_220mm/` (1 plate; this plate is in the print pack only, not in `out/`) and `dist/print/FL-5/bed_180mm/` (2 plates).

## Printer compatibility
Use the stock profile on each printer, as named in `print/compatibility.md`: Bambu Lab A1 (**Generic PLA @BBL A1**), Bambu Lab P2S (**Generic PLA @BBL P2S**), Prusa CORE One+ (**Generic PLA @COREONE HF0.4**), Creality K3 (**Generic PLA @Creality K3**), 0.20 mm layers and the profile's walls. A brim of 5 mm on the screw only (147 mm tall on a 39 mm foot).
- A1 mini (HUMAN_DIRECTIVES 15): stock profile **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

## A1 mini
A1 mini: native fit. Every part, in the orientation above and with the screw's brim, fits the A1 mini's 180 × 180 × 180 mm printable area (tightest: the stand, 6.6 mm spare). Plates: `out/bed_180mm/` and `dist/print/FL-5/bed_180mm/` (2 plates, about 2.3 h). Not sliced.

## Licence
Redesign from concept: the Archimedes screw is an ancient public-domain idea. No geometry, text or images were copied (CAND-147 was not opened for geometry). No outside source, no outside number. The 8.0 mm shaft and the 8.20 location bore are the project's own MC-1 standard.

## Needs a human
- A slicer run with the stock profiles: grams and hours (the estimate is 0.1 g under the light line).
- The 2-minute test fit right after printing: crank clicks on and stays; screw in both positions (25 through the window, 45 clicks into the top seat), turns freely, crank touches nothing; cup slides in and out.
- A bench test in a sink and a washing-up bowl: turn counts at 25 and 45, the spout against flag H read from in front and from above the rim, the air gap at the mouth at 45 (spec §6), the horn click force, the tipping and sliding pushes above. At 45, also check for creep: water running down the outside of the tube instead of falling into the cup (help row "Water runs down the outside of the screw"). If it creeps at one turn a second with a dried rim, give the drip rim a sharp downward edge in `fl_5.py` (its underside sloping down away from the lip at 45°) and print the screw again.
