---
exp_id: EM-2
title: "Which Way is North?"
band: [6-8, 9-12]
adventure: 31      # the station ordinal (cover 'Adventure 31', map circle 31)
week: 40
tier: core
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py EM-2); words from content/EM-2/script.md after the stage 2C fixes (judges/logs/EM-2/script_review_fixes.md); comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (cadfig.py: the CAD solids of experiments/EM-2/cad/em_2.py and the EM-1 wand, used as printed)."
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (roof terrace in fog, blank signpost, bowl and two floats on the tray; no float on the water), Explorer's Question, facts"
  2: "What you need: who's who, parts tray from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, test fit, clips)"
  3: "Grown-up check, continued (set-up, magnet, water, supervision, test objects, check before every session, under 3, story hazards, what to expect, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the foggy roof, the signpost, the sea to the south, the weathervane) + Explorer's Question"
  5: "comic part 1, panels 5-8 (the wand off its high shelf, the recall, bowl and floats, the strokes)"
  6: "comic part 1, panels 9-12 (three guesses) + Guess first!"
  7: "Get ready, steps 1-6"
  8: "Try it, steps 7-14 + help for steps 7 to 21"
  9: "Float B and a steel thing, steps 15-21; 9-12 readings and tables"
  10: "What did you see? (tick rows) + 9-12 Logbook + If it doesn't work + Stop here"
  11: "comic part 2, panels 13-16 (wand by the bowl; to its shelf; float A back, float B stays) + the answer"
  12: "comic part 2, panels 17-20 (keep the tick; the result; Story Return: the signpost; Next Pull: a shake)"
  13: "Well done + map (circle 31, trail to 32); the science of the compass; Show someone; Magnets in everyday life (4 tiles)"
  14: "Try this too (another day) + Finish the compass rose (type F)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 line; the child ticks a picture; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written; not generated)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "stroked, paper clip, north (the cover: the floats with their clips on the tray; the blank signpost)", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "signpost (panel 1, beside Ines), weathervane (panel 4, on the far chimney), wand (panel 5, in Ines's hand), float (panel 7, two on the tray), strokes (panel 8, the wand over float A), half-turn nudge (panel 9, Ines's finger draws half a circle)", task: "follow the story; choose a guess (p6)"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a picture", new_words: "none new (the three cards are the children's guesses)", task: "tick a picture, say or write it"}
  - {block: "Get ready and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "fill line (step 2's picture), dot end (step 3's picture), tray (parts strip), rim, tick (9-12 readings: the bowl's rim in step 1)", task: "one action per step, each pictured; fill the tables (9-12)"}
  - {block: "What did you see? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", task: "tick a picture in each row"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line with a space)", task: "fresh readings and three short answers"}
  - {block: "comic p11-p12 and the answer", reader: "6-8 read-aloud", new_words: "weak magnet, Earth (the answer box with the contrast picture), evidence (panel 17, Pia's Logbook)", task: "follow the result in the children's words"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 31 (the map picture beside it), north-south line (the science picture: red arrows to N and S)", task: "draw; listen; show someone"}
  - {block: "Try this too, everyday life and compass rose p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "compass (the walker's compass tile), compass rose (the board in the activity)", task: "choose a room (6-8) or a change (9-12); listen and talk; write E, S, W and draw the clip"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg, illustrations/comic-1.svg ... comic-5.svg, illustrations/guess-spin.svg, guess-wand.svg, guess-back.svg, illustrations/parts-7.svg, step-1.svg ... step-21.svg, tick-guess.svg, tick-a.svg, tick-b.svg, contrast.svg, mapmark.svg, stamp.svg, why.svg, life-compass.svg, life-phone.svg, life-fridge.svg, life-birds.svg, activity.svg]
reading_check:   # GENERATED by tools/reading_check.py EM-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 15, "p4 6-8": 60, "p5 6-8": 53, "p6 6-8": 12, "p6 9-12": 9, "p9 9-12": 83, "p10 6-8": 30, "p10 9-12": 102, "p11 6-8": 59, "p11 9-12": 82, "p12 6-8": 60, "p13 6-8": 36, "p13 9-12": 106, "p14 6-8": 55, "p14 9-12": 47}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 3.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 266, "sentences": 24, "max_sentence": 38, "fk": 4.4, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 176, "sentences": 6, "max_sentence": 95, "fk": 11.0, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 752, "sentences": 50, "max_sentence": 38, "fk": 4.9, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 48, "sentences": 10, "max_sentence": 9, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 4, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 3.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 53, "sentences": 7, "max_sentence": 10, "fk": 1.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 12, "sentences": 3, "max_sentence": 7, "fk": -0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 21, "sentences": 7, "max_sentence": 5, "fk": -2.1, "note": "grown-up reads the 6-8 line; the child ticks a picture; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 2.3, "note": "grown-up reads the 6-8 line; the child ticks a picture; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 218, "sentences": 24, "max_sentence": 18, "fk": 1.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 213, "sentences": 31, "max_sentence": 14, "fk": 0.8, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 140, "sentences": 18, "max_sentence": 12, "fk": 1.1, "note": "grown-up reads each step aloud; the child turns, counts and compares with the guess"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 83, "sentences": 10, "max_sentence": 13, "fk": 4.0, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 151, "sentences": 15, "max_sentence": 24, "fk": 2.2, "note": "grown-up reads each step aloud; the child turns, counts and compares with the guess"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 30, "sentences": 3, "max_sentence": 12, "fk": 2.1, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 83, "sentences": 11, "max_sentence": 11, "fk": 2.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "page text", "band": "9-12", "words": 19, "sentences": 4, "max_sentence": 8, "fk": -0.7, "note": "page text"}
    - {"page": 10, "block": "If it doesn't work", "band": "gu-reads", "words": 160, "sentences": 26, "max_sentence": 12, "fk": 0.7, "note": "adult helper, reading it with the child"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 48, "sentences": 9, "max_sentence": 9, "fk": -1.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 11, "sentences": 2, "max_sentence": 7, "fk": -1.6, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 82, "sentences": 7, "max_sentence": 18, "fk": 2.9, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 14, "max_sentence": 9, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 33, "sentences": 5, "max_sentence": 11, "fk": 0.9, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 15, "sentences": 2, "max_sentence": 8, "fk": 1.5, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 13, "block": "Everyday life tiles", "band": "6-8", "words": 51, "sentences": 10, "max_sentence": 9, "fk": 0.0, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 21, "sentences": 4, "max_sentence": 9, "fk": -0.6, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": 0.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 87, "sentences": 8, "max_sentence": 18, "fk": 4.2, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 0.5, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 35, "sentences": 5, "max_sentence": 11, "fk": 0.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 20, "sentences": 3, "max_sentence": 9, "fk": 0.6, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 47, "sentences": 5, "max_sentence": 17, "fk": 3.4, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 264, "sentences": 19, "max_sentence": 49, "fk": 4.0, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 31 · The Rooftop · EM-2 Magnets</p>

# Which Way is North?

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can a stroked paper clip on water show us where north is?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

**Needed:** paper clips: 2 steel paper clips, 30 to 55 mm long, the same size, plain or plastic-coated (check: the wand lifts one clip from the box, float A's; float B's clip never touches the wand) · water, about 200 ml (to the fill line), and a jug · tape, about 2 cm wide: 2 strips about 6 cm · a tray, or a tea towel · a steel spoon or a steel tin lid, 30 mm or bigger (step 21; check: the wand pulls it, as many stainless spoons do not) · a yoghurt pot (keeps the parts).

**Nice to have:** journey map, A3 or 2 × A4 (circle 31) · coloured pencils or felt pens (map and page 14) · a ruler (9–12; no ruler: hand widths) · a pencil (to write the Logbook; or say it aloud).

**Sizes:** one bowl and two floats, no sizes to choose. The wand is the one from the magnet station, already made. No wand? Print it from the magnet station's print pack `dist/print/EM-1/`; a grown-up glues the magnet in, as that station says.

::: grown-up Grown-up check

**Plan.** Essential: up to page 13. Another day: page 14 (Try this too and the compass rose). Pause? After step 6: put float A in the pot and the wand on its shelf; go on at step 7. **Times:** print a day ahead, about 2 h, about 65 g (model estimates); test fit 6 min; clips 3 min; set-up 5 min; session 35 min (6–8) or 45 min (9–12); clean-up 3 min. Try this too is not in these times.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/EM-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 2 plates. **Clear the prints:** peel off any brim or loose strings with your fingers only, never a blade.

**Test fit (6 min), right after printing,** so a reprint is done before session day. Fill the bowl to the fill line over the sink and wait 5 minutes: no drop may come through. Lay a clip in each float's channel: it must lie between the channel's ends. Set each empty float on the water: it floats flat. A bowl that drips is reprinted before session day. **A new part is printed before the next session, never during it.**

**Clips (3 min), the day before (you only).** **Never straighten or bend a clip:** its ends are sharp. Press one clip into each float, along the arrow, between the channel's ends. Tape it flat with one 6 cm strip across the float. The clips stay taped in the floats from then on.

:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued

**Session day, set-up (5 min).** Put the tray on an indoor table, at least 2 m from radiators, metal table legs, speakers, phones and other magnets. Stand the bowl on the tray. Pick a high shelf, or another room: the wand's shelf, 2 m away or more from the bowl. Put the wand back on its high shelf whenever it is not in use. Float B waits in the pot on another table, 2 m from the wand.

**The magnet.** "**Magnets:** at most one magnet per build; it is either at least 25 mm in one dimension (large enough not to be swallowed, so it may be handled loose) or fully glued inside a printed cavity. Even when one session uses more than one build, never more than one loose magnet is out at a time — two loose magnets can snap together through skin if swallowed." Here: one magnet only, sealed inside the wand. Keep the wand at least 10 cm from phones and cards, and away from anyone with a pacemaker or other implant.

**Water.** Over a tray, about 200 ml. The bowl is not for food or drink. Wipe spills at once, so nobody slips on a wet floor. The water is for the floats only: nobody drinks it.

**Stay with the child for the whole session.** **You do:** print, tape the clips in, pour the water if needed, put the wand on its shelf. **The child does:** guesses, gives the strokes, floats the floats, gives each half-turn nudge, reads the dot end and says or writes what they see. Hard to hold or nudge? You hold float A flat or give the nudge; the child says when.

**Test objects:** every printed part is bigger than 30 mm; the clips are 30 to 55 mm and taped in; the spoon or lid is 30 mm or bigger. No coins, beads or loose clips.

**Check before every session:** look over the bowl, both floats (their thin edges) and the wand for cracks, and each clip's tape. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bowl leaks, a float or the wand cracks, or a clip comes loose from its tape: lift the floats out, pour the water into the sink, put the clip in the pot, out of reach. You re-tape the clip; a new part is printed before the next session. A cracked wand goes in a closed pot, out of reach, and is reprinted (magnet station pack) before the next session.

**Younger children in the house (under 3):** bin a snapped edge of a float or any cracked bit at once, and store the floats, the clips and the wand in a closed pot out of their reach.

**In the story** the children are on a roof terrace behind a tall railing, with a grown-up beside them. At home, do this at an indoor table: never on a roof, a balcony or a window sill, and nobody climbs a railing. Nobody climbs to the wand's shelf: you put the wand there.

**What to expect (model estimates).** With the wand next to the bowl, float A's dot end swings about 80° to the wand. With the wand on its shelf, float A settles on one rim mark, give or take one tick; float B stays where it is turned. Some floats wobble by up to two ticks.

**Clean-up (3 min):** pour the water into the sink, dry the bowl and the floats, empty the jug and wipe the tray. The clips stay taped in. Keep the bowl, both floats and the wand in a pot: the compass is used again at a later station. Broken bits go in the bin.

**Ask, don't tell.** Let the child do the steps; do not take over. At the guess, ask: "Why do you think so?" When the dot end goes to one thing, let it surprise them, then ask the smallest question: "What is close to the bowl?" The child explains first, before you read page 11. After the last try, ask: "Was your guess right? What did you see that changed your mind?" Don't quiz at every pause and don't say "north" before the floats settle; step in only for the clips, the pouring and the wand, or with the smallest hint. Link back: "What did the wand do to steel through card?" Next day, ask: "Which float would you use to find north?"

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

::: question Explorer's Question
Can a stroked paper clip on water show us where north is?
:::

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! What will float A do? Tick one. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-spin.svg)
☐ spin round</div>
<div markdown="1">![](illustrations/guess-wand.svg)
☐ follow the wand</div>
<div markdown="1">![](illustrations/guess-back.svg)
☐ turn back</div>
</div>

**9–12:** After a half-turn nudge, float A will ___, because ___.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## Build it: get ready

<span class="reader">grown-up reads</span> **One magnet only: the wand.** Keep it 10 cm from phones and cards. Keep float B in its pot, 2 m from the wand. A grown-up stays with you.

![](illustrations/parts-7.svg){.strip}

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Stand the bowl on the tray, in the middle of the table.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Pour water from the jug up to the fill line.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Lay float A on the table, letter A up. The dot end points away from you.

</div>
</div>

**Hard to pour?** A grown-up pours; you say "Stop!" at the fill line. Wipe spills at once, so nobody slips on a wet floor. Nobody drinks the water.

**The wand:** a grown-up takes it down from its high shelf and hands it to you. Nobody climbs to the shelf.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Put the round head, three dots down, on the clip's near end.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Slide the wand along the clip to the dot end: one stroke.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Do steps 4 and 5 again, wand a hand high in between, to 30 strokes.

</div>
</div>

**Hard to hold?** A grown-up holds float A flat with two fingers. You give the strokes.

**Hard to stroke?** A grown-up guides your hand, or gives the strokes while you count to 30 out loud.

**Fair test:** float A and float B have the same clips, the same bowl and the same water. Only float A gets strokes.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build .box.fix{margin-top:1mm}</style>

## Try it

<span class="reader">grown-up reads</span> **One magnet only: the wand.** Keep it 10 cm from phones and cards. Wipe spills at once, so nobody slips on a wet floor. Hands out of the water while a float settles. A grown-up stays with you.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7. Try it:** lay the wand on the table next to the bowl.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Set float A on the water in the middle, letter A up.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Watch the dot end until float A is still.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** What is close to the bowl? Tell your grown-up what you think.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Where should the wand go? Read the first help row together.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Give float A a half-turn nudge with one finger.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Watch the dot end until float A is still.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Do steps 12 and 13 two more times: three in all.

</div>
</div>

**Hard to nudge?** A grown-up gives the half-turn nudge. You say "Now!"

::: fix Help for steps 7 to 21
- **One end turns to the wand and stays?** What is close to the bowl? A grown-up puts the wand on its shelf, 2 m away or more.
- **Dot end turns to a radiator, a table leg or a speaker?** Move the bowl 2 m from steel and phones.
- **Float A points anywhere and stays turned?** Give 30 more strokes, always the same way, lifting the wand a hand high.
- **Float sticks to the side?** Fill to the fill line. Lift it back to the middle.
- **Float tips or sinks?** Lift it out, dry it, press the tape flat along the arrow.
- **Float B turns back too?** That is a real result. Write it. Keep the wand away from float B next time.
- **Float A does not move near the steel thing?** Try the other one: many steel spoons are not pulled.
- **Bowl drips?** Stop. Pour the water into the sink and wipe up. A new bowl is printed before the next session.
- **Clip comes loose?** Stop. The clip goes in the pot. A grown-up tapes it back in.
- **A float, the bowl or the wand cracks?** Stop. Bin the small piece. A cracked wand goes in a closed pot, out of reach. A new part is printed before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.page.build table,.page.build td,.page.build th{font-size:11pt}.page.build td{height:6.5mm}</style>

## Try it: float B, a steel thing, and your readings

<span class="reader">grown-up reads</span> **The wand stays on its shelf, 2 m away or more.** A grown-up stays with you. Wipe spills at once, so nobody slips on a wet floor. Hands out of the water while a float settles.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Lift float A out onto the tray.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Set float B on the water in the middle, letter B up.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Give float B a half-turn nudge with one finger.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** Watch the dot end until float B is still. Steps 17 and 18: three times in all.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** Lift float B out onto the tray.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Set float A back on the water in the middle, letter A up.

</div>
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Your choice: a steel spoon or a tin lid? Bring it slowly near float A.

</div>
<div markdown="1">

The steel thing is 30 mm or bigger and has no sharp edge or point: a spoon, a tin lid or a steel cup. No pins, needles, coins, screws, nails, knives or scissors.

</div>
</div>

<div class="nine-twelve" markdown="1">

### 9–12 readings

Read the rim: its N is a label, not the real north. N is 0°, with one tick every 10°, going round through E. After each nudge, read the tick next to the dot end. Put three readings in order and take the middle one. Near N, count 350° as −10°. Worked example (not a float): readings 40°, 250°, 90°. In order: 40°, 90°, 250°. Middle: 90°.

| wand on its shelf | try 1 | try 2 | try 3 | in order | middle |
|---|---|---|---|---|---|
| **float A** |  |  |  |  |  |
| **float B** |  |  |  |  |  |

Your choice: pick a steel thing and three distances from float A (ruler, or hand widths). The steel thing is 30 mm or bigger, with no sharp edge or point. Write what float A did.

| steel thing | distance | what float A did |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |

</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}figure.strip{margin:0.3mm 0 1mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build .nine-twelve p{margin:0 0 1.2mm}</style>

## What did you see?

<span class="reader">grown-up reads</span> My guess was: tick it again.

![](illustrations/tick-guess.svg){.strip}

<span class="reader">grown-up reads</span> Float A, after each nudge: tick a picture, or "Not sure yet".

![](illustrations/tick-a.svg){.strip}

<span class="reader">grown-up reads</span> Float B, after each nudge: tick a picture, or "Not sure yet".

![](illustrations/tick-b.svg){.strip}

**9–12:** My guess was: float A will ___. Was it right? ___

<div class="nine-twelve" markdown="1">

### 9–12 Logbook

**9–12 Logbook.** The wand stays on its shelf, 2 m away or more. A grown-up stays with you. Wipe spills at once, so nobody slips on a wet floor. Hands out of the water while a float settles.

**Claim:** Which float can show the way north? ___

**Evidence:** the middle readings of float A and float B (___° and ___°). What did float A do near the steel thing? ___

**Reasoning:** Compare the three tries of each float. What made the difference? ___

</div>

::: fix If it doesn't work
- **Every tick is a real result.** Write what you see, even when it surprises you.
- **Dot end turns to a radiator, a table leg or a speaker?** Move the bowl 2 m from steel and phones.
- **Float B turns back too?** That is a real result. Write it. Keep the wand away from float B next time.
- **Float sticks to the side?** Fill to the fill line. Lift it back to the middle.
- **Float tips or sinks?** Lift it out, dry it, press the tape flat along the arrow.
- **Bowl drips?** Stop. Pour the water into the sink and wipe up. A new bowl is printed before the next session.
- **Clip comes loose?** Stop. The clip goes in the pot. A grown-up tapes it back in.
- **A float, the bowl or the wand cracks?** Stop. Bin the small piece. A cracked wand goes in a closed pot, out of reach. A new part is printed before the next session.
:::

**Stop here! Turn the page only after your last try.**

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why The answer
![](illustrations/contrast.svg){.strip}

<span class="reader">grown-up reads</span> Float A turns back to one line. Float B stays put.

**9–12:** Stroking the clip one way, again and again, turns it into a weak magnet. The Earth is a huge, weak magnet. On water the clip turns easily, so the Earth turns it to lie along the north-south line. Close by, a strong magnet turns the clip harder than the Earth does. Then the clip points at the magnet. Float B had no strokes, so it has no north end. The Earth cannot swing its dot end back to the same mark.
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}figure.strip svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 31 on your map. Draw your bowl with float A on its north–south line. Draw the wand far away on its shelf. Colour Coil's trail to circle 32. **9–12:** add "stroked clip: one line; plain clip: stays".
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the compass
![](illustrations/why.svg){.strip}

<span class="reader">grown-up reads</span> **Strokes** made float A's clip a **weak magnet**. The **Earth** is a huge, weak magnet.

**9–12:** Stroking the clip one way, again and again, turns it into a weak magnet. On water the clip turns easily, so the Earth turns it to lie along the north-south line. Close by, a strong magnet turns the clip harder than the Earth does. Then the clip points at the magnet. A compass points to magnetic north. Here in Italy that is only a few degrees from the direction of the real North Pole. **Claim, Evidence, Reasoning:** does this match your Logbook? Which numbers show it?
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone float A. Ask them to give it a half-turn nudge. Guess first: where will it go? **9–12:** Tell them why the wand had to go on its shelf.

<style>.page.finish .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.finish .tile{padding:1.2mm 1.6mm}.page.finish .tile p{margin:0;line-height:1.35}.page.finish .tile figure.fig{margin:0}.page.finish .tile figure.fig svg{max-height:22mm}.page.finish .half-title{margin-top:0.4mm;margin-bottom:0.6mm}</style>

<div class="half-title">Magnets in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-compass.svg)

**A walker's compass.** Its thin arrow is a small magnet. It shows walkers the way north.

</div>
<div markdown="1">

![](illustrations/life-phone.svg)

**A phone map.** It can turn to show which way is north.

</div>
<div markdown="1">

![](illustrations/life-fridge.svg)

**A fridge door.** Fridge magnets stick to its steel.

</div>
<div markdown="1">

![](illustrations/life-birds.svg)

**Birds.** Some birds can sense the Earth's magnetism. It helps them find their way.

</div>
</div>
</div>

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:22mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.life .box.grown-up{column-count:1}.page.life .bubbles{grid-template-columns:1fr 1fr}</style>

::: grown-up Try this too (another day, never essential; about 10 min)
**Set-up:** a grown-up stays with you. The bowl on the tray at an indoor table, water to the fill line, at least 2 m from radiators, steel and phones. **The wand stays on its shelf, 2 m away or more.** One magnet only: the wand; keep it 10 cm from phones and cards. Wipe spills at once, so nobody slips on a wet floor. Nobody drinks the water. Never on a roof, a balcony or a window sill. Hard to nudge? A grown-up gives the half-turn nudge. **Nobody climbs to the wand's shelf: a grown-up puts the wand there.** Keep the wand away from anyone with a pacemaker or other implant. Float B waits in its pot, 2 m from the wand. Hands out of the water while a float settles. **Check before the session:** the bowl, both floats and the wand for cracks, and each clip's tape. **Stop if** the bowl leaks, a float or the wand cracks, or a clip comes loose from its tape: lift the floats out, pour the water into the sink, put the clip in the pot, out of reach; a cracked wand goes in a closed pot, out of reach. A new part is printed before the next session. The steel thing is 30 mm or bigger and has no sharp edge or point: a spoon, a tin lid or a steel cup. No pins, needles, coins, screws, nails, knives or scissors. **Clean-up:** pour the water into the sink, dry the bowl and the floats; broken bits go in the bin.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Pia asks: You choose the table: the kitchen or another room? Guess first: will float A find the same line there? Give it three half-turn nudges and look.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Mira asks: choose one thing to change, and name it yourself. Change only the room or the steel thing (30 mm or bigger, no sharp edge or point). Never add a magnet; never bend a clip. Three nudges before the change, three after. Compare the middle readings.

</div>
</div>

<div class="half-title">Finish the compass rose</div>

<span class="reader">grown-up reads</span> Help Mira finish the compass rose. Write E, S and W. Draw float A's clip on the north–south line.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
