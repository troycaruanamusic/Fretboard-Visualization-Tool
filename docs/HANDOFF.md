# Fretboard Trainer · handoff

State carried between chats. Created 29 Nov 2026 (the repo had no handoff file; round records up to Round G live in the claude.ai Project "Guitar Fretboard Trainer App" as `claude/fretboard-trainer-*.md`). Keep this file short; detail goes in the round record or the review it names.

## 1. State (29 Nov 2026, after the colour-blind mock-up round)
- `main` = v0.54 (de422a6): PR #35 merged, carrying v0.53 (no CDN, installable, offline) and v0.54 (Saved views v1). The v0.53 branch mix-up is closed.
- Colour-blind CAGED option (BACKLOG §1 item 5): mock-up round done, docs only, on branch `cvd-caged-mockup-2026-11-29` (PR into `main`). Record: `docs/reviews/CVD_CAGED_Mockup_2026-11-29.md`; canvas https://claude.ai/artifact/SQcUaNcPuHYzFcrm8edKs8. Proposed set C `#E57697` · A `#FFC08B` · G `#9E9001` · E `#6B9CF9` · D `#6FDDDC`, one for all four themes; lowest pair ΔE under deuteranopia 7.0 → 19.6 (Dark), 3.5 → 19.6 (Light). Build after §4 items 18–21.
- Device pass: results not received (the round prompt's "Device-pass results" line was left as its placeholder); treated as not run. None of v0.51–v0.54 has been on a real device or WebKit. The mock-up PR's Deploy Preview serves the same app as `main` (v0.54), so the pass can run there.
- Production publishes from the `production` branch; PRs into `main` get Deploy Previews.

## 2. Where things are
- App: `apps/fretboard/`, shared core `core/`, build `build.mjs` (README has the file map).
- Reviews: `docs/reviews/`. Colour-blind CAGED mock-up: `docs/reviews/CVD_CAGED_Mockup_2026-11-29.md` (scripts and figures in `docs/reviews/cvd_caged_2026-11-29/`). Competitor and user-voice review: `docs/reviews/Competitor_User_Voice_2026-11-29.md`; its coded rows `docs/reviews/competitor_2026-11-29/coded_comments.csv` and the Sheet https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ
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
9. Device pass: TC runs `docs/DEVICE_CHECKLIST.md` (iPhone, iPad, Android, projector; it covers v0.51–v0.54) and sends the ✗ lines. PR #35 is merged, so run it on the mock-up PR's Deploy Preview (same app as `main`) or on production after `main` reaches it. Recommended: before the Colour-blind build round, so its fixes land first.
10. Left-handed, what stays as it is (Claude's calls, v0.52): a) run step ‹ › and its chips keep note order (previous / next), not screen direction · b) In key ← → and the chord strip keep I to vii left to right · c) Frets columns stay low E to high e (x 3 2 0 1 0), the usual chord-chart order for either hand. Confirm, or name the ones to mirror.
11. Where Hand lives: a) in the Theme menu, captioned Theme and Hand (built; the phone head keeps one row) · b) a head button of its own (the head wraps to two rows on 375–429 px phones, 36 px taller) · c) in More on each neck. Recommended: a.
12. New version after a deploy (v0.53): a) downloads in the background and runs from the next open, with no notice (built) · b) a "New version · Reload" line when one is ready. The state is in the link either way, so a reload loses nothing. Recommended: a until the hands-on test says otherwise.
13. App icon (v0.53): a) keep the placeholder (a neck with five CAGED-coloured squares) until the naming round, then design the final one (recommended) · b) design it now · c) change the placeholder (say what).
15. Where ☆ sits on views with no line under the neck (v0.54, Claude's call): a) All positions and In key: at the right end of the summary line, just above the neck (built); Modes: no ☆ (no neck) · b) a slim line under the neck on those two, holding ☆ only (+44 px on a phone) · c) ☆ on the summary line on every view, Scale and Voicing included, for one place everywhere. Recommended: a.
16. Phone head with Saved in it (v0.54): a) under 460 px the title reads Fretboard (the installed app's short name), so the head stays one row from 390 px (built) · b) full title, Saved and Copy link as icons on a phone · c) full title, two-row head (+36 px). Recommended: a.
17. ★ on a view already saved (v0.54): a) opens Saved at that row; un-saving is Delete in the list, with Undo (built) · b) ★ un-saves, as a favourites toggle (a renamed view and its note go with one tap). Also: a saved link holds the other tabs' settings too, as Copy link does (a Scale run stays in a Chord view's link), so two views that look alike can both be saved. Keep, or save only the tab's own settings (later round). Recommended: a, and keep.
18. Colour-blind: where it lives (mock-up shows More → Dot colour, three cells, one row at 360 and 390 px): a) a third Dot colour value, in the link like CAGED and Neutral, so a shared link sets it for whoever opens it · b) the same control, but remembered per browser like Theme and Hand and not written to the link, so a teacher's link opens in Colour-blind for a student who chose it · c) in the Theme menu beside Hand, with Dot colour left as CAGED / Neutral. Recommended: b (a colour-vision need belongs to the reader, not the view).
19. Colour-blind: the name. a) Colour-blind (mock-up) · b) Colour-blind safe (wider; may not fit one row at 360 px) · c) another. Recommended: a.
20. Colour-blind: the set. a) C `#E57697` rose · A `#FFC08B` peach · G `#9E9001` olive-gold · E `#6B9CF9` blue · D `#6FDDDC` turquoise, one for all four themes (mock-up) · b) keep G yellow in Dark and Stage with a second set (`#FAA5A8` `#DF8129` `#F1F97A` `#789FDC` `#25FEFF`, D bright cyan; same figures, two sets to keep; not drawn) · c) name a change. Note: in Light and High contrast, A and D sit at 1.5 : 1 against the neck (today 2.2 and 1.7 at worst); the dot edge carries them. Recommended: a.
21. Colour-blind: scope. a) every place the CAGED colours appear: dots, ruler, path list, voicing cards, Identify, In key (today Dot colour changes only the neck's dots) · b) the neck's dots only. Recommended: a (goes with 18 b).

## 5. Next
TC: run the device pass (§4 item 9) and send the ✗ lines; answer §4 items 18–21 (and the still-open 10–13, 15–17); merge the mock-up PR. Then the Colour-blind build round (BACKLOG §1 item 5), then item 6 (feedback address, dated change list, privacy paragraph).
