# Legibility at real viewing distances — Fretboard Trainer v0.57

## Method and limits

- Visual angle of the capital/digit height: 2·atan(h / 2D). h = font px × mm per CSS px × cap ratio. **Measured cap ratio 0.7344** (canvas `measureText("H").actualBoundingBoxAscent` at 1000 px on the font Chrome resolves here, Inter; digits 0/3 0.75; Chrome quantizes to 1/64 em). **Nominal 0.71** (SF / Roboto / Segoe UI) is also given in the JSON; the tables below use the measured 0.734 — nominal values are 3 % lower.
- Font px are computed sizes from the collections (minimum per role over the 15 views). Phone uses the phone-portrait data, iPad ipad-portrait, laptop laptop, projector projector. Neck labels per neck size from runs with `ft:neck` set (marker label 10/11/11/11/12 px at XS/S/M/L/XL; string labels, fret numbers and ruler labels are 12.5 px at every size).
- Pixel pitch is assumed (as given): phone 0.1657 mm (iPhone 460 ppi @3x), iPad 0.1924 mm, laptop 0.2155 mm (13.3-in 1366×768), 100-in projection 1.153 mm, 75-in display 0.865 mm per CSS px at 100 % zoom. Headless Chrome on Linux; real devices render SF/Roboto/Segoe with slightly different cap heights.
- Grades: **pass ≥ 20 arcmin** (preferred 20–22), **marginal 16–20**, **fail < 16** (minimum). AVIXA BDM ≈ 17.2 arcmin sits inside "marginal".

## Criteria sources

- **ANSI/HFES 100-2007 — VERIFIED**: https://cdn.shopify.com/s/files/1/1358/2307/files/ANSI_HFES_100-2007_27E2.pdf (copy of the standard; §5.2.4.2: characters should "subtend at least 16 arc minutes", "increased to at least 20 to 22 arc minutes for readability")
- **ISO 9241-303 — NOT VERIFIED directly**: The 16 min / 20–22 preferred wording was found only attributed to its predecessor ISO 9241-3 (https://uxmatters.com/mt/archives/2009/01/text-treatment-and-the-user-interface.php). The ISO 9241-303 text itself is paywalled (preview https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9241-303-2011.pdf not checked for the clause).
- **AVIXA DISCAS BDM — VERIFIED (factor and table), formula derived**: https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size ("The Acuity Factor for Basic Decision Making is 200"; %Element Height = element height / screen height; table: viewing ratio 0.80–1.00 needs ≥ 0.50 %, i.e. farthest viewer ≤ element height × 200 → 1/200 rad = 17.2 arcmin). Calculator: https://www.avixa.org/standards/discas-calculators/discas/bdm
- **Also noted**: FAA HFDS ch. 5 (https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf) cites ANSI/HFS 100-1988 for "preferred … 20-22 arc minutes". The BSR/HFES 100-2026 draft (https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf, §4.9.1) moves to x-height: "minimal x height in body text should be 16 arc minutes", "comfortable … minimally 22" — stricter than cap height.

## Role × setup (arcmin, measured cap ratio)

| role | px (phone/iPad/laptop/proj) | Phone 30 cm | Phone 40 cm | iPad 40 cm | iPad 50 cm | Laptop 50 cm | Laptop 65 cm | 100-in 3 m | 100-in 5 m | 100-in 7 m | 75-in 3 m | 75-in 5 m | 75-in 7 m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter description .fdesc | 12/12/12/12 | 16.7 ~ | 12.6 ✗ | 14.6 ✗ | 11.7 ✗ | 13.1 ✗ | 10.0 ✗ | 11.6 ✗ | 7.0 ✗ | 5.0 ✗ | 8.7 ✗ | 5.2 ✗ | 3.7 ✗ |
| Help body | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| Help heading | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| Identify fret number | 12/12/12/12 | 16.7 ~ | 12.6 ✗ | 14.6 ✗ | 11.7 ✗ | 13.1 ✗ | 10.0 ✗ | 11.6 ✗ | 7.0 ✗ | 5.0 ✗ | 8.7 ✗ | 5.2 ✗ | 3.7 ✗ |
| Identify full name / degrees | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| Identify marker label | 12/12/12/12 | 16.7 ~ | 12.6 ✗ | 14.6 ✗ | 11.7 ✗ | 13.1 ✗ | 10.0 ✗ | 11.6 ✗ | 7.0 ✗ | 5.0 ✗ | 8.7 ✗ | 5.2 ✗ | 3.7 ✗ |
| Identify name .iname-big | 20/20/20/20 | 27.9 ✓ | 20.9 ✓ | 24.3 ✓ | 19.4 ~ | 21.8 ✓ | 16.7 ~ | 19.4 ~ | 11.6 ✗ | 8.3 ✗ | 14.6 ✗ | 8.7 ✗ | 6.2 ✗ |
| Identify string badge | 12/12/12/12 | 16.7 ~ | 12.6 ✗ | 14.6 ✗ | 11.7 ✗ | 13.1 ✗ | 10.0 ✗ | 11.6 ✗ | 7.0 ✗ | 5.0 ✗ | 8.7 ✗ | 5.2 ✗ | 3.7 ✗ |
| Identify string label | 13/13/13/13 | 18.1 ~ | 13.6 ✗ | 15.8 ✗ | 12.6 ✗ | 14.1 ✗ | 10.9 ✗ | 12.6 ✗ | 7.6 ✗ | 5.4 ✗ | 9.5 ✗ | 5.7 ✗ | 4.1 ✗ |
| In key ladder label | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| In key numeral | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| In key strip text | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| Modes tone | 13/13/13/13 | 18.1 ~ | 13.6 ✗ | 15.8 ✗ | 12.6 ✗ | 14.1 ✗ | 10.9 ✗ | 12.6 ✗ | 7.6 ✗ | 5.4 ✗ | 9.5 ✗ | 5.7 ✗ | 4.1 ✗ |
| Modes tone degree | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| Saved heading | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| Saved meta | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| Saved name | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| Saved note | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| Settings caption .cap | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| Settings note | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| Settings segment | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| app title h1 | 17/20/20/20 | 23.7 ✓ | 17.8 ~ | 24.3 ✓ | 19.4 ~ | 21.8 ✓ | 16.7 ~ | 19.4 ~ | 11.6 ✗ | 8.3 ✗ | 14.6 ✗ | 8.7 ✗ | 6.2 ✗ |
| button text | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| caption .cap | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| card / section title | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| card title / frets | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| inline info | 13/13/13/13 | 18.1 ~ | 13.6 ✗ | 15.8 ✗ | 12.6 ✗ | 14.1 ✗ | 10.9 ✗ | 12.6 ✗ | 7.6 ✗ | 5.4 ✗ | 9.5 ✗ | 5.7 ✗ | 4.1 ✗ |
| link button | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| list header .psort / th | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| list row / table cell | 12.5/12.5/13/13 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 14.1 ✗ | 10.9 ✗ | 12.6 ✗ | 7.6 ✗ | 5.4 ✗ | 9.5 ✗ | 5.7 ✗ | 4.1 ✗ |
| mini-neck marker label | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| mini-neck string/fret label | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| mute × | 13/13/15/15 | 18.1 ~ | 13.6 ✗ | 15.8 ✗ | 12.6 ✗ | 16.3 ~ | 12.6 ✗ | 14.6 ✗ | 8.7 ✗ | 6.2 ✗ | 10.9 ✗ | 6.6 ✗ | 4.7 ✗ |
| muted text | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| run step chip | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| segment number (Position) | 11/11/11/11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| segment text | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| select text | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| small muted note (text-xs) | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| stepper value | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| sub-tab | 13.5/13.5/13.5/13.5 | 18.8 ~ | 14.1 ✗ | 16.4 ~ | 13.1 ✗ | 14.7 ✗ | 11.3 ✗ | 13.1 ✗ | 7.9 ✗ | 5.6 ✗ | 9.8 ✗ | 5.9 ✗ | 4.2 ✗ |
| summary chip | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| summary line | 14/14/14/14 | 19.5 ~ | 14.6 ✗ | 17.0 ~ | 13.6 ✗ | 15.2 ✗ | 11.7 ✗ | 13.6 ✗ | 8.2 ✗ | 5.8 ✗ | 10.2 ✗ | 6.1 ✗ | 4.4 ✗ |
| tab | 15/15/15/15 | 20.9 ✓ | 15.7 ✗ | 18.2 ~ | 14.6 ✗ | 16.3 ~ | 12.6 ✗ | 14.6 ✗ | 8.7 ✗ | 6.2 ✗ | 10.9 ✗ | 6.6 ✗ | 4.7 ✗ |
| tag .atag | 11.5/11.5/11.5/11.5 | 16.0 ~ | 12.0 ✗ | 14.0 ✗ | 11.2 ✗ | 12.5 ✗ | 9.6 ✗ | 11.2 ✗ | 6.7 ✗ | 4.8 ✗ | 8.4 ✗ | 5.0 ✗ | 3.6 ✗ |
| view description .vdesc | 13/13/13/13 | 18.1 ~ | 13.6 ✗ | 15.8 ✗ | 12.6 ✗ | 14.1 ✗ | 10.9 ✗ | 12.6 ✗ | 7.6 ✗ | 5.4 ✗ | 9.5 ✗ | 5.7 ✗ | 4.1 ✗ |
| voicing tone | 12.5/12.5/12.5/12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| neck XS: marker label | 10 | 13.9 ✗ | 10.5 ✗ | 12.1 ✗ | 9.7 ✗ | 10.9 ✗ | 8.4 ✗ | 9.7 ✗ | 5.8 ✗ | 4.2 ✗ | 7.3 ✗ | 4.4 ✗ | 3.1 ✗ |
| neck S: marker label | 11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| neck M: marker label | 11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| neck L: marker label | 11 | 15.3 ✗ | 11.5 ✗ | 13.4 ✗ | 10.7 ✗ | 12.0 ✗ | 9.2 ✗ | 10.7 ✗ | 6.4 ✗ | 4.6 ✗ | 8.0 ✗ | 4.8 ✗ | 3.4 ✗ |
| neck XL: marker label | 12 | 16.7 ~ | 12.6 ✗ | 14.6 ✗ | 11.7 ✗ | 13.1 ✗ | 10.0 ✗ | 11.6 ✗ | 7.0 ✗ | 5.0 ✗ | 8.7 ✗ | 5.2 ✗ | 3.7 ✗ |
| neck (all sizes): string label | 12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| neck (all sizes): fret number | 12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| neck (all sizes): ruler label | 12.5 | 17.4 ~ | 13.1 ✗ | 15.2 ✗ | 12.1 ✗ | 13.6 ✗ | 10.5 ✗ | 12.1 ✗ | 7.3 ✗ | 5.2 ✗ | 9.1 ✗ | 5.5 ✗ | 3.9 ✗ |
| neck (all sizes): string label as x-height (lowercase e) | 9.30862 | 13.0 ✗ | 9.7 ✗ | 11.3 ✗ | 9.0 ✗ | 10.1 ✗ | 7.8 ✗ | 9.0 ✗ | 5.4 ✗ | 3.9 ✗ | 6.8 ✗ | 4.1 ✗ | 2.9 ✗ |

✓ pass (≥ 20) · ~ marginal (16–20) · ✗ fail (< 16)

## Projector: neck per size

First run at 1920×1080: **L neck, Frets Full neck** (also laptop: L, Full neck).

### 100-in screen

| neck | label px | label arcmin 3/5/7 m | farthest m @16 | @20 | AVIXA BDM m | zoom for 16 @5/7 m | zoom for 20 @5/7 m | label px for 16 @5/7 m | for 20 @5/7 m | tile px | tile arcmin 3/5/7 m | small tile arcmin 3/5/7 m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XS | 10 | 9.7 / 5.8 / 4.2 | 1.82 | 1.46 | 1.69 | 2.75× / 3.85× | 3.44× / 4.81× | 27.5 / 38.5 | 34.4 / 48.1 | 20 | 26.4 / 15.9 / 11.3 | 21.1 / 12.7 / 9.1 |
| S | 11 | 10.7 / 6.4 / 4.6 | 2.0 | 1.6 | 1.86 | 2.5× / 3.5× | 3.12× / 4.37× | 27.5 / 38.5 | 34.4 / 48.1 | 23 | 30.4 / 18.2 / 13.0 | 23.8 / 14.3 / 10.2 |
| M | 11 | 10.7 / 6.4 / 4.6 | 2.0 | 1.6 | 1.86 | 2.5× / 3.5× | 3.12× / 4.37× | 27.5 / 38.5 | 34.4 / 48.1 | 26 | 34.4 / 20.6 / 14.7 | 26.4 / 15.9 / 11.3 |
| L | 11 | 10.7 / 6.4 / 4.6 | 2.0 | 1.6 | 1.86 | 2.5× / 3.5× | 3.12× / 4.37× | 27.5 / 38.5 | 34.4 / 48.1 | 30 | 39.6 / 23.8 / 17.0 | 31.7 / 19.0 / 13.6 |
| XL | 12 | 11.6 / 7.0 / 5.0 | 2.18 | 1.75 | 2.03 | 2.29× / 3.21× | 2.86× / 4.01× | 27.5 / 38.5 | 34.4 / 48.1 | 34 | 44.9 / 27.0 / 19.3 | 37.0 / 22.2 / 15.9 |

### 75-in screen

| neck | label px | label arcmin 3/5/7 m | farthest m @16 | @20 | AVIXA BDM m | zoom for 16 @5/7 m | zoom for 20 @5/7 m | label px for 16 @5/7 m | for 20 @5/7 m | tile px | tile arcmin 3/5/7 m | small tile arcmin 3/5/7 m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XS | 10 | 7.3 / 4.4 / 3.1 | 1.36 | 1.09 | 1.27 | 3.66× / 5.13× | 4.58× / 6.41× | 36.6 / 51.3 | 45.8 / 64.1 | 20 | 19.8 / 11.9 / 8.5 | 15.9 / 9.5 / 6.8 |
| S | 11 | 8.0 / 4.8 / 3.4 | 1.5 | 1.2 | 1.4 | 3.33× / 4.66× | 4.16× / 5.83× | 36.6 / 51.3 | 45.8 / 64.1 | 23 | 22.8 / 13.7 / 9.8 | 17.8 / 10.7 / 7.6 |
| M | 11 | 8.0 / 4.8 / 3.4 | 1.5 | 1.2 | 1.4 | 3.33× / 4.66× | 4.16× / 5.83× | 36.6 / 51.3 | 45.8 / 64.1 | 26 | 25.8 / 15.5 / 11.0 | 19.8 / 11.9 / 8.5 |
| L | 11 | 8.0 / 4.8 / 3.4 | 1.5 | 1.2 | 1.4 | 3.33× / 4.66× | 4.16× / 5.83× | 36.6 / 51.3 | 45.8 / 64.1 | 30 | 29.7 / 17.8 / 12.7 | 23.8 / 14.3 / 10.2 |
| XL | 12 | 8.7 / 5.2 / 3.7 | 1.64 | 1.31 | 1.52 | 3.05× / 4.27× | 3.82× / 5.34× | 36.6 / 51.3 | 45.8 / 64.1 | 34 | 33.7 / 20.2 / 14.4 | 27.8 / 16.7 / 11.9 |

"Label px needed" is the rendered size in 100 %-zoom CSS px; zoom = needed / current. Browser zoom also shrinks the CSS viewport, which changes the first-run layout (measured below by emulating 1920/z × 1080/z):

| zoom | CSS viewport | first-run neck | Frets | neck top px | neck bottom px | fits height |
|---|---|---|---|---|---|---|
| 1× | 1920×1080 | L | Full neck | 325 | 701 | yes |
| 1.25× | 1536×864 | L | Full neck | 325 | 701 | yes |
| 1.5× | 1280×720 | L | Full neck | 325 | 701 | yes |
| 1.75× | 1097×617 | M | Full neck | 325 | 659 | no |
| 2× | 960×540 | L | 0–15 | 325 | 701 | no |
| 2.5× | 768×432 | S | 0–15 | 42 | 340 | yes |
| 2.75× | 698×393 | S | 0–15 | 42 | 340 | yes |
| 3× | 640×360 | S | 7-fret window | 42 | 340 | yes |
| 3.5× | 549×309 | S | 7-fret window | 42 | 340 | no |
| 4× | 480×270 | S | 7-fret window | 42 | 340 | no |
| 5× | 384×216 | S | 7-fret window | 42 | 340 | no |

From 2.5× the window is under 500 CSS px tall, so the app treats it as a phone on its side (S neck, 0–15 or a 7-fret window) and scrolls the neck to the top. At 2.5× an S label renders 27.5 device px ≈ 16 arcmin at 5 m on the 100-in screen, but only frets 0–15 are shown; past ~3× the neck (≈ 298 px) no longer fits the height.
