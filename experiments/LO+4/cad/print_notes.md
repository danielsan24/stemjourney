# LO+4 The Five-and-One Bead Counter: print notes

The parametric source is `lo_plus_4.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`. Nothing here has been printed.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| frame (three rods, middle bar, two end bars) | 1 | `out/frame` | 104 × 108 × 7.8 | PLA | flat, marks up | 0.20 mm | stock (15 %) | 15.7 | 0.44 |
| 1-bead | 12 | `out/bead_1` | 32 × 12 × 7.8 | PLA | groove down, mark up | 0.20 mm | stock (15 %) | 1.8 | 0.05 |
| 5-bead | 3 | `out/bead_5` | 32 × 12 × 7.8 | PLA | groove down, mark up | 0.20 mm | stock (15 %) | 1.8 | 0.05 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **42.7 g** (hard cap 90; design ≤ 72) | **1.34 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**36.8 g, 1.58 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on a 220 mm bed, one on a 180 mm bed. The card prints: about 37 g, about 1.6 h (slicer estimate). Sliced, not printed. The table above is the volume model, a rough check only. Light tier; no shrink pass needed.

## Mesh checks (`check_mesh.json`)
- Every part passes: closed mesh, one body, no overhang over 45°. The only bridge is the roof of a bead's groove, 5.7 mm.
- Walls: rods 4.0 mm wide at the narrow places and at the foot, 8.0 mm at the widest; bead roof 2.2 mm, 1.6 mm under the cut number. No thin load path.
- One rule-23 deviation, `--minwall frame=0.9`: the check finds 0.98 mm between two digits of the 100 and 10. These are lands on the surface between marks 0.6 mm deep, not walls.
- Smallest part: a bead, 32 × 12 × 7.8 mm. No part has all sides under 30 mm.

## Fits
All loose, so there is **no S / M / L variant**: every fit works with the opening 0.15 mm too small and the rod 0.15 mm too big at once. The fit coupon is not needed for this card.

**Looser than the free class, on purpose.** The project's free fit is +0.35 to +0.50 mm. Here the gaps at the sides (0.5 mm on each side) and along the narrow place are 1.0 mm, the gap at the mouth is 1.4 mm, and the gap under the roof is 0.6 mm. Three reasons: at the worst case of both parts at least 0.7 mm (roof: 0.3 mm) is still free; a first-layer lip on the rod's foot or on the groove's mouth has room; and the groove's roof is a 5.7 mm bridge that may sag. This much play does no harm: a bead lies on the table and is only pushed along its rod.

| fit | class | parameters | nominal gap | opening −0.15 | opening −0.15, rod +0.15 | adjustable feature |
|---|---|---|---|---|---|---|
| groove round the rod, both sides together | free, looser on purpose | `SIDE_CLEAR` | 1.0 | 0.85 | 0.7 | `SIDE_CLEAR`, see below |
| groove roof over the rod | free, looser on purpose | `TOP_CLEAR` | 0.6 | 0.45 | 0.3 | `TOP_CLEAR`, see below; the bead lies on the table, not on the rod |
| bead in the length of the narrow place | free, looser on purpose | `WINDOW_CLEAR` | 1.0 | 0.85 | 0.7 | `WINDOW_CLEAR`, see below |
| groove's mouth over the narrow place | free, looser on purpose | `ROD_FOOT`, `SIDE_CLEAR`, `EDGE` | 1.4 | 1.25 | 1.1 | `SIDE_CLEAR`, see below |

The mouth is measured on the finished bead (`mouth_of()` in the script): 5.4 mm at its narrowest, 0.2 mm above the bed, where the bevel for a first-layer lip meets the groove. The mouth that holds the bead on is a stop, not a gap: here the bad direction is a wide opening and a slim rod.

| fit | class | parameters | nominal overlap | opening +0.15 | opening +0.15, rod −0.15 (worst case) | adjustable feature |
|---|---|---|---|---|---|---|
| groove's mouth under the wide rod (holds the bead on) | stop | `ROD_W`, `ROD_FOOT`, `SIDE_CLEAR`, `EDGE` | 2.6 | 2.45 | 2.3 | `SIDE_CLEAR`: smaller holds more |

**If a fit is wrong, without CAD tools:** clean the groove and the rod, then print that part again from `single_parts`. No looser bead is in the print pack.

**If a fit is still wrong, with the CAD tools of this project:** change one parameter in `lo_plus_4.py`, export again and print the named part again:
- **A bead is tight at the sides** (beads): `SIDE_CLEAR` 0.5 → 0.6 (+0.1 mm on each side), and `throat` in `model.py` 5.4 → 5.6. This is the most the script allows: the mouth is then 2.4 mm narrower than the rod. At +0.15 mm the script stops, because the worst case would hold less than 2.1 mm.
- **A bead rubs on top of the rod** (beads): `TOP_CLEAR` 0.6 → 0.75, and `roof_gap` in `model.py` to the same value. The bead becomes 0.15 mm higher.
- **A bead does not fit into the narrow place lengthways** (frame): `WINDOW_CLEAR` 1.0 → 1.15, and `window` in `model.py` 13.0 → 13.15.
- **A bead is too loose or lifts off away from the narrow place** (beads): `SIDE_CLEAR` 0.5 → 0.35, and `throat` 5.4 → 5.1. The mouth is then 2.9 mm narrower than the rod.

`assembly_checks()` was run for each of these four changes and passes. No variant is in the print pack.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Print pose = use pose: flat on the table, marks up. x to the right, y away from the child, z up; the middle bar lies from y = 0 to 7. The rods stand at x = −35 (100), 0 (10) and 35 (1). `assembled(number, P)` and `positions(number)` give the whole counter showing any number.
1. **Frame** flat on the table, the marks 100, 10, 1 readable from the child's side. The side with the longer rods is nearer to the child.
2. **1-beads:** each rod has a narrow place on the child's side of the middle bar, 13 mm long, starting 6.8 mm from the bar. Groove down, straight down over it, then slide towards the child. Four on each rod. The fourth still finds the narrow place free.
3. **5-beads:** the same behind the middle bar, one on each rod; slide it away from the bar.
4. **Off again:** slide a bead to the narrow place of its rod, lift it straight up.

**What holds a bead on.** At rest, at either end of its way, a bead has at least 4.2 mm of wide rod under it (6.8 mm for the beads next to the bar), and the groove's mouth is 2.6 mm narrower than the rod (2.3 mm at the worst of both parts). It comes off only when it stands within about 1 mm of the middle of its way and is lifted, or the counter is held upside down. A bead that comes off is 32 mm long and goes back on by hand; nothing is broken.

**Loads:** none. Nothing stands up, hangs, springs, spins or is raised, so there is no push that tips it.

## Print quantities per file
| file | qty |
|---|---|
| `out/frame` | 1 |
| `out/bead_1` | 12 |
| `out/bead_5` | 3 |

Everything is on one plate, in the right number. Print pack: `dist/print/LO+4/`.

## After printing
Let the parts cool. A grown-up peels off loose strings and any sharp first-layer lip, above all in the beads' grooves and along the rods. Test fit: every one of the 15 beads goes on at a narrow place and runs freely to both ends. A bead that still sticks after cleaning is printed again (`single_parts/`), before the session.

**One colour only?** Fine. The beads differ by the number cut into them (1 or 5) and by the side of the bar they are on, never by colour.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced clean on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. The frame is 104 × 108 mm.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-396): no outside geometry and no outside number.

## Needs a human
- **Bench test:** 15 beads on a real print: does a stock first-layer lip rub in the groove, and does the sagging groove roof stay clear of the rod?
- **A child's hand:** is a free way of 14 mm easy to see and to push?
- **Test fit by the grown-up:** see "After printing".
