# First-screen density — Fretboard Trainer v0.57

## Method and limits

- First screen = viewport at scroll 0 (the app may auto-scroll at short heights; values are as the page stands after load). Controls = interactive elements (see touch.json) whose box, clipped by scroll containers, intersects the viewport; elements inside a clickable ancestor are not counted twice; neck/tap cells counted separately. Text items = elements owning a visible text node. Styles = distinct size x weight x color. Fill colors = distinct non-transparent background-color among elements > 8x8 px on screen (gradients counted separately). Areas from pixel masks: (a) the .neck scroll box; (b) union of head, tab bars, .vdesc, .bar rows, Filter panel and summary row above the neck; (c) the content column (viewport width minus 16 px each side) from the neck bottom (or controls bottom) to the end of the page or viewport. Rows above the neck = vertical clusters of control boxes.
- Headless Chrome on Linux (Inter); wrapping and therefore heights differ slightly on iOS/Android/macOS/Windows. Dark theme, first-run neck size, settings cleared.

## Controls in the first screen (excluding neck/tap cells) · neck top as % of viewport height

| view | phone-portrait | phone-landscape | ipad-portrait | ipad-landscape | laptop | projector |
|---|---|---|---|---|---|---|
| 1 Scale (default) | 19 · 70 % | 19 · 111.5 % | 43 · 36.9 % | 28 · 44.3 % | 22 · 42.3 % | 45 · 30.1 % |
| 2 Scale, Position All | 19 · 61.7 % | 21 · 111.5 % | 46 · 36.9 % | 31 · 44.3 % | 25 · 42.3 % | 48 · 30.1 % |
| 3 Scale, run chosen | 21 · 76.2 % | 21 · 111.5 % | 52 · 36.9 % | 33 · 44.3 % | 33 · 42.3 % | 54 · 30.1 % |
| 4 Scale, Filter open | 27 · 103.7 % | 19 · 170.1 % | 38 · 56.2 % | 29 · 60.3 % | 29 · 57.6 % | 52 · 41 % |
| 5 Scale, Positions list | 17 · 61.7 % | 19 · 111.5 % | 39 · 36.9 % | 28 · 44.3 % | 22 · 42.3 % | 41 · 30.1 % |
| 6 Chord Voicing (cards) | 19 · 50.1 % | 17 · 104.9 % | 42 · 34.7 % | 21 · 49.9 % | 21 · 47.5 % | 46 · 33.8 % |
| 7 Chord Voicing (rows) | 19 · 50.1 % | 17 · 104.9 % | 48 · 34.7 % | 21 · 49.9 % | 21 · 47.5 % | 49 · 33.8 % |
| 8 Chord All positions | 38 · 94.4 % | 35 · 144.9 % | 40 · 47.9 % | 40 · 59.1 % | 40 · 47.5 % | 40 · 33.8 % |
| 9 Chord In key | 25 · 76.9 % | 27 · 125.4 % | 37 · 41.4 % | 37 · 50.4 % | 37 · 47.5 % | 37 · 33.8 % |
| 10 Identify (empty) | 15 · 33.2 % | 14 · 68.5 % | 17 · 22.6 % | 17 · 32.6 % | 17 · 32.9 % | 17 · 23.4 % |
| 11 Identify, open C | 19 · 33.2 % | 14 · 68.5 % | 26 · 22.6 % | 25 · 32.6 % | 26 · 32.9 % | 27 · 23.4 % |
| 12 Modes | 16 · no neck | 13 · no neck | 27 · no neck | 27 · no neck | 27 · no neck | 27 · no neck |
| 13 Settings open | 32 · 70 % | 32 · 111.5 % | 56 · 36.9 % | 41 · 44.3 % | 35 · 42.3 % | 58 · 30.1 % |
| 14 Saved | 30 · no neck | 25 · no neck | 30 · no neck | 30 · no neck | 30 · no neck | 30 · no neck |
| 15 Help | 11 · no neck | 11 · no neck | 11 · no neck | 11 · no neck | 11 · no neck | 11 · no neck |
| 1 as loaded (phone-landscape; the app scrolls the neck block to the top) | – | 3 · 13.3 % | – | – | – | – |

## Full table

| size | view | controls | neck cells | controls above neck | rows above neck | text items (in neck) | words (outside neck) | styles s×w×c | fill colors / gradients | area neck % | area controls above % | area content below % | neck top % | neck fully on screen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| phone-portrait | 1 | 19 | 18 | 19 | 7 | 61 (31) | 85 (54) | 15 | 7 / 3 | 27.5 | 56.7 | 0.0 | 70.0 | False |
| phone-portrait | 2 | 19 | 18 | 19 | 7 | 64 (34) | 90 (56) | 19 | 7 / 3 | 35.1 | 49.1 | 0.0 | 61.7 | False |
| phone-portrait | 3 | 21 | 15 | 21 | 9 | 53 (20) | 82 (62) | 18 | 7 / 3 | 21.9 | 62.3 | 0.0 | 76.2 | False |
| phone-portrait | 4 | 27 | 0 | 27 | 9 | 43 (0) | 109 (109) | 11 | 6 / 0 | 0.0 | 84.2 | 0.0 | 103.7 | False |
| phone-portrait | 5 | 17 | 18 | 17 | 6 | 61 (34) | 85 (51) | 15 | 7 / 3 | 35.1 | 49.1 | 0.0 | 61.7 | False |
| phone-portrait | 6 | 19 | 0 | 15 | 5 | 61 (29) | 99 (70) | 18 | 6 / 1 | 36.3 | 37.7 | 9.5 | 50.1 | True |
| phone-portrait | 7 | 19 | 0 | 15 | 5 | 61 (29) | 99 (70) | 18 | 6 / 1 | 36.3 | 37.7 | 9.5 | 50.1 | True |
| phone-portrait | 8 | 38 | 2 | 38 | 11 | 58 (3) | 87 (84) | 15 | 7 / 2 | 5.1 | 78.4 | 0.0 | 94.4 | False |
| phone-portrait | 9 | 25 | 0 | 25 | 9 | 44 (12) | 74 (62) | 17 | 9 / 0 | 21.2 | 62.3 | 0.0 | 76.9 | False |
| phone-portrait | 10 | 15 | 30 | 9 | 3 | 31 (17) | 74 (57) | 13 | 6 / 0 | 30.2 | 20.2 | 28.9 | 33.2 | True |
| phone-portrait | 11 | 19 | 30 | 9 | 3 | 53 (22) | 96 (74) | 21 | 8 / 0 | 30.2 | 20.2 | 28.9 | 33.2 | True |
| phone-portrait | 12 | 16 | 0 | – | – | 72 (0) | 122 (122) | 19 | 6 / 0 | 0.0 | 28.2 | 58.0 | – | – |
| phone-portrait | 13 | 32 | 18 | 32 | 5 | 79 (31) | 124 (93) | 15 | 7 / 3 | 27.5 | 56.7 | 0.0 | 70.0 | False |
| phone-portrait | 14 | 30 | 0 | – | – | 38 (0) | 95 (95) | 6 | 5 / 0 | 0.0 | 9.6 | 79.6 | – | – |
| phone-portrait | 15 | 11 | 0 | – | – | 19 (0) | 341 (341) | 7 | 4 / 0 | 0.0 | 9.6 | 79.6 | – | – |
| phone-landscape | 1 | 19 | 0 | 19 | 5 | 29 (0) | 51 (51) | 10 | 5 / 0 | 0.0 | 80.9 | 0.0 | 111.5 | False |
| phone-landscape | 2 | 21 | 0 | 21 | 6 | 29 (0) | 51 (51) | 10 | 5 / 0 | 0.0 | 80.9 | 0.0 | 111.5 | False |
| phone-landscape | 3 | 21 | 0 | 21 | 6 | 29 (0) | 51 (51) | 10 | 5 / 0 | 0.0 | 80.9 | 0.0 | 111.5 | False |
| phone-landscape | 4 | 19 | 0 | 19 | 5 | 29 (0) | 51 (51) | 10 | 6 / 0 | 0.0 | 81.4 | 0.0 | 170.1 | False |
| phone-landscape | 5 | 19 | 0 | 19 | 5 | 29 (0) | 51 (51) | 10 | 5 / 0 | 0.0 | 80.9 | 0.0 | 111.5 | False |
| phone-landscape | 6 | 17 | 0 | 17 | 5 | 24 (0) | 44 (44) | 11 | 5 / 0 | 0.0 | 79.4 | 0.0 | 104.9 | False |
| phone-landscape | 7 | 17 | 0 | 17 | 5 | 24 (0) | 44 (44) | 11 | 5 / 0 | 0.0 | 79.4 | 0.0 | 104.9 | False |
| phone-landscape | 8 | 35 | 0 | 35 | 6 | 36 (0) | 59 (59) | 12 | 6 / 0 | 0.0 | 81.9 | 0.0 | 144.9 | False |
| phone-landscape | 9 | 27 | 0 | 27 | 6 | 31 (0) | 50 (50) | 11 | 6 / 0 | 0.0 | 81.9 | 0.0 | 125.4 | False |
| phone-landscape | 10 | 14 | 42 | 11 | 3 | 23 (6) | 60 (54) | 11 | 7 / 0 | 29.4 | 42.4 | 0.0 | 68.5 | False |
| phone-landscape | 11 | 14 | 42 | 11 | 3 | 26 (9) | 63 (54) | 13 | 8 / 0 | 29.4 | 42.4 | 0.0 | 68.5 | False |
| phone-landscape | 12 | 13 | 0 | – | – | 22 (0) | 60 (60) | 10 | 6 / 0 | 0.0 | 60.4 | 22.9 | – | – |
| phone-landscape | 13 | 32 | 0 | 32 | 6 | 44 (0) | 69 (69) | 10 | 6 / 0 | 0.0 | 80.9 | 0.0 | 111.5 | False |
| phone-landscape | 14 | 25 | 0 | – | – | 33 (0) | 80 (80) | 6 | 5 / 0 | 0.0 | 21.7 | 68.6 | – | – |
| phone-landscape | 15 | 11 | 0 | – | – | 18 (0) | 229 (229) | 7 | 4 / 0 | 0.0 | 21.7 | 68.6 | – | – |
| ipad-portrait | 1 | 43 | 42 | 19 | 5 | 157 (72) | 214 (142) | 19 | 8 / 5 | 27.2 | 29.7 | 33.5 | 36.9 | True |
| ipad-portrait | 2 | 46 | 48 | 21 | 6 | 167 (78) | 219 (141) | 24 | 9 / 5 | 27.2 | 29.7 | 33.5 | 36.9 | True |
| ipad-portrait | 3 | 52 | 42 | 21 | 6 | 166 (72) | 241 (169) | 25 | 8 / 3 | 27.2 | 29.7 | 33.5 | 36.9 | True |
| ipad-portrait | 4 | 38 | 48 | 29 | 7 | 141 (80) | 230 (150) | 16 | 8 / 5 | 27.2 | 47.7 | 14.8 | 56.2 | True |
| ipad-portrait | 5 | 39 | 48 | 19 | 5 | 162 (80) | 235 (155) | 19 | 8 / 5 | 27.2 | 29.7 | 33.5 | 36.9 | True |
| ipad-portrait | 6 | 42 | 0 | 17 | 5 | 141 (74) | 218 (144) | 21 | 8 / 1 | 27.2 | 27.1 | 35.6 | 34.7 | True |
| ipad-portrait | 7 | 48 | 0 | 17 | 5 | 144 (63) | 208 (145) | 21 | 8 / 1 | 27.2 | 27.1 | 35.6 | 34.7 | True |
| ipad-portrait | 8 | 40 | 29 | 40 | 8 | 120 (61) | 149 (88) | 17 | 8 / 5 | 27.2 | 39.8 | 22.9 | 47.9 | True |
| ipad-portrait | 9 | 37 | 0 | 28 | 7 | 112 (52) | 149 (97) | 22 | 9 / 1 | 25.4 | 33.6 | 30.9 | 41.4 | True |
| ipad-portrait | 10 | 17 | 84 | 11 | 3 | 44 (26) | 105 (79) | 14 | 7 / 0 | 23.5 | 14.0 | 50.1 | 22.6 | True |
| ipad-portrait | 11 | 26 | 84 | 11 | 3 | 143 (87) | 238 (151) | 26 | 13 / 0 | 23.5 | 14.0 | 50.1 | 22.6 | True |
| ipad-portrait | 12 | 27 | 0 | – | – | 190 (0) | 270 (270) | 19 | 8 / 0 | 0.0 | 20.0 | 71.9 | – | – |
| ipad-portrait | 13 | 56 | 42 | 32 | 6 | 175 (72) | 253 (181) | 19 | 8 / 5 | 27.2 | 29.7 | 33.5 | 36.9 | True |
| ipad-portrait | 14 | 30 | 0 | – | – | 39 (0) | 96 (96) | 6 | 5 / 0 | 0.0 | 7.2 | 87.0 | – | – |
| ipad-portrait | 15 | 11 | 0 | – | – | 35 (0) | 777 (777) | 7 | 4 / 0 | 0.0 | 7.2 | 87.0 | – | – |
| ipad-landscape | 1 | 28 | 55 | 19 | 4 | 129 (94) | 169 (75) | 15 | 7 / 5 | 44.6 | 34.8 | 9.6 | 44.3 | True |
| ipad-landscape | 2 | 31 | 55 | 21 | 5 | 128 (89) | 162 (73) | 21 | 8 / 5 | 44.6 | 34.8 | 9.6 | 44.3 | True |
| ipad-landscape | 3 | 33 | 55 | 21 | 5 | 153 (94) | 195 (101) | 22 | 7 / 3 | 44.6 | 34.8 | 9.6 | 44.3 | True |
| ipad-landscape | 4 | 29 | 55 | 29 | 5 | 135 (89) | 201 (112) | 16 | 8 / 5 | 38.7 | 49.4 | 0.0 | 60.3 | False |
| ipad-landscape | 5 | 28 | 55 | 19 | 4 | 129 (94) | 169 (75) | 15 | 7 / 5 | 44.6 | 34.8 | 9.6 | 44.3 | True |
| ipad-landscape | 6 | 21 | 0 | 17 | 5 | 105 (75) | 143 (68) | 18 | 7 / 1 | 44.6 | 39.5 | 4.2 | 49.9 | True |
| ipad-landscape | 7 | 21 | 0 | 17 | 5 | 105 (75) | 143 (68) | 18 | 7 / 1 | 44.6 | 39.5 | 4.2 | 49.9 | True |
| ipad-landscape | 8 | 40 | 34 | 40 | 7 | 127 (68) | 156 (88) | 17 | 8 / 5 | 39.7 | 48.5 | 0.0 | 59.1 | False |
| ipad-landscape | 9 | 37 | 0 | 28 | 6 | 116 (56) | 153 (97) | 22 | 9 / 1 | 42.0 | 40.0 | 6.3 | 50.4 | True |
| ipad-landscape | 10 | 17 | 132 | 11 | 3 | 52 (34) | 113 (79) | 14 | 7 / 0 | 34.6 | 20.4 | 30.3 | 32.6 | True |
| ipad-landscape | 11 | 25 | 132 | 11 | 3 | 83 (39) | 162 (123) | 21 | 8 / 0 | 34.6 | 20.4 | 30.3 | 32.6 | True |
| ipad-landscape | 12 | 27 | 0 | – | – | 182 (0) | 250 (250) | 19 | 7 / 0 | 0.0 | 29.1 | 62.1 | – | – |
| ipad-landscape | 13 | 41 | 55 | 30 | 5 | 147 (94) | 208 (114) | 15 | 7 / 5 | 44.6 | 34.8 | 9.6 | 44.3 | True |
| ipad-landscape | 14 | 30 | 0 | – | – | 39 (0) | 96 (96) | 6 | 5 / 0 | 0.0 | 10.4 | 84.0 | – | – |
| ipad-landscape | 15 | 11 | 0 | – | – | 26 (0) | 553 (553) | 7 | 4 / 0 | 0.0 | 10.4 | 84.0 | – | – |
| laptop | 1 | 22 | 55 | 19 | 4 | 129 (94) | 169 (75) | 15 | 7 / 5 | 47.8 | 32.4 | 8.5 | 42.3 | True |
| laptop | 2 | 25 | 55 | 21 | 5 | 128 (89) | 162 (73) | 21 | 8 / 5 | 47.8 | 32.4 | 8.5 | 42.3 | True |
| laptop | 3 | 33 | 55 | 21 | 5 | 153 (94) | 195 (101) | 22 | 7 / 3 | 47.8 | 32.4 | 8.5 | 42.3 | True |
| laptop | 4 | 29 | 55 | 29 | 5 | 135 (89) | 201 (112) | 16 | 8 / 5 | 41.5 | 46.3 | 0.0 | 57.6 | False |
| laptop | 5 | 22 | 55 | 19 | 4 | 129 (94) | 169 (75) | 15 | 7 / 5 | 47.8 | 32.4 | 8.5 | 42.3 | True |
| laptop | 6 | 21 | 0 | 17 | 5 | 105 (75) | 143 (68) | 18 | 7 / 1 | 47.8 | 36.7 | 3.4 | 47.5 | True |
| laptop | 7 | 21 | 0 | 17 | 5 | 105 (75) | 143 (68) | 18 | 7 / 1 | 47.8 | 36.7 | 3.4 | 47.5 | True |
| laptop | 8 | 40 | 34 | 40 | 6 | 132 (73) | 161 (88) | 17 | 8 / 5 | 47.8 | 36.7 | 3.4 | 47.5 | True |
| laptop | 9 | 37 | 0 | 28 | 6 | 109 (56) | 139 (83) | 21 | 9 / 0 | 45.0 | 36.7 | 6.2 | 47.5 | True |
| laptop | 10 | 17 | 132 | 11 | 3 | 52 (34) | 113 (79) | 14 | 7 / 0 | 31.2 | 20.1 | 33.7 | 32.9 | True |
| laptop | 11 | 26 | 132 | 11 | 3 | 85 (39) | 167 (128) | 21 | 8 / 0 | 31.2 | 20.1 | 33.7 | 32.9 | True |
| laptop | 12 | 27 | 0 | – | – | 182 (0) | 250 (250) | 19 | 7 / 0 | 0.0 | 28.1 | 62.9 | – | – |
| laptop | 13 | 35 | 55 | 30 | 5 | 147 (94) | 208 (114) | 15 | 7 / 5 | 47.8 | 32.4 | 8.5 | 42.3 | True |
| laptop | 14 | 30 | 0 | – | – | 39 (0) | 96 (96) | 6 | 5 / 0 | 0.0 | 11.2 | 83.4 | – | – |
| laptop | 15 | 11 | 0 | – | – | 26 (0) | 553 (553) | 7 | 4 / 0 | 0.0 | 11.2 | 83.4 | – | – |
| projector | 1 | 45 | 55 | 19 | 4 | 197 (94) | 261 (167) | 19 | 8 / 5 | 34.2 | 23.2 | 34.5 | 30.1 | True |
| projector | 2 | 48 | 55 | 21 | 5 | 196 (89) | 254 (165) | 24 | 9 / 5 | 34.2 | 23.2 | 34.5 | 30.1 | True |
| projector | 3 | 54 | 55 | 21 | 5 | 204 (94) | 286 (192) | 25 | 8 / 3 | 34.2 | 23.2 | 34.5 | 30.1 | True |
| projector | 4 | 52 | 55 | 29 | 5 | 187 (94) | 284 (190) | 20 | 8 / 5 | 34.2 | 33.1 | 23.9 | 41.0 | True |
| projector | 5 | 41 | 55 | 19 | 4 | 190 (94) | 271 (177) | 19 | 8 / 5 | 34.2 | 23.2 | 34.5 | 30.1 | True |
| projector | 6 | 46 | 0 | 17 | 5 | 186 (111) | 283 (172) | 21 | 8 / 1 | 34.2 | 26.3 | 30.9 | 33.8 | True |
| projector | 7 | 49 | 0 | 17 | 5 | 163 (75) | 235 (160) | 21 | 8 / 1 | 34.2 | 26.3 | 30.9 | 33.8 | True |
| projector | 8 | 40 | 34 | 40 | 6 | 132 (73) | 161 (88) | 17 | 8 / 5 | 34.2 | 26.3 | 30.9 | 33.8 | True |
| projector | 9 | 37 | 0 | 28 | 6 | 116 (56) | 153 (97) | 22 | 9 / 1 | 32.2 | 26.3 | 32.9 | 33.8 | True |
| projector | 10 | 17 | 132 | 11 | 3 | 52 (34) | 113 (79) | 14 | 7 / 0 | 22.5 | 14.4 | 52.5 | 23.4 | True |
| projector | 11 | 27 | 132 | 11 | 3 | 190 (125) | 307 (182) | 26 | 13 / 0 | 22.5 | 14.4 | 52.5 | 23.4 | True |
| projector | 12 | 27 | 0 | – | – | 182 (0) | 250 (250) | 19 | 7 / 0 | 0.0 | 20.1 | 73.5 | – | – |
| projector | 13 | 58 | 55 | 30 | 5 | 215 (94) | 300 (206) | 19 | 8 / 5 | 34.2 | 23.2 | 34.5 | 30.1 | True |
| projector | 14 | 30 | 0 | – | – | 39 (0) | 96 (96) | 6 | 5 / 0 | 0.0 | 8.0 | 88.1 | – | – |
| projector | 15 | 11 | 0 | – | – | 33 (0) | 707 (707) | 7 | 4 / 0 | 0.0 | 8.0 | 88.1 | – | – |
| phone-landscape | 1_asloaded | 3 | 55 | 0 | 0 | 100 (94) | 118 (24) | 8 | 4 / 5 | 73.5 | 10.9 | 9.9 | 13.3 | True |

## Default first-run view on phone-portrait (what a first-time student meets)

- 19 controls in the first screen, all above the neck, in 7 rows; 18 tappable neck cells; 61 text items, 85 words (54 outside the neck); 15 text styles; 7 fill colors + 3 gradient fills.
- Neck top at y = 591 px = 70.0 % of 844; neck bottom 925 px (the six strings end at ≈ 837 px; fret numbers and the position ruler are below the fold). Areas: neck 27.5 %, controls above 56.7 %, content below 0.0 %.

Reading order above the neck (top to bottom, left to right):

| # | y | kind | caption | current value / text |
|---|---|---|---|---|
| 1 | 16 | button |  | Settings |
| 2 | 16 | button |  | Saved |
| 3 | 16 | button |  | Copy link |
| 4 | 16 | button |  | Help |
| 5 | 24 | h1.text-xl |  | Fretboard Trainer |
| 6 | 68 | tab |  | Scale — selected |
| 7 | 68 | tab |  | Chord |
| 8 | 68 | tab |  | Identify |
| 9 | 68 | tab |  | Modes |
| 10 | 118 | p.vdesc |  | One scale or mode across the neck, with its runs and CAGED positions listed below. |
| 11 | 184 | radio group (2 options) | Key | Major (options: Major | Minor) |
| 12 | 186 | select (12 options) | Key | C |
| 13 | 258 | select (12 options) | Scale | Pentatonic |
| 14 | 341 | select (4 options) | Frets | 7-fret window |
| 15 | 341 | button | Frets | ‹ — disabled |
| 16 | 341 | button | Frets | › |
| 17 | 411 | radio group (2 options) | Dot color | CAGED (options: CAGED | Neutral) |
| 18 | 415 | select (3 options) | Labels | Degrees |
| 19 | 485 | button | Filter | Strings · Highlight · Other notes▾ |
| 20 | 551 | span.text-sm |  | C major pentatonic |
