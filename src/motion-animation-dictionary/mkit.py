"""Motion helpers: real easing functions, curve graphs, ghost/onion-skin and frame strips."""
import math
from tkit import *
from colorx import mix

SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc, hint=None):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, hint, fn)); return fn
    return deco

BG = '#F8F9FB'
def lbl(s, x, y, t, c='d', size=4.2, a='c', f='Inter-SemiBold'): s.text(x, y, t, size, c, f, a)
def mono(s, x, y, t, c='d', size=3.8, a='c'): s.text(x, y, t, size, c, 'MonoR', a)

# ---------- easing functions ----------
def bez(x1, y1, x2, y2):
    def B(t, a, b): return 3 * (1 - t) ** 2 * t * a + 3 * (1 - t) * t * t * b + t ** 3
    def f(x):
        if x <= 0: return 0.0
        if x >= 1: return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(48):
            m = (lo + hi) / 2
            if B(m, x1, x2) < x: lo = m
            else: hi = m
        return B((lo + hi) / 2, y1, y2)
    f.pts = (x1, y1, x2, y2)
    return f
LINEAR = lambda t: t
EASE = bez(.25, .1, .25, 1); EASE_IN = bez(.42, 0, 1, 1); EASE_OUT = bez(0, 0, .58, 1); EASE_IO = bez(.42, 0, .58, 1)
EXPO = bez(.16, 1, .3, 1); BACK_OUT = bez(.34, 1.56, .64, 1); BACK_IN = bez(.36, 0, .66, -.56)
def bounce_out(t):
    n, d = 7.5625, 2.75
    if t < 1 / d: return n * t * t
    if t < 2 / d: t -= 1.5 / d; return n * t * t + .75
    if t < 2.5 / d: t -= 2.25 / d; return n * t * t + .9375
    t -= 2.625 / d; return n * t * t + .984375
def elastic_out(t):
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 2 ** (-10 * t) * math.sin((t * 10 - .75) * (2 * math.pi / 3)) + 1
def steps(n):
    return lambda t: 1.0 if t >= 1 else math.floor(t * n) / n

def spring(k=100, c=10, m=1, v0=0.0, T=None, dt=1 / 2000):
    """Simulate a damped spring from 0 to 1; returns f(tn) over normalized [0,1] of duration T (s) and T."""
    xs = []; x, v, t = 0.0, v0, 0.0
    tmax = T or 4.0
    while t <= tmax + 1e-9:
        xs.append(x)
        a = (-k * (x - 1) - c * v) / m
        v += a * dt; x += v * dt; t += dt
    if T is None:  # trim to settle time
        n = len(xs)
        for i in range(n - 1, 0, -1):
            if abs(xs[i] - 1) > 0.004: break
        end = min(n - 1, int(i * 1.15) + 1); xs = xs[:end + 1]; tmax = end * dt
    N = len(xs) - 1
    def f(tn):
        p = max(0, min(1, tn)) * N; i = int(p)
        return xs[min(i, N)] if i >= N else xs[i] + (xs[i + 1] - xs[i]) * (p - i)
    f.T = tmax
    return f

def rng(f, n=200):
    vals = [f(i / n) for i in range(n + 1)]
    return min(0.0, min(vals)), max(1.0, max(vals))

# ---------- drawing ----------
def graph(s, x, y, w, h, fns, lo=None, hi=None, handles=None, cols=('a',), lw=1.1, axes=True, labels=None, pad=0.0):
    if not isinstance(fns, (list, tuple)): fns = [fns]
    if lo is None or hi is None:
        l2, h2 = 0, 1
        for f in fns:
            a, b = rng(f); l2 = min(l2, a); h2 = max(h2, b)
        if handles:
            l2 = min(l2, handles[1], handles[3]); h2 = max(h2, handles[1], handles[3])
        lo = l2 if lo is None else lo; hi = h2 if hi is None else hi
    span = hi - lo
    Y = lambda v: y + h - (v - lo) / span * h
    X = lambda t: x + t * w
    s.rect(x, y, w, h, 'w', 'm', r=1.5, lw=0.4)
    s.line(x, Y(0), x + w, Y(0), 'm', 0.4); s.line(x, Y(1), x + w, Y(1), 'm', 0.4, 1)
    if handles:
        x1, y1, x2, y2 = handles
        s.line(X(0), Y(0), X(x1), Y(y1), 'am', 0.5); s.line(X(1), Y(1), X(x2), Y(y2), 'am', 0.5)
        s.circ(X(x1), Y(y1), 1.3, 'w', 'a', 0.6); s.circ(X(x2), Y(y2), 1.3, 'w', 'a', 0.6)
        # true Bezier path in parametric form
        s.curve((X(0), Y(0)), (X(x1), Y(y1)), (X(x2), Y(y2)), (X(1), Y(1)), cols[0], lw)
    else:
        for i, f in enumerate(fns):
            pts = [(X(j / 160), Y(f(j / 160))) for j in range(161)]
            s.pline(pts, c=cols[i % len(cols)], lw=lw)
    if labels:
        for i, (t, txt) in enumerate(labels):
            pass
    return X, Y, lo, hi

def ghost_rows(s, x, y, w, h, f, n=9, lo=0.0, hi=1.0, r=1.7, c='a'):
    """time runs downward; each row is one frame, dot x = eased value"""
    span = hi - lo
    X = lambda v: x + (v - lo) / span * w
    s.line(X(0), y - 2, X(0), y + h + 2, 'm', 0.4, 1); s.line(X(1), y - 2, X(1), y + h + 2, 'm', 0.4, 1)
    for i in range(n):
        t = i / (n - 1); yy = y + i * h / (n - 1)
        s.line(x, yy, x + w, yy, 'l', 0.5)
        s.circ(X(f(t)), yy, r, c, None, alpha=0.25 + 0.75 * (i / (n - 1)) if i < n - 1 else None)

def onion(s, x0, x1, y, f, n=8, r=3, c='a', shape='circ', size=None):
    for i in range(n):
        t = i / (n - 1); xx = x0 + (x1 - x0) * f(t); al = 0.12 + 0.88 * (i / (n - 1))
        if shape == 'circ': s.circ(xx, y, r, c, None, alpha=al if i < n - 1 else None)
        else:
            ww, hh = size; s.rect(xx - ww / 2, y - hh / 2, ww, hh, c, None, r=1.5, alpha=al if i < n - 1 else None)

def easing_tile(s, f, name=None, handles=None, n=9, lo=None, hi=None):
    if lo is None:
        lo, hi = rng(f)
        if handles: lo = min(lo, handles[1], handles[3]); hi = max(hi, handles[1], handles[3])
    pd = (hi - lo) * 0.08; lo -= pd; hi += pd
    gh = 52; gy = 8 + (52 - gh) / 2
    G = graph(s, 6, gy, 52, gh, f, lo, hi, handles=handles)
    lbl(s, 32, 69, 'value over time', 'd', 3.6, f='Inter-Medium')
    gx = 68; gw = 44
    ghost_rows(s, gx, 10, gw, 48, f, n=n, lo=lo + pd, hi=hi - pd)
    lbl(s, 90, 69, 'frames, top to bottom', 'd', 3.6, f='Inter-Medium')
    return G

def frames(s, n, draw, x=4, y=12, w=112, h=42, gap=3, labels=None, fill='w'):
    fw = (w - gap * (n - 1)) / n
    for i in range(n):
        fx = x + i * (fw + gap)
        s.rect(fx, y, fw, h, fill, 'm', r=2, lw=0.4)
        s.clip(fx, y, fw, h, 2); draw(s, fx, y, fw, h, i / (n - 1) if n > 1 else 0, i); s.unclip()
        if labels: mono(s, fx + fw / 2, y + h + 6, labels[i], 'd', 3.6)
    return fw

def time_axis(s, x, y, w, ticks, unit='ms'):
    s.line(x, y, x + w, y, 'd', 0.5)
    mx = ticks[-1]
    for t in ticks:
        xx = x + w * t / mx; s.line(xx, y - 1, xx, y + 1, 'd', 0.5); mono(s, xx, y + 5, f'{t}', 'd', 3.3)

def gbar(s, x, y, w, h=5, c='a', label=None, lc='w'):
    s.rect(x, y, w, h, c, None, r=1.4)
    if label: lbl(s, x + 2, y + h - 1.3, label, lc, 3.4, a='l', f='Inter-SemiBold')

def card(s, x, y, w, h, fill='w', stroke='m', alpha=None, lines=True, r=2.5):
    s.rect(x, y, w, h, fill, stroke, r=r, lw=0.5, alpha=alpha)
    if lines and h > 9 and alpha is None:
        s.bar(x + 3, y + 3, w * 0.5, 'k', 2); s.bar(x + 3, y + 7, w * 0.7, 'm', 1.6)

def motion_lines(s, x, y, n=3, L=8, gap=2.4, c='d'):
    for i in range(n): s.line(x - L + i * 1.5, y + (i - (n - 1) / 2) * gap, x, y + (i - (n - 1) / 2) * gap, c, 0.5)
