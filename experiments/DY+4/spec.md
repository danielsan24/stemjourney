---
exp_id: DY+4
code: DY+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Windmill Lifter"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 55}
print_hours: 1.8
filament_grams: 59
mass_model: corrected
source_candidates: [CAND-044]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# DY+4 — The Windmill Lifter

## 1. Concept
Moving air pushes on tilted blades and turns them, and the turning can do work, such as winding a string to lift a load; how much it lifts depends on the blade angle.
- **6–8:** wind pushes the slanted blades round, and the turning windmill winds up a string and lifts the bucket; face-on or edge-on blades don't turn.
- **9–12:** air hitting a tilted blade is pushed sideways, and the blade is pushed the other way, so the rotor turns. The energy of the moving air becomes the energy of the lifted load. Angles are measured from the wind direction (along the axle). Blades edge-on (0°) catch no push; blades face-on (90°) are pushed straight back but not round; an in-between angle (for this card rotor often around 30–60°) lifts the most, and the family finds its own best angle.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | clips card blades into the hub, picks one of three angles, fans or holds it in the wind, counts load rings lifted to the top | tests 5 blade angles (0°, 30°, 45°, 60°, 90°, from the wind direction) with the same wind source; records the heaviest load lifted and the lift time for 3 rings; picks the best angle |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 3 angles (edge-on, slanted, face-on), one load test each | 5 angles × 3 tries; load and time table |
| prediction form | pick a picture: edge-on, slanted or face-on blades lift most | sentence + reason: "__° will lift the most because…" |
| why-it-works | contrast picture: wind on a face-on card (pushed back, no turn) vs a slanted card (pushed round) + ≤ 2 sentences | Claim–Evidence–Reasoning from their table |

## 3. Pedagogical devices used
- **POE:** predict the best angle → test → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the angle table.
- **Productive failure:** Pia sets the blades face-on to "catch the most wind"; the rotor is pushed back hard but does not turn. Recovery: slant the blades (introduced MS-1).
- **Dialogic prompts:** "Where does the wind push a face-on blade? A slanted one?", "Where did the energy for lifting come from?"
- **Guided-discovery fading:** build pictured; the 9–12 angle series is planned by the child.

## 4. Builds on
- **Earlier episodes:** DY-1 (fair test: change one thing, three tries, middle value; a set angle from notches); MC-3 (a load lifted by a string over a wheel) if done; MS-1 (counting a load).
- **Prerequisites for an optional entry:** DY-1 done. Skill: "change only one thing". The angle-detent idea is recapped.

## 5. Episode premise
Washing on the courtyard lines flaps all day, and Signora Rosa wonders if all that wind could carry her peg bag up to the second-floor balcony. The children build a windmill whose turning winds a string and lifts a little bucket. Side-quest off Straw Rocket Range. Full premise: `content/DY+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** blades at 0° (edge-on) and 90° (face-on) do not turn the rotor; slanted blades turn it and lift the bucket; the most rings lifted are at an in-between angle, often around 30–60° from the wind direction. With a fanned card, 1–4 rings (3 g each) are typical; outdoor breezes vary, so the comparison uses the same wind source for every angle.
- **Designed expected failure (productive failure):** face-on blades get pushed but don't turn.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| rotor won't turn with any angle | axle friction; string rubbing on the yoke or the bottle | check the skewer axle spins freely (remove the tape-shim turn); start with an empty bucket |
| rotor turns but load slips back | no ratchet; wind gust stops | the drum has a printed pawl: make sure it clicks in; lift in one steady run |
| blades fold back | card too thin or wet | use cereal-box card; double the blade with tape along the edge |
| results differ every try | fanning changes | fan from the tape line 50 cm from the rotor, 20 even fans per try, same person |
| windmill tips in the wind | bottle not full, or not taped | use a full 500 ml water bottle with its cap on; tape its base to the table |

## 7. Time
- **Printing:** ≈ 1.8 h, 59 g on the corrected mass model (Q-009), 1 plate. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - bottle-top yoke (×1): Ø 36 × 15 collar over the bottle cap, two 55 × 10 × 3 arms, two axle bearing bosses, flexure pawl; volume ≈ 10.9 cm³, area ≈ 105 cm² → 11.5 g, 0.32 h
  - hub with drum (×1): windowed Ø 60 × 3 hub, 4 detent blade clips, Ø 20 × 20 drum, Ø 40 ratchet; volume ≈ 25.0 cm³, area ≈ 147 cm² → 18.6 g, 0.52 h
  - bucket (×1): Ø 40 × 35 cup, 1.2 mm wall, ring post and hook; volume ≈ 8.2 cm³, area ≈ 138 cm² → 10.1 g, 0.28 h
  - load rings (×6): Ø 35 (Ø 12 hole) × 2.9, printed solid (100 % infill) so each weighs 3 g; 2.46 cm³ each → 18.3 g, 0.51 h
  - plate overhead 0.15 h. Total 58.5 g, 1.78 h (rounded to 59 g, 1.8 h); walls ≥ 1.6 mm on the collar, arms, bearings and drum, ≥ 1.2 mm elsewhere.
- **Family session:** 6–8: 45 min; 9–12: 55 min.
- **Adult prep:** 10 min: cut a skewer to 120 mm (point removed) as the axle; cut four blade blanks 70 × 50 mm from card for 6–8; fill a 500 ml bottle and tape it at the table edge; tape a fan line 50 cm in front of the rotor.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| bottle-top yoke | collar that pushes over the cap of a full 500 ml water bottle (the bottle is the tower and the ballast); two arms carry the skewer axle ≈ 50 mm above the cap; flexure pawl on one arm | 60 × 36 × 70 | PLA | collar S/M/L for caps Ø 29.5–31.5; axle bore for skewers Ø 3–4 mm, free fit + tape-shim sleeve (adjustable) |
| hub with drum | windowed Ø 60 hub at the front of the axle; each clip grips a card blade and turns in detents measured from the wind direction: 0° (edge-on), 15°, 30°, 45°, 60°, 75°, 90° (face-on), with embossed numbers; a Ø 20 string drum with a ratchet on the back end, so the load can't run back past the pawl | Ø 60 × 30 + drum Ø 40 × 25 (clips captive on the hub) | PLA | — |
| bucket | Ø 40 open cup on a hook that hangs from the string; post for the rings | Ø 40 × 35 | PLA | — |
| load rings (×6) | Ø 35 rings, 3 g each (printed solid), embossed "3 g", stacked on the bucket's post | Ø 35 × 3 | PLA | — |

Episode total: **≈ 59 g, ≈ 1.8 h** (corrected-model plan, not yet confirmed by CAD). The windmill stands at the table edge with the drum side over the edge, so the bucket hangs clear and can rise 50 cm; a pencil mark on the string 50 cm above the bucket shows a full lift when it reaches the drum.

- **Shrink pass:** 90.0 g, 4.27 h → 59 g, 1.8 h (corrected model). Tried and kept: the 160 mm tower and ballast tray (the biggest part) replaced by the full 500 ml ballast bottle itself, with a small printed yoke on its cap; the drum merged into the hub (one part fewer); the hub windowed; the fan line marker replaced by a tape line; the lift scale replaced by a pencil mark on the string; 1 plate. Kept: the six 3 g rings (they are the measured load, so they stay solid). Under the 72 g / 3.6 h target; angles, detents and the lift count unchanged.

All parts print without supports; clips and hub print flat, drum up; the yoke prints collar down with its arms as vertical webs. Walls ≥ 1.6 mm on the yoke and axle bearings.

**Home kit:** card (4 blades, ~70 × 50 mm each, plus a large fanning card ~A4); 1 wooden skewer (adult-cut); string (60 cm); tape (also the 50 cm fan line); a full 500 ml water bottle with cap (tower and ballast); clock or phone timer; pencil; ruler.

**Top-up:** none (the source's generator motor, lamp and wiring are replaced by a string-winding drum that lifts a load).

## 9. Safety notes (feeds the Grown-up check)
- **Rotating parts (rule 21, F15):** soft card blades on a 150 mm rotor turning at walking pace; faces stay at arm's length; nobody puts fingers in the rotor while it turns. Indoors, wind comes from fanning a card or blowing, **never from a hair-dryer or electric fan** (no mains in the experiment).
- **Small parts (rule 21, F13):** every loose printed part is ≥ 35 mm; blade clips are captive on the hub. Younger children in the house: string goes away after the session.
- **Tools (F14):** the adult cuts the skewer and removes its point; 6–8: the adult cuts card blades; 9–12: child-safe scissors with the adult present.
- **Outdoors:** pick a breezy (not stormy) day; stay in the courtyard or garden, away from roads.
- **Magnets, heat, chemicals, water (only the closed bottle under the yoke), pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts the axle and blades; checks the pawl; asks "where does the wind push?"
- **What the child does:** builds, sets angles, fans or holds the windmill, counts rings, records.
- **Clean-up:** wind the string; keep the rings in the bucket.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — energy and its transformations, air in motion; technology — renewable energy, simple machines.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; designing solutions. Content pointer: 4-PS3-4 (device that converts energy from one form to another); 4-ESS3-1 (energy from natural resources).

## 11. Licence provenance
- Source candidate CAND-044 (seed): "Wind Generator" kit, from the seed catalogue (`research/seeds.jsonl`, SEED-044; title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The detent blade hub, ratchet drum, bucket, rings and bottle-top yoke are original designs; windmills are public knowledge.
