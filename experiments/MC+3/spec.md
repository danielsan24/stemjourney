---
exp_id: MC+3
code: MC+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Screw That Turns a Wheel"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 45}
print_hours: 2.6
filament_grams: 52
source_candidates: [CAND-130]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+3 — The Screw That Turns a Wheel

## 1. Concept
A worm (a screw-shaped gear) pushes a wheel round by one tooth per turn, so it turns the wheel very slowly, and friction stops the wheel from driving the worm backwards, so a load stays put on its own.
- **6–8:** Not a target band. A younger sibling can turn the crank and count the clicks of the wheel's flag past the pointer while the 9–12 child records.
- **9–12:** A single-start worm advances the wheel by one tooth per crank turn, so a 20-tooth wheel needs 20 crank turns for one wheel turn (ratio 20 : 1). Its thread leans only about 7°, so when the wheel pushes back on it, the push is mostly pressing the thread against the worm and friction wins: the drive works one way only ("self-locking").

Science note (judge M): self-locking depends on the lead angle being small compared with the friction angle (for PLA on PLA roughly 15°–17°); it is a friction effect, not a "lock". A two-start worm (lead angle ≈ 14°) halves the ratio to 10 : 1 and is close to the limit, so it may hold or may creep: the booklet says "test it" rather than promising a result.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band; a younger sibling turns the crank and counts flag passes aloud | builds the gearbox, predicts and counts crank turns per wheel turn, tests whether a hanging pot can turn the worm, swaps to the two-start worm |
| reading | read-aloud by the adult (sibling part only) | reads alone |
| steps the child does | turn the crank slowly; say "one!" each time the flag passes the pointer | 1 snap the worm bearings onto the base; 2 drop the worm shaft in and clip the caps; 3 wheel on its pin; 4 flag on the wheel at the pointer; 5 count crank turns for one wheel turn; 6 hang the pot, let go of the crank; 7 try to turn the wheel by hand; 8 swap to the two-start worm and repeat 5–7 |
| prediction form | (sibling) pick: "the wheel goes fast / slow" | sentence + reason: "One wheel turn will need __ crank turns, because…" and "The pot will / will not unwind the worm, because…" |
| why-it-works | (sibling) picture: one crank turn = one tooth | Claim–Evidence–Reasoning using the counts and the hold test |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (turn count; will it hold), Try It, Why It Works. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** most children predict "the worm is like a small gear, so about 2 or 3 turns", or that the pot will spin the crank backwards; both are wrong, and the hold test surprises. With the two-start worm, the child's confident "it will hold" may fail when the pot creeps.
- **Dialogic prompts:** "How many teeth moved for one crank turn?", "Why can't the wheel push the screw?", "Where have you seen a knob that doesn't slip back?"
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** steps pictured up to the hold test; the two-start test is open ("find out whether it still holds").

## 4. Builds on
- **Earlier episodes:** MC-1: module-2 gears, the 8 mm axle pin, counting turns with a paper flag and start marks, and the gear ratio (teeth ÷ teeth). MC+1 (if done) gives a second way to hold a load, the ratchet; not required.
- **Prerequisites for an optional entry:** MC-1 done, with one axle pin at hand; the child can work out a ratio from two tooth counts. Recap in the booklet: "In Gear Teeth Count, 45 teeth ÷ 15 teeth = 3 turns. A worm has just one tooth that goes round and round."

## 5. Episode premise
The old guitar in the corner of the Hum Room has knobs that wind the strings tight, and the strings never slip loose by themselves. Inside each knob is a screw biting a little wheel. The children print a big one to find out why it turns so slowly and why it won't unwind. Full premise: `content/MC+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** 20 crank turns for one wheel turn with the single-start worm. A 200 g pot hanging on the wheel's string drum does not turn the worm when the crank is let go, and the wheel cannot be turned by hand. With the two-start worm, 10 crank turns per wheel turn; the pot may hold or creep slowly.
- **Designed expected failure (productive failure):** the prediction "2–3 turns" or "it will unwind" fails; for the two-start worm, "it will hold" may fail. Each is recorded, not rubbed out.

| symptom | cause | recovery |
|---|---|---|
| Worm turns but the wheel does not move | worm sitting too far from the wheel | turn the bearing caps' eccentric wedges to push the worm 0.5 mm closer (adjustable feature) |
| Crank very stiff or squeaks | mesh too tight or bearing lip | turn the wedges back; adult trims the bearing first-layer lip; one drop of cooking oil on each bearing (adult) |
| Count is 19 or 21 | flag not lined up at the start | start and stop with the flag at the pointer; count aloud; repeat |
| Pot pulls the worm shaft out of the bearings | caps not clipped | clip both caps until they click |
| Two-start worm result changes between tries | it is close to the friction limit: a tap or a drop of oil changes it | record each try; that is the finding ("close to the limit") |

## 7. Time
- **Printing:** ≈ 2.6 h (estimate).
- **Family session:** 9–12: 45 min (≤ 60). Younger sibling joining: ≤ 20 min of the session.
- **Adult prep:** 10 min: trim lips, check the wheel turns freely on its pin, tie a 40 cm string to the wheel's drum and to a yoghurt pot with 200 ml of water (lidded with cling film).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Base | lattice plate with two worm-bearing sockets, the wheel pin hole at a 28 mm centre distance, a pointer, four feet; stands at the table edge so the pot hangs below | 120 × 80 × 8 | PLA (load-bearing ≥ 1.6) | pin S/M/L as MC-1 |
| Worm bearings ×2 with snap caps | U-blocks holding the worm shaft; each cap has an eccentric wedge that shifts the worm ±0.5 mm (adjustable feature) | 35 × 30 × 30 each | PLA | — |
| Single-start worm with shaft and crank | module 2 (axial pitch 6.28 mm), pitch Ø 16, 40 mm thread on a Ø 8 shaft, 50 mm crank arm with a 4.5 mm knob hole; printed standing on end, thread flanks 20° (no overhang > 45°) | 110 × 50 × 16 | PLA | shaft Ø 8.0 in a 8.45 bearing (free fit) |
| Two-start worm with shaft and crank | the same with two threads (lead 12.6 mm) | 110 × 50 × 16 | PLA | as above |
| Worm wheel | 20 teeth, module 2, pitch Ø 40, teeth helical at 7° to match the worm (printed flat, twisted extrusion, no supports); Ø 20 string drum with an anchor hole; flag slot; bore 8.45 on the MC-1 pin | Ø 44 × 16 | PLA | — |
| Pot hook | S-hook ≥ 40 mm | 45 × 30 × 5 | PLA | — |

Reused: one MC-1 axle pin and the crank knob.

**Home kit:** yoghurt pot ×1 with 200 ml tap water and cling film over the top; string 40 cm; tape; paper flag; pencil and paper; towel; optional: 1 drop of cooking oil (adult).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards; tap water and an optional drop of cooking oil (adult applies it; nothing is eaten). Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none; the pot is open (cling film only stops splashes).
- **Rule 21 (small parts, tools, rotating parts):** all parts ≥ 35 mm (smallest: crank knob 35 mm, bearings 35 mm). Pinch point at the worm/wheel mesh: the mesh sits between the two bearing blocks, and the child turns only by the knob at the end of the 50 mm crank. The pot (≤ 200 g, ≤ 30 cm drop) hangs over a towel, never over feet; nobody puts a hand under it. No tools for the child.
- **Water (F16):** 200 ml in a covered pot over a towel; the adult fills and empties it.
- **Rule 22 (Grown-up check):** hazards: finger pinch at the mesh, a light falling pot, small-part caution for under-3s (pin and knob in the lidded box). Adult: prepares the pot, applies oil if needed, checks caps click. Child (9–12): builds, counts, tests; younger sibling only turns the knob with the adult beside them. Clean-up: empty the pot, wipe any oil, store the gearbox.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Tecnologia: meccanismi di trasmissione del moto; Scienze: attrito; Matematica: rapporti (20 : 1, 10 : 1).
- **NGSS:** planning and carrying out investigations (hold test, worm swap as one changed variable); using mathematics; constructing explanations from evidence (CER); 3-5-ETS1-3.

## 11. Licence provenance
- CAND-130 (seed SEED-130): "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1 — licence not verified (seed source); treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The worm, wheel, bearings and wedges are generated by our own parametric code on the MC-1 module-2 standard.
