# Layout brief: the bilingual comic pages of one episode

In the bilingual edition the comic panels are scaled down to make room for the translation under them, and the English bubbles are enlarged by the same factor so their text still prints at 11.3 pt. Larger bubbles on a smaller panel collide. You fix that once per episode, for all languages.

You write only `locales/bilingual/<id>.yaml`. You never edit `content/` or `tools/`.

## The file

```yaml
k: 0.84                       # panel scale; pin it once the pages are tuned
boxes:                        # bubble boxes in panel millimetres (the master's own coordinates)
  c.p01.pia: {x: 63, w: 46}   # only the values that differ from the master
```

- Unit ids are in `locales/_catalog/<id>.yaml`. The master's own `x`, `y`, `w` are in `content/<id>/illustrations/make_comic.py`.
- **k:** `.venv/bin/python tools/l10n.py scale <id>` prints the scale each translated language needs. Pin the smallest, rounded down to two decimals. If it is below 0.78, stop and report it: the pictures get too small, and the translators must shorten the longest lines first.
- A bubble enlarged by 1/k keeps its centre. Moving `x` or `y` by a few millimetres, or giving a wider `w` so the text wraps into fewer lines, fixes most collisions.

## Steps

1. `P=.venv/bin/python; $P tools/l10n.py build <id> <locale>` and read the `comic:` lines of the pre-check: bubble outside the panel, bubble covers a face, two bubbles overlap, page taller than the master.
2. Move or resize the bubbles in `boxes`. Rules from `design/COMIC_HOWTO.md` still hold: the bubble sits beside its speaker's face, the tail ends at the mouth, the first speaker's bubble is the higher one, and no bubble covers a face or the object the panel is about.
3. Rebuild and **look at each comic page as an image**. The lint does not see a bubble that hides a gear.
4. Stop when the pre-check has no `comic:` line and the five comic pages look right. Append one line to `PROGRESS.md`.

If a panel cannot hold its bubbles at any reasonable k, say so in your report: it is a master-side fix (shorter bubbles or a roomier panel), not something to hide here.

**Scratch work** (helper scripts, notes, copies) goes only in `scratch/<id>/<your worker id>/`: never in a shared `scratch/<id>/` path, never in `/tmp` or a tool scratchpad. Twice, a helper script in a shared path was overwritten by another agent and run on the wrong language file (LESSONS 43, 44). **Never run `git`** (stash, checkout, reset, commit): other agents are writing at the same time, and only the orchestrator commits (LESSONS 33).
