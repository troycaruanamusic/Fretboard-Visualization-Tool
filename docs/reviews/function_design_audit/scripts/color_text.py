"""Part 1A: WCAG 2.x text contrast from the crawl (raw_crawl.json). Effective background = the element's ancestors'
background colours (and gradient stops: every stop is a candidate, the worst is reported) composited root -> element in
sRGB, each layer's alpha multiplied by the cumulative opacity at that node; text colour composited over each candidate."""
import json, collections, sys
sys.path.insert(0, '/home/claude/audit/scripts')
from color_lib import cr, hx, over
D = json.load(open('/home/claude/audit/color/raw_crawl.json'))
def prgb(s):
    import re
    s = s.strip()
    m = re.match(r'rgba?\(([^)]+)\)', s)
    if m:
        p = [float(x) for x in re.split(r'[\s,/]+', m.group(1)) if x]; return p[:3] + [p[3] if len(p) > 3 else 1]
    m = re.match(r'color\(srgb ([^)]+)\)', s)
    p = [float(x) for x in re.split(r'[\s/]+', m.group(1)) if x]; return [p[0]*255, p[1]*255, p[2]*255, p[3] if len(p) > 3 else 1]
TOKNAME = {}
for k, toks in D['tokens'].items():
    m = collections.defaultdict(list)
    for t, v in toks.items():
        if t.startswith('_'): continue
        c = prgb(v)
        if c[3] == 1: m[hx(c)].append(t)
    TOKNAME[k] = m
PREF = ['bg','panel','panel2','track','ctl','ctl-hover','text','muted','ink','sel','on-sel','link','edge','line','hot','n-ct','n-other',
        'c-C','c-A','c-G','c-E','c-D','h-C','h-A','h-G','h-E','h-D','nut','fret','inlay']
def tname(key, h):
    ts = TOKNAME[key].get(h, [])
    for p in PREF:
        if p in ts: return '--' + p + ('' if len(ts) == 1 else '(=' + ','.join('--' + t for t in ts if t != p) + ')')
    return h

def eff_bgs(layers):
    cands = [[255, 255, 255]]
    for L in layers:
        nxt = cands
        if L['bc'] and L['bc'][3] > 0:
            c = list(L['bc']); c[3] *= L['op']; nxt = [over(c, b) for b in nxt]
        if L['st']:
            new = []
            for s in L['st']:
                if not s: continue
                c = list(s); c[3] *= L['op']; new += [over(c, b) for b in nxt]
            nxt = new or nxt
        # de-duplicate
        seen = {}; [seen.setdefault(hx(b), b) for b in nxt]; cands = list(seen.values())
    return cands

def role(it, key, bgn, fgn):
    f = it['flags']; c = it['cls'].split('.') if it['cls'] else []; land = it['land']; pc = it['pcls']
    where = ''
    if f['tile']:
        board = 'Identify tap board' if land in ('itb',) or 'itb' in pc else ('mini neck' if 'mn-c' in pc else 'neck')
        if bgn.startswith('--panel2') or bgn.startswith('--track') or bgn.startswith('--panel'):
            return f"muted label on open (secondary/filtered) marker{' (root)' if f['root'] else ''} [{board}]"
        if bgn.startswith('#') and len(it.get('_stops', [])) > 1:
            return f"marker label on split/hatch fill{' (root)' if f['root'] else ''} [{board}]"
        return f"marker label on {bgn.split('(')[0]} fill{' (root)' if f['root'] else ''} [{board}]"
    if f['ruler']: return 'position ruler label (' + ('lit' if f['rulerOn'] else 'unlit') + ')'
    if f['inFc']: return 'chromatic / ghost note label on board (no marker)'
    if 'tab' in c: return ('sub-tab' if 'sub' in pc else 'tab') + (' (selected)' if f['sel'] == 'true' else ' (unselected)')
    if 'seg' in c:
        if f['dis']: return 'disabled segment'
        if f['chk'] == 'true':
            if fgn.startswith('--on-sel'): return 'selected segment (gold)'
            if fgn.startswith('--ink'): return f'selected position segment on {bgn.split("(")[0]}'
            return 'selected segment (grey)'
        return 'segment (unselected)'
    if 'cap' in c: return '.cap caption'
    if 'vdesc' in c: return 'view description (.vdesc)'
    if 'fdesc' in c: return 'Filter description (.fdesc)'
    if 'atag' in c: return 'atag (.pyours, gold)' if 'pyours' in c else 'atag'
    if 'psort' in c: return 'list sort header ' + ('(active)' if 'on' in c else '(inactive)')
    if 'sel' in c: return 'gold select (Key)' if 'gold' in c else 'select'
    if 'itb-badge' in c: return 'Identify string badge'
    if 'stepval' in c: return 'stepper value'
    if 'clearall' in c: return 'Clear all link'
    if 'btn' in c: return 'button' + (' (disabled)' if f['dis'] else '') + (' (pressed)' if f['pr'] == 'true' else '')
    if 'chip' in c: return 'chip' + (' (disabled)' if f['dis'] else '')
    if it['land'] == 'striptrack': return 'In key strip cell text' + (' (form name, muted)' if it['size'] == 11 else '')
    if 'tone' in c: return 'Modes tone' + (' (hot)' if f['hot'] else '')
    if it['tag'] == 'small' and 'tone' in pc: return 'Modes tone degree' + (' (hot)' if f['hot'] else '')
    if f['fretnum']: return 'fret number' + (' (marker fret, bold)' if it['weight'] >= 700 else '')
    if 'rowlab' in c: return 'row label (.rowlab)'
    if 'text-muted' in c: return f'muted text (.text-muted) in .{land}'
    if 'text-link' in c or 'underline' in it['cls']: return 'link'
    if f['dis']: return f'disabled {it["tag"]} in .{land}'
    return f"{it['tag']}{'.' + it['cls'] if it['cls'] else ''} in .{land or 'page'}"

def main():
    rows = {}
    for it in D['items']:
        key = f"{it['theme']}|{it['pal']}"
        bgs = eff_bgs(it['layers'])
        stops = [s for L in it['layers'] for s in (L['st'] or [])]
        it['_stops'] = stops
        worst = None
        for b in bgs:
            fg = over(it['fg'][:3] + [it['fg'][3] * it['op']], b)
            r = cr(fg, b)
            if worst is None or r < worst[0]: worst = (r, hx(fg), hx(b))
        r, fgh, bgh = worst
        bgn = tname(key, bgh); fgn = tname(key, fgh)
        if len(bgs) > 1: bgn_disp = bgn + f' (worst of {len(bgs)} stops: ' + ', '.join(tname(key, hx(b)) for b in bgs) + ')'
        else: bgn_disp = bgn
        rl = role(it, key, bgn, fgn)
        large = it['size'] >= 24 or (it['size'] >= 18.66 and it['weight'] >= 700)
        thr = 3.0 if large else 4.5
        sig = (it['theme'], it['pal'], rl, it['tag'] + '.' + it['cls'], fgh, bgh, it['size'], it['weight'])
        if sig not in rows:
            rows[sig] = dict(theme=it['theme'], pal=it['pal'], role=rl, sel=it['tag'] + ('.' + it['cls'] if it['cls'] else ''), land=it['land'],
                             fg=fgh, fg_tok=fgn, bg=bgh, bg_tok=bgn_disp, size=it['size'], weight=it['weight'], large=large,
                             ratio=round(r, 2), thr=thr, passes=r >= thr, exempt='disabled' if it['flags']['dis'] else '',
                             states=set(), sample=it['txt'], n=0)
        rows[sig]['states'].add(it['state']); rows[sig]['n'] += 1
    out = []
    for v in rows.values(): v['states'] = sorted(v['states']); out.append(v)
    # Merge palettes where identical (std/cb give the same pair for non-CAGED text)
    merged = {}
    for v in out:
        k = (v['theme'], v['role'], v['sel'], v['fg'], v['bg'], v['size'], v['weight'])
        if k in merged: merged[k]['pal'] = 'std+cb'; merged[k]['states'] = sorted(set(merged[k]['states']) | set(v['states'])); merged[k]['n'] += v['n']
        else: merged[k] = dict(v)
    out = sorted(merged.values(), key=lambda v: (v['theme'], v['ratio']))
    json.dump(out, open('/home/claude/audit/color/contrast_text.json', 'w'), indent=1, ensure_ascii=False)
    # Markdown
    TH = ['dark', 'stage', 'light', 'contrast']
    L = ['# Text contrast (WCAG 2.x 1.4.3) — Fretboard Trainer v0.57', '',
         'Method: headless Google Chrome (Linux) via Playwright at 1366×768; every visible element with its own text node (plus select/input values) in 19 states '
         '(Scale default, pos=all, pos=2, Filter open, list=pos, dots=neutral (+pos=all), other=shown, labels=name, a chosen run, Chord voicing cards/rows/all/inkey, '
         'Identify with an open C shape, Modes with a row opened, Settings, Saved, Help) × 4 themes × 2 palettes (Standard, Color-safe `cb`). Colours are the browser’s computed values. '
         'Effective background = ancestors’ background colours and gradient stops composited in sRGB with cumulative opacity; for gradients (split markers, hatch) each stop is a candidate and the worst is reported. '
         'Thresholds: 4.5:1; 3:1 for large text (≥24 px, or ≥18.66 px and weight ≥700). De-duplicated by (role, selector, fg, bg, size, weight); “std+cb” = identical in both palettes.', '',
         'Limits: fonts are the Linux system-ui fallback, not a phone’s; anti-aliasing not modelled; text over thin lines (strings under open-marker / ghost labels) is measured against the cell background only (see contrast_nontext.md for label-vs-string); '
         'hover/focus states not crawled; overlapping non-ancestor layers (e.g. a sticky board over content) are not modelled. Disabled controls are listed but marked exempt (WCAG 1.4.3 exempts inactive components).', '']
    L += ['## Summary', '', '| Theme | distinct pairs | failing (non-exempt) | failing (disabled, exempt) |', '|---|---|---|---|']
    for t in TH:
        a = [v for v in out if v['theme'] == t]
        L.append(f"| {t} | {len(a)} | {sum(1 for v in a if not v['passes'] and not v['exempt'])} | {sum(1 for v in a if not v['passes'] and v['exempt'])} |")
    hdr = '| Role | fg | bg | ratio | need | size/wt | palette | states | sample |\n|---|---|---|---|---|---|---|---|---|'
    fmt = lambda v: f"| {v['role']}{' — EXEMPT (disabled)' if v['exempt'] else ''} | {v['fg']} {v['fg_tok']} | {v['bg']} {v['bg_tok']} | **{v['ratio']}** | {v['thr']} | {v['size']:g}px/{v['weight']} | {v['pal']} | {', '.join(v['states'][:4])}{'…' if len(v['states'])>4 else ''} | {v['sample'][:18]} |"
    for t in TH:
        a = [v for v in out if v['theme'] == t]
        L += ['', f'## {t}', '', '### Failures', '']
        fl = [v for v in a if not v['passes']]
        L += [hdr] + [fmt(v) for v in fl] if fl else ['None.']
        # lowest passing: grouped by colour pair + size/weight (roles joined), 12 groups
        grp = {}
        for v in [v for v in a if v['passes']]:
            k = (v['fg'], v['bg'], v['size'], v['weight'])
            if k not in grp: grp[k] = dict(v, roles=[v['role']], pals={v['pal']}, st=set(v['states']))
            else:
                g = grp[k]; g['st'] |= set(v['states']); g['pals'].add(v['pal'])
                if v['role'] not in g['roles']: g['roles'].append(v['role'])
        low = sorted(grp.values(), key=lambda g: g['ratio'])[:12]
        L += ['', '### 12 lowest passing pairs (grouped by fg/bg/size/weight; roles joined)', '', hdr]
        for g in low:
            g2 = dict(g, role='; '.join(g['roles'][:4]) + (f' (+{len(g["roles"])-4} more)' if len(g['roles']) > 4 else ''), pal='+'.join(sorted(g['pals'])), states=sorted(g['st']))
            L.append(fmt(g2))
    open('/home/claude/audit/color/contrast_text.md', 'w').write('\n'.join(L) + '\n')
    for t in TH:
        fl = [v for v in out if v['theme'] == t and not v['passes']]
        print(t, len(fl), 'fails;', sum(1 for v in fl if not v['exempt']), 'non-exempt')
main()
