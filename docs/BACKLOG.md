# Fretboard Trainer · backlog

Planned and proposed work, in order. Source for §1–§3: `docs/reviews/Competitor_User_Voice_2026-11-29.md` (pattern ids U1–U16, section numbers as cited). Accepted by TC 29 Nov (HANDOFF §3) unless marked otherwise.

## 1. Before a stable version
1. **Device pass and phone fit** (U5, U15; review §6.3). Code half built in v0.51 (first-run Frets and Neck size from the screen; 7-fret window fits 360 px at M); landscape phone scrolls the neck to the top on a bare address (v0.52). Left: TC runs `docs/DEVICE_CHECKLIST.md` on iPhone, iPad, Android and a projector (now covers v0.52 too). Effort S.
2. **Left-handed neck** (U3; §6.2). **Built in v0.52** (every neck, card and ruler mirrored; per browser; in Settings since v0.57). v0.57 research: matches left-handed teaching practice, no rendering change. Open: HANDOFF §4 item 38 (an upside-down view). Effort M.
3. **No CDN at launch; installable; works offline** (U14; §6.5, §6.7). **Built in v0.53** (React bundled from npm, JSX compiled at build time, manifest, placeholder icons, service worker). Left: the install and offline lines of `docs/DEVICE_CHECKLIST.md` on real devices; final icon with the naming round (item 7). Open: HANDOFF §4 items 12–13. Effort M.
4. **Saved paths → Saved views v1** (U11, with U6 and U8; §5). **Built in v0.54** as scoped in §2. Left: the Saved lines of `docs/DEVICE_CHECKLIST.md` (iPhone 19–26) on real devices. Open: HANDOFF §4 items 15–16. ★ un-saves since v0.57 (item 17 b).
5. **Color-vision-safe CAGED option** (U13; §6.1). Added Dot colour choice; default palette unchanged. **Mock-up done** (29 Nov, docs only): `docs/reviews/CVD_CAGED_Mockup_2026-11-29.md`, canvas https://claude.ai/artifact/SQcUaNcPuHYzFcrm8edKs8. Proposed Colour-blind set, one for all four themes: C `#E57697` · A `#FFC08B` · G `#9E9001` · E `#6B9CF9` · D `#6FDDDC`; lowest pair ΔE in any theme 19.6 deuteranopia, 19.3 protanopia, 14.4 tritanopia (today 3.5–7.0, 5.8–8.7, 6.8–12.5); every label 4.6 : 1 or more. **Built in v0.55** (TC 29 Nov: items 18–21 = b, a, a, a): More → Dot colour = CAGED · Colour-blind · Neutral, per browser, not in links; every place CAGED colours appear; shipped figures = mock-up's. Left: the device pass's v0.55 lines (iPhone 27–29, projector 10); a color-blind tester in the hands-on test. Since v0.57 it is Settings → CAGED colors: Color-safe (items 22–24 superseded). Effort S–M.
6. **Feedback address, dated change list, privacy paragraph** (U12, U16; §6.7). **Built in v0.56** (Help: Feedback, Privacy, Changes, with jump links at the top). Feedback address set in v0.57 (troycaruanamusic@gmail.com, mail only). Left: the Help lines of `docs/DEVICE_CHECKLIST.md` (iPhone 30–31) on real devices. Open: HANDOFF §4 items 26–28. Effort S.
7. **Naming and clearance round** (§6.6), docs only. Price model (U1) still open (HANDOFF §4). The app icon is a placeholder until then (v0.53); the manifest name is Fretboard Trainer, short name Fretboard.
8. **Hands-on test**, seven users, five tasks (§7), after items 1–4 unless TC says otherwise.
9. **Competitor screenshot check** (§6.8), docs only. Claude runs it (TC 30 Nov, item 5 a), next round, against the v0.57 layout.
10. **Layout round on TC's 30 Nov feedback.** **Built in v0.57**: Settings menu, five neck sizes, Filter with Highlight, Dot color in the bar, sticky neck at every width, view descriptions, ★ un-saves, American spelling. Left: the v0.57 lines of `docs/DEVICE_CHECKLIST.md` (iPhone 32–38, projector 12–13). Open: HANDOFF §4 items 39–42.

## 2. Saved paths (findings of 29 Nov; v1 built in v0.54)
- **Why:** TC wants quick recall of the scale positions and chords being learned. In the comments: saving is praised where it exists, a cap on saved items is resented, users want to save from where they are and to resume where they left off (U11: 6 mentions, 4 apps; thin sample).
- **Competitors:** own scales / chords / patterns and favorites (Guitar Fretboard: Scales); export and one-tap import of setups (Guitar Vista); chord collections (ChordBank); favorites behind a paid tier (Reverse Chord Finder Pro); tutor-made exercises shared with students (CAGEDify). No listing read claims sync.
- **Scope proposed for v1:** a saved view = the link the app already writes (tab, key, filters, chosen run or voicing, Identify shape) plus a name, optional note and date. ☆ on the line under the neck saves the view; a Saved button in the head beside Copy link opens the list (rename, delete, reorder, open). Stored in this browser only; export / import as a file (import adds, never overwrites). The four Help Examples as starter views. No accounts, no sync.
- **Later:** lists (per student, lesson or song); one link that carries a whole list.
- **Decided (TC 29 Nov):** v1 as above; a bare address keeps opening the default view; the four Help Examples appear as starter views and stay in Help.
- **Effort:** M (one round).
- **Built (v0.54):** as above, with two placements by Claude (HANDOFF §4 items 15–16): ☆ ends the summary line on All positions and In key, which have no line under the neck; Modes has no ☆. The phone title reads Fretboard under 460 px so Saved fits the head's row.

## 3. After stable
- **Sound** (U9): tap a marker to hear it; ‹ › plays the run; iOS rules in review §6.4. After stable (TC 29 Nov).
- **Self-test** (U7): planned (TC 29 Nov). Scope to set in a review round first: what is asked (find a note, name a note, find a run), no microphone, no account.
- **Lists and list links** for Saved views.

## 4. Carried from the round records
- Runs-list cut (Round G): revisit.
- 9th / 11th / 13th chords.
- Notation-display audit.
- More themes beyond the four, if wanted.
- Color-safe check by a red-green color-blind player (hands-on test, review §7); the figures are a simulation only.
- Upside-down left-handed view (strings flipped top to bottom), only if a player asks (HANDOFF §4 item 38).
- **Arpeggios** (TC 2 Dec, HANDOFF §4 items 70–71; home changed 3 Dec, item 73 a: Chord · Arpeggio, was All positions, which already lights every chord tone per window; the round adds the runs list under it and no Scale-menu entries. The text below is the 2 Dec plan): Scale-menu entries under an Arpeggios heading, played as a line through every chord tone in the CAGED window (more than the voicing: C in the C shape adds G on string 1 fret 3; the A shape needs C♯ on string 5 fret 4). First set: major, minor, diminished and augmented triads; 7, maj7, m7, m7♭5, dim7. Major-type qualities use the major windows, minor-type the minor; dim, aug and dim7 windows to check. Risk (layer check 1): whether Chord → All positions already lights every chord tone per window; checked in the Harmony concept round. Round after the overlay build, with the scale list review (item 72: Scale menu, runs list or both; options: grouped headings, a short default list with More scales, fewer default rows). Lessons: Learn units 4–6. Source: Project doc `claude/fretboard-trainer-arpeggios-decisions-2026-12-02.md`.
- **Fingering** (parked, TC 2 Dec): to specify later for chords, scales and runs: economy of motion, efficient fingering, barre chords. No round planned.

## 5. Out of scope (recorded)
- Other tunings (25 and 29 Nov). The review found demand in 5 apps (U4); the decision stands; flagged in review §4.3.
- Microphone features; tuner; metronome (separate apps).
