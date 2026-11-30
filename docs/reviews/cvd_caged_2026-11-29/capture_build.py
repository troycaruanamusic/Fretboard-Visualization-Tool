# Build-round screenshots (v0.55, 29 Nov 2026): the built page (npm run build -- fretboard) with Colour-blind chosen the
# way a reader chooses it (stored per browser), nothing injected but the vision filter. Per theme: Scale → All at
# 1,280 px under typical vision and deuteranopia (Machado 2009, linearRGB feColorMatrix), Chord → Voicing cards, and the
# More panel on a 390 px phone. Needs Python Playwright, Pillow and Chrome. Writes ./shots/build_<theme>.png (not committed).
import os, subprocess, time
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, '..', '..', '..', 'dist', 'fretboard')
SHOTS = os.path.join(HERE, 'shots'); os.makedirs(SHOTS, exist_ok=True)
DEUT = [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]
FILT = ('<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0"><filter id="cvd" '
        'color-interpolation-filters="linearRGB"><feColorMatrix type="matrix" values="'
        + ' '.join(' '.join(f'{x:.6f}' for x in r) + ' 0 0' for r in DEUT) + ' 0 0 0 1 0"/></filter></svg>')
THEMES = (('dark', 'Dark'), ('stage', 'Stage'), ('light', 'Light'), ('contrast', 'High contrast'))
srv = subprocess.Popen(['python3', '-m', 'http.server', '8766', '-d', DIST], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
def shot(b, theme, url, w, h, sel, fn, deut=False, dots='cb'):
    c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
    c.add_init_script(f"localStorage.setItem('ft:theme','{theme}');localStorage.setItem('ft:saved','[]');" + (f"localStorage.setItem('ft:dots','{dots}')" if dots else ''))
    pg = c.new_page(); pg.goto('http://localhost:8766/' + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(300)
    if deut:
        pg.evaluate("h=>document.body.insertAdjacentHTML('afterbegin',h)", FILT); pg.add_style_tag(content='html{filter:url(#cvd)}'); pg.wait_for_timeout(200)
    el = pg.locator(sel).first
    r = el.evaluate("e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,Math.min(r.height,700)]}")
    pg.screenshot(path=fn, clip={'x': r[0], 'y': r[1], 'width': r[2], 'height': r[3]}); c.close(); return fn
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for th, name in THEMES:
            parts = [
                ('Scale → All · typical vision', shot(b, th, '?pos=all', 1280, 900, '.boardwrap', f'/tmp/b_{th}_n.png')),
                ('Scale → All · deuteranopia (simulated)', shot(b, th, '?pos=all', 1280, 900, '.boardwrap', f'/tmp/b_{th}_d.png', True)),
                ('CAGED (default), for comparison · deuteranopia (simulated)', shot(b, th, '?pos=all', 1280, 900, '.boardwrap', f'/tmp/b_{th}_s.png', True, None)),
                ('Chord → Voicing, first cards', shot(b, th, '?p=chord&cv=voicing', 1280, 1100, '.acards', f'/tmp/b_{th}_v.png')),
                ('390 px phone · More → Dot colour', shot(b, th, '?more=1', 390, 844, '#bar-more', f'/tmp/b_{th}_m.png')),
            ]
            ims = [(t, Image.open(f)) for t, f in parts]
            W = max(i.width for _, i in ims); H = sum(i.height + 60 for _, i in ims) + 90
            sheet = Image.new('RGB', (W, H), '#ffffff'); d = ImageDraw.Draw(sheet)
            try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26)
            except Exception: F = f2 = ImageFont.load_default()
            d.text((20, 24), f'Fretboard Trainer v0.55 · Colour-blind dots · {name}', fill='#111', font=F); y = 90
            for t, i in ims:
                d.text((20, y + 14), t, fill='#333', font=f2); y += 60; sheet.paste(i, (0, y)); y += i.height
            sheet.thumbnail((1600, 99999)); sheet.save(os.path.join(SHOTS, f'build_{th}.png'), optimize=True)
            print('wrote', f'shots/build_{th}.png', sheet.size)
        b.close()
finally:
    srv.terminate()
