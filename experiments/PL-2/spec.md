---
exp_id: PL-2
code: PL-2
title: "Telling Time with the Sun"
tier: core
week: 45
station: 36
next_station: 0
arc: 6
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
print_hours: 0.8
filament_grams: 23
mass_model: corrected
source_candidates: [CAND-363]
licence_provenance: redesign-from-concept
season_flag: outdoor-warm
status: prepared
---

# PL-2 — Telling Time with the Sun

Stage 1, build run 9 (worker s1-r9-PL-2, 2026-12-13). Replaces the prepared spec. Every gram, hour and length here is a model estimate: no CAD exists yet, nothing is bench-tested. PL-2 is the last Core station (36); its ending closes the year (STORY_BIBLE: Mira reads Best Wrong Guesses proudly, Teo says "Wait, guess first!", Pia removes parts first).

Pages: 14 (page ladder: adult 384.5 mm, instructions 651.8 mm)

*Seasonal: a sunny day between late April and late August, with sun on the spot from 11:00 to 15:30 by the clock. Default week 45, or any later sunny rest stop (weeks 46–52).*

## 1. Concept
**One sentence:** the Earth turns, so the Sun seems to cross the sky and a stick's shadow is shortest when the Sun is highest, at sun noon; in summer that comes around the middle of the day, often between half past twelve and half past two by the clock, depending on where you live, almost never at 12 o'clock.
**The one variable:** the clock time of the dot, every 30 minutes from 11:00 to 15:30 (ten dots). Stick, cap, paper and spot stay the same.
- **6–8:** the dots come nearer the stick, then go further away; the nearest dot is not the 12 o'clock one. True sentence: "The Earth turns, so the Sun seems to climb across the sky and then go down. When the Sun is highest, the shadow is shortest."
- **9–12:** the same, measured in mm with the printed scale strip; the shortest comes after 12:00 because summer clocks are an hour ahead, plus or minus some minutes for the town's place east or west in its time zone (4 minutes per degree of longitude) and the date.

**Judgement call (changed from the prepared spec and the selection record):** the prepared design was an equatorial dial with a latitude arc, wedge, hinge clip, two-faced plate and the EM-2 water compass: four set-up variables (latitude, north, tilt, face), water, and a reading that depended on three corrections at once. Stage 1 keeps one variable and one robust result: the time of the shortest shadow. The EM-2 compass reuse moves to page 14 Try this too (9–12: a phone compass app shows the shortest shadow points north), with no water. Selection record "reuses: finding north with the EM-2 compass" becomes optional; OP-1 (straight light, sharp shadow) stays the recall.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| reading | grown-up reads | reads alone |
| child's role | builds, guesses, dots the middle of the cap's shadow; the grown-up writes each time | the same, writes the times, measures each dot with the scale strip |
| prediction | clock-face card (12 / 1 / 2 o'clock); before each dot: nearer or further? | a time, with a reason |
| choice that changes what the child sees | chooses the spot in the sun and where on the paper the stand goes (step 2) | the same; Try this too: checks the shortest shadow's direction |
| why it works | contrast picture (high Sun, short shadow; low Sun, long shadow) + 2 sentences | CER in the Logbook: sun noon, summer time, longitude |
| show someone | shows the dotted paper and lets a person guess the shortest first, or tells them | the same |

## 3. Pedagogical devices used
- **POE** (guess the time of the shortest shadow → dot → explain); **5E** spine.
- **Productive failure:** Mira's 12 o'clock guess; the 12:00 dot is not the shortest ("It's broken! The sun is late!"). Modelled (`cad/oracle.json`, H 135 mm, five countries US, IT, FR, ES, DE): sun noon is 12:25–14:44 by the summer clock; the 12:00 dot is read as shortest in at most 1.1 % of homes (US, east edge of a zone). The recovery is an explanation, not a fix (Ines: "Which one is wrong, the dots or the clock?").
- **Nearer / further before each dot (6–8):** a running prediction, one gesture per dot.
- **Finale ritual:** the whole map, Best Wrong Guesses read proudly (STORY_BIBLE §3).
- **Re-rated difficulty:** stays 2. The prepared spec's latitude and compass set-up are removed; the added method (dots every 30 minutes over four and a half hours, mm with a printed scale) is met earlier (timed readings, ruler widths in PL-1).

## 4. Builds on
- **OP-1** (light travels in straight lines, so a stick casts a sharp shadow): recall on page 5.
- **EM-2** (finding north): page 14 Try this too, phone compass app only (no water bowl).
- Next Core: none. PL-2 is station 36, the last Core station; `next_station` = 0 (`tools/ids.py`). The Next Pull sends the reader back to the side-quests.

## 5. Episode premise
See `content/PL-2/premise.md`. **Story need:** the roof's old noon line. Rosa's watch said ten past one when the chimney pot's shadow touched it, so she wants to paint it over. Only the child's result (the shortest shadow comes after 12:00 by the summer clock, not at 12) shows the line is right: it marks sun noon, not clock noon. Resolved on page 12. Without the experiment nobody can say whether the line or the watch is wrong. Setups: noon line and ten past one (page 4), the kitchen clock moved in March (page 5, no reason given).

## 6. Predicted result, failure modes and recoveries
- **Expected (model, `experiments/PL-2/expected.md` and `cad/oracle.json`, rerun at H 135 mm with ten dots 11:00–15:30):** 2000 simulated homes per country (US, IT, FR, ES, DE; about 37–54 N; late April to late August). Sun noon by the summer clock: US 12:25–13:58, IT 12:42–13:38, DE 12:56–13:43, FR 13:24–14:26, ES 13:43–14:44. The child's shortest dot falls between 12:30 and 15:00 in almost every home (12:00 at most 1.1 %, US; 15:30 at most 0.1 %, ES), so the window brackets sun noon everywhere. The 12:00 dot is longer than the shortest by 2.9–61.8 mm (p05–p95 over all five; min 1.4 mm at the east edge of a zone, where the "two dots look the same" row applies). Effect sizes are modelled, not bench-tested.
- **Planned failure, modelled (LESSONS 58):** Mira's "12 o'clock" is wrong in about 99 % of homes or more in every country, even with the child's reading noise (2 mm, 2 min); the story pattern holds over the whole range.
- **Booklet text (page 10, grown-up; script.md):** "In summer the shadow is shortest around the middle of the day, often between half past twelve and half past two by the clock, depending on where you live. It is almost never the 12:00 dot. Near the east edge of a time zone the 12:00 and 12:30 dots can look the same: ring both. Near the west edge the shortest can be the 15:00 dot." Then the 12:00 excess and dot lengths from `{{oracle:…}}` (union over five countries). Model estimates, not bench-tested.
- **Every edition:** no number or answer on any page is for one country only; the oracle's union holds for all five editions. A new country is checked with `model.py` before its edition (Needs a human for the l10n run).

| symptom | cause | recovery (help row) |
|---|---|---|
| the stick leans or wobbles | not pushed down; thin skewer | push it all the way down; still loose: the grown-up swaps in a new 3 to 4 mm skewer, cut and blunted the same way (decision 3, round 1: no tape fix) |
| the cap falls off | thin skewer | push it all the way down; still loose: the grown-up swaps in a new 3 to 4 mm skewer, cut and blunted the same way |
| the shadow falls off the paper | stand too far from the sunny edge | move the stand nearer the sunny edge, draw round its foot again |
| the stand moved between dots | knocked, wind | put it back inside the line drawn round its foot; dot again at the next time |
| a cloud at dot time | weather | wait for the sun, then dot; write the real time beside the dot |
| two dots look the same | near sun noon the length barely changes (designed) | ring both; the shortest is between them |
| the shortest is not the 12:00 dot: "it's broken" (designed productive failure) | summer time and longitude | nothing to fix; Ines's question on page 3 and page 11; the reason only in the Story Return |
| a part cracks or the skewer splits | wear | stop; put the parts away; a new part is printed before the next session |

## 7. Time
- **Print:** about 0.8 h, about 23 g, 1 plate (model estimates, `cad/check_mesh.json`, stage 2A as built). Light tier (≤ 72 g, ≤ 3.6 h).
- A1 mini: native fit (longest part, the scale strip, 168 mm printed flat; `tools/cad_check.py`).
- **Adult prep:** 10 min (cut the skewer 2, test fit 3, choose the spot and tape the paper 5).
- **Session:** set-up 6–8 15 min / 9–12 20 min, ten 2-minute visits (20 min), compare 6–8 10 min / 9–12 20 min: 6–8 45 min, 9–12 60 min in all (page 2 Plan and Times; orchestrator decision 1, round 1: the 6–8 session within the 45-min cap; the 6–8 child sets up with fewer jobs, the grown-up writes the times), spread over four and a half hours. **Clean-up:** 3 min.

## 8. Bill of materials
**Printed** (planned grams, model estimates):

| name | function | rough size (mm) | grams |
|---|---|---|---|
| stand | round flat foot with a central socket boss and a three-finger collet for 3–4 mm skewers; the skewer rests on a floor 3.5 mm above the paper; taped to the paper across the foot edge | Ø 52 × 26 | 7.7 |
| cap | flat round disc with a three-finger collet for the stick's top: covers the cut end, casts a round 30 mm shadow whose middle is dotted | Ø 30 × 14 | 2.3 |
| scale strip | notch at one end fits round the socket boss so it reads from the middle of the stick; ticks every 5 mm from 15 to 165, numbers every 10 mm from 20 to 160 (cut 0.6 mm); a straight groove and a square end to check the stick is upright | 168 × 30 × 3 | 13.3 |
| | | total (1 plate, about 0.8 h) | 23.3 |

No part under 30 mm. No supports (cap printed disc down; marks cut 0.6 mm into the strip's top face). PLA softens around 55–60 °C: fine for an afternoon of sun; never left in a hot car or in the sun for days. No shrink pass needed (light tier).

**Home kit (HOME_KIT names; home kit first, HUMAN_DIRECTIVES 31: standard items by what they are and their size):**
- Needed: wooden skewers (adult-cut): 1, 3 to 4 mm thick, at least 13 cm long, cut to 13 cm and point snipped off by the grown-up · strong kitchen scissors (kitchen scissors strong enough to cut a wooden skewer): 1 (grown-up only, to cut the skewer; not a HOME_KIT name: a standard item owned in most homes, cost 0, assumed owned; fixer fix-r9-PL-2-cc asks the orchestrator to raise a QUESTIONS.md item to add 'kitchen scissors (adult only)' to GUIDANCE §5.4) · paper: 1 A4 or Letter sheet · tape: about 10 short pieces (4 for the paper, 2 across the stand's foot, spares) · pencils: 1 · a clock or timer: shows the time (a phone clock is fine) · and a sunny day between late April and late August, with sun on the spot from 11:00 to 15:30.
- Nice to have (Try this too consumables: paper: 1 more sheet; tape: about 6 more pieces, for another sunny day): pencils (coloured, or say it) · journey map (circle 36) · markers (map and page 14) · yoghurt pots (keep the parts) · a smartphone with torch and camera (9–12 Try this too: a compass app).
- **Skewer fit (orchestrator decision 3, round 1):** the stand and cap collets (bore 2.95, three fingers) take 3–4 mm skewers; page 2 Needed says 3 to 4 mm, and the grown-up checks the pack. A skewer that is loose at the test fit, or under 3 mm, is replaced by a new 3–4 mm one, cut and blunted the same way; no tape fix is printed (it is untested). Cutter: strong kitchen scissors (grown-up only), owned in most homes, cost 0; no secateurs. **Needs a human:** bench test of the collets with 3 and 4 mm skewers.
- **No outdoor spot (orchestrator decision 2, round 1):** page 3 Choose the spot: "No outdoor spot? A park with a grown-up, or a window spot only if a sunny patch covers the whole sheet from 11:00 to 15:30 (check it the day before); otherwise choose another day." Every sun, heat and Stop line applies word for word; no new safety rule.
- **Size of the sheet:** as built (H 135 mm), model dots 30–208 mm from the stick over the five countries (`cad/oracle.json`); the shortest dot is at most 133 mm, always on the 165 mm strip; an 11:00 or 15:30 dot past 185 mm in 0–2.6 % of homes (ES, FR) is covered by the "off" and "more than 165" rows. The stand near the sunny long edge of an A4 sheet leaves about 150 mm to the far edge and 148 mm to each side. Not measured on real paper (Needs a human, with the first print: one sunny trial).

**Top-up:** none (ledger stays at EUR 32.70 of 40, `release/topup_ledger.csv`). No `experiments/PL-2/topups.csv`.

## 9. Safety notes
GUIDANCE §7.1, word for word: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person." and "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
GUIDANCE §7.3 lines applied: test objects ≥ 30 mm, check before every session, younger children in the house, who does what, stop condition, story-world hazards, clean-up and disposal. No water, so no spills line.
- **Sun (orchestrator's limit, not GUIDANCE; GUIDANCE §7 has no sun rule; wording as OP-3):** "Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper." Repeated on pages 7, 8, 9 and 14 (12a).
- **Heat (orchestrator's limit, not GUIDANCE):** sun hat, drink water, wait in the shade between the dots; keep visits short on a very hot day.
- **Skewer (GUIDANCE §7.1 sharp tools):** the grown-up cuts it and snips the point off; both ends blunt; the cap covers the top. "The cap stays on the top of the stick. Bend down beside the stick, never over it." (orchestrator's limit, not GUIDANCE: eye height of an upright stick), repeated on pages 7 and 9.
- **Story-world height (GUIDANCE §7.3):** the roof terrace is in the story only: "never a roof edge, a balcony ledge or a window sill"; "on a roof or balcony, only with a grown-up and away from the railing".
- **Pressure and load (LESSONS 54):** no part holds pressure or load; the stop line names the stand, the cap and the skewer.
- No water, magnets, batteries, heat sources, chemicals or launched parts. Three session lines (supervision, inspect, bin broken bits): in `contract.required_lines`.

## 10. Curriculum fit
Indicazioni Nazionali: science — the Earth's rotation, the apparent motion of the Sun, shadows; geography — orientation, time zones; mathematics — measuring lengths, reading times. NGSS: 5-ESS1-2 (patterns of daily changes in shadows), 1-ESS1-1; practices: planning and carrying out investigations, analysing data.

## 11. Licence provenance
CAND-363: Jamsaibua, Lakham and Henngam, "From paper model to 3D-printed equatorial, horizontal and polar sundials in a school astronomy club" (K-12 Astronomy Education Conference in Asia 2025; https://indico.narit.or.th/event/221/contributions/674), licence not stated; Canon Science Lab kids page (https://global.canon/ja/technology/kids/experiment/e_07_02_sample.html), ©. Cited by URL only. **Redesign from concept:** no geometry, text or images copied. The shadow stick (gnomon) and sun noon are public astronomy.

## 12. The answer and the story need
- **Answer:** the shadow is shortest around the middle of the day, often between half past twelve and half past two by the clock in summer, depending on where you live, almost never at 12 o'clock: that is sun noon, when the Sun is highest. Tokens and mechanism tokens: `contract.json`. Part and card names are neutral (stand, cap, scale strip; clock-face cards A, B, C).
- **Guesses:** Mira 12 o'clock (wrong: "twelve is the middle of the day"), Teo 2 o'clock (wrong: "the tiles feel hottest at two"), Pia 1 o'clock (right, surface reason: "we eat lunch at one"). No guess states the mechanism.
- **Story need:** page 12, the old noon line is kept because the child's shortest dot came after 12:00, as the line does: it marks sun noon.
- **Page 14 sundial tile (6–8, script.md):** "A sundial on an old wall tells sun time. In summer, sun time is behind clock time. In some places the gap is under an hour. In others, the gap is over two hours." (oracle: 25 min to 2 h 44 min.)
- **Recall:** "Light goes in straight lines, so the stick blocks it and leaves a sharp shadow." (page 5).

## 13. Measurement procedure and expected values
- Start reference: the middle of the stick (the scale strip's notch fits round the socket boss). End reference: the dot at the middle of the cap's round shadow. Tool: the printed scale strip (mm). The child dots and reads; the grown-up keeps time, calls "Dot time!" and writes the time (6–8). 9–12 writes the length in mm and the time in the table.
- Expected numbers in the booklet: `contract.measurements` (skewer 13 cm, first dot 11:00, every 30 minutes, last 15:30; 12:00 excess and dot lengths in `cad/oracle.json`). Stage 2A as built: H = 135 mm (cap disc middle above the paper; 130–140 with the cut tolerance); `model.py` set to 135 and rerun at 2C.
- Science statements: `contract.science_statements`. Model checks: `contract.model_checks` (all ok).

## 14. Page plan and measured fit
Page plan: `contract.page_plan`; no pointer back to an earlier page. Measured with `tools/page_skeleton.py` (draft: `scratch/PL-2/s1-r9-PL-2/skel.md`):

| page | used mm of 267 | free mm | free % | fits | 10 % target | lesson 90 (≤ 245.6 mm) |
|---|---|---|---|---|---|---|
| 2 | 220.7 | 46.3 | 17.3 | yes | met | met |
| 3 | 163.8 | 103.2 | 38.7 | yes | met | met |
| 7 | 200.4 | 66.6 | 25.0 | yes | met | — |
| 8 | 170.8 | 96.2 | 36.0 | yes | met | — |
| 9 | 142.2 | 124.8 | 46.7 | yes | met | — |
| 10 | 138.4 | 128.6 | 48.2 | yes | met | — |

SKELETON OK. Page ladder: DECIDED 14 pages. Page 2 has the least free height of the adult pages (46.3 mm) and page 7 of the instruction pages (66.6 mm); translations run 10–30 % longer, so these overflow first.

## 15. What depends on what
`contract.depends_on`: cap middle height H = 135 mm (skewer 13 cm, socket floor 3.5 mm, cap disc 3 mm; model, page 2, page 10), stand and cap collets (3–4 mm skewers, a loose or thin one replaced; page 2, page 7), scale strip ticks to 165 mm, numbers to 160, boss notch (pages 8–10), stand foot 52 mm taped on the sunny side (page 7).

## 16. Needs a human
- Bench test of the stand and cap collets with 3 and 4 mm skewers (decision 3, round 1: no tape fallback is printed; a loose or under-3 mm skewer is replaced; grown-up checks at the page 2 test fit and the page 7 rows).
- One sunny trial: dots stay on one A4 sheet; the 12:00 dot is visibly longer than the shortest.
- l10n: per-country numbers (US, IT, FR, ES, DE) at H 135 are in `cad/oracle.json` (model estimates). Decided (orchestrator, 2C): dots 11:00–15:30 so the shortest falls inside the window in all five (Spain and western France: sun noon 13:24–14:44, shortest often 14:00 or 14:30); wording "between half past twelve and half past two, depending on where you live", never "about one o'clock".
