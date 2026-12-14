from sk import *
from terms1 import section, T

# ============ 6. FEEDBACK & STATES ============
section('Feedback & States', 'How a component looks as it is used, waits, succeeds, or fails.')

@T('Hover', ':hover', 'Visual change when the pointer rests over an interactive element.')
def _(s):
    s.page()
    s.btn(14, 28, 40, 12, 'Button', 'soft', 5.6); s.rect(66, 28, 40, 12, 'am', None, r=3.6)
    s.text(86, 35.6, 'Button', 5.6, 'a', 'Inter-SemiBold', 'c'); s.cursor(94, 34, 0.9)
    s.text(34, 52, 'default', 4.8, 'd', anchor='c'); s.text(86, 52, 'hover', 4.8, 'a', 'Inter-SemiBold', 'c')

@T('Focus ring', ':focus-visible', 'Outline around the element that has keyboard focus.')
def _(s):
    s.page()
    s.rect(18, 15, 84, 16, None, 'am', r=4, lw=2.4); s.field(20, 17, 80, 12, 'a', lw=1)
    s.text(25, 25, 'Search', 5.6, 'x'); s.line(26 + s.tw('Search', 5.6), 19.5, 26 + s.tw('Search', 5.6), 26.5, 'a', 0.6)
    s.rect(38, 44, 44, 16, None, 'am', r=5, lw=2.4); s.btn(40, 46, 40, 12, 'Submit', size=5.4)
    s.rect(88, 49, 13, 6, 'l', 'm', r=1.2, lw=0.5); s.text(94.5, 53.4, 'Tab', 4, 'k', 'Inter-SemiBold', 'c')

@T('Active', 'pressed', 'Momentary state while an element is being clicked or tapped.')
def _(s):
    s.page()
    s.shadow(14, 28, 40, 12, 3.6, 1); s.btn(14, 28, 40, 12, 'Press', size=5.6)
    s.rect(67, 29.4, 38, 11, '#3730A3', None, r=3.6); s.text(86, 36.4, 'Press', 5.4, 'w', 'Inter-SemiBold', 'c')
    s.cursor(90, 34, 0.9)
    s.text(34, 52, 'default', 4.8, 'd', anchor='c'); s.text(86, 52, 'active', 4.8, 'a', 'Inter-SemiBold', 'c')

@T('Selected', 'checked / current', 'Persistent highlight showing the chosen item among options.')
def _(s):
    s.page()
    for i in range(3):
        x = 12 + i * 33; sel = i == 1
        s.rect(x, 16, 29, 40, 'al' if sel else 'w', 'a' if sel else 'm', r=3, lw=1.3 if sel else 0.7)
        s.circ(x + 14.5, 28, 5, 'am' if sel else 'l', None); s.bar(x + 6, 39, 17, 'a' if sel else 'k', 2.6); s.bar(x + 8, 45, 13, 'm', 2.2)
        if sel: s.circ(x + 25, 20, 3.6, 'a', None); s.check(x + 25, 20.2, 1.6, 'w', 0.8)

@T('Disabled', None, 'Unavailable control: faded, non-interactive, with no hover response.')
def _(s):
    s.page()
    s.btn(14, 18, 40, 12, 'Submit', 'disabled', 5.6); s.field(62, 18, 44, 12, 'm', 'l'); s.bar(67, 22.8, 22, 'm', 2.4)
    s.rect(14, 44, 9, 9, 'l', 'm', r=2); s.bar(28, 47, 30, 'm', 2.8)
    s.circ(86, 48, 6, 'w', 'r', 1.1); s.line(82, 52, 90, 44, 'r', 1.1)
    s.text(86, 62, 'not-allowed', 4.4, 'd', anchor='c')

@T('Loading state', 'pending', 'Control shows progress and blocks repeats while work is in flight.')
def _(s):
    s.page()
    s.rect(28, 16, 64, 14, 'am', None, r=4); s.circ(42, 23, 3.4, None, 'w', 1.2, alpha=0.4); s.arc(42, 23, 3.4, 90, -100, 'w', 1.2)
    s.text(48, 25.2, 'Saving…', 6, 'w', 'Inter-SemiBold')
    for i in range(3): s.bar(28, 42 + i * 8, [64, 50, 58][i], 'm', 4)

@T('Error state', 'invalid', 'Red border, icon, and message when input fails validation.')
def _(s):
    s.page(); s.text(18, 18, 'Email', 5.4, 'k', 'Inter-SemiBold')
    s.field(18, 21, 84, 13, 'r', lw=1.1); s.text(23, 29.6, 'tim@example', 5.8, 'x')
    s.circ(95, 27.5, 3.4, 'r', None); s.text(95, 29.4, '!', 5, 'w', 'Inter-Bold', 'c')
    s.text(18, 42, 'Enter a valid email address.', 5, 'r', 'Inter-Medium')

@T('Success state', None, 'Green confirmation that an action or input went through.')
def _(s):
    s.page(); s.circ(60, 24, 10, 'gl', None); s.circ(60, 24, 6.4, 'g', None); s.check(60, 24.3, 3, 'w', 1.3)
    s.text(60, 46, 'Payment complete', 6.6, 'x', 'Inter-SemiBold', 'c'); s.bar(38, 52, 44, 'm', 2.6)
    s.btn(46, 60, 28, 8, 'Done', size=4.8)

@T('Warning state', 'caution', 'Amber signal that something needs attention but is not broken.')
def _(s):
    s.page()
    s.rect(14, 18, 92, 22, 'yl', 'y', r=3, lw=0.8)
    s.pline([(25, 23), (31, 34), (19, 34)], c=None, fill='y', close=True); s.text(25, 33, '!', 5.4, 'w', 'Inter-Bold', 'c')
    s.text(36, 27, 'Storage 92% full', 5.8, 'x', 'Inter-SemiBold'); s.bar(36, 31.6, 50, 'd', 2.4)
    s.rect(14, 50, 92, 4, 'l', None, r=2); s.rect(14, 50, 85, 4, 'y', None, r=2)

@T('Inline validation', None, 'Live feedback beside a field as the user types, not after submit.')
def _(s):
    s.page(); s.text(16, 12, 'Password', 5.2, 'k', 'Inter-SemiBold')
    s.field(16, 15, 88, 11, 'a', lw=1)
    for i in range(7): s.circ(22 + i * 4, 20.5, 1.1, 'x', None)
    for i, (ok, l) in enumerate([(True, '8+ characters'), (True, 'One number'), (False, 'One symbol')]):
        y = 35 + i * 9
        if ok: s.circ(20, y, 3, 'g', None); s.check(20, y + 0.2, 1.4, 'w', 0.7)
        else: s.circ(20, y, 3, 'w', 'd', 0.8); s.xm(20, y, 1, 'd', 0.6)
        s.text(26, y + 1.8, l, 5, 'g' if ok else 'd', 'Inter-Medium')

@T('Helper text', 'hint', 'Small grey guidance under a field explaining what to enter.')
def _(s):
    s.page(); s.text(18, 20, 'Username', 5.4, 'k', 'Inter-SemiBold')
    s.field(18, 23, 84, 13, 'd'); s.text(23, 31.6, 'tolewis', 5.8, 'x')
    s.text(18, 44, 'Letters, numbers, underscores.', 4.8, 'd', 'Inter-Regular')
    s.text(102, 44, '7/15', 4.6, 'd', anchor='r')

@T('Placeholder', None, 'Faint example text inside an empty input; vanishes on typing.')
def _(s):
    s.page(); s.text(18, 20, 'Email', 5.4, 'k', 'Inter-SemiBold')
    s.field(18, 23, 84, 13, 'd'); s.text(23, 31.6, 'you@example.com', 5.8, 'd', 'Inter-Regular')
    s.field(18, 44, 84, 13, 'd'); s.text(23, 52.6, 'Search…', 5.8, 'd', 'Inter-Regular'); s.search(96, 50.5, 2, 'd')

@T('Indeterminate', 'mixed', 'Partial state: a parent checkbox when only some children are checked.')
def _(s):
    s.page()
    s.rect(16, 12, 9, 9, 'a', None, r=2); s.line(18.4, 16.5, 22.6, 16.5, 'w', 1.2); s.bar(30, 15.2, 34, 'x', 2.8)
    for i, on in enumerate((True, False, True)):
        y = 27 + i * 12; s.line(20.5, y - 4, 20.5, y + 4.5, 'm', 0.6)
        if on: s.rect(28, y, 8, 8, 'a', None, r=1.8); s.check(32, y + 4.1, 2.2)
        else: s.rect(28, y, 8, 8, 'w', 'd', r=1.8)
        s.bar(41, y + 2.8, 28, 'k', 2.4)

@T('Notification dot', 'unread indicator', 'Tiny colored dot signaling something new without a count.')
def _(s):
    s.page()
    for i in range(3):
        x = 22 + i * 30
        s.rect(x - 7, 20, 14, 14, 'l', None, r=3.5); s.rect(x - 3, 24.5, 6, 5.4, None, 'k', r=1, lw=0.8)
        if i != 1: s.circ(x + 5.5, 21.5, 2.2, 'r', 'w', 0.8)
    for i in range(2):
        y = 46 + i * 10
        if i == 0: s.circ(16, y + 1.4, 1.6, 'a', None)
        s.bar(22, y, 50, 'x' if i == 0 else 'd', 2.8)

@T('Read-only', None, 'Visible, selectable value that cannot be edited; unlike disabled.')
def _(s):
    s.page(); s.text(18, 20, 'Account ID', 5.4, 'k', 'Inter-SemiBold')
    s.field(18, 23, 84, 13, 'm', 'l'); s.text(23, 31.6, 'acct_8F2K91', 5.6, 'x', 'Mono')
    s.rect(92, 27, 5, 4, 'd', None, r=0.6); s.arc(94.5, 27, 1.8, 0, 180, 'd', 0.8)
    s.text(18, 46, 'Copy', 5, 'a', 'Inter-SemiBold')

@T('Unsaved changes', 'dirty state', 'Signals edits not yet saved, often with a save bar.')
def _(s):
    s.page(); s.rect(4, 4, 112, 10, 'l', None, r=0)
    s.rect(8, 6, 42, 8, 'w', None, r=1.5); s.text(12, 11.6, 'settings.tsx', 4.6, 'k'); s.circ(45.5, 10, 1.4, 'k', None)
    s.lines(10, 20, [80, 60, 90, 70], 'm', 6)
    s.rect(10, 52, 100, 14, 'x', None, r=3); s.text(15, 60.6, 'Unsaved changes', 4.6, 'w', 'Inter-Medium')
    s.text(80, 60.6, 'Discard', 4.6, '#D1D5DB', 'Inter-Medium', 'r'); s.btn(84, 55, 22, 8, 'Save', size=4.6)

# ============ 7. VISUAL STYLING ============
section('Visual Styling', 'Surface, depth, color, and type: the look rather than the layout.')

@T('Elevation', 'shadow', 'Perceived height of a surface, expressed through shadow depth.')
def _(s):
    for i in range(3):
        x = 10 + i * 36; y = 22 - i * 3
        s.shadow(x, y, 28, 30, 3, i * 2 + 1 if i else 0); s.rect(x, y, 28, 30, 'w', 'm' if i == 0 else None, r=3, lw=0.5)
        s.text(x + 14, 66, ['flat', 'raised', 'floating'][i], 4.8, 'd', anchor='c')

@T('Border radius', 'rounded corners', 'How rounded corners are: sharp, small, large, or full pill.')
def _(s):
    for i, (r, l) in enumerate(((0, 'none'), (3, 'md'), (8, 'xl'), (14, 'full'))):
        x = 6 + i * 28.5
        s.rect(x, 18, 24, 24, 'al', 'a', r=r, lw=1); s.text(x + 12, 54, l, 5, 'k', 'Inter-SemiBold', 'c')

@T('Divider', 'separator', 'Thin line separating groups of content, horizontal or vertical.')
def _(s):
    s.page()
    for i in range(3):
        s.bar(14, 12 + i * 10, 50 - i * 8, 'k', 2.6)
        if i < 2: s.line(12, 17 + i * 10, 108, 17 + i * 10, 'm', 0.7)
    s.line(12, 50, 50, 50, 'm', 0.7); s.text(60, 51.8, 'OR', 4.6, 'd', 'Inter-SemiBold', 'c'); s.line(70, 50, 108, 50, 'm', 0.7)
    s.bar(14, 62, 18, 'd', 2.4); s.line(37, 60, 37, 67, 'm', 0.8); s.bar(42, 62, 18, 'd', 2.4); s.line(65, 60, 65, 67, 'm', 0.8); s.bar(70, 62, 18, 'd', 2.4)

@T('Glassmorphism', 'frosted glass', 'Translucent blurred panel over a colorful background.')
def _(s):
    s.page(fill='#EDE9FE'); s.clip(4, 4, 112, 70)
    s.circ(30, 26, 20, 'a', None, alpha=0.8); s.circ(90, 56, 22, 'p', None, alpha=0.6); s.circ(80, 14, 12, 'y', None, alpha=0.55)
    for k in range(5): s.rect(24 - k, 18 - k, 72 + 2 * k, 42 + 2 * k, 'w', None, r=5 + k, alpha=0.08)
    s.rect(24, 18, 72, 42, 'w', 'w', r=5, alpha=0.55, lw=0.8)
    s.bar(31, 26, 30, 'x', 3.4); s.lines(31, 34, [54, 44], 'k', 5)
    s.unclip()

@T('Gradient', None, 'Smooth blend between colors: linear, radial, or mesh.')
def _(s):
    cv = s.c; cv.saveState(); p = cv.beginPath()
    p.roundRect(s.X(4), s.Y(74), s.d(112), s.d(70), s.d(4)); cv.clipPath(p, stroke=0, fill=0)
    cv.linearGradient(s.X(4), s.Y(74), s.X(116), s.Y(4), (C('a'), C('#EC4899')), extend=False)
    cv.restoreState()
    s.text(12, 64, 'linear-gradient(→)', 5.4, 'w', 'Mono')

@T('Typography hierarchy', 'type scale', 'Distinct sizes and weights for display, headings, body, and captions.')
def _(s):
    s.page()
    s.text(10, 20, 'Display', 14, 'x', 'Inter-ExtraBold'); s.text(10, 32, 'Heading 1', 9, 'x', 'Inter-Bold')
    s.text(10, 42, 'Heading 2', 7, 'x', 'Inter-SemiBold'); s.text(10, 51, 'Body text for paragraphs', 5.4, 'k', 'Inter-Regular')
    s.text(10, 59, 'CAPTION · 12PX', 4.2, 'd', 'Inter-SemiBold')
    for i, (y, h) in enumerate(((20, 14), (32, 9), (42, 7), (51, 5.4), (59, 4.2))): s.text(110, y, f'{[48, 32, 24, 16, 12][i]}', 4.4, 'a', 'Mono', 'r')

@T('Visual weight', 'emphasis', 'How strongly an element draws the eye through size, color, contrast.')
def _(s):
    s.page()
    s.rect(12, 14, 26, 50, 'l', None, r=2); s.rect(82, 14, 26, 50, 'l', None, r=2)
    s.shadow(44, 22, 32, 36, 3, 2); s.rect(44, 22, 32, 36, 'a', None, r=3)
    s.bar(48, 28, 18, 'w', 3.2); s.text(60, 50, '★', 9, 'w', 'Inter-Bold', 'c')
    s.bar(16, 20, 14, 'm', 2.4); s.bar(86, 20, 14, 'm', 2.4)

@T('Density', 'compact vs comfortable', 'How tightly content is packed: compact, default, or comfortable.')
def _(s):
    s.page(4, 4, 54, 70); s.page(62, 4, 54, 70)
    for i in range(9):
        y = 8 + i * 7; s.bar(9, y + 1, 30 - (i % 3) * 5, 'k', 2); 
        if i < 8: s.line(8, y + 5, 54, y + 5, 'l', 0.5)
    for i in range(4):
        y = 9 + i * 16; s.bar(68, y + 3, 30 - (i % 3) * 5, 'k', 2.6); s.bar(68, y + 8, 22, 'm', 2.2)
        if i < 3: s.line(66, y + 14, 112, y + 14, 'l', 0.6)

@T('Icon button', None, 'Button showing only an icon; needs an accessible label or tooltip.')
def _(s):
    s.page()
    xs = (22, 46, 70, 94)
    for i, x in enumerate(xs):
        kind = ['w', 'al', 'a', None][i]
        if i < 3: s.rect(x - 8, 26, 16, 16, kind, 'm' if i == 0 else None, r=4)
        else: s.circ(x, 34, 8, None, None)
        c = 'w' if i == 2 else ('a' if i == 1 else 'k')
        if i == 0: s.xm(x, 34, 2.4, c, 1)
        elif i == 1: s.pline([(x, 38), (x - 4, 33.5), (x - 3, 30.5), (x, 31.5), (x + 3, 30.5), (x + 4, 33.5)], c=c, lw=1, close=True)
        elif i == 2: s.plus(x, 34, 3.2, 'w', 1.2)
        else: s.dots(x, 34, 'k', False, 1, 3)
    s.text(60, 56, 'aria-label="Close"', 5, 'd', 'Mono', 'c')

@T('Filled vs outlined', 'variants', 'Style variants: solid fill, tonal tint, outline, or text-only.')
def _(s):
    s.page()
    for i, (k, l) in enumerate((('primary', 'Filled'), ('soft', 'Tonal'), ('outline', 'Outlined'), ('ghost', 'Text'))):
        x = 9 + (i % 2) * 52; y = 16 + (i // 2) * 24
        s.btn(x, y, 46, 12, l, k, 5.6)

@T('Dark mode', 'theme', 'Alternate color theme with dark surfaces and light text.')
def _(s):
    s.page(4, 4, 54, 70); s.rect(62, 4, 54, 70, 'x', None, r=3)
    for x0, dark in ((4, False), (62, True)):
        s.circ(x0 + 9, 13, 3, 'am' if not dark else 'a', None); s.bar(x0 + 15, 11.5, 22, 'x' if not dark else 'w', 2.8)
        s.rect(x0 + 6, 22, 42, 22, 'l' if not dark else '#374151', None, r=2.5)
        s.lines(x0 + 6, 50, [40, 32, 38], 'm' if not dark else '#4B5563', 5.5)
        s.btn(x0 + 6, 63, 20, 6.5)

@T('Accent color', 'brand / primary color', 'One highlight color reserved for key actions and selected states.')
def _(s):
    s.page(); s.lines(10, 12, [50, 70, 40], 'm', 6)
    s.btn(10, 34, 30, 9, 'Upgrade', size=4.8); s.text(46, 40.4, 'Learn more', 5, 'a', 'Inter-SemiBold')
    for i, c in enumerate(('a', 'am', 'al', 'x', 'd', 'l')):
        s.rect(10 + i * 17, 54, 14, 12, c, 'm' if c == 'l' else None, r=2)

@T('Contrast', 'WCAG ratio', 'Lightness difference between text and background; affects readability.')
def _(s):
    s.page(4, 4, 54, 70); s.page(62, 4, 54, 70)
    s.text(31, 38, 'Aa', 20, 'x', 'Inter-Bold', 'c'); s.text(89, 38, 'Aa', 20, '#D1D5DB', 'Inter-Bold', 'c')
    s.circ(16, 60, 3.4, 'g', None); s.check(16, 60.2, 1.6, 'w', 0.8); s.text(22, 62, '15.8 : 1', 5, 'k', 'Inter-SemiBold')
    s.circ(74, 60, 3.4, 'r', None); s.xm(74, 60, 1.3, 'w', 0.8); s.text(80, 62, '1.5 : 1', 5, 'k', 'Inter-SemiBold')

@T('Hairline border', 'stroke', 'Very thin 1px border that defines edges without heavy lines.')
def _(s):
    s.rect(10, 16, 46, 40, 'w', 'm', r=4, lw=0.4); s.rect(64, 16, 46, 40, 'w', 'x', r=4, lw=2.4)
    s.lines(16, 24, [30, 22, 26], 'm', 6); s.lines(70, 24, [30, 22, 26], 'm', 6)
    s.text(33, 66, '1px hairline', 5, 'a', 'Inter-SemiBold', 'c'); s.text(87, 66, '3px heavy', 5, 'd', 'Inter-Medium', 'c')

@T('Neumorphism', 'soft UI', 'Soft extruded shapes using paired light and dark shadows.')
def _(s):
    s.page(fill='#E9ECF2')
    for k in range(4): s.rect(26 + k * 0.8, 20 + k * 0.8, 30, 30, '#B8BFCC', None, r=8, alpha=0.18)
    for k in range(4): s.rect(26 - k * 0.8, 20 - k * 0.8, 30, 30, 'w', None, r=8, alpha=0.3)
    s.rect(26, 20, 30, 30, '#E9ECF2', None, r=8)
    s.circ(84, 35, 14, '#DDE1E8', None); s.circ(84, 35, 12.5, '#E9ECF2', None); s.arc(84, 35, 13, 200, 180, '#C4CAD6', 1.4)

@T('Diegetic UI', 'in-world interface', 'Interface that exists inside the scene itself, not an overlay or HUD.')
def _(s):
    s.page(fill='#EEF0F5'); s.clip(4, 4, 112, 70)
    s.pline([(4, 52), (116, 52)], c='d', lw=0.6)
    for x in (10, 34, 60, 86, 110): s.line(60, 30, x * 1.0 if False else (x - 60) * 3 + 60, 74, 'm', 0.5)
    s.pline([(30, 52), (30, 14), (60, 22), (60, 52)], c='d', fill='w', close=True, lw=0.6)
    s.pline([(36, 22), (54, 27), (54, 40), (36, 37)], c='a', fill='al', close=True, lw=0.8)
    s.pline([(39, 28), (51, 31)], c='a', lw=0.7); s.pline([(39, 32), (47, 34)], c='am', lw=0.7)
    s.rect(80, 36, 9, 16, 'k', None, r=2); s.circ(84.5, 32, 3.6, 'k', None)
    s.rect(70, 8, 42, 9, None, 'r', r=2, dash=1); s.text(91, 14.2, 'not a HUD', 4.6, 'r', 'Inter-SemiBold', 'c')
    s.unclip()

# ============ 8. INTERACTION & MOTION ============
section('Interaction & Motion', 'Gestures, movement, and timing that make an interface feel alive.')

@T('Drag handle', 'grip', 'Dotted grip area you grab to reorder or resize an item.')
def _(s):
    s.page()
    for i in range(4):
        y = 10 + i * 15; act = i == 1
        if act: s.shadow(14, y, 92, 12, 2, 2)
        s.rect(14, y, 92, 12, 'w', 'a' if act else 'm', r=2, lw=1 if act else 0.6)
        s.grip(21, y + 6, 'a' if act else 'd'); s.bar(28, y + 4.6, 40 - i * 4, 'k', 2.6)

@T('Drag and drop', 'DnD', 'Pick an item up, move it, and release over a drop target.')
def _(s):
    s.page()
    s.rect(12, 10, 40, 14, 'l', 'm', r=2, dash=1); s.text(32, 18.6, 'placeholder', 4.4, 'd', anchor='c')
    s.rect(12, 28, 40, 14, 'w', 'm', r=2); s.bar(16, 33.6, 24, 'k', 2.6)
    s.rect(64, 30, 44, 38, 'al', 'a', r=3, dash=1.6, lw=0.9); s.text(86, 62, 'Drop here', 5, 'a', 'Inter-SemiBold', 'c')
    s.shadow(70, 36, 34, 14, 2, 3); s.rect(70, 36, 34, 14, 'w', 'a', r=2, lw=1); s.bar(74, 41.6, 20, 'k', 2.6)
    s.cursor(96, 44, 0.8); s.curve((34, 12), (50, 2), (66, 10), (80, 34), 'am', 0.8, dash=1.2)

@T('Infinite scroll', None, 'More items load automatically as you near the bottom; no pages.')
def _(s):
    s.page(); s.clip(4, 4, 112, 70)
    for i in range(3):
        y = 7 + i * 19; s.rect(14, y, 92, 16, 'w', 'm', r=2.5, alpha=1 if i < 2 else 0.5)
        s.avatar(21, y + 8, 3.6, 'am'); s.bar(28, y + 5, 40, 'k', 2.6); s.bar(28, y + 10, 60, 'm', 2.2)
    s.unclip(); s.circ(60, 68, 3.4, None, 'l', 1.2); s.arc(60, 68, 3.4, 90, -110, 'a', 1.2)

@T('Pull to refresh', None, 'Drag down from the top of a list to reload it.')
def _(s):
    s.phone(38, 2, 44, 74)
    s.circ(60, 13, 4.4, 'w', 'm'); s.arc(60, 13, 2.6, 60, 280, 'a', 1); s.pline([(62.4, 9.8), (63.6, 11.9), (61.2, 12.2)], c='a', fill='a', close=True, lw=0.4)
    for i in range(4):
        y = 22 + i * 13; s.rect(41, y, 38, 11, 'w', 'm', r=2); s.bar(44, y + 4, 24, 'k', 2.4)
    s.arrow(88, 14, 88, 34, 'a', 0.9, 2)

@T('Swipe actions', None, 'Swipe a row sideways to reveal actions like archive or delete.')
def _(s):
    s.page()
    s.rect(12, 14, 96, 14, 'w', 'm', r=2); s.avatar(19, 21, 3.6); s.bar(26, 19.6, 40, 'k', 2.6)
    s.clip(12, 34, 96, 14, 2); s.rect(70, 34, 19, 14, 'y', None, r=0); s.rect(89, 34, 19, 14, 'r', None, r=0); s.unclip()
    s.text(79.5, 42.6, 'Archive', 4.2, 'w', 'Inter-SemiBold', 'c'); s.text(98.5, 42.6, 'Delete', 4.2, 'w', 'Inter-SemiBold', 'c')
    s.rect(-14 + 26, 34, 58, 14, 'w', 'm', r=2); s.avatar(19, 41, 3.6); s.bar(26, 39.6, 34, 'k', 2.6)
    s.arrow(60, 58, 34, 58, 'a', 0.9, 2)
    s.rect(12, 62, 96, 10, 'w', 'm', r=2); s.bar(26, 65.8, 30, 'k', 2.4)

@T('Transition', 'animation', 'Animated change between states: fade, slide, scale, or expand.')
def _(s):
    s.page(fill='l')
    for k, a in enumerate((0.15, 0.3, 0.55)):
        s.rect(14 + k * 12, 20, 36, 36, 'a', None, r=3, alpha=a)
    s.shadow(62, 20, 36, 36, 3, 2); s.rect(62, 20, 36, 36, 'a', None, r=3)
    s.arrow(16, 66, 98, 66, 'a', 0.9, 2.2); s.text(57, 13, 'opacity + translateX · 200ms', 4.8, 'k', 'Mono', 'c')

@T('Easing curve', 'cubic-bezier', 'Acceleration profile of motion: ease-in, ease-out, spring.')
def _(s):
    s.page()
    s.line(16, 64, 104, 64, 'd', 0.7); s.line(16, 64, 16, 10, 'd', 0.7)
    s.line(16, 64, 104, 10, 'm', 0.6, dash=1.2)
    s.line(16, 64, 52, 64, 'am', 0.6); s.line(104, 10, 72, 10, 'am', 0.6)
    s.circ(52, 64, 2, 'w', 'a'); s.circ(72, 10, 2, 'w', 'a')
    s.curve((16, 64), (52, 64), (72, 10), (104, 10), 'a', 1.6)
    s.text(20, 16, 'ease-in-out', 5, 'a', 'Mono')

@T('Micro-interaction', None, 'Small, focused animated response to one action, like a heart pop.')
def _(s):
    s.page()
    s.heart(60, 34, 19, 'r')
    for k in range(8):
        a = k * math.pi / 4; s.line(60 + 17 * math.cos(a), 33 + 17 * math.sin(a), 60 + 22 * math.cos(a), 33 + 22 * math.sin(a), 'r', 1)
    s.text(60, 66, '128 → 129', 5.4, 'k', 'Inter-SemiBold', 'c')

@T('Optimistic UI', 'optimistic update', 'Show the result instantly, before the server confirms; roll back on error.')
def _(s):
    s.page()
    for i in range(3):
        y = 10 + i * 15
        new = i == 2
        s.rect(40 if not new else 40, y, 66, 12, 'a' if new else 'al', None, r=4)
        s.bar(45, y + 4.6, 40, 'w' if new else 'am', 2.6)
    s.text(104, 59, 'sent ✓ (pending server)', 4.4, 'a', 'Inter-SemiBold', 'r')
    s.circ(18, 66, 4, 'l', 'd'); s.text(18, 67.6, 'API', 3.4, 'k', 'Inter-Bold', 'c')
    s.curve((24, 64), (36, 60), (36, 52), (38, 46), 'd', 0.7, dash=1)

@T('Ripple', 'ink ripple', 'Expanding circle from the touch point on press (Material style).')
def _(s):
    s.page(); s.clip(16, 22, 88, 28, 6); s.rect(16, 22, 88, 28, 'a', None, r=6)
    for r, a in ((22, 0.12), (14, 0.2), (7, 0.3)): s.circ(46, 38, r, 'w', None, alpha=a)
    s.unclip(); s.text(70, 39, 'Tap', 7, 'w', 'Inter-SemiBold', 'c'); s.cursor(45, 37, 0.85)

@T('Shared element transition', 'hero / morph', 'An element morphs from one screen into its place on the next.')
def _(s):
    s.page(4, 14, 36, 50); s.img(9, 20, 26, 18, 'al', None)
    s.lines(9, 43, [24, 18], 'm', 5)
    s.page(72, 4, 44, 70); s.img(72, 4, 44, 32, 'al', None, r=3)
    s.lines(77, 42, [34, 28, 32], 'm', 6)
    for k in range(3): s.rect(35 + k * 10, 18 - k * 4, 26 + k * 5, 18 + k * 5, None, 'am', r=2, dash=1, lw=0.6)
    s.arrow(40, 44, 70, 44, 'a', 0.9, 2)

@T('Parallax', None, 'Background layers scroll slower than foreground, creating depth.')
def _(s):
    s.page(fill='#EEF0FF'); s.clip(4, 4, 112, 70)
    s.circ(90, 18, 6, 'yl', None)
    s.pline([(4, 50), (30, 26), (52, 44), (78, 20), (116, 48), (116, 74), (4, 74)], c=None, fill='am', close=True)
    s.pline([(4, 62), (40, 40), (70, 60), (96, 44), (116, 58), (116, 74), (4, 74)], c=None, fill='a', close=True)
    s.unclip()
    s.arrow(20, 14, 26, 14, 'k', 0.7, 1.4); s.arrow(20, 34, 34, 34, 'w', 0.8, 1.6); s.arrow(20, 66, 44, 66, 'w', 0.9, 1.8)

@T('Scroll snap', None, 'Scrolling settles precisely on item boundaries, like a carousel.')
def _(s):
    s.page(); s.clip(4, 4, 112, 70)
    for i in range(4): s.rect(-16 + i * 40, 16, 34, 40, 'al' if i == 1 else 'l', 'a' if i == 1 else None, r=3, lw=1)
    s.unclip()
    s.line(41, 9, 41, 63, 'a', 0.8, dash=1.4); s.text(41, 69, 'snap-start', 4.8, 'a', 'Mono', 'c')
    s.arrow(80, 66, 64, 66, 'd', 0.7, 1.6)

@T('Progressive disclosure', None, 'Reveal advanced options only when needed, keeping the default simple.')
def _(s):
    s.page()
    for i in range(2): s.text(16, 12 + i * 15, ['Name', 'Email'][i], 4.6, 'k', 'Inter-SemiBold'); s.field(16, 14 + i * 15, 88, 8)
    s.chev(18, 47, 'right', 1.6, 'a', 0.9); s.text(22, 48.8, 'More options', 5, 'a', 'Inter-SemiBold')
    s.rect(16, 54, 88, 16, None, 'am', r=2, dash=1.2); s.lines(21, 59, [40, 30], 'l', 5)

@T('Lazy loading', None, 'Defer loading images or code until they scroll into view.')
def _(s):
    s.page(); s.clip(4, 4, 112, 70)
    for r in range(3):
        for c in range(3):
            x, y = 10 + c * 35, 8 + r * 23
            if r == 0: s.img(x, y, 31, 20, 'al', None)
            elif r == 1: s.rect(x, y, 31, 20, 'l', None, r=2); s.circ(x + 15.5, y + 10, 3.2, None, 'm', 1); s.arc(x + 15.5, y + 10, 3.2, 90, -90, 'a', 1)
            else: s.rect(x, y, 31, 20, None, 'm', r=2, dash=1)
    s.unclip(); s.line(4, 52.5, 116, 52.5, 'a', 0.6, dash=1.2)

@T('Keyboard shortcut', 'hotkey', 'Key combo that triggers an action; often shown beside menu items.')
def _(s):
    s.page()
    for i, k in enumerate(('⌘', 'Shift', 'P')):
        x = [24, 42, 72][i]; w = [14, 24, 14][i]
        s.rect(x, 18 + 1.4, w, 14, 'm', None, r=3); s.rect(x, 18, w, 13, 'w', 'd', r=3, lw=0.7)
        s.text(x + w / 2, 27, k, 6 if len(k) == 1 else 5, 'x', 'Inter-SemiBold', 'c')
        if i < 2: s.text(x + w + (4 if i == 0 else 3), 27, '+', 6, 'd', 'Inter-SemiBold', 'c')
    s.rect(24, 46, 72, 12, 'l', None, r=2); s.text(29, 53.6, 'Command palette', 5, 'k'); s.text(91, 53.6, '⇧⌘P', 5, 'd', anchor='r')

# ============ 9. SPACING & LAYOUT VOCABULARY ============
section('Spacing & Layout Vocabulary', 'CSS and Tailwind words that pin down exactly where things go.')

@T('Padding vs margin', 'box model', 'Padding is space inside the border; margin is space outside it.')
def _(s):
    s.rect(8, 4, 104, 70, 'yl', 'y', r=2, dash=1.2, lw=0.6); s.text(12, 10.5, 'margin', 4.6, 'y', 'Mono')
    s.rect(20, 14, 80, 50, 'gl', 'k', r=2, lw=0.9); s.text(24, 20.5, 'padding', 4.6, 'g', 'Mono')
    s.rect(34, 26, 52, 26, 'al', 'a', r=1.5, lw=0.6); s.text(60, 41, 'content', 5.4, 'a', 'Mono', 'c')
    s.text(103, 66, 'border', 4.6, 'k', 'Mono', 'r')

@T('Gap', 'gap-4', 'Uniform space between flex or grid children, without margins.')
def _(s):
    s.page()
    for i in range(3): s.rect(12 + i * 35, 20, 26, 30, 'w', 'k', r=2, lw=0.8)
    for i in range(2):
        x = 38 + i * 35; s.rect(x, 20, 9, 30, 'al', None, r=0)
        for yy in range(20, 50, 3): s.line(x, yy + 3, x + 9, yy, 'am', 0.4)
        s.arrow(x + 0.8, 35, x + 8.2, 35, 'a', 0.6, 1.2, both=True)
    s.text(60, 62, 'gap: 16px', 5.2, 'a', 'Mono', 'c')

@T('Align items', 'cross axis', 'Positions children on the cross axis: start, center, end, stretch.')
def _(s):
    s.page(); s.line(8, 38, 112, 38, 'a', 0.6, dash=1.4)
    for i, h in enumerate((14, 30, 22, 10)): s.rect(14 + i * 24, 38 - h / 2, 18, h, 'al', 'a', r=2, lw=0.7)
    s.text(60, 66, 'items-center', 5.2, 'a', 'Mono', 'c')

@T('Justify content', 'main axis', 'Distributes children along the main axis: start, center, end.')
def _(s):
    s.page()
    for r, (mode, l) in enumerate((('start', 'justify-start'), ('center', 'justify-center'), ('end', 'justify-end'))):
        y = 9 + r * 21; s.rect(10, y, 100, 13, 'l', None, r=2)
        off = {'start': 12, 'center': 43, 'end': 74}[mode]
        for i in range(3): s.rect(off + i * 11, y + 2.5, 9, 8, 'a', None, r=1.5)
        s.text(108, y + 18, l, 4.4, 'k', 'Mono', 'r')

@T('Space between', 'justify-between', 'Pushes first and last items to the edges, spacing the rest evenly.')
def _(s):
    s.page(); s.rect(10, 22, 100, 16, 'l', None, r=2)
    for x in (13, 54, 95): s.rect(x, 25, 12, 10, 'a', None, r=1.5)
    for x in (25, 66): s.arrow(x + 1, 30, x + 28, 30, 'a', 0.6, 1.4, both=True)
    s.rect(10, 50, 100, 12, 'w', 'm', r=2); s.circ(17, 56, 2.6, 'k', None); s.bar(22, 55, 16, 'k', 2.2); s.btn(88, 52, 18, 8)
    s.text(60, 72, 'logo ←→ actions', 4.6, 'd', 'Mono', 'c')

@T('Flexbox', 'flex-row / flex-col', 'One-dimensional layout: items flow in a row or a column.')
def _(s):
    s.page()
    s.rect(10, 10, 62, 18, 'l', None, r=2)
    for i in range(3): s.rect(13 + i * 19, 13, 16, 12, 'al', 'a', r=1.5, lw=0.6)
    s.arrow(12, 34, 70, 34, 'a', 0.8, 2); s.text(41, 41, 'flex-row', 4.6, 'a', 'Mono', 'c')
    s.rect(84, 10, 24, 56, 'l', None, r=2)
    for i in range(3): s.rect(87, 13 + i * 17, 18, 14, 'al', 'a', r=1.5, lw=0.6)
    s.arrow(80, 12, 80, 64, 'a', 0.8, 2); s.text(41, 62, 'flex-col ↓', 4.6, 'a', 'Mono', 'c')

@T('CSS Grid', 'grid-cols / col-span', 'Two-dimensional layout of rows and columns; items can span cells.')
def _(s):
    s.page()
    for r in range(3):
        for c in range(4): s.rect(10 + c * 25.5, 8 + r * 21, 23, 19, 'l', 'm', r=1.5, lw=0.5, dash=0.8)
    s.rect(10, 8, 48.5, 19, 'al', 'a', r=1.5, lw=0.9); s.text(34, 19.4, 'col-span-2', 4.6, 'a', 'Mono', 'c')
    s.rect(86.5, 8, 23, 40, 'al', 'a', r=1.5, lw=0.9); s.text(98, 30, 'row-', 4.4, 'a', 'Mono', 'c'); s.text(98, 35, 'span-2', 4.4, 'a', 'Mono', 'c')
    s.rect(10, 50, 74, 19, 'a', None, r=1.5)

@T('Stack', 'VStack / HStack', 'Children laid out in a single line with consistent spacing.')
def _(s):
    s.page()
    for i in range(4): s.rect(14, 10 + i * 15, 36, 11, 'al', 'a', r=2, lw=0.6)
    s.text(32, 72, 'VStack', 4.8, 'a', 'Mono', 'c')
    for i in range(3): s.rect(60 + i * 17, 32, 14, 14, 'al', 'a', r=2, lw=0.6)
    s.text(84, 56, 'HStack', 4.8, 'a', 'Mono', 'c')

@T('Flex grow', 'flex-1 / fill', 'Lets one item expand to fill remaining space while others stay fixed.')
def _(s):
    s.page(); s.rect(8, 24, 104, 20, 'l', None, r=2)
    s.rect(11, 27, 14, 14, 'w', 'k', r=1.5, lw=0.7); s.rect(95, 27, 14, 14, 'w', 'k', r=1.5, lw=0.7)
    s.rect(28, 27, 64, 14, 'al', 'a', r=1.5, lw=0.9); s.arrow(31, 34, 89, 34, 'a', 0.7, 1.6, both=True)
    s.text(60, 56, 'flex-1', 5.2, 'a', 'Mono', 'c'); s.text(18, 56, 'w-12', 4.4, 'd', 'Mono', 'c'); s.text(102, 56, 'w-12', 4.4, 'd', 'Mono', 'c')

@T('Flex wrap', None, 'Items that overflow a row wrap onto the next line.')
def _(s):
    s.page(); s.rect(10, 10, 100, 54, 'l', None, r=2)
    ws = [(22, 0), (30, 0), (18, 0), (24, 1), (34, 1), (20, 1), (26, 2)]
    xs = {0: 13, 1: 13, 2: 13}
    for w, r in ws:
        s.rect(xs[r], 14 + r * 16, w, 12, 'al', 'a', r=2, lw=0.6); xs[r] += w + 3
    s.curve((102, 20), (112, 24), (100, 30), (13, 30), 'a', 0.6, dash=1)
    s.text(60, 72, 'flex-wrap', 4.8, 'a', 'Mono', 'c')

@T('Aspect ratio', None, 'Fixed width-to-height proportion, e.g. 16:9 video or 1:1 avatar.')
def _(s):
    for (x, y, w, h, l) in ((6, 16, 48, 27, '16:9'), (60, 16, 27, 27, '1:1'), (92, 16, 22, 29.3, '3:4')):
        s.img(x, y, w, h, 'al', 'a'); s.text(x + w / 2, 58, l, 6, 'a', 'Mono', 'c')

@T('Max-width', 'measure', 'Upper limit on width, keeping text lines readable on wide screens.')
def _(s):
    s.page(fill='l'); s.rect(30, 4, 60, 70, 'w', None, r=0)
    s.line(30, 4, 30, 74, 'a', 0.6, dash=1.2); s.line(90, 4, 90, 74, 'a', 0.6, dash=1.2)
    s.bar(34, 12, 34, 'k', 3.4); s.lines(34, 20, [52, 48, 52, 44, 52, 40, 50, 30], 'm', 5.5)
    s.arrow(31, 70, 89, 70, 'a', 0.7, 1.6, both=True); s.rect(45, 61, 30, 6, 'w', None, r=1); s.text(60, 65.6, 'max-w-prose', 4.4, 'a', 'Mono', 'c')

@T('Truncation', 'text-ellipsis', 'Cuts overflowing single-line text and ends it with an ellipsis (…).')
def _(s):
    s.page()
    s.rect(14, 18, 70, 12, 'w', 'd', r=2); s.rect(17, 21, 6, 6, 'am', None, r=1)
    s.text(26, 26, 'quarterly-report-fi…', 5.2, 'x', 'Inter-Medium')
    s.line(84, 14, 84, 34, 'a', 0.6, dash=1); s.text(87, 26, 'nal.pdf', 5.2, 'm', 'Inter-Medium')
    s.text(14, 48, 'truncate', 5.2, 'a', 'Mono'); s.text(14, 56, 'overflow:hidden; white-space:nowrap', 4, 'd', 'Mono')

@T('Line clamp', None, 'Limits a paragraph to N lines, then ends with an ellipsis.')
def _(s):
    s.page(); s.img(12, 10, 30, 24, 'al', None)
    s.bar(48, 12, 40, 'x', 3.2)
    s.lines(48, 20, [58, 56], 'd', 5.2); s.bar(48, 30.4, 40, 'd', 2.6); s.text(90, 33, '…', 6, 'k', 'Inter-Bold')
    s.lines(48, 38, [58, 50], 'm', 5.2, 2.6); s.rect(46, 36, 64, 13, 'w', None, r=0, alpha=0.75)
    s.text(48, 60, 'line-clamp-3', 5.2, 'a', 'Mono')

@T('Spacing scale', '4 / 8-point grid', 'Fixed set of spacing steps (4, 8, 12, 16, 24…) used everywhere.')
def _(s):
    s.page()
    x = 10
    for v in (4, 8, 12, 16, 24, 32):
        sz = v * 0.75
        s.rect(x, 44 - sz, sz, sz, 'al', 'a', r=0.8, lw=0.6); s.text(x + sz / 2, 54, str(v), 5, 'k', 'Mono', 'c')
        x += sz + 7
    s.text(60, 66, 'p-1  p-2  p-3  p-4  p-6  p-8', 4.4, 'd', 'Mono', 'c')

@T('Absolute positioning', 'inset / top-right', 'Place an element at exact offsets inside a relative parent.')
def _(s):
    s.rect(12, 8, 96, 62, 'l', 'k', r=3, lw=0.8); s.text(16, 15, 'relative', 4.6, 'k', 'Mono')
    s.rect(76, 20, 22, 14, 'a', None, r=2); s.text(87, 28.6, 'absolute', 4.2, 'w', 'Mono', 'c')
    s.arrow(87, 9, 87, 19, 'a', 0.6, 1.4, both=True); s.arrow(99, 27, 107, 27, 'a', 0.6, 1.4, both=True)
    s.text(84, 15, 'top', 4, 'a', 'Mono', 'r'); s.text(103, 40, 'right', 4, 'a', 'Mono', 'c')
    s.lines(18, 30, [44, 36, 40], 'm', 6)
