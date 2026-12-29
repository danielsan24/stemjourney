# OP+1 The Turn-Dark Window: print notes

The parametric source is `op_plus_1.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base (clock numbers, well, film pocket) | 1 | `out/base` | 106 × 106 × 6.2 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 25.7 | 0.72 |
| dial (pointer, grip ring, film pocket) | 1 | `out/dial` | 70 × 76 × 12.0 | PLA | flat, open side up | 0.20 mm | stock (15 %) | 12.6 | 0.35 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **38.3 g** (hard cap 90; design ≤ 72) | **1.22 h** (hard cap 5; design ≤ 3.6) |

The hours of each part leave out the set-up share: `tools/check_mesh.py` counts 0.10 h more for a file on its own (0.82 and 0.45 h in `check_mesh.json`), and the total here counts 0.15 h once for the plate.

## No OP-1 part is needed
Every family prints the same two files, with or without station OP-1, and needs no size from the week 1 coupon.

## Estimates
- **Slicer estimate** (`release/slicer.json`, sliced, not printed): 36.2 g, 1.26 h. The card says: about 36 g, about 1.3 h.
- The table is a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile, stock infill. No brim, no supports. Nothing to change, so there is no entry in `print/settings.yaml`.
- **Colour:** a light one, so that the marks inked with a dark pen show.

## Mesh checks (`check_mesh.json`)
- Both parts are watertight, one body, with no bridge: every pocket opens upwards, and the pointer's underside rises 1.2 mm for each 1 mm it leans out. Two slivers lie flat above 45°: where the pointer's root crosses the finger hollows beside it, 4 mm above the bed, one on each side, about 0.2 mm² each and less than 1 mm across. They need no support. The first-layer chamfers (0.4 mm) also pass 45° a little at the edges of the hollows (`overhang_area_mm2` counts 2.0 mm² for the dial in all).
- Walls: floor under the film 1.6 mm, dial's ring 4 mm (2.5 mm at the finger hollows), base 6.2 mm (5.4 mm under the marks). No rule-23 deviation.
- Smallest part: dial, 70 mm across. No small part.

## Fits (rule 25)
The film fit is in its class; the dial is looser than its class on purpose. Both fits work over ±0.15 mm, so there is no S/M/L variant.

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| dial turning in the base's well | free, rotating, **outside the 0.35 to 0.50 class**: 0.60 is 0.45 plus 0.15, so that dust and tape edges do not jam it | `DIAL_D`, `TURN_CLEAR` | 70.0 in 70.6 | 0.45 / 0.75 play | too loose: one strip of tape round the dial's foot; too tight: peel off strings and first-layer lip |
| film piece in its pocket (both parts) | loose, hand-cut piece | `FILM_L`, `FILM_W`, `FILM_CLEAR` | 45 × 35 in 46 × 36 | 0.85 / 1.15 play | the two bits of tape; a piece that is too big is trimmed |

A film piece 0.8 mm too small on both sides still covers the window by 1.1 mm at its worst, and lies askew by at most 2.4 degrees (1.3 when cut to size). The pocket is 0.9 mm deep: film up to 0.8 mm thick, without its cover sheets, lies below the tape.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Frame: z up from the screen, 0 is the middle of the window, +y the 12, x to the right seen from above. `dial_in_use(number)` gives the posed dial, `film("base")` and `film("dial", number)` the film pieces.
1. **Film:** one piece in each pocket, long side from left (9) to right (3). The oblong goes in only that way. Two bits of tape, about 1 × 2.5 cm, one over each short end: from 17 to 27 mm off the middle, so 2 mm clear of the window (15 mm) and 4 mm onto the plastic. Their corners stay 1.25 mm off the dial's ring.
2. **Dial in the base:** the well is 3.2 mm deep and holds the dial sideways; nothing holds it down, so it lifts straight out. It turns on a ledge (at least 1.2 mm wide at the finger hollows); the tape on film piece 1 lies 0.5 mm lower and is not rubbed.
3. **Pointer:** its tip stands over the line at each number and leaves the line's outer end in view. It clears the base by 0.8 mm. The dial stands 8.8 mm above the base: that is the grip.
4. **View:** straight down from about 30 cm. The dial's ring hides nothing, even from 4 cm to one side.
5. **On a phone 70 mm wide** the base (106 mm) sticks out 18 mm at each side. A push of about 0.7 N on its outer edge tips it (model estimate, not bench-tested), so one hand holds the base flat. It then drops by the phone's thickness, about 1 cm. On a tablet it stands on glass all round.

## Print quantities per file
| file | qty |
|---|---|
| `out/base` | 1 |
| `out/dial` | 1 |

One plate on a 220 mm bed, two on a 180 mm bed. Print pack: `dist/print/OP+1/`.

## After printing
Peel off loose strings and any first-layer lip, above all round the dial's foot, in the well and round both windows (no scratches on the screen). Go over the pointer, the 12 lines and the numbers with a dark pen. Test fit: put the dial in the base and turn it once round; it turns with one finger and lifts out. Then fit the film and check it: from 12, darkest close to 3.

**One colour only?** Fine: the marks are cut 0.8 mm deep; the pen makes them easy to read.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Both parts fit 180 × 180 mm in the orientation above, on two plates.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-012): no outside geometry and no outside number.

## Needs a human
- **Bench test:** how dark a real, cheap film gets; how easy it is to find the brightest place of the whole window on a phone; whether the dial turns freely over taped film; whether tape layers on a lid show colours.
- **Test fit and film check by a grown-up**, the day before: see "After printing".
