| candidate | modules (with quiet zone) | module mm at 25 / 35 / 50 mm | EC capacity | mean success ZXing, all cells | mean success OpenCV, all cells | ZXing, harsh cells only | OpenCV, harsh cells only |
|---|---|---|---|---|---|---|---|
| v4-Q | 41 | 0.610 / 0.854 / 1.220 | 25 % | 93.6 % | 69.4 % | 87.2 % | 44.5 % |

### Candidate version 4, level Q (41 modules with quiet zone; module size at 25/35/50 mm: 0.610 / 0.854 / 1.220 mm)

Cells are `ZXing % / OpenCV %` over 240 trials (all six codes pooled). Print size = side of the code including its quiet zone.

| degradation | print300 25mm | print300 35mm | print300 50mm | phone 25mm | phone 35mm | phone 50mm | fill20 |
|---|---|---|---|---|---|---|---|
| clean | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| blur 0.20 mod | 100/100 | 100/100 | 100/100 | 100/79 | 100/100 | 100/97 | 100/99 |
| blur 0.35 mod | 100/97 | 100/99 | 100/100 | 100/5 | 100/62 | 100/84 | 100/65 |
| blur 0.50 mod | 96/0 | 99/1 | 99/65 | 31/0 | 88/0 | 94/0 | 78/0 |
| contrast 4:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| contrast 2:1 | 100/100 | 100/100 | 100/100 | 100/99 | 100/100 | 100/100 | 100/100 |
| noise sd 15 | 100/98 | 100/98 | 100/97 | 100/21 | 100/50 | 100/80 | 100/43 |
| noise sd 35 | 100/93 | 100/91 | 100/92 | 99/5 | 99/40 | 100/63 | 100/29 |
| tilt 30 deg in plane | 100/92 | 100/94 | 100/95 | 100/97 | 100/100 | 100/95 | 100/100 |
| perspective 30 deg | 100/100 | 100/100 | 100/100 | 100/85 | 100/99 | 100/99 | 100/98 |
| dim light | 100/91 | 100/94 | 100/80 | 95/1 | 100/32 | 100/60 | 100/22 |
| combo A: tilt30+blur.35+noise15 | 99/67 | 100/50 | 100/10 | 90/0 | 97/0 | 98/20 | 94/0 |
| combo B: persp30+contrast4+blur.20 | 100/100 | 100/100 | 100/100 | 100/55 | 100/98 | 100/99 | 100/93 |
| combo C: persp30+dim+blur.35 | 16/0 | 85/0 | 99/0 | 0/0 | 0/0 | 7/0 | 0/0 |

Screen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):

| screen cell | result |
|---|---|
| light / 1x / near 7px/mod / blur 0.7 | 100/98 |
| light / 1x / near 7px/mod / blur 1.3 | 100/95 |
| light / 1x / far 4.5px/mod / blur 0.7 | 100/83 |
| light / 1x / far 4.5px/mod / blur 1.3 | 100/22 |
| light / 2x / near 7px/mod / blur 0.7 | 100/96 |
| light / 2x / near 7px/mod / blur 1.3 | 100/93 |
| light / 2x / far 4.5px/mod / blur 0.7 | 100/91 |
| light / 2x / far 4.5px/mod / blur 1.3 | 100/28 |
| light / 3x / near 7px/mod / blur 0.7 | 100/98 |
| light / 3x / near 7px/mod / blur 1.3 | 100/95 |
| light / 3x / far 4.5px/mod / blur 0.7 | 100/89 |
| light / 3x / far 4.5px/mod / blur 1.3 | 100/32 |
| dark / 1x / near 7px/mod / blur 0.7 | 100/92 |
| dark / 1x / near 7px/mod / blur 1.3 | 100/89 |
| dark / 1x / far 4.5px/mod / blur 0.7 | 100/67 |
| dark / 1x / far 4.5px/mod / blur 1.3 | 100/29 |
| dark / 2x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 2x / near 7px/mod / blur 1.3 | 100/91 |
| dark / 2x / far 4.5px/mod / blur 0.7 | 100/75 |
| dark / 2x / far 4.5px/mod / blur 1.3 | 100/40 |
| dark / 3x / near 7px/mod / blur 0.7 | 100/96 |
| dark / 3x / near 7px/mod / blur 1.3 | 100/95 |
| dark / 3x / far 4.5px/mod / blur 0.7 | 100/68 |
| dark / 3x / far 4.5px/mod / blur 1.3 | 100/45 |

Smallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):

| set | sampling | ZXing | OpenCV | both |
|---|---|---|---|---|
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | print300 | 25 | none | none |
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | phone | 25 | none | none |
| all single degradations | print300 | none | none | none |
| all single degradations | phone | none | none | none |
| all cells incl. combinations | print300 | none | none | none |
| all cells incl. combinations | phone | none | none | none |

Weakest cell: `4Q|it|print300|25|blur 0.50 mod` with opencv: 0 %.
