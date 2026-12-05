"""Part 2D: simulated screenshots (SVG feColorMatrix, color-interpolation-filters=linearRGB, as the repo's capture_build.py)
and labelled contact sheets sim_dark.png / sim_light.png. Also checks the filter against a numpy simulation of the
unfiltered screenshot (mean absolute difference per channel)."""
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
sys.path.insert(0, '/home/claude/audit/scripts')
from color_lib import M
OUT = '/home/claude/audit/color/sim/'; os.makedirs(OUT, exist_ok=True)
GRAY = [[0.2126729, 0.7151522, 0.0721750]] * 3
MATS = {'deutan': M['deutan'], 'protan': M['protan'], 'tritan': M['tritan'], 'gray': GRAY}
def filt(m): return ('<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0"><filter id="cvd" color-interpolation-filters="linearRGB">'
                     '<feColorMatrix type="matrix" values="' + ' '.join(' '.join(f'{x:.6f}' for x in r) + ' 0 0' for r in m) + ' 0 0 0 1 0"/></filter></svg>')
VIEWS = [('posall', '?pos=all'), ('voicing', '?p=chord&cv=voicing')]
VIS = ['normal', 'deutan', 'protan', 'tritan', 'gray']
def npsim(img, m):
    a = np.asarray(img.convert('RGB')).astype(float) / 255
    l = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    s = np.clip(l @ np.array(m).T, 0, 1)
    g = np.where(s <= 0.0031308, 12.92 * s, 1.055 * s ** (1 / 2.4) - 0.055)
    return (g * 255)
checks = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for th in ['dark', 'light']:
        for pal in ['std', 'cb']:
            c = b.new_context(viewport={'width': 1366, 'height': 768})
            c.add_init_script(f"localStorage.setItem('ft:theme','{th}');localStorage.setItem('ft:saved','[]');" + ("localStorage.setItem('ft:dots','cb');" if pal == 'cb' else ''))
            pg = c.new_page()
            for vn, q in VIEWS:
                for v in VIS:
                    pg.goto('http://localhost:8772/' + q); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                    if v != 'normal':
                        pg.evaluate("h=>document.body.insertAdjacentHTML('afterbegin',h)", filt(MATS[v])); pg.add_style_tag(content='html{filter:url(#cvd)}'); pg.wait_for_timeout(250)
                    pg.screenshot(path=f'{OUT}{th}_{pal}_{vn}_{v}.png')
                n = Image.open(f'{OUT}{th}_{pal}_{vn}_normal.png')
                for v in VIS[1:]:
                    f = np.asarray(Image.open(f'{OUT}{th}_{pal}_{vn}_{v}.png').convert('RGB')).astype(float)
                    checks[f'{th}_{pal}_{vn}_{v}'] = round(float(np.abs(f - npsim(n, MATS[v])).mean()), 2)
            c.close()
    b.close()
json.dump(checks, open(OUT + 'filter_vs_numpy_check.json', 'w'), indent=1)
print('max mean abs diff (0-255) filter vs numpy:', max(checks.values()))
# contact sheets
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18); FT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
TW = 440; TH_ = round(768 * TW / 1366); LW = 150; HDR = 70; CAPH = 28
NAMES = {'normal': 'Typical vision', 'deutan': 'Deuteranopia', 'protan': 'Protanopia', 'tritan': 'Tritanopia', 'gray': 'Grayscale (luminance)'}
for th in ['dark', 'light']:
    rows = [(pal, vn) for vn, _ in VIEWS for pal in ['std', 'cb']]
    W = LW + TW * 5 + 6 * 6; H = HDR + CAPH + len(rows) * (TH_ + 8) + 10
    sh = Image.new('RGB', (W, H), (245, 245, 245)); d = ImageDraw.Draw(sh)
    d.text((10, 10), f'Fretboard Trainer v0.57 — {th} theme — CVD simulation (Machado 2009, severity 1.0, linearRGB feColorMatrix), 1366×768', font=FT, fill=(20, 20, 20))
    d.text((10, 42), 'Rows: Scale ?pos=all and Chord ?p=chord&cv=voicing; std = Standard CAGED palette, cb = Color-safe. Simulation only, headless Chrome on Linux.', font=F, fill=(60, 60, 60))
    for j, v in enumerate(VIS): d.text((LW + j * (TW + 6) + 4, HDR + 4), NAMES[v], font=F, fill=(20, 20, 20))
    for i, (pal, vn) in enumerate(rows):
        y = HDR + CAPH + i * (TH_ + 8)
        d.text((8, y + TH_ // 2 - 20), f"{'pos=all' if vn == 'posall' else 'voicing'}\n{'Standard' if pal == 'std' else 'Color-safe'}", font=F, fill=(20, 20, 20))
        for j, v in enumerate(VIS):
            im = Image.open(f'{OUT}{th}_{pal}_{vn}_{v}.png').convert('RGB').resize((TW, TH_), Image.LANCZOS)
            sh.paste(im, (LW + j * (TW + 6), y))
    sh.save(f'/home/claude/audit/color/sim_{th}.png'); print(th, sh.size)
