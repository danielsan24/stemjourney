# Card brief A: spec check, contract, CAD, slice

You make the design of one activity card (`design/CARD_TEMPLATE.md`): a small experiment that prints, works the first time and is safe. A second agent then writes and draws it from your files. No story, no characters, English only.

You own `experiments/<id>/`, and in `print/settings.yaml` only the entry of `<id>`. Do not commit.

## 1. Read
`AGENTS.md`; `experiments/<id>/spec.md` and its line in `experiments/OPTIONAL_TRIAGE.md`; `SAFETY.md`; `design/GUIDANCE.md` sections 5.4 and 7; `experiments/STAGE2A_CAD_BRIEF.md` (all of its rules on CAD, fits, checks and print notes hold); `print/fit_coupon/print_notes.md`; the real CAD source of every part you reuse (`experiments/<core id>/cad/*.py`, never only its spec). Skim the 5-anchors of A, K and M and the checklist of F in `judges/JUDGES.md`.

## 2. Check the spec before you design
- Try the assembly in your head, in order: what goes on before what, which hand holds what, how it comes apart again.
- Compare every reused dimension with the CAD that made it. A spec is a plan, not a fact.
- Work out the effect with a small model (`experiments/<id>/model.py`; `tools/expect.py` when the child measures a number): is it visible with a child's reading error, over the range of real household items? A question whose answer cannot be seen is redesigned now.
- **Prove the effect against the kitchen, not against the ideal.** Vary every assumption at once (material, damping, bands, string, bowls, a child's hands) over many simulated homes, and compare two or three arrangements. The first four cards: a comb on strings that worked in 0 % of homes became one that works in 96 %; a scale promised three to seven times the real stretch. Report the share of homes, and what the grown-up tries once the day before.
- **Simplify.** One idea, one thing to change, as few parts as possible, at most about 9 pictured steps for both ages. Drop what the triage says. A hazard is designed out before it is warned about.

## 3. Make
1. `cad/<module>.py` (build123d, `tools/cadlib.py`, named fits, `assembly_checks()`; first plan for 72 g and 3.6 h or less), `cad/print_notes.md`, `parts.json`, `features.json` (a named point for everything a picture will point at), `oracle.json`. `make cad EP=<id>`, `make cad-check EP=<id> WRITE=1`, `make print-pack EP=<id>`.
   **The smallest wall counts, not the average:** measure it beside every groove, relief and cavity (1.6 mm where it carries load, 1.2 mm elsewhere). `make cad-check` can miss a narrow thin place. A thinner wall needs its reason in `print_notes.md` and a thicker variant the family can print instead.
2. **Slice:** `make slice EP=<id> WRITE=1` with `ORCA` set. Every plate must slice on all three printers. The slicer's hours and grams go into the spec's front matter, sections 7 and 8.
3. `spec.md`, brought up to date and short: what the card does, real numbers, the reuse checked against CAD (file and line), and a last section "Changes from the prepared spec". Story sections go out.
4. `contract.json`, the schema of `experiments/STAGE1_SPEC_CONTRACT_BRIEF.md` with only: `item`, `title`, `station: null`, `concept`, `variable`, `explorers_question`, `answer` (`statement`, `tokens`, `mechanism_tokens`, `reveal_page` = the result page of `tools/booklet_format.py <id>`), `guesses` (three, without `who`; each `guess` and `regex`), `parts` (one-word or two-word names), `variants`, `home`, `measurements`, `failure_rows`, `required_lines`, `choice_sets`, `glossary`, `adult_prep`, `science_statements`, `load_steps`, `model_checks`. No `story_need`, `recall`, `panels` or map lines.
   What it must settle (what cost the 37 cards of phase 2 most of their first rounds):
   - *Home items:* only what the kit list (`design/GUIDANCE.md` 5.4) holds and `tools/precheck.py` accepts. A teaspoon is refused: use a bottle cap, a syringe or a printed measure. Check before you build on an item; name in the report any item outside the list.
   - *Kind and amount:* "waterproof plastic tape", not "tape". Count what the grown-up's trial, a second try and the help rows use up.
   - *Steps:* how far, how fast, which side, when it is done, what counts as a yes ("a few millimetres beside the dot counts"). If the model assumes it, a step says it. Between two trials a step brings everything back to the start.
   - *Claims:* true for every turn, object and home the card allows, or limited in words. What the model does not show is not promised.
   - *Failure rows:* walk through the steps and ask at each one what can refuse, slip, run out or be put in the wrong way round. Each row has the sign the family really sees, the true cause, a cure that can be done at that moment, and the next step if the cure fails. A normal result is never listed as a fault.
   - *An easier way* for every step that needs a pinch, strength or two hands at once; it works with one grown-up and one child. If the card needs outdoors or a long floor, name a second place, or say why there is none.
5. `status.json`: `spec`, `contract` and `cad` done.

## 4. Lines every card needs (each a `required_lines` entry on its page; write the words, the next agent keeps them)
On the Grown-up check, in the order the adult does things: printing is a grown-up job, ventilated room, children away from the running printer; bed folders and settings; clear the prints; test fit right after printing; set-up; stay with the child; "You do: … The child does: …"; every hazard that applies (pinch, launch, water and spills, noise, light, height, magnets) with its rule; the smallest object allowed; check before every session; bin broken bits; "Stop if …" naming every part that can fail or holds load; a new part is printed before the next session, never during it; under 3 (say "under 3", broken bits, "out of reach"); what to expect in numbers; clean-up and storage; ask, don't tell.
Each hazard line that belongs to a step is required on the step page too, in full. Write it from the start in sentences of 12 words or fewer, the child limit for 6–8: the next agent may not reword it.
**Lines the first round found missing:**
- *Water:* every use of water, the leak test, the trial and the washing-up too, says who empties it, at once, and dries the place.
- *Cutting:* everything that must be cut is in the list, with its length, its tool and who cuts. The grown-up cuts; a child of 9–12 may use child-safe scissors with the grown-up there. No step hides a cut ("a small piece of straw").
- *Help rows:* a row about a loaded, hanging or cracked part starts with "Stop" and names the grown-up who does the rest.
- *Every hazard in the spec* is on the Grown-up check, in the same words: the kitchen scale's battery, the *phone* torch (never just "a torch").

## 5. Finish
Look at every part preview as an image, and at the assembled device from the CAD. Read `spec.md`, `contract.json` and `print_notes.md` once against each other: no old size, name or count left. Every outside number has its author, URL, licence and what was adapted beside it in the source, and the spec names no source without a URL or the words "no URL recorded". Never write "printed" or "tested" about this design.
**Report, at most 15 lines:** parts, plates, slicer hours and grams; what you changed from the spec and why; steps in order; the numbers the card may quote; how sure you are that it works the first time and what could go wrong; open doubts. **Not counted in the 15 lines:** the finished rows for `NOTICE.md` and `research/url_ledger.csv`, ready to paste. They are shared files: the orchestrator adds them before round 1, or judge L fails the card.
