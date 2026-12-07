"""Part 4: first-screen density for 15 views x 6 sizes, from raw collections; plus the reading-order list of what sits
above the neck on the default phone view (live page)."""
import json, collections, sys
import numpy as np
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_roles import target_role
from size_common import *
RAW = '/home/claude/audit/size/raw'; OUT = '/home/claude/audit/size'
NECKISH = ('neck fret cell', 'Identify tap cell', 'neck marker button')
def clip(r, VW, VH, ymax=None):
    x, y, w, h = r; y2 = y + h if ymax is None else min(y + h, ymax)
    return max(0, int(round(x))), max(0, int(round(y))), min(VW, int(round(x + w))), min(VH, int(round(y2)))
table = {}
PAIRS = [(s, v) for s in SIZES for v in VIEWS] + [('phone-landscape', '1_asloaded')]
for s, v in PAIRS:
        d = json.load(open(f'{RAW}/{s}__{v}.json')); VW, VH = d['VW'], d['VH']; VA = VW * VH
        neck = next((n for n in d['necks'] if 'neck' in n['cls'].split()), None)
        nt = neck['rect'][1] if neck else None; nb = neck['rect'][1] + neck['rect'][3] if neck else None
        ctl = [t for t in d['targets'] if t['first'] and not t['anc']]
        neckctl = [t for t in ctl if target_role(t).startswith(NECKISH)]
        other = [t for t in ctl if not target_role(t).startswith(NECKISH)]
        txt = [t for t in d['texts'] if t['first']]
        in_neck = lambda t: any(('neck' in x.split('.')) or x.startswith('div.neck') for x in t['path'])
        styles = {(round(t['size'], 2), t['weight'], t['color']) for t in txt}
        fills = collections.Counter(f['bg'] for f in d['fills'] if f['bg']); grads = {f['img'] for f in d['fills'] if f['img']}
        # areas (raster masks)
        m_neck = np.zeros((VH, VW), bool); m_above = np.zeros((VH, VW), bool); m_below = np.zeros((VH, VW), bool)
        if neck:
            x1, y1, x2, y2 = clip(neck['rect'], VW, VH); m_neck[y1:y2, x1:x2] = True
        reg = d['regions']; boxes = [reg[k] for k in ('head', 'tabbar', 'subtab', 'vdesc', 'bmore') if reg.get(k)] + reg.get('bars', [])
        if reg.get('sumrow') and neck and reg['sumrow'][1] < nt: boxes.append(reg['sumrow'])
        lim = nt if neck else None
        for b in boxes:
            x1, y1, x2, y2 = clip(b, VW, VH, lim); 
            if y2 > y1: m_above[y1:y2, x1:x2] = True
        # content below the neck (or below the controls when no neck): the page's content column down to the page end
        top = int(round(nb)) if neck else (int(m_above.any(axis=1).nonzero()[0].max()) + 1 if m_above.any() else 0)
        bottom = min(VH, d['scrollH'])
        if top < bottom: m_below[max(0, top):bottom, 16:VW - 16] = True
        m_below &= ~m_neck & ~m_above
        # rows of controls above the neck
        rows = []
        if neck:
            ab = sorted([t for t in other if t['rect'][1] + t['rect'][3] <= nt + 1], key=lambda t: t['rect'][1])
            for t in ab:
                y1, y2 = t['rect'][1], t['rect'][1] + t['rect'][3]
                if rows and y1 < rows[-1][1] - 2: rows[-1][1] = max(rows[-1][1], y2); rows[-1][2] += 1
                else: rows.append([y1, y2, 1])
        table[f'{s}|{v}'] = {'size': s, 'view': v, 'name': VIEWS[v][0] if v in VIEWS else 'Scale (default), as loaded: the app scrolls the neck block to the top on a bare address under 500 px tall', 'controls_first_screen': len(other), 'neck_tap_cells_first_screen': len(neckctl),
            'controls_above_neck': sum(r[2] for r in rows) if neck else None, 'rows_of_controls_above_neck': len(rows) if neck else None,
            'text_items': len(txt), 'text_items_in_neck': sum(1 for t in txt if in_neck(t)), 'words': sum(t['words'] for t in txt),
            'words_outside_neck': sum(t['words'] for t in txt if not in_neck(t)),
            'text_styles_size_weight_color': len(styles), 'fill_colors': len(fills), 'gradient_fills': len(grads),
            'area_neck_pct': round(100 * m_neck.sum() / VA, 1), 'area_controls_above_pct': round(100 * m_above.sum() / VA, 1), 'area_content_below_pct': round(100 * m_below.sum() / VA, 1),
            'neck_top_pct': round(100 * nt / VH, 1) if neck else None, 'neck_top_px': round(nt) if neck else None, 'neck_bottom_px': round(nb) if neck else None,
            'neck_fully_in_first_screen': (nb <= VH and nt >= 0) if neck else None, 'page_height': d['scrollH']}
# Reading order above the neck, default view, phone portrait (live)
from playwright.sync_api import sync_playwright
LIST = r"""() => {
  const neck = document.querySelector('.neck'); const nt = neck.getBoundingClientRect().top;
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const out = []; const seen = new Set();
  const els = [...document.querySelectorAll('h1, .tab, .vdesc, button, select, [role=radiogroup], .cap, [data-summary]')].filter(vis).filter(e => e.getBoundingClientRect().bottom <= nt + 1);
  for (const e of els) {
    if (seen.has(e)) continue;
    const r = e.getBoundingClientRect(); const row = { y: Math.round(r.top), x: Math.round(r.left), w: Math.round(r.width), h: Math.round(r.height) };
    if (e.matches('[role=radiogroup]')) { const rs = [...e.querySelectorAll('[role=radio]')]; rs.forEach(x => seen.add(x));
      const cap = e.closest('.bgrp') && e.closest('.bgrp').querySelector('.cap');
      out.push({ ...row, kind: `radio group (${rs.length} options)`, caption: cap ? cap.textContent : e.getAttribute('aria-label'), value: (rs.find(x => x.getAttribute('aria-checked') === 'true') || {}).textContent || '', options: rs.map(x => x.textContent).join(' | ') }); continue; }
    if (e.matches('select')) { const cap = e.closest('.bgrp') && e.closest('.bgrp').querySelector('.cap'); out.push({ ...row, kind: `select (${e.options.length} options)`, caption: cap ? cap.textContent : e.getAttribute('aria-label'), value: e.options[e.selectedIndex].text }); continue; }
    if (e.matches('.cap')) continue;
    if (e.matches('button')) { const cap = e.closest('.bgrp') && e.closest('.bgrp').querySelector('.cap'); out.push({ ...row, kind: e.matches('.tab') ? 'tab' : 'button', caption: cap ? cap.textContent : '', value: (e.textContent || '').trim() || e.getAttribute('aria-label'), aria: e.getAttribute('aria-label'), selected: e.getAttribute('aria-selected'), disabled: e.disabled }); continue; }
    out.push({ ...row, kind: e.tagName.toLowerCase() + (e.className ? '.' + e.className.split(' ')[0] : ''), caption: '', value: e.textContent.trim() });
  }
  out.sort((a, b) => (a.y - b.y) || (a.x - b.x));
  return { neckTop: nt, items: out };
}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); ctx = new_context(b, 'phone-portrait'); pg = ctx.new_page(); goto_view(pg, 1)
    order = pg.evaluate(LIST); b.close()
res = {'method': 'First screen = viewport at scroll 0 (the app may auto-scroll at short heights; values are as the page stands after load). Controls = interactive elements (see touch.json) whose box, clipped by scroll containers, intersects the viewport; elements inside a clickable ancestor are not counted twice; neck/tap cells counted separately. Text items = elements owning a visible text node. Styles = distinct size x weight x color. Fill colors = distinct non-transparent background-color among elements > 8x8 px on screen (gradients counted separately). Areas from pixel masks: (a) the .neck scroll box; (b) union of head, tab bars, .vdesc, .bar rows, Filter panel and summary row above the neck; (c) the content column (viewport width minus 16 px each side) from the neck bottom (or controls bottom) to the end of the page or viewport. Rows above the neck = vertical clusters of control boxes.',
       'table': table, 'default_phone_above_neck': order}
json.dump(res, open(f'{OUT}/density.json', 'w'), indent=1)
for k, r in table.items():
    print(f"{k:22} ctl {r['controls_first_screen']:3} neckcells {r['neck_tap_cells_first_screen']:3} above {r['controls_above_neck']} rows {r['rows_of_controls_above_neck']} txt {r['text_items']:3} w {r['words']:4} sty {r['text_styles_size_weight_color']:2} fills {r['fill_colors']:2}/{r['gradient_fills']} A {r['area_neck_pct']}/{r['area_controls_above_pct']}/{r['area_content_below_pct']} top {r['neck_top_pct']}")
for it in order['items']: print(it)
