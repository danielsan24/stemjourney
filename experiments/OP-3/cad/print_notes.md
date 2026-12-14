# OP-3 Rainbow Catcher: print notes

The parametric source is `op_3.py` (build123d). It imports `experiments/OP-1/cad/op_1.py` for the tube, its fits and the rib approach (one standard; OP-1 is not edited). Every fit, wall and clearance is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`, the named points and placements for the figures in `features.json`, the parts in `parts.json`. The family prints from the print pack `dist/print/OP-3/` (written by `tools/print_pack.py`).

**Two new parts and one reused part:** the slit cap (as an OP-1 lid, with an upright 0.8 × 20 mm slit) and the eye cap (a 30 × 20 mm window, a 12 mm hood and a rim that rests round one eye). The tube is the OP-1 tube, unchanged and not printed here (if the family has none: `dist/print/OP-1/single_parts/tube.3mf`, model estimate 18.1 g, 0.51 h). No words on any part: a triangle (the top mark) and the size letter only.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| slit cap: upright slit 0.8 x 20 mm, triangle and M on the top pad | 1 | `out/slit_cap` | 53 × 53 × 9.2 | PLA | outer face down, skirt up (no supports) | 0.20 mm | stock (15 %) | 6.6 | 0.19 |
| eye cap: window 30 x 20 mm, 12 mm hood, triangle and M on the top pad | 1 | `out/eye_cap` | 53 × 53 × 21.2 | PLA | rim down, skirt up (no supports) | 0.20 mm | stock (15 %) | 15.1 | 0.42 |
| slit cap L (only if the slit cap will not go on) | 0 | `out/slit_cap_L` | 53 × 54 × 9.2 | PLA | outer face down | 0.20 mm | stock (15 %) | 6.7 | 0.19 |
| eye cap L (only if the eye cap will not go on) | 0 | `out/eye_cap_L` | 53 × 54 × 21.2 | PLA | rim down | 0.20 mm | stock (15 %) | 15.2 | 0.42 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **21.7 g** (hard cap 90; design ≤ 72) | **0.76 h** (hard cap 5; design ≤ 3.6) |

**Filament:** black or another dark PLA for both caps (spec 8): a pale eye cap lets room light through the hood and washes out the dim blue stripe.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). No slicer is installed in the build environment (`QUESTIONS.md` Q-004). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. **Print tier: light** (0 points), about 21.7 g and 0.76 h for the two caps, 70 % under 72 g. With the OP-1 tube, if it has to be printed: about 40 g and 1.3 h.
- Stage 1 estimated 17 g / 0.5 h. The difference is the eye cap (15.1 g, not 10 g): printed rim down, its hood's inside narrows from the 44 × 40 mm rim opening to the window at ≤ 45°, so the face is carried by the hood walls and needs no support; the price is a solid hood between that slope and the square outside. The outside of the hood already tapers in at the rim (41°) to save what can be saved without an overhang. No shrink pass is needed (light tier).
- Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part. The L caps, if the test fit asks for one, add about 6.7 g / 0.2 h (slit cap L) or 15.2 g / 0.4 h (eye cap L).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim.
- **Overhangs:** none over 45°. Every 45-degree surface is drawn 1.15 high per 1 across (`CH_RISE`, 41°) because the mesh check counts 45.0° as over the limit: the eye cap's first-layer chamfers, the rim's outside taper, the bevel under each mark pad. The hood's inside slopes 30° (across) and 40° (up), about 43° at its corners. The slit's countersink opens upwards (no overhang).
- **Bridges:** none longer than the slit (0.8 mm).
- **Size:** the eye cap is the largest part, 52.85 × 53.45 × 21.2 mm (the 0.6 mm mark pad makes the 53.45). Inside the 170 mm envelope; both caps ≥ 30 mm in two directions, so no small part.
- **Walls:** p05 1.2 mm on every part. Skirts and faces 1.2 mm (as the OP-1 lids); the marks are cut into a 0.6 mm pad on the +y outside of each skirt, so 1.2 mm of wall stays under every cut. Nothing carries load (GUIDANCE 5.3: ≥ 1.2 for walls that carry no load). No rule-23 deviation.

## Fits (rule 25)
Clearances are diametral, across the flats of the square. The ±0.15 mm columns apply the printer variation to the opening and, separately, to the tube. The fit and the ribs are the OP-1 lids' (imported constants, not retyped).

| joint | class | parameter(s) | nominal (M) | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| slit cap skirt over the tube (front end) | free/sliding (+0.35…+0.50), with a light rib press | `TUBE_OUT` 50.0, `LID_CLEAR` 0.45 (skirt inside 50.45), `RIB_H` 0.35, `RIB_W` 4, `SKIRT_L` 8 (op_1) | +0.45; ribs press 0.125 mm per side | opening −0.15: +0.30, ribs 0.20; +0.15: +0.60, ribs 0.05. Tube +0.15 with opening −0.15: +0.15, ribs 0.275 (still goes on; the L cap if it is too stiff) | **slit cap L** (+0.20: skirt 50.65); **tape**: one layer round the tube end if it falls off |
| eye cap skirt over the tube (back end) | the same | the same | the same | the same | **eye cap L** (+0.20: skirt 50.65); **tape** |
| corner relief | not a fit | `INNER_R` 1.0 against `TUBE_R` 3.0 | 0.93 mm along the diagonal at the worst printer | – | – |
| slit cap stop | stop | `FACE_T` 1.2 | the tube's front end rests on the slit cap's face: tube front end 1.2 mm from the slit | – | – |
| eye cap stop | stop | `FACE_T` 1.2 | the tube's back end rests on the eye cap's face, round the lens card (the card is inside the tube's bore and never clamped, so its thickness does not move anything): face 65.0 mm from the slit | – | – |
| lens card in the eye cap (bought object) | inside the bore, clear of the ribs | `CARD_BORDER_X` 3, `CARD_BORDER_Y` 5, `CARD_MARGIN` 0.8, `TUBE_IN` 47.6 | at least 36 × 30 mm (window 30 × 20 + border; ≥ 30, not a small part), at most 46 × 46 mm (47.6 − 2 × 0.8; corners clear of the bore's rounded corners), 0.3–0.6 mm thick | the 46 mm card is 1.7 mm inside the ribs' 49.75 mm | the grown-up cuts round one lens (spec 8); a too-small border is taped with the strips on the top and bottom borders |
| the slit (not a fit: the optics) | – | `SLIT_W` 0.8, `SLIT_L` 20, `SLIT_LAND` 0.4, `BED_CH` 0.4 | 0.8 × 20 mm at a 0.4 mm land just inside the outer face; 0.4 mm bed chamfer outside, 45° countersink inside (thin edge) | first-layer squish narrows it (`model.py` slit_w 0.6–1.05): the blur stays 18–31 nm, the places do not move (`expected.md`) | none needed (contract `variants_note`) |
| the window (not a fit) | – | `WIN_W` 30, `WIN_H` 20, `HOOD_H` 12 | 30 × 20 mm, long side across (x), at the bottom of a 12 mm hood | – | – |

**Ribs (retention, brief §2.8).** Both caps are removable parts next to the child's hands and face: two thin vertical ribs (0.35 mm high, 4 mm wide) on the ±x inside walls of each skirt press lightly on the tube; the 1.2 mm skirt wall flexes. Strain at the largest press (0.275 mm): 0.77 % (≤ 1.5 % across layers). The ribs touch the tube in every printer corner except opening large with tube small, where the cap is a plain slide and the tape is the fix. **Undone by fingers:** pull the cap straight off. No snap fits.

## Assembly geometry (booklet steps; checked in `assembly_checks()`)
One zero for every length: **the slit** (the slit cap's outer face); +z runs to the eye. From `oracle.json` `stations_mm`:
screen −50 (about 5 cm) · slit 0 · tube front end 1.2 · tube back end and eye cap face (inside) 65.0 · grating film 64.8 (half a 0.4 mm card in front of the face; 64.7–64.85 for a 0.6–0.3 mm card) · eye cap face (outside) 66.2 · **rim 78.2** · pupil 84.2 (6 mm behind the rim, `model.py` assumption) · eye a hand away 184.2.
1. The grown-up has taped the lens card inside the eye cap's face the day before: centred on the window, the arrow along the window's long side, one tape strip on the card's top border and one on its bottom border (never over the window).
2. Push the slit cap onto one end of the tube, slit upright, triangle on top.
3. Push the eye cap onto the other end, rim outwards, its triangle on top on the same side as the slit cap's ("both ▲ on the same side"). Both triangles point towards the eye.
4. The tube's ends rest on the two faces; nothing else sets a distance.
Checked numerically: every fit at nominal and ±0.15 for M and L; rib press and strain; corner relief; the slit open at its drawn size at the land with solid face beside it; the window open at its drawn size; the rim open; the ribs and the cut triangle on the exported solids; the posed catcher (slit cap, tube, eye cap, the largest lens card) without overlaps (ribs excluded: they press by design); both triangles on the same (+y) side in the pose; the eye cap's pose (rim at 78.2 mm).

**Raised loads (brief §2.8):** none. The catcher is held in the child's two hands and the phone in the grown-up's; nothing stands on anything, so there is no tipping push to compute.

## What to expect (from `oracle.json`, model estimate)
`oracle.json` runs `experiments/OP-3/model.py` at its nominal values with the distances from `op_3.py`: film 64.8 mm from the slit (planned 65.3), film to rim 13.4 mm (planned 13.2), window 30 mm, slit 0.8 × 20 mm. The card sits inside the tube's bore, so the film is half a card in front of the eye cap's face, not on the tube's end: the rim is 78.2 mm from the slit, not 78.5 (contract tolerance ±1.0). With the rim round the eye the whole band is in view (1.00); from a hand away none of it (0.00, also at 7 cm); the window seen from the hand-away eye spans only 7.2° from the line, the band runs from 11.5° (violet) to 20.5° (red), a second, fainter band from 23.6°. The rays the eye uses cross the film 4.0 mm (violet) to 7.2 mm (red) from the window's centre on each side; the hood clears every one of them by at least 2.8 mm (pupil 3–10 mm behind the rim, ±4 mm off the axis). Places in the white band (0 near end, 1 far end): blue 0.10, green 0.43, red 0.80; yellow lights 0.43 and 0.80 only. The blue stripe is dim (0.05 of the white band's brightest). Effect size modelled, not bench-tested.

## Print quantities per file
- `slit_cap`, `eye_cap`: ×1 each, always (one plate on a 220 mm bed: `dist/print/OP-3/bed_220mm/plate_1.3mf`).
- `slit_cap_L`, `eye_cap_L`: ×0; only the cap that the test fit finds too tight (`dist/print/OP-3/bed_220mm/fit_variants.3mf` holds both; the single files are in `dist/print/OP-3/single_parts/`).
- The tube: not in this pack; reused from OP-1 (`dist/print/OP-1/single_parts/tube.3mf`).
- Print pack: `dist/print/OP-3/` — `bed_220mm/` 1 plate, `bed_180mm/` 1 plate, `single_parts/`, `HOW_TO_PRINT.md`, and `screens/` (the five colour pictures, written by `op_3.py --screens` after `tools/print_pack.py`; the master copy is `experiments/OP-3/screens/`).

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, at 0.20 mm layers and the profile's default walls:
- Bambu Lab A1 (https://bambulab.com/en/a1/tech-specs): **Generic PLA @BBL A1**
- Bambu Lab P2S (https://bambulab.com/en/p2s/specs): **Generic PLA @BBL P2S**
- Prusa CORE One+ (https://www.prusa3d.com/product/prusa-core-one/): **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3 (https://store.creality.com/products/k3-multi-material-multicolor-3d-printer): **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini (https://bambulab.com/en/a1-mini/tech-specs): **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

Print each part as in the files: slit cap outer face down (the slit is in the first layers), eye cap rim down (the rim is the first layer, the skirt's mouth the last). No supports, no brim. The walls are 1.2 mm: keep the profile's default of at least two wall lines.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini (https://bambulab.com/en/a1-mini/tech-specs): native fit. The largest part, the eye cap (52.85 × 53.45 × 21.2 mm), fits the A1 mini's full 180 × 180 × 180 mm printable area; both caps fit one plate: `dist/print/OP-3/bed_180mm/plate_1.3mf` and `fit_variants.3mf`. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-230: Woo & Ju, Phys. Educ. 2019, read for understanding only): no geometry, text or images copied. No outside dimension or method is used in `op_3.py`; the tube and its fits come from OP-1 (our own).

## Needs a human
- **Slicer run:** slice `dist/print/OP-3/bed_220mm/plate_1.3mf` with the A1 stock profile and replace the model estimates (grams, hours) in `check_mesh.json`, the spec and the booklet.
- **The 2-minute adult test fit (booklet p2, right after printing, so a reprint is done before session day):** push the slit cap onto one end of the tube and the eye cap onto the other. Each should slide on by hand and stay on when the tube is tipped. Too tight to push on by hand: never force; print that cap's L version (slit cap L or eye cap L). Falls off: one layer of tape round that end of the tube.
- **Bench test of the fit:** does the rib press (0.125 mm per side) feel like "slides on, stays on" on a real print of each cap? Record the printer and whether M or L was needed.
- **The slit:** hold the slit cap up to a lamp: a clean, even line of light 0.8 mm wide. A closed or ragged slit (first-layer squish) is a reprint with a slightly lower first-layer flow.
- **Bench test of the effect:** lens card taped as in step 1, phone at full brightness about 5 cm from the slit, rim round one eye: a band of colours each side of the line with the white picture; red far, green middle, blue near and dim (`expected.md`); from a hand away only the line. Also check that the colours run left and right (not up and down) with both triangles on top.
- **Rim comfort:** rest the rim (51 × 47 mm outside, 44 × 40 opening, 3.5 mm band with blunt edges) round a child-sized eye socket; it should not press on the nose.
- **Light-tightness:** with the room lit, the inside of the hood should look dark round the window; a glow through the hood means the filament is too pale.
