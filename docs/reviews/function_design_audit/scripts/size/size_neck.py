"""Neck measurements per neck size (XS-XL) x screen x Frets: label font sizes, tile sizes, tap-cell boxes; and the cap/digit
height ratio of the font Chrome resolves (canvas measureText)."""
import sys, json
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_common import *
from playwright.sync_api import sync_playwright
OUT = '/home/claude/audit/size/raw/neck.json'
JS = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const neck = [...document.querySelectorAll('.neck')].find(vis); if (!neck) return null;
  const rp = el => { const k = Object.keys(el).find(k => k.startsWith('__reactProps')); return k ? el[k] : null; };
  const fc = [...neck.querySelectorAll('.fc')];
  const cells = fc.map(e => { const r = e.getBoundingClientRect(); return { w: r.width, h: r.height, f: null, tap: !!(rp(e) && rp(e).onClick), x: r.left }; });
  const tiles = [...neck.querySelectorAll('.tile')].map(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return { w: r.width, h: r.height, fs: parseFloat(s.fontSize), fw: s.fontWeight, t: e.textContent }; });
  const grid = neck.querySelector('.grid');
  const kids = grid ? [...grid.children] : [];
  const strLab = [...grid.querySelectorAll(':scope > .contents > div:first-child')].map(e => { const s = getComputedStyle(e); const r = e.getBoundingClientRect(); return { fs: parseFloat(s.fontSize), fw: s.fontWeight, w: r.width, t: e.textContent }; });
  const fretNum = kids.filter(e => e.classList.contains('text-xs') && !e.dataset.ruler && /^\d+$/.test(e.textContent)).map(e => { const s = getComputedStyle(e); return { fs: parseFloat(s.fontSize), fw: s.fontWeight, t: e.textContent }; });
  const ruler = [...grid.querySelectorAll('[data-ruler] span')].map(e => { const s = getComputedStyle(e); return { fs: parseFloat(s.fontSize), fw: s.fontWeight, t: e.textContent }; });
  const nr = neck.getBoundingClientRect();
  const vw = innerWidth;
  const visCells = cells.filter(c => c.x + c.w > Math.max(0, nr.left) && c.x < Math.min(vw, nr.right));
  return { neckRect: [nr.left, nr.top, nr.width, nr.height], scrollW: neck.scrollWidth, clientW: neck.clientWidth,
    cellW: { min: Math.min(...cells.map(c => c.w)), max: Math.max(...cells.map(c => c.w)), open: cells[0] && cells[0].w }, cellH: cells[0] && cells[0].h,
    tapCells: cells.filter(c => c.tap).length, cells: cells.length, cellWidths: cells.slice(0, 22).map(c => +c.w.toFixed(1)),
    visibleCellsInViewport: visCells.length / 6,
    tileSizes: [...new Set(tiles.map(t => t.w))].sort((a,b)=>a-b), tileFont: [...new Set(tiles.map(t => t.fs + '/' + t.fw))],
    strLab: strLab[0], fretNum: [...new Set(fretNum.map(f => f.fs + '/' + f.fw))], ruler: [...new Set(ruler.map(f => f.fs + '/' + f.fw))],
    frets: (() => { const s = [...document.querySelectorAll('select')].find(s => s.closest('[aria-label=Frets]')); return s ? s.options[s.selectedIndex].text : null; })() };
}"""
CAP = r"""() => {
  const fam = getComputedStyle(document.body).fontFamily; const c = document.createElement('canvas').getContext('2d'); const o = {};
  for (const w of [400, 500, 600, 700, 800]) { c.font = `${w} 100px ${fam}`; const m = (ch) => { const t = c.measureText(ch); return +(t.actualBoundingBoxAscent / 100).toFixed(4); };
    o[w] = { H: m('H'), digits: Math.max(...'0123456789'.split('').map(m)), d3: m('3'), x: m('x'), R: m('R') }; }
  return { family: fam, ratios: o };
}"""
res = {'runs': []}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    ctx = new_context(b, 'laptop'); pg = ctx.new_page(); pg.goto(BASE + '/'); pg.wait_for_selector('.head'); pg.wait_for_timeout(500)
    res['cap'] = pg.evaluate(CAP); ctx.close()
    # first-run picks (no ft:neck)
    for size in SIZES:
        for q in ['/', '/?range=0-21']:
            for neck in [None, 'XS', 'S', 'M', 'L', 'XL']:
                ctx = new_context(b, size, neck=neck); pg = ctx.new_page(); pg.goto(BASE + q); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                d = pg.evaluate(JS); d.update(size=size, q=q, neck=neck or 'first-run')
                if neck is None:
                    t = max(d['tileSizes']) if d['tileSizes'] else None
                    d['firstRunSize'] = {20: 'XS', 23: 'S', 26: 'M', 30: 'L', 34: 'XL'}.get(round(t)) if t else None
                res['runs'].append(d); ctx.close()
                print(size, q, neck, d.get('firstRunSize'), d['frets'], d['tileSizes'], d['tileFont'], d['cellW'], d['cellH'], d['strLab'] and d['strLab']['fs'], d['fretNum'], d['ruler'], round(d['visibleCellsInViewport'],1), flush=True)
    b.close()
json.dump(res, open(OUT, 'w'), indent=1)
print(res['cap'])
