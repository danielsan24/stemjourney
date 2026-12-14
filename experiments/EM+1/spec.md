---
exp_id: EM+1
code: EM+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Far Does the Magnet Reach?"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 50}
print_hours: 1.1
filament_grams: 33
mass_model: corrected
source_candidates: [CAND-333]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# EM+1 — How Far Does the Magnet Reach?

## 1. Concept
A magnet can hold a steel paper clip up in mid-air across an empty gap, but only while its pull is stronger than the clip's weight; the pull fades quickly as the gap grows, passes through paper, card, plastic and aluminium unchanged, and is diverted by a sheet of steel.
- **6–8:** not a target band (see §2).
- **9–12:** The clip "floats" because three forces balance: the magnet pulls it up, gravity pulls it down, and the thread holds it from flying up. As the gap grows the pull falls steeply, so there is a largest gap at which the clip still floats; a heavier load (two clips) has a smaller largest gap. Non-magnetic sheets in the gap change nothing; a steel sheet gives the magnetic field an easier path through itself, so little reaches the clip and it drops.

Science note (judge M): steel does not "absorb" or "block" magnetism like a wall stopping a ball; it carries the field sideways through itself (shielding by diversion), and it is itself pulled to the magnet. Aluminium foil is a metal but is not attracted, which corrects the "all metals are magnetic" idea already met in EM-1.

**Concept change from the source (required by safety rule 18).** The source candidate is a "levitating pencil" that needs six ring magnets (four in a base, two on the pencil). Rule 18 allows at most one magnet per build and never two loose magnets, and gluing several magnets into separate parts would still put more than one magnet into the build. The redesign keeps the source's idea (magnetic force holding something up in mid-air, with an adjustable spacing that changes height and stability) but uses only the year's **single Ø 25 mm magnet, already enclosed in the EM-1 wand**. No new magnet is bought.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may slide the carriage up slowly and shout "now!" when the clip falls | sets up the ruler tower, finds the largest floating gap three times, repeats with two clips, tests five sheets in the gap, writes a CER |
| reading | (adult reads two captions to the sibling) | reads alone |
| steps the child does | (slide and watch) | stand the ruler in the foot and drop the wand into the carriage ring; adult ties the clip; set the thread on the cleat; lower the carriage slowly until the clip lifts and floats; raise it 1 mm at a time until the clip falls; read the carriage pointer and the clip tip on the ruler; subtract; repeat; sheet tests at 3/4 of the largest gap, each sheet slid in on its card paddle |
| prediction form | (point: stays or falls) | sentence + reason with a number: "The clip will float up to a gap of __ mm, and the __ sheet will make it fall, because…" |
| why-it-works | — | Claim–Evidence–Reasoning using the gap table and the sheet results |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (largest gap; which sheet), Try It, Why It Works.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** most children predict the aluminium foil (a metal) will drop the clip, and that a thick card will; only the thin steel lid does. A second designed failure: bringing the wand down too fast, so the clip jumps up and sticks to the wand; the fix is to raise the carriage, pull the clip back down by winding its thread on the cleat, and lower the wand slowly.
- **Dialogic prompts:** "What is holding the clip up? What is pulling it down?", "Why did it fall at that gap and not before?", "Which sheets are made of the same stuff as the clip?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** set-up pictured; the order of sheet tests and the repeat count are the child's design.

## 4. Builds on
- **Branches from:** EM-1 (The Invisible Pull Maze): a magnet pulls steel through card across a gap; the pull falls off quickly with distance; only some metals are pulled. It also supplies the **magnet wand** (the year's single magnet, enclosed), which this episode reuses unchanged.
- **Earlier skills:** MS-1 measuring and reading a scale; EM-1's spacer-tile gap test.
- **Prerequisites for an optional entry:** EM-1 done and its magnet wand kept. Nothing else.
- **Why difficulty 2:** one new device: reading two positions on a scale and subtracting to get a gap, then repeating for a reliable value.

## 5. Episode premise
A neighbour's fridge-magnet trick, "the floating clip", turns up in the courtyard, and Pia wants to know how far the magic reaches. The children build a ruler tower with a sliding magnet to measure the gap. Full premise: `content/EM+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** one standard steel paper clip floats below the wand up to a gap of roughly 10–25 mm (it depends on the clip; the three repeats agree within about 2 mm); two clips chained float only to a smaller gap. Paper, card, plastic lid and aluminium foil in the gap change nothing; the steel jar lid makes the clip drop at once.
- **Designed expected failure (productive failure):** the foil is predicted to "block" and doesn't; the clip jumping up and sticking to the wand when the wand comes down too fast.

| symptom | cause | recovery |
|---|---|---|
| Clip jumps up and sticks to the wand | wand brought down too fast or too far | raise the carriage to a gap of about 30 mm, wind the thread on the cleat to pull the clip down, then lower the carriage slowly until the clip just lifts and floats |
| Clip swings and won't settle | thread not straight up under the wand centre | slide the base so the cleat sits under the wand's centre mark; wait 5 s before reading |
| Readings vary a lot | carriage moved in jumps, or read at a slant | raise 1 mm at a time; read the ruler at eye level; repeat three times and take the middle |
| Carriage slips down, or the ruler leans | wedge not pushed in | push the wedge into the carriage (or foot) slot against the ruler (adjustable feature); add a tape shim for a thin ruler |
| Wand tilts in the ring | wand head diameter varies by printer | use the S/M/L seat ring (Ø 32.2 / 32.5 / 32.8); one tape wrap round the head |
| Foot slides when the carriage moves | foot not taped down | two strips of tape over the foot bars onto the table |

## 7. Time
- **Printing:** ≈ 1.1 h, 33 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (60 g, 3.3 h) re-estimates to 75 g, 4.03 h; re-planned in the shrink pass (§8): a home-kit ruler is the column and its scale, the base shrinks to a taped-down foot, the sheet holder becomes card paddles. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - ruler foot with cleat: socket 42 × 11 × 25 (36 × 5 ruler slot), cross bar 120 × 14 × 6, arm 60 × 14 × 6, two Ø 8 × 12 cleat posts; volume ≈ 23.4 cm³, area ≈ 136 cm² → shell ≈ 11.6 cm³ → 17.3 g, 0.48 h
  - carriage: channel 42 × 11 × 30 on the ruler, 30 mm arm, seat ring Ø 36.5 / 32.5 × 12 with a 1.2 mm lip, pointer tab; volume ≈ 14.2 cm³, area ≈ 118 cm² → shell ≈ 10.0 cm³ → 13.5 g, 0.38 h
  - wedges (×2): 40 × 10 × 6 tapered → 2.5 g, 0.07 h
  - plate overhead (1 plate) 0.15 h. Total 33.3 g, 1.08 h (rounded to 33 g, 1.1 h); walls ≥ 1.6 mm on the socket, channel and ring, ≥ 1.2 mm on the lip.
- **Family session:** 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: check the wand cap is still glued; tie one clip to 20 cm of thread (double knot) and a second clip on a separate thread for the two-clip test; check the steel lid's edge; collect the five sheets.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Ruler foot with cleat | T-foot taped to the table: a socket that holds a 20–30 cm ruler upright (0 at the bottom), a cross bar, and an arm with a two-post thread cleat right under the wand's centre; centre mark | 120 × 74 × 25 | PLA (load-bearing, walls ≥ 1.6) | ruler slot 36 × 5 takes rulers 20–35 mm wide, 1.5–4 mm thick; wedge + tape shim |
| Carriage | C-channel that slides on the ruler; a seat ring on a 30 mm arm holds the EM-1 wand upright, head down, resting on a 1.2 mm lip (no clamp needed); a pointer at the lip's underside reads the ruler | 70 × 42 × 30 | PLA | seat ring S/M/L Ø 32.2 / 32.5 / 32.8 for the Ø 32 wand head; wedge + tape shim adjustable |
| Wedges (×2) | lock the carriage at any height and the ruler in the foot | 40 × 10 × 6 each | PLA | — |

All parts print flat, no supports, on one plate; every part is ≥ 40 mm. The ruler's own mm scale replaces the printed column scale; readings are subtracted, so where the ruler's zero sits does not matter.

Episode total: **≈ 33 g, ≈ 1.1 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 75.0 g, 4.03 h → 33 g, 1.1 h. Tried and kept: the printed 160 mm column with its raised scale (≈ 1.1 h) becomes a home-kit ruler standing in a printed socket, and its mm scale is the reading scale; the 150 × 100 lattice base becomes a T-foot taped to the table (the wand is light and sits only 45 mm in front of the ruler); the clamp ring becomes a seat ring with a lip, since the wand's own weight and the clip's pull both press it down; the sheet holder goes, and each test sheet is taped to the end of a 25 cm card strip (a paddle), which also keeps fingers 15 cm from the wand when the steel lid snaps up. Tried and rejected: dropping the foot (the ruler must stand square to the table and the cleat must sit exactly under the wand) and taping the thread to the table (the cleat is the only fine adjustment of the clip's height). Lost: the column's tactile 10 mm bars; a tape tab every 10 mm on the ruler edge gives back a touch mark. Under the design target.

**Home kit:** the EM-1 magnet wand (contains the year's single magnet); a 20 or 30 cm ruler (the column and its scale); steel paper clips ×2 (standard ≈ 33 mm); thread 2 × 20 cm; test sheets about 70 × 70 mm: paper, card, aluminium foil, a plastic lid, a steel jar lid, each taped to the end of a 25 × 3 cm card strip (paddle); pencil and paper; tape.

**Top-up:** none. The magnet is the one bought for EM-1 (€3.02, already counted). The source's six ring magnets (triage estimate €6) are **not** bought.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room.
- **Rule 18 (magnets, F10):** exactly one magnet, Ø 25 mm, enclosed in the glued EM-1 wand (120 mm long); no other magnet anywhere in the session. The adult checks the wand cap is intact before use. Keep the wand ≥ 10 cm from phones and bank cards, and away from anyone with a pacemaker or other implant. Steel objects (the lid) can snap to the wand: every test sheet goes in on its 25 cm card paddle, so fingers stay about 15 cm away.
- **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** paper clips (≈ 33 mm) are tied to thread by the adult and stay tied; they are counted out and back in. The steel lid's edge is checked by the adult (rolled edge, no burrs). The adult cuts the thread and foil. Printed parts ≥ 40 mm.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: magnet near phones/cards/implants, fingers between wand and lid (card paddles), clips as small parts. Adult: checks wand, ties clips, checks the lid, keeps phones away. Child: assembles the ruler tower and tapes the foot down, adjusts, measures, tests sheets, records. Younger children in the house: clips and wand stored in the wand's box straight after. Clean-up: count clips back, wand in its box (reused in EM-2 if not yet done).

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: forze, magnetismo, materiali magnetici e non; misurare e registrare; Matematica: misura, differenza, mediana di tre misure.
- **NGSS:** 3-PS2-3 (questions about magnetic interactions between objects not in contact); 3-PS2-4 (design problem with magnets, as a link); planning and carrying out investigations; constructing explanations (CER).

## 11. Licence provenance
- CAND-333: "'Tuneable' levitating pencil" workshop contribution (L. Dvořák, World Conference on Physics Education 2024; licence not stated), https://indico.cern.ch/event/1162407/contributions/5930470. Not an allowed licence: cited only.
- **Redesign from concept: no geometry, text or images copied.** The concept itself was changed (one enclosed magnet, floating clip) for rule 18; the ruler foot, carriage, cleat and card paddles are original, and the wand is the project's own EM-1 part.
