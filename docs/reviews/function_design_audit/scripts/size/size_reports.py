"""Markdown for legibility, touch and density from their JSON."""
import json
OUT = '/home/claude/audit/size'
L = json.load(open(f'{OUT}/legibility.json')); T = json.load(open(f'{OUT}/touch.json')); D = json.load(open(f'{OUT}/density.json'))
Z = json.load(open(f'{OUT}/raw/zoom.json'))
SRC = {
 'ANSI/HFES 100-2007 — VERIFIED': 'https://cdn.shopify.com/s/files/1/1358/2307/files/ANSI_HFES_100-2007_27E2.pdf (copy of the standard; §5.2.4.2: characters should "subtend at least 16 arc minutes", "increased to at least 20 to 22 arc minutes for readability")',
 'ISO 9241-303 — NOT VERIFIED directly': 'The 16 min / 20–22 preferred wording was found only attributed to its predecessor ISO 9241-3 (https://uxmatters.com/mt/archives/2009/01/text-treatment-and-the-user-interface.php). The ISO 9241-303 text itself is paywalled (preview https://webstore.ansi.org/preview-pages/ISO/preview_ISO+9241-303-2011.pdf not checked for the clause).',
 'AVIXA DISCAS BDM — VERIFIED (factor and table), formula derived': 'https://www.avixa.org/standards/discas-calculators/discas/learn-more-about-display-size ("The Acuity Factor for Basic Decision Making is 200"; %Element Height = element height / screen height; table: viewing ratio 0.80–1.00 needs ≥ 0.50 %, i.e. farthest viewer ≤ element height × 200 → 1/200 rad = 17.2 arcmin). Calculator: https://www.avixa.org/standards/discas-calculators/discas/bdm',
 'Also noted': 'FAA HFDS ch. 5 (https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf) cites ANSI/HFS 100-1988 for "preferred … 20-22 arc minutes". The BSR/HFES 100-2026 draft (https://www.hfes.org/Portals/0/Uploads/BSR%20HFES%20100-2026%20Draft%20%28003%29.pdf, §4.9.1) moves to x-height: "minimal x height in body text should be 16 arc minutes", "comfortable … minimally 22" — stricter than cap height.'}
m = ['# Legibility at real viewing distances — Fretboard Trainer v0.57', '', '## Method and limits', '',
     f'- Visual angle of the capital/digit height: 2·atan(h / 2D). h = font px × mm per CSS px × cap ratio. **Measured cap ratio {L["cap_ratio_measured"]}** (canvas `measureText("H").actualBoundingBoxAscent` at 1000 px on the font Chrome resolves here, Inter; digits 0/3 {L["digit_ratio_measured"]}; Chrome quantises to 1/64 em). **Nominal 0.71** (SF / Roboto / Segoe UI) is also given in the JSON; the tables below use the measured 0.734 — nominal values are 3 % lower.',
     '- Font px are computed sizes from the collections (minimum per role over the 15 views). Phone uses the phone-portrait data, iPad ipad-portrait, laptop laptop, projector projector. Neck labels per neck size from runs with `ft:neck` set (marker label 10/11/11/11/12 px at XS/S/M/L/XL; string labels, fret numbers and ruler labels are 12.5 px at every size).',
     '- Pixel pitch is assumed (as given): phone 0.1657 mm (iPhone 460 ppi @3x), iPad 0.1924 mm, laptop 0.2155 mm (13.3-in 1366×768), 100-in projection 1.153 mm, 75-in display 0.865 mm per CSS px at 100 % zoom. Headless Chrome on Linux; real devices render SF/Roboto/Segoe with slightly different cap heights.',
     '- Grades: **pass ≥ 20 arcmin** (preferred 20–22), **marginal 16–20**, **fail < 16** (minimum). AVIXA BDM ≈ 17.2 arcmin sits inside "marginal".', '', '## Criteria sources', '']
for k, v in SRC.items(): m.append(f'- **{k}**: {v}')
setups = [s['name'] for s in L['setups']]
m += ['', '## Role × setup (arcmin, measured cap ratio)', '', '| role | px (phone/iPad/laptop/proj) | ' + ' | '.join(setups) + ' |', '|---|---|' + '---|' * len(setups)]
for r in L['rows']:
    px = r['px'] if not isinstance(r['px'], dict) else '/'.join(f'{v:g}' if v else '–' for v in r['px'].values())
    if not isinstance(px, str): px = f'{px:g}'
    m.append(f'| {r["role"]} | {px} | ' + ' | '.join((f'{r["measured"][s][0]} {"✓" if r["measured"][s][1]=="pass" else ("~" if r["measured"][s][1]=="marginal" else "✗")}' if s in r['measured'] else '–') for s in setups) + ' |')
m += ['', '✓ pass (≥ 20) · ~ marginal (16–20) · ✗ fail (< 16)', '', '## Projector: neck per size', '',
      'First run at 1920×1080: **' + f'{L["first_run"]["projector"]["neck"]} neck, Frets {L["first_run"]["projector"]["frets"]}' + '** (also laptop: ' + f'{L["first_run"]["laptop"]["neck"]}, {L["first_run"]["laptop"]["frets"]}' + ').', '']
for scr in ['100-in', '75-in']:
    m += [f'### {scr} screen', '', '| neck | label px | label arcmin 3/5/7 m | farthest m @16 | @20 | AVIXA BDM m | zoom for 16 @5/7 m | zoom for 20 @5/7 m | label px for 16 @5/7 m | for 20 @5/7 m | tile px | tile arcmin 3/5/7 m | small tile arcmin 3/5/7 m |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for n, o in L['projector'].items():
        x = o[scr]; z = x['zoom_needed']; lp = x['label_px_needed']
        m.append(f'| {n} | {o["label_px"]:g} | ' + ' / '.join(str(v) for v in x['label_arcmin'].values()) + f' | {x["farthest_m_16"]} | {x["farthest_m_20"]} | {x["farthest_m_avixa_bdm"]} | {z["16 arcmin @ 5 m"]}× / {z["16 arcmin @ 7 m"]}× | {z["20 arcmin @ 5 m"]}× / {z["20 arcmin @ 7 m"]}× | {lp["16 arcmin @ 5 m"]} / {lp["16 arcmin @ 7 m"]} | {lp["20 arcmin @ 5 m"]} / {lp["20 arcmin @ 7 m"]} | {o["tile_px"]} | ' + ' / '.join(str(v) for v in x['tile_arcmin'].values()) + ' | ' + ' / '.join(str(v) for v in x['small_tile_arcmin'].values()) + ' |')
    m.append('')
m += ['"Label px needed" is the rendered size in 100 %-zoom CSS px; zoom = needed / current. Browser zoom also shrinks the CSS viewport, which changes the first-run layout (measured below by emulating 1920/z × 1080/z):', '', '| zoom | CSS viewport | first-run neck | Frets | neck top px | neck bottom px | fits height |', '|---|---|---|---|---|---|---|']
for z in Z: m.append(f'| {z["zoom"]}× | {z["vw"]}×{z["vh"]} | {z["neckSize"]} | {z["frets"]} | {round(z["neckTop"])} | {round(z["neckBottom"])} | {"yes" if z["neckBottom"] <= z["vh"] else "no"} |')
m += ['', 'From 2.5× the window is under 500 CSS px tall, so the app treats it as a phone on its side (S neck, 0–15 or a 7-fret window) and scrolls the neck to the top. At 2.5× an S label renders 27.5 device px ≈ 16 arcmin at 5 m on the 100-in screen, but only frets 0–15 are shown; past ~3× the neck (≈ 298 px) no longer fits the height.']
open(f'{OUT}/legibility.md', 'w').write('\n'.join(m) + '\n')

# Touch
m = ['# Touch targets — Fretboard Trainer v0.57', '', '## Method and limits', '', '- ' + T['method'],
     f'- Contexts: phone-portrait 390×844, phone-landscape 844×390, ipad-portrait 820×1180; dsf 2, has_touch, is_mobile. `(pointer:coarse)` matched in all three: {T["pointer_coarse"]}.',
     '- Thresholds: Apple HIG 44 × 44 pt; WCAG 2.2 SC 2.5.8 24 × 24 CSS px, with its spacing exception checked (a 24 px circle on the target\'s centre must not touch another target or another undersized target\'s circle).',
     '- Headless Chrome; boxes are layout boxes (no hit-slop or OS touch-adjustment). Counts are summed over the 17 states × 3 contexts, so one control appears once per state it is visible in.', '',
     '## By role (sorted by count under 44)', '', '| role | count | < 44×44 | < 24×24 | smallest w×h | common sizes | min gap to neighbour (flagged) | smallest examples |', '|---|---|---|---|---|---|---|---|']
for r, a in T['roles'].items():
    ex = '; '.join(f'{e["screen"].replace("phone-","ph-")} v{e["view"]} "{e["label"]}" {e["w"]}×{e["h"]}' for e in a['smallest_examples'][:2])
    m.append(f'| {r} | {a["count"]} | {a["under44"]} | {a["under24"]} | {a["min_w"]}×{a["min_h"]} | ' + ', '.join(f'{k} ({v})' for k, v in list(a['sizes'].items())[:4]) + f' | {a["min_gap_flagged"] if a["min_gap_flagged"] is not None else "–"} | {ex} |')
m += ['', f'Not counted separately (inside a clickable ancestor): {T["nested_not_counted"]}. Excluded: {T["excluded"]}.', '',
      '## Neck tap boxes (whole fret cell is the target; neighbours touch, gap 0)', '', '| screen | neck | Frets | cell w min–max | cell h | tile / small tile | fret columns in view | neck scrolls | < 44 | < 24 |', '|---|---|---|---|---|---|---|---|---|---|']
for r in T['neck_tap_boxes']:
    m.append(f'| {r["screen"]} | {r["neck"]} | {r["frets"]} | {r["cell_w_min"]}–{r["cell_w_max"]} | {r["cell_h"]} | {r["tile"]} / {r["small_tile"]} | {r["fret_columns_in_view"]} | {"yes" if r["neck_scrolls"] else "no"} | {"all" if r["cell_h"] < 44 or r["cell_w_max"] < 44 else ("some (narrow frets)" if r["cell_w_min"] < 44 else "none")} | {"some (w)" if r["cell_w_min"] < 24 else ("all (h)" if r["cell_h"] < 24 else "none")} |')
m += ['', 'Neck cells respond to a tap whenever the note is in scope (picks/releases that degree — the same handler Filter → Highlight → Pick uses); in Position All they are inert (tile buttons disabled). Identify\'s tap cells are ≥ 44 × 44 on touch by design (rowH 44, columns ≥ 44).']
open(f'{OUT}/touch.md', 'w').write('\n'.join(m) + '\n')

# Density
tb = D['table']; SZ = ['phone-portrait', 'phone-landscape', 'ipad-portrait', 'ipad-landscape', 'laptop', 'projector']
from collections import OrderedDict
m = ['# First-screen density — Fretboard Trainer v0.57', '', '## Method and limits', '', '- ' + D['method'], '- Headless Chrome on Linux (Inter); wrapping and therefore heights differ slightly on iOS/Android/macOS/Windows. Dark theme, first-run neck size, settings cleared.', '',
     '## Controls in the first screen (excluding neck/tap cells) · neck top as % of viewport height', '', '| view | ' + ' | '.join(SZ) + ' |', '|---|' + '---|' * len(SZ)]
for v in range(1, 16):
    row = []
    for s in SZ:
        r = tb[f'{s}|{v}']; row.append(f'{r["controls_first_screen"]} · ' + (f'{r["neck_top_pct"]:g} %' if r['neck_top_pct'] is not None else 'no neck'))
    m.append(f'| {v} {tb[f"phone-portrait|{v}"]["name"]} | ' + ' | '.join(row) + ' |')
a = tb['phone-landscape|1_asloaded']; m.append(f'| 1 as loaded (phone-landscape; the app scrolls the neck block to the top) | – | {a["controls_first_screen"]} · {a["neck_top_pct"]:g} % | – | – | – | – |')
m += ['', '## Full table', '', '| size | view | controls | neck cells | controls above neck | rows above neck | text items (in neck) | words (outside neck) | styles s×w×c | fill colours / gradients | area neck % | area controls above % | area content below % | neck top % | neck fully on screen |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for k, r in tb.items():
    m.append(f'| {r["size"]} | {r["view"]} | {r["controls_first_screen"]} | {r["neck_tap_cells_first_screen"]} | {r["controls_above_neck"] if r["controls_above_neck"] is not None else "–"} | {r["rows_of_controls_above_neck"] if r["rows_of_controls_above_neck"] is not None else "–"} | {r["text_items"]} ({r["text_items_in_neck"]}) | {r["words"]} ({r["words_outside_neck"]}) | {r["text_styles_size_weight_color"]} | {r["fill_colors"]} / {r["gradient_fills"]} | {r["area_neck_pct"]} | {r["area_controls_above_pct"]} | {r["area_content_below_pct"]} | {r["neck_top_pct"] if r["neck_top_pct"] is not None else "–"} | {r["neck_fully_in_first_screen"] if r["neck_fully_in_first_screen"] is not None else "–"} |')
r = tb['phone-portrait|1']
m += ['', '## Default first-run view on phone-portrait (what a first-time student meets)', '',
      f'- {r["controls_first_screen"]} controls in the first screen, all above the neck, in {r["rows_of_controls_above_neck"]} rows; {r["neck_tap_cells_first_screen"]} tappable neck cells; {r["text_items"]} text items, {r["words"]} words ({r["words_outside_neck"]} outside the neck); {r["text_styles_size_weight_color"]} text styles; {r["fill_colors"]} fill colours + {r["gradient_fills"]} gradient fills.',
      f'- Neck top at y = {r["neck_top_px"]} px = {r["neck_top_pct"]} % of 844; neck bottom {r["neck_bottom_px"]} px (the six strings end at ≈ 837 px; fret numbers and the position ruler are below the fold). Areas: neck {r["area_neck_pct"]} %, controls above {r["area_controls_above_pct"]} %, content below {r["area_content_below_pct"]} %.', '',
      'Reading order above the neck (top to bottom, left to right):', '', '| # | y | kind | caption | current value / text |', '|---|---|---|---|---|']
for i, it in enumerate(D['default_phone_above_neck']['items'], 1):
    val = it['value'] + (f' (options: {it["options"]})' if it.get('options') else '') + (' — disabled' if it.get('disabled') else '') + (' — selected' if it.get('selected') == 'true' else '')
    m.append(f'| {i} | {it["y"]} | {it["kind"]} | {it["caption"]} | {val} |')
open(f'{OUT}/density.md', 'w').write('\n'.join(m) + '\n')
print('ok')
