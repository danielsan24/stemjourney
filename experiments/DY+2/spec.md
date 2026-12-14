---
exp_id: DY+2
code: DY+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Counterweight Thrower"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 60}
print_hours: 1.7
filament_grams: 55
mass_model: corrected
source_candidates: [CAND-186]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# DY+2 — The Counterweight Thrower

## 1. Concept
A heavy weight falling a short way can swing a long, light arm very fast, so stored energy of height becomes the motion of a thrown ball; more falling weight gives a longer throw, but each extra coin adds less.
- **6–8:** not a 6–8 episode (fine sling adjustment, a fast swinging arm). A younger sibling can be the "landing spotter" behind the launch line and draw where each ball lands. The one true sentence for them: "A heavy weight falling down makes the long arm whip up."
- **9–12:** the counterweight drops a little on the short end of the arm; the long end moves much farther in the same time, so it moves much faster (a lever used for speed). Energy stored by lifting the weight becomes motion. Doubling the counterweight increases range, but less than double, because the arm, sling and friction take a share and the ball's release angle also matters.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: landing spotter behind the line, draws landings | assembles the frame and arm; loads 2, 4, 6, 8 coins; launches 3 times each; measures; then tunes the release-pin angle |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) spot and draw | 4 loads × 3 throws → range table and chart → pin-angle tuning (3 settings) |
| prediction form | (sibling) pick a picture: heavier weight throws farther or not | sentence + reason + guessed range for 8 coins: "Twice the coins will throw __ because…" |
| why-it-works | (sibling) contrast picture: small weight short arc, big weight long arc | Claim–Evidence–Reasoning from their chart |

## 3. Pedagogical devices used
- **POE:** predict the 8-coin range → test → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the coin-range chart.
- **Productive failure:** Pia's first build has the sling release pin bent far back "for extra fling"; the ball lets go too late and slams straight into the floor in front of the thrower. Recovery: move the pin to the middle hole; then tune it as the Try This Too (introduced MS-1).
- **Dialogic prompts:** "How far did the weight fall? How far did the ball end of the arm travel?", "Why didn't doubling the coins double the throw?"
- **Guided-discovery fading:** frame build pictured; the load series and pin tuning are planned by the child.

## 4. Builds on
- **Earlier episodes:** DY-1 (launch lane, "clear" call, angle and distance, three tries and the middle value); MS-1 (balance and lever: a beam on a pivot).
- **Prerequisites for an optional entry:** DY-1 done (launch-lane routine and fair test); MS-1 (the balance beam on a pivot). Recapped in one box.

## 5. Episode premise
The children see a picture of an old castle thrower in Ines's library book: no rubber band, no spring, only a heavy box falling. Pia doubts a weight can throw anything far. They build a tabletop counterweight thrower with a coin box and a string sling. Side-quest off Straw Rocket Range. Full premise: `content/DY+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with a 2 g paper ball, ranges of roughly 0.5 m (2 coins) up to 2–3 m (8 coins); the range rises with each load, but by smaller steps. The middle pin angle throws farthest; a pin bent back releases late (ball hits the floor in front); a pin bent forward releases early (ball goes nearly straight up).
- **Designed expected failure (productive failure):** pin bent back → late release → ball thrown into the floor.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| ball flies backwards or straight up | early release: pin bent forward | move the release pin one hole back |
| ball hits the floor in front | late release: pin bent back | move the release pin one hole forward |
| arm barely swings | pivot tight; counterweight too light for the arm | check the skewer pivot turns freely in both towers (tape shim removed); add 2 coins |
| sling tangles round the arm | sling string too long | shorten to the moulded mark on the arm (≈ 80 % of arm length) |
| frame walks forward after each throw | frame light; table slippery | tape both foot bars to the table (two strips each); check the tie skewer is through both feet |

## 7. Time
- **Printing:** ≈ 1.7 h, 55 g on the corrected mass model (Q-009), 1 plate. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - A-frame towers (×2): printed flat, 4 mm thick: two 155 × 6 mm legs, a 120 × 8 mm foot bar with a tie-skewer hole, a 60 × 6 mm brace, a 26 × 20 × 6 pivot head; volume ≈ 15.8 cm³, area ≈ 121 cm² each → 14.1 g each, 28.2 g, 0.79 h
  - trigger latch moulded on the left tower (flexure and catch): ≈ 1.4 cm³ → 1.4 g, 0.04 h
  - arm (×1): 160 × 15 × 5 windowed, pivot boss, tip block with 3 angled release-pin holes, counterweight hook; volume ≈ 12.4 cm³, area ≈ 86 cm² → 10.3 g, 0.29 h
  - counterweight box (×1): Ø 40 × 35, 1.6 mm wall, snap lid, hanger; volume ≈ 12.0 cm³ → 14.9 g, 0.42 h
  - plate overhead 0.15 h. Total 54.8 g, 1.69 h (rounded to 55 g, 1.7 h); walls ≥ 1.6 mm on towers, arm, hook and box.
- **Family session:** 9–12: 60 min (build 20, coin series 25, pin tuning and chart 15).
- **Adult prep:** 10 min: cut two skewers to 110 mm (pivot and foot tie) and one 40 mm release pin, all points removed; clear a 3 m lane; count out 8 coins.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| A-frame towers (×2) | slim 150 mm A-frames printed flat, pivot bearing at the top; a skewer through holes in both foot bars ties them into one frame; the left tower carries the moulded trigger latch that holds the arm cocked and opens when the trigger string is pulled | 120 × 155 × 4 | PLA | pivot and tie bores for skewers Ø 3–4 mm: free fit + tape-shim sleeve (adjustable) |
| arm | 160 mm windowed arm, pivot at 1/4 length; long end with a moulded sling-length mark and three angled holes (back / middle / forward) for the release pin; short end with a hook for the counterweight box | 160 × 15 × 8 | PLA | — |
| counterweight box with snap lid | Ø 40 × 35 box holding up to 8 coins; hangs from the short end on a printed hook so it swings freely | Ø 40 × 35 | PLA | — |

Episode total: **≈ 55 g, ≈ 1.7 h** (corrected-model plan, not yet confirmed by CAD). The release pin is a 40 mm skewer piece (adult-cut, both ends blunt); the sling's ring slides off it.

- **Shrink pass:** 87.5 g, 4.39 h → 55 g, 1.7 h (corrected model). Tried and kept: base rails and ballast tray dropped (a second skewer ties the two foot bars; the feet are taped to the table); towers slimmed to 4 mm flat A-frames; release-pin dial merged into the arm tip as three angled holes, with a skewer piece as the pin; trigger merged into the left tower as a flexure latch; arm windowed; 1 plate. Kept: the coin box (the coins must stay sealed). Under the 72 g / 3.6 h target; coin series, pin tuning and chart unchanged.

All parts print without supports: towers flat, arm flat (the pin holes are teardrop bores), box upright. Walls ≥ 1.6 mm on towers, arm and hook. Fits: pivot free fit +0.40 mm with tape-shim sleeve; tower-to-rail location fit.

**Home kit:** 2 wooden skewers (adult-cut into two 110 mm pieces and one 40 mm release pin, points removed); string (≈ 60 cm: sling and trigger cord); paper (sling pouch and balls); 1 paper clip (bent by the adult into the sling ring); up to 8 coins of one kind; tape; string marked every 25 cm or a ruler.

**Top-up:** none (the source's AA battery counterweight and hot glue are replaced by a coin box and printed snap joints).

## 9. Safety notes (feeds the Grown-up check)
- **Launched parts (rule 21, F15):** only a soft 30–38 mm paper ball (≈ 2 g); never a coin, marble or stone. Lane cleared for 3 m, thrower pointed away from people, pets and windows; nobody in front; "clear" called before fetching. Eye protection: not required for a paper ball at this energy.
- **Swinging arm:** the arm swings fast through a 160 mm arc. The cocked arm is released only by the trigger string, pulled from behind the launch line, so hands are never in the arc. Fingers stay away from the counterweight path.
- **Small parts (rule 21, F13):** the coins go into the box (snap lid) and stay there; the adult counts them out and in. The paper-clip ring is bent and fitted by the adult with its ends closed. Younger children in the house: coins and clips go away in a closed pot.
- **Tools (F14):** the adult cuts the skewers and snips off the points.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts the skewers; bends the ring; counts coins; clears the lane; calls "clear"; asks "how far did the weight fall?"
- **What the child does:** builds, loads coins, cocks the arm, pulls the trigger string, measures and charts, tunes the pin.
- **Clean-up:** uncock the arm (resting), count coins back, collect balls.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — levers, energy and motion; technology — build, test and improve a machine; mathematics — measurement, data charts.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; designing solutions and optimising (3–5-ETS1-3). Content pointer: 4-PS3-1 and 4-PS3-3 (energy and speed; energy changes in collisions/motion).

## 11. Licence provenance
- Source candidate CAND-186: Science Buddies / Scientific American "Build a mini trebuchet" (https://www.scientificamerican.com/article/build-a-mini-trebuchet), © Scientific American; DigiKey "Castle-crushing catapults" (https://www.digikey.com/en/maker/projects/castle-crushing-catapults/b51f35b3122e4059800850e6c4e32076), licence not stated.
- **Redesign from concept: no geometry, text or images copied.** The trebuchet is a medieval public idea; the A-frames, coin box, angled pin holes and trigger latch are original designs. No brand or trademark is used in child-facing text.
