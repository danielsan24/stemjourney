---
exp_id: DY-1
code: DY-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Straw Rocket Range"
tier: core
week: 24
arc: 4
row: R06
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 48}
print_hours: 1.6
filament_grams: 53
source_candidates: [CAND-211]
licence_provenance: redesign-from-concept
status: prepared
---

# DY-1 — Straw Rocket Range (version 3, stage 1 by s1-r7-DY-1, 2026-12-10)

Pages: 14 (page ladder: adult 432.6 mm, instructions 815.5 mm)

> **Stage 1, run 7 (s1-r7-DY-1, 2026-12-10): redesign without a squeezed bottle** (HUMAN_DIRECTIVES 29, Q-043 answered (c): a printed part is never the pressure boundary of a hand-squeezed bottle, even an open one). The run-5 spec, contract, CAD (`cad/`, `model.py`, `expected.md`, `pages.json`), premise and script are kept, superseded, in `experiments/DY-1/superseded_run5/`. Pages: 14, decided by `tools/page_ladder.py`; every measured page fits (`SKELETON OK`, §14). Print tier: **light** (stage 2A model estimate from `cad/check_mesh.json`: about 53 g, 1.6 h, one plate; §7). Nothing here has been sliced, printed or bench-tested. The effect sizes are modelled (`model.py`, `expected.md`), not bench-tested.

**Design in one line.** One printed **launcher** stands with the front edge of its foot on a tape launch line outdoors. It has three **holes**, at 5°, 45° and 80° above the ground. Each child has their **own bendy drinking straw** (a name tape with their initial on the short end, never shared). The child bends the straw like an L and pushes its long arm into a hole from the back, up to the bend; a paper rocket, rolled on the printed **former**, slides onto the long arm. The child lies behind the launcher and blows **one short, hard puff** into the short arm. The child puts a paper marker at the rocket's nose, three tries per hole, keeps the middle marker, and sees which hole's marker is farthest (9–12 also counts heel-to-toe steps).

Kept the same: the rocket, the person blowing, one short, hard puff, and the launch line.

**Judgement call:** the child's own breath through their own straw, not a bottle, a pump or any printed air path, because HUMAN_DIRECTIVES 29 forbids a squeezed bottle, and with breath nothing printed carries the air: the straw is bought, the launcher only holds it at an angle, and the push ends the moment the child stops blowing. Nothing printed goes in a mouth.

**Judgement call:** a **bendy** straw, not a straight one, because a straight straw at 80° would put its mouth end below the ground behind a hole at a child's height; the bend lets the long arm sit at 5°, 45° or 80° while the short arm comes back to the child's mouth at about the same height (the back end of every hole is 100 mm above the ground, the bend just behind it). Bendy straws are the one specific item of the home kit's straws.

**Judgement call (fix-r8-DY-1-r1, judge B r1): no home fallback for the bendy straw.** Checked against the hole geometry (`scratch/DY-1/fix-r8-DY-1-r1/straight_straw.py`): a straight straw that reaches 40 mm behind a hole's back end puts the mouth end at 97 mm high for hole 5 (usable), but at 72 mm for hole 45 and 61 mm for hole 80, where the 80° straw runs almost straight down under the hole body and the child's face would sit under the launch path: not usable. A straw taped into an L at a crease is not offered, because a crease narrows the bore unpredictably and no check of it is possible here. So a home without bendy straws uses the top-up pack (§8 Top-up); the page-2 Needed row says so.

**Judgement call:** one launcher with three holes (5°, 45°, 80°), not three separate printed parts or a pivoting arm, because the angle is then fixed by the print and cannot slip during a puff, moving the straw from one hole to the next is one action, and there is one part to inspect. The holes are named by their numbers, which name the variable, never the result.

**Judgement call:** holes at 5° and 80°, not 10° and 75°, because with breath (a weaker, more variable push than the run-5 squeeze) the 10/45/75 set is clear in only about 30 % of simulated homes with three tries; 5/45/80 is clear in 77 % (marginal 23 %, not visible 0 %), which meets HUMAN_DIRECTIVES 25 / Q-042.3 (§13; scan in `scratch/DY-1/s1-r7-DY-1/angles.py`).

**Judgement call:** one person blows all nine tries (in the story, Teo), because two children's puffs differ more than one child's puffs do; each child may launch their own rocket afterwards in Try this too, always through their own straw.

**Judgement call:** no printed size variants (no S/M/L launcher), because the part that varies is the bought straw: a thin straw that is loose in its hole gets tape wrapped round it where it sits in the hole, turn after turn, until it is snug, and a straw too fat for the 7.4 mm holes is swapped for a thinner one (straws are in the home kit). The former (7.5 mm) takes the rocket over any straw from 5 to 7 mm.

**Judgement call:** the child lies on their tummy behind the launcher, not standing or kneeling, because the short arm of the straw is about 100–150 mm above the ground, the face then stays behind the holes and low, and a lying child cannot step into the lane.

**Judgement call:** outdoors (a yard, a courtyard or a quiet path on paving, a dry day with little wind), or a large indoor hall, because hole 80 rises about 0.9 to 2.4 m (model) and the lane must be about 10 m long; this is not a season flag. **Indoor alternative (judge R, round 1): added in run 9 after Q-054 (human, 2026-12-13, "Yes, both")**: page 3 set-up: a large hall (a gym or community hall) with a ceiling at least 3 m high over the whole lane, the same 10 m lane, nothing breakable, no lamp, window or picture within reach of a rocket; page 1 facts "outdoors, or a large hall"; page 13 restates the hall conditions in full (no pointer back, HUMAN_DIRECTIVES 24).

**Judgement call:** 9–12 measure in heel-to-toe steps from the launch line (as in run 5), because the kit's only measuring tool is a 30 cm ruler; the same child's step is the same every time, and the answer is which hole is farthest.

## 1. Concept
A puff of breath pushes air along a straw into a paper rocket with a closed nose, and the direction of the straw (the angle) decides how far the rocket goes: the middle hole sends it farthest.
- **One variable:** the hole the straw lies in (5°, 45° or 80°). Kept the same: the rocket, the person blowing, one short, hard puff, and the launch line.
- **6–8:** three markers per hole; the middle marker of hole 45 is the farthest; holes 5 and 80 both land short.
- **9–12:** the same, counting heel-to-toe steps from the launch line to each marker; three tries per hole, the middle value, a dot chart; the distance rises from hole 5 to hole 45 and falls again to hole 80.

Science note (judge M): targets "pointing straight at the target goes farthest" (Mira) and "pointing up like a real rocket goes farthest" (Teo). A harder puff for one hole is not a fair test, so the puff and the person blowing are kept the same and the middle of three tries is used. The booklet does not claim that 45° is the best of all angles: it is the best of these three holes (the model puts the best angle near 35–45°, nearly flat between 30° and 50°).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts a name tape on their own straw, rolls and tapes the rocket on the former, makes two tape fins, bends the straw and moves it from hole to hole, asks "Lane clear?", blows, puts the markers | the same, and counts heel-to-toe steps to each marker, writes the table, takes the middle value, draws the dot chart |
| reading | read-aloud by the adult | reads alone |
| record | three paper markers per hole; keeps the middle one; ticks which hole's marker is farthest | table 3 holes × 3 tries, middle values, dot chart, CER |
| prediction form | pick a card: hole 5, hole 45 or hole 80 | sentence + reason: "I think hole __ will go farthest because…" |
| choice that changes the outcome | Try this too (page 13): chooses which puff to test, soft or hard, guesses whether it lands farther or closer than their usual puff, three puffs in hole 45, compares the middle marker with their hole-45 marker | Try this too (page 13): names one change, the puff or the rocket's length, three tries each (usual rocket, then changed) in hole 45, compares the middle markers |
| why-it-works | contrast picture (three paths from one launcher) + ≤ 2 sentences | Claim–Evidence–Reasoning from their own table |
| show someone | shows someone the three middle markers and asks them to guess first | explains the dot chart |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (which hole) → Try It (markers) → Why It Works. First introduced in MS-1.
- **5E:** the ten-beat spine (MS-1).
- **CER (9–12):** Why It Works, from their own table.
- **Productive failure:** the reader's first launch has an open nose (the build steps never close it); the air rushes out of the front and the rocket drops by the launcher. Try It says "Try it" at step 11 before the characters' failure panel on page 11; the fix (fold the tip twice and tape it, blunt) is only in the If-it-doesn't-work box (page 9) and the Story Return. Helper line: "let it fail, then ask: Where did the air go?".
- **Dialogic prompts:** "Why do you think so?", "Where did the air go?", "What did you keep the same?"
- **Guided-discovery fading:** Arc 4 opener, so the build is fully pictured.
- **Fair test and repeated trials (since FL-1):** change one thing (the hole), keep the rocket, the person blowing, the puff and the launch line the same; three tries per hole; the middle value.
- **Difficulty (decision 13):** stays **1** (orchestrator, run 8: not re-rated). Each skill and the earlier Core episode that already asked for it: pushing a straw into a printed hole and blowing through one's own straw: **AC-1** (week 18, straws pushed into the printed holder's sockets, then blown); bending the bendy straw at its ready-made bend: the same straw handling as AC-1, one bend that the straw already has; tearing and pressing short pieces of tape onto paper (seam, two fins, the nose): **MC-2** (week 3, the paper dancer taped together by the child; the grown-up cuts) and **AC-1** (a turn of tape round a loose straw); rolling a paper strip round a rod: the everyday skill of rolling paper round a pencil (no earlier Core episode builds a paper tube), and page 7 lets a grown-up hold the paper and tear the tape while the child presses it on; one short, hard puff: **AC-1** (blowing into a straw). No skill needs fine motor beyond these.

## 4. Builds on
- **FL-4 (Lift with Water):** a push from one place travels through a tube and moves something somewhere else; here the push of a breath travels through air in a straw. Recall sentence (page 5, Teo): "A push on a syringe went through water and lifted a box."
- **FL-1:** the fair test and the middle value of three.
- **Prerequisites for an optional entry:** none; no part from an earlier booklet.
- **Recalled by DY-2** (passed, run 6): its page 5 says "kept the squeeze the same"; with this design it must say what is kept the same here (the puff). The line above that starts "Kept the same:" is the one to recall; a DY-2 fixer changes the recall line (HUMAN_DIRECTIVES 29).

## 5. Episode premise
The courtyard of Spindle Street: Signora Rosa chalks three circles for Saturday's landing game (near, middle, far) and says each player must name their hole before the game. Ines has printed a launcher with three holes; each child has their own bendy straw. The children must find which hole lands farthest. Full premise: `content/DY-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model, §13):** hole 45's middle marker is the farthest, about 1.5 to 4.5 m from the launch line (nominal 2.5 m); hole 5 (nominal 1.1 m) and hole 80 (nominal 0.8 m) both land shorter, about 0.4 to 2 m; hole 45 goes about three times as far as hole 80. The three tries of one hole can differ by about a metre.
- **Designed expected failure (productive failure):** the build steps make a tube with both ends open; the first puff (step 11, "Try it") sends the air straight out of the front, and the rocket drops about 0.1 to 0.6 m from the launch line (model). Fix (page 9 help row and the Story Return only): fold the tip over twice and tape it closed, blunt. Modelled: clear in 100 % of 200 simulated homes (§13).
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| rocket drops by the launcher (designed) | nose open: the air rushes out of the front | fold the tip over twice and tape it closed: blunt, never pointed |
| straw slips in its hole, or the rocket goes off crooked (fit, loose) | a thin straw in the 7.4 mm hole | wrap tape round the straw where it sits in the hole, turn after turn, until it is snug |
| straw won't go into a hole (fit, tight) | a straw wider than 7 mm | stop, never force it; use a thinner straw |
| rocket won't slide onto the straw | rolled too tight | roll a new one round the former, a little looser |
| rocket tumbles or flies off sideways | fins bent or crooked | press the fins flat, one on each side, straight along the rocket |
| markers far apart for one hole | puffs differ | the same person blows, the same way each time: one short, hard puff; keep the middle marker |
| rocket lands on a roof or in a tree | the story-world height hazard | leave it there; never climb; roll a new rocket from a spare strip |
| the child feels dizzy | many hard puffs close together | stop, sit up and breathe normally; a few calm breaths between puffs |

## 7. Time, weight and printing
- **Printing (hand estimate, stage 1; not drawn, not sliced):**
  - **launcher** ×1: a flat foot about 90 × 75 mm, 3 mm thick, with an arrow pointing down the lane; three holes side by side (30 mm apart; left to right from behind: 5, 45, 80), each a pointed (rhombus) hole body 30 mm long along its axis, 7.4 mm bore, 1.6 mm wall, its back end 100 mm above the ground and 40 mm behind the launch line, at 5°, 45° and 80°; each held by a 2.4 mm web to the foot, the three webs tied by one cross wall; the numbers 5, 45 and 80 cut in the foot behind the back end of each hole (8 mm tall, 0.8 mm deep, read from behind). 75 × 90 × 131 mm (CAD). About 48 g, 1.3 h (model estimate).
  - **former** ×1: rod 7.5 mm, 110 mm free above a 20 mm round knob (130 mm overall), printed standing on the knob with a 5 mm brim. 20 × 20 × 130 mm (CAD). About 6.5 g, 0.2 h (model estimate).
  - **total about 53 g, 1.6 h, one plate (model estimate, `cad/check_mesh.json`, stock print settings). Tier: light** (≤ 72 g and ≤ 3.6 h, 0 points). Stage 1 planned about 37 g; the webs and cross wall that let the hole bodies print without supports and stand a sideways push on a straw add the rest.
- A1 mini: native fit (the tallest part is the launcher, 131 mm; the former with its 5 mm brim fits; `tools/cad_check.py` and `tools/a1mini.py`, stage 2A). HUMAN_DIRECTIVES 15.
- **Fits:** straw in its hole: bought straw 5–7 mm in a 7.4 mm bore (clearance 0.4–2.4 mm; adjustable feature: tape wrapped round the straw, turn after turn, until snug); the hole's length (30 mm) holds the angle within about ±2° even with play (model tilt noise 2°). Rocket on straw: rolled on the 7.5 mm former, about 0.5 to 2.5 mm clearance plus the paper's slack. No variant (Judgement call above). Bought object: the straw only.
- **Print notes for stage 2A:** foot on the bed; the 80° tube is nearly upright and the 5° tube nearly flat (teardrop bore or a thin support for the 5° tube); no words on the parts, numbers and an arrow only.
- **Family session:** 6–8: 35 min; 9–12: 48 min.
- **Adult prep:** the day before: print about 1.6 h (unattended), test fit 3 min, paper 3 min (3 strips, 9 markers). Session day: set-up 5 min (lane, launch line). Clean-up 3 min.
- **Sum (session day):** set-up 5 + session 35 + clean-up 3 = **43 min (6–8, cap 45)**; 5 + 48 + 3 = **56 min (9–12, cap 60)**.
- **Weather note (not a season flag):** outdoors on a dry day with little wind.

**Judgement call (stage 2A):** holes 30 mm apart, not about 25, because a rocket with 12 mm tape fins on one straw then clears the next hole body (asserted in `assembly_checks()`); the foot stays 90 mm wide.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| launcher | foot on the launch line; three holes hold the straw at 5°, 45° or 80° | 75 × 90 × 131 | PLA | — (tape on a thin straw) |
| former | the paper is rolled round it | Ø 7.5 × 130 (knob Ø 20) | PLA | — |

**Home kit, Needed** (HOME_KIT names: straws, paper, tape, pencils):
- **straws**: one bendy drinking straw for each child who blows, their own, never shared, and one spare; an ordinary thin one (5 to 7 mm across), plastic or plant-based plastic (PLA), single-use or reusable, not a wide one for thick drinks. Paper straws are not offered: no check that one holds the bend and lasts nine puffs is recorded. No bendy straw at home: the top-up pack below (a straight straw does not work, Judgement call above). Measured range of real straws: **not measured** (`print/fit_coupon/print_notes.md` gives 5 to 8 mm for shop straws). The result does not depend on the straw's width within 5–7 mm except through the puff, which is the same for every hole. Family check (test fit, page 2): the long arm slides into a hole up to the bend and stays at the angle; a straw too fat for the holes is swapped for a thinner one.
- **paper**: printer paper, 3 strips of 100 × 60 mm (a grown-up cuts them; 2 are spares; the 9–12 Try this too needs one more) and 5 sheets cut in half for 9 markers (one half spare).
- **scissors (grown-up only, the day before)**: cutting the strips and the marker halves.
- **ruler (grown-up)**: measuring the 100 × 60 mm strips.
- **pencil**: to write 5, 45 or 80 on the markers and each child's initial on their name tape.
- **tape**, 12 to 25 mm wide, about 2 m in all (seam, two fins, the nose, a name tape on each straw, the launch line).

**Home kit, Nice to have:** journey map, A3 or 2 × A4 (mark circle 19) · coloured pencils or felt pens (map and last page) · a yoghurt pot (keep the parts).
**Not used (was in run 5):** a plastic bottle (HUMAN_DIRECTIVES 29), printed straws, the three tops.
**Top-up (only for a home with no bendy straws):** one pack of bendy drinking straws, ordinary thin (5 to 7 mm), plastic or plant-based plastic (PLA), not paper, 40 or more; typical EUR 3.00 a pack (booked in `release/topup_ledger.csv` by the orchestrator, run 8: prices checked in the US and Italy; year total EUR 32.70 of 40).

## 9. Safety notes (feeds the Grown-up check)
| part or item | smallest dimension class | inspect each session | pinch / rotating / load / pressure | notes |
|---|---|---|---|---|
| launcher | ≥ 30 mm (75 × 90 × 131) | yes (the three hole bodies, their webs and the cross wall) | none; holds a straw only | never in a mouth |
| former | ≥ 30 mm (130 long) | yes | none | never in a mouth |
| bendy straw (bought) | ≥ 30 mm | yes (not split) | carries the child's own breath; no stored pressure | one per child, their own name tape, never shared; binned or washed and kept for that child |
| paper rocket | ≥ 30 mm (about 85 × 8 mm) | yes (nose taped blunt, fins flat) | it flies | paper and tape only; it sits on the straw's far end and cannot be breathed in |
| paper markers | ≥ 30 mm | no | none | — |
| scissors (prep only) | adult-only | — | sharp | never in the session |

**GUIDANCE §7 rules applied, quoted word for word:**
- §7.1: "anything that spins or flies is guarded and never aimed at a person." → page 3 and page 8 (repeated in full), page 13 Try this too; the straw points down an empty lane; nobody stands in the lane.
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." → page 2.
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present)" → every part is over 30 mm; the scissors are used by the grown-up the day before only.
- §7.1: "**Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe." → nothing is sealed and nothing is stored: the push is the child's breath and ends when they stop blowing. No bottle at all (HUMAN_DIRECTIVES 29: a printed part is never the pressure boundary of a hand-squeezed bottle).
- §7.3 "**Liquid in tubes or syringes (only episodes that have it):** never put a tube or syringe in your mouth (never suck or blow)…" → not applicable: there is no liquid. Blowing through one's own clean drinking straw is its ordinary use; no printed part goes in a mouth.
- §7.1: magnets, batteries, heat, chemicals, lasers, glass mirrors, microbes, balloon pieces → none.
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." → page 3: the launcher's hole bodies and webs, the former.
- §7.3: "**Younger children in the house:** one under-3s sentence that names the broken bits … and where small or loose parts are stored out of their reach" → page 3 (a snapped edge of a hole; the parts and the straws out of reach).
- §7.3: "**Who does what:** a "You do: … / The child does: …" split" → page 3.
- §7.3: "**Stop condition:** an explicit "Stop if …" line naming what ends the session (a crack, a leak, a loose part) and what to do then" → page 3 names the launcher, the former, a split straw, a dizzy child and anyone walking into the lane.
- §7.3: "**Story-world hazards:** every hazard the comic shows (open water, a tool, a height) is named here with its rule" → page 3: the courtyard launches, "Clear!", the rocket on the low roof (never climb), the story's printer.
- §7.3: "**Clean-up and disposal:** what is kept for later episodes, what is recycled, and that broken bits go in the bin." → page 3 (straws binned or washed and kept for that child only).
- GUIDANCE §5.3 "Flight parts … blunt nose of radius ≥ 12 mm" applies to printed flight parts; the rocket is paper and tape, not printed; its nose is folded twice and taped blunt and it is never aimed at a person.

**Lines added in this spec (orchestrator's limits, not GUIDANCE):**
- **Hygiene (HUMAN_DIRECTIVES 29, orchestrator's limit, not GUIDANCE):** "Straws: one for each child, never shared. Each child blows only through their own straw, marked with a name tape with their initial. Nobody puts the launcher, the former or a rocket in their mouth." (page 3; "Your straw is only yours: never share it." page 7; "Only your own straw." page 8; clean-up: "Each child's straw goes in the bin or is washed and kept for that child only.")
- **Breath:** "Blow out, never suck in." "A child who feels dizzy stops and breathes normally; take a few calm breaths between puffs." (page 3; repeated on page 8; help row page 9).
- **Launch area:** "Find a flat lane about 10 m long and 3 m wide, with nobody in it." 10 m: the farthest landing any simulated home can see is 8.7 m (§13).
- **Who launches:** "One launcher at a time", "Lane clear?" / "Clear!", "Everyone else stays behind the launch line. Nobody goes into the lane until the child's mouth is off the straw." (page 3; repeated on page 8 and page 13).
- **Eyes and face:** "The child lies behind the launcher, face behind the holes, and never looks down the front of a straw." (page 3; repeated on page 8 and page 13). "Never point a straw at anyone." (page 7).
- **The rocket:** "The rocket's nose is folded and taped blunt: never add a point, a pin, clay or coins." (page 3).
- **Height (story-world hazard):** "never climb to get a rocket: roll a new one." (page 3; help row page 9).

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: osservare e sperimentare forze e movimento; Tecnologia: realizzare un oggetto e verificarne il funzionamento; Matematica ("Relazioni, dati e previsioni"): misurare con unità non convenzionali, rappresentare dati in un grafico, il valore centrale.
- **NGSS (K–6 practices):** planning and carrying out investigations (one variable, three tries); analysing and interpreting data (the middle value, a dot chart); constructing explanations. Content links: K-PS2-1 (pushes of different directions on the motion of an object) and 3-PS2-2 (patterns of motion, seen in repeated trials, predict the next landing) as pointers.

## 11. Licence provenance
- Source candidate CAND-211: NASA JPL "Make a Straw Rocket" (https://www.jpl.nasa.gov/edu/learn/project/make-a-straw-rocket/) and Scholastic "Drinking-straw rockets" (https://www.scholastic.com/parents/school-success/learning-toolkit-blog/drinking-straw-rockets-science-activity.html). Recorded licence: Scholastic © (all rights reserved); the JPL page carries no licence in our records. Read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** The launcher with three fixed-angle holes for a bendy straw, the former and the paper-marker method are original.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** hole 45 sends the rocket farthest; hole 5 and hole 80 both land shorter.
- **Give-away list:** "hole 45" (or "45", "the middle hole") with farthest / wins / far circle as a result; "hole 5 / hole 80 lands short / near"; any picture before page 11 that shows hole 45's marker or path farthest. Neutral part names: hole 5, hole 45, hole 80.
- **Mechanism (never in a guess, never before page 11):** "stays up longer", "in the air longer", "up and forward", "lands too soon", "goes up, not forward", "shares the push".
- **Story need:** Signora Rosa's landing game: one puff, land in the far circle, and every player names their hole before the game ("Name your hole first. No swapping!", page 5). Resolved on page 12 by the child's result: the children name hole 45, and Teo's rocket lands in the far circle. Without the test they cannot know which hole to name.
- **Story distances (drawn, not printed as numbers; from the launch line):** near circle about 1 m, middle about 1.7 m, far about 2.5 m (nominal model: hole 5 1.09 m, hole 80 0.79 m, hole 45 2.49 m).
- **Guesses (page 6; surface reasons):** Mira: "My guess: hole 5." "It points right at the far circle." (wrong; Best Wrong Guesses). Teo: "My guess: hole 80." "Real rockets point at the sky!" (wrong). Pia: "My guess: hole 45." "It's the middle one of the three." (right, surface reason; the mechanism is first said after the test, by Teo).
- **Recall sentence (page 5, Teo):** "A push on a syringe went through water and lifted a box."
- **Explorer's Question (11 words):** "Which hole sends the paper rocket farthest: 5, 45 or 80?"
- **Next Pull (page 12):** a toy windmill in Rosa's flowerpot on the courtyard bench turns in the breeze, slows and stops; Teo: "A windmill! How could it spin longer?" (next Core station DY-2, station 20).

### Glossary (one word per idea)
| child word | banned synonyms |
|---|---|
| rocket | missile, projectile, dart |
| launcher | holder, base |
| hole (5, 45, 80) | slot, socket |
| straw | launch tube, pipe, barrel |
| former | mandrel, rod |
| marker | flag, sock |
| name tape | label, sticker, name flag |
| launch line | start line, starting line |
| farthest | furthest, longest |
| heel-to-toe step | pace, stride, foot-length |
| puff | squeeze, blast, huff |
| middle value | average, mean |
| angle (9–12) | slope, elevation |

### Science statements × variants (truth table; stage 2A checks them against the model)
| statement | hole 5 | hole 45 | hole 80 | open nose |
|---|---|---|---|---|
| "Blowing pushes air along the straw. The closed nose stops the air, so the air pushes the rocket off." | true | true | true | false (the air rushes out of the front) |
| "Hole 5 sends the rocket mostly forward, but it lands very soon." | true (in the air about 0.2 s) | — | — | not used |
| "Hole 80 sends it mostly up. It stays up for a long time but moves forward slowly." | — | — | true (about 1.0 s; forward speed about a sixth of hole 5's) | not used |
| "Hole 45 shares the push between up and forward, so it goes farthest of the three." | — | true (about 0.7 s; forward speed about 70 % of hole 5's) | — | not used |
| 6–8: "Hole 45 sends the rocket up and forward. It stays up and keeps going." | — | true | — | not used |
| "The puff is the same for every hole. Only the straw's direction changes." | true | true | true | true (same puff) |

### Model checks (text against the model's own outputs)
| where | text | model output | result |
|---|---|---|---|
| p4 hook, p12 return | holes 5 and 80 reach about the near circle (about 1 m), hole 45 the far circle (about 2.5 m) | d5 = 1.09 m, d80 = 0.79 m, d45 = 2.49 m nominal | ok |
| p10 What to expect | hole 45 about 1.5 to 4.5 m from the launch line | d45 p05–p95 1.47–4.55 m | ok |
| p10 What to expect | holes 5 and 80 about 0.4 to 2 m | d5 0.78–1.82, d80 0.44–1.46 m | ok |
| p10 What to expect | hole 45 about three times as far as hole 80 | d45/d80 = 3.16 nominal | ok |
| p8 step 11, p11 Teo's flop, p9 help row | with the nose open the rocket drops within about half a metre | open nose 0.10–0.56 m; clear against a taped try in 100 % of simulated homes | ok |
| p10 What to expect | the three tries of one hole can differ by about a metre | puff sd 25 % of the energy: about 0.6 m per try at 2.5 m | ok (assumed, not measured) |
| p13 science, Teo's why p12 | hole 5 lands soon; hole 80 stays up for a long time | flight time 0.20 s (5), 0.74 s (45), 1.00 s (80) | ok |
| p3 lane 10 m | the lane is long enough | farthest landing at the most powerful corner 8.7 m | ok |
| p2 outdoors | hole 80 would hit lamps and ceilings indoors | apex hole 80: 1.33 m nominal, 0.85–2.38 m (p05–p95), 4.4 m at the most powerful corner | ok (reason for outdoors) |

## 13. Measurement procedure and expected values
- **One zero:** every distance is measured from the **launch line**, a strip of tape across the ground; the front edge of the launcher's foot touches it. The rocket's distance is from the launch line to the rocket's nose where it stops (the marker's front edge goes at the nose).
- **6–8:** after "Clear!" and with the child's mouth off the straw, the child walks to the rocket, puts a marker (the hole's number written on it) at its nose and brings the rocket back behind the launch line. Three markers per hole; the child picks up the nearest and the farthest and leaves the middle one. Reading by eye, from behind the launch line beside the launcher.
- **9–12:** the same, and before picking up, the child stands with heels on the launch line and walks heel to toe to each marker's front edge, counting; writes the count; takes the middle value of three. Tool: the child's own feet. Who holds: nobody; who reads: the child.
- **Numbers the adult is told (page 10, upside down), to be computed by stage 2A from `model.py` into `oracle.json`:**

| id | what | unit | value (model) | tolerance |
|---|---|---|---|---|
| d45_lo | hole 45, lower end (p05) | m | 1.5 (1.47) | 0.3 |
| d45_hi | hole 45, upper end (p95) | m | 4.5 (4.55) | 0.5 |
| d_other_lo | holes 5 and 80, lower end | m | 0.4 (0.44) | 0.2 |
| d_other_hi | holes 5 and 80, upper end | m | 2 (1.82) | 0.3 |
| ratio_45_80 | hole 45 ÷ hole 80 | × | 3 (3.16) | 0.5 |
| open_nose_max | open nose, hole 45, farthest | m | 0.5 (0.56) | 0.2 |
| lane_len | lane length on page 3 (≥ farthest landing) | m | 10 (8.7) | 1 |

**Expected-result model:** `experiments/DY-1/model.py`, report `experiments/DY-1/expected.md` (`tools/expect.py DY-1`). Effect size modelled, not bench-tested. The run-5 model (a squeezed bottle) is in `superseded_run5/`.
- **Effect (hole 45 farther than the longer of holes 5 and 80):** 6–8, three tries, the middle marker: nominal 1.40 m against 0.41 m noise, ratio 3.4, **clear**; simulated homes (200, every assumption drawn at once): clear 77.0 %, marginal 23.0 %, not visible 0 %. 9–12: clear 77.5 %, marginal 22.5 %, not visible 0 %. Passes HUMAN_DIRECTIVES 25 / Q-042.3. Hole 45 is seen farthest of the three in 100 % of simulated sessions.
- **Every assumption at its worst at once** (0.008 J, 1.8 g, cd 2.0, long slide): 0.80 / 1.18 / 0.33 m, ratio 2.0, marginal; hole 45 still seen farthest in 98 % of sessions. Reported, not a stop.
- **The planned failure (open nose):** 0.10 to 0.56 m against a taped rocket's 1.1 m or more; clear in 100 % of simulated homes. Kept.
- **Rejected by the model:** holes 10/45/75 with three tries: clear about 31 % (80 homes, scan); with five tries 69 % but the session would run over its cap. 5/45/80 with three tries: 77–80 %.
- **Breath assumptions (all assumed, not measured):** puff energy 0.008–0.030 J (mouth pressure about 2–6 kPa over about 85 mm of straw, less leakage); puff-to-puff variation 25 %; straw tilt in its hole 2°.
- **Household item that sets the result:** the straw (width 5–7 mm: leakage, so the puff energy, the same for every hole). Measured range: not measured; covered by the energy range. Family check: the test fit (page 2).
- **Not modelled:** wind, ground slope.

## 14. Page plan and measured page fit

`tools/page_ladder.py DY-1` (run 7): 12 pages are 184 mm (adult) and 71 mm (instructions) away, more than a trim can save, so no trim pass; **DECIDED: 14 pages (1 penalty point)**. `experiments/DY-1/pages.json` holds the decision. Plan (`tools/booklet_format.py DY-1`): cover 1; adult 2–3; comic part 1 4–6; instructions 7–10; comic part 2 11–12; map 13; last page 14.

Measured with `tools/page_skeleton.py scratch/DY-1/s1-r7-DY-1/skel.md --numbers 2,3,7,8,9,10` (every word of the draft at full type size, line height 1.35, pictures as grey boxes of their planned size):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 216.3 | 50.7 | 19.0 | 1 | yes | met |
| 3 | 216.3 | 50.7 | 19.0 | 1 | yes | met |
| 7 | 218.0 | 49.0 | 18.3 | 1 | yes | met |
| 8 | 237.6 | 29.4 | 11.0 | 1 | yes | met |
| 9 | 163.5 | 103.5 | 38.7 | 1 | yes | met |
| 10 | 196.4 | 70.6 | 26.4 | 1 | yes | met |

**SKELETON OK.** Every 10 % target is met. Translations run 10–30 % longer than English: page 8 (29 mm free, 11 %) is the first that could overflow in an edition (its launch and breath safety block is repeated in full and cannot be cut); then step pictures shrink first, or steps move to page 9, which faces page 8.

| page | blocks in reading order (required unless marked) |
|---|---|
| 1 | title "Straw Rocket Range", cover (the courtyard, three chalk circles, the launcher with empty holes, a straw and a rocket in the children's hands; no landing shown), Explorer's Question, facts (bands, difficulty 1, session 43 / 56 min, print about 1.6 h and 53 g, builds on FL-4) |
| 2 | What you need: who's who strip; part tiles launcher ×1 (holes 5, 45, 80), former ×1; Needed row (straws: their own, never shared); Nice to have row; Grown-up check: plan line, times; the day before: printing, print pack, clear the prints, holes smooth; test fit (straw into each hole to the bend; rocket onto the straw; tape a loose straw; a thinner straw if too fat; never force; a new part before the next session); paper (scissors stay with you) |
| 3 | Grown-up check, continued: set-up (outdoors, lane 10 × 3 m, launch line, markers numbered); "anything that spins or flies is guarded and never aimed at a person"; one launcher; "Lane clear?" "Clear!"; everyone behind the line; nobody in the lane until the mouth is off the straw; lies behind the launcher, face behind the holes, never look down the front of a straw; blow out, never suck in; nose blunt; straws one per child, never shared, name tape; nothing printed in a mouth; dizzy: stop; supervision; You do / The child does; check before every session; stop if (launcher, former, straw, dizzy, lane); under-3s; story-world hazards; clean-up (straws binned or washed for that child); Ask, don't tell |
| 4–5 | comic part 1, panels 1–8: the courtyard; Rosa chalks near, middle and far circles; Ines's launcher with holes 5, 45, 80; each child gets their own straw with a name tape; Rosa: "Name your hole first. No swapping!"; all names spoken by panel 8; Teo's recall sentence |
| 6 | panels 9–12: Prediction Moment (Mira hole 5, Teo hole 80, Pia hole 45, each card held by its guesser), Guess-then-Go; **Guess first!** box; hand-off |
| 7 | Build it: "Never point a straw at anyone. Your straw is only yours: never share it."; parts strip; steps 1–8 (name tape; roll; tape the join; slide off; fin; second fin; bend the straw; long arm into hole 45 from the back); fair-test line; two straw help rows |
| 8 | Try it: the launch and breath safety block repeated in full; steps 9–18 (9 launcher on the launch line; 10 rocket on; 11 **Try it**: lie behind, "Lane clear?" "Clear!", one short, hard puff; 12 mouth off, marker at the nose; 13 rocket back; 14 two more times; 15 9–12 heel-to-toe steps; 16 middle marker; 17 hole 5; 18 hole 80); stage 2B splits any step with two actions |
| 9 | What did you find: the guess repeated, the three middle markers to tick, "Not sure yet", My choice for the landing game; If it doesn't work (7 rows; the open nose first; dizzy) |
| 10 | 9–12 Logbook: table 3 × 3 with middle values, dot chart, CER; What to expect (grown-up only, upside down) |
| 11–12 | comic part 2, panels 13–22: Teo puffs first, the rocket drops by the launcher ("Pfft!"), the open nose, Pia folds and tapes it blunt; the fair test (same rocket, Teo blows every try, one short, hard puff), "Lane clear?" "Clear!"; a rocket from hole 80 lands on the low shed roof, "Leave it. We never climb."; the middle markers: hole 45 farthest; Mira keeps her guess; Teo's why; at the game they name hole 45 and land in the far circle; Next Pull (the windmill). 22 panels. |
| 13 | Congratulations + mark the map (circle 19, trail to 20); The science of launch angle (three paths from one launcher; ≤ 2 sentences); two Try this too bubbles with the launch and own-straw lines repeated (6–8: chooses a soft or a hard puff to test against the usual puff; 9–12: names one change, puff or rocket length); Show someone |
| 14 | … in everyday life (4 tiles: a ball thrown far, a garden hose arc, a long jumper, a frog's jump); activity (PAGE12_ROTATION row 19, type S): spot the differences between two launches |

No text sends the reader back: every safety line a step needs is printed again on pages 7, 8 and 13.

**Figures (for stage 3):** `make_figs.py` sets `L10N_LABELS = True` (the opt-in l10n figure hook), so every figure label is a real SVG `<text>` that `tools/l10n.py` can extract.

## 15. What depends on what
- hole angles 5°, 45°, 80° → model angles, part marks, guess cards, cover, steps 8, 17, 18, story circles, science diagrams.
- hole back end 100 mm high, 40 mm behind the launch line, 30 mm long, 7.4 mm bore, holes 30 mm apart (CAD `dy_1.py`, asserted against `model.py` INPUTS in `oracle()`) → model launch point, test fit, straw range 5–7 mm.
- launcher tips under about 0.15 N forward / 0.2 N sideways at hole height (model estimate, `cad/assembly_checks.json`) → one hand holds the foot while a straw goes in and during the puff (load_steps).
- straw in front of the hole about 100 mm (bendy straw long arm about 150 mm) → model, rocket length.
- former 7.5 mm → rocket fit, model diameter 7.9 mm.
- paper strip 100 × 60 mm → rocket mass assumption (1.0–1.8 g), Needed row, paper prep.
- launch line (the zero) → every distance, steps 9, 12, 15, What to expect, story circles.
- session 35 / 48 min, set-up 5, clean-up 3 → page 1, page 2 Times.

Judgement call (s3-r7-DY-1, page 13): laid out for real, page 13 fits at 14 pages (256.5 of 267 mm) with no type change and every safety line in full: map strip 44 x 30 mm, worked example 32 x 28 mm, science pictures 26 mm high, the two Try this too bubbles side by side (2:3), the 9-12 science sentences run as one paragraph, and "Show someone" moved into the Well done box; no page ladder step was needed, because the rough 358 mm skeleton stacked every sentence and picture full width.
Judgement call (s3-r7-DY-1, comic): the asset library has no lying or kneeling pose, so the launching child is drawn lying (make_comic.py lying(), with the character's traits) and Signora Ines stands right beside them, within reach, behind the launch line, rather than kneeling.
Judgement call (s4-r7b-DY-1, cover): no hole on the cover holds a straw, because a loaded hole 45 would show one prediction option (the right one) before the guess.
