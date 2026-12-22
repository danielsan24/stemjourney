---
exp_id: MC+2
title: "Turn It, Slide It"
band: [6-8, 9-12]
side_quest_from: 2      # the station of MC-1 (no adventure number: an Optional episode)
tier: optional
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py MC+2); words from content/MC+2/script.md; comic: illustrations/make_comic.py (20 panels; run make_comic_figs.py first); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: side-quest line, title, cover picture (the shut cupboard, the bar on its board, the small gear beside it), Explorer's Question, facts"
  2: "What you need: who's who, the parts tray from the CAD, printed / needed / nice to have / sizes; Grown-up check (plan, printing, clear the prints, test fit)"
  3: "Grown-up check, continued (test fit of the big gear, set-up, who does what, pinch point, check and Stop, under 3, story hazards, what to expect, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the shut cupboard, the worn gear, the hidden bolt, two gears: which one?)"
  5: "comic part 1, panels 5-8 (one snail-length, the printed parts, two gears turn opposite ways, Teo pushes the bar too soon)"
  6: "comic part 1, panels 9-12 (three guesses) + Guess first! (three picture cards)"
  7: "Build it, steps 1-6"
  8: "Try it, steps 7-14 + help box"
  9: "Try it: small gear, big gear (9-12), table, steps 15-22"
  10: "What did you see? (tick again, draw the pointer, the cupboard) + 9-12 Logbook + If it doesn't work"
  11: "comic part 2, panels 13-16 (hole 30: the bar stays still; the gap; hole 15; Mira keeps her 60) + Why it works"
  12: "comic part 2, panels 17-20 (the big gear goes too far, the cupboard opens, the microscope stand, Next Pull)"
  13: "Well done + the small dot MC+2 above station 2; The science of the sliding bar; Try this too"
  14: "Turn and slide in everyday life (4 tiles) + Finish the gate (activity F)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at a picture or says it; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child builds with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does them; every step has a picture"}
  - {id: fix, reader: "grown-up reads the row that fits, with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (three short sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, stage 3)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "bar, gear (the cover: the bar on its board, the small gear beside it)", prior: "wheels that turn", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "cupboard, knob (panel 1), gear (panel 2, round picture), bolt (panel 3, the bar with teeth behind the cover), snail-length (panel 3, four little snails; panel 5, Coil on the ruler), board, handle (panel 6, on the tray)", prior: "two gears that touch turn opposite ways (panel 7, drawn)", task: "follow the pictures; three guesses"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points", new_words: "none", prior: "one Coil is 3 cm (panel 5)", task: "point at A, B or C, or say it"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "slot, teeth, guide holes, pointer, triangle, flat side, key, point (parts tray p2; flat side again in step 2, key in step 9, pointer in step 12), hole 15 / hole 30 (steps 1 and 6)", prior: "the pins and gears of the gear station", task: "build, choose a hole, turn, read the mark"}
  - {block: "What did you see? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "none for 6-8; claim, evidence, reasoning (each its own line, said as a question)", prior: "the guess pictures (the same drawings), the bar with its marks", task: "tick the guess again, draw or show the pointer, choose for the cupboard"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "waving (panel 14, the gap in the Looker), jams (panel 3, said; panel 17), microscope stand (panel 19)", prior: "the child's own tries with hole 15 and hole 30", task: "follow the pictures; compare with own results"}
  - {block: "Well done, science, Try this too p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "gear tooth, bar tooth, straight (the two science pictures)", prior: "the child's own turns", task: "draw in the small dot; show someone; choose a Try this too"}
  - {block: "Everyday life and the gate p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "steering wheel, track, greenhouse (each with its tile picture), gate (the drawing)", prior: "gear and bar", task: "listen and talk; say why the gate stops; draw the missing teeth"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg, illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg, illustrations/guess-a.svg, illustrations/guess-b.svg, illustrations/guess-c.svg, illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg, illustrations/step-16.svg, illustrations/step-17.svg, illustrations/step-18.svg, illustrations/step-19.svg, illustrations/step-20.svg, illustrations/step-21.svg, illustrations/step-22.svg, illustrations/tick-guess.svg, illustrations/bar-strip.svg, illustrations/comic-4.svg, illustrations/why.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/sci-push.svg, illustrations/sci-same.svg, illustrations/life-car.svg, illustrations/life-train.svg, illustrations/life-microscope.svg, illustrations/life-greenhouse.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py MC+2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 11, "p4 6-8": 60, "p5 6-8": 60, "p6 6-8": 53, "p6 9-12": 12, "p9 9-12": 134, "p10 6-8": 54, "p10 9-12": 110, "p11 6-8": 59, "p11 9-12": 46, "p12 6-8": 55, "p13 6-8": 45, "p13 9-12": 63, "p14 6-8": 24, "p14 9-12": 29}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 0.5, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 294, "sentences": 24, "max_sentence": 40, "fk": 4.7, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 168, "sentences": 11, "max_sentence": 63, "fk": 5.0, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 838, "sentences": 66, "max_sentence": 36, "fk": 3.8, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 60, "sentences": 14, "max_sentence": 12, "fk": -0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 60, "sentences": 13, "max_sentence": 11, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 53, "sentences": 12, "max_sentence": 7, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 9}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 33, "sentences": 6, "max_sentence": 10, "fk": -0.2, "note": "grown-up reads the 6-8 lines; the child points at a picture or says it; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 1.9, "note": "grown-up reads the 6-8 lines; the child points at a picture or says it; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 295, "sentences": 41, "max_sentence": 16, "fk": 1.5, "note": "grown-up reads the steps aloud; the child builds with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 227, "sentences": 34, "max_sentence": 20, "fk": 0.6, "note": "grown-up reads the row that fits, with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 210, "sentences": 27, "max_sentence": 18, "fk": 1.4, "note": "grown-up reads the numbered steps aloud; the child does them; every step has a picture"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 134, "sentences": 18, "max_sentence": 14, "fk": 2.5, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 247, "sentences": 33, "max_sentence": 20, "fk": 1.2, "note": "grown-up reads the numbered steps aloud; the child does them; every step has a picture"}
    - {"page": 10, "block": "count", "band": "6-8", "words": 21, "sentences": 3, "max_sentence": 12, "fk": 0.1, "note": ""}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 54, "sentences": 9, "max_sentence": 10, "fk": -0.1, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 110, "sentences": 14, "max_sentence": 13, "fk": 2.0, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "If it doesn't work", "band": "gu-reads", "words": 229, "sentences": 32, "max_sentence": 20, "fk": 1.4, "note": "grown-up reads the row that fits, with the child"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 59, "sentences": 16, "max_sentence": 7, "fk": 0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 46, "sentences": 5, "max_sentence": 12, "fk": 2.9, "note": "child 6-8 read-aloud (three short sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 55, "sentences": 14, "max_sentence": 9, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 28, "sentences": 3, "max_sentence": 12, "fk": 2.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 29, "sentences": 4, "max_sentence": 10, "fk": 2.3, "note": "child 6-8 read-aloud (three short sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 16, "sentences": 3, "max_sentence": 8, "fk": 0.5, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 16, "sentences": 4, "max_sentence": 7, "fk": -1.5, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 20, "sentences": 3, "max_sentence": 9, "fk": 4.1, "note": "child 6-8 read-aloud (three short sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 35, "sentences": 6, "max_sentence": 8, "fk": -0.8, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": 3.8, "note": "page text"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 289, "sentences": 25, "max_sentence": 35, "fk": 3.1, "note": "adult helper"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 56, "sentences": 11, "max_sentence": 10, "fk": 0.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 24, "sentences": 5, "max_sentence": 8, "fk": -0.4, "note": "page text"}
    - {"page": 14, "block": "page text", "band": "9-12", "words": 29, "sentences": 3, "max_sentence": 16, "fk": 2.4, "note": "page text"}
---

+++ page cover

<p class="adv">Side-quest from station 2 · The Hum Room · MC+2 Machines</p>

# Turn It, Slide It

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
How far does the bar slide when the gear turns once?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 .6mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Printed for this booklet:** board ×1, bar ×1, handle ×1. **Already made at the gear station:** small gear (15 teeth) ×1, big gear (30 teeth) ×1, pins ×3, knob ×1. No gears yet? Print these from `dist/print/MC-1/single_parts/`: gear15 ×1, gear30 ×1, crank (the knob) ×1, pin_M ×3 (about 18 g and about 0.7 h more, model estimate). <!-- plain-ok -->

**Needed:** nothing from home; only a flat table with 40 cm clear from side to side.

**Nice to have:** a pencil (to write the Logbook; or say it aloud) · a ruler (9–12, to check the bar's marks) · tape (one turn round a loose knob peg) · journey map, A3 or 2 × A4 (the small dot MC+2) · coloured pencils or markers (map, page 14, marks of one-colour prints) · a yoghurt pot with cling film (keeps the parts).

**Sizes:** use the pins that fitted at the gear station. A gear or the bar feels stiff on its pin? S pin. A pin is loose in the board? L pin.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, except Try this too. Ages 6–8: skip page 9. Another day: Try this too and page 14. Pause? After step 6: leave the board as it is, out of reach. **Times:** print a day ahead, about 1.8 h, about 40 g (slicer estimate); test fit 5 min; set-up 2 min; session 35 min (6–8) or 45 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/MC+2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. **Clear the prints:** peel off loose strings and any first-layer lip with your fingers, before the session.

**Test fit (5 min), right after printing,** so a reprint is done before session day. Turn the board so its pointer is nearest you. The two guide holes are the ones nearest the pointer. Lay the bar over them, numbers up, teeth towards 15 and 30. Push two pins through the bar's slot into the two guide holes, **the flat side of each pin's head towards the pointer** (the size letter then reads upright): each clicks, and one finger slides the bar from end to end. Slide the bar right, to 0. Put the small gear on the third pin, point its arrow at triangle 15 and push the pin into hole 15, any way round. Teeth on teeth? Do not push: turn the gear a tiny bit until it drops in, then push the pin. Set the handle's key in the arrow and the knob in the handle's small hole. Hold the board flat at its back edge and turn clockwise: one turn of the handle slides the bar smoothly.
:::

+++ page bom adult adult2

<style>.page.adult2 .box.grown-up{padding:1.6mm 3.2mm}.page.adult2 .box.grown-up .box-title{margin-bottom:.6mm}.page.adult2 .box.grown-up p{margin:0 0 .7mm}</style>

::: grown-up Grown-up check, continued
**Test fit, the big gear.** Slide the bar to 0. Lift off the handle and knob, squeeze the gear pin's tail tips under the board and pull it out. Test the same with the big gear in hole 30, its arrow at triangle 30 and the knob in its own small round hole: half a turn is enough. Never force the bar at its end. Stiff? Use S pins. Loose? Use L pins. Both are in the gear station's print pack, in `fit_variants.3mf`. **A new part is printed before the next session, never during it.** Then take everything apart: the child builds it.

**One colour only?** Go over the bar's numbers and marks, the gears' arrows and the board's numbers, triangles and pointer with a marker.

**Session day, set-up (2 min).** Put the board on a flat indoor table, its pointer nearest the child, with 40 cm clear from side to side: the bar slides out past both ends of the board. Lay out the parts. No cups or plants beside the board.

**Stay with the child for the whole session.** **You do:** print, test the fits, hold the board flat while the child pushes or pulls a pin and all the time the child turns the knob, pull out a stiff pin. **The child does:** guesses, builds, chooses the hole, turns the knob, reads the mark, says or writes what they see. **Hold the board** at its back edge, by triangle 30, clear of the gear and the bar: a light push on the knob can tip it. A child who cannot turn the knob tells you which way and when to stop, and you turn it.

**Pinch point:** a fingertip can be pinched where the gear meets the bar, between the bar's slot and a pin, and under the turning handle. The child turns by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it. Pushing a pin in? No hand under the hole.

**Test objects:** every part is 30 mm or longer. Nothing small goes on the bar: no coins, beads or marbles.

**Check before every session:** look over the bar's teeth and thin ends, both gears' teeth, the pins' split tips, the handle's key, the knob's peg and the board round its holes. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bar, a gear, a pin, the handle, the knob or the board cracks, or the bar jams hard: hands off, take the knob out, and put the part away, out of reach. A new part is printed before the next session, never during it. A new board takes about 31 g (model estimate).

**Younger children in the house (under 3):** bin a snapped tooth or any broken bit at once, and store the pins, the knob, the handle and the gears in a closed pot out of their reach. They stay away from the table while the loose pins and knob are out.

**In the story,** Signora Ines puts the gear into the old cupboard, and the children keep their fingers out. At home, nobody puts fingers or tools into a real lock, bolt or door. Page 14 shows a sliding gate: stand well back from a real one, because it can start by itself.

**What to expect (model estimates).** Small gear in hole 15, one turn: the bar slides about 94 mm, a little past its mark 3. Reading 91 to 97 mm is fine. Outside that? Go back to 0 and turn once more, slowly, stopping with the handle's point right at its triangle. Small gear in hole 30: the bar stays still; that is the planned surprise. Big gear in hole 30, half a turn: about 94 mm again. Big gear, a whole turn: the bar reaches its end at 120 mm, mark 4, after about two thirds of the turn.

**Clean-up (3 min):** lift off the handle and knob. Tip the board up, squeeze each pin's tail tips under the board and pull it out. Put the gears, pins and knob back with the gear station's parts, and the bar, board and handle with them, out of reach. Broken bits go in the bin.

**Ask, don't tell.** Let the child build and turn; do not take over. At the guess, ask: "Why do you think so?" At step 6, do not say which hole works. Hole 15 first? Ask after step 14: "What would happen in hole 30?" Let them guess, then try it. When the bar stays still, let it surprise them, then ask the smallest question: "What does the gear touch?" The child explains first, before you read page 11. After the last try, ask: "Was your guess right? What did you see that changed your mind?" Link back: "Two gears that touch: which way did each one turn?" Next day, ask: "Where could a turning wheel slide something at home?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict p{line-height:1.35}</style>

![](illustrations/comic-3.svg){.comic}

::: predict Guess first!
<span class="reader">grown-up reads</span> The small gear turns once. How far will the bar slide? Point to the picture nearest your guess, or say it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
☐ **A:** a little.</div>
<div markdown="1">![](illustrations/guess-b.svg)
☐ **B:** about one Coil.</div>
<div markdown="1">![](illustrations/guess-c.svg)
☐ **C:** more than two Coils.</div>
</div>

**9–12:** One turn of the small gear will slide the bar ___ mm, because ___.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none;display:block}figure.strip{margin:.5mm 0 1.2mm}figure.strip svg{max-height:none;display:block}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Build it

<span class="reader">grown-up reads</span> A grown-up stays with you and holds the board flat while you push a pin. No hand under the hole. **Turn by the knob, slowly. Fingers stay off the teeth and out of the slot.** Keep the table clear on both sides: the bar slides out past the board. **Turn the board so its pointer is nearest you.** The two guide holes are the ones nearest the pointer.

![](illustrations/parts-7.svg){.strip}

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Lay the bar over the two guide holes, numbers up, teeth towards 15 and 30.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Push a pin through the slot into a guide hole. Flat side towards you!

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Push a second pin into the other guide hole, the same way round. Click!

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Slide the bar to the right until it stops. The pointer shows 0.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Put the small gear on the third pin, up against the head.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Hold the gear over the board. Which hole will you choose: 15 or 30?

</div>
</div>

**A guide pin won't go in?** Turn it. Stop when its head's flat side faces you and the pointer. Its letter then reads the right way up. Push until you hear or feel the click.

**Hard to push?** A grown-up holds the board flat. You push with your thumb. No hand under the hole. Still stiff? A grown-up pushes the pin in. **Any step too hard?** A grown-up does it. You say where and which way.

**Which hole is which?** Each triangle points at its own hole. The number beside the triangle is the hole's number.

**Gear first, then the board!** The pin's head is wider than the gear's hole.

**Something cracks?** Stop: hands off. Tell your grown-up. The grown-up puts the part away, out of reach. A new part is printed before the next session, never during it.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none;display:block}figure.strip{margin:.5mm 0 1.2mm}figure.strip svg{max-height:none;display:block}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Try it

<span class="reader">grown-up reads</span> A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Point the gear's arrow at your number's triangle.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Push the pin into the hole this triangle points at. Click!

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Set the handle on the gear, its key down in the arrow.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Drop the knob into the handle's small round hole.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Turn the knob once round, slowly, clockwise.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Did the bar move? Read the bar's mark at the pointer. Still? See Help below.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Turn back the other way until the pointer shows 0.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Do steps 11 and 12 again. Is it the same mark?

</div>
</div>

**One turn:** the handle's point comes back to its triangle. **Read the mark** from straight above: each number on the bar is one snail-length. **Hard to push or hard to turn?** A grown-up holds the board flat. You push with your thumb, or turn with two fingers. No hand under the hole. **Still hard?** A grown-up does that step. You say where, which way and when to stop.

::: fix Help for steps 7 to 14
- **The bar stays still?** Look closely: what does the gear touch? Lift off the handle with its knob. A grown-up tips the board up and squeezes the pin's tail tips. You pull the pin out. Slide the bar to 0. Do steps 7 to 14 again with the other hole.
- **The gear won't drop down?** Slide the bar to 0. Point the arrow at the triangle. **Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin. The big gear only fits hole 30.
- **The knob turns only one way?** Good: the bar is at its end. Turn the other way.
- **The handle lifts off?** Put its key back in the arrow. Press lightly on the knob as you turn.
- **The knob falls out?** Put it back. Too loose? A grown-up wraps one turn of tape round its peg.
- **Bar or gear stiff?** Ask a grown-up for the S pins. **A pin wobbles or lifts out?** Ask a grown-up for the L pins.
- **Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none;display:block}figure.strip{margin:.5mm 0 1.2mm}figure.strip svg{max-height:none;display:block}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.page.build .nine-twelve td{height:6.2mm;padding:.5mm 2mm;vertical-align:middle}</style>

## Try it: small gear, big gear (9–12)

<span class="reader">grown-up reads</span> A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.

<div class="nine-twelve" markdown="1">

### Predict first, then turn

The bar has a number every 30 mm, a short mark every 5 mm. Read it at the pointer. Two short marks past 1 is 40 mm. Bar teeth are 6.28 mm apart. Row 1: write your guess from before you built. Guess rows 2 and 3 now, before you turn. Start each row at 0, point or arrow at its triangle. Turn clockwise. **When the bar stops, stop turning: never force it.**

| gear | turns | my guess (mm) | I measured (mm) |
|---|---|---|---|
| **1** small, back in hole 15 | 1 |  |  |
| **2** big, hole 30 | ½ |  |  |
| **3** big, hole 30 | 1 |  |  |
| **4** my choice: |  |  |  |

</div>

**Row 1:** one turn. Write the mark. **Then swap gears.** A grown-up tips the board up for step 16:

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Lift off the handle with its knob.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** A grown-up squeezes the pin's tail tips. Pull it out.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Swap the small gear for the big gear, number up.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** Slide the bar right until the pointer shows 0.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** Point the big gear's arrow at triangle 30.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Push the pin into the hole triangle 30 points at. Click!

</div>
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Drop the knob into the big gear's small round hole.

</div>
<div markdown="1">

![](illustrations/step-22.svg)

**22.** Turn half round, clockwise: the arrow points at the bar.

</div>
</div>

<div class="nine-twelve" markdown="1">

**Row 2:** write step 22's mark. **Row 3:** back to 0. Turn one whole turn, or until the bar stops. Write the mark. **Row 4:** change one thing: the gear, the hole or the turns. The big gear only fits hole 30. The small gear needs the handle.

</div>

**Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin. **Hard to push?** A grown-up holds the board flat. No hand under the hole. Still stiff? A grown-up pushes the pin in.

**Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none;display:block}figure.strip{margin:.5mm 0 1.2mm}figure.strip svg{max-height:none;display:block}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## What did you see?

<span class="reader">grown-up reads</span> **My guess was:** A, B or C? Tick it again. What did the bar do?

![](illustrations/tick-guess.svg){.strip}

<span class="reader">grown-up reads</span> **One turn of the small gear:** look at your bar. Then draw the pointer on this one. Or show it with a finger. Each number is one snail-length.

![](illustrations/bar-strip.svg){.strip}

::: count The cupboard
<span class="reader">grown-up reads</span> Its bolt must slide more than 2, less than 4 snail-lengths. Would you put the small gear in? Say why.
:::

<style>.page.build .box.count{margin:.6mm 0;padding:.4mm 3mm;background:#fff}.page.build .box.count .box-title{float:left;margin:0 2mm 0 0;line-height:1.35}</style>

<div class="nine-twelve" markdown="1">

### 9–12 Logbook

**Mira's example.** Claim: two gears that touch turn opposite ways. Evidence: the big one turned left, the small one right. Reasoning: where they touch, both teeth go the same way.

**Claim:** What did you see? How far does one turn of the small gear slide the bar? ___

**Evidence:** small gear, 1 turn: ___ mm. Big gear, ½ turn: ___ mm; until it stops: ___ mm.

**Reasoning:** Count the teeth: small gear ___, big gear ___. Teeth past the bar: small gear, 1 turn ___; big gear, half a turn ___.

Compare small gear, 1 turn, with big gear, ½ turn. What do the teeth tell you? ___ Was my guess close? What changed my mind? ___

</div>

::: fix If it doesn't work
- **Every number is a real result.** Write what you see, even when it surprises you.
- **Turning again?** A grown-up stays with you and holds the board flat at its back edge while you turn. **Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.
- **The mark is a bit different each time?** Start at 0. Stop with the handle's point, or the big gear's arrow, right at its triangle. Turn slowly.
- **The bar stops before the big gear's turn is done?** Stop turning. Write the mark: a real result.
- **The big gear won't drop down?** Slide the bar to 0. Point the arrow at triangle 30. Use hole 30. **Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin.
- **Bar or gear stiff?** Ask for the S pins. **A pin wobbles or lifts out?** Ask for the L pins.
- **Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.
:::

**Stop here! Turn the page only after your last try.**

+++ page comic

![](illustrations/comic-4.svg){.comic}

<style>.page.comic .box.why{margin-top:2.5mm;padding:1.6mm 3mm}.wy{display:grid;grid-template-columns:92mm 1fr;gap:3mm;align-items:center}.wy figure.fig{margin:0}.wy figure.fig svg{max-height:none;display:block}.page.comic .box.why p{margin:0 0 1mm;line-height:1.35}</style>

::: why Why it works
<div class="wy" markdown="1">
<div markdown="1">

![](illustrations/why.svg)

</div>
<div markdown="1">

**9–12:** Mira's 60 mm went over and back across the gear. Once round it, where the teeth meet, is about 94 mm.

**9–12:** The big gear has 30 teeth. Half a turn sends 15 teeth past the bar: 94 mm again. A whole turn needs a longer bar.

</div>
</div>
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish p{margin:0 0 1mm;line-height:1.35}.page.finish figure.fig svg,.page.finish .box.why figure.fig svg,.side-grid figure.fig svg{max-height:none;display:block}.page.finish .box.grown-up{column-count:1;margin:1mm 0;padding:1mm 3mm;font-size:11pt;line-height:1.36}.page.finish .box.why{margin:1mm 0;padding:1mm 3mm}.page.finish .bubbles{margin-top:1mm}.page.finish .tbubble{padding:1mm 3.5mm}.page.finish .half-title{margin-bottom:1mm}.page.finish .box.stamp{margin:0 0 1mm;padding:.8mm 2.4mm}.page.finish figure.fig,.page.finish figure.comic{margin:0 0 .6mm}</style>

<div class="half-title">Well done!</div>

<div class="side-grid" style="grid-template-columns:1fr 62mm;gap:4mm;align-items:center" markdown="1">
<div markdown="1">

::: stamp
<span class="reader">grown-up reads</span> Find the small dot MC+2 above station 2. Draw a tiny gear and an arrow. Or draw one arrow, or say it and a grown-up draws.
:::

**Show someone.** They guess first. Turn the knob once. A grown-up holds the board flat.

**9–12:** write your own number: "15 teeth = about ___ mm".

</div>
<div markdown="1">

![](illustrations/mapmark.svg){.comic}

</div>
</div>

<div class="half-title">The science of the sliding bar</div>

::: why Why it works
<div class="side-grid" style="grid-template-columns:80mm 1fr;gap:4mm;align-items:center" markdown="1">
<div markdown="1">

![](illustrations/sci-push.svg)

Each **gear tooth** pushes one **bar tooth** along. The slot and pins keep the bar **straight**.

</div>
<div markdown="1">

![](illustrations/sci-same.svg)

Small gear touching? One turn from 0 always slides the bar equally far.

</div>
</div>

**9–12:** Count the teeth that go past. Multiply by 6.28 mm:

15 × 6.28 mm is about 94 mm.
:::

::: grown-up Try this too
**Set up:** 40 cm clear from side to side. Pointer nearest you. Bar over the two guide holes nearest the pointer, numbers up, teeth towards 15 and 30. Two pins through the slot, flat sides towards you: click! Slide the bar right, to 0. Small gear on the third pin, arrow at triangle 15, pin into that hole. Teeth on teeth? Do not push: turn the gear a tiny bit until it drops in, then push the pin. Handle's key in the arrow, knob in the handle. Big gear: triangle and hole 30, no handle, knob in the gear. Turn clockwise. Changing gears: a grown-up tips the board up and squeezes the pin's tail tips. A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Stiff pin? A grown-up pushes it in or pulls it out. No hand under the hole. Any step too hard? A grown-up does it; you say where, which way and when to stop.

**Check before every session:** look over the bar's teeth and thin ends, both gears' teeth, the pins' split tips, the handle's key, the knob's peg and the board round its holes. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bar, a gear, a pin, the handle, the knob or the board cracks, or the bar jams hard: hands off, take the knob out, and put the part away, out of reach. A new part is printed before the next session, never during it.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**6–8:** <span class="reader">grown-up reads</span> Pick 1, 2 or 3 on the bar. How much must you turn? Guess, then try!

</div>
<div class="tbubble" markdown="1">

**9–12:** <span class="reader">grown-up reads</span> Choose one thing to change, and name it. Change the gear, the hole or the turns. Keep the rest the same.

Guess in mm first. Read the mark at the pointer. Was your guess close?

</div>
</div>

+++ page life

<style>.page.life .tile{padding:1.6mm 3mm}.page.life .tile figure.fig{margin:0 0 .8mm}.page.life .tile figure.fig svg{max-height:26mm;display:block;margin:0 auto}.page.life .tile p{line-height:1.35}.page.life p{margin:0 0 1.2mm;line-height:1.35}</style>

<div class="half-title">Turn and slide in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-car.svg)

<span class="reader">grown-up reads</span> **A car**. The steering wheel turns a gear. The gear slides a bar that steers the front wheels.

</div>
<div class="tile" markdown="1">

![](illustrations/life-train.svg)

<span class="reader">grown-up reads</span> **A mountain train**. A gear under the train climbs a track with teeth.

</div>
<div class="tile" markdown="1">

![](illustrations/life-microscope.svg)

<span class="reader">grown-up reads</span> **A microscope**. You turn a knob. The tube moves up or down.

</div>
<div class="tile" markdown="1">

![](illustrations/life-greenhouse.svg)

<span class="reader">grown-up reads</span> **A greenhouse**. You turn a handle. Bars with teeth push the windows open.

</div>
</div>

<div class="half-title">Finish the gate</div>

<span class="reader">grown-up reads</span> The gate stops at the gap. Why? Say it. Draw the missing teeth, the same distance apart. Or point, and a grown-up draws.

**9–12:** how many teeth are missing? Can you work it out before you draw?

![](illustrations/activity.svg){.comic}

A real sliding gate can start by itself: stand well back, and never touch its teeth.

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
