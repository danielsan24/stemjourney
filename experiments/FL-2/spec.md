---
exp_id: FL-2
code: FL-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Float, Sink or Hover?"
tier: core
week: 9
arc: 2
branches_from: null
row: R02
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 55}
print_hours: 2.05
filament_grams: 68.0
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-149]
licence_provenance: redesign-from-concept
status: prepared
---

# FL-2 — Float, Sink or Hover?

> Stage 1 (s1-FL-2, 2026-11-27) rebuilt this spec from the prepared one. What changed and why is in §16. Every number
> here is a design value or a model estimate (`experiments/FL-2/model.py`, `expected.md`); Stage 2A replaces each with
> the CAD's value (`cad/oracle.json`, `check_mesh.json`).

## 1. Concept
Whether a sealed thing floats or sinks depends on its weight compared with its size: with the same weight inside, making it bigger can turn sinking into floating.
- **One variable:** the size of the tube (the cap slid in or out along a printed ml scale). The weight stays the same: the same two sealed pods every time (fair test).
- **6–8:** Same pods, bigger tube: it floats. The water pushes up harder on a bigger tube, because a bigger tube pushes more water aside.
- **9–12:** Under water, the water pushes up with the weight of the water the tube pushes aside, about 1 g for every ml of the tube's outside size. So the tube sinks when its grams are more than its ml and floats when they are fewer. It changes over near the mark where the ml equal its grams; there it sinks or rises only slowly ("nearly hover").

Science note (judge M): the tube changes **volume** (the cap) while the **mass** stays fixed (sealed pods). "1 ml of water weighs about 1 g" holds for tap water to about 0.3 % at room temperature. A true hover needs mass and volume equal to well under 1 g; for a rigid sealed tube it is neutrally stable but practically impossible to set; the 2 ml marks cannot set that, so the booklet calls the slow drift near the change-over "nearly hover" and never promises a still hover (model: 1 g from the switch the tube still drifts about 10 cm/s).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | drops in the two pods, slides the cap in, tapes the seam (6–8: the grown-up may tear and wrap the tape; the child presses it flat), lowers the tube into the water, then slides the cap out to the top mark and tests again; chooses which mark to try next in the nearly-hover hunt (6–8: a grown-up may set the cap on the mark; the child chooses it) | the same, plus weighs the tube on the kitchen scale, reads the ml at the cap edge, fills the Logbook table, and finds the two marks where sinking changes to floating (tests each of them twice) |
| reading | read-aloud by the adult | reads alone |
| steps the child does | pods in, cap on, cap in, tape, lower, watch; untape, cap out, tape, lower, watch | the same, plus weigh, read the mark, write the row, step the cap 2 marks at a time |
| prediction form | pick a picture for the cap-out test: float / hover / sink (cards A, B, C) | sentence + reason: "With the cap out at __ ml and the tube at __ g, it will __, because __." |
| why-it-works | contrast picture: the same two pods in a short tube (sinks) and a long tube (floats), bigger up-arrow on the long one, + ≤ 2 sentences | Claim–Evidence–Reasoning using the Logbook table (grams, ml at each mark, sink or float, the change-over marks) |
| 6–8 choice (changes the outcome) | chooses the next mark in the hunt (a higher or a lower number); the mark chosen decides whether it sinks or floats | chooses the step size and which two marks to repeat |
| show someone | chooses a mark, sets it, and asks someone to guess float, hover or sink before lowering it | shows the table and explains why the long tube floats with the same pods |

**Difficulty 1 (P5.5 rule; fx-FL-2-2, judge P r2):** the 6–8 child drops in sealed pods, slides one cap and watches; the 9–12 scale reading is ruler-like (read the number at an edge) and is taught on page 6 before it is used; the hunt is guided discovery with a sinks / floats result, not a new measuring device. FL-1 is difficulty 2 because its 9–12 band meets a new skill there (the middle value of three tries); here the repeat is two tries of a sinks / floats result, a skill already met, and no new skill is introduced, so the label stays 1.

## 3. Pedagogical devices used
- **POE:** p5 Guess-then-Go (predict), Try it p7–8 (observe), p9–11 (explain). Since MS-1.
- **CER (9–12):** p11, evidence is the Logbook table, reasoning compares grams with ml. Since MS-1.
- **Productive failure:** the nearly-hover hunt (p8): Mira sets the "exact" mark and it still drifts; a tube that only just floats sinks after a minute or two because water creeps in at a badly pressed seam. Try it says "try it" before the characters' panel; the fix (press the tape flat all round; hover means almost exactly equal) is in the If-it-doesn't-work box and the Story Return. Helper tip: ask "Did it stay in the middle?"
- **Dialogic prompts:** "What did we change: the weight or the size?" "What would happen if we pull it out one more mark?"
- **Fair test and repeated trials (since FL-1):** the same two pods every time, only the cap moves; 9–12 tests each change-over mark twice before writing it down (a repeat of a surprising result, not a middle value: the result is float or sink, not a number).
- **Guess-then-Go (since MS-1):** each child says a guess, fist-tap, "Go!".
- **Guided discovery:** the nearly-hover hunt is partly open ("find the marks where it changes").
- **Trail of discovery stamps:** since MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1: weighing and checking the zero of a scale (9–12 weighs the tube on the kitchen scale after checking it reads 0); sealed coins as weights. FL-1: the fair test, one change at a time.
- **Prerequisites for an optional entry:** not applicable (Core).

## 5. Episode premise
In the courtyard rain barrel, Teo's sealed toy submarine hovered halfway down; the next day it lies on the bottom and it cannot be opened. The children print a tube whose size they can change while its weight stays the same, to find out whether only the weight decides. Full premise: `content/FL-2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model estimate, `expected.md`):** the finished tube with both pods weighs about 160 g (the adult sets it). Cap in: outside size about 140 ml, it sinks to the bottom quickly (about 20 g too heavy). Cap out at the top mark: about 180 ml, it rises and floats with the cap's top above the water (about 20 g to spare). Between, it changes over near the mark equal to its grams: about 155 to 165 ml. Near that mark it sinks or rises slowly (a few cm per second) and still ends at the bottom or the top within a second or two; it never stays still in the middle. No water is ever put inside the tube.
- **Designed expected failure (productive failure):** the nearly-hover hunt. Set to the mark equal to its grams, the tube drifts up or down instead of staying put, and a tube that only just floats sinks after a minute or two if the tape seam is not pressed flat (water creeps in: heavier, same size). Try it first: "Try it: find the mark where it stays in the middle" comes before the characters' panel, so the reader's tube drifts first; then Mira's careful setting drifts too, and Teo with the Looker spots the trickle at the seam. Recovery (If-it-doesn't-work box and Story Return, not in the step text): lift it out, dry it, press the tape flat all round, try again; hover means almost exactly equal, which is why it is rare.

| symptom | cause | recovery |
|---|---|---|
| It only just floats, then sinks after a minute | Water creeping in at the tape seam (designed failure) | Lift it out, dry it, peel the tape, put a new turn of tape on and press it flat all round; try again |
| It goes down or up only slowly, then stops at the bottom or the top (it never stays still in the middle) | Grams and ml nearly equal: a still hover needs them equal to a tiny part of a gram (designed failure) | That is normal near the change-over: say what it did at 15 (sinks slowly or floats slowly) and find the two marks where it switches from sinking to floating (p8, under the Logbook; fx-FL-2-3) |
| Cap won't slide on (too tight) — fit variant | Printer makes the bore small | Ask a grown-up to print the L cap |
| Cap slides down by itself (too loose) — fit variant | Printer makes the bore large | One turn of tape round the tube under the cap edge (adjustable shim), or ask a grown-up to print the S cap |
| Tube floats tipped over | Both pods not at the bottom; air in the cap end tips it | Push both pods down to the bottom before the cap goes on; tipped is still "floats" |
| Bubbles stick to the tube and lift it | Air trapped on the printed ridges | Tap it gently under the water |
| Water inside the tube when it comes out | Seam not sealed, or a leaking wall | Dry it; new tape pressed flat; if it still leaks with good tape, a grown-up reprints the tube with the leak-test fix (flow +5 %, slower walls) |
| (9–12) Numbers and result disagree | Mark read away from the cap edge, or the scale not at 0 | Read the number right at the cap edge, at eye height; check the scale shows 0, then weigh again |
| A pod feels wet, or its lid moves when tugged (a gentle rattle is only the loose coins: that is fine) | Glue ring not complete | Stop; give the pod to the grown-up; it is not used until resealed |
| (grown-up) At the top mark it still sinks | Water inside the tube, the cap edge not on 180, or the tube too heavy | Dry it and new tape; check the cap edge is on 180; the grown-up weighs the dry tube: over about 170 g, new pods with fewer coins (another day: the glue dries overnight). Told to the adult only (p8 grown-up box, upside down), so the child does not learn the result before the test |

## 7. Time
- **Printing (model estimate, no slicer; Stage 2A as built, `cad/fl_2.py`; fx-FL-2-2, judge A r2: the tube and cap are printed at 100 % infill, so they are estimated solid, mesh volume × 1.24 g/cm³, `oracle.json` `part_g_estimate`; pods and lids from `cad/check_mesh.json`):**
  - tube: Ø 46 × 75 mm, 2.0 mm wall and 2.0 mm floor (wall loops 5, infill 100 %, for water-tightness), scale cut 0.6 mm deep with a 0.6 mm inner pad behind it → 30.1 g, 0.84 h
  - cap M: Ø 50.4 × 40 mm, bore 46.45, 2.4 mm closed top with the letter M cut in (wall loops 5, infill 100 %) → 19.8 g, 0.56 h
  - pod 1, pod 2: Ø 36 × 28 mm, 1.2 mm wall, number cut into the bottom → 6.5 g, 0.18 h each
  - lid ×2: Ø 36 × 4 mm (1.6 mm flange, hollow plug) → 2.5 g, 0.07 h each
  - plate overhead 0.15 h. **Total 68.0 g, 2.05 h** (`oracle.json` `printed_g_estimate`, `printed_h_estimate`; design target ≤ 72 g / 3.6 h: 6 % headroom on grams). The stock-infill volume model (`check_mesh.json`) gives 61.5 g / 1.87 h; it under-counts the solid tube and cap. **One plate** on the 220 mm bed; whole plate: wall loops 5, sparse infill 100 %, shells ≥ 10, seam back. S and L caps are test prints only if the M cap does not fit (19.5–20.2 g, 0.56 h each).
  - **Replacements (not in the totals):** a new tube (30.1 g, 0.84 h) if it leaks; new pods with more or fewer coins (page 7 / page 8 grown-up box): pod 1 + pod 2 + 2 lids, 18 g, 0.5 h, glued the evening before.
- **A1 mini: native fit** (every part ≤ 50.4 mm across and ≤ 75 mm tall; `tools/cad_check.py` all parts fit, 1 plate in `dist/print/FL-2/bed_180mm/`).
- **Fits with objects we do not print:** coin bore Ø 33.6 mm inside each pod (coins up to 32 mm across; about 45 g per pod is needed; a 23.8 mm stack of 20-cent euro coins, 5.74 g and 2.14 mm each, holds about 63 g; 5- and 10-cent coins reach about 50–56 g; only 1- and 2-cent coins are too light per mm); the cap's bore over the tube is printed-to-printed (S/M/L 46.35 / 46.45 / 46.55 mm over the Ø 46.0 tube); tape shim 0.04–0.13 mm.
- **As built (`cad/oracle.json`):** cap in reads on the 142 tick (outside size 141.9 ml); the top mark is the long 180 tick (179.9 ml, cap travel 22.9 mm, 14.7 mm overlap kept); target weight 160 g (the adult aims for 157 to 163 g, `coins_g_window`); coins about 91 g in all (model estimate, `coins_g_total`); change-over about 155 to 165 ml; height 77 mm cap in, 100 mm cap out.
- **Family session:** 6–8: 35 min + 5 min tidy = 40 min (≤ 45). 9–12: 50 min + 5 min tidy = 55 min (≤ 60).
- **Adult prep:** about 25 min, outside the session: right after printing, clear the prints, test fit the cap (2 min) and leak-test the empty tube (3 min); the evening before, darken the marks (3 min), fill the pods with coins to the target weight on the kitchen scale and glue each lid with a full ring (10 min, then dries overnight); on session day wrap each pod in cling film and one turn of tape (3 min), tug every lid, fill the sink.
- **Sum:** 6–8: prep 25 (adult, before) + session 35 + tidy 5 = 65 min of adult time; the child's sitting is 40 min ≤ 45. 9–12: 25 + 50 + 5 = 80 min of adult time; the child's sitting is 55 min ≤ 60. Pause point: after Build it, before the water.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| tube | closed-bottom tube with a flat foot; an outside-size scale in ml cut 0.6 mm deep (a tick every 2 ml, numbers every 10 ml from 140 to 180, the long 180 tick is the top mark); no words | Ø 46 × 75 | PLA, wall loops 5 and infill 100 % (2.0 mm wall, 2.0 mm floor), for water-tightness | — |
| cap | closed-top sleeve that slides over the tube; its lower edge is the read line; pulled up no further than the top mark (14.7 mm overlap kept); size letter cut into the top | Ø 50.4 × 40 | PLA, wall loops 5 and infill 100 % | S/M/L bore 46.35 / 46.45 / 46.55 (one 0.10 mm step apart, `CAP_FREE`; a printed-to-printed fit, so no coupon ladder applies: the 2-minute test fit chooses the cap); tape shim as the adjustable feature |
| pod 1, pod 2 | coin holder, number 1 or 2 cut into the bottom (two files, `pod_1` and `pod_2`); made heavy by the adult, lid glued, wrapped in cling film and tape | Ø 36 × 28 | PLA, 1.2 mm walls | — (coins sit loose inside the 33.6 mm bore) |
| lid ×2 | closes a pod; hollow plug glued in with a full ring | Ø 36 × 4 | PLA | — (0.40 mm glue gap, glue fills it) |

**Home kit, Needed** (HOME_KIT names)
- **coins**: about 91 g in all (model estimate, `oracle.json` `coins_g_total`), about half in each pod, until the whole tube reads 157 to 163 g on the kitchen scale; coins 22–32 mm across (for example 20-cent euro or larger: the booklet's simple rule; only 1- and 2-cent coins are too light per mm of stack). Pods full but the tube still under 157 g: heavier coins (1 or 2 euro) or steel **washers** (home kit). Adult only, sealed into the pods for good: about 16 × 20-cent coins, about 3.20 EUR (more with larger coins).
- **a kitchen scale**: 1; the adult sets the weight; the 9–12 child weighs the tube.
- **tape**: clear plastic sticky tape, about 2 m (one turn each time the cap moves), so the mark at the cap edge reads through it (fx-FL-2-2, judge K r2); not paper masking tape (water soaks through) and not opaque tape (it hides the mark). Whether one pressed turn keeps the water out for 15 minutes is not bench-tested (print_notes **Needs a human**); FL-1's PVC electrical tape seals wet threads but is opaque, so it is not used on the read line here.
- **paper** (kitchen paper or old newspaper): a few sheets; dries the tube and the cap edge before each new turn of tape (Try it step 14: cap off, tip out any water, dry, cap back on; fx-FL-2-3, judge K r3 #2), and goes under the bowl or sink edge (spills: wipe them at once). No towel is needed (fx-FL-2-2, judges B, F, N).
- **white glue**: a few drops (adult, pod lids).
- **cling film**: 2 small pieces (adult, wraps the pods).
- **water**: the kitchen sink (or a plastic washing-up bowl) filled about 15 cm deep (deeper than the tube is tall); never a glass bowl. The Needed tile says "water: the sink, about 15 cm deep".

**Home kit, Nice to have**
- pencil (write the guess, or say it)
- (paper is Needed above; the Logbook table is in the booklet)
- markers (darken the marks)
- the A3 journey map (mark circle 8)
- coloured pencils or markers (map and page 12)
- yoghurt pots (store the pods)

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)

| item | smallest dimension class | thin or loaded (inspect each session) | pinch / rotating |
|---|---|---|---|
| tube | ≥ 30 mm (Ø 46 × 75) | yes: the wall and floor (a crack leaks) | none |
| cap S/M/L | ≥ 30 mm (Ø 50.4 × 40) | yes: the lower edge (a crack leaks) | none |
| pod 1, pod 2 (one each) | ≥ 30 mm across (Ø 36, does not fit a small-parts tester) | yes: the lid's glue ring (tug test) | none |
| lid ×2 | captive in pod (glued, wrapped) | with the pod | none |
| coins | adult-only (small parts), sealed in the pods | — | — |
| tape, cling film, glue | adult handles glue and cling film; the child tears tape (6–8: the adult may tear and wrap it; the child presses it flat) | — | — |
| kitchen scale | adult's; 9–12 child reads it | — | — |
| water in sink or plastic bowl | supervised; about 15 cm deep | — | — |

- **Rule 17:** only tap water; nothing is drunk (page 2: "nobody drinks it"); no water is put inside the tube. Printing adult-only, ventilated.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none.
- **Rule 20 (pressure):** the tube is closed with tape at room pressure; it is never pumped or squeezed; 15 cm of water is about 1.5 % of air pressure.
- **Rule 21 (small parts):** coins are small parts: the adult loads them, glues each lid with a full ring (dried overnight) and wraps each pod in cling film and tape; the child only handles sealed pods (Ø 36 mm). The adult tugs every lid before the session and keeps any loose pod. All printed parts are ≥ 30 mm across. No tools, no cutting, sanding or blades.
- **Water (F16):** the adult stays for the whole session beside the filled sink or bowl; spills are wiped at once; the water is let out straight after.
- **Rule 22 (Grown-up check):** hazards: standing water (stay; empty after), coins (adult-sealed), wet floor (paper under the bowl or sink edge, wipe spills at once). Rain barrel, bucket or pond (the story's barrel): a grown-up is always beside open water, children never lean in or fish things out, lid on afterwards. Younger children in the house: never leave the filled sink or bowl; keep the pods in a closed pot out of reach. Check before every session: tube and cap for cracks, pod lids by a tug; a broken bit goes in the bin at once and the part is reprinted. Clean-up: let the water out (nobody drinks it), used tape strips in the bin, dry the tube and cap open, keep tube, cap and pods in a pot for later. Stop signal for a pod: it feels wet or its lid moves when tugged (not a rattle: the coins sit loose, so every sealed pod rattles a little).

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: "individuare … concetti scientifici quali: dimensioni spaziali, peso, peso specifico, forza…"; observing floating and sinking with simple instruments.
- **NGSS:** 3-PS2-1 (balanced and unbalanced forces: the weight and the push of the water); planning and carrying out investigations (one variable at a time); analysing data (9–12 table); using mathematics (grams vs ml); constructing explanations; 5-PS1-3 (identifying materials by properties) as a secondary link.

## 11. Licence provenance
- CAND-149 (seed): "Archie: tool for Archimedes' principle", https://www.printables.com/education/478763-archie-tool-for-archimedes-principle — licence not verified (treated as not allowed).
- **Redesign from concept: no geometry, text or images copied.** The idea of changing volume with mass held fixed is redesigned with an original sliding-cap tube, a printed ml scale and sealed coin pods.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** with the same two pods inside, the tube sinks with the cap in and floats with the cap out: a bigger size for the same weight makes it float (9–12: it changes over near the mark where its ml equal its grams).
- **Give-away list (child-facing, before p9):** any picture or text of the cap-out tube floating or of the change-over; "bigger floats", "size decides", "not only the weight", "heavy for its size", "pushes more water aside", "grams vs ml", "1 g per ml", "Archimedes". Parts carry neutral names (tube, cap, pod 1, pod 2; marks are numbers). Pages 6–8 show the cap-out test with the result hidden (the tube in the hand above the water, a "?").
- **Story need:** Teo's sealed submarine sank and cannot be opened or made lighter. Only the cap-out result (same weight, bigger, floats) tells the children what to do: make it bigger without making it heavier. Pia's "just in case" little plastic bottle (closed, empty), shown in her pocket on p3, is taped to it, and it comes up (p10). Teo's leaky seam in the hunt explains why it sank: water crept in through a crack, heavier, same size. Without the result, the children's own plan is "take weight out", which they cannot do, and the story ends with "it broke".
- **Guesses (p5, about the cap-out test):** Teo: "My guess: it hovers, like my submarine did!" (wrong). Mira: "My guess: it sinks again. Same pods, same weight." (wrong; rub-out beat p9, she keeps both lines). Pia: "My guess: it floats. Long boats float!" (right, with a surface reason).
- **Recall sentence (p4, Mira):** "A balance goes down on the heavier side." (MS-1; no number, no title.)

## 13. Measurement procedure and expected values
- **Weight (9–12):** the child checks the kitchen scale shows 0, puts the dry tube (both pods in, cap on, taped) on it, reads the grams and writes them. Expect: about 160 g (the adult's target; glue and tape add 1–2 g).
- **Size (both bands; numbers 9–12):** start reference: the cap's lower edge (the read line); scale: the numbers cut 0.6 mm deep into the tube (ml of the whole tube's outside size). The child holds the tube upright at eye height and reads the mark at the cap edge; 9–12 writes it. Cap in: about 140 ml. Cap out (top mark): about 180 ml.
- **Test:** the child lowers the tube into the water upright, lets go, counts to 15 and says where it is at 15: on the bottom "sinks", at the top "floats"; if it went there slowly, so you could watch it move, it adds "slowly" (fx-FL-2-3, judge K r3).
- **Change-over (9–12):** from cap in, the child chooses the step (1, 2 or 5 small marks, 2 ml each), tapes, tests; when the result changes, goes back between the two marks; chooses two marks and tests each twice (the result is sinks or floats, so two tries check it). Write "sinks at __ ml, floats at __ ml". Expect: between about 155 and 165 ml, near the tube's grams.
- **Numbers the adult is told to expect (Grown-up check, p8, as ranges):** `mass_total` 160 g (± 3); `v_in` about 140 ml (± 4); `v_out` about 180 ml (± 4); `switch` about 155–165 ml. Stage 2A computes every one from the model (`cad/oracle.json`); none is typed.

**Expected-result model:** `experiments/FL-2/model.py` → `experiments/FL-2/expected.md` (`$P tools/expect.py FL-2`). Verdicts: cap in sinks: **clear** (ratio 5.7); cap out floats: **clear** (6.6); cap in vs cap out with the same pods: **clear** (8.7); the change-over lies inside the scale: **clear** (5.8). The switch-vs-grams row is "not visible" by design (the claim is that they are equal; its spread, about ±3 ml, sets the stated range). True hover is not promised: 1 g from the switch the tube drifts about 10 cm/s. Effect size modelled, not bench-tested.

## 14. Page plan (every page planned at ≤ 85 % full)
| page | required | optional (priority) |
|---|---|---|
| 1 | title, cover picture (the tube held above the barrel, cap position hidden by a hand), explorers_question, facts strip (bands, difficulty 1, 40/55 min, about 2.05 h / 68 g (model estimate), builds on: weighing, the fair test), POE icons | — |
| 2 | whoswho (Mira, Teo, Pia, Ines, Coil), bom tiles (tube, cap, pod 1, pod 2, lid ×2), printed line (`dist/print/FL-2/`, 1 plate on the 220 mm bed; also plates for a 180 mm bed), needed_row, nice_row, supervision, essential_optional, pause_point, printer_adult, clear_prints, test_fit, leak_test, mark_darken, coins_sealed, tug_lids, small_parts, under3, inspect, bin_broken, water_plastic, cleanup_keep, ask_dont_tell (with helper prompts and link-back prompt) | decoration note (3), S/L print time (2), why 160 g (1) |
| 3 | 4 panels: rain barrel, submarine on the bottom, "sealed", Pia's pocket bottle; names spoken | — |
| 4 | 4 panels: Hum Room, Ines's question, recall (Mira), cap-in baseline sinks "like the submarine"; same pods setup | Coil reaction (1) |
| 5 | 4 panels: Guess-then-Go, three guesses held by the guessers (cards A float / B hover / C sink), hand-off; guess_first box | — |
| 6 | Build it: steps 1–5 (pod 1 in, pod 2 in, cap on, cap pushed in, tape the seam), parts strip ×N | 9–12 weigh step (1) |
| 7 | Try it 1 (cap in, lower, watch; read the mark), Try it 2 (untape, cap to the top mark, tape, lower, watch: result hidden), if_it_doesnt_work box | — |
| 8 | Try it 3 nearly-hover hunt ("try it" first), 9–12 Logbook table with Mira's first row (140 ml, 160 g, sinks), Grown-up expect box (ranges), rest of if_it_doesnt_work | 9–12 repeat note (1) |
| 9 | 4 panels: reveal (cap out floats), Mira's rub-out beat (keeps both), Teo's guess vs hover, the hunt drifts | — |
| 10 | 4 panels: Teo spots the leak, "can't make it lighter… bigger", submarine with the little bottle comes up (resolution), Next Pull | — |
| 11 | congratulations + mark_map (circle 8, worked example), science: two diagrams (same pods, short and long tube, up-arrows), why ≤ 2 sentences, 9–12 CER, Try this too (one pod out: Pia; choose your own mark), show_someone | — |
| 12 | everyday life 4 tiles (ship, fish swim bladder, life jacket, submarine tanks), activity type C find and count (courtyard fountain: what floats, what sank, what hovers; three tally rows) | — |

Page 2 required lines by id: whoswho, needed_row, nice_row, supervision, essential_optional, pause_point, printer_adult, clear_prints, test_fit, leak_test, mark_darken, coins_sealed, tug_lids, small_parts, under3, inspect, bin_broken, water_plastic, cleanup_keep, ask_dont_tell.

## 15. What depends on what
Names are the `fl_2.py` parameters and the `cad/oracle.json` keys; values as built (fx-FL-2-1, judges A, K, M, B, P).

| quantity (CAD parameter / oracle key) | used in |
|---|---|
| oracle `v_in` 141.9 ml (the cap-in edge sits on the 142 tick, `reading_cap_in`) and the lowest scale number (140, `SCALE_LO_ML`) | p6 steps 4–5 and the scale picture, p7 Try it 1 figure, p8 Logbook example row, p8 Grown-up expect |
| oracle `v_out` 179.9 ml (the long 180 tick is the top mark, `reading_cap_out`, `SCALE_HI_ML`) | p7 Try it 2 figures, p8 Grown-up expect, p11 why diagram |
| oracle `mass_total` 160 g (middle of the scale in grams of water, rounded to 5 g) | p2 adult prep (coins), p8 Logbook example, p8 Grown-up expect, model `mass_g`, p11 why arrows |
| `TUBE_OD` 46.0 (oracle `ml_per_mm` 1.662) and `MARK_STEP_ML` 2 (oracle `mm_per_mark` 1.203) | p8 hunt step ("1, 2 or 5 small marks"), the 2:1 scale picture p6, figures of the scale |
| `CAP_FREE` S/M/L 0.35 / 0.45 / 0.55 → `CAP_BORE` 46.35 / 46.45 / 46.55 | p2 test fit, p7/8 fix box, print notes |
| `POD_OD` 36, `POD_BORE` 33.6, `COIN_MAX_D` 32 | p2 safety (pods ≥ 30 mm), coins size range, `A1MINI_FITS` |
| oracle `height_cap_out_mm` 100.3 (77.4 cap in) | p2 water depth "about 15 cm", p7 figure |
| `CAP_MIN_OVERLAP` and oracle `cap_travel_mm` 22.91 (14.69 mm overlap kept, `overlap_at_top_mark_mm`) | top mark position, p7 step 15 "no further than the top mark" |
| oracle `coins_g_total` 91 g (from `printed_g_estimate` 68.0 g: tube and cap solid) and `coins_g_window` 157–163 g | p2 coins line, Needed tile |

## 16. Changes from the prepared spec (Stage 1, and why)
- **One variable.** The child changes only the size (the cap); the weight is fixed by two sealed pods. The prepared spec varied both (2 then 4 cartridges); the stage-1 brief asks for one variable. Taking a pod out is Pia's Try this too.
- **Size of the tube.** Shrunk from Ø 40 × 110 + cap (up to about 155 mm tall) to Ø 46 × 75 + cap (77–102 mm tall), so it can sink, float and drift in a kitchen sink or plastic bowl about 15 cm deep.
- **Pods Ø 36 instead of Ø 31.** A Ø 31 cartridge fits the 31.7 mm small-parts cylinder; Ø 36 does not. Two pods instead of four (fewer coins to seal, less filament).
- **Hover.** The model shows a still hover cannot be set with 1–2 ml steps (1 g off still drifts about 10 cm/s), so the hunt asks for the change-over marks and calls the slow drift "nearly hover"; the prepared spec's "set the scale to the same number of ml as the grams" was removed from Try it because it states the 9–12 rule before the test.
- **Removed:** the paper float/hover/sink mat, the measuring-jug displacement check, the lift loop, the syringe tuning (premise) and the coin target "38 g each": none earned its step.
- **Weight target.** The adult sets the whole tube to 160 g, the middle of the scale, so cap in and cap out are each about 20 g from the change-over (clear in the model).
