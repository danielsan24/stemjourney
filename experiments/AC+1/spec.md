---
exp_id: AC+1
code: AC+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Wave Ladder"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 55}
print_hours: 1.8
filament_grams: 59
mass_model: corrected
source_candidates: [CAND-245]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# AC+1 — The Wave Ladder

## 1. Concept
A twist given to one bar of a ladder of bars on two strings passes from bar to bar as a wave: the wave carries the motion along while each bar only rocks in place, it bounces back at the ends, and two waves pass straight through each other.
- **6–8:** not a target band (see §2).
- **9–12:** Each bar is pulled back by the twisted strings and pushes on its neighbours through them, so a disturbance travels along at a steady speed (measured in bars per second). At a held (fixed) end the wave comes back upside down; at a free end it comes back the same way up. Two pulses sent from opposite ends meet, add up for a moment, and continue unchanged.

Science note (judge M): the energy and the shape travel; the bars do not travel along the ladder (each one only rocks about its own centre). This is the same "wobble passing along" idea as sound in AC-1, shown slowly enough to see; the booklet says sound waves in air push back and forth along the direction of travel, while these bars twist across it, so the ladder is a model of *a* wave, not a picture of sound.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may give the bottom bar a gentle twist and point to the wave as it climbs, and wave a hand when it "bounces" | threads the ladder with the spacing gauge, sends single pulses, times them, compares fixed and free ends, sends two pulses at once |
| reading | (adult reads a two-line caption to the sibling) | reads alone |
| steps the child does | twist and watch | thread 25 bars; hang and tension; send one pulse; film it in slow motion; count bars per second; hold the top bar (fixed end) vs let it swing (free end); two-pulse test |
| prediction form | (point: "up" or "down") | sentence + reason: "When the wave reaches the held end it will __, because…" |
| why-it-works | — | Claim–Evidence–Reasoning using the video frames |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (what happens at the end), Try It, Why It Works. First met in MS-1.
- **CER (9–12):** introduced in MC-1; evidence here is counted video frames.
- **Productive failure:** the first ladder is hung without the bottle weight: strings slack, bars flop and tangle, no wave. Tension is the fix and becomes the Try This Too variable.
- **Dialogic prompts:** "Which way does each bar move, and which way does the wave move?", "What is different at the end you hold?", "What would happen if the two waves crash?"
- **Guess-then-Go** (Arc 2); **Best Wrong Guesses** (Arc 3).
- **Guided discovery:** threading is pictured; the two-pulse test is partly open ("find a way to send two at once").

## 4. Builds on
- **Branches from:** AC-1 (Straws that Sing): sound is a vibration; a wobble in the air column.
- **Earlier skills:** AC-3 timing swings (helpful); phone slow-motion video; MS-1 fair comparison.
- **Prerequisites for an optional entry:** AC-1 done. No printed part from it is needed.
- **Why difficulty 2:** one new device (threading a ladder to an even spacing, and reading a slow-motion video frame by frame).

## 5. Episode premise
When the fifth-floor neighbour bangs the stairwell's long handrail, Teo feels a "ripple" run down under his hand. The children build a ladder of bars to see a wave travel slowly enough to watch. Full premise: `content/AC+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** a twist at the bottom climbs the ladder in about 1–2 seconds (roughly 15–30 bars per second with a 0.5 L bottle as weight); at a held top bar it comes back upside down, at a free (swinging) top bar the same way up. Two pulses from opposite ends pass through each other. A heavier bottle (more tension) makes the wave faster.
- **Designed expected failure (productive failure):** without the bottle weight the strings are slack and the bars twist on their own and flop; no wave goes anywhere.

| symptom | cause | recovery |
|---|---|---|
| Bars flop, no wave | strings slack | hang the water bottle (0.5 L) on the bottom handle; it should just clear the floor by 5 cm |
| Wave dies after a few bars | bars unevenly spaced or crooked on the strings | re-seat each bar with the 25 mm spacing gauge; bars level |
| Bars slide down the strings | thread not seated in the zig-zag channel | press the thread fully into the channel and add one tape wrap (adjustable feature) |
| Can't see if the pulse flips | twist too big or too fast | one gentle, quick twist of the bottom bar (about 30°); film at slow motion and step frames |
| Ladder spins as a whole | top handle not held still | hook the top handle over a door top or have the adult hold it firmly |

## 7. Time
- **Printing:** ≈ 1.8 h, 59 g on the corrected mass model (Q-009). The pre-Q-009 plan (74 g, 3.4 h) re-estimates to about 92.5 g, 4.15 h, three quarters of it in the 25 bars. Re-planned (shrink pass, §8): thinner bars with the same end masses, slimmer handles, a comb-strip gauge, one plate. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - bars (×25): 90 × 5 × 1.6 bar, two 6 × 6 × 5 end masses, 12 × 10 × 3 centre block with the two zig-zag channels; volume ≈ 1.4 cm³ (all shell) → 25 × 1.8 g = 44.6 g, 1.25 h
  - top handle (×1): 100 × 10 × 5 bar with two thread holes 12 mm apart, 90 × 12 × 4 door-top J hook printed flat → 7.4 g, 0.21 h
  - bottom handle (×1): 100 × 10 × 5 bar, two thread holes, central hole for the bottle loop → 3.9 g, 0.11 h
  - spacing gauge (×1): 80 × 12 × 2 strip with four 10 × 4 teeth 25 mm apart → 2.8 g, 0.08 h
  - plate overhead (1 plate) 0.15 h. Total 58.7 g, 1.79 h (rounded to 59 g, 1.8 h); walls ≥ 1.6 mm on the handles (load-bearing), ≥ 1.2 mm elsewhere.
- **Family session:** 9–12: 55 min (≤ 60). Threading 20 min, tests 35 min.
- **Adult prep:** 10 min: cut two 80 cm lengths of strong thread or thin string, pick a door top or hook, fill a 0.5 L bottle.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Bars ×25 | 90 mm bars, 5 × 1.6 mm section, with 6 × 6 × 5 mm end masses (they slow the wave); centre block 12 × 10 × 3 with two parallel zig-zag thread channels 12 mm apart | 90 × 12 × 5 each (≈ 1.8 g) | PLA | channel width suits thread 0.5–1.5 mm; tape wrap as the adjustable feature |
| Top handle | 100 mm bar with two thread holes 12 mm apart and a J hook that sits over a door top | 100 × 45 × 12 | PLA (load-bearing, walls ≥ 2.0) | — |
| Bottom handle | 100 mm bar with two thread holes and a central hole for the bottle's neck loop | 100 × 10 × 5 | PLA (load-bearing) | — |
| Spacing gauge | comb strip with teeth 25 mm apart, used to set each bar's spacing | 80 × 16 × 2 | PLA | — |

All parts print flat without supports, on one plate.

Episode total: **≈ 59 g, ≈ 1.8 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 92.5 g, 4.15 h → 59 g, 1.8 h. Tried and kept: bar section 6 × 2.5 → 5 × 1.6 mm (the bars are three quarters of the mass) with the 6 × 6 × 5 end masses unchanged, since they set the wave speed (the lighter bar makes the wave only about 15 % faster, still easy to follow in slow motion); centre block 4 → 3 mm; handles 120 → 100 mm with a hole instead of a hook on the bottom one; the gauge cut to a comb strip; one plate. Tried and rejected: fewer than 25 bars (the reflection would overlap the outgoing pulse too soon to see the flip), paper-clip end masses on even thinner bars (saves 6 g but adds 50 loose small items), skewer bars (no end masses, so the wave is too fast to watch). Under the design target.

**Home kit:** strong thread or thin string 2 × 80 cm; plastic bottle 0.5 L with water and a string loop round its neck; tape; smartphone (slow-motion video); pencil and paper; ruler.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, mains, heat, chemicals, lasers or glass. Printing adult-only, ventilated room.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none (the bottle is open water, a weight only).
- **Rule 21 (small parts, tools):** all printed parts ≥ 80 mm (bars 90 mm); bars are one piece with no loose clips. The adult cuts the thread. The hanging bottle is 0.5 L and hangs 5 cm above the floor, so it cannot fall far; feet clear. The door is wedged open so nobody closes it on the ladder.
- **Water (F16):** the bottle is capped; the adult fills and empties it.
- **Rule 22 (Grown-up check):** hazards: door closing on fingers or the ladder; the hanging bottle. Adult: hangs the top handle, fills the bottle, wedges the door. Child: threads, sets spacing, sends pulses, films, records. Younger children in the house: the bars are long and safe, but the thread can tangle round small hands; store the ladder wound on its handles. Clean-up: empty the bottle, wind the ladder.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: fenomeni ondulatori e suono; osservare, misurare (tempo); Tecnologia: modelli.
- **NGSS:** developing and using models (a wave model); analysing data (frames → speed); 4-PS4-1 (waves have patterns of amplitude and wavelength and can cause objects to move); constructing explanations (CER).

## 11. Licence provenance
- CAND-245: commercial wave-machine product page and manual (© 3B Scientific), https://3bscientific.com/ge/wave-machine-manual-1003524-u8431805,p_834_8257.html. Not an allowed licence; the brand appears only here, as a factual citation.
- **Redesign from concept: no geometry, text or images copied.** The shorter, thread-hung ladder with printed zig-zag channels is an original design.
