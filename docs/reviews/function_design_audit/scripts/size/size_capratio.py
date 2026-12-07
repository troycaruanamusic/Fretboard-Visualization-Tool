"""Cap-height and digit-height ratio of the font Chrome resolves for the app's stack (canvas measureText at 1000 px)."""
import sys, json
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_common import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); ctx = new_context(b, 'laptop'); pg = ctx.new_page(); pg.goto(BASE + '/'); pg.wait_for_selector('.head')
    r = pg.evaluate(r"""() => { const fam = getComputedStyle(document.body).fontFamily; const c = document.createElement('canvas').getContext('2d'); const o = {};
      for (const w of [400,500,600,700,800]) { c.font = `${w} 1000px ${fam}`; const m = ch => +(c.measureText(ch).actualBoundingBoxAscent/1000).toFixed(4);
        o[w] = { H: m('H'), E: m('E'), R: m('R'), digit3: m('3'), digit5: m('5'), digit0: m('0'), x: m('x'), e: m('e') }; }
      return { family: fam, ratios: o }; }""")
    b.close()
json.dump(r, open('/home/claude/audit/size/raw/capratio.json', 'w'), indent=1); print(r)
