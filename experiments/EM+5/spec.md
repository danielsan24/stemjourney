---
exp_id: EM+5
code: EM+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Charge You Can Carry"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 45}
print_hours: 1.6
filament_grams: 47
mass_model: corrected
source_candidates: [CAND-325]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# EM+5 — Charge You Can Carry

## 1. Concept
A metal plate set on a charged plastic sheet can be charged without rubbing it, by induction: touch it, lift it by an insulating handle, and it carries charge away, again and again from one rubbing.
- **6–8:** not a 6–8 episode (the "touch, then lift" order and the induction idea are hard to see at that age). A younger sibling can be the "flag watcher": they say "up!" when the foil flag on the plate lifts. The one true sentence for them: "The plate got a charge from the sheet, without being rubbed."
- **9–12:** the rubbed plastic sheet holds charge that stays put (plastic is an insulator). Set the foil plate on it: the sheet's charge pushes the plate's movable electrons to one side. A finger touch lets some leave (or arrive), so when the plate is lifted by its plastic handle it keeps an opposite charge. The sheet has not lost its own charge, so the plate can be recharged many times. The work of lifting the plate apart from the sheet is where the energy comes from.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: flag watcher, calls "up!" | rubs the charge pad; runs four orders (lift without touch, touch without lift, touch then lift, lift then touch); counts how many charged lifts one rubbing gives |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) watch and call | 4 orders × 3 tries, flag scored 0–3; then the "how many lifts" count |
| prediction form | (sibling) pick a picture: flag up or flag down | sentence + reason: "The plate will be charged only if…" |
| why-it-works | (sibling) contrast picture: plate lifted without a touch (flag down) vs after a touch (flag up) | Claim–Evidence–Reasoning with the order table |

## 3. Pedagogical devices used
- **POE:** predict which order charges the plate → test → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the four-order table.
- **Productive failure:** the first try lifts the plate without the finger touch; the flag stays down. Recovery comes from the table: only "touch, then lift" works (introduced MS-1).
- **Dialogic prompts:** "What did your finger do?", "Did the sheet lose its charge?", "Where could the energy for ten flags come from?"
- **Guided-discovery fading:** build pictured; the four-order test table is given empty and planned by the child.

## 4. Builds on
- **Earlier episodes:** EM-1 (forces that act without touching). If the family has done side-quest EM+4, its electroscope can be used as a second detector, but it is not needed.
- **Prerequisites for an optional entry:** EM-1 done. The booklet recaps in one box: "rubbing plastic gives it a charge; like charges push apart" (taught by the flag itself).

## 5. Episode premise
Pia wants to "carry" the static from the stairwell to the Hum Room. The children build a foil plate on a long plastic handle and a charge pad from a flattened bottle panel, and discover a way to fill the plate with charge again and again without rubbing it. Side-quest off the Invisible Pull Maze. Full premise: `content/EM+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** after the pad is rubbed 20 times with a dry paper towel: lifting the plate without a touch → flag stays down (or barely moves); touch then lift → flag stands up, and a knuckle near the plate may give a tiny tick; touching the lifted plate empties it. One rubbing typically gives 5–20 charged lifts on a dry day. Fewer on a humid day.
- **Designed expected failure (productive failure):** lifting without touching gives no charge.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| flag never lifts | humid day; pad not charged; flag strip too heavy | dry day; rub 20 strokes in one direction; use a single thin foil strip 5 × 40 mm, taped at one end to the foil on the plate's rim |
| flag lifts while the plate is still on the pad, then not after lifting | finger touch forgotten | touch the plate's foil with one fingertip while it sits on the pad, take the finger away, then lift |
| charge vanishes at once | fingers holding the foil or the bottom of the handle | hold only the top knob of the 110 mm handle |
| pad stops working | pad charge leaked away over minutes | re-rub; keep the pad on its printed frame, not on a damp table |
| foil tears or wrinkles | foil wrapped unevenly | smooth foil over the underside and rounded edge of the printed disc; tape it on the top face only |

## 7. Time
- **Printing:** ≈ 1.6 h, 47 g on the corrected mass model (Q-009), two plates. The pre-Q-009 plan (58 g, 2.6 h) re-estimates to 72.5 g, 3.17 h; re-planned in the shrink pass (§8): an open pad frame, the plate disc and handle as one part, a taped foil flag. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - charge-pad frame: open rim 150 × 110 (8 mm wide, 2 mm thick), two 6 × 2 diagonal ribs under the panel, four 10 mm feet 6 mm high, four corner clip wedges; volume ≈ 17.8 cm³ (almost all shell) → 20.9 g, 0.59 h
  - plate with handle: Ø 80 × 1.6 disc, Ø 14 × 110 handle rod, 45° cone under a Ø 30 × 15 knob; volume ≈ 38.8 cm³, area ≈ 192 cm² → shell ≈ 16.3 cm³ → 25.8 g, 0.72 h
  - plate overhead (2 plates; the frame and the disc do not share a 170 mm envelope) 0.3 h. Total 46.7 g, 1.61 h (rounded to 47 g, 1.6 h); walls ≥ 1.6 mm on the handle, rim and ribs.
- **Family session:** 9–12: 45 min.
- **Adult prep:** 10 min: cut a flat panel (≈ 140 × 100 mm) from the side of a 1.5–2 L smooth plastic bottle and trim its edges smooth; clip it into the frame.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| charge-pad frame | open rim with two diagonal ribs and corner clips that holds the cut bottle panel flat, raised 6 mm off the table on feet | 150 × 110 × 10 | PLA | clip wedges take panels 0.2–0.5 mm thick (adjustable) |
| plate with handle | Ø 80 mm disc, 1.6 mm, rounded edge, with the 110 mm insulating handle and Ø 30 knob grown from its centre in one piece; the child wraps the disc's underside and edge in kitchen foil and tapes the foil on the top face; the 5 × 40 mm foil flag is taped to the foil at the rim | Ø 80 × 127 | PLA | — |

All parts print without supports: the frame flat; the plate disc flat on the bed with the handle rising from it and a 45° cone under the knob. Walls ≥ 1.6 mm on the handle. The Ø 80 plate sits wholly on the 140 × 100 panel with 10 mm to spare.

Episode total: **≈ 47 g, ≈ 1.6 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 72.5 g, 3.17 h → 47 g, 1.6 h. Tried and kept: the solid frame plate becomes an open rim with two ribs under the panel; the disc and the threaded handle become one part (no thread to print or strip); the flag post goes, and the foil flag is taped straight to the plate's foil at the rim (it still touches the plate, so it still lifts when the plate is charged); the disc drops from Ø 110 to Ø 80 and the handle from 120 to 110 mm. Design fix found on the way: the old Ø 110 plate was wider than the 100 mm bottle panel, so its foil edge hung over the frame clips instead of lying on the charged sheet; Ø 80 now sits fully on the panel. Tried and rejected: no frame at all (a curled bottle panel will not lie flat, and the feet keep it off a damp table) and a card plate (it bends, so the foil would not lie flat on the sheet). Under the design target.

**Home kit:** 1 smooth plastic bottle (1.5–2 L) for the pad panel; aluminium foil; tape; a dry paper towel (to rub with); card; ruler.

**Top-up:** none (the source's foam plate, pie pan and jar are replaced by a bottle panel, a printed foil plate and no storage jar).

## 9. Safety notes (feeds the Grown-up check)
- **Electricity (rule 17, F2):** static only; no batteries, no mains, **no charge-storing jar or capacitor** (the source's film-can jar is deliberately left out because it stores enough charge to give a painful shock). A tick from the plate is like a door-handle spark. People with pacemakers or implants skip the knuckle test.
- **Tools (F14):** the adult cuts the bottle panel with scissors and smooths the cut edges with tape; the child never cuts the bottle.
- **Small parts (rule 21, F13):** every printed part is ≥ 30 mm; the flag is a foil strip. Younger children in the house: nothing small is used.
- **Magnets, heat, chemicals, water, pressure, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts and tapes the bottle panel; chooses a dry day; asks "what did your finger do?"
- **What the child does:** wraps the plate, rubs the pad, runs the four orders, counts lifts, records.
- **Clean-up:** recycle the bottle remains; store the plate and pad together.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — electrical phenomena, conductors and insulators; technology — build and use a device.
- **NGSS (K–6 practices):** planning and carrying out investigations (testing every order); constructing explanations; engaging in argument from evidence. Content pointer: 3-PS2-3 (electric interactions without contact); 4-PS3-2 (energy can be transferred by electric currents and forces).

## 11. Licence provenance
- Source candidate CAND-325: Exploratorium "Charge and Carry" Science Snack via Howtosmile (https://howtosmile.org/node/1749), © Exploratorium, all rights reserved; Education.com "Electrical Zapper" (https://www.education.com/activity/article/Electrical_Zapper), licence not stated.
- **Redesign from concept: no geometry, text or images copied.** The electrophorus is a public 18th-century instrument; the pad frame and the foil plate with its handle are original designs, and the Leyden jar and neon tube are removed.
