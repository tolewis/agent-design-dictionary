"""Flow-diagram kit for agent architecture tiles (120 x 78 sketch units)."""
import math
from tkit import *

SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc, hint=None):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, hint, fn)); return fn
    return deco

BG = '#F8F9FB'
def lbl(s, x, y, t, c='d', size=4.0, a='c', f='Inter-SemiBold'): s.text(x, y, t, size, c, f, a)
def mono(s, x, y, t, c='d', size=3.6, a='c'): s.text(x, y, t, size, c, 'MonoR', a)

class N:
    def __init__(self, x, y, w, h): self.x, self.y, self.w, self.h = x, y, w, h
    @property
    def l(self): return (self.x, self.y + self.h / 2)
    @property
    def r(self): return (self.x + self.w, self.y + self.h / 2)
    @property
    def t(self): return (self.x + self.w / 2, self.y)
    @property
    def b(self): return (self.x + self.w / 2, self.y + self.h)
    @property
    def c(self): return (self.x + self.w / 2, self.y + self.h / 2)
    def at(self, fx, fy): return (self.x + self.w * fx, self.y + self.h * fy)

STY = {
    'llm': ('a', None, 'w'), 'agent': ('al', 'a', 'a'), 'tool': ('w', 'd', 'x'), 'ghost': (None, 'd', 'd'),
    'ok': ('gl', 'g', 'g'), 'bad': ('rl', 'r', 'r'), 'warn': ('yl', 'y', '#9A6B00'), 'dark': ('x', None, 'w'),
    'soft': ('l', None, 'k'), 'pink': ('pl', 'p', 'p'),
}
def node(s, x, y, w, h=11, label=None, kind='tool', size=4.0, sub=None, r=2.2, dash=None, font='Inter-SemiBold'):
    fill, stroke, tc = STY[kind]
    s.rect(x, y, w, h, fill, stroke, r=r, lw=0.55, dash=dash if dash else (1 if kind == 'ghost' else None))
    if label:
        sz = size
        while s.tw(label, sz, font) > w - 2.4 and sz > 2.8: sz -= 0.1
        yy = y + h / 2 + sz * 0.36 - (1.6 if sub else 0)
        s.text(x + w / 2, yy, label, sz, tc, font, 'c')
        if sub:
            ss = 3.0
            while s.tw(sub, ss, 'MonoR') > w - 2 and ss > 2.4: ss -= 0.1
            s.text(x + w / 2, yy + 4.2, sub, ss, tc if kind in ('llm', 'dark') else 'd', 'MonoR', 'c')
    return N(x, y, w, h)

def llm(s, x, y, w=22, h=11, label='LLM', **k): return node(s, x, y, w, h, label, 'llm', **k)
def tool(s, x, y, w=20, h=10, label='tool', **k): return node(s, x, y, w, h, label, 'tool', **k)
def agent(s, x, y, w=22, h=11, label='agent', **k): return node(s, x, y, w, h, label, 'agent', **k)

def cyl(s, x, y, w=18, h=14, label=None, fill='al', stroke='a', tc='a', size=3.6):
    e = 2.2
    s.rect(x, y + e, w, h - 2 * e, fill, None, r=0)
    cv = s.c; cv.saveState(); cv.setFillColor(C(fill)); cv.setStrokeColor(C(stroke)); cv.setLineWidth(s.d(0.55))
    cv.ellipse(s.X(x), s.Y(y + h), s.X(x + w), s.Y(y + h - 2 * e), stroke=1, fill=1)
    cv.restoreState()
    s.rect(x, y + e, w, h - 2 * e - 0.2, fill, None, r=0)
    s.line(x, y + e, x, y + h - e, stroke, 0.55); s.line(x + w, y + e, x + w, y + h - e, stroke, 0.55)
    cv.saveState(); cv.setFillColor(C(fill)); cv.setStrokeColor(C(stroke)); cv.setLineWidth(s.d(0.55))
    cv.ellipse(s.X(x), s.Y(y + 2 * e), s.X(x + w), s.Y(y), stroke=1, fill=1); cv.restoreState()
    if label:
        sz = size
        while s.tw(label, sz, 'Inter-SemiBold') > w - 1.5 and sz > 2.6: sz -= 0.1
        s.text(x + w / 2, y + h / 2 + 2.4, label, sz, tc, 'Inter-SemiBold', 'c')
    return N(x, y, w, h)

def person(s, cx, cy, r=3, c='k', label=None, lc='k'):
    s.circ(cx, cy - r * 0.9, r * 0.62, c, None)
    cv = s.c; cv.saveState(); cv.setFillColor(C(c)); p = cv.beginPath()
    p.moveTo(s.X(cx - r), s.Y(cy + r * 1.1)); p.curveTo(s.X(cx - r), s.Y(cy - r * 0.1), s.X(cx + r), s.Y(cy - r * 0.1), s.X(cx + r), s.Y(cy + r * 1.1)); p.close()
    cv.drawPath(p, stroke=0, fill=1); cv.restoreState()
    if label: lbl(s, cx, cy + r * 1.1 + 4.2, label, lc, 3.6)
    return N(cx - r, cy - r * 1.6, 2 * r, r * 2.7)

def diamond(s, cx, cy, w=14, h=11, label=None, fill='yl', stroke='y', tc='#9A6B00', size=3.4):
    s.pline([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)], c=stroke, fill=fill, close=True, lw=0.55)
    if label: s.text(cx, cy + size * 0.36, label, size, tc, 'Inter-SemiBold', 'c')
    return N(cx - w / 2, cy - h / 2, w, h)

def doc(s, x, y, w=12, h=15, label=None, fill='w', stroke='d', lines=True, tc='k'):
    f = 3
    s.pline([(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h)], c=stroke, fill=fill, close=True, lw=0.5)
    s.pline([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], c=stroke, lw=0.5)
    if lines:
        for i in range(3): s.line(x + 2, y + 5 + i * 2.6, x + w - 2.5, y + 5 + i * 2.6, 'm', 0.6)
    if label: lbl(s, x + w / 2, y + h + 4, label, tc, 3.4)
    return N(x, y, w, h)

def head(s, p, q, c='d', lw=0.6, sz=1.6):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    pts = [q, (q[0] - sz * math.cos(ang - 0.45), q[1] - sz * math.sin(ang - 0.45)), (q[0] - sz * math.cos(ang + 0.45), q[1] - sz * math.sin(ang + 0.45))]
    s.pline(pts, c=None, fill=c, close=True)

def arr(s, p, q, c='d', lw=0.6, label=None, dash=None, lsize=3.2, lc=None, loff=-1.6, both=False, gap=0.8):
    d = math.dist(p, q) or 1; ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    p2 = (p[0] + ux * gap, p[1] + uy * gap); q2 = (q[0] - ux * gap, q[1] - uy * gap)
    s.line(p2[0], p2[1], q2[0] - ux * 1.0, q2[1] - uy * 1.0, c, lw, dash); head(s, p2, q2, c, lw)
    if both: head(s, q2, p2, c, lw)
    if label:
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        if abs(uy) > 0.8: mono(s, mx + 1.6, my + 1.2, label, lc or c, lsize, 'l')
        else: mono(s, mx, my + loff, label, lc or c, lsize, 'c')

def carr(s, p, c1, c2, q, c='d', lw=0.6, dash=None, label=None, lpos=None, lsize=3.2, lc=None):
    s.curve(p, c1, c2, (q[0] - (q[0] - c2[0]) * 0.08, q[1] - (q[1] - c2[1]) * 0.08), c, lw, dash)
    head(s, c2, q, c, lw)
    if label and lpos: mono(s, lpos[0], lpos[1], label, lc or c, lsize, 'c')

def polyarr(s, pts, c='d', lw=0.6, dash=None, label=None, lpos=None, lsize=3.2, lc=None):
    last = pts[-1]; prev = pts[-2]; d = math.dist(prev, last) or 1
    end = (last[0] - (last[0] - prev[0]) / d * 1.0, last[1] - (last[1] - prev[1]) / d * 1.0)
    s.pline(pts[:-1] + [end], c=c, lw=lw, dash=dash); head(s, prev, last, c, lw)
    if label and lpos: mono(s, lpos[0], lpos[1], label, lc or c, lsize, 'c')

def group(s, x, y, w, h, label=None, c='am', fill=None, lc='a', dash=1.2, r=3):
    s.rect(x, y, w, h, fill, c, r=r, lw=0.5, dash=dash)
    if label:
        tw_ = s.tw(label, 3.3, 'Inter-SemiBold') + 3
        s.rect(x + 3, y - 2.2, tw_, 4.4, BG if fill is None else fill, None, r=1)
        s.text(x + 4.5, y + 1.1, label, 3.3, lc, 'Inter-SemiBold', 'l')
    return N(x, y, w, h)

def pill(s, x, y, text, fill='al', tc='a', size=3.2, font='MonoR', h=5.2, anchor='l'):
    w = s.tw(text, size, font) + 3.4
    if anchor == 'c': x -= w / 2
    s.rect(x, y, w, h, fill, None, r=h / 2); s.text(x + w / 2, y + h / 2 + size * 0.36, text, size, tc, font, 'c')
    return N(x, y, w, h)

def loop_arrow(s, cx, cy, r, c='a', lw=0.6, start=200, extent=300):
    s.arc(cx, cy, r, start, extent, c, lw)
    a = math.radians(start + extent); ex, ey = cx + r * math.cos(a), cy - r * math.sin(a)
    t = (-math.sin(a), -math.cos(a)) if extent > 0 else (math.sin(a), math.cos(a))
    head(s, (ex - t[0] * 2, ey - t[1] * 2), (ex + t[0] * 0.4, ey + t[1] * 0.4), c, lw)

def icon_lock(s, cx, cy, c='k'):
    s.arc(cx, cy - 1.6, 1.8, 0, 180, c, 0.6); s.rect(cx - 2.6, cy - 1.6, 5.2, 4, c, None, r=0.6)

def icon_gear(s, cx, cy, r=2.6, c='k'):
    for k in range(8):
        a = k * math.pi / 4; s.line(cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a), cx + r * 1.15 * math.cos(a), cy + r * 1.15 * math.sin(a), c, 1.0)
    s.circ(cx, cy, r * 0.8, None, c, 0.8); s.circ(cx, cy, r * 0.3, c, None)

def icon_clock(s, cx, cy, r=3, c='k'):
    s.circ(cx, cy, r, 'w', c, 0.6); s.line(cx, cy, cx, cy - r * 0.65, c, 0.6); s.line(cx, cy, cx + r * 0.5, cy, c, 0.6)

def bars(s, x, y, vals, w=3, gap=1.2, hmax=12, c='a'):
    for i, v in enumerate(vals): s.rect(x + i * (w + gap), y + hmax - v * hmax, w, v * hmax, c if isinstance(c, str) else c[i], None, r=0.4)
