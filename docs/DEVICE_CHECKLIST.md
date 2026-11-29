# Fretboard Trainer · device checklist (v0.51)

BACKLOG §1 item 1. Expected values come from headless Chrome at the sizes named (29 Nov 2026), not from real devices or WebKit. Mark each line ✓ / ✗ with a note; a ✗ goes into the next round.

Before each device: open the Deploy Preview of the PR in a private tab (no stored Theme or Neck size), with a bare address (no `?…`).

## iPhone (Safari)
1. First run, upright: Frets = 7-fret window 0–6, Neck size = S, address gains `?range=w7-0`; no sideways scroll on the neck.
2. Neck size M, then L, still upright: M fits with no sideways scroll; L scrolls a little on a 375 px-wide phone (SE, 13 mini) and fits on 390 px and wider.
3. ‹ › slide the window to 15–21 and back; the labels stay readable; nothing past the window shows.
4. Scroll the list under the neck: the neck stays pinned at the top (sticky) on a tall phone; on an SE-size phone it scrolls away (by design, under 600 px of height).
5. Rotate to landscape and reload: Neck size follows the screen (XS) unless one was picked in step 2; Frets stays as the address says. Note how far down the neck starts (expected: below the first screen; the head and bar take about 360 px).
6. In landscape, scroll to the neck: at XS the six strings, fret numbers and ruler fit one screen; note whether M does with Safari's bars shown.
7. Copy link opens the share sheet; the shared link opens the same view on a second device.
8. Selects (Key, Scale, Frets, Labels) open the iOS picker; nothing zooms the page on tap; pinch-zoom works and the page returns to width.
9. Themes: Light, Dark, Stage, High contrast all readable in daylight and in a dim room.
10. Tap targets: every button and segment hit first time with a thumb (44 px on touch).

## iPad (Safari)
1. First run, portrait (about 820 px wide): Frets = 0–15, Neck size = S, no sideways scroll.
2. First run, landscape (about 1,180 px): Frets = Full neck, Neck size = M, no sideways scroll.
3. Rotate without reloading: nothing jumps or overflows; reload in the new orientation and note the size chosen.
4. Split View / Slide Over at a third of the screen: the app behaves as an upright phone (7-fret window at S on a bare address).
5. Steps 7–10 of the iPhone list.
6. With a keyboard or trackpad, if one is to hand: Tab reaches the tab bar, bar controls and list rows in order.

## Android phone (Chrome)
1. First run, upright (360–412 px wide): 7-fret window 0–6 at S; no sideways scroll at XS, S or M; L scrolls a little at 360 px.
2. At 360 px the head wraps (title on one row, buttons on the next); note whether that reads well.
3. Landscape reload: Full neck at XS where the phone is about 844 px wide or more; 0–15 at XS on narrower ones (about 800 px).
4. Copy link opens Android's share sheet.
5. The system Back button: goes back through tab changes, not out of the app on the first press after a tab change.
6. Steps 3, 4, 8–10 of the iPhone list.

## Projector (laptop on HDMI, as in a lesson)
1. Mirror the laptop at the projector's resolution (often 1,024 × 768 or 1,280 × 800) with a bare address in a private window: at 1,024 wide expect Full neck at S, at 1,280 Full neck at M; no sideways scroll.
2. From the back of the room, at each theme: which theme reads best; whether the CAGED colours stay apart (yellow G against orange A, blue E against green D are the pairs to watch); whether the root frame is visible.
3. Neck size L at 1,280: the neck scrolls sideways (Full neck needs about 1,270 px at L); pick 0–15 or a window for L.
4. Browser zoom at 125 % and 150 % (Ctrl/Cmd +): the neck re-fits or scrolls; nothing overlaps.
5. Full-screen (F11 or the browser's full screen): the neck fits with no sideways scroll.

## Record
Device, OS and browser version, pass / fail per line, screenshots of any ✗. Add the results to HANDOFF §1 (one line) and the details to the next round's record.
