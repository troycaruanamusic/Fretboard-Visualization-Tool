"""Crawl the served app (http://localhost:8772) in headless Chrome: per theme x palette x state, collect every visible
text element (collect.js) and the theme tokens as computed by the browser. Writes /home/claude/audit/color/raw_crawl.json."""
import json, sys, time
from playwright.sync_api import sync_playwright
BASE = 'http://localhost:8772/'
THEMES = ['dark', 'stage', 'light', 'contrast']
PALS = ['std', 'cb']
JS = '() => ' + open('/home/claude/audit/scripts/color_collect.js').read().split('\n', 1)[1].strip().rstrip(';')
TOK = ['bg','panel','panel2','track','ctl','ctl-hover','edge','line','text','muted','sel','on-sel','ink','nut','link','fret','inlay','dot-edge','hot',
       'c-C','c-A','c-G','c-E','c-D','h-C','h-A','h-G','h-E','h-D','n-ct','n-other']
TOKJS = """(toks)=>{const d=document.createElement('div');document.body.appendChild(d);const o={};
for(const t of toks){d.style.color='var(--'+t+')';o[t]=getComputedStyle(d).color;}d.remove();return o;}"""

def click_btn(pg, name):
    pg.get_by_role('button', name=name, exact=True).first.click(); pg.wait_for_timeout(300)
def run_first(pg):
    pg.locator('.ptable tbody tr').first.click(); pg.wait_for_timeout(300)
def ident(pg):
    for s in ['[data-strbtn="0"]', '[data-tap="1-1"]', '[data-strbtn="2"]', '[data-tap="3-2"]', '[data-tap="4-3"]']:
        pg.click(s); pg.wait_for_timeout(80)
def modes_open(pg):
    b = pg.locator('.mtog').first
    if b.count(): b.click(); pg.wait_for_timeout(200)

STATES = [
    ('scale', '', None), ('scale_all', '?pos=all', None), ('scale_pos2', '?pos=2', None), ('scale_pos5_hatch', '?pos=5', None), ('filter_open', '?more=1', None),
    ('list_pos', '?list=pos', None), ('dots_neutral', '?dots=neutral', None), ('dots_neutral_all', '?dots=neutral&pos=all', None),
    ('other_shown', '?other=shown', None), ('labels_name', '?labels=name', None), ('run_chosen', '', run_first),
    ('chord_voicing', '?p=chord&cv=voicing', None), ('chord_voicing_rows', '?p=chord&cv=voicing&cview=rows', None),
    ('chord_all', '?p=chord&cv=all', None), ('chord_inkey', '?p=chord&cv=inkey', None),
    ('identify_shape', '?p=identify', ident), ('modes', '?p=modes', modes_open),
    ('settings', '', lambda pg: click_btn(pg, 'Settings')), ('saved', '', lambda pg: click_btn(pg, 'Saved')),
    ('help', '', lambda pg: click_btn(pg, 'Help')),
]

def main():
    out = {'tokens': {}, 'items': []}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for th in THEMES:
            for pal in PALS:
                c = b.new_context(viewport={'width': 1366, 'height': 768})
                c.add_init_script(f"localStorage.setItem('ft:theme','{th}');" + ("localStorage.setItem('ft:dots','cb');" if pal == 'cb' else "localStorage.removeItem('ft:dots');"))
                pg = c.new_page()
                for name, q, act in STATES:
                    pg.goto(BASE + q); pg.wait_for_selector('.tabbar'); pg.wait_for_timeout(400)
                    if act:
                        try: act(pg)
                        except Exception as e: print('ACTION FAIL', th, pal, name, e, file=sys.stderr)
                    if name == 'scale':
                        out['tokens'][f'{th}|{pal}'] = pg.evaluate(TOKJS, TOK)
                        out['tokens'][f'{th}|{pal}']['_html'] = pg.evaluate("document.documentElement.dataset.theme+'/'+(document.documentElement.dataset.dots||'')")
                    items = pg.evaluate(JS)
                    for it in items: it.update(theme=th, pal=pal, state=name)
                    out['items'] += items
                    print(th, pal, name, len(items), file=sys.stderr)
                c.close()
        b.close()
    json.dump(out, open('/home/claude/audit/color/raw_crawl.json', 'w'))
main()
