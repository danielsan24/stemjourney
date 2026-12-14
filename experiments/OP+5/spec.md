---
exp_id: OP+5
code: OP+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Spinning Picture Drum"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 55}
print_hours: 2.9
filament_grams: 52
source_candidates: [CAND-078]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+5 — The Spinning Picture Drum

## 1. Concept
When still pictures that change a little each time are seen one after another in short, sharp glimpses, fast enough, our brain joins them into one moving picture.
- **6–8:** Each slit lets you see one drawing for a moment; when the drum spins, the drawings come one after another so fast that the ball looks like it bounces.
- **9–12:** The slits act as a shutter: each glimpse is short, so each drawing looks sharp instead of smeared. With 12 slits and about 1 turn per second you see about 12 pictures a second, which is enough for the brain to see smooth motion (film uses 24). Too few glimpses a second and the motion jumps.

Science note (judge M): the booklet does **not** use the old "persistence of vision" explanation (an image "staying on the eye"). It says the brain joins quick, slightly different pictures into movement (apparent motion), and the slits stop each picture from blurring. Link to OP-1: light travels in straight lines, so through a slit you see only the drawing straight across the drum.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | colours a ready-made 12-frame strip (bouncing ball), puts it in, spins gently, looks through the slits | draws an own 12-frame strip with the frame jig, times spins, finds the slowest speed that still looks smooth |
| reading | read-aloud by the adult | reads alone |
| steps the child does | colour strip; curl it inside the drum; drum onto spindle; spin with a finger push on the rim; look through a slit; then look over the top | the same, plus: draw 12 frames, count turns in 10 s with a timer at three speeds, compute pictures per second, rate "smooth / jumpy" |
| prediction form | pick a picture: looking through the slits shows a blur, a still ball, or a bouncing ball | sentence + reason: "The motion will look smooth when it shows more than __ pictures a second, because…" |
| why-it-works | contrast picture: drum seen over the top (blur) and through a slit (one sharp drawing) + ≤ 2 sentences | Claim–Evidence–Reasoning using the speed table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment, Try It (through-slit vs over-the-top), Why It Works. First met in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** the first look is usually over the top of the drum, and the strip is a smear. The fix (look through the slits) is the science.
- **Dialogic prompts:** "What do you see through one slit when it is still?", "What changes when you look over the top?", "What would happen with only 6 slits?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** 6–8 fully pictured; 9–12 "design a strip that loops back to the start".

## 4. Builds on
- **Branches from:** OP-1: light travels in straight lines; a small opening lets you see only what is straight across.
- **Earlier skills:** MC-1 counting turns with a mark; MS-2 timing with the phone timer (helpful, not required).
- **Prerequisites for an optional entry:** OP-1 done. No printed part from it is needed.

## 5. Episode premise
On the stairwell's light-shaft wall, the flickering lamp makes Teo's running dog drawing look as if it jumps. The children build a slotted drum to make drawings move on purpose. Full premise: `content/OP+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** through the slits, at about 1 turn per second, the 12 drawings blend into a bouncing ball. Over the top, the strip is a blur. Below about ½ turn per second (6 pictures a second) the bounce looks jerky; very fast spins look smooth but dim and blurry at the edges.
- **Designed expected failure (productive failure):** everyone first looks over the rim: a smear. Looking through a slit on the near side at the drawings on the far inside wall makes them move.

| symptom | cause | recovery |
|---|---|---|
| Drawings look like a smear | looking over the top, not through the slits | eye level with the slits, about 20 cm away; look through the near slits at the far wall |
| Ball creeps round instead of bouncing in place | strip has 11 or 13 frames, or frames not lined up with the slits | use the frame jig: 12 boxes, each centred under a slit mark; tape the strip ends with no gap |
| Drum wobbles and rubs the base | skewer not upright or hub loose | push the skewer fully into the base socket; use the S hub insert; tape shim (adjustable) |
| Drum stops after one turn | friction at the hub | add one drop of cooking oil at the hub; check the base is flat |
| Picture too dark | room dim, strip on dark paper | bright room or shine the phone torch onto the strip from above (never at eyes) |

## 7. Time
- **Printing:** ≈ 2.9 h (estimate): drum 1.6 h, base 0.8 h, frame jig 0.4 h, spindle cap 0.1 h.
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 55 min (≤ 60).
- **Adult prep:** 10 min: cut the skewer to 120 mm and blunt both cut ends with tape, print or copy the ready strip page, check the drum spins.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Drum | open-top drum Ø 90 × 60 (inside circumference 283 mm = one A4-length strip); 12 vertical slits 3 × 25 mm in the upper wall; smooth rolled rim; floor with three spokes to a hub; slit edges chamfered | Ø 90 × 60 | PLA (walls 1.2, rim 2.0) | hub bore S/M/L for the skewer: 3.9 / 4.3 / 4.7 mm (skewer ~3–4 mm by brand); tape shim |
| Base | weighted, wide foot (Ø 120) with a vertical socket 25 mm deep that grips the skewer, and a raised arrow for counting turns | Ø 120 × 30 | PLA | socket S/M/L as above |
| Spindle cap | domed cap pressed on the skewer top so no point is exposed; ≥ 30 mm | Ø 30 × 15 | PLA | — |
| Frame jig | strip ruler with 12 frame boxes (23.5 mm pitch) and a slit mark over each box; holds the paper strip flat while drawing | 160 × 40 × 3 (two halves, 140 + 143 mm, taped) | PLA | — |

**Home kit:** wooden skewer ×1 (cut by the adult); paper strip 283 × 25 mm (A4 cut lengthwise) ×2; markers or pencils; tape; phone timer (9–12); a drop of cooking oil (optional).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, lasers or glass; cooking oil only as one drop of lubricant, nothing eaten. Printing adult-only, ventilated room.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, rotating parts):** the adult cuts the skewer and keeps the pointed tip; both ends are hidden (bottom in the socket, top under the domed cap). The drum is hand-pushed and slow (about 1 turn a second); it has a smooth rim and chamfered slits, no blades. Faces stay 20 cm away; no spinning near hair. All parts ≥ 30 mm.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: skewer point (adult cuts and caps), spinning drum near the face (keep 20 cm). Adult: cuts and caps the skewer, assembles the spindle. Child: draws, loads strips, spins, looks, times (9–12). Younger children in the house: keep the capped spindle with the drum in a box. Clean-up: wipe any oil, store strips in the Logbook.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: la luce e la visione; Tecnologia: realizzare un oggetto descrivendo la sequenza delle operazioni; Arte e immagine: immagini in sequenza.
- **NGSS:** developing and using models (slit as a shutter); planning and carrying out investigations (spin speed); using mathematics (pictures per second = slits × turns per second); 4-PS4-2 link (light entering the eye).

## 11. Licence provenance
- CAND-078 (seed SEED-078): a commercial kit-family title from the seed inventory ("Vision Physics"); no URL and no kit contents; the design was inferred from the title only. The zoetrope is a 19th-century device known by its generic name.
- **Redesign from concept: no geometry, text or images copied.** Drum, base, cap, jig and the ready-made strip are original.
