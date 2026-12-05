"""Colour math shared by the audit scripts. Copied from the repo's docs/reviews/cvd_caged_2026-11-29/cvd_option.py
(Machado, Oliveira & Fernandes 2009, severity 1.0, applied in linear sRGB; CIEDE2000; WCAG 2 relative luminance)."""
import math
M = {'protan': [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
     'deutan': [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
     'tritan': [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}
VISIONS = ('normal', 'deutan', 'protan', 'tritan')
def h2rgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def unlin(c): c = max(0, min(1, c)); return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
def sim_lin(l, kind):
    if kind == 'normal': return list(l)
    if kind == 'gray':
        y = relY(l); return [y, y, y]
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
def cr_lin(a, b): A, B = relY(a) + .05, relY(b) + .05; return max(A, B) / min(A, B)
# WCAG relative luminance uses the sRGB coefficients 0.2126/0.7152/0.0722 (difference from the above is < 0.01 %).
def wcag_lum(rgb255):
    return relY([lin(c / 255) for c in rgb255[:3]])
def cr(rgb1, rgb2):
    A, B = wcag_lum(rgb1) + .05, wcag_lum(rgb2) + .05; return max(A, B) / min(A, B)
def hx(rgb255): return '#' + ''.join('%02X' % max(0, min(255, round(c))) for c in rgb255[:3])
def rgb(h): return [c * 255 for c in h2rgb(h)]
def over(top, bottom):
    """Source-over in sRGB (as browsers composite). top: [r,g,b,a], bottom: opaque [r,g,b]."""
    a = top[3] if len(top) > 3 else 1
    return [top[i] * a + bottom[i] * (1 - a) for i in range(3)]
def simhex(h, kind): return tohex(sim(h, kind))
def de(h1, h2, kind='normal'): return de2000(lab(sim(h1, kind)), lab(sim(h2, kind)))
def Lstar(h, kind='normal'): return lab(sim(h, kind))[0]
