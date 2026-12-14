# Activity rotation for the last page (HUMAN_DIRECTIVES 12; owner: judge D)

The activity is on the booklet's **last page**: page 14 of a 14-page booklet, page 12 of the nine passed 12-page ones (`tools/booklet_format.py`). The assignments below are the same for both. The last page keeps its top ~60 % (**… in everyday life**, 4 tiles). The bottom ~40 % (about 182 × 95–118 mm) is no longer always "Colour me": it is **one activity tied to the adventure's idea**, from a rotation of seven types. Rules:
- **No two neighbours share a type.** Neighbours are consecutive Core adventures in the `design/JOURNEY.md` week order (note: weeks 26–28 run EM-1, DY-3, DY-4, and weeks 33–34 run BI-1, CH-2).
- **The scene varies.** It is a story scene, not the device alone, and it moves round the six places (Hum Room, lobby and stairwell, street, courtyard, kitchen, rooftop) instead of reusing the last booklet's.
- **Line art only, text ≥ 11 pt, answer key in small print** (11 pt, Mist, upside down in a corner) wherever there is one answer. All generators are in `tools/activities.py`; usage in `design/COMIC_HOWTO.md` §6.
- Every drawn character keeps its fixed traits; a spot-the-differences change never removes a fixed trait (Teo's Looker, Pia's hearing aid, Mira's glasses …): change props, positions and scenery only.
- A booklet agent may swap its type for another only if the neighbour rule still holds; update this table in the same change.

## Types and generators

| code | type | what the child does | generator |
|---|---|---|---|
| **J** | join the dots | numbered dots (20–40, start ringed) reveal a picture tied to the idea | `join_dots(out, symbol=… \| path=…, n=…)` |
| **M** | maze | one path from start to finish; themes `walls`, `gears` (follow the gear chain), `pipes` (walk inside the tube), `path_letters` (the right path spells a word) | `maze(out, cols, rows, seed, theme=…)` |
| **S** | spot the differences | two copies of a scene, N (3–7, usually 5) deliberate changes, tick circles | `spot_differences(out, scene, changes)` |
| **D** | design your own | draw your own part (cam, shape, top …) in a dotted frame, tick a prediction, then test and write or say what happened | `design_frame(out, starter=…, choices=…)` |
| **F** | finish the drawing | half a picture is given (a pattern half, a missing part, the next step); the child completes it | `ColourPage` (comic.py) + the missing half left as a dashed guide or empty grid; `design_frame(grid=True)` for the frame |
| **C** | find and count | a busy scene with small things hidden in it; a tally column "How many?" | `find_and_count(out, scene, [Item(…), …])` |
| **K** | colour a scene | a story scene (characters, place, the device in use) as line art to colour | `ColourPage` (comic.py), as before |

## The rotation (36 Core adventures, JOURNEY week order)

| wk | adventure | idea | type | the activity (tied to the idea) | scene |
|---|---|---|---|---|---|
| 1 | **MS-1** Guess-then-Weigh Balance | compare by counting equal units | **C** | Find and count the snail blocks, the marbles and the pencils hidden in the busy workshop; "How many?" boxes. | Hum Room shelves and bench, Mira with the Logbook, Coil on the pot |
| 2 | **MC-1** Gear Teeth Count | meshing gears pass the turn on | **M** | Follow the gear chain from the crank to the clock hands (`theme="gears"`); only meshing gears pass the turn. | lobby clock wall, Teo at the start with the crank |
| 3 | **MC-2** The Cam That Makes Things Dance | a cam's shape decides the up-and-down | **D** | Draw your own cam round the shaft; tick what the dancer will do (goes up / waits / drops); test it in your head or on paper and say it. | Signora Rosa's flat (the wind-up bird on the sill), Pia pointing at the frame |
| 4 | **MA-1** Rollers That Aren't Round | constant-width shapes roll flat | **J** | Join the dots to find the roller that is not round (a Reuleaux triangle) under a parcel (built by d12-4: Rosa is not in this booklet, so the box is a parcel from the delivery trolley; Teo points, Coil watches). | Spindle Street pavement, the delivery trolley |
| 5 | **MC-3** Pulleys: Can a Wheel Help? | a wheel changes the pull's direction | **S** | Spot the 5 differences between two pictures of the bucket being pulled up (rope side, bucket load, Coil, a flower pot, a window). | the building's courtyard balcony, Signora Rosa and Teo |
| 6 | MA-2 Spinning Patterns | gear ratio sets the points | **F** | Finish the spinning pattern: half the petals are drawn, draw the rest round the centre. | Hum Room table, the gear set |
| 7 | FL-1 A Tornado in a Bottle | swirling water drains as a vortex | **K** | Colour the kitchen scene: the tornado in the bottle and the plughole whirl. | kitchen sink (changed 2026-11-27: F round 4, no filled bath in a story scene) |
| 8 | FL-2 Float, Sink or Hover? | float, sink or hover depends on weight for size | **C** | Find and count: what floats, what sank, what hovers in the busy fountain (three tally rows). | courtyard fountain |
| 9 | FL-3 The Diving Squeeze | squeezing pushes the diver down | **J** | Join the dots to find the diver in the bottle. | kitchen sink, Teo's hands on the bottle |
| 10 | FL-4 Lift with Water | pushing water lifts a load | **M** | Follow the water pipe from the syringe to the lift (`theme="pipes"`). | stairwell landing, the heavy box |
| 11 | FL-5 Water Walks Uphill | a turning spiral lifts water | **F** | Finish the screw: draw the missing turns of the spiral up the tube. | garden water butt in the courtyard |
| 12 | MS-2 The Dripping Clock | a falling water level can count time fairly | **S** | Spot the 5 differences between two pictures of the water clock in the sink (the water level, the pointer on the scale, the hole number, the timer, a towel). Updated 2026-12-03 for the printed tank (run 5). | kitchen sink |
| 13 | OP-1 Upside-down Window | light in straight lines flips the picture | **K** | Colour the street scene and the upside-down copy of it on the paper screen. | Spindle Street from the lobby window |
| 14 | OP-2 Infinite Patterns | two mirrors make copies | **D** | Design your own pattern in one mirror wedge; predict how many copies you will see; check with the kaleidoscope. | stairwell window seat |
| 15 | AC-1 Straws that Sing | shorter tube, higher note | **C** | Find and count the short and the long straws in the busy band scene. | courtyard music afternoon |
| 16 | AC-2 Stretch a Note | tighter or shorter band, higher note | **S** | Spot the differences between two concerts (band stretched more, a band missing, Pia's position, a note sign …). | Hum Room bench |
| 17 | AC-3 The Dancing Pendulums | length sets the swing time | **J** | Join the dots to find the park swing and its arc. | park swings |
| 18 | OP-3 Rainbow Catcher | white light holds colours | **K** | Colour the stairwell scene where the rainbow falls on the wall (colours in order). | sunny stairwell |
| 19 | DY-1 Straw Rocket Range | launch angle sets the distance | **S** | Spot the differences between two launches (angle, landing flag, the tape mark …). | courtyard launch line |
| 20 | DY-2 The Longest Spin | weight far out spins longer | **D** | Design your own top (where would you put the weight?); predict longer or shorter; test. | Hum Room floor |
| 26 | EM-1 The Invisible Pull Maze | a magnet pulls through card | **M** | Steer the paper-clip boat through the maze from below (`theme="walls"`, a clip at the start, the harbour at the end). | kitchen table, the maze box |
| 27 | DY-3 Rubber-band Racer | stored winds become distance | **J** | Join the dots to find the racer at the finish line. | courtyard race track |
| 28 | DY-4 The Stubborn Spinner | a lopsided shape turns back | **C** | Find and count the spinners turning left and those turning right (arrows) in the playground. | courtyard on a windy day |
| 29 | DY-5 The Courtyard Glider | the balance point decides glide or dive | **D** | Design your own glider: draw where the nose weight goes, predict dive / glide / swoop, then say it. | courtyard, Mira and Teo |
| 32 | CH-1 Cabbage Colour Detective | the colour tells sour from not sour | **K** | Colour the kitchen scene with the cabbage colour key (sour pink, soapy green). | kitchen counter |
| 33 | BI-1 A Drop that Magnifies | a drop bends light and magnifies | **C** | Find and count the tiny things (ants, seeds, letters) that only show close up. | kitchen windowsill plants |
| 34 | CH-2 Hidden Colours in Ink | inks hold several colours | **F** | Finish the paper strips: draw the colour bands each pen would make. | kitchen table, filter paper |
| 35 | BI-2 Window on a Seed | a seed grows root first, then shoot | **S** | Spot the differences between day 2 and day 6 of the bean (root, shoot, leaf, water level, Coil). | kitchen windowsill jar |
| 36 | BI-3 Yeast Breathes | yeast makes gas from sugar | **J** | Join the dots to find the risen loaf Signora Rosa baked (the episode has no balloon: film lids and tubes; fix-r7b-BI-3-r2). | kitchen, the warm corner |
| 37 | BI-4 Listen to Your Heart | a tube carries the heartbeat sound | **M** | Follow the tube from the funnel to the ear (`theme="pipes"`). | park after running |
| 40 | EM-2 Which Way is North? | a magnetised clip points north | **F** | Finish the compass rose: write E, S, W and draw the needle pointing north. | rooftop |
| 41 | PL-1 Draw the Shake | a hanging pen records a shake | **D** | Design your own shake: draw the line the pen will make for a small and a big shake; test. | Hum Room table |
| 42 | LO-1 The Secret Wheel | two wheels hide a message | **M** | The right path spells the secret word (`path_letters=`). | lobby post boxes |
| 43 | MA-3 Where Will the Lentils Fall? | many random falls make a pattern | **C** | Find and count the lentils in each bin; ring the fullest. | rooftop table |
| 44 | LO-2 Counting Without Fingers | 0/1 wheels count to 15 | **D** | Design your own number: colour the wheels that show 1 for 5, 9 and 12; predict, then check. | Hum Room bench |
| 45 | PL-2 Telling Time with the Sun | the shadow moves with the Sun | **S** | Spot the differences between the morning and the afternoon rooftop (shadow length and side, the Sun, Coil, a pot). | rooftop sundial |

Buffer weeks (7, 11, 15, 21–25, 30–31, 38–39, 46–52) have no booklet. Optional side-quests pick any type that differs from their branch station's.

**Counts:** C 6 · D 6 · S 6 · J 5 · M 5 · F 4 · K 4 (each type used 4–6 times; checked against the JOURNEY order). **Batch 1 (MS-1, MC-1, MC-2, MA-1, MC-3): C, M, D, J, S** — five different types, five different places.

**Neighbour check** (week order): C M D J S F K C J M F S K D C S J K S D M J C D K C F S J M F D M C D S — no two adjacent letters are equal.
