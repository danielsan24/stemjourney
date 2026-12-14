# OP-2 Infinite Patterns: print notes

The parametric source is `op_2.py` (build123d). Every fit, clearance, wall and mark is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `features.json` (named points in stand and mirror coordinates), `assembly_poses.json`, `oracle.json`, `assembly_checks.json` (asserted values). Parts: stand, mirror (and the fit variant stand L).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand (slot A, slots 90, 60, 45, cut labels, size letter M, L-shaped foot) | 1 | `out/stand` | 56 × 56 × 12.0 | PLA | flat underside down, slots open upwards | 0.20 mm | stock (15 %) | 12.7 | 0.36 |
| mirror (flat plate; the smooth bed face carries the foil) | 2 | `out/mirror` | 90 × 80 × 2.0 | PLA | flat, 90 x 80 face down | 0.20 mm | stock (15 %) | 16.1 | 0.45 |
| stand L (every slot 0.15 mm wider, letter L) | 0 | `out/stand_L` | 57 × 57 × 12.0 | PLA | flat underside down, slots open upwards | 0.20 mm | stock (15 %) | 12.7 | 0.36 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **44.9 g** (hard cap 90; design ≤ 72) | **1.41 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Infill:** the table prints at the stock 15 % infill, while the estimate model assumes 20 %: the grams and hours above are therefore slightly conservative.
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). The total and the number of plates are in the table. Print tier and caps come from `check_mesh.json`: light tier (design target 72 g / 3.6 h; 90 g / 5 h is the line between medium and heavy).
- **Per-part hours (A46, round 1):** the table's `est. h (each)` is `check_mesh.json` `parts[].est_hours` minus 0.1 h (tools/notes_table.py): the part's share without the start-up time, which is counted once per plate (+0.15 h) in the total. So the stand is 0.36 h here and 0.46 h in check_mesh.json, a mirror 0.45 h and 0.55 h; a single-part reprint (stand L alone, about 0.5 h with its plate time) uses the check_mesh.json figure.
- **Headroom:** about 38 % under the 72 g target. The mirrors are 2.0 mm plates and print nearly solid (about 16 g each): a thinner plate would bend under the foil wrap and blur the copies, so no lightening was tried on them.
- **Mirror height 80 mm (revision s2a2-r5-OP-2; was 55):** the sight-line check (below) showed that with 55 mm mirrors all the copies show only from an eye 8–10 cm up, which is 2.5–4.5 cm above the mirror tops and cannot be told to a child; from 30 cm up only the real arrow shows. With 80 mm mirrors, "one eye just above the tops of the mirrors" is itself the right place. Cost: +9.8 g and +0.28 h (35.1 g / 1.13 h → 44.9 g / 1.41 h), still the light tier.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim. No overhang above 45° and no bridge: the slots, the pocket and the labels are open upwards. No `--minwall` override.
- **Size:** the mirror is the longest part (90 × 80 mm); the stand is 56.4 × 56.4 × 12 mm. Every part is at least 30 mm in its largest size.
- **Walls:** the 5th-percentile wall is 1.32 mm on the stand and 2.0 mm on the mirror. The walls beside the slots are 2.0 mm or more; the slot floor and the foot are 1.6 and 2.0 mm. Where the walls between slots 45, 60 and 90 would be thinner than 1.6 mm (within about 17 mm of the corner) they are cut away (the pocket), so no thin sliver is left to snap. The thinnest material left is the land inside and between the 5 mm label figures (0.8 mm deep, not load-bearing). The stand's minimum readings in check_mesh.json (min 0.08 mm, p01 0.48 mm) sit on those label stroke edges, the 0.4 mm lead-in chamfers' feather edges at the slot mouths, and the rounded tip cut (TIP_R) at the corner: none is on a load path (the slots' walls are 2.0 mm or more, the floor 1.6 mm).

## Fits (rule 25)
Clearances are across the slot, over the plate. The column "at −0.15 / +0.15" applies −0.15 mm to the printed slot, then +0.15 mm to the printed plate.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| mirror in any slot (bare plate) | free / sliding | `MIRROR_T`, `SLOT_CLEAR` | 2.40 on 2.00 = +0.40 | +0.25 / +0.25 (both at once +0.10) | stand L (+0.15, `SLOT_CLEAR_L`); a folded strip of paper in the slot if loose |
| mirror wrapped in foil and tape (not printed: the wrap) | **sliding** (rule 25 class, at its loose end: +0.30 nominal is above the sliding band +0.15/+0.25 and below free +0.35; fx-r5-OP-2-2, A r2); wrap assumed 0.05–0.15 mm, **not verified** | `WRAP_ALLOW`, `WRAP_MIN`, `WRAP_MAX` | +0.30 over the wrapped plate (0.25 at the thickest wrap) | +0.15 / +0.15; both at once 0.00: **tight, print stand L** (+0.15) | stand L; rub the foil flat (fewer folds). Asserted in `assembly_checks()`: `rows["L"]["both"] > 0` (stand L takes the wrapped mirror at −0.15 slot and +0.15 plate at once: +0.15 mm) |
| mirror pushed to the end of its slot | stop, contact | `SLOT_W`, `WALL_OUT` (corner block) | the foil-side edge stops at the corner O | the foil faces meet within the free play across the slot: 0.35 mm (stand L 0.50) at worst | push both mirrors right to the end; a paper strip on the outer side |
| mirror leaning in its slot | free play over the slot depth | `SLOT_CLEAR`, `STAND_H`, `SLOT_FLOOR` | 1.65° (top of the mirror moves 2.3 mm) | stand L 2.48° (3.5 mm) | a folded strip of paper in the slot |
| lead-in on every slot | chamfer | `SLOT_CH` | 0.4 mm each side at the top | not a clearance | none |
| mirror's lead-in | chamfer round both faces | `MIRROR_CH` | 0.4 mm | not a clearance | none |

- **Week 1 fit-gauge coupon** (`print/fit_coupon/print_notes.md`): if your free-fit hole on the coupon's ladders was one or more steps larger than the object's nominal size (your printer prints holes small), print the stand L straight away instead of the stand M.
- **Fit list for the 180 mm bed:** not needed. Every native part fits 180 mm (A1 mini: native fit), so the module offers no `a1mini_build()`.
- **No outside numbers:** foil and tape thickness are assumptions (marked not verified), not taken from a source.

## Assembly geometry (for the booklet; checked in `assembly_checks()`)
1. **The stand** is a quarter-round block, 12 mm high, standing on the drawing paper, with an L-shaped foot behind the mirrors (out of sight in the V). Slot A runs along one straight side; slots 90, 60 and 45 fan out from the same corner. The angles measured on the exported stand are 90.0°, 60.0° and 45.0° from slot A (to 0.1°).
2. **Mirror A** goes in slot A, **the second mirror** in slot 90, 60 or 45. Each slot lies on the outside of its line, so the foil face of each mirror lies on the line and the two foil faces meet at the corner. Each slot has its label beside it: A, 45 and 90 on the side inside the V, 60 on its other side, nearer the corner than 90.
3. **End stop:** a solid block behind the corner. Mirror A and a mirror in slot 90 rest flat on it; a mirror in slot 60 or 45 rests on its corner edge. "Push both mirrors right to the end of their slots" closes the gap where the mirrors meet to the free play across the slot.
4. **Posed:** both mirrors (wrapped at the thickest assumed wrap) in slot A and slot 90, 60 or 45: no overlap between any two parts (0 mm³; the limit is 1 mm³).
5. **The mirrors stand on the slot floor** (1.6 mm above the paper), long (90 mm) edge down, and reach 50 mm past the stand; their tops are 81.6 mm above the paper. The real arrow (about 2 cm, across the V) goes on the V's middle line, 65 mm from the corner: halfway from the stand's round edge to the mirrors' far ends. It is re-centred after every move: 45° from mirror A at slot 90, 30° at 60, 22.5° at 45 (`features.json`: `drawing_spot_90`, `_60`, `_45`).
6. **Counts on the model:** the real arrow and its images in two mirrors at the measured angles, counted once round the circle: slot 90 gives 4, slot 60 gives 6, slot 45 gives 8, the real arrow too (`oracle.json`). Angle × count = 360 for every slot (the 9–12 multiply check).
6a. **Sight line (asserted, `sight_check()` with `model.sight_mask`):** a copy counts only if the line from the eye, unfolded round the corner, meets every mirror it bounces off inside the mirror (within 90 mm of the corner, above the slot floor, under the top edge, above the stand where the stand covers the mirror) and never runs through the stand; more than half the 2 cm arrow must be seen. **Stated eye: one eye (the other closed) just above the mirror tops, 95 mm above the paper, about 2 cm past the mirrors' far ends (110 mm from the corner), on the middle line.** Seen there: 4 / 6 / 8 (stand M and stand L). Window 85–110 mm up, 95–130 mm from the corner, up to 15 mm off the middle line: all copies in 139 of 144 positions (97 %). From 30 cm above the paper: 1 / 1 / 1; from 15 cm: 4 / 6 / 4; from 5 cm (below the tops): 3 / 5 / 5; 10 cm past the ends: 3 / 5 / 5. With the old 55 mm mirrors the same window gave 18 %, and "just above the tops" 26 %. The arrow left at 22.5° (not re-centred) still gives 4 / 6 / 8 here; re-centring stays in the booklet for the fair test. A mirror put in the wrong way up (80 mm edge down, 90 mm tall) still gives 4 / 6 / 8 from the same cue (83 % of its window). Geometry, not a bench test.
7. **Retention:** each mirror is held sideways by a wall on both sides of its slot (asserted on the solids at two radii); it lifts straight out by hand, which is how it is changed. Nothing snaps, clicks or is pressed in.

## Tipping (hand statics on the solids' positions and estimated grams, not a test)
A steady sideways push at the top of a mirror (81.6 mm above the paper), in 72 directions. Support: the stand's foot and the far bottom corners of both mirrors. Mass 44.9 g (model estimate).

| slot | least push that tips the built stand | direction |
|---|---|---|
| 90 | about 0.19 N | outwards over the foot behind the mirror in slot 90 |
| 60 | about 0.18 N | outwards over the foot behind mirror A |
| 45 | about 0.16 N | outwards over the foot behind mirror A |

**Model estimate, not bench-tested.** No load is raised: a tipped stand falls about 8 cm onto the table and the mirrors may come out of their slots. The L-shaped foot (2.7 g) nearly doubled these pushes. The booklet must say, at every mirror move, that the child holds the stand still with one hand (contract load steps).

## Print quantities per file
| file | print | when |
|---|---|---|
| `stand`, `mirror` | stand 1, mirror 2 | always |
| `stand_L` | 1 | only if a mirror will not go into a slot (the test fit) |

## After printing (adult; each job is on page 2 or 3)
- **Clear the prints (3 min):** pull any thread or thin edge off the slots, the labels and the mirror edges by hand, with no blade.
- **Test fit (2 min), right after printing:** one bare mirror in slot A, the other in slot 90, 60 and 45. It slides in without force and stands upright. If it will not go in, print the stand L before the session; if it leans a lot, a folded strip of paper in the slot holds it. The foil adds about 0.1 mm (assumed), so try once more after wrapping.
- **Foil and tape (4 min), the day before:** tear 5 pieces of foil (each about 10 × 12 cm: 90 mm + 2 × 5 mm folded over the short ends, 80 mm + 35 mm round the long edges onto the back) and about 16 short strips of tape. Do **not** wrap the mirrors: the child wraps them in the session (booklet steps 1–6; the first wrinkled wrap is the planned first look). **Test fit with foil (1 min):** wrap one mirror with the fifth piece as in steps 1–4, push it long edge down into slot A and slot 45, then unwrap it: it must still slide in; tight: print the stand L.
- **Plate:** print the mirrors on a smooth build plate if you have one; a textured plate gives a dimpled face that keeps the foil blurry. **Only a textured plate?** Turn on ironing for the top surface, and put the foil on that ironed top face (step 2 says "smoother-feeling side down", so the child finds it by feel). A mirror still blurry after a re-wrap, with a bumpy face: reprint it this way before the next session (booklet page 8, row 'Still blurry after a new wrap?').
- **Flat check:** each mirror must lie flat on the table with no corner lifting (part of the test fit, page 2); a rocking mirror is reprinted.

## Printer compatibility
Use the stock profiles named in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3**
- A1 mini: **Generic PLA @BBL A1M**, `A1 mini 0.4 nozzle`, `0.20mm Standard @BBL A1M`

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-228): no geometry, text, numbers or images were copied. The labels use the project's own stroke font (`tools/cadlib.py`).

## Needs a human
- **Slicer run:** grams and hours on both bed sizes; whether the 2.0 mm mirrors print flat (no warped corners) and whether the 5 mm cut labels are clear.
- **Sight line:** the eye window (just above the mirror tops, about 2 cm past their ends) and the 4 / 6 / 8 counts with real foil, by a child.
- **Test fit with real foil and tape:** the wrap thickness (assumed 0.05–0.15 mm) decides whether stand M or stand L fits; how much a mirror leans; whether the folded foil at the short end lets the mirror reach the end stop.
- **The corner:** whether the gap where the two foil faces meet (0.35 mm or less by the model) shows as a line in the pattern.
- **Counts:** 4, 6 and 8 arrows at slots 90, 60 and 45 with real foil in room light (the model's dimmest-copy assumption).
- **Tipping:** the push that tips the built stand, and whether a child's hand knocks it over in normal use.
- **Session:** the times of the wrap, the build and the counts (a timed family session; the booklet's minutes are model budgets, judge N r1).
- **Ironing:** whether an ironed top face on a textured plate is smooth enough for sharp copies.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area. Plates: `out/bed_180mm/plate_1.3mf` and `out/bed_180mm/variants.3mf` (stand L) in the CAD folder; in the print pack `dist/print/OP-2/bed_180mm/plate_1.3mf` (stand and both mirrors on one plate) and `dist/print/OP-2/bed_180mm/fit_variants.3mf` (stand L). Standard bed: `dist/print/OP-2/bed_220mm/plate_1.3mf`, one plate. Nothing has been sliced.
