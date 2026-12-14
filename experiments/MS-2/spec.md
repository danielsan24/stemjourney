---
exp_id: MS-2
code: MS-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Dripping Clock"
tier: core
week: 14
arc: 2
branches_from: null
row: R11
bands: [6-8, 9-12]
difficulty: 2            # selection record says 2 (builds on MS-1 and FL-1); unchanged, section 3
session_minutes: {6-8: 44, 9-12: 56}   # set out + session + tidy, section 7; estimates
print_hours: 2.9         # model estimate, not sliced, water-tight settings (fx-r6-MS-2-4; stock-settings table 2.56 h in cad/check_mesh.json)
filament_grams: 99       # model estimate, not sliced, water-tight settings (5 wall loops, 5 + 5 shells); heavy tier, over the 90 g line
mass_model: corrected
source_candidates: [CAND-477]
licence_provenance: redesign-from-concept
status: prepared
---

# MS-2 — The Dripping Clock

> **Stage 1, run 5 (s1r5-MS-2, 2026-12-03): done.** Pages: 16, decided by `tools/page_ladder.py` (2 penalty points); every measured page of the 16-page plan fits (`SKELETON OK`, section 14). Print tier estimate: ~~light (about 70 g, 2.1 h)~~ **superseded** by the as-built CAD: medium, 86.5 g / 2.56 h (stage 2A 84.8 g / 2.52 h; round-1 fixer fx-r5-MS-2-1: thicker pouring lip and a second stopper). The run-4 page stop and 90 g stop are gone (HUMAN_DIRECTIVES 25). Decided before this run and not reopened: the printed tank (no bottle as the clock), the kitchen sink in the home kit, the effect judged on the simulated homes, the first 2 × 2, builds on MS-1 and FL-1, difficulty 2.
> - **Run-4 open points, answered here:** (1) the jug that could tip on its own is gone: a full 1.5 L or 2 L plastic bottle, cap on, **lies on its side** across two ribs of the foot. It cannot tip, and the worst case for the whole clock is 2.6 N at the top of the scale (target 2.0 N). (2) The tank is no longer at the 170 mm limit: the tank with its foot is about 150 × 136 × 166 mm (4 mm margin). (3) Session time: 44 min (6–8, cap 45) and 56 min (9–12, cap 60), section 7.
> - **Stage 2A, run 5 (s2a-r5-MS-2, 2026-12-03): CAD done** (`cad/ms_2.py`, every assert passes). As built: 84.8 g / 2.52 h, **medium tier (1 point)**, because the tank's walls and floor are 2.0 mm and printed with 5 wall loops to hold water; tank with foot 150 × 136 × 166 mm; A1 mini: native fit; worst tipping push 2.7 N. Sections 6, 7, 8, 9, 15 and 16 carry the as-built values.
> - **Nothing here has been printed, sliced or bench-tested.** Grams, hours, forces, times and effect sizes are model or hand estimates.
> - **Untested risks:** walls that don't leak, a sealed float, a stopper that seals, a pointer that moves freely, round small holes printed sideways, real sinks and real bottles.

## 1. Concept
Water running from a small hole can time things, but the same 20 mm drop doesn't always take the same time: it takes longer when there is less water above the hole.
- **6–8:** When the tank is full, the water squirts out fast and the pointer drops quickly. When there is less water, the pointer drops more slowly.
- **9–12:** Deeper water pushes harder at the hole, so it comes out faster. The hole and the stretch work together: the bigger hole saves more seconds at the low stretch, where the drop takes longer. That is an interaction.

The two factors are the hole (1.5 or 2.5 mm) and the stretch (T or L). The response is the time for a 20 mm drop. The one thing the child changes in each Try it: Try it 1 compares the stretches with one hole; Try it 2 changes the hole.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | guesses; puts the pointer, float and scale together; taps the timer; finds the middle times with help; fills in the four boxes | the same, and works out the seconds saved, draws the plot and writes CER |
| reading | read-aloud by the adult | reads alone; the adult reads the grown-up steps |
| steps the child does | three runs with each hole (each run gives T and L) | the same runs, then the plot |
| prediction form | picks A, B or C; then "more at T, at L or the same?" | the same, with a reason |
| why-it-works | contrast picture (long jet and short jet) + ≤ 2 sentences | Claim–Evidence–Reasoning from the four middle times and the plot |

**Why both bands do three runs:** with one run, the model's interaction is clear at the standard values (3.4) but only marginal at some single-assumption extremes (2.7). The middle of three raises it to 5.0, and to at least 4.0 with one assumption at its worst.

## 3. Pedagogical devices used
- **POE:** page 6 (guess), pages 8 to 11 (observe), pages 12 to 15 (explain).
- **Productive failure:** a clock that looks fair. Turns T and L are both 20 mm drops from one filling. The child times them in Try it 1. Modelled in section 6: clear in every case (middle of three, at least 3.6).
- **Fair test and repeated trials (since FL-1):** the middle of three, for both bands.
- **Two-factor design (2 × 2):** factor, level and interaction are taught here for the first time (pages 10 and 12). FL-5 uses two tilts, not a 2 × 2 (HUMAN_DIRECTIVES 25, Q-042.1).
- **CER (9–12), dialogic questions, Guess-then-Go, trail of discovery stamps:** as in earlier episodes.
- **Difficulty 2 (unchanged):** the selection record already says 2. This stage adds no new device, skill or method beyond the record (two timed stretches per run, the middle of three, the first 2 × 2). Laying a full bottle on the ribs is the grown-up's job, not a child's skill.

## 4. Builds on
- **Earlier episodes:** MS-1 (zero and fair comparison) and FL-1 (timed tries, the middle of three, and air getting in where water leaves). No part is reused. FL-5 isn't needed.
- **Prerequisites for an optional entry:** not applicable (Core).

## 5. Episode premise
The Hum Room clock has stopped. The children want to play a tower game with two equal turns from one filling of a water clock. T and L are both 20 mm drops, but nobody knows if they take the same time. Full premise: `content/MS-2/premise.md`.

## 6. Predicted result, failure modes and recoveries
### The set-ups compared (hand estimates)
"Push" is the least steady sideways push that tips the set-up when it is full, at the top of the scale. Setups 1 to 5 are from run 4 (`scratch/MS-2/s1r4-MS-2/`); only setup 6 was drafted and measured on pages in this run.

| | 1 Cut bottle hanging over a jug | 4 Printed tank alone in the sink | 5 Printed tank, full jug standing on the foot (run 4) | **6 Printed tank, full bottle lying on the foot (chosen)** |
|---|---|---|---|---|
| printed parts | 4 | 5 | 5 | **5: tank (with foot and ribs), scale, float, pointer, stopper** |
| cutting | yes, sharp edge | none | none | **none** |
| push (top of the scale) | 0.7–1.0 N | 0.2 N | 3.2 N (2.1 N with everything at its worst) | **3.3 N (2.6 N with everything at its worst); on the CAD 3.4 N (2.7 N)** |
| the weight on its own | – | – | the jug can tip by itself at about 1.8 N (a light jug with 0.9 L, 180 mm tall, pivoting on rails 69 mm apart) | **cannot tip: it lies on its side between two ribs** |
| size of the largest part | – | 168 mm | 170 mm (no margin) | **150 × 136 × 166 mm (4 mm margin)** |
| grams / hours | about 62 / 1.9 | about 65 / 2.0 | 64.5 / 1.96 | **70.2 / 2.1 (sketch); as built 84.8 / 2.52** |
| items from home | bottle that passes a check, jug, tape, paper, marker, ruler, timer, water | pouring bottle, water, timer, ruler | as 4, plus a jug that fits the rails | **2 plastic bottles (one full, one for pouring), water, timer; a ruler or straight edge is Nice to have, for the sink check before printing** |

**Why setup 6, in plain words:** the jug was the weight that held the clock steady, but a tall jug on narrow rails could tip over by itself. A full bottle lying on its side can't tip; it sits in the dip between two ribs, so its middle is always in the same place, whatever its size. Plastic bottles are already in the home kit and already needed for pouring. The family no longer has to check a jug's base, top and height. The bottle is lower than the tank's pouring lip, so the foot can be shorter.

Also ruled out: a plastic washing-up bowl instead of the sink (Judgement call in section 16: the water that runs out would cover the holes, which are 6 mm above the floor); a clear window, a straw or a tube as a level gauge (each adds a seal that can leak); a tube inside a bottle's neck (a bottle must still be cut).

### How the tank works, and its one zero
- **Zero (z = 0):** the middle of both holes, where the water leaves the wall. No line is cut on the tank for it (a groove would thin the 2.0 mm water-tight wall); `cad/features.json` gives the holes' middles. Every height in the spec, model and scale is measured up from it.
- **On the parts (changed in run 5):** underside of the foot −6 mm (was −8); inside floor −4.0 (2.0 mm floor); top of the three inside ribs 46 (as built); pouring lip starts 151; Fill line 157 (was 158); rim 160 (was 161). The tank is 166 mm tall (was 169). The holes are 6 mm above the sink floor, so the stopper is pushed down into a tapered bore beside each hole and its grip tab stays 10 mm or more above the floor (as built).
- **Inside width:** 38 mm (round) from the floor to 151 mm. Above that, a 45° lip up to the Fill line (inside width 50 mm there), then a straight collar to the rim with two notches for the scale's feet at 158 mm (as built), makes pouring easier and leaves about 2.0 s with hole 2 before T starts (1.5–2.5 s, 5th to 95th percentile).
- **How the child sees the level:** the tank isn't clear. A closed float, 32 mm wide, carries a flat pointer through a slot in the scale. The pointer's top is 112 mm above the water. The scale stands in the two collar notches, so the line for level h is at h − 48 mm above the rim: 60 → 12, 80 → 32, 130 → 82, 150 → 102, Fill 157 → 109 mm. The numbers 60, 80, 130 and 150 are real heights above the hole. The pointer moves exactly as far as the water.
- **The three inside ribs (top 46 mm) hold the float up in an empty tank**, so the pointer's top stays 4.8 mm up in the scale's slot (asserted in `cad/ms_2_checks.py`). The float (32 × 14 mm) floats about 10.8 mm deep with the pointer (model estimate), 3.2 mm above the ribs at L's end.
- **If the float leaks,** it sits lower, so the pointer reads low. With an error of more than about 3 mm, water reaches the rim before the pointer reaches the Fill line. The help table uses this check.

### The foot (new in run 5; stage 2A designs it)
- An open frame on the sink floor, about 142 mm along the clock (from 8 mm inside the lip's edge) and 136 mm wide, 3 mm high. No frame under the jets: the holes face the open end, past the frame.
- **Two ribs** across the foot, 50 mm apart, 14 mm high and 60 mm long (as built), with a notch at the middle of each. The big bottle lies **along** the ribs, in the dip between them (its length runs the same way as the ribs, across the foot), resting on the top inner edge of both, its middle at the notches. A 1.5 L bottle (about 90 mm wide) sits about 6.6 mm down between the ribs, a 2 L bottle (about 110 mm) about 5.3 mm, an 80 mm bottle 7.6 mm; all stay 3.4 mm or more clear of the frame. The ribs are placed so that a 2 L bottle is 3 mm clear of the tank's wall.
- **Big bottle:** plastic, 1.5 L or 2 L, filled to the top, cap screwed on tight, about 80–110 mm wide. Never glass. It lies across the foot, along the ribs; its ends reach past the foot's sides.

### Expected observation (model estimate, `expected.md`, not bench-tested)
| | T (150 → 130 mm) | L (80 → 60 mm) |
|---|---|---|
| hole 1 (1.5 mm) | 12.5 s (8.8–14.3) | 17.7 s (12.3–20.1) |
| hole 2 (2.5 mm) | 4.5 s (3.7–5.2) | 6.4 s (5.3–7.4) |
| seconds hole 2 saves | 8.0 s | 11.3 s |

The ranges are the 5th to 95th percentiles when all the assumptions vary together. Effect size modelled, not bench-tested.

### What the child really sees: the planned failure (modelled, LESSONS 58)
In Try it 1, the fair-looking clock doesn't give equal turns. With hole 1, L takes 5.2 s longer than T: ratio 6.0 with one run and 8.9 for the middle of three (both clear). Fastest flow: 7.7 clear; slowest flow: 9.5 clear; nominal with the largest reading and tap errors: 4.7 clear. With fast flow, +3 mm offset, the tank 0.6 mm wider at the top and the largest reading and tap errors all together, the middle of three still gives **3.6, clear**; the modelled chance that three runs give L ≤ T is 0.02 %. The story pattern (Mira and Teo wrong, Pia right) holds over the whole range. Then, in Try it 2, the child tries the other hole: it saves time but doesn't make T and L equal (4.5 and 6.4 s).

| symptom | cause | recovery |
|---|---|---|
| The times don't match the guess (the planned failure) | T and L are equal drops, but not equal times | Nothing is broken. Keep the guess and the times. Then try hole 2. |
| The tank or the bottle rocks | Uneven sink floor; the bottle isn't on both ribs | With no water in the tank, a grown-up lifts off the big bottle with both hands, then moves the empty tank to a flatter place and lays the bottle back on the ribs. Still rocks: don't use it. |
| Times jump about | The tap came early or late; eyes not level | Keep eyes level, tap as the pointer's top passes the line, and do that run again. |
| The pointer sticks or stops | Wet or rough slot; the pointer isn't at the bottom of the float's slot | Let the tank run empty, lift off the scale, dry the pointer and slot, and push the pointer fully down. Still sticks: a grown-up prints a new pointer before the next session. |
| The jet stops or bends | Dirt or a string in the hole | A grown-up holds the foot and twists out the stopper, and the tank runs empty through the open hole. Then they lift off the big bottle with both hands, lift the tank out and rinse the hole. Never push anything into a hole. Still blocked: print a new tank before the next session. |
| Water runs from the stopper, or through the wall | Dirt, a rough stopper, or a leaky print | Stop. Let the tank run empty. Dry the stopper and twist it in again. Still runs, or a wall leaks: print a new part before the next session. A few drops are fine. |
| Water reaches the rim before the pointer reaches the Fill line | The float has let water in | Print a new float before the next session. |
| The scale won't go down into the notches, or the stopper falls out | Wet or badly printed part | Dry it. Don't force it. Print that part again before the next session. |
| Seconds saved at T and at L are nearly the same | Timing errors, or hole sizes off | Do three more runs with each hole and use the new middle times. |

No variant parts (S / L) are planned; every fit is checked in the test fit and a failed part is printed again. No recovery uses a tool or a blade.

## 7. Time
- **Printing:** about 2.9 h in total, about 99 g (model estimate, not sliced, water-tight settings), 1 plate on a 220 mm bed, 2 plates on the A1 mini.
- **A1 mini: native fit** (confirmed by `tools/cad_check.py` and `tools/a1mini.py`; the largest part is the tank with its foot, 150.2 × 136 × 166 mm). Every part fits the 170 mm envelope with at least 4 mm to spare, so no separate 180 mm version is planned. Stage 2A confirms with `tools/cad_check.py` and `tools/a1mini.py`.
- **Fits with objects we do not print:** the big bottle lies along two ribs, in the dip between them; nothing clips to it, and any width from about 80 to 110 mm sits in the dip. The test fit checks that it doesn't touch the tank. No bottle or sink was measured.
- **What each run measures:** one filling gives T and then L. Both bands do three runs with each hole. A hole 1 run takes about 72 s (50–82 s), a hole 2 run about 26 s. Between T and L with hole 2 there are about 13 s (11–15 s) to write the time and clear the timer.
- **The errors may not be independent:** one run gives both T and L. With 3 % or 6 % error shared within each run, the interaction stays clear (4.7 and 4.2, middle of three).

| minutes | 6–8 | 9–12 |
|---|---|---|
| set out: sink, tank, big bottle | 3 | 3 |
| story and guess 1 | 7 | 5 |
| build | 4 | 3 |
| Try it 1: three runs (about 3.6 min of water plus filling and writing) | 6 | 7 |
| guess 2 | 2 | 2 |
| Try it 2: empty the tank, move the stoppers, three runs | 6 | 7 |
| four boxes and seconds saved | 3 | 3 |
| plot and CER | – | 12 |
| story ending | 4 | 3 |
| map | 3 | 3 |
| spare | 1 | 3 |
| tidy | 5 | 5 |
| **sum: set out + session + tidy** | **3 + 36 + 5 = 44 (cap 45)** | **3 + 48 + 5 = 56 (cap 60)** |

Set-out is 3 min, not 4: there is no jug to fill and check on the day (the bottle stays full and closed between sessions, and the fit was checked at the leak test). The slowest homes (82 s hole 1 runs) add about 0.5 min: 44.5 and 56.5 min, still under the caps. **Adult prep on an earlier day** (2 min test fit, 8 min leak test) is disclosed on page 2 and not counted, as the built booklets do (Q-008 is still open; on the strict reading the sums would be 51 and 63 min).

## 8. Bill of materials
**Printed parts** (PLA, no supports). As built (stage 2A, `cad/check_mesh.json`), with the project's corrected estimator (0.85 mm skin + 20 % infill). Nothing has been sliced. The CAD includes the three inside ribs.

| name | qty | function | rough size (mm) | g | h |
|---|---|---|---|---|---|
| tank (with foot) | 1 | straight round tank 38 mm inside, 2.0 mm water-tight walls and floor; both holes at z = 0 (1 or 2 dots), each opening into a tapered stopper bore with a window for the jet; three inside ribs (top 46); 45° lip to the Fill line, straight collar with two notches for the scale; open foot frame with a spine and two bottle ribs | 150 × 136 × 166 | 70.5 | 2.07 (incl. 0.1 h part overhead removed in the total) |
| scale | 1 | Fill (a triangle, no word), 150, 130, 80 and 60 lines, T and L bars and letters; bridge with the pointer slot; two feet with tines | 58 × 121 × 8 | 6.3 | 0.18 |
| float | 1 | closed float, 32 mm wide and 14 mm tall, with a pocket for the pointer's foot | 32 × 32 × 14 | 5.4 | 0.15 |
| pointer | 1 | flat rod, 6 mm wide; its top shows the level | 116 × 6 × 2.2 | 1.9 | 0.05 |
| stopper | 2 | tapered pin (7°), one for each hole: both in while filling, the timed one pulled at "go" (judge K r1); grip tab | 33 × 8 × 18 | 1.2 each | 0.03 each |
| **total** | **6** | stock-settings rows above; with the water-tight settings (model estimate) | | **about 99** | **about 2.9** |

**Tier: heavy** (over the 90 g line; model estimate with the water-tight settings, about 99 g / 2.9 h). The stock-settings table (0.85 mm skin) would give 86.5 g / 2.56 h, but the water-tight settings are the ones to print, so heavy is the tier stated everywhere. History: the stock-settings figure was (round-1 fixer fx-r5-MS-2-1: the pouring lip's wall made 2.0 mm normal to the inside cone, +0.5 g, judge A; a second stopper, +1.2 g, judge K). The stage-1 sketch (70.2 g) had 1.2 mm walls and no bosses; the water-tight tank needs 2.0 mm.
- Shrink pass: round-1 fixer: none possible for the two changes (the lip wall is the water-tight rule; the second stopper replaces a fingertip that cannot seal). Stage 2A (CAD): the spine runs only from the tank to the first rib (about −1 g, kept); 1.6 mm walls instead of 2.0 would save 2.6 g (84.8 → 82.2 g) and 4 mm frame bars 1.8 g: both together stay medium, and the first loses water-tightness, the second stiffness, so neither was taken. Stage 1 (sketch): First sketch with the ribs 90 mm long: 72.2 g; ribs shortened to 60 mm: 70.2 g. Still possible in stage 2A if the CAD comes out above 72 g: long frame bars 4 mm wide instead of 5 (about −1 g), ribs 10 mm high instead of 12 (about −0.5 g). Not possible: a thinner tank wall (2.0 mm is the water-tight rule; 1.2 mm was the stage-1 sketch) or a smaller tank (its width sets the times).
- **Heavy print:** about 99 g / 2.9 h with the water-tight settings (model estimate, not sliced: tank about 81 g, float 6.8, scale 6.4, pointer 1.9, 2 stoppers × 1.5 g; hours 79.9 cm³ at 8 mm³/s plus 0.15 h), over the 90 g line. Reason: the tank must hold water, so its walls and floor are 2.0 mm and print with 5 wall loops and 5 + 5 shell layers, which makes them nearly solid; the cover and page 2 give this estimate (fx-r6-MS-2-3, judge A r2, HUMAN_DIRECTIVES 25).
- Shrink try 2 (fx-r6-MS-2-3): foot frame bars 4 × 2.4 mm instead of 5 mm wide and bottle ribs 10 mm high instead of 12: about −2.3 g (1.8 + 0.5 g on the estimator), so about 97 g, still heavy. Not taken, because the foot carries the full big bottle and the ribs locate it (worst tipping push 2.7 N); the tank wall stays 2.0 mm for water-tightness. Not possible: a thinner tank wall (2.0 mm is the water-tight rule) or a smaller tank (its width sets the times).
- **Water-tight as printed (stage 2A):** every water-holding wall is 2.0 mm and is printed with wall loops 5, top and bottom shell layers 5, seam Back (whole plate; FL-2's rule, accepted by judge A), so walls and the 2.0 mm floor are all solid plastic. Nobody has tested a print: the adult's leak test stays (`cad/print_notes.md`).

**Fits (as built, asserted at ±0.15 mm):** tapered stopper, 7° (the taper takes up the difference: the seat moves ±1.2 mm and still seals); pointer in the scale's slot, 0.5 mm clearance on each side (free); pointer foot in the float's pocket, scale feet in the collar notches and tines outside the collar, 0.25 mm each side (free). No S, M or L variants.

**Home kit, Needed** (all in HOME_KIT, GUIDANCE 5.4):
- **plastic bottles** ×2, never glass, never cut:
  - **the big bottle:** 1.5 L or 2 L, filled to the top, cap screwed on tight. It lies on the foot as the weight that keeps the clock steady. Size range: about 80–110 mm wide; it must not touch the tank (test fit).
  - **the pouring bottle:** any shape, 1 L or more: the runs use about 0.85 L (186 ml first fill + 2 × 113 ml, for each of the two tries). Its cap is a small part and is put away.
- **water:** cool tap water, about 1 L for the runs (about 0.85 L used), plus enough to fill the big bottle (sealed in it).
- **a clock or timer** ×1 (a phone).

**Place needed (HOME_KIT: the kitchen sink, HUMAN_DIRECTIVES 25, Q-042.2):** a kitchen sink with a flat floor, at least 350 × 220 mm, drain open. Sloping, rounded or ridged sinks don't work; page 2 tells the family to check before printing (a ruler laid across the floor both ways touches all along; judge R r1). Judgement call (fx-r5-MS-2-1): no box or tray fallback, because 0.4 L of run water in a 350 × 220 mm box stands about 5 mm deep, level with the holes 6 mm above the floor, and a box on a table adds a tipping and spill case nobody has estimated. No real sink has been measured.

**Home kit, Nice to have:** a pencil (a helper writes the times; or say each time aloud and a grown-up notes it; HUMAN_DIRECTIVES 12, judge B r2), a ruler or any straight edge (to check the sink floor before printing; judge B r2), a cloth or kitchen paper (for spills and drying; judge B r1), journey map (circle 12), coloured pencils or markers (map, scale lines), paper (spare Logbook), yoghurt pots (store small parts).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
**GUIDANCE §7 rules applied, word for word:**
- §7.1: "**Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe. Water systems are open or vented". The tank is open at the top. The big bottle is closed but not pressurised: it is only full of still water and is never squeezed or heated.
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult". Every printed part is over 30 mm; the pouring bottle's cap is put away by the grown-up.
- §7.1: "**Kitchen ingredients only** from the home-kit list; nothing is eaten or drunk after use in an experiment." Only water; nobody drinks it.
- §7.3: "**Spills (any episode that uses water):** where it happens (sink, tray), "wipe spills at once" and the wet-floor hazard". §7.3: "**Stop condition:** an explicit "Stop if …" line naming what ends the session". §7.3: "**Check before every session:** look over the thin printed parts". §7.3: "**Younger children in the house:** one under-3s sentence that names the broken bits". §7.3: "**Who does what:** a "You do: … / The child does: …" split". §7.3: "**Story-world hazards:** every hazard the comic shows (open water, a tool, a height) is named here with its rule". §7.3: "**Clean-up and disposal:** what is kept for later episodes, what is recycled, and that broken bits go in the bin."
- No magnets, batteries, heat, cutting or sharp edge. No tube or syringe, so the tube lines don't apply.
- **Orchestrator's limits, not GUIDANCE** (from the briefs, applied and labelled): the 2.0 N tipping target is this spec's own design choice (orchestrator's limit, not GUIDANCE); "plastic bottle, never glass" (BUILDER rule 8, orchestrator's limit, not GUIDANCE).

| part or item | smallest dimension class | check each session | hazard |
|---|---|---|---|
| tank with foot, ribs and notches | ≥ 30 mm | yes | tips easily without the big bottle; leaks; broken bits |
| scale and its feet | ≥ 30 mm | yes | a foot or tine could snap off; pushed straight down only |
| float | ≥ 30 mm (32 mm) | yes | takes in water |
| pointer | ≥ 30 mm | yes | thin; tip could snap; the slot is a small pinch point |
| stopper ×2 | ≥ 30 mm (32.6 mm, `cad/parts.json`) | yes | tip could snap; only the grown-up puts them in and takes them out |
| big bottle (1.5–2 L, full, closed) | ≥ 30 mm; its cap stays screwed on | yes | about 1.5–2 kg; only the grown-up lifts it, with both hands; could roll if lifted over a rib |
| pouring bottle | ≥ 30 mm; loose cap is a small part | yes | nobody leans over while pouring; never glass; cap put away |
| phone | ≥ 30 mm | no | kept dry, away from the sink |

- **Tipping target: at least 2.0 N in any direction, at any height up to the top of the scale (281 mm above the sink floor), with the big bottle on** (orchestrator's limit, not GUIDANCE; a design choice, not a measured child's push).
- **Estimates on the CAD** (`cad/print_notes.md` "Tipping", the bottle lying along the ribs; a rigid foot on a flat floor; model estimate, not bench-tested): full tank and a full 1.5 L bottle: 5.7 N at the rim and 3.4 N at the scale's top; water down to 60 mm: 4.9 and 2.9 N; a 2 L bottle: 7.0 and 4.1 N; **everything at its worst** (water at 60 mm, prints 10 % lighter, a 1.5 L bottle only filled to 1.4 L in a 30 g bottle, 15 mm off the middle): **4.6 and 2.7 N**. **Without the bottle: 0.5 and 0.3 N.** (Stage 1's hand estimates in `expected.md` were 0.1 N lower.) The bottle's ends, which reach past the foot and would touch the sink floor after a small tilt, are not counted. Sliding on a wet sink and bending of the foot aren't modelled.
- **The bottle on its own** lies between two ribs: it cannot tip over. It could roll off only if lifted over a rib.
- **Why the bottle goes on first and comes off last:** it is what keeps the tank steady. Full bottle on before water goes in, and off only once the tank is empty. Every page where the tank has water says so in full.
- **Water:** open at the top (no stored pressure), always in the empty sink with the drain open. Never moved with water in it or with the bottle on it. Don't catch a tipping tank. Wipe spills at once: a wet floor is slippery. Nobody drinks the water, and the tank is never a cup. **Clean-up names every container that held water:** the tank, the pouring bottle and the sink (the big bottle stays closed, or is emptied and recycled).
- **If a child needs a step,** it is wide and steady, stands on a dry floor, and the grown-up stands right beside the child.
- **Stop line (names every loaded part, including the bought ones):** "Stop if the tank, its foot, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper. Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands."
- **Reprint line:** "A new part is printed before the next session, never during it." Children stay away from the running printer. Never push anything into a hole.
- **Under 3s:** bin any broken bit (a snapped pointer tip, stopper tip, scale foot or rib, or a cracked piece of the tank); keep all parts and the bottle caps out of their reach.
- **Story:** Signora Ines stays beside the sink and runs the printer. There is no swing, height, open bath or cutting in the story.

### Who holds what (`contract.load_steps`; nobody needs more than two hands)
| step | part | load taken by | hands away | hands |
|---|---|---|---|---|
| page 7 step 1 | empty tank | grown-up | child, until it stands flat | grown-up 2, child 0 |
| page 7 step 2 | full big bottle (1.5–2 kg) | grown-up | child, until it lies on both ribs | grown-up 2, child 0 |
| page 7 steps 3–6 | float, pointer and scale (no water in the tank) | the foot and bottle | – | child 2, grown-up 0 |
| page 7 step 7 | stopper | grown-up holds the foot | child, until the stopper is in | grown-up 2, child 0 |
| page 8 steps 8–10, page 10 steps 19–21 | filling the tank | the foot and bottle | child, while the grown-up covers the hole and pours | grown-up 2 (a finger and a pouring hand; the pouring bottle is put down before "go"), child 1 on the timer |
| page 8 steps 11–12, page 10 steps 22–23 | running tank | the foot and bottle | everyone, from the tank, foot and bottle | grown-up 0 (or 1 to write), child 1 |
| page 8 step 13, page 10 step 24 | finger back over the hole | the foot and bottle | child | grown-up 1, child 0 |
| page 10 step 17 | press hole 2's stopper down, water at most 60 mm deep | grown-up holds the foot | child | grown-up 2, child 0 |
| page 10 step 18 | stopper into hole 1, tank empty, bottle still on | grown-up holds the foot | child | grown-up 2, child 0 |
| page 9 pause, page 11 after the last run, stop, recovery | the big bottle, only once the tank is empty | grown-up | child | grown-up 2, child 0 |

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica: misure di tempo, "rappresentare relazioni e dati con diagrammi"; Scienze: proprietà dei liquidi.
- **NGSS:** planning and carrying out investigations; analysing and interpreting data; using mathematics; constructing explanations.

## 11. Licence provenance
- CAND-477: Science World, "Water clock", https://www.scienceworld.ca/resource/water-clock/ (© Science World) and Little Bins for Little Hands, https://littlebinsforlittlehands.com/water-clock (©). Not allowed to copy; used only to understand the idea.
- **Redesign from concept: no geometry, text or images copied.** Outflow water clocks, including ones with a float and pointer, are ancient ideas.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** with both holes, L takes longer than T, even though both drops are 20 mm. Hole 2 saves time at both stretches and saves more seconds at L. Revealed from page 13.
- **Give-away list (`answer.tokens`):** "L takes longer" as a result, "slower lower down", "saves more at L", "the jet gets shorter", or a picture with filled-in times, lines that aren't parallel, or long and short jets. Guess C may name its option, worded as a guess. **Mechanism words (`answer.mechanism_tokens`):** "pressure", "presses harder", "pushes harder", "more water above", "deeper water". Page 10's heading is "Try it 2: the other hole" (not "can hole 2 make it fair?").
- **Neutral names:** hole 1 and hole 2 (1 and 2 dots); T and L; the big bottle and the pouring bottle.
- **Story need:** can one filling give two fair turns in the tower game? The child's times show that it can't: L takes longer with both holes. So every turn uses the same hole and the same stretch, and the tank is filled to the Fill line again each time (page 14). Without the test, nobody would know. **Set-ups before the test:** T and L, both 20 mm, and one filling for two turns (page 4); two holes of different sizes, and fill the tank again if needed (page 5).
- **Guesses (page 6):** Mira, "My guess: the same. Both drops are 20 millimetres" (wrong). Teo, "My guess: T takes longer. T goes first" (wrong). Pia, "My guess: L takes longer. Coil sits by L" (right). The reasons are surface features, not the mechanism. Guess 2 (page 10, before Try it 2): hole 2 saves more seconds at T, at L, or the same.
- **Recall sentence (FL-1, page 5):** "In the joined bottles, water and air took turns at the hole." Next line: "So this tank is open at the top."
- **Glossary:** hole (not orifice, nozzle, outlet or spout); stretch T or L (not zone or section); middle time (not median or average); pointer (not flag, needle or stick); big bottle (not weight, ballast or jug).
- **Science statements (truth table; stage 2A checks them against the model):**

| sentence | hole 1 T | hole 1 L | hole 2 T | hole 2 L | model check |
|---|---|---|---|---|---|
| "The more water above the hole, the faster it comes out." | true | true | true | true | flow grows with √z: OK |
| "So L takes longer than T. But both drops are the same length." | compares both | compares both | compares both | compares both | 17.7 > 12.5 s and 6.4 > 4.5 s; ratio 1.42 (1.38–1.45): OK |
| "Hole 2 saves time at T and at L, and more seconds at L." | compares both | compares both | compares both | compares both | 8.0 and 11.3 s saved: OK. Percentages would be about the same, so always say "seconds". |
| "Hole 2 doesn't make T and L equal." | – | – | true (pair) | true (pair) | 4.5 and 6.4 s: OK |
- **Next Pull:** on the Stairwell landing, a thin beam through a coin-sized hole in the landing shutter makes a fuzzy, upside-down picture of the street on the wall (OP-1, station 13; setting from the orchestrator, 2026-12-03).

## 13. Measurement procedure and expected values
- **Level:** the pointer's top on the scale, in mm above the middle of the hole. Start and end references are the printed lines (150 and 130 for T, 80 and 60 for L). Tool: the phone timer. The grown-up holds nothing during a run; the child reads the pointer and taps; a helper writes the time and clears the timer.
- **Timing:** the child taps as the pointer's top passes the start line and again at the end line. Each box uses the middle of three times. "Seconds saved" is hole 1's middle time minus hole 2's.
- **Values the adult is told (page 3, adult only, model ranges):** hole 1 T about 9–14 s and L about 12–20 s; hole 2 T about 4–5 s and L about 5–7 s.

**Expected-result model:** `experiments/MS-2/model.py` → `expected.md` (`tools/expect.py MS-2`). Effect size modelled, not bench-tested. Ratios for the middle of three, both bands:

| check | result |
|---|---|
| accepted noise (4 % of each time) | interaction 3.6 (one run) and 6.0 (three runs), clear |
| stricter noise (0.5 mm at each line, 0.2 s per tap) | hole 28.9, stretch 10.6, **interaction 5.0, clear** |
| one assumption at the end of its range | **at least 4.0, clear** (worst: hole 1 at 1.65 mm) |
| reading error 0.3 / 0.5 / 0.8 / 1.0 mm | 6.6 / 5.0 / 3.5 clear / 2.9 marginal |
| **simulated homes (`sensitivity_2x2` sample, 4000 homes, every assumption and error drawn together)** | **clear 73 %, marginal 27 %, not visible 0.0 %**: meets the HUMAN_DIRECTIVES 25 rule (not visible under 5 %, clear at least two thirds) |
| **combined worst case** (every assumption at its worst end, largest reading and tap errors 1 mm and 0.3 s) | **1.1, not visible** (interaction 0.49 s). Reported, not a stop (HUMAN_DIRECTIVES 25, Q-042.3). The hole effect (7.3) and stretch effect (4.5) stay clear there. With the standard errors: 1.9, marginal |
| 3 % or 6 % error shared by T and L within a run | 4.7 and 4.2, clear |

**Marginal** at a 1 mm reading error and in about a quarter of the homes: accepted because the hole and stretch effects stay clear, and the help row asks for three more runs when the seconds saved are nearly the same.

## 14. Page plan and page fit
Pages: 16 (page ladder: adult 481.2 mm, instructions 1184.6 mm)

**How it was decided (HUMAN_DIRECTIVES 25):** the full 14-page draft (`scratch/MS-2/s1r5-MS-2/skel14.md`, every required and safety line, every step picture) needed 481.2 mm of adult text and 1184.6 mm of instructions. `tools/page_ladder.py` printed: "14 pages are 0 mm (adult) and 191 mm (instructions) away, more than a trim can save" and **DECIDED: 16 pages (2 penalty points)**. No trim pass was offered. `experiments/MS-2/pages.json` was written by the ladder. The 16-page layout was then measured (`scratch/MS-2/s1r5-MS-2/skel.md`): **SKELETON OK**.

| page | 14-page draft used (mm) | 16-page layout used (mm) | free (mm) | fits 267 mm | 10 % target (240.3 mm) |
|---|---|---|---|---|---|
| 2 | 229.5 | 229.5 | 37.5 | yes | met |
| 3 | 251.7 | 251.7 | 15.3 | yes | **missed by 11.4 mm** |
| 7 | 295.6 | 261.7 | 5.3 | yes | **missed by 21.4 mm** |
| 8 | 325.0 | 223.2 | 43.8 | yes | met |
| 9 | 298.0 | 194.0 | 73.0 | yes | met |
| 10 | 266.0 | 232.8 | 34.2 | yes | met |
| 11 | – | 186.9 | 80.1 | yes | met |
| 12 | – | 184.2 | 82.8 | yes | met |

Translations run 10 to 30 % longer than English: page 7 (5.3 mm free) and page 3 (15.3 mm free) are the first to overflow in an edition. Page 7 carries only the build (its safety box, eight step cells with 23 mm pictures, the build help); if an edition overflows, its pictures can grow shorter or a help row can move to page 8 only with the build help kept in view, which stage 3 must solve per edition. Picture sizes in the draft are planning sizes, not drawings.

**The plan, page by page (16 pages; `tools/booklet_format.py MS-2`):**
1. **Cover** (required: title, Explorer's Question, time and prep facts, no answer).
2–3. **One adult text, in the order the adult does things** (required): who's who; part tiles; Needed (2 plastic bottles, water, a timer, the sink) and Nice to have; Grown-up check: stay beside, essential up to page 15 and the pause point; times; printing is a grown-up job and `dist/print/MS-2/`; clear the prints; test fit; leak test; after the leak test and the reprint line; on the day (the big bottle on first, off last); who does what and the step line; small parts and under 3s; check before every session; the stop line; water and spills; story-world hazards; what to expect (adult only); clean-up; Ask, don't tell. Optional: none.
4–6. **Comic part 1** and guess 1 (page 6). Set-ups on pages 4 and 5; names spoken by page 5; recall on page 5.
7. **Build** (required): grown-up box (no water yet; the bottle lines, step line, lean line, stop line in full); steps 1–7 and Ready; "If it doesn't fit" (4 rows).
8. **Try it 1** (required): T and L defined; guess re-tick; the full grown-up box for every run; the scale picture and steps 8–14.
9. **Try it 1: find the middle times** (required): steps 15–16; the hole 1 table; "Are the two turns fair?"; the pause line; "If it doesn't work" (guess row, stopper or wall leak, float, times, pointer). Faces page 8.
10. **Try it 2: the other hole** (required): hole widths; guess 2; factors and the 2 × 2 grid; the full grown-up box; steps 17–26.
11. **Try it 2: your times** (required): the hole 2 table; grown-up box after the last run (clean-up of the tank, both bottles, the parts, the floor and the sink); "If it doesn't work" with the stop line in full (times, pointer, jet). Faces page 10.
12. **Your 2 × 2 grid** (required): four boxes and seconds saved (step 27); guess 2 compared; 9–12 Logbook (factor, level, interaction; plot; CER); help row for nearly equal savings. Optional: none.
13–14. **Comic part 2** (the result appears from page 13, resolved on page 14).
15. **Map** (circle 12, trail to 13), science, Try this too, Show someone, mark the map.
16. **Everyday life and the activity** (spot the differences, PAGE12_ROTATION row 12).

No page sends the reader back: every repeated line is printed in full where its step is, and each table is on the page of its steps or on the facing page (8–9, 10–11). `check_pointers.find()` has not yet been run on the full booklet.

**Optional blocks in priority order (first to go):** 1 decoration; 2 extra Nice to have items.

## 15. What depends on what
| quantity | used by |
|---|---|
| zero = the middle of both holes; underside of the foot at −6 mm | all heights, the scale, jet reach, tipping heights |
| holes 1.5 and 2.5 mm; levels 150, 130, 80, 60 mm (accepted, don't change) | model, scale, pages 8–12, guesses, the answer, the science |
| inside width 38 mm | times, float gap, grams, water, steadiness |
| lip from 151, Fill line 157, rim 160 mm | time before T, scale positions, float check, tank height 166 mm |
| inside ribs at 46 mm, float 32 × 14 mm and about 10.8 mm deep, pointer 115.8 mm long, its top 112 mm above the water | whether the pointer stays in the slot, the lowest reading |
| scale lines at 12, 32, 82, 102 and 109 mm above the rim | every reading |
| foot frame 142 × 136 mm; ribs 50 mm apart and 14 mm tall, middle 78.6 mm from the tank's middle; the bottle lies along the ribs | tipping push, bottle size range, the bottle lines on pages 2–3 and 7–11 |
| three runs with each hole, middle times | model verdicts, session times, tables, every "Do steps … two more times" |
| step numbers 1 to 27 | pages 7–12, section 9's hands table |
| station 12, next station 13 (`tools/ids.py`) | map circle and trail, page 15, premise |

## 16. Human evidence needed, judgement calls, and files that disagree
- **Needs a human:** print the tank, float and stopper; check for leaks (walls, float, stopper) and that both holes are round and the right size; slice everything; measure the tipping push and any sliding with a real 1.5 L and 2 L bottle; try real kitchen sinks; time the pointer and the 2 × 2 with children of both bands; check that the shared run error is small.
- **Q-034:** no bottle measurements are needed for MS-2: the clock is printed, and the big bottle only has to lie on two ribs.
- **Files that disagree (reported, not edited):** `design/PAGE12_ROTATION.md` row 12 describes drips, cup marks and a windowsill; this clock gives a steady jet into the sink. `design/GUIDANCE.md` §5.4 does not yet list the kitchen sink in HOME_KIT (HUMAN_DIRECTIVES 25 added it). `experiments/MS-2/expected.md`'s width section still mentions "a jug" as a ruled-out tank (history only).

### Judgement calls (HUMAN_DIRECTIVES 25)
- Judgement call: the full measuring jug standing on the foot is replaced by a full 1.5 L or 2 L plastic bottle lying on its side across two ribs, because a lying bottle cannot tip on its own (the jug could, at about 1.8 N), it centres itself between the ribs whatever its size, it is already a HOME_KIT item, and it lets the tank with its foot be 18 mm shorter (150 mm, was 168); the cost is a second bottle in the Needed row.
- Judgement call: the foot's underside is raised from −8 to −6 mm and the rim lowered from 161 to 160 mm (Fill line 158 → 157 mm), because it gives the tank 4 mm of margin under the 170 mm envelope; the only effect on the model is 0.4 s less before T starts with hole 2 (2.0 s, 1.5–2.5 s), which the "3, 2, 1, go!" count covers.
- Judgement call: a plastic washing-up bowl is not offered instead of the sink, although it is in HOME_KIT, because the water that runs out of six runs (about 0.7 L) would rise above the holes, which are 6 mm above the floor, and slow the flow; the sink's open drain keeps the holes clear.
- Judgement call: adult prep done on an earlier day (2 min test fit, 8 min leak test) is disclosed and not counted in the session sums (44 and 56 min), as in every built booklet, because Q-008 is still open and the leak test must happen early enough for a reprint.
- Judgement call: page 7's build box leaves out the water-only lines ("never move a tank that holds water", "wipe spills", "nobody drinks the water"), because no water goes in during the build (the box says so); every one of them is printed in full on pages 8, 10 and 11, where water is used.
- Judgement call: planned at about 70 g, above the 65 g planning value but inside the light tier, because the ribs that carry the bottle cost about 6 g; stage 2A shrinks the frame bars if its CAD lands above 72 g. (Stage 2A: superseded by the next line.)
- Judgement call (stage 2A): the tank's walls, floor and the wall round each hole are 2.0 mm, printed with wall loops 5 and 5 + 5 shell layers (FL-2's water-tight rule), and the print goes up to the medium tier (84.8 g, 1 point), because a tank that weeps spoils every timed run and costs a 70 g reprint, while 1.6 mm walls would save only 2.6 g and still leave it medium.
- Judgement call (stage 2A): the stopper is a 7° tapered pin pushed down into a bore beside each hole, the bore leaning out by 7° so its inner side keeps the 2.0 mm wall to the water, because a sideways socket cannot print round without supports and a round taper seals; the grip tab stays above the sink floor.
- Judgement call (stage 2A): no "0" line is cut round the tank, because a 0.6 mm groove would leave a 1.4 mm wall where water presses; the zero stays the middle of the holes, given in `cad/features.json`.
- Judgement call (stage 2A): the Fill line is marked by a triangle, not the word "Fill", because printed parts carry only numbers, letters and symbols (design/L10N.md); the booklet still calls it the Fill line.
- Judgement call (stage 2A): the lip widens at 45° only up to the Fill line and a straight collar with two notches takes the scale's feet (instead of pockets on the outside), because the notches need no overhanging blocks and spill water above the Fill line first; model.py's widths are unchanged up to the Fill line.
- Judgement call (stage 2A): `--minwall scale=0.9` for `tools/cad_check.py`, because the scale's thinnest "wall" (0.97 mm) is the land between the 0.6 mm cuts of its numbers and lines, with 1.8 mm of mast behind every cut.


## Round-1 fixer fx-r5-MS-2-1 (2026-12-04)
- CAD: pouring lip outside cone meets the collar 1.0 mm below the Fill line (`LIP_OUT_LOW`); lip wall ≥ 2.0 mm, asserted (`lip_wall_min`). Stopper ×2 (`STOPPER_QTY`); both seated at once checked (no contact, tabs 52.7 mm apart, the other jet clear). 86.5 g / 2.56 h, medium tier, A1 mini native.
- Procedure (section 9 "Who holds what" now reads): page 8 step 7 a stopper into hole 2; step 8 the other stopper into hole 1; step 9 pour; step 10 the child counts, the grown-up pulls hole 1's stopper straight up (other hand on the foot); step 13 once the pointer is under 60, steps 8–12 again. Page 10 step 16 the loose stopper into hole 1 (tank empty; hole 2 keeps its stopper, no swap: fx-r6-MS-2-3, judge N r2); 17 press hole 2's stopper home; 18 after a run, hole 2's stopper back in; 20 the child counts, the grown-up pulls hole 2's stopper; 23 repeat from 18. The earlier table rows "finger back over the hole" (steps 13 and 24) and "step 17 twisting out" are superseded by this list (judge N r1).
- Leak test: 8 min, a stopper in each hole, then swap them (page 2; section 7 aligned).
- Pages 14–15 plan: steps 1–6 build, 7–26 Try it (judge G r1 row 78).
- Section 11 provenance: CAND-477 is the same candidate the url ledger tags CAND-w7-022 and CAND-w7-044 (judge L r1).
- Reprint filament (judge B r1): a failed tank costs about 70 g, the float, pointer, scale and each stopper under 7 g each.
- Difficulty 2 rests on the 2 × 2 method with the 9–12 line plot on page 12 (judge P r1).
- Section 16: GUIDANCE 5.4 now lists the kitchen sink; the earlier line saying it does not is superseded (judge B r1).
