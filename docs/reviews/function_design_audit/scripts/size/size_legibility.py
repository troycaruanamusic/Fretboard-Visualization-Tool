"""Part 2: visual angle of cap/digit height per text role and setup."""
import json, math, collections, sys
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_roles import text_role
RAW = '/home/claude/audit/size/raw'; OUT = '/home/claude/audit/size'
cap = json.load(open(f'{RAW}/capratio.json'))['ratios']['400']
MEAS = cap['H']; NOM = 0.71; XH = cap['x']
SETUPS = [  # name, screen data, mm per CSS px, distance mm
  ('Phone 30 cm', 'phone-portrait', 0.1657, 300), ('Phone 40 cm', 'phone-portrait', 0.1657, 400),
  ('iPad 40 cm', 'ipad-portrait', 0.1924, 400), ('iPad 50 cm', 'ipad-portrait', 0.1924, 500),
  ('Laptop 50 cm', 'laptop', 0.2155, 500), ('Laptop 65 cm', 'laptop', 0.2155, 650),
  ('100-in 3 m', 'projector', 1.153, 3000), ('100-in 5 m', 'projector', 1.153, 5000), ('100-in 7 m', 'projector', 1.153, 7000),
  ('75-in 3 m', 'projector', 0.865, 3000), ('75-in 5 m', 'projector', 0.865, 5000), ('75-in 7 m', 'projector', 0.865, 7000)]
def arcmin(h_mm, d_mm): return 2 * math.degrees(math.atan(h_mm / 2 / d_mm)) * 60
def grade(a): return 'pass' if a >= 20 else ('marginal' if a >= 16 else 'fail')
# role -> min font px per screen (all 15 views)
rolemin = collections.defaultdict(dict)
for scr in ['phone-portrait', 'ipad-portrait', 'laptop', 'projector']:
    for v in range(1, 16):
        d = json.load(open(f'{RAW}/{scr}__{v}.json'))
        for t in d['texts']:
            r = text_role(t)
            if r in ('superscript',): continue
            cur = rolemin[r].get(scr)
            if cur is None or t['size'] < cur[0]: rolemin[r][scr] = (t['size'], t['weight'])
neck = json.load(open(f'{RAW}/neck.json'))
NECKF = {'XS': 10, 'S': 11, 'M': 11, 'L': 11, 'XL': 12}
NECKT = {}
for rr in neck['runs']:
    if rr['neck'] in NECKF and rr['size'] == 'projector' and rr['q'] == '/':
        NECKT[rr['neck']] = {'tile': max(rr['tileSizes']), 'small': min(rr['tileSizes']), 'label': float(rr['tileFont'][0].split('/')[0]),
                             'string': rr['strLab']['fs'], 'fret': float(rr['fretNum'][0].split('/')[0]), 'ruler': float(rr['ruler'][0].split('/')[0])}
rows = []
def add(role, px, weight, screen_filter=None, note=''):
    row = {'role': role, 'px': px, 'weight': weight, 'note': note, 'measured': {}, 'nominal': {}}
    for name, scr, mm, D in SETUPS:
        if screen_filter and scr not in screen_filter: continue
        p = px[scr] if isinstance(px, dict) else px
        if p is None: continue
        a = arcmin(p * mm * MEAS, D); b = arcmin(p * mm * NOM, D)
        row['measured'][name] = [round(a, 1), grade(a)]; row['nominal'][name] = [round(b, 1), grade(b)]
    rows.append(row)
for r, m in sorted(rolemin.items()):
    if r in ('marker label', 'secondary marker label', 'string label', 'fret number', 'ruler label'): continue
    px = {s: m.get(s, (None,))[0] for s in ['phone-portrait', 'ipad-portrait', 'laptop', 'projector']}
    add(r, px, '/'.join(sorted({str(x[1]) for x in m.values()})))
for n, g in NECKT.items():
    add(f'neck {n}: marker label', g['label'], '800/500'); 
for lab, key in [('neck (all sizes): string label', 'string'), ('neck (all sizes): fret number', 'fret'), ('neck (all sizes): ruler label', 'ruler')]:
    add(lab, NECKT['M'][key], '600' if key == 'string' else '400/700', note='same px at every neck size')
add('neck (all sizes): string label as x-height (lowercase e)', NECKT['M']['string'] * XH / MEAS, '600', note='string 1 is a lowercase "e"; its x-height is %.3f em' % XH)
# Projector specifics
proj = {}
for n, g in NECKT.items():
    o = {'label_px': g['label'], 'tile_px': g['tile'], 'small_tile_px': g['small']}
    for scr, mm in [('100-in', 1.153), ('75-in', 0.865)]:
        h = g['label'] * mm * MEAS
        o[scr] = {'label_arcmin': {f'{d} m': round(arcmin(h, d * 1000), 1) for d in (3, 5, 7)},
                  'tile_arcmin': {f'{d} m': round(arcmin(g['tile'] * mm, d * 1000), 1) for d in (3, 5, 7)},
                  'small_tile_arcmin': {f'{d} m': round(arcmin(g['small'] * mm, d * 1000), 1) for d in (3, 5, 7)},
                  'farthest_m_16': round(h / math.tan(math.radians(16 / 60)) / 1000, 2), 'farthest_m_20': round(h / math.tan(math.radians(20 / 60)) / 1000, 2),
                  'farthest_m_avixa_bdm': round(h * 200 / 1000, 2),
                  'zoom_needed': {f'{t} arcmin @ {d} m': round(max(1, (math.tan(math.radians(t / 60)) * d * 1000) / h), 2) for t in (16, 20) for d in (5, 7)},
                  'label_px_needed': {f'{t} arcmin @ {d} m': round(math.tan(math.radians(t / 60)) * d * 1000 / (mm * MEAS), 1) for t in (16, 20) for d in (5, 7)}}
        o[scr]['label_arcmin_nominal071'] = {f'{d} m': round(arcmin(g['label'] * mm * NOM, d * 1000), 1) for d in (3, 5, 7)}
    proj[n] = o
first = {r['size']: {'neck': r.get('firstRunSize'), 'frets': r['frets']} for r in neck['runs'] if r['neck'] == 'first-run' and r['q'] == '/'}
res = {'cap_ratio_measured': MEAS, 'digit_ratio_measured': cap['digit3'], 'x_height_ratio': XH, 'cap_ratio_nominal': NOM,
       'cap_note': 'Measured with canvas measureText(H).actualBoundingBoxAscent at 1000 px on the resolved font (Inter on this Linux box); Chrome quantises to 1/64 em, so 0.734 (Inter\'s design cap height is 0.727). Digits 0/3 measure 0.75 (overshoot). Nominal 0.71 approximates SF / Roboto / Segoe UI.',
       'setups': [{'name': n, 'screen_data': s, 'mm_per_px': mm, 'distance_mm': D} for n, s, mm, D in SETUPS],
       'criteria': {'min_arcmin': 16, 'preferred_arcmin': '20-22', 'avixa_bdm_arcmin': round(60 * math.degrees(1 / 200), 2)},
       'rows': rows, 'projector': proj, 'first_run': first}
json.dump(res, open(f'{OUT}/legibility.json', 'w'), indent=1)
print(json.dumps(proj, indent=0)[:3000]); print(first)
for r in rows: print(r['role'], r['px'], {k: v[0] for k, v in r['measured'].items()})
