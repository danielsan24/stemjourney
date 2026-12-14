---
exp_id: MA+3
code: MA+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Soap Film Shortcuts"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.8
filament_grams: 50
source_candidates: [CAND-308]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+3 — Soap Film Shortcuts

## 1. Concept
A soap film pulls itself as small as it can, so on a wire frame it finds the smallest surface, and between pins it finds the shortest set of paths joining them, meeting in threes at equal angles of 120°.
- **6–8:** The soap skin is stretchy and always pulls itself tight and small; inside a frame the skins meet in the middle, and between three pins they make a "Y" road that is shorter than going round the outside.
- **9–12:** Surface tension makes a film's energy proportional to its area, so it settles in the smallest area the frame allows. Where films meet, they meet three at a time at 120° (Plateau's rules). Between two plates with three or four pins, the films draw the shortest network joining the pins, which can need extra meeting points (Steiner points) that are not pins.

Science note (judge M): the film finds a *local* shortest network: for four pins it may settle in one of two different networks, both with 120° junctions, and one can be a little longer than the other. That is a real result, not a mistake, and the 9–12 measurement compares them. Soap films are not "skins of air"; they are thin layers of water held by the soap.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | dips the frames, looks, blows gently through a straw to pop a film and dips again, says what shape appears; dips the 3-pin board and traces the "road" with a finger on the plate's dry edge | dips all frames and the 3- and 4-pin boards, measures the junction angles with the printed 120° gauge, measures the network length with string and compares with the "round the outside" path |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 dip the triangle-prism frame, lift slowly; 2 look: where do the skins go?; 3 dip the cube; 4 dip the 3-pin board; 5 draw the road on the paper outline under the clear-gap plate | as 6–8, plus: hold the gauge at each junction (do the films meet at 120°?); lay string along the films' path on the drawing and measure; compare with the string round two sides of the triangle; for 4 pins dip three times and draw each network |
| prediction form | pick a picture: inside the frame the skin will "cover the outside like a box / fill it solid / meet in the middle" | sentence + reason: "For three pins, the films will make a __ shape that is shorter / longer than two sides of the triangle, because…" |
| why-it-works | contrast picture: a stretched rubber band (pulls small) beside the film + ≤ 2 sentences | Claim–Evidence–Reasoning using the angle checks and string lengths |

## 3. Pedagogical devices used
- **POE:** Prediction Moment, Try It (dip and look), Why It Works. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** the first dip with plain dish-soap water often gives films that pop in seconds; children then add sugar and let the mix stand (the recovery). For the 4-pin board most predict an "X" through the middle; the films never make an X (four films can't meet at a point stably).
- **Dialogic prompts:** "What is the film trying to do?", "Where do three films meet?", "Is the Y road shorter than walking round two sides?"
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** frames pictured; the 4-pin board is open ("dip three times: does it always choose the same road?").

## 4. Builds on
- **Earlier episodes:** MA-1: shapes with a special geometric property found by testing (constant width); estimating then measuring. MS-1: estimate then measure.
- **Prerequisites for an optional entry:** MA-1 done; the habit of testing a shape claim by measuring. Recap in the booklet: "Remember checking the rollers in the width gate? Today the soap checks the shortest road for you."

## 5. Episode premise
The council wants to join three new courtyard benches with the shortest possible paths, and Mira's measuring tape keeps giving different answers. Ines puts out a bowl of soapy water and a box of printed frames: "Ask the soap." Full premise: `content/MA+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the triangular-prism frame grows three films meeting along a central line; the cube grows films that meet at a small flat square in the middle; films still meet three at a time at 120°, and where four of those meeting lines join they make an angle of about 109° (a 9–12 extra). Three pins in an equilateral triangle (side 60 mm): a "Y" whose three arms meet at 120°, total length ≈ 104 mm versus 120 mm for two sides. Four pins in a 60 mm square: two Y-junctions joined by a short bridge (an "H on its side"), ≈ 164 mm versus 180 mm for three sides; never an X.
- **Designed expected failure (productive failure):** films pop fast in a weak mix; the "X" prediction for four pins fails.

| symptom | cause | recovery |
|---|---|---|
| Films pop in a second or two | too little soap; fresh mix | 1 part dish soap to 10 parts water plus 1 teaspoon sugar per 100 ml; stir gently, let stand 10 min (adult mixes) |
| No film forms on the frame | frame lifted too fast or too dry | dip fully, wait 2 s, lift slowly and level |
| Films break when pins touch | dry pins | dip the whole board; wet fingers before touching |
| Pin board films hard to see | light from behind | look from above against the dark plate with the phone torch shining across from the side (never into eyes) |
| 4-pin network differs between dips | two possible shortest networks | that is a finding: draw both and measure both |

## 7. Time
- **Printing:** ≈ 2.8 h (estimate).
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 50 min (≤ 60).
- **Adult prep:** 15 min: mix the soap solution in a wide bowl or deep tray (≈ 1 litre water, 100 ml dish soap, 10 teaspoons sugar), let it stand; towels; paper outlines of the pin boards.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Triangular-prism frame | edge frame (2.4 mm round-section edges, triangle side 60, height 60) with a 60 mm handle | 75 × 70 × 120 | PLA | — |
| Cube frame | edge frame, 60 mm cube, handle | 70 × 70 × 130 | PLA | — |
| Tetrahedron frame | edge frame, 70 mm edges, handle; printed as a flat triangle plus three clip-in upper edges (each printed flat) so nothing overhangs | 75 × 70 × 120 | PLA | — |
| 3-pin board | two 100 × 100 plates held 25 mm apart by three Ø 6 pins at the corners of a 60 mm triangle; the top plate is an open ring frame so films are visible from above; dark bottom plate with a printed 120° mark | 100 × 100 × 30 | PLA (dark) | — |
| 4-pin board | the same with four pins on a 60 mm square | 100 × 100 × 30 | PLA (dark) | — |
| 120° gauge | a flat Y-shaped gauge with 120° arms and a 90° check corner | 60 × 50 × 2 | PLA | — |

**Home kit:** dish soap 100 ml; tap water ≈ 1 litre; sugar 10 teaspoons; a wide bowl or deep baking tray; drinking straw ×1 per child (own straw, to blow gently and pop films); string 50 cm; ruler; paper and pencil; towel; phone torch (side light).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** kitchen ingredients only: plain washing-up liquid (dish soap) 100 ml, tap water ≈ 1 litre, white sugar ≈ 40 g; never mixed with any cleaning product; nothing is drunk; the soapy sugar water is poured away after. Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **No balloons.**
- **Mouth (F18):** no printed part touches the mouth. The child blows only through their own drinking straw, held above the film, never sucking; straws are not shared.
- **Eyes:** soap stings: hold frames below face height; if soap gets in an eye, rinse with plenty of clean tap water. The phone torch shines across the board, never towards anyone's eyes.
- **Rule 21 (small parts, tools):** all printed parts ≥ 50 mm (gauge 60 mm). No tools.
- **Water (F16):** the adult mixes and supervises the bowl; a towel under the bowl; spills on the floor are slippery and are wiped at once; the bowl is emptied straight after the session.
- **Rule 22 (Grown-up check):** hazards: soap in eyes, slippery spills, water near young children. Adult: mixes, supervises the bowl, wipes spills, empties the bowl. Child: dips, looks, measures, draws. Clean-up: rinse frames and boards under the tap, dry, store; pour the solution down the sink.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica: spazio e figure, angoli (120°), percorsi più brevi, misure di lunghezza; Scienze: proprietà dei liquidi (tensione superficiale, 9–12).
- **NGSS:** developing and using models (soap as a model for shortest paths); analysing and interpreting data (comparing network lengths); using mathematics (angles, lengths); constructing explanations (CER).

## 11. Licence provenance
- CAND-308: "Soap films on frames", https://www.arvindguptatoys.com/toys/soapfilm.html — licence not stated on the fetched page; treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** Plateau's rules and Steiner networks are classical science; the frames, pin boards and gauge are original.
