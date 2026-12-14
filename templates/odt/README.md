# ODT template

ODT outputs (`odt-a4`, `odt-letter`, `odt-a3`) are produced by `tools/render.py` with odfpy.
Page size per format comes from the `PAGE` table in `render.py`; paragraph styles
(H1 20 pt, H2 15 pt, H3 13 pt, body 12 pt, boxed paragraphs 11 pt with a 0.5 mm border,
14 mm margins for booklets, 10 mm for the map) are defined in `render_odt_booklet` /
`render_map`. Figures are embedded as PNG rasterised from the SVG content.
Changing these styles never requires editing content files.
