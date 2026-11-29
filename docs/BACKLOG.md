# Fretboard Trainer · backlog

Planned and proposed work, in order. Source for §1–§3: `docs/reviews/Competitor_User_Voice_2026-11-29.md` (pattern ids U1–U16, section numbers as cited). Items marked "proposed" await TC's answer in HANDOFF §4.

## 1. Before a stable version
1. **Device pass and phone fit** (U5, U15; review §6.3). iPhone, iPad, Android phone, projector. First-run Frets and Neck size from the viewport. Known from the numbers: only the 5- and 7-fret windows fit a 390 px phone; the 7-fret window at M needs 396 px. Effort S. Proposed.
2. **Left-handed neck** (U3; §6.2). Mirror the fret axis on every neck, card and ruler; kept per browser. Effort M. Proposed.
3. **No CDN at launch; installable; works offline** (U14; §6.5, §6.7). Bundle React, precompile JSX (already on the Round G "what comes next" list), manifest and service worker. Effort M. Proposed.
4. **Saved paths → Saved views v1** (U11, with U6 and U8; §5). **Planned by TC (29 Nov); not built.** See §2 below.
5. **Color-vision-safe CAGED option** (U13; §6.1). Mock-up with contrast figures first; added Dot colour choice; default palette unchanged. Effort S–M. Proposed.
6. **Feedback address, dated change list, privacy paragraph** (U12, U16; §6.7). Effort S. Proposed.
7. **Decisions, no build:** name (§6.6), price model (U1), sound now or later (U9).
8. **Hands-on test**, seven users, five tasks (§7).

## 2. Saved paths (planned feature; findings of 29 Nov)
- **Why:** TC wants quick recall of the scale positions and chords being learned. In the comments: saving is praised where it exists, a cap on saved items is resented, users want to save from where they are and to resume where they left off (U11: 6 mentions, 4 apps; thin sample).
- **Competitors:** own scales / chords / patterns and favorites (Guitar Fretboard: Scales); export and one-tap import of setups (Guitar Vista); chord collections (ChordBank); favorites behind a paid tier (Reverse Chord Finder Pro); tutor-made exercises shared with students (CAGEDify). No listing read claims sync.
- **Scope proposed for v1:** a saved view = the link the app already writes (tab, key, filters, chosen run or voicing, Identify shape) plus a name, optional note and date. ☆ on the line under the neck saves the view; a Saved button in the head beside Copy link opens the list (rename, delete, reorder, open). Stored in this browser only; export / import as a file (import adds, never overwrites). The four Help Examples as starter views. No accounts, no sync.
- **Later:** lists (per student, lesson or song); one link that carries a whole list.
- **Open:** HANDOFF §4 items 10 and 11.
- **Effort:** M (one round).

## 3. After stable
- **Sound** (U9): tap a marker to hear it; ‹ › plays the run; iOS rules in review §6.4. Decision pending.
- **Self-test** (U7): only if the name keeps "Trainer". Decision pending.
- **Lists and list links** for Saved views.

## 4. Carried from the round records
- Runs-list cut (Round G): revisit.
- 9th / 11th / 13th chords.
- Notation-display audit.
- More themes beyond the four, if wanted.

## 5. Out of scope (recorded)
- Other tunings (25 and 29 Nov). The review found demand in 5 apps (U4); the decision stands; flagged in review §4.3.
- Microphone features; tuner; metronome (separate apps).
