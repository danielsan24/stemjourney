# Known gaps and limits

State of 2026-12-22. Each line names the file where you can check it. Keys such as `Q-027` are explained in
[docs/how-this-was-made.md](../docs/how-this-was-made.md).

## 1. Nothing is built or tested yet

- No adult has built any episode, and no family has tried one. "Passed" means passed by the review panel
  (section 6), not tested in a home.
- **Sliced, not printed** (2026-12-22, `tools/slice_check.py`, `release/slicer.json`): every ready plate of the 36 episodes
  opens and slices with the stock PLA profiles of the Bambu Lab A1, P2S and A1 mini (OrcaSlicer 2.5.4), and the 220 mm plates
  with the Prusa CORE One (PrusaSlicer 2.9.8). Two slicers agree on the grams within about 5 % at equal settings. The Creality K3 was not
  tried: Orca has no profile for it. Nothing has been printed in a recorded test.
- The booklets print the older volume-model figures. In grams they are about 6 % high over the year (1942 g against 1821 g sliced), in
  hours about 20 % low (61.5 h against 76.3 h). Worst: DY-1 1.63 h against 3.7 h, FL-3 0.75 against 1.6, DY-2 1.03 against
  2.1, FL-5 2.3 against 4.6, FL-4 1.96 against 3.5, MS-1 2.3 against 3.8. The site and the download show the slicer's figures.
- DY-1 and FL-5: the slicer suggests support for faces at exactly 45 degrees. The geometry does not need it; a print has to confirm.
- No model value has been bench-tested: friction values, noise figures and effect sizes are assumptions (`Q-005`).
  Each episode lists its bench checks under "Needs a human" in `experiments/<id>/cad/print_notes.md`.

## 2. Open notes per episode (journey order)

None of these is a safety finding; each was left open as non-blocking by the judges.

- **MS-1:** the en-US page 2 names the English map file, because the longer path does not fit (`Q-027`).
- **Print settings:** the `.3mf` files carry shapes only. The settings 15 episodes need are in the read-me of each print
  download since 0.2.1 (`print/settings.yaml`). CH-1 and CH-2 do not name theirs in the booklet.
- **DY-4 (all editions):** page 2 says 100 % infill and 0.12 mm layers "as the files are set". The files do not set them;
  the download's read-me says so. Wording for the next judged edition: "set by you in the slicer, so they weigh the same;
  deck down, belly up". It needs the full panel, so it waits for the corrections of the first real builds.
- **MC-1:** translators read "it does not snap" in two ways (`Q-016`).
- **MA-2, FL-1, FL-2** (and the five booklets before them): page 2 has no "children stay away from the running
  printer" line, which later booklets carry (`content/<id>/story.md`).
- **MS-2:** the pencil is listed under "Nice to have" although pages 9, 11 and 12 need it (`content/MS-2/story.md`).
- **AC-1:** the Luca symbols in `design/style/assets.svg` were drawn by hand; `design/style/build_assets.py` does not
  make them, so a rerun of that script would drop them.
- **EM-1:** `experiments/EM-1/cad/print_notes.md` still names a cork slice for capsule K, while
  `experiments/EM-1/spec.md` replaced it with a card pad.
- **FL-5:** `experiments/FL-5/spec.md` cites a source (`CAND-147`) that has no row in `research/url_ledger.csv`.
- **MA-3, LO-2:** after the English pass, one figure label in each (MA-3 page 7, LO-2 page 8) was moved so the Italian
  label fits. Positions only, no words; not judged again in English.
- **LO-1:** the coded note in a page-2 comic panel runs past the panel edge.
- **PL-2 (it-IT):** a figure label says "mezzodì" while the text says "mezzogiorno solare" (`locales/it/PL-2.yaml`).
- **DY-1 (en-US):** "round the former" on pages 2, 7 and 9 is left in British English (`locales/en-US/DY-1.yaml`).

- **The first four activity cards** (MC+2, MS+3, FL+3, AC+5; 2026-12-23) passed their seven AI judges and were sliced. Nobody
  has printed or tried one. What a first print must show:
  - **AC+5:** the other long tooth swings clearly within about 3 seconds. The model says 96 % of homes, but the string's
    stiffness and rubbing are assumed. This is the least certain effect of the four.
  - **MS+3:** two joined household rubber bands drop at least 25 mm under 160 g; the stiffness of real bands is assumed.
  - **FL+3:** the boats stay dry inside for 5 minutes, and the round one carries about 3 beetles more. The slower wall speed
    named for a leaking boat (50 mm/s) is a choice, not a tested value.
  - **MC+2:** the bar runs smoothly on MC-1's pins, and the handle's key fits the small gear's arrow.
- **Notes the judges left open on the cards** (none blocks; in the last round's verdicts): MC+2, the big gear half covers
  triangle 30 in two pictures; AC+5, page 2 should say that the arch is set up and taped before the grown-up's try, and
  one close-up shows its loop edge-on; MS+3, a family that has cut 40 cm
  from its 60 cm of string needs a new piece when the paper reaches into the pot (have 1 m ready), and it needs a syringe or
  another way to measure 40 ml; FL+3, the title is close to its source lesson's title.
- **Card AC+3** (2026-12-29) passed its seven AI judges in round 2 and was sliced; after its pictures were regenerated it
  passed again in round 3. The effect is a model estimate; a first build must show that at least 4 of 5 whispered words
  come through the straight string. Notes left open (none blocks; `judges/verdicts/AC+3/round-3/`): page 3 Set-up could
  also name the space behind each child; page 5 step 5 does not say what to do if list 3 also fails; page 5 has no
  scooting alternative beside steps 6 to 8, no one-handed option for the listener, and three help rows run into one
  paragraph; page 3 gives no role to a child who hears little; page 6 asks for new words although only two lists are
  spare, says a floppy string "has no pull" (almost none), draws the floors' bending enlarged without saying so, shows no
  rib in the thick-cup cutaway and draws the string about as wide as the knot; page 1 hides the round hole behind the cup
  wall; the thin cup's 0.8 mm floor stays a recorded wall exception; the first "Fits" row of
  `experiments/AC+3/cad/print_notes.md` should name "one more knot" for a loose slot.
- **Card MS+4** (2026-12-30) passed its seven AI judges in round 4, after its pictures were regenerated, and was
  sliced. The click and the rolling are model estimates; a first build must show that the wheel clicks once a turn and
  rolls without skidding, and that one turn is about 50 cm. Notes left open (none blocks;
  `judges/verdicts/MS+4/round-4/`): the gap between wheel and plain arm allows a light rub (about 5 mm would remove
  it; else soften "it does not touch" in `print_notes.md`); the CORE One+ and K3 plates are not sliced; the "Fits" row
  for the wheel on the pin should name `WHEEL_FREE`; page 1 and 2 preparation time leaves out the test fit; page 2
  gives no remedy for a tight pin and no option for a home with only polished tiles; page 4 puts "Click!" beside an
  arrow already straight down, draws one of the child's two hands and no break mark on the "more than 3" arrow; page 5
  steps 8 and 9 do not say to lift and turn the wheel to set the arrow down, and "Click!" is weak in greyscale; page 6
  does not say who takes the wheel out of the fork or lifts it after an early click, and "and a bit" nearly merges
  with the tape in greyscale; `spec.md` section 11 has a read date that matches no ledger row.
- **Card BI+3** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The animals' behaviour is a model
  estimate; a first build must show that most of six woodlice are in the damp room at the last count, and that the wall
  holds the paper flat so that none gets under it. Notes left open (none blocks; `judges/verdicts/BI+3/round-2/`):
  `research/url_ledger.csv` has no row for the cited weirdscience.eu page; the island in the base's letter A may not
  print; the second run does not say to refill the bowl and wet a new square, and page 1 does not say to take water
  outdoors; the totals assume three counts; the first help row is too firm about woodlice that sit still; the 8 mm bar
  sits under a woodlouse drawn about three times as long; a few pictures hide letters or lack woodlice; no line for a
  child who cannot crouch or kneel; Prusa and Creality profiles were not sliced; small wording and layout points in the
  other rows.
- **Card OP+1** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The dimming is a model estimate; a
  first build must show that a bought film makes the window clearly dimmer at 3 than at 12 on a real phone screen, and
  that taped-in film and real tape colours behave as described. Notes left open (none blocks;
  `judges/verdicts/OP+1/round-2/`): page 2 names no cure for a darkest place nearer 2 or 4, or for a tight dial; a clear
  lid with a raised rim may catch; page 6 gives 75 % and 25 % without saying they are for perfect films, and its "lid"
  pointer line can be read as the rim; step 7 shows no hands; the numbers on the small dials are about 2 mm high; the
  dial's 0.60 mm play is above the free-fit class (declared in `experiments/OP+1/cad/print_notes.md`); the price link in
  `topups.csv` has no row in `research/url_ledger.csv`; the OP+1 rows of `print/a1mini.md` still describe the dropped
  design with 41 mm discs; small wording and drawing points in the other rows.
- **Card LO+4** (2026-12-29) passed its seven AI judges in round 3, by closing check, and was sliced. The handling is a
  model estimate; a first build must show that every bead snaps onto its rod, stays on, slides and stays put, and that
  counted beads can be told from waiting ones. Notes left open (none blocks; `judges/verdicts/LO+4/round-3/`): there is
  no looser bead for a family without CAD tools; only the A1 mini plate was sliced; the first-layer lip in the groove and
  the sag of the 5.7 mm groove roof are open; page 5 does not repeat the crack or missing-bead stop line; page 2 has no
  line for beads that are tight everywhere; page 6 has no hint for taking 4 away from 6 in 58 + 67, can blur what counts
  as one swap, and its grown-up parts carry no reader tag; the "narrow place" label on page 4 touches the end bar;
  `research/url_ledger.csv` has no rows for the two cited Wikipedia pages; lines 527 and 528 of `print/a1mini.md` were
  reported for correction; how easily a six-year-old moves one bead is untested.
- **Card CH+1** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The effect is a model estimate; a first
  build must show that the pot stays down in the slow pull and comes up for a moment in the fast one, and that the 130 mm
  disc stays on the bed on its four ribs. Notes left open (none blocks; `judges/verdicts/CH+1/round-2/`): a brim, the
  remedy for a loose print, fills the channels and must be cleared; the Prusa and Creality profiles were not sliced, and
  the mesh-check files still say the A1 mini plate was not; page 2 does not say to read page 3 before the trial, and puts
  "slides off after a moment" under the model estimate; the pot's width condition is missing from page 1; page 5 does not
  say where to watch in the fast pull; page 6 has no line for a pot that still comes up with the thinner goo, and its
  grains change colour between the two halves; the Needed list is one long sentence; the fate of the yoghurt pot is not
  stated; `research/url_ledger.csv` has no rows for the two arXiv pages and the UCLA plan cited in the spec, and one
  paper's title is cut in `experiments/CH+1/model.py`; the CH+1 rows of `print/a1mini.md` still describe the dropped drop
  tower; small wording and drawing points in the other rows.
- **Card CH+5** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The drying and the crystal shapes are
  model estimates; a first build must show that the tray holds salt water for a week and that all three wells show their
  own shape in that time. Notes left open (none blocks; `judges/verdicts/CH+5/round-2/`): the syringe is not rinsed after
  the baking soda, and page 6 needs it clean; page 6 states damp as the one cause of late cubes and calls the salt's
  shape its own a little too firmly, and its "No needles in well E?" row does not say to wash hands; the water in the
  tilted pot on page 5 has a straight side edge; no easier way for the minute of stirring or the slow push; the drawing
  circles are small; two phrases on page 4 are idiomatic; no other base is named for a home without a wide flat plate;
  the CH+5 row of `print/a1mini.md` still lists the thread-holder bar; `research/url_ledger.csv` has no rows for the two
  cited fact pages; `experiments/CH+5/cad/print_notes.md` does not explain the 0.38 mm wall sample in the mesh check;
  small drawing and preview points in the other rows.
- **Card PL+2** (2026-12-30) passed its seven AI judges in round 1, with rows, and was sliced. The swaying is a model
  estimate; a first build must show that both plain towers sway alike and that the one with the paper cross sways
  clearly less. Open blocking rows of judge A (no fixer or closing check on file):
  `experiments/PL+2/cad/print_notes.md` does not give the cost of the thick-tower pair at 100 % infill (about 95 g and
  2.8 h by mesh volume, above the 90 g cap), does not record the 1.2 mm walls of `tower_thick` as a second deviation
  from the 1.6 mm wall rule, and its per-part table is at 20 % infill, so the rows do not add up to the total. Notes
  left open (none blocks; `judges/verdicts/PL+2/round-1/`): the print pack's read-me does not say to print the thick
  tower twice; no slice result is recorded for the P2S and A1 mini in `release/slicer.json`; the stop lists on pages 4
  to 6 omit a bent wall and loose base tape; the finger push on page 6 lacks the 30 cm face distance and does not say
  what one tap is; no recovery is given for a roof that swings too wide, and "open hand" can be read as the palm; page
  2 does not say to take the towers off after the trial or that more tape is needed, and "nothing smaller than 30 mm"
  is loose; no easier way for the taping in step 2 or the sliding; small writing lines on page 6; small wording and
  drawing points in the other rows; `experiments/PL+2/spec.md` gives no URL for CAND-101.
- **Card MC+3** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The turning and the holding are model
  estimates; a first build must show that one fingertip turns the disc, one tooth a turn, that twisting the wheel does
  not turn the screw, and that the wheel clicks on and holds. Notes left open (none blocks;
  `judges/verdicts/MC+3/round-2/`): the peeling help leaves out the wheel's hole and the post, and the E wheel does not
  cure a tight hole; page 2 does not say to tape the base near the child's edge of the table; pulling the wheel off can
  lift the taped base, with no line to hold it down; page 6 does not repeat the crack stop line, asks to write where
  saying would do, and "rubbing holds the wheel" could be put more exactly; the spare wheel is not named at clean-up;
  some thread facets lean more than 45 degrees; two 0.5 mm axial gaps are not named parameters; the E wheel's bore is
  no looser; the CORE One+ and K3 profiles were not sliced; small drawing points (the "post" leader, the dark triangle).
- **The other 58 prepared Optional episodes:** their specs were written before any CAD existed. The triage
  (`experiments/OPTIONAL_TRIAGE.md`) says which to build, simplify, merge or hold. Eleven of the 13 that were known to reuse
  Core parts name wrong sizes, so check the real CAD first (`experiments/CARD_A_BRIEF.md`).
- **Card DY+6** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The flight is a model estimate; a first
  build must show that the glider with the middle clip flies farthest with real card and a child's push. Notes left open
  (none blocks; `judges/verdicts/DY+6/round-2/`): the light clip's ball measures 1.54 mm against a 1.6 mm wall, and the
  plate file does not store the clips' 100 % infill; page 2 does not say which box to cut a new card from; page 6 has no
  help row for a glider that dives with every clip, says "about 1 m shorter" where the model gives 0.76 m for the heavy
  clip, and names no subject in "too far back" and "too far forward"; page 5 step 6 gives no sign that the push is hard
  enough, and step 9 does not tell the three balance lines apart or offer to swap roles; heavy books are only "Nice to
  have"; the post is not named in the under-3 line; page 1 does not point to the hall on page 3; small drawing points on
  pages 2, 5 and 6.
- **Card BI+2** (2026-12-29) passed its seven AI judges in round 3 and was sliced. The lungs' movement is a model
  estimate; a first build must show that at least one lung gets clearly wider when the sheet is pulled, five times in a
  row, that the nut turns, and that the cone closes the neck of the bottle. Notes left open (none blocks;
  `judges/verdicts/BI+2/round-3/`): no spare film square is cut for a sheet torn while peeling; page 4 does not say who
  holds the bottle at step 6, and a grown-up alone gets no way to steady it for the trial; page 5 step 9 has no
  "Tricky?" line; clear lungs may be hard to see without the pen; the under-3 and no-mouth lines and the old sheet's
  disposal could be repeated; "Air leaks in." and "Up: flat." could be worded more clearly; `NOTICE.md` does not name
  `experiments/BI+2/cad/bi_plus_2.py` in the BOSL2 row; the BI+2 rows of `print/a1mini.md` still describe the dropped
  design; the Prusa and Creality profiles were not sliced; small drawing and print-note points in the other rows.
- **Card CH+2** (2026-12-30) passed its seven AI judges again in round 3, after its pictures were regenerated, and was
  sliced (the slice is recorded in `release/slicer.json`). The sorting is a model estimate; a first build must show that
  the stack with the holes getting smaller downwards leaves one thing on each of its four levels in 50 slides, and that
  the 1 mm holes of sieve 1 come out open. Notes left open (none blocks; `judges/verdicts/CH+2/round-3/`): the Prusa and
  Creality profiles were not sliced; the print notes' only remedy for closed holes is to print again; page 2 gives no
  remedy for a tight foot or for chia seeds that pass sieve 1, and its count of levels filled differs from the count
  asked in step 9; page 5's "one level too low" row leaves out chia seeds; page 6 states the tower A result more firmly
  than page 2, its "Dry the lid" can be read as wiping the drops off, and its action paragraphs are unnumbered; page 1's
  "small" lentils have the least margin on the 3 mm sieve; page 3 does not say to bin the used paper towel or that a wet
  floor is slippery; the model treats a chia seed as a flat rectangle, so its figure for sieve 1 may be optimistic;
  small drawing points on pages 1, 3, 4 and 5.
- **Card OP+5** (2026-12-30) passed its seven AI judges again in round 3, after its pictures were regenerated, and was
  sliced. The effect is a model estimate; a first build must show that the drum keeps turning on its pin for about 3
  seconds after one brisk push without touching the base, and that the balls are clearly seen to go up and down through
  the slits. Notes left open (none blocks; `judges/verdicts/OP+5/round-3/`): the print notes let the Week 1 coupon alone
  point to the easy base and do not say that a wobbling drum that clears the base is fine; the Prusa and Creality
  profiles were not sliced; page 2 does not say how to clear the hole and its test-fit paragraph breaks across columns;
  page 3's under-3 line does not name the pen cap; the help under 'Tape or curl is tricky?' on page 4 does not fit step
  4; page 6 has no row for a drum pushed too slowly, no hint for an own strip that runs backwards and no pointer to help
  for a child who saw something else; the guess and answer pictures show no slits; the step 5 arrow can be read as
  putting something into the drum; no picture of the easy base's dent.
- **Card OP+4** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The picture's size and visibility are
  model estimates; a first build must show that in a dark room the arrow's picture is seen at 20, 40 and 60 cm, and that
  about half as many stripes are counted at 40 cm as at 20 cm. Notes left open (none blocks;
  `judges/verdicts/OP+4/round-2/`): no line says to smooth or replace the folded paper square after the try-out, to cover
  bright gaps beside a slot cut too wide, or what to do with a loose camera; the table-edge warning does not name the
  camera's rim; page 5 does not say that the child's seat or wheelchair stays when the floor is cleared, and gives no
  easier way to count for a child who sees poorly; page 6 can be read as saying the lines land nearer the hole, names
  light from behind as the only cause of grey paper, and draws the arrow upright without saying the view is from above;
  the 0.80 mm cradle play is above the free-fit class (declared in `experiments/OP+4/cad/print_notes.md`), the stripe
  plate's play in an L viewer is not given there, and `experiments/OP+4/cad/parts.json` lists the stand's 1.4 mm floor as
  its load-path wall; the OP+4 rows of `print/a1mini.md` still describe the dropped lantern design; the Prusa CORE One+
  and K3 profiles were not sliced; small drawing points on pages 1, 4 and 5.
- **Card PL+5** (2026-12-30) passed its seven AI judges in round 3, after its pictures were regenerated (the slice is
  recorded in `release/slicer.json`). The turning is a model estimate; a first build must show that the rotor turns on for
  at least 5 seconds after a gentle push, that the pointed backs go first in the wind, and that the open place gives
  clearly more turns than behind a wall. Notes left open (none blocks; `judges/verdicts/PL+5/round-3/`): in the step 3,
  5 and 7 pictures the arm or the grown-up can read as downwind, held forward or in the wind's way, no line says that
  nobody stands between the wind and the rotor, and the step 4 close-up line crosses the child; page 5 does not say to let
  the rotor stop first or point to the help on page 6; no line says that a child can sit or use a wheelchair; the indoor
  walk has no comparison count and page 1 does not mention it; small wording points on pages 3, 4 and 6; Prusa CORE
  One+ and Creality K3 profiles were not sliced.
- **Card EM+1** (2026-12-29) passed its seven AI judges in round 1 and was sliced. The floating clip is a model estimate; a
  first build must show that the clip lets go of the stand, floats and then falls with the chosen string, that paper, card
  and foil at 15 mm leave it up, and that the lines of the scale read well. Notes left open (none blocks;
  `judges/verdicts/EM+1/round-1/`): page 2 does not say what to do if the test fit fails, has the trial skip the step that
  tapes the stand down, and page 6 has no help for a clip that never falls (use sewing thread); page 6 states the reach and
  the pull without the word "estimate" and draws no string force; page 3 omits the base from the crack check and does not
  say to take the clip off the discarded string; steps 7 and 8 offer no help beside them for a child who needs it, and the
  reading line is faint in greyscale; the string tail, the tape flag, two labels, one callout end and the part chips on
  page 4 are drawing points; one fit's clearance is above the free class and two rows name no adjustment; the 19.9 mm
  bridge is 0.1 mm under its cap; the Prusa and Creality profiles were not sliced.
- **Card DY+5** (2026-12-29) passed its seven AI judges in round 2 and was sliced. The melting is a model estimate; a
  first build must show that after 30 minutes the bare pot gives clearly more water than the pot under the coat, that
  common yoghurt pots fit under the coat, and that they do not crack with 60 ml frozen in them. Notes left open (none
  blocks; `judges/verdicts/DY+5/round-2/`): page 3 has no check that both pots are frozen hard; page 6 gives no number
  for "hardly any water", marks the two amounts as estimates only in the box below the picture, and does not repeat the
  under-3 ice and sink lines for the towel race; on page 4 the reason beside the right guess does not explain it, and
  the leak row states a cracked pot as certain; page 5 step 9 points back to steps that say to do the bare pot first,
  step 6 does not name the syringe, the ml blanks are small for a young child, and the help line covers only pouring and
  pulling; the jug's material is not named; steps 5 and 9 show small drawing points; the Prusa CORE One+ and K3 profiles
  were not sliced.
- **Card EM+5** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The charging is a model estimate; a
  first build must show that the strip swings over in at least two of three lifts after a touch and hangs still without
  one, on a dry day and from one rubbing. Notes left open (none blocks; `judges/verdicts/EM+5/round-3/`): page 6's row for
  a strip that never swings over does not first ask about the touch and the finger taken away before the lift, and "go
  further" leaves the repeated cycle incomplete; page 5 step 6 draws only the lift; two labels on page 6 cover parts of
  the picture; page 2 lacks the cure for a plate that comes loose while printing and does not name the bottle cap for
  recycling; page 4 does not hand the hard rubbing to the grown-up; page 1's needs list is one run-on paragraph; the sign
  of the charge on the sheet is taken as usual, not shown by the test; the title is close to its source activity's title;
  `spec.md` section 3 words the no-touch figure wrongly; in the print notes, part hours and infill differ from the volume
  model; the Prusa and Creality profiles were not sliced.
- **Card MA+4** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The bridge is a model estimate; a first
  build must show that a child of 6 with one helper can weave it, that it carries the pot with 200 ml of water, and that
  without the middle cross stick the other sticks drop into a flat pile and do not catch on each other. Notes left open
  (none blocks; `judges/verdicts/MA+4/round-3/`): the ring marks on the cross stick reach about 56 degrees just above the
  bed, and the CORE One+ and K3 plates were not sliced; step 8 on page 5 does not say to empty the pot or keep it from
  small children; "It falls or slips?" on page 2 points to page 4 only, though the towel row is on page 5; no cure if the
  smaller bridge also falls; a ruler with a blank edge before 0 is not covered; "Why notches?" on page 6 simplifies what
  holds each long stick; `content/MA+4/premise.md` still has the old sliding-feet story (not printed on the card); the
  dark stick is named by tone only; "goes" in the question can be misread; small drawing and label points in the other
  rows.
- **Card AC+1** (2026-12-30) passed its seven AI judges again in round 3, after its pictures were regenerated. The wave
  is a model estimate; a first build must show that the strings jam in the slits and stay there, and that the middle bar
  swings twice with a clear pause, on the same side with the bottom free and on the other side with it held. Notes left
  open (none blocks; `judges/verdicts/AC+1/round-3/`): "Elbows against your sides" and "an arm's length from every face"
  pull two ways; the other way for a child who cannot stand needs a second adult and only lets the child watch; the
  "Tricky for your fingers?" line comes last among the help rows; page 6 names a too-fast turn but not a too-slow one;
  step 3 does not say who holds the two racks together; on page 3 the helper's shoe is close to the "keep clear" spot;
  small label and drawing points in steps 1, 4 and 6; the print notes' "no overhang" wording leaves out the 45 degree
  chamfers and the thinner wall they make, and the CORE One+ and K3 plates were not sliced.
- **Card MA+5** (2026-12-30) passed its seven AI judges again in round 4, after its pictures were regenerated, and was
  sliced. The ovals are a model estimate; a first build must show that a child gets the arm all the way round with the
  pencil upright and the holder flat, twice without the tape giving way, and that the second oval reads clearly lower at
  about the same width. Notes left open (none blocks; `judges/verdicts/MA+5/round-4/`): the pencil bore leaves 0.05 mm
  for an 8.5 mm pencil on a tight printer; the holder's foot holds the bed on a strip of only about 1.2 mm; the CORE
  One+ and K3 plates were not sliced; page 2 does not say to sharpen and try the coloured pencil; page 5 has no cure for
  a second line that falls on the first or is not about 4 cm lower, and does not repeat the help for tired hands; the
  help questions on page 4 run together in two paragraphs; on page 6 "2 cm less at the top and bottom" can be read as 2
  cm in all, the answer drawing's sizes lack "about", and the slider dots seem to point at the arm's edge; the letters
  and numbers in the step 7 picture are very small; the fonts point in `NOTICE.md` is still open.
- **Card DY+1** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The flight paths are a model estimate; a
  first build must show that a child's puffs are even enough for hole 60 to land clearly nearer the hole 30 target than
  hole 80 does, that real paper rockets come down soft from the steep holes, and that bendy straws sit well in all three
  holes. Notes left open (none blocks; `judges/verdicts/DY+1/round-2/`): a new rocket in the middle of a run should
  restart at hole 30; step 7 does not say to slide the rocket down to its nose; the brim cure for a wobbling former is
  only in the print notes; the webs of holes 60 and 80 end in a small spur, and the back mouth of hole 60 has a lip under
  1.6 mm; the print notes should say the straw must slide loosely through the coupon hole and that a 5 mm straw needs
  tape; the 3 m hall ceiling is below the 4.3 m highest modelled point; page 3 has no option for a child who cannot get
  down to the floor, and page 5 does not repeat the one for a child who cannot blow hard; small wording, layout and
  drawing points on pages 1, 5 and 6.
- **Card PL+1** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The effect is a model estimate; a
  first build must show that all 14 holes and the cap's hole come out open, and that in a dark room the ring of holes
  is one smudge with the bare torch and seven dots with the cap. Notes left open (none blocks;
  `judges/verdicts/PL+1/round-3/`): the torch time limit on page 3 is not repeated before the evening trial on page 2;
  page 2 does not say what to do if the cap's hole is ragged, if the bare phone still touches, or if the two looks do
  not differ; no line to hold the box while the phone is nudged in the dark; the star sizes on page 6 hold on the
  ceiling only, and its brightness line not for the paper-scrap way out; white paper is not offered to a child who
  cannot look up; one paragraph on page 5 is long; small drawing points on pages 5 and 6; the star holes have no
  first-layer chamfer and the cap's 0.8 mm lip has only a reprint as remedy; the spec does not say that no URL is
  recorded for CAND-046, and the docstring of `make_figs.py` does not name the source of the star positions; the PL+1
  rows of `print/a1mini.md` still describe the dropped design; the Prusa and Creality profiles were not sliced.
- **Card MA+3** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The soap films are a model estimate; a
  first build must show that films reach every pin and stay when the board is lifted flat, long enough to draw them, and
  that four pins give two forks joined by a bridge. Notes left open (none blocks; `judges/verdicts/MA+3/round-2/`): page 5
  repeats only one of page 4's failed-dip cures, and step 6 has no "Tricky?" line of its own; page 3's trial can pass a
  dip that misses a pin; page 2 names no cure for a frame that sits crooked in the test fit; the preparation and
  clean-up times are not beside the session time; the "Guess first" and "9–12" parts lack easier ways; page 4 does not
  name who scoops off the foam; page 6 does not name what the film's road is shorter than; the quoted 24 N to break a pin
  assumes a solid pin (about 18 N with walls only), and the print notes' 26 mm water depth is about 27 mm with cling
  film; small drawing points on pages 4 and 5.
- **Card EM+4** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The leaves' movement is a model
  estimate; a first build must show that the two foil leaves visibly push apart under the rubbed bottle on a dry day and
  hang still under the other, that one bend of a paper clip gives a hook that touches the foil and hangs straight, and
  that the lid lies flat with LOOK readable. Notes left open (none blocks; `judges/verdicts/EM+4/round-3/`): the two
  help rows that need 2 hours of drying do not say that the session ends there; page 3 does not say when to check the
  foil (after step 3); page 6's go-further "Why?" skips the leaves falling at the touch, as does section 1 of the spec;
  the "Hard to hold?" help stands under step 7, though it belongs to step 6; the print notes name a 220 mm plate that is
  not in `cad/out/`, do not mark the clip and pot sizes as assumed, and the Prusa and Creality profiles were not sliced;
  small drawing points on pages 4 and 5.
- **Card LO+5** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The logic is a model estimate; a first
  build must show that everything slides home when the tray is tipped, that the bar stops short of the window slide with
  one stick pushed slowly, and that both sticks pushed together turn the window to 1. Notes left open (none blocks;
  `judges/verdicts/LO+5/round-2/`): page 5 has no help entry for a bar that shows 1 with only one stick pushed, its
  between-0-and-1 advice does not fit that case, and its stuck-piece row does not say that the grown-up clears the strings
  and bins them; page 3's "Check first" does not say what to do with a crack or a broken-off bit; on page 4 the help with
  holding and pushing stands below steps 4-6 and gives no easier way to tip in step 5; page 2 does not suggest colouring
  the figures for a child with low vision; page 6 says "billions" of gates where the figure counts switches, says
  "noughts and ones", and its bar picture marks 14 mm but not 18 mm; the tray and moving parts print as nearly the same
  grey; the print notes leave out the fit coupon, the 0.60 mm tongue clearance and the name of the 180 mm plate file.
- **Card MS+2** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The water weighing is a model
  estimate; a first build must show that the can holds water, that the dripping stops at the same level each time, and
  that the spoons' number comes out clearly above the stone's. Notes left open (none blocks;
  `judges/verdicts/MS+2/round-2/`): the dish soap found necessary in the spout test is not repeated for the session; no
  help for spoons that hang crooked, or for a stone's number well over 3; the 4 g repeat limit is loose for the spoons'
  water; page 2 gives no remedy for poor grip on the plate; the Needed list is one long sentence; the CORE One+ and K3
  profiles were not sliced; `experiments/MS+2/cad/print_notes.md` names 15 % infill while the volume model assumes 20 %;
  the MS+2 rows of `print/a1mini.md` still describe the dropped design; `content/MS+2/premise.md` still says the snail
  blocks float; small wording and drawing points in the other rows.
- **Card MC+5** (2026-12-30) passed its seven AI judges in round 3, by closing check, and was sliced. The standing and
  tipping are model estimates; a first build must show that the middle string holds in the slits without slipping (at 10
  mm of slip the model tower does not stand), that the tower stands about level, and that it tips over when the string
  at the dot is slid out. Notes left open (none blocks; `judges/verdicts/MC+5/round-3/`): the MC+5 rows of
  `print/a1mini.md` still describe the prepared design with corner holes and tapered pins; page 1 "stands on four
  strings" can suggest that the strings carry the top from below; step 6 on page 4 does not say to keep the middle
  string tight while sliding it in; step 1 has no "Tricky?" line; the 9-12 help does not check for loose strings, nor
  that the marker touches nothing; page 2 does not point to the help on page 5 or get the tape ready before the scissors
  go away; one help bullet on page 5 lacks the hands-and-faces line; the dot is very small in the pictures of steps 7
  and 8; some pictures leave out the loose string ends; a head on page 3 is close to the arm tip; `NOTICE.md` says each
  spec gives a URL for its sources, but CAND-144 has none.
- **Card MA+2** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The drawing is a model estimate; a
  first build must show that the pen is back at its dot after two turns of the big gear and far from it after one, with
  both holes, that the foot of the pen stand does not smudge the line or catch on the paper's edge, and that the handle
  stays in its hole. Notes left open (none blocks; `judges/verdicts/MA+2/round-3/`): the print notes leave out the pen
  stand's 1.8 mm wall at the V, do not say that the 0.30 mm crank play lies between the location and free classes, and
  the Creality K3 profile was not sliced; page 3 does not list the board among the parts to look at, and "rubber band
  off, marker out first" reads as two firsts; the help row for a pen that passes its dot does not say it applies after
  the last turn, the row for gaps does not suggest a fresher marker, and step 11 names only one end of the short arm;
  the 12 cm estimate is not given for hole 2 (about 10 cm); step 8 does not say that the grown-up takes off a stiff
  cap; small drawing points on pages 4 and 5.
- **Card FL+2** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The claw's movement and squeeze are
  model estimates; a first build must show that the tube stays on both tips on a hard pull, that the slider glides on the
  rail, and that the jaws open, close and hold the paper ball while the claw is lifted. Notes left open (none blocks;
  `judges/verdicts/FL+2/round-2/`): the help rows do not name steps 2 to 7 or an oversize ball for jaws that open too
  little, or a dripping or slipping join; page 3 does not give the child the tube's end in "You do" or say where the ball
  goes at clean-up; page 5 does not repeat the line against putting the tube round a neck; the easier grip for a hard pull
  appears only on page 6; page 1's "Needed" list and page 5 step 7 are dense; in the pictures the grown-up's hand reaches
  the rear seat, page 3 shows the slider already on the rail, page 4 draws no hand on the tube, and step 8 shows two
  moments at once; the cradle's 0.70 mm play is above the free-fit class (declared in
  `experiments/FL+2/cad/print_notes.md`) and one parameter sets both rail clearances; the Prusa and Creality profiles
  were not sliced; the FL+2 rows of `print/a1mini.md` still describe the dropped gantry design.
- **Card MC+1** (2026-12-30) passed its seven AI judges in round 2 and was sliced. The holding of the bottle is a model
  estimate; a first build must show that the click arm springs back at every tooth, holds the hanging bottle and keeps
  its spring. Notes left open (none blocks; `judges/verdicts/MC+1/round-2/`): the looser and snugger winders carry no
  mark and look the same; `experiments/MC+1/cad/print_notes.md` omits the thin flange rim and places the two 1.6 mm
  bridges wrongly; page 1 gives no table height and no kind of tape; page 4 does not name a string caught under the
  winder, and its "grown-up reads" tag comes after the steps; page 6 leaves the stopping tooth to a picture label, states
  the sinking distance as fact, gives no reason for the most it can sink and does not say who steadies the ruler; small
  wording and drawing points in the other rows.
- **Card EM+2** (2026-12-30) passed its seven AI judges in round 3 and was sliced. The pull is a model estimate; a first
  build must show that the screw turns with two fingers, that tape holds its nut down under the magnet, and that a kitchen
  scale follows the change of a few grams from turn to turn. Notes left open (none blocks;
  `judges/verdicts/EM+2/round-3/`): Prusa and Creality profiles were not sliced, and two fits lie outside the free-fit
  class (reasons in `experiments/EM+2/cad/print_notes.md`); page 6 does not say how far apart three tries may be at turn
  0, its "Nut turns or lifts?" row does not say to take the wand away first, and it calls the field the "pull"; page 3
  does not say who takes the wand out; page 4 step 5b and page 5 step 8 lack their own easier way; page 5 does not say
  how to find the middle number; page 2 does not say which side of a wide scale to use; small wording and drawing points
  in the other rows.
- **Card DY+4** (2026-12-30) passed its seven AI judges in round 4, after its pictures were regenerated, and was sliced.
  The lifting is a model estimate; a first build must show that the slanted blades take the flag up to the drum before a
  count of 30 with a child's fanning, and that the flat and edge-on blades hardly lift the passenger. Notes left open
  (none blocks; `judges/verdicts/DY+4/round-4/`): the 4.4 mm bore lacks the bought-object allowance on a 4 mm skewer
  (reason in the print notes); the flat-slot corner wedges start in the air; the CORE One+ and K3 profiles were not
  sliced; page 2 gives no string and tape lengths for the trial and its 10 minutes is tight; page 2 does not send the card
  bits to the bin; page 3's role list omits sliding the wheel on and does not say that two tape strips are spare; page 5
  step 6 says where to fan only by picture and "Press the blades flat" can be misread; page 6 does not say what to write
  if two blades lift nothing; one optional layout point on page 5; small drawing points on pages 4 to 6.

## 3. Languages

- All six editions (English, en-US, it-IT, fr-FR, es-ES, de-DE) have all 36 Core episodes ([STATUS.md](../locales/STATUS.md)).
- The French editions passed before the brand rule was applied to them (AC-3, EM-1, FL-2, BI-3, EM-2) still use
  "scotcher" or "scotché", a word derived from a brand name. The judges scored it minor there; PL-1 fr was fixed. A
  cross-edition fix needs fresh verdicts and is left to the maintainer (`locales/fr/`).
- The catalog labels of CH-2, BI-2 and BI-4 are missing in the fr-FR, es-ES and de-DE editions; they are to be
  added per language (minor).
- Pinned comic in-art labels "midi solaire", "mediodía" and "Hochsonne" are only partly covered in PL-2 page 12.
- LO-1: the cipher art in the comic still shows English plaintext in the localized editions.
- Safety text of the four translations was compared with the English again on 2026-12-22, after DY-2 de-DE was found to
  have lost one set-up line (fixed in 0.2.1): the 360 passages that were flagged, much shorter or at least one sentence
  shorter. No other lost rule was found. AI readers did this; a clause lost inside a sentence could still be missed.
- MC-3 (it-IT): "porta bloccata" for "door wedged" can be read as "locked"; "bloccata con un cuneo" is clearer.
- No native speaker has read any translation aloud: `meta.read_aloud` is false in every language file.
- The alt text of pictures (the `<title>` of each figure) is still English in every localized edition, and so are
  the map's hover titles. Words drawn into the comic art stay English too (`Q-017`).
- Long translated part names do not fit the page-2 parts tray in older booklets (`Q-015`). The en-US page number is
  6 pt (`Q-026`).

## 4. Fonts

The rendered PDFs embed subsets of macOS system fonts (Avenir Next, Helvetica Neue, Arial, Menlo, Apple Symbols).
No font file is in the repository. A build on another system uses other fonts, so lines and pages can break
differently. Whether the embedded subsets may be published under those fonts' licences has not been settled
([NOTICE.md](../NOTICE.md#open-point-fonts), `Q-002`).

## 5. Tooling

From [CONTRIBUTING.md, Known limits](../CONTRIBUTING.md#known-limits):

- In the eight episodes with `story_src.md`, run `make story EP=<id>`, not `fill_story.py` itself: it first builds the
  print pack that a fresh checkout does not have.
- Running `make cad-check` without the episode's options, or regenerating figures in another folder, changes
  checked files and makes the gate ask for judges.
- One-letter figure labels are not translated: EM-2 shows W for west in the Italian, French and Spanish editions
  (`traces/LESSONS.md`, lesson 93).

## 6. Limits of the evidence

- The judges are AI models that follow the written rubrics in [judges/JUDGES.md](../judges/JUDGES.md) and
  [judges/JUDGES_L10N.md](../judges/JUDGES_L10N.md). No teacher, parent or child has judged a booklet.
- Most numbers in the rubrics (minutes, word counts, clearances, part sizes) are project parameters, not research
  results. The rubric says so itself: "almost every number here is a project parameter, and it is labelled as one"
  ([JUDGES.md](../judges/JUDGES.md), section on numbers).
