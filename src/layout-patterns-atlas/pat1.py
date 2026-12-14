from kit import *
SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc, parts=None):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, parts, fn)); return fn
    return deco

# ================= 1. MARKETING =================
section('Marketing Pages', 'Public pages that explain, persuade, and convert visitors.')

@T('Landing page', 'marketing page · homepage', 'Single page that pitches one product and drives one call to action.',
   'navbar · hero · logo cloud · feature grid · testimonial · CTA band · footer')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w)
    s.rect(x, y, w, 30, 'al', None, r=0)
    s.bar(x + 30, y + 6, 96, 'x', 4.4); s.bar(x + 44, y + 12.5, 68, 'x', 4.4); s.bar(x + 40, y + 19.5, 76, 'am', 2)
    s.btn(x + 56, y + 23.5, 20, 5.5); s.btn(x + 79, y + 23.5, 20, 5.5, kind='outline')
    y += 32
    for i in range(6): s.bar(x + 18 + i * 21, y + 1, 14, 'm', 2.4)
    y += 7
    for i in range(3):
        cx = x + 8 + i * 48
        s.rect(cx, y, 44, 22, 'w', 'm', r=2, lw=0.5); s.rect(cx + 3, y + 3, 6, 6, 'al', None, r=1.5)
        s.bar(cx + 3, y + 12, 22, 'k', 2); para(s, cx + 3, y + 16, 34, 2, 3, 'm', 1.5)
    y += 25
    s.rect(x, y, w, 98 - y, 'x', None, r=0); s.bar(x + 8, y + 2.6, 40, 'w', 2.4); s.btn(x + w - 30, y + 1.2, 22, 4.6)

@T('Pricing page', 'plans page · pricing table', 'Side-by-side plan cards with prices, feature lists, and one highlighted tier.',
   'segmented control (monthly/yearly) · pricing cards · badge · feature list · FAQ accordion')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w)
    s.bar(x + 52, y + 5, 52, 'x', 4); s.rect(x + 60, y + 12, 36, 6, 'l', None, r=3); s.rect(x + 61, y + 13, 17, 4, 'w', None, r=2)
    y += 22
    for i in range(3):
        cx = x + 12 + i * 46; hi = i == 1
        if hi: s.shadow(cx, y - 3, 40, 56, 3, 2)
        s.rect(cx, y - (3 if hi else 0), 40, 56 + (3 if hi else 0), 'w', 'a' if hi else 'm', r=3, lw=1 if hi else 0.5)
        if hi: s.rect(cx + 12, y - 5.5, 16, 5, 'a', None, r=2.5); s.bar(cx + 15, y - 3.9, 10, 'w', 1.6)
        s.bar(cx + 4, y + 4, 14, 'k', 2.2); s.bar(cx + 4, y + 9, 18, 'x', 5)
        for j in range(5):
            s.circ(cx + 5.5, y + 20 + j * 5, 1.2, 'g' if j < 3 + i else 'm', None); s.bar(cx + 9, y + 19.2 + j * 5, 22 - (j % 2) * 5, 'd', 1.6)
        s.btn(cx + 4, y + 46, 32, 6, kind='primary' if hi else 'outline')

@T('Feature page', 'product tour · solution page', 'Deep dive on one capability: alternating image and copy rows.',
   'hero · zig-zag (alternating) sections · screenshot · stat row · CTA band')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w)
    s.bar(x + 8, y + 6, 60, 'x', 4); para(s, x + 8, y + 13, 60, 2, 3.4)
    s.img(x + 86, y + 4, 62, 18, 'al', None)
    y += 26
    for i in range(2):
        ry = y + i * 24
        if i % 2 == 0: s.img(x + 8, ry, 62, 20, 'l', 'm'); tx = x + 80
        else: s.img(x + 86, ry, 62, 20, 'l', 'm'); tx = x + 8
        s.rect(tx, ry + 2, 8, 3, 'al', None, r=1.5); s.bar(tx, ry + 7, 44, 'x', 3); para(s, tx, ry + 12.5, 56, 2, 3.2)
    y += 49
    for i in range(3): s.bar(x + 22 + i * 44, y + 1, 18, 'a', 3.4); s.bar(x + 20 + i * 44, y + 6, 22, 'd', 1.6)

@T('About page', 'company · team page', 'Mission, story, and team grid that builds trust in who is behind it.',
   'hero · timeline · team grid · avatar · stat row · footer')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w)
    s.bar(x + 8, y + 6, 70, 'x', 4.4); para(s, x + 8, y + 14, 70, 3, 3.4)
    s.img(x + 90, y + 4, 58, 24, 'al', None)
    y += 32
    s.bar(x + 8, y, 30, 'k', 2.6); y += 6
    for i in range(6):
        cx = x + 8 + (i % 6) * 24.5
        avatar_big(s, cx + 9, y + 9, 7.5, ['am', 'pl', 'gl', 'yl', 'am', 'pl'][i])
        s.bar(cx + 2, y + 20, 14, 'k', 1.8); s.bar(cx + 4, y + 23.5, 10, 'd', 1.4)
    y += 30
    footer(s, x, y, w, 98 - y, 'l', 4)

@T('Blog index', 'news · articles list', 'Grid or list of posts with a featured story on top.',
   'featured card · card grid · tag filter chips · pagination · newsletter signup')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w)
    y += 4
    s.img(x + 8, y, 74, 34, 'al', None)
    s.rect(x + 88, y + 2, 14, 4, 'al', None, r=2); s.bar(x + 88, y + 10, 56, 'x', 3.6); s.bar(x + 88, y + 16, 44, 'x', 3.6)
    para(s, x + 88, y + 23, 56, 2, 3.2); s.avatar(x + 90, y + 32, 2.2); s.bar(x + 94, y + 31, 20, 'd', 1.6)
    y += 39
    x0 = x + 8
    for i, l in enumerate((12, 16, 10, 14, 12)):
        s.rect(x0, y, l, 4.6, 'a' if i == 0 else 'w', None if i == 0 else 'm', r=2.3, lw=0.5); x0 += l + 3
    y += 8
    for i in range(4): cardg(s, x + 8 + i * 36.5, y, 32, 98 - y - 4)

@T('Waitlist page', 'coming soon · pre-launch', 'Minimal teaser with one email field to join the list.',
   'centered container · headline · input + button · social proof avatars')
def _(s):
    x, y, w, h = browser(s, fill='x')
    s.clip(x, y, w, h, 3)
    s.circ(x + 30, y + 20, 30, 'a', None, alpha=0.35); s.circ(x + 130, y + 80, 34, 'p', None, alpha=0.25)
    s.unclip()
    s.circ(x + 78, y + 14, 3, 'w', None)
    s.rect(x + 62, y + 22, 32, 5, '#374151', None, r=2.5); s.bar(x + 66, y + 23.7, 24, '#A5A8FB', 1.6)
    s.bar(x + 34, y + 32, 88, 'w', 5); s.bar(x + 46, y + 40, 64, 'w', 5)
    s.bar(x + 44, y + 50, 68, '#6B7280', 1.8)
    s.rect(x + 36, y + 57, 84, 9, 'w', None, r=4.5); s.bar(x + 41, y + 60.6, 30, 'm', 1.8); s.rect(x + 92, y + 58.4, 27, 6.2, 'a', None, r=3.1)
    for i in range(4): s.circ(x + 60 + i * 4.4, y + 74, 2.6, ['am', 'pl', 'gl', 'yl'][i], 'x', 0.6)
    s.bar(x + 80, y + 73, 22, '#6B7280', 1.8)

# ================= 2. CONTENT & READING =================
section('Content & Reading', 'Long-form, reference, and media pages people read or watch.')

@T('Article page', 'blog post · story', 'Readable single column with title, byline, body, and related links.',
   'max-width (measure) column · byline · hero image · pull quote · share bar · related cards')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    cx = x + 38; cw = 80
    s.rect(cx, y + 4, 10, 3.4, 'al', None, r=1.7)
    s.bar(cx, y + 10, cw, 'x', 4.2); s.bar(cx, y + 16, cw * 0.7, 'x', 4.2)
    s.avatar(cx + 2.5, y + 25, 2.5); s.bar(cx + 7, y + 24, 24, 'd', 1.8)
    s.img(cx, y + 30, cw, 22, 'al', None)
    para(s, cx, y + 56, cw, 4, 3.6)
    s.line(cx + 1, y + 72, cx + 1, y + 80, 'a', 1.2); s.bar(cx + 5, y + 73, 60, 'k', 2.6); s.bar(cx + 5, y + 77.5, 44, 'k', 2.6)
    for i in range(4): s.circ(x + 22, y + 34 + i * 7, 2.4, 'w', 'm', 0.5)

@T('Docs page', 'documentation · reference', 'Three-column docs: nav tree, content with code blocks, on-page TOC.',
   'side nav (tree) · breadcrumbs · code block with copy · callout · table of contents (scrollspy) · prev/next')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    s.rect(x + 88, y - 8, 46, 6, 'l', None, r=3)
    s.rect(x, y, 32, 98 - y, 'l', None, r=0)
    yy = y + 5
    for i in range(9):
        if i in (0, 5): s.bar(x + 4, yy, 12, 'k', 1.8); yy += 5; continue
        if i == 2: s.rect(x + 2, yy - 1.4, 28, 5, 'al', None, r=1)
        s.bar(x + 7, yy, 16, 'a' if i == 2 else 'd', 1.6); yy += 5.4
    mx = x + 38
    s.bar(mx, y + 4, 30, 'd', 1.6); s.bar(mx, y + 9, 60, 'x', 4); para(s, mx, y + 17, 76, 2, 3.4)
    s.rect(mx, y + 26, 80, 20, 'x', None, r=2)
    for i in range(4): s.bar(mx + 4, y + 30 + i * 3.6, [30, 50, 40, 24][i], ['#A5A8FB', '#86EFAC', '#D1D5DB', '#FBBF24'][i], 1.6)
    s.rect(mx + 70, y + 28, 7, 4.4, '#374151', None, r=1)
    s.rect(mx, y + 50, 80, 11, 'al', None, r=2); s.line(mx + 0.6, y + 50.6, mx + 0.6, y + 60.4, 'a', 1.2); s.bar(mx + 4, y + 53.8, 56, 'a', 1.8)
    para(s, mx, y + 66, 76, 2, 3.4)
    s.rect(mx, y + 75, 36, 9, 'w', 'm', r=2, lw=0.5); s.rect(mx + 44, y + 75, 36, 9, 'w', 'm', r=2, lw=0.5)
    tx = x + 126
    s.bar(tx, y + 5, 16, 'd', 1.4)
    s.line(tx, y + 9, tx, y + 34, 'm', 0.5)
    for i in range(5):
        if i == 1: s.line(tx, y + 9.5 + i * 5, tx, y + 13 + i * 5, 'a', 1)
        s.bar(tx + 2.5, y + 10 + i * 5, 16 - (i % 2) * 4, 'a' if i == 1 else 'd', 1.6)

@T('Help center', 'knowledge base · support', 'Big search field over topic cards that route to help articles.',
   'hero search bar · category cards · popular articles list · contact CTA')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.rect(x, y, w, 26, 'a', None, r=0)
    s.bar(x + 50, y + 5, 56, 'w', 3.6)
    s.rect(x + 30, y + 12, 96, 9, 'w', None, r=4.5); s.search(x + 36, y + 16.5, 1.8, 'k', 0.8); s.bar(x + 41, y + 15.6, 30, 'm', 1.8)
    y += 30
    for i in range(6):
        cx = x + 8 + (i % 3) * 48; cy = y + (i // 3) * 17
        s.rect(cx, cy, 44, 14.5, 'w', 'm', r=2, lw=0.5); s.rect(cx + 3, cy + 3.2, 8, 8, 'al', None, r=2)
        s.bar(cx + 14, cy + 4, 20, 'k', 2); s.bar(cx + 14, cy + 8.4, 24, 'm', 1.6)
    y += 36
    s.bar(x + 8, y, 30, 'k', 2); s.search(x + 10, y + 6, 0.9, 'd', 0.5); s.bar(x + 14, y + 5, 50, 'a', 1.6)
    s.btn(x + w - 34, y - 1, 26, 6, kind='outline')

@T('Changelog', 'release notes · what\'s new', 'Reverse-chronological list of dated releases with tagged changes.',
   'timeline · date column · version badge · tags (New / Fixed / Improved) · image')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.bar(x + 8, y + 5, 40, 'x', 4)
    s.line(x + 40, y + 14, x + 40, 98, 'm', 0.6)
    for i in range(3):
        ry = y + [13, 40, 60][i]
        s.bar(x + 8, ry, 22, 'd', 1.8); s.rect(x + 8, ry + 4, 14, 4.4, 'al', None, r=2.2)
        s.circ(x + 40, ry + 1, 2, 'a' if i == 0 else 'w', None if i == 0 else 'd', 0.6)
        s.bar(x + 48, ry - 0.6, 50, 'x', 3)
        if i == 0: s.img(x + 48, ry + 5, 60, 16, 'al', None)
        tags = [('gl', 'g'), ('al', 'a'), ('rl', 'r')]
        for j in range(2 if i != 1 else 3):
            ty = ry + (21 if i == 0 else 5) + j * 0 
            if i == 0:
                s.rect(x + 112 + 0, ry + 5 + j * 6, 10, 3.8, tags[j][0], None, r=1.9); s.bar(x + 125, ry + 5.9 + j * 6, 24, 'd', 1.6)
            else:
                s.rect(x + 48, ry + 5 + j * 5.6, 10, 3.8, tags[j][0], None, r=1.9); s.bar(x + 61, ry + 5.9 + j * 5.6, 50 - j * 8, 'd', 1.6)

@T('FAQ page', 'questions · Q&A', 'Grouped common questions, each expanding to its answer.',
   'search bar · category tabs · accordion · contact support card')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.bar(x + 48, y + 5, 60, 'x', 4); s.rect(x + 40, y + 12, 76, 7, 'w', 'd', r=3.5, lw=0.5)
    y += 24
    for i, l in enumerate((18, 16, 20, 14)):
        s.bar(x + 34 + i * 24, y, l, 'a' if i == 0 else 'd', 2)
    s.line(x + 30, y + 4, x + 126, y + 4, 'm', 0.5); s.line(x + 34, y + 4, x + 52, y + 4, 'a', 1)
    y += 7
    for i in range(5):
        op = i == 1
        hh = 16 if op else 7
        s.rect(x + 30, y, 96, hh, 'w', 'a' if op else 'm', r=1.6, lw=0.8 if op else 0.5)
        s.bar(x + 34, y + 2.6, 50 - (i * 7) % 20, 'a' if op else 'k', 1.8); s.chev(x + 121, y + 3.5, 'up' if op else 'down', 1.2, 'k', 0.6)
        if op: para(s, x + 34, y + 8, 80, 2, 3.2)
        y += hh + 2

@T('Gallery', 'portfolio · photo grid', 'Image-first grid that opens items in a full-screen lightbox.',
   'masonry or uniform grid · filter chips · hover overlay · lightbox (modal) with arrows')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.clip(x, y, w, 98 - y, 0)
    hs = [[20, 30, 24], [30, 18, 30], [24, 26, 22], [18, 30, 28]]
    for ci, col in enumerate(hs):
        yy = y + 3
        for j, hh in enumerate(col):
            s.img(x + 5 + ci * 38, yy, 35, hh, ['al', 'l', 'pl', 'gl', 'yl', 'l'][(ci + j) % 6], None)
            yy += hh + 3
    s.unclip()
    scrim(s, x + 81, y + 3 + 0, 0, 0)
    s.rect(x + 43, y + 35, 35, 18, 'x', None, r=2, alpha=0.45); s.circ(x + 60.5, y + 44, 4, 'w', None); s.plus(x + 60.5, y + 44, 1.8, 'x', 0.8)

@T('Search results', 'SERP · results page', 'Query bar, filters, and ranked result rows with highlighted matches.',
   'search bar · result count · filter sidebar · facets (checkbox) · result list · pagination')
def _(s):
    x, y, w, h = browser(s)
    s.circ(x + 7, y + 6, 2.4, 'k', None)
    s.rect(x + 14, y + 2.5, 80, 7, 'w', 'a', r=3.5, lw=0.8); s.search(x + 18.5, y + 6, 1.4, 'a', 0.7); s.bar(x + 22, y + 5.1, 20, 'x', 1.8)
    s.line(x, y + 12, x + w, y + 12, 'l', 0.6)
    y += 15
    s.bar(x + 8, y, 30, 'd', 1.6)
    for g in range(2):
        gy = y + 6 + g * 26
        s.bar(x + 8, gy, 16, 'k', 1.8)
        for j in range(4):
            on = (g + j) % 3 == 0
            s.rect(x + 8, gy + 4 + j * 5, 3, 3, 'a' if on else 'w', None if on else 'd', r=0.6, lw=0.4); s.bar(x + 13, gy + 4.6 + j * 5, 18 - j * 2, 'd', 1.6)
    rx = x + 44
    for i in range(5):
        ry = y + 1 + i * 15.5
        s.bar(rx, ry, 30, 'g', 1.4); s.bar(rx, ry + 3.4, 56, 'a', 2.6)
        s.bar(rx, ry + 8, 26, 'm', 1.6); s.rect(rx + 27, ry + 7.6, 14, 2.4, 'yl', None, r=0.4); s.bar(rx + 42, ry + 8, 50, 'm', 1.6)
        s.bar(rx, ry + 11.2, 70, 'm', 1.6)

@T('Watch page', 'video player page · media page', 'Large player with title and actions, plus an up-next list beside it.',
   'video player (scrubber, controls) · channel row with avatar · action buttons · up-next list · comments')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=0, cta=False)
    s.rect(x + 48, y - 7.6, 60, 5.2, 'w', 'd', r=2.6, lw=0.5)
    px, pw = x + 6, 100
    s.rect(px, y + 4, pw, 52, 'x', None, r=2)
    s.pline([(px + 46, y + 23), (px + 46, y + 37), (px + 57, y + 30)], c=None, fill='w', close=True)
    s.rect(px + 4, y + 50, pw - 8, 1.4, '#4B5563', None, r=0.7); s.rect(px + 4, y + 50, 38, 1.4, 'r', None, r=0.7); s.circ(px + 42, y + 50.7, 1.6, 'r', None)
    s.bar(px, y + 60, 70, 'x', 3.2)
    s.avatar(px + 3, y + 69, 3); s.bar(px + 8, y + 67, 22, 'k', 1.8); s.btn(px + 34, y + 66, 14, 5, kind='primary')
    for i in range(3): s.rect(px + 60 + i * 14, y + 66, 12, 5, 'l', None, r=2.5)
    para(s, px, y + 77, 96, 2, 3.4, 'l')
    for i in range(5):
        ry = y + 4 + i * 16
        s.rect(x + 112, ry, 20, 12, 'l' if i else 'al', None, r=1.5); s.bar(x + 134, ry + 1, 18, 'k', 1.8); s.bar(x + 134, ry + 5, 14, 'd', 1.5)

@T('Legal page', 'terms · privacy policy', 'Long numbered text with a sticky TOC and last-updated date.',
   'sticky table of contents · numbered headings · max-width column · anchor links · back to top')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.bar(x + 50, y + 5, 50, 'x', 4); s.bar(x + 50, y + 11.5, 28, 'd', 1.6)
    s.rect(x + 8, y + 18, 32, 50, 'l', None, r=2)
    for i in range(7):
        if i == 2: s.line(x + 8.6, y + 21.5 + i * 6.4, x + 8.6, y + 25 + i * 6.4, 'a', 1.2)
        s.text(x + 11, y + 24 + i * 6.4, f'{i+1}.', 3.4, 'a' if i == 2 else 'd', 'Mono'); s.bar(x + 16, y + 22.4 + i * 6.4, 18 - (i % 3) * 3, 'a' if i == 2 else 'd', 1.5)
    yy = y + 19
    for k in range(3):
        s.text(x + 50, yy + 2.6, f'{k+1}.', 4, 'x', 'Inter-Bold'); s.bar(x + 55, yy, 40, 'x', 2.6)
        yy = para(s, x + 50, yy + 6, 92, 4, 3.4) + 2.4
    s.circ(x + 146, y + 80, 4, 'w', 'm', 0.6); s.chev(x + 146, y + 80, 'up', 1.4, 'k', 0.7)

# ================= 3. APP SCREENS =================
section('App Screens', 'The everyday working screens inside a logged-in product.')

@T('Dashboard', 'overview · home · analytics dashboard', 'At-a-glance KPIs, charts, and recent activity in one screen.',
   'app shell · side nav · KPI cards · line chart · bar chart · recent activity table · date range picker')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 98 - y, 28, 6, 0)
    s.rect(sx, y, w - 28, 91, 'l', None, r=0)
    s.bar(sx + 6, y + 4, 30, 'x', 3.2); s.rect(sx + 86, y + 3, 30, 6, 'w', 'm', r=1.5, lw=0.5); s.rect(sx + 98.6, y + 4.6, 2.6, 2.6, None, 'k', r=0.5, lw=0.5)
    for i in range(4): kpi(s, sx + 6 + i * 29.5, y + 12, 27, 16, ['g', 'g', 'r', 'g'][i])
    chart(s, sx + 6, y + 31, 72, 32, 'line'); chart(s, sx + 81, y + 31, 41, 32, 'bar')
    s.rect(sx + 6, y + 66, 116, 22, 'w', 'm', r=2, lw=0.5)
    table(s, sx + 6, y + 66, 116, 2, rh=7, status=2)

@T('Settings page', 'preferences · account settings', 'Grouped options in sections with a secondary nav and save bar.',
   'side nav (settings sections) · section headers · form rows · switch · select · danger zone · sticky save bar')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 40, 91, 'l', None, r=0); s.line(x + 40, y, x + 40, 98, 'm', 0.5)
    s.bar(x + 5, y + 5, 16, 'x', 2.6)
    for i in range(7):
        if i == 1: s.rect(x + 3, y + 11.4 + i * 6, 34, 5.4, 'w', 'm', r=1.2, lw=0.4)
        s.bar(x + 6, y + 13 + i * 6, 20 - (i % 3) * 3, 'a' if i == 1 else 'd', 1.8)
    mx = x + 48; mw = 100
    s.bar(mx, y + 5, 30, 'x', 3.4); s.bar(mx, y + 11, 56, 'd', 1.6); s.line(mx, y + 15.5, mx + mw, y + 15.5, 'm', 0.5)
    for i in range(4):
        ry = y + 19 + i * 11
        s.bar(mx, ry + 1, 26, 'k', 2); s.bar(mx, ry + 5, 40, 'm', 1.6)
        if i in (0, 2):
            on = i == 0; s.rect(mx + mw - 12, ry + 1, 10, 5.4, 'a' if on else 'm', None, r=2.7); s.circ(mx + mw - (4.7 if on else 9.3), ry + 3.7, 2.1, 'w', None)
        else:
            s.rect(mx + mw - 34, ry, 34, 7, 'w', 'd', r=1.4, lw=0.5); s.chev(mx + mw - 4, ry + 3.5, 'down', 1, 'k', 0.5)
        s.line(mx, ry + 9.5, mx + mw, ry + 9.5, 'l', 0.4)
    s.rect(mx, y + 64, mw, 12, 'rl', 'r', r=2, lw=0.5); s.bar(mx + 4, y + 67, 24, 'r', 2); s.btn(mx + mw - 24, y + 66.5, 20, 7, kind='danger')
    s.rect(x + 40, y + 80, w - 40, 11, 'w', None, r=0); s.line(x + 40, y + 80, x + w, y + 80, 'm', 0.5)
    s.btn(x + w - 26, y + 82.5, 20, 6.5); s.btn(x + w - 49, y + 82.5, 20, 6.5, kind='outline')

@T('Profile page', 'user profile · account page', 'Cover, avatar, bio, stats, and tabbed content about one person.',
   'cover image · avatar · stat row · follow button · tabs · card grid / feed')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    s.clip(x, y, w, 26, 0); s.img(x, y, w, 26, 'al', None, r=0); s.unclip()
    avatar_big(s, x + 22, y + 27, 11)
    s.btn(x + w - 30, y + 29, 22, 6.5, kind='primary'); s.btn(x + w - 52, y + 29, 19, 6.5, kind='outline')
    s.bar(x + 10, y + 41, 40, 'x', 3.6); s.bar(x + 10, y + 47, 24, 'd', 1.8); para(s, x + 10, y + 52, 70, 2, 3.2)
    for i in range(3): s.bar(x + 10 + i * 22, y + 60, 6, 'x', 2.4); s.bar(x + 17.5 + i * 22, y + 60.4, 10, 'd', 1.6)
    for i in range(4): s.bar(x + 10 + i * 22, y + 68, 14, 'a' if i == 0 else 'd', 2)
    s.line(x, y + 72, x + w, y + 72, 'm', 0.5); s.line(x + 8, y + 72, x + 28, y + 72, 'a', 1.2)
    for i in range(4): s.img(x + 8 + i * 36, y + 75, 32, 14, ['l', 'pl', 'gl', 'yl'][i], None)

@T('Kanban workspace', 'board view · task board', 'Columns of draggable cards for tracking work through stages.',
   'toolbar (filters, view switcher) · kanban columns · cards with tags + avatars · add-card button')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 22, 6, 2)
    s.bar(sx + 6, y + 4, 34, 'x', 3.2)
    for i in range(3): s.rect(sx + 60 + i * 12, y + 3, 11, 5.4, 'al' if i == 1 else 'w', 'm', r=1.2, lw=0.4)
    for i in range(4): s.circ(sx + 104 + i * 3.8, y + 5.6, 2.2, ['am', 'pl', 'gl', 'yl'][i], 'w', 0.5)
    s.rect(sx, y + 12, w - 22, 79, 'l', None, r=0)
    for ci, n in enumerate((4, 3, 2, 1)):
        cx = sx + 4 + ci * 33
        s.circ(cx + 2, y + 17, 1.3, ['d', 'a', 'y', 'g'][ci], None); s.bar(cx + 5, y + 16.1, 14, 'k', 1.8)
        for k in range(n):
            ky = y + 21 + k * 17
            if (ci, k) == (1, 1): s.rect(cx, ky, 30, 14, None, 'am', r=1.8, dash=0.8, lw=0.5); continue
            s.rect(cx, ky, 30, 14, 'w', 'm', r=1.8, lw=0.4); s.bar(cx + 2.5, ky + 2.5, 22 - k * 3, 'k', 1.8)
            s.rect(cx + 2.5, ky + 6.5, 9, 2.6, ['al', 'gl', 'pl', 'yl'][(ci + k) % 4], None, r=1.3); s.circ(cx + 26, ky + 10.5, 1.9, 'am', None)
        s.bar(cx + 2, y + 21 + n * 17 + 1, 14, 'd', 1.6)
    s.shadow(sx + 41, y + 34, 30, 14, 2, 2); s.rect(sx + 41, y + 34, 30, 14, 'w', 'a', r=1.8, lw=0.8)
    s.bar(sx + 43.5, y + 36.5, 20, 'k', 1.8); s.rect(sx + 43.5, y + 40.5, 9, 2.6, 'pl', None, r=1.3); s.cursor(sx + 62, y + 42, 0.6)

@T('Calendar view', 'scheduler · week view', 'Time grid of days and hours with event blocks you can drag.',
   'mini month calendar · day/week/month segmented control · time grid · event blocks · now indicator')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 36, 91, 'l', None, r=0); s.line(x + 36, y, x + 36, 98, 'm', 0.5)
    s.btn(x + 4, y + 4, 22, 6.5, '+ Create', size=3.6)
    s.bar(x + 4, y + 15, 14, 'k', 1.6)
    for r in range(5):
        for c in range(7):
            cx, cy = x + 5 + c * 4, y + 20 + r * 4
            if (r, c) == (2, 3): s.circ(cx, cy, 1.8, 'a', None)
            else: s.circ(cx, cy, 0.6, 'd', None)
    for i in range(3): s.rect(x + 4, y + 44 + i * 5, 2.6, 2.6, ['a', 'g', 'p'][i], None, r=0.5); s.bar(x + 8, y + 44.4 + i * 5, 16, 'd', 1.6)
    gx = x + 44; gw = w - 48
    s.bar(gx, y + 4, 24, 'x', 3); s.rect(gx + gw - 36, y + 3, 36, 6, 'l', None, r=3); s.rect(gx + gw - 24, y + 3.6, 12, 4.8, 'w', None, r=2.4)
    dw = gw / 7
    for d in range(7):
        s.bar(gx + d * dw + 3, y + 13, 7, 'a' if d == 3 else 'd', 1.6)
    for hh in range(8):
        ly = y + 19 + hh * 9.6; s.line(gx, ly, gx + gw, ly, 'l', 0.4)
    for d in range(8): s.line(gx + d * dw, y + 17, gx + d * dw, 98, 'l', 0.4)
    ev = [(0, 1, 2, 'al', 'a'), (1, 3, 1.5, 'gl', 'g'), (3, 0.5, 2, 'al', 'a'), (3, 4, 1, 'pl', 'p'), (4, 2, 3, 'gl', 'g'), (5, 5, 1.5, 'al', 'a'), (2, 5.5, 1, 'pl', 'p')]
    for d, st, ln, f, c in ev:
        ex, ey = gx + d * dw + 0.8, y + 19 + st * 9.6
        s.rect(ex, ey, dw - 1.6, ln * 9.6 - 1, f, None, r=1); s.line(ex + 0.3, ey + 0.5, ex + 0.3, ey + ln * 9.6 - 1.5, c, 0.8)
    ny = y + 19 + 3.3 * 9.6; s.line(gx + 3 * dw, ny, gx + 4 * dw, ny, 'r', 0.8); s.circ(gx + 3 * dw, ny, 1, 'r', None)

@T('File manager', 'file browser · drive', 'Folders and files in a grid or list, with a tree and upload action.',
   'side nav (folder tree) · breadcrumbs · toolbar (view toggle, upload) · file grid / list · selection · details panel')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 32, 91, 'l', None, r=0); s.line(x + 32, y, x + 32, 98, 'm', 0.5)
    s.btn(x + 4, y + 4, 22, 6.5, '+ New', size=3.8)
    for i in range(6):
        lv = [0, 1, 1, 0, 0, 0][i]
        if i == 1: s.rect(x + 2, y + 14.6 + i * 6, 28, 5, 'al', None, r=1)
        s.rect(x + 5 + lv * 4, y + 16 + i * 6, 3.4, 2.6, 'am', None, r=0.5); s.bar(x + 10 + lv * 4, y + 16.2 + i * 6, 14 - lv * 3, 'a' if i == 1 else 'd', 1.6)
    mx = x + 38
    s.bar(mx, y + 4.5, 12, 'a', 1.8); s.chev(mx + 15, y + 5.4, 'right', 0.9, 'd', 0.5); s.bar(mx + 18, y + 4.5, 18, 'x', 1.8)
    s.rect(mx + 74, y + 3, 7, 5, 'al', None, r=1); s.rect(mx + 82, y + 3, 7, 5, 'w', 'm', r=1, lw=0.4)
    s.bar(mx, y + 13, 14, 'k', 1.6)
    for i in range(4):
        fx = mx + i * 22.5
        s.rect(fx, y + 17, 20, 9, 'w', 'm', r=1.5, lw=0.4); s.rect(fx + 2.5, y + 19.6, 4.6, 3.6, 'am', None, r=0.6); s.bar(fx + 9, y + 20.6, 8, 'k', 1.5)
    s.bar(mx, y + 31, 14, 'k', 1.6)
    for i in range(8):
        fx = mx + (i % 4) * 22.5; fy = y + 35 + (i // 4) * 28
        sel = i == 1
        s.rect(fx, fy, 20, 25, 'al' if sel else 'w', 'a' if sel else 'm', r=1.5, lw=0.8 if sel else 0.4)
        if i % 3 == 0: s.img(fx + 2, fy + 2, 16, 14, 'l', None, r=1)
        else:
            s.rect(fx + 6, fy + 3, 8, 11, 'w', 'd', r=0.8, lw=0.4); s.rect(fx + 7.5, fy + 9, 5, 2.4, ['al', 'gl', 'rl'][i % 3], None, r=0.5)
        s.bar(fx + 2, fy + 18.5, 14, 'k', 1.5); s.bar(fx + 2, fy + 21.4, 9, 'd', 1.2)
    s.rect(x + 130, y, 26, 91, 'w', None, r=0); s.line(x + 130, y, x + 130, 98, 'm', 0.5)
    s.rect(x + 133, y + 5, 20, 14, 'l', None, r=1.5); s.bar(x + 133, y + 22, 16, 'k', 1.8)
    for i in range(5): s.bar(x + 133, y + 28 + i * 5, 8, 'd', 1.3); s.bar(x + 143, y + 28 + i * 5, 9, 'k', 1.3)

@T('Document editor', 'rich text editor · Notion-style page', 'Clean writing canvas with a formatting toolbar and outline.',
   'toolbar (formatting) · editor canvas · slash command menu · block drag handle · comments sidebar · presence avatars')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.bar(x + 6, y + 3.4, 30, 'k', 1.8)
    for i in range(3): s.circ(x + 116 + i * 4, y + 4.4, 2.2, ['am', 'pl', 'gl'][i], 'w', 0.5)
    s.btn(x + 130, y + 1.6, 20, 5.6, 'Share', size=3.4)
    s.line(x, y + 8.4, x + w, y + 8.4, 'l', 0.5)
    s.rect(x + 34, y + 11, 72, 7, 'l', None, r=1.5)
    for i in range(9): s.rect(x + 37 + i * 7.4, y + 12.6, 3.8, 3.8, None, 'a' if i == 1 else 'k', r=0.6, lw=0.5)
    cx = x + 34
    s.bar(cx, y + 24, 56, 'x', 4.6)
    para(s, cx, y + 33, 72, 3, 3.6)
    s.grip(cx - 4, y + 46.8, 'd')
    s.bar(cx, y + 46, 30, 'k', 2.6); para(s, cx, y + 51, 72, 2, 3.6)
    s.bar(cx, y + 60, 2, 'x', 2.6); s.text(cx + 2.4, y + 62.2, '/', 3.6, 'a', 'Inter-Bold'); s.line(cx + 4.5, y + 59.6, cx + 4.5, y + 63, 'a', 0.5)
    s.shadow(cx, y + 65, 44, 26, 2, 2); s.rect(cx, y + 65, 44, 26, 'w', 'm', r=2)
    for i in range(4):
        if i == 0: s.rect(cx + 1.5, y + 66.5, 41, 5.6, 'al', None, r=1)
        s.rect(cx + 3.5, y + 67.6 + i * 5.6, 3.4, 3.4, 'l', 'm', r=0.6, lw=0.3); s.bar(cx + 9, y + 68.4 + i * 5.6, 16, 'a' if i == 0 else 'k', 1.6)
    s.rect(x + 116, y + 33, 34, 18, 'yl', None, r=2); s.avatar(x + 120, y + 37, 2, 'pl'); s.bar(x + 124, y + 36, 14, 'k', 1.6); para(s, x + 119, y + 41, 26, 2, 3.2, 'd', 1.4)
    s.rect(cx + 38, y + 32.5, 18, 3, 'yl', None, r=0.5)

@T('Canvas editor', 'design tool · whiteboard · Figma-style', 'Infinite canvas framed by layers, tools, and an inspector panel.',
   'toolbar (tools) · layers panel · canvas with selection handles · inspector (properties) panel · zoom control')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, w, 8, 'x', None, r=0)
    for i in range(6): s.rect(x + 50 + i * 8, y + 1.8, 5, 4.4, 'a' if i == 1 else '#374151', None, r=1)
    s.btn(x + w - 20, y + 1.6, 16, 4.8, 'Share', size=3)
    s.rect(x, y + 8, 30, 83, 'w', None, r=0); s.line(x + 30, y + 8, x + 30, 98, 'm', 0.5)
    for i in range(9):
        lv = [0, 1, 1, 1, 0, 1, 1, 0, 0][i]
        if i == 2: s.rect(x + 1, y + 11 + i * 6, 28, 5, 'al', None, r=0.8)
        s.rect(x + 3 + lv * 3, y + 12.5 + i * 6, 2.4, 2.4, None, 'a' if i == 2 else 'd', r=0.4, lw=0.4); s.bar(x + 7 + lv * 3, y + 12.8 + i * 6, 14 - lv * 2, 'a' if i == 2 else 'd', 1.5)
    s.rect(x + 30, y + 8, 94, 83, '#EEF0F3', None, r=0)
    for i in range(6):
        for j in range(5): s.circ(x + 36 + i * 16, y + 14 + j * 16, 0.4, 'd', None)
    s.rect(x + 40, y + 16, 40, 58, 'w', 'm', r=1, lw=0.4); s.bar(x + 44, y + 20, 18, 'k', 2); s.img(x + 44, y + 26, 32, 18, 'l', None, r=1); para(s, x + 44, y + 48, 30, 3, 3.2)
    s.rect(x + 86, y + 22, 30, 20, 'al', 'a', r=1, lw=0.8)
    for (a, b) in ((86, 22), (116, 22), (86, 42), (116, 42)): s.rect(x + a - 1.2, y + b - 1.2, 2.4, 2.4, 'w', 'a', r=0.3, lw=0.6)
    s.rect(x + 96, y + 44, 12, 4, 'a', None, r=1); s.cursor(x + 110, y + 34, 0.55)
    s.rect(x + 86, y + 54, 18, 14, 'pl', None, r=7)
    s.rect(x + 34, y + 84, 22, 5, 'w', 'm', r=1, lw=0.4); s.bar(x + 38, y + 85.6, 12, 'k', 1.4)
    s.rect(x + 124, y + 8, 32, 83, 'w', None, r=0); s.line(x + 124, y + 8, x + 124, 98, 'm', 0.5)
    for i in range(6):
        ry = y + 12 + i * 11
        s.bar(x + 127, ry, 12, 'k', 1.5)
        s.rect(x + 127, ry + 3, 12, 4.4, 'l', None, r=0.8); s.rect(x + 141, ry + 3, 12, 4.4, 'l', None, r=0.8)
    s.rect(x + 127, y + 80, 5, 5, 'a', None, r=0.8); s.bar(x + 134, y + 81.6, 14, 'k', 1.4)

@T('Notification center', 'activity · inbox of alerts', 'Grouped, filterable list of alerts with read/unread states and actions.',
   'popover or page · tabs (All / Mentions) · grouped list (Today, Earlier) · unread dot · inline action buttons')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    bx = x + w - 20
    s.rect(bx - 3.6, y - 8.6, 7.2, 7.2, 'al', None, r=1.6); s.circ(bx + 2.4, y - 8, 1.6, 'r', 'w', 0.4)
    px, pw = x + 62, 88
    s.shadow(px, y + 2, pw, 85, 3, 2); s.rect(px, y + 2, pw, 85, 'w', 'm', r=3)
    s.pline([(bx - 2.6, y + 2.2), (bx, y - 0.4), (bx + 2.6, y + 2.2)], c='m', fill='w', lw=0.5)
    s.bar(px + 5, y + 6, 26, 'x', 2.6); s.bar(px + pw - 26, y + 6.2, 20, 'a', 1.8)
    for i, l in enumerate((8, 14, 12)): s.bar(px + 5 + i * 16, y + 13, l, 'a' if i == 0 else 'd', 1.8)
    s.line(px, y + 17, px + pw, y + 17, 'm', 0.4); s.line(px + 4, y + 17, px + 15, y + 17, 'a', 1)
    s.bar(px + 5, y + 20.5, 10, 'd', 1.4)
    for i in range(5):
        ry = y + 24 + i * 12 + (4 if i >= 3 else 0)
        if i == 3: s.bar(px + 5, ry - 4.5, 12, 'd', 1.4)
        un = i < 2
        if un: s.rect(px + 1, ry, pw - 2, 11.6, 'al', None, r=0, alpha=0.6)
        s.avatar(px + 7, ry + 5, 2.8, ['am', 'pl', 'gl', 'yl', 'am'][i]); s.bar(px + 13, ry + 2.4, 46, 'k', 1.7); s.bar(px + 13, ry + 6, 24, 'd', 1.4)
        if un: s.circ(px + pw - 5, ry + 4, 1.2, 'a', None)
        if i == 0: s.btn(px + 13, ry + 8.4, 13, 2.8, kind='primary'); s.btn(px + 28, ry + 8.4, 13, 2.8, kind='outline')
    for i in range(4): s.rect(x + 8, y + 6 + i * 20, 48, 16, 'l', None, r=2)
