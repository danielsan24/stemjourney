
## fix-r9-LO-2-r1
Start 2026-12-13 19:35 UTC (date -u). Round 1 verdicts F5 L5 K3 D3 M4 Q4 A4 R4 B4 E3 H3 G4 C4 N4 P4; list judges/logs/LO-2/fix_list_r1.md.

Plan: K rows (reading line p8, two fix rows p9, legibility option + slicer check), then D (p4 p1/p3, p11 p14-16), E (p4 sources and names, p6 reasons, humour), H (MA-3 and LO-1 recall), then M, R, P, N, G, C as fit.

| # | result | change | verified |
|---|---|---|---|
| 1 K | applied | p8 step 10: "Read what each wheel shows right next to the arrow on its pin; look straight down from above." ('digit' replaced: glossary rule); p9 fix row "Can't tell 0 from 1? ... traces each 0 and 1 with pencil." No new picture (step 10 picture kept) | precheck steps/reading; p9 PNG |
| 2 K | applied as option | digits not cut deeper: DECK_T 1.6 mm is load-bearing (MARK_D 0.6). Painted mark option: p2 Test fit "0 and 1 hard to read? Trace each 0 and 1 with a soft pencil."; print_notes.md "Needs a human": slicer-preview + printed-wheel digit check before release (not done) | precheck PASS; no CAD change |
| 3 K | applied | p9 fix row "All four wheels move at once and one jumps up or skips? Stop. Push every wheel down... extra slowly there." ('turn 8' would leak the answer before p11: precheck leak) | precheck leak |
| 4,30,33 D/M/Q | applied | p11 panel 16: sheet with 4 3 2 1 header, all four columns visible, rings on wheel-2 column | looked at page-11.png |
| 5 D | applied | p11 panel 14: sheet moved right, Teo's face clear, header kept | looked |
| 6,46 D/E | applied | p11 panel 15: column 0,1,…,7,8; caption top-left | looked |
| 7 D | applied | p4 panel 1 box smaller at left, children spread; panel 3 tin and tag enlarged | looked page-4.png |
| 8,12 M/R | applied | p14 half-title "Counting in everyday life"; distance tile "+ It counts in tens, not twos." | precheck |
| 9 M | applied | p5 panel 8: tin with its two-number dial drawn on the table | comic build |
| 10,13,48 R/E/G | applied | p11 panel 16 Teo: "Not all together! Now I know why." (answers his p6 guess) | |
| 11 R | partly | p4 panel 4 caption "Four circles, not numbers."; Teo "Which wheels? The tag has no numbers!". Explorer's Question caption not added on p5 (p5 FK and 60-word cap); Teo's p5 "How can 0 and 1 count?" carries it | reading_check OK |
| 14 E | applied | p4 panel 3 caption "Coil sits on the tin. The tag says: “The number is what the wheels say.”" (Coil named, not speaking; name lint) | |
| 15 E | applied | p4 panel 2 Pia "The lock has two number wheels."; caption "...a locked tin. It won't open!" (8-word bubble cap) | |
| 16 E | applied | p6 panel 9 Teo "...One crank turns them all at once."; contract guesses[teo] regex updated | precheck need |
| 17 E | applied | p6 panel 12 Ines "What do you think will happen?" | |
| 18 H | applied | p13 science: "Each wheel has two ways, like each pin on the lentil board. 2 × 2 × 2 × 2 = 16 readings: 0 to 15." | reading |
| 19 H | moved | LO-1 recall in p13 science ("On the secret wheel, a sign stood for a number. Here a row of 0s and 1s is the number."), not in the p5 comic: p5 bubbles broke FK 3 / 60 words. MC-1 recall not added | reading_check OK |
| 20,55 N | applied | p3 Ask: "(16: two at every pin.)" and "After the count, ask: Which row of your table changed your mind, or proved your guess?" | p3 PNG, page fits |
| 21 P | applied | cover facts "builds on: Adventures 33 and 34 (secret wheel, lentil board); recap on page 5"; script.md header too | |
| 22,57 P | not applied | release/INDEX.md is orchestrator's | |
| 24 L | not applied | needs a verified URL + research/url_ledger.csv (shared); not invented | |
| 31 M | applied | "Why can four wheels not show 16?" | |
| 40,49,51 R/G/C | applied | p14 Mira: "Pick a number up to 31. Guess its five wheels first. Then count to it: at turn 16, move the fifth wheel you drew on paper to 1. Never change the printed parts. How far can five wheels count?" | |
| 50 G | applied | p7 "Try it, a quick peek: the wheels are not set to 0 yet." | |
| 52 C | not applied | step 15 grew to 3 actions (precheck steps) and p9 had no room | |
| 23,25-29,32,34-39,41-45,47,53,54,56 | not applied | non-blocking; p2/p9 room, or no change needed | |

Conflicts: #3 K's "turn 8" vs leak rule → §3.2 (answer stays hidden). #11/#19 R/H vs reading caps → §3.9, less change to passed E reading.
Page budget: p9 gained two fix rows; room from putting step 13-14 beside the tag figure and step 15 beside the circles (figure sizes unchanged, text 11 pt); booklet 14 pages; p2/p3 checked by precheck required/pdf.
New ledger assertions (suggested for contract.required_lines, shared decision left to orchestrator): {"id":"read_from_above","page":8,"regex":"look straight down from above"}, {"id":"fix_cant_tell","page":9,"regex":"Can't tell 0 from 1"}, {"id":"fix_all_move","page":9,"regex":"All four wheels move at once"}.

Regression table (§4)
| change | can break | re-check |
|---|---|---|
| comic p4/p5/p6/p11 pictures and words | E, C, G, R, Q, D, F | precheck leak,need,figures,reading,safety PASS; looked at p4, p11 |
| p8/p9 steps and fix rows | K, F, B, N | precheck required,bom,steps PASS |
| p2/p3 grown-up lines | F, N, B | safety lines unchanged word for word; precheck required PASS |
| p13/p14 text | M, H, C, G | reading_check OK |
touched: E, D
renamed: none
Shared files (orchestrator): release/INDEX.md row LO-2 (#22, #57); research/url_ledger.csv + spec §17 URL for CAND-402 (#24); tools/reading_check.py does not count say_all() bubbles in the p-bubble totals (found while fixing p5).
Re-judge: K, D, E, H, M, R plus F, L (and G, C, Q by the closing checker for p11/p14).
End 2026-12-13 20:21 UTC (date -u). Final: PRECHECK PASS — 0 fail, 1 warn (status checksum, pre-existing).

## fix-r9-LO-2-cc
Start 2026-12-13T20:22:47Z · end 2026-12-13T20:33:30Z. Round 2 fix (closing check: K at 3). Plan: K rows in text (p2 test fit, p8 step 10, p9 fix row) plus print_notes/spec release gate; D cover facts row and p11 panels 14-15 re-posed; E/H text on p4, p5, p13; no CAD change. Page budget: p2 +1 line into empty space (still > 8 % free); p9 row kept to 1 extra line (first try overflowed to 15 pages, shortened); p13 kept ≤ 160 words.

| # | result | change | verified |
|---|---|---|---|
| 1 K | applied | p2 Test fit: "Trace every 0 and 1 on each wheel with a soft pencil now, then check from the child's seat that you can read wheels 3 and 4 over the front row." (fixed step) | precheck required, page-2 PNG |
| 2 K | applied (text) | p8 step 10: "Read the 0 or 1 nearest the arrow on each pin, from straight above: a 1 sits just left of the arrow, a 0 just right."; p9 row: "From above, read the 0 or 1 nearest the arrow: 1 just left, 0 just right." ('digit' avoided: glossary rule). step-10 figure not redrawn (figure rule unchanged; text carries the rule) | precheck steps |
| 3 K | applied | print_notes 'Needs a human' release gate (bench print: seated-child read of wheels 3/4, 8/16 step at slow speed; else move digits in lo_2.py); spec §7 line. No value invented | read |
| 4 D | applied | facts.svg: 'from home' moved to row 2 right; builds-on row alone; inside margin | page-1 crop |
| 5 D | applied | comic-4 panel 14 layout (24,44,8,92,48): Pia and Mira beside Teo, faces shown, sheet all 4 columns; panel 15 Pia raised (base H-22, h 48), counter moved left | page-11 crops |
| 6 M, 10 R | kept | half-title already 'Counting in everyday life' (r1) | — |
| 7 M | kept | tin() draws a two-wheel dial; the four boxes in panel 8 are Mira's Logbook boxes (script) | read code |
| 8 R, 42 G | kept | 'Not one slower' no longer in the book (r1) | grep |
| 9 R | kept | p4 caption already 'Four circles, not numbers.', Teo 'The tag has no numbers!' (r1); cover question is the fixed Explorer's Question | — |
| 11 E | applied | Rosa: "I never knew what the circles mean!" (make_comic + script) ; 'Coil sits on the tin.' cut from p4 caption for the 60-word cap | reading_check |
| 12 E | applied | p5 caption: "The lentil board! At each pin, a lentil went left or right." (FK ≤ 3); p13: "like a lentil at each lentil-board pin: left or right." contract recall regex updated | precheck need, required |
| 13 H | applied | p13: "The lentil board had 16 ways too." | reading_check |
| 14 H | applied | p13: "You counted crank turns, as with the first gears." (secret-wheel recall already there) | reading_check |
| 15 N, 16 P | kept | already present (r1) | grep |
| 17 P | not applied | release/INDEX.md outside my write scope: orchestrator | — |
| 19 L | applied | CAND-w5-033 tag and concept URL in spec §17 and print_notes Licence | read |
| 20-51 non-blocking | not applied except 19 | out of time / already done by r1 (21, 43-45 Try-it wording present) | — |

Conflicts: #2 K wording vs glossary 'digit' rule → §3.7 (suggested wording rewritten). #12 E wording vs FK cap → §3.3.
Regression (§4): picture changes p1, p11 → E,C,G,R,Q: precheck leak,need,figures,comic PASS; child sentences p4,p5,p8,p9,p13 → E,M,G: reading_check PASS; safety/help lines p2,p9 → F,B,N: precheck safety,bom,required PASS, every safety line word for word; layout → 14 pages, check_pdf ok.
New ledger line: recall regex "(?i)lentil board[^.]*pin[^.]*left or right" (contract.recall + required_lines).
Re-judge: F, L, closing checker (K, D, E rows). touched: E, H
renamed: none
Precheck: PRECHECK PASS — 0 fail, 1 warn (status checksum, as before).
