---
exp_id: BI+1
code: BI+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Light from Below"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.0
filament_grams: 44
source_candidates: [CAND-242]
licence_provenance: redesign-from-concept
status: prepared
---

# BI+1 — Light from Below

## 1. Concept
A water-drop lens shows much more detail in a thin sample when light shines up through the sample from below, as in a real microscope, than when light only falls on it from above.
- **6–8:** look through the drop at a leaf scrap: lit from above it's a green blob; with the foil mirror shining light up through it, you can see tiny boxes and lines inside.
- **9–12:** a thin sample lets some light through; the parts inside it (cell walls, fibres, veins) block or bend that light differently, so they show up as light and dark patterns when lit from behind (transmitted light). Lit only from the front, the surface reflects light and hides the inside. The mirror under the stage sends the torch light up through the sample, and the drop lens magnifies the result; thicker samples block too much light to show anything.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts a drop on the stage film with the syringe, slides a sample in, tilts the foil mirror until the circle lights up, looks, draws what they see | compares top-lit vs bottom-lit for 4 samples; tests thin vs thick (one vs four layers of tissue); focuses with the height wedge; photographs through the drop with the phone clip |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 3 samples: leaf scrap, hair, paper fibres; each lit from above then from below | 4 samples × 2 lightings + the thin/thick test; a drawing and a "detail score" (0–3) each |
| prediction form | pick a picture: from above or from below shows more | sentence + reason for each sample |
| why-it-works | contrast picture: torch above (light bounces off, blob) vs mirror below (light comes through, details) + ≤ 2 sentences | Claim–Evidence–Reasoning with their detail scores |

## 3. Pedagogical devices used
- **POE:** predict which lighting shows more → look → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the detail scores and drawings.
- **Productive failure:** Pia puts a whole thick leaf on the stage "so there's more to see"; with light from below it's just dark. Thin is the fix: a torn edge or a peeled skin of the leaf (introduced MS-1).
- **Dialogic prompts:** "Where is the light going?", "Why did the thick leaf go dark?"
- **Guided-discovery fading:** the stage set-up is pictured; the 9–12 comparison table is open.

## 4. Builds on
- **Earlier episodes:** BI-1 (a round water drop bends light and magnifies; smaller drop = more magnification); OP-1 (light travels in straight lines, if done).
- **Prerequisites for an optional entry:** BI-1 done. Skill: placing a small drop with a syringe; the drop-as-lens idea (recapped in one box).

## 5. Episode premise
Teo's drop magnifier from the phone episode showed big salt grains, but a leaf looked like a green smudge. A science book shows microscopes with a little mirror underneath. The children print a stage with a tilting foil mirror and light the sample from below. Side-quest off A Drop that Magnifies. Full premise: `content/BI+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** top-lit, a leaf scrap or paper looks flat and blurry; bottom-lit through the drop, leaf cells often show as tiny outlined boxes at the thinnest torn edge (a single see-through layer works best), paper shows a web of fibres, a hair shows as a dark rod with lighter edges. One tissue layer shows fibres; four layers just look dark.
- **Designed expected failure (productive failure):** thick sample + light from below = dark.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| circle stays dark | mirror not aimed at the torch; sample too thick | tilt the mirror holder notch by notch until the circle glows; use a thinner sample |
| everything blurry | drop height wrong | slide the height wedge until sharp; a smaller drop needs the sample closer |
| glare, too bright to look | torch reflected straight up | use the matte (crumpled then smoothed) side of the foil; put one paper-towel layer over the mirror as a diffuser |
| drop slides off | film slack or tilted | stretch the cling film tight on the stage ring; set the stage level |
| drop dries during the session | small drop, warm room | add a fresh drop with the syringe |

## 7. Time
- **Printing:** ≈ 2.0 h (stage with legs 0.9 h, tilting mirror holder 0.4 h, height wedge and sample slides 0.4 h, phone clip 0.3 h). Under the 4 h cap.
- **Family session:** 6–8: 35 min; 9–12: 45 min.
- **Adult prep:** 5 min: stretch cling film on the stage ring; crumple and smooth a foil square for the mirror; pick a leaf from outside.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| stage with legs | 80 × 80 top with a Ø 12 mm hole covered by cling film for the drop; four legs 60 mm tall; a side slot for the sample slides | 80 × 80 × 65 | PLA | — |
| tilting mirror holder | 50 × 50 frame under the stage, holding a foil square, tilting in 5 detent notches towards the phone torch beside it | 60 × 55 × 30 | PLA | — |
| height wedge | sliding ramp that raises the sample slide 0–6 mm under the drop (focus; the adjustable feature) | 60 × 25 × 8 | PLA | — |
| sample slides (×3) | 70 × 25 frames with a 15 × 15 cling-film window for the sample | 70 × 25 × 2 | PLA | — |
| phone clip | holds a phone camera over the drop for 9–12 photos (rests on the stage, no clamping on the glass) | 90 × 40 × 15 | PLA | width wedge for phones 65–85 mm (adjustable) |

All parts print flat without supports; legs are vertical posts. No glass anywhere: cling film replaces the source's glass panes. Walls ≥ 1.6 mm on the legs.

**Home kit:** a smartphone with torch (and camera for 9–12); aluminium foil (one 50 mm square); cling film; tape; tap water; a 5 ml needle-free syringe; samples: a thin leaf scrap (torn edge), a hair, paper towel (one layer), a few salt grains; paper and pencil; ruler.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Light (rule 19, F5):** phone torch only, reflected from matte foil; **no laser and no laser lens** (the source's laser-pointer lens option is removed). Never look straight into the torch; the mirror is crumpled foil so the light is soft.
- **Glass (rule 17, F6):** no glass panes or glass mirrors; cling film and foil only.
- **Water (F16):** a few drops only; phone kept dry (the drop sits on the stage film, not on the phone); a cloth nearby.
- **Small parts (rule 21, F13):** all printed parts ≥ 60 mm; salt grains and hair are tiny but harmless; the syringe is needle-free. Younger children in the house: put the syringe away after.
- **Plants:** use a leaf from a common garden plant or a lettuce leaf from the fridge; no unknown plants; hands washed after.
- **Microbes (F7):** samples are looked at and thrown away the same day; no pond water is kept.
- **Magnets, heat, chemicals, pressure, batteries (beyond the phone's sealed battery), tools, launched parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** stretches the film; gets the leaf; supervises the phone near water; asks "where is the light going?"
- **What the child does:** places drops and samples, tilts the mirror, focuses, looks, draws, records.
- **Clean-up:** samples in the bin; film off; parts dried.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — light and vision; living things have structure (plant cells); use of simple instruments; observe and draw.
- **NGSS (K–6 practices):** developing and using models (the stage as a microscope); planning and carrying out investigations. Content pointer: 4-PS4-2 (light reflecting and passing through), 4-LS1-1 (internal structures of plants).

## 11. Licence provenance
- Source candidate CAND-242: Ingenium "Water microscope" (https://ingenium.ca/en/learn/science-at-home/water-microscope/), licence not stated; The Naked Scientists "Drop magnifier" (https://thenakedscientists.com/get-naked/experiments/drop-magnifier), ©; Scout Life "Make a microscope" (https://scoutlife.org/hobbies-projects/projects/200/make-a-microscope/), ©.
- **Redesign from concept: no geometry, text or images copied.** The stage, tilting mirror holder, wedge, slides and phone clip are original designs; glass and laser-lens options are removed.
