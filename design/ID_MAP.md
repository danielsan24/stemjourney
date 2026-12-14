# Old id → new id

On 2026-11-26 the topic code became the only id of an experiment (HUMAN_DIRECTIVES 17, `design/TOPIC_CODES.md`).
Records written before that date (append-only logs, `CHANGELOG.md` entries, `proposals/`, `scratch/`, `workers/`) use the old ids; this table translates them.
This file is permanent. It is generated from the `was:` fields of `design/topic_codes.yaml` by `tools/rename_ids.py map`; the same table as CSV: `design/id_map.csv`.

| old id | new id | title | tier |
|---|---|---|---|
| EXP-001 | **MS-1** | The Guess-then-Weigh Balance | core |
| EXP-002 | **MC-1** | Gear Teeth Count | core |
| EXP-003 | **MC-2** | The Cam That Makes Things Dance | core |
| EXP-004 | **MA-1** | Rollers That Aren't Round | core |
| EXP-005 | **MC-3** | Pulleys: Can a Wheel Help? | core |
| EXP-006 | **MA-2** | Spinning Patterns | core |
| EXP-007 | **FL-1** | A Tornado in a Bottle | core |
| EXP-008 | **FL-2** | Float, Sink or Hover? | core |
| EXP-009 | **FL-3** | The Diving Squeeze | core |
| EXP-010 | **FL-4** | Lift with Water | core |
| EXP-011 | **FL-5** | Water Walks Uphill | core |
| EXP-012 | **MS-2** | The Dripping Clock | core |
| EXP-013 | **OP-1** | Upside-down Window | core |
| EXP-014 | **OP-2** | Infinite Patterns | core |
| EXP-015 | **AC-1** | Straws that Sing | core |
| EXP-016 | **AC-2** | Stretch a Note | core |
| EXP-017 | **AC-3** | The Dancing Pendulums | core |
| EXP-018 | **OP-3** | Rainbow Catcher | core |
| EXP-019 | **DY-1** | Straw Rocket Range | core |
| EXP-020 | **DY-2** | The Longest Spin | core |
| EXP-021 | **DY-4** | The Stubborn Spinner | core |
| EXP-022 | **DY-3** | Rubber-band Racer | core |
| EXP-023 | **EM-1** | The Invisible Pull Maze | core |
| EXP-024 | **DY-5** | The Courtyard Glider | core |
| EXP-025 | **CH-1** | Cabbage Colour Detective | core |
| EXP-026 | **CH-2** | Hidden Colours in Ink | core |
| EXP-027 | **BI-1** | A Drop that Magnifies | core |
| EXP-028 | **BI-2** | Window on a Seed | core |
| EXP-029 | **BI-3** | Yeast Breathes | core |
| EXP-030 | **BI-4** | Listen to Your Heart | core |
| EXP-031 | **EM-2** | Which Way is North? | core |
| EXP-032 | **PL-1** | Draw the Shake | core |
| EXP-033 | **LO-1** | The Secret Wheel | core |
| EXP-034 | **MA-3** | Where Will the Lentils Fall? | core |
| EXP-035 | **LO-2** | Counting Without Fingers | core |
| EXP-036 | **PL-2** | Telling Time with the Sun | core |
| EXP-101 | **MC+1** | The Click-Click Crane | optional |
| EXP-102 | **MC+2** | Turn It, Slide It | optional |
| EXP-103 | **MC+3** | The Screw That Turns a Wheel | optional |
| EXP-104 | **MC+4** | Two Wheels, Two Speeds | optional |
| EXP-105 | **MC+5** | The Floating Tower | optional |
| EXP-106 | **MA+1** | How Many Pointy Cups Fill the Box? | optional |
| EXP-107 | **MA+2** | The Two-Arm Drawing Machine | optional |
| EXP-108 | **MA+3** | Soap Film Shortcuts | optional |
| EXP-109 | **MA+4** | The Bridge That Holds Itself Up | optional |
| EXP-110 | **MA+5** | The Oval-Drawing Machine | optional |
| EXP-111 | **MS+1** | The Swinging-Pointer Scale | optional |
| EXP-112 | **MS+2** | The Overflow Can Detective | optional |
| EXP-113 | **MS+3** | The Stretchy Weighing Scale | optional |
| EXP-114 | **MS+4** | The Clicking Measuring Wheel | optional |
| EXP-115 | **MS+5** | How Tall Is the Courtyard Tree? | optional |
| EXP-116 | **FL+1** | The Water-Muscle Arm | optional |
| EXP-117 | **FL+2** | The Claw Game | optional |
| EXP-118 | **FL+3** | Beetle Boats | optional |
| EXP-119 | **FL+4** | The Squeeze Pump | optional |
| EXP-120 | **FL+5** | Three Fish, Three Depths | optional |
| EXP-121 | **OP+1** | The Turn-Dark Window | optional |
| EXP-122 | **OP+2** | Rainbows Inside Plastic | optional |
| EXP-123 | **OP+3** | The Lens Rail | optional |
| EXP-124 | **OP+4** | How Big Is the Pinhole Picture? | optional |
| EXP-125 | **OP+5** | The Spinning Picture Drum | optional |
| EXP-126 | **AC+1** | The Wave Ladder | optional |
| EXP-127 | **AC+2** | Three Sizes of Whistle | optional |
| EXP-128 | **AC+3** | The String Telephone | optional |
| EXP-129 | **AC+4** | Tubes That Sing When You Blow | optional |
| EXP-130 | **AC+5** | The Copycat Comb | optional |
| EXP-131 | **EM+1** | How Far Does the Magnet Reach? | optional |
| EXP-132 | **EM+2** | Weighing an Invisible Pull | optional |
| EXP-133 | **EM+3** | What Stops the Magnet's Pull? | optional |
| EXP-134 | **EM+4** | Leaves That Push Apart | optional |
| EXP-135 | **EM+5** | Charge You Can Carry | optional |
| EXP-136 | **DY+1** | Two Paths to the Target | optional |
| EXP-137 | **DY+2** | The Counterweight Thrower | optional |
| EXP-138 | **DY+3** | The Geared Top Launcher | optional |
| EXP-139 | **DY+4** | The Windmill Lifter | optional |
| EXP-140 | **DY+5** | The Ice Cube Race | optional |
| EXP-141 | **DY+6** | The Card-Plate Glider | optional |
| EXP-142 | **DY+7** | The Printed Dart Glider | optional |
| EXP-143 | **CH+1** | The Goo That Fights Back | optional |
| EXP-144 | **CH+2** | The Sieve Tower | optional |
| EXP-145 | **CH+3** | The Fizz Press | optional |
| EXP-146 | **CH+4** | Molecules You Can Hold | optional |
| EXP-147 | **CH+5** | The Crystal Garden Tray | optional |
| EXP-148 | **BI+1** | Light from Below | optional |
| EXP-149 | **BI+2** | The Bottle That Breathes | optional |
| EXP-150 | **BI+3** | Damp or Dry? A Minibeast Choice | optional |
| EXP-151 | **BI+4** | The Pulse Pointer | optional |
| EXP-152 | **BI+5** | The Window Bee Hotel | optional |
| EXP-153 | **PL+1** | Stars on the Ceiling | optional |
| EXP-154 | **PL+2** | The Shake Table Towers | optional |
| EXP-155 | **PL+3** | The Crank-Turned Sky Machine | optional |
| EXP-156 | **PL+4** | The Weather Pointer | optional |
| EXP-157 | **PL+5** | Count the Wind | optional |
| EXP-158 | **LO+1** | The Marble Adding Machine | optional |
| EXP-159 | **LO+2** | The Marble Computer That Stops by Itself | optional |
| EXP-160 | **LO+3** | The Slide-and-Peg Computer | optional |
| EXP-161 | **LO+4** | The Five-and-One Bead Counter | optional |
| EXP-162 | **LO+5** | Push-Stick Logic Gates | optional |
