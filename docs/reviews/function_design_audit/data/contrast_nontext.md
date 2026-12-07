# Non-text contrast (WCAG 2.x 1.4.11, 3:1) — Fretboard Trainer v0.57

Method: colors read from the DOM with getComputedStyle in headless Chrome (Linux), per theme; board = computed background of `.neck` (it is `--panel2` in every theme), fret-0 cell = computed `--track`. Backgrounds behind controls are the composited ancestor backgrounds. Swatches and rings read from the chosen-run, Voicing card and row views. Ratios below 3:1 are **bold** with ✗. Limits: WCAG 1.4.11 asks for 3:1 for the parts of a control or graphic *needed to identify it*; a part under 3:1 is not a failure where another part (label, fill or ring) carries the identification — the note column says where that applies. Inactive controls are exempt and skipped. Hover states not measured. Palette `std` = Standard CAGED, `cb` = Color-safe.


## dark

Under 3:1: 25 of 142 measured pairs.

### Board

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| fret wire (--fret) vs board | #5E6F82 | #1B2530 | 3.01 |  | 3.01 |  |
| string (--edge) vs board | #6C7C8E | #1B2530 | 3.63 |  | 3.63 |  |
| string vs fret-0 cell (--track) | #6C7C8E | #091017 | 4.47 |  | 4.47 |  |
| nut (--nut) vs board | #C5D0DC | #1B2530 | 9.92 |  | 9.92 |  |
| nut vs fret-0 cell (--track) | #C5D0DC | #091017 | 12.23 |  | 12.23 |  |
| inlay (--inlay) vs board | #4A5A6C | #1B2530 | 2.19 |  | **2.19 ✗** |  |
| fret-0 cell (--track) vs board | #091017 | #1B2530 | 1.23 |  | **1.23 ✗** | open-string column tint |
| ruler unlit border (--line) vs board | #334252 | #1B2530 | 1.51 |  | **1.51 ✗** |  |
| ruler lit border (window color) vs board | #7CC68D | #1B2530 | 7.62 |  | 7.62 | pos=5 (D) |
| muted label (open marker / ghost) vs string line under it | #A9B6C4 | #6C7C8E | 2.07 |  | **2.07 ✗** | text crosses the string line |

### Marker fills vs board (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E5766B | #1B2530 | 5.27 |  | 5.27 |  |
| --c-C fill vs fret-0 cell (--track) | #E5766B | #091017 | 6.50 |  | 6.50 |  |
| --c-A fill vs board | #E9A15C | #1B2530 | 7.18 |  | 7.18 |  |
| --c-A fill vs fret-0 cell (--track) | #E9A15C | #091017 | 8.85 |  | 8.85 |  |
| --c-G fill vs board | #DDD05A | #1B2530 | 9.78 |  | 9.78 |  |
| --c-G fill vs fret-0 cell (--track) | #DDD05A | #091017 | 12.06 |  | 12.06 |  |
| --c-E fill vs board | #7FA8E6 | #1B2530 | 6.39 |  | 6.39 |  |
| --c-E fill vs fret-0 cell (--track) | #7FA8E6 | #091017 | 7.87 |  | 7.87 |  |
| --c-D fill vs board | #7CC68D | #1B2530 | 7.62 |  | 7.62 |  |
| --c-D fill vs fret-0 cell (--track) | #7CC68D | #091017 | 9.40 |  | 9.40 |  |

### Marker fills vs board (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E57697 | #1B2530 | 5.44 |  | 5.44 |  |
| --c-C fill vs fret-0 cell (--track) | #E57697 | #091017 | 6.71 |  | 6.71 |  |
| --c-A fill vs board | #FFC08B | #1B2530 | 9.72 |  | 9.72 |  |
| --c-A fill vs fret-0 cell (--track) | #FFC08B | #091017 | 11.99 |  | 11.99 |  |
| --c-G fill vs board | #9E9001 | #1B2530 | 4.76 |  | 4.76 |  |
| --c-G fill vs fret-0 cell (--track) | #9E9001 | #091017 | 5.87 |  | 5.87 |  |
| --c-E fill vs board | #6B9CF9 | #1B2530 | 5.72 |  | 5.72 |  |
| --c-E fill vs fret-0 cell (--track) | #6B9CF9 | #091017 | 7.06 |  | 7.06 |  |
| --c-D fill vs board | #6FDDDC | #1B2530 | 9.64 |  | 9.64 |  |
| --c-D fill vs fret-0 cell (--track) | #6FDDDC | #091017 | 11.89 |  | 11.89 |  |

### Neutral markers

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --n-ct fill vs board | #E3E9F0 | #1B2530 | 12.69 |  | 12.69 |  |
| --n-other fill vs board | #A9B6C4 | #1B2530 | 7.52 |  | 7.52 |  |

### Root ink frame vs fill (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #16232F | #E5766B | 5.42 |  | 5.42 |  |
| --ink frame vs --c-A | #16232F | #E9A15C | 7.39 |  | 7.39 |  |
| --ink frame vs --c-G | #16232F | #DDD05A | 10.07 |  | 10.07 |  |
| --ink frame vs --c-E | #16232F | #7FA8E6 | 6.57 |  | 6.57 |  |
| --ink frame vs --c-D | #16232F | #7CC68D | 7.84 |  | 7.84 |  |

### Root ink frame vs fill (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #16232F | #E57697 | 5.60 |  | 5.60 |  |
| --ink frame vs --c-A | #16232F | #FFC08B | 10.01 |  | 10.01 |  |
| --ink frame vs --c-G | #16232F | #9E9001 | 4.90 |  | 4.90 |  |
| --ink frame vs --c-E | #16232F | #6B9CF9 | 5.89 |  | 5.89 |  |
| --ink frame vs --c-D | #16232F | #6FDDDC | 9.92 |  | 9.92 |  |

### Root ink frame vs fill (neutral)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --n-ct | #16232F | #E3E9F0 | 13.06 |  | 13.06 |  |
| --ink frame vs --n-other | #16232F | #A9B6C4 | 7.73 |  | 7.73 |  |

### Hatch (nut substitute) (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #EFA9A2 | #1B2530 | 8.03 |  | 8.03 |  |
| --h-C stripe vs --c-C stripe | #EFA9A2 | #E5766B | 1.52 |  | **1.52 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #BB834E | #1B2530 | 4.78 |  | 4.78 |  |
| --h-A stripe vs --c-A stripe | #BB834E | #E9A15C | 1.50 |  | **1.50 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #B3AA4D | #1B2530 | 6.48 |  | 6.48 |  |
| --h-G stripe vs --c-G stripe | #B3AA4D | #DDD05A | 1.51 |  | **1.51 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #B6CDF1 | #1B2530 | 9.60 |  | 9.60 |  |
| --h-E stripe vs --c-E stripe | #B6CDF1 | #7FA8E6 | 1.50 |  | **1.50 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #C5E6CD | #1B2530 | 11.50 |  | 11.50 |  |
| --h-D stripe vs --c-D stripe | #C5E6CD | #7CC68D | 1.51 |  | **1.51 ✗** | stripe-to-stripe: the hatch pattern itself |

### Hatch (nut substitute) (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #F1B4C6 | #1B2530 | 8.90 |  | 8.90 |  |
| --h-C stripe vs --c-C stripe | #F1B4C6 | #E57697 | 1.63 |  | **1.63 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #FFDCBF | #1B2530 | 12.03 |  | 12.03 |  |
| --h-A stripe vs --c-A stripe | #FFDCBF | #FFC08B | 1.24 |  | **1.24 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #CAC273 | #1B2530 | 8.47 |  | 8.47 |  |
| --h-G stripe vs --c-G stripe | #CAC273 | #9E9001 | 1.78 |  | **1.78 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #AEC9FC | #1B2530 | 9.24 |  | 9.24 |  |
| --h-E stripe vs --c-E stripe | #AEC9FC | #6B9CF9 | 1.61 |  | **1.61 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #B0ECEC | #1B2530 | 11.88 |  | 11.88 |  |
| --h-D stripe vs --c-D stripe | #B0ECEC | #6FDDDC | 1.23 |  | **1.23 ✗** | stripe-to-stripe: the hatch pattern itself |

### Tabs

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected tab underline (--text) vs page bg | #E3E9F0 | #0D131A | 15.27 |  | 15.27 |  |
| tab bar rule (--line) vs page bg | #334252 | #0D131A | 1.81 |  | **1.81 ✗** |  |
| selected sub-tab fill (--panel) vs page bg | #141C25 | #0D131A | 1.09 |  | **1.09 ✗** |  |
| selected sub-tab underline vs its fill | #E3E9F0 | #141C25 | 14.05 |  | 14.05 |  |

### Controls

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| btn in .head: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn in .head: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| sel.gold in .bar: gold fill vs surroundings (border transparent) | #E8C66E | #0D131A | 11.32 |  | 11.32 | the gold Key select has no border; its boundary is the fill alone |
| track in .bar: fill vs surroundings (no border) | #091017 | #0D131A | 1.02 |  | **1.02 ✗** | track: identified by the labels inside it |
| sel in .bar: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn in .bar: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn in .ppanel: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn in .ppanel: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| track in .plist: fill vs surroundings (no border) | #091017 | #0D131A | 1.02 |  | **1.02 ✗** | track: identified by the labels inside it |
| track in .bar: fill vs surroundings (no border) | #091017 | #141C25 | 1.11 |  | **1.11 ✗** | track: identified by the labels inside it |
| track in .tmenu: fill vs surroundings (no border) | #091017 | #1B2530 | 1.23 |  | **1.23 ✗** | track: identified by the labels inside it |
| chip in .sumrow: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn in .sumrow: fill vs surroundings (no border) | #0D131A | #0D131A | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .plist: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |
| btn (pressed) in .head: fill vs surroundings (border transparent) | #344253 | #0D131A | 1.82 | 1.5px --text ring vs surroundings 15.27 | 15.27 | pressed toggle |
| btn in .page: border vs surroundings | #6C7C8E | #141C25 | 4.02 | fill vs surroundings 1.40 | 4.02 |  |
| btn in .page: border vs surroundings | #6C7C8E | #1B2530 | 3.63 | fill vs surroundings 1.26 | 3.63 |  |
| btn in .card: border vs surroundings | #6C7C8E | #141C25 | 4.02 | fill vs surroundings 1.40 | 4.02 |  |
| btn in .card: border vs surroundings | #6C7C8E | #141C25 | 4.02 | fill vs surroundings 1.40 | 4.02 |  |
| btn in .acard: fill vs surroundings (no border) | #141C25 | #141C25 | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .page: border vs surroundings | #6C7C8E | #0D131A | 4.36 | fill vs surroundings 1.52 | 4.36 |  |

### Segmented

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected segment (gold): fill vs track, .bar | #E8C66E | #091017 | 11.60 | ring vs track 15.65 | 15.65 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .bar | #091017 | #091017 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .bar | #344253 | #091017 | 1.87 | ring vs track 15.65 | 15.65 | state also shown by 1.5px --text ring and bold label |
| selected segment (gray): fill vs track, .plist | #344253 | #091017 | 1.87 | ring vs track 15.65 | 15.65 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .plist | #091017 | #091017 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| unselected segment (transparent) vs track, .tmenu | #091017 | #091017 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .tmenu | #344253 | #091017 | 1.87 | ring vs track 15.65 | 15.65 | state also shown by 1.5px --text ring and bold label |

### Swatches

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| .pchip-sw #E5766B vs its chip/row (std) | #E5766B | #344253 | 3.48 |  | 3.48 |  |
| .pchip-sw #E9A15C vs its chip/row (std) | #E9A15C | #344253 | 4.74 |  | 4.74 |  |
| .pchip-sw #7CC68D vs its chip/row (std) | #7CC68D | #1B2530 | 7.62 |  | 7.62 |  |
| .pchip-sw #E5766B vs its chip/row (std) | #E5766B | #1B2530 | 5.27 |  | 5.27 |  |
| .pchip-sw #E9A15C vs its chip/row (std) | #E9A15C | #1B2530 | 7.18 |  | 7.18 |  |
| .pchip-sw #DDD05A vs its chip/row (std) | #DDD05A | #1B2530 | 9.78 |  | 9.78 |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #344253 | 3.60 |  | 3.60 |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #344253 | 6.42 |  | 6.42 |  |
| .pchip-sw #6FDDDC vs its chip/row (cb) | #6FDDDC | #1B2530 | 9.64 |  | 9.64 |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #1B2530 | 5.44 |  | 5.44 |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #1B2530 | 9.72 |  | 9.72 |  |
| .pchip-sw #9E9001 vs its chip/row (cb) | #9E9001 | #1B2530 | 4.76 |  | 4.76 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #091017 | 9.40 |  | 9.40 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #091017 | 6.50 |  | 6.50 |  |
| .vsw #E9A15C vs its chip/row (std) | #E9A15C | #091017 | 8.85 |  | 8.85 |  |
| .vsw #DDD05A vs its chip/row (std) | #DDD05A | #091017 | 12.06 |  | 12.06 |  |
| .vsw #7FA8E6 vs its chip/row (std) | #7FA8E6 | #091017 | 7.87 |  | 7.87 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #091017 | 11.89 |  | 11.89 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #091017 | 6.71 |  | 6.71 |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #091017 | 11.99 |  | 11.99 |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #091017 | 5.87 |  | 5.87 |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #091017 | 7.06 |  | 7.06 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #344253 | 5.03 |  | 5.03 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #344253 | 3.48 |  | 3.48 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #141C25 | 5.84 |  | 5.84 |  |
| .vsw #E9A15C vs its chip/row (std) | #E9A15C | #141C25 | 7.95 |  | 7.95 |  |
| .vsw #DDD05A vs its chip/row (std) | #DDD05A | #141C25 | 10.83 |  | 10.83 |  |
| .vsw #7FA8E6 vs its chip/row (std) | #7FA8E6 | #141C25 | 7.07 |  | 7.07 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #141C25 | 8.44 |  | 8.44 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #344253 | 6.37 |  | 6.37 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #344253 | 3.60 |  | 3.60 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #141C25 | 6.03 |  | 6.03 |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #141C25 | 10.77 |  | 10.77 |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #141C25 | 5.27 |  | 5.27 |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #141C25 | 6.34 |  | 6.34 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #141C25 | 10.68 |  | 10.68 |  |

### Lit card / chosen row / chip

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| pchip on: 1.5px ring vs outside | #E3E9F0 | #0D131A | 15.27 | ring vs own fill 8.38; fill vs outside 1.82 | 15.27 |  |
| TD: 1.5px ring vs outside | #E3E9F0 | #141C25 | 14.05 | ring vs own fill 8.38; fill vs outside 1.68 | 14.05 |  |
| acard lit: 1.5px ring vs outside | #E3E9F0 | #0D131A | 15.27 | ring vs own fill 14.05; fill vs outside 1.09 | 15.27 |  |
| iname on: 1.5px ring vs outside | #E3E9F0 | #141C25 | 14.05 | ring vs own fill 8.38; fill vs outside 1.68 | 14.05 |  |

### Focus ring (--link, 2px, offset 2px)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --link vs --bg | #9CC6EE | #0D131A | 10.42 |  | 10.42 |  |
| --link vs --panel | #9CC6EE | #141C25 | 9.59 |  | 9.59 |  |
| --link vs --panel2 | #9CC6EE | #1B2530 | 8.66 |  | 8.66 |  |
| --link vs --track | #9CC6EE | #091017 | 10.68 |  | 10.68 |  |
| --link vs --ctl | #9CC6EE | #2A3645 | 6.85 |  | 6.85 |  |
| --link vs --ctl-hover | #9CC6EE | #344253 | 5.72 |  | 5.72 |  |


## stage

Under 3:1: 26 of 142 measured pairs.

### Board

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| fret wire (--fret) vs board | #7A5459 | #1E1013 | 2.85 |  | **2.85 ✗** |  |
| string (--edge) vs board | #8E636A | #1E1013 | 3.64 |  | 3.64 |  |
| string vs fret-0 cell (--track) | #8E636A | #070304 | 4.05 |  | 4.05 |  |
| nut (--nut) vs board | #D9C7BF | #1E1013 | 11.30 |  | 11.30 |  |
| nut vs fret-0 cell (--track) | #D9C7BF | #070304 | 12.57 |  | 12.57 |  |
| inlay (--inlay) vs board | #5A363C | #1E1013 | 1.78 |  | **1.78 ✗** |  |
| fret-0 cell (--track) vs board | #070304 | #1E1013 | 1.11 |  | **1.11 ✗** | open-string column tint |
| ruler unlit border (--line) vs board | #3F2227 | #1E1013 | 1.29 |  | **1.29 ✗** |  |
| ruler lit border (window color) vs board | #7CC68D | #1E1013 | 9.06 |  | 9.06 | pos=5 (D) |
| muted label (open marker / ghost) vs string line under it | #B9A39C | #8E636A | 2.12 |  | **2.12 ✗** | text crosses the string line |

### Marker fills vs board (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E5766B | #1E1013 | 6.27 |  | 6.27 |  |
| --c-C fill vs fret-0 cell (--track) | #E5766B | #070304 | 6.97 |  | 6.97 |  |
| --c-A fill vs board | #E9A15C | #1E1013 | 8.53 |  | 8.53 |  |
| --c-A fill vs fret-0 cell (--track) | #E9A15C | #070304 | 9.49 |  | 9.49 |  |
| --c-G fill vs board | #DDD05A | #1E1013 | 11.63 |  | 11.63 |  |
| --c-G fill vs fret-0 cell (--track) | #DDD05A | #070304 | 12.94 |  | 12.94 |  |
| --c-E fill vs board | #7FA8E6 | #1E1013 | 7.59 |  | 7.59 |  |
| --c-E fill vs fret-0 cell (--track) | #7FA8E6 | #070304 | 8.44 |  | 8.44 |  |
| --c-D fill vs board | #7CC68D | #1E1013 | 9.06 |  | 9.06 |  |
| --c-D fill vs fret-0 cell (--track) | #7CC68D | #070304 | 10.08 |  | 10.08 |  |

### Marker fills vs board (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E57697 | #1E1013 | 6.47 |  | 6.47 |  |
| --c-C fill vs fret-0 cell (--track) | #E57697 | #070304 | 7.20 |  | 7.20 |  |
| --c-A fill vs board | #FFC08B | #1E1013 | 11.56 |  | 11.56 |  |
| --c-A fill vs fret-0 cell (--track) | #FFC08B | #070304 | 12.86 |  | 12.86 |  |
| --c-G fill vs board | #9E9001 | #1E1013 | 5.66 |  | 5.66 |  |
| --c-G fill vs fret-0 cell (--track) | #9E9001 | #070304 | 6.29 |  | 6.29 |  |
| --c-E fill vs board | #6B9CF9 | #1E1013 | 6.80 |  | 6.80 |  |
| --c-E fill vs fret-0 cell (--track) | #6B9CF9 | #070304 | 7.57 |  | 7.57 |  |
| --c-D fill vs board | #6FDDDC | #1E1013 | 11.46 |  | 11.46 |  |
| --c-D fill vs fret-0 cell (--track) | #6FDDDC | #070304 | 12.75 |  | 12.75 |  |

### Neutral markers

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --n-ct fill vs board | #E6DAD3 | #1E1013 | 13.47 |  | 13.47 |  |
| --n-other fill vs board | #B9A39C | #1E1013 | 7.71 |  | 7.71 |  |

### Root ink frame vs fill (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #1A0C0E | #E5766B | 6.47 |  | 6.47 |  |
| --ink frame vs --c-A | #1A0C0E | #E9A15C | 8.81 |  | 8.81 |  |
| --ink frame vs --c-G | #1A0C0E | #DDD05A | 12.01 |  | 12.01 |  |
| --ink frame vs --c-E | #1A0C0E | #7FA8E6 | 7.84 |  | 7.84 |  |
| --ink frame vs --c-D | #1A0C0E | #7CC68D | 9.36 |  | 9.36 |  |

### Root ink frame vs fill (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #1A0C0E | #E57697 | 6.68 |  | 6.68 |  |
| --ink frame vs --c-A | #1A0C0E | #FFC08B | 11.94 |  | 11.94 |  |
| --ink frame vs --c-G | #1A0C0E | #9E9001 | 5.84 |  | 5.84 |  |
| --ink frame vs --c-E | #1A0C0E | #6B9CF9 | 7.03 |  | 7.03 |  |
| --ink frame vs --c-D | #1A0C0E | #6FDDDC | 11.83 |  | 11.83 |  |

### Root ink frame vs fill (neutral)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --n-ct | #1A0C0E | #E6DAD3 | 13.90 |  | 13.90 |  |
| --ink frame vs --n-other | #1A0C0E | #B9A39C | 7.96 |  | 7.96 |  |

### Hatch (nut substitute) (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #EFA9A2 | #1E1013 | 9.54 |  | 9.54 |  |
| --h-C stripe vs --c-C stripe | #EFA9A2 | #E5766B | 1.52 |  | **1.52 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #BB834E | #1E1013 | 5.68 |  | 5.68 |  |
| --h-A stripe vs --c-A stripe | #BB834E | #E9A15C | 1.50 |  | **1.50 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #B3AA4D | #1E1013 | 7.71 |  | 7.71 |  |
| --h-G stripe vs --c-G stripe | #B3AA4D | #DDD05A | 1.51 |  | **1.51 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #B6CDF1 | #1E1013 | 11.41 |  | 11.41 |  |
| --h-E stripe vs --c-E stripe | #B6CDF1 | #7FA8E6 | 1.50 |  | **1.50 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #C5E6CD | #1E1013 | 13.68 |  | 13.68 |  |
| --h-D stripe vs --c-D stripe | #C5E6CD | #7CC68D | 1.51 |  | **1.51 ✗** | stripe-to-stripe: the hatch pattern itself |

### Hatch (nut substitute) (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #F1B4C6 | #1E1013 | 10.58 |  | 10.58 |  |
| --h-C stripe vs --c-C stripe | #F1B4C6 | #E57697 | 1.63 |  | **1.63 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #FFDCBF | #1E1013 | 14.30 |  | 14.30 |  |
| --h-A stripe vs --c-A stripe | #FFDCBF | #FFC08B | 1.24 |  | **1.24 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #CAC273 | #1E1013 | 10.07 |  | 10.07 |  |
| --h-G stripe vs --c-G stripe | #CAC273 | #9E9001 | 1.78 |  | **1.78 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #AEC9FC | #1E1013 | 10.98 |  | 10.98 |  |
| --h-E stripe vs --c-E stripe | #AEC9FC | #6B9CF9 | 1.61 |  | **1.61 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #B0ECEC | #1E1013 | 14.12 |  | 14.12 |  |
| --h-D stripe vs --c-D stripe | #B0ECEC | #6FDDDC | 1.23 |  | **1.23 ✗** | stripe-to-stripe: the hatch pattern itself |

### Tabs

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected tab underline (--text) vs page bg | #E6DAD3 | #0C0607 | 14.68 |  | 14.68 |  |
| tab bar rule (--line) vs page bg | #3F2227 | #0C0607 | 1.41 |  | **1.41 ✗** |  |
| selected sub-tab fill (--panel) vs page bg | #150A0C | #0C0607 | 1.03 |  | **1.03 ✗** |  |
| selected sub-tab underline vs its fill | #E6DAD3 | #150A0C | 14.19 |  | 14.19 |  |

### Controls

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| btn in .head: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn in .head: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| sel.gold in .bar: gold fill vs surroundings (border transparent) | #E6A23C | #0C0607 | 9.19 |  | 9.19 | the gold Key select has no border; its boundary is the fill alone |
| track in .bar: fill vs surroundings (no border) | #070304 | #0C0607 | 1.02 |  | **1.02 ✗** | track: identified by the labels inside it |
| sel in .bar: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn in .bar: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn in .ppanel: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn in .ppanel: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| track in .plist: fill vs surroundings (no border) | #070304 | #0C0607 | 1.02 |  | **1.02 ✗** | track: identified by the labels inside it |
| track in .bar: fill vs surroundings (no border) | #070304 | #150A0C | 1.06 |  | **1.06 ✗** | track: identified by the labels inside it |
| track in .tmenu: fill vs surroundings (no border) | #070304 | #1E1013 | 1.11 |  | **1.11 ✗** | track: identified by the labels inside it |
| chip in .sumrow: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn in .sumrow: fill vs surroundings (no border) | #0C0607 | #0C0607 | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .plist: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |
| btn (pressed) in .head: fill vs surroundings (border transparent) | #371F23 | #0C0607 | 1.32 | 1.5px --text ring vs surroundings 14.68 | 14.68 | pressed toggle |
| btn in .page: border vs surroundings | #8E636A | #150A0C | 3.83 | fill vs surroundings 1.16 | 3.83 |  |
| btn in .page: border vs surroundings | #8E636A | #1E1013 | 3.64 | fill vs surroundings 1.10 | 3.64 |  |
| btn in .card: border vs surroundings | #8E636A | #150A0C | 3.83 | fill vs surroundings 1.16 | 3.83 |  |
| btn in .card: border vs surroundings | #8E636A | #150A0C | 3.83 | fill vs surroundings 1.16 | 3.83 |  |
| btn in .acard: fill vs surroundings (no border) | #150A0C | #150A0C | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .page: border vs surroundings | #8E636A | #0C0607 | 3.97 | fill vs surroundings 1.20 | 3.97 |  |

### Segmented

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected segment (gold): fill vs track, .bar | #E6A23C | #070304 | 9.38 | ring vs track 14.98 | 14.98 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .bar | #070304 | #070304 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .bar | #371F23 | #070304 | 1.35 | ring vs track 14.98 | 14.98 | state also shown by 1.5px --text ring and bold label |
| selected segment (gray): fill vs track, .plist | #371F23 | #070304 | 1.35 | ring vs track 14.98 | 14.98 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .plist | #070304 | #070304 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| unselected segment (transparent) vs track, .tmenu | #070304 | #070304 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .tmenu | #371F23 | #070304 | 1.35 | ring vs track 14.98 | 14.98 | state also shown by 1.5px --text ring and bold label |

### Swatches

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| .pchip-sw #E5766B vs its chip/row (std) | #E5766B | #371F23 | 5.16 |  | 5.16 |  |
| .pchip-sw #E9A15C vs its chip/row (std) | #E9A15C | #371F23 | 7.03 |  | 7.03 |  |
| .pchip-sw #7CC68D vs its chip/row (std) | #7CC68D | #1E1013 | 9.06 |  | 9.06 |  |
| .pchip-sw #E5766B vs its chip/row (std) | #E5766B | #1E1013 | 6.27 |  | 6.27 |  |
| .pchip-sw #E9A15C vs its chip/row (std) | #E9A15C | #1E1013 | 8.53 |  | 8.53 |  |
| .pchip-sw #DDD05A vs its chip/row (std) | #DDD05A | #1E1013 | 11.63 |  | 11.63 |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #371F23 | 5.33 |  | 5.33 |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #371F23 | 9.52 |  | 9.52 |  |
| .pchip-sw #6FDDDC vs its chip/row (cb) | #6FDDDC | #1E1013 | 11.46 |  | 11.46 |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #1E1013 | 6.47 |  | 6.47 |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #1E1013 | 11.56 |  | 11.56 |  |
| .pchip-sw #9E9001 vs its chip/row (cb) | #9E9001 | #1E1013 | 5.66 |  | 5.66 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #070304 | 10.08 |  | 10.08 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #070304 | 6.97 |  | 6.97 |  |
| .vsw #E9A15C vs its chip/row (std) | #E9A15C | #070304 | 9.49 |  | 9.49 |  |
| .vsw #DDD05A vs its chip/row (std) | #DDD05A | #070304 | 12.94 |  | 12.94 |  |
| .vsw #7FA8E6 vs its chip/row (std) | #7FA8E6 | #070304 | 8.44 |  | 8.44 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #070304 | 12.75 |  | 12.75 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #070304 | 7.20 |  | 7.20 |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #070304 | 12.86 |  | 12.86 |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #070304 | 6.29 |  | 6.29 |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #070304 | 7.57 |  | 7.57 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #371F23 | 7.46 |  | 7.46 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #371F23 | 5.16 |  | 5.16 |  |
| .vsw #E5766B vs its chip/row (std) | #E5766B | #150A0C | 6.60 |  | 6.60 |  |
| .vsw #E9A15C vs its chip/row (std) | #E9A15C | #150A0C | 8.99 |  | 8.99 |  |
| .vsw #DDD05A vs its chip/row (std) | #DDD05A | #150A0C | 12.26 |  | 12.26 |  |
| .vsw #7FA8E6 vs its chip/row (std) | #7FA8E6 | #150A0C | 8.00 |  | 8.00 |  |
| .vsw #7CC68D vs its chip/row (std) | #7CC68D | #150A0C | 9.55 |  | 9.55 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #371F23 | 9.44 |  | 9.44 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #371F23 | 5.33 |  | 5.33 |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #150A0C | 6.82 |  | 6.82 |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #150A0C | 12.18 |  | 12.18 |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #150A0C | 5.96 |  | 5.96 |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #150A0C | 7.17 |  | 7.17 |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #150A0C | 12.08 |  | 12.08 |  |

### Lit card / chosen row / chip

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| pchip on: 1.5px ring vs outside | #E6DAD3 | #0C0607 | 14.68 | ring vs own fill 11.09; fill vs outside 1.32 | 14.68 |  |
| TD: 1.5px ring vs outside | #E6DAD3 | #150A0C | 14.19 | ring vs own fill 11.09; fill vs outside 1.28 | 14.19 |  |
| acard lit: 1.5px ring vs outside | #E6DAD3 | #0C0607 | 14.68 | ring vs own fill 14.19; fill vs outside 1.03 | 14.68 |  |
| iname on: 1.5px ring vs outside | #E6DAD3 | #150A0C | 14.19 | ring vs own fill 11.09; fill vs outside 1.28 | 14.19 |  |

### Focus ring (--link, 2px, offset 2px)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --link vs --bg | #E9B98F | #0C0607 | 11.30 |  | 11.30 |  |
| --link vs --panel | #E9B98F | #150A0C | 10.92 |  | 10.92 |  |
| --link vs --panel2 | #E9B98F | #1E1013 | 10.36 |  | 10.36 |  |
| --link vs --track | #E9B98F | #070304 | 11.53 |  | 11.53 |  |
| --link vs --ctl | #E9B98F | #2C181B | 9.41 |  | 9.41 |  |
| --link vs --ctl-hover | #E9B98F | #371F23 | 8.53 |  | 8.53 |  |


## light

Under 3:1: 74 of 142 measured pairs.

### Board

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| fret wire (--fret) vs board | #8796A8 | #F6F9FC | 2.86 |  | **2.86 ✗** |  |
| string (--edge) vs board | #66768A | #F6F9FC | 4.39 |  | 4.39 |  |
| string vs fret-0 cell (--track) | #66768A | #CBD6E2 | 3.15 |  | 3.15 |  |
| nut (--nut) vs board | #3A4858 | #F6F9FC | 8.84 |  | 8.84 |  |
| nut vs fret-0 cell (--track) | #3A4858 | #CBD6E2 | 6.34 |  | 6.34 |  |
| inlay (--inlay) vs board | #BCC8D5 | #F6F9FC | 1.61 |  | **1.61 ✗** |  |
| fret-0 cell (--track) vs board | #CBD6E2 | #F6F9FC | 1.39 |  | **1.39 ✗** | open-string column tint |
| ruler unlit border (--line) vs board | #BFCBD8 | #F6F9FC | 1.56 |  | **1.56 ✗** |  |
| ruler lit border (window color) vs board | #4FA864 | #F6F9FC | 2.79 |  | **2.79 ✗** | pos=5 (D) |
| muted label (open marker / ghost) vs string line under it | #405064 | #66768A | 1.77 |  | **1.77 ✗** | text crosses the string line |

### Marker fills vs board (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #DC6A5F | #F6F9FC | 3.17 | 1px dot edge vs board 6.64 | 6.64 |  |
| --c-C fill vs fret-0 cell (--track) | #DC6A5F | #CBD6E2 | 2.27 | 1px dot edge vs fret-0 cell 4.76 | 4.76 |  |
| --c-A fill vs board | #D98A3A | #F6F9FC | 2.60 | 1px dot edge vs board 5.76 | 5.76 |  |
| --c-A fill vs fret-0 cell (--track) | #D98A3A | #CBD6E2 | 1.86 | 1px dot edge vs fret-0 cell 4.13 | 4.13 |  |
| --c-G fill vs board | #BFA91E | #F6F9FC | 2.23 | 1px dot edge vs board 5.14 | 5.14 |  |
| --c-G fill vs fret-0 cell (--track) | #BFA91E | #CBD6E2 | 1.60 | 1px dot edge vs fret-0 cell 3.69 | 3.69 |  |
| --c-E fill vs board | #6690D8 | #F6F9FC | 3.04 | 1px dot edge vs board 6.24 | 6.24 |  |
| --c-E fill vs fret-0 cell (--track) | #6690D8 | #CBD6E2 | 2.18 | 1px dot edge vs fret-0 cell 4.47 | 4.47 |  |
| --c-D fill vs board | #4FA864 | #F6F9FC | 2.79 | 1px dot edge vs board 5.94 | 5.94 |  |
| --c-D fill vs fret-0 cell (--track) | #4FA864 | #CBD6E2 | 2.00 | 1px dot edge vs fret-0 cell 4.26 | 4.26 |  |

### Marker fills vs board (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E57697 | #F6F9FC | 2.70 | 1px dot edge vs board 5.92 | 5.92 |  |
| --c-C fill vs fret-0 cell (--track) | #E57697 | #CBD6E2 | 1.93 | 1px dot edge vs fret-0 cell 4.24 | 4.24 |  |
| --c-A fill vs board | #FFC08B | #F6F9FC | 1.51 | 1px dot edge vs board 3.86 | 3.86 |  |
| --c-A fill vs fret-0 cell (--track) | #FFC08B | #CBD6E2 | 1.08 | 1px dot edge vs fret-0 cell 2.77 | **2.77 ✗** |  |
| --c-G fill vs board | #9E9001 | #F6F9FC | 3.08 | 1px dot edge vs board 6.41 | 6.41 |  |
| --c-G fill vs fret-0 cell (--track) | #9E9001 | #CBD6E2 | 2.21 | 1px dot edge vs fret-0 cell 4.60 | 4.60 |  |
| --c-E fill vs board | #6B9CF9 | #F6F9FC | 2.57 | 1px dot edge vs board 5.58 | 5.58 |  |
| --c-E fill vs fret-0 cell (--track) | #6B9CF9 | #CBD6E2 | 1.84 | 1px dot edge vs fret-0 cell 4.00 | 4.00 |  |
| --c-D fill vs board | #6FDDDC | #F6F9FC | 1.52 | 1px dot edge vs board 3.85 | 3.85 |  |
| --c-D fill vs fret-0 cell (--track) | #6FDDDC | #CBD6E2 | 1.09 | 1px dot edge vs fret-0 cell 2.76 | **2.76 ✗** |  |

### Neutral markers

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --n-ct fill vs board | #8FA0B3 | #F6F9FC | 2.53 | 1px dot edge vs board 5.53 | 5.53 |  |
| --n-other fill vs board | #C2CCD7 | #F6F9FC | 1.54 | 1px dot edge vs board 3.88 | 3.88 |  |

### Root ink frame vs fill (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #16232F | #DC6A5F | 4.77 |  | 4.77 |  |
| --ink frame vs --c-A | #16232F | #D98A3A | 5.81 |  | 5.81 |  |
| --ink frame vs --c-G | #16232F | #BFA91E | 6.77 |  | 6.77 |  |
| --ink frame vs --c-E | #16232F | #6690D8 | 4.98 |  | 4.98 |  |
| --ink frame vs --c-D | #16232F | #4FA864 | 5.41 |  | 5.41 |  |

### Root ink frame vs fill (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #16232F | #E57697 | 5.60 |  | 5.60 |  |
| --ink frame vs --c-A | #16232F | #FFC08B | 10.01 |  | 10.01 |  |
| --ink frame vs --c-G | #16232F | #9E9001 | 4.90 |  | 4.90 |  |
| --ink frame vs --c-E | #16232F | #6B9CF9 | 5.89 |  | 5.89 |  |
| --ink frame vs --c-D | #16232F | #6FDDDC | 9.92 |  | 9.92 |  |

### Root ink frame vs fill (neutral)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --n-ct | #16232F | #8FA0B3 | 5.96 |  | 5.96 |  |
| --ink frame vs --n-other | #16232F | #C2CCD7 | 9.81 |  | 9.81 |  |

### Hatch (nut substitute) (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #ECADA7 | #F6F9FC | 1.79 |  | **1.79 ✗** |  |
| --h-C stripe vs --c-C stripe | #ECADA7 | #DC6A5F | 1.77 |  | **1.77 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #EABF93 | #F6F9FC | 1.61 |  | **1.61 ✗** |  |
| --h-A stripe vs --c-A stripe | #EABF93 | #D98A3A | 1.61 |  | **1.61 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #DCD083 | #F6F9FC | 1.49 |  | **1.49 ✗** |  |
| --h-G stripe vs --c-G stripe | #DCD083 | #BFA91E | 1.50 |  | **1.50 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #ABC2EA | #F6F9FC | 1.71 |  | **1.71 ✗** |  |
| --h-E stripe vs --c-E stripe | #ABC2EA | #6690D8 | 1.78 |  | **1.78 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #9ECFAA | #F6F9FC | 1.66 |  | **1.66 ✗** |  |
| --h-D stripe vs --c-D stripe | #9ECFAA | #4FA864 | 1.68 |  | **1.68 ✗** | stripe-to-stripe: the hatch pattern itself |

### Hatch (nut substitute) (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #F1B4C6 | #F6F9FC | 1.65 |  | **1.65 ✗** |  |
| --h-C stripe vs --c-C stripe | #F1B4C6 | #E57697 | 1.63 |  | **1.63 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #FFDCBF | #F6F9FC | 1.22 |  | **1.22 ✗** |  |
| --h-A stripe vs --c-A stripe | #FFDCBF | #FFC08B | 1.24 |  | **1.24 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #CAC273 | #F6F9FC | 1.73 |  | **1.73 ✗** |  |
| --h-G stripe vs --c-G stripe | #CAC273 | #9E9001 | 1.78 |  | **1.78 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #AEC9FC | #F6F9FC | 1.59 |  | **1.59 ✗** |  |
| --h-E stripe vs --c-E stripe | #AEC9FC | #6B9CF9 | 1.61 |  | **1.61 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #B0ECEC | #F6F9FC | 1.24 |  | **1.24 ✗** |  |
| --h-D stripe vs --c-D stripe | #B0ECEC | #6FDDDC | 1.23 |  | **1.23 ✗** | stripe-to-stripe: the hatch pattern itself |

### Tabs

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected tab underline (--text) vs page bg | #15202C | #D3DDE8 | 11.98 |  | 11.98 |  |
| tab bar rule (--line) vs page bg | #BFCBD8 | #D3DDE8 | 1.20 |  | **1.20 ✗** |  |
| selected sub-tab fill (--panel) vs page bg | #E9EFF5 | #D3DDE8 | 1.19 |  | **1.19 ✗** |  |
| selected sub-tab underline vs its fill | #15202C | #E9EFF5 | 14.22 |  | 14.22 |  |

### Controls

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| btn in .head: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn in .head: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| sel.gold in .bar: gold fill vs surroundings (border transparent) | #F2D27C | #D3DDE8 | 1.07 |  | **1.07 ✗** | the gold Key select has no border; its boundary is the fill alone |
| track in .bar: fill vs surroundings (no border) | #CBD6E2 | #D3DDE8 | 1.07 |  | **1.07 ✗** | track: identified by the labels inside it |
| sel in .bar: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn in .bar: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn in .ppanel: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn in .ppanel: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| track in .plist: fill vs surroundings (no border) | #CBD6E2 | #D3DDE8 | 1.07 |  | **1.07 ✗** | track: identified by the labels inside it |
| track in .bar: fill vs surroundings (no border) | #CBD6E2 | #E9EFF5 | 1.27 |  | **1.27 ✗** | track: identified by the labels inside it |
| track in .tmenu: fill vs surroundings (no border) | #CBD6E2 | #F6F9FC | 1.39 |  | **1.39 ✗** | track: identified by the labels inside it |
| chip in .sumrow: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn in .sumrow: fill vs surroundings (no border) | #D3DDE8 | #D3DDE8 | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .plist: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |
| btn (pressed) in .head: fill vs surroundings (border transparent) | #C4D0DD | #D3DDE8 | 1.14 | 1.5px --text ring vs surroundings 11.98 | 11.98 | pressed toggle |
| btn in .page: border vs surroundings | #66768A | #E9EFF5 | 4.01 | fill vs surroundings 1.20 | 4.01 |  |
| btn in .page: border vs surroundings | #66768A | #F6F9FC | 4.39 | fill vs surroundings 1.31 | 4.39 |  |
| btn in .card: border vs surroundings | #66768A | #E9EFF5 | 4.01 | fill vs surroundings 1.20 | 4.01 |  |
| btn in .card: border vs surroundings | #66768A | #E9EFF5 | 4.01 | fill vs surroundings 1.20 | 4.01 |  |
| btn in .acard: fill vs surroundings (no border) | #E9EFF5 | #E9EFF5 | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .page: border vs surroundings | #66768A | #D3DDE8 | 3.38 | fill vs surroundings 1.01 | 3.38 |  |

### Segmented

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected segment (gold): fill vs track, .bar | #F2D27C | #CBD6E2 | 1.00 | ring vs track 11.18 | 11.18 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .bar | #CBD6E2 | #CBD6E2 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .bar | #C4D0DD | #CBD6E2 | 1.06 | ring vs track 11.18 | 11.18 | state also shown by 1.5px --text ring and bold label |
| selected segment (gray): fill vs track, .plist | #C4D0DD | #CBD6E2 | 1.06 | ring vs track 11.18 | 11.18 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .plist | #CBD6E2 | #CBD6E2 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .tmenu | #C4D0DD | #CBD6E2 | 1.06 | ring vs track 11.18 | 11.18 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .tmenu | #CBD6E2 | #CBD6E2 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |

### Swatches

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| .pchip-sw #DC6A5F vs its chip/row (std) | #DC6A5F | #C4D0DD | 2.14 |  | **2.14 ✗** |  |
| .pchip-sw #D98A3A vs its chip/row (std) | #D98A3A | #C4D0DD | 1.75 |  | **1.75 ✗** |  |
| .pchip-sw #4FA864 vs its chip/row (std) | #4FA864 | #F6F9FC | 2.79 |  | **2.79 ✗** |  |
| .pchip-sw #DC6A5F vs its chip/row (std) | #DC6A5F | #F6F9FC | 3.17 |  | 3.17 |  |
| .pchip-sw #D98A3A vs its chip/row (std) | #D98A3A | #F6F9FC | 2.60 |  | **2.60 ✗** |  |
| .pchip-sw #BFA91E vs its chip/row (std) | #BFA91E | #F6F9FC | 2.23 |  | **2.23 ✗** |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #C4D0DD | 1.82 |  | **1.82 ✗** |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #C4D0DD | 1.02 |  | **1.02 ✗** |  |
| .pchip-sw #6FDDDC vs its chip/row (cb) | #6FDDDC | #F6F9FC | 1.52 |  | **1.52 ✗** |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #F6F9FC | 2.70 |  | **2.70 ✗** |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #F6F9FC | 1.51 |  | **1.51 ✗** |  |
| .pchip-sw #9E9001 vs its chip/row (cb) | #9E9001 | #F6F9FC | 3.08 |  | 3.08 |  |
| .vsw #4FA864 vs its chip/row (std) | #4FA864 | #CBD6E2 | 2.00 |  | **2.00 ✗** |  |
| .vsw #DC6A5F vs its chip/row (std) | #DC6A5F | #CBD6E2 | 2.27 |  | **2.27 ✗** |  |
| .vsw #D98A3A vs its chip/row (std) | #D98A3A | #CBD6E2 | 1.86 |  | **1.86 ✗** |  |
| .vsw #BFA91E vs its chip/row (std) | #BFA91E | #CBD6E2 | 1.60 |  | **1.60 ✗** |  |
| .vsw #6690D8 vs its chip/row (std) | #6690D8 | #CBD6E2 | 2.18 |  | **2.18 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #CBD6E2 | 1.09 |  | **1.09 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #CBD6E2 | 1.93 |  | **1.93 ✗** |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #CBD6E2 | 1.08 |  | **1.08 ✗** |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #CBD6E2 | 2.21 |  | **2.21 ✗** |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #CBD6E2 | 1.84 |  | **1.84 ✗** |  |
| .vsw #4FA864 vs its chip/row (std) | #4FA864 | #C4D0DD | 1.88 |  | **1.88 ✗** |  |
| .vsw #DC6A5F vs its chip/row (std) | #DC6A5F | #C4D0DD | 2.14 |  | **2.14 ✗** |  |
| .vsw #DC6A5F vs its chip/row (std) | #DC6A5F | #E9EFF5 | 2.89 |  | **2.89 ✗** |  |
| .vsw #D98A3A vs its chip/row (std) | #D98A3A | #E9EFF5 | 2.37 |  | **2.37 ✗** |  |
| .vsw #BFA91E vs its chip/row (std) | #BFA91E | #E9EFF5 | 2.03 |  | **2.03 ✗** |  |
| .vsw #6690D8 vs its chip/row (std) | #6690D8 | #E9EFF5 | 2.77 |  | **2.77 ✗** |  |
| .vsw #4FA864 vs its chip/row (std) | #4FA864 | #E9EFF5 | 2.55 |  | **2.55 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #C4D0DD | 1.03 |  | **1.03 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #C4D0DD | 1.82 |  | **1.82 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #E9EFF5 | 2.46 |  | **2.46 ✗** |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #E9EFF5 | 1.38 |  | **1.38 ✗** |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #E9EFF5 | 2.81 |  | **2.81 ✗** |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #E9EFF5 | 2.34 |  | **2.34 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #E9EFF5 | 1.39 |  | **1.39 ✗** |  |

### Lit card / chosen row / chip

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| pchip on: 1.5px ring vs outside | #15202C | #D3DDE8 | 11.98 | ring vs own fill 10.52; fill vs outside 1.14 | 11.98 |  |
| TD: 1.5px ring vs outside | #15202C | #E9EFF5 | 14.22 | ring vs own fill 10.52; fill vs outside 1.35 | 14.22 |  |
| acard lit: 1.5px ring vs outside | #15202C | #D3DDE8 | 11.98 | ring vs own fill 14.22; fill vs outside 1.19 | 14.22 |  |
| iname on: 1.5px ring vs outside | #15202C | #E9EFF5 | 14.22 | ring vs own fill 10.52; fill vs outside 1.35 | 14.22 |  |

### Focus ring (--link, 2px, offset 2px)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --link vs --bg | #1A5283 | #D3DDE8 | 5.93 |  | 5.93 |  |
| --link vs --panel | #1A5283 | #E9EFF5 | 7.03 |  | 7.03 |  |
| --link vs --panel2 | #1A5283 | #F6F9FC | 7.71 |  | 7.71 |  |
| --link vs --track | #1A5283 | #CBD6E2 | 5.53 |  | 5.53 |  |
| --link vs --ctl | #1A5283 | #D2DCE7 | 5.87 |  | 5.87 |  |
| --link vs --ctl-hover | #1A5283 | #C4D0DD | 5.20 |  | 5.20 |  |


## contrast

Under 3:1: 63 of 141 measured pairs.

### Board

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| fret wire (--fret) vs board | #4A4A4A | #FFFFFF | 8.86 |  | 8.86 |  |
| string (--edge) vs board | #000000 | #FFFFFF | 21.00 |  | 21.00 |  |
| string vs fret-0 cell (--track) | #000000 | #E6E6E6 | 16.83 |  | 16.83 |  |
| nut (--nut) vs board | #000000 | #FFFFFF | 21.00 |  | 21.00 |  |
| nut vs fret-0 cell (--track) | #000000 | #E6E6E6 | 16.83 |  | 16.83 |  |
| inlay (--inlay) vs board | #BDBDBD | #FFFFFF | 1.88 |  | **1.88 ✗** |  |
| fret-0 cell (--track) vs board | #E6E6E6 | #FFFFFF | 1.25 |  | **1.25 ✗** | open-string column tint |
| ruler unlit border (--line) vs board | #4A4A4A | #FFFFFF | 8.86 |  | 8.86 |  |
| ruler lit border (window color) vs board | #2FAE4E | #FFFFFF | 2.88 |  | **2.88 ✗** | pos=5 (D) |
| muted label (open marker / ghost) vs string line under it | #1E1E1E | #000000 | 1.26 |  | **1.26 ✗** | text crosses the string line |

### Marker fills vs board (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E5483A | #FFFFFF | 3.95 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-C fill vs fret-0 cell (--track) | #E5483A | #E6E6E6 | 3.16 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-A fill vs board | #F08A00 | #FFFFFF | 2.52 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-A fill vs fret-0 cell (--track) | #F08A00 | #E6E6E6 | 2.02 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-G fill vs board | #E2C400 | #FFFFFF | 1.73 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-G fill vs fret-0 cell (--track) | #E2C400 | #E6E6E6 | 1.39 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-E fill vs board | #4A86E8 | #FFFFFF | 3.58 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-E fill vs fret-0 cell (--track) | #4A86E8 | #E6E6E6 | 2.87 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-D fill vs board | #2FAE4E | #FFFFFF | 2.88 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-D fill vs fret-0 cell (--track) | #2FAE4E | #E6E6E6 | 2.31 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |

### Marker fills vs board (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --c-C fill vs board | #E57697 | #FFFFFF | 2.85 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-C fill vs fret-0 cell (--track) | #E57697 | #E6E6E6 | 2.28 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-A fill vs board | #FFC08B | #FFFFFF | 1.60 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-A fill vs fret-0 cell (--track) | #FFC08B | #E6E6E6 | 1.28 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-G fill vs board | #9E9001 | #FFFFFF | 3.26 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-G fill vs fret-0 cell (--track) | #9E9001 | #E6E6E6 | 2.61 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-E fill vs board | #6B9CF9 | #FFFFFF | 2.71 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-E fill vs fret-0 cell (--track) | #6B9CF9 | #E6E6E6 | 2.17 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |
| --c-D fill vs board | #6FDDDC | #FFFFFF | 1.61 | 1px dot edge vs board 21.00 | 21.00 |  |
| --c-D fill vs fret-0 cell (--track) | #6FDDDC | #E6E6E6 | 1.29 | 1px dot edge vs fret-0 cell 16.83 | 16.83 |  |

### Neutral markers

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --n-ct fill vs board | #9AA6B2 | #FFFFFF | 2.48 | 1px dot edge vs board 21.00 | 21.00 |  |
| --n-other fill vs board | #D0D6DC | #FFFFFF | 1.47 | 1px dot edge vs board 21.00 | 21.00 |  |

### Root ink frame vs fill (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #000000 | #E5483A | 5.32 |  | 5.32 |  |
| --ink frame vs --c-A | #000000 | #F08A00 | 8.34 |  | 8.34 |  |
| --ink frame vs --c-G | #000000 | #E2C400 | 12.13 |  | 12.13 |  |
| --ink frame vs --c-E | #000000 | #4A86E8 | 5.87 |  | 5.87 |  |
| --ink frame vs --c-D | #000000 | #2FAE4E | 7.28 |  | 7.28 |  |

### Root ink frame vs fill (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --c-C | #000000 | #E57697 | 7.37 |  | 7.37 |  |
| --ink frame vs --c-A | #000000 | #FFC08B | 13.17 |  | 13.17 |  |
| --ink frame vs --c-G | #000000 | #9E9001 | 6.44 |  | 6.44 |  |
| --ink frame vs --c-E | #000000 | #6B9CF9 | 7.75 |  | 7.75 |  |
| --ink frame vs --c-D | #000000 | #6FDDDC | 13.05 |  | 13.05 |  |

### Root ink frame vs fill (neutral)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --ink frame vs --n-ct | #000000 | #9AA6B2 | 8.47 |  | 8.47 |  |
| --ink frame vs --n-other | #000000 | #D0D6DC | 14.33 |  | 14.33 |  |

### Hatch (nut substitute) (std)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #F19A93 | #FFFFFF | 2.14 |  | **2.14 ✗** |  |
| --h-C stripe vs --c-C stripe | #F19A93 | #E5483A | 1.84 |  | **1.84 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #F7BF73 | #FFFFFF | 1.66 |  | **1.66 ✗** |  |
| --h-A stripe vs --c-A stripe | #F7BF73 | #F08A00 | 1.51 |  | **1.51 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #EFDF73 | #FFFFFF | 1.36 |  | **1.36 ✗** |  |
| --h-G stripe vs --c-G stripe | #EFDF73 | #E2C400 | 1.27 |  | **1.27 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #9BBCF2 | #FFFFFF | 1.92 |  | **1.92 ✗** |  |
| --h-E stripe vs --c-E stripe | #9BBCF2 | #4A86E8 | 1.86 |  | **1.86 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #8DD29E | #FFFFFF | 1.77 |  | **1.77 ✗** |  |
| --h-D stripe vs --c-D stripe | #8DD29E | #2FAE4E | 1.63 |  | **1.63 ✗** | stripe-to-stripe: the hatch pattern itself |

### Hatch (nut substitute) (cb)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --h-C stripe vs board | #F1B4C6 | #FFFFFF | 1.74 |  | **1.74 ✗** |  |
| --h-C stripe vs --c-C stripe | #F1B4C6 | #E57697 | 1.63 |  | **1.63 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-A stripe vs board | #FFDCBF | #FFFFFF | 1.29 |  | **1.29 ✗** |  |
| --h-A stripe vs --c-A stripe | #FFDCBF | #FFC08B | 1.24 |  | **1.24 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-G stripe vs board | #CAC273 | #FFFFFF | 1.83 |  | **1.83 ✗** |  |
| --h-G stripe vs --c-G stripe | #CAC273 | #9E9001 | 1.78 |  | **1.78 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-E stripe vs board | #AEC9FC | #FFFFFF | 1.68 |  | **1.68 ✗** |  |
| --h-E stripe vs --c-E stripe | #AEC9FC | #6B9CF9 | 1.61 |  | **1.61 ✗** | stripe-to-stripe: the hatch pattern itself |
| --h-D stripe vs board | #B0ECEC | #FFFFFF | 1.31 |  | **1.31 ✗** |  |
| --h-D stripe vs --c-D stripe | #B0ECEC | #6FDDDC | 1.23 |  | **1.23 ✗** | stripe-to-stripe: the hatch pattern itself |

### Tabs

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected tab underline (--text) vs page bg | #000000 | #DCDCDC | 15.31 |  | 15.31 |  |
| tab bar rule (--line) vs page bg | #4A4A4A | #DCDCDC | 6.46 |  | 6.46 |  |
| selected sub-tab fill (--panel) vs page bg | #FFFFFF | #DCDCDC | 1.37 |  | **1.37 ✗** |  |
| selected sub-tab underline vs its fill | #000000 | #FFFFFF | 21.00 |  | 21.00 |  |

### Controls

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| btn in .head: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn in .head: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| sel.gold in .bar: gold fill vs surroundings (border transparent) | #FFC400 | #DCDCDC | 1.16 |  | **1.16 ✗** | the gold Key select has no border; its boundary is the fill alone |
| track in .bar: fill vs surroundings (no border) | #E6E6E6 | #DCDCDC | 1.10 |  | **1.10 ✗** | track: identified by the labels inside it |
| sel in .bar: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn in .bar: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn in .ppanel: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn in .ppanel: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| track in .plist: fill vs surroundings (no border) | #E6E6E6 | #DCDCDC | 1.10 |  | **1.10 ✗** | track: identified by the labels inside it |
| track in .bar: fill vs surroundings (no border) | #E6E6E6 | #FFFFFF | 1.25 |  | **1.25 ✗** | track: identified by the labels inside it |
| track in .tmenu: fill vs surroundings (no border) | #E6E6E6 | #FFFFFF | 1.25 |  | **1.25 ✗** | track: identified by the labels inside it |
| chip in .sumrow: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn in .sumrow: fill vs surroundings (no border) | #DCDCDC | #DCDCDC | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .plist: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |
| btn (pressed) in .head: fill vs surroundings (border transparent) | #ECECEC | #DCDCDC | 1.16 | 1.5px --text ring vs surroundings 15.31 | 15.31 | pressed toggle |
| btn in .page: border vs surroundings | #000000 | #FFFFFF | 21.00 | fill vs surroundings 1.00 | 21.00 |  |
| btn in .card: border vs surroundings | #000000 | #FFFFFF | 21.00 | fill vs surroundings 1.00 | 21.00 |  |
| btn in .card: border vs surroundings | #000000 | #FFFFFF | 21.00 | fill vs surroundings 1.00 | 21.00 |  |
| btn in .acard: fill vs surroundings (no border) | #FFFFFF | #FFFFFF | 1.00 |  | **1.00 ✗** | link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card |
| btn in .page: border vs surroundings | #000000 | #DCDCDC | 15.31 | fill vs surroundings 1.37 | 15.31 |  |

### Segmented

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| selected segment (gold): fill vs track, .bar | #FFC400 | #E6E6E6 | 1.28 | ring vs track 16.83 | 16.83 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .bar | #E6E6E6 | #E6E6E6 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .bar | #ECECEC | #E6E6E6 | 1.06 | ring vs track 16.83 | 16.83 | state also shown by 1.5px --text ring and bold label |
| selected segment (gray): fill vs track, .plist | #ECECEC | #E6E6E6 | 1.06 | ring vs track 16.83 | 16.83 | state also shown by 1.5px --text ring and bold label |
| unselected segment (transparent) vs track, .plist | #E6E6E6 | #E6E6E6 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| unselected segment (transparent) vs track, .tmenu | #E6E6E6 | #E6E6E6 | 1.00 |  | **1.00 ✗** | no fill/boundary: identified by its label only |
| selected segment (gray): fill vs track, .tmenu | #ECECEC | #E6E6E6 | 1.06 | ring vs track 16.83 | 16.83 | state also shown by 1.5px --text ring and bold label |

### Swatches

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| .pchip-sw #E5483A vs its chip/row (std) | #E5483A | #ECECEC | 3.34 |  | 3.34 |  |
| .pchip-sw #F08A00 vs its chip/row (std) | #F08A00 | #ECECEC | 2.13 |  | **2.13 ✗** |  |
| .pchip-sw #2FAE4E vs its chip/row (std) | #2FAE4E | #FFFFFF | 2.88 |  | **2.88 ✗** |  |
| .pchip-sw #E5483A vs its chip/row (std) | #E5483A | #FFFFFF | 3.95 |  | 3.95 |  |
| .pchip-sw #F08A00 vs its chip/row (std) | #F08A00 | #FFFFFF | 2.52 |  | **2.52 ✗** |  |
| .pchip-sw #E2C400 vs its chip/row (std) | #E2C400 | #FFFFFF | 1.73 |  | **1.73 ✗** |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #ECECEC | 2.41 |  | **2.41 ✗** |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #ECECEC | 1.35 |  | **1.35 ✗** |  |
| .pchip-sw #6FDDDC vs its chip/row (cb) | #6FDDDC | #FFFFFF | 1.61 |  | **1.61 ✗** |  |
| .pchip-sw #E57697 vs its chip/row (cb) | #E57697 | #FFFFFF | 2.85 |  | **2.85 ✗** |  |
| .pchip-sw #FFC08B vs its chip/row (cb) | #FFC08B | #FFFFFF | 1.60 |  | **1.60 ✗** |  |
| .pchip-sw #9E9001 vs its chip/row (cb) | #9E9001 | #FFFFFF | 3.26 |  | 3.26 |  |
| .vsw #2FAE4E vs its chip/row (std) | #2FAE4E | #E6E6E6 | 2.31 |  | **2.31 ✗** |  |
| .vsw #E5483A vs its chip/row (std) | #E5483A | #E6E6E6 | 3.16 |  | 3.16 |  |
| .vsw #F08A00 vs its chip/row (std) | #F08A00 | #E6E6E6 | 2.02 |  | **2.02 ✗** |  |
| .vsw #E2C400 vs its chip/row (std) | #E2C400 | #E6E6E6 | 1.39 |  | **1.39 ✗** |  |
| .vsw #4A86E8 vs its chip/row (std) | #4A86E8 | #E6E6E6 | 2.87 |  | **2.87 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #E6E6E6 | 1.29 |  | **1.29 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #E6E6E6 | 2.28 |  | **2.28 ✗** |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #E6E6E6 | 1.28 |  | **1.28 ✗** |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #E6E6E6 | 2.61 |  | **2.61 ✗** |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #E6E6E6 | 2.17 |  | **2.17 ✗** |  |
| .vsw #2FAE4E vs its chip/row (std) | #2FAE4E | #ECECEC | 2.44 |  | **2.44 ✗** |  |
| .vsw #E5483A vs its chip/row (std) | #E5483A | #ECECEC | 3.34 |  | 3.34 |  |
| .vsw #E5483A vs its chip/row (std) | #E5483A | #FFFFFF | 3.95 |  | 3.95 |  |
| .vsw #F08A00 vs its chip/row (std) | #F08A00 | #FFFFFF | 2.52 |  | **2.52 ✗** |  |
| .vsw #E2C400 vs its chip/row (std) | #E2C400 | #FFFFFF | 1.73 |  | **1.73 ✗** |  |
| .vsw #4A86E8 vs its chip/row (std) | #4A86E8 | #FFFFFF | 3.58 |  | 3.58 |  |
| .vsw #2FAE4E vs its chip/row (std) | #2FAE4E | #FFFFFF | 2.88 |  | **2.88 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #ECECEC | 1.36 |  | **1.36 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #ECECEC | 2.41 |  | **2.41 ✗** |  |
| .vsw #E57697 vs its chip/row (cb) | #E57697 | #FFFFFF | 2.85 |  | **2.85 ✗** |  |
| .vsw #FFC08B vs its chip/row (cb) | #FFC08B | #FFFFFF | 1.60 |  | **1.60 ✗** |  |
| .vsw #9E9001 vs its chip/row (cb) | #9E9001 | #FFFFFF | 3.26 |  | 3.26 |  |
| .vsw #6B9CF9 vs its chip/row (cb) | #6B9CF9 | #FFFFFF | 2.71 |  | **2.71 ✗** |  |
| .vsw #6FDDDC vs its chip/row (cb) | #6FDDDC | #FFFFFF | 1.61 |  | **1.61 ✗** |  |

### Lit card / chosen row / chip

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| pchip on: 1.5px ring vs outside | #000000 | #DCDCDC | 15.31 | ring vs own fill 17.78; fill vs outside 1.16 | 17.78 |  |
| TD: 1.5px ring vs outside | #000000 | #FFFFFF | 21.00 | ring vs own fill 17.78; fill vs outside 1.18 | 21.00 |  |
| acard lit: 1.5px ring vs outside | #000000 | #DCDCDC | 15.31 | ring vs own fill 21.00; fill vs outside 1.37 | 21.00 |  |
| iname on: 1.5px ring vs outside | #000000 | #FFFFFF | 21.00 | ring vs own fill 17.78; fill vs outside 1.18 | 21.00 |  |

### Focus ring (--link, 2px, offset 2px)

| item | a | b | ratio | other cue(s) | best (verdict) | note |
|---|---|---|---|---|---|---|
| --link vs --bg | #0034A0 | #DCDCDC | 7.66 |  | 7.66 |  |
| --link vs --panel | #0034A0 | #FFFFFF | 10.51 |  | 10.51 |  |
| --link vs --panel2 | #0034A0 | #FFFFFF | 10.51 |  | 10.51 |  |
| --link vs --track | #0034A0 | #E6E6E6 | 8.42 |  | 8.42 |  |
| --link vs --ctl | #0034A0 | #FFFFFF | 10.51 |  | 10.51 |  |
| --link vs --ctl-hover | #0034A0 | #ECECEC | 8.89 |  | 8.89 |  |


## Note: open-square marker border
The DOM read did not catch an open-square tile in the sampled states, so this row is from the computed tokens (the border is `--edge`, neck.jsx `ring()`), on the board `--panel2`: Dark 3.63, Stage 3.64, Light 4.39, High contrast 21.00 — all ≥ 3:1. The text-contrast crawl did measure open-marker labels (muted on board: 5.59–13.36:1).
