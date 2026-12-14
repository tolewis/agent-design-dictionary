from ckit import *

# =====================================================================
section('Comparison', 'Compare values across categories: bars, dots, and their kin.')

@T('Bar chart', 'horizontal bar', 'Bars along a category axis; best for ranked items or long labels.', "indexAxis: 'y'")
def _(s):
    cats = ['Search', 'Direct', 'Social', 'Email', 'Referral', 'Ads']
    vals = [42, 31, 24, 17, 11, 7]
    p = P(s, 34, 6, 108, 68, yd=(0, 1), xd=(0, 48))
    for v in (0, 10, 20, 30, 40): s.line(p.x(v), 6, p.x(v), 68, '#E6E8EC', 0.3)
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = 7 + i * 10.2
        box(s, p.x(0), y, p.x(v) - p.x(0), 6.8, A if i == 0 else A2)
        lbl(s, 32, y + 4.6, c, 'k', 3.3, 'r', 'Inter-Medium')
        mono(s, p.x(v) + 1.4, y + 4.5, f'{v}%', 'k', 2.9, 'l')
    s.line(p.x(0), 6, p.x(0), 69, '#9AA3AF', 0.45)

@T('Column chart', 'vertical bar', 'Vertical bars for a few categories or time buckets.', 'mark: "bar"')
def _(s):
    vals = [18, 24, 21, 29, 33, 38]
    p = P(s, xd=(0, 6), yd=(0, 40))
    p.grid([0, 10, 20, 30, 40])
    for i, v in enumerate(vals):
        box(s, p.x(i + 0.18), p.y(v), p.x(0.64) - p.x(0), p.y(0) - p.y(v), A if i == 5 else A2, r=0.6)
        mono(s, p.x(i + 0.5), 68.4, MON3[i], 'd', 2.9)

@T('Grouped bar', 'clustered bar', 'Side-by-side bars compare series within each category.', 'xOffset: {field: "s"}')
def _(s):
    r = rng(3); cols = [A, TEAL, AMB]
    p = P(s, y0=11, xd=(0, 4), yd=(0, 60))
    p.grid([0, 20, 40, 60], xt=[0.5, 1.5, 2.5, 3.5], xfmt=lambda v: f'Q{int(v + 0.5)}')
    for q in range(4):
        for k in range(3):
            v = 18 + q * 6 + k * 7 + r.uniform(-6, 6)
            x = p.x(q + 0.14 + k * 0.24)
            box(s, x, p.y(v), p.x(0.22) - p.x(0), p.y(0) - p.y(v), cols[k], r=0.4)
    for k, t in enumerate(['2024', '2025', '2026']):
        box(s, 20 + k * 17, 3, 3, 3, cols[k], r=0.5); lbl(s, 24.5 + k * 17, 5.6, t, 'k', 2.9, 'l', 'Inter-Medium')

@T('Stacked bar', 'stacked column', 'Segments stack so each bar shows a total and its parts.', '<Bar stackId="a" />')
def _(s):
    r = rng(5); cols = [A, A2, A3]
    p = P(s, y0=14, xd=(0, 5), yd=(0, 90))
    p.grid([0, 30, 60, 90], xt=[0.5, 1.5, 2.5, 3.5, 4.5], xfmt=lambda v: ['NA', 'EU', 'APAC', 'LATAM', 'MEA'][int(v)])
    for i in range(5):
        b = 0
        for k in range(3):
            v = [34, 22, 14][k] * (1.2 - i * 0.17) + r.uniform(-4, 4)
            box(s, p.x(i + 0.2), p.y(b + v), p.x(0.6) - p.x(0), p.y(b) - p.y(b + v), cols[k], 'w', 0.3)
            b += v
        mono(s, p.x(i + 0.5), p.y(b) - 1.5, f'{b:.0f}', 'k', 2.8)
    for k, t in enumerate(['Plan A', 'Plan B', 'Plan C']):
        box(s, 20 + k * 19, 3, 3, 3, cols[k], r=0.5); lbl(s, 24.5 + k * 19, 5.6, t, 'k', 2.9, 'l', 'Inter-Medium')

@T('100% stacked bar', 'normalized stack', 'Every bar fills 100%, so shares compare instead of totals.', 'stack: "normalize"')
def _(s):
    r = rng(8); cols = [A, TEAL, AMB, '#D5D9E0']
    rows = ['2022', '2023', '2024', '2025', '2026']
    x0, x1 = 22, 112
    for i, t in enumerate(rows):
        y = 7 + i * 11.6
        raw = [30 + i * 7, 25 - i * 2, 22 - i * 2, 23 - i * 3]
        raw = [v + r.uniform(-2, 2) for v in raw]; tot = sum(raw); x = x0
        for k, v in enumerate(raw):
            w = v / tot * (x1 - x0); box(s, x, y, w, 7.6, cols[k], 'w', 0.35)
            if k == 0: mono(s, x + w / 2, y + 4.9, f'{v / tot * 100:.0f}%', 'w', 2.8)
            x += w
        mono(s, 19.5, y + 4.9, t, 'd', 2.9, 'r')
    for v in (0, 50, 100): mono(s, x0 + (x1 - x0) * v / 100, 70.5, f'{v}%', 'd', 2.8)
    s.line(x0 + (x1 - x0) / 2, 5.5, x0 + (x1 - x0) / 2, 66, '#9AA3AF', 0.3, dash=0.8)

@T('Diverging bar', 'butterfly · Likert chart', 'Bars run left or right of a midpoint: gain vs loss, agree vs not.', 'use: Likert scales, gain vs loss')
def _(s):
    qs = ['Easy to use', 'Fast', 'Reliable', 'Good value', 'Support']
    data = [(4, 8, 40, 30), (6, 12, 38, 22), (8, 15, 33, 18), (12, 22, 30, 12), (18, 24, 22, 8)]
    mid = 66; k = 0.58
    cols = ['#E5484D', '#F4A3A5', A2, A]
    for i, (sd, d, a, sa) in enumerate(data):
        y = 8 + i * 11.2
        box(s, mid - d * k, y, d * k, 7, cols[1], 'w', 0.3); box(s, mid - (d + sd) * k, y, sd * k, 7, cols[0], 'w', 0.3)
        box(s, mid, y, a * k, 7, cols[2], 'w', 0.3); box(s, mid + a * k, y, sa * k, 7, cols[3], 'w', 0.3)
        lbl(s, mid - (d + sd) * k - 1.5, y + 4.6, qs[i], 'k', 3.0, 'r', 'Inter-Medium')
    s.line(mid, 5, mid, 65, 'x', 0.5)
    for j, (t, cc) in enumerate([('Disagree', cols[0]), ('Agree', cols[3])]):
        box(s, 40 + j * 34, 69.5, 3, 3, cc, r=0.5); lbl(s, 44.5 + j * 34, 72.1, t, 'k', 2.9, 'l', 'Inter-Medium')

@T('Lollipop chart', 'stem plot', 'A thin stem and dot; a lighter bar for many categories.', 'plt.stem(x, y)')
def _(s):
    r = rng(11)
    vals = sorted([r.uniform(12, 92) for _ in range(12)], reverse=True)
    p = P(s, xd=(0, 12), yd=(0, 100))
    p.grid([0, 25, 50, 75, 100])
    for i, v in enumerate(vals):
        x = p.x(i + 0.5); s.line(x, p.y(0), x, p.y(v), A2, 0.55)
        dot(s, x, p.y(v), 1.5, A, 'w', 0.4)
        mono(s, x, 68.4, chr(65 + i), 'd', 2.8)

@T('Dot plot', 'Cleveland dot plot', 'Dots on a shared scale; compares values without heavy bar ink.', 'mark: "point"')
def _(s):
    rows = [('Norway', 83.2), ('Japan', 84.5), ('Canada', 82.3), ('UK', 81.0), ('USA', 77.5), ('Brazil', 75.8)]
    rows.sort(key=lambda t: -t[1])
    x0, x1 = 30, 110; lo, hi = 74, 86
    for v in (74, 78, 82, 86):
        X = x0 + (v - lo) / (hi - lo) * (x1 - x0); s.line(X, 5, X, 63, '#E6E8EC', 0.3); mono(s, X, 68, str(v), 'd', 2.9)
    for i, (t, v) in enumerate(rows):
        y = 9 + i * 10.2; s.line(x0, y, x1, y, '#D5D9E0', 0.3, dash=0.6)
        X = x0 + (v - lo) / (hi - lo) * (x1 - x0); dot(s, X, y, 1.8, A)
        lbl(s, x0 - 2, y + 1.1, t, 'k', 3.2, 'r', 'Inter-Medium')
    mono(s, 70, 73.5, 'life expectancy, years', 'd', 2.8)

@T('Bullet chart', 'bullet graph', 'A bar against a target tick over qualitative range bands.', 'use: KPI vs target, compact')
def _(s):
    rows = [('Revenue', '$M', 0.72, 0.8), ('Profit', '%', 0.56, 0.5), ('NPS', 'pts', 0.83, 0.75), ('Orders', 'K', 0.41, 0.6)]
    x0, x1 = 33, 112
    for i, (t, u, v, tg) in enumerate(rows):
        y = 6 + i * 16
        for k, (f, cc) in enumerate([(1, '#E3E6EB'), (0.8, '#D2D6DD'), (0.5, '#BEC3CC')]):
            box(s, x0, y, (x1 - x0) * f, 10, cc)
        box(s, x0, y + 3.4, (x1 - x0) * v, 3.2, A)
        s.line(x0 + (x1 - x0) * tg, y + 1.2, x0 + (x1 - x0) * tg, y + 8.8, 'x', 1.0)
        lbl(s, x0 - 2, y + 5.5, t, 'x', 3.4, 'r'); mono(s, x0 - 2, y + 9.2, u, 'd', 2.6, 'r')

@T('Dumbbell chart', 'DNA chart · range plot', 'Two dots joined by a line show the gap between two values.', 'use: before vs after, gaps')
def _(s):
    rows = [('Design', 42, 71), ('Eng', 55, 78), ('Sales', 48, 52), ('Ops', 61, 66), ('Support', 39, 63), ('Legal', 58, 49)]
    x0, x1 = 30, 110; lo, hi = 30, 90
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for v in (30, 50, 70, 90): s.line(X(v), 10, X(v), 69, '#E6E8EC', 0.3); mono(s, X(v), 73, str(v), 'd', 2.8)
    for i, (t, a, b) in enumerate(rows):
        y = 14 + i * 9.6
        s.line(X(a), y, X(b), y, '#C9CED6', 1.1)
        dot(s, X(a), y, 1.6, GRY); dot(s, X(b), y, 1.6, A if b > a else DN)
        lbl(s, x0 - 2, y + 1.1, t, 'k', 3.2, 'r', 'Inter-Medium')
    dot(s, 36, 4.5, 1.3, GRY); lbl(s, 38.5, 5.6, '2024', 'k', 2.9, 'l', 'Inter-Medium')
    dot(s, 54, 4.5, 1.3, A); lbl(s, 56.5, 5.6, '2026', 'k', 2.9, 'l', 'Inter-Medium')

@T('Radar chart', 'spider · star chart', 'Values on radial axes compare a few items across many traits.', '<RadarChart>')
def _(s):
    cx, cy, R = 60, 39, 29
    axes = ['Speed', 'Power', 'Range', 'Comfort', 'Price', 'Safety']
    n = len(axes)
    for k in (0.25, 0.5, 0.75, 1):
        poly(s, [(cx + R * k * math.sin(2 * math.pi * i / n), cy - R * k * math.cos(2 * math.pi * i / n)) for i in range(n)], None, '#D5D9E0', 0.3)
    for i, t in enumerate(axes):
        a = 2 * math.pi * i / n; ex, ey = cx + R * math.sin(a), cy - R * math.cos(a)
        s.line(cx, cy, ex, ey, '#D5D9E0', 0.3)
        lx, ly = cx + (R + 4) * math.sin(a), cy - (R + 4) * math.cos(a) + 1.1
        lbl(s, lx, ly, t, 'k', 3.0, 'c' if abs(math.sin(a)) < 0.2 else ('l' if math.sin(a) > 0 else 'r'), 'Inter-Medium')
    for vals, cc in [([0.9, 0.55, 0.7, 0.45, 0.35, 0.8], A), ([0.5, 0.8, 0.45, 0.85, 0.75, 0.6], TEAL)]:
        pts = [(cx + R * v * math.sin(2 * math.pi * i / n), cy - R * v * math.cos(2 * math.pi * i / n)) for i, v in enumerate(vals)]
        poly(s, pts, cc, None, alpha=0.18); path(s, pts + [pts[0]], cc, 0.7)
        for x, y in pts: dot(s, x, y, 0.8, cc, None)

def _person(s, x, y, h, c):
    s.circ(x, y + h * 0.15, h * 0.15, fill=c, stroke=None)
    s.rect(x - h * 0.25, y + h * 0.37, h * 0.5, h * 0.63, c, None, r=h * 0.22)

@T('Pictogram', 'isotype · pictorial bar', 'Repeated icons stand for counts; friendly but less precise.', "type: 'pictorialBar'")
def _(s):
    rows = [('Walk', 7.5), ('Bike', 4), ('Transit', 9), ('Car', 5.5)]
    for i, (t, v) in enumerate(rows):
        y = 8 + i * 15
        lbl(s, 28, y + 6.5, t, 'k', 3.3, 'r', 'Inter-Medium')
        for k in range(10):
            x = 34 + k * 7.6
            if k + 1 <= v: _person(s, x, y, 9, A)
            elif k < v:
                _person(s, x, y, 9, A4)
                s.clip(x - 3, y - 1, 3, 11, 0); _person(s, x, y, 9, A); s.unclip()
            else: _person(s, x, y, 9, A4)
    mono(s, 70, 74, 'each figure = 1,000 commuters', 'd', 2.8)

# =====================================================================
section('Trend & Time', 'Change over time, ranks, uncertainty, schedules, and markets.')

@T('Line chart', 'time series', 'Points joined in order to show change over time.', '<LineChart data={rows}>')
def _(s):
    a = walk(21, 24, 40, 3.2, 1.1); b = walk(22, 24, 38, 2.5, 0.35)
    p = P(s, x1=104, xd=(0, 23), yd=(20, 80))
    p.grid([20, 40, 60, 80], xt=[0, 6, 12, 18, 23], xfmt=lambda v: ['Jan 25', 'Jul', 'Jan 26', 'Jul', 'Dec'][[0, 6, 12, 18, 23].index(v)])
    p.line(range(24), b, GRY, 0.8); p.line(range(24), a, A, 1.0)
    dot(s, p.x(23), p.y(a[-1]), 1.1, A); dot(s, p.x(23), p.y(b[-1]), 1.0, GRY)
    lbl(s, 105.5, p.y(a[-1]) + 1.1, 'Pro', A, 3.0, 'l'); lbl(s, 105.5, p.y(b[-1]) + 1.1, 'Free', 'd', 3.0, 'l')

@T('Area chart', 'filled line', 'A line with the area below filled to stress volume.', '<Area type="monotone" />')
def _(s):
    r = nrng(4); xs = np.arange(30); ys = 30 + 12 * np.sin(xs / 4.5) + xs * 0.9 + r.normal(0, 2.2, 30)
    p = P(s, xd=(0, 29), yd=(0, 80))
    p.grid([0, 20, 40, 60, 80], xt=[0, 10, 20, 29], xfmt=lambda v: f'Day {int(v) + 1}')
    p.area(xs, ys, c=A, alpha=0.18, sm=True); p.line(xs, ys, A, 0.9, sm=True)

@T('Stacked area', 'cumulative area', 'Areas stack so the top edge is the total over time.', 'plt.stackplot(x, ys)')
def _(s):
    r = nrng(7); xs = np.arange(16)
    layers = [20 + xs * 1.6 + r.normal(0, 1.5, 16), 12 + xs * 0.9 + r.normal(0, 1.2, 16), 8 + 4 * np.sin(xs / 3) + 4]
    p = P(s, xd=(0, 15), yd=(0, 100))
    p.grid([0, 25, 50, 75, 100], xt=[0, 5, 10, 15], xfmt=lambda v: f'{2011 + int(v)}')
    base = np.zeros(16); cols = [A, A2, A3]
    for L, cc in zip(layers, cols):
        top = base + L; p.area(xs, top, base, cc, 0.9); p.line(xs, top, 'w', 0.4); base = top
    b = 0; xi = 2
    for L, t, cc in zip(layers, ['Mobile', 'Desktop', 'Tablet'], ['w', 'w', A]):
        lbl(s, p.x(xi), p.y(b + L[xi] / 2) + 1.1, t, cc, 3.0, 'l'); b += L[xi]

@T('Step line', 'step chart', 'Holds each value until the next change: prices, rates, plans.', '<Line type="step" />')
def _(s):
    xs = [0, 3, 5, 6, 9, 12, 14, 18, 22, 24]; ys = [0.25, 0.5, 1.0, 2.0, 3.25, 4.5, 5.25, 5.0, 4.5, 4.5]
    p = P(s, xd=(0, 24), yd=(0, 6))
    p.grid([0, 2, 4, 6], fmt=lambda v: f'{v}%', xt=[0, 6, 12, 18, 24], xfmt=lambda v: ['Jan 25', 'Jul', 'Jan 26', 'Jul', 'Jan 27'][int(v) // 6])
    pts = []
    for i in range(len(xs) - 1):
        pts += [(p.x(xs[i]), p.y(ys[i])), (p.x(xs[i + 1]), p.y(ys[i]))]
    path(s, pts, A, 1.0)
    lbl(s, p.x(16), p.y(5.25) - 2.0, 'policy rate', A, 3.0, 'c', 'Inter-Medium')

@T('Sparkline', 'word-sized chart', 'A tiny axis-free line that shows shape inline with text.', 'use: trend beside a number')
def _(s):
    rows = [('Revenue', '$4.2M', 31, UP), ('Signups', '18.4K', 33, UP), ('Churn', '2.1%', 37, DN), ('Latency', '184ms', 35, A)]
    for i, (t, v, seed, cc) in enumerate(rows):
        y = 8 + i * 17
        lbl(s, 8, y + 5, t, 'k', 3.6, 'l', 'Inter-Medium')
        lbl(s, 44, y + 5, v, 'x', 4.4, 'l', 'Inter-Bold')
        w = walk(seed, 28, 10, 1.4, 0.18 if cc != DN else -0.15)
        lo, hi = min(w), max(w)
        pts = [(72 + k * 1.3, y + 8 - (q - lo) / (hi - lo) * 8) for k, q in enumerate(w)]
        path(s, pts, cc, 0.65); dot(s, pts[-1][0], pts[-1][1], 0.9, cc, None)
        if i < 3: s.line(8, y + 12.5, 112, y + 12.5, '#E6E8EC', 0.3)

@T('Slope chart', 'slopegraph', 'Lines join two points in time to show who rose and who fell.', 'use: two periods, many items')
def _(s):
    rows = [('Python', 31, 38), ('JS', 35, 29), ('Go', 12, 18), ('Java', 24, 14), ('Rust', 6, 12), ('C#', 18, 16)]
    xa, xb = 36, 84; Y = lambda v: 68 - v * 1.55
    s.line(xa, 6, xa, 68, '#C9CED6', 0.4); s.line(xb, 6, xb, 68, '#C9CED6', 0.4)
    lbl(s, xa, 4, '2020', 'k', 3.2); lbl(s, xb, 4, '2026', 'k', 3.2)
    for t, a, b in rows:
        cc = A if b > a else '#B0B6C0'
        s.line(xa, Y(a), xb, Y(b), cc, 0.8 if b > a else 0.6)
        dot(s, xa, Y(a), 1.1, cc); dot(s, xb, Y(b), 1.1, cc)
        lbl(s, xa - 2.5, Y(a) + 1.1, f'{t} {a}', 'k' if b > a else 'd', 2.9, 'r', 'Inter-Medium')
        lbl(s, xb + 2.5, Y(b) + 1.1, f'{b} {t}', cc if b > a else 'd', 2.9, 'l', 'Inter-SemiBold' if b > a else 'Inter-Medium')

@T('Bump chart', 'rank chart', 'Rank over time; lines cross as positions change.', 'use: league tables, rankings')
def _(s):
    ranks = {'A': [1, 1, 2, 3, 3, 4], 'B': [2, 3, 1, 1, 2, 1], 'C': [3, 2, 3, 2, 1, 2], 'D': [4, 5, 5, 4, 4, 3], 'E': [5, 4, 4, 5, 5, 5]}
    cols = {'A': '#B0B6C0', 'B': A, 'C': TEAL, 'D': AMB, 'E': '#C9CED6'}
    X = lambda i: 18 + i * 17; Y = lambda r: 6 + (r - 1) * 14
    for r in range(1, 6): mono(s, 10, Y(r) + 1, f'#{r}', 'd', 2.9)
    for i in range(6): mono(s, X(i), 73, f'W{i + 1}', 'd', 2.8)
    for k in ['E', 'A', 'D', 'C', 'B']:
        pts = smooth([X(i) for i in range(6)], [Y(v) for v in ranks[k]], 8)
        path(s, pts, cols[k], 1.6 if k == 'B' else 1.0)
        for i, v in enumerate(ranks[k]): dot(s, X(i), Y(v), 1.6 if k == 'B' else 1.2, cols[k], 'w', 0.4)

@T('Streamgraph', 'ThemeRiver', 'Stacked areas around a center line; organic, not precise.', 'stackOffset="wiggle"')
def _(s):
    r = nrng(12); xs = np.linspace(0, 1, 24)
    layers = [np.clip(6 + 9 * np.exp(-((xs - c) / w) ** 2) + r.normal(0, 0.6, 24), 1, None)
              for c, w in [(0.2, 0.25), (0.5, 0.2), (0.75, 0.3), (0.4, 0.4), (0.9, 0.2)]]
    tot = sum(layers); base = 36 - tot * 0.55
    cols = [A, A2, TEAL, A3, AMB]
    X = lambda v: 6 + v * 108
    for L, cc in zip(layers, cols):
        top = base + L * 1.1
        pts = smooth([X(v) for v in xs], list(base), 4); pts2 = smooth([X(v) for v in xs], list(top), 4)
        poly(s, pts + pts2[::-1], cc, 'w', 0.3, alpha=0.9); base = top
    for i, m in enumerate(['2019', '2021', '2023', '2025']): mono(s, X(0.08 + i * 0.28), 75, m, 'd', 2.8)

@T('Horizon chart', 'horizon graph', 'A line cut into bands and layered, to fit many series in rows.', 'use: many series, small rows')
def _(s):
    names = ['us-east', 'us-west', 'eu-west', 'ap-south']
    for i, nm in enumerate(names):
        y0 = 6 + i * 16.5; h = 13
        rr = nrng(40 + i); t = np.arange(60)
        w = 1.4 + 0.9 * np.sin(t / (5 + i) + i) + 0.6 * np.sin(t / 2.3 + i * 2) + rr.normal(0, 0.18, 60) + (t / 60) * (i - 1.5) * 0.8
        w = np.clip(w, 0, 3)
        xs = [24 + k * 1.5 for k in range(60)]
        s.rect(24, y0, 89.5, h, '#F1F2F5', None, r=0)
        for band, cc in enumerate([A3, A2, A]):
            v = np.clip(w - band, 0, 1)
            pts = [(x, y0 + h - q * h) for x, q in zip(xs, v)]
            poly(s, pts + [(xs[-1], y0 + h), (xs[0], y0 + h)], cc, None)
        lbl(s, 22, y0 + h / 2 + 1.1, nm, 'k', 2.9, 'r', 'Inter-Medium')
    mono(s, 68, 74.5, '3 bands folded into each row', 'd', 2.8)

@T('Confidence band', 'error band · ribbon', 'A shaded range around a line shows uncertainty.', 'mark: "errorband"')
def _(s):
    r = nrng(15); xs = np.arange(25); m = 40 + 15 * np.sin(xs / 5) + xs * 0.5 + r.normal(0, 1, 25)
    e = 5 + 2 * np.abs(np.sin(xs / 3))
    p = P(s, xd=(0, 24), yd=(0, 90))
    p.grid([0, 30, 60, 90], xt=[0, 8, 16, 24], xfmt=lambda v: f'{int(v)}h')
    p.area(xs, m + 2 * e, m - 2 * e, A, 0.1, True); p.area(xs, m + e, m - e, A, 0.18, True)
    p.line(xs, m, A, 0.9, sm=True)
    lbl(s, p.x(15.5), p.y(m[15] + 2 * e[15]) - 2, '95% CI', A, 3.0, 'c', 'Inter-Medium')

@T('Forecast line', 'projection', 'Actuals solid, prediction dashed, with a widening band.', 'strokeDasharray="4 4"')
def _(s):
    xs = np.arange(30); act = np.array(walk(50, 18, 30, 2.4, 1.3)); n = len(act)
    p = P(s, xd=(0, 29), yd=(0, 90))
    p.grid([0, 30, 60, 90], xt=[0, 10, 17, 29], xfmt=lambda v: {0: 'Jan', 10: 'Nov', 17: 'Today', 29: '+1y'}[int(v)])
    fx = np.arange(n - 1, 30); f = act[-1] + (fx - fx[0]) * 1.25; spread = (fx - fx[0]) * 1.15
    p.area(fx, f + spread, f - spread, A, 0.14)
    p.line(fx, f, A, 0.9, dash=1.2); p.line(np.arange(n), act, 'x', 0.9)
    s.line(p.x(n - 1), p.y0 - 1, p.x(n - 1), p.y1, '#9AA3AF', 0.35, dash=0.8)
    lbl(s, p.x(n - 1) - 1.5, p.y0 + 2.6, 'actual', 'x', 3.0, 'r', 'Inter-Medium'); lbl(s, p.x(n - 1) + 1.5, p.y0 + 2.6, 'forecast', A, 3.0, 'l', 'Inter-Medium')

@T('Index chart', 'rebased line', 'Each series rebased to 100 at a start date to compare growth.', 'use: compare growth rates')
def _(s):
    p = P(s, x1=104, xd=(0, 30), yd=(60, 180))
    p.grid([60, 100, 140, 180], xt=[0, 10, 20, 30], xfmt=lambda v: f'M{int(v)}')
    s.line(p.x0, p.y(100), p.x1, p.y(100), 'x', 0.5, dash=0.9)
    for seed, dr, cc, t in [(61, 2.0, A, 'NVDA'), (62, 0.6, TEAL, 'S&P'), (63, -0.4, '#B0B6C0', 'Gold')]:
        w = np.array(walk(seed, 31, 0, 3.0, dr)); w = 100 + w - w[0]
        p.line(range(31), w, cc, 0.9); lbl(s, 105.5, p.y(w[-1]) + 1, t, cc if cc != '#B0B6C0' else 'd', 2.9, 'l')

@T('Gantt chart', 'schedule bars', 'Task bars on a time axis, with dependencies and a today line.', 'use: project plans, rollouts')
def _(s):
    tasks = [('Research', 0, 3), ('Design', 3.5, 5.5), ('Build', 6, 10), ('QA', 10.5, 12), ('Launch', 12.5, 13.5)]
    X = lambda w: 30 + w * 5.8
    for w in range(0, 15, 2):
        s.line(X(w), 6, X(w), 66, '#E6E8EC', 0.3); mono(s, X(w), 71, f'W{w}', 'd', 2.8)
    today = 7.5
    for i, (t, a, b) in enumerate(tasks):
        y = 9 + i * 11.4
        box(s, X(a), y, X(b) - X(a), 6, '#D2D6DD' if a >= today else A2, r=1.2)
        if a < today:
            box(s, X(a), y, X(min(b, today)) - X(a), 6, A, r=1.2)
        lbl(s, 27.5, y + 4.2, t, 'k', 3.1, 'r', 'Inter-Medium')
        if i:
            pe = tasks[i - 1][2]; yp = y - 11.4
            xm = X(pe) + 1.45
            s.pline([(X(pe), yp + 3), (xm, yp + 3), (xm, y + 3), (X(a) - 0.6, y + 3)], '#6B7280', 0.35)
            s.pline([(X(a) - 1.8, y + 2.1), (X(a) - 0.5, y + 3), (X(a) - 1.8, y + 3.9)], '#6B7280', 0.35)
    s.line(X(today), 4, X(today), 66, DN, 0.6)
    lbl(s, X(today), 3, 'today', DN, 2.9)

@T('Calendar heatmap', 'contribution graph', 'Day cells in a week grid, each shaded by its value.', "calendar: {range: '2026'}")
def _(s):
    r = rng(70); x0, y0, c = 14, 12, 5.6
    for wk in range(17):
        for d in range(7):
            v = max(0, r.gauss(0.45 + 0.25 * math.sin(wk / 3), 0.3)) if d not in (5, 6) else max(0, r.gauss(0.15, 0.15))
            if r.random() < 0.12: v = 0
            s.rect(x0 + wk * c, y0 + d * c, c - 0.9, c - 0.9, '#ECEEF2' if v < 0.05 else seq(v), None, r=0.8)
    for i, m in enumerate(['Sep', 'Oct', 'Nov', 'Dec']): mono(s, x0 + 1 + i * 4.3 * c, 9.5, m, 'd', 2.8, 'l')
    for d, t in [(0, 'Mon'), (2, 'Wed'), (4, 'Fri')]: mono(s, x0 - 1.5, y0 + d * c + 3.6, t, 'd', 2.6, 'r')
    mono(s, 66, 59.5, 'less', 'd', 2.6, 'r')
    for k in range(5): s.rect(68 + k * 5, 56.4, 4.2, 4.2, '#ECEEF2' if k == 0 else seq(k / 4), None, r=0.7)
    mono(s, 94.5, 59.5, 'more', 'd', 2.6, 'l')
    lbl(s, 14, 70, '1,284 commits in the last 4 months', 'k', 3.2, 'l', 'Inter-Medium')

@T('Timeline', 'event timeline', 'Events placed on one time axis, labeled above and below.', 'use: history, release notes')
def _(s):
    ev = [(2017, 'Transformer'), (2018, 'BERT'), (2020, 'GPT-3'), (2022, 'ChatGPT'), (2023, 'GPT-4'), (2024, 'o1'), (2025, 'Agents'), (2026, 'Today')]
    X = lambda yr: 10 + (yr - 2017) * 11.2
    s.line(6, 40, 114, 40, '#9AA3AF', 0.6)
    for yr in range(2017, 2027): s.line(X(yr), 39, X(yr), 41, '#9AA3AF', 0.4)
    for i, (yr, t) in enumerate(ev):
        up = i % 2 == 0; x = X(yr) + (2.5 if yr == 2023 else 0) - (2 if yr == 2022 else 0)
        y2 = 22 if up else 58
        s.line(x, 40, x, y2 + (2 if up else -2), '#C9CED6', 0.4)
        dot(s, x, 40, 1.4, A if yr < 2026 else DN)
        lbl(s, x, y2 - (1.2 if up else -3.2), t, 'x', 3.0, 'c', 'Inter-SemiBold')
        mono(s, x, y2 - 5.4 if up else y2 + 7.2, str(yr), 'd', 2.7)

@T('Candlestick', 'OHLC chart', 'Open, high, low, close per period; color shows up or down.', "type: 'candlestick'")
def _(s):
    r = rng(81); n = 24; c = 100.0; rows = []
    for i in range(n):
        o = c; c = o + r.gauss(0.5, 3.2); hi = max(o, c) + abs(r.gauss(0, 1.8)); lo = min(o, c) - abs(r.gauss(0, 1.8))
        rows.append((o, hi, lo, c))
    lo_ = min(x[2] for x in rows); hi_ = max(x[1] for x in rows)
    p = P(s, x1=104, xd=(0, n), yd=(math.floor(lo_ / 10) * 10, math.ceil(hi_ / 10) * 10))
    yt = list(range(int(p.yd[0]), int(p.yd[1]) + 1, 10))
    p.grid(yt, xt=[0.5, 8.5, 16.5], xfmt=lambda v: ['Nov 2', 'Nov 12', 'Nov 24'][int(v) // 8])
    for i, (o, hi, lo, cl) in enumerate(rows):
        cc = UP if cl >= o else DN; x = p.x(i + 0.5)
        s.line(x, p.y(hi), x, p.y(lo), cc, 0.4)
        box(s, x - 1.3, p.y(max(o, cl)), 2.6, max(0.5, p.y(min(o, cl)) - p.y(max(o, cl))), cc)
    last = rows[-1][3]
    s.rect(105, p.y(last) - 2.3, 9, 4.6, UP, None, r=0.8); mono(s, 109.5, p.y(last) + 1, f'{last:.0f}', 'w', 2.7)
