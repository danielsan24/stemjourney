---
exp_id: AC+5
code: AC+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Copycat Comb"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 2.4
filament_grams: 50
source_candidates: [CAND-468]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+5 — The Copycat Comb

## 1. Concept
Every springy strip has its own natural rate of swinging, set mostly by its length; when one strip is plucked, its tiny shakes reach the others through the base, and only the strip with the same natural rate builds up a big swing (resonance).
- **6–8:** Pluck one long strip, and only its twin, the other long strip, starts to swing by itself; the short and middle ones stay almost still, because they like to swing at a different speed.
- **9–12:** A strip swings at its natural frequency (shorter = faster, as with the straws in AC-1). Each swing gives the base a tiny push at that frequency; a strip whose natural frequency matches receives every push in step and its swing grows, while mismatched strips are pushed out of step and stay small. Adding a little mass (a tape tab) to one twin changes its frequency, and it stops answering.

Science note (judge M): the energy reaches the twin through the shared base (a tiny, almost invisible shake), not through the air; the booklet shows this by holding the base firmly in a fist (the twin then barely moves) versus letting it rest on the soft stand. Frequency estimates below are calculated, not measured: the prototype print tunes them (flagged).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | plucks one strip gently, watches which other strip "copies" | plucks each strip in turn, scores the swing of every other strip (0–3), films in slow motion to count swings per second, tests the tape-tab and the "hold the base" variants |
| reading | read-aloud by the adult | reads alone |
| steps the child does | set the comb in its soft stand; pluck the long strip with one finger at the pluck gate; wait 5 s; point to the copycat; try short and middle | the same, plus: a 6 × 6 score table; slow-motion count; a tape tab on one twin (one variable); base held vs resting |
| prediction form | pick a picture: the neighbour strip, the twin strip, or all strips will copy | sentence + reason: "When I pluck a long strip, the __ strip will swing most, because…" |
| why-it-works | contrast picture: matching pushes in step (swing grows) vs out of step (swing stays small), like pushing a swing + ≤ 2 sentences | Claim–Evidence–Reasoning using the score table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment, Try It, Why It Works. First met in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** most predict that the **next-door** strip copies most (it is closest). The twins are deliberately placed far apart, so the closest strip stays still. Also, a hard pluck with the base gripped tight gives "nothing happens": holding the base kills the link.
- **Dialogic prompts:** "Which strip moved? Was it the closest one?", "How do you push a playground swing to make it go higher?", "What would happen if the twins were not the same?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** fully pictured for 6–8; the tape-tab test is open for 9–12 ("make one twin stop copying").

## 4. Builds on
- **Branches from:** AC-1 (Straws that Sing): a shorter vibrating thing vibrates faster.
- **Earlier skills:** MS-1 fair comparison; AC-3 swing timing (helpful, not required).
- **Prerequisites for an optional entry:** AC-1 done. No printed part from it is needed.

## 5. Episode premise
When the bus goes past, one glass in the cabinet on the ground-floor landing rattles and the others don't. The children print a comb of springy strips to find out why only one thing "answers". Full premise: `content/AC+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** plucking a long strip makes the other long strip swing visibly within about 5 s while the four other strips barely move; the same for the middle and short twins. With a tape tab on one twin, it no longer copies. With the base held firmly in a fist, copying almost stops. Estimated natural frequencies (calculated for 1.2 mm × 10 mm strips with ≈ 0.8 g moulded tip masses, E ≈ 3.5 GPa): long 130 mm ≈ 12 Hz, middle 100 mm ≈ 18 Hz, short 70 mm ≈ 33 Hz; the prototype tunes the lengths so each twin pair matches within a few per cent.
- **Designed expected failure (productive failure):** predictions that the closest strip copies; the twins are placed 1st and 4th, 2nd and 5th, 3rd and 6th (order L, S, M, L, S, M), so the neighbour is never the twin.

| symptom | cause | recovery |
|---|---|---|
| No strip copies | base gripped or pressed on a hard table | rest the comb in the soft stand (foam/towel pad), hands off the base |
| Everything shakes | plucked too hard; the whole comb rocks | pluck gently at the pluck gate (limits the swing to about 15 mm) |
| Twin copies only weakly | twins slightly different after printing | slide a tape tab up or down the stronger twin to tune it (adjustable feature) until the copy is strong |
| Strip stays bent | plucked past the gate, or PLA crept | use the PETG print (tougher, springs back); the adult checks for white stress marks and reprints if seen |
| Can't count swings | too fast to see | film in slow motion and count frames, or compare "faster/slower" only (6–8) |

## 7. Time
- **Printing:** ≈ 2.4 h (estimate): comb 1.6 h, soft stand with pluck gate 0.8 h.
- **Family session:** 6–8: 30 min (≤ 45); 9–12: 45 min (≤ 60).
- **Adult prep:** 5 min: check the strips for white stress marks, put a folded towel or foam pad in the stand.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Comb (one piece) | 150 × 20 × 4 mm base with six strips, 10 mm wide × 1.2 mm thick, lengths 130 / 70 / 100 / 130 / 70 / 100 mm, each ending in a 10 × 10 × 6 mm tip mass moulded in; raised dot labels (3, 1, 2 dots) by length; printed flat | 150 × 160 × 6 | **PETG** (reason: thin strips are flexed hundreds of times; PETG resists cracking, so no tip mass can snap off as a small fragment) | — |
| Soft stand with pluck gate | cradle that holds the comb base upright on a folded towel pad without clamping it; a guard frame round the tips that limits each strip's swing to about ±15 mm and keeps fingers plucking at the gate | 160 × 60 × 150 | PLA | base slot with tape shim (adjustable) |

**Home kit:** a folded towel or kitchen-sponge-sized foam piece (the soft pad); tape (tuning tabs); smartphone (slow-motion video, 9–12); pencil and paper.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room; PETG is printed by the adult with its stock profile.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, moving parts):** the comb is one piece (150 mm); the tip masses are part of the strips and the pluck gate limits the bend, so strips cannot be bent to breaking. The adult checks for white stress marks before each session and retires a cracked comb (a snapped tip would be a small part). No tools. Swinging strips are small and slow; eyes stay above the guard frame.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: a cracked strip could shed a tip (inspect; PETG; gate). Adult: inspects, sets the stand. Child: plucks, watches, scores, tunes with tape. Younger children in the house: store the comb in its stand, out of reach. Clean-up: peel off tape tabs, store.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: vibrazioni e suono; osservare e confrontare; Matematica: tabelle a doppia entrata (9–12).
- **NGSS:** 1-PS4-1 (vibrating materials); 4-PS4-1 (wave patterns, frequency); planning and carrying out investigations (one variable: tape tab); constructing explanations (CER).

## 11. Licence provenance
- CAND-468: "Sympathetic Resonance" (L. Virgin, Duke University; ASME IDETC session gallery; licence not stated), https://idetc.secure-platform.com/a/solicitations/180/sessiongallery/10537/application/94648. Not an allowed licence: cited only.
- **Redesign from concept: no geometry, text or images copied.** The comb layout (separated twins, tip masses), the soft stand and the pluck gate are original.
