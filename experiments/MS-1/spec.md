---
exp_id: MS-1
code: MS-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Guess-then-Weigh Balance"
tier: core
week: 1
arc: 1
branches_from: null
row: R11
bands: [6-8]   # 9–12: sibling Logbook role, not a band variant (§2; judge C, SET round 3: records agree)
difficulty: 1
session_minutes: {6-8: 35}
print_hours: 2.30
filament_grams: 70.1
source_candidates: [CAND-482, CAND-485]
licence_provenance: redesign-from-concept
status: built
---

# MS-1 — The Guess-then-Weigh Balance

## 1. Concept
An equal-arm balance tips down on the heavier side, and counting identical blocks that make it level again tells us how heavy something is.
- **6–8:** The side that goes down holds the heavier thing; when both sides are level they weigh the same, so "4 blocks" is a way of saying how heavy the salt cap is.
- **9–12:** Not a target band for this entry episode (see §2). A 9–12 sibling joins as the record-keeper and uses the same concept; the 9–12 measuring work starts in MC-1.

Science note (judge M): the balance compares masses (weights) because both pans are the same distance from the pivot. It does not show size. A big light object can lose to a small heavy one, and that is the designed surprise.

## 2. Bands and what differs
This is a 6–8 entry episode (selection: bands [6-8], difficulty 1; as the entry point everything is new, so the difficulty follows JOURNEY §4 "easy first build with a sure result" rather than the "no new skill beyond the prerequisites" wording of JUDGES P5.5). It is also week 1, when the family prints the fit-gauge coupon, learns the Guess-then-Go ritual, snail-lengths and the map stamp. A 9–12 child in the same family takes the "Logbook" role below; that role is a sibling role, not a separate 9–12 version, and the episode is labelled 6–8 everywhere.

| | 6–8 | 9–12 (sibling role only, not a band variant) |
|---|---|---|
| child's role | hangs the pans, zeroes the beam with the trim rider, loads blocks one at a time, reads the pointer | keeps the tally table in a notebook ("object · guess · blocks"), checks the pointer is centred before each count |
| reading | read-aloud by the adult | may read the steps aloud instead of the adult |
| steps the child does | all assembly steps except printing: pin through beam and stand, hang pans, slide the rider, load and count | the same, plus the tally |
| prediction form | pick a picture: "left goes down / right goes down / stays level"; then guess a number of blocks by holding the object in one hand and a block in the other | writes the guess and a reason ("I think the __ side goes down, because __", p5) before counting |
| why-it-works | contrast picture (big light foil ball up, small heavy salt cap down) + ≤ 2 sentences | the same picture; the Logbook (p8) asks for blocks into grams (from the adult's block note), a weight ratio and a one-sentence finding "because my count shows __" (a claim with evidence; the full CER is introduced in MC-1) |

## 3. Pedagogical devices used
- **POE (Predict–Observe–Explain):** first introduced here. Ines asks "What do you think will happen?" before anyone loads a pan; the children predict (picture), observe the pointer, and explain with the contrast picture. The three POE icons used all year appear for the first time in this episode: the plum "?" on Guess first (Predict), the eye on the Try it heading (Observe) and the light bulb on Why it works (Explain).
- **Guess-then-Go:** introduced here as Ines's question and the "guess first" rule; Teo names it and invents the handshake in Arc 2 (FL-1).
- **Snail-lengths:** introduced here. In the Prediction Moment the child checks the size of the two test objects in snail-lengths (1 snail-length = one 31 mm block, about 3 cm): holding one block on its edge beside each thing, the child guesses, then checks, whether it is taller than the block. The two objects separate clearly: the loose foil ball (about 4 cm, 38 mm in the CAD figures) is taller than one snail-length; the taped salt cap (a ≥ 30 mm drink-bottle cap lying flat, 12 mm tall in the CAD figures, 1–2 cm for real caps) is not. (Width would not separate them: both are about one snail-length across.) Why it works points back to both records: "Page 5 and your table: the foil ball is big, but light." (fx1-19: two sentences; Teo says "mostly air" on p10) The 9–12 Logbook repeats the size check in cm with the ruler. Size is measured against a block or ruler, weight with the balance: the episode's contrast.
- **Productive failure:** the designed failure is the empty balance that is already tipped (see §6), and the big-but-light object that loses. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** the helper section introduces open questions for the whole year: "What do you notice?", "What would happen if…?", "How could we check?"
- **Trail of discovery stamps:** introduced here with a worked example (a drawn stamp in the first circle) before the child draws their own.
- **Explorer's Question box:** introduced here (the magnifier frame); Teo reads it through the Looker.
- **5E:** structural, the beat order.
- **CER:** not used (6–8 only); introduced in MC-1.

## 4. Builds on
- **Earlier episodes:** none. Entry point of the year and of Arc 1. Week 1 also includes the fit-gauge coupon (`print/fit_coupon/`), whose ladder numbers are used from MC-3 onward.
- **Prerequisites for an optional entry:** not applicable (Core). Optional side-quests MS+1…MS+5 branch from this episode; none needs a part from a later episode; MS+3 needs nothing from MS-1 and is the week-1 substitute (design/JOURNEY.md row 22).

## 5. Episode premise
On their first visit to the Hum Room, Teo and Pia argue: Teo's huge silver ball of aluminium foil must be heavier than Pia's little bottle cap full of salt, because it is bigger. Ines only asks "What do you think will happen? How could we find out?" The children print and build a balance, discover that "bigger" and "heavier" are different questions, and draw the first mark on the blank map. Full premise: `content/MS-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the pan with the heavier object goes down, and the pointer (it hangs below the pivot) swings the other way, then settles. A drink-bottle cap of at least 30 mm filled with kitchen salt and taped shut (about 8–12 g) beats a loose ball of aluminium foil about 4 cm across (small enough to sit between the pan's two bail legs) (a 30 × 30 cm sheet is about 4 g). With blocks of about 2 g each (measured per print on the kitchen scale by the adult, see §8), the salt cap balances at roughly 4–6 blocks, the foil ball at about 2 and a cork at about 1–3 (a natural wine cork is about 3–5 g). Numbers are approximate and depend on the objects and the print; the child's own count is the result. **Try This Too:** with 2 blocks in a pan on an outer notch and the other pan on an inner notch, it takes more than 2 blocks to tip it, about 3–5 once the pans' own weight is counted (`cad/oracle.json`: level at 3.75 blocks, tips at 5 with pin friction; `assembly_checks()` asserts at most 5, so 7 of the 8 blocks are enough). The child may choose 1 block instead (about 2–3 needed: level at 2.5, tips at 3; also asserted). Second bubble: a grown-up squeezes the foil ball smaller but never below one block wide (3 cm, checked beside a block), so it stays a ≥ 30 mm test object; the count stays the same (same foil).
- **Designed expected failure (productive failure):** after assembly the empty balance does not sit level: the pointer leans to one side, because the two pans and hangers are never exactly the same mass and the beam may not be centred. Teo drops only his own foil ball into the left pan straight away (his Arc 1 habit): with the other pan empty and the zero not checked, that side tips down and he claims "Foil ball down. I win!" (matching his guess A). Teo himself spots, through his Looker, that the other pan is empty: "Not fair!" (the reader zeroed the balance at Build step 5, so in Try it the reader meets only the empty pan: step 2 asks them to look at both pans and the pointer, then to take the ball out and check the zero again before the fair test). The salt-cap result is not shown before the child's own fair test. Recovery: take everything off, slide the trim rider until the pointer sits on the centre mark, then start again. The lesson: check the zero before you trust the instrument. The second designed surprise is the prediction: most children predict the big foil ball is heavier.

| symptom | cause | recovery |
|---|---|---|
| Pointer leans before anything is in the pans | Pans/hangers differ slightly in mass; rider not centred | Slide the rider on the high side outwards, tapping the stand, until the pointer rests on the centre mark (adjustable feature) |
| Beam swings and never seems to stop | Very little friction at the pin; child reads while it is moving | Wait for the swinging to stop, then tap the stand once and read (the booklet's rule at zeroing and after every block) |
| Beam hangs crooked and won't come back | Beam put on upside down (pointer up), so the weight is above the pivot | Turn the beam over: the pointer must hang down in front of the scale marks |
| Beam is stiff and stays wherever it is put | Pin too tight in the beam hole (printer over-extrudes) | The adult prints the "S" pin variant (0.15 mm thinner) |
| A rider slides by itself | Rider clearance on the high side of the range | One strip of tape inside the rider's top (part of the 50 cm of tape) |
| Stand rocks | Slot clearance on the loose side | One wrap of tape on the foot's slot edge |
| A pan won't slide onto the beam | Thin plastic threads (stringing) in the hanger's top hole | Prevented in prep: the adult clears threads and sharp edges before the session (booklet p. 2 'Clear the prints'). If still stuck in the session: stop; the adult clears the hole after the session, away from the child (no blade in the session) |
| Foot won't go into the stand's slot | Slot clearance on the tight side | Caught by the adult's test fit (booklet p. 2). In the session: the adult rubs the foot's edge on paper on the table now and tries again (no tool, so the build need not stop); still stuck: reprint the foot after the session (fx1-18, judge K r18) |
| A pan rocks in its notch | Knife ridge rounded by printing | One strip of tape on the pan's knife ridge |
| Counting gives different answers each time | Blocks dropped from height make the beam bounce; one block sitting on the pan rim | Place blocks gently in the middle of the pan, one at a time; recount |
| Object will not fit in a pan | Object wider than the pan (about 5 cm inside) | Choose a smaller object that is still ≥ 30 mm; Try This Too uses only blocks |
| All 8 blocks and it still won't level | Salt cap too heavy (a big cap, packed salt) | Use a smaller drink-bottle cap, or pour out some salt |
| All 8 blocks and the child's own object still won't level | The object weighs more than all 8 blocks (about 16 g) | The child says or writes "more than 8" in the results table (booklet p. 7 My results header, p. 8 If it doesn't work), or picks a lighter object |
| Try This Too: the pan won't slide to the inner notch | The rider on that arm is in the way | Slide that rider towards the middle first |

## 7. Time
- **Printing:** 2.30 h, 70.1 g (as built, volume-model estimate in `cad/check_mesh.json`, corrected 0.85 mm-skin model of 2026-10-27, `QUESTIONS.md` Q-009; mass redesign mr1 took it down from 89.4 g; designed within 90 % of the caps because no slicer was available). Week 1 also prints the fit coupon (≈ 1.2 h, 33 g; `print/fit_coupon/print_notes.md`), so the week is ≈ 3.5 h, under the 5 h week cap.
- **Family session:** 6–8: 35 min (≤ 45). Includes 5 min map introduction and stamp.
- **Adult prep:** 15 min plus 1 h glue drying: remove the parts from the bed; before the session, clear any thin plastic threads from the pans' top holes and the pin holes and any sharp edges (twist them off by hand; snip any left, and sharp edges, with scissors, grown-up only; the scissors are put away before the child joins; fx1-16, judge B r16); seal two coins under the lid with white glue (5 min); test fit right after printing, before the child joins (2 min; fx1-17, judge K r17; on booklet p. 2 since fx1-18, judges N/K r18): foot into the slot, pin M through the beam and into the stand until it clicks (does the beam swing freely?), each pan onto a beam end; tight foot? rub its edge on paper; tight pin? print pin S; wobbly? pin L (about 10 min each); then take it apart so the child builds it; optional, only if there is a kitchen scale and a 9–12 sibling: weigh the 8 blocks together and divide by 8 (3 min; e.g. 16 g ÷ 8 = "1 block ≈ 2 g"; the booklet asks for this in the 9–12 Logbook, p. 8, not in the page-2 prep list); make the foil ball (about 4 cm, between the bail legs) and the salt cap, set out the cork and empty cap (if you have them), ruler and pencil (5 min); print the journey map once for the year (A3, or two A4 sheets taped together if the home printer is A4 only); read the Grown-up check. Print quantities (booklet p. 2): 2 pans, 2 riders, 8 blocks, 1 each of beam, stand, foot, lid and pin M; the S and L pins only if needed (p. 8).
- **Core and optional:** every beat is core except Try This Too (optional, another day is fine). Pause points: after Build, or after the results table. A missed week is not a failure: the next adventure recaps what it needs.
- A1 mini: native fit (HUMAN_DIRECTIVES 15; every part fits the full 180 × 180 × 180 mm bed; 3 plates in `cad/out/a1mini/`, checked by `tools/cad_check.py` 2026-11-26)

## 8. Bill of materials
**Printed parts** (as built; see `cad/print_notes.md` and `cad/check_mesh.json`)

| name | qty | function | size (mm) | filament | variants |
|---|---|---|---|---|---|
| Beam | 1 | equal-arm beam. Outer V-notches (90°) at ±70 mm and inner ones at ±56 mm. 75 mm pointer with a sealed coin housing (two coins, 52 mm below the pivot) that lowers the centre of mass. Pivot level with the notch bottoms. | 160 × 95 × 8.8 | PLA | — |
| Pan with bail | 2 | one-piece basket, Ø 52, 12 mm deep, six round lightening holes in the floor. A 60° knife ridge across the beam sits in a notch, on the pivot line. | 52 × 57 × 118.0 | PLA | — |
| Stand column | 1 | upright plate with a pin boss, three through-slot scale marks (centre, ±9 mm) behind the pointer tip, and a chamfered cross-halving slot | 100 × 150 × 10.0 | PLA | — |
| Stand foot | 1 | crossing plate with two windows | 100 × 32 × 3.0 | PLA | — |
| Pivot pin | 1 | D-section pin, split tail, side detent; 40 mm long | 40 × 12 × 7.8 | PLA | S / M / L = 5.45 / 5.60 / 5.75 mm |
| Trim rider | 2 | windowed C-clips, one per arm, to zero the balance | 9 × 24 × 30.0 | PLA | — |
| Coin lid | 1 | 30.4 mm lid that seals the two coins in the pointer housing, pressed in and glued by the adult | 30.4 × 30.4 × 1.2 | PLA | — |
| Snail blocks | 8 | identical round counting units (snail shells, 31 mm across), stacking stud, a curl of tactile dots on top; all in one job | Ø 31 × 4.0 | PLA | — |

Episode total: **70.1 g, 2.30 h** (volume-model estimate, corrected model; designed within 90 % of the caps).

**Home kit** (HUMAN_DIRECTIVES 12: **Needed** = the experiment fails without it; everything else is **Nice to have**). Recording is "say it or write it" throughout.

- **Needed:** aluminium foil, one 30 × 30 cm sheet (the adult scrunches it into a loose ball about 4 cm across that sits between the pan's two legs), plus a second 30 × 30 cm sheet if Try this too is done another day (the first ball is recycled after the session; booklet p. 2 Test things, p. 8 clean-up); one drink-bottle cap ≥ 30 mm (e.g. a milk-bottle cap of about 38 mm; many water-bottle caps are under 30 mm, check the width) with about 8 g of kitchen salt (about 1½ level teaspoons), taped shut: the salt cap; tape, about 50 cm (salt cap, coin lid, fix-it strips); white glue, a few drops; two coins 22–26 mm across, each ≥ 5.6 g and ≤ 2.9 mm thick (the adult seals them under the printed lid for good: without them the empty beam does not return to zero).
- **Nice to have:** a cork ≥ 30 mm long and a second, empty bottle cap ≥ 30 mm (more things to test, Try it step 6), and one object the child chooses (fits the pan, ≥ 30 mm); a pencil and paper (or the child says the counts aloud); a ruler (9–12 Logbook heights); a kitchen scale (adult, to weigh the 8 blocks once for the 9–12 grams line, Logbook p. 8; the salt can be measured with a teaspoon; booklet p. 2 tile "kitchen scale, scissors (adult)"); scissors (adult, optional: only for threads that do not twist off and sharp edges, before the session; same p. 2 tile); a yoghurt pot with cling film (storage; in a home with under-3s it is required by the Grown-up check); the journey map (`dist/pdf-a3/journey_map.pdf`), printed once for the year on A3, or on 2 × A4 sheets taped together if the home printer is A4 only, and coloured pencils or markers (the child draws in the map circle and colours Coil's trail, booklet page 11; the page-12 find-and-count needs only a pencil, or pointing).

**Consumables and replacements:** kitchen salt, one capful (about 8 g), kept sealed in the cap and binned at the end of the year, never eaten; tape, about 50 cm (including the fix-it strips); white glue, a few drops; aluminium foil, one 30 × 30 cm sheet (reused all session, then recycled), and a second 30 × 30 cm sheet if Try this too is done another day; PLA, 70 g for the set, plus a reprint allowance from the same spool: about 1–3 g for a snapped pin or rider, the S / L pin variant (about 1.1–1.2 g each) or the coin lid S (`out/lid_S`, 0.15 mm smaller) if the lid will not press in (about 1 g), and up to about 15 g if one large part fails (the beam, the largest part, is 12.5 g).

**Week 1 only:** the fit-gauge coupon (`print/fit_coupon/`), about 33 g of PLA and 1.2 h (volume model revised 2026-10-27), printed once for the whole year. The coupon test uses a marble, a straw and a 10 ml needle-free syringe (all HOME_KIT, adult-handled, put away after the test). It is not part of this adventure's session and nothing in MS-1 needs its results (fx1-18: no longer named on booklet p. 2, which needs the room for the test fit; `print/fit_coupon/print_notes.md` carries it). The marble is a small part: it stays in the grown-up's hand during the test and is then stored in a closed box out of reach of under-3s (booklet p. 2, Under-3s line; `print/fit_coupon/print_notes.md`).

**Top-up:** none.

**Consumed for good:** two coins (22–26 mm, ≥ 5.6 g, ≤ 2.9 mm thick), for example two 50-cent euro coins (€1 face value) or two US quarters, sealed in the pointer (booklet p. 2: Needed tile "2 coins, sealed in forever"; Grown-up check "stay sealed in the pointer's pocket forever"); a few drops of white glue.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17 (no fire, mains, heat, lasers, glass mirrors, microbes, balloons; kitchen items only; printing is adult):** none of these are used. The adult prints in a ventilated room before the session, children away from the running printer, and before the session removes any stringing or sharp edges (twisting off by hand, or scissors used by the adult only and put away before the child joins; booklet p. 2 'Clear the prints' and Hazards line). No trimming, cutting or sanding happens during the child's session: the p. 8 fixes that need it say 'ask your grown-up; after the session'. Kitchen salt (one capful) is the only kitchen item; it stays taped in the cap, nobody tastes it, and it is never eaten afterwards. Nothing goes in the mouth.
- **Rule 18 (magnets):** none.
- **Rule 19 (batteries, light):** none.
- **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, moving parts):** every printed part is ≥ 30 mm in its largest dimension (the blocks are 31 mm across, the pin 40 mm, the rider 30 mm, the lid 30.4 mm). Test objects are chosen ≥ 30 mm; coins, beans and marbles are not used as units in this episode for that reason. The week-1 fit coupon's marble is grown-up only (held by the adult during the coupon test, then kept in a closed box), and is not used in this session. No tools for the child: the stand plates push together by hand; the adult's scissors (if used) are for clearing prints before the session only. The beam swings gently; there are no pinch points larger than a fingertip gap at the pin. Adult: chooses the objects, scrunches the foil, clears threads and sharp edges before the session. Check before every session: a snapped or cracked part's broken bit is binned straight away and the part reprinted (GUIDANCE §7.3). Child: assembles, loads and counts.
- **Rule 22 (Grown-up check):** hazards: scissors (grown-up only, before the session); two coins sealed for good under the glued and taped lid; small parts for under-3s; printer is adult-only; the foil ball stays ≥ 30 mm (also when squeezed) and is recycled straight after the session (a new 30 × 30 cm sheet for Try this too on another day). Younger children in the house: blocks and pin are 30–40 mm, still keep them away from under-3s and store blocks, pin and riders in a covered yoghurt pot. Clean-up: blocks, pin and riders back in the pot; the balance and all 8 blocks are kept for the whole year: DY-5 and MA-3 reuse the balance (design/JOURNEY.md, experiments/selection.json), later adventures use the blocks as snail-lengths, and MC-3 reuses only the zero-check idea (no printed part). The salt cap is kept all year, then binned; any broken bits go straight in the bin (booklet p. 8 clean-up).

## 10. Curriculum fit
The crosswalk is a pointer, not a claim of formal alignment (GUIDANCE §4). Wording is marked **paraphrase** unless it is given in quotation marks as a verbatim quotation.
- **Indicazioni Nazionali (2012), Matematica, end of year 3, "Relazioni, dati e previsioni":** paraphrase: measure quantities (lengths, time…) using both arbitrary units and conventional units and tools. Here: the snail block is an arbitrary unit; the grams from the adult's block note (weighed once on the kitchen scale; 9–12 sibling) are the conventional one.
- **Indicazioni Nazionali (2012), Scienze, end of primary, "Oggetti, materiali e trasformazioni":** paraphrase: observe, use and, where possible, build simple measuring instruments, learning to use conventional units. Here: the child builds and uses a balance.
- **NGSS science and engineering practices (K–2):** paraphrase: planning and carrying out investigations (a fair comparison after the zero check); analysing and interpreting data (the results table); constructing explanations (Why it works). Engineering K-2-ETS1, paraphrase: a simple tool is built and used to answer a question. Adjacent content link only (fx1-16, judge G r16), 2-PS1-1, paraphrase: describing and classifying materials by observable properties such as colour, texture and hardness; weight compared with size fits it loosely, so the practice links above are the main fit.

## 11. Licence provenance
- CAND-482: Go Science Kids, "DIY balance scales for toddlers and preschoolers", https://gosciencekids.com/diy-balance-scales-toddlers-preschoolers/amp/index.html — licence not stated (treated as not allowed).
- CAND-485 (folded in): Science Museum of Minnesota via howtosmile, https://www.howtosmile.org/node/867 — all rights reserved.
- **Ledger note:** these two pages appear in `research/url_ledger.csv` under the research worker's pre-renumbering ids **CAND-w7-027** and **CAND-w7-030**. The merge step renumbered them to CAND-482 and CAND-485 (`tools/merge_research.py`).
- **Redesign from concept: no geometry, text or images copied.** The equal-arm balance is a general idea. The one-piece pans with knife-ridge bails, the coin-weighted pointer, the twin trim riders and the snail blocks are original to this project.
