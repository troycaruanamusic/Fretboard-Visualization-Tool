# Typographic inventory — Fretboard Trainer v0.57

## Method and limits

- Headless Google Chrome on Linux (Playwright). Every visible element that owns a non-blank text node, plus each `<select>` (its shown option), in all 15 views at phone-portrait 390×844 (dsf 2, touch), laptop 1366×768 and projector 1920×1080; dark theme; first-run neck size (phone M, laptop/projector L). Elements hidden by `display:none`, `visibility:hidden`, `opacity:0` or `.sr` are skipped; text scrolled off-screen (e.g. the rest of a list) is included in the inventory but not in first-screen counts.
- Values are computed styles (`getComputedStyle`). The resolved face comes from Chrome DevTools `CSS.getPlatformFontsForNode`. **This Linux box resolves `ui-sans-serif` to Inter**; on iOS/macOS it will be SF Pro, on Android Roboto, on Windows Segoe UI, so glyph widths and wrapping will differ (sizes and weights will not).
- Role labels are assigned from the element's class path (scripts/size/size_roles.py).

## Font stacks and embedded fonts

- Declared: `font-family:"FT Music"`
- Declared: `font-family:"FT Music",ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif`
- Declared: `font-family:inherit`
- Computed families seen: `"FT Music", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif` ×12152
- Resolved by Chrome here: Inter-Regular (weight 400), Inter-Medium (weight 500), Inter-SemiBold (weight 600), Inter-Bold (weight 700), Inter-ExtraBold (weight 800)
- Embedded: `@font-face "FT Music"` woff2, ~2,562 bytes, unicode-range U+1D12B (one music glyph each; all other text falls through to the system stack)
- Embedded: `@font-face "FT Music"` woff2, ~732 bytes, unicode-range U+1D12A (one music glyph each; all other text falls through to the system stack)

## Summary

- **11 distinct font sizes (px):** 10.83, 11, 11.5, 12, 12.5, 13, 13.5, 14, 15, 17, 20
- **29 distinct size × weight pairs**; 33 distinct size × weight × transform × letter-spacing styles.
- **Near-duplicate sizes (< 1.5 px apart):** 10.83 / 11 (Δ 0.17); 10.83 / 11.5 (Δ 0.67); 10.83 / 12 (Δ 1.17); 11 / 11.5 (Δ 0.5); 11 / 12 (Δ 1); 11.5 / 12 (Δ 0.5); 11.5 / 12.5 (Δ 1); 12 / 12.5 (Δ 0.5); 12 / 13 (Δ 1); 12.5 / 13 (Δ 0.5); 12.5 / 13.5 (Δ 1); 13 / 13.5 (Δ 0.5); 13 / 14 (Δ 1); 13.5 / 14 (Δ 0.5); 14 / 15 (Δ 1)

### Sizes and their roles

| px | roles |
|---|---|
| 20 | Identify name .iname-big, app title h1 |
| 17 | app title h1 |
| 15 | mute ×, tab |
| 14 | Help body, Help heading, In key strip text, Saved heading, Saved name, Settings segment, button text, card / section title, card title / frets, link button, muted text, segment text, select text, stepper value, summary line |
| 13.5 | sub-tab |
| 13 | Identify full name / degrees, Identify string label, Modes tone, inline info, list row / table cell, mute ×, view description .vdesc |
| 12.5 | Help body, Identify full name / degrees, In key numeral, In key strip text, Saved meta, Saved note, Settings note, card title / frets, fret number, list header .psort / th, list row / table cell, muted text, ruler label, run step chip, small muted note (text-xs), string label, summary chip, voicing tone |
| 12 | Filter description .fdesc, Identify fret number, Identify marker label, Identify string badge |
| 11.5 | tag .atag |
| 11 | In key ladder label, In key strip text, Modes tone degree, Settings caption .cap, caption .cap, marker label, mini-neck marker label, mini-neck string/fret label, secondary marker label, segment number (Position) |
| 10.83 | superscript |

### Distinct size × weight on the first screen, per view

| view | phone-portrait | laptop | projector |
|---|---|---|---|
| 1 | 13 | 13 | 15 |
| 2 | 15 | 15 | 17 |
| 3 | 13 | 15 | 17 |
| 4 | 9 | 14 | 16 |
| 5 | 13 | 13 | 15 |
| 6 | 16 | 15 | 16 |
| 7 | 16 | 15 | 16 |
| 8 | 13 | 15 | 15 |
| 9 | 14 | 17 | 18 |
| 10 | 12 | 12 | 12 |
| 11 | 19 | 18 | 22 |
| 12 | 14 | 14 | 14 |
| 13 | 13 | 13 | 15 |
| 14 | 6 | 6 | 6 |
| 15 | 5 | 5 | 5 |

## Every distinct style

| px | weight | transform | letter-spacing | elements | views | screens | roles (count) |
|---|---|---|---|---|---|---|---|
| 20 | 700 | none | normal | 60 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | laptop, projector | app title h1 (60) |
| 20 | 800 | none | normal | 3 | 11 | laptop, phone, projector | Identify name .iname-big (3) |
| 17 | 700 | none | normal | 30 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | phone | app title h1 (30) |
| 15 | 600 | none | normal | 141 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | laptop, phone, projector | tab (141) |
| 15 | 700 | none | normal | 51 | 1,2,3,4,5,6,7,8,9,10,11,12,13 | laptop, phone, projector | tab (39); mute × (12) |
| 14 | 400 | none | normal | 276 | 2,3,10,11,12,15 | laptop, phone, projector | Help body (207); link button (66); muted text (3) |
| 14 | 500 | none | normal | 785 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | laptop, phone, projector | button text (421); segment text (331); Settings segment (27); muted text (6) |
| 14 | 600 | none | normal | 121 | 1,2,3,4,5,6,7,8,9,10,11,12,13 | laptop, phone, projector | select text (91); summary line (30) |
| 14 | 700 | none | normal | 557 | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | laptop, phone, projector | segment text (194); Help body (90); card title / frets (87); card / section title (63); select text (27); Help heading (24); In key strip text (21); stepper value (18); Settings segment (12); Saved name (12); button text (6); Saved heading (3) |
| 13.5 | 600 | none | normal | 24 | 6,7,8,9 | laptop, phone, projector | sub-tab (24) |
| 13.5 | 700 | none | normal | 12 | 6,7,8,9 | laptop, phone, projector | sub-tab (12) |
| 13 | 400 | none | normal | 3027 | 1,2,3,4,5,6,7,8,9,10,11,12,13 | laptop, phone, projector | list row / table cell (2979); view description .vdesc (39); inline info (9) |
| 13 | 400 | none | 0.5px | 99 | 7 | laptop, phone, projector | list row / table cell (99) |
| 13 | 600 | none | normal | 771 | 1,2,3,4,5,7,10,11,12,13 | laptop, phone, projector | list row / table cell (585); Modes tone (147); Identify string label (36); Identify full name / degrees (3) |
| 13 | 700 | none | normal | 54 | 6,7,11,12 | laptop, phone, projector | list row / table cell (42); mute × (6); inline info (6) |
| 13 | 700 | none | 0.5px | 3 | 11 | laptop, phone, projector | inline info (3) |
| 12.5 | 400 | none | normal | 835 | 1,2,3,4,5,6,7,8,9,11,12,13,14,15 | laptop, phone, projector | fret number (366); ruler label (203); small muted note (text-xs) (174); run step chip (36); voicing tone (18); list row / table cell (14); Saved meta (12); Identify full name / degrees (3); Settings note (3); Saved note (3); Help body (3) |
| 12.5 | 400 | none | 0.5px | 87 | 6,11 | laptop, phone, projector | card title / frets (87) |
| 12.5 | 500 | none | normal | 43 | 2,3,9,10,11,14 | laptop, phone, projector | In key strip text (18); summary chip (12); muted text (10); Saved note (3) |
| 12.5 | 600 | none | normal | 400 | 1,2,3,4,5,6,7,8,9,11,12,13 | laptop, phone, projector | string label (180); list header .psort / th (159); ruler label (58); muted text (3) |
| 12.5 | 700 | none | normal | 309 | 1,2,3,4,5,6,7,8,9,13 | laptop, phone, projector | fret number (249); In key numeral (21); run step chip (18); voicing tone (18); In key strip text (3) |
| 12 | 400 | none | normal | 87 | 4,10,11 | laptop, phone, projector | Identify fret number (78); Filter description .fdesc (9) |
| 12 | 700 | none | normal | 90 | 10,11 | laptop, phone, projector | Identify fret number (54); Identify string badge (36) |
| 12 | 800 | none | normal | 15 | 11 | laptop, phone, projector | Identify marker label (15) |
| 11.5 | 500 | none | normal | 18 | 11 | laptop, phone, projector | tag .atag (18) |
| 11.5 | 600 | none | normal | 1128 | 1,2,3,4,5,6,11,13 | laptop, phone, projector | tag .atag (1128) |
| 11 | 400 | none | normal | 333 | 6,9,11 | laptop, phone, projector | mini-neck string/fret label (312); In key strip text (21) |
| 11 | 500 | none | normal | 714 | 1,2,3,4,5,6,7,8,9,12,13 | laptop, phone, projector | secondary marker label (516); Modes tone degree (147); In key ladder label (36); segment number (Position) (15) |
| 11 | 600 | uppercase | 0.66px | 267 | 1,2,3,4,5,6,7,8,9,10,11,12,13 | laptop, phone, projector | caption .cap (255); Settings caption .cap (12) |
| 11 | 600 | none | normal | 381 | 6,11 | laptop, phone, projector | mini-neck string/fret label (381) |
| 11 | 700 | none | normal | 369 | 6,9,11 | laptop, phone, projector | mini-neck string/fret label (351); In key ladder label (18) |
| 11 | 800 | none | normal | 1041 | 1,2,3,4,5,6,7,8,9,11,13 | laptop, phone, projector | marker label (672); mini-neck marker label (369) |
| 10.83 | 400 | none | normal | 21 | 12 | laptop, phone, projector | superscript (21) |

## Roles

| role | size/weight (count) | views | samples |
|---|---|---|---|
| Filter description .fdesc | 12/400 (9) | 4 | Chord tones: th · Notes outside t · One three-strin |
| Help body | 14/400 (207), 14/700 (90), 12.5/400 (3) | 15 | 1 C to 5 D, cho · 23 Nov 2026 · v · 25 Nov 2026 · v · 26 Nov 2026 · v · 29 Nov 2026 · v · 30 Nov 2026 · v |
| Help heading | 14/700 (24) | 15 | Changes · Chord tab · Examples · Feedback · Identify tab · Modes tab |
| Identify fret number | 12/400 (78), 12/700 (54) | 10,11 | 0 · 1 · 10 · 11 · 12 · 13 |
| Identify full name / degrees | 13/600 (3), 12.5/400 (3) | 11 | C major · R 3 5 · Root po |
| Identify marker label | 12/800 (15) | 11 | 3 · 5 · R |
| Identify name .iname-big | 20/800 (3) | 11 | C |
| Identify string badge | 12/700 (36) | 10,11 | 1 · 2 · 3 · × · ○ |
| Identify string label | 13/600 (36) | 10,11 | A · B · D · E · G · e |
| In key ladder label | 11/500 (36), 11/700 (18) | 9 | 3 · 5 · R · ♭3 · ♭5 |
| In key numeral | 12.5/700 (21) | 9 | I · IV · V · ii · iii · vi |
| In key strip text | 14/700 (21), 12.5/700 (3), 11/400 (21), 12.5/500 (18) | 9 | A form · Am · B° · C · Dm · Em |
| Modes tone | 13/600 (147) | 12 | A · B · C · D · E · F |
| Modes tone degree | 11/500 (147) | 12 | 1 · 2 · 3 · 4 · 5 · 6 |
| Saved heading | 14/700 (3) | 14 | Saved views |
| Saved meta | 12.5/400 (12) | 14 | Chord · All pos · Scale · 5 Dec 2 |
| Saved name | 14/700 (12) | 14 | All five positi · Chord tones in  · Chords in the k · ♭7 of a dominan |
| Saved note | 12.5/500 (3), 12.5/400 (3) | 14 | 4 · Kept in this br |
| Settings caption .cap | 11/600 (12) | 13 | CAGED colors · Hand · Neck size · Theme |
| Settings note | 12.5/400 (3) | 13 | Kept in this br |
| Settings segment | 14/500 (27), 14/700 (12) | 13 | Color-safe · Dark · High contrast · L · Left-handed · Light |
| app title h1 | 17/700 (30), 20/700 (60) | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | Fretboard · Trainer |
| button text | 14/500 (421), 14/700 (6) | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | + · All 33C major v · All positions · Clear shape · Copy link · Delete |
| caption .cap | 11/600 (255) | 1,2,3,4,5,6,7,8,9,10,11,12,13 | Chord · Chords · Dot color · Filter · Find a parent k · Frets |
| card / section title | 14/700 (63) | 1,2,3,4,5,6,7,10,11,12,13 | All positions · C · CAGED forms · C/G · Modes of C majo · Names · No path chosen |
| card title / frets | 14/700 (87), 12.5/400 (87) | 6,11 | 0 3 2 0 1 0 · 12 10 10 x x x · 12 15 14 12 13  · 15 15 14 12 13  · 3 3 2 0 1 0 · 3 3 2 x x x |
| fret number | 12.5/400 (366), 12.5/700 (249) | 1,2,3,4,5,6,7,8,9,13 | 0 · 1 · 10 · 11 · 12 · 13 |
| inline info | 13/400 (9), 13/700 (9) | 11 | Bass · C · C E G C E · Frets · Notes · x 3 2 0 1 0 |
| link button | 14/400 (66) | 2,3,11,12,15 | All five positi · All positions · Changes · Chord tones in  · Chords in the k · Clear all |
| list header .psort / th | 12.5/600 (159) | 1,2,3,4,5,7,12,13 | CAGED form · Deg · Frets ▲ · Inversion · Mode · Name |
| list row / table cell | 13/600 (585), 13/400 (3078), 13/700 (42), 12.5/400 (14) | 1,2,3,4,5,7,12,13 | 0 3 2 0 1 0 · 0–21 · 0–3 · 0–5 · 1 · 1 · R |
| marker label | 11/800 (672) | 1,2,3,4,5,6,7,8,9,13 | 1 · 3 · 5 · R |
| mini-neck marker label | 11/800 (369) | 6,11 | 3 · 5 · R |
| mini-neck string/fret label | 11/600 (381), 11/700 (351), 11/400 (312) | 6,11 | 0 · 1 · 10 · 11 · 12 · 13 |
| mute × | 13/700 (6), 15/700 (12) | 6,7 | × |
| muted text | 14/400 (3), 12.5/500 (10), 12.5/600 (3), 14/500 (6) | 10,11,12 | 1 · 5 · C D E F G A B · Find a parent k · One note per st · Your shape is l |
| ruler label | 12.5/400 (203), 12.5/600 (58) | 1,2,3,4,5,6,7,8,13 | 1C · 2A · 3G · 4E · 5D |
| run step chip | 12.5/700 (18), 12.5/400 (36) | 3 | 2 · 3 · 3·0 · 3·2 · 3·5 · 4·0 |
| secondary marker label | 11/500 (516) | 1,2,3,4,5,6,7,13 | 2 · 3 · 5 · 6 · R |
| segment number (Position) | 11/500 (15) | 8 | 1 · 2 · 3 · 4 · 5 |
| segment text | 14/700 (194), 14/500 (331) | 1,2,3,4,5,6,7,8,9,10,11,12,13 | 1 · 1st · 1–3 · 1–4 · 1–5 · 1–6 |
| select text | 14/700 (27), 14/600 (91) | 1,2,3,4,5,6,7,8,9,10,11,12,13 | 7-fret window · All · C · Degrees · Full neck · Intervals |
| small muted note (text-xs) | 12.5/400 (174) | 1,2,3,4,5,6,7,11,13 | 33 voicings · 38 paths · 4 paths · 5 windows · C major pentato · CAGED form · Ro |
| stepper value | 14/700 (18) | 1,2,3,4,13 | 0–6 · Any |
| string label | 12.5/600 (180) | 1,2,3,4,5,6,7,8,9,13 | A · B · D · E · G · e |
| sub-tab | 13.5/700 (12), 13.5/600 (24) | 6,7,8,9 | All positions · In key · Voicing |
| summary chip | 12.5/500 (12) | 2,3 | All positions · Three strings 1 · ✕ |
| summary line | 14/600 (30) | 1,2,3,4,5,6,7,8,9,13 | C major · C major pentato · C major · I · C |
| superscript | 10.83/400 (21) | 12 | 7 · 7♭5 · 7♯11 |
| tab | 15/700 (39), 15/600 (141) | 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 | Chord · Identify · Modes · Scale |
| tag .atag | 11.5/600 (1128), 11.5/500 (18) | 1,2,3,4,5,6,11,13 | 1C · 2A · 3G · 4E · 5D · A form |
| view description .vdesc | 13/400 (39) | 1,2,3,4,5,6,7,8,9,10,11,12,13 | Every tone of o · One note per st · One scale or mo · One voicing of  · The seven chord · The seven modes |
| voicing tone | 12.5/700 (18), 12.5/400 (18) | 6,7 | 3 · 5 · C · E · G · R |
