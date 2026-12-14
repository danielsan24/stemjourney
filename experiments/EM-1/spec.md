---
exp_id: EM-1
code: EM-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Invisible Pull Maze"
tier: core
week: 26
arc: 4
row: R05
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.8
filament_grams: 89
mass_model: corrected
mass_at_risk: true
source_candidates: [CAND-322]
licence_provenance: redesign-from-concept
status: spec
---

# EM-1 — The Invisible Pull Maze

## 1. Concept
A magnet pulls on steel through card and plastic without touching it, but the pull gets weaker very quickly as the gap grows.
- **6–8:** the magnet can pull the steel runner through the card, but if the gap gets a little bigger, the pull lets go.
- **9–12:** magnetic force acts across a gap and through non-magnetic materials; it falls off steeply with distance, so a few extra millimetres can drop it below what is needed to drag the runner. Only some metals (iron and steel) are pulled.

Science note (judge M): targets "magnets pull all metals" (the gold-coloured 10 cent coin and the foil are not pulled) and "magnets only work by touching" (the pull crosses the card and the gap).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | sets the card walls, steers the runner through the maze with the wand under the card; finds which stacks the runner can cross | designs the maze route; measures the largest gap the pull works across using stacked spacer tiles; sorts the sealed sample capsules by test |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steer through the maze; try 1, 2 and 4 tiles; sort the 4 sealed sample capsules into "pulled / not pulled" | maze + a gap test: add card squares to a stack until the runner stops following, measure the stack (ruler), three tries; sort the capsules and explain why the copper-coloured coin is pulled and the foil ball is not |
| 6–8 choice (changes the outcome) | chooses which capsule to try first and where the stacks go; predicts "pulled / not pulled" before each | designs their own maze route and chooses where the stacks go |
| show someone | asks someone to guess which capsules are pulled, then shows them | explains to someone why the copper-coloured coin is pulled |
| prediction form | tick a guess for each stack: will the runner cross it? | sentence + number: "The runner will let go at a stack of __ mm, because…" |
| why-it-works | contrast picture (thin gap: runner follows; tall stack: runner stays) + ≤ 2 sentences | Claim–Evidence–Reasoning with their gap table |

## 3. Pedagogical devices used
- **POE:** guess which stacks the runner can cross → try → explain. Introduced MS-1.
- **5E:** episode spine.
- **CER (9–12):** Why It Works with the gap table.
- **Productive failure:** Pia chooses the shiniest capsule ("C", the gold-coloured 10 cent coin) as her first runner; the magnet does not pull it at all, so it never moves. The children must test every capsule with the wand and swap in runner R, which holds a copper-coloured 1, 2 or 5 cent coin. Introduced MS-1.
- **Dialogic prompts:** "What do you notice when the runner reaches the stack?", "What is between the magnet and the runner?", "How could we measure where the pull gives up?"
- **Guided-discovery fading:** maze assembly pictured; the gap test plan is open for 9–12.
- **Snail-lengths / estimate then measure:** estimate how many tiles before measuring. Removed at stage 1 (§16).

## 4. Builds on
- **Earlier episodes:** MS-1 (measure and compare; balance and weighing; fair test). Entry to magnetism (row R05). The magnet wand built here is reused in EM-2.
- **Prerequisites for an optional entry:** not optional. Families who start here need nothing earlier.

## 5. Episode premise
Signora Rosa's rota holds on the bin-store door with a magnet, right through card, but drops when the card is pulled away. The children build a maze where a runner with a steel coin sealed inside is steered by an invisible pull from underneath, including across stacks of tiles. Fifth episode of Arc 4 (magnetism enters the year here). Full premise: `content/EM-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model estimate, `experiments/EM-1/model.py`, not bench-tested):** the wand (Ø 25 × 5 mm N42 disc behind a 1.0 mm skin) drags runner R (2 cent coin, copper-plated steel) across the card in every simulated home: downward pull about 0.95 N (0.74–1.17 N) against the runner's weight 0.068 N. The runner follows while the gap from the magnet face to the coin is below about 17 mm (14.6–19.5 mm over every assumption range); that is a stack of about 14 mm (11.1–16.2 mm) under the runner. With 6.0 mm tiles: 1 tile follows (clear in 97.7 % of homes, marginal 2.4 %, never the opposite), 4 tiles stays (clear in 100 %), 2 tiles is at the edge (follows in 85 % of homes, by a margin the child may not see): the booklet never says what 2 tiles does. Steel (P, R) is pulled; C (Nordic-gold 10 cent), F (foil) and K (cork) are not.
- **Designed expected failure (productive failure):** Pia's first runner is capsule C (the shiny 10 cent coin): pull 0 N, it never moves (model: clear in every home). Try-it-first: step 5 says "Try it: put the shiny capsule C on the card. Steer it with the wand from below. Does it follow?" before the comic shows Pia's failure (page 11). The recovery is in the If-it-doesn't-work box ("A capsule never follows? Try every capsule.") and the Story Return, not in the step text.
- **Household items that set the result:** the card thickness (1–2 mm, assumed, not measured) moves the stack where the runner lets go by 1 mm (model `card` low/high: 14.4 / 13.4 mm) and does not change any of the three stack results. The coin: 1, 2 and 5 cent coins are all copper-plated steel; a steel washer is tested on the magnet before sealing (it must jump to it). Not measured.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| a capsule never follows (designed) | capsule C, F or K is not steel | try every capsule; use one that follows (R) as the runner |
| runner follows, then stops at a wall | the card walls' feet curl up and catch it | tape the feet flat along their whole length |
| runner sticks, then jumps | the card sags, so the gap changes | add a second card layer, resting on the rim |
| wand drags the card along | wand pressed up too hard | hold the wand lightly, flat under the card |
| stack answers change each time | wand held at an angle or off the card | keep the wand flat and touching the card; three tries |
| a capsule or the wand cracks or opens | a thin wall broke | stop, put everything away; a grown-up prints a new one before the next session (never during it) |

No fit variants: the card rests on the rim and every pocket is closed by the printer at the print pause.

## 7. Time
- **Printing:** about 2.8 h, 89 g (model estimates, `cad/check_mesh.json`, no slicer): rim frame 21.7 g; 4 tiles 28 g; wand 12.1 g; 5 capsules 28.8 g. 2 plates on the 220 mm bed (plate 1: rim frame, wand and capsules, one pause at 6.2 mm; plate 2: tiles); 3 on the A1 mini (pause on plates 2 and 3).
- **Print tier:** medium, 88.9 g / 2.79 h (model estimates, `cad/check_mesh.json`, stage 2A; settings line in `cad/print_notes.md`).
- Shrink pass: 108.3 g first draft → no card lip, 14 mm wide legs, 6 mm rim (97.1 g) → capsule pockets sized per content with 45° cones under a ≤ 20 mm roof (91.1 g) → tile tops and walls 1.2 mm (88.9 g). Tiles stay 60 mm (card squares) and capsules Ø 36 (small-parts rule).
- **Adult prep:** sealing at the print pause 5 min; test fit 2 min; card 10 min (the day before); set-up 5 min; clean-up 3 min.
- **Family session:** 6–8: 40 min; 9–12: 50 min. Sum with set-up and clean-up: 48 min (6–8, cap 45 for the session itself: the session is 40) and 58 min (9–12, cap 60).
- A1 mini: native fit (`tools/cad_check.py`: rim frame 146 mm with a 5 mm brim fits; 3 plates on 180 mm, 2 on 220 mm). HUMAN_DIRECTIVES 15.
- Pages: 14 (page ladder: adult 412.3 mm, instructions 575.7 mm)

## 8. Bill of materials
Judgement call (s3-r7-EM-1, stage 3): the grown-up's knife is named a craft blade, and the home kit row now lists the scissors and blade and the washer size, so spec, contract and booklet name the same items.

**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| rim frame | square frame; the 140 × 140 mm card lies on the 6 mm rim (3 mm overlap each side), taped at two corners; 4 hollow legs 25 mm high so the wand slides under | 146 × 146 × 28 (open frame, 6 mm rim) | PLA | — |
| tile (×4) | open-bottom shell, 6.0 mm tall; stacked loose by the child: 1, then 2, then 4 tiles; the runner sits on top | 60 × 60 × 6 | PLA | — |
| wand | 16 mm handle, Ø 32 mm head, 120 mm long, three dots on the magnet face ("this face to the card"); pocket for the Ø 25 × 5 mm magnet with a 1.0 mm skin under it; closed by the printer at the print pause | 120 × 32 × 10.5 | PLA | pocket Ø 25.3 (+0.15 location fit, +0.15 compensation) |
| capsule (×5) | Ø 36 sealed capsule, raised letter R, P, C, F or K on top; pocket 5.2 mm high above a 1.0 mm floor (Ø 22 for R and C, Ø 25.6 for F and K, Ø 33 for P), closed at the same print pause (6.2 mm) as the wand | Ø 36 × 9.7 to 15.8 | PLA | — |

Judgement call: only 4 tiles are printed; the child adds tiles to one stack (1, then 2, then 4) instead of three ready-taped stacks (7 tiles), because that saves 12 g and the test is the same. All parts print flat, no supports. No words on printed parts: letters only.

**Home kit:** card/cardboard (two 140 × 140 mm squares (one spare), six 20 × 80 mm strips, six 60 × 60 mm squares; cut by the grown-up); scissors (grown-up only: card and card pad); tape; coins (a 1, 2 or 5 cent coin, or a steel washer at most 21 mm wide and 5 mm thick, and a 10 cent coin); paper clips (one, ≤ 32 mm); aluminium foil (pressed into a flat disc ≤ 24 mm across, ≤ 5 mm thick); card pad (17 mm card squares taped into a stack ≤ 5 mm thick, cut by the grown-up); a ruler (9–12 only: measure the stack); Nice to have: pencils, journey map, markers, yoghurt pots. White glue is no longer needed (the print pause seals the pockets).

- Shrink pass (§8, medium print, model estimates): 108.3 g first draft → no card lip, 14 mm wide legs, 6 mm rim (97.1 g) → capsule pockets sized per content (91.1 g) → tile tops and walls 1.2 mm (88.9 g, medium tier).

**Top-up:** 1 disc magnet, neodymium N42, Ø 25 × 5 mm, 3.02 EUR (the year's single magnet, reused in EM-2 and EM+1 to EM+3). Within the yearly Core top-up cap of 40 EUR (HUMAN_DIRECTIVES 28). `experiments/EM-1/topups.csv` unchanged; page 2 names the cost (about 3.02 EUR).
Judgement call (fix-r7-EM-1-r2): the craft blade is not a HOME_KIT item and tools/precheck.py treats a knife as outside the kit, so the blade is gone: capsule K holds a card pad (17 mm card squares taped into a stack ≤ 5 mm thick, non-magnetic like the cork it replaces) cut with the grown-up's scissors; card and scissors are HOME_KIT. The letter K is kept (CAD unchanged; 17 mm squares, diagonal 24 mm, fit the Ø 25.6 pocket).

## 9. Safety notes (feeds the Grown-up check)
Rules applied, word for word from `design/GUIDANCE.md`:
- §7.1 Magnets: "at most one magnet per build; it is either at least 25 mm in one dimension (large enough not to be swallowed, so it may be handled loose) or fully glued inside a printed cavity. Even when one session uses more than one build, never more than one loose magnet is out at a time". Here: one Ø 25 mm magnet, also sealed inside the wand by the printer at the pause. "Children never handle the magnet loose" is stricter (orchestrator's limit, not GUIDANCE) and is met.
- §7.1 Small parts and tools: "any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present)". The coins, the paper clip, the foil disc and the card pad are trapped inside 36 mm capsules; the grown-up cuts the card and the cork.
- §7.1 Batteries: "none. No button or coin cells anywhere." This episode has no electrical part at all; the orchestrator's prompt line ("only low-voltage cells the brief allows, never mains") is stricter than needed here and differs from GUIDANCE, which allows no cells: GUIDANCE applies (no cells).
- §7.1 Printing: "Printing is a grown-up job. Print in a ventilated room; children stay away from the running printer."
- §7.3 lines: check before every session, younger children in the house, who does what, stop condition, story-world hazards, clean-up: all on page 3 (skeleton draft).
- Spec safety (not GUIDANCE words, kept): keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant; pinch against steel.
- Safety table:

| item | smallest dimension class | hazards |
|---|---|---|
| rim frame, tiles, wand, capsules | ≥ 30 mm (smallest: capsule Ø 36) | none moving; inspect capsule tops and the wand tip |
| magnet | ≥ 25 mm and captive in the wand | pinch against steel; phones, cards, implants |
| coins, paper clip, foil, cork | captive in capsules, adult-only loose | small parts |
| card | — | adult cuts |

No liquids, heat, pressure, batteries or launched parts. Session lines: supervision, inspection, bin broken bits (page 3, contract).
- **Clean-up:** count the five capsules back into the box; keep the wand (reused in EM-2) away from phones; card to recycling.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — explore magnetic attraction, classify materials by properties; mathematics — measure lengths, read data.
- **NGSS (K–6 practices):** asking questions; planning and carrying out investigations; analysing data. Content: 3-PS2-3 (cause-and-effect of magnetic interactions between objects not in contact) and 3-PS2-4 (design problem using magnets).

## 11. Licence provenance
- Source candidate CAND-322: Apex Magnets "DIY magnetic maze game" (https://www.apexmagnets.com/news-how-tos/diy-magnetic-maze-game/) and Little Bins for Little Hands "Magnet maze" (https://littlebinsforlittlehands.com/magnet-maze/). Licence: not stated.
- **Redesign from concept: no geometry, text or images copied.** The rim frame, tiles, sealed wand and sealed capsules are original designs. Top-up price read on the vendor page (logged in `research/workers/url_ledger.part-prep-p2.csv`); the vendor name appears only in the top-up file as a source.

## 12. The answer and the story need
- **The answer:** runner R follows the wand across the card and across 1 tile, never across 4 tiles: a few millimetres more gap make the pull too weak (it lets go at a stack of about 10 to 17 mm, model estimate). Capsules P and R are pulled; C, F and K are not.
- **Give-away list (before page 11):** "gets weak fast", "4 tiles … stays / never", "1 tile … every time", "10 cent … not pulled / not steel", "capsule C never moves", "lets go at 1x mm", "only iron / steel" (`contract.answer.tokens`). Mechanism (banned before page 11, never in a guess reason): "weaker the further", "falls off", "magnetic field", "only pulls steel", "copper-plated", "not steel". Part names are neutral: letters R, P, C, F, K; "tile"; numbers of tiles are the variable, not the result.
- **Story need:** Signora Rosa's rota, held on the steel bin-store door by one magnet, keeps falling since she put it in a thick card holder. Only the child's stack result says the extra thickness is what breaks the pull; she hangs the thin sheet alone (page 12) and it holds. Without the test, the children could not tell her which to change (Teo's guess says any thickness works).
- **Guesses (page 6), question: "Which stacks can the runner cross: 1 tile, 2 tiles, 4 tiles?"**
  - Teo: "My guess: all three. Magnets are super strong." (wrong; surface reason)
  - Mira: "My guess: 1 and 2 tiles. Up to 20 mm. The tiles are thin." 9–12 card: "up to 20 mm". (wrong; she starts to rub it out on page 12, Pia asks what it taught her, she keeps it)
  - Pia: "My guess: only 1 tile. The tall stack wobbles." (right in most homes; surface reason, not the mechanism). Judgement call: Pia's guess counts as right for 1 and 4 tiles; the 2-tile result is the child's own (85 % of homes follow), and page 12 never says what 2 tiles did, because a fixed claim would be false in some homes.
- **Recall sentence (one, page 3, adult; fix-r7-EM-1-r2: the child text has no back-reference, judge E):** Adult link-back (page 3): "When we weighed things, how did we make it fair?"
- **Next Pull:** towards DY-3 (station 22): "What if a rubber band could make something roll all by itself?"

## 13. Measurement procedure and expected values
| what | start reference | end reference | tool | who holds | who reads | said or written |
|---|---|---|---|---|---|---|
| pulled? (steps 5–8) | capsule on the card | does it follow the wand across? | eyes | child holds the wand | child | tick yes / no |
| stack crossed? (steps 10–11) | runner on top of 1, 2, 4 tiles | follows across the 60 mm top? | eyes | child | child | tick, three tries |
| 9–12 stack where it lets go (step 12) | card surface | top of the stack (tiles + 60 mm card squares) | ruler | child | child | mm, three tries, the middle |

**Expected values (page 3 only, as ranges; `contract.measurements`):** the runner lets go at a stack of about 10 to 17 mm (model nominal 13.9, p05–p95 11.1–16.2); 1 tile always crossed, 4 tiles never; 2 tiles either way. Effect sizes modelled, not bench-tested (`experiments/EM-1/expected.md`).
- Effects the booklet relies on: "1 tile follows" clear (97.7 % of homes clear, 2.4 % marginal, 0 % not visible); "4 tiles stays" clear (100 %); the capsule sort clear (0 N against 0.95 N). The 2-tile stack is not relied on.
- Planned failure (capsule C) modelled the same way: 0 N pull, never follows, in every home; the story pattern (Pia's shiny pick fails, R works) holds over every assumption range.

## 14. Page plan (14 pages; `tools/booklet_format.py EM-1`)
| page | blocks in reading order (required unless marked) |
|---|---|
| 1 | title; cover: the maze on the rim frame, runner on the card, wand below (no stack result); Explorer's Question; facts |
| 2 | who's who; part tiles (rim frame, tile ×4, wand, capsule ×5); Needed; Nice to have; Grown-up check: plan (essential up to page 13, pause after step 8), times; printing (grown-up job, `dist/print/EM-1/`, 2 plates, 180 mm folder); clear the prints; seal at the print pause (test the coin first; children never handle magnet, coins or clip loose) |
| 3 | Grown-up check, continued: test fit + reprint_before_next; the card (you cut); set-up; supervision; you do / child does; the magnet; inspect; stop if; under-3s; story hazards; what to expect; clean-up, keep the parts; Ask, don't tell, link back |
| 4–6 | comic part 1, panels 1–12: the rota falls, the thick holder, the magnet box; names by panel 8; the steel door; Ines's question; Prediction Moment; Guess first! box |
| 7 | Build it: safety line (in full); overview; steps 1–4; check |
| 8 | Try it 1: safety line; steps 5 (Try it: capsule C) to 8; capsule table with guess row; If it doesn't work (all rows) |
| 9 | Try it 2: safety line; steps 9 (guess first, in the table) to 12; fair test; stack table with guess row |
| 10 | What did you find?; rota question; 9–12 Logbook (CER, heights); what to expect upside down |
| 11–12 | comic part 2, panels 13–20: capsule C stays, the sort, R runs, 4 tiles stays; Mira's rub-out beat; recall; the thin sheet holds; Next Pull |
| 13 | Congratulations, mark circle 21, trail to 22; the science of the pull (contrast picture, 2 sentences); Try this too (the 6–8 choice: build a new maze route and place the stacks; its safety line in full); Show someone |
| 14 | magnets in everyday life (4 tiles); PAGE12_ROTATION row 26: maze, type M |

No page sends the reader back: the magnet / capsule safety line is printed in full on pages 7, 8, 9 and 13; each guess row is in the table it is checked against.

**Measured fit** (`tools/page_skeleton.py`, draft `scratch/EM-1/s1-r7-EM-1/skel.md`, every required and safety line at full type size):

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 210.9 | 56.1 | 21.0 | yes | met |
| 3 | 201.4 | 65.6 | 24.6 | yes | met |
| 7 | 123.9 | 143.1 | 53.6 | yes | met |
| 8 | 181.3 | 85.7 | 32.1 | yes | met |
| 9 | 124.4 | 142.6 | 53.4 | yes | met |
| 10 | 146.1 | 120.9 | 45.3 | yes | met |

SKELETON OK. Translations run 10–30 % longer: page 3 (65.6 mm free) and page 2 (56.1 mm) are the first to overflow in an edition. The ladder's first measurement (page 2 274.2 mm) was fixed by moving the test-fit and card blocks over the page break, no word changed; the ladder then decided 14 pages (1 penalty point).

## 15. What depends on what
| quantity | used in |
|---|---|
| wand skin 1.0 mm, capsule floor 1.0 mm, tile 6.0 mm | model.py (gap), page 3 and 10 expect (10 to 17 mm), 1 / 2 / 4 tile results |
| magnet Ø 25 × 5 N42 | model.py, wand pocket, Needed row, top-up |
| rim frame legs 25 mm, card 140 mm on a 146 mm rim (134 mm opening, tape at two corners) | test fit (wand passes under), steps 1–2 |
| capsule pockets 5.2 mm high (Ø 22 / 25.6 / 33), one pause at 6.2 mm for wand and capsules | page 2 sealing job; clip ≤ 32, foil disc ≤ 24 × 5, cork ≤ 25 × 5 mm |
| tile top 60 × 60 mm | 9–12 card squares 60 × 60 mm; steps 10–12 |

## 16. Changes from the prepared spec, and judgement calls
- **Bridges → stacks of 6 mm tiles (1, 2, 4).** The model puts the reach at a gap of 14.6–19.5 mm: the prepared 2/4/6 mm bridges (largest gap 9.5 mm) would all be crossed, and the story's "tallest bridge stops" would fail in every home. 4 tiles (27.5 mm gap) stays in 100 % of homes; 1 tile (9.5 mm) follows in all. The runner is set on top by the child (no ramps).
- **Sealing at the print pause, no glue, no lids.** Magnet and the four sample objects plus the runner coin are closed in by the printer (as AC-3's heavy bob): a glued PLA lid that opens frees a coin. White glue leaves the Needed row.
- **Four sample capsules (P, C, F, K) instead of five:** the bottle-cap disc (B) duplicated the cork (both non-metal); dropped, saving 3.8 g and one sealing job.
- **"Snail-lengths" device removed** (not needed; its wording "adventure 1" is a banned back-reference).
- **Story need sharpened:** the rota falls because of a thick holder; the child's result decides "thin sheet".
- Judgement call: only 4 tiles printed; the child adds tiles to one stack, because it saves 12 g and the test is the same.
- Judgement call: Pia's guess is right for 1 and 4 tiles; the 2-tile result is left to each home, because the model shows it either way (85 % follow).
- Judgement call: the 10 % free target is met on every measured page, so no optional block was dropped.
- Orchestrator prompt line against GUIDANCE: "for anything electrical: only low-voltage cells the brief allows" differs from GUIDANCE §7.1 ("Batteries: none. No button or coin cells anywhere."); GUIDANCE applies; this episode has nothing electrical. "Children never handle the magnet bare" is stricter than GUIDANCE (a ≥ 25 mm magnet may be handled loose) and is labelled "(orchestrator's limit, not GUIDANCE)" and met.
- Difficulty: unchanged at 1 (new method: three tries and the middle value, already in the skills thread since FL-1; 9–12 ruler reading, as MS-1).
- **For stage 3:** `make_figs.py` sets `L10N_LABELS = True`.
