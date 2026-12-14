---
exp_id: OP-3
code: OP-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Rainbow Catcher"
tier: core
week: 21
arc: 3
branches_from: null
row: R03
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 0.8
filament_grams: 22
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-230]
licence_provenance: redesign-from-concept
status: prepared
---

# OP-3 — Rainbow Catcher

Stage 1, run 5 (s1r5-OP-3, 2026-12-04). Everything here is a design estimate: no CAD, no print, no bench test.

Pages: 16 (page ladder: one step up: a laid-out page did not fit)

**What changed from the prepared spec, and why.** The prepared design was five new parts (adjustable slit plate with a wedge, baffle insert, two-piece grating frame with a 15 mm film square, a 33° eye wedge, a phone clip) and compared daylight, the phone torch and a screen. It is replaced by **two caps on the OP-1 tube as it is now** (a plain 50 × 50 mm square tube, open both ends): a slit cap on one end and an eye cap, with the grating card inside, on the other. The one variable is the picture the phone screen shows (white, red, green, blue).
- Judgement call: compare the phone screen's white, red, green and blue pictures in place of daylight, torch and screen, because the first model of the prepared comparison (is there a dark gap between green and red on the screen, not on the torch?) was not visible in about 20 % of simulated homes (the older broad-band LCD screens), above the 5 % limit of HUMAN_DIRECTIVES 25, while "where does each coloured picture's stripe sit in the white picture's band" is clear on every kind of screen (red against blue: 100 % of homes clear). It also needs one light only, works on any day, and keeps the sun out of the session.
- Judgement call: two caps (about 22 g as built, model estimate) in place of five parts, because the OP-1 tube already makes the dark body; the slit's width barely changes what the child sees here (blur 18 to 31 nm over 0.6 to 1.05 mm, model), so the adjustable slit, the baffle and the phone clip earn no step of their own.
- Judgement call: the grown-up cuts round one lens of the glasses **leaving its cardboard border** (a card at least 36 × 30 mm) and tapes it inside the eye cap, in place of cutting a 15 × 15 mm film square for a printed snap frame, because the card is not a small part, the film is never handled bare or cut, and no snap fit is needed.
- Judgement call: linear (single-axis) glasses with 500 lines/mm, not 1000, because at 1000 lines/mm the red end lies at 44° and only 72 % of the band can be seen through the eye cap's window (model), while 500 lines/mm puts the whole band between 11.5° and 20.5°, inside the window's 38° from the rim.
- Judgement call: the planned failure is looking in from a hand away (only the line, no colours), not "looking straight down the tube", because with the rim round the eye the colours are in view at once, so the prepared failure would not happen; from a hand away the window passes only rays within about 8° of the axis (model: 0 % of the band seen at 10 cm, in every corner of the ranges).
- Judgement call: the 9–12 band adds no slit-width test and no phone photographs (prepared spec), because one variable is enough for the session and a phone clip would add a part, a strap and a second phone; 9–12 instead places three stripes, writes CER and, in Try this too, predicts the yellow picture.
- Judgement call: the story need changes from "are all white lights the same?" to Signora Rosa's tablet ("is my white broken?"), because only the child's result (all three pictures light places in the white band) resolves it; the stairwell rainbow stays in the hook and in page 14's colouring scene (PAGE12_ROTATION row 18).

## 1. Concept
White light can be a mix of colours: the rainbow catcher spreads a light out into a band of colours, and a screen's white is its red, green and blue light shining together. **The one variable:** the picture on the phone screen (white, red, green or blue).
- **6–8:** Through the catcher the white picture makes a band of colours beside the line. The red picture lights only the far end, the blue picture only the near end: the white has them both in it, and the green too.
- **9–12:** The lens card sends each colour off at its own angle (red farthest from the line, blue nearest), so the band is a map of the colours a light holds. Red, green and blue pictures each light one place of the white picture's band: a screen's white is its three lights shining together. A yellow picture lights the green and the red places only.

Science note (judge M): the lens card is a diffraction grating; it spreads by wavelength and sends red farthest, the reverse of a prism (the 9–12 science text may say so; no prism is used). The order is the same for every light (blue near, red far). Bands and stripes are named by place (near end, middle, far end) as well as by colour, so a colour-blind child can do the test. "A mix of colours" is said of the white the child tests; no claim is made about lamps the family does not test.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | pushes the caps on, looks at the white picture, ticks where the red, green and blue stripes sit, says what the white is made of | the same, plus CER and the yellow picture in Try this too |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–13 | steps 1–13 and the Logbook |
| prediction form | pick a picture: none of them / only blue / all three are in the white | sentence + reason: "My guess: the white has ___ in it, because…" |
| why-it-works | contrast picture: the white band with the three stripes under it, place for place + ≤ 2 sentences | Claim–Evidence–Reasoning from the results card |
| 6–8 choice (changes the outcome) | Try this too (page 10, after the Logbook): chooses another white light, white paper lit by the phone torch or by a window (never the sun), and predicts: band or no band? | predicts which places the yellow picture lights |
| show someone | asks someone to guess what the white is made of, then shows them the red and the white picture | explains the three places with the results card |

## 3. Pedagogical devices used
- **POE:** guess which pictures' light is in the white (page 6), look (pages 8–9), explain (pages 10–13).
- **CER (9–12):** from the results card.
- **Best Wrong Guesses (since OP-1):** Mira starts to rub out "none", is asked what it taught her, and keeps it.
- **Productive failure:** the first look from a hand away shows only the line (§6). Helper tip: "let them see only the line, then ask where the colours might be going".
- **Dialogic prompts:** "Where else in the band could the colours be?", "Which place lights up with the red picture?"
- **Fair test and repeated trials (since FL-1):** only the picture changes; same phone, same brightness, slit 5 cm away, eye at the rim. Each place is looked at twice if unsure.
- **Guided-discovery fading (GUIDANCE §4):** Arc 3's last episode; the How to look box says what to do, the help row (not the step) says where to put the eye.
- **Arc review:** as the Arc 3 finale, the Story Return compares the six Arc 3 marks in the Hum Room.
- **Guess-then-Go**, **trail of discovery stamps:** as before.
- **Difficulty re-rated: 2 → 2 (no change).** New: holding a tube to one eye and looking to the side of a line, and placing a stripe as near end / middle / far end. The selection record already rated it 2 (Arc 3 closes at 2); nothing beyond that was added (the prepared slit-width variable and phone photos were removed).

## 4. Builds on
- **Earlier episodes:** OP-1: light travels in straight lines; **the OP-1 tube** (plain 50 × 50 mm square tube, 63.8 mm long, open both ends) is the catcher's body, unchanged (`experiments/OP-1/cad/parts.json`). OP-2: light changes direction at a mirror; here it changes direction at the lens card, each colour by its own amount.
- **Prerequisites for an optional entry:** not applicable (Core). Without the OP-1 tube, print it from the OP-1 files (about 0.5 h, 18 g, model estimate in OP-1).

## 5. Episode premise
On the stairwell landing, Teo looks at Signora Rosa's new tablet through his magnifier: tiny red, green and blue dots, and no white ones. Rosa thinks her white is broken and wants to take the tablet back to the shop on Monday. The children build a rainbow catcher to look inside the white. Full premise: `content/OP-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model, not bench-tested):** from a hand away: only the line. With the rim round one eye: the white picture gives a band of colours on each side of the line, from about 11° (violet, near end) to about 20° (red, far end). Red picture: one stripe at the far end; green: one in the middle; blue: a dim stripe at the near end (0.05 of the white band's brightest). Each place is lit in the white picture's band. A fainter second band from about 24°, farther out. A yellow picture: the green and the red places, not the blue.
- **Designed expected failure (productive failure):** step 7 says "Try it: hold the slit about 5 cm from the white screen. Look into the eye cap from a hand away." Only the line shows; it looks as if Mira's "none" is right. The fix (rest the rim round one eye, look a little to the side of the line) is in the If it doesn't work box (page 8) and the Story Return (page 11), never in a step.

| symptom | cause | recovery |
|---|---|---|
| Only a line, no colours (designed failure) | eye a hand away: the window passes only rays within about 8° of the axis; the colours leave at 11–20° | keep that result; rest the rim round one eye, close the other, look a little to the left or the right of the line |
| Colours run up and down, or smear | slit cap turned: the slit lies across the grating's lines | the two ▲ on the same side: pull the slit cap off, turn it, push it back |
| Too dim (most of all the blue picture) | room light, or screen dimmed or night mode on | make the room darker; a grown-up sets full brightness (night mode off) |
| Fuzzy or patchy colours | slit at the edge of the screen or far from it | slit about 5 cm from the middle of the screen |
| A second, fainter band farther out | second order of the grating | normal: look at the band nearest the line |
| A cap won't go on (fit: tight) | skirt small on this printer | never force it; a grown-up prints the slit cap L or the eye cap L before the next session |
| A cap falls off (fit: loose) | skirt large on this printer | a grown-up puts one layer of tape round that end of the tube |
| A part cracks, or the lens card comes loose | a drop, or old tape | stop; a grown-up prints a new part, or tapes the card again, before the next session |

## 7. Time
- **Printing (as built, stage 2A, `cad/check_mesh.json`, model estimate, no slicer):** about 0.8 h and 22 g (21.7 g, 0.76 h) for the new parts: slit cap 6.6 g and 0.19 h, eye cap 15.1 g and 0.42 h (printed rim down, its hood is solid between the ≤ 45° inside slope and the square outside), 1 plate on a 220 mm bed (1 on the 180 mm bed). If the family has no OP-1 tube: + about 0.5 h and 18 g (OP-1 model estimate), about 1.3 h and 40 g in all. (Stage 1 estimated 17 g / 0.5 h.)
  - **Print tier: light** (21.7 g / 0.76 h; with the tube about 40 g / 1.3 h; ≤ 72 g and ≤ 3.6 h): no `Shrink pass:` line needed; `tools/cad_check.py` prints "light (0 points) … nothing missing in the spec".
- **A1 mini: native fit** (the largest part is the eye cap, 52.85 × 53.45 × 21.2 mm; `tools/cad_check.py` and `tools/a1mini.py`: 1 plate).
- **Fits with objects we do not print:** the lens card (cardboard border of one lens of the grating glasses, about 0.3 to 0.6 mm thick, at least 36 × 30 mm, at most 46 × 46 mm) lies flat on the inside of the eye cap's face, inside the skirt (50.45 mm), clear of the ribs; the film covers the 30 × 20 mm window. The caps fit the OP-1 tube (printed, not bought): skirt 50.45 mm inside (L 50.65), as the OP-1 lids.
- **Colour pictures:** five plain full-screen pictures (white, red, green, blue; and yellow for 9–12 Try this too) are in `dist/print/OP-3/screens/` (`1_white.png` … `5_yellow.png`, pure sRGB, 1440 × 3200 px portrait, with a `README.md`), written in stage 2A by `cad/op_3.py --screens`. `tools/print_pack.py` rewrites `dist/print/OP-3/`, so the master copy is `experiments/OP-3/screens/` and `op_3.py --screens` is run again after every print-pack run (it also adds the tube and screens lines to `HOW_TO_PRINT.md`).
- **Family session:** 6–8: 40 min (≤ 45): comic 10, guesses 3, build 4, first look and fix 5, four pictures 8, findings 4, map and science 6. 9–12: 50 min (≤ 60): the same plus the Logbook and CER (10); the yellow picture is in Try this too, another day.
- **Adult prep:** test fit 2 min, lens card 5 min and colour pictures 3 min (the day before), set-up 2 min, clean-up 2 min.
- **Sum:** 6–8: 10 + 2 + 40 + 2 = 54 min, of which the session is 40 (cap 45). 9–12: 10 + 2 + 50 + 2 = 64 min, of which the session is 50 (cap 60).

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| slit cap ×1 | over the tube's front end; one upright slit 0.8 × 20 mm in a 1.2 mm face (edge thinned); ▲ cut into the top of the skirt | 53 × 53.5 × 9.2 | black or another dark PLA (page 2 says so: a pale cap lets light in and hides the dim blue) | slit cap L (skirt +0.20 mm) if tight; tape round the tube end if loose |
| eye cap ×1 | over the tube's back end; 30 × 20 mm window, the lens card taped inside on the face; 12 mm hood, rim opening 44 × 40 mm with a 3.5 mm blunt-edged band that rests round one eye; ▲ on top | 53 × 53.5 × 21.2 | black or another dark PLA (as the slit cap) | eye cap L (skirt +0.20 mm) if tight; tape if loose |

**Reused printed parts:** tube ×1 (OP-1, unchanged).

**Home kit, Needed** (every item in HOME_KIT under this name):
- **a smartphone with torch and camera:** 1; its screen shows the four colour pictures at full brightness. Any phone screen works (model: OLED and LCD; the green stripe's place is least sharp on older broad-band LCD screens, which the expect box says).
- **tape:** 2 short strips (the grown-up tapes the lens card).
- **child-safe scissors:** 1 pair, used by the grown-up only, the day before (cutting round one lens; cardboard only).
- **pencils:** 1 (the grown-up's arrow on the lens card).
- **a ruler:** 1 (the grown-up checks the lens card's size; 2C fix).

**Home kit, Nice to have:** the A3 journey map, or 2 × A4 (mark circle 18) · coloured pencils or markers (map and page 16) · paper, 1 white sheet (Try this too) · yoghurt pots (keep the parts).

**Household items that set the result:** the phone screen. Range: not measured. The model runs three screen kinds (OLED; LCD with a narrow red; older LCD with broad bands) and every one gives red against blue clear (100 %); the family check is the white picture itself: if it shows a band of colours beside the line, the screen works.

**Top-up:** grating glasses, linear (single-axis), 500 lines/mm, 1 pack of 10 pairs, **about €16** (Q-046 answer (a), HUMAN_DIRECTIVES 28: the real family outlay is booked; listed in packs of 10 at USD 18.70, search 2026-12-04; model price). OP-3 uses 1 pair; the other 9 are spares (a second try, a lost or bent lens card, siblings). No later Core episode uses a grating (searched content/map/stations.yaml, design/JOURNEY.md, experiments/*/spec.md: BI-1 only recalls OP-3's result in words). Judgement call: the 9 spare pairs are declared as spares for a second try or siblings, not assigned to a later episode, because none uses one; no use is invented. **Fallbacks (round-1 fix):** no dark PLA: any colour, the caps' outsides coloured with two coats of black marker (model judgement, not tested); a lens too small for the window: the open strip is closed with paper and tape from inside (no second purchase). The grown-up cuts round one lens leaving its cardboard border; the second lens is a spare. The child never wears the glasses (one supplier marks such glasses not for children 12 and under). A grating is the only home-safe way to spread a light cleanly: a glass prism is excluded (no glass), and a CD splinters when cut. **Size check:** the lens film must cover the 30 × 20 mm window, and the card cut round it must be at least 36 × 30 mm and at most 46 × 46 mm; lens sizes of these glasses are not measured, so the Grown-up check has the family lay the lens over the window before cutting. See `experiments/OP-3/topups.csv`.

## 9. Safety notes (feeds the Grown-up check)
Rules applied, quoted from `design/GUIDANCE.md` §7.1:
- "**No lasers. No glass mirrors** — foil or acrylic mirror only." No laser, no mirror, no glass: the grating is plastic film on card.
- "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person." The lens card (≥ 36 × 30 mm) is taped inside the eye cap; the grown-up cuts it.
- "**Batteries:** none. No button or coin cells anywhere. Light comes from the phone torch." The light is the phone's screen (and, in Try this too, the phone torch on white paper).
- "**No fire, no mains electricity, no heat** beyond warm tap water." None.
- §7.3: test objects ≥ 30 mm; check before every session; younger children in the house; who does what; stop condition; story-world hazards; clean-up and disposal. No water, no tubes with liquid, no magnets, no pressure, nothing rotating or launched.
- **Orchestrator's limits, not GUIDANCE:** "never point it at the sun and never look at the sun" and "never shine the torch into anyone's eyes" (GUIDANCE §7 has no sun or eye rule; applied on page 3, repeated on page 7 and in Try this too on page 13). "The child never wears the grating glasses" (orchestrator's limit, from the supplier's age mark).
- No prompt line differed from GUIDANCE §7 in a way that loosens it; the sun line is stricter and is labelled.

| item | smallest dimension class | inspect each session | pinch / rotating / liquid |
|---|---|---|---|
| tube (OP-1) | ≥ 30 mm (50 mm) | yes (corners) | none |
| slit cap | ≥ 30 mm (53 mm); the slit's thin edge | yes (skirt) | none |
| eye cap | ≥ 30 mm (53 mm); rim against the face is rounded | yes (rim, skirt) | none |
| lens card (bought) | ≥ 30 mm (36 × 30 at least); captive, taped inside the eye cap | yes (tape) | none |
| spare lens and the glasses' frame | adult-only, kept out of reach | — | none |
| phone | held by the grown-up | — | none |
| child-safe scissors | adult-only (the day before) | — | — |

Session lines: supervision ("stay with your child for the whole session"), inspection (caps' rim and skirt, tube corners), "A broken bit: bin it straight away". **Stop if** the tube, the slit cap or the eye cap cracks, or the lens card comes loose; a new part is printed, or the card taped again, before the next session, never during it. Story-world hazards: Rosa's tablet stays in a grown-up's hands; the stairwell window shows the sun's rainbow on the wall and nobody looks at the sun; the printer runs with the children away. Clean-up: caps off, parts together with the lens card inside the eye cap, out of reach of under-3s, broken bits in the bin.

Who holds what (contract `load_steps`): nothing is loaded and nothing moves by itself. The grown-up holds the phone and changes the picture; the child holds the catcher with both hands. No job needs more than two hands from one person.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: la luce e i colori; osservare e descrivere fenomeni; Tecnologia: usare strumenti di osservazione e conoscere i dispositivi digitali di uso comune (lo schermo).
- **NGSS:** developing and using models (white as a mix of colours); planning and carrying out investigations (one variable: the picture); analysing and interpreting data (places on the results card); constructing explanations (CER); 4-PS4-2 and the crosscutting concept of patterns.

## 11. Licence provenance
- CAND-230: Woo & Ju, "3D-printed high-resolution smartphone spectrometer for education" (Phys. Educ. 2019), https://arxiv.org/abs/1805.05464 — arXiv non-exclusive distribution licence (not in the allowed list); read for understanding only (abstract).
- **Redesign from concept: no geometry, text or images copied.** A slit and a grating at the two ends of a tube is a standard instrument; the two caps for the OP-1 tube, the taped lens card and the four-picture method are original. No brand name appears in the title or child-facing text.

## 12. The answer and the story need
- **The answer:** a screen's white is its red, green and blue light shining together: the blue picture lights only the near end of the white picture's band, the green the middle, the red the far end, and the white lights all three places.
- **Give-away list (`answer.tokens`):** "all three are in the white", "white is made of red, green and blue", "red, green and blue together / at once", "red … far end", "blue … near end", "green … middle", "the tablet is not broken". Mechanism phrases (`answer.mechanism_tokens`): "spreads the light into", "each colour goes off at its own angle", "wavelength", "grating", "mix to make white", "add up to white". Part names are neutral (tube, slit cap, eye cap, lens card); the pictures are named by their colour, which is the variable, not the result. Pictures before page 11 show no band and no stripe (a question mark in the eye cap's view).
- **Story need:** Teo's Looker shows tiny red, green and blue dots on Rosa's new tablet, and no white ones (page 4); Rosa thinks the white is broken and will take it back to the shop on Monday (page 4). Only the child's results card says whether those three lights are the white. Resolved on page 12: all three pictures light places in the white band, so the white is the three together; nothing is broken, and Rosa keeps the tablet and calls her grandson Luca on it. Without the experiment nobody knows whether the white is broken.
- **Guesses (page 6):** Mira "My guess: none. White is just white." (wrong); Pia "My guess: only the blue. Her white looks a bit blue." (wrong); Teo "My guess: all three! I saw all three dots." (right, surface reason: what he saw, not how it works; the mechanism is first said on page 12 after the test).
- **Recall sentence (page 5, Pia):** "Our tube with the tiny hole showed that light goes in straight lines."
- **Explorer's Question:** "What is the white on a screen made of?" (9 words, no answer token).
- **Next Pull (page 12):** in the courtyard, a younger neighbour's paper rocket shoots out of a straw: "How far can a puff go?" (towards DY-1, station 19).
- **Glossary:** the line (not slit image, beam); band (not spectrum; "rainbow" only in the title and the hook); stripe (not bar, peak); near end / middle / far end (not left/right, top/bottom); picture (on the phone; not page, image); slit cap; eye cap (not eyepiece, viewer); lens card (not grating or film in child text); tube; catcher (not spectroscope).
- **Set-ups (`story_need.setups`):** "tiny red, green and blue dots", "no white ones", "back to the shop" (page 4); "white, red, green and blue pictures" (page 5).

## 13. Measurement procedure and expected values
- **One zero for every length:** the slit (the outer face of the slit cap). As built (`cad/oracle.json` `stations_mm`): tube front end 1.2 mm, tube back end and eye cap face (inside) 65.0 mm (OP-1 tube 63.8 mm), grating film about 64.8 mm (the lens card lies inside the tube's bore, taped on the eye cap's face; 64.7–64.85 for a 0.6–0.3 mm card), eye cap face (outside) 66.2 mm, rim 78.2 mm (stage 1 planned 65.3 and 78.5); the pupil about 6 mm (3–10, assumed) behind the rim plane, at 84.2 mm, so about 19.4 mm behind the film. The screen is about 50 mm in front of the slit. These are `model.py` INPUTS `L_film`, `film_to_rim`, `src_dist` and ASSUMPTIONS `pupil_back`.
- **What the child reads:** for each picture, where its light is in the band: near end (next to the line), middle or far end; and whether that place is lit with the white picture too (yes / no). **Start reference:** the line (the slit seen straight through). **End reference:** the far end of the white picture's band. **Tool:** eyes; the results card (no ruler). **Who holds:** the grown-up holds the phone, picture to the catcher, and changes the picture; the child holds the catcher with both hands. **Who reads:** the child, **the eye cap's rim resting round one eye, the other eye closed** (contract measurement `eye_at_rim`; the model's colours are computed for this eye), the slit about 5 cm from the middle of the screen (`slit_to_screen`). **Written or said:** a tick on the results card; look again if unsure.
- **Expected values (Grown-up only, page 10, upside down; words, no numbers):** from a hand away only the line; white: a band on each side, blue nearest the line, red farthest; red picture far end, green middle, blue a dim stripe at the near end; each place lit with the white picture too.
- **Expected-result model:** `experiments/OP-3/model.py`, `experiments/OP-3/expected.md`. **Effect size modelled, not bench-tested.** Every spectrum is assumed, not measured (screen kinds OLED 55 %, LCD narrow red 25 %, older broad-band LCD 20 %, shares assumed); place-judgement noise 0.12 of the band.
  - Red picture against blue picture (both bands): +0.70 of the band, ratio 4.2, **clear**; simulated homes 100.0 % clear, 0.0 % not visible; worst corner +0.57, ratio 3.3, clear.
  - Green against blue (9–12): +0.34, ratio 2.0, **marginal**; homes 0.5 % clear, 99.4 % marginal, 0.1 % not visible. Red against green: +0.37, ratio 2.2, marginal; homes 0.5 % / 96.7 % / 2.8 %. Marginal because the green stripe is wide and sits between the other two; the child places all three against each other on one card, and the order blue, green, red comes out right in 96.0 % of homes. The expect box says the green place is less sharp on some older screens. Worst corner for green: +0.21, not visible (reported; not a stop under HUMAN_DIRECTIVES 25, the homes are under 5 %).
  - Every coloured stripe sits in a lit part of the white band: 99.2 % of homes (the story's resolution rests on this and on red against blue).
  - **Planned failure (LESSONS 58):** a hand away (10 cm behind the rim) shows 0.00 of the band (0.00 in every corner; 0.16 at a short 7 cm hand), the rim round the eye 1.00: +1.00, ratio 4.7, clear; worst corner +0.84, ratio 3.9, clear. The failure holds over the whole assumed range.
  - Rejected first design (recorded): phone torch against screen, judged by a dark gap between green and red: nominal clear (ratio 3.9), but simulated homes 78.0 % clear, 20.0 % not visible (older broad-band LCD screens 91.9 % not visible): above the 5 % limit, so redesigned before any CAD.
- **Household items that set the result:** the phone screen (§8): not measured; three kinds modelled, red against blue clear on each.

## 14. Page plan
14 pages (`tools/booklet_format.py OP-3`; page ladder decision in `experiments/OP-3/pages.json`). Reading order, every block required unless marked.

16 pages since the page ladder (s2b3-r5-OP-3, 2026-12-04; `pages.json`): pages 1–9 as below; page 10 Rosa's tablet and the 9–12 Logbook; page 11 Try this too, another day, with its full safety block; page 12 What to expect (upside down); pages 13–14 comic part 2 (the old 11–12); page 15 the map, the science and Show someone (the old 13); page 16 everyday life and the activity (the old 14). The list below is the 14-page plan; `contract.json` `page_plan` and `content/OP-3/script.md` hold the 16-page one.
1. Cover: title, the catcher on the stairwell landing beside Rosa's tablet (no band shown), Explorer's Question, bands, difficulty 2, 40 / 50 min, about 0.8 h and 22 g (+ the tube if not printed), builds on OP-1 and OP-2.
2. What you need: who's who; parts (tube ×1 from the box camera, slit cap ×1, eye cap ×1); Needed; Nice to have; Top-up. Grown-up check: Plan (Essential up to page 15; pause after the white picture; times); the day before: printing, print pack, the tube line, clear the prints; test fit (both caps), no force, reprint before next.
3. Grown-up check, continued: lens card (never wear, orientation arrow, size check, cut, tape, spare, scissors); colour pictures; set-up; supervision; You do / The child does; light (never the sun, torch never in eyes); check before every session; bin broken bits; Stop if; under-3s; small parts; story hazards; clean-up; keep the parts; Ask, don't tell.
4. Panels 1–4: stairwell rainbow on the wall (sun through the window, nobody looks at it), Rosa's new tablet from Luca, Teo's Looker: tiny red, green and blue dots, no white ones; Rosa: back to the shop on Monday?
5. Panels 5–8: Hum Room, everyone named, recall (Pia), Ines prints a slit cap and an eye cap for the old tube, the lens card, the white, red, green and blue pictures.
6. Panels 9–12: three guesses, Guess-then-Go, hand-off; Guess first! box.
7. Build it: supervision, lens card, sun lines (repeated); parts strip; steps 1–6; both ▲ on the same side.
8. Try it 1: steps 7–9 (the first look from a hand away, say what you see, point at the middle); If it doesn't work (8 rows, the stop row among them).
9. Try it 2: How to look (rim round one eye, 5 cm, near end / far end); fair test; steps 10–13 (white, red, green, blue); results card.
10. What did you find? (which pictures' light is in the white; not sure yet); Rosa's tablet; 9–12 Logbook (CER); Try this too, another day (moved from page 13 by s2b2-r5-OP-3, with its full safety block); What to expect (upside down). Optional (priority 1): a contrast picture.
11. Panels 13–16: Teo from a hand away sees only the line; Pia: rim round the eye; the four pictures; Mira keeps her wrong guess.
12. Panels 17–20: Rosa's white is all three together, not broken; Teo's and Mira's why; the six Arc 3 marks in the Hum Room; Next Pull: the straw rocket.
13. Congratulations, circle 18, trail to 19; the science of light and colour (two diagrams, why for 6–8 and 9–12); Show someone. (Until s2b2-r5-OP-3, also Try this too, now at the end of page 10: another white light, white paper lit by the torch or a window (6–8 choice), the yellow picture (9–12), with "Never point the catcher at the sun and never look at the sun" and "Never shine the torch into anyone's eyes" repeated there.)
14. Screens and light in everyday life (4 tiles); activity K (PAGE12_ROTATION row 18): colour the stairwell scene where the rainbow falls on the wall, colours in order.

No text sends the reader back: the safety lines a step needs are repeated on page 7 and in Try this too (page 10); the help box is on page 8, facing the How to look box on page 9; the results card is on page 9 and page 10 asks only what it shows.

**Measured page fit** (`tools/page_skeleton.py scratch/OP-3/s1r5-OP-3/skel.md --numbers 2,3,7,8,9,10`, draft with every required and safety line at full type size):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 220.7 | 46.3 | 17.3 | 1 | yes | met |
| 3 | 194.8 | 72.2 | 27.0 | 1 | yes | met |
| 7 | 180.9 | 86.1 | 32.2 | 1 | yes | met |
| 8 | 170.2 | 96.8 | 36.3 | 1 | yes | met |
| 9 | 142.5 | 124.5 | 46.6 | 1 | yes | met |
| 10 | 117.1 | 149.9 | 56.2 | 1 | yes | met |

SKELETON OK. Every page meets the 10 % target; the tightest is page 2 (46.3 mm free), the first to overflow in an edition, since translations run 10 to 30 % longer. Page ladder: adult text 415.5 mm needs two adult pages (12 pages hold 248 mm: 167 mm over, more than a trim can save), so DECIDED 14 pages, 1 penalty point. (The first draft put the lens card and colour pictures on page 2, 7 mm over 267; they were moved to the top of page 3, where the day-before jobs run on.)

## 15. What depends on what
- **OP-1 tube 50 × 50 × 63.8 mm (unchanged) and the slit-to-film distance 64.8 mm (as built; planned 65.3):** page 2 tube line; page 7 steps 2–3; `model.py` INPUTS `L_film` (slit blur, places); the eye position.
- **Slit 0.8 × 20 mm, upright, and the ▲ marks:** page 7 steps 1–4; page 8 help row (colours up and down); `model.py` ASSUMPTIONS `slit_w`.
- **Eye cap window 30 × 20 mm, hood 12 mm, rim 78.2 mm from the slit (as built; planned 78.5):** page 3 lens-card size check; page 8 help row (only a line); page 9 How to look; `model.py` INPUTS `W`, `film_to_rim`; the planned failure.
- **Lens card at least 36 × 30, at most 46 × 46 mm:** page 3; the eye cap and the tube's 47.6 mm bore (stage 2A asserts it: the card lies inside the bore, clear of the ribs, never clamped, so the tube's end rests on the eye cap's face whatever the card's thickness).
- **Skirt 50.45 mm (L 50.65), as the OP-1 lids:** page 2 test fit; page 8 help rows.
- **Slit about 5 cm from the screen:** page 8 step 7 and help row; page 9 How to look; `model.py` `src_dist`.
- **Colour pictures in `dist/print/OP-3/screens/`:** page 3; pages 9–10; page 13 (yellow). Written by `experiments/OP-3/cad/op_3.py --screens` (master in `experiments/OP-3/screens/`); re-run after `tools/print_pack.py`.
- **Grating 500 lines/mm:** page 2 top-up; page 8 help row (second band); `model.py` `lines_mm`.
- **Mass and print time (as built: about 22 g, 0.8 h; tube about 18 g, 0.5 h):** page 1 facts; page 2 Times.
- **Plates on a 220 mm bed (1):** page 2 print pack line.

## 16. Stage 2B notes (s2b-r5-OP-3, 2026-12-04)
- Judgement call: page 3 carries a short "What to expect" (the planned first look and where the full answer is) and the full ranges stay in the upside-down box on page 10, because the full text on page 3 put the page 55 mm over 267 mm, and page 10's box is grown-up text on the page where the adult checks the result.
- Judgement call: the "What did you find?" questions (guess ticked again, not sure yet) sit on page 9 under the results card, and the 9–12 Logbook on page 10 has its own spaces filled at step 15, because page 10 does not face page 9 and no question may send the child back to the card.
- Judgement call: the reader's own Best Wrong Guesses box (contract optional) is not printed; the ritual stays in panels 16–17, because page 10 needs room for 2C fixes.
- Judgement call: the lens card's arrow is drawn "along the way the colours spread" (contract `lens_orientation` changed from "across"), because features.json puts the arrow along the window's long side, the way the colours spread, and "across" reads as at right angles.
- Judgement call: the glossary's banned "page" for "picture" is narrowed to "white / red / green / blue / yellow page", because the bare word also bans "turn the page" and Mira's Best Wrong Guesses; the recall sentence becomes "Our tube with the tiny hole showed light going in straight lines." (12 words, the 6–8 cap); `why_912` and `eye` are split into sentences of at most 18 words, `why_68` ends "places together" (12 words).
- From stage 2A (orchestrator note): mass 22 g, about 0.8 h, 1 plate; eye_at_rim 78.2 mm. Contract `measurements` and `model_checks` updated. The §14 page plan's "about 0.5 h, 17 g" is superseded by these numbers.
- Added story-world hazard (safety): Teo's magnifier is used only in the shade (it can focus the sun and burn); the stairs; the straw rocket never blown at anyone. Named on page 3 and kept in every scene line.

## 17. Stage 2C fixes (s2cfix-r5-OP-3, 2026-12-04)
- Dark filament for both caps is now on page 2 (contract `adult_prep` dark_filament); `HOW_TO_PRINT.md` still needs the same line (stage 2A / print pack).
- "Never use a laser pointer with the catcher." is on page 3 and in page 13's Try this too (GUIDANCE 7.1 "No lasers"; contract `no_laser`, `laser_13`).
- Panel 20 (and the premise): the paper rocket has a rounded, soft nose (F15).
- Judgement call: the Lens card job starts at the foot of page 2 and runs on over the page break, and Clear the prints is its own paragraph, because with every 2C line added pages 2 and 3 fit 267 mm only with this split (page 2 257.3 mm, page 3 263.9 mm); the contract's `never_wear` and `lens_card` lines move to page 2.
- Judgement call: the 9–12 Logbook on page 10 no longer copies the places from the page 9 card (step 15 removed); its Evidence line asks the child to say or write the three places just seen, in its own spaces, because pages 9 and 10 are the two sides of one leaf and the copy step sent the child back and forth.
- Judgement call: the grown-up's expected result for Try this too (yellow picture; torch and daylight on paper, order only) is printed in the upside-down What to expect box on page 10, not on page 13, because page 13 is already over 267 mm; the adult does not need it to run Try this too.
- Judgement call: the optional `eye` statement is not printed on page 13 (its contract text is corrected to "best"), because page 13 does not fit; it is the first optional block in the cut order.
- Judgement call (s2b2-r5-OP-3): Try this too moves whole, with every safety line, from page 13 to the end of page 10, after the Logbook and before the upside-down What to expect box (which already holds its expected result), because it is an another-day session and page 13 was 115.2 mm over 267 mm. Page 13 now fits (233.4 mm); page 10 measures 369.4 mm, 102.3 mm short, and pages 7–9 have only 90.2 mm free in all, so the orchestrator runs the page ladder.
