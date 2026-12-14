---
exp_id: AC+3
code: AC+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The String Telephone"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 1.4
filament_grams: 43
mass_model: corrected
source_candidates: [CAND-261]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# AC+3 — The String Telephone

## 1. Concept
A voice makes the bottom of a cup vibrate, the vibration travels along a tight string to the other cup's bottom, and that bottom shakes the air into sound again; a slack or pinched string loses the vibration.
- **6–8:** Your voice wiggles the cup's bottom, the wiggle runs along the tight string to your friend's cup, and they hear you; if the string is floppy or someone pinches it, the wiggle stops.
- **9–12:** The cup bottom is a diaphragm: it turns sound in air into a back-and-forth pull on the string, which carries it along its length; a lighter, thinner diaphragm moves more for the same push, so it sends and gives back more. Tension is needed so the pull at one end reaches the other.

Science note (judge M): the vibration travels as a back-and-forth tug along the string (not as the string "carrying the words" or the sound "going inside the string as air"). Hearing the whisper also through the air at short range is controlled for by whispering at ≥ 4 m and having the listener cover the other ear. The thickness result is an expected trend to confirm in the prototype; if the thinnest bottom proves floppy, the booklet reports what the family finds.

Design note: the triage idea of a ratchet tensioner at one cup was dropped. Any winder at a cup end has to pass the string through or past the diaphragm, which would decouple the string from it; instead the printer makes the **cups**, with diaphragms of three controlled thicknesses and a keyhole that holds the string's knot, so the 9–12 fair test changes one thing the printer controls exactly.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | threads the string (adult knots), talks and listens with taut, slack and pinched string | runs a whisper test: 5 words per setting, counts how many are heard; compares three diaphragm thicknesses and a yoghurt pot; adds the corner (a water-filled bottle) |
| reading | read-aloud by the adult | reads alone |
| steps the child does | talk into the yoghurt pot, listen with the 1.2 mm cup (string knot pushed into its keyhole); walk apart until straight; whisper; then walk closer (slack); then pinch with the clip | the same, plus: swap the listening cup (0.6 / 1.2 / 2.0 mm / second yoghurt pot), keep the talking pot and distance fixed, score words heard out of 5; string round the bottle |
| prediction form | pick a picture: hear well with tight, floppy, or pinched string | sentence + reason: "The __ mm cup will let me hear most words, because…" |
| why-it-works | contrast picture: wiggles running along a straight string vs stopping at a sag + ≤ 2 sentences | Claim–Evidence–Reasoning using the word-score table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment, Try It, Why It Works. First met in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** the first call is made with the string sagging (children stand too close "to hear better"): silence. Moving apart is the fix.
- **Dialogic prompts:** "What is the string doing when you can hear?", "Where does the wiggle stop?", "What would happen if the string went round a corner?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** fully pictured for 6–8; 9–12 designs the score sheet.

## 4. Builds on
- **Branches from:** AC-1 (Straws that Sing): sound is a vibration; something must wobble to make a note.
- **Earlier skills:** MS-1 fair comparison (only change one thing); AC-2 tight bands (helpful).
- **Prerequisites for an optional entry:** AC-1 done. No printed part from it is needed.

## 5. Episode premise
The lift is broken, and Mira's message to Teo on the floor below must not be shouted up the stairwell at night. The children print cups and string a telephone down the stairwell. Full premise: `content/AC+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the string straight and taut, whispered words are heard at 5 m; with the string slack, or pinched with the clip, almost nothing. Around the corner (the string bent round a bottle) the sound is weaker. In the 9–12 test the 0.6 mm cup scores highest, the 2.0 mm lowest (expected; confirm in prototype), and the yoghurt pot close to the 0.6 mm cup.
- **Designed expected failure (productive failure):** the children stand close together so the string sags, expecting closer to be easier; they hear nothing through the string.

| symptom | cause | recovery |
|---|---|---|
| Nothing heard | string sagging | walk apart until the string is straight; keep it straight, not yanked |
| Sound faint even when tight | string touching a railing, chair or hand | clear the line; hold the cups only by their sides, not the string |
| String pulls out of the cup | knot slipped back to the round end of the keyhole, or knot too small | slide the string to the narrow end of the keyhole; the adult adds a third knot on top |
| Listener hears the voice through the air instead | too close, or whispering loudly | stand ≥ 4 m apart, listener covers the other ear, whisper |
| Scores vary wildly | different whispers each time | talker uses the same 5-word card, same whisper, same cup; swap only the listening cup |

## 7. Time
- **Printing:** ≈ 1.4 h, 43 g on the corrected mass model (Q-009); the pre-Q-009 plan (62 g, 3.0 h) re-estimates to 77.5 g, 3.66 h. Re-planned in the shrink pass (§8). Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s; thin walls, so shell = volume):
  - cups (×3): Ø 60 × 30, wall 1.2, diaphragm 0.6 / 1.2 / 2.0, Ø 12 × 2 keyhole boss; volume ≈ 8.7 / 10.3 / 12.6 cm³ → 10.7 + 12.8 + 15.6 = 39.1 g, 1.10 h
  - pinch clip (×1): 50 × 16 × 6 flexure; volume ≈ 2.9 cm³ → 3.6 g, 0.10 h
  - one plate 0.15 h. Total 42.8 g, 1.35 h (rounded to 43 g, 1.4 h).
- **Family session:** 6–8: 30 min (≤ 45); 9–12: 45 min (≤ 60).
- **Adult prep:** 10 min: cut 6 m of string; poke a hole in each yoghurt pot's bottom with a skewer; thread one end through the talking pot and tie a double knot inside; tie a double knot at the other end (it goes into the cups' keyholes); fill a plastic bottle with water and close it (the corner); write two 5-word cards.
- **Mass at risk (corrected model):** this Optional item's pre-Q-009 estimate exceeds 72 g or 3.6 h once corrected (release/YEAR_BOM.md: grams × 1.25, hours × 1.22). Re-plan at build time on the corrected model (`tools/check_mesh.py`): fewer or smaller parts, windows in non-structural plates, shorter tubes, reuse of earlier parts; walls never below 1.2 mm (1.6 mm structural); parts ≥ 30 mm.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Cups ×3 | Ø 60 × 30 listening cups, walls 1.2 mm, bottom (diaphragm) **0.6 / 1.2 / 2.0 mm** thick; a centre keyhole (7 mm round end, 2.5 mm slot) in a Ø 12 × 2 mm boss, the same on all three: the string's knot goes in through the round end and sits behind the slot, so a cup is swapped in 20 s with no re-tying (no paper clip); thickness shown by raised dots on the side (1, 2, 3) | Ø 60 × 30 each | PLA | keyhole slot 2.5 mm for kitchen string; a third knot is the adjustable feature |
| Pinch clip | one-piece flexure clip that pinches the string at one point | 50 × 16 × 6 | PLA | jaw gap with tape shim (adjustable) |

Episode total: **≈ 43 g, ≈ 1.4 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 77.5 g, 3.66 h → 43 g, 1.4 h (target met). Tried and kept: cups 60 → 30 mm deep (the diaphragm does the work; a 30 mm rim still covers an ear or a mouth), the corner post → a water-filled plastic bottle, the clip slimmed. Design fixes from the fresh look: with only three printed cups, one of them had to be the talking cup, so the fair test could not swap all three thicknesses as the listening cup; the talking cup is now a yoghurt pot that never changes. Swapping meant re-tying a knot round a moulded loop each time; a keyhole now takes the knot. Tried and rejected: diaphragm discs that clip into one shared rim (the joint would damp the vibration and spoil the fair test), and dropping the 2.0 mm cup (the three-thickness trend is a promised observation).

**Home kit:** string 6 m (kitchen string; strong thread also works); yoghurt pots ×2 (the talking cup and the comparison listening cup); plastic bottle ×1 filled with water (the corner); wooden skewer (adult, to poke the hole); paper and pencil (word cards, score sheet); tape.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room.
- **Mouth contact (F18):** talk *into* the cup without the lips touching the rim; each child talks into their own cup.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** no paper clips or buttons; the string's knot sits in the cup's keyhole. All parts ≥ 50 mm. The adult cuts the string and pokes the pot with the skewer. A 6 m string is a trip and tangle hazard: it runs at waist height between the children, never round a neck, a wrist or a finger; nobody runs while holding it; in the stairwell version the adult stands at the top and the string never crosses the steps where people walk.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: string tangle and trips, skewer point (adult). Adult: cuts and knots, pokes the pot, keeps the walkway clear. Child: threads, talks, listens, scores. Younger children in the house: wind up the string straight after; never leave a long string loose. Clean-up: wind the string on a piece of card, store the cups together, empty the bottle.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: il suono e la sua propagazione nei materiali; Tecnologia: progettare e verificare un semplice oggetto.
- **NGSS:** 1-PS4-1 (vibrating materials make sound, sound makes materials vibrate); 1-PS4-4 (a device that uses sound to communicate over a distance); planning and carrying out investigations (one variable); constructing explanations (CER).

## 11. Licence provenance
- CAND-261: "Talk Through a String Telephone" (Scientific American, Bring Science Home; ©), https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home; Little Bins for Little Hands article (©), https://littlebinsforlittlehands.com/cup-and-string-telephone-sound-science/. Neither licence is allowed: cited only.
- **Redesign from concept: no geometry, text or images copied.** The graded-diaphragm cups, keyhole knot seat, pinch clip and word-score test are original.
