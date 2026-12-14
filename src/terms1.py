from sk import *
SECTIONS = []
def section(title, blurb):
    SECTIONS.append({'title': title, 'blurb': blurb, 'terms': []})
def T(name, alias, desc):
    def deco(fn):
        SECTIONS[-1]['terms'].append((name, alias, desc, fn)); return fn
    return deco

# ============ 1. PAGE LAYOUT & STRUCTURE ============
section('Page Layout & Structure', 'The skeleton of a screen: regions, grids, and how content is framed.')

@T('Header', None, 'Top region of a page holding logo, title, and global actions.')
def _(s):
    s.page(); s.rect(4, 4, 112, 15, 'al', None, r=0); s.line(4, 19, 116, 19, 'am')
    s.circ(13, 11.5, 3.2, 'a', None); s.bar(19, 10.2, 18, 'a')
    for x in (66, 80): s.bar(x, 10.2, 10, 'am')
    s.btn(95, 8, 15, 7)
    s.rect(12, 26, 96, 18, 'l', None); s.lines(12, 50, [80, 92, 60], step=6)

@T('Footer', None, 'Bottom region with secondary links, legal text, and contact info.')
def _(s):
    s.page(); s.lines(12, 12, [70, 92, 84, 50], step=6)
    s.rect(4, 48, 112, 26, 'al', None, r=0); s.line(4, 48, 116, 48, 'am')
    for i, x in enumerate((12, 40, 68)):
        s.bar(x, 54, 14, 'a'); s.bar(x, 60, 18, 'am'); s.bar(x, 65, 12, 'am')
    s.bar(92, 54, 16, 'am'); s.bar(12, 70, 30, 'am', 1.8)

@T('Navbar', 'top app bar', 'Horizontal bar of primary navigation links across the top.')
def _(s):
    s.page(); s.line(4, 17, 116, 17, 'm')
    s.circ(12, 10.5, 3, 'k', None)
    for i, x in enumerate((24, 40, 56, 72)):
        s.bar(x, 9.3, 11, 'a' if i == 1 else 'd')
    s.line(40, 16.6, 51, 16.6, 'a', 1.4)
    s.avatar(106, 10.5, 3.6)
    s.rect(12, 25, 96, 20, 'l', None); s.lines(12, 52, [90, 70, 84], step=6)

@T('Sidebar', 'side panel', 'Vertical column beside main content for navigation or tools.')
def _(s):
    s.page(); s.rect(4, 4, 30, 70, 'l', None, r=0); s.line(34, 4, 34, 74, 'm')
    s.bar(9, 10, 14, 'k')
    for i, y in enumerate(range(20, 64, 8)):
        if i == 1: s.rect(7, y - 2.4, 24, 7, 'al', None, r=1.5); s.bar(10, y, 16, 'a')
        else: s.bar(10, y, 15, 'd')
    s.bar(42, 11, 34, 'k', 3.2); s.rect(42, 20, 66, 24, 'l', None); s.lines(42, 51, [60, 66, 44], step=6)

@T('Hero', 'hero section', 'Large opening banner with headline, subtext, and a call to action.')
def _(s):
    s.page(); s.rect(4, 4, 112, 52, 'al', None, r=0)
    s.bar(12, 16, 50, 'x', 5); s.bar(12, 24, 40, 'x', 5); s.lines(12, 34, [46, 36], 'am', 4.5)
    s.btn(12, 44, 22, 7); s.btn(37, 44, 18, 7, kind='outline')
    s.img(68, 12, 40, 36, 'w')
    s.lines(12, 63, [40, 30], step=5); s.lines(66, 63, [40, 30], step=5)

@T('Container', None, 'Centered wrapper that caps content width and adds side padding.')
def _(s):
    s.page(fill='l'); s.rect(28, 4, 64, 70, 'w', 'a', r=0, dash=1.6, lw=0.8)
    s.bar(34, 12, 30, 'k', 3.4); s.lines(34, 21, [52, 48, 52, 36], step=5.5)
    s.rect(34, 45, 52, 22, 'l', None)
    s.arrow(5.5, 40, 27, 40, 'd', 0.7, 1.8, both=True); s.arrow(93, 40, 114.5, 40, 'd', 0.7, 1.8, both=True)

@T('Grid', '12-column grid', 'Invisible columns that align content; items span N columns.')
def _(s):
    s.page()
    for i in range(12):
        s.rect(9 + i * 8.6, 4, 6.4, 70, 'al', None, r=0, alpha=0.8)
    s.rect(9, 12, 66.6, 24, 'w', 'a', r=1.5, lw=0.9); s.rect(83.4, 12, 32.4 - 4.5, 24, 'w', 'a', r=1.5, lw=0.9)
    for i in range(3): s.rect(9 + i * 34.4, 44, 32.2, 24, 'w', 'a', r=1.5, lw=0.9)
    s.text(42, 26, 'span 8', 5, 'a', anchor='c'); s.text(97.6, 26, 'span 4', 5, 'a', anchor='c')

@T('Columns', 'multi-column', 'Content divided side-by-side into equal or weighted vertical tracks.')
def _(s):
    s.page(); s.bar(12, 11, 50, 'k', 3.4)
    for i, x in enumerate((12, 46, 80)):
        s.rect(x, 20, 28, 14, 'l', None, r=1.5)
        s.lines(x, 39, [28, 24, 28, 20, 26, 16], step=5)

@T('Gutter', None, 'Fixed gap between grid columns that keeps content from touching.')
def _(s):
    s.page()
    s.rect(12, 10, 42, 58, 'l', 'm', r=2); s.rect(66, 10, 42, 58, 'l', 'm', r=2)
    s.rect(54, 10, 12, 58, 'al', None, r=0)
    for y in range(12, 68, 4): s.line(54, y + 3, 66, y - 1, 'am', 0.6)
    s.arrow(55, 39, 65, 39, 'a', 0.9, 1.8, both=True)
    s.lines(17, 18, [30, 24, 30, 18], 'd'); s.lines(71, 18, [30, 24, 30, 18], 'd')

@T('Bento grid', None, 'Mosaic of rounded tiles in mixed sizes, like a bento box.')
def _(s):
    s.page(fill='l')
    s.rect(9, 9, 48, 38, 'al', None, r=4); s.rect(61, 9, 50, 17, 'w', None, r=4); s.rect(61, 30, 23, 17, 'w', None, r=4)
    s.rect(88, 30, 23, 39, 'a', None, r=4); s.rect(9, 51, 22, 18, 'w', None, r=4); s.rect(35, 51, 49, 18, 'w', None, r=4)
    s.bar(14, 15, 22, 'a', 3.4); s.bar(66, 15, 20, 'd'); s.bar(92, 36, 12, 'w')
    s.circ(20, 60, 4, 'am', None); s.bar(40, 58, 30, 'd')

@T('Split view', 'split pane', 'Two resizable panes side by side, separated by a divider.')
def _(s):
    s.page(); s.rect(4, 4, 50, 70, 'l', None, r=0)
    s.line(54, 4, 54, 74, 'a', 1.1); s.rect(52.4, 32, 3.2, 14, 'a', None, r=1.6)
    s.lines(10, 12, [34, 28, 36, 22, 30, 34, 26], 'd', 7.5)
    s.bar(62, 12, 30, 'k', 3.4); s.lines(62, 22, [46, 40, 46, 32], step=5.5); s.img(62, 46, 46, 22)
    s.arrow(47, 39, 51, 39, 'a', 0.6, 1.2); s.arrow(61, 39, 57, 39, 'a', 0.6, 1.2)

@T('Holy grail layout', None, 'Header, footer, and three columns: nav, main, aside.')
def _(s):
    s.page()
    s.rect(4, 4, 112, 11, 'al', None, r=0); s.rect(4, 63, 112, 11, 'al', None, r=0)
    s.rect(4, 15, 24, 48, 'l', None, r=0); s.rect(92, 15, 24, 48, 'l', None, r=0)
    for y in (15, 63): s.line(4, y, 116, y, 'am')
    s.line(28, 15, 28, 63, 'm'); s.line(92, 15, 92, 63, 'm')
    s.text(60, 11.5, 'header', 5, 'a', anchor='c'); s.text(60, 70.5, 'footer', 5, 'a', anchor='c')
    s.text(16, 41, 'nav', 5, 'k', anchor='c'); s.text(104, 41, 'aside', 5, 'k', anchor='c')
    s.text(60, 24, 'main', 5, 'k', anchor='c'); s.lines(36, 30, [48, 40, 48, 30, 44], step=5.5)

# ---- layout page 2 ----
@T('Masonry', None, 'Columns of variable-height items packed tightly, Pinterest-style.')
def _(s):
    s.page(fill='l')
    hs = [[22, 14, 26], [14, 30, 16], [28, 18, 16]]
    for ci, col in enumerate(hs):
        y = 8
        for j, h in enumerate(col):
            s.rect(9 + ci * 35, y, 32, h, 'al' if (ci + j) % 3 == 1 else 'w', None, r=2.5)
            y += h + 3

@T('Above the fold', None, 'Content visible on first load, before any scrolling.')
def _(s):
    s.rect(32, 2, 56, 76, 'w', 'm', r=3, dash=1.2)
    s.rect(32, 2, 56, 44, 'w', 'k', r=3, lw=1)
    s.bar(38, 8, 32, 'k', 3.4); s.lines(38, 16, [44, 38]); s.btn(38, 27, 18, 6.5); s.img(60, 25, 23, 16)
    s.line(14, 46, 106, 46, 'a', 0.9, dash=1.6); s.text(105, 44.2, 'fold', 5, 'a', 'Inter-SemiBold', 'r')
    s.lines(38, 52, [44, 36, 42], 'm', 5.5); s.rect(38, 68, 44, 7, 'l', None)

@T('Sticky', 'position: sticky', 'Scrolls normally, then pins to an edge once it reaches it.')
def _(s):
    s.page()
    s.lines(12, 26, [88, 70, 92, 80, 64, 88, 74], 'l', 6.5)
    s.rect(4, 4, 112, 15, 'al', None, r=0); s.shadow(4, 4, 112, 15, 0, 1); s.rect(4, 4, 112, 15, 'al', None, r=0)
    s.line(4, 19, 116, 19, 'a', 0.9); s.bar(12, 10, 30, 'a', 3)
    s.rect(110.5, 24, 2.4, 22, 'd', None, r=1.2)
    s.text(108, 13, 'pinned', 5, 'a', anchor='r')
    s.arrow(100, 62, 100, 50, 'd', 0.7, 1.6)

@T('Fixed', 'position: fixed', 'Stays put relative to the viewport while the page scrolls.')
def _(s):
    s.page(); s.lines(12, 12, [80, 92, 70, 88, 60, 84, 76, 50], 'l', 7)
    s.shadow(94, 54, 13, 13, 6.5, 2); s.circ(100.5, 60.5, 6.5, 'a', None)
    s.rect(97.5, 58, 6, 4.4, 'w', None, r=1)
    s.line(107, 60.5, 116, 60.5, 'a', 0.6, dash=1); s.line(100.5, 67, 100.5, 74, 'a', 0.6, dash=1)

@T('Z-index', 'layering', 'Stacking order deciding which overlapping element appears on top.')
def _(s):
    for i, (f, st) in enumerate((('l', 'd'), ('am', 'a'), ('a', None))):
        x, y = 22 + i * 18, 34 - i * 12
        s.shadow(x, y, 50, 34, 3, 1); s.rect(x, y, 50, 34, f, st, r=3)
        s.text(x + 4, y + 8, 'z-%d' % (i * 10), 5.5, 'w' if i == 2 else 'k', 'Inter-SemiBold')

@T('Whitespace', 'negative space', 'Intentional empty space that groups, separates, and lets designs breathe.')
def _(s):
    s.page()
    s.rect(4, 4, 112, 70, 'al', None, r=3, alpha=0.55)
    s.rect(30, 22, 60, 34, 'w', 'm', r=2)
    s.bar(37, 30, 30, 'k', 3.4); s.lines(37, 38, [46, 38]); s.btn(37, 47, 18, 5.5)
    s.arrow(60, 6, 60, 20, 'a', 0.7, 1.6, both=True); s.arrow(6, 39, 28, 39, 'a', 0.7, 1.6, both=True)

@T('Viewport', None, 'Visible area of the browser window or screen at any moment.')
def _(s):
    s.rect(14, 2, 92, 74, 'l', 'd', r=2, dash=1.4)
    s.lines(22, 8, [60, 70], 'm', 5)
    s.rect(10, 18, 100, 40, 'w', 'a', r=3, lw=1.2)
    s.rect(10, 18, 100, 6, 'al', None, r=0); s.circ(14, 21, 1, 'a', None); s.circ(17.5, 21, 1, 'am', None)
    s.bar(18, 30, 40, 'k', 3.2); s.lines(18, 38, [80, 70, 84], step=5.5)
    s.lines(22, 64, [70, 56], 'm', 5); s.text(106, 56, '100vw × 100vh', 4.6, 'a', anchor='r')

@T('Breakpoint', None, 'Screen width where the layout switches, e.g. sm, md, lg.')
def _(s):
    s.page(4, 22, 20, 36, r=3); s.page(30, 16, 34, 48, r=3); s.page(70, 10, 46, 56, r=3)
    s.lines(7, 27, [14, 10, 14, 12], step=6)
    s.rect(34, 21, 26, 10, 'l', None); s.lines(34, 35, [26, 20, 26], step=5)
    s.rect(74, 15, 10, 46, 'l', None); s.rect(88, 15, 24, 18, 'l', None); s.lines(88, 38, [24, 18, 22], step=5)
    for x, l in ((14, 'sm'), (47, 'md'), (93, 'lg')): s.text(x, 74, l, 5.5, 'a', 'Inter-SemiBold', 'c')

@T('App shell', None, 'Persistent frame (top bar plus nav) that wraps every screen.')
def _(s):
    s.page(); s.rect(4, 4, 112, 11, 'al', None, r=0); s.rect(4, 15, 24, 59, 'al', None, r=0)
    s.line(4, 15, 116, 15, 'am'); s.line(28, 15, 28, 74, 'am')
    s.circ(10, 9.5, 2.4, 'a', None); s.avatar(110, 9.5, 2.6)
    s.lines(9, 22, [14, 12, 15, 10], 'am', 6)
    s.rect(33, 20, 78, 49, None, 'a', r=2, dash=1.4); s.text(72, 46, 'content slot', 5.5, 'a', anchor='c')

@T('Master–detail', 'list–detail', 'List on one side; selecting an item shows its details beside it.')
def _(s):
    s.page(); s.line(44, 4, 44, 74, 'm')
    for i in range(6):
        y = 6 + i * 11.2
        if i == 1: s.rect(5, y, 38.5, 11, 'al', None, r=0); s.line(5.2, y, 5.2, y + 11, 'a', 1.4)
        s.avatar(12, y + 5.5, 3, 'am' if i == 1 else 'm'); s.bar(18, y + 2.8, 18, 'a' if i == 1 else 'k', 2.2); s.bar(18, y + 7, 13, 'm', 2)
    s.avatar(55, 15, 5); s.bar(64, 11, 30, 'k', 3.4); s.bar(64, 17, 20, 'd')
    s.lines(52, 28, [56, 50, 56, 40], step=5.5); s.img(52, 52, 56, 17)

@T('Full-bleed', None, 'Element that stretches edge to edge, ignoring the content container.')
def _(s):
    s.page(); s.lines(30, 10, [60, 52, 60], step=5)
    s.clip(4, 4, 112, 70); s.img(4, 28, 112, 26, 'al', None, r=0); s.unclip()
    s.arrow(6, 41, 22, 41, 'a', 0.8, 1.8); s.arrow(114, 41, 98, 41, 'a', 0.8, 1.8)
    s.lines(30, 60, [60, 46], step=5)

@T('Dashboard', None, 'At-a-glance overview combining KPI cards, charts, and tables.')
def _(s):
    s.page(fill='l'); s.rect(4, 4, 18, 70, 'w', None, r=0); s.line(22, 4, 22, 74, 'm')
    s.lines(8, 10, [10, 8, 10, 7], 'd', 6)
    for i in range(3):
        x = 26 + i * 30; s.rect(x, 8, 27, 15, 'w', None, r=2); s.bar(x + 3, 11, 10, 'd', 2); s.bar(x + 3, 16, 15, 'k', 3.6)
    s.rect(26, 27, 57, 43, 'w', None, r=2)
    s.pline([(30, 62), (38, 52), (46, 56), (56, 42), (66, 46), (78, 34)], c='a', lw=1.1)
    s.rect(86, 27, 27, 43, 'w', None, r=2); s.circ(99.5, 40, 7, 'al', None); s.arc(99.5, 40, 7, 90, -230, 'a', 3)
    s.lines(90, 54, [19, 15, 18], 'm', 4.5)

@T('Toolbar', None, 'Row of related action buttons, often grouped with separators.')
def _(s):
    s.page(); s.rect(10, 10, 100, 12, 'l', 'm', r=2.5)
    xs = [17, 25, 33, 47, 55, 63, 77, 85]
    for i, x in enumerate(xs):
        if i == 4: s.rect(x - 3.6, 12.4, 7.2, 7.2, 'al', None, r=1.5)
        s.rect(x - 2, 14, 4, 4, None, 'a' if i == 4 else 'k', r=0.8, lw=0.8)
    for x in (40, 70): s.line(x, 13, x, 19, 'd')
    s.btn(94, 12.4, 13, 7.2, kind='primary')
    s.lines(14, 31, [80, 92, 70, 88, 60, 84], 'm', 6.5)

@T('Safe area', None, 'Screen region clear of notches, rounded corners, and home indicators.')
def _(s):
    s.phone(38, 2, 44, 74); s.rect(52, 4.4, 16, 4.6, 'x', None, r=2.3)
    s.rect(41, 12, 38, 56, 'al', 'a', r=1.5, dash=1.3, lw=0.7, alpha=0.7)
    s.lines(45, 17, [26, 20, 28, 16], 'am', 6); s.rect(53, 72, 14, 1.4, 'x', None, r=0.7)
    s.text(60, 64, 'safe area', 5, 'a', anchor='c')

@T('Scroll container', 'overflow', 'Box with its own scrollbar when content exceeds its height.')
def _(s):
    s.page(); s.bar(12, 10, 30, 'k', 3.4)
    s.rect(12, 18, 96, 50, 'w', 'k', r=2, lw=0.9)
    s.clip(12, 18, 96, 50, 2)
    for i in range(6): s.rect(16, 21 + i * 9, 82, 7, 'l', None, r=1.5); s.bar(19, 23.4 + i * 9, 30 + (i * 13) % 30, 'd', 2.2)
    s.unclip()
    s.rect(102, 21, 3, 44, 'l', None, r=1.5); s.rect(102, 24, 3, 16, 'a', None, r=1.5)

@T('Section', 'band', 'Full-width horizontal band that groups one topic of a page.')
def _(s):
    s.page(); s.clip(4, 4, 112, 70)
    s.rect(4, 4, 112, 22, 'w', None, r=0); s.rect(4, 26, 112, 24, 'al', None, r=0); s.rect(4, 50, 112, 24, 'l', None, r=0)
    s.unclip()
    s.bar(12, 11, 40, 'k', 3.4); s.lines(12, 18, [70])
    for i in range(3): s.rect(12 + i * 33, 31, 29, 14, 'w', None, r=2)
    s.bar(36, 57, 48, 'k', 3.4); s.btn(48, 63, 24, 6.5)

# ============ 2. NAVIGATION ============
section('Navigation', 'How people move between screens, sections, and states.')

@T('Tabs', None, 'Switch between peer views in the same context; one active.')
def _(s):
    s.page()
    labels = ['Overview', 'Activity', 'Settings']
    for i, l in enumerate(labels):
        x = 12 + i * 30
        s.text(x, 15, l, 5.4, 'a' if i == 0 else 'k', 'Inter-SemiBold' if i == 0 else 'Inter-Medium')
    s.line(4, 19, 116, 19, 'm'); s.line(11, 19, 35, 19, 'a', 1.6)
    s.rect(12, 26, 96, 18, 'l', None); s.lines(12, 50, [90, 76, 86], step=6)

@T('Breadcrumbs', None, 'Trail of parent pages showing where you are in the hierarchy.')
def _(s):
    s.page()
    x = 9
    for i, l in enumerate(['Home', 'Projects', 'Alpha', 'Settings']):
        last = i == 3; f = 'Inter-SemiBold' if last else 'Inter-Medium'
        s.text(x, 17, l, 5.6, 'x' if last else 'a', f); x += s.tw(l, 5.6, f)
        if not last: s.chev(x + 3.2, 15.1, 'right', 1.5, 'd', 0.8); x += 6.4
    s.bar(10, 30, 50, 'k', 4); s.lines(10, 40, [96, 80, 90, 64], step=6)

@T('Pagination', None, 'Numbered page controls for moving through long result sets.')
def _(s):
    s.page(); s.lines(12, 10, [96, 96, 96, 96], 'l', 8, 5)
    items = ['‹', '1', '2', '3', '…', '9', '›']
    for i, l in enumerate(items):
        x = 22 + i * 11
        act = l == '2'
        s.rect(x, 50, 9, 9, 'a' if act else 'w', None if act else ('m' if l not in '…' else None), r=2)
        s.text(x + 4.5, 56.4, l, 5.4, 'w' if act else 'k', 'Inter-SemiBold', 'c')

@T('Stepper', 'wizard steps', 'Numbered progress through a multi-step flow like checkout.')
def _(s):
    s.page()
    xs = [18, 46, 74, 102]
    s.line(18, 32, 74, 32, 'a', 1.2); s.line(74, 32, 102, 32, 'm', 1.2)
    for i, x in enumerate(xs):
        if i < 2: s.circ(x, 32, 6, 'a', None); s.check(x, 32.3, 2.6)
        elif i == 2: s.circ(x, 32, 6, 'w', 'a', 1.3); s.text(x, 34.2, '3', 6, 'a', 'Inter-Bold', 'c')
        else: s.circ(x, 32, 6, 'w', 'm', 1); s.text(x, 34.2, '4', 6, 'd', 'Inter-Bold', 'c')
        s.bar(x - 8, 44, 16, 'k' if i <= 2 else 'm', 2.4)
    s.btn(84, 58, 24, 7, 'Next')

@T('Hamburger menu', None, 'Three-line icon that opens hidden navigation on small screens.')
def _(s):
    s.phone(16, 2, 40, 74); s.line(16, 14, 56, 14, 'm')
    s.rect(18.5, 4.5, 9, 8, 'al', None, r=2); s.hamb(23, 8.5, 2.6, 'a', 0.9); s.bar(32, 7.4, 14, 'k', 2.4)
    s.lines(21, 20, [30, 24, 30, 18], 'l', 6)
    s.arrow(58, 38, 66, 38, 'd', 0.8, 1.8)
    s.phone(70, 2, 40, 74); s.rect(70, 2, 30, 74, 'w', None, r=5); s.line(100, 3, 100, 75, 'm')
    s.rect(100, 2.5, 10, 73, 'x', None, r=0, alpha=0.18)
    s.xm(76, 8.5, 1.8, 'k')
    for i in range(5): s.bar(75, 18 + i * 8, 18, 'a' if i == 0 else 'd', 2.6)

@T('Mega menu', None, 'Large dropdown panel showing many grouped links at once.')
def _(s):
    s.page(); s.line(4, 14, 116, 14, 'm'); s.circ(11, 9, 2.4, 'k', None)
    for i, x in enumerate((20, 38, 56)): s.bar(x, 7.8, 12, 'a' if i == 0 else 'd', 2.4)
    s.chev(34.5, 9, 'down', 1.3, 'a', 0.7)
    s.shadow(10, 17, 100, 50, 3, 2); s.rect(10, 17, 100, 50, 'w', 'm', r=3)
    for c in range(3):
        x = 16 + c * 24; s.bar(x, 23, 14, 'k', 2.6)
        for r in range(5): s.bar(x, 30 + r * 6, 18 - (r * 3) % 7, 'd', 2.2)
    s.img(88, 23, 17, 38, 'al', None)

@T('Command palette', '⌘K menu', 'Searchable keyboard-launched list of every action and page.')
def _(s):
    s.page(); s.lines(10, 10, [60, 80, 50, 70, 60, 80, 40], 'l', 8.5)
    s.rect(4, 4, 112, 70, 'x', None, r=3, alpha=0.35)
    s.shadow(20, 12, 80, 54, 3, 2); s.rect(20, 12, 80, 54, 'w', None, r=3)
    s.search(27, 19.5, 2, 'k'); s.text(32, 21.4, 'Type a command…', 5, 'd'); s.text(95, 21.4, '⌘K', 5, 'k', 'Inter-SemiBold', 'r')
    s.line(20, 26, 100, 26, 'm')
    for i in range(4):
        y = 29 + i * 9
        if i == 1: s.rect(22, y, 76, 8, 'al', None, r=1.5)
        s.rect(26, y + 2.5, 3, 3, None, 'a' if i == 1 else 'd', r=0.6, lw=0.6)
        s.bar(32, y + 2.8, 28 + (i * 9) % 18, 'a' if i == 1 else 'k', 2.4); s.bar(86, y + 2.8, 8, 'm', 2.4)

@T('Bottom navigation', 'tab bar', 'Persistent row of 3–5 icon tabs at the bottom of mobile screens.')
def _(s):
    s.phone(38, 2, 44, 74)
    s.lines(42, 8, [36, 30, 36, 24, 34], 'l', 8, 5)
    s.line(38, 62, 82, 62, 'm')
    for i in range(4):
        x = 44.5 + i * 10.3; act = i == 0
        if act: s.rect(x - 4, 64.2, 8, 5, 'al', None, r=2.5)
        s.rect(x - 1.8, 65, 3.6, 3.4, None, 'a' if act else 'd', r=0.8, lw=0.8)
        s.bar(x - 2.7, 71, 5.4, 'a' if act else 'm', 1.4)

@T('Segmented control', 'button group', 'Compact set of joined buttons choosing one of a few options.')
def _(s):
    s.page()
    s.rect(14, 24, 92, 14, 'l', None, r=4)
    s.shadow(45.5, 26, 29, 10, 3, 1); s.rect(45.5, 26, 29, 10, 'w', None, r=3)
    for i, l in enumerate(['Day', 'Week', 'Month']):
        s.text(29 + i * 31, 33, l, 5.6, 'x' if i == 1 else 'k', 'Inter-SemiBold' if i == 1 else 'Inter-Medium', 'c')
    s.rect(14, 46, 92, 20, 'l', None, r=2)

@T('Navigation rail', None, 'Slim vertical strip of icons with labels for tablet and desktop.')
def _(s):
    s.page(); s.rect(4, 4, 22, 70, 'l', None, r=0); s.line(26, 4, 26, 74, 'm')
    s.rect(9, 8, 12, 9, 'a', None, r=3); s.plus(15, 12.5, 2.2)
    for i in range(4):
        y = 24 + i * 12; act = i == 1
        if act: s.rect(8, y - 1, 14, 7, 'al', None, r=3.5)
        s.rect(13, y + 0.6, 4, 3.8, None, 'a' if act else 'k', r=0.8, lw=0.8)
        s.bar(11, y + 7.6, 8, 'a' if act else 'd', 1.6)
    s.bar(34, 12, 34, 'k', 3.4); s.rect(34, 22, 74, 24, 'l', None); s.lines(34, 52, [70, 56, 66], step=6)

@T('Side nav', 'nav drawer', 'Vertical list of grouped sections and links in an app sidebar.')
def _(s):
    s.page(); s.rect(4, 4, 46, 70, 'l', None, r=0); s.line(50, 4, 50, 74, 'm')
    y = 10
    for g in range(2):
        s.text(9, y + 2, 'GROUP' if g == 0 else 'SETTINGS', 4.2, 'd', 'Inter-Bold'); y += 6
        for i in range(3):
            act = g == 0 and i == 1
            if act: s.rect(7, y - 1.6, 40, 6.4, 'w', 'm', r=1.5, lw=0.5)
            s.rect(10, y, 3, 3, None, 'a' if act else 'k', r=0.6, lw=0.6); s.bar(16, y + 0.3, 18 + (i * 7) % 10, 'a' if act else 'k', 2.4)
            y += 7.5
        y += 4
    s.bar(58, 12, 34, 'k', 3.4); s.lines(58, 22, [50, 44, 50, 36], step=6)

@T('Search bar', 'search field', 'Text input with a magnifier icon for querying content.')
def _(s):
    s.page(); s.rect(14, 26, 92, 14, 'w', 'd', r=7, lw=0.9)
    s.search(23, 33, 2.6, 'k', 1); s.text(29, 35, 'Search docs…', 5.6, 'd')
    s.rect(92, 29.5, 10, 7, 'l', 'm', r=1.5, lw=0.5); s.text(97, 34.6, '/', 5, 'k', 'Inter-SemiBold', 'c')
    s.lines(14, 50, [80, 66], 'l', 7, 4)

@T('Table of contents', 'scrollspy', 'In-page section links that highlight as you scroll past them.')
def _(s):
    s.page(); s.bar(10, 10, 40, 'k', 3.6); s.lines(10, 19, [70, 64, 70, 50], step=5.5)
    s.bar(10, 44, 30, 'k', 3); s.lines(10, 52, [70, 60, 66], step=5.5)
    s.line(88, 10, 88, 56, 'm', 0.8)
    s.text(88, 8, 'ON THIS PAGE', 3.8, 'd', 'Inter-Bold')
    for i in range(5):
        y = 14 + i * 9; act = i == 2
        if act: s.line(88, y - 1.5, 88, y + 4, 'a', 1.6)
        s.bar(91, y, 16 - (i % 2) * 4, 'a' if act else 'd', 2.2)

@T('Menubar', None, 'Desktop-style row of menus like File, Edit, View.')
def _(s):
    s.page(); s.rect(4, 4, 112, 10, 'l', None, r=0); s.line(4, 14, 116, 14, 'm')
    for i, l in enumerate(['File', 'Edit', 'View', 'Help']):
        x = 10 + i * 16
        if i == 1: s.rect(x - 2.5, 5.5, 16, 7.5, 'al', None, r=1.5)
        s.text(x, 10.8, l, 5, 'a' if i == 1 else 'k', 'Inter-Medium')
    s.shadow(23.5, 15, 44, 40, 2, 2); s.rect(23.5, 15, 44, 40, 'w', 'm', r=2)
    for i, (l, k) in enumerate([('Undo', '⌘Z'), ('Redo', '⇧⌘Z'), (None, None), ('Cut', '⌘X'), ('Copy', '⌘C')]):
        y = 22 + i * 7.5
        if l is None: s.line(25, y - 2.5, 66, y - 2.5, 'm', 0.6); continue
        s.text(28, y, l, 4.6, 'k'); s.text(63, y, k, 4.2, 'd', anchor='r')

@T('Link', 'text link', 'Inline clickable text, usually colored and underlined on hover.')
def _(s):
    s.page(); s.lines(12, 16, [96, 90], 'm', 7, 3)
    s.bar(12, 30, 26, 'm', 3); s.text(41, 32.6, 'read the docs', 6, 'a', 'Inter-SemiBold')
    s.line(41, 34, 80, 34, 'a', 0.6); s.bar(83, 30, 25, 'm', 3)
    s.lines(12, 44, [92, 60], 'm', 7, 3); s.cursor(66, 34.5, 0.9)

@T('Back button', 'up navigation', 'Top-left control returning to the previous or parent screen.')
def _(s):
    s.phone(38, 2, 44, 74); s.line(38, 15, 82, 15, 'm')
    s.rect(39.5, 5, 17, 8, 'al', None, r=2); s.chev(43, 9, 'left', 2, 'a', 1); s.text(45.5, 10.9, 'Back', 4.8, 'a', 'Inter-SemiBold')
    s.text(68, 10.9, 'Detail', 4.8, 'x', 'Inter-SemiBold', 'c')
    s.img(42, 19, 36, 20); s.lines(42, 44, [30, 36, 26, 34], step=6)
