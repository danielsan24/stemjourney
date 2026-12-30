---
exp_id: AC+3
code: AC+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The String Telephone"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 20, 9-12: 30}
print_hours: 1.4
filament_grams: 42
source_candidates: [CAND-261]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+3 — The String Telephone

An activity card, 6 pages (`pages.json`), English only. Nothing here has been printed or tried: every effect is a model estimate.

## 1. What the card does
Two thin printed cups, 4 m of kitchen string, a knot at each end. Two children sit on the floor. One whispers into a cup, the other listens at the other cup. With the string straight, the children set the whisper: just loud enough for 4 or 5 of 5 words. Then only the string changes. It goes floppy and lies on the floor, and with the same whisper hardly a word comes through.
- **Everybody:** put the knots in, set the whisper, guess, count words with the string floppy, count again with it straight.
- **9–12, go further:** the thick cup at the ear, string straight, the same whisper. Its stiff floor hardly moves.

**One thing to change:** the string, straight or floppy.

## 2. Why the design changed (`model.py`, `expected.md`)
The model follows a whisper from the talking cup's floor along the string to the listening cup's floor and the ear, in 15 sound bands, and adds the whisper that goes through the air. 400 simulated homes, every assumption drawn over its range at once, every score five words with luck in it. "Works" = at least 3 words fewer with the floppy string.

| arrangement | works in | thick cup: 2 or more fewer |
|---|---|---|
| prepared design: any whisper, floor 0.6 mm | 76 % | 52 % |
| any whisper, floor 0.8 mm | 69 % | 56 % |
| quiet talking, floor 0.8 mm | 9 %: the voice is heard through the air | 2 % |
| **this card: the whisper is set with the straight string, floor 0.8 mm** | **92 %** | **90 %** |
| the same, floor 0.6 mm | 96 %, but it tears more easily | 91 % |
| the same, floor 1.2 mm (the spare strong thin cups) | 78 % | 75 % |
| the same, thick cup 2.0 mm | 93 % | 59 % |
| the same, 3 m / 6 m of string | 94 % / 86 % | 88 % / 86 % |

- **Setting the whisper is the key.** Too loud, and the listener hears it across the room; too soft, and nothing arrives at all.
- **The whisper is found word by word, with new words only.** Softest whisper first; list 1: a little louder after every missed word; then a new list with that whisper. In the model three lists are enough in 93 % of homes (steps of 3 dB; 98 % with 5 dB), the straight string then gives 4 or 5 words in 81 % and 3 or more in 93 %, and 88 % of homes see at least 3 words of difference.
- **Three floors in a row** (0.6, 1.2, 2.0 mm, the prepared 9–12 test) give scores in the right order in only 38 % of homes. One thin and one very thick floor are clear.

## 3. Numbers the card may quote (all model estimates)
| what | value | range over all assumptions |
|---|---|---|
| words of 5, string straight | 4 or 5, and 3 now and then | 4 or 5 in 94 % of homes; 81 % when the whisper is found word by word |
| words of 5, string on the floor | 0 or 1 | 0 or 1 in 90 % of homes, 2 now and then |
| at least 3 words of difference | about 9 homes in 10 | 92 %, or 88 % when the whisper is found word by word; 2 % see no difference |
| the same with two strong thin cups (floor 1.2 mm) | about 8 homes in 10 | 78 % |
| words of 5, thick cup, string straight | 0 to 3 | 2 or more fewer in 90 % of homes |
| the whisper they end with | a whisper; quiet talking in about 6 % of homes | 28 to 46 dB at 1 m |
| string between the knots | 4 m | 3 m works too |

- **What is assumed:** everything about the string (speed 600 to 2000 m/s, loss, knot stiffness), the ear, the room and the whisper. See `expected.md`, "Assumptions". None of it was measured.
- **The floppy string must lie on the floor.** If its threads kept their stiffness without any pull and it also touched nothing, the test would work in only 20 % of homes. So step 6 says "until the string lies on the floor".

## 4. Steps
1. **Knot in.** Push the knot through the round hole of a thin cup, from the outside. No finger goes into the round hole.
2. **Slide it to the middle.** Pull the string along the slot, then pull gently: the knot drops into the dent. Do the same with the other thin cup.
3. **Sit down on the floor, face to face,** the string on the floor between you. Pick up your cup by its wall, round hole at the top.
4. **Scoot back until the string is just straight:** push yourself along with your feet. It touches nothing. Scooting is hard? The partner does all the moving.
5. **Set the whisper.** Talker: lips a finger-width away from the cup, start with the softest whisper: list 1, word by word. Listener: cup on the ear that hears better, a hand over the other, say each word back. A word is wrong? Whisper the next word a little louder. Then list 2, just as loud. 4 or 5 right? Keep this whisper. Fewer? A little louder, with list 3. No list is ever used twice. Changed the whisper later? Steps 6 to 8 again, with lists 7 and 8.

**Guess first:** The string goes floppy. The whisper stays the same. What will your friend hear? A: every word, just as before. B: about half of the words. C: hardly any words. (C is right.)

6. **Make the string floppy.** One of you scoots half a metre nearer, until the string lies on the floor.
7. **The same whisper, list 4.** How many of the 5 words?
8. **Scoot back until the string is straight. The same whisper, list 5.** How many now? Then first scoot nearer, then put the cup down.

**9–12, go further:** cups down. The listener takes the knot out of the thin cup and puts it into the thick cup. String straight, the same whisper, list 6. How many words? Not fewer? Try both cups again: same whisper, new words. Which floor moves more easily?

**It comes apart** the same way: slide the knot back to the round hole and pull it out.

**Reading for 6–8:** a grown-up reads the list to the talker, so quietly that the listener cannot hear it, or draws the words.

## 5. Parts
| part | name | size (mm) | qty |
|---|---|---|---|
| `cup_thin` | thin cup | Ø 60 × 30, wall 1.6, floor 0.8 | 2 |
| `cup_thick` | thick cup | Ø 60 × 30 (62.4 over the ribs), wall 1.6, floor 3.0 | 1 |
| `cup_thin_strong` | strong thin cup | as the thin cup, floor 1.2, middle 2.4 | 0 (2 in `fit_variants.3mf`) |

- Every cup has the same round hole (8 mm), slot (2 mm) and dent. Six ribs outside mark the thick cup, to see and to feel.
- The strong thin cup is the way out for a printer that makes a 0.8 mm floor with gaps, or a floor that tears: two of them replace both thin cups. It is not on the plate and not in the grams and hours.
- PLA, stock 0.20 mm profile, nothing to change, no brim, no supports. One plate.
- Nothing is reused from another station. No S/M/L: the string passes the slot over ±0.15 mm; the adjustable feature is one more knot.
- A1 mini: native fit.

## 6. Safety
Rules applied, word for word from `design/GUIDANCE.md` §7.1:
- "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."

**Designed out:** the skewer and the yoghurt pots with their cut holes (the talking cup is a printed part too); the pinch clip; the stairwell; a string at the neck height of standing children (everybody sits); a string fixed to anything (a cup in a hand comes free); loose small parts (the knot is part of the string); a drinking cup (each cup has a hole in its floor).

**Left over:** a 4 m string (trip, neck), a cup that a tight string pulls away (at most about 1 m at the strongest pull in use, 3.4 m after a firm tug; the other child sits 4 m away. With 3 m of string: 0.9 m in use, 3.0 m after a firm tug, so it could just reach the other child: "never harder" matters most there. Upper estimates), a shout at the ear (about 95 dB in the model), lips near a printed part, an 8 mm hole in a thin floor, scissors (grown-up).

**The Grown-up check, pages 2 and 3 (keep these words; `required_lines` test them):**

> **Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: the download `AC-plus-3-print`. Bed 220 mm or more: folder `bed_220mm`; A1 mini: folder `bed_180mm`; 1 plate either way. Stock 0.20 mm PLA profile, no brim, no supports, nothing to change. **Clear the prints:** peel off loose strings and any first-layer lip with your fingers, above all in the slot, the round hole and on the rim. The rim must feel smooth.
>
> **Thin floors:** hold both thin cups up to the light. Bright gaps between the lines of a floor? Print that cup again. Gaps again, or a floor that tears? Print the two **strong thin cups** (`fit_variants` in the same folder) and use both instead. Their floor is 1.2 mm, not 0.8 mm: about 8 homes in 10 see a clear difference, not 9 (model estimate).
>
> **Make the string (10 min), the day before, without the children.** Take kitchen string, cotton, 1 to 1.5 mm thick. No wool, no elastic, no ribbon. First check it: pull a 1 m piece firmly between your hands. It may get at most 2 cm longer. Stretchy string pulls the cup away like a catapult: use another one. Cut 4.3 m. Tie a double knot at each end, then one more knot on top, so that about 4 m stay between the knots. Small room? Cut 3.3 m, so that about 3 m stay between them. Cut the knots' ends to 1 cm. Only the grown-up cuts string. Offcuts go in the bin at once. Put the scissors away, out of reach, before the child comes.
>
> **Test fit, right after printing.** Try each knot in all three cups: it goes in through the round hole, slides along the slot and drops into the dent in the middle. Pull gently: it stays. Slips through the slot? Tie one more knot on top. Too fat for the round hole? Tie a smaller one.
>
> **Then do steps 1 to 7 on pages 4 and 5 once with another grown-up.** With the string straight, at least 4 of 5 whispered words must come through. They do not? Look for a finger on a cup's floor, a string that touches something, or a string that is not quite straight. Then whisper a little louder, up to quiet talking. With the string on the floor, at most 2 may come through. More? Whisper more softly. Alone? Check the string and the knots; the help rows do the rest on the day.
>
> **Write eight lists of 5 short words** that your child knows, such as dog, seven, apple. Number them 1 to 8; 7 and 8 are spare. No word twice: a word heard before is too easy. The listener never sees them. The talker cannot read yet? Draw the words. All used up? Write new ones.
>
> **What to expect (model estimates).** String straight: 4 or 5 of the 5 words, and 3 now and then. String on the floor: 0 or 1, and 2 now and then. Thick cup at the ear, string straight: 0 to 3. About 9 homes in 10 see a clear difference: at least 3 words.
>
> **Set-up (3 min).** A quiet room with 5 m of free floor. Clear the floor along the line and close the doors.
>
> **Stay with the child for the whole session.** Sit on the floor beside the middle of the string and keep people and pets away from it. **You do:** print, cut and knot the string, write the lists, guard the string, wind it up. **The child does:** puts the knots into the cups, whispers, listens, guesses, counts the words. Only one child? You are the other end; then nobody else may walk through the room. You whisper, because you know the words.
>
> **The long string:** everyone sits on the floor while the string is out. So it runs at about the height of a standing child's waist, or lower. Nobody walks, runs or jumps over it. Never tie it to a door, a chair or a person: a cup in a hand comes free if someone falls over the string. String never goes round a neck, a wrist or a finger. Cups down on the floor before anybody stands up. Wind the string up straight after the test.
>
> **A tight string can pull a cup away.** Pull only until the string is straight, never harder. Never let go of a cup while the string is tight: first scoot nearer, then put the cup down.
>
> **Ears:** whisper or talk quietly. Never shout, blow, whistle or knock into a cup: at the other ear a shout is very loud. No phone or loudspeaker in a cup. Hold the cup against the ear, do not press. Nothing goes into the ear.
>
> **Mouths:** keep your lips a finger-width away from the cup. Each child keeps their own cup for talking. The cups are never for drinks or food.
>
> **Test objects:** every printed part is at least 60 mm wide. Only the string's knot goes into a cup: no beads, no buttons, no paper clips. No finger goes into the round hole.
>
> **Check before every session:** look over the rim, the wall and the floor of all three cups, and the string and its two knots. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** a cup's floor, wall or rim cracks, the string frays, a knot slips through, or an ear hurts: string loose, cups down, and put the part away, out of reach. A new part is printed, and a new string is knotted, before the next session, never during it.
>
> **Younger children in the house (under 3):** keep the string, the cups and any broken bits out of their reach; they stay out of the room while the string is out.
>
> **Clean-up (2 min):** take the knots out of the cups, wind the string round a thin cup, and put everything in a closed bag or box, out of reach. Broken bits and string offcuts go in the bin.
>
> **Ask, don't tell.** At the guess, ask: What makes you think so? After the test: What was different about the string? What stayed the same? The child explains first.

**Pages 4, 5 and 6, in full on each:** "A grown-up stays with you. Sit on the floor while the string is out. String never goes round a neck, a wrist or a finger. Pull only until the string is straight, never harder. Never let go of a cup while the string is tight. Whisper or talk quietly: never shout into a cup. Cups down on the floor before anybody stands up."

**Pages 5 and 6, in full on each:** "Something cracks, the string frays, or an ear hurts? Stop: scoot nearer, cups down. Tell your grown-up. The grown-up puts the part away, out of reach. A new part is printed, and a new string is knotted, before the next session, never during it."

## 7. Time
- **Printing:** about 1.4 h, about 42 g (slicer estimate, `release/slicer.json`), one plate.
- **Session:** 6–8: build 5, set the whisper 5, guess 2, tests 5, talk 3 = 20 min. 9–12: the same and 10 for the thick cup = 30 min. Estimates.
- **Grown-up:** string 10 min, word lists 10 min and trial 10 min the day before; set-up 3 min; clean-up 2 min.

## 8. Home items and why six pages
**Home, needed:** string (kitchen string, cotton, 1 to 1.5 mm thick, not stretchy, about 5.5 m); scissors (grown-up only); tape measure or ruler; paper and pencil; a quiet room with 5 m of free floor. **Nice to have:** cushions, a closed bag or box. No top-up.

Measured with `tools/page_skeleton.py` at full type size: the Grown-up check is 320.5 mm on one page of 267 mm, without a picture. On two pages it takes 136.9 and 177.4 mm. Light print tier: no shrink pass needed.

## 9. Words for page 6 (checked against the model)
**What did you see?** My guess was: A, B or C? String straight: most words came through. String on the floor: hardly a word came through.

**Why it works.** Your whisper shakes the cup's floor. The floor tugs the string, to and fro. A straight string passes the tugs on. The other floor shakes the air at the ear. A floppy string has no pull: the tugs die out.

**9–12:** A thick floor is stiff and heavy. The same tugs move it far less, so it shakes the air less.

If it doesn't work: seven rows in `contract.json` (`failure_rows`).

**Never say** that the string carries air or words, or that a string that only sags a little is silent.

## 10. Licence
CAND-261: "Talk Through a String Telephone" (Scientific American, Bring Science Home; ©), https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home; Little Bins for Little Hands article (©), https://littlebinsforlittlehands.com/cup-and-string-telephone-sound-science/. Neither licence is allowed: cited only. Redesign from concept: no geometry, text or image copied. The cups with two floors, the keyhole with a dent and the word test are original.

## 11. Needs a human
- **The effect itself:** nobody has heard it in a print. The trial the day before decides: at least 4 of 5 words with the string straight.
- **The string:** three household strings on the stretch check and in the telephone. Its speed, its loss and the knot are assumed.
- **The knot:** does a knot in 1 mm string stay in the slot, and a knot in 1.5 mm string pass the round hole?
- **The thin floor:** a firm tug of 15 N gives about 29 MPa in the model, for PLA assumed at 45 MPa. Tug one until it fails.
- **Heights:** the ear of a sitting child at 0.5 to 0.7 m is assumed.

## 12. Changes from the prepared spec
1. The question is now straight against floppy, for both ages. The floors are the 9–12 part, two of them instead of three: three do not show a clear order.
2. The whisper is set with the straight string first. Without that the test works in about 7 homes of 10.
3. The talking cup is a printed part too. The yoghurt pots, the skewer and the spread between pots are out.
4. Floors 0.8 and 3.0 mm instead of 0.6, 1.2 and 2.0 mm: 0.6 tears more easily, and 2.0 is not clearly different. Walls 1.6 mm instead of 1.2 mm.
5. The knot sits in a dent and must rise 0.8 mm before it can slide back. The round hole is 8 mm instead of 7 mm.
6. Six ribs mark the thick cup instead of dots.
7. Everybody sits on the floor. "Waist height" was not possible for standing children with a cup at the ear.
8. String 4 m instead of 6 m. Pinch clip, water bottle, corner test and stairwell are out.
9. The wrong first try (floppy because the children sit too near) is now the test itself.
10. After judging round 1: the whisper is found word by word from the softest, eight lists so that no word is used twice, a spare strong thin cup, a wider dent (radius 3.5 mm).
11. Reuse: none, so there was no reused size to check against CAD.
