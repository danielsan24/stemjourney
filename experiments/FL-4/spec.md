---
exp_id: FL-4
code: FL-4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Lift with Water"
tier: core
week: 12
arc: 2
branches_from: null
row: R02
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
print_hours: 2.0
filament_grams: 65
source_candidates: [CAND-006]
licence_provenance: redesign-from-concept
status: prepared
---

# FL-4 — Lift with Water (version 5, stage 1 by s1r5-FL-4, 2026-12-03)

Pages: 14 (page ladder: adult 444.4 mm, instructions 829.6 mm)

**Design in one line.** One water post: a 10 ml lift syringe stands tip down in a printed stand, a printed box rides on its plunger, and a 35 cm tube full of water (aquarium air tube, 4 mm inside, 6 mm outside; the grown-up cuts it the day before) joins it to a hand syringe. The child pushes 5 ml from the thin syringe (5 ml), then from the wide syringe (20 ml), and reads the line the lift's seal reaches. A plastic measuring jug filled to 500 ml stands on the stand's two rails and keeps it steady.

**Judgement call:** the hand-pushed syringe line (version 2, fixed), not open water, because it is clearer and steadier for the family: one result read on the lift syringe's own lines, independent of the syringe brand's bore; syringes and tubing are in HOME_KIT and in the year's later links (DY-1, CH-1, FL+1, FL+2); the open-water design depended on the shape of the family's jug (marginal at 130 mm), floated its pusher, re-taught FL-2's displacement and planned 102 to 118 g; and GUIDANCE 7.1 now allows the pressure a syringe seal holds by its own friction (human, 2026-12-03, Q-040).

**Judgement call:** the jug of water, not tape, keeps the stand steady, because the stand alone tips at about 0.2 N while the stand with a 500 ml jug on its rails needs 1.9 to 2.5 N at the top of the box (model), tape grip varies with tables, and FL-5 next week uses the same "full jug keeps the stand steady" rule, so the family meets one habit twice.

**Judgement call:** the dry-tube failure is shown in the story and in one help row, not as a reader's own Try it, because its effect on the lift reading ranges from marginal at one end of the friction, bore and tube ranges to clear at the other (0.55 to 1.50 ml with the 35 cm tube of 4 mm inside, build run 8: marginal to clear), so a family cannot count on seeing it (LESSONS 58: demoted to supporting evidence), while the bubble it leaves is clear; a separate air try would add about four steps, a third Try-it block and 5 minutes to a session that is already near the 6-8 cap.

**Judgement call:** 6-8 does one try with each syringe and 9-12 does three (middle value), because the two readings fall on the same numbered line in 87 % of simulated families with one try each (83 % before build run 8's 35 cm tube) (within half a line in 87 %; thin minus wide p05 to p95 is -0.53 to +0.55 ml, never more than about one line), while the wrong guesses predict readings 2.2 to 2.9 times apart, several lines; so one try still answers the question for the younger band, and for the other 13 % the Grown-up check on page 10 says that lines one apart are normal and to try both again (re-checked stage 4, s4-r5-FL-4, after the model rerun moved 89.9 % to 83.0 %).

Everything here is a model estimate or a plan. Nothing was sliced, printed or bench-tested. The effect sizes are modelled (`model.py`, `expected.md`), not bench-tested.

## 1. Concept
Water carries a push down a tube: the water you push out of one syringe goes into the other, so the same 5 ml lifts the box the same height, whichever syringe pushes it.
- **6–8:** push water from a thin and from a wide syringe; the box goes up to the same line both times.
- **9–12:** the same, three tries each, plus the ruler: the wide plunger moved less than half as far for the same lift, and felt harder (the trade between how far and how hard, which FL+1 and FL+2 build on).

**The one variable:** which hand syringe pushes (thin 5 ml or wide 20 ml), always from line 5 right in. Everything else stays: the same lift, box, tube, water and start.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | fills the tube with a grown-up, pushes, reads the lift's line | the same, alone with a grown-up beside them |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 2–20, one try each | 2–20, three tries each; ruler push |
| prediction form | pick a picture (three guess pictures) | sentence + reason |
| why-it-works | contrast picture + ≤ 2 sentences | Claim–Evidence–Reasoning (Logbook, page 9) |

## 3. Pedagogical devices used
- **POE:** guess (page 6), push and read (pages 8–9), explain (page 9 Logbook, pages 11–13).
- **Productive failure:** in the story, Teo joins a dry tube: a bubble rides up under the lift's seal and the push feels springy; Pia fills the tube with water first (page 11). The reader's step 4 shows the bubbles leaving the tube. Demoted to supporting evidence (§13).
- **Fair test (FL-1):** same lift, box, start line; only the hand syringe changes (page 9). **Middle value of three (FL-1)**, 9–12.
- **Dialogic prompts:** Ask, don't tell (page 3).
- **CER**, 9–12 (page 9).
- **Difficulty:** stays 2 (no re-rating). Filling a tube under water and joining it is a new fine-motor skill, but it replaces version 1's scissor build and pins, and it is easier than the Optional syringe item FL+1 (difficulty 3).

## 4. Builds on
- **FL-3:** squeezing air makes it smaller (the bubble from a dry tube; the recall). **MC-3:** lifting a load. **FL-1:** fair test, middle value of three.
- **Later links kept:** DY-1 (a push makes motion), CH-1 (measuring ml with the syringe), FL+1 and FL+2 (two joined syringes).

## 5. Episode premise
Signora Rosa wants the club's water lift to carry her box up to the landing, but her thumb is stiff and pushes only a short way. The wide syringe's push is short: will it lift the box as high as the thin one? Full premise: `content/FL-4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with either hand syringe pushed from line 5 right in, the lift's seal reaches about line 5 (4.5 to 5); the box rises about 25 to 29 mm (oracle, 35 cm tube of 4 mm inside; §13); the thin plunger moves about 38 to 44 mm, the wide one 15 to 17 mm, and the wide push is harder.
- **Designed expected failure:** a dry tube. Its 4.2 to 4.6 ml of air (35 cm tube of 4 mm inside, build run 8) goes ahead of the water and shows as a bubble of about 3.0 to 3.8 ml under the lift's seal; the push feels springy. Fix: fill the tube with water from the hand syringe before joining the lift (steps 2–6).

| symptom | cause | recovery |
|---|---|---|
| a bubble under the lift's seal, a springy push, or the seal does not go back to line 0 | air in the line (designed failure), or water lost at a join | pull the plunger back before you undo a join (hand plunger to line 5); box out through the gate; a grown-up unclips the tube and pulls the lift syringe forward out of the holder; tip down over the jug, pull the tube off the lift's tip and push the lift's plunger right in; a grown-up holds the tube's free end deep in the water while the child pushes the hand plunger right in and pulls it back to line 5; rejoin over the jug, click the lift back in, clip the tube, box back in (stage 2C fix: pressing the box down left the air in the tube) |
| the box stays up when you let go | seal friction holds it (allowed, GUIDANCE 7.1) | normal: pull the plunger back to line 5 |
| the tube slips off or drips | loose tube on a tip | stop, pull back, let go; a grown-up wipes up and pushes it back on as far as it goes; twice: stop for today; before the next session a grown-up cuts the stretched 1 cm off the end, or cuts a new 35 cm piece from the spare tubing (no purchase) |
| the lift syringe wobbles | a thinner barrel than the holder (fit variant) | pull back; a grown-up wraps one strip of paper once round the barrel; still wobbles: for the next session, print stand S (about 56 g) |
| the box sticks or leans | box off its rails | pull back, lift it off, slide it down the rails again; never force it |
| pulled past line 5, or the box touched the top bar | over-push | stop pushing, pull back to line 5, start that try again |
| too hard to push | wide syringe, seal friction | a grown-up pushes with you; never lean on the stand or the box |
| the jug's foot does not stand on both rails | jug foot under 90 mm or over 150 mm (household item) | use another plastic jug (family check, test fit, page 3) |
| step 4: bubbles still come out at the end of the push, or the bubble comes back | the tube holds 5 ml or more (cut longer than 35 cm, or wider than 4 mm inside: 4 mm tube holds 6.3 ml at 50 cm) | a grown-up cuts a new 35 cm piece of any soft tube 4 mm inside (the rest of the 3 m pack, about 2.6 m, or any other; the clip takes 5 to 6 mm outside) (page 10, row 1; fix-r8-FL-4-b) |
| the tube's end does not reach under the water (change of syringe) | jug taller than 16 cm (household item) | found at the test fit (page 3): use a plastic food tub instead, at most 16 cm tall, foot 90 to 150 mm, on both rails, 500 ml poured in from the jug (no purchase; fix-r8-FL-4-b) |

No recovery uses a blade, sanding or a tool outside the kit. Every recovery that undoes a join pulls the plunger back first, and the open end goes into the jug's water, never up near a face (LESSONS 52).

## 7. Time
- **Printing:** as built (stage 2A, `cad/check_mesh.json`, model estimate, no slicer): 64.5 g and 1.96 h (stand 56.7 g, box 7.8 g), 1 plate on a 220 mm bed. **Light tier (0 points)**, 10.4 % under 72 g. No `Shrink pass:` line is needed.
- **A1 mini: native fit** (as built: the stand is 168 × 100 mm and 167.6 mm high, 6 mm under 180; `tools/cad_check.py`, 1 plate).
- **Fits with objects we do not print** (as built, `cad/print_notes.md` Fits): the holder (the slot the lift syringe clicks into from the front, past two ribs on springy fingers; bore 17.2 / 17.7 / 18.2 mm in stands S / M / L = the Week 1 syringe ladder number they are printed for: 17.2 or smaller / 17.7 / 18.2 or larger, because the ladder number is already the free hole (round 1 fix A); M, the default, takes barrels 16.85–17.35 with a free fit and thinner published barrels with play, so the paper strip, then S) · wings resting on the holder's top, 98 mm above the table (up to 36 mm across and 3 mm thick) · box pocket on the plunger's thumb rest (26.6 mm, thumb rest up to 26) · tube clip in front of the tower (neck 4.2, seat 5.6 mm; tube 5 to 6 mm outside) · two rails under the jug's foot (100 mm outer, 80 mm inner: a 90 mm foot rests 5 mm on each). Syringe, tube and jug sizes are assumptions, not measured.
- **Family session (essential, pages 1–13 without Try this too):** 35 min (6–8), 49 min (9–12): comic 8 (part 1 5, part 2 3), guess 2, build and fill 8, Try it 1 3, change 5, Try it 2 3, results card and What did you find? 3, Mark your map 1, the science page 2 (9–12: + 4 more tries 6, ruler 4, Logbook 4). Not timed. **Another day:** Try this too (10 min) and page 14 (10 min). **Show someone:** any time later, not in the session.
- **Adult prep:** the day before, cut the tube and test fit 5 min; set-up on the day 5 min (jug to 500 ml on the rails, paper, phones away).
- **Sum:** 6–8: 5 + 35 + 5 = 45 min ≤ 45. 9–12: 5 + 49 + 5 = 59 min ≤ 60 (round 1, judges C, N, P: the plan on page 2 matches this).

## 8. Bill of materials
**Printed parts** (as built, `cad/fl_4.py`, `cad/parts.json`):
| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| stand | two rails for the jug's foot; holder (open-front U with two springy fingers) that holds the lift syringe tip down, its wings on the holder's top, open in front to read its lines; tube clip; box channel with two lips and a gate at the top; top bar (two ledges) that stops the box at about lift line 8 | 168 × 100 × 167.6 | PLA | S / M / L (holder bore = Week 1 syringe ladder number: 17.2 or smaller S, 17.7 M, 18.2 or larger L; M default); paper strip for a slight wobble |
| box | the load; rides on the lift plunger's thumb rest in a round pocket, kept in the stand's channel by the lips | 40 × 34 × 13 | PLA | none |

As built (model estimate): stand 56.7 g, box 7.8 g = 64.5 g, 1.96 h, 1 plate (stage 1 planned 52 g / 1.8 h). Stands S and L (56.4 / 56.9 g, about 1.7 h each) are printed only if the Week 1 number or the test fit asks; page 2 states the 56 g of a reprint.

**Judgement call (stage 2A):** the stand comes in S / M / L holder bores (the fit-coupon rule for a part that grips a syringe), not one bore with a paper strip, because the published barrels differ by 1.24 mm, far more than one paper wrap takes up; M takes every published barrel (thin ones with play), so plate 1 works for every family without a Week 1 number; a family with a number prints the variant it names, and a wobble or a barrel that will not click in calls for S or L.

**Judgement call (stage 2A):** the top bar is two flat ledges 2.0 mm wide along the tops of the side walls, printed as a short flat overhang, not a bar across the 41 mm channel (a 41 mm bridge) nor a 45° roof (10 mm taller, over the 170 mm envelope), because a flat stop takes the 45 N over-push square on and 2 mm overhangs print on every reference printer.

**Judgement call (stage 2A):** 64.5 g, 12.5 g over the stage-1 plan, still light tier: the tower must be 167.6 mm tall for the box to reach line 8 above a holder that leaves 16 to 30 mm for the tube's bend, and the rails 168 mm long for a 90 to 150 mm jug foot; walls are at 1.8 mm and windowed, and nothing lighter keeps the base steady.

**Home kit, Needed** (GUIDANCE §5.4 home kit names): needle-free syringes, 3: 5 ml (thin), 10 ml (lift), 20 ml (wide); clean, plungers moving smoothly (not necessarily new); only the 10 ml lift syringe needs a numbered line for every 1 ml, the thin and wide need only a line 5; a plain (slip) tip or a screw-collar (luer-lock) tip both work: on a collar tip the tube is pushed onto the tip inside the collar (the collar's thread is not used) · (the top-up, build run 8) aquarium air tube (airline tubing), 35 cm (cut by the grown-up with scissors from the pack of about 3 m), **4 mm inside, 6 mm outside** (the clip holds 5 to 6 mm; 35 cm must hold less than the 5 ml pushed through in step 4: it holds 4.2 to 4.6 ml; 50 cm would hold 6.3 ml), tight on the tips; the rest of the pack stays with the grown-up and gives a new end if the tube stretches · measuring jug, plastic (not glass; a washing-up bowl is not a substitute: the jug's foot must stand on the rails), 1 litre, with a 500 ml line, foot 90 to 150 mm across (check: it stands on both rails; the test fit does this), at most 16 cm tall (the 35 cm tube must reach into its water; build run 8); a taller jug: a plastic food tub instead (no purchase), at most 16 cm tall, foot 90 to 150 mm across (the same rails check in the test fit), with 500 ml poured in from the tall jug (fix-r8-FL-4-b; page 2 Needed and the page 3 test fit; not on page 10: no room, see judge_log) · scissors, for the grown-up only (to cut the tube; stage 4) · water, 500 ml · ruler (9–12).

**Judgement call (round 1, fx-r5-FL-4-1; replaced by rw-r8-FL-4), judges B and A on the tube, orchestrator conflict 3):** the tube stays in the home kit (GUIDANCE §5.4 lists "flexible tubing") with its size printed on page 2, and a 4 mm-inside tube is not accepted with a shorter cut: at 4 mm inside the tube holds 1.26 ml per 10 cm, so only 39 cm or less holds under 5 ml, and the change of syringe needs about 38 cm (tip to clip, over the jug's rim, 3 cm under the 500 ml surface) plus a margin. Step 4's bubbles are the child-visible check, page 10 row 1 the recovery (a tube about 3 mm inside). No top-up (`topups.csv` has the header only). Jugs were not measured; the tipping push is modelled at 500 ml of water for jugs of 80 to 150 g.
**Home kit, Nice to have:** kitchen paper or a cloth (drips; one strip of paper for a loose syringe; round 2, judge B: the experiment does not fail without it, page 3 keeps "wipe spills at once") · pencil (write, or say it) · journey map A3 (mark circle 10) · coloured pencils or markers (map, last page) · yoghurt pots (keep the parts).
**Judgement call (round 2, fx-r5-FL-4-2; replaced by rw-r8-FL-4), judge B, orchestrator decision 1):** the tube is a costed top-up, 1 m of soft silicone tube 3 mm inside, 5 mm outside (5.37 EUR, `topups.csv`), not home kit, because the experiment fails with the tube most homes have (4 mm aquarium tube: 6.3 ml in 50 cm, more than the 5 ml push) and no home-kit alternative at 4 mm keeps the change of syringe's reach (round 1 call above); page 2 prints it in Needed as "top-up", the kit strip says "tube 1 m (top-up)", page 10 row 3's "spare tubing" is the other 50 cm, and row 1's "use a tube 3 mm inside" is this item. The round-1 call above ("stays in the home kit") is replaced by this one. The orchestrator adds the ledger row (`release/topup_ledger.csv` is not this fixer's file).

**Top-up:** aquarium air tube (airline tubing), 4 mm inside, 6 mm outside, a pack of about 3 m, 9.49 EUR typical price (`experiments/FL-4/topups.csv`; the same pack BI-3 and BI-4 use; FL-4 comes first in the year, so the family buys it here). Was 1 m of 3 × 5 mm silicone tube (round 2), a lab-catalogue size that HUMAN_DIRECTIVES 31 no longer allows (Q-053 (a)).

**Judgement call (build run 8, rw-r8-FL-4, Q-053 (a)):** the shorter tube (preference 1) replaces the round-1 and round-2 calls above. 35 cm of 4 mm tube holds 4.2 to 4.6 ml (bore 3.9 to 4.1 mm, assumed, not measured), under the 5 ml push, so step 4 still flushes the tube in one push. The round-1 call's 38 cm path assumed a jug up to 19 cm tall and the end 3 cm under the water; with the jug limited to at most 16 cm tall (Needed row) and the end 2 cm under the water, the path is about 315 mm (tip to clip 34, up over a 165 mm rim about 170, down about 110), so 35 cm leaves about 35 mm. 30 cm would fill more surely (3.6 to 4.0 ml) but leaves no reach in a 16 cm jug. No printed part changes: the clip takes 5 to 6 mm outside (a 6 mm tube is squeezed 0.4 mm in the seat, CAD assert), and the syringe tips go inside a 4 mm bore. Jugs were not measured.

## 9. Safety notes (feeds the Grown-up check)
Safety rules applied, word for word:
- GUIDANCE §7.1 **Pressure:** "nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe. Water systems are open or vented (a hand-pushed syringe-to-syringe hydraulic line with no plug, valve or stored pressure passes; pressure that a syringe holds only by the friction of its own seal after the hand lets go is not "stored pressure" and is allowed: human, 2026-12-03, HUMAN_DIRECTIVES 25); the printed part is the linkage, never the container under pressure." FL-4: hand-pushed, no plug, valve, pump or gas; the box may stay up by seal friction (allowed); the stand holds the syringe and is never under pressure.
- GUIDANCE §7.3 **Liquid in tubes or syringes:** "never put a tube or syringe in your mouth (never suck or blow); never point an open end at anyone; keep faces away from joins and open ends; undo a join only after the push is released (pull back first). Recovery rows never tip an open end up near a face (LESSONS 52)."
- "Pull the plunger back before you undo a join" (orchestrator's limit, not GUIDANCE): printed word for word on pages 3 and 8, and every recovery that undoes a join starts with it.
- GUIDANCE §7.1 **Small parts and tools:** "any part under 30 mm is trapped inside a printed part or handled by the adult" — the syringe tip caps are kept by the adult.
- GUIDANCE §7.3 spills, stop condition, under-3s, who does what, story-world hazards, clean-up: all on pages 2–3, repeated at the steps.

| item | smallest dimension | inspect each session | pinch / moving | liquid |
|---|---|---|---|---|
| stand (printed) | ≥ 30 mm (thin clip and rails: inspect) | yes | top bar meets the box | stands under the jug |
| box (printed) | ≥ 30 mm | yes | moves up to the top bar | no |
| lift syringe 10 ml | ≥ 30 mm; tip cap < 30 mm: adult keeps it | yes | plunger moves | water, friction-held pressure |
| thin syringe 5 ml, wide syringe 20 ml | ≥ 30 mm; tip caps: adult | yes | plunger | water |
| tube | 350 mm long, 4 mm inside, 6 mm outside, cut by the grown-up (under-3s: never round a neck; the spare tubing stays with the scissors) | yes | no | water |
| measuring jug, plastic | ≥ 30 mm | yes (cracks) | no | 500 ml water; only the adult lifts it |
| paper, ruler | ≥ 30 mm | no | no | no |

Over-push: a 30 N push against the top bar would make about 230 to 260 kPa with the thin syringe and 90 to 106 kPa with the wide one (model). The lines "pull a syringe only to line 5" and "stop pushing when the box touches the top bar" keep it away; the top bar keeps the lift's seal in its barrel. Session lines: supervision, check before every session, bin broken bits (page 3).

## 10. Curriculum fit
- **Indicazioni Nazionali (Scienze, fine classe terza / quinta, obiettivi di apprendimento):** "Esplorare e descrivere oggetti e materiali": observing and measuring volumes of liquid with a graduated syringe (reading ml lines, page 8 and 9); "Osservare e sperimentare sul campo" / "Oggetti, materiali e trasformazioni": the behaviour of liquids and of air when pushed (water hardly squashes, air squashes; pages 11 and 13).
- **NGSS science and engineering practices (Appendix F)** the booklet actually exercises: **Planning and carrying out investigations** (a fair test with one variable, the hand syringe, everything else the same; page 9); **Analysing and interpreting data** (the results card, the middle value of three tries; page 9); **Using mathematics and computational thinking** (9–12: push length in mm with a ruler; page 9); **Constructing explanations** (claim, evidence, reasoning in the 9–12 Logbook, page 9; the science page 13). No performance expectation is claimed (round 1, judge G).

## 11. Licence provenance
CAND-006 (seed, "Hydraulic Lift"), read for the concept only. Redesign from concept: no geometry, text or images copied.

## 12. The answer and the story need
- **The answer:** both hand syringes lift the box to the same line, about line 5; the wide plunger moves a much shorter way but needs a harder push.
- **Give-away list:** "same line", "same height", "just as high", "no difference", "both … reach line 5", "as high as each other"; pictures of the lift's seal at line 5 after a push, or two lifts at one height. Mechanism tokens: "same (amount of) water", "5 ml in … 5 ml out", "water can't/hardly squash", "water has nowhere else to go", "the amount is the same", "what goes in comes out". Neutral part names: stand, box, thin syringe, wide syringe, lift syringe.
- **Story need:** Rosa's stiff thumb can push only a short way (set up page 4); the landing is line 5 on the lift and the wide syringe's push is short (page 5). Only the child's result (the wide syringe also reaches line 5) lets Rosa use the wide syringe; she sends her box to the landing on page 12. If the wide syringe lifted it less, she could not.
- **Guesses** (page 6; reasons are surface features, BUILDER rule 13): Teo: "My guess: the wide one lifts it higher. It's bigger!" (wrong). Mira: "My guess: the thin one lifts it higher. Its plunger goes further." (wrong). Pia: "What if it's a tie? It's the same box." (right; she never mentions the water).
- **Recall sentence:** "Squeeze air, and it gets smaller." (Pia, page 11, when Teo's bubble shows; FL-3).
- **Explorer's Question:** "Thin syringe or wide syringe: which one lifts the box higher?" (10 words, no answer token).
- **Next Pull:** Coil by the rain tub with a screw-shaped shell: how could a turning shape carry water up? (FL-5).
- **Glossary:** wide syringe (not big, fat, large) · thin syringe (not small, skinny, little) · lift syringe · line (not graduation, tick) · seal (not rubber end, stopper) · box (not parcel, bus, load) · tube (not pipe, hose).

## 13. Measurement procedure and expected values
- **Lift line.** Start reference: the lift's seal on line 0 (plunger right in) and the hand syringe's seal on line 5 (checked in steps 10 and 18). End: the hand plunger right in. Tool: the lift syringe's own lines (ml), read through the open front of the stand, eyes level with the seal. The child holds and pushes; the child reads; a grown-up may help push. Says or writes the line on the results card.
- **9–12 push length.** With the ruler, on each hand syringe, the distance from line 5 to line 0 (mm).
- **Zero:** every lift reading has 0 = the lift's seal on line 0; every push is measured from line 5 to line 0 (LESSONS 60).
- **Expected values** (`model.py`, `expected.md`; Grown-up only, page 10): lift line about 5 (4.73 to 4.96 with the 35 cm tube of 4 mm inside, lowest corner 4.61); box rise 25 to 29 mm (oracle 25 to 29, p05 24.7); thin push 38 to 44 mm; wide push 15 to 17 mm; push 5 to 10 N (thin), 13 to 23 N (wide); bubble about 3 to 4 ml with a dry 35 cm tube, 4 mm inside (oracle `bubble_low` 3, `bubble_high` 4; p05 to p95 3.02 to 3.78 ml; the tube holds 4.2 to 4.6 ml, under the 5 ml pushed through in step 4; oracle re-run build run 8, rw-r8-FL-4).
- **Verdicts** (effect size modelled, not bench-tested): the two readings fall on the same numbered line in 87.0 % of simulated families and within half a line in 87.3 %; the alternatives the wrong guesses predict differ by 2.2 to 2.9 times. The push difference (9–12 ruler) is 24.5 mm, ratio 17.3: **clear**. The planned failure: the bubble is **clear** (ratio 16.5, at least 3.3 ml); the lower reading it causes ranges from **marginal** to **clear** (0.55 to 1.50 ml, 35 cm tube of 4 mm inside), so a family cannot count on it, so it is demoted to supporting evidence (LESSONS 58): the story relies only on the bubble.
- **Household items that set the result:** none. The reading is in ml on the lift syringe itself, so a different syringe bore changes only the rise in mm (25 to 30), not the line. The jug sets only steadiness (model: 1.9 to 2.5 N at 500 ml, jugs 80 to 150 g, not measured); the family check is that its foot rests on both rails.

## 14. Page plan
`tools/booklet_format.py FL-4`: 14 pages (cover 1; adult 2–3; comic 4–6; instructions 7–10; comic 11–12; map 13; last 14). Blocks in reading order are in `contract.page_plan`; the required lines of pages 2 and 3 are in `contract.required_lines` by id. Nothing sends the reader back: the tube and syringe safety block, the jug line and the stop line are printed in full on pages 7, 8 and 9; the pull-back line is printed at the change (page 8). Page 14 activity: maze, follow the water pipe from the syringe to the lift (PAGE12_ROTATION row 10).

Measured with `tools/page_skeleton.py` (`scratch/FL-4/s1r5-FL-4/skel.md`, every required and safety line written in full, 11 pt, line height ≥ 1.35):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 238.7 | 28.3 | 10.6 | 1 | yes | met |
| 3 | 205.7 | 61.3 | 23.0 | 1 | yes | met |
| 7 | 219.3 | 47.7 | 17.9 | 1 | yes | met |
| 8 | 199.2 | 67.8 | 25.4 | 1 | yes | met |
| 9 | 196.1 | 70.9 | 26.6 | 1 | yes | met |
| 10 | 215.0 | 52.0 | 19.5 | 1 | yes | met |

SKELETON OK; every 10 % target met. Page 2 has the least room (28.3 mm, 10.6 %): translations run 10 to 30 % longer, so it is the first page to overflow in an edition. The page ladder: 12 pages are 196 mm (adult) and 85 mm (instructions) short, more than one trim can save, so 14 pages were decided at once (1 penalty point).

## 15. What depends on what
In `contract.depends_on`: the rails' width and the 500 ml jug (tipping lines; CAD hand statics 1.94 N at least with the jug, 0.2 N without); the holder's bore S / M / L and its ribs (test fit, step 7, wobble row); the top bar height (top-bar lines; line 8.0 nominal, 6.3 to 9.6); the open front showing lines 0 to 6 (steps 11 and 19); the tube clip (step 7, test fit); the box's 7.8 g (model); 1 plate (page 2); 65 g and 2.0 h (pages 1 and 2).

## Gears and pins
None. FL-4 uses no gears and no pins, so it does not touch MC-1's standard. `experiments/MC-1/cad/print_notes.md` and `mc_1.py` still list FL-4 as a pin reuse (version 1); that note can be corrected by the orchestrator.

## Files outside this scope (for the orchestrator)
- (Corrected in round 1, fx-r5-FL-4-1:) `experiments/FL-4/cad/` and `content/FL-4/script.md` are version 5 as built (stages 2A and 2B); build from them.
- `print/a1mini.md` and `release/YEAR_BOM.md` still describe version 1.
- `design/PAGE12_ROTATION.md` row 10 fits as written (syringe, pipe, stairwell landing, heavy box).
- FL+1's spec says the pressure "ends when they let go"; with seal friction it may not (allowed now by GUIDANCE 7.1), so its wording should be checked when it is built.
- Prompt and GUIDANCE did not differ: the prompt's safety quote matches GUIDANCE 7.1; its added line is the orchestrator's and is met.
