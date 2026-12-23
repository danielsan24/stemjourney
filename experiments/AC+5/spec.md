---
exp_id: AC+5
code: AC+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Copycat Comb"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 20, 9-12: 30}
print_hours: 2.4
filament_grams: 68
source_candidates: [CAND-468]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+5 — The Copycat Comb

An activity card, 6 pages (`pages.json`), English only. Nothing here has been printed or tried: every effect is a model estimate.

## 1. What the card does
Three teeth hang from a bar: long, short, long. The bar hangs from an arch by two short loops of string and can move a little from side to side. Push one long tooth: the other long tooth, at the far end, starts to swing. The short tooth next door hardly does. That is resonance: each swing tugs the bar, and only a tooth with the same swinging time gets every tug at the right moment.
- **Everybody:** build, guess, push a long tooth, watch; then push the short tooth (nothing answers).
- **9–12, go further:** the bar held still. No tooth answers, so the tugs travel through the bar.

**One thing to change:** which tooth is pushed. The title is still true: a bar with teeth is a comb, and one tooth copies.

## 2. Why the design changed (`model.py`, `expected.md`)
"Works" = the other long one swings 5 mm or more to one side, for more than 1 s, and at least twice as far as any other. Share of simulated homes, every assumption drawn over its range at once:

| candidate | swings a second | works in |
|---|---|---|
| printed springy comb (the prepared design), hung from two strings, light or heavy base | 13 to 19 | 0 %: it copies, but the swing is over 5 mm for only 0.1 to 0.5 s, a blur |
| the same comb on a towel or foam, light or heavy base | 13 to 19 | 1 % |
| the same comb held or on a hard table | 13 to 19 | 0 %: 0.3 mm |
| teeth on one string pulled between two posts (approximation) | 1.7 | 28 %: depends on how tight it is tied |
| **printed teeth on a bar on two loops (this card)** | 1.7 | **96 %** |

Hanging teeth keep time by gravity and length, so the stiffness and damping of the plastic do not matter. What is left is loss in the string, and that is the one real risk.

## 3. Numbers the card may quote (all model estimates)
| what | value | range over all assumptions |
|---|---|---|
| other long tooth, swing to each side at the tip | about 13 mm | 6 to 18 mm |
| short tooth, the same | about 5 mm | 2 to 6 mm |
| the other long tooth swings clearly | within about 3 s | most at 1 to 2.5 s |
| and for | about 5 s | 2 to 6 s, then the swing goes back |
| the pushed tooth at that moment | about a third of its first swing | |
| short tooth pushed a finger-width (12 mm): the long teeth | about 2 mm | 1 to 2.3 mm |
| bar held still: the other long tooth | under 1 mm | |
| the bar itself | moves about 2 mm to each side | |
| swinging time, long / short tooth | 0.61 s / 0.46 s (17 / 22 swings in 10 s) | |
| a loop laid flat | about 37 mm | 74 mm round |

- **What each number assumes:** `expected.md`, "Assumptions": start 20 to 29 mm, other losses 8 to 40 s, string stiffness 0.02 to 0.35 N mm² with fibre rubbing, rubbing at the seats, loops 3 mm longer or shorter, the two long teeth hung up to 4 mm unequal, weight ±5 %, frame 0.5 to 5 N/mm. All assumed, not measured.
- **Can a child see it?** Nominal: clear (4.0 times the noise of an eye that judges to 1.5 mm). Over all homes: clear in 73 %, not visible in 2 %.
- **Tuning is not needed.** With one long tooth hung 10 mm too high or low the card still works in 96 %. So there is no tuning feature; the child's fix is to turn each loop until its knot hangs free.
- **Stiff string is the failure.** At 0.7 N mm² the other tooth swings 6.6 mm, at 1.5 only 3 mm. The droop check (6 cm sticking out must sink to about 45°) admits at most about 0.1 to 0.3 N mm² for string of 0.4 to 1.2 g per metre.
- **Teeth at 15 % infill by mistake:** works in 78 %.

## 4. Steps
Set-up by the grown-up: loops tied the day before, arch in its feet, feet taped.

1. **Three loops on the bar.** Slide them on from one end, into the three middle pairs of notches.
2. **One loop at each end** of the bar, in the last pair of notches.
3. **Hang the bar.** Each end loop goes over a hook of the arch.
4. **Hang the two long teeth** in the outer loops: string into the slot, then let the tooth sink until it hangs.
5. **Hang the short tooth** in the middle loop.
6. **Let everything hang still.** The bar and the teeth touch nothing. Every knot hangs halfway down its loop, not on a hook, on the bar or in a slot.

**Guess:** You will push the left long tooth. Which other tooth will swing most? A: the short tooth, because it is next door. B: the other long tooth, at the far end. C: both the same. (B is right; A is the tempting one.)

7. **Push the left long tooth** out until it touches the arch. Let go: pull the finger quickly back towards you. Hands off, also off the table.
8. **Watch the other two** for 5 slow counts. Which one swings further?
9. **Stop all the teeth. Now push the short tooth,** only a finger-width. Does another tooth answer?

**9–12:** stop all the teeth; a grown-up holds the bar still at both ends; push the left long tooth again. Stop all the teeth; push once more with the bar free.

**It comes apart** the same way: teeth off, bar off the hooks, loops off the bar, arch out of the feet.

## 5. Parts
| part | name | size (mm) | qty |
|---|---|---|---|
| `arch` | arch | 170 × 170 × 5 | 1 |
| `foot` | foot | 34 × 110 × 12 | 2 |
| `bar` | bar | 132 × 16 × 3 | 1 |
| `tooth_long` | long tooth | 20 × 103 × 8 | 2 |
| `tooth_short` | short tooth | 20 × 50 × 8 | 1 |

- PLA, stock 0.20 mm profile; **the three teeth at 100 % infill** (`print/settings.yaml`). No brim, no supports.
- Nothing is reused from another station. No S/M/L: every string opening is free by 0.7 mm or more; a loose leg gets a turn of tape.
- The end of a foot is the gauge for all five loops, so no extra part and no ruler.
- A1 mini: native fit.

**Home, needed:** thin, soft string (at most 1.5 mm, about 1.5 m); tape; scissors (grown-up only); a flat table. **Nice to have:** pencil, marker, a pot with a lid. No top-up.

## 6. Safety
Rules applied, word for word from `design/GUIDANCE.md`:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."

Designed out: no springy strip that can snap; smallest printed part 50 mm; no loose weights; string only as loops 74 mm round, too small for a head; everything hangs on a table arch 173 mm tall. Left over: the arch tips at about 0.23 N at its top when it is not taped; string offcuts; the string of a loop round a finger. No magnet, water, heat, light, noise, launch or stored energy.

**The Grown-up check, pages 2 and 3 (keep these words; `required_lines` test them):**

> **Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: the download `AC-plus-5-print`. Bed 220 mm or more: folder `bed_220mm`; A1 mini: folder `bed_180mm`; 2 plates either way. Stock 0.20 mm PLA profile, no brim, no supports. One change: **the three teeth at 100 % infill** (`tooth_long`, `tooth_short`). Light teeth stop too soon. **Clear the prints:** peel off loose strings and any first-layer lip with your fingers, above all in the teeth's slots and on the hooks.
>
> **Test fit, right after printing.** A leg slides into each foot by hand and stands straight. Loose? One turn of tape round the leg. Tight? Peel off any lip round the leg's end and push it in straight.
>
> **Make the loops (10 min), the day before, without the children.** First check the string: hold a piece so that 6 cm stick out sideways between two fingers. The end must sink down steeply, to halfway or lower. A string that stays out straight is too stiff: use a softer one. Cut 5 pieces of 25 cm. Wrap one piece once round the end of a foot, snug, not tight, and tie a double knot. Slide the loop off. Cut the knot's ends to about 1 cm. Make five. Laid flat, each loop is about 37 mm long; all five within 5 mm of each other is fine. Only the grown-up cuts string. Offcuts go in the bin at once. Put the scissors away, out of reach, before the child comes.
>
> **Then do steps 1 to 8 on pages 4 and 5 once yourself.** The other long tooth must swing clearly within about 3 seconds. It does not? Look for a loop that is caught, a knot on a hook, on the bar or in a slot, or a bar that touches something. Still not? Make five loops of softer string, and check that the teeth were printed at 100 % infill. Take the comb apart again: the child builds it.
>
> **Set-up (3 min).** Flat indoor table, no draught. Push the legs into the feet. Tape both ends of both feet to the table: a light push at the top tips an untaped arch. Lay out the bar, the teeth and the five loops.
>
> **Stay with the child for the whole session.** **You do:** print, cut and tie the string, set up and tape the arch, hang the loops and the teeth if small hooks or slots are hard. **The child does:** builds the comb, guesses, starts a tooth, watches, says or writes what they see.
>
> **String:** never round a finger, a wrist or a neck. The child gets only the five loops, never a loose piece of string. Never make the loops longer. Count five loops before and after the session.
>
> **Swinging teeth:** they stay on the table arch, never on a door, a chair or a person. Faces stay a ruler-length (30 cm) away. Push a tooth out only until it touches the arch, let go, hands off. Never throw or whirl a tooth on its loop.
>
> **Test objects:** every printed part is 50 mm or longer. Nothing else hangs on the bar: no coins, beads or washers.
>
> **Check before every session:** look over the arch's two hooks, the feet, the bar's notches, the teeth round their slots, and the loops. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** a hook, the arch, a foot, the bar or a tooth cracks, or a loop frays or its knot slips: hands off, take the comb down, and put the part away, out of reach. A new part is printed, and a new loop is tied, before the next session, never during it.
>
> **Younger children in the house (under 3):** keep the teeth, the loops, the string and any broken bits out of their reach; they stay away from the table while the comb is out.
>
> **What to expect (model estimates).** A long tooth pushed: within about 3 seconds the other long tooth swings about 13 mm to each side (6 to 18 mm is fine), for about 5 seconds. The short tooth swings about 5 mm to each side. Then the swing goes back. The short tooth pushed: the long teeth only tremble, about 2 mm. Bar held still: no other tooth answers. The push on the short tooth is smaller too; the held-bar test keeps the push the same.
>
> **Clean-up (3 min):** unhook the teeth, take the bar down, pull off the tape, lift the arch out of its feet. Count the five loops. Teeth and loops go in a pot with a lid or a closed bag. Put all of it out of reach. Broken bits go in the bin.
>
> **Ask, don't tell.** At the guess, ask: "Why do you think so?" After the test: "Which tooth answered? How is it like the one you pushed?" The child explains first.

**Pages 4, 5 and 6, in full on each:** "A grown-up stays with you. String never goes round a finger, a wrist or a neck. Keep your face a ruler-length (30 cm) away. Push a tooth out only until it touches the arch, let go, hands off. Never throw or whirl a tooth on its loop."

**Pages 5 and 6:** "Something cracks, or a loop frays? Stop: hands off. Tell your grown-up. The grown-up takes the comb down and puts the part away, out of reach. A new part is printed, and a new loop is tied, before the next session, never during it."

## 7. Time
- **Printing:** about 2.4 h, about 68 g (`release/slicer.json`), two plates.
- **Session:** 6–8: build 10, guess 2, tests 5, talk 3 = 20 min. 9–12: the same and 10 for the held bar = 30 min. Estimates.
- **Grown-up:** loops 10 min and dry run 10 min the day before; set-up 3 min; clean-up 3 min.

## 8. Home items and why six pages
**Home:** needed: string (thin, soft, at most 1.5 mm, about 1.5 m), tape, scissors (grown-up only), a flat table. Nice to have: pencil, marker, pot with a lid.

Measured with `tools/page_skeleton.py` at full type size: the Grown-up check is 13 mm over one page without a picture; nine steps with 56 × 40 mm pictures and their safety lines are 15 mm over. Light print tier (at most 72 g and 3.6 h): no shrink pass needed.

## 9. Words for page 6 (checked against the model)
**What did you see?** My guess was: A, B or C? The other long tooth answered. A copycat! The short tooth swung only a little. Short tooth pushed: the long teeth only trembled.

**Why it works.** The two long teeth have the same swinging time. Each swing tugs the bar. The other long tooth gets each tug at the right moment. It is like pushing a swing. 9–12: A tooth's length sets its swinging time. The short tooth swings faster, so the tugs come at the wrong moments.

(60 words is the read-aloud limit of a page for 6–8.) The two help rows that name the answer are on page 6, the others on page 5.

If it doesn't work: seven rows in `contract.json` (`failure_rows`).

## 10. Licence
CAND-468: "Sympathetic Resonance" (L. Virgin, Duke University; ASME IDETC session gallery; licence not stated), https://idetc.secure-platform.com/a/solicitations/180/sessiongallery/10537/application/94648. Not an allowed licence: cited only. Redesign from concept: no geometry, text or image copied. Arch, bar, teeth and loops are original.

## 11. Needs a human
- **The effect itself:** nobody has seen it in a print. The grown-up does the whole test once the day before; the other long tooth must swing clearly within about 3 seconds.
- **The string:** its stiffness and rubbing are assumed. A bench test with three household strings, and the droop check on each, would settle it.
- Loops slipping into the notches and slots with a child's hands; legs in the feet; the arch taped to a real table.

## 12. Changes from the prepared spec
1. The springy comb is now a bar with hanging teeth, because the strips' swing is over in half a second (section 2).
2. Three teeth instead of six, long–short–long, so the nearest tooth is the wrong guess.
3. Soft stand, towel, pluck gate, guard frame, tip masses, score table, slow-motion film and tape tabs are out. An arch with two feet is in.
4. PLA instead of PETG: nothing bends. The teeth are solid for weight.
5. The "hold the base" test stays, as the 9–12 part. The tape-tab test is out: a small change of one tooth hardly shows.
6. String and tape are now needed from home.
