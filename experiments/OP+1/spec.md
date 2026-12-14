---
exp_id: OP+1
code: OP+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Turn-Dark Window"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.6
filament_grams: 32
source_candidates: [CAND-012]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+1 — The Turn-Dark Window

## 1. Concept
A polarising filter lets through only light that wobbles in one direction, so turning one filter against another (or against a phone screen, whose light already wobbles one way) makes the light dim and then go dark.
- **6–8:** Light is like a wave on a skipping rope. The filter is a fence with thin slots: when two fences' slots line up, the wave gets through; when one is turned across, the wave is stopped and it goes dark.
- **9–12:** Ordinary light wobbles in all directions across its path; a polariser passes only one direction. Two polarisers at 0° pass the most light, at 90° almost none, and in between the light dims gradually (most quickly between about 30° and 60°). Many phone screens already send out light wobbling one way, and light reflected at a slant off a shiny table or water is partly polarised, which is why polarising sunglasses cut glare.

Science note (judge M): the slotted-fence picture is labelled "a way to picture it" (the real filter is made of lined-up long molecules, and the "slots" analogy is imperfect: a wire grid actually blocks the wobble *along* its wires). The text does not claim every phone screen is polarised: some are, some are only partly, and the booklet has a second film disc for those. 9–12 is told the brightness at 45° is about half, not "half the angle, half the light".

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | looks at a white phone screen through the viewer ring and turns it; then stacks two film discs; then hunts for glare that disappears | the same, plus reads the angle scale for brightest and darkest, rates brightness at every 15°, and tests reflected glare at different slants |
| reading | read-aloud by the adult | reads alone |
| steps the child does | hold the ring over the screen, turn slowly, say "light / dark"; repeat with the second disc on the window frame; look at a shiny table at a slant | the same, with a table (angle · brightness 0–4) and a glare test at steep vs shallow viewing |
| prediction form | pick a picture: when I turn the ring, the screen stays the same / gets darker / changes colour | sentence + reason: "The screen will be darkest at __°, because…" |
| why-it-works | contrast picture: skipping-rope wave through two fences, lined up vs crossed + ≤ 2 sentences | Claim–Evidence–Reasoning from the angle table |

## 3. Pedagogical devices used
- **POE:** predict what turning does; observe; explain with the fence picture (introduced MS-1).
- **CER (9–12):** from the angle table (introduced MC-1).
- **Productive failure:** on some phones nothing changes when the ring turns; the child predicts "it's broken" and discovers that the phone's light is not polarised, so they add the second disc. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "What changed when you turned it?", "Where is it darkest on the scale?", "What would happen if you turned the phone instead?"
- **Guess-then-Go:** before the first turn.
- **Best Wrong Guesses:** introduced in OP-1 (Arc 3 opener); Mira uses it here.

## 4. Builds on
- **Branches from:** OP-1 (light travels in straight lines; a phone screen showing white as a safe light source; the dark-cloth viewing habit).
- **Prerequisites for an optional entry:** OP-1 done. No earlier printed part is needed. Pairs with OP+2, which reuses this viewer ring and film.
- **Skills supplied by the branch station:** using the phone screen (never the torch, never the sun) as a light source; estimate, then measure.

## 5. Episode premise
Ines's old bus-driver sunglasses make the shiny bonnet of a parked car stop glaring, and when Teo tilts his head while wearing them, the phone screen in his hand goes black. In the Hum Room the children make a turning filter window to find out why. Full premise: `content/OP+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with a polarising phone screen, the screen seen through the ring goes from bright (0°) to nearly black (90°) and bright again (180°). Two film discs do the same over any white light. Glare off a glossy table viewed at a slant fades at one ring angle.
- **Designed expected failure (productive failure):** on a phone whose light is not polarised, turning the ring changes nothing. Children predict "it's broken"; the fix is to put the second disc in the window frame over the screen, which works on every screen. Second, many 6–8 children predict "it changes colour" (it only dims; some films show a slight blue or brown tint at 90°, which is mentioned).

| symptom | cause | recovery |
|---|---|---|
| Turning the ring changes nothing | this phone's light is not polarised | Put disc 2 in the window frame over the screen; turn the ring over it |
| Never fully dark, only dim | film discs cut at an angle to each other's marks, or low-quality film | Line up the tick marks the adult cut on each disc; dark at 90° ± 5° is the target; use the scale, not the film edge |
| Disc falls out of the ring | disc cut too small | Adult re-cuts at Ø 41 mm with the printed template; the snap retainer holds it |
| Glare test shows no change | looking straight down at the table | Look at a slant, about as low as your chin on the table edge |
| Film scratched or fingerprinted | handled on the face | Hold the ring by its grip; the film sits recessed |

## 7. Time
- **Printing:** ≈ 1.6 h (estimate), 32 g.
- **Family session:** 6–8: 35 min; 9–12: 45 min.
- **Adult prep:** 10 min: cut two Ø 41 mm discs from the polarising film with the printed template and mark each with a tick at the same film direction; snap them into the ring and frame; set the phone to a plain white page at full brightness.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Viewer ring | outer ring with a raised 0–180° scale every 15° (tactile ticks) and a grip; inner turning ring holds film disc 1 under a snap retainer | Ø 70 × 10 | PLA | free-rotation fit +0.45 between rings; a tape strip on the inner ring adds friction (adjustable feature) |
| Window frame | square frame that sits flat on a phone screen and holds film disc 2 at a fixed 0° mark | 80 × 80 × 6 | PLA | — |
| Disc template | Ø 41 cutting template with a direction arrow, so both discs are cut with the same film direction | Ø 50 × 2 | PLA | — |

**Home kit:** a smartphone (white screen, full brightness; torch not used); white paper; a glossy table or a tray of water for the glare test; pencil and paper (9–12 table).

**Top-up:** polarising film, one sheet (about A5), €4.00 per family; shared with OP+2 (the same discs are reused there). Recorded in `experiments/OP+1/topups.csv`.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers, glass mirrors, microbes or balloons. **Never look at the sun**, through the filter or without it (a polariser is not a sun filter): said in words and with a crossed-out sun symbol. Printing adult-only, ventilated room, children away from the running printer.
- **Rule 18 (magnets):** none.
- **Rule 19 (batteries, light):** light comes from the phone screen showing white; the torch is not used.
- **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** film discs (41 mm) are held captive in the ring and frame; the film is cut by the adult with scissors; offcuts are put away by the adult. All printed parts ≥ 50 mm.
- **Water (F16):** only if the tray-of-water glare test is chosen: a shallow tray, the adult empties it after.
- **Rule 22 (Grown-up check):** hazards: the sun (never look), scissors (adult), tray water. Adult: cuts and fits discs, sets up the phone, supervises. Child: turns, looks, records. Younger children in the house: keep the film sheet and offcuts out of reach (thin plastic). Clean-up: store the ring and frame for OP+2.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: la luce e i suoi fenomeni; esplorare i fenomeni con un approccio scientifico (osservare, porre domande, fare ipotesi e verificarle).
- **NGSS:** asking questions; planning and carrying out investigations; developing and using models (the fence model, 4-PS4-1 waves as a model, 4-PS4-2 light reflecting from objects).

## 11. Licence provenance
- CAND-012 (seed, "Polarization 101"): no URL in the research seed; licence not verified, treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The angle-scale ring, the window frame and the phone-screen first polariser are original.
