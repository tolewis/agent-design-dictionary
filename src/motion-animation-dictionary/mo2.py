import math
from mkit import *
from mo1 import prect, ell, diamond

def blur_text(s, x, y, t, size, c, amt, f='Inter-Bold', anchor='c'):
    if amt <= 0.05: s.text(x, y, t, size, c, f, anchor); return
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-.7, -.7), (.7, .7), (-.7, .7), (.7, -.7)):
        s.text(x + dx * amt, y + dy * amt, t, size, c, f, anchor, alpha=0.16)

def mini_page(s, x, y, w, h, fill='w', hero='am', alpha=None):
    s.rect(x, y, w, h, fill, 'm', r=1.6, lw=0.4, alpha=alpha)
    if alpha is None:
        s.rect(x + 2, y + 2, w - 4, h * 0.35, hero, None, r=1)
        s.bar(x + 2, y + h * 0.35 + 4, (w - 4) * 0.7, 'k', 1.8); s.bar(x + 2, y + h * 0.35 + 8, (w - 4) * 0.9, 'm', 1.4); s.bar(x + 2, y + h * 0.35 + 11, (w - 4) * 0.8, 'm', 1.4)

# ================= 4. ENTER, EXIT & LAYOUT =================
section('Enter, Exit & Layout', 'How elements appear, leave, resize, and move between layouts.')

@T('Fade', 'opacity transition', 'Animating opacity in or out; the safest, quietest transition.', 'transition-opacity · opacity')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        s.rect(fx + 3, fy + 10, fw - 6, 20, 'a', None, r=2, alpha=max(0.02, t))
    frames(s, 4, d, labels=['0', '.33', '.66', '1'])
@T('Enter & exit', 'mount / unmount', 'Separate motions for appearing and leaving; exits run faster.', 'initial · animate · exit')
def _(s):
    for i in range(4):
        t = i / 3; y = 40 - 14 * EASE_OUT(t)
        s.rect(10, y, 40, 16, 'a', None, r=2, alpha=0.15 + 0.85 * t if i < 3 else None)
    for i in range(4):
        t = i / 3; y = 26 + 10 * EASE_IN(t)
        s.rect(68, y, 40, 16, 'p', None, r=2, alpha=1 - 0.8 * t if i else None)
    mono(s, 30, 66, 'enter 250ms out', 'a', 3.6); mono(s, 88, 66, 'exit 150ms in', 'p', 3.6)
@T('Slide in', 'drawer · sheet', 'Moves in from an edge, usually the edge it belongs to.', 'translate-x-full → translate-x-0')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        s.bar(fx + 3, fy + 5, fw * 0.5, 'm', 2); s.bar(fx + 3, fy + 10, fw * 0.6, 'm', 2)
        pw = fw * 0.62; px = fx + fw - pw * EASE_OUT(t)
        s.rect(fx, fy, fw, fh, 'x', None, r=0, alpha=0.25 * t)
        s.rect(px, fy, pw, fh, 'w', 'a', r=0, lw=0.5); s.bar(px + 3, fy + 6, pw * 0.6, 'a', 2)
    frames(s, 4, d, labels=['0ms', '100', '200', '300'])
@T('Scale in', 'zoom in', 'Grows slightly from 95% while fading in; ideal for dialogs and menus.', 'scale-95 opacity-0 → scale-100')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        e = EASE_OUT(t); k = 0.8 + 0.2 * e; w, h = (fw - 6) * k, 26 * k
        s.rect(fx + fw / 2 - w / 2, fy + fh / 2 - h / 2, w, h, 'a', None, r=2, alpha=max(0.05, e))
    frames(s, 4, d, labels=['.8', '.87', '.95', '1'])
@T('Pop in', 'spring scale', 'Scales up past full size and springs back; playful emphasis.', 'scale: [0, 1.15, 1] · spring')
def _(s):
    ks = [0.2, 1.18, 0.94, 1]
    def d(s, fx, fy, fw, fh, t, i):
        r = 9 * ks[i]; s.circ(fx + fw / 2, fy + fh / 2, r, 'p', None)
        if i: s.check(fx + fw / 2, fy + fh / 2, r * 0.4, 'w', 0.9)
    frames(s, 4, d, labels=['0.2', '1.18', '0.94', '1'])
@T('Blur in', 'focus in', 'Starts blurred and sharpens while fading in; soft and cinematic.', 'blur-sm opacity-0 → blur-none')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        blur_text(s, fx + fw / 2, fy + 25, 'Aa', 12, 'x', 2.4 * (1 - t))
    frames(s, 4, d, labels=['8px', '5px', '2px', '0'])
@T('Clip reveal', 'wipe', 'Uncovers content by animating a clip-path mask across it.', 'clip-path: inset(0 100% 0 0)')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        s.rect(fx + 2, fy + 8, fw - 4, 26, None, 'm', r=1, lw=0.4, dash=0.8)
        w = (fw - 4) * EASE_IO(t)
        if w > 0.3:
            s.clip(fx + 2, fy + 8, w, 26, 1); s.img(fx + 2, fy + 8, fw - 4, 26, 'am', None, r=1); s.unclip()
            s.line(fx + 2 + w, fy + 6, fx + 2 + w, fy + 36, 'a', 0.7)
    frames(s, 4, d, labels=['0%', '33%', '66%', '100%'])
@T('Collapse & expand', 'accordion', 'Animates a section open or shut so content below slides with it.', 'grid-rows-[0fr] → grid-rows-[1fr]')
def _(s):
    hs = [0, 8, 18, 22]
    def d(s, fx, fy, fw, fh, t, i):
        s.rect(fx + 2, fy + 4, fw - 4, 7, 'l', None, r=1); s.chev(fx + fw - 6, fy + 7.5, 'down' if i else 'right', 1.2, 'k', 0.5)
        h = hs[i]
        if h: s.clip(fx + 2, fy + 12, fw - 4, h, 0); s.lines(fx + 4, fy + 14, [fw * 0.6, fw * 0.7, fw * 0.5, fw * 0.6], 'm', 5, 1.8); s.unclip()
        s.rect(fx + 2, fy + 13 + h, fw - 4, 7, 'l', None, r=1)
    frames(s, 4, d, labels=['closed', '', '', 'open'])
@T('Height auto', 'interpolate-size', 'Animating to a height the browser must measure.', 'interpolate-size: allow-keywords')
def _(s):
    s.rect(8, 14, 40, 6, 'al', 'a', r=1, lw=0.4); mono(s, 28, 28, 'height: 0', 'k', 3.6)
    s.arrow(52, 26, 64, 26, 'a', 0.6, 1.4)
    s.rect(68, 10, 44, 46, 'w', 'a', r=1.5, lw=0.5); s.lines(72, 15, [34, 30, 36, 24, 32, 28], 'm', 6.4, 2)
    s.arrow(115, 10, 115, 56, 'a', 0.4, 1.2, both=True); mono(s, 90, 64, 'height: auto (measured)', 'a', 3.4)
@T('Morph', 'shape morph', 'One shape smoothly becomes another, like a button becoming a panel.', 'layoutId · animate borderRadius')
def _(s):
    sz = [(10, 10, 5), (16, 14, 5), (22, 22, 4), (22, 30, 2.5)]
    def d(s, fx, fy, fw, fh, t, i):
        w, h, r = sz[i]; s.rect(fx + fw / 2 - w / 2, fy + fh - 6 - h, w, h, 'a', None, r=r)
        if i == 0: s.plus(fx + fw / 2, fy + fh - 11, 2, 'w', 0.8)
    frames(s, 4, d, labels=['button', '', '', 'panel'])
@T('Shared element', 'container transform · hero', 'One element travels between views, keeping context.', 'layoutId · view-transition-name')
def _(s):
    s.rect(4, 10, 40, 52, 'w', 'm', r=2, lw=0.4)
    for i in range(4):
        x = 7 + (i % 2) * 18; y = 14 + (i // 2) * 22; s.rect(x, y, 16, 18, 'a' if i == 0 else 'm', None, r=1.2)
    s.rect(76, 10, 40, 52, 'w', 'm', r=2, lw=0.4); s.rect(78, 12, 36, 26, 'a', None, r=1.2); s.lines(80, 44, [24, 30, 20], 'm', 5, 2)
    for k in (1, 2):
        t = k / 3; x = 7 + (78 - 7) * t; y = 14 + (12 - 14) * t; w = 16 + 20 * t; h = 18 + 8 * t
        s.rect(x, y, w, h, 'a', None, r=1.2, alpha=0.18 * k)
    lbl(s, 60, 72, 'same element, two layouts', 'd', 3.6, f='Inter-Medium')
@T('Layout animation', 'auto layout', 'Neighbors glide to new positions when layout changes.', '<motion.div layout>')
def _(s):
    for k in range(2):
        x0 = 6 + k * 58
        for i in range(4 if k == 0 else 3):
            s.rect(x0, 10 + i * 12, 50, 9, 'p' if (k == 0 and i == 1) else 'al', None, r=1.5, alpha=0.35 if (k == 0 and i == 1) else None)
        mono(s, x0 + 25, 64, ['remove one', 'others glide up'][k], 'd', 3.4)
    for i in (2, 3):
        s.arrow(104, 10 + i * 12 + 4, 104, 10 + (i - 1) * 12 + 6, 'a', 0.5, 1.2)
@T('FLIP', 'First · Last · Invert · Play', 'Measure, invert with a transform, then play it back.', 'getBoundingClientRect + transform')
def _(s):
    steps_ = ['First', 'Last', 'Invert', 'Play']
    def d(s, fx, fy, fw, fh, t, i):
        a = (fx + 3, fy + 6); b = (fx + fw - 13, fy + 22)
        if i == 0: s.rect(*a, 10, 10, 'a', None, r=1.5)
        elif i == 1: s.rect(*a, 10, 10, None, 'd', r=1.5, lw=0.4, dash=0.8); s.rect(*b, 10, 10, 'a', None, r=1.5)
        elif i == 2: s.rect(*b, 10, 10, None, 'd', r=1.5, lw=0.4, dash=0.8); s.rect(*a, 10, 10, 'p', None, r=1.5); s.arrow(b[0] + 2, b[1] + 2, a[0] + 9, a[1] + 9, 'p', 0.4, 1)
        else: s.rect(fx + fw / 2 - 5, fy + 14, 10, 10, 'a', None, r=1.5, alpha=0.4); s.rect(*b, 10, 10, 'a', None, r=1.5); s.arrow(a[0] + 9, a[1] + 9, b[0], b[1], 'a', 0.4, 1)
    frames(s, 4, d, labels=steps_)
@T('Crossfade', 'dissolve', 'Old content fades out while new content fades in at the same spot.', '::view-transition-old / -new')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        s.rect(fx + 3, fy + 8, fw - 6, 26, 'a', None, r=2, alpha=max(0.02, 1 - t))
        s.rect(fx + 3, fy + 8, fw - 6, 26, 'p', None, r=8, alpha=max(0.02, t))
    frames(s, 4, d, labels=['A', '', '', 'B'])
@T('List reorder', 'sortable', 'Items animate to their new slots when the order changes.', '<Reorder.Group> · layout')
def _(s):
    cols = ['a', '#8B85F2', '#C4C1F9']
    for k in range(2):
        x0 = 8 + k * 64; order = [0, 1, 2] if k == 0 else [2, 0, 1]
        for i, o in enumerate(order): s.rect(x0, 12 + i * 15, 40, 11, cols[o], None, r=2); mono(s, x0 + 6, 19.4 + i * 15, 'ABC'[o], 'w' if o < 2 else 'x', 4, 'c')
    s.curve((50, 47), (58, 47), (60, 18), (70, 18), 'p', 0.7); s.arrow(68, 18, 71, 18, 'p', 0.7, 1.4)
    lbl(s, 60, 70, 'C moves to the top, others shift', 'd', 3.6, f='Inter-Medium')
@T('Exit before unmount', 'AnimatePresence', 'Keeps an element in the DOM until its exit animation finishes.', '<AnimatePresence>')
def _(s):
    time_axis(s, 8, 54, 104, [0, 100, 200, 300])
    for i in range(4):
        x = 12 + i * 26; s.rect(x, 22, 18, 18, 'a', None, r=2, alpha=max(0.05, 1 - i / 3) if i < 3 else 0.0001)
    s.rect(90, 22, 18, 18, None, 'd', r=2, lw=0.4, dash=0.8); mono(s, 99, 33, 'gone', 'd', 3.4)
    lbl(s, 52, 15, 'exit plays', 'a', 3.8); lbl(s, 99, 15, 'then removed', 'k', 3.8)

# ================= 5. PAGE & SCROLL =================
section('Page & Scroll', 'Transitions between pages, and motion linked to scrolling.')

@T('View Transitions API', None, 'Browser snapshots old and new states and animates between them.', 'document.startViewTransition()')
def _(s):
    mini_page(s, 6, 12, 34, 46, hero='am'); mini_page(s, 80, 12, 34, 46, hero='a')
    s.rect(43, 18, 34, 34, 'l', None, r=2)
    s.rect(46, 22, 22, 26, 'am', None, r=1.5, alpha=0.6); s.rect(52, 24, 22, 26, 'a', None, r=1.5, alpha=0.6)
    mono(s, 23, 66, 'old', 'd', 3.6); mono(s, 60, 60, 'snapshots', 'a', 3.4); mono(s, 97, 66, 'new', 'a', 3.6)
@T('Page transition', 'route transition', 'Animates between whole pages or routes instead of a hard cut.', '@view-transition { … }')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        e = EASE_IO(t); w = fw - 6
        mini_page(s, fx + 3 - w * e * 0.3, fy + 4, w, fh - 8, alpha=None if e < 0.6 else None, hero='am')
        s.rect(fx + 3 - w * e * 0.3, fy + 4, w, fh - 8, 'w', None, r=1.6, alpha=0.6 * e)
        mini_page(s, fx + 3 + w * (1 - e), fy + 4, w, fh - 8, hero='a')
    frames(s, 4, d, labels=['/', '', '', '/about'])
@T('Push & pop', 'directional nav', 'Forward screens slide in from the right; back slides them away.', 'direction-aware slide')
def _(s):
    for k, (lab, c) in enumerate((('push: new screen enters ←', 'a'), ('pop: top screen leaves →', 'p'))):
        y = 14 + k * 32
        mono(s, 8, y - 3, lab, c, 3.6, 'l')
        s.rect(8, y, 34, 20, 'w', 'm', r=2, lw=0.4); s.bar(11, y + 4, 20, 'm', 2); s.bar(11, y + 9, 26, 'm', 1.6)
        if k == 0:
            s.rect(28, y, 34, 20, 'a', None, r=2, alpha=0.18); s.rect(62, y, 34, 20, 'a', None, r=2); s.arrow(110, y + 10, 99, y + 10, c, 0.7, 1.6)
        else:
            s.rect(30, y, 34, 20, 'p', None, r=2, alpha=0.18); s.rect(64, y, 34, 20, 'p', None, r=2); s.arrow(100, y + 10, 111, y + 10, c, 0.7, 1.6)

@T('Fade-through', None, 'Old content fades out fully, then new content fades in; for unrelated views.', 'out 90ms · in 210ms')
def _(s):
    X = lambda t: 10 + 100 * t; Y = lambda v: 50 - v * 32
    s.line(10, 50, 110, 50, 'd', 0.5)
    s.pline([(X(0), Y(1)), (X(0.3), Y(0)), (X(1), Y(0))], c='am', lw=1.1)
    s.pline([(X(0), Y(0)), (X(0.3), Y(0)), (X(1), Y(1))], c='a', lw=1.1)
    lbl(s, X(0.05), 14, 'A out', '#8B85F2', 3.8, a='l'); lbl(s, X(0.98), 14, 'B in', 'a', 3.8, a='r')
    s.line(X(0.3), 16, X(0.3), 52, 'm', 0.4, 1); mono(s, X(0.3), 60, '90ms', 'd', 3.6); mono(s, X(1), 60, '300ms', 'd', 3.6, 'r')
@T('Scroll-driven animation', 'scroll timeline', 'Animation progress follows scroll position instead of a clock.', 'animation-timeline: scroll()')
def _(s):
    s.rect(8, 8, 56, 60, 'w', 'm', r=2, lw=0.4); s.rect(60, 10, 2, 56, 'l', None, r=1); s.rect(60, 30, 2, 14, 'a', None, r=1)
    s.lines(12, 14, [36, 40, 30, 38, 34, 40, 28, 36, 32, 38], 'm', 5.2, 2)
    s.arrow(66, 37, 74, 37, 'a', 0.5, 1.2)
    s.rect(78, 32, 34, 10, 'l', None, r=5); s.rect(78, 32, 34 * 0.42, 10, 'a', None, r=5)
    mono(s, 95, 52, 'progress 42%', 'a', 3.6)
@T('View timeline', 'view()', 'Progress tracks an element as it crosses the viewport.', 'animation-timeline: view()')
def _(s):
    s.rect(30, 12, 60, 50, None, 'a', r=2, lw=0.7); mono(s, 60, 9, 'viewport', 'a', 3.4)
    for i, (y, al) in enumerate(((58, 0.25), (44, 0.6), (28, 1))):
        s.rect(46, y, 28, 10, 'p', None, r=1.5, alpha=al)
    mono(s, 100, 63, 'entry', 'd', 3.4); mono(s, 100, 34, 'contain', 'd', 3.4)
    s.line(30, 62, 90, 62, 'p', 0.5, 1)
@T('Scrub', None, 'The animation playhead is tied directly to the scrollbar, both ways.', 'scrollTrigger: { scrub: true }')
def _(s):
    s.rect(10, 12, 2.4, 50, 'l', None, r=1.2); s.rect(10, 28, 2.4, 12, 'a', None, r=1.2)
    s.curve((16, 34), (34, 34), (34, 30), (44, 30), 'p', 0.6, 1)
    s.rect(46, 24, 66, 12, 'l', None, r=2)
    for i, w in enumerate((14, 22, 18)): gbar(s, 48 + (0, 12, 30)[i], 26.5 + i * 0 , w, 3, ['a', '#8B85F2', '#C4C1F9'][i]) if False else None
    gbar(s, 48, 27, 20, 6, 'a'); gbar(s, 70, 27, 18, 6, '#8B85F2'); gbar(s, 90, 27, 20, 6, '#C4C1F9')
    s.line(78, 21, 78, 39, 'p', 0.8); mono(s, 78, 48, 'playhead', 'p', 3.4); mono(s, 11, 70, 'scroll', 'a', 3.4)
@T('Pin', 'pinning', 'Holds a section fixed while the user keeps scrolling through it.', 'scrollTrigger: { pin: true }')
def _(s):
    s.rect(30, 6, 60, 66, 'w', 'm', r=2, lw=0.4)
    s.rect(34, 22, 52, 28, 'a', None, r=2); mono(s, 60, 38, 'pinned', 'w', 4)
    s.lines(36, 10, [40, 30], 'm', 5, 2); s.lines(36, 56, [44, 36, 40], 'm', 5, 2)
    s.arrow(100, 22, 100, 50, 'a', 0.5, 1.4, both=True); mono(s, 102, 38, '+800px', 'a', 3.4, 'l')
@T('Parallax', None, 'Layers move at different speeds on scroll to fake depth.', 'useTransform(scrollY, …)')
def _(s):
    s.clip(6, 8, 108, 54, 3)
    s.rect(6, 8, 108, 54, '#EEF0FF', None, r=0)
    s.pline([(6, 50), (30, 26), (52, 44), (76, 22), (114, 46), (114, 62), (6, 62)], c=None, fill='am', close=True)
    s.pline([(6, 56), (40, 40), (70, 54), (96, 42), (114, 52), (114, 62), (6, 62)], c=None, fill='a', close=True)
    s.unclip()
    for y, L, t in ((24, 6, 'slow'), (40, 14, 'medium'), (54, 24, 'fast')):
        s.arrow(116, y, 116, y + L * 0.4, 'x', 0.5, 1) if False else None
    for i, (L, t) in enumerate(((8, '0.2×'), (18, '0.5×'), (30, '1×'))):
        y = 67 + 0; x = 8 + i * 38; s.arrow(x, 70, x + L, 70, ['am', '#8B85F2', 'a'][i], 0.7, 1.4); mono(s, x + L + 2, 71.4, t, 'd', 3.4, 'l')
@T('Scroll reveal', 'reveal on scroll', 'Elements fade and rise into place as they enter the viewport.', 'whileInView · IO observer')
def _(s):
    s.rect(26, 6, 68, 46, None, 'a', r=2, lw=0.6)
    for i, (y, al) in enumerate(((10, 1), (24, 1), (38, 0.55), (52, 0.2), (64, 0.08))):
        s.rect(34, y + (0 if al == 1 else 4 * (1 - al)), 52, 10, 'a', None, r=1.5, alpha=None if al == 1 else al)
    mono(s, 106, 30, 'in view', 'a', 3.4); mono(s, 106, 64, 'below', 'd', 3.4)
@T('Sticky scrollytelling', 'scrollytelling', 'Text steps scroll past a sticky graphic that updates.', 'position: sticky + step triggers')
def _(s):
    for i in range(3):
        y = 8 + i * 22; s.rect(6, y, 46, 16, 'w', 'a' if i == 1 else 'm', r=1.5, lw=0.5)
        s.bar(9, y + 4, 30, 'k' if i == 1 else 'm', 2); s.bar(9, y + 9, 38, 'm', 1.6)
    s.rect(60, 12, 54, 50, 'w', 'm', r=2, lw=0.4)
    for j, h in enumerate((14, 30, 22)): s.rect(68 + j * 15, 56 - h, 10, h, 'a' if j == 1 else 'am', None, r=1)
    mono(s, 87, 70, 'sticky chart', 'a', 3.4); s.arrow(53, 33, 59, 33, 'a', 0.5, 1.2)
@T('Scroll progress', 'reading progress', 'A bar that fills as the reader moves through the page.', 'scaleX: scrollYProgress')
def _(s):
    s.rect(14, 6, 92, 66, 'w', 'm', r=2, lw=0.4)
    s.rect(14, 6, 92, 3, 'l', None, r=0); s.rect(14, 6, 92 * 0.62, 3, 'a', None, r=0)
    s.bar(20, 16, 52, 'k', 3); s.lines(20, 24, [78, 72, 80, 66, 76, 70, 60, 74], 'm', 5.4, 2)
    mono(s, 14 + 92 * 0.62, 14, '62%', 'a', 3.4)
@T('Split text reveal', 'text animation', 'Words or letters animate in one by one with a stagger.', 'SplitText · stagger: 0.03')
def _(s):
    word = 'Motion'; x = 60 - tw(s, word, 'Inter-Bold', 16) / 2
    for i, ch in enumerate(word):
        t = max(0, min(1, 1 - i / 5)); w = tw(s, ch, 'Inter-Bold', 16)
        s.text(x, 44 + 10 * (1 - t), ch, 16, 'x', 'Inter-Bold', alpha=max(0.12, t)); x += w
    mono(s, 60, 66, 'each letter 30ms later', 'd', 3.6)
@T('Count-up', 'number ticker', 'Numbers roll up to their final value to draw the eye.', 'animate(0, 1250) · tabular-nums')
def _(s):
    vals = ['0', '480', '1,020', '1,250']
    def d(s, fx, fy, fw, fh, t, i):
        lbl(s, fx + fw / 2, fy + 24, vals[i], 'a' if i == 3 else 'x', 7.6, f='Inter-Bold')
    frames(s, 4, d, labels=['0ms', '300', '600', '900'])
@T('Scroll snap', 'snap points', 'Scrolling settles exactly on items instead of stopping anywhere.', 'snap-x snap-mandatory')
def _(s):
    s.clip(4, 8, 112, 46, 2)
    for i in range(4): s.rect(-52 + i * 46, 12, 40, 38, 'am' if i != 2 else 'a', None, r=2)
    s.unclip()
    s.rect(4, 8, 24, 46, BG, None, r=0, alpha=0.65); s.rect(92, 8, 24, 46, BG, None, r=0, alpha=0.65)
    s.rect(37, 9, 46, 44, None, 'a', r=3, lw=0.7)
    for i in range(4): s.circ(52 + i * 5.4, 62, 1.4, 'a' if i == 2 else 'm', None)
    mono(s, 60, 72, 'lands centered', 'a', 3.4)
@T('Smooth scroll', 'eased scroll', 'Anchor jumps glide with easing instead of snapping.', 'scroll-behavior: smooth')
def _(s):
    s.rect(14, 8, 40, 60, 'w', 'm', r=2, lw=0.4)
    for i in range(6): s.bar(18, 14 + i * 9, 30 - (i % 3) * 6, 'a' if i == 4 else 'm', 2)
    ghost_rows(s, 64, 12, 46, 50, EASE_IO, n=8)
    mono(s, 87, 72, 'scrollTop, eased', 'd', 3.4)

# ================= 6. INTERACTION & FEEDBACK =================
section('Interaction & Feedback', 'Small motions that answer a hover, tap, or change of state.')

@T('Hover lift', 'raise on hover', 'Card rises a few pixels and its shadow grows under the pointer.', 'hover:-translate-y-1 shadow-lg')
def _(s):
    s.rect(10, 22, 40, 30, 'w', 'm', r=2.5, lw=0.5); s.bar(14, 28, 24, 'k', 2); s.bar(14, 33, 30, 'm', 1.6)
    s.shadow(68, 16, 40, 30, r=2.5, lvl=3); s.rect(68, 16, 40, 30, 'w', 'a', r=2.5, lw=0.5); s.bar(72, 22, 24, 'k', 2); s.bar(72, 27, 30, 'm', 1.6)
    s.cursor(98, 36, 0.8); s.arrow(64, 26, 64, 18, 'a', 0.5, 1.2)
    mono(s, 30, 64, 'rest', 'd', 3.6); mono(s, 88, 64, 'hover · y -4', 'a', 3.6)
@T('Press feedback', 'tap · active state', 'Control shrinks slightly while pressed so taps feel physical.', 'active:scale-95 · whileTap')
def _(s):
    ks = [1, 0.94, 1]
    def d(s, fx, fy, fw, fh, t, i):
        w, h = 28 * ks[i], 11 * ks[i]
        s.rect(fx + fw / 2 - w / 2, fy + 16 - h / 2 + 5, w, h, '#4338CA' if i == 1 else 'a', None, r=h * 0.3)
        lbl(s, fx + fw / 2, fy + 22.4, 'Buy', 'w', 4.6 * ks[i])
        if i == 1: s.circ(fx + fw / 2 + 6, fy + 21, 3, 'x', None, alpha=0.15)
    frames(s, 3, d, labels=['rest', 'pressed 0.94', 'release'])
@T('Ripple', 'ink ripple', 'A circle spreads from the touch point across the control.', 'Material ripple · ink')
def _(s):
    s.rect(14, 22, 92, 24, 'a', None, r=5)
    s.clip(14, 22, 92, 24, 5)
    for r_, al in ((8, 0.4), (18, 0.25), (30, 0.14), (44, 0.08)): s.circ(42, 36, r_, 'w', None, alpha=al)
    s.unclip(); lbl(s, 72, 37, 'Continue', 'w', 5.4); s.circ(42, 36, 1.4, 'w', None)
    mono(s, 60, 60, 'spreads from the tap point', 'd', 3.6)
@T('Magnetic button', None, 'Button leans toward the nearby cursor, then snaps back on leave.', 'x/y = pointer offset × 0.3')
def _(s):
    s.circ(56, 38, 26, None, 'am', 0.5, dash=1.2)
    s.rect(38, 31, 32, 13, None, 'd', r=6.5, lw=0.4, dash=0.8)
    s.rect(44, 27, 32, 13, 'a', None, r=6.5); lbl(s, 60, 35.6, 'Hire us', 'w', 4.6)
    s.cursor(86, 18, 0.9); s.arrow(54, 37, 60, 33.5, 'p', 0.4, 1)
    mono(s, 56, 72, 'pull radius', 'a', 3.4)
@T('Cursor follower', 'custom cursor', 'A custom dot or shape trails the pointer with a springy lag.', 'useSpring(mouseX)')
def _(s):
    pts = [(14, 58), (28, 46), (42, 40), (58, 38), (74, 30), (90, 22)]
    s.pline(pts, c='m', lw=0.5, dash=1)
    s.cursor(92, 18, 0.9)
    for i, (x, y) in enumerate(pts[1:4]): s.circ(x, y, 5, 'a', None, alpha=0.12 + 0.12 * i)
    s.circ(74, 30, 6, 'a', None, alpha=0.75)
    mono(s, 60, 70, 'dot lags behind the pointer', 'd', 3.4)
@T('Micro-interaction', None, 'A tiny trigger-to-feedback moment, like copy turning into copied.', 'trigger → feedback → reset')
def _(s):
    labs = [('Copy', 'w'), ('Copy', 'w'), ('Copied', 'g')]
    def d(s, fx, fy, fw, fh, t, i):
        c = 'g' if i == 2 else 'x'; s.rect(fx + 4, fy + 14, fw - 8, 12, c, None, r=3)
        lbl(s, fx + fw / 2 + (2 if i == 2 else 0), fy + 21.8, labs[i][0], 'w', 4.4)
        if i == 2: s.check(fx + 9, fy + 20, 1.6, 'w', 0.7)
        if i == 1: s.cursor(fx + fw / 2 + 2, fy + 19, 0.7)
    frames(s, 3, d, labels=['idle', 'click', 'feedback'])
@T('Toggle slide', 'switch', 'Knob slides across while the track color cross-fades.', 'translate-x-5 · transition-colors')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        e = EASE_IO(t); tx = fx + fw / 2 - 10
        s.rect(tx, fy + 15, 20, 10, mix('#DDE1E7', '#4F46E5', e), None, r=5)
        s.circ(tx + 5 + 10 * e, fy + 20, 3.8, 'w', None)
    frames(s, 4, d, labels=['off', '', '', 'on'])
@T('Checkmark draw', 'path drawing', 'A stroke draws itself along its path, like a check being written.', 'pathLength: 0 → 1')
def _(s):
    P = [(-6, 0), (-2, 4), (6, -5)]
    L1 = math.dist(P[0], P[1]); L2 = math.dist(P[1], P[2]); Lt = L1 + L2
    def d(s, fx, fy, fw, fh, t, i):
        cx, cy = fx + fw / 2, fy + 20; s.circ(cx, cy, 10, 'gl', None)
        L = Lt * t; pts = [(cx + P[0][0], cy + P[0][1])]
        if L > 0:
            if L <= L1: k = L / L1; pts.append((cx + P[0][0] + (P[1][0] - P[0][0]) * k, cy + P[0][1] + (P[1][1] - P[0][1]) * k))
            else:
                pts.append((cx + P[1][0], cy + P[1][1])); k = (L - L1) / L2
                pts.append((cx + P[1][0] + (P[2][0] - P[1][0]) * k, cy + P[1][1] + (P[2][1] - P[1][1]) * k))
            s.pline(pts, c='g', lw=1.4)
    frames(s, 4, d, labels=['0', '0.33', '0.66', '1'])
@T('Icon morph', 'menu to close', 'One icon transforms into another, like a hamburger turning into an X.', 'rotate ±45° · fade middle bar')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        cx, cy = fx + fw / 2, fy + 20; L = 7
        off = 3.4 * max(0, 1 - 2 * t); a = math.radians(45 * max(0, (t - 0.5) * 2))
        s.line(cx - L * math.cos(a), cy - off - L * math.sin(a), cx + L * math.cos(a), cy - off + L * math.sin(a), 'x', 1)
        s.line(cx - L * math.cos(a), cy + off + L * math.sin(a), cx + L * math.cos(a), cy + off - L * math.sin(a), 'x', 1)
        if t < 0.5: s.rect(cx - L, cy - 0.5, 2 * L, 1, 'x', None, r=0.5, alpha=max(0.05, 1 - t * 2.4))
    frames(s, 4, d, labels=['menu', 'converge', 'rotate', 'close'])
@T('Like burst', 'celebration', 'Heart pops with a ring of particles when liked.', 'scale pop + particle burst')
def _(s):
    ks = [1, 0.7, 1.3, 1]
    def d(s, fx, fy, fw, fh, t, i):
        cx, cy = fx + fw / 2, fy + 21
        s.heart(cx, cy, 6 * ks[i], 'd' if i == 0 else 'r')
        if i == 2:
            for k in range(8):
                a = k * math.pi / 4; s.circ(cx + 11 * math.cos(a), cy + 11 * math.sin(a), 1.2, ['r', 'y', 'a', 'g'][k % 4], None)
    frames(s, 4, d, labels=['tap', '0.7', '1.3', '1'])
@T('Error shake', 'wiggle', 'Field shakes side to side to say the input was rejected.', 'x: [0, -8, 8, -6, 6, 0]')
def _(s):
    for dx, al in ((-6, 0.2), (6, 0.2), (-3, 0.35)): s.rect(20 + dx, 22, 80, 14, None, 'r', r=2, lw=0.6, alpha=al)
    s.rect(20, 22, 80, 14, 'w', 'r', r=2, lw=0.8); lbl(s, 24, 31, '••••••', 'x', 5, a='l')
    lbl(s, 20, 46, 'Wrong password', 'r', 4.2, a='l')
    s.arrow(40, 58, 80, 58, 'r', 0.5, 1.2, both=True)
@T('Attention pulse', 'ping', 'Rings expand and fade from a dot to call attention to it.', 'animate-ping · animate-pulse')
def _(s):
    for r_, al in ((22, 0.08), (15, 0.16), (9, 0.3)): s.circ(60, 36, r_, 'a', None, alpha=al)
    s.circ(60, 36, 5, 'a', None)
    mono(s, 60, 70, 'scale 1 → 2, fade out, loop', 'd', 3.4)
@T('Badge bump', 'count change', 'Count badge pops briefly when its number changes.', 'key={count} · scale: [1, 1.3, 1]')
def _(s):
    ks = [(1, '2'), (1.35, '3'), (1, '3')]
    def d(s, fx, fy, fw, fh, t, i):
        cx, cy = fx + fw / 2, fy + 22
        s.rect(cx - 7, cy - 4, 14, 11, None, 'x', r=1.5, lw=0.8); s.arc(cx, cy - 4, 4, 0, 180, 'x', 0.8)
        k, n = ks[i]; s.circ(cx + 7, cy - 6, 3.6 * k, 'r', None); lbl(s, cx + 7, cy - 6 + 1.5 * k, n, 'w', 4.2 * k, f='Inter-Bold')
    frames(s, 3, d, labels=['2', 'bump', '3'])
@T('Hover tilt', '3D tilt', 'Card tilts in 3D toward the pointer, often with a glare.', 'rotateX/rotateY from pointer')
def _(s):
    s.pline([(28, 14), (92, 20), (90, 56), (30, 62)], c='a', fill='al', close=True, lw=0.6)
    s.pline([(70, 22), (88, 24), (86, 38)], c=None, fill='w', close=True, alpha=0.6)
    s.cursor(80, 28, 0.8)
    mono(s, 60, 72, 'rotateY 12° · rotateX -6°', 'a', 3.4)
@T('Tooltip delay', 'hover intent', 'Waits briefly before showing, so passing hovers don\u2019t flash.', 'delayDuration: 300')
def _(s):
    time_axis(s, 8, 58, 104, [0, 100, 200, 300, 400])
    s.rect(8, 40, 104 * 300 / 400, 8, None, 'd', r=1.5, lw=0.4, dash=1); mono(s, 8 + 39, 46, 'wait', 'd', 3.6)
    gbar(s, 8 + 78, 40, 26, 8, 'a', 'show')
    s.rect(70, 14, 36, 11, 'x', None, r=2); lbl(s, 88, 21, 'Shortcut ⌘K', 'w', 3.8) if False else lbl(s, 88, 21.2, 'Settings', 'w', 4)
    s.pline([(86, 25), (88, 28), (90, 25)], c=None, fill='x', close=True)
@T('Focus transition', 'focus ring animation', 'The focus ring grows in smoothly when a control gains focus.', 'focus-visible:ring-2')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        g = 2.6 * EASE_OUT(t); x, y, w, h = fx + 4, fy + 15, fw - 8, 11
        if g > 0.1: s.rect(x - g, y - g, w + 2 * g, h + 2 * g, None, '#A5B4FC', r=2 + g, lw=1.2 * (g / 2.6) + 0.2)
        s.rect(x, y, w, h, 'w', 'a' if t > 0 else 'd', r=2, lw=0.6)
    frames(s, 4, d, labels=['blur', '', '', 'focus'])
