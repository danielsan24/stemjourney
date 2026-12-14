---
exp_id: OP+4
code: OP+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Big Is the Pinhole Picture?"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 50}
print_hours: 1.4
filament_grams: 39
mass_model: corrected
source_candidates: [CAND-462]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# OP+4 — How Big Is the Pinhole Picture?

## 1. Concept
In a pinhole camera the picture of an object gets smaller in proportion as the object moves farther away, because the straight light paths from its top and bottom cross at the hole.
- **6–8:** When the glowing arrow is close, its upside-down picture is big; when it is far away, the picture shrinks. The picture stays sharp at every distance, with no focusing.
- **9–12:** Similar triangles: image height ÷ arrow height = screen distance ÷ arrow distance. At a fixed screen distance, doubling the arrow distance halves the image height, so image height × arrow distance stays about the same in the table.

How this differs from Core OP-1: OP-1 changes the **hole** (1/2/4 mm, triangle) and looks at a window. Here the hole and the screen distance stay fixed and the child changes **only the object distance**, against a target of known height, and measures the picture. It is the year's first fair-test-with-a-table in light.

Science note (judge M): no lens and no "focusing". A pinhole picture is about equally sharp at every distance, so a child who expects to "focus" is corrected by the evidence. The picture is turned round half a turn (upside down *and* left–right swapped); it is not a mirror image. The ratio rule holds for the image on the screen; the dimness at large distances is because less light from the target reaches the hole, not because the picture is "further away inside".

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts the viewer on its cradle, sets the arrow at "near" and "far" knots, says what the picture does | sets four distances with the knotted string, reads image height on the grid screen, fills a table, checks the product |
| reading | read-aloud by the adult | reads alone |
| steps the child does | swap in the grid screen; set viewer on cradle; adult switches on the lantern; look at near knot, then far knot; point to the bigger picture | the same, plus: measure the four knot distances with the ruler, record image height in grid squares (5 mm each), compute height × distance, try the "F" mask |
| prediction form | pick a picture: far arrow gives a bigger, same, or smaller picture | sentence + reason: "At twice the distance the picture will be __ mm tall, because…" |
| why-it-works | contrast picture: two arrows, near and far, with straight lines crossing at the hole + ≤ 2 sentences | Claim–Evidence–Reasoning using the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (size at far distance), Try It (grid reading), Why It Works. First met in MS-1.
- **CER (9–12):** first introduced in MC-1; here the evidence is a 4-row table.
- **Productive failure:** most children expect to "focus" (turn or slide something) when the arrow is far away, or expect the picture to stay the same size "because it's the same arrow". The grid shows otherwise.
- **Dialogic prompts:** "What changed, and what did we keep the same?", "Where do the lines from the arrow's top and bottom cross?", "What would happen at four times as far?"
- **Guess-then-Go** (Teo's handshake, named in Arc 2); **Best Wrong Guesses** (Mira's page, Arc 3).
- **Guided discovery:** steps fully pictured for set-up; the distance plan is partly open for 9–12 ("choose four distances between 20 and 80 cm").

## 4. Builds on
- **Branches from:** OP-1 (Upside-down Window). It supplies the light-tight viewer (outer tube, inner tube with screen frame, eye hood, 2 mm hole plate) and the idea that light travels in straight lines through the hole.
- **Earlier skills:** MS-1 estimate then measure; ruler reading.
- **Prerequisites for an optional entry:** the family has done OP-1 and still has its viewer and the 2 mm hole plate. Nothing else. A family that lost the viewer can reprint it from OP-1 (≈ 2 h extra, over this episode's cap: do it in a separate week).

## 5. Episode premise
The stairwell's lift has a glowing arrow sign. Teo sees it in his pinhole viewer from the top landing and from right next to it, and the two pictures are different sizes. The children build a glowing-arrow lantern to find out how the picture's size depends on how far away the arrow is. Full premise: `content/OP+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the 2 mm hole and the screen at 100 mm, the 60 mm arrow gives an image ≈ 30 mm tall at 20 cm, ≈ 15 mm at 40 cm, ≈ 10 mm at 60 cm, ≈ 7.5 mm at 80 cm (6, 3, 2, 1.5 grid squares). Height × distance ≈ 600 (mm × cm) in each row. The picture stays about equally sharp; it gets dimmer far away.
- **Designed expected failure (productive failure):** at the far knot the 6–8 child (and Pia) look for a way to "focus" the picture; there is none, and the picture is already sharp, only small. The 9–12 child usually predicts a smaller change ("a bit smaller") and finds it halves.

| symptom | cause | recovery |
|---|---|---|
| No picture at the far knots | room too bright; eye hood not sealed | darken the room, drape the dark cloth over head and viewer; wait 30 s for the eyes to adjust |
| Picture is a blob, no arrow shape | the 4 mm or foil plate was left in | swap to the 2 mm plate (two raised dots) |
| Picture drifts off the screen | viewer not at the arrow's height or not pointing at it | use the cradle (centre height = lantern window centre, 40 mm); line the cradle's sight notch with the lantern's arrow |
| Readings jump around | screen distance changed between readings | lock the inner tube at the 100 mm mark with the tape tab (adjustable feature) and check it before each row |
| Lantern glows round its edges, or the phone leans | card hood gaps; phone thinner than the clip slots | tape the hood edges to the frame and rails; fold a card shim into the clip slots behind the phone (adjustable feature) |

## 7. Time
- **Printing:** ≈ 1.4 h, 39 g on the corrected mass model (Q-009), two plates. The pre-Q-009 plan (58 g, 3.2 h) re-estimates to 72.5 g, 3.9 h; re-planned in the shrink pass (§8): an open lantern frame under a card hood, a low cradle, card-tape knot flags. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - lantern frame: 80 × 80 front frame of 8 × 4 bars (64 × 64 window, mask grooves), two 70 mm floor rails, two phone clips 22 × 8 × 20 with 13 mm slots; volume ≈ 16.6 cm³, area ≈ 138 cm² → shell ≈ 11.7 cm³ → 15.7 g, 0.44 h
  - viewer cradle: two windowed saddles 58 × 6 × 15 with 6 mm cheeks, a 100 × 10 × 2 spine, sight notch and string hook; volume ≈ 9.3 cm³ → 10.2 g, 0.28 h
  - arrow mask and F mask: 70 × 70 × 1.2 with the cut-out → 6.1 g + 5.7 g, 0.33 h
  - grid screen: 44 × 44 × 0.6 with raised lines → 1.6 g, 0.05 h
  - plate overhead (2 plates) 0.3 h. Total 39.3 g, 1.40 h (rounded to 39 g, 1.4 h); walls ≥ 1.6 mm on the frame bars, rails, clips and saddles, 1.2 mm masks (non-structural).
- **Family session:** 6–8: 35 min (≤ 45); 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: cut 1 m of string, tie knots at 20, 40, 60 and 80 cm from the hook end and wrap a numbered tape flag (1–4) at each (9–12 measure and tie them in-session); cut a 75 × 260 mm card strip for the lantern hood; check the phone stands in the clips; find a dim room.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Lantern frame | open front frame (64 × 64 window, centre 40 mm above the table) with grooves for the mask and a paper diffuser taped behind; two floor rails run back to two phone clips. The phone stands **upside down** in the clips, back to the frame, so its torch sits low (10–25 mm up) and shines **into** the lantern through the diffuser, never out at anyone; a card hood over the top and sides closes it | 80 × 86 × 80 | PLA, dark (walls ≥ 1.6) | phone 7–12 mm thick, any width; card shim in the clip slots (adjustable) |
| Arrow mask | 70 × 70 plate with a 60 mm arrow cut-out; a 9–12 second mask with a 60 mm "F" | 70 × 70 × 1.2 each | PLA, dark | — |
| Viewer cradle | two low saddles on a spine that hold the OP-1 outer tube level at 40 mm centre height, with a sight notch and a string hook | 100 × 58 × 21 | PLA | saddle fits the 50 × 50 tube; tape shim |
| Grid screen | translucent white panel that replaces OP-1's paper screen in the same snap frame; raised lines every 5 mm, centre line bold | 44 × 44 × 0.6 | white PLA | — |

All parts print without supports: masks, grid and cradle flat; the lantern frame as an L (rails on the bed, frame rising, its 64 mm top bar bridged). Two plates (the white grid screen on its own short plate with the cradle).

Episode total: **≈ 39 g, ≈ 1.4 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 72.5 g, 3.9 h → 39 g, 1.4 h. Tried and kept: the closed 110 × 90 × 70 lantern box (≈ 1.8 h) becomes an open front frame with floor rails and phone clips, closed by a card hood; the cradle drops the tube centre from 60 to 40 mm, so it is two low saddles instead of a 70 mm tower (the lantern window drops to match); masks shrink to 70 × 70 (the 60 mm arrow and F, and so every image size in §6, are unchanged); the four printed knot tags become numbered tape flags. Design fix found on the way: an upright phone puts its torch about 130 mm up, above the old 60 mm window and the 110 mm box, so it would have shone out over the top; the phone now stands upside down with the torch low, behind the diffuser. Tried and rejected: card masks (a hand-cut arrow is not a clean 60 mm, and the table depends on it). Under the design target.

**Home kit:** the OP-1 viewer with the 2 mm hole plate; smartphone with torch ×1; white printer paper ×1 (diffuser); string 1.2 m with four numbered tape flags; card strip 75 × 260 mm (lantern hood); ruler ×1; dark cloth (towel or coat) ×1; pencil and paper (table, 9–12); tape.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. The phone torch shines into the lantern (card hood closed round it) through a paper diffuser; the child looks only at the screen inside the viewer, never into the torch. Printing adult-only, ventilated room, children away.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none added (the phone's own battery is a household device, not part of the build). **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools):** smallest part is the grid screen (44 mm); all ≥ 30 mm; the knot flags are tape. The adult cuts the string. Dim room: clear the floor of trip hazards first; the string lies on the floor, never round necks.
- **Water (F16):** none.
- **Rule 22 (Grown-up check):** hazards: bright torch (enclosed), trips in a dim room. Adult: sets up the lantern, switches the torch on and off, clears the floor. Child: sets the viewer, moves the lantern to each knot, reads and records. Younger children in the house: store the tags with the viewer. Clean-up: torch off, string coiled, parts boxed with the OP-1 viewer.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: propagazione rettilinea della luce; osservare, misurare e registrare; Matematica: proporzionalità e similitudine, tabelle (9–12).
- **NGSS:** planning and carrying out investigations (one variable changed); analysing and interpreting data (table, product); using mathematics (proportion); constructing explanations (CER).

## 11. Licence provenance
- CAND-462: TeachEngineering "pinhole camera" activity (© 2007 Regents of the University of Colorado), https://www.teachengineering.org/activities/cub_soundandlight_lesson8_activity1; Home Science Tools article (©), https://learning-center.homesciencetools.com/article/how-to-make-a-pinhole-camera-science-project/. Neither licence is in the allowed list.
- **Redesign from concept: no geometry, text or images copied.** The lantern frame, masks, cradle and grid screen are original; the viewer is the project's own OP-1 design.
