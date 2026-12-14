---
exp_id: DY-3
code: DY-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Rubber-band Racer"
tier: core
week: 27
arc: 4
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
print_hours: 1.92
filament_grams: 58
mass_model: corrected
mass_at_risk: true
source_candidates: [CAND-181]
licence_provenance: redesign-from-concept
status: stage1
---

# DY-3 — Rubber-band Racer

## 1. Concept
A wound-up rubber band stores energy, and when it unwinds that energy turns the axle and moves the car; more winds store more, but slipping wheels and rubbing waste some of it.
- **6–8:** the more you wind the band, the farther the car goes, until the wheels start to slip.
- **9–12:** stretching and twisting the band stores elastic energy; unwinding turns it into motion. Distance grows with the number of winds, but not in exact proportion, because wheel-spin and friction waste part of the stored energy.

Science note (judge M): targets "more winds always means proportionally farther": in the model 10 winds go about twice as far as 5, but 20 winds go less than four times as far (ratio 3.5 nominal), because the coast after the band goes slack is the same for every count and, with a strong band, the wheels spin at the start. The booklet says only what the model supports (contract `model_checks`).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | receives the chassis with the straw bushings already clipped in by the adult; slides axles through, pushes wheels on, hooks the band; winds by counting turns out loud; marks landing spots | full build on the adult-prepared chassis (bushings already captive), including the tyre bands; plans the test; measures distance and time; works out speed |
| reading | read-aloud by the adult | reads alone |
| steps the child does | first run: bare rear wheels, no tyre bands; then tyres on; 3 tests at wind counts the child chooses (between 5 and 20, one of them 20), one run each | first run on bare rear wheels, then tyres on; 4 tests: 5, 10, 15, 20 winds, three runs each, middle value; (timing each run and speed = distance ÷ time are Try this too, another day) |
| 6–8 choice (changes the outcome) | chooses the three wind counts to compare (for example 5, 10 and 20; one of them is 20, the count of the guess) and predicts which runs farthest; their counts make their own result | answers "Did 10 winds go twice as far? Did 20 go four times as far?" from the middle values; chooses what to change in Try this too |
| show someone | shows someone the racer and asks them to guess how far it goes with their chosen winds | explains to someone why 20 winds don't go four times as far as 5 |
| prediction form | pick a picture: short, middle or long run for the biggest chosen wind count compared with the smallest | sentence + number: "If 5 winds go __ m, 10 winds go __ m, because…" |
| why-it-works | contrast picture (few winds: short arrow; many winds: long arrow; too many: spinning wheels) + ≤ 2 sentences | Claim–Evidence–Reasoning with their table and a quick bar chart |

## 3. Pedagogical devices used
- **POE:** guess the distance for each number of winds → run → explain. Introduced MS-1.
- **5E:** episode spine.
- **CER (9–12):** Why It Works; reasoning names stored energy and what wastes it.
- **Productive failure:** the first run on smooth floor with bare plastic wheels: the wheels spin in place and the car barely moves. The fix (rubber-band tyres in the wheel groove) is Pia's to find. Introduced MS-1.
- **Dialogic prompts:** "Where did the push come from?", "Where is the energy going when the wheels spin?", "If we double the winds, will it go double the distance? How could we check?"
- **Guided-discovery fading:** chassis assembly is pictured; tyre fix and the "how many winds" plan are open.
- **Fair test:** same floor, same start line, same direction, only the number of winds changes (DY-1: "we changed only the angle").

## 4. Builds on
- **Earlier episodes:** MC-1 (axles turning in bearings, wheels fixed on an axle; turns counted); DY-1: the fair test only, restated in the booklet as a stand-alone line ("One test, one change"), never named or pointed back to (DY-1 is being redesigned, HUMAN_DIRECTIVES 29; no squeezed bottle anywhere).
- **Prerequisites for an optional entry:** not optional.

## 5. Episode premise
The courtyard's "parcel run": a neighbour on the ground floor wants small notes carried along the corridor to the bin store without anyone walking. The children build a rubber-band racer and must find how many winds carry it to the line. Fourth episode of Arc 4. Full premise: `content/DY-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model estimate, not bench-tested; `expected.md`):** tyres on, smooth hard floor: 5 winds 1.14 m, 10 winds 2.09 m, 15 winds 3.03 m, 20 winds 3.97 m (spread over all assumptions p05 1.63 m). 20 ÷ 5 = 3.5. The story line is at 3 m (15 winds). Values depend on the bands: the child's own numbers count.
- **Designed expected failure (productive failure):** bare plastic rear wheels spin on a smooth floor and the car moves only a little. It is an explicit first trial (§2). Try-it-first: Try It says "Try it: leave the rear wheels bare, wind 10 times and let go. How far does it go?" before the characters' panel. The characters' failure panel comes after that line, so the reader's own build can fail first; the recovery appears only in the If-it-doesn't-work box or the Story Return, not in the step text. Recovery: stretch one rubber band into each rear wheel's groove as a tyre; the next run goes metres.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| wheels spin, car hardly moves | no grip on a smooth floor | rubber-band tyres in the rear wheel grooves; or start more gently (fewer winds) |
| band unwinds but the axle does not turn | band slips on the axle hook | loop the band over the hook collar's post; one turn of tape on the skewer under the collar (adjustable) |
| wheel turns on the skewer | wheel hub loose on this skewer | tighten the hub's clamp band, or add one turn of tape on the skewer under the hub (adjustable feature) |
| car curves to one side | axle not square or a wheel wobbles | check that both straw bushings sit in the matching clip pairs (they are keyed square); push wheels fully onto the marked line |
| axle binds, car stops early | straw squeezed by a clip that is too tight | print the next-larger chassis (clip size S→M→L), or use a thicker straw |
| band snaps | over-wound or old band | use two linked bands; stop at 20 winds; the adult replaces worn bands |

## 7. Time
- **Printing:** ≈ 1.9 h, 57 g on the corrected mass model (Q-009). The pre-Q-009 plan (64 g, 3.4 h) re-estimates to about 80 g, 4.3 h, so the parts are slimmed:
  - chassis: 4 mm rails 8 mm high, crossbars 60 % height; clips unchanged → 17.2 g, 0.5 h
  - wheels (×4): 6 mm wide, 3 mm rim, 3 spokes; hub collet unchanged → 4 × 5.2 g = 20.8 g, 0.6 h
  - hook collar: open ring with a spoke to the clamp hub → 2.8 g, 0.1 h
  - axle-square gauge: L of two 8 mm strips instead of a plate → planned 2.5 g; as built 125 × 45 mm (110 mm mark) 4.1 g, 0.1 h
  - big rear wheels (×2, Try This Too): same lean wheel at Ø 76 → 2 × 6.5 g = 13.0 g, 0.4 h
  - plate overhead (2 plates) 0.3 h. Total 56.3 g, 1.9 h.
- **Family session:** 6–8: 45 min; 9–12: 60 min.
- **Adult prep:** 15 min: cut two skewers to 110 mm and snip off the points (adult only; ends blunt); cut the four 15 mm straw bushings (use the gauge) and clip them into the chassis, so the child receives the chassis with captive bushings; lay the marked string from DY-1 along a smooth floor.
- **As built (stage 2A, s2a-r7-DY-3):** 58.0 g, 1.92 h, 2 plates, light tier (`cad/check_mesh.json`, model estimate): chassis 18.9 g, wheel 4 × 5.0 g, hook collar 2.2 g, gauge 4.1 g, big wheel 2 × 6.4 g. A1 mini: native fit.
- Mass at risk (pre-Q-009 estimate): the CAD design must stay ≤ 72 g and ≤ 3.6 h on the corrected model (`tools/check_mesh.py`).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| chassis | ladder frame with two pairs of snap clips that hold straw pieces as axle bushings, keyed so axles sit square; a front anchor peg for the band | 150 × 58 × 16 (4 mm rails; clips 16 high) | PLA | straw clips S/M/L = straw ladder #3/#4/#5; each size is a whole chassis file (letter on the label pad) |
| wheels (×4) | Ø 60 mm spoked wheels with a groove for a rubber-band tyre; hub is a press-fit bore sized for a 3–4 mm skewer with flexing fingers; loose: one turn of tape on the skewer (grown-up). Judgement call: the small hub-clamp bands of the prepared spec are dropped (fewer parts, no small loose bands) | Ø 60 × 15 (rim 6, hub 15) | PLA | — (tape adjusts) |
| hook collar | collet hub on the rear skewer with a hook post beside it for the band loop; open 32 mm ring (size and guard); the band winds on the hub above the ring, never on the ring | Ø 32 × 12 | PLA | — (clamp adjusts) |
| axle-square gauge | L-shaped gauge (two 8 mm strips) to check the axles are square and to mark the 15 mm straw and 110 mm skewer lengths from the stop face | 125 × 45 × 3 | PLA | — |
| big rear wheels (Try This Too, 9–12) | Ø 76 mm version of the wheel, same hub | Ø 76 × 15 | PLA | — |

All parts print flat, no supports; wheel spokes and the chassis ladder are open frames (no bridges over 20 mm). Load-bearing walls (clips, collet, collar) ≥ 1.6 mm. Every printed part is ≥ 30 mm (smallest: hook collar Ø 32), so no small parts. Judgement call (stage 2A): gauge long arm 125 mm so the 110 mm skewer mark fits.

**Home kit (HOME_KIT names):** Needed (matches booklet page 2 item for item): wooden skewers (adult-cut) ×2 + 1 spare, 3–4 mm; straws ×1, 5–7 mm wide; rubber bands ×4, about 6–8 cm (2 linked as the long band, 2 as tyres) + 2 spare; string about 5 m; a ruler and a marker (grown-up marks the string every 50 cm and the dot on one back wheel); the grown-up's household scissors (cut skewers and straw; grown-up only); tape (start line; a loose wheel). A smooth, dry, hard floor ≥ 5 m (not carpet); smaller home: a 3.5 m hallway with 15 winds at the most, or 2.5 m with 10 winds and the fourth mark as the line (model estimates). Judgement call (R r2): the alternative is printed on p2 (short), p3 set-up (full) and p14 Try this too. Nice to have: pencil, journey map on paper, coloured pencils or markers, a clock or timer (9–12 Try this too), yoghurt pot. Judgement call: ordinary adult household scissors cut a 3–4 mm wooden skewer (snip, then snap), so no side cutters are needed. Judgement call: the string is marked fresh by the grown-up rather than reused from DY-1, because DY-1 is being redesigned (HUMAN_DIRECTIVES 29) and may no longer ship a marked string.

**Top-up:** none (yearly Core top-up cap EUR 40, HUMAN_DIRECTIVES 28: untouched).

## 9. Safety notes (feeds the Grown-up check)
- **Rotating and launched parts (rule 21, F15):** the racer runs along the floor, away from people and pets; nobody stands in its path. Fingers and hair stay away from the rear axle while it is wound. Release by letting go on the floor, never in the air. The wheels are smooth with no sharp edges.
- **Elastic bands (F15):** a stretched band can snap; wind only to 20 turns; hold the car low and point it away from faces while winding; the adult checks bands for cracks and replaces worn ones.
- **Sharp tools (F14):** the adult cuts the skewers and snips both points off before the session; the cut ends are blunt. The adult also cuts the four straw bushings.
- **Small parts (F13):** the adult cuts the four 15 mm straw bushings and clips them into the chassis before the session, so the child receives the chassis with captive bushings and never handles loose straw pieces. GUIDANCE §7.1, word for word: "any part under 30 mm is trapped inside a printed part or handled by the adult"; "anything that spins or flies is guarded and never aimed at a person". Younger children in the house: keep spare straw and small bands away from toddlers; store the racer assembled.
- **Magnets, batteries, heat, chemicals, water, pressure:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the printer.
- **What the adult does:** prints; cuts skewers and blunts their ends; cuts the straw bushings and clips them into the chassis; checks bands; asks before helping ("what do you think is wrong?").
- **What the child does:** assembles, winds, runs, measures, records, decides the fix.
- **Clean-up:** unhook the motor band so it does not perish under tension; store the racer.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — energy and its transformations in simple everyday devices; technology — build a simple device and evaluate it; mathematics — measure length and time, compute a simple rate (9–12).
- **NGSS (K–6 practices):** planning and carrying out investigations; using mathematics (speed = distance ÷ time); designing solutions (engineering: fix the traction). Content pointer: 4-PS3-1 / 4-PS3-4 (energy and motion; design a device that converts energy).

## 11. Licence provenance
- Source candidate CAND-181: Design Squad "Rubber band car" via howtosmile (https://www.howtosmile.org/resource/rubber-band-car); FLEET blog (https://archive.fleet.org.au/blog/rubberband-car/); Home Science Tools (https://learning-center.homesciencetools.com/article/rubberband-car-project/). Recorded licences: FLEET ©; HST © (all rights reserved).
- **Redesign from concept: no geometry, text or images copied.** The straw-bushing chassis, collet wheels and hook collar are original designs; CDs, faucet washers and putty from the source are not used.

## 12. Stage 1 decisions (s1-r7-DY-3, 2026-12-10)
- **Concept / variable:** a wound band pulls the back axle round as it unwinds; more winds, farther. One variable: the number of winds (5–20). Big wheels are Try this too only.
- **Answer:** more winds take the racer farther (≈ 1 / 2 / 3 / 4 m for 5 / 10 / 15 / 20 winds, not four times at 20); bare wheels only spin. Neutral part names: chassis, wheel, hook collar, gauge, big wheel.
- **Story need:** the note must stop on Signora Rosa's chalk line 3 m away (six 50 cm marks, set up on page 5), not past it into the puddle (page 4). Only the measured runs say which count stops there (15 winds, page 12). Without the runs the story cannot end.
- **Guesses (surface reasons):** Teo 5 winds ("tiny car, a little push is plenty", wrong, short); Mira 20 winds ("the most, so it surely gets there", wrong, overshoots); Pia 15 winds ("far, but not the farthest mark", right).
- **Recall:** "One test, one change: we change only the winds and keep all else the same." (stand-alone, no back-reference: fix-r7-DY-3-r1) and, for MC-1, "A wheel fixed on its axle turns with it, and the axle turns in its holder." (page 7). Next Pull towards DY-4 (station 23).
- **Stations:** 22 → 23 (`tools/ids.py`).
- **Figures:** `make_figs.py` will set `L10N_LABELS = True`.
- **Difficulty:** 2 (fix-r7-DY-3-r1, judge P round 1: the rubber-band motor on a hook collar and the tyres are a new device).
- **Time:** prep 15 min (skewers 5, straw 3, test fit 3, string 2, set-up 2) + session 45 / 60 min + tidy 3 min; print about 1.9 h the day before. Session within the cap (45 / 60).
- **Grams:** planned 56 g, about 1.9 h (as built 58 g, 1.92 h) (light tier; planned ≤ 65 g). Racer alone (chassis, 4 wheels, collar) about 41 g; gauge 4.1 g as built; big wheels 13 g. Model estimates.
- **Safety rules quoted (GUIDANCE §7.1):** "Printing is a grown-up job. Print in a ventilated room; children stay away from the running printer."; "sharp tools stay with the adult"; "anything that spins or flies is guarded and never aimed at a person". §7.3 lines: check before every session, younger children, who does what, stop condition, story-world hazards (nobody in the racer's path), clean-up. No water: no spills line. No orchestrator limit differs from GUIDANCE.
- **Judgement call:** the hub-clamp bands are dropped (small loose bands, an extra part); a loose wheel is fixed with tape by the grown-up.
- **Judgement call:** the string is marked by the grown-up the day before (DY-1's string may not exist after its redesign).

## 13. Expected-result model (`model.py`, `expected.md`; modelled, not bench-tested)
- The prepared model was rewritten: it put the whole wind count into wheel-spin, so 5 and 20 winds gave the same distance ("not visible"), and it used 40/70 mm wheels the spec does not have. The new model: band torque = pre-tension + per-wind part; winds above the tyres' grip are spun away; each remaining wind = one wheel turn (π × 60 mm); then a fixed coast.
- **Winds 5 → 20 (the booklet's effect):** clear, ratio 6.9 (6–8, one try) and 11.2 (9–12, middle of three). Simulated homes: 2.2 % not visible, 95.6 % clear. 5 → 10: 4.8 % not visible, 91.6 % clear.
- **Designed failure, bare → tyres at 10 winds:** clear, ratio 10 / 17.5; homes 0 % not visible, 99.6 % clear. The story pattern (bare wheels spin, tyres run metres) holds over the range.
- **Worst case, all assumptions at once:** winds effect not visible (0.02 → 0.08 m: band too weak for its pre-tension to beat the grip-limited start); bare wheels at the grippiest floor equal tyres. Reported, not a stop (homes < 5 % not visible, ≥ 2/3 clear).
- Try this too (big wheels 76 mm): main effect marginal (6–8) / clear (9–12); supporting only.

## 14. Measured page fit (`tools/page_skeleton.py`, scratch/DY-3/s1-r7-DY-3/skel.md)
Pages: 14 (page ladder: adult 363.6 mm, instructions 687.5 mm)

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 221.6 | 45.4 | 17.0 | yes | met |
| 3 | 142.0 | 125.0 | 46.8 | yes | met |
| 7 | 190.3 | 76.7 | 28.7 | yes | met |
| 8 | 182.8 | 84.2 | 31.5 | yes | met |
| 9 | 127.4 | 139.6 | 52.3 | yes | met |
| 10 | 187.0 | 80.0 | 29.9 | yes | met |

SKELETON OK. Page 2 has the least room (45 mm): translations run 10–30 % longer, so it overflows first; page 3 has 125 mm free, so Grown-up check blocks can move to page 3 (keep each safety line with its job). The skeleton sets `.page.build table{font-size:11.3pt}`: a 5-column logbook table at 11 pt measured 10.76 pt on page 10 (a shrink in the renderer); stage 2B should keep tables at ≥ 11.3 pt or check `small_text`.
Page plan: contract `page_plan`; nothing points back to an earlier page; the winding safety line is printed in full on pages 3, 8 and 9.
