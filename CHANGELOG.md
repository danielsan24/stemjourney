# Changelog

## Unreleased

- Print downloads: the read-me (five languages) and `HOW_TO_PRINT.md` now name the slicer settings an episode needs (15 episodes, `print/settings.yaml`). Before, only the booklet or the CAD notes named them. DY-5's read-me lists the PLA files to print, not the plates that mix two filaments. The files in release 0.2.0 do not have this yet.
- Family site: "Not sure where to begin?" offers three adventures that need no shopping, no special slicer settings and at most 1.5 h of printing (MA-2, OP-2, BI-1).
- Family site: can link to a build-report form that needs no account (`report_form` in `site-src/site.yaml`, empty for now; `docs/build-report-form.md`).
- `docs/native-reader.md`: how a native speaker reads an edition aloud and reports it.

## 0.2.0 — French, Spanish and German editions complete

- fr-FR, es-ES and de-DE now have all 36 Core episodes (11 more each, including the former drafts of BI-2), each judged by the localization panel; the English, en-US and it-IT editions are unchanged.
- Release assets regenerated: 320 files (booklets, print packs, journey maps, safety pages, bundles, fit coupon), with SHA-256 sums (`release/ASSETS.md`).
- Tool fixes #12, #14, #16 and #18.
- Family website and the localization status regenerated for the 36 of 36 editions.
- Known limits are in `release/GAPS.md`.

## 0.1.0 — first public release

- 36 Core episodes passed by the judging panel in English (A4), en-US (Letter) and Italian (bilingual); 25 of them also in French, Spanish and German.
- Sources of every episode: specs, contracts, parametric CAD, print notes, story and figure generators; 62 Optional side-quests prepared (spec and premise).
- Release assets: booklets, print packs for 220 mm and 180 mm beds, journey maps, safety pages, the fit coupon, with SHA-256 sums (`release/ASSETS.md`).
- Family website in six languages, QR codes, agent skills, the quality gate for pull requests.
- Not verified: nothing has been sliced, printed or built by an adult; print times and grams are estimates; no translation has been read aloud by a native speaker.
- The PDFs embed subsets of macOS system fonts (`NOTICE.md`).
