from tkit import *
SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc, hint=None):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, hint, fn)); return fn
    return deco

def metric_word(s, word, font, size, x=None, base=52):
    w = tw(s, word, font, size); x = (120 - w) / 2 if x is None else x
    s.text(x, base, word, size, 'x', font)
    return x, w, fm(font)

# ================= 1. TYPE ANATOMY =================
section('Type Anatomy', 'The named parts of letters and the lines they sit on.')

@T('Baseline', None, 'Invisible line letters sit on; descenders drop below it.', 'items-baseline')
def _(s):
    x, w, m = metric_word(s, 'Baseline', 'Inter-SemiBold', 24, base=48)
    s.line(4, 48, 116, 48, 'a', 0.9); s.text(116, 54, 'baseline', 4.4, 'a', 'Inter-SemiBold', 'r')
    s.text(60, 70, 'letters sit on this line', 4.6, 'd', 'Inter-Medium', 'c')

@T('x-height', None, 'Height of lowercase letters like x; drives perceived size.', 'font-size-adjust · 1ex')
def _(s):
    x, w, m = metric_word(s, 'xenon', 'Inter-SemiBold', 26, x=40, base=54)
    top = 54 - m['xh'] * 26
    guide(s, 8, 112, 54, 'd'); guide(s, 8, 112, top, 'a')
    s.arrow(34, 53.4, 34, top + 0.6, 'a', 0.6, 1.4, both=True); s.text(31, (54 + top) / 2 + 1.5, 'x-height', 4.4, 'a', 'Inter-SemiBold', 'r')

@T('Cap height', None, 'Height of flat capital letters above the baseline.', '1cap · text-box-edge: cap')
def _(s):
    x, w, m = metric_word(s, 'HELLO', 'Inter-SemiBold', 26, base=54)
    top = 54 - m['cap'] * 26
    guide(s, 8, 112, 54, 'd'); guide(s, 8, 112, top, 'a')
    s.arrow(10, 53.4, 10, top + 0.6, 'a', 0.6, 1.4, both=True); s.text(108, top - 2, 'cap height', 4.2, 'a', 'Inter-SemiBold', 'r')

@T('Ascender & descender', None, 'Strokes rising above x-height (b, d) or dropping below baseline (p, y).')
def _(s):
    x, w, m = metric_word(s, 'bdpqy', 'Inter-Medium', 30, base=46)
    xh = 46 - m['xh'] * 30; asc = 46 - 0.76 * 30; desc = 46 + 0.22 * 30
    for yy, c in ((asc, 'a'), (xh, 'm'), (46, 'd'), (desc, 'p')): s.line(6, yy, 114, yy, c, 0.5, 1.2)
    s.text(114, asc - 1.4, 'ascender', 4, 'a', 'Inter-SemiBold', 'r'); s.text(114, desc + 4.8, 'descender', 4, 'p', 'Inter-SemiBold', 'r')

@T('Serif', 'serif typeface', 'Small finishing strokes on letter ends; feels classic, bookish.', 'font-serif')
def _(s):
    x, w, m = metric_word(s, 'Ragtime', 'Serif', 26, base=48)
    s.line(x - 2, 48.4, x + w + 2, 48.4, 'a', 0.5, 1)
    s.text(60, 62, 'serifs finish each stroke', 4.6, 'a', 'Inter-SemiBold', 'c'); s.text(60, 70, 'IBM Plex Serif', 4.2, 'd', 'Inter-Medium', 'c')

@T('Sans-serif', 'sans', 'Letters without serifs; the clean default for UI text.', 'font-sans')
def _(s):
    metric_word(s, 'Ragtime', 'Inter-Medium', 26, base=48)
    s.text(60, 66, 'Inter', 4.8, 'd', 'Inter-Medium', 'c')

@T('Monospace', 'fixed-width', 'Every character takes the same width; used for code and data.', 'font-mono')
def _(s):
    for i, word in enumerate(('iiiiii', 'MMMMMM')):
        y = 30 + i * 18
        x0 = 60 - tw(s, word, 'MonoR', 14) / 2
        s.text(x0, y, word, 14, 'x', 'MonoR')
        cw = tw(s, 'M', 'MonoR', 14)
        for k in range(7): s.line(x0 + k * cw, y - 12, x0 + k * cw, y + 2, 'am', 0.35)
    s.text(60, 70, 'same advance width', 4.6, 'd', 'Inter-Medium', 'c')

@T('Stroke contrast', None, 'Difference between thick and thin strokes; high reads elegant.')
def _(s):
    s.text(34, 50, 'Oa', 30, 'x', 'Playfair', 'c'); s.text(86, 50, 'Oa', 30, 'x', 'Inter-Medium', 'c')
    s.text(34, 66, 'high contrast', 4.6, 'a', 'Inter-SemiBold', 'c'); s.text(86, 66, 'low contrast', 4.6, 'd', 'Inter-SemiBold', 'c')

@T('Counter', 'aperture', 'Enclosed or partly open space inside letters like o, p, d, e.')
def _(s):
    word = 'opd'; f = 'Inter-Bold'; sz = 34; m = fm(f)
    x = (120 - tw(s, word, f, sz)) / 2; mid = 52 - m['xh'] * sz / 2
    for i, ch in enumerate(word):
        cx = x + tw(s, word[:i], f, sz) + tw(s, ch, f, sz) / 2
        dx = {'o': 0, 'p': 1.9, 'd': -1.9}[ch]
        s.circ(cx + dx, mid, 3.9, 'a', None)
    s.text(x, 52, word, sz, 'x', f)
    s.text(60, 68, 'counters in accent', 4.6, 'd', 'Inter-Medium', 'c')

@T('Glyph', 'character vs glyph', 'One character can be drawn as different glyphs in each font.', 'unicode-range')
def _(s):
    s.rect(8, 22, 26, 22, 'l', None, r=3); s.text(21, 37, 'a', 18, 'k', 'MonoR', 'c'); s.text(21, 50, 'U+0061', 4.2, 'd', 'Mono', 'c')
    s.arrow(38, 33, 48, 33, 'a', 0.7, 1.6)
    for i, f in enumerate(('Inter-Medium', 'Garamond', 'Caveat', 'Abril')):
        s.text(58 + i * 15.5, 40, 'a', 20, 'x', f, 'c')
    s.text(81, 56, '4 glyphs, 1 character', 4.4, 'd', 'Inter-Medium', 'c')

@T('Italic vs oblique', None, 'True italics are redrawn letterforms; obliques are slanted romans.', 'italic · font-style')
def _(s):
    s.text(32, 40, 'aefg', 18, 'x', 'Serif-Italic', 'c')
    cv = s.c; cv.saveState(); cv.translate(s.X(86), s.Y(40)); cv.skew(0, 0); cv.transform(1, 0, 0.21, 1, 0, 0)
    cv.setFont('Inter-Medium', s.d(18)); cv.setFillColor(C('x')); cv.drawCentredString(0, 0, 'aefg'); cv.restoreState()
    s.text(32, 58, 'true italic', 4.6, 'a', 'Inter-SemiBold', 'c'); s.text(86, 58, 'oblique (slanted)', 4.6, 'd', 'Inter-SemiBold', 'c')

@T('Ligature', None, 'Two or more letters merged into one glyph, like fi and fl.', 'font-variant-ligatures')
def _(s):
    s.text(32, 42, 'fi fl', 22, 'm', 'Garamond', 'c'); s.text(88, 42, '\ufb01 \ufb02', 22, 'x', 'Garamond', 'c')
    s.text(32, 58, 'separate', 4.6, 'd', 'Inter-SemiBold', 'c'); s.text(88, 58, 'ligature', 4.6, 'a', 'Inter-SemiBold', 'c')
    s.arrow(52, 36, 66, 36, 'a', 0.6, 1.4)

# ================= 2. TYPE SCALE & SPACING =================
section('Type Scale & Spacing', 'Sizes, weights, and the space in and around text.')

@T('Type scale', 'font size scale', 'Fixed set of font sizes every text style picks from.', 'text-xs … text-9xl')
def _(s):
    sizes = [('xs', 5), ('sm', 6), ('base', 7.2), ('lg', 8.6), ('xl', 10.4), ('2xl', 12.6), ('3xl', 15)]
    y = 4
    for name, sz in sizes:
        y += sz * 0.86 + 1.4
        s.text(10, y, 'Aa', sz, 'x', 'Inter-SemiBold'); s.text(38, y, name, 4.4, 'a', 'Mono')
        s.text(80, y, str({'xs':12,'sm':14,'base':16,'lg':18,'xl':20,'2xl':24,'3xl':30}[name]) + 'px', 4.4, 'd', 'Mono', 'r')
        s.line(84, y - 1.6, 84 + sz * 1.6, y - 1.6, 'am', 1.2)

@T('Modular scale', 'ratio scale', 'Sizes that grow by a fixed ratio, such as 1.25 or 1.5.', 'major third · ×1.25')
def _(s):
    x = 8; base = 60
    for i, v in enumerate((12, 15, 19, 24, 30)):
        sz = v * 0.62
        s.text(x, base, 'A', sz * 1.4, 'a' if i == 4 else 'x', 'Inter-Bold'); 
        s.text(x + tw(s, 'A', 'Inter-Bold', sz * 1.4) / 2, base + 9, str(v), 4.2, 'd', 'Mono', 'c')
        x += tw(s, 'A', 'Inter-Bold', sz * 1.4) + 6
        if i < 4: s.text(x - 3.6, base - 16, '×1.25', 3.2, 'am', 'Mono', 'c')

@T('Font size', None, 'Size of the type, in px or rem; 16px is the body default.', 'text-base = 1rem = 16px')
def _(s):
    for i, (px, sz) in enumerate(((12, 9), (16, 12), (24, 18), (32, 24))):
        x = 8 + [0, 18, 41, 72][i]
        s.text(x, 48, 'Ag', sz, 'x', 'Inter-Medium'); s.text(x + 2, 60, f'{px}px', 4.4, 'a' if px == 16 else 'd', 'Mono')

@T('rem vs em', 'relative units', 'rem scales from the root size; em compounds from its parent.', '1rem = root · 1em = parent')
def _(s):
    s.rect(6, 12, 108, 54, 'l', 'm', r=3, lw=0.5); s.text(10, 19, 'html { font-size: 16px }', 4.2, 'k', 'Mono')
    s.rect(12, 24, 96, 36, 'w', 'm', r=2, lw=0.5); s.text(16, 31, '.card { font-size: 1.25em }', 4.2, 'k', 'Mono')
    s.text(18, 44, '2rem = 32px', 6, 'a', 'Inter-SemiBold'); s.text(18, 54, '2em  = 40px', 6, 'p', 'Inter-SemiBold')

@T('Fluid type', 'responsive type', 'Size scales smoothly with viewport width, between limits.', 'clamp(2rem, 5vw, 4rem)')
def _(s):
    s.rect(6, 22, 34, 34, 'w', 'd', r=2.5, lw=0.6); s.text(23, 42, 'Hello', 8, 'x', 'Inter-Bold', 'c')
    s.rect(48, 12, 66, 50, 'w', 'd', r=2.5, lw=0.6); s.text(81, 44, 'Hello', 17, 'x', 'Inter-Bold', 'c')
    s.arrow(26, 68, 96, 68, 'a', 0.7, 1.6); s.text(60, 75, 'size tracks viewport width', 4.2, 'd', 'Inter-Medium', 'c')

TXT = ['Good type is invisible;', 'it lets you focus on the', 'words, not the letters.']
@T('Line height', 'leading', 'Vertical distance between lines of text; tighter for headings.', 'leading-tight · leading-relaxed')
def _(s):
    for col, lh in ((0, 5.8), (1, 9.6)):
        x = 5 + col * 58
        for i, t in enumerate(TXT): s.text(x, 22 + i * lh, t, 4.7, 'x', 'Inter-Regular')
        s.line(x, 22 + 2 * lh + 6, x + 52, 22 + 2 * lh + 6, 'm', 0.4)
        s.text(x + 26, 66, ['tight · 1.2', 'relaxed · 1.7'][col], 4.6, 'a', 'Mono', 'c')

@T('Letter spacing', 'tracking', 'Uniform space added between all letters in a run of text.', 'tracking-tight · tracking-widest')
def _(s):
    for i, sp in enumerate((-0.06, 0, 0.25)):
        y = 22 + i * 18
        word = 'TRACKING'
        wd = sum(tw(s, ch, 'Inter-Bold', 10) for ch in word) + sp * 10 * 7
        chars(s, 60 - wd / 2, y, word, 'Inter-Bold', 10, 'x', sp)
        s.text(60, y + 7, ['tight -0.06em', 'normal', 'widest 0.25em'][i], 3.8, 'a', 'Mono', 'c')

@T('Kerning', None, 'Spacing tweaks for specific letter pairs, such as AV or To.', 'font-kerning: normal')
def _(s):
    s.text(10, 36, 'AVATAR', 13, 'd', 'Inter-Bold')
    chars(s, 10, 58, 'AVATAR', 'Inter-Bold', 13, 'x', 0, kern={1: -0.09, 2: -0.09, 3: -0.06, 4: -0.06})
    s.text(110, 36, 'unkerned', 4.4, 'd', 'Inter-SemiBold', 'r'); s.text(110, 58, 'kerned', 4.4, 'a', 'Inter-SemiBold', 'r')

@T('Font weight', None, 'Stroke thickness from Thin 100 to Black 900.', 'font-thin … font-black')
def _(s):
    ws = [('Inter-Thin', 100), ('Inter-Light', 300), ('Inter-Regular', 400), ('Inter-Medium', 500), ('Inter-SemiBold', 600), ('Inter-Bold', 700), ('Inter-Black', 900)]
    for i, (f, n) in enumerate(ws):
        x = 9 + i * 15.4
        s.text(x + 6, 42, 'Aa', 11, 'x', f, 'c'); s.text(x + 6, 52, str(n), 4, 'a' if n in (400, 700) else 'd', 'Mono', 'c')

@T('Word spacing', None, 'Space between words; rarely changed, but it affects texture.', 'word-spacing: 0.25em')
def _(s):
    words = ['make', 'it', 'readable']
    for row, extra in ((0, 0), (1, 6)):
        x = 12; y = 32 + row * 20
        for i, wd in enumerate(words):
            s.text(x, y, wd, 9, 'x', 'Inter-Medium'); x += tw(s, wd, 'Inter-Medium', 9)
            if i < 2:
                gap = tw(s, ' ', 'Inter-Medium', 9) + extra
                s.rect(x, y - 7, gap, 9, 'al', None, r=0.5); x += gap
    s.text(110, 32, 'normal', 4.2, 'd', 'Mono', 'r'); s.text(110, 52, 'wide', 4.2, 'a', 'Mono', 'r')

@T('Paragraph spacing', None, 'Gap between paragraphs, usually about one line height.', 'space-y-4 · mb-4')
def _(s):
    para_lines = [['A paragraph is a unit of', 'thought with its own space.'], ['The gap tells readers a', 'new idea is starting now.']]
    y = 18
    for p, lines in enumerate(para_lines):
        for ln in lines: s.text(10, y, ln, 6.4, 'x', 'Inter-Regular'); y += 8.4
        if p == 0:
            s.rect(8, y - 6, 104, 8, 'al', None, r=0.8); s.arrow(108, y - 5.4, 108, y + 1.4, 'a', 0.5, 1.2, both=True); y += 8

@T('Vertical rhythm', 'baseline grid', 'Line heights and gaps that snap to a shared baseline unit.', '4px baseline grid · leading-6')
def _(s):
    for i in range(14): s.line(6, 8 + i * 5, 114, 8 + i * 5, 'al', 0.5)
    s.text(10, 23, 'Heading lands', 9, 'x', 'Inter-Bold')
    for i, t in enumerate(['on the grid, and body text', 'follows every second line', 'for an even rhythm.']):
        s.text(10, 38 + i * 10, t, 5.6, 'k', 'Inter-Regular')

@T('Measure', 'line length', 'Characters per line; 45–75 keeps long text comfortable.', 'max-w-prose · max-width: 65ch')
def _(s):
    s.rect(4, 6, 112, 66, 'l', None, r=2)
    s.rect(22, 10, 76, 58, 'w', None, r=1)
    for i, t in enumerate(['Keep lines between 45 and', '75 characters. Longer lines', 'make the eye lose its place', 'on the return sweep.']):
        s.text(26, 20 + i * 7.6, t, 5.2, 'k', 'Inter-Regular')
    s.arrow(23, 60, 97, 60, 'a', 0.6, 1.4, both=True); s.text(60, 57.6, '~65ch', 4.4, 'a', 'Mono', 'c')

@T('Optical size', 'opsz', 'Font cuts tuned for small text (open) or large display (tight).', 'font-optical-sizing: auto')
def _(s):
    s.text(60, 30, 'Display cut', 13, 'x', 'Inter-DisplayBold', 'c'); s.text(60, 50, 'Text cut', 13, 'x', 'Inter-Bold', 'c')
    s.text(60, 64, 'tighter spacing at large sizes', 4.2, 'd', 'Inter-Medium', 'c')

@T('Leading trim', 'text-box trim', 'Removes the extra space above caps and below the baseline.', 'text-box: trim-both cap')
def _(s):
    for i in range(2):
        x = 8 + i * 56
        fsz = 14; m = fm('Inter-Bold')
        cap = m['cap'] * fsz * 1.04
        top = 22 if i == 0 else 22 + (1.5 * fsz - cap) / 2
        bh = (1.5 * fsz) if i == 0 else cap
        s.rect(x, top, 48, bh, 'al', 'a', r=0.6, lw=0.4, dash=0.8)
        base = top + (bh + m['cap'] * fsz) / 2 if i == 0 else top + bh - 0.2
        s.text(x + 24, base, 'Title', fsz, 'x', 'Inter-Bold', 'c')
        s.text(x + 24, 58, ['default box', 'trimmed'][i], 4.4, 'a' if i else 'd', 'Inter-SemiBold', 'c')

@T('Hanging punctuation', None, 'Quotes and bullets pushed outside the text edge so letters align.', 'hanging-punctuation: first')
def _(s):
    s.line(28, 14, 28, 64, 'a', 0.5, 1)
    s.text(28, 30, '\u201c', 12, 'a', 'Serif', 'r')
    for i, t in enumerate(['Design is how', 'it works, not just', 'how it looks.\u201d']):
        s.text(28.6, 26 + i * 10, t, 7.4, 'x', 'Serif')
    s.text(28, 70, 'text edge stays aligned', 4.2, 'd', 'Inter-Medium')

# ================= 3. TYPEFACES & FEATURES =================
section('Typefaces & Features', 'Choosing, pairing, and loading fonts, plus OpenType extras.')

@T('Typeface vs font', 'family vs file', 'A typeface is the design family; a font is one weight or style of it.')
def _(s):
    s.text(10, 20, 'Inter', 12, 'x', 'Inter-Bold'); s.text(46, 19, 'typeface', 4.4, 'a', 'Inter-SemiBold')
    for i, (f, l) in enumerate((('Inter-Light', 'Light'), ('Inter-Regular', 'Regular'), ('Inter-SemiBold', 'SemiBold'), ('Inter-Black', 'Black'))):
        y = 30 + i * 10
        s.rect(10, y - 6, 66, 8.4, 'l', None, r=1.5); s.text(13, y, 'Inter ' + l, 5.6, 'x', f)
        s.text(80, y, 'font', 4, 'd', 'Mono')

@T('Font stack', 'fallback stack', 'Ordered list of fonts; the browser uses the first one available.', 'font-family: Inter, system-ui')
def _(s):
    items = [('Inter', 'Inter-SemiBold', 'a'), ('system-ui', 'Inter-Medium', 'k'), ('Helvetica', 'Inter-Medium', 'k'), ('sans-serif', 'Inter-Medium', 'd')]
    for i, (n, f, c) in enumerate(items):
        y = 12 + i * 15
        s.rect(20, y, 80, 11, 'al' if i == 0 else 'w', 'a' if i == 0 else 'm', r=2, lw=0.6)
        s.text(25, y + 7.4, f'{i+1}', 4.4, 'd', 'Mono'); s.text(32, y + 7.6, n, 6, c, f)
        if i < 3: s.chev(60, y + 13, 'down', 1.2, 'd', 0.5)

@T('System font', 'native font stack', 'Uses each OS\u2019s own UI font: fast, familiar, no download.', 'font-family: system-ui')
def _(s):
    s.text(60, 34, 'Aa', 22, 'x', 'Inter-SemiBold', 'c')
    for i, l in enumerate(('SF Pro', 'Segoe UI', 'Roboto')):
        s.rect(10 + i * 35, 46, 31, 11, 'l', None, r=2); s.text(25.5 + i * 35, 53.4, l, 5, 'k', 'Inter-Medium', 'c')
    s.text(60, 66, 'macOS · Windows · Android', 4, 'd', 'Inter-Medium', 'c')

@T('Display face', 'headline font', 'Expressive typeface built for big sizes like hero titles.', 'font-display · text-6xl')
def _(s):
    s.text(60, 36, 'Bold Ideas', 18, 'x', 'Abril', 'c'); s.text(60, 56, 'BIG STATEMENTS', 15, 'a', 'Bebas', 'c')
    s.text(60, 69, 'Abril Fatface · Bebas Neue', 4, 'd', 'Inter-Medium', 'c')

@T('Text face', 'body font', 'Typeface designed to stay readable in long paragraphs at small sizes.', 'font-body · text-base')
def _(s):
    lines = ['Text faces have open counters,', 'generous x-heights, and sturdy', 'serifs or strokes, so a long', 'read never tires the eye.']
    for i, t in enumerate(lines): s.text(8, 22 + i * 9, t, 6.2, 'x', 'Serif')
    s.text(8, 66, 'IBM Plex Serif', 4.2, 'd', 'Inter-Medium')

@T('Slab serif', 'Egyptian', 'Serifs as thick blocky slabs; sturdy, technical, or retro.', 'font-family: Arvo, serif')
def _(s):
    s.text(60, 44, 'Slab Ready', 17, 'x', 'Arvo-Bold', 'c'); s.text(60, 60, 'Arvo', 4.6, 'd', 'Inter-Medium', 'c')

@T('Geometric sans', None, 'Sans built from circles and straight lines; friendly and modern.', 'Poppins · Futura · Montserrat')
def _(s):
    w = tw(s, 'Gogo', 'Poppins-Bold', 24); x = 60 - w / 2
    s.text(x, 48, 'Gogo', 24, 'x', 'Poppins-Bold')
    ow = tw(s, 'G', 'Poppins-Bold', 24); o2 = tw(s, 'o', 'Poppins-Bold', 24)
    s.circ(x + ow + o2 / 2, 48 - 6.7, 7.8, None, 'a', 0.6, dash=1)
    s.text(60, 64, 'Poppins', 4.6, 'd', 'Inter-Medium', 'c')

@T('Script', 'handwritten', 'Cursive or hand-drawn letterforms for personality, used sparingly.', 'font-family: cursive')
def _(s):
    s.text(60, 36, 'Hello there', 15, 'p', 'Pacifico', 'c'); s.text(60, 56, 'a quick note', 15, 'x', 'Caveat', 'c')
    s.text(60, 69, 'Pacifico · Caveat', 4, 'd', 'Inter-Medium', 'c')

@T('Font pairing', None, 'Two complementary faces, often serif headings with sans body.', 'font-serif + font-sans')
def _(s):
    s.rect(8, 8, 104, 62, 'w', 'm', r=3, lw=0.5)
    s.text(14, 26, 'Slow mornings', 11, 'x', 'Playfair'); 
    for i, t in enumerate(['Notes on rituals that make', 'the first hour of the day', 'calm, focused, and yours.']):
        s.text(14, 38 + i * 7.2, t, 5.2, 'k', 'Inter-Regular')
    s.text(108, 64, 'Playfair + Inter', 3.8, 'a', 'Inter-SemiBold', 'r')

@T('Variable font', None, 'One file holding a continuous range of weights, widths, or more.', 'font-weight: 650')
def _(s):
    fs = ['Inter-Thin', 'Inter-Light', 'Inter-Regular', 'Inter-SemiBold', 'Inter-Bold', 'Inter-Black']
    for i, f in enumerate(fs): s.text(14 + i * 18.4, 38, 'a', 18, 'x' if i != 3 else 'a', f, 'c')
    s.rect(10, 50, 100, 2, 'm', None, r=1); s.rect(10, 50, 56, 2, 'a', None, r=1); s.circ(66, 51, 3, 'w', 'a', 1)
    s.text(10, 62, 'wght 100', 4, 'd', 'Mono'); s.text(110, 62, '900', 4, 'd', 'Mono', 'r'); s.text(66, 62, '650', 4, 'a', 'Mono', 'c')

@T('Web font', '@font-face', 'Font file downloaded with the page instead of relying on the OS.', 'font-display: swap')
def _(s):
    s.rect(6, 8, 108, 30, 'x', None, r=2.5)
    for i, (t, c) in enumerate((('@font-face {', '#A5A8FB'), ("  font-family: 'Inter';", '#E5E7EB'), ("  src: url(inter.woff2);", '#86EFAC'), ('  font-display: swap; }', '#FBBF24'))):
        s.text(10, 15 + i * 6.4, t, 4.4, c, 'MonoR')
    s.text(26, 58, 'Aa', 12, 'd', 'Serif', 'c'); s.arrow(40, 54, 76, 54, 'a', 0.6, 1.6); s.text(92, 58, 'Aa', 12, 'x', 'Inter-SemiBold', 'c')
    s.text(26, 70, 'fallback', 4, 'd', 'Inter-Medium', 'c'); s.text(92, 70, 'web font', 4, 'a', 'Inter-SemiBold', 'c')

def _digits(s, x, y, rows, font, size, tab):
    cw = max(tw(s, d, font, size) for d in '0123456789')
    for i, r in enumerate(rows):
        yy = y + i * size * 1.25
        if tab:
            xx = x
            for ch in r:
                adv = cw if ch.isdigit() else tw(s, ch, font, size)
                s.text(xx + (adv - tw(s, ch, font, size)) / 2, yy, ch, size, 'x', font); xx += adv
        else:
            s.text(x, yy, r, size, 'x', font)
@T('Tabular numbers', 'tnum', 'Equal-width digits so columns of numbers line up.', 'tabular-nums')
def _(s):
    rows = ['$1,111.11', '$8,904.70', '$4,119.01']
    _digits(s, 8, 30, rows, 'Inter-Medium', 8, False); _digits(s, 64, 30, rows, 'Inter-Medium', 8, True)
    s.line(60, 18, 60, 58, 'm', 0.5)
    s.text(30, 64, 'proportional', 4.4, 'd', 'Inter-SemiBold', 'c'); s.text(88, 64, 'tabular', 4.4, 'a', 'Inter-SemiBold', 'c')

@T('Oldstyle figures', 'text figures', 'Numerals that rise and dip like lowercase, blending into text.', 'oldstyle-nums · lining-nums')
def _(s):
    s.text(56, 32, 'Since 1987: 4,350 copies', 8.4, '#6B7280', 'Garamond-LF', 'c'); s.text(56, 54, 'Since 1987: 4,350 copies', 8.4, 'x', 'Garamond-OSF', 'c')
    s.text(56, 41, 'lining', 4.2, 'd', 'Inter-SemiBold', 'c'); s.text(56, 63, 'oldstyle', 4.2, 'a', 'Inter-SemiBold', 'c')

@T('Small caps', None, 'Capital letterforms at roughly x-height, for acronyms and labels.', 'font-variant-caps: small-caps')
def _(s):
    x = 8
    for t, f in (('NASA', 'Garamond'), (' and the ', 'Garamond'), ('UN', 'Garamond'), (' report', 'Garamond')):
        s.text(x, 32, t, 9, '#6B7280', f); x += tw(s, t, f, 9)
    x = 8
    for t, f in (('nasa', 'Garamond-SC'), (' and the ', 'Garamond'), ('un', 'Garamond-SC'), (' report', 'Garamond')):
        s.text(x, 54, t, 9, 'x', f); x += tw(s, t, f, 9)
    s.text(8, 41, 'full caps shout', 4.2, 'd', 'Inter-SemiBold'); s.text(8, 63, 'real small caps blend in', 4.2, 'a', 'Inter-SemiBold')

@T('All caps', 'uppercase', 'Every letter capitalized; add tracking and keep it short.', 'uppercase tracking-wider')
def _(s):
    word = 'NEW ARRIVALS'
    wd = sum(tw(s, ch, 'Inter-Bold', 7) for ch in word) + 0.14 * 7 * 11
    chars(s, 60 - wd / 2, 30, word, 'Inter-Bold', 7, 'a', 0.14)
    s.text(60, 46, 'Shop the spring edit', 9, 'x', 'Inter-Bold', 'c')
    s.text(60, 64, 'short labels, extra tracking', 4.2, 'd', 'Inter-Medium', 'c')

@T('Faux bold & italic', 'synthesized styles', 'Browser-faked styles used when the real font file is missing.', 'font-synthesis: none')
def _(s):
    s.text(32, 34, 'Bold', 14, 'x', 'Serif-Bold', 'c')
    cv = s.c; cv.saveState(); cv.setFont('Serif', s.d(14)); cv.setFillColor(C('x')); cv.setStrokeColor(C('x')); cv.setLineWidth(s.d(0.55))
    t = cv.beginText(); t.setTextRenderMode(2); t.setFont('Serif', s.d(14)); t.setTextOrigin(s.X(88) - pdfmetrics.stringWidth('Bold', 'Serif', s.d(14)) / 2, s.Y(34)); t.textOut('Bold'); cv.drawText(t); cv.restoreState()
    s.text(32, 46, 'real', 4.2, 'g', 'Inter-SemiBold', 'c'); s.text(88, 46, 'faux (smeared)', 4.2, 'r', 'Inter-SemiBold', 'c')
    s.text(32, 64, 'Italic', 11, 'x', 'Serif-Italic', 'c')
    cv.saveState(); cv.translate(s.X(88), s.Y(64)); cv.transform(1, 0, 0.25, 1, 0, 0); cv.setFont('Serif', s.d(11)); cv.setFillColor(C('x')); cv.drawCentredString(0, 0, 'Italic'); cv.restoreState()

# ================= 4. TEXT HIERARCHY & LAYOUT =================
section('Text Hierarchy & Layout', 'Roles text plays on a page, and how lines break and align.')

@T('Heading levels', 'H1–H6', 'Ranked titles that outline a page, from H1 down to H6.', '<h1>…<h6> · text-4xl font-bold')
def _(s):
    hs = [(13, 'H1'), (10.4, 'H2'), (8.4, 'H3'), (7, 'H4'), (6, 'H5'), (5.2, 'H6')]
    y = 4
    for sz, l in hs:
        y += sz * 1.12
        s.text(8, y, 'Heading', sz, 'x', 'Inter-Bold'); s.text(110, y, l, 4.2, 'a', 'Mono', 'r')

@T('Eyebrow', 'overline · kicker', 'Small uppercase label above a heading that sets context.', 'text-xs uppercase tracking-widest')
def _(s):
    chars(s, 10, 24, 'PRICING', 'Inter-Bold', 5.2, 'a', 0.18)
    s.text(10, 37, 'Plans for every team', 10, 'x', 'Inter-Bold')
    s.text(10, 47, 'Start free, upgrade when you grow.', 5.2, 'd', 'Inter-Regular')
    s.rect(8, 18, 30, 8, None, 'a', r=1, dash=0.8, lw=0.4)

@T('Lead', 'lede · intro paragraph', 'Larger first paragraph that summarizes the page before body text.', 'text-xl text-muted-foreground')
def _(s):
    s.text(8, 16, 'Shipping faster', 9.6, 'x', 'Inter-Bold')
    for i, t in enumerate(['A short, larger intro that', 'sets up the whole story.']): s.text(8, 27 + i * 8, t, 6.4, 'k', 'Inter-Regular')
    for i, t in enumerate(['Body copy follows at the normal size and carries the', 'details, examples, and evidence for the reader.']): s.text(8, 49 + i * 6.4, t, 4.4, 'd', 'Inter-Regular')

@T('Body text', 'paragraph', 'Default running text: regular weight, about 16px, generous leading.', 'text-base leading-7')
def _(s):
    t = ['Body text does the heavy lifting.', 'It should be set at a size and', 'line height that people can read', 'for minutes without strain, in a', 'color with strong contrast.']
    for i, ln in enumerate(t): s.text(8, 16 + i * 10, ln, 6.6, 'x', 'Inter-Regular')

@T('Caption', None, 'Small muted text describing an image, figure, or table.', 'text-sm text-muted-foreground')
def _(s):
    s.img(12, 6, 96, 48, 'al', None)
    s.text(12, 62, 'Fig. 2: Sunrise over the harbor, 6:04 am.', 4.8, 'd', 'Inter-Regular')

@T('Label', 'form label', 'Short text naming a field or control, set above or beside it.', 'text-sm font-medium')
def _(s):
    s.text(16, 24, 'Email address', 6, 'x', 'Inter-SemiBold'); s.rect(16, 28, 88, 13, 'w', 'd', r=2, lw=0.6)
    s.text(20, 36.6, 'you@example.com', 5.4, 'd', 'Inter-Regular')
    s.text(16, 52, 'Used for receipts only.', 4.6, 'd', 'Inter-Regular')

@T('Pull quote', 'blockquote', 'Short excerpt set large to break up long text and add emphasis.', '<blockquote> text-2xl italic')
def _(s):
    s.line(12, 14, 12, 56, 'a', 1.6)
    for i, t in enumerate(['\u201cSimplicity is the', 'ultimate sophisti-', 'cation.\u201d']): s.text(18, 24 + i * 11, t, 9.4, 'x', 'Instrument-Italic')
    s.text(18, 66, '\u2014 attributed to da Vinci', 4.6, 'd', 'Inter-Medium')

@T('Text alignment', None, 'Left, center, right, or justified alignment of lines in a block.', 'text-center · text-right')
def _(s):
    lines = [30, 22, 27, 16]
    for col, al in enumerate(('l', 'c', 'r')):
        x0 = 6 + col * 38; w = 32
        s.rect(x0, 14, w, 40, 'l', None, r=2)
        for i, L in enumerate(lines):
            L = L * 0.9
            xx = x0 + 3 if al == 'l' else (x0 + (w - L) / 2 if al == 'c' else x0 + w - 3 - L)
            s.bar(xx, 19 + i * 8, L - 3, 'k', 2.6)
        s.text(x0 + w / 2, 64, ['left', 'center', 'right'][col], 4.6, 'a', 'Mono', 'c')

@T('Ragged vs justified', None, 'Ragged-right edges vs justified blocks that can open rivers of space.', 'text-left · text-justify')
def _(s):
    words = [[9, 6, 12, 5], [7, 13, 8], [11, 5, 9, 6], [10, 12, 4]]
    for col in range(2):
        x0 = 8 + col * 56; W = 48
        for i, row in enumerate(words):
            y = 18 + i * 9
            if col == 0:
                xx = x0
                for wd in row: s.bar(xx, y, wd, 'k', 2.6); xx += wd + 2
            else:
                tot = sum(row); gap = (W - tot) / (len(row) - 1); xx = x0
                for wd in row:
                    s.bar(xx, y, wd, 'k', 2.6); xx += wd
                    if xx < x0 + W - 1: s.rect(xx, y - 0.6, gap, 3.8, 'rl', None, r=0.4) if gap > 4 else None; xx += gap
        s.text(x0 + W / 2, 64, ['ragged right', 'justified (rivers)'][col], 4.4, 'a' if col == 0 else 'r', 'Inter-SemiBold', 'c')

@T('Text balance', 'balanced wrap', 'Evens out line lengths in short headings so no line is stranded.', 'text-balance · text-wrap: balance')
def _(s):
    s.text(6, 20, 'Build interfaces your users', 6.6, 'x', 'Inter-Bold'); s.text(6, 28, 'love', 6.6, 'x', 'Inter-Bold')
    s.text(110, 20, 'default', 4, 'r', 'Inter-SemiBold', 'r')
    s.line(4, 37, 116, 37, 'l', 0.5)
    s.text(60, 50, 'Build interfaces', 6.6, 'x', 'Inter-Bold', 'c'); s.text(60, 58, 'your users love', 6.6, 'x', 'Inter-Bold', 'c')
    s.text(110, 70, 'balanced', 4, 'a', 'Inter-SemiBold', 'r')

@T('Text pretty', 'pretty wrap', 'Avoids a lone short word on the last line of paragraphs.', 'text-pretty · text-wrap: pretty')
def _(s):
    a = ['Good wrapping keeps the last line', 'of a paragraph from holding just', 'one.']
    b = ['Good wrapping keeps the last', 'line of a paragraph from', 'holding just one.']
    for i, t in enumerate(a): s.text(6, 14 + i * 7, t, 5, 'k', 'Inter-Regular')
    s.rect(5, 23.4, 11, 6.4, None, 'r', r=1, lw=0.5)
    for i, t in enumerate(b): s.text(6, 48 + i * 7, t, 5, 'k', 'Inter-Regular')
    s.text(114, 14, 'default', 4, 'r', 'Inter-SemiBold', 'r'); s.text(114, 48, 'pretty', 4, 'a', 'Inter-SemiBold', 'r')

@T('Orphans & widows', None, 'Single lines stranded at the top or bottom of a column or page.', 'orphans: 2 · widows: 2')
def _(s):
    for col in range(2):
        x0 = 8 + col * 56
        s.rect(x0, 8, 48, 62, 'w', 'm', r=2, lw=0.5)
        if col == 0:
            for i in range(6): s.bar(x0 + 4, 14 + i * 6, 40 - (i == 5) * 10, 'k', 2.4)
            s.bar(x0 + 4, 60, 30, 'r', 2.4); s.text(x0 + 24, 67, 'orphan', 3.8, 'r', 'Inter-SemiBold', 'c')
        else:
            s.bar(x0 + 4, 14, 18, 'r', 2.4); s.text(x0 + 30, 16, 'widow', 3.8, 'r', 'Inter-SemiBold')
            for i in range(6): s.bar(x0 + 4, 26 + i * 6, 40 - (i == 5) * 14, 'k', 2.4)

@T('Truncation', 'text-overflow: ellipsis', 'Cuts overflow with an ellipsis after one line or N lines.', 'truncate · line-clamp-2')
def _(s):
    s.rect(8, 14, 104, 12, 'w', 'd', r=2, lw=0.5); s.text(12, 22, 'Quarterly-planning-notes-final-v…', 5.6, 'x', 'Inter-Medium')
    s.rect(8, 34, 104, 22, 'w', 'd', r=2, lw=0.5)
    s.text(12, 42, 'Long descriptions wrap to two lines and', 5.2, 'k', 'Inter-Regular'); s.text(12, 50, 'then stop with an ellipsis so cards…', 5.2, 'k', 'Inter-Regular')
    s.text(12, 66, 'truncate', 4.4, 'a', 'Mono'); s.text(60, 66, 'line-clamp-2', 4.4, 'a', 'Mono')

@T('Hyphenation', None, 'Breaks long words across lines with a hyphen to tame ragged edges.', 'hyphens-auto')
def _(s):
    s.rect(30, 8, 60, 62, 'w', 'm', r=2, lw=0.5)
    for i, t in enumerate(['Internationaliz-', 'ation and acces-', 'sibility guide-', 'lines often need', 'automatic hy-', 'phenation.']):
        s.text(34, 18 + i * 9, t, 6, 'x', 'Inter-Regular')
        if t.endswith('-'): s.text(34 + tw(s, t[:-1], 'Inter-Regular', 6), 18 + i * 9, '-', 6, 'a', 'Inter-Bold')

@T('Drop cap', 'initial', 'Oversized first letter spanning several lines at a story\u2019s start.', 'first-letter:text-5xl')
def _(s):
    s.text(8, 36.2, 'O', 29, 'a', 'Garamond')
    for i, t in enumerate(['nce upon a time, in a', 'quiet harbor town, a', 'small press began to', 'print books by hand,']):
        s.text(31, 16 + i * 6.6, t, 5.6, 'x', 'Garamond')
    for i, t in enumerate(['one page at a time, for anyone', 'who would sit still and read.']): s.text(8, 47 + i * 6.6, t, 5.6, 'x', 'Garamond')

@T('Underline offset', 'text decoration', 'Distance, thickness, and color of underlines on links.', 'underline-offset-4 decoration-2')
def _(s):
    s.text(14, 28, 'Read the docs', 9, 'a', 'Inter-SemiBold'); s.line(14, 29.4, 14 + tw(s, 'Read the docs', 'Inter-SemiBold', 9), 29.4, 'a', 0.45)
    s.text(14, 52, 'Read the docs', 9, 'a', 'Inter-SemiBold'); s.line(14, 55.4, 14 + tw(s, 'Read the docs', 'Inter-SemiBold', 9), 55.4, 'am', 1.4)
    s.text(110, 28, 'default', 4, 'd', 'Mono', 'r'); s.text(110, 52, 'offset-4', 4, 'a', 'Mono', 'r')
