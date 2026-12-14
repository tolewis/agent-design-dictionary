from ckit import *

def card(s, x, y, w, h, fill='w', stroke='#E3E6EB', r=2):
    s.rect(x, y, w, h, fill, stroke, r=r, lw=0.4)
def tri(s, x, y, up=True, sz=1.6, c=UP):
    poly(s, [(x - sz, y + sz * 0.6), (x + sz, y + sz * 0.6), (x, y - sz * 0.9)] if up else [(x - sz, y - sz * 0.6), (x + sz, y - sz * 0.6), (x, y + sz * 0.9)], c, None)
def spark(s, x, y, w, h, seed, c=A, drift=0.2, n=24, lw=0.6, endpt=True):
    v = walk(seed, n, 10, 1.3, drift); lo, hi = min(v), max(v)
    pts = [(x + k * w / (n - 1), y + h - (q - lo) / (hi - lo + 1e-9) * h) for k, q in enumerate(v)]
    path(s, pts, c, lw)
    if endpt: dot(s, pts[-1][0], pts[-1][1], 0.8, c, None)
    return v
def hatch(s, x, y, w, h, c, step=1.6, lw=0.3):
    s.clip(x, y, w, h, 0)
    k = -h
    while k < w:
        s.line(x + k, y + h, x + k + h, y, c, lw); k += step
    s.unclip()
def table(s, x, y, cols, rows, widths, rh=7.2, hdr=True, size=3.0):
    if hdr:
        xx = x
        for t, w in zip(cols, widths):
            mono(s, xx + (w if t.startswith('>') else 0), y, t.lstrip('>'), 'd', 2.7, 'r' if t.startswith('>') else 'l'); xx += w
        s.line(x, y + 2, x + sum(widths), y + 2, '#C9CED6', 0.35)

# =====================================================================
section('Data & Grammar', 'The grammar and data shapes that every chart library speaks.')

@T('Grammar of graphics', 'layered grammar', 'A chart is data plus marks, encodings, scales, and facets.', 'use: Vega-Lite, ggplot2, Plot')
def _(s):
    layers = [('data', 'rows of records'), ('mark', 'point · bar · line'), ('encoding', 'x, y, color, size'), ('scale', 'domain → range'), ('facet', 'row · column')]
    for i, (t, sub) in enumerate(layers):
        y = 5 + i * 13.5
        s.rect(6, y, 50, 10.5, A if i == 1 else ('#FFFFFF' if i else '#EEF0FF'), A if i != 1 else None, r=2, lw=0.45)
        lbl(s, 9, y + 4.5, t, 'w' if i == 1 else A, 3.4, 'l', 'Inter-Bold'); mono(s, 9, y + 8.6, sub, 'w' if i == 1 else 'k', 2.6, 'l')
        if i < 4: s.line(31, y + 10.5, 31, y + 13.5, '#9AA3AF', 0.4)
    s.arrow(58, 38, 66, 38, A, 0.6, 1.6)
    p = P(s, x0=70, x1=113, y0=14, y1=62, xd=(0, 100), yd=(0, 100))
    s.rect(68, 10, 47, 58, 'w', None, r=1.5)
    r = nrng(301)
    for k, cc in enumerate([A, TEAL]):
        for a in r.uniform(5, 95, 12): dot(s, p.x(a), p.y(min(95, max(5, a * 0.7 + 15 + k * 15 + r.normal(0, 8)))), 0.9, cc, None)
    s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.4); s.line(p.x0, p.y0, p.x0, p.y1, '#9AA3AF', 0.4)

@T('Mark', 'geom · glyph', 'The shape that draws each datum: bar, line, point, area.', 'mark: "area"')
def _(s):
    vals = [30, 52, 41, 66, 58, 74]
    for k, t in enumerate(['point', 'bar', 'line', 'area']):
        x0 = 6 + (k % 2) * 56; y0 = 6 + (k // 2) * 36
        s.rect(x0, y0, 52, 32, 'w', None, r=1.5)
        p = P(s, x0=x0 + 4, x1=x0 + 48, y0=y0 + 9, y1=y0 + 28, xd=(0, 5), yd=(0, 80))
        s.line(p.x0, p.y1, p.x1, p.y1, '#C9CED6', 0.35)
        if t == 'point':
            for i, v in enumerate(vals): dot(s, p.x(i), p.y(v), 1.2, A)
        elif t == 'bar':
            for i, v in enumerate(vals): box(s, p.x(i) - 2.4, p.y(v), 4.8, p.y(0) - p.y(v), A, r=0.4)
        elif t == 'line': p.line(range(6), vals, A, 0.9)
        else: p.area(range(6), vals, c=A, alpha=0.3); p.line(range(6), vals, A, 0.7)
        mono(s, x0 + 3, y0 + 5, f'"{t}"', A, 3.0, 'l')

@T('Encoding channel', 'aesthetic · visual variable', 'Maps a data field to x, y, color, size, or shape.', 'color: {field: "region"}')
def _(s):
    fields = [('date', 'temporal'), ('revenue', 'quantitative'), ('region', 'nominal'), ('units', 'quantitative')]
    chans = ['x', 'y', 'color', 'size']
    for i, ((f, ty), ch) in enumerate(zip(fields, chans)):
        y = 8 + i * 16
        s.rect(6, y, 40, 11, 'w', '#C9CED6', r=2, lw=0.4)
        lbl(s, 9, y + 4.6, f, 'x', 3.3, 'l', 'MonoR'); mono(s, 9, y + 8.8, ty, 'd', 2.5, 'l')
        s.arrow(48, y + 5.5, 70, y + 5.5, A, 0.5, 1.5)
        s.rect(72, y, 22, 11, A if True else None, None, r=5.5)
        lbl(s, 83, y + 7, ch, 'w', 3.6, 'c', 'Inter-Bold')
        if ch == 'color':
            for k, cc in enumerate([A, TEAL, AMB]): s.circ(99 + k * 4.5, y + 5.5, 1.5, cc, None)
        elif ch == 'size':
            for k, rr in enumerate([0.9, 1.5, 2.2]): s.circ(99 + k * 5, y + 5.5, rr, A2, None)
        elif ch == 'x': s.arrow(98, y + 5.5, 112, y + 5.5, '#6B7280', 0.4, 1.2)
        else: s.arrow(105, y + 10, 105, y + 1, '#6B7280', 0.4, 1.2)

@T('Scale', 'domain → range', 'A function from data values to pixels or colors.', 'd3.scaleLinear(dom, rng)')
def _(s):
    lbl(s, 8, 9, 'domain', 'x', 3.3, 'l'); mono(s, 112, 9, '[0, 250] users', 'd', 2.9, 'r')
    s.line(8, 16, 112, 16, '#6B7280', 0.5)
    for v in (0, 50, 100, 150, 200, 250):
        x = 8 + v / 250 * 70; s.line(x, 15, x, 17, '#6B7280', 0.4); mono(s, x, 21, str(v), 'k', 2.7)
    s.line(8, 44, 112, 44, A, 0.7)
    for v in (0, 50, 100, 150, 200, 250):
        x0 = 8 + v / 250 * 70; x1 = 8 + v / 250 * 104
        s.line(x0, 23, x1, 41.5, A3, 0.45); s.line(x1, 43, x1, 45, A, 0.5); mono(s, x1, 49.5, f'{v * 400 // 250}', A, 2.7)
    lbl(s, 8, 57, 'range', A, 3.3, 'l'); mono(s, 112, 57, '[0, 400] px', A, 2.9, 'r')
    for k in range(26): s.rect(8 + k * 4, 63, 4.1, 5, seq(k / 25), None, r=0)
    mono(s, 112, 73, 'or a color ramp', 'd', 2.7, 'r')

def _sheet(s, cols, rows, widths, hl=None, x=8, y=8):
    rh = 7.4; W = sum(widths)
    s.rect(x - 2, y - 2, W + 4, rh * (len(rows) + 1) + 3, 'w', '#D5D9E0', r=1.2, lw=0.35)
    xx = x
    for c, w in zip(cols, widths):
        mono(s, xx, y + 3.6, c, 'x', 2.9, 'l'); xx += w
    s.line(x - 2, y + 5.6, x + W + 2, y + 5.6, '#C9CED6', 0.35)
    for i, row in enumerate(rows):
        yy = y + rh * (i + 1) + 3.6; xx = x
        for j, (v, w) in enumerate(zip(row, widths)):
            cc = hl(j, v) if hl else 'k'
            mono(s, xx, yy, str(v), cc, 2.8, 'l'); xx += w

@T('Tidy data', 'long format', 'One row per observation; most chart grammars want this.', 'df.melt(id_vars="date")')
def _(s):
    rows = [('2026-01', 'iOS', 412), ('2026-01', 'Android', 388), ('2026-01', 'Web', 205), ('2026-02', 'iOS', 436), ('2026-02', 'Android', 401), ('2026-02', 'Web', 219), ('2026-03', 'iOS', 451), ('2026-03', 'Android', 420)]
    cmap = {'iOS': A, 'Android': TEAL, 'Web': AMB}
    _sheet(s, ['date', 'platform', 'users'], rows, [26, 26, 18], lambda j, v: cmap.get(v, 'k') if j == 1 else 'k', x=10, y=5)
    for i, (t, cc) in enumerate(cmap.items()):
        s.rect(90, 18 + i * 9, 3.4, 3.4, cc, None, r=0.6); lbl(s, 95, 20.8 + i * 9, t, 'k', 3.0, 'l', 'Inter-Medium')
    mono(s, 90, 52, 'color: platform', A, 2.8, 'l')

@T('Wide data', 'pivot · one column per series', 'One column per series; Recharts and Chart.js take this.', 'df.pivot(columns="platform")')
def _(s):
    rows = [('2026-01', 412, 388, 205), ('2026-02', 436, 401, 219), ('2026-03', 451, 420, 236), ('2026-04', 470, 433, 241), ('2026-05', 492, 447, 260)]
    _sheet(s, ['date', 'iOS', 'Android', 'Web'], rows, [26, 18, 24, 16], lambda j, v: [None, A, TEAL, AMB][j] if j else 'k', x=14, y=8)
    p = P(s, x0=14, x1=82, y0=58, y1=72, xd=(0, 4), yd=(150, 520))
    for j, cc in enumerate([A, TEAL, AMB]): p.line(range(5), [r_[j + 1] for r_ in rows], cc, 0.8)
    s.line(14, 72, 82, 72, '#9AA3AF', 0.35)
    mono(s, 86, 63, 'one <Line> per', A, 2.7, 'l'); mono(s, 86, 67.5, 'column', A, 2.7, 'l')

@T('Aggregation', 'group-by · rollup', 'Sum, mean, or count per group before plotting.', 'aggregate: "mean"')
def _(s):
    r = nrng(311); groups = [('Mon', 40), ('Tue', 55), ('Wed', 48), ('Thu', 67), ('Fri', 35)]
    p = P(s, xd=(0, 5), yd=(0, 100)); p.grid([0, 50, 100], xt=[i + 0.5 for i in range(5)], xfmt=lambda v: groups[int(v)][0])
    for i, (t, m) in enumerate(groups):
        d = np.clip(r.normal(m, 12, 14), 4, 96); mean = d.mean()
        box(s, p.x(i + 0.2), p.y(mean), p.x(0.6) - p.x(0), p.y(0) - p.y(mean), A4, r=0.4)
        for v in d: dot(s, p.x(i + 0.5) + r.uniform(-3.5, 3.5), p.y(v), 0.6, '#9AA3AF', None)
        s.line(p.x(i + 0.2), p.y(mean), p.x(i + 0.8), p.y(mean), A, 1.0)
    lbl(s, p.x1, p.y0 - 1.5, 'mean per day', A, 3.0, 'r')

@T('Binning', 'bucketing', 'Groups continuous values or timestamps into ranges.', 'timeUnit: "yearmonth"')
def _(s):
    r = nrng(321); d = np.clip(r.gamma(4, 9, 80), 1, 99)
    for v in d: dot(s, 10 + v, 12 + r.uniform(-3.5, 3.5), 0.7, A2, None)
    s.line(10, 18, 110, 18, '#C9CED6', 0.35)
    edges = list(range(0, 101, 10))
    for e in edges: s.line(10 + e, 6, 10 + e, 68, '#E3E6EB', 0.3, dash=0.6)
    h, _ = np.histogram(d, bins=edges)
    kk = 36 / h.max()
    for i, c in enumerate(h):
        box(s, 10 + edges[i] + 0.5, 66 - c * kk, 9, c * kk, A, r=0.3)
        if c: mono(s, 10 + edges[i] + 5, 66 - c * kk - 1.4, str(c), 'k', 2.6)
    s.arrow(60, 21, 60, 27, A, 0.5, 1.4)
    s.line(10, 66, 110, 66, '#9AA3AF', 0.4)
    for e in (0, 50, 100): mono(s, 10 + e, 71, str(e), 'd', 2.7)

@T('Normalization', 'per-capita · rate', 'Divide by a base so groups of different size compare fairly.', 'use: per 100K people')
def _(s):
    data = [('CA', 39, 4200), ('TX', 30, 3600), ('FL', 22, 2900), ('VT', 0.65, 140), ('WY', 0.58, 130)]
    for k, (t, f, x0) in enumerate([('raw count', lambda d: d[2], 8), ('per 100K', lambda d: d[2] / d[1] / 10, 64)]):
        vals = [f(d) for d in data]; mx = max(vals)
        lbl(s, x0, 7, t, 'k' if k == 0 else A, 3.3, 'l')
        order = sorted(range(5), key=lambda i: -vals[i])
        for rnk, i in enumerate(order):
            y = 13 + rnk * 11; w = vals[i] / mx * 34
            box(s, x0 + 9, y, w, 7, '#B9BFC9' if k == 0 else A, r=0.5)
            lbl(s, x0 + 7, y + 4.8, data[i][0], 'k', 3.0, 'r', 'Inter-Medium')
            mono(s, x0 + 10 + w, y + 4.8, f'{vals[i]:,.0f}' if k == 0 else f'{vals[i]:.1f}', 'd', 2.6, 'l')

@T('Rolling average', 'moving average', 'A trailing mean that smooths a noisy series.', 'df.rolling(7).mean()')
def _(s):
    r = nrng(331); n = 90; t = np.arange(n)
    d = 50 + 15 * np.sin(t / 14) + t * 0.12 + r.normal(0, 7, n) + 10 * (t % 7 >= 5) * -1
    ma = np.convolve(d, np.ones(7) / 7, mode='valid')
    p = P(s, xd=(0, n - 1), yd=(0, 100)); p.grid([0, 50, 100], xt=[0, 30, 60, 89], xfmt=lambda v: ['Sep 1', 'Oct 1', 'Oct 31', 'Nov 29'][[0, 30, 60, 89].index(int(v))])
    p.line(t, d, '#C9CED6', 0.45); p.line(t[6:], ma, A, 1.1)
    lbl(s, p.x1, p.y0 + 2, '7-day avg', A, 3.0, 'r'); lbl(s, p.x1, p.y0 + 6.5, 'daily', 'd', 3.0, 'r')

@T('Outlier', 'anomaly', 'A point far from the rest; label it rather than hide it.', 'use: > 1.5 × IQR from box')
def _(s):
    r = nrng(341); x = r.uniform(5, 90, 50); y = 0.6 * x + 15 + r.normal(0, 6, 50)
    p = P(s, xd=(0, 100), yd=(0, 100)); p.grid([0, 50, 100], xt=[0, 50, 100])
    for a, b in zip(x, y): dot(s, p.x(a), p.y(b), 0.9, '#9AA3AF', None)
    ox, oy = p.x(70), p.y(92); dot(s, ox, oy, 1.3, DN, 'w', 0.4); s.circ(ox, oy, 3.6, None, DN, 0.45, dash=0.7)
    lbl(s, ox - 5, oy + 1, 'order #4471', DN, 3.0, 'r'); mono(s, ox - 5, oy + 5, '5.2 SD above trend', 'd', 2.6, 'r')

@T('Number format', 'tick format', 'Units, separators, and precision: $1.2M, 34%, 1,234.', 'd3.format("$.2s")')
def _(s):
    rows = [('1234567', '"$.2s"', '$1.2M'), ('0.3412', '".0%"', '34%'), ('1234.5', '",.1f"', '1,234.5'), ('-0.042', '"+.1%"', '−4.2%'), ('8400', '"~s"', '8.4k')]
    mono(s, 8, 8, 'raw', 'd', 2.8, 'l'); mono(s, 44, 8, 'specifier', 'd', 2.8, 'l'); mono(s, 112, 8, 'shown', 'd', 2.8, 'r')
    s.line(8, 10.5, 112, 10.5, '#C9CED6', 0.35)
    for i, (a, b, c) in enumerate(rows):
        y = 18 + i * 11
        mono(s, 8, y, a, 'k', 3.2, 'l'); mono(s, 44, y, b, A, 3.2, 'l'); lbl(s, 112, y, c, 'x', 3.8, 'r', 'Inter-Bold')
        if i < 4: s.line(8, y + 4, 112, y + 4, '#ECEEF2', 0.3)

@T('Time scale', 'date axis', 'A continuous axis that spaces dates by real time, gaps included.', 'd3.scaleUtc()')
def _(s):
    days = [0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 14, 15, 16, 21, 22, 23, 24, 25, 28, 29, 30]
    r = rng(351); vals = [50 + r.uniform(-12, 12) + d * 0.6 for d in days]
    p = P(s, y1=56, xd=(0, 30), yd=(0, 100)); p.grid([0, 50, 100])
    for d in range(0, 31, 7):
        s.line(p.x(d), p.y1, p.x(d), p.y1 + 1.6, '#6B7280', 0.4); mono(s, p.x(d), p.y1 + 4.8, f'{d + 2}' if d else 'Nov 2', 'd', 2.7)
    mono(s, p.x0, p.y1 + 10, 'Nov 2026', 'k', 2.8, 'l')
    p.line(days, vals, A, 0.7)
    for d, v in zip(days, vals): dot(s, p.x(d), p.y(v), 0.8, A, None)
    s.rect(p.x(17.2), p.y0, p.x(20.8) - p.x(17.2), p.y1 - p.y0, A, None, r=0, alpha=0.07)
    lbl(s, p.x(19), p.y0 + 3, 'no data', A, 2.9, 'c', 'Inter-Medium')

@T('SVG vs canvas', 'renderer', 'SVG for crisp, accessible charts; canvas for 10K+ marks.', "renderer: 'canvas'")
def _(s):
    s.rect(6, 6, 50, 52, 'w', None, r=1.5); s.rect(64, 6, 50, 52, 'w', None, r=1.5)
    p = P(s, x0=10, x1=52, y0=12, y1=52, xd=(0, 5), yd=(0, 80))
    for i, v in enumerate([30, 52, 41, 66, 58]):
        box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), A, r=0.4)
    s.rect(p.x(3.15) - 0.8, p.y(66) - 0.8, p.x(0.7) - p.x(0) + 1.6, p.y(0) - p.y(66) + 1.6, None, AMB, r=0.6, lw=0.45, dash=0.6)
    r = nrng(361); x = r.normal(0, 1, 4000); y = x * 0.5 + r.normal(0, 0.8, 4000)
    for a, b in zip(x, y):
        if abs(a) < 2.4 and abs(b) < 2.4: s.rect(89 + a * 9.5, 32 - b * 9.5, 0.6, 0.6, A, None, r=0, alpha=0.35)
    lbl(s, 6, 64, 'SVG', 'x', 3.4, 'l'); mono(s, 6, 69, 'DOM nodes · a11y · CSS', 'd', 2.6, 'l')
    lbl(s, 64, 64, 'canvas', 'x', 3.4, 'l'); mono(s, 64, 69, '4,000 points · one bitmap', 'd', 2.6, 'l')

@T('Responsive chart', 'fluid container', 'Redraws to fit its container as the screen changes.', '<ResponsiveContainer>')
def _(s):
    vals = [30, 52, 41, 66, 58, 74, 62, 80]
    for (x0, y0, w, h, n, t) in [(4, 10, 58, 40, 8, 'desktop'), (66, 10, 30, 40, 5, 'tablet'), (100, 10, 16, 30, 3, 'phone')]:
        s.rect(x0, y0, w, h, 'w', '#9AA3AF', r=1.6 if w > 20 else 2.2, lw=0.45)
        p = P(s, x0=x0 + 3, x1=x0 + w - 3, y0=y0 + 6, y1=y0 + h - 4, xd=(0, n), yd=(0, 85))
        for i, v in enumerate(vals[-n:]):
            box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), A, r=0.3)
        s.bar(x0 + 3, y0 + 2.3, w * 0.4, '#D5D9E0', 1.6)
        mono(s, x0 + w / 2, y0 + h + 5, t, 'd', 2.7)
    mono(s, 60, 70, 'fewer bars, same chart', A, 2.8)

@T('Chart theme', 'style tokens', 'Shared fonts, colors, and grid style across every chart.', 'echarts.registerTheme()')
def _(s):
    vals = [30, 52, 41, 66, 58, 74]
    for k, (bg, fg, grid, bar, t) in enumerate([('#FFFFFF', '#6B7280', '#E6E8EC', A, 'light'), ('#111827', '#9CA3AF', '#273142', '#A5B4FC', 'dark')]):
        x0 = 6 + k * 56; s.rect(x0, 6, 52, 50, bg, None if k else '#E3E6EB', r=2, lw=0.35)
        p = P(s, x0=x0 + 10, x1=x0 + 48, y0=14, y1=50, xd=(0, 6), yd=(0, 80))
        for v in (0, 40, 80): s.line(p.x0, p.y(v), p.x1, p.y(v), grid, 0.35); mono(s, p.x0 - 1.4, p.y(v) + 1, str(v), fg, 2.6, 'r')
        for i, v in enumerate(vals): box(s, p.x(i + 0.18), p.y(v), p.x(0.64) - p.x(0), p.y(0) - p.y(v), bar, r=0.5)
        lbl(s, x0 + 4, 11, t, '#FFFFFF' if k else 'x', 3.0, 'l')
    for i, (t, cc) in enumerate([('--chart-1', A), ('--grid', '#E6E8EC'), ('--font', '#111827')]):
        s.rect(6 + i * 37, 63, 3.4, 3.4, cc, '#C9CED6' if i == 1 else None, r=0.6, lw=0.3); mono(s, 11 + i * 37, 65.9, t, 'k', 2.7, 'l')

# =====================================================================
section('Dashboards', 'Tiles, deltas, and the discipline that keeps a board readable.')

@T('KPI tile', 'big number · stat card', 'One key number with its label, delta, and a hint of trend.', 'use: top row of a dashboard')
def _(s):
    s.shadow(12, 8, 96, 60, r=3, lvl=1); card(s, 12, 8, 96, 60, r=3)
    lbl(s, 19, 18, 'Monthly recurring revenue', 'k', 3.6, 'l', 'Inter-Medium')
    lbl(s, 19, 34, '$4.21M', 'x', 11, 'l', 'Inter-Bold')
    s.rect(19, 40, 22, 6.4, '#DDF5EB', None, r=3.2); tri(s, 23, 43.6, True, 1.4, UP); lbl(s, 26, 44.6, '12.4%', UP, 3.2, 'l', 'Inter-SemiBold')
    mono(s, 44, 44.6, 'vs Oct', 'd', 2.9, 'l')
    spark(s, 19, 50, 82, 12, 371, A, 0.4, 30, 0.8)

@T('Delta indicator', 'change badge', 'The change vs a prior period, colored by good or bad.', 'use: vs prior period, ±%')
def _(s):
    rows = [('Revenue', '+12.4%', True, True), ('Cost per order', '+3.1%', True, False), ('Churn', '−0.4 pts', False, True), ('Signups', '−8.0%', False, False)]
    for i, (t, d, up, good) in enumerate(rows):
        y = 9 + i * 16
        lbl(s, 8, y + 4, t, 'k', 3.4, 'l', 'Inter-Medium')
        cc = UP if good else DN
        s.rect(66, y - 0.6, 40, 7.4, mix(cc, '#FFFFFF', 0.85), None, r=3.7)
        tri(s, 71, y + 3, up, 1.5, cc); lbl(s, 75, y + 4.3, d, cc, 3.3, 'l', 'Inter-SemiBold')
        if i < 3: s.line(8, y + 10, 112, y + 10, '#E6E8EC', 0.3)
    mono(s, 8, 74, 'color = good or bad, not up or down', 'd', 2.8, 'l')

def arrow_icon(s, x, y, kind):
    cc = {'up': UP, 'flat': '#9AA3AF', 'down': DN}[kind]
    s.circ(x, y, 3.0, mix(cc, '#FFFFFF', 0.85), None)
    if kind == 'flat': s.arrow(x - 1.6, y, x + 1.7, y, cc, 0.6, 1.1)
    elif kind == 'up': s.arrow(x - 1.3, y + 1.3, x + 1.3, y - 1.3, cc, 0.6, 1.1)
    else: s.arrow(x - 1.3, y - 1.3, x + 1.3, y + 1.3, cc, 0.6, 1.1)

@T('Trend arrow', 'direction icon', 'An up, flat, or down arrow that sums up the direction.', 'use: tables, compact KPIs')
def _(s):
    rows = [('Active users', '48.2K', 'up'), ('Avg session', '6m 12s', 'flat'), ('Error rate', '0.8%', 'down'), ('NPS', '61', 'up'), ('Tickets', '312', 'down')]
    mono(s, 8, 6, 'metric', 'd', 2.7, 'l'); mono(s, 84, 6, 'value', 'd', 2.7, 'r'); mono(s, 108, 6, 'trend', 'd', 2.7, 'c')
    for i, (t, v, k) in enumerate(rows):
        y = 15 + i * 12
        lbl(s, 8, y, t, 'k', 3.3, 'l', 'Inter-Medium'); lbl(s, 84, y, v, 'x', 3.5, 'r', 'Inter-SemiBold')
        arrow_icon(s, 108, y - 1.2, k)
        s.line(8, y + 4.5, 114, y + 4.5, '#E6E8EC', 0.3)

@T('Target line', 'goal line', 'A line at the goal, so progress reads at a glance.', 'ax.axhline(target, ls="--")')
def _(s):
    vals = [52, 61, 58, 70, 76, 84, 81, 93, 97]
    p = P(s, x1=100, xd=(0, 9), yd=(0, 120)); p.grid([0, 40, 80, 120], xt=[i + 0.5 for i in range(9)], xfmt=lambda v: MON3[int(v) + 3])
    for i, v in enumerate(vals):
        box(s, p.x(i + 0.18), p.y(v), p.x(0.64) - p.x(0), p.y(0) - p.y(v), A if v >= 90 else A3, r=0.4)
    s.line(p.x0, p.y(90), p.x1, p.y(90), 'x', 0.6, dash=1.1)
    lbl(s, p.x1 + 1.2, p.y(90) + 1.1, 'goal', 'x', 3.0, 'l'); mono(s, p.x1 + 1.2, p.y(90) + 5, '90', 'd', 2.7, 'l')

@T('Sparkline in table', 'inline chart', 'A tiny trend in each row, beside the current value.', 'use: watchlists, tickers')
def _(s):
    rows = [('NVDA', '$182.40', '+2.1%', 381, 0.5), ('AAPL', '$241.10', '−0.6%', 382, -0.2), ('MSFT', '$512.75', '+0.9%', 383, 0.3), ('TSLA', '$318.20', '−3.4%', 384, -0.5), ('AMD', '$164.05', '+1.2%', 385, 0.35)]
    mono(s, 6, 6, 'ticker', 'd', 2.7, 'l'); mono(s, 50, 6, 'price', 'd', 2.7, 'r'); mono(s, 58, 6, '30d', 'd', 2.7, 'l'); mono(s, 114, 6, 'chg', 'd', 2.7, 'r')
    for i, (t, pr, ch, seed, dr) in enumerate(rows):
        y = 16 + i * 12; up = not ch.startswith('−')
        lbl(s, 6, y, t, 'x', 3.4, 'l', 'Inter-Bold'); mono(s, 50, y, pr, 'k', 3.0, 'r')
        spark(s, 58, y - 5, 36, 6.4, seed, UP if up else DN, dr, 24, 0.55)
        lbl(s, 114, y, ch, UP if up else DN, 3.1, 'r', 'Inter-SemiBold')
        s.line(6, y + 3.6, 114, y + 3.6, '#E6E8EC', 0.3)

@T('Heat table', 'conditional formatting', 'Table cells shaded by value so patterns pop out.', 'use: cohort retention')
def _(s):
    cohorts = ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov']; r = rng(391)
    mono(s, 6, 7, 'cohort', 'd', 2.7, 'l')
    for j in range(6): mono(s, 30 + j * 14 + 6.5, 7, f'M{j}', 'd', 2.7)
    for i, c in enumerate(cohorts):
        y = 10 + i * 10; lbl(s, 6, y + 6, c, 'k', 3.1, 'l', 'Inter-Medium')
        v = 100
        for j in range(6 - i):
            if j: v = v * (0.62 if j == 1 else 0.88) + r.uniform(-3, 3)
            s.rect(30 + j * 14, y, 13.4, 9.4, seq(v / 100 * 0.95), None, r=0.6)
            mono(s, 30 + j * 14 + 6.7, y + 5.9, f'{v:.0f}%', 'w' if v > 50 else 'x', 2.8)

@T('Gauge', 'dial · speedometer', 'A needle on an arc against bands; use it sparingly.', "type: 'gauge'")
def _(s):
    cx, cy, R = 60, 54, 36
    wedge(s, cx, cy, R - 7, R, -90, 90, '#E6E8EC', None)
    for a0, a1, cc in [(-90, -18, DN), (-18, 36, AMB), (36, 90, UP)]:
        wedge(s, cx, cy, R + 1.2, R + 2.8, a0 + 0.8, a1 - 0.8, cc, None)
    v = 72; ang = -90 + v / 100 * 180
    wedge(s, cx, cy, R - 7, R, -90, ang, A, None)
    nx, ny = cx + (R - 11) * math.sin(math.radians(ang)), cy - (R - 11) * math.cos(math.radians(ang))
    s.line(cx, cy, nx, ny, 'x', 1.0); s.circ(cx, cy, 2.2, 'x', None)
    lbl(s, cx, cy + 12, f'{v}', 'x', 8, 'c', 'Inter-Bold'); mono(s, cx, cy + 17.5, 'uptime score', 'd', 2.8)
    mono(s, cx - R + 3.5, cy + 4.5, '0', 'd', 2.8); mono(s, cx + R - 3.5, cy + 4.5, '100', 'd', 2.8)

@T('Progress bar', 'meter', 'A filled track shows how much of a goal is done.', '<meter value={0.78} />')
def _(s):
    rows = [('Q4 sales quota', 0.78, A), ('Hiring plan', 0.55, TEAL), ('Storage used', 0.92, DN), ('Onboarding', 0.34, AMB)]
    for i, (t, v, cc) in enumerate(rows):
        y = 8 + i * 16
        lbl(s, 8, y + 2, t, 'k', 3.3, 'l', 'Inter-Medium'); lbl(s, 112, y + 2, f'{v * 100:.0f}%', 'x', 3.3, 'r', 'Inter-SemiBold')
        s.rect(8, y + 5, 104, 4.2, '#E6E8EC', None, r=2.1); s.rect(8, y + 5, 104 * v, 4.2, cc, None, r=2.1)

@T('Top-N list', 'leaderboard', 'The largest few items as a ranked list with bars.', 'use: top pages, products')
def _(s):
    rows = [('/pricing', 18.2), ('/docs/start', 14.6), ('/blog/agents', 11.3), ('/changelog', 7.9), ('/careers', 5.1)]
    lbl(s, 6, 6, 'Top 5 pages', 'x', 3.6, 'l'); mono(s, 114, 6, 'views (K)', 'd', 2.7, 'r')
    for i, (t, v) in enumerate(rows):
        y = 12 + i * 12
        mono(s, 6, y + 5, f'{i + 1}', 'd', 3.0, 'l')
        s.rect(12, y, v / 18.2 * 88, 8, A if i == 0 else A4, None, r=1.2)
        lbl(s, 14, y + 5.4, t, 'w' if i == 0 else 'x', 3.0, 'l', 'MonoR')
        lbl(s, 114, y + 5.4, f'{v}', 'x', 3.2, 'r', 'Inter-SemiBold')

@T('Date range filter', 'time picker', 'Sets the period that every chart on the board shows.', 'use: 7D / 30D / 90D / YTD')
def _(s):
    opts = ['7D', '30D', '90D', 'YTD', 'Custom']
    s.rect(6, 6, 108, 10, '#F1F2F5', None, r=2.4); x = 7
    for t in opts:
        w = s.tw(t, 3.3, 'Inter-SemiBold') + 7.5
        if t == '30D': s.rect(x, 7, w, 8, 'w', None, r=1.8); s.shadow(x, 7, w, 8, r=1.8, lvl=1); s.rect(x, 7, w, 8, 'w', None, r=1.8)
        lbl(s, x + w / 2, 12.2, t, 'x' if t == '30D' else 'k', 3.3, 'c', 'Inter-SemiBold'); x += w + 1.5
    s.rect(6, 20, 64, 9, 'w', '#C9CED6', r=1.8, lw=0.4)
    s.rect(9, 22.5, 4.2, 4, None, 'k', r=0.6, lw=0.4); s.line(9, 23.8, 13.2, 23.8, 'k', 0.35)
    mono(s, 16, 25.6, 'Nov 14 – Dec 14, 2026', 'x', 2.9, 'l')
    p = P(s, x0=6, x1=114, y0=36, y1=70, xd=(0, 29), yd=(0, 100))
    w = np.array(walk(401, 30, 40, 5, 0.8)); w = 15 + (w - w.min()) / (w.max() - w.min()) * 75
    p.area(range(30), w, c=A, alpha=0.15); p.line(range(30), w, A, 0.8); s.line(6, 70, 114, 70, '#9AA3AF', 0.4)

@T('Period comparison', 'vs prior period', 'This period over the last, often drawn as a ghost line.', 'use: WoW, MoM, YoY')
def _(s):
    p = P(s, xd=(0, 29), yd=(0, 100)); p.grid([0, 50, 100], xt=[0, 7, 14, 21, 28], xfmt=lambda v: f'Day {int(v) + 1}')
    prev = np.array(walk(411, 30, 35, 3, 0.6)); cur = prev + np.linspace(0, 16, 30) + np.array(walk(412, 30, 0, 1.6, 0))
    p.line(range(30), np.clip(prev, 3, 97), '#B9BFC9', 0.8, dash=1.0); p.line(range(30), np.clip(cur, 3, 97), A, 1.0)
    s.line(22, 4, 27, 4, A, 1.0); lbl(s, 28.5, 5.1, 'Dec 2026', 'k', 3.0, 'l', 'Inter-Medium')
    s.line(50, 4, 55, 4, '#B9BFC9', 0.8, dash=1.0); lbl(s, 56.5, 5.1, 'Nov 2026', 'k', 3.0, 'l', 'Inter-Medium')
    tag(s, p.x(29) - 6, p.y(min(cur[-1], 97)) - 4.5, '+21%', UP)

@T('Data density', 'information density', 'How much data each square inch shows; aim high but legible.', 'use: ops, trading, on-call')
def _(s):
    r = rng(421)
    names = ['api', 'web', 'auth', 'db', 'queue', 'cdn', 'search', 'billing', 'mail', 'cron', 'ml', 'cache']
    for i, nm in enumerate(names):
        c_, r_ = i % 3, i // 3; x = 5 + c_ * 37.5; y = 5 + r_ * 17.5
        card(s, x, y, 35.5, 15.5, r=1.2)
        bad = nm in ('queue', 'ml')
        s.circ(x + 3, y + 3.6, 0.9, DN if bad else UP, None)
        lbl(s, x + 5, y + 4.6, nm, 'x', 2.8, 'l', 'Inter-SemiBold'); mono(s, x + 33.5, y + 4.6, f'{r.randint(20, 380)}ms', DN if bad else 'k', 2.5, 'r')
        spark(s, x + 2.5, y + 7, 30.5, 6, 430 + i, DN if bad else A, 0.3 if bad else 0, 30, 0.45, False)

@T('Data-ink ratio', 'Tufte', 'The share of ink that shows data; erase the rest.', 'use: drop borders, heavy grids')
def _(s):
    vals = [30, 52, 41, 66, 58]
    for k, x0 in enumerate([6, 64]):
        p = P(s, x0=x0 + 7, x1=x0 + 48, y0=14, y1=58, xd=(0, 5), yd=(0, 80))
        if k == 0:
            s.rect(x0, 8, 52, 58, '#E8EAEE', '#6B7280', r=0, lw=0.8)
            for v in (0, 20, 40, 60, 80): s.line(p.x0, p.y(v), p.x1, p.y(v), '#6B7280', 0.4); mono(s, p.x0 - 1.2, p.y(v) + 1, str(v), 'k', 2.5, 'r')
            for v in range(6): s.line(p.x(v), p.y0, p.x(v), p.y1, '#6B7280', 0.4)
            for i, v in enumerate(vals):
                box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), '#6B7280', 'x', 0.6)
        else:
            for i, v in enumerate(vals):
                box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), A, r=0.4)
                mono(s, p.x(i + 0.5), p.y(v) - 1.5, str(v), 'k', 2.6)
            s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.4)
        lbl(s, x0, 5, 'before' if k == 0 else 'after', 'k' if k == 0 else A, 3.2, 'l')

@T('Chart junk', 'decoration · 3D effects', '3D, heavy grids, and ornaments that hide the data.', 'avoid: 3D pies, gradients, shadows')
def _(s):
    cx, cy, rx, ry, d = 34, 32, 26, 13, 8
    vals = [38, 26, 20, 16]; cols = [A, TEAL, AMB, PINK]; a = 0
    import math as m
    def ep(ang, dy=0): return (cx + rx * m.sin(m.radians(ang)), cy - ry * m.cos(m.radians(ang)) + dy)
    for v, cc in zip(vals, cols):
        a1 = a + v * 3.6
        if 90 < a1 or a < 270:
            pts = [ep(t) for t in np.linspace(max(a, 90), min(a1, 270), 20)] if max(a, 90) < min(a1, 270) else []
            if pts: poly(s, pts + [ep(t, d) for t in np.linspace(min(a1, 270), max(a, 90), 20)], mix(cc, '#000000', 0.35), None)
        a = a1
    a = 0
    for v, cc in zip(vals, cols):
        a1 = a + v * 3.6; poly(s, [(cx, cy)] + [ep(t) for t in np.linspace(a, a1, 24)], cc, 'w', 0.4); a = a1
    s.circ(cx - 10, cy - 5, 6, 'w', None, alpha=0.25)
    lbl(s, cx, 61, 'SALES!!!', 'r', 5.5, 'c', 'Inter-ExtraBold')
    for i, v in enumerate([40, 62, 50]):
        x = 72 + i * 13; h = v * 0.6
        poly(s, [(x, 64 - h), (x + 3.5, 60.5 - h), (x + 12.5, 60.5 - h), (x + 9, 64 - h)], mix(A, '#FFFFFF', 0.4), None)
        poly(s, [(x + 9, 64 - h), (x + 12.5, 60.5 - h), (x + 12.5, 60.5), (x + 9, 64)], mix(A, '#000000', 0.35), None)
        s.rect(x, 64 - h, 9, h, A, None, r=0); hatch(s, x, 64 - h, 9, h, 'w', 1.4, 0.3)
    s.line(68, 64, 116, 64, 'x', 1.2)

@T('Empty & loading state', 'skeleton chart', 'What a chart shows before data arrives or when none exists.', 'use: "No data for this range"')
def _(s):
    card(s, 4, 6, 54, 64, r=2)
    s.bar(9, 11, 22, '#E3E6EB', 3); s.bar(9, 17, 14, '#ECEEF2', 2.4)
    for i, h in enumerate([18, 28, 22, 34, 26, 38]):
        s.rect(10 + i * 7.6, 64 - h, 5.4, h, '#ECEEF2', None, r=0.8)
    s.rect(4, 6, 54, 64, 'w', None, r=2, alpha=0.0)
    card(s, 62, 6, 54, 64, r=2)
    s.circ(89, 28, 7, '#EEF0FF', None); s.rect(85, 25, 8, 7, None, A, r=0.8, lw=0.5); s.line(85, 28, 93, 28, A, 0.4)
    lbl(s, 89, 44, 'No data for this range', 'x', 3.3, 'c', 'Inter-SemiBold'); mono(s, 89, 49, 'Try a wider date range', 'd', 2.6)
    s.rect(77, 54, 24, 7.5, A, None, r=1.8); lbl(s, 89, 58.9, 'Reset filters', 'w', 3.0, 'c', 'Inter-SemiBold')
    mono(s, 31, 75, 'loading', 'd', 2.7); mono(s, 89, 75, 'empty', 'd', 2.7)

@T('Accessible chart', 'a11y chart', 'Alt text, a data table, and patterns that do not rely on color.', 'role="img" aria-label="…"')
def _(s):
    p = P(s, x0=10, x1=70, y0=8, y1=56, xd=(0, 3), yd=(0, 80))
    p.grid([0, 40, 80], xt=[0.5, 1.5, 2.5], xfmt=lambda v: ['2024', '2025', '2026'][int(v)])
    for i, v in enumerate([34, 51, 72]):
        x = p.x(i + 0.2); w = p.x(0.6) - p.x(0)
        for k, (f, cc) in enumerate([(0.55, A), (0.45, TEAL)]):
            y0 = p.y(v * (f if k == 0 else 1)); y1_ = p.y(0 if k == 0 else v * 0.55)
            s.rect(x, y0, w, y1_ - y0, mix(cc, '#FFFFFF', 0.25), None, r=0)
            if k == 1: hatch(s, x, y0, w, y1_ - y0, 'w', 1.5, 0.4)
    s.rect(p.x(2.2) - 1, p.y(72) - 1, p.x(0.6) - p.x(0) + 2, p.y(0) - p.y(72) + 2, None, AMB, r=1, lw=0.7)
    s.rect(76, 8, 38, 30, 'w', '#C9CED6', r=1.5, lw=0.35)
    mono(s, 78, 13, 'aria-label', A, 2.7, 'l')
    for i, t in enumerate(['"Revenue rose', 'from $34M in', '2024 to $72M', 'in 2026."']): lbl(s, 78, 19 + i * 4.4, t, 'x', 2.9, 'l', 'Inter-Medium')
    s.rect(76, 42, 38, 9, '#F1F2F5', None, r=1.5); mono(s, 95, 47.8, 'View as table', 'k', 2.8)
    s.rect(10, 64, 3.4, 3.4, A, None, r=0.4); lbl(s, 15, 66.9, 'Product', 'k', 2.8, 'l', 'Inter-Medium')
    s.rect(36, 64, 3.4, 3.4, TEAL, None, r=0.4); hatch(s, 36, 64, 3.4, 3.4, 'w', 1.1, 0.35); lbl(s, 41, 66.9, 'Services', 'k', 2.8, 'l', 'Inter-Medium')
