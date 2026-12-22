# Printer compatibility (U4.6a)

Every figure comes from the vendor's own page, read on 2026-10-26 in a browser. The pages are logged in `research/url_ledger.csv`. Brand names are factual compatibility references only. They imply no endorsement or affiliation.

| Printer | Build volume (mm) | Nozzle shipped | PLA | PETG | LW-PLA (foaming PLA) | Source |
|---|---|---|---|---|---|---|
| Bambu Lab A1 (primary) | 256 × 256 × 256 | 0.4 mm | "Ideal" (vendor list) | "Ideal" | not in the vendor list; vendor RC guidance applies (below) | https://bambulab.com/en/a1/tech-specs |
| Prusa CORE One+ (Gen 2) | 250 × 220 × 270 | 0.4 mm | yes (stock profile) | yes | not listed; use the PLA profile edited per the guidance below | https://www.prusa3d.com/product/prusa-core-one/ |
| Bambu Lab P2S | 256 × 256 × 256 | 0.4 mm (0.2/0.6/0.8 supported) | listed | listed | not in the vendor list; vendor RC guidance applies | https://bambulab.com/en/p2s/specs |
| Creality K3 | 260 × 260 × 260 | 0.4 mm (layer height 0.08–0.35 mm at 0.4 mm) | listed | listed | not listed | https://store.creality.com/products/k3-multi-material-multicolor-3d-printer |
| Bambu Lab A1 mini (added 2026-11-26, HUMAN_DIRECTIVES 15) | 180 × 180 × 180 (printable area 0–180 × 0–180, height 180; no excluded area; default brim 5 mm + 0.1 mm gap) | 0.4 mm (0.2/0.6/0.8 optional) | **Generic PLA @BBL A1M** (filament preset, `compatible_printers` lists "Bambu Lab A1 mini 0.4 nozzle"; read 2026-11-26); process `0.20mm Standard @BBL A1M` | not checked | not checked | https://bambulab.com/en/a1-mini/tech-specs ; https://wiki.bambulab.com/en/a1-mini/manual/intro-a1-mini ; vendor slicer profile `Bambu Lab A1 mini 0.4 nozzle.json` (read 2026-11-26) |

The Creality K3 was a **pre-order** product on the store page read on 2026-10-26, so its compatibility is by specification, not by any reported print.

## Envelope decision
**A1 mini (2026-11-26):** the A1 mini bed (180 × 180 mm) is smaller than the four reference beds. It is **not** used to shrink `PRINT_ENVELOPE_MM`: parts stay designed in 170 × 170 × 170, and every part must also fit the A1 mini printable area, using the whole 180 mm (no edge margin), or the episode ships a separate A1 mini version rebuilt from the parametric source with every fit at its native value, never by scaling meshes (HUMAN_DIRECTIVES 15 and 18). A smaller bed needing more plates and more print time is accepted. The figures are kept once, in `tools/a1mini.py`; the purge line and nozzle wipe run outside the printable area (start G-code), and the clumping-detection corner x 156–180, y 152–180 is left free by the plate layouts where the parts allow. Details, the fit table and the plates: `print/a1mini.md`. Nothing was sliced.

The smallest verified bed is the Prusa CORE One+: 250 × 220 × 270. Minus 20 mm per axis gives 230 × 200 × 250. `PRINT_ENVELOPE_MM` = **170 × 170 × 170** is already smaller, so it is **kept**. No change was recorded.

## Stock profiles (exact names, checked on 2026-10-26 in the vendors' published profile files)
| printer | slicer (profile source) | printer profile | PLA profile | PETG profile | how verified |
|---|---|---|---|---|---|
| Bambu Lab A1 | Bambu Studio (`bambulab/BambuStudio`, `resources/profiles/BBL`) | Bambu Lab A1 0.4 nozzle | **Generic PLA @BBL A1** (inherits Generic PLA @base) | **Generic PETG @BBL A1** | profile JSON fetched; `compatible_printers` lists "Bambu Lab A1 0.4 nozzle" |
| Bambu Lab P2S | Bambu Studio (same repository) | Bambu Lab P2S 0.4 nozzle | **Generic PLA @BBL P2S** (inherits Generic PLA @base) | not checked (PLA only so far) | profile JSON fetched; `compatible_printers` lists "Bambu Lab P2S 0.4 nozzle" |
| Prusa CORE One+ | PrusaSlicer (`prusa3d/PrusaSlicer-settings-prusa-fff`, bundle `PrusaResearch/2.5.13.ini`) | **Prusa CORE One HF0.4 nozzle** (the bundle has no separate "CORE One+" entry; the Gen-2 "+" machine uses the CORE One profiles) | **Generic PLA @COREONE HF0.4** | **Generic PETG @COREONE HF0.4** | section headers found in the fetched 2.5.13 bundle |
| Creality K3 | Creality Print (`CrealityOfficial/CrealityPrint`) | "Creality K3" machine file is listed in the repository | **Generic PLA @Creality K3** (system preset, `compatible_printers: ["Creality K3"]`; read 2026-10-27; the earlier 404 came from guessing a name with "0.4 nozzle") | Generic PETG @Creality K3 (file listed) | the printer was pre-order only on 2026-10-26: profile verified, but no reported print |
| Bambu Lab A1 mini (2026-11-26) | Bambu Studio (`bambulab/BambuStudio`, `resources/profiles/BBL`) | Bambu Lab A1 mini 0.4 nozzle | **Generic PLA @BBL A1M** (inherits Generic PLA @base) | not checked (PLA only so far) | profile JSON read in the in-app browser; `compatible_printers` lists "Bambu Lab A1 mini 0.4 nozzle" |

Parts are designed for these stock profiles at **0.20 mm layers and the profile's default walls**. Where `print_notes.md` asks for anything else (infill %, orientation, a brim), it says why.

**A slicer is optional for contributors:** `tools/slice_check.py` runs OrcaSlicer over the ready plates and writes `release/slicer.json`. Without it, print time and grams in every `print_notes.md` come from the volume model in `tools/check_mesh.py`: 0.85 mm solid skin over the whole surface (revised 2026-10-27; earlier: an effective 0.6 mm), 20 % infill, 8 mm³/s, plus 0.15 h per plate. The model is not a slicer, so every episode is designed to stay within **90 % of the caps** (≤ 72 g, ≤ 3.6 h). Slicing a reference set in Bambu Studio for the A1 is a human step, recorded as `QUESTIONS.md` Q-004.

## LW-PLA / foaming PLA (flight parts only, adult-handled)
Vendor guidance comes from the Bambu Lab wiki article on printing RC models with foaming PLA. It covers both active foaming filaments (e.g. ColorFabb LW-PLA, eSun eLW-PLA, Bambu PLA Aero) and passive (pre-expanded) ones:
- **Active foaming:** flow ratio about 0.6 at about 245 °C. Higher temperature and lower flow give lower density.
- **Passive foaming:** about 230 °C, flow about 1.
- Outer-wall speed about 50 mm/s. Avoid travel moves; reduce or disable retraction; part-cooling fan ≤ 30 %.
- Dry the filament before printing.
- Do not run the automatic flow-dynamics calibration.
- Single-wall (spiral vase) wing skins are the vendor-recommended structure.

The programme's glider parts ship a single-strip flow test, so each family can tune flow on its own machine. They also ship a PLA fallback version (rule 28a). LW-PLA prints hotter than PLA: the adult prints it in a ventilated room and handles the parts.
