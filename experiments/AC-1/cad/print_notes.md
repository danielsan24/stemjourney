# AC-1 Straws that Sing: print notes (stage 2A s2a-r5-AC-1, 2026-12-04)

The parametric source is `ac_1.py` (build123d). Every fit, clearance, wall and mark is a named constant at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/`, validation in `check_mesh.json`. For the booklet: `parts.json`, `features.json` (named points), `assembly_poses.json` (where each straw goes, which end is the zero, how the holder is held), `oracle.json`, `assembly_checks.json` (asserted values). One part: the holder (default M; variants S and L). No gears, no pins.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| holder M (default: Week 1 straw number 4; 8 sockets with crush ribs, groove with end wall and marks 1-8; letter M) | 1 | `out/holder` | 169 × 36 × 12.5 | PLA | bottom face on the bed, sockets and groove up | 0.20 mm | stock (15 %) | 33.7 | 0.94 |
| holder S (straw number 3, straws about 5 mm; letter S) | 0 | `out/holder_S` | 169 × 36 × 12.5 | PLA | bottom face on the bed, sockets and groove up | 0.20 mm | stock (15 %) | 33.7 | 0.94 |
| holder L (straw number 5, straws about 7 mm; letter L) | 0 | `out/holder_L` | 169 × 36 × 12.5 | PLA | bottom face on the bed, sockets and groove up | 0.20 mm | stock (15 %) | 33.7 | 0.94 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **33.7 g** (hard cap 90; design ≤ 72) | **1.09 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). One plate on a 220 mm bed (one holder). Print tier: **light (0 points)**, 53 % under the 72 g target (`check_mesh.json`).
- Heavier than the stage-1 hand estimate (28 g / 1.3 h): the bar is 36 mm deep, not 26, so that a 90° groove 6 mm deep (a 7 mm straw's centre stays below the end wall's top), a row of digits and dots and the sockets fit side by side. One shrink step already taken: socket floor 2.5 mm (12.5 mm tall bar, not 14).

## Mesh checks (`check_mesh.json`)
- Every file is watertight, one body, no supports, no brim, no `--minwall` override (5th-percentile wall 1.34 mm on M, 1.46 mm on S and L: the thin places are the land between mark lines, digits and the groove, which carry no load; the holder has no load path).
- No overhang: the sockets and the groove open upwards; the rib tops slope 45° and face up; the digits on the front face are 0.6 mm deep (their top edges bridge at most 4 mm).
- **Size:** 169 × 36 × 12.5 mm: inside the 170 mm envelope and the A1 mini's 180 mm (5.5 mm to spare each side with no brim). **A1 mini: native fit.** The holder is the only printed part and is 169 mm long: no small parts.

## Fits (one row per fit in the source)
Clearances are diametral. ±0.15 mm is applied to the printed side. The straw band of each variant is the coupon's own reading: a straw of Week 1 number n passes hole n freely (0.35 to 0.50) and does not pass hole n − 1 (`print/fit_coupon/print_notes.md`; holes 4.5 to 9.0 in 0.75 steps).

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| straw in its socket, bore (not printed: drinking straw) | free for the band's largest straw | `SOCKET_D`, `SOCKET_UNDER`, `LADDER_HOLE` | bore = the family's ladder hole − 0.10: S 5.90 (straws 4.90–5.65), M 6.65 (5.65–6.40), L 7.40 (6.40–7.15); 0.25 over the largest straw | 0.10 / 0.40 | S / M / L holders (Week 1 straw number 3 / 4 / 5) |
| straw on the crush ribs | location to light squeeze (soft straw) | `RIB_H`, `RIB_W`, `RIB_N`, `RIB_TOP_GAP`, `STRAW_SQUEEZE_MAX` | three ribs 0.40 high, 0.80 wide: inscribed circle = bore − 0.80 (S 5.10, M 5.85, L 6.60); largest straw squeezed 0.55, smallest has 0.20 play | squeeze 0.70 / 0.40; play 0.05 / 0.35 | one turn of tape round the straw's bottom end (loose); a straw that will not go in: the next size **up** (S → M → L) |
| socket mouth lead-in | 45° chamfer | `MOUTH_CHAMFER` | 0.6 | not a clearance | none |
| socket depth and floor (the closed end) | stop | `SOCKET_DEPTH`, `FLOOR_T` | 10.0 deep, floor 2.5 | not a clearance | none |
| straw in the groove (not printed) | rest in a 90° V | `GROOVE_DEPTH`, `GROOVE_W`, `END_WALL_T` | V 6.0 deep, 12.0 wide; a 4.9 mm straw's centre 2.5 below the top, a 7.15 mm straw's 0.9 below: the end wall stops both (4.9 and 4.5 mm of the straw's end face against it) | not a clearance | none |
| cut marks (length) | mark | `LENGTHS`, `X_WALL`, `MARK_W`, `MARK_DEPTH` | marks 1–8 at 164, 146, 130, 123, 109, 97, 87, 82 mm from the end wall's inside face (measured on the solid: within 0.05 mm) | not a clearance | none |

- **Why ribs:** a straw band is 0.75 mm wide (one ladder step). A plain bore that grips the largest straw leaves the smallest 0.75 mm loose; one that grips the smallest crushes the largest. Three ribs give every straw of the band a grip a soft straw can take, while the straw's flat factory end on the socket floor does the sealing.
- **Which way to step:** a straw that will not go in needs a **bigger** socket: the next size up (S → M, M → L). A straw that falls out needs tape, or the next size down. (The contract's failure row "print the next size down" for a tight socket is the wrong way round; reported to the orchestrator.)
- **Sources:** the ladder holes and the free class are from the fit coupon (`print/fit_coupon/coupon.py`, its notes; URLs already in `research/url_ledger.csv`). The straw's straight length (19–21 cm), the 0.8 mm largest squeeze a soft straw takes and 0.6 g per cut straw are assumptions, marked **not verified**. No new outside number.

## Assembly geometry (for the booklet; checked in `assembly_checks()`)
1. **Holder:** lies flat on the table; groove along the front (the child's side), sockets behind it. Seen from the front, the groove's **end wall** and **socket 1** are at the left; socket 8 is at the right. Socket centres 19 mm apart (12.6 mm of air between two 7 mm straws).
2. **The zero:** the end wall's inside face. Lay a straw in the groove with its factory end against the end wall: its other end passes marks 8 … 1. The grown-up cuts at the mark; the holding hand stays on the wall side (left) of the cut.
3. **Straw into its socket:** the end that touched the end wall goes down. Push it past the ribs to the floor. The floor closes the bottom; the air inside runs from the floor to the cut top, so each straw's air is exactly its cut length.
4. **Order:** socket k holds straw k; tops step down from 166.5 mm above the table (straw 1) to 84.5 mm (straw 8).
5. **Playing:** the holder is held level by its two ends (14 mm of plain bar at each end), below the chin. With the top of the straw played just under the lower lip, the holder's top face is the straw's length minus 10 mm below the lips: **72 mm for straw 8**, 154 mm for straw 1.
6. **No two items meet:** 8 straws (largest of the M band) stand apart; a straw lying in the groove against the end wall touches the holder only along the V (< 1 mm³ on the solids).

## Tipping and retention (hand statics; model estimate, not bench-tested)
- Put down standing with all 8 straws, the holder tips over at about **0.04 N** pushed at the top of straw 1 towards the front or back (0.19 N along the bar). Nothing breaks, spills or pinches: no load, no liquid, no sharp edge. Suggested in the booklet: put it down flat between turns, out of the elbow's way, or lay it on its back face.
- **Retention:** each straw is held by its three ribs (squeeze 0.40–0.70 on the band's largest straw, play up to 0.35 on its smallest); asserted on the band edges in `assembly_checks()`. A loose straw: one turn of tape round its bottom end. Straws come out by pulling with the fingers.

## Print quantities per file
Plate 1 (220 mm bed, also the A1 mini): `holder` ×1 (M). `holder_S` and `holder_L`: none, unless the test fit asks (they are on `out/bed_180mm/variants.3mf`, singly `out/holder_S.3mf` and `out/holder_L.3mf`; the print pack names that plate `dist/print/AC-1/bed_220mm/fit_variants.3mf` and `bed_180mm/fit_variants.3mf`). Only one holder per family. The print pack is `dist/print/AC-1/`.

## Printer compatibility
Standard PLA profile, 0.4 mm nozzle, 0.20 mm layers, on all four reference printers in `print/compatibility.md`: **Generic PLA @BBL A1** (Bambu Lab A1 0.4 nozzle), **Generic PLA @BBL P2S** (Bambu Lab P2S 0.4 nozzle), **Generic PLA @COREONE HF0.4** (Prusa CORE One HF0.4 nozzle), **Generic PLA @Creality K3**; A1 mini: **Generic PLA @BBL A1M**, process `0.20mm Standard @BBL A1M`. No supports, no brim. A1 mini: native fit.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-244): no geometry, text or images copied. No outside numbers other than the straw ladder already sourced in the fit coupon.

## Needs a human
- A slicer run (grams, hours; the 0.4 mm ribs and the 0.8 mm mark lines at 0.4 mm nozzle).
- A bench test with real straws (plastic and paper, 5, 6 and 7 mm): each goes in past the ribs by hand and sits on the floor; does each sing a clear note; is the S/M/L mapping right for straw numbers 3/4/5.
- The 2-minute adult test fit right after printing: one straw into socket 1, pushed to the floor (goes in without forcing, does not fall out when the holder is turned over). Too tight: print the next size up; falls out: one turn of tape, or the next size down.
