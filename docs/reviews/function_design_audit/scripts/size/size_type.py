"""Part 1: typographic inventory from raw collections (phone-portrait, laptop, projector; 15 views; dark)."""
import json, collections, sys
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_roles import text_role
RAW = '/home/claude/audit/size/raw'; OUT = '/home/claude/audit/size'
SZ = ['phone-portrait', 'laptop', 'projector']
styles = collections.OrderedDict(); fams = collections.Counter(); pfonts = {}
per_view_first = {}; roles_all = collections.defaultdict(lambda: {'sizes': collections.Counter(), 'n': 0, 'views': set(), 'samples': set()})
other = collections.Counter()
for s in SZ:
    for v in range(1, 16):
        d = json.load(open(f'{RAW}/{s}__{v}.json'))
        for f in d.get('platformFonts', []):
            if 'fonts' in f:
                for x in f['fonts']: pfonts[(f['weight'], x['postScriptName'])] = x['familyName']
        fs = set()
        for t in d['texts']:
            r = text_role(t)
            if r.startswith('other'): other[t['path'][0][:60] + ' < ' + t['path'][1][:40]] += 1
            fams[t['family']] += 1
            sz = round(t['size'], 2)
            k = (sz, t['weight'], t['tt'], t['ls'])
            st = styles.setdefault(k, {'roles': collections.Counter(), 'n': 0, 'views': set(), 'sizes': set(), 'samples': collections.OrderedDict()})
            st['roles'][r] += 1; st['n'] += 1; st['views'].add(v); st['sizes'].add(s); st['samples'].setdefault(r, t['text'][:20])
            ra = roles_all[r]; ra['sizes'][(sz, t['weight'])] += 1; ra['n'] += 1; ra['views'].add(v); ra['samples'].add(t['text'][:15])
            if t['first']: fs.add((sz, t['weight']))
        per_view_first[f'{s}:{v}'] = sorted(fs)
sizes = sorted({k[0] for k in styles})
near = [(a, b, round(b - a, 2)) for i, a in enumerate(sizes) for b in sizes[i + 1:] if b - a < 1.5]
sw = sorted({(k[0], k[1]) for k in styles})
# Declared stacks and embedded fonts from the built page
html = open('/home/claude/fretboard-visualization-tool/dist/fretboard/index.html', encoding='utf-8').read()
import re
decl = sorted(set(re.findall(r'font-family:([^;}]+)', html)))
faces = re.findall(r'@font-face\{font-family:"([^"]+)";src:url\(data:font/(\w+);base64,([A-Za-z0-9+/=]+)\)[^}]*?unicode-range:([^};]+)', html)
emb = [{'family': f, 'format': fmt, 'bytes': len(b64) * 3 // 4, 'unicode_range': ur} for f, fmt, b64, ur in faces]
size_roles = collections.defaultdict(set)
for k, st in styles.items():
    for r in st['roles']: size_roles[k[0]].add(r)
res = {'method': 'Every visible element with its own non-blank text node (or a <select>) in 15 views x phone-portrait 390x844, laptop 1366x768, projector 1920x1080; dark theme; first-run neck size. Computed style via getComputedStyle; resolved font via CDP CSS.getPlatformFontsForNode.',
       'distinct_sizes': sizes, 'n_sizes': len(sizes), 'n_size_weight': len(sw), 'size_weight': sw,
       'n_styles_size_weight_transform_spacing': len(styles),
       'styles': [{'size': k[0], 'weight': k[1], 'transform': k[2], 'letterSpacing': k[3], 'elements': st['n'], 'views': sorted(st['views']), 'screens': sorted(st['sizes']), 'roles': dict(st['roles']), 'samples': dict(st['samples'])} for k, st in sorted(styles.items(), key=lambda x: (-x[0][0], x[0][1]))],
       'size_roles': {str(k): sorted(v) for k, v in sorted(size_roles.items(), reverse=True)},
       'near_duplicates_under_1_5px': near,
       'first_screen_size_weight_per_view': {k: {'count': len(v), 'styles': v} for k, v in per_view_first.items()},
       'roles': {r: {'size_weight': {f'{a[0]}/{a[1]}': n for a, n in x['sizes'].items()}, 'elements': x['n'], 'views': sorted(x['views']), 'samples': sorted(x['samples'])[:6]} for r, x in sorted(roles_all.items())},
       'declared_font_family': decl, 'computed_families': dict(fams), 'resolved_platform_fonts': [{'weight': w, 'postScriptName': ps, 'family': fam} for (w, ps), fam in sorted(pfonts.items())],
       'embedded_fonts': emb, 'unlabelled_elements': dict(other)}
json.dump(res, open(f'{OUT}/type_inventory.json', 'w'), indent=1, default=list)
# Markdown
L = ['# Typographic inventory — Fretboard Trainer v0.57', '', '## Method and limits', '',
     '- Headless Google Chrome on Linux (Playwright). Every visible element that owns a non-blank text node, plus each `<select>` (its shown option), in all 15 views at phone-portrait 390×844 (dsf 2, touch), laptop 1366×768 and projector 1920×1080; dark theme; first-run neck size (phone M, laptop/projector L). Elements hidden by `display:none`, `visibility:hidden`, `opacity:0` or `.sr` are skipped; text scrolled off-screen (e.g. the rest of a list) is included in the inventory but not in first-screen counts.',
     '- Values are computed styles (`getComputedStyle`). The resolved face comes from Chrome DevTools `CSS.getPlatformFontsForNode`. **This Linux box resolves `ui-sans-serif` to Inter**; on iOS/macOS it will be SF Pro, on Android Roboto, on Windows Segoe UI, so glyph widths and wrapping will differ (sizes and weights will not).',
     '- Role labels are assigned from the element\'s class path (scripts/size/size_roles.py).', '',
     '## Font stacks and embedded fonts', '']
for x in decl: L.append(f'- Declared: `font-family:{x}`')
L.append(f'- Computed families seen: ' + '; '.join(f'`{k}` ×{v}' for k, v in fams.items()))
L.append('- Resolved by Chrome here: ' + ', '.join(f'{ps} (weight {w})' for (w, ps), fam in sorted(pfonts.items())))
for e in emb: L.append(f'- Embedded: `@font-face "{e["family"]}"` {e["format"]}, ~{e["bytes"]:,} bytes, unicode-range {e["unicode_range"]} (one music glyph each; all other text falls through to the system stack)')
L += ['', f'## Summary', '', f'- **{len(sizes)} distinct font sizes (px):** ' + ', '.join(f'{x:g}' for x in sizes),
      f'- **{len(sw)} distinct size × weight pairs**; {len(styles)} distinct size × weight × transform × letter-spacing styles.',
      '- **Near-duplicate sizes (< 1.5 px apart):** ' + '; '.join(f'{a:g} / {b:g} (Δ {d:g})' for a, b, d in near), '']
L += ['### Sizes and their roles', '', '| px | roles |', '|---|---|']
for k, v in sorted(size_roles.items(), reverse=True): L.append(f'| {k:g} | {", ".join(sorted(v))} |')
L += ['', '### Distinct size × weight on the first screen, per view', '', '| view | phone-portrait | laptop | projector |', '|---|---|---|---|']
for v in range(1, 16):
    L.append(f'| {v} | ' + ' | '.join(str(len(per_view_first[f"{s}:{v}"])) for s in SZ) + ' |')
L += ['', '## Every distinct style', '', '| px | weight | transform | letter-spacing | elements | views | screens | roles (count) |', '|---|---|---|---|---|---|---|---|']
for x in res['styles']:
    L.append(f'| {x["size"]:g} | {x["weight"]} | {x["transform"]} | {x["letterSpacing"]} | {x["elements"]} | {",".join(map(str, x["views"]))} | {", ".join(s.replace("phone-portrait","phone") for s in x["screens"])} | ' + '; '.join(f'{r} ({n})' for r, n in sorted(x['roles'].items(), key=lambda y: -y[1])) + ' |')
L += ['', '## Roles', '', '| role | size/weight (count) | views | samples |', '|---|---|---|---|']
for r, x in res['roles'].items():
    L.append(f'| {r} | ' + ', '.join(f'{k} ({n})' for k, n in x['size_weight'].items()) + f' | {",".join(map(str, x["views"]))} | ' + ' · '.join(s.replace('|', '/') for s in x['samples']) + ' |')
if other: L += ['', 'Unlabelled class paths: ' + '; '.join(f'`{k}` ×{n}' for k, n in other.items())]
open(f'{OUT}/type_inventory.md', 'w').write('\n'.join(L) + '\n')
print(len(sizes), sizes, len(sw), len(styles)); print(near); print(dict(other)); print(emb and [(e['family'], e['bytes'], e['unicode_range']) for e in emb])
for k, v in sorted(size_roles.items(), reverse=True): print(k, sorted(v))
