# MC+2 in the long format: a worked example

The first Optional episode was built as a full 14-page comic booklet and passed all 15 judges on 2026-12-22. Optional
episodes are now short activity cards (`design/CARD_TEMPLATE.md`), and the card of MC+2 is in `content/MC+2/`. This folder
keeps the long booklet as an example of the format a Core episode has: history, not a file to edit or to copy from.

- `story.md`, `script.md`, `premise.md`, `illustrations/`: the booklet's sources as they passed.
- `experiment/`: the spec, contract, page plan and expected result of that version. The CAD is the card's, `experiments/MC+2/cad/`.
- `verdicts/`: the three judging rounds. They judged the files of that version at their old places, so their hashes match nothing here.

To look at it: `.venv/bin/python tools/render.py booklet examples/MC+2/story.md --out scratch/MC-plus-2-long.pdf`.
