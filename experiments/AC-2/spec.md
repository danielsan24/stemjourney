---
exp_id: AC-2
code: AC-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Stretch a Note"
tier: core
week: 19
arc: 3
branches_from: null
row: R04
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.1
filament_grams: 35
source_candidates: [CAND-246]
licence_provenance: redesign-from-concept
status: prepared
---

# AC-2 — Stretch a Note

Stage 1, run 5 (s1r5-AC-2, 2026-12-04). Everything here is a design estimate: no CAD, no print, no bench test.

Pages: 14 (page ladder: adult 366.5 mm, instructions 708.8 mm)

**What changed from the prepared spec, and why.** The prepared design was a band board with a sliding bridge on a rail, three tuning pegs with click notches and a stop, and box clips (5 parts, about 52 g), bridge lengths 120 / 90 / 60 / 40 mm, and a slack band as the planned failure. It is replaced by **one board and one bridge** (2 parts, about 35 g): a start post, three slots for the bridge at 90, 60 and 30 mm, and two fixed posts (A, B) for the band's far end; the board simply lies on an empty box.
- Judgement call: fixed posts A and B in place of tuning pegs, because a peg needs a ratchet, a stop and three fit variants to hold a stretched band, while a post cannot slip back, limits the stretch by itself, and post B still gives the one-variable tension test (Try this too). Two parts and about 17 g are saved.
- Judgement call: the bridge drops into slots 90, 60 and 30 in place of sliding on a rail, because a slot sets the length the same way every time (the fair test), cannot slide when plucked, and needs no scale reading; the slot number is the length.
- Judgement call: slots 90, 60 and 30 in place of 120 / 90 / 60 / 40, because the board must fit 170 mm, and the model shows 60 against 45 (5 semitones) is clear in only 42 % of simulated homes on one try, while 90 against 60 (7 semitones) is clear in 67 % and 60 against 30 (12) in 100 %; 30 is half of 60, so the 9–12 octave check stays.
- Judgement call: the planned failure is "plucked before the bridge is in" (the band lies on the board: a thup), in place of "the band hooked on loosely", because with household bands of 60 to 90 mm any band hooked across a 120 mm board is already stretched 1.5 times or more, so a slack band cannot be made to happen reliably, while a band lying on the board gives a thup in every home (model). The next build step after Try it 1 puts the bridge in (it is the build, not a hint); why the band needs the bridge (room to wobble) is said only in the If it doesn't work box and the Story Return.
- Judgement call: the box clips are dropped; the board lies on top of any empty box, because clips need a card-thickness range and a fit, and the box only makes the note louder.
- Judgement call: the box is Needed, not Nice to have, because a band on a bare plastic board is quiet, and a quiet note is hard to compare; any empty box works (it does not change the note).
- Judgement call: the tension test moves to Try this too for both bands (it was the 9–12 main test), because the model rates post A against post B only marginal (+4 semitones: clear in 28 % of homes on one try), and the main test must rest on the clear effect.
- Judgement call (stage 2A): posts A and B sit 10 mm either side of the board's middle line (A to the far side, B to the child's side), in place of one line, because in line the band hooked on post B would run through post A; every length stays along the board, and the offset adds 0.35 % to a strand (under 0.1 semitone).
- Judgement call (stage 2A): the numbers and letters are cut 0.6 mm into the board, not raised, because the brief's marks are cut and a cut mark cannot catch the band; the bridge is a 3.6 mm fin printed lying flat (not a 12 mm wedge) so it prints with no supports and its top edge stays within 0.1 mm of each slot number (0.25 for bridge S).

## 1. Concept
A plucked, stretched rubber band makes a note, and the shorter the part that wobbles, the higher the note. **The one variable:** the length of the plucked part, set by the bridge in slot 90, 60 or 30 (mm from the start post to the bridge's top edge).
- **6–8:** The part of the band between the start post and the bridge wobbles when you pluck it; a shorter part wobbles faster, and faster wobbling sounds higher.
- **9–12:** A note is set by how many times each second the plucked part vibrates (its frequency). With the same band at the same stretch, half the length vibrates about twice as often: about the same note, one octave higher, as with the straws in AC-1. Stretching the band more also raises it (Try this too).

Science note (judge M): the band's thickness is deliberately **not** taught as a pitch rule: for bands of the same rubber at the same stretch the thickness cancels out (model physics), and a family cannot set equal tension. Length is the clean variable (moving the bridge changes the stretch by under 1 %). Pitch and loudness are kept apart: the box makes the note louder, not higher.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | hooks the band on, plucks before the bridge (thup), puts the bridge in, plucks at 90, 60 and 30 and marks higher / lower / the same; plays their own tune | the same, plus a written guess for 30 before moving the bridge, the "half of 60" check, and CER |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–3, 6–14, 16–20 (steps 4–5 are the grown-up's; step 15 is 9–12 only) | steps 1–3, 6–20 (steps 4–5 are the grown-up's) |
| prediction form | pick a picture: higher / the same / lower (bridge from slot 90 to slot 30) | sentence + reason: "My guess: at 30 the note will be __ than at 90, because…"; later the guess for 30 against 60 |
| why-it-works | contrast picture (long plucked part with a slow, wide wiggle; short part with a fast, tight wiggle) + ≤ 2 sentences | Claim–Evidence–Reasoning from the results card and the half-of-60 check |
| 6–8 choice (changes the outcome) | step 20: chooses their own order of the three slots and plays their tune; Try this too: chooses the slot for the post B test | chooses the order for their own tune, and the slot for the post B test |
| show someone | plays their tune for someone and asks them to guess first which way the bridge goes for a higher note | explains with the card why 30 sounds like 60, only higher |

## 3. Pedagogical devices used
- **POE:** guess (page 6), pluck and listen (pages 8–9), explain (pages 10–13).
- **CER (9–12):** from the results card and the half-of-60 check, linked to the straws of AC-1 (after the test only).
- **Best Wrong Guesses (since OP-1):** Mira starts to rub out "lower", is asked what it taught her, and keeps it.
- **Productive failure:** the first pluck, before the bridge is in, gives a dull thup (§6). Helper tip: "let it thup, then ask which part of the band is wobbling".
- **Dialogic prompts:** "Which part of the band is wobbling?", "What did we change, and what did we keep the same?", "Is it higher, or only louder?"
- **Fair test and repeated trials (since FL-1):** only the slot changes; the same band, the same small pull, the same place; each pair played three times, one note right after the other.
- **Guess-then-Go**, **trail of discovery stamps:** as before. Fading: Try this too is partly open ("which slot will you test?").
- **Difficulty re-rated: 1 → 1 (no change).** New for this booklet: plucking with a small sideways pull and comparing two notes by ear. Both are easier than skills already rated 1 (OP-2 counting round a circle, AC-1 blowing across a straw). The 9–12 "half of 60" check repeats AC-1's half-length idea; nothing harder is added.

## 4. Builds on
- **Earlier episodes:** AC-1: the air inside a straw shook back and forth to make its note. Here a band does the shaking, and the child finds what sets its note.
- **Skill made here for later:** comparing two notes by ear, higher / lower / the same (AC-3 uses "how often each second"; BI-4 listens through tubes).
- **Prerequisites for an optional entry:** not applicable (Core).

## 5. Episode premise
Signora Rosa sings the Going-up song, three notes that go up, to the little ones every time the lift goes up, and her voice is tired. Could one rubber band play the three notes for her, and which slot goes first? The children print a board with three slots and a bridge to find out what sets a band's note. Full premise: `content/AC-2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model, not bench-tested):** with the bridge in, each shorter setting sounds higher: 90, then 60 (about 7 semitones higher), then 30 (about 12 more). 30 sounds like the 60 note, only higher (about an octave; within 1 semitone of an octave in 94 % of simulated homes). On the box the note is louder than on the table; it is not higher. Post B, the same slot: a little higher (about 4 semitones).
- **Designed expected failure (productive failure):** Try it 1 says "Try it: pluck the band in the middle with a small sideways pull. What do you hear?" before the bridge is in. The band lies on the board and gives a dull thup. Then the build goes on (step 7, the bridge into slot 90) and the band rings. The reason (the band needs room to wobble; the bridge lifts it) is only in the If it doesn't work box and in the Story Return (Teo's thup, page 11).

| symptom | cause | recovery |
|---|---|---|
| A dull thup, no note (designed failure) | band lying on the board, no bridge | keep that result; it needs room to wobble; check it sits on top of the bridge |
| A buzz | one side of the band off the bridge's groove, or a loose bridge rattling in its slot | put both sides of the band in the groove on top of the bridge; loose bridge: fold a strip of paper into the slot |
| A floppy, low note at every slot | band too long (flat beyond mark 90) | a grown-up (one hand on the board, the child's face and eyes away) takes it off post A and puts on a checked band: laid flat, one end touching the start post, its other end between mark 60 and mark 90 |
| The bridge falls over or wobbles (fit: loose; a slight lean is fine) | slot wider than the foot | fold a strip of paper into the slot |
| The bridge won't go in (fit: tight) | slot too narrow on this printer | never force it; a grown-up prints the bridge S before the next session |
| The band slips up a post | band not at the foot of the post | push it back down to the foot of the post, under the post's top |
| Can't tell which note is higher | plucking at different strengths or places, notes far apart in time, loud heard as high | same small pull, one note right after the other, three times; a second listener; louder is not the same as higher |
| A band has a nick or a crack, or snaps | old or damaged band | stop; bin it; the grown-up gives the checked spare |
| A post or the bridge cracks, bends or breaks off | broken part (post root: CAD worst case about 49 N with a short wide band on post B; each post has a root rib towards the bridge: root margin 3.3 at the start post, 4.6 at posts A and B, model estimate, not bench-tested) | stop; take the band off post A first, holding its end; band already off: pick up the band and every broken bit, bin the broken bits; put the parts away; a new part is printed before the next session |

## 7. Time
- **Printing (CAD, stage 2A s2a-r5-AC-2; model estimate, no slicer):** 34.9 g and 1.12 h (`cad/check_mesh.json`), 1 plate on a 220 mm bed and 1 on a 180 mm bed (`dist/print/AC-2/`). Board: plate 168 × 58 × 5 mm with the start post, post A and post B (each an 8 mm neck 9 mm high under a 12 mm cap with a 42° lip; 12.7 mm high; a root rib on the front of each post, towards the bridge, between the band's two strands: 3.2 × 5 × 5 mm on posts A and B, 2.4 × 3 × 3 mm on the start post), three through slots, and numbers 0, 30, 60, 90 and letters A, B cut 0.6 mm deep: 31.9 g, 0.99 h. Bridge: upright fin 44 × 3.6 mm, 21.5 mm above the board, with a foot 4.5 mm deep: 3.0 g, 0.18 h. Bridge S: 3.0 g (printed only if needed).
  - **Print tier: light** (34.9 g / 1.12 h, ≤ 72 g and ≤ 3.6 h): no `Shrink pass:` line needed.
- **A1 mini: native fit** (`tools/cad_check.py`: the board, 168 × 58 × 17.7 mm, is the tightest part, 12 mm to spare; 1 plate).
- **Fits with objects we do not print:** post necks 9 mm high (rubber bands up to 8 mm wide) in the board; posts 8 mm across at 120 mm (post A) and 150 mm (post B) from the zero, along the board (rubber bands with a flat length of 60 to 90 mm); the 12 mm cap's lip over the 8 mm neck (bands up to 2 mm thick). These do not change in an A1 mini version.
- **Family session:** 6–8: 40 min (≤ 45): comic 10, guesses 3, build 5, first pluck and bridge 4, three slots 8, own tune 3, findings 2, map 5. 9–12: 50 min (≤ 60): the same plus the guess for 30, the half-of-60 check and CER (10).
- **Adult prep:** test fit 2 min (right after printing), band check 2 min (the day before), set-up 2 min, clean-up 2 min.
- **Sum:** 6–8: 4 + 2 + 40 + 2 = 48 min, of which the session is 40 (cap 45). 9–12: 4 + 2 + 50 + 2 = 58 min, session 50 (cap 60).

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| board ×1 | lies on the box; start post (the zero), slots 90, 60 and 30 for the bridge, post A (120, 10 mm to the far side) and post B (150, 10 mm to the child's side) for the band's far end, each with a lipped cap; numbers 0, 30, 60, 90 and letters A, B cut into the top | 168 × 58 × 5 (posts 12.7 high) | PLA (posts load-bearing, ≥ 1.6 mm walls) | — (a loose slot: paper strip) |
| bridge ×1 | lifts the band and sets the plucked length; top edge 20 mm above the board, a groove 34 mm wide and 1.5 mm deep for both sides of the band; letter M; goes in either way round | 44 × 3.6 × 21.5 above the board (foot 4.5 below) | PLA | bridge S (foot 0.15 mm thinner, 3.45 mm, letter S) if tight |

**Home kit, Needed** (every item in HOME_KIT, `design/GUIDANCE.md` §5.4, under this name):
- **rubber bands:** 1, about 6 to 9 cm long laid flat (most office bands), at most 8 mm wide, with no nicks or cracks; laid flat, not stretched, with one end touching the start post, its other end lies between mark 60 and mark 90 (band check).
- **cardboard:** 1 empty box (a tissue, cereal or shoe box), laid on its biggest side.

**Home kit, Nice to have:** rubber bands: 1 spare (if one snaps) · pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 16) · coloured pencils or markers (map and page 14) · yoghurt pots (keep the parts).

**The household item that sets the result: the rubber band** (LESSONS 57). Real bands were **not measured**. Its flat length sets how far it is stretched, and so how high every note is, not the steps between slots. The model at both edges of the allowed range: flat length 60 mm: stretch 2.33 at post A (2.79 at post B, the most anywhere), steps +6.8 and +12.2 semitones; flat length 90 mm: stretch 1.56 at post A, steps +6.7 and +12.3 semitones, a ringing note at the nominal threshold (1.4) and floppy only at the strict end (1.6). The family's check: lay the band flat on the board, one end at the start post: its far end must lie between mark 60 and mark 90 (the slot numbers). It is in the Needed row and in the Grown-up check (band check). The width check (at most 8 mm) is against the 9 mm post neck; the box does not set the note.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
Rules applied, quoted from `design/GUIDANCE.md` §7.1:
- "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person." A stretched band can fly off or snap: the posts have tops that keep the band down (a 12 mm cap with a 42° lip over the 8 mm neck: the band's pull presses it into the corner under the lip; `cad/print_notes.md`), the stretch is limited by the posts (at most about 2.8 times, model), and the booklet says "Never aim a band at anyone", "Faces stay above the board, never in line with the band's ends" and "Pluck with a small sideways pull; never pull the band back and let it go". No sharp tools.
- "**No fire, no mains electricity, no heat** beyond warm tap water." Nothing here. "**Batteries:** none." "**Pressure:**" none. "**Magnets:**" none.
- §7.3: test objects ≥ 30 mm (the band is a household object, a choking hazard for under-3s: named in the under-3s line); check before every session; younger children in the house; who does what; stop condition (names the band, the posts and the bridge, every part that holds load); story-world hazards; clean-up and disposal. No water, no tubes.
- No prompt line differed from GUIDANCE §7; no orchestrator's limit was applied. The "faces above the board" and "small sideways pull" lines are this episode's way of meeting "never aimed at a person" for a band that can fly off.

| item | smallest dimension class | inspect each session | pinch / rotating / liquid / load |
|---|---|---|---|
| board (with three posts) | ≥ 30 mm (168 mm); a post broken off is about 13 mm: a broken bit, binned | yes (posts) | posts hold the band, about 5 N, up to about 49 N with a short wide band on post B; a root rib on the front of each post, root margin at least 3.3 (model estimate, `cad/print_notes.md` "Post roots") |
| bridge | ≥ 30 mm (44 mm) | yes (foot) | the band presses it down, about 3.5 N (up to about 36 N, model estimate) |
| bridge S (if printed) | ≥ 30 mm | yes | as the bridge |
| rubber band | household; a choking hazard for under-3s; adult checks it and keeps the spare | yes (nicks, cracks, sticky patches) | stretched: can snap or fly off |
| cardboard box | household, large | — | none |

Session lines: supervision ("stay with your child for the whole session"), inspection (posts, bridge and its foot, band), "A broken bit: bin it straight away". **Stop if** the band has a nick or a crack or snaps, or a post or the bridge cracks, bends or breaks off; take the band off (band already off: pick up the band and every broken bit), and a new part is printed before the next session, never during it. Story-world hazards: Ines runs the printer with the children away; Pia keeps her face above the board when she plucks. Clean-up: band off post A first, holding its end, let it go slack slowly; parts and band kept together out of reach of under-3s; a snapped band and broken bits in the bin.

Who holds what (contract `load_steps`): hooking the band on post A (or B), and taking it off, one hand holds the board (or the grown-up holds it) and the other holds the band end until it sits at the foot of the post; moving the bridge, one hand holds the board, the other lifts the bridge; plucking, one finger plucks sideways, the other hand rests on the board. No job needs more than two hands from one person.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: il suono, le vibrazioni; Musica: "riconoscere … gli elementi costitutivi di un semplice brano" (alto / basso); Matematica: misure, metà e doppio (9–12).
- **NGSS:** 1-PS4-1 (vibrating materials make sound); planning and carrying out investigations (one variable, repeated trials); constructing explanations; 4-PS4-1 (patterns of waves) as a link for 9–12.

## 11. Licence provenance
- CAND-246: University of Edinburgh OpenToolkits, https://blogs.ed.ac.uk/opentoolkits/?p=2595 (licence not verified); Instructables "DIY toy guitar box", https://www.instructables.com/json-api/showInstructableModel?urlString=Diy-Toy-Guitar-Box (author licence, typically CC BY-NC-SA, not verified). Read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** The board with a start post, slotted bridge positions and fixed tension posts is original; the source's scissors step and sound hole are dropped.

## 12. The answer and the story need
- **The answer:** the shorter the plucked part, the higher the note: slot 90, then 60, then 30 goes up, and 30 (half of 60) sounds about the same note as 60, only higher.
- **Give-away list (`answer.tokens`):** "shorter … higher", "longer … lower", "30 is / gives the highest", "90 is / gives the lowest", "90, 60, 30 goes up", "highest at 30". Mechanism phrases (`answer.mechanism_tokens`): "wobbles faster", "vibrates faster", "frequency", "half the length … twice", "octave", "wobbles per second". Part names are neutral: start post, post A, post B, slots 90, 60, 30 (the variable, not the result), bridge. Pictures before page 11 show no note signs that say higher or lower and no wiggle sizes.
- **Story need:** Rosa's Going-up song needs three notes that go up (set up on page 4); only the child's card says which slot plays first, second and third. Resolved on page 12: the children play 90, then 60, then 30, and the Going-up song goes up as the lift does. Without the experiment nobody knows the order.
- **Guess question (page 6):** "Move the bridge from slot 90 to slot 30. Will the note be higher, lower or the same?"
- **Guesses (page 6):** Mira "My guess: lower. 30 is a smaller number." (wrong); Pia "My guess: the same. It's the same band." (wrong); Teo "My guess: higher. Little things squeak!" (right, surface reason; the mechanism is first said on page 12 after the test).
- **Recall sentence (page 5, Mira):** "The air inside a straw shook back and forth to make its note." It recalls that a note comes from something shaking, not the length rule (which is this booklet's answer).
- **Explorer's Question:** "What sets the note of a stretched rubber band?" (9 words, no answer token).
- **Next Pull (page 12):** Coil watches the stairwell lamp swing on its long cord: "What sets how fast a swing goes back and forth?" (towards AC-3, station 17).
- **Glossary:** rubber band, band (not string, elastic); bridge (not fret, stopper, saddle); start post (not hook, peg, nut, anchor); post A, post B (not peg); slot (not notch, groove); pluck (not twang, flick, snap); note (not tone; not "sound" for how high); higher / lower for how high a note is (never louder / quieter, squeakier, deeper); the plucked part (6–8 text, not "vibrating length"); wobble (6–8) / vibrate (9–12) (not jiggle; "buzz" only for the fault); box (not sound box, guitar); board (not base, neck).
- **Set-ups (`story_need.setups`):** "Going-up song", "three notes" (page 4); "90, 60 and 30" (page 5).

## 13. Measurement procedure and expected values
- **One zero for every length:** the middle of the start post (where the band leaves the post). The slot numbers are the distance in mm from the zero to the bridge's top edge, along the board; post A (120) and post B (150) are measured from the same zero; the band check lays the band flat from the zero to the marks 60 and 90 (the slot numbers). Heights are from the board's top face: bridge top edge 20 mm, band at the post foot about 1 mm.
- **What the child compares:** the note of the plucked part, the band between the start post and the bridge. **Start:** slot 90. **Then:** slot 60, then slot 30; each against the one before. **Tool:** the ear; no ruler (the slot numbers are printed). **Who holds:** the board lies on the box; whoever moves the bridge or hooks the band holds the board with the other hand, or a grown-up holds it. **Who reads (listens):** the child, ear about 30 cm from the board, face above it, never in line with the band's ends (contract measurement `ear_distance`); a second listener if not sure. **Pluck:** in the middle of the plucked part (45, 30 or 15 mm from the zero), a small sideways pull, the same each time. **Written or said:** higher / lower / the same on the results card; three plucks per pair.
- **Expected values (Grown-up only, page 10, upside down):** each shorter setting higher (90 → 60 about +7 semitones, 60 → 30 about +12); 30 about the same note as 60, one octave higher; no note before the bridge is in; post B a little higher. Stage 2A writes the slot distances (`slot_90`, `slot_60`, `slot_30`), the bridge height and the post distances into `cad/oracle.json` from the CAD.
- **Expected-result model:** `experiments/AC-2/model.py`, `experiments/AC-2/expected.md`. **Effect size modelled, not bench-tested.** Assumptions (all "assumed, not measured"): rubber modulus 1.0–3.0 MPa, density 950–1250 kg/m³, band flat length 60–90 mm, friction mismatch on the bridge ±10 % of the tension, a child's pitch error 0.7–3.0 semitones (nominal 1.5), pluck swing 2–8 mm, least stretch for a ringing note 1.25–1.6. Zero for every length: the start post's middle.
  - 90 against 30 (both bands): +19.0 semitones, ratio 12.7, **clear**; homes 100 % clear.
  - 90 against 60 (the smallest step, both bands): +6.8 semitones, ratio 4.5, **clear**; homes 67.2 % clear, 32.8 % marginal, 0.0 % not visible (one try); heard the right way 99.6 % on one try, 100 % best of three (the fair test). Worst corner (+5.8 st, pitch error 3.0): marginal (reported; not a stop under HUMAN_DIRECTIVES 25).
  - 60 against 30 (9–12, half the length): +12.3 semitones, ratio 8.2, **clear**; homes 100 % clear. Within 1 semitone of an exact octave in 94.3 % of homes, within 0.5 in 55.7 %: the booklet says "about the same note, only higher".
  - Try this too, post A against post B at slot 60: +4.0 semitones, ratio 2.7, **marginal**: homes 28.1 % clear, 56.0 % marginal, 16.0 % not visible on one try (right way 95.4 %, best of three 98.7 %). Marginal because rubber gets only a little tighter for 30 mm more stretch within the 168 mm board; it is a Try this too, not the story's result, and the expect box says "a little higher; some children hear it as the same".
  - **Planned failure (LESSONS 58):** plucked before the bridge is in, the band lies on the board (about 1 mm up) and a pluck swings it 2–8 mm: it rubs the board in every home and over every assumption (a thup). With the bridge in, the plucked part's middle is 10.5 mm up and clears by 2.5 mm even at the biggest swing: a ringing note. Failure against fix: clear in 100 % of homes; the story pattern (Teo plucks first, thup; Pia sees the band lying on the board) holds over the whole range.
- **Household item that sets the result:** the rubber band (§8): not measured; both edges of the allowed range run through the model with the same verdicts; the family's check is the band check.

## 14. Page plan
14 pages (`tools/booklet_format.py AC-2`; page ladder decision in `experiments/AC-2/pages.json`). Reading order, every block required unless marked.
1. Cover: title, the board on a box in the stairwell with a hand plucking (no note signs), Explorer's Question, bands, difficulty 1, 40 / 50 min, about 1.1 h and 35 g, builds on AC-1.
2. What you need: who's who; parts (board ×1, bridge ×1); Needed; Nice to have. Grown-up check: Plan (Essential up to page 13; pause after the first note at slot 90; times); the day before: printing, print pack, clear the prints; test fit (every slot), no force, reprint before next; band check and the spare.
3. Grown-up check, continued: set-up; supervision; You do / The child does; the band can snap or fly off, faces above, small sideways pull, never aim, hands for hooking; check before every session; bin broken bits; Stop if; under-3s (rubber bands); small parts; story hazards; clean-up (band off post A first); keep the parts; Ask, don't tell (guess prompt, smallest hint, explain first, link back to the straws, next-day recall).
4. Panels 1–4: the lift goes up, Rosa sings the Going-up song (three notes that go up), her voice is tired; can one band play it?
5. Panels 5–8: Hum Room, everyone named, recall (Mira), Ines prints the board with slots 90, 60 and 30 and the bridge.
6. Panels 9–12: the guess question, three guesses, Guess-then-Go, hand-off; Guess first! box.
7. Build it: supervision, snap, faces, pluck and aim lines (repeated); parts strip; steps 1–5 (box, board, band on the start post, hold the board, band on post A); the three slots note.
8. Try it 1: faces and pluck lines (repeated); step 6 (Try it: pluck before the bridge), step 7 (bridge into slot 90), step 8 (pluck the plucked part; say or write); If it doesn't work (9 rows, the stop rows among them).
9. Try it 2: faces and pluck lines (repeated); how to listen (ear about 30 cm); fair test (three times); steps 9–16 (90, 60, 9–12 guess for 30, 30, up and back, own tune); results card.
10. What did you find? (which slot, not sure yet); Rosa's Going-up song order; 9–12 Logbook (half of 60, CER); What to expect (upside down). Optional (priority 1): the contrast picture.
11. Panels 13–16: Teo's thup (band on the board), Pia puts the band on the bridge, 90 then 60 then 30, Mira keeps her wrong guess.
12. Panels 17–20: the Going-up song for Rosa (90, 60, 30) in the lift, Teo's and Mira's why, louder is not higher (the box); Next Pull (the swinging lamp).
13. Congratulations, circle 16, trail to 17; the science of a stretched band (two diagrams, why for 6–8 and 9–12); Try this too: choose your own tune (6–8 choice), post B at a slot you choose (both bands), with its own safety lines repeated ("Keep your face above the board, never in line with the band's ends", "Pluck with a small sideways pull; never pull the band back and let it go", "Hold the board with one hand. With the other, move the band end from post A to post B"); Show someone.
14. Stretched strings in everyday life (4 tiles); activity S (PAGE12_ROTATION row 16): spot the differences between two concerts.

No text sends the reader back: every safety line a step needs is repeated on pages 7, 8, 9 and 13; the help box sits on page 8 with Try it 1; the results card is on page 9 and page 10 asks only for the order.

**Measured page fit** (`tools/page_skeleton.py scratch/AC-2/s1r5-AC-2/skel.md --numbers 2,3,7,8,9,10`, draft with every required and safety line at full type size):

| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|---|
| 2 | 214.3 | 52.7 | 19.7 | 1 | yes | met |
| 3 | 152.2 | 114.8 | 43.0 | 1 | yes | met |
| 7 | 201.6 | 65.4 | 24.5 | 1 | yes | met |
| 8 | 197.5 | 69.5 | 26.0 | 1 | yes | met |
| 9 | 198.5 | 68.5 | 25.7 | 1 | yes | met |
| 10 | 111.2 | 155.8 | 58.3 | 1 | yes | met |

SKELETON OK. Every page meets the 10 % target. The tightest is page 2 (52.7 mm free): translations run 10 to 30 % longer, so page 2 is the first to overflow in an edition (its Grown-up check could move one paragraph to page 3, which has 114.8 mm free). Page ladder: adult text 366.5 mm needs two adult pages (12 pages hold 248 mm: 118 mm over, more than a trim can save), so DECIDED 14 pages, 1 penalty point.

## 15. What depends on what
- **Slot positions 90, 60, 30 (board):** page 2 test fit; page 5 panel; page 7 three slots note; page 8 step 7; page 9 steps 9–16 and card; page 10 Rosa's order, Logbook, expect; page 12 resolution; page 13 Try this too; `model.py` INPUTS `L90`, `L60`, `L30`.
- **Band-check marks 60 and 90 (the slot numbers), post A at 120 and post B at 150, post 8 mm across with a 9 mm neck:** page 2 Needed row and band check; page 8 help rows (floppy note, slips up a post); `model.py` INPUTS `xA`, `xB`, `post_d`, the band-range table.
- **Bridge top edge 20 mm above the board, band at the post foot:** page 8 Try it 1 (thup without the bridge, a note with it); `model.py` INPUTS `crest`, `seat`; the help row for a buzz.
- **Bridge foot and slot width (location fit), bridge S 0.15 mm thinner, letters M / S:** page 2 test fit; page 8 help rows.
- **Mass and print time:** page 1 facts; page 2 Times.
- **Plates: 1 on a 220 mm bed, 1 on a 180 mm bed (CAD):** page 2 print pack line.

## 16. Stage 2B judgement calls (s2b-r5-AC-2, 2026-12-04)
- Orchestrator's limit, not GUIDANCE (stage 2B prompt): the grown-up stretches the band on and takes it off, and faces and eyes stay away from the band while it is stretched or plucked. Steps 4–5, the pause, the help rows, clean-up and Try this too give that job to the grown-up; the child hooks the slack band round the start post, moves the bridge and plucks. It is stricter than GUIDANCE §7.1 ("never aimed at a person") and loosens nothing.
- Judgement call: a pair is played as "pluck, move the bridge, pluck", three times, in place of two notes literally one right after the other, because a board with slots cannot sound two slots at once; the move takes a few seconds and the model's best-of-three verdict (90 against 60 heard the right way in 100 %) is for notes compared by ear in turn.
- Judgement call: page 10 asks the child to circle the marks again or to pluck again to check, instead of copying from the page 9 card, because the notes can be heard again at any time and the reader is never sent back a page.
- Judgement call: the glossary no longer bans hook, groove, snap, louder, quieter, bigger, smaller and string, because each is used in its own meaning (the action of hooking, the bridge's groove, a band breaking, loudness kept apart from higher, a number, real strings on page 14); the ideas they were banned for keep their one word.
- Judgement call: "like the straws" is taken out of the 9–12 science sentence and the recall sentence is shortened to 12 words, because the booklet carries exactly one recall sentence within the 6–8 sentence cap; the link back stays in the Grown-up check.
