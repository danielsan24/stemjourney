| candidate | modules (with quiet zone) | module mm at 25 / 35 / 50 mm | EC capacity | mean success ZXing, all cells | mean success OpenCV, all cells | ZXing, harsh cells only | OpenCV, harsh cells only |
|---|---|---|---|---|---|---|---|
| v3-L | 37 | 0.676 / 0.946 / 1.351 | 7 % | 91.0 % | 67.0 % | 82.0 % | 38.8 % |
| v4-L | 41 | 0.610 / 0.854 / 1.220 | 7 % | 91.4 % | 66.3 % | 82.8 % | 40.0 % |
| v4-M | 41 | 0.610 / 0.854 / 1.220 | 15 % | 92.6 % | 68.6 % | 85.3 % | 42.9 % |
| v4-Q | 41 | 0.610 / 0.854 / 1.220 | 25 % | 93.4 % | 69.1 % | 86.8 % | 44.0 % |

### Candidate version 3, level L (37 modules with quiet zone; module size at 25/35/50 mm: 0.676 / 0.946 / 1.351 mm)

Cells are `ZXing % / OpenCV %` over 40 trials (code `it`). Print size = side of the code including its quiet zone.

| degradation | print300 25mm | print300 35mm | print300 50mm | phone 25mm | phone 35mm | phone 50mm | fill20 |
|---|---|---|---|---|---|---|---|
| clean | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| blur 0.20 mod | 100/100 | 100/100 | 100/100 | 100/80 | 100/97 | 100/100 | 100/95 |
| blur 0.35 mod | 100/45 | 100/97 | 100/100 | 100/0 | 100/7 | 100/30 | 100/5 |
| blur 0.50 mod | 82/0 | 100/0 | 85/32 | 0/0 | 5/0 | 57/0 | 7/0 |
| contrast 4:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| contrast 2:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| noise sd 15 | 100/95 | 100/100 | 100/92 | 100/15 | 100/67 | 100/82 | 100/67 |
| noise sd 35 | 100/97 | 100/75 | 100/97 | 97/10 | 100/55 | 100/70 | 100/45 |
| tilt 30 deg in plane | 100/100 | 100/95 | 100/87 | 100/100 | 100/100 | 100/100 | 100/100 |
| perspective 30 deg | 100/100 | 100/100 | 100/100 | 100/95 | 100/100 | 100/100 | 100/100 |
| dim light | 100/85 | 100/77 | 100/65 | 95/7 | 100/42 | 100/82 | 100/30 |
| combo A: tilt30+blur.35+noise15 | 100/25 | 100/22 | 100/10 | 95/0 | 100/0 | 100/10 | 97/0 |
| combo B: persp30+contrast4+blur.20 | 100/100 | 100/100 | 100/100 | 100/75 | 100/100 | 100/100 | 100/92 |
| combo C: persp30+dim+blur.35 | 15/0 | 82/7 | 97/0 | 0/0 | 0/0 | 2/0 | 0/0 |

Screen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):

| screen cell | result |
|---|---|
| light / 1x / near 7px/mod / blur 0.7 | 100/97 |
| light / 1x / near 7px/mod / blur 1.3 | 100/100 |
| light / 1x / far 4.5px/mod / blur 0.7 | 100/85 |
| light / 1x / far 4.5px/mod / blur 1.3 | 100/30 |
| light / 2x / near 7px/mod / blur 0.7 | 100/95 |
| light / 2x / near 7px/mod / blur 1.3 | 100/97 |
| light / 2x / far 4.5px/mod / blur 0.7 | 100/87 |
| light / 2x / far 4.5px/mod / blur 1.3 | 100/32 |
| light / 3x / near 7px/mod / blur 0.7 | 100/95 |
| light / 3x / near 7px/mod / blur 1.3 | 100/92 |
| light / 3x / far 4.5px/mod / blur 0.7 | 100/85 |
| light / 3x / far 4.5px/mod / blur 1.3 | 100/15 |
| dark / 1x / near 7px/mod / blur 0.7 | 100/90 |
| dark / 1x / near 7px/mod / blur 1.3 | 100/85 |
| dark / 1x / far 4.5px/mod / blur 0.7 | 100/72 |
| dark / 1x / far 4.5px/mod / blur 1.3 | 100/25 |
| dark / 2x / near 7px/mod / blur 0.7 | 100/97 |
| dark / 2x / near 7px/mod / blur 1.3 | 100/100 |
| dark / 2x / far 4.5px/mod / blur 0.7 | 100/75 |
| dark / 2x / far 4.5px/mod / blur 1.3 | 100/25 |
| dark / 3x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 3x / near 7px/mod / blur 1.3 | 100/90 |
| dark / 3x / far 4.5px/mod / blur 0.7 | 100/72 |
| dark / 3x / far 4.5px/mod / blur 1.3 | 100/25 |

Smallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):

| set | sampling | ZXing | OpenCV | both |
|---|---|---|---|---|
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | print300 | 25 | none | none |
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | phone | 25 | none | none |
| all single degradations | print300 | 35 | none | none |
| all single degradations | phone | none | none | none |
| all cells incl. combinations | print300 | none | none | none |
| all cells incl. combinations | phone | none | none | none |

Weakest cell: `3L|it|phone|25|blur 0.35 mod` with opencv: 0 %.


### Candidate version 4, level L (41 modules with quiet zone; module size at 25/35/50 mm: 0.610 / 0.854 / 1.220 mm)

Cells are `ZXing % / OpenCV %` over 40 trials (code `it`). Print size = side of the code including its quiet zone.

| degradation | print300 25mm | print300 35mm | print300 50mm | phone 25mm | phone 35mm | phone 50mm | fill20 |
|---|---|---|---|---|---|---|---|
| clean | 100/100 | 100/100 | 100/100 | 100/92 | 100/100 | 100/100 | 100/100 |
| blur 0.20 mod | 100/100 | 100/100 | 100/100 | 100/42 | 100/100 | 100/97 | 100/95 |
| blur 0.35 mod | 100/87 | 100/100 | 100/100 | 100/0 | 100/0 | 100/55 | 100/0 |
| blur 0.50 mod | 100/0 | 100/0 | 92/80 | 0/0 | 0/0 | 92/0 | 0/0 |
| contrast 4:1 | 100/100 | 100/100 | 100/100 | 100/92 | 100/100 | 100/100 | 100/100 |
| contrast 2:1 | 100/100 | 100/100 | 100/100 | 100/90 | 100/100 | 100/100 | 100/100 |
| noise sd 15 | 100/97 | 100/100 | 100/100 | 100/25 | 100/52 | 100/67 | 100/42 |
| noise sd 35 | 100/85 | 100/87 | 100/90 | 100/10 | 100/45 | 100/67 | 100/30 |
| tilt 30 deg in plane | 100/95 | 100/87 | 100/87 | 100/95 | 100/100 | 100/100 | 100/100 |
| perspective 30 deg | 100/100 | 100/100 | 100/100 | 100/85 | 100/100 | 100/100 | 100/92 |
| dim light | 100/92 | 100/90 | 100/85 | 92/2 | 100/25 | 100/60 | 100/15 |
| combo A: tilt30+blur.35+noise15 | 100/60 | 100/55 | 100/20 | 92/0 | 97/0 | 100/17 | 97/0 |
| combo B: persp30+contrast4+blur.20 | 100/100 | 100/100 | 100/100 | 100/20 | 100/95 | 100/100 | 100/82 |
| combo C: persp30+dim+blur.35 | 5/0 | 87/2 | 100/0 | 0/0 | 0/0 | 0/0 | 0/0 |

Screen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):

| screen cell | result |
|---|---|
| light / 1x / near 7px/mod / blur 0.7 | 100/100 |
| light / 1x / near 7px/mod / blur 1.3 | 100/95 |
| light / 1x / far 4.5px/mod / blur 0.7 | 100/87 |
| light / 1x / far 4.5px/mod / blur 1.3 | 100/32 |
| light / 2x / near 7px/mod / blur 0.7 | 100/95 |
| light / 2x / near 7px/mod / blur 1.3 | 100/97 |
| light / 2x / far 4.5px/mod / blur 0.7 | 100/77 |
| light / 2x / far 4.5px/mod / blur 1.3 | 100/32 |
| light / 3x / near 7px/mod / blur 0.7 | 100/100 |
| light / 3x / near 7px/mod / blur 1.3 | 100/95 |
| light / 3x / far 4.5px/mod / blur 0.7 | 100/82 |
| light / 3x / far 4.5px/mod / blur 1.3 | 100/30 |
| dark / 1x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 1x / near 7px/mod / blur 1.3 | 100/90 |
| dark / 1x / far 4.5px/mod / blur 0.7 | 100/67 |
| dark / 1x / far 4.5px/mod / blur 1.3 | 100/37 |
| dark / 2x / near 7px/mod / blur 0.7 | 100/97 |
| dark / 2x / near 7px/mod / blur 1.3 | 100/90 |
| dark / 2x / far 4.5px/mod / blur 0.7 | 100/70 |
| dark / 2x / far 4.5px/mod / blur 1.3 | 100/45 |
| dark / 3x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 3x / near 7px/mod / blur 1.3 | 100/92 |
| dark / 3x / far 4.5px/mod / blur 0.7 | 100/80 |
| dark / 3x / far 4.5px/mod / blur 1.3 | 100/35 |

Smallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):

| set | sampling | ZXing | OpenCV | both |
|---|---|---|---|---|
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | print300 | 25 | none | none |
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | phone | 25 | none | none |
| all single degradations | print300 | 25 | none | none |
| all single degradations | phone | none | none | none |
| all cells incl. combinations | print300 | none | none | none |
| all cells incl. combinations | phone | none | none | none |

Weakest cell: `4L|it|phone|25|blur 0.35 mod` with opencv: 0 %.


### Candidate version 4, level M (41 modules with quiet zone; module size at 25/35/50 mm: 0.610 / 0.854 / 1.220 mm)

Cells are `ZXing % / OpenCV %` over 40 trials (code `it`). Print size = side of the code including its quiet zone.

| degradation | print300 25mm | print300 35mm | print300 50mm | phone 25mm | phone 35mm | phone 50mm | fill20 |
|---|---|---|---|---|---|---|---|
| clean | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| blur 0.20 mod | 100/97 | 100/100 | 100/100 | 100/85 | 100/97 | 100/100 | 100/92 |
| blur 0.35 mod | 100/100 | 100/100 | 100/100 | 100/0 | 100/40 | 100/80 | 100/15 |
| blur 0.50 mod | 97/0 | 100/0 | 100/80 | 0/0 | 65/0 | 92/0 | 42/0 |
| contrast 4:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| contrast 2:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| noise sd 15 | 100/100 | 100/100 | 100/97 | 100/32 | 100/57 | 100/72 | 100/42 |
| noise sd 35 | 100/95 | 100/95 | 100/85 | 100/10 | 100/47 | 100/67 | 100/37 |
| tilt 30 deg in plane | 100/95 | 100/92 | 100/92 | 100/100 | 100/100 | 100/95 | 100/100 |
| perspective 30 deg | 100/100 | 100/100 | 100/100 | 100/80 | 100/100 | 100/100 | 100/95 |
| dim light | 100/90 | 100/90 | 100/87 | 92/0 | 97/15 | 100/45 | 100/25 |
| combo A: tilt30+blur.35+noise15 | 97/55 | 100/62 | 100/10 | 95/0 | 97/2 | 100/15 | 97/0 |
| combo B: persp30+contrast4+blur.20 | 100/100 | 100/100 | 100/100 | 100/65 | 100/97 | 100/100 | 100/90 |
| combo C: persp30+dim+blur.35 | 7/0 | 87/0 | 100/0 | 0/0 | 0/0 | 7/0 | 0/0 |

Screen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):

| screen cell | result |
|---|---|
| light / 1x / near 7px/mod / blur 0.7 | 100/92 |
| light / 1x / near 7px/mod / blur 1.3 | 100/90 |
| light / 1x / far 4.5px/mod / blur 0.7 | 100/87 |
| light / 1x / far 4.5px/mod / blur 1.3 | 100/35 |
| light / 2x / near 7px/mod / blur 0.7 | 100/97 |
| light / 2x / near 7px/mod / blur 1.3 | 100/100 |
| light / 2x / far 4.5px/mod / blur 0.7 | 100/90 |
| light / 2x / far 4.5px/mod / blur 1.3 | 100/17 |
| light / 3x / near 7px/mod / blur 0.7 | 100/95 |
| light / 3x / near 7px/mod / blur 1.3 | 100/100 |
| light / 3x / far 4.5px/mod / blur 0.7 | 100/85 |
| light / 3x / far 4.5px/mod / blur 1.3 | 100/25 |
| dark / 1x / near 7px/mod / blur 0.7 | 100/97 |
| dark / 1x / near 7px/mod / blur 1.3 | 100/85 |
| dark / 1x / far 4.5px/mod / blur 0.7 | 100/67 |
| dark / 1x / far 4.5px/mod / blur 1.3 | 100/37 |
| dark / 2x / near 7px/mod / blur 0.7 | 100/97 |
| dark / 2x / near 7px/mod / blur 1.3 | 100/90 |
| dark / 2x / far 4.5px/mod / blur 0.7 | 100/72 |
| dark / 2x / far 4.5px/mod / blur 1.3 | 100/32 |
| dark / 3x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 3x / near 7px/mod / blur 1.3 | 100/97 |
| dark / 3x / far 4.5px/mod / blur 0.7 | 100/65 |
| dark / 3x / far 4.5px/mod / blur 1.3 | 100/35 |

Smallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):

| set | sampling | ZXing | OpenCV | both |
|---|---|---|---|---|
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | print300 | 25 | none | none |
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | phone | 25 | none | none |
| all single degradations | print300 | 35 | none | none |
| all single degradations | phone | none | none | none |
| all cells incl. combinations | print300 | 50 | none | none |
| all cells incl. combinations | phone | none | none | none |

Weakest cell: `4M|it|phone|25|blur 0.35 mod` with opencv: 0 %.


### Candidate version 4, level Q (41 modules with quiet zone; module size at 25/35/50 mm: 0.610 / 0.854 / 1.220 mm)

Cells are `ZXing % / OpenCV %` over 40 trials (code `it`). Print size = side of the code including its quiet zone.

| degradation | print300 25mm | print300 35mm | print300 50mm | phone 25mm | phone 35mm | phone 50mm | fill20 |
|---|---|---|---|---|---|---|---|
| clean | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| blur 0.20 mod | 100/100 | 100/100 | 100/100 | 100/85 | 100/100 | 100/100 | 100/100 |
| blur 0.35 mod | 100/100 | 100/100 | 100/100 | 100/2 | 100/62 | 100/80 | 100/40 |
| blur 0.50 mod | 97/0 | 100/0 | 100/87 | 0/0 | 97/0 | 100/0 | 75/0 |
| contrast 4:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| contrast 2:1 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 | 100/100 |
| noise sd 15 | 100/97 | 100/100 | 100/100 | 100/10 | 100/37 | 100/85 | 100/37 |
| noise sd 35 | 100/90 | 100/87 | 100/92 | 95/7 | 97/32 | 100/52 | 100/22 |
| tilt 30 deg in plane | 100/95 | 100/100 | 100/97 | 100/90 | 100/100 | 100/100 | 100/100 |
| perspective 30 deg | 100/100 | 100/100 | 100/100 | 100/80 | 100/100 | 100/100 | 100/97 |
| dim light | 100/92 | 100/95 | 100/70 | 95/0 | 100/35 | 100/70 | 100/32 |
| combo A: tilt30+blur.35+noise15 | 100/62 | 100/52 | 100/12 | 97/0 | 97/0 | 97/17 | 92/0 |
| combo B: persp30+contrast4+blur.20 | 100/100 | 100/100 | 100/100 | 100/60 | 100/100 | 100/100 | 100/92 |
| combo C: persp30+dim+blur.35 | 22/0 | 85/0 | 100/5 | 0/0 | 0/0 | 2/0 | 0/0 |

Screen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):

| screen cell | result |
|---|---|
| light / 1x / near 7px/mod / blur 0.7 | 100/100 |
| light / 1x / near 7px/mod / blur 1.3 | 100/97 |
| light / 1x / far 4.5px/mod / blur 0.7 | 100/77 |
| light / 1x / far 4.5px/mod / blur 1.3 | 100/25 |
| light / 2x / near 7px/mod / blur 0.7 | 100/97 |
| light / 2x / near 7px/mod / blur 1.3 | 100/97 |
| light / 2x / far 4.5px/mod / blur 0.7 | 100/82 |
| light / 2x / far 4.5px/mod / blur 1.3 | 100/32 |
| light / 3x / near 7px/mod / blur 0.7 | 100/100 |
| light / 3x / near 7px/mod / blur 1.3 | 100/97 |
| light / 3x / far 4.5px/mod / blur 0.7 | 100/90 |
| light / 3x / far 4.5px/mod / blur 1.3 | 100/25 |
| dark / 1x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 1x / near 7px/mod / blur 1.3 | 100/87 |
| dark / 1x / far 4.5px/mod / blur 0.7 | 100/75 |
| dark / 1x / far 4.5px/mod / blur 1.3 | 100/27 |
| dark / 2x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 2x / near 7px/mod / blur 1.3 | 100/90 |
| dark / 2x / far 4.5px/mod / blur 0.7 | 100/70 |
| dark / 2x / far 4.5px/mod / blur 1.3 | 100/35 |
| dark / 3x / near 7px/mod / blur 0.7 | 100/95 |
| dark / 3x / near 7px/mod / blur 1.3 | 100/95 |
| dark / 3x / far 4.5px/mod / blur 0.7 | 100/60 |
| dark / 3x / far 4.5px/mod / blur 1.3 | 100/40 |

Smallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):

| set | sampling | ZXing | OpenCV | both |
|---|---|---|---|---|
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | print300 | 25 | 35 | 35 |
| mild set (clean, blur 0.20 mod, contrast 4:1, contrast 2:1, noise sd 15, tilt 30 deg in plane, perspective 30 deg) | phone | 25 | none | none |
| all single degradations | print300 | 35 | none | none |
| all single degradations | phone | 50 | none | none |
| all cells incl. combinations | print300 | 50 | none | none |
| all cells incl. combinations | phone | none | none | none |

Weakest cell: `4Q|it|print300|25|blur 0.50 mod` with opencv: 0 %.
