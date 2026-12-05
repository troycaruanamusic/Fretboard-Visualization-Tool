# Function-first design audit · scripts (5 Dec 2026)

Kept for the record and for re-runs. They drive the built page (`npm run build -- fretboard`, v0.57) in headless Chrome
through Python Playwright; Pillow, numpy and scipy are needed. No app code is changed by any of them.

- `capture.py`, `sheets.py`, `neck_size.py`: the screenshot matrix (15 views × 6 sizes, themes, left-handed, Color-safe) and its contact sheets.
- `eyepath.py`: the eye-path figures and `data/eyepath.json` (a saliency model estimate, not eye tracking).
- `mockups.py`: the before / after mock-ups and `data/mockups.json`. Each "after" is the built page with a harness (CSS and DOM moves) applied in the browser at capture time.
- `color_*.py`, `color_*.js`: text and non-text contrast, the token table, color-vision simulation, color-only cues.
- `size/size_*.py`, `size/size_collect.js`: type inventory, legibility at viewing distance, touch targets, first-screen density.

Paths inside the scripts are the audit session's (`/home/claude/audit/…`, the build at `/home/claude/fretboard-visualization-tool/dist/fretboard`);
change them before a re-run. Raw crawls and the 166 single screenshots are not committed; the scripts remake them.
