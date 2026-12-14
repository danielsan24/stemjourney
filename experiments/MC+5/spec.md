---
exp_id: MC+5
code: MC+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Floating Tower"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.4
filament_grams: 54
source_candidates: [CAND-144]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+5 — The Floating Tower

## 1. Concept
In a tensegrity structure the stiff parts are only pushed (compression) and the strings are only pulled (tension); a middle string holds the top up and three outer strings stop it tipping, so the top seems to float with nothing solid underneath.
- **6–8:** The middle string is pulling the top part up, and the three outside strings pull it down at the edges so it can't fall over; when every string is tight, the tower stands.
- **9–12:** The top frame's hook hangs from the bottom frame's hook by the middle string (tension upwards); the three outer strings pull the top frame's corners down towards the base corners (tension downwards); the frames themselves are pushed and bent (compression). The forces balance only when all strings are taut, so a slack string tells you which part of the balance is missing; loading the top makes the middle string tighter (it twangs higher).

Science note (judge M): nothing "floats" by magic or air; it is a balance of pulls through strings and pushes through the frames. The printed frames also bend a little (they are not perfectly rigid), which is honest to say and explains small sags under load.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | ties (or the adult ties) the middle string, sees the top flop over, then helps wedge the three outer strings with the tapered pins until it stands | builds the whole tower, adjusts string lengths with the pins until it stands level, does the pluck test and a load test with MS-1 snail blocks |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 stand the base frame up; 2 hook the middle string loop on both hooks (pre-tied by the adult); 3 let go: what happens?; 4 thread one outer string through a corner and push a pin in; 5 do the other two; 6 let go again | as 6–8, plus: level the top using the pins (pull a string through 1 cm, re-pin); pluck each string and say which is tight; add snail blocks one at a time on the top tray and record the sag (mm) and the middle string's sound |
| prediction form | pick a picture: "with only the middle string, the top: stands / falls over / hangs down" | sentence + reason: "With 5 snail blocks on top, the middle string will be tighter / looser, because…" |
| why-it-works | contrast picture: one string (falls) vs four strings (stands), arrows showing pulls + ≤ 2 sentences | Claim–Evidence–Reasoning using the pluck and load table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (stand or fall; tighter or looser), Try It, Why It Works. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** with only the middle string the top always topples sideways; most children predict it "hangs" or "stands". The fix (outer strings) is the concept.
- **Dialogic prompts:** "Which strings are pulling? Which parts are pushing?", "Pluck it: what does a tight string sound like?", "What would happen if we cut one outer string?"
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** pictured steps; the levelling is open ("find a way to make the top level").

## 4. Builds on
- **Earlier episodes:** MC-1: fitting printed parts by hand and pushing pins into holes; Arc 1's "things we make can lift and push for us". MS-1: the snail blocks as equal load units (9–12 load test) and fair counting. No gear is used.
- **Prerequisites for an optional entry:** MC-1 done (and MS-1, if the family did it); the ten MS-1 snail blocks at hand for the 9–12 load test (a 6–8 family can skip the load test). Recap in the booklet: "Use your snail blocks from the balance week as equal weights." No snail blocks (MS-1 not printed)? Use 5 identical toy bricks, each at least 30 mm, as the equal loads.

## 5. Episode premise
On Spindle Street's corner, a new sculpture seems to hang in the air: its top block sits above its bottom block with only thin wires between them. Teo is sure there is a hidden glass rod. The children print a small one to find out what holds it up. Full premise: `content/MC+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with only the middle string the top topples sideways. With the three outer strings pinned taut, the top stands about 40 mm above the base hook with clear air between the frames. Plucking: all four strings twang; a slack one thuds. Loading 1→5 snail blocks: the top sags 1–3 mm and the middle string twangs higher (tighter).
- **Designed expected failure (productive failure):** the middle-string-only test topples, every time.

| symptom | cause | recovery |
|---|---|---|
| Top leans to one side | one outer string longer than the others | pull that string 5–10 mm through its corner hole and re-push the tapered pin (adjustable feature) |
| Top sits on the base hook (hooks touch) | middle string too short or slipped | adult re-ties the middle loop to the marked length (the base frame has a 120 mm gauge mark) |
| String slips out under load | pin not pushed fully; string too thin | push the pin until flush; double the string through the hole |
| The whole tower falls over when loaded | load put on one edge | put the snail blocks in the centre tray only; stop at 5 blocks |
| Frames crack at a corner | pin pushed in with too much force, or a weak print | adult reprints with 3 walls; push pins by hand only |

## 7. Time
- **Printing:** ≈ 2.4 h (estimate).
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: trim lips; cut four strings 40 cm; tie the middle string into a loop to the 120 mm gauge mark (6–8: the adult also threads the first outer string with the child).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Base frame | triangular plate (sides 140 mm) with three corner holes, an upright arm reaching up and over to a top hook; a 120 mm string gauge mark | 140 × 125 × 110 | PLA (load-bearing walls ≥ 2.0) | — |
| Top frame | the same shape mirrored (arm reaching down to a hook), with a centre tray for snail blocks | 140 × 125 × 110 | PLA | — |
| Tapered string pins ×6 (3 + 3 spares) | pushed into a corner hole beside the string, wedging it; pulling the pin out frees the string for adjusting (adjustable feature) | 35 × Ø 8 → Ø 5 | PLA | corner holes S/M/L 6.2 / 6.5 / 6.8 mm for the family's string thickness |

The frames print flat in two halves each that slide-lock together with a dovetail (each half ≤ 140 × 125 mm, no supports; the arm's overhangs are 45° chamfers).

**Home kit:** strong string or thick thread 4 × 40 cm; scissors (adult; 9–12 child-safe scissors with the adult present); ruler; pencil and paper; MS-1 snail blocks ×5, or 5 identical toy bricks ≥ 30 mm (9–12).

**Top-up:** none. (The source uses fishing line; household string replaces it.)

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards. Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **Water:** none.
- **Rule 21 (small parts, tools):** smallest parts are the tapered pins, 35 mm long (≥ 30 mm); the snail blocks are 30 mm. The adult cuts the string (9–12 may use child-safe scissors with the adult present). The tower is ≤ 25 cm tall and light; it stands on the table, not near the edge. Strings are never put round a neck or finger tightly.
- **Rule 22 (Grown-up check):** hazards: string (no loops round necks), pins and blocks are small-part cautions for under-3s (keep them in the lidded box). Adult: cuts and ties strings, checks for cracks. Child: assembles, pins, levels, plucks, loads. Clean-up: unpin, roll the strings, store frames and pins in the box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Tecnologia: strutture, materiali e loro proprietà (trazione e compressione); Scienze: forze ed equilibrio.
- **NGSS:** developing and using models (a model of the street sculpture); planning and carrying out investigations (load test, one change at a time); constructing explanations (CER); 3-5-ETS1-1 (define the problem: a top that stands level).

## 11. Licence provenance
- CAND-144 (seed SEED-144): "Triangle Tensegrity", https://www.printables.com/model/380369-triangle-tensegrity — licence not verified (seed source); treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The hooked-arm tensegrity is a well-known generic form; the frames, dovetail split, gauge mark and tapered pins are original.
