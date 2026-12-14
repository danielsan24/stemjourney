---
exp_id: CH-1
code: CH-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Cabbage Colour Detective"
tier: core
week: 32
arc: 5
row: R07
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.76
filament_grams: 58
source_candidates: [CAND-274]
licence_provenance: redesign-from-concept
status: prepared
---

# CH-1 — Cabbage Colour Detective

## 1. Concept
Red-cabbage water changes colour with the liquid it meets, so its colour can sort kitchen liquids into sour, plain and baking-soda-like ones without tasting them. **The one thing the child changes:** the liquid in the well (5 drops); kept the same: 5 drops of cabbage water, the plate, the light.
- **6–8:** matched against three reference wells (vinegar, water, baking-soda water), each mystery liquid joins one of three teams.
- **9–12:** the same, plus a ranking line from the well most like vinegar to the well most like baking soda, and a Claim–Evidence–Reasoning; "acid" and "base" are named only on the science page (page 11).

Science note (judge M): targets "acids are always dangerous" and "you can tell by tasting": lemon and vinegar are everyday acids, and the colour, never the taste, is the test.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | drips 5 + 5 drops into each well (or counts while the grown-up pushes), matches each mystery well to a reference well | the same, then ranks the wells in a line and writes a CER |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–14: meet the plate, the 1 ml + 1 drop contrast well (designed failure), three reference wells, three mystery pots, two pots of their choice | the same 14 steps, plus the ranking line in the Logbook |
| choice (changes the outcome) | chooses two liquids from the list for pots 4 and 5 and guesses their team | the same |
| show someone | shows the three teams and asks someone to guess one pot | explains how the colour ranks the liquids |
| prediction form | pick a picture (pink / purple / blue well) | a guess with a reason, in the team-card row "my guess" |
| why-it-works | contrast picture + ≤ 2 sentences | CER with the ranking line |

Judgement call: the prepared spec's 9–12 neutralisation count (vinegar + baking soda drop by drop) is dropped because it adds a fizz step, a second measured quantity and a page of instructions to an arc opener; the fizz stays only as a recovery row. Judgement call: 8 liquids per child → 5 (3 secret mystery pots + 2 chosen), because each liquid needs a yoghurt pot and a rinse, and 5 keep the session in its time cap.

## 3. Pedagogical devices used
- **POE:** guess each pot's team → drip → explain. Introduced MS-1.
- **5E** spine; **CER** (9–12).
- **Productive failure:** Teo fills a well with lots of soapy water and adds one drop of cabbage water: almost clear, unfair. The reader does it first (step 7: 1 ml of water + 1 drop of cabbage water in A4, next to the 5 + 5 water well A2). Recovery: the "5 + 5" moulded on the plate's edge.
- **Dialogic prompts:** "Which well looks most like the vinegar well?", "How could we be sure two wells had a fair chance?"
- **Colour matching, not colour naming:** every result is matched by position to row A (A1, A2, A3), so no colour word is needed (GUIDANCE §5.2, nothing carried by colour alone; the booklet's teams are "A1 team / A2 team / A3 team").
- **Re-rating:** no new fine-motor skill beyond FL-4's syringe (one drop at a time is new but gentler); difficulty 1 → 1.

## 4. Builds on
- FL-4 (and FL-3): measuring ml with the syringe; fair amounts. Recall sentence (page 5): "When we lifted water, the same push on the syringe moved the same amount." Arc 5 opener (Kitchen Lab), row R07.

## 5. Episode premise
In Pia's family kitchen, Signora Rosa (the neighbour) sets out three secret "mystery cups" of kitchen liquids, marked 1, 2, 3, and a jug of purple cabbage water; the rule is that nobody tastes. The children must tell her which cups are sour. Full premise: `content/CH-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation** (5 drops of liquid + 5 drops of cabbage water per well): white vinegar 5 %, lemon juice and citric-acid water turn pink to red; tap, salt and sugar water stay purple (hard tap water slightly blue-purple); baking-soda water turns blue to blue-green; milk pale purple; dish-soap water purple to faint blue by brand. The order (sour → pink, plain → purple, baking soda → blue) is reliable; shades vary.
- **Designed failure (step 7, page 8):** 1 ml of water (≈ 20 drops) + 1 drop of cabbage water in A4 is about 1/21 cabbage water against 1/2 in the 5 + 5 well A2, about ten times weaker: almost clear. Judgement call: no `model.py` (GUIDANCE §5.6, decision 10d applies to a measured quantity; the result here is a colour match, and the failure is a tenfold dilution, not a marginal effect).
- **Failure table**

| symptom | cause | recovery |
|---|---|---|
| a well is almost clear | too much liquid, too little cabbage water (designed failure) | 5 + 5 drops in a new well |
| all colours pale | cabbage water too weak | the grown-up makes stronger cabbage water another day (less water, longer soak); today 10 drops of cabbage water per well |
| "water" well a little blue | hard tap water | a real result; note it |
| a well changes colour later | syringe not rinsed | rinse twice from pot W; a new well |
| fizzing in a well | vinegar met baking soda | safe in the open plate; rinse; new well |
| liquid runs into the next well | plate not flat or overfilled | lay it flat in the bowl; stop at 5 + 5 |
| the plate cracks or leaks | print defect, damage | stop; a new plate is printed before the next session |

No recovery uses a blade or a tool outside the kit.

## 7. Time
- **Printing:** about 1.8 h, about 58 g, one part, one plate (model estimates from `tools/cad_check.py` with the print settings line, no slicer). Light tier (as built).
- **Adult prep:** the day before: cabbage water 40 min (tear, soak 30 min squeezing by hand, check: dark purple like grape juice, lift the pieces out by hand, bottle, fridge). Session day: set-up 5 min.
- **Session:** 6–8: 30 min; 9–12: 40 min. **Tidy:** 5 min. Sums on the day: 6–8: 5 + 30 + 5 = 40 min ≤ 45; 9–12: 5 + 40 + 5 = 50 min ≤ 60.
- A1 mini: native fit (the plate is 120 × 98 × 9 mm; `tools/cad_check.py` confirms).

## 8. Bill of materials
**Printed parts**

| name | function | planned size (mm) | grams (plan) |
|---|---|---|---|
| drop plate | 3 × 4 grid of blind wells, 21 mm across, 6.6 mm deep, 2.25 ml each (rows A–C, columns 1–4: letters A, B, C cut left of the rows, numbers 1–4 above the columns); "5 + 5" and a crossed-out fork-and-cup symbol (not for food) cut in the front strip; flat bottom (no feet) | 120 × 98 × 9 | 58 (model estimate) |

Print in white PLA (stage 3 note, print notes): a light plate lets the colours show.

Judgement call (stage 2A): the four feet are replaced by the flat bottom: feet under a slab need supports or a 100 mm bridge, a flat bottom cannot rock in the bowl, and no foot can snap off. The labels are cut 0.8 mm deep (brief rule: marks are cut), not raised. Watertight: the wells are blind cups over a 2.4 mm solid floor (print settings in `cad/print_notes.md`); the adult fills every well with water after printing and checks for wet spots.

No words on the part: letters, numbers and symbols only (L10N §6). Prints flat, no supports; wells are open cups. Judgement call: the prepared scale-card holder and syringe rack are dropped (parts as few as the concept allows: row A is the colour scale, and two syringes lie in the bowl); and the moulded "A (acid) / N / B (base)" and "sour / plain / soapy" words go, because they are words on a part and name the answer.

**Home kit (HOME_KIT names), Needed:** red cabbage ¼ head; water (warm tap water about 300 ml, and clean tap water for rinsing); vinegar (white, 5 %, about 20 ml); baking soda (5 g in 100 ml water); needle-free syringes 5 ml, 2; yoghurt pots, 9 (or other small plastic pots, never glass); a measuring jug; a kitchen scale (grams); a straw for stirring (the baking-soda water); paper, 1 sheet (leak test); a plastic bottle with a cap (never glass); a plastic washing-up bowl, flat bottom at least 15 × 12 cm; tape and markers for labels.
**Mystery liquids (optional, not Needed; the grown-up picks three, the child two):** bottled lemon juice, about 10 ml; citric acid (2 g in 50 ml water); kitchen salt (5 g in 50 ml water); sugar (5 g in 50 ml water); milk (about 10 ml); dish soap (2 drops in 20 ml water); vinegar; baking soda.
**Top-up:** none (EUR 0).
- Judgement call (fix-r7-CH-1-r1, judge B): no sieve (not in HOME_KIT): the grown-up lifts the cabbage pieces out by hand; paper towels replaced by a sheet of paper for the leak test.
- Estimates: plate about 58 g (model 57.5 g) and about 1.8 h (model 1.76 h), model estimates.
- **Size checks (lesson: sizes only after checking they fit the planned parts):** the plate (120 × 98 mm) lies flat in a bowl bottom of at least 150 × 120 mm (family check: lay the plate in the bowl; it must lie flat and not rock); a 5 ml syringe tip (about 2 mm) fits any well (21 mm across) and any yoghurt pot; 5 + 5 drops (about 0.5 ml) fill a 2.25 ml well about a quarter (0.22); the 1 ml contrast fills A4 about half (0.47) (`cad/oracle.json`). Household item sizes were not measured; the bowl check rules out a bowl that does not fit. Stage 2A: keep the well about 2 ml and at least 18 mm across, and the plate within 130 × 100 mm.
- Judgement call: the prepared "tray" is not in HOME_KIT; the washing-up bowl is, and it holds spills better.
- **Nice to have:** pencil (or say it); journey map on paper, A3 or 2 × A4; coloured pencils or markers.

**Top-up:** none (the yearly Core top-up cap of EUR 40, HUMAN_DIRECTIVES 28, is untouched).

## 9. Safety notes (feeds the Grown-up check)
GUIDANCE §7.1, word for word: "**No fire, no mains electricity, no heat** beyond warm tap water." "**Kitchen ingredients only** from the home-kit list; nothing is eaten or drunk after use in an experiment." "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." "**Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe." "sharp tools stay with the adult".
GUIDANCE §7.3 lines applied: test objects ≥ 30 mm (pots, syringes, plate all over 30 mm; no small parts); check before every session (well walls, well floors, edges); younger children (a snapped-off piece; liquids, pots and syringes out of reach); who does what; spills (bowl, wipe at once, wet floor); stop condition (plate cracks or leaks, a drop in an eye); story-world hazard (nobody tastes); liquid in syringes (never in the mouth, never pointed at anyone, tip down, push slowly); clean-up and disposal.
Orchestrator's limits (not GUIDANCE), met: only the listed household substances at the listed amounts (no bleach, washing soda, cleaners other than 2 drops of dish soap); eye safety stated in full on pages 3, 7, 8 and 9 ("Keep fingers away from eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor."); the grown-up tears the cabbage by hand (no knife, the day before) and nothing hot is used; an option for a child who cannot push one drop at a time (the grown-up pushes, the child counts and says "stop", page 3 and step 4).
- Fizz: vinegar + baking soda only in the open plate, never in a closed bottle, syringe or lidded pot (GUIDANCE §7.1 pressure).
- Food contact: the plate carries a not-for-food symbol, is kept with the science kit; the cabbage-water bottle is labelled "not for drinking".
- Clean-up names every container that held liquid: plate, both syringes, yoghurt pots, jug, bottle, washing-up bowl.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — explore the properties of everyday materials and simple transformations; classify.
- **NGSS:** planning and carrying out investigations (fair amounts); analysing data (matching, ranking); 5-PS1-3.

## 11. Licence provenance
- CAND-274 (Kitchen Lab 4 Kids "Red cabbage chemistry", ©; Frugal Fun 4 Boys, ©). **Redesign from concept: no geometry, text or images copied.** The drop plate is an original design; the source's blender step is replaced by tearing by hand (adult) and soaking in warm tap water.

## 12. Stage 1 decisions (s1-r7-CH-1, 2026-12-10)
- **Answer:** sour liquids (vinegar, lemon, citric acid) turn cabbage water pink; plain ones stay purple; baking-soda water turns it blue-green. Tokens in contract.
- **Story need:** Signora Rosa's three mystery cups (set up page 4, "no tasting" page 4, teams page 5); only the children's plate answers it (page 12: "cup 2 is sour").
- **Guesses (surface reasons):** Teo "everything goes pink: kitchens are full of sour things" (wrong); Mira "baking soda stays purple: it's just a powder" (wrong); Pia "baking soda goes blue: it fizzes in cakes, so it's different" (right, no mechanism).
- **Hook changed:** the prepared premise showed a pink lemon drip on page 4, which is the answer before the test (BUILDER rule 2); the hook now shows only purple cabbage water.
- **Stations:** 25 → 26 (`tools/ids.py`); next pull to BI-1 (A Drop that Magnifies).
- **Figures:** `make_figs.py` will set `L10N_LABELS = True`.
- **Units defined:** a drop = what falls when the syringe, tip down, is pushed slowly until one drop falls (step 4); 1 ml read on the syringe's scale (FL-4 skill); "5 + 5" = 5 drops of liquid, then 5 drops of cabbage water.
- **Difficulty:** 1 → 1. **Model:** none (judgement call in §6). Effect sizes are not bench-tested; colours from published kitchen-chemistry practice.

## 13. Science statements (truth table; stage 2A/2B use them verbatim)
| id | sentence | sour liquids | plain liquids | baking-soda water | 1 ml + 1 drop well |
|---|---|---|---|---|---|
| why_68 | "Cabbage water changes colour with what it meets. Sour liquids make it pink. Baking-soda water makes it blue." | true | true (stays purple, not claimed) | true | as intended (too faint to match) |
| why_912 | "Cabbage water holds a colour that changes with acid. Acids such as vinegar turn it pink; bases such as baking soda turn it blue-green; plain water leaves it purple." | true | true | true | n/a |
| fair | "With too little cabbage water the colour is too faint to match." | true | true | true | true |

## 14. Measured page fit (`tools/page_skeleton.py`, scratch/CH-1/s1-r7-CH-1/skel.md)
Pages: 14 (page ladder: adult 442.0 mm, instructions 725.5 mm)

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 233.4 | 33.6 | 12.6 | yes | met |
| 3 | 208.6 | 58.4 | 21.9 | yes | met |
| 7 | 208.0 | 59.0 | 22.1 | yes | met |
| 8 | 175.1 | 91.9 | 34.4 | yes | met |
| 9 | 195.0 | 72.0 | 27.0 | yes | met |
| 10 | 147.4 | 119.6 | 44.8 | yes | met |

SKELETON OK. Translations run 10–30 % longer: page 2 has the least room (33.6 mm) and overflows first in an edition. The eye and syringe lines are printed in full on pages 3, 7, 8 and 9; nothing points back. The If-it-doesn't-work box sits on page 9, facing the Try it 1 steps on page 8.
