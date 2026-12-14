---
exp_id: DY+6
code: DY+6            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Card-Plate Glider"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.6
filament_grams: 30
source_candidates: [CAND-453]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+6 — The Card-Plate Glider

## 1. Concept
A flying wing glides smoothly only when it is trimmed: enough weight at the nose and its back edges bent slightly up; with too little nose weight it swoops and stalls, with too much it dives.
- **6–8:** a card glider needs a little weight on its nose and its back flaps bent up a bit; then it glides instead of flipping or diving.
- **9–12:** the glider balances (its centre of gravity) at one point; the air's lift acts at another. With the balance point a little ahead of where the lift acts, a nose-down nudge is corrected by the upturned back edges (elevons), and the glider settles into a steady glide. Too far back → it pitches up, slows, stalls and drops (a swoop); too far forward → it dives. Bending the elevons more up raises the nose; bending one more than the other turns it.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | traces and colours the glider (adult cuts), clips on a nose weight, bends the flaps on the fold lines, launches gently, sorts flights into "flip / glide / dive" | traces and cuts (child-safe scissors, adult present), finds the balance point on the printed balance post, tests 0/1/2/3 g nose clips × 3 gentle launches, then trims elevons for straight flight and a loop |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 3 nose clips × 1 launch each, then the best one again | 4 nose clips × 3 launches; records distance and path; then elevon trimming |
| prediction form | pick a picture: no weight, small weight or big weight glides best | sentence + reason + a sketched path for each clip |
| why-it-works | contrast picture: no weight (flips), right weight (glides), heavy (dives) + ≤ 2 sentences | Claim–Evidence–Reasoning with the balance-point marks and their table |

## 3. Pedagogical devices used
- **POE:** predict the best clip → launch → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the clip table and balance marks.
- **Productive failure:** Pia's first launch has no nose clip and flat elevons ("lighter flies better"); it flips over and flutters down. Recovery: add the nose clip and bend the elevons up (introduced MS-1).
- **Dialogic prompts:** "Where does it balance on the post?", "What did the nose do just before it fell?"
- **Guided-discovery fading:** cut and fold pictured; the trimming steps are open for 9–12.

## 4. Builds on
- **Earlier episodes:** DY-1 (gentle launch, lane cleared, "clear" call, three tries, middle value); MS-1 (balance point on a pivot).
- **Prerequisites for an optional entry:** DY-1 and MS-1 done. This is an easier first glider; families who later do Core DY-5 (The Courtyard Glider) will meet the balance-point idea again in a stretch build. It does not need DY-5.

## 5. Episode premise
Teo finds a picnic plate caught in the courtyard's wind, sailing a few metres before flipping. Could a plate fly properly? The children trace a flying-wing glider onto card with a printed template and learn to trim it with nose clips. Side-quest off Straw Rocket Range. Full premise: `content/DY+6/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with no nose clip the glider pitches up and flips or flutters down; with a light-to-middle clip and elevons bent up about 5–10 mm, it glides 3–6 m from a gentle shoulder-height launch; with the heaviest clip it dives steeply. Bending one elevon more makes it turn towards that side.
- **Designed expected failure (productive failure):** no nose weight, flat elevons → flip and flutter.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| glider flips over or flutters | balance point too far back; elevons flat | add the next nose clip; bend both elevons up to the 5 mm mark on the template gauge |
| glider dives into the floor | too much nose weight; elevons down | use a lighter clip; bend elevons up a little more |
| swoops up, stalls, drops | slightly tail-heavy or launched too hard | add 1 g; launch gently, level, like sliding it off a table |
| always turns one way | elevons uneven; card warped | match both elevons on the gauge; flatten the card under a book |
| card goes soft | bent or damp after many crashes | trace a new one; the template makes copies identical |

## 7. Time
- **Printing:** ≈ 1.6 h (tracing template 0.8 h, four nose clips 0.4 h, fin clip and balance post 0.4 h). Under the 4 h cap.
- **Family session:** 6–8: 40 min; 9–12: 50 min.
- **Adult prep:** 10 min: flatten a cereal-box panel; for 6–8, cut out the traced glider.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| tracing template | 165 mm flying-wing outline (scaled for card and the print envelope) with notches marking the elevon cuts, fold lines and the balance mark; a slot gauge at the edge shows 5 and 10 mm elevon bends | 165 × 165 × 2 | PLA | — |
| nose clips (×4) | rounded clip-on bumpers for the front edge, 0 / 1 / 2 / 3 g, all the same outer shape with a front radius of 14 mm; embossed 0–3 dots | 40 × 30 × 12 | PLA (3 g one at 100 % infill) | clip gap fits card 0.3–0.6 mm, with a wedge rib (adjustable) |
| fin clip | holds a card fin upright on the centre line at the back | 40 × 20 × 15 | PLA | — |
| balance post | cone-topped post on a base: the child balances the glider on it to find and mark its balance point | Ø 40 × 60 | PLA | — |

All parts print flat without supports; the post's cone is 45°. The 0 g clip is the blunt bumper alone (radius 14 mm ≥ 12 mm). Walls ≥ 1.2 mm.

**Home kit:** card (a cereal-box panel, about 170 × 170 mm per glider); pencil; markers; tape; ruler; child-safe scissors (9–12, adult present); a sock as a landing marker.

**Top-up:** none. The source's foam plate is not used: single-use foam plates are no longer widely sold in the EU, and thin card traced from the printed template flies well at this size. (A paper picnic plate also works if the family has one.)

## 9. Safety notes (feeds the Grown-up check)
- **Launched parts (rule 21, rule 28a, F15):** a light card glider (≈ 6–9 g) with a blunt printed nose bumper, radius 14 mm (≥ 12 mm), on every flight, including the "0 g" test. Launched gently, never thrown hard, never towards a person or pet; a cleared 6 m lane; "clear" is called before fetching.
- **Small parts (rule 21, F13):** nose clips are 40 mm long; the fin clip 40 mm. Younger children in the house: tidy clips into the template box afterwards.
- **Tools (F14):** 6–8: the adult cuts the card; 9–12: child-safe scissors with the adult present. Elevon slits are cut by the adult for both bands (short cuts into folded card).
- **LW-PLA:** not used.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts or supervises cutting; cuts the elevon slits; clears the lane; asks "what did the nose do?"
- **What the child does:** traces, decorates, clips, finds the balance point, bends elevons, launches, records.
- **Clean-up:** recycle card scraps; keep clips with the template.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — forces, balance, air; technology — build, test and improve an object.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; optimising a design (3–5-ETS1-3). Content pointer: 3-PS2-1 (balanced and unbalanced forces).

## 11. Licence provenance
- Source candidate CAND-453: AMA / Exploring "Build and Fly" foam-plate glider by Jack Reynolds (https://www.exploring.org/activity/introductory-fpg-9-build-and-fly/, https://www.amaflightschool.org/diy/quick-projects-fpg-9), © AMA, all rights reserved; Wikipedia overview (https://en.wikipedia.org/wiki/FPG-9), CC BY-SA (not allowed for adaptation).
- **Redesign from concept: no geometry, text or images copied.** The 165 mm card outline is drawn fresh for card and the print envelope (no pattern traced or scaled from the source); the nose clips, fin clip, gauge and balance post are original. The source model name is not used in any title or child-facing text.
