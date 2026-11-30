# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (30 Nov 2026, after the Feedback / privacy build round)
- `main` = e99150f (v0.55 app; PR #37, Colour-blind dots, merged).
- v0.56 · Feedback, change list, privacy (BACKLOG §1 item 6): PR #38 into `main`, branch `feedback-privacy-2026-11-30`. Help ends with Feedback, Privacy and Changes, reached from jump links at its top. **No feedback address yet** (TC gives it later): Feedback is left out of Help and the build warns until `FEEDBACK` in `apps/fretboard/about.js` is set. Record: `docs/CHANGELOG.md` v0.56.
- Device pass: not run (TC, 30 Nov). None of v0.51–v0.56 has been on a real device or WebKit. The checklist covers v0.51–v0.56; run it on this PR's Deploy Preview.
- Production publishes from the `production` branch; PRs into `main` get Deploy Previews.

## 2. Where things are
- App: `apps/fretboard/`, shared core `core/`, build `build.mjs` (README has the file map).
- Reviews: `docs/reviews/`. Colour-blind CAGED mock-up: `docs/reviews/CVD_CAGED_Mockup_2026-11-29.md` (scripts and figures in `docs/reviews/cvd_caged_2026-11-29/`; shipped figures `figures_shipped.txt`, build screenshots `capture_build.py`). Competitor and user-voice review: `docs/reviews/Competitor_User_Voice_2026-11-29.md`; its coded rows `docs/reviews/competitor_2026-11-29/coded_comments.csv` and the Sheet https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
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
  - Color-vision-safe CAGED option: mock-up round, then an added Dot colour choice; default palette unchanged. Built in v0.55 (TC 29 Nov, items 18–21): Colour-blind, per browser not in links, one set for all four themes, every place CAGED colours appear.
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
9. Device pass: TC runs `docs/DEVICE_CHECKLIST.md` (iPhone, iPad, Android, projector; it covers v0.51–v0.56) and sends the ✗ lines. Not run as of 30 Nov; run it on the v0.56 PR's Deploy Preview. Recommended: before the hands-on test (BACKLOG §1 item 8).
10. Left-handed, what stays as it is (Claude's calls, v0.52): a) run step ‹ › and its chips keep note order (previous / next), not screen direction · b) In key ← → and the chord strip keep I to vii left to right · c) Frets columns stay low E to high e (x 3 2 0 1 0), the usual chord-chart order for either hand. Confirm, or name the ones to mirror.
11. Where Hand lives: a) in the Theme menu, captioned Theme and Hand (built; the phone head keeps one row) · b) a head button of its own (the head wraps to two rows on 375–429 px phones, 36 px taller) · c) in More on each neck. Recommended: a.
12. New version after a deploy (v0.53): a) downloads in the background and runs from the next open, with no notice (built) · b) a "New version · Reload" line when one is ready. The state is in the link either way, so a reload loses nothing. Recommended: a until the hands-on test says otherwise.
13. App icon (v0.53): a) keep the placeholder (a neck with five CAGED-coloured squares) until the naming round, then design the final one (recommended) · b) design it now · c) change the placeholder (say what).
15. Where ☆ sits on views with no line under the neck (v0.54, Claude's call): a) All positions and In key: at the right end of the summary line, just above the neck (built); Modes: no ☆ (no neck) · b) a slim line under the neck on those two, holding ☆ only (+44 px on a phone) · c) ☆ on the summary line on every view, Scale and Voicing included, for one place everywhere. Recommended: a.
16. Phone head with Saved in it (v0.54): a) under 460 px the title reads Fretboard (the installed app's short name), so the head stays one row from 390 px (built) · b) full title, Saved and Copy link as icons on a phone · c) full title, two-row head (+36 px). Recommended: a.
17. ★ on a view already saved (v0.54): a) opens Saved at that row; un-saving is Delete in the list, with Undo (built) · b) ★ un-saves, as a favourites toggle (a renamed view and its note go with one tap). Also: a saved link holds the other tabs' settings too, as Copy link does (a Scale run stays in a Chord view's link), so two views that look alike can both be saved. Keep, or save only the tab's own settings (later round). Recommended: a, and keep.
22. Neutral and the palette (v0.55, Claude's call): a) Neutral keeps the reader's palette, so with Colour-blind chosen the ruler, lists and cards stay in it while the dots go grey (built) · b) Neutral resets to the CAGED palette. Recommended: a.
23. Dot colour cells (v0.55): a) each at its own width (built; More stays one row at 1,280 px) · b) equal cells as elsewhere (Dot colour wraps to a second row of More at 1,280 px). Recommended: a.
24. Where Colour-blind can be chosen: a) More → Dot colour only, on Scale and Chord → All positions (built; it then applies on every tab) · b) also in the Theme menu beside Hand, so a reader on Voicing, In key or Identify finds it. Recommended: a until the hands-on test (one tester colour-blind, review §7) says otherwise.
25. Feedback address: TC to give it (one line, `FEEDBACK` in `apps/fretboard/about.js`). The link is a mail link only: a web form would be another site, which the no-third-party position (review §6.7) and the build rule exclude. Confirm mail only, and say whether the address should be one made for the app (recommended, so it can be handed on or filtered) or an existing one.
26. With no address set (v0.56): a) Feedback is left out of Help and the build warns (built) · b) the production build fails until it is set, so a stable release cannot ship without it. Recommended: a now, b in the release round.
27. Change list (v0.56): a) one line per version from v0.42 plus one line for v0.21–v0.41 (built) · b) at the first stable release, start the list there and drop the development lines. Recommended: a now, b at release.
28. Privacy paragraph (v0.56): confirm the wording, or name changes. Claude's calls in it: the browser's offline copy of the app files is named (it is Cache Storage, not local storage), and "the site's host receives the request any web page receives" (Netlify's own request logging was not checked this session; Deploy Previews can carry Netlify's preview toolbar, production does not by default, UNVERIFIED). Not legal advice; a school may ask for more.

**TC feedback, 30 Nov (after v0.56); items 29–37 proposed, not yet answered.** TC asked for: American spelling (Color, not Colour); neck sizes moved down a step (XS→S, S→M, M→L, L→XL) plus a new, smaller XS; a better name and place for Colour-blind (perhaps a settings or display menu with theme, hand and marker colours; Frets perhaps there too); a neck that stays in view on a PC while the list scrolls (sticky today only under 900 px wide and 600 px or more tall); a more coherent More menu; whether Tones duplicates the Chord tab; a one-sentence description of each function.
29. Neck sizes: five, XS S M L XL; today's XS, S, M, L become S, M, L, XL at the same sizes (a stored size keeps its look); new XS about 15 % under today's XS. Today's XS already uses the 11 px label floor, so new XS: a) labels at 10 px at XS only · b) no labels at XS · c) 11 px labels on smaller markers (tight). Recommended: a.
30. A Settings menu in the head (gear; replaces the Theme menu): Theme, Hand, Neck size, CAGED colors. Frets: a) stays in the bar (it is in links and the 5- and 7-fret windows slide with ‹ ›; recommended) · b) moves to Settings. Supersedes item 11.
31. The colour-blind palette: in Settings as "CAGED colors: Standard · Color-safe" (recommended), or "Colorblind-friendly". The bar keeps Dot color = CAGED · Neutral only. Supersedes items 22–24.
32. More becomes Filter: Strings · Highlight (All · Chord tones · Pick, which shows the degree chips; Tones and Focus merged) · Other notes. Dot color moves to the bar's second row, taking Neck size's place. Recommended.
33. Chord tones on the Scale tab: a) keep, as a Highlight option (the scale over its chord, which the Chord tab does not show; recommended) · b) remove.
34. Sticky neck at every width when the summary line and neck take 60 % of the window height or less; otherwise it scrolls, as on short phones today. Recommended.
35. One-sentence descriptions: a) one sentence per view under the tab bar, and one muted line per control inside the Filter panel only (recommended) · b) a line under every group in the bar (taller bar) · c) ⓘ buttons.
36. Spelling scope (Claude's call): American in everything a reader sees (app, Help) and in docs from now on; code names (`dotColour`) and the link format (`dots=`) unchanged, so old links and saved views still open. Confirm.
37. Build directly as v0.57 on the Deploy Preview (recommended) or mock-up first.

**TC answers, 30 Nov (for the v0.57 round):** 29 a (10 px labels at the new XS) · 30 a (Settings menu; Frets stays in the bar) · 31 "CAGED colors: Standard · Color-safe" in Settings · 32 yes (More → Filter: Strings · Highlight · Other notes; Dot color in the bar) · 33 a (Chord tones kept as a Highlight option) · 34 yes (sticky neck at 60 % of the window height or less) · 35 a (one sentence per view, one line per Filter control) · 36 confirmed (American spelling in all reader-facing text and new docs) · 37 build directly. 25: feedback address troycaruanamusic@gmail.com "for now" (mail only). 17: b, ★ un-saves (a favorites toggle); the list, rename and notes stay. 10: left-handed should mirror as left-handed teaching material does, where it helps visualizing, in line with standard practice: Claude to research that practice and apply it (replaces 10 a–c). 5: a, Claude runs the competitor screenshot check (after the v0.57 round, so it compares the new layout).

## 5. Next
TC: give the feedback address (§4 item 25); run the device pass on this PR's Deploy Preview (§4 item 9; v0.56 lines: iPhone 30–31, projector 11) and send the ✗ lines; answer §4 items 22–28 (and the still-open 10–13, 15–17); merge the v0.56 PR. Then the v0.57 layout round on TC's 30 Nov feedback and answers (above), then the competitor screenshot check (item 5 a), then BACKLOG §1 item 7 (naming and clearance round, docs only).
