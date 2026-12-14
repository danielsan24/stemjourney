---
exp_id: BI-4
title: "Listen to Your Heart"
band: [6-8, 9-12]
adventure: 30      # the station ordinal (cover 'Adventure 30', map circle 30)
tier: core
difficulty: 1
session_minutes: {6-8: 38, 9-12: 46}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py BI-4); words from content/BI-4/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the listener lying on the kitchen table, the giant puppet, the pot drum; no beat marks), Explorer's Question, facts"
  2: "What you need: who's who, the parts from the CAD, Needed / Nice to have; Grown-up check (plan, printing, the tube, test fit, who should not exercise)"
  3: "Grown-up check, continued (get ready, check, who does what, ears and tube, ask before you listen, the dance and the stop rule, not a medical tool, under 3, cannot-do options, story hazards, clean-up, ask don't tell)"
  4: "comic part 1, panels 1-4 (something thumps, the giant puppet, three scenes, the drum) + Explorer's Question"
  5: "comic part 1, panels 5-8 (the tube recall, the two cups and the tube, outside the ear and ask first, the plan)"
  6: "comic part 1, panels 9-12 (guess first, three guesses) + Guess first! (three picture cards)"
  7: "Build the listener, steps 1-6 + If it doesn't work"
  8: "Count the beats sitting still: guess cards again, a count, the middle count, steps 7-11, table + If it doesn't work"
  9: "Move, then count again: stop rule, who does not move, steps 12-21, table + If it doesn't work + Stop here"
  10: "What did you find? + 9-12 Logbook (x 4, graph, CER) + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (jumper noise, lub-dub, Teo's counts, Teo explains)"
  12: "comic part 2, panels 17-20 (the show, the giant rests, the six marks, the Next Pull)"
  13: "Well done + mark the map (circle 30, trail to 31); The science of a heartbeat; Show someone"
  14: "Beats in everyday life (4 tiles) + Follow the tube (maze) + Try this too (another day)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a say-or-write step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7b-BI-4)
  - {block: "Explorer's Question p1 and p4", reader: "6-8 read-aloud; 9-12 alone", new_words: "heartbeat (panel 1: Teo's hand on his chest), dance, rest (panel 3: the giant sits, dances, rests)", prior: "feeling your own chest after running", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "giant puppet (panel 2, drawn), drum (panel 1, the pot drum), tube (panel 5 recall, Mira's drawing), heart cup, ear cup (panel 6, the CAD cups on the table), listener (panel 6, said as the three join), outside the ear (panel 7, the cup beside Ines's ear), guess (panels 10-12, cards held up)", prior: "the tube that carried the yeast's bubbles (BI-3, panel 5 recall)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child picks a card", new_words: "slower, the same, faster (each card: a symbol and its word)", prior: "the children's cards in panels 10-12", task: "point to one card; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "socket hole (steps 1-2 pictures: the small hole in the cup's back), tug (step 3, two arrows), hollow side (step 4 picture), lub-dub, beat (p7, defined in the line), best spot (step 6 picture, four arrows), count, middle count (p8, defined with the dripping tap), tap (step 9 picture), march, arm dance (p9 move picture)", prior: "the guesses on page 6", task: "build, listen, count three times, move, count again"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), a real result (said in full)", prior: "the guess cards p6 and p8, the tables p8 and p9", task: "tick the guess and the counts; say what changed your mind"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "beats in a minute (defined: count x 4), graph (drawn empty), claim, evidence, reasoning (the tap example, then each its own line)", prior: "the counts in the tables p8 and p9", task: "multiply, draw dots, write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "jumper noise (panel 13), lub-dub (panel 14 fx), counts (panel 15 caption), blood (panel 16), show (panel 17)", prior: "the child's own counts", task: "follow the pictures; compare with own counts"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 30 (the map picture and the worked example), heart, blood, beats (bold, the contrast picture), oxygen, muscles (9-12, explained in the same sentence), small doors (9-12, in the sentence)", prior: "the child's own counts", task: "draw two hearts; read the science; show someone"}
  - {block: "Everyday life, Follow the tube, Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "stethoscope (tile, said: doctors listen through a tube), blue whale (tile)", prior: "the listener and the counts", task: "follow the maze; another day, compare two moves"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-slower.svg, illustrations/card-same.svg, illustrations/card-faster.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/cards-strip.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg,
  illustrations/move-12.svg, illustrations/move-13.svg, illustrations/move-14.svg, illustrations/move-15.svg, illustrations/move-16.svg, illustrations/move-17.svg, illustrations/move-18.svg, illustrations/move-19.svg, illustrations/move-20.svg, illustrations/move-21.svg, illustrations/graph.svg, illustrations/comic-4.svg, illustrations/comic-5.svg,
  illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/contrast-hearts.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py BI-4 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 15, "p4 6-8": 59, "p5 6-8": 60, "p6 6-8": 48, "p6 9-12": 26, "p9 9-12": 40, "p10 6-8": 47, "p10 9-12": 118, "p11 6-8": 59, "p12 6-8": 55, "p13 6-8": 57, "p13 9-12": 127, "p14 6-8": 48}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 3.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 5.2, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 436, "sentences": 37, "max_sentence": 36, "fk": 4.2, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 116, "sentences": 3, "max_sentence": 63, "fk": 15.1, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 782, "sentences": 62, "max_sentence": 48, "fk": 3.6, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 47, "sentences": 10, "max_sentence": 8, "fk": 1.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 4, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 3.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 60, "sentences": 14, "max_sentence": 12, "fk": 1.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 48, "sentences": 11, "max_sentence": 9, "fk": -0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 18, "sentences": 6, "max_sentence": 5, "fk": -1.3, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 26, "sentences": 2, "max_sentence": 14, "fk": 4.9, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 117, "sentences": 20, "max_sentence": 12, "fk": 0.2, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 304, "sentences": 36, "max_sentence": 24, "fk": 1.3, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 79, "sentences": 14, "max_sentence": 12, "fk": 0.9, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 328, "sentences": 42, "max_sentence": 20, "fk": 2.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a say-or-write step"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 40, "sentences": 7, "max_sentence": 10, "fk": 1.7, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a say-or-write step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 132, "sentences": 19, "max_sentence": 24, "fk": 1.6, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 331, "sentences": 47, "max_sentence": 20, "fk": 1.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a say-or-write step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 47, "sentences": 8, "max_sentence": 8, "fk": 1.8, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 118, "sentences": 18, "max_sentence": 13, "fk": 3.1, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 112, "sentences": 6, "max_sentence": 31, "fk": 7.8, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 59, "sentences": 16, "max_sentence": 9, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 55, "sentences": 11, "max_sentence": 12, "fk": -0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 35, "sentences": 6, "max_sentence": 10, "fk": 0.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 57, "sentences": 8, "max_sentence": 10, "fk": 1.1, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 25, "sentences": 4, "max_sentence": 11, "fk": 1.0, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 118, "sentences": 12, "max_sentence": 16, "fk": 1.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 5.0, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 37, "sentences": 9, "max_sentence": 9, "fk": 0.7, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 1.6, "note": "page text"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 518, "sentences": 62, "max_sentence": 24, "fk": 2.0, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 30 · The Kitchen Lab · BI-4 Biology</p>

# Listen to Your Heart

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
What does a heartbeat do after a dance, and after a rest?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Listen · Explain</p>

+++ page bom adult
## What you need


![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)


**Printed (plastic):** heart cup ×1 (bigger, with a ring groove) · ear cup ×1 (smaller, plain).

**Needed:** flexible tubing: the clean, dry 50 cm piece kept from the BI-3 tube (never used with yeast), or a new 50 cm piece, soft, 5 to 6 mm wide outside, 3 to 4 mm inside · a clock or timer that shows seconds · paper, about 8 sheets of kitchen roll, with water and 1 drop of dish soap (to wipe the cups)

**Nice to have:** tape (if the tube is loose) · pencils (write, or say it) · journey map, A3 or 2 × A4 (mark circle 30) · markers (map and page 14) · plastic yoghurt pot (1, to keep the two cups)


::: grown-up Grown-up check

**Plan.** Essential: up to page 13, in one session. **At a glance:** 1 story, guess (p4–6) · 2 build, best spot (p7) · 3 three sitting counts (p8) · 4 move, count, rest 3 min, count (p9) · 5 results, science, map (p10–13). Another day: Try this too on page 14 (never essential). Pause? After step 6: you put the listener away; check and wipe it when you go on. **Times:** print a day ahead, about 1 h, about 30 g (model estimates); test fit 3 min; get ready 4 min; session about 38 min (6–8) or 46 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/BI-4/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. **Clear the prints:** peel off loose strings with your fingers, never a blade; the rims must feel smooth all round. Not smooth? Print it again. **Cut the tube.** You cut 50 cm with scissors; the child does not cut it (the piece kept from last week's yeast experiment is cut already). Keep the rest with the scissors.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Push one end of the tube into each cup until it stops, at least 10 mm deep, and tug gently: it stays. Tight? A drop of water on the tube end, and twist. Too loose: one turn of tape round the tube end. It will not go in, or falls out even with tape: the tube is the wrong size; use one 5 to 6 mm wide outside. Look through each cup: light shows through the small hole. Dry the cups. Then listen to your own heart through a T-shirt, so that you know the sound. Then twist and pull the tube out: your child builds the listener. **A new part is printed before the next session, never during it.**

**Who should not exercise?** Anyone who is ill, or whom a doctor has told to avoid exercise, does not dance, march or arm dance: no movement at all. Not sure? Ask the doctor first, and leave the move out today. That child is the listener: another person who is well and says yes dances, and the child only listens and counts. Choose that person before the first count; the child listens to that person every time, from the first count on. The grown-up may be that person. A child who is well but moves sitting down sits on a steady chair and dances with the arms.




:::
+++ page bom adult adult2

::: grown-up Grown-up check, continued

**Get ready (4 min).** Choose a quiet room; TV and music off. Clear a space of about 2 × 2 m on a floor that is not slippery. Your child wears a T-shirt with a jumper on top; clothes stay on, a T-shirt is enough. At the sink, wipe both cups with damp, soapy kitchen roll (damp, not dripping), then with damp kitchen roll, and dry them. Wipe up drips at once: a wet floor is slippery.
**Check before every session:** the heart cup, the ear cup (rims and sockets) and the tube. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. A split tube: cut a new piece before the next session.

**Stay with your child for the whole session.** **You do:** print, cut the tube, check and wipe the cups, clear the floor, say "Go!" and "Stop!", watch the clock, count the taps, hold the listener ready by the chair during the move, push a loose cup back on, hand out the tube and put it away. **The child does:** builds the listener, finds the beat, dances, listens and taps.

**Ears and tube.** The ear cup rests on the outside of the ear. Nothing goes into an ear, not even the bare tube: if a cup comes off, stop listening; you push it back on. Nobody knocks on a cup. Nobody shouts or blows into a cup or the tube. The tube never goes round a neck or in a mouth. The cups are not for drinking. Sore ear? No cup on it: use the other ear or the wrist.

**Ask before you listen.** Children listen to their own heart, or to a person who says yes. No means no, at any time. That person holds the heart cup on their own chest; clothes stay on. Wipe the ear cup with damp, soapy kitchen roll before another person uses it, then with plain damp kitchen roll, and dry it.

**The dance** is 1 minute, at the child's own pace, in bare feet or trainers, never in socks or boots. Take off scarves, necklaces and cords, and put the listener on the table first. At most two moves in one day. **Stop at once** if anyone feels dizzy, sick or in pain, or finds it hard to breathe: sit down and rest. If it does not pass quickly, or you are worried, get medical help. Fainting or chest pain: get medical help at once. After a stop: no more moves today.

**Not a medical tool.** Every heart has its own count. This listener cannot tell if a heart is well. Do not compare people. A question about a heart is a question for a doctor.

**Stop if** the heart cup, the ear cup or the tube cracks, splits or has a sharp edge: put it away. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin a cracked piece of a cup straight away; a tube can go round a neck, so keep it, the spare piece and the cups out of their reach. Every printed part is at least 30 mm across.

**It does not work for every child.** A child who cannot hear the beat, or does not want a cup at the ear, feels it with two fingers on the inside of the wrist, below the thumb. With a hearing aid: use the other ear, or the wrist. A child who cannot hold a cup: you hold the ear cup lightly, and the child says "stop" at any time. A child who cannot tap nods at each beat.

**In the story,** Teo takes off his boots and the magnifier on its string before he dances. At home: no boots, no strings. The roof terrace has a tall railing and Signora Ines is there: children go up high only when a grown-up is with them. The magnet wand stays with Signora Ines.

**Clean-up (3 min):** wipe both cups as before and dry them; bin the kitchen roll. Twist and pull the tube out of the cups, coil it and put it away yourself. Keep the heart cup, the ear cup and the tube.

**Ask, don't tell.** Let the child build and guess first; don't take over. Ask: "What do you notice?" If the first try is too quiet, let that surprise stand. Then give the smallest hint: "What could we change to hear it better?" Before the science page, let the child explain first. Link back: "What else went along a tube in the kitchen?" Next week, ask: "What did your heart do after the dance?"




:::
+++ page comic

![](illustrations/comic-1.svg){.comic}

::: question Explorer's Question
What does a heartbeat do after a dance, and after a rest?
:::

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Point to your card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-slower.svg)
☐ **A** slower</div>
<div markdown="1">![](illustrations/card-same.svg)
☐ **B** the same</div>
<div markdown="1">![](illustrations/card-faster.svg)
☐ **C** faster</div>
</div>

**9–12:** "Just after the move, I think my heart will beat ___ than sitting still, because ___." Then guess the rest too: "After 3 minutes of sitting, I think ___."
:::

+++ page build
<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
## Build the listener


A grown-up stays with you and hands you the tube.

**The ear cup rests on the outside of the ear. Nothing goes into an ear, not even the bare tube. If a cup comes off, stop listening. A grown-up pushes it back on. Nobody knocks on a cup. Nobody shouts or blows into a cup or the tube. The tube never goes round a neck or in a mouth.**

**Ask first: "May I listen to your heart?" No means no, at any time.** That person holds the heart cup on their own chest. Clothes stay on; only a jumper over a T-shirt comes off. Another person's turn? A grown-up wipes the ear cup with damp, soapy kitchen roll, then plain damp kitchen roll, and dries it.


<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Push one tube end into the **heart cup**, until it stops.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Push the other end into the **ear cup**, until it stops.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Tug both cups gently. They stay on.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Hold the ear cup by your ear, hollow side in. It rests on the outside of your ear.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5. Try it:** hold the heart cup on your jumper. Hollow side against the jumper. What do you hear?

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Now find your best spot. Change one thing at a time.

</div>
</div>

**Stop if** the heart cup, the ear cup or the tube cracks, splits or has a sharp edge: a grown-up puts it away.

Do you hear two soft sounds close together, "lub-dub"? **That is one beat: two sounds, one beat.**

**Hard to do?** Ask a grown-up to push the tube or hold the ear cup. You say start and stop. Or feel the beat at the wrist. Tight? A grown-up adds a drop of water and twists, then dries the cup. Loose? A grown-up puts one turn of tape round the tube end.


::: fix If it doesn't work: you hear nothing, or only rustling
- **Nothing?** Take off the jumper; keep the T-shirt on. Press the heart cup flat. Move it to the middle of the chest. Then move it a little to that person's own left.
- **Rustling?** Hold the cup still. Let the tube hang free. Make the room quiet.
- **Still nothing?** Take the cup off your ear. Then push the tube in again until it stops. Try the other ear. Or listen to a person who says yes.
- **Hearing aid?** Use the other ear, or the wrist. **You do not hear well, or want no cup at your ear?** Feel the beat. Lay two fingers on the inside of your wrist, below the thumb. One push is one beat.




:::
+++ page build
<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
## Try it: count the beats, sitting still


A grown-up stays with you. **The ear cup rests on the outside of the ear. Nothing goes into an ear, not even the bare tube. If a cup comes off, stop listening. A grown-up pushes it back on. Nobody knocks on a cup. Nobody shouts or blows into a cup or the tube. The tube never goes round a neck or in a mouth.**

**Ask first: "May I listen to your heart?" No means no, at any time.** That person holds the heart cup on their own chest. Clothes stay on; only a jumper over a T-shirt comes off. Another person's turn? A grown-up wipes the ear cup with damp, soapy kitchen roll, then plain damp kitchen roll, and dries it.

![](illustrations/cards-strip.svg){.strip}

**Your guess again.** After the move, will the heart beat slower, the same or faster? Point to it.

**A count = the beats in 15 seconds. One "lub-dub" is one beat and one tap.** At the wrist, one push is one tap.

**Why three counts?** One count can slip. Put three counts in order and take the middle one. Mira tries it with a dripping tap. She counts 9, then 12, then 10 drips. In order: 9, **10**, 12. Her middle count is 10.


**Who will move later?** Count that person's heart from now on, every time. **Not moving today?** Another person who is well and says yes sits, moves and rests.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Sit still for 2 minutes.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Find the beat on your best spot.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** The grown-up says "Go!" Tap your toes once for each beat.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** After 15 seconds: "Stop!" Say or write your count.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Do steps 9 and 10 two more times.

</div>

</div>

| sitting still | count 1 | count 2 | count 3 | middle count |
|---|---|---|---|---|
| **beats in 15 seconds** | | | | |

The grown-up sets a timer that rings after 15 seconds, and only counts your taps. **Fair test:** same person, same clothes, same spot, same 15 seconds. Use the same ear, or the wrist, every time.


::: fix If it doesn't work: counting
- **Lost count?** That happens. Take a breath. Do that count again.
- **One count about twice another?** You tapped both sounds. One tap for each "lub-dub".
- **Hard to tap, or to count the taps?** Tap on the table, or nod. The grown-up says each number aloud as you tap. Or let another person listen and tap: you count the taps.
- **No sound today?** Feel the beat. Lay two fingers on the inside of your wrist, below the thumb.




:::
+++ page build
<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
## Try it: move, then count again

**Dizzy, sick, in pain, or hard to breathe? Stop at once. Sit down. Tell the grown-up. No more moves today.** Not better quickly, or a grown-up is worried? The grown-up gets medical help. Fainting or chest pain: medical help at once.

**Ill today? Did a doctor say no running or dancing? Do not dance, march or arm dance.** Another person who is well and says yes dances. You listen and tap. Steps 15 to 17 are for that person. **Before you move:** Scarves, necklaces and cords off. Bare feet or trainers on, never socks or boots. A grown-up clears the floor. It must not be slippery.

A grown-up stays with you. **The ear cup rests on the outside of the ear. Nothing goes into an ear, not even the bare tube. If a cup comes off, stop listening. A grown-up pushes it back on. Nobody knocks on a cup. Nobody shouts or blows into a cup or the tube. The tube never goes round a neck or in a mouth.** **Ask first: "May I listen to your heart?" No means no, at any time.** That person holds the heart cup on their own chest. Clothes stay on; only a jumper over a T-shirt comes off. Another person's turn? A grown-up wipes the ear cup with damp, soapy kitchen roll, then plain damp kitchen roll, and dries it.

<style>.si{display:grid;grid-template-columns:16mm 1fr;gap:0 1.5mm;align-items:center;margin:0 0 .4mm}.si figure{margin:0}.si figure svg{max-height:none;width:16mm}.si p{margin:0}</style>

**Be quick after the move.** Read steps 12 to 21 aloud first.

<div class="two2" markdown="1">
<div markdown="1">

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-12.svg)</div>
<div markdown="1">

**12.** Choose: dance, march, or arm dance on a steady chair.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-13.svg)</div>
<div markdown="1">

**13.** Practise once. Heart cup on your best spot, ear cup at your ear.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-14.svg)</div>
<div markdown="1">

**14.** The grown-up holds the listener ready by your chair.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-15.svg)</div>
<div markdown="1">

**15.** Move 1 minute, at your own pace.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-16.svg)</div>
<div markdown="1">

**16.** Sit down at once. The grown-up hands it to you.

</div>
</div>

</div>
<div markdown="1">

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-17.svg)</div>
<div markdown="1">

**17.** Fast: heart cup on the same spot, ear cup at your ear.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-18.svg)</div>
<div markdown="1">

**18.** "Go!" within about 15 seconds. Tap once for each beat.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-19.svg)</div>
<div markdown="1">

**19.** After 15 seconds: "Stop!" Say your count.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-20.svg)</div>
<div markdown="1">

**20.** Sit still 3 minutes. 9–12: count after 1 and 2 minutes too.

</div>
</div>

<div class="si" markdown="1">
<div markdown="1">![](illustrations/move-21.svg)</div>
<div markdown="1">

**21.** Tap once for each beat, from "Go!" to "Stop!" (15 seconds).

</div>
</div>

</div>
</div>

| beats in 15 seconds | just after the move | 9–12: after 1 minute of sitting | 9–12: after 2 minutes of sitting | after 3 minutes of sitting |
|---|---|---|---|---|
| **my count** | | | | |

::: fix If it doesn't work: after the move
- **No count just after the move?** Rest for 5 minutes. Move 1 minute again: once only, and only if you feel well.
- **You hear only your breath?** Breathe softly. Or feel the beat at your wrist, below the thumb.
- **Not sure of a count?** One tap for each "lub-dub". Start within about 15 seconds of the move.
- **Lost the last count, or not sure of it?** Stay sitting. Tap for 15 seconds again.
- **A cup or the tube comes off?** Stop. A grown-up pushes it back on. **Stop if** the heart cup, the ear cup or the tube cracks, splits or has a sharp edge: a grown-up puts it away. A new part is printed before the next session, never during it. No listener? Go on at the wrist.
:::

**Stop here! Turn the page only after your last count.** The grown-up writes your counts on page 10 now.
+++ page build
<style>.upside{transform:rotate(180deg)}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
## What did you find?



| beats in 15 seconds | sitting still (middle count) | just after the move | 9–12: after 1 minute of sitting | 9–12: after 2 minutes of sitting | after 3 minutes of sitting |
|---|---|---|---|---|---|
| **my counts** | | | | | |
| **9–12: × 4** | | | | | |

Rows 1 and 2: compare with sitting still. Row 3: compare with just after the move. Higher number: faster. Lower number: slower. Only 1 or 2 apart: tick "the same".


| tick one in each row | slower ↓ | the same = | faster ↑ | not sure yet ? |
|---|---|---|---|---|
| **1. my guess:** just after the move | | | | |
| **2. my counts:** just after the move | | | | |
| **3. my counts:** after 3 minutes of sitting | | | | |

Was your guess like your counts? Did you change your mind? What changed it?

Every tick is a real result. Every heart has its own count. No clear change, or not sure yet? That is a real result too.


<div class="nine-twelve" style="border:0;padding:0;margin:0" markdown="1">

### 9–12 Logbook

A minute has four lots of 15 seconds. So beats in a minute = count × 4. Mira's dripping tap: 10 drips in 15 seconds. 10 × 4 = 40 drips in a minute.

**Graph:** draw one dot for each count. Join the dots.

<div class="two" markdown="1">
<div markdown="1">

![](illustrations/graph.svg)

</div>
<div markdown="1">

**An example about the dripping tap.** **Claim:** The tap drips less after Pia tightens it. **Evidence:** Before: 40 drips in a minute. After: 8 drips in a minute. **Reasoning:** A tight tap leaves a smaller gap. So less water gets out.

Now yours. Say it or write it. **Claim:** What did your heart do after the move, and after the rest? ___

**Evidence:** Which counts show it? ___

**Reasoning:** Why do you think this happens? ___


</div>
</div>

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up reads, after the counts).** Just after the move, the count is often about 4 to 13 beats higher than the middle count sitting still: a clear rise in about 8 in 10 homes. After 3 minutes of sitting, it is often within about 3 beats of that middle count. The drop from "just after" is clear in about 4 in 10 homes and small in most others; a few see no clear change, most often when the count started late. No clear change is a real result, not a mistake: a count can slip, and every heart takes its own time. Model estimates, not a health check.

</div>




:::
+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page build
<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
## Well done


<style>.mm2{display:grid;grid-template-columns:62mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.mm2 p{margin:0 0 1mm}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp
<span class="reader">grown-up reads</span> Well done! Find circle 30 on your map.

Draw two hearts: one sitting, one just after your move.

Which heart gets more beat marks? Draw them, or say it.

Colour Coil's trail to circle 31.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>


::: why The science of a heartbeat
![](illustrations/contrast-hearts.svg){.strip}

Your **heart** pushes **blood** round your body. When you dance, your moving muscles need more blood. So your heart **beats** faster. When you rest, it slows down again.

Your heart beats all the time, even when you sleep.

Was your last count still high? That is a real result. Every heart slows down at its own pace.

**9–12:** Your moving muscles need more oxygen and food. Blood carries both. So the heart beats faster and sends more blood each minute.

When you stop, your heart does not slow down all at once. It slows quickly at first, then more slowly.

Each beat makes two sounds as small doors in the heart close. A sound is a small shake of the air. The cup catches the shake, and the tube keeps it together so it reaches your ear.

At the wrist you feel a push of blood, not a sound.

Your heart sits near the middle of your chest, a little to your left.

What would you add to your reasoning now? Say it or write it.
:::


### Show someone

<div class="tbubble" style="border:0;padding:0;background:none;border-radius:0" markdown="1">

<span class="reader">grown-up reads</span> Show someone. Choose one. Show how to feel the beat: two fingers on your wrist. Or tap the beat: sitting, just after the move, rested.

9–12: explain why you counted three times before the move.

</div>




+++ page build life
<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build .grown-up,.page.build .grown-up *{columns:auto!important}.two{display:grid;grid-template-columns:90mm 88mm;gap:4mm}.two2{display:grid;grid-template-columns:89mm 89mm;gap:4mm}</style>
<style>.page.life .box{padding:1.2mm 3mm;margin:1mm 0}.page.life figure.comic{margin:0.6mm 0}</style>

## Beats in everyday life



<div class="tile" style="padding:0;border:0;background:none" markdown="1">

<div class="g4" markdown="1">
<div markdown="1">

**Stairs.** Your legs work hard. So your heart beats faster.

</div>
<div markdown="1">

**Stethoscope.** Doctors listen through a tube too.

</div>
<div markdown="1">

**Blue whale.** On a deep dive, its heart beats slowly.

</div>
<div markdown="1">

**Drum.** A slow song has fewer beats in a minute.

</div>

</div>

</div>

**Follow the tube** from the heart cup to the ear cup.

![](illustrations/activity.svg){.comic}


::: grown-up Try this too (another day, never essential; about 30 min)
<span class="reader">grown-up reads</span> **Choose two moves:** dance, march, or arm dance. Which gives the higher count? Guess first! **9–12:** change only the move, and name your two moves.

**Dizzy, sick, in pain, or hard to breathe? Stop at once. Sit down. Tell the grown-up. No more moves today.** Not better quickly, or a grown-up is worried? The grown-up gets medical help. Fainting or chest pain: medical help at once. **Ill today? Did a doctor say no running or dancing? Do not dance, march or arm dance.** Another person who is well and says yes dances. You listen and tap. Choose that person before the first count.

Scarves, necklaces and cords off. Bare feet or trainers on, never socks or boots. A grown-up clears the floor. It must not be slippery. A grown-up stays with you and hands you the tube. **The ear cup rests on the outside of the ear. Nothing goes into an ear, not even the bare tube. If a cup comes off, stop listening. A grown-up pushes it back on. Nobody knocks on a cup. Nobody shouts or blows into a cup or the tube. The tube never goes round a neck or in a mouth.**

**Ask first: "May I listen to your heart?" No means no, at any time.** That person holds the heart cup on their own chest. Clothes stay on; only a jumper over a T-shirt comes off. Another person's turn? A grown-up wipes the ear cup with damp, soapy kitchen roll, then plain damp kitchen roll, and dries it. **Set-up:** A grown-up checks the heart cup, the ear cup (rims and sockets) and the tube. Cracked or snapped: bin the small piece straight away and reprint the part. The grown-up wipes both cups and dries them. Quiet room, T-shirt on. Push the tube into both cups until it stops. Heart cup flat on the T-shirt, a little to your left: find the beat first. One "lub-dub" is one tap. Sit still for 2 minutes.

**Run and read it:** the grown-up holds the listener ready by your chair. Do the first move for 1 minute. Sit down at once. Heart cup on the same spot, ear cup at your ear, fast. A grown-up says "Go!" and, after 15 seconds, "Stop!" Sit still for 5 minutes. Do the second move the same way. Compare only the two after-move counts. Nearly the same? That is a real result. **At most two moves in one day, 1 minute each.** **No sound?** Feel the beat: two fingers on the inside of your wrist, below the thumb. **Hard to do?** Ask a grown-up to push the tube or hold the ear cup. **Stop if** the heart cup, the ear cup or the tube cracks, splits or has a sharp edge: a grown-up puts it away. A new part is printed before the next session, never during it. **At the end,** a grown-up wipes the cups and puts the cups and the tube away, out of reach of younger children.
:::


<p class="credit" style="margin:0">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
