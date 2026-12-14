---
exp_id: DY+3
code: DY+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Geared Top Launcher"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 45}
print_hours: 2.1
filament_grams: 67
mass_model: corrected
source_candidates: [CAND-209]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# DY+3 — The Geared Top Launcher

## 1. Concept
A gear pair can turn one pull of a string into many more turns of a spinning top, so the top spins faster and keeps spinning longer; the price is that the string is harder to pull.
- **6–8:** not a 6–8 episode (fast-spinning parts, timing). A younger sibling can be the "timekeeper" with the phone stopwatch, sitting back from the arena, and draw which top spun longest. The one true sentence for them: "The big gear makes the little gear spin round many times."
- **9–12:** with a 48-tooth gear driving a 12-tooth gear, the top turns 4 times for each turn of the string drum. For the same string pull, the top gets a higher spin speed and more stored energy of motion, so friction takes longer to stop it. The child also feels the trade: the pull is harder (more force for the same distance), because energy is not created by gears, only passed on.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: timekeeper, sitting back from the arena | assembles the launcher; launches the same top in direct (1:1) and geared (4:1) sockets, 5 times each; times spins; compares how hard the pull feels; counts gear teeth |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) start and stop the timer | 2 settings × 5 launches → median spin time → teeth ratio → Try This Too: the top with and without its heavy-rim ring |
| prediction form | (sibling) pick a picture: which launcher makes a longer spin | sentence + number: "Geared spin time will be __ s because…" |
| why-it-works | (sibling) contrast picture: big gear one turn, small gear four turns | Claim–Evidence–Reasoning with their times and the 48/12 ratio |

## 3. Pedagogical devices used
- **POE:** predict geared spin time → launch → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the spin-time table and the tooth count.
- **Productive failure:** Teo's first geared launch is a slow, gentle pull ("to be careful"); the top barely spins. The pull speed matters too, so the fair test fixes "one fast, full pull" for both settings (introduced MS-1).
- **Dialogic prompts:** "Which pull felt harder? Why might that be?", "How many times does the small gear turn when the big one turns once?"
- **Guided-discovery fading:** launcher build pictured; the fair-test rules are set by the child.

## 4. Builds on
- **Earlier episodes:** MC-1 (gear teeth count and ratio: a big gear turns a small gear faster); DY-1 (fair test, five tries, middle value).
- **Prerequisites for an optional entry:** DY-1 and MC-1 done (MC-1 is earlier in the Core). Skills: counting teeth to get a ratio; "same pull, many tries, take the middle". If the family has done DY-2 (The Longest Spin), its tops-and-friction idea is a bonus, not a need.

## 5. Episode premise
The children's spinning-top contest in the courtyard always ends the same way: whoever twists hardest wins. Pia wants a fair launcher that anyone can use, and remembers the gear-teeth episode: could a big gear make a top spin faster? Side-quest off Straw Rocket Range. Full premise: `content/DY+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the same full, quick pull, the geared (4:1) launch gives clearly longer spins than the direct (1:1) launch, often 2–3 times longer (not exactly 4 times: the pull is harder, so the child pulls a little slower, and friction grows with speed). The geared pull feels harder. Times vary by surface, so medians of 5 are compared.
- **Designed expected failure (productive failure):** a slow pull on the geared launcher gives a weak spin; the fair test needs the same quick pull.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| top won't leave the launcher | ratchet pawl sticking; top stem too tight in the socket | lift the launcher straight up after the pull; use the S/M/L socket sleeve that lets the stem drop freely |
| gears skip ("clack") on a hard pull | gear mesh too loose | slide the pinion carrier one notch closer (the adjustable slot) |
| string jams on the drum | string wound crossed over | wind neatly, side by side, from the moulded start slot |
| top wobbles and walks off the plate | stem bent or point worn | check the top on the flat; the adult reprints a worn top (8 g) |
| results jump around | launch height differs | stand the launcher on its three legs in the plate's centre every time |

## 7. Time
- **Printing:** ≈ 2.1 h, 67 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (68 g, 3.3 h) re-estimates to about 85 g, 4.0 h, most of it in the Ø 160 arena dish, the solid launcher body and two tops. The dish becomes a soup plate in the box; the pull handle becomes a pencil tied to the string; the direct coupling moves onto the underside of the drum gear's hub (one part, both outputs kept); the two tops become one top plus a clip-on heavy-rim ring; the body becomes two slotted plates on three posts that run on as legs. The 4:1 ratio, the 1:1 comparison and the light/heavy test are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill unless stated, PLA 1.24 g/cm³, 8 mm³/s):
  - body plate (×2): 105 × 80 × 2.4 with 6 mm finger-proof slots (about 45 % open), axle bosses; volume ≈ 11.1 cm³, area ≈ 123 cm² → 13.1 g, 0.37 h each
  - post/leg (×3): Ø 8 × 50, joins the plates and stands the launcher; volume ≈ 2.5 cm³ → 1.8 g, 0.05 h each
  - palm knob (×1): Ø 24 cap on a Ø 16 boss, on the top plate; volume ≈ 2.4 cm³ → 2.4 g, 0.07 h
  - 48T drum gear with direct socket (×1): module 1.5, Ø 75 × 5 with four windows, Ø 20 drum, ratchet socket under the hub; volume ≈ 16.3 cm³, area ≈ 103 cm² → 12.8 g, 0.36 h
  - 12T pinion with ratchet socket (×1): Ø 21 × 32, captive; volume ≈ 5.7 cm³ → 4.5 g, 0.13 h
  - top (×1): Ø 50 disc 2.4 mm with a rim lip, hex stem, 45° point; volume ≈ 8.7 cm³, area ≈ 65 cm² → 7.7 g, 0.21 h
  - heavy-rim ring (×1): Ø 62 / Ø 50 × 6, printed solid (100 % infill, so the mass sits at the rim); volume ≈ 6.3 cm³ → 7.9 g, 0.22 h
  - plate overhead (1 plate) 0.15 h. Total 66.8 g, 2.02 h (rounded to 67 g, 2.1 h); walls ≥ 1.6 mm on the body, posts, gear hub and sockets (load-bearing), ≥ 1.2 mm elsewhere.
- **Shrink pass:** 85.0 g, 4.03 h → 67 g, 2.1 h (target met). Tried: soup plate for the dish, pencil for the handle, direct socket merged into the gear, one top plus a ring for the light/heavy pair, slotted plates and post-legs for the solid body. Not lower: the two body plates keep the gears enclosed (pinch safety), and the ring must be solid to make the heavy-rim test work.
- **Family session:** 9–12: 45 min.
- **Adult prep:** 10 min: set the arena (a cardboard box ≥ 50 mm deep, a soup plate taped in its centre); cut the string (60 cm) and tie a pencil to its end as the pull handle.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| launcher body | two slotted plates (6 mm slots) on three posts that run on as standing legs; palm knob on top; a string-drum axle and two output positions: direct (1:1) and geared (4:1) | 105 × 80 × 65 | PLA | — |
| drum gear (48 T) with direct socket | module 1.5 gear, Ø 75, four windows, with a string drum (Ø 20) and start slot; the ratchet socket under its hub is the direct (1:1) output | Ø 75 × 32 | PLA | socket sleeve S/M/L |
| pinion with ratchet coupling (12 T) | 12-tooth pinion carrying a ratchet socket that drives the top's stem one way and lets the top overrun after the pull | Ø 21 × 25 (captive in the body) | PLA | socket sleeve S/M/L for the top stem (location fit; adjustable) |
| top | Ø 50 top with a hex stem, a rounded point and a rim lip | Ø 50 × 40 | PLA | — |
| heavy-rim ring | clips over the top's rim lip for the light/heavy test; printed solid | Ø 62 × 6 | PLA | tape wrap if loose |

All parts print flat without supports (gears, top and ring print flat, the top point is a 45° cone). The pinion is captive between the body plates, so it is not a loose small part. Walls ≥ 1.6 mm on the body. Pinion carrier slot is the adjustable feature for gear mesh.

Episode total: **≈ 67 g, ≈ 2.1 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** string (60 cm); a pencil (pull handle); a cardboard box at least 50 mm deep and 250 mm wide (arena wall); a soup plate (arena floor, keeps the top near the centre); tape; the phone's stopwatch; pencil; paper.

**Top-up:** none (the source's lawnmower pull-starter, metal tops and 12:1 train are replaced by a hand string drum, a printed top with a rim ring and a gentle 4:1 pair).

## 9. Safety notes (feeds the Grown-up check)
- **Rotating parts (rule 21, F15):** the top is PLA, Ø 50 (Ø 62 with its ring), with a rounded point; the ring is pressed fully over the rim lip (tape wrap if loose) before launching, and the adult checks it; they spin only inside the box arena, whose walls are higher than the tops. Launch with the launcher standing on its legs in the arena; faces stay above arm's length; nobody reaches in until the top has stopped. The adult inspects tops for cracks before each session and retires a cracked top. The gear ratio is kept low (4:1) on purpose so spin speeds stay modest.
- **Pinch points:** gears are enclosed between the body plates (slots 6 mm, too narrow for a finger); fingers hold only the palm knob and the pencil handle.
- **Small parts (rule 21, F13):** every loose part is ≥ 35 mm; the 21 mm pinion is captive inside the body. Younger children in the house: tops are fine to hold when still; keep the launcher and string away from toddlers (string).
- **Tools (F14):** the adult cuts the string.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** sets the arena; checks tops; asks "which pull felt harder?"
- **What the child does:** builds, launches, times, counts teeth, records.
- **Clean-up:** wind the string loosely; store the top and ring in the box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — motion, energy, friction; technology — gears and transmissions; mathematics — ratios, medians.
- **NGSS (K–6 practices):** planning and carrying out investigations; using mathematics (ratios); constructing explanations. Content pointer: 4-PS3-1 (speed and energy), 4-PS3-4 (devices that convert energy).

## 11. Licence provenance
- Source candidate CAND-209: Hackaday report on a pull-starter top launcher with a 12:1 printed gear train (https://hackaday.com/2025/06/28/beyblades-made-ever-more-dangerous-with-3d-printing/), © Hackaday; TechEBlog (https://www.techeblog.com/beyblades-mod-battlebots/), all rights reserved. The model files on the original host were not fetched.
- **Redesign from concept: no geometry, text or images copied.** Gears are generated by our own parametric code; launcher, ratchet coupling, top and rim ring are original. No toy brand name appears in the title or child-facing text.
