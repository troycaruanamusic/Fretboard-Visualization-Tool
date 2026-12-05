"""Part 1B: read board/control colours from the DOM per theme x palette (several states). Writes raw_nontext.json."""
import json
from playwright.sync_api import sync_playwright
JS = open('/home/claude/audit/scripts/color_nontext_collect.js').read()
STATES = [('scale', '', None), ('pos5', '?pos=5', None), ('filter', '?more=1', None), ('run', '', 'run'), ('settings', '', 'Settings'),
          ('voicing', '?p=chord&cv=voicing', None), ('voicing_rows', '?p=chord&cv=voicing&cview=rows', None), ('other', '?other=shown', None),
          ('identify', '?p=identify', 'ident'), ('saved', '', 'Saved')]
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for th in ['dark', 'stage', 'light', 'contrast']:
        for pal in ['std', 'cb']:
            c = b.new_context(viewport={'width': 1366, 'height': 768})
            c.add_init_script(f"localStorage.setItem('ft:theme','{th}');" + ("localStorage.setItem('ft:dots','cb');" if pal == 'cb' else ''))
            pg = c.new_page()
            for name, q, act in STATES:
                pg.goto('http://localhost:8772/' + q); pg.wait_for_selector('.tabbar'); pg.wait_for_timeout(350)
                if act == 'run': pg.locator('.ptable tbody tr').first.click(); pg.wait_for_timeout(250)
                elif act == 'ident':
                    for s in ['[data-strbtn="0"]', '[data-tap="1-1"]', '[data-strbtn="2"]', '[data-tap="3-2"]', '[data-tap="4-3"]']: pg.click(s); pg.wait_for_timeout(60)
                elif act: pg.get_by_role('button', name=act, exact=True).first.click(); pg.wait_for_timeout(250)
                out[f'{th}|{pal}|{name}'] = pg.evaluate(JS)
            c.close()
    b.close()
json.dump(out, open('/home/claude/audit/color/raw_nontext.json', 'w'))
print(len(out))
