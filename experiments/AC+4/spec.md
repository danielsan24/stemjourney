---
exp_id: AC+4
code: AC+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Tubes That Sing When You Blow"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 45}
print_hours: 1.4
filament_grams: 43
mass_model: corrected
source_candidates: [CAND-465]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# AC+4 — Tubes That Sing When You Blow

## 1. Concept
Air rushing through a tube with ridges inside shakes into little swirls at each ridge, and those swirls make the tube's own air column sing; faster air picks a higher note of the tube, and a smooth tube stays silent.
- **6–8:** not a target band (see §2).
- **9–12:** A tube open at both ends has a set of notes (its fundamental and its harmonics, at about n × speed of sound ÷ (2 × length)). Ridges disturb the flow at a rate that grows with the air speed and falls with the ridge spacing; the tube sings the note whose rate is close to that disturbance. So the pitch climbs in **steps** (jumps between the tube's notes), not in a smooth glide; a smooth tube gives no regular disturbance, so it barely sounds; with no flow (far end blocked) there is no note at all.

Science note (judge M): the tube does not "make" new pitches from the ridges: the notes are the air column's own resonances (as with the straws in AC-1, but open at both ends); the ridges and the flow speed select which one. That is why the pitch jumps. The step pattern is the evidence for this.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may squeeze the bottle gently with an adult and say "high" or "low" | tests three tubes (smooth, 4 mm and 8 mm ridge spacing) at three blowing strengths; logs pitch steps with the phone app; does the blocked-end test |
| reading | (adult reads two captions to the sibling) | reads alone |
| steps the child does | (squeeze, listen) | roll own card mouthpiece; seat it in the tube socket; slide the paper liner in to make the smooth tube, and out again; blow soft / medium / hard; read the app; repeat with the squeeze bottle for a fair, repeatable puff; block the far end with a palm |
| prediction form | (say high or low) | sentence + reason: "Blowing harder will make the pitch __ (glide / jump / stay), because…" |
| why-it-works | — | Claim–Evidence–Reasoning using the step table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (glide or jump), Try It, Why It Works.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** the smooth control tube is blown first and stays silent; most children think it is broken. It is the control. Most also predict a smooth glide of pitch; the app shows steps.
- **Dialogic prompts:** "What's different inside the silent tube?", "Did the note slide or jump?", "What happens when no air can get out?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** the soft/medium/hard plan is given; the bottle-squeeze fair-test idea is left for the child to propose (helper tip).

## 4. Builds on
- **Branches from:** AC-1 (Straws that Sing): an air column has its own note; length sets it.
- **Earlier skills:** MS-1 fair comparison; reading a frequency app (also used in AC+2, but taught here from scratch).
- **Prerequisites for an optional entry:** AC-1 done. No printed part from it is needed.
- **Why difficulty 2:** one new device (frequency app reading, and organising a 3 × 3 table).

## 5. Episode premise
On windy nights the stairwell's ribbed ventilation hose moans in different notes. The children print ribbed tubes, and make one smooth with a paper lining, to find out what makes a tube sing. Full premise: `content/AC+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the smooth tube is almost silent; ridged tubes sing; blowing harder makes the note jump up in steps (for a 140 mm open tube, notes near about 1.2, 2.5 and 3.7 kHz); the closest-spaced ridges (4 mm) need less air speed than the 8 mm ones for the same step (expected trend; the prototype print must confirm that each tube sings: flagged in the triage). Blocking the far end stops the sound.
- **Designed expected failure (productive failure):** the smooth tube "doesn't work". It is the control that shows the ridges are needed.

| symptom | cause | recovery |
|---|---|---|
| Ridged tube silent too | air too slow, or leaking round the mouthpiece | seat the rolled-card mouthpiece firmly in the socket with one tape wrap (adjustable feature); blow a steady, stronger stream |
| Only a hiss | mouthpiece too narrow (squeezed flat) | re-roll the card to the socket's guide size (16 mm) and tape it |
| Readings messy | different puffs each time | use the squeeze bottle with the socket adapter: one firm squeeze = "hard", half = "medium" |
| Tube won't print cleanly inside | internal ridge overhang | ridges are printed as 45° saw-teeth (no flat overhangs); print vertically at 0.16 mm layers |
| App shows no clear peak | room noise, phone too far | phone 30 cm from the far end on the table; quiet room; read the tallest peak |

## 7. Time
- **Printing:** ≈ 1.4 h, 43 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (65 g, 3.6 h) re-estimates to about 81 g, 4.4 h: four 140 mm tubes whose 1.2 mm walls and ridges are solid shell. The smooth control is now the 4 mm tube with a rolled-paper liner slid inside over the ridges (same tube, same length: a fairer control than a second print); the 6 mm tube is dropped, because the promised trend is shown by 4 mm against 8 mm; the socket shrinks to Ø 22 and the adapter to Ø 26 × 42. Tube length, bore and notes are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - ridged tube 4 mm (×1): bore 16, wall 1.2, 140 long, 45° saw-tooth ridges 1.5 deep, socket Ø 22 × 15 on a Ø 26 × 2 flange; volume ≈ 15.6 cm³, area ≈ 197 cm² → 19.4 g, 0.54 h
  - ridged tube 8 mm (×1): the same with half as many ridges; volume ≈ 13.8 cm³ → 17.1 g, 0.48 h
  - bottle adapter (×1): Ø 26 cone into the bottle neck, Ø 16.4 spigot into the socket, 1.4–1.6 mm walls; volume ≈ 5.1 cm³ → 6.3 g, 0.18 h
  - plate overhead (1 plate, tubes upright) 0.15 h. Total 42.8 g, 1.35 h (rounded to 43 g, 1.4 h).
- **Shrink pass:** 81.2 g, 4.39 h → 43 g, 1.4 h (target met). Tried: paper liner as the smooth control, two ridge spacings instead of three, smaller socket and adapter. Not changed: the 140 mm length and 1.2 mm wall (they set the notes and are already the wall minimum).
- **Family session:** 9–12: 45 min (≤ 60).
- **Adult prep:** 10 min: install a free frequency app (no account), cut card strips 80 × 60 mm for mouthpieces, label each child's; cut one paper strip 140 × 45 mm for the liner.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Ridged tubes ×2 | Ø 16 mm bore, 140 mm long, wall 1.2 (not load-bearing); internal saw-tooth ridges 1.5 mm deep at 4 / 8 mm spacing; a Ø 22 socket on a 26 mm flange at the inlet carries the mouthpiece and steadies the vertical print; tactile dots for the spacing (1, 2) | Ø 26 × 140 each | PLA | socket fits a rolled-card mouthpiece (guide 16 mm) or the bottle adapter; tape wrap adjustable |
| Bottle adapter | cone that pushes into a 1.5 L bottle's neck at one end and into the tube socket at the other, for a repeatable squeeze | Ø 26 × 42 | PLA | cone fits 21–25 mm neck bores; tape wrap |

**Smooth control:** a paper strip 140 × 45 mm rolled and slid into the 4 mm tube so it lies flat over the ridges (taped seam), then pulled out again.

Episode total: **≈ 43 g, ≈ 1.4 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** card strips 80 × 60 mm, one per child (own mouthpiece); paper strip 140 × 45 mm (liner); empty 1.5 L plastic bottle ×1; tape; smartphone with a free frequency app; pencil and paper.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room.
- **Mouth contact (F18):** no printed part touches the mouth. Each child blows through their **own rolled-card mouthpiece** (thrown away after); or squeezes the bottle (no mouth at all). Mouthpieces are never shared.
- **Breath:** short blows with rests; stop if dizzy (sit down, breathe normally). Tubes are blown, never whirled (the source's whirling is removed: no swinging tube near faces).
- **Hearing:** tubes are moderate; never blow towards someone's ear.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none added. **Rule 20 (pressure):** none: the tube is open at both ends; the "blocked end" test is a palm held lightly for one second, and the bottle is squeezed by hand into an open tube, never sealed.
- **Rule 21 (small parts, tools):** all parts ≥ 35 mm. The adult cuts the card strips.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: dizziness from blowing, sharing mouthpieces. Adult: installs the app, prepares mouthpieces, watches for dizziness. Child: rolls own mouthpiece, blows or squeezes, reads, records. Younger children in the house: tubes are long and safe; mouthpieces go in the bin. Clean-up: wipe tubes dry, bin mouthpieces.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: suono, altezza; aria in movimento; Tecnologia: strumenti di misura digitali.
- **NGSS:** planning and carrying out investigations (control tube, one variable); analysing data (steps in a table); 4-PS4-1 (wave patterns); constructing explanations (CER).

## 11. Licence provenance
- CAND-465: "Whirly Tubes" (Science World, Vancouver; ©), https://www.scienceworld.ca/resource/whirly-tubes/; Purdue physics demo 4B-14 (licence not stated), https://www.physics.purdue.edu/demos/display_page.php?item=4B-14. Neither licence is allowed: cited only.
- **Redesign from concept: no geometry, text or images copied.** The printed ridged tubes, paper-liner control, socket and bottle adapter are original; the blown (not whirled) protocol is our own.
