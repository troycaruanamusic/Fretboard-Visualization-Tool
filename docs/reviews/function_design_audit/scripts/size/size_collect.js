() => {
  // Texts, interactive targets, fills and regions for the current page state. Visible rects are clipped by overflow
  // ancestors and the viewport (first screen = the clipped rect intersects the viewport at scroll 0).
  const VW = innerWidth, VH = innerHeight;
  const cs = (e) => getComputedStyle(e);
  const clipRect = (el, r) => {
    let x1 = r.left, y1 = r.top, x2 = r.right, y2 = r.bottom;
    for (let a = el.parentElement; a; a = a.parentElement) {
      const s = cs(a);
      if (s.overflowX !== 'visible' || s.overflowY !== 'visible') {
        const b = a.getBoundingClientRect();
        if (s.overflowX !== 'visible') { x1 = Math.max(x1, b.left); x2 = Math.min(x2, b.right); }
        if (s.overflowY !== 'visible') { y1 = Math.max(y1, b.top); y2 = Math.min(y2, b.bottom); }
      }
      if (s.position === 'fixed') break;
    }
    return { x1, y1, x2, y2 };
  };
  const vis = (el) => {
    for (let a = el; a; a = a.parentElement) { const s = cs(a); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false; }
    if (el.closest('.sr')) return false;
    return true;
  };
  const inScreen = (c) => c.x2 - c.x1 > 0.5 && c.y2 - c.y1 > 0.5 && c.x2 > 0.5 && c.y2 > 0.5 && c.x1 < VW - 0.5 && c.y1 < VH - 0.5;
  const onScreenArea = (c) => Math.max(0, Math.min(c.x2, VW) - Math.max(c.x1, 0)) * Math.max(0, Math.min(c.y2, VH) - Math.max(c.y1, 0));
  const path = (el) => { const o = []; for (let a = el; a && a !== document.body && o.length < 8; a = a.parentElement) o.push(a.tagName.toLowerCase() + (a.className && typeof a.className === 'string' ? '.' + a.className.trim().split(/\s+/).join('.') : '') + (a.getAttribute('role') ? '[' + a.getAttribute('role') + ']' : '') + (a.dataset && Object.keys(a.dataset).filter(k=>k!=='auditId').length ? '{' + Object.keys(a.dataset).filter(k=>k!=='auditId').join(',') + '}' : '')); return o; };
  const rp = (el) => { const k = Object.keys(el).find((k) => k.startsWith('__reactProps')); return k ? el[k] : null; };
  const texts = [], targets = [], fills = [];
  let id = 0;
  const all = [...document.body.querySelectorAll('*')];
  for (const el of all) {
    if (['SCRIPT', 'STYLE', 'svg', 'path', 'OPTION', 'OPTGROUP'].includes(el.tagName)) continue;
    const isV = vis(el);
    if (!isV) continue;
    const tn = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim());
    const isSel = el.tagName === 'SELECT';
    const s = cs(el);
    if (tn.length || isSel) {
      let r;
      if (isSel) r = el.getBoundingClientRect();
      else { const rg = document.createRange(); rg.selectNodeContents(el); r = rg.getBoundingClientRect(); if (!r.width) r = el.getBoundingClientRect(); }
      if (r.width > 0 && r.height > 0) {
        const c = clipRect(el, r);
        const t = isSel ? (el.options[el.selectedIndex] || {}).text || '' : tn.map((n) => n.textContent).join('').trim();
        el.dataset.auditId = id;
        texts.push({ id: id++, tag: el.tagName.toLowerCase(), path: path(el), text: t.slice(0, 80), words: t.split(/\s+/).filter(Boolean).length,
          family: s.fontFamily, size: parseFloat(s.fontSize), weight: s.fontWeight, ls: s.letterSpacing, tt: s.textTransform, lh: s.lineHeight, color: s.color,
          rect: [r.left, r.top, r.width, r.height], first: inScreen(c), clipped: [c.x1, c.y1, c.x2, c.y2] });
      }
    }
    const p = rp(el);
    const hasClick = !!(p && (p.onClick || p.onPointerDown || p.onMouseDown || p.onTouchStart));
    const native = el.matches('button, select, input, textarea, a[href], summary, [role=radio], [role=tab], [role=option], [role=button], [role=checkbox], [role=switch]');
    if (native || hasClick) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) {
        const c = clipRect(el, r);
        let anc = null; for (let a = el.parentElement; a; a = a.parentElement) { const q = rp(a); if (a.matches('button, a[href], select') || (q && q.onClick)) { anc = a.tagName.toLowerCase() + '.' + (typeof a.className === 'string' ? a.className : ''); break; } }
        const inner = native ? null : [...el.querySelectorAll('button, a[href], select')].length;
        targets.push({ tag: el.tagName.toLowerCase(), role: el.getAttribute('role'), cls: typeof el.className === 'string' ? el.className : '', path: path(el),
          label: (el.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 50),
          disabled: !!el.disabled || el.getAttribute('aria-disabled') === 'true', pe: s.pointerEvents, handler: hasClick, native, anc, inner, data: Object.assign({}, el.dataset),
          rect: [r.left, r.top, r.width, r.height], first: inScreen(c), clipped: [c.x1, c.y1, c.x2, c.y2] });
      }
    }
    const bg = s.backgroundColor; const m = bg.match(/rgba?\(([^)]+)\)/); const parts = m ? m[1].split(/[ ,\/]+/).filter(Boolean) : []; const alpha = parts.length > 3 ? parseFloat(parts[3]) : (m ? 1 : 0);
    const hasImg = s.backgroundImage && s.backgroundImage !== 'none';
    if (alpha > 0 || hasImg) {
      const r = el.getBoundingClientRect();
      if (r.width > 8 && r.height > 8) {
        const c = clipRect(el, r);
        if (inScreen(c)) fills.push({ bg: alpha > 0 ? bg : null, img: hasImg ? s.backgroundImage.slice(0, 200) : null, area: onScreenArea(c), cls: typeof el.className === 'string' ? el.className : '', tag: el.tagName.toLowerCase() });
      }
    }
  }
  const R = (sel) => { const e = [...document.querySelectorAll(sel)].find((e) => vis(e)); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; };
  const necks = [...document.querySelectorAll('.neck, .nmap, .mneck')].filter((e) => vis(e)).map((e) => { const r = e.getBoundingClientRect(); return { cls: e.className, rect: [r.left, r.top, r.width, r.height], scrollW: e.scrollWidth, clientW: e.clientWidth }; });
  return { VW, VH, scrollH: document.documentElement.scrollHeight, texts, targets, fills, necks,
    regions: { head: R('.head'), tabbar: R('.tabbar:not(.sub)'), subtab: R('.tabbar.sub'), vdesc: R('.vdesc'), bars: [...document.querySelectorAll('.bar')].filter(vis).map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}), bmore: R('.bmore'), boardwrap: R('.boardwrap'), sumrow: R('.sumrow') },
    coarse: matchMedia('(pointer:coarse)').matches, hoverNone: matchMedia('(hover:none)').matches };
}
