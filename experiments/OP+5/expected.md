# OP+5: expected result (model estimate, not a bench test)

Written by `cad/op_plus_5.py` from `model.py` (4000 simulated homes for each line). Only a human with printed parts can confirm it.

**What the card tells the family to expect:** over the rim the balls are a smear; through the slits they stand still in a row and go up and down.

## Through the slits, eye 20, 30 and 40 cm away
| eye | drawings look this wide | sharp to | slit open | drawings side by side | look down by |
|---|---|---|---|---|---|
| 200 mm | 0.60 of the drawing | 4.0 mm | 17 % | 6 | 18 to 25° |
| 300 mm | 0.57 of the drawing | 3.9 mm | 17 % | 6 | 18 to 25° |
| 400 mm | 0.55 of the drawing | 3.9 mm | 17 % | 6 | 19 to 24° |

Over the rim the paper smears over 7.0, 18.5, 42.2 mm (5, 50, 95 % of homes); one box is 23 mm.

## Homes in which the balls clearly go up and down
| arrangement | works in | why not |
|---|---|---|
| this card: 12 slits of 4 mm, dark filament | 92 % | too slow or too short 4 %, cannot find the height 3 %, too grey 0 % |
| the same, but without finding the height first | 68 % | cannot find the height 27 %, too slow or too short 4 %, too grey 0 % |
| the same, one push and look | 70 % | too slow or too short 28 %, cannot find the height 2 %, too grey 0 % |
| a drum that rests on a collar round a skewer (prepared plan), kept going | 50 % | too slow or too short 48 %, cannot find the height 2 %, too grey 0 % |
| the same drum in any colour | 62 % | too grey 33 %, too slow or too short 3 %, cannot find the height 2 % |
| the same drum in white | 29 % | too grey 69 %, too slow or too short 2 %, cannot find the height 1 % |
| a light drum, its outside coloured black with a felt pen | 91 % | too slow or too short 4 %, too grey 3 %, cannot find the height 2 % |
| slits of 3 mm, any colour | 48 % | too grey 48 %, too slow or too short 2 %, cannot find the height 1 % |
| slits of 2 mm, dark | 86 % | too grey 6 %, too slow or too short 4 %, cannot find the height 2 % |
| slits of 7 mm, dark | 93 % | too slow or too short 5 %, cannot find the height 2 % |
| 6 slits and 6 pictures, dark | 58 % | too slow or too short 33 %, too grey 8 %, cannot find the height 2 % |
| check: lamp only outside the drum (light 0.15 to 0.3) | 73 % | too grey 22 %, too slow or too short 4 %, cannot find the height 2 % |
| check: very gentle pushes, 0.4 to 0.8 turns a second | 13 % | too slow or too short 86 %, cannot find the height 1 %, too grey 0 % |
| check: a rough pin (rubs 1.6 to 3 mm from the middle) | 78 % | too slow or too short 19 %, cannot find the height 2 %, too grey 0 % |
| check: a child who needs 9 to 12 pictures a second | 79 % | too slow or too short 18 %, cannot find the height 2 %, too grey 1 % |
| check: strip printed at 90 to 94 % | 92 % | too slow or too short 4 %, cannot find the height 3 %, too grey 0 % |

One push alone lasts 0.7, 3.8, 12.8 s (5, 50, 95 %) before the motion gets jumpy, so somebody keeps the drum going.

"Works" means: contrast above what a child needs, the pictures run for 70 % of one of three goes (six pushes each), the ball's whole travel is in view, the drawings creep less than 2.5 mm a picture.

## Assumptions (none measured)
| what | low | high | note |
|---|---|---|---|
| eye | 200.0 | 400.0 | mm, eye to the drum's near side: the card says 'about 30 cm' |
| push | 0.8 | 2.5 | turns a second right after a push: a finger that sweeps along the rim at 23 to 72 cm a second; assumed |
| gap | 0.7 | 1.8 | s from one push to the next while somebody keeps the drum going; assumed |
| mu | 0.15 | 0.45 | friction, plastic on plastic; assumed |
| r_rub | 0.4 | 1.6 | mm, how far from the middle the drum rubs: it hangs on the pin's small tip (about 0.3 to 1.1) and leans on its side (about 0.1 to 0.5); assumed |
| f_min | 5.0 | 9.0 | pictures a second from which a child sees one moving thing instead of a row of stills; assumed |
| f_max | 30.0 | 60.0 | pictures a second above which the pictures melt together; assumed |
| c_min | 0.08 | 0.2 | contrast a child needs to notice the drawing; assumed |
| light | 0.3 | 1.5 | light on the paper inside against light on the drum's outside; assumed |
| pupil | 2.5 | 5.0 | mm; assumed |
| head | 0.6 | 2.0 | degrees, how far a child's eyes stay off the best height after finding it with the drum still; assumed |
| scale | 0.95 | 1.02 | size of the home-made strip against the drawn one; assumed |
| paper | 0.7 | 0.85 | share of light that paper sends back; assumed |
| ink | 0.05 | 0.35 | the same for the coloured ball; assumed |
| outside | 0.04 | 0.15 | share of light a dark drum sends back; any filament: up to 0.8 |
