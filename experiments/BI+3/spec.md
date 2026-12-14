---
exp_id: BI+3
code: BI+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Damp or Dry? A Minibeast Choice"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.2
filament_grams: 35
mass_model: corrected
source_candidates: [CAND-289]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# BI+3 — Damp or Dry? A Minibeast Choice

## 1. Concept
Small animals move towards the conditions their bodies need: woodlice, which dry out easily, gather on the damp, dark side of a two-room pod.
- **6–8:** woodlice live under stones where it's dark and damp; in the pod they walk to the damp, dark room and stay there.
- **9–12:** woodlice lose water through their shells quickly, so they survive best where it's damp and shaded. Given a choice, more of them settle on the damp, dark side; counting every minute shows them moving there over time. A fair test changes one thing (damp vs dry), keeps the rest the same, and uses several animals and repeats, because one animal can wander by chance.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | finds woodlice under a stone with the adult, coaxes 6 into the pod with the card scoop, counts how many are on each side at 1, 5 and 10 minutes, then releases them where they were found | runs two tests: damp vs dry (both dark), then dark vs light (both damp); counts every minute for 10 minutes; swaps sides halfway to check it isn't "the left side"; releases |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 test, 3 counts | 2 tests × 10 counts + side swap; tally chart |
| prediction form | pick a picture: which room will the woodlice choose | sentence + reason for each test |
| why-it-works | contrast picture: woodlouse on dry card (drying, arrows out) vs on damp towel (comfortable) + ≤ 2 sentences | Claim–Evidence–Reasoning from their tally |

## 3. Pedagogical devices used
- **POE:** predict the room → count → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the tally chart.
- **Productive failure:** the first count at 1 minute is a muddle: the woodlice are spread everywhere and Teo announces "they don't care". Waiting and repeated counts show the pattern (introduced MS-1). The side-swap check guards against a "they like the left" mistake.
- **Dialogic prompts:** "Where did you find them? What was it like there?", "Why count many times, not once?"
- **Guided-discovery fading:** the 9–12 second test (dark vs light) is designed by the child.

## 4. Builds on
- **Earlier episodes:** BI-1 (looking closely with a magnifier); BI-2 (living things need water, if done); DY-1 (fair test, if done).
- **Prerequisites for an optional entry:** BI-1 done. Skills: careful looking; counting and tallying. Ethics box recapped: look, count, return.

## 5. Episode premise
Under the courtyard's flowerpots, Teo finds a crowd of woodlice, but never any on the sunny paving. Do they choose, or is it chance? The children print a two-room observation pod with a release door and give the woodlice a choice. Side-quest off A Drop that Magnifies. Full premise: `content/BI+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** at first the woodlice wander everywhere; over 5–10 minutes most of them (often 4–6 of 6) settle on the damp side. In the 9–12 dark vs light test, most settle in the dark. After the side swap, they move to the damp side again.
- **Designed expected failure (productive failure):** one early count shows no pattern.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| woodlice don't move at all | cold, or stressed by handling | do it on a mild day in the shade; let them settle 2 minutes before the first count |
| all on one side from the start | they were tipped in on that side | let them in through the door, which opens onto the divider line |
| woodlice climb the walls | walls rough | normal; count each one by the side of the divider rib it is on (the rib runs up the walls and across the lid) |
| damp side gets puddly | too much water | one squeeze of the syringe (5 ml) on the paper towel only |
| can't find woodlice | dry weather | look under logs, stones or pots in the shade; or try another day: no animals = no session, which is fine |

## 7. Time
- **Season:** outdoor-warm. Do this one when it is mild and woodlice are easy to find under stones and logs (spring to autumn), in a buffer week.
- **Printing:** ≈ 1.2 h, 35 g on the corrected mass model (Q-009); the pre-Q-009 plan (64 g, 3.0 h) re-estimates to 80 g, 3.66 h. Re-planned in the shrink pass (§8). Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s; all parts are thin walls, so shell = volume):
  - pod base (×1): 140 × 70 × 15 tray, 1.2 mm floor and walls, divider 12 mm high with a 20 mm gap, door grooves; volume ≈ 19.9 cm³ → 24.6 g, 0.69 h
  - lid frame (×1): 6 mm rim, centre crossbar, 3 mm locating lip, two vent-grille bars; volume ≈ 6.2 cm³ → 7.7 g, 0.22 h
  - door (×1): 40 × 24 × 1.6 slide with a grip; volume ≈ 1.7 cm³ → 2.2 g, 0.06 h
  - one plate 0.15 h. Total 34.5 g, 1.12 h (rounded to 35 g, 1.2 h); walls 1.2 mm (nothing is load-bearing), door 1.6 mm.
- **Family session:** 6–8: 40 min (search 10, test 15, release 5, draw 10); 9–12: 50 min.
- **Adult prep:** 5 min: cut two 68 × 68 paper-towel squares (one per room), two card shades and the card scoop strip; find a shady spot to work.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm it when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| pod base | 140 × 70 tray split into two rooms (70 × 70 each) by a low divider with a 20 mm gap; a raised divider rib runs up both long walls; door grooves in one long wall, centred on the divider | 140 × 70 × 15 | PLA | — |
| lid frame | rim frame with a crossbar over the divider (continues the rib) and a cling-film window over each room; one vent-grille bar (1 mm slots) over each room, the same on both sides so neither side dries faster | 140 × 70 × 5 | PLA | locating lip; tape tabs hold it down (adjustable) |
| door | sliding door in the long wall at the divider: animals go in onto the divider line and walk out by themselves, no tipping | 40 × 24 × 1.6 | PLA | — |

All parts print flat without supports; vent slots are 1 mm wide (smaller than a woodlouse). Walls ≥ 1.2 mm.

Episode total: **≈ 35 g, ≈ 1.2 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 80 g, 3.66 h → 35 g, 1.2 h (target met). Tried and kept: tray 150 × 80 × 30 → 140 × 70 × 15 (6 woodlice need no more; the lid closes it), the solid grille lid → a rim frame with cling-film windows and two small grille bars, the printed scoop → a folded card scoop, the end door and the middle hatch merged into one door at the divider, the floor dots dropped. Design fixes from the fresh look: the dots sat under the paper towels and could not be seen, so the divider rib on the walls and lid now marks the sides; one grille over one room would dry that room, so each room gets the same grille. Tried and rejected: no printed floor (woodlice squeeze under a ring standing on card).

**Home kit:** paper towel (one damp half, one dry half); card (two shade covers, one per room, so both rooms can be dark; and a 80 × 40 strip folded into a scoop with a lip); cling film (windows); tap water in a 5 ml syringe; tape; clock or timer; pencil and paper.

**Top-up:** none. Animals are borrowed, never bought.

## 9. Safety notes (feeds the Grown-up check)
- **Animal care and ethics:** only woodlice (or similar small, harmless, slow minibeasts); never bees, wasps, ants, spiders or anything that stings or bites. At most 6 animals, for at most 20 minutes, in the shade; they are released by the door at the exact spot they were found. Children don't pick them up with fingers; they use the card scoop.
- **Hygiene (F7):** hands washed after; the pod is rinsed and dried; nothing is kept, so nothing can grow.
- **Water (F16):** 5 ml on a paper towel only.
- **Small parts (rule 21, F13):** all printed parts ≥ 40 mm (the door is 40 × 24 and slides in its grooves); no loose small parts. Younger children in the house: supervise near the pod (animals are not to be squeezed).
- **Outdoors:** stay in the courtyard or garden; the adult lifts heavy stones and logs and puts them back as they were.
- **Allergies:** anyone with a soil or insect allergy wears gloves.
- **Magnets, heat, chemicals, pressure, batteries, tools, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** lifts stones; checks the animals are harmless; keeps time; asks "where did you find them?"
- **What the child does:** coaxes animals in, counts, records, releases.
- **Clean-up:** release, rinse, dry; stones back in place.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — living things and their environment; respect for living beings; observe and record over time.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; arguing from evidence. Content pointer: 3-LS4-3 (some organisms survive well, less well or not at all in a habitat), K-ESS3-1.

## 11. Licence provenance
- Source candidate CAND-289: Earth Rangers "Bug observation pod" (https://earthrangers.com/EN/CA/creative-corner/bug-observation-pod, https://earthrangers.com/EN/US/?p=599109), licence not stated; Teach Beside Me (https://teachbesideme.com/?p=20915), licence not stated.
- **Redesign from concept: no geometry, text or images copied.** The two-room choice pod with grille-bar lid, divider door and card scoop is an original design; the woodlouse choice chamber is a long-standing public classroom investigation. The box-cutter step of the source is removed.
