# Token-pair contrast table (Part 1C) — WCAG 2.x ratios

Values are the browser’s computed token values (getComputedStyle on `var(--token)`), per theme; `cb:` = with the Color-safe palette on. Board = `--panel2` (the computed `.neck` background in every theme), so fret/board and inlay/board use `--panel2`. Stage has no CAGED values of its own and inherits Dark’s. Targets: text 4.5:1 (large 3:1), non-text 3:1.

| pair | dark | stage | light | contrast |
|---|---|---|---|---|
| text / bg | 15.27 <sub>#E3E9F0/#0D131A</sub> | 14.68 <sub>#E6DAD3/#0C0607</sub> | 11.98 <sub>#15202C/#D3DDE8</sub> | 15.31 <sub>#000000/#DCDCDC</sub> |
| text / panel | 14.05 <sub>#E3E9F0/#141C25</sub> | 14.19 <sub>#E6DAD3/#150A0C</sub> | 14.22 <sub>#15202C/#E9EFF5</sub> | 21.00 <sub>#000000/#FFFFFF</sub> |
| text / panel2 | 12.69 <sub>#E3E9F0/#1B2530</sub> | 13.47 <sub>#E6DAD3/#1E1013</sub> | 15.59 <sub>#15202C/#F6F9FC</sub> | 21.00 <sub>#000000/#FFFFFF</sub> |
| muted / bg | 9.04 <sub>#A9B6C4/#0D131A</sub> | 8.41 <sub>#B9A39C/#0C0607</sub> | 5.99 <sub>#405064/#D3DDE8</sub> | 12.16 <sub>#1E1E1E/#DCDCDC</sub> |
| muted / panel | 8.32 <sub>#A9B6C4/#141C25</sub> | 8.13 <sub>#B9A39C/#150A0C</sub> | 7.11 <sub>#405064/#E9EFF5</sub> | 16.67 <sub>#1E1E1E/#FFFFFF</sub> |
| muted / panel2 | 7.52 <sub>#A9B6C4/#1B2530</sub> | 7.71 <sub>#B9A39C/#1E1013</sub> | 7.80 <sub>#405064/#F6F9FC</sub> | 16.67 <sub>#1E1E1E/#FFFFFF</sub> |
| muted / track | 9.27 <sub>#A9B6C4/#091017</sub> | 8.58 <sub>#B9A39C/#070304</sub> | 5.59 <sub>#405064/#CBD6E2</sub> | 13.36 <sub>#1E1E1E/#E6E6E6</sub> |
| link / bg | 10.42 <sub>#9CC6EE/#0D131A</sub> | 11.30 <sub>#E9B98F/#0C0607</sub> | 5.93 <sub>#1A5283/#D3DDE8</sub> | 7.66 <sub>#0034A0/#DCDCDC</sub> |
| link / panel | 9.59 <sub>#9CC6EE/#141C25</sub> | 10.92 <sub>#E9B98F/#150A0C</sub> | 7.03 <sub>#1A5283/#E9EFF5</sub> | 10.51 <sub>#0034A0/#FFFFFF</sub> |
| on-sel / sel | 11.32 <sub>#16120A/#E8C66E</sub> | 8.62 <sub>#1A0F02/#E6A23C</sub> | 12.46 <sub>#1A1405/#F2D27C</sub> | 13.15 <sub>#000000/#FFC400</sub> |
| ink / c-C | 5.42 <sub>#16232F/#E5766B</sub> | 6.47 <sub>#1A0C0E/#E5766B</sub> | 4.77 <sub>#16232F/#DC6A5F</sub> | 5.32 <sub>#000000/#E5483A</sub> |
| ink / c-A | 7.39 <sub>#16232F/#E9A15C</sub> | 8.81 <sub>#1A0C0E/#E9A15C</sub> | 5.81 <sub>#16232F/#D98A3A</sub> | 8.34 <sub>#000000/#F08A00</sub> |
| ink / c-G | 10.07 <sub>#16232F/#DDD05A</sub> | 12.01 <sub>#1A0C0E/#DDD05A</sub> | 6.77 <sub>#16232F/#BFA91E</sub> | 12.13 <sub>#000000/#E2C400</sub> |
| ink / c-E | 6.57 <sub>#16232F/#7FA8E6</sub> | 7.84 <sub>#1A0C0E/#7FA8E6</sub> | 4.98 <sub>#16232F/#6690D8</sub> | 5.87 <sub>#000000/#4A86E8</sub> |
| ink / c-D | 7.84 <sub>#16232F/#7CC68D</sub> | 9.36 <sub>#1A0C0E/#7CC68D</sub> | 5.41 <sub>#16232F/#4FA864</sub> | 7.28 <sub>#000000/#2FAE4E</sub> |
| ink / cb:c-C | 5.60 <sub>#16232F/#E57697</sub> | 6.68 <sub>#1A0C0E/#E57697</sub> | 5.60 <sub>#16232F/#E57697</sub> | 7.37 <sub>#000000/#E57697</sub> |
| ink / cb:c-A | 10.01 <sub>#16232F/#FFC08B</sub> | 11.94 <sub>#1A0C0E/#FFC08B</sub> | 10.01 <sub>#16232F/#FFC08B</sub> | 13.17 <sub>#000000/#FFC08B</sub> |
| ink / cb:c-G | 4.90 <sub>#16232F/#9E9001</sub> | 5.84 <sub>#1A0C0E/#9E9001</sub> | 4.90 <sub>#16232F/#9E9001</sub> | 6.44 <sub>#000000/#9E9001</sub> |
| ink / cb:c-E | 5.89 <sub>#16232F/#6B9CF9</sub> | 7.03 <sub>#1A0C0E/#6B9CF9</sub> | 5.89 <sub>#16232F/#6B9CF9</sub> | 7.75 <sub>#000000/#6B9CF9</sub> |
| ink / cb:c-D | 9.92 <sub>#16232F/#6FDDDC</sub> | 11.83 <sub>#1A0C0E/#6FDDDC</sub> | 9.92 <sub>#16232F/#6FDDDC</sub> | 13.05 <sub>#000000/#6FDDDC</sub> |
| ink / n-ct | 13.06 <sub>#16232F/#E3E9F0</sub> | 13.90 <sub>#1A0C0E/#E6DAD3</sub> | 5.96 <sub>#16232F/#8FA0B3</sub> | 8.47 <sub>#000000/#9AA6B2</sub> |
| ink / n-other | 7.73 <sub>#16232F/#A9B6C4</sub> | 7.96 <sub>#1A0C0E/#B9A39C</sub> | 9.81 <sub>#16232F/#C2CCD7</sub> | 14.33 <sub>#000000/#D0D6DC</sub> |
| ink / hot | 13.06 <sub>#16232F/#E3E9F0</sub> | 13.90 <sub>#1A0C0E/#E6DAD3</sub> | 5.96 <sub>#16232F/#8FA0B3</sub> | 13.15 <sub>#000000/#FFC400</sub> |
| text / ctl | 10.03 <sub>#E3E9F0/#2A3645</sub> | 12.23 <sub>#E6DAD3/#2C181B</sub> | 11.87 <sub>#15202C/#D2DCE7</sub> | 21.00 <sub>#000000/#FFFFFF</sub> |
| text / ctl-hover | 8.38 <sub>#E3E9F0/#344253</sub> | 11.09 <sub>#E6DAD3/#371F23</sub> | 10.52 <sub>#15202C/#C4D0DD</sub> | 17.78 <sub>#000000/#ECECEC</sub> |
| edge / bg | 4.36 <sub>#6C7C8E/#0D131A</sub> | 3.97 <sub>#8E636A/#0C0607</sub> | 3.38 <sub>#66768A/#D3DDE8</sub> | 15.31 <sub>#000000/#DCDCDC</sub> |
| edge / panel | 4.02 <sub>#6C7C8E/#141C25</sub> | 3.83 <sub>#8E636A/#150A0C</sub> | 4.01 <sub>#66768A/#E9EFF5</sub> | 21.00 <sub>#000000/#FFFFFF</sub> |
| line / bg | **1.81** ✗ <sub>#334252/#0D131A</sub> | **1.41** ✗ <sub>#3F2227/#0C0607</sub> | **1.20** ✗ <sub>#BFCBD8/#D3DDE8</sub> | 6.46 <sub>#4A4A4A/#DCDCDC</sub> |
| fret / panel2 | 3.01 <sub>#5E6F82/#1B2530</sub> | **2.85** ✗ <sub>#7A5459/#1E1013</sub> | **2.86** ✗ <sub>#8796A8/#F6F9FC</sub> | 8.86 <sub>#4A4A4A/#FFFFFF</sub> |
| inlay / panel2 | **2.19** ✗ <sub>#4A5A6C/#1B2530</sub> | **1.78** ✗ <sub>#5A363C/#1E1013</sub> | **1.61** ✗ <sub>#BCC8D5/#F6F9FC</sub> | **1.88** ✗ <sub>#BDBDBD/#FFFFFF</sub> |

Rows edge/line/fret/inlay are judged at 3:1 (non-text); the rest at 4.5:1. ✗ = under target. `--line` and `--inlay` are decorative dividers / board ornaments; whether they must meet 3:1 depends on whether they are needed to understand the content (see contrast_nontext.md).

## Hatch (nut substitute) stripes and ink labels

| pair | dark | stage | light | contrast |
|---|---|---|---|---|
| ink / h-C (std) | 8.26 <sub>#EFA9A2</sub> | 9.85 <sub>#EFA9A2</sub> | 8.44 <sub>#ECADA7</sub> | 9.79 <sub>#F19A93</sub> |
| ink / h-A (std) | 4.92 <sub>#BB834E</sub> | 5.87 <sub>#BB834E</sub> | 9.38 <sub>#EABF93</sub> | 12.61 <sub>#F7BF73</sub> |
| ink / h-G (std) | 6.67 <sub>#B3AA4D</sub> | 7.96 <sub>#B3AA4D</sub> | 10.15 <sub>#DCD083</sub> | 15.43 <sub>#EFDF73</sub> |
| ink / h-E (std) | 9.88 <sub>#B6CDF1</sub> | 11.78 <sub>#B6CDF1</sub> | 8.84 <sub>#ABC2EA</sub> | 10.92 <sub>#9BBCF2</sub> |
| ink / h-D (std) | 11.84 <sub>#C5E6CD</sub> | 14.12 <sub>#C5E6CD</sub> | 9.10 <sub>#9ECFAA</sub> | 11.88 <sub>#8DD29E</sub> |
| ink / h-C (cb) | 9.16 <sub>#F1B4C6</sub> | 10.92 <sub>#F1B4C6</sub> | 9.16 <sub>#F1B4C6</sub> | 12.04 <sub>#F1B4C6</sub> |
| ink / h-A (cb) | 12.38 <sub>#FFDCBF</sub> | 14.76 <sub>#FFDCBF</sub> | 12.38 <sub>#FFDCBF</sub> | 16.28 <sub>#FFDCBF</sub> |
| ink / h-G (cb) | 8.71 <sub>#CAC273</sub> | 10.39 <sub>#CAC273</sub> | 8.71 <sub>#CAC273</sub> | 11.46 <sub>#CAC273</sub> |
| ink / h-E (cb) | 9.51 <sub>#AEC9FC</sub> | 11.34 <sub>#AEC9FC</sub> | 9.51 <sub>#AEC9FC</sub> | 12.50 <sub>#AEC9FC</sub> |
| ink / h-D (cb) | 12.22 <sub>#B0ECEC</sub> | 14.58 <sub>#B0ECEC</sub> | 12.22 <sub>#B0ECEC</sub> | 16.08 <sub>#B0ECEC</sub> |

## Theme tokens as computed

| token | dark | stage | light | contrast |
|---|---|---|---|---|
| --bg | #0D131A | #0C0607 | #D3DDE8 | #DCDCDC |
| --panel | #141C25 | #150A0C | #E9EFF5 | #FFFFFF |
| --panel2 | #1B2530 | #1E1013 | #F6F9FC | #FFFFFF |
| --track | #091017 | #070304 | #CBD6E2 | #E6E6E6 |
| --ctl | #2A3645 | #2C181B | #D2DCE7 | #FFFFFF |
| --ctl-hover | #344253 | #371F23 | #C4D0DD | #ECECEC |
| --edge | #6C7C8E | #8E636A | #66768A | #000000 |
| --line | #334252 | #3F2227 | #BFCBD8 | #4A4A4A |
| --text | #E3E9F0 | #E6DAD3 | #15202C | #000000 |
| --muted | #A9B6C4 | #B9A39C | #405064 | #1E1E1E |
| --sel | #E8C66E | #E6A23C | #F2D27C | #FFC400 |
| --on-sel | #16120A | #1A0F02 | #1A1405 | #000000 |
| --ink | #16232F | #1A0C0E | #16232F | #000000 |
| --nut | #C5D0DC | #D9C7BF | #3A4858 | #000000 |
| --link | #9CC6EE | #E9B98F | #1A5283 | #0034A0 |
| --fret | #5E6F82 | #7A5459 | #8796A8 | #4A4A4A |
| --inlay | #4A5A6C | #5A363C | #BCC8D5 | #BDBDBD |
| --dot-edge | #000000 α0.00 | #000000 α0.00 | #15202C α0.45 | #000000 |
| --hot | #E3E9F0 | #E6DAD3 | #8FA0B3 | #FFC400 |
| --c-C | #E5766B | #E5766B | #DC6A5F | #E5483A |
| --c-A | #E9A15C | #E9A15C | #D98A3A | #F08A00 |
| --c-G | #DDD05A | #DDD05A | #BFA91E | #E2C400 |
| --c-E | #7FA8E6 | #7FA8E6 | #6690D8 | #4A86E8 |
| --c-D | #7CC68D | #7CC68D | #4FA864 | #2FAE4E |
| --h-C | #EFA9A2 | #EFA9A2 | #ECADA7 | #F19A93 |
| --h-A | #BB834E | #BB834E | #EABF93 | #F7BF73 |
| --h-G | #B3AA4D | #B3AA4D | #DCD083 | #EFDF73 |
| --h-E | #B6CDF1 | #B6CDF1 | #ABC2EA | #9BBCF2 |
| --h-D | #C5E6CD | #C5E6CD | #9ECFAA | #8DD29E |
| --n-ct | #E3E9F0 | #E6DAD3 | #8FA0B3 | #9AA6B2 |
| --n-other | #A9B6C4 | #B9A39C | #C2CCD7 | #D0D6DC |
| --c-C (cb) | #E57697 | #E57697 | #E57697 | #E57697 |
| --c-A (cb) | #FFC08B | #FFC08B | #FFC08B | #FFC08B |
| --c-G (cb) | #9E9001 | #9E9001 | #9E9001 | #9E9001 |
| --c-E (cb) | #6B9CF9 | #6B9CF9 | #6B9CF9 | #6B9CF9 |
| --c-D (cb) | #6FDDDC | #6FDDDC | #6FDDDC | #6FDDDC |
| --h-C (cb) | #F1B4C6 | #F1B4C6 | #F1B4C6 | #F1B4C6 |
| --h-A (cb) | #FFDCBF | #FFDCBF | #FFDCBF | #FFDCBF |
| --h-G (cb) | #CAC273 | #CAC273 | #CAC273 | #CAC273 |
| --h-E (cb) | #AEC9FC | #AEC9FC | #AEC9FC | #AEC9FC |
| --h-D (cb) | #B0ECEC | #B0ECEC | #B0ECEC | #B0ECEC |
