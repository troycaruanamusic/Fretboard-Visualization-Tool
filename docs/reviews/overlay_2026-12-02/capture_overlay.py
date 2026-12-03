# Overlay mock-up screenshots (2 Dec 2026). A test harness: it changes no app code. It serves a built page (argument 1: a
# dist/fretboard folder built from a scratch copy with harness.patch applied; argument 2, optional: the v0.57 dist for the
# baseline frame) and draws each frame by setting window.__OVER before load. Needs Python Playwright and Chrome.
# Writes PNGs and measures.json into ./shots/ (not committed; measures.json is copied beside this script).
# To redo: git worktree add /tmp/ovl HEAD && cd /tmp/ovl && git apply docs/reviews/overlay_2026-12-02/harness.patch
#   && npm ci && npm run build -- fretboard; then, from this folder:
#   python3 capture_overlay.py /tmp/ovl/dist/fretboard <repo>/dist/fretboard   (the second: v0.57 built unpatched)
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, 'shots'); os.makedirs(SHOTS, exist_ok=True)
DIST, BASE = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
WIDTHS = {390: 844, 834: 1194, 1280: 800}
E_PENT = 'key=E&show=pentatonic'
FRAMES = [
  # id, query, __OVER (None = Over off)
  ('f1_e_over_a_pent', E_PENT, dict(mode='pick', root=9, type='s:pmaj', lf='scale', open=True)),
  ('f2_a_maj_over_a_min_pent', 'key=A&show=pentatonic', dict(mode='pick', root=9, type='s:pmin', lf='scale', open=False)),
  ('f3_e_over_b', E_PENT, dict(mode='pick', root=11, type='major', lf='over', open=True)),
  ('f4_e_over_a', E_PENT, dict(mode='pick', root=9, type='major', lf='over', open=False)),
  ('f5_caged_kept_e_over_a_pent', E_PENT, dict(mode='pick', root=9, type='s:pmaj', lf='scale', disp='caged', open=False)),
  ('f6_caged_kept_e_over_b', E_PENT, dict(mode='pick', root=11, type='major', lf='over', disp='caged', open=False)),
  ('f7_e_over_b_position4', E_PENT + '&pos=4', dict(mode='pick', root=11, type='major', lf='over', open=False)),
  ('f8_off', E_PENT, None),
  ('f9_filter_highlight', E_PENT + '&more=1', dict(mode='pick', root=11, type='major', lf='over', open=False)),
  # Variant for phone stepping: the Degree in key row in the sticky board, panel closed.
  ('f10_degree_row_in_board', E_PENT, dict(mode='pick', root=11, type='major', lf='over', open=False, qpBoard=True)),
]
MEASURE = """()=>{const r=(q)=>{const e=document.querySelector(q);if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x,y:b.y+scrollY,w:b.width,h:b.height}};
 const bars=[...document.querySelectorAll('section.bar')].slice(0,2).map(e=>{const b=e.getBoundingClientRect();return {y:b.y+scrollY,h:b.height}});
 return {stick:!!document.querySelector('.boardwrap[data-stick]'),neck:r('.neck'),board:r('.boardwrap'),sum:r('[data-summary]'),ovline:r('[data-ovline]'),panel:r('[data-overpanel]'),over:r('[data-over]'),bars,
   docW:document.documentElement.scrollWidth,overflowX:document.documentElement.scrollWidth>innerWidth,
   overOnly:document.querySelectorAll('[data-overonly]').length,summary:(document.querySelector('[data-summary]')||{}).textContent,
   line:(document.querySelector('[data-ovline]')||{}).textContent}}"""
def serve(d, port):
    return subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', d], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
out = {}
srv = [serve(DIST, 8771)] + ([serve(BASE, 8772)] if BASE else [])
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        jobs = [(f, 8771) for f in FRAMES] + ([(('f0_v057_baseline', E_PENT, None), 8772)] if BASE else [])
        for (fid, q, ov), port in jobs:
            for w, h in WIDTHS.items():
                for theme in ('dark', 'light'):
                    ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, is_mobile=w < 700, has_touch=w < 1000)
                    ctx.add_init_script(f"localStorage.setItem('ft:theme','{theme}');" + (f"window.__OVER={json.dumps(ov)};" if ov else ''))
                    pg = ctx.new_page(); pg.goto(f'http://localhost:{port}/?{q}'); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                    m = pg.evaluate(MEASURE)
                    hgt = int(m['board']['y'] + m['board']['h'] + 16)
                    pg.screenshot(path=f'{SHOTS}/{fid}_{w}_{theme}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': hgt}, full_page=True)
                    out[f'{fid}_{w}_{theme}'] = m
                    ctx.close()
        b.close()
finally:
    for s in srv: s.terminate()
json.dump(out, open(f'{SHOTS}/measures.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), 'frames')
