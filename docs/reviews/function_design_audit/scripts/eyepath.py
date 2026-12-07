# Function-first design audit (5 Dec 2026) · eye-path figures. For each view and screen size: the first screen of the built
# page (v0.57), a bottom-up saliency estimate (a simplified Itti-Koch model: intensity, red-green and blue-yellow opponent
# channels, center-surround at three scales), the share of saliency that lands in each layout region, the model's three
# strongest spots (F1-F3, "finds"), and the three things the job needs the eye to find (N1-N3, "needs") from the DOM.
# A model estimate, not eye tracking: it ignores reading order and what the viewer is looking for.
# Needs Python Playwright, Pillow, numpy, scipy and Chrome. Writes ./out/eyepath_*.png and ./out/eyepath.json.
import os, sys, json, subprocess, time
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('FT_DIST', '/home/claude/fretboard-visualization-tool/dist/fretboard')
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
PORT = 8782
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

SIZES = {
    'phone-portrait': (390, 844, True, 2), 'phone-landscape': (844, 390, True, 2), 'ipad-portrait': (820, 1180, True, 1),
    'laptop': (1366, 768, False, 1), 'projector': (1920, 1080, False, 1),
}
# view -> (url, action, needs: [(label, selector, how many)])
NECK_NEEDS = [('N1 neck', '.neck', 1), ('N2 root', '.neck [data-root]', 3), ('N3 what is shown', '[data-summary]', 1)]
VIEWS = {
    'Scale (first run)': ('/', None, NECK_NEEDS),
    'Scale, a run chosen': ('/', 'run', NECK_NEEDS),
    'Chord · Voicing': ('/?p=chord&cv=voicing', None, NECK_NEEDS),
    'Chord · All positions': ('/?p=chord&cv=all', None, NECK_NEEDS),
    'Chord · In key': ('/?p=chord&cv=inkey', None, NECK_NEEDS),
    'Identify, a shape tapped': ('/?p=identify', 'cshape', [('N1 tap board', '.itb', 1), ('N2 chord name', '.iname-big', 1), ('N3 shape line', '.iinfo', 1)]),
    'Modes': ('/?p=modes', None, [('N1 mode rows', '.mtab', 1), ('N2 characteristic tones', '.tone.hot', 3), ('N3 parent key', '.sel.gold', 1)]),
    'Saved': ('/', 'saved', [('N1 saved views', '.svlist', 1), ('N2 a view to open', '.svopen', 1)]),
}
REGIONS = [  # name, selector (first match wins per pixel, in this order)
    ('neck', '.neck, .itb'), ('head', '.head'), ('tabs', '.tabbar'), ('description', '.vdesc'),
    ('controls', '.bar, .bmore, .mtop, .ihead'), ('summary line', '.sumrow'),
    ('below the neck', '.ppanel, .strip, .plist, .acards, .inames, .iinfo, .ito'), ('content', '.mtab, .svlist, .card'),
]
JS_BOXES = '''(sels)=>{const vis=(e)=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
  const out={};for(const s of sels){out[s]=[...document.querySelectorAll(s)].filter(vis).map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})}return out}'''
JS_DESC = '''([x,y])=>{let e=document.elementFromPoint(x,y);if(!e)return 'nothing';
  const up=(sel)=>e.closest(sel);let m;
  if(m=up('[data-root]'))return 'root marker';
  if(m=up('.neck .tile, .itb .tile, .mn-d'))return 'note marker "'+(m.textContent||'').trim().slice(0,4)+'"';
  if(m=up('.sel.gold'))return 'Key select (gold)';
  if(m=up('.seg'))return (m.getAttribute('aria-checked')==='true'?'selected cell':'cell')+' "'+m.textContent.trim().slice(0,18)+'"';
  if(m=up('.tab'))return 'tab "'+m.textContent.trim()+'"';
  if(m=up('select'))return 'menu "'+(m.selectedOptions[0]?m.selectedOptions[0].textContent:'').slice(0,18)+'"';
  if(m=up('button'))return 'button "'+(m.getAttribute('aria-label')||m.textContent).trim().slice(0,18)+'"';
  if(m=up('h1'))return 'app title';
  if(m=up('.tone.hot'))return 'highlighted tone';
  if(m=up('.cap'))return 'caption "'+m.textContent.trim()+'"';
  if(m=up('.neck'))return 'neck (strings, frets, nut)';
  return (e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:e.tagName.toLowerCase())+' "'+(e.textContent||'').trim().slice(0,18)+'"'}'''

def saliency(rgb):
    a = rgb.astype(np.float32) / 255.0
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    chans = [(r + g + b) / 3.0, r - g, b - (r + g) / 2.0]
    total = np.zeros(r.shape, np.float32)
    for ch in chans:
        m = np.zeros_like(total)
        for c, s in ((2, 8), (4, 16), (8, 32)):
            m += np.abs(gaussian_filter(ch, c) - gaussian_filter(ch, s))
        if m.max() > 0: m /= m.max()
        total += m
    total = gaussian_filter(total, 6)
    return total / total.sum()

def peaks(sal, n, radius):
    s = sal.copy(); out = []
    yy, xx = np.ogrid[:s.shape[0], :s.shape[1]]
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(s), s.shape); out.append((int(x), int(y)))
        s[(yy - y) ** 2 + (xx - x) ** 2 <= radius ** 2] = 0
    return out

def act(pg, action):
    if action == 'run':
        pg.locator('.ptable tbody tr').first.click(); pg.wait_for_timeout(300)
        pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(200)
    elif action == 'saved':
        pg.get_by_role('button', name='Saved', exact=True).first.click(); pg.wait_for_timeout(300)
    elif action == 'cshape':
        # open C: string 5 fret 3, string 4 fret 2, string 3 open, string 2 fret 1, string 1 open
        pg.evaluate('''()=>{const g=document.querySelector('.itb-g');const cells=[...g.querySelectorAll('.itb-c')];
          const per=cells.length/6;const tap=(s,f)=>cells[(s-1)*per+f].click();window.__per=per;}''')
        per = pg.evaluate('window.__per')
        for s, f in ((5, 3), (4, 2), (3, 0), (2, 1), (1, 0)):
            pg.evaluate('([s,f])=>{const cells=[...document.querySelectorAll(".itb-g .itb-c")];const per=cells.length/6;cells[(s-1)*per+f].click()}', [s, f]); pg.wait_for_timeout(80)
        pg.wait_for_timeout(300); pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(150)

def capture(b, view, size, harness=None):
    url, action, needs = VIEWS[view]; w, h, touch, dsf = SIZES[size]
    rec = {'view': view, 'size': size, 'w': w, 'h': h}
    shots = {}
    for scale in sorted({1, dsf}):
        c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=scale, has_touch=touch, is_mobile=touch)
        pg = c.new_page(); pg.goto(f'http://localhost:{PORT}{url}'); pg.wait_for_timeout(500)
        act(pg, action)
        if harness: harness(pg); pg.wait_for_timeout(250)
        fn = f'/tmp/ep_{abs(hash((view, size, scale, bool(harness))))}.png'; pg.screenshot(path=fn); shots[scale] = fn
        if scale == 1:
            sels = [s for _, s in REGIONS] + [s for _, s, _ in needs]
            rec['boxes'] = pg.evaluate(JS_BOXES, sels)
            sal = saliency(np.asarray(Image.open(fn).convert('RGB')))
            pk = peaks(sal, 3, 56 if w < 700 else 90)
            rec['finds'] = [{'x': x, 'y': y, 'what': pg.evaluate(JS_DESC, [x, y])} for x, y in pk]
            owner = np.full(sal.shape, -1, np.int16)
            for i, (name, sel) in reversed(list(enumerate(REGIONS))):
                for (x, y, bw, bh) in rec['boxes'][sel]:
                    x0, y0, x1, y1 = max(0, int(x)), max(0, int(y)), min(w, int(x + bw)), min(h, int(y + bh))
                    if x1 > x0 and y1 > y0: owner[y0:y1, x0:x1] = i
            rec['share'] = {name: round(float(sal[owner == i].sum()) * 100, 1) for i, (name, _) in enumerate(REGIONS)}
            rec['share']['background'] = round(float(sal[owner == -1].sum()) * 100, 1)
            rec['area'] = {name: round(float((owner == i).mean()) * 100, 1) for i, (name, _) in enumerate(REGIONS)}
            for f in rec['finds']:
                o = owner[min(h - 1, f['y']), min(w - 1, f['x'])]; f['region'] = REGIONS[o][0] if o >= 0 else 'background'
            nb = rec['boxes'].get(needs[0][1]) or []
            if nb:
                x, y, bw, bh = nb[0]; rec['n1_top_pct'] = round(y / h * 100, 1); rec['n1_visible_pct'] = round(max(0, min(h, y + bh) - max(0, y)) / bh * 100, 1)
        c.close()
    rec['needs'] = [(lab, [bx for bx in rec['boxes'].get(sel, [])][:n]) for lab, sel, n in needs]
    rec['img'] = shots[dsf]; rec['dsf'] = dsf
    return rec

GREEN, ORANGE = (46, 204, 113), (255, 122, 26)
def annotate(rec, title=None):
    im = Image.open(rec['img']).convert('RGB'); k = rec['dsf']; d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FB, 13 * k); W, H = im.size
    for lab, boxes in rec['needs']:
        first = True
        for (x, y, bw, bh) in boxes:
            x0, y0, x1, y1 = x * k, y * k, (x + bw) * k, (y + bh) * k
            if y0 >= H or y1 <= 0 or x0 >= W or x1 <= 0:
                continue
            pad = 3 * k
            d.rectangle([max(1, x0 - pad), max(1, y0 - pad), min(W - 2, x1 + pad), min(H - 2, y1 + pad)], outline=GREEN, width=2 * k)
            if first:
                tw = d.textlength(lab, font=f); tx = min(max(2, x0), W - tw - 8 * k); ty = max(2, y0 - 19 * k) if y0 > 24 * k else min(H - 20 * k, y1 + 4 * k)
                d.rectangle([tx - 3 * k, ty - 2 * k, tx + tw + 3 * k, ty + 16 * k], fill=GREEN); d.text((tx, ty), lab, fill=(0, 0, 0), font=f); first = False
        if not boxes or all(bx[1] * k >= H or bx[0] * k >= W for bx in boxes):
            msg = f'{lab}: below the first screen'; tw = d.textlength(msg, font=f); ty = H - (22 + 20 * [l for l, _ in rec['needs']].index(lab)) * k
            d.rectangle([4 * k, ty - 2 * k, 10 * k + tw, ty + 16 * k], fill=GREEN); d.text((7 * k, ty), msg, fill=(0, 0, 0), font=f)
    f2 = ImageFont.truetype(FB, 14 * k)
    for i, p in enumerate(rec['finds']):
        x, y, r = p['x'] * k, p['y'] * k, 13 * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=ORANGE, outline=(255, 255, 255), width=2 * k)
        t = f'F{i + 1}'; tw = d.textlength(t, font=f2); d.text((x - tw / 2, y - 8 * k), t, fill=(0, 0, 0), font=f2)
    return im

def panel(rec, width):
    im = annotate(rec); h = round(im.height * width / im.width); im = im.resize((width, h), Image.LANCZOS)
    FBt = ImageFont.truetype(FB, 22); FRt = ImageFont.truetype(FR, 17)
    sh = rec['share']; top = sorted(sh.items(), key=lambda kv: -kv[1])
    lines = [f"{rec['view']} · {rec['size']} {rec['w']}×{rec['h']}",
             'Saliency share: ' + ' · '.join(f'{n} {v:.0f}%' for n, v in top if v >= 1)[:150],
             'Finds: ' + ' · '.join(f"F{i + 1} {p['what']} [{p['region']}]" for i, p in enumerate(rec['finds']))]
    if 'n1_top_pct' in rec: lines.insert(1, f"N1 starts at {rec['n1_top_pct']:.0f}% of the screen height; {rec['n1_visible_pct']:.0f}% of it is on the first screen")
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    def wrap(l):
        out, cur = [], ''
        for wd in l.split(' '):
            t = (cur + ' ' + wd).strip()
            if tmp.textlength(t, font=FRt) > width - 12 and cur: out.append(cur); cur = wd
            else: cur = t
        return out + [cur]
    body = [w for l in lines[1:] for w in wrap(l)]
    title = lines[0]
    while tmp.textlength(title, font=FBt) > width - 12: FBt = ImageFont.truetype(FB, FBt.size - 1)
    cap = Image.new('RGB', (width, 34 + 22 * len(body) + 10), '#ffffff'); d = ImageDraw.Draw(cap)
    d.text((6, 4), title, fill='#111', font=FBt)
    for i, l in enumerate(body): d.text((6, 34 + 22 * i), l, fill='#333', font=FRt)
    out = Image.new('RGB', (width, cap.height + h), '#ffffff'); out.paste(cap, (0, 0)); out.paste(im, (0, cap.height)); return out

def sheet(panels, cols, out, pad=18, legend=True):
    rows = [panels[i:i + cols] for i in range(0, len(panels), cols)]
    W = max(sum(p.width for p in r) + pad * (len(r) + 1) for r in rows); lh = 44 if legend else 0
    H = sum(max(p.height for p in r) + pad for r in rows) + pad + lh
    s = Image.new('RGB', (W, H), '#ffffff'); d = ImageDraw.Draw(s)
    if legend:
        d.text((pad, 10), 'Green N1–N3: what the job needs the eye to find, in order.   Orange F1–F3: the three strongest spots in a bottom-up saliency model of the first screen (an estimate, not eye tracking).', fill='#111', font=ImageFont.truetype(FR, 19))
    y = pad + lh
    for r in rows:
        x = pad
        for p in r: s.paste(p, (x, y)); x += p.width + pad
        y += max(p.height for p in r) + pad
    s.save(out, optimize=True); print('wrote', out, s.size)

def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT), '-d', DIST], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    recs = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
            ph = [capture(b, v, 'phone-portrait') for v in VIEWS]; recs += ph
            sheet([panel(r, 560) for r in ph], 4, os.path.join(OUT, 'eyepath_phone.png'))
            lp = [capture(b, v, 'laptop') for v in VIEWS]; recs += lp
            sheet([panel(r, 1180) for r in lp], 2, os.path.join(OUT, 'eyepath_laptop.png'))
            sz = [capture(b, 'Scale (first run)', s) for s in ('phone-landscape', 'ipad-portrait', 'projector')]; recs += sz
            sheet([panel(sz[0], 900), panel(sz[1], 640), panel(sz[2], 1500)], 3, os.path.join(OUT, 'eyepath_sizes.png'))
            b.close()
    finally:
        srv.terminate()
    for r in recs: r.pop('img', None); r.pop('boxes', None)
    json.dump(recs, open(os.path.join(OUT, 'eyepath.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
