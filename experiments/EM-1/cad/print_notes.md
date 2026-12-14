# EM-1 print notes (stage 2A, build run 7, s2a-r7-EM-1)

## Parts

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| rim frame (open square 146 mm, 6 mm rim, 4 hollow legs 25 mm) | 1 | `out/rim_frame` | 146 × 146 × 28.0 | PLA | rim top (card side) on the bed, legs up; brim 5 mm | 0.20 mm | stock (15 %) | 21.7 | 0.61 |
| tile (open-bottom shell 60 × 60 × 6) | 4 | `out/tile` | 60 × 60 × 6.0 | PLA | top face on the bed, open side up | 0.20 mm | stock (15 %) | 7.0 | 0.20 |
| wand (head Ø 32 with sealed magnet, handle, 3 dots) | 1 | `out/wand` | 120 × 32 × 10.5 | PLA | skin face (3 dots) on the bed | 0.20 mm | stock (15 %) | 12.1 | 0.34 |
| capsule R (Ø 36, sealed pocket, raised letter R) | 1 | `out/capsule_R` | 36 × 36 × 9.7 | PLA | floor on the bed, letter up | 0.20 mm | stock (15 %) | 5.2 | 0.14 |
| capsule P (Ø 36, sealed pocket, raised letter P) | 1 | `out/capsule_P` | 36 × 36 × 15.8 | PLA | floor on the bed, letter up | 0.20 mm | stock (15 %) | 6.9 | 0.19 |
| capsule C (Ø 36, sealed pocket, raised letter C) | 1 | `out/capsule_C` | 36 × 36 × 9.7 | PLA | floor on the bed, letter up | 0.20 mm | stock (15 %) | 5.1 | 0.14 |
| capsule F (Ø 36, sealed pocket, raised letter F) | 1 | `out/capsule_F` | 36 × 36 × 11.7 | PLA | floor on the bed, letter up | 0.20 mm | stock (15 %) | 5.8 | 0.16 |
| capsule K (Ø 36, sealed pocket, raised letter K) | 1 | `out/capsule_K` | 36 × 36 × 11.7 | PLA | floor on the bed, letter up | 0.20 mm | stock (15 %) | 5.8 | 0.16 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **88.9 g** (hard cap 90; design ≤ 72) | **2.79 h** (hard cap 5; design ≤ 3.6) |

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock; no part needs more).

## Estimates
Shrink pass (model estimates): 108.3 g first draft (lip, 2 mm tile tops, 33 mm pockets) → no lip, 14 mm wide legs, 6 mm rim (97.1 g) → pocket sized per content (91.1 g) → tile walls 1.2 mm, tops 1.2 mm (88.9 g, medium tier).
Every gram and hour here is a model estimate (`tools/check_mesh.py` volume model, no slicer); nothing was printed or bench-tested in this run.

## Mesh checks
See `check_mesh.json`: every part passes. Above each pocket a 42° cone narrows the roof to a 19.6 mm flat bridge (rule ≤ 20 mm), and a 1 mm vent joins the pocket to the outside, so each file is one body. Rule-23 deviation, `--minwall` 1.0 on the wand and the five capsules: the wand skin (1.0 mm) and the capsule floor (1.0 mm) set the gap in `model.py`; both are solid layers on the bed, not walls.

## Fits

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| magnet pocket (wand) | location + bought object | MAGNET_POCKET_D = 25.0 + 0.30 | 25.30 mm for a Ø 25.0 ± 0.1 magnet | 25.15 / 25.45: the magnet drops in at both | none needed: sealed at the pause, a loose radial fit does not matter |
| magnet pocket depth | free | MAGNET_POCKET_H = 5.0 + 0.20 | 5.20 mm | 5.05 / 5.35 | none: the pause height is the pocket top |
| capsule pocket height | free | CAPSULE_POCKET_H 5.20 | every item ≤ 5.0 mm thick | holds at both | none |
| card on the rim | location (no fit) | CARD_OVERLAP_MIN 3.0 | 140 mm card on a 134 mm opening: 3 mm on the rim each side | a card cut 2 mm small still rests on the rim | tape at two corners |
| coin pocket (R, C) | free | COIN_POCKET_D 22.0 | 5 cent coin 21.25 + 0.75 | holds at both | none |
| disc pocket (F, K) | free | DISC_POCKET_D 25.6 | foil disc ≤ 24, cork ≤ 25 across | holds at both | none |
| clip pocket (P) | free | CAPSULE_POCKET_D 33.0 | clip ≤ 32 + 1.0 | holds at both | none |
| vent (every pocket) | — | VENT_D 1.0 | a 1 mm hole from the pocket roof to the outside | — | nothing inside can pass 1 mm |

No fit variants (contract `variants: []`).

## Sealing at the print pause (no glue)
The wand and the five capsules print on one plate. In the slicer add **one pause before the layer at 6.2 mm (layer 32 at 0.20 mm layers)**. At the pause:
1. Test the runner coin first: hold it near the magnet; it must jump to it.
2. Drop each item flat into its pocket: R the 1, 2 or 5 cent coin; P the paper clip (≤ 32 mm); C the 10 cent coin; F foil pressed into a flat disc (≤ 24 mm across, ≤ 5 mm thick); K a cork slice (≤ 25 mm across, ≤ 5 mm thick).
3. Last, drop the magnet into the wand pocket (keep it away from the capsules: it pulls coin R and the clip). Nothing may stick up above the pocket rim (6.2 mm).
4. Resume. The printer closes a solid roof over every pocket.
The wand prints skin face down; the magnet pulls on a steel print sheet, so remove the wand by flexing the sheet, never by prying at the head.

## Assembly geometry
1. Rim frame stands on its 4 legs; the 140 mm card square lies on the rim (3 mm on the rim each side), taped at two corners.
2. The wand passes under the rim between the legs (118 mm free, 25 mm high).
3. Gap from the magnet face to the runner coin on the card: skin 1.0 + card 1–2 + floor 1.0 = 3–4 mm; each tile adds 6.0 mm.

## Print quantities per file
| file | qty |
|---|---|
| `out/rim_frame` | 1 (brim 5 mm) |
| `out/tile` | 4 |
| `out/wand` | 1 (pause at 6.2 mm, magnet) |
| `out/capsule_R`, `capsule_P`, `capsule_C`, `capsule_F`, `capsule_K` | 1 each (pause at 6.2 mm, one item each) |

## Printer compatibility
Stock profiles from `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M". Every one can add a pause at a layer.

## Licence
Redesign from concept (CAND-322, spec §11); no outside geometry. Euro coin diameters and thicknesses are public coin specifications.

## Needs a human
- **Slicer run:** slice both plates with the pause at 6.2 mm and record grams and hours (all figures here are model estimates).
- **Bench test:** the 2-minute test fit (card lying on the 6 mm rim, taped at two corners; wand under the rim); the pause with a real magnet and coins (does the roof close cleanly, does anything stick up); the runner on 1, 2, 4 tiles.
