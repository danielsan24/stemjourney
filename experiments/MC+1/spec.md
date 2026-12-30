---
exp_id: MC+1
code: MC+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Click-Click Crane"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 25, 9-12: 35}
print_hours: 1.9
filament_grams: 43
source_candidates: [CAND-036]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+1: The Click-Click Crane (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
A small winch lies flat at the edge of a table and lifts a bottle with a little water from the floor. The handle clicks as it turns. Then the child lets go of the handle.

- **Question:** The bottle hangs in the air. You let go of the handle. What happens?
- **One thing changes:** the click arm, on the teeth or held off them.
- **Answer:** the bottle does not fall. It sinks a little, less than 1 cm, until a tooth stands against the click arm; then it hangs still. When the grown-up holds the click arm off the teeth, the handle turns back and the bottle goes down.
- **Idea:** a toothed wheel with a springy click arm turns one way only (a ratchet).
- **Honest wording:** the click arm does not lift; the hand does. The card never says that the crane makes lifting easier: with the friction at the nose and the clicks, the push on the handle is smaller than the bottle's weight in only 19.8 % of the simulated homes.

## 2. How it works, and the numbers
The **winder** has a toothed wheel, a drum for the string and a handle, all in one piece. It turns on the post of the **base**; the **pin** keeps it on. The **click arm** is a thin strip of the base. Lifting, the gentle side of each tooth pushes it aside, and it springs back: click. Turning back, the steep side stands against its tip.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**; the friction, tape and hand values are assumed.

**4000 simulated homes** (water, bottle, friction of string and plastic, string thickness, layers on the drum, stiffness, printer variation, play, where the child stops, tape, the child's hand, all varied at once):

| arrangement | result |
|---|---|
| **the card: click arm on the teeth, handle let go** | the bottle stays in 100 % of homes; it sinks 0.4 to 6.9 mm (middle 3.6) |
| click arm held off the teeth | goes down in 100 %; also in 100 % with all friction doubled, and in 99.9 % with an empty bottle |
| a click arm made 1.5 mm too far out | not enough tooth behind it in any home: the test fit finds this |
| base only laid on the table | under 1.5 times the needed reserve against lifting in 100 % |
| base with two strips of tape | that reserve in 100 % |

100 % holds inside the assumed ranges; it is not a promise. The grown-up does the whole test once the day before.

- One turn: 12 clicks, 80 to 94 mm (first layer 83 mm). Two turns, 24 clicks: about 17 cm (16 to 19 cm). One click: 7 to 8 mm.
- Push on the handle: 1.4 to 3.2 N, a light push.
- Tooth behind the tip of the arm: 2.25 mm, 1.72 mm at its worst.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | puts the winder on, snaps in the pin, turns the handle, counts, guesses, lets go | the same, then the "go further" |
| guess | points at one of three pictures | the same, with a reason |
| go further | | How far can the bottle sink at most? Lift 12 clicks from the towel, read the ruler beside the bottle (bottom of the bottle, eye level with it; one holds the handle, the other reads), divide by 12: about 7 mm. Let go a few times: does it ever sink further? |
| session | about 25 min | about 35 min |

## 4. Reuse of other parts: only the pin standard
Checked against `experiments/MC-1/cad/mc_1.py`:
- Pin: 30 mm long, head 12 mm (line 35), made for a 6 mm gear and a 4 mm board. Too short here, and its head would slip through the winder's bore. The card's pin is its own part, 30.1 mm long with a 17.6 mm head; diameter 8.0 (line 31), hole fit 0.20 (line 34), flat 2.6 (line 36) and bulge 0.35 (line 38) are imported.
- Knob: 6.0 mm slip peg, 4 mm long (lines 63 and 65); it may pop out. Not used: the handle is one piece with the winder.

A family that has not done MC-1 needs nothing from it.

## 5. Steps (the same for both ages)
1. **Grown-up:** tape the base down at the table's edge, only the nose sticks out.
2. The bottle stands on a folded towel on the floor below the nose; its string is tied to the winder.
   The winder waits beside the base.
3. **Child:** hold the click arm out by its tab, lower the winder onto the post. Easier: the grown-up holds the tab.
4. **Child:** push the pin in until it snaps. Easier: the grown-up pushes.
5. **Child:** lay the string in the groove of the nose; turn until it is just tight. Easier: the grown-up lays the string.
6. **Child:** one hand on the back of the base, the other turns the handle. When the bottle leaves the towel, count 24 clicks (two turns of the handle). Hold the handle. Easier: the grown-up presses on the base.
   **Guess first.** Which of the three pictures?
7. **Child:** let go, hand away. Look at the bottle.
8. **Grown-up only:** hold the handle, turn it a little further the way of the arrow, pull the tab out and keep it out, let the handle turn back slowly until the bottle stands on the towel.

**Who holds what:** step 6 takes both hands of the child, step 8 both hands of the grown-up; the tape holds the base. In step 7 nobody touches the crane.
**It comes apart again:** push the pin up from below, pull it out by its head, lift the winder off. No tool.

## 6. If it doesn't work
The eight rows are in `contract.json`, `failure_rows`: the bottle goes down; the handle will not turn; the winder will not go right down; the pin does not snap in; the bottle stays on the floor; the string leaves the groove; the base slides or tips; the bottle does not go down with the tab out.

## 7. Time
- **Printing:** 1 plate on every bed, about 1.9 h, about 43 g (slicer estimate: 43.0 g, 1.94 h; `release/slicer.json`; sliced on three printer profiles, no print has been made).
- **Grown-up before:** about 20 min, with the whole test once the day before. **Session:** 25 or 35 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| base ×1 | 151 × 85 × 25 | plate with post, guard ring, click arm with its tab, nose with a groove for the string; an arrow shows which way to turn |
| winder ×1 | 59 × 49 × 63 | toothed wheel (12 teeth), drum 24 mm across, handle; a small hole for the string |
| pin ×1 | 30 × 18 × 11 | snaps in through the post and keeps the winder on |

**Variants, quantity 0** (in `fit_variants.3mf`, printed only if the test fit asks): `pin_S`, `pin_L`, `winder_loose`, `winder_snug`.

**Needed, from home:** plastic bottle, 0.5 l, with its screw cap; tap water, about 150 ml; string, 110 cm, 1 to 1.5 mm thick; scissors, for the grown-up; tape, 4 strips of about 10 cm (2 for the trial, 2 for the session); a towel; a firm, level table with free space under its edge.
**Nice to have:** a ruler of 30 cm (9–12); a pencil; a smartphone to film the click arm in slow motion.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Pinch at the teeth, designed out:** a guard ring and the click arm stand round the teeth; every gap is 4.2 mm or less, and the teeth can still be seen from above.
- **Flying or loose parts, designed out:** the handle is one piece with the winder; the pin keeps the winder on.
- **Runaway:** the click arm springs back by itself. Only the grown-up touches the tab while the bottle hangs, with a hand on the handle first. If someone lets go all the same: at most about 2.6 m/s at the handle, 19 mJ in the winder (model).
- **Raised load:** about 170 g (285 g at most), low over a folded towel, never more than two turns (under 20 cm). No feet, hands or heads under it.
- **Tipping:** without tape the heaviest bottle can pull the crane off the table; two strips of tape are a step of their own.
- **Water:** in a bottle with its cap screwed on, not in an open pot. Wipe spills at once.
- **String:** 110 cm; never round a neck, a wrist or a finger; never left hanging from the table.
- **Small parts:** the smallest part is the pin, 30 mm long. No coins, marbles or beads as a load. The bottle's cap is under 30 mm and stays screwed on. All parts, the bottle and broken bits stay out of reach of children under 3.
- **Parts that hold load:** click arm, teeth, post, pin, string, knots, tape. All are in the "Stop if" line.
- No magnet, heat, pressure, blade or battery. The grown-up cuts the string.

## 10. Curriculum
- NGSS: 3-PS2-1 (balanced and unbalanced forces), 3-5-ETS1-3 (tests on a model). Indicazioni Nazionali: Tecnologia (simple tools, how they work), Scienze (forces and movement), Matematica 9–12 (measuring, dividing).

## 11. Licence provenance
CAND-036 (seed SEED-036, "Pulley Crane / Motorized Winch"): no URL in the seed, licence not verified, treated as not allowed. Redesign from concept: no geometry, text or picture copied; no outside number used for the CAD. A ratchet with a springy arm is a well-known public idea; the flat base with its nose, the guard ring, the arm in the plate and the one-piece winder are original. No battery, no motor.

## 12. Needs a human
No part has been made. Still to try on a bench: whether the click is easy to hear; whether the click arm keeps its spring; the knot of a thin string in its hole; two strips of tape on different tables; one grown-up holding the handle and the tab together; the build with a child of 6. The grown-up's test the day before is the check in each home.

## 13. Changes from the prepared spec
- **Flat winch instead of a tower.** The tower with 300 g in front of its foot needed a counterweight. Now the base lies on the table and the string goes over its nose. Three printed parts instead of six, 43 g instead of 60 g.
- **One idea.** The stretch meter and the two handle positions are gone; so is the claim that the crane makes lifting easier, which the model does not support.
- **New question:** let go of the handle. The click arm is never fitted the wrong way round: it is part of the base.
- **Guard ring instead of the guard disc.** It keeps fingers out just as well, and the child can see the teeth work.
- **Own pin, own handle,** no part from MC-1.
- **A capped bottle with 150 ml of water** instead of an open pot with 300 ml under cling film.
- **Kept:** the grown-up lets the load down.
- The story sections went out. `content/MC+1/premise.md` belongs to the old story and is not used by a card.
