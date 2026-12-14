# AC-3 The Dancing Pendulums: print notes

The parametric source is `ac_3.py` (build123d); its asserts are in `ac_3_checks.py` (`assembly_checks()`, run at every export, 285 checks). Every fit, clearance, wall and travel is a named parameter at the top of `ac_3.py`; the experiment's numbers (gauge lengths, beam height, hook-to-middle, pitch, disc) are imported from `experiments/AC-3/model.py`, never retyped. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, in print orientation), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `variants.json` (help-row routes; no printed variants), `features.json` (named points: assembly frame with z = 0 the beam line, plus part frames), `assembly_poses.json`, `oracle.json`, `assembly_checks.json`. Parts: stand ×2, beam half ×2, bob ×6, heavy bob ×1, gauge ×1.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand (post, foot with flange, head with two skewer holes) | 2 | `out/stand` | 140 × 165 × 16.5 | PLA | flat on its plain inner face, flange up | 0.20 mm | stock (15 %) | 9.9 | 0.28 |
| beam half (two rails with skewer holes, web with 6 string holes and 6 cleats, dots) | 2 | `out/beam_half` | 106 × 59 × 8.7 | PLA | underside on the bed, cleats up | 0.20 mm | stock (15 %) | 10.9 | 0.31 |
| bob (disc 32 mm with hook slot and middle hole) | 6 | `out/bob` | 32 × 32 × 4.0 | PLA | flat on one face | 0.20 mm | stock (15 %) | 2.5 | 0.07 |
| heavy bob (disc 32 x 7 mm, two M8 washers sealed in by a print pause, ring mark) | 1 | `out/heavy_bob` | 32 × 32 × 7.0 | PLA | flat, ring up; pause before the 5.6 mm layer | 0.20 mm | stock (15 %) | 3.8 | 0.11 |
| gauge (lines 1-6, window, check hole) | 1 | `out/gauge` | 16 × 134 × 2.0 | PLA | flat on its plain back | 0.20 mm | stock (15 %) | 4.3 | 0.12 |
| **episode total** (3 plates, +0.15 h each) | | | | | | | | **64.7 g** (hard cap 90; design ≤ 72) | **2.28 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Target 72 g / 3.6 h, hard cap 90 g / 5 h (`check_mesh.json`).
- **Tier: light (0 points), 64.7 g / 2.28 h**, 10 % under 72 g. Two plates on a 220 mm bed, three on the A1 mini (`dist/print/AC-3/`).
- **Shrink pass** (the first build was 113 g, heavy): the beam halves' full-length rails became short skewer tubes (5 per side) joined to a 12 mm web strip by ribs, cleats moved in line with the holes; the stands lost 1.5 mm of thickness, slimmer post and foot, flange only as two end tabs; the bobs are 4 mm thick (was 6); the gauge is 16 × 134 mm. Every wall is still ≥ 1.6 mm where it carries load, every mark is in solid material, the foot is still 140 mm long.
- Two M8 washers (about 1.8 g each, steel) go into the heavy bob: 7.5 g in all, about 3 times a bob (2.5 g).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body (the heavy bob's washer pocket joins the middle hole through a 1 mm slit, so it is one connected solid). No supports, no raft, no brim.
- **Overhangs:** cleat caps 45°; the skewer holes in the beam halves are teardrops (45° roof, 0.9 mm flat); the tube segments are square below the axis and 45° above; the heavy bob's pocket roof is a ring bridge of at most 16.8 mm (printed over the washers after the pause). The beam's dots are 0.6 mm deep in upright faces.
- **Size:** the stand is the largest part, 140 × 165.5 × 16.5 mm. Every part is at least 30 mm (bob 32 mm).
- **Walls:** stand 4.5 mm plate, beam web 2.0, tube walls 1.6 (2.2 behind the dots), bob 4.0, heavy bob floor and roof 1.6, slot-to-pocket wall ≥ 1.2. **Rule-23 deviation:** the gauge is checked with `--minwall gauge=1.0`: its 5th-percentile wall (1.12 mm) comes from the 0.4 mm bed chamfers and the lands between the cut numbers; under the cut lines 1.4 mm remain; the gauge carries no load.

## Fits (rule 25)
"Worst" applies ±0.15 mm to the printed hole. Clearances are totals across the hole. No S/M/L variants (spec section 6): every fit is with a bought object and is free; the adjustable feature is tape.

| joint | class | parameter(s) | nominal | worst (±0.15 mm) | adjustable feature |
|---|---|---|---|---|---|
| skewer 3–4 mm in a stand hole and a beam tube | free, bought | `SKEWER_HOLE_D` 4.3 (beam: 45° teardrop, `TEARDROP_FLAT` 0.45) | 0.3 (4 mm skewer) – 1.3 (3 mm) | 0.15 / 1.45 | loose: one turn of tape round the skewer; over 4 mm: another skewer |
| string ≤ 1.5 mm through a beam hole | free, bought | `STRING_HOLE_D` 2.0 | 0.5 | 0.35 / 0.65 | none (the test fit pushes one string through) |
| string loop in a bob's hook slot | free, bought | `HOOK_W` 2.5 | 1.0 | 0.85 / 1.15 | none |
| M8 washer hole on the heavy bob's peg | free, bought | `PEG_D` = 8.4 − `PEG_CLR` 0.4 | 0.4 | 0.25 / 0.55 | none (centres the washers to 0.2 mm) |
| M8 washer in the pocket (across) | free, bought | `POCKET_D` = 16 + `POCKET_CLR` 0.8 | 0.8 | 0.65 / 0.95 | none |
| two M8 washers in the pocket (height) | free, bought | `POCKET_H` = 2 × 1.8 + `POCKET_SPARE` 0.2 | 0.2 over the thickest | 0.05 / 0.35 | none |
| gauge check hole (skewer go / no-go) | go / no-go | `CHECK_HOLE_D` 3.0 | 0 for a 3.0 skewer | −0.15 / +0.15 | a 3.0–3.15 skewer may pass at +0.15: use a thicker one |
| beam half between the stands | free | `BEAM_END_CLR` 0.25 per half | 0.5 | 0.2 / 0.8 | tape flags on the skewer ends |

- **Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** print and check the coupon first. If the smallest coupon hole your 4 mm skewer slides through without pushing (your free fit) is larger than 4.3 mm, add one turn of tape round the skewer; to change the part instead, `SKEWER_HOLE_D` is the parameter (the string, hook and washer fits use the coupon's free-fit row the same way: `STRING_HOLE_D`, `HOOK_W`, `PEG_CLR`, `POCKET_CLR`).
- **First-layer chamfers** (0.4 mm) on every bed-face edge: the beam halves' underside outline and string holes, the bobs' middle hole and hook slot, the stand's skewer holes, the gauge's outline (not its top reference edge) and check hole.
- **Snap fits:** none. Everything comes apart by hand: peel the tape flags, slide the stands and halves off the skewers; unhook a bob by lifting it 2 mm and sliding the loop out of the slot.

## How things stay put (retention, LESSONS 49)
- **Bob on its loop:** the loop rests at the top of a bent slot, 13.0 mm above the middle hole (1 mm string). The bob's weight presses the slot's top onto the string. To come off, the string must go 2.05 mm DOWN the slot to the dip (the bob lifted against its weight), then up and out at the rim on the right: a lip, not gravity alone (`hook_lip`).
- **Washers in the heavy bob: sealed by a print pause.** The heavy bob prints with an open ring pocket round a peg. In the slicer, add a pause before the layer at **5.6 mm** (layer 28 at 0.20 mm). When the printer stops, drop two M8 washers onto the peg (they sit flat, at most 3.6 mm high, the pocket is 3.8), then resume: the printer closes a 1.6 mm roof over them. Floor, roof, outer wall and peg are solid; the only opening is a 1 mm slit into the middle hole. **No washer can come out unless the part is broken.** No glue. If the heavy bob's ring or seam cracks: bin it, stop the session, print a new one.
- **Beam halves:** threaded on both skewers (cannot turn), held between the two stands; the second half is the same part turned round.
- **Stands:** on the skewers; a small flag of tape folded round each skewer end outside each stand (4 flags), and both feet taped to the table on session day (below).
- **Strings:** two wraps round a lipped cleat (6 mm neck, 8.5 mm cap) and a strip of tape.

## Tipping check (model estimate, not bench-tested)
Frame with six bobs about 60 g (part masses from `check_mesh.json`, bamboo skewers assumed 0.7 g/cm³), centre of mass 105 mm above the table, 5 mm behind the row. The worst place to push is at the skewers, 160 mm above the table:
- **untaped, it tips at about 0.24 N pushed backwards, 0.27 N forwards** (about the ends of the 140 mm foot) and 0.45 N sideways (about a flange tab's edge);
- the swinging bobs pull on the beam with at most 0.06 N (six bobs in step, 2 cm, plus the heavy bob) and 0.09 N (Teo's start, 6 cm, if all six were in step); the ruler start pushes 0.03 N through the strings.
So the swing itself never tips the frame (margin 2.7 times), and no ballast is needed for the experiment. But 0.24 N is a light touch (about the weight of 25 g): a hand or the ruler knocking the frame tips it, and the strings, set to 1 mm the day before, are then off. **Added (judgement call): on session day the grown-up tapes both feet to the table, one strip of tape over each flange tab (4 strips).** Taped, the frame cannot tip or slide. Books are not needed.

## Assembly geometry (checked in `assembly_checks()`)
1. **Zero:** the beam line, the underside of the beam halves, where every string leaves its hole. Every length is measured down from it to a bob's middle hole. The middle hole is placed on the disc's centre of mass (0.2 mm left, 0.46 mm down of the outline's centre), so the gauge sets the length to the mass centre.
2. **Frame:** two stands (posts at the back, away from the child; feet 140 mm front to back), inner faces 212 mm apart; two skewers 50 mm apart (front and back), 4.5 mm above the beam line in the beam tubes, 161.5 mm above the table in the stands; frame 221 mm wide over the stands (245 mm over the flange tabs); a 240 mm skewer sticks out 9.5 mm each side. Beam line 156.0 mm above the table with a 3.5 mm skewer (155.4 to 156.6 for 3 to 4 mm).
3. **Pendulums:** six, 35 mm apart along the row (bob 1 at −87.5, the child's left; bob 6 at +87.5); each has two string holes 28 mm apart along the row and two cleats on the beam's top, each 7 mm along the row from its hole towards the pendulum's middle. Bob 1 and bob 6 clear the stands by 2.5 mm, neighbours by 3 mm. The V of string lies along the row, so each bob swings front to back.
4. **Lengths (gauge lines):** 126, 109.5, 96, 84.5, 75.5, 67 mm. Bob 1's bottom is 14.0 mm above the table (13.4 to 14.6).
5. **Gauge:** held upright in front of the bob, marks to the child, its top edge flat against the beam's underside (solid web there along the whole beam); line N crosses bob N's middle hole in the 5 mm window.
6. **Ruler start:** a 250 mm ruler flat on the six front faces lies along the slope from bob 1 up to bob 6 (18.6°); the middles are within 6.4 mm of its line (disc radius 16); pushed back 20 mm it touches no stand, beam or the table. Span over the discs 217 mm.
7. **Swing poses checked:** rest, 20 mm back and forward, 60 mm (Teo) both ways, heavy bob in place of bob 3: no bob meets a stand, the beam, the table or a neighbour.
8. **Model on the CAD** (`experiments/AC-3/model.py`, nominal): 14.0, 15.0, 16.0, 17.0, 18.0, 19.0 swings in 10 s; ten swings 7.14 s (bob 1) and 5.25 s (bob 6); zig-zag at 5.0 s; together again at 10.0 s (gap 0.03 of a swing). The CAD bob's turning inertia (K² 63.7 mm² against the model's 65.3) and the 0.2 mm higher pivot on the hole's chamfer change the line-up by under 0.03 of a swing.
9. **String piece:** the longest pendulum needs about 393 mm (V 228, loop knot 30, hole to cleat 2 × 13.5, two wraps on each cleat 88, tails 40): **cut 45 cm pieces** (5.7 cm spare), 6 × 45 = 2.7 m.

## Print quantities per file
| file | qty |
|---|---|
| `out/stand` | 2 (the second is the same part; it is turned over when the frame is built) |
| `out/beam_half` | 2 (the second is turned round) |
| `out/bob` | 6 |
| `out/heavy_bob` | 1 (with a print pause at 5.6 mm and two M8 washers) |
| `out/gauge` | 1 |

Two plates on a 220 mm bed (`dist/print/AC-3/bed_220mm/`, the heavy bob on plate 1: the pause stops that plate once at 5.6 mm), three on the A1 mini (`bed_180mm/`, heavy bob on plate 2). No fit variants.

## After printing (adult; each job is on page 2 or 3)
- **Clear the prints:** peel off any first-layer lip with the fingers; no blade.
- **Test fit (2 min), right after printing, so a reprint is done before session day:** push a skewer through each stand hole and each beam tube (loose: one turn of tape; it must not slide through the gauge's check hole); push one string through a beam hole; hook a bob on a loop of string and lift it: it hangs straight and stays on.
- **Build the frame (3 min), the day before:** both skewers through one stand, both beam halves (dots to the front, 1-2-3 on the left, 4-5-6 on the right), the other stand; a small tape flag on each skewer end.
- **Session day, set-up:** frame in the middle of the table, posts at the back; **tape both feet to the table** (one strip over each flange tab).

## Printer compatibility
Stock profiles named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers, default walls and infill: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M". Every slicer of these printers can insert a pause at a layer (layer slider, "add pause").

## Licence
Redesign from concept (CAND-160, spec section 11); original geometry, no outside numbers or sources. The M8 washer size (16 × 8.4 × 1.6 mm) is the common ISO 7089 / DIN 125 size, named as a household item, not copied geometry.

## Needs a human
- **Slicer run:** slice both plates (A1, Generic PLA @BBL A1) with the pause at 5.6 mm and record grams and hours; 64.7 g and 2.28 h are model estimates.
- **Bench test:** the 2-minute test fit; the print pause with real M8 washers (do they sit below 5.4 mm, does the roof close cleanly); a bob hooked and unhooked by a 6-year-old; the line-up at 10 s with strings set by the gauge; how hard a push tips the untaped frame (model 0.24 N).

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (the stand, 140 × 165.5 × 16.5 mm, is the tightest, 7.3 mm to spare in height on the bed). Three plates (`bed_180mm/`). Nothing has been sliced.
