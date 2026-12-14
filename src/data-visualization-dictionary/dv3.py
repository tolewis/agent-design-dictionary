from ckit import *

G1, G2 = '#B9BFC9', '#D5D9E0'
def base_line(s, seed=101, p=None, c=G1, n=20, lw=0.8, area=False):
    p = p or P(s, xd=(0, n - 1), yd=(0, 100))
    w = np.array(walk(seed, n, 35, 5, 1.2)); w = 18 + (w - w.min()) / (w.max() - w.min()) * 64
    if area: p.area(range(n), w, c=c, alpha=0.15)
    p.line(range(n), w, c, lw); return p, w

# =====================================================================
section('Chart Anatomy', 'The named parts of a chart, so you can ask for each one.')

@T('Axis', 'x-axis · y-axis', 'The scale line with ticks that maps values to position.', '<XAxis dataKey="date" />')
def _(s):
    p = P(s, x0=20, y1=60, xd=(0, 19), yd=(0, 100))
    base_line(s, p=p)
    s.line(p.x0, p.y0 - 2, p.x0, p.y1, A, 0.8); s.line(p.x0, p.y1, p.x1, p.y1, A, 0.8)
    for v in (0, 50, 100): s.line(p.x0 - 1.2, p.y(v), p.x0, p.y(v), A, 0.5); mono(s, p.x0 - 2, p.y(v) + 1, str(v), A, 2.9, 'r')
    for v in (0, 5, 10, 15): s.line(p.x(v), p.y1, p.x(v), p.y1 + 1.2, A, 0.5); mono(s, p.x(v), p.y1 + 4.3, MON3[v // 5 * 3], A, 2.9)
    tag(s, p.x(15.5), p.y1 + 10.5, 'x-axis'); tag(s, p.x0 + 9, p.y0 - 1, 'y-axis')

@T('Tick', 'tick mark · tick label', 'Marks and labels at round intervals along an axis.', 'd3.axisLeft(y).ticks(5)')
def _(s):
    p = P(s, x0=24, y0=10, y1=58, xd=(0, 19), yd=(0, 100))
    base_line(s, p=p); s.line(p.x0, p.y0, p.x0, p.y1, '#9AA3AF', 0.45); s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.45)
    for v in (0, 25, 50, 75, 100):
        s.line(p.x0 - 2, p.y(v), p.x0, p.y(v), A, 0.6); mono(s, p.x0 - 3, p.y(v) + 1, f'{v}', A, 3.0, 'r')
    for v in (0, 5, 10, 15):
        s.line(p.x(v), p.y1, p.x(v), p.y1 + 2, A, 0.6)
    tag(s, p.x0 - 6, 4.5, 'tick labels', A)
    tag(s, p.x(10), 69, 'tick marks', A); s.line(p.x(10), 66.2, p.x(10), p.y1 + 2.8, A, 0.35)

@T('Gridline', 'grid', 'Faint lines from the ticks across the plot to aid reading.', '<CartesianGrid />')
def _(s):
    p = P(s, xd=(0, 19), yd=(0, 100))
    for v in (0, 25, 50, 75, 100): s.line(p.x0, p.y(v), p.x1, p.y(v), A3, 0.45); mono(s, p.x0 - 1.6, p.y(v) + 1, str(v), 'd', 2.9, 'r')
    for v in (5, 10, 15): s.line(p.x(v), p.y0, p.x(v), p.y1, A3, 0.45, dash=0.7)
    base_line(s, p=p, c='#6B7280'); s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.45)
    tag(s, p.x(17), p.y(87.5), 'horizontal', A); tag(s, p.x(10), p.y1 + 6, 'vertical (dashed)', A)

@T('Legend', 'key', 'Maps colors or shapes to series; direct labels often beat it.', '<Legend align="right" />')
def _(s):
    p = P(s, y0=18, xd=(0, 19), yd=(0, 100))
    p.grid([0, 50, 100])
    for seed, cc in [(111, A), (112, TEAL), (113, AMB)]:
        w = np.clip(np.array(walk(seed, 20, 40, 5, 1.2)), 5, 95); p.line(range(20), w, cc, 0.8)
    s.rect(30, 3, 74, 9, 'w', A, r=1.5, lw=0.6)
    for i, (t, cc) in enumerate([('Search', A), ('Social', TEAL), ('Email', AMB)]):
        s.line(34 + i * 23, 7.5, 38 + i * 23, 7.5, cc, 1.0); lbl(s, 39.5 + i * 23, 8.6, t, 'k', 3.0, 'l', 'Inter-Medium')

@T('Axis label', 'axis title', 'Names the measure and its unit on each axis.', 'ax.set_ylabel("Revenue")')
def _(s):
    p = P(s, x0=24, y1=58, xd=(0, 19), yd=(0, 100))
    base_line(s, p=p, area=True); p.grid([0, 50, 100], xt=[0, 5, 10, 15], xfmt=lambda v: str(2022 + int(v) // 5))
    rtext(s, 9, (p.y0 + p.y1) / 2, 'Revenue ($M)', 3.4, A, 'Inter-SemiBold')
    lbl(s, (p.x0 + p.x1) / 2, 71, 'Fiscal year', A, 3.4, 'c', 'Inter-SemiBold')

@T('Data label', 'value label', 'The value printed on or beside each mark.', '<LabelList dataKey="v" />')
def _(s):
    vals = [12.4, 18.9, 15.2, 24.7, 31.0]
    p = P(s, y0=10, xd=(0, 5), yd=(0, 35))
    p.grid([], xt=[0.5, 1.5, 2.5, 3.5, 4.5], xfmt=lambda v: MON3[int(v)])
    for i, v in enumerate(vals):
        box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), G2 if i < 4 else A3, r=0.6)
        lbl(s, p.x(i + 0.5), p.y(v) - 1.8, f'${v}K', A, 3.2, 'c', 'Inter-Bold')

@T('Annotation', 'callout', 'Text and a pointer that explain a notable point.', 'ax.annotate("Launch", xy=pt)')
def _(s):
    p, w = base_line(s, 121, P(s, xd=(0, 19), yd=(0, 100)), '#6B7280')
    p.grid([0, 50, 100])
    i = int(np.argmax(np.diff(w))) + 1
    x, y = p.x(i), p.y(w[i]); dot(s, x, y, 1.4, A)
    tx, ty = (x - 30, 14) if x > 60 else (x + 6, 14)
    s.curve((tx + 13, ty + 4), (tx + 13, y - 2), (x - 6, y), (x - 1.8, y), A, 0.45)
    s.rect(tx, ty - 4.6, 28, 9, 'w', A, r=1.3, lw=0.5)
    lbl(s, tx + 2, ty - 0.6, 'v2 launch', A, 3.1, 'l', 'Inter-Bold'); mono(s, tx + 2, ty + 3.2, f'+{w[i] - w[i - 1]:.0f} pts in a day', 'k', 2.6, 'l')

@T('Reference line', 'rule · threshold line', 'A line at a fixed value: average, target, or limit.', '<ReferenceLine y={100} />')
def _(s):
    p = P(s, x1=100, xd=(0, 19), yd=(0, 100))
    p.grid([0, 50, 100])
    r = rng(131)
    for i in range(20):
        v = 30 + 25 * math.sin(i / 3) + r.uniform(-8, 8) + 10
        box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), A2 if v > 70 else G2, r=0.3)
    s.line(p.x0, p.y(70), p.x1, p.y(70), DN, 0.6, dash=1.0); lbl(s, p.x1 + 1, p.y(70) + 1.1, 'SLA 70', DN, 2.9, 'l')
    s.line(p.x0, p.y(42), p.x1, p.y(42), A, 0.6); lbl(s, p.x1 + 1, p.y(42) + 1.1, 'avg 42', A, 2.9, 'l')

@T('Title & subtitle', 'headline · dek', 'Title states the takeaway; the subtitle gives scope and units.', 'use: "Sales doubled in Q3"')
def _(s):
    lbl(s, 8, 9, 'Sales doubled in Q3', 'x', 5.4, 'l', 'Inter-Bold')
    mono(s, 8, 15, 'Monthly revenue, $K · Jan–Dec 2026', 'k', 3.0, 'l')
    s.line(6, 4, 6, 16.5, A, 0.8)
    p = P(s, x0=16, y0=22, y1=66, xd=(0, 11), yd=(0, 120))
    p.grid([0, 60, 120], xt=[0, 3, 6, 9], xfmt=lambda v: MON3[int(v)])
    vals = [42, 45, 44, 48, 51, 50, 70, 88, 96, 98, 101, 104]
    for i, v in enumerate(vals):
        box(s, p.x(i + 0.15), p.y(v), p.x(0.7) - p.x(0), p.y(0) - p.y(v), A if 6 <= i <= 8 else G2, r=0.3)

@T('Source note', 'caption · footnote', 'Small text that names the data source and date.', 'use: "Source: BLS, Nov 2026"')
def _(s):
    p = P(s, y0=6, y1=54, xd=(0, 23), yd=(3, 6))
    ur = [4.0, 3.9, 3.9, 3.8, 3.9, 4.0, 4.1, 4.2, 4.1, 4.1, 4.2, 4.2, 4.1, 4.0, 4.2, 4.2, 4.3, 4.3, 4.4, 4.3, 4.4, 4.5, 4.4, 4.5]
    p.grid([3, 4, 5, 6], fmt=lambda v: f'{v}%', xt=[0, 12], xfmt=lambda v: '2025' if v == 0 else '2026')
    p.line(range(24), ur, '#6B7280', 0.8)
    s.line(6, 62.5, 114, 62.5, '#E3E6EB', 0.4)
    mono(s, 6, 67.5, 'Source: U.S. Bureau of Labor Statistics,', A, 2.9, 'l')
    mono(s, 6, 71.5, 'seasonally adjusted. Data through Nov 2026.', A, 2.9, 'l')

@T('Margin & plot area', 'padding · inner area', 'Room for axes around the region where the data draws.', 'margin={{top: 8, left: 32}}')
def _(s):
    s.rect(6, 4, 108, 70, 'w', '#C9CED6', r=1.5, lw=0.5)
    x0, y0, x1, y1 = 30, 14, 106, 58
    s.rect(x0, y0, x1 - x0, y1 - y0, mix(A, '#FFFFFF', 0.9), A, r=0, lw=0.5, dash=0.8)
    p = P(s, x0, y0 + 3, x1, y1, xd=(0, 19), yd=(0, 100)); base_line(s, 141, p, A2)
    lbl(s, (x0 + x1) / 2, y0 + 7.5, 'plot area', A, 3.2)
    for (xa, ya, xb, yb, t, lx, ly) in [(6, 40, x0, 40, 'left 32', 18, 38.2), ((x0 + x1) / 2, 4, (x0 + x1) / 2, y0, 'top 8', (x0 + x1) / 2 + 2, 10.3),
                                         ((x0 + x1) / 2, y1, (x0 + x1) / 2, 74, 'bottom 20', (x0 + x1) / 2 + 2, 67.3)]:
        s.arrow(xa + (0.4 if xa < xb else 0), ya + (0.4 if ya < yb else 0), xb - (0.4 if xa < xb else 0), yb - (0.4 if ya < yb else 0), PINK, 0.4, 1.3, both=True)
        if t: mono(s, lx, ly, t, PINK, 2.7, 'c' if 'left' in t else 'l')

@T('Dual axis', 'secondary axis · twin y', 'Two y-scales on one plot; easy to mislead, so label both.', 'ax2 = ax.twinx()')
def _(s):
    p = P(s, x0=18, x1=102, xd=(0, 12), yd=(0, 60))
    for v in (0, 20, 40, 60): s.line(p.x0, p.y(v), p.x1, p.y(v), '#E6E8EC', 0.3); mono(s, p.x0 - 1.6, p.y(v) + 1, str(v), A, 2.9, 'r')
    for k, v in enumerate((0, 10, 20, 30)): mono(s, p.x1 + 1.6, p.y(k * 20) + 1, f'{v}%', AMB, 2.9, 'l')
    r = rng(151)
    for i in range(12):
        v = 20 + i * 2.6 + r.uniform(-4, 4); box(s, p.x(i + 0.18), p.y(v), p.x(0.64) - p.x(0), p.y(0) - p.y(v), A2, r=0.3)
    m = [12, 13, 15, 14, 17, 19, 18, 21, 24, 23, 26, 28]
    path(s, [(p.x(i + 0.5), p.y(v * 2)) for i, v in enumerate(m)], AMB, 1.0)
    for i, v in enumerate(m): dot(s, p.x(i + 0.5), p.y(v * 2), 0.8, AMB, 'w', 0.3)
    s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.45)
    rtext(s, 6, 35, 'orders (K)', 3.0, A, 'Inter-SemiBold'); rtext(s, 116, 35, 'margin', 3.0, AMB, 'Inter-SemiBold', angle=-90)

@T('Log scale', 'logarithmic axis', 'Equal steps multiply by 10; growth rates become straight lines.', 'scale: {type: "log"}')
def _(s):
    xs = np.arange(12); ys = 2 * 1.9 ** xs
    for k, (log, t, x0) in enumerate([(False, 'linear', 14), (True, 'log', 72)]):
        p = P(s, x0=x0, x1=x0 + 40, y0=12, y1=62, xd=(0, 11), yd=(1, 10000) if log else (0, 3000), ylog=log)
        yt = [1, 10, 100, 1000, 10000] if log else [0, 1000, 2000, 3000]
        p.grid(yt, fmt=lambda v: f'{v // 1000}K' if v >= 1000 else str(v), size=2.7)
        p.line(xs, np.minimum(ys, 3000 if not log else 1e9), A if log else '#6B7280', 0.9)
        lbl(s, x0 + 20, 6, t, A if log else 'k', 3.4, 'c')

@T('Baseline at zero', 'zero baseline', 'Bars must start at zero; a cut axis exaggerates the gaps.', 'scale: {zero: true}')
def _(s):
    vals = [94, 96, 98]
    for k, (lo, ok, x0) in enumerate([(90, False, 12), (0, True, 70)]):
        p = P(s, x0=x0, x1=x0 + 40, y0=14, y1=62, xd=(0, 3), yd=(lo, 100))
        p.grid([lo, (lo + 100) // 2, 100], size=2.7)
        for i, v in enumerate(vals):
            box(s, p.x(i + 0.2), p.y(v), p.x(0.6) - p.x(0), p.y(lo) - p.y(v), A if ok else DN, r=0.3, alpha=0.85)
        cx = x0 + 20
        s.circ(cx - 9, 6.5, 2.4, UP if ok else DN, None)
        if ok: s.check(cx - 9, 6.6, 1.2, 'w', 0.6)
        else: s.xm(cx - 9, 6.5, 1.0, 'w', 0.6)
        lbl(s, cx - 5.5, 7.6, 'from 0' if ok else 'from 90', 'x', 3.2, 'l')

@T('Small multiples', 'facets · trellis', 'The same chart repeated per group on shared axes.', 'facet: {field: "region"}')
def _(s):
    names = ['North', 'South', 'East', 'West', 'Central', 'Online']
    for i, nm in enumerate(names):
        r_, c_ = divmod(i, 3); x0 = 8 + c_ * 36; y0 = 6 + r_ * 35
        p = P(s, x0=x0, x1=x0 + 32, y0=y0 + 6, y1=y0 + 29, xd=(0, 15), yd=(0, 100))
        s.rect(x0, y0 + 6, 32, 23, '#FFFFFF', None, r=0)
        for v in (50,): s.line(p.x0, p.y(v), p.x1, p.y(v), '#E6E8EC', 0.3)
        w = np.clip(np.array(walk(160 + i, 16, 40, 5, 1.5 if i != 3 else -1.2)), 5, 95)
        p.area(range(16), w, c=A, alpha=0.15); p.line(range(16), w, A if i != 3 else DN, 0.7)
        s.line(p.x0, p.y1, p.x1, p.y1, '#9AA3AF', 0.35)
        lbl(s, x0, y0 + 4, nm, 'k', 3.0, 'l')

@T('Aspect ratio', 'banking to 45°', 'Width vs height changes how steep the slopes look.', 'use: bank slopes near 45°')
def _(s):
    w = np.array(walk(171, 16, 40, 4, 2.0))
    for (x0, y0, W, H, t) in [(6, 10, 64, 18, 'wide: flat'), (78, 10, 18, 56, 'tall: steep'), (6, 40, 40, 26, '≈45°: just right')]:
        s.rect(x0, y0, W, H, 'w', '#D5D9E0', r=0.5, lw=0.35)
        p = P(s, x0=x0 + 2, x1=x0 + W - 2, y0=y0 + 2, y1=y0 + H - 2, xd=(0, 15), yd=(w.min(), w.max()))
        p.line(range(16), w, A if '45' in t else '#6B7280', 0.7)
        lbl(s, x0, y0 - 1.8, t, A if '45' in t else 'k', 2.9, 'l', 'Inter-SemiBold')

# =====================================================================
section('Encoding & Interaction', 'How data maps to visual channels, and how users explore it.')

@T('Position & length', 'primary encoding', 'The most accurate channels: place on a shared axis, bar length.', 'use: the key comparison')
def _(s):
    rows = [('position', 'pos'), ('length', 'len'), ('angle', 'ang'), ('area', 'area'), ('color', 'col')]
    for i, (t, k) in enumerate(rows):
        y = 9 + i * 13; vals = [0.35, 0.6, 0.85]
        lbl(s, 30, y + 1.2, t, A if i < 2 else 'k', 3.3, 'r', 'Inter-SemiBold' if i < 2 else 'Inter-Medium')
        for j, v in enumerate(vals):
            x = 40 + j * 22
            if k == 'pos': s.line(x - 7, y + 4, x + 7, y + 4, '#C9CED6', 0.3); dot(s, x - 7 + v * 14, y + 4 - v * 7, 1.2, A)
            elif k == 'len': box(s, x - 7, y - 1, v * 15, 3.6, A)
            elif k == 'ang': wedge(s, x, y + 1, 0, 4.4, 0, v * 180, A2, None); s.circ(x, y + 1, 4.4, None, '#C9CED6', 0.3)
            elif k == 'area': s.circ(x, y + 1, math.sqrt(v) * 4.4, A3, None)
            else: s.rect(x - 5, y - 2, 10, 6, seq(v * 0.9), None, r=0.8)
    s.arrow(112, 64, 112, 7, A, 0.5, 1.6); rtext(s, 109.5, 36, 'more accurate', 2.9, A, 'Inter-SemiBold')

@T('Sequential scale', 'single-hue ramp', 'Light to dark for ordered values from low to high.', 'd3.scaleSequential()')
def _(s):
    for k in range(50): s.rect(10 + k * 2, 10, 2.1, 7, seq(k / 49), None, r=0)
    for v, t in [(0, '0'), (0.5, '50'), (1, '100')]: mono(s, 10 + v * 100, 22, t, 'd', 2.9)
    r = rng(181)
    for i in range(4):
        for j in range(16):
            v = min(1, max(0, (j / 15) * 0.7 + r.uniform(-0.15, 0.25) + i * 0.05))
            s.rect(10 + j * 6.3, 30 + i * 9.5, 5.6, 8.6, seq(v), None, r=0.6)
    lbl(s, 10, 72.5, 'low', 'd', 3.0, 'l', 'Inter-Medium'); lbl(s, 110, 72.5, 'high', A, 3.0, 'r', 'Inter-SemiBold')

@T('Diverging scale', 'two-hue ramp', 'Two hues run out from a meaningful midpoint like 0.', 'd3.scaleDiverging()')
def _(s):
    for k in range(50): s.rect(10 + k * 2, 8, 2.1, 7, div(k / 24.5 - 1), None, r=0)
    for v, t in [(0, '−10%'), (0.5, '0'), (1, '+10%')]: mono(s, 10 + v * 100, 20, t, 'd', 2.9)
    s.line(60, 6.5, 60, 16.5, 'x', 0.5)
    r = rng(191); vals = [r.uniform(-1, 1) for _ in range(14)]; vals.sort()
    for i, v in enumerate(vals):
        x = 12 + i * 7; h = v * 22
        box(s, x, 47 - max(h, 0), 5.6, abs(h), div(v * 1.1), r=0.3)
    s.line(10, 47, 110, 47, '#6B7280', 0.4)

@T('Categorical scale', 'qualitative palette', 'Distinct hues for unordered groups; keep to about eight.', 'd3.schemeTableau10')
def _(s):
    pal = [A, TEAL, AMB, PINK, VIO, '#0EA5E9', '#84CC16', GRY]
    names = ['iOS', 'Android', 'Web', 'Mac', 'Win', 'Linux', 'TV', 'Other']
    for i, (cc, t) in enumerate(zip(pal, names)):
        x = 8 + (i % 4) * 27; y = 7 + (i // 4) * 8
        s.rect(x, y, 4, 4, cc, None, r=0.8); lbl(s, x + 5.5, y + 3.3, t, 'k', 3.0, 'l', 'Inter-Medium')
    p = P(s, x0=8, x1=112, y0=26, y1=68, xd=(0, 15), yd=(0, 100))
    for i, cc in enumerate(pal[:5]):
        w = np.clip(np.array(walk(200 + i, 16, 20 + i * 14, 4, 0.5)), 4, 96); p.line(range(16), w, cc, 0.8)
    s.line(8, 68, 112, 68, '#9AA3AF', 0.4)

@T('Opacity', 'alpha · transparency', 'Translucent marks reveal overlap in dense plots.', 'plt.scatter(x, y, alpha=0.2)')
def _(s):
    r = nrng(211); x = r.normal(0, 1, 700); y = x * 0.6 + r.normal(0, 0.7, 700)
    for k, (al, t, x0) in enumerate([(1.0, 'opaque', 6), (0.18, 'alpha 0.2', 64)]):
        s.rect(x0, 10, 50, 56, 'w', None, r=1)
        for a, b in zip(x, y):
            if abs(a) < 2.6 and abs(b) < 2.6: s.circ(x0 + 25 + a * 9, 38 - b * 10, 1.0, A, None, alpha=al)
        lbl(s, x0, 7, t, 'k' if k == 0 else A, 3.2, 'l')

@T('Size encoding', 'area encoding', 'Mark area maps to value; scale by area, not by radius.', 'd3.scaleSqrt()')
def _(s):
    vals = [1, 4, 9]
    for row, (t, f, ok) in enumerate([('by area', lambda v: math.sqrt(v) * 3.9, True), ('by radius', lambda v: v * 1.3, False)]):
        y = 18 + row * 34
        lbl(s, 8, y + 1, t, 'x', 3.4, 'l'); s.circ(10.5, y + 7, 2.2, UP if ok else DN, None)
        if ok: s.check(10.5, y + 7.1, 1.1, 'w', 0.55)
        else: s.xm(10.5, y + 7, 0.9, 'w', 0.55)
        for k, v in enumerate(vals):
            cx = 44 + k * 26; rr = f(v); s.circ(cx, y, rr, A if ok else DN, None, alpha=0.8 if ok else 0.6)
            mono(s, cx, y + 15.5, f'value {v}', 'd', 2.7)

@T('Shape encoding', 'glyph · symbol', 'Marker shapes split groups when color alone is not enough.', 'shape: {field: "type"}')
def _(s):
    r = nrng(221); p = P(s, y0=14, xd=(0, 100), yd=(0, 100))
    p.grid([0, 50, 100]); p.vgrid([50])
    kinds = [('o', A, 'Free', 30, 40), ('^', TEAL, 'Pro', 55, 62), ('s', AMB, 'Team', 75, 35)]
    for k, cc, t, mx, my in kinds:
        for a, b in zip(r.normal(mx, 11, 12), r.normal(my, 12, 12)):
            if 3 < a < 97 and 3 < b < 97: marker(s, p.x(a), p.y(b), k, 1.3, cc)
    for i, (k, cc, t, _, _) in enumerate(kinds):
        marker(s, 22 + i * 22, 6, k, 1.3, cc); lbl(s, 25 + i * 22, 7.2, t, 'k', 3.0, 'l', 'Inter-Medium')

@T('Tooltip', 'hover card', 'Exact values on hover, so the chart itself can stay clean.', '<Tooltip />')
def _(s):
    p, w = base_line(s, 231, P(s, xd=(0, 19), yd=(0, 100)), A, area=True)
    p.grid([0, 50, 100])
    i = 12; x, y = p.x(i), p.y(w[i])
    s.line(x, p.y0, x, p.y1, '#9AA3AF', 0.35, dash=0.7); dot(s, x, y, 1.6, A, 'w', 0.6)
    callout(s, x - 36, y - 24 if y > 30 else y + 6, 30, 12, [('Mar 14, 2026', 'MonoR', '#C7CBD3'), (f'Revenue  ${w[i] * 1.3:.1f}K', 'Inter-SemiBold', 'w')], size=3.0)
    s.cursor(x + 1.2, y + 1.2, 0.6)

@T('Crosshair', 'guide lines · spike lines', 'Lines follow the pointer so x and y read off both axes.', "axisPointer: {type: 'cross'}")
def _(s):
    r = nrng(241); p = P(s, xd=(0, 100), yd=(0, 100))
    p.grid([0, 50, 100], xt=[0, 50, 100])
    for a, b in zip(r.uniform(4, 96, 40), r.uniform(4, 96, 40)): dot(s, p.x(a), p.y(b), 0.9, A2, None)
    x, y = p.x(64), p.y(58)
    s.line(x, p.y0, x, p.y1, A, 0.4, dash=0.8); s.line(p.x0, y, p.x1, y, A, 0.4, dash=0.8)
    s.rect(p.x0 - 11, y - 2.4, 10, 4.8, A, None, r=0.8); mono(s, p.x0 - 6, y + 1, '58.0', 'w', 2.7)
    s.rect(x - 5, p.y1 + 0.8, 10, 4.8, A, None, r=0.8); mono(s, x, p.y1 + 4.2, '64.0', 'w', 2.7)
    s.circ(x, y, 1.8, None, A, 0.5)

@T('Brush & zoom', 'range select', 'Drag across a range to select it and zoom the view.', '<Brush dataKey="date" />')
def _(s):
    w = np.clip(np.array(walk(251, 60, 40, 4, 0.5)), 4, 96)
    p = P(s, y0=6, y1=44, xd=(30, 44), yd=(0, 100))
    p.grid([0, 50, 100]); p.area(range(30, 45), w[30:45], c=A, alpha=0.15); p.line(range(30, 45), w[30:45], A, 0.9)
    q = P(s, y0=55, y1=70, xd=(0, 59), yd=(0, 100))
    s.rect(q.x0, q.y0, q.x1 - q.x0, q.y1 - q.y0, 'w', '#D5D9E0', r=0.5, lw=0.3)
    q.line(range(60), w, '#9AA3AF', 0.5)
    s.rect(q.x(30), q.y0, q.x(44) - q.x(30), q.y1 - q.y0, A, None, r=0, alpha=0.18)
    for xx in (q.x(30), q.x(44)):
        s.line(xx, q.y0, xx, q.y1, A, 0.6); s.rect(xx - 0.9, q.y0 + 4.5, 1.8, 6, 'w', A, r=0.5, lw=0.4)
    s.pline([(q.x(30), q.y0), (p.x0, 46)], A, 0.3, dash=0.6); s.pline([(q.x(44), q.y0), (p.x1, 46)], A, 0.3, dash=0.6)

@T('Hover highlight', 'focus + dim', 'The hovered series stays bold while the rest fade back.', "emphasis: {focus: 'series'}")
def _(s):
    p = P(s, x1=102, xd=(0, 19), yd=(0, 100)); p.grid([0, 50, 100])
    for i in range(7):
        w = np.clip(np.array(walk(260 + i, 20, 20 + i * 9, 4, 0.6)), 4, 96)
        hl = i == 3; pts = p.line(range(20), w, A if hl else '#CDD1D8', 1.2 if hl else 0.6)
        if hl: hx, hy = pts[13]; lbl(s, 103.5, p.y(w[-1]) + 1, 'EU', A, 3.0, 'l')
    s.cursor(hx - 0.4, hy - 0.4, 0.6)

@T('Legend toggle', 'interactive legend', 'Click legend items to show or hide their series.', 'use: many overlapping series')
def _(s):
    items = [('Search', A, True), ('Social', TEAL, False), ('Email', AMB, True), ('Ads', PINK, False)]
    for i, (t, cc, on) in enumerate(items):
        x = 8 + i * 27
        s.rect(x, 3, 24, 7, 'w' if on else '#F1F2F5', cc if on else '#D5D9E0', r=3.5, lw=0.5)
        s.circ(x + 4, 6.5, 1.3, cc if on else '#D5D9E0', None)
        lbl(s, x + 7, 7.6, t, 'k' if on else 'd', 3.0, 'l', 'Inter-Medium')
        if not on: s.line(x + 6.6, 6.5, x + 7.4 + s.tw(t, 3.0, 'Inter-Medium'), 6.5, 'd', 0.35)
    s.cursor(39, 8, 0.6)
    p = P(s, y0=16, xd=(0, 19), yd=(0, 100)); p.grid([0, 50, 100])
    for i, (t, cc, on) in enumerate(items):
        if on: p.line(range(20), np.clip(np.array(walk(270 + i, 20, 35 + i * 8, 5, 0.8)), 4, 96), cc, 0.9)

@T('Drill-down', 'drill-through', 'Click a mark to open the detail beneath it.', 'use: region → city → store')
def _(s):
    vals = [('NA', 46), ('EU', 32), ('APAC', 22)]
    for i, (t, v) in enumerate(vals):
        y = 12 + i * 12; box(s, 18, y, v * 0.6, 7, A if i == 1 else A3, r=0.6)
        lbl(s, 16, y + 4.7, t, 'k', 3.0, 'r', 'Inter-Medium')
    s.cursor(18 + 32 * 0.6 - 3, 26 + 1, 0.6)
    s.arrow(52, 30, 62, 30, A, 0.6, 1.6)
    lbl(s, 66, 8, 'EU', A, 3.4, 'l'); mono(s, 74, 8, '› by country', 'd', 2.9, 'l')
    sub = [('DE', 11), ('UK', 9), ('FR', 7), ('ES', 3), ('IT', 2)]
    for i, (t, v) in enumerate(sub):
        y = 13 + i * 9; box(s, 75, y, v * 3.1, 5.6, A2, r=0.5); lbl(s, 73, y + 3.9, t, 'k', 2.9, 'r', 'Inter-Medium')
        mono(s, 75 + v * 3.1 + 1.2, y + 3.9, f'{v}', 'd', 2.7, 'l')
    mono(s, 18, 56, 'All regions', 'd', 2.9, 'l'); mono(s, 66, 64, 'All › EU', A, 2.9, 'l')

@T('Linked views', 'coordinated views', 'Several charts share one selection, so one drives the rest.', 'use: dashboards, EDA')
def _(s):
    r = nrng(281); x = r.uniform(0, 1, 50); y = x * 0.7 + r.normal(0, 0.15, 50); g = (r.uniform(0, 1, 50) * 4).astype(int)
    sel = (x > 0.55) & (y > 0.45)
    s.rect(6, 8, 50, 58, 'w', None, r=1); s.rect(64, 8, 50, 58, 'w', None, r=1)
    for a, b, k in zip(x, y, sel): dot(s, 9 + a * 44, 62 - min(max(b, 0), 1) * 50, 1.0, A if k else '#CDD1D8', None)
    s.rect(9 + 0.55 * 44, 12, 44 * 0.45, 62 - 0.45 * 50 - 12, None, A, r=0.5, lw=0.45, dash=0.8)
    for j in range(4):
        tot = (g == j).sum(); hs = ((g == j) & sel).sum()
        box(s, 70 + j * 11, 62 - tot * 2.6, 8, tot * 2.6, '#E3E6EB'); box(s, 70 + j * 11, 62 - hs * 2.6, 8, hs * 2.6, A)
    s.arrow(57, 37, 63, 37, A, 0.6, 1.5)
    lbl(s, 6, 5, 'select here', 'k', 2.9, 'l', 'Inter-Medium'); lbl(s, 64, 5, '…updates here', A, 2.9, 'l', 'Inter-Medium')

@T('Cross-filter', 'crossfilter', 'A selection in one chart filters the data in all the others.', 'filter: {param: "brush"}')
def _(s):
    r = nrng(291); N = 600
    a = r.normal(12, 4, N); b = a * 0.8 + r.normal(0, 3, N); c = r.normal(50, 15, N) - a
    sel = (a > 13) & (a < 18)
    for k, (d, lo, hi, t) in enumerate([(a, 0, 24, 'hour'), (b, -4, 24, 'delay'), (c, 0, 80, 'distance')]):
        y0 = 4 + k * 24; nb = 24
        h1, e = np.histogram(d, bins=nb, range=(lo, hi)); h2, _ = np.histogram(d[sel], bins=nb, range=(lo, hi))
        mx = h1.max()
        for i in range(nb):
            x = 24 + i * 3.75; box(s, x, y0 + 18 - h1[i] / mx * 16, 3.2, h1[i] / mx * 16, '#E3E6EB')
            box(s, x, y0 + 18 - h2[i] / mx * 16, 3.2, h2[i] / mx * 16, A)
        lbl(s, 21, y0 + 12, t, 'k', 3.0, 'r', 'Inter-Medium'); s.line(24, y0 + 18, 114, y0 + 18, '#9AA3AF', 0.3)
        if k == 0:
            s.rect(24 + 13 / 24 * 90, y0, 5 / 24 * 90, 18.5, A, None, r=0, alpha=0.1)
            s.rect(24 + 13 / 24 * 90, y0, 5 / 24 * 90, 18.5, None, A, r=0, lw=0.4)

@T('Animated transition', 'tweening · morph', 'Marks animate between states so the change can be followed.', '.transition().duration(500)')
def _(s):
    a = [30, 52, 41, 66, 24]; b = [58, 34, 70, 45, 50]
    p = P(s, xd=(0, 5), yd=(0, 80)); p.grid([0, 40, 80])
    for i in range(5):
        x = p.x(i + 0.2); w = p.x(0.6) - p.x(0)
        for t in (0.33, 0.66):
            v = a[i] + (b[i] - a[i]) * t; s.line(x, p.y(v), x + w, p.y(v), A3, 0.4, dash=0.6)
        box(s, x, p.y(b[i]), w, p.y(0) - p.y(b[i]), A, alpha=0.9)
        box(s, x, p.y(a[i]), w, p.y(0) - p.y(a[i]), None, '#6B7280' if b[i] < a[i] else 'w', lw=0.45)
        s.arrow(x + w / 2, p.y(a[i]) + (1.2 if b[i] > a[i] else -1.2), x + w / 2, p.y(b[i]) + (2 if b[i] > a[i] else -2), 'w' if b[i] > a[i] else A, 0.5, 1.4)
    lbl(s, 20, 3.5, '2025 outline', 'd', 2.9, 'l', 'Inter-Medium'); lbl(s, 60, 3.5, '→ 2026, 500ms ease', A, 2.9, 'l', 'Inter-SemiBold')
