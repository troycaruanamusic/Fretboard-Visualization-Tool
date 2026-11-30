# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (29 Nov 2026)
- `main` = v0.50 (PR #29, Round G) plus the competitor review (PR #30) and TC's answers (PR #31).
- This branch: `phone-fit-2026-11-29`, v0.51, phone-fit round (BACKLOG §1 item 1, code half). Not merged.
  - A bare address opens Frets for the screen; Neck size follows the screen until one is picked (`guitar.js` `firstView`).
  - Ranges of 7 frets or fewer let fret columns shrink to tile + 8 px: the 7-fret window fits 360 px at XS–M (L fits from 390 px).
  - Landscape phone checked: the neck starts about 360 px down, below the first screen (HANDOFF §4 item 7).
- Device pass: `docs/DEVICE_CHECKLIST.md`, to run on the Deploy Preview. No real-device or WebKit check done yet.
- Production publishes from the `production` branch; PRs get Deploy Previews.

## 2. Where things are
- App: `apps/fretboard/`, shared core `core/`, build `build.mjs` (README has the file map).
- Reviews: `docs/reviews/`. Competitor and user-voice review: `docs/reviews/Competitor_User_Voice_2026-11-29.md`; its coded rows `docs/reviews/competitor_2026-11-29/coded_comments.csv` and the Sheet https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
- Changes by round: `docs/CHANGELOG.md`. Planned work: `docs/BACKLOG.md`. Device pass: `docs/DEVICE_CHECKLIST.md`.

## 3. Scope and standing decisions (TC)
- Fingered guitar, standard tuning only (25 Nov; restated 29 Nov). Open and slide tunings go to the steel and dobro app.
- Tuner and metronome are separate apps (26 and 29 Nov).
- Four tabs: Scale · Chord · Identify · Modes, one neck with a sortable list under it (E9 Chord Finder model, 25 Nov).
- Markers: rounded squares, root as an inner frame; CAGED colors used directly; gold for Key and Major / Minor only; greyscale for layout controls.
- Copy: concise, matter of fact, no second person. Strings by number everywhere.
- Competitor review answers (TC, 29 Nov):
  - Never copy another app's design exactly; features, principles and practices that work well may be taken on.
  - `docs/HANDOFF.md`, `docs/CHANGELOG.md`, `docs/BACKLOG.md` stay in the repo.
  - Before-stable order accepted (BACKLOG §1). Left-handed neck before stable.
  - Color-vision-safe CAGED option: mock-up round, then an added Dot colour choice; default palette unchanged.
  - Saved views v1 as scoped (review §5.3); a bare address keeps opening the default view.
  - Starter views: the four Help Examples appear in Saved on first run and stay in Help.
  - Sound after stable (closes audit decision 15).
  - Naming and clearance round before any store listing.
  - Self-test: planned, after stable (supersedes the review's recommendation not to plan one).
  - Competitor screenshot check: wanted.
  - Reddit pass: not run.
- Earlier decisions: the Project's round records.

## 4. Decisions needed (cumulative; answered items are removed)
1. Round G calls 1–5, Round F calls 1–5, Round E calls 1–4 (Claude's calls in those round records): confirm, or name the ones to change.
2. "Left-handed first": a) before stable, in the accepted order (after the device pass) · b) moved to the front, before the device pass. Recommended: a.
3. Price model, when store work starts (no recommendation beyond no subscription, no ads).
4. Hands-on test: who the seven users are; run after BACKLOG §1 items 1–4 (recommended) or on v0.50 now.
5. Screenshot check: a) Claude pulls store screenshots for the five closest competitors and lays them beside v0.50 in a docs round · b) TC looks himself or sends screenshots. Recommended: a.
6. Runs-list cut (54 → 17 for C Ionian): kept for later (Round G); no answer needed now.
7. Landscape phone: the head and bar push the neck below the first screen. a) on a bare-address load under 500 px tall, scroll the neck to the top once · b) a compact bar under 500 px tall (captions hidden, fewer rows; mock-up first) · c) leave it. Recommended: a now, b only if the device pass says so.
8. First-run sizes (v0.51): upright phone 7-fret window at S (as asked; M now fits too); iPad portrait 0–15 at S; a 1,024 px projector Full neck at S. Confirm, or name a change.
9. Device pass: TC runs `docs/DEVICE_CHECKLIST.md` on the Deploy Preview (iPhone, iPad, Android, projector) before merge (recommended) or after.

## 5. Next
TC: the device pass on this PR's Deploy Preview, then merge. Then BACKLOG §1 item 2, the left-handed neck (with item 7 a if chosen).
