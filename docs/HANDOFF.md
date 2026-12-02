# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (30 Nov 2026, after the v0.57 layout round)
- `main` = 4632423 (v0.56 app; PR #38, Feedback / privacy, merged).
- v0.57 · Layout round on TC's 30 Nov feedback: PR #39 into `main`, branch `layout-v057-2026-11-30`. Settings menu (gear: Theme, Hand, Neck size XS–XL, CAGED colors Standard · Color-safe); Filter (Strings · Highlight · Other notes); Dot color in the bar; sticky neck at every width (60 % rule); one sentence per view; ★ un-saves with Undo; American spelling; feedback address set; left-handed researched (no rendering change). Record: `docs/CHANGELOG.md` v0.57.
- Device pass: not run (TC, 30 Nov). None of v0.51–v0.57 has been on a real device or WebKit. The checklist covers v0.51–v0.57; run it on this PR's Deploy Preview.
- Production publishes from the `production` branch; PRs into `main` get Deploy Previews.

## 2. Where things are
- App: `apps/fretboard/`, shared core `core/`, build `build.mjs` (README has the file map).
- Reviews: `docs/reviews/`. Color-safe (color-vision) CAGED mock-up: `docs/reviews/CVD_CAGED_Mockup_2026-11-29.md` (scripts and figures in `docs/reviews/cvd_caged_2026-11-29/`; shipped figures `figures_shipped.txt`, build screenshots `capture_build.py`). Competitor and user-voice review: `docs/reviews/Competitor_User_Voice_2026-11-29.md`; its coded rows `docs/reviews/competitor_2026-11-29/coded_comments.csv` and the Sheet https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
- Changes by round: `docs/CHANGELOG.md`. Planned work: `docs/BACKLOG.md`. Device pass: `docs/DEVICE_CHECKLIST.md`.

## 3. Scope and standing decisions (TC)
- Fingered guitar, standard tuning only (25 Nov; restated 29 Nov). Open and slide tunings go to the steel and dobro app.
- Tuner and metronome are separate apps (26 and 29 Nov).
- Four tabs: Scale · Chord · Identify · Modes, one neck with a sortable list under it (E9 Chord Finder model, 25 Nov).
- Markers: rounded squares, root as an inner frame; CAGED colors used directly; gold for Key and Major / Minor only; greyscale for layout controls.
- Copy: concise, matter of fact, no second person. Strings by number everywhere. American spelling in everything a reader sees and in docs from 30 Nov (Color, Gray); code names and the link format keep their old spelling so old links open (TC 30 Nov).
- Settings menu (v0.57, TC 30 Nov): Theme, Hand, Neck size (XS S M L XL; XS has 10 px labels), CAGED colors (Standard · Color-safe), all per browser, not in links. Frets stays in the bar. The bar's second row: Position (All positions), Frets, Dot color (CAGED · Neutral), Labels, Filter (Strings · Highlight · Other notes; Highlight = All · Chord tones · Pick, Chord tones kept on Scale).
- Sticky neck when the summary line and neck take 60 % of the window height or less, at every width (TC 30 Nov).
- One sentence per view under the tab bar; one muted line per control in Filter only (TC 30 Nov).
- ★ un-saves (a favorites toggle, Undo); the Saved list, rename and notes stay (TC 30 Nov).
- Left-handed: mirror what left-handed teaching material mirrors (pictures of the neck), keep reading order where it keeps it (TC 30 Nov; v0.57 research: v0.52 already does this).
- Feedback: troycaruanamusic@gmail.com "for now", mail only (TC 30 Nov).
- Competitor review answers (TC, 29 Nov):
  - Never copy another app's design exactly; features, principles and practices that work well may be taken on.
  - `docs/HANDOFF.md`, `docs/CHANGELOG.md`, `docs/BACKLOG.md` stay in the repo.
  - Before-stable order accepted (BACKLOG §1). Left-handed neck before stable; built before the device pass (29 Nov).
- Left-handed round (TC, 29 Nov): mirror the fret axis on every neck, card and ruler, kept per browser; landscape phone = §4 item 7 a (scroll the neck to the top once on a bare address under 500 px tall).
  - Color-vision-safe CAGED option: mock-up round, then an added choice; default palette unchanged. Built in v0.55 (TC 29 Nov, items 18–21): per browser not in links, one set for all four themes, every place CAGED colors appear. Since v0.57: Settings → CAGED colors: Color-safe.
  - Saved views v1 as scoped (review §5.3); a bare address keeps opening the default view.
  - Starter views: the four Help Examples appear in Saved on first run and stay in Help.
  - Sound after stable (closes audit decision 15).
  - Naming and clearance round before any store listing.
  - Self-test: planned, after stable (supersedes the review's recommendation not to plan one).
  - Competitor screenshot check: wanted; Claude runs it (item 5 a, TC 30 Nov), after v0.57 so it compares the new layout.
  - Reddit pass: not run.
- Earlier decisions: the Project's round records.

## 4. Decisions needed (cumulative; answered items are removed)
Answered 30 Nov and built in v0.57: 5 (a, Claude runs the screenshot check: next round), 10 (research; see below), 17 (b), 25 (address), 29–37. Superseded by the Settings menu: 11, 22–24.

1. Round G calls 1–5, Round F calls 1–5, Round E calls 1–4 (Claude's calls in those round records): confirm, or name the ones to change.
3. Price model, when store work starts (no recommendation beyond no subscription, no ads).
4. Hands-on test: who the seven users are; run after BACKLOG §1 items 1–4 (recommended) or on the current build now.
6. Runs-list cut (54 → 17 for C Ionian): kept for later (Round G); no answer needed now.
7. Landscape phone: a built in v0.52. Still open: b) a compact bar under 500 px tall (captions hidden, fewer rows; mock-up first), only if the device pass says so. No answer needed now.
8. First-run sizes (v0.51; v0.57 names): upright phone 7-fret window at M; iPad portrait 0–15 at M; a 1,024 px projector Full neck at M; 1,280 px Full neck at L; phone on its side S. Confirm, or name a change.
9. Device pass: TC runs `docs/DEVICE_CHECKLIST.md` (iPhone, iPad, Android, projector; it covers v0.51–v0.57) and sends the ✗ lines. Not run as of 30 Nov; run it on the v0.57 PR's Deploy Preview. Recommended: before the hands-on test (BACKLOG §1 item 8).
12. New version after a deploy (v0.53): a) downloads in the background and runs from the next open, with no notice (built) · b) a "New version · Reload" line when one is ready. Recommended: a until the hands-on test says otherwise.
13. App icon (v0.53): a) keep the placeholder until the naming round, then design the final one (recommended) · b) design it now · c) change the placeholder (say what).
15. Where ☆ sits on views with no line under the neck (v0.54): a) All positions and In key: at the right end of the summary line (built); Modes: no ☆ · b) a slim line under the neck holding ☆ only (+44 px on a phone) · c) ☆ on the summary line on every view. Recommended: a.
16. Phone head (v0.54): a) under 460 px the title reads Fretboard, so the head stays one row from 390 px (built; v0.57's gear is narrower than the Theme button, still one row at 390, two at 360 and 375 as before) · b) full title, Saved and Copy link as icons · c) full title, two-row head. Recommended: a.
26. With no feedback address (now set): in the release round, a) keep the warning only · b) make the production build fail when it is empty. Recommended: b in the release round.
27. Change list (v0.56): a) one line per version from v0.42 plus one for v0.21–v0.41 (built) · b) at the first stable release, start the list there. Recommended: a now, b at release.
28. Privacy paragraph (v0.56; v0.57 names CAGED colors and the feedback mail): confirm the wording, or name changes. Netlify's own request logging was not checked (UNVERIFIED). Not legal advice.
38. Left-handed, the research's result (item 10, v0.57). Left-handed chord and scale charts mirror the picture: nut on the right, string 1 (high e) still on top of a horizontal diagram, string numbers, chord names and finger numbers unchanged (Lefty Fretz; Fender Tune and Soundslice offer the same mirrored fretboard view). Tab is the same for both hands and reads left to right (Music Theory for Guitar; Berklee Online). v0.52 matched this, so nothing in the drawing changed: necks, cards, ruler, In key numerals and split dots mirror; Frets columns (x 3 2 0 1 0), run steps and chips, and the In key strip keep reading order (the v0.52 calls 10 a–c, now confirmed by practice). Open: a) no "upside-down" view (built; recommended until a player asks) · b) add Hand → Upside-down left-handed (nut on the right and strings flipped top to bottom, for players of an unrestrung right-handed guitar; some fretboard apps offer it).
39. Sticky neck (v0.57): a) the 60 % rule measures the summary line and neck, and the panel under the neck (Scale, Voicing) or the In key strip is pinned with them (built; up to about 50 px more pinned, e.g. 422 of 667 px on an iPhone SE-size window) · b) count that panel too (fewer windows pin: an SE-size phone and a 1,280 × 720 laptop at L stop pinning) · c) pin only summary line and neck, the panel scrolls with the list (the step ‹ › then scroll away on a phone). Recommended: a.
40. Highlight on the Chord tab (v0.57, Claude's call): a) All · Pick only, as every note there is a chord tone (built) · b) All · Chord tones · Pick on every tab for one layout (Chord tones does nothing on the Chord tab). Recommended: a.
41. Settings panel (v0.57, Claude's call): a) stays open while settings change, so each change shows behind it (built) · b) closes on each pick, as the Theme menu did. Recommended: a.
42. ★ Undo (v0.57, Claude's call): a) a line at the foot of the window for 8 s (built) · b) no Undo line; the view can be saved again with ☆. Recommended: a.

## 5. Next
TC: review and merge the v0.57 PR; run the device pass on its Deploy Preview (§4 item 9; v0.57 lines: iPhone 32–38, projector 12–13) and send the ✗ lines; answer §4 items 38–42 (and the still-open 1, 3, 4, 8, 12, 13, 15, 16, 26–28). Then the competitor screenshot check (item 5 a, docs only), then BACKLOG §1 item 7 (naming and clearance round, docs only).
