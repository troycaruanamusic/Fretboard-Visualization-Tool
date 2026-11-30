"""Color-vision-safe CAGED option: candidate search and figures (mock-up round, 29 Nov 2026).

Same method as ../competitor_2026-11-29/cvd_sim.py (review §6.1): Machado, Oliveira & Fernandes (2009) dichromacy
matrices at severity 1.0, applied in linear sRGB; pair distance as CIEDE2000; WCAG 2 contrast. Tritanopia is added as a
check (it is rare; it is reported, not optimised for). The functions are copied, not imported, because cvd_sim.py runs
its report on import.

  python3 cvd_option.py            # search (seeded, repeatable), then print every figure and write figures.json
  python3 cvd_option.py --report   # figures only, for the values shipped in core/design.css (v0.55 build round: the
                                   # current palettes, the Colour-blind block, ink and board read from the CSS; writes
                                   # figures_shipped.json; the mock-up's own run is figures.txt / figures.json)

A ΔE2000 under about 10 is read as hard to tell apart at marker size: a judgment, as in the review. No color-blind
person has looked at either set.
"""
import itertools, json, math, random, sys

# ---- colour science (as cvd_sim.py) -------------------------------------------------------------------------------
M = {'protan': [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
     'deutan': [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
     'tritan': [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}
VISIONS = ('normal', 'deutan', 'protan', 'tritan')
def h2rgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def unlin(c): c = max(0, min(1, c)); return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
def sim_lin(l, kind):
    if kind == 'normal': return l
    m = M[kind]; return [max(0, min(1, sum(m[i][j] * l[j] for j in range(3)))) for i in range(3)]
def sim(h, kind): return sim_lin([lin(c) for c in h2rgb(h)], kind)
def tohex(l): return '#' + ''.join('%02X' % round(unlin(c) * 255) for c in l)
def lab(l):
    X = 0.4124564 * l[0] + 0.3575761 * l[1] + 0.1804375 * l[2]; Y = 0.2126729 * l[0] + 0.7151522 * l[1] + 0.0721750 * l[2]
    Z = 0.0193339 * l[0] + 0.1191920 * l[1] + 0.9503041 * l[2]
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(X / 0.95047), f(Y), f(Z / 1.08883); return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))
def de2000(a, b):
    L1, a1, b1 = a; L2, a2, b2 = b
    C1 = math.hypot(a1, b1); C2 = math.hypot(a2, b2); Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p = (1 + G) * a1; a2p = (1 + G) * a2; C1p = math.hypot(a1p, b1); C2p = math.hypot(a2p, b2)
    h = lambda x, y: 0 if (x == 0 and y == 0) else math.degrees(math.atan2(y, x)) % 360
    h1 = h(a1p, b1); h2 = h(a2p, b2); dL = L2 - L1; dC = C2p - C1p
    dh = 0 if C1p * C2p == 0 else (h2 - h1 if abs(h2 - h1) <= 180 else (h2 - h1 - 360 if h2 - h1 > 180 else h2 - h1 + 360))
    dH = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dh / 2))
    Lb = (L1 + L2) / 2; Cbp = (C1p + C2p) / 2
    hb = h1 + h2 if C1p * C2p == 0 else ((h1 + h2) / 2 if abs(h1 - h2) <= 180 else ((h1 + h2 + 360) / 2 if h1 + h2 < 360 else (h1 + h2 - 360) / 2))
    T = 1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb)) + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63))
    dth = 30 * math.exp(-((hb - 275) / 25) ** 2); Rc = 2 * math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7))
    Sl = 1 + 0.015 * (Lb - 50) ** 2 / math.sqrt(20 + (Lb - 50) ** 2); Sc = 1 + 0.045 * Cbp; Sh = 1 + 0.015 * Cbp * T
    Rt = -math.sin(math.radians(2 * dth)) * Rc
    return math.sqrt((dL / Sl) ** 2 + (dC / Sc) ** 2 + (dH / Sh) ** 2 + Rt * (dC / Sc) * (dH / Sh))
def relY(l): return 0.2126729 * l[0] + 0.7151522 * l[1] + 0.0721750 * l[2]
def cr(a, b): A, B = relY(a) + .05, relY(b) + .05; return max(A, B) / min(A, B)

# OKLCH -> sRGB (for the search only; the sets are recorded as hex)
def oklch_hex(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3; m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
    g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
    bl = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076949142 * s_
    if min(r, g, bl) < -1e-4 or max(r, g, bl) > 1 + 1e-4: return None
    return tohex([r, g, bl])

# ---- the palettes ---------------------------------------------------------------------------------------------------
# Current (core/design.css). Stage has no CAGED values of its own: it inherits Dark's. Board = --panel2, the neck's ground
# (neck.jsx). The review's cvd_sim.py used --panel; ΔE figures do not depend on it, fill-on-board figures do.
THEMES = {
    'dark':     {'ink': '#16232F', 'board': '#1B2530', 'edge': None},
    'stage':    {'ink': '#1A0C0E', 'board': '#1E1013', 'edge': None},
    'light':    {'ink': '#16232F', 'board': '#F6F9FC', 'edge': 'rgba(21,32,44,.45)'},
    'contrast': {'ink': '#000000', 'board': '#FFFFFF', 'edge': '#000000'},
}
CURRENT = {
    'dark':     {'C': '#E5766B', 'A': '#E9A15C', 'G': '#DDD05A', 'E': '#7FA8E6', 'D': '#7CC68D'},
    'light':    {'C': '#DC6A5F', 'A': '#D98A3A', 'G': '#BFA91E', 'E': '#6690D8', 'D': '#4FA864'},
    'contrast': {'C': '#E5483A', 'A': '#F08A00', 'G': '#E2C400', 'E': '#4A86E8', 'D': '#2FAE4E'},
}
CURRENT['stage'] = CURRENT['dark']
# The proposed set: one for all four themes (the search below found no gain from a dark and a light set; see the round
# record). Kept here so --report reproduces the figures without searching.
CANDIDATE = {'safe': {'C': '#E57697', 'A': '#FFC08B', 'G': '#9E9001', 'E': '#6B9CF9', 'D': '#6FDDDC'}}

L5 = 'CAGED'
ADJ = [('C', 'A'), ('A', 'G'), ('G', 'E'), ('E', 'D'), ('D', 'C')]   # windows adjoin on the neck C·A·G·E·D·C
ALL = list(itertools.combinations(L5, 2))

def figures(pal, theme):
    t = THEMES[theme]; out = {}
    for v in VISIONS:
        s = {k: sim(pal[k], v) for k in L5}
        ink, board = sim(t['ink'], v), sim(t['board'], v)
        de = {x + '–' + y: round(de2000(lab(s[x]), lab(s[y])), 1) for x, y in ALL}
        de.update({y + '–' + x: d for k, d in list(de.items()) for x, y in [k.split('–')]})
        out[v] = {
            'seen_as': {k: tohex(s[k]) for k in L5},
            'adjacent': {x + '–' + y: de[x + '–' + y] for x, y in ADJ},
            'lowest_adjacent': min(de[x + '–' + y] for x, y in ADJ),
            'lowest_any': min(((x + '–' + y, de[x + '–' + y]) for x, y in ALL), key=lambda kv: kv[1]),
            'ink_on_fill': {k: round(cr(s[k], ink), 1) for k in L5},
            'fill_on_board': {k: round(cr(s[k], board), 1) for k in L5},
        }
    return out

# ---- search ---------------------------------------------------------------------------------------------------------
# Each letter keeps a hue family near its current one: C a warm red-pink, A orange-peach, G yellow-olive, E blue, D green
# to cyan (D moves most: under red-green loss green and red merge, so D goes toward turquoise). OKLCH hue ranges, and a
# chroma floor so each still reads as a colour, not the Neutral dots' greys; a cap of 0.15 keeps out neon.
HUES = {'C': (0, 30), 'A': (50, 75), 'G': (95, 112), 'E': (240, 262), 'D': (150, 200)}
CMIN = {'C': 0.10, 'A': 0.10, 'G': 0.09, 'E': 0.09, 'D': 0.07}
CMAX = 0.15
TRITAN_WEIGHT = 1.6     # tritanopia is rare (about 1 in 10,000 or fewer): its ΔE counts at 1/1.6 in the objective
BOARD_FLOOR = 1.5       # Light and High contrast: fill against the board, typical vision (the dot edge does the rest)

def score(pal, themes=tuple(THEMES)):
    """(worst ΔE of any two windows, worst adjacent ΔE) over typical, deutan, protan and weighted tritan, across the
    four themes. The any-pair figure leads: in All every window is on the neck at once. Constraints give -inf:
    label ink on every fill at 4.6 : 1 or more (typical, deutan, protan); fill on the light boards at BOARD_FLOOR."""
    worst, worst_any = 1e9, 1e9
    for theme in themes:
        t = THEMES[theme]
        for v in VISIONS:
            s = {k: sim(pal[k], v) for k in L5}; ink = sim(t['ink'], v); board = sim(t['board'], v)
            if v != 'tritan' and min(cr(s[k], ink) for k in L5) < 4.6: return -1e9, 0
            if v == 'normal' and t['edge'] and min(cr(s[k], board) for k in L5) < BOARD_FLOOR: return -1e9, 0
            labs = {k: lab(s[k]) for k in L5}
            w = TRITAN_WEIGHT if v == 'tritan' else 1
            worst = min(worst, w * min(de2000(labs[x], labs[y]) for x, y in ADJ))
            worst_any = min(worst_any, w * min(de2000(labs[x], labs[y]) for x, y in ALL))
    return worst_any, worst

def to_oklch(hx):
    l = [lin(c) for c in h2rgb(hx)]
    lm = 0.4122214708 * l[0] + 0.5363325363 * l[1] + 0.0514459929 * l[2]
    mm = 0.2119034982 * l[0] + 0.6806995451 * l[1] + 0.1073969566 * l[2]
    sm = 0.0883024619 * l[0] + 0.2817188376 * l[1] + 0.6299787005 * l[2]
    l_, m_, s_ = lm ** (1 / 3), mm ** (1 / 3), sm ** (1 / 3)
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    b = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return [L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360]

def search(seed=7, iters=50000, minL=0.62, maxL=0.90):
    rnd = random.Random(seed)
    def col(L, C, H): return oklch_hex(L, min(C, CMAX), H)
    def rand_col(k):
        while True:
            h = col(rnd.uniform(minL, maxL), rnd.uniform(CMIN[k], 0.2), rnd.uniform(*HUES[k]))
            if h: return h
    best, bestsc = None, (-1e9, 0)
    for _ in range(iters):
        pal = {k: rand_col(k) for k in L5}
        sc = score(pal)
        if sc > bestsc: best, bestsc = pal, sc
    cur = {k: to_oklch(best[k]) for k in L5}          # local refinement, one letter at a time
    for step in (0.02, 0.01, 0.005):
        for _ in range(4000):
            k = rnd.choice(L5); L, C, H = cur[k]
            nL = min(maxL, max(minL, L + rnd.uniform(-step, step))); nC = max(CMIN[k], C + rnd.uniform(-step, step))
            nH = min(HUES[k][1], max(HUES[k][0], H + rnd.uniform(-step * 300, step * 300)))
            hx = col(nL, nC, nH)
            if not hx: continue
            trial = dict(best); trial[k] = hx
            sc = score(trial)
            if sc > bestsc: best, bestsc, cur[k] = trial, sc, [nL, nC, nH]
    return best, bestsc

# ---- the shipped values (v0.55) -----------------------------------------------------------------------------------
# --report reads core/design.css, so the figures are of what the app draws, not of a copy kept here: each theme's CAGED
# set (Stage inherits Dark's), its ink and the neck's ground (--panel2), and the :root[data-dots="cb"] block.
CSS = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', '..', 'core', 'design.css')
def shipped():
    import re
    css = open(CSS, encoding='utf-8').read()
    def block(sel):
        m = re.search(re.escape(sel) + r'\{([^}]*)\}', css)
        if not m: sys.exit(f'design.css: no block {sel}')
        return dict(re.findall(r'--([a-zA-Z0-9-]+):([^;]+)', m.group(1)))
    blocks = {'dark': block(':root,:root[data-theme="dark"]'), 'stage': block(':root[data-theme="stage"]'),
              'light': block(':root[data-theme="light"]'), 'contrast': block(':root[data-theme="contrast"]')}
    cb = block(':root[data-dots="cb"]')
    cur, themes = {}, {}
    for t, b in blocks.items():
        src = b if 'c-C' in b else blocks['dark']
        cur[t] = {k: src['c-' + k].strip().upper() for k in L5}
        themes[t] = {'ink': b['ink'].strip(), 'board': b['panel2'].strip(), 'edge': THEMES[t]['edge']}
    return cur, {k: cb['c-' + k].strip().upper() for k in L5}, themes

def main():
    report = {}
    out = 'figures.json'
    if '--report' in sys.argv:
        cur, cbset, themes = shipped()
        CURRENT.update(cur); THEMES.update(themes); CANDIDATE['safe'] = cbset
        print('shipped values from core/design.css: Colour-blind', cbset)
        out = 'figures_shipped.json'
    if '--report' not in sys.argv:
        pal, sc = search()
        print(f'search: worst any pair ΔE {sc[0]:.1f} (tritan weighted), worst adjacent {sc[1]:.1f} ->', pal)
        CANDIDATE['safe'] = pal
    for theme in THEMES:
        for label, pal in (('current', CURRENT[theme]), ('safe', CANDIDATE['safe'])):
            f = figures(pal, theme); report[f'{theme}|{label}'] = {'palette': pal, **f}
            print(f'\n== {theme} · {label}', pal)
            for v in VISIONS:
                r = f[v]
                print(f'  {v:7s} adj', r['adjacent'], f"low {r['lowest_adjacent']} | any {r['lowest_any']}")
                print(f'          ink', r['ink_on_fill'], '| board', r['fill_on_board'])
    json.dump({'candidate': CANDIDATE, 'figures': report}, open(out, 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
