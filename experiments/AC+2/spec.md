---
exp_id: AC+2
code: AC+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Three Sizes of Whistle"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [9-12]
difficulty: 1
session_minutes: {9-12: 40}
print_hours: 2.4
filament_grams: 42
source_candidates: [CAND-489]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+2 — Three Sizes of Whistle

## 1. Concept
A whistle's note is set by the size of the air space inside it: the same whistle made smaller plays higher, and a phone can measure how much higher.
- **6–8:** not a target band (see §2).
- **9–12:** The air jet hitting the sharp edge makes the air in the chamber vibrate at the chamber's own rate. When every length of the whistle is scaled by the same factor, the frequency changes by the inverse of that factor, roughly: a 75 % whistle plays about 4 ÷ 3 ≈ 1.33 times the frequency of the 100 % whistle. The phone's frequency app shows the tallest peak, in hertz (vibrations per second).

Science note (judge M): the "inverse scale" rule is an approximation for whistles that are exact copies at different sizes, blown gently; blowing much harder can make the note jump up (a different way of vibrating) and changes the pitch a little. The straw inlet is the same size on all three, so it is not part of the scaling; this is stated as a limit of the fair test. Pitch (Hz) and loudness are kept separate, as in AC-1.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may blow the biggest whistle gently through their own straw and point to the "higher" one by ear | predicts the 87.5 % and 75 % frequencies from the 100 % reading, measures all three on the test stand, compares measured and predicted |
| reading | (adult reads two captions to the sibling) | reads alone |
| steps the child does | (blow gently, listen) | seat own straw in each whistle; clip whistle on the stand; phone on its ledge; blow gently for 2 s; read the peak; three tries each; table and ratio |
| prediction form | (point to the higher one) | sentence + reason with a number: "The 75 % whistle will read about __ Hz, because…" |
| why-it-works | — | Claim–Evidence–Reasoning using the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (a number), Try It (app reading), Why It Works.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** most children predict the smaller whistle plays *lower* ("smaller, so 75 % of the pitch"), or say "smaller is quieter". The readings go the other way.
- **Dialogic prompts:** "In AC-1, what did a shorter straw do?", "Why blow the same way each time?", "What else could change the reading?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** set-up pictured; the "three tries and take the middle" rule is the child's choice to justify.

## 4. Builds on
- **Branches from:** AC-1 (Straws that Sing): a smaller air space vibrates faster and sounds higher; blowing across an edge.
- **Earlier skills:** MS-1 fair comparison; AC-1 straw sockets and the Week 1 straw ladder (S/M/L).
- **Prerequisites for an optional entry:** AC-1 done (and its straw ladder number known). No printed part from it is needed.
- **Why difficulty 1:** the only new step is reading a number off a phone app; everything else is AC-1's skill.

## 5. Episode premise
The caretaker's old whistle has gone missing, and the replacement is "too low" to be heard across the courtyard. The children print the same whistle at three sizes to find which size gives the note they want. Full premise: `content/AC+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the three whistles read about f, 1.14 f and 1.33 f (for example ≈ 2.4, 2.7 and 3.2 kHz; the exact base note depends on the printer). Readings repeat within a few per cent when blown gently and the same way.
- **Designed expected failure (productive failure):** predictions that the small whistle is lower; and a first gentle puff that is too weak (no note), followed by a too-hard blow that squeaks higher than the "real" note. The class learns to blow steadily and gently.

| symptom | cause | recovery |
|---|---|---|
| No note, just air | straw leaking at the socket, or puff too weak | use the S/M/L socket that matches your straw ladder number; one tape turn round the straw (adjustable feature); blow a little more steadily |
| Reading jumps between two values | blowing too hard (note jumps up) or room noise | blow gently and steadily for 2 s; quiet room; take the middle of three tries |
| App shows many peaks | harmonics and background noise | read the tallest peak; repeat with the phone always on the stand ledge at the same distance |
| Smallest whistle won't sound | edge rounded or blocked by over-extrusion or stringing | the adult picks out strings with a paper clip end before the session; if still silent, reprint that whistle at 0.12 mm layers (the edge has a designed 0.8 mm flat so it prints cleanly) |
| Readings differ between children | different blowing | each child blows all three whistles; compare ratios, not raw numbers |

## 7. Time
- **Printing:** ≈ 2.4 h (estimate): three whistles ≈ 0.4 h each (one plate), test stand 1.2 h.
- **Family session:** 9–12: 40 min (≤ 60).
- **Adult prep:** 10 min: install a free frequency/spectrum app on the phone (no account), test-blow each whistle and clear any strings, give each child a straw with their initial on it.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Whistle 100 % | original single-chamber edge whistle; flat sides for printing on its side; straw socket at the inlet; tactile "3 dots" label | 48 × 22 × 18 | PLA (walls 1.6) | straw socket S/M/L from the Week 1 straw ladder (location fit, one step apart; straw 5–8 mm by brand); tape shim |
| Whistle 87.5 % | the same body scaled by 0.875; **socket kept at the 100 % size** | 42 × 19 × 16 | PLA | as above |
| Whistle 75 % | the same body scaled by 0.75; socket kept at full size; "1 dot" label | 36 × 17 × 14 | PLA | as above |
| Test stand | 160 mm bar with a whistle clip at one end and a phone ledge at the other, so the distance and angle are the same every time; the whistle points along the bar, away from people | 160 × 70 × 40 | PLA | clip with wedge slot for the three body sizes |

**Home kit:** drinking straws, one per child (own straw, never shared); smartphone with a free frequency app; pencil and paper; tape.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room.
- **Mouth contact (F18):** no printed part touches the mouth. Each child blows through their **own drinking straw** seated in the whistle's socket; straws are never shared and are thrown away (or washed) after.
- **Hearing:** whistles can be loud close to the ear. Blow gently, 2 s at a time; the straw keeps the whistle about 15–20 cm from the blower's face; the whistle on the stand points away from everyone; never blow near anyone's ear; stop if anyone's ears feel uncomfortable.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none added (the phone is a household device). **Rule 20 (pressure):** none: the whistle is open to the air.
- **Rule 21 (small parts, tools):** smallest part 36 mm; whistles ≥ 30 mm. No cutting tools; any clearing of strings is done by the adult before the session.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: loud sound near ears, sharing straws. Adult: installs the app, test-blows and clears the whistles, labels straws, keeps the volume rule. Child: seats own straw, blows, reads, records. Younger children in the house: whistles are 36–48 mm but are loud: keep them with the adult. Clean-up: straws in the bin or washed; whistles wiped and boxed.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: suono, altezza dei suoni; Matematica: rapporti e proporzioni, misura (Hz); Tecnologia: strumenti digitali di misura.
- **NGSS:** planning and carrying out investigations; using mathematics (scale factor → frequency ratio); analysing data; 4-PS4-1 (waves and patterns); constructing explanations (CER).

## 11. Licence provenance
- CAND-489: blog post on printing a whistle at several scales (Terence Eden, licence CC BY-SA), https://shkspr.mobi/blog/2013/09/3d-printing-the-2600-whistle/; related post, https://rasterweb.net/raster/?p=8156 (licence not stated). CC BY-SA is not in the allowed list: cited only.
- **Redesign from concept: no geometry, text or images copied.** The whistle body, straw socket, test stand and the 100/87.5/75 % set are original; no model file from either page is used. The source's target frequency is not used.
