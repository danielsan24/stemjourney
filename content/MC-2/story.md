---
exp_id: MC-2
title: "The Cam That Makes Things Dance"
band: [6-8, 9-12]
week: 3
arc: 1
tier: core
difficulty: 1
session_minutes: {6-8: 45, 9-12: 55}
format: "12-page comic booklet (design/BOOKLET_TEMPLATE.md, HUMAN_DIRECTIVES 11); comic script: illustrations/make_comic.py (20 panels)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 12
  1: "cover: title, cover picture (the machine in the Hum Room), Explorer's Question, facts"
  2: "What you need: Who's who strip, parts tray from the CAD, From home split Needed / Nice to have + Grown-up check"
  3: "comic part 1, panels 1-4 (hook, plain English: Rosa's bird waits, then nods; its hidden wheel (only the hub shows) breaks and falls out in bits, the bird stops; Pia and Mira come; Ines: what makes the rod go up?)"
  4: "comic part 1, panels 5-8 (three cams; Teo wants to test first; Ines: what will each cam do?)"
  5: "comic part 1, panels 9-12 (three children, three guesses; hand-off) + Guess first! box"
  6: "Build it, steps 1-6"
  7: "Build it, steps 7-8 + Try it (incl. T5b, the child picks the wait-then-nod cam; T7, the no-dance test: the crank disc in the middle)"
  8: "If it doesn't work + Logbook (9-12 table, graph, CER)"
  9: "comic part 2, panels 13-16 (the snail cam jams backwards, as the reader met it in Try it T6; the arrow; up-up-FLOP; Mira wants to erase her guess)"
  10: "comic part 2, panels 17-20 (keep both numbers; testing shows the egg cam gives the wait-then-nod dance of Rosa's bird; Teo asks what pushes it up and what lets it drop; Pia fits an egg cam and the bird waits, then nods; Next Pull)"
  11: "Mark your map; The science of cams + two Try this too bubbles"
  12: "Cams in everyday life (4 tiles) + Design your own cam (page-12 activity D, design/PAGE12_ROTATION.md; scene: Signora Rosa's flat)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "tagged GROWN-UP READS: adult reads the 6-8 instructions aloud; the child answers by drawing lines between pictures; 9-12 sentence alone"}
  - {id: build, reader: "adult reads the step captions aloud; the 6-8 child follows the pictures (GUIDANCE 5.2)"}
  - {id: try, reader: "numbered steps (tagged GROWN-UP READS): adult reads aloud, child does; each step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone"}
  - {id: mapmark, reader: "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); Try this too: adult reads aloud to 6-8, 9-12 alone"}
  - {id: life, reader: "adult reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_notes:   # fx3-10 (judge E r10): qualitative and reader/task notes per child block (hand-written; reading_check below is generated)
  - {pages: "3-5, 9-10", block: "comic", vocabulary: "cam (p4 caption: 'turning parts whose edge is near the middle, then far', with the three cams pictured), wheel (turning in the bird's box: only its hub shows in a window before it breaks), rod, crank, arrow, mm; every character named by page 4", support: "every bubble <= 8 words beside its speaker; the action is pictured (CAD renders of the real machine, close-ups of the snail cam, curved turn arrows); the grown-up reads aloud to 6-8", demand: "follow a cause: the bird needs a dance that waits, the egg cam waits, so the egg cam fixes it (p3 -> p10); keep a wrong guess (Mira 30 vs about 15)"}
  - {pages: "5", block: "Guess first! 6-8", vocabulary: "cam, dancer, curly arrow, bar (how high)", support: "grown-up reads the instructions; the child answers by drawing lines between pictures, no writing", demand: "match a shape to a height pattern (a picture-to-picture inference); no wrong answer is marked"}
  - {pages: "5", block: "Guess first! 9-12", vocabulary: "radius (glossed in the sentence: from the middle of its square hole to its edge), mm, lift", support: "a sentence frame with blanks; the ruler task is named step by step (middle of the square hole to the edge, smallest and biggest)", demand: "draw the 6-8 lines too (a shape guess to compare with the graph); measure two radii with a ruler (to about 1 mm) and subtract; write a reason"}
  - {pages: "7", block: "Try it", vocabulary: "crank, follower, shaft, tab, disc, knob", support: "tagged grown-up reads (6-8); every step pictured; Try it has its own Plum T1-T8 tags (and T5b, the child's own cam choice) (beside each line and on its picture, touching the part or arrow), distinct from the Sun Build numbers; forward and backward drawn as big curved arrows with a tick or a cross", demand: "turn, watch and copy a motion; swap parts; run a control (the no-dance test) and guess first"}
  - {pages: "8", block: "Logbook 9-12", vocabulary: "reading, lift, biggest, smallest, claim, evidence, reasoning", support: "a 3 x 8 table, a labelled graph grid, Mira's filled-in claim-evidence-reasoning example on another question (a big gear turning a small gear, introduced in the sentence), then a frame with blanks", demand: "read a scale at eye level 24+ times, plot three lines, compute lift = biggest - smallest, write a CER (second use, introduced in MC-1; the height-vs-turn graph plots the same table, with a grey worked example drawn on the grid); say it or write it"}
  - {pages: "11", block: "Why it works + Try this too", vocabulary: "cam, shaft, follower (bold, and labelled in the contrast picture: still, far/up, near/down), weight", support: "6-8 hears two sentences that match the picture labels; the Try this too bubbles are read aloud to 6-8", demand: "link distance from the shaft to height; choose a cam for a new dancer; change one thing and compare"}
reading_check:   # GENERATED by tools/reading_check.py MC-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 12, "p3 6-8": 58, "p4 6-8": 52, "p5 6-8": 28, "p5 9-12": 42, "p7 9-12": 83, "p8 9-12": 159, "p9 6-8": 39, "p10 6-8": 55, "p11 6-8": 35, "p11 9-12": 57}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 4.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 390, "sentences": 30, "max_sentence": 31, "fk": 4.7, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 49, "sentences": 4, "max_sentence": 28, "fk": 5.1, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 58, "sentences": 13, "max_sentence": 7, "fk": 0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 4, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 52, "sentences": 9, "max_sentence": 11, "fk": -0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 28, "sentences": 8, "max_sentence": 8, "fk": -1.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "Guess first!", "band": "6-8", "words": 59, "sentences": 10, "max_sentence": 10, "fk": 0.3, "note": "tagged GROWN-UP READS: adult reads the 6-8 instructions aloud; the child answers by drawing lines between pictures; 9-12 sentence alone"}
    - {"page": 5, "block": "Guess first!", "band": "9-12", "words": 42, "sentences": 4, "max_sentence": 17, "fk": 3.4, "note": "tagged GROWN-UP READS: adult reads the 6-8 instructions aloud; the child answers by drawing lines between pictures; 9-12 sentence alone"}
    - {"page": 6, "block": "Build steps", "band": "gu-reads", "words": 100, "sentences": 13, "max_sentence": 11, "fk": 2.5, "note": "adult reads the step captions aloud; the 6-8 child follows the pictures (GUIDANCE 5.2)"}
    - {"page": 7, "block": "Try it steps", "band": "9-12", "words": 83, "sentences": 17, "max_sentence": 14, "fk": -0.2, "note": "numbered steps (tagged GROWN-UP READS): adult reads aloud, child does; each step has a picture"}
    - {"page": 7, "block": "Try it steps", "band": "gu-reads", "words": 98, "sentences": 13, "max_sentence": 11, "fk": 2.5, "note": "numbered steps (tagged GROWN-UP READS): adult reads aloud, child does; each step has a picture"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 159, "sentences": 17, "max_sentence": 18, "fk": 3.5, "note": "child 9-12 alone"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 199, "sentences": 18, "max_sentence": 26, "fk": 2.8, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 39, "sentences": 14, "max_sentence": 6, "fk": 0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 10, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 55, "sentences": 12, "max_sentence": 9, "fk": -0.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 11, "block": "comic bubbles and captions (mapmark.svg)", "band": "6-8", "words": 11, "sentences": 3, "max_sentence": 4, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 11, "block": "Mark your map", "band": "6-8", "words": 17, "sentences": 2, "max_sentence": 11, "fk": 1.6, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 24, "sentences": 2, "max_sentence": 12, "fk": 2.9, "note": "child 6-8 read-aloud (two sentences); Try this too: adult reads aloud to 6-8, 9-12 alone"}
    - {"page": 11, "block": "Try this too", "band": "6-8", "words": 60, "sentences": 11, "max_sentence": 11, "fk": -0.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 11, "block": "Mark your map", "band": "9-12", "words": 43, "sentences": 8, "max_sentence": 10, "fk": 1.6, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
    - {"page": 11, "block": "Try this too", "band": "9-12", "words": 14, "sentences": 1, "max_sentence": 14, "fk": 3.4, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 12, "block": "Everyday life tiles", "band": "6-8", "words": 58, "sentences": 10, "max_sentence": 12, "fk": 1.5, "note": "adult reads aloud to 6-8; 9-12 alone"}
bom:
  printed: [base, side plate x2, bridge, bushing M x2, shaft M, crank disc, follower M, round cam, egg cam, snail cam]
  printed_if_needed: [bushing S or L, shaft S or L, follower S or L]
  home_kit_needed: []   # HUMAN_DIRECTIVES 12: the experiment works with the printed parts alone
  home_kit_nice_to_have: [paper (one sheet) + tape + child-safe scissors (the optional paper dancer; the adult does all cutting), markers or a pencil (say it or write it), yoghurt pot with a lid or cling film (to store the parts), ruler (9-12 guess), the A3 journey map + markers (page 11)]
  topup: []
grown_up_check: {hazards: "fingertip pinch between cam and follower; small parts for under-3s; printer is adult-only and the only mains device; scissors stay with the adult", print_hours: 2.2, session_minutes: "45 (6-8) / 55 (9-12)"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/bom.svg, illustrations/kit.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/cam-round.svg, illustrations/cam-egg.svg, illustrations/cam-snail.svg,
  illustrations/dance-a.svg, illustrations/dance-b.svg, illustrations/dance-c.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg,
  illustrations/try-it.svg, illustrations/swap.svg, illustrations/try-back.svg, illustrations/try-still.svg, illustrations/graph.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/why.svg,
  illustrations/life-sewing.svg, illustrations/life-engine.svg, illustrations/life-musicbox.svg, illustrations/life-toy.svg, illustrations/activity.svg, illustrations/whoswho.svg]
---

+++ page cover

<p class="adv">Adventure 3 · The Hum Room · MC-2 Machines</p>

# The Cam That Makes Things Dance

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
How can something that goes round make something go up and down?
:::

![](illustrations/facts.svg){.comic}

+++ page bom

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Printed (size M):** 12 parts, about 69 g; spares only if page 8 asks. **From home, needed:** nothing. **Nice to have** (see the pictures): paper dancer, yoghurt pot with a lid or cling film, journey map (`dist/pdf-a3/journey_map.pdf`, once for the year: A3 or 2 × A4 taped). **Top-up:** none.

![](illustrations/kit.svg){.comic}

<style>.page.bom .box.grown-up{line-height:1.35;margin-top:1mm;padding-top:1.2mm;padding-bottom:.8mm}.page.bom .box.grown-up .box-title{margin-bottom:.4mm}.page.bom p{margin-bottom:.6mm}.page.bom .box.grown-up p{margin:0 0 .5mm;break-inside:auto}.page.bom .box.grown-up li{margin-bottom:0;break-inside:auto}.page.bom .box.grown-up ul{margin:0 0 .8mm}.page.build .write-lines{height:19.2mm}.page.build .keep td:first-child{white-space:nowrap}.page.build .two-col ul{list-style:none;padding-left:0;margin:0}.page.build .two-col li{padding-left:10.5mm;text-indent:-10.5mm}.tt{display:inline-block;min-width:8.6mm;margin-right:1.4mm;text-indent:0;text-align:center;background:#7a4fa3;color:#fff;font-weight:800;border:0.3mm solid #1f2328;border-radius:1.4mm;line-height:1.25}</style>

::: grown-up Grown-up check
**Stay with the child throughout:** 45 min (6–8), 55 min (9–12); essential: up to the page 11 map. **Break:** after Build step 8 if the child tires.

**Before:** the day before, print the 12 parts (`experiments/MC-2/cad/out`, A1 mini `a1mini/`, 2.2 h) in a ventilated room, children away. Week 1 fit test tight? Print the S parts; loose? The L parts. **Then 15 min:** pull off any thin plastic hairs by hand; check the follower drops freely and the cams and disc slide on (too tight: S shaft); marker over the numbers.

**Hazards:** no flame, heat, chemicals, magnets, batteries or pressure; no mains in the session. Cam and follower can pinch a fingertip: turn only by the disc, knob or shaft tab, slowly, other hand on the base. Parts are not for the mouth.

- **Workspace:** a clear table; parts in the pot. **Test objects:** only the paper dancer; every part is at least 30 mm.
- **Check every session:** follower tip, bushings, cams and the crank disc's middle (round both its holes). Cracked, or a piece snapped off? Bin the small piece at once; reprint the part.
- **Never force it. Under-3s:** lidded pot.

**You do:** printing, numbers, all cutting; if small parts are hard, hold the cam and line up the square holes (steps 4–5, T3–T5) while the child pushes the shaft. **The child does:** building, guessing, cranking, measuring, saying or writing what happened. **Don't do it for them:** a wobbly first try is fine; step in only for the pinch rule, a hold, a stuck part or a page 8 hint.

**Ask, don't tell:** a chat, not a quiz. Link back: "A crank can turn a wheel round. What turns round here, and what goes up and down?" T6 jam: "Why only one way?" (hint: "Can the step push the tip up?"). Page 5 guess: "What makes you think so?" After T8: "What did you see that changed (or kept) your guess?" A wrong guess is a good result. <b style="white-space:nowrap">9–12:</b> they say why lifts differ; check eye level.

**Expect (don't say it first):** lifts about 16 mm (round), 15 mm (egg, waits), 15–16 mm (snail); middle disc: still at 30 mm. Snail jams backwards: its step cannot lift the tip.

**Clean-up (5 min):** all in the pot; broken bits: bin.
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

::: predict Guess first!
<span class="reader">grown-up reads</span> **Ages 6–8:** Each cam makes the paper dancer on top dance. The curly arrow shows which way it turns. Each bar is how high the dancer is. Point to, or draw a line to, each cam's dance.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/cam-round.svg)
**1** round cam</div>
<div markdown="1">![](illustrations/cam-egg.svg)
**2** egg cam</div>
<div markdown="1">![](illustrations/cam-snail.svg)
**3** snail cam</div>
</div>

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/dance-a.svg)
**A** slow up, then jump down</div>
<div markdown="1">![](illustrations/dance-b.svg)
**B** smooth up and down</div>
<div markdown="1">![](illustrations/dance-c.svg)
**C** wait, up, down</div>
</div>

**Ages 9–12:** Draw the lines too. Then use a ruler: measure the snail cam's radius, smallest and biggest. Radius: middle of its square hole to its edge. Say it or write it: "The snail cam will lift __ mm, because its radius goes from __ to __."
:::

+++ page build

## Build it

<div class="step-grid tall" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg){.small}

**1.** Push both side plates down into the slots in the base.

</div>
<div markdown="1">

![](illustrations/step-2.svg){.small}

**2.** Press the bridge onto the tops of the two plates.

</div>
<div markdown="1">

![](illustrations/step-3.svg){.small}

**3.** Push a bushing into each plate's hole. The wide rim goes on the outside.

</div>
<div markdown="1">

![](illustrations/step-4.svg){.small}

**4.** Hold the round cam between the plates, in the middle. Line its hole up with the bushings.

</div>
<div markdown="1">

![](illustrations/step-5.svg){.small}

**5.** Push the shaft through, tab on the left. Twist it until it slides into each square hole.

</div>
<div markdown="1">

![](illustrations/step-6.svg){.small}

**6.** Push the crank disc onto the right end, numbers outside. Got a crank knob (optional)? Slide it loosely into the hole by 5. No knob? Turn the disc by its edge. <!-- plain-ok -->

</div>
</div>

+++ page build

<div class="step-grid tall" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg){.small}

**7.** Optional: draw a dancer on the paper. Tape it into the slit in the follower's head.

</div>
<div markdown="1">

![](illustrations/step-8.svg){.small}

**8.** Drop the follower into the bridge, numbers facing you.

</div>
</div>

## Try it

<span class="reader">grown-up reads (6–8)</span> <span class="reader">9–12 reads alone</span>

<div class="two-col" markdown="1">

- <span class="tt">T1</span> Round cam in? Crank slowly, the way the disc's arrow points. Watch the dancer. Copy its dance with your arm!
- <span class="tt">T2</span> To swap: lift out the follower, pull off the disc.
- <span class="tt">T3</span> Pull the shaft out by its tab. Put in the next cam.
- <span class="tt">T4</span> Its arrow must point clockwise, seen from the disc side.
- <span class="tt">T5</span> Rebuild as in Build steps 4&nbsp;to&nbsp;6, then 8. Which number makes the dancer highest? 9–12: its Logbook row.
- <span class="tt">T5b</span> **Your choice:** which cam makes your dancer wait, then nod, like Rosa's bird? Crank to check.
- <span class="tt">T6</span> Snail cam in? Crank backwards, gently. What happens? Don't force it.
- <span class="tt">T7</span> **No-dance test.** Knob off. Put the crank disc in the middle. Turn the shaft by its tab. Guess first: will the dancer move?
- <span class="tt">T8</span> Look at your page 5 guesses (9–12: lift sentence too). Was your guess right? What did you see that tells you? Say it or write it.

</div>

<div class="side-grid" style="grid-template-columns:1fr 1.15fr 1fr 0.95fr;gap:3mm;align-items:end" markdown="1">
<div markdown="1">

![T1 and T4: round cam, crank this way, from the disc side (disc and near plate not shown).](illustrations/try-it.svg){.tryfig}

</div>
<div markdown="1">

![T2 and T3: swapping a cam](illustrations/swap.svg){.tryfig}

</div>
<div markdown="1">

![T6: snail cam, crank backwards, gently (seen as in T1)](illustrations/try-back.svg){.tryfig}

</div>
<div markdown="1">

![T7: disc in the middle, knob off (near plate see-through)](illustrations/try-still.svg){.tryfig}

</div>
</div>

+++ page build

::: fix If it doesn't work
- **The snail cam jams:** you turned it backwards. Turn the way the arrows point. **The arrows disagree:** flip the cam over.
- **The follower sticks up:** one layer of paper; a grown-up trims the dancer clear of the bridge. Still stuck: the S follower. **Wobbles:** the L follower.
- **The disc turns but the dancer stops** (the cam slips on the shaft): a grown-up checks its square hole for a crack and reprints it.
- **The follower misses the cam:** slide the cam back to the line in the middle of the shaft.
- **Cam or disc won't go on or off:** don't force it; a grown-up prints the S shaft. **Loose:** tape, or the L shaft. **The knob won't go in:** turn the disc by its edge.
- **A bushing drops out:** push it back, wide rim outside. **Stiff:** S bushings; **rattles:** L. **A plate wobbles:** tape on its bottom. **The disc in the middle (Try it T7) jams:** take the knob off. **The knob falls out too easily:** one turn of tape round the peg.
- **9–12 readings change each time:** eye level with the bridge top; read twice. **No pencil:** the child says the numbers; you write them.
:::

## Logbook <span class="reader">ages 9–12</span>

<div class="nine-twelve" markdown="1">
<div class="side-grid" style="grid-template-columns:1.25fr 1fr" markdown="1">
<div markdown="1">

Start each cam with **1** under the plate's little tooth. Read the follower's number at the bridge top. Read all 8 numbers per cam; on the snail, also either side of the big drop. Plot dots and join them, as in the grey example. One colour per cam, or one pencil; write R, E or S on each line.

</div>
<div markdown="1">

![](illustrations/graph.svg)

</div>
</div>

<div class="keep" markdown="1">

| cam | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | lift = biggest − smallest | my lift guess (page 5) |
|---|---|---|---|---|---|---|---|---|---|---|
| round | | | | | | | | | | — |
| egg | | | | | | | | | | — |
| snail (drop: __ to __) | | | | | | | | | | |

</div>

**Claim · Evidence · Reasoning** (say it or write it). Mira's example: a big gear, with 3 times as many teeth, turns a small gear. *Claim:* the big gear turns slower. *Evidence:* 1 big turn = 3 small turns. *Reasoning:* it has 3 times the teeth. **Now yours.** Claim: what decides how high a cam lifts? What decides the shape of the dance? Evidence: each cam's biggest and smallest number, and its line's shape (wave, wait-then-hill, ramp-then-drop). Reasoning: the tip rests on ___, so each reading is about ___. Clue: why does the snail turn one way only?

<div class="write-lines"></div>
</div>

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<div class="half-title">Finished? Mark your map</div>


![](illustrations/mapmark.svg){.comic}

::: stamp Mark your map
<div class="side-grid" style="grid-template-columns:1fr 1.15fr;align-items:center" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Draw your best cam in circle **3** on your big map. Add an up-and-down arrow. 9–12: add three words about what you found. Colour Coil's trail to circle 4 (not ready yet? Do it later). No big map? See page 2.

**Show it to someone.** Ask them to guess which cam makes the dancer wait. Then crank it together.

</div>
<div markdown="1">

![](illustrations/stamp.svg)

</div>
</div>
:::

<div class="half-title">The science of cams</div>

::: why Why it works
<div class="side-grid" style="grid-template-columns:1.25fr 1fr;align-items:center" markdown="1">
<div markdown="1">

![](illustrations/why.svg){.small}

</div>
<div markdown="1">

<span class="reader">read aloud</span> The **cam** edge gets far from the **shaft**: it lifts the **follower**. Then the edge gets near: the follower drops by its own weight.

</div>
</div>
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too: your choice!** Which cam did YOU pick in T5b? Draw a new dancer. Which cam suits it? Pick, guess, crank. 9–12: on page 12, draw a cam for a dancer that waits at the TOP.

</div>
<div class="tbubble" markdown="1">

**Try this too: change one thing.** Turn the egg cam over: its arrow points the other way. The egg cam works both ways. The snail cam does not. Guess: a new dance, or the same? Crank gently.

</div>
</div>


+++ page life

<div class="half-title">Cams in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-sewing.svg)

**Sewing machine.** For a zigzag stitch, a cam pushes the needle side to side.

</div>
<div class="tile" markdown="1">

![](illustrations/life-engine.svg)

**Car engine.** Bumps on a turning shaft push the valves open. Springs close them.

</div>
<div class="tile" markdown="1">

![](illustrations/life-musicbox.svg)

**Music box.** Pins on a turning drum bend metal teeth, then let go: ping!

</div>
<div class="tile" markdown="1">

![](illustrations/life-toy.svg)

**Pecking toy.** Pull it along. A cam on its axle lifts a rod: the bird pecks.

</div>
</div>

<div class="half-title">Design your own cam!</div>

![](illustrations/activity.svg){.comic}

<p class="credit">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
