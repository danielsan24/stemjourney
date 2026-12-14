---
exp_id: PL+1
code: PL+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Stars on the Ceiling"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.1
filament_grams: 63
mass_model: corrected
source_candidates: [CAND-046]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# PL+1 — Stars on the Ceiling

## 1. Concept
Light from a small source travels in straight lines through tiny holes, so a dome pricked with star patterns throws those patterns onto the ceiling, and the smaller the light source, the sharper the stars.
- **6–8:** the torch shines through little holes in the dome, and each hole makes a star on the ceiling; a tiny light hole over the torch makes the stars sharp.
- **9–12:** every star on the ceiling is a straight beam from the light through one hole. Because the light source has a size, each beam spreads into a blurred spot; making the source smaller (a pinhole cap over the torch) or putting the holes farther from it sharpens the stars. Bigger holes let through more light (brighter stars) but blur more. The dome's holes are placed at the real directions of bright stars, so constellation shapes appear.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | snaps the pentagon panels together into the dome (numbered tabs), sets it over the phone torch, finds three constellations on the ceiling with a picture card; compares "with cap" and "without cap" | same build; measures one star's blur width on a sheet of paper held at 1 m and at 2 m, with and without the pinhole cap; checks a constellation against the star card; explains why the Plough looks "backwards" if viewed from outside |
| reading | read-aloud by the adult | reads alone |
| steps the child does | build + 3 constellations + cap on/off | build + blur measurements (4) + constellation check |
| prediction form | pick a picture: sharp stars with or without the cap | sentence + reason: "With the cap the star will be __ mm wide because…" |
| why-it-works | contrast picture: big light (fat fuzzy beams) vs tiny light (thin sharp beams) + ≤ 2 sentences | Claim–Evidence–Reasoning with their blur measurements |

## 3. Pedagogical devices used
- **POE:** predict sharpness with/without cap → look → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the blur table.
- **Productive failure:** with the bare phone torch the "stars" on the ceiling are big fuzzy blobs and Teo says "it's broken". Adding the pinhole cap (smaller source) is the fix (introduced MS-1).
- **Dialogic prompts:** "Where does each star's light travel?", "Why would a smaller light make sharper stars?"
- **Guided-discovery fading:** dome assembly pictured; the 9–12 blur test is planned by the child.

## 4. Builds on
- **Earlier episodes:** PL-1 (the Rooftop arc: watching and recording the world above); OP-1 (light travels in straight lines through a small hole, the upside-down window).
- **Prerequisites for an optional entry:** PL-1 done; OP-1 is earlier in the Core and supplies the straight-line-light idea (recapped in one box).

## 5. Episode premise
A cloudy week hides the stars from the rooftop, and Teo is disappointed. Ines shows a sheet with dots in star shapes. The children print a dome full of star holes and bring the night sky indoors, onto the ceiling. Side-quest off Draw the Shake (the Rooftop). Full premise: `content/PL+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** in a dark room, the bare torch throws soft, fuzzy blobs; with the 1 mm pinhole cap the stars are smaller and sharper but dimmer; at 2 m the spots are larger than at 1 m. The bright star holes (1.2–1.6 mm) are brighter than faint ones (0.6–0.8 mm). Constellations near the dome's top (the northern sky round the Pole Star) are clearest.
- **Designed expected failure (productive failure):** bare torch → fuzzy blobs.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| no stars, only a glow | room not dark; light leaks at panel joints | close curtains; press every tab home; tape any gaps from inside |
| some holes closed | stringing or first-layer squish | the adult opens holes with a straightened paper clip before the session |
| stars very dim with the cap | cap hole too small | use the 1.5 mm cap; bring the dome closer to the ceiling (on a shelf) |
| dome falls apart | loose snap tabs | use the S/M/L tab variants; a tape strip inside each seam (adjustable) |
| phone gets warm | torch on for a long time | switch off between looks; sessions of a few minutes |

## 7. Time
- **Printing:** ≈ 2.1 h, 63 g on the corrected mass model (Q-009), 2 plates. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - star panels (×11): pentagons with 40 mm edges, 1.2 mm thick, 5 snap tabs; volume ≈ 3.6 cm³, area ≈ 64 cm² each (solid at this thickness) → 4.5 g each, 49.0 g, 1.37 h
  - base ring stand (×1): Ø 80 × 20, 1.2 mm wall, phone wedge; volume ≈ 7.1 cm³ → 8.9 g, 0.25 h
  - pinhole caps (×2): Ø 35 × 5, 1.2 mm wall; ≈ 1.8 cm³ each → 4.4 g, 0.12 h
  - plate overhead 2 × 0.15 h. Total 62.3 g, 2.04 h (rounded to 63 g, 2.1 h).
- **Family session:** 6–8: 40 min; 9–12: 50 min (a dark room is needed: evening, curtains drawn).
- **Adult prep:** 10 min: clear any closed holes with a straightened paper clip; check the room can be made dark.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| star panels (×11) | regular pentagons, 40 mm edges (≈ 65 mm across), 1.2 mm thick, with star holes 0.6–1.6 mm (sized by brightness) at real star directions; numbered snap tabs on each edge; constellation outlines embossed on the outside | 65 × 62 × 1.2 | PLA (dark/opaque) | snap tabs S/M/L on one test panel (adjustable) |
| base ring stand | open bottom ring that replaces the 12th panel; sits on the phone and holds the dome's open bottom centred over the torch | Ø 80 × 20 | PLA | phone wedge 65–85 mm (adjustable) |
| pinhole caps (×2) | small caps that sit over the torch LED: 1.0 mm and 1.5 mm holes, to shrink the light source | Ø 35 × 5 | PLA (dark) | — |

All parts print flat without supports. Dome ≈ 112 mm across. Star positions are computed at CAD time (as directions from the torch at the base opening, so the projected pattern is true) from a public-domain bright-star catalogue (to be cited with URL in `print_notes.md`); hole size is scaled by star brightness. Walls 1.2 mm (not load-bearing; panels are light-blocking skins).

Episode total: **≈ 63 g, ≈ 2.1 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 87.5 g, 4.39 h → 63 g, 2.1 h (corrected model). Tried and kept: panel edges 45 → 40 mm (dome ≈ 112 mm), which also pays for raising the panels from 1.0 to the 1.2 mm wall floor; base ring Ø 90 × 25 → Ø 80 × 20 with 1.2 mm walls; pinhole caps 8 → 5 mm tall; 2 plates. Tried and rejected: card for the five lower panels (6 printed panels, ≈ 51 g), because the low stars would be lost; one pinhole slider instead of two caps (≈ 2 g saved, but the cap is the story's fix). Under the 72 g / 3.6 h target; blur, brightness and constellation observations unchanged (the slightly smaller dome blurs a little more without the cap, which the cap fixes).

**Home kit:** a smartphone with torch; a dark room; tape; a sheet of paper and ruler (9–12 blur test); 1 paper clip (adult only, to clear holes).

**Top-up:** none (the source's special lamp and optical star material are replaced by the phone torch and printed pinholes).

## 9. Safety notes (feeds the Grown-up check)
- **Light (rule 19, F5):** phone torch only; no lasers; nobody looks straight into the torch or down through the dome.
- **Dark room:** clear the floor before the lights go out; the adult stays in the room; a light switch within reach.
- **Small parts (rule 21, F13):** star panels are 62–65 mm; pinhole caps are 35 mm. Younger children in the house: the dome is fragile but has no small loose parts.
- **Tools (F14):** the adult clears holes with a straightened paper clip; children never poke holes.
- **Batteries (F11):** only the phone's own sealed battery; no added lights or cells.
- **Magnets, heat, chemicals, water, pressure, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** clears holes; makes the room dark safely; asks "where does each star's light travel?"
- **What the child does:** builds the dome, sets the torch, finds constellations, measures blur, explains.
- **Clean-up:** store the dome on a shelf; caps in a pot.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — the sky and its patterns, light travelling in straight lines; mathematics — solid shapes (the dodecahedron), measurement.
- **NGSS (K–6 practices):** developing and using models; planning and carrying out investigations. Content pointer: 1-ESS1-1 (patterns of stars in the sky), 5-ESS1-2 (seasonal appearance of stars), 4-PS4-2 (light travels and enters the eye).

## 11. Licence provenance
- Source candidate CAND-046 (seed): "Pinhole Planetarium" kit, from the seed catalogue (`research/seeds.jsonl`, SEED-046; title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The snap-panel dodecahedron, base ring and pinhole caps are original designs. Star positions will come from a public-domain catalogue, cited at CAD time.
