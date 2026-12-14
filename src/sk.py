# Sketch primitives: coordinates in a 120 x 78 box, origin top-left, y down.
from reportlab.lib.colors import HexColor
import math

COL = {
    'w': '#FFFFFF', 'l': '#F1F3F6', 'm': '#DDE1E7', 'd': '#A3ABB7', 'k': '#4B5563', 'x': '#1F2937',
    'a': '#4F46E5', 'al': '#E3E4FD', 'am': '#B7B9F7',
    'r': '#E5484D', 'rl': '#FDE8E8', 'g': '#12A574', 'gl': '#DDF5EB', 'y': '#E8A317', 'yl': '#FDF1D6',
    'p': '#DB2777', 'pl': '#FCE3EF',
}
def C(k):
    return HexColor(COL.get(k, k)) if k else None

class S:
    W, H = 120.0, 78.0
    def __init__(self, c, x, y, w, h):
        # x,y = bottom-left of available box in PDF coords
        self.c = c
        self.sc = min(w / self.W, h / self.H)
        self.ox = x + (w - self.W * self.sc) / 2
        self.top = y + h - (h - self.H * self.sc) / 2
        self.pages = []
    def X(self, x): return self.ox + x * self.sc
    def Y(self, y): return self.top - y * self.sc
    def d(self, v): return v * self.sc

    def _style(self, fill, stroke, lw, dash, alpha=None):
        c = self.c
        if fill: c.setFillColor(C(fill))
        if stroke:
            c.setStrokeColor(C(stroke)); c.setLineWidth(self.d(lw) if lw else 0.5)
        c.setDash([self.d(dash), self.d(dash)] if dash else [])
        if alpha is not None:
            c.setFillAlpha(alpha)

    def rect(self, x, y, w, h, fill='w', stroke='d', r=2, lw=0.8, dash=None, alpha=None):
        c = self.c; c.saveState(); self._style(fill, stroke, lw, dash, alpha)
        if alpha is not None: c.setStrokeAlpha(alpha)
        rr = min(self.d(r), self.d(min(w, h)) / 2)
        if rr > 0:
            c.roundRect(self.X(x), self.Y(y + h), self.d(w), self.d(h), rr, stroke=1 if stroke else 0, fill=1 if fill else 0)
        else:
            c.rect(self.X(x), self.Y(y + h), self.d(w), self.d(h), stroke=1 if stroke else 0, fill=1 if fill else 0)
        c.restoreState()

    def line(self, x1, y1, x2, y2, c='d', lw=0.8, dash=None, cap=1):
        cv = self.c; cv.saveState(); self._style(None, c, lw, dash); cv.setLineCap(cap)
        cv.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2)); cv.restoreState()

    def pline(self, pts, c='d', lw=0.8, dash=None, fill=None, close=False, alpha=None):
        cv = self.c; cv.saveState(); self._style(fill, c, lw, dash, alpha); cv.setLineCap(1); cv.setLineJoin(1)
        p = cv.beginPath(); p.moveTo(self.X(pts[0][0]), self.Y(pts[0][1]))
        for (a, b) in pts[1:]: p.lineTo(self.X(a), self.Y(b))
        if close: p.close()
        cv.drawPath(p, stroke=1 if c else 0, fill=1 if fill else 0); cv.restoreState()

    def curve(self, p0, p1, p2, p3, c='a', lw=1.2, dash=None):
        cv = self.c; cv.saveState(); self._style(None, c, lw, dash); cv.setLineCap(1)
        p = cv.beginPath(); p.moveTo(self.X(p0[0]), self.Y(p0[1]))
        p.curveTo(self.X(p1[0]), self.Y(p1[1]), self.X(p2[0]), self.Y(p2[1]), self.X(p3[0]), self.Y(p3[1]))
        cv.drawPath(p, stroke=1, fill=0); cv.restoreState()

    def circ(self, cx, cy, r, fill='w', stroke='d', lw=0.8, dash=None, alpha=None):
        c = self.c; c.saveState(); self._style(fill, stroke, lw, dash, alpha)
        if alpha is not None: c.setStrokeAlpha(alpha)
        c.circle(self.X(cx), self.Y(cy), self.d(r), stroke=1 if stroke else 0, fill=1 if fill else 0); c.restoreState()

    def arc(self, cx, cy, r, start, extent, c='a', lw=1.4):
        cv = self.c; cv.saveState(); self._style(None, c, lw, None); cv.setLineCap(1)
        x1, y1, x2, y2 = self.X(cx - r), self.Y(cy + r), self.X(cx + r), self.Y(cy - r)
        p = cv.beginPath(); p.arc(x1, y1, x2, y2, start, extent); cv.drawPath(p, stroke=1, fill=0); cv.restoreState()

    def bar(self, x, y, w, c='m', h=2.6):
        self.rect(x, y, w, h, fill=c, stroke=None, r=h / 2)

    def lines(self, x, y, ws, c='m', step=5, h=2.6):
        for i, w in enumerate(ws): self.bar(x, y + i * step, w, c, h)

    def text(self, x, y, s, size=6, c='k', font='Inter-Medium', anchor='l', alpha=None):
        cv = self.c; cv.saveState(); cv.setFillColor(C(c)); cv.setFont(font, self.d(size))
        if alpha is not None: cv.setFillAlpha(alpha)
        X, Y = self.X(x), self.Y(y)
        if anchor == 'l': cv.drawString(X, Y, s)
        elif anchor == 'c': cv.drawCentredString(X, Y, s)
        else: cv.drawRightString(X, Y, s)
        cv.restoreState()

    def page(self, x=4, y=4, w=112, h=70, fill='w', r=3):
        self.rect(x, y, w, h, fill=fill, stroke=None, r=r)
        self.pages.append((x, y, w, h, r))
    def finish(self):
        for (x, y, w, h, r) in self.pages:
            self.rect(x, y, w, h, fill=None, stroke='d', r=r, lw=0.9)
        self.pages = []

    def clip(self, x, y, w, h, r=3):
        cv = self.c; cv.saveState(); p = cv.beginPath()
        p.roundRect(self.X(x), self.Y(y + h), self.d(w), self.d(h), self.d(r)); cv.clipPath(p, stroke=0, fill=0)
    def unclip(self): self.c.restoreState()

    def shadow(self, x, y, w, h, r=3, lvl=2):
        for i in range(lvl * 2, 0, -1):
            off = i * 0.6
            self.rect(x - off * 0.3 + 0.3, y + off * 0.9, w + off * 0.6, h, fill='x', stroke=None, r=r + off, alpha=0.035)

    # ---- icons ----
    def chev(self, x, y, d='down', s=2.2, c='k', lw=0.9):
        if d == 'down': pts = [(x - s, y - s / 2), (x, y + s / 2), (x + s, y - s / 2)]
        elif d == 'up': pts = [(x - s, y + s / 2), (x, y - s / 2), (x + s, y + s / 2)]
        elif d == 'right': pts = [(x - s / 2, y - s), (x + s / 2, y), (x - s / 2, y + s)]
        else: pts = [(x + s / 2, y - s), (x - s / 2, y), (x + s / 2, y + s)]
        self.pline(pts, c=c, lw=lw)
    def check(self, x, y, s=3, c='w', lw=1.1):
        self.pline([(x - s, y), (x - s / 3, y + s * 0.65), (x + s, y - s * 0.7)], c=c, lw=lw)
    def xm(self, x, y, s=2, c='k', lw=0.9):
        self.line(x - s, y - s, x + s, y + s, c, lw); self.line(x - s, y + s, x + s, y - s, c, lw)
    def plus(self, x, y, s=3, c='w', lw=1.1):
        self.line(x - s, y, x + s, y, c, lw); self.line(x, y - s, x, y + s, c, lw)
    def hamb(self, x, y, s=4, c='k', lw=1):
        for i in (-1, 0, 1): self.line(x - s, y + i * s * 0.6, x + s, y + i * s * 0.6, c, lw)
    def dots(self, x, y, c='k', vert=False, r=0.7, gap=2.2):
        for i in (-1, 0, 1):
            self.circ(x + (0 if vert else i * gap), y + (i * gap if vert else 0), r, fill=c, stroke=None)
    def grip(self, x, y, c='d'):
        for i in (-1, 0, 1):
            for j in (-1, 1): self.circ(x + j * 1.1, y + i * 2.2, 0.6, fill=c, stroke=None)
    def search(self, x, y, s=2.2, c='k', lw=0.9):
        self.circ(x - s * 0.25, y - s * 0.25, s * 0.75, fill=None, stroke=c, lw=lw)
        self.line(x + s * 0.3, y + s * 0.3, x + s, y + s, c, lw)
    def arrow(self, x1, y1, x2, y2, c='a', lw=0.9, head=2.2, both=False, dash=None):
        self.line(x1, y1, x2, y2, c, lw, dash)
        def hd(xa, ya, xb, yb):
            ang = math.atan2(yb - ya, xb - xa)
            for s in (0.5, -0.5):
                self.line(xb, yb, xb - head * math.cos(ang + s), yb - head * math.sin(ang + s), c, lw)
        hd(x1, y1, x2, y2)
        if both: hd(x2, y2, x1, y1)
    def cursor(self, x, y, s=1.0):
        pts = [(0, 0), (0, 9), (2.3, 6.9), (4, 10.3), (5.4, 9.6), (3.8, 6.3), (6.8, 6.3)]
        self.pline([(x + a * s, y + b * s) for a, b in pts], c='x', lw=0.6, fill='w', close=True)
    def img(self, x, y, w, h, fill='l', stroke='d', r=2):
        self.rect(x, y, w, h, fill=fill, stroke=stroke, r=r, lw=0.7)
        self.circ(x + w * 0.3, y + h * 0.32, min(w, h) * 0.1, fill='m', stroke=None)
        self.pline([(x + w * 0.12, y + h * 0.85), (x + w * 0.42, y + h * 0.45), (x + w * 0.6, y + h * 0.68),
                    (x + w * 0.72, y + h * 0.55), (x + w * 0.9, y + h * 0.85)], c=None, fill='m', close=True)
    def btn(self, x, y, w, h=7, label=None, kind='primary', size=4.2):
        if kind == 'primary': self.rect(x, y, w, h, 'a', None, r=h * 0.3); tc = 'w'
        elif kind == 'outline': self.rect(x, y, w, h, 'w', 'd', r=h * 0.3); tc = 'k'
        elif kind == 'ghost': tc = 'a'
        elif kind == 'danger': self.rect(x, y, w, h, 'r', None, r=h * 0.3); tc = 'w'
        elif kind == 'soft': self.rect(x, y, w, h, 'al', None, r=h * 0.3); tc = 'a'
        elif kind == 'disabled': self.rect(x, y, w, h, 'l', 'm', r=h * 0.3); tc = 'd'
        if label: self.text(x + w / 2, y + h / 2 + size * 0.36, label, size, tc, 'Inter-SemiBold', 'c')
        else: self.bar(x + w * 0.25, y + h / 2 - 1.1, w * 0.5, 'w' if kind in ('primary', 'danger') else ('a' if kind in ('ghost', 'soft') else 'd'), 2.2)
    def field(self, x, y, w, h=8, stroke='d', fill='w', lw=0.8):
        self.rect(x, y, w, h, fill, stroke, r=1.8, lw=lw)
    def avatar(self, x, y, r=3, c='am'):
        self.circ(x, y, r, fill=c, stroke='w', lw=0.6)
        self.circ(x, y - r * 0.25, r * 0.35, fill='w', stroke=None, alpha=0.85)
    def phone(self, x=40, y=2, w=40, h=74):
        self.page(x, y, w, h, r=5)

from reportlab.pdfbase import pdfmetrics as _pm
def _tw(self, s, size=6, font='Inter-Medium'):
    return _pm.stringWidth(s, font, size)
S.tw = _tw

def _heart(self, cx, cy, w, fill='r'):
    cv = self.c; cv.saveState(); cv.setFillColor(C(fill)); h = w * 0.9
    X, Y = self.X, self.Y
    p = cv.beginPath(); p.moveTo(X(cx), Y(cy + h * 0.5))
    p.curveTo(X(cx - w * 0.9), Y(cy - h * 0.05), X(cx - w * 0.55), Y(cy - h * 0.75), X(cx), Y(cy - h * 0.28))
    p.curveTo(X(cx + w * 0.55), Y(cy - h * 0.75), X(cx + w * 0.9), Y(cy - h * 0.05), X(cx), Y(cy + h * 0.5))
    p.close(); cv.drawPath(p, stroke=0, fill=1); cv.restoreState()
S.heart = _heart
