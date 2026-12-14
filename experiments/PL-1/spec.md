---
exp_id: PL-1
code: PL-1
title: "Draw the Shake"
tier: core
week: 41
station: 32
next_station: 33
arc: 6
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.1
filament_grams: 63
mass_model: corrected
source_candidates: [CAND-347]
licence_provenance: redesign-from-concept
status: prepared
---

# PL-1 — Draw the Shake

Stage 1, build run 8 (worker s1-r8-PL-1, 2026-12-12). Replaces the batch-7 spec. Every gram, hour and width here is a model estimate: no CAD exists yet, nothing is bench-tested.

Pages: 14 (page ladder: adult 384.6 mm, instructions 676.6 mm)

## 1. Concept
**One sentence:** a heavy pen hanging on a string stays almost still when the ground under it shakes fast, so it draws the shake on paper that moves with the ground; a slow push it simply follows.
**The one variable:** how fast the child moves the base over the same 2 cm (between two tape marks): a fast shake (about 3 a second) or a slow push (one way in about 2 seconds). Size of move, bob, string, marker and strip stay the same.
- **6–8:** the fast shake draws a wide zigzag; the slow push draws an almost straight line. The bob stays almost still when shaken fast; it goes along with a slow push.
- **9–12:** the same, measured in mm (middle of three), plus the cause: shaken about twice as fast as its own swing (about 14 swings in 10 s, counted), the hanging bob has no time to follow.

Judgement call: the batch-7 design had three variables (shake size, empty vs loaded bob, direction) and a crank. Stage 1 keeps one variable (speed), drops the crank (the grown-up pulls the strip by hand) and the empty-bob trial (its outcome depends on pen friction and could not be modelled clearly). The direction idea (EM-2) moves to Try this too on page 14.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| reading | grown-up reads | reads alone |
| child's role | builds, sets the marker, shakes and pushes the base, compares strips | the same, measures widths, counts own swings |
| tries | one strip A, one strip B, one own shake C | three strips A (middle width), B likewise, C, own swings in 10 s |
| prediction | card: fast shake / the same / slow push | card + width in mm + reason |
| choice that changes what the child sees | step 16: chooses their own shake (tiny and fast, slow wobble, or in the middle), guesses its line, runs it on strip C | the same, and compares strip C's width with A and B |
| why it works | 3 sentences + contrast picture | cause named: faster than its own swing → no time to follow (CER in the Logbook) |
| show someone | shows strips A and B, or lets a person guess first | the same |

## 3. Pedagogical devices used
- **POE** (guess the wider line → shake → explain); **5E** spine.
- **Productive failure:** Teo's slow push first: an almost straight line ("It's broken!"). Modelled: under 3 mm read in 86 % of simulated homes; worst case 2.7 mm against 12.6 mm for the fast shake, so the story pattern (slow push draws almost nothing) holds over the whole range.
- **Middle of three with a worked example (9–12):** 7, 4, 9 mm → 4, 7, 9 → 7 mm (page 8).
- **Counting own swings (9–12):** the AC-3 swing time, used here to name the cause.
- **Re-rated difficulty:** stays 2. Devices added (middle of three, counting swings in 10 s, ruler widths) are all met earlier (FL-1, AC-3); the crank, a fine-motor step, was removed.

## 4. Builds on
- **AC-3** (every bob has its own swing; length sets the swing time): recall on page 5, own swings for 9–12.
- **EM-2** (direction): page 14 Try this too: shake along the strip instead of across.
- Next Core: **LO-1** The Secret Wheel (station 33): the Next Pull is a Caesar-coded note signed with a wheel.

## 5. Episode premise
See `content/PL-1/premise.md`. Story need: the roof strip shows a zigzag; only the child's result (fast shakes draw zigzags, slow pushes almost nothing) tells that the fan's rattle drew it, not the wind's slow rocking (page 12). Without the experiment the strip cannot be read, so the story does not resolve.

## 6. Predicted result, failure modes and recoveries
- **Expected (model, `experiments/PL-1/expected.md`):** fast shake 20.4 mm nominal (12.3–25.5 mm, p05–p95); slow push 0.8 mm (0.3–2.4 mm); own swing 0.70 s, about 14 swings in 10 s. Fast against slow: **clear** at nominal (ratio 9.3), clear in the worst case (ratio 4.7), clear in 100 % of 1500 simulated homes. String 15 mm shorter or longer (105 / 135 mm, a knot off or the hang missed): clear. CAD (stage 2A): L = 120 mm on two parallel strings, own swing 0.69 s, `cad/oracle.json` reproduces these numbers. Effect sizes are modelled, not bench-tested.
- **Booklet text:** "Shake A often draws a zigzag about 10 to 30 mm wide. Shake B often draws an almost straight line, under about 3 mm wide. The bob swings about 14 times in 10 seconds on its own."

| symptom | cause | recovery (help row) |
|---|---|---|
| no line | tip above the paper | slide the marker down a little |
| paper tears, thick line | tip presses | slide the marker up a little |
| bob tilts or spins | both string ends in one ear | one end through each ear; both strings hang straight |
| arch wobbles | loose feet | one turn of tape round each foot (test fit) |
| pen runs off the strip | shake near the bob's own swing (1.1 % of homes) | shake a little faster, stay between the marks |
| line B wiggles too (wrong-looking result) | jerky push or sudden stop | push smoothly, no jerk, new strip |
| base slides away | soft cloth, one hand | both grips, on the table |
| strip jams | crumpled or crooked strip | pull straight and flat; new strip |
| lid opens or a part cracks | wear | stop; grown-up puts the bob away closed and counts the coins back; reprint before the next session |
| line A thin, the bob moves along with the base | tip drags on the paper (presses too hard) | watch the bob: slide the marker up until the tip only just touches, then shake faster, 3 times a second, on a new strip |
| both strips the same | slow push too fast, or fast shake too slow | the help row for line B; count "shake-shake-shake" 3 a second |

## 7. Time
- **Print:** about 2.1 h, about 63 g, 2 plates on a 220 mm bed (2 on the A1 mini) (model estimates from `cad/check_mesh.json`, stage 2A). Light tier (≤ 72 g, ≤ 3.6 h), 12 % headroom.
- A1 mini: native fit (tallest part the arch, 168 mm printed flat; plates in `dist/print/PL-1/bed_180mm/`).
- **Adult prep:** 10 min (load the bob 5, cut strips 3, tape marks 2) + test fit 3 min.
- **Session:** 6–8 35 min; 9–12 45 min. **Clean-up:** 3 min. Sum 6–8: 51 min; 9–12: 61 min. The 60-min cap counts session time only (35 / 45 min), so both are within it.

## 8. Bill of materials
**Printed** (planned grams, model estimates):

| name | function | rough size (mm) | grams |
|---|---|---|---|
| base | open ladder: deck, two paper guides at each strip end (lips over the 50 mm strip's edges), two end grips with a cut double arrow, two arch sockets | 168 × 76 × 14 | 24.6 |
| arch | flat-printed arch, 120 mm inside; two string holes through the top beam, 57 mm apart; a hang line on each leg | 168 × 140 × 4 | 15.7 |
| bob | cup Ø 45 × 32: coins on edge round a central marker tube (bore 15.5: markers 13–15 mm, 8–13 mm with tape; slit collar + rubber band), two ears with string holes, top line inside | 64 × 45 × 52 | 17.7 |
| lid | push-on with a click (snap bead), collar hole, nail tab; taped shut by the adult | Ø 49 × 10 | 6.3 |
| | | total (2 plates, 2.07 h) | 63.2 |

No part under 45 mm. No supports. Shrink pass: the first CAD build was 88 g (medium); arch 4 mm thick with 10 mm legs and lightening slots, grips 8 × 76 × 10, thin rails and cross bars, deck 2.4 mm with two windows beside the pen line → 63.2 g (light, 12 % headroom). Every assert re-run; every mark and load path in solid material.

Judgement call (stage 2A): the bob hangs on two parallel strings through two holes in the arch beam instead of one string in notch 2 of notches 1–4, because a felt-tip up to 145 mm stands up through the middle of the bob and a single string to one notch would meet it; parallel strings leave the middle free and keep the pen upright. L = 120 mm from the ear tops to the beam holes (swing 0.69 s). String 50 cm (two strings and two knots need about 43 cm).

Judgement call (stage 2A): coins too big to lie flat in the 11 mm ring round the tube stand on edge; the stage-1 fill line becomes a top line (coins stay under it) and the dose stays "about 50 g" (count or scale).

**Home kit (HOME_KIT names; home kit first):**
- Needed: markers (1 felt-tip, 13–15 mm wide, at most 14.5 cm long without its cap, with cap; a tape-wrapped 8–13 mm marker is a fallback only: the grown-up checks it with the shake check on page 3 and page 7 before the child starts; no claim that it works) · coins (about 50 g, e.g. 10 × 5 g; adult only) · string (50 cm) · rubber bands (1) · tape (a few short pieces) · paper (2 A4 or Letter sheets cut into 8 strips 50 mm wide; a third sheet for retries, 9–12 three tries and page 14) · pencils (1) · scissors (grown-up only, to cut strips) · 9–12: a ruler (mm), a clock or timer (seconds).
- Nice to have: a kitchen scale (weigh the coins), coloured pencils (or say it), journey map (circle 32), markers (map and page 14), yoghurt pots (keep the parts).
- Marker check (not bench-tested; HUMAN_DIRECTIVES 27, no print test in this run): Needed asks for the standard size the bore takes, 13–15 mm (HUMAN_DIRECTIVES 31). A thinner 8–13 mm felt-tip wrapped in tape is a fallback the grown-up checks before the child starts (page 3 test fit, page 7 help row: tip the bob, shake the base fast; if the marker moves, use another marker). The booklet makes no claim that the wrap works. Bench test under Needs a human (print_notes).
- Reprints: a reprint of the bob or lid after a crack takes about 18 / 6 g of filament (model estimate).
- Coin check: any coins 15–27 mm across, standing on edge round the tube under the top line (CAD: two deep a side, 30 cm³ of space); the result does not depend on the exact mass (the swing time does not depend on mass; the model has no mass term).

**Top-up:** none (ledger stays at EUR 32.70 of 40, the running total of the last row of `release/topup_ledger.csv`). No `experiments/PL-1/topups.csv` is filed: PL-1 books nothing.

## 9. Safety notes
GUIDANCE §7.1, word for word: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person." and "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- Coins: handled by the adult, sealed in the bob (click lid + tape). Younger-children line names coins, a cracked piece and the string.
- String: "The string never goes round a neck" (orchestrator's limit, not GUIDANCE; applied for strangulation risk with younger children).
- Moving parts: the bob swings inside the arch; no pinch point; fingers out from under the arch while it swings. The base is moved on the table, never lifted.
- Scissors: adult cuts strips; 9–12 may use child-safe scissors with the adult present.
- Story-world hazard: roof terrace → "on a roof or balcony, only with a grown-up and away from the railing".
- No water, magnets, batteries, heat, pressure, launched parts. Three session lines: supervision, inspect, bin broken bits: in `contract.required_lines`.
- Repeated where steps need them (12a): coin/lid/string line on page 7, grip line on pages 8 and 9, coin line on page 9.

## 10. Curriculum fit
Indicazioni Nazionali: forces and motion; Earth sciences (how earthquakes are recorded); measuring lengths. NGSS: models, investigations, data; 4-ESS3-2 pointer, 3-PS2-2 (patterns of motion).

## 11. Licence provenance
CAND-347: Science World BC "Make your own seismograph" (scienceworld.ca/resource/make-your-own-seismograph/) and California Academy of Sciences "Measuring earthquakes" (calacademy.org/educators/lesson-plans/measuring-earthquakes), cited by URL only. The ledger tags them CAND-w4-026 and CAND-w4-024. Redesign from concept: no geometry, text or images copied.

## 12. The answer and the story need
- **Answer:** the fast shake draws a wide zigzag; the slow push over the same 2 cm draws an almost straight line. Tokens and mechanism tokens: `contract.json`. Part and card names are neutral (base, arch, bob, lid; strips A, B, C; cards "fast shake", "the same", "slow push").
- **Guesses:** Teo slow push (wrong: "goes all the way to the mark"), Pia the same (wrong: "both go 2 cm"), Mira fast shake (right, surface reason: "rattles louder"; her 8 mm is too small: Best Wrong Guesses). No guess states the mechanism.
- **Story need:** page 12, the roof strip's zigzag is read with the child's result. Setups: fan box and wind rocking (page 4), the zigzag strip (page 5).
- **Recall:** "Every bob has its own swing: the short bob swung faster than the long one." (page 5).

## 13. Measurement procedure and expected values
- Set-up (CAD, stage 2A): the bob hangs on two parallel strings, 120 mm from the ear tops to the beam holes; the lid top hangs level with the hang lines on the arch legs; the marker tip just touches the paper (sticks out about 21 mm under the bob). Two tape marks 2 cm apart on the table (grown-up). Child holds both grips and moves the base between them; grown-up pulls the strip steadily while the child counts to 5. Strips labelled A, B, C in pencil (letters, never colour).
- 9–12: each strip's width edge to edge with a ruler, in mm; three tries, middle value. Own swings: push the bob once, let go, count swings in 10 s on the clock (one swing = out and back to where it started).
- **Needs a human (judge K, round 1):** one bench test of strips A and B with a felt-tip set just touching and pressed lightly (no bend in the tip), before the page 10 'What to expect' numbers are kept. If A drops under 10 mm with normal tip contact, change the page 10 range and the page 7 step 5 wording ('tip only just touches, no bend in the tip'). Not done in fix-r9-PL-1-r1 or fix-r9-PL-1-cc (no bench test before the adult build, HUMAN_DIRECTIVES 27); the numbers stay model estimates and page 10 says so. Also open: whether a 9–12 child can count a 0.7 s swing for 10 s (judge K, round 2).
- Science statements (stage 2A checks against the model): `contract.science_statements`. Model checks: `contract.model_checks` (all ok).

## 14. Page plan and measured fit
Page plan: `contract.page_plan`; no pointer back to an earlier page. Measured with `tools/page_skeleton.py` (draft: `scratch/PL-1/s1-r8-PL-1/skel.md`):

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 226.0 | 41.0 | 15.3 | yes | met |
| 3 | 158.6 | 108.4 | 40.6 | yes | met |
| 7 | 190.1 | 76.9 | 28.8 | yes | met |
| 8 | 168.6 | 98.4 | 36.8 | yes | met |
| 9 | 185.0 | 82.0 | 30.7 | yes | met |
| 10 | 132.9 | 134.1 | 50.2 | yes | met |

SKELETON OK. Page 2 has the least free height (41 mm); translations run 10–30 % longer, so it overflows first; page 3 has room to take blocks from it.

## 15. What depends on what
`contract.depends_on`: string length L = 120 mm on two parallel strings through the beam holes (model, page 7 steps 2–3, page 10; string 50 cm), paper guide width (50 mm strips, channel 51), marker bore 15.5 and collar (13–15 mm; 8–13 mm with tape; at most 145 mm long), bob 45 mm and lid 49 mm (every part ≥ 45 mm), coins on edge under the top line, closed string holes (CAD: `experiments/PL-1/cad/`).
