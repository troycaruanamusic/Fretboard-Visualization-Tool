"""Part 3: touch-target sizes in the touch contexts (phone-portrait, phone-landscape, ipad-portrait)."""
import json, collections, math, sys
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_roles import target_role
RAW = '/home/claude/audit/size/raw'; OUT = '/home/claude/audit/size'
SZ = ['phone-portrait', 'phone-landscape', 'ipad-portrait']
VIEWS = list(range(1, 16)) + ['pick', 'fullneck']
def gap(a, b):
    ax1, ay1, aw, ah = a; bx1, by1, bw, bh = b
    dx = max(0, max(ax1, bx1) - min(ax1 + aw, bx1 + bw)); dy = max(0, max(ay1, by1) - min(ay1 + ah, by1 + bh))
    return math.hypot(dx, dy)
def rect_point_dist(r, px, py):
    x, y, w, h = r; dx = max(x - px, 0, px - (x + w)); dy = max(y - py, 0, py - (y + h)); return math.hypot(dx, dy)
coarse = {}
agg = collections.defaultdict(lambda: {'n': 0, 'under44': 0, 'under24': 0, 'minW': 1e9, 'minH': 1e9, 'sizes': collections.Counter(), 'views': set(), 'screens': set(), 'examples': [], 'gaps': [], 'spacing_ok': 0, 'spacing_fail': 0})
nested = collections.Counter(); excluded = collections.Counter()
for s in SZ:
    for v in VIEWS:
        d = json.load(open(f'{RAW}/{s}__{v}.json')); coarse[s] = d['coarse']
        T = []
        for t in d['targets']:
            r = target_role(t)
            if t['anc'] and not t['tag'] == 'select':
                nested[r] += 1; continue  # its clickable ancestor is the tap box
            if t['disabled'] or t['pe'] == 'none':
                excluded[r + (' (disabled)' if t['disabled'] else ' (pointer-events none)')] += 1; continue
            if 'not tappable' in r: excluded[r] += 1; continue
            T.append((r, t))
        for i, (r, t) in enumerate(T):
            w, h = t['rect'][2], t['rect'][3]
            a = agg[r]; a['n'] += 1; a['views'].add(str(v)); a['screens'].add(s)
            a['sizes'][f'{round(w)}x{round(h)}'] += 1
            a['minW'] = min(a['minW'], w); a['minH'] = min(a['minH'], h)
            if w < 44 or h < 44:
                a['under44'] += 1
                g = min((gap(t['rect'], u['rect']) for j, (_, u) in enumerate(T) if j != i), default=None)
                if g is not None: a['gaps'].append(round(g, 1))
                if len(a['examples']) < 4 or w * h < min(e['w'] * e['h'] for e in a['examples']):
                    a['examples'].append({'screen': s, 'view': v, 'w': round(w, 1), 'h': round(h, 1), 'label': t['label'][:30], 'gap': round(g, 1) if g is not None else None})
                    a['examples'] = sorted(a['examples'], key=lambda e: e['w'] * e['h'])[:4]
            if w < 24 or h < 24:
                a['under24'] += 1
                # WCAG 2.5.8 spacing exception: a 24 px circle centred on the target must not intersect another target or another
                # undersized target's circle.
                cx, cy = t['rect'][0] + w / 2, t['rect'][1] + h / 2; ok = True
                for j, (_, u) in enumerate(T):
                    if j == i: continue
                    uw, uh = u['rect'][2], u['rect'][3]
                    if rect_point_dist(u['rect'], cx, cy) < 12: ok = False; break
                    if (uw < 24 or uh < 24) and math.hypot(cx - (u['rect'][0] + uw / 2), cy - (u['rect'][1] + uh / 2)) < 24: ok = False; break
                a['spacing_ok' if ok else 'spacing_fail'] += 1
# Neck tap boxes per neck size and Frets (phone portrait), from neck.json
neck = json.load(open(f'{RAW}/neck.json'))
nb = []
for r in neck['runs']:
    if r['size'] in SZ and r['neck'] != 'first-run':
        nb.append({'screen': r['size'], 'neck': r['neck'], 'frets': r['frets'], 'cell_w_min': round(r['cellW']['min'], 1), 'cell_w_max': round(r['cellW']['max'], 1), 'cell_h': r['cellH'],
                   'tile': max(r['tileSizes']), 'small_tile': min(r['tileSizes']), 'tappable_cells': r['tapCells'], 'cells': r['cells'], 'neck_scrolls': r['scrollW'] > r['clientW'] + 1,
                   'fret_columns_in_view': round(r['visibleCellsInViewport'], 1)})
res = {'pointer_coarse': coarse, 'thresholds': {'apple_hig': '44 x 44 pt', 'wcag_2_5_8': '24 x 24 CSS px (or spacing exception)'},
       'method': 'Every element that is a button/select/input/a[href]/role=radio|tab|option, or has a React onClick/onPointerDown handler (read from __reactProps), with a non-zero box, in views 1-15 plus Filter > Highlight > Pick on (pick) and Full neck (fullneck). An element inside a clickable ancestor (marker button inside a tappable fret cell, row button inside a clickable tr, card hit button inside a clickable card) is not counted separately: the ancestor is the tap box. Disabled targets are excluded. Box = getBoundingClientRect in CSS px. Gap = edge-to-edge distance to the nearest other counted target in the same state.',
       'roles': {r: {'count': a['n'], 'under44': a['under44'], 'under24': a['under24'], 'min_w': round(a['minW'], 1), 'min_h': round(a['minH'], 1), 'sizes': dict(a['sizes'].most_common(8)),
                     'views': sorted(a['views']), 'screens': sorted(a['screens']), 'smallest_examples': a['examples'], 'min_gap_flagged': min(a['gaps']) if a['gaps'] else None,
                     'median_gap_flagged': sorted(a['gaps'])[len(a['gaps']) // 2] if a['gaps'] else None, 'wcag_spacing_exception_ok': a['spacing_ok'], 'wcag_spacing_exception_fail': a['spacing_fail']}
                 for r, a in sorted(agg.items(), key=lambda x: -x[1]['under44'])},
       'nested_not_counted': dict(nested), 'excluded': dict(excluded), 'neck_tap_boxes': nb}
json.dump(res, open(f'{OUT}/touch.json', 'w'), indent=1)
for r, a in res['roles'].items(): print(f"{r:45} n={a['count']:4} <44:{a['under44']:4} <24:{a['under24']:3} min {a['min_w']}x{a['min_h']} gap {a['min_gap_flagged']} sizes {list(a['sizes'].items())[:4]}  sp_ok {a['wcag_spacing_exception_ok']} fail {a['wcag_spacing_exception_fail']}")
print(nested); print(excluded); print(coarse)
