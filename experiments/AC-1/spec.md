---
exp_id: AC-1
code: AC-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Straws that Sing"
tier: core
week: 18
arc: 3
branches_from: null
row: R04
bands: [6-8, 9-12]
difficulty: 2            # raised from 1 after judge round 1 (P): one new skill, section 3
session_minutes: {6-8: 39, 9-12: 49}   # set-up + session + tidy, section 7; estimates
print_hours: 1.1         # model estimate 1.09 h (tools/check_mesh.py via cad_check, stage 2A s2a-r5-AC-1), not sliced
filament_grams: 34       # model estimate 33.7 g (check_mesh.json), PLA; light tier
mass_model: corrected
source_candidates: [CAND-244]
licence_provenance: redesign-from-concept
status: prepared
---

# AC-1 — Straws that Sing

> **Stage 1, run 5 (s1r5-AC-1, 2026-12-04): done.** Pages: 14, decided by `tools/page_ladder.py` (1 penalty point); every measured page fits (`SKELETON OK`, section 14). Print tier: **light** (33.7 g, 1.09 h, model estimate from the CAD, stage 2A; section 8). One printed part: the holder (8 blind sockets and a cutting groove). The grown-up cuts the straws the day before; nobody cuts in the session.
> - **Nothing here has been printed, sliced or bench-tested.** Grams, hours and note sizes are model or hand estimates; the effect size is modelled (`model.py`, `expected.md`), not bench-tested.
> - **Untested risks:** a socket that seals well enough for a clear note; real straws' widths against S/M/L; paper straws' note.

## 1. Concept
Blown across the top, the air inside a straw closed at the bottom wobbles and sings a note, and a shorter straw sings a higher note.
- **6–8:** The air inside the straw wobbles up and down when you blow across the top. In a short straw it wobbles faster, and faster wobbling sounds higher.
- **9–12:** The note is set by the air inside, from the closed bottom to the open top. Half as long wobbles twice as fast: the same note, about 8 notes higher.

**The one thing the child changes:** the straw played (its length: straws 1 to 8, cut at marks 1 to 8). Everything else stays the same: the same holder, the same straws, the same gentle blow across the top.

Science note (judge M): high or low is the note, not how loud it is. Blowing harder makes it louder, and far too hard makes it jump to a squeak; the basic note is set by the length. The lengths give an approximate scale; the end correction at the open top (larger when the lip shades it) moves every note a little.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | matches each straw to its socket by its mark, plays, listens, says what is higher | the same, then the Logbook table with lengths, the half-length question, CER |
| reading | read-aloud by the adult | reads alone; the adult reads the grown-up lines |
| steps the child does | 1–15 | 1–16 (16: straw 1 then straw 8, three times: the same note, only higher?) |
| prediction form | picks one of three pictures (longest / all the same / shortest) | the same, with a reason |
| why-it-works | contrast picture (long straw: slow, wide wave; short straw: fast, tight wave) + ≤ 2 sentences | Claim–Evidence–Reasoning from the card and the lengths table |
| 6–8 choice that changes the outcome | step 12: chooses two straws (not next to each other), guesses which is higher, plays them; Try this too: makes up a tune | chooses the pair too; Try this too: straw 1 open at both ends against straw 8 |
| show someone | plays straw 1 and straw 8 and asks someone to guess first which is higher | the same, then explains the half length |

The prepared spec had the 9–12 child cut their own straws and the 6–8 child choose an extra length to cut in the session; both are removed (Judgement call, section 16).

## 3. Pedagogical devices used
- **POE:** page 6 (guess), pages 8–10 (play and listen), pages 11–13 (explain).
- **Productive failure:** blowing into the straw like a whistle gives only a puff (step 5, "Try it" before the comic shows Teo's puff on page 11; the fix is in the If-it-doesn't-work box on page 8 and in the Story Return). Helper tip: "Let the straw only puff, then ask where the wind goes on the tubes."
- **Fair test and repeated trials (since FL-1):** the same gentle blow; each pair played three times, one straight after the other (step 8, step 14, step 16).
- **Reading a printed scale:** each straw is matched to its socket by the mark it reaches in the groove (steps 1–3); the zero is the groove's end wall.
- **CER (9–12), dialogic questions, Guess-then-Go, Best Wrong Guesses (since OP-1), trail of discovery stamps:** as in earlier episodes.
- **Difficulty 2 (raised from 1 after judge round 1, P5.5):** blowing a thin stream across the top of a straw is a new motor skill that no earlier Core episode teaches; reading a numbered mark and a three-times comparison are already in the skills thread. One new skill: difficulty 2. (The selection record, `content/map/stations.yaml` and `design/JOURNEY.md` still say 1: reported to the orchestrator.)

## 4. Builds on
- **Earlier episodes:** MS-2 (a changed level changed how fast the clock ran). Recall, one plain sentence on page 5 (Mira): "In the water clock, the pointer dropped more slowly when the water was lower." Adult link-back prompt: "When the water in the clock was lower, what changed?" No part is reused. Sound entry of Arc 3.
- **Branches:** side-quests AC+1 to AC+5 build on this; AC+2 and BI+4 use its straw sockets and the straw ladder S/M/L mapping (3/4/5).

## 5. Episode premise
On windy nights one of the old open-topped tubes on the landing shelf squeals the highest note of all and wakes Luca. There is one lid, and no wind today. The children make a row of singing straws in a printed holder to find which tube squeals. Full premise: `content/AC-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
### The set-up and its one zero
- **Holder** (one printed part, as built): a bar 169 × 36 × 12.5 mm, printed flat. Along its back, 8 blind sockets 10 mm deep in a row, 19 mm apart, socket 1 at the left to socket 8 at the right, each with its digit and that many dots in front of it; three small crush ribs in each socket grip the straw. The floor of each socket closes the bottom end of its straw. Along its front, a 90° V groove 6 mm deep with an end wall at the left end and cut marks 1 to 8 (lines across the groove and down the front face, the digit under each line). Seen from the front, the end wall and socket 1 are at the same (left) end. The straw's factory end (the one that touched the end wall) goes down into the socket.
- **Zero:** every length is measured from the straw's closed bottom end. In the groove that end touches the end wall; in the holder it touches the socket floor. So the cut marks (164, 146, 130, 123, 109, 97, 87, 82 mm from the end wall) are the lengths of the air inside each straw, from the closed end to the open top.
- **Mouth position (contract `lip_gap`):** the child holds the holder by its two ends, below the chin, and puts the top end of one straw just under the lower lip. The holder's top face is then the straw's length minus the 10 mm socket below the lips: at least 82 − 10 = 72 mm (straw 8), so "about 7 cm" in the booklet. No printed part touches the mouth (judge F18).
- **Bought item checked against the steps (contract `straw_straight`, `straw_width_max`):** the straight part of each straw must be longer than mark 1 (164 mm) plus room to hold and cut: at least 17 cm. A standard straight drinking straw is about 19–21 cm (retail; **not measured here**); a bendy straw's straight part is often shorter than 17 cm, so the Needed row says "straight part at least 17 cm" and the day-before check lays one straw in the groove: its straight part must reach past mark 1. Width: S/M/L cover straw ladder 3, 4 and 5 (about 5, 6 and 7 mm); the Needed row asks for 5 to 7 mm.

### Expected observation (model estimate, `expected.md`, not bench-tested)
- Blown across the top, each straw sings a clear, breathy note: straw 1 about 516 Hz, straw 8 about 1018 Hz (nominal). **The shorter the straw, the higher the note.**
- Straw 8 (half of straw 1) sounds like straw 1, only higher: 11.8 semitones (an octave is 12), "the same note, about 8 notes up".
- **Visible?** Straw 1 against straw 8: +11.8 semitones against a child's pitch step of 0.5 (6–8) or 0.3 (9–12) semitones: ratio 21.5 even at the worst end of any one assumption, **clear in 100 % of 4000 simulated homes**. The booklet's result and the story rest only on this.
- Supporting, not relied on: the closest neighbours (straws 3–4 and 7–8) are about one semitone apart: marginal for 6–8 (ratio 1.9–2.0), clear for 9–12 (3.1–3.3) at nominal; heard as the same in about 50 % (6–8) and 22 % (9–12) of simulated homes. The What to expect box says so. Step 10 asks for two straws that are not next to each other: the closest such pair (6 and 8) is +2.8 semitones, worst single end +1.8, ratio 3.7: clear. Every step of the scale goes up in 94.6 % of simulated homes.
- Assumptions (all in `model.py`): speed of sound 337–349 m/s; straw inner radius 2.3–3.3 mm; end correction 0.6–1.5 × the inner radius; cut error ±2 mm; one straw in four with a small leak (0–1 semitone up); a child's pitch step 0.5 (6–8) and 0.3 (9–12) semitones. **Assumed, not measured** except the speed of sound.
- Both edges of the bought-item range were run: inner radius 2.3 mm (a 5 mm straw) and 3.3 mm (a 7 mm straw) change the main result by under 0.1 semitone (11.81 and 11.73).

### What the child really meets: the planned failure (LESSONS 58)
- **Designed failure:** step 5 says "Try it: put your lips round the top of straw 1, like a whistle. Blow into it." With the lips round a closed pipe there is no edge for the air jet to split on; the air comes back out round the lips and no note forms. Verdict: **categorical**, true for every straw, every holder size and every assumption (in `model.py`'s docstring; not a number). The story pattern it carries (Teo blows into it, Mira blows across) therefore holds in every home.
- The loose socket (a weak, airy note) is a help row only; the story does not rely on it.

### Failure table
| symptom | cause | recovery (no blade, no tool outside the kit) |
|---|---|---|
| Only a puff of air (designed failure) | blowing into the straw | hold the top just under the lower lip; blow a thin stream across the top, not into it |
| Still no note | jet misses the edge | tip the holder a little towards you or away; blow more gently |
| Weak, airy note | air leaks at the socket | push the straw to the bottom of its socket; still weak: one turn of tape round its end |
| Sharp squeak | blowing too hard (jump to a higher note) | blow more gently |
| Two straws sound the same | a straw cut at the wrong mark, or neighbours close in pitch | check each straw in the groove: it must reach its own mark |
| Split or soggy straw | breath moisture (paper) or a split | bin it, use the spare |
| A straw keeps falling out | loose socket (fit variant) | one turn of tape round its end |
| A straw will not go in | tight socket (fit variant) | never force it; the grown-up prints the next size up (S to M, M to L) before the next session |
| Holder cracks, a socket wall breaks | damage | stop; put the parts away; a new holder is printed before the next session |

## 7. Time
- **Printing:** about 1.1 h (model estimate, 1 plate), the day before.
- **Day before (grown-up, not counted in the session):** test fit 2 min, straw check 1 min, cutting the straws 5 min.
- **Session day:** set-up 1 min + session + clean-up 3 min.
  - 6–8: comic part 1 6 min, build 5, Try it 1 5, Try it 2 7, page 10 3, comic part 2 4, map and science 5 = 35 min; **1 + 35 + 3 = 39 min (cap 45)**.
  - 9–12: the same plus step 16 3 min, Logbook and CER 7 min = 45 min; **1 + 45 + 3 = 49 min (cap 60)**.
- **Pause point:** after step 7 (straw 1 has sung a clear note).
- A1 mini: native fit (the holder is 169 mm long, inside the 170 mm envelope and the 180 mm A1 mini; `tools/cad_check.py` and `tools/a1mini.py`, 1 plate on either bed). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | fits |
|---|---|---|---|---|
| holder | 8 blind sockets 10 mm deep numbered 1–8 (digits and dots; the floor closes each straw; three crush ribs each); a 90° V groove along the front with an end wall and cut marks 1–8 at 164, 146, 130, 123, 109, 97, 87, 82 mm from the wall | 169 × 36 × 12.5 | PLA | sockets S/M/L = straw ladder 3/4/5: bore = the ladder hole − 0.10 (S 5.90, M 6.65, L 7.40 mm), ribs 0.40 high (inscribed S 5.10, M 5.85, L 6.60), location / light squeeze on every straw of the number (`cad/print_notes.md` Fits); bought object: drinking straw 5–7 mm (retailers call 5, 6 and 8 mm "standard"); adjustable feature: one turn of tape round the straw's bottom end; tight: the next size up |

**Mass and time (model estimate from the CAD, `cad/check_mesh.json`, not sliced):** **33.7 g, 1.09 h, 1 plate on a 220 mm bed (and 1 on the A1 mini). Light tier (≤ 72 g, ≤ 3.6 h): 0 points.** Heavier than the stage-1 hand estimate (28 g) because the bar is 36 mm deep, not 26: the 6 mm groove, the digit-and-dot row and the sockets need it side by side; the socket floor was thinned to 2.5 mm (bar 12.5 mm tall, not 14). Only one variant is printed per family.

**Home kit (HOME_KIT names):**
- Needed: **straws** — drinking straws, 9 per child, plastic or paper, all the same kind, 5 to 7 mm wide, straight part at least 17 cm (8 to cut, 1 spare); **child-safe scissors** — used by the grown-up only, the day before; **a marker** — 1 per child, a different colour for each child, and each child's own number of stripes (one, two or three), 2 cm from the end without a bend (for the grown-up); paper straws: 9 more per child for each later day.
- Nice to have: **pencils** (write, or say it), **journey map** (A3 or 2 × A4: circle 15), **coloured pencils or markers** (map and page 14), **tape** (a loose straw), **dish soap and a cloth** (clean-up), **a pot, bag or envelope per child**, with their name (their straws), **yoghurt pots** (keep the parts).
- **Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
Rules quoted word for word from `design/GUIDANCE.md` §7.1 and how they apply:
- "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." Page 2.
- "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present)". The holder is 169 mm long (the only printed part); the shortest straw 82 mm. Straw offcuts are made by the grown-up the day before and binned at once. Cutting is the grown-up's job the day before, never in the session (BUILDER rule 8, "No cutting, sanding or blade use by anyone inside the session": stricter than GUIDANCE, which allows the 9–12 child child-safe scissors with the adult present; applied).
- "**Pressure:** nothing sealed is pressurised" — nothing is: the straws are open at the top and the child blows across them. Not applicable beyond that; no tube or syringe with liquid (GUIDANCE §7.3 tube line does not apply).
- Magnets, batteries, heat, chemicals, glass, balloons: none. Water: only warm soapy water to wash plastic straws at clean-up.
- **Mouth contact (judge F18, "No food or mouth contact with printed parts"):** only straws touch the lips; the holder stays at least 7 cm below them. Each child plays only their own straws; straws are never shared; paper ones are binned after, plastic ones washed and kept by name.
- **Blowing:** "Dizzy? Stop, sit and breathe normally." Nobody walks or runs with a straw at the mouth. The child plays sitting at a table.
- GUIDANCE §7.3 lines on pages 2–3: test objects ≥ 30 mm (every whole part over 30 mm; the shortest straw 82 mm), check before every session (the thin walls between sockets, the groove's end wall), younger children in the house (snapped socket wall, straw offcuts, straws out of reach), who does what, stop condition ("Stop if the holder cracks or a wall between the sockets breaks": no part holds pressure or load; the holder is named), story-world hazards (the landing, the stairs, the lid put on by Ines), clean-up and disposal. A new part is printed before the next session, never during it.
- Repeated where the steps need them (HUMAN_DIRECTIVES 24): page 7 (a grown-up stays; own straws; the holder never goes to your mouth), page 8 and page 9 (own straws, hold by the ends below the chin, blow gently, dizzy, never walk or run with a straw at your mouth), page 13 Try this too (own straws, across the top gently, dizzy line, sit down).

### Who holds what (`contract.load_steps`; nobody needs more than two hands)
| where | what | hands |
|---|---|---|
| page 2, cutting (day before) | straw in the groove, scissors; no load | grown-up 2 (one holds the straw on the wall side, one cuts) |
| page 7 steps 1–4 | straw into socket; no load | child 2 |
| pages 8–9 steps 5–11 | holder held by its ends below the chin; no load | child 2; put down between turns |
| page 13 Try this too | straw 1 held near its bottom, end uncovered | child 1 |

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: il suono, le sue caratteristiche (alto e basso); Musica: esplorare le possibilità sonore di oggetti; Matematica: misure di lunghezza, la metà.
- **NGSS:** 1-PS4-1 (vibrating materials make sound); planning and carrying out investigations; developing and using models; constructing explanations.

## 11. Licence provenance
- CAND-244: Science Fun "Easy pan flute"; howtosmile/MSI "Straw pipes"; Buggy and Buddy (all rights reserved or not stated). Read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** Lengths are computed from the closed-pipe formula in `model.py`; the holder with its socket floors and cutting groove is original.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **Answer:** the shorter the straw, the higher its note; straw 8 (82 mm) highest, straw 1 (164 mm) lowest; straw 8 sounds like straw 1, only higher. Shown from page 11. Pages 7–10 show the holder, the groove, straws and one size of music-note symbol for any straw (never bigger, smaller, higher or lower notes by straw); the What to expect box is upside down and grown-up only.
- **Neutral names:** holder, socket, groove, mark, straws 1–8 (numbers only; the holder carries digits and dots, no note letters, which would tell a musician that 1 is low).
- **Story need:** every windy night one tube squeals the highest note of them all and wakes Luca; one lid; no wind today, so nobody can hear which tube. Resolved on page 12 only by the child's result: the shortest straw sang the highest note, so the lid goes on the shortest tube. Remove the test and the children would have to guess (Teo would cap the longest). Set-ups: "the highest note of them all", "one lid", "every tube is a different length" (page 4); "open at the top, closed at the bottom", "no wind" (page 5).
- **Guesses (page 6):** Teo — the longest ("it's the biggest, so it's the loudest": confuses loud and high; wrong). Mira — all the same ("they're all the same straws"; wrong; Best Wrong Guesses on page 11). Pia — the shortest ("small things squeak, like a mouse": a surface reason, not the mechanism; right). The mechanism (the air wobbles faster in a short straw) is first said on page 12 by Teo, who has just heard it.
- **Explorer's Question:** "What makes one straw sing a high note and another a low note?" (13 words; no answer token).
- **Glossary:** straw (not pipe, whistle, flute); tube only for the old metal tubes in the story; holder (not stand, base, rack, pan flute, jig); socket (not hole, slot, cup); groove (not channel, track); mark (not line, notch); note, high/low (never loud/quiet or big/small for how high); wobble (not shake, buzz); lid (not cap, cork, plug).
- **Next Pull (towards AC-2, station 16):** a little girl plucks the one rubber band of her toy guitar: always the same note; Coil "?". No pinching shown (that is AC-2's answer).

## 13. Measurement procedure and expected values
- **What the child measures:** nothing with a ruler. Steps 1–3: lay a straw in the groove, its end against the end wall (start reference); read the mark its other end reaches (end reference); the child says the number and pushes the straw into that socket. Who holds: the child, both hands. Who reads: the child. Says: the number.
- **What the child compares:** two notes by ear, one straight after the other, three times (steps 8, 11); says or writes the straw number on the results card.
- **Numbers the adult is told to expect** (`contract.measurements`, all from the CAD marks or `model.py`): straw lengths 164 … 82 mm (page 10 table), the shortest straw 82 mm and the 7 cm lip gap (page 3), straight part at least 17 cm and 5 to 7 mm wide (page 2), 34 g and about 1.1 h (page 2), "about 8 notes up" (page 10). Stage 2A computed each from the model and the CAD: `cad/oracle.json` (lengths measured on the holder from the end wall's inside face; lip gap 72 mm; mass 34 g).

## 14. Page plan and page fit
Pages: 14 (page ladder: adult 374.9 mm, instructions 612.8 mm)

Measured with `tools/page_skeleton.py` on the real draft (`scratch/AC-1/s1r5-AC-1/skel.md`: pages 2 and 3 with every required, safety and adult-prep line; pages 7–10 with every step, every repeated safety line in full, every help row, the results card, the Logbook and What to expect; grey boxes for pictures). `tools/page_ladder.py`: 12 pages are 121 mm over on the adult page, too far for a trim; **DECIDED 14 pages (1 point)**.

| page | used mm of 267 | free mm | free % | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|
| 2 | 232.9 | 34.1 | 12.8 | yes | met |
| 3 | 142.0 | 125.0 | 46.8 | yes | met |
| 7 | 129.9 | 137.1 | 51.4 | yes | met |
| 8 | 189.6 | 77.4 | 29.0 | yes | met |
| 9 | 142.2 | 124.8 | 46.7 | yes | met |
| 10 | 151.1 | 115.9 | 43.4 | yes | met |

SKELETON OK. Every 10 % target met. Translations run 10–30 % longer than English: page 2 (34.1 mm free) is the first to overflow in an edition; its last block (cutting the straws) may run on to page 3, which has room (pages 2 and 3 are one text and face each other).

Page plan (blocks in reading order; all required unless marked):
1. Cover: title, the holder with straws on the landing shelf beside the old tubes (no music notes sized or placed by straw), Explorer's Question, facts.
2. Who's who; holder tile ×1 and straws ×8; holder size (straw number 3 = S, 4 = M, 5 = L); Needed; Nice to have; Grown-up check: plan, times, pause; printing; print pack `dist/print/AC-1/`; clear the prints; check the straws; test fit; a new part before the next session; cutting the straws (you cut, scissors stay with you, own 8 + 1 spare, bin every offcut).
3. Grown-up check, continued: set-up; supervision; You do / The child does; straws and mouths (own straws, holder never to the mouth, 7 cm, blow gently, dizzy, no walking); check before every session; stop if; younger children; small parts; in the story; clean-up; Ask, don't tell (with Link back).
4. Comic 1–4: windy night, the tubes hoot; every tube a different length; Rosa: the squeal, the highest note of them all, wakes Luca; one lid.
5. Comic 5–8: names spoken; no wind today; open at the top, closed at the bottom; the straw cup; recall (Mira); Ines prints the holder.
6. Comic 9–12: three guesses; Guess-then-Go; Guess first! box; hand-off.
7. Build: safety lines repeated; parts strip; steps 1–4; check line.
8. Try it 1: safety lines repeated; steps 5 (Try it: blow into it), 6, 7; If it doesn't work (9 rows).
9. Try it 2: safety lines repeated; fair test; steps 8–11 (11 is 9–12); results card.
10. What did you find?; not sure yet; Rosa's lid choice; 9–12 Logbook (lengths table, CER); What to expect (grown-up only, upside down). Optional: contrast picture (priority 1).
11. Comic 13–16: Teo's puff; Mira blows across; straw 1, straw 8; the scale; Mira keeps her wrong guess.
12. Comic 17–20: Teo says the mechanism; shortest straw, shortest tube; Ines puts the lid on from the landing floor; windy night, Luca sleeps; Next Pull.
13. Congratulations, circle 15, trail to 16; Show someone; The science of singing straws (two diagrams, ≤ 2 sentences; 9–12 half length); Try this too (6–8: make up a tune; 9–12: straw 1 open at both ends against straw 8), each with its own safety lines repeated in full.
14. Singing straws in everyday life (4 tiles: pan pipes; organ pipes; blowing across a plastic bottle with a little or a lot of water; a recorder whose holes change the length of air); activity C (PAGE12_ROTATION row 15): find and count the short and the long straws in the busy band scene, courtyard music afternoon.

No page sends the reader back: every step's safety line, drawing and number is on its own page; the results card is on page 9 and page 10 asks again in words.

## 15. What depends on what
| quantity | used in |
|---|---|
| cut marks 1–8 (from the groove's end wall) | page 2 straw check and cutting; page 7 steps 1–3; page 8 help row; page 10 table and lengths; `model.py` LENGTHS; What to expect |
| socket depth 10 mm, socket floor = closed end | page 3 lip gap 7 cm; page 7 step 3; `model.py` zero |
| socket bores S/M/L (ladder 3/4/5: bore 5.90/6.65/7.40 mm, three crush ribs 0.40 mm) | page 2 holder size and test fit (tight: next size up; loose: tape); page 8 help rows |
| holder layout (end wall and socket 1 at the left, groove at the front; factory end down) | page 2 cutting picture; page 7 steps 1–4; pages 8–9 holding pictures; `cad/features.json`, `cad/assembly_poses.json` |
| socket numbers 1–8 | page 7 step 3; pages 8–10 |
| mass, time, plates (33.7 g, 1.09 h, 1 plate: `cad/check_mesh.json`) | page 1 facts; page 2 times and print pack |

## 16. Human evidence needed, judgement calls, and files that disagree
**Needs a human:** slicer run (grams, hours); a printed holder with real straws (does each socket seal for a clear note; do S/M/L match ladder 3/4/5; paper straws); a listening check of the scale and of straw 1 against straw 8 with children.

### Judgement calls (HUMAN_DIRECTIVES 25)
- Judgement call: one printed part (the holder carries both the sockets and the cutting groove) instead of a holder and a separate cutting jig, because one part is simpler to print and keep, and the groove's end wall and the socket floor are the same zero (the straw's closed end).
- Judgement call: the grown-up cuts every straw the day before and no child cuts, although GUIDANCE §7.1 allows child-safe scissors for 9–12 with the adult present, because BUILDER rule 8 says "No cutting, sanding or blade use by anyone inside the session"; the prepared spec's 9–12 cutting and the 6–8 "extra straw cut in the session" are replaced by step 10 (choose two straws).
- Judgement call: the grown-up cuts with child-safe scissors, because ordinary scissors are not in HOME_KIT and child-safe scissors cut drinking straws.
- Judgement call: the hook was changed from the prepared premise ("short tubes high, long tubes low", which gave the answer) to "which tube squeals the highest note of them all?" with no wind today and one lid, so only the child's result resolves it.
- Judgement call: the octave becomes a 9–12 question in step 11 and the open-bottom test moves to Try this too (9–12, its safety lines repeated), because neither is needed for the story and the open straw is harder to sound; the model shows both (11.8 semitones; open straw 1 within 0.21 semitones of straw 8).
- Judgement call: straws 5 to 7 mm wide (straw ladder 3, 4, 5 = holder S, M, L) instead of the prepared "5 to 8 mm", because three variants one ladder step apart cannot hold an 8 mm straw; wide bubble-tea straws are left out and tape covers the in-between.
- Judgement call: paper straws are allowed beside plastic ones, because single-use plastic straws are no longer sold in many countries; the spare straw and the "soggy" help row cover paper going soft.
- Judgement call: the straws stand in one bar with their bottoms level (tops at different heights) rather than tops level like a pan flute, because the socket floor is the simplest seal and the zero; the child plays one straw at a time with the holder below the chin, and the shortest straw keeps the holder 7 cm from the lips.
- Judgement call (stage 2A): the sockets grip with three crush ribs on a bore 0.10 mm under the family's ladder hole, instead of the planned plain "location fit one ladder step below", because a whole 0.75 mm straw step below would squeeze the largest straw of the number up to 1.2 mm and crumple a thin straw, while ribs grip every straw of the 0.75 mm band (squeeze 0.40–0.70, play at most 0.35) and the straw's flat end on the floor does the sealing.
- Judgement call (stage 2A): a straw that will not go in calls for the next size up (S to M, M to L), not "the next size down" as stage 1 wrote, because a bigger letter is a bigger socket; spec section 6, the contract failure row and variants_note are corrected.
- Judgement call (stage 2A): the holder is 36 mm deep and 12.5 mm tall (planned about 26 × 14), because the 6 mm groove that lets the end wall stop a 7 mm straw, a digit-and-dot row and the sockets do not fit side by side in 26 mm; still light (33.7 g).
- Judgement call: day-before work (print, 2 min test fit, 1 min straw check, 5 min cutting) is disclosed on page 2 and not counted in the session sums (39 and 49 min), as in every built booklet.
- Judgement call (stage 2B): the one spare straw is cut the day before at mark 1, and any other broken straw is left out for that session, because nobody cuts in the session (an uncut spare could not replace a cut straw) and straw 1 gets the most mouth time (steps 5 to 8).
- Judgement call (stage 2B): the grown-up dents the straw with a thumbnail at its mark in the groove, lifts it out and cuts it in the hand, because the V groove holds the straw at or below the top face and no scissor blade can pass under it there (CAD straw_in_groove_centre_z 10.0 to 11.6 mm, top face 12.5 mm).
- Judgement call (stage 2B): the holder's place and way round (flat, groove towards the child, its wall on the left) is the grown-up's set-up line on page 3, repeated as an unnumbered set-up line above step 1 on page 7, so the build keeps steps 1 to 4 and the pause stays after step 7; Try it 2 is split into one-action steps 8 to 16 (planned 8 to 11) for BUILDER rule 14.
- Judgement call (stage 2B): the Next Pull shows Luca, already named on page 4, with his toy guitar, instead of an unnamed girl on the fourth floor, because every person in the comic is named by panel 8.
- Judgement call (stage 2B): the everyday tiles are bottle music, a recorder, wind chimes and a xylophone instead of pan pipes and organ pipes, because the glossary bans "pipe" for any straw or tube; each tile still says the shorter air or part gives the higher note.
- Judgement call (stage 2B): more than one child shares one holder and takes turns, each with their own straws, because the print notes print one holder per family and the holder never touches a mouth.

**Files that disagree:** none known. `design/JOURNEY.md` and `experiments/selection.json` are unchanged (difficulty 1, builds on MS-2).

- 2C fix (s2cfix-r5-AC-1, 2026-12-04): Needed gains a marker, one colour per child: the grown-up draws a stripe 2 cm from each straw's factory end the day before; it shows whose straws they are (never shared) and which end goes down. Paper straws: 9 more per child for each later day. Nice to have gains dish soap and a cloth (clean-up) and a pot, bag or envelope for each child (their own straws). Step numbers above follow the script (choose two = step 12, octave = step 16).
