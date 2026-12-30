---
exp_id: AC+2
code: AC+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Two Sizes of Whistle"
tier: optional
week: null
arc: 3
branches_from: AC-1
row: R04
bands: [9-12]
difficulty: 1
session_minutes: {9-12: 25}
print_hours: 1.1
filament_grams: 31
source_candidates: [CAND-489]
licence_provenance: redesign-from-concept
status: prepared
---

# AC+2 — Two Sizes of Whistle

An activity card, 6 pages (`pages.json`), English only. Nothing here has been printed or tried: every effect is a model estimate.

## 1. What the card does
Two printed whistles, one the copy of the other with every inside length at three quarters. The child blows both through their own drinking straw, with the same gentle breath, and hears which one plays the higher note. The small one does: it has a shorter column of air, and shorter air swings to and fro more often.
- **Everybody:** find the big whistle's note, hum it, guess, blow the small one, compare.
- **Go further:** a phone shows the numbers. Forecast the small whistle's number (divide by 3, multiply by 4), then measure it.

**One thing to change:** the size of the whistle. The band stays 9–12, as in `design/JOURNEY.md`; a younger child can do steps 1 to 7 by ear, with their own straw.

## 2. Why the design changed (`model.py`, `expected.md`)
A whistle works when the flat jet of breath has the right speed for its window: too slow gives only air, too fast a squeak. The model follows the breath from the mouth to the edge. 1000 simulated homes, every assumption drawn over its range at once (breath, straw, leaks, printer error, limits of the note, loudness). "Works" = both whistles give their real note at least 2 times of 3, and the small one is at least two semitones higher.

| arrangement | works in | note on the first puff | blown as hard as a child can, at 30 cm: middle / loudest homes |
|---|---|---|---|
| short, wide whistle about as in the prepared spec, no limiter | 80 % | 17 % | 103 / 109 dB |
| long tube, no limiter | 70 % | 64 % | 103 / 108 dB |
| **this card: long tube with a small square hole (limiter) behind the straw** | **93 %** | **82 %** | **95 / 99 dB** |

- **The limiter** takes most of the pressure of a hard blow. The note then holds from about 0.6 to 6 kPa of breath, a range of ten times, and a hard blow is about 8 dB quieter. It designs out part of the noise and most squeaks.
- **The long tube** plays about 750 Hz instead of more than 2000 Hz.
- **Same breath for both:** slot, window, tube and limiter are all scaled, so the small whistle needs the same breath as the big one.
- **The edge stays in the jet** when slot and edge are each 0.15 mm off (CAD check).

## 3. Numbers the card may quote (all model estimates)
| what | value | 5 to 95 % of homes |
|---|---|---|
| big whistle | about 750 Hz | 728 to 776 Hz |
| small whistle | about 1000 Hz | 972 to 1035 Hz |
| small / big | about 1.33 (4/3) | 1.33 to 1.34; a phone reading is within 5 % of 4/3 in 93 % of homes |
| homes where the step is clear by ear | about 9 in 10 | |
| gentle note at the blower's own ear (30 cm) | about 85 dB | 80 to 92 dB |
| the same at 1 m | about 75 dB | |
| blown hard: at 30 cm / 1 m / right beside an ear (5 cm) | 96 / 86 / 112 dB | 99 dB at 30 cm in the loudest homes |
| breath for a puff of 2 s, big / small | 0.4 / 0.2 litres | |
| lips to window, straw of 20 cm | about 22 cm | |

**Can a child hear it?** Yes: 4/3 is five semitones, and an untrained ear needs about one or two (assumed).
**What the numbers assume:** `expected.md`, "Assumptions". Nearly all are assumed, not measured.

## 4. Steps
1. **Your straw.** Push it into the straw hole of the big whistle. Turn it a little until it holds. Too fiddly? A grown-up pushes it in.
2. **Sit and hold.** Straw in your mouth. Hold the whistle by its closed end, window up. No finger on the window.
3. **Blow gently** for 2 slow counts. Only air? A little harder. A squeak? Softer. Now you have the big whistle's note.
4. **Hum the note.** Remember it.

**Guess first.** The small whistle is the same whistle, made smaller. Which note will it play? A: a lower note. B: the same note. C: a higher note. (C is right; A is the tempting one: "smaller, so less".)

5. **Change whistles.** Straw out of your mouth first. Then push the same end into the small whistle: the end that was in a whistle never goes into the mouth.
6. **Blow just as gently** for 2 slow counts. Listen.
7. **Big, small, big, small.** One gentle puff each. Which one plays the higher note?

**9–12: go further.** Every length inside the small whistle is three quarters of the big one. Only the straw hole is the same. Your grown-up opens a sound app that shows hertz (Hz) on a phone. Hertz means swings in a second. Phone on the table, an arm's length from the window. Blow the big whistle three times and take the middle number. Divide it by 3, then multiply by 4: that is your forecast for the small whistle. Now measure the small whistle three times. How close were you?

**It comes apart** by pulling the straw out.

## 5. Parts
| part | name | size as printed (mm) | qty |
|---|---|---|---|
| `whistle_big` | big whistle, marked 100 | 150.4 × 16.8 × 14.4 | 1 |
| `whistle_small` | small whistle, marked 75 | 119.8 × 12.6 × 14.4 | 1 |

- Inside, big / small: tube 100 × 12 × 10 / 75 × 9 × 7.5 mm; slot 1.1 / 0.83 mm; window 4.4 / 3.3 mm; limiter 2.6 / 1.95 mm.
- **The straw hole is a taper**, 9.4 to 4.5 mm wide and 28 mm deep, the same on both. Every straw of 5 to 8 mm wedges in it: no S/M/L, no ladder number needed. Its peaked roof prints without supports and leaves a small gap over a stiff straw; the model allows for it.
- PLA, stock 0.20 mm profile, no brim, no supports. Printed on their sides, so the printer draws slot, window and edge as outlines. In the sliced layers the slot is open and the edge is there on both whistles.
- A1 mini: native fit.

## 6. Safety
Rules applied, word for word from `design/GUIDANCE.md`:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."
- §7.1: "**Pressure:** nothing sealed is pressurised". The whistle is open at its window; breath only flows through.

**Designed out:** a shrill whistle (low note, limiter); a whistle in the mouth (the straw keeps it about 22 cm away); shared straws (one each, any straw fits); cutting straws; loose small parts; the test stand.

**Left over:** noise close to an ear; a straw in the mouth of a child who gets up; dizziness from many puffs; a string of plastic inside; breath drops in the whistle; a paper clip (grown-up).

**The Grown-up check, pages 2 and 3 (keep these words; `required_lines` test them):**

> **Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: the download `AC-plus-2-print`. Bed 220 mm or more: folder `bed_220mm`; A1 mini: folder `bed_180mm`; 1 plate either way. Stock 0.20 mm PLA profile, no brim, no supports, nothing to change.
>
> **Clear the prints.** Peel off loose strings and any first-layer lip with your fingers. Look into the window and the straw hole of both whistles. A string inside? Pull it out with the end of a straightened paper clip, without scratching the edge, then shake the whistle and tap it on the table. Put the paper clip away before the child comes.
>
> **Test fit, right after printing.** Push a clean straw into each straw hole with a small turn. It must hold when you lift the whistle by the straw, and come out again when you pull. Too loose? One turn of tape round the straw's end that goes into the whistle, never at the mouth end. Not between 5 and 8 mm wide? Use another straw.
>
> **The day before, do steps 1 to 7 on pages 4 and 5 once yourself,** with your own straw. Both whistles must give a clear, steady note with a gentle breath. Only air? Blow a little harder, look for a string in the window, push the straw in deeper. Still silent? Look for a blob or a string in the slot (the thin gap on the straw side of the window) and on the edge, and clear it as above. No better? Print that whistle again before the session, with another spool if this one makes strings. Then throw your straw away.
>
> **What to expect (model estimates).** The small whistle plays the higher note, a clear step up. On a phone the big whistle shows about 750 Hz (730 to 780 is fine) and the small one about 1000 Hz (970 to 1030), about 1.33 times as much. About 9 homes in 10 hear the step clearly.
>
> **Plan the place.** Find a room where everybody else can stay at least 1 m away from the whistle. For "go further", put a free sound app that shows hertz (Hz) on your phone the day before; it needs no account. Is it hard for your child to hear notes apart? Have the app ready for step 7 too.

> *(page 3)*
>
> **Set-up (2 min).** A quiet room with a table and chairs. One new straw for each child, whole, about 20 cm long, with the child's initial on it in pencil or on a bit of tape in the middle. Never cut the straw: its length keeps the window away from the face.
>
> **Stay with the child for the whole session.** **You do:** print, clear and try the whistles, hand out the straws, wash up. **The child does:** pushes the straw in, blows, listens, guesses, compares.
>
> **Ears: this is a whistle.** Blow gently, for 2 slow counts at a time, never as hard as you can. Never blow a whistle near anybody's ear. Everybody else stays at least 1 m away (a big step), and nobody leans over the window. A gentle note is about 85 dB at the blower's own ear. Blown hard right beside an ear it is over 100 dB: that can hurt hearing (model estimates). Only one whistle sounds at a time. About 15 short puffs for each child are enough for one day.
>
> **Breath:** take one calm breath between two puffs. Blow out only: never suck air through the whistle, because a loose bit of plastic could come with it.
>
> **Mouths:** only the straw goes into the mouth, never the whistle. Each child has their own straw: never share one. Has somebody a cold? Do it another day.
>
> **Straws:** sit down while the straw is in your mouth. Never walk or run with it. Take it out of your mouth before you stand up or change whistles.
>
> **Test objects:** the whistles are 120 mm and 150 mm long. Only the straw goes into a whistle: no beads, no beans, no paper, no pencil.
>
> **Check before every session:** look over both whistles, above all the edge in the window and the rim of the straw hole, and the straws. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.
>
> **Stop if** a whistle cracks, a bit breaks off its edge or its rim, a straw splits or goes soft, an ear hurts, or somebody feels dizzy: straw out of the mouth, whistle down, and put the broken part away, out of reach. Dizzy? Sit still and breathe calmly; no more blowing today. A new whistle is printed before the next session, never during it.
>
> **Younger children in the house (under 3):** keep the whistles, the straws and any broken bits out of their reach; they stay away from the table while a whistle sounds.
>
> **Clean-up (3 min):** straws and broken bits go in the bin. The grown-up washes both whistles at the sink, in lukewarm water with a drop of dish soap, rinses them, shakes the water out, empties the sink or bowl straight away and wipes up drips at once. Let them dry overnight with the straw hole down. Then keep them in a closed bag or box, out of reach: whistles come out only with a grown-up. Spilt water on the floor? Wipe it up at once: a wet floor is slippery.
>
> **Ask, don't tell.** At the guess, ask: "What makes you think so?" After the test: "What is different about the two whistles? What did we keep the same?" The child explains first.

**Pages 4, 5 and 6, in full on each:** "A grown-up stays with you. Sit down while the straw is in your mouth. Blow gently, for 2 slow counts, then take one calm breath. Never blow a whistle near anybody's ear. Everybody else stays at least 1 m away. Blow out only, never suck. Only your own straw goes into your mouth, never the whistle."

**Pages 4, 5 and 6, in full on each:** "Something cracks, your straw splits, an ear hurts, or you feel dizzy? Stop: straw out of your mouth, whistle down. Tell your grown-up. The grown-up puts the broken part away, out of reach. A new whistle is printed before the next session, never during it."

## 7. Time
- **Printing:** about 1.1 h, about 31 g (slicer estimate, `release/slicer.json`), one plate.
- **Session:** steps 1 to 4 in 6 min, guess 2, steps 5 to 7 in 5, talk 4, go further 8 = 25 min. Estimates.
- **Grown-up:** clear and try the whistles 10 min the day before; set-up 2 min; clean-up 3 min.

## 8. Home items and why six pages
**Home, needed:** straws (1 new drinking straw for each person, 5 to 8 mm wide, about 20 cm long, whole, paper or plastic); a paper clip (grown-up only); 1 drop of dish soap and lukewarm water. **Nice to have:** tape, pencil, smartphone with a free sound app that shows hertz, closed bag or box. No top-up.

Measured with `tools/page_skeleton.py` at full type size, without pictures on the Grown-up check: on 4 pages it is 45 mm over one page of 267 mm, and the result page is 29 mm over. On 6 pages the drafts of pages 2 to 6 take 126, 205, 183, 232 and 254 mm. Light print tier: no shrink pass needed.

## 9. Words for page 6 (checked against the model)
**What did you see?** My guess was: A, B or C? The small whistle played the higher note. Your breath was just as gentle.

**Why it works.** The note comes from the air inside. Your breath makes it swing to and fro, very fast. The small whistle has a shorter column of air. Shorter air swings to and fro more often. Faster swings make a higher note.

**9–12:** Three quarters of the length: about four thirds as many swings each second. An organ has long pipes for low notes and short pipes for high notes.

If it doesn't work: nine rows in `contract.json` (`failure_rows`).

**Never say** that the small whistle is louder or quieter: loudness is not the question. Never say "exactly" 4/3: breath and printer move it a little.

## 10. Licence
CAND-489: blog post on printing a whistle at several scales (Terence Eden, licence CC BY-SA 4.0, as the blog's copyright page showed on 2026-12-29), https://shkspr.mobi/blog/2013/09/3d-printing-the-2600-whistle/; related post, https://rasterweb.net/raster/?p=8156 (licence not stated). Not in the allowed list: cited only. Redesign from concept: no geometry, text or image copied, and no model file or frequency from either page used.

## 11. Needs a human
- **Do they sound?** Nobody has blown one. The model knows breath and slot, not the finish of the edge. The grown-up blows both the day before.
- **The small slot** (0.83 mm) is the most sensitive size: a string or a blob there silences it.
- **Loudness:** a sound meter at 30 cm and 1 m, gentle and hard. The share of the breath that becomes sound is assumed.
- **Straws:** three household straws (5, 6 and 8 mm, paper and plastic) in both straw holes. An 8 mm straw goes in only about 8 mm deep.

## 12. Changes from the prepared spec
1. Two whistles, 100 and 75 %; the 87.5 % one, the test stand and the S/M/L holes are out (triage). **The title is now "Two Sizes of Whistle"**: "three" would be wrong.
2. A long closed tube with a flat slot instead of a short chamber whistle; a limiter behind the straw. Reasons in section 2.
3. Everybody compares by ear. The phone is the go-further part, so no app is needed.
4. About 750 and 1000 Hz instead of 2400 and 3200 Hz.
5. One straw hole for every straw of 5 to 8 mm. The straw goes from one whistle to the other.
6. New safety lines: blow out only, sit with a straw in the mouth, a pause between puffs, 1 m between a whistle and other people, washing the whistles.
7. Reuse: none. The prepared spec took its straw sizes from the straw ladder (`print/fit_coupon/coupon.py`); the taper no longer needs them.
