from ckit import *

# =====================================================================
section('Part-to-Whole & Distribution', 'Shares of a whole, hierarchies, and the shape of values.')

@T('Pie chart', 'pie', 'Slices of a circle show shares of one whole; keep it to five or so.', '<Pie dataKey="value" />')
def _(s):
    vals = [('Rent', 38), ('Food', 22), ('Travel', 16), ('Fun', 14), ('Other', 10)]
    cols = [A, A2, TEAL, AMB, '#C9CED6']
    cx, cy, R = 40, 39, 28; a = 0
    for (t, v), cc in zip(vals, cols):
        a1 = a + v * 3.6; wedge(s, cx, cy, 0, R, a, a1, cc, 'w', 0.6)
        m = math.radians((a + a1) / 2)
        if v >= 14: mono(s, cx + R * 0.64 * math.sin(m), cy - R * 0.64 * math.cos(m) + 1, f'{v}%', 'w' if cc != '#C9CED6' else 'k', 3.0)
        a = a1
    for i, ((t, v), cc) in enumerate(zip(vals, cols)):
        y = 20 + i * 9; s.rect(78, y - 2.6, 3.4, 3.4, cc, None, r=0.6)
        lbl(s, 84, y, t, 'k', 3.3, 'l', 'Inter-Medium'); mono(s, 112, y, f'{v}%', 'd', 3.0, 'r')

@T('Donut chart', 'doughnut · ring chart', 'A pie with a hole, freeing the center for a total.', "radius: ['50%', '75%']")
def _(s):
    vals = [46, 27, 15, 12]; cols = [A, A2, A3, '#E3E6EB']
    cx, cy = 60, 38; a = 0
    for v, cc in zip(vals, cols):
        a1 = a + v * 3.6; wedge(s, cx, cy, 19, 30, a + 0.6, a1 - 0.6, cc, None); a = a1
    lbl(s, cx, cy + 1, '$1.28M', 'x', 6.0, 'c', 'Inter-Bold'); mono(s, cx, cy + 7, 'total ARR', 'd', 3.0)
    for i, (t, v) in enumerate(zip(['Enterprise', 'Team', 'Pro', 'Free'], vals)):
        x = 8 if i < 2 else 96; y = 12 + (i % 2) * 54
        lbl(s, x, y, t, 'k', 3.0, 'l', 'Inter-Medium'); mono(s, x, y + 4, f'{v}%', cols[i] if i < 3 else 'd', 3.0, 'l')

def squarify(vals, x, y, w, h):
    vals = list(vals); out = []
    def worst(row, wd):
        s_ = sum(row); return max(max(wd * wd * r / (s_ * s_), (s_ * s_) / (wd * wd * r)) for r in row)
    tot = sum(vals); vals = [v * w * h / tot for v in vals]
    while vals:
        wd = min(w, h); row = [vals.pop(0)]
        while vals and worst(row + [vals[0]], wd) <= worst(row, wd): row.append(vals.pop(0))
        s_ = sum(row)
        if w >= h:
            cw = s_ / h; yy = y
            for r in row: out.append((x, yy, cw, r / cw)); yy += r / cw
            x += cw; w -= cw
        else:
            ch = s_ / w; xx = x
            for r in row: out.append((xx, y, r / ch, ch)); xx += r / ch
            y += ch; h -= ch
    return out

@T('Treemap', 'nested rectangles', 'Nested rectangles sized by value show a hierarchy.', 'd3.treemap()')
def _(s):
    groups = [('Tech', A, [30, 18, 12, 8, 5]), ('Health', TEAL, [14, 9, 6, 4]), ('Finance', AMB, [12, 8, 5]), ('Energy', PINK, [7, 4, 3])]
    tops = squarify([sum(g[2]) for g in groups], 6, 5, 108, 68)
    names = [['AAPL', 'MSFT', 'NVDA', 'AVGO', ''], ['LLY', 'UNH', 'JNJ', ''], ['JPM', 'V', ''], ['XOM', 'CVX', '']]
    for (gx, gy, gw, gh), (g, cc, vs), nm in zip(tops, groups, names):
        subs = squarify(vs, gx, gy, gw, gh)
        for k, ((x, y, w, h), n) in enumerate(zip(subs, nm)):
            s.rect(x, y, w, h, mix(cc, '#FFFFFF', 0.12 + k * 0.13), 'w', r=0, lw=0.6)
            if n and w > 9 and h > 6: lbl(s, x + 1.6, y + 4.2, n, 'w', 3.0, 'l', 'Inter-SemiBold')
        s.rect(gx, gy, gw, gh, None, 'w', r=0, lw=1.4)

@T('Sunburst', 'radial treemap', 'Rings of a hierarchy, with the root at the center.', 'd3.partition()')
def _(s):
    cx, cy = 60, 39
    tree = [(A, [5, 3, 2]), (TEAL, [4, 2]), (AMB, [3, 2, 1]), (PINK, [2, 1])]
    tot = sum(sum(c) for _, c in tree); a = 0
    s.circ(cx, cy, 9, '#E3E6EB', None); lbl(s, cx, cy + 1.2, 'All', 'k', 3.4)
    for cc, kids in tree:
        span = sum(kids) / tot * 360
        wedge(s, cx, cy, 10, 21, a, a + span, cc, 'w', 0.6)
        b = a
        for k, v in enumerate(kids):
            sp = v / tot * 360
            wedge(s, cx, cy, 22, 33, b, b + sp, mix(cc, '#FFFFFF', 0.3 + 0.18 * k), 'w', 0.6)
            if k == 0 and v >= 3:
                wedge(s, cx, cy, 34, 37.5, b, b + sp * 0.6, mix(cc, '#FFFFFF', 0.55), 'w', 0.5)
            b += sp
        a += span

@T('Waffle chart', 'square pie · grid plot', 'A 10 x 10 grid where colored cells show a percentage.', 'use: one share, plain %')
def _(s):
    for k, (pct, t, cc) in enumerate([(68, 'Mobile', A), (23, 'Tablet', TEAL)]):
        x0 = 8 + k * 56; c = 4.6
        for i in range(100):
            r_, col = divmod(i, 10)
            fill = cc if i < pct else '#E3E6EB'
            s.rect(x0 + col * c, 6 + (9 - r_) * c, c - 0.8, c - 0.8, fill, None, r=0.6)
        lbl(s, x0, 59, f'{pct}%', cc, 6, 'l', 'Inter-Bold'); lbl(s, x0 + 17, 58.6, t, 'k', 3.4, 'l', 'Inter-Medium')
        mono(s, x0, 66, 'of sessions', 'd', 3.0, 'l')

@T('Marimekko', 'mekko · mosaic plot', 'Stacked bars whose widths vary too: shares two ways at once.', 'use: market by segment')
def _(s):
    mk = [('NA', 38, [0.45, 0.3, 0.25]), ('EU', 27, [0.3, 0.42, 0.28]), ('APAC', 24, [0.22, 0.33, 0.45]), ('Other', 11, [0.35, 0.35, 0.3])]
    cols = [A, A2, A3]; x = 8; W = 104
    for t, w, sh in mk:
        ww = w / 100 * W; y = 5
        for k, f in enumerate(sh):
            hh = f * 60; s.rect(x, y, ww, hh, cols[k], 'w', r=0, lw=0.6)
            if k == 0 and ww > 10: mono(s, x + ww / 2, y + hh / 2 + 1, f'{f * 100:.0f}%', 'w', 2.9)
            y += hh
        mono(s, x + ww / 2, 70, f'{t} {w}%', 'd', 2.8); x += ww

@T('Icicle chart', 'partition chart', 'A hierarchy as rows of rectangles, root on top.', 'use: deep trees, file sizes')
def _(s):
    x0, W = 6, 108
    levels = [[(1, '#3730A3', 'src')],
              [(0.5, A, 'app'), (0.3, TEAL, 'lib'), (0.2, AMB, 'tests')],
              [(0.3, A2, 'pages'), (0.2, A2, 'api'), (0.18, '#5EEAD4', 'ui'), (0.12, '#5EEAD4', 'db'), (0.2, '#FCD34D', 'e2e')],
              [(0.18, A3, ''), (0.12, A3, ''), (0.12, A3, ''), (0.08, A3, ''), (0.1, '#99F6E4', ''), (0.08, '#99F6E4', ''), (0.07, '#99F6E4', ''), (0.05, '#99F6E4', ''), (0.2, '#FDE68A', '')]]
    for li, lev in enumerate(levels):
        x = x0
        for f, cc, t in lev:
            w = f * W; s.rect(x, 6 + li * 16, w, 15, cc, 'w', r=0, lw=0.6)
            if t: lbl(s, x + 1.8, 6 + li * 16 + 5.4, t, 'w' if li < 2 else 'x', 3.0, 'l')
            x += w
    mono(s, 60, 73.5, 'width = bytes', 'd', 2.8)

@T('Histogram', 'frequency chart', 'Counts of values in equal bins show a distribution.', 'd3.bin().thresholds(20)')
def _(s):
    r = nrng(5); d = np.concatenate([r.lognormal(3.4, 0.35, 900)])
    counts, edges = np.histogram(d, bins=22, range=(5, 75))
    p = P(s, xd=(5, 75), yd=(0, int(counts.max() * 1.1 / 20 + 1) * 20))
    p.grid(list(range(0, int(p.yd[1]) + 1, 40)), xt=[5, 25, 45, 65], xfmt=lambda v: f'{int(v)}s')
    for c, a, b in zip(counts, edges[:-1], edges[1:]):
        box(s, p.x(a) + 0.25, p.y(c), p.x(b) - p.x(a) - 0.5, p.y(0) - p.y(c), A2)
    med = float(np.median(d)); s.line(p.x(med), p.y0, p.x(med), p.y1, 'x', 0.5, dash=0.8)
    lbl(s, p.x(med) + 1.5, p.y0 + 3, f'median {med:.0f}s', 'x', 3.0, 'l', 'Inter-Medium')

def boxglyph(s, x, w, q, cc, Y):
    lo, q1, md, q3, hi = q
    s.line(x, Y(lo), x, Y(q1), '#6B7280', 0.45); s.line(x, Y(q3), x, Y(hi), '#6B7280', 0.45)
    s.line(x - w * 0.25, Y(lo), x + w * 0.25, Y(lo), '#6B7280', 0.45); s.line(x - w * 0.25, Y(hi), x + w * 0.25, Y(hi), '#6B7280', 0.45)
    s.rect(x - w / 2, Y(q3), w, Y(q1) - Y(q3), mix(cc, '#FFFFFF', 0.7), cc, r=0.5, lw=0.5)
    s.line(x - w / 2, Y(md), x + w / 2, Y(md), cc, 0.9)

@T('Box plot', 'box-and-whisker', 'Median, quartiles, whiskers, and outliers in one glyph.', 'mark: "boxplot"')
def _(s):
    r = nrng(9)
    p = P(s, xd=(0, 4), yd=(0, 100))
    p.grid([0, 25, 50, 75, 100], xt=[0.5, 1.5, 2.5, 3.5], xfmt=lambda v: ['Mon', 'Tue', 'Wed', 'Thu'][int(v)])
    for i, (m, sd) in enumerate([(45, 10), (58, 14), (38, 8), (62, 11)]):
        d = r.normal(m, sd, 120); q1, md, q3 = np.percentile(d, [25, 50, 75]); iqr = q3 - q1
        lo = d[d >= q1 - 1.5 * iqr].min(); hi = d[d <= q3 + 1.5 * iqr].max()
        boxglyph(s, p.x(i + 0.5), 11, (lo, q1, md, q3, hi), A, p.y)
        last = None
        for o in sorted(list(d[(d < lo) | (d > hi)]) + ([92] if i == 1 else [])):
            if last is not None and abs(p.y(o) - p.y(last)) < 2.2: continue
            s.circ(p.x(i + 0.5), p.y(min(o, 99)), 0.8, None, A, 0.4); last = o

def violin(s, x, d, Y, wmax, cc, lo, hi):
    ys = np.linspace(lo, hi, 50); k = kde(d, ys, (hi - lo) / 18); k = k / k.max() * wmax
    left = [(x - w, Y(v)) for v, w in zip(ys, k)]; right = [(x + w, Y(v)) for v, w in zip(ys, k)][::-1]
    poly(s, left + right, mix(cc, '#FFFFFF', 0.55), cc, 0.45)
    q1, md, q3 = np.percentile(d, [25, 50, 75])
    s.line(x, Y(q1), x, Y(q3), 'x', 1.4); s.circ(x, Y(md), 0.9, 'w', None)

@T('Violin plot', 'violin', 'A mirrored density shape; shows two peaks a box would hide.', 'plt.violinplot(data)')
def _(s):
    r = nrng(13)
    p = P(s, xd=(0, 3), yd=(0, 100))
    p.grid([0, 25, 50, 75, 100], xt=[0.5, 1.5, 2.5], xfmt=lambda v: ['Control', 'Variant A', 'Variant B'][int(v)])
    sets = [r.normal(50, 12, 300), np.concatenate([r.normal(30, 7, 150), r.normal(68, 8, 150)]), r.normal(62, 9, 300)]
    for i, (d, cc) in enumerate(zip(sets, [GRY, A, TEAL])):
        violin(s, p.x(i + 0.5), np.clip(d, 2, 98), p.y, 13, cc, 2, 98)

@T('Density plot', 'KDE · kernel density', 'A smoothed curve of the distribution, like a soft histogram.', '{density: "value"}')
def _(s):
    r = nrng(17); xs = np.linspace(0, 100, 80)
    p = P(s, xd=(0, 100), yd=(0, 0.04))
    p.grid([0, 0.01, 0.02, 0.03, 0.04], fmt=lambda v: f'{v:.2f}', xt=[0, 25, 50, 75, 100])
    for (m, sd), cc in [((38, 10), A), ((60, 13), TEAL)]:
        k = kde(r.normal(m, sd, 400), xs, 4.5); p.area(xs, k, c=cc, alpha=0.2); p.line(xs, k, cc, 0.8)
    lbl(s, p.x(30), p.y(0.042) + 4, 'New users', A, 3.0, 'r', 'Inter-SemiBold')
    lbl(s, p.x(74), p.y(0.03) + 2, 'Returning', TEAL, 3.0, 'l', 'Inter-SemiBold')

@T('Strip plot', 'beeswarm · jitter plot', 'Every point drawn; a beeswarm nudges dots so none overlap.', 'd3.forceCollide(r)')
def _(s):
    r = nrng(19); rows = [('iOS', 54, 9, A), ('Android', 46, 12, TEAL), ('Web', 38, 10, AMB)]
    x0, x1 = 26, 112; X = lambda v: x0 + v / 100 * (x1 - x0)
    for v in (0, 25, 50, 75, 100): s.line(X(v), 4, X(v), 66, '#E6E8EC', 0.3); mono(s, X(v), 70.5, str(v), 'd', 2.8)
    rad = 0.95
    for i, (t, m, sd, cc) in enumerate(rows):
        yc = 13 + i * 21; placed = []
        for v in sorted(np.clip(r.normal(m, sd, 60), 2, 98)):
            x = X(v); dy = 0; k = 0
            while any((x - px) ** 2 + (yc + dy - py) ** 2 < (2 * rad) ** 2 for px, py in placed):
                k += 1; dy = ((k + 1) // 2) * (2 * rad * 0.9) * (1 if k % 2 else -1)
            placed.append((x, yc + dy))
        for x, y in placed: dot(s, x, y, rad, cc, 'w', 0.2)
        lbl(s, x0 - 2, yc + 1.1, t, 'k', 3.2, 'r', 'Inter-Medium')

@T('Ridgeline', 'joy plot', 'Overlapping density curves for many groups, one per row.', 'use: groups over months')
def _(s):
    r = nrng(23); xs = np.linspace(0, 100, 70)
    for i in range(8):
        y0 = 18 + i * 6.9; m = 35 + 22 * math.sin(i / 2.2); d = r.normal(m, 9 + i % 3 * 2, 300)
        k = kde(d, xs, 5); k = k / k.max() * 15
        pts = [(24 + x * 0.88, y0 - v) for x, v in zip(xs, k)]
        poly(s, pts + [(pts[-1][0], y0), (pts[0][0], y0)], seq(0.25 + i * 0.08), 'w', 0.5)
        lbl(s, 22, y0 - 0.3, MON3[i], 'k', 2.9, 'r', 'Inter-Medium')
    for v in (0, 50, 100): mono(s, 24 + v * 0.88, 72.6, f'{v}°' if v else '0°', 'd', 2.8)

@T('ECDF', 'cumulative distribution', 'The share of values at or below x, with no bins to choose.', 'use: percentiles, SLAs')
def _(s):
    r = nrng(29)
    p = P(s, xd=(0, 600), yd=(0, 1))
    p.grid([0, 0.25, 0.5, 0.75, 1], fmt=lambda v: f'{v * 100:.0f}%', xt=[0, 200, 400, 600], xfmt=lambda v: f'{int(v)}ms')
    for d, cc in [(r.lognormal(5.0, 0.45, 300), A), (r.lognormal(5.4, 0.35, 300), GRY)]:
        d = np.sort(np.clip(d, 0, 600)); n = len(d); pts = []
        for i, v in enumerate(d): pts += [(p.x(v), p.y(i / n)), (p.x(v), p.y((i + 1) / n))]
        path(s, pts, cc, 0.8)
    s.line(p.x0, p.y(0.95), p.x1, p.y(0.95), DN, 0.4, dash=0.8); lbl(s, p.x0 + 1.5, p.y(0.95) + 4, 'p95 target', DN, 3.0, 'l')
    lbl(s, p.x(118), p.y(0.55), 'v2', A, 3.2, 'r'); lbl(s, p.x(330), p.y(0.45), 'v1', 'd', 3.2, 'l')

@T('Population pyramid', 'age-sex pyramid', 'Back-to-back bars by age band, one side per group.', 'use: demographics, cohorts')
def _(s):
    bands = ['0–9', '10–19', '20–29', '30–39', '40–49', '50–59', '60–69', '70–79', '80+']
    m = [6.1, 6.4, 6.8, 7.0, 6.5, 6.3, 5.4, 3.6, 1.7]; f = [5.8, 6.1, 6.6, 6.9, 6.5, 6.5, 5.9, 4.3, 2.7]
    cx = 63; k = 5.5; g = 5.2
    for i, (b, a, c) in enumerate(zip(bands, m, f)):
        y = 66 - (i + 1) * 6.8
        box(s, cx - g - a * k, y, a * k, 5.6, A2); box(s, cx + g, y, c * k, 5.6, PINK, alpha=0.75)
        mono(s, cx, y + 3.8, b, 'k', 2.4)
    lbl(s, cx - 8, 4, 'Male', A, 3.2, 'r'); lbl(s, cx + 8, 4, 'Female', PINK, 3.2, 'l')
    for v in (0, 4, 8):
        mono(s, cx - g - v * k, 71, f'{v}%', 'd', 2.7); mono(s, cx + g + v * k, 71, f'{v}%', 'd', 2.7)

@T('Error bars', 'whiskers · CI bars', 'Lines show the range or uncertainty around each value.', '<ErrorBar dataKey="err" />')
def _(s):
    r = rng(31)
    p = P(s, xd=(0, 6), yd=(0, 60))
    p.grid([0, 20, 40, 60], xt=[0.5, 1.5, 2.5, 3.5, 4.5, 5.5], xfmt=lambda v: f'D{int(v) + 1}')
    for i in range(6):
        m = 18 + i * 5 + r.uniform(-4, 4); e = r.uniform(4, 9); x = p.x(i + 0.5)
        box(s, x - 4.5, p.y(m), 9, p.y(0) - p.y(m), A3, r=0.5)
        s.line(x, p.y(m + e), x, p.y(m - e), 'x', 0.5)
        s.line(x - 1.6, p.y(m + e), x + 1.6, p.y(m + e), 'x', 0.5); s.line(x - 1.6, p.y(m - e), x + 1.6, p.y(m - e), 'x', 0.5)
        dot(s, x, p.y(m), 0.9, A, None)
    mono(s, 65, 3.5, 'mean ± 95% CI', 'd', 2.9)

# =====================================================================
section('Relationship, Flow & Geo', 'Correlation, networks, flows between stages, and maps.')

@T('Scatter plot', 'x-y plot', 'Points by two measures reveal correlation and outliers.', '<ScatterChart>')
def _(s):
    r = nrng(37); x = r.uniform(5, 95, 70); y = 0.7 * x + 10 + r.normal(0, 9, 70)
    p = P(s, xd=(0, 100), yd=(0, 100))
    p.grid([0, 25, 50, 75, 100], xt=[0, 25, 50, 75, 100]); p.vgrid([25, 50, 75])
    for a, b in zip(x, np.clip(y, 2, 98)): dot(s, p.x(a), p.y(b), 1.05, A, 'w', 0.25, alpha=0.85)
    s.line(p.x(0), p.y(10), p.x(100), p.y(80), DN, 0.55, dash=1.0)
    lbl(s, p.x(98), p.y(84) - 1, 'r = 0.82', DN, 3.0, 'r', 'Inter-SemiBold')
    mono(s, 65, 74, 'ad spend →', 'd', 2.8)

@T('Bubble chart', 'bubble plot', 'A scatter with circle area as a third measure.', "type: 'bubble'")
def _(s):
    r = nrng(41)
    p = P(s, xd=(0, 100), yd=(40, 90))
    p.grid([40, 60, 80], xt=[0, 25, 50, 75, 100], xfmt=lambda v: f'${int(v)}K'); p.vgrid([25, 50, 75])
    pts = sorted([(r.uniform(6, 94), 0, r.uniform(1, 30), CAT[i % 4]) for i in range(18)], key=lambda t: -t[2])
    for a, _, z, cc in pts:
        b = 44 + a * 0.4 + r.normal(0, 4)
        s.circ(p.x(a), p.y(min(b, 86)), math.sqrt(z) * 0.95, cc, 'w', 0.4, alpha=0.7)
    mono(s, 65, 74, 'GDP per capita · area = population', 'd', 2.8)

@T('Connected scatter', 'path scatter', 'Scatter points joined in time order to trace a path.', 'use: two measures over time')
def _(s):
    yrs = list(range(2016, 2027))
    u = [4.9, 4.4, 3.9, 3.7, 8.1, 5.4, 3.6, 3.6, 4.0, 4.2, 4.4]
    inf = [1.3, 2.1, 2.4, 1.8, 1.2, 4.7, 8.0, 4.1, 2.9, 2.7, 2.8]
    p = P(s, xd=(3, 9), yd=(0, 9))
    p.grid([0, 3, 6, 9], fmt=lambda v: f'{v}%', xt=[3, 5, 7, 9], xfmt=lambda v: f'{int(v)}%'); p.vgrid([5, 7])
    pts = [(p.x(a), p.y(b)) for a, b in zip(u, inf)]
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        s.line(x1, y1, x2, y2, A2, 0.6)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2; ang = math.atan2(y2 - y1, x2 - x1)
        if math.hypot(x2 - x1, y2 - y1) > 8:
            for sg in (0.5, -0.5): s.line(mx, my, mx - 1.6 * math.cos(ang + sg), my - 1.6 * math.sin(ang + sg), A2, 0.6)
    for i, (x, y) in enumerate(pts): dot(s, x, y, 1.0 if i < len(pts) - 1 else 1.4, A if i < len(pts) - 1 else DN, 'w', 0.3)
    for i, dx, dy in [(0, 1.8, 3.6), (4, -2, 1.1), (6, 2, 1.1), (10, 2, 1.1), (3, -2, 3.8)]:
        lbl(s, pts[i][0] + dx, pts[i][1] + dy, str(yrs[i]), DN if i == 10 else 'x', 2.9, 'l' if dx > 0 else 'r', 'Inter-SemiBold')
    mono(s, 65, 74, 'x: unemployment · y: inflation', 'd', 2.8)

@T('Correlation heatmap', 'correlation matrix', 'A grid colored by the correlation between each pair.', 'sns.heatmap(df.corr())')
def _(s):
    r = nrng(43); n = 6; names = ['price', 'size', 'age', 'rooms', 'dist', 'tax']
    Z = r.normal(0, 1, (200, n)); Z[:, 1] += Z[:, 0] * 1.4; Z[:, 3] += Z[:, 1] * 1.2; Z[:, 4] -= Z[:, 0] * 0.9; Z[:, 5] += Z[:, 0] * 0.8; Z[:, 2] -= Z[:, 0] * 0.3
    Cm = np.corrcoef(Z.T); c = 9.6; x0, y0 = 32, 6
    for i in range(n):
        lbl(s, x0 - 1.5, y0 + i * c + c / 2 + 1, names[i], 'k', 3.0, 'r', 'Inter-Medium')
        for j in range(n):
            v = Cm[i, j]; s.rect(x0 + j * c, y0 + i * c, c - 0.5, c - 0.5, div(v), None, r=0.5)
            if j < i or i == j: mono(s, x0 + j * c + c / 2 - 0.25, y0 + i * c + c / 2 + 0.9, f'{v:.1f}'.replace('0.', '.').replace('1.0', '1'), 'w' if abs(v) > 0.55 else 'k', 2.6)
    for k in range(11): s.rect(96 + 0, 6 + k * 5.2, 4, 5.2, div(1 - k / 5), None, r=0)
    mono(s, 101.5, 8.5, '+1', 'd', 2.7, 'l'); mono(s, 101.5, 35.5, '0', 'd', 2.7, 'l'); mono(s, 101.5, 62, '−1', 'd', 2.7, 'l')

@T('Parallel coordinates', 'parallel plot', 'Each row is a line crossing several vertical axes.', "type: 'parallel'")
def _(s):
    r = nrng(47); axes = ['mpg', 'cyl', 'hp', 'weight', 'year']; n = 5
    X = lambda i: 12 + i * 24
    for i, t in enumerate(axes):
        s.line(X(i), 9, X(i), 66, '#6B7280', 0.45); lbl(s, X(i), 6, t, 'k', 3.1, 'c')
    for k in range(34):
        e = r.uniform(0, 1)
        vals = [1 - e + r.normal(0, 0.08), e + r.normal(0, 0.1), e + r.normal(0, 0.08), e * 0.9 + r.normal(0, 0.08), r.uniform(0, 1)]
        vals = np.clip(vals, 0, 1)
        hl = e > 0.75
        path(s, [(X(i), 66 - v * 57) for i, v in enumerate(vals)], A if hl else '#B9BFC9', 0.55 if hl else 0.35, alpha=0.9 if hl else 0.6)
    s.rect(X(2) - 1.6, 9, 3.2, 14, None, A, r=0.6, lw=0.6)
    mono(s, X(2) + 2.5, 72, 'brushed: hp > 200', A, 2.8, 'l')

def hexagon(s, cx, cy, R, fill, stroke=None, lw=0.3, flat=False):
    pts = [(cx + R * math.cos(math.radians(60 * k + (0 if flat else 30))), cy + R * math.sin(math.radians(60 * k + (0 if flat else 30)))) for k in range(6)]
    poly(s, pts, fill, stroke, lw)

@T('Hexbin plot', '2D density', 'Hexagons count points where a scatter would overplot.', 'ax.hexbin(x, y)')
def _(s):
    r = nrng(53); N = 3000
    x = np.concatenate([r.normal(40, 12, N), r.normal(70, 8, N // 2)]); y = np.concatenate([r.normal(45, 11, N), r.normal(28, 7, N // 2)])
    p = P(s, xd=(0, 100), yd=(0, 80))
    p.grid([0, 20, 40, 60, 80], xt=[0, 25, 50, 75, 100], base=True)
    R = 2.7; dx = R * math.sqrt(3); dy = R * 1.5
    counts = {}
    for a, b in zip(x, y):
        if not (0 <= a <= 100 and 0 <= b <= 80): continue
        X, Y = p.x(a), p.y(b); row = round((Y - p.y0) / dy); off = (row % 2) * dx / 2
        col = round((X - p.x0 - off) / dx); counts[(row, col)] = counts.get((row, col), 0) + 1
    mx = max(counts.values())
    for (row, col), c in counts.items():
        cx = p.x0 + col * dx + (row % 2) * dx / 2; cy = p.y0 + row * dy
        if p.x0 + R <= cx <= p.x1 - R and p.y0 + R * 0.8 <= cy <= p.y1 - R: hexagon(s, cx, cy, R * 0.97, seq(0.12 + 0.88 * (c / mx) ** 0.6))

@T('Sankey diagram', 'flow diagram', 'Bands sized by volume show flows between stages.', "type: 'sankey'")
def _(s):
    k = 0.58
    L = [('Ads', 40, A), ('Search', 30, TEAL), ('Social', 20, AMB)]
    Rn = [('Signup', 52, '#3730A3'), ('Bounce', 38, '#9AA3AF')]
    flows = {('Ads', 'Signup'): 18, ('Ads', 'Bounce'): 22, ('Search', 'Signup'): 22, ('Search', 'Bounce'): 8, ('Social', 'Signup'): 12, ('Social', 'Bounce'): 8}
    xl, xr, w = 22, 94, 4; y = 6; lpos = {}
    for t, v, cc in L:
        s.rect(xl - w, y, w, v * k, cc, None, r=0); lpos[t] = y; lbl(s, xl - w - 1.5, y + v * k / 2 + 1.1, t, 'k', 3.1, 'r', 'Inter-Medium'); y += v * k + 4
    y = 8; rpos = {}
    for t, v, cc in Rn:
        s.rect(xr, y, w, v * k, cc, None, r=0); rpos[t] = y
        lbl(s, xr + w + 1.5, y + v * k / 2 + 1.1, t, 'k', 3.1, 'l', 'Inter-Medium'); y += v * k + 6
    for (a, b), v in flows.items():
        cc = [c for t, _, c in L if t == a][0]
        band(s, xl, lpos[a], lpos[a] + v * k, xr, rpos[b], rpos[b] + v * k, cc, 0.35)
        lpos[a] += v * k; rpos[b] += v * k

@T('Chord diagram', 'chord graph', 'Ribbons around a circle show flows between groups.', 'd3.chord()')
def _(s):
    cx, cy, R = 60, 39, 29
    names = ['US', 'EU', 'CN', 'JP', 'IN']; cols = [A, TEAL, AMB, PINK, VIO]
    M = np.array([[0, 9, 7, 3, 4], [9, 0, 6, 2, 3], [7, 6, 0, 5, 2], [3, 2, 5, 0, 1], [4, 3, 2, 1, 0]], float)
    tot = M.sum(); gap = 4; scale_ = (360 - gap * 5) / tot; a = 0; seg = {}
    for i in range(5):
        span = M[i].sum() * scale_; seg[i] = [a, a]
        wedge(s, cx, cy, R, R + 3.2, a, a + span, cols[i], None)
        m = math.radians(a + span / 2); lbl(s, cx + (R + 7) * math.sin(m), cy - (R + 7) * math.cos(m) + 1.2, names[i], cols[i], 3.2)
        a += span + gap
    cv = s.c; sub = {}
    for i in range(5):
        cur = seg[i][0]
        for j in sorted([j for j in range(5) if j != i], key=lambda j: -((j - i) % 5)):
            v = M[i, j] * scale_; sub[(i, j)] = (cur, cur + v); cur += v
    for i in range(5):
        for j in range(i + 1, 5):
            a0, a1 = sub[(i, j)]; b0, b1 = sub[(j, i)]
            P1 = arcpts(cx, cy, R, a0, a1, 6); P2 = arcpts(cx, cy, R, b0, b1, 6)
            cv.saveState(); cv.setFillColor(C(cols[i])); cv.setFillAlpha(0.32)
            pth = cv.beginPath(); X, Y = s.X, s.Y
            pth.moveTo(X(P1[0][0]), Y(P1[0][1]))
            for q in P1[1:]: pth.lineTo(X(q[0]), Y(q[1]))
            qc = lambda a_, b_: ((a_[0] + 2 * cx) / 3, (a_[1] + 2 * cy) / 3, (b_[0] + 2 * cx) / 3, (b_[1] + 2 * cy) / 3)
            c1 = qc(P1[-1], P2[0]); pth.curveTo(X(c1[0]), Y(c1[1]), X(c1[2]), Y(c1[3]), X(P2[0][0]), Y(P2[0][1]))
            for q in P2[1:]: pth.lineTo(X(q[0]), Y(q[1]))
            c2 = qc(P2[-1], P1[0]); pth.curveTo(X(c2[0]), Y(c2[1]), X(c2[2]), Y(c2[3]), X(P1[0][0]), Y(P1[0][1]))
            pth.close(); cv.drawPath(pth, stroke=0, fill=1); cv.restoreState()

@T('Network graph', 'force graph · node-link', 'Nodes and links placed by a force simulation.', 'd3.forceSimulation(nodes)')
def _(s):
    r = nrng(59); n = 26
    grp = [0] * 9 + [1] * 9 + [2] * 8
    edges = set()
    for i in range(n):
        for j in range(i + 1, n):
            pr = 0.32 if grp[i] == grp[j] else 0.025
            if r.random() < pr: edges.add((i, j))
    pos = r.uniform(-1, 1, (n, 2))
    for it in range(400):
        d = pos[:, None, :] - pos[None, :, :]; dist = np.sqrt((d ** 2).sum(-1)) + 1e-3
        f = (d / dist[..., None] ** 3 * 0.012).sum(1)
        for i, j in edges:
            v = pos[j] - pos[i]; L = np.linalg.norm(v); f[i] += v * (L - 0.28) * 0.5; f[j] -= v * (L - 0.28) * 0.5
        f -= pos * 0.06; pos += np.clip(f, -0.05, 0.05)
    pos -= pos.mean(0); pos /= np.abs(pos).max(0)
    P_ = lambda i: (60 + pos[i, 0] * 46, 39 + pos[i, 1] * 30)
    for i, j in edges:
        (x1, y1), (x2, y2) = P_(i), P_(j); s.line(x1, y1, x2, y2, '#C3C8D1', 0.35)
    deg = [sum(1 for e in edges if i in e) for i in range(n)]
    for i in range(n):
        x, y = P_(i); dot(s, x, y, 1.0 + deg[i] * 0.28, [A, TEAL, AMB][grp[i]], 'w', 0.4)

@T('Funnel chart', 'conversion funnel', 'Shrinking stages show drop-off through a process.', '<FunnelChart>')
def _(s):
    st = [('Visited', 10000), ('Signed up', 4200), ('Activated', 2600), ('Subscribed', 900), ('Renewed', 640)]
    cx = 62; top = 5; h = 12.4; Wmax = 72
    for i, (t, v) in enumerate(st):
        w = Wmax * v / st[0][1] ** 1 if False else Wmax * (v / st[0][1]) ** 0.5
        wn = Wmax * (st[i + 1][1] / st[0][1]) ** 0.5 if i + 1 < len(st) else w * 0.9
        y = top + i * h
        poly(s, [(cx - w / 2, y), (cx + w / 2, y), (cx + wn / 2, y + h - 1), (cx - wn / 2, y + h - 1)], seq(0.85 - i * 0.14), None)
        lbl(s, cx, y + h / 2 + 0.7, f'{v:,}', 'w' if i < 3 else 'x', 3.2, 'c', 'Inter-Bold')
        lbl(s, 4, y + h / 2 + 0.7, t, 'k', 3.0, 'l', 'Inter-Medium')
        if i: mono(s, 116, y + h / 2 + 0.7, f'{v / st[i - 1][1] * 100:.0f}%', 'd', 2.8, 'r')

@T('Waterfall chart', 'bridge chart', 'Floating bars add and subtract on the way from start to end.', 'use: P&L bridge, variance')
def _(s):
    steps = [('2025', 120, 'tot'), ('Price', 28, ''), ('Volume', 18, ''), ('FX', -9, ''), ('Churn', -22, ''), ('New', 15, ''), ('2026', None, 'tot')]
    p = P(s, xd=(0, 7), yd=(0, 160))
    p.grid([0, 40, 80, 120, 160], xt=[i + 0.5 for i in range(7)], xfmt=lambda v: steps[int(v)][0])
    run = 0
    for i, (t, v, k) in enumerate(steps):
        x = p.x(i + 0.17); w = p.x(0.66) - p.x(0)
        if k == 'tot':
            v = run if v is None else v; box(s, x, p.y(v), w, p.y(0) - p.y(v), '#4B5563'); run = v
            mono(s, x + w / 2, p.y(v) - 1.5, str(v), 'k', 2.8)
        else:
            a, b = run, run + v; box(s, x, p.y(max(a, b)), w, p.y(min(a, b)) - p.y(max(a, b)), UP if v > 0 else DN)
            mono(s, x + w / 2, p.y(max(a, b)) - 1.5, f'{v:+d}', UP if v > 0 else DN, 2.8)
            run = b
        if i < 6: s.line(x + w, p.y(run), x + w + p.x(0.34) - p.x(0), p.y(run), '#9AA3AF', 0.3, dash=0.6)

def _vals(seed):
    r = rng(seed); return {n: r.random() for n in US_NAMES}

@T('Choropleth', 'filled map', 'Regions shaded by a rate or normalized value, not a raw count.', 'mark: "geoshape"')
def _(s):
    v = _vals(61)
    lat = {n: 0 for n in US_NAMES}
    cents, h = us_map(s, 6, 6, 92, lambda n: None, stroke=None)
    v = {n: min(1, max(0, 0.3 + (cents[n][1] - 30) / 140 + (v[n] - 0.5) * 0.5)) for n in cents}
    us_map(s, 6, 6, 92, lambda n: seq(v[n]))
    for k in range(6): s.rect(104, 14 + k * 7, 5, 7, seq(1 - k / 5), None, r=0)
    mono(s, 110.5, 16.5, 'high', 'd', 2.6, 'l'); mono(s, 110.5, 54, 'low', 'd', 2.6, 'l')
    mono(s, 52, 72.5, 'broadband adoption, %', 'd', 2.8)

@T('Symbol map', 'proportional symbol map', 'Circles on locations, sized by a count.', 'use: counts by city, store')
def _(s):
    W = 98; us_map(s, 4, 8, W, lambda n: '#E3E6EB')
    for nm, (lo, la, v) in sorted(CITIES.items(), key=lambda t: -t[1][2]):
        x, y = us_xy(4, 8, W, lo, la); s.circ(x, y, math.sqrt(v) * 2.3, A, 'w', 0.4, alpha=0.7)
    for v, t in [(1, '1M'), (4, '4M'), (9, '9M')]:
        rr = math.sqrt(v) * 2.3; s.circ(110, 70 - rr, rr, None, '#6B7280', 0.3); mono(s, 110, 70 - 2 * rr - 0.8, t, 'd', 2.5)
    mono(s, 4, 74, 'metro population', 'd', 2.8, 'l')

HEX = {'AK': (0, 0), 'ME': (0, 10), 'WI': (1, 5), 'VT': (1, 9), 'NH': (1, 10),
       'WA': (2, 0), 'ID': (2, 1), 'MT': (2, 2), 'ND': (2, 3), 'MN': (2, 4), 'IL': (2, 5), 'MI': (2, 6), 'NY': (2, 8), 'MA': (2, 9),
       'OR': (3, 0), 'NV': (3, 1), 'WY': (3, 2), 'SD': (3, 3), 'IA': (3, 4), 'IN': (3, 5), 'OH': (3, 6), 'PA': (3, 7), 'NJ': (3, 8), 'CT': (3, 9), 'RI': (3, 10),
       'CA': (4, 0), 'UT': (4, 1), 'CO': (4, 2), 'NE': (4, 3), 'MO': (4, 4), 'KY': (4, 5), 'WV': (4, 6), 'VA': (4, 7), 'MD': (4, 8), 'DE': (4, 9),
       'AZ': (5, 1), 'NM': (5, 2), 'KS': (5, 3), 'AR': (5, 4), 'TN': (5, 5), 'NC': (5, 6), 'SC': (5, 7), 'DC': (5, 8),
       'OK': (6, 3), 'LA': (6, 4), 'MS': (6, 5), 'AL': (6, 6), 'GA': (6, 7), 'HI': (7, 0), 'TX': (7, 3), 'FL': (7, 8)}

@T('Hex tile map', 'hex bin map · tile grid map', 'One equal hexagon per region, so small states still count.', 'use: equal-weight states')
def _(s):
    r = rng(67); R = 5.0; dx = R * math.sqrt(3); dy = R * 1.5
    for st, (row, col) in HEX.items():
        cx = 12 + col * dx + (row % 2) * dx / 2; cy = 7 + row * dy
        v = r.random(); hexagon(s, cx, cy, R * 0.95, div(v * 2 - 1))
        mono(s, cx, cy + 1.0, st, 'w' if abs(v * 2 - 1) > 0.5 else 'k', 2.6)

@T('Cartogram', 'Dorling · area cartogram', 'Regions resized by value, such as people, not land area.', 'use: votes, population')
def _(s):
    cents, h = us_map(s, 6, 6, 108, lambda n: None, stroke='#E3E6EB', lw=0.25)
    pop = {'California': 39, 'Texas': 30, 'Florida': 22, 'New York': 20, 'Pennsylvania': 13, 'Illinois': 12.5, 'Ohio': 11.8, 'Georgia': 11, 'North Carolina': 10.8, 'Michigan': 10}
    r = rng(71); nodes = []
    for n, (ar, cx, cy) in cents.items():
        if n in ('Alaska', 'Hawaii'): continue
        v = pop.get(n, r.uniform(0.7, 7)); nodes.append([cx, cy, math.sqrt(v) * 1.15, n])
    for it in range(220):
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                a, b = nodes[i], nodes[j]; dx_, dy_ = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx_, dy_) or 0.01
                ov = a[2] + b[2] + 0.3 - d
                if ov > 0:
                    ux, uy = dx_ / d, dy_ / d; a[0] -= ux * ov / 2; a[1] -= uy * ov / 2; b[0] += ux * ov / 2; b[1] += uy * ov / 2
    for x, y, rr, n in nodes:
        lean = (hash(n) % 100) / 100
        s.circ(x, y, rr, A if lean > 0.45 else DN, 'w', 0.35, alpha=0.8)
        ab = {'California': 'CA', 'Texas': 'TX', 'Florida': 'FL', 'New York': 'NY', 'Pennsylvania': 'PA', 'Illinois': 'IL', 'Ohio': 'OH', 'Georgia': 'GA', 'North Carolina': 'NC', 'Michigan': 'MI'}
        if n in ab and rr > 3.4: mono(s, x, y + 1, ab[n], 'w', 2.7)

@T('Flow map', 'origin–destination map', 'Curved lines between places, weighted by volume.', "type: 'lines'")
def _(s):
    W = 104; us_map(s, 8, 6, W, lambda n: '#E3E6EB')
    hub = us_xy(8, 6, W, -87.9, 41.98)
    dests = [('New York', 3), ('Los Angeles', 2.4), ('Houston', 1.6), ('Miami', 1.3), ('Seattle', 1.0), ('Denver', 0.9), ('Atlanta', 1.1), ('Phoenix', 0.7)]
    for nm, w in dests:
        lo, la, _ = CITIES[nm]; q = us_xy(8, 6, W, lo, la)
        mx, my = (hub[0] + q[0]) / 2, (hub[1] + q[1]) / 2 - abs(q[0] - hub[0]) * 0.2 - 3
        s.curve(hub, (mx, my), (mx, my), q, A, 0.3 + w * 0.3)
        dot(s, q[0], q[1], 0.9, A, 'w', 0.3)
    dot(s, hub[0], hub[1], 1.8, DN, 'w', 0.5)
    lbl(s, hub[0] - 1, hub[1] + 5.5, 'ORD', DN, 3.0, 'c')
    mono(s, 8, 74, 'weekly flights from Chicago', 'd', 2.8, 'l')
