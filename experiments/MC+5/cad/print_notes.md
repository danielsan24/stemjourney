# MC+5 The Floating Tower: print notes

The parametric source is `mc_plus_5.py` (build123d); the sizes of the tower are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), the preview in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. No frame has been made yet.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| frame (star with three legs and an arm; one is the base, one the top; both are the same) | 2 | `out/frame` | 119 × 104 × 83.0 | PLA | star flat, arm up | 0.20 mm | stock (15 %) | 16.3 | 0.46 |
| **episode total** (1 plate, slicer estimate; the volume model says 32.6 g, 1.07 h) | | | | | | | | **30.1 g** (hard cap 90; design ≤ 72) | **1.86 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints one file twice: `frame` ×2. The prepared spec asked for MS-1 blocks as loads; the card does not use them.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile): 30.1 g, 1.86 h for both frames. The card says: about 30 g, about 1.9 h.
- Grams and hours in the frame's row are a **model estimate** (`tools/check_mesh.py`): 0.46 h is the frame alone, and `check_mesh.json` adds 0.10 h of start-up (0.56 h). The slicer's hours are longer: plan with the total, which is the slicer's. Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Watertight, one body. The underside of the leaning arm rises 1.05 mm for every 1 mm across, a little steeper than 45°: no supports.
- Hollows for the knots: no bridge. The side walls are upright up to 2.8 mm, then the roof rises at 46.4° (1.05 mm up for every 1 mm across) from both sides to the edges of the slit; its ridge is at 6.5 mm.
- Bridges: only 6 mm over the dot (limit 20 mm).
- Walls: 3.2 mm beside a hollow, 3.0 mm over its ridge, 4.0 mm beside the arm's slit, 1.2 mm beside a hollow at the rounded end face of a leg. No rule-23 deviation.
- Size: 119 × 104 × 83 mm. No small part.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| string in a slit | press fit by taper | `SLIT_END` 0.3, `SLIT_WIDE` 1.9, `SLIT_TAPER` 6.4 | a 1.0 mm string jams at the seat; 0.7 mm: 1.0 further in; 1.2 mm: 0.7 further out | 1.0 mm: 0.6 further out / 0.6 further in; 0.7 mm: 0.4 / 1.6 further in; 1.2 mm: 1.3 / 0.1 further out | how far the string is slid in; another string |
| knot in the hollow | free | `HOLLOW_W`, `HOLLOW_SIDE`, `ROOF`, `KNOT_K` | hollow 7.0 wide, ridge 6.5 high; a knot of at most 4.8, pulled up against the roof, has 0.59 of air under it | 0.37 / 0.82 of air | a smaller knot, a thinner string |

No S / M / L variant: one slit takes every allowed string (0.7 to 1.2 mm). The slit narrows by 7.1° to each side and holds the string by itself when friction is above 0.12. The closed end (0.3 mm) may fill up in the print: the string jams before it. No snap fit; the string comes out when it is slid towards the open end. The week 1 coupon has no ladder for string; the grown-up's test fit does its job.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: the base frame as printed, on the table. `tower(parts)` gives the standing tower, `tower(parts, way=1)` the other allowed way round, `tower(parts, fall=table_angle(parts))` the tipped top; `string_lines(way, fall)` gives the strings.
1. **Outside strings into the base.** The knot goes into the hollow under the leg end, the string into the slit. All three leg ends are the same.
2. **Tape** over two legs of the base, between the middle and the leg ends.
3. **Middle string into the arm tip of the top**, knot on the outer side of the tip.
4. **Top upside down over the base**, brought in from the side of its own arm leg, so that its tip goes under the tip of the base; its arm over a different leg from the base's arm. Two ways are right: the dot over the base's dot leg, or the dot over the base's arm leg. The third way does not go: the arms are in the same place.
5. **Outside strings into the top**, pen mark at the slit, seen in the hollow from above. Knot to mark 100 mm. A usual knot rests with its top 5.7 mm above the bed face (5.4 to 6.0 for all allowed strings), and the slit opens into the roof at 6.0 mm: together with the mark they give the height of the tower.
6. **Middle string into the arm tip of the base**, pulled up, while the top is free to rise, until all three outside strings are tight, then slid in.
7. **The tower stands:** 111.7 mm high, 26.3 mm of clear air between the arm tips, at least 12.9 mm between the two frames everywhere.
8. **String at the dot off:** slid out of the base. The top turns about the lower end of the middle string; its solid parts are clear of the base for 75°, then a leg end lies on the table. Checked for both allowed ways of turning the top.

**What holds what (model estimates, not bench-tested).** The middle string pulls with 0.2 to 3.9 N. Not taped down, the light tower goes over at a sideways push of 0.09 N at the top: that is why the base is taped. After the top has tipped, the centre of mass of both frames is still 11 mm inside the feet (18 mm the other way round). A sideways push of 20 N on an arm's tip gives 15 MPa across the layers with the walls alone; 20 MPa, the assumed limit, is reached at 27 N. Leaning on an arm can break it.

## Print quantities per file
| file | qty |
|---|---|
| `out/frame` | 2 |

One plate on a 220 mm bed, two plates on a 180 mm bed. Print pack: `dist/print/MC+5/`.

## After printing
Peel off loose strings of plastic and any sharp first-layer lip, above all in the four slits and in the hollows. Test fit: slide the string you will use into every slit. It must jam before the closed end and hold when you pull along the string, and slide out again towards the open end. The knot must lie in the hollow, so that the base stands flat. The day before: build the tower once.

**One colour only?** Fine. Two colours, one for each frame, make it easier to see that nothing solid joins them.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`). The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the part was not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Each frame fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-144): no outside geometry and no outside number.

## Needs a human
- **Bench check:** does every string hold in the slits (cotton and smooth, 0.7, 1.0 and 1.2 mm)? How much does the middle string slip back? How hard a push breaks an arm?
- **The build** with a child of 6 and one grown-up: the grown-up holds the top and the base while the child slides in four strings.
- **9–12:** a light pencil or a thin marker as the hanging weight.
- **Test fit and trial by a grown-up:** see "After printing".
