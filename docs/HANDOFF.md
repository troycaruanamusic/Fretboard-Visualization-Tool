# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (29 Nov 2026)
- `main` = v0.51 (PR #32, phone fit: first-run Frets and Neck size from the screen; 7-fret window fits 360 px).
- PR #33, branch `left-handed-2026-11-29`, v0.52, left-handed round (BACKLOG §1 item 2, with §4 item 7 a). Not merged.
  - Hand in the Theme menu, per browser: Left-handed mirrors every neck, card and ruler (`core/hand.js`; CSS `[data-hand="left"] .neck`).
  - Fret-window ‹ › follow the screen when mirrored. Run step ‹ ›, In key ← → and Frets columns unchanged (§4 item 10).
  - Landscape phone: a bare address scrolls the neck's block to the top once.
- Branch `offline-2026-11-29`, v0.53, on top of `left-handed-2026-11-29` (BACKLOG §1 item 3): React bundled from npm, JSX compiled at build time, no CDN; manifest, placeholder icons and a service worker, so the app installs and runs offline after one visit. Its PR is based on `left-handed-2026-11-29`. Not merged.
- Device pass: not run yet (TC 29 Nov: build left-handed first; offline built before it too). `docs/DEVICE_CHECKLIST.md` covers v0.51–v0.53 (v0.53: iPhone 13–18, Android 7–9, projector 6–8). No real-device or WebKit check done yet. The v0.53 PR's Deploy Preview carries all three versions, so one pass there covers them.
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
  - Before-stable order accepted (BACKLOG §1). Left-handed neck before stable; built before the device pass (29 Nov).
- Left-handed round (TC, 29 Nov): mirror the fret axis on every neck, card and ruler, kept per browser; landscape phone = §4 item 7 a (scroll the neck to the top once on a bare address under 500 px tall).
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
3. Price model, when store work starts (no recommendation beyond no subscription, no ads).
4. Hands-on test: who the seven users are; run after BACKLOG §1 items 1–4 (recommended) or on v0.50 now.
5. Screenshot check: a) Claude pulls store screenshots for the five closest competitors and lays them beside v0.50 in a docs round · b) TC looks himself or sends screenshots. Recommended: a.
6. Runs-list cut (54 → 17 for C Ionian): kept for later (Round G); no answer needed now.
7. Landscape phone: a built in v0.52. Still open: b) a compact bar under 500 px tall (captions hidden, fewer rows; mock-up first), only if the device pass says so. No answer needed now.
8. First-run sizes (v0.51): upright phone 7-fret window at S (as asked; M now fits too); iPad portrait 0–15 at S; a 1,024 px projector Full neck at S. Confirm, or name a change.
9. Device pass: TC runs `docs/DEVICE_CHECKLIST.md` on the v0.53 PR's Deploy Preview (iPhone, iPad, Android, projector; it covers v0.51–v0.53) before merging PR #33 and the v0.53 PR (recommended) or after.
10. Left-handed, what stays as it is (Claude's calls, v0.52): a) run step ‹ › and its chips keep note order (previous / next), not screen direction · b) In key ← → and the chord strip keep I to vii left to right · c) Frets columns stay low E to high e (x 3 2 0 1 0), the usual chord-chart order for either hand. Confirm, or name the ones to mirror.
11. Where Hand lives: a) in the Theme menu, captioned Theme and Hand (built; the phone head keeps one row) · b) a head button of its own (the head wraps to two rows on 375–429 px phones, 36 px taller) · c) in More on each neck. Recommended: a.
12. New version after a deploy (v0.53): a) downloads in the background and runs from the next open, with no notice (built) · b) a "New version · Reload" line when one is ready. The state is in the link either way, so a reload loses nothing. Recommended: a until the hands-on test says otherwise.
13. App icon (v0.53): a) keep the placeholder (a neck with five CAGED-coloured squares) until the naming round, then design the final one (recommended) · b) design it now · c) change the placeholder (say what).
14. Merge order: PR #33 (v0.52) first, then the v0.53 PR. If GitHub does not move the v0.53 PR to `main` when #33 merges (it does when the merged branch is deleted), change its base to `main` before merging.

## 5. Next
TC: the device pass on the v0.53 PR's Deploy Preview (v0.51–v0.53), answers to §4 items 10–14, then merge PR #33 and the v0.53 PR in that order. Then BACKLOG §1 item 4: Saved views v1 (BACKLOG §2).
