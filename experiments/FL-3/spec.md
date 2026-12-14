---
exp_id: FL-3
code: FL-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Diving Squeeze"
tier: core
week: 10
arc: 2
branches_from: null
row: R02
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 50}
print_hours: 1.2
filament_grams: 37
source_candidates: [CAND-420]
licence_provenance: redesign-from-concept
status: prepared
---

# FL-3 — The Diving Squeeze

> Stage 1 (s1-FL-3, 2026-11-27) rebuilt this spec from the prepared one. What changed and why is in §16. Every number
> here is a design value or a model estimate (`experiments/FL-3/model.py`, `expected.md`); Stage 2A replaces each with
> the CAD's value (`cad/oracle.json`, `check_mesh.json`). Effect sizes are modelled, not bench-tested.

## 1. Concept
Air can be squashed but water hardly can: squeezing a closed bottle full of water squashes the air bubble inside each diver, so the diver takes up less room for the same plastic and sinks; the less spare air a diver has, the smaller the squeeze that sends it down.
- **One variable:** the spare air in a diver, set in the jug and read as the number of **rings showing** on its stem above the water (1, 2 or 3). Same bottle, same water, same slow two-hand squeeze, all three divers raced in the bottle together (fair test).
- **6–8:** Squeeze the bottle and the air bubble in each diver gets smaller. The diver now takes up less room, so it is heavy for its size and sinks. Let go, the bubble grows back, and it rises. The diver with the fewest rings showing has the least spare air, so it dives first.
- **9–12:** The squeeze raises the push of the water everywhere in the bottle. Water hardly squashes, but the air in each diver does, so the plastic and its bubble push less water aside while their weight stays the same. Once that weight is more than the weight of the water they push aside (the float-and-sink rule met in FL-2), the diver sinks. The fewer rings showing, the less spare air, the smaller the squeeze needed.

Science note (judge M). The floating body is taken as the plastic plus its air bubble (the water in the cavity is part of the surrounding water): its weight is fixed, its size shrinks with the bubble. This is the same as saying "water creeps into the diver, so the diver gets heavier for the same outside size", but the booklet uses one view only (the bubble gets smaller, the diver takes up less room). Never "the diver sucks in water". Water is treated as not squashing, which is right to about 0.001 % at a hand squeeze. Hand warming makes the bubble bigger by about 0.3 % per °C (model: under 1 kPa over a session); the failure table covers it. A diver that has started to sink keeps going: deeper water squashes the bubble more (about 2.6 kPa at the bottom of a 27 cm column), so a diver with almost no spare air may stay down after the squeeze ends. That is why the booklet sets every diver to at least 1 ring.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | fills one diver with water and one with a big bubble and drops both into the jug (contrast trial; pushes the syringe at steps 5 and 9 while a grown-up holds the diver); squeezes the bottle with both hands; at Try it 3 counts the rings and says "more" or "stop" while the grown-up pushes the syringe and lets air out; races the three divers; makes a diver stop in the middle (Try this too, optional) | the same contrast trial (pushes the syringe itself), then at Try it 3 counts the rings and says "more" or "stop" while the grown-up sets the three divers to 3, 2 and 1 rings; runs the race three times, fills a 3-row table (diver, rings showing, order in runs 1, 2, 3) |
| reading | read-aloud by the adult | reads alone |
| steps the child does | Try it 1 (contrast in the jug; pushes the syringe at steps 5 and 9, a grown-up holds the diver), Try it 2 (same two in the bottle), Try it 3 (counts the rings, says "more" or "stop"), Try it 4 (race) | Try it 1, 2, 3 (counts the rings while the grown-up sets the divers), 4 (race ×3) |
| prediction form | pick a picture: card A (diver 1 dives first), B (all three dive together), C (diver 3 dives first) | sentence + reason: "With a slow squeeze, diver __ will dive first, because __." |
| why-it-works | contrast picture: a diver with a big bubble floating in a loose bottle, and the same diver with a smaller bubble in a squeezed bottle (hands, arrows), + ≤ 2 sentences | Claim–Evidence–Reasoning: rings showing vs dive order, three runs |
| 6–8 choice (changes the outcome) | Try this too: chooses one diver and tries to make it stop in the middle; the diver chosen decides how hard and how steady the squeeze must be | Try this too: chooses the rings for each diver (any of 1–4, two the same if they like), predicts the order and races again |
| show someone | chooses someone, asks them to guess which diver dives first, then lets them squeeze | explains the race order to someone using the table |

**Difficulty 2 (re-rated from 1 at fx-FL-3-1; kept at fx-FL-3-3 and fx-FL-3-4).** New relative to the selection record: one new device for both bands: the needle-free syringe pushing air under water (steps 4–5, 8–9; the 6–8 child pushes the syringe while a grown-up holds the diver), plus reading rings (a count of 1–4 marks, simpler than FL-2's ml scale); the fine air setting is the grown-up's at Try it 3, for both bands, while the child counts the rings and says "more" or "stop" (fx-FL-3-4, P r4 #13, C r4 #11, K r4 #21: the spec now matches the booklet). Comparable items: FL-2 (difficulty 1, scale reading taught on the page), FL-1 (difficulty 2 because its 9–12 band learns the middle value of three; here the three runs are a check that the same order comes back, not a middle value). The syringe step is taught one push per step with a picture, and "set it again" is always allowed. fx-FL-3-1 (judge P round 1, rule P5.5): the syringe pushing air under water is a new device skill and no earlier Core episode taught it, so the rating is **2** ("easy for 6–8: a grown-up sets the divers" on the page 1 facts strip). To propagate (shared files, not written by the fixer): release/INDEX.md, content/map/stations.yaml, experiments/selection.json, design/JOURNEY.md week 10.

## 3. Pedagogical devices used
- **POE:** p5 Guess-then-Go (predict), Try it p7–8 (observe), p9–11 (explain). Since MS-1.
- **CER (9–12):** p11, evidence is the race table over three runs; reasoning links rings showing to spare air and the squeeze. Since MS-1.
- **Productive failure (two that bracket the answer):** Try it 1 and 2 (p7) let the reader meet them first: a diver filled right up with water sinks in the jug and stays down in the bottle; a diver with a big bubble (5 ml of air) floats high and will not dive however hard you squeeze. Then the comic (p9): Teo fills his "extra full, to dive better", Pia gives hers "lots of air, just in case". Mira: "Somewhere in between." The fix (set each diver so 1 to 3 rings show) is in the If-it-doesn't-work box and on p9, not in the step text. Helper tip: "Let it fail, then ask what the air is doing."
- **Dialogic prompts:** "What do you think the squeeze does inside the diver?" "Which diver has the most spare air?" (after the test only)
- **Fair test and repeated trials (since FL-1):** only the rings showing differ; same bottle, same water, the same slow squeeze, all three in the bottle together; 9–12 runs the race three times and checks the same order comes back.
- **Guess-then-Go:** the fist-tap ritual (named by Teo in FL-1).
- **Guided discovery:** the 9–12 Try this too lets the child choose the rings for each diver.
- **The child explains first:** p11 "Say your idea first" comes before the two-sentence why; the Grown-up check asks the adult to let the child explain before reading it.
- **Trail of discovery stamps:** since MS-1.

## 4. Builds on
- **Earlier episodes:** FL-2 (week 9): float and sink depend on weight compared with size; with the same weight, a bigger size floats. Here the size changes because the squeeze makes the air bubble smaller. FL-1: the fair test, one change at a time, and repeated trials.
- **Recall sentence (one, p4, Mira):** "The tube with the same pods floated when we made it bigger." Link-back prompt in the Grown-up check: "What did the tube do when we made it bigger?"
- **Reused parts:** none. No part from an earlier booklet is used; no reused-part features to record.
- **Prerequisites for an optional entry:** not applicable (Core).

## 5. Episode premise
Pia's closed water bottle has a little printed fish inside: squeeze, it dives; let go, it rises (the FL-2 Next Pull). Signora Rosa tries it and her soft squeeze does nothing: "My hands are not strong any more." Can the children make a diver that goes down with the softest squeeze, and still comes back up? Full premise: `content/FL-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** in the jug, a diver full of water sinks; one given 5 ml of air (the air space holds about 3.4 ml, the rest bubbles out of the hole) floats high, upright, with the whole stem and about 4 mm of the body out of the water. Set with 3, 2 and 1 rings showing (diver 1, 2, 3), the three divers float at the top of the capped bottle. With a slow two-hand squeeze, diver 3 (1 ring) dives first, then diver 2 (2 rings), then diver 1 (3 rings), which may need the hardest squeeze and may not dive for a 6–8 child. Let go: all three rise again. Model: about 7, 11 and 16 kPa (CAD and model estimate, `cad/oracle.json` `dp_sink_kpa`; ratio 3.4 for neighbours, 6.8 first against last: "clear"). **Model results, not yet bench-tested** (fx-FL-3-4, K r4 #3): the fit, the float (rings at rest), the dive and the race order have not been tried with printed divers; the numbers a human must record are listed in `cad/print_notes.md` (Needs a human, bench run) and in §13.
- **Designed expected failure (productive failure):** Try it 1–2 (p7), before the characters' panel (p9): the water-filled diver sinks at once and stays down when the squeeze ends; the big-bubble diver will not dive. The two bracket the right setting. Fix in the If-it-doesn't-work box (p7) and in the comic (p9).

| symptom | cause | recovery |
|---|---|---|
| Diver lies on the bottom and stays down, even when you let go | Too little air (over-full with water, 0 rings) | Take it out; tip the water out; push in air and set it again so at least 1 ring shows |
| Diver will not dive however hard you squeeze | Too much air (more than 4 rings, or the body shows) | Under the water, tip it slowly from hole down towards lying flat; stop and turn it back hole down the moment one bubble comes out; set it again to 1–3 rings (fx-FL-3-4, K r4 #1) |
| Diver dives but will not come back up | Water got in when the bottle was dropped or tipped, or air leaks out of a crack | The grown-up pours it out; set it again; still loses air after 10 minutes? Stop: the grown-up checks it for a crack and prints a new one |
| Squeezing does almost nothing, or divers crowd at the top or tilt | The cap is loose; or the water is far from where the bottle narrows (too low: a big air space to squash; too high: the divers crowd in the narrow shoulder) | Cap tight; water just where the bottle starts to narrow: the divers float apart and a squeeze still works (fx-FL-3-5, K r5 #5: one rule, the two rows merged) |
| Two divers dive at the same moment | Their rings showing are too close (waterline on a ring) | Set them again in the jug with the waterline in the middle between two rings |
| Diver sticks in the neck when going in or out | It went in sideways | The grown-up tips the bottle and lets it slide through; the diver is 18 mm wide, the neck about 21 mm inside |
| Diver floats on its side | A bubble stuck to its side, or water inside a leaky print (the 26 mm solid bottom keeps every air setting upright: `cad/oracle.json` `upright_righting_arm_mm`) | Tap it off under the water; still on its side? A grown-up reprints it |
| Results change during the session | Water warmed by hands | Use room-temperature tap water; let the bottle rest a minute between runs |

Every recovery is "set it again", "the grown-up fills / tightens / prints"; no blade, no sanding, no tool outside the kit.

## 7. Time
- **Printing:** about 1.2 h, 37 g (model estimate, no slicer: 3 solid divers, 12.4 g each from the CAD volume × 1.24 g/cm³, 8 mm³/s plus 0.15 h for the plate; `cad/oracle.json` `printed_g_estimate`, `printed_h_estimate`; the stock-infill model in `check_mesh.json`, 21.6 g / 0.75 h, under-counts a solid print). One plate on a 220 mm bed, one on a 180 mm bed. Design target ≤ 3.6 h and ≤ 72 g.
- **A1 mini:** A1 mini: native fit (each diver is 18 × 18 × 74 mm, 28.2 × 28.2 mm with its 5 mm brim; `tools/cad_check.py`: all parts fit, 1 plate; plates in `cad/out/bed_180mm/` and `dist/print/FL-3/bed_180mm/`).
- **Fits with objects we do not print:** diver body Ø18 passes the bottle neck (fizzy-drink bottle; the design assumes at least 21 mm inside, +3.0 mm; a Stage 1 design value for a 28 mm PCO neck, not verified: the 2-minute test fit checks it); the Ø6 hole in the diver's bottom takes the tip of a 5 ml needle-free syringe (tip about 4 mm, +2.0 mm; source in §11). Both are `A1MINI_FITS` in `cad/fl_3.py` with `meets: "bought: ..."`.
- **Family session:** 6–8: 45 min (≤ 45): comic 8, Try it 1–2 7 (the child pushes the syringe at steps 5 and 9, a grown-up holds the diver), grown-up sets the three divers at Try it 3 (the child counts the rings and says "more" or "stop") 10, race ×1–2 8, why 5, map and Show someone 7. 9–12: 50 min (≤ 60): comic 8, Try it 1–2 6, grown-up sets the three divers at Try it 3 (the child counts the rings and says "more" or "stop") 12, race ×3 and table 9, CER 7, map and Show someone 8. **Try this too is optional** (about 10 min, now or another day; p2 Essential line, fx-FL-3-4, N r4 #12).
- **Adult prep:** 6–8 and 9–12: about 20 min a day ahead (test fit 2; leak test: set the three divers to 3 rings, about 10 min, then wait 10 min; darken rings and dots 3, optional) + 5 min on the day (fill the bottle and the jug) (fx-FL-3-2, P r2 #25); the divers are set during the session at Try it 3 (Try it 1–2 undo any earlier setting), by the grown-up for both bands; the child counts the rings (fx-FL-3-4, P r4 #13, C r4 #11).
- **Sum** (fx-FL-3-3, K r3 #4): 6–8: about 20 min the day before; on the day 5 set-up + 45 session + 5 tidy = 55 min. 9–12: about 20 min the day before; on the day 5 + 50 + 5 = 60 min. The session minutes (45 / 50) are checked against the session caps (45 for 6–8, 60 for 9–12); the day-before prep is outside the session.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| diver 1, diver 2, diver 3 (×1 each) | solid diver: body Ø18 with a solid bottom (26 mm, a Ø6 hole through it: the weight low) under an open-bottom air space (Ø13, a 40° cone roof; holds about 3.4 ml: the air high), a 45° shoulder and a Ø7 × 18 stem with 5 rings cut 3 mm apart, counted from the tip; the number cut as 1, 2 or 3 dots low on the body (no words). Floats upright with 1–4 rings showing and with a full air space (righting arm asserted on the CAD) | 18 × 18 × 74 (12.4 g each; about 30 min to print one diver alone, as a reprint: 21 min plus 0.15 h for the plate; model estimate, fx-FL-3-7, B r7 #5) | PLA, 100 % solid (density about 1.24 g/cm³ gives the weight that the air balances; air must not leak through the walls) | none: the adjustable feature is the air, set with the syringe; the neck and syringe fits are generous |

Printing (as built, `cad/print_notes.md`): standing on the solid bottom (hole and air space open to the bed side), no supports (the air-space roof is a 40° cone ending in a 1.2 mm flat), brim 5 mm, wall loops 5, sparse infill 100 %, seam at the back. From the CAD (`cad/oracle.json`): 2.43 ml of air makes a diver neutral, each ring holds about 0.11 ml, 12.4 g each.

**Home kit, Needed** (all in HOME_KIT; nothing to buy)
- **plastic bottles:** one clear, smooth-sided plastic fizzy-drink bottle, 1.5 L, with its cap (the strong kind; never glass, never a thin still-water bottle).
- **water:** room-temperature tap water, about 1.5 L for the bottle and about 10 cm deep in the jug.
- **a measuring jug:** plastic, at least 10 cm of water (the divers are set in it).
- **needle-free syringes:** one, 5 ml with lines every 0.2 ml (one marked every 0.5 ml moves too much air) (pushes air into the divers). fx-FL-3-2 (K r2 #2, B #11); fx-FL-3-7 (B r7 #4): the 10 ml alternative removed, as on booklet p2 and p6.

**Home kit, Nice to have:** paper (kitchen paper or old newspaper under the jug for spills, or work at the sink; no towel: not in HOME_KIT); pencil (write the guess, or say it); markers (darken the rings and dots); the A3 journey map (mark circle 9); coloured pencils or markers (map and page 12); yoghurt pots (store the divers, closed).

**Top-up:** none. Nothing is added to `release/topup_ledger.csv`; `topups.csv` is not needed.

## 9. Safety notes (feeds the Grown-up check)

| item | smallest dimension class | thin or loaded (inspect each session) | pinch / rotating / other |
|---|---|---|---|
| diver 1–3 (printed) | 18 × 74 mm: longer than the small-parts cylinder (57 mm), handled by the child | yes: the stem (Ø7; a snapped stem is a small part) and the body (a crack lets air out) | none |
| bottle cap (with the bottle) | about 30 × 17 mm: small; the grown-up keeps it and is the only one who opens or closes the bottle | no | none |
| plastic fizzy-drink bottle 1.5 L | ≥ 30 mm | check for splits and a tight cap | squeezed by hands only |
| syringe, needle-free, 5 ml with lines every 0.2 ml | ≥ 30 mm; its tip cap, if any, is small: the grown-up keeps it | no | used for air only; never put on the bottle or blocked with a finger |
| measuring jug (plastic) with about 10 cm of water | ≥ 30 mm | no | water spills; never glass |
| paper | sheet | no | none |

Rules 17–22 (`design/GUIDANCE.md` §3.4, §7):
- **Pressure (judge F, GUIDANCE §7.1 interpretation):** a capped plastic drinks bottle squeezed by hand is not pressurised in the safety-floor sense: the pressure exists only while the hand squeezes, is limited by hand force, is never stored, pumped or made by a reaction, and the printed diver is never the pressure boundary. Family rules: only a fizzy-drink plastic bottle, never glass; only hands squeeze it (never feet, a tool, or sitting on it); only tap water inside; nothing warmed; the syringe never goes on the bottle and is never blocked.
- **Small parts:** the divers are 74 mm long (not small parts); the bottle cap and any syringe tip cap are small: the grown-up keeps them. A snapped stem or a cracked piece is a small part: bin it at once and print a new diver.
- **Water (F16):** at the table on kitchen paper or newspaper, or at the sink; wipe spills at once; a wet floor is slippery. Grown-up beside the water for the whole session. Nobody drinks the water; empty the bottle and the jug at the end.
- **Magnets, batteries, blades, heat:** none.
- **Printing:** a grown-up job; ventilated room; children away from the running printer.
- **Story-world hazards the comic shows (page 2 names each):** a jug of water and a full bottle on the Hum Room table (a grown-up is in every water panel); the syringe (no needle, air only); page 12 shows Teo squeezing the bottle at the kitchen sink with a grown-up beside him. Every story scene with water deeper than a basin, a tool or a hazard shows a grown-up within reach.
- **Stop if:** the bottle splits or leaks at the cap, a diver cracks or its stem snaps, or a diver keeps losing air. Then the grown-up empties the bottle and takes the diver out; bin broken bits; print a new diver.
- **Younger children in the house (under 3):** a snapped stem or a cracked piece of a diver is a small part; bin broken bits at once and store the divers, the bottle cap and the syringe in a closed pot up high, out of reach.
- **Who does what:** You do: print, clear and test the divers, darken the rings, fill and cap the bottle, keep the cap and the syringe between uses, set the three divers at Try it 3 (both bands), put the divers in and take them out, empty everything. The child does: fills a diver with water and pushes air in at steps 5 and 9 (6–8 with a grown-up holding the diver), drops divers into the jug, counts rings and says "more" or "stop" at Try it 3, guesses, squeezes the bottle with both hands, races, records (fx-FL-3-4, P r4 #13).
- **Clean-up and keep:** pour the water away (the sink); let the divers fall out into a hand at the sink; dry them on paper; keep the three divers in a closed pot; the bottle goes in the recycling; broken bits in the bin.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze, fine classe terza e quinta: properties of air and water (air can be compressed, water hardly), "peso, peso specifico, pressione" (with FL-2); osservare e sperimentare sul campo.
- **NGSS:** 3-5 practices: planning and carrying out investigations (fair test, three runs); constructing explanations; developing and using models (the diver as a model of a fish's air bag, with care: real submarines pump water, they are not squeezed). 5-PS1-1 (matter made of particles too small to be seen: air can be squashed), as an extension only.

## 11. Licence provenance
- CAND-420: Bley et al., Univ. Münster, "Parametric 3D-printed Cartesian divers", https://arxiv.org/abs/2107.00950 (arXiv non-exclusive distribution licence, not in the allowed list; read for understanding only) and https://ar5iv.labs.arxiv.org/html/2107.00950; Sciencetoymaker diver instructions, https://sciencetoymaker.org/the-cartesian-diver/cartesian-diver-instructions/ (all rights reserved).
- **Outside sizes used by the CAD (Stage 2A):** needle-free syringe Luer slip tip about 4 mm: "Luer connector", Universität Bremen, Sedimentology & Geochemistry, https://www.sedgeochem.uni-bremen.de/luer%20connector.html (a fact; no text or geometry copied). Fizzy-drink bottle neck at least 21 mm inside (28 mm PCO 1881 / 1810 finish): Stage 1 design value, no public source read; not verified (Needs a human in `cad/print_notes.md`).
- **Redesign from concept: no geometry, text or images copied.** The source's glass bottle and syringe-pressurised bottle are not used; the bottle is plastic and squeezed by hand only. The diver geometry (solid bottom with a hole, ring stem) is original. The traditional name of the toy is used only in this research note, never in child-facing text.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** with a slow squeeze, the diver with the fewest rings showing (least spare air) dives first: diver 3 (1 ring), then diver 2 (2 rings), then diver 1 (3 rings, the hardest squeeze, may not dive for a 6–8 child); letting go, they all rise again.
- **Give-away list (`answer.tokens`):** "diver 3 dives first", "fewest rings ... first", "1 ring ... first / softest squeeze", "least air ... first", "then diver 2, then diver 1", "3 rings ... last / won't dive", and any picture of the race with one diver down and the others up before p9. **Mechanism tokens:** "bubble gets smaller", "air squashes", "water creeps in", "takes up less room", "spare air", "pressure", "compress", "water hardly squashes". Part names are neutral: diver 1, 2, 3 (dots). The words "spare air" are first said after the test (p9–11); before it the reading is only "rings showing".
- **What pages 6–8 may show:** the divers, the jug, the syringe pushing air in, the contrast trial (full diver on the jug bottom, big-bubble diver floating high), each diver floating with 3, 2 or 1 rings showing (the set-up, the same on p4), the capped bottle with three divers at the top and two hands squeezing with a "?" (the result hidden). Never a diver down and others up in the race, never the race order.
- **Story need:** Signora Rosa's soft squeeze cannot make Pia's fish dive. She wants a diver she can make go down and come back up. Only the race result tells which setting needs the softest squeeze (and the failures show that 0 rings will not come back up). Resolution p10: the children set Rosa's diver to 1 ring, "the fewest rings that still comes back", and her soft squeeze sends it down; she lets go and it rises. If the experiment is removed, nobody knows which setting to give her: the story cannot end.
- **Set-ups (before the test):** Rosa's soft squeeze (p3); "My hands are not strong any more" (p3); the rings on the stem and "count the rings above the water" (p4); the three divers showing 3, 2 and 1 rings (p4); "it must come back up too" (p3).
- **Guesses (p5, Guess-then-Go, each held by the guesser):** Mira: "My guess: diver 1. It is number one." (wrong; a number). Teo (drawing card B): "My guess: all at once! Same squeeze." (wrong). Pia: "My guess: diver 3. It sits lowest." (right; a surface reason: where it sits, not why). Rule 13: nobody explains the bubble before p9.
- **Recall sentence:** "The tube with the same pods floated when we made it bigger." (Mira, p4).

## 13. Measurement procedure and expected values
- **Rings showing (both bands):** start reference: the stem tip; end reference: the water surface in the jug; tool: the rings cut in the stem (3 mm apart), the Looker or eyes level with the water; the child holds nothing (the diver floats free); the child counts the rings above the water and says or writes the number. Aim for the waterline in the middle between two rings.
- **Setting a diver (the grown-up, both bands, at Try it 3; the child counts the rings and says "more" or "stop"):** under the water, turn the diver hole up and give it a little shake until no bubbles rise; pull the syringe to 3 ml of air; hold the diver upright under the water, put the syringe tip under its hole and push in about 2 ml; let go. Sinks? Push the plunger in a tiny bit, about half a line (one line is about 0.2 ml = about 2 rings; one ring is about 0.1 ml). Let go and count again. Too many rings? Under the water, tip it slowly from hole down towards lying flat; stop and turn it back hole down the moment one bubble comes out (fx-FL-3-4, K r4 #1). Repeat until the rings are right.
- **Fill rule (fx-FL-3-5, K r5 #5; D r5 #7):** the grown-up fills the bottle nearly full, to just below where it starts to narrow (step 1); with the divers in, adds water to where it narrows, then caps it tight (steps 12 and 24, pictured). At that level, in the named 1.5 L fizzy-drink bottle (Ø88 body, 58 mm shoulder, 21 mm neck bore: the bottle the figures draw), about 220 ml of air stays at the top (`model.py head_ml`; water depth 24.4 cm, `depth_cm`), the three 18 mm bodies float apart in the full width, and the 1- and 2-ring dives need about 14 and 22 ml pushed in (model; a firm two-hand squeeze assumed 25-60 ml), so both stay reachable; the 3-ring dive needs about 29 ml (the hardest). One rule replaces the two opposite rows ("squeezing does almost nothing" / "divers crowd"). Model estimate, not bench-tested.
- **The race (both bands; 9–12 three runs):** a grown-up carries each diver straight up, hole down, with a fingertip over the hole from the jug to the mouth of the bottle, then takes the finger away and lets it slide down the neck, hole down (fx-FL-3-7, K r7 #8, N r7 #16: a finger cannot follow it down a 21 mm neck), so the air cannot change during the carry (fx-FL-3-5, K r5 #4); never tip it: tipping changes its air (fx-FL-3-2, K r2 #3) and screws the cap tight; the child holds the bottle upright with both hands and squeezes slowly; says (or writes) which diver goes down first, second, third or not at all; lets go and watches them rise. 9–12 writes one row per diver and one column per run: rings showing, order in run 1, 2, 3.
- **Numbers the adult is told to expect** (Grown-up only, p8, as ranges; Stage 2A computes each from the CAD and model):
  - `air_start`: air to push in first, about 2 ml (CAD and model: 2.43 ml makes it just float; start lower and add; `cad/oracle.json` `air_start` 2).
  - `squeeze_order`: 1 ring first, then 2, then 3 (3 may not dive for a 6–8 child).
  - `rings_drop`: a gentle squeeze makes a 3-ring diver sit about 1 ring lower (CAD and model 1.2 for 5 kPa, `cad/oracle.json` `rings_drop` 1; supporting observation after the test).
- **Expected-result model:** `experiments/FL-3/model.py`, `experiments/FL-3/expected.md` (`$P tools/expect.py FL-3`). Verdicts (with the CAD's numbers): 1 ring vs 2 rings (neighbours, one run) 4.5 kPa vs 1.3 kPa noise, ratio 3.4, **clear**; 2 vs 3 rings 3.4, **clear**; same order over three runs 3.9, **clear**; 1 vs 3 rings (6–8 first and last) 6.8, **clear**; 1-ring diver rises from the bottom on release 5.5, **clear**; full diver sinks in the jug 8.1, **clear**; gentle squeeze lowers a 3-ring diver by about 1.2 rings 5.2, **clear**. Not relied on: whether a 6–8 squeeze reaches the 3-ring diver (0.5, not visible either way; the booklet says "it may not dive"). Effect size modelled, not bench-tested.
- **Needs a human (bench run, not done; fx-FL-3-4, K r4 #3):** the fit, the float and the dive above are model results. A human records, with three printed divers, in a named 1.5 L fizzy-drink bottle at the fill rule above: slicer grams and hours for the plate; the air (ml) that gives 1, 2 and 3 rings at rest in the jug; the rings showing at rest and under a gentle squeeze for each diver; the race order in three runs; whether the 1-ring diver rises from the bottom when let go; how many step-19/20 cycles and how many minutes it took to set the three divers (p2 and spec §7 say about 10 min). Until then p8 What to expect says "Model estimates, not a bench test". The same list is in `cad/print_notes.md`.

## 14. Page plan (every page planned at ≤ 85 % full; text pages leave about 10 % free for translation)
- **p1:** title, cover (Pia's bottle with the three numbered divers floating apart, hands on it, no race; fx-FL-3-5, D r5 #8), Explorer's Question, facts strip, POE icons.
- **p2 (required, by id):** whoswho, bom tiles (diver 1, 2, 3 with ×1), print_pack, needed_row, nice_row, printer_adult, clear_prints, test_fit, leak_test, mark_darken, set_divers_68, supervision, you_do, small_parts, keep_small, under3, inspect, bin_broken, stop_if, spill, water_plastic, squeeze_hands, syringe_air, story_hazards, nobody_drinks, essential_optional, pause_point, cleanup_keep, ask_dont_tell, explain_first, link_back. Optional: why fizzy-drink bottles (priority 1), decoration note (priority 2).
- **p3:** panels 1–4: Pia's fish dives and rises; Signora Rosa's soft squeeze does nothing; "My hands are not strong any more"; she asks for one that goes down and comes back up. names_p3.
- **p4:** panels 5–8: Ines asks what the squeeze does inside; she prints three divers (printing is a grown-up job); recall (Mira); rings on the stem, "count the rings above the water"; the three divers set to show 3, 2 and 1 rings, Ines beside the jug. Optional: Coil reaction (priority 1).
- **p5:** panels 9–12: the race question; Guess-then-Go, three guesses held by the guessers; fist-tap; hand-off. guess_first.
- **p6:** Get ready steps 1–5 (one action each, parts strip ×N, no characters, hand cut at the wrist): grown-up fills the bottle; fill the jug; fill a diver with water (hole up, a little shake); syringe 3 ml of air; push air in from below. "Each ring is a little mark on the stem" (ring_intro).
- **p7:** Try it 1 (contrast in the jug: full vs 5 ml of air, "What happens?"), Try it 2 (both in the bottle, squeeze; result hidden), if_it_doesnt_work box (all failure rows).
- **p8:** Try it 3 (set diver 1, 2, 3 to 3, 2, 1 rings; 6–8: a grown-up sets them), Try it 4 (race, slow squeeze, "Which dives first?", result hidden), 9–12 Logbook table with Mira's first row (rings only, order blank), What to expect (grown-up only, upside down). Optional: 9–12 repeat note (priority 1).
- **p9:** panels 13–16: Teo's over-full diver stays down, Pia's air diver won't dive, "Somewhere in between", they set them again; the race reveal (diver 3 first); Mira's rub-out beat ("What did it teach you?"), keeps both; Teo with the Looker: a gentle squeeze, the diver sits lower.
- **p10:** panels 17–20: Teo's why ("The squeeze makes the bubble smaller"); resolution: Rosa's diver set to 1 ring; her soft squeeze sends it down, let go, it rises; Next Pull.
- **p11:** congratulations, mark_map (circle 9), say_idea_first, why diagrams (two), why ≤ 2 sentences, 9–12 CER (say or write yours first), try_too_68 (choose a diver, make it stop in the middle), try_too_912 (choose the rings), show_someone with a grown-up by the water.
- **p12:** everyday life 4 tiles (fish air bag, submarine tanks with care, scuba diver's ears, a squeezed sponge vs a squeezed water bottle); activity J join-the-dots: find the diver in the bottle (kitchen sink, Teo's hands on the bottle, a grown-up beside him).

## 15. What depends on what
- Diver outside Ø18 (neck at least 21 mm assumed) → p2 neck fit line, p6 step figures, the neck failure row, `A1MINI_FITS` (bottle neck).
- Bottom hole Ø6 → p6 step 5 (syringe tip), `A1MINI_FITS` (syringe tip).
- Ring pitch 3 mm, stem Ø7, 5 rings → ml per ring, the kPa per ring in `model.py`, p4 / p6–8 ring figures, p8 What to expect, the 9–12 Try this too (rings 1–4).
- Solid PLA volume (10.03 ml, CAD) and density → the neutral air (2.43 ml), p6 step 5 "push in about 2 ml", p8 What to expect `air_start`, `model.py vp_ml`.
- Solid bottom 26 mm (the weight low) → the divers float upright in every picture (righting arm in `cad/oracle.json`), Try it 1's big-bubble diver upright, the "floats on its side" row.
- Air-space size (Ø13, holds 3.44 ml) → the big-bubble trial (5 ml fills it and the rest bubbles out of the hole; it floats with about 4 mm of the body out and needs about 42 kPa to dive: Try it 1), the "floats on its side" row.
- Dots 1, 2, 3 on the body → p2 bom tiles, p4 and p8 labels, choice cards A–C, `cad/parts.json`.
- Bottle fill level (fx-FL-3-5, K r5 #5: nearly full to just below where it narrows; with the divers in, add water to where it narrows, steps 12 and 24) → p2 Session day, p6 step 1, p7 step 12, p8 step 24, the merged "squeezing does almost nothing, or divers crowd" row, `model.py head_ml` 220 ml, `depth_cm` 24.4, figlib `water_z`.

## 16. What Stage 1 changed from the prepared spec, and why
- **Diver redesigned:** a ring stem (counted rings showing) replaces "float height" by eye and the depth-scale strip, which is removed (a part that did not earn its step: divers all start to sink at the top). The weight sits low (solid bottom with a hole) so the diver floats upright. Three divers, no spare (a lost or cracked diver is reprinted).
- **Variable read as rings, set with air:** the syringe pushes air in (measured, gentle) instead of trimming with water 1 ml at a time, which a 1–3 ml bubble cannot resolve. The words "trim" and "trimming" are not used in child text (pre-check: cutting verbs).
- **Clear plastic cup → a measuring jug** (HOME_KIT; the cup was not in it); **towel → paper** (HOME_KIT, lesson from FL-2).
- **Story need added:** Signora Rosa's soft squeeze (the prepared premise had no problem that only the result solves). The race order now decides the ending.
- **Guesses re-worded** to name an option with a surface reason (rule 13); Teo's "it shoots up" guess dropped (the hook already shows the fish dives).
- **Recall** of FL-2 rewritten as one descriptive sentence; "Like last week's tool" (a back-reference) and "adventure 1" removed.
- **Print:** 1.2 h / 22 g → about 1.6 h / 36 g (model estimate; solid divers are needed for the weight that the air balances). As built by Stage 2A: 1.2 h / 37 g (model estimate, §7); solid bottom 14 → 26 mm so that a full air space still floats upright.
