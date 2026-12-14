import os, math
from sk import S, C
import fonts
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from fontTools.ttLib import TTFont as _FT

_M = {}
def fm(font):
    if font not in _M:
        f = _FT(os.path.join(fonts.F, fonts.MAP[font] + '.ttf'))
        u = f['head'].unitsPerEm; o = f['OS/2']; h = f['hhea']
        _M[font] = dict(xh=o.sxHeight / u, cap=o.sCapHeight / u, asc=h.ascent / u, desc=-h.descent / u)
    return _M[font]

def tw(s, text, font, size):
    return pdfmetrics.stringWidth(text, font, size)

def chars(s, x, y, text, font, size, color='x', spacing=0.0, kern=None):
    """draw letter by letter; spacing in em; kern = dict index->em adjustment applied before char i"""
    xx = x
    for i, ch in enumerate(text):
        if kern and i in kern: xx += kern[i] * size
        s.text(xx, y, ch, size, color, font)
        xx += tw(s, ch, font, size) + spacing * size
    return xx

def lin(s, x, y, w, h, cols, r=3, angle=0):
    cv = s.c; cv.saveState(); p = cv.beginPath()
    p.roundRect(s.X(x), s.Y(y + h), s.d(w), s.d(h), s.d(r)); cv.clipPath(p, stroke=0, fill=0)
    cx, cy = x + w / 2, y + h / 2; a = math.radians(angle); L = (abs(w * math.cos(a)) + abs(h * math.sin(a))) / 2
    x0, y0, x1, y1 = cx - L * math.cos(a), cy - L * math.sin(a), cx + L * math.cos(a), cy + L * math.sin(a)
    cv.linearGradient(s.X(x0), s.Y(y0), s.X(x1), s.Y(y1), [C(c) for c in cols], extend=True)
    cv.restoreState()

def rad(s, x, y, w, h, cols, r=3, cx=None, cy=None, rr=None):
    cv = s.c; cv.saveState(); p = cv.beginPath()
    p.roundRect(s.X(x), s.Y(y + h), s.d(w), s.d(h), s.d(r)); cv.clipPath(p, stroke=0, fill=0)
    cx = x + w / 2 if cx is None else cx; cy = y + h / 2 if cy is None else cy; rr = rr or max(w, h) * 0.6
    cv.radialGradient(s.X(cx), s.Y(cy), s.d(rr), [C(c) for c in cols], extend=True)
    cv.restoreState()

def conic(s, cx, cy, r, cols, steps=120):
    from colorx import mix
    n = len(cols) - 1
    for i in range(steps):
        t = i / steps; seg = min(int(t * n), n - 1); lt = t * n - seg
        col = mix(cols[seg], cols[seg + 1], lt)
        a0 = 90 - 360 * i / steps; a1 = 90 - 360 * (i + 1.15) / steps
        pts = [(cx, cy), (cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))),
               (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))]
        s.pline(pts, c=None, fill=col, close=True)

def blob(s, cx, cy, r, col, alpha=0.12, n=10):
    for k in range(n, 0, -1):
        s.circ(cx, cy, r * k / n, col, None, alpha=alpha)

def sw(s, x, y, w, h, col, r=2, stroke=None, label=None, lc=None, size=4.2, font='MonoR'):
    s.rect(x, y, w, h, col, stroke, r=r, lw=0.5)
    if label:
        from colorx import lum
        lc = lc or ('x' if lum(col) > 0.4 else 'w')
        s.text(x + w / 2, y + h - 2.2, label, size, lc, font, 'c')

def guide(s, x1, x2, y, c='a', label=None, lw=0.5, dash=1.2, side='r', size=3.8):
    s.line(x1, y, x2, y, c, lw, dash)
    if label:
        if side == 'r': s.text(x2 + 1, y + 1.3, label, size, c, 'Inter-Medium')
        else: s.text(x1 - 1, y + 1.3, label, size, c, 'Inter-Medium', 'r')
