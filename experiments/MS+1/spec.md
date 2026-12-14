---
exp_id: MS+1
code: MS+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Swinging-Pointer Scale"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.2
filament_grams: 44
source_candidates: [CAND-214]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+1 — The Swinging-Pointer Scale

## 1. Concept
A pointer arm with a fixed counterweight on a pivot swings further for a heavier load, so marking where known loads send it (calibrating) turns it into a scale that reads weight in one go, without moving blocks.
- **6–8:** We hang 1 block, then 2, then 3, and draw a line where the pointer stops each time; then a mystery thing points "between 2 and 3 blocks".
- **9–12:** The load's turning effect is balanced by the counterweight's; as the arm tilts, the counterweight swings out further from the pivot and pushes back harder, so each extra block moves the pointer a little less and the marks crowd together. That is why the scale must be calibrated, not drawn with a ruler.

Science note (judge M): the pointer balance compares turning effects about a pivot (load × sideways distance vs counterweight × sideways distance). The uneven spacing is real and expected (the marks follow a curve, not a ruler); the text never says the scale is "wrong". It measures weight; on Earth that tells us mass, as the kitchen scale does.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | hangs the pan, adds snail blocks one at a time, draws a pencil tick for each on the scale strip, weighs two mystery objects in "blocks" | does the same, then calibrates in grams (block mass from the kitchen scale), measures the gap between ticks, adds a block to the counterweight and re-calibrates |
| reading | read-aloud by the adult | reads alone |
| steps the child does | hang the arm on the pin; check the pointer sits on "0" (slide the trim rider); hang the pan; add 1 block, wait, draw tick "1"; repeat to 5; weigh a mystery thing | the same plus: write the gap (mm) between ticks; table: blocks · grams · tick gap; Try This Too with a heavier counterweight |
| prediction form | pick a picture: ticks evenly spaced / ticks getting closer / ticks getting further apart | sentence + reason: "The gap between tick 4 and tick 5 will be bigger / the same / smaller than between 0 and 1, because…" |
| why-it-works | contrast picture: the counterweight close to the pivot line (empty) and swung out (loaded) + ≤ 2 sentences | Claim–Evidence–Reasoning with the tick-gap column |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (tick spacing), Try It (calibrate), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the tick-gap table. Introduced in MC-1.
- **Productive failure:** most children predict evenly spaced ticks "like a ruler"; the ticks crowd towards the end. Also a designed first try with the pointer not zeroed.
- **Dialogic prompts:** "Where is the counterweight now?", "Why did this block move it less?", "How could we weigh heavier things?"
- **Guided discovery:** zeroing and the first tick are pictured; the rest of the calibration is "carry on the same way".
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1 (branch station): the equal-arm balance, zeroing with the trim rider, the 10 snail blocks as identical units, and the pan with bail. Here one pan and a counterweight replace the second pan, and the counting becomes a printed scale.
- **Prerequisites for an optional entry:** MS-1 done. Needed from it: one pan with bail, the trim rider and the 10 snail blocks (reused, not reprinted), and the zero-first habit. Recap in the booklet: "Last time we made both pans level before weighing. Today we make the pointer sit on 0 first."
- **Parts made here for later:** none.

## 5. Episode premise
The building's post table is full of letters and small parcels, and the post lady asks whether each one is "light" or "heavy" without a kitchen scale handy. Moving blocks on the balance takes ages. The children print a swinging-pointer scale that reads a weight in one go, once they have taught it with blocks. Full premise: `content/MS+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** each added block swings the pointer further, but by less each time: the first tick gap is about twice the fifth (geometry of the design: counterweight arm 50 mm, load notch 70 mm, counterweight ≈ 30 g, blocks ≈ 5 g each). A mystery letter or a pencil reads between two ticks. 9–12: with an extra block on the counterweight, the ticks are closer together but the scale reaches further (more range, less detail).
- **Designed expected failure (productive failure):** Teo hangs the pan and starts before zeroing; the pointer already sits past "0" with nothing in the pan, so all his ticks are shifted. Zeroing with the rider fixes it. Then the ticks crowd, against the "ruler" prediction.

| symptom | cause | recovery |
|---|---|---|
| Pointer doesn't come back to the same place | Pivot pin too tight (friction) | Swap to the S pin (MS-1 S/M/L convention); tap the stand lightly before reading |
| Pointer keeps swinging | Reading too early | Wait until it stops; count slowly to 3 |
| Every tick is shifted | Not zeroed with the empty pan on | Hang the empty pan, slide the trim rider until the pointer is on 0, then start |
| Pointer hits the end stop at 4 blocks | Load too heavy for this counterweight | Clip one block into the counterweight pocket (Try This Too) and re-calibrate |
| Pan swings and touches the stand | Stand not level / pan bail not in the notch | Seat the bail in the notch; put the stand on a flat table |
| Mystery object reads past the last tick | Heavier than 5 blocks | Recalibrate with more blocks or the heavier counterweight; never guess past the last tick |

## 7. Time
- **Printing:** ≈ 2.2 h (estimate).
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: assemble the stand, check the pointer swings freely, tape a blank paper strip on the scale arc, weigh 5 snail blocks on the kitchen scale (9–12).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Stand | upright with a pivot boss, a 100° scale arc (raised edge to tape a paper strip on), end stops, wide foot | 160 × 120 × 50 (lattice) | PLA (load-bearing) | — |
| Pointer arm | L-shaped arm: 70 mm load arm with a V-notch matching the MS-1 beam notch (for the pan bail), 50 mm counterweight arm, 110 mm pointer; trim rider runs on the load arm | 120 × 110 × 6 | PLA | — |
| Counterweight head | solid block on the counterweight arm with a pocket that takes one snail block (Try This Too) | 40 × 34 × 16 | PLA, 100 % infill | — |
| Pivot pin | MS-1 D-section pin standard, 40 mm, split tail | 40 × 12 × 7.8 | PLA | S / M / L = 5.45 / 5.60 / 5.75 mm (as MS-1) |

**Reused from MS-1:** pan with bail ×1, trim rider ×1, snail blocks ×10.

**Home kit:** paper strip (scale), tape, pencil, ruler (9–12), kitchen scale (adult, 9–12), mystery objects ≥ 30 mm: a letter or envelope, a pencil, a cork, a teaspoon, a folded sock.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards. Printing adult-only, ventilated; children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** all parts ≥ 30 mm (snail blocks 30 mm; pin 40 mm). Mystery objects are ≥ 30 mm; no coins are used. The swinging pointer is light and stops at the end stops. No tools in the session; the adult cuts the paper strip.
- **Water, rotating or launched parts:** none.
- **Rule 22 (Grown-up check):** hazards: a tipping stand if overloaded (end stops and wide foot; max 6 blocks); small-part caution for under-3s (keep blocks and pin in the box). Adult: assembles, weighs blocks (9–12), asks "where is the counterweight now?". Child: zeros, calibrates, weighs, explains. Clean-up: blocks counted back (10), pin and pan stored with the MS-1 balance.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: "osservare, utilizzare e, quando è possibile, costruire semplici strumenti di misura … imparando a servirsi di unità convenzionali"; Matematica (misure, relazioni): confrontare e ordinare, leggere una scala.
- **NGSS:** planning and carrying out investigations (calibration); analysing and interpreting data (tick gaps); using mathematics; constructing explanations (CER); 3-5-ETS1-3; K-2-ETS1-1 (a tool designed for a problem).

## 11. Licence provenance
- CAND-214: "Postal balance", https://www.arvindguptatoys.com/toys/postalbalance.html — licence not stated on the page; treated as not allowed (read for understanding, cited by URL).
- **Redesign from concept: no geometry, text or images copied.** Stand, pointer arm and counterweight are original; the pan, pin and rider follow our own MS-1 standard. No person's or brand name appears in the title or child-facing text.
