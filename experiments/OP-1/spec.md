---
exp_id: OP-1
code: OP-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Upside-down Window"
tier: core
week: 16
arc: 3
branches_from: null
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 43, 9-12: 53}
print_hours: 1.9     # model estimate from cad/check_mesh.json (stage 2A, 2026-12-03; not sliced): 1.94 h, 1 plate on a 220 mm bed
filament_grams: 64  # model estimate from cad/check_mesh.json (stage 2A, 2026-12-03; not sliced): 64.0 g (fx-r5-OP-1-3: wider lid pads)
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-233]
licence_provenance: redesign-from-concept
status: prepared
---

# OP-1 — Upside-down Window

> **Stage 1, run 5 (s1r5-OP-1, 2026-12-03): done.** Pages: 14, decided by `tools/page_ladder.py`; every measured page fits (`SKELETON OK`, §14). Print tier estimate: light (about 59 g, 1.7 h, a hand model of four thin-walled parts; §7). The prepared design (telescoping tubes, five plates, foil plate, dark cloth, phone arrow, similar-triangle measurements, about 68–78 g) is replaced by a smaller one: one camera tube, one viewer, two lids. Nothing here has been drawn in CAD, sliced, printed or bench-tested.

> **Stage 2A, run 5 (s2a-r5-OP-1, 2026-12-03): CAD done** (`cad/op_1.py`). As built: about 64 g and 1.9 h (model estimate, `cad/check_mesh.json`; not sliced), print tier light, one plate on a 220 mm bed and one on a 180 mm bed; part names and counts unchanged. Changed from the hand model: the lid and viewer fits gain two thin ribs (a light spring fit, so the parts stay on), the numerals are cut into the lids' outer faces (not raised), the viewer is 32 g (not 27 g).

> **Stage 2C fix, run 5 (s2cfix-r5-OP-1, 2026-12-03).** Aligned with the stage 2B script and the 2C fixes (`judges/logs/OP-1/script_review_fixes.md`): the Explorer's Question is "Small hole or big hole: which makes the street picture sharp?" (11 words); Build is steps 1–4 and Try it steps 5–18 (6–8: steps 1–15 and 18; 9–12 also 16–17, a second look with lid 1); step 5 is four big steps from the window (about 2 m), so the window's picture (about 20 to 39 mm from 2 to 4 m) fits the 46 mm viewing opening; My card is on page 9. The Story Return changed: a shutter lid with a 2.5 mm hole gives no visible wall picture in the model (`model.py`, the story's own set-up), so Ines prints Rosa a camera, its one lid gets the hole the result chose, and Rosa sees the street through it in the Hum Room. Stage 2A revision (s2a2-r5-OP-1, 2026-12-03): `cad/op_1.py` oracle() now computes img_max at o = 2000 (39 mm), as the contract plans; no geometry changed. Parts, counts and sizes are unchanged.

## 1. Concept
**One concept:** light goes in straight lines, so a hole makes an upside-down picture, and a smaller hole makes the picture sharper but dimmer.
**One variable:** the size of the hole. Lid 1 has a small hole (2.5 mm), lid 2 a big hole (8 mm). Everything else stays the same: the same window, the same place, the same eye.
- **6–8:** light from the top of the window goes straight through the hole and lands at the bottom of the screen, so the picture is upside down. A small hole lets only a thin bit of light through from each place, so the picture is sharper; a big hole makes it brighter but fuzzier.
- **9–12:** every point of the window lights a spot on the screen about as wide as the hole. Small spots make a sharper picture; big spots overlap more and make it fuzzier. A bigger hole lets in more light (about (8 ÷ 2.5)², so about 11 times with the printed holes: model 10.8, the booklet's figure), so the picture is brighter. The picture's size does not depend on the hole.

Science note (judge M): no lens. The text never says the hole "focuses" light. Lid 1 is "sharper", never "perfectly sharp"; at 2.5 mm the spot is still about 2.5 mm wide. Diffraction is negligible at these sizes (about 0.03 mm, `model.py`).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | builds the camera (paper, viewer, lid), aims it at a window, meets the grey screen, then sees the picture with each lid and chooses the lid for Rosa's camera | the same, plus a second look with lid 1 (steps 16–17) and the Logbook |
| reading | read-aloud by the adult | reads the Logbook, the 9–12 science text and Mira's choice alone; the Build and Try it steps are read aloud for both bands (reading_scope: all-read-aloud) |
| steps the child does | steps 1–15 and 18 (four build steps, twelve Try-it steps) | steps 1–18 |
| prediction form | pick a picture card: lid 1, lid 2, or both the same | a sentence and a reason: "I think lid __ makes the sharper picture, because …" |
| record | the card: sharp or fuzzy, bright or dim, which way up (tick, say it or write it) | the same card |
| why-it-works | contrast picture: the window, the hole, two straight lines crossing at the hole, with lid 1 and with lid 2; ≤ 2 sentences | Claim–Evidence–Reasoning (Logbook, page 10) and a sketch: one line from the top and one from the bottom of the window through the hole |
| 6–8 choice (changes the outcome) | chooses the lid for Rosa's camera on page 9 from their own result ("Rosa wants to see the street. Which lid would you print for her? I choose lid ___, because ___", round 2, judge C); in the comic the children choose from theirs (Mira: "So Rosa's lid gets the small hole!"); in Try this too chooses what to aim at, led by someone waving (which way does the hand move?) | the same |
| show someone | asks someone to guess which lid gives the sharper picture, then lets them look | the same, and explains with the sketch (booklet p13: "9–12: explain it with your sketch.") |

## 3. Pedagogical devices used
- **POE** (since MS-1): guess on page 6, look on page 8, explain on pages 11–13.
- **CER (9–12)** (since MC-1): Logbook on page 10, with the child's own card as evidence.
- **Productive failure** (since MS-1): the grey screen. Try it step 7 has the child look from a hand away first; step 8 asks the child to find a way; the fix (rim round one eye, other eye covered, count to 20) is in steps 9–11 as the next steps to do, and its reason only in the If-it-doesn't-work box and in the Story Return. Helper line: "If the screen is grey, let it be grey."
- **Fair test** (since FL-1): one change only (the lid); same window, same place, same eye. The recall sentence states it (§12). No repeated trials and no middle value here: the result is a look, not a number.
- **Dialogic prompts** (since MS-1): "Where could the extra light come from?", "What is behind your head?", "Which lid would you choose on a cloudy day?"
- **Best Wrong Guesses** (introduced here, `design/STORY_BIBLE.md` §5, Arc 3 first episode): Mira's wrong guess ("both the same") becomes the first entry on a new page at the back of her Logbook; page 12 shows the box the reader may copy in their own notebook. Its first entry is this episode's guess only (no back-reference to another booklet).
- **Guess-then-Go** and the **trail of discovery stamps** as before.
- **Difficulty: 1, unchanged.** The design removes the selection record's extras (no measurement, no foil plate, no telescoping) and adds no new skill: push-fit parts and looking. Comparable: Core difficulty-1 entries MA-1, FL-2.

## 4. Builds on
- **Earlier episodes:** FL-1, fair test: change one thing (the recall sentence, §12). MS-1: Guess-then-Go. Light arc entry. (Changed from the selection record, which named only MS-1's "estimate then measure": this design has no measurement. JOURNEY's builds-on line for OP-1 should read "FL-1: fair test, one change (FL-1); light arc entry". Stage 1 does not edit JOURNEY.)
- **Parts made here for later:** the camera tube (50 × 50 mm outside, open both ends) is the body OP-3's spectroscope reuses; its outside size is the standard. The clean-up line says "Keep the tube: circle 18 (Rainbow Catcher) uses it again." (round 2, judge H)
- **Prerequisites for an optional entry:** not applicable (Core). Side-quests OP+1…OP+5 branch from here.

## 5. Episode premise
Arc 3 opens in the Stairwell. On the third-floor landing, a hole the size of a coin in the old wooden shutter throws a big, faint, upside-down picture of Spindle Street onto the wall facing it. Signora Rosa would love to watch the street, but it is so faint. Ines will print Rosa a camera, and the printer can make one lid for it tonight: which hole should it have? The children print a lensless camera with two lids to find out. Full premise: `content/OP-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** aimed at a window with daylight from four big steps away (about 2 m), room lights off, the rim round one eye and the other eye covered, after about 20 seconds: with lid 1 a dim, sharper (still a little soft) picture of the window, upside down (and left-right swapped); with lid 2 the same picture, about 11 times brighter and clearly fuzzier. Same size with both lids (about 20 to 39 mm tall for a 1.2 m window 2 to 4 m away; closer, it fills the 46 mm viewing opening).
- **Designed expected failure (productive failure):** Try it step 7: "hold the viewer one hand-width from your eye" (round 2, judge R: plainer than "from a hand away"). Room light falls on the back of the paper and the screen is just grey. Teo meets it in the comic on page 11 ("It's broken!"), after the reader has met it on page 8. Steps 9–10 then have the child rest the rim round one eye and cover the other; why it works is said only in the If-it-doesn't-work box ("Only grey, no picture?") and in the Story Return ("What is behind your head?" "Light from the room!"). Modelled (§13): grey in 92.6 % of simulated homes, faint in 6.3 %, a picture in 1.1 %. Robust; the help row covers the 7 %.

| symptom | cause | recovery |
|---|---|---|
| Only grey, no picture (the designed failure) | room light reaches the back of the paper through the viewer | rest the rim round one eye, as close as it goes, cover the other eye, count slowly to 20 |
| Light at the side of the rim (near the nose) (round 1, judge K) | the flat square rim does not seal on every face | a grown-up cups a hand round the rim to close the gap, then count to 20 again; whether a nose notch is needed is a bench test (print_notes, Needs a human) |
| Still grey with the rim at the eye | room too bright; eyes not yet used to the dark | a grown-up turns off every light in the room; aim at the brightest part of the window |
| Too dark with one lid | dull day or dark scene (model: lid 1 grey in 2.9 % of homes) | wait longer; try again on a brighter day (the pause point allows it) |
| A glow through the walls | pale filament lets light through | a grown-up wraps the tube and the viewer in one layer of foil (about 30 cm of a kitchen roll), leaving the ends bare where the lids and the viewer slide on, so the fits are unchanged; pale lids are printed dark before the next session, never wrapped (`model.py` glow(): pale tube and viewer grey the picture, contrast 0.03; foil brings it back, 3.2; a pale lid face is lit by the window and greys it, 0.01; foil on a lid would have to be torn round the hole, which changes the hole) |
| Creases or shadows on the screen (round 2, judge M: with no lens the screen distance hardly changes sharpness, so a fold shows as creases or shadows, not blur) | paper folded or loose | pull the viewer off, use a spare square, push the viewer on again; no square left: stop, a grown-up cuts a new one after the session |
| Fuzzy with both lids, with flat paper (round 1, judge K; round 2: you can still tell which lid is brighter) | eyes that cannot focus 78 mm away (most grown-ups; some children, with or without glasses) | try with and without glasses, or let someone else look; compare which lid is less fuzzy. Pages 3 and 8 say "Glasses? Try with and without them" (short sight helps up close, far-sight glasses may not) |
| A lid's hole closed or not round after printing (round 1, judge K) | first-layer squish or stringing | found at the test fit (page 2): print that lid again before the session; never poke it open |
| A lid or the viewer falls off (fit, loose) | printer prints large | one layer of tape round that end of the tube (the adjustable shim) |
| A lid or the viewer won't go on (fit, tight) | printer prints small | stop, never force; a grown-up prints the L set before the next session |

No recovery uses a blade, sanding or a tool outside the kit.

## 7. Time, weight and printing
- **Printing (as built, stage 2A; `cad/check_mesh.json`, model estimate, not sliced):** walls 1.2 mm (GUIDANCE §5.3 minimum for non-load-bearing walls; nothing here carries load), the viewer sleeve 1.6 mm (it carries a rib and the size letter).
  - tube: 50 × 50 outside, 47.6 inside, 63.8 mm long, open both ends, outside corners rounded 3 mm: 18.1 g, 0.51 h
  - viewer: sleeve 12 mm (inside 50.65 mm), inside step to the viewing tube (inside 46 mm; the stop), rim flared at 45° to 60 × 60 mm and rounded; 60 × 60 × 90 mm: 32.3 g, 0.90 h
  - lid 1, lid 2: face 1.2 mm with the hole, skirt 8 mm (inside 50.45 mm), 52.85 × 52.85 × 9.2 mm: 6.8 g each, 0.19 h each
  - **Replacements (round 1, judge B):** a lid about 7 g (L set 6.8 g), the viewer about 32 g (L set 32.5 g), the tube about 18 g; page 2 gives these from `cad/check_mesh.json` (fill_story `{{grams:…}}`).
  - **total about 64 g (64.0), 1.9 h (1.94), one plate. Tier: light** (≤ 72 g and ≤ 3.6 h, 0 points; 11.1 % under 72 g). Stage 1's hand model said 59 g / 1.7 h; the viewer is the difference.
- **A1 mini: native fit** (the largest part, the viewer, is 60 × 60 × 90 mm; all four parts on one 180 mm plate).
- **Fits with objects we do not print:** viewer sleeve inside 50.65 mm over the camera tube (50.0 mm) with thin printer paper between them on all four sides (80 gsm paper, about 0.1 mm thick): 0.45 mm sliding clearance + 2 × 0.10 mm paper; the sleeve's inside corners (radius 1 mm against the tube's 3 mm) leave about 1 mm for the paper's folded corners. Lids: 50.45 mm inside over the tube (printed to printed, sliding +0.45). Both have two thin ribs (0.35 mm) on opposite inside walls that press lightly on the tube (0.125 mm per side), so a lid or the viewer stays on when the camera is tipped; pulled straight off by hand. Fit variant: an L set (lids and viewer +0.20 mm) in `fit_variants`; adjustable feature: one layer of tape round the tube end. Full table: `cad/print_notes.md`.
- **Print notes (as built):** dark filament (black best); lids outer face down (the hole and the cut numeral on the bed; the hole has a 0.4 mm land and a 45° countersink inside, so its edge is thin); tube on end; viewer sleeve down, rim up (the rim is the last layers, so it is smooth); no supports, no brim; hole sizes 2.5 and 8.0 mm as drawn.
- **Family session:** 6–8: 38 min; 9–12: 48 min.
- **Adult prep:** the day before: print about 1.9 h (unattended), test fit 2 min, cut the paper 2 min. Session day: set-up 3 min (window, lights off, clear the floor).
- **Sum (session day):** set-up 3 + session 38 + clean-up 2 = **43 min (6–8, cap 45)**; 3 + 48 + 2 = **53 min (9–12, cap 60)**.
- **Weather note (not a season flag):** any day with daylight works; a bright day gives a brighter picture. Model: lid 1's picture is seen in 91 % of simulated homes, faint in 6 %, grey in 2.9 % (§13).

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| tube | the camera body; light-tight; paper screen on its back end; lids on its front end; reused later as a body | 50 × 50 × 64 | PLA, black or dark | — |
| viewer | slides over the paper on the back end and holds it flat; the child looks in through its rounded rim | 60 × 60 × 90 | PLA, black or dark | L set if tight |
| lid 1 | front lid with a 2.5 mm hole; numeral "1" cut into its outer face | 53 × 53 × 9 | PLA, black or dark | L set if tight |
| lid 2 | front lid with an 8 mm hole; numeral "2" cut into its outer face | 53 × 53 × 9 | PLA, black or dark | L set if tight |

No part holds a bought object, so there are no S/M/L sizes from the fit coupon; the one fit (printed sleeve over printed tube) has an L set and a tape shim.

**Home kit, Needed:** paper: thin white printer paper, 3 squares of 80 × 80 mm (a grown-up cuts them the day before with scissors and a ruler, grown-up only; two are spares, round 2, judges K and F: no scissors in the session). Clean-up: the rim is rinsed under the tap and left to dry, or wiped with kitchen paper, and cleaned the same way before someone else looks (round 2, judges B, N, F: no cloth, which is not in HOME_KIT). HOME_KIT: "paper". The result depends on the paper only through how much light it lets through: modelled over 0.15–0.35 transmission (`tau`), all clear (§13). Any thin white printer paper works; card lets too little light through, so the Needed row says "thin white printer paper" and no other check is needed.
**Home kit, Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 13) · coloured pencils or markers (map and last page) · tape (a loose lid or viewer) · aluminium foil, about 30 cm (wrap a pale tube and viewer, §6) · a smartphone (Try this too: a bright picture to aim at) · a yoghurt pot (keep the parts). All in HOME_KIT under these names (paper, pencils, markers, tape, aluminium foil, a smartphone with torch and camera, yoghurt pots).
**Not used (was in the prepared spec):** dark cloth or towel (not in HOME_KIT; the viewer and a dim room do its job), paper clip and foil plate (a sharp wire; a printed 2.5 mm hole replaces it), phone arrow and ruler (no measurement).
**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
| part or item | smallest dimension class | inspect each session | pinch / rotating / load | notes |
|---|---|---|---|---|
| tube | ≥ 30 mm (50 × 50 × 64) | yes (thin walls, corners) | none | kept for a later station |
| viewer | ≥ 30 mm (60 × 60 × 90) | yes (rim must stay smooth) | none | rests on the face round one eye |
| lid 1, lid 2 | ≥ 30 mm (53 × 53 × 9) | yes (skirt corners) | none | — |
| paper squares | ≥ 30 mm (80 × 80) | no | none | adult cuts them |
| scissors (prep only) | adult-only | — | sharp | never in the session |
| smartphone (Try this too) | ≥ 30 mm | no | none | screen only, never the torch at an eye |

**GUIDANCE §7 rules applied, quoted word for word:**
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer." → page 2.
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present)" → every part is over 30 mm; the scissors are used by the adult the day before only ("The scissors stay with you", page 2).
- §7.1: "**No lasers. No glass mirrors** — foil or acrylic mirror only." → none used; the episode uses daylight.
- §7.1: "**Batteries:** none. No button or coin cells anywhere. Light comes from the phone torch." → no batteries in any part; the light is daylight (the phone screen only in Try this too).
- §7.1: "**Pressure:** nothing sealed is pressurised" → not applicable (no water, no air, no pressure, no load).
- §7.1: "**Magnets:** at most one magnet per build" → none.
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part." → page 3, adapted to the tube, viewer and lids.
- §7.3: "**Younger children in the house:** one under-3s sentence that names the broken bits … and where small or loose parts are stored out of their reach" → page 3.
- §7.3: "**Who does what:** a "You do: … / The child does: …" split" → page 3.
- §7.3: "**Stop condition:** an explicit "Stop if …" line naming what ends the session (a crack, a leak, a loose part) and what to do then" → page 3 names the tube, the viewer and the lids, and sore or watering eyes.
- §7.3: "**Story-world hazards:** every hazard the comic shows (open water, a tool, a height) is named here with its rule" → the landing by the stairs (page 3) and the story's printer.
- §7.3: "**Clean-up and disposal:** what is kept for later episodes, what is recycled, and that broken bits go in the bin." → page 3.
- §7.3 "Spills" and "Liquid in tubes or syringes": not applicable (no liquid).

**Lines added in this spec (not GUIDANCE §7 rules; GUIDANCE has no sun or eye rule):**
- "Never look at the sun, and never aim the camera at the sun." (page 3, repeated in full on pages 7 and 8; the comic never shows the sun in the camera's view). Projecting the sun through a pinhole is itself safe; the risk is a child looking at the sun while aiming.
- "Look only while standing still. Never walk with the camera at the eye, and never use it on stairs." (page 3; repeated on page 8). The story is on a landing beside the stairs.
- "The rim rests gently round one eye; never press hard." and the stop line for sore or watering eyes (pages 3 and 8).
- "Turn off the room lights. Clear the floor between the child and the window." (page 3, set-up).
No line in my prompt differs from GUIDANCE §7.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: "la luce … si propaga in linea retta"; osservare, descrivere e interpretare fenomeni; Tecnologia: realizzare un oggetto e verificarne il funzionamento.
- **NGSS:** developing and using models (a straight-line model of light); planning and carrying out investigations (one change: the lid); constructing explanations; 4-PS4-2 as the link (light entering the eye lets objects be seen; here a straight-line model of light explains the picture), with the K-5 practice of developing and using models. Content link stated outright: light travels in straight lines. (Round 1, judge G: 1-PS4-3, light passing through materials, was a weak fit and is dropped.)

## 11. Licence provenance
- CAND-233: ANU Science, "Make a pinhole camera", https://science.anu.edu.au/engagement/science-lab-experiments-home-school/make-pinhole-camera (© ANU); KiwiCo "Wearable solar viewer", https://www.kiwico.com/diy/stem/quick-easy-experiments/wearable-solar-viewer (all rights reserved). Not allowed to copy; read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** The camera obscura is a centuries-old idea; the printed tube, viewer and two-lid comparison are original.

## 12. The answer and the story need (generator-only; mirrors `contract.json`)
- **The answer:** lid 1 (the small hole) gives the sharper, dimmer picture and lid 2 (the big hole) a brighter, fuzzier one; with both lids the picture is upside down and the same size.
- **Give-away list:** a lid or hole paired with "sharp/sharper" or "fuzzy/fuzzier/bright/brighter/dim/dimmer" as a result ("lid 1 gives a sharp…", "the big hole makes it fuzzy"); "the picture is the same size"; any picture before page 11 that shows the screen's picture sharp with lid 1 or fuzzy with lid 2. Neutral part names: lid 1, lid 2 (numbers). The hole sizes are the variable, not the answer, and may be drawn and named ("small hole", "big hole"). The upside-down picture is the given (title, hook), not the answer.
- **Mechanism (never in a guess, never before page 11):** "straight line(s)", lines crossing at the hole, "a thin bit of light", spots that overlap or spread, "each point".
- **Story need:** the shutter's coin-sized hole throws a faint, upside-down street picture on the landing wall facing it; Signora Rosa wants to watch the street; Ines will print Rosa a camera and "The printer can make one lid tonight" (Ines, page 5), so the hole must be chosen before printing. Resolved on page 12 by the child's result: lid 1 is sharper, so the children choose the small hole for Rosa's lid (Mira says it); next morning in the Hum Room Teo looks through Rosa's camera, standing still, rim at his eye, lights off, and calls out the bus going by upside down; Rosa listens (round 1, judge M: a grown-up cannot focus 78 mm from the eye, so Rosa does not look herself; stage 2C: a shutter lid with a small hole gives no visible wall picture, `model.py`). Without the test the children cannot know which hole to print, so the story does not end the same way.
- **Guesses (page 6, Guess-then-Go; each reason is a surface feature):** Pia: "My guess: the big hole." "Big hole, big picture!" (wrong). Mira: "My guess: both the same." "It's the same street." (wrong; it becomes her first Best Wrong Guess). Teo: "My guess: the small hole." "Coil is small, and Coil is great!" (round 2, judge R: plainer in translation) (right, for a surface reason; the mechanism is first said after the test).
- **Recall sentence (page 5, Mira):** "Fair test: change one thing each time." (FL-1's idea, restated; no booklet named.)
- **Explorer's Question (11 words):** "Small hole or big hole: which makes the street picture sharper?" (round 1, judge M: "sharper", the comparison the experiment shows) It names both options and no result.
- **Next Pull (page 12):** in the lift, two mirror walls meet in a corner (90°); Teo sees three more Teos, about full size, one in each mirror and one in the corner (round 2, judge M: the picture matches a corner, not facing mirrors); Coil's antennae "?". (Next Core station: OP-2, station 14.)

### Glossary (one word per idea)
| child word | banned synonyms |
|---|---|
| picture | image, projection |
| screen (the paper in the camera) | film |
| hole | pinhole, aperture |
| lid | cap, plate |
| viewer | eyepiece, hood |
| fuzzy | blurry, blurred |
| sharp | crisp, focused, in focus |
| straight line | ray, rays, beam, beams |

### Science statements × variants (truth table; stage 2A checks them against the model)
| statement | lid 1 | lid 2 | no lid (open tube) |
|---|---|---|---|
| "Light goes in straight lines. Light from the top of the window goes through the hole and lands at the bottom of the screen, so the picture is upside down." | true | true | not used (no picture) |
| "Each point of the window lights a spot on the screen about as wide as the hole. Small spots make a sharper picture; big spots overlap more and make it fuzzier." | true (spot about 2.5 mm: sharper, still a little soft) | true (spot about 8 mm) | not used |
| "A bigger hole lets in more light, so the picture is brighter." | true | true (about 11 times, model 10.8) | not used |
| "The hole changes how sharp the picture is, not how big it is." | true | true | not used |

### Model checks (text against the model's own outputs)
| where | text | model output | result |
|---|---|---|---|
| p4 hook, p12 return (round 1 fix) | the coin-sized shutter hole gives a faint wall picture; Rosa's camera with a small-hole lid gives a sharper, brighter-looking one in the dark viewer, seen by Teo (a grown-up cannot focus 78 mm from the eye) | wall spot 23 mm at 2.5 m = 0.009 rad, lid 1 spot 2.5 mm at 65 mm = 0.038 rad: the wall picture is NOT fuzzier in angle than lid 1's, so the hook's complaint is faintness (wall luminance 0.022 cd/m² nominal on a lit landing) | ok after round 1 (judge M) |
| p4 hook, p12 return (stage 2C, superseded) | a coin-sized shutter hole gives a fuzzy wall picture; Rosa's camera with a small-hole lid gives a sharp one | spot = d (1 + s/o): the 20 mm hole spreads each point about 23 mm on the wall (seen in 71 %, faint in 29 % of fully dark landings); Rosa's camera = lid 1 with the rim at the eye, seen 91 % | ok (stage 2C) |
| p12 (old ending, not printed) | a shutter lid with a 2.5 mm hole gives a wall picture | wall luminance 0.00035 cd/m² nominal, 64 times dimmer than the coin hole; grey in 100 % of landings even fully dark | not visible: ending changed (stage 2C) |
| p11 "It's broken!" (grey from a hand away) | grey, no picture with lid 1 | c_small_away = 0.038 nominal; grey in 92.6 % of homes | ok |
| p11–12 lid 1 sharper, lid 2 brighter and fuzzier | as stated | blur_small 2.5 mm, blur_big 8.2 mm, difference 5.6–6.5 mm, clear (ratio ≥ 5.6) in every case; bright_ratio 10.8 (9.1–13.7) | ok |
| p12 Pia: "Same size! Just fuzzier." | same size with both lids | window_img = Hw s / o, no d in it | ok |
| p10 What to expect | 20 to 39 mm (2 to 4 m); about 11 times; about 8 and 2.5 mm; about 20 seconds | window_img 19.5 (o 4 m) to 39 (o 2 m) mm; bright_ratio 10.8; blur 8.2 and 2.5 mm; 20 s is the dark-adaptation assumption behind the 0.01 cd/m² threshold | ok (20 s: assumed, not measured) |
| p9 help "Too dark with one lid? … a brighter day" | brighter day → brighter picture | lum_small ∝ L_s: 0.018 (dull) to 0.37 cd/m² (bright) | ok |
| p9 help "Still grey? turn off every light" | less room light → more contrast | c_small_pressed: L_room 8 → 7.7, 80 → 0.51 | ok |

## 13. Measurement procedure and expected values
The child measures nothing with a tool: the record is a look (sharp or fuzzy, bright or dim, which way up), said or written on the card. The numbers below are for the grown-up's What to expect box only (page 10, upside down) and are computed by stage 2A from the CAD and `model.py` into `oracle.json`:

| id | what | unit | value (model) | tolerance |
|---|---|---|---|---|
| img_min | picture height of a 1.2 m window 4 m away | mm | 20 (19.5) | 2 |
| img_max | the same, 2 m away (step 5: four big steps) | mm | 39 (39.0) | 2 |
| spot_small | spot width, lid 1 | mm | 2.5 | 0.3 |
| spot_big | spot width, lid 2 | mm | 8 (8.2) | 0.5 |
| bright_ratio | lid 2 brightness ÷ lid 1 | × | 11 (10.8) | 2 |

**Expected-result model:** `experiments/OP-1/model.py`, report `experiments/OP-1/expected.md` (`tools/expect.py OP-1`). Effect size modelled, not bench-tested.
- **Light through the walls (round 1, judge B; `model.py` glow(), `expected.md`):** lid 1 contrast with the rim at the eye: all parts dark 3.06 (seen); pale tube and viewer 0.03 (grey); pale tube and viewer in one layer of foil 3.20 (seen); pale lids 0.01 (grey). Foil is for the tube and the viewer only (about 30 cm, the ends bare where the lids and viewer slide on); pale lids are reprinted dark. Transmissions assumed (dark PLA 0.0002, pale 0.2, foil 0.0001 at 1.2 mm), not measured; a bench note is a Needs a human line in print_notes. Round 3 (judge B #9, the orchestrator's decision r3 (3)): the foil row is an untested model fix, kept on page 9 and in the Nice to have row; no bench test is recorded yet. Needs a human: the foil bench test in print_notes (record the printer, the foil and whether lid 1's picture is seen); if it fails, the row becomes 'a grown-up prints them again in black or another dark colour before the next session' and foil leaves page 2 and §8.
- **One zero:** every length is measured from the hole (the outer face of the lid). The screen is s = 65 mm behind it (the paper on the back end of the 63.8 mm tube plus the 1.2 mm lid face); the window is o = 2 to 4 m in front of it (step 5: four big steps).
- **Effect 1 (lid 2 fuzzier than lid 1):** clear, ratio 6.2 nominal; 5.6 with every assumption at its worst together (d_small 2.1, d_big 7.6, o 4000); clear in 100 % of simulated homes.
- **The picture with lid 1 (rim at the eye):** seen 91.0 %, faint 6.1 %, grey 2.9 % of 20 000 simulated homes (light levels and leak log-uniform over their ranges). Passes HUMAN_DIRECTIVES 25 / Q-042.3 (not visible < 5 %, clear ≥ two thirds). With every assumption at its worst at once (dull scene 400 cd/m², a sunny room 80 cd/m² behind, leak 5 %) it is grey: reported, not a stop; the help rows "Still grey?" and "Too dark with lid 1?" cover it.
- **Lid 2 (rim at the eye):** seen 100 %.
- **The planned failure (lid 1, eye a hand away):** grey 92.6 %, faint 6.3 %, seen 1.1 %. Its story pattern (Teo sees grey, the rim fixes it) holds in about 93 % of homes; the 7 % who see a faint picture still see it improve with the rim. Not marginal; kept as the designed failure.
- **First design, rejected by the model:** a 2.0 mm small hole 70 mm from the screen, with the room light up to 150 cd/m² and a leak up to 8 %: lid 1 grey in 21.3 % of homes. Changed to 2.5 mm at 65 mm, room lights off (as page 3 asks), leak up to 5 % (the other eye covered). Copy: `scratch/OP-1/s1r5-OP-1/model_v1.py`.
- **Household item that sets the result:** the paper. Measured range: not measured; modelled at transmission 0.15 and 0.35: lid 1 contrast 1.15 and 2.69 (nominal other values), both seen. Family check: none beyond "thin white printer paper" in the Needed row.
- **Recomputed after the change:** mass (§7: as built about 64 g, 1.9 h, model estimate; stage 1's hand model said 59 g, 1.7 h) and times (§7: 43 / 53 min) are for this design.

## 14. Page plan and measured page fit
Pages: 14 (page ladder: adult 368.3 mm, instructions 587.9 mm)

`tools/page_ladder.py OP-1` said: 12 pages are 120 mm (adult) away, more than a trim can save, so no trim pass; **DECIDED: 14 pages (1 penalty point)**. `experiments/OP-1/pages.json` holds the decision. Plan from `tools/booklet_format.py OP-1`: cover 1; adult 2–3; comic part 1 4–6; instructions 7–10; comic part 2 11–12; map 13; last page 14; answer shown from page 11; result used on page 12; names spoken by page 5.

Measured with `tools/page_skeleton.py scratch/OP-1/s1r5-OP-1/skel.md --numbers 2,3,7,8,9,10` (every word of the draft at full type size, line height 1.35, pictures as grey boxes of their planned size; final measurement, after the ladder ran on the first one, which differed only on page 10 by 5.5 mm):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 219.7 | 47.3 | 17.7 | 1 | yes | met |
| 3 | 148.6 | 118.4 | 44.4 | 1 | yes | met |
| 7 | 132.8 | 134.2 | 50.3 | 1 | yes | met |
| 8 | 188.4 | 78.6 | 29.4 | 1 | yes | met |
| 9 | 112.0 | 155.0 | 58.1 | 1 | yes | met |
| 10 | 149.2 | 117.8 | 44.1 | 1 | yes | met |

**SKELETON OK.** Every 10 % target is met. Translations run 10–30 % longer than English: page 2 (47 mm free, 18 %) is the first that could overflow in an edition, then page 8 (79 mm). The instruction pages have room for bigger step pictures in stage 3.

| page | blocks in reading order (required unless marked) |
|---|---|
| 1 | title "Upside-down Window", cover (the landing wall with a fuzzy upside-down street; no sharp picture, no lid result), Explorer's Question, facts (bands, difficulty 1, session 43 / 53 min, print about 1.9 h and 64 g, builds on) |
| 2 | What you need: who's who strip (Mira, Teo, Pia, Ines, Rosa, Coil); part tiles tube ×1, viewer ×1, lid 1 ×1, lid 2 ×1; Needed row; Nice to have row; Grown-up check: plan line (essential, another day, pause point, daytime), times, the day before (printing, print pack, dark colour, clear the prints, smooth rim), test fit (L set, tape, never force, new part before the next session), paper (scissors stay with you) |
| 3 | Grown-up check, continued: session-day set-up (window, lights off, clear the floor); the sun; standing still, no stairs, rim gently; supervision; You do / The child does; check before every session; stop if; under-3s; story-world hazards and the story's printer; clean-up and keep the tube; Ask, don't tell (with explain first, link back, next-day recall) |
| 4–5 | comic part 1, panels 1–8: hook on the landing, the fuzzy upside-down street, Rosa's wish, Pia's "Can we help Rosa?", Ines: "I'll print Rosa a camera. The printer can make one lid tonight. Which hole should it have?"; all names spoken by panel 8; Mira's recall sentence |
| 6 | panels 9–12: the two lids, Prediction Moment (three guesses, each held by its guesser), Guess-then-Go; **Guess first!** box (6–8: pick a card; 9–12: sentence and reason); hand-off "the instructions are right here" |
| 7 | Build it: the sun line; parts strip; steps 1–4; fair-test line; "Paper torn or folded?" |
| 8 | Try it: the sun, standing still, no stairs, rim gently, glasses, room lights off, clear floor, sore eyes (repeated in full); the fair-test line and the adult alternative for the lid swap; steps 5–18 |
| 9 | My card; What did you find? (lid 1, lid 2 or "Not sure yet"); My choice for Rosa's camera; If it doesn't work (7 rows) |
| 10 | 9–12 Logbook (CER, sketch box); What to expect (grown-up only, upside down) |
| 11–12 | comic part 2, panels 13–22 (10): Teo's grey screen and "It's broken!", "What is behind your head?", rim and count to 20, the upside-down window, lid 1 and lid 2, Pia: "Same size! Just fuzzier.", Mira starts to rub out her guess, keeps it, starts Best Wrong Guesses (reader's box), Teo's own-words why, Rosa's camera gets the small-hole lid, next morning in the Hum Room Rosa sees bus 9 sharp and upside down through it; Next Pull (lift mirrors). Total panels 22. |
| 13 | Congratulations + mark the map: circle 13, trail to 14 (worked example); The science of straight light: two diagrams (lid 1, lid 2), ≤ 2 sentences, two Try this too bubbles (6–8 choice: what bright thing to aim at — the window, a phone screen with a bright picture, an open door with daylight; a person waving by the window: which way does the hand move?), Show someone |
| 14 | … in everyday life (4 tiles: the eye's pupil gets small in bright light; a camera obscura room; round spots of light under a tree are little pictures of the sun made by gaps between the leaves (never look up at the sun); a shadow has the shape of the thing, because light goes in straight lines); activity (PAGE12_ROTATION row 13, type K): colour the street scene and its upside-down copy on the paper screen |

No text sends the reader back: every safety line a step needs is printed on pages 7 and 8; the card and the choice on page 9 face the steps on page 8.

### Judgement calls (HUMAN_DIRECTIVES 25)
- Judgement call: the variable is the hole size, not the screen distance or the image size, and the 9–12 measurement of a phone arrow (similar triangles) is dropped, because one change with a sure, visible result suits a difficulty-1 arc entry, and the phone screen through a small hole was too dim to measure in many homes; the 9–12 band keeps the straight-line model through the Logbook sketch.
- Judgement call: the upside-down picture is the given (title and hook), and the answer is which hole is sharper, because the title "Upside-down Window" and the Next Pull already written for MS-2 both show the inversion, so it could never be a hidden result.
- Judgement call: no dark cloth (not in HOME_KIT) and no foil plate with a paper-clip hole (a sharp wire and an adult job); a printed 2.5 mm hole and a viewer that shades the screen do the job, and the model shows the picture with lid 1 in 91 % of homes with the room lights off.
- Judgement call: two lids instead of five plates (1, 2, 4 mm, a triangle and a foil window), because one variable needs two levels and three guesses ("small", "big", "both the same"), and every extra plate costs a step, a picture and a help row.
- Judgement call: the recall sentence is FL-1's fair-test idea, not MS-1's "estimate then measure", because this episode measures nothing and the one change (the lid) is exactly a fair test; JOURNEY's builds-on line should change (orchestrator).
- Judgement call: the hook is on the Stairwell landing (Arc 3's place), while MS-2's Next Pull (not built) shows the shutter in the Hum Room; MS-2's Next Pull should move to the landing shutter when MS-2 is built (orchestrator).
- Judgement call (stage 2A): the lids and the viewer get two thin inside ribs (a light spring fit, 0.125 mm press per side) instead of a plain +0.45 slide, because brief §2.8 asks positive retention for a removable part next to a hand or face, and a lid that drops off when the camera tips down would end the look; the tube stays plain (no rib, mark or hole) so OP-3 can reuse it, and the L set and the tape shim remain the adjustable features.
- Judgement call (stage 2A): the numerals "1" and "2" are cut 0.6 mm into the lids' outer faces (10 mm tall), not raised as the stage-1 table said, because the outer face is printed on the bed (a raised mark there would need supports) and the brief asks marks to be cut; a 0.8 mm pad inside keeps the face light-tight under the cut. The size letter (M or L) is cut inside the lid on that pad and outside the viewer's sleeve, never next to the numeral, so the child sees only "1" or "2". Since fx-r5-OP-1-3 (judge A r3) the inside letter sits on a wider pad (22 × 14 mm) 7.5 mm to the side of the numeral's footprint, not over it, so the face keeps 1.4 mm under every cut; from the outside the child still sees only the numeral.
- Judgement call (stage 2A): the L set is +0.20 mm (the contract's value) rather than the brief's 0.15 mm S/M/L step, and there is no S set, because the ribs already take up a loose print and the tape shim covers the rest; one variant keeps the test fit to one question ("too tight?").

## 15. What depends on what
| quantity | used in |
|---|---|
| hole sizes 2.5 mm (lid 1) and 8.0 mm (lid 2) | model.py (d_small, d_big), part tiles, step pictures, guess cards, What to expect (2.5, 8, "about 10 times"), science diagrams p13, truth table |
| s = 65 mm (hole to screen: tube 63.8 + lid face 1.2) | model.py, picture size 20–39 mm (2 to 4 m), brightness, CAD tube length |
| tube 50 × 50 mm outside, open both ends | lid and viewer fits, OP-3 reuse, part tiles, step pictures |
| viewer: sleeve inside 50.65 (paper 2 × 0.1), viewing inside 46, rim 60 × 60 | fit, back-opening angle 17° in model.py (stray light), test fit text, step pictures 2–3, 7 |
| as built: eye (rim top) to screen 77.7 mm, back opening seen at 16.5° from the screen (model.py assumes 17°: slightly more stray light, so on the safe side) | cad/oracle.json, What to expect p10 (unchanged) |
| ribs: two 0.35 mm ribs inside every skirt and sleeve, light press 0.125 mm per side; pulled straight off by hand | test fit text ("slides on by hand and stays on when tipped"), help rows falls off / won't go on |
| lid inside 50.45, skirt 8 mm | fit, light-tightness, test fit, steps 4, 12, 13, 16 |
| paper square 80 × 80 mm | Needed row, paper prep line, step 1, help rows |
| L set +0.20 mm | test fit, help row, print pack fit_variants |
| marks "1" and "2" on the lids | part names, step pictures, card rows, guess cards |
| mass about 64 g, 1.9 h (cad/check_mesh.json, model estimate) | page 1, page 2 times, ledger |
| session 38 / 48 min, set-up 3, clean-up 2 | page 1, page 2 times, §7 sum |
