`main` @ `0b0af18` (= PR #28, v0.49) · build reviewed: `round-g-layout` @ `d23af60` (PR #29, v0.50, open) · branch `docs-competitor-user-voice`

# Fretboard Trainer · competitors and user voice (29 Nov 2026)

Docs only: no app code, test or Help changed. Scope: fingered guitar, standard tuning (TC, 25 Nov). The tuner and metronome are separate apps and are not covered. Method follows ChordCharts rounds S5 / S6 (`docs/reviews/final/S5_competitors_design.md`, `S6_user_voice.md` in that repo), with their access lessons applied. Coded rows: the Sheet "Fretboard Trainer · competitor user comments, coded" (https://claude.ai/artifact/HYAh5TV2jao7GUvBRzngqJ) and `docs/reviews/competitor_2026-11-29/coded_comments.csv`.

**Rule carried from ChordCharts (TC 14 Oct; assumed to hold here, confirm in §8).** Never copy another app. Comments are evidence of what players need, not of how another app answers the need.

**Confidence labels.** FACT = read on a cited page or in the repo · INFERENCE = drawn from facts (every grouping of comments into U1–U16 is the writer's) · SPECULATION = a guess, said so · UNVERIFIED = stated by a reviewer or developer and not checked, read only as a search snippet, or recalled without a page opened this session · **3P** = a third-party mirror, not the store or forum itself. Quotations came through a page reader: near-verbatim, letter-for-letter UNVERIFIED; one per source at most, eight words at most; no reviewer names.

**Method.** One collector, 29 Nov 2026. Stores: 16 App Store pages (US; GB for Fretuoso; DE for Solo; CA for Oolimo) and 3 Google Play pages. Mirrors: justuseapp.com for Fretonomy, Fret Pro, Fretuoso and ChordBank. Forums: Loopy Pro, Rig-Talk, Cracking the Code, JustinGuitar Community, theFretBoard. One primary theme per comment and a second where plainly stated, on the 13 themes of the brief plus "other". **Pattern** = three or more independent mentions across two or more apps; anything less is a one-off. Counts were computed by script and again by formulas in the Sheet; the two agree (§10).

**Limits (read before trusting a count).**
1. **No Reddit.** `old.reddit.com` is blocked for the fetch tool (SITE_BLOCKED) and no search returned a Reddit URL. Claude in Chrome was not connected (the session ran from the mobile app). Held open for a follow-up pass, not dropped (§8, item 1).
2. **No YouTube comments.** No search returned a watch URL.
3. **The Gear Page and TDPRI by snippet only.** Both thread fetches failed with a client error; two rows (TP-1, TD-1) rest on search-result text and are marked UNVERIFIED.
4. **Store pages show 3–4 reviews each**, Apple's or Google's own selection. No recent-first feed: Apple's search API is robots-blocked. So "newest first" could not be honored; dates are recorded per row instead.
5. **43 % of rows are 3P mirror rows** (82 of 192): undated, no stars. 49 % of all rows are undated (95). Only 37 rows are dated inside the last 24 months (from 29 Nov 2024); nothing here is weighted by date beyond that count.
6. **Skew to note-quiz apps.** Fretonomy, Fretuoso, Fret Pro, Solo and the JustinGuitar trainer give 112 of 192 rows. Visualizers closest to this app have few written reviews (Guitar Fretboard: Scales 8, all praise; Fretboard 2; Guitar Vista 4). The user voice below is mostly that of drill-app users.
7. **Praise-heavy.** 103 praise-led, 53 complaint-led, 36 mixed. Store-selected reviews favor praise.
8. **Guessed Google Play addresses returned another app's page** (smartChord, Fretonomy): discarded. smartChord's row is 3P only.
9. **Guitar Vista's four reviews** landed within 31 days in generic wording; authenticity doubted (INFERENCE). They carry no pattern.
10. **No competitor screenshot was viewed.** §6.8 works from listing text.
11. **Apple's guideline page was not opened** (the approval request went unanswered). §6.4–6.7 statements about Apple rules, iOS audio and school-privacy law are from model knowledge: UNVERIFIED this session, to be checked against the primary pages before any store work.
12. **Small samples** (under 10 rows) are marked in §3.1. Per-app findings for those apps are anecdotes.

**Verdict in four sentences.** 192 comments on 20 apps and tools show this category's users complaining most about paying (subscriptions, ads, paywalled basics), microphone detection, fitting a neck on a phone, missing sound, left-handed support and other tunings, and praising focused, uncluttered screens and one-time prices. Fretboard Trainer v0.50 already answers the clutter, label-clarity, fret-range and content-accuracy patterns, and its mix of Scale, Chord, Identify and Modes in one app is rare in the set (one other app, seen through 3P listings only). Five gaps matter before a stable version: an unverified phone layout, no left-handed neck, a build that needs a CDN at launch, CAGED colors that collapse under red-green color blindness, and no way to save and recall views. Three findings conflict with recorded decisions and are flagged, not acted on: other tunings (asked for in 5 apps), sound (missing here, present in 16 of 19 competitors), and the name, since "Fretboard Trainer" is both taken in the stores and read in this category as a note quiz.

---

## 1. Answers at a glance

| Asked | Answer | Where |
|---|---|---|
| 1. Competitors | 19 mapped in full, 17 more in one line each; iOS is crowded with 2026 entrants; web tools are free; no desktop app verified | §2 |
| 2. Comments | 192 coded (61 store, 82 mirror, 37 forum, 12 snippet); 37 dated in the last 24 months; no Reddit, no YouTube | §3, Limits |
| 3. Patterns | 16 (U1–U16), 5 of them thin (under 6 mentions); 8 complaint or mixed one-offs | §3.3 |
| 4. Map to the app | Solved or solved in direction 4 · partly solved 3 · gap 4 · out of scope 3 · open decision or planned 2 | §4 |
| 5. Saved paths | Named saved views per device, built on the link the app already writes; export / import file; one Saved button and one ☆ | §5 |
| 6. Blind spots | Deuteranopia leaves 3 of 5 adjacent CAGED boundaries under ΔE 10; no left-handed mode; only the 5- and 7-fret windows fit a 390 px phone; CDN at launch; name collision | §6 |
| 7. User test | 7 users, 5 tasks, 25 minutes, own device; pass bar and form | §7 |

---

## 2. Competitor map

### 2.1 Apps mapped in full (FACT from the cited page unless marked)

Year-less App Store dates are read as 2026 ("inf."). Prices are US unless marked.

| App | Developer | Platforms | Price model | Last update | Rating (count) | Core features | Src |
|---|---|---|---|---|---|---|---|
| Fretonomy – Learn Fretboard | Strong Apps LLC | iPhone, iPad, Mac (M1+), Vision; Android UNVERIFIED | Free + IAP ($2.99–$99.00 items; subscription for premium scales/chords per reviewer and developer reply) | v31.2.0, listed "1d ago" (≈ 28 Nov 2026) | 4.6 (2.5K) US | 35+ games (notes, intervals, chords, staff, circle of fifths), 9 instruments, custom tunings, 950+ scales explorer, chord chart explorer, ear training, mic detection, tuner, metronome, heat-map stats, saved chord shapes | A1 |
| Fretuoso | Catloaf Software LLC | iPhone, iPad, Mac (M1+), Vision | Free with ads + IAP per instrument (GB £21.90 each, £47.90 all; a US search snippet shows $3.99 / $8.99 — storefronts disagree) | v8.3.1, 26 Aug (2026 inf.) | 4.4 (140) GB; 4.6 (820) US per search snippet | Note-location quiz for 11 instruments, staff mode, stats, smart learning, left-handed mode | A15, A24 |
| Fret Pro Guitar Notes Trainer | Fretboard Hacking LLC | iPhone, iPad, Mac, Vision | Free + IAP: $5.99/mo, $39.99/yr, $64.99 lifetime, $4.99 unlock all notes | v3.12.0, Nov 4 (2026 inf.) | 4.8 (811) US | Note drills answered on the real guitar through the mic, spaced repetition, spoken prompts, progress tracking, custom tuning, 6/7/8-string, bass, mandolin | A10 |
| Solo – Fretboard Visualization | Trio Software Ltd (Tom Quayle, David Beebee) | iPhone, iPad, Mac (M1+); Android UNVERIFIED | $17.99 + IAP (Custom Chord Progressions $5.99, Custom Tunings $1.99) | v2.5.2, Jul 10 (2026 inf.); a 3P tracker lists 9 Mar 2026 | 4.7 (659) US; 4.8 (107) DE | Four mic-driven trainers (note, interval, chord changes, scale) by intervallic function; 50+ scales and modes; left-handed toggle; remembers last place per trainer; no speed statistics | A18, A19 |
| Guitar Fretboard Note Trainer | Justin Guitar Ltd | iPhone, iPad, Vision; Android (3P listing) | $1.99 | Not shown; privacy details not yet supplied (INFERENCE: no recent update) | 4.5 (154) US | Four note quizzes, reference neck, note audio, string and note filters | A8 |
| Guitar Fretboard: Scales | Nazar Vorotniak | iPhone, iPad, Mac, Vision; Android | Free + IAP Pro ($1.99 / $17.99); Android build contains ads | iOS v1.3.35, Aug 29 (2026 inf.); Android 27 Aug 2026 | 4.7 (56) US App Store; 4.6 (619) Play, 100K+ downloads | 45+ scales, 35+ chords, 1,600+ patterns (CAGED, 3 notes per string) and chord shapes, custom scales / chords / patterns / tunings / palettes, 35+ tunings, left-handed, note / interval / scale / ear trainers, mic, metronome, tuner, favorite keys and scales, snapshot sharing | A3, A4 |
| Guitar Scales & Patterns Lite | Vladimir Demirev | Android | Free; no ads per description; purchases listed | 29 Nov 2026 | 4.4 (2.11K), 500K+ downloads | Scales and modes, box-pattern highlighting, harmonized triads, custom guitar and bass tunings, left-hand option, tap to hear, metronome | A9 |
| Fretboard | Sergey Mankovsky | iPhone, iPad, Mac, Vision | Free + Unlock All $4.99 (other storefront pages show a $3.99–$4.99 paid price) | v1.5.0, Mar 25 (2026 inf.) | 3.3 (4) US | Scales and arpeggios in CAGED positions; degrees, note names or dots; whole neck or 4–5 frets; pinch zoom; collects no data | A5 |
| Guitar Vista – Chords & Scales | Vista8 Studio Ltd. | iPhone, iPad, Mac (M1+), Vision | Free + Pro lifetime $8.99 | v1.03, Apr 21 (2026 inf.) | 4.7 (14) US | Zones and layers on the neck, CAGED, voicings, arpeggios, tab and notation editor, MusicXML import, genre progressions, export / one-tap import of setups | A6 |
| FretBoard: Chords & Scales | Marc Mennigmann (TheMM) | iPhone, iPad, Mac (M1+) | Free + $8.99 lifetime or $3.99/yr | v1.6, Nov 6 (2026 inf.) | 4.3 (4) US | 150+ tunings in 15 instrument groups, 83 scales, 68 chords, marker shapes that follow scale degrees, playback, instrument editor; an Identify feature announced | A7 |
| Guitar Scales & Chords Power | Thomas Gunter | iPhone, iPad | $5.99, no IAP | v2.5.2, 15 Sep 2025 | 4.8 (94) US | CAGED scale positions with the chord shape of each, chords, 48 tunings, left / right-handed, vertical or horizontal neck, playback, tuner, metronome, PDF printing; collects no data | A12 |
| Guitar Scales & Chords (Lessons) | Learn To Master Ltd | iPhone, iPad, Mac (M1+), Vision | Free with ads + Premium $3.99 or $24.99/yr | v27.2, Nov 11 (2026 inf.) | 4.5 (79) US | Playable guitar simulator, scale games, chord and song exercises, backing tracks, left-handed, adjustable neck size | A13 |
| Guitar Scales: String Theory | Denis Andrasec | iPhone, iPad, Mac (M1+), Vision | Free + $2.99/mo or $17.99/yr | v1.2.9, Nov 2 (2026 inf.) | 4.9 (33) US | 48+ scales in any key for guitar, bass, ukulele; custom scales and tunings; intervals and octaves; several playback sounds | A17 |
| Guitar Fretboard Addict | Michael Rylee | iPhone, iPad, Mac (M1+), Vision | $4.99 + IAP (Chords $4.99, Solo $2.99, E♭ tuning $4.99) | v1.7.6, 11 Jun 2025 | 3.0 (9) US | Note, chord, soloing, ear and sight-reading drills in 11 keys; custom exercises; collects no data | A14 |
| ChordBank | Better Notes, LLC | iPhone, iPad, Vision | Free + IAP: ad-free $4.99/mo or $47.90/yr; All Access $14.99/mo (4 apps) | v4.8.0–4.9.1 (date not shown) | 4.7 (6.2K) US | Curated chord library, reverse chord finder, saved chord collections, left-handed, lessons, games, progressions; scales live in a companion app | A20 |
| Oolimo Guitar Chords | Oliver Mochmann | iPhone, iPad; Android | One-time: $5.99 US, $7.99 CA | iOS v2.2.3, Jun 30 (2026 inf.); Android 20 Aug 2026 | 4.9 (14) CA App Store; 4.8 (338) Play, 10K+ downloads | Chord finder from a hand-curated voicing database, chord analyzer that names any fingering (inversions, slash chords), left-handed mode, tunings in the analyzer only; collects no data | A22, A23 |
| smart Chords: 40 guitar tools (smartChord) | s.mart Music Lab | Android; iOS UNVERIFIED | Free with ads + IAP (3P) | V13.9 (3P mirror; date UNVERIFIED) | 54,899 ratings per a 3P tracker; Play page not readable | Chord dictionary, reverse chord and reverse scale finders, scale dictionary and pattern reference, fretboard trainer quizzes, custom tuning editor, left-handed, backup and restore, Nashville numbers | C1 |
| Reverse Chord Finder Pro | Ghostdust Pty Ltd | iPhone | Free (guitar, standard tuning); Pro $0.49/mo or $4.99/yr adds piano, notation, other tunings, favorites | v2024.6 | Not read | Tap notes, get chord names | C2 |
| Fretastic | Two independent developers (names not read) | Web (PWA) | Free | Thread 5 Mar 2020; latest comment 19 Feb 2025 | — | Scales, modes and chords in any key; 3-notes-per-string or CAGED positions; degrees; triad / arpeggio highlight; fret-count control; strings and custom tunings; jam tracks | B3, C3 |

### 2.2 Feature matrix against this app's tabs

Y = yes · p = part · - = not offered or not listed · ? = not established this session. Read "-" as "not on the listing", not as proof of absence. INFERENCE from listing text; no app was installed.

| App | Scale | Chord | Identify | Modes | Note quiz | Audio | Left-handed | Other tunings | Saving |
|---|---|---|---|---|---|---|---|---|---|
| **Fretboard Trainer v0.50 (this app)** | Y | Y | Y | Y | - | - | - | - (decided 25 Nov) | p (Copy link only) |
| Fretonomy – Learn Fretboard | Y | p | - | ? | Y | Y | Y | Y | p |
| Fretuoso | p | - | - | - | Y | Y | Y (criticized) | ? | - |
| Fret Pro Guitar Notes Trainer | - | - | - | - | Y | Y | ? | Y | - |
| Solo – Fretboard Visualization | p | p | - | p | Y | Y | Y | IAP | p |
| Guitar Fretboard Note Trainer | - | - | - | - | Y | Y | ? | - | - |
| Guitar Fretboard: Scales | Y | Y | - | Y | Y | Y | Y | Y | Y |
| Guitar Scales & Patterns Lite | Y | p | - | Y | - | Y | Y | Y | ? |
| Fretboard | Y | p | - | Y | - | - | - | - | - |
| Guitar Vista – Chords & Scales | Y | Y | - | Y | - | Y | ? | ? | Y |
| FretBoard: Chords & Scales | Y | Y | planned | ? | - | Y | ? | Y | p |
| Guitar Scales & Chords Power | Y | Y | - | Y | - | Y | Y | Y | p |
| Guitar Scales & Chords (Lessons) | Y | Y | - | Y | Y | Y | Y | ? | p |
| Guitar Scales: String Theory | Y | - | - | ? | - | Y | Y | Y | p |
| Guitar Fretboard Addict | - | p | - | - | Y | Y | Y | IAP | p |
| ChordBank | - | Y | Y | - | Y | Y | Y | separate app | Y |
| Oolimo Guitar Chords | - | Y | Y | - | - | ? | Y | analyzer only | p |
| smart Chords: 40 guitar tools (smartChord) | Y | Y | Y | ? | Y | Y | Y | Y | Y |
| Reverse Chord Finder Pro | - | - | Y | - | - | ? | ? | Pro | Pro |
| Fretastic | Y | Y | - | Y | - | Y | ? | Y | ? |

### 2.3 Other apps and tools found (one line each; search-snippet text, UNVERIFIED beyond it)

| App | Developer | Where and price | What it does (listing text) | Src |
|---|---|---|---|---|
| Guitar Visualizer | Juan Negron | App Store; free download, all features need a subscription | Scale and chord shown as two layers; CAGED positions; every key | C4 |
| Scale Wizard | Wizard Apps Ltd | App Store; free + PRO; 4.5 (2) | Chords linked to scales, CAGED guided practice, live chord and key detection, tuner, metronome, curated videos | C4 |
| Fretionary | Renmus Software LLC | App Store; $9.99/mo, $34.99/yr, $59.99 lifetime | 14 scales and modes, 25 chord types, color-coded CAGED, 22 progressions | C4 |
| Fretbrrd | not read | App Store; free; described as cross-platform | Notes, scales, modes, CAGED chord shapes, playback, progress by string and position | C4 |
| CAGEDify | not read | App Store; free + IAP | Quizzer; chord, arpeggio and scale charts by CAGED interval; tutors design exercises and share them with students | C5 |
| Guitar Scales: Fretboard Gym | Warren Peters | App Store; free + IAP | Note and chord-tone drills inside CAGED scale positions | C4 |
| FretWizard | Alex Douglass | App Store; free | Scales, chords, notes on 7 instruments or a custom tuning | C4 |
| Fretboard: Origin | MeaningfulSound | App Store | 30+ instruments with their tunings | C4 |
| Learn Guitar Scale | not read | App Store; free; 4.0 | CAGED mode; degrees on every note instead of note names | C6 |
| CAGED Unchained | Federico Cavallini | App Store; $3.99 | Major and minor scales across the whole neck | C5 |
| Fretboards | Sigve Røkenes | iPhone; free, no ads or IAP | Notes, 100+ chords in every position, popular scales, custom tunings, capo, ukulele | C7 |
| Frets | ridjam | Google Play | Tap a note to see it everywhere; marked notes list matching chords | C7 |
| Guitar Scales Power | Thomas Gunter | App Store; free | CAGED scale positions with playback; left-handed; tunings | C6 |
| FretMap | not read | Web; free (donations) | Root, pattern, right- or left-handed neck | C8 |
| muted.io guitar scales | not read | Web; free | Scales with notes, degrees and intervals | C8 |
| Guitar Dashboard | M. Hadlow (open source) | Web; free | Theory dashboard (circle of fifths) mapped to the neck | C8 |
| Guitarist's Reference | MY APP CATALOG, INC. | Chrome extension, 4.1 (321), updated 18 Feb 2015; iOS sibling "All Guitar Chords" | Chords, scales, triads, arpeggios, reverse chord finder, quiz, tunings, left / right-handed, favorites | C1 |

Desktop: no desktop-only fretboard app was verified. Neck-diagram editors and notation software with a scale tool exist (model knowledge, UNVERIFIED) and are a different job: making printable diagrams.

### 2.4 What the map says (INFERENCE)

1. **Two categories share the search terms.** Note-quiz trainers (Fretonomy, Fretuoso, Fret Pro, Solo, JustinGuitar) have the ratings volume: 2.5K, 820, 811, 659, 154. Scale and chord visualizers have little: 56, 33, 14, 4, 4 on the App Store, though two Android visualizers show 2.11K and 619. This app is a visualizer.
2. **All four tabs in one app is rare.** Scale + Chord + Identify all at "Y": one of 19 (smartChord, 3P only). Reverse chord naming sits in chord apps (ChordBank, Oolimo); CAGED scale maps sit in scale apps. No listing read offers a modal chart with Nashville numbers; not established either way.
3. **What most competitors list and this app lacks:** sound (16 of 19), a left-handed neck (12 of 19), a note quiz (10 of 19), other tunings (9 of 19 in full), some form of saving (13 of 19).
4. **What this app has that few list:** a sortable list of every run and voicing under the neck, split two-color markers where windows share a note, Copy link, four themes including Stage and High contrast, no account and no data collection.
5. **Price models:** subscriptions and ad-supported free tiers are the norm among the larger apps; one-time prices run $1.99–$17.99; five App Store listings and two Google Play listings declare no data collected.
6. **The field is moving.** One search returned six listings carrying a 2026 copyright (Guitar Visualizer, Scale Wizard, Fretionary, Fretboard: Origin, Fretboard Gym, FretWizard). Saturation raises the bar for a store listing (§6.5).

---

## 3. User voice

### 3.1 Per app

| App | Comments | Complaint | Mixed | Praise | Dated, last 24 months | Undated | Date range of dated comments | Sample |
|---|---|---|---|---|---|---|---|---|
| Fretonomy | 28 | 8 | 7 | 13 | 1 | 24 | 2022-02-08 – 2024-12-25 |  |
| Fretuoso | 27 | 12 | 4 | 11 | 1 | 22 | 2019-05 – 2025-06-04 |  |
| ChordBank | 26 | 5 | 5 | 16 | 0 | 26 | — |  |
| Fret Pro | 25 | 8 | 3 | 14 | 2 | 21 | 2022-12-31 – 2026-05-17 |  |
| Solo | 23 | 6 | 4 | 13 | 2 | 2 | 2021-01-03 – 2025-10-04 |  |
| JustinGuitar Note Trainer | 9 | 1 | 3 | 5 | 8 | 0 | 2019-04 – 2026-06-21 | small |
| Guitar Fretboard: Scales | 8 | 0 | 0 | 8 | 7 | 0 | 2024-05-04 – 2026-11-05 | small |
| Oolimo | 7 | 2 | 3 | 2 | 4 | 0 | 2021-05-14 – 2026-11-18 | small |
| Guitar Scales & Chords (Learn To Master) | 6 | 5 | 0 | 1 | 3 | 0 | 2012-11-18 – 2025-12 | small |
| Fretastic | 5 | 1 | 3 | 1 | 1 | 0 | 2020-03-05 – 2025-02-19 | small |
| Guitar Vista | 4 | 0 | 0 | 4 | 4 | 0 | 2026-08-07 – 2026-09-06 | small |
| Guitar Scales & Chords Power | 4 | 0 | 1 | 3 | 1 | 0 | 2021-05-03 – 2025-01-17 | small |
| Guitar Fretboard Addict | 4 | 2 | 2 | 0 | 0 | 0 | 2011-09-09 – 2022-09-05 | small |
| Guitar Scales & Patterns Lite | 3 | 0 | 0 | 3 | 2 | 0 | 2019-07-12 – 2026-10-10 | small |
| Guitar Scales: String Theory | 3 | 0 | 0 | 3 | 1 | 0 | 2024-03-31 – 2025-02-10 | small |
| FaChords fretboard game | 3 | 0 | 1 | 2 | 0 | 0 | 2019 – 2019 | small |
| Fretboard apps in general | 3 | 3 | 0 | 0 | 0 | 0 | 2019 – 2019 | small |
| Fretboard (Mankovsky) | 2 | 0 | 0 | 2 | 0 | 0 | 2020-12-04 – 2022-05-11 | small |
| Fretwiz | 1 | 0 | 0 | 1 | 0 | 0 | 2019 – 2019 | small |
| David Mead CAGED app | 1 | 0 | 0 | 1 | 0 | 0 | 2019 – 2019 | small |
| **Total** | 192 | 53 | 36 | 103 | 37 | 95 |  |  |

### 3.2 Per theme (a comment counts once per theme it carries)

| Theme | Name | Primary | Carried by | Complaint or mixed | Dated, last 24 months | Apps | Most comments from |
|---|---|---|---|---|---|---|---|
| T0 | Other (support, general praise) | 12 | 15 | 2 | 4 | 9 | ChordBank 4, Solo 3, Fret Pro 2 |
| T1 | Theory / content errors | 3 | 4 | 4 | 2 | 2 | Fretonomy 3, Guitar Scales & Chords (Learn To Master) 1 |
| T2 | Clutter and clarity | 21 | 24 | 13 | 6 | 12 | Fretonomy 6, ChordBank 3, Fretastic 3 |
| T3 | Color and accessibility | 4 | 4 | 2 | 0 | 4 | Fret Pro 1, Guitar Scales: String Theory 1, Solo 1 |
| T4 | Learning curve and onboarding | 20 | 21 | 4 | 5 | 12 | ChordBank 4, Fretonomy 3, Guitar Fretboard: Scales 3 |
| T5 | Customization (left-handed, fret range, tunings) | 17 | 26 | 11 | 6 | 11 | Fretonomy 5, Fretuoso 4, Oolimo 4 |
| T6 | Saving and recalling | 3 | 6 | 3 | 2 | 4 | Solo 3, Guitar Fretboard: Scales 1, ChordBank 1 |
| T7 | Audio / ear link | 11 | 15 | 9 | 2 | 6 | Solo 6, Fretuoso 3, Fretonomy 2 |
| T8 | Practice, quiz and progress | 37 | 41 | 11 | 8 | 10 | Fretuoso 10, Fret Pro 9, Fretonomy 8 |
| T9 | Transfer to playing | 16 | 16 | 6 | 7 | 7 | JustinGuitar Note Trainer 5, Solo 3, Fretboard apps in general 3 |
| T10 | Phone / tablet layout | 8 | 11 | 7 | 0 | 6 | ChordBank 4, Guitar Fretboard Addict 2, Fretuoso 2 |
| T11 | Offline / install / platform | 1 | 2 | 1 | 0 | 2 | Fretuoso 1, Solo 1 |
| T12 | Pricing, paywalls, ads | 22 | 30 | 19 | 2 | 7 | ChordBank 8, Fretuoso 7, Fretonomy 6 |
| T13 | Bugs (incl. mic detection) | 17 | 20 | 19 | 2 | 9 | Fret Pro 7, Fretonomy 3, Fretuoso 3 |

Read with Limit 6: T8 and T13 are large because drill apps dominate the rows. T6 (saving), T3 (color and accessibility) and T11 (offline, install) are small in the comments; their weight in §4 comes from this app's context of use, which is INFERENCE.

### 3.3 Patterns (three or more mentions, two or more apps)

| # | Pattern | Comments | Complaint or mixed | Praise | Dated, last 24 months | Apps | Sources | Apps named | Comment ids (Sheet) |
|---|---|---|---|---|---|---|---|---|---|
| U1 | Paying: subscriptions, paywalled basics and ads draw complaints; one-time prices draw praise | 24 | 17 | 7 | 2 | 6 | 10 | ChordBank, Fret Pro, Fretonomy, Fretuoso, Guitar Scales & Chords (Learn To Master), Guitar Scales & Chords Power | FN-2, FN-4, FN-14, FN-19, FP-2, FP-4, FP-19, PW-2, PW-4, LM-1, FU-3, FU-4, FU-5, FU-8, FU-10, FU-12, CB-4, CB-5, CB-7, CB-20, CB-24, SN-3, SN-5, SN-6 |
| U2 | Microphone note detection misjudges correct notes | 8 | 8 | 0 | 1 | 3 | 5 | Fret Pro, JustinGuitar Note Trainer, Solo | FP-1, FP-6, FP-7, FP-8, FP-12, SN-10, L-10, J-7 |
| U3 | Left-handed players: no mode, or a mode done by reordering strings; neck orientation (thin) | 5 | 4 | 1 | 0 | 3 | 3 | ChordBank, Fretonomy, Fretuoso | FN-6, FN-15, FU-5, FU-9, CB-7 |
| U4 | Other tunings asked for | 8 | 4 | 4 | 2 | 5 | 7 | ChordBank, Fret Pro, Guitar Scales & Chords Power, Oolimo, Solo | FP-2, FP-13, PW-1, CB-19, OO-4, OO-5, OO-7, L-4 |
| U5 | Fitting the neck to the screen: zoom, fret range, landscape, notes cut off | 11 | 8 | 3 | 0 | 6 | 8 | ChordBank, Fret Pro, Fretonomy, Fretuoso, Guitar Fretboard Addict, Solo | FN-12, FP-18, AD-1, FU-7, FU-8, FU-16, CB-2, CB-6, CB-9, SN-4, L-7 |
| U6 | No instructions, no starting point, or too advanced on day one (thin) | 4 | 3 | 1 | 1 | 3 | 4 | Guitar Fretboard Addict, Guitar Scales & Chords (Learn To Master), Solo | LM-2, AD-2, SO-4, SO-6 |
| U7 | Drill engine and progress: repeated notes, no control, missing statistics | 10 | 6 | 4 | 2 | 4 | 7 | Fret Pro, Fretonomy, Fretuoso, Solo | FN-1, FN-11, FN-16, FP-3, FP-5, FP-9, FP-11, FU-1, SO-2, SN-7 |
| U8 | Does it transfer to the guitar? | 16 | 6 | 10 | 7 | 7 | 10 | ChordBank, Fret Pro, Fretboard apps in general, Fretuoso, Guitar Fretboard: Scales, JustinGuitar Note Trainer, Solo | GF-6, FP-22, FU-17, SO-3, CB-3, CB-12, J-1, J-2, J-3, J-4, J-6, TF-8, TF-9, TF-10, TP-1, TD-1 |
| U9 | Sound: tap to hear, chords heard, sound not working | 9 | 7 | 2 | 2 | 6 | 6 | Fretonomy, Fretuoso, Guitar Fretboard: Scales, Guitar Scales & Chords (Learn To Master), Guitar Scales & Patterns Lite, Solo | FN-21, FN-23, GF-4, SP-1, LM-3, LM-4, FU-13, FU-14, SN-8 |
| U10 | Clutter and dated screens against praise for focused, uncluttered ones | 13 | 5 | 8 | 3 | 10 | 10 | ChordBank, Fret Pro, Fretastic, Fretboard (Mankovsky), Fretonomy, Fretuoso, Guitar Fretboard Addict, Guitar Scales & Chords (Learn To Master), Guitar Scales & Chords Power, Guitar Scales: String Theory | FN-10, FN-12, FB-1, FB-2, FP-24, PW-3, AD-2, AD-4, FU-6, ST-3, CB-17, R-2, TG-1 |
| U11 | Saving and recalling: own scales, chords, lists, the place left off | 6 | 3 | 3 | 2 | 4 | 5 | ChordBank, Guitar Fretboard: Scales, Oolimo, Solo | GF-1, SO-6, SO-8, CB-2, OO-6, L-5 |
| U12 | Wrong content: a wrong fret, tuning, scale or chord (thin) | 4 | 4 | 0 | 2 | 2 | 3 | Fretonomy, Guitar Scales & Chords (Learn To Master) | FN-3, FN-5, FN-17, R-2 |
| U13 | Color and low vision (thin) | 4 | 2 | 2 | 0 | 4 | 4 | Fret Pro, Fretastic, Guitar Scales: String Theory, Solo | FP-14, ST-2, SO-7, TG-2 |
| U14 | Crashes, purchases not restored, updates that remove something | 10 | 10 | 0 | 1 | 6 | 7 | ChordBank, Fretonomy, Fretuoso, Guitar Fretboard Addict, JustinGuitar Note Trainer, Oolimo | FN-19, AD-3, AD-4, FU-11, FU-13, FU-18, CB-11, OO-3, SN-2, J-7 |
| U15 | Label legibility: fret numbers, interval gaps, note order (thin) | 4 | 4 | 0 | 2 | 2 | 3 | Fretastic, Fretonomy | FN-3, FN-8, FN-9, TG-5 |
| U16 | Developer responsiveness, praised and missed | 9 | 5 | 4 | 2 | 5 | 5 | ChordBank, Guitar Fretboard: Scales, Guitar Scales & Chords Power, Oolimo, Solo | GF-3, PW-3, CB-11, CB-14, CB-21, OO-3, L-2, L-4, L-9 |

Selected wording, one per source: on paying, "should be a purchase" [A1]; on left-handed support, "True left hand mode please!" [A16]; on first use, "There are no instructions" [A13]; on low vision, "not particularly eye-friendly" (translated) [A19]; on saving, "option to save more chords" [A23]; on transfer, "perhaps not as effectively" [B4]; on apps in general, "they are a waste of time" [B5].

**Developer replies** (13 on the store pages read): Fretonomy's developer defends the subscription as funding for a solo developer (2025-11-08) and reports content fixes; Fret Pro's promises a second octave and more practice modes (2023-01-02); Learn To Master answered 2012–13 reviews in 2024 and pointed a 2024 beginner to an info button, a tutorial and a video (2025-02-02); Oolimo's shipped a fix within a day of a broken update (2022-11-07). Delivery of promised features is UNVERIFIED.

### 3.4 One-offs (complaint or mixed, in no pattern)

| Id | App | Point |
|---|---|---|
| FN-7 | Fretonomy | Clean look and player's-view neck praised; wants notes shown as staff positions |
| CB-18 | ChordBank | Good sound; a chord change resets to first position instead of staying in place |
| SN-1 | Fretuoso | Calls it super basic and points to another app (search snippet, not opened) |
| L-3 | Solo | Solid reviews, but no tab or chord sound; the price buys other things |
| L-6 | Solo | Wants audio received from other apps |
| TG-3 | Fretastic | Suggests highlighting the string and fret of a selected note |
| TG-4 | Fretastic | Root-relative intervals suit some players, not others; depends on training |
| TF-6 | FaChords fretboard game | Every note right, few inside the time limit |

---

## 4. Map to Fretboard Trainer v0.50

**Status.** Solved = the feature is in v0.50 (file or Help named) · gap = not in the build and not decided · out of scope = excluded by a recorded decision or by design · effort S / M / L = under half a round / one round / more than one round (INFERENCE).

| # | Pattern | Status | In the app (FACT from `round-g-layout`) | Fix | Effort |
|---|---|---|---|---|---|
| U1 | Paying | **open decision** | No price, no ads, no purchases in the build | Decide the model before a store listing. The data favors a one-time price or free, no ads, nothing essential behind a second payment (17 complaint or mixed against 7 praise, all 7 for one-time or fair prices) | — |
| U2 | Mic detection | **out of scope** | No microphone use; the tuner is a separate app (TC 26 Nov) | None. 8 complaints, 0 praise: the data supports keeping the mic out | — |
| U3 | Left-handed | **gap** | No setting (no match for "handed" or "mirror" in `apps/` or `core/`) | A Left-handed setting that mirrors the fret axis on every neck, card and ruler; strings keep their numbers; kept per browser like Theme. Reviewers ask for a true mirror, not reordered strings (FU-9) | M |
| U4 | Other tunings | **out of scope (decision 25 and 29 Nov)** | `tunings.js`: Standard only | None here. Say "standard tuning" in any listing; open tunings belong to the steel and dobro app. **Conflict flagged, §4.3** | — |
| U5 | Fit to the screen | **solved in design; unverified on devices** | Frets: Full neck, 0–15, 5- or 7-fret window (`guitar.js` `FRET_MENU`); Neck size XS–L (`NECK`) | Device pass (§6.3). The 7-fret window at M needs 396 px, more than a 390 px phone. Choose the first-run size from the viewport | S |
| U6 | First use | **partly solved** | Help rewritten short (v0.49, `help.jsx`); four Examples inside Help | Starter views outside Help on first run, riding on Saved views (§5) | S |
| U7 | Drills and progress | **out of scope today** | No quiz, no statistics | Decide with the name (§6.6): either the name stops promising a trainer, or a small self-test is planned later | L |
| U8 | Transfer to the guitar | **partly solved** | Runs with ‹ › step-through and a ringed note (`pathlist.jsx`), positions, In key ladder, Modes → Show in Scale, Copy link | Saved views as a practice list (§5); test task T2 measures transfer directly (§7); sound later (U9) | M |
| U9 | Sound | **gap; open since the audit (decision 15)** | No audio code (no `AudioContext` in the build) | Tap a marker to hear it; ‹ › plays the run. iOS rules in §6.4. **Conflict flagged, §4.3** | M |
| U10 | Clutter | **solved in direction** | Four tabs, tab bar, two-row bar in one order, sub-tabs on Chord (Round G) | Keep. The runs-list cut (54 → 17) is still open from Round G | S |
| U11 | Saving | **gap (planned: Saved paths)** | Copy link only; Theme and Neck size are the only stored settings | Saved views v1 (§5) | M |
| U12 | Wrong content | **solved by process** | Independent model checks each round; `build.mjs` fails on a bad CSV row | A feedback address at release so an error can be reported | S |
| U13 | Color and low vision | **partly solved** | High contrast theme; ink labels; root marked by a frame, not a color (`.froot`); ruler names each window; Dot colour: Neutral | A color-vision-safe CAGED option under More → Dot colour (§6.1). **Touches a recorded palette decision, §4.3** | S–M |
| U14 | Crashes, purchases, updates | **low exposure; one gap** | Web app, no purchases; links from v0.41 on still open (`url.js`) | The page loads React and Babel from a CDN and compiles JSX at launch (`index.html`): bundle and precompile; add a manifest and service worker | M |
| U15 | Label legibility | **solved** | Labels: Degrees / Notes / None, NNS on In key; key-signature spelling (`spelling.js`); open squares with muted labels; label never under 11 px | Check 11 px labels at XS on a phone in the device pass | S |
| U16 | Developer responsiveness | **planned at release** | No About or contact in the app | A support address and a dated change list | S |

**Totals.** Solved or solved in direction 4 (U5, U10, U12, U15; U5 still needs devices) · partly solved 3 (U6, U8, U13) · gap 4 (U3, U9, U11, U14) · out of scope 3 (U2, U4, U7) · open decision or planned 2 (U1, U16).

### 4.1 Impact rank

Rule: who it reaches × where × how often, for the stated audience (private and school students on phones and tablets, projection in lessons, TC's own practice); ties go to the pattern with more independent sources. The rank is INFERENCE; U3, U13 and U14 rank above their comment counts because of that audience.

| Rank | Item | Why this rank | Effort |
|---|---|---|---|
| 1 | Device pass and phone fit (U5, U15) | Every phone user, every session; 11 mentions, 6 apps; no real device or WebKit run yet | S |
| 2 | Left-handed neck (U3) | Roughly one student in ten (UNVERIFIED figure) cannot read the neck as drawn; 12 of 19 competitors list the mode | M |
| 3 | No CDN at launch; installable, works offline (U14, T11) | School networks and offline lessons; also a precondition for any store wrapper (§6.5) | M |
| 4 | Saved views (U11, with U6 and U8) | Planned by TC; answers saving, first use and practice lists together | M |
| 5 | Color-vision-safe CAGED option (U13) | About one boy in twelve (UNVERIFIED figure); the interlock view is color-only | S–M |
| 6 | Feedback address and change list (U12, U16) | Cheap; closes two patterns | S |
| 7 | Sound (U9) | 9 mentions, 6 apps; 16 of 19 competitors; not needed for a reference tool to be correct | M |
| 8 | Self-test (U7) | The category's largest theme, but a different product; decide with the name | L |

### 4.2 Before a stable version

1. Device pass on an iPhone, an iPad, an Android phone and a projector; fix what it finds; first-run size from the viewport (rank 1).
2. Left-handed neck (rank 2).
3. Bundle React, precompile JSX, manifest and service worker (rank 3; the JSX precompile is already on the "what comes next" list from Round G).
4. Saved views v1 with starter views (rank 4; §5).
5. Color-vision-safe CAGED option, after a mock-up (rank 5).
6. Feedback address, dated change list, one-paragraph privacy statement (rank 6; §6.7).
7. Decisions, no build: name (§6.6), price model (U1), sound now or later (U9).
8. The hands-on test (§7) once 1–4 are in a Deploy Preview.

After stable: sound, a self-test if wanted, 9th / 11th / 13th chords and the notation-display audit already on the plan.

### 4.3 Findings that meet a recorded decision (flagged; nothing is overridden)

| Finding | Recorded decision | Note |
|---|---|---|
| U4: other tunings asked for (8 mentions, 5 apps, 7 sources; chord finders most) | Standard tuning only (25 Nov; restated 29 Nov as bloat) | The decision stands. The demand is real for chord finders; the steel and dobro app is where it goes. A listing should state the tuning |
| U9: sound | Audit decision 15 (whether to add audio) never closed | Not a reversal; a decision still owed |
| U13: color-vision-safe CAGED set | Calmer CAGED set (decision 7 = b); CAGED colors used directly on controls | Proposed as an added Dot colour option; the default palette does not change |
| TG-2: marker shapes per scale degree | Rounded squares with the root as an inner frame; color by chord tone stays out (25 Nov) | Not proposed. The FretBoard app markets shapes by degree; this app's marker is its own |
| U6: starter views outside Help | Examples live in Help (decision 13 = a) | Would move or duplicate the four Examples; needs TC's call |
| U7 and §6.6: the name | "Fretboard Trainer" in use since v0.20; repo named Fretboard-Visualization-Tool | A naming round is suggested, as ChordCharts ran |
| §5: reopening the last view on a bare address | The address is the state; a bare address opens the default | New behavior; optional |

---

## 5. Saved paths (planned feature; not built this round)

### 5.1 How competitors let users save and recall (FACT from listing text; no app installed)

| App | What can be saved | Recall and sharing | Src |
|---|---|---|---|
| Guitar Fretboard: Scales | Own scales, chords, patterns, tunings, palettes, neck styles; favorite keys and scales | Views shared as image snapshots | A3 |
| Guitar Vista | Zones, layers and whole visual setups | Export, one-tap import; pitched at friends and students | A6 |
| ChordBank | Chord collections; chords from the reverse finder can be added | In-app collections | A20 |
| Oolimo | Chords, with a cap of nine per a reviewer (UNVERIFIED) | Not described | A23 |
| Reverse Chord Finder Pro | Favorites, paid tier only | Not described | C2 |
| Fretonomy | Chord shapes, tunings, song drafts with tab, lyrics, audio | Not described | A1 |
| Solo | Last place in each trainer; custom progressions (paid add-on) with backup | Backup file | A18 |
| CAGEDify | Exercises a tutor designs | Shared with students | C5 |
| smartChord | Backup and restore of app data | File (3P, UNVERIFIED) | C1 |
| Guitarist's Reference | Favorites for chords, scales, arpeggios | In-app list | C1 |

No listing read claims sync across devices for saved items (INFERENCE: sync is rare here; Fretbrrd's "cross-platform" is unexplained).

### 5.2 What users say (U11: 6 mentions, 4 apps; thin)

- Saving own scales and chords is praised where it exists (GF-1).
- A cap on saved items is felt (OO-6).
- Saving from where one stands, without a detour, is asked for (CB-2).
- Resuming where one left off was asked for and later built (SO-6; A18 lists it now).
- Own progressions and lists are asked for (SO-8, L-5).
- Related: U8 (transfer) and U6 (no starting point) are what a practice list serves.

Small sample; treat as direction, not proof.

### 5.3 Recommended scope (INFERENCE; fits the app's existing parts)

**The unit is a saved view, not a saved path.** The address already holds the tab, key, filters, sort, the chosen run (`pid`) or voicing, the Identify shape and its name (`url.js`). A saved view is that query string plus a name, an optional note and a date. Nothing new has to be modeled, and a view saved today reopens after an update for the same reason old links do.

| Part | v1 (one round) | Later |
|---|---|---|
| Save | ☆ on the line under the neck (the line that names the chosen row), on every tab that has one; saves what is on the neck | — |
| Name | Filled in from the summary line ("C Major / Ionian · Position 4 E · strings 2–4"); editable | A note per view |
| Recall | A **Saved** button in the head beside Copy link opens a sheet (the Help pattern): the list, newest first; tap opens the view on its tab; rename, delete, reorder | Lists (per student, per lesson, per song) |
| Storage | This browser only (`localStorage`, key beside `ft:theme`); a cap far above use (say 500) with a plain message, never a paid cap | — |
| Move between devices | Export all to a file, import from a file; import adds, never overwrites or duplicates (the ChordCharts import rule) | One link that carries a whole list, for teacher to student |
| First run | The four Help Examples appear as starter views, removable (answers U6) | — |
| Not in scope | Accounts, sync, sharing to a server, progress tracking | — |

**Where it sits without bloat.** One button in the head and one ☆ under the neck. Not a fifth tab: tabs are kinds of content, and saved views cross all four. No star on each list row: a row is saved by choosing it, then ☆. The Saved sheet reuses the list styling of the runs list (same header order: title · count).

**Privacy.** Views hold musical settings only; no names are required. The export file contains no personal data unless the user types some into a name or note (§6.7).

**Risks.** `localStorage` is cleared when a student clears site data or uses a shared school tablet in a private window: say so in Help and make Export easy to find. A wrapped store app has its own storage, so views saved on the website do not appear in the app (file import covers it).

**Effort.** M: one round for store, sheet, ☆, export / import and tests; lists and the list link after the hands-on test says they are wanted.

---

## 6. Blind-spot pass

### 6.1 Color vision: the CAGED palette and the root marker (computed; `cvd_sim.py`)

Method: the three CAGED palettes from `core/design.css` run through the Machado, Oliveira and Fernandes (2009) dichromacy matrices in linear RGB; pair distance as ΔE2000. A ΔE under about 10 is taken as hard to tell apart at marker size: that threshold is a judgment (INFERENCE), and no color-blind person has looked at the app. Windows adjoin on the neck in the order C · A · G · E · D · C, so those five pairs are the ones that carry the interlock.

| Theme | Vision | C–A | A–G | G–E | E–D | D–C | Lowest of any pair |
|---|---|---|---|---|---|---|---|
| Dark | typical | 21.6 | 22.4 | 56.5 | 40.0 | 55.1 | 21.6 |
| Dark | deuteranopia | **9.3** | **7.0** | 52.4 | 37.2 | **7.8** | 7.0 |
| Dark | protanopia | 14.7 | 11.0 | 51.1 | 39.6 | 16.0 | 8.7 (A–D) |
| Light | deuteranopia | **8.8** | **3.7** | 55.6 | 41.7 | **3.5** | 3.5 |
| Light | protanopia | 14.6 | **7.9** | 54.2 | 44.4 | 12.4 | 7.1 (A–D) |
| High contrast | deuteranopia | 12.0 | **7.6** | 65.3 | 51.1 | **5.2** | 5.2 |
| High contrast | protanopia | 19.8 | 12.6 | 61.4 | 53.6 | 20.3 | 5.8 (A–D) |

Findings (FACT from the computation; reading it is INFERENCE):
- **Deuteranopia:** red, orange, yellow and green fall into one yellow-olive family. Three of five adjacent boundaries are under ΔE 10 in Dark, with Light worse. Only the E window (blue) stays apart. The All view, split markers, voicing colors and the In key ladder lose most of their meaning.
- **Protanopia:** better; one adjacent pair under 10 in Light, none in Dark.
- **What does not depend on color and holds:** the root (a 2 px ink frame inside the marker, `.froot`); the ruler under the fret numbers, which names each window by number and letter; the hatch on nut substitutes; a single chosen position (the rest dims).
- **Label contrast on the C marker under protanopia** drops to 4.4 : 1 (Dark), 3.8 (Light), 3.9 (High contrast); the other four stay at 5.0 or above. Typical vision: 4.8–12.1 in all three themes.
- **Light theme:** marker fill against the board is 2.0–2.9 : 1; markers rely on their edge (`--dot-edge`). Composite contrast not measured.
- **A candidate exists.** A set stepped in lightness as well as hue, kept in the same red-to-green order, raised the worst adjacent ΔE under deuteranopia from 7.0 to 12.7 and under protanopia from 11.0 to 15.8 (typical vision 23.3). It is a feasibility check, not a design: label contrast and theme variants are untested.

Recommendation: a third Dot colour choice, "CAGED, color-vision safe", after a mock-up with contrast figures; default unchanged (§4.3). Put one red-green color-blind player in the hands-on test if one can be found.

### 6.2 Left-handed players

FACT: no left-handed setting in v0.50. 12 of 19 mapped competitors list one. Reviewers reject a mode that only reorders strings and ask for a mirrored neck (FU-9), and one objects to a neck drawn nut-right for right-handers (FN-6): the default orientation here (nut left, low E at the bottom) is the common one. String numbers (Round G) survive mirroring unchanged; "Frets (low E to high e)" columns and fret-window ‹ › arrows need a pass. Rank 2 in §4.1.

### 6.3 Phone portrait, landscape, projection (computed from `guitar.js`; not measured on a device)

Minimum neck width in px (label column plus fret columns):

| Neck size | Full neck 0–21 | 0–15 | 7-fret window | 5-fret window |
|---|---|---|---|---|
| XS | 761 | 604 | 286 | 216 |
| S | 897 | 711 | 337 | 254 |
| M (default) | 1,056 | 837 | 396 | 299 |
| L | 1,215 | 963 | 455 | 344 |

- **Portrait phone (about 390 px):** only the windows fit. The 7-fret window at M (396 px) overflows before page padding; at S it fits. Full neck scrolls sideways at every size.
- **First run on a phone** opens Full neck at M (the defaults in `url.js` and `guitar.js`): a neck 2.7 screens wide (INFERENCE from the widths). Reviewers of other apps complain of exactly this: notes cut off in portrait, zoom that should follow the fret range (CB-6, FN-12).
- **Landscape phone (about 844 × 390):** Full neck fits at XS in width; whether head, tab bar, two-row bar and a six-string neck fit in 390 px of height is not established. Three apps drew requests for landscape (FP-18, FU-8, AD-1).
- **Tablet (834 px):** 0–15 fits at M; Full neck at XS.
- **Projection:** High contrast and Light exist; L exists. Not tried on a projector, where low-contrast pairs wash out. Use High contrast in the test.
- Rounds A–G were checked in headless Chrome at 390 / 834 / 1,280 only; "real devices, WebKit" is listed as not covered in every round record.

Recommendation: choose the first-run Frets and Neck size from the viewport (portrait phone: 7-fret window at S); run the device pass before anything else.

### 6.4 iOS web audio (model knowledge; UNVERIFIED this session)

Relevant only if U9 is built. Sound in a web page must start from a tap; Safari's Web Audio follows the ring / silent switch on iPhone, so a muted phone plays nothing and users report "no sound" (the complaint FU-14 and FN-23 make of native apps); audio stops when the page is hidden or the screen locks. Design consequences: start the audio context on the first marker tap, keep sounds short, show one line when no sound can be confirmed ("Check the silent switch"), never request the microphone. Confirm against WebKit's documentation before building.

### 6.5 Apple guideline 4.2 for a web wrapper (model knowledge; UNVERIFIED this session, Limit 11)

Guideline 4.2 (Minimum Functionality) is the one under which apps that are a website in a frame are rejected; 4.3 covers duplicates in saturated categories. What usually separates an accepted wrapper from a rejected one: it works offline, uses device features a site does not (share sheet, files, storage that persists), has a real iPad layout, and shows no browser chrome or dead links. Against that list today:
- **Blocks a wrapper:** the page needs cdnjs at launch and compiles JSX in the browser (FACT, `index.html`); offline it is blank. Same fix as §4.2 item 3.
- **Helps:** Copy link already uses the share sheet on touch devices (`main.jsx`); Saved views with file export / import add on-device value; three width checks exist.
- **Saturation:** six listings with a 2026 copyright surfaced in one search (FACT, §2.4). The listing has to say what is different in its first line.
ChordCharts' `Distribution_Marketing.md` and its planned wrapper round cover the same ground; reuse rather than redo.

### 6.6 Store name and keywords

FACT (search results, pages not opened): an app named exactly **Fretboard Trainer** is on the App Store (id1486193335, a mic-based note game); also "Fretboard Trainer – FretGenius", "FredsBoard: Fretboard Trainer", "Fret Rush: Fretboard Trainer" and "Rosewood: Fretboard Trainer" (Google Play), and a 2016 web trainer at fretboardtrainer.com (live status UNVERIFIED). Every one is a note-naming quiz.

INFERENCE: the name collides twice. It is taken (the App Store does not allow two apps the same name — model knowledge, UNVERIFIED), and in this category "trainer" means drills, which this app does not have (U7). A buyer searching the term expects a quiz and a reviewer may mark the app down for lacking one. Options: a) a coined name with a descriptive subtitle ("Scales, chords and CAGED positions"); b) a brand prefix on the current name; c) a "visualizer" or "atlas" name, nearer what the app is. Recommended: a, decided in a short naming round with a clearance check as ChordCharts ran (`Name_Clearance.md`). Keywords should describe the app's own features and not name competitors.

### 6.7 Student privacy for school use (FACT about the build; law from model knowledge, UNVERIFIED; not legal advice)

- **The build today:** no account, no analytics, no ads; stores Theme and Neck size in `localStorage`; makes three requests to cdnjs at launch, so that CDN sees each device's address and browser (INFERENCE from how CDNs work).
- **Competitors:** Fretuoso, Learn To Master and Fretonomy declare identifiers used for tracking or advertising data on their store labels (FACT, A15, A13, A1); a reviewer objected to a consent screen with no single decline (FU-3). Five App Store listings and two Google Play listings declare no data collected.
- **For schools** (children under 13 and student-record rules in the US): the safest position is the current one, kept: no accounts, no analytics, no third-party requests at run time (bundle React), saved views on the device only, and a one-paragraph privacy statement a school can file. A store listing can then declare "no data collected". Do not choose a kids' category unless intended; it brings stricter rules.
- **The hands-on test** with school students needs the school's or a parent's agreement and no recordings of minors (§7).

### 6.8 Conventions competitors share, and what keeps this app from reading as generic (text only; no screenshot viewed)

Shared conventions named in listings (FACT): a horizontal neck, nut left, with a vertical option in some; the root in a contrasting color; a notes / intervals switch; five colors for CAGED; pinch to zoom; wood textures, neck "skins" and selectable inlays; a dark theme; positions stepped with arrows.

This app's own, to keep in front (INFERENCE): the sortable list of every run and voicing under one neck; rounded-square markers with the root as an inner frame; split two-color markers that show how windows interlock; the window ruler; Nashville-number labels and the modal chart; Copy link; four themes without wood textures. Whether the screens read as distinct from the set is UNVERIFIED until someone looks at five store pages side by side (a ten-minute check for TC, as S5 proposed for ChordCharts).

---

## 7. Hands-on test (5–8 users)

**Setup.** Seven users, one at a time, 25 minutes, own device, own guitar in hand, the Deploy Preview that holds §4.2 items 1–4 (or v0.50 if run sooner). Think aloud; the tester says nothing but the task. Notes only; no recording of minors. School students: with the teacher present and the school's or a parent's agreement.

| # | Persona | Device | Why included |
|---|---|---|---|
| 1 | School student, 10–13, first year | School tablet | First-use clarity; privacy setting |
| 2 | School student, 13–17, knows open chords and one pentatonic box | Own phone, portrait | Phone fit |
| 3 | Private adult student, beginner to intermediate | Phone | Learning curve; transfer |
| 4 | Private student learning CAGED and modes | Tablet or laptop | Depth; Modes tab |
| 5 | Left-handed student | Any | §6.2 |
| 6 | Working player (sideman) | Phone, then laptop | Speed as a reference; Identify |
| 7 | A second teacher | Laptop on a projector | Projection; lesson use |
| (8) | A red-green color-blind player, if one can be found | Any | §6.1 |

**Tasks** (read aloud, in this order; stop a task at 3 minutes).

| # | Task | Tests | Success |
|---|---|---|---|
| T1 | "Show the A minor pentatonic around the 5th fret." No hints | First use, Scale tab, Positions | On the neck within 60 s without Help |
| T2 | "Find a one-octave C major run on strings 2, 3 and 4. Step through it, then play it on your guitar." | Runs list, Strings filter, ‹ ›, transfer (U8) | Run found within 90 s; played correctly from the screen |
| T3 | "Find a G7 with its root on string 5. Then show where that chord's notes are over the whole neck." | Chord → Voicing list → All positions | Both views reached; can say which marker is the root |
| T4 | "Play any chord you know. Put it on the Identify tab and read its name." Then x32010 if they chose that | Identify, slash names | Shape entered correctly; name matches |
| T5 | "Send this view to yourself and open it again." Then ask: "Where would you look tomorrow for the three things you worked on today?" | Copy link; where Saved belongs (§5) | Link reopens the same view; the answer is recorded verbatim |
| T6 (personas 4, 6, 7) | "D Dorian: which major key is it from? Open it on the neck." | Modes tab → Show in Scale | Parent key named; scale shown |

**Measures per task:** done unaided / done with one hint / not done; time; wrong taps; whether the neck was scrolled sideways; orientation of the device; the user's own words for the controls; ease on a 1–7 scale.

**Pass bar.** Five of seven users complete four of T1–T5 unaided. Any task failed by three or more users is fixed before the stable version. Any content error a user finds is fixed regardless.

**Feedback form** (after the tasks; one page).
1. What would you use this for? (free text)
2. Easiest thing to do; hardest thing to do. (two lines)
3. "I could find what I was looking for." 1–7
4. "The neck was easy to read on my screen." 1–7
5. "I could play what the screen showed." 1–7
6. Was anything on the screen that you did not need? (free text)
7. Was anything missing? Prompt only if blank: sound, left-handed neck, saving, other tunings, a quiz.
8. Would you open it again this week? Yes / maybe / no, and why.
9. Device, screen held upright or sideways, left- or right-handed, any difficulty telling the colors apart.
10. Teachers only: would you put it on the classroom screen? What would stop you?

**Small sample.** Seven users find the large problems, not rates; report counts, not percentages.

---

## 8. Open owner decisions (one line each; "all recommended" works)

1. **Reddit pass** (Limit 1): a) a short follow-up with Chrome open and the extension signed in · b) skip. **a.**
2. **The "never copy another app" rule** applies to this app as to ChordCharts: confirm.
3. **Docs layout.** The repo had no `docs/` folder, HANDOFF or changelog; this round created `docs/HANDOFF.md`, `docs/CHANGELOG.md` and `docs/BACKLOG.md` (the Project's round records stay the detailed history): a) keep · b) remove and keep records in the Project only. **a.**
4. **Before-stable list** (§4.2 items 1–6): accept, reorder or cut.
5. **Left-handed neck:** a) before stable · b) later. **a.**
6. **Color-vision-safe CAGED option:** a) mock-up round, then build as an added Dot colour choice · b) rely on Neutral and High contrast. **a.**
7. **Saved views scope** (§5.3): a) v1 as described · b) with lists from the start · c) different. **a.** Sub-question: reopen the last view on a bare address, yes or no (recommended: no for v1).
8. **Starter views** from the four Help Examples: a) show in Saved on first run and keep in Help · b) move out of Help · c) leave as is. **a.**
9. **Sound** (closes audit decision 15): a) after stable · b) before stable · c) never. **a.**
10. **Name:** a) naming and clearance round before any listing · b) keep "Fretboard Trainer". **a.**
11. **Price model** (when store work starts): one-time, free, or other. No recommendation beyond "not a subscription, no ads" (§4, U1).
12. **Self-test** (U7): a) not planned; the name stops promising it · b) plan a small one after stable. **a.**
13. **Hands-on test** (§7): who the seven are, and whether to run it on v0.50 now or after §4.2 items 1–4.
14. **Screenshot check** (§6.8): TC looks at five store pages, or sends screenshots, or skip.

---

## 9. Sources (opened 29 Nov 2026 unless the status says otherwise)

| ID | Type | What | URL | Status |
|---|---|---|---|---|
| A1 | store | Fretonomy, App Store US | https://apps.apple.com/us/app/fret-trainer-learn-fretboard/id1279576225 | opened |
| A2 | mirror (3P) | Fretonomy, justuseapp reviews (20, undated) | https://justuseapp.com/en/app/1279576225/fretonomy-learn-fretboard/reviews | opened |
| A3 | store | Guitar Fretboard: Scales, App Store US | https://apps.apple.com/us/app/id1623791852 | opened |
| A4 | store | Guitar Fretboard: Scales, Google Play | https://play.google.com/store/apps/details?id=com.slaverygames.guitarfretboard&hl=en_US | opened |
| A5 | store | Fretboard (Mankovsky), App Store | https://apps.apple.com/app/id1364693514 | opened |
| A6 | store | Guitar Vista, App Store US | https://apps.apple.com/us/app/-/id6468891145 | opened |
| A7 | store | FretBoard: Chords & Scales, App Store US | https://apps.apple.com/us/app/-/id6465688825 | opened (no reviews shown) |
| A8 | store | Guitar Fretboard Note Trainer (JustinGuitar), App Store US | https://apps.apple.com/us/app/id559758702 | opened (no reviews shown) |
| A9 | store | Guitar Scales & Patterns Lite, Google Play | https://play.google.com/store/apps/details?id=com.taurajo.guitarscales&hl=en_US | opened |
| A10 | store | Fret Pro, App Store US | https://apps.apple.com/us/app/fret-pro-guitar-notes-trainer/id1519679458 | opened |
| A11 | mirror (3P) | Fret Pro, justuseapp reviews (20, undated) | https://justuseapp.com/en/app/1519679458/fret-pro-guitar-notes-trainer/reviews | opened |
| A12 | store | Guitar Scales & Chords Power, App Store US | https://apps.apple.com/us/app/id647000751 | opened |
| A13 | store | Guitar Scales & Chords (Learn To Master), App Store US | https://apps.apple.com/us/app/-/id531188385 | opened |
| A14 | store | Guitar Fretboard Addict, App Store | https://apps.apple.com/app/id406919259 | opened |
| A15 | store | Fretuoso, App Store GB | https://apps.apple.com/gb/app/fretuoso/id443265532 | opened |
| A16 | mirror (3P) | Fretuoso, justuseapp reviews (20, undated) | https://justuseapp.com/en/app/443265532/fretuoso/reviews | opened |
| A17 | store | Guitar Scales: String Theory, App Store US | https://apps.apple.com/us/app/guitar-fretboard-string-theory/id1591787859 | opened |
| A18 | store | Solo, App Store US | https://apps.apple.com/us/app/-/id1537057699 | opened |
| A19 | store | Solo, App Store DE | https://apps.apple.com/de/app/id1537057699 | opened |
| A20 | store | ChordBank, App Store US | https://apps.apple.com/us/app/chordbank-guitar-chords/id397602509 | opened |
| A21 | mirror (3P) | ChordBank, justuseapp reviews (22, undated) | https://justuseapp.com/en/app/397602509/chordbank-guitar-chords/reviews | opened |
| A22 | store | Oolimo, App Store CA | https://apps.apple.com/ca/app/id1463331841 | opened |
| A23 | store | Oolimo, Google Play | https://play.google.com/store/apps/details?id=com.oolimo.app | opened |
| A24 | snippet | Search-result snippets of store pages and 3P mirrors (Fretuoso US, Fretonomy US, ChordBank, Solo ES, Fret Pro US, appshunter.io) | https://apps.apple.com/us/app/fretuoso/id443265532 · https://appshunter.io/ios/app/1279576225/reviews/5 · https://apps.apple.com/es/app/id1537057699 · https://apps.apple.com/app/id397602509 | snippet only — UNVERIFIED |
| B1 | forum | Loopy Pro forum, Solo thread (Mar–Apr 2021; older) | https://forum.loopypro.com/discussion/44402/solo-fretboard-visualizatio%E2%80%AAn | opened |
| B2 | forum | Rig-Talk, "What guitar apps do you use?" (≈ Dec 2025 by page age; post dates not shown) | https://www.rig-talk.com/forum/threads/what-guitar-apps-do-you-use.336216/ | opened |
| B3 | forum | Cracking the Code forum, Fretastic launch thread (2020; one 2025 post) | https://forum.troygrady.com/t/we-made-a-free-guitar-fretboard-visualization-web-app/29132 | opened |
| B4 | forum | JustinGuitar Community, "5 minute fretboard trainer" (21 Jun 2026 per search result) | https://community.justinguitar.com/t/5-minute-fretboard-trainer/414569 | opened |
| B5 | forum | theFretBoard, "Fretboard trainer app?" (Apr–May 2019; older) | https://www.thefretboard.co.uk/discussion/154562/fretboard-trainer-app | opened |
| B6 | snippet | The Gear Page, "Recommend app for learning fretboard?" (≈ Feb 2021) | https://www.thegearpage.net/board/index.php?threads/recommend-app-for-learning-fretboard.1929802/ | fetch failed (client error) twice; snippet only — UNVERIFIED |
| B7 | snippet | TDPRI, "Best guitar book to learn the fretboard?" (≈ Jan 2025) | https://www.tdpri.com/threads/best-guitar-book-to-learn-the-fretboard.1167706/ | fetch failed (client error); snippet only — UNVERIFIED |
| C1 | 3P | smartChord: apkmirror, appfollow, appgoblin, bluestacks listings; Chrome Web Store (Guitarist's Reference) | https://www.apkmirror.com/apk/s-mart-music-lab/smart-chords-40-guitar-tools · https://apps.appfollow.io/android/smart-chords-40-guitar-tools/de.smartchord.droid?country=ua · https://chrome.google.com/webstore/detail/cddaabhppoebkmalboinjhgofbhdbcgk | snippets only — UNVERIFIED |
| C2 | snippet | Reverse Chord Finder Pro, App Store | https://apps.apple.com/app/id379856345 | snippet only |
| C3 | snippet | AlternativeTo listings for Fretastic and FretMap | https://alternativeto.net/software/fretastic | snippet only |
| C4 | snippet | App Store listings of 2026 entrants (Guitar Visualizer, Scale Wizard, Fretionary, Fretbrrd, Fretboard Gym, FretWizard, Fretboard: Origin) | https://apps.apple.com/app/id6761738300 · https://apps.apple.com/app/id6757982747 · https://apps.apple.com/us/app/fretionary/id6761344883 · https://apps.apple.com/app/id6746062298 · https://apps.apple.com/app/id6760045617 · https://apps.apple.com/us/app/fretwizard/id6760912297 · https://apps.apple.com/app/id6764200037 | snippets only |
| C5 | snippet | CAGEDify; CAGED Unchained, App Store | https://apps.apple.com/md/app/cagedify/id6739692469 · https://apps.apple.com/py/app/caged-unchained/id1666175266 | snippets only |
| C6 | snippet | Learn Guitar Scale; Guitar Scales Power, App Store | https://apps.apple.com/us/app/id1515880441 · https://apps.apple.com/us/app/guitar-scales-power/id589291541 | snippets only |
| C7 | snippet | Fretboards (App Store); Frets (Google Play) | https://apps.apple.com/us/app/fretboards/id1601293040 · https://play.google.com/store/apps/details?id=de.ridjam.frets | snippets only |
| C8 | snippet | FretMap, muted.io, Guitar Dashboard | https://ko-fi.com/fretmap · https://muted.io/guitar-scales · https://github.com/mikehadlow/gtr-cof | snippets only |
| C9 | snippet | Store-name collisions: Fretboard Trainer; Fretboard Trainer – FretGenius; FredsBoard: Fretboard Trainer; Fret Rush: Fretboard Trainer; Rosewood: Fretboard Trainer; fretboardtrainer.com (TDPRI 2016) | https://apps.apple.com/app/id1486193335 · https://apps.apple.com/us/app/fretboard-trainer-fretgenius/id6745743460 · https://apps.apple.com/us/app/-/id6757344687 · https://play.google.com/store/apps/details?id=app.fretrush · https://play.google.com/store/apps/details?id=org.fretmaster · https://www.tdpri.com/threads/free-online-fretboard-note-trainer-app.674302/ | snippets only |
| X1 | blocked | Reddit (old.reddit.com r/guitarlessons search) | https://old.reddit.com/r/guitarlessons/search?q=fretboard+app&restrict_sr=on&sort=new | SITE_BLOCKED for the fetch tool; Claude in Chrome not connected (mobile session) — open |
| X2 | blocked | Apple iTunes Search API | https://itunes.apple.com/search?term=guitar+fretboard&entity=software | robots-disallowed |
| X3 | wrong page | Google Play pages built from package ids (smartChord, Fretonomy) returned another app's page; discarded | — | discarded |
| X4 | not answered | Apple App Store Review Guidelines (approval request unanswered) | https://developer.apple.com/app-store/review/guidelines/ | not opened; §6 guideline statements are from model knowledge — UNVERIFIED this session |
| X5 | empty / failed | justuseapp pages for Solo and Guitar Fretboard: Scales (0 reviews); JustinGuitar Note Trainer mirror (client error) | — | no data |
| X6 | none | YouTube comments: no watch URL surfaced in search; none read | — | no data |

Repo files read (branch `round-g-layout`, v0.50): `README.md`, `apps/fretboard/help.jsx`, `guitar.js`, `caged.js`, `url.js`, `main.jsx`, `index.html`, `core/theme.js`, `core/design.css`, `core/marker.js`. Project records read: Round G (29 Nov); earlier rounds through project search. ChordCharts: `docs/reviews/final/S5_competitors_design.md`, `S6_user_voice.md`, `docs/CHANGELOG.md` (method and format only).

## 10. Checks this session

- **Counts.** 192 rows; every theme and pattern count computed by script (`coded_comments.csv`) and by `COUNTIF` / `COUNTIFS` formulas in the Sheet; the Sheet's values were read back and match for all 14 themes, all 16 patterns, the lead split (53 / 36 / 103) and the source split (61 / 82 / 37 / 12).
- **Quotes.** One per source at most (script assertion); eight words at most.
- **Ids.** Unique (script assertion).
- **Color simulation and neck widths.** `cvd_sim.py`; figures in §6.1 and §6.3 are its output.
- **Docs only.** `git diff --stat main` lists files under `docs/` and one added line in `README.md`; `npm run build` still builds the app unchanged.
- **Not checked:** letter-for-letter quote accuracy; anything on Reddit or YouTube; competitor screens; Apple, WebKit or legal sources (Limit 11); the app on a real device.
