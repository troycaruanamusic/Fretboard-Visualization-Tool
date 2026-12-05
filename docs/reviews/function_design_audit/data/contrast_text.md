# Text contrast (WCAG 2.x 1.4.3) — Fretboard Trainer v0.57

Method: headless Google Chrome (Linux) via Playwright at 1366×768; every visible element with its own text node (plus select/input values) in 19 states (Scale default, pos=all, pos=2, Filter open, list=pos, dots=neutral (+pos=all), other=shown, labels=name, a chosen run, Chord voicing cards/rows/all/inkey, Identify with an open C shape, Modes with a row opened, Settings, Saved, Help) × 4 themes × 2 palettes (Standard, Color-safe `cb`). Colors are the browser’s computed values. Effective background = ancestors’ background colors and gradient stops composited in sRGB with cumulative opacity; for gradients (split markers, hatch) each stop is a candidate and the worst is reported. Thresholds: 4.5:1; 3:1 for large text (≥24 px, or ≥18.66 px and weight ≥700). De-duplicated by (role, selector, fg, bg, size, weight); “std+cb” = identical in both palettes.

Limits: fonts are the Linux system-ui fallback, not a phone’s; anti-aliasing not modeled; text over thin lines (strings under open-marker / ghost labels) is measured against the cell background only (see contrast_nontext.md for label-vs-string); hover/focus states not crawled; overlapping non-ancestor layers (e.g. a sticky board over content) are not modeled. Disabled controls are listed but marked exempt (WCAG 1.4.3 exempts inactive components).

## Summary

| Theme | distinct pairs | failing (non-exempt) | failing (disabled, exempt) |
|---|---|---|---|
| dark | 203 | 0 | 2 |
| stage | 203 | 0 | 2 |
| light | 203 | 0 | 2 |
| contrast | 202 | 0 | 2 |

## dark

### Failures

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| button (disabled) — EXEMPT (disabled) | #838B95 #838B95 | #222E3A #222E3A | **4.03** | 4.5 | 14px/500 | std+cb | saved | ▲ |
| button (disabled) — EXEMPT (disabled) | #7F8790 #7F8790 | #1C2430 #1C2430 | **4.27** | 4.5 | 14px/500 | std+cb | dots_neutral, dots_neutral_all, filter_open, labels_name… | − |

### 12 lowest passing pairs (grouped by fg/bg/size/weight; roles joined)

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| marker label on --c-G fill [neck] | #16232F --ink | #9E9001 --c-G (worst of 2 stops: --c-A, --c-G) | **4.9** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 6 |
| marker label on --c-G fill (root) [neck]; marker label on --c-G fill [neck]; marker label on --c-G fill [mini neck]; marker label on --c-G fill (root) [mini neck] | #16232F --ink | #9E9001 --c-G (worst of 2 stops: --c-G, --c-E) | **4.9** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | R |
| muted text (.text-muted) in .pchip; muted text (.text-muted) in .iname | #A9B6C4 --muted(=--n-other) | #344253 --ctl-hover | **4.96** | 4.5 | 12.5px/400 | std+cb | identify_shape, run_chosen, scale_pos2, scale_pos5_hatch | 6·3 |
| In key strip cell text (form name, muted) | #A9B6C4 --muted(=--n-other) | #344253 --ctl-hover | **4.96** | 4.5 | 11px/400 | std+cb | chord_inkey | A form |
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #16232F --ink | #E5766B --c-C (worst of 2 stops: --c-D, --c-C) | **5.42** | 4.5 | 11px/800 | std | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #16232F --ink | #E5766B --c-C (worst of 2 stops: --c-C, --c-A) | **5.42** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #16232F --ink | #E57697 --c-C (worst of 2 stops: --c-D, --c-C) | **5.6** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #16232F --ink | #E57697 --c-C (worst of 2 stops: --c-C, --c-A) | **5.6** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-E fill [neck] | #16232F --ink | #6B9CF9 --c-E (worst of 2 stops: --c-E, --c-D) | **5.89** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-E fill [neck]; marker label on --c-E fill (root) [neck]; marker label on --c-E fill (root) [mini neck]; marker label on --c-E fill [mini neck] | #16232F --ink | #6B9CF9 --c-E (worst of 2 stops: --c-E, --c-D) | **5.89** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | 3 |
| muted text (.text-muted) in .bar | #A9B6C4 --muted(=--n-other) | #2A3645 --ctl | **5.94** | 4.5 | 14px/500 | std+cb | chord_all, dots_neutral, dots_neutral_all, filter_open… | ▾ |
| muted text (.text-muted) in .sumrow | #A9B6C4 --muted(=--n-other) | #2A3645 --ctl | **5.94** | 4.5 | 12.5px/500 | std+cb | dots_neutral_all, run_chosen, scale_all, scale_pos2… | ✕ |

## stage

### Failures

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| button (disabled) — EXEMPT (disabled) | #867775 #867775 | #251417 #251417 | **4.11** | 4.5 | 14px/500 | std+cb | saved | ▲ |
| button (disabled) — EXEMPT (disabled) | #817472 #817472 | #1C0F11 #1C0F11 | **4.17** | 4.5 | 14px/500 | std+cb | dots_neutral, dots_neutral_all, filter_open, labels_name… | − |

### 12 lowest passing pairs (grouped by fg/bg/size/weight; roles joined)

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| marker label on --c-G fill [neck] | #1A0C0E --ink | #9E9001 --c-G (worst of 2 stops: --c-A, --c-G) | **5.84** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 6 |
| marker label on --c-G fill (root) [neck]; marker label on --c-G fill [neck]; marker label on --c-G fill [mini neck]; marker label on --c-G fill (root) [mini neck] | #1A0C0E --ink | #9E9001 --c-G (worst of 2 stops: --c-G, --c-E) | **5.84** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | R |
| muted text (.text-muted) in .pchip; muted text (.text-muted) in .iname | #B9A39C --muted(=--n-other) | #371F23 --ctl-hover | **6.35** | 4.5 | 12.5px/400 | std+cb | identify_shape, run_chosen, scale_pos2, scale_pos5_hatch | 6·3 |
| In key strip cell text (form name, muted) | #B9A39C --muted(=--n-other) | #371F23 --ctl-hover | **6.35** | 4.5 | 11px/400 | std+cb | chord_inkey | A form |
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #1A0C0E --ink | #E5766B --c-C (worst of 2 stops: --c-D, --c-C) | **6.47** | 4.5 | 11px/800 | std | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #1A0C0E --ink | #E5766B --c-C (worst of 2 stops: --c-C, --c-A) | **6.47** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #1A0C0E --ink | #E57697 --c-C (worst of 2 stops: --c-D, --c-C) | **6.68** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #1A0C0E --ink | #E57697 --c-C (worst of 2 stops: --c-C, --c-A) | **6.68** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
| muted text (.text-muted) in .bar | #B9A39C --muted(=--n-other) | #2C181B --ctl | **7.01** | 4.5 | 14px/500 | std+cb | chord_all, dots_neutral, dots_neutral_all, filter_open… | ▾ |
| muted text (.text-muted) in .sumrow | #B9A39C --muted(=--n-other) | #2C181B --ctl | **7.01** | 4.5 | 12.5px/500 | std+cb | dots_neutral_all, run_chosen, scale_all, scale_pos2… | ✕ |
| marker label on --c-E fill [neck] | #1A0C0E --ink | #6B9CF9 --c-E (worst of 2 stops: --c-E, --c-D) | **7.03** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-E fill [neck]; marker label on --c-E fill (root) [neck]; marker label on --c-E fill (root) [mini neck]; marker label on --c-E fill [mini neck] | #1A0C0E --ink | #6B9CF9 --c-E (worst of 2 stops: --c-E, --c-D) | **7.03** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | 3 |

## light

### Failures

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| button (disabled) — EXEMPT (disabled) | #747E8A #747E8A | #D2DCE8 #D2DCE8 | **2.98** | 4.5 | 14px/500 | std+cb | dots_neutral, dots_neutral_all, filter_open, labels_name… | − |
| button (disabled) — EXEMPT (disabled) | #7C858F #7C858F | #E4EAF2 #E4EAF2 | **3.09** | 4.5 | 14px/500 | std+cb | saved | ▲ |

### 12 lowest passing pairs (grouped by fg/bg/size/weight; roles joined)

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #16232F --ink | #DC6A5F --c-C (worst of 2 stops: --c-D, --c-C) | **4.77** | 4.5 | 11px/800 | std | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #16232F --ink | #DC6A5F --c-C (worst of 2 stops: --c-C, --c-A) | **4.77** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-G fill [neck] | #16232F --ink | #9E9001 --c-G (worst of 2 stops: --c-A, --c-G) | **4.9** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 6 |
| marker label on --c-G fill (root) [neck]; marker label on --c-G fill [neck]; marker label on --c-G fill [mini neck]; marker label on --c-G fill (root) [mini neck] | #16232F --ink | #9E9001 --c-G (worst of 2 stops: --c-G, --c-E) | **4.9** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | R |
| marker label on --c-E fill (root) [neck]; marker label on --c-E fill [neck]; marker label on --c-E fill (root) [mini neck]; marker label on --c-E fill [mini neck] | #16232F --ink | #6690D8 --c-E (worst of 2 stops: --c-G, --c-E) | **4.98** | 4.5 | 11px/800 | std | chord_all, chord_voicing, filter_open, identify_shape… | R |
| marker label on --c-E fill [neck] | #16232F --ink | #6690D8 --c-E (worst of 2 stops: --c-E, --c-D) | **4.98** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| muted text (.text-muted) in .pchip; muted text (.text-muted) in .iname | #405064 --muted | #C4D0DD --ctl-hover | **5.26** | 4.5 | 12.5px/400 | std+cb | identify_shape, run_chosen, scale_pos2, scale_pos5_hatch | 6·3 |
| In key strip cell text (form name, muted) | #405064 --muted | #C4D0DD --ctl-hover | **5.26** | 4.5 | 11px/400 | std+cb | chord_inkey | A form |
| marker label on --c-D fill [neck]; marker label on --c-D fill (root) [neck]; marker label on --c-D fill (root) [mini neck]; marker label on --c-D fill [mini neck] — EXEMPT (disabled) | #16232F --ink | #4FA864 --c-D | **5.41** | 4.5 | 11px/800 | std | chord_voicing, identify_shape, scale_all, scale_pos5_hatch | 3 |
| marker label on --c-D fill [neck] — EXEMPT (disabled) | #16232F --ink | #4FA864 --c-D | **5.41** | 4.5 | 11px/500 | std | scale_all, scale_pos5_hatch | 2 |
| segment (unselected) | #405064 --muted | #CBD6E2 --track | **5.59** | 4.5 | 14px/500 | std+cb | chord_all, chord_inkey, chord_voicing, chord_voicing_rows… | Minor |
| muted label on open (secondary/filtered) marker [neck] | #405064 --muted | #CBD6E2 --track | **5.59** | 4.5 | 11px/800 | std+cb | run_chosen, scale_pos2 | 3 |

## contrast

### Failures

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| button (disabled) — EXEMPT (disabled) | #777777 #777777 | #EEEEEE #EEEEEE | **3.86** | 4.5 | 14px/500 | std+cb | dots_neutral, dots_neutral_all, filter_open, labels_name… | − |
| button (disabled) — EXEMPT (disabled) | #808080 #808080 | #FFFFFF --panel(=--panel2,--ctl) | **3.98** | 4.5 | 14px/500 | std+cb | saved | ▲ |

### 12 lowest passing pairs (grouped by fg/bg/size/weight; roles joined)

| Role | fg | bg | ratio | need | size/wt | palette | states | sample |
|---|---|---|---|---|---|---|---|---|
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #E5483A --c-C (worst of 2 stops: --c-D, --c-C) | **5.32** | 4.5 | 11px/800 | std | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #E5483A --c-C (worst of 2 stops: --c-C, --c-A) | **5.32** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-E fill (root) [neck]; marker label on --c-E fill [neck]; marker label on --c-E fill (root) [mini neck]; marker label on --c-E fill [mini neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #4A86E8 --c-E (worst of 2 stops: --c-G, --c-E) | **5.87** | 4.5 | 11px/800 | std | chord_all, chord_voicing, filter_open, identify_shape… | R |
| marker label on --c-E fill [neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #4A86E8 --c-E (worst of 2 stops: --c-E, --c-D) | **5.87** | 4.5 | 11px/500 | std | filter_open, labels_name, list_pos, other_shown… | 2 |
| marker label on --c-G fill [neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #9E9001 --c-G (worst of 2 stops: --c-A, --c-G) | **6.44** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 6 |
| marker label on --c-G fill (root) [neck]; marker label on --c-G fill [neck]; marker label on --c-G fill [mini neck]; marker label on --c-G fill (root) [mini neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #9E9001 --c-G (worst of 2 stops: --c-G, --c-E) | **6.44** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, filter_open, identify_shape… | R |
| marker label on --c-D fill [neck]; marker label on --c-D fill (root) [neck]; marker label on --c-D fill (root) [mini neck]; marker label on --c-D fill [mini neck] — EXEMPT (disabled) | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #2FAE4E --c-D | **7.28** | 4.5 | 11px/800 | std | chord_voicing, identify_shape, scale_all, scale_pos5_hatch | 3 |
| marker label on --c-D fill [neck] — EXEMPT (disabled) | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #2FAE4E --c-D | **7.28** | 4.5 | 11px/500 | std | scale_all, scale_pos5_hatch | 2 |
| marker label on --c-C fill [neck]; marker label on --c-C fill (root) [neck]; marker label on --c-C fill [mini neck]; marker label on --c-C fill (root) [mini neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #E57697 --c-C (worst of 2 stops: --c-D, --c-C) | **7.37** | 4.5 | 11px/800 | cb | chord_all, chord_voicing, chord_voicing_rows, filter_open… | 3 |
| marker label on --c-C fill [neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #E57697 --c-C (worst of 2 stops: --c-C, --c-A) | **7.37** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
| Clear all link | #0034A0 --link | #DCDCDC --bg | **7.66** | 4.5 | 14px/400 | std+cb | dots_neutral_all, run_chosen, scale_all, scale_pos2… | Clear all |
| marker label on --c-E fill [neck] | #000000 --text(=--edge,--on-sel,--ink,--nut,--dot-edge) | #6B9CF9 --c-E (worst of 2 stops: --c-E, --c-D) | **7.75** | 4.5 | 11px/500 | cb | filter_open, labels_name, list_pos, other_shown… | 2 |
