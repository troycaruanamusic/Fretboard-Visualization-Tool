# Function-first design audit (5 Dec 2026) · before / after mock-ups. No app code: each "after" is the built page (v0.57)
# with a harness applied in the browser at capture time (CSS and DOM moves only), so every control, marker and color is the
# app's own. Writes ./out/mock_*.png and ./out/mockups.json (the measures quoted in the report).
# Needs Python Playwright, Pillow, numpy, scipy and Chrome.
import os, json, subprocess, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
import eyepath as ep

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
PORT = 8784; BASE = f'http://localhost:{PORT}'
FB, FR = ep.FB, ep.FR

# ---- harnesses ------------------------------------------------------------------------------------------------------
# A · Neck first on a phone: the head's three text buttons fold into one menu, Key and Scale share a row, the Display row
# folds to the Frets stepper and one Display button, the summary line hides while it only repeats Key and Scale, and the
# view's sentence moves under the neck.
A_JS = '''()=>{
  const head=document.querySelector('.head'), hb=head.querySelector('.hbtns'), kids=[...hb.children];
  const more=kids[3].cloneNode(true); more.textContent='⋯'; more.setAttribute('aria-label','More: Saved, Copy link, Help');
  more.style.minWidth='44px'; more.style.padding='0'; more.style.fontSize='20px'; more.style.justifyContent='center';
  kids[1].remove(); kids[2].remove(); kids[3].remove(); hb.appendChild(more);
  const t=head.querySelector('.ttl2'); if(t) t.className='';
  const bars=document.querySelectorAll('.bar'), bar1=bars[0], bar2=document.querySelector('.bar.bview');
  bar1.style.flexWrap='nowrap'; bar1.style.gap='8px'; bar1.style.marginBottom='8px';
  const g2=bar1.children[1]; g2.style.flex='1'; g2.style.minWidth='0'; g2.querySelector('.bctl').style.display='block';
  const s2=g2.querySelector('select'); s2.style.width='100%'; s2.style.minWidth='0';
  const stepper=bar2.querySelector('.stepper'), filt=bar2.querySelector('button.btn:not(.stepper button)');
  const row=document.createElement('div'); row.setAttribute('data-mock','display');
  row.style.cssText='display:flex;align-items:center;gap:8px;margin:0 0 8px;padding-top:8px;border-top:1px solid var(--line)';
  const lab=document.createElement('span'); lab.className='cap'; lab.textContent='Frets'; lab.style.paddingLeft='2px';
  const disp=[...bar2.querySelectorAll('button.btn')].pop().cloneNode(true);
  disp.innerHTML='Display <span class="text-muted" aria-hidden="true">▾</span>'; disp.style.marginLeft='auto';
  if(stepper){ stepper.querySelectorAll('button').forEach(b=>{b.style.minWidth='44px'}); row.append(lab, stepper); }
  row.append(disp); bar2.replaceWith(row);
  const sum=document.querySelector('.sumrow'); if(sum && sum.children.length<=1) sum.style.display='none';
  const desc=document.querySelector('.vdesc'), bw=document.querySelector('.boardwrap');
  if(desc&&bw){ bw.parentNode.insertBefore(desc,bw.nextSibling); desc.style.margin='10px 0 0'; }
  window.scrollTo(0,0);
}'''
# B · Present: the neck scaled to the room. Sentence, Display row and list hidden; the name of what is shown set large;
# the neck's grid zoomed to fill the window; marker labels half the marker's side.
B_JS = '''()=>{
  const st=document.createElement('style'); st.textContent=`.vdesc,.bar.bview,.plist,.ppanel{display:none!important}
    .neck .tile{font-size:17px!important;font-weight:800!important}
    .sumrow [data-summary],.sumrow>span:first-child{font-size:30px!important;line-height:38px!important;font-weight:800!important}
    .sumrow{min-height:48px!important;margin-bottom:10px!important}`; document.head.appendChild(st);
  const hb=document.querySelector('.hbtns'), pres=hb.lastElementChild.cloneNode(true); pres.textContent='Exit Present';
  pres.style.background='var(--ctl-hover)'; pres.style.border='1px solid transparent'; pres.style.boxShadow='0 0 0 1.5px var(--text)'; pres.style.fontWeight='700';
  hb.insertBefore(pres,hb.firstChild);
  const neck=document.querySelector('.neck'), grid=neck.firstElementChild; grid.style.zoom='1';
  const top=neck.getBoundingClientRect().top, availH=window.innerHeight-top-24, availW=neck.clientWidth;
  const natH=grid.getBoundingClientRect().height, natW=grid.scrollWidth;
  // the grid's columns are minmax(min, fr): find its least width by shrinking it
  grid.style.width='max-content'; const minW=grid.getBoundingClientRect().width; grid.style.width='';
  const z=Math.min(availH/natH, availW/minW); grid.style.zoom=String(z);
  window.scrollTo(0,0); return {zoom:z, natH, minW, availH, availW};
}'''
# C · every ruler span carries its window color while the dots do (the "no position chosen" state).
C_RULER_JS = '''()=>{document.querySelectorAll('[data-ruler]').forEach(e=>{const L=e.getAttribute('data-ruler').split(' ')[1];
  const c=`var(--c-${L})`; e.style.borderBottom=`3px solid ${c}`; e.style.borderInlineStartColor=c; e.style.borderInlineEndColor=c; e.style.color='var(--text)';});}'''
# D · marker labels sized to the marker (half its side), one weight.
def d_css(px): return f'.neck .tile{{font-size:{px}px!important;font-weight:800!important}}'

# ---- helpers --------------------------------------------------------------------------------------------------------
def ctx(b, w, h, touch, dsf, store=None):
    c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dsf, has_touch=touch, is_mobile=touch)
    if store: c.add_init_script(';'.join(f"localStorage.setItem('{k}','{v}')" for k, v in store.items()))
    return c

MEASURE = '''()=>{const n=document.querySelector('.neck'); const r=n.getBoundingClientRect();
  const ctl=[...document.querySelectorAll('button,select,input,a[href],[role=radio],[role=tab]')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&b.height>0&&b.bottom>0&&b.top<innerHeight});
  const lab=n.querySelector('.tile'); const cs=lab?getComputedStyle(lab):null; const z=parseFloat(getComputedStyle(n.firstElementChild).zoom||'1')||1;
  return {neckTop:Math.round(r.top), neckBottom:Math.round(r.bottom), vh:innerHeight, pctAbove:Math.round(r.top/innerHeight*1000)/10,
    neckVisiblePct:Math.round(Math.max(0,Math.min(innerHeight,r.bottom)-Math.max(0,r.top))/r.height*1000)/10,
    controlsFirstScreen:ctl.length, controlsAboveNeck:ctl.filter(e=>e.getBoundingClientRect().bottom<=r.top+1).length,
    labelPx:cs?Math.round(parseFloat(cs.fontSize)*z*10)/10:null, tilePx:lab?Math.round(lab.getBoundingClientRect().width*10)/10:null}}'''

def shot(pg, path, sel=None):
    if sel: pg.locator(sel).first.screenshot(path=path)
    else: pg.screenshot(path=path)
    return Image.open(path).convert('RGB')

def compose(parts, out, title, note=None, width=None, pad=20, cols=None):
    """parts: [(label, sublabel, image)] side by side (or cols per row), each scaled to `width` if given."""
    FT = ImageFont.truetype(FB, 30); FL = ImageFont.truetype(FB, 24); FS = ImageFont.truetype(FR, 19)
    ims = []
    for lab, sub, im in parts:
        if width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        ims.append((lab, sub, im))
    cols = cols or len(ims); rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    def wrap(t, w, f):
        out_, cur = [], ''
        for wd in t.split(' '):
            x = (cur + ' ' + wd).strip()
            if tmp.textlength(x, font=f) > w and cur: out_.append(cur); cur = wd
            else: cur = x
        return out_ + [cur]
    W = max(sum(i.width for _, _, i in r) + pad * (len(r) + 1) for r in rows)
    subs = [[wrap(s, i.width, FS) for _, s, i in r] for r in rows]
    nl = wrap(note, W - 2 * pad, FS) if note else []
    H = 56 + 24 * len(nl) + (10 if nl else 0) + sum(34 + 24 * max(len(x) for x in sr) + 8 + max(i.height for _, _, i in r) + pad for r, sr in zip(rows, subs)) + pad
    s = Image.new('RGB', (W, H), '#ffffff'); d = ImageDraw.Draw(s)
    d.text((pad, 14), title, fill='#111', font=FT); y = 56
    for l in nl: d.text((pad, y), l, fill='#333', font=FS); y += 24
    if nl: y += 10
    for r, sr in zip(rows, subs):
        x = pad; hh = 34 + 24 * max(len(q) for q in sr) + 8
        for (lab, _, im), sl in zip(r, sr):
            d.text((x, y), lab, fill='#111', font=FL)
            for j, l in enumerate(sl): d.text((x, y + 32 + 24 * j), l, fill='#444', font=FS)
            s.paste(im, (x, y + hh)); d.rectangle([x - 1, y + hh - 1, x + im.width, y + hh + im.height], outline='#999')
            x += im.width + pad
        y += hh + max(i.height for _, _, i in r) + pad
    s.save(out, optimize=True); print('wrote', out, s.size)

def sal_share(png, pg):
    """Share of the saliency model's mass on the neck and on controls for the page as drawn (CSS px capture)."""
    im = np.asarray(Image.open(png).convert('RGB')); sal = ep.saliency(im); h, w = sal.shape
    boxes = pg.evaluate(ep.JS_BOXES, ['.neck', '.head', '.tabbar', '.bar, .bmore, [data-mock]'])
    def mass(sel):
        m = 0.0
        for (x, y, bw, bh) in boxes[sel]:
            x0, y0, x1, y1 = max(0, int(x)), max(0, int(y)), min(w, int(x + bw)), min(h, int(y + bh))
            if x1 > x0 and y1 > y0: m += float(sal[y0:y1, x0:x1].sum())
        return round(m * 100, 1)
    return {'neck': mass('.neck'), 'controls': mass('.bar, .bmore, [data-mock]'), 'head+tabs': round(mass('.head') + mass('.tabbar'), 1)}

def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '-d', ep.DIST], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    M = {}
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
            # ---------- A · phone, neck first ----------
            res = {}
            for tag, url in (('scale', '/'),):
                for state in ('before', 'after'):
                    for dsf in (1, 2):
                        c = ctx(b, 390, 844, True, dsf); pg = c.new_page(); pg.goto(BASE + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                        if state == 'after': pg.evaluate(A_JS); pg.wait_for_timeout(300)
                        fn = f'/tmp/mA_{tag}_{state}_{dsf}.png'; pg.screenshot(path=fn)
                        if dsf == 1:
                            m = pg.evaluate(MEASURE); m['saliency'] = sal_share(fn, pg); res[f'{tag}_{state}'] = m
                        c.close()
            M['A'] = res
            def sub(m): return f"Neck starts at {m['pctAbove']:.0f}% of the screen ({m['neckTop']} px); {m['neckVisiblePct']:.0f}% of it shows; {m['controlsAboveNeck']} controls above it. Saliency: neck {m['saliency']['neck']:.0f}%, controls {m['saliency']['controls']:.0f}%."
            compose([('Now · Scale, first run', sub(res['scale_before']), Image.open('/tmp/mA_scale_before_2.png').convert('RGB')),
                     ('Proposed · Scale', sub(res['scale_after']), Image.open('/tmp/mA_scale_after_2.png').convert('RGB'))],
                    os.path.join(OUT, 'mock_A_neck_first_phone.png'), 'A · Neck first on a phone (390 × 844)',
                    'Head menu folds Saved, Copy link and Help; Key and Scale share a row; the Display row folds to the Frets stepper and one Display button; the summary line hides while it repeats Key and Scale; the sentence moves under the neck.', width=640)
            # ---------- B · Present on a projector ----------
            res = {}
            c = ctx(b, 1920, 1080, False, 1); pg = c.new_page(); pg.goto(BASE + '/'); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
            pg.screenshot(path='/tmp/mB_before.png'); res['before'] = pg.evaluate(MEASURE); c.close()
            for tag, url in (('after_0_15', '/?range=0-15'), ('after_w7', '/?range=w7-0')):
                c = ctx(b, 1920, 1080, False, 1, {'ft:neck': 'XL'}); pg = c.new_page(); pg.goto(BASE + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                z = pg.evaluate(B_JS); pg.wait_for_timeout(400); pg.screenshot(path=f'/tmp/mB_{tag}.png'); m = pg.evaluate(MEASURE); m.update(z); res[tag] = m; c.close()
            M['B'] = res
            def arc(px, mm_per_px, dist_m, cap=0.734): return px * cap * mm_per_px / (dist_m * 1000) * 3437.75
            for k, m in res.items():
                m['arcmin_100in'] = {f'{dm} m': round(arc(m['labelPx'], 1.153, dm), 1) for dm in (3, 5, 7)}
                m['arcmin_75in'] = {f'{dm} m': round(arc(m['labelPx'], 0.865, dm), 1) for dm in (3, 5, 7)}
            def subB(m): return f"Marker label {m['labelPx']:.0f} px, marker {m['tilePx']:.0f} px. Label height from 5 m: {m['arcmin_100in']['5 m']} arcmin on a 100-inch image, {m['arcmin_75in']['5 m']} on a 75-inch display (16 is the minimum)."
            compose([('Now · first run at 1,920 × 1,080', subB(res['before']), Image.open('/tmp/mB_before.png').convert('RGB')),
                     ('Proposed · Present, Frets 0–15', subB(res['after_0_15']), Image.open('/tmp/mB_after_0_15.png').convert('RGB')),
                     ('Proposed · Present, 7-fret window', subB(res['after_w7']), Image.open('/tmp/mB_after_w7.png').convert('RGB'))],
                    os.path.join(OUT, 'mock_B_present_projector.png'), 'B · Present: the neck sized for the room (1,920 × 1,080)',
                    'Present hides the sentence, the Display row, the panel and the list, sets the name of what is shown large, scales the neck to fill the window and sets each marker label to half its marker. Key, Scale and the tabs stay for the teacher.', width=1500, cols=1)
            # ---------- C · first view = one position; the ruler as the color key ----------
            res = {}; parts = []
            for tag, lab, url, js, sub_ in (
                ('now', 'Now · first run', '/', None, 'Every marker is split in two window colors; the ruler under the neck is gray, so nothing on screen says which color is which position.'),
                ('pos1', 'Proposed · first run opens on Position 1 C', '/?pos=1&range=w7-0', None, 'One shape in one color, the rest as open squares; the ruler names it. All positions stays one tap away.'),
                ('legend', 'Proposed · ruler in window colors', '/', C_RULER_JS, 'Whenever the dots carry window colors, each ruler span carries its color too (it already does once All positions is chosen).')):
                c = ctx(b, 390, 844, True, 2); pg = c.new_page(); pg.goto(BASE + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                if js: pg.evaluate(js); pg.wait_for_timeout(200)
                res[tag] = pg.evaluate('''()=>{const t=[...document.querySelectorAll('.neck .tile')];const split=t.filter(e=>/gradient/.test(getComputedStyle(e).backgroundImage)).length;
                    const filled=t.filter(e=>getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)'||/gradient/.test(getComputedStyle(e).backgroundImage)).length;
                    const lit=[...document.querySelectorAll('[data-ruler]')].filter(e=>e.getAttribute('data-on')||/var|rgb\\((?!51, 66, 82)/.test(e.style.borderBottomColor)).length;
                    return {markers:t.length, splitMarkers:split, filledMarkers:filled, rulerSpans:document.querySelectorAll('[data-ruler]').length}}''')
                parts.append((lab, sub_, shot(pg, f'/tmp/mC_{tag}.png', '.boardwrap'))); c.close()
            M['C'] = res
            compose(parts, os.path.join(OUT, 'mock_C_first_view_phone.png'), 'C · One shape first, and a key for the colors (phone, 7-fret window)', width=560)
            parts = []
            for tag, lab, url, js, sub_ in (
                ('now', 'Now · first run, laptop', '/', None, 'Five windows at once: 33 of 61 markers are split in two colors. The ruler is gray.'),
                ('pos1', 'Proposed · first run opens on Position 1 C', '/?pos=1', None, 'One shape in color; its copy an octave up and every other scale note stay as open squares.'),
                ('legend', 'Proposed · ruler in window colors (no position chosen)', '/', C_RULER_JS, 'The same picture as now, with its key on screen.')):
                c = ctx(b, 1366, 768, False, 1); pg = c.new_page(); pg.goto(BASE + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                if js: pg.evaluate(js); pg.wait_for_timeout(200)
                res['laptop_' + tag] = pg.evaluate('''()=>{const t=[...document.querySelectorAll('.neck .tile')];return {markers:t.length, splitMarkers:t.filter(e=>/gradient/.test(getComputedStyle(e).backgroundImage)).length}}''')
                parts.append((lab, sub_, shot(pg, f'/tmp/mCl_{tag}.png', '.neck'))); c.close()
            parts[0] = (parts[0][0], f"Five windows at once: {res['laptop_now']['splitMarkers']} of {res['laptop_now']['markers']} markers are split in two colors. The ruler is gray.", parts[0][2])
            compose(parts, os.path.join(OUT, 'mock_C_first_view_laptop.png'), 'C · One shape first, and a key for the colors (laptop, full neck)', width=1334, cols=1)
            # ---------- D · marker labels sized to the marker ----------
            res = {}; parts = []
            for tag, lab, url, css, w, h, touch, store in (
                ('phone_now', 'Now · phone, M neck: 26 px marker, 11 px label', '/?mode=minor&range=w7-0&pos=1', None, 390, 844, True, None),
                ('phone_after', 'Proposed · 13 px label (half the marker), one weight', '/?mode=minor&range=w7-0&pos=1', d_css(13), 390, 844, True, None),
                ('phone_notes_now', 'Now · note names, E♭ major', '/?key=Eb&scale=ionian&show=scale&labels=name&range=w7-3&pos=all', None, 390, 844, True, None),
                ('phone_notes_after', 'Proposed · note names at 13 px', '/?key=Eb&scale=ionian&show=scale&labels=name&range=w7-3&pos=all', d_css(13), 390, 844, True, None)):
                c = ctx(b, w, h, touch, 3, store); pg = c.new_page(); pg.goto(BASE + url); pg.wait_for_selector('.neck'); pg.wait_for_timeout(400)
                if css: pg.add_style_tag(content=css); pg.wait_for_timeout(200)
                res[tag] = pg.evaluate('''()=>{const t=[...document.querySelectorAll('.neck .tile')].filter(e=>e.textContent.trim());let over=0,worst=0;
                    t.forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const tw=r.getBoundingClientRect().width, bw=e.getBoundingClientRect().width, inner=e.matches('[data-root]')?bw-8:bw-2; if(tw>inner)over++; worst=Math.max(worst,tw/inner)});
                    const cs=getComputedStyle(t[0]);return {labels:t.length, labelPx:parseFloat(cs.fontSize), tilePx:t[0].getBoundingClientRect().width, overflowing:over, worstFill:Math.round(worst*100)/100}}''')
                parts.append((lab, f"{res[tag]['labels']} labels; widest fills {res[tag]['worstFill'] * 100:.0f}% of its marker's clear width; {res[tag]['overflowing']} overflow.", shot(pg, f'/tmp/mD_{tag}.png', '.neck'))); c.close()
            M['D'] = res
            compose(parts, os.path.join(OUT, 'mock_D_marker_labels.png'), 'D · Marker labels sized to the marker (phone, 3× capture)', 'The marker label is what gets read mid-play and is the smallest text on the screen. At 11 px its capital height is 15.3 arcmin on a phone at 30 cm and 11.5 at 40 cm (16 is the minimum); at 13 px, 18.1 and 13.6.', width=760, cols=2)
            b.close()
    finally:
        srv.terminate()
    json.dump(M, open(os.path.join(OUT, 'mockups.json'), 'w'), indent=1)
    print(json.dumps(M, indent=1)[:6000])

if __name__ == '__main__':
    main()
