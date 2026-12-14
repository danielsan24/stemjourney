---
exp_id: BI-3
code: BI-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Yeast Breathes"
tier: core
week: 36
arc: 5
row: R08
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 58}
print_hours: 1.9
filament_grams: 62.5
mass_model: corrected
source_candidates: [CAND-302]
licence_provenance: redesign-from-concept
status: specified
---

# BI-3 — Yeast Breathes

> Stage 1 (s1-r7b-BI-3, 2026-12-11) replaced the prepared design (collecting syringes, bottle tray, three sugar amounts). The reasons are in section 12; the prepared text is in `scratch/BI-3/s1-r7b-BI-3/spec.md`.

## 1. Concept
Yeast is alive: when it has sugar to feed on, it gives off a gas, carbon dioxide; without sugar it gives off almost none.
- **6–8:** yeast is tiny and alive; with sugar it makes bubbles of gas, without sugar hardly any.
- **9–12:** yeast cells break down sugar to get energy and give off carbon dioxide (the gas that puffs up bread). Pot A (nothing added) shows that warm water alone is not enough; pot C (salt) shows that not every white powder will do.
- **Wording note (judge M):** "breathes" is the children's word from the story. In a pot with little air yeast does this mostly without oxygen (fermentation); it is not breathing with lungs. Dough also rises without added sugar, because flour brings a little of its own: the story is about waking yeast in a jug of water.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| pots | A (nothing), B (sugar) | A (nothing), B (sugar), C (salt) |
| child's role | measures the sugar, stirs, fills the pots with the syringe, counts | the same, plus the salt pot and the record |
| counts (one minute per tube) | straight away, at 20 and at 25 minutes | straight away, at 20, 25 and 30 minutes; middle value of the last three |
| prediction form | picks a card: A, B, the same | a sentence with a reason |
| record | says or writes the numbers | table, bar for each pot, Claim–Evidence–Reasoning |
| choice (changes the outcome) | Try this too (page 14): chooses the next powder, cornstarch or salt Essential session (page 6, before the guess): chooses pot C's powder, salt or cornstarch, and writes it on pot C's tape; also Try this too (page 14): cornstarch, salt or half a cap of sugar, no other powder |
| show someone | asks someone to guess which pot has the sugar | explains why pot A was needed |

## 3. Pedagogical devices used
- **POE, 5E, CER (9–12), Guess-then-Go:** as in earlier episodes.
- **Productive failure:** the first counts (about minute 8 to 12) often look alike; waiting and counting again is the fix (help box and story, not the step).
- **Fair test with a control (pot A) and repeated counts with a middle value (since FL-1):** the method is explained on page 8, before the readings.
- **Difficulty: 2 → 2.** Three pots, staggered one-minute counts and a middle value; the syringe was met in CH-1. The film lids (tape wrapping) are a grown-up job.

## 4. Builds on
- **Earlier episodes:** BI-2 (living things; a dry bean wakes with water); CH-1 (kitchen measures, syringe).
- **Prerequisites for an optional entry:** not optional.

## 5. Episode premise
Signora Rosa's bread card is smudged after "packet, warm water", and she has one last packet of yeast. The children test what the yeast needs. Full premise: `content/BI-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation** (`model.py`, `expected.md`; modelled, not bench-tested): the timer starts when the yeast gets wet, and the first count comes at about minute 8 to 12. Pots A and C then give about 0 to 8 bubbles a minute, because air in the pots warms and swells; pot B looks the same or is already ahead. From 20 minutes pots A and C give about 0 to 5, pot B about 10 to 60.
- **Is it visible?** 6–8, two counts: clear in 92.1 % of 2000 simulated homes, not visible in 1.0 %. 9–12, middle of three: clear in 91.7 %, not visible in 0.3 %. Every single assumption at its worst end still gives "clear" for both bands.
- **Designed expected failure (productive failure):** the first count shows no difference. Modelled: the counts look alike in 76 % of homes at minute 8, 56 % at minute 10 and 33 % at minute 12; in most of the others pot B is clearly ahead. So everything is made ready before the yeast gets wet (page 7, steps 1 to 6), the story count is at minute 8, and the help row and What to expect call both outcomes a real result. Try it (step 21) comes before the characters' "No difference!".

| symptom | cause | recovery |
|---|---|---|
| first counts all alike | warm air leaves every pot; the yeast is not going yet | wait until 20 minutes, count again |
| no bubbles when the film is pressed | gas leaks at the film | smooth the film; a grown-up adds a second rubber band and more tape at the collar; still none: blocked tube, lift the film's edge, stop |
| no bubbles from any pot at 25 minutes | old yeast or water too cold | another day: a new packet, new film lids with an open tube, press check, warmer tap water, never hot |
| too fast to count | pot B going strongly | 15 seconds for every tube; a grown-up multiplies by 4 |
| water climbs up a tube | the air in the pot cools and shrinks | leave it: that is fine |
| yeast mix near the film or near the tube's end in the pot | strong froth (never named before page 11) | a grown-up lifts the edge of the film; that pot is finished, its numbers are kept |
| a tight film lid with no bubbles | a blocked tube | a grown-up lifts the edge of the film at once; stop |
| tube loose in the leg (found in the test fit) | thin tubing | one turn of tape round the tube |
| tube hard to press in (found in the test fit) | thick tubing or a printer that prints tight | wet the tube, start at one end |
| bridge tilts on a water pot | springy tube, no tape | a grown-up tapes both bar ends |
| a bridge cracks | – | stop; a new one is printed before the next session |

## 7. Time
- **Printing:** ≈ 1.9 h, ≈ 62.5 g for 6 bridges (≈ 10.4 g and 0.29 h each, 0.15 h for the plate), 1 plate; ages 6–8 alone need 4 (≈ 42 g). Model estimate (`tools/cad_check.py`, 3 wall loops), no slicer. **Light tier** (≤ 72 g, ≤ 3.6 h).
- A1 mini: native fit (the largest part is 110 mm long).
- **Fits with objects we do not print:** tube channel in the bridge's leg, 6.3 mm with a 4.4 mm mouth and three bumps (flexible tubing, 5 to 6 mm outside); wide channel 11 × 20 mm for the taped film collar; bar 110 mm long (yoghurt pots, 6 to 9 cm across); leg 40 mm (yoghurt pots at least 7 cm tall).
- **Adult prep, the day before:** test fit 2 min, film lids 10 min.
- **Sum:** 6–8: set-up before the yeast gets wet 8 + timer 27 (mixing, lids, waiting, counting) + clean-up 5 = 40 min (cap 45). 9–12: set-up 10 + timer 33 + middle values and bars 10 + clean-up 5 = 58 min (cap 60). Reading pages 4 to 6 and Try this too are not included.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| bridge (×6; ages 6–8 use 4) | flat bar with one hollow leg, open along one side and at both ends. Leg down on a water pot it holds the tube's end 10 mm under water, with a water line (raised ridge) on the leg; leg up on a yeast pot it guides the tube up over the film lid | 110 × 22 × 43 | PLA | none: one leg holds 5 and 6 mm tubing; a loose tube gets one turn of tape, a tight one is wetted |

Prints bar down, leg up, no supports. The printed part never touches the gas: it only holds the tube and cannot close it. Both bar ends are taped, on water pots too (a springy tube tilts an untaped bridge); the bars lie a little slantwise, about 27° to the row, so that they do not overlap; with 9 cm pots about 45° (steps 2 and 16, help row "Bars bump?").

**Home kit, Needed:** yeast, 1 packet of 7 g living (active) dried baker's yeast, in date, not baking powder · sugar, 1 level bottle cap · kitchen salt or cornstarch, 1 level bottle cap (9–12: the child chooses pot C's powder at the guess, page 6) · water: 100 ml warm tap water, and cold tap water for the water pots · yoghurt pots, 4 (9–12: 6), plastic, never glass, same size, at least 7 cm tall, 6 to 9 cm across the top · bottle caps, 1, at least 30 mm across · flexible tubing: from the top-up aquarium air tube, 4 mm inside, 6 mm outside, 3 lengths of 30 cm (9–12: 4), one a spare for the spare film lid · cling film, a 20 cm square for each tube · rubber bands, 4 (9–12: 6; half are for the help rows) · tape, at most 19 mm wide, about 2 m · markers, 1 (letters on tape) · pencils, 1 sharp · paper (kitchen roll, for spills, and 1 sheet to write on) · needle-free syringes: one of 10 ml · a measuring jug, best plastic · child-safe scissors (the grown-up cuts the tubing) · straws, 3 (9–12: 4), to stir · a ruler · a clock or timer that counts up · the kitchen sink or a plastic washing-up bowl, flat bottom at least 28 × 20 cm.

**Home kit, Nice to have:** journey map, A3 or 2 × A4 (mark circle 29) · coloured markers (map and page 14) · a second packet of yeast and cornstarch (Try this too, another day).

**Household sizes:** not measured. Checks before the session: the bridge lies on every pot's rim at both ends; the tube stays in the leg without being squashed flat; the pots stand flat in the bowl (6 pots of 9 cm in 3 × 2 with their bars need 27.3 × 18.3 cm). Arithmetic: leg 40 mm + 5 mm of tube = 45 mm, inside a 70 mm pot; 30 ml of mix is about 5 to 11 mm deep, and the tube's end hangs about 20 mm below the film, so froth has about 40 mm to rise before it reaches the tube's end (a grown-up watches the lids).

**Top-up (HUMAN_DIRECTIVES 31, 2026-12-12, answer to Q-052):** aquarium air tube (airline tubing), 4 mm inside, 6 mm outside, one pack of about 3 m, shared with BI-4: the grown-up first cuts 50 cm and keeps it clean and dry for Listen to Your Heart (never used with yeast). A standard item sold in pet shops, garden centres and online in most countries; no shop is named. The bridge leg takes 5 to 6 mm outside, so any soft tube of that size fits. Lengths: one piece of 30 cm for each yeast pot (245 mm with 6 cm pots, 269 mm with 7.5 cm, 292 mm with 9 cm) plus BI-4's 50 cm: 1.1 m (6–8) or 1.4 m (9–12, 1.7 m with the spare). Typical price EUR 9.49 for 3 m (release/topup_ledger.csv); year total EUR 32.70 of 40 (run 8: the pack is booked once, at FL-4). Replaces the 3 × 5 mm silicone tube booked on 2026-12-11 (its one shop sold out; a lab-catalogue size).

## 9. Safety notes (feeds the Grown-up check)
GUIDANCE §7.1, quoted: "**Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged syringe. Water systems are open or vented". "**No fire, no mains electricity, no heat** beyond warm tap water." "**Kitchen ingredients only** from the home-kit list; nothing is eaten or drunk after use in an experiment." "**No growing microbes.** Anything that might grow mould is observed sealed and thrown away unopened."

| item | size class | thin or loaded (inspect) | pinch / rotating |
|---|---|---|---|
| bridge | ≥ 30 mm | leg: yes | none |
| bottle cap | ≥ 30 mm (smaller: grown-up only) | no | none |
| rubber band | grown-up stretches it | yes | snap: faces away |
| tubing 30 cm, straws, syringe, pots, jug | ≥ 30 mm | tubes: open, not blocked | none |
| cling film | film hazard: never near a face | torn film: stop | none |
| dried yeast | powder: the grown-up opens the packet, faces away | – | – |

- **Vent (F12):** gas is never made in a closed or sealed container. The vent is the open tube, which ends in open water 10 mm deep (about 98 Pa, 0.1 % of air pressure). The cling film held by a rubber band is the designed weak point. Never pinch, plug or block a tube; never a hard lid. A tight film lid with no bubbles: the grown-up pulls one edge of the film out from under the band, away from the bar; the child's hands and face stay away. Every new film lid has its hole and open tube, and the press check. Try this too (page 14) uses open pots: no film, no tubes, nothing over the yeast.
- **Heat (F3):** warm water only from the tap, comfortable on the wrist, never hot; no kettle.
- **Hygiene and microbes (F4, F7):** hands washed with soap before and after; nothing tasted, eaten or drunk; tubes and syringe never in a mouth; the mix is used within the hour and poured away the same day, so nothing is grown or kept.
- **Water (F16):** pots stand in the washing-up bowl; spills wiped at once.
- **Sharp tools:** the grown-up cuts the tubing (stricter than §7.1 for 9–12).
- **Who does what, option for a child who cannot:** the grown-up pushes the syringe or counts; the child says start and stop.
- **Printing (F9):** grown-up, ventilated room, children away from the running printer.
- **Stop if** a bridge cracks, a tube is blocked, a second film lid tears (the first: swap in the spare film lid), a rubber band snaps and no spare is left, or a pot tips over: lift the film lids and pour the mix away.
- **Clean-up:** pour the mix down the sink with running water; wash pots, jug, syringe, bottle cap, tubes, bridges.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — living organisms and their needs; a simple experiment with a control; mathematics — collect data, table and bar chart, middle value.
- **NGSS (K–6 practices):** planning and carrying out investigations (control, repeated counts); analysing and interpreting data; constructing explanations. Content pointer: 5-PS3-1 (energy from food), MS-LS1-7 as a later link.

## 11. Licence provenance
- Source candidate CAND-302: Kitchen Lab 4 Kids "How yeast works" (https://kitchenlab4kids.ignatianum.edu.pl/eksperyment/how-yeast-works-the-science-behind-yeast/), © 2026 Kitchen Lab 4 Kids (Erasmus+); K5 Learning blog (https://www.k5learning.com/blog/yeast-respiration-science-experiment), ©.
- **Redesign from concept: no geometry, text or images copied.** The balloon of the source is replaced by a cling-film lid and a bubble-count tube held by original printed bridges.

## 12. Stage 1 decisions (s1-r7b-BI-3; mirrors `contract.json`)
- **Variable:** the powder in the pot. **Answer:** pot B (sugar) bubbles far more than A (nothing) and C (salt) from about 20 minutes.
- **Story need:** the smudge on Signora Rosa's card (page 4) is resolved only by the counts (page 12). Without the test nobody knows what to put in with her last packet.
- **Judgement call: salt replaces the "half feast".** The prepared 9–12 test compared three sugar amounts, because more sugar was said to give more bubbles. Yeast is nearly saturated at both 1 and 2 teaspoons: the prepared model's own numbers give a ratio of about 0.86, which a child's counts cannot show, and very strong sugar slows yeast. Three pots, three counts and the middle value stay, so the difficulty stays 2.
- **Judgement call: yoghurt pots replace bottles.** A tube cannot be sealed in a 21 mm bottle neck with a few turns of tape, and a half-empty bottle holds a lot of air that swells and shrinks. A rubber band holds film well on a pot's smooth rim. This is the film dome and bubble tube of `experiments/selection.md`.
- **Judgement call: one part, the bridge,** replaces the collector bridges and the bottle tray: fewer parts, one fit, both jobs.
- **Judgement call: one jug of yeast mix** for all pots, so the yeast and water are the same by design. Measures use a bottle cap and the 10 ml syringe, because a teaspoon is not in HOME_KIT (precheck rejects the word).
- **Judgement call: no froth in the hook.** The prepared hook showed sugar and froth, which is the answer before the test. "Grandma" became Signora Ines and Signora Rosa (STORY_BIBLE cast), following BI-2's Next Pull.
- **Term:** "film lid", never "dome", before page 11: a swollen lid gives the answer away.
- **Page 14 activity:** type J (join the dots) kept, but the picture is a risen loaf. `design/PAGE12_ROTATION.md` still says a balloon on a bottle, which this design does not have (and balloons are banned for 6–8); the orchestrator may update that row.
- **Units defined:** one level cap (page 7), one fill (page 7), one bubble (page 9), middle value (page 8).
- **Colour:** pots, cards and bars always carry a letter or a drawing too.
- **Figures:** `make_figs.py` will set `L10N_LABELS = True`, and labels honour "|" line breaks. No English inside comic art: the card shows a packet, a water drop and a smudge.
- **Stage 2A (as built, `cad/bi_3.py`):** tube end 10 mm under water at the water line; a 30 cm tube is enough when the yeast pot and its water pot touch (245 mm needed with 6 cm pots, 292 mm with 9 cm pots); a light yeast pot tips at about 0.1 N at the leg's top, so one hand holds the leg while the tube is pressed in (model estimates). Judgement call: the bridge on the water pot is taped as well, because its own weight cannot hold a springy tube.
- **For stage 2B:** bubbles and steps before page 11 never say that one pot does better.

- **Stage 2C (s2cf-r7b-BI-3):** the clock starts when the yeast gets wet; water pots, letters and powders come first (page 7, steps 1 to 6). The order lid, band, bridge, tape, tube is the CAD's, unchanged; the water-pot bridges are taped before the water.
- **Judgement call: Try this too uses open pots.** A second set with film lids needs the hole, the leak test, the press check, the vent block and every load line on page 14, which did not fit. Open pots have nothing to vent. The child compares foam (allowed after page 11; not modelled, called an estimate).

## 13. Science statements (truth table; stage 2B uses them verbatim)
| id | sentence | pot A | pot B | pot C |
|---|---|---|---|---|
| why_68 | "Yeast is tiny and alive. It feeds on sugar. Then it gives off a gas. The gas comes out of the tube as bubbles." | no sugar: as intended | true | no sugar: as intended |
| why_912 | "Yeast is made of tiny living cells. They break down sugar to get energy. They give off carbon dioxide gas. Pot A had the same yeast and water, but no sugar. So the extra gas in pot B came from yeast using sugar." | true | true | not named |
| early | "Pot A's first bubbles were warm air. The air swelled and left by the tube." | true | not named (from minute 8 partly yeast gas) | not named |
| salt | "Salt is a white powder too, but yeast cannot use it as food. So much salt also slows yeast down." | n/a | n/a | true |

Reading level (`tools/reading_check.py`): why_68 FK 1.5, early 0.6, why_912 2.9.

## 14. Measured page fit (`tools/page_skeleton.py`, after the stage 2C fixes; scratch/BI-3/s2cf-r7b-BI-3/skel.md)
Pages: 14

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 257.8 | 9.2 | 3.5 | 1 | yes | missed by 17.5 mm |
| 3 | 264.6 | 2.4 | 0.9 | 1 | yes | missed by 24.3 mm |
| 7 | 253.2 | 13.8 | 5.2 | 1 | yes | missed by 12.9 mm |
| 8 | 260.2 | 6.8 | 2.5 | 1 | yes | missed by 19.9 mm |
| 9 | 264.9 | 2.1 | 0.8 | 1 | yes | missed by 24.6 mm |
| 10 | 245.1 | 21.9 | 8.2 | 1 | yes | missed by 4.8 mm |
| 13 | 234.4 | 32.6 | 12.2 | 1 | yes | met |
| 14 | 243.2 | 23.8 | 8.9 | 1 | yes | missed by 2.9 mm |

SKELETON OK. Translations run 10–30 % longer: pages 3, 9, 8 and 2 overflow first. Page plan needed: pages 7 and 8 step pictures 42 × 18 mm with no figure margin; page 9 steps as full-width lines, one picture beside the table; page 10 bar chart beside the Logbook text; page 14 dots picture 62 × 50 mm beside the choice lines. Safety lines are printed in full on pages 3, 7, 8, 9 and 14; nothing points back.
