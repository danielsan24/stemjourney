---
exp_id: OP+2
code: OP+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Rainbows Inside Plastic"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.9
filament_grams: 38
source_candidates: [CAND-013]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+2 — Rainbows Inside Plastic

## 1. Concept
Clear plastic that is stretched or squeezed changes polarised light differently for each colour, so between two crossed polarisers its hidden stresses show up as coloured bands that crowd together where the stress is biggest.
- **6–8:** Between the dark-window filters, clear plastic lights up in rainbow stripes; when we pull it, the stripes move and squeeze together, and they bunch up where the plastic is about to tear.
- **9–12:** Stressed plastic splits polarised light into two parts that travel at slightly different speeds; after the second polariser, some colours cancel and others pass, depending on the stress and thickness. More stress gives more coloured bands (fringes), so counting fringes is a way to "see" force; the bands crowd round a notch, where engineers would expect a crack to start.

Science note (judge M): the colours are not "light trapped in the plastic" and not a property of the polariser; they appear only with polarised light and a stressed or layered clear material. Unstretched cling film and single-layer tape show little colour; stacking layers of tape shows that thickness matters too. The 9–12 explanation stays qualitative ("two parts, slightly different speeds"); no formula is given.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | looks at clear things between the phone screen and the viewer ring; pulls the stretch clamp one click at a time; makes tape-layer pictures | the same, plus counts fringes at each clamp step, compares a strip with and without a notch, and maps where the bands crowd |
| reading | read-aloud by the adult | reads alone |
| steps the child does | lay a clear lid on the window frame, look through the ring, turn to dark; clamp a cling-film strip, click it longer; stick 1, 2, 3 layers of tape on a lid | the same, with a table (clamp click · fringes counted), a notch test and a sketch of the band map |
| prediction form | pick a picture: plain / one colour / rainbow stripes | sentence + reason: "When I stretch it two more clicks, the number of bands will… because…" |
| why-it-works | contrast picture: crossed filters dark with nothing between, rainbow with stretched plastic + ≤ 2 sentences | Claim–Evidence–Reasoning from the fringe table and the notch map |

## 3. Pedagogical devices used
- **POE:** predict plain or colours, observe, explain (introduced MS-1).
- **CER (9–12):** from the fringe count (introduced MC-1).
- **Productive failure:** the first look is with the filters lined up (bright): the plastic looks plain and children conclude "nothing happens". Turning the ring to dark first makes the colours appear. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "Where do the stripes crowd?", "What changed when you clicked?", "What would happen with more layers of tape?"
- **Guess-then-Go**, **Best Wrong Guesses** (introduced OP-1).
- **Guided discovery (faded):** the tape-art step is open ("make a picture that shows three different colours").

## 4. Builds on
- **Branches from:** OP-1 (light in straight lines; the phone screen as a safe light source).
- **Prerequisites for an optional entry:** OP-1 done, and OP+1 (which supplies the viewer ring, window frame and polarising film discs and the "turn to dark" skill). A family that skipped OP+1 prints its ring and frame (1.6 h, in its spec) and buys the €4 film sheet listed there and cuts its discs (print total then ≈ 3.5 h, 70 g, still within the caps); the booklet recaps "turn the ring until the screen is darkest" in one picture.
- **Skills supplied by the branch station:** careful looking with the screen as light; estimate, then count.

## 5. Episode premise
Pia's clear plastic ruler, seen through the OP+1 filter ring against Mira's phone, is full of rainbow stripes, and they bunch up next to a crack. The children build a stretching clamp to find out where stripes come from. Full premise: `content/OP+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the ring turned to dark, clear lids and bottle strips show coloured bands, especially near moulded edges; stretching a cling-film strip in the clamp makes new bands appear and move; bands crowd round a notch; 1, 2 and 3 layers of tape show three different colours.
- **Designed expected failure (productive failure):** looking with the filters lined up (bright view) shows almost nothing; turning to the dark position makes colours appear. Second: thick cloudy plastic (a milk bottle) shows nothing because it scatters light; only clear plastic works.

| symptom | cause | recovery |
|---|---|---|
| No colours at all | filters lined up (bright view) or phone light not polarised | Turn the ring to the darkest position first; if the phone is not polarised, use disc 2 in the window frame (as in OP+1) |
| Strip slips out of the clamp | jaws not closed on the strip | Fold the strip end over twice; push the jaw wedge in (adjustable feature) |
| Cling film tears at once | stretched too fast | One click at a time; use a 2-layer strip |
| Cloudy grey only | plastic not clear (milk bottle, frosted lid) | Use clear drinks-bottle strips, clear lids or tape |
| Fringe counts differ each time | counting across different places | Count along the printed centre line on the clamp's window only |

## 7. Time
- **Printing:** ≈ 1.9 h (estimate), 38 g (stretch clamp and specimen tray; the ring and frame come from OP+1).
- **Family session:** 6–8: 40 min; 9–12: 50 min.
- **Adult prep:** 10 min: cut two 20 × 100 mm strips from a clear drinks bottle and cut a 5 mm notch in one; cut cling-film strips; set the phone to a white page.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Stretch clamp | open frame that sits on the window frame; one fixed jaw and one sliding jaw on a toothed rack that clicks in 2 mm steps; a viewing window with a printed centre line | 150 × 50 × 15 | PLA | jaw wedge is the adjustable feature for strip thickness |
| Jaw wedges ×2 | press the strip into each jaw | 35 × 10 × 6 | PLA | — |
| Specimen tray | shallow open tray that holds a lid, a strip or a tape picture flat over the window frame | 90 × 90 × 6 | PLA | — |
| (reused) viewer ring and window frame with film discs | from OP+1 | — | — | — |

**Home kit:** a smartphone (white screen; torch not used); clear plastic drinks bottle (adult cuts strips); clear yoghurt-pot lid or clear food-tray lid; cling film; clear sticky tape; scissors (adult; 9–12 child-safe scissors for tape, adult present); pencil and paper.

**Top-up:** none new; the polarising film is shared with OP+1 (€0.00 here; the €4.00 sheet is booked in `experiments/OP+1/topups.csv`). See `experiments/OP+2/topups.csv`.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers, glass mirrors, microbes or balloons. Never look at the sun with or without the filters (crossed-out sun symbol). Printing adult-only, ventilated room, children away from the running printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries, light):** the phone screen only; the torch is not used. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** cut bottle plastic has sharp edges: the adult cuts the strips and runs a strip of tape along each long edge; children handle strips by the taped edges. Cutting stays with the adult (9–12 may cut tape with child-safe scissors, adult present). Printed parts ≥ 35 mm. A stretched strip can snap: stretch one click at a time, faces away from the clamp.
- **Rule 22 (Grown-up check):** hazards: sharp bottle edges (adult cuts and tapes), scissors, the sun. Adult: cuts strips, sets up the phone, supervises. Child: places specimens, clicks the clamp, looks, counts, records. Younger children in the house: film offcuts and cut plastic go straight into the recycling. Clean-up: recycle strips; store ring, frame and clamp together.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: la luce; proprietà dei materiali (elasticità, trasparenza); Tecnologia: osservare oggetti e materiali, riconoscerne difetti.
- **NGSS:** planning and carrying out investigations; analysing data (fringe counts); constructing explanations (CER); developing models; link to engineering (finding weak spots, 3-5-ETS1).

## 11. Licence provenance
- CAND-013 (seed, "Colorful Stress Patterns"): no URL in the research seed; licence not verified, treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The click-rack stretch clamp, specimen tray and tape-layer test are original.
