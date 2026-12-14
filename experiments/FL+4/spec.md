---
exp_id: FL+4
code: FL+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Squeeze Pump"
tier: optional
week: null
arc: 2
branches_from: FL-1
row: R02
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 50}
print_hours: 2.8
filament_grams: 55
source_candidates: [CAND-148]
licence_provenance: redesign-from-concept
status: prepared
---

# FL+4 — The Squeeze Pump

## 1. Concept
Rollers that squeeze a soft tube shut and roll along it push the trapped water forward, so a hand crank can pump water without anything touching the water.
- **6–8:** not a target band (see §2).
- **9–12:** Each roller pinches the tube closed, and the tube is always pinched somewhere, so water cannot run back. As a roller moves on, the tube behind it springs open; the space it makes is filled by water pushed up from the bowl by the air pressing on the bowl's surface. Each turn of the crank moves a set volume (millilitres per turn), so counting turns measures the water, and turning faster pumps faster but the same amount per turn.

Science note (judge M): the text says the reopening tube "makes room" that the air's push on the bowl fills; it never says the pump "sucks". The volume per turn depends on the tube's inside diameter and how fully the rollers pinch, so it is measured, not given (a 4 mm bore gives roughly 1.5–2.5 ml per turn). Pumping is limited by how well the tube springs back, so very soft or very hard tubes work poorly.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling can turn the crank and count turns aloud while the older child measures | threads the tube, adjusts the squeeze, measures ml per turn, tests height and speed |
| reading | — | reads alone |
| steps the child does | (sibling) turn and count | thread the tube round the track; snap the lid; prime from the bowl; turn 10 times into a 20 ml syringe barrel used as a measuring cylinder (plunger removed); repeat at slow and fast speed; pump up to a cup 30 cm higher |
| prediction form | — | sentence + reason: "Turning twice as fast will pump __ ml in 10 turns, because…" |
| why-it-works | — | Claim–Evidence–Reasoning from the table (turns · speed · ml) |

## 3. Pedagogical devices used
- **POE:** predict the effect of crank speed on ml per 10 turns; measure; explain (introduced MS-1).
- **CER (9–12):** from the child's own ml-per-turn table (introduced MC-1).
- **Productive failure:** with no shim behind the tube the rollers don't pinch it fully; the crank turns and almost no water moves. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "Where is the tube pinched right now?", "What stops the water running back?", "What would happen with only one roller?"
- **Guess-then-Go:** before the speed test.

## 4. Builds on
- **Branches from:** FL-1 (water arc entry: measure the same amount; air and water share space).
- **Prerequisites for an optional entry:** FL-1 done; the child can read a syringe's ml scale (recapped in one picture). FL-5 (the screw pump) is a natural partner: both are hand-turned pumps with "ml per turn", but this side-quest does not need it.
- **Skills supplied by the branch station:** fair, repeated measuring of a water amount; tidy water work.

## 5. Episode premise
A neighbour comes home from hospital with a drip stand on wheels, and its little pump clicks round without ever touching the liquid. In the Hum Room the children build a crank pump that squeezes a tube and find out what sets how much water it moves. Full premise: `content/FL+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** after priming, 10 turns deliver a steady amount (e.g. 18–22 ml for a 4 mm bore); 10 fast turns deliver about the same amount as 10 slow turns, only sooner. The pump lifts water 30 cm into a cup; the water stays still in the tube when cranking stops (no back-flow).
- **Designed expected failure (productive failure):** the first run has no shim strip behind the tube: the rollers only half-pinch it, water slips back, and 10 turns move almost nothing. Adding one or two shim strips fixes it.

| symptom | cause | recovery |
|---|---|---|
| Crank turns, little or no water moves | rollers do not pinch the tube fully | Slide one shim strip into the track behind the tube (adjustable feature); add a second if needed |
| Crank very stiff, tube flattens and stays flat | too much squeeze, or tube too hard | Remove a shim; try a softer tube; check rollers spin on their pins |
| Tube creeps through the pump and pops out | tube not held at the entry and exit clamps | Seat the tube in both clamp slots; one tape wrap at each clamp |
| Water spurts at the outlet | outlet end above a cup that is too small | Put the outlet tube in the big cup; pump slowly |
| ml per turn differs between runs | not primed (air in the tube) or counting part-turns | Prime until water comes out; count full turns from the start mark |

## 7. Time
- **Printing:** ≈ 2.8 h (estimate), 55 g.
- **Family session:** 9–12: 50 min.
- **Adult prep:** 15 min: remove parts, trim lips, assemble the rotor (rollers onto pins, the adult glues the pin heads so rollers are captive), cut tubing (60 cm), fill a bowl.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Pump body | U-shaped track (inner radius 40 mm) the tube lies against; entry and exit clamp slots; a slot for shim strips behind the tube; two mounting feet with tape tabs | 110 × 100 × 30 | PLA (load-bearing walls 2.0) | track slot fits tubing 5–8 mm outside (bought object: flexible tubing, outside diameter varies by brand); shim strips are the adjustable feature |
| Rotor | two plates (Ø 70) joined by a central hub; three roller pins between the plates; centre bore for the crank axle | Ø 70 × 26 | PLA | — |
| Rollers ×3 | Ø 14 × 10 mm sleeves that spin on the rotor pins; captive between the rotor plates once the adult glues the pin heads | Ø 14 × 10 | PLA | free-rotation bore +0.45 |
| Crank + axle | axle through the body and rotor, with a 60 mm crank arm and knob and a start mark | 80 × 20 × 70 | PLA | — |
| Lid | snap-on cover over the rotor (finger guard; only the crank sticks out) | Ø 100 × 10 | PLA | — |
| Shim strips ×3 | 0.6 mm and 1.0 mm strips that slide in behind the tube | 80 × 10 × 0.6/1.0 | PLA | — |

**Home kit:** flexible tubing ≈ 60 cm (soft, 4–6 mm bore); needle-free 20 ml syringe with the plunger removed (as a measuring cylinder); measuring jug; two bowls or cups (one 30 cm higher, on a box); tap water; 1 drop of food colouring (optional, to see the pockets); towel; tape; clock or phone timer; pencil and paper.

**Top-up:** none. (The source's gear motor, power supply, screw and grease are replaced by a hand crank and printed pins.)

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** tap water only (optional food colouring); nothing is drunk; no heat, chemicals, lasers, mirrors or balloons. Printing adult-only, ventilated room, children away from the running printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none; the source's motor and supply are removed.
- **Rule 20 (pressure):** the tube is open at both ends (inlet in a bowl, outlet in a cup); nothing is sealed or plugged; the printed body is the linkage that squeezes the tube, never a pressure container.
- **Rule 21 (small parts, tools, rotating parts):** the rollers (14 mm) are under 30 mm, so the adult fits them and glues the pin heads before the session; they are captive between the rotor plates, and the rotor is inside the lid. The child turns only the crank knob; the lid covers the roller pinch point. The adult cuts the tubing.
- **Water (F16):** work on a tray with a towel; adult supervises; empty bowls and tube into the sink after use.
- **Rule 22 (Grown-up check):** hazards: finger pinch at the rollers (covered by the lid), spills. Adult: prints, assembles and glues the rotor, cuts tubing, supervises water. Child: threads the tube, adjusts shims, cranks, measures, records. Younger children in the house: the rotor stays assembled; shim strips are 80 mm long. Clean-up: pump clean water through, empty, dry, store.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: osservare e sperimentare con liquidi e aria; Tecnologia: riconoscere e descrivere il funzionamento di semplici macchine; Matematica: misure di capacità (ml), rapporti (ml per giro).
- **NGSS:** planning and carrying out investigations; analysing data; using mathematics (rate per turn); constructing explanations (CER).

## 11. Licence provenance
- CAND-148 (seed): "Peristaltic Pump - Simple", https://www.printables.com/model/519627-peristaltic-pump-simple — licence not verified in the research (seed source); treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** Hand crank, captive rollers, lid and shim strips are original.
