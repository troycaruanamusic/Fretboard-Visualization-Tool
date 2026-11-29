# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (29 Nov 2026)
- `main` = v0.49 (PR #28, Round F).
- PR #29 `round-g-layout` = v0.50 (tab bar, two-row bar, Frets windows, XS neck), open; Deploy Preview https://deploy-preview-29--fretboard-visualization-tool.netlify.app
- This round: docs only, PR #30, branch `docs-competitor-user-voice`. No app code changed.
- Production publishes from the `production` branch; PRs get Deploy Previews.
- Not yet done in any round: a real-device or WebKit check.

## 2. Where things are
- App: `apps/fretboard/`, shared core `core/`, build `build.mjs` (README has the file map).
- Reviews: `docs/reviews/`. Competitor and user-voice review: `docs/reviews/Competitor_User_Voice_2026-11-29.md`; its coded rows `docs/reviews/competitor_2026-11-29/coded_comments.csv` and the Sheet https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
- Changes by round: `docs/CHANGELOG.md` (starts with this round). Planned work: `docs/BACKLOG.md`.

## 3. Scope and standing decisions (TC)
- Fingered guitar, standard tuning only (25 Nov; restated 29 Nov). Open and slide tunings go to the steel and dobro app.
- Tuner and metronome are separate apps (26 and 29 Nov).
- Four tabs: Scale · Chord · Identify · Modes, one neck with a sortable list under it (E9 Chord Finder model, 25 Nov).
- Markers: rounded squares, root as an inner frame; CAGED colors used directly; gold for Key and Major / Minor only; greyscale for layout controls.
- Copy: concise, matter of fact, no second person. Strings by number everywhere.
- Earlier decisions: the Project's round records.

## 4. Decisions needed (cumulative; answered items are removed)
From Round G and earlier:
1. Merge PR #29 (v0.50; includes #28).
2. Round G calls 1–5; Round F calls 1–5; Round E calls 1–4 if not yet confirmed.
3. Runs-list cut (54 → 17 for C Ionian): revisit.

From the competitor and user-voice review (its §8 has the options and recommendations):
4. Reddit pass with Chrome connected: run or skip.
5. "Never copy another app" applies here as in ChordCharts: confirm.
6. Keep `docs/HANDOFF.md`, `docs/CHANGELOG.md`, `docs/BACKLOG.md` in the repo, or keep records in the Project only.
7. Before-stable list (BACKLOG §1): accept, reorder or cut.
8. Left-handed neck: before stable or later.
9. Color-vision-safe CAGED option: mock-up round, or rely on Neutral and High contrast.
10. Saved views scope; reopen the last view on a bare address, yes or no.
11. Starter views from the four Help Examples.
12. Sound: after stable, before stable, or never (closes audit decision 15).
13. Name: naming and clearance round, or keep "Fretboard Trainer".
14. Price model, when store work starts.
15. Self-test: not planned, or a small one after stable.
16. Hands-on test: who the seven are; run on v0.50 or after BACKLOG §1 items 1–4.
17. Screenshot check of five competitor store pages.

## 5. Next
After #29 is merged: the device pass and phone-fit round (BACKLOG §1 item 1), unless TC reorders.
