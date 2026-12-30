# AC+2 Two Sizes of Whistle: print notes

The parametric source is `ac_plus_2.py` (build123d). It reads `../model.py` and fails if a length there is not its own. Meshes go to `out/`, previews to `out/preview/`. Results: `check_mesh.json` (meshes), `assembly_checks.json` (sizes measured on the solids).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| big whistle (marked 100) | 1 | `out/whistle_big` | 150 × 17 × 14.4 | PLA | flat on its side, number up | 0.20 mm | stock (15 %) | 18.7 | 0.52 |
| small whistle (marked 75) | 1 | `out/whistle_small` | 120 × 13 × 14.4 | PLA | flat on its side, number up | 0.20 mm | stock (15 %) | 12.4 | 0.35 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **30.1 g** (hard cap 90; design ≤ 72) | **0.99 h** (hard cap 5; design ≤ 3.6) |

The rows add up to 31.1 g and, with 0.15 h for the plate, 1.02 h; the total is lower because it is worked out with this card's own settings (15 % infill), while each row uses the tool's standard 20 %.

## Estimates
- **Slicer estimate** (`release/slicer.json`, not printed): 30.6 g, 1.08 h, one plate. Clean on all three slicer profiles (Bambu Lab A1, P2S and A1 mini). The card says about 31 g, about 1.1 h.
- The table is a **model estimate** (`tools/check_mesh.py`). Light tier (at most 72 g and 3.6 h).
- Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock; no part needs other settings). No brim, no supports.

## Mesh checks (`check_mesh.json`)
Both parts are watertight and one body. Roof of the tube: a bridge of 12 mm (big) and 9 mm (small) by design. Where the roof runs out over the window, `check_mesh.json` measures 14.6 mm (big) and 10.9 mm (small): the tube and the front wall together. That cheek over the window is held at its two ends, by the front wall on the slot's side and by the ramp behind the edge. All are under the 20 mm limit for a bridge. The straw hole has a 45 degree peaked roof. Thinnest walls: 1.35 mm over the peak of the straw hole, 1.73 mm (big) and 1.30 mm (small) in front of the slot, 1.6 mm round the rim of the straw hole; none carries a load. The edge ends in a flat of 0.64 mm (big) and 0.48 mm (small), one printed line: not sharp. This is an intended exception to the 1.2 mm wall rule: the jet of breath needs a thin edge to split on, and the edge carries no load. In the sliced layer at half height the slot is open and the edge is there on both parts.

## Fits (rule 25)
| joint | class | parameters | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| straw (5 to 8 mm) in the straw hole | press fit by taper | `SOCK_D0` 9.4, `SOCK_D1` 4.5, `SOCK_L` 28 | goes in 25.1 mm (5 mm straw), 19.4 (6 mm), 8.0 (8 mm) | 5 mm: 24.3 / 26.0; 6 mm: 18.6 / 20.3; 8 mm: 7.1 / 8.9 | how far it is pushed; one turn of tape round the straw's end |
| slot gap | air gap, not a fit | `SLOT_GAP` 1.1 | 1.1 (big), 0.83 (small) | 0.95 / 1.25 (big), 0.68 / 0.98 (small) | none: the model covers −0.15 to +0.20 mm |

No S / M / L variant: one taper takes every allowed straw. The straw comes out by pulling. The Week 1 straw ladder is not needed.

## Assembly geometry (checked in `assembly_checks()`)
1. Every inside length of the small whistle is 0.75 of the big one: slot, window, edge, tube, limiter, room. The straw hole and the outside height (14.4 mm) are the same.
2. The limiter (2.6 / 1.95 mm square) is not in line with the slot: its jet meets the block and spreads in the room first.
3. The middle of the slot is level with the middle of the edge. The edge stays in the jet when both are 0.15 mm off.
4. The end of a 6 mm straw stops 8.6 mm before the limiter.
5. With a straw of 200 × 6 mm the window is 229 mm (big) and 224 mm (small) from the lips' end of the straw.
6. In use the whistle lies on its back, window up: `place()`.

No raised load, no moving part, no snap fit.

## Print quantities per file
| file | qty |
|---|---|
| `out/whistle_big` | 1 |
| `out/whistle_small` | 1 |

One plate on both bed sizes. Print pack: `dist/print/AC+2/`.

## After printing
Peel off loose strings and any first-layer lip. Look into the window and the straw hole. Pull a string inside out with the end of a straightened paper clip (grown-up), without scratching the edge; shake and tap the whistle. Push a clean straw into each straw hole: it must hold when the whistle is lifted by the straw. The day before, blow both whistles with your own straw: a clear, steady note with a gentle breath. A whistle that stays silent is printed again before the session.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-489): no outside geometry and no outside number.

## Needs a human
- **Do both whistles sound?** The effect is a model estimate; nobody has blown one. Print both, blow gently, listen.
- **The small slot:** 0.83 mm; does the printer leave a blob or a string in it, or a seam on the edge?
- **Loudness** at 30 cm and 1 m, gentle and hard, with a sound meter.
- **Straw fit:** straws of 5, 6 and 8 mm, paper and plastic.
