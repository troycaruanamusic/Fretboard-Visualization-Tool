"""Projector at browser zoom z: emulated as a 1920/z x 1080/z CSS-px viewport (device scale z). What the first screen holds."""
import sys, json
sys.path.insert(0, '/home/claude/audit/scripts/size')
from size_common import *
from playwright.sync_api import sync_playwright
out = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for z in [1, 1.25, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 4, 5]:
        vw, vh = round(1920 / z), round(1080 / z)
        ctx = b.new_context(viewport={'width': vw, 'height': vh}, device_scale_factor=z)
        ctx.add_init_script("localStorage.clear();localStorage.setItem('ft:theme','dark')")
        pg = ctx.new_page(); pg.goto(BASE + '/'); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
        d = pg.evaluate("""() => { const n = document.querySelector('.neck'); const r = n.getBoundingClientRect(); const t = [...n.querySelectorAll('.tile')].map(e => e.getBoundingClientRect().width);
          const s = [...document.querySelectorAll('select')].find(s => s.closest('[aria-label=Frets]')); const lab = n.querySelector('.tile'); 
          return { neckTop: r.top, neckBottom: r.bottom, scrolls: n.scrollWidth > n.clientWidth + 1, tile: Math.max(...t), labelPx: parseFloat(getComputedStyle(lab).fontSize), frets: s ? s.options[s.selectedIndex].text : null, vh: innerHeight, vw: innerWidth }; }""")
        d['zoom'] = z; d['neckSize'] = {20: 'XS', 23: 'S', 26: 'M', 30: 'L', 34: 'XL'}.get(round(d['tile'])); out.append(d); print(d, flush=True)
        pg.screenshot(path=f'/home/claude/audit/size/raw/shots/projector_zoom{z}.png'); ctx.close()
    b.close()
json.dump(out, open('/home/claude/audit/size/raw/zoom.json', 'w'), indent=1)
