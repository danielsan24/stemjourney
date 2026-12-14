---
exp_id: MA-2
code: MA-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Spinning Patterns"
tier: core
week: 6
arc: 1
branches_from: null
row: R10
bands: [6-8, 9-12]
difficulty: 2     # fx-MA-2-2 (judge P r2, P5.5): one new device/skill (drawing by rolling a wheel inside a toothed ring)
session_minutes: {6-8: 35, 9-12: 50}
print_hours: 1.06     # model estimate from cad/check_mesh.json (stage 2A, 2026-11-27; not sliced): 1 plate on a 220 mm bed
filament_grams: 32.3  # model estimate from cad/check_mesh.json (stage 2A, 2026-11-27; not sliced)
source_candidates: [CAND-387]
licence_provenance: redesign-from-concept
status: built
---

# MA-2 — Spinning Patterns

> Stage 1 (s1-MA-2, 2026-11-27) rebuilt this spec from the prepared version (kept in `scratch/MA-2/spec_prepared.md`) under `experiments/STAGE1_SPEC_CONTRACT_BRIEF.md`. The changes and their reasons are listed in §16. `contract.json` mirrors §12–§15 and is the single source of truth for names, counts, guesses and required lines.

## 1. Concept
A toothed wheel rolling inside a toothed ring draws a looping pattern, and the number of points in the pattern is set by the two tooth counts.
- **One variable:** the wheel (its number of teeth). The ring (72 teeth), the marker and the paper stay the same. The pen hole is the Try This Too variable, changed only after the main result.
- **6–8:** The ring has 72 teeth. Wheel 18's teeth go round the ring's 72 teeth 4 times, so the pen makes 4 points; wheel 24's go round 3 times, so it makes 3 points.
- **9–12:** The pattern closes when a whole number of wheel teeth and ring teeth have rolled past each other together, so points = 72 ÷ (the biggest number that divides both tooth counts) and laps = wheel teeth ÷ that same number; gear 30 gives 72 ÷ 6 = 12 points after 5 laps, gear 45 gives 72 ÷ 9 = 8 points after 5 laps.

Science note (judge M): the counting rule is exact for teeth that do not slip. A point is drawn each time all of the wheel's teeth have rolled along the ring once (the pen is then farthest from the ring's centre). The pen hole's distance from the wheel's centre changes the size and roundness of the points, never their number. "Goes round the ring 4 times" (6–8) is used only for wheels 18 and 24, whose tooth counts divide 72 exactly; every page that also shows gear 30 or 45 uses the general sentences of §12.5.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | tapes the ring to paper, draws with wheel 24 and wheel 18, counts the points, colours the pattern | draws with four wheels (wheel 24, wheel 18, and gear 30 and gear 45 from the gear set), predicts points and laps, finds the "divides both" rule |
| reading | read-aloud by the adult | reads alone |
| steps the child does | tape the ring's four tabs, put a wheel in with its arrow at the start triangle, marker in the outer hole, push the wheel along the teeth until the arrow is back at the triangle, tick and count the points | the same, plus the Logbook table (wheel · my guess · points counted · laps) and a check of the rule with gear 30 or gear 45 |
| prediction form | pick a picture: "Which wheel draws four points? wheel 24 / wheel 18 / both the same" | sentence + reason: "My guess: wheel __ draws four points, because …"; then a guess in the Logbook for every wheel before it is drawn |
| why-it-works | contrast picture: wheel 24 drawn 3 times round the ring beside its 3-point pattern, wheel 18 drawn 4 times beside its 4-point pattern, + ≤ 2 sentences | Claim–Evidence–Reasoning; the evidence includes the gear 30 surprise (12 points after 5 laps, not "2.4") |
| 6–8 choice (changes the outcome) | open step "Find a way to draw a pattern with more points than your first one": the child chooses the next wheel (wheel 18, wheel 24, or gear 30 if the family has the gear set) and guesses its points first | chooses gear 30 or gear 45 for the rule check and predicts before drawing |
| show someone | chooses one pattern, asks someone to guess its points, then shows which wheel made it | explains the "divides both" rule to someone with one of their own patterns |

## 3. Pedagogical devices used
- **POE** (since MS-1): Guess first (p5) → draw and count (p7–8) → explain (p9, p11).
- **CER (9–12)** (since MS-1): fifth use; reasoning with a number pattern; Mira's worked example on p11, in the same box before the child's own (fx-MA-2-1: the child's prompt asks them to find the biggest number; no worked numbers for their wheel).
- **Productive failure** (since MS-1): 6–8 and 9–12: pressing the marker hard pulls the wheel off the teeth, it jumps a tooth and the pattern goes messy (Try It "try it first", §6). 9–12 also: Mira extends 72 ÷ 18 = 4 to "72 ÷ 30 = 2.4, so 2 points"; the pattern goes round for 5 laps and makes 12 points. Helper tip: "Let it go messy, then ask what the wheel's teeth were doing."
- **Dialogic prompts** (since MS-1): "Where did the wheel jump?", "What would change if we used the inner hole?", "Which wheel would you try next, and how many points do you guess?"
- **Guided discovery** (fading within Arc 1): one partly open step, "Find a way to draw a pattern with more points than your first one."
- **Guess-then-Go** (since MS-1), **trail of discovery stamps** (since MS-1). **Arc review:** as the closing episode of Arc 1, the Story Return looks at the whole Hum Room region of the map (no list of earlier titles: rule 9).

## 4. Builds on
- **Earlier episodes:** MC-1: meshing gears pass their teeth one by one; **MC-1 gear 30 and gear 45 are reused** (9–12, and the optional 6–8 choice) as drawing wheels, the marker in their 6.3 mm crank hole. MA-1: a point on a rolling shape traces a path (adult link-back prompt only).
- **Prerequisites for an optional entry:** not applicable (Core). A family without the MC-1 gear set does both bands with wheel 24 and wheel 18; the 9–12 rule check then uses the two new wheels only, and the Grown-up check says so.
- **The one recall sentence** (comic p4, rule 9): "When two gears mesh, their teeth pass one by one." No adventure number, no title.

## 5. Episode premise
Signora Rosa wants a neat flower with exactly four points on the card she is making for her four grandchildren, one point for each, but by hand it comes out wobbly. Ines prints a ring with teeth on the inside and two toothed wheels; only the children's own drawings tell them which wheel makes four points. As the Arc 1 finale, the patterns also become a border round the Hum Room region of the map. Full premise: `content/MA-2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** wheel 24: 3 points in 1 lap; wheel 18: 4 points in 1 lap; gear 30: 12 points in 5 laps; gear 45: 8 points in 5 laps. The inner hole gives smaller, rounder points; the number of points stays the same. (Counts are exact from the tooth counts; their visibility is modelled in `expected.md`.)
- **Designed expected failure (productive failure):** pressing the marker hard pulls the wheel away from the ring's teeth; the wheel jumps a tooth and the pattern stops lining up. Try It says first: "Try it: press hard and push the wheel once round. Does the pattern join up?" so the reader's own wheel can jump a tooth before the characters' panel; then the comic (p9) shows Teo's pattern going messy. The fix is only in the If-it-doesn't-work box and the Story Return, never in the step text: tape all four tabs, hold the marker lightly and upright, and push the wheel sideways into the teeth with the marker as it goes round; start again on a fresh sheet.

| id | symptom | cause | recovery (no blade, no tool outside the kit) |
|---|---|---|---|
| slip | Pattern goes messy part-way, lines do not join | Wheel jumped a tooth (marker pressed too hard, or the wheel lifted) | Hold the marker lightly; push the wheel into the teeth as you go; start again on a fresh sheet |
| ring_slides | Ring slides on the paper | Not taped, or a slippery table | Tape all four tabs; put a piece of cardboard under the paper |
| no_line | Marker does not reach the paper, or no line | Marker too thick for the hole, or the tip is dry | Use a thinner marker or a sharp pencil in the outer hole; test it on scrap paper first |
| wobble | Marker wobbles in the hole and the line doubles | Thin marker in a big hole (gear 30 and gear 45 holes are 6.3 mm) | Wrap one turn of tape round the marker just above its tip (the adjustable fit) |
| stuck | Wheel sticks at one spot of the ring | A blob or a first-layer lip on one ring tooth | Lift the wheel over that spot and go on; if it sticks every time, ask a grown-up to print the ring again |
| not_closed (9–12) | Points counted do not match, or the pattern looks unfinished | Stopped before the arrow was back at the start triangle | Keep going until the wheel's arrow points at the start triangle again (5 laps for gear 30 and gear 45) |
| smudge | Lines smudge | Hand drags over fresh ink | Start on the side away from your writing hand; use a pencil or let it dry |

No part of this episode holds a bought object in a press, location or slip fit: the marker is a cone resting in a hole, so there are no S/M/L variants; tape round the marker is the adjustable feature (GUIDANCE §5.3). The mesh centre is not fixed (the child's hand holds the wheel in the teeth), so a tight mesh cannot bind; no "easy" wheel variant is needed. Stage 2A confirms both (if the CAD finds a binding case it adds the gear standard's `BACKLASH_EASY` variant and a failure row).

## 7. Time
- **Printing:** about 1.1 h and 32 g for the three new parts on one plate of a 220 mm bed (model estimate from `cad/check_mesh.json`: 32.3 g, 1.06 h; not sliced; design target ≤ 3.6 h and ≤ 72 g, hard cap 90 g / 5 h). Week 6 has no other print; gear 30 and gear 45 are reused from MC-1, not reprinted.
- A1 mini: native fit. The largest part, the ring with its tabs and triangle boss, is 158 × 165 × 6 mm (7.5 mm to spare on the 180 mm bed); `tools/a1mini.py` lays the parts on 2 A1 mini plates (ring; wheel 24 + wheel 18), about 1.2 h (model estimate). Print pack: `dist/print/MA-2/` (`bed_220mm/` 1 plate, `bed_180mm/` 2 plates).
- **Fits with objects we do not print:** pen holes Ø 4.5 (`PEN_HOLE`, MC-1 standard) through a 3 mm floor (counterbored Ø 7.6 from the top) in wheel 24 and wheel 18, and the Ø 6.3 crank holes (through 6 mm) of MC-1 gear 30 and gear 45. Marker class assumed (not measured; bench line under Needs a human in `cad/print_notes.md`: a common thin felt-tip and a sharpened HB pencil in wheel 18 and gear 30): a thin felt-tip whose cone is no wider than 4.5 mm for its last 5.5 mm and no wider than 6.3 mm for its last 8.5 mm; its point then reaches 2.5 mm below the part (2.25 mm at −0.15); a sharpened pencil reaches further. A marker draws in the wheels if it is ≤ 4.5 mm wide for its last 3 mm, in gear 30 / 45 if ≤ 6.3 mm wide for its last 6 mm (bench line in `cad/print_notes.md`). The ring's paper side is flat for tape (any household tape) on four 2 mm tabs.
- **Family session:** 6–8: 35 min (≤ 45): story and guess 8 · build 5 · try it 12 · why it works and story return 5 · stamp 5. 9–12: 50 min (≤ 60): story and guess 8 · build 5 · try it and Logbook 22 · CER and story return 10 · stamp 5. Includes 2 min of the arc look-back on the map.
- **Adult prep:** 7 min: right after printing, the 2-minute test fit (§12.6); before the session, 5 min: peel off any strings and any loose first-layer edge by hand, lay out 5 sheets of paper (6–8) or 7 (9–12), tape and one marker.
- **Sum:** 6–8: 7 prep + 35 session + 5 tidy = 47 min (session 35 ≤ 45); 9–12: 7 + 50 + 5 = 62 min (session 50 ≤ 60). Essential: up to Why it works (page 11), including Mark your map; Try this too optional; the 9–12 Claim · Evidence · Reasoning lines may be written later in the week (fx-MA-2-2, judge N r2). Replacement after breakage (judge B r2): a ring reprint is about 21 g, 0.6 h; a wheel about 4–7 g, 0.1–0.2 h (model estimates, `cad/check_mesh.json`). Pause point: after the first pattern.

## 8. Bill of materials
**Printed parts** (gear standard from `experiments/MC-1/cad/mc_1.py`: module 2, 20°, `TIP_RELIEF` 0.4, `BACKLASH` 0.25, `GEAR_T` 6, `PEN_HOLE` 4.5; nothing redefined)

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| ring | 72-tooth internal gear, module 2 (pitch Ø 144; tooth tips r 70.4, roots r 74.5, solid wall to r 79), 6 mm tall; four flat tape tabs 2 mm thick, 20 mm wide, at the diagonals (to r 98); a boss at the top of the wall carries the start triangle (cut through, pointing at one tooth space) and the debossed number 72; 0.4 mm first-layer chamfer on every tooth flank | 158 × 165 × 6 | PLA, 20.9 g, 0.59 h (model estimate) | — |
| wheel 24 | 24-tooth gear, module 2 (pitch Ø 48), 6 mm face; arrow cut through, pointing at one tooth; two pen holes Ø 4.5 (outer r 14 on one side, inner r 7 on the other) through a 3 mm floor, counterbored Ø 7.6 from the top; debossed 24; 0.4 mm first-layer chamfer on the teeth and the pen holes | 51 × 51 × 6 | PLA, 7.1 g, 0.20 h (model estimate) | — |
| wheel 18 | 18-tooth gear, module 2 (pitch Ø 36), as wheel 24; pen holes outer r 10, inner r 4.5; debossed 18 | 39 × 39 × 6 | PLA, 4.3 g, 0.12 h (model estimate) | — |

As built (stage 2A, `cad/ma_2.py`; total 32.3 g, 1.06 h on one plate, model estimate from `cad/check_mesh.json`, not sliced): pen-hole radii kept at the plan (wheel 24: outer 14, inner 7; wheel 18: outer 10, inner 4.5), the outer hole on one side of the wheel's centre and the inner hole on the other (on one radius their counterbores would overlap). The marker seats on a 3 mm floor (counterbore from the top), so the point of the assumed thin felt-tip reaches 2.5 mm below the wheel (requirement ≥ 1.5); the teeth keep the full 6 mm face. The internal mesh of the ring with 18, 24, 30 and 45 teeth is asserted in `assembly_checks()` at nominal and ±0.15 mm: no overlap, no binding spot (radial bump ≤ 0.003 mm, as in `cad/print_notes.md`), tips never bottom, working depth 3.1–3.9 mm; no `BACKLASH_EASY` variant is needed. Points and laps (3 / 1, 4 / 1, 12 / 5, 8 / 5) are computed in `cad/oracle.json` from the tooth counts counted on the meshes.

**Reused printed parts:** MC-1 **gear 30** and **gear 45** (9–12, and the optional 6–8 choice): the marker goes in their 6.3 mm crank hole (r = 20 and r = 30); their through-cut arrow is the start arrow. Not reprinted.

**Home kit, Needed:**
- paper ×5 sheets (6–8) or ×7 (9–12), A4 or larger (at least 180 × 180 mm; the ring is 158 × 165 mm with its tabs): 6–8: try-first, wheel 24, wheel 18, gear 30, one spare = 5; 9–12: try-first, wheels 24, 18, gears 30, 45, the "my choice" row, one spare = 7 (fx-MA-2-1, judge B r1; fx-MA-2-2, judge B r2: Try this too, another day, takes extra sheets in both bands)
- tape ×4 short strips per sheet (masking tape is best; any household tape)
- marker ×1, thin felt-tip (or a sharp pencil); a second colour is Nice to have (fx-MA-2-1, judge B r1: the experiment does not need it)

**Home kit, Nice to have:** pencil (or say it) — "for the Logbook"; the A3 journey map — "mark station 6"; a second colour (marker or coloured pencils) — "next wheel; colour the pattern"; a pot to store the parts — "keep parts together"; cardboard — "a firm base".

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
| item | smallest dimension class | thin or loaded (inspect each session) | pinch or rotating point |
|---|---|---|---|
| ring | ≥ 30 mm (158 × 165 × 6 mm as built) | teeth: yes | teeth mesh with a wheel: slow hand speed, negligible force |
| wheel 24 | ≥ 30 mm (Ø 51) | teeth: yes | as above |
| wheel 18 | ≥ 30 mm (Ø 39) | teeth: yes | as above |
| gear 30 (reused, MC-1) | ≥ 30 mm (Ø 63) | teeth and windows: yes | as above |
| gear 45 (reused, MC-1) | ≥ 30 mm (Ø 93) | teeth and windows: yes | as above |
| crank knob (MC-1, taken out of gear 30 / gear 45 so the marker can use its hole) | measured on MC-1's CAD (`experiments/MC-1/cad/mc_1.py` `crank()`): grip Ø 12 × 27.5 mm (`CRANK_BODY_L`) + peg Ø 6.0 × 4.0 mm (`CRANK_PEG`, `CRANK_PEG_L`), overall 31.5 mm long. Size class: ≥ 30 mm on its length only, 12 mm across: treated as a loose small item while it is out | — | control: the adult removes it, keeps it in the pot and pushes it back into its gear at clean-up; never with the child (fx-MA-2-2, judge F r2) |
| markers, pencil | ≥ 30 mm | — | point down, away from faces; caps on when not drawing (caps are small: under-3s) |
| paper, tape, cardboard | ≥ 30 mm | — | none |

- **Rule 17:** no fire, heat, mains, chemicals, liquids or blades. Printing is a grown-up job, in a ventilated room, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, rotating parts):** every part is ≥ 30 mm; the marker caps are small and go back on the markers; the MC-1 crank knob (31.5 × Ø 12 mm, taken out for gear 30 / gear 45) is thin and loose while out: the adult removes it, holds it in the pot and refits it at clean-up. Wheels turn slowly by hand. No tools; no cutting, sanding or blade use by anyone in the session (a lip is peeled by hand before the session, or the part is reprinted).
- **Rule 22 (Grown-up check):** supervision ("stay for the whole session"); each session check the teeth of the ring and of every wheel; bin any broken bit at once; under-3s: keep marker caps, the crank knob and any broken tooth away. Crank knob: adult removes and holds; refitted at clean-up. The adult prints, test-fits and lays out paper and tape; the child tapes, draws, counts and records. Clean-up: caps on, the crank knob pushed back into its gear, parts in the pot with the gear set, drawings kept for the map border.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica: riconoscere e descrivere regolarità in una sequenza; numeri: multipli e divisori (9–12); spazio e figure: simmetria rotazionale.
- **NGSS:** using mathematics and computational thinking (divisors, 9–12); analysing and interpreting data (guessed vs counted); constructing explanations; developing and using models (the ring as a model of a repeating cycle).

## 11. Licence provenance
- CAND-387: "Two-gear 3D-printed spirograph for a child" (Valdis Torms, Thingiverse thing:905849), reported at https://3dprint.com/79095/3d-printed-spirograph/ — licence not stated (treated as not allowed).
- CAND-387 alias (fx-MA-2-2, judge L r2): the 3dprint.com/79095 page is the row tagged `CAND-w5-018` in `research/url_ledger.csv` (row 599); the `CAND-387` rows (1060–1061, fabbaloo) are failed fetches. The Thingiverse item is cited by URL only: https://www.thingiverse.com/thing:905849 (no ledger row added: `research/` is outside this fixer's write area; reported).
- **Redesign from concept: no geometry, text or images copied.** Gear geometry is generated by our own parametric code on the MC-1 module-2 standard. The word for a branded drawing toy is not used in the title or child-facing text.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
### 12.1 The answer
Wheel 18 draws the four-point pattern: its 18 teeth go round the ring's 72 teeth 4 times, so it makes 4 points in one lap; wheel 24 makes 3. The pen hole changes the size of the points, not their number. 9–12: gear 30 makes 12 points after 5 laps (72 ÷ 6, 6 being the biggest number that divides 72 and 30), gear 45 makes 8 points after 5 laps.

### 12.2 Give-away list (none before page 9, child text or picture)
Point counts tied to a wheel ("wheel 18 … four points", "3 points", "12 points", "8 points"); "5 laps"; shape words for the finished patterns ("rounded triangle", "rounded square", "star"); "the teeth decide"; "the hole doesn't change the number". Mechanism: "goes round the ring N times", "fits round", "72 ÷ …", "divides", "biggest number that", "common factor", "all its teeth have rolled". Pictures: any completed pattern; any drawing of a wheel repeated round the ring. Answer-bearing part names: none (ring, wheel 24, wheel 18 name the variable, not the result; no shape words). Before p9, step and Try-it figures show the marker in a hole and the first few millimetres of line only; the pattern area is under a sheet or a hand, with a question mark, and the alt text says so.

### 12.3 Story need
- **Problem:** Signora Rosa wants a neat flower with exactly four points on the card for her four grandchildren, one point for each; by hand it is wobbly (set up on p3).
- **Resolved by:** the child's own count: wheel 18 makes 4 points in one lap (wheel 24 makes 3).
- **Resolves on:** p10 (the children draw Rosa's flower with wheel 18; she counts four points, one for each grandchild).
- **Set-ups before the test:** "four grandchildren" and "four points" (p3); the ring has 72 teeth and the wheels 24 and 18 (p4, numbers on the parts).
- Remove the experiment: nobody knows which wheel makes four points, and Rosa's card stays wobbly. The story cannot end without the count.

### 12.4 Guesses (p5, each held by its guesser as "My guess: …")
| who | guess | reason (surface, never the mechanism) | right? |
|---|---|---|---|
| Teo | wheel 18 | "It's smaller!" | right, for a reason that gear 30 later shows is not the rule (bigger than wheel 24, yet 12 points) |
| Mira | wheel 24 | "More teeth, more points." | wrong (rub-out beat p9: she starts to rub it out, Ines asks what it taught her, she keeps both) |
| Pia | both the same | "What if the hole decides?" | wrong (her what-if becomes the Try This Too) |
| Mira (9–12, p10, after the first result) | gear 30: "2 points: 72 ÷ 30 = 2.4" | extends the rule too far | wrong: 12 points after 5 laps; kept in the Logbook |

### 12.5 Science statements (truth table; stage 2A corrects them against the model, the script uses them verbatim)
| id | sentence | wheel 24 | wheel 18 | gear 30 | gear 45 | inner hole |
|---|---|---|---|---|---|---|
| why_roll | Each time all of the wheel's teeth have rolled along the ring, the marker makes one point. | true | true | true | true | true |
| why_count_68 | Wheel 18's teeth go round the ring's 72 teeth 4 times, so it makes 4 points. (and the same for wheel 24: 3 times, 3 points) | true | true | false (72 ÷ 30 is not whole) | false | true |
| why_close | The pattern is finished when the wheel's arrow points at the start triangle again. | true (1 lap) | true (1 lap) | true (5 laps) | true (5 laps) | true |
| why_rule_912 | Points = 72 ÷ the biggest number that divides both tooth counts. | true (72 ÷ 24) | true (72 ÷ 18) | true (72 ÷ 6) | true (72 ÷ 9) | true |
| why_hole | A hole nearer the middle of the wheel makes smaller, rounder points; the number of points stays the same. | true | true | n/a (one hole) | n/a (one hole) | true |

`why_count_68` is used only on a page or in a box that shows wheels 18 and 24 alone. "Turns" is never used for the wheel's count (a wheel rolling inside a 72-tooth ring spins fewer times than its teeth go round); the count is always "its teeth go round the ring".

### 12.6 Recall, glossary, adult prep
- **Recall (p4):** "When two gears mesh, their teeth pass one by one."
- **Glossary:** point (banned: petal, lobe, bump, spike, loop); lap (banned: circuit, orbit); ring (banned: hoop, frame, outer gear); wheel (banned: cog, spinner, disc); teeth (banned: notches); start triangle (banned: start dot, start mark); arrow (banned: pointer); marker (banned: felt pen, felt-tip pen).
- **Adult prep (all on page 2, with their time):** print (before the week, grown-up, ventilated room); test fit right after printing, before the child joins (2 min: tape the ring to a sheet, roll wheel 18 once round with a marker in its outer hole; the line must be there and the wheel must not stick; if no line, try a thinner marker or a sharp pencil; if it sticks at one spot every time, reprint the ring now, so a reprint never costs session time); clear the prints by hand (strings, loose first-layer edge; no blade); lay out 5 sheets (6–8) or 7 (9–12), tape and a marker; must-do / extra split ("Essential: up to the Stamp. Optional, another day: Try this too"); pause point (after the first pattern); keep the parts (in the pot with the gear set; gear 30 and gear 45 go back with it); expected results for the grown-up only (§6).

## 13. Measurement procedure and expected values
The child counts; nothing is measured with a ruler.
- **Start reference:** the wheel's arrow points at the ring's start triangle; the marker in the outer hole touches the paper.
- **End reference:** the arrow points at the start triangle again (1 lap for wheels 24 and 18, 5 laps for gears 30 and 45).
- **Tool:** the drawn pattern itself; the child puts a tick by each point with a pencil as they count (a static count can be re-checked).
- **Who holds:** the child holds the marker and pushes; a partner holds the paper corner (6–8: the grown-up).
- **Who reads:** the child counts the ticked points aloud; 9–12 also counts laps by the arrow passing the triangle.
- **What is said or written:** 6–8 says "Wheel __ made __ points" (or writes the number by the pattern); 9–12 fills the Logbook row.

| id | what | unit | tolerance | expected (from the tooth counts; stage 2A computes it in `cad/oracle.json`) |
|---|---|---|---|---|
| points_w24 | points drawn by wheel 24 | points | 0 | 3 |
| laps_w24 | laps of wheel 24 until the arrow is back | laps | 0 | 1 |
| points_w18 | points drawn by wheel 18 | points | 0 | 4 |
| laps_w18 | laps of wheel 18 | laps | 0 | 1 |
| points_g30 | points drawn by gear 30 | points | 0 | 12 |
| laps_g30 | laps of gear 30 | laps | 0 | 5 |
| points_g45 | points drawn by gear 45 | points | 0 | 8 |
| laps_g45 | laps of gear 45 | laps | 0 | 5 |

**Expected-result model:** `experiments/MA-2/model.py`, report `experiments/MA-2/expected.md` (`$P tools/expect.py MA-2`). Verdicts of the effects the child must see are quoted in `expected.md` ("What a child's count can tell apart"); effect size modelled, not bench-tested. The counts are exact from the tooth counts (and the model re-counts them on the drawn curve: 3, 4, 12, 8 for both holes); the model rates whether a child's count can tell them apart (counting noise assumed, not measured) and how far the points stand out on the paper. Verdicts (2026-11-27): wheel 18 vs wheel 24, **clear** (ratio 3.4; it falls to marginal, about 2.3, if the counting noise is at the top of its assumed range, which is why the child ticks each point and can re-count a finished drawing); gear 30 vs Mira's 2, clear (20.5); gear 30 vs gear 45, clear (7.0); a point stands out from the line (smallest: wheel 18 inner hole, 9 mm), clear (9.0); inner vs outer hole looks smaller, clear (3.7–4.7); the hole's effect on the count, not visible (exactly 0: the right answer, Pia's what-if). Effect size modelled, not bench-tested.

## 14. Page plan (every page planned at ≤ 85 % full)
| page | required | optional (priority: 1 is cut first) |
|---|---|---|
| 1 | title, cover picture (ring and a wheel on paper, marker in a hole, pattern area under a sheet with "?"), explorers_question, facts strip (bands, difficulty, session time, print time and grams, builds on) | 1: "Look for these" POE icons |
| 2 | whoswho, bom tiles (ring ×1, wheel 24 ×1, wheel 18 ×1; from the gear set: gear 30 ×1, gear 45 ×1, 9–12), print_pack, needed_row, nice_row, supervision, printer_adult, test_fit, clear_prints, essential_optional, pause_point, hazards, small_parts, under3, inspect, bin_broken, roles, ask_dont_tell, helper_prompts, link_back, expect (adult only), no_gear_set, keep_parts | 1: curriculum pointer; 2: second helper prompt; 3: the A1 mini sentence beyond the print-pack line |
| 3 | 4 panels: hook (Rosa's wobbly card), names spoken (Mira, Teo, Pia, Ines, Rosa, Coil by p4), setup four_grandchildren / four_points | — |
| 4 | 4 panels: Ines prints the ring and two wheels, recall, explorers_question, numbers 72 / 24 / 18 seen on the parts | 1: Coil "?" gag |
| 5 | 4 panels: three guesses (each "My guess: …", held by its guesser), Guess-then-Go fists; guess_first box with the three choice pictures and the 9–12 sentence frame | — |
| 6 | build steps 1–5 (paper down, ring on with triangle at the top, tape the tabs ×4, wheel in with arrow at the triangle, marker in the outer hole), one action and one picture per step | 1: cardboard-under-paper tip |
| 7 | try_it_first (press hard, push once round: does it join up?), try it steps (light marker, push into the teeth, stop when the arrow is back, tick and count), swap steps (numbered: lift wheel, new sheet, next wheel), if_it_doesnt_work box (all failure rows) | — |
| 8 | 9–12 Logbook (wheel · my guess · points counted · laps; rows wheel 24, wheel 18, gear 30, gear 45; empty), 6–8 open step ("Find a way to draw a pattern with more points than your first one"), no_gear_set line | 1: second-colour tip |
| 9 | result panels (wheel 24: 3 points, wheel 18: 4 points), Teo's messy first try and the fix, Mira's rub-out beat (keeps both), why in the children's words (why_count_68) | — |
| 10 | 9–12 gear 30 surprise (Mira's 2.4, 5 laps, 12 points, kept), story return (Rosa's four-point flower with wheel 18; border round the Hum Room region; Mira reads the region label, Teo "And draw!"), Next Pull (the sink swirl, Coil "!") | 1: Rosa's thank-you panel |
| 11 | congratulations + mark_map (circle 6, trail to 7, worked example), science: two diagrams (why_count_68 contrast), why_roll, why_hole, try_this_too ×2 (Pia: inner hole; 6–8 real choice: your own pick of wheel and hole), show_someone, 9–12 CER box (why_rule_912) | 1: second Try this too picture |
| 12 | everyday life (4 tiles), activity F: finish the spinning pattern (half the points drawn round a centre; draw the rest) | — |

Everyday-life tile candidates (accurate, no brands): machine gears whose tooth counts share no divider so every tooth meets every other tooth and wear spreads evenly; a bicycle chain meeting the same sprocket tooth only after many turns; a clock's hands meeting again after a fixed number of turns; flowers and starfish whose parts repeat round a centre (rotational symmetry, a pattern, not gears).

## 15. What depends on what
| quantity (CAD parameter) | used in |
|---|---|
| ring teeth 72 | answer, §12.5 statements, oracle points_* and laps_*, p4 panel numbers, p9–p11 explanation, p11 diagrams, 9–12 CER, Grown-up check expect line, premise |
| wheel teeth 24, 18; gear teeth 30, 45 (MC-1) | part names, oracle, Logbook rows, p5 choice pictures, p9–p11, premise |
| module 2, `TIP_RELIEF`, `BACKLASH`, `GEAR_T` (MC-1) | mesh of the ring with every wheel (stage 2A checks internal-gear interference for 18, 24, 30 and 45 teeth) |
| `PEN_HOLE` 4.5 (MC-1), hole radii (outer, inner) | marker reach, pattern size, the inner-hole Try this too (p11), figures of steps 5 and 7 |
| MC-1 `CRANK_HOLE` 6.3 and crank radii 20 / 30 | marker in gear 30 and gear 45, wobble failure row, pattern size for gears 30 and 45 |
| ring footprint (158 × 165 × 6 mm as built, with tabs and triangle boss; pen holes Ø 4.5 with a Ø 7.6 counterbore from the top, outer and inner hole on opposite sides of the centre) | paper size in Needed (≥ 180 mm), A1 mini line, p6 step figures |
| start triangle and arrow positions | build step 4, the end reference (why_close), Try-it figures |

## 16. Changes from the prepared spec (stage 1) and why
- **Story need and guesses.** The prepared hook (a border like the card's flower) could end the same way without the experiment, and Mira's p5 guess "72 ÷ 24 = 3" stated the mechanism before the test (BUILDER rules 1, 13). Now Rosa needs exactly four points (set up on p3); the guess is which wheel draws them; Teo is right for a surface reason, and Mira's 2.4 moment moves to p10, after the first result.
- **Prediction options** are wheels (24 / 18 / both), not point counts, so no pre-test page shows a state equal to an option (rule 2).
- **Arc review** no longer lists the earlier episodes by device or "adventure 4" (rule 9: no named back-references).
- **Pens → markers:** pens are not in the home-kit list; thin felt-tip markers (or a sharp pencil) are.
- **MC-1 crank hole:** the reused gears' hole is now 6.3 mm (MC-1 change of 2026-11-18), not 4.5; the marker cone still seats; a tape wrap is the fix for wobble. The new wheels keep `PEN_HOLE` 4.5.
- **Three holes → two** per wheel (outer, inner): on wheel 18 three Ø 4.5 holes with 1.2 mm walls do not fit inside the rim.
- **Backlash 0.3 → the standard 0.25** (never redefined); elephant's foot is designed out with a 0.4 mm chamfer, and no blade is used ("adult trims" removed).
- **"Turns 3 times" → "its teeth go round the ring 3 times"** (a wheel rolling inside the ring spins 2 times per lap, not 3: rule 18).
- **Print estimate 2.5 h / 42 g → about 1.2 h / 30 g** (model estimate on the MC-1 mass model; one plate).
- **6–8 without MA-1** note removed: MA-1 is passed, and the one recall now restates the MC-1 idea; the MA-1 link is the adult link-back prompt.
