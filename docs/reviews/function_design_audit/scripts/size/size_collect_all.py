"""Collect raw measurements: every size x view (dark theme, first-run neck size), plus extra states for touch.
Writes /home/claude/audit/size/raw/<size>__<view>.json and screenshots."""
import sys, json, os
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_common import *
from playwright.sync_api import sync_playwright
JS = open('/home/claude/audit/scripts/size/size_collect.js').read()
OUT = '/home/claude/audit/size/raw'; os.makedirs(OUT, exist_ok=True); os.makedirs(OUT + '/shots', exist_ok=True)

def platform_fonts(page, cdp, texts):
    """Ask Chrome which platform font(s) rendered a sample node of each distinct family/weight/style."""
    doc = cdp.send('DOM.getDocument', {'depth': -1})
    root = doc['root']['nodeId']
    seen = {}
    for t in texts:
        k = (t['family'], t['weight'])
        if k in seen: continue
        try:
            nid = cdp.send('DOM.querySelector', {'nodeId': root, 'selector': f'[data-audit-id="{t["id"]}"]'})['nodeId']
            pf = cdp.send('CSS.getPlatformFontsForNode', {'nodeId': nid})['fonts']
            seen[k] = {'family': t['family'], 'weight': t['weight'], 'sample': t['text'][:30], 'fonts': pf}
        except Exception as e:
            seen[k] = {'error': str(e)}
    return list(seen.values())

def extra(page, name):
    if name == 'pick':
        page.goto(BASE + '/?more=1'); page.wait_for_selector('.head'); page.wait_for_timeout(500)
        page.locator('[aria-label="Highlight"] [role=radio]', has_text='Pick').first.click(); page.wait_for_timeout(300)
        page.evaluate('window.scrollTo(0,0)')
    if name == 'fullneck':
        page.goto(BASE + '/?range=0-21'); page.wait_for_selector('.head'); page.wait_for_timeout(500)

sizes = sys.argv[1].split(',') if len(sys.argv) > 1 else list(SIZES)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for size in sizes:
        views = list(VIEWS) + (['pick', 'fullneck'] if SIZES[size].get('has_touch') else [])
        for v in views:
            ctx = new_context(b, size); pg = ctx.new_page()
            if isinstance(v, int): goto_view(pg, v)
            else: extra(pg, v)
            d = pg.evaluate(JS)
            d['size'] = size; d['view'] = v
            d['neckSizeStored'] = pg.evaluate("localStorage.getItem('ft:neck')")
            d['frets'] = pg.evaluate("(()=>{const s=[...document.querySelectorAll('select')].find(s=>s.closest('[aria-label=Frets]'));return s?s.options[s.selectedIndex].text:null})()")
            d['fretsVisibleWindow'] = pg.evaluate("(()=>{const f=[...document.querySelectorAll('.neck [data-fret]')].map(e=>+e.dataset.fret);return f.length?[Math.min(...f),Math.max(...f)]:null})()")
            if size in ('phone-portrait', 'laptop', 'projector') and isinstance(v, int):
                cdp = ctx.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable')
                d['platformFonts'] = platform_fonts(pg, cdp, d['texts'])
            pg.screenshot(path=f'{OUT}/shots/{size}__{v}.png')
            json.dump(d, open(f'{OUT}/{size}__{v}.json', 'w'))
            print(size, v, len(d['texts']), len(d['targets']), d['coarse'], d['frets'], d['fretsVisibleWindow'], flush=True)
            ctx.close()
    b.close()
