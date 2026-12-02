# Overlay (Over) · mock-up round (2 Dec 2026)

Docs only: no app code changed. Base: v0.57, branch `layout-v057-2026-11-30` (PR #39, not merged). Concept: Project doc `claude/fretboard-trainer-overlay-concept-2026-12-02.md`; layer rule: `claude/fretboard-trainer-layer-rule-harmony-2026-12-02.md`. Labels: **Fact** = measured or computed · **Opinion** = Claude's call or recommendation.

- Design canvas: https://claude.ai/artifact/4XNUewAPLmnwD2m7K3VPSB ("Fretboard Trainer: overlay (Over) mock-up"), nine artboards.
- Screens are the built v0.57 page with a mock-up harness applied to a scratch copy: `overlay_2026-12-02/harness.patch` (adds `over.jsx`, edits `neck.jsx`, `scale.jsx`, `app.css`), drawn by `overlay_2026-12-02/capture_overlay.py`. Positions and heights: `overlay_2026-12-02/measures.json`. Headless Chrome only; no real device, no WebKit.
- TC's settled inputs: 45 accepted; 46–48 drawn as recommended (placement b, membership view, §5 scope defaults), with the CAGED-kept display beside it.

## What is drawn
**Over** in the Scale tab's first row, after Scale (and Mode). The button names the reference set ("A major pentatonic", "B major") or reads None. It opens a panel under the first row, as Filter does under the second:
- **Over**: None · Scale's chord · Pick.
- **Chord or scale**: root (12) and a menu of every Chord-tab quality, then the Scale-tab scales.
- **Degree in key**: the key's I–vii (E major: I ii iii IV V vi vii°); a tap picks that triad.
- **Labels from**: Scale root · Over root.

On the board:
- Summary line: "E major pentatonic · over A major pentatonic", then the relation line, each part led by its mark: "Shared E F♯ B C♯ (R 2 5 6) · Scale only G♯ (3) · Over only A (4)". Degrees follow Labels from.
- Membership view: shared = light fill, large tile (Neutral's chord-tone look); scale only = gray fill, small tile (Neutral's other notes); Over only = dashed outline in the text color with a full-strength label; neither = Other notes as today. CAGED fills are off and Dot color is grayed out while Over is on; the window ruler and Position stay. The scale root keeps its inner frame; with Labels from: Over root the Over root reads R.
- Filter: Highlight is All · Pick (Chord tones moved into Over as Scale's chord), off while Over is on.

## Examples (Fact: the relation lines as drawn)
| Frame | Relation line |
|---|---|
| E major pentatonic over A major pentatonic | Shared E F♯ B C♯ (R 2 5 6) · Scale only G♯ (3) · Over only A (4) |
| A major pentatonic over A minor pentatonic | Shared A E (R 5) · Scale only B C♯ F♯ (2 3 6) · Over only C D G (♭3 4 ♭7) |
| E major pentatonic over B (V), Labels from Over root | Shared B F♯ (R 5) · Scale only C♯ E G♯ (2 4 6) · Over only D♯ (3) |
| E major pentatonic over A (IV), Labels from Over root | Shared C♯ E (3 5) · Scale only B F♯ G♯ (2 6 7) · Over only A (R) |

All match the concept's figures (E pentatonic reads 4 5 6 R 2 over B and 5 6 7 2 3 over A). "A major over A minor pentatonic" was read as A major pentatonic, as in the concept's §1; the A major scale over A minor pentatonic is one menu change if that was meant.

Each example at 390, 834 and 1,280 px, Dark and Light (24 screens), plus: CAGED kept (two examples), Position 4 E, Over: None against v0.57, the Filter panel, and the phone-stepping variant.

## Measures (Fact; CSS px, Dark; Light the same)
| | 390 × 844 | 834 × 1,194 | 1,280 × 800 |
|---|---|---|---|
| Neck top, v0.57 | 521 | 435 | 325 |
| Neck top, Over: None | 521 | 435 | 325 |
| Neck top, Over on, panel closed (short / long name) | 537 / 607 | 435 | 325 |
| Neck top, Over on, panel open | 849–919 | 605 | 405–467 |
| Panel height | 304 | 162 | 72–134 |
| Board (summary, relation line, neck, panel under it), v0.57 → Over on | 442 → 458 | 442 → 442 | 468 → 468 |
| Board pinned (sticky) | yes, every frame | yes | yes |
| Over-only notes on the full neck | E over A pent 11 · A maj over A min pent 32 · E over B 10 · E over A 11 |||

- First row at 390: Over: None and short names ("B major") sit beside Scale (row 136 px, as v0.57); "A major pentatonic" wraps to its own line (+70 px).
- No sideways page scroll in any frame.
- Contrast (WCAG): the dashed outline and its label on the neck's ground 12.7 : 1 Dark, 15.6 : 1 Light. Ink labels on shared 13.1 / 6.0, on scale only 7.7 / 9.8. Shared and scale-only fills differ by 1.7 / 1.6 : 1, with size as the second cue (as Neutral today); scale-only on the Light ground is 1.5 : 1 and its dot edge carries it, as today.
- The membership view uses no hue, so color-vision type does not affect it (by construction; not tested with a player). CAGED kept depends on the CAGED colors.

## Phone stepping (finding)
With the panel open on a 390 × 844 phone the neck starts at 849–919 px, below the screen. Scrolling pins the board and the panel scrolls away, so a chord cannot be stepped (Degree in key) with the neck in view. Variant drawn (artboard "Stepping chords on a phone"): the Degree in key row sits in the pinned board under the relation line while Over is on; neck top 611 px at 390, board 532 px, still pinned at all three widths. Decision 73.

## Five-check layer rule
| Check | Result |
|---|---|
| 1 One home | Pass. Scale tab only; "scale against a chord" has one home, as Highlight: Chord tones moves into it. |
| 2 Replace before adding | Pass. One bar control added (Over); Highlight: Chord tones retired. Its panel groups sit inside the one control, as Filter's do. Variant 73 a puts one row in the board while Over is on. |
| 3 Invisible when off | Pass (measured). Over: None leaves the neck where v0.57 has it at every width. While on: board +16 px at 390 (relation line wraps), +0 at 834 and 1,280; pinned throughout. |
| 4 One word per job | Two collisions, one fail in the alternative. "Pick" names two jobs (Highlight: pick degrees; Over: pick a chord or scale): decision 74. "Labels from" (Scale) and "Numbers from" (Chord → All positions) do one job under two names: decision 75. CAGED kept: the ring marking shared notes is the ‹ › step ring: fail. "Degree in key" reuses the Chord tab's words for the same job: pass. |
| 5 Earns a lesson | Pass pending the coverage table: Learn unit 6 (scale over chord, blends) uses Over, Labels from: Over root and Degree in key. |

## Membership view or CAGED kept (decision 47)
- Membership: four classes read at a glance; no hue; same marks at every width.
- CAGED kept: every shared note carries root frame, split fill and ring together on one tile; the ring is the ‹ › step marker; on a 1,280 screen the eye goes to window colors before membership. Recommended: membership view (Opinion).

## Claude's calls (confirm; decision 76)
1. Over's panel opens under the first row (as Filter's under the second) and stays open while choices change (as Settings, item 41 a).
2. Scale's chord, not "This scale's chord", so the three cells fit 390.
3. Dot color is grayed out while the membership view is on, so nothing moves.
4. Over-only notes show whatever Other notes says; inside a Position window, run or Strings set they show only inside it (off-window scale notes stay open squares).
5. Relation-line degrees follow Labels from; names are spelled from the Over root for Over-only notes.
6. The Over button shows the full name; at 390 a long name wraps the first row (+70 px).
7. No line under each panel control (Filter has one each); the panel would be about 60 px taller at 390 with them.

## Build notes (for the overlay build)
- The harness is not build code: state lives in `scale.jsx` from `window.__OVER`, not in the link. The build adds link fields (Over kind, root, type, Labels from), Saved views, and old `notes=ct` links opening as Over: Scale's chord.
- `neck.jsx`: membership sizing and fills, the dashed tile, labels from the Over root, the relation line in `.sumrow` (wrapping while Over is on).
- Help: Over paragraph; Filter's Highlight line.
- Checks: the four examples' relation lines and every tile's class against an independent model; 390 / 834 / 1,280 × four themes; link round trip; the device pass.
