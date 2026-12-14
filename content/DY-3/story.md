---
exp_id: DY-3
title: "Rubber-band Racer"
band: [6-8, 9-12]
adventure: 22      # the station ordinal (cover 'Adventure 22', map circle 22)
tier: core
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py DY-3); words from content/DY-3/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the covered passage, the racer still at the start line, bare wheels, the string with its marks), Explorer's Question, facts"
  2: "What you need: who's who, the parts tray from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the prints, skewers, straw pieces, test fit)"
  3: "Grown-up check, continued (the string and the dot, set-up, check, who does what, stretching, winding and letting go, Stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (rainy bin day, the note, the chalk line and the puddle, Pia's rubber band)"
  5: "comic part 1, panels 5-8 (Ines's printed racer, the string's six marks, 3 m, the rocket-range recall)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses, Go!) + Guess first! (three picture cards)"
  7: "Build it, steps 1-8 + help rows"
  8: "Try it 1: the first run, steps 9-11 + If it doesn't work"
  9: "Try it 2: how many winds?, steps 12-18 + My results card"
  10: "What did you find? (tick row) + Signora Rosa's line + 9-12 Logbook and bar chart + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (the wheels spin, What do you think is wrong?, two tyres, the runs)"
  12: "comic part 2, panels 17-20 (20 winds past the line, Keep it, 15 winds on the line, Every bin day: 15 winds!, Next Pull)"
  13: "Well done + mark the map (circle 22, trail to 23); The science of the racer; Show someone"
  14: "Everyday life (4 tiles) + Join the dots (activity J) + Try this too (two bubbles, the big-wheel swap, its safety block)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-DY-3)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "racer, winds (the cover: the racer at the start line, the string with its marks)", prior: "winding up a toy", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "note, chalk line, puddle (panels 2-3, drawn), chassis, wheels, hook collar (panel 5, the parts in the pot), mark, 50 cm (panel 6, the string), 3 m (panel 7), guess (panels 10-11, cards held up)", prior: "the rocket range (panel 8, the Logbook drawing)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "short, middle, long run (the three cards: arrows of three lengths along the marks)", prior: "the children's cards in panels 10-12", task: "tick one picture; say why"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "skewer, straw piece, clip, peg, post, gap, ring, gauge (parts tray p2 and each step picture), long band (step 6 picture), wind (step 9 picture: the curved arrow on the dotted wheel), tyre, groove (step 12 picture), results card (step 16 picture)", prior: "the string with its marks (panel 6)", task: "build, wind, let go, read the mark, write"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), Signora Rosa's line (the sixth mark, said in full)", prior: "the guess cards (same drawings), the results card on page 9", task: "tick the guess, write the count"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "middle value (said in full on the page), bar chart (the empty chart beside the table), claim, evidence, reasoning (each its own line)", prior: "the results card", task: "write runs, middle values and three short answers; draw bars"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "grip (panel 15, Mira; the tyre being stretched on), tyres (panel 15)", prior: "the runs the child just did", task: "follow the pictures; compare with own results"}
  - {block: "Well done, science p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 22 (the map picture and the worked example), back axle (the contrast picture: the spiral over it)", prior: "the child's own runs", task: "draw in circle 22; listen; show someone"}
  - {block: "Everyday life, join the dots, Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "wind-up toy, music box, pull-back car, bicycle tyres (each with its tile picture), big wheel (the swap pictures)", prior: "the racer", task: "listen and talk; join the dots; choose a Try this too"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-short.svg, illustrations/guess-middle.svg, illustrations/guess-long.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg,
  illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg,
  illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg,
  illustrations/step-15.svg, illustrations/find-rows.svg, illustrations/bars.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/contrast-arrows.svg, illustrations/life-windup.svg, illustrations/life-musicbox.svg, illustrations/life-pullback.svg,
  illustrations/life-bike.svg, illustrations/activity.svg, illustrations/swap.svg]
reading_check:   # GENERATED by tools/reading_check.py DY-3 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 12, "p4 6-8": 33, "p5 6-8": 41, "p6 6-8": 24, "p6 9-12": 19, "p9 9-12": 26, "p10 6-8": 58, "p10 9-12": 120, "p11 6-8": 51, "p12 6-8": 51, "p13 6-8": 50, "p13 9-12": 131, "p14 6-8": 20, "p14 9-12": 114}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 3.7, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 361, "sentences": 31, "max_sentence": 45, "fk": 4.3, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 161, "sentences": 4, "max_sentence": 91, "fk": 16.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 715, "sentences": 50, "max_sentence": 44, "fk": 4.4, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 33, "sentences": 6, "max_sentence": 9, "fk": 1.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 41, "sentences": 7, "max_sentence": 7, "fk": 1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 24, "sentences": 7, "max_sentence": 8, "fk": -1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 26, "sentences": 7, "max_sentence": 10, "fk": -0.5, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 19, "sentences": 2, "max_sentence": 10, "fk": 3.0, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 319, "sentences": 31, "max_sentence": 18, "fk": 2.6, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 241, "sentences": 24, "max_sentence": 21, "fk": 2.8, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 162, "sentences": 17, "max_sentence": 22, "fk": 2.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 3.7, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 26, "sentences": 4, "max_sentence": 11, "fk": 2.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 325, "sentences": 39, "max_sentence": 27, "fk": 1.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 58, "sentences": 9, "max_sentence": 11, "fk": 2.2, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 120, "sentences": 14, "max_sentence": 17, "fk": 3.8, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 108, "sentences": 6, "max_sentence": 32, "fk": 7.6, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 51, "sentences": 11, "max_sentence": 7, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 51, "sentences": 11, "max_sentence": 9, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 17, "sentences": 3, "max_sentence": 9, "fk": 1.9, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 33, "sentences": 6, "max_sentence": 9, "fk": 2.6, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 17, "sentences": 4, "max_sentence": 7, "fk": -0.1, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 14, "sentences": 2, "max_sentence": 8, "fk": 2.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 103, "sentences": 9, "max_sentence": 17, "fk": 3.4, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 14, "sentences": 1, "max_sentence": 14, "fk": 5.9, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 27, "sentences": 5, "max_sentence": 10, "fk": -1.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 51, "sentences": 9, "max_sentence": 8, "fk": 0.0, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 20, "sentences": 3, "max_sentence": 7, "fk": 2.4, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 114, "sentences": 15, "max_sentence": 17, "fk": 1.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 242, "sentences": 17, "max_sentence": 46, "fk": 4.4, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 22 · The Courtyard · DY-3 Motion</p>

# Rubber-band Racer

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
How many winds carry our racer to the line?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** 2 wooden skewers, 3 to 4 mm thick, plus 1 spare (you cut them) · 1 straw, 5 to 7 mm wide · 4 rubber bands, about 6 to 8 cm long (2 linked as the long band, 2 as tyres), plus 2 spare · string, about 5 m · a ruler and a marker · the grown-up's household scissors (cut skewers and straw; grown-up only) · tape (start line; a loose wheel) · a smooth, dry, hard floor 5 m long, or 3.5 m with fewer winds (tiles, wood or lino; no carpet).

**Nice to have:** pencil (write, or say it) · journey map on paper, A3 or 2 × A4 (mark circle 22) · coloured pencils or markers (map and page 14) · a clock or timer (9–12, Try this too) · yoghurt pot (keep the parts).

**Sizes:** clip size M is printed (straw 6 to 6.75 mm wide); straw 5 to 6 mm: clip size S; wider: L. Each is a whole chassis (`single_parts/`).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13. Another day: page 14 and Try this too (not part of the session). Pause? After step 8 (unhook the long band; keep the racer in the pot). **Times:** print a day ahead, about 1.9 h, 58 g (model estimates); test fit 3 min; skewers, straw and string 10 min; set-up 2 min; session 45 min (6–8) or 60 min (9–12), without Try this too; clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-3/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 2 plates. **Clear the prints:** peel off any brim or loose strings with your fingers only, never a blade, and never sand them; bin them.

**Skewers (5 min): you cut, never the child.** Cut two skewers to the 110 mm mark on the gauge and snip off both points; the cut ends must be blunt. Run a finger over each end: no point, no splinter; if not, cut again. Cut a spare skewer for the pot. The scissors stay with you. **Bin the points and offcuts straight away.**

**Straw pieces (3 min).** Lay the straw along the gauge and cut four 15 mm pieces. Snap one piece into each of the four clips of the chassis, from above, until it clicks in. They stay there: the child never handles a loose straw piece.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Cut the skewers and straw pieces first. Slide a skewer through the two front straw pieces: it must turn freely when you flick it. Straw squeezed, skewer stiff: print the next clip size up (M → L). Straw loose, it slides out of the clip: print clip size S; until then you keep the loose straw pieces. A new chassis: snap new straw pieces into it. Push a wheel and the hook collar onto a skewer: neither must turn on it. Loose: one turn of tape on the skewer under the hub. **A new part is printed before the next session, never during it.**
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**The string and the dot (2 min).** Mark the string every 50 cm with the ruler and the marker, the first mark 50 cm from the end. Signora Rosa's line in the story is the sixth mark, 3 m from the start. Draw a dot on the side of one back wheel: **one wind is one full turn of that wheel.**

**Session day, set-up (2 min).** Lay the string straight along the floor, its end on the start line (a piece of tape). The far end of the string is clear: no stairs, no door opening into the path. Nobody stands or sits in front of the racer. Pets out of the room. The floor is dry. **Smaller home?** A 3.5 m hallway: wind 15 at the most (about 3 m, a model estimate). Only 2.5 m: wind 10 at the most; the fourth mark (2 m) is your line.

**Check before every session:** the clips, the hook collar, the wheel hubs and the skewers. A cracked or snapped-off piece: bin it straight away. A split or bent skewer: use the spare, and cut a new one before the next session. Check every band: a cracked, sticky or stiff band goes in the bin; use a spare.

**While you test: stay with your child for the whole session.** **You do:** print, cut the skewers and the straw, mark the string and the wheel, check the bands, count the winds out loud with the child, and stay. **The child does:** builds, guesses, winds, lets go, marks and records. A stiff push? You push the wheel or the hook collar on (or pull a wheel off) while the child holds the skewer. Hard to stretch a band? You stretch it while the child guides it into place.

**Stretching a band.** Stretch a band with it held low and pointing away from faces.

**Winding and letting go.** A grown-up stays with the child. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces: hold the chassis in one hand and turn the wheel with the dot by its edge. Wind 20 times at the most. Fingers and hair stay away from the back axle while it is wound. Set the back wheels down on the start line, then let go on the floor only, never in the air, never aimed at a person or a pet. After letting go, hands stay off the racer until its wheels stop.

**Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped clip, and the skewer points straight away; keep the spare rubber bands and the straw out of their reach, and store the racer in its pot out of reach. Every printed part is bigger than 30 mm; the straw pieces stay clipped in.

**In the story,** the children run the racer down an empty, covered passage, nobody in front of it: at home too, nobody stands in its path. A rain puddle lies outside the bin-store door: at home, run the racer only on a dry floor, away from water.

**Clean-up (3 min), straight after the session:** after the last run, when the wheels have stopped, you unhook the long band so it is not kept stretched, and take off the tyres. Keep the racer in one piece in the pot, with the string and the spare skewer. Worn bands and broken bits go in the bin.

**Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" When the wheels spin, ask "What do you think is wrong?" before you help; let it surprise them, then give the smallest hint: "Look at the back wheels." Before you read the science page, let the child explain first. Link back: "In a fair test, what do we keep the same?" Next day, ask: "Where did the push come from?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! If you wind 20 times, how far will it go? Tick a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-short.svg)
☐ **A** short</div>
<div markdown="1">![](illustrations/guess-middle.svg)
☐ **B** middle</div>
<div markdown="1">![](illustrations/guess-long.svg)
☐ **C** long</div>
</div>

**9–12:** "If 5 winds go ___ m, 10 winds go ___ m, because ___." Guess for 15 and 20 winds too: ___ m, ___ m.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}</style>

## Build it

<span class="reader">grown-up reads</span> **A grown-up stays with you. The skewer ends are blunt. Never take the straw pieces out of the clips.** A stiff push? A grown-up pushes the wheel or the hook collar on while you hold the skewer.

![](illustrations/parts-7.svg){.strip}

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Slide one skewer through the two front straw pieces, until the same length sticks out on each side.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Slide the other skewer through a back straw piece, the hook collar, then the other back straw piece.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Look: the same length sticks out each side; the hook collar is in the middle.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Push a wheel on each skewer end, hub side out, until it almost touches the chassis.

</div>
</div>

**Stretch a band with it held low and pointing away from faces.** Hard to stretch? A grown-up stretches the band while you guide it into place.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Lay the gauge against the chassis and a skewer: does each skewer sit square?

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Link two bands into one long band.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Loop one end of the long band over the front peg.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Slip the other end through the gap in the ring, over the post of the hook collar.

</div>
</div>

**Check:** the racer stands on four wheels. Flick a back wheel: it turns with its skewer, freely. A wheel fixed on its axle turns with it, and the axle turns in its holder.

**A wheel or the hook collar turns on its skewer?** Ask a grown-up to put one turn of tape on the skewer under the hub.

**A skewer is not square?** Ask a grown-up to press the straw pieces fully into their clips.

**A skewer is stiff in the straw?** Ask a grown-up: the straw may be squeezed. A new chassis in the next clip size is printed before the next session.

**A part cracks, or a skewer splits?** Stop. Put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Try it 1: the first run

<span class="reader">grown-up reads</span> **A grown-up stays with you.** Dry floor, pets out of the room. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Try it: wind 10 times. Hold the chassis over the start line, back wheels a finger's width up. Turn the wheel with the dot by its edge, its top towards the back. One full turn is one wind. A grown-up counts with you.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Hold that wheel still and set the back wheels down on the start line. Let go, and watch the back wheels.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Where did it stop? Say the mark next to the back wheels, or lay a pencil there.

</div>
</div>

::: fix If it doesn't work
- **The wheels spin, and the racer hardly moves?** What would help the wheels grip the floor? Stretch one rubber band into the groove of each back wheel, as a tyre: hold it low, pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it. Try again.
- **The long band unwinds, but the axle does not turn?** Set the racer on the floor. Let the long band unwind fully: hands off until it is slack. Then slip it through the gap, over the post of the hook collar.
- **A wheel or the hook collar turns on its skewer?** Ask a grown-up to put one turn of tape on the skewer under the hub.
- **The racer curves to one side?** Lay the gauge against the chassis again; push each wheel until it almost touches the chassis, a thin gap left.
- **The racer stops early, wheels stiff?** Ask a grown-up: the straw may be squeezed. A new chassis in the next clip size is printed before the next session.
- **Tyres on, but it still hardly moves, or the tyres spin at the start?** Try 10 winds; ask a grown-up for a different pair of bands.
- **A band snaps, or a part cracks, or a skewer splits?** Stop. Put the parts away. A grown-up bins any broken bit straight away. Ask a grown-up: a new band, or a new part printed before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}.page.build table,.page.build td,.page.build th{font-size:11.3pt}</style>

## Try it 2: how many winds?

<span class="reader">grown-up reads</span> **A grown-up stays with you.** Dry floor, pets out of the room. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop. **Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away.

**Fair test:** tyres on, the same floor, the same start line, the same direction. Only the number of winds changes.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Tyres on? One band in the groove of each back wheel. Stretch it held low, pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Choose your wind counts (6–8: three from 5 to 20, and one of them is 20) (9–12: 5, 10, 15 and 20).

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Hold the chassis over the start line, back wheels a finger's width up. Turn the wheel with the dot: one full turn is one wind. Wind your first count; a grown-up counts with you.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Hold that wheel still, set the back wheels down on the start line, and let go.

</div>
</div>

**16.** Read the mark next to the back wheels and write it in My results card below, or say it (9–12: in the Logbook on page 10).

**Between two marks?** Say the nearer mark (9–12: measure from the last mark with the ruler and add it).

**17.** Do steps 14 to 16 for each count (9–12: three runs for each).

**18.** Which count stops the racer on Signora Rosa's line, the sixth mark? None on the line? Choose a count between your two closest, and try it. Even 20 winds stop before the sixth mark? Never wind more than 20. A grown-up checks the tyres and links a fresh long band. Try 20 again. Still short? Your line is your 20-wind mark.

**My results card**

| winds | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
|---|---|---|---|---|
| **it stopped at (m)** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}.g2{display:grid;grid-template-columns:minmax(0,1fr) 86mm;gap:1.5mm 4mm;align-items:center}.g2 figure.fig{margin:0}.g2 figure.fig svg{max-height:none}.page.build table,.page.build td,.page.build th{font-size:11.3pt}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess: a short, middle or long run? Tick it again. What happened? Did your biggest count go farthest? How many winds stopped it on the line? Not sure yet? Not sure is a real answer: run it again another day.

![](illustrations/find-rows.svg){.strip}

**Signora Rosa's line** is the sixth mark, 3 m. My racer stops on the line with ___ winds.

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Fill it in as you run, in metres (m).

<div class="g2" markdown="1">
<div markdown="1">

| winds | run 1 | run 2 | run 3 | middle |
|---|---|---|---|---|
| **5** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **10** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **15** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **20** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

</div>
<div markdown="1">

![](illustrations/bars.svg)

</div>
</div>

Put your three runs in order; the middle one is the middle value. Draw a bar for each middle value in the bar chart.

Look at the middle column. Did 10 winds go twice as far? Did 20 winds go four times as far?

**Claim:** What did more winds do? ___

**Evidence:** What did you see? Write your middle values. ___

*Example (a different test): Claim: a higher ramp sent a toy car farther. Evidence: 30 cm, 55 cm, 80 cm. Reasoning: from higher up the car had more energy to turn into motion; rubbing wasted a little.*

**Reasoning:** Where did the energy come from, and where was some wasted? ___

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Bare back wheels spin on a smooth floor and the racer moves only a little (a few centimetres; on a grippy floor up to about half a metre). With tyres on: 5 winds about 1 m, 10 winds about 2 m, 15 winds about 3 m, 20 winds about 3.5 to 4 m, less than four times 5 winds. Bands and floors differ: your own numbers count. If more winds do not go farther, check the tyres are on and the long band is looped over the post of the hook collar; then run again.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish figure.strip{margin:0.5mm 0 1mm}.page.finish figure.strip svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 22 on your map. Draw your racer: a spiral, an arrow, a line. **9–12:** add your own number, such as "___ winds = line". Colour Coil's trail to circle 23.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the racer
![](illustrations/contrast-arrows.svg){.strip}

<span class="reader">grown-up reads</span> Winding stretches the **band**. The band keeps your push. We call it stored **energy**. Let go, and the energy turns the **back axle**. The racer rolls. **More winds, more energy, a longer run**.

**9–12: Claim, Evidence, Reasoning.** Does your reasoning say the same? What would you add? Each wind unwinds as about one back-wheel turn: about 19 cm on a 60 mm wheel. When the band is slack, the racer rolls on a little: the same bit for every count. So 20 winds go less than four times as far as 5. With a strong band the wheels can also spin at the start and waste some winds. Bare plastic wheels slip on a smooth floor: the band turns them, but they spin in place. A rubber-band tyre grips, so the turning moves the racer.
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone your racer. Choose a wind count. Ask them to guess where it stops. **9–12:** explain to someone why 20 winds don't go four times as far as 5.

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(3,1fr);gap:2mm}.page.life .tl3{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:2.5mm}.page.life .tl3>div{display:grid;grid-template-columns:11mm 1fr;gap:1.5mm;align-items:center}.page.life .bubbles{grid-template-columns:30% 1fr}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:10mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0;font-size:11pt;line-height:1.36}.page.life figure.strip{margin:0.5mm 0 0.8mm}.page.life figure.strip svg{max-height:none}.page.life .bubbles{margin-top:0.6mm}</style>

<div class="half-title">Winding in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl3" markdown="1">
<div markdown="1">

![](illustrations/life-windup.svg)

**A wind-up toy.** Turning its key winds a spring inside. Let go, and the spring turns its wheels.

</div>
<div markdown="1">

![](illustrations/life-pullback.svg)

**A pull-back toy car.** Pulling it back winds a spring. Let go on the floor, and it rolls.

</div>
<div markdown="1">

![](illustrations/life-bike.svg)

**Bicycle tyres.** Their rubber grips the ground. On ice, wheels slip and spin.

</div>
</div>
</div>

<div class="half-title">Join the dots</div>

<span class="reader">grown-up reads</span> Join the dots from 1 to 30. Who is waiting at the finish line? Colour the racer and the line.

![](illustrations/activity.svg){.comic}

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> You choose a wind count you have not tried yet. Guess the mark first. Then run it and read the mark.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** <span class="reader">grown-up reads</span> Choose one thing to change, and name it yourself. Change only the wind count or the back wheels; never wind more than 20 times. Run three times, time each run with a timer, and keep the middle values. Speed = distance ÷ time.

**9–12, big wheels:** wind 15 times at the most (they go farther). **1.** On the floor, let the long band unwind fully, then take it off the post. **2.** Pull off both back wheels. **3.** A big wheel on each back skewer end, hub side out, a thin gap from the chassis. **4.** A tyre in each groove. **5.** Loop the long band back over the post of the hook collar.

</div>
</div>

![](illustrations/swap.svg){.strip}



::: grown-up Try this too (another day, 15 min)
**Set-up:** the racer with tyres on, the string on a smooth, dry floor (no 5 m? a 3.5 m hallway and 15 winds at the most), its end on the start line; pets out of the room; the far end of the string clear. **A grown-up stays with you.** Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop. Stretch a band with it held low and pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it. A stiff push or pull? A grown-up pushes the wheel on or pulls it off while you hold the skewer. **Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session, never during it. **After:** when the wheels have stopped, a grown-up unhooks the long band; keep the racer and both big wheels in the pot, out of reach of children under 3.
:::

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
