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
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 1.9
filament_grams: 30
source_candidates: [CAND-144]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+5: The Floating Tower (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
Two plastic frames, both the same, and four strings make a tower. The top frame touches nothing solid: only strings join it to the base. Then the string at the dot is slid out, and the child sees what the top does.

- **Question:** The top stands on four strings. What if the string at the dot goes?
- **One thing changes:** the outside string at the dot, in or out.
- **Answer:** the top tips right over, away from the dot, until a leg end lies on the table. It still hangs on the middle string.
- **Idea:** a string can only pull. The short middle string pulls the top up. The three outside strings do not hold it up: they pull its legs down, and that stops it tipping.
- **Honest wording:** nothing really floats. Every pull is passed on by a string to a frame, and the base stands on the table. The frames are pushed and bent a little.

## 2. How it works, and the numbers
The **base** stands on the table; its arm reaches up and in to the middle. The **top** is the same frame upside down; its arm reaches down to the middle, below the tip of the base's arm. The **middle string** hangs the lower tip from the upper one. The **outside strings** join the leg ends. When the middle string is pulled, the top rises until the three outside strings are tight. All three have a pen mark at the same length, so the top comes out nearly level by itself: only one string has to be pulled tight.

Model: `model.py` (a stiff top on strings that only pull, rest position of lowest energy), results `expected.md`. All are **model estimates, not bench-tested**.

**400 simulated homes** (string stretch, pen marks and knots up to 3 mm off, string thickness, pull, up to 3 mm slip of the middle string, table out of level, weight, both ways of turning the top, all varied at once):

| arrangement | stands (lean under 10°) | looks level (under 5°) | tips over |
|---|---|---|---|
| **the card: outside strings at a pen mark, middle string pulled tight last** | 100 % | 90 % | 0 % |
| all four strings cut and tied to length first, nothing pulled tight | 99 % | 83.8 % | 0 % |
| the card's way, but the middle string slips by 10 mm | 0 % | 0 % | 75.8 % |
| all tight, then the outside string at the dot off | 0 % | 0 % | 100 % |
| all tight, then the other outside string without an arm off | 0 % | 0 % | 100 % |
| all tight, then the outside string at the top's own arm off | 99.8 % | 87.2 % | 0.2 % |
| only the middle string | 0 % | 0 % | 100 % |
| string at the dot off the base, a marker hangs from it (9-12) | 100 % | 86.5 % | 0 % |

- Height 111.7 mm (108 to 113 in nine of ten homes); clear air between the arm tips 26.3 mm.
- The top tips by about 75° before a leg end lies on the table. Its solid parts do not touch the base on the way (CAD, both ways of turning the top).
- **Why the dot:** each frame is heavier on the side of its arm. Without the outside string at the top's *own* arm the top can still stand, because the arm's weight pulls that side down. So the card names one string, and the dot marks it: it is on a leg without an arm.
- What matters most is that the middle string does not slip: at 10 mm of slip the tower no longer stands. The model does not know a child's hands, so the grown-up builds the tower once the day before.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | slides in the strings, pulls the middle string, guesses, slides out the string at the dot | the same, then the "go further" |
| guess | points at one of three pictures | the same, with a reason: "Which way does that string pull?" |
| go further | | Can the top stand without that string going to the base? The string still hangs from the top's leg. The grown-up holds the top still; the child tapes a capped marker at its middle to the string, halfway up, so that it hangs free. Let go: the top stands. The weight pulls the leg down, just as the string did |
| session | about 30 min | about 40 min |

## 4. Reuse of other parts: none
The prepared spec used MS-1 blocks as loads. Checked against `experiments/MS-1/cad/ms_1.py`, lines 87 and 88: there are 8, 31 mm across and 2.4 mm thick, and `experiments/MS-1/cad/print_notes.md` gives 2.0 g each. Five weigh about 10 g: no load test. No part of another station is needed. The taper of the slits is the one of `experiments/AC+1/cad/ac_plus_1.py` (`SLIT_TOP`, `SLIT_END`), here open at the end.

## 5. Steps (pages 4-5; the same for both ages)
1. **Child:** slide the three outside strings into the leg ends of one frame, knot in the hollow. This frame is the base; it stands with its arm up.
2. **Grown-up:** tape two legs of the base to the table.
3. **Child:** slide the middle string into the arm tip of the other frame, knot on the outer side.
4. **Grown-up:** turn that frame upside down and hold it over the base. The two arms are over different legs, the upper frame comes in from the side, so that its tip goes under the base's tip.
5. **Child:** slide each outside string into the leg above it, pen mark at the slit.
6. **Grown-up:** steady the top with one hand, but let it rise; the other hand presses the base down. **Child:** gently pull the middle string up along the tip of the base's arm. The top goes up. Stop when all three outside strings are tight, then slide the string into the slit.
7. **Hands off the strings, faces away, let go.** The tower stands, and only strings hold it. Find the dot on the top.
   **Guess first.** Which of the three pictures?
8. **Test:** the grown-up holds the middle of the top quite still, the other hand on the base. The child slides the string at the dot out of the base. Easier: they swap, then the grown-up holds the top again.
9. Hands and faces away. 3, 2, 1: the grown-up lets go.

**Why the grown-up holds and lets go:** so that nobody can say the child's hand knocked it over.
**It comes apart again:** every string slides out towards the open end of its slit. Nothing clicks.

## 6. If it doesn't work
| sign | do |
|---|---|
| the top leans more than a little, and an outside string hangs loose | the middle string has slipped, or one outside string is too long: the grown-up holds the top; slide in each outside string until it jams, pen mark at its slit; then the grown-up steadies the top and lets it rise, and the middle string is pulled gently up until all three outside strings are tight, then slid in |
| the top tips over as soon as you let go | a string is loose: the same cure |
| a string slips in its slit | slide it in further; if it still slips, the grown-up winds the loose end once round the leg or arm and slides it into the slit again, or takes a thicker string, up to 1.2 mm |
| a string will not go into a slit | a grown-up clears plastic out of the slit or takes a thinner string |
| the base rocks | a knot is not in its hollow: push it in; if it is too big, a grown-up ties a smaller one |
| the arms touch or are in each other's way | the grown-up turns the top by one leg: the two arms are over different legs, and the tip of the top is under the tip of the base |
| the top still stands without the string | the wrong string is out: it must be the one on the top's leg with the dot (when the dot is over the base's arm, its lower end is on a leg with an arm); the grown-up holds the top, the wrong string is slid back in, then the string at the dot is taken out |
| 9–12: the top tips although the marker hangs on it | the marker is too light or lies on the table: take a heavier one, and tape it halfway up the string |

## 7. Time
- **Printing:** 1 plate on a large bed (2 on a small one), about 1.9 h, about 30 g (slicer estimate: 30.1 g, 1.86 h; `release/slicer.json`; sliced, no print has been made).
- **Grown-up before:** about 20 min, with one build the day before. **Session:** 30 or 40 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| frame ×2 | 119 × 104 × 83 | flat star with three legs and an arm; four slits for string; a hollow for the knot under each leg end, its roof like a tent (46°, no bridge in the print); a dot on one leg |

**Needed, from home:** string, 0.7 to 1.2 mm thick, 4 pieces of 30 cm; scissors, for the grown-up; a ruler; a marker with a cap; tape, 4 strips of about 5 cm; a firm, level table.
**Nice to have:** a smartphone to film the test in slow motion; a pencil to draw what the top did.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no loose pins or blocks (the prepared spec had six pins); no load that can fall; no magnet, water, heat, pressure or launched part. The strings are short pieces of 30 cm. The arm tips are blunt, 10 mm wide, with rounded corners.
- **String:** never round a neck, a wrist or a finger. The grown-up cuts it; the scissors are away before the child joins.
- **Arm of the base:** it points up, 83 mm high. Nobody bends over it with their face; nobody leans or presses on the tower. An arm can break at a sideways push of about 27 N (model estimate) and leave a sharp edge.
- **Falling top:** about 15 g, from 11 cm. Hands and faces are away before the grown-up lets go.
- **Small parts:** each frame is about 12 cm across; nothing from home is under 30 mm; the marker keeps its cap on. Frames, strings, marker and broken bits stay out of reach of children under 3.

## 10. Curriculum
- NGSS: 3-PS2-1 (balanced and unbalanced forces), 3-5-ETS1-3 (fair tests on a model). Indicazioni Nazionali: Tecnologia (structures, pull and push), Scienze (forces and balance).

## 11. Licence provenance
CAND-144 (seed SEED-144): "Triangle Tensegrity Structure", title only, no source page; nothing read beyond the title. Redesign from concept: no geometry, text or picture copied; no outside number used for the CAD. A top held up by strings alone is a well-known public idea; the star frame, the open slits, the hollows and the order of building are original.

## 12. Needs a human
No frame has been made. Still to try on a bench: does every string hold in the slits, and how far does the middle string slip back; the build with a child of 6; whether the top always tips as far as the CAD says; the lightest marker that works; the push that breaks an arm. The grown-up's build the day before is the check in each home.

## 13. Changes from the prepared spec
- **Three-legged open stars instead of solid triangles,** each in one piece: no two halves, no dovetail. The triage found the old shape far too heavy; now 30 g and 1.9 h (slicer).
- **One part, made twice,** instead of two frames in halves and six pins. Strings jam in slits, as in AC+1: no small part is left.
- **Order of building turned round:** the outside strings are set to a pen mark first, then one middle string is pulled tight. Before, the middle string was tied to length and three outside strings were adjusted one by one.
- **New question:** one outside string, in or out. The old test (only the middle string) asked for three strings at once.
- **The block load test and the pluck test are gone;** five blocks weigh about 10 g. The 120 mm gauge mark is gone.
- **9–12:** a hanging marker does the string's job.
- The story sections went out.
