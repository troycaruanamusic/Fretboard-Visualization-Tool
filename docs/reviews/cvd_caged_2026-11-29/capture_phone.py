# Mock-up screenshots (29 Nov 2026): the built page (npm run build -- fretboard), served locally, with the CAGED colours
# overridden by injected CSS and colour vision simulated by an SVG feColorMatrix (Machado 2009, linearRGB). A test harness:
# it changes no app code. Needs Python Playwright and Chrome. Writes into ./shots/ (not committed).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, '..', '..', '..', 'dist', 'fretboard')
SHOTS = os.path.join(HERE, 'shots'); os.makedirs(SHOTS, exist_ok=True)
import subprocess, time
from playwright.sync_api import sync_playwright
SAFE = {'C': '#E57697', 'A': '#FFC08B', 'G': '#9E9001', 'E': '#6B9CF9', 'D': '#6FDDDC'}
srv = subprocess.Popen(['python3', '-m', 'http.server', '8765', '-d', DIST],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
MOCK = """()=>{const t=document.querySelector('[role=radiogroup][aria-label="Dot colour"]'); if(!t) return 'none';
  const btns=[...t.querySelectorAll('[role=radio]')]; const on=btns.find(x=>x.textContent==='CAGED'); const off=btns.find(x=>x.textContent==='Neutral');
  const n=on.cloneNode(true); n.textContent='Colour-blind'; on.className=off.className; on.setAttribute('style', off.getAttribute('style')||''); on.setAttribute('aria-checked','false');
  t.insertBefore(n,off); t.style.gridTemplateColumns='repeat(3,minmax(0,1fr))'; return 'ok'}"""
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for theme in ('dark', 'light'):
            ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True)
            ctx.add_init_script(f"localStorage.setItem('ft:theme','{theme}')")
            pg = ctx.new_page(); pg.goto('http://localhost:8765/?show=scale&pos=all'); pg.wait_for_selector('.neck')
            pg.locator('[aria-controls="bar-more"]').first.click(); pg.wait_for_timeout(300)
            pg.add_style_tag(content=':root,:root[data-theme]{' + ';'.join(f'--c-{k}:{v}' for k, v in SAFE.items()) + '}')
            print(theme, pg.evaluate(MOCK)); pg.wait_for_timeout(200)
            pg.screenshot(path=SHOTS + f'/phone_{theme}_more.png', clip={'x':0,'y':0,'width':390,'height':1000}, full_page=True)
            ctx.close()
        b.close()
finally:
    srv.terminate()
