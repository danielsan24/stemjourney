# Topic codes (adopted 2026-11-26, HUMAN_DIRECTIVES 16; the only id since 2026-11-26, HUMAN_DIRECTIVES 17)

**What it is.** The id of every experiment, which also shows its topic at a glance: **`MC-2`** is the second Core adventure about machines; **`MC+2`** is the second Optional side-quest about machines. Since 2026-11-26 (HUMAN_DIRECTIVES 17) the code is the only id: it names the folders (`experiments/MC-2/`, `content/MC-2/`, `locales/it/MC-2.yaml`, `judges/verdicts/MC-2/`), the files (`dist/pdf-a4/MC-2.pdf`) and the CAD module (`mc_2.py`; lower case, `-` → `_`, `+` → `_plus_`). The old ids (`EXP-` and three digits) survive only in records written before that date; `design/ID_MAP.md` translates them. The station number 1–36 on the map stays the order of the year; the code does not replace it. Data: `design/topic_codes.yaml` (all 98, keyed by code; `was:` is the old id). Every tool reads order, tier, module name and validity of an id from `tools/ids.py`. Check: `tools/build_index.py` fails if an experiment is not in the file or has the wrong form. Status: **adopted 2026-11-26** (HUMAN_DIRECTIVES 16); shown in the spec front matter, `release/INDEX.md`, `README.md`, the journey map and the five built booklets' covers (English and it/fr/es/de).

## 1. The convention
- **Topic:** two capital letters (table below). **Core:** `<TOPIC>-<n>`, with n rising in journey order inside the topic (`FL-1` … `FL-5`). **Optional:** `<TOPIC>+<n>`, with n in the order of the Core station each side-quest branches from. Read aloud: "M C two" and "M C plus two"; the plus says "extra" in every language.
- **Topics start from the twelve matrix rows R01–R12, one topic per row, none merged.** Each pair of rows that a family might confuse was checked: machines (gears, pulleys, cams) and motion (things that fly, roll and spin) are different things to a child; so are shapes and chance (maths you can hold) and logic and codes (machines that count and decide). Only the **names** change, to words a family uses: "mechanics & simple machines" → *Machines*; "energy & motion" → *Motion and energy*; "maths & geometry made physical" → *Shapes and chance*; "logic & computation without electronics" → *Logic and codes*; "earth, weather & astronomy" → *Earth and sky*; "materials & kitchen chemistry" → *Kitchen chemistry and materials*; "biology & microscopy" → *Living things*; "electricity & magnetism without motors or cells" → *Magnets and static electricity*; "measurement & instruments" → *Measuring*; "fluids & hydraulics" → *Water and fluids*.

| code | topic (English name; translated in each edition) | reads as | Core | Optional |
|---|---|---|---|---|
| MC | Machines | meccanica · mécanique · mecánica · Mechanik | 3 | 5 |
| FL | Water and fluids | fluidi · fluides · fluidos · Fluide | 5 | 5 |
| OP | Light | ottica · optique · óptica · Optik | 3 | 5 |
| AC | Sound | acustica · acoustique · acústica · Akustik | 3 | 5 |
| EM | Magnets and static electricity | elettricità e magnetismo · électricité et magnétisme · … | 2 | 5 |
| DY | Motion and energy | dinamica · dynamique · dinámica · Dynamik | 5 | 7 |
| CH | Kitchen chemistry and materials | chimica · chimie · química · Chemie | 2 | 5 |
| BI | Living things | biologia · biologie · biología · Biologie | 4 | 5 |
| PL | Earth and sky | pianeta · planète · planeta · Planet | 2 | 5 |
| MA | Shapes and chance | matematica · mathématiques · matemáticas · Mathematik | 3 | 5 |
| MS | Measuring | misura · mesure · medida · Messen | 2 | 5 |
| LO | Logic and codes | logica · logique · lógica · Logik | 2 | 5 |

**Examples on real items:** `MS-1` *The Guess-then-Weigh Balance* (station 1); `MC-1` *Gear Teeth Count*; `MC-3` *Pulleys*; `FL-5` *Water Walks Uphill*; `MS-2` *The Dripping Clock*; `PL-2` *Telling Time with the Sun*; `MC+1` *The Click-Click Crane*; `LO+5` *Push-Stick Logic Gates*. Old ids: `design/ID_MAP.md`.

## 2. How the convention handles the hard cases
1. **An experiment that touches two topics** (MS-2, a water clock that is about measuring): one code only, from its matrix row (`MS-2`), so a code never changes when someone re-reads the science. The second topic is data, `also: [FL]` in the YAML, which an index or a map legend may show as a small second tag. Seven Core items carry an `also` today.
2. **A new experiment added later in the middle of a topic:** it takes the **next free number** in its topic (a new Core machine episode between `MC-1` and `MC-2` becomes `MC-4`), and that code is its id from the start. Codes are never renumbered: they are printed on booklets and in five languages, and a renumber would force re-rendering and re-judging. The journey order stays with the station number (`tools/ids.py` orders Core by station week, Optional by branch station, then by the number in the code); inside a topic, the codes rise in journey order for the original 36.
3. **An Optional experiment promoted to Core:** it gets the next free Core code in its topic (`MC+3` → `MC-4`). Because the code is the id, the promotion changes the id: run `tools/rename_ids.py --map <file>` with the one row `MC+3,MC-4` (dry run first), which renames its folders, files and module and every mention. The old code moves to `retired:` in the YAML with the new one beside it, so an old printed side-quest still resolves, and it is never given to anything else. The check fails if a retired code is reused.
4. **Codes read aloud by a child:** two letters and a small number, nothing else. No pair is a language code (EN, IT, FR, ES, DE, US are avoided), no digit sits beside a letter that looks like it (letters only before the sign, digits only after it), and the 12 pairs differ in at least one letter. Three start with M (MC, MS, MA): the second letter carries the meaning and is said separately.
5. **Codes in translated booklets:** the code contains no word, so it is identical in en-US, it-IT, fr-FR, es-ES and de-DE and is never translated or glossed. The letters were chosen so that in 11 of the 12 pairs the first letter is the first letter of the topic's science word in all five languages (the exception is CH: *química* in Spanish), and the second letter follows the shared international root (MC mechanics, DY dynamics, AC acoustics; Akustik is written with K in German, dinamica/dinámica with I in Italian and Spanish). Only the topic **name** is translated, once, as a shared string in `locales/`.

## 3. Rules for later sessions
- Add every new experiment to `design/topic_codes.yaml` by hand, keyed by its code, with the next free number; never regenerate the file. A new experiment has no `was:` field.
- Name its folders and files by the code; never read tier or order from the shape of an id, ask `tools/ids.py`.
- `tools/build_index.py` refuses to write the index if an id is not in `design/topic_codes.yaml`, has the wrong form for its tier (Core `-`, Optional `+`), differs from the spec's `code:`, or is a retired code.

## 4. Where the code appears (done 2026-11-26) and what it cost
| place | change | re-render | re-judge |
|---|---|---|---|
| `release/INDEX.md` | code column (**done**) | regenerated by `tools/build_index.py` | none |
| `README.md` episode table | a code column in `tools/build_readme.py` | README only | none |
| journey map station labels (`content/map/stations.yaml`, `tools/build_map.py`, `dist/pdf-a3/journey_map.pdf`) | code under each station number; Optional dots labelled with their `+` code; a legend of the 12 topics | the A3 map and its tabloid/ODT renders | the map's judges (H and P for the map, plus D for legibility) |
| booklet covers (`content/<id>/story.md` page 1, the five built ones) | code in a corner badge next to the station circle | 5 English PDFs + 20 bilingual PDFs | D and Q on page 1 for each built episode; the localization delta panel for each locale (layout only) |
| translated editions (`locales/`, `dist/<locale>/`) | the code is copied, not translated; the topic name is one new shared string per locale | every built locale PDF (with the covers) | judge T (translation) for the one new string per locale; R for the cover layout |
| episodes not yet built | the cover badge and spec front matter `code:` come from the YAML at build time | none now | none extra |

All rows above were done on 2026-11-26: README column; map station rows, side-quest dots and a one-line legend in the bottom margin (`tools/build_map.py`); cover line "Adventure N · place · CODE topic" in the five booklets and their 20 localized editions; topic names as glossary rows `topic.*`. Episodes built later take the cover line and the spec `code:` from `design/topic_codes.yaml`.


## 5. The full table

Core first (in journey order inside the topic), then Optional (in order of the Core station they branch from). Generated from `design/topic_codes.yaml` on 2026-11-26; the old-id column was dropped when the code became the id (old ids: `design/ID_MAP.md`).

### MC — Machines (matrix row R01)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **MC-1** | Gear Teeth Count | station 2 (week 2) | – |
| **MC-2** | The Cam That Makes Things Dance | station 3 (week 3) | – |
| **MC-3** | Pulleys: Can a Wheel Help? | station 5 (week 5) | – |
| MC+1 | The Click-Click Crane | from MC-1 | – |
| MC+2 | Turn It, Slide It | from MC-1 | – |
| MC+3 | The Screw That Turns a Wheel | from MC-1 | – |
| MC+4 | Two Wheels, Two Speeds | from MC-1 | – |
| MC+5 | The Floating Tower | from MC-1 | – |

### FL — Water and fluids (matrix row R02)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **FL-1** | A Tornado in a Bottle | station 7 (week 8) | – |
| **FL-2** | Float, Sink or Hover? | station 8 (week 9) | – |
| **FL-3** | The Diving Squeeze | station 9 (week 10) | – |
| **FL-4** | Lift with Water | station 10 (week 12) | – |
| **FL-5** | Water Walks Uphill | station 11 (week 13) | – |
| FL+1 | The Water-Muscle Arm | from FL-1 | – |
| FL+2 | The Claw Game | from FL-1 | – |
| FL+3 | Beetle Boats | from FL-1 | – |
| FL+4 | The Squeeze Pump | from FL-1 | – |
| FL+5 | Three Fish, Three Depths | from FL-1 | – |

### OP — Light (matrix row R03)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **OP-1** | Upside-down Window | station 13 (week 16) | – |
| **OP-2** | Infinite Patterns | station 14 (week 17) | – |
| **OP-3** | Rainbow Catcher | station 18 (week 21) | – |
| OP+1 | The Turn-Dark Window | from OP-1 | – |
| OP+2 | Rainbows Inside Plastic | from OP-1 | – |
| OP+3 | The Lens Rail | from OP-1 | – |
| OP+4 | How Big Is the Pinhole Picture? | from OP-1 | – |
| OP+5 | The Spinning Picture Drum | from OP-1 | – |

### AC — Sound (matrix row R04)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **AC-1** | Straws that Sing | station 15 (week 18) | – |
| **AC-2** | Stretch a Note | station 16 (week 19) | – |
| **AC-3** | The Dancing Pendulums | station 17 (week 20) | DY |
| AC+1 | The Wave Ladder | from AC-1 | – |
| AC+2 | Three Sizes of Whistle | from AC-1 | – |
| AC+3 | The String Telephone | from AC-1 | – |
| AC+4 | Tubes That Sing When You Blow | from AC-1 | – |
| AC+5 | The Copycat Comb | from AC-1 | – |

### EM — Magnets and static electricity (matrix row R05)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **EM-1** | The Invisible Pull Maze | station 21 (week 26) | – |
| **EM-2** | Which Way is North? | station 31 (week 40) | – |
| EM+1 | How Far Does the Magnet Reach? | from EM-1 | – |
| EM+2 | Weighing an Invisible Pull | from EM-1 | – |
| EM+3 | What Stops the Magnet's Pull? | from EM-1 | – |
| EM+4 | Leaves That Push Apart | from EM-1 | – |
| EM+5 | Charge You Can Carry | from EM-1 | – |

### DY — Motion and energy (matrix row R06)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **DY-1** | Straw Rocket Range | station 19 (week 24) | – |
| **DY-2** | The Longest Spin | station 20 (week 25) | – |
| **DY-3** | Rubber-band Racer | station 22 (week 27) | – |
| **DY-4** | The Stubborn Spinner | station 23 (week 28) | – |
| **DY-5** | The Courtyard Glider | station 24 (week 29) | MA |
| DY+1 | Two Paths to the Target | from DY-1 | – |
| DY+2 | The Counterweight Thrower | from DY-1 | – |
| DY+3 | The Geared Top Launcher | from DY-1 | – |
| DY+4 | The Windmill Lifter | from DY-1 | – |
| DY+5 | The Ice Cube Race | from DY-1 | – |
| DY+6 | The Card-Plate Glider | from DY-1 | – |
| DY+7 | The Printed Dart Glider | from DY-1 | – |

### CH — Kitchen chemistry and materials (matrix row R07)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **CH-1** | Cabbage Colour Detective | station 25 (week 32) | – |
| **CH-2** | Hidden Colours in Ink | station 27 (week 34) | – |
| CH+1 | The Goo That Fights Back | from CH-1 | – |
| CH+2 | The Sieve Tower | from CH-1 | – |
| CH+3 | The Fizz Press | from CH-1 | – |
| CH+4 | Molecules You Can Hold | from CH-1 | – |
| CH+5 | The Crystal Garden Tray | from CH-1 | – |

### BI — Living things (matrix row R08)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **BI-1** | A Drop that Magnifies | station 26 (week 33) | – |
| **BI-2** | Window on a Seed | station 28 (week 35) | – |
| **BI-3** | Yeast Breathes | station 29 (week 36) | – |
| **BI-4** | Listen to Your Heart | station 30 (week 37) | AC |
| BI+1 | Light from Below | from BI-1 | – |
| BI+2 | The Bottle That Breathes | from BI-1 | – |
| BI+3 | Damp or Dry? A Minibeast Choice | from BI-1 | – |
| BI+4 | The Pulse Pointer | from BI-1 | – |
| BI+5 | The Window Bee Hotel | from BI-1 | – |

### PL — Earth and sky (matrix row R09)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **PL-1** | Draw the Shake | station 32 (week 41) | – |
| **PL-2** | Telling Time with the Sun | station 36 (week 45) | MS |
| PL+1 | Stars on the Ceiling | from PL-1 | – |
| PL+2 | The Shake Table Towers | from PL-1 | – |
| PL+3 | The Crank-Turned Sky Machine | from PL-1 | – |
| PL+4 | The Weather Pointer | from PL-1 | – |
| PL+5 | Count the Wind | from PL-1 | – |

### MA — Shapes and chance (matrix row R10)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **MA-1** | Rollers That Aren't Round | station 4 (week 4) | – |
| **MA-2** | Spinning Patterns | station 6 (week 6) | MC |
| **MA-3** | Where Will the Lentils Fall? | station 34 (week 43) | – |
| MA+1 | How Many Pointy Cups Fill the Box? | from MA-1 | – |
| MA+2 | The Two-Arm Drawing Machine | from MA-1 | – |
| MA+3 | Soap Film Shortcuts | from MA-1 | – |
| MA+4 | The Bridge That Holds Itself Up | from MA-1 | – |
| MA+5 | The Oval-Drawing Machine | from MA-1 | – |

### MS — Measuring (matrix row R11)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **MS-1** | The Guess-then-Weigh Balance | station 1 (week 1) | MC |
| **MS-2** | The Dripping Clock | station 12 (week 14) | FL |
| MS+1 | The Swinging-Pointer Scale | from MS-1 | – |
| MS+2 | The Overflow Can Detective | from MS-1 | – |
| MS+3 | The Stretchy Weighing Scale | from MS-1 | – |
| MS+4 | The Clicking Measuring Wheel | from MS-1 | – |
| MS+5 | How Tall Is the Courtyard Tree? | from MS-1 | – |

### LO — Logic and codes (matrix row R12)

| code | title | station / branches from | also touches |
|---|---|---|---|
| **LO-1** | The Secret Wheel | station 33 (week 42) | – |
| **LO-2** | Counting Without Fingers | station 35 (week 44) | – |
| LO+1 | The Marble Adding Machine | from LO-1 | – |
| LO+2 | The Marble Computer That Stops by Itself | from LO-1 | – |
| LO+3 | The Slide-and-Peg Computer | from LO-1 | – |
| LO+4 | The Five-and-One Bead Counter | from LO-1 | – |
| LO+5 | Push-Stick Logic Gates | from LO-1 | – |
