# Touch targets — Fretboard Trainer v0.57

## Method and limits

- Every element that is a button/select/input/a[href]/role=radio|tab|option, or has a React onClick/onPointerDown handler (read from __reactProps), with a non-zero box, in views 1-15 plus Filter > Highlight > Pick on (pick) and Full neck (fullneck). An element inside a clickable ancestor (marker button inside a tappable fret cell, row button inside a clickable tr, card hit button inside a clickable card) is not counted separately: the ancestor is the tap box. Disabled targets are excluded. Box = getBoundingClientRect in CSS px. Gap = edge-to-edge distance to the nearest other counted target in the same state.
- Contexts: phone-portrait 390×844, phone-landscape 844×390, ipad-portrait 820×1180; dsf 2, has_touch, is_mobile. `(pointer:coarse)` matched in all three: {'phone-portrait': True, 'phone-landscape': True, 'ipad-portrait': True}.
- Thresholds: Apple HIG 44 × 44 pt; WCAG 2.2 SC 2.5.8 24 × 24 CSS px, with its spacing exception checked (a 24 px circle on the target's center must not touch another target or another undersized target's circle).
- Headless Chrome; boxes are layout boxes (no hit-slop or OS touch-adjustment). Counts are summed over the 17 states × 3 contexts, so one control appears once per state it is visible in.

## By role (sorted by count under 44)

| role | count | < 44×44 | < 24×24 | smallest w×h | common sizes | min gap to neighbor (flagged) | smallest examples |
|---|---|---|---|---|---|---|---|
| neck fret cell (tap picks degree) | 1107 | 1107 | 0 | 24.9×33 | 37x39 (68), 46x39 (66), 42x39 (63), 32x39 (54) | 0.0 | ph-landscape v1 "3" 24.9×33; ph-landscape v3 "3" 24.9×33 |
| panel button (▲ ▼ / All positions) | 72 | 60 | 0 | 36.3×44 | 40x44 (40), 36x44 (20), 105x44 (4), 108x44 (4) | 6.0 | ph-portrait v1 "Previous row" 36.3×44; ph-portrait v1 "Next row" 36.3×44 |
| segment (radio), narrow: Position/Octaves/Strings/numeral cells | 60 | 60 | 0 | 27.9×44 | 33x44 (42), 28x44 (3), 31x44 (3), 35x44 (3) | 2.0 | ph-portrait v8 "I" 27.9×44; ph-portrait v1 "1" 32.6×44 |
| list sort header | 189 | 24 | 0 | 43.2×44 | 59x44 (27), 62x44 (27), 47x44 (27), 43x44 (24) | 0.5 | ph-portrait v1 "Path" 43.2×44; ph-portrait v2 "Path" 43.2×44 |
| Span stepper − + | 21 | 21 | 0 | 34×44 | 34x44 (21) | 8.0 | ph-portrait v1 "Span: more" 34×44; ph-portrait v2 "Span: more" 34×44 |
| Saved row button | 48 | 18 | 0 | 40×44 | 40x44 (18), 80x44 (8), 69x44 (8), 76x44 (4) | 6.0 | ph-portrait v14 "Move All five positions down" 40×44; ph-portrait v14 "Move Chord tones in the scale " 40×44 |
| Pick degree chip | 15 | 15 | 0 | 41.8×44 | 44x44 (6), 43x44 (6), 42x44 (3) | 6.0 | ph-portrait vpick "3E" 41.8×44; ph-portrait vpick "2D" 42.7×44 |
| save star ☆/★ | 39 | 13 | 0 | 40×44 | 81x44 (24), 40x44 (10), 42x44 (3), 89x44 (2) | 6.0 | ph-portrait v1 "Saved view" 40×44; ph-portrait v2 "Saved view" 40×44 |
| In key ◀ ▶ | 6 | 6 | 0 | 39.0×67 | 39x67 (4), 39x132 (2) | 8.0 | ph-landscape v9 "Previous chord" 39.0×67; ph-landscape v9 "Next chord" 39.0×67 |
| Frets window ‹ › | 3 | 3 | 0 | 34×44 | 34x44 (3) | 0.0 | ph-portrait v1 "Window up a fret" 34×44; ph-portrait v3 "Window up a fret" 34×44 |
| run step ‹ › | 3 | 3 | 0 | 40×44 | 40x44 (3) | 0.0 | ph-portrait v3 "Next note" 40×44; ph-landscape v3 "Next note" 40×44 |
| text link | 45 | 3 | 3 | 57.1×17 | 159x44 (3), 162x44 (3), 176x44 (3), 160x44 (3) | 84.0 | ph-portrait v15 "troycaruanamusic@gmail.com" 199.9×17; ph-landscape v15 "troycaruanamusic@gmail.com" 199.9×17 |
| head Settings gear | 51 | 0 | 0 | 44×44 | 103x44 (34), 44x44 (17) | – |  |
| head button | 153 | 0 | 0 | 52.8×44 | 100x44 (34), 57x44 (34), 67x44 (32), 84x44 (17) | – |  |
| tab | 204 | 0 | 0 | 76.1×44 | 88x44 (68), 85x44 (32), 91x44 (30), 80x44 (26) | – |  |
| select | 144 | 0 | 0 | 64×44 | 64x44 (39), 134x44 (33), 201x44 (24), 142x44 (21) | – |  |
| segment (radio) | 579 | 0 | 0 | 45.4×44 | 73x44 (114), 49x44 (90), 63x44 (60), 81x44 (60) | – |  |
| bar button | 27 | 0 | 0 | 248.6×44 | 249x44 (27) | – |  |
| list row (tr) | 801 | 0 | 0 | 477.7×44 | 812x44 (305), 788x44 (293), 515x44 (152), 575x44 (33) | – |  |
| summary chip ✕ | 6 | 0 | 0 | 107.3×44 | 107x44 (3), 182x44 (3) | – |  |
| Clear all link | 6 | 0 | 0 | 65.6×44 | 66x44 (6) | – |  |
| run step chip | 18 | 0 | 0 | 77.5×44 | 79x44 (9), 77x44 (3), 80x44 (3), 78x44 (3) | – |  |
| sub-tab | 36 | 0 | 0 | 62.5×44 | 115x44 (12), 104x44 (6), 62x44 (6), 74x44 (4) | – |  |
| card | 87 | 0 | 0 | 254.7×270 | 358x270 (24), 263x290 (22), 255x306 (20), 263x318 (5) | – |  |
| button: button.btn.text-sm.transition-colors{sho < p | 3 | 0 | 0 | 161.8×44 | 162x44 (3) | – |  |
| In key strip cell | 21 | 0 | 0 | 64.5×63 | 64x63 (7), 101x63 (7), 97x63 (7) | – |  |
| Identify string mute/open button | 36 | 0 | 0 | 56×44 | 56x44 (36) | – |  |
| Identify tap cell | 792 | 0 | 0 | 44×44 | 44x44 (360), 64x44 (36), 60x44 (36), 58x44 (36) | – |  |
| button: button.btn.text-sm.transition-colors < span.flex | 6 | 0 | 0 | 61.9×44 | 62x44 (3), 106x44 (3) | – |  |
| Identify name row | 3 | 0 | 0 | 334×52 | 334x80 (1), 788x52 (1), 764x52 (1) | – |  |
| button: button.btn.text-sm.transition-colors{toc < div.ito | 3 | 0 | 0 | 251.5×44 | 252x44 (3) | – |  |
| Modes ▸ toggle | 21 | 0 | 0 | 44×44 | 44x44 (21) | – |  |
| Settings segment | 39 | 0 | 0 | 52.4×44 | 134x44 (24), 52x44 (15) | – |  |
| Saved open row | 12 | 0 | 0 | 320×44 | 462x44 (8), 320x44 (4) | – |  |

Not counted separately (inside a clickable ancestor): {'neck marker button (no handler; inside cell)': 1107, 'row button inside tr': 801, 'card hit button (inside card)': 87, 'text link': 15}. Excluded: {'Frets window ‹ › (disabled)': 3, 'Span stepper − + (disabled)': 21, 'neck marker button (not tappable) (disabled)': 165, 'run step ‹ › (disabled)': 3, 'Saved row button (disabled)': 6}.

## Neck tap boxes (whole fret cell is the target; neighbors touch, gap 0)

| screen | neck | Frets | cell w min–max | cell h | tile / small tile | fret columns in view | neck scrolls | < 44 | < 24 |
|---|---|---|---|---|---|---|---|---|---|
| phone-portrait | XS | 7-fret window | 41.1–50.1 | 28 | 20 / 16 | 7 | no | all | none |
| phone-portrait | S | 7-fret window | 40.1–49.8 | 33 | 23 / 18 | 7 | no | all | none |
| phone-portrait | M | 7-fret window | 40.0–49.0 | 39 | 26 / 20 | 7 | no | all | none |
| phone-portrait | L | 7-fret window | 39.5–48.6 | 46 | 30 / 24 | 7 | no | some (narrow frets) | none |
| phone-portrait | XL | 7-fret window | 42–46.5 | 53 | 34 / 28 | 7 | no | some (narrow frets) | none |
| phone-portrait | XS | Full neck | 21–39 | 28 | 20 / 16 | 10 | yes | all | some (w) |
| phone-portrait | S | Full neck | 24–46 | 33 | 23 / 18 | 8 | yes | all | none |
| phone-portrait | M | Full neck | 29–54 | 39 | 26 / 20 | 7 | yes | all | none |
| phone-portrait | L | Full neck | 34–64 | 46 | 30 / 24 | 6 | yes | some (narrow frets) | none |
| phone-portrait | XL | Full neck | 39–74 | 53 | 34 / 28 | 5 | yes | some (narrow frets) | none |
| phone-landscape | XS | Full neck | 25.8–47.9 | 28 | 20 / 16 | 22 | no | all | none |
| phone-landscape | S | Full neck | 24.9–47.7 | 33 | 23 / 18 | 22 | no | all | none |
| phone-landscape | M | Full neck | 29–54 | 39 | 26 / 20 | 19 | yes | all | none |
| phone-landscape | L | Full neck | 34–64 | 46 | 30 / 24 | 16 | yes | some (narrow frets) | none |
| phone-landscape | XL | Full neck | 39–74 | 53 | 34 / 28 | 13 | yes | some (narrow frets) | none |
| phone-landscape | XS | Full neck | 25.8–47.9 | 28 | 20 / 16 | 22 | no | all | none |
| phone-landscape | S | Full neck | 24.9–47.7 | 33 | 23 / 18 | 22 | no | all | none |
| phone-landscape | M | Full neck | 29–54 | 39 | 26 / 20 | 19 | yes | all | none |
| phone-landscape | L | Full neck | 34–64 | 46 | 30 / 24 | 16 | yes | some (narrow frets) | none |
| phone-landscape | XL | Full neck | 39–74 | 53 | 34 / 28 | 13 | yes | some (narrow frets) | none |
| ipad-portrait | XS | 0–15 | 36.3–59.0 | 28 | 20 / 16 | 16 | no | all | none |
| ipad-portrait | S | 0–15 | 37.0–58.6 | 33 | 23 / 18 | 16 | no | all | none |
| ipad-portrait | M | 0–15 | 36.6–58.2 | 39 | 26 / 20 | 16 | no | all | none |
| ipad-portrait | L | 0–15 | 40–64 | 46 | 30 / 24 | 15 | yes | some (narrow frets) | none |
| ipad-portrait | XL | 0–15 | 46–74 | 53 | 34 / 28 | 13 | yes | none | none |
| ipad-portrait | XS | Full neck | 25.0–46.4 | 28 | 20 / 16 | 22 | no | all | none |
| ipad-portrait | S | Full neck | 24.1–46.2 | 33 | 23 / 18 | 22 | no | all | none |
| ipad-portrait | M | Full neck | 29–54 | 39 | 26 / 20 | 18 | yes | all | none |
| ipad-portrait | L | Full neck | 34–64 | 46 | 30 / 24 | 15 | yes | some (narrow frets) | none |
| ipad-portrait | XL | Full neck | 39–74 | 53 | 34 / 28 | 13 | yes | some (narrow frets) | none |

Neck cells respond to a tap whenever the note is in scope (picks/releases that degree — the same handler Filter → Highlight → Pick uses); in Position All they are inert (tile buttons disabled). Identify's tap cells are ≥ 44 × 44 on touch by design (rowH 44, columns ≥ 44).
