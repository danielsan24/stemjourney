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
session_minutes: {9-12: 45}
print_hours: 2.6
filament_grams: 53
source_candidates: [CAND-245]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+1 — The Wave Ladder

An activity card, 6 pages (`pages.json`), English only. Nobody has made this ladder yet: every effect is a model estimate.

## 1. What the card does
Twelve printed bars hang under one another on two strings, between two handles. The child holds the top handle, turns it there and back, and holds it still. The turn runs down from bar to bar: a wave, slow enough to follow. The bars stay at their places; only the wave travels. At the bottom it comes back.
- **First, bottom free:** bar 6 swings twice, both times to the same side.
- **Then one change:** a helper keeps the bottom handle from turning. The wave comes back on the other side.
- **Go further:** what does the third swing do? The child's own hands hold the top still, so the rule of the held end tells it.

**One thing to change:** the bottom handle, free or held. The band stays 9–12.

## 2. Does it work? (`model.py`, `expected.md`)
The model solves the motion of every bar. 600 simulated homes, every assumption drawn over its range at once (weight, string stiffness, fading, the child's turn, trembling hands, the helper's fingers, uneven spacing). "Works" = at least 2 of 3 tries show the second swing on the right side, clear to the eye, at least 0.5 s after the first, for both ends.

| arrangement | works in | time between the two swings |
|---|---|---|
| prepared spec: 25 light bars, 500 g bottle | 0 % | 0.30 s: a blur |
| the same with about 100 g (triage) | 60 % | 0.63 s |
| **this card: 12 bars with wide ends, 50 to 120 g** | **99 %** | **0.94 s** |
| this card, 120 to 200 g | 96 % | 0.71 s |
| this card, 200 to 300 g | 40 % | 0.58 s |

What spoils it: a hasty turn (under 0.35 s) 60 %, small turns (under 30 degrees) 73 %, a helper who pulls the ladder down with 1 to 3 N 26 %. So the card says: turn about 45 degrees, there and back while you say "there, back"; the helper only stops the turning.

**The weight pulls at the top handle, not at the helper.** The child sends the wave from the top because the whole ladder then hangs free and keeps its pull, whatever the hands do.

## 3. Numbers the card may quote (all model estimates)
| what | value | 5 to 95 % of homes |
|---|---|---|
| wave down and back | about 1.6 s | 1.3 to 1.8 s |
| wave down | about 0.8 s, about 17 bars in a second | |
| between the two swings of bar 6 | about 1 s | 0.8 to 1.2 s |
| bar 6, first / second swing | about 42 / 31 degrees for a turn of 45 | |
| free bottom handle | swings out to about 66 degrees | |
| simulated homes where both results are clear (turns of 30 to 60 degrees in 0.35 to 0.8 s, roll of 50 to 120 g); the card says "almost every time" in our computer model | about 99 in 100 | |
| third swing on the side the rule says, bottom free / held | 93 / 99 in 100 homes | |

## 4. Steps
**Build it (about 25 min)**
1. **Stand them up.** Lay the racks end to end, wide slots at the two outer ends. A handle in each wide slot, a bar in each narrow slot, flat edge down. All dots on the right, looking at you. Colour the dot of bar 6, counted from you.
2. **Thread.** Wrap a little tape round the string's end: a stiff tip. Push it away from you through all the right holes, then back through all the left holes. Both ends are now on your side.
3. **Pull it into the slits.** Start at the far handle. Hold the string on both sides of the bar and pull it down until it jams. Come towards you, bar by bar, both strings, with the string snug.
4. **Tie (grown-up).** A double knot joins both ends in front of the near handle. That is the top handle. The 30 cm string goes through the middle hole of the far handle and round it, with a double knot; the roll hangs from it about 10 cm lower, on a single string. Pull at it once: the knots must hold. The grown-up cuts loose ends to 5 cm and puts the scissors away.

**Try it**

5. **Lift.** Hold the top handle at both ends, dots up and on your right. Stand, elbows against your sides. The ladder hangs in front of you, below your chin. Do not bend your face towards it. Wait until all bars rest.
6. **Send a wave.** Right hand towards you, left hand away: half a quarter turn. The picture shows how far. Straight back. Turn as you say "there, back", not faster. Now hold quite still. Watch the dot of bar 6: it swings towards you when the wave goes down. Then the wave comes back. To which side does it swing now? Do it three times.

**Guess first.** Now the helper holds the bottom handle still. What will the wave do there? A: it stops there. B: it comes back, on the same side. C: it comes back, on the other side. (C is right; A is the tempting one.)

7. **Hold the bottom.** The helper puts one finger in front of each end of the bottom handle and one behind it, so that it cannot turn. No lifting, no pulling down.
8. **Send the same wave.** Watch the dot of bar 6. Three times.

**Hard to stand or hold still?** Another adult sends the wave. Sit an arm's length away and watch.

**9–12: go further (page 6).** Keep watching: after the second swing comes a third. This swing is smaller. Hard to see? Film it and play it slowly. Your hands hold the top handle still. Guess its side first, with the bottom free, then with it held. (Free: the other side. Held: the first side again.)

**It comes apart** by untying the roll. To take a bar off the string, push the string back up into the hole.

## 5. Parts
| part | name | size as printed (mm) | qty |
|---|---|---|---|
| `bar` | bar | 140 × 14 × 2.4 | 12 |
| `handle` | handle | 140 × 19 × 4.4 | 2 |
| `rack` | rack | 34 × 168 × 7.6 | 2 |

- **Keyhole:** a 3.0 mm hole with a slit under it, 1.9 mm wide at the top and 0.3 mm at the end. The string goes through the hole and is pulled down until it jams. One slit takes every string of 0.7 to 1.5 mm: no S/M/L. The hole is closed: the string cannot leave the bar.
- **Racks:** they set the 24 mm from bar to bar. Nothing is measured.
- The strings are 12 mm apart. The hanging ladder is 312 mm long from handle to handle; the row in the racks is 336 mm.
- **Reuse: none.** AC-1's straws and stand are not used. Difficulty stays 2.
- A1 mini: native fit.

## 6. Safety
Rules applied, word for word from `design/GUIDANCE.md`:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."

**Designed out:** the door and its hook (fingers, a falling ladder); the 0.5 kg bottle and its water; loose clips; threading by measuring. The strings form a closed loop through both handles, so nothing drops when one slit lets go.

**Left over:** a long string (neck, fingers); a light roll that can fall; bar ends that turn near a face; standing on something to hold the ladder higher; scissors (grown-up); broken bits.

**The Grown-up check, pages 2 and 3 (keep these words; `required_lines` test them):**

> **Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer.
>
> Print files: the download `AC-plus-1-print`. Bed 220 mm or more: folder `bed_220mm`; A1 mini: folder `bed_180mm`; 2 plates either way. Stock 0.20 mm PLA profile, no brim, no supports, nothing to change.
>
> **Clear the prints.** Peel off loose strings of plastic and any first-layer lip with your fingers, above all in the holes and slits of the bars and handles and in the slots of the racks. Feel along the ends of the bars and handles: nothing sharp may be left.
>
> **Test fit, right after printing.** Take the string you will use, 0.7 to 1.5 mm thick. Push it through a hole of one bar and pull it down into the slit: it must jam before the end of the slit, and the bar must not slide when you hang it on the string and shake it gently. It slides? Pull harder, or take a thicker string. It does not go into the slit? Take a thinner string. Stand a bar and a handle in a rack: they drop in and lift out freely.
>
> **The weight.** Take a roll of tape, or two together, that weigh 50 to 120 g on the kitchen scale. Lighter: the wave gets slow and weak. Heavier than 200 g: it is too fast to follow. Use nothing hard, sharp or breakable instead.
>
> **String:** cut one piece of 120 cm and one of 30 cm. Only the grown-up uses the scissors; put them away before the child starts.
>
> **The day before, try the wave once yourself.** Build the ladder with the child, or thread it alone, and do steps 5 to 8 (alone: steps 5 and 6). Bar 6 must swing twice, with a clear pause between: once when the wave goes down, once when it comes back. Second swing too weak? Turn the handle further, up to a quarter turn. A blur? Turn once only, then hold quite still, or use a lighter roll. A bar hangs crooked? Pull its string down into the slit again. Still crooked? See "If something goes wrong" on page 4.
>
> Building takes about 25 min. Try the wave when the child is not looking: the result is on page 6. Steps 7 and 8 need a second adult. Only one adult at home? Do steps 5 and 6 alone; steps 7 and 8 wait for the session. Threaded it alone? Start the session at step 5, or untie it for the child to build.
>
> **What to expect (model estimates).** The wave goes down and comes back in about 1.6 seconds (1.3 to 1.8 is fine). Bottom handle free: bar 6 swings back to the same side. Bottom handle held: it swings to the other side. In our computer model this shows in at least 2 of 3 tries almost every time. That is for turns of 30 to 60 degrees at the pace of "there, back", with a roll of 50 to 120 g. Nobody has made this ladder yet.

> *(page 3)*
>
> **Set-up (3 min).** A free table for the building. For the test, a clear floor with a big step of space all round, no steps or stairs near, and nothing breakable near the ladder.
>
> **Stay with the child for the whole session.** **You do:** print, cut the string, tie the knots, hang the roll, hold the bottom handle. **The child does:** threads, pulls the string into the slits, turns the top handle, watches, guesses.
>
> **Stand on the floor to hold the ladder up, never on a chair or a stool.** Hold the top handle with both hands in front of the chest, the ladder an arm's length from everybody's face. The helper sits on the floor with straight arms, never with the face under the ladder.
>
> **Strings:** never put the ladder or a string round a neck, a wrist or a finger. Never pull or swing the ladder, and never hang on it.
>
> **The hanging roll:** tie it with a double knot and pull at it once before the child lifts the ladder. Keep feet and faces out from under it.
>
> **Test objects:** every printed part is 140 mm long or more. Hang only a roll of tape, at least 30 mm across: no coins, no beads, no marbles.
>
> **Check before every session:** look over the bars, above all round the slits, the handles, the fins of the racks, the string and its knots. If a piece has cracked or snapped off, bin the small piece straight away and print the part again.
>
> **Stop if** a bar or a handle cracks, a string frays or slips out of a slit, a knot loosens, or the roll starts to slide off: lay the ladder on the table first, then look.
>
> A new part is printed before the next session, never during it.
>
> **Younger children in the house (under 3):** keep the ladder, the string, the racks and any broken bits out of their reach: string can wind round a neck, and broken bits can choke.
>
> **Clean-up (3 min):** untie the roll. Lay the ladder flat with its bars in the racks, or roll it up loosely, in a closed box, out of reach. Broken bits and ends of string go in the bin.
>
> **Ask, don't tell.** At the guess, ask: "What makes you think so?" After the test: "What went down the ladder, if the bars stayed where they are? What did we change at the bottom?" The child explains first.

**Page 4, in full:** "A grown-up stays with you and uses the scissors. Never put a string round a neck, a wrist or a finger."

**Pages 5 and 6, in full on each:** "A grown-up stays with you. Stand on the floor, never on a chair. Keep the ladder an arm's length from every face. Never put the ladder or a string round a neck, a wrist or a finger. Never pull or swing the ladder. Keep feet and faces out from under the roll."

**Pages 4, 5 and 6, in full on each:** "Something cracks, a string slips, a knot loosens or the roll slides? Stop: lay the ladder on the table and tell your grown-up. A new part is printed before the next session, never during it."

## 7. Time
- **Printing:** about 2.6 h, about 53 g (slicer estimate, `release/slicer.json`), 2 plates.
- **Session:** build 25 min, steps 5 and 6 in 5, guess 2, steps 7 and 8 in 4, talk 4, go further 5 = 45 min. Estimates.
- **Grown-up:** clear the prints and test fit 15 min; the day before 10 min; set-up 3 min; clean-up 3 min. Long build? Do steps 1 to 4 one day and the test another.

## 8. Home items and why six pages
**Printed:** 12 bars, 2 handles, 2 racks: about 53 g, about 2.6 h (slicer estimate). Light tier: no shrink pass needed.

**Home, needed:** string, 150 cm, 0.7 to 1.5 mm thick (kitchen string or strong thread); a roll of tape, 50 to 120 g, one roll or two together; a kitchen scale; a marker; scissors (grown-up only). **Nice to have:** smartphone, pencil, box. No top-up.

Every item is in the home kit list (`design/GUIDANCE.md` §5.4). Measured with `tools/page_skeleton.py` at full type size: the words of the Grown-up check alone, without a picture, take 277.3 mm on one page of 267 mm; on two pages 145.1 and 146.9 mm.

## 9. Words for page 6 (checked against the model)
- Every bar turns a little and comes back to its place. Only the wave travels down the ladder.
- Turn one bar, and the strings twist. Twisted strings pull the next bar round. So the turn goes on from bar to bar.
- The free bottom handle has no bar below it that holds it back. It swings out extra far and pulls the bars above it to the same side. The wave comes back on the same side.
- The held handle cannot turn, so the strings pull the last bar back, past the middle, to the other side. The wave comes back turned over.
- Your hands hold the top handle still. So the wave turns over every time it comes back to the top.
- Sound is a wave too. It comes back from a wall as an echo. In a sound wave the air moves to and fro along the way of the wave; here the bars turn.

**If it doesn't work** (`failure_rows`):

| symptom | cause | recovery |
|---|---|---|
| The bars hardly turn, no wave runs | the strings are slack, or the turn is too small | Hold the ladder by the top handle only, so that the roll hangs free. Turn the handle further, there and back. |
| Everything turns at once, or the bars blur | the hands went on turning, or the roll is too heavy | Turn once, there and back, then hold quite still. Still a blur? Hang a lighter roll, 50 to 120 g. |
| The wave dies on the way | a small turn, or a very light roll | Turn further, up to a quarter turn. Add a roll, up to 120 g in all. |
| A bar slides down or hangs crooked | the string is not deep enough in the slit | Lay the ladder in the racks. Pull the string down hard on both sides of that bar. It still slides? A grown-up ties in a thicker string, up to 1.5 mm. |
| A string is loose between two bars, or a bar still hangs crooked | the string was not snug when it was pulled into the slits | Lay the ladder in the racks. The grown-up opens the top knot. Push the loose string up out of the slit, pull it snug towards the top handle, press it down. Do this at each bar up to the top. A grown-up ties the knot again. |
| The string will not go through the hole | the end is frayed | Wrap a little tape tightly round the end, to make a stiff tip. A grown-up clears plastic out of the hole. |
| The string will not go down into the slit | the string is too thick, or plastic is in the slit | Pull down with two hands, one on each side of the bar. A grown-up clears the slit or takes a thinner string. |
| Bottom free, but the wave comes back on the other side | a hasty turn, or the hands did not stop at the middle | You turned too fast, or went past the middle. Wait until all bars rest. Turn as slowly as you say "there, back", then hold quite still. |
| Bottom held, but the wave comes back on the same side | the handle still turns between the fingers | Close the gap between your two fingers until the handle cannot turn. Do not lift it and do not pull it down. |
| The whole ladder swings | it was moved sideways | Elbows in. The helper calms the roll. Turn only your hands. |
| I can't tell which side | the bar is hard to follow | Look only at the coloured dot of bar 6. Or film from above and play it slowly. |

**Never say** that the bars travel, that the wave is sound, or that nothing is lost: each pass is weaker.

## 10. Licence
CAND-245: commercial wave-machine product page and manual (© 3B Scientific), https://3bscientific.com/ge/wave-machine-manual-1003524-u8431805,p_834_8257.html. Not an allowed licence: cited only. Redesign from concept: no geometry, text or image copied, no number taken.

## 11. Needs a human
- **Does the string hold in the slits?** The jam is a friction estimate. Try cotton kitchen string and a smooth thread, 0.7, 1.0 and 1.5 mm.
- **How fast does a wave fade?** Assumed 1.5 to 8 s; this decides whether the second and third swings are clear.
- **Building time** with a child of 9: 28 holes and 28 slits.
- **The helper's fingers:** do they stop the turning without lifting?
- **Sideways swinging** of the whole ladder is not in the model.

## 12. Changes from the prepared spec
1. The child holds the ladder. No door hook, no bottle: less risk, no water, and the pull stays the same.
2. 12 bars of 140 mm with wide ends instead of 25 of 90 mm, and a roll of tape of 50 to 120 g instead of a 500 g bottle: the prepared ladder is a blur in the model, and still works in only 60 % of homes with 100 g.
3. Keyhole slits instead of zig-zag channels with tape; two racks instead of a spacing gauge.
4. The wave starts at the top; the bottom is the end that changes.
5. One change only. The slack-string failure, bars per second and the two crossing waves are out; the third swing is the go-further part.
6. 53 g and 2.6 h (slicer) instead of 59 g and 1.8 h (plan); 45 min instead of 55. The `mass_at_risk` flag is cleared.
7. Story sections are out.
