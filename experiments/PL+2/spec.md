---
exp_id: PL+2
code: PL+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Shake Table Towers"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 45, 9-12: 55}
print_hours: 2.2
filament_grams: 66
mass_model: corrected
source_candidates: [CAND-101]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# PL+2 — The Shake Table Towers

## 1. Concept
When the ground shakes, a tower sways; diagonal braces make it much stiffer so it sways far less, and every tower has a shaking speed at which it sways the most.
- **6–8:** on the shaking table, the tower without cross-pieces wobbles and topples its roof; with diagonal braces it stays straight.
- **9–12:** a plain frame of posts and floors can lean into a parallelogram easily; a diagonal brace forms triangles, which can't change shape without stretching or squashing a side, so the frame is much stiffer. Each tower also has its own natural swaying rhythm (like a pendulum); if the table shakes at that rhythm, the sway grows (resonance). Bracing raises the natural rhythm and cuts the sway.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | builds a 3-floor straw tower, turns the crank slowly then fast while a partner watches the roof, then tapes on the card X-braces and tries again | builds one tower and tests it unbraced, then braced; cranks at a steady counted rate (turns per 10 s) from slow to fast; finds the rate where each tower sways most; measures sway on the upright ruler |
| reading | read-aloud by the adult | reads alone |
| steps the child does | unbraced vs braced, slow and fast crank | 2 towers × 5 crank rates; sway table; the "most sway" rate for each |
| prediction form | pick a picture: braced or unbraced tower stands | sentence + reason: "The braced tower's worst rate will be faster/slower because…" |
| why-it-works | contrast picture: square frame squashing into a slanted shape vs a triangle that won't + ≤ 2 sentences | Claim–Evidence–Reasoning with their sway table |

## 3. Pedagogical devices used
- **POE:** predict which stands and where it sways most → crank → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the sway table.
- **Productive failure:** Pia's first tower is the tallest possible with a heavy roof of extra coins, "to make it strong"; it topples at the slowest crank. Removing weight from the top and adding braces is the fix; Pia now suggests the removal herself (introduced MS-1).
- **Dialogic prompts:** "What shape does the floor make when it leans?", "Why might there be one 'worst' speed?"
- **Guided-discovery fading:** the 6–8 build is pictured; the 9–12 brace layout is chosen by the child.

## 4. Builds on
- **Earlier episodes:** PL-1 (the seismograph: ground shaking, a heavy mass, recording sway); AC-3 (pendulums have a natural rhythm; resonance), if done; DY-1 (fair test).
- **Prerequisites for an optional entry:** PL-1 done. Skills: shaking-and-recording idea; counting turns with a timer. AC-3 is earlier in the Core; its "natural rhythm" idea is recapped in one box.

## 5. Episode premise
A news report shows buildings swaying in a distant earthquake. Teo worries about Spindle Street's nine floors. The children print a hand-cranked shake table and build straw towers to test what keeps a building standing. Side-quest off Draw the Shake. Full premise: `content/PL+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the unbraced tower sways widely and its roof box often falls off at some crank rate; the braced tower sways much less at the same rates. Each tower has a crank rate at which it sways most; for the braced tower that rate is faster (or above what a hand can crank). A heavy roof makes swaying worse.
- **Designed expected failure (productive failure):** tall tower with a heavy roof topples at once.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| platform jams | crank cam rubbing; card platform bent | check the rubber-band return is fitted; flatten or replace the card platform in its edge clip |
| tower walks off the platform | ground floor plate loose | tape the ground floor plate to the card platform with two strips |
| straws pop out of floor plates | straw loose | use the S/M/L floor-plate sockets; one tape turn (adjustable) |
| sway hard to compare | crank rate uneven | count turns aloud with a timer: 5, 10, 15, 20 turns per 10 s |
| table slides on the table top | base frame not taped | tape both rails' ends to the table top |

## 7. Time
- **Printing:** ≈ 2.2 h, 66 g on the corrected mass model (Q-009). The pre-Q-009 plan (78 g, 3.8 h) re-estimates to about 98 g, 4.6 h, the largest share in the solid base with ballast pocket and the sliding platform. The base becomes an open ladder frame taped to the table (no ballast pocket or bottle); the platform becomes doubled corrugated card held in a printed edge clip that takes the cam push and the return band; the six printed brace strips become card strips taped across the walls as X-braces (triangles either way); the sway scale becomes the ruler taped upright to the frame end; the floor plates become open frames and the roof box shrinks to Ø 34. The ± 6 mm cam shake, the straw towers, braced vs unbraced and the "worst rate" search are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - base frame (×1): two 160 × 6 × 8 rails with lips that hold the card platform, two 110 × 10 × 3 ties, crank bearing block with 1.6 mm walls; volume ≈ 28.0 cm³, area ≈ 225 cm² → 25.9 g, 0.73 h
  - platform edge clip (×1): 90 mm U-clip on the card platform's edge, cam face and band hook; volume ≈ 6.2 cm³ → 7.7 g, 0.22 h
  - crank with eccentric cam (×1): 40 mm arm, handle, Ø 24 cam (± 6 mm), axle; volume ≈ 7.1 cm³ → 6.0 g, 0.17 h
  - floor plate (×4): 60 × 60 × 1.6 open frame with four straw sockets; volume ≈ 3.8 cm³, area ≈ 56 cm² → 4.8 g, 0.13 h each
  - roof box with snap lid (×1): Ø 34 × 22, 1.2 mm walls, holds up to 6 coins; ≈ 5.6 cm³ → 7.0 g, 0.20 h
  - plate overhead (2 plates) 0.3 h. Total 65.7 g, 2.14 h (rounded to 66 g, 2.2 h); walls ≥ 1.6 mm on frame, clip and crank (load-bearing), ≥ 1.2 mm on the roof box.
- **Shrink pass:** 98 g, 4.6 h → 66 g, 2.2 h (target met). Tried: open taped frame, card platform in a printed clip, card X-braces, ruler as sway scale, open floor plates, smaller roof box. Kept printed: frame, cam and crank (the shake must repeat), floor plates (S/M/L straw sockets) and the sealed coin box (small-parts safety).
- **Family session:** 6–8: 45 min; 9–12: 55 min.
- **Adult prep:** 15 min: cut two 120 × 100 card sheets from a box, tape them together and push them into the edge clip; cut 12 card strips 10 × 125 mm (braces); tape the base frame to the table and the ruler upright at its end; check the rubber band return; count out straws and coins.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| base frame | open ladder frame taped to the table: two rails with lips that guide the card platform, a crank bearing | 160 × 110 × 25 | PLA | — |
| platform edge clip | grips the edge of the card platform; the cam pushes it, a rubber band returns it | 90 × 15 × 10 | PLA | card slot fit with a tape-shim strip (adjustable) |
| crank with eccentric cam | crank handle on an axle; the cam moves the platform ± 6 mm per turn | 60 × 40 × 40 | PLA | — |
| floor plates (×4) | 60 × 60 open frames with four straw sockets at the corners | 60 × 60 × 10 | PLA | straw sockets S/M/L by straw ladder |
| roof box with lid | Ø 34 box holding up to 6 coins as the roof mass; snap lid | Ø 34 × 22 | PLA | — |

All parts print flat without supports. Walls ≥ 1.6 mm on frame, clip and crank.

Episode total: **≈ 66 g, ≈ 2.2 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 12 straws (columns, 100 mm each, cut by the adult or 9–12 with child-safe scissors); corrugated card (two 120 × 100 sheets: the platform); thin card from a cereal box (12 brace strips 10 × 125 mm, taped on as X-braces); 1–6 coins (in the roof box); 1 rubber band; tape; ruler (taped upright as the sway scale); clock or timer.

**Top-up:** none (no motor: the shaking is hand-cranked).

## 9. Safety notes (feeds the Grown-up check)
- **Rotating parts (F15):** a hand crank at walking pace; the cam is under the platform, covered; fingers stay on the handle. Nothing is launched: falling towers drop a few centimetres onto the table.
- **Small parts (rule 21, F13):** coins are sealed in the 40 mm roof box (snap lid closed by the adult); braces are 125 mm card strips; all printed parts ≥ 34 mm. Younger children in the house: coins and rubber bands go away after.
- **Tools (F14):** 6–8: the adult cuts straws and card; 9–12: child-safe scissors with the adult present.
- **Emotional note:** earthquakes can frighten children; the adult keeps the talk on how engineers make buildings safer, not on disasters.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** checks the return band; seals coins; asks "what shape does the floor make when it leans?"
- **What the child does:** builds towers, cranks, counts, measures sway, records.
- **Clean-up:** count coins; straws and card reused or recycled.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — Earth (earthquakes), forces and structures; technology — design and test structures; mathematics — triangles and quadrilaterals, rates.
- **NGSS (K–6 practices):** planning and carrying out investigations; designing and comparing solutions. Content pointer: 4-ESS3-2 (design solutions to reduce the impact of natural Earth processes), 3–5-ETS1-3.

## 11. Licence provenance
- Source candidate CAND-101 (seed): "STEM kit family: Earthquakes", from the seed catalogue (`research/seeds.jsonl`, SEED-101; kit-family title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The cam-driven shake table, edge clip, floor plates and roof box are original designs; shake tables are a public engineering-education idea.
