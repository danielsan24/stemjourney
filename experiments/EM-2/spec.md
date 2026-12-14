---
exp_id: EM-2
code: EM-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Which Way is North?"
tier: core
week: 40
arc: 6
row: R05
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.0
filament_grams: 64
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-323]
licence_provenance: redesign-from-concept
status: spec
---

# EM-2 — Which Way is North?

Stage 1, build run 8 (worker s1-r8-EM-2). The prepared spec (batch 7) is kept at `scratch/EM-2/s1-r8-EM-2/spec_prepared.md`; changes are listed in §16.

Pages: 14 (page ladder: adult 394.9 mm, instructions 727.1 mm)

## 1. Concept
A steel paper clip stroked one way with a magnet becomes a weak magnet; floating on water it can turn freely, and the Earth's magnetic field turns it back to the same north–south line every time.
- **One variable:** the strokes. Float A's clip gets 30 one-way strokes with the wand; float B's clip gets none (the control). Everything else is the same (clip size, float, bowl, water).
- **6–8:** the stroked clip always turns back the same way; the plain one stays wherever you turn it.
- **9–12:** stroking lines up the tiny magnetic regions in the steel, so the clip keeps a north-seeking end; the Earth is a huge, weak magnet, and on water (almost no friction) its pull turns the clip into the north–south line. A strong magnet close by (the wand, 28 cm or nearer) beats the Earth's pull. It points to magnetic north, within a few degrees of true north in Italy.

Science note (judge M): targets "a compass points at the North Pole itself", "any metal points north" (the plain clip does not pick an end) and "the magnet makes it point at the magnet" (only when close).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | strokes float A 30 times (the grown-up may hold the float), floats it, gives half-turn nudges, tries float B, brings a steel thing near | the same, plus three readings in degrees for each float and the middle one, and a distance test with steel things |
| reading | read-aloud by the adult | reads alone |
| prediction form | pick a picture: spins round / points at the wand / turns back the same way | sentence + reason: "after a half-turn nudge, float A will…" |
| choice (changes what the child sees) | which steel thing (spoon, tin lid, 30 mm or bigger) to bring near: float A turns towards it | which steel things to try and at which distances (30, 20, 10 cm on a ruler); writes what float A did at each |
| why-it-works | contrast picture (float A turns back, float B stays) + ≤ 2 sentences | Claim–Evidence–Reasoning with their readings, the control float and the cause sentence |
| show someone | asks someone to give float A a half-turn nudge and shows them it comes back | explains why the wand had to go on the shelf |

## 3. Pedagogical devices used
- **POE** (MS-1), **5E** spine, **CER** (9–12).
- **Productive failure:** the wand left next to the bowl; the stroked clip points at the wand (model: clear). Try-it-first: step 7 lets the reader hit it before Teo's panel (page 11). Recovery only in the If-it-doesn't-work box and the Story Return.
- **Control:** float B (DY-4, BI-3 habits).
- **Middle of three** (9–12; introduced earlier in the year) with a worked example on page 9 (lesson 88, test 15).
- **Dialogic prompts:** "What is close to the bowl?", "What did float B do?", "How do we know which end is north?"
- **Difficulty re-rating (P5.5 scale):** stays 1: no skill of the core task is new; each one was taught by an earlier Core episode.
  - Sliding the magnet wand flat along a surface, one way, slowly (the stroke): EM-1 The Invisible Pull Maze (adventure 21), steps 6 and the card check ("Hold the wand three dots up, flat on the card. Slide it slowly"). Here the same slide runs along the clip, and the grown-up may hold the float ("hard to hold?").
  - Reading a printed angle in degrees: OP-2 Infinite Patterns (adventure 14), the slot numbers are angles in degrees. The 10° rim ticks are 9–12 only, with a worked example on page 9.
  - Three tries and the middle one: EM-1 (adventure 21) and the skills thread before it.
  - A control that gets no treatment: DY-4 The Stubborn Spinner (adventure 23).
  The half-turn nudge is one finger push, shown in step pictures 12 and 17.

## 4. Builds on
- **EM-1:** the magnet wand (the year's one magnet, sealed in), "magnets pull steel through card", "the pull gets weak quickly with distance" (used here: the wand on its shelf, 2 m away). Recall sentence (page 5): "Teo remembers: the wand can pull steel without touching it."
- **Next Core station:** PL-1 Draw the Shake (station 32). Next Pull on page 12/13.
- Stations from `tools/ids.py`: EM-2 = 31, next = 32.

## 5. Episode premise
`content/EM-2/premise.md`. Story need: Signora Ines's signpost arm must point exactly north in the fog; only float A's line gives it (page 12). Setups: the signpost and "the sea is to the south" (page 4), the weathervane on the chimney (page 4, before Mira's guess), the wand on its high shelf (page 5).

## 6. Answer, guesses and give-aways
- **Answer:** after every half-turn nudge, stroked float A swings back to the same north–south line (the same rim mark, within one 10° tick); plain float B stays wherever it is turned; with the wand close, float A points at the wand instead.
- **Give-away words** (`answer.tokens`): "turns/swings back to the same", "points north", "north–south line", "float B stays", "points at the wand" before page 11.
- **Neutral names:** float A, float B, the dot end, rim marks. No part name states the result.
- **Guesses (page 6), surface reasons, the right guess does not explain the mechanism:** Teo: spins round and round, "water is slippy" (wrong). Pia: points at the wand, "the wand made it magic" (wrong with the wand on its shelf; true only close up). Mira: turns back the same way, "like the weathervane on the chimney" (right; analogy, no mechanism).

## 7. Measurement procedure (9–12)
Reference: the bowl does not move during a set of three tries. Tool: the rim ticks every 10° (N = 0°). The child turns the float half a turn with one finger, lets go, waits until it is still, reads the tick next to the dot (to the nearest tick), three times; puts them in order and takes the middle one. Float B the same. Distance test: ruler (Nice to have; without one, "a hand away, two hands, three hands").

**Expected-result model** (`experiments/EM-2/model.py`, `expected.md`; modelled, not bench-tested):
- Stroked clip (50 mm, nominal): moment 3.5 mA·m² (1.7–8.5), turning push at 90° 82 nN·m (41–195) against stray pushes 1–8 nN·m: returns after a half turn **clear in 100 % of 4000 simulated homes**.
- Spread of three resting readings, reading noise included: **within 20° (one tick either side) clear in 86.8 %, marginal 12.1 %, not visible 1.2 %** (under 5 %: allowed). The booklet asks only "the same mark, give or take one tick".
- Clip size edge: a 30–33 mm clip (40 mm of wire along the axis, 0.8 mm) at the worst corner (weak remanence, strong strays) returns with margin 1.8 × (marginal) and spreads up to 66°; at nominal it returns 12 × and spreads 9°. A 50 mm clip at worst: 4.1 ×, 28°. Judgement call: allow 30–55 mm (the household range; every clip ≥ 30 mm for the small-parts rule); the help row "points anywhere → 30 more strokes" covers the weak corner. Clip sizes measured: not measured (standard 28–33 mm and large 45–55 mm clip sizes, assumed).
- Plain clip: the moment the Earth's field induces has no preferred end, so after a half turn it stays turned round in every home. Risk: a clip that was already near a magnet may also turn back; help row "float B turns back too: a real result".
- **Planned failure, modelled:** the wand next to the bowl (15 cm) makes 75–150 µT against the Earth's 23 µT: pulls float A off by 81° (over 45° in 93 % of homes with the wand 5–25 cm away, marginal 7 %, never not visible). On the shelf at 2 m: 0.16° (clear, under 3°, in 100 %). Equal pull at 28 cm. The story pattern (Pia right only close up) holds over the whole range.

## 8. Bill of materials
**Printed parts** (planned; CAD and `cad/check_mesh.json` confirm; light tier, ≤ 65 g planned)

| name | function | size (mm) | planned | smallest dimension class |
|---|---|---|---|---|
| bowl | open bowl Ø 120 inside, 1.4 mm wall, 1.2 mm floor (solid with stock settings: watertight); raised fill ring inside (top of the ring = about 200 ml, 17.7 mm deep); raised centre ring Ø 20; rim rose on a top flange: ticks every 10° cut 0.6 mm, wider ticks at N E S W, letters N E S W cut 0.6 mm (4.5 mm tall) | Ø 138 (rim) × 23 | 49.9 g, 1.50 h | ≥ 30 mm |
| float A | open round dish (floats like a boat; no windows), a 58 × 12.5 mm channel between two rails and two end stops for one whole clip 30–55 mm, a raised arrow beside it towards the dot end, the dot end a block up to the rim with a dot cut into its top (on the clip axis), raised letter A | Ø 66 × 6 | 7.4 g, 0.31 h | ≥ 30 mm |
| float B | the same with letter B | Ø 66 × 6 | 7.4 g, 0.31 h | ≥ 30 mm |

Total 64.2 g, 1.95 h, 1 plate (stage 2A, `cad/check_mesh.json`, model estimates, not sliced). Per-part hours are the volume model at 20 % infill with a 0.1 h start each (`check_mesh.json` parts: 1.50 + 0.31 + 0.31 h); the total is the stock-settings estimate (15 % infill, one job: 1.80 h) + 0.15 h for the plate = 1.95 h, the one total used everywhere. Light tier with 10 % headroom under 72 g. Shrink pass: 73.8 g (Ø 144 flange, 2.0 mm wall, 250 ml at 22 mm, raised rose) → 64.2 g (cut rose, Ø 138 flange, 1.4 mm wall, water 200 ml at 17.7 mm); no mark or load path in thin material. A1 mini: native fit (largest part 138 mm). The prepared stroking guide is removed (§16).

Judgement calls (stage 2A): water 250 → 200 ml (the bowl walls 4.4 mm lower; the float needs 2.7 mm); no "not for food" text on the base (the stroke font has no O or D: the line stays in the Grown-up check); no 45° ticks (they are off the 10° grid); no windows in the floats (an open dish must be closed to float); no grip ribs (the tape holds the clip; ribs would tilt it); float Ø 50 → 66 (a 58 mm channel must fit inside the dish).

**Reused:** the magnet wand from EM-1 (120 × 32 × 10.5 mm, one Ø 25 × 5 mm magnet sealed inside, closed at the print pause).

**Home kit, by what it is and its size (HUMAN_DIRECTIVES 31), all in HOME_KIT:**
- Needed: paper clips: 2 steel paper clips, 30 to 55 mm long, the same size, plain or plastic-coated (check: the wand lifts one clip from the box, float A's; float B's clip never touches the wand). Check before the session: lay a clip on the float's channel; it must lie between its ends.
- Needed: water, about 200 ml (to the top of the fill ring); the measuring jug or any jug.
- Needed: tape, about 2 cm wide, 2 strips of about 6 cm.
- Needed: a tray or a tea towel under the bowl (kitchen; spills).
- Nice to have: journey map A3 or 2 × A4 (circle 31); coloured pencils or felt pens; a ruler (9–12 distances; fallback: hand widths); a pencil (to write the Logbook; or say it aloud).
- Needed: a yoghurt pot (keep the parts).
- Needed: a steel spoon or tin lid, 30 mm or bigger, that the wand pulls (step 21; no sharp edge or point).

**Top-up: none.** The magnet is EM-1's (already counted). The ledger stays at EUR 32.70 of 40 (run 8).

## 9. Safety table (GUIDANCE §7, quoted)
| item | class | notes |
|---|---|---|
| bowl, float A, float B | ≥ 30 mm | thin float edges: check before every session |
| paper clips 30–55 mm | ≥ 30 mm, and taped in their floats by the grown-up | never bent or straightened (sharp ends) |
| wand (EM-1) | ≥ 30 mm, magnet sealed inside | the one magnet; 10 cm from phones and cards; implants |
| water 200 ml | open bowl on a tray | spills, slips, not for drinking |
| steel spoon or tin lid | ≥ 30 mm | home item |

- §7.1, word for word: "**Magnets:** at most one magnet per build; it is either at least 25 mm in one dimension (large enough not to be swallowed, so it may be handled loose) or fully glued inside a printed cavity. Even when one session uses more than one build, never more than one loose magnet is out at a time — two loose magnets can snap together through skin if swallowed." Applied: the wand is the only magnet out.
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult". Applied: clips are ≥ 30 mm and taped in by the grown-up; no tools.
- §7.1 pressure, batteries, heat, chemicals: none.
- §7.3 lines in the Grown-up check: test objects ≥ 30 mm; check before every session; younger children in the house (names "a snapped edge of a float"); who does what; spills ("wipe spills at once", wet floor, tray); stop condition ("Stop if the bowl leaks, a float or the wand cracks, or a clip comes loose from its tape"); story-world hazard (roof terrace: never on a roof, balcony or window sill); clean-up (water into the sink; parts kept for a later station; broken bits in the bin).
- Orchestrator's limits, not GUIDANCE: 10 cm from phones and cards; pacemaker or other implant (kept from EM-1).
- Session lines: supervision, inspect, bin broken bits (pages 2–3).

## 10. Failure table (symptom → cause → recovery; no blade, no outside tool)
| symptom | cause | recovery |
|---|---|---|
| float A points at the wand (designed) | the wand is close (28 cm or nearer) | the wand on its shelf, 2 m away or more |
| float A points at a radiator, a table leg or a speaker | nearby steel or a magnet | move the bowl 2 m from steel and phones |
| float A points anywhere and stays turned | too few strokes, or strokes both ways | 30 more strokes, always the same way, lifting the wand high |
| float B turns back too | clip was near a magnet before | a real result; write it; keep the wand away from float B next time |
| float sticks to the bowl's side | water low, edge pull | fill to the fill line; lift it back to the middle |
| float tips or sinks | clip not along the arrow, tape lifted | lift out, dry, press the tape flat |
| bowl drips | print not watertight | stop; water into the sink; wipe; a new bowl is printed before the next session |
| clip comes loose | tape lifted | stop; clip in the pot; the grown-up re-tapes it |
| a float or the bowl cracks | thin wall broke | stop; bin the small piece; reprint before the next session (reprint changes this fault) |

## 11. Who holds what (load_steps)
No loaded or moving part: the wand pulls on the clip while stroking. Step 2–5: the child (or the grown-up) holds float A flat with one hand; the child strokes with one hand. Step 7: hands out of the water once the float is in. No job needs more than two hands.

## 12. Science statements (verbatim for the script; Stage 2A checks)
1. "Stroking the clip one way, again and again, turns it into a weak magnet." (true for float A, false for float B)
2. "The Earth is a huge, weak magnet. On water, the clip can turn easily, so the Earth turns it into the north–south line." (true for float A with the wand far; false with the wand close)
3. "Close by, a strong magnet turns the clip harder than the Earth does. Then the clip points at the magnet." (true for the wand at 28 cm or nearer)
Model checks: statement 3 ↔ r_wand_equal = 28 cm; "2 m away" ↔ defl_far = 0.16°; "same mark, give or take one tick" ↔ spread_3 = 4.2° nominal, ≤ 20° in 86.8 % of homes.

## 13. Glossary (one child word; banned synonyms)
- **stroke(s)** — banned: rub, scrub, wipe, magnetise (in child text before page 11)
- **float** — banned: boat, raft, disc
- **dot end** — banned: tip, needle, pointer
- **half-turn nudge** — banned: spin, twist, flip
- **rim mark / tick** — banned: notch, line
- **the plain float** (float B) — banned: control float (6–8 text), dud

## 14. Page skeleton (`tools/page_skeleton.py`, `scratch/EM-2/s1-r8-EM-2/skel.md`)
| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 215.5 | 51.5 | 19.3 | yes | met |
| 3 | 179.4 | 87.6 | 32.8 | yes | met |
| 7 | 198.1 | 68.9 | 25.8 | yes | met |
| 8 | 186.7 | 80.3 | 30.1 | yes | met |
| 9 | 142.3 | 124.7 | 46.7 | yes | met |
| 10 | 200.0 | 67.0 | 25.1 | yes | met |

SKELETON OK. Translations run 10–30 % longer; page 2 (51.5 mm free) is the first to watch. Every repeated safety line is printed in full where its step needs it (magnet, spills, wand 2 m).

## 15. Page plan (14 pages)
1 cover: roof terrace in fog, the signpost without arrows, the bowl and two floats; no direction shown. · 2–3 Who's who, parts, Needed, Nice to have, Grown-up check (plan, print, test fit, clips; set-up, magnets, water, supervision, who does what, inspect, stop, younger children, story hazard, clean-up, ask don't tell). · 4 hook: roof, fog, signpost, "the sea is to the south", the weathervane on the chimney; Explorer's Question. · 5 recall; Ines brings the floats; the wand comes down from its high shelf. · 6 guesses + Guess first! box. · 7 Get ready (steps 1–6). · 8 Try it (7–12). · 9 9–12 three tries, worked example, choices, compare with guess, "Stop here! Turn the page only after your last try." · 10 Logbook + If it doesn't work. · 11 comic: Teo's wand by the bowl; answer and why. · 12 Story Return: signpost bolted along float A's line; Next Pull. · 13 map circle 31, show someone, stamp. · 14 Try this too (another day) + page-12 rotation F: finish the compass rose (write E, S, W, draw the clip pointing north).

No back and forth: every safety line a step needs is repeated on pages 7–9; no pointer to an earlier page.

## 16. Changes from the prepared spec
- **Productive failure changed** from back-and-forth rubbing to "the wand left next to the bowl". Reason (LESSONS 58): with an N42 magnet, the last pass of back-and-forth rubbing still magnetises the clip, so the planned failure could look like success in many homes; the wand-near failure is clear in 93 % of homes and never not visible.
- **Control test changed** from "the plain clip points anywhere" to "the plain clip stays turned round after a half turn". Reason: a thin steel clip also lines up weakly with the Earth's field by induction, but with no preferred end; the half-turn nudge shows the difference cleanly.
- **Clips not straightened.** Whole clips 30–55 mm, taped into the floats by the grown-up: no sharp ends, no pliers, every clip ≥ 30 mm and captive.
- **Stroking guide removed:** the child strokes the clip in its float; the float's dot and arrow show the direction. One part fewer, about 8 g less.
- **Two floats** (A stroked, B plain) instead of one float and a loose second clip.
- **Story:** the end of the line is chosen with "the sea is to the south" (set up on page 4) instead of the sunrise memory, and the signpost arm must point exactly north in fog (the experiment gives the exact line).
- Grams 53 → 64 g; hours 1.7 → 2.0 h (stage 2A model estimates). Difficulty unchanged (1).

## 17. Curriculum fit and licence
NGSS 3-PS2-3 (ask questions to determine cause-and-effect relationships of magnetic interactions between two objects not in contact). Science and engineering practices used: planning and carrying out investigations with a control (float B, no strokes); analysing and interpreting data (the middle of three readings, 9–12); constructing explanations (Claim, Evidence, Reasoning, 9–12 Logbook). Indicazioni Nazionali 2012, scienze, traguardi at the end of primary school: the pupil explores phenomena with a scientific approach, observing, formulating questions and hypotheses and checking them with simple experiments; obiettivi di apprendimento (end of year 5): observe and test properties of materials, here the magnetic property of steel against plastic; orientation with the cardinal points (geografia, orientamento: move in space using reference points and the cardinal points). Source CAND-323 (NPS, Scientific American, Scouts Victoria), redesign from concept: no geometry, text or images copied.
