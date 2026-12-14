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
print_hours: 1.3
filament_grams: 41
source_candidates: [CAND-211]
licence_provenance: redesign-from-concept
status: prepared
---

# DY-1 — Straw Rocket Range (version 2, stage 1 by s1r5-DY-1, 2026-12-04)

Pages: 14 (page ladder: adult 436.2 mm, instructions 792.1 mm)

> **Stage 1, run 5 (s1r5-DY-1, 2026-12-04): done.** Pages: 14, decided by `tools/page_ladder.py`; every measured page fits (`SKELETON OK`, §14). Print tier estimate: light (hand model about 39 g, 1.5 h; capcheck's ×1.25 correction gives about 49 g, still light; §7). The prepared design (a base with an angle arc, a pivoting bottle cradle, one neck adapter with S/M/L straw bores, three formers and a fin jig; angle notches 15° to 75°) is replaced by a smaller one: the bottle stands upright and the child swaps one of three printed **tops** (10°, 45°, 75°), each with its own printed **straw**. Nothing here has been drawn in CAD, sliced, printed or bench-tested. The effect sizes are modelled (`model.py`, `expected.md`), not bench-tested.

> **Stage 2A, run 5 (s2a-r5-DY-1, 2026-12-04): CAD done** (`cad/dy_1.py`). As built: 40.7 g, 1.28 h, one plate, light tier (model estimate, not sliced); A1 mini: native fit. Tops 32 × 32 × 38 mm (head 32 × 18), straw 7.0 × 4.0 × 90 (inside 4.0, was 4.4), former 8.0 × 130. Part names and counts unchanged. `cad/oracle.json` reruns `model.py` with the CAD's straw tips: every planned number moves by ≤ 0.02 m. Placements (arrow down the lane, the face zone, the launch line as the one zero) are in `cad/features.json`. The empty bottle with a top tips with about 0.02 N: one hand holds the neck while the rocket is slid on.

**Design in one line.** An empty 500 ml plastic bottle stands on a tape launch line outdoors. A printed top pushes into its mouth; a printed straw in the top points down the lane at 10°, 45° or 75° (one top each). A paper rocket, rolled on the printed former, slides onto the straw; one hard two-hand squeeze sends it off. The child puts a paper marker at the rocket's nose, three tries per top, keeps the middle marker, and sees which top's marker is farthest (9–12 also counts heel-to-toe steps).

**Judgement call:** three fixed tops (10°, 45°, 75°) and an upright bottle, not a pivoting arm with five notches, because the angle is then exact and cannot slip during a squeeze, the bottle stands on its own base instead of in a cradle, there is no pivot fit and no notch fit, the print drops from about 60 g planned to about 39 g, and three tops match three children's three guesses (low, middle, steep).

**Judgement call:** printed straws (one per top), not a bought drinking straw, because a bought straw is 5 to 8 mm depending on the shop (`print/fit_coupon/print_notes.md`), which would need S/M/L bores in all three tops and a matched former; a printed straw has one size, so the former (straw + 1.0 mm) always gives the same clearance and no straw size check is needed. The printed part keeps the child word "straw", so the title "Straw Rocket Range" (already on the map) stays true; the Needed row asks for no drinking straw.

**Judgement call:** tops at 10° and 75°, not 15° and 75°, because with 15° the paper rocket's slide after landing and the bottle's height bring the low top close to top 45 (simulated homes with one try: clear 1 %, not visible 4 %); 10° makes the effect clear in 94–96 % of simulated homes with three tries (§13). The tops are named by their numbers, which name the variable, never the result.

**Judgement call:** both bands do three tries per top and keep the middle one (6–8: the middle paper marker of three, picked by eye), because with one try per top the effect is only marginal in most simulated homes (squeeze-to-squeeze variation of about 15 %); three markers per top make "the middle of three" something a 6-year-old can see on the ground.

**Judgement call:** outdoors only (a yard, a courtyard or a quiet path, on a dry day with little wind), because top 75 rises about 1.5 to 3.5 m (model) and would hit most ceilings, and the lane must be about 12 m long; the story is set in the courtyard. This is not a season flag: any dry, calm day works.

**Judgement call:** 9–12 measure in heel-to-toe steps from the launch line, not in metres, because the kit's only measuring tool is a 30 cm ruler and a lane of 2 to 7 m would take many ruler lengths; the same child's step is the same every time, so the comparison is fair, and the answer is which top is farthest, not a distance in metres.

## 1. Concept
A squeeze pushes air up a straw into a paper rocket with a closed nose, and the direction of the straw (the angle) decides how far the rocket goes: the middle top sends it farthest.
- **One variable:** the top in the bottle (10°, 45° or 75°). Kept the same: the rocket, the squeeze (both hands, one quick clap), the launch line, the bottle.
- **6–8:** three markers per top; the middle marker of top 45 is the farthest; tops 10 and 75 both land short.
- **9–12:** the same, counting heel-to-toe steps from the launch line to each marker; three tries per top, the middle value, a dot chart; the distance rises from top 10 to top 45 and falls again to top 75.

Science note (judge M): targets "pointing straight at the target goes farthest" (Mira) and "pointing up like a real rocket goes farthest" (Teo). A harder squeeze for one top is not a fair test, so the squeeze is kept the same and the middle of three tries is used. The booklet does not claim that 45° is the best of all angles: it is the best of these three tops (the model puts the best angle near 40–45°, flat between 40° and 50°).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | rolls and tapes the rocket on the former, makes two tape fins, swaps the tops, asks "Lane clear?", squeezes, puts the markers | the same, and counts heel-to-toe steps to each marker, writes the table, takes the middle value, draws the dot chart |
| reading | read-aloud by the adult | reads alone |
| record | three paper markers per top; keeps the middle one; ticks which top's marker is farthest | table 3 tops × 3 tries, middle values, dot chart, CER |
| prediction form | pick a card: top 10, top 45 or top 75 | sentence + reason: "I think top __ will go farthest because…" |
| choice that changes the outcome | Try this too: chooses a circle (near, middle, far) and the top to hit it | Try this too: a rocket with no fins against one with fins |
| why-it-works | contrast picture (three paths from one bottle) + ≤ 2 sentences | Claim–Evidence–Reasoning from their own table |
| show someone | shows someone the three middle markers and asks them to guess first | explains the dot chart |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (which top) → Try It (markers) → Why It Works. First introduced in MS-1.
- **5E:** the ten-beat spine (MS-1).
- **CER (9–12):** Why It Works, from their own table (MS-1/MC-1 band).
- **Productive failure:** the reader's first launch has an open nose (the build steps never close it); the air rushes out of the front and the rocket drops by the bottle. Try It says "Try it" at step 11 before the characters' failure panel on page 11; the fix (fold the tip twice and tape it, blunt) is only in the If-it-doesn't-work box (page 9) and the Story Return. Helper line: "let it fail, then ask: Where did the air go?" (MS-1).
- **Dialogic prompts:** "Why do you think so?", "Where did the air go?", "What did you keep the same?"
- **Guided-discovery fading:** Arc 4 opener, so the build is fully pictured.
- **Fair test and repeated trials (since FL-1):** change one thing (the top), keep the rocket, the squeeze and the launch line the same; three tries per top; the middle value (6–8: the middle marker of three).
- **Snail-lengths:** not used (distances are metres; the 9–12 unit is the child's own heel-to-toe step, introduced on page 8 in one line).
- **Difficulty (decision 13):** stays **1**. New skills: rolling paper round a former and folding tape fins (fine motor, the same as the prepared spec's rolled rocket), and counting heel-to-toe steps (9–12 only; counting, not a new method). The middle of three is FL-1's. No re-rating.

## 4. Builds on
- **FL-4 (Lift with Water):** a push from one place travels through a tube and moves something somewhere else; here the push travels through air. Recall sentence (page 5, Teo): "A push on a syringe went through water and lifted a box." (one plain sentence, no booklet named; FL-4's spec read for the idea only).
- **FL-1:** the fair test and the middle value of three.
- **Prerequisites for an optional entry:** none: DY-1 opens Arc 4; no part from an earlier booklet, no fit-coupon number needed.

## 5. Episode premise
The courtyard of Spindle Street: Signora Rosa chalks three circles for Saturday's landing game (near, middle, far) and says each player must name their top before the game. Ines has printed three tops. The children must find which top lands farthest. Full premise: `content/DY-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model, §13):** top 45's middle marker is the farthest, about 3 to 7 m from the launch line (nominal 4.5 m); top 10 (nominal 2.5 m) and top 75 (nominal 2.2 m) both land shorter, about 1.5 to 4 m; top 45 goes about twice as far as top 75 (ratio 2.1 at every corner). The three tries of one top can differ by about a metre.
- **Designed expected failure (productive failure):** the build steps make a tube with both ends open; the first squeeze (step 11, "Try it") sends the air straight out of the front, and the rocket drops about 0.1 to 0.8 m from the launch line (model). Fix (page 9 help row and the Story Return only): fold the tip over twice and tape it closed, blunt. Modelled: clear in 100 % of 200 simulated homes (§13).
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| rocket drops by the bottle (designed) | nose open: the air rushes out of the front | fold the tip over twice and tape it closed: blunt, never pointed |
| air hisses at the top, or the top slips out | cone loose in this bottle's mouth | push it in with a twist; still loose: a grown-up wraps one layer of tape round the cone |
| rocket won't slide onto the straw | rolled too tight | roll a new one round the former, a little looser |
| rocket tumbles or flies off sideways | fins bent or crooked | press the fins flat, one on each side, straight along the rocket |
| markers far apart for one top | squeezes differ | the same squeeze each time (both hands, one quick clap); keep the middle marker |
| rocket lands on a roof or in a tree | the story-world height hazard | leave it there; never climb; roll a new rocket from a spare strip |
| straw loose in its top (fit, loose) | socket printed large | a grown-up wraps one layer of tape round the straw's end |
| straw won't go into its top (fit, tight) | socket printed small | stop, never force; a grown-up prints the L tops before the next session |

## 7. Time, weight and printing
- **Printing (hand model, stage 1; not drawn, not sliced):**
  - top 10, top 45, top 75 (as built, `cad/dy_1.py`): a cone (17.5 mm at the tip to 24 mm, 20 mm long, 5 mm air channel) that wedges into the bottle's mouth, under a round head 32 mm wide and 18 mm tall; a press socket (7.05 mm, 15 mm deep) for the straw at 10°, 45° or 75° above the ground when the bottle stands upright, opening on a flat facet square to the straw (the rocket's back end stops on it); the number (10, 45, 75) and an arrow that points the way the straw points cut into the head's top face; the size letter M (L on the L tops) cut into the cone's tip. 32 × 32 × 38 mm. About 8.7 g, 0.25 h each (model estimate).
  - straw ×3: tube 7.0 mm outside, 4.0 mm inside (wall 1.5), 90 mm long (15 mm in the socket, 75 mm out), printed standing with a 5 mm brim; tip rounded. About 2.9 g, 0.08 h each.
  - former: rod 8.0 mm (straw + 1.0 mm), 120 mm free above a 20 mm round knob (130 mm overall), printed standing on the knob with a 5 mm brim. About 5.8 g, 0.16 h.
  - **total about 41 g, 1.3 h, one plate (CAD, `cad/check_mesh.json`, model estimate, not sliced). Tier: light** (≤ 72 g and ≤ 3.6 h, 0 points).
- **A1 mini: native fit** (the longest part, the former, is 130 mm; every part fits 180 mm with its brim; `tools/cad_check.py`, 1 plate). HUMAN_DIRECTIVES 15.
- **Fits:** straw in its socket: press fit, socket 7.05 mm for the 7.0 mm straw (GUIDANCE §5.3 press −0.05 to +0.10); variant **L tops** (socket +0.15 mm, 7.20) for too tight; adjustable feature: one layer of tape round the straw's end. Cone in the bottle's mouth: the taper takes any mouth from 18 to 23.5 mm inside (a 28 mm-cap PCO 1881 neck is about 21.7 mm inside: nominal, cited, not measured here); adjustable feature: one layer of tape round the cone; self-locking taper (half-angle about 9°). Rocket on straw: 8.0 mm former over a 7.0 mm straw: about 1.0 mm clearance plus the paper's own slack; no variant (the former is printed to printed). Bought objects: the bottle's mouth (above); the paper is ordinary printer paper (about 0.1 mm thick).
- **Print notes (as built, `cad/print_notes.md`):** tops cone tip down, head up (the cone narrows 9° downward, the head's underside is a 40° chamfer, the sockets of tops 10 and 45 are teardrops); straws standing, tip up; former standing on its knob; no supports; a 5 mm brim on the straws and the former.

**Judgement call:** the tops push into the bottle's mouth on a taper, not onto FL-1's PCO 1881 screw thread (the project's bottle-neck standard, whose bore 21.74 mm `cad/dy_1.py` imports), because the best bottles for a squeeze are thin 500 ml water bottles, and many of them have lighter neck finishes that the PCO 1881 thread does not take; the taper takes any mouth from 18 to 23.5 mm and a tape wrap is its adjustment.
- **Family session:** 6–8: 35 min; 9–12: 48 min.
- **Adult prep:** the day before: print about 1.3 h (unattended), test fit 3 min, paper 3 min (3 strips, 9 markers). Session day: set-up 5 min (lane, launch line). Clean-up 3 min.
- **Sum (session day):** set-up 5 + session 35 + clean-up 3 = **43 min (6–8, cap 45)**; 5 + 48 + 3 = **56 min (9–12, cap 60)**.
- **Weather note (not a season flag):** outdoors on a dry day with little wind.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| top 10 | cone into the bottle's mouth; head holds its straw at 10° | 32 × 32 × 38 | PLA | L tops if the straw is tight |
| top 45 | the same, 45° | 32 × 32 × 38 | PLA | L tops |
| top 75 | the same, 75° | 32 × 32 × 38 | PLA | L tops |
| straw ×3 | the rocket slides on it; air comes up through it | Ø 7 × 90 | PLA | — |
| former | the paper is rolled round it | Ø 8 × 130 (knob Ø 20) | PLA | — |

No part holds a bought object except the cone (a taper with a tape shim), so there are no S/M/L sizes from the fit coupon.

**Home kit, Needed** (HOME_KIT names: plastic bottles, paper, tape):
- **a plastic bottle**, never glass: empty and dry, about 500 ml, thin enough to dent when squeezed with one hand (a water bottle is best). Measured range of real bottles: **not measured**. Modelled at a height of 0.17 and 0.23 m (top 45: 4.51 and 4.56 m; the answer holds at both). Family check before the session (test fit, page 2): the top pushes into the mouth with a twist and holds the empty bottle when lifted by the top; a wide-mouth sports bottle does not fit: use another 500 ml water bottle.
- **paper**: printer paper, 3 strips of 100 × 60 mm (a grown-up cuts them; 2 are spares; the 9–12 Try this too needs one more) and 5 sheets cut in half for 9 markers.
- **pencil** (stage 2B, moved from Nice to have): to write 10, 45 or 75 on the markers; without the numbers the three middle markers cannot be told apart.
- **tape**, about 2 cm wide (seam, two fins, the nose, the launch line). Any clear or paper tape from 12 to 25 mm wide works for every step (fins and nose need only a short piece). About 2 m in all: about 25 cm a rocket, about 1 m for the launch line (stage 2B).

**Home kit, Nice to have:** journey map, A3 or 2 × A4 (mark circle 19) · coloured pencils or felt pens (map and last page; "felt pens" because the glossary keeps "marker" for the paper markers) · a yoghurt pot (keep the parts). All in HOME_KIT (pencils, markers, yoghurt pots; the map is the year's own).
**Not used (was in the prepared spec):** a bought straw (5–8 mm, replaced by printed straws), card for fins (tape fins), string and ruler (heel-to-toe steps), a sock as a marker (not in HOME_KIT; paper markers).
**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
| part or item | smallest dimension class | inspect each session | pinch / rotating / load / pressure | notes |
|---|---|---|---|---|
| top 10, 45, 75 | ≥ 30 mm (32 × 32 × 38 alone) | yes (cone, socket) | holds the squeeze pressure at the mouth | — |
| straw ×3 | ≥ 30 mm (90 long) | yes (thin tube, tip) | air passes through it | a snapped tip is binned |
| former | ≥ 30 mm (130 long) | yes | none | — |
| paper rocket | ≥ 30 mm (about 85 × 9 mm) | yes (nose taped blunt, fins flat) | it flies | paper and tape only |
| bottle | ≥ 30 mm | yes (no crack) | squeezed by hand, never closed; tips over with about 0.02 N when it stands alone with a top (CAD model estimate): held by the neck while the rocket goes on | plastic, never glass |
| bottle cap | under 30 mm class (about 30 mm) | — | — | the grown-up keeps it |
| paper markers | ≥ 30 mm | no | none | — |
| scissors (prep only) | adult-only | — | sharp | never in the session |

**GUIDANCE §7 rules applied, quoted word for word:**
- §7.1: "anything that spins or flies is guarded and never aimed at a person." → page 3 and page 8 (repeated in full), page 13 Try this too; the straw points down an empty lane; nobody stands in the lane.
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." → page 2.
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present)" → every printed part is over 30 mm; the bottle cap goes to the grown-up (step 7); the scissors are used by the grown-up the day before only.
- §7.1: "**Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe." and its interpretation "a capped plastic drinks bottle squeezed by hand (a Cartesian diver) is **not** pressurised in this sense … It passes; any gas source, pump, plug or stored pressure still fails." → the bottle is never closed (the air leaves through the straw and the rocket); the pressure exists only while the hand squeezes; "never use a pump, and never stamp on the bottle" (page 3).
- §7.1: magnets, batteries, heat, chemicals, lasers, glass mirrors, microbes, balloon pieces → none.
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." → page 3: the three tops, the three straws, the former.
- §7.3: "**Younger children in the house:** one under-3s sentence that names the broken bits … and where small or loose parts are stored out of their reach" → page 3 (a snapped straw tip; the bottle cap).
- §7.3: "**Who does what:** a "You do: … / The child does: …" split" → page 3.
- §7.3: "**Stop condition:** an explicit "Stop if …" line naming what ends the session (a crack, a leak, a loose part) and what to do then" → page 3 names every part that holds pressure: the tops, the straws and the bottle, and anyone walking into the lane.
- §7.3: "**Story-world hazards:** every hazard the comic shows (open water, a tool, a height) is named here with its rule" → page 3: the courtyard launches, "Clear!", the rocket on the low roof (never climb), the story's printer.
- §7.3: "**Clean-up and disposal:** what is kept for later episodes, what is recycled, and that broken bits go in the bin." → page 3.
- §7.3 "Spills" and "Liquid in tubes or syringes": not applicable (no liquid).
- GUIDANCE §5.3 "Flight parts … blunt nose of radius ≥ 12 mm; never thrown towards a person" applies to printed flight parts; the rocket is paper and tape, not printed, so the radius rule does not apply; its nose is folded twice and taped blunt and it is never aimed at a person.

**Lines added in this spec (orchestrator's limits, not GUIDANCE; GUIDANCE §7 has no eye-safety, launcher or launch-area rule beyond "never aimed at a person"):**
- **Launch area:** "Go outdoors on a dry day with little wind … Find a flat lane about 12 m long and 3 m wide, with nobody in it." (page 3). 12 m: the farthest landing any simulated home can see is 11.4 m (§13).
- **Who launches:** "One launcher at a time: the child squeezes, and you stand beside them, behind the launch line." "Before every squeeze the child asks "Lane clear?" and squeezes only after you say "Clear!". Everyone else stays behind the launch line. Nobody goes into the lane until the launcher's hands are off the bottle." (page 3; repeated on page 8 and page 13).
- **Eyes and face:** "The launcher kneels behind the bottle, face behind the top, never above it, and never looks down a straw." (page 3; repeated on page 8 and page 13). "Never point a straw at anyone." (page 7).
- **The rocket:** "The rocket's nose is folded and taped blunt: never add a point, a pin, clay or coins." (page 3).
- **Height (story-world hazard):** "never climb to get a rocket: roll a new one." (page 3; help row page 9).

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: osservare e sperimentare forze e movimento; Tecnologia: realizzare un oggetto e verificarne il funzionamento; Matematica ("Relazioni, dati e previsioni"): misurare con unità non convenzionali, rappresentare dati in un grafico, il valore centrale.
- **NGSS (K–6 practices):** planning and carrying out investigations (one variable, three tries); analysing and interpreting data (the middle value, a dot chart); constructing explanations. Content links: K-PS2-1 (pushes of different directions on the motion of an object), 3-PS2-1 as pointers.

## 11. Licence provenance
- Source candidate CAND-211: NASA JPL "Make a Straw Rocket" (https://www.jpl.nasa.gov/edu/learn/project/make-a-straw-rocket/) and Scholastic "Drinking-straw rockets" (https://www.scholastic.com/parents/school-success/learning-toolkit-blog/drinking-straw-rockets-science-activity.html). Recorded licence: Scholastic © (all rights reserved); the JPL page carries no licence in our records. Read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** The bottle tops with fixed angles, the printed straws, the former and the paper-marker method are original.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** top 45 sends the rocket farthest; top 10 and top 75 both land shorter.
- **Give-away list:** "top 45" (or "45", "the middle top") with farthest / wins / far circle as a result; "top 10 / top 75 lands short / near"; any picture before page 11 that shows top 45's marker or path farthest. Neutral part names: top 10, top 45, top 75 (numbers: they name the variable, not the result).
- **Mechanism (never in a guess, never before page 11):** "stays up longer", "in the air longer", "up and forward", "lands too soon", "goes up, not forward", "shares the push".
- **Story need:** Signora Rosa's landing game: one squeeze, land in the far circle, and every player names their top before the game ("Name your top first. No swapping!", page 5). Ines printed three tops (page 5). Resolved on page 12 by the child's result: the children name top 45, and Teo's rocket lands in the far circle. Without the test they cannot know which top to name, so the story does not end the same way.
- **Story distances (drawn, not printed as numbers; checked against the model from the launch line):** near circle about 1.5 m, middle circle about 2.5 m, far circle about 4.5 m (nominal model: top 10 2.52 m, top 75 2.17 m, top 45 4.53 m).
- **Guesses (page 6, Guess-then-Go; each reason is a surface feature):** Mira: "My guess: top 10." "It points right at the far circle." (wrong; her Best Wrong Guesses page). Teo: "My guess: top 75." "Real rockets point at the sky!" (wrong). Pia: "My guess: top 45." "It's the middle one of the three." (right, surface reason; the mechanism is first said after the test, by Teo).
- **Recall sentence (page 5, Teo):** "A push on a syringe went through water and lifted a box."
- **Explorer's Question (11 words):** "Which top sends the paper rocket farthest: 10, 45 or 75?"
- **Next Pull (page 12):** a neighbour's toy windmill on a balcony rail turns in the breeze, slows and stops; Coil's antennae "…"; Teo: "How could it spin for longer?" (next Core station DY-2, station 20).

### Glossary (one word per idea)
| child word | banned synonyms |
|---|---|
| rocket | missile, projectile, dart |
| top (the printed part in the bottle) | nozzle, adapter, launcher head, cap |
| straw (the printed tube on the top) | launch tube, pipe, barrel |
| former | rod, mandrel, stick |
| marker | flag, sock, cone |
| launch line | start line, starting line |
| farthest | furthest, longest |
| heel-to-toe step | pace, stride, foot-length |
| squeeze | pump, stomp, stamp |
| middle value | average, mean |
| angle (9–12) | slope, elevation |

### Science statements × variants (truth table; stage 2A checks them against the model)
| statement | top 10 | top 45 | top 75 | open nose |
|---|---|---|---|---|
| "Squeezing pushes air out of the bottle and up the straw. The closed nose stops the air, so the air pushes the rocket off." | true | true | true | false (the air rushes out of the front) |
| "Top 10 sends the rocket mostly forward, but it lands very soon." | true (in the air about 0.4 s) | — | — | not used |
| "Top 75 sends it mostly up. It stays up for a long time but moves forward slowly." (stage 2B: "longest" is a banned synonym of farthest) | — | — | true (about 1.3 s; forward speed about a quarter of top 10's) | not used |
| "Top 45 shares the push between up and forward, so it goes farthest of the three." | — | true (about 1.0 s, forward speed about 70 % of top 10's) | — | not used |
| 6–8: "Top 45 sends the rocket up and forward. It stays up and keeps going." | — | true | — | not used |
| "The squeeze is the same for every top. Only the straw's direction changes." | true | true | true | true (same squeeze) |

### Model checks (text against the model's own outputs)
| where | text | model output | result |
|---|---|---|---|
| p4 hook, p12 return | tops 10 and 75 reach the middle circle (about 2.5 m), top 45 the far circle (about 4.5 m) | d10 = 2.52 m, d75 = 2.17 m, d45 = 4.53 m nominal | ok |
| p10 What to expect | top 45 about 3 to 7 m from the launch line | d45 p05–p95 2.84–6.83 m | ok |
| p10 What to expect | tops 10 and 75 about 1.5 to 4 m | d10 1.74–3.83, d75 1.33–3.30 m | ok |
| p10 What to expect | top 45 about twice as far as top 75 | d45/d75 = 2.08 nominal, 2.15 low corner, 2.14 high corner | ok |
| p8 step 11, p11 Teo's flop, p9 help row | with the nose open the rocket drops by the bottle, within about 1 m | open nose 0.11–0.83 m; clear against a taped try in 100 % of simulated homes | ok |
| p10 What to expect | the three tries of one top can differ by about a metre | squeeze sd 15 % on 4.5 m: about 0.6 m per try; spread of three tries about 1 m | ok (assumed, not measured) |
| p13 science, Teo's why p12 | top 10 lands soon; top 75 stays up longest | flight time 0.37 s (10), 1.01 s (45), 1.34 s (75) | ok |
| p3 lane 12 m | the lane is long enough | farthest landing at the most powerful corner 11.4 m | ok |
| p3 outdoors | top 75 would hit an indoor ceiling | apex top 75: 2.34 m nominal, 1.52–3.51 m (p05–p95) | ok (reason for outdoors) |

## 13. Measurement procedure and expected values
- **One zero:** every distance is measured from the **launch line**, a strip of tape stuck across the ground; the front of the bottle touches it. The rocket's distance is from the launch line to the rocket's nose where it stops (the marker's front edge goes at the nose).
- **6–8:** after "Clear!" and with the launcher's hands off the bottle, the child walks to the rocket, puts a marker (the top's number written on it) at its nose and brings the rocket back behind the launch line. Three markers per top; the child picks up the nearest and the farthest and leaves the middle one. The reading is by eye: which top's middle marker is farthest. Where the child stands to look: behind the launch line, beside the bottle.
- **9–12:** the same, and before picking up, the child stands with heels on the launch line and walks heel to toe to each marker's front edge, counting each foot; writes the count in the table; takes the middle value of three. Tool: the child's own feet (the same child counts every marker). Who holds: nobody; who reads: the child.
- **Numbers the adult is told (page 10, upside down), computed by stage 2A from `model.py` into `oracle.json`:**

| id | what | unit | value (model) | tolerance |
|---|---|---|---|---|
| d45_lo | top 45, lower end (p05) | m | 3 (2.84) | 0.5 |
| d45_hi | top 45, upper end (p95) | m | 7 (6.83) | 0.5 |
| d_other_lo | tops 10 and 75, lower end | m | 1.5 (1.33) | 0.5 |
| d_other_hi | tops 10 and 75, upper end | m | 4 (3.83) | 0.5 |
| ratio_45_75 | top 45 ÷ top 75 | × | 2 (2.08) | 0.3 |
| open_nose_max | open nose, top 45, farthest | m | 1 (0.83) | 0.3 |
| lane_len | lane length on page 3 (≥ farthest landing) | m | 12 (11.4) | 1 |

- **As built (stage 2A, `cad/oracle.json`):** d45_lo 2.85, d45_hi 6.84, d_other_lo 1.33, d_other_hi 3.84 m, ratio_45_75 2.08, open_nose_max 0.84 m, farthest landing 11.46 m (lane 12); nominal from the launch line top 10 2.53, top 45 4.55, top 75 2.18 m. Every value within its tolerance.

**Expected-result model:** `experiments/DY-1/model.py`, report `experiments/DY-1/expected.md` (`tools/expect.py DY-1`). Effect size modelled, not bench-tested. The prepared 2 × 2 model (angle × rocket mass, not the booklet's design) is kept for the record in `scratch/DY-1/s1r5-DY-1/model_prepared_2x2.py`.
- **Effect (top 45 farther than the longer of tops 10 and 75):** 6–8, three tries, the middle marker: nominal 2.02 m against 0.51 m noise, ratio 4.0, **clear**; simulated homes (200, every assumption drawn at once): clear 95.5 %, marginal 4.5 %, not visible 0 %. 9–12 (three tries, steps): clear 94.0 %, marginal 6.0 %, not visible 0 %. Passes HUMAN_DIRECTIVES 25 / Q-042.3. Top 45 is seen farthest of the three in 100 % of simulated sessions.
- **Every assumption at its worst at once** (0.018 J, 1.8 g, cd 2.0, long slide, tall bottle): 1.80 / 2.37 / 1.05 m, ratio 2.3, marginal; top 45 still seen farthest in 99 % of sessions. Reported, not a stop.
- **The planned failure (open nose):** 0.11 to 0.83 m against a taped rocket's 2.2 m or more; clear in 100 % of simulated homes. Kept as the designed failure.
- **First design, rejected by the model:** tops 15/45/75 with one try per top: clear 1 %, marginal 95 %, not visible 4 %; with three tries, clear 38 %. Changed to 10/45/75 and three tries for both bands (`scratch/DY-1/s1r5-DY-1/angles.py`).
- **Household item that sets the result:** the bottle (height and squeeze). Measured range: not measured. Modelled heights 0.17 and 0.23 m: top 45 4.51 and 4.56 m, the answer the same. A stiffer bottle only gives a weaker push (the energy range 0.018–0.050 J covers it); the answer holds over the whole range. Family check: the test fit (page 2).
- **Not modelled:** wind (the set-up asks for a day with little wind), ground slope (a flat lane).

## 14. Page plan and measured page fit

`tools/page_ladder.py DY-1` said: 12 pages are 188 mm (adult) and 47 mm (instructions) away, more than a trim can save, so no trim pass; **DECIDED: 14 pages (1 penalty point)**. `experiments/DY-1/pages.json` holds the decision. Plan from `tools/booklet_format.py DY-1`: cover 1; adult 2–3; comic part 1 4–6; instructions 7–10; comic part 2 11–12; map 13; last page 14; answer shown from page 11; result used on page 12; names spoken by page 5.

Measured with `tools/page_skeleton.py scratch/DY-1/s1r5-DY-1/skel.md --numbers 2,3,7,8,9,10` (every word of the draft at full type size, line height 1.35, pictures as grey boxes of their planned size; final measurement):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 225.3 | 41.7 | 15.6 | 1 | yes | met |
| 3 | 210.9 | 56.1 | 21.0 | 1 | yes | met |
| 7 | 189.5 | 77.5 | 29.0 | 1 | yes | met |
| 8 | 237.6 | 29.4 | 11.0 | 1 | yes | met |
| 9 | 168.6 | 98.4 | 36.8 | 1 | yes | met |
| 10 | 196.4 | 70.6 | 26.4 | 1 | yes | met |

**SKELETON OK.** Every 10 % target is met. Translations run 10–30 % longer than English: page 8 (29 mm free, 11 %) is the first that could overflow in an edition (its safety block is repeated in full and cannot be cut), then page 2 (42 mm). If page 8 overflows in an edition, step pictures shrink first (42 × 33 mm now); the steps 9–18 could also move one row to page 9, which faces page 8. The skeleton's page 2 times say "1.3 h, 33 g"; the hand model in §7 says 1.5 h, 39 g (same length of text).

| page | blocks in reading order (required unless marked) |
|---|---|
| 1 | title "Straw Rocket Range", cover (the courtyard, three chalk circles, a bottle with a top, no rocket path shown landing), Explorer's Question, facts (bands, difficulty 1, session 43 / 56 min, print about 1.3 h and 41 g, builds on FL-4) |
| 2 | What you need: who's who strip (Mira, Teo, Pia, Ines, Rosa, Coil); part tiles top 10, top 45, top 75, straw ×3, former ×1; Needed row; Nice to have row; Grown-up check: plan line (essential up to page 13, another day page 14, pause after step 8, outdoors on a dry day with little wind), times; the day before: printing, print pack, clear the prints, smooth straw tips; test fit (straw, cone in the mouth, rocket on a straw; L tops; tape; never force; a new part before the next session); paper (scissors stay with you) |
| 3 | Grown-up check, continued: session-day set-up (outdoors, lane 12 × 3 m, launch line, markers numbered); "anything that spins or flies is guarded and never aimed at a person"; one launcher; "Lane clear?" "Clear!"; everyone behind the line; nobody in the lane until hands are off the bottle; face behind the top, never look down a straw; nose blunt, nothing added; bottle never closed, no pump, no stamping; supervision; You do / The child does; check before every session; stop if (tops, straws, bottle, lane); under-3s (snapped straw tip, bottle cap); story-world hazards (Clear!, the low roof, never climb; the story's printer); clean-up; Ask, don't tell (let it fail, "Where did the air go?", smallest hint, explain first, link back, next-day recall) |
| 4–5 | comic part 1, panels 1–8: the courtyard; Rosa chalks near, middle and far circles; "Land in the far circle"; Ines's three tops 10, 45, 75; Rosa: "Name your top first. No swapping!"; all names spoken by panel 8; Teo's recall sentence |
| 6 | panels 9–12: three tops on the bench, Prediction Moment (Mira top 10, Teo top 75, Pia top 45, each card held by its guesser), Guess-then-Go; **Guess first!** box (6–8: pick a card; 9–12: sentence and reason); hand-off "the instructions are right here" |
| 7 | Build it: "Never point a straw at anyone."; parts strip; steps 1–8 (straws into tops ×3, roll, tape the join, slide off, fin, second fin, cap to the grown-up, top 45 in with a twist); fair-test line; two straw help rows |
| 8 | Try it: the launch safety block repeated in full (never aimed at a person, the empty lane, one launcher, Lane clear? Clear!, face behind the top, never look down a straw, nobody in the lane until hands off); steps 9–18 (9 bottle on the launch line; 10 rocket on, fin end first; 11 **Try it**: squeeze; 12 hands off, walk, marker at the nose; 13 rocket back behind the line; 14 steps 10–13 two more times; 15 9–12 heel-to-toe steps from the launch line; 16 leave the middle marker; 17 top 10; 18 top 75) |
| 9 | What did you find: the guess repeated (tick it again), the three middle markers to tick, "Not sure yet", My choice for the landing game; If it doesn't work (7 rows; the open nose first) |
| 10 | 9–12 Logbook: table 3 × 3 with middle values, dot chart, CER; What to expect (grown-up only, upside down) |
| 11–12 | comic part 2, panels 13–22: Teo squeezes first, the rocket drops by the bottle ("Pfft!"), Teo sees paper flutter at the front, Pia folds and tapes the nose blunt; the fair test (same rocket, same clap), "Lane clear?" "Clear!"; a rocket from top 75 lands on the low shed roof, Ines: "Leave it. We never climb."; the middle markers: top 45 farthest; Mira starts to rub out "top 10", stops, writes it on her Best Wrong Guesses page; Teo's why; at the game they name top 45 and land in the far circle; Next Pull (the windmill). Total panels 22. |
| 13 | Congratulations + mark the map: circle 19, trail to 20 (worked example: three arcs from one bottle, the farthest circled); The science of launch angle: two diagrams (three paths from one bottle; up-and-forward arrows for each top), ≤ 2 sentences; two Try this too bubbles with the launch safety lines repeated (6–8 choice: pick a circle, near, middle or far, and the top to hit it; 9–12: a rocket with no fins against one with fins); Show someone |
| 14 | … in everyday life (4 tiles: a ball thrown to a friend far away goes up and forward; a water hose arc in a garden reaches farthest when tipped up a little; a long jumper leaves the ground at an angle; a frog's jump); activity (PAGE12_ROTATION row 19, type S): spot the differences between two launches (angle, landing marker, the tape launch line …) |

No text sends the reader back: every safety line a step needs is printed again on pages 7, 8 and 13; the choice on page 9 faces the steps on page 8; the step numbers on page 8 point only to steps on the same page.

### Judgement calls (HUMAN_DIRECTIVES 25)
The six Judgement call lines are at the top of this file (three tops and an upright bottle; printed straws; 10° not 15°; three tries for both bands; outdoors only; heel-to-toe steps).

Stage 2B (s2b-r5-DY-1, 2026-12-04), for the script `content/DY-1/script.md`:
- Judgement call: Try it is steps 9–21 in three rounds (top 45 in steps 9–18, then steps 19–21 swap and repeat for top 10 and top 75), not the stage-1 steps 9–18, because stage-1 steps 7, 17 and 18 held two or three actions each (BUILDER rule 14); "Do steps 9 to 18 with this top" points only to steps on the same page.
- Judgement call: the grown-up takes off and keeps the bottle cap (page 3, You do), and build step 7 is "Hold the bottle by its neck with one hand", because "unscrew the cap, give it to the grown-up" was two actions and the cap is a small part the grown-up keeps anyway.
- Judgement call: a tape fin is a finger-long piece of tape wrapped round the back end with its two ends pinched together, not "tape folded over one end", because tape folded over the open end would stick inside the tube and stop it sliding onto the straw.
- Judgement call: the lane is on paving or hard ground, not grass, because tape does not stick to grass and paper tent markers fall over in it.
- Judgement call: pencil moves from Nice to have to Needed (contract `home`), because the three middle markers left on the ground can be told apart only by the number written on them; recording stays "say it or write it".
- Judgement call: the colouring pens are "felt pens" in the Nice to have row, because the glossary keeps "marker" for the paper markers (one word per idea).
- Judgement call: the test fit has no rocket-on-straw check and the paper job makes 3 strips, because that fit is printed to printed with no variant (worst case 0.7 mm clearance in the CAD fits table), the help row "Rocket won't slide onto the straw" covers it, and the check pushed page 3 past 267 mm.
- Judgement call: the fair-test line with the round order, the 9–12 count table and the help box sit on page 9, facing the Try-it steps, and "What did you find?" follows them on page 9; My choice moves to the top of page 10, beside the CER Claim, because page 8 is full with the launch safety lines repeated in full (contract `required_lines.not_sure` stays on page 9; page_plan 8–10 updated).
- Judgement call: the Stop line stays on page 8 with the steps (page 8 at 261 mm, the 10 % target missed by 21 mm), because a Stop line is safety and is printed where the launches are.
- Judgement call: why_75 reads "Top 75 sends it mostly up. It stays up for a long time but moves forward slowly." (contract and spec), because the glossary bans "longest" as a synonym of farthest and precheck would fail page 13.
- Judgement call: the windmill of the Next Pull stands in Rosa's flowerpot on the courtyard bench, not on a balcony rail, and Coil sits on that flowerpot outside the lane, because a balcony is a height pages 2–3 would have to name, and nobody, snail included, sits in the lane during a launch.
- Judgement call: Teo's recall sentence is split over two bubbles ("A push on a syringe went through water…" / "…and lifted a box!"), because the contract sentence has 11 words and a bubble holds at most 8.
- Judgement call: 22 panels (12 + 10), as the contract, not the brief's 20, because the result, Mira's kept guess, Teo's why, the game and the Next Pull need five panels on page 12, and five panels a page passed in MA-2 and OP-1.

## 15. What depends on what
- straw angles 10°, 45°, 75° → model angles, part names, guess cards, cover, step 8, 17, 18, story circles, science diagrams.
- straw 7.0 × 90 mm (75 mm out), former 8.0 mm → rocket fit, model push length (energy assumption), test fit.
- head 32 × 18 mm, socket entry and the PCO 1881 lip 6.95 mm below the head (`cad/oracle.json` model_inputs_as_built), bottle height 0.17–0.23 m → model launch height; straw 7.0 × 4.0 × 90 → socket 7.05 / L 7.20, former 8.0.
- paper strip 100 × 60 mm → rocket mass assumption (1.0–1.8 g), Needed row, paper prep.
- launch line (the zero) → every distance, step 9, 12, 15, What to expect, story circles.
- session 35 / 48 min, set-up 5, clean-up 3 → page 1, page 2 Times.
