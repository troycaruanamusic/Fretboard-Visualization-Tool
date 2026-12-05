"""Phone on its side, bare address: the app scrolls the neck block to the top once on load. Collect that state as loaded."""
import sys, json
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_common import *
from playwright.sync_api import sync_playwright
JS = open('/home/claude/audit/scripts/size/size_collect.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for size in ['phone-landscape']:
        ctx = new_context(b, size); pg = ctx.new_page(); pg.goto(BASE + '/'); pg.wait_for_selector('.neck'); pg.wait_for_timeout(800)
        d = pg.evaluate(JS); d['size'] = size; d['view'] = 1; d['scrollY'] = pg.evaluate('scrollY')
        json.dump(d, open(f'/home/claude/audit/size/raw/{size}__1_asloaded.json', 'w')); pg.screenshot(path=f'/home/claude/audit/size/raw/shots/{size}__1_asloaded.png')
        print(size, d['scrollY'], [n['rect'] for n in d['necks']], d['VH'])
        ctx.close()
    b.close()
