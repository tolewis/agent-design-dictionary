"""Chart kit for data-visualization tiles (120 x 78 sketch units, y down)."""
import math, random, json, os
import numpy as np
from sk import C, COL
from colorx import mix

SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc, hint=None):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, hint, fn)); return fn
    return deco

# ---- palette ----
A, A2, A3, A4 = '#4F46E5', '#818CF8', '#C7D2FE', '#E0E7FF'
TEAL, AMB, PINK, VIO, GRY = '#14B8A6', '#F59E0B', '#EC4899', '#A78BFA', '#A3ABB7'
CAT = [A, TEAL, AMB, PINK, VIO, GRY]
UP, DN = '#12A574', '#E5484D'
def seq(t):  # light -> deep indigo
    t = max(0, min(1, t))
    return mix('#EEF0FF', '#818CF8', t / 0.55) if t < 0.55 else mix('#818CF8', '#28237A', (t - 0.55) / 0.45)
def div(t):  # -1..1 red - grey - indigo
    t = max(-1, min(1, t))
    return mix('#F1F2F5', '#E5484D', -t) if t < 0 else mix('#F1F2F5', '#4F46E5', t)

def rng(seed): return random.Random(seed)
def nrng(seed): return np.random.default_rng(seed)

def lbl(s, x, y, t, c='k', size=3.4, a='c', f='Inter-SemiBold'): s.text(x, y, t, size, c, f, a)
def mono(s, x, y, t, c='d', size=3.0, a='c'): s.text(x, y, t, size, c, 'MonoR', a)

def poly(s, pts, fill, stroke=None, lw=0.4, alpha=None):
    s.pline(pts, c=stroke, lw=lw, fill=fill, close=True, alpha=alpha)
def path(s, pts, c=A, lw=0.9, dash=None, alpha=None):
    cv = s.c; cv.saveState()
    if alpha is not None: cv.setStrokeAlpha(alpha)
    s.pline(pts, c=c, lw=lw, dash=dash); cv.restoreState()
def dot(s, x, y, r=1.1, fill=A, stroke='w', lw=0.35, alpha=None):
    s.circ(x, y, r, fill=fill, stroke=stroke, lw=lw, alpha=alpha)
def box(s, x, y, w, h, fill=A, stroke=None, lw=0.4, r=0, alpha=None):
    if h < 0: y, h = y + h, -h
    if w < 0: x, w = x + w, -w
    s.rect(x, y, w, h, fill, stroke, r=r, lw=lw, alpha=alpha)

def arcpts(cx, cy, r, a0, a1, n=None):
    # angles in degrees, 0 = up (12 o'clock), clockwise
    n = n or max(4, int(abs(a1 - a0) / 4))
    return [(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)),
             cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def wedge(s, cx, cy, r0, r1, a0, a1, fill, stroke='w', lw=0.5):
    pts = arcpts(cx, cy, r1, a0, a1) + (arcpts(cx, cy, r0, a1, a0) if r0 > 0 else [(cx, cy)])
    poly(s, pts, fill, stroke, lw)

def band(s, x0, t0, b0, x1, t1, b1, fill, alpha=0.5):
    """Sankey-like ribbon from (x0, t0..b0) to (x1, t1..b1)."""
    cv = s.c; cv.saveState(); cv.setFillColor(C(fill)); cv.setFillAlpha(alpha)
    xm = (x0 + x1) / 2; X, Y = s.X, s.Y
    p = cv.beginPath(); p.moveTo(X(x0), Y(t0))
    p.curveTo(X(xm), Y(t0), X(xm), Y(t1), X(x1), Y(t1)); p.lineTo(X(x1), Y(b1))
    p.curveTo(X(xm), Y(b1), X(xm), Y(b0), X(x0), Y(b0)); p.close()
    cv.drawPath(p, stroke=0, fill=1); cv.restoreState()

def smooth(xs, ys, n=6):
    """Catmull-Rom resample."""
    P = list(zip(xs, ys)); out = []
    for i in range(len(P) - 1):
        p0 = P[max(i - 1, 0)]; p1 = P[i]; p2 = P[i + 1]; p3 = P[min(i + 2, len(P) - 1)]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(P[-1]); return out

def walk(seed, n, start=50, vol=4, drift=0.6):
    r = rng(seed); v = start; out = []
    for _ in range(n):
        out.append(v); v += r.gauss(drift, vol)
    return out

def kde(data, xs, bw):
    d = np.asarray(data)[:, None]; x = np.asarray(xs)[None, :]
    return np.exp(-0.5 * ((x - d) / bw) ** 2).sum(0) / (len(data) * bw * math.sqrt(2 * math.pi))

class P:
    """Plot area mapping data -> sketch units."""
    def __init__(self, s, x0=17, y0=7, x1=113, y1=64, xd=(0, 1), yd=(0, 1), ylog=False, xlog=False):
        self.s, self.x0, self.y0, self.x1, self.y1 = s, x0, y0, x1, y1
        self.xd, self.yd, self.ylog, self.xlog = xd, yd, ylog, xlog
    def x(self, v):
        a, b = self.xd
        if self.xlog: v, a, b = math.log10(v), math.log10(a), math.log10(b)
        return self.x0 + (v - a) / (b - a) * (self.x1 - self.x0)
    def y(self, v):
        a, b = self.yd
        if self.ylog: v, a, b = math.log10(v), math.log10(a), math.log10(b)
        return self.y1 - (v - a) / (b - a) * (self.y1 - self.y0)
    def grid(self, yt=None, xt=None, fmt=None, xfmt=None, c='#E6E8EC', lw=0.3, labels=True, xlabels=True, base=True, size=2.9):
        s = self.s
        for v in (yt or []):
            Y = self.y(v); s.line(self.x0, Y, self.x1, Y, c, lw)
            if labels: mono(s, self.x0 - 1.6, Y + 1.0, fmt(v) if fmt else str(v), 'd', size, 'r')
        for v in (xt or []):
            X = self.x(v)
            if xlabels: mono(s, X, self.y1 + 4.4, xfmt(v) if xfmt else str(v), 'd', size, 'c')
        if base: s.line(self.x0, self.y1, self.x1, self.y1, '#9AA3AF', 0.45)
    def vgrid(self, xt, c='#E6E8EC', lw=0.3):
        for v in xt: self.s.line(self.x(v), self.y0, self.x(v), self.y1, c, lw)
    def line(self, xs, ys, c=A, lw=0.9, dash=None, sm=False, alpha=None):
        pts = [(self.x(a), self.y(b)) for a, b in zip(xs, ys)]
        if sm: pts = smooth([p[0] for p in pts], [p[1] for p in pts])
        path(self.s, pts, c, lw, dash, alpha); return pts
    def area(self, xs, ys, base=None, c=A, alpha=0.25, sm=False, top=None):
        pts = [(self.x(a), self.y(b)) for a, b in zip(xs, ys)]
        if sm: pts = smooth([p[0] for p in pts], [p[1] for p in pts])
        if base is None: bpts = [(pts[-1][0], self.y1), (pts[0][0], self.y1)]
        else:
            bpts = [(self.x(a), self.y(b)) for a, b in zip(xs, base)]
            if sm: bpts = smooth([p[0] for p in bpts], [p[1] for p in bpts])
            bpts = bpts[::-1]
        poly(self.s, pts + bpts, c, None, alpha=alpha); return pts

MONTHS = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
MON3 = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# ---- US map ----
_US = json.load(open(os.path.join(os.path.dirname(__file__), 'us_states.json')))
def us_map(s, x, y, w, fill_fn, stroke='w', lw=0.25, skip=()):
    bx0, by0, bx1, by1 = _US['bbox']; k = w / (bx1 - bx0)
    cents = {}
    for name, rings in _US['states'].items():
        if name in skip or not rings: continue
        f = fill_fn(name)
        best = None
        for r in rings:
            pts = [(x + (a - bx0) * k, y + (b - by0) * k) for a, b in r]
            if f or stroke: poly(s, pts, f, stroke, lw)
            ar = abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2
            if best is None or ar > best[0]:
                cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
                best = (ar, cx, cy)
        cents[name] = best
    return cents, (by1 - by0) * k
US_NAMES = [k for k, v in _US['states'].items() if v]

def albers(lon, lat):
    """d3.geoAlbersUsa lower-48 piece: scale 1300, translate [487.5, 305] (us-atlas albers files)."""
    r = math.radians; p1, p2 = r(29.5), r(45.5)
    n = (math.sin(p1) + math.sin(p2)) / 2; Cc = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    def raw(lo, la):
        rho = math.sqrt(Cc - 2 * n * math.sin(r(la))) / n; th = n * r(lo)
        return rho * math.sin(th), -rho * math.cos(th)
    xc, yc = raw(-0.6, 38.7); x, y = raw(lon + 96, lat)
    return 487.5 + 1300 * (x - xc), 305 - 1300 * (y - yc)
def us_xy(x, y, w, lon, lat):
    bx0, by0, bx1, by1 = _US['bbox']; k = w / (bx1 - bx0); px, py = albers(lon, lat)
    return x + (px - bx0) * k, y + (py - by0) * k
CITIES = {'New York': (-74.0, 40.71, 8.3), 'Los Angeles': (-118.24, 34.05, 3.9), 'Chicago': (-87.63, 41.88, 2.7),
          'Houston': (-95.37, 29.76, 2.3), 'Phoenix': (-112.07, 33.45, 1.6), 'Philadelphia': (-75.17, 39.95, 1.6),
          'San Antonio': (-98.49, 29.42, 1.5), 'Dallas': (-96.8, 32.78, 1.3), 'San Jose': (-121.89, 37.34, 1.0),
          'Seattle': (-122.33, 47.61, 0.75), 'Denver': (-104.99, 39.74, 0.72), 'Atlanta': (-84.39, 33.75, 0.5),
          'Miami': (-80.19, 25.76, 0.45), 'Boston': (-71.06, 42.36, 0.65), 'Minneapolis': (-93.27, 44.98, 0.43),
          'Nashville': (-86.78, 36.16, 0.69)}

def rtext(s, x, y, t, size=3.0, c='d', font='MonoR', angle=90, anchor='c'):
    cv = s.c; cv.saveState(); cv.translate(s.X(x), s.Y(y)); cv.rotate(angle)
    cv.setFillColor(C(c)); cv.setFont(font, s.d(size))
    {'c': cv.drawCentredString, 'l': cv.drawString, 'r': cv.drawRightString}[anchor](0, 0, t); cv.restoreState()
def marker(s, x, y, kind, r=1.3, fill=A, stroke='w', lw=0.3):
    if kind == 'o': s.circ(x, y, r, fill, stroke, lw)
    elif kind == 's': s.rect(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8, fill, stroke, r=0.2, lw=lw)
    elif kind == '^': poly(s, [(x, y - r * 1.15), (x + r * 1.1, y + r * 0.8), (x - r * 1.1, y + r * 0.8)], fill, stroke, lw)
    elif kind == 'd': poly(s, [(x, y - r * 1.2), (x + r * 1.0, y), (x, y + r * 1.2), (x - r * 1.0, y)], fill, stroke, lw)
def callout(s, x, y, w, h, lines, fill='x', tc='w', size=3.0):
    s.shadow(x, y, w, h, r=1.2, lvl=1); s.rect(x, y, w, h, fill, None, r=1.2)
    for i, (t, f, cc) in enumerate(lines):
        s.text(x + 2, y + 4.2 + i * 4.4, t, size, cc or tc, f, 'l')
def tag(s, x, y, t, c=A, size=2.9, a='c'):
    w = s.tw(t, size, 'Inter-SemiBold') + 3
    x0 = x - w / 2 if a == 'c' else (x if a == 'l' else x - w)
    s.rect(x0, y - 2.6, w, 4.2, mix(c, '#FFFFFF', 0.85), None, r=1.0)
    s.text(x0 + w / 2, y + 0.55, t, size, c, 'Inter-SemiBold', 'c')
