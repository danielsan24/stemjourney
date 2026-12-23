# The activity card: the format of the Optional episodes

An Optional episode (`+` in its id) is a card: 4 pages of A4 (two sheets, or one folded A3), in English only. A Core episode tells a story; a card explains one small experiment. Families get many small extras soon.

The page plan lives in one place, `tools/booklet_format.py` (`.venv/bin/python tools/booklet_format.py <id>` prints it). The look is `templates/booklet-card.css`, the skeleton `templates/card_story.md`, and all step pictures are drawn by `tools/cadfig.py` from the real CAD.

| page | holds |
|---|---|
| 1 | "Extra from station N", title, a big picture of the finished thing, the question, minutes for each age band, print hours and grams (sliced), what you need: printed parts with pictures, Needed, Nice to have |
| 2 | the Grown-up check: printing and slicer settings, test fit, set-up, who does what, hazards, stop rules, under 3, what to expect, clean-up and storage |
| 3 | build it and try it: numbered steps with pictures, a guess just before the test |
| 4 | what did you see, if it doesn't work, why it works, one "9–12: go further" |

**Six pages** when the safety text or the steps do not fit in full type: pages 2 and 3 are the Grown-up check, 4 and 5 the steps, 6 the result. Record it in `experiments/<id>/pages.json`: `{"pages": 6, "reason": "Grown-up check is 41 mm over at 11 pt"}`. Never cut or soften a safety line, shrink type or tighten lines to stay at four. Before you take six pages, take out steps, not warnings.

**Rules**
- No comic, no characters, no story, no map page, no activity page. Speak to the child and the grown-up directly and warmly, in plain British English.
- One idea, one thing to change, at most about 9 pictured steps for both ages. Fewer parts are better.
- A step picture is generous (56 mm wide or more), shows the state after the step, and has one arrow for the one movement. Lines and labels are 11 pt or more. Meaning never hangs on colour alone.
- A card is read once, from page 1 to its end: no text points back to an earlier page. A safety line stands again, in full, at the step that needs it.
- The answer appears on the last page only. The question, the guess and the step pictures do not show it.
- Print hours and grams come from the slicer (`make slice EP=<id> WRITE=1`) and are called "slicer estimate". Never write "printed" or "tested" about a design nobody has printed.
- Reused Core parts: say which station made them, and the files and amounts for a family that does not have them.

**Pipeline:** `experiments/CARD_A_BRIEF.md` (spec check, contract, CAD, slice), then `experiments/CARD_B_BRIEF.md` (words, pictures, build, self-review), then seven judges (`judges/JUDGES.md` "Cards").

**The long format.** An Optional episode can still be a full booklet: write 12, 14 or 16 in `pages.json` and it follows every rule of a Core booklet, with the full panel.
