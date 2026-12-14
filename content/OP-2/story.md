---
exp_id: OP-2
title: "Infinite Patterns"
band: [6-8, 9-12]
week: 17
tier: core
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, HUMAN_DIRECTIVES 24); words from content/OP-2/script.md; comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (stand and mirrors from experiments/OP-2/cad/op_2.py). This file is written by illustrations/fill_story.py from illustrations/story_src.md (numbers from cad/oracle.json)."
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: title, cover picture (the stand with both foil mirrors on paper at the stairwell window seat, seen from behind; the children look in from the far side), Explorer's Question, facts"
  2: "What you need: who's who, parts tray from the CAD (stand, 2 mirrors), Needed / Nice to have, sizes; Grown-up check (plan, printing, test fit, foil)"
  3: "Grown-up check, continued (test fit with foil, words, set-up, checks, who does what, foil and tape, under 3, story hazards, what to expect, clean-up, Ask, don't tell)"
  4: "comic part 1, panels 1-4 (the lift's mirror corner, Rosa's one candle, she wants 6 in a ring, can two mirrors make them?)"
  5: "comic part 1, panels 5-8 (Hum Room, the recall, Ines printed a stand and two mirrors, Teo stops himself: Guess-then-Go; foil, slots, the test arrow)"
  6: "comic part 1, panels 9-12 (three guesses held by the guessers; tap and go) + Guess first!"
  7: "Build it, steps 1-10 (wrap two mirrors in foil, slot A and slot 45, draw the arrow, stand on the paper)"
  8: "Try it 1 (the first look, steps 11-13) + If it doesn't work"
  9: "Try it 2 (count at 90, 60 and 45, steps 14-24; step 24: 9-12 copy the counts into the Logbook) + My results card"
  10: "What did you find? (guess ticked again, which slot, Rosa's slot) + Try it 3: test your slot with a drawn candle (steps 25-27) + 9-12 Logbook (multiply, a worked CER example, CER) + What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (Teo's wrinkled foil, the clue, rubbed flat: 4, 6, 8; the guesses compared)"
  12: "comic part 2, panels 17-20 (Mira keeps her guess; light bounces; slot 60 gives Rosa's 6 candles; Next Pull: straws)"
  13: "Well done + mark the map (circle 14); The science of mirrors (two diagrams, two sentences, 9-12 lines); Try this too; Show someone"
  14: "Mirrors and patterns in everyday life (4 tiles) + Design your own pattern (type D, the stairwell window seat)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: hard words and where each is first shown, prior knowledge, task (hand-written; not generated)
  - {block: "comic p4-p6", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "mirror (the lift's mirror walls drawn in panel 1; the printed mirrors in panel 7), candle (Rosa's drawing, panel 2), slot (Ines points at the stand's labels, panel 8), foil (Ines holds up a piece, panel 8)", prior: "light goes in straight lines into your eye (restated in panel 6's caption, no earlier booklet needed)", task: "follow the story; hold a guess"}
  - {block: "Guess first p6", reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 writes", hard_words: "slot (the three cards draw each slot as an empty V of two mirror lines)", prior: "the stand's slots 90, 60 and 45 (panel 8)", task: "choose one of three pictures and say why"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads the steps; the child does them with the pictures", hard_words: "shiny side (step 1 picture: the shiny side shown under the foil), slot A (the parts strip shows the stand from above with A, 90, 60 and 45), the real arrow (step 9 picture and How to count), the open end (step 11 picture: the eye at the open end)", prior: "none beyond the comic", task: "wrap, slot, draw, look, count three times; say or write"}
  - {block: "What did you find? and Logbook p10", reader: "6-8 with a grown-up; 9-12 alone", hard_words: "multiply (9-12: slot times count, the table's last column), Claim / Evidence / Reasoning (each with its own question)", prior: "the three counts from page 9 (9-12: copied into the Logbook, step 24)", task: "tick a card, say which slot showed the most, choose Rosa's slot and test it with a drawn candle (steps 25-27); 9-12 fill a 3-row table, read a worked CER example, write their own CER"}
  - {block: "Mark your map and science p13", reader: "grown-up reads; 6-8 draws; 9-12 alone", hard_words: "bounces (the dashed light paths in both diagrams), angle (labelled 90 and 45 on the diagrams), equal wedges (9-12, the diagrams' copies round the circle)", prior: "the child's own counts", task: "draw in circle 14; say an idea first, then read"}
  - {block: "Everyday life and Design your own pattern p14", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "kaleidoscope (tile picture), reflector (tile picture), wedge (the narrow frame drawn at the real 45 angle)", prior: "the stand at slot 45", task: "draw a pattern, tick a guess, check with the stand"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-90.svg, illustrations/guess-same.svg, illustrations/guess-45.svg,
  illustrations/parts.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/try-11.svg, illustrations/try-12.svg, illustrations/try-13.svg, illustrations/try-14.svg, illustrations/try-15.svg, illustrations/try-16.svg,
  illustrations/try-17.svg, illustrations/try-18.svg, illustrations/try-19.svg, illustrations/try-20.svg, illustrations/try-21.svg, illustrations/try-22.svg, illustrations/try-23.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/why-90.svg, illustrations/why-45.svg,
  illustrations/life-room.svg, illustrations/life-kaleido.svg, illustrations/life-reflector.svg, illustrations/life-snow.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py OP-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 9, "p4 6-8": 49, "p5 6-8": 60, "p6 6-8": 46, "p6 9-12": 13, "p9 9-12": 31, "p10 6-8": 48, "p10 9-12": 98, "p11 6-8": 59, "p12 6-8": 60, "p13 6-8": 50, "p13 9-12": 122, "p14 6-8": 60}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 5.0, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 375, "sentences": 29, "max_sentence": 46, "fk": 5.3, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 155, "sentences": 5, "max_sentence": 78, "fk": 12.3, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 838, "sentences": 48, "max_sentence": 44, "fk": 6.1, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 49, "sentences": 8, "max_sentence": 9, "fk": 2.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 60, "sentences": 13, "max_sentence": 11, "fk": 1.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 39, "sentences": 11, "max_sentence": 7, "fk": 0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 28, "sentences": 7, "max_sentence": 7, "fk": -1.0, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "page text", "band": "6-8", "words": 7, "sentences": 1, "max_sentence": 7, "fk": -1.1, "note": "page text"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 13, "sentences": 2, "max_sentence": 8, "fk": 0.6, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 260, "sentences": 34, "max_sentence": 12, "fk": 2.6, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 391, "sentences": 53, "max_sentence": 13, "fk": 1.9, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 133, "sentences": 19, "max_sentence": 12, "fk": 1.1, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 31, "sentences": 2, "max_sentence": 16, "fk": 4.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 373, "sentences": 48, "max_sentence": 12, "fk": 2.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 48, "sentences": 10, "max_sentence": 8, "fk": 0.3, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 98, "sentences": 17, "max_sentence": 11, "fk": 2.6, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 114, "sentences": 8, "max_sentence": 26, "fk": 6.8, "note": "adult helper"}
    - {"page": 10, "block": "Try it steps", "band": "gu-reads", "words": 55, "sentences": 9, "max_sentence": 12, "fk": 1.6, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 59, "sentences": 14, "max_sentence": 8, "fk": 0.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 10, "max_sentence": 10, "fk": 2.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 34, "sentences": 5, "max_sentence": 11, "fk": 2.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 33, "sentences": 5, "max_sentence": 9, "fk": 2.0, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 17, "sentences": 3, "max_sentence": 9, "fk": 0.5, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 5, "sentences": 1, "max_sentence": 5, "fk": -1.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 61, "sentences": 7, "max_sentence": 15, "fk": 3.5, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 56, "sentences": 8, "max_sentence": 11, "fk": 0.4, "note": "page text"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 127, "sentences": 11, "max_sentence": 21, "fk": 3.4, "note": "adult helper"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 29, "sentences": 9, "max_sentence": 6, "fk": 2.8, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 31, "sentences": 4, "max_sentence": 11, "fk": -0.4, "note": "page text"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 145, "sentences": 12, "max_sentence": 24, "fk": 3.3, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 14 · The stairwell · OP-2 Light</p>

# Infinite Patterns

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
What changes how many copies two mirrors can make?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Printed: 3 parts,** 1 stand (size M) and 2 mirrors (one size). Stand L has wider slots, for a mirror that is tight (test fit below). Print this booklet at 100 % (page 14 is a template).

**Needed:** aluminium foil: 5 pieces, each about 10 × 12 cm (2 to wrap the mirrors, 2 spare for a re-wrap, 1 for the test fit) · tape: about 16 short strips (4 per mirror to wrap, 8 more for a re-wrap) · paper: 2 sheets, A4 or similar (one to draw on, one folded to rub the foil flat), and a scrap for a strip if a slot is loose · markers: 1 dark marker (for the arrow).

**Nice to have:** pencils or markers, in colours (write, or say it; map; page 14) · journey map, A3 or 2 × A4 (mark circle 14) · yoghurt pots (keep the parts) · a smartphone with torch and camera (a photo of your pattern).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13 (to the end of Why it works). Another day: Try this too and page 14. Pause? After the count at 90 (step 16): leave the stand on the paper, out of reach of children under 3 (bin any broken bit at once), and go on at step 17. Moved or knocked? Holding the stand, re-centre the arrow. **Times:** printing about 1.4 h, 45 g (model estimates), a day ahead; test fit 2 min; test fit with foil 1 min; foil and tape 4 min; set-up 2 min; session 40 min (6–8) or 50 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/OP-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. Print the mirrors on a smooth plate if you have one. Only a textured plate? Turn on ironing for the top surface; the foil goes on that smoother face. **Clear the prints:** peel off any loose strings or thin edges with your fingers only, no blade.

**Test fit (2 min), right after printing,** so a reprint is done before session day. Push one mirror into slot A. Push the other mirror into slot 90, then 60, then 45. Each time it must slide in with a gentle push, reach the end of the slot and stand up straight on its own. Each mirror must also lie flat; if one rocks, print it again. Leans or wobbles: fold a strip of paper into the slot. Tight: never force, cut or sand it; print the stand L (`fit_variants.3mf`, about 0.5 h and 13 g, model estimates). A new part is printed before the next session, never during it.

**No glass mirrors:** the mirrors are printed and wrapped in kitchen foil. **Foil and tape (4 min), the day before:** tear 5 pieces of foil, each about 10 × 12 cm. Tear about 16 short strips of tape and stick them along the edge of a plate, ready for the session. The roll's cutting edge and any scissors stay with you (9–12: child-safe scissors only, with you there), and so do the tape dispenser's teeth.
:::

+++ page bom adult adult2

::: grown-up
**Test fit with foil (1 min):** wrap one mirror with the fifth piece of foil as in Build steps 1 to 4 (foil folded onto the back and taped), then push it, long 9 cm edge down, into slot A and into slot 45. It must still slide in. Then unwrap it: the child wraps in the session. Tight: never force it; print the stand L now, before the session.

**Words you may need:** the slot numbers are the angle between the two mirrors, in degrees. The real arrow is the one the child draws on the paper; every other arrow is seen in the mirrors.

**Session day, set-up (2 min).** Use a flat, steady table in good light, near a window or under a room light. Put the paper near the edge of the table, the open end of the mirrors towards the child, so the child can kneel with one eye just above the mirror tops (9.5 cm up). Can't kneel? Sit, and put the paper and the stand on a low stool or a chair seat, so the open eye is just above the mirror tops. Put out the stand, the two mirrors, the foil pieces, the tape strips, two sheets of paper and a dark marker. The built stand tips over at a light push: whoever moves a mirror or the paper holds the stand still with the other hand, or you hold it.

**Check before every session:** the thin walls between the slots of the stand, and the corners of each mirror. A broken bit: bin it straight away. **Stop if** the stand or a mirror cracks, or a wall between the slots breaks: put the parts away and print a new part before the next session.

**Stay with the child for the whole session.** **You do:** print, test the fit, tear the foil and the tape strips, hold the foil or fold a corner if asked, push in a mirror that is stiff but goes in (never force it), hold the stand if asked, and stay. **The child does:** guesses, wraps and tapes the foil, puts the mirrors in the slots, holds the stand while moving a mirror, draws, looks, counts, and says or writes the results (or says them while you write).

**Foil and tape.** Fold every foil edge onto the back of the mirror and tape it down, so no edge sticks out. Foil and tape never go in the mouth. Put only drawings on paper between the mirrors: no beads, coins, marbles or other small things.

**Younger children in the house (under 3):** bin any broken bit at once, such as a snapped wall from between the slots or a mirror corner, and keep the parts, the tape and the foil scraps out of their reach. Every whole part is bigger than 30 mm; there are no small parts.

**In the story,** Teo rides the lift with a grown-up, Signora Rosa; the printer runs with the children away from it; the lift has glass mirrors; and the children sit by the stairwell window. The lift's mirrors are fixed to the wall: look, don't touch; at home never use a glass mirror, only the foil mirrors. By the stairwell window: only with the window closed, never stand on the window seat, never play on the stairs. The candles are only drawn on paper: never use a real candle or flame near the mirrors or the paper.

**What to expect (for you only).** Model estimates, not a bench test. The child counts with the open eye just above the mirror tops, about 2 cm past their far ends; from 30 cm above, only the real arrow shows. The first look is usually wobbly and blurry, about 3 to 5 arrows: that is planned, and the fix is in the box on page 8. The expected counts are upside down on page 10; read them only after the child has counted.

**Clean-up (3 min), straight after the session:** take the mirrors out of the stand. Keep the printed parts together, with their foil on, in a yoghurt pot or bag out of reach of children under 3; page 14 uses them again. Recycle clean foil scraps and paper; broken bits go in the bin.

**Ask, don't tell.** Let the child build and test; don't take over, and step in at once for safety. At the guess: "Which slot? Why do you think so?" Let the first look surprise them, then give the smallest hint first: "What does the foil look like close up?" After the counts: "What made you keep or change your guess?" Let the child explain first, before you read page 13 together. Link back: "How does light travel from a thing into your eye?" Next day: "Where else have you seen two mirrors?" Don't turn every step into a question: let them look and count in peace. If their way of holding, wrapping or counting works, let it stand; yours is not the only way.
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:26mm}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which slot will show the most arrows? Point to A, B or C. Say it or write it.

<div class="choice-grid three" markdown="1">
<div markdown="1">![](illustrations/guess-90.svg)
**A** 90</div>
<div markdown="1">![](illustrations/guess-same.svg)
**B** all the same</div>
<div markdown="1">![](illustrations/guess-45.svg)
**C** 45</div>
</div>

**Ages 9–12:** "My guess: slot ___ shows the most arrows, because ___." Say it or write it.
:::

<p class="skip">The steps start on the next page.</p>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33.6mm);gap:1.5mm 3.5mm}.g5 figure.fig{margin:0 0 .8mm}.g5 figure.fig svg{max-height:none}.rc{display:grid;grid-template-columns:1fr 62mm;gap:0 6mm;align-items:start}.rc p{margin:1mm 0}.g3{display:grid;grid-template-columns:92mm 41mm 41mm;gap:1.5mm 4mm}.g3 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.r23{grid-column:2 / span 2}.g2i{display:grid;grid-template-columns:41mm 41mm;gap:1.5mm 4mm}.g2i figure.fig{margin:0 0 .8mm}.g2i figure.fig svg{max-height:none}.box.fix figure.rubfig{float:right;width:40mm;margin:0.6mm 0 0.5mm 3mm;padding:0}.box.fix figure.rubfig svg{width:40mm;height:auto;max-height:none}.box.fix figure.rubfig figcaption{display:none}</style>

## Build it

<span class="reader">grown-up reads</span> A grown-up stays with you. Work on a flat, steady table. Fold every foil edge onto the back and tape it down. Foil and tape never go in the mouth. Fiddly? A grown-up holds the foil or folds a corner. Stiff? A grown-up pushes the mirror in. Never force it.

![](illustrations/parts.svg){.strip}

**The stand has four slots.** One mirror always stays in slot A. The other mirror goes in slot 90, 60 or 45. The slot number is the angle between the mirrors. 90 is wide open. 45 is narrow.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Lay a piece of foil on the table, shiny side down.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Put a mirror in the middle of the foil. Its smoother-feeling side goes down.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Fold the foil edges onto the back of the mirror.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Tape the folded edges down on the back: 4 strips of tape.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Press the foil flat on the front with your fingers. The front is the side with no tape.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Do steps 1 to 5 with the other mirror.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Push one mirror into slot A. Long 9 cm edge down, tape facing out, to the corner.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Push the other mirror into slot 45. Long 9 cm edge down, tape facing out, to the corner.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Draw an arrow in the middle of the paper. It is about 2 cm long and points across.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Put the stand on the paper, at the table edge. The open end faces you. The arrow lies across the middle line. It is halfway from the stand to the mirror ends. That is about 6.5 cm from the corner.

</div>
</div>

+++ page build

## Try it 1: the first look

<span class="reader">grown-up reads</span> A grown-up stays with you. Foil and tape never go in the mouth. Hold the stand with one hand whenever you move a mirror. Or a grown-up holds it.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/try-11.svg)

**11. Try it:** Kneel at the table edge. Can't kneel? Sit, with the paper and stand on a low stool. Look in from the open end. Close one eye, or cover it with your hand. Hold your open eye about 1 cm above the mirror tops. Stay about 2 cm past their far ends, on the middle line. Can you count the arrows?

</div>
<div class="r23" markdown="1">
<div class="g2i" markdown="1">
<div markdown="1">

![](illustrations/try-12.svg)

**12.** Say what you see, or write it: sharp, or wobbly and blurry?

</div>
<div markdown="1">

![](illustrations/try-13.svg)

**13.** Holding the stand, slide the paper a little. Watch the arrows.

</div>
</div>

Hard to count? Use the box's first row. Sharp? Don't count yet: go to Try it 2.

</div>
</div>

::: fix If it doesn't work
![](illustrations/fix-rub.svg){.rubfig}
- **Arrows wobbly, blurry or hard to count?** Keep that result: say it or write it. Holding the stand, pull one mirror out of its slot. Rub the foil flat with a folded sheet of paper. Go from the middle out, or a grown-up rubs it. Push the mirror back in. Long 9 cm edge down, tape facing out, to the corner. Do the same with the other mirror. Still wobbly? Peel off the old foil and tape. Lay a spare piece of foil on the table, shiny side down. Wrap the mirror again, smoothing the foil as you go. Fold every foil edge onto the back and tape it down. Holding the stand, slide the paper. The arrow sits in the middle.
- **Still blurry after a new wrap?** Does the mirror face feel bumpy? A grown-up prints new mirrors before the next session.
- **Only one or two arrows, or no more at 45 than at 60?** Your eye is too high or too far away. Close one eye, or cover it with your hand. Bring the open eye down, just above the mirror tops. Stay about 2 cm past their far ends. Count again.
- **Too dark to count?** Move to a window, or switch on a room light.
- **A gap or a double line where the mirrors meet?** Holding the stand, push both mirrors right to the slot ends.
- **A mirror leans or wobbles in its slot?** Fold a strip of paper into the slot.
- **A mirror won't go in?** Never force it. A grown-up prints the stand L before the next session.
- **Your arrow touches a mirror?** Holding the stand, slide the paper. The arrow sits in the middle.
- **The stand tips over or slides?** Stand it up on a flat table. Push both mirrors back in. Long 9 cm edge down, tape facing out, to the corner. Holding the stand, slide the paper. The arrow sits in the middle.
- **One arrow more or less?** Start at the real arrow and go round once. Count again.
- **At slot 45, one arrow dim?** The farthest is the dimmest. Look again, or rub the foil flatter.
- **A part cracks or a slot wall breaks?** Stop. Put the parts away. A grown-up bins any broken bit at once. A grown-up prints a new part before the next session.
:::

+++ page build

## Try it 2: count at 90, 60 and 45

<span class="reader">grown-up reads</span> A grown-up stays with you. Stiff in its slot? A grown-up helps. Never force it. Hold the stand with one hand, or a grown-up holds it.

**How to count:** Kneel at the table edge. Can't kneel? Sit, with the paper and stand on a low stool. Look in from the open end. Close one eye, or cover it with your hand. Hold your open eye about 1 cm above the mirror tops. Stay about 2 cm past their far ends, on the middle line. Your eye is then about 9.5 cm above the paper. It is about 11 cm from the corner. Count every arrow you see, the real one too. Start at the real arrow, the one between the two mirrors. Go round once. Count again. Not the same number? Count a third time and use the middle number. Say each count, or write it on your card. A grown-up can write it, or hold the stand.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/try-14.svg)

**14.** Holding the stand, move the mirror to slot 90. Long 9 cm edge down, tape out, to the corner.

</div>
<div markdown="1">

![](illustrations/try-15.svg)

**15.** Holding the stand, slide the paper. The arrow sits in the middle again. It is halfway from the stand to the mirror ends.

</div>
<div markdown="1">

![](illustrations/try-16.svg)

**16.** Count the arrows at slot 90. One eye shut or covered, the other just above the mirror tops.

</div>
<div markdown="1">

![](illustrations/try-17.svg)

**17.** Holding the stand, move the mirror to slot 60. Long 9 cm edge down, tape out, to the corner.

</div>
<div markdown="1">

![](illustrations/try-18.svg)

**18.** Holding the stand, slide the paper. The arrow sits in the middle again. It is halfway from the stand to the mirror ends.

</div>
<div markdown="1">

![](illustrations/try-19.svg)

**19.** Count the arrows at slot 60. One eye shut or covered, the other just above the mirror tops.

</div>
<div markdown="1">

![](illustrations/try-20.svg)

**20.** (9–12: from your counts at 90 and 60, write your guess for slot 45, and why.)

</div>
<div markdown="1">

![](illustrations/try-21.svg)

**21.** Holding the stand, move the mirror to slot 45. Long 9 cm edge down, tape out, to the corner.

</div>
<div markdown="1">

![](illustrations/try-22.svg)

**22.** Holding the stand, slide the paper. The arrow sits in the middle again. It is halfway from the stand to the mirror ends.

</div>
<div markdown="1">

![](illustrations/try-23.svg)

**23.** Count the arrows at slot 45. One eye shut or covered, the other just above the mirror tops.

</div>
</div>

<div class="rc" markdown="1">
<div markdown="1">

**My results card** (arrows, the real one too)

| | slot 90 | slot 60 | slot 45 |
|---|---|---|---|
| **count 1** | &nbsp; | &nbsp; | &nbsp; |
| **count 2** | &nbsp; | &nbsp; | &nbsp; |
| **count 3** (only if 1 and 2 differ) | &nbsp; | &nbsp; | &nbsp; |
| **my count** | &nbsp; | &nbsp; | &nbsp; |
| **9–12: my guess** | – | – | &nbsp; |

</div>
<div markdown="1">

**Fair test:** same arrow, same paper, eye in the same place. Only the slot changes.

**24.** (9–12: write your three counts and your 45 guess in the Logbook on the next page too.)

</div>
</div>

+++ page build

<style>.g2{display:grid;grid-template-columns:1fr 1fr;gap:1.5mm 6mm}.tick3{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;align-items:center;margin:1mm 0 2mm}.tick3 figure.fig{margin:0}.tick3 figure.fig svg{max-height:none}.tick3 p{margin:0;text-align:center}.page.build .wline{height:7mm;border-bottom:0.3mm solid #8c959f;margin:0 0 1.5mm}.page.build .upside{transform:rotate(180deg)}.page.build .upside p{margin:0 0 1mm}.page.build .box.grown-up{margin:1.5mm 0 0}.page.build .box.grown-up:not(:has(.upside)){column-count:1;padding:1.2mm 3mm;margin:1mm 0 1.5mm}.box.try{border:0.6mm solid #e07a5f;border-radius:2.5mm;padding:1.2mm 3mm;margin:1mm 0 1.5mm;background:#fff}.box.try p{margin:0 0 1mm;line-height:1.35}.g3t{display:grid;grid-template-columns:repeat(3,1fr);gap:1mm 4mm}.g3t figure.fig{margin:0 0 .6mm}.g3t figure.fig svg{max-height:none}.page.build p.cer-ex{border-left:0.6mm solid #8c959f;padding:0.6mm 0 0.6mm 2.5mm;margin:1mm 0 1.5mm}.g3t .st{display:grid;grid-template-columns:20mm 1fr;gap:0 2mm;align-items:start}.g3t .st figure.fig{grid-row:1}.g3t .st p{grid-row:1}.cer{display:grid;grid-template-columns:auto 1fr;gap:0 3mm;align-items:end;margin:0 0 1.5mm}.cer p{margin:0}.cer .wl{border-bottom:0.3mm solid #8c959f;height:7mm}.page.build .box.grown-up:has(.upside){column-count:1}</style>

## What did you find?

Your guess: A, B or C? Tick it again. Did your counts match your guess?

![](illustrations/tick-cards.svg){.strip}

Which slot showed the most arrows? Not sure yet? That is a real answer too.

**Signora Rosa wants 6 candles in a ring.** Which slot will you use? Slot ____. Say or write why.

::: try Try it 3: test your slot
<span class="reader">grown-up reads</span> A grown-up stays with you. Hold the stand, or a grown-up holds it.

<div class="g3t" markdown="1">
<div class="st" markdown="1">

![](illustrations/try-25.svg)

**25.** Holding the stand, move the mirror to the slot you chose.

</div>
<div class="st" markdown="1">

![](illustrations/try-26.svg)

**26.** Draw a small candle next to the arrow, not touching a mirror.

</div>
<div class="st" markdown="1">

![](illustrations/try-27.svg)

**27.** Count the candles, one eye shut or covered. 6? That is Rosa's slot. Not 6? Try another.

</div>
</div>
:::

### 9–12 Logbook

<div class="nine-twelve" markdown="1">

<div class="g2" markdown="1">
<div markdown="1">

Multiply each slot number by your count.

| slot | my count | slot × my count |
|---|---|---|
| 90 | &nbsp; | &nbsp; |
| 60 | &nbsp; | &nbsp; |
| 45 | &nbsp; | &nbsp; |

What do you notice about the last column?

</div>
<div markdown="1">

Your guess for slot 45: ____. Your count at slot 45: ____. What happened?

<p class="cer-ex"><b>Teo's example (the lift).</b> Claim: the lift's two mirror walls made copies of me. Evidence: I counted 2 Teos waving back, 3 with me. Reasoning: light from me bounced off each mirror into my eye.</p>

</div>
</div>

<div class="cer" markdown="1">
<p><b>Claim.</b> What did you see?</p><div class="wl"></div>
<p><b>Evidence.</b> Which numbers in your table show it?</p><div class="wl"></div>
</div>

**Reasoning.** Why does the slot change the count? Compare the columns slot and my count.

<div class="wline"></div>

</div>

::: grown-up What to expect (grown-up only, printed upside down)
<div class="upside" markdown="1">

Model estimates, not a bench test. 90: 4 arrows; 60: 6; 45: 8, the real one too. With dull foil the farthest arrow at 45 can be too dim, so one fewer is possible.

With wrinkled foil every slot looks blurry, about 3 to 5 arrows: rub the foil flat and count again. If 45 shows no more arrows than 60 or 90, the eye was too high or too far: count again from just above the mirror tops. Each slot × count comes to about 360; a smaller number at 45 means one dim arrow was missed. Rosa's card: the slot that shows 6. Next-door arrows point opposite ways round (mirror-reversed).

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box.grown-up,.page.life .box.grown-up,.page.build .box.grown-up.one{column-count:1;line-height:1.35;margin:1.5mm 0}.page.finish .box.why p{margin:0 0 .8mm}.page.finish p{margin:0 0 1.2mm}.why3{display:grid;grid-template-columns:44mm 44mm 1fr;gap:3mm;align-items:center}.why3 figure.fig{margin:0}.why3 figure.fig svg{max-height:none}.why3 p{margin:0 0 1mm}.page.finish .bubbles{grid-template-columns:1fr 1fr}</style>

<div class="half-title">Well done, explorer!</div>

::: stamp Mark your map
<div class="side-grid" style="grid-template-columns:1fr 84mm;gap:4mm;align-items:center" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Well done, explorer! Pick one slot you counted. Draw that many arrows in a ring in map circle 14. Then colour Coil's trail to circle 15. Or tell a grown-up what to draw. **9–12:** You may add three words.

</div>
<div markdown="1">

![](illustrations/mapmark.svg){.comic}

</div>
</div>
:::

<div class="half-title">The science of mirrors</div>

::: why Why it works
<div class="why3" markdown="1">
<div markdown="1">

![](illustrations/why-90.svg)

</div>
<div markdown="1">

![](illustrations/why-45.svg)

</div>
<div markdown="1">

<span class="reader">read aloud</span> Say your idea first. Why did one slot show more?

Light still goes in straight lines. It **bounces** off the mirrors into your eye. A **smaller angle** fits **more arrows** round the circle.

</div>
</div>

**9–12:** Say or write yours first. Then check. Light still goes in straight lines, bouncing at each mirror. Each mirror makes a copy of the arrow. Each copy is reflected in the other mirror, and that copy again in the first. The arrows, the real one too, fill the circle in equal wedges. For these slots, that is 360 ÷ the angle.
:::

::: grown-up Try this too (optional, any day)
A grown-up stays. Only drawings on paper between the mirrors: no beads, coins, marbles or other small things, no real candle, no glass mirror. Never force a mirror into a slot. Foil and tape never go in the mouth. Set-up: one mirror in slot A, one in the slot you choose. Each goes long 9 cm edge down, tape facing out, to the corner. Hold the stand while you move a mirror. Kneel at the table edge (or sit, all on a low stool) and look in from the open end. Close one eye, or cover it with your hand. Hold your open eye about 1 cm above the mirror tops, 2 cm past their far ends. Start at the real drawing; go round once.
:::

**6–8:** draw a star or a face between the mirrors. Choose the slot. Guess how many, then count.

**9–12:** choose one thing to change, and name it. Keep the rest the same. Guess first, then test. Then look: which way do next-door arrows point?

**Show someone** <span class="reader">before clean-up</span> Show someone you choose, not a child under 3. Ask them to guess the count at one slot. Then let them look.

**9–12:** explain your slot × count table.

+++ page life

<style>.page.life p{margin:0 0 1.2mm}.page.life .tiles{grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:2mm 2.2mm}.page.life .tile figure.fig svg{max-height:26mm}</style>

<div class="half-title">Mirrors and patterns in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-room.svg)

**Changing room.** Two mirrors show your back.

</div>
<div class="tile" markdown="1">

![](illustrations/life-kaleido.svg)

**Kaleidoscope.** Mirrors in a tube make patterns.

</div>
<div class="tile" markdown="1">

![](illustrations/life-reflector.svg)

**Bike reflector.** Tiny corners send car light back.

</div>
<div class="tile" markdown="1">

![](illustrations/life-snow.svg)

**Snowflake.** Six arms that match. No mirrors.

</div>
</div>

<div class="half-title">Design your own pattern!</div>

<span class="reader">grown-up reads</span> Draw a pattern in the white wedge, with a big F. A big F shows if it flips. Will the next F look the same, or back to front? Tick one.

::: grown-up
A grown-up stays with you. Foil and tape never go in the mouth. Never force a mirror into a slot. Set-up: one mirror in slot A, the other in slot 45. Each goes long 9 cm edge down, tape facing out, to the corner. Draw near the middle of the white wedge, not touching the lines. Hold the stand while you set it on the grey area, the mirrors on the two lines. Kneel at the table edge (can't kneel? sit, with the paper and stand on a low stool) and look in from the open end. Close one eye, or cover it with your hand. Hold your open eye about 1 cm above the mirror tops, 2 cm past their far ends. Start at your drawing and go round once. Clean-up: mirrors out of the stand, parts back in their pot.
:::

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
