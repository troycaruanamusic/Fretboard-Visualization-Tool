# CVD simulation and color differences — Fretboard Trainer v0.57

Method: Machado, Oliveira & Fernandes (2009) dichromacy matrices at severity 1.0, applied in linear sRGB (functions copied from the repo’s `cvd_option.py`); difference = CIEDE2000 (ΔE00) in CIELAB (D65); grayscale = WCAG relative luminance Y as a gray. Colors are the browser’s computed token values per theme (Stage inherits Dark’s CAGED set; the Color-safe `cb` set is one set for all themes). Simulation only: no color-blind person has judged these; severity 1.0 is the worst case (most people with CVD are anomalous trichromats and see more difference). Reading: ΔE00 < 10 = hard to tell apart at marker size; < 20 = noticeable but weak (the thresholds used in the repo’s earlier reviews: judgments, not standards). Adjacent pairs (meet in split markers and side by side on the neck) are marked ●.

## A. CAGED pairs

### Minimum ΔE00 per theme × palette × vision

| theme | palette | vision | min any pair | min adjacent pair | pairs < 10 | pairs < 20 |
|---|---|---|---|---|---|---|
| dark | std | normal | C–A 21.6 | C–A 21.6 | 0 | 0 |
| dark | std | deutan | A–G **7.0** | A–G **7.0** | 3 | 6 |
| dark | std | protan | A–D **8.7** | A–G *11.0* | 1 | 5 |
| dark | std | tritan | E–D **8.8** | E–D **8.8** | 2 | 3 |
| dark | cb | normal | A–G 26.9 | A–G 26.9 | 0 | 0 |
| dark | cb | deutan | C–D *19.6* | C–D *19.6* | 0 | 2 |
| dark | cb | protan | A–G *19.3* | A–G *19.3* | 0 | 1 |
| dark | cb | tritan | E–D *14.4* | E–D *14.4* | 0 | 4 |
| stage | std | normal | C–A 21.6 | C–A 21.6 | 0 | 0 |
| stage | std | deutan | A–G **7.0** | A–G **7.0** | 3 | 6 |
| stage | std | protan | A–D **8.7** | A–G *11.0* | 1 | 5 |
| stage | std | tritan | E–D **8.8** | E–D **8.8** | 2 | 3 |
| stage | cb | normal | A–G 26.9 | A–G 26.9 | 0 | 0 |
| stage | cb | deutan | C–D *19.6* | C–D *19.6* | 0 | 2 |
| stage | cb | protan | A–G *19.3* | A–G *19.3* | 0 | 1 |
| stage | cb | tritan | E–D *14.4* | E–D *14.4* | 0 | 4 |
| light | std | normal | A–G 20.4 | A–G 20.4 | 0 | 0 |
| light | std | deutan | C–D **3.5** | C–D **3.5** | 3 | 6 |
| light | std | protan | A–D **7.1** | A–G **7.9** | 2 | 5 |
| light | std | tritan | C–A **6.8** | C–A **6.8** | 2 | 4 |
| light | cb | normal | A–G 26.9 | A–G 26.9 | 0 | 0 |
| light | cb | deutan | C–D *19.6* | C–D *19.6* | 0 | 2 |
| light | cb | protan | A–G *19.3* | A–G *19.3* | 0 | 1 |
| light | cb | tritan | E–D *14.4* | E–D *14.4* | 0 | 4 |
| contrast | std | normal | A–G 23.8 | A–G 23.8 | 0 | 0 |
| contrast | std | deutan | C–D **5.2** | C–D **5.2** | 2 | 6 |
| contrast | std | protan | A–D **5.8** | A–G *12.6* | 1 | 4 |
| contrast | std | tritan | C–A *12.5* | C–A *12.5* | 0 | 3 |
| contrast | cb | normal | A–G 26.9 | A–G 26.9 | 0 | 0 |
| contrast | cb | deutan | C–D *19.6* | C–D *19.6* | 0 | 2 |
| contrast | cb | protan | A–G *19.3* | A–G *19.3* | 0 | 1 |
| contrast | cb | tritan | E–D *14.4* | E–D *14.4* | 0 | 4 |

Bold = under 10; italic = under 20.

### All 10 pairs

#### dark · std — C #E5766B, A #E9A15C, G #DDD05A, E #7FA8E6, D #7CC68D

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 21.6 | **9.3** | *14.7* | **9.4** |
| C–G |  | 43.6 | *16.0* | 25.0 | 23.6 |
| C–E |  | 39.5 | 42.5 | 36.6 | 61.7 |
| C–D | ● | 55.1 | **7.8** | *16.0* | 57.1 |
| A–G | ● | 22.4 | **7.0** | *11.0* | *15.2* |
| A–E |  | 43.2 | 48.9 | 45.8 | 56.6 |
| A–D |  | 38.0 | *11.6* | **8.7** | 50.1 |
| G–E | ● | 56.5 | 52.4 | 51.1 | 37.1 |
| G–D |  | 23.3 | *16.0* | *12.7* | 37.3 |
| E–D | ● | 40.0 | 37.2 | 39.6 | **8.8** |

Seen as: deutan: #AC9F69 #C9B75D #E5D060 #85A2E5 #BBB390; protan: #90886A #B8A756 #E1CA4D #91ACE9 #C7BA8A; tritan: #F96574 #FC9191 #ECC3B6 #57B5BE #70C4B7

#### dark · cb — C #E57697, A #FFC08B, G #9E9001, E #6B9CF9, D #6FDDDC

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 33.1 | 20.1 | 31.0 | *15.8* |
| C–G |  | 52.1 | 21.9 | 33.4 | *17.9* |
| C–E |  | 36.1 | 32.6 | 20.0 | 68.3 |
| C–D | ● | 58.8 | *19.6* | 20.3 | 65.2 |
| A–G | ● | 26.9 | *19.6* | *19.3* | *18.8* |
| A–E |  | 45.9 | 52.9 | 48.0 | 59.0 |
| A–D |  | 38.9 | 32.5 | 24.4 | 50.8 |
| G–E | ● | 57.8 | 57.1 | 56.3 | 37.6 |
| G–D |  | 40.2 | 40.9 | 37.3 | 43.6 |
| E–D | ● | 31.0 | 20.6 | 23.6 | *14.4* |

Seen as: deutan: #A4A195 #E2D28C #A39116 #6397F7 #BEC6DD; protan: #888C98 #D3C487 #9F8B00 #75A4FD #D1D4DC; tritan: #F56D82 #FFB3B2 #AB857A #00B1BF #22E3DC

#### stage · std — C #E5766B, A #E9A15C, G #DDD05A, E #7FA8E6, D #7CC68D

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 21.6 | **9.3** | *14.7* | **9.4** |
| C–G |  | 43.6 | *16.0* | 25.0 | 23.6 |
| C–E |  | 39.5 | 42.5 | 36.6 | 61.7 |
| C–D | ● | 55.1 | **7.8** | *16.0* | 57.1 |
| A–G | ● | 22.4 | **7.0** | *11.0* | *15.2* |
| A–E |  | 43.2 | 48.9 | 45.8 | 56.6 |
| A–D |  | 38.0 | *11.6* | **8.7** | 50.1 |
| G–E | ● | 56.5 | 52.4 | 51.1 | 37.1 |
| G–D |  | 23.3 | *16.0* | *12.7* | 37.3 |
| E–D | ● | 40.0 | 37.2 | 39.6 | **8.8** |

Seen as: deutan: #AC9F69 #C9B75D #E5D060 #85A2E5 #BBB390; protan: #90886A #B8A756 #E1CA4D #91ACE9 #C7BA8A; tritan: #F96574 #FC9191 #ECC3B6 #57B5BE #70C4B7

#### stage · cb — C #E57697, A #FFC08B, G #9E9001, E #6B9CF9, D #6FDDDC

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 33.1 | 20.1 | 31.0 | *15.8* |
| C–G |  | 52.1 | 21.9 | 33.4 | *17.9* |
| C–E |  | 36.1 | 32.6 | 20.0 | 68.3 |
| C–D | ● | 58.8 | *19.6* | 20.3 | 65.2 |
| A–G | ● | 26.9 | *19.6* | *19.3* | *18.8* |
| A–E |  | 45.9 | 52.9 | 48.0 | 59.0 |
| A–D |  | 38.9 | 32.5 | 24.4 | 50.8 |
| G–E | ● | 57.8 | 57.1 | 56.3 | 37.6 |
| G–D |  | 40.2 | 40.9 | 37.3 | 43.6 |
| E–D | ● | 31.0 | 20.6 | 23.6 | *14.4* |

Seen as: deutan: #A4A195 #E2D28C #A39116 #6397F7 #BEC6DD; protan: #888C98 #D3C487 #9F8B00 #75A4FD #D1D4DC; tritan: #F56D82 #FFB3B2 #AB857A #00B1BF #22E3DC

#### light · std — C #DC6A5F, A #D98A3A, G #BFA91E, E #6690D8, D #4FA864

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 21.6 | **8.8** | *14.6* | **6.8** |
| C–G |  | 41.0 | *12.4* | 21.7 | *18.2* |
| C–E |  | 39.8 | 45.3 | 38.3 | 65.6 |
| C–D | ● | 58.4 | **3.5** | *12.4* | 60.0 |
| A–G | ● | 20.4 | **3.7** | **7.9** | *12.4* |
| A–E |  | 46.4 | 53.1 | 50.1 | 61.2 |
| A–D |  | 42.0 | *12.2* | **7.1** | 54.5 |
| G–E | ● | 54.3 | 55.6 | 54.2 | 39.3 |
| G–D |  | 26.9 | *15.5* | *11.5* | 41.1 |
| E–D | ● | 44.5 | 41.7 | 44.4 | **9.5** |

Seen as: deutan: #A2965D #B5A33B #C0AC2A #668BD6 #9D9368; protan: #867D5D #A39130 #BBA400 #7495DB #A99B5F; tritan: #EF5768 #ED7879 #CF9C90 #29A0AA #3CA597

#### light · cb — C #E57697, A #FFC08B, G #9E9001, E #6B9CF9, D #6FDDDC

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 33.1 | 20.1 | 31.0 | *15.8* |
| C–G |  | 52.1 | 21.9 | 33.4 | *17.9* |
| C–E |  | 36.1 | 32.6 | 20.0 | 68.3 |
| C–D | ● | 58.8 | *19.6* | 20.3 | 65.2 |
| A–G | ● | 26.9 | *19.6* | *19.3* | *18.8* |
| A–E |  | 45.9 | 52.9 | 48.0 | 59.0 |
| A–D |  | 38.9 | 32.5 | 24.4 | 50.8 |
| G–E | ● | 57.8 | 57.1 | 56.3 | 37.6 |
| G–D |  | 40.2 | 40.9 | 37.3 | 43.6 |
| E–D | ● | 31.0 | 20.6 | 23.6 | *14.4* |

Seen as: deutan: #A4A195 #E2D28C #A39116 #6397F7 #BEC6DD; protan: #888C98 #D3C487 #9F8B00 #75A4FD #D1D4DC; tritan: #F56D82 #FFB3B2 #AB857A #00B1BF #22E3DC

#### contrast · std — C #E5483A, A #F08A00, G #E2C400, E #4A86E8, D #2FAE4E

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 26.2 | *12.0* | *19.8* | *12.5* |
| C–G |  | 48.6 | *19.0* | 31.5 | 27.2 |
| C–E |  | 45.6 | 55.4 | 49.1 | 73.3 |
| C–D | ● | 69.7 | **5.2** | 20.3 | 68.9 |
| A–G | ● | 23.8 | **7.6** | *12.6* | *15.8* |
| A–E |  | 53.8 | 62.5 | 57.5 | 66.1 |
| A–D |  | 48.9 | *13.3* | **5.8** | 61.6 |
| G–E | ● | 63.7 | 65.3 | 61.4 | 43.7 |
| G–D |  | 31.8 | *19.2* | *12.3* | 47.1 |
| E–D | ● | 52.9 | 51.1 | 53.6 | *12.9* |

Seen as: deutan: #9C8D34 #C2AC02 #E1C920 #3D81E6 #A19455; protan: #756A37 #AA9500 #D9BF00 #578FEC #B09E45; tritan: #FC1046 #FF7276 #F5B4A7 #009DAC #00AA98

#### contrast · cb — C #E57697, A #FFC08B, G #9E9001, E #6B9CF9, D #6FDDDC

| pair | adj | normal | deutan | protan | tritan |
|---|---|---|---|---|---|
| C–A | ● | 33.1 | 20.1 | 31.0 | *15.8* |
| C–G |  | 52.1 | 21.9 | 33.4 | *17.9* |
| C–E |  | 36.1 | 32.6 | 20.0 | 68.3 |
| C–D | ● | 58.8 | *19.6* | 20.3 | 65.2 |
| A–G | ● | 26.9 | *19.6* | *19.3* | *18.8* |
| A–E |  | 45.9 | 52.9 | 48.0 | 59.0 |
| A–D |  | 38.9 | 32.5 | 24.4 | 50.8 |
| G–E | ● | 57.8 | 57.1 | 56.3 | 37.6 |
| G–D |  | 40.2 | 40.9 | 37.3 | 43.6 |
| E–D | ● | 31.0 | 20.6 | 23.6 | *14.4* |

Seen as: deutan: #A4A195 #E2D28C #A39116 #6397F7 #BEC6DD; protan: #888C98 #D3C487 #9F8B00 #75A4FD #D1D4DC; tritan: #F56D82 #FFB3B2 #AB857A #00B1BF #22E3DC

### Cross-check against figures_shipped.json

All adjacent-pair ΔE and every lowest-any-pair figure in `figures_shipped.json` (8 theme × palette sets, 4 visions) agree with this run to ±0.15 (they are the same colors and the same math). The palettes in the file equal the computed tokens.

## B. Meaning collisions

### Gold `--sel` vs each CAGED color (ΔE00)

| theme | palette | sel | vs C | vs A | vs G | vs E | vs D | min (normal / deutan / protan / tritan) |
|---|---|---|---|---|---|---|---|---|
| dark | std | #E8C66E | 35.1 / 14.1 / 21.8 / 19.3 | 14.6 / **5.8** / **8.2** / 10.2 | **7.6** / **2.8** / **4.2** / **6.1** | 46.7 / 50.0 / 47.8 / 41.3 | 26.7 / 13.5 / **8.7** / 42.6 | G 7.6 · G 2.8 · G 4.2 · G 6.1 |
| dark | cb | #E8C66E | 45.6 / 21.9 / 34.9 / 18.2 | 13.1 / **3.9** / **5.7** / **3.6** | 18.3 / 17.4 / 17.1 / 18.0 | 53.1 / 56.1 / 53.4 / 43.5 | 35.4 / 35.4 / 28.8 / 46.5 | A 13.1 · A 3.9 · A 5.7 · A 3.6 |
| stage | std | #E6A23C | 27.9 / 11.9 / 18.3 / **9.5** | **6.4** / **3.8** / **5.1** / **1.1** | 18.5 / **6.8** / **9.8** / 15.1 | 46.7 / 51.9 / 50.0 / 56.4 | 36.1 / 15.0 / 13.0 / 49.6 | A 6.4 · A 3.8 · A 5.1 · A 1.1 |
| stage | cb | #E6A23C | 40.8 / 22.1 / 34.1 / **9.1** | 12.0 / 10.3 / 12.3 / **8.5** | 18.4 / 11.1 / **8.5** / 16.2 | 51.9 / 57.9 / 55.5 / 63.7 | 42.1 / 38.2 / 33.2 / 56.8 | A 12.0 · A 10.3 · G 8.5 · A 8.5 |
| light | std | #F2D27C | 38.4 / 18.9 / 27.0 / 24.8 | 21.3 / 14.2 / 17.6 / 18.4 | 13.3 / 12.5 / 13.2 / 11.5 | 51.7 / 54.8 / 51.6 / 43.9 | 31.4 / 20.9 / 15.1 / 45.6 | G 13.3 · G 12.5 · G 13.2 · G 11.5 |
| light | cb | #F2D27C | 46.5 / 23.1 / 36.0 / 20.8 | 13.5 / **3.6** / **5.9** / **5.6** | 20.7 / 20.1 / 20.0 / 20.1 | 53.6 / 56.4 / 53.5 / 43.1 | 34.9 / 35.2 / 28.2 / 44.9 | A 13.5 · A 3.6 · A 5.9 · A 5.6 |
| contrast | std | #FFC400 | 44.3 / 21.5 / 32.6 / 25.8 | 18.8 / 10.2 / 13.8 / 14.0 | **7.4** / **2.6** / **1.2** / **3.0** | 62.2 / 66.7 / 61.9 / 57.1 | 38.5 / 21.6 / 13.3 / 50.8 | G 7.4 · G 2.6 · G 1.2 · G 3.0 |
| contrast | cb | #FFC400 | 52.0 / 28.2 / 39.5 / 16.1 | 17.4 / 12.1 / 13.4 / **3.3** | 20.5 / 19.0 / 17.1 / 18.0 | 59.1 / 63.1 / 59.5 / 45.9 | 41.9 / 41.2 / 34.0 / 49.9 | A 17.4 · A 12.1 · A 13.4 · A 3.3 |

Each cell: normal / deutan / protan / tritan. Bold = under 10.

#### Gold–CAGED pairs under ΔE00 10

- dark · std · normal: --sel vs --c-G = 7.6
- dark · std · deutan: --sel vs --c-A = 5.8
- dark · std · deutan: --sel vs --c-G = 2.8
- dark · std · protan: --sel vs --c-A = 8.2
- dark · std · protan: --sel vs --c-G = 4.2
- dark · std · protan: --sel vs --c-D = 8.7
- dark · std · tritan: --sel vs --c-G = 6.1
- dark · cb · deutan: --sel vs --c-A = 3.9
- dark · cb · protan: --sel vs --c-A = 5.7
- dark · cb · tritan: --sel vs --c-A = 3.6
- stage · std · normal: --sel vs --c-A = 6.4
- stage · std · deutan: --sel vs --c-A = 3.8
- stage · std · deutan: --sel vs --c-G = 6.8
- stage · std · protan: --sel vs --c-A = 5.1
- stage · std · protan: --sel vs --c-G = 9.8
- stage · std · tritan: --sel vs --c-C = 9.5
- stage · std · tritan: --sel vs --c-A = 1.1
- stage · cb · protan: --sel vs --c-G = 8.5
- stage · cb · tritan: --sel vs --c-C = 9.1
- stage · cb · tritan: --sel vs --c-A = 8.5
- light · cb · deutan: --sel vs --c-A = 3.6
- light · cb · protan: --sel vs --c-A = 5.9
- light · cb · tritan: --sel vs --c-A = 5.6
- contrast · std · normal: --sel vs --c-G = 7.4
- contrast · std · deutan: --sel vs --c-G = 2.6
- contrast · std · protan: --sel vs --c-G = 1.2
- contrast · std · tritan: --sel vs --c-G = 3.0
- contrast · cb · tritan: --sel vs --c-A = 3.3

### `--hot` vs `--n-ct` vs `--text` (ΔE00; normal / deutan / protan / tritan / gray)

| theme | hot | n-ct | text | hot–n-ct | hot–text | n-ct–text |
|---|---|---|---|---|---|---|
| dark | #E3E9F0 | #E3E9F0 | #E3E9F0 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 |
| stage | #E6DAD3 | #E6DAD3 | #E6DAD3 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 |
| light | #8FA0B3 | #8FA0B3 | #15202C | 0.0 / 0.0 / 0.0 / 0.0 / 0.0 | 46.0 / 45.6 / 46.6 / 46.1 / 46.0 | 46.0 / 45.6 / 46.6 / 46.1 / 46.0 |
| contrast | #FFC400 | #9AA6B2 | #000000 | 39.8 / 39.4 / 37.2 / 33.3 / 10.7 | 79.0 / 81.7 / 74.6 / 72.5 / 73.5 | 55.1 / 54.7 / 55.7 / 55.5 / 54.7 |

Where `--hot` equals `--n-ct`/`--text` (ΔE 0), the Modes table’s highlighted tone uses the same color as a neutral chord-tone dot and as body text; it is a filled chip with ink text, so it is told apart by being filled (see color_only.md).

## C. State cues that rely on color (ΔE00 and ΔL*)

Each cell: ΔE00 / ΔL*. gray = luminance-only rendering, so its ΔE is almost all ΔL.

| theme | cue | colors | normal | deutan | protan | tritan | gray |
|---|---|---|---|---|---|---|---|
| dark | selected gold segment vs track | #E8C66E / #091017 | 76.2 / 76.7 | 77.7 / 78.1 | 73.1 / 74.3 | 74.3 / 76.2 | 70.2 / 76.7 |
| dark | selected gold segment vs ctl | #E8C66E / #2A3645 | 68.4 / 59.0 | 69.2 / 60.6 | 65.5 / 56.2 | 66.4 / 58.4 | 58.5 / 59.0 |
| dark | selected gray segment (ctl-hover) vs track | #344253 / #091017 | 16.1 / 23.0 | 16.0 / 22.7 | 16.4 / 23.5 | 16.7 / 23.1 | 15.3 / 23.0 |
| dark | --link vs --text | #9CC6EE / #E3E9F0 | 15.5 / 13.8 | 16.3 / 14.8 | 14.3 / 12.3 | 17.9 / 13.6 | **9.1** / 13.8 |
| dark | --n-ct vs --n-other | #E3E9F0 / #A9B6C4 | 13.0 / 18.6 | 13.2 / 18.8 | 12.7 / 18.3 | 13.3 / 18.6 | 12.5 / 18.6 |
| dark | --muted vs --text | #A9B6C4 / #E3E9F0 | 13.0 / 18.6 | 13.2 / 18.8 | 12.7 / 18.3 | 13.3 / 18.6 | 12.5 / 18.6 |
| dark | selected tab (--text) vs unselected (--muted) | #E3E9F0 / #A9B6C4 | 13.0 / 18.6 | 13.2 / 18.8 | 12.7 / 18.3 | 13.3 / 18.6 | 12.5 / 18.6 |
| dark | active sort header (--text) vs inactive (--muted) | #E3E9F0 / #A9B6C4 | 13.0 / 18.6 | 13.2 / 18.8 | 12.7 / 18.3 | 13.3 / 18.6 | 12.5 / 18.6 |
| dark | lit row (ctl-hover) vs row (panel) | #344253 / #141C25 | 12.4 / 17.5 | 12.3 / 17.4 | 12.7 / 17.8 | 12.5 / 17.6 | 12.0 / 17.5 |
| dark | gold select (--sel) vs gray select (--ctl) | #E8C66E / #2A3645 | 68.4 / 59.0 | 69.2 / 60.6 | 65.5 / 56.2 | 66.4 / 58.4 | 58.5 / 59.0 |
| stage | selected gold segment vs track | #E6A23C / #070304 | 64.6 / 70.5 | 66.8 / 72.6 | 60.5 / 66.9 | 62.7 / 70.1 | 59.0 / 70.5 |
| stage | selected gold segment vs ctl | #E6A23C / #2C181B | 60.9 / 60.5 | 61.4 / 62.0 | 56.3 / 57.9 | 55.4 / 60.1 | 54.2 / 60.5 |
| stage | selected gray segment (ctl-hover) vs track | #371F23 / #070304 | 14.4 / 14.0 | **9.6** / 14.7 | **7.8** / 12.7 | 15.9 / 14.0 | **8.6** / 14.0 |
| stage | --link vs --text | #E9B98F / #E6DAD3 | 15.3 / 9.3 | 14.6 / 8.2 | 15.0 / 11.2 | 15.6 / 9.5 | **6.3** / 9.3 |
| stage | --n-ct vs --n-other | #E6DAD3 / #B9A39C | 14.2 / 19.1 | 13.3 / 18.8 | 13.9 / 19.6 | 14.4 / 19.1 | 13.5 / 19.1 |
| stage | --muted vs --text | #B9A39C / #E6DAD3 | 14.2 / 19.1 | 13.3 / 18.8 | 13.9 / 19.6 | 14.4 / 19.1 | 13.5 / 19.1 |
| stage | selected tab (--text) vs unselected (--muted) | #E6DAD3 / #B9A39C | 14.2 / 19.1 | 13.3 / 18.8 | 13.9 / 19.6 | 14.4 / 19.1 | 13.5 / 19.1 |
| stage | active sort header (--text) vs inactive (--muted) | #E6DAD3 / #B9A39C | 14.2 / 19.1 | 13.3 / 18.8 | 13.9 / 19.6 | 14.4 / 19.1 | 13.5 / 19.1 |
| stage | lit row (ctl-hover) vs row (panel) | #371F23 / #150A0C | 10.6 / 11.4 | **7.8** / 11.9 | **6.5** / 10.5 | 11.4 / 11.4 | **7.1** / 11.4 |
| stage | gold select (--sel) vs gray select (--ctl) | #E6A23C / #2C181B | 60.9 / 60.5 | 61.4 / 62.0 | 56.3 / 57.9 | 55.4 / 60.1 | 54.2 / 60.5 |
| light | selected gold segment vs track | #F2D27C / #CBD6E2 | 31.3 / 0.1 | 31.0 / 1.6 | 30.4 / 2.4 | 28.5 / 0.7 | **0.0** / 0.1 |
| light | selected gold segment vs ctl | #F2D27C / #D2DCE7 | 30.7 / 2.1 | 30.4 / 0.6 | 30.0 / 4.5 | 27.8 / 2.9 | **1.4** / 2.1 |
| light | selected gray segment (ctl-hover) vs track | #C4D0DD / #CBD6E2 | **1.5** / 2.2 | **1.6** / 2.2 | **1.5** / 2.1 | **1.6** / 2.2 | **1.5** / 2.2 |
| light | --link vs --text | #1A5283 / #15202C | 19.3 / 22.0 | 19.1 / 20.8 | 20.6 / 23.7 | 19.7 / 23.8 | 15.7 / 22.0 |
| light | --n-ct vs --n-other | #8FA0B3 / #C2CCD7 | 12.8 / 16.5 | 13.1 / 16.7 | 12.4 / 16.1 | 12.9 / 16.4 | 12.2 / 16.5 |
| light | --muted vs --text | #405064 / #15202C | 15.6 / 21.7 | 15.5 / 21.5 | 15.9 / 21.9 | 15.7 / 21.7 | 15.4 / 21.7 |
| light | selected tab (--text) vs unselected (--muted) | #15202C / #405064 | 15.6 / 21.7 | 15.5 / 21.5 | 15.9 / 21.9 | 15.7 / 21.7 | 15.4 / 21.7 |
| light | active sort header (--text) vs inactive (--muted) | #15202C / #405064 | 15.6 / 21.7 | 15.5 / 21.5 | 15.9 / 21.9 | 15.7 / 21.7 | 15.4 / 21.7 |
| light | lit row (ctl-hover) vs row (panel) | #C4D0DD / #E9EFF5 | **7.9** / 11.2 | **8.1** / 11.4 | **7.6** / 10.9 | **8.2** / 11.2 | **7.1** / 11.2 |
| light | gold select (--sel) vs gray select (--ctl) | #F2D27C / #D2DCE7 | 30.7 / 2.1 | 30.4 / 0.6 | 30.0 / 4.5 | 27.8 / 2.9 | **1.4** / 2.1 |
| contrast | selected gold segment vs track | #FFC400 / #E6E6E6 | 29.7 / 9.1 | 29.1 / 7.0 | 29.7 / 12.4 | 23.0 / 12.1 | **5.8** / 9.1 |
| contrast | selected gold segment vs ctl | #FFC400 / #FFFFFF | 31.1 / 17.8 | 30.3 / 15.7 | 31.5 / 21.1 | 25.2 / 20.8 | 11.0 / 17.8 |
| contrast | selected gray segment (ctl-hover) vs track | #ECECEC / #E6E6E6 | **1.3** / 2.1 | **1.3** / 2.1 | **1.3** / 2.1 | **1.3** / 2.1 | **1.3** / 2.1 |
| contrast | --link vs --text | #0034A0 / #000000 | 32.1 / 26.7 | 32.0 / 27.6 | 33.1 / 32.0 | 26.8 / 31.7 | 17.3 / 26.7 |
| contrast | --n-ct vs --n-other | #9AA6B2 / #D0D6DC | 13.2 / 17.8 | 13.4 / 18.0 | 12.9 / 17.5 | 13.4 / 17.7 | 12.8 / 17.8 |
| contrast | --muted vs --text | #1E1E1E / #000000 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 |
| contrast | selected tab (--text) vs unselected (--muted) | #000000 / #1E1E1E | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 |
| contrast | active sort header (--text) vs inactive (--muted) | #000000 / #1E1E1E | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 | **6.8** / 11.3 |
| contrast | lit row (ctl-hover) vs row (panel) | #ECECEC / #FFFFFF | **3.9** / 6.6 | **3.9** / 6.6 | **3.9** / 6.6 | **3.9** / 6.6 | **3.9** / 6.6 |
| contrast | gold select (--sel) vs gray select (--ctl) | #FFC400 / #FFFFFF | 31.1 / 17.8 | 30.3 / 15.7 | 31.5 / 21.1 | 25.2 / 20.8 | 11.0 / 17.8 |
