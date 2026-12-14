import sys, os, re
sys.path.insert(0, os.path.dirname(__file__))
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from sk import S, C
import kit  # noqa  (sets canvas to 160x100)
import pat1
try:
    import pat2  # noqa
    import pat3  # noqa
except ImportError:
    pass
SECTIONS = pat1.SECTIONS

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(BASE, 'fonts')
for n in ['Regular', 'Medium', 'SemiBold', 'Bold', 'ExtraBold']:
    pdfmetrics.registerFont(TTFont('Inter-' + n, os.path.join(FONTS, f'Inter-{n}.ttf')))

def _mono_path():
    candidates = [
        os.path.join(FONTS, 'IBMPlexMono-Medium.ttf'),
        '/usr/share/fonts/truetype/sand-box/google/IBM Plex Mono/IBMPlexMono-Medium.ttf',
    ]
    for p in candidates:
        if os.path.isfile(p):
            return p
    raise FileNotFoundError(
        'IBM Plex Mono Medium not found. Place IBMPlexMono-Medium.ttf in fonts/ '
        '(SIL Open Font License 1.1).'
    )

pdfmetrics.registerFont(TTFont('Mono', _mono_path()))

PW, PH = letter
M = 30
INK, MUTED, ACC = HexColor('#111827'), HexColor('#6B7280'), HexColor('#4F46E5')
COLS, GAP = 3, 10
TILE_W = (PW - 2 * M - (COLS - 1) * GAP) / COLS
TILE_H = 222
ROW_GAP = 9

XPATH = "M714.163 519.284L1160.89 0H1055.03L667.137 450.887L357.328 0H0L468.492 681.821L0 1226.37H105.866L515.491 750.218L842.672 1226.37H1200L714.163 519.284ZM569.165 687.828L521.697 619.934L144.011 79.6944H306.615L611.412 515.685L658.88 583.579L1055.08 1150.3H892.476L569.165 687.828Z"

def xlogo(c, x, y, h, color):
    sc = h / 1227.0
    toks = re.findall(r'[MLHVZ]|-?\d+\.?\d*', XPATH)
    p = c.beginPath(); cx = cy = 0; i = 0; cmd = None
    while i < len(toks):
        t = toks[i]
        if t in 'MLHVZ': cmd = t; i += 1
        if cmd == 'Z': p.close(); continue
        if cmd in 'ML':
            cx, cy = float(toks[i]), float(toks[i + 1]); i += 2
        elif cmd == 'H': cx = float(toks[i]); i += 1
        elif cmd == 'V': cy = float(toks[i]); i += 1
        X, Y = x + cx * sc, y + h - cy * sc
        if cmd == 'M': p.moveTo(X, Y); cmd = 'L'
        else: p.lineTo(X, Y)
    c.setFillColor(color); c.drawPath(p, stroke=0, fill=1, fillMode=0)

AVATAR = f'{BASE}/avatar.jpg'

def brand(c, x_right, y, dark=False):
    """@tolewis badge anchored at right edge; y = vertical center."""
    fg = HexColor('#FFFFFF') if dark else INK
    c.setFont('Inter-SemiBold', 9); tw = c.stringWidth('@tolewis', 'Inter-SemiBold', 9)
    r = 8.5; lh = 8.5
    total = 2 * r + 6 + lh * 0.98 + 4 + tw + 10
    x0 = x_right - total
    c.saveState(); c.setFillColor(HexColor('#1F2937') if dark else HexColor('#F3F4F6'))
    c.roundRect(x0 - 3, y - r - 2.5, total + 6, 2 * r + 5, r + 2.5, stroke=0, fill=1); c.restoreState()
    if os.path.exists(AVATAR):
        c.saveState(); p = c.beginPath(); p.circle(x0 + r, y, r); c.clipPath(p, stroke=0, fill=0)
        c.drawImage(AVATAR, x0, y - r, 2 * r, 2 * r); c.restoreState()
    xl = x0 + 2 * r + 6
    xlogo(c, xl, y - lh / 2, lh, fg)
    c.setFillColor(fg); c.drawString(xl + lh * 0.98 + 4, y - 3.2, '@tolewis')

def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def wrap_parts(text, font, size, width):
    toks, lines, cur = text.split(' · '), [], ''
    for t in toks:
        cand = (cur + ' · ' + t) if cur else t
        if pdfmetrics.stringWidth(cand + ' ·', font, size) <= width: cur = cand
        else:
            if cur: lines.append(cur + ' ·')
            cur = t
    if cur: lines.append(cur)
    out = []
    for ln in lines:
        out.extend(wrap(ln, font, size, width) if pdfmetrics.stringWidth(ln, font, size) > width else [ln])
    return out

def tile(c, x, y, term, alias, desc, parts, fn, num):
    c.saveState(); c.setFillColor(HexColor('#FFFFFF')); c.setStrokeColor(HexColor('#E5E7EB')); c.setLineWidth(0.6)
    c.roundRect(x, y - TILE_H, TILE_W, TILE_H, 8, stroke=1, fill=1); c.restoreState()
    sx, sw, sh = x + 6, TILE_W - 12, 112
    c.saveState(); c.setFillColor(HexColor('#F8F9FB')); c.roundRect(sx, y - 6 - sh, sw, sh, 6, stroke=0, fill=1); c.restoreState()
    s = S(c, sx + 3, y - 6 - sh + 3, sw - 6, sh - 6); fn(s); s.finish()
    tx, tw = x + 8, TILE_W - 16
    c.setFont('Mono', 6); c.setFillColor(HexColor('#9CA3AF')); c.drawRightString(x + TILE_W - 8, y - 6 - sh - 13, num)
    ty = y - 6 - sh - 14
    fs = 10.8
    while pdfmetrics.stringWidth(term, 'Inter-Bold', fs) > tw - 20 and fs > 8.6: fs -= 0.2
    c.setFont('Inter-Bold', fs); c.setFillColor(INK); c.drawString(tx, ty, term)
    yy = ty
    if alias:
        yy -= 10.5
        al = alias
        while pdfmetrics.stringWidth(al, 'Inter-Medium', 7.4) > tw and ' · ' in al: al = al.rsplit(' · ', 1)[0]
        c.setFont('Inter-Medium', 7.4); c.setFillColor(ACC); c.drawString(tx, yy, al)
    c.setFont('Inter-Regular', 7.6); c.setFillColor(HexColor('#4B5563'))
    yy -= 11
    for ln in wrap(desc, 'Inter-Regular', 7.6, tw):
        c.drawString(tx, yy, ln); yy -= 9.6
    if parts:
        pl = wrap_parts(parts, 'Inter-Medium', 6.7, tw)
        if len(pl) > 3: print('PARTS OVERFLOW:', term, len(pl))
        pl = pl[:3]
        py = y - TILE_H + 9 + (len(pl) - 1) * 8.4   # baseline of first parts line
        c.setStrokeColor(HexColor('#EEF0F3')); c.setLineWidth(0.6); c.line(tx, py + 17, x + TILE_W - 8, py + 17)
        c.setFont('Inter-Bold', 5.6); c.setFillColor(HexColor('#9CA3AF')); c.drawString(tx, py + 9, 'KEY PARTS')
        c.setFont('Inter-Medium', 6.7); c.setFillColor(HexColor('#374151'))
        for i, ln in enumerate(pl):
            c.drawString(tx, py - i * 8.4, ln)
    return yy

def page_chrome(c, pno, total, sec_i, sec, cont=False):
    c.setFillColor(HexColor('#F4F5F8')); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    # footer
    c.setStrokeColor(HexColor('#E5E7EB')); c.setLineWidth(0.6); c.line(M, 34, PW - M, 34)
    c.setFont('Inter-SemiBold', 7.5); c.setFillColor(INK); c.drawString(M, 21, 'Layout Patterns Atlas')
    c.setFont('Inter-Regular', 7.5); c.setFillColor(MUTED)
    c.drawString(M + 80, 21, '·  Name the pattern first, then its parts, when prompting a coding model')
    c.setFont('Inter-SemiBold', 7.5); c.setFillColor(INK)
    c.drawCentredString(PW / 2 + 95, 21, f'Page {pno} of {total}')
    brand(c, PW - M, 23)

def section_head(c, y, sec_i, sec, cont=False):
    # number chip
    c.setFillColor(ACC); c.roundRect(M, y - 17, 22, 20, 5, stroke=0, fill=1)
    c.setFillColor(HexColor('#FFFFFF')); c.setFont('Inter-Bold', 10.5); c.drawCentredString(M + 11, y - 10.8, f'{sec_i:02d}'[-2:] if sec_i >= 10 else str(sec_i))
    c.setFillColor(INK); c.setFont('Inter-Bold', 17); c.drawString(M + 30, y - 12.5, sec['title'] + ('  (cont.)' if cont else ''))
    tw = pdfmetrics.stringWidth(sec['title'] + ('  (cont.)' if cont else ''), 'Inter-Bold', 17)
    if M + 30 + tw + 10 + pdfmetrics.stringWidth(sec['blurb'], 'Inter-Regular', 8.5) <= PW - M:
        c.setFillColor(MUTED); c.setFont('Inter-Regular', 8.5); c.drawString(M + 30 + tw + 10, y - 12, sec['blurb'])

def cover(c, y_top, n_terms, pages):
    h = 160
    c.saveState(); c.setFillColor(HexColor('#111827')); c.roundRect(M, y_top - h, PW - 2 * M, h, 12, stroke=0, fill=1)
    # decorative grid
    c.setStrokeColor(HexColor('#FFFFFF')); c.setStrokeAlpha(0.05); c.setLineWidth(0.5)
    for i in range(1, 30): c.line(M + i * 19, y_top - h + 1, M + i * 19, y_top - 1)
    c.restoreState()
    x = M + 22
    c.setFillColor(HexColor('#A5A8FB')); c.setFont('Inter-SemiBold', 8); c.drawString(x, y_top - 28, 'AGENT DESIGN DICTIONARY  ·  COMPANION TO THE UI VISUAL DICTIONARY')
    c.setFillColor(HexColor('#FFFFFF')); c.setFont('Inter-ExtraBold', 30); c.drawString(x, y_top - 60, 'Layout Patterns Atlas')
    intro = (f'{n_terms} whole-screen patterns a coding model can build from a name alone. Name the pattern, '
             'then refine it with its key parts (terms from the UI Visual Dictionary): "a three-pane inbox with a '
             'sticky toolbar" or "a product detail page with a sticky buy box" gets the right skeleton first time.')
    c.setFont('Inter-Regular', 9); c.setFillColor(HexColor('#D1D5DB'))
    for i, ln in enumerate(wrap(intro, 'Inter-Regular', 9, (PW - M - 172 - 26) - x)):
        c.drawString(x, y_top - 80 - i * 12, ln)
    # tip pill
    c.setFillColor(HexColor('#4F46E5')); c.roundRect(x, y_top - h + 12, 300, 15, 7.5, stroke=0, fill=1)
    c.setFillColor(HexColor('#FFFFFF')); c.setFont('Inter-SemiBold', 7.6)
    c.drawString(x + 9, y_top - h + 16.8, 'TIP  ·  Name the pattern first, then its parts, when prompting a coding model')
    # contents
    cx = PW - M - 172
    c.setStrokeColor(HexColor('#374151')); c.setLineWidth(0.6); c.line(cx - 14, y_top - 20, cx - 14, y_top - h + 14)
    c.setFillColor(HexColor('#9CA3AF')); c.setFont('Inter-Bold', 6.8); c.drawString(cx, y_top - 28, 'CONTENTS')
    for i, (t, p) in enumerate(pages):
        yy = y_top - 42 - i * 10.6
        c.setFillColor(HexColor('#A5A8FB')); c.setFont('Mono', 7); c.drawString(cx, yy, f'{i+1:02d}')
        c.setFillColor(HexColor('#E5E7EB')); c.setFont('Inter-Medium', 7.6); c.drawString(cx + 15, yy, t)
        c.setFillColor(HexColor('#9CA3AF')); c.setFont('Inter-Regular', 7.6); c.drawRightString(PW - M - 18, yy, f'p.{p}')
    return y_top - h

def build(out):
    # plan pages: page 1 holds 3 rows (12 tiles) after cover, others 4 rows (16)
    flat = []
    for si, sec in enumerate(SECTIONS):
        for t in sec['terms']: flat.append((si, t))
    pages = []  # list of (sec_index, [terms], cont)
    for si, sec in enumerate(SECTIONS):
        terms = sec['terms']; i = 0; cont = False
        while i < len(terms):
            cap = 6 if not pages else 9
            pages.append((si, terms[i:i + cap], cont)); i += cap; cont = True
    total = len(pages); n_terms = len(flat)
    first_page = {}
    for pi, (si, _, cont) in enumerate(pages):
        first_page.setdefault(si, pi + 1)
    c = canvas.Canvas(out, pagesize=letter)
    c.setTitle('Layout Patterns Atlas — @tolewis'); c.setAuthor('Tim Lewis (@tolewis)')
    c.setSubject('Whole-screen UI layout patterns for prompting coding LLMs')
    num = 0
    for pi, (si, terms, cont) in enumerate(pages):
        page_chrome(c, pi + 1, total, si + 1, SECTIONS[si], cont)
        y = PH - M
        if pi == 0:
            y = cover(c, y, n_terms, [(s['title'], first_page[i]) for i, s in enumerate(SECTIONS)]) - 14
        section_head(c, y, si + 1, SECTIONS[si], cont)
        y -= 30
        for k, (term, alias, desc, parts, fn) in enumerate(terms):
            r, col = divmod(k, COLS)
            num += 1
            tile(c, M + col * (TILE_W + GAP), y - r * (TILE_H + ROW_GAP), term, alias, desc, parts, fn, f'{num:02d}')
        c.showPage()
    c.save()
    return total, n_terms

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else f'{BASE}/layout-patterns-atlas.pdf'
    t, n = build(out)
    print('pages', t, 'terms', n)
    for i, s in enumerate(SECTIONS): print(i + 1, s['title'], len(s['terms']))
