"""Part 1B (non-text contrast, WCAG 1.4.11, 3:1) and Part 1C (token-pair table). Inputs: raw_nontext.json (DOM reads) and
the computed tokens in raw_crawl.json. Writes contrast_nontext.md, tokens.md, nontext.json."""
import json, re, sys, collections
sys.path.insert(0, '/home/claude/audit/scripts')
from color_lib import cr, hx, over
C = '/home/claude/audit/color/'
N = json.load(open(C + 'raw_nontext.json'))
T = json.load(open(C + 'raw_crawl.json'))['tokens']
def prgb(s):
    m = re.match(r'rgba?\(([^)]+)\)', s.strip())
    if m:
        p = [float(x) for x in re.split(r'[\s,/]+', m.group(1)) if x]; return p[:3] + [p[3] if len(p) > 3 else 1]
    m = re.match(r'color\(srgb ([^)]+)\)', s.strip()); p = [float(x) for x in re.split(r'[\s/]+', m.group(1)) if x]
    return [p[0] * 255, p[1] * 255, p[2] * 255, p[3] if len(p) > 3 else 1]
TH = ['dark', 'stage', 'light', 'contrast']
def tok(th, pal, name): return prgb(T[f'{th}|{pal}'][name])
def solid(c, under): return over(c, under) if len(c) > 3 and c[3] < 1 else c[:3]
def stops(img): return [prgb(x) for x in re.findall(r'(rgba?\([^)]*\)|color\(srgb[^)]*\))', img or '')]
L5 = 'CAGED'
res = []   # (theme, item, a, b, ratio)
def add(th, group, item, a, b, note='', alts=None):
    a3, b3 = a[:3], b[:3]; r = round(cr(a3, b3), 2)
    alts = alts or {}
    alt = {k: round(cr(x[0][:3], x[1][:3]), 2) for k, x in alts.items()}
    v = max([r] + list(alt.values()))
    res.append(dict(theme=th, group=group, item=item, a=hx(a3), b=hx(b3), ratio=r, alts=alt, verdict=v, note=note))
for th in TH:
    s = N[f'{th}|std|scale']; o = N[f'{th}|std|other']; v = N[f'{th}|std|voicing']
    board = s['neck_bg']; f0 = s['nut_cell_bg']
    g = 'Board'
    add(th, g, 'fret wire (--fret) vs board', s['fret'], board)
    add(th, g, 'string (--edge) vs board', s['string'], board)
    add(th, g, 'string vs fret-0 cell (--track)', s['string'], f0)
    add(th, g, 'nut (--nut) vs board', s['nut'], board)
    add(th, g, 'nut vs fret-0 cell (--track)', s['nut'], f0)
    add(th, g, 'inlay (--inlay) vs board', s['inlay'], board)
    add(th, g, 'fret-0 cell (--track) vs board', f0, board, 'open-string column tint')
    add(th, g, 'ruler unlit border (--line) vs board', s['ruler_unlit'], s['ruler_bg'])
    vr = N[f'{th}|std|pos5']
    if vr.get('ruler_lit'): add(th, g, 'ruler lit border (window colour) vs board', vr['ruler_lit'], vr['ruler_bg'], 'pos=5 (D)')
    if o.get('open_border'): add(th, g, 'open-square marker border (--edge) vs board', o['open_border'], board)
    mut = tok(th, 'std', 'muted'); add(th, g, 'muted label (open marker / ghost) vs string line under it', mut, s['string'], 'text crosses the string line')
    # markers
    edge = tok(th, 'std', 'dot-edge')
    for pal in ['std', 'cb']:
        for Lt in L5:
            fill = tok(th, pal, 'c-' + Lt)
            al = {'1px dot edge vs board': (solid(edge, fill), board)} if edge[3] > 0 else {}
            add(th, f'Marker fills vs board ({pal})', f'--c-{Lt} fill vs board', fill, board, '', al)
            al = {'1px dot edge vs fret-0 cell': (solid(edge, fill), f0)} if edge[3] > 0 else {}
            add(th, f'Marker fills vs board ({pal})', f'--c-{Lt} fill vs fret-0 cell (--track)', fill, f0, '', al)
    for n in ['n-ct', 'n-other']:
        fill = tok(th, 'std', n)
        add(th, 'Neutral markers', f'--{n} fill vs board', fill, board, '', {'1px dot edge vs board': (solid(edge, fill), board)} if edge[3] > 0 else {})
    ink = tok(th, 'std', 'ink')
    for pal in ['std', 'cb']:
        for Lt in L5: add(th, f'Root ink frame vs fill ({pal})', f'--ink frame vs --c-{Lt}', ink, tok(th, pal, 'c-' + Lt))
    for n in ['n-ct', 'n-other']: add(th, 'Root ink frame vs fill (neutral)', f'--ink frame vs --{n}', ink, tok(th, 'std', n))
    for pal in ['std', 'cb']:
        for Lt in L5:
            h = tok(th, pal, 'h-' + Lt)
            add(th, f'Hatch (nut substitute) ({pal})', f'--h-{Lt} stripe vs board', h, board)
            add(th, f'Hatch (nut substitute) ({pal})', f'--h-{Lt} stripe vs --c-{Lt} stripe', h, tok(th, pal, 'c-' + Lt), 'stripe-to-stripe: the hatch pattern itself')
    # tabs
    add(th, 'Tabs', 'selected tab underline (--text) vs page bg', s['tab_ul'], s['tab_bg'])
    add(th, 'Tabs', 'tab bar rule (--line) vs page bg', s['tabbar_line'], s['tab_bg'])
    if v.get('subtab_ul'):
        add(th, 'Tabs', 'selected sub-tab fill (--panel) vs page bg', v['subtab_fill'], v['subtab_out'])
        add(th, 'Tabs', 'selected sub-tab underline vs its fill', v['subtab_ul'], v['subtab_fill'])
    # controls (dedupe by kind/ctx/colours)
    seen = set()
    for st in ['scale', 'filter', 'settings', 'run', 'voicing', 'saved', 'identify']:
        for c in N[f'{th}|std|{st}']['controls']:
            if c['dis']: continue
            k = (c['kind'], c['pressed'], c['ctx'], hx(c['fill'][:3]), hx(c['out']), hx(c['border'][:3]) if c['bw'] else '')
            if k in seen: continue
            seen.add(k)
            nm = f"{c['kind']}{' (pressed)' if c['pressed']=='true' else ''} in .{c['ctx']}"
            fill = solid(c['fill'], c['out'])
            if c['bw'] > 0 and c['border'][3] > 0:
                add(th, 'Controls', nm + ': border vs surroundings', solid(c['border'], c['out']), c['out'], '', {'fill vs surroundings': (fill, c['out'])})
            else:
                if c['pressed'] == 'true':
                    add(th, 'Controls', nm + ': fill vs surroundings (border transparent)', fill, c['out'], 'pressed toggle', {'1.5px --text ring vs surroundings': (tok(th, 'std', 'text'), c['out'])})
                elif c['kind'] == 'sel.gold':
                    add(th, 'Controls', nm + ': gold fill vs surroundings (border transparent)', fill, c['out'], 'the gold Key select has no border; its boundary is the fill alone')
                else:
                    add(th, 'Controls', nm + ': fill vs surroundings (no border)', fill, c['out'], 'link-styled / borderless (Clear all; the card-wide hit button): identified by text or by the card' if c['kind'] == 'btn' else 'track: identified by the labels inside it')
        for sg in N[f'{th}|std|{st}']['segs']:
            k = ('seg', sg['chk'], sg['ctx'], hx(sg['fill'][:3]) if sg['fill'][3] else 'transparent', hx(sg['track']), sg['dis'])
            if k in seen: continue
            seen.add(k)
            if sg['chk'] == 'true':
                fill = sg['fill']; kind = 'gold' if hx(fill[:3]) == hx(tok(th, 'std', 'sel')[:3]) else ('position' if any(hx(fill[:3]) == hx(tok(th, p, 'c-' + Lt)[:3]) for p in ['std', 'cb'] for Lt in L5) else 'grey')
                add(th, 'Segmented', f'selected segment ({kind}): fill vs track, .{sg["ctx"]}', fill, sg['track'], 'state also shown by 1.5px --text ring and bold label', {'ring vs track': (tok(th, 'std', 'text'), sg['track'])})
            elif not sg['dis']:
                add(th, 'Segmented', f'unselected segment (transparent) vs track, .{sg["ctx"]}', sg['track'], sg['track'], 'no fill/boundary: identified by its label only')
    # swatches
    seen = set()
    for st in ['run', 'voicing', 'voicing_rows']:
        for pal in ['std', 'cb']:
            for w in N[f'{th}|{pal}|{st}']['sw']:
                cols = [w['fill']] if w['fill'][3] > 0 else stops(w['img'])
                for col in cols:
                    k = (w['kind'], hx(col[:3]), hx(w['out']))
                    if k in seen: continue
                    seen.add(k)
                    add(th, f'Swatches', f".{w['kind']} {hx(col[:3])} vs its chip/row ({pal})", col, w['out'])
    # lit rings
    seen = set()
    for st in ['run', 'voicing', 'identify', 'voicing_rows']:
        for cd in N[f'{th}|std|{st}']['cards']:
            m = re.match(r'(rgba?\([^)]*\))', cd['shadow'] or '')
            if not m: continue
            ring = prgb(m.group(1)); k = (cd['kind'], hx(cd['fill']), hx(cd['out']))
            if k in seen: continue
            seen.add(k)
            add(th, 'Lit card / chosen row / chip', f"{cd['kind']}: 1.5px ring vs outside", ring, cd['out'], '', {'ring vs own fill': (ring, cd['fill']), 'fill vs outside': (cd['fill'], cd['out'])})
    # focus ring
    link = tok(th, 'std', 'link')
    for sname in ['bg', 'panel', 'panel2', 'track', 'ctl', 'ctl-hover']:  # offset 2px: the ring sits on the surface around the control, not on the control's own fill
        add(th, 'Focus ring (--link, 2px, offset 2px)', f'--link vs --{sname}', link, tok(th, 'std', sname))
json.dump(res, open(C + 'nontext.json', 'w'), indent=1)
# markdown
out = ['# Non-text contrast (WCAG 2.x 1.4.11, 3:1) — Fretboard Trainer v0.57', '',
       'Method: colours read from the DOM with getComputedStyle in headless Chrome (Linux), per theme; board = computed background of `.neck` (it is `--panel2` in every theme), fret-0 cell = computed `--track`. '
       'Backgrounds behind controls are the composited ancestor backgrounds. Swatches and rings read from the chosen-run, Voicing card and row views. Ratios below 3:1 are **bold** with ✗. '
       'Limits: WCAG 1.4.11 asks for 3:1 for the parts of a control or graphic *needed to identify it*; a part under 3:1 is not a failure where another part (label, fill or ring) carries the identification — the note column says where that applies. '
       'Inactive controls are exempt and skipped. Hover states not measured. Palette `std` = Standard CAGED, `cb` = Color-safe.', '']
for th in TH:
    a = [r for r in res if r['theme'] == th]
    out += ['', f'## {th}', '']
    fails = [r for r in a if r['verdict'] < 3]
    out += [f'Under 3:1: {len(fails)} of {len(a)} measured pairs.', '']
    grp = collections.OrderedDict()
    for r in a: grp.setdefault(r['group'], []).append(r)
    for gname, rs in grp.items():
        out += [f'### {gname}', '', '| item | a | b | ratio | other cue(s) | best (verdict) | note |', '|---|---|---|---|---|---|---|']
        for r in rs: out.append(f"| {r['item']} | {r['a']} | {r['b']} | {r['ratio']:.2f} | {'; '.join(f'{k} {v:.2f}' for k, v in r['alts'].items())} | {'**%.2f ✗**' % r['verdict'] if r['verdict'] < 3 else '%.2f' % r['verdict']} | {r['note']} |")
        out.append('')
open(C + 'contrast_nontext.md', 'w').write('\n'.join(out) + '\n')
for th in TH:
    print('##', th); [print('  ', r['group'], '|', r['item'], r['verdict']) for r in res if r['theme'] == th and r['verdict'] < 3]

# ---- tokens.md (Part 1C)
P = [('text', 'bg'), ('text', 'panel'), ('text', 'panel2'), ('muted', 'bg'), ('muted', 'panel'), ('muted', 'panel2'), ('muted', 'track'), ('link', 'bg'), ('link', 'panel'),
     ('on-sel', 'sel')] + [('ink', 'c-' + x) for x in L5] + [('ink', 'cb:c-' + x) for x in L5] + [('ink', 'n-ct'), ('ink', 'n-other'), ('ink', 'hot'), ('text', 'ctl'), ('text', 'ctl-hover'),
     ('edge', 'bg'), ('edge', 'panel'), ('line', 'bg'), ('fret', 'panel2'), ('inlay', 'panel2')]
tl = ['# Token-pair contrast table (Part 1C) — WCAG 2.x ratios', '', 'Values are the browser’s computed token values (getComputedStyle on `var(--token)`), per theme; `cb:` = with the Color-safe palette on. '
      'Board = `--panel2` (the computed `.neck` background in every theme), so fret/board and inlay/board use `--panel2`. Stage has no CAGED values of its own and inherits Dark’s. Targets: text 4.5:1 (large 3:1), non-text 3:1.', '',
      '| pair | ' + ' | '.join(TH) + ' |', '|---|' + '---|' * len(TH)]
TOKROWS = {}
for a, b in P:
    cells = []
    for th in TH:
        pal = 'cb' if b.startswith('cb:') else 'std'; bn = b.replace('cb:', '')
        A, B = tok(th, pal, a), tok(th, pal, bn); r = cr(A[:3], B[:3]); TOKROWS[(a, b, th)] = r
        need = 3 if a in ('edge', 'line', 'fret', 'inlay') else 4.5
        cells.append(f"{'**' if r < need else ''}{r:.2f}{'** ✗' if r < need else ''} <sub>{hx(A)}/{hx(B)}</sub>")
    tl.append(f'| {a} / {b} | ' + ' | '.join(cells) + ' |')
tl += ['', 'Rows edge/line/fret/inlay are judged at 3:1 (non-text); the rest at 4.5:1. ✗ = under target. `--line` and `--inlay` are decorative dividers / board ornaments; whether they must meet 3:1 depends on whether they are needed to understand the content (see contrast_nontext.md).',
       '', '## Hatch (nut substitute) stripes and ink labels', '', '| pair | ' + ' | '.join(TH) + ' |', '|---|' + '---|' * len(TH)]
for pal in ['std', 'cb']:
    for x in L5:
        tl.append(f'| ink / h-{x} ({pal}) | ' + ' | '.join(f"{cr(tok(th, pal, 'ink')[:3], tok(th, pal, 'h-' + x)[:3]):.2f} <sub>{hx(tok(th, pal, 'h-' + x))}</sub>" for th in TH) + ' |')
tl += ['', '## Theme tokens as computed', '', '| token | ' + ' | '.join(TH) + ' |', '|---|' + '---|' * len(TH)]
for k in T['dark|std']:
    if k.startswith('_'): continue
    tl.append(f'| --{k} | ' + ' | '.join(hx(tok(th, 'std', k)) + ('' if tok(th, 'std', k)[3] == 1 else f' α{tok(th,"std",k)[3]:.2f}') for th in TH) + ' |')
for k in ['c-C', 'c-A', 'c-G', 'c-E', 'c-D', 'h-C', 'h-A', 'h-G', 'h-E', 'h-D']:
    tl.append(f'| --{k} (cb) | ' + ' | '.join(hx(tok(th, 'cb', k)) for th in TH) + ' |')
open(C + 'tokens.md', 'w').write('\n'.join(tl) + '\n')
