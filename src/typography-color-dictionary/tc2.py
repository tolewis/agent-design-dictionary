import math
from tkit import *
from colorx import *
from tc1 import section, T

BG = '#F8F9FB'
def strip(s, x, y, w, h, cols, labels=None, r=2.5, lsize=3.6, gap=0):
    n = len(cols); cw = (w - gap * (n - 1)) / n
    if gap == 0: s.clip(x, y, w, h, r)
    for i, c in enumerate(cols):
        s.rect(x + i * (cw + gap), y, cw + (0.3 if gap == 0 else 0), h, c, None, r=0 if gap == 0 else r)
        if labels: s.text(x + i * (cw + gap) + cw / 2, y + h - 2, labels[i], lsize, 'x' if lum(c) > 0.35 else 'w', 'MonoR', 'c')
    if gap == 0: s.unclip()

def hpt(cx, cy, r, h):
    a = math.radians(90 - h); return cx + r * math.cos(a), cy - r * math.sin(a)

def wheel(s, cx, cy, r, inner=0.55, sat=78, light=58, steps=72):
    for i in range(steps):
        h0 = 360 * i / steps; h1 = 360 * (i + 1.2) / steps
        s.pline([(cx, cy), hpt(cx, cy, r, h0), hpt(cx, cy, r, h1)], c=None, fill=hsl(h0, sat, light), close=True)
    if inner: s.circ(cx, cy, r * inner, BG, None)

def lbl(s, x, y, t, c='d', size=4.2, a='c', f='Inter-SemiBold'): s.text(x, y, t, size, c, f, a)

# ================= 5. COLOR MODELS =================
section('Color Models', 'The dimensions a color is described with, and the formats code uses.')

@T('Hue', None, 'The color family itself, an angle from 0 to 360 on the wheel.', 'hsl(240 …) · hue-rotate-90')
def _(s):
    hues = list(range(0, 360, 30))
    strip(s, 6, 20, 108, 20, [hsl(h, 80, 55) for h in hues])
    for i, h in enumerate(hues):
        if i % 2 == 0: lbl(s, 6 + 4.5 + i * 9, 48, f'{h}°', 'd', 3.8, f='MonoR')
    s.pline([(81, 16), (86, 16), (83.5, 19)], c=None, fill='x', close=True); lbl(s, 83.5, 13, '240° blue', 'x', 4)
    lbl(s, 60, 64, 'same saturation and lightness, new hue', 'd', 4.2, f='Inter-Medium')

@T('Saturation', None, 'How intense a color is, from grey (0%) to fully vivid (100%).', 'hsl(243 75% 59%) · saturate-150')
def _(s):
    vals = [0, 15, 30, 45, 60, 75, 90]
    strip(s, 6, 22, 108, 22, [hsl(243, v, 55) for v in vals], [f'{v}' for v in vals], lsize=3.8)
    s.arrow(10, 54, 110, 54, 'a', 0.6, 1.6); lbl(s, 6, 62, 'grey', 'd', 4.2, a='l'); lbl(s, 114, 62, 'vivid', 'a', 4.2, a='r')

@T('Lightness', 'value', 'How close a color is to black (0%) or white (100%).', 'hsl(243 75% 59%) · 3rd value')
def _(s):
    vals = [10, 22, 35, 48, 60, 72, 84, 94]
    strip(s, 6, 22, 108, 22, [hsl(243, 70, v) for v in vals], [f'{v}' for v in vals], lsize=3.8)
    s.arrow(10, 54, 110, 54, 'a', 0.6, 1.6); lbl(s, 6, 62, 'dark', 'd', 4.2, a='l'); lbl(s, 114, 62, 'light', 'a', 4.2, a='r')

@T('Chroma', None, 'Colorfulness measured perceptually, as in OKLCH; 0 is grey.', 'oklch(62% 0.20 265)')
def _(s):
    vals = [0, 0.04, 0.08, 0.12, 0.16, 0.20, 0.24]
    strip(s, 6, 22, 108, 22, [oklch(0.62, v, 265) for v in vals], [f'{v:.2f}'.lstrip('0') if v else '0' for v in vals], lsize=3.8)
    lbl(s, 60, 58, 'L and hue fixed · chroma rises', 'd', 4.2, f='Inter-Medium')

@T('HSL', 'hue · saturation · lightness', 'Color as hue angle, saturation %, and lightness %; easy to tweak.', 'hsl(243 75% 59%)')
def _(s):
    rows = [('H', 243 / 360, [hsl(h, 75, 59) for h in range(0, 361, 60)]), ('S', 0.75, [hsl(243, 0, 59), hsl(243, 100, 59)]), ('L', 0.59, [hsl(243, 75, 0), hsl(243, 75, 59), hsl(243, 75, 100)])]
    for i, (k, t, cols) in enumerate(rows):
        y = 16 + i * 16
        lbl(s, 8, y + 4, k, 'x', 5, f='Inter-Bold')
        lin(s, 15, y, 62, 6, cols, r=3)
        s.circ(15 + 62 * t, y + 3, 3.4, 'w', 'x', 0.7)
    sw(s, 86, 14, 28, 36, hsl(243, 75, 59), r=4)
    lbl(s, 100, 58, '243 75% 59%', 'x', 3.8, f='MonoR')

@T('OKLCH', 'perceptual color', 'Lightness, chroma, hue tuned to human vision, so equal L looks equally bright.', 'oklch(70% 0.15 145)')
def _(s):
    hues = [25, 70, 110, 150, 200, 250, 300]
    lbl(s, 6, 15, 'HSL  L = 50%', 'd', 4.2, a='l', f='MonoR')
    strip(s, 6, 18, 108, 16, [hsl(h, 90, 50) for h in [0, 50, 90, 140, 190, 240, 290]])
    lbl(s, 6, 45, 'OKLCH  L = 70%', 'a', 4.2, a='l', f='MonoR')
    strip(s, 6, 48, 108, 16, [oklch(0.70, 0.14, h) for h in hues])
    lbl(s, 114, 74, 'even brightness', 'a', 4, a='r')

@T('Hex & RGB', None, 'Red, green, blue channels 0–255, written as #RRGGBB or rgb().', 'bg-[#4F46E5] · rgb(79 70 229)')
def _(s):
    sw(s, 6, 12, 40, 46, '#4F46E5', r=4); lbl(s, 26, 66, '#4F46E5', 'x', 4.6, f='Mono')
    for i, (k, v, c) in enumerate((('R', 79, '#EF4444'), ('G', 70, '#22C55E'), ('B', 229, '#3B82F6'))):
        y = 18 + i * 14
        lbl(s, 54, y + 4, k, 'x', 4.6, a='l', f='Inter-Bold')
        s.rect(61, y, 44, 5, 'l', None, r=2.5); s.rect(61, y, 44 * v / 255, 5, c, None, r=2.5)
        lbl(s, 114, y + 4.4, str(v), 'd', 4, a='r', f='MonoR')
    lbl(s, 84, 66, '4F · 46 · E5', 'd', 4, f='MonoR')

@T('Color wheel', None, 'Hues arranged in a circle; the map behind every harmony rule.')
def _(s):
    wheel(s, 60, 39, 30, inner=0.45)
    for h, t in ((0, 'red'), (120, 'green'), (240, 'blue')):
        x, y = hpt(60, 39, 36.5, h); lbl(s, x, y + 1.5, t, 'x', 4)

def _row_mix(s, base, target, labels, name):
    cols = [mix(base, target, t) for t in (0, .2, .4, .6, .8)]
    sw(s, 6, 14, 30, 40, base, r=3); lbl(s, 21, 62, 'base', 'x', 4.2)
    s.arrow(39, 34, 45, 34, 'a', 0.6, 1.4)
    strip(s, 48, 14, 66, 40, cols, labels, lsize=3.6)
    lbl(s, 81, 62, name, 'a', 4.2)
@T('Tint', None, 'A color mixed with white; lighter and softer.', 'color-mix(…, white 40%)')
def _(s): _row_mix(s, '#4F46E5', '#FFFFFF', ['0', '20', '40', '60', '80'], '+ white')
@T('Shade', None, 'A color mixed with black; deeper and heavier.', 'color-mix(…, black 40%)')
def _(s): _row_mix(s, '#4F46E5', '#000000', ['0', '20', '40', '60', '80'], '+ black')
@T('Tone', None, 'A color mixed with grey; calmer and more muted.', 'color-mix(…, gray 40%)')
def _(s): _row_mix(s, '#4F46E5', '#8E8E8E', ['0', '20', '40', '60', '80'], '+ grey')

@T('Warm vs cool', 'color temperature', 'Reds, oranges, yellows feel warm; blues, greens, violets feel cool.')
def _(s):
    strip(s, 6, 14, 108, 20, [oklch(0.66, 0.17, h) for h in (20, 40, 60, 80, 95)]); lbl(s, 6, 42, 'warm · energetic, close', 'x', 4.2, a='l')
    strip(s, 6, 48, 108, 20, [oklch(0.62, 0.14, h) for h in (165, 200, 235, 265, 295)]); lbl(s, 6, 76, 'cool · calm, distant', 'x', 4.2, a='l')

@T('Perceptual lightness', 'luminance', 'How bright a color looks; yellow beats blue at equal HSL L.', 'oklch L · relative luminance')
def _(s):
    cols = [hsl(60, 100, 50), hsl(120, 100, 40), hsl(0, 100, 50), hsl(240, 100, 50)]
    strip(s, 6, 12, 108, 22, cols, gap=3, r=2.5)
    greys = []
    for c in cols:
        L = lum(c) ** (1 / 2.2); g = '#%02X%02X%02X' % ((round(L * 255),) * 3); greys.append(g)
    strip(s, 6, 40, 108, 22, greys, gap=3, r=2.5)
    lbl(s, 60, 72, 'same HSL L=50% · as greyscale below', 'd', 4, f='Inter-Medium')

@T('Wide gamut', 'Display P3', 'Color spaces beyond sRGB with more vivid reds and greens on modern screens.', 'color(display-p3 1 0 0)')
def _(s):
    pts = [(28, 70), (14, 46), (16, 26), (28, 10), (40, 6), (52, 12), (78, 40), (98, 66)]
    s.pline(pts + [(28, 70)], c='m', fill='l', lw=0.5, close=True)
    p3 = [(91, 63), (38, 9), (27, 70)]; srgb = [(84, 60), (44, 22), (30, 66)]
    s.pline(p3, c='a', lw=0.9, close=True); s.pline(srgb, c='x', lw=0.7, dash=1.2, close=True)
    lbl(s, 70, 30, 'Display P3', 'a', 4.4, a='l'); lbl(s, 52, 56, 'sRGB', 'x', 4.4)
    sw(s, 96, 12, 18, 12, '#FF0000', r=2); sw(s, 96, 28, 18, 12, '#00FF00', r=2)
    lbl(s, 105, 48, 'P3 edges', 'd', 3.6)

@T('Alpha', 'opacity · transparency', 'Transparency channel; 0 is invisible, 1 is solid.', 'bg-black/50 · rgb(0 0 0 / .5)')
def _(s):
    s.clip(6, 10, 108, 44, 3)
    for i in range(27):
        for j in range(11):
            if (i + j) % 2 == 0: s.rect(6 + i * 4, 10 + j * 4, 4, 4, '#E5E7EB', None, r=0)
            else: s.rect(6 + i * 4, 10 + j * 4, 4, 4, '#FFFFFF', None, r=0)
    s.unclip()
    for i, a in enumerate((1, .75, .5, .25)):
        s.rect(10 + i * 26, 16, 22, 32, '#4F46E5', None, r=3, alpha=a)
        lbl(s, 21 + i * 26, 62, f'/{int(a*100)}', 'x', 4.4, f='MonoR')

@T('color-mix()', 'color mixing', 'CSS function blending two colors in a chosen color space.', 'color-mix(in oklch, A 50%, B)')
def _(s):
    a, b = '#4F46E5', '#F59E0B'
    s.circ(20, 34, 13, a, None); lbl(s, 39, 37.5, '+', 'd', 9, f='Inter-Bold'); s.circ(58, 34, 13, b, None)
    lbl(s, 77, 37, '=', 'd', 9, f='Inter-Bold')
    s.circ(98, 34, 13, oklch(0.66, 0.12, 330), None)
    lbl(s, 20, 58, 'indigo', 'd', 4); lbl(s, 58, 58, 'amber', 'd', 4); lbl(s, 98, 58, '50 / 50', 'a', 4)

# ================= 6. PALETTES & HARMONY =================
section('Palettes & Harmony', 'Ways to pick colors that belong together, and palette moods.')

def harmony(s, hues, labels=None, light=58):
    wheel(s, 30, 39, 26, inner=0.5, sat=70, light=light)
    pts = [hpt(30, 39, 19.5, h) for h in hues]
    if len(pts) > 2: s.pline(pts + [pts[0]], c='x', lw=0.6)
    elif len(pts) == 2: s.line(*pts[0], *pts[1], 'x', 0.6)
    for p in pts: s.circ(p[0], p[1], 3, 'w', 'x', 0.8)
    cols = [oklch(0.64, 0.16, (h + 25) % 360) if False else hsl(h, 72, 55) for h in hues]
    n = len(cols); hh = min(13, (60 - 3 * (n - 1)) / n)
    for i, c in enumerate(cols):
        y = 39 - (n * hh + (n - 1) * 3) / 2 + i * (hh + 3)
        sw(s, 64, y, 50, hh, c, r=2.5, label=f'{hues[i]}°', size=3.8)

@T('Monochromatic', None, 'One hue in several lightness and saturation steps.', 'blue-200 · blue-500 · blue-800')
def _(s):
    wheel(s, 30, 39, 26, inner=0.5, sat=70); p = hpt(30, 39, 19.5, 243); s.circ(p[0], p[1], 3, 'w', 'x', 0.8)
    for i, st in enumerate((200, 400, 600, 800)):
        sw(s, 64, 12 + i * 14, 50, 12, scale(268, st), r=2.5, label=str(st), size=3.8)
@T('Analogous', None, 'Neighboring hues on the wheel; harmonious and low tension.', 'hue ±30°')
def _(s): harmony(s, [200, 230, 260])
@T('Complementary', None, 'Opposite hues; maximum contrast, great for a single accent.', 'hue + 180°')
def _(s): harmony(s, [243, 63])
@T('Split-complementary', None, 'A base hue plus the two neighbors of its opposite.', 'hue + 150° · + 210°')
def _(s): harmony(s, [243, 33, 93])
@T('Triadic', None, 'Three hues spaced evenly at 120°; lively and balanced.', 'hue + 120° · + 240°')
def _(s): harmony(s, [243, 3, 123])
@T('Tetradic', 'square · rectangle', 'Four hues in two complementary pairs; rich, hard to balance.', 'hue + 90° · 180° · 270°')
def _(s): harmony(s, [243, 333, 63, 153])

@T('Grey ramp', 'neutral scale', 'Pure greys from near-white to near-black for text, borders, surfaces.', 'gray-50 … gray-950')
def _(s):
    steps = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
    strip(s, 4, 18, 112, 26, [oklch(SCALE_L[k], 0, 0) for k in steps])
    for i, k in enumerate(steps):
        if i % 2 == 0: lbl(s, 4 + 112 / 11 * (i + 0.5), 52, str(k), 'd', 3.6, f='MonoR')
    lbl(s, 60, 66, 'text · borders · surfaces', 'd', 4.2, f='Inter-Medium')

@T('Tinted neutrals', 'warm / cool greys', 'Greys with a hint of hue, like slate (blue) or stone (warm).', 'slate · zinc · stone')
def _(s):
    for i, (n, h, c) in enumerate((('slate', 255, 0.025), ('zinc', 285, 0.006), ('stone', 60, 0.012))):
        y = 10 + i * 20
        strip(s, 26, y, 88, 15, [oklch(SCALE_L[k], c * (1.4 if k > 400 else 1), h) for k in (100, 300, 500, 700, 900)])
        lbl(s, 22, y + 10, n, 'x', 4.4, a='r', f='Inter-SemiBold')

@T('Color scale', '50–950 ramp', 'Eleven numbered steps of one hue; 500 is the base.', 'blue-50 … blue-950')
def _(s):
    steps = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
    cols = [scale(262, k) for k in steps]
    strip(s, 4, 18, 112, 28, cols)
    for i, k in enumerate(steps):
        lbl(s, 4 + 112 / 11 * (i + 0.5), 54, str(k), 'a' if k == 500 else 'd', 3.3, f='MonoR')
    s.rect(4 + 112 / 11 * 5, 16, 112 / 11, 32, None, 'x', r=1, lw=0.7)
    lbl(s, 60, 68, 'light → dark, 500 = base', 'd', 4.2, f='Inter-Medium')

@T('Brand color', None, 'The signature hue tied to identity, used for logo and key actions.', '--brand: #4F46E5')
def _(s):
    s.rect(8, 12, 30, 30, '#4F46E5', None, r=8); lbl(s, 23, 32, 'L', 'w', 16, f='Inter-Black')
    lbl(s, 8, 56, 'Lumen', 'x', 7, a='l', f='Inter-Bold'); lbl(s, 8, 64, '#4F46E5', 'd', 4, a='l', f='MonoR')
    s.rect(48, 12, 66, 52, 'w', 'l', r=3, lw=0.5)
    s.bar(54, 21, 34, 'k', 3.4); s.bar(54, 30, 50, 'm', 2.2); s.bar(54, 36, 42, 'm', 2.2)
    s.btn(54, 46, 30, 9, 'Get started', size=3.8)

@T('Brand roles', 'primary · secondary · accent', 'Ranked brand colors: main action, supporting action, highlight.', 'bg-primary · bg-accent')
def _(s):
    s.rect(8, 10, 104, 58, 'w', 'l', r=3, lw=0.5)
    s.rect(14, 20, 30, 10, '#4F46E5', None, r=3); lbl(s, 29, 26.6, 'Save', 'w', 4.4)
    s.rect(48, 20, 30, 10, '#E0E7FF', None, r=3); lbl(s, 63, 26.6, 'Preview', '#3730A3', 4.4)
    s.rect(82, 21, 24, 8, '#F59E0B', None, r=4); lbl(s, 94, 26.4, 'New', 'x', 4.2)
    for i, (t, c) in enumerate((('primary', '#4F46E5'), ('secondary', '#E0E7FF'), ('accent', '#F59E0B'))):
        sw(s, 14 + i * 32, 40, 28, 12, c, r=2.5); lbl(s, 28 + i * 32, 60, t, 'd', 3.8, f='MonoR')

@T('60-30-10 rule', None, '60% neutral, 30% secondary, 10% accent for balance.', '60 · 30 · 10 split')
def _(s):
    s.clip(6, 12, 108, 14, 3); s.rect(6, 12, 64.8, 14, '#F1F5F9', None, r=0); s.rect(70.8, 12, 32.4, 14, '#334155', None, r=0); s.rect(103.2, 12, 10.8, 14, '#F97316', None, r=0); s.unclip()
    lbl(s, 38, 21, '60%', 'x', 4.4, f='MonoR'); lbl(s, 87, 21, '30%', 'w', 4.4, f='MonoR'); lbl(s, 108.6, 21, '10', 'w', 3.6, f='MonoR')
    s.rect(6, 32, 108, 38, '#F1F5F9', None, r=3); s.rect(6, 32, 30, 38, '#334155', None, r=3); s.rect(30, 32, 6, 38, '#334155', None, r=0)
    for i in range(3): s.bar(11, 41 + i * 7, 18, '#94A3B8', 2.4)
    s.bar(44, 42, 40, 'k', 3.2); s.bar(44, 50, 60, 'm', 2.2); s.btn(44, 57, 22, 8, None); s.rect(44, 57, 22, 8, '#F97316', None, r=2.4)

def _mood_strip(s, cols, card_bg, ink, acc):
    strip(s, 6, 10, 108, 24, cols, gap=2, r=2.5)
    s.rect(6, 40, 108, 30, card_bg, None, r=3)
    s.bar(12, 49, 40, ink, 3.6); s.bar(12, 57, 60, mix(ink, card_bg, 0.45), 2.2)
    s.rect(84, 50, 24, 10, acc, None, r=5)
@T('Pastel', None, 'High-lightness, low-chroma colors; soft, gentle, friendly.', 'oklch(90% 0.06 h)')
def _(s): _mood_strip(s, [oklch(0.9, 0.06, h) for h in (10, 70, 140, 220, 300)], oklch(0.95, 0.03, 300), '#4B5563', oklch(0.86, 0.08, 140))
@T('Muted', 'desaturated', 'Low-chroma, mid-lightness colors; calm, sophisticated, quiet.', 'oklch(62% 0.05 h)')
def _(s): _mood_strip(s, [oklch(0.62, 0.05, h) for h in (30, 90, 150, 220, 290)], oklch(0.93, 0.012, 90), '#3F3F46', oklch(0.58, 0.06, 220))
@T('Vibrant', 'saturated', 'High-chroma colors at full strength; loud, energetic, playful.', 'oklch(65% 0.25 h)')
def _(s): _mood_strip(s, [oklch(0.65, 0.26, h) for h in (20, 70, 150, 260, 330)], '#111827', '#F9FAFB', oklch(0.72, 0.2, 150))
@T('Earth tones', None, 'Browns, terracotta, olive, and sand drawn from nature.', 'terracotta · olive · sand')
def _(s): _mood_strip(s, ['#9A4F2E', '#C27C4E', '#D9C3A0', '#6B7045', '#4A3B2F'], '#F3ECE0', '#3D2E22', '#9A4F2E')

# ================= 7. COLOR ROLES & TOKENS =================
section('Color Roles & Tokens', 'Named jobs for colors, so themes swap values, not code.')

@T('Design tokens', None, 'Named variables holding design values, shared by design and code.', '--color-primary: #4F46E5')
def _(s):
    rows = [('--primary', '#4F46E5'), ('--background', '#FFFFFF'), ('--foreground', '#0F172A'), ('--muted', '#F1F5F9'), ('--border', '#E2E8F0')]
    s.rect(6, 8, 108, 62, 'w', 'l', r=3, lw=0.5)
    for i, (n, c) in enumerate(rows):
        y = 12 + i * 11.4
        sw(s, 11, y, 9, 8, c, r=2, stroke='#CBD5E1'); lbl(s, 24, y + 6, n, 'x', 4.6, a='l', f='MonoR'); lbl(s, 109, y + 6, c, 'd', 4.2, a='r', f='MonoR')

@T('Primitive vs semantic', 'global vs alias tokens', 'Raw palette values vs role names that point to them.', '--primary: var(--blue-600)')
def _(s):
    s.rect(4, 22, 32, 22, 'w', 'l', r=3, lw=0.5); sw(s, 8, 26, 24, 8, '#4F46E5', r=2); lbl(s, 20, 40.5, 'indigo-600', 'x', 3.6, f='MonoR')
    s.arrow(38, 33, 46, 33, 'a', 0.6, 1.4)
    s.rect(48, 22, 30, 22, 'w', 'a', r=3, lw=0.6); lbl(s, 63, 31, 'primary', 'a', 4.6, f='MonoR'); lbl(s, 63, 39, 'semantic', 'd', 3.4)
    s.arrow(80, 33, 88, 33, 'a', 0.6, 1.4)
    s.rect(90, 27, 26, 12, '#4F46E5', None, r=3); lbl(s, 103, 34.6, 'Button', 'w', 4.2)
    lbl(s, 20, 54, 'primitive', 'd', 4); lbl(s, 103, 54, 'component', 'd', 4)

@T('Background & foreground', None, 'The page color and the default text color on top of it.', 'bg-background text-foreground')
def _(s):
    for i, (bg, fg, t) in enumerate((('#FFFFFF', '#0F172A', 'light'), ('#0B1120', '#E2E8F0', 'dark'))):
        x = 6 + i * 56
        s.rect(x, 10, 52, 50, bg, '#E2E8F0', r=3, lw=0.5)
        lbl(s, x + 6, 24, 'Aa', fg, 10, a='l', f='Inter-Bold'); s.bar(x + 6, 32, 38, fg, 2.4); s.bar(x + 6, 38, 30, fg, 2.4)
        lbl(s, x + 26, 68, t, 'd', 4.2)

@T('Surface', 'card · popover', 'Containers that sit on the background, like cards, sheets, and menus.', 'bg-card · bg-popover')
def _(s):
    s.rect(4, 6, 112, 66, '#F1F5F9', None, r=3); lbl(s, 9, 13, 'background', '#64748B', 3.6, a='l', f='MonoR')
    s.shadow(14, 18, 60, 46, r=3, lvl=1); s.rect(14, 18, 60, 46, 'w', '#E2E8F0', r=3, lw=0.5)
    lbl(s, 19, 26, 'card', 'a', 3.8, a='l', f='MonoR'); s.bar(19, 33, 36, 'k', 3); s.bar(19, 40, 46, 'm', 2.2); s.bar(19, 45, 40, 'm', 2.2)
    s.shadow(66, 30, 42, 30, r=3, lvl=2); s.rect(66, 30, 42, 30, 'w', '#E2E8F0', r=3, lw=0.5); lbl(s, 70, 37, 'popover', 'a', 3.6, a='l', f='MonoR')
    for i in range(3): s.bar(70, 43 + i * 5.4, 28, 'm', 2.2)

@T('Surface elevation', 'layers', 'Raised layers get lighter in dark mode, or more shadow in light.', 'surface-1 · surface-2 · surface-3')
def _(s):
    s.rect(4, 6, 112, 66, '#0B1120', None, r=3)
    for i, c in enumerate(('#111827', '#1F2937', '#374151')):
        x = 12 + i * 10; y = 14 + i * 10
        s.rect(x, y, 78 - i * 4, 48 - i * 10, c, None, r=3)
        lbl(s, x + 4, y + 7, f'surface-{i+1}', '#CBD5E1', 3.8, a='l', f='MonoR')

@T('Muted', 'subtle', 'Low-emphasis fill and text for secondary info and quiet areas.', 'bg-muted text-muted-foreground')
def _(s):
    s.rect(8, 10, 104, 58, 'w', '#E2E8F0', r=3, lw=0.5)
    lbl(s, 14, 22, 'Order #2048', '#0F172A', 6, a='l', f='Inter-Bold'); lbl(s, 14, 30, 'Placed 3 days ago', '#64748B', 4.6, a='l', f='Inter-Regular')
    s.rect(14, 38, 92, 22, '#F1F5F9', None, r=2.5)
    lbl(s, 19, 47, 'Notes', '#64748B', 4.4, a='l', f='Inter-SemiBold'); lbl(s, 19, 55, 'Leave at the side door.', '#64748B', 4.4, a='l', f='Inter-Regular')

@T('On-color', 'foreground pair', 'Text color guaranteed readable on a given fill, like on-primary.', 'text-primary-foreground')
def _(s):
    pairs = [('#4F46E5', '#FFFFFF', 'primary'), ('#FDE047', '#422006', 'warning'), ('#DC2626', '#FFFFFF', 'danger')]
    for i, (bg, fg, n) in enumerate(pairs):
        y = 10 + i * 20
        s.rect(10, y, 58, 15, bg, None, r=3); lbl(s, 39, y + 9.6, 'Aa  Continue', fg, 5, f='Inter-SemiBold')
        lbl(s, 74, y + 6.6, n, 'x', 4.2, a='l', f='MonoR'); lbl(s, 74, y + 12.6, f'{contrast(bg, fg):.1f}:1', 'd', 3.8, a='l', f='MonoR')

@T('Border', 'divider', 'Hairline color for card edges, dividers, and table rules.', 'border-border · divide-y')
def _(s):
    s.rect(10, 8, 100, 62, 'w', '#CBD5E1', r=3, lw=0.6)
    for i in range(3):
        y = 8 + 62 / 4 * (i + 1); s.line(10, y, 110, y, '#E2E8F0', 0.6)
    for i in range(4):
        y = 8 + 62 / 4 * i + 9.6; s.bar(16, y - 2, 36, 'k', 2.6); s.bar(80, y - 2, 24, 'm', 2.6)
    lbl(s, 108, 76, 'border token = hairline', 'a', 3.8, a='r', f='Inter-Medium')

@T('Input', 'field border', 'Border color for form controls, often a step darker than border.', 'border-input')
def _(s):
    lbl(s, 12, 18, 'Name', 'x', 4.8, a='l', f='Inter-SemiBold'); s.rect(12, 21, 96, 12, 'w', '#94A3B8', r=2.5, lw=0.7); lbl(s, 16, 29, 'Ada Lovelace', 'x', 4.8, a='l', f='Inter-Regular')
    lbl(s, 12, 45, 'Company', 'x', 4.8, a='l', f='Inter-SemiBold'); s.rect(12, 48, 96, 12, 'w', '#94A3B8', r=2.5, lw=0.7); lbl(s, 16, 56, 'Optional', '#94A3B8', 4.8, a='l', f='Inter-Regular')

@T('Ring', 'focus ring', 'Outline color shown around a focused control for keyboard users.', 'ring-2 ring-ring ring-offset-2')
def _(s):
    s.rect(10, 18, 100, 16, None, '#818CF8', r=4.5, lw=1.8)
    s.rect(12.4, 20.4, 95.2, 11.2, 'w', '#4F46E5', r=3, lw=0.6); lbl(s, 16, 28, 'you@site.com', 'x', 4.8, a='l', f='Inter-Regular'); s.line(16.6 + tw(s, 'you@site.com', 'Inter-Regular', 4.8), 22.6, 16.6 + tw(s, 'you@site.com', 'Inter-Regular', 4.8), 29.6, 'x', 0.5)
    s.rect(36, 44, 48, 16, None, '#818CF8', r=5.5, lw=1.8); s.rect(38.4, 46.4, 43.2, 11.2, '#4F46E5', None, r=3.4); lbl(s, 60, 53.6, 'Subscribe', 'w', 4.6)
    lbl(s, 60, 72, 'Tab focus shows the ring', 'd', 4, f='Inter-Medium')

def alert(s, bg, bd, fg, title, body, icon):
    s.rect(6, 14, 108, 34, bg, bd, r=3, lw=0.6)
    s.circ(16, 25, 4.4, fg, None); lbl(s, 16, 27, icon, 'w', 5.6, f='Inter-Bold')
    lbl(s, 25, 27, title, fg, 5.6, a='l', f='Inter-Bold'); lbl(s, 25, 38, body, mix(fg, '#000000', 0.15), 4.6, a='l', f='Inter-Regular')
    for i, c in enumerate((bg, bd, fg)): sw(s, 30 + i * 22, 56, 18, 10, c, r=2, stroke='#E5E7EB')
    for i, t in enumerate(('bg', 'border', 'text')): lbl(s, 39 + i * 22, 72, t, 'd', 3.6, f='MonoR')
@T('Success', 'positive', 'Green role for completed, saved, or healthy states.', 'bg-green-50 text-green-700')
def _(s): alert(s, '#F0FDF4', '#86EFAC', '#15803D', 'Payment received', 'Your receipt is on its way.', '\u2713')
@T('Warning', 'caution', 'Amber role for risky, pending, or needs-attention states.', 'bg-amber-50 text-amber-800')
def _(s): alert(s, '#FFFBEB', '#FCD34D', '#B45309', 'Storage almost full', 'You have used 92% of 10 GB.', '!')
@T('Danger', 'destructive · error', 'Red role for errors and destructive actions like delete.', 'bg-destructive text-white')
def _(s): alert(s, '#FEF2F2', '#FCA5A5', '#B91C1C', 'Card declined', 'Try another payment method.', '!')
@T('Info', 'neutral notice', 'Blue role for tips, notices, and neutral system messages.', 'bg-blue-50 text-blue-700')
def _(s): alert(s, '#EFF6FF', '#93C5FD', '#1D4ED8', 'New version ready', 'Refresh to get the update.', 'i')

@T('Chart palette', 'categorical colors', 'Distinct, equally weighted hues for data series in charts.', '--chart-1 … --chart-5')
def _(s):
    cols = [oklch(0.62, 0.17, h) for h in (265, 165, 60, 20, 310)]
    s.line(10, 60, 112, 60, 'm', 0.5)
    hs = [[24, 16, 30, 12, 20], [30, 22, 36, 18, 26], [18, 28, 24, 22, 14], [36, 30, 42, 26, 32]]
    for g, grp in enumerate(hs):
        for k, hv in enumerate(grp):
            s.rect(12 + g * 25.5 + k * 4.4, 60 - hv, 3.8, hv, cols[k], None, r=0.6)
    for i, c in enumerate(cols): s.circ(16 + i * 20, 70, 2.2, c, None); lbl(s, 20 + i * 20, 71.5, f'{i+1}', 'd', 3.6, a='l', f='MonoR')

@T('Selection & highlight', 'mark', 'Background for selected text or highlighted search matches.', 'selection:bg-yellow-200 · <mark>')
def _(s):
    lines = ['Search results highlight', 'the matching words, and', 'selected text uses its', 'own token too.']
    for i, t in enumerate(lines):
        y = 20 + i * 10
        if i == 0:
            x0 = 8 + tw(s, 'Search results ', 'Inter-Regular', 6.4); s.rect(x0 - 0.6, y - 5.6, tw(s, 'highlight', 'Inter-Regular', 6.4) + 1.2, 7.6, '#FDE68A', None, r=1)
        if i == 2:
            x0 = 8; s.rect(x0 - 0.6, y - 5.6, tw(s, 'selected text', 'Inter-Regular', 6.4) + 1.2, 7.6, '#C7D2FE', None, r=0.5)
        lbl(s, 8, y, t, 'x', 6.4, a='l', f='Inter-Regular')
