# FL+2 The Claw Game: print notes

The parametric source is `fl_plus_2.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures; `assembly` rows place the slider on the frame), `oracle.json` (every number the card may quote), `assembly_checks.json`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| frame | 1 | `out/frame` | 140 × 115 × 31.0 | PLA | plate on the bed, jaw up | 0.20 mm | stock (15 %) | 36.8 | 1.03 |
| slider | 1 | `out/slider` | 40 × 68 × 28.0 | PLA | channel on the bed, jaw up | 0.20 mm | stock (15 %) | 12.0 | 0.34 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **48.8 g** (hard cap 90; design ≤ 72) | **1.52 h** (hard cap 5; design ≤ 3.6) |

Stock 0.20 mm PLA profile, nothing to change. No supports, no brim. Leave both parts as they lie on the plate.

## Estimates
**46.0 g, 1.81 h** (OrcaSlicer, Bambu Lab A1, stock settings; `release/slicer.json`), one plate on both bed sizes. Sliced only; nobody has made it yet. The table is the volume model, a rough check.

## Mesh checks (`check_mesh.json`)
- Closed meshes, one body each. Overhangs at most 45°: the rail's undercut, the slider's channel, the heads of the two band posts.
- One bridge: the ceiling of the slider's channel, 17.9 mm across, 40 mm long. A little sag is allowed for: 0.45 mm of room above the rail.
- Walls: 3.0 mm plate, 3.5 and 5.0 mm upright walls, 2.2 mm over the channel.

## Fits
No S / M / L variants, and **the fit coupon is not needed for this card**: the loose slots take the whole range below, and the rubber band takes up the rest.

| fit | class | parameter | nominal | at −0.15 / +0.15 | what adjusts it |
|---|---|---|---|---|---|
| slider on the rail | sliding | `RAIL_CLR` | 0.45 mm each side and on top | 0.30 / 0.60 | slide it to and fro; else print the slider again with the slicer's X-Y contour compensation at −0.15 mm (below) |
| barrel in its two seats | loose cradle, bought object: +0.70 mm over the widest barrel, on purpose; the rubber band takes up the play | `SEAT_D` | 17.9 mm for barrels 15.96 to 17.20 | 17.75 / 18.05 | the rubber band pulls any barrel to the bottom |
| wings in the wing slot | free, bought | `WING_SLOT` | 3.6 mm for wings up to 3.0 | 3.45 / 3.75 | none needed: play only delays the jaws a little |
| thumb rest in the thumb slot | free, bought | `THUMB_SLOT` | 4.6 mm for thumb rests up to 4.0 | 4.45 / 4.75 | none needed |
| plunger rod in the slider | clearance opening, not a fit | `ROD_U` | 16.8 mm for rods up to 15.9: +0.90 mm, because the rod must never rub; the thumb rest is held by the slot | 16.65 / 16.95 | none needed |

**The slider still sticks after twenty slides?** The same file would come out the same on the same printer. Print only the slider again with **X-Y contour compensation −0.15 mm** (OrcaSlicer, Bambu Studio and Creality Print: Quality, "X-Y contour compensation"; PrusaSlicer: "XY Size Compensation"). The channel is open at both ends, so the slicer sees its sides as outlines and moves each one 0.15 mm back: 0.45 mm of room becomes 0.60 mm each side, and a printer that runs 0.15 mm fat is back at 0.45. The thumb slot grows from 4.6 to 4.9 mm, which only delays the jaws a little. The room on top (0.45 mm) does not change: if the channel's ceiling sags more than that, clean the nozzle and check the part cooling fan first.

Barrel sizes: `print/fit_coupon/print_notes.md`. Wings (25 to 36 mm across), thumb rest (19 to 26 mm across), rod and thumb height (10 to 20 mm): assumed, not measured; the same ranges as `experiments/FL-4/cad/fl_4.py`, the 19 mm, the 1.5 mm and the 4.0 mm are this card's own.

## Assembly geometry (checked in `assembly_checks()`)
1. The slider goes onto the open end of the rail, thumb slot first. It cannot lift off: the rail overlaps it by 1.8 mm or more each side. At the widest opening (71.5 mm) 28 mm of it are still on the rail.
2. Claw syringe: tip away from the rail, wings in the wing slot, thumb rest in the thumb slot, barrel in both seats. Smallest and largest syringe, pushed and pulled: nothing meets.
3. The rubber band goes under both posts' heads and over the barrel, wound until it is snug. Once round both posts and over the barrel is about 137 mm: a band 5 cm long when flat goes round once or twice, one of 8 cm twice.
4. Pull: the slider meets the frame when the jaws are 16.7 mm apart, 11.7 mm at their turned-in tips. They never shut.
5. A 40 mm ball sits between the jaws 37 mm from the syringe's middle line. The jaw tips end 17 mm past the ball's middle, 3 mm above the table when the claw is held upright over it.
6. Handle: 95 × 34 mm of room for a hand, 105 mm from the jaw tips to the inside of the bar.
7. Loads: 45 N on a hard push, 18 N at most on a pull (the room's air on a 10 ml plunger). Highest stress 8.5 MPa, in the wall in front of the wings. Model estimate, not bench-tested.
8. No raised load: a hand holds the claw; the ball weighs 4 to 9 g.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip by hand. Look into the slider's channel and along the rail.
2. Test fit 1: the slider glides along the whole rail. Stiff: slide it to and fro twenty times. Never force, cut or sand it; print it again, with the contour compensation named under Fits.
3. Test fit 2: a dry 10 ml syringe lies in both seats, wings and thumb rest in their slots. If not, use another make of syringe.
4. The day before: the dry tube stays on both syringes' tips when you tug gently. If not, use another make of syringe.

## Print quantities per file
| file | print | when |
|---|---|---|
| `frame` | 1 | always |
| `slider` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-021): no geometry, text or images copied.

## Needs a human
- Print both parts and do the two test fits with real 10 ml syringes of two or three makes. Measure wings, thumb rest and rod.
- Bench run: does the tube stay tight on the tips on a hard pull, with no bubbles? Does the ball hold while the claw is lifted?
- Is the pull easy enough for a child of 9? Model: 16 N is enough, with both seals at 8 N or less.
- The channel's 17.9 mm bridge: does the slider glide at once? Measure the sag in the middle of the ceiling. **Pass: 0.30 mm or less** still glides on a printer that runs 0.15 mm fat; at the nominal size there is 0.45 mm.
- Does a slider that sticks glide after the reprint with −0.15 mm of contour compensation?
