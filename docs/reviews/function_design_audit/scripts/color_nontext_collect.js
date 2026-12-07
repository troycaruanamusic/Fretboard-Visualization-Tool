() => {
  const parse = (s) => { let m = s.match(/^rgba?\(([^)]+)\)$/); if (m) { const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = s.match(/^color\(srgb\s+([^)]+)\)$/); if (m) { const p = m[1].split(/[\s\/]+/).filter(Boolean).map(Number); return [p[0]*255, p[1]*255, p[2]*255, p.length > 3 ? p[3] : 1]; } return null; };
  const over = (t, b) => [0,1,2].map(i => t[i]*t[3] + b[i]*(1-t[3]));
  const effBg = (el, incl) => { const ch = []; let n = incl ? el : el.parentElement; while (n && n.nodeType === 1) { ch.push(n); n = n.parentElement; }
    let c = [255,255,255]; for (const a of ch.reverse()) { const bc = parse(getComputedStyle(a).backgroundColor); if (bc && bc[3] > 0) c = over(bc, c); } return c; };
  const ctx = (el) => { const a = el.closest('.spanel,.bmore,.card,.ppanel,.plist,.acard,.ptable-w,.sumrow,.bar,.head,.tabbar,.mtop,.ihead,.itb,.neck'); return a ? a.className.split(' ')[0] : 'page'; };
  const S = {};
  const q = (s) => document.querySelector(s);
  const neck = q('.neck'); if (neck) S.neck_bg = effBg(neck, true);
  const fcs = [...document.querySelectorAll('.neck .fc')];
  const f0 = fcs.find(e => e.style.borderInlineEnd && e.style.borderInlineEnd.includes('5px')); if (f0) { const cs = getComputedStyle(f0); S.nut = parse(cs.borderInlineEndColor); S.nut_cell_bg = effBg(f0, true); }
  const f1 = fcs.find(e => e.style.borderInlineEnd && e.style.borderInlineEnd.includes('2px')); if (f1) { S.fret = parse(getComputedStyle(f1).borderInlineEndColor); S.fret_cell_bg = effBg(f1, true); const str = f1.querySelector('div.absolute'); if (str) S.string = parse(getComputedStyle(str).backgroundColor); }
  const inl = q('.neck .inlay'); if (inl) S.inlay = parse(getComputedStyle(inl).backgroundColor);
  const rl = [...document.querySelectorAll('[data-ruler]')]; const on = rl.find(e => e.dataset.on), off = rl.find(e => !e.dataset.on);
  if (off) { S.ruler_unlit = parse(getComputedStyle(off).borderBottomColor); S.ruler_bg = effBg(off, true); }
  if (on) S.ruler_lit = parse(getComputedStyle(on).borderBottomColor);
  const open = [...document.querySelectorAll('.neck .tile')].find(e => getComputedStyle(e).borderTopStyle !== 'none' && parseFloat(getComputedStyle(e).borderTopWidth) > 0);
  if (open) S.open_border = parse(getComputedStyle(open).borderTopColor);
  const tsel = q('.tabbar:not(.sub) .tab[aria-selected="true"]'); if (tsel) { S.tab_ul = parse(getComputedStyle(tsel).borderBottomColor); S.tab_bg = effBg(tsel, true); S.tabbar_line = parse(getComputedStyle(tsel.parentElement).borderBottomColor); }
  const ssub = q('.tabbar.sub .tab[aria-selected="true"]'); if (ssub) { S.subtab_ul = parse(getComputedStyle(ssub).borderBottomColor); S.subtab_fill = effBg(ssub, true); S.subtab_out = effBg(ssub, false); }
  S.controls = [];
  for (const el of document.querySelectorAll('select.sel, .btn, .chip, .track, .svin')) {
    const cs = getComputedStyle(el); const r = el.getBoundingClientRect(); if (r.width < 2) continue;
    S.controls.push({ kind: el.tagName === 'SELECT' ? (el.classList.contains('gold') ? 'sel.gold' : 'sel') : el.classList.contains('track') ? 'track' : el.classList.contains('svin') ? 'input' : el.classList.contains('chip') ? 'chip' : 'btn',
      pressed: el.getAttribute('aria-pressed'), dis: el.disabled, border: parse(cs.borderTopColor), bw: parseFloat(cs.borderTopWidth), fill: parse(cs.backgroundColor), out: effBg(el, false), ctx: ctx(el) });
  }
  S.segs = [];
  for (const el of document.querySelectorAll('.seg')) { const cs = getComputedStyle(el); S.segs.push({ chk: el.getAttribute('aria-checked'), fill: parse(cs.backgroundColor), track: effBg(el, false), shadow: cs.boxShadow, dis: el.disabled, ctx: ctx(el) }); }
  S.sw = [];
  for (const el of document.querySelectorAll('.pchip-sw, .vsw')) { const cs = getComputedStyle(el); S.sw.push({ kind: el.className.split(' ')[0], fill: parse(cs.backgroundColor), img: cs.backgroundImage, out: effBg(el, false), on: !!el.closest('.on,.lit') }); }
  S.cards = [];
  for (const el of document.querySelectorAll('.acard.lit, .pall.lit, .pchip.on, .svrow.on, .iname.on, .ptable tr.on td:first-child')) { const cs = getComputedStyle(el); S.cards.push({ kind: el.className || el.tagName, fill: effBg(el, true), out: effBg(el, false), shadow: cs.boxShadow }); }
  return S;
}
