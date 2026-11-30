# Mock-up screenshots (29 Nov 2026): the built page (npm run build -- fretboard), served locally, with the CAGED colours
# overridden by injected CSS and colour vision simulated by an SVG feColorMatrix (Machado 2009, linearRGB). A test harness:
# it changes no app code. Needs Python Playwright and Chrome. Writes into ./shots/ (not committed).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, '..', '..', '..', 'dist', 'fretboard')
SHOTS = os.path.join(HERE, 'shots'); os.makedirs(SHOTS, exist_ok=True)
import sys, json, subprocess, time
from playwright.sync_api import sync_playwright
M={'deutan':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
   'protan':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]]}
SAFE={'C':'#E57697','A':'#FFC08B','G':'#9E9001','E':'#6B9CF9','D':'#6FDDDC'}
def filt(kind):
    m=M[kind]; vals=' '.join(' '.join(f'{x:.6f}' for x in row)+' 0 0' for row in m)+' 0 0 0 1 0'
    return f'<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0"><filter id="cvd" color-interpolation-filters="linearRGB"><feColorMatrix type="matrix" values="{vals}"/></filter></svg>'
srv=subprocess.Popen(['python3','-m','http.server','8765','-d',DIST],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
shots=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for theme in ('dark','light','contrast','stage'):
      for pal in ('current','safe'):
        for vis in ('normal','deutan','protan'):
          ctx=b.new_context(viewport={'width':1280,'height':900},device_scale_factor=2)
          ctx.add_init_script(f"localStorage.setItem('ft:theme','{theme}')")
          pg=ctx.new_page(); pg.goto('http://localhost:8765/?show=scale&pos=all'); pg.wait_for_selector('.neck')
          css=''
          if pal=='safe': css+=':root,:root[data-theme]{'+';'.join(f'--c-{k}:{v}' for k,v in SAFE.items())+';--h-C:color-mix(in srgb,var(--c-C) 55%,#fff);--h-A:color-mix(in srgb,var(--c-A) 55%,#fff);--h-G:color-mix(in srgb,var(--c-G) 55%,#fff);--h-E:color-mix(in srgb,var(--c-E) 55%,#fff);--h-D:color-mix(in srgb,var(--c-D) 55%,#fff)}'
          if vis!='normal':
            pg.evaluate("h=>document.body.insertAdjacentHTML('afterbegin',h)",filt(vis)); css+='html{filter:url(#cvd)}'
          if css: pg.add_style_tag(content=css)
          pg.wait_for_timeout(300)
          el=pg.locator('.neck').first
          # include the ruler/fret numbers: screenshot the neck's parent block
          box=el.evaluate("e=>{const r=e.parentElement.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
          fn=SHOTS + f'/{theme}_{pal}_{vis}.png'
          pg.screenshot(path=fn,clip={'x':box[0],'y':box[1],'width':box[2],'height':box[3]})
          shots.append(fn); ctx.close()
    b.close()
finally: srv.terminate()
print(len(shots))
