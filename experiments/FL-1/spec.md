---
exp_id: FL-1
code: FL-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "A Tornado in a Bottle"
tier: core
week: 8
arc: 2
branches_from: null
row: R02
bands: [6-8, 9-12]
difficulty: 2            # fx-FL-1-1 (judge P r1 #29, orchestrator decision): the middle value of three is a new skill for 9-12 here
session_minutes: {6-8: 30, 9-12: 42}
print_hours: 0.5
filament_grams: 13
source_candidates: [CAND-031]
licence_provenance: redesign-from-concept
status: built
---

# FL-1 — A Tornado in a Bottle

> Stage 1 (s1-FL-1, 2026-11-27) rebuilt this spec from the prepared one. Changes and why: (1) the story problem moved from a
> bath to Signora Rosa's upturned plastic bottles, because a bath is open to the air at the top and a swirl does not make it
> drain faster (judge M); (2) the small-hole connector and the fill-mark card were removed (parts as few as the concept allows:
> the same water is reused for every try, so the jug measures it once, and the 9–12 Try this too became "swirl the other way",
> which needs no print); (3) Pia's guess "what if the swirl makes a tunnel?" stated the mechanism (BUILDER rule 13) and is now
> "the same"; (4) the hook no longer shows a "hollow tunnel" before the test (rule 2); (5) Mira's worked example on page 8 shows
> only her no-swirl row (the GUIDANCE §4 numbers), because a filled swirl row before page 9 would give the answer; her swirl row
> (17 s) is revealed on page 10; (6) "room pressure throughout" was corrected: small pressure differences exist, made only by
> the weight of the water.

## 1. Concept
When water swirls as it leaves a bottle through one hole, it forms a tornado with an air tunnel down the middle, so air comes in while water goes out at the same time, and the bottle empties faster than when air and water take turns at the hole.
- **The one thing the child changes:** the swirl (none, or 5 smooth circles before holding still). The bottles, the water, the hole and the start stay the same.
- **6–8:** Without a swirl, water and air take turns at the hole ("glug, glug"); with a swirl, the water goes down round the edge and the air comes up the middle, so it pours without stopping.
- **9–12:** Water can only leave the top bottle as fast as air gets in to take its place. The tornado gives the two flows separate paths (air up the tunnel, water down round the edge), so the flow does not stop. Water spins faster as it moves in towards the hole, as a spinning skater does when pulling in their arms; that keeps the tunnel open.

Science note (judge M): the explanation is two flows sharing one hole, never "suction" or air that "wants" to get in. The joined bottles are sealed, but nothing is pumped, squeezed, heated or made by a reaction: the only pressure differences inside come from the weight of the water (at most about the weight of a 20 cm water column) and are gone when the water stops. The effect needs a container whose only way in for air is the hole the water leaves by (a bottle). An open bath or sink is not one: air reaches its surface from above, and a swirl does not make it drain faster (page 12 must not say it does).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | pours the water (the grown-up holds the jug steady if needed), wraps the tape, screws the connector and the empty bottle on, flips and watches; counts out loud until the top bottle is empty; three tries each way | the same, plus times each try with a phone and finds the middle value of each set of three |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 5 build steps (§14); Try it: no swirl first (3 tries), then with a swirl (3 tries); each try starts by flipping, so the water is never refilled | the same, with a 6-row table and the stop rule (not empty after 2 minutes: write "120+") |
| prediction form | pick a picture: A "swirl: quicker", B "swirl: slower", C "the same" | sentence + reason: "My guess: no swirl __ s, swirl __ s, because …" |
| why-it-works | contrast picture: glugging bottle (one big bubble at the hole, water waiting) vs tornado bottle (water round the edge, air tunnel up the middle) + ≤ 2 sentences | Claim–Evidence–Reasoning with the two middle values |
| 6–8 choice (changes the outcome) | Try this too: chooses 1, 3 or 5 circles and watches whether a tornado starts (one weak circle may give none) | Try this too: chooses ONE thing to change (the way round, the number of circles 1, 3 or 5, or half a litre of water), keeps the rest the same, predicts the middle value, times three tries and compares it with the swirl middle value (adult expectations per option on p2) |
| difficulty (P5.5) | 2 for the episode (one label): the 6–8 band only counts and compares | 2: the fair test with three tries and the middle value of three is introduced here (§3); no earlier episode taught it (MS-1 taught a fair comparison only) |
| show someone | chooses someone, asks them to guess first, then shows the tornado | shows their table to someone and explains why the middle of three is used |

**Worked example (9–12 Try it, page 8, before the child's own table).** Mira's no-swirl row only (GUIDANCE §4): 41 s, 38 s, 44 s → in order: 38, 41, 44 → the middle value is **41 s**. Her swirl row is covered by her hand ("next!") until page 10, where it reads 17 s, 15 s, 19 s → 15, 17, 19 → **17 s**. Her note: "Only the swirl changes. Same bottles, same water, same start: upright and still (with a swirl, after the circles). The middle of three skips one strange try." (fx-FL-1-2, judge R r2 #14: "odd" could be read as "odd number".)

## 3. Pedagogical devices used
- **POE:** guess which way empties sooner, count or time it, explain (since MS-1).
- **Guess-then-Go (named here):** Arc 2 opens with Teo naming the ritual and inventing the handshake: each child says a guess, then they tap fists and say "Go!" (`design/STORY_BIBLE.md` §5; used unnamed since MS-1).
- **Difficulty 2 (fx-FL-1-1, judge P round 1 #29):** the label follows the P5.5 scale for the hardest skill a band meets: the 9–12 band learns the middle value of three here, and no prior episode taught it (MS-1 taught only a fair comparison), so the episode is difficulty 2, not 1. The orchestrator carries the label to `content/map/stations.yaml`, `design/JOURNEY.md` and `release/INDEX.md`.
- **Fair test and repeated trials — introduced here** (GUIDANCE §4): change one thing (the swirl), keep the rest the same, repeat 3 times, take the middle value. Introduced with Mira's worked no-swirl row (§2) before the child fills their own table. Origin: NGSS practice "planning and carrying out investigations". The 6–8 band hears "try each way three times" and compares counts.
- **CER (9–12):** first time the evidence is a middle value of repeated tries.
- **Productive failure:** the no-swirl try glugs slowly and may stop; the reader meets it first in Try it (§6).
- **Dialogic prompts:** "What do you see at the hole?", "Where does the air go?", "What would happen if we swirled the other way?"
- **Guided discovery:** Arc 2 restarts with fully pictured steps.
- **Trail of discovery stamps:** since MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1: a fair comparison (the balance gave a fair answer only from a level start). Water arc entry.
- **Parts made here for later:** the bottle-neck thread design (printable 40° down-facing flanks, S/M/L) is reused for the MS-2 orifice caps (a design, printed new). The connector itself is not needed again.
- **Prerequisites for an optional entry:** not applicable (Core). Arc 2 can start here after MS-1. Side-quests FL+1 … FL+5 branch from here.

## 5. Episode premise
Arc 2 opens: Water Upstairs. Signora Rosa waters her fourth-floor balcony plants from big plastic bottles; tipped upside down, each goes "glug … glug" and takes so long that her arms get tired. The children join two bottles with a printed connector, and only their own tries show Rosa whether a swirl helps. Full premise: `content/FL-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model estimate, `expected.md`):** without a swirl, the water glugs: one big bubble at a time pushes up through the hole while the water waits, and it may stop for a while or for good. After 5 smooth circles and holding still, a tornado with an air tunnel forms within a few seconds and the water pours without stopping. About 1 litre through the 10 mm hole: with a swirl about 15 to 25 s; without a swirl about 35 s to 2 minutes, or it stops. Times vary with bottles and swirling; the family's own middle values are the result.
- **Designed expected failure (productive failure):** the no-swirl try is slow and jerky and may stop with a bubble stuck at the hole. Try it step 1 says "Try it: no swirl. Flip the bottles, hold them still and watch the hole" before any character panel, so the reader's own bottle glugs first. Page 9 then shows Pia's flip stalling and Teo thinking the hole is blocked; Teo looks through the Looker and sees the bubble. The If-it-doesn't-work box says only "It stopped? That counts. Write 'stopped' (or 120+). Flip back and wait until all the water is back in one bottle, then start the next try": it never says that a swirl rescues it (that would give the answer on page 8). The Story Return (p9) shows the swirl try and the tornado.
- **Stop rule (9–12):** not empty after 2 minutes: stop at 120 on the clock, or at a count of 120 for a child counting aloud (p7 "Stop at 120 (clock or count), write 120+"; judges K r4 #20, M r4 #31, N r4 #53), write "120+". Flip back and wait until all the water is back in one bottle, then start the next try (judge K r2 #2; K's "(or swirl)" is kept out of the child text on p7 and p8, because a swirl that empties the bottle is the answer before p9: FIXER template rule 3.2). The middle value of three still works with a "120+": a 120+ or stopped try counts as the slowest of the three.

| symptom | cause | recovery |
|---|---|---|
| Glug, glug … then it stops (no swirl) | a bubble sits at the hole; water and air take turns, then neither gets through (expected) | it counts as a result: write "stopped" (or "120+"); flip back and wait until all the water is back in one bottle, then start the next try (designed failure) |
| Reset will not drain: after a stall, flipped back, the water stays in the upper bottle | the same stall, now on the way back (a bubble sits at the hole) | "Stuck? Tip them a little until it glugs.": tip the joined bottles a little to one side until it glugs, then hold them upright again; no swirl is named before p9 (rule 3.2) (judge K r3 #2; p7 last paragraph and the p8 It stopped? row) |
| No tornado with the swirl | circles too weak, stopped too soon, the bottle twisted instead of moved round, or bottles tilted | hold the joined necks and move the top bottle round in small flat circles (do not twist it); look: is the water spinning? no spin: 5 more circles, a bit faster; then hold still and upright |
| Water drips, or air bubbles come in, at a neck | water creeps along the thread past the tape, or air leaks in there (the tape wrap is the seal; the lip does not seat, §7); an air leak lets air in without glugging, so a no-swirl try pours smoothly and the effect disappears (judge K r4 #6; p8 'Drips, or bubbles coming in at a neck?', p2 What to expect 'No glug without a swirl?') | unscrew, dry the thread, wrap 2 new turns of the stretchy plastic tape pulled tight (clockwise), on the thread only, starting just below the rim and never over it (judge K r3 #1; the band is the roll's 19 mm width, p6 steps 2 and 4), screw on firmly by hand; still drips: the grown-up prints connector S (tighter); on connector S, one turn of tape if two turns will not screw on (print_notes, Tape check) |
| Connector will not screw on | a tethered cap or its strip left on the neck; an older, taller neck (PCO 1810: a different pitch, it binds); or a tight print | first: is a cap or its strip still on the neck? a grown-up removes it (judge K r4 #5; p8 first check); then compare the two necks: an older, taller neck does not fit, use a fizzy-drink bottle of another brand (connector L cannot fix a different pitch, and two older necks look the same side by side); still stuck on that one too: the grown-up prints connector L (looser) |
| Times very different between tries (9–12) | stronger or weaker swirls; unclear start | the same 5 circles each time; start when upright, stop when the top bottle is empty; one strange try is why we use the middle value |
| A bottle squashes in or bends | squeezed, or a thin still-water bottle | hold by the joined necks, never squeeze; use two fizzy-drink bottles (stiffer) |
| Water spills | flipped away from the sink | always flip over the sink; wipe the floor at once |

## 7. Time
- **Printing:** about 0.5 h and about 13 g (model estimate from `cad/check_mesh.json`, no slicer: 12.7 g, 0.51 h), one connector (M) on one plate; S or L only if the test fit asks for it (see below). Replacement prints: S or L, only if the test fit asks: about 13 g, about 0.5 h each (12.7 g, 0.46 h as a single part, `check_mesh.json`; model estimate). Print pack: `dist/print/FL-1/` (bed_220mm: 1 plate; bed_180mm: 1 plate; `fit_variants.3mf` holds S and L).
- A1 mini: native fit (A1 mini: https://bambulab.com/en/a1-mini/tech-specs; the connector is 36 × 36 × 40.5 mm; `tools/cad_check.py`: every part fits 180 × 180 × 180 mm, 72 mm to spare). HUMAN_DIRECTIVES 15.
- **Fits with objects we do not print:** the connector's internal thread (both ends) fits the **PCO 1881** neck only: the common 28 mm fizzy-drink neck, single-start thread, pitch 2.7 mm, thread outside about 27.4 mm, root 24.2 mm. These nominal figures and the trapezoid thread-profile formula are adapted from **BOSL2** (`bottlecaps.scad`, `pco1881_neck` / `pco1810_neck`; Revar Desmera and BOSL2 contributors; **BSD 2-Clause**; https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad, read 2026-11-27), under its licence; no code was copied and the connector geometry itself is original (NOTICE.md, `research/url_ledger.csv`). They are not measured (`cad/print_notes.md`, Needs a human). The older, taller **PCO 1810** neck (pitch 3.18 mm) does **not** fit: it binds (`assembly_checks()`). Variants by diametral thread clearance (+0.15 bought-object compensation on each): S +0.30, M +0.50, L +0.70 (grooves 27.85 / 28.05 / 28.25 mm). A bottle screws in until the top of its thread meets the middle wall's cone; the lip then sits about 0.2 mm short of the cone, so the seal is the tape wrap on the thread: two turns of stretchy plastic electrical (PVC) tape, pulled tight. The lip cannot be made to seat on the cone first: the wall would have to narrow by 1.6 mm over the 1.7 mm between the thread top and the lip (≥ 43.3° from the axis), steeper than the 42° print limit of the down-facing cone, and a flat ledge would be a bridge (`fl_1.lip_seat_check()`; judge K round 1 #7). The tape seal is a model design, not bench-tested (print_notes, Needs a human). These fits never change in an A1 mini version (none is needed).
- **Family session:** 6–8: 30 min (≤ 45); 9–12: 42 min (≤ 60).
- **Adult prep:** 8 min on the day: rinse two bottles and peel the labels (5 min, can be done any day before), clear the sink (1 min), and the 2-minute test fit right after printing (screw the connector M onto an empty bottle; join both bottles with a little water and flip once over the sink to check for drips).
- **Tidy:** 5 min: empty, unscrew, rinse, leave to dry.
- **Sum:** 6–8: 8 + 30 + 5 = 43 min (cap 45). 9–12: 8 + 42 + 5 = 55 min (cap 60).

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| connector (M) | double internal thread (PCO 1881), one bottle each end; middle wall with one 10 mm hole (`HOLE_D`), cone-shaped on both sides; 12 smooth grip lobes outside; debossed letter M | 36 × 36 × 40.5 (as built) | PLA, about 13 g, about 0.5 h (12.7 g, 0.51 h, check_mesh.json; model estimate) (walls ≥ 2.0 mm under the thread; design load: 1 kg of water) | M printed; S (tighter) and L (looser) thread variants printed only if the test fit asks: about 13 g, about 0.5 h each (model estimate); the tape wrap is the seal |

Print constraints (as built, `cad/print_notes.md`): printed upright, no supports, no brim; the middle wall's underside is a 40° cone (no bridge); thread ridges' down-facing flank 40° from vertical; no words on the part (a debossed "S", "M" or "L" letter only); grip lobes smooth, top outer edge rounded 1.5 mm, bottom edge chamfered.

**Home kit, Needed**
- plastic bottles: 2 clear plastic fizzy-drink bottles, 1.5 L to 2 L, both with the common 28 mm (PCO 1881) fizzy-drink neck; plastic, never glass. Tethered cap (tied on by a strip)? The grown-up removes it, flush with the neck ring, so nothing sticks up above the ring under the thread; both caps away, out of reach (judge K r4 #5).
- water: about 1 litre of tap water.
- tape: stretchy plastic electrical (PVC insulating) tape, not paper tape and not plumber's PTFE tape, about 60 cm (two turns round each bottle's thread, about 35 cm, plus two new turns for a drip); a second session (Try this too on another day) needs about 35 cm more, since clean-up bins the wrap. It is a top-up (below), about EUR 1.20; the grown-up tears it. The seal is designed with this tape; the check is a model estimate (`cad/print_notes.md`, Fits and Needs a human).
- a clock or timer (a phone), 9–12 only; 6–8 counts out loud.

**Home kit, Nice to have**
- measuring jug: to pour exactly 1 litre (no jug? fill a 1.5 L bottle about two-thirds, or a 2 L bottle about half).
- food colouring: 2 drops, to see the tornado better.
- pencil: write the counts or times (or say them).
- journey map (A3, or 2 × A4): mark circle 7.
- coloured pencils or markers: the map and page 12.
- yoghurt pot or bag: keep the connector with the bottles.

**Top-up:** 1 roll of PVC electrical insulating tape, 19 mm × 10 m, EUR 1.19 incl. VAT (the stretchy tape that seals the thread; no home-kit tape is shown to seal a wet thread; the roll is reused in later water episodes). See `experiments/FL-1/topups.csv` and `release/topup_ledger.csv` (running total EUR 6.31 of 25). Booklet page 2: Needed "(top-up, about EUR 1.20)" and the Top-up line (judges B r2 #15, #16, R r2 #12). (The source uses bought washers or O-rings; this redesign seals with a tape wrap on the bottle thread: the lip stops just short of the printed wall, §7.)

**Test fit and the Week 1 coupon (judge A round 1 #30):** the Week 1 fit-gauge coupon (`print/fit_coupon/print_notes.md`) does not test a bottle neck, but if its free-fit holes came out one step smaller than the marble / straw / syringe nominal, the printer prints bores tight: try connector L first if M will not screw on; if one step larger, expect to need S.

## 9. Safety notes (feeds the Grown-up check)
| item | smallest dimension class | thin or loaded (inspect each session) | pinch or rotating point |
|---|---|---|---|
| connector (M, or S/L) | ≥ 30 mm (36 × 36 × 40.5 mm as built, M; S 40.3, L 40.8 tall; cad/check_mesh.json) | yes: threads and the middle wall, carrying 1 kg of water | none |
| plastic bottles ×2 | ≥ 30 mm | yes: cracks; a thin bottle can squash | none |
| bottle caps (taken off) | small object: about 30 mm across but only about 13 mm tall (not measured), so it can fit a small-parts test cylinder; adult-handled: the grown-up puts both caps away, out of reach; a tethered cap (tied to the bottle by a strip) is removed by the grown-up, twisted off or snipped with scissors, flush with the neck ring, so nothing sticks up above the ring under the thread (judge K r4 #5; p2 Any day before) | no | none |
| tape | adult tears it | no | none |
| water, food colouring (optional) | — | — | — |
| phone (timer only, 9–12) | — | — | — |

- **Rule 17:** no fire, mains, heat, lasers, mirrors, microbes or balloons. Ingredients: tap water and, optionally, 2 drops of food colouring; nothing is drunk; the water goes down the sink after use. Printing is a grown-up job, in a ventilated room, children away.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none; the phone is only a timer.
- **Rule 20 (pressure):** the joined bottles are sealed but not pressurised: they are joined at room pressure, nothing is pumped, squeezed, heated or reacted, and the water and air only change places. The small pressure differences inside come from the weight of the water alone. The connector carries 1 kg of water hanging from it (design load; the bench test in print_notes hangs twice that, 2 kg, for margin).
- **Rule 21 (small parts, tools):** every part is ≥ 30 mm. No tools and no cutting for the child; only the grown-up may snip a tethered cap's strip with scissors, before the session (judge K r4 #5). Bottle caps are small objects (about 13 mm tall): the grown-up puts both away, out of reach, and keeps them in the bag with the connector when under-3s are in the house. Hold the bottles by the joined necks with both hands, never swing them towards anyone; swirl over the sink, not near anyone.
- **Water (F16):** always over the sink (or a tray); the grown-up stays for the whole session, wipes spills at once (slippery floor), and the bottles are emptied after use.
- **Rule 22 (Grown-up check):** hazards: spills and a slippery floor; a heavy bottle (1 kg) if dropped (p2: "a wet floor is slippery. A full bottle weighs 1 kg: hold the joined necks with both hands", judge F r4 #2). Story world (p2, judge F r4 #1, GUIDANCE 7.3): the comic shows Signora Rosa's fourth-floor balcony (pp. 3, 10: children keep away from railings) and the courtyard rain barrel (p. 10: never alone near it); the p12 colouring scene is at the kitchen sink (no bath). You do: rinse the bottles, print, test fit, stay, wipe spills. The child does: pours, wraps tape, screws on, flips, swirls, counts or times. Under-3s in the house: connector and bottle caps in a bag, out of reach. Stop if a neck slips, the connector or a bottle cracks, or water keeps leaking: empty over the sink, then reprint or swap bottles. Clean-up and keep: empty, unscrew, rinse, dry; bin a cracked connector and reprint it.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze, *Oggetti, materiali e trasformazioni*: individuare proprietà di materiali come la fluidità; osservare e schematizzare fenomeni con aria e acqua; Matematica, *Dati e previsioni*: rappresentare e leggere dati (the middle value of three, 9–12).
- **NGSS:** planning and carrying out investigations (a fair test with repeated tries, K-2/3-5); analysing and interpreting data (the middle value); constructing explanations; developing models (the tornado as a model of two flows through one hole; with care: a weather tornado is spinning air, the bottle tornado is draining water).

## 11. Licence provenance
- Seed candidate CAND-031 (see `research/candidates.jsonl`; seed report part 1, source group 1); a printable interpretation was cited at https://www.printables.com/model/142832-tornado-tube, licence not verified (treated as not allowed). Nothing is adapted from it.
- **Redesign from concept: no geometry, text or images copied.** The joined-bottle vortex is a long-standing classroom demonstration; the printable thread (40° down-facing flank), the tape seal and the story are original. No brand or product name appears in the title or child-facing text.
- **Neck figures: BOSL2** (`bottlecaps.scad`, `pco1881_neck`, `pco1810_neck`), Revar Desmera and BOSL2 contributors, Copyright (c) 2017-2019 Revar Desmera, **BSD 2-Clause**, https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad (master branch, read 2026-11-27; LICENSE and bottlecaps.scad rows in `research/url_ledger.csv`; NOTICE.md attribution row). Adapted under its licence: the nominal neck figures (PCO 1881 thread_od 27.4, pitch 2.70; PCO 1810 thread_od 27.43, pitch 3.18; neck_d 26.19 mm) and the trapezoid thread-profile formula; no code copied. The connector geometry itself remains original (build123d, `cad/fl_1.py`, attribution line in its docstring).

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** with a swirl the top bottle empties clearly faster (about 15 to 25 s) than without one (about 35 s to 2 minutes, or it stops), because a tornado forms with an air tunnel in the middle, so air comes in while water goes out.
- **Give-away list:** "faster with a swirl", "the swirl won", "swirl made it quicker", "slower without", Mira's swirl numbers (17 s; 15, 17, 19), "air tunnel", "tunnel", "air comes up", "round the edge", "take turns", "hollow", any picture of the air tunnel or of the tornado bottle emptied first. Part names are neutral ("connector", "S", "M", "L").
- **Story need:** Signora Rosa's upturned bottles glug and take so long that her arms get tired (p3). Only the children's own tries show whether a swirl helps; on p10 Mira's middle values (41 s and 17 s) lead Pia to tell Rosa "Swirl it first!", Rosa swirls her bottle and it pours: "Empty already!" Without the result, nobody knows whether to tell her to swirl (Teo thinks it is slower, Pia thinks it is the same).
- **Guesses (p5):** Teo "My guess: swirl is slower. It goes the long way round." (wrong; surface reason, a drawing of a long spiral path). Pia "My guess: the same. Same water, same hole." (wrong; a "what if" thought cloud). Mira "My guess: no swirl 20 s, swirl 15 s." (right direction, a number; on p10 her 20 s was far too short; she starts to rub it out, Ines asks what it taught her, she keeps both). None of the reasons explains the mechanism; Teo first says it on p9, after seeing the bubble.
- **Recall sentence (p4, Mira):** "Fair needs a level start, like a balance." (fx-FL-1-2, judge E r2 #20: self-contained, no back-reference; said before "Change only the swirl", cause first, R r2 #60; one recall, rule 3.4; the adult link-back prompt is on p2).

## 13. Measurement procedure and expected values
- **6–8 (count):** start = the moment the bottles are upright after the flip (and, with a swirl, after the 5 circles, when the hands hold still); end = the top bottle is empty (no water above the connector). The child counts out loud, slowly; the grown-up holds nothing (the child holds the necks) or, for small hands, holds the bottom bottle steady on the sink floor. The child says the count; "say it or write it".
- **9–12 (time):** the same start and end (one start moment for both bands: upright and still; with a swirl, after the circles); one child holds the bottles, the other (or the grown-up, who runs it if no one else can; p2 "You do" and the p7 9–12 line) runs the phone timer and reads it to the nearest second; the child writes it in the 6-row table; not empty after 2 minutes: "120+".
- **Head start (judge K round 1 #42):** water already flows during the 5 circles (about 5 s), and those seconds are not counted; the p2 Grown-up check says so ("What to expect": the swirl try starts with a little water already gone; the gap matters more than the number), so the fair test stays honest (fx-FL-1-2, judges K/M/G/N r2).
- **Expected values (Grown-up check only, never in child text before p9):** `t_swirl_p05` ≈ 14 s and `t_swirl_p95` ≈ 25 s (written "about 15 to 25 s"), `t_noswirl_p05` ≈ 35 s (written "about 35 s to 2 minutes, or it stops"). From `model.py` (5th–95th percentile over the assumed ranges); Stage 2A copies them into `cad/oracle.json` after replacing the hole and head inputs with CAD values.
- **Expected-result model:** `experiments/FL-1/model.py`, `experiments/FL-1/expected.md`. Verdicts: 6–8, one try each way: ratio 4.5, **clear**; 9–12, middle value of three: ratio 6.7, **clear**; at the worst corner of the assumed ranges (fast glugging with a weak tornado) **not visible** (ratio 0.7–1.0): the open risk for the bench test, with the hole diameter (HOLE_D) as the lever. Try this too, 9–12 (one thing changed, judge C round 1 #27): the other way round: true difference 0, the child sees "about the same"; 1 or 3 circles: a weak swirl may give no tornado, then it is as slow as no swirl; half a litre: empties sooner either way (less water). The p2 Grown-up check gives the adult one line per option. Effect size modelled, not bench-tested.

## 14. Page plan
Plan every page at ≤ 85 % full (≈ 10 % free on text pages for translation).
- **p1** cover (required): title, adventure number, cover picture (two joined bottles over a sink, top bottle full, a "?" on it; no tornado, no air tunnel), Explorer's Question, facts strip (bands, difficulty, session time, print time and grams from `check_mesh.json`, builds on MS-1), POE icons.
- **p2** BOM + Grown-up check. Required: `whoswho`, `bom` (connector tile ×1, the S/L note), `needed_row`, `nice_row`, `print_pack` (dist/print/FL-1/, plate count), `printer_adult`, `clear_prints`, `test_fit`, `rinse_bottles`, `plastic_not_glass`, `hazards`, `not_pressurised`, `water_sink`, `supervision`, `small_parts`, `inspect`, `bin_broken`, `under3`, `roles`, `essential_optional`, `pause_point`, `cleanup_keep`, `ask_dont_tell`, `expect` (the model ranges and the 9–12 Try-this-too line), `helper_prompts` (guess prompt, let it surprise, explain first, link back to the balance, invite later recall). Optional: the food-colouring tip (the fizzy-drink bottle is now part of Needed, judge B round 1 #21).
- **p3** comic 1–4 (required): hook (Rosa on her balcony, bottles, "Glug … glug", "my arms get tired"), names spoken.
- **p4** comic 5–8 (required): the Hum Room, Teo wants to swirl right now, Ines asks back, Mira "each way three times", the recall line, Pia shows the printed connector.
- **p5** comic 9–12 (required): Guess-then-Go named and the handshake; the three guesses; the reader's **Guess first!** box (A/B/C pictures; 9–12 sentence line); hand-off.
- **p6** build (required): steps 1–5, one action each, parts strip with ×N: (1) pour 1 litre into one bottle; (2) wrap 2 turns of tape round its thread; (3) screw the connector on; (4) wrap tape round the empty bottle's thread; (5) screw the empty bottle into the connector. Grown-up alternative on each step.
- **p7** Try it (required): `try_first` (no swirl, flip, hold still, watch the hole), count or time; flip again for the next try (three tries); then with a swirl (5 circles, hold still); the 6–8 count boxes; the 9–12 `stop_rule`. Pictures hide the result (the bottles' water levels drawn with a "?").
- **p8** (required): `if_it_doesnt_work` box (all failure rows), the 9–12 Logbook with `worked_example` (Mira's no-swirl row only) and the child's 6-row table, clean-up. (`expect` moved to p2 by the stage-4 pre-review: the 9–12 child writes the guess on page 8 before the test.)
- **p9** comic 13–16 (required, reveal): Pia's flip stalls, "It's blocked!", the Looker shows the bubble ("Air is coming UP!"), the swirl and the tornado pouring.
- **p10** comic 17–20 (required): Mira's table (41 s / 17 s), her rub-out beat (keeps both), Rosa "Swirl it first!" … "Empty already!", `next_pull` ("Next time: the rain barrel.", Teo: "Float, sink … or in the middle?").
- **p11** (required): `mark_map` (circle 7, the stamp: a tornado with an arrow up the middle), The science of a bottle tornado (two diagrams, ≤ 2 sentences from `science_statements`), Try this too (6–8: 1, 3 or 5 circles; 9–12: choose ONE thing to change, predict the middle value first), `show_someone`.
- **p12** (required): 4 everyday tiles (the plughole tornado in a sink, a big water container's (jerry can's) air hole that lets it pour smoothly, a weather tornado is spinning air, pouring a big bottle at a party: swirl it), activity K (colour the kitchen scene, a story scene at Signora Rosa's kitchen sink: Signora Rosa, the grown-up, stands right beside Teo, within reach; Teo holds the joined bottles by the necks over the left basin, above the worktop; in the right basin a little tornado spins at the plughole and Pia points at it, Mira times it with the Logbook, Coil on the worktop edge; tiles, tea towel, tap; fx-FL-1-2, judge F r2 #1, GUIDANCE §3.1 supervision; fx-FL-1-4, judge F r4 #1: moved from the bath to the sink so the scene models p2's "Over a cleared sink, always" and shows no bath), credit. Tile 4 says "over a sink" and its stream goes into the sink (F r2 #32, D r2 #43).

## 15. What depends on what
| quantity | used in |
|---|---|
| HOLE_D (10 mm, as built) | model.py inputs, expected.md, p2 expect line (Grown-up check), p11 science figure, spec §6 and §8, premise |
| thread clearance S / M / L (Stage 2A) | p2 test fit, p8 fix box (S drips, L won't screw on), print_notes Fits table, spec §6 |
| connector size (36 × 36 × 40.5 mm as built, M; S 40.3, L 40.8 tall; cad/parts.json) | p2 tile, p6 step figures, spec §8 and §9 (≥ 30 mm), A1 mini line |
| check_mesh.json grams and hours (as built: 12.7 g, 0.51 h with the plate overhead; model estimate) | p1 facts, p2 printed line, spec front matter, premise header |
| model results t_swirl_p05/p95, t_noswirl_p05 | p2 expect line (Grown-up check; on p8 until stage 4), spec §6 and §13, contract measurements |
| Mira's numbers (41, 38, 44 → 41 s; 17, 15, 19 → 17 s) | GUIDANCE §4 (no-swirl row), p8 worked example (no-swirl row only), p10, premise |
| 5 circles | p7 Try it, p8 fix box, p11 Try this too (1, 3 or 5), spec §6 |
| 2-minute stop rule (120+) | p7, p8 table, spec §6 |
