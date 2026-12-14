import math
from tkit import *
from colorx import *
from tc1 import section, T
from tc2 import strip, lbl, BG

def cb_deut(hx):
    # Machado 2009 deuteranopia (severity 1.0) in linear RGB
    v = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin_ = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    M = [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]
    o = [max(0, min(1, sum(M[r][k] * lin_[k] for k in range(3)))) for r in range(3)]
    o = [12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055 for x in o]
    return '#%02X%02X%02X' % tuple(round(x * 255) for x in o)

def badge(s, x, y, ok, size=3.2):
    s.circ(x, y, size, '#16A34A' if ok else '#DC2626', None)
    if ok: s.check(x, y + 0.2, size * 0.5, 'w', 0.7)
    else: s.xm(x, y, size * 0.4, 'w', 0.7)

# ================= 8. CONTRAST, THEMES & EFFECTS =================
section('Contrast, Themes & Effects', 'Readability rules, light and dark themes, gradients, and blends.')

@T('Contrast ratio', None, 'Luminance ratio between text and background, from 1:1 to 21:1.', 'WCAG · 4.5:1 body · 3:1 large')
def _(s):
    for i, fg in enumerate(('#B0B5BE', '#6B7280', '#111827')):
        y = 10 + i * 20
        s.rect(8, y, 104, 16, 'w', '#E5E7EB', r=2.5, lw=0.5)
        lbl(s, 13, y + 10.4, 'Readable text', fg, 6.4, a='l', f='Inter-SemiBold')
        lbl(s, 98, y + 10, f'{contrast(fg, "#FFFFFF"):.1f}:1', 'x', 4.6, a='r', f='Mono'); badge(s, 105, y + 8.4, contrast(fg, '#FFFFFF') >= 4.5)

@T('WCAG AA', None, 'Accessibility baseline: 4.5:1 for body text, 3:1 for large text and UI.', '4.5:1 text · 3:1 large & icons')
def _(s):
    rows = [('#767676', 'Body text 16px', 6, 4.5), ('#949494', 'Large 24px', 8.6, 3.0), ('#A3A3A3', 'Body text 16px', 6, 4.5)]
    for i, (fg, t, sz, need) in enumerate(rows):
        y = 10 + i * 20; r = contrast(fg, '#FFFFFF')
        s.rect(6, y, 108, 16, 'w', '#E5E7EB', r=2.5, lw=0.5)
        lbl(s, 10, y + 10.8, t, fg, sz, a='l', f='Inter-SemiBold')
        lbl(s, 99, y + 10, f'{r:.1f}', 'x', 4.4, a='r', f='Mono'); badge(s, 106, y + 8.2, r >= need)

@T('WCAG AAA', None, 'Enhanced level: 7:1 for body text and 4.5:1 for large text.', '7:1 text · 4.5:1 large')
def _(s):
    rows = [('#595959', 'Body text 16px', 6, 7), ('#333333', 'Body text 16px', 6, 7), ('#767676', 'Large 24px', 8.6, 4.5)]
    for i, (fg, t, sz, need) in enumerate(rows):
        y = 10 + i * 20; r = contrast(fg, '#FFFFFF')
        s.rect(6, y, 108, 16, 'w', '#E5E7EB', r=2.5, lw=0.5)
        lbl(s, 10, y + 10.8, t, fg, sz, a='l', f='Inter-SemiBold')
        lbl(s, 99, y + 10, f'{r:.1f}', 'x', 4.4, a='r', f='Mono'); badge(s, 106, y + 8.2, r >= need)

@T('Color-blind safe', 'CVD-friendly', 'Colors that stay distinct for color-blind users.', 'blue + orange · add icons/labels')
def _(s):
    pairs = [('#D7263D', '#3BA55C', 'red / green'), ('#2563EB', '#F59E0B', 'blue / orange')]
    lbl(s, 48, 11, 'normal', 'd', 3.8, f='MonoR'); lbl(s, 92, 11, 'deuteranopia', 'd', 3.8, f='MonoR')
    for i, (a, b, n) in enumerate(pairs):
        y = 16 + i * 26
        lbl(s, 6, y + 11, n, 'x', 4.2, a='l', f='Inter-SemiBold')
        s.rect(34, y, 13, 18, a, None, r=2); s.rect(49, y, 13, 18, b, None, r=2)
        s.rect(78, y, 13, 18, cb_deut(a), None, r=2); s.rect(93, y, 13, 18, cb_deut(b), None, r=2)
        badge(s, 112, y + 9, i == 1)

@T('Dark mode', 'dark theme', 'Light text on dark surfaces, swapped by system setting or toggle.', 'dark:bg-slate-900 dark:text-white')
def _(s):
    for i, (bg, card, ink, sub) in enumerate((('#F1F5F9', '#FFFFFF', '#0F172A', '#CBD5E1'), ('#0B1120', '#1E293B', '#F1F5F9', '#475569'))):
        x = 6 + i * 56
        s.rect(x, 8, 52, 60, bg, '#E2E8F0' if i == 0 else None, r=3, lw=0.5)
        s.rect(x + 5, 15, 42, 34, card, None, r=2.5)
        lbl(s, x + 9, 25, 'Settings', ink, 5.6, a='l', f='Inter-Bold'); s.bar(x + 9, 30, 30, sub, 2.2); s.bar(x + 9, 35, 24, sub, 2.2)
        s.rect(x + 35, 39, 9, 5, '#4F46E5' if i else sub, None, r=2.5); s.circ(x + 41.5 if i else x + 37.5, 41.5, 2, 'w', None)
        lbl(s, x + 26, 60, ['light', 'dark'][i], ink, 4.4, f='Inter-SemiBold')

@T('Theme tokens', 'light / dark values', 'One token name, a different value per theme.', '.dark { --background: … }')
def _(s):
    rows = [('--background', '#FFFFFF', '#0B1120'), ('--foreground', '#0F172A', '#F1F5F9'), ('--card', '#F8FAFC', '#1E293B'), ('--primary', '#4F46E5', '#818CF8')]
    lbl(s, 72, 12, 'light', 'd', 3.8, f='MonoR'); lbl(s, 98, 12, 'dark', 'd', 3.8, f='MonoR')
    for i, (n, a, b) in enumerate(rows):
        y = 16 + i * 13
        lbl(s, 6, y + 7, n, 'x', 4.6, a='l', f='MonoR')
        s.rect(62, y, 20, 10, a, '#CBD5E1', r=2, lw=0.4); s.rect(88, y, 20, 10, b, None, r=2)

@T('Forced colors', 'high contrast mode', 'OS mode that replaces your palette with a few system colors.', '@media (forced-colors: active)')
def _(s):
    s.rect(6, 8, 108, 62, '#000000', None, r=3)
    lbl(s, 12, 20, 'Account', '#FFFFFF', 6, a='l', f='Inter-Bold')
    lbl(s, 12, 30, 'Visit the help center', '#FFFF00', 5, a='l', f='Inter-Medium'); s.line(12, 31.4, 12 + tw(s, 'Visit the help center', 'Inter-Medium', 5), 31.4, '#FFFF00', 0.5)
    s.rect(12, 38, 60, 11, '#000000', '#FFFFFF', r=1.5, lw=0.7); lbl(s, 15, 45.4, 'Search', '#FFFFFF', 4.6, a='l', f='Inter-Regular')
    s.rect(12, 54, 34, 10, '#000000', '#00FFFF', r=1.5, lw=0.9); lbl(s, 29, 60.6, 'Save', '#00FFFF', 4.8, f='Inter-SemiBold')
    lbl(s, 108, 66, 'Canvas · LinkText · ButtonText', '#9CA3AF', 3.2, a='r', f='MonoR')

@T('Linear gradient', None, 'Colors blending along a straight line at a chosen angle.', 'linear-gradient(90deg, A, B)')
def _(s):
    lin(s, 8, 10, 104, 40, ['#6366F1', '#EC4899'], r=4, angle=0)
    s.arrow(16, 30, 104, 30, 'w', 0.8, 2)
    lbl(s, 12, 62, 'from-indigo-500', 'd', 4, a='l', f='MonoR'); lbl(s, 108, 62, 'to-pink-500', 'd', 4, a='r', f='MonoR')

@T('Radial gradient', None, 'Colors radiating outward from a center point in a circle or ellipse.', 'radial-gradient(circle, A, B)')
def _(s):
    rad(s, 8, 8, 104, 50, ['#FDE68A', '#F97316', '#7C2D12'], r=4, cx=60, cy=33, rr=46)
    lbl(s, 60, 68, 'center → edge', 'd', 4.2, f='Inter-Medium')

@T('Conic gradient', None, 'Colors sweeping around a center like clock hands; pie charts and rings.', 'conic-gradient(from 0deg, …)')
def _(s):
    conic(s, 34, 38, 26, ['#6366F1', '#06B6D4', '#22C55E', '#EAB308', '#EF4444', '#6366F1'])
    conic(s, 90, 38, 22, ['#4F46E5', '#A5B4FC'], steps=90); s.circ(90, 38, 14, BG, None)
    lbl(s, 90, 41, '72%', 'x', 6.4, f='Inter-Bold')

@T('Mesh gradient', 'aurora · blob gradient', 'Several soft color blobs blended freely across a surface.', 'layered radial-gradient()s')
def _(s):
    s.clip(6, 6, 108, 64, 5)
    s.rect(6, 6, 108, 64, '#FDF2F8', None, r=0)
    for (cx, cy, r, c) in ((24, 20, 34, '#A78BFA'), (96, 22, 34, '#38BDF8'), (70, 66, 34, '#F472B6'), (20, 68, 26, '#FBBF24')):
        blob(s, cx, cy, r, c, alpha=0.09, n=14)
    s.unclip()
    lbl(s, 60, 42, 'Aurora', 'w', 13, f='Inter-Bold')

@T('Gradient text', None, 'Text filled with a gradient by clipping the background to the glyphs.', 'bg-clip-text text-transparent')
def _(s):
    cv = s.c; cv.saveState()
    word = 'Gradient'; sz = 21; x = 60 - tw(s, word, 'Inter-Black', sz) / 2
    t = cv.beginText(); t.setTextRenderMode(7); t.setFont('Inter-Black', s.d(sz)); t.setTextOrigin(s.X(x), s.Y(46)); t.textOut(word); cv.drawText(t)
    cv.linearGradient(s.X(x), 0, s.X(120 - x), 0, [C('#4F46E5'), C('#DB2777'), C('#F59E0B')], extend=True)
    cv.restoreState()
    lbl(s, 60, 64, 'gradient clipped to letters', 'd', 4.2, f='Inter-Medium')

def _scene(s, x, y, w, h, c1, c2, c3, c4):
    s.clip(x, y, w, h, 3)
    s.rect(x, y, w, h, c1, None, r=0)
    s.circ(x + w * 0.72, y + h * 0.3, h * 0.14, c4, None)
    s.pline([(x, y + h), (x, y + h * 0.62), (x + w * 0.3, y + h * 0.35), (x + w * 0.55, y + h * 0.68), (x + w * 0.75, y + h * 0.5), (x + w, y + h * 0.72), (x + w, y + h)], c=None, fill=c2, close=True)
    s.pline([(x, y + h), (x, y + h * 0.82), (x + w * 0.4, y + h * 0.7), (x + w, y + h * 0.88), (x + w, y + h)], c=None, fill=c3, close=True)
    s.unclip()
@T('Duotone', None, 'Image remapped to two colors, shadows in one and highlights in another.', 'grayscale + mix-blend-multiply')
def _(s):
    _scene(s, 6, 10, 50, 50, '#BFDBFE', '#4B5563', '#1F2937', '#FDE68A')
    s.arrow(58, 35, 63, 35, 'a', 0.6, 1.4)
    a, b = '#1E1B4B', '#F472B6'
    _scene(s, 65, 10, 50, 50, mix(a, b, 0.75), mix(a, b, 0.35), mix(a, b, 0.1), mix(a, b, 0.95))
    lbl(s, 31, 68, 'photo', 'd', 4); lbl(s, 90, 68, 'navy + pink', 'a', 4)

@T('Image overlay', 'scrim', 'Dark or tinted layer over a photo so text on top stays readable.', 'bg-gradient-to-t from-black/70')
def _(s):
    _scene(s, 10, 6, 100, 66, '#93C5FD', '#64748B', '#334155', '#FEF3C7')
    s.clip(10, 6, 100, 66, 3)
    for k in range(40):
        s.rect(10, 32 + k, 100, 1.0, '#000000', None, r=0, alpha=0.8 * (k / 39) ** 1.3)
    s.unclip()
    lbl(s, 16, 58, 'Coastal trails', 'w', 8, a='l', f='Inter-Bold'); lbl(s, 16, 66, '12 routes · 3 days', '#E5E7EB', 4.6, a='l', f='Inter-Regular')

@T('Blend mode', 'mix-blend-mode', 'How a layer\u2019s colors combine with what is below, e.g. multiply.', 'mix-blend-multiply · screen')
def _(s):
    cols = ['#22D3EE', '#F472B6', '#FACC15']
    pos = [(48, 30), (72, 30), (60, 50)]; r = 16
    for (cx, cy), c in zip(pos, cols): s.circ(cx, cy, r, c, None)
    cv = s.c
    def mul(a, b): return '#%02X%02X%02X' % tuple(int(a[i:i+2], 16) * int(b[i:i+2], 16) // 255 for i in (1, 3, 5))
    def circ_clip(cx, cy):
        p = cv.beginPath(); p.circle(s.X(cx), s.Y(cy), s.d(r)); cv.clipPath(p, stroke=0, fill=0)
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        cv.saveState(); circ_clip(*pos[i]); s.circ(*pos[j], r, mul(cols[i], cols[j]), None); cv.restoreState()
    cv.saveState(); circ_clip(*pos[0]); circ_clip(*pos[1]); s.circ(*pos[2], r, mul(mul(cols[0], cols[1]), cols[2]), None); cv.restoreState()
    lbl(s, 106, 74, 'multiply', 'a', 4.2, a='r', f='MonoR')

@T('Colored glow', 'colored shadow', 'Soft shadow tinted with the element\u2019s own color.', 'shadow-lg shadow-indigo-500/50')
def _(s):
    s.rect(6, 6, 108, 66, '#0F172A', None, r=4)
    for k in range(12, 0, -1):
        s.rect(32 - k * 1.2, 30 - k * 0.6 + 4, 56 + k * 2.4, 16 + k * 1.2, '#6366F1', None, r=6 + k, alpha=0.05)
    s.rect(32, 30, 56, 16, '#6366F1', None, r=6); lbl(s, 60, 40, 'Launch', 'w', 6.4, f='Inter-Bold')

# ================= 9. MOOD WORDS =================
section('Mood Words', 'Style adjectives translated into concrete type and color choices.')

def dots(s, x, y, cols, r=3.2, gap=1.6):
    for i, c in enumerate(cols): s.circ(x + r + i * (2 * r + gap), y, r, c, '#00000022' if False else None)
def frame(s, bg, stroke=None):
    s.rect(4, 4, 112, 70, bg, stroke, r=3, lw=0.5)

@T('Minimal', None, 'Lots of white space, one typeface, one quiet accent, nothing extra.', 'white space · 1 accent · light')
def _(s):
    frame(s, '#FFFFFF', '#E5E7EB')
    lbl(s, 12, 30, 'Less, but better.', '#111111', 10, a='l', f='Inter-Light')
    s.line(12, 40, 40, 40, '#111111', 0.4)
    lbl(s, 12, 50, 'Index  ·  Work  ·  About', '#6B7280', 4.4, a='l', f='Inter-Regular')
    dots(s, 82, 64, ['#FFFFFF', '#E5E5E5', '#111111', '#2563EB'], r=2.8)
    for i in range(4): s.circ(84.8 + i * 7.2, 64, 2.8, None, '#D1D5DB', 0.3)

@T('Editorial', 'magazine', 'Serif display headlines, columns, thin rules, warm paper tones.', 'serif display + cream + 1px rules')
def _(s):
    frame(s, '#F6F1E7')
    chars(s, 10, 14, 'ESSAY  ·  NO. 14', 'Inter-SemiBold', 3.6, '#9A3412', 0.15)
    s.line(10, 17, 110, 17, '#1C1917', 0.4)
    lbl(s, 10, 32, 'The Long Read', '#1C1917', 13, a='l', f='Playfair')
    s.line(10, 38, 110, 38, '#1C1917', 0.3)
    for col in range(3):
        for i in range(4): s.bar(10 + col * 34, 44 + i * 5, 30 - (i == 3) * 10, '#78716C', 1.8)
    dots(s, 10, 69, ['#F6F1E7', '#1C1917', '#9A3412', '#A8A29E'], r=2.4)

@T('Brutalist', 'neo-brutalism', 'Raw thick borders, hard offset shadows, mono type, loud flat color.', 'border-4 · hard shadow · mono')
def _(s):
    frame(s, '#FDE047')
    s.rect(14, 16, 74, 30, '#000000', None, r=0); s.rect(10, 12, 74, 30, '#FFFFFF', '#000000', r=0, lw=1.6)
    lbl(s, 14, 24, 'BUILD IT', '#000000', 9, a='l', f='SpaceMono-Bold'); lbl(s, 14, 33, 'RAW.', '#000000', 9, a='l', f='SpaceMono-Bold')
    s.rect(80, 52, 30, 12, '#000000', None, r=0); s.rect(78, 50, 30, 12, '#FF5C8A', '#000000', r=0, lw=1.4); lbl(s, 93, 58.2, 'CLICK', '#000000', 4.8, f='SpaceMono-Bold')
    dots(s, 12, 60, ['#FDE047', '#000000', '#FF5C8A', '#FFFFFF'], r=2.6)

@T('Playful', None, 'Rounded type, bright candy colors, pill shapes, and bouncy blobs.', 'rounded-full · Fredoka · brights')
def _(s):
    frame(s, '#FFF7ED')
    s.circ(98, 16, 14, '#FDE68A', None); s.circ(16, 66, 12, '#A7F3D0', None)
    lbl(s, 12, 32, 'Let\u2019s play!', '#7C3AED', 13, a='l', f='Fredoka')
    s.rect(12, 42, 40, 13, '#F472B6', None, r=6.5); lbl(s, 32, 50.6, 'Start', 'w', 5.6, f='Fredoka')
    s.rect(56, 42, 30, 13, '#FFFFFF', '#7C3AED', r=6.5, lw=0.8); lbl(s, 71, 50.6, 'Shop', '#7C3AED', 5.6, f='Fredoka')
    dots(s, 64, 66, ['#7C3AED', '#F472B6', '#FDE68A', '#34D399'], r=2.8)

@T('Premium', 'luxury', 'Black or deep tones, gold accents, refined serif, generous tracking.', 'black + gold · serif · tracking')
def _(s):
    frame(s, '#0C0A09')
    word = 'MAISON'; sz = 7; sp = 0.4
    wd = sum(tw(s, ch, 'DMSerif', sz) for ch in word) + sp * sz * (len(word) - 1)
    chars(s, 60 - wd / 2, 22, word, 'DMSerif', sz, '#C8A96A', sp)
    lbl(s, 60, 40, 'Crafted to last', '#F5F5F4', 11, f='Instrument-Italic')
    s.line(48, 47, 72, 47, '#C8A96A', 0.4)
    s.rect(40, 53, 40, 10, None, '#C8A96A', r=0, lw=0.5)
    wd2 = sum(tw(s, ch, 'Inter-Medium', 3.8) for ch in 'DISCOVER') + 0.3 * 3.8 * 7; chars(s, 60 - wd2 / 2, 59.4, 'DISCOVER', 'Inter-Medium', 3.8, '#C8A96A', 0.3)
    dots(s, 10, 68, ['#0C0A09', '#C8A96A', '#F5F5F4', '#44403C'], r=2.2)

@T('Technical', 'developer · engineering', 'Mono type, visible grids, dark slate, one sharp signal color.', 'mono · grid · slate + cyan')
def _(s):
    frame(s, '#0F172A')
    s.clip(4, 4, 112, 70, 3)
    for i in range(1, 14): s.line(4 + i * 8.6, 4, 4 + i * 8.6, 74, '#1E293B', 0.35)
    for j in range(1, 9): s.line(4, 4 + j * 8.6, 116, 4 + j * 8.6, '#1E293B', 0.35)
    s.unclip()
    lbl(s, 10, 20, '$ deploy --prod', '#22D3EE', 6, a='l', f='SpaceMono')
    lbl(s, 10, 30, 'ok build    1.84s', '#94A3B8', 4.6, a='l', f='MonoR'); lbl(s, 10, 37, 'ok tests    212 passed', '#94A3B8', 4.6, a='l', f='MonoR')
    lbl(s, 10, 44, '-> live at api.v2', '#E2E8F0', 4.6, a='l', f='MonoR')
    dots(s, 10, 64, ['#0F172A', '#1E293B', '#94A3B8', '#22D3EE'], r=2.6)

@T('Corporate', 'enterprise', 'Navy and white, a sturdy sans, strict grid, predictable layout.', 'navy + white · Inter · 8px grid')
def _(s):
    frame(s, '#FFFFFF', '#E5E7EB')
    s.rect(4, 4, 112, 12, '#1E3A8A', None, r=3); s.rect(4, 10, 112, 6, '#1E3A8A', None, r=0)
    lbl(s, 9, 12, 'Northwind', 'w', 5, a='l', f='Inter-Bold')
    for i, t in enumerate(('Solutions', 'Pricing')): lbl(s, 70 + i * 22, 12, t, '#BFDBFE', 3.8, a='l', f='Inter-Medium')
    lbl(s, 9, 28, 'Trusted by 4,000 teams', '#0F172A', 7, a='l', f='Inter-SemiBold')
    for i in range(3):
        s.rect(9 + i * 34, 34, 30, 22, '#F8FAFC', '#E2E8F0', r=2, lw=0.4); s.bar(13 + i * 34, 41, 14, '#1E3A8A', 2.4); s.bar(13 + i * 34, 47, 22, '#CBD5E1', 2)
    dots(s, 9, 66, ['#1E3A8A', '#3B82F6', '#F8FAFC', '#0F172A'], r=2.4)

@T('Retro', 'vintage · 70s', 'Warm 70s palette, chunky slab or script type, stripes and badges.', 'orange + mustard + teal · slab')
def _(s):
    frame(s, '#FBEFD5')
    for i, c in enumerate(('#E76F2E', '#F2A541', '#2A9D8F')): s.rect(4, 46 + i * 5, 112, 5, c, None, r=0)
    s.rect(4, 61, 112, 13, '#FBEFD5', None, r=3); s.rect(4, 61, 112, 4, '#FBEFD5', None, r=0)
    lbl(s, 60, 28, 'Groovy', '#7C2D12', 15, f='Pacifico')
    lbl(s, 60, 40, 'SUMMER SOUNDS', '#264653', 5.4, f='Arvo-Bold')
    dots(s, 41, 68, ['#E76F2E', '#F2A541', '#2A9D8F', '#7C2D12'], r=2.6)

@T('Organic', 'natural · earthy', 'Sage and clay tones, soft curves, humanist serif, paper texture.', 'sage + clay · Lora · soft curves')
def _(s):
    frame(s, '#F4F1EA')
    s.clip(4, 4, 112, 70, 3)
    s.circ(104, 66, 26, '#C9D5B5', None); s.circ(12, 6, 16, '#E8C7A8', None)
    s.unclip()
    lbl(s, 12, 32, 'Rooted in care', '#3F4A2F', 11, a='l', f='Lora')
    lbl(s, 12, 42, 'Small-batch skincare from', '#6B705C', 4.8, a='l', f='Lora'); lbl(s, 12, 48.4, 'plants we grow ourselves.', '#6B705C', 4.8, a='l', f='Lora')
    s.rect(12, 54, 30, 10, '#6B8F5E', None, r=5); lbl(s, 27, 60.4, 'Explore', 'w', 4.4, f='Inter-Medium')
    dots(s, 50, 59, ['#6B8F5E', '#C9D5B5', '#C08457', '#F4F1EA'], r=2.4)

@T('Futuristic', 'sci-fi · neon', 'Near-black base, neon gradients and glows, wide geometric type.', 'dark + neon · Space Grotesk')
def _(s):
    frame(s, '#05060F')
    s.clip(4, 4, 112, 70, 3); blob(s, 96, 14, 30, '#7C3AED', alpha=0.08, n=12); blob(s, 20, 70, 26, '#06B6D4', alpha=0.08, n=12); s.unclip()
    cv = s.c; cv.saveState(); word = 'HYPERION'; sz = 11
    wd = sum(tw(s, ch, 'SpaceGrotesk', sz) for ch in word) + 0.12 * sz * 7; x = 60 - wd / 2
    t = cv.beginText(); t.setTextRenderMode(7); t.setFont('SpaceGrotesk', s.d(sz)); t.setCharSpace(s.d(0.12 * sz)); t.setTextOrigin(s.X(x), s.Y(34)); t.textOut(word); cv.drawText(t)
    cv.linearGradient(s.X(x), 0, s.X(x + wd), 0, [C('#22D3EE'), C('#A855F7'), C('#F472B6')], extend=True); cv.restoreState()
    lbl(s, 60, 44, 'next-gen compute', '#94A3B8', 4.6, f='SpaceGrotesk')
    for k in range(6, 0, -1): s.rect(42 - k * 0.8, 51 - k * 0.5, 36 + k * 1.6, 11 + k, '#A855F7', None, r=5.5 + k * 0.5, alpha=0.06)
    s.rect(42, 51, 36, 11, None, '#C084FC', r=5.5, lw=0.7); lbl(s, 60, 58.2, 'Enter', '#F5F3FF', 4.8, f='SpaceGrotesk')

@T('Friendly', 'approachable', 'Rounded geometric sans, soft warm hues, big radii, plain words.', 'Poppins · soft hues · rounded-2xl')
def _(s):
    frame(s, '#EEF4FF')
    s.rect(10, 12, 100, 54, '#FFFFFF', None, r=8)
    s.circ(22, 26, 6, '#FDBA74', None); s.circ(22, 24.6, 2.2, 'w', None, alpha=0.9)
    lbl(s, 32, 25, 'Hi Sam!', '#1E293B', 6.4, a='l', f='Poppins-Bold'); lbl(s, 32, 31.4, 'Your plan is ready to go.', '#64748B', 4.2, a='l', f='Poppins')
    s.rect(16, 40, 88, 8, '#E0EAFF', None, r=4); s.rect(16, 40, 60, 8, '#60A5FA', None, r=4)
    s.rect(16, 53, 40, 9, '#3B82F6', None, r=4.5); lbl(s, 36, 59, 'Let\u2019s go', 'w', 4.4, f='Poppins-Bold')

@T('Bold', 'high impact', 'Huge heavy type, two high-contrast colors, big blocks of solid color.', 'Archivo Black · 2 colors')
def _(s):
    frame(s, '#EF233C')
    lbl(s, 9, 34, 'GO BIG', '#0B0B0B', 22, a='l', f='ArchivoBlack')
    lbl(s, 9, 54, 'OR GO', '#FFFFFF', 14, a='l', f='ArchivoBlack'); lbl(s, 9, 68, 'HOME.', '#FFFFFF', 14, a='l', f='ArchivoBlack')
    dots(s, 88, 66, ['#EF233C', '#0B0B0B', '#FFFFFF'], r=2.8)

@T('Calm', 'serene', 'Soft desaturated blues and greens, airy spacing, light weights.', 'soft teal · light weight · airy')
def _(s):
    frame(s, '#EEF5F6')
    s.clip(4, 4, 112, 70, 3); s.circ(92, 78, 34, '#D3E6E8', None); s.circ(110, 74, 22, '#C2DCDF', None); s.unclip()
    lbl(s, 12, 26, 'Breathe in.', '#2F4F57', 11, a='l', f='Inter-Light')
    lbl(s, 12, 36, 'Five quiet minutes, guided.', '#5B7C83', 4.8, a='l', f='Inter-Regular')
    s.rect(12, 46, 36, 11, '#7FA7AE', None, r=5.5); lbl(s, 30, 53.2, 'Begin', 'w', 4.8, f='Inter-Medium')
    dots(s, 12, 66, ['#EEF5F6', '#C2DCDF', '#7FA7AE', '#2F4F57'], r=2.4)

@T('Cozy', 'warm · homey', 'Warm creams and browns, rounded serif, soft shadows, low contrast.', 'cream + cocoa · Lora · shadow-sm')
def _(s):
    frame(s, '#FBF3E8')
    s.shadow(12, 14, 96, 48, r=6, lvl=1); s.rect(12, 14, 96, 48, '#FFFAF3', '#EADBC8', r=6, lw=0.5)
    s.circ(26, 30, 7, '#C08457', None); s.rect(23, 26, 6, 7, '#FBF3E8', None, r=1.5)
    lbl(s, 38, 29, 'Sunday soup', '#5C3D2E', 7.6, a='l', f='Lora'); lbl(s, 38, 36, '45 min · serves 4', '#9C7A62', 4.4, a='l', f='Inter-Regular')
    s.rect(18, 46, 34, 10, '#A0522D', None, r=5); lbl(s, 35, 52.6, 'Cook this', 'w', 4.4, f='Inter-Medium')
    dots(s, 76, 51, ['#FBF3E8', '#C08457', '#A0522D', '#5C3D2E'], r=2.4)

@T('Monochrome', 'black & white', 'Only black, white, and greys; contrast and type do all the work.', 'neutral-950 + white · no hue')
def _(s):
    frame(s, '#FFFFFF', '#E5E5E5')
    s.rect(4, 4, 56, 70, '#0A0A0A', None, r=3); s.rect(50, 4, 10, 70, '#0A0A0A', None, r=0)
    lbl(s, 10, 30, 'Black', '#FFFFFF', 12, a='l', f='Inter-Black'); lbl(s, 66, 30, 'White', '#0A0A0A', 12, a='l', f='Inter-Black')
    for i, c in enumerate(('#262626', '#525252', '#A3A3A3', '#E5E5E5')): s.rect(10 + i * 26, 48, 22, 14, c, '#D4D4D4' if i == 3 else None, r=1.5, lw=0.4)

@T('Glassy', 'glassmorphism', 'Frosted translucent panels over colorful blurred backgrounds.', 'backdrop-blur-md bg-white/20')
def _(s):
    s.clip(4, 4, 112, 70, 3)
    lin(s, 4, 4, 112, 70, ['#6366F1', '#EC4899', '#F59E0B'], r=0, angle=30)
    s.circ(30, 22, 16, '#22D3EE', None, alpha=0.7); s.circ(96, 62, 18, '#A855F7', None, alpha=0.7)
    s.rect(22, 18, 76, 42, '#FFFFFF', None, r=6, alpha=0.28); s.rect(22, 18, 76, 42, None, '#FFFFFF', r=6, lw=0.5, alpha=0.7)
    lbl(s, 30, 32, 'Balance', '#FFFFFF', 5, a='l', f='Inter-Medium'); lbl(s, 30, 46, '$12,480', '#FFFFFF', 12, a='l', f='Inter-Bold')
    s.unclip()
