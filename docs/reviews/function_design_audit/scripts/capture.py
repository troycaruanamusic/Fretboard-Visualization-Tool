# Capture design-audit screenshots + metrics for Fretboard Trainer v0.57 (built dist). Writes /home/claude/audit/shots/.
import os, subprocess, time, json, sys
from playwright.sync_api import sync_playwright
DIST='/home/claude/fretboard-visualization-tool/dist/fretboard'; OUT='/home/claude/audit/shots'; BASE='http://localhost:8771/'
SIZES={'phone-portrait':(390,844,2,True),'phone-landscape':(844,390,2,True),'ipad-portrait':(820,1180,2,True),
       'ipad-landscape':(1180,820,2,True),'laptop':(1366,768,1,False),'projector':(1920,1080,1,False)}
VIEWS=[('scale-default','',None),('scale-allpos','?pos=all',None),('scale-run','','run'),('scale-filter','?more=1',None),
 ('scale-positions','?list=pos',None),('chord-voicing-cards','?p=chord&cv=voicing',None),('chord-voicing-rows','?p=chord&cv=voicing&cview=rows',None),
 ('chord-allpos','?p=chord&cv=all',None),('chord-inkey','?p=chord&cv=inkey',None),('identify-empty','?p=identify',None),
 ('identify-shape','?p=identify','tapC'),('modes','?p=modes',None),('settings-open','','settings'),('saved','','saved'),('help','','help')]
VN={i+1:v for i,v in enumerate(VIEWS)}
THEMES=['dark','light','stage','contrast']
METRICS_JS=r"""()=>{
 const W=innerWidth,H=innerHeight;
 const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'};
 const neck=[...document.querySelectorAll('.neck')].find(vis)||null; const bw=[...document.querySelectorAll('.boardwrap')].find(vis)||null;
 const nr=neck?neck.getBoundingClientRect():null, br=bw?bw.getBoundingClientRect():null;
 const ctr=[...document.querySelectorAll('button,select,input,a[href],[role=radio],[role=tab]')].filter(vis).map(e=>e.getBoundingClientRect()).filter(r=>r.bottom>0&&r.top<H&&r.right>0&&r.left<W);
 let rowH=null,tiles=[],fonts=[];
 if(neck){const c=neck.querySelector('.fc,.itb-c'); if(c) rowH=Math.round(c.getBoundingClientRect().height*10)/10;
   const ts=[...neck.querySelectorAll('.tile')].filter(vis); tiles=[...new Set(ts.map(t=>Math.round(t.getBoundingClientRect().width*10)/10))].sort((a,b)=>a-b);
   fonts=[...new Set(ts.map(t=>getComputedStyle(t).fontSize))];}
 const fs=document.querySelector('select[aria-label=Frets]');
 return {w:W,h:H,neckTop:nr?Math.round(nr.top):null,neckBottom:nr?Math.round(nr.bottom):null,
  boardwrapTop:br?Math.round(br.top):null,boardwrapBottom:br?Math.round(br.bottom):null,
  pctAboveNeck:nr?Math.round(nr.top/H*1000)/10:null,neckFullyVisible:nr?nr.bottom<=H:null,
  neckScrollsSideways:neck?neck.scrollWidth>neck.clientWidth+1:null,
  controlsInViewport:ctr.length,controlsAboveNeck:nr?ctr.filter(r=>r.bottom<=nr.top).length:null,
  pageHeight:document.documentElement.scrollHeight,pageScrollsSideways:document.documentElement.scrollWidth>W+1,
  rowHeight:rowH,tileWidths:tiles,labelFontSizes:fonts,
  frets:fs?fs.options[fs.selectedIndex].text:null,lsNeck:localStorage.getItem('ft:neck')}}"""
coarse={}; errors={}; metrics=[]; fails=[]
def shoot(b,size,theme,hand,pal,vi,full=False,metric=False):
    w,h,dsf,touch=SIZES[size]; name,q,act=VN[vi]
    kw=dict(viewport={'width':w,'height':h},device_scale_factor=dsf)
    if touch: kw.update(has_touch=True,is_mobile=True)
    c=b.new_context(**kw)
    init=f"localStorage.setItem('ft:theme','{theme}');localStorage.setItem('ft:hand','{hand}');"+("localStorage.setItem('ft:dots','cb');" if pal=='cb' else "")
    c.add_init_script(init)
    pg=c.new_page(); errs=[]
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    pg.on('pageerror',lambda e: errs.append('pageerror: '+str(e)))
    fn=f"{OUT}/{size}/{theme}_{hand}_{pal}_{name}.png"; note=None
    try:
        pg.goto(BASE+q); pg.wait_for_load_state('networkidle')
        try: pg.wait_for_selector('.neck',timeout=5000)
        except Exception: note='no .neck'
        pg.wait_for_timeout(400)
        if touch and size not in coarse: coarse[size]=pg.evaluate("matchMedia('(pointer:coarse)').matches")
        if act=='run':
            loc=pg.locator('.ptable tbody tr .prow, .acard')
            loc.first.click(); pg.wait_for_timeout(400)
        elif act=='tapC':
            for t in ['4-3','3-2','1-1','2-0','0-0']: pg.click(f'[data-tap="{t}"]'); pg.wait_for_timeout(120)
            pg.wait_for_timeout(300)
            if 'C major' not in pg.evaluate("document.body.innerText"): note='C not named'
        elif act=='settings':
            pg.click('button[aria-label=Settings]'); pg.wait_for_selector('.spanel',timeout=4000); pg.wait_for_timeout(400)
        elif act in('saved','help'):
            pg.locator('button',has_text='Saved' if act=='saved' else 'Help').first.click(); pg.wait_for_timeout(600)
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(100)
        pg.screenshot(path=fn,full_page=False)
        if full: pg.screenshot(path=fn.replace('.png','_full.png'),full_page=True)
        if metric:
            m=pg.evaluate(METRICS_JS); m.update(size=size,view=name,file=os.path.basename(fn),note=note); metrics.append(m)
    except Exception as e:
        fails.append((fn,str(e)[:200])); note=f'FAIL {e}'[:200]
    if note: fails.append((fn,note))
    if errs: errors[fn]=errs
    c.close(); print(size,theme,hand,pal,name,note or '',flush=True)
srv=subprocess.Popen(['python3','-m','http.server','8771','-d',DIST],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for s in SIZES: os.makedirs(f'{OUT}/{s}',exist_ok=True)
    for s in SIZES:                                  # (a)
        for vi in VN: shoot(b,s,'dark','right','std',vi,full=(vi in(1,6,9,12,15) and s in('phone-portrait','laptop')),metric=True)
    for th in ['light','stage','contrast']:          # (b)
        for vi in (2,6,8,9,11,12,13):
            for s in ('phone-portrait','laptop'): shoot(b,s,th,'right','std',vi)
    for vi in (2,3,6,8,9,11):                        # (c)
        for s in ('phone-portrait','laptop','projector'): shoot(b,s,'dark','left','std',vi)
    for th in THEMES:                                # (d)
        for vi in (2,6):
            for s in ('phone-portrait','laptop'):
                shoot(b,s,th,'right','cb',vi)
                if not os.path.exists(f"{OUT}/{s}/{th}_right_std_{VN[vi][0]}.png"): shoot(b,s,th,'right','std',vi)
    b.close()
finally: srv.terminate()
json.dump(metrics,open(f'{OUT}/metrics.json','w'),indent=1)
json.dump({'coarse':coarse,'console_errors':errors,'notes_fails':fails},open(f'{OUT}/run_log.json','w'),indent=1)
print('DONE',len(metrics),coarse,len(errors),fails)
