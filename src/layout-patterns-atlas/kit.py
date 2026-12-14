# Composite wireframe helpers for full-screen patterns. Canvas is 160 x 100, y down.
from sk import S, C
import math
S.W, S.H = 160.0, 100.0

def _reset_clips(s):
    for _ in range(getattr(s, '_clips', 0)): s.c.restoreState()
    s._clips = 0

def browser(s, x=2, y=2, w=156, h=96, url=True, fill='w'):
    _reset_clips(s)
    s.page(x, y, w, h, fill=fill, r=3)
    s.clip(x, y, w, h, 3); s.rect(x, y, w, 7, 'l', None, r=0); s.unclip()
    s.line(x, y + 7, x + w, y + 7, 'm', 0.6)
    for i, c in enumerate(('#F87171', '#FBBF24', '#34D399')): s.circ(x + 4 + i * 3.2, y + 3.5, 0.95, c, None)
    if url: s.rect(x + w * 0.3, y + 1.8, w * 0.4, 3.4, 'w', None, r=1.7)
    s.clip(x, y, w, h, 3); s._clips = getattr(s, '_clips', 0) + 1
    return x, y + 7, w, h - 7

def phone(s, x, y, w=40, h=78, notch=True):
    _reset_clips(s)
    s.page(x, y, w, h, r=5)
    if notch: s.rect(x + w / 2 - 6, y + 2, 12, 3, 'x', None, r=1.5)
    s.clip(x, y, w, h, 5); s._clips = getattr(s, '_clips', 0) + 1
    return x, y + 7, w, h - 7

def topnav(s, x, y, w, h=10, links=4, cta=True, active=None, fill=None, logo='k'):
    if fill: s.rect(x, y, w, h, fill, None, r=0)
    s.line(x, y + h, x + w, y + h, 'l', 0.6)
    s.circ(x + 6, y + h / 2, 2.2, logo, None); s.bar(x + 10, y + h / 2 - 1.1, 12, 'k', 2.2)
    lx = x + w * 0.38
    for i in range(links):
        s.bar(lx + i * 13, y + h / 2 - 1, 9, 'a' if i == active else 'd', 2)
    if cta: s.btn(x + w - 22, y + h / 2 - 3, 18, 6)
    return y + h

def sidenav(s, x, y, h, w=26, items=6, active=1, dark=False, logo=True, groups=False):
    s.rect(x, y, w, h, 'x' if dark else 'l', None, r=0)
    s.line(x + w, y, x + w, y + h, 'm', 0.6)
    yy = y + 5
    if logo: s.circ(x + 5.5, yy + 1.5, 2, 'a', None); s.bar(x + 9, yy + 0.4, 12, 'w' if dark else 'k', 2.2); yy += 9
    for i in range(items):
        if groups and i in (3,): yy += 3
        if i == active: s.rect(x + 2, yy - 1.6, w - 4, 6, '#374151' if dark else 'al', None, r=1.5)
        s.rect(x + 4.5, yy, 2.6, 2.6, None, 'a' if i == active else ('#9CA3AF' if dark else 'd'), r=0.5, lw=0.5)
        s.bar(x + 9, yy + 0.2, w - 14 - (i * 3) % 6, ('w' if dark else 'a') if i == active else ('#6B7280' if dark else 'd'), 2.2)
        yy += 7.5
    return x + w

def kpi(s, x, y, w, h=15, delta='g', spark=True):
    s.rect(x, y, w, h, 'w', 'm', r=2, lw=0.5)
    s.bar(x + 3, y + 3, w * 0.35, 'd', 1.8); s.bar(x + 3, y + 7.4, w * 0.45, 'x', 3.4)
    s.rect(x + 3, y + h - 4.2, 9, 2.6, delta + 'l' if delta in 'grya' else 'l', None, r=1.3)
    if spark:
        pts = [(x + w * 0.62 + i * w * 0.05, y + h - 4 - [1, 3, 2, 5, 4, 7, 6][i] * h * 0.06) for i in range(7)]
        s.pline(pts, c='a', lw=0.7)

def chart(s, x, y, w, h, kind='line', fill='w'):
    s.rect(x, y, w, h, fill, 'm', r=2, lw=0.5)
    s.bar(x + 3, y + 3, w * 0.25, 'k', 2.2)
    gx, gy, gw, gh = x + 4, y + 9, w - 8, h - 13
    for i in range(4): s.line(gx, gy + i * gh / 3, gx + gw, gy + i * gh / 3, 'l', 0.4)
    if kind == 'line':
        vals = [0.3, 0.45, 0.4, 0.6, 0.55, 0.75, 0.7, 0.9]
        pts = [(gx + i * gw / 7, gy + gh - v * gh) for i, v in enumerate(vals)]
        s.pline(pts + [(gx + gw, gy + gh), (gx, gy + gh)], c=None, fill='al', close=True, alpha=0.8)
        s.pline(pts, c='a', lw=0.9)
    else:
        n = 10; bw = gw / n * 0.6
        for i in range(n):
            v = [0.4, 0.6, 0.5, 0.8, 0.65, 0.9, 0.7, 0.55, 0.75, 0.95][i]
            s.rect(gx + i * gw / n + 1, gy + gh - v * gh, bw, v * gh, 'a' if i == 9 else 'am', None, r=0.6)

def table(s, x, y, w, rows=6, cols=(0.32, 0.22, 0.2, 0.26), rh=6.5, sel=None, check=False, status=None, head=True):
    if head:
        s.rect(x, y, w, rh, 'l', None, r=0)
    xx = [x + (6 if check else 3)]
    for c in cols[:-1]: xx.append(xx[-1] + c * w)
    if head:
        for i, cx in enumerate(xx): s.bar(cx, y + rh / 2 - 0.9, min(12, cols[i] * w * 0.6), 'k', 1.8)
    for r in range(rows):
        ry = y + (r + (1 if head else 0)) * rh
        if r == sel: s.rect(x, ry, w, rh, 'al', None, r=0)
        s.line(x, ry + rh, x + w, ry + rh, 'l', 0.4)
        if check: s.rect(x + 1.6, ry + rh / 2 - 1.2, 2.4, 2.4, 'a' if r == sel else 'w', None if r == sel else 'd', r=0.4, lw=0.4)
        for i, cx in enumerate(xx):
            if status is not None and i == status:
                s.rect(cx, ry + rh / 2 - 1.5, 9, 3, ['gl', 'yl', 'gl', 'rl', 'gl', 'al'][r % 6], None, r=1.5)
            else:
                s.bar(cx, ry + rh / 2 - 0.8, cols[i] * w * (0.75 - ((r + i) % 3) * 0.12), 'k' if i == 0 else 'd', 1.6)
    return y + (rows + (1 if head else 0)) * rh

def rows(s, x, y, w, n, rh=9, avatar=True, sel=None, meta=True, c='am', unread=()):
    for i in range(n):
        ry = y + i * rh
        if i == sel: s.rect(x, ry, w, rh, 'al', None, r=0)
        if avatar: s.avatar(x + 4.5, ry + rh / 2, min(2.8, rh * 0.32), c)
        tx = x + (9 if avatar else 3)
        s.bar(tx, ry + rh * 0.28, w * 0.35, 'x' if i in unread or i == sel else 'k', 1.8)
        s.bar(tx, ry + rh * 0.6, w * 0.55 - (i * 4) % 10, 'm', 1.6)
        if meta: s.bar(x + w - 9, ry + rh * 0.28, 6, 'd', 1.5)
        if i in unread: s.circ(x + w - 4, ry + rh * 0.62, 1, 'a', None)
        s.line(x, ry + rh, x + w, ry + rh, 'l', 0.4)

def fieldl(s, x, y, w, h=6, label=True, filled=None, focus=False):
    if label: s.bar(x, y, min(14, w * 0.3), 'k', 1.8); y += 3.4
    s.rect(x, y, w, h, 'w', 'a' if focus else 'd', r=1.2, lw=0.8 if focus else 0.5)
    if filled: s.bar(x + 2, y + h / 2 - 0.8, w * filled, 'x', 1.6)
    return y + h

def footer(s, x, y, w, h, fill='l', cols=4):
    s.rect(x, y, w, h, fill, None, r=0)
    for i in range(cols):
        cx = x + 6 + i * (w - 12) / cols
        s.bar(cx, y + 3, 10, 'k', 1.8)
        for j in range(min(3, int((h - 7) / 3.5))): s.bar(cx, y + 7 + j * 3.4, 13 - j * 2, 'd', 1.4)

def para(s, x, y, w, n=4, step=3.6, c='m', h=1.7):
    for i in range(n): s.bar(x, y + i * step, w * [1, 0.94, 0.98, 0.7, 0.9, 0.6][i % 6], c, h)
    return y + n * step

def cardg(s, x, y, w, h, img=True, fill='w', price=False):
    s.rect(x, y, w, h, fill, 'm', r=2, lw=0.5)
    if img:
        s.clip(x, y, w, h, 2); s.img(x, y, w, h * 0.55, 'l', None, r=0); s.unclip()
        s.bar(x + 2.5, y + h * 0.55 + 2.5, w * 0.6, 'k', 1.8); s.bar(x + 2.5, y + h * 0.55 + 6, w * 0.4, 'm', 1.6)
        if price: s.bar(x + 2.5, y + h - 4, w * 0.3, 'a', 2)

def avatar_big(s, x, y, r, c='am'):
    s.circ(x, y, r, c, 'w', 1)
    s.circ(x, y - r * 0.22, r * 0.36, 'w', None, alpha=0.85)
    s.clip(x - r, y - r, 2 * r, 2 * r, r); s.circ(x, y + r * 0.85, r * 0.62, 'w', None, alpha=0.85); s.unclip()

def scrim(s, x, y, w, h, a=0.38, r=0):
    s.rect(x, y, w, h, 'x', None, r=r, alpha=a)

def dialog(s, x, y, w, h):
    s.shadow(x, y, w, h, 3, 2); s.rect(x, y, w, h, 'w', None, r=3)

_orig_finish = S.finish
def _finish(self):
    for _ in range(getattr(self, '_clips', 0)): self.c.restoreState()
    self._clips = 0
    _orig_finish(self)
S.finish = _finish
