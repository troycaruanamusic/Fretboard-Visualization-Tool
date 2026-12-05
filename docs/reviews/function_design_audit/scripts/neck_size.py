import subprocess, time
from playwright.sync_api import sync_playwright
SIZES={'phone-portrait':(390,844,2,True),'phone-landscape':(844,390,2,True),'ipad-portrait':(820,1180,2,True),'ipad-landscape':(1180,820,2,True),'laptop':(1366,768,1,False),'projector':(1920,1080,1,False)}
srv=subprocess.Popen(['python3','-m','http.server','8771','-d','/home/claude/fretboard-visualization-tool/dist/fretboard'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for s,(w,h,d,t) in SIZES.items():
        kw=dict(viewport={'width':w,'height':h},device_scale_factor=d)
        if t: kw.update(has_touch=True,is_mobile=True)
        c=b.new_context(**kw); pg=c.new_page(); pg.goto('http://localhost:8771/'); pg.wait_for_selector('.neck'); pg.wait_for_timeout(300)
        pg.click('button[aria-label=Settings]'); pg.wait_for_selector('.spanel'); pg.wait_for_timeout(200)
        r=pg.evaluate("""()=>{const p=document.querySelector('.spanel');const on=[...p.querySelectorAll('[aria-pressed=true],[aria-checked=true],select')].map(e=>(e.closest('[role=group],[role=radiogroup],fieldset')?.getAttribute('aria-label')||'')+':'+(e.tagName=='SELECT'?e.options[e.selectedIndex].text:e.textContent.trim()));return on}""")
        print(s,r); c.close()
    b.close()
finally: srv.terminate()
