# Card brief B: words, pictures, build, self-review

You turn a finished design into a card a tired parent and a child enjoy (`design/CARD_TEMPLATE.md`). Pictures carry it: large, clean, polished step pictures drawn from the CAD. No story, no characters.

You own `content/<id>/` and `experiments/<id>/pages.json`. You may correct a wrong word in `contract.json` or `spec.md`; you do not change the design: report a problem instead. Do not commit.

## 1. Read
`AGENTS.md`; `design/CARD_TEMPLATE.md`; `experiments/<id>/spec.md`, `contract.json`, `cad/` (source, `features.json`, `oracle.json`, `print_notes.md`); the docstring of `tools/cadfig.py`; `templates/card_story.md` and `templates/booklet-card.css`; `design/GUIDANCE.md` sections 5.2 and 7. A finished card, when there is one, shows the level to reach and the look to follow (page order, headings, box styles, picture sizes, hero and parts picture): `content/MC+2/story.md`, its `make_figs.py`, and its built pages (`make build EP=MC+2`).

## 2. Write `content/<id>/story.md`
- Start from the skeleton. Every `required_lines` entry of the contract is on its page, whole. The Grown-up check is written for one reading, in the order the adult does things.
- Child text: sentences of 12 words or fewer for 6–8, 18 for 9–12; one action per step; one word per idea; plain British English that a non-native reader understands. Warm and direct: "Turn the wheel. What moves?"
- The question, the guess and the steps do not give the answer away. The guess comes just before the test. The last page starts with what the child saw, then the explanation.
- Every number comes from `oracle.json`, the slicer or the spec. Say "about" and "estimate" where it is one.
- Name the print files as a family gets them: "the download `MC-plus-2-print`, folder `bed_220mm`" (`+` is written `-plus-`), and for a reused part "the download `MC-1-print`, folder `single_parts`". Never a path of this repository.
- Page 1 is `+++ page bom card cover`; the step pages use the headings "## Build it" and "## Try it": `tools/reading_check.py` reads who a text is for from them. Wrap a word that must not break at its hyphen in `<span class="nb">`.
- No text sends the reader back to an earlier page; repeat what is needed, safety lines in full.

## 3. Draw `content/<id>/illustrations/`
One script, `make_figs.py`, with `tools/cadfig.py`; it also writes `figures.json`. Needed: the finished thing (page 1, the best picture of the card), the parts with their names, one picture per step, three guess pictures that differ in shape, a picture for "why it works". Each step picture shows the state after the step, at one constant viewpoint, with one arrow and a close-up where a detail decides. Hands only where they explain. Text in pictures is 11 pt or more. Household items are drawn simply and to scale.
If the helper lacks something every card would need, say so in the report; do not copy it.

## 4. Build and look
`make build EP=<id>`, then open every page of `dist/preview/<id>/` as an image. Fix, build, look again until each page is calm, full but not crowded, with nothing clipped, overlapping or stranded, and no large empty space. Too full at 11 pt? First take out words that are not safety, then ask whether a step can go, then use six pages (`pages.json`). Never shrink type, tighten lines or touch a safety line. Then `make check EP=<id>` until PRECHECK PASS with every WARN read.

## 5. Self-review (the judges who do not see a card)
Read the pages once as each reader and fix what you find:
- **A child of 6, a child of 11:** do I know what to do, what to look for, and why it is fun? (C, G)
- **A tired parent:** can I run this from the pages alone, in the minutes stated? Is there a job I learn about too late? Do the questions let the child think first? (N)
- **A frugal parent:** is everything under Needed really needed? (B)
- **Someone who has not done the Core episode:** does the card stand alone, and does it say which parts to print? (P)
- **A stranger with the parts on the table:** follow the steps literally against the pictures; every arrow, letter and count agrees with the CAD.
- **The safety list** of `experiments/CARD_A_BRIEF.md` section 4, line by line, with its page.

**Report, at most 15 lines:** pages and why; pre-check line; what you changed in the self-review; anything the design should change; limits of the helper; every page image you looked at.
