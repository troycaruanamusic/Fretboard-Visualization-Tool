# Where color is the only cue (WCAG 1.4.1) — Fretboard Trainer v0.57

Method: DOM and inline styles read in headless Chrome (scripts `color_probe3.py`, `color_nontext_crawl.py`), CSS read from `core/design.css`, `apps/fretboard/app.css`, `core/ui.jsx`, `apps/fretboard/neck.jsx`, `core/marker.js`, `apps/fretboard/caged.js`. “Survives grayscale” is judged from the luminance-only renders in `sim/*_gray.png` / `sim_dark.png`, `sim_light.png` and the measured luminance ratios (`contrast_nontext.md`, `cvd.md` §C). Limits: judgment of whether a cue is “enough” is the auditor’s; no user testing.

Verdict key: **NONE** = color is the only cue; **WEAK** = a second cue exists but is small, low-contrast or only partly carries the meaning; OK = a clear non-color cue.

| # | Use | Second (non-color) cue | Survives grayscale? | Verdict |
|---|---|---|---|---|
| 1 | CAGED window membership of a note marker (All, whole neck) | Position along the neck plus the position ruler under the neck (text spans “1 C”, “2 A”… with brackets). In a single position, non-members become open squares. No per-marker label of the window. | Ruler text yes; the per-marker link to a window is spatial only (read the marker’s column against a ruler span). The 5 fills differ in luminance only partly (std Dark: C/A/D close). | **WEAK** (by design color is the primary channel; ruler is the fallback) |
| 2 | Two-color split marker (note in two windows) | Diagonal split geometry says “two windows share this note”; which two only via color + overlapping ruler spans. | The split edge is visible only where the two halves differ in luminance; std pairs C–A, A–G (Dark) and C–D (Light) are close in L*, so the split nearly vanishes. | **WEAK** |
| 3 | Hatch nut substitute | Stripe texture (3 px stripes, 135°); a dashed outline when the note is filtered out. | Stripes are low contrast: stripe-to-stripe 1.23–1.86:1 in every theme (contrast_nontext.md); in grayscale the hatch reads as a faint texture. | **WEAK** |
| 4 | Root marker | 2 px `--ink` frame inside the edge (`.froot`), weight 800, label “R” in Degrees mode; open-square root keeps a 3 px border. | Yes: ink frame vs fills ≥ 4.4:1 in all themes (root ink frame rows). With Labels = None/Notes the frame alone carries it. | OK |
| 5 | Chord tone vs other scale note | Size (30 px vs 24 px tile in the Scale neck), label weight 800 vs 500; in Neutral the lighter `--n-ct` vs `--n-other`. | Yes (size, weight). | OK |
| 6 | Path/run notes vs off-path secondary notes | Filled tile vs open square with an `--edge` outline and muted label (shape). | Yes. Open border vs board ≥ 3.6:1. | OK |
| 7 | Selected segmented cell | 1.5 px `--text` ring + bold (700 vs 500) + fill. | Yes (ring 11–17:1 vs track). Gold vs gray selection kind (key vs layout) is color-only, but the key meaning is also given by the caption. | OK |
| 8 | Selected tab / sub-tab | 3 px (sub: 2 px) `--text` underline, bold, text vs muted; sub-tab adds a `--panel` fill. | Yes. | OK |
| 9 | Gold Key select and Major/Minor vs other selects | Caption “KEY” above the group; position first in the bar. No border, icon or weight difference that marks it as “the key” (gold select has weight 700 vs 600, border transparent). | Light: gold `--sel` vs gray `--ctl` 1.06:1, vs page bg 1.07:1; High contrast 1.60 / 1.16 — in grayscale the gold select is indistinguishable from other selects and its boundary disappears. Dark/Stage fine (7.4:1 vs ctl). | **WEAK** (NONE as a visual category cue in Light/HC) |
| 10 | Lit card / chosen list row / chosen chip | Card, chip, Saved row, Identify name: 1.5 px `--text` ring. Table row: `--ctl-hover` fill + 3 px inset `--text` bar on the first cell. | Yes (ring/bar). Fill alone would be weak (1.18–1.68:1). | OK |
| 11 | Active sort column in list headers | Arrow glyph “▲/▼” appended to the active header (“Frets ▲”) plus text vs muted color. | Yes. | OK |
| 12 | `.tone.hot` in the Modes table | Filled chip behind the tone (shape) + screen-reader text “(characteristic tone)”; no visible text or icon. | Dark/Stage: fill vs row 12–14:1, strong. Light: `--hot` #8FA0B3 vs panel 2.31:1; High contrast `--hot` #FFC400 vs white 1.60:1 — the chip boundary is faint in grayscale. | **WEAK** in Light/HC |
| 13 | `.atag.pyours` gold tag | Its text (“Your shape”) and weight 700. | Yes (text). Gold fill adds emphasis only. | OK. Checked 5 Dec: the class is defined in `app.css` but no component uses it in v0.57, so it is not drawn |
| 14 | Links (`.text-link`, Clear all) | Underline (`text-decoration: underline`). | Yes. `--link` vs `--text` is only 1.30–2.02:1, so the underline is the real cue. | OK |
| 15 | ☆ / ★ (saved view) | Glyph shape (outline vs filled star) + `aria-pressed`. | Yes. | OK |
| 16 | Disabled controls | Opacity 0.5 (lower contrast), `disabled` / `aria-disabled`, default cursor. | Yes (luminance). Contrast of disabled text 2.98–4.27:1 (exempt). | OK |
| 17 | Identify: tapped cells and string badges | Tapped cell gets a filled tile (shape); badges show glyphs/numbers: “×” muted, “○” open (inverted `--text` badge), fret number. | Yes. | OK |
| 18 | In key ladder shapes | Outlined tiles in the form color (mask ring 2 px); the strip under the neck names the form in text (“A form”) with a 2 px color underline; tile title attr. | Form identity: text label in the strip, yes. On the neck the outline color alone says which form. | OK (strip) / WEAK on the neck |
| 19 | Position ruler, selected vs not | Lit span: 3 px border vs 1 px, label bold `--text` vs muted. | Yes. (Lit border is the window color: 2.79:1 Light, 2.88:1 HC vs board, but the weight change carries it.) | OK |
| 20 | Neutral dot mode | `--n-ct` vs `--n-other` lightness (1.65–1.75:1) plus size and weight (as #5). All with Neutral: window tint behind frets 12 % alpha + ruler. | Yes for chord tone vs other (size/weight). Window tint is very faint. | OK (tones) / WEAK (window tint) |
| 21 | Legend swatches `.pchip-sw` (step chips), `.vsw` (voicing rows/cards) | `.vsw` is followed by text “C form” / “D/C form”. `.pchip-sw` has **no text naming the window** (chip shows degree, note, string·fret); the window is shown by the swatch color only (split swatch for two). | `.vsw`: text survives. `.pchip-sw`: no; swatch vs chip only 1.02–2.88:1 in Light/HC (no dot edge on swatches). | `.vsw` OK; **`.pchip-sw` NONE** |
| 22 (extra) | `.atag.ptag` window tags (“1 C”) and position segments, CAGED form tags in Identify | 3 px inset color underline + text (“1 C”, “CAGED C form”). | Yes (text). | OK |
| 23 (extra) | `.vtone.off` (tone the voicing leaves out) | Dashed border, transparent fill, muted text. | Yes. | OK |
| 24 (extra) | Stepped note (‹ › position) | Outer double ring (gap in `--panel2`, 2 px `--text`). | Yes. | OK |
| 25 (extra) | Root on the Identify tap board | Ink frame (as #4); string badge. | Yes. | OK |

## Uses with NO second cue
- `.pchip-sw` in the step chips: which CAGED window(s) the stepped note belongs to.
- (Light / High contrast) the gold Key select as “the key control” versus other selects: the caption is the only other cue, and in grayscale fill and boundary vanish.

## Uses whose second cue is weak
- CAGED membership of each marker in All (spatial + ruler only), and the two-color split marker (geometry says “two”, color says “which”).
- Hatch nut substitute (stripe contrast 1.2–1.9:1).
- `.tone.hot` in Light and High contrast (chip boundary 2.31:1 and 1.60:1; the “characteristic tone” text is screen-reader only).
- In key ladder outlines on the neck (outline color = form; the text name is only in the strip).
- Neutral-mode window tint in All (12 % tint).
