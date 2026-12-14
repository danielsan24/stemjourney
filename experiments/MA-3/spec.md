---
exp_id: MA-3
code: MA-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Where Will the Lentils Fall?"
tier: core
week: 43
arc: 6
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 50}
print_hours: 2.47
filament_grams: 77.5
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-383]
licence_provenance: redesign-from-concept
status: prepared
stage1: s1-r9-MA-3, 2026-12-13
---

# MA-3 — Where Will the Lentils Fall?

Stage 1 redone in build run 9 (s1-r9-MA-3); CAD by stage 2A (s2a-r9-MA-3, `cad/ma_3.py`). Grams and hours are model estimates (no slicer). The effect size is modelled (`model.py`, `expected.md`), not bench-tested.

Pages: 14 (page ladder: adult 390.2 mm, instructions 735.2 mm)

## 1. Concept
**One sentence:** nobody can say where one lentil bouncing down through rows of pins will land, but 80 lentils together always make the same shape: a hill, tall in the middle bins and low at the edges.

**One variable:** how many lentils the child looks at: the first lentil to land (one) or all 80 (the pile), over three level runs.

- **6–8:** one lentil is a surprise every time; the pile is a hill every time.
- **9–12:** at each pin a lentil goes left or right. Only one way down reaches an edge bin (every bounce the same way); many different mixes of lefts and rights reach a middle bin. The 9–12 reader counts the ways down after the result (page 13): 1, 7, 21, 35, 35, 21, 7, 1 for 7 rows.

Science note (judge M): targets "chance means anything can happen, so nothing can be predicted".

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | picks a picture card; chooses a bin for the first lentil; turns the board with the grown-up; counts each bin; colours the pile | writes a number for every bin with a reason; chooses which foot goes on the book; turns the board; counts; adds three runs; CER with a counter-claim |
| reading | read aloud by the grown-up | reads alone |
| prediction form | card: one tall pile / flat / a hill | a number for each of the 8 bins and why |
| choice that changes the outcome | the bin for the first lentil (step 8) | the foot on the book in the first run (which side the pile leans to) |
| why-it-works | contrast picture (one lentil's zigzag; the hill of 80) + 2 sentences | the ways-down count, CER with three runs |
| show someone | asks someone to guess, then runs it | same, and explains why so few reach the edges |

## 3. Pedagogical devices used
- **POE** (predict, observe, explain): the three cards and the bin table. Introduced MS-1.
- **Productive failure, try-it-first:** run 1 with a book under one foot (page 7 "Try it first"); the pile leans; the pointer shows the board is not level; then level runs. Modelled (§6).
- **CER** (claim, evidence, reasoning) in the 9–12 Logbook, as in the earlier 9–12 episodes. **Fair test and repeated trials** (since FL-1); totals of three runs used here (a sum, not a mean). **Counting into a table** across 8 bins: counting skill from LO-1.
- **Pointer level check** reuses MS-1's "check the zero first".
- **Difficulty re-rating:** 2 → 2 (unchanged). The added devices (a printed pointer, three runs, counting up to about 25 in a bin) match the Arc 6 difficulty-2 items (PL-1 counting runs, LO-2); no new fine-motor skill: the board is turned with two hands, together with the grown-up for 6–8.

## 4. Builds on
- **LO-1** (counting clicks systematically; keys tried one by one). **MS-1** (a fair test starts level: the pointer on the middle mark).
- A family without MS-1: the pointer alone does the job (on the middle mark = level).

## 5. Episode premise
Signora Rosa runs the lentil game at Saturday's courtyard party: each lentil that lands in a bin wins a sticker from that bin's pot. She has 100 stickers and 8 pots. How many go in each pot so that no pot runs out? Full premise: `content/MA-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
**Answer (one sentence):** on a level board the 80 lentils make a hill, most in the middle bins (4 and 5) and almost none in the edge bins (1 and 8), every run; the first lentil lands in a different bin each run.

**Model (`experiments/MA-3/model.py`, `expected.md`; 7-row chain with step persistence r 0.45–0.70 and tilt bias b 0.08–0.25, both assumed, not measured):**
- level, one run of 80: each middle bin 20 (spread 15–23), each edge bin 1.1 (0.4–4.2), bins 2/7 about 5.5, bins 3/6 about 13. Hill: middle pair vs edge pair, ratio 6.6 to the noise: **clear**; clear in 99.6 % of 1000 simulated homes; the tallest bin is one of 3–6 in 99.5 %.
- first lentil: the same bin three runs running in 4 % of homes (nominal); it changes in about 96 %.
- **planned failure** (book under one foot): low half 64 of 80 (54–74), ratio 5.8, **clear**; at the worst corner (b low, r low) ratio 2.9, **marginal**; over the simulated homes it leans clearly in 99.9 %, marginal 0.1 %, not visible 0 %. The story pattern (Teo: "the lentils like the left"; wrong because the board leans) holds over the whole range.
- Booklet ranges (page 10 What to expect): each middle bin about 15 to 25, each edge bin about 0 to 5.

**Failure table**

| symptom | cause | recovery (in the kit, no blade) |
|---|---|---|
| pile leans to one side every time (the designed productive failure on run 1) | board not level: a book or a sloping table | take away anything under a foot, move to a flatter table, fold a paper under the low foot until the pointer sits on the middle mark |
| lentils stuck at the top | lentils bridging over the gate | tap the board gently with one finger |
| lentils cling to the clear cover or the walls | static on the PET cover and the PLA (dry indoor air) | the grown-up wipes the outside of the cover with a damp cloth and lets it dry; tap the board's side gently with one finger (page 9) |
| a lentil stuck on a pin | a print blob | turn the board over again; the grown-up trims the pin after the session (adult_prep clear the prints) |
| lentils stay in the bins when turned | turned too fast | hold it upside down and count to 5 slowly |
| pointer sticks (fit variant: tight peg) | peg blob | the grown-up checks it hangs free on its peg |
| foot loose (fit variant: loose foot) | print tolerance | one turn of tape round the board's end (test fit) |
| guard will not snap (fit variant: tight clip) | clip tolerance | press each clip in turn (test fit) |
| clear cover cracks, lifts or a lentil gets out | worn tape, a knock | Stop: the grown-up picks up every lentil, puts the board away, re-seals with new tape before the next use |

## 7. Time
- **Printing (as built, `cad/check_mesh.json`, model estimate, no slicer):** 2.47 h, 77.5 g: **medium tier** (over the 72 g target, under the 90 g / 5 h hard caps).
  - board 110 × 168.9 × 9.2 mm (18.7 with the peg), back 1.2 mm: 55.8 g, 1.56 h
  - guard, lattice 113 × 156 × 2 mm (tabs 11.7 tall), rim 3 mm, 2 mm bars: 10.4 g, 0.29 h
  - two feet, 28 × 64 × 12 mm (slot block + two outrigger bars): 5.0 g, 0.14 h each
  - pointer 60 × 12 × 3 mm with a keyhole: 1.5 g, 0.04 h; plate overhead (2 plates) 0.3 h
  - variants printed only if a fit asks: guard_L, foot_L, pointer_L
- Shrink pass: first build 88.1 g → 77.5 g (feet: hollow blocks → slot block + outrigger bars, 8.7 → 5.0 g each; guard rim 4 → 3 mm; back pockets in the bottom strip and the top corners). Left: the 1.2 mm back plate under the channel (about 23 g, minimum wall) and the 3 mm side walls carrying the snap grooves; neither is thinned (shrink rule). Medium tier accepted (HUMAN_DIRECTIVES 25).
- **Prep:** 20 min (seal 15 min, test fit 3, get ready 2). **Session:** 35 min (6–8) / 50 min (9–12). **Clean-up:** 3 min. Sum: 58 min (6–8), 73 min (9–12), within the caps.
- A1 mini: native fit (longest part the board, 168.9 mm; `tools/cad_check.py`, 2 plates). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) |
|---|---|---|
| board | one piece: hopper with two 35° arms (V-floor) and a 10 mm gate, a 4 mm fence on each arm end; two side return chutes and a roof with 35° corner slopes (flip-to-reset, turned end over end); 7 rows of Ø 3 mm pins (1 to 7 pins, 28 in all) at 13 mm, rows 10 mm apart; 8 bins 30 mm tall; bin numbers 1–8 cut in the bottom strip; channel 8 mm deep walled all round; the pointer peg in the top right corner; snap grooves for the guard | 110 × 168.9 × 9.2 (18.7 with the peg) |
| guard | open lattice that snaps over the face (6 tabs) and holds the clear cover flat; notch round the peg; the middle mark and a side line each way under the pointer tip; the clear panel is traced round it | 113 × 156 × 2 (tabs 11.7) |
| feet (×2) | slot onto the bottom corners (7 mm) so the board stands upright; a folded paper under one levels it | 28 × 64 × 12 each |
| pointer | hangs on the peg by a keyhole; its tip on the middle mark (on the guard) means level; off before the board is turned | 60 × 12 × 3 |

No path numbers on the board (they would give the answer away; BUILDER rule 2): the ways-down numbers appear only from page 11.

**Reset without opening:** take the pointer off; turn the board upside down end over end (top towards you, never round like a wheel); the lentils fall back through the pins, slide down the two side chutes and roll to the middle of the roof; stand it upright and they run.

**Home kit** (GUIDANCE §5.4 names): scissors for the grown-up (Needed; to cut the bottle panel, page 3 seal step; they stay with the grown-up); dried beans or seeds: 80 dried lentils (Needed); plastic bottles: one clear smooth 1.5 or 2 litre bottle (Needed; the straight part must reach across the board's 110 mm face; the panel is about 110 × 156 mm, traced round the guard: the family lays it across the board before cutting: "not measured" for real bottles, the check rules short ones out); tape, about 1 m (Needed); a pencil (or say it) (Needed); paper, 2 A4 or Letter sheets, one for notes, one for folded levelling strips (Needed); a book about 2 cm thick (if none, two folded tea towels: any 2–3 cm lift) (Needed: page 7 'Try it first', the designed productive failure, uses it; fix-r9-MA-3-r1, B r1). Nice to have: coloured pencils, journey map, markers, a yoghurt pot. Cling film is no longer used (the rigid panel alone is the cover; lentils would cling to film).

**Top-up:** none (ledger stays at EUR 32.70).

## 9. Safety notes (GUIDANCE quoted word for word)
- §7.1 "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult". Lentils are under 30 mm: the adult counts and seals them in between the printed board and the clear cover, under the printed guard; the board is never opened in a session. Scissors (cutting the bottle panel) stay with the adult.
- §7.3 "**Test objects ≥ 30 mm:** … unless the episode traps it in a printed part. Name forbidden small items (coins, beads, beans, marbles) where relevant." The lentils are named in the under-3s line. The prepared spec's marble level check is removed (a loose marble is a small item); the printed pointer replaces it.
- §7.3 "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." → `inspect`, `bin_broken`.
- §7.3 "**Younger children in the house:** one under-3s sentence that names the broken bits … and where small or loose parts are stored out of their reach" → dried lentils, a snapped pin, a cracked piece of the guard; board and the jar of lentils out of reach.
- §7.3 "**Stop condition:** an explicit 'Stop if …' line" → names board, pin, clear cover, its tape, guard, foot, a lentil out (the cover and tape hold the load of the lentils).
- §7.1 "**Kitchen ingredients only** … nothing is eaten or drunk after use in an experiment." → Food line.
- §7.1 "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.3 story-world hazard: the roof terrace → the railing line.
- No water, heat, magnets, batteries, pressure, launched parts. Turning the board: two hands on its sides, slowly; no pinch point (no moving printed part except the free-hanging pointer).

| item | smallest dimension class | note |
|---|---|---|
| board, guard | ≥ 30 mm (110 × 169, 113 × 156) | pins Ø 3 mm are inside the sealed channel; the peg (Ø 4 neck, Ø 7 head) is part of the board |
| feet | ≥ 30 mm (64 mm long) | |
| pointer | ≥ 30 mm (60 mm long) | hangs outside the cover |
| lentils | captive (sealed by the adult) | under-3s choking hazard named |
| bottle panel | adult-only cutting; cut edges under tape | |

## 10. Curriculum fit
- Indicazioni Nazionali, mathematics "dati e previsioni": random events, comparing likelihoods, representing data. NGSS practices: analysing data, mathematical thinking; CCSS-M 7.SP as a later link.

## 11. Licence provenance
- CAND-383: ASU PIRT Galton board demo (licence not stated); Wikipedia "Galton board" (CC BY-SA 4.0, read only). **Redesign from concept**: the sealed flip-to-reset lentil board, guard, feet and pointer are original; the binomial idea is public mathematics.

## 12. The answer and the story need
- **Answer tokens:** a hill / most in the middle / few at the edges, the expected counts, "many ways/paths to the middle", Pascal numbers 35 / 21. Part names are neutral (board, guard, feet, pointer, bins 1–8). Title and Explorer's Question carry no token.
- **Story need:** Rosa has 100 stickers for 8 pots and does not know how to share them out. Only the result resolves it: page 12, the pots are filled by the children's counts plus a few spare in each (one run's spread is not a guarantee; most stickers in the middle pots, a few at the edges) and none runs out. Without the experiment they would put about 12 in each and the middle pots would run out (Pia's guess).
- **Guesses (surface reasons):** Teo: one tall pile in the middle ("they fall straight down from the gate", wrong); Pia: flat, the same in every bin ("the pins mix them up fair", wrong); Mira: a hill ("like sand in an egg timer", right). None states the mechanism.
- **Recall (MS-1):** "A test is only fair when the pointer sits on the middle mark: check the zero first."
- **Next Pull:** LO-2, station 35: "Can wheels count without fingers?" (Rosa's box of old gear wheels).

## 13. Measurement procedure
Start: all lentils in the hopper (upside down, count to 5). End: lentils at rest in the bins. Tool: the child's eyes and finger on the cover (one hand holds the board's side while counting: it tips at about 0.2 N, model estimate); bins labelled 1–8. Who holds: the child (6–8 with the grown-up) turns the board; nobody holds it during the run (it stands in its feet). Who reads: the child counts each bin, the grown-up checks a second count if asked; the child writes the counts in the table (6–8 may say them). Expected numbers (`measurements`): middle bin about 20 (15–25), edge bin about 1 (0–5).

## 14. Page plan and measured fit
`tools/page_skeleton.py scratch/MA-3/s1-r9-MA-3/skel.md --numbers 2,3,7,8,9,10` (lesson 90 limit for pages 2 and 3: at most 245.6 mm, orchestrator's limit, not GUIDANCE):

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 225.5 | 41.5 | 15.5 | yes | met |
| 3 | 164.7 | 102.3 | 38.3 | yes | met |
| 7 | 225.3 | 41.7 | 15.6 | yes | met |
| 8 | 177.8 | 89.2 | 33.4 | yes | met |
| 9 | 181.3 | 85.7 | 32.1 | yes | met |
| 10 | 150.8 | 116.2 | 43.5 | yes | met |

SKELETON OK. Translations run 10 to 30 % longer: pages 2 and 7 (about 41 mm free) are the first to overflow in an edition; page 3 has room, so the seal job may move from page 2 to page 3 if Italian needs it (it stays before "Get ready").

Pages: 1 cover (board on the courtyard party table, sticker pots, no pile shown) · 2 who's who, part tiles, Needed, Nice to have, Grown-up check (plan, print, clear, test fit, bottle check, seal) · 3 check continued (get ready, supervision + who does what, turning, inspect + stop + bin, under-3s, food, another way in, story hazard, clean-up, ask don't tell) · 4 hook (Rosa's stall, 100 stickers, 8 pots; Explorer's Question) · 5 recall (MS-1 pointer), the club prints the board; Teo props it on a book · 6 three guesses, Teo: "Guess first!" · 7 steps 1–6 + Try it first (book run) + fix rows · 8 guess cards, steps 7–11, the table · 9 colour the piles, 9–12 add runs, Stop line, fix rows · 10 guess vs what I saw, the note for Rosa, show someone, 9–12 Logbook + CER, What to expect · 11 Teo's book run leans ("the lentils like the left"), Mira and the pointer; level runs; contrast picture; why it works · 12 pots filled by the counts, the party, no pot runs out; Next Pull · 13 map circle 34, trail to 35, stamp, show someone, science (ways down, 9–12 the 1-7-21-35 count) · 14 everyday life, activity, Try this too (9–12).
No page points back to an earlier page; the turning line and the sealed line are repeated in full on pages 7, 8 and 9.

## 15. What depends on what
- 7 rows, 8 bins (CAD) → model.py, the table on page 8, the expected counts on page 10, the ways-down numbers on page 13.
- 80 lentils → the seal job (page 2), 100 stickers (pages 4, 10, 12), model n.
- Bottle straight part ≥ 110 mm (board width) → the bottle check (page 2).
- Pointer peg (top right corner of the board) and middle mark (on the guard, under the pointer tip) → page 7 step 2, page 8 step 7, the fix row on page 9; pointer off before turning.
- Guard outline with the peg notch → the panel traced round the guard (page 2 seal).
- Side return chutes and roof slopes → turn end over end (pages 7, 8, 9 turning line).
- Fit variants foot_L, guard_L, pointer_L → page 2/3 test fit and the fix rows.
