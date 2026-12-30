# NOTICE

StemJourney: an open-source, 3D-printer-first home science journey for children aged 6-12.

Copyright The StemJourney contributors.

Licensed under the Apache License, Version 2.0 (see `LICENSE`). Code and content in this repository are both
Apache-2.0, except where this file says otherwise.

This file lists every third-party item in the repository. It was checked by searching the tree for font files,
`@font-face`, `<image>` elements, embedded base64 data, remote links in markup, vendored code and licence headers.

## Material adapted from outside sources

| file(s) | source | author | licence | URL | what was taken |
|---|---|---|---|---|---|
| `experiments/FL-1/cad/fl_1.py` (connector thread and bottle-neck figures); `experiments/BI+2/cad/bi_plus_2.py` (neck bore and thread-base figures only); also named in `experiments/DY-1/superseded_run5/cad/dy_1.py` | BOSL2 library, `bottlecaps.scad` (`pco1881_neck`, `pco1810_neck`) | Revar Desmera and BOSL2 contributors (Copyright (c) 2017-2019 Revar Desmera) | BSD 2-Clause | https://github.com/BelfrySCAD/BOSL2 (read 2026-11-27) | nominal neck dimensions only (thread outer diameter, pitch, neck diameter) and the thread-profile approach; no code copied; geometry rebuilt in build123d |
| `tools/a1mini.py`, `print/a1mini.md` and the files that read the `A1MINI` constant | Bambu Lab A1 mini technical data: tech-specs page, the "A1 mini 0.4 nozzle" machine profile and the `fdm_process_common` process profile in the vendor's slicer repository, the A1 mini wiki | Bambu Lab | not established (see "Not established" below) | https://bambulab.com/en/a1-mini/tech-specs and https://github.com/bambulab/BambuStudio (read 2026-11-26) | numeric facts only (build volume 180 x 180 x 180 mm, printable-area corners, purge-line positions, default brim and gap); no file or code copied |
| `experiments/PL+1/cad/pl_plus_1.py` (`STARS`), the star-box meshes and the pictures in `content/PL+1/illustrations/` derived from it | Wikidata, items Q13084 (Dubhe), Q13096 (Merak), Q13099 (Phecda), Q850779 (Megrez), Q13091 (Alioth), Q66477109 (Mizar), Q13093 (Alkaid), properties P6257 and P6258 | Wikidata contributors | CC0-1.0 (licence statement: https://www.wikidata.org/wiki/Wikidata:Licensing) | https://www.wikidata.org/wiki/Q13084, https://www.wikidata.org/wiki/Q13096, https://www.wikidata.org/wiki/Q13099, https://www.wikidata.org/wiki/Q850779, https://www.wikidata.org/wiki/Q13091, https://www.wikidata.org/wiki/Q66477109, https://www.wikidata.org/wiki/Q13093 (read 2026-12-29) | right ascension and declination of the seven stars of the Plough only, projected to a flat plane, turned and scaled to 40 mm; no code, text or image copied |
| `experiments/CH+4/model.py` (bond angles and bond lengths of water, carbon dioxide and methane) | NIST Computational Chemistry Comparison and Benchmark Database (CCCBDB), Standard Reference Database 101, experimental geometries | National Institute of Standards and Technology | no open licence: © U.S. Secretary of Commerce, "All rights reserved" (licence statement: https://www.nist.gov/srd/public-law) | https://cccbdb.nist.gov/exp2x.asp?casno=7732185, https://cccbdb.nist.gov/exp2x.asp?casno=124389, https://cccbdb.nist.gov/exp2x.asp?casno=74828 (read 2026-12-30) | bond angles and lengths only, as facts; no text, table or image copied |

## Research text gathered with an AI research tool

| file | what it is | role in the repository |
|---|---|---|
| `judges/perplexity_evidence.md` | A research synthesis on science education, child development, children's publishing and consumer 3D printing, produced with the AI research tool Perplexity from a prompt written by the project. It quotes and cites third-party publications. | The evidence behind the judging rubric `judges/JUDGES.md`: the rubric cites its sections as `[Ev §n]`. |
| `judges/perplexity_evidence_l10n.md` | The same kind of synthesis for localizing the booklets (bilingual comics, readability, text expansion, translation quality, safety text in the national language). | The evidence behind `judges/JUDGES_L10N.md`, cited as `[L§n]`. |

Both files are the tool's output kept as it was received, except that one hot-linked logo image tag and the question
that was put to the tool (which described the project's plans in the first person) were removed from the top and replaced
by a one-line note; the section numbers and footnote ids that `judges/JUDGES.md` and `judges/JUDGES_L10N.md` cite are
unchanged. They are research notes, not authoritative sources: the quotations in them have not been checked against the
original publications. Any quotation in them stays under the licence of its original publication.

## Third-party references that are citations only

- `research/` is a citation index only (see `research/README.md`): `candidates.jsonl` holds, per candidate experiment,
  an id, the title the source gave it, its public URLs and the licence as the source recorded it; `seeds.jsonl` maps the
  seed ids that specs cite to those rows; `url_ledger.csv` lists the pages touched with date, HTTP status and whether they
  were read or only skimmed. No descriptive text of any source is kept there. Each `experiments/<id>/spec.md` names its
  source candidates with URL (where one is recorded) and licence, and each declares `licence_provenance: redesign-from-concept`. Sources under
  licences that do not allow adaptation were read for understanding only.
- Brand and product names (for example Bambu Lab, Prusa, Creality, LEGO) appear only to name printers or products.
  They belong to their owners.

## Images and figures

- Every SVG under `content/`, `design/` and `map/` is generated by this project's own scripts (`design/style/build_assets.py`,
  `tools/figure.py`, `tools/comic.py` and the generators in each `content/<id>/illustrations/`). No image or font file
  from another project is in the repository.
- 163 SVG figures in `content/AC-1`, `AC-2`, `AC-3`, `BI-3` and `FL-5` carry a PNG as an embedded `data:image/png`
  element. These are renders of the project's own CAD models, made by `figlib.py` in each folder. The PNG pictures
  `design/style/contact_sheet*.png` and `experiments/OP-3/screens/*.png` are renders of the project's own SVG files and
  plain single-colour screens.
- CAD labels on printed parts use the project's own original stroke font (`tools/cadlib.stroke_text`).
- The JPG files in `site/img/` and `site-src/img/` (the journey map, one per language) are renders of the project's own
  map (`content/map/`), made by the project's tools; they carry no EXIF data.
- The app's icons and install pictures (`site-src/app/icons/`, copied to `site/app/icons/`: `icon.svg`, the PNG icons
  and the two WebP screenshots) are the project's own: `tools/app/make_icons.py` draws the icon (Coil the snail) and
  takes the screenshots of the app itself in headless Chrome. The drawings in `site/app/img/` are the booklets' own SVG
  figures without their words, written by `tools/app/build_app.py`.
- The QR files in `site/qr/` (`*.svg`, `*.png`, `*.pdf` and the gift cards `card-*.pdf`) are generated by
  `tools/qr/make_qr.py` with the libraries in `tools/qr/requirements.txt` (segno, ReportLab, Pillow and others, listed
  below). "QR Code" is a registered trademark of DENSO WAVE INCORPORATED. The gift cards use the PDF standard font
  Helvetica, which is referenced by name and not embedded.

## Open point: fonts

No font file is in this repository. The source files (`content/`, `templates/`, `tools/`) name a system font stack
("Avenir Next", "Helvetica Neue", Helvetica, Arial, sans-serif). The PDFs published as release assets were rendered by
headless Chrome on a Mac and embed subsets of the system fonts of that machine, embedded as their embedding flags permit.
These fonts are not licensed under Apache-2.0 and are not part of this release; they keep their own licences. Whether
redistributing those subsets inside PDFs is covered by those licences has not been reviewed by a lawyer. Replacing them
with a permissively licensed font (re-rendering all PDFs) would remove the question.

Fonts found in the 201 distinct PDFs of release v0.1.0 (the 402 PDFs inside the 12 `stemjourney-*` bundle zips are
byte-identical copies of those 201), with the number of PDFs that embed each, read with PyMuPDF on the built files:

| font family (PostScript name) | PDFs |
|---|---|
| Avenir Next: Regular, Bold | 201 each |
| Avenir Next: Heavy, DemiBold, Medium | 195 each |
| Avenir Next: Italic | 30 |
| Arial: Bold | 183 |
| Arial: Regular | 49 |
| Menlo: Regular | 177 |
| Menlo: Bold | 6 |
| Apple Symbols | 87 |
| Lucida Grande: Bold | 21 |
| Helvetica Neue: Regular | 8 |
| Helvetica Neue: Bold | 6 |
| Helvetica, Helvetica Bold (the six two-sheet journey maps, one per language) | 6 each |
| unnamed Type 3 glyph fonts (vector glyph outlines produced by the renderer, not a licensed font file) | 186 |

All named fonts except Helvetica carry a subset tag. Embedding flags were read on 2026-10-27 for the first five
families: Avenir Next preview-and-print, Arial editable, Helvetica Neue, Menlo and Apple Symbols installable; the flags of
Lucida Grande were not read.

## Software the tools use (not distributed here)

The tools import these packages (`requirements.txt`, `tools/qr/requirements.txt`) and call headless Chrome to lay out PDFs.
The repository does not distribute any of them; `make setup` installs them from the Python Package Index. Licences are
given from package metadata (the installed packages of the build environment), not from a legal review:

| package | licence (from package metadata) |
|---|---|
| build123d | Apache-2.0 |
| trimesh | MIT |
| shapely | BSD-3-Clause |
| numpy | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 |
| scipy | BSD |
| Markdown | BSD-3-Clause |
| PyYAML | MIT |
| Pillow | MIT-CMU |
| odfpy | dual: the metadata lists Apache-2.0 and GNU GPL (and LGPL) classifiers; read it as Apache-2.0 or GPL |
| PyMuPDF | AGPL-3.0 or Artifex commercial licence (the tools only call it; the AGPL matters to anyone who distributes or serves a work that includes it) |
| pypdf | BSD-3-Clause |
| reportlab | BSD |
| svgelements | MIT |
| svgpathtools | MIT |
| networkx | BSD-3-Clause |
| rtree | MIT |
| lxml | BSD-3-Clause |
| segno | BSD |
| pypdfium2 | BSD-3-Clause, Apache-2.0 and the licences of its bundled dependencies |
| zxing-cpp | Apache-2.0 |
| opencv-python-headless | Apache-2.0 |

Anyone who runs the tools is bound by those licences. Headless Chrome is an external program.

## Not established

- The licence of the Bambu Lab profile files and web pages in the second table row. Only numbers were taken.
- The licence status of passages quoted inside the two research-text files.
- The font question: see "Open point: fonts" above.
