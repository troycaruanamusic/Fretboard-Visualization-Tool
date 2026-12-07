// Collect every visible element with its own text: fg, font, effective background layers (with gradient stops).
(() => {
  const COLRE = /(rgba?\([^)]*\)|color\(srgb[^)]*\))/g;
  const parse = (s) => {
    if (!s) return null;
    let m = s.match(/^rgba?\(([^)]+)\)$/);
    if (m) { const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = s.match(/^color\(srgb\s+([^)]+)\)$/);
    if (m) { const p = m[1].split(/[\s\/]+/).filter(Boolean).map(Number); return [p[0] * 255, p[1] * 255, p[2] * 255, p.length > 3 ? p[3] : 1]; }
    if (s === 'transparent') return [0, 0, 0, 0];
    return null;
  };
  const stops = (img) => (img && img !== 'none') ? (img.match(COLRE) || []).map(parse) : [];
  const LAND = ['fc','ptable','acard','tmenu','spanel','apop','mtab','itb','pchip','vtone','tabbar','bmore','sumrow','ppanel','mneck','nmap','svrow','toast','head','iname','strip','striptrack','card','subpanel','track','ruler','labs','bar','vdesc','svlist','asheet','pall','mdl','iinfo','ihead','plist-h','neck'];
  const out = [];
  const all = document.querySelectorAll('body *');
  for (const el of all) {
    const tag = el.tagName.toLowerCase();
    if (['script','style','option','optgroup','svg','path','noscript'].includes(tag)) continue;
    let txt = '';
    if (tag === 'select') txt = el.options[el.selectedIndex] ? el.options[el.selectedIndex].text : '';
    else if (tag === 'input') txt = el.value || el.placeholder || '';
    else for (const n of el.childNodes) if (n.nodeType === 3) txt += n.textContent;
    txt = txt.replace(/\s+/g, ' ').trim();
    if (!txt) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility !== 'visible') continue;
    // visible text box
    let vis = false;
    if (tag === 'select' || tag === 'input') { const r = el.getBoundingClientRect(); vis = r.width > 2 && r.height > 2; }
    else for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) {
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) if (r.width > 1.5 && r.height > 1.5) vis = true;
    }
    if (!vis) continue;
    // clipped by an sr-only ancestor or a 1px clip box
    let clipped = false, node = el;
    const chain = [];
    while (node && node.nodeType === 1) { chain.push(node); node = node.parentElement; }
    for (const a of chain) { const r = a.getBoundingClientRect(); const c = getComputedStyle(a); if ((r.width <= 1 || r.height <= 1) && c.overflow === 'hidden') clipped = true; if (c.clip && c.clip.startsWith('rect(0')) clipped = true; }
    if (clipped) continue;
    // layers root -> self, with cumulative opacity
    const rev = chain.slice().reverse();
    let op = 1; const layers = [];
    for (const a of rev) {
      const c = getComputedStyle(a);
      op *= parseFloat(c.opacity);
      const bc = parse(c.backgroundColor);
      const st = stops(c.backgroundImage);
      let st2 = st; const bs = c.backgroundSize || '';
      const hm = bs.match(/^\S+\s+([\d.]+)px$/); if (hm && parseFloat(hm[1]) <= 6) st2 = [];
      if ((bc && bc[3] > 0) || st2.length) layers.push({ bc, st: st2, op, self: a === el, bs, underline: st2 !== st });
    }
    if (op === 0) continue;
    const cl = (e) => (e && typeof e.className === 'string') ? e.className.split(/\s+/).filter(x => x && !x.startsWith('transition') && !/^(flex|items-|justify-|relative|absolute|gap-|px-|py-|p-\d|rounded|text-sm|text-xs|font-|w-full|mb-|mt-|ml-|mr-|underline)/.test(x)).join('.') : '';
    let land = '';
    for (const a of chain.slice(1)) { const cn = typeof a.className === 'string' ? a.className.split(/\s+/) : []; const hit = cn.find(x => LAND.includes(x)); if (hit) { land = hit; break; } }
    const at = (n) => el.getAttribute(n);
    const pa = el.parentElement;
    const r = el.getBoundingClientRect();
    out.push({
      tag, cls: cl(el), pcls: pa ? pa.tagName.toLowerCase() + '.' + cl(pa) : '', land, txt: txt.slice(0, 40),
      fg: parse(cs.color), size: parseFloat(cs.fontSize), weight: parseInt(cs.fontWeight), op,
      flags: {
        root: at('data-root') === '1', sel: at('aria-selected'), chk: at('aria-checked'), pr: at('aria-pressed'),
        dis: el.disabled || at('aria-disabled') === 'true' || (op < 1 && op > 0),
        tile: el.classList.contains('tile') || el.classList.contains('mn-d'), ruler: !!el.closest('[data-ruler]'), rulerOn: !!el.closest('[data-ruler][data-on]'),
        inFc: !!el.closest('.fc,.itb-c,.mn-c,.nm-c'), lit: !!el.closest('.lit,.on'), hot: !!el.closest('.tone.hot'), pyours: el.classList.contains('pyours'),
        fretnum: !!(pa && pa.classList.contains('grid') && el.style.height === '24px'), border: cs.borderTopStyle !== 'none' && parseFloat(cs.borderTopWidth) > 0,
        bshadow: cs.boxShadow !== 'none', offscreen: r.bottom < 0 || r.top > innerHeight
      },
      layers
    });
  }
  return out;
})()
