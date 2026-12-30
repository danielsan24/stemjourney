# DY+4 The Windmill Lifter: print notes

The parametric source is `dy_plus_4.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nobody has made these parts yet.

<!-- parts table: tools/notes_table.py -->
| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| wheel: 12 card slots (4 flat, 4 slanted, 4 edge-on), 8 mm drum, 4.4 mm blind hole | 1 | `out/wheel` | 56 × 56 × 78.7 | PLA | closed round front on the bed, drum up | 0.20 mm | stock (15 %) | 20.9 | 0.59 |
| stand: foot, fork, V groove and tail pocket for a 3 to 4 mm skewer | 1 | `out/stand` | 80 × 60 × 24.5 | PLA | foot on the bed, fork up | 0.20 mm | stock (15 %) | 15.4 | 0.43 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **36.3 g** (hard cap 90; design ≤ 72) | **1.17 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (`release/slicer.json`): 33.7 g, 1.87 h, one plate. The card says: about 34 g, about 1.9 h.
- The table is a **model estimate** (`tools/check_mesh.py`). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile for both parts. No brim, no supports, so there is no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Watertight, one body each, no floating region. All sloping undersides are 44.4 to 44.6 degrees from upright at most (`STEEP`, `ROLL`, `SKEW`). The roof of a flat slot is a bridge of 12.0 mm (`check_mesh.json`, `span_mm`).
- **Small level undersides:** the wedges that grip the card start in the air. Eight in the flat slots are 2.0 mm wide, at z 2.2 mm; four in the slanted slots are about 0.8 mm wide, at z 13.5 mm. They stick out from the side wall and may sag a little. The test fit of a blade in a flat slot (page 2 of the card) checks them.
- Walls: front plate 1.4 mm (`PLATE_T`; it closes the front and carries no load but the slots on it), drum tube 1.8 mm, ring and ribs 1.6 mm, stand 2 mm or more. The slot walls and the rims of the three rings are 1.2 mm: they carry only a card blade or guide a string. The ribs behind the fork are 2 mm.
- Both parts are longer than 30 mm (wheel 78.7 mm, stand 80.2 mm).

## Fits (rule 25)
| fit | class | parameters | nominal clearance | at −0.15 | at +0.15 | adjustable feature |
|---|---|---|---|---|---|---|
| wheel on the skewer | rotating, bought object | `BORE_D` 4.4 on 3 to 4 mm (`SKEWER_D`) | 0.4 to 1.4 | 0.25 to 1.25 | 0.55 to 1.55 | a thinner or thicker skewer |
| card tongue in a slot, entry | free | `SLOT_T` 1.4 over card of 0.25 to 0.6 | 0.8 to 1.15 | 0.65 to 1.0 | 0.95 to 1.3 | thinner card |
| card tongue in a slot, grip | the ridge and the two wedges bend the card | `GRIP_GAP` 0.1 (`RIDGE` 0.7, `CORNER` 0.6) | pull to take a blade out: 0.25 mm card 0.1 N, 0.40 mm 0.8 N, 0.60 mm 4.6 N | 0.2 N, 1.2 N, 6.0 N | 0.0 N, 0.4 N, 3.2 N | tape round the tongue; **card near 0.25 mm needs it** |
| card tongue, width | free | `SLOT_W` 14.6 on 14.0 | 0.6 | 0.45 | 0.75 | trim the tongue |
| neck in the fork | rotating | `FORK_GAP` 11.0 on 8.0 | 1.5 each side | 1.35 | 1.65 | none needed |
| wheel's groove over the fork wall | axial play | `FORK_PLAY` 3.0 each side | takes a skewer cut 118 to 122 mm | | | cut the skewer again |
| skewer in the V and in the tail pocket | location by gravity and tape | `POCKET_W` 5.6; V and roof at 90 degrees | centres 3 to 4 mm | | | the strip of tape over the skewer |

The Week 1 fit-gauge coupon (`print/fit_coupon`) has ladders for marbles, straws and syringes only. It has no skewer or card ladder, so the skewer and the card are tested directly in the printed wheel.

**Why the wheel's hole has no extra 0.15 mm for a bought object** (`design/GUIDANCE.md`, Fits): the 0.40 mm of a rotating fit is counted on the thickest skewer of the range, 4 mm; a 3 or 3.5 mm skewer has 1.4 or 0.9 mm. At −0.15 mm the 4 mm skewer still has 0.25 mm. A wider hole rubs more (4.55 mm: about 3 % more in `model.py`). The grown-up tests the fit right after printing and takes a thinner skewer if it is tight.

The pull figures of the card grip are model estimates (`assembly_checks.json`, `pull_to_take_a_blade_out_N`), not bench-tested.

No S/M/L variant: a skewer of 3 to 4 mm lies in the V whatever its size, and tape takes up thin card.

## Assembly geometry (checked in `assembly_checks()`)
1. The stand's front edge lies on the table edge, the fork towards the child. The first strip of tape goes across the back of the foot. **Without tape the wheel tips the stand** (about 17 against 6 N mm, model estimate, not bench-tested), so the tape comes first.
2. The skewer lies still. The wheel turns on it and leans against its front end, inside the closed front: the skewer can never come out towards the child.
3. The wheel goes onto the skewer first. Then the tail goes into the pocket with the wheel held up (18 degrees; the neck then clears the fork by 3.5 mm or more), and the neck is lowered into the fork.
4. The end ring sits behind the fork and is 3 mm wider than its slot on each side, so the wheel cannot be pulled off forwards. The second strip of tape goes over the skewer, between V and pocket, across the foot onto the table: it keeps the skewer down (the tail pushes up with about 0.8 N).
5. The blades turn in front of the table edge, at least 29 mm away from it. Their back edges stay at least 4.7 mm in front of the string.
6. The wheel is 276 mm across. The string winds 27.6 mm per turn, so the flag at 40 cm takes 14.5 turns. The passenger then still hangs 200 mm under the skewer, below the blades' circle.

## Print quantities per file
| file | qty |
|---|---|
| `out/wheel` | 1 |
| `out/stand` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/DY+4/`.

## After printing
Peel off strings and any sharp first-layer lip with fingers only. The wheel's hole must be clear to its end. Then the test fits: the wheel on the skewer turns freely; a blade goes into one slot of each kind and stays in when the wheel is turned upside down.

**One colour only?** Fine: there are no marks on the parts.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`). The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit (longest side 80.2 mm).

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-044, a title only): no outside geometry and no number from an outside source; the flat-plate formula in `model.py` is general knowledge.

## Needs a human
- **Bench test:** how much wind does a child make with a card at 50 cm? The model assumes 0.8 to 1.8 m/s. Does the flag reach the drum?
- **Grip:** do postcard and cereal-box blades stay in all three kinds of slot, and can a child pull them out?
- **Friction:** wood on PLA is assumed (0.2 to 0.45).
- **Print:** the drum tube (8 mm, 60 mm above the slots) without a brim; the thin slot walls.
- **Trial by the grown-up**, the day before (contract `trial`).
