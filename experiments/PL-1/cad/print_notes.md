# PL-1 Draw the Shake: print notes

The parametric source is `pl_1.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); fits, heights and strains in `checks.json`; the booklet numbers in `oracle.json` (the stage-1 model run with the CAD string length); named points for the figures in `features.json` (use frame: z up from the table, x = shake direction grip to grip, y = strip direction, −y = the child's side with the hang lines); parts and per-part settings in `parts.json`. The family prints from the print pack `dist/print/PL-1/`.

**Printed parts (4 kinds, 4 pieces):** base ×1, arch ×1, bob ×1, lid ×1. No words on any part.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base: deck, 4 paper guides, 2 arch sockets, 2 grips with arrows | 1 | `out/base` | 168 × 76 × 14.0 | PLA | underside on the bed | 0.20 mm | stock (15 %) | 24.6 | 0.69 |
| arch: 120 mm inside, 2 string holes, hang lines | 1 | `out/arch` | 140 × 168 × 4.0 | PLA | flat, hang lines up | 0.20 mm | stock (15 %) | 15.7 | 0.44 |
| bob: coin cup, slit collar, 2 ears, top line | 1 | `out/bob` | 64 × 45 × 52.0 | PLA | bottom on the bed, collar up | 0.20 mm | stock (15 %) | 17.7 | 0.49 |
| lid: push-on, clicks; collar hole, nail tab | 1 | `out/bob_lid` | 49 × 54 × 10.0 | PLA | top on the bed, skirt up | 0.20 mm | stock (15 %) | 6.3 | 0.18 |
| **episode total** (2 plates, +0.15 h each; the est. h column excludes the per-part start overhead that `check_mesh.json` est_hours includes, 0.79 / 0.54 / 0.59 / 0.28 h for a part printed alone) | | | | | | | | **63.2 g** (hard cap 90; design ≤ 72) | **2.07 h** (hard cap 5; design ≤ 3.6) |

Filament: any PLA, a light colour.

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 %, layer height 0.2 mm, no supports, no brim.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py`. Caps are those in `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Episode total 63.2 g, 2.07 h (settings line above): **light tier**, 8.8 g (12 %) under 72 g.
- Solid mass (100 %, volume × 1.24 g/cm³): base 35.3 g, arch 21.1 g, bob 17.7 g, lid 6.3 g (`checks.json`). Every estimate is above 0.25 × solid.
- **Shrink pass (to keep 10 % headroom under 72 g):** the first build was 88 g (medium). Lightened by: arch 4 mm thick and legs 10 mm wide with a lightening slot in each (solid kept round the socket top, the hang line and the gussets); grips 8 × 76 × 10; rails 6 × 4; deck 2.4 mm with two windows beside the pen line (the deck under the pen line and under both pairs of guides stays solid); thin cross bars under the sockets. Every assert was re-run after it; every mark is in solid material; walls stay ≥ 1.6 mm on every load path.

## Mesh checks (`check_mesh.json`)
- One body per part, flat on the bed, no supports, no brim; every part passes. 2 plates on a 220 mm bed (base + bob + lid; arch), 2 on the A1 mini.
- **Overhangs:** the guide lips rise 1.25 mm per mm of reach (51° from the bed); the snap beads, the collar ridge and the top-line groove have 32° flanks off vertical; the ear gussets 46°. **Bridges:** none over 20 mm (the lid hole is open to the bed; the leg slots and deck windows go through).
- **First-layer chamfer:** 0.4 mm on every bed edge, and a 0.4 mm cone on the bob bore, the lid hole and both beam holes (each reaches the bed). The arch feet have a 0.6 mm lead-in.
- **Walls:** socket walls 1.6, bob wall, floor and tube 1.6, lid 1.6, arch leg walls beside the slot 2.5 (4 thick), beam 14 × 4. The bob's thinner readings in `check_mesh.json` (wall p05 1.45 mm, min 0.94 mm) are measured across the slit collar's cut edges, the snap-bead flanks and the 0.4 mm first-layer chamfers, not across a wall; no wall is under 1.6 mm (not yet checked one by one on the mesh: Needs a human, slicer run).
- Every part is 45 mm or more across: no small parts.

## Fits
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| arch foot in base socket | location | `SOCK_X`, `SOCK_Y` (10.2 × 4.2 for 10 × 4, from `SOCK_CLEAR` 0.2), 12 mm deep | +0.20 each way | +0.05 / +0.35 | one turn of tape round a loose foot |
| marker in the bob bore | bought object, free + band | `BORE_D` 15.5 for markers up to 15.0 | +0.50 | +0.35 / +0.65 | rubber band closes the slit collar (13–15 mm, strain ≤ 1.1 %); 8–13 mm: a few turns of tape round the marker first |
| collar in the lid hole | free | `LID_HOLE_D` 19.5 on the 18.7 collar | +0.80 | +0.65 / +0.95 | none needed; deliberately loose clearance, not a class fit |
| lid snap over the cup | snap | `CUP_BEAD` 0.25 + `LID_BEAD` 0.25 − `LID_CLEAR` 0.25 | 0.25 radial interference | 0.10 / 0.40 | one turn of tape round the joint (always); hoop strain 1.7 % at the worst tolerance, along layers |
| string in the ear holes | free | `EAR_HOLE` 3.0 for string up to 2.5 | +0.50 | +0.35 / +0.65 | thinner string: no change |
| string in the beam holes | free | `BEAM_HOLE_D` 3.5 for string up to 2.5 | +1.00 | +0.85 / +1.15 | none needed; deliberately loose clearance, not a class fit |
| strip between the guide walls | free | `STRIP_CLEAR` 0.5 a side (51 channel, 50 strip) | +1.0 | +0.85 / +1.15 | a strip that sticks is cut 1 mm narrower |
| paper under the guide lips | free | `GUIDE_SLOT_H` 1.0 for paper 0.08–0.12 | +0.88 | +0.73 / +1.03 | none needed |

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** if your printer prints holes tight (the coupon says so), expect tight sockets: try the arch first and raise `SOCK_CLEAR` from 0.2 to 0.3 if it does not go in by hand.

Every fit comes apart by hand: lid (peel the tape, a thumbnail under the tab, lever up: the bead rides over), arch (pull straight up out of the sockets), marker (band off, slide it out), strings (untie).

## Assembly geometry and use (checked in `assembly_checks()`)
1. Push the arch into the base, both feet down (12 mm deep sockets). Hang lines face the child (−y).
2. Tie one end of the string through each ear of the bob (vertical holes, knot under the ear).
3. Thread the string up through one beam hole, along the back of the beam, and down through the other: the bob hangs on two parallel strings, 57 mm apart, 120 mm from the ear tops to the beam holes. The lid top should hang about level with the hang lines on the legs (57 mm above the table); tie a knot shorter or longer until it does. String needed about 43 cm with two knots: the booklet asks for **50 cm** (stage 1 had 40).
4. Push the marker down through the bob (bore 15.5) and close the rubber band round the collar under the ridge.
5. Slide a 50 mm strip under the paper guides (channel 51, slot 1.0).
6. Slide the marker until its tip just touches the paper: at the nominal hang it sticks out about 21 mm under the bob (range 5–43).
- Bob swing: up to ±18 mm (the fast start, about 28 mm peak to peak at nominal) clears the legs by 10 mm; a 145 mm marker clears the beam by 7 mm at full swing; the strings clear the lid and the marker (posed checks at −18, 0, +18 mm: no overlap).
- Own swing (two parallel strings 120 mm): 0.69 s, about 14 swings in 10 seconds (`oracle.json`).
- Coins: about 50 g stand on edge round the tube, two deep a side (coins 15–27 mm across), under the top line (29 mm up the inside wall). Coin space 30 cm³.

**Raised loads and retention (model estimate, not bench-tested):** the base is 76 mm across the strip direction. A sideways push of about 1.0 N at the bob's centre (about 37 mm up), or about 0.22 N at the beam top (168 mm), tips the whole shake-drawer with 50 g of coins and a marker. The child moves the base on the table by its grips and never lifts it; nobody pushes the arch top. Retention: the bob hangs on strings through closed holes (it cannot fall off a hook); the lid has a snap bead and one turn of tape; the arch feet sit 12 mm deep in blind sockets; the marker is held by the collar and a rubber band.

## Print quantities per file
- `base`: ×1; `arch`: ×1; `bob`: ×1; `bob_lid`: ×1. Plates in `dist/print/PL-1/` (`bed_220mm/`, `bed_180mm/`).

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`, with the settings line above:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini
A1 mini: native fit. The tallest part is the arch (168 mm, printed flat); every part fits 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-347: Science World BC "Make your own seismograph", California Academy of Sciences "Measuring earthquakes"): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice every part with the settings line; check the guide lips and the ear gussets print without supports; replace the model estimates.
- **Test fit (right after printing, 3 min):** push the arch into the base (stands straight; tape round a loose foot); push a marker into the bob and close the band (the marker stays when the bob is tipped); click the lid on and off once; slide a strip through the guides.
- **Bench test (not done):** the zigzag widths and swing count (model estimates), the tip-over push, the hang height with real string and knots.
- **Bench test of strips A and B with normal tip contact (not done; judge K, round 1):** a felt-tip set so the tip just touches, pressed lightly (no bend in the tip); one strip A (fast, 3 a second) and one strip B (slow push). Keep page 10's 'What to expect' range only if A stays at 10 mm or more; if A drops under 10 mm, change the page 10 range and the page 7 step 5 wording ('tip only just touches, no bend in the tip').
- **Bench test of the tape-wrapped thin marker (not done; judge B, round 1):** an 8–10 mm felt-tip wrapped with tape to fit the 15.5 mm bore, slit collar and rubber band closed: it stays put when the bob is tipped and the base is shaken 3 times a second. Still not done in round 2 (HUMAN_DIRECTIVES 27: no print test in this run). Page 2 asks for a 13–15 mm marker; the tape wrap is a fallback the grown-up checks with the shake check (page 3 test fit, page 7 help row) before the child starts, with no claim that it works.
- **Bench test of the 9–12 swing count (not done; judge K, round 2):** marker slid up, tip off the table; check a 9–12 child can count about 14 swings in 10 s, or change page 9 to 'the grown-up says go and stop'.
- **Reprints:** a reprint of the bob or lid takes about 18 / 6 g (model estimate; slicer run open).
