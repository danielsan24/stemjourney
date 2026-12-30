---
exp_id: OP+4
code: OP+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Big Is the Pinhole Picture?"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 25, 9-12: 40}
print_hours: 2.3
filament_grams: 61
source_candidates: [CAND-462]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+4 — How Big Is the Pinhole Picture?

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. Concept
Light goes in straight lines through a small hole. The lines from the two ends of a glowing arrow cross at the hole and land on the paper behind it. When the arrow is farther away they come in closer together, and the picture is shorter: twice as far, half as long.

- **Question:** The arrow goes twice as far away. How long is its picture now?
- **One thing changes:** how far the arrow is from the hole.
- **Answer:** half as long. About 6 light stripes at 20 cm, about 3 at 40 cm, about 2 at 60 cm.
- **Not the same as station 13:** there the hole changes. Here the hole and the paper stay as they are.

## 2. How it works, and the numbers
A phone with a white screen lies on its long side in the **phone stand**. In front of it stands the dark **arrow plate**: its 9 cm arrow is all that glows. The camera of station 13, with lid 1, lies in the **cradle** at the table edge, its hole as high as the arrow. Inside, on the paper, lies the **stripe plate**: dark bars 5 mm from one to the next. In a dark room the child kneels at the table edge, eye about 20 cm behind the camera (30 cm from the paper), and counts how many light stripes the picture covers.

| arrow away (cm) | picture (mm) | stripes, straight lines only | nearest half | cm × stripes |
|---|---|---|---|---|
| 20 | 29.2 | 5.8 | 6 | 120 |
| 30 (9–12) | 19.5 | 3.9 | 4 | 120 |
| 40 | 14.6 | 2.9 | 3 | 120 |
| 60 | 9.8 | 1.9 | 2 | 120 |

Picture = 90 mm × 65 mm ÷ distance. Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**. Every assumption (phone, paper, printed hole, dark room, eye, where the arrow stands, a child's counting) is varied at once over 6000 simulated homes. "Works" means: the picture is seen at all three distances, the stripes can be told apart, the whole picture fits, and the counts at 20 and 40 cm say "half" and not "a little shorter".

| arrangement | works |
|---|---|
| **this card:** 90 mm arrow, dark room, card shield, eye 30 cm from the paper | 93.1 % |
| the same with a lamp on in the corridor | 9.6 % |
| the same without the shield | 0 % |
| eye pressed to the viewer's rim, as at station 13 | 51.1 % |
| 120 mm arrow (the triage's size) | 74.4 % |
| 60 mm arrow (the prepared spec) | 75.5 % |

- **Counts in 9 of 10 homes:** 5.5 to 6.5 at 20 cm, 2.5 to 4 at 40 cm, 1.5 to 3 at 60 cm. All three within one stripe of 6, 3 and 2 in 81.9 %.
- **20 against 40 cm** is 5.1 times the counting noise: clear. **40 against 60 cm** is 1.7 times: marginal. So the answer rests on 20 and 40 cm, and 60 cm only goes on in the same direction (shorter each time in 89.1 % of homes).
- **The picture is dim:** about 0.04 cd/m², like white paper in moonlight. Hence the dark room, two minutes of waiting and the shield, which keeps the arrow's own light out of the child's eyes.
- **Why not eye to the rim:** the paper is then under 8 cm from the eye. Too close to focus on stripes in the dark.
- **Why 90 mm:** a 120 mm arrow gives a 39 mm picture at 20 cm on 46 mm of visible paper; in one home in four an end is cut off.

**The grown-up tries once, the evening before:** a pale arrow, about 6 stripes long, after two minutes in the dark. No picture: a darker room.

## 3. Ages
- **6–8:** put the camera together, count at 20 cm, guess, count at 40 and 60 cm. The grown-up reads aloud and writes the numbers down.
- **9–12:** the same, then say in advance what 30 cm will give, count, and multiply cm by stripes in every row.

## 4. Reuse, checked against the CAD
From station 13 (OP-1): tube, viewer, lid 1. `cad/op_plus_4.py` imports `experiments/OP-1/cad/op_1.py` and poses the real parts.

| what | real value | where in `op_1.py` |
|---|---|---|
| tube | 50 × 50 × 63.8 mm | `TUBE_OUT` line 39, `TUBE_L` line 42 |
| hole of lid 1 | 2.5 mm | `HOLE_1` line 63 |
| hole to paper | 65.0 mm, cannot be changed | `S_SCREEN()` line 112 |
| paper that can be seen | 46 mm | `VIEW_IN` line 81 |
| inside of the viewer's sleeve, between its ribs | 50.65 − 0.70 = 49.95 mm | `sleeve_in()` line 108, `RIB_H` line 54 |

The prepared spec's sliding tube, 2 mm hole plate, 100 mm mark, snap frame and hood do not exist. A family without the camera prints `tube`, `viewer` and `lid_1` of station 13: about 57 g more (model estimate).

## 5. Steps
Before the session the grown-up has taped the line and the cradle down, drawn the marks at 20, 40 and 60 cm, cut the shield, and tried it once. Steps 1 to 8 are also the try-out.

1. **Child:** pull the viewer off. Stand the tube on lid 1, the paper on top (a new square, 8 × 8 cm).
2. **Child:** lay the stripe plate on the middle of the paper.
3. **Child:** push the viewer over it all until it stops.
4. **Child:** lay the camera in the cradle, lid 1 towards the marks, the long bars upright.
5. **Grown-up:** hang the shield over the tube, between lid 1 and the cradle, and tape its two legs to the cradle.
6. **Grown-up:** phone and arrow plate in the phone stand, front edge on the 20 cm mark, notch on the middle of the tape.
7. Kneel or sit at the table edge (a low seat or a wheelchair, in place before the lamp goes off), eye level with the camera and about 20 cm behind it. The grown-up puts the lamp off. Wait two minutes or more. Which way does the arrow in the picture point?
8. Count the light stripes. Two part stripes, one at each end, make one.
   **Guess:** now the arrow goes twice as far away, from 20 to 40 cm. How long is its picture: just as long, a little shorter, or only half as long? The page is read before the lamp goes off; in the dark the grown-up asks the guess aloud.
9. The grown-up slides the stand to 40 cm. Count. Then the same at 60 cm.

**9–12: go further.** What will you count at 30 cm? Say it first, then try: about 4. Multiply cm by stripes in every column: about 120 each time. One stripe more or less changes that a lot far away: at 60 cm, 1.5 to 3 stripes give 90 to 180.

**It comes apart again:** two bits of tape off the shield, shield up, camera up out of the cradle, viewer off, stripe plate out.
**Hands:** the child's hands are free while looking. The grown-up slides the stand by its base with both hands.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| no picture at all | room not dark enough, eyes not used to the dark, screen off, stand far off the line | darker room, two more minutes; check the screen and the notch |
| the paper is grey all over | light from behind the child, or no shield | door and curtains closed, shield up |
| one end of the picture is missing | the eye is not straight behind the camera, or the arrow stands too far to one side | eye straight behind the camera; then slide the stand a little left or right |
| the viewer stops too early | it sits on the edge of the stripe plate | lift it off, plate back in the middle, push again |
| the long bars lie on their side | camera laid in on another side | lift it out, turn it, lay it in again |
| the stripes look blurred | eye too close | back to about 20 cm behind the camera |
| a big blob, no arrow | lid 2, the big hole | lid 1 |
| one stripe more or less than ours | fuzzy edges | fine; look at the change; not about half: count again at 20 and at 40 cm |
| the phone slides or stands too straight | thick case, or its foot is not behind the lips | lay it in again; case off |

## 7. Time
- **Printing:** about 2.3 h, about 61 g (slicer estimate: 61.4 g, 2.28 h; `release/slicer.json`; sliced, not printed). One plate on a 220 mm bed, two on a 180 mm bed.
- **Grown-up before:** about 20 min, with the try-out. **Session:** about 25 min (6–8), 40 min (9–12), with two minutes in the dark. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| arrow plate ×1 | 168 × 80 × 1.2 | dark plate, a 90 mm arrow cut through it; the same whichever way round |
| phone stand ×1 | 120 × 76 × 47.4 | holds phone and arrow plate, leaning back 6 to 14.5 degrees |
| cradle ×1 | 78.8 × 100 × 32.5 | holds the camera level; its front edge is the zero of the tape line |
| stripe plate ×1 | 49.4 × 49.4 × 1.2 | 9 upright bars, 5 mm from one to the next |

**Needed, from home:** a phone, 6.4 to 8 cm wide, 13 to 16.8 cm long, at most 1.4 cm thick with its case; one sheet of thin white printer paper (a square of 8 × 8 cm is cut from it); stiff thin card, 20 × 15 cm, such as a cereal box; a ruler; sticky tape that a pen can write on, about 100 cm in all; a dark pen; scissors (grown-up only). A table at least 80 cm long.
**Nice to have:** a pencil and paper to write the numbers down.
**Bought:** nothing.

Print tier: light (under 72 g and 3.6 h), so no shrink pass. A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Dark room, trips:** the lamp goes off only when everything is set up and the floor is clear. In the dark only the grown-up walks about, to the phone stand and back to the lamp switch. The phone is unplugged from its charger. If the child does not like the dark, the lamp goes on.
- **Eyes:** the light is a phone screen, never the torch, and the shield hides it from the child. Never point the camera at the sun, never look at the sun. No eye is pressed against the viewer: the eye is 20 cm behind it.
- **Table edge:** the child kneels down slowly, once with the lamp on.
- **Phone:** stands 8 cm high on the table, with feet in front so that it does not tip forward. The grown-up slides the stand by its base.
- **Scissors:** grown-up only, the day before: a slot in card, one paper square and the four short pieces of tape for the shield (two for the try-out, two for the day).
- **Small parts:** the smallest printed part is the stripe plate, 49 mm. Its thin bars are looked at before every session; they lie inside the viewer in use. Broken bits go in the bin, out of reach of children under 3.
- No string, water, magnets, batteries of our own, heat, pressure, glass, lasers or launched parts.

## 10. Science
- Picture length ÷ arrow length = 65 mm ÷ distance, both lengths measured from the hole. So distance × picture length stays the same.
- The picture is turned by half a turn: left and right change places, and so do top and bottom. The arrow is the same above and below, so the child sees it point the other way.
- Nothing is brought into focus. The spot from one point of the arrow is about 3.2 mm wide at 20 cm and 2.7 mm at 60 cm: about as fuzzy near as far. The fuzzy ends make every picture look a little too long.
- The picture does not get much dimmer with distance: less light comes through the hole, but it lands on a smaller patch.
- NGSS: carrying out investigations, using mathematics (proportion). Indicazioni Nazionali: la luce, proporzionalità.

## 11. Licence provenance
CAND-462: TeachEngineering "pinhole camera" activity (© 2007 Regents of the University of Colorado), https://www.teachengineering.org/activities/cub_soundandlight_lesson8_activity1; Home Science Tools article (©), https://learning-center.homesciencetools.com/article/how-to-make-a-pinhole-camera-science-project/. Neither licence is on the allowed list, so nothing is taken from them: no geometry, text, picture or number. The parts are original; the camera is the project's own. The values in the model are assumed.

## 12. Needs a human
No part has been printed. Not tried by anyone: how well a child sees the pale picture and counts the stripes, how dark a real room must be, how well the card shield works, phones with a big camera bump in the stand. The try-out the evening before is the check in each home.

## 13. Changes from the prepared spec
- **The camera is the real one** of station 13. The paper is 65 mm behind the hole, not 100, and the hole is 2.5 mm, not 2.
- **Lantern, card hood, masks, F mask, diffuser and torch are gone.** A dark plate in front of a white phone screen is the arrow.
- **The arrow lies on its side, 90 mm long.** The phone lies low and steady, and hole and arrow are only 4 cm above the table. The triage asked for 120 mm: too long for the visible paper at 20 cm.
- **A stripe plate instead of squared paper.** The thin pale lines of squared paper are hard to see through paper in the dark; dark bars are not. Nobody rules lines.
- **The camera stays, the arrow moves,** along a taped line. No knotted string.
- **Looking from 30 cm, not eye to the rim.** Grown-up and child can both focus.
- **New: a card shield** against the arrow's own light.
- **Three distances, 20, 40 and 60 cm;** 30 cm is the 9–12 extra. 80 cm is out: the picture is too short, and the table would have to be a metre long.
- **Print:** 39 g and 1.4 h planned, now 61 g and 2.3 h (slicer).
