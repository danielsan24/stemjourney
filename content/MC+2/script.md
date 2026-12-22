---
exp_id: MC+2
title: "Turn It, Slide It"
stage: 2B script; 2C review and fixes (2026-12-22, stage 2C notes)
reading_scope: all-read-aloud (6–8 hears every caption, bubble and [6-8] line; [9-12] lines are read alone)
pages: 14   # booklet_format.py MC+2
panels: 20   # 12 before the instructions (p4-6, 4 each), 8 after (p11-12, 4 each)
source: experiments/MC+2/contract.json, spec.md, expected.md; content/MC+2/premise.md; 2C fixes follow cad/features.json, oracle.json and print_notes.md.
---

# MC+2 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `note:` are not counted. Instructions that a grown-up reads aloud are tagged `[adult]`, and the block heading says so. `{{oracle:…}}` and `{{cad:…}}` are filled from the CAD.

One word per idea (contract `glossary`): **bar**, **board**, **handle** (turns the small gear), **knob**, **pointer**, **triangle**, **small gear / big gear**, **hole 15 / hole 30**, **slide**. **Bolt** = the cupboard's own bar with teeth. **Cover** = the small plate on the cupboard door, round its knob.

Held in every picture before page 11: the bar is at 0, or its marks at the pointer are hidden; no gear is drawn in hole 15 as the choice to make; the small gear and the bar are never drawn meshed. Held in every cupboard panel: the children's fingers stay outside the cover; only Signora Ines reaches behind it; no tool is drawn. The plate behind the cover has two holes for the knob's rod, one near the bolt and one farther away, like holes 15 and 30: so each gear can reach the bolt. No picture before page 12 shows a gear in either hole; the inset of panel 2 shows only the gear and its rod.

Held in every picture of the board: its pointer is nearest the reader; at 0 the bar sticks out to the right; it slides to the left; the knob turns clockwise. In every scene where the knob turns, Signora Ines or a child holds the board flat at its back edge (by triangle 30), hands clear of the gear and the bar.

A joke that costs no words: Coil sets off from the plant pot in panel 5 and crosses the bench a little further in each picture. Coil arrives, last as always, in panel 20.

+++ page cover

## Page 1 — cover

Blocks:
- Line above the title: Side-quest from station 2 · The Hum Room · MC+2 Machines
- Title (big): **Turn It, Slide It**
- Cover picture: scene: the Hum Room. The old tool cupboard is shut, a round brass knob on its door. Teo peers at the knob through the Looker, hands behind his back. On the bench in front: the bar on its board, and the small gear lying beside it. Mira holds the Logbook, Pia the handle. Signora Ines stands behind them. Coil sleeps in the plant pot by the window. hidden: the pointer and the bar's marks are behind Mira's Logbook; the gear lies on the bench, in no hole.
- Explorer's Question (magnifier box; Teo reads it aloud through the Looker):

[6-8] How far does the bar slide when the gear turns once?

- Facts strip (adult helper):

[adult] Ages 6–8 and 9–12 · Difficulty 2 · 35 min (6–8) or 45 min (9–12) · Print about 1.8 h, about 40 g (slicer estimate) · From home: nothing · Uses the gears, pins and knob of the gear station (station 2) · Grown-up: start with the Grown-up check.

words: see Self-check 4.

budget: required: title, cover without a reading, Explorer's Question, facts strip. Optional: none. Fullness about 65 %.

+++ page bom adult

## Page 2 — What you need + Grown-up check (adult helper)

Blocks:
- **Who's who** strip: Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper.
- Part tiles (from `parts.json`): board ×1 · bar ×1 · handle ×1 · small gear ×1 · big gear ×1 · pin ×3 · knob ×1. Labels with lines, inside the tiles: board: pointer, guide holes, triangle; bar: slot, teeth; pin: flat side, tail tips; handle: key, point, knob hole; gears: arrow.

[adult] **Printed for this booklet:** board ×1, bar ×1, handle ×1. **Already made at the gear station:** small gear (15 teeth) ×1, big gear (30 teeth) ×1, pins ×3, knob ×1. No gears yet? Print these from `dist/print/MC-1/single_parts/`: gear15 ×1, gear30 ×1, crank (the knob) ×1, pin_M ×3 (about 18 g and about 0.7 h more, model estimate).
[adult] **Needed:** nothing from home; only a flat table with 40 cm clear from side to side.
[adult] **Nice to have:** a pencil (to write the Logbook; or say it aloud) · a ruler (9–12, to check the bar's marks) · tape (one turn round a loose knob peg) · journey map, A3 or 2 × A4 (the small dot MC+2) · coloured pencils or markers (map, page 14, marks of one-colour prints) · a yoghurt pot with cling film (keeps the parts).
[adult] **Sizes:** use the pins that fitted at the gear station. A gear or the bar feels stiff on its pin? S pin. A pin is loose in the board? L pin.

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13, except Try this too. Ages 6–8: skip page 9. Another day: Try this too and page 14. Pause? After step 6: leave the board as it is, out of reach. **Times:** print a day ahead, about 1.8 h, about 40 g (slicer estimate); test fit 5 min; set-up 2 min; session 35 min (6–8) or 45 min (9–12); clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/MC+2/`. Bed 220 mm or more: `bed_220mm/`, {{cad:plates_220}} plate. A1 mini: `bed_180mm/`. **Clear the prints:** peel off loose strings and any first-layer lip with your fingers, before the session.
[adult] **Test fit (5 min), right after printing,** so a reprint is done before session day. Turn the board so its pointer is nearest you. The two guide holes are the ones nearest the pointer. Lay the bar over them, numbers up, teeth towards 15 and 30. Push two pins through the bar's slot into the two guide holes, **the flat side of each pin's head towards the pointer** (the size letter then reads upright): each clicks, and one finger slides the bar from end to end. Slide the bar right, to 0. Put the small gear on the third pin, point its arrow at triangle 15 and push the pin into hole 15, any way round. Teeth on teeth? Do not push: turn the gear a tiny bit until it drops in, then push the pin. Set the handle's key in the arrow and the knob in the handle's small hole. Hold the board flat at its back edge and turn clockwise: one turn of the handle slides the bar smoothly.

note: S and L pins are MC-1 parts, so their file is in MC-1's pack, not in this one.

words: 0 story words (adult page).

budget: required: who's who, part tiles, needed, nice, sizes, Plan, print, print files, clear prints, test fit. Optional: one colour only (priority 1). Measured: see Self-check 5.

+++ page bom adult adult2

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Test fit, the big gear.** Slide the bar to 0. Lift off the handle and knob, squeeze the gear pin's tail tips under the board and pull it out. Test the same with the big gear in hole 30, its arrow at triangle 30 and the knob in its own small round hole: half a turn is enough. Never force the bar at its end. Stiff? Use S pins. Loose? Use L pins. Both are in the gear station's print pack, in `fit_variants.3mf`. **A new part is printed before the next session, never during it.** Then take everything apart: the child builds it.
[adult] **One colour only?** Go over the bar's numbers and marks, the gears' arrows and the board's numbers, triangles and pointer with a marker.
[adult] **Session day, set-up (2 min).** Put the board on a flat indoor table, its pointer nearest the child, with 40 cm clear from side to side: the bar slides out past both ends of the board. Lay out the parts. No cups or plants beside the board.
[adult] **Stay with the child for the whole session.** **You do:** print, test the fits, hold the board flat while the child pushes or pulls a pin and all the time the child turns the knob, pull out a stiff pin. **The child does:** guesses, builds, chooses the hole, turns the knob, reads the mark, says or writes what they see. **Hold the board** at its back edge, by triangle 30, clear of the gear and the bar: a light push on the knob can tip it. A child who cannot turn the knob tells you which way and when to stop, and you turn it.
[adult] **Pinch point:** a fingertip can be pinched where the gear meets the bar, between the bar's slot and a pin, and under the turning handle. The child turns by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it. Pushing a pin in? No hand under the hole.
[adult] **Test objects:** every part is 30 mm or longer. Nothing small goes on the bar: no coins, beads or marbles.
[adult] **Check before every session:** look over the bar's teeth and thin ends, both gears' teeth, the pins' split tips, the handle's key, the knob's peg and the board round its holes. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bar, a gear, a pin, the handle, the knob or the board cracks, or the bar jams hard: hands off, take the knob out, and put the part away, out of reach. A new part is printed before the next session, never during it. A new board takes about 31 g (model estimate).
[adult] **Younger children in the house (under 3):** bin a snapped tooth or any broken bit at once, and store the pins, the knob, the handle and the gears in a closed pot out of their reach. They stay away from the table while the loose pins and knob are out.
[adult] **In the story,** Signora Ines puts the gear into the old cupboard, and the children keep their fingers out. At home, nobody puts fingers or tools into a real lock, bolt or door. Page 14 shows a sliding gate: stand well back from a real one, because it can start by itself.
[adult] **What to expect (model estimates).** Small gear in hole 15, one turn: the bar slides about {{oracle:slide_small_1}} mm, a little past its mark 3. Reading 91 to 97 mm is fine. Outside that? Go back to 0 and turn once more, slowly, stopping with the handle's point right at its triangle. Small gear in hole 30: the bar stays still; that is the planned surprise. Big gear in hole 30, half a turn: about {{oracle:slide_big_half}} mm again. Big gear, a whole turn: the bar reaches its end at {{oracle:slide_stop}} mm, mark 4, after about two thirds of the turn.
[adult] **Clean-up (3 min):** lift off the handle and knob. Tip the board up, squeeze each pin's tail tips under the board and pull it out. Put the gears, pins and knob back with the gear station's parts, and the bar, board and handle with them, out of reach. Broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child build and turn; do not take over. At the guess, ask: "Why do you think so?" At step 6, do not say which hole works. Hole 15 first? Ask after step 14: "What would happen in hole 30?" Let them guess, then try it. When the bar stays still, let it surprise them, then ask the smallest question: "What does the gear touch?" The child explains first, before you read page 11. After the last try, ask: "Was your guess right? What did you see that changed your mind?" Link back: "Two gears that touch: which way did each one turn?" Next day, ask: "Where could a turning wheel slide something at home?"

words: 0 story words (adult page).

budget: required: every line (set-up, supervision and who does what, pinch point, part size, inspect + stop + bin, younger children, story hazards, what to expect, clean-up, Ask, don't tell). Optional: none. Measured: see Self-check 5.

+++ page comic

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The Hum Room. An old wooden tool cupboard, shut, with a round brass knob. Teo stands in front of it and rubs his tummy, looking hopeful. Pia points at the door. Signora Ines stands beside them, within arm's reach, one eyebrow up. Mira watches from the bench.
caption: "The cupboard won't open."
- Pia: "What's inside, Signora Ines?"
- Signora Ines: "What do you hope?"
- Teo: "Biscuits!"

### Panel 2
scene: Signora Ines has opened the small cover round the knob. Teo stands in front of it, the Looker in one hand; with the other he points at his own mouth, grinning. A round inset shows what he has just seen: a worn gear on the knob's rod, smooth all round.
caption: "The knob turns only once. Then it stops."
- Teo: "The gear lost its teeth. Like me!"

### Panel 3
scene: The same open cover, closer. Behind the cover runs the edge of the hidden bolt: a straight bar with teeth, going into the wall of the cupboard. The plate behind the cover has two holes for the rod, one near the bolt, one farther away; Signora Ines has lifted the rod out with its worn gear, so both holes are empty. Signora Ines points at it from outside. Mira draws it in her Logbook, with a row of four little snails under it.
caption: "A bolt must slide more than 2, less than 4 snail-lengths."
- Signora Ines: "Too far? It jams."

### Panel 4
scene: The bench. Pia holds up the two gears from the gear station, one in each hand: a small one and a big one, both with teeth. Teo and Mira look from one to the other. Signora Ines beside them, arms folded, smiling. Mira's Logbook shows the straight bar with teeth and two holes, one near it, one farther away. The caption sits in the Explorer's Question magnifier box.
- Pia: "Both gears fit! Which one?"
caption: "How far does the bar slide when the gear turns once?"

note: setups `cupboard`, `knob_once` and `bolt_window` are here. "Snail-length" is explained in panel 5, on the facing page; panel 3's row of snails carries it until then. The gears are the club's own printed ones, so the bolt's teeth and the bar's teeth are the same size and the test is a fair model. "Both gears fit" is true because the plate has two holes: the small gear needs 15 mm to the bolt, the big one 30 mm (features.json).

words: see Self-check 4.

budget: required: the shut cupboard and its broken gear, the knob turns once, the more-than-2-less-than-4 rule, the two gears, Explorer's Question. Optional: none. Fullness about 80 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The bench by the window. Mira holds a ruler beside Coil, who sits at the edge of the plant pot; the ruler reads 3 cm along the shell and body. Coil's antennae "…". Teo leans in with the Looker.
caption: "One snail-length is 3 cm: one Coil."
- Mira: "Hold still, Coil!"
- Teo: "Mira, Coil is holding still."

### Panel 6
scene: Signora Ines sets a tray on the bench: the board, the bar and the handle, each apart. Pia picks up the bar; the two gears lie beside the tray. The bar's marks are on the far side of Pia's hand. No machine is running in the picture.
caption: "Signora Ines printed a bar with teeth, like the bolt."
- Pia: "Bar, board, handle. And our gears!"

### Panel 7
scene: Mira turns two gears that touch, held flat on the bench, by the spokes of the big one, fingers off the teeth; one curved arrow on each, pointing opposite ways. Pia holds the straight bar beside them and looks puzzled. Bar and gears do not touch.
caption: "At the gear station, two gears that touch turned opposite ways."
- Pia: "But a gear and a bar?"

### Panel 8
scene: The bar lies on its board, held by two pins; no gear is on the board. Teo has pushed the bar with one finger and it has shot out past the board. Mira throws up her hands. Pia reaches for the bar to push it home. Signora Ines hides a smile. hidden: the pointer and the marks are behind Teo's sleeve.
fx: "Whoosh!"
- Mira: "Teo! We haven't guessed yet!"
- Teo: "Oops. Back to 0, Pia!"

note: the Arc 1 growth beat (Teo acts before anyone has guessed). He pushes the bar with a finger; no gear is on the board, so nobody learns which hole works or how far a turn goes. Recall sentence verbatim in panel 7. All five names are spoken or captioned by panel 8: Signora Ines (1), Mira and Coil (5), Teo and Pia (8).

words: see Self-check 4.

budget: required: snail-length, names of the parts, recall, Teo starts too soon and the bar goes back to 0. Optional: none. Fullness about 80 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Signora Ines sits on the edge of the bench, chin in her hand. Teo holds up a drawing: a very short arrow beside a tiny gear.
- Signora Ines: "What do you think will happen?"
- Teo: "My guess: a little bit."
- Teo: "The gear is so small."

### Panel 10
scene: Mira shows her Logbook page: a gear with a dotted circle 30 mm wide where its teeth meet, one arrow across it to the right and one arrow back to the left. Under it she has written 60 mm.
- Mira: "My guess: 60 mm."
- Mira: "The gear is about 30 mm wide."
- Mira: "Over and back makes 60."

### Panel 11
scene: Pia holds the long bar like a trombone, arms stretched as wide as they go. Teo ducks under it. hidden: the numbers on the bar face away.
- Pia: "My guess? What if it goes really far?"
- Pia: "The bar is so long!"

### Panel 12
scene: Teo turns to the reader and holds out the small gear on his open hand. Mira and Pia hold up their guesses behind him. Signora Ines at the bench. Coil has left the pot and is on the bench, antennae "!". The bar is at 0, no gear on the board.
caption: "Now you build it."
- Teo: "Your turn. Guess first!"

### Guess first! (box under panel 12; grown-up reads aloud to 6–8, 9–12 alone)
[adult] **Guess first!** The small gear turns once. How far will the bar slide? Point to the picture nearest your guess, or say it. **A:** a little. **B:** about one Coil. **C:** more than two Coils.
- Three choice pictures, the same size, each a plain straight arrow over a row of Coils and no bar, no pointer, no number: A an arrow shorter than half a Coil, B an arrow as long as one Coil, C an arrow longer than two Coils that goes on in three dots to the picture's edge. Each has an empty tick box.
[9-12] One turn of the small gear will slide the bar ___ mm, because ___.

note: reasons are surface features only (small gear, gear width, long bar). Arrow C goes on in dots to the edge, so it states no length.

words: see Self-check 4.

budget: required: three guesses with a surface reason, picture choice A, B, C, 9–12 number and reason. Optional: caption of panel 12 (priority 1). Fullness about 85 %.

+++ page build

## Page 7 — Build it (steps 1–6; grown-up reads aloud, the child builds)

[adult] A grown-up stays with you and holds the board flat while you push a pin. No hand under the hole. **Turn by the knob, slowly. Fingers stay off the teeth and out of the slot.** Keep the table clear on both sides: the bar slides out past the board. **Turn the board so its pointer is nearest you.** The two guide holes are the ones nearest the pointer.
- Parts strip: board ×1, bar ×1, pin ×3, small gear ×1.

### Steps (2 × 3 grid, pictures 56 × 44 mm)
[adult] **1.** Lay the bar over the two guide holes, numbers up, teeth towards 15 and 30.
[adult] **2.** Push a pin through the slot into a guide hole. Flat side towards you!
[adult] **3.** Push a second pin into the other guide hole, the same way round. Click!
[adult] **4.** Slide the bar to the right until it stops. The pointer shows 0.
[adult] **5.** Put the small gear on the third pin, up against the head.
[adult] **6.** Hold the gear over the board. Which hole will you choose: 15 or 30?

[adult] **A guide pin won't go in?** Turn it. Stop when its head's flat side faces you and the pointer. Its letter then reads the right way up. Push until you hear or feel the click.
[adult] **Hard to push?** A grown-up holds the board flat. You push with your thumb. No hand under the hole. Still stiff? A grown-up pushes the pin in. **Any step too hard?** A grown-up does it. You say where and which way.
[adult] **Which hole is which?** Each triangle points at its own hole. The number beside the triangle is the hole's number.
[adult] **Gear first, then the board!** The pin's head is wider than the gear's hole.
[adult] **Something cracks?** Stop: hands off. Tell your grown-up. The grown-up puts the part away, out of reach. A new part is printed before the next session, never during it.

note: pictures, all from the CAD: 1 the bar going down onto the board, slot over the two guide holes, not yet at 0 (steps 1 to 3 alike); 2 one pin above a guide hole, arrow down, the flat side of its head and the hole's flat side both towards the pointer, the size letter upright; 3 the second pin, the same way; 4 the bar against its stop, 0 at the pointer; 5 gear and pin alone, head up; 6 the gear over the board between both holes, a question mark at each hole, the same size and colour. Steps to check against `features.json` and `assembly_checks.json`: 1, 2, 3, 4, 5.

words: 0 story words.

budget: required: safety line, parts strip, steps 1–6, hard to push, gear first, Stop line. Optional: none. Measured: see Self-check 5.

+++ page build

## Page 8 — Try it (steps 7–14; grown-up reads aloud, the child does it)

[adult] A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.

### Steps (2 rows of 4, pictures 42 × 31 mm)
[adult] **7.** Point the gear's arrow at your number's triangle.
[adult] **8.** Push the pin into the hole this triangle points at. Click!
[adult] **9.** Set the handle on the gear, its key down in the arrow.
[adult] **10.** Drop the knob into the handle's small round hole.
[adult] **11.** Turn the knob once round, slowly, clockwise.
[adult] **12.** Did the bar move? Read the bar's mark at the pointer. Still? See Help below.
[adult] **13.** Turn back the other way until the pointer shows 0.
[adult] **14.** Do steps 11 and 12 again. Is it the same mark?

[adult] **One turn:** the handle's point comes back to its triangle. **Read the mark** from straight above: each number on the bar is one snail-length. **Hard to push or hard to turn?** A grown-up holds the board flat. You push with your thumb, or turn with two fingers. No hand under the hole. **Still hard?** A grown-up does that step. You say where, which way and when to stop.

### Help for steps 7 to 14 (`::: fix`)
[adult] **The bar stays still?** Look closely: what does the gear touch? Lift off the handle with its knob. A grown-up tips the board up and squeezes the pin's tail tips. You pull the pin out. Slide the bar to 0. Do steps 7 to 14 again with the other hole.
[adult] **The gear won't drop down?** Slide the bar to 0. Point the arrow at the triangle. **Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin. The big gear only fits hole 30.
[adult] **The knob turns only one way?** Good: the bar is at its end. Turn the other way.
[adult] **The handle lifts off?** Put its key back in the arrow. Press lightly on the knob as you turn.
[adult] **The knob falls out?** Put it back. Too loose? A grown-up wraps one turn of tape round its peg.
[adult] **Bar or gear stiff?** Ask a grown-up for the S pins. **A pin wobbles or lifts out?** Ask a grown-up for the L pins.
[adult] **Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.

note: the planned failure (small gear in hole 30) is the reader's own; steps 7 to 14 never say which hole works. The help row says "the other hole", never its number. Pictures: 7 from straight above, both triangles and the gear's whole arrow; 8 to 11 and 13 one real start pose as an example (the triangle in view, its number under a question mark), 8, 10, 11 and 13 seen from the side; 9 the arrow uncovered, the handle beside it with its key and a dashed line; 11 a curved arrow round the knob, the bar cropped away; 12 an eye at the pointer, the bar's marks there covered by a question mark, both ends of the bar out of the picture, which ends above the bar's teeth, so no gear hole is seen; 11 also the board held at its back edge by a grown-up's hand; 13 the pointer at 0. Steps to check against the CAD: 7, 8, 9, 10.

words: 0 story words.

budget: required: safety line, steps 7–14, hard to push or turn, help box (7 rows). Optional: none. Measured: see Self-check 5.

+++ page build

## Page 9 — Try it: small gear, big gear (9–12; steps 15–22)

[adult] A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.

### Predict first, then turn
[9-12] The bar has a number every 30 mm, a short mark every 5 mm. Read it at the pointer. Two short marks past 1 is 40 mm. Bar teeth are 6.28 mm apart.
[9-12] Row 1: write your guess from before you built. Guess rows 2 and 3 now, before you turn. Start each row at 0, point or arrow at its triangle. Turn clockwise.
[9-12] **When the bar stops, stop turning: never force it.**
- Table: columns gear | turns | my guess (mm) | I measured (mm). Rows: 1 small, back in hole 15 | 1 · 2 big, hole 30 | ½ · 3 big, hole 30 | 1 · 4 my choice: ___ | ___. All guess and measure cells are empty.
[adult] **Row 1:** one turn. Write the mark. **Then swap gears.** A grown-up tips the board up for step 16:

### Steps (2 rows of 4, pictures 42 × 25 mm)
[adult] **15.** Lift off the handle with its knob.
[adult] **16.** A grown-up squeezes the pin's tail tips. Pull it out.
[adult] **17.** Swap the small gear for the big gear, number up.
[adult] **18.** Slide the bar right until the pointer shows 0.
[adult] **19.** Point the big gear's arrow at triangle 30.
[adult] **20.** Push the pin into the hole triangle 30 points at. Click!
[adult] **21.** Drop the knob into the big gear's small round hole.
[adult] **22.** Turn half round, clockwise: the arrow points at the bar.

[9-12] **Row 2:** write step 22's mark. **Row 3:** back to 0. Turn one whole turn, or until the bar stops. Write the mark.
[9-12] **Row 4:** change one thing: the gear, the hole or the turns. The big gear only fits hole 30. The small gear needs the handle.
[adult] **Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin. **Hard to push?** A grown-up holds the board flat. No hand under the hole. Still stiff? A grown-up pushes the pin in.
[adult] **Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.

note: step 14 has already repeated the small gear's turn, so row 1 asks for one reading; three trials and the middle number are first taught in FL-1. Row 1 comes before the swap, because the small gear is still on the board; rows 2 and 3 need the big gear. Step 22's picture shows the arrow on the big gear pointing at the bar, with the bar's marks cropped. Number faces up on the big gear. The bar strip is not repeated. Steps to check against the CAD: 16, 17, 19, 20, 22.

words: see Self-check 4.

budget: required: safety line, how to read the bar, table with my choice, never force it, steps 15–22, Stop line. Optional: none. Measured: see Self-check 5.

+++ page build

## Page 10 — What did you see? + Logbook

### Compare (grown-up reads aloud to 6–8, 9–12 alone)
[adult] **My guess was:** A, B or C? Tick it again. What did the bar do?
- Tick strip: the pictures A, B and C again.
[adult] **One turn of the small gear:** look at your bar. Then draw the pointer on this one. Or show it with a finger. Each number is one snail-length.
- Empty bar strip: the bar's marks 0 to 4, no pointer.
[adult] **The cupboard.** Its bolt must slide more than 2, less than 4 snail-lengths. Would you put the small gear in? Say why.

### 9–12 Logbook
[9-12] **Mira's example.** Claim: two gears that touch turn opposite ways. Evidence: the big one turned left, the small one right. Reasoning: where they touch, both teeth go the same way.
[9-12] **Claim:** What did you see? How far does one turn of the small gear slide the bar? ___
[9-12] **Evidence:** small gear, 1 turn: ___ mm. Big gear, ½ turn: ___ mm; until it stops: ___ mm.
[9-12] **Reasoning:** Count the teeth: small gear ___, big gear ___. Teeth past the bar: small gear, 1 turn ___; big gear, half a turn ___.
[9-12] Compare small gear, 1 turn, with big gear, ½ turn. What do the teeth tell you? ___ Was my guess close? What changed my mind? ___

### If it doesn't work (`::: fix`)
[adult] **Every number is a real result.** Write what you see, even when it surprises you.
[adult] **Turning again?** A grown-up stays with you and holds the board flat at its back edge while you turn. **Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Keep the table clear on both sides: the bar slides out past the board.
[adult] **The mark is a bit different each time?** Start at 0. Stop with the handle's point, or the big gear's arrow, right at its triangle. Turn slowly.
[adult] **The bar stops before the big gear's turn is done?** Stop turning. Write the mark: a real result.
[adult] **The big gear won't drop down?** Slide the bar to 0. Point the arrow at triangle 30. Use hole 30. **Teeth on teeth? Do not push.** With two fingertips on top of the gear, turn it a tiny bit left and right until it drops in. Then push the pin.
[adult] **Bar or gear stiff?** Ask for the S pins. **A pin wobbles or lifts out?** Ask for the L pins.
[adult] **Something cracks, or the bar jams hard?** Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it.

[adult] **Stop here! Turn the page only after your last try.**

note: the Logbook prints prompts and empty lines only. The cupboard's rule is printed again, so nobody turns back.

words: see Self-check 4.

budget: required: guess again, draw the pointer, Logbook, help box, stop here. Optional: the cupboard question (priority 1). Measured: see Self-check 5.

+++ page comic

## Page 11 — comic part 2 (panels 13–16) + Why it works

### Panel 13
scene: The bench. The small gear sits in hole 30, the handle on it. Pia turns the knob slowly, round and round, her tongue between her teeth; three faint curved arrows show the turns. The bar has not moved: the pointer shows 0. Teo and Mira stare at the bar. Signora Ines holds the board flat at its back edge. Pia's fingers are only on the knob.
caption: "Pia picks hole 30. The bar stays still."
fx: "Swish…"
- Pia: "Slide, bar! Slide!"

### Panel 14
scene: Close-up through the Looker: the gap between the tips of the gear's teeth and the tips of the bar's teeth, about as wide as a finger. Teo waves at the bar with one hand, giggling. Pia has let go of the knob.
- Teo: "They don't touch!"
- Teo: "The gear is only waving!"

### Panel 15
scene: The small gear is in hole 15 now, its teeth between the bar's teeth. The handle's point is back on its triangle. The bar has slid out past the board; the pointer is a little past mark 3. Mira reads it, Teo's Looker on the teeth where they meet. Signora Ines holds the board flat at its back edge. A curved arrow on the gear, a straight arrow on the bar.
caption: "Hole 15, one turn."
- Mira: "About {{oracle:slide_small_1}} mm! Just past mark 3."
- Teo: "Each gear tooth pushes one bar tooth!"

### Panel 16
scene: two halves. Left: Mira's Logbook, open at her 60; she holds a rubber over it, ears pink, and Pia has laid a hand flat on the page. Right: the rubber lies on the bench; 60 and 94 stand side by side on the page, and Mira draws an arrow once round a gear, smiling. Coil halfway along the bench, antennae "!".
caption: "Mira wants to hide her 60."
- Pia: "Keep it! What did it teach you?"
- Mira: "Not over and back. All the way round!"

### Why it works (strip under panel 16; 9–12 alone)
- Contrast picture: left, teeth apart, bar still; right, teeth touching, bar with a straight arrow.
[9-12] Mira's 60 mm went over and back across the gear. Once round it, where the teeth meet, is about 94 mm.
[9-12] The big gear has 30 teeth. Half a turn sends 15 teeth past the bar: 94 mm again. A whole turn needs a longer bar.

note: the failure (13), the clue (14, Teo the noticer), the fix and the result (15), the kept wrong guess (16). π × 30 mm = 94.2 mm: "where the teeth meet" is the pitch circle, not the tips. The gap in panel 14 is 11.8 mm. The first words that say how it works are Teo's, after he has seen it.

words: see Self-check 4.

budget: required: hole 30 and the still bar, the clue, hole 15 and the answer, Mira keeps her 60, why it works. Optional: none. Fullness about 85 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: The bench. The big gear is in hole 30, the knob in it. The bar is at its end stop: the pointer shows 4, and the gear's arrow has not come back to its triangle. Pia's hand has let go of the knob, open in surprise. Mira points at the 4. Signora Ines holds the board flat at its back edge.
fx: "Clack!"
- Pia: "The big gear goes too far!"
- Mira: "At 4 the bolt jams!"

### Panel 18
scene: The cupboard. Signora Ines has put the small gear on the knob's rod, in the hole near the bolt, and closed the cover. She stands within arm's reach of the children. Teo turns the brass knob from outside, one curved arrow round it. The door swings open a hand's width; light falls out. Pia and Mira hold their breath. No fingers near the door's edge or the bolt.
caption: "The small gear goes into the cupboard. One turn…"
fx: "Click!"
- Mira: "More than 2. Less than 4!"

### Panel 19
scene: The open cupboard. On its shelf stands an old brass microscope stand with no lens. Teo turns the little knob on its side and the tube slides straight up; a round inset shows a small gear and a straight bar with teeth behind the knob. Pia and Mira lean in, delighted. Signora Ines holds a plate of biscuits behind her back, seen only by the reader.
caption: "An old microscope stand!"
- Teo: "No biscuits. But look! Gear and bar!"

### Panel 20
scene: Coil sits on top of the microscope tube, arrived at last, antennae "?". Teo turns the little knob to and fro; two short curved arrows on the knob, one each way; an up-and-down arrow beside Coil. The children share the biscuits. Signora Ines looks at the ceiling, very innocent.
caption: "Knob to and fro: Coil goes up and down."
- Pia: "Can turning only one way do that?"

note: story return: the small gear's slide (more than 2, less than 4) opens the door, and the big gear's result rules it out. The biscuits of panel 1 pay off in the pictures of 19 and 20. Next Pull: up and down from a knob that keeps turning one way (station 3).

words: see Self-check 4.

budget: required: the big gear goes too far, the small gear goes into the cupboard and the door opens, the microscope stand, Next Pull. Optional: none. Fullness about 75 %.

+++ page finish

## Page 13 — Well done + The science of the sliding bar + Try this too

### Well done! (grown-up reads aloud to 6–8, 9–12 alone)
- Picture (about 62 × 32 mm, right of the text): Pia points at the journey map. Above the circle of station 2 there is a small dot, labelled MC+2 (the map shows five dots there). Worked example, drawn large in a zoom circle: a tiny gear in the dot, a curly arrow over it, a straight arrow under it, pointing left like the bar's slide.
[6-8] Find the small dot MC+2 above station 2.
[6-8] Draw a tiny gear and an arrow. Or draw one arrow, or say it and a grown-up draws.
[9-12] 9–12: write your own number: "15 teeth = about ___ mm".
[6-8] **Show someone.** They guess first. Turn the knob once. A grown-up holds the board flat.

### The science of the sliding bar
- Two pictures side by side (27 mm high): left, the small gear and the bar, teeth touching, curved arrow on the gear, straight arrow on the bar; right, the bar before and after one turn, twice, with two arrows of the same length.
[6-8] Each **gear tooth** pushes one **bar tooth** along. The slot and pins keep the bar **straight**.
[6-8] Small gear touching? One turn from 0 always slides the bar equally far.
[9-12] Count the teeth that go past. Multiply by 6.28 mm:
[9-12] 15 × 6.28 mm is about 94 mm.

### Try this too (another day; never essential; grown-up reads aloud)
[adult] **Set up:** 40 cm clear from side to side. Pointer nearest you. Bar over the two guide holes nearest the pointer, numbers up, teeth towards 15 and 30. Two pins through the slot, flat sides towards you: click! Slide the bar right, to 0. Small gear on the third pin, arrow at triangle 15, pin into that hole. Teeth on teeth? Do not push: turn the gear a tiny bit until it drops in, then push the pin. Handle's key in the arrow, knob in the handle. Big gear: triangle and hole 30, no handle, knob in the gear. Turn clockwise. Changing gears: a grown-up tips the board up and squeezes the pin's tail tips. A grown-up stays with you **and holds the board flat at its back edge while you turn. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it.** Stiff pin? A grown-up pushes it in or pulls it out. No hand under the hole. Any step too hard? A grown-up does it; you say where, which way and when to stop.
[adult] **Check before every session:** look over the bar's teeth and thin ends, both gears' teeth, the pins' split tips, the handle's key, the knob's peg and the board round its holes. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bar, a gear, a pin, the handle, the knob or the board cracks, or the bar jams hard: hands off, take the knob out, and put the part away, out of reach. A new part is printed before the next session, never during it.
- Teo's bubble (6–8 choice):
[6-8] Pick 1, 2 or 3 on the bar. How much must you turn? Guess, then try!
- Mira's bubble (9–12 choice):
[9-12] Choose one thing to change, and name it. Change the gear, the hole or the turns. Keep the rest the same.
[9-12] Guess in mm first. Read the mark at the pointer. Was your guess close?

note: an Optional episode has a 12 mm dot, no circle and no trail, so no trail line is printed. The science sentences are verbatim from the contract; the sum stands on a line of its own. Marks 1, 2 and 3 need about 1/3, 2/3 and just under 1 turn (30, 60, 90 of 94.2 mm): all inside the bar's travel.

words: see Self-check 4.

budget: required: mark the small dot, show someone, the science, Try this too with its set-up, safety, check and Stop lines, two bubbles. Optional: 9–12 line on the map (priority 1). Measured: see Self-check 5.

+++ page last

## Page 14 — Turn and slide in everyday life + Finish the gate

### Turn and slide in everyday life (four tiles; grown-up reads aloud to 6–8, 9–12 alone)
[6-8] **A car**. The steering wheel turns a gear. The gear slides a bar that steers the front wheels.
[6-8] **A mountain train**. A gear under the train climbs a track with teeth.
[6-8] **A microscope**. You turn a knob. The tube moves up or down.
[6-8] **A greenhouse**. You turn a handle. Bars with teeth push the windows open.

### Finish the gate (activity F; grown-up reads aloud)
- Scene, line art: the courtyard gate, a wide sliding gate with a straight bar of teeth along its bottom edge. A gear sits under the bar, and Signora Ines turns it with a big handle. Teo and Pia wait well back, behind a painted line. Coil is on a flowerpot beside them. In the middle of the bar the teeth are missing: a plain dotted line, six teeth long.
[6-8] The gate stops at the gap. Why? Say it.
[6-8] Draw the missing teeth, the same distance apart. Or point, and a grown-up draws.
[9-12] 9–12: how many teeth are missing? Can you work it out before you draw?
[adult] A real sliding gate can start by itself: stand well back, and never touch its teeth.
- Answer key, small print, upside down in a corner: 6 teeth.

note: activity type F differs from MC-1's M. The tiles name no brand and show nothing to copy. The six missing teeth must be spaced like the drawn ones (stage 3 generates both from one pitch).

words: see Self-check 4.

budget: required: four tiles, activity F with its safety line, answer key. Optional: the 9–12 line (priority 1). Fullness about 80 %.

## Self-check
1. **Story need.** Page 12, panel 18: "The small gear goes into the cupboard. One turn…", then Mira: "More than 2. Less than 4!" The small gear is chosen because its slide lies between 2 and 4 snail-lengths. If one turn had given 1 (Teo) or 2 (Mira's 60 mm), the door would stay shut and this ending would not work.
2. **Answer leak before page 11.** Cover: pointer and marks behind the Logbook, gear in no hole. Panel 8: Teo pushes the bar by hand, no gear on the board, marks behind his sleeve. Panel 11: the bar's numbers face away. Panel 12: bar at 0. Guess pictures: plain arrows over Coils; C goes on in dots to the edge. Step 6: both holes drawn alike. Step 7: both triangles alike. Step 8: an example pose, its number under a question mark. Steps 11, 12, 22: marks at the pointer cropped or under a question mark. Page 10: empty bar strip. Hole 15 is first named to the child as a place for the small gear in the page 9 table, after the help row on page 8. Page 3 holds the numbers, for the grown-up only.
3. **Guesses.** Teo, panel 9, a little bit: answered in panel 15. Mira, panel 10, 60 mm: compared in panel 16, kept, explained in the page 11 strip. Pia, panel 11, really far: right for a surface reason (the long bar); the real cause is Teo's sentence in panel 15 and page 13. The reader's guess (page 6) is ticked again on page 10.
4. **Words** (`wordcount.py` after 2C, 6–8 / 9–12): p1 11/0 · p4 60/0 (at the cap) · p5 55/0 · p6 53/12 · p9 0/118 · p10 0/69 · p11 59/39 · p12 55/0 · p13 77/64 · p14 75/15. Adult: p2 421, p3 759 (WARN only; the fit is in mm). WORDCOUNT OK. Round 1 fixes: `reading_check.py` counts in story.md are the current ones.
5. **Budget** (`page_skeleton.py` after 2C; used mm of 267): p2 249.9 · p3 248.5 · p7 259.3 · p8 259.1 · p9 260.3 · p10 260.6 · p13 262.9. All fit with these picture sizes: p7 56 × 44, p8 42 × 31, p9 42 × 25, p13 map 62 × 32 and science 27 high. The 10 % target is missed on all seven (8 to 23 mm). Estimates: p1 65, p4 80, p5 80, p6 85, p11 85, p12 75, p14 80 %. Cut order: p10 cupboard question; p6 caption of panel 12; p14 9–12 line; p13 9–12 map line; p2 one colour only. No safety line is in this list.
6. **Judge tensions.** D-vs-E: pictures before page 11 show the action, never the reading. H-vs-R: one recall sentence (panel 7), no booklet named; the link-back prompt is on page 3. K-vs-N: numbers and tolerance only on page 3; the planned failure is the reader's own, and its help row asks "what does the gear touch?" first.
7. **No back and forth.** Page numbers printed: p2 "up to page 13", "page 14" (twice); p3 "Page 14", "page 11". All point forward. Steps 1–6: safety, hard to push and Stop line on page 7. Steps 7–14: safety, never force, help and Stop line on page 8. Steps 15–22: safety, never force, hard to push and Stop line on page 9; stiff, loose, one-way and tip-the-board rows in view on page 8. Page 10: the turning line stands in its help box. Page 10 prints the guess pictures, the cupboard's rule and its own number spaces. Try this too prints how to build it again, safety, check and Stop lines on page 13.
