# Fretboard Trainer · changelog

One entry per round, newest first. Rounds before this file was created (v0.21 to v0.50) are recorded in the claude.ai Project "Guitar Fretboard Trainer App" (`claude/fretboard-trainer-*.md`) and in the pull requests.

## v0.52 · Left-handed neck (2026-11-29) — branch `left-handed-2026-11-29`
- Hand (BACKLOG §1 item 2, review §6.2): Right-handed or Left-handed, in the Theme menu (now captioned Theme and Hand), kept per browser like Theme and Neck size, not in the link. The template applies it before first paint. New `core/hand.js`.
- Left-handed mirrors the fret axis of every neck: the Scale board, Chord → All positions, Voicing and In key, Identify's tap board, and the mini necks on Scale and Voicing cards. The nut and string names go to the right, fret 0 at the right edge, numbers rising to the left; strings keep their rows and numbers. Ruler spans, In key numerals, the CAGED split dots (lower window stays on the nut side), All's window tint and the nut-substitute hatch mirror with it. Mechanism: `[data-hand="left"] .neck { direction: rtl }` with logical borders (fret wires, nut, ruler ends) and labels held left to right (`core/design.css`); no renderer draws a second layout.
- A scrolling neck starts at the nut when mirrored; centring on a position, path, voicing or In key shape works both ways (the browser clamps the scroll; the `Math.max(0, …)` guards that assumed left to right are gone). A path wider than the view starts at its first fret, which is the right edge when mirrored. Identify's string buttons stick to the nut side.
- Fret-window ‹ › follow the screen: on a mirrored neck ‹ moves the window up the neck, › down (accessible names unchanged: "Window up / down a fret").
- Unchanged by Hand: the run step ‹ › and its chips (note order, low to high), In key ← → and the chord strip (I to vii, left to right), Frets columns written low E to high e (x 3 2 0 1 0). HANDOFF §4 item 10.
- Landscape phone (HANDOFF §4 item 7 = a, TC 29 Nov): a bare address under 500 px tall scrolls the neck's block (summary line and neck) to the top once. Measured at 844 × 390: the page scrolls 359 px, the block's top at 0. A link opens at the top of the page as before. `main.jsx`.
- On a phone the Theme menu hangs from the head's right edge (Hand's notes made it wider than the space left of the button). The phone head keeps one row at 390 px; a separate Hand button wrapped it (measured 80 px tall against 44).
- Help, Shared settings: one sentence on Hand. `docs/DEVICE_CHECKLIST.md`: iPhone items 11–12 (Left-handed), landscape item 5 updated. Version v0.52.
- Checked in headless Chrome only (no real device, no WebKit): Left-handed on every tab at 1,280 × 800, 390 × 844, 360 × 800 (nut x, fret-21 x, ruler order, scroll after centring, menu bounds, label rendering in screenshots); Right-handed pixel-identical to v0.51 in six of seven views (Identify at 390: 103 pixels differ by at most 2 of 255, anti-aliasing); no console errors.

## v0.51 · Phone fit (2026-11-29) — PR #32, merged
- First run (review §6.3): a bare address opens Frets for the screen, and Neck size follows the screen until one is picked (it was M everywhere, Full neck: 2.7 screens wide on a phone). Upright phone: 7-fret window 0–6 at S. Under 500 px tall: Full neck, else 0–15, at XS. Wider screens: the first that fits of Full neck M, Full S, 0–15 M, 0–15 S. A link keeps its own Frets (no range = Full neck). `guitar.js` `firstView`, `screenView`; `main.jsx`.
- 7-fret window at M overflowed 390 px (it needed 454 px for 0–6 and 420 px for 3–9 with padding; the review's 396 px left out 56 px of padding, so S overflowed too). A range of 7 frets or fewer now lets each fret column shrink to the note tile + 8 px, keeping the taper when there is room. Measured: every window fits 360, 375 and 390 px at XS, S and M; L fits from 390 px (352 px needed). Full neck and 0–15 unchanged. `guitar.js` `neckCols`, `neckMinWidth`.
- Landscape phone checked (844 × 390, 800 × 360, 667 × 375): no sideways scroll at the first-run size; the head and bar take 357–359 px, so the neck starts below the first screen; the neck block is 298 px tall at XS, 334 S, 376 M, 418 L, plus a 44 px summary. Not changed; HANDOFF §4 item 7.
- Help, Shared settings: one sentence on the first-run sizes. Version v0.51.
- New: `docs/DEVICE_CHECKLIST.md` (iPhone, iPad, Android, projector).
- Checked in headless Chrome only (12 viewports, 360 × 800 to 1,920 × 1,080; every Frets × Neck size on phones); no real device, no WebKit.

## Decisions on the competitor review (2026-11-29) — docs only
- TC's answers recorded: HANDOFF §3 (decisions in force), §4 (what is still open), BACKLOG §1–§3 (accepted order; Saved views decided; self-test planned after stable; sound after stable).
- No app code changed; `main` stays v0.50.

## Competitor and user-voice review (2026-11-29) — docs only, PR #30
- `docs/reviews/Competitor_User_Voice_2026-11-29.md`: 19 competitors mapped in full and 17 in one line; feature matrix against Scale · Chord · Identify · Modes; 192 user comments coded on 14 themes into 16 patterns (U1–U16); each pattern mapped to v0.50 as solved, gap or out of scope, with fix, effort and rank; a before-stable list; Saved paths scoped as saved views; blind-spot pass (color vision, left-handed, phone fit, iOS audio, Apple guideline 4.2, name collisions, student privacy, shared conventions); a hands-on test for seven users.
- `docs/reviews/competitor_2026-11-29/coded_comments.csv`: the coded rows. `cvd_sim.py`: the color-vision simulation and neck-width figures used in §6.
- Sheet with the same rows and formula-driven counts: https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
- New: `docs/HANDOFF.md`, `docs/BACKLOG.md`, this file. README: a `docs/` line.
- Not covered: Reddit (blocked; Chrome not connected), YouTube comments, The Gear Page and TDPRI beyond search snippets, competitor screenshots, Apple / WebKit / legal primary pages.
- No app code, test or Help changed; version stays v0.49 on `main`.
