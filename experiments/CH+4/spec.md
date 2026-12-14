---
exp_id: CH+4
code: CH+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Molecules You Can Hold"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 50}
print_hours: 2.3
filament_grams: 70
mass_model: corrected
source_candidates: [CAND-271]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# CH+4 — Molecules You Can Hold

## 1. Concept
Molecules are atoms joined at fixed angles, so each has its own shape: water is bent, carbon dioxide is straight, and methane is a three-dimensional pyramid.
- **6–8:** not a 6–8 episode (abstract scale; atom names). A younger sibling can be the "counter": they count the atoms in each model and find the one that matches a picture card ("two little balls and one big one"). The one true sentence for them: "Everything is made of tiny pieces joined together in shapes."
- **9–12:** atoms join by bonds, and the bonds around an atom spread out as far from each other as they can. Carbon's four bonds point to the corners of a pyramid (109.5° apart); oxygen in water has two bonds and two lone pairs, giving a bent shape (about 104.5°); carbon dioxide's two double bonds point opposite ways (180°). The models are about 100 million times bigger than real molecules, and real atoms are not coloured balls; the models show counts and angles, not what atoms look like.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: counts atoms, matches models to picture cards | predicts each shape by drawing, builds water, carbon dioxide and methane, measures angles with the protractor card (booklet page glued on card), then "rebuilds" the fizz reaction from CH-1 (baking soda + vinegar → carbon dioxide) by counting atoms |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) count and match | draw-predict → build 3 molecules → measure angles → atom count of the fizz gas |
| prediction form | (sibling) pick a picture: which model is water | a sketch + sentence for each molecule: "Water will be straight/bent because…" |
| why-it-works | (sibling) picture: water's three atoms | Claim–Evidence–Reasoning with their angle readings |

## 3. Pedagogical devices used
- **POE:** sketch each shape → build → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the measured angles.
- **Productive failure:** Mira draws water as a straight line H–O–H, "the neatest"; the oxygen's sockets only take the hydrogens at a bent angle, and her straight build will not fit. The peg sockets are the evidence (introduced MS-1).
- **Dialogic prompts:** "Why won't the straight water fit?", "What is different between oxygen in water and carbon in CO₂?", "Is a real atom red?"
- **Guided-discovery fading:** water is pictured; methane and CO₂ are built from the rule "bonds spread out".

## 4. Builds on
- **Earlier episodes:** CH-1 (kitchen substances; acids and bases; the fizz of baking soda and vinegar that makes a gas). Optional: CH+3 if done (the fizz gas).
- **Prerequisites for an optional entry:** CH-1 done. Skill: kitchen-lab rules (no chemicals are used in this episode except an optional tiny fizz).

## 5. Episode premise
Teo asks what the bubbles in the cabbage fizz actually are. Mira's book says "CO₂" and "H₂O", which look like codes. The children print atoms with angled sockets and discover that the codes have shapes. Side-quest off Cabbage Colour Detective. Full premise: `content/CH+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** water builds only bent (≈ 104.5° on the protractor card), CO₂ only straight (180°), methane as a pyramid that stands on any three hydrogens. Children often predict all three as flat; the models show otherwise.
- **Designed expected failure (productive failure):** a straight water model does not fit the oxygen's sockets.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| bond pegs fall out | socket loose (printer variation) | use the S/M/L peg variant from the strip; or one turn of tape on the peg (adjustable) |
| bond pegs won't go in | socket tight | use the S peg; twist gently while pushing |
| double bond won't seat | wrong peg | double bonds use the flat two-prong peg marked "=" |
| angle reading way off | protractor card not centred on the middle atom | put the card's centre hole over the middle atom's top dimple |
| hydrogen spheres roll away | round | each atom has a flat seat facet; rest it on the facet |

## 7. Time
- **Printing:** ≈ 2.3 h, 70 g on the corrected mass model (Q-009), 2 plates. Atoms are hollow, 1.2 mm walls (not load-bearing), with a solid boss round each socket. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - carbon (×2): hollow Ø 36, 4 socket bosses; volume ≈ 6.1 cm³, area ≈ 96 cm² each → 7.6 g each, 15.2 g, 0.42 h
  - oxygen (×3): hollow Ø 33, 2 socket bosses; volume ≈ 4.6 cm³ each → 5.7 g each, 17.1 g, 0.48 h
  - hydrogen (×6): hollow Ø 30, 1 socket boss; volume ≈ 3.5 cm³ each → 4.4 g each, 26.2 g, 0.73 h
  - single-bond pegs (×8: 6 M, 1 S, 1 L): Ø 6 × 35 with collar; ≈ 1.1 cm³ each → 8.3 g, 0.23 h
  - double-bond pegs (×2): 35 × 14 × 4; ≈ 2.0 cm³ each → 3.3 g, 0.09 h
  - plate overhead 2 × 0.15 h. Total 70.0 g, 2.25 h (rounded to 70 g, 2.3 h).
- **Family session:** 9–12: 50 min.
- **Adult prep:** 10 min: check peg fit and sort pegs by S/M/L; glue the booklet's protractor page on card, cut it out and poke the centre hole with a pencil.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| carbon atoms (×2) | hollow Ø 36 spheres with 4 sockets at tetrahedral angles (109.5°) and an alternative CO₂ version with 2 opposite double-bond slots (one of the two carbons); embossed "C"; flat seat facet | Ø 36 | PLA | — |
| oxygen atoms (×3) | hollow Ø 33 spheres: one water-type with 2 single sockets at 104.5°, and two CO₂-type with 1 double-bond slot; embossed "O" | Ø 33 | PLA | — |
| hydrogen atoms (×6) | hollow Ø 30 spheres with one socket; embossed "H" | Ø 30 | PLA | — |
| single-bond pegs (×8) | 35 mm pegs with a stop collar, so they can't push all the way in; 6 M for water and methane, plus 1 S and 1 L | Ø 6 × 35 | PLA | S/M/L pegs (Ø 5.8 / 6.0 / 6.2) on a strip |
| double-bond pegs (×2) | flat two-prong link marked "=" | 35 × 14 × 4 | PLA | — |

All spheres print without supports: each is cut flat at −45° latitude (the seat facet), so no overhang exceeds 45°; sockets are teardrop bores; the hollow inside has a pointed (45°) roof, so it needs no support either. Every part is ≥ 30 mm.

Episode total: **≈ 70 g, ≈ 2.3 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 90.0 g, 4.51 h → 70 g, 2.3 h (corrected model). Tried and kept: atoms printed hollow with 1.2 mm walls instead of infilled solids (the biggest saving); carbon Ø 40 → 36 and oxygen Ø 36 → 33 (still told apart by letter and size; hydrogen stays Ø 30, the small-part floor); the printed protractor card replaced by the booklet's protractor page glued on card; single-bond pegs 10 → 8 (6 needed at once, plus S and L); 2 plates. Tried and rejected: 4 hydrogens instead of 6 (water and methane could no longer stand side by side). Under the 72 g / 3.6 h target; every shape and angle is unchanged. Atoms are told apart by embossed letter and size, not by colour (any colour filament works; colours used by chemists may be added as an option).

**Home kit:** pencil; paper; ruler; card (cereal box) and white glue for the protractor card (protractor page in the booklet; the adult pokes the centre hole with a pencil). Optional for the reaction box: 1 teaspoon baking soda + 2 tablespoons white vinegar (5 % acidity) in an open cup, to watch the gas the models represent.

**Top-up:** none (the source's embedded magnets are replaced by printed peg-and-socket bonds).

## 9. Safety notes (feeds the Grown-up check)
- **Magnets (rule 18):** none; the bonds are printed pegs.
- **Small parts (rule 21, F13):** every part is ≥ 30 mm (hydrogen Ø 30, pegs 35 mm). The peg tips are rounded. Younger children in the house: the models are a bag of 21 pieces; count them back into the box; a toddler should not play with the pegs.
- **Chemicals (F4, optional box only):** 1 teaspoon baking soda + 2 tablespoons 5 % white vinegar in an open cup; nothing is tasted; poured away after; no other chemicals.
- **Pressure (F12):** the optional fizz is in an open cup.
- **Heat, batteries, tools, water beyond the optional cup, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** checks peg fit; runs the optional fizz cup; asks "is a real atom red?"
- **What the child does:** predicts shapes, builds, measures angles, counts atoms, explains.
- **Clean-up:** count all 21 parts back into the box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — matter is made of tiny particles; transformations; models; mathematics — angles and solid shapes.
- **NGSS (K–6 practices):** developing and using models; using mathematics (angles). Content pointer: 5-PS1-1 (matter is made of particles too small to be seen).

## 11. Licence provenance
- Source candidate CAND-271: Prusa blog "Stampiamo degli atomi" (https://blog.prusa3d.com/it/stampiamo-degli-atomi-lapprendimento-della-chimica-a-scuola-non-deve-essere-noioso_74320/), © blog; model licence not checked (model host blocked).
- **Redesign from concept: no geometry, text or images copied.** Sphere sizes, sockets, pegs and the protractor page are original designs; bond angles are standard published values (water 104.5°, methane 109.5°, CO₂ 180°). No brand name appears in child-facing text.
