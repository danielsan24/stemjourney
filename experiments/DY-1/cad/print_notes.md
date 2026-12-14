# DY-1 Straw Rocket Range: print notes

The parametric source is `dy_1.py` (build123d). Every fit, wall and clearance is a named constant at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`, the named points for the figures in `features.json`, the parts in `parts.json`, the assert results in `assembly_checks.json`. The family prints from the print pack `dist/print/DY-1/` (written by `tools/print_pack.py`). The run-5 bottle CAD (`superseded_run5/`) is not reused.

**Two parts, nothing carries air.** The launcher holds the long arm of the child's own bendy straw at 5°, 45° or 80°; the former is a rod the paper is rolled round. No words on any part: the numbers 5, 45, 80 and an arrow only.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each, printed alone; `check_mesh.json`) |
|---|---|---|---|---|---|---|---|---|---|
| launcher: foot 75 x 90 mm, holes 5, 45, 80 (7.4 mm bore, 30 mm long), numbers and arrow cut in the foot | 1 | `out/launcher` | 75 × 90 × 131.1 | PLA | foot on the bed, holes up; no supports, no brim | 0.20 mm | stock (15 %) | 48.0 | 1.44 |
| former: rod 7.5 mm, 110 mm above a 20 mm knob | 1 | `out/former` | 20 × 20 × 130.0 | PLA | knob on the bed, rod up; 5 mm brim | 0.20 mm | stock (15 %) | 6.5 | 0.28 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **52.9 g** (hard cap 90; design ≤ 72) | **1.63 h** (hard cap 5; design ≤ 3.6) |

The plate total is not the plain sum of the per-part hours: `tools/cad_check.py` (re-run 2026-12-12, fix-r8-DY-1-r1) removes each part's own 0.1 h start overhead, applies the stock settings line below and adds 0.15 h for the one plate, giving 1.63 h (`check_mesh.json` summary).

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock; no part needs other settings).

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` with the settings line above. No slicer in the build environment. Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. The tier is the one `cad_check.py` prints (see `check_mesh.json`).
- Stage 1 estimated about 37 g / 1.5 h. The launcher came out heavier: the three hole bodies stand on webs from the foot (no supports), and one cross wall ties the webs so a sideways push on a straw cannot bend them. Still light tier; no shrink pass needed.

## Mesh checks (`check_mesh.json`)
- Watertight, one body each; no supports, no raft. Brim: the former only (5 mm; a tall thin rod standing on a 20 mm knob).
- **Overhangs:** none over 45°. Hole bodies are rhombus prisms (faces 52° from horizontal); the 5 and 45 bores are teardrops (roof 50°); every back face is tilted so it faces at most 40° below horizontal (the 80-degree hole's square-cut end would otherwise be a flat overhang). No bridges.
- **Walls:** 1.6 mm round every bore (load-bearing), webs and cross wall 2.4 mm, foot 3.0 mm with 0.8 mm deep marks (2.2 mm stays under every cut).
- **Thin wall readings:** the launcher's min 0.09 mm and p01 0.43 mm in `check_mesh.json` are slivers at the edges of the cut marks and the chamfered back faces, not load-bearing walls; every load-bearing wall is listed above (p05 1.61 mm, the bore wall).
- **Size:** launcher 75 × 90 × 131 mm, former 20 × 20 × 130 mm: both ≥ 30 mm, no small part.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 | at +0.15 | adjustable feature |
|---|---|---|---|---|---|---|
| straw in its hole | bought object in a bore (≥ +0.15) | `HOLE_D` 7.4, straw 5–7 mm (`STRAW_MIN`, `STRAW_MAX`) | clearance 0.4 (7 mm straw) to 2.4 (5 mm straw) | 0.25 to 2.25 | 0.55 to 2.55 | one layer of tape round a thin straw where it sits in the hole; a straw over 7 mm is swapped for a thinner one (no printed variant: the part that varies is the bought straw) |
| rocket over the straw | free (+0.35…+0.50 or more) | `FORMER_D` 7.5 over straw ≤ 7.0 | 0.5 + paper slack | 0.35 | 0.65 | roll a new rocket a little looser |
| angle held by the hole | geometry | `HOLE_L` 30 | bare straw play: 4.6° (5 mm), 2.7° (6 mm), 0.8° (7 mm) | | | tape on a thin straw (5 mm straw + one tape layer: about 3.7°) |

The family measures its straw with the Week 1 straw ladder (`print/fit_coupon/`): a straw that passes the 7 mm step and not the 5 mm one is in range. Shop straws of 8 mm (the fit coupon notes give 5 to 8 mm) are out of range for the 7.4 mm bore and are swapped for a thinner straw, never forced.

## Assembly geometry (checked in `assembly_checks()`)
1. Foot's front edge on the launch line (x = 0), arrow down the lane. Holes left to right seen from behind: 5, 45, 80, 30 mm apart.
2. Every hole: the axis meets the back face 40 mm behind the line and 100 mm above the ground; 30 mm long. Front ends (x, z): hole 5 (−10, 103), hole 45 (−19, 121), hole 80 (−35, 130) mm; straw tips 100 mm further on.
3. Asserted on the exported solid: points on each bore axis are outside the part, wall points inside; a 7 mm straw along each bore and 100 mm beyond does not touch the launcher; the straw's short arm going back from just behind each back end is clear; a rocket with 12 mm fins on each straw clears the launcher and the other bodies.
4. **Tipping (model estimate, not bench-tested):** the bare launcher (about 48 g, centre of mass 31 mm behind the line, 37 mm up) tips under a forward push of about 0.15 N or a sideways push of about 0.2 N at the hole height. So one hand holds the foot whenever a straw goes in and while the child blows (contract `load_steps`). The straw is held by the hole's length; no printed part is removable next to the straw.

## What to expect (from `oracle.json`, model estimate)
Hole 45 farthest (spread 1.47 to 4.55 m); holes 5 and 80 shorter (0.44 to 1.82 m); hole 45 about 3.2 times hole 80 at nominal; open nose: within about 0.56 m. Lane needed at the most powerful corner: 8.7 m (lane 10 m).

## Print quantities per file
| file | print |
|---|---|
| `out/launcher` | 1 |
| `out/former` | 1 |

## Printer compatibility
Any FDM printer with a bed of at least 180 × 180 mm and 135 mm of height; PLA at the stock 0.20 mm profile (`print/compatibility.md`). A1 mini: native fit (the tallest part is 131 mm).

## Licence
Redesign from concept (CAND-211, read for understanding only); original geometry, Apache-2.0. No outside dimension used.

## Needs a human
- A slicer run (grams, hours, that the hole bodies print with no supports).
- A bench test: three straws of 5, 6 and 7 mm in each hole; the puff; the tipping push. It is the only check that the 23 % 'marginal' model case is rare in real homes; keep it listed.
- The 2-minute adult test fit right after printing: a straw's long arm into each hole up to the bend (loose: one layer of tape; too fat: a thinner straw), a rocket rolled on the former onto the straw.
