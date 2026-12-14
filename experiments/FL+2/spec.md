---
exp_id: FL+2
code: FL+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Claw Game"
tier: optional
week: null
arc: 2
branches_from: FL-1
row: R02
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 60}
print_hours: 2.1
filament_grams: 65
mass_model: corrected
source_candidates: [CAND-021]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# FL+2 — The Claw Game

## 1. Concept
A water line between two syringes passes on a pull as well as a push, and a pair of levers turns the slave plunger's straight movement into jaws that close and grip.
- **6–8:** not a target band (see §2).
- **9–12:** Pushing the master raises the pressure in the line, so the slave plunger is pushed out and the jaws open. Pulling the master lowers the pressure in the line below the air pressure outside, so the outside air pushes the slave plunger in and the jaws close. Water barely squashes or stretches, so the slave follows the master millimetre for millimetre; a loose joint lets air leak in on the pull, and then the jaws go limp. The levers decide how far and how hard the jaw tips move.

Science note (judge M): the text says the outside air "pushes" the slave in during a pull; it never says the water "sucks". Two equal 10 ml syringes are used on purpose, so the ratio idea of FL+1 is not mixed in; this episode is about two-way transmission and linkages. The pull is limited (roughly 15 N for a 10 ml plunger) because the air outside can push only so hard; that limit is never reached by a hand pull in this build.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling can play the claw game once it is filled, using the LIFT syringe only while the older child works the GRIP syringe | fills and bleeds two lines, tests push vs pull, adjusts the jaw lever, plays and scores the claw game |
| reading | — | reads alone |
| steps the child does | (sibling) push/pull one plunger on a call | fill two lines under water; clip slaves into the claw head; check push opens / pull closes; choose the lever hole (short or long jaw lever); run 10 grabs and tally |
| prediction form | — | sentence + reason: "When I pull the master, the jaws will… because…" and "The long lever will grip harder / softer because…" |
| why-it-works | — | Claim–Evidence–Reasoning from the grab tally (lever hole · grabs tried · grabs held) |

## 3. Pedagogical devices used
- **POE:** predict whether a pull will do anything; observe the jaws; explain with "outside air pushes" (introduced MS-1).
- **CER (9–12):** from the 10-grab tally for each lever hole (introduced MC-1).
- **Productive failure:** the jaws close well on a push setup but go limp when the child pulls hard: air leaks in at a loose tube joint. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "What is pushing the slave back in?", "Where could air get in?", "What would happen if the lever were longer?"
- **Guess-then-Go:** before the first pull.
- **Guided discovery (faded):** filling is fully pictured; the lever choice is open ("find the hole that grips the cork without dropping it").

## 4. Builds on
- **Branches from:** FL-1 (water arc entry; equal amounts, working at a bowl).
- **Prerequisites for an optional entry:** FL-1 done; FL-3 (air squashes, water does not) and FL-4 (joined syringes) recommended and recapped in the booklet's four-picture "fill and bleed" box. Independent of FL+1: a family may do either or both. The two pivot pins are MC-1 axle pins, borrowed from the gear set and put back after.
- **Skills supplied by the branch station:** measuring the same amount; tidy water work with a bowl and towel.

## 5. Episode premise
At the corner shop a coin-free claw toy sits in the window, and Teo is sure its claw "only knows how to grab". In the Hum Room the children build a water claw on a gantry and find out whether a water line can pull as well as push. Full premise: `content/FL+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** push on GRIP opens the jaws, pull closes them; push on LIFT lowers the claw head, pull raises it. The slave follows the master with no lag when bubble-free. With the long jaw lever the jaws close further for the same pull and hold a cork; with the short lever they close less but more firmly on a bigger object.
- **Designed expected failure (productive failure):** after a strong pull the jaws go limp and bubbles appear at a joint: the pull lowered the line pressure and air leaked in where the tube was loose. Re-seating and tape-wrapping the joint, then refilling, fixes it.

| symptom | cause | recovery |
|---|---|---|
| Jaws go limp on a pull; bubbles stream in | loose tube on a nozzle lets air in when the pressure inside drops | Adult cuts 5 mm off the tube end; push fully on; one tape wrap; refill under water |
| Claw head drops by itself | LIFT line has a bubble, or the slide is too loose | Bleed the line; wrap one turn of tape round the head's slide tongue (adjustable feature) |
| Jaws don't close on the object | wrong lever hole for that object size | Move the link pin to the other lever hole; Try This Too compares both |
| Syringe pulls out of its clip instead of moving the claw | plunger head not seated in the flange slot | Re-seat the finger flange and plunger head; rubber-band strap |
| Carriage sticks on the skewer rail | first-layer lip or sleeve bore too tight | Adult trims the lip; use the L carriage variant |
| Grab scores vary wildly | different players, different objects | Fair test: same player, same object (a cork), 10 grabs per lever hole |

## 7. Time
- **Printing:** ≈ 2.1 h, 65 g on the corrected mass model (Q-009), 2 plates. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - A-frame sides (×2): printed flat, 4 mm thick: two 170 × 6 mm legs, a 115 × 8 mm foot bar, a 60 × 6 mm brace, a 34 × 22 mm head with two skewer holes 30 mm apart; volume ≈ 16.3 cm³, area ≈ 129 cm² each → 14.9 g each, 29.8 g, 0.84 h
  - carriage + vertical slide (×1): 50 × 40 × 2.5 windowed plate, two 40 mm skewer sleeves, 45 mm U-channel, LIFT cradle clip and flange slot; volume ≈ 13.6 cm³, area ≈ 144 cm² → 15.5 g, 0.43 h
  - claw head (×1): 55 × 35 × 2.5 windowed plate, slide tongue, GRIP cradle clip, flange slot, jaw pivot boss; volume ≈ 9.4 cm³, area ≈ 84 cm² → 9.4 g, 0.26 h
  - jaws (×2, one carries the 2-hole lever) and link: volume ≈ 4.2 cm³ per jaw, 1.0 cm³ lever, 1.6 cm³ link → 9.7 g, 0.27 h
  - plate overhead 2 × 0.15 h. Total 64.4 g, 2.10 h (rounded to 65 g, 2.1 h); walls ≥ 1.6 mm on legs, sleeves, cradles and pivots, ≥ 1.2 mm elsewhere.
- **Family session:** 9–12: 60 min (fill and bleed 15, push/pull test 10, lever test and claw game 25, CER 10). The adult pre-assembles the gantry and carriage (skewers and the two MC-1 pins) before the session so it fits the 60 min cap.
- **Adult prep:** 20 min: remove parts, trim lips, snip the points off two skewers, assemble the gantry and carriage, cut tubing (2 × 50 cm), set out bowl, towel and the prize tray.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Gantry sides ×2 | two slim A-frames printed flat; the head of each has two skewer holes 30 mm apart, so two home-kit skewers form the rail; feet sit outside a shoebox-lid prize tray and are taped down | 170 × 115 × 4 each | PLA (load-bearing ≥ 1.6) | skewer holes Ø 4.3 with a tape shim for thinner skewers |
| Carriage + vertical slide | two sleeves slide along the skewer rail by hand; carries a vertical slot in which the claw head rides; LIFT slave clip cradle on top; windowed plate | 50 × 40 × 45 | PLA | S/M/L sleeve bore on the skewers (+0.35/+0.45/+0.50); cradle S/M/L for the 10 ml barrel from the Week 1 syringe ladder (barrel outside 15.96–17.2 mm by brand); tape wrap as the adjustable feature |
| Claw head | slides in the carriage slot on a tongue (tape wrap adjusts friction); GRIP slave clip cradle; jaw pivot boss; windowed plate | 55 × 35 × 30 | PLA | cradle S/M/L as above |
| Jaws ×2 + link | two slim curved jaws on one pin with a lever that has a short (12 mm) and a long (20 mm) hole; a link from the slave plunger to the lever | 70 × 30 × 5 each | PLA | — |

**Reused from MC-1:** axle pins ×2 (jaw pivot and link-to-lever), borrowed from the gear set and put back after.

Episode total: **≈ 65 g, ≈ 2.1 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 90.0 g, 4.27 h → 65 g, 2.1 h (corrected model). Tried and kept: the 160 mm square rail replaced by two home-kit skewers (≈ 19 g saved); lattice gantry sides slimmed to 4 mm flat A-frames; carriage and claw head windowed, with clip cradles; the four printed snap pins replaced by two borrowed MC-1 axle pins; the wedge dropped (a tape wrap is the adjustable feature); 2 plates. Under the 72 g / 3.6 h target; push/pull test, lever holes and claw game unchanged.

**Home kit:** 2 wooden skewers at least 25 cm long (points snipped off by the adult) as the rail; needle-free syringes 10 ml ×4 (two masters, two slaves); flexible tubing ≈ 100 cm (two 50 cm lengths, cut by the adult); rubber bands ×4; tap water in a bowl; towel; tape; a shoebox lid as the prize tray; grab objects ≥ 30 mm: a cork, a bottle-cap-sized foil ball (≥ 30 mm), a yoghurt pot, a 40 mm rolled-paper ball; pencil and paper (tally).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** tap water only; nothing is drunk; no chemicals, heat, lasers, mirrors or balloons. Printing adult-only, ventilated room, children away from the running printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none.
- **Rule 20 (pressure):** two open lines of hand-pushed bought syringes and tubing. Pressure (push) or lower pressure (pull) exists only while the child moves the plunger; no syringe is plugged, nothing is pumped or stored; printed parts are the linkage only. Nozzles are aimed at the bowl while connecting.
- **Rule 21 (small parts, tools, moving parts):** all printed parts ≥ 30 mm; all grab objects ≥ 30 mm. Pinch points at the jaws and the slide: the claw is worked only from the master syringes; the jaw tips are rounded and stop 8 mm apart; fingers stay out of the tray while the claw moves. Adult cuts the tubing, snips the skewer points and fits the two MC-1 pins.
- **Water (F16):** bowl and towel; adult supervises filling; empty syringes and tubes into the bowl and the bowl into the sink after use.
- **Rule 22 (Grown-up check):** hazards: squirts from a loose tube, pinch points, small-part caution (the two MC-1 pins) for under-3s. Adult: prints, cuts tubing, pre-assembles the gantry, supervises filling. Child: fills, bleeds, tests, adjusts the lever, plays, records. Younger children in the house: the two pins go back in the MC-1 gear box. Clean-up: push water out, dry, store.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: proprietà di liquidi e aria (aria comprimibile, acqua quasi incomprimibile); Tecnologia: realizzare un oggetto, descriverne funzione e struttura, riconoscere difetti e proporre miglioramenti.
- **NGSS:** developing and using models; planning and carrying out investigations (10-grab fair test); constructing explanations (CER); 3-5-ETS1-3 (improve a model by fair tests).

## 11. Licence provenance
- CAND-021 (seed, "Hydraulic Claw"): a chipboard kit with six syringes; no URL in the research seed; licence not verified, treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The gantry claw game, the two-hole jaw lever and the push/pull test are original; snap pins follow the project's MC-1 standard.
