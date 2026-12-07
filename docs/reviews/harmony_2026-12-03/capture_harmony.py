# Harmony round screenshots (3 Dec 2026): Over updated for decisions 82–84, the Harmony tab (Intervals, Chords, Modes) and
# the Chord tab's Arpeggio view. A test harness: it changes no app code. It serves a built page (argument 1: a dist/fretboard
# folder built from a scratch copy of main b85ab1c with harness.patch applied; argument 2, optional: v0.57 built unpatched,
# for the Over: None baseline) and draws each frame by setting window.__OVER / window.__HARM before load.
# Needs Python Playwright and Chrome. Writes PNGs and measures.json into ./shots/ (not committed; measures.json is copied
# beside this script).
# To redo: git worktree add /tmp/h3 b85ab1c && cd /tmp/h3 && git apply <this folder>/harness.patch && npm ci
#   && npm run build -- fretboard; then, from this folder: python3 capture_harmony.py /tmp/h3/dist/fretboard <v0.57 dist>
import json, os, subprocess, sys, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, 'shots'); os.makedirs(SHOTS, exist_ok=True)
DIST, BASE = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
SHOT_W = {390: 844, 1280: 800}          # screenshots, four themes
MEASURE_W = {834: 1194}                 # measured only, Dark
THEMES = ('light', 'dark', 'stage', 'contrast')
E_PENT = 'key=E&show=pentatonic'
H = lambda hv, **iv: dict(page='harmony', hv=hv, **({'iv': iv} if iv else {}))
FRAMES = [
  # id, query, __OVER, __HARM, element whose bottom ends the shot
  ('o1_e_over_a_pent_panel', E_PENT, dict(mode='pick', root=9, type='s:pmaj', lf='scale', open=True), None, '.boardwrap'),
  ('o2_e_over_b_from_over', E_PENT, dict(mode='pick', root=11, type='major', lf='over', open=False), None, '.boardwrap'),
  ('o3_caged_kept_e_over_a_pent', E_PENT, dict(mode='pick', root=9, type='s:pmaj', lf='scale', disp='caged', open=False), None, '.boardwrap'),
  ('o4_over_none', E_PENT, None, None, '.boardwrap'),
  ('h1_3rds_c_12', 'key=C', None, H('intervals', n=3, pair='12', deg=0), '.boardwrap'),
  ('h2_6ths_c_24_V', 'key=C', None, H('intervals', n=6, pair='24', deg=4), '.boardwrap'),
  ('h3_3rds_g_all_0-6', 'key=G&range=w7-0', None, H('intervals', n=3, pair='all', deg=0), '.boardwrap'),
  ('h4_10ths_g_36', 'key=G', None, H('intervals', n=10, pair='36', deg=0), '.boardwrap'),
  ('h5_4ths_am_23_VI', 'key=A&mode=minor', None, H('intervals', n=4, pair='23', deg=5), '.boardwrap'),
  ('h6_chords_c_sevenths', 'key=C&chords=7&deg=5', None, H('chords'), '.boardwrap'),
  ('h7_modes_a_minor', 'key=A&mode=minor&mview=numbers', None, H('modes'), 'section.card'),
  ('c1_chord_arpeggio', 'p=chord&cv=all&chord=any&croot=G&q=dom7', None, None, '.boardwrap'),
]
MEASURE = """(sel)=>{const r=(q)=>{const e=document.querySelector(q);if(!e)return null;const b=e.getBoundingClientRect();return {x:b.x,y:b.y+scrollY,w:b.width,h:b.height}};
 const bars=[...document.querySelectorAll('section.bar')].map(e=>{const b=e.getBoundingClientRect();return {y:b.y+scrollY,h:b.height}});
 return {stick:!!document.querySelector('.boardwrap[data-stick]'),neck:r('.neck'),board:r('.boardwrap'),end:r(sel),strip:r('.strip'),panel:r('[data-overpanel]'),
   quick:r('.ovquick'),tabs:r('nav'),bars,docW:document.documentElement.scrollWidth,overflowX:document.documentElement.scrollWidth>innerWidth,
   neckScroll:(()=>{const n=document.querySelector('.neck');return n?n.scrollWidth>n.clientWidth:null})(),
   summary:(document.querySelector('[data-summary]')||{}).textContent||null,line:(document.querySelector('[data-ovline]')||{}).textContent||null,
   chosen:document.querySelectorAll('[data-chosen]').length,pairs:new Set([...document.querySelectorAll('[data-pair]')].map(e=>e.dataset.pair)).size,
   lookup:(document.querySelector('[data-lookup]')||{}).textContent||null,hit:[...document.querySelectorAll('.mbody.hit [data-mode-row]')].map(e=>e.dataset.modeRow)}}"""
def serve(d, port):
    return subprocess.Popen(['python3', '-m', 'http.server', str(port), '-d', d], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
out, errors = {}, {}
srv = [serve(DIST, 8791)] + ([serve(BASE, 8792)] if BASE else [])
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        jobs = [(f, 8791) for f in FRAMES] + ([(('b0_v057_baseline', E_PENT, None, None, '.boardwrap'), 8792)] if BASE else [])
        for (fid, q, ov, harm, sel), port in jobs:
            sizes = [(w, h, t, True) for w, h in SHOT_W.items() for t in THEMES] + [(w, h, 'dark', False) for w, h in MEASURE_W.items()]
            for w, h, theme, shoot in sizes:
                ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 700 else 1.5, is_mobile=w < 700, has_touch=w < 1000)
                init = f"localStorage.setItem('ft:theme','{theme}');"
                if ov: init += f"window.__OVER={json.dumps(ov)};"
                if harm: init += f"window.__HARM={json.dumps(harm)};"
                ctx.add_init_script(init)
                pg = ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.goto(f'http://localhost:{port}/?{q}'); pg.wait_for_selector('nav'); pg.wait_for_timeout(500)
                m = pg.evaluate(MEASURE, sel)
                key = f'{fid}_{w}_{theme}'
                if shoot:
                    hgt = int(m['end']['y'] + m['end']['h'] + 16)
                    pg.screenshot(path=f'{SHOTS}/{key}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': hgt}, full_page=True)
                out[key] = m
                if errs: errors[key] = errs
                ctx.close()
        b.close()
finally:
    for s in srv: s.terminate()
json.dump({'frames': out, 'errors': errors}, open(f'{SHOTS}/measures.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), 'frames,', len(errors), 'with errors')
