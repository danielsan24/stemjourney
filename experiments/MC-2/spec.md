---
exp_id: MC-2
code: MC-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Cam That Makes Things Dance"
tier: core
week: 3
arc: 1
branches_from: null
row: R01
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 45, 9-12: 55}
print_hours: 2.2
filament_grams: 69
source_candidates: [CAND-174]
licence_provenance: redesign-from-concept
status: built
---

# MC-2 — The Cam That Makes Things Dance

## 1. Concept
A cam turns round-and-round motion into up-and-down motion, and the shape of the cam decides how the follower moves.
- **6–8:** As the cam turns, the edge under the follower gets farther from the axle and pushes it up, then gets nearer and lets it drop; a different shape makes a different dance.
- **9–12:** The follower's height at each moment equals the cam's radius under it, so the lift is (largest radius − smallest radius) and the height-versus-turn graph has the cam's shape: a smooth wave (off-centre circle), rest–rise–fall (egg: the rest is at the bottom), slow ramp then sudden drop (snail).

Science note (judge M): the follower has a narrow rounded tip, so its height tracks the cam radius directly under the tip (within the 3 mm tip radius); the follower is pushed up by the cam and comes down under its own weight (gravity); there is no spring. The snail cam only works in one direction because its step face cannot push the follower up; that is a property of the shape, explained mechanically.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | swaps the three cams on the shaft, cranks, watches and copies the dance with their arm; draws a paper dancer (the adult cuts it out) and tapes it to the follower; chooses which cam makes the dancer wait, then nod, like Rosa's bird (Try it T5b, the child's own choice, confirmed by Pia on page 10) and shows the dance to someone | measures the follower height at 8 crank positions for each cam and draws three height-versus-turn graphs; predicts the lift from the cam's radii |
| reading | read-aloud by the adult | reads alone |
| steps the child does | slide frame plates into the base, push the shaft through, slide one cam on, drop the follower into its sleeve, crank; repeat with the other two cams | the same, plus measuring the cam radii with a ruler, the 8-position table (crank disc is numbered 1–8, every 45°), and the graph |
| prediction form | pick a picture for each cam: "smooth up–down", "wait–up–down" (rest at the bottom), "slow up, then jump down" | sentence + reason: "The snail cam will lift the dancer __ mm, because its biggest radius is __ and its smallest is __" |
| why-it-works | contrast picture: the same follower on a round centred disc (stays still) vs the off-centre disc (goes up and down) + ≤ 2 sentences | Claim–Evidence–Reasoning using the child's graph |

## 3. Pedagogical devices used
- **POE:** predict each cam's dance, observe, explain (since MS-1).
- **CER (9–12):** second use; introduced in MC-1 with Mira's example.
- **Productive failure:** the snail cam turned backwards jams (see §6); framed in the helper tip as "let it jam, then ask why it only jams one way".
- **Dialogic prompts:** "Where is the follower when the cam's long side is under it?", "What would happen if we turned it the other way?" (MS-1).
- **Guided discovery:** fully pictured steps (Arc 1), with one partly open step: "find the cam position that makes the dancer highest".
- **Guess-then-Go** and **trail of discovery stamps:** since MS-1.

## 4. Builds on
- **Earlier episodes:** MC-1: an axle with a wheel turned by a crank; the MC-1 crank knob slips into the crank disc here (same 6.3 mm hole as the MC-1 gears; slip fit since 2026-11-18). Counting positions on a turning wheel (start marks, MC-1).
- **New skills (difficulty 1):** for 9–12 the height-vs-turn graph is not counted as a new skill: it only plots the 8-number table (a reading per numbered crank position, as the start marks of MC-1) as dots joined by a line, and page 8 draws a grey worked example on the grid first; the page 5 radius is one ruler reading of a length. For 6–8 nothing new is recorded (say it or write it).
- **Prerequisites for an optional entry:** not applicable (Core). If the MC-1 crank knob is missing, the crank disc can be turned by its rim, or the shaft by its finger tab.

## 5. Episode premise
The third-floor neighbour's wind-up toy bird in her flat (Signora Rosa's flat) has stopped nodding: the wheel hidden inside its box has broken into bits, so its shape is unknown. The children print a cam box to find out how a turning wheel can make something go up and down, test three cams to find the one that gives the bird's wait-then-nod dance (the egg cam), and fix the bird with it. Full premise: `content/MC-2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** off-centre round cam: the follower rises and falls smoothly once per turn, lift ≈ 16 mm. Egg cam: the follower rests at the bottom for about half a turn, then rises and falls once, lift 15 mm. Snail cam: slow rise over almost a full turn, then a sudden drop from about 30 to about 14.5, lift ≈ 15.5 mm. The crank disc slid into the middle of the shaft is a centred round disc (the control, Try it T7 "No-dance test", pictured): reading 30 all round, no movement. The optional adventure 2 knob is taken off the disc first, or it would hit a side plate. Measured lifts are within about ± 1 mm of (largest radius − smallest radius); numbers are from the as-built CAD (`cad/assembly_checks.json`, `readings_crank_1_to_8`: expected readings at crank numbers 1–8 turning forward; snail 17, 19 … 29, then 15). The snail's drop falls between numbers 7 and 8, so the 8 numbered readings alone give a lift of 14; the 9–12 child also reads just before and just after the drop (about 30 and 14.5, `just_before_drop` / `just_after_drop`), which gives the full lift of about 15.5 (`lift_any_angle` 15.5; a child reading to the nearest mm writes 15 or 16).
- **Designed expected failure (productive failure):** Teo cranks the snail cam backwards. The follower hits the cliff-like step and the whole shaft jams. Pia wants to add a bigger handle "to force it"; Mira notices it turns fine the other way. Recovery: turn it the way the printed arrow on the cam points; the step face can let the follower drop but cannot push it up.

| symptom | cause | recovery |
|---|---|---|
| Snail cam jams | Turned against the arrow: the step face pushes sideways on the follower | Turn the way the arrow points; this is the designed failure |
| Follower sticks up and does not drop | Sleeve too tight, or the paper dancer is too heavy or catches the frame | Print the S follower; make the dancer from one layer of paper; trim it so it clears the bridge |
| Follower misses the cam or rubs | Cam slid along the shaft; plates not fully seated | Slide the cam back to the line on the shaft (the follower is 18 mm wide); press the plates down into the base slots |
| Cam slips round on the shaft and the dance stops | (Avoided by design: square, keyed shaft.) A cracked cam bore | Adult checks the square hole is not split and reprints the cam; a loose cam or disc sliding along: one wrap of tape on the shaft, or the L shaft |
| Shaft is stiff in the frame | Bushing tube too tight in the plate hole | Print the S bushings (adjustable feature); rattling: the L bushings |
| Height readings change each time (9–12) | Reading the scale at an angle | Eye level with the pointer; read each position twice |
| Snail cam's arrow and the disc's arrow point opposite ways | The cam was put on the shaft upside down | Flip the cam over, so both arrows turn the same way |
| Crank disc in the middle (Try it T7, the no-dance test) jams on a side plate | The optional adventure 2 knob is still in the disc and hits the plate | Take the knob off first |
| Shaft will not go into a square hole | The square is turned against the hole | Twist the shaft until it slides in (Build step 4) |
| A cam or the crank disc will not slide onto the shaft, or is hard to pull off at a swap | Square hole printed small (over-extrusion, first-layer squash) | Do not force it: the adult prints the S shaft (7.85 square; adjustable feature, one ladder step down); the 0.4 mm bed-face chamfer (`FIRST_LAYER_CHAMFER`) already relieves elephant's foot. Loose instead: one wrap of tape, or the L shaft |
| The MC-1 knob will not go into the disc's hole | Hole printed small (over-extrusion) | Do not force it: turn the disc by its edge (the knob is optional) |
| A plate wobbles in the base | The plate sits loose in its base slot | One piece of tape on the plate's bottom, then press it back into the slot |
| A bushing drops out during a cam swap | Nothing holds it while the shaft is out (free fit) | Push it back in, wide rim outside |
| The numbers on the disc or follower are hard to see | Debossed numbers, same colour as the part | The adult runs a marker over them and wipes the surface (prep) |

## 7. Time
- **Printing:** ≈ 2.2 h and 69 g (volume model with the corrected 0.85 mm skin, `cad/check_mesh.json`; 2 plates).
- **Family session:** 6–8: 45 min (≤ 45); 9–12: 55 min (≤ 60).
- **Adult prep:** 15 min: remove parts, check the follower slides freely in its sleeve, check the three cams slide onto the shaft, run a marker over the disc's and the follower's numbers, cut a strip of paper about 3 × 4 cm for the dancer (the adult does all cutting, both bands).
- **Session split:** essential = Hook to Stamp time (map, page 11); optional = Try this too. Natural break after Build step 8 (page 7): the machine is parked in its pot and the next session starts at Try it; a mid-session reprint (S/L or a cracked part, under 0.4 h) stops the session there and it resumes at the same step.
- A1 mini: native fit (HUMAN_DIRECTIVES 15; every part fits the full 180 × 180 × 180 mm bed; 2 plates in `cad/out/a1mini/`, checked by `tools/cad_check.py` 2026-11-26)

## 8. Bill of materials
**Printed parts** (as built; sizes and grams from `cad/check_mesh.json`; full table in `cad/print_notes.md`)

| name | function | size (mm) | g (each) | S/M/L |
|---|---|---|---|---|
| Base ×1 | open frame with two solid plate strips, each slot with 5 mm rails (9 mm deep socket); four corner feet on the same 110 × 80 footprint | 110 × 80 × 9 | 12.1 | — |
| Side plates ×2 | identical upright plates: 16.45 bearing hole, index tooth for the crank numbers, tongues into the base and the bridge | 70 × 84 × 4 | 6.9 | — |
| Bridge ×1 | rests on the plate tongues; 18 mm-long follower sleeve; the sleeve top is the reading line | 66 × 24 × 18 | 6.2 | — |
| Bushings ×2 | flanged collars on the square shaft that turn in the plate holes (flange Ø31) | Ø31 × 8 | 2.6 | S/M/L tube 15.85 / 16.00 / 16.15 in the 16.45 hole |
| Shaft ×1 | 8 mm square bar with a finger tab and a centre line; prints flat | 78 × 20 × 16 | 4.2 | S/M/L square 7.85 / 8.00 / 8.15 in the 8.20 holes |
| Crank disc ×1 | numbers 1–8 every 45°, clockwise arrow, Ø 12 boss with a blind 6.3 mm hole, 5 mm deep, for the MC-1 crank knob (Ø 6.0 × 4.0 peg, slip fit: it may pop out, it does not snap; one turn of tape round the peg if it falls out too easily); also the centred "control" disc; two lightening windows inside the numbers ring | Ø60 × 10 | 8.4 | — |
| Follower ×1 | 18 × 6 blade with a rounded tip (r 3), T-head stop, paper slit; mm scale 10–32 that reads the cam radius at the sleeve top | 72 × 16 × 18 | 6.1 | S/M/L ±0.15 in the 18.45 × 6.45 sleeve |
| Cams ×3 | off-centre round (Ø44, offset 8: r 14–30), egg (r 15 rest, smooth rise to r 30), snail (r 14 → 30, one step); 8.20 square hole; through-cut turning arrow; lightening windows inside a 3.5 mm edge band | ≤ 50 × 42 × 6 | 4.6 / 3.6 / 4.8 | — |

Episode total (M parts): **69.0 g, 2.21 h** (booklet: "about 69 g") (2 plates; corrected 0.85 mm-skin model, was 80.1 g before the 2026-10-27 mass redesign). Within the design target (≤ 72 g, ≤ 3.6 h) and the hard cap (≤ 90 g, ≤ 5 h; HUMAN_DIRECTIVES 9), so no shrink pass is required. Replacements: any one S or L variant is under 6.5 g and 0.2 h (print_notes §Estimates); a reprinted M part is at most 8.4 g (the crank disc; base 12.1 g) and under 0.4 h; budget about 10 g of PLA for reprints over the year.

**Home kit** (HUMAN_DIRECTIVES 12). **Needed:** nothing; the experiment works with the printed parts alone (the follower's head is the dancer, the numbers are read off the follower, and recording is say it or write it). **Nice to have:** paper (one sheet), tape (a few short strips) and child-safe scissors for the optional paper dancer, the flag on top (the adult does all cutting); markers or a pencil (the dancer, the adult's marker over the printed numbers, writing the Logbook); a yoghurt pot with a lid or cling film (to store the parts); ruler ×1 (the 9–12 guess); the journey map (`dist/pdf-a3/journey_map.pdf`, printed once for the year on A3, or on 2 × A4 sheets taped together), on which the child draws in circle 3 and colours Coil's trail with markers or pencils (page 11). Optional: the MC-1 crank knob (slip fit).

**As-built changes from the prepared spec:** the bushings turn with the square shaft inside the plate holes (round bearing surfaces print as vertical holes and tubes; the shaft prints flat with no overhang) instead of static snap-in bushings with teardrop journals; the shaft is 78 mm, not 140; the 0–40 scale is on the follower (numbers = radius under the tip, read at the sleeve top, no parallax) instead of on the guide plate; the guide plate is a bridge on the plates' top tongues, so the base has no third slot; the sleeve's S/M/L inserts became S/M/L followers (one fewer fit); the egg cam has a smooth (harmonic) rise instead of tangent flanks, which had a 49° pressure angle; mass redesign (2026-10-27, corrected estimator): the base became an open frame with the same footprint, and the cams and the crank disc got lightening windows (no fit, profile or reading changed).

**Top-up:** none.

## 9. Safety notes
- The optional crank knob reused from MC-1 measures 12 × 12 × 31.5 mm (`experiments/MC-1/cad/check_mesh.json`), so it is not a small part. (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards; no hot glue (the source's hot glue is replaced by slots and push fits). Printing is adult-only, ventilated, children away; the adult removes any stringing.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none; hand-cranked only. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, rotating parts):** every part is ≥ 30 mm (smallest: bushings, Ø31 flange, 31.0 mm as meshed). The cam can pinch a fingertip between the cam and the follower foot: the child turns only by the crank disc (or the adventure 2 knob, held by its end), or by the shaft's finger tab in the no-dance test (Try it T7), keeps the other hand on the base, and fingers stay out of the frame while cranking. Cranking is slow and by hand; nothing spins freely. No tools for the build: plates slide into slots by hand. The only tool is child-safe scissors for the paper dancer: the adult does all cutting, for both bands (as the booklet says).
- **Rule 22 (Grown-up check):** hazards: pinch point at the cam; small-part caution for under-3s; the printer is the only mains device and runs before the session; scissors stay with the adult. Adult: checks that the bushings are seated, stores the parts in a covered yoghurt pot. Child: assembles, swaps cams, cranks, measures. Check every session: follower tip, bushings, cams and the crank disc's middle (round the square hole and the knob hole; the hub walls are 1.83 mm and take the crank torque, including the designed snail-cam jam); cracked or a piece snapped off: bin the small piece straight away and reprint the part. Clean-up: parts in the pot; keep the machine; the paper dancer is kept or recycled; broken bits go in the bin.

## 10. Curriculum fit
- **Indicazioni Nazionali (2012), Tecnologia.** Traguardo al termine della scuola primaria (key clause quoted from the official text, not copyright-protected under art. 5 L. 633/1941): the pupil "è in grado di descriverne la funzione principale e la struttura e di spiegarne il funzionamento" (of simple everyday objects and tools; here: name each part of the cam machine and explain how turning becomes up-and-down). Obiettivo al termine della classe quinta, Vedere e osservare, given here as a paraphrase: represent the data of an observation in tables and diagrams (9–12 table and height graph); for reference, the original clause is quoted: "Rappresentare i dati dell'osservazione attraverso tabelle, mappe, diagrammi, disegni, testi." Both quoted clauses (the Traguardo and this Obiettivo) were checked verbatim against DM 254/2012 (the ministry PDF, mim.gov.it, read 2026-10-27; `research/url_ledger.csv`).
- **NGSS:** developing and using models; analysing and interpreting data (9–12 height graph); constructing explanations; 3-5-ETS1-2 (compare solutions: three cam shapes).

## 11. Attribution / provenance (licences)
- CAND-174 (merged from the week-1 candidates CAND-w1-001 and CAND-w1-007; the ledger rows carry both IDs): KiwiCo "Monster Automaton", https://www.kiwico.com/diy/stem/motion-mechanics/monster-automaton (all rights reserved); Make: "Make cardboard automata", https://makezine.com/projects/make-cardboard-automata (all rights reserved).
- **Redesign from concept: no geometry, text or images copied.** The cardboard box, hot glue and straw bearings of the source are replaced by an original printed frame, a square keyed shaft and rotating flanged bushings. No brand name appears in the title or child-facing text.
