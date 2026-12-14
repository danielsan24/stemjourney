---
exp_id: PL+3
code: PL+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Crank-Turned Sky Machine"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 55}
print_hours: 1.9
filament_grams: 60
mass_model: corrected
source_candidates: [CAND-346]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# PL+3 — The Crank-Turned Sky Machine

## 1. Concept
Gear ratios can copy the real timing of the sky: chosen tooth counts make the Moon go round the Earth about 12⅓ times (new moon to new moon) while the Earth goes round the Sun once, and make Venus go round 13 times while the Earth goes round 8 times.
- **6–8:** not a 6–8 episode (multi-gear ratios and counting long series). A younger sibling can be the "Moon watcher": each time the Moon passes between the Sun and the Earth they say "new moon!" and make a tally mark. The one true sentence for them: "The Moon goes round the Earth about twelve times while the Earth goes round the Sun once."
- **9–12:** a gear with more teeth turns fewer times than the small gear it drives; multiplying the ratios of two gear pairs gives the overall ratio. The orrery's trains are chosen so that per Earth orbit (one year) the Moon arm makes ≈ 13⅓ turns relative to the stars and ≈ 12⅓ new moons, and Venus makes 1.625 orbits (13 per 8 years). An orrery shows timing, not sizes or distances: the real Sun is about 100 times wider than Earth, and the planets are much farther apart than any model shows.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: Moon watcher, tallies "new moon!" | assembles the orrery on numbered axles; counts teeth and predicts ratios; cranks one full Earth orbit while counting new moons; cranks 8 Earth orbits while counting Venus orbits; compares with the real numbers |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) tally | build → teeth table → predicted ratio → 1-year crank count → 8-year Venus count |
| prediction form | (sibling) pick a picture: few or many new moons per year | sentence + number: "From the teeth, I predict __ new moons per Earth orbit because…" |
| why-it-works | (sibling) picture: Earth arm once round, Moon many times | Claim–Evidence–Reasoning with their teeth table and counts |

## 3. Pedagogical devices used
- **POE:** predict the counts from teeth → crank → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** with the teeth table and counts.
- **Productive failure:** Mira counts Moon turns by watching the Moon arm go round its pointer on the base (turns relative to the stars) and gets 13, not 12; the "new moon" count (Moon between Sun and Earth) gives 12 and a bit. Two correct answers to two different questions, the difference being the Earth's own trip round the Sun (introduced MS-1).
- **Dialogic prompts:** "What does 'once round' mean: round compared with what?", "Why does multiplying two ratios give the whole ratio?"
- **Guided-discovery fading:** assembly pictured; the counting plan is the child's.

## 4. Builds on
- **Earlier episodes:** MC-1 (gear teeth count and ratio); PL-1 (the Rooftop arc: watching the sky); PL-2 (Telling Time with the Sun) if done, for the Sun as a clock.
- **Prerequisites for an optional entry:** PL-1 and MC-1 done. Skill: gear ratio from tooth counts (recapped in one box).

## 5. Episode premise
On the rooftop, Teo asks why the Moon is sometimes a whole circle and sometimes missing. Mira's calendar shows about twelve full moons a year, "but not exactly". The children print a crank-turned sky machine whose gears keep the sky's time. Side-quest off Draw the Shake (the Rooftop). Full premise: `content/PL+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** one Earth orbit = 12 crank turns (one crank turn ≈ one month); in that time ≈ 12⅓ new moons and ≈ 13⅓ Moon turns past the base pointer; 8 Earth orbits give 13 Venus orbits (Venus back to the same place). Tooth products predict the same numbers to within a few tenths.
- **Designed expected failure (productive failure):** counting 13 vs 12 Moon turns; two different "once round"s.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| crank jams | gears too tight on an axle | use the S/M/L axle sleeves; a gear must spin freely by itself |
| arms slip and lose count | a gear lifted out of mesh | push each part fully down its axle; gears that must turn together are printed as one part, so they cannot slip on each other |
| counts drift over many turns | a gear skipping teeth | move the Venus idler's axle one notch closer in its slot on the bar |
| lose count during 8 years | long series | tally marks every crank turn on the counting sheet; partner checks |
| Moon arm hits Venus arm | arms assembled at the wrong height | stack in numbered order: Venus low, Earth high |

## 7. Time
- **Printing:** ≈ 1.9 h, 60 g on the corrected mass model (Q-009). The pre-Q-009 plan (78 g, 3.9 h) re-estimates to about 98 g, 4.8 h, the largest share in the Ø 160 × 25 base and the eight full gears. The base becomes a corrugated-card disc (with the paper stars-and-months ring from the booklet) under a printed bearing bar that carries the axles and the fixed sun gear; gears that turn together are fused into one part (compound gears, and each arm's own gear), so there is nothing to key and fewer, thinner (3 mm) gears with windows. The ratios are unchanged: crank 10:40 × 10:30 = 12:1 (one crank turn ≈ one month); Moon train 50/15 × 37/10 ≈ 12.33 extra turns; Venus 26:16 × 21:21 = 13:8. The Sun marker is a flat disc. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - bearing bar with fixed 50T sun gear (×1): 150 × 18 × 4 bar with windows, Ø 52 sun gear with windows, three axle bosses (central, crank, slotted Venus idler), stars pointer; volume ≈ 17.0 cm³, area ≈ 136 cm² → 15.7 g, 0.44 h
  - crank with 10T pinion (×1): 45 mm arm, Ø 30 knob, pinion, hub; volume ≈ 6.4 cm³, area ≈ 66 cm² → 7.1 g, 0.20 h
  - compound 40T/10T (×1): ≈ 3.5 cm³ → 4.2 g, 0.12 h
  - Earth arm with 30T and 26T hub gears and Earth ball Ø 20 (×1): ≈ 12.5 cm³, area ≈ 89 cm² → 10.6 g, 0.30 h
  - compound 15T/37T on the Earth arm (×1): ≈ 3.7 cm³ → 4.3 g, 0.12 h
  - Moon arm with 10T and Moon ball Ø 10 (×1): ≈ 2.2 cm³ → 2.3 g, 0.06 h
  - Venus idler 16T/21T with a Ø 32 spacer flange (×1, keeps it ≥ 30 mm): ≈ 3.8 cm³ → 4.7 g, 0.13 h
  - Venus arm with 21T and Venus ball Ø 16 (×1): ≈ 5.5 cm³ → 4.7 g, 0.13 h
  - Sun disc Ø 35 × 3 with the "new moon" sight line (×1): ≈ 2.9 cm³ → 2.6 g, 0.07 h
  - axle sleeves (×6, S/M/L set for the family's skewers, pressed in by the adult): 0.6 g, 0.02 h each → 3.3 g, 0.09 h
  - plate overhead (1 plate) 0.15 h. Total 59.5 g, 1.82 h (rounded to 60 g, 1.9 h); walls ≥ 1.6 mm on bar, bosses, arms and hubs (load-bearing).
- **Shrink pass:** 98 g, 4.8 h → 60 g, 1.9 h (target met). Tried: card base under a printed bearing bar, fused gears (no keys), 3 mm gears with windows, flat Sun disc. Kept printed: every gear (module 1 teeth cannot be made at home) and the bar that fixes their centre distances.
- **Family session:** 9–12: 55 min (build 25, counting 20, explaining 10).
- **Adult prep:** 20 min: cut a Ø 160 card disc from a box and glue the paper stars-and-months ring on it; glue the bearing bar on; cut 6 skewers to length as axles (points removed) and glue the fixed ones into the bar and the Earth arm; press in the axle sleeves; check every gear spins freely.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| bearing bar with sun gear | 150 mm bar glued across a Ø 160 card disc; holds the axles at fixed centre distances, the fixed 50T sun gear and the "stars" pointer at the rim | 150 × 52 × 14 | PLA | Venus idler axle in a notched slot (adjustable) |
| crank | Ø 30 knob on an arm, fused 10T pinion; drives a 12:1 train (10:40 × 10:30) to the Earth arm | 45 × 30 × 16 | PLA | — |
| gears (×3 compound parts) | module 1, 3 mm, windows in the large ones: 40T/10T (crank train), 15T/37T (Moon train, on the Earth arm), 16T/21T idler with a Ø 32 spacer flange (Venus, 26:16 × 21:21 = 13:8); tooth counts embossed on each gear | Ø 32–42 × 8 | PLA | bores take the axle sleeves |
| Earth arm | 75 mm arm with fused 30T and 26T hub gears; carries the Moon train and an Earth ball (Ø 20, fused) | 85 × 32 × 20 | PLA | — |
| Venus arm | 55 mm arm with fused 21T hub gear and a Venus ball (Ø 16, fused) | 65 × 23 × 16 | PLA | — |
| Moon arm | 20 mm arm with fused 10T gear and a Moon ball (Ø 10, fused) on the Earth ball's axle | 30 × 12 × 10 | PLA (captive on the Earth arm) | — |
| Sun disc | Ø 35 flat Sun on the central axle, with a "new moon" sight line | Ø 35 × 3 | PLA | — |
| axle sleeves (×6) | split sleeves adjusting skewer fit in the hubs | Ø 8 × 12 (pressed into hubs, captive) | PLA | S/M/L sleeve set (adjustable) |

All parts print flat without supports; balls print on flat seats cut at −45° latitude and are fused to their arms (captive). Gears that must turn together are fused into one part. The exact gear layout is finalised at CAD time, keeping the stated ratios.

Episode total: **≈ 60 g, ≈ 1.9 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 6 wooden skewers (adult-cut axles, points removed); corrugated cardboard (Ø 160 base disc); paper (stars-and-months ring from the booklet); white glue; tape; pencil and a counting sheet; ruler.

**Top-up:** none (the source's motor is replaced by a hand crank).

## 9. Safety notes (feeds the Grown-up check)
- **Rotating parts (F15):** hand-cranked at a slow pace; arms are short (≤ 85 mm) and light; gears are low and turned by the crank knob, so fingers stay on the knob. Pinch points between gears are named in the booklet: never touch the gears while cranking.
- **Small parts (rule 21, F13):** the Moon (Ø 10) and Venus (Ø 16) balls are fused to their arms; small gears are fused to larger parts; axle sleeves are pressed into hubs by the adult; every loose part is ≥ 30 mm. Younger children in the house: the orrery stays on a high shelf.
- **Tools (F14):** the adult cuts the card disc and the skewers and removes points.
- **Sun:** this is an indoor model; nobody looks at the real Sun.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts axles; presses sleeves; checks free running; asks "round compared with what?"
- **What the child does:** assembles, counts teeth, predicts, cranks, counts, explains.
- **Clean-up:** keep assembled on a shelf.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — the solar system, Moon phases, day/month/year; mathematics — ratios, multiplication, fractions; technology — gear trains.
- **NGSS (K–6 practices):** developing and using models (and their limits: timing, not scale); using mathematics. Content pointer: 1-ESS1-1 (patterns of Sun and Moon), 5-ESS1-2 (patterns in the sky).

## 11. Licence provenance
- Source candidate CAND-346: 3DPrint.com article on Joel Leathers's ten-part orrery (https://3dprint.com/88344/3d-printed-orrery-solar-system/), licence not stated; model files on Thingiverse thing:906768 not fetched.
- **Redesign from concept: no geometry, text or images copied.** Gears are generated by our own parametric code; tooth counts were chosen from the published orbital periods (Earth 365.26 d, Venus 224.70 d, synodic month 29.53 d); arms, bearing bar and crank are original.
