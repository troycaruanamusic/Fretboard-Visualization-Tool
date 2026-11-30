# Colour-blind CAGED option · mock-up round (29 Nov 2026)

BACKLOG §1 item 5 (review U13, §6.1). Docs only: no app code changed. Base: `main` de422a6 (PR #35 merged, v0.54).

- Design canvas: https://claude.ai/artifact/SQcUaNcPuHYzFcrm8edKs8 ("Fretboard Trainer: colour-blind CAGED option mock-up"): palettes and figures; the More panel on a 390 px phone (Dark, Light); All positions in each theme, current and proposed, under typical vision, deuteranopia and protanopia.
- Figures: `cvd_caged_2026-11-29/cvd_option.py` (search and figures; `--report` reprints them without searching), output in `figures.txt` and `figures.json`.
- Screenshots: `cvd_caged_2026-11-29/capture_necks.py` and `capture_phone.py` take them from the built v0.54 page with the colours injected as CSS and colour vision simulated by an SVG colour matrix. The phone's third segment is drawn into the page for the picture only.

## Proposal
A third Dot colour choice, **Colour-blind**, beside CAGED and Neutral (More → Dot colour; the three fit one row at 360 and 390 px). One set for all four themes; CAGED stays the default and keeps its colours.

| Window | C | A | G | E | D |
|---|---|---|---|---|---|
| Colour-blind | `#E57697` rose | `#FFC08B` peach | `#9E9001` olive-gold | `#6B9CF9` blue | `#6FDDDC` turquoise |

Each window differs from its neighbours in lightness as well as hue (A light, G dark, E mid, D light, C mid). Red-green loss flattens hue but keeps lightness and the blue-yellow axis, so those carry the difference. G moves furthest from its current colour (yellow to olive-gold) and D next (green to turquoise). Root frame, split fills, hatch, ruler names and ink labels are unchanged.

## Figures (FACT, computed; reading them is INFERENCE)
Method as review §6.1: Machado, Oliveira and Fernandes (2009) at full severity in linear RGB, ΔE2000, WCAG 2 contrast. Tritanopia added. Current figures reproduce §6.1.

Lowest ΔE2000 between any two windows, current → proposed (the adjacent pairs C–A, A–G, G–E, E–D, D–C are the same or higher):

| Theme | Typical | Deuteranopia | Protanopia | Tritanopia |
|---|---|---|---|---|
| Dark | 21.6 → 26.9 | 7.0 → 19.6 | 8.7 → 19.3 | 8.8 → 14.4 |
| Stage | 21.6 → 26.9 | 7.0 → 19.6 | 8.7 → 19.3 | 8.8 → 14.4 |
| Light | 20.4 → 26.9 | 3.5 → 19.6 | 7.1 → 19.3 | 6.8 → 14.4 |
| High contrast | 23.8 → 26.9 | 5.2 → 19.6 | 5.8 → 19.3 | 12.5 → 14.4 |

- No pair in any theme or vision falls under 14. Today 11 of the 16 theme × vision cells have a pair under 10.
- Label ink on fill, lowest of typical, deuteranopia and protanopia: Dark 4.4 → 4.6, Stage 5.4 → 5.7, Light 3.8 → 4.6, High contrast 3.9 → 6.2 (: 1). Every proposed fill meets 4.5 : 1 for its label; today the C marker falls under it with protanopia in Dark, Light and High contrast.
- Fill against the neck's ground (`--panel2`), typical vision, lowest: Dark 5.3 → 4.8, Stage 6.3 → 5.7, Light 2.2 → 1.5, High contrast 1.7 → 1.6. In Light and High contrast the 1 px dot edge carries the marker, as it does today; A and D are the faintest there. The review's figures used `--panel`; ΔE does not depend on it.
- How the set was found: a seeded random search in OKLCH with refinement, each letter kept in a hue family near its current one, chroma 0.07 to 0.15 (a colour, not a grey, and no neon). Constraints: label 4.6 : 1 in every theme under typical, deuteranopia and protanopia; fill on the Light and High contrast grounds 1.5 : 1 or more. Objective: the worst pair of any two windows over typical, deuteranopia, protanopia and tritanopia (tritanopia weighted down, being rare). A set for Dark and Stage and one for Light and High contrast, searched separately, did no better (worst pair 19.1 and 19.3, against 19.3 for the shared set), so one set serves all four themes. The Dark and Stage search did find a near-equal set that keeps G yellow: `#FAA5A8` `#DF8129` `#F1F97A` `#789FDC` `#25FEFF` (C pink, A orange, G pale yellow, E blue, D bright cyan; not in the canvas); it would mean two sets to keep (HANDOFF §4 item 20 b).
- Limits: a simulation at full severity; anomalous trichromats (most red-green colour-blind people) see between typical and the figures. The threshold of 10 is a judgment. No colour-blind player has looked at either set; the hands-on test should include one (review §7).

## Calls Claude made (TC to confirm; HANDOFF §4 items 18–21)
1. Where the choice lives and whether the link carries it (item 18).
2. The name, Colour-blind (item 19).
3. The set as above, one for all themes (item 20).
4. Scope: every place CAGED colours appear (item 21). Today Dot colour changes only the dots on the neck; the CAGED colours also colour the ruler, the path list, the voicing cards, Identify and In key (`neck.jsx`, `pathlist.jsx`, `atlaschords.jsx`, `atlasidentify.jsx`, `chords.jsx`, all through the `--c-*` variables).

## Built (v0.55, 29 Nov)
TC answered items 18–21 b, a, a, a; built as the notes below, `data-dots="cb"` per browser. `cvd_option.py --report` now reads `core/design.css`; `figures_shipped.txt` matches `figures.txt`. Build screenshots: `capture_build.py`. Record: `docs/CHANGELOG.md` v0.55.

## Build notes (for the build round)
- `core/design.css`: one block that sets `--c-C` … `--c-D` to the set and the hatch `--h-*` as the Light themes do (55 % mix with white), on whatever carries the choice (item 18: `<html data-dots="cb">` for a per-browser choice; the neck and the views it colours for a link choice).
- `url.js`: `dots` accepts a third value if the link carries it (item 18 a); old links read as now.
- `neck.jsx`: the Dot colour track takes three cells; with Colour-blind, dots behave as CAGED (`caged` true).
- Help: the Dot colour sentence names Colour-blind.
- Checks: the figures script on the final values; screenshots in four themes; the device pass's Light and High contrast lines for the faint A and D.
