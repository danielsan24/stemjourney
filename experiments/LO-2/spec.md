---
exp_id: LO-2
code: LO-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Counting Without Fingers"
tier: core
week: 44
station: 35
next_station: 36
arc: 6
row: R12
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 55}
print_hours: 1.6
filament_grams: 51
mass_model: corrected
source_candidates: [CAND-402]
licence_provenance: redesign-from-concept
status: spec-r9
---

# LO-2 — Counting Without Fingers (stage 1, build run 9)

Pages: 14 (page ladder: adult 314.2 mm, instructions 692.4 mm)

## 1. Concept and the one variable
- **Concept (one sentence):** four wheels that only show 0 or 1 can count every number from 0 to 15, because each wheel changes half as often as the one before it, so alone they are worth 1, 2, 4 and 8.
- **The one thing the child changes:** the number of crank turns (0 to 16), one full turn at a time; the child reads the four wheels after each turn.
- **Not a measured quantity:** the result is a count of turns, set by the gearing, the same in every home. There is no `model.py`/`expected.md` (GUIDANCE §5.6 applies to measured quantities); the counts were checked with a step simulation of the counter (`scratch/LO-2/s1-r9-LO-2/count.py`), listed in `contract.model_checks`.
- **6–8:** not a 6–8 episode (JOURNEY §4: the 6–8 alternative in week 44 is Optional LO+4). Sibling role only: a younger child turns the crank one turn at a time and says "one!" while the older child reads.

## 2. The answer
- **Result (one sentence):** wheel 1 changes every turn, wheel 2 every 2 turns, wheel 3 every 4, and wheel 4 first shows 1 after 8 turns; 1 0 1 1 is turn 11, 1 1 1 1 is turn 15, and turn 16 is 0 0 0 0 again.
- **Give-away words and readings (`answer.tokens`):** "8 turns", "turn 8", "every 2 turns / every 4 turns", "double", "twice as slow", "half as often", "1, 2, 4, 8", "worth 8", "place value", "binary", "base 2", "1011 is 11", "eleven" with the tin. Allowed from page 11 on.
- **Neutral part names:** base, crank, wheel 1 to wheel 4 (named by the step number 1–4 they sit on, nearest the crank first). **Changed from the prepared spec:** the moulded place-value labels "8 4 2 1" beside the pointers are removed; they stated the answer. The child finds the values from the table (page 10).
- Pages 7–10 may show: the parts, the steps, empty tables, the tin's dark/light circles; never a filled table row past turn 0.

## 3. Pedagogical devices and difficulty
- POE (guess cards → count to 16 → explain), 5E spine, CER (9–12 Logbook), dialogic prompts, guided-discovery fading (the rule is found from the child's own table).
- **Productive failure:** wheels put on "as they come out of the bag" may start on 1. In the comic, Pia rushes; wheel 3 starts on 1, and wheel 4 shows 1 after only 4 turns, which seems to prove Mira's guess. Teo spots that the start was not 0 0 0 0; they set all to 0 and count again: 8 turns. Modelled (step simulation): a start of 0 1 0 0 gives wheel 4 at turn 4, every time; a true start gives turn 8, every time. The pattern (Mira's guess looks right only from a wrong start) holds in every case, because the count has no noise. Verdict: clear.
- **Difficulty: 2, unchanged.** No new method: counting turns (MC-1), codes as numbers (LO-1), 2 × 2 × 2 × 2 paths (MA-3). The 17-reading table is longer than earlier tables but uses only reading 0/1; comparable to MA-3 (difficulty 2).

## 4. Builds on
MC-1 (a full turn of a gear; counting turns), LO-1 (a symbol stands for a number), MA-3 (two ways at every pin: 2 × 2 × 2 × 2 = 16 paths). **Recall (page 5):** "At every pin on the lentil board, a lentil went one of two ways." Next Pull towards PL-2 (station 36, the sundial).

## 5. Story need (premise: `content/LO-2/premise.md`)
- **Problem:** in Signora Rosa's box of old clock-shop wheels there is a small locked tin with a two-number dial. Its tag says only: "The number is what the wheels say", with four circles: dark, light, dark, dark. Rosa never knew what it meant.
- **Resolved by:** the child's own table: dark = 1, so the circles read 1 0 1 1, which the counter reaches at turn 11. The dial opens at 11 (page 12). Without the counting experiment the circles cannot be turned into a number.
- **Set-ups:** the tag with four circles (page 4, again on page 9 step 12); "a dark circle is 1, a light one is 0" (page 5); the dial has two number wheels, 0 to 9 each (page 4).
- **Three guesses (page 6; surface reasons, never the mechanism):**
  - Teo: "After 1 turn. They are all the same wheel, so they all change together." (wrong)
  - Mira: "After 4 turns, because there are 4 wheels." (wrong; Best Wrong Guesses)
  - Pia: "After 8 turns. Wheel 4 sits on the highest step, the furthest from the crank." (right; the reason is a surface feature)

## 6. Measurement procedure
No length is measured. Start reference: every wheel shows 0 at the arrow cut in its pin top and the crank arrow is at the dot. End reference: the crank arrow back at the dot = one turn. Tool: the counter. The child turns and reads; the child writes 0/1 in the table after each turn. Numbers the adult is told: 8, 11, 15, 16 (turns), in `contract.measurements`.

## 7. Time and mass (model estimates, never "tested")
- **Printing (stage 2A as built, `experiments/LO-2/cad/check_mesh.json`, model estimate, no slicer):** about 1.6 h, about 51 g, 1 plate (light tier: ≤ 72 g, ≤ 3.6 h). A1 mini: native fit.
  - base: open plate 122 × 100 × 3 mm with windows; five **printed-in axles**: crank axle Ø 8 then Ø 6, wheel axles Ø 8 on Ø 10 columns; steps (wheel bottoms) 6 / 11 / 16 / 21 mm; numbers 1–4 on the rim beside each wheel, a crank dot on the front rim, a reading arrow cut in each wheel-axle top (points at the child): ≈ 24.7 g, 0.69 h.
  - wheel (×4, identical, 42.6 × 42.6 × 7.6 mm): 4-slot plate (lobe tips Ø 48.8, 3 mm), middle layer, top layer with two drive pins and a locking disc; digits 1 0 1 0 **cut** (not raised) round the middle layer, read at the pin arrow: ≈ 4.6 g, 0.13 h each, ≈ 18.4 g.
  - crank (39 × 30 × 32 mm): one drive pin, locking disc, stem, **solid** knob Ø 30 with grip grooves (infill makes it light; was hollow), arrow on the knob top: ≈ 8.2 g, 0.23 h.
- **Session:** prep 10 min (test fit the day before, 5 min; get ready 3 min) + session 55 min + clean-up 3 min = 68 min, inside the 9–12 cap.
- Every part fits the bed (largest: the base, 122 mm).

Needs a human before release: a bench print records (a) that a seated child reads the digits of wheels 3 and 4 over the front row and (b) that the turns at 8 and 16 step without a skip at slow speed; if (a) fails, the digits move in `lo_2.py` to an uncovered face, larger than 4 mm (print_notes 'Needs a human', release gate).

## 8. Bill of materials
**Printed:** base (1), crank (1), wheel (4). Hub bore: free rotating fit on the pin (+0.40 mm); loose → one turn of tape round the pin (variant `tape_pin`); stiff → pencil lead rubbed on pin and slots.
Geometry (stage 2A as built, `experiments/LO-2/cad/lo_2.py`; 4-slot Geneva relations computed there): centre distance **31 mm** (was 36: the base would not fit 180 mm); drive-pin radius = slot-mouth radius = 31 × sin 45° = 21.9 mm; pins Ø 5 in 5.5 slots; locking disc r 15. The crank has one pin, every wheel two, half a turn apart, so a wheel's pin passes through the next wheel only when the wheel goes from 1 back to 0. Each wheel sits 5 mm higher than the one before it, so the pins of wheel *n* reach only wheel *n*+1. The 16 readings, turn 8, turn 11 and turn 16 are counted by turning the model (`oracle.json`), not assumed.
Judgement call (layout): the four identical wheels cannot stand in one straight row and all be read from the front (a wheel that turns clockwise needs the next wheel straight ahead, one that turns anticlockwise needs it to the side). The row turns once: crank, wheel 1, wheel 2 in front (left to right), wheel 3 behind wheel 2, wheel 4 behind wheel 1, and wheels 3 and 4 stand higher, so their digits show over the front row. Every wheel is read where the arrow on its pin points.
Judgement call (lift-off): a wheel lifts straight off its pin at rest only when the wheels on higher steps are off (each wheel is kept down by the one above it, asserted). Lift wheel 4 first, then 3, 2, 1; put them back 1, 2, 3, 4. Wheel 4 and the crank are held by their weight only; no snap, because the wrong-start reset lifts every wheel by hand.
**Needed from home:** pencils (1), paper (1 A4 or Letter sheet). **Nice to have:** pencils (coloured, or say it), journey map (circle 35), markers (map and page 14), yoghurt pots (keep the parts), tape (only if a wheel wobbles).
**Top-up:** none. Nothing is bought; the year total stays EUR 32.70 (HUMAN_DIRECTIVES 31). No ledger row.

## 9. Failure table
| symptom | cause | recovery |
|---|---|---|
| wheel 4 shows 1 after only a few turns (designed) | a wheel started on 1 | set every wheel to 0: lift the wheels off, wheel 4 first; put each back, wheel 1 first, turned until 0 is at the arrow on its pin; count again |
| crank jams | a wheel is not all the way down, so a pin meets a slot wall | stop; turn back a little; push each wheel down on its own step (to lift one, first lift the wheels above it) |
| a wheel rubs its neighbour | a wheel sits high on its pin | push each wheel all the way down on its own step |
| a wheel wobbles between 0 and 1 (variant `tape_pin`) | loose on its pin | the grown-up puts one turn of tape round the pin |
| stiff turning | strings or rough slots | the grown-up rubs pencil lead on the pin and slots |
| lost count | a turn missed | turn on until all show 0 (turn 16 = start) |
No recovery uses a blade or a tool outside the kit.

## 10. Who holds what (contract.load_steps)
No part holds pressure or a stored load. The moving parts are the wheels and the crank: one hand holds the base flat, the other turns the knob; fingers stay out of the gaps between the wheels. A jam is cleared with the crank stopped (hands off the knob) before a wheel is lifted.

## 11. Safety table (GUIDANCE §7.3, quoted)
| part / item | smallest class | hazard |
|---|---|---|
| base with five printed axles | ≥ 30 mm (122 × 100; axles are part of the base; a snapped axle is a small piece) | axle snap |
| wheel ×4 | ≥ 30 mm (42.6 × 42.6) | pinch between turning wheels |
| crank | ≥ 30 mm (39 × 30 × 32) | turning |
| pencil, paper, tape | ≥ 30 mm | none |
No water, magnets, batteries, heat, pressure or launched parts. Lines applied, from GUIDANCE §7.3 word for word: "Check before every session: look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." "Younger children in the house: one under-3s sentence that names the broken bits (a snapped tooth, a cracked piece) and where small or loose parts are stored out of their reach." "Stop condition: an explicit "Stop if …" line naming what ends the session (a crack, a leak, a loose part) and what to do then." "Story-world hazards: every hazard the comic shows (open water, a tool, a height) is named here with its rule." (the roof terrace). "Who does what", "Clean-up and disposal" as drafted on page 3. No orchestrator limit was stricter than GUIDANCE here.

## 12. Science statements (verbatim for the script; checked against the step simulation)
1. "Each wheel changes once for every two changes of the wheel before it." (true for every wheel 2–4)
2. "So alone, wheel 1 is worth 1 turn, wheel 2 is worth 2, wheel 3 is worth 4 and wheel 4 is worth 8." (true)
3. "To read the wheels, add the worth of every wheel that shows 1: 1 0 1 1 is 8 + 2 + 1 = 11." (true)
Variant truth: `tape_pin` changes nothing in 1–3.

## 13. Glossary (one child word each)
turn (banned: rotation, revolution, cycle) · shows 1 / shows 0 (banned: on/off, bit, digit) · worth (banned: place value, weight, power, before page 11) · wheel 1–4 (banned: gear, Geneva, digit wheel) · counter (banned: computer, adder).

## 14. Page skeleton (tools/page_skeleton.py, scratch/LO-2/s1-r9-LO-2/skel.md)
| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 181.3 | 85.7 | 32.1 | yes | met |
| 3 | 132.9 | 134.1 | 50.2 | yes | met |
| 7 | 210.7 | 56.3 | 21.1 | yes | met |
| 8 | 167.0 | 100.0 | 37.5 | yes | met |
| 9 | 175.2 | 91.8 | 34.4 | yes | met |
| 10 | 139.5 | 127.5 | 47.7 | yes | met |
SKELETON OK. Lesson 90 (≥ 8 % free on pages 2 and 3, ≤ 245.6 mm used): met (32.1 %, 50.2 %). Translations run 10 to 30 % longer than English; page 7 has the least room (56 mm). Page 3 has room for the 9–12 sibling note and a turning picture.

## 15. Page plan (14 pages)
1 cover: the counter on the roof-terrace table beside the locked tin with its tag of four circles; no reading shown.
2 (adult): who's who, part tiles, Needed, Nice to have, Grown-up check: plan, printing, clear the prints, test fit, reprint line.
3 (adult): get ready, supervision + who does what, turning, check before every session + stop if + bin, younger children, every child, story-world hazard, clean-up, Ask don't tell.
4 comic: Rosa's box of clock-shop wheels; the locked tin, two-number dial, tag "the number is what the wheels say" with four circles; Explorer's Question.
5 comic: recall (lentil board, two ways at every pin); Ines prints the counter; "a dark circle is 1, a light one is 0"; wheels show only 0 or 1.
6 comic: three guesses; Teo: "Guess first!"; hand-off box (cards 1 / 4 / 8 turns, or your own number, and why).
7 build steps 1–6 with the turning line, Try it, If it doesn't work.
8 guess cards; steps 7–10; table turns 0–8; turning line.
9 table turns 9–16; step 11 (how often each wheel changes); step 12 the tin's circles; step 13 own number (child's choice); If it doesn't work; turning line.
10 guess vs what I saw; each wheel on its own; show someone; Logbook + CER; What to expect.
11 comic: wrong start (wheel 3 on 1, wheel 4 at turn 4: "I was right!"); Teo spots the start; all to 0; count again: turn 8. Mira's guess goes on Best Wrong Guesses. Why it works.
12 comic: they set 1 0 1 1 = turn 11; the dial at 11; the tin opens (Rosa's first shop key tag); turn 16 rolls to 0 0 0 0; Next Pull: the railing's shadow slides across the terrace; Coil in its path.
13 map circle 35, trail to 36, stamp (four circles showing your age), show someone; the science (worth 1, 2, 4, 8; binary named here).
14 everyday-life tiles; activity D (PAGE12_ROTATION: colour the wheels that show 1 for 5, 9 and 12; predict, then check); Try this too (9–12): count to 31 on paper with a fifth wheel, with the turning line in full if the counter is used.
No page sends the reader back to an earlier page.

## 16. Curriculum fit
Indicazioni Nazionali: number systems, place value, patterns (doubling); technology: mechanisms. NGSS practices: mathematics and computational thinking, models, explanations.

## 17. Licence provenance
CAND-402 (ledger tag CAND-w5-033; Felix Scharstein, self-similar mechanical binary counter, 2016, no licence; https://skylight.middlebury.edu/~schar/felix/binarygears): concept only; no geometry, text or images copied. Parts computed from the standard 4-slot Geneva relations.
