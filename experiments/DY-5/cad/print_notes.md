# DY-5 The Courtyard Glider: print notes

The parametric source is `dy_5.py` (build123d). Every fit, wall and clearance is a named parameter at the top of the file. Meshes in `out/` (`.stl` + `.3mf`, print orientation), previews in `out/preview/`. Validation in `check_mesh.json`; asserts in `assembly_checks.json`; balance, masses, simulated homes and What-to-expect numbers in `oracle.json`; named points in `features.json` (flight frame: x from the nose tip backwards along the skewer, z up); parts and per-part print settings in `parts.json`. Print pack: `dist/print/DY-5/`.

**Two print paths (rule 28a).** Recommended if you own LW-PLA (best glide): the **LW-PLA set** (wing panels L and R, tail, fin, test strip in LW-PLA) plus the PLA parts. Booklet default (nothing to buy, fix-r7-DY-5-r2): the **PLA set** (`wing_l_pla`, `wing_r_pla`, `tail_pla`, `fin_pla`), same fits and interfaces, printed instead of the four LW-PLA parts. Both paths share the PLA parts: joiner (M; S and L only if the test fit asks), clamp, tail holder, cap 1, cap 2, cap 3.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| test strip (LW-PLA, print first) | 1 | `out/flow_strip` | 100 × 20 × 15.0 | PLA | open end on the bed, single wall | 0.20 mm | stock (15 %) | 2.0 | 0.06 |
| wing panel L (LW-PLA set) | 1 | `out/wing_l` | 95 × 165 × 7.1 | PLA | skin on the bed, ribs and root block up; single perimeter | 0.20 mm | stock (15 %) | 13.0 | 0.36 |
| wing panel R (LW-PLA set) | 1 | `out/wing_r` | 95 × 165 × 7.1 | PLA | skin on the bed, ribs and root block up; single perimeter | 0.20 mm | stock (15 %) | 13.0 | 0.36 |
| tail (LW-PLA set) | 1 | `out/tail` | 45 × 110 × 2.0 | PLA | skin on the bed, tab up; single perimeter | 0.20 mm | stock (15 %) | 3.9 | 0.11 |
| fin (LW-PLA set) | 1 | `out/fin` | 50 × 45 × 2.0 | PLA | skin on the bed, tab up; single perimeter | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| joiner M | 1 | `out/joiner` | 62 × 9 × 12.0 | PLA | V profile on the bed, size letter on the side | 0.20 mm | stock (15 %) | 2.7 | 0.08 |
| clamp | 1 | `out/clamp` | 62 × 17 × 10.0 | PLA | on its side, hooks and saddle in the bed plane | 0.20 mm | stock (15 %) | 3.3 | 0.09 |
| tail holder | 1 | `out/tail_holder` | 37 × 26 × 7.0 | PLA | on its side, slots vertical | 0.20 mm | stock (15 %) | 3.7 | 0.10 |
| cap 1 | 1 | `out/cap_1` | 29 × 28 × 32.0 | PLA | back face on the bed, dome up; 100 % infill | 0.20 mm | stock (15 %) | 6.5 | 0.18 |
| cap 2 | 1 | `out/cap_2` | 29 × 28 × 32.0 | PLA | back face on the bed, dome up; 100 % infill | 0.20 mm | stock (15 %) | 6.7 | 0.19 |
| cap 3 | 1 | `out/cap_3` | 29 × 28 × 32.0 | PLA | back face on the bed, dome up; 100 % infill | 0.20 mm | stock (15 %) | 7.2 | 0.20 |
| wing panel L (PLA set, instead of the LW-PLA panel) | 0 | `out/wing_l_pla` | 95 × 165 × 7.1 | PLA | as wing panel | 0.20 mm | stock (15 %) | 9.4 | 0.26 |
| wing panel R (PLA set) | 0 | `out/wing_r_pla` | 95 × 165 × 7.1 | PLA | as wing panel | 0.20 mm | stock (15 %) | 9.4 | 0.26 |
| tail (PLA set) | 0 | `out/tail_pla` | 45 × 110 × 2.0 | PLA | as tail | 0.20 mm | stock (15 %) | 2.7 | 0.08 |
| fin (PLA set) | 0 | `out/fin_pla` | 50 × 45 × 2.0 | PLA | as fin | 0.20 mm | stock (15 %) | 0.9 | 0.03 |
| joiner S (variant, print only if the wing will not slide on joiner M) | 0 | `out/joiner_S` | 62 × 8 × 12.0 | PLA | as joiner | 0.20 mm | stock (15 %) | 2.7 | 0.07 |
| joiner L (variant, print only if the wing is loose on joiner M) | 0 | `out/joiner_L` | 62 × 9 × 12.0 | PLA | as joiner | 0.20 mm | stock (15 %) | 2.7 | 0.08 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **61.8 g** (hard cap 90; design ≤ 72) | **2.03 h** (hard cap 5; design ≤ 3.6) |

The table's filament, layer and infill columns are the tool defaults: the parts marked LW-PLA are LW-PLA (0.28 mm layers, 1 wall), the caps print at 100 % infill (exceptions below).

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock, for the clamp, joiner and tail holder). Per-part exceptions (also in `parts.json`): **caps 1, 2, 3 at 100 % infill** (the mass sets the balance point); **flight parts 1 wall, 0 % infill** (LW-PLA: 0.28 mm layers; PLA set: 0.20 mm layers).

## Estimates
- **Model estimate, no slicer, nothing printed or weighed.** The tool line above (`tools/cad_check.py`, stock settings on every part) gives the episode total in `check_mesh.json`. It counts LW-PLA parts at PLA density and the caps at 15 % infill, so the per-material model estimate (`dy_5.py`, `oracle.json`) is the better figure:
  - **LW-PLA path:** LW-PLA parts ≈ 16 g (two wing panels 6.3 g each, tail + fin 2.5 g, test strip ≈ 1 g at ≈ 0.6 g/cm³ foamed) + PLA hardware ≈ 9.7 g (clamp 3.3, joiner 2.7, tail holder 3.7) + caps 38.8 g (7.5 + 10.7 + 20.5 g, solid) ≈ **64 g, ≈ 2.7 h** (caps at 100 % add ≈ 0.5 h; LW-PLA walls print slow).
  - **PLA path:** PLA set ≈ 22.4 g (panels 9.4 g each, tail + fin 3.6 g) + hardware 9.7 g + caps 38.8 g ≈ **71 g, ≈ 2.8 h**.
  - **Print tier: light** on both paths (≤ 72 g and ≤ 3.6 h; hard cap 90 g / 5 h). Stage-1 plan was 47 g / 1.8 h (LW) and 53 g / 2.1 h (PLA): the caps grew (cap 3 is solid, 20.5 g) and the chord grew to 95 mm to meet the glide rule (below).
- **Flight mass (model):** LW-PLA set with cap 2 **37.5 g** (cap 1 34.2 g, cap 3 47.3 g); PLA set with cap 2 **44.7 g** (41.5 / 54.5 g). Booklet limits (weigh at the first build, cap 2 on): **38 g or less (LW-PLA set)**, **47 g or less (PLA set)**. Wing area 0.0322 m², so 11.8 and 14.6 g/dm² at the limits (≤ 16 g/dm²).

## Mesh checks
- Every part watertight, one body, no supports, no raft, no brim. Overhangs ≤ 45° (skewer bores are teardrops with a 40° roof; cap pockets have a 45° cone roof; the wing socket key is a 45° fill; the cap dots are diamonds with 45° undersides). Bridges: the wing socket roof 10.3 mm, the fin slot roof 5.5 mm.
- **Rule 26 / 28a single-perimeter flight skins** (`--flight`): LW-PLA wing panels, tail, fin 0.56 mm (2 × 0.28 mm layers), test strip 0.45 mm; PLA set 0.40 mm (2 × 0.20 mm layers). Masses: LW panel 6.3 g, PLA panel 9.4 g (ratio 1.49 ≤ 1.5); LW tail + fin 2.5 g, PLA 3.6 g (1.45 ≤ 1.5; the PLA tabs are open frames). Model estimates; the adult weighs the panels at the first build.
- Walls: load-bearing ≥ 1.6 mm (hook arms 2.0, tail-slot webs 1.8, tab frames 1.6), others ≥ 1.2 (cap shell). Joiner S p05 1.44 mm (between the strokes of its letter).
- Sizes: wing panel 95 × 165 × 7.1, tail 45 × 110, fin 50 × 45, joiner 62 × 8.5 × 12, clamp 62 × 17 × 10, tail holder 37 × 26 × 7, caps Ø 28 × 32 (with dots 28.8), test strip 100 × 20 × 15. Every part ≥ 30 mm in its largest dimension.

## Fits (rule 25)
Clearances diametral; ±0.15 is the printer variation applied to the opening.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| joiner tongue in the wing socket | location | `SOCK_W` 10.30 × `SOCK_T` 4.30; tongue = socket − `TONGUE` (S 0.30 / M 0.15 / L 0.00) | M +0.15 | M 0.00 / +0.30 | **joiner S / M / L** (letter on the centre block), 0.15 apart |
| skewer in the cap, clamp and tail-holder bores | location for a 4.0 mm skewer | `BORE_D` 4.15 (`BOUGHT_CLEAR` 0.15) | +0.15 | 0.00 / +0.30 | **tape shim**: tape wound on the skewer until the part pushes on firmly (about 1 turn for 4 mm, 5 for 3.5 mm, 10 for 3 mm; `TAPE_T` 0.06 assumed) |
| tail and fin tab in a slot | location | `SLOT_W` 2.20 for `TAB_T` 2.00 | +0.20 | +0.05 / +0.35 | one turn of tape round the holder over the tab |
| joiner block in the clamp saddle | free | `SADDLE_CLEAR` 0.30 | +0.30 | +0.15 / +0.45 | – (the band holds it down) |
| band over the joiner | – | `HOOK_X` 28.5, `HOOK_Z` −6, block top +11 | loop path 136.8 mm | 40 mm band stretched 1.71×, 60 mm band 1.14× | – |

**Key:** socket and tongue have one chamfered corner (trailing edge, top, `KEY` 2.0 mm): the panel goes on only right way up. **Retention:** wing held by the band (pops off in a crash, by design); caps push-fit on the taped skewer end; clamp push-fit on the taped skewer; tail and fin tab in slot plus one turn of tape. Everything comes off by hand; nothing is glued. **Raised loads:** none (hand-launched glider).

## Balance (how the cap fills were set; `dy_5.py` `solve_caps()`)
- Caps share one outside (Ø 28, blunt dome radius 14, 32 long, skewer socket 20 deep) and differ only in a pocket that opens on the back face: cap 1 pocket 18.1 mm deep (7.5 g), cap 2 12.6 mm (10.7 g), cap 3 none (20.5 g). Masses at 1.24 g/cm³, 100 % infill (model).
- Clamp position (card gauge, nose tip to the clamp's front face): **LW-PLA set 101 mm**, **PLA set 114 mm** (wing front edge 85 / 97 mm behind the nose tip).
- Balance point, fraction of the chord from the wing's front edge: **LW-PLA set cap 1 0.42, cap 2 0.32, cap 3 0.12** (cap 3 + 1 g tape 0.10); PLA set 0.42 / 0.32 / 0.12.
- **Deviations from the stage-1 targets 0.50 / 0.30 / 0.12:** cap 2 at **0.32** (0.30 gave 93 % glides in simulated LW-PLA homes, under the rule; 0.32 is "about a third"), and cap 1 at **0.42**: a cap with the shared outside cannot be lighter than 7.5 g (1.2 mm shell), which puts the balance at 0.42 once cap 3 sits at 0.12. The model shows cap 1 still swoops in 98 % of simulated LW-PLA homes. The arrow on the wing root marks **32 %** of the chord.

## Glide rule (HUMAN_DIRECTIVES 25, Q-042.3), simulated homes (`oracle.json` `simulated_homes_pct`, 4000 homes)
| set | cap 1 swoops | cap 2 glides | cap 3 dives | cap 3 + tape dives | rule (≥ 2/3 clear and < 5 % not visible) |
|---|---|---|---|---|---|
| LW-PLA (recommended if owned) | 98.2 % | 95.8 % | 100 % | 100 % | **met** |
| PLA (fallback) | 92.7 % | 83.9 % | 100 % | 100 % | two thirds met; cap 2 fails in 16 % (11 % dive, 5 % swoop) |

What changed to get there (stage 1: cap 2 glided in 84 % LW / 61 % PLA): chord 80 → 95 mm (wing area 0.0273 → 0.0322 m²), tail slots ±2° → ±3° (wider grown-up trim), cap 2 balance 0.30 → 0.32, lighter tail holder; LW-PLA is the default set and PLA the fallback. Model estimates (`experiments/DY-5/model.py` with the as-built masses and balance points), not bench-tested.

## Assembly geometry (checked in `assembly_checks()`)
1. The adult cuts the skewer to 24 cm and snips both points off.
2. Clamp onto the skewer (tape shim), front face at the card-gauge mark (101 mm LW-PLA, 114 mm PLA from the nose tip).
3. Wing panels onto the joiner tongues (chamfered corner trailing-top; L and R letters on the root blocks), joiner centre block into the clamp saddle; one 4–6 cm band from the front hook over the joiner block to the back hook.
4. Tail holder onto the back end of the skewer; tail through the middle slot (0°), fin into the top slot, one turn of tape.
5. Cap 2 onto the front end. Grown-up trim before the session: weigh (limit above), 3 launches trying the middle slot then −3° and +3°; keep the best slot.
Checked: every bore, slot and socket open on the exported solids; tail-slot webs ≥ 1.8 mm at the tilted ends; fin slot 1.9 mm above the top tail slot; hook lips 0.9 mm under a 4 mm skewer; joiner block clears the clamp (0 mm³ overlap).

## Print quantities per file
- **Plates mix materials:** `tools/a1mini.py` and `tools/print_pack.py` lay out by size only, so `plate_1` / `plate_2` hold LW-PLA and PLA parts together, and the PLA-set parts sit on the `variants` plates. Print the LW-PLA parts (or the PLA set) and the PLA parts as separate jobs from `single_parts/` until the tools group by material.
- LW-PLA path: `flow_strip` ×1 (first), `wing_l` ×1, `wing_r` ×1, `tail` ×1, `fin` ×1; PLA: `joiner` ×1, `clamp` ×1, `tail_holder` ×1, `cap_1` ×1, `cap_2` ×1, `cap_3` ×1.
- PLA path: `wing_l_pla`, `wing_r_pla`, `tail_pla`, `fin_pla` ×1 each instead of the four LW-PLA parts (no test strip).
- `joiner_S`, `joiner_L` ×0; one only if the test fit asks (wing will not slide on M: S; wing loose on M: L).

## LW-PLA (rule 28a calibration note)
Adult only, ventilated room. Active-foaming LW-PLA ≈ 245 °C, flow ≈ 0.6, outer wall ≈ 50 mm/s, part fan ≤ 30 %, retraction reduced, no automatic flow calibration, filament dried; passive (pre-foamed) LW-PLA ≈ 230 °C, flow ≈ 1 (`print/compatibility.md`). **Print the test strip first:** one wall, measure it (target ≈ 0.45 mm, matt and foamed); adjust flow and reprint until it is, then print the wing panels, tail and fin with the same settings. Record wall, layer height (0.28 mm) and the weighed mass of each panel.

## Printer compatibility
Stock profile at 0.20 mm for the PLA parts (names from `print/compatibility.md`): Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (profile verified; no reported print); A1 mini **Generic PLA @BBL A1M** with `0.20mm Standard @BBL A1M`. LW-PLA: the vendor's LW-PLA profile where one exists, else the settings above.

## Licence
Redesign from concept (CAND-427, OpenVSPGlider, no licence stated: idea only). No geometry, text or images copied; no outside dimension. Apache-2.0 (The StemJourney contributors).

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Longest part the wing panel (165 mm). Not sliced.

## Needs a human
- A slicer run for real grams and hours, the LW-PLA test strip and flow setting, and weighing each wing panel and the assembled glider (limits above).
- The 2-minute test fit: joiner M into both wing sockets (S or L if needed), each cap and the clamp on the taped skewer, tail and fin tabs in their slots.
- The grown-up's 3-launch trim and the 3-launch check (spec §7); none of the flight numbers here is bench-tested.
