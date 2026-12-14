# AC-2 Stretch a Note: print notes

The parametric source is `ac_2.py` (build123d); its asserts are in `ac_2_checks.py` (`assembly_checks()`, run at every export). Every fit, clearance, wall and travel is a named parameter at the top of `ac_2.py`. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, in print orientation), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `variants.json`, `features.json` (named points in board coordinates: x = 0 the start post's middle, z = 0 the board's top face, child at −y), `assembly_poses.json`, `oracle.json`, `assembly_checks.json`. Parts: board, bridge (fit variant: bridge S).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| board (start post, posts A and B with lipped caps and root ribs, slots 90 / 60 / 30, cut numbers) | 1 | `out/board` | 168 × 58 × 17.7 | PLA | bottom on the bed, posts up | 0.20 mm | stock (15 %) | 31.9 | 0.89 |
| bridge (fin with foot and grooved top edge, letter M) | 1 | `out/bridge` | 26 × 44 × 3.6 | PLA | lying flat on its unmarked face | 0.20 mm | stock (15 %) | 3.0 | 0.08 |
| bridge S (fit variant: foot 0.15 mm thinner, letter S), only if the bridge is tight | 0 (1 if needed) | `out/bridge_S` | 26 × 44 × 3.6 | PLA | lying flat on its unmarked face | 0.20 mm | stock (15 %) | 3.0 | 0.08 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **34.9 g** (hard cap 90; design ≤ 72) | **1.12 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Target 72 g / 3.6 h, hard cap 90 g / 5 h (`check_mesh.json`).
- **Tier: light (0 points), 34.9 g / 1.12 h** for board and bridge. Bridge S (3.0 g, 0.18 h) is printed only if the bridge is tight. No shrink pass needed.

## Mesh checks (`check_mesh.json`)
- **Basics:** both parts (and bridge S) are watertight and one body. No supports, no raft, no brim.
- **Overhangs:** the underside of each post's cap is a 42° lip (from vertical); the bridge's ridge chamfer is 41° from vertical when printed lying flat. No bridges over 20 mm.
- **Size:** the board is the largest part, 168 × 58 × 17.7 mm (2 mm under the 170 mm envelope). Every part is at least 30 mm long (bridge 44 mm).
- **Walls:** board plate 5.0 mm, post necks 8 mm round, root ribs 3.2 mm (posts A, B) and 2.4 mm (start post) wide, bridge fin 3.6 mm (foot 3.6 / 3.45 on S), groove cheeks 3.5 mm. The 5th-percentile wall of bridge S (1.44 mm) is the land inside the cut letter S, not a wall.

## Fits (rule 25)
"Worst" applies ±0.15 mm to the printed slot. Clearances are totals across the slot.

| joint | class | parameter(s) | nominal | worst (±0.15 mm) | adjustable feature |
|---|---|---|---|---|---|
| bridge foot in a slot (along the board) | location | `SLOT_W` = `BRIDGE_T` 3.6 + `SLOT_CLR` 0.20 = 3.80 | 0.20 | 0.05 / 0.35 | bridge S if tight; a folded strip of paper if loose |
| bridge S foot in a slot | free | `FOOT_S_DELTA` 0.15 (foot 3.45) | 0.35 | 0.20 / 0.50 | a folded strip of paper if loose |
| bridge foot along the slot (across the board) | free | `FOOT_L` 28.0, `SLOT_LEN_CLR` 0.50 (slot 28.5) | 0.50 | 0.35 / 0.65 | none needed |
| foot depth | stop | `FOOT_D` 4.5 in `BOARD_T` 5.0; the bridge's two ends rest on the board 8 mm past each end of the slot | 0.5 short of the box | 0.35 | none |
| rubber band on a post (bought object) | bought | `NECK_H` 9.0 for bands up to `BAND_W_MAX` 8 mm wide; `POST_D` 8.0 | 1.0 | 0.85 | the band check (at most 8 mm wide) |
| the lip that keeps the band on | bought | `CAP_D` 12.0 over `POST_D` 8.0 (2.0 mm all round), `CAP_UNDER_H` 2.2 (42° lip) | — | — | none |

- **First-layer chamfers** (0.4 mm) on the bed-face edges of the board and of each slot, a 0.4 mm lead-in on each slot's top edges and on the foot's bottom edges.
- **Snap fits:** none. Everything comes apart by hand: lift the bridge straight up out of its slot; take the band off post A (or B) first, holding its end, stretching it over the cap; then off the start post.

## How the band is kept on the posts (the band cannot slip off towards a face)
Every post is a mushroom (with a root rib on its front, see "Post roots"): an **8 mm neck, 9 mm high**, where the band sits, under a **12 mm cap whose underside is a 42° lip** (2.0 mm over the neck all round). With the bridge in, the band's pull on a post points in and up, at most 32° above the board (bridge in slot 30, or slot 90 with post A; `assembly_checks.json` "lip_push"). The lip's underside meets that pull at 48° from the board, so the pull presses the band into the corner between the neck and the lip, and the part of the pull along the lip points back down to the neck: the band cannot ride up over the lip. To come off, it must be stretched by hand over the 12 mm cap. A band that was not pushed to the foot of the post climbs at most to that corner (its middle about 8.7 mm up; the steps between slots then change by under 0.2 semitones, `oracle.json`); the help row "The band slips up a post" puts it back at the foot.

**Posts A and B sit 10 mm either side of the board's middle line** (A on the far side, B on the child's side). In one line, the band hooked on post B would run through post A; offset, it passes post A's cap with 2.6 mm to spare even for an 8 mm band lying flat. Every length stays along the board: the offset adds 0.35 % to a strand (the model's lengths are along the board).

## Assembly geometry (checked in `assembly_checks()`)
1. **Zero:** the middle of the start post. Slots at 30, 60 and 90 mm from it along the board (their middle lines); post A at 120, post B at 150. Numbers 0, 30, 60, 90 and the letter B are cut in a row on the child's side, each in line with its slot or post; the letter A is beside post A on the far side.
2. **Bridge:** foot down into a slot, groove up, its 44 mm length across the board. Either face can face the start post. Its top edge (the groove floor, 34 mm wide, 1.5 mm deep) stands **20 mm above the board** over the slot's middle line: 89.9 to 90.1 mm from the zero for the bridge (60, 30 the same), 89.75 to 90.25 for bridge S (posed in every slot, both ways round, pushed to either side; no overlap with the board).
3. **Band:** one end round the start post, the other round post A (Try this too: post B), both at the foot of the post (about 1 mm up). Without the bridge it lies on the board (the thup). With it, both sides lie in the groove; the plucked part runs from the start post to the bridge, its middle 10.5 mm above the board at 45, 30 or 15 mm from the zero.
4. **Model on the CAD** (`experiments/AC-2/model.py`, nominal assumptions): 90 → 60 +6.8 semitones, 60 → 30 +12.3, 90 → 30 +19.0, post A → post B at slot 60 +4.0 (band at the post foot); with the band climbed to the lip +6.9, +12.1, +19.0, +4.2.

## Loads (model estimate, not bench-tested)
Tension from the model's stretch with a neo-Hookean band (E 1.5 MPa, 3 mm² nominal; worst E 3 MPa, 9 mm², flat length 60 mm on post B: stretch 2.83). Per side of the band: about 2.3 N nominal, 24 N at the worst. Pull on one post (both sides of the band): up to about 49 N, at most 32° above the board. The start post carries the same pull as post A or B. Down on the bridge: about 3.5 N nominal, up to 36 N. **No raised load:** the board lies flat on the box. **Retention:** the bridge sits 4.5 mm deep in a through slot (it can lean at most 4.5°) and the band presses it down; the band is held by the lips; nothing is held by gravity alone.

### Post roots (r5 revision, stage 2A s2a2-r5-AC-2; asserts `post_start_root_margin`, `post_A_root_margin`, `post_B_root_margin`, target margin ≥ 3)
**What changed.** Each post has a **root rib** on its front, the side that faces the bridge. A stretched band wraps round the back of a post and leaves it by two strands, one each side, about 8 mm apart. So the front of the neck, between the strands, never carries the band. The rib thickens the root in the direction of the pull. The neck (8 mm across, 9 mm high), the 12 mm cap and its 42° lip, the slots, the post positions and the board's outline do not change; no fit changes. Rib sizes (width across the pull × reach out from the neck × height on the neck, top sloping at 45°, no overhang):
- **posts A and B:** 3.2 × 5.0 × 5.0 mm (`RIB_AB`), pointing at the start post. The band beyond the bridge is never plucked.
- **start post:** 2.4 × 3.0 × 3.0 mm (`RIB_START`), pointing along the board. The plucked part starts here, so this rib is lower and shorter. Assert `rib_start_no_buzz`: with the swing envelope of `model.py` (swing × sin(πx/L)), a strand reaches the rib only with a swing of **5.3 mm or more** towards the other strand (the model's swing is 4 mm nominal, 8 mm at most; the other strand is 8 mm away).
- Asserts `rib_*_on_solid`, `rib_*_back_bare` (the neck is bare where the band wraps and above the rib) and `rib_clears_strands`: every strand (bands 0.6 to 2 mm thick, to post A or B) passes a rib with **2.2 mm** to spare.

**The calculation** (`ac_2_checks.py` `root_sections()`, numbers in `assembly_checks.json` → `loads.posts`):
1. Pull F = 2 × 24.3 = **48.6 N**, with a vertical part F sin 32.3° = 26 N.
2. Moment arm: the band pushed up into the corner under the lip (its top edge at 9 mm). The pull grows with the band's cross-section A ≤ min(9 mm², w × 2 mm), and its middle is at 9 − w/2. The largest product is a band **4.5 mm wide, 2 mm thick, middle 6.75 mm up**. Narrower bands pull less, and wider bands sit lower.
3. Section: only the printed skin counts: **1.2 mm** of perimeters round the neck and the rib, with no infill (stock profile). It is taken at 11 heights from the root to the top of the rib (the rib's reach shrinks with height). The band side, the back, is in tension.
4. Stress σ(z) = F (6.75 − z) c / I + F sin 32.3° / A. Allowable: PLA across layers **20 MPa** (assumed, the low end of 20 to 30 MPa, not measured). Margin = 20 / max σ.

| post | rib (mm) | max σ (MPa) | at height | margin | margin with the pull at the lip top (9 mm) |
|---|---|---|---|---|---|
| start | 2.4 × 3.0 × 3.0 | 6.1 | 1.2 mm | **3.3** | 2.3 |
| A, B | 3.2 × 5.0 × 5.0 | 4.3 | 0.5 mm | **4.6** | 3.3 |
| before (no rib) | — | 8.6 (11.5 with the pull at 9 mm) | root | 2.3 (1.7) | — |

Judgement call: the start post's rib is smaller than the ribs on A and B, and it is sized against a buzz as well as against breaking. With the old arm (pull at 9 mm) its margin is 2.3. With the arm of the worst real band (6.75 mm) it is 3.3. A rib big enough for 3 under the old arm (2.4 × 5 × 5 mm or larger) would be touched by a plucked strand at a 3 to 4 mm swing, under the model's 4 mm nominal pluck. That would put a buzz into the notes the child compares, so the start post keeps the smaller rib.

The earlier figure (11.5 MPa, "margin about 2") put the whole pull at the top of the neck, 9 mm up. No band can pull there with its full force, so the arm is now the worst band's middle (step 2). The column on the right keeps the old, harsher arm for comparison. Not modelled: the notch effect at the root corner (the rib spreads it on the tension side only partly), creep under a band left stretched for days, and a weak first layer. The bench test below stays open.

## Print quantities per file
| file | qty |
|---|---|
| `out/board` | 1 |
| `out/bridge` | 1 |
| `out/bridge_S` | 0 (1 only if the bridge is tight in the slots) |

One plate on a 220 mm bed (`dist/print/AC-2/bed_220mm/`), one plate on the A1 mini (`bed_180mm/`); bridge S is on `fit_variants.3mf`.

## After printing (adult; each job is on page 2)
- **Clear the prints:** peel off any first-layer lip with the fingers; no blade.
- **Test fit (2 min), right after printing, so a reprint is done before session day:** drop the bridge into each of the three slots: it goes in by hand and stands up straight, its ends resting on the board. Tight in any slot: never force it; print the bridge S. Leaning or loose: fold a strip of paper into the slot.
- **Band check (2 min), the day before:** the band has no nicks or cracks and is at most 8 mm wide; laid flat on the board, not stretched, one end at the start post, its other end lies between mark 60 and mark 90.

## Printer compatibility
Stock profiles named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers, default walls and infill: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M".

## Licence
Redesign from concept (CAND-246, spec section 11); original geometry, no outside numbers or sources.

## Needs a human
- **Slicer run:** slice the plate (A1, Generic PLA @BBL A1) and record grams and hours; 34.9 g and 1.12 h are model estimates.
- **Bench test:** the 2-minute test fit in all three slots (M and S); a real band on the posts with the bridge in slot 30 (the steepest pull): does it stay under the lips, does it creep up the neck; the posts with a wide, short band on post B (the worst pull, about 49 N model estimate; the root margin is now 3.3 at the start post and 4.6 at posts A and B, model estimate): leave it stretched for 10 minutes, look for a crack at the foot of each post; with the bridge in slot 30, pluck hard sideways and listen for a buzz against the start post's rib; whether the thup and the three notes sound as the model says.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Both parts, in the orientation above, fit the A1 mini's full 180 × 180 × 180 mm printable area (the board, 168 × 58 × 17.7 mm, is the tightest, 12 mm to spare). One plate (`bed_180mm/plate_1.3mf`). Nothing has been sliced.
