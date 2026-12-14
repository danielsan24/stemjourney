---
exp_id: DY+7
code: DY+7            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Printed Dart Glider"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 50}
print_hours: 2.8
filament_grams: 46
source_candidates: [CAND-451]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+7 — The Printed Dart Glider

## 1. Concept
Wing tips angled upwards (dihedral) make a glider steady in roll, so it flies straight; with flat tips a small tilt is not corrected and it slides into a spiral.
- **6–8:** not a 6–8 episode (fine trimming and repeatable launches). A younger sibling can be the "path drawer", behind the launch line, drawing whether each flight went straight or curled round. The one true sentence for them: "Wing tips bent up help a glider fly straight."
- **9–12:** when a glider with up-angled tips tilts to one side, the lower wing tip meets the air at a better angle and gets a little more lift than the upper one, which pushes the glider back level. With flat tips there is no such restoring push, so a small tilt grows into a spiralling turn. Too much dihedral makes it rock from side to side. Heavier gliders (more infill) fly faster but glide down at a similar slope.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: path drawer behind the launch line | snaps on tip pairs (0°, 10°, 20°, 30°); launches 3 times each from the launch rail; records straightness (side drift at 4 m) and distance; then compares the light and heavy body |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) draw each path | 4 tip angles × 3 launches → drift table → best angle → Try This Too: heavy body |
| prediction form | (sibling) pick a picture: straight or spiral | sentence + reason: "The straightest flight will be __° because…" |
| why-it-works | (sibling) contrast picture: flat tips spiral, up-tips straight | Claim–Evidence–Reasoning with the drift table |

## 3. Pedagogical devices used
- **POE:** predict the straightest angle → launch → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the drift table.
- **Productive failure:** Teo's first flights are with flat tips; the glider curls round into the wall every time. He blames his launch; the launch rail shows it is the wing (introduced MS-1).
- **Dialogic prompts:** "When it tips left, which wing tip meets the air better?", "Why might too much bend make it wobble?"
- **Guided-discovery fading:** the test plan (what to keep the same) is written by the child.

## 4. Builds on
- **Earlier episodes:** DY-1 (fair launch, lane rules, three tries, middle value); MS-1 (balance).
- **Prerequisites for an optional entry:** DY-1 done. If DY+6 (Card-Plate Glider) was done, the nose-weight idea is familiar; not required. Core DY-5 is not needed.

## 5. Episode premise
Teo's paper darts always curl left. Ines prints a small plastic dart glider and a set of clip-on wing tips at different angles. Which tips make it fly straight down the courtyard? Side-quest off Straw Rocket Range. Full premise: `content/DY+7/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** from the launch rail at shoulder height, flat (0°) tips usually drift strongly or spiral within 3–4 m; 10–20° tips fly the straightest; 30° flies straight but rocks from side to side. The heavy body glides faster but about as far.
- **Designed expected failure (productive failure):** flat tips → spiral, blamed on the launch first.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| every flight dives | nose too heavy for this body; launched downward | use the launch rail at level; check the balance mark on the body |
| every flight stalls and drops | launched too hard and upward | use a gentle push along the rail; never throw it like a dart at speed |
| one tip pops off in flight | tip clip loose | press the tip until it clicks; add one turn of tape round the joint (adjustable) |
| straight one day, curls the next | a draught or a tip clipped on unevenly | test indoors in a still hall; match tip marks |
| body cracked after a crash | hard floor | the adult inspects after each crash; print a spare body (0.6 h) |

## 7. Time
- **Printing:** ≈ 2.8 h (light body 0.6 h, heavy body 0.7 h, four tip pairs 0.8 h, launch rail 0.7 h). Under the 4 h cap.
- **Family session:** 9–12: 50 min.
- **Adult prep:** 10 min: remove stringing and smooth edges; clear a 6 m indoor lane; set the launch rail on a chair back or table edge.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| dart body, light | one-piece flat delta body and inner wing, 160 mm long × 120 mm span, 0.8 mm skin, a solid hemispherical blunt nose (radius 13 mm) and a vertical fin; tip sockets at each side | 160 × 120 × 30 | PLA (10 % infill in the spine) | — |
| dart body, heavy | identical outside shape, spine at 60 % infill (≈ +4 g) | 160 × 120 × 30 | PLA | — |
| wing-tip pairs (×4) | snap-in tips, 25 mm span each, at 0°, 10°, 20°, 30°; embossed angle numbers | 45 × 30 × 15 | PLA | socket: snap with a tape-turn shim (adjustable) |
| launch rail | 150 mm rail with a guide groove and a back stop that clamps to a table edge or chair back; the glider is pushed gently along it so every launch is the same | 150 × 40 × 40 | PLA | clamp wedge for 15–30 mm edges (adjustable) |

All parts print flat without supports; the nose prints as a half-dome on the flat face (45° max). Total span with tips 170 mm. Aerodynamic skins at 0.8 mm (two perimeters); the spine and nose are load-bearing (≥ 1.6 mm).

**Home kit:** tape; string (6 m marked every 50 cm) or a ruler; a sock as the landing marker; pencil and paper.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Launched parts (rule 21, rule 28a, F15):** the nose is a solid blunt dome, radius 13 mm (≥ 12 mm); glider mass ≈ 12–16 g. Launched gently from the rail, never thrown like a dart, never towards a person, pet or window. Cleared 6 m lane; "clear" called before fetching. The adult inspects for cracks after hard landings and retires a cracked body.
- **Small parts (rule 21, F13):** the wing tips are 45 mm; spare tips are kept in a box. Younger children in the house: the glider is not a toy dart for toddlers; store it on a shelf.
- **Tools (F14):** the adult removes stringing and smooths edges before the session.
- **LW-PLA:** not used (ordinary PLA).
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** prepares parts; clears the lane; calls "clear"; asks "which wing tip meets the air better?"
- **What the child does:** clips tips, launches from the rail, measures drift and distance, records.
- **Clean-up:** tips back in their box; glider on a shelf.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — forces and air; technology — design and test an object; mathematics — measure, compare, chart.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; optimising designs (3–5-ETS1-3). Content pointer: 3-PS2-1, 3-PS2-2.

## 11. Licence provenance
- Source candidate CAND-451: Instructables "3D Printed Glider" by ishirgaur (https://www.instructables.com/json-api/showInstructableModel?urlString=3D-Printed-Glider-1), CC BY-NC-SA 4.0 (not an allowed licence).
- **Redesign from concept: no geometry, text or images copied.** The body, blunt nose, snap-in dihedral tips and launch rail are original designs; only the general idea of a printed one-piece glider with variants is taken. No CAD software brand appears in child-facing text.
