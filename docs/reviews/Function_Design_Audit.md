# Fretboard Trainer · function-first design audit (5 Dec 2026)

Docs only: no app code changed; the version stays v0.57. Build audited: `main` b85ab1c (v0.57). PR #41, branch `docs-function-design-audit-2026-12-05`, stacked on PR #40. One of four parallel audits (ChordCharts, Fretboard Trainer, steel app, Tuner); a combining pass follows.

Labels: **Fact** = measured, computed or read from the code or the records · **Inference** = reasoned from facts, not measured · **Opinion** = Claude's call, TC's to confirm.

Files: mock-ups, eye-path figures, contact sheets, measures and scripts in `docs/reviews/function_design_audit/`.

## Summary

- The neck is the product, and on a phone it is not the first thing on the screen. At first run it starts at 70 % of the screen height under 19 controls in seven rows; 76 % of it shows. On Chord · All positions it starts at 94 %. (Fact)
- In a room the labels do not carry. At 1,920 × 1,080 the app draws the same 11 px marker labels as on a laptop: 6.4 arcminutes from 5 m on a 100-inch image, against a 16-arcminute minimum. They read to about 2 m. (Fact)
- The first view shows the densest picture the app can draw: five CAGED windows at once, every marker split in two colors (18 of 18 on the phone, 55 of 55 on the full neck), with a gray ruler, so nothing on the first screen says which color is which position. (Fact)
- Text contrast is clean: no failing pair in any of the four themes, about 200 pairs each. (Fact)
- The Standard CAGED colors fall to ΔE 3.5–8.8 between some pairs under simulated color-vision loss; Color-safe holds at 14.4–19.6. Gold (Key) sits within ΔE 6.4–7.6 of a CAGED color in three themes with typical vision. (Fact)
- Type runs to 11 sizes and 29 size-and-weight pairs, eight of the sizes between 11 and 15 px. The marker label, the text read mid-play, is tied for the smallest. (Fact)

Top changes, by effect on the main jobs: 1 neck first on phones · 2 a Present view for rooms · 3 one shape first, with the ruler as the color key · 4 marker labels sized to the marker · 5 links that open to fit the screen. Mock-ups A–D cover 1–4.

Scope gap (Fact): the brief names Learn and Explore modes and harmony. Learn · Explore, the Harmony tab, Over and the Arpeggio rename are decided (HANDOFF §4 items 45–92) and not built. v0.57 has four tabs: Scale · Chord · Identify · Modes. This audit covers what v0.57 draws and notes what each finding means for the planned build.

## 1. Job statement

### Jobs, ranked
1. **Put one scale or chord on the neck so it can be played from the screen:** where the notes are, which one is the root, what each note is. (Fact: the brief and HANDOFF §3. The ranking is Opinion.)
2. **Show how shapes connect:** one CAGED position to the next, a chord to its scale, the chords of a key.
3. **Change what is shown in a tap or two, and get back to it:** Key, scale or chord, position; Saved; links.
4. **Show it to a room:** the teacher drives, students read from their seats; a link sent to a student opens the same view.
5. **Teach** (decided, not built): Learn, with lessons that reuse the same views.

### Users
- Teens and adults, beginner to intermediate, who can tune and know a handful of chords (Fact: items 55 and 62).
- TC, in his own practice and as the teacher driving the app (Fact: the brief).
- Inference: most students know the open C, A, G, E and D shapes by name, and do not yet read "Position 1 C", interval numbers or a two-color marker without being shown.

### Where it is used
| Context | Distance | Hands | What follows |
|---|---|---|---|
| Phone, upright (Fact) | In the hand 30–40 cm; propped on a stand, knee or amp 50–70 cm (Inference) | On the guitar; looks are glances between phrases; taps are few and one-handed (Inference) | The neck first and whole; labels readable in a glance; controls out of the way |
| Tablet (Fact) | On a music stand, 50–70 cm (Inference) | On the guitar (Inference) | As the phone, with room for a list |
| Laptop (Fact) | 50–65 cm (Inference) | Free: the teacher at the keys | Controls can be dense here |
| Projector or classroom display, 1080p (Fact) | 3–7 m (Inference) | Students cannot touch it | Only large marks carry; room lights wash out dark themes (Inference) |
| TC's practice (Fact) | Any of the above | On the instrument | Fast changes; Stage theme in low light (Inference) |

Every Inference above is listed in "Feedback needed" for TC to confirm or correct.

## 2. Eye path

Method. **Needs** (N1–N3) come from the job statement: on a neck view, N1 the neck, N2 the root, N3 the name of what is shown. **Finds** (F1–F3) are the three strongest spots in a bottom-up saliency model of the first screen (intensity and two color-opponent channels, center-surround at three scales). The model is an Inference: it is not eye tracking and ignores reading order and intent. Layout measures are Fact. Figures: `function_design_audit/eyepath_phone.png`, `eyepath_laptop.png`, `eyepath_sizes.png`; numbers in `data/eyepath.json`, `data/screenshot_metrics.json`, `data/density.md`.

![Eye path, phone](function_design_audit/eyepath_phone.png)

### Phone, 390 × 844 (Fact unless marked)
| View | Neck starts at | Neck on first screen | Controls above it | Saliency: neck / controls | Finds |
|---|---|---|---|---|---|
| Scale, first run | 70 % | 76 % | 19 in 7 rows | 45 % / 33 % | Three note markers |
| Scale, a run chosen | 76 % | 60 % | 21 | 27 % / 42 % | Two markers, then gold "Major" |
| Chord · Voicing | 50 % | 100 % | 15 | 42 % / 13 % | Markers, root |
| Chord · All positions | 94 % | 14 % | 38 | 8 % / 60 % | Two markers at the fold, gold "Major" |
| Chord · In key | 77 % | 62 % | 25 | 28 % / 37 % | Two markers, gold "Major" |
| Identify, a shape tapped | 33 % | 100 % | 9 | 33 % / 5 % | The "CAGED C form" tag twice, a marker |
| Modes | list at 49 % | 31 % of the list | 16 | list 40 % / 25 % | Gold Key, a highlighted tone |
| Saved | list at 27 % | 100 % | 30 | list 45 % / head 12 % | All three in the head |

- Scale, first run: controls cover 57 % of the screen and the neck 28 %. The strings fit; the fret numbers and the ruler are below the fold. 61 text items, 85 words, 15 text styles on the first screen.
- Opening Filter pushes the neck to 104 %: off the first screen.
- Phone on its side: a bare address scrolls to the neck (13 %, whole; the v0.52 rule). Any link does not: the neck starts at 105–170 % of the screen.
- A link with no Frets value opens Full neck on a phone (26 px markers, sideways scroll), not the 7-fret window a bare address gets.

### Laptop, 1,366 × 768, and other sizes (Fact)
| View | Neck starts at | Controls above it | Saliency: neck / controls |
|---|---|---|---|
| Scale, first run | 42 % | 19 | 72 % / 11 % |
| Scale, a run chosen | 42 % | 21 | 54 % / 17 % |
| Chord · Voicing | 48 % | 17 | 64 % / 8 % |
| Chord · All positions | 48 % | 40 | 64 % / 17 % |
| Chord · In key | 48 % | 28 | 56 % / 16 % |
| Identify, a shape tapped | 33 % | 11 | 35 % / 5 % |
| Scale, first run · iPad upright 820 × 1,180 | 37 % | 19 | 48 % / 19 % |
| Scale, first run · projector 1,920 × 1,080 | 30 % | 19 | 62 % / 11 % |

The neck is whole on the first screen in every row. On a laptop and an iPad the eye path is right: neck first, gold Key second.

![Eye path, laptop](function_design_audit/eyepath_laptop.png)

![Eye path, other sizes](function_design_audit/eyepath_sizes.png)

### What the eye needs and what it finds
1. **Scale and Chord, on a phone.** Needs: neck, root, name. Finds: seven rows of controls first, by area and by position; the gold Key block is the strongest spot above the neck in three views. (Fact for the measures; Inference for the order.)
2. **On the neck itself.** Needs: the root first (every shape is built from it), then the shape, then each note's number. Finds: color first. One marker can carry nine cues at once: place, label, size (chord tone or not), label weight, the root's inner frame, one or two fill colors (window), a hatch (a note moved from below the nut), an open square (off the path), a step ring. In the first-run view every marker is a two-color split, and the root's cue is the quietest of the nine: a 2 px frame inside the edge. (Fact for the list and counts; Opinion for the reading.)
3. **The colors have no key on the first screen.** With no position chosen, the dots carry window colors and the ruler is gray; the ruler lights in color only once a position or All positions is chosen. The other key, the Position tags in the runs list, is under the neck: below the fold on a phone and a laptop. (Fact)
4. **In a room.** Needs: markers and labels readable from the back row. Finds: colored squares; the squares carry (23.8 arcminutes at 5 m on a 100-inch image), the labels do not (6.4). The lower third of a 1080p screen is a 13 px table. (Fact)
5. **Lists under the neck.** Needs: which row to tap, by where it sits on the neck. Finds: a bold first column that barely differs: 28 of the 38 runs for C major pentatonic are named "Three strings" (19 of the first 25). The columns that tell rows apart (Per string, Frets, Position) come later. On a phone six rows of list controls come before the first row, 385 px below the list's top. (Fact; the runs list is already up for review, items 6 and 72.)
6. **Identify.** The best first screen in the app: board at 33 %, nine controls. The answer, the chord name (20 px, weight 800), is not among the three strongest spots; the "CAGED C form" tag is. (Fact; Inference that the name should lead.)
7. **Modes.** Gold Key first, highlighted tones next: right. The white fill on a characteristic tone has no visible label; its meaning is given to screen readers only. (Fact)
8. **Saved.** The three strongest spots are head buttons. Each row shows four buttons of one weight (▲ ▼ Rename Delete); the name, which opens the view, reads as plain text. (Fact)
9. **Help.** 6,770 px tall on a phone, as paragraphs with run-in bold heads. (Fact)
10. **Settings.** Four captioned tracks, one line of text. Clear. (Opinion)
11. **Repeats.** The scale's name appears three times on a laptop's first screen (the Key and Scale controls, the summary line, the panel under the neck) and a fourth time in the list header just under it. The panel also holds a standing hint ("tap a row, or ▼ for the first"). (Fact)

Themes and left-handed (Fact): layout and positions are the same in Light, Dark, Stage and High contrast; left-handed mirrors every neck, card and ruler with text in reading order. Sheets: `function_design_audit/sheets/`.

## 3. Inventory and verdicts

Keep, Change or Cut, each tied to a job (J1–J5) from section 1. Verdicts are Opinion; the facts behind them are in section 4.

### Type
| Element | What it is (Fact) | Verdict |
|---|---|---|
| Typeface | The system UI face (San Francisco, Roboto, Segoe UI; Inter in the test browser) plus "FT Music", two embedded glyphs (𝄫 𝄪) | **Keep.** J1: familiar digits, no load cost, works offline. It is also what a template default looks like; identity can come from the neck, not the face. A family face is a combining-pass question |
| 20 px | Title (wide), Identify chord name | **Keep** for the title. **Change** the Identify name to about 28 px: it is that tab's answer (J1) |
| 17 px | Title (phone) | **Change:** one title size |
| 15 px | Tabs | **Keep** (16 in the scale below) |
| 14 px | Buttons, menus, cells, summary line, headings | **Keep:** the base size |
| 13.5 px | Sub-tabs | **Change** to 14 |
| 13 px | View sentence, table cells, Modes tones | **Change** to 14: it is read, not scanned |
| 12.5 px | Fret numbers, string labels, ruler, list headers, chips, Help body | **Change:** Help body to 14; headers and chips to 12; fret numbers, string labels and ruler scale with the neck |
| 12 px | Filter lines, Identify labels | **Keep** |
| 11.5 px | Tags | **Change** to 12 |
| 11 px | Captions, marker labels (S, M, L), Position numbers, Modes degrees | **Change** marker labels to half the marker (J1, mock-up D). Captions to 12 |
| 10 px | XS marker labels | **Keep** (TC 30 Nov) |
| Weights | 400, 500, 600, 700, 800: 29 size-and-weight pairs | **Change** to three: 400 text, 600 controls, 800 chord-tone labels and names |
| Captions | 11 px capitals, letter-spaced, over every group | **Keep** where the control does not name itself (Key: in Light and High contrast the caption is its only sure cue). The style is a template default; fine while it does a job |

Proposed scale: 12 · 14 · 16 · 20, plus marker labels tied to the marker. Five roles in place of 11 sizes.

### Color
| Color | Meaning (Fact) | Verdict |
|---|---|---|
| `--bg`, `--panel`, `--panel2`, `--track` | Page, cards and lists, the board, control troughs and the open-string column | **Keep** |
| `--text`, `--muted` | Text; secondary text and open-marker labels | **Keep** (5.6–21 : 1) |
| `--sel` gold | Key and Major / Minor (HANDOFF §3). Also High contrast's highlighted Modes tone, where `--hot` is the same gold | **Keep** the meaning. **Change** that other use: it gives gold a second meaning in one theme. **Cut** the unused `.pyours` style, which would paint a tag gold. Gold's nearness to a CAGED color goes to the combining pass |
| `--edge`, `--line` | Control borders; dividers and the unlit ruler | **Keep** |
| `--nut`, `--fret` | Nut and fret wires (fret 2.85–3.0 : 1 on the board in Dark, Stage and Light) | **Keep** |
| `--inlay` | Fret markers at 3, 5, 7, 9, 12… (1.6–2.2 : 1) | **Change** to 3 : 1: the inlays are how a player finds a fret (J1; TC 19 Nov asked for clear frets and standard markers) |
| `--c-C/A/G/E/D` | CAGED window membership, used directly (TC) | **Keep.** Typical vision: lowest pair ΔE 20.4–23.8 |
| Color-safe set | The same five for color-vision loss, one set for all themes | **Keep.** The default stays Standard (TC 29 Nov); the figures are in section 4 for the record |
| `--h-*` hatch | A window note below the nut, moved to the next lower string | **Change or cut.** Stripe contrast 1.2–1.9 : 1 and the meaning is in Help only: a cue few will see or decode |
| `--n-ct`, `--n-other` | Neutral dots: chord tone, other note | **Keep** (size and weight back the color) |
| `--hot` | Modes: characteristic tone. Text color in Dark and Stage, gray-blue in Light (2.3 : 1), gold in High contrast | **Change:** one look in every theme with a visible second cue |
| `--link` | Links and the focus ring | **Keep** (links are underlined) |
| Step ring | Double ring on the stepped note | **Keep** |

### Markers
| Element | Verdict |
|---|---|
| Rounded square, corner 27 % (TC 25 Nov) | **Keep** |
| Root: inner ink frame (TC 25 Nov) | **Keep.** It is the quietest cue for the most important note; check in the hands-on test that students find roots (Opinion). No change proposed |
| Two sizes and two weights: chord tone, other note | **Keep:** two cues for one meaning |
| Two-color split (TC 17 Nov) | **Keep** as the All positions picture. **Change** the first-run view so it is not the first thing met (mock-up C) |
| Open square with a muted label, off the path (TC 26 Nov) | **Keep** |
| Round inlays | **Keep** the shape; contrast as above |
| In key outlined shapes | **Keep** (moves to Harmony, item 59) |
| × at the nut | **Keep** |

### Icons and glyphs (Fact: one SVG gear; the rest are text glyphs)
| Glyph | Use | Verdict |
|---|---|---|
| Gear | Settings | **Keep** |
| ☆ ★ | Save, saved | **Keep** |
| ▲ ▼ | Previous and next row (panel under the neck); move up and down (Saved) | **Change:** two meanings. Keep ▲ ▼ for the list; Saved reorders another way or drops reorder |
| ‹ › | Step through a run; slide the Frets window | **Keep:** both mean "along the neck" |
| ◀ ▶ | Previous and next chord (In key) | **Keep** |
| ▸ | Open a mode's details | **Change:** it reads as "play". Use ▾, as Filter does |
| ✕ ▾ − + × ○ | Remove chip, open, stepper, muted, open string | **Keep** |

### Controls
| Control | Verdict |
|---|---|
| Menu (`select`), 34 px and 44 px on touch | **Keep** |
| Gold menu and gold cell for Key | **Keep** (TC) |
| Segmented track: gray thumb, 1.5 px ring, bold | **Keep.** The ring carries the choice where fill does not (Light and High contrast: thumb against track ΔE 1.3–1.6) |
| Position cells: CAGED underline, filled when chosen (TC) | **Keep.** Width to 44 px on touch |
| Buttons, tonal with an edge | **Keep** in the bar. **Change** in the head: four utility buttons carry the same weight as Key and Scale (J3: quieter, or folded on a phone) |
| Tabs and sub-tabs (TC 29 Nov) | **Keep** |
| Filter button "Strings · Highlight · Other notes ▾" | **Change** to "Filter ▾" with a count when a filter is on. The caption above already reads Filter; the label is 249 px wide on a phone |
| Summary line | **Change:** hide while it only repeats Key and Scale; show when it holds a chip |
| Panel under the neck | **Keep** the buttons. **Cut** the standing hint and the repeated name |
| Step chips with a color swatch | **Change:** the swatch is the only thing that names the window. Add its letter or drop the swatch |
| Stepper − value + | **Keep.** Buttons to 44 px wide on touch |
| View sentence under the tabs (TC 30 Nov) | **Keep** the words. On a phone, under the neck (flagged in section 7) |
| Runs list, first column | **Change:** lead with what differs (strings and frets). Goes to the list review, items 6 and 72 |
| Voicing cards, In key strip, Identify names, Modes chart | **Keep** |
| Saved rows | **Change:** the name reads as the main action; ▲ ▼ Rename Delete quieter |
| Help | **Change:** sections that open; body at 14 px |
| Settings panel, toast | **Keep** |

### Layout, spacing, motion
| Element | Fact | Verdict |
|---|---|---|
| Regions | Head · tabs · (sub-tabs) · sentence · bar row 1 · Display row · (Filter panel) · summary line · neck · panel · list | **Change** on phones: neck first (mock-up A). **Keep** on tablet and laptop |
| Sticky neck, 60 % rule (TC 30 Nov) | Pins on phones and laptops | **Keep** |
| First-run sizes (item 8, open) | Upright phone: 7-fret window at M. 1,920 × 1,080: Full neck at L | **Change** the wide end: nothing above L is ever picked (J4) |
| Spacing | 16 px page; 10 × 20 px bar gaps; 30 / 34 px controls, 44 px on touch | **Keep** |
| Corner radii | 4, 6, 8, 12, 16 px; 27 % markers; round inlays | **Change** to three (8 control, 12 surface, 27 % marker). Low priority; combining pass |
| Motion | 0.15 s color transitions; reduced motion honored; markers change at once | **Keep** |

### Elements that carry no meaning, two meanings, or read as a default
- **No meaning:** the repeated scale name (three to four places); the standing hint in the panel; the runs list's first column for most rows; the difference between "no position chosen" and "All positions" on a phone window (the same dots; only the ruler differs).
- **Two meanings:** gold (Key; High contrast's highlighted tone); ▲ ▼ (next row; reorder); gold against CAGED G or A (section 4).
- **Template default** (Opinion): capitals captions over pill controls on navy panels, an outlined button row and a gear. The head and bar read as a settings form. The neck, its markers and its ruler are this app's own.

## 4. Tests

Headless Chrome on Linux; no real device, no WebKit. Detail: `function_design_audit/data/`.

### Contrast (Fact)
- **Text, WCAG 1.4.3:** 19 states × 4 themes × 2 palettes, about 200 distinct pairs a theme. **No failing pair in any theme.** Lowest: ink on Standard C in Light, 4.77 : 1; ink on Color-safe G, 4.90; muted text on a chosen chip in Dark, 4.96. Only disabled buttons fall under 4.5 (2.98–4.27), which WCAG exempts.
- **Non-text, WCAG 1.4.11, under 3 : 1:**
  - Inlays on the board: Dark 2.19, Stage 1.78, Light 1.61, High contrast 1.88.
  - Fret wires: Stage 2.85, Light 2.86 (Dark 3.01).
  - Hatch stripes against their own fill: 1.23–1.86 in every theme.
  - Unlit ruler: 1.29–1.56 (low-key by TC's 17 Nov decision). Lit ruler in Light 2.79, High contrast 2.88.
  - Gold Key menu against the page: Light 1.07, High contrast 1.16 (it has no border).
  - Step-chip and form swatches in Light and High contrast: 1.02–2.89.
  - Segment troughs and the tab rule: 1.02–1.81 (labels and the underline identify them).
  - Everything else reaches 3 : 1: strings, nut, every marker on the board, the root frame (4.77 or more), focus ring, chosen rings.

### Color vision (Fact; a simulation, Machado 2009 at full severity, ΔE00)
Lowest difference between any two CAGED colors (the worst pair named):

| Theme · palette | Typical | Deuteranopia | Protanopia | Tritanopia |
|---|---|---|---|---|
| Dark and Stage · Standard | C–A 21.6 | A–G **7.0** | A–D **8.7** | E–D **8.8** |
| Light · Standard | A–G 20.4 | C–D **3.5** | A–D **7.1** | C–A **6.8** |
| High contrast · Standard | A–G 23.8 | C–D **5.2** | A–D **5.8** | C–A 12.5 |
| Color-safe, every theme | A–G 26.9 | C–D 19.6 | A–G 19.3 | E–D 14.4 |

- Under 10 (bold) is hard to tell apart at marker size. Standard has up to three such pairs for each kind of color-vision loss in every theme; Color-safe has none. These match the shipped figures of 29 Nov within 0.15.
- **Gold against a CAGED color, typical vision:** Dark gold–G 7.6; Stage gold–A 6.4; High contrast gold–G 7.4; Light 13.3. With color-vision loss: as low as 1.1 (Stage, gold–A, tritanopia) and 1.2 (High contrast, gold–G, protanopia). With Color-safe on, gold–A falls to 3.6–3.9 under deuteranopia in Dark and Light.
- In Light, gold differs from the gray controls in hue only (lightness difference 0.1–2.1), so in grayscale the Key menu looks like any other. In High contrast the difference is small (1.16–1.60 : 1).
- Simulated sheets: `sheets/sheet_cvd_sim_dark.jpg`.

### Legibility at viewing distance (Fact for the angles; the distances are assumptions)
Criterion: capital height of at least 16 arcminutes, 20–22 preferred (ANSI/HFES 100-2007 §5.2.4.2, checked). AVIXA's display standard gives about 17 for a room (checked). ISO 9241-303 is often cited for the same figures; not checked. The standard was written for desk displays and is strict for phones: read these as a ranking more than a pass mark.

| Text | Phone 30 cm | Phone 40 cm | iPad 50 cm | Laptop 50 cm | Laptop 65 cm |
|---|---|---|---|---|---|
| Marker label, 11 px (S, M, L) | 15.3 | 11.5 | 10.7 | 12.0 | 9.2 |
| Captions, 11 px | 15.3 | 11.5 | 10.7 | 12.0 | 9.2 |
| Fret numbers, ruler, list rows, 12.5 px | 17.4 | 13.1 | 12.1 | 13.6 | 10.5 |
| Controls, 14 px | 19.5 | 14.6 | 13.6 | 15.2 | 11.7 |
| Identify name, and the title on wide screens, 20 px | 27.9 | 20.9 | 19.4 | 21.8 | 16.7 |

- The marker label is tied for the smallest text and is the one read mid-play. Propped at 60 cm it is 7.7 arcminutes on a phone (computed from the 30 cm figure).
- The string label "e" is lowercase: 9.7 arcminutes at 40 cm.

**Projector, 1,920 × 1,080 at 100 % zoom.** First run picks neck size L and Full neck; nothing larger is ever picked.

| Marker label | 100-inch image, 3 / 5 / 7 m | 75-inch display, 3 / 5 / 7 m | Reads (16 arcmin) to |
|---|---|---|---|
| S, M, L (11 px) | 10.7 / 6.4 / 4.6 | 8.0 / 4.8 / 3.4 | 2.0 m / 1.5 m |
| XL (12 px) | 11.6 / 7.0 / 5.0 | 8.7 / 5.2 / 3.7 | 2.2 m / 1.6 m |

- For 16 arcminutes the label needs 27.5 px at 5 m and 38.5 px at 7 m on the 100-inch image: 2.5× and 3.5×.
- Browser zoom does not get there: from 2.5× the window is under 500 px tall in the app's terms, so it switches to its phone-on-its-side layout.
- The colored square itself carries: 23.8 arcminutes at 5 m (100-inch), 17.8 (75-inch).

### Touch targets (Fact; phone and iPad with touch)
Every control is 44 px tall. Under 44 px wide:

| Control | Size |
|---|---|
| Narrow cells: Position numbers, Octaves, chord numerals | From 27.9 × 44, 2 px apart |
| Frets ‹ ›, Span − + | 34 × 44 |
| ▲ ▼ under the neck | 36–40 × 44 |
| ☆, Saved ▲ ▼, run step ‹ › | 40 × 44 |
| In key ◀ ▶ | 39 × 67 |
| Neck cells (a tap picks a degree), phone 7-fret window | 40–50 × 39 at M; on Full neck 29–54 × 39, no gap |

Under 24 × 24: only the Help mail link (17 px tall, alone on its line). Identify's tap cells are 44 × 44 or larger.

### Where color is the only cue (Fact)
- **No second cue:** the swatch in a run's step chips (which window the note is in); in Light and High contrast, the gold Key menu as "the key" beyond its caption.
- **Weak second cue:** which window a marker belongs to, and which two a split marker joins (the ruler's position only); the hatch; the highlighted Modes tone in Light and High contrast; an In key outline's color on the neck.
- **Clear second cue:** root (frame), chord tone (size, weight), off-path notes (open square), chosen cells and tabs (ring, underline, bold), chosen rows and cards (ring, bar), sort column (▲), links (underline), ☆ ★, disabled, Identify.

### First-screen density (Fact)
Controls on the first screen / where the neck starts:

| View | Phone | iPad upright | Laptop | Projector |
|---|---|---|---|---|
| Scale, first run | 19 / 70 % | 43 / 37 % | 22 / 42 % | 45 / 30 % |
| Scale, a run chosen | 21 / 76 % | 52 / 37 % | 33 / 42 % | 54 / 30 % |
| Chord · Voicing | 19 / 50 % | 42 / 35 % | 21 / 48 % | 46 / 34 % |
| Chord · All positions | 38 / 94 % | 40 / 48 % | 40 / 48 % | 40 / 34 % |
| Chord · In key | 25 / 77 % | 37 / 41 % | 37 / 48 % | 37 / 34 % |
| Identify | 15–19 / 33 % | 17–26 / 23 % | 17–26 / 33 % | 17–27 / 23 % |

Above the neck on the phone's first-run view, in reading order: title, Settings, Saved, Copy link, Help · four tabs · the view's sentence · Key and Major / Minor · Scale · Frets with ‹ 0–6 › · Dot color · Labels · Filter · the summary line. This is what the student of 2 Dec met (Inference: the "too dense" signal is this screen plus the all-windows picture under it).

## 5. Top changes, ranked

Ranked by effect on jobs 1–4 where the app is weakest now: the phone and the room. Effort S, M, L. All are proposals; nothing is built. Proposed copy is concise, with no second person.

| # | Change | Job | Evidence | Effort | Mock-up |
|---|---|---|---|---|---|
| 1 | **Neck first on phones** | J1, J3 | Neck at 70–94 %; 19–38 controls above it | M | A |
| 2 | **Present: the neck sized for a room** | J4 | Labels 6.4 arcmin at 5 m; read to 2 m | M | B |
| 3 | **One shape first; the ruler as the color key** | J1, J2 | 18 of 18 markers split; gray ruler | S | C |
| 4 | **Marker labels half the marker;** then the type scale | J1 | Label 11.5 arcmin at 40 cm; 11 sizes | S, then M | D |
| 5 | **Links open to fit the screen** | J4 | A link opens Full neck on a phone; on its side the neck is below the fold | S | – |
| 6 | **Gold and CAGED apart** | J2, J3 | ΔE 6.4–7.6 in three themes | S once decided | – |
| 7 | **44 px widths** for the narrow targets | J3 | 27.9–40 px wide | S | – |
| 8 | **Cut the repeats:** summary line, panel hint, Filter label | J1 | The name three to four times | S | – |
| 9 | **String numbers on the neck** | J1, J3 | Lists say "3–5"; the neck says G D A | S | – |
| 10 | **Small cues:** inlays to 3 : 1; hatch to 3 : 1 or cut; a letter on the step-chip swatch; one highlighted-tone look, with no gold | J1, J2 | Section 4 | S | – |
| 11 | **Saved rows, Help sections, Identify name, ▸** | J3 | Section 2 items 6, 8, 9 | S | – |

### A · Neck first on a phone
![Mock-up A](function_design_audit/mock_A_neck_first_phone.png)

- Drawn: Saved, Copy link and Help fold into one head menu; Key and Scale share a row; the Display row folds to the Frets stepper and one Display button (Frets range, Dot color, Labels and Filter inside); the summary line hides while it only repeats Key and Scale; the view's sentence moves under the neck.
- Measured on the harness (Fact): the neck starts at 31 % (259 px) in place of 70 % (591 px) and is whole on the first screen; 13 controls above it in place of 19; saliency on controls 21 % in place of 33 %.
- Why Display can fold (Opinion): Dot color and Labels show their state in the picture itself, so they need no standing control. The Frets stepper stays out because it is the control a phone uses most.
- Chord · All positions keeps more rows; its cuts are already settled (item 76: Pick by and Numbers from go). With those and this fold the neck would start near 44 % (Inference, not drawn).
- Limits: a long scale name is cut short in the narrower Scale menu; a 360 px phone wraps Key and Scale onto two rows.

### B · Present: the neck sized for the room
![Mock-up B](function_design_audit/mock_B_present_projector.png)

- Drawn: a Present button in the head. On: the sentence, Display row, panel and list hide; the name of what is shown is set at 30 px; the neck scales to fill the window; each label is half its marker. Key, Scale and the tabs stay for the teacher. Proposed copy: "Present" · "Exit Present" · Help line "Present: the neck sized for a room."
- Measured (Fact): at Frets 0–15 the label is 32.5 px and the marker 65 px. From 5 m: 18.9 arcminutes on a 100-inch image (now 6.4), 14.2 on a 75-inch display (now 4.8). It reads to 5.9 m and 4.4 m.
- A 7-fret window is no larger (33.7 px): the window's height is the limit. Larger labels on the same neck are the way past 6 m (Inference).
- Interim, S: first run at 1,600 px and wider picks XL and 0–15. It moves 6.4 to about 7 arcminutes: not enough alone (Fact).

### C · One shape first, and a key for the colors
![Mock-up C, phone](function_design_audit/mock_C_first_view_phone.png)
![Mock-up C, laptop](function_design_audit/mock_C_first_view_laptop.png)

- First run opens on Position 1 C: one shape in one color (12 filled markers, none split), the rest as open squares, the ruler naming it. It is the open C shape the audience knows. All positions stays one tap away. (This is an existing state, `?pos=1`; only the default changes.)
- Whenever the dots carry window colors, each ruler span carries its color: today that is true once a position is chosen, and false in the first-run state.
- Opinion: "no position chosen" and "All positions" could become one state (TC's layer rule, "one word per job").
- Until Learn is built this is the student's first screen (item 51 makes Learn the landing place later).

### D · Marker labels sized to the marker
![Mock-up D](function_design_audit/mock_D_marker_labels.png)

- Label = half the marker's side: S 12, M 13, L 15, XL 17 px; XS stays 10 (TC 30 Nov). One weight, 800.
- Measured (Fact): at M, 13 px gives 18.1 arcminutes at 30 cm and 13.6 at 40 cm (now 15.3 and 11.5). The widest label fills 90 % of its marker's clear width and none overflow in the two views drawn (C minor pentatonic by degree; E♭ major by note name); the 20 px small marker is the limit.
- Then the scale: 12 · 14 · 16 · 20 and three weights, best set once for the family.

### 5 · Links open to fit the screen (no mock-up)
- A link with no Frets value opens the Frets that fit the screen, as a bare address does. A phone on its side scrolls to the neck for a link too.
- Why now: the lesson pilot sends links to a student's phone (item 88).

## 6. Notes for the combining pass

What is said about the other three apps is Inference from the records; they were not opened here.

**Share across the family**
- Surface, text, border and theme tokens (already ChordCharts' four themes), the focus ring, reduced motion, the 44 px touch rule.
- The control kit: menu, segmented track, button, tabs, chips, stepper; captions.
- One type scale (12 · 14 · 16 · 20) and three weights.
- A sizing rule by distance: text read in a glance or across a room is set by visual angle (16 arcminutes at the stated distance), not by a pixel size. It bears on ChordCharts on a stand or stage, the Tuner at arm's length and both fretboard apps.
- Present as a family idea: content sized for the room, controls reduced.
- One meaning for each color. Gold = Key is the family's; this audit found it doing a second job in one theme here.
- Settings (gear, per browser), Saved (☆ ★), Copy link, Help's Feedback · Privacy · Changes.

**Must stay this app's own**
- The five CAGED colors, the two-color split and the position ruler. CAGED maps to standard tuning only (TC 18 Nov), so the steel app needs its own position system. Share the rule (a small set of position colors, a color-safe option, never the family accent), not the palette.
- Neck-first layout and the sticky neck: the fretboard apps only.
- Rounded-square markers with a framed root: shared with the steel app (the E9 model), not with ChordCharts or the Tuner.
- Marker labels tied to marker size.

**To settle there**
- Gold beside a five-color set. Options: a) Key keeps gold and this app's G moves toward yellow-green; b) in apps with position colors, Key is marked by form (a gold edge and text, not a fill); c) accept: gold lives in the bar, CAGED on the neck.
- A family face or the system face.
- Corner radii: three, shared.

## 7. Findings that touch a recorded decision (flagged, not overridden)

| Decision | Finding | Proposal |
|---|---|---|
| Explorer layout waits for the watch-first session (item 56) | Mock-ups A and C change the explorer | Take them to the session as options; build after |
| Ruler gray and low-key when not selected (17 Nov) | With no position chosen the dots are colored and the ruler is gray: no key on screen | Color the spans whenever the dots are colored, in that one state |
| One sentence per view under the tab bar (30 Nov) | 36 px of the phone's first screen above the neck | Same words, under the neck on phones |
| Frets stays in the bar; Dot color in the bar (30 Nov, v0.57) | Seven control rows on a phone | Frets stepper stays; the Frets menu and Dot color go inside Display on phones |
| Gold for Key and Major / Minor only (HANDOFF §3) | Gold also marks High contrast's highlighted Modes tone | Bring it back in line |
| Strings by number everywhere (29 Nov) | The neck's own string labels are letters (e B G D A E) | Number and letter on the neck, or number only |
| Default palette unchanged (29 Nov) | Standard pairs fall to ΔE 3.5–8.8 with color-vision loss | None; evidence recorded |
| XS has 10 px labels (30 Nov) | Under every legibility figure | None; XS is left out of mock-up D |
| First open lands on Learn (item 51) | Learn is not built; Explore's first run is the first screen for now | Change 3 covers the meantime |
| First-run sizes (item 8, open) | Nothing above L is picked at any width | Add the wide end to item 8 |
| Root as an inner frame (25 Nov) | The quietest of nine cues | None; watch it in the hands-on test |

## 8. Method and limits

- Build: `npm run build -- fretboard` on `main` b85ab1c, served locally, driven by Playwright in headless Chrome on Linux. Fonts resolve to Inter there; devices use San Francisco, Roboto or Segoe UI (capital height 0.70–0.72 em against 0.734 measured; angles would be about 3 % lower).
- Screenshots: 15 views × 6 sizes (390 × 844, 844 × 390, 820 × 1,180, 1,180 × 820, 1,366 × 768, 1,920 × 1,080) in Dark; Light, Stage and High contrast for 7 views at two sizes; left-handed for 6 views at three sizes; Color-safe for 2 views in four themes. 166 in all, no console errors. Contact sheets for a subset are in `sheets/`; the scripts remake the rest.
- Mock-ups: the built page with a harness (CSS and DOM moves) applied in the browser at capture time: `scripts/mockups.py`. No app file changed.
- Screenshots, color, size and touch measures were run by three Opus sub-agents; the job statement, eye path, verdicts and ranking are Claude's.
- Not covered: real devices, WebKit, real users, eye tracking, a color-blind reader, a real projector. Pixel pitch and viewing distances are assumptions.
- Sources for the legibility criterion: ANSI/HFES 100-2007 (https://cdn.shopify.com/s/files/1/1358/2307/files/ANSI_HFES_100-2007_27E2.pdf); AVIXA DISCAS (https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size).
