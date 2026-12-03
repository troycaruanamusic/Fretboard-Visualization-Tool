# Harmony tab and Over update · mock-up round (3 Dec 2026)

Docs only: no app code changed; the version stays v0.57. Base: `main` b85ab1c (PR #39 merged). Branch `overlay-mockup-2026-12-02` (PR #40), extended. Concept: Project docs `claude/fretboard-trainer-overlay-concept-2026-12-02.md`, `claude/fretboard-trainer-harmony-concept-2026-12-02.md`, `claude/fretboard-trainer-layer-rule-harmony-2026-12-02.md`; the first Over mock-up: `docs/reviews/Overlay_Mockup_2026-12-02.md`. Labels: **Fact** = measured, computed or from the code · **Opinion** = Claude's call or recommendation.

- Canvas: https://claude.ai/artifact/4XNUewAPLmnwD2m7K3VPSB, pages "Over · 3 Dec" (3 artboards) and "Harmony · 3 Dec" (8); "Over · 2 Dec" keeps the first round's nine. Each artboard: 390 × 844 and 1,280 × 800, in Light, Dark, Stage and High contrast.
- Screens are the built page with a mock-up harness applied to a scratch copy of `main`: `harmony_2026-12-03/harness.patch` (replaces `overlay_2026-12-02/harness.patch`; adds `over.jsx`, `harmony.jsx`, `intervals.js`; edits `main.jsx`, `chord.jsx`, `chords.jsx`, `modes.jsx`, `neck.jsx`, `scale.jsx`, `desc.jsx`, `atlaschords.jsx`, `atlasidentify.jsx`, `app.css`), drawn by `harmony_2026-12-03/capture_harmony.py`. Measures: `harmony_2026-12-03/measures.json` (390, 834 and 1,280 px; 117 frames, no console errors). Interval check: `harmony_2026-12-03/check_intervals.mjs`. Headless Chrome only; no real device, no WebKit.

## TC's answers (3 Dec)
- Harmony concept 73–81: all as recommended. 73 a (Chord · All positions is the arpeggio home; no Scale-menu entries), 74 (rename it Arpeggio), 75 (Modes on the shared Key), 76 (cut Pick by and Numbers from; Arpeggio button on Harmony · Chords), 77 a (interval lessons as Unit 7, Modes Unit 8), 78 (opens on Intervals), 79 (pair color = CAGED window), 80 (Type, Degrees, Chord finder), 81 (mock up Intervals here).
- Over: 46 b, 47 membership view, 48 as drawn; the first mock-up's 73–76, **renumbered 82–85** (their numbers clashed with the Harmony set): 82 a (Degree in key in the pinned board at every width), 83 a (None and Scale's chord fold into the Chord or scale menu), 84 a (Numbers from), 85 (Claude's calls 1–7 as drawn).
- PR #40 extended, not redrawn.

## Numbering (Fact)
Three chats of 2 Dec each numbered new decisions from 73. In this record: Harmony concept 73–81 keep their numbers; the Over mock-up's 73–76 are 82–85; the curriculum outline's 73–77: its 73 (two-note harmony unit) is settled by 77 a; its 74–77 are **86–89**. New items start at 90.

## What is drawn
**Over (Scale tab)**
- Panel: Chord or scale (Root, then a menu: None · Scale's chord · Chords · Scales) and Numbers from (Scale root · Over root). Root grays out for None and Scale's chord; Numbers from grays out for None.
- Degree in key (I–vii°) in the pinned board under the relation line whenever Over is on.
- The CAGED-kept alternative, redrawn in the four themes for the record.

**Harmony tab** (Explore: Scale · Chord · Chord finder · Harmony)
- Sub-tabs Intervals · Chords · Modes, as the Chord tab's; opens on Intervals.
- Intervals: Key · Interval (3rds · 4ths · 6ths · 10ths) · Strings (the interval's pairs + All); Frets · Labels (Intervals · Notes · NNS · None). One pair: the walk I to I, eight pairs. All: every pair inside Frets. Chosen degree filled in its window color, the rest open squares; the strip shows each degree's pair and size (M3, m3, P4, A4, M6, m6, M10, m10).
- Chords: In key moved unchanged; caption Type; Arpeggio button in the summary line.
- Modes: the chart on the shared Key; a minor key shows the relative major's modes with Aeolian marked and the line "A minor is Aeolian, the 6th mode of C major"; Find a parent key moves the shared Key; Labels Notes · Degrees.

**Chord tab:** Voicing · Arpeggio (In key gone to Harmony); Arpeggio's bar is Chord (Root, Quality), then Position, Frets, Dot color, Labels, Filter. Voicing's panel button and Chord finder's card link read Arpeggio.

## Interval engine check (Fact)
`check_intervals.mjs`: 1,832 checks, 0 failed.
- The workbook (corrected, fixes 1–9): all 101 pairs. Boxes: every listed pair lit with its numeral and note names under Strings All and the block's frets. Walks (C 6ths on 2–4, 1–3, 3–5): the exact eight-pair sequence.
- An independent brute-force model (every two-note shape on the interval's string pairs, frets 0–21, both notes in the key, right letter distance and size; numeral by decision 68): 12 keys × major and minor × 4 intervals, 5,018 pairs, identical to the engine's All.
- 408 walks (every key, mode, interval and pair): eight pairs I to I, every pair in the model, I at its lowest place, climbing with at most one octave drop. 98 walks drop an octave near the top of the neck (In key's rule).
- Frets windows are 5 or 7 frets: the workbook's G, C and E boxes (frets 0–5, 0–6, 0–6) and the G 6ths box (0–4) fit a 7-fret window; the A boxes (2–10, 0–10, 3–10) need 0–15 or Full neck.

## Measures (Fact; CSS px, Dark; the four themes give the same positions)
| | 390 × 844 | 834 × 1,194 | 1,280 × 800 |
|---|---|---|---|
| Over: None, neck top (v0.57) | 521 (521) | 435 (435) | 325 (325) |
| Over on, panel closed, neck top (short / long name) | 611 / 681 | 509 | 385 |
| Over on, panel open, neck top | 845 | 603 | 465 |
| Over panel height (2 Dec) | 156 (304) | 86 (162) | 72 (72–134) |
| Degree in key row | 66 | 66 | 52 |
| Board: v0.57 → Over on | 442 → 532 | 442 → 516 | 468 → 528 |
| Intervals, neck top: walk / walk, summary on two lines / All with a window | 575 / 603 / 693 | 413 | 365 |
| Harmony · Chords neck top (v0.57 In key) | 697 (697) | 489 (489) | 365 (365) |
| Harmony · Modes chart top (v0.57 Modes) | 497 (373) | 413 (359) | 365 (325) |
| Chord · Arpeggio neck top (v0.57 All positions, Any chord) | 571 (645) | 485 (489) | 365 (365) |

- Pinned (sticky) in every Over, Intervals, Chords and Arpeggio frame. No sideways page scroll in any frame. Walk necks scroll sideways at 390 and 834 (full neck, as In key) and fit at 1,280.
- Over panel open on a 390 × 844 phone: the neck starts at 845, one pixel below the screen. With Degree in key in the board, stepping chords no longer needs the panel open.
- Harmony · Modes sits 124 px lower at 390 than the Modes tab: the sub-tab row, the Key group (Key + Major / Minor in place of one Parent key menu) and the two-line description.
- No new color pairs: Intervals reuses In key's filled tile with ink label, outlined tile with muted label, and the CAGED window colors.

## Five-check layer rule, item by item
Checks: 1 one home · 2 replace before adding · 3 invisible when off · 4 one word per job · 5 earns a lesson.
| Item | 1 | 2 | 3 | 4 | 5 | Result |
|---|---|---|---|---|---|---|
| Over (Scale tab) | ✓ | ✓ one control; Highlight: Chord tones retired | ✓ Over: None = v0.57 at every width | ✓ after 83 and 84 | ✓ units 3, 6, 8 | keep |
| Over menu: None, Scale's chord first (83 a) | ✓ | ✓ removes the three-way control | ✓ | ✓ "Pick" now Highlight's only | ✓ | keep |
| Degree in key in the board (82 a) | ✓ Chord · Arpeggio's degree row is cut (76) | ✓ moved, not added | ✓ only while Over is on (+66 / 52 px) | ✓ | ✓ 6.6 | keep |
| Numbers from (84 a) | ✓ Chord's copy cut (76) | ✓ | ✓ | ✓ one name, one place | ✓ | keep |
| CAGED-kept alternative | ✓ | ✓ | ✓ | ✗ the shared-note ring is the ‹ › step ring | ✓ | not chosen (47) |
| Harmony tab in the Modes tab's place | ✓ | ✓ no net tab | ✓ | ✓ | ✓ units 3, 7, 8 | keep |
| Sub-tabs Intervals · Chords · Modes | ✓ | ✓ the Chord tab's pattern | ✓ | ✓ | ✓ | keep |
| Interval control | ✓ | the one new control | ✓ | ✓ | ✓ Unit 7 (77 a) | keep |
| Strings pairs + All | ✓ | ✓ In key's control | ✓ | ✓ string numbers | ✓ 7.1–7.4 | keep |
| Frets in Intervals | ✓ | ✓ the shared control | ✓ grayed on a walk, nothing moves | ✓ | ✓ boxes (7.1) | keep, live with All only (call 3) |
| Labels: Intervals from the lower note | ✓ | ✓ In key's set | ✓ | ✓ | ✓ 7.1 (quality by size) | keep (calls 1, 2) |
| Strip third line: interval size | ✓ | ✓ reused strip | ✓ | ~ on Chords the same line names the CAGED form | ✓ | keep (call 5) |
| Pair color: CAGED window (79) | ✓ | ✓ | ✓ | ✓ | ✓ Unit 5 link | keep (call 6) |
| Harmony · Chords: caption Type | ✓ | ✓ moved | ✓ neck at v0.57's height | ✓ fixes Voicing vs Voicing | ✓ 3.5 | keep |
| Arpeggio button (76) | ✓ opens the one arpeggio home | ✓ offsets Pick by + Numbers from (−2) | ✓ no height added | ✓ same word as the sub-tab | ✓ 5.5 | keep |
| Harmony · Modes on the shared Key (75) | ✓ one key control | ✓ Parent key retired | ~ chart 40–124 px lower | ✓ Degrees | ✓ 8.1, 8.5 | keep |
| Chord · Arpeggio, Pick by and Numbers from cut | ✓ | ✓ −2 controls | neck 74 px higher at 390 (a cut, not an add) | ✓ | ✓ 5.x | keep |
| Chord finder tab name | ✓ | ✓ | ✓ fits 390 | ✓ | ✓ 4.5 | keep |

## Claude's calls (decision 90: confirm or change)
1. Intervals labels: the lower note reads 1, the upper note its interval from it (3 or ♭3, 4 or ♯4, 6 or ♭6, 10 or ♭10). No root frame on pairs.
2. On Strings All with Labels Intervals, only the chosen degree's pairs carry labels: a note can sit in two pairs (a B-string note is the top of a 2–3 pair and the bottom of a 1–2 pair). Notes and NNS label every note.
3. Frets is grayed out on a walk (the walk covers the neck, as In key) and live with All.
4. Numerals above the neck sit over each pair's lower note (spans of neighboring pairs overlap); on All, the chosen degree's numeral over each copy.
5. The strip's third line gives the interval size; on a walk it is underlined in the pair's window color. A CAGED form name is not used for pairs (concept cut list).
6. Pair color (79) reads the key's CAGED windows, the ones that hold both notes (split for two, neutral for none), as the Scale tab colors notes.
7. With I chosen, both I pairs of a walk (I and its octave) are filled.
8. Arpeggio sits in Harmony · Chords' summary line; it opens Chord · Arpeggio on the chosen chord (V7 → G7).
9. Harmony · Modes in a minor key: Aeolian marked and one line naming it; Find a parent key moves the shared Key to the parent major (so Scale and Intervals follow).
10. Over panel: Root grays out for None and Scale's chord; Numbers from grays out for None (nothing moves).

## Findings
- Lesson 8.2 (one root, seven colors) and 8.1 in the curriculum outline name a "Modes from: Parent key · Same root" control. v0.57's Modes chart has no such control (Fact: `modes.jsx`); it shows the parent's modes only, as drawn. Decision 92.
- The curriculum outline's 7.1 step reads "Labels Degrees"; the Intervals view names its labels Intervals (In key's set). Wording fix in the outline, no decision.

## Decisions for TC
**Settled this round:** Harmony 73–81 as recommended; Over 46 b, 47 membership, 48 as drawn, 82 a, 83 a, 84 a, 85 (renumbered from 73–76); the curriculum outline's 73 by 77 a. HANDOFF item 70 (arpeggios as Scale-menu entries) is superseded by 73 a.

New:
90. Claude's calls 1–10 above: confirm or change.
91. Build split: a) three builds: (1) structural pass, no new control: Harmony tab with Chords and Modes moved, shared Key in Modes, renames (Type, Degrees, Chord finder, Arpeggio), Pick by and Numbers from cut, Arpeggio button, link redirects, Help, descriptions and Saved names; (2) Over; (3) Harmony · Intervals with the workbook test file (recommended: one new control per build, check 2) · b) one build for all.
92. Lessons 8.1–8.2 (parallel modes): a) taught on the Scale tab's Mode menu with the key fixed, stepping modes; Harmony · Modes stays relative (recommended; no new control) · b) add "Modes from: Parent key · Same root" to Harmony · Modes.

Carried forward (open):
- 72. Scale list review: a) the Scale menu · b) the runs list · c) both.
- 86 (curriculum outline 74). The seven chords of a key as lesson 3.5 in Unit 3 (recommended), or in Unit 7.
- 87 (75). Unused controls: A keep for later "Beyond" units, B exempt as list mechanics, C cut / hide candidates as listed (recommended), or another split.
- 88 (76). Pilot links: a) the Deploy Preview of PR #39 (merged; it should still serve v0.57: verify) · b) production; lessons in pairs after the watch-first session (recommended), or all four at once.
- 89 (77). Lesson voice: imperative, plain, about 40 words; "you" only in "Test yourself" (as drafted), or as TC prefers.
- HANDOFF §4 items 1, 3, 4, 8, 9, 12, 13, 15, 16, 26–28, 38–42; the cut-off chord-spellings sentence (30 Nov); PR #40 review and merge.
- Parked: 64 modes later; fingering; price model; the seven hands-on testers.
