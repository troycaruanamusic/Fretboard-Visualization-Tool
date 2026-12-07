"""Part 2 A–C: CVD (Machado 2009, severity 1.0, linear sRGB) and CIEDE2000 on the computed theme tokens. Cross-checks
against the repo's docs/reviews/cvd_caged_2026-11-29/figures_shipped.json. Writes cvd.json and cvd.md."""
import json, re, sys, itertools
sys.path.insert(0, '/home/claude/audit/scripts')
from color_lib import de, Lstar, simhex, hx, cr, sim, lab
C = '/home/claude/audit/color/'
T = json.load(open(C + 'raw_crawl.json'))['tokens']
FS = json.load(open('/home/claude/fretboard-visualization-tool/docs/reviews/cvd_caged_2026-11-29/figures_shipped.json'))['figures']
def prgb(s):
    m = re.match(r'rgba?\(([^)]+)\)', s.strip())
    if m: p = [float(x) for x in re.split(r'[\s,/]+', m.group(1)) if x]; return p[:3]
    m = re.match(r'color\(srgb ([^)]+)\)', s.strip()); p = [float(x) for x in re.split(r'[\s/]+', m.group(1)) if x]; return [p[0]*255, p[1]*255, p[2]*255]
def tk(th, pal, n): return hx(prgb(T[f'{th}|{pal}'][n]))
TH = ['dark', 'stage', 'light', 'contrast']; PAL = ['std', 'cb']; V = ['normal', 'deutan', 'protan', 'tritan']; VG = V + ['gray']
L5 = 'CAGED'; ADJ = {('C', 'A'), ('A', 'G'), ('G', 'E'), ('E', 'D'), ('D', 'C')}
isadj = lambda x, y: (x, y) in ADJ or (y, x) in ADJ
out = {'A': {}, 'B': {}, 'C': {}, 'crosscheck': []}
md = ['# CVD simulation and colour differences — Fretboard Trainer v0.57', '',
      'Method: Machado, Oliveira & Fernandes (2009) dichromacy matrices at severity 1.0, applied in linear sRGB (functions copied from the repo’s `cvd_option.py`); '
      'difference = CIEDE2000 (ΔE00) in CIELAB (D65); grayscale = WCAG relative luminance Y as a grey. Colours are the browser’s computed token values per theme '
      '(Stage inherits Dark’s CAGED set; the Color-safe `cb` set is one set for all themes). Simulation only: no colour-blind person has judged these; severity 1.0 is the '
      'worst case (most people with CVD are anomalous trichromats and see more difference). Reading: ΔE00 < 10 = hard to tell apart at marker size; < 20 = noticeable but weak '
      '(the thresholds used in the repo’s earlier reviews: judgments, not standards). Adjacent pairs (meet in split markers and side by side on the neck) are marked ●.', '']
# A
md += ['## A. CAGED pairs', '']
summary = []
for th in TH:
    for pal in PAL:
        cols = {x: tk(th, pal, 'c-' + x) for x in L5}
        rec = {'colors': cols}
        for v in V:
            pairs = {f'{x}–{y}': round(de(cols[x], cols[y], v), 1) for x, y in itertools.combinations(L5, 2)}
            rec[v] = {'seen_as': {x: simhex(cols[x], v) for x in L5}, 'pairs': pairs}
            mn = min(pairs.items(), key=lambda kv: kv[1]); mna = min(((k, d) for k, d in pairs.items() if isadj(*k.split('–'))), key=lambda kv: kv[1])
            rec[v]['min_any'] = mn; rec[v]['min_adj'] = mna
            summary.append((th, pal, v, mn, mna, sum(1 for d in pairs.values() if d < 10), sum(1 for d in pairs.values() if d < 20)))
        out['A'][f'{th}|{pal}'] = rec
        # cross-check
        fk = f"{th}|{'current' if pal == 'std' else 'safe'}"
        if fk in FS:
            f = FS[fk]
            if f['palette'] != cols: out['crosscheck'].append((fk, 'palette differs', f['palette'], cols))
            for v in V:
                for k, d in f[v]['adjacent'].items():
                    x, y = k.split('–'); mine = rec[v]['pairs'].get(f'{x}–{y}', rec[v]['pairs'].get(f'{y}–{x}'))
                    if abs(mine - d) > 0.15: out['crosscheck'].append((fk, v, k, d, mine))
                la = f[v]['lowest_any']; x, y = la[0].split('–'); mine = rec[v]['pairs'].get(f'{x}–{y}', rec[v]['pairs'].get(f'{y}–{x}'))
                if abs(mine - la[1]) > 0.15 or abs(rec[v]['min_any'][1] - la[1]) > 0.15: out['crosscheck'].append((fk, v, 'lowest_any', la, rec[v]['min_any']))
        else: out['crosscheck'].append((fk, 'not in figures_shipped.json'))
md += ['### Minimum ΔE00 per theme × palette × vision', '', '| theme | palette | vision | min any pair | min adjacent pair | pairs < 10 | pairs < 20 |', '|---|---|---|---|---|---|---|']
for th, pal, v, mn, mna, n10, n20 in summary:
    b = lambda d: f'**{d}**' if d < 10 else (f'*{d}*' if d < 20 else f'{d}')
    md.append(f'| {th} | {pal} | {v} | {mn[0]} {b(mn[1])} | {mna[0]} {b(mna[1])} | {n10} | {n20} |')
md += ['', 'Bold = under 10; italic = under 20.', '']
md += ['### All 10 pairs', '']
for th in TH:
    for pal in PAL:
        rec = out['A'][f'{th}|{pal}']
        md += [f'#### {th} · {pal} — ' + ', '.join(f'{x} {c}' for x, c in rec['colors'].items()), '', '| pair | adj | ' + ' | '.join(V) + ' |', '|---|---|' + '---|' * 4]
        for x, y in itertools.combinations(L5, 2):
            k = f'{x}–{y}'
            md.append(f"| {k} | {'●' if isadj(x, y) else ''} | " + ' | '.join((f"**{rec[v]['pairs'][k]}**" if rec[v]['pairs'][k] < 10 else (f"*{rec[v]['pairs'][k]}*" if rec[v]['pairs'][k] < 20 else str(rec[v]['pairs'][k]))) for v in V) + ' |')
        md += ['', 'Seen as: ' + '; '.join(f"{v}: " + ' '.join(rec[v]['seen_as'][x] for x in L5) for v in V[1:]), '']
md += ['### Cross-check against figures_shipped.json', '']
if not out['crosscheck']: md += ['All adjacent-pair ΔE and every lowest-any-pair figure in `figures_shipped.json` (8 theme × palette sets, 4 visions) agree with this run to ±0.15 (they are the same colours and the same math). The palettes in the file equal the computed tokens.', '']
else: md += ['Disagreements:', ''] + [f'- {c}' for c in out['crosscheck']] + ['']
# B
md += ['## B. Meaning collisions', '', '### Gold `--sel` vs each CAGED colour (ΔE00)', '', '| theme | palette | sel | ' + ' | '.join(f'vs {x}' for x in L5) + ' | min (normal / deutan / protan / tritan) |', '|---|---|---|' + '---|' * 6]
coll = []
for th in TH:
    for pal in PAL:
        sel = tk(th, pal, 'sel'); row = []; mins = []
        for v in V:
            ds = {x: round(de(sel, tk(th, pal, 'c-' + x), v), 1) for x in L5}
            out['B'][f'{th}|{pal}|sel|{v}'] = ds
            for x, d in ds.items():
                if d < 10: coll.append((th, pal, v, x, d))
            mins.append(min(ds.items(), key=lambda kv: kv[1]))
        cells = []
        for x in L5:
            cells.append(' / '.join((f"**{out['B'][f'{th}|{pal}|sel|{v}'][x]}**" if out['B'][f'{th}|{pal}|sel|{v}'][x] < 10 else str(out['B'][f'{th}|{pal}|sel|{v}'][x])) for v in V))
        md.append(f'| {th} | {pal} | {sel} | ' + ' | '.join(cells) + ' | ' + ' · '.join(f'{k} {d}' for k, d in mins) + ' |')
md += ['', 'Each cell: normal / deutan / protan / tritan. Bold = under 10.', '', '#### Gold–CAGED pairs under ΔE00 10', '']
md += [f'- {th} · {pal} · {v}: --sel vs --c-{x} = {d}' for th, pal, v, x, d in coll] or ['None.']
out['B']['collisions_under_10'] = coll
md += ['', '### `--hot` vs `--n-ct` vs `--text` (ΔE00; normal / deutan / protan / tritan / gray)', '', '| theme | hot | n-ct | text | hot–n-ct | hot–text | n-ct–text |', '|---|---|---|---|---|---|---|']
for th in TH:
    h, n, t = tk(th, 'std', 'hot'), tk(th, 'std', 'n-ct'), tk(th, 'std', 'text')
    f = lambda a, b: ' / '.join(f'{de(a, b, v):.1f}' for v in VG)
    md.append(f'| {th} | {h} | {n} | {t} | {f(h, n)} | {f(h, t)} | {f(n, t)} |')
    out['B'][f'{th}|hot'] = {'hot': h, 'n-ct': n, 'text': t}
md += ['', 'Where `--hot` equals `--n-ct`/`--text` (ΔE 0), the Modes table’s highlighted tone uses the same colour as a neutral chord-tone dot and as body text; it is a filled chip with ink text, so it is told apart by being filled (see color_only.md).', '']
# C
md += ['## C. State cues that rely on colour (ΔE00 and ΔL*)', '', 'Each cell: ΔE00 / ΔL*. gray = luminance-only rendering, so its ΔE is almost all ΔL.', '']
CUES = [('selected gold segment vs track', 'sel', 'track'), ('selected gold segment vs ctl', 'sel', 'ctl'), ('selected grey segment (ctl-hover) vs track', 'ctl-hover', 'track'),
        ('--link vs --text', 'link', 'text'), ('--n-ct vs --n-other', 'n-ct', 'n-other'), ('--muted vs --text', 'muted', 'text'), ('selected tab (--text) vs unselected (--muted)', 'text', 'muted'),
        ('active sort header (--text) vs inactive (--muted)', 'text', 'muted'), ('lit row (ctl-hover) vs row (panel)', 'ctl-hover', 'panel'), ('gold select (--sel) vs grey select (--ctl)', 'sel', 'ctl')]
md += ['| theme | cue | colours | ' + ' | '.join(VG) + ' |', '|---|---|---|' + '---|' * 5]
for th in TH:
    for name, a, b in CUES:
        A, B = tk(th, 'std', a), tk(th, 'std', b)
        vals = {v: (round(de(A, B, v), 1), round(abs(Lstar(A, v) - Lstar(B, v)), 1)) for v in VG}
        out['C'][f'{th}|{name}'] = {'a': A, 'b': B, **{v: vals[v] for v in VG}}
        md.append(f'| {th} | {name} | {A} / {B} | ' + ' | '.join((f'**{vals[v][0]}** / {vals[v][1]}' if vals[v][0] < 10 else f'{vals[v][0]} / {vals[v][1]}') for v in VG) + ' |')
json.dump(out, open(C + 'cvd.json', 'w'), indent=1, ensure_ascii=False)
open(C + 'cvd.md', 'w').write('\n'.join(md) + '\n')
print('crosscheck issues:', out['crosscheck'])
for r in summary: print(r)
print('gold collisions <10:', coll)
