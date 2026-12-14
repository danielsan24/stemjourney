---
exp_id: MA+2
code: MA+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Two-Arm Drawing Machine"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 55}
print_hours: 1.5
filament_grams: 48
mass_model: corrected
source_candidates: [CAND-020]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MA+2 — The Two-Arm Drawing Machine

## 1. Concept
Two turning wheels push two linked arms, and the pen where the arms meet traces a closed pattern that repeats only when both wheels have made whole turns at the same moment; changing the gear ratio changes how long it takes to repeat and how complicated the pattern is.
- **6–8:** When both wheels turn at the same speed, the pen draws one loop over and over; when one wheel is faster, the pen draws a curly pattern that takes longer to come back to the start. Moving the arm to a different hole makes the pattern bigger or smaller.
- **9–12:** One crank turn of the 15-tooth driver turns a 45-tooth wheel ⅓ of a turn and a 30-tooth wheel ½ a turn. The pen is back where it started only when both wheels have done whole turns: after 6 crank turns (45T: 2 turns, 30T: 3 turns). With two 45T wheels the pattern closes after 3 crank turns.

Science note (judge M): the closing rule is exact counting (least common multiple), the same counting as the gear ratio in MC-1. Small play in the pivots makes the lines a little fuzzy, but it does not change when the pattern closes.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | assembles the arms on the pre-set gear bar, cranks slowly, chooses arm holes, compares two drawings | sets up both gear ratios, predicts and counts crank turns until the pen comes back, records pattern features (loops, closing turns) for each setup |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 tape the paper on; 2 pin the two arms onto the wheels' crank holes; 3 join the arms with the pen holder; 4 marker in; 5 crank slowly; 6 move one arm to the "far" hole and draw again | as 6–8, plus: change the right wheel from 45T to 30T (move its pin to the "30" hole), mark the start dot, count crank turns until the pen is back on the dot, fill in a table (wheels · predicted turns · counted turns · lobes) |
| prediction form | pick a picture: "circle / egg / curly flower" for the 45–45 setup; "bigger / smaller" for the far hole | sentence + reason: "With 45 and 30, the pen will come back after __ crank turns, because…" |
| why-it-works | contrast picture: same-speed wheels → one loop; different-speed wheels → flower + ≤ 2 sentences | Claim–Evidence–Reasoning using the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment, Try It (draw and count), Why It Works. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** cranking fast lifts the pen and jerks the arms; the first drawing is a scribble. Slow, steady cranking with the paper taped flat gives clean lines. 9–12 children usually predict "3 turns" for the 45–30 setup (copying the 45–45 result); it takes 6.
- **Dialogic prompts:** "Which wheel is faster?", "When will both wheels be back where they started?", "What changed when you moved the arm?"
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** 45–45 pictured; the 45–30 setup and the "far hole" are partly open.

## 4. Builds on
- **Earlier episodes:** MA-1: shapes traced by turning things, and the idea that where the axle sits changes the path (the bob). MC-1: the gear set, axle pins, ratio by counting. MA-2 (if done) draws with a wheel inside a ring; this machine draws with linked arms, so the patterns differ; not required.
- **Prerequisites for an optional entry:** MC-1 and MA-1 done; the MC-1 gears (15T, 30T, two 45T: the second 45T is printed here) and pins at hand. Recap in the booklet: "Your gears from Gear Teeth Count drive the two arms. Line up the arrows with the start marks."

## 5. Episode premise
On the Hum Room's wall hangs a faded paper covered in looping flowers, signed with a date and "drawn by a machine". Pia wants a machine that draws by itself. The children print a gear bar where two gear wheels push two arms holding one pen. Full premise: `content/MA+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** 45–45: a single smooth closed loop (egg-like), drawn over itself every 3 crank turns. 45–30: a looping flower that closes after 6 crank turns. Far hole: the same shape, bigger and stretched.
- **Designed expected failure (productive failure):** the first fast-cranked drawing is a scribble; the 9–12 "3 turns" prediction for 45–30 fails.

| symptom | cause | recovery |
|---|---|---|
| Scribbled, jerky lines | cranking too fast; pen bouncing | crank slowly, one turn every 3 seconds; press the pen holder's weight (a snail block, MS-1) on top |
| Pen doesn't touch the paper | paper not flat or holder too high | tape all four paper corners; slide the holder's height wedge down (adjustable feature) |
| Arms jam at one point of the turn | arm holes chosen too far apart; arms can't reach | use holes marked with the same symbol on both arms; the booklet shows three working pairs |
| Wheels skip teeth | pin in the wrong hole | use the holes labelled with the gear's tooth number |
| Pattern drifts and never closes | an arm pivot slipping off the crank hole | push the pivot pins fully in; tape shim if loose |

## 7. Time
- **Printing:** ≈ 1.5 h, 48 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (68 g, 3.3 h) re-estimates to about 85 g, 4.0 h, most of it in the 170 × 160 lattice drawing board. The board becomes a narrow gear bar taped onto a cardboard sheet that also carries the paper; the arms slim to 10 × 4 mm; the pen holder loses its tray (the snail block sits on its flat top). Gears, ratios, arm holes and closing counts are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - gear bar (×1): 165 × 24 × 6 open frame, two 4 mm rails, snap bosses Ø 18 at the 15T centre, the left and right 45T holes (60 mm) and the right "30" hole (45 mm, merged with the right boss), two 2 mm tape tabs; volume ≈ 14.4 cm³, area ≈ 124 cm² → 14.0 g, 0.39 h
  - second 45T gear (×1): reprint of the MC-1 45T as built (`check_mesh.json`: 15.0 g) → 15.0 g, 0.42 h
  - arm (×2): 150 × 10 × 4 with six Ø 4.5 holes; volume ≈ 5.6 cm³, area ≈ 46 cm² → 5.3 g, 0.15 h each
  - arm pivot pin (×2): Ø 4.3 × 32 shoulder pin with a Ø 10 head; volume ≈ 0.7 cm³ → 0.8 g, 0.02 h each
  - pen holder (×1): split collar Ø 21 × 18, two pivot lugs, height wedge, flat 30 × 20 top; volume ≈ 8.2 cm³, area ≈ 56 cm² → 6.8 g, 0.19 h
  - plate overhead (1 plate) 0.15 h. Total 47.9 g, 1.49 h (rounded to 48 g, 1.5 h); walls ≥ 1.6 mm on the bar, bosses and pins (load-bearing), ≥ 1.2 mm elsewhere.
- **Shrink pass:** 85.0 g, 4.03 h → 48 g, 1.5 h (target met). Tried: gear bar on home cardboard instead of a lattice board, slimmer arms, holder without its tray, reuse of all MC-1 gears and pins. Kept printed: the second 45T (the 45–45 same-speed setup needs two equal wheels) and the bar, whose hole spacing sets the gear mesh.
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 55 min (≤ 60).
- **Adult prep:** 10 min: trim lips; tape the gear bar along one edge of a cardboard sheet (≥ A4, from a box) and tape A5 paper in front of it; set the 15T driver and two 45T wheels (6–8); find markers.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built (boss depth copied from the MC-1 board so its snap pins hold), then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Gear bar | open frame with snap bosses: centre hole for the 15T driver; left and right holes at 60 mm (45T) and a right "30" hole at 45 mm; start marks; two tape tabs to fix it on a cardboard sheet, with the paper taped in front | 165 × 24 × 6 | PLA | pins S/M/L as MC-1 |
| Second 45T gear | same as the MC-1 45T (module 2), with a 4.5 mm crank hole at r = 30 | Ø 94 × 6 | PLA | — |
| Arms ×2 | 150 mm flat arms with a pivot hole at one end and five pen-end holes (every 10 mm, symbols ○ △ □ ◇ ☆) | 150 × 10 × 4 | PLA | — |
| Arm pivot pins ×2 | shoulder pins Ø 4.3 into the 4.5 mm crank holes (free turning), 35 mm long with a head | 35 × Ø 10 | PLA | S/M 4.2 / 4.3 mm |
| Pen holder | joins the two arms on one pivot; a split collar that grips a marker (S/M/L 9 / 11 / 13 mm) with a tape shim; a height wedge (adjustable feature); a flat top for a snail block as weight | 45 × 30 × 35 | PLA | S/M/L for the family's marker |

Reused: MC-1 15T, 30T and 45T gears, three axle pins, crank knob; one MS-1 snail block (pen weight).

Episode total: **≈ 48 g, ≈ 1.5 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** paper A5/A4 ×4; cardboard sheet ≥ A4 (from a box) as the drawing base; tape; markers ×2 colours; pencil.

**Top-up:** none. (The source's bolts and washers are replaced by printed pins.)

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards; markers are ordinary washable markers. Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **Water:** none.
- **Rule 21 (small parts, rotating parts):** smallest parts: arm pivot pins 35 mm, MC-1 crank knob 35 mm (≥ 30 mm). Pinch points at the three gear meshes: hand-cranked slowly by the knob only, fingers off the teeth; the arms move slowly over the paper area only. No tools.
- **Rule 22 (Grown-up check):** hazards: fingertip pinch at the gears; small-part caution for under-3s (pins and knob in the lidded box); marker on clothes. Adult: tapes the gear bar to the card, sets the gears, checks pins. Child: assembles arms and pen, cranks, counts, compares. Clean-up: caps on markers; gears back in the MC-1 box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica: multipli e minimo comune multiplo (9–12), simmetrie e figure; Tecnologia: meccanismi e loro funzionamento; Arte e immagine: produrre immagini con strumenti diversi.
- **NGSS:** developing and using models; using mathematics (common multiples); planning and carrying out investigations (one change per drawing); constructing explanations (CER).

## 11. Licence provenance
- CAND-020 (seed SEED-020, research report part 1 §3, "Mathematical Drawing Machine"): no URL recorded in the seed; licence "see seed source", not verified; treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The two-crank linked-arm drawing machine is a generic mechanism; the gear bar, arms, pins and holder are original and run on the MC-1 gear standard.
