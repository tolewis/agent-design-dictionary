from sk import *
from terms1 import section, T

# ============ 3. INPUTS & CONTROLS ============
section('Inputs & Controls', 'Things people click, type into, toggle, and choose with.')

@T('Primary button', 'solid / filled', 'The single most important action on a screen, in brand color.')
def _(s):
    s.page(); s.lines(30, 16, [60, 44], 'm', 6)
    s.btn(30, 36, 60, 14, 'Save changes', size=6.4)
    s.cursor(80, 45, 0.9)

@T('Secondary button', 'outline', 'Lower-emphasis action beside a primary, often outlined or tinted.')
def _(s):
    s.page()
    s.btn(18, 32, 38, 13, 'Cancel', 'outline', size=6); s.btn(62, 32, 40, 13, 'Continue', size=6)
    s.text(37, 56, 'secondary', 4.6, 'd', anchor='c'); s.text(82, 56, 'primary', 4.6, 'd', anchor='c')

@T('Ghost button', 'text / link button', 'Borderless, background-free button for tertiary actions.')
def _(s):
    s.page()
    s.rect(18, 22, 40, 13, None, 'am', r=4, dash=1); s.text(38, 30.4, 'Learn more', 6, 'a', 'Inter-SemiBold', 'c')
    s.rect(62, 22, 40, 13, 'al', None, r=4); s.text(82, 30.4, 'Learn more', 6, 'a', 'Inter-SemiBold', 'c')
    s.text(38, 45, 'rest', 4.6, 'd', anchor='c'); s.text(82, 45, 'hover', 4.6, 'd', anchor='c'); s.cursor(92, 30, 0.8)

@T('Switch', 'toggle', 'On/off control that applies immediately, like a light switch.')
def _(s):
    s.page()
    for i, on in enumerate((True, False)):
        y = 20 + i * 22
        s.bar(16, y + 2.5, 40, 'k', 3); s.bar(16, y + 8, 28, 'm', 2.4)
        s.rect(80, y, 22, 12, 'a' if on else 'm', None, r=6); s.circ(96 if on else 86, y + 6, 4.6, 'w', None)

@T('Checkbox', None, 'Square box for selecting zero, one, or many independent options.')
def _(s):
    s.page()
    for i, on in enumerate((True, False, True)):
        y = 16 + i * 16
        if on: s.rect(22, y, 9, 9, 'a', None, r=2); s.check(26.5, y + 4.6, 2.6)
        else: s.rect(22, y, 9, 9, 'w', 'd', r=2, lw=1)
        s.bar(37, y + 3.2, [42, 30, 50][i], 'k', 2.8)

@T('Radio group', 'radio buttons', 'Round options where exactly one choice can be selected.')
def _(s):
    s.page()
    for i in range(3):
        y = 20 + i * 15; on = i == 1
        s.circ(26, y, 4.6, 'w', 'a' if on else 'd', 1.1)
        if on: s.circ(26, y, 2.3, 'a', None)
        s.bar(35, y - 1.4, [40, 52, 34][i], 'k', 2.8)

@T('Select', 'dropdown', 'Closed field that opens a list to pick one value.')
def _(s):
    s.page(); s.bar(20, 8, 18, 'k', 2.4)
    s.field(20, 13, 80, 10, 'a', lw=1); s.text(25, 19.6, 'Medium', 5.6, 'x'); s.chev(93, 18, 'down', 2, 'k')
    s.shadow(20, 26, 80, 34, 2, 2); s.rect(20, 26, 80, 34, 'w', 'm', r=2)
    for i, l in enumerate(['Small', 'Medium', 'Large', 'X-Large']):
        y = 29 + i * 7.5
        if i == 1: s.rect(22, y, 76, 7, 'al', None, r=1.4); s.check(92, y + 3.6, 1.8, 'a', 0.9)
        s.text(26, y + 5, l, 5, 'a' if i == 1 else 'k')

@T('Combobox', 'autocomplete', 'Text input plus filtered suggestions list; type to narrow choices.')
def _(s):
    s.page()
    s.field(20, 10, 80, 10, 'a', lw=1); s.text(25, 16.6, 'Ca', 5.8, 'x'); s.line(31.5, 12.5, 31.5, 17.5, 'a', 0.6)
    s.chev(93, 15, 'down', 2, 'k')
    s.shadow(20, 23, 80, 32, 2, 2); s.rect(20, 23, 80, 32, 'w', 'm', r=2)
    for i, (b, r) in enumerate([('Ca', 'nada'), ('Ca', 'mbodia'), ('Ca', 'meroon'), ('Ca', 'pe Verde')]):
        y = 26 + i * 7.2
        if i == 0: s.rect(22, y, 76, 6.8, 'al', None, r=1.4)
        s.text(26, y + 4.9, b, 5, 'x', 'Inter-Bold'); s.text(32.4, y + 4.9, r, 5, 'k')

@T('Slider', 'range', 'Drag a thumb along a track to choose a value or range.')
def _(s):
    s.page()
    s.rect(16, 25, 88, 3, 'm', None, r=1.5); s.rect(16, 25, 52, 3, 'a', None, r=1.5)
    s.circ(68, 26.5, 4.4, 'w', 'a', 1.3)
    s.rect(61, 13, 14, 7, 'x', None, r=1.5); s.text(68, 17.9, '60', 4.8, 'w', 'Inter-SemiBold', 'c')
    s.rect(16, 50, 88, 3, 'm', None, r=1.5); s.rect(36, 50, 40, 3, 'a', None, r=1.5)
    s.circ(36, 51.5, 4.4, 'w', 'a', 1.3); s.circ(76, 51.5, 4.4, 'w', 'a', 1.3)
    s.text(16, 62, '$20', 4.6, 'd'); s.text(104, 62, '$80', 4.6, 'd', anchor='r')

@T('Date picker', 'calendar', 'Field that opens a calendar grid for choosing a date.')
def _(s):
    s.page(); s.field(14, 7, 50, 9, 'a', lw=1); s.text(18, 13, 'Mar 14, 2026', 5, 'x')
    s.rect(56, 9, 5, 4.6, None, 'k', r=0.8, lw=0.6)
    s.shadow(14, 19, 62, 52, 2, 2); s.rect(14, 19, 62, 52, 'w', 'm', r=2)
    s.text(45, 26, 'March', 5, 'x', 'Inter-SemiBold', 'c'); s.chev(19, 24.5, 'left', 1.4, 'k'); s.chev(71, 24.5, 'right', 1.4, 'k')
    for r in range(5):
        for c in range(7):
            x, y = 19.5 + c * 8.2, 31 + r * 7.6; n = r * 7 + c
            if n == 16: s.circ(x + 1.2, y + 2, 3.4, 'a', None); s.circ(x + 1.2, y + 2, 0.9, 'w', None)
            else: s.circ(x + 1.2, y + 2, 0.9, 'd' if n < 30 else 'm', None)
    s.rect(84, 19, 26, 9, 'l', None, r=2); s.rect(84, 31, 26, 9, 'l', None, r=2)

@T('Text field', 'input', 'Single-line box for typing text, with a label above.')
def _(s):
    s.page(); s.text(20, 22, 'Email', 5.4, 'k', 'Inter-SemiBold')
    s.field(20, 25, 80, 12, 'd', lw=0.9); s.text(25, 33, 'tim@example.com', 5.8, 'x')
    s.text(20, 47, 'Password', 5.4, 'k', 'Inter-SemiBold'); s.field(20, 50, 80, 12, 'd', lw=0.9)
    for i in range(8): s.circ(26 + i * 4, 56, 1.1, 'x', None)

@T('Input adornment', 'prefix / suffix', 'Icons or text inside an input: leading search, trailing clear.')
def _(s):
    s.page()
    s.field(16, 14, 88, 12, 'd'); s.search(23, 20, 2.3, 'a', 1); s.text(29, 22, 'Search', 5.6, 'x')
    s.circ(97, 20, 3, 'm', None); s.xm(97, 20, 1.2, 'w', 0.8)
    s.field(16, 38, 88, 12, 'd'); s.rect(16, 38, 12, 12, 'l', 'd', r=1.8); s.text(22, 46, '$', 6, 'a', 'Inter-SemiBold', 'c')
    s.text(32, 46, '49.00', 5.8, 'x'); s.text(99, 46, 'USD', 5, 'd', 'Inter-SemiBold', 'r')

@T('Chips', 'tag input', 'Compact pills for entered values, filters, or choices; removable.')
def _(s):
    s.page(); s.field(12, 18, 96, 14, 'a', lw=1)
    x = 15
    for l in ('Design', 'React', 'UX'):
        w = s.tw(l, 5, 'Inter-SemiBold') + 11
        s.rect(x, 21, w, 8, 'al', None, r=4); s.text(x + 3.5, 26.6, l, 5, 'a', 'Inter-SemiBold'); s.xm(x + w - 3.8, 25, 1, 'a', 0.7)
        x += w + 2.5
    s.line(x + 1, 22, x + 1, 28, 'x', 0.6)
    s.text(12, 46, 'Filters', 4.8, 'd', 'Inter-SemiBold')
    x = 12
    for i, l in enumerate(('All', 'Open', 'Closed', 'Mine')):
        w = s.tw(l, 5) + 8
        s.rect(x, 50, w, 8, 'a' if i == 1 else 'w', None if i == 1 else 'm', r=4)
        s.text(x + w / 2, 55.6, l, 5, 'w' if i == 1 else 'k', 'Inter-Medium', 'c'); x += w + 3

@T('OTP input', 'PIN / code input', 'Row of single-digit boxes for one-time verification codes.')
def _(s):
    s.page(); s.bar(34, 14, 52, 'k', 3)
    for i, d in enumerate('4829  '):
        x = 15 + i * 15.5
        act = i == 4
        s.rect(x, 26, 12, 15, 'w', 'a' if act else 'd', r=2, lw=1.4 if act else 0.8)
        if d.strip(): s.text(x + 6, 36.4, d, 8, 'x', 'Inter-SemiBold', 'c')
        if act: s.line(x + 6, 30, x + 6, 37, 'a', 0.7)
    s.text(60, 54, 'Resend code', 5, 'a', 'Inter-SemiBold', 'c')

@T('Textarea', 'multi-line input', 'Resizable multi-line text box for longer messages or notes.')
def _(s):
    s.page(); s.text(14, 12, 'Message', 5.4, 'k', 'Inter-SemiBold')
    s.field(14, 15, 92, 46, 'd'); s.lines(19, 21, [78, 70, 80, 40], 'd', 6, 2.4)
    for i in range(3): s.line(98 + i * 2.2, 59.5, 104.5, 53 + i * 2.2, 'd', 0.6)
    s.text(106, 68, '120 / 500', 4.4, 'd', anchor='r')

@T('Floating action button', 'FAB', 'Prominent round button floating over content for the main action.')
def _(s):
    s.phone(36, 2, 48, 74)
    for i in range(5): s.avatar(43, 11 + i * 11, 3, 'm'); s.bar(49, 9.5 + i * 11, 22, 'm', 2.4)
    s.shadow(67, 56, 12, 12, 4, 2); s.rect(67, 56, 12, 12, 'a', None, r=4); s.plus(73, 62, 2.8)

# ============ 4. CONTAINERS & OVERLAYS ============
section('Containers & Overlays', 'Surfaces that group content or float above the page.')

@T('Card', None, 'Bounded surface grouping related content and actions about one subject.')
def _(s):
    s.shadow(32, 3, 56, 72, 4, 1); s.rect(32, 3, 56, 72, 'w', 'm', r=4)
    s.clip(32, 3, 56, 72, 4); s.img(32, 3, 56, 28, 'al', None, r=0); s.unclip()
    s.bar(37, 36, 34, 'x', 3.4); s.lines(37, 44, [44, 38], step=5); s.btn(37, 61, 20, 8, 'View', size=4.6)
    s.text(83, 66.4, '$24', 5.4, 'x', 'Inter-Bold', 'r')

@T('Modal', 'dialog', 'Window over a dimmed page that demands attention before continuing.')
def _(s):
    s.page(); s.lines(10, 10, [60, 90, 70, 96, 50, 80, 60], 'm', 9)
    s.rect(4, 4, 112, 70, 'x', None, r=3, alpha=0.4)
    s.shadow(27, 16, 66, 46, 3, 2); s.rect(27, 16, 66, 46, 'w', None, r=3)
    s.bar(33, 22, 32, 'x', 3.4); s.xm(87, 23.2, 1.6, 'k'); s.lines(33, 31, [54, 46], step=5.5)
    s.btn(54, 50, 16, 7, kind='outline'); s.btn(72, 50, 16, 7)

@T('Drawer', 'sheet / side panel', 'Panel that slides in from a screen edge over content.')
def _(s):
    s.page(); s.lines(10, 10, [60, 70, 50, 66, 40, 60], 'm', 10)
    s.rect(4, 4, 112, 70, 'x', None, r=3, alpha=0.35)
    s.shadow(70, 4, 46, 70, 0, 2); s.rect(70, 4, 46, 70, 'w', None, r=0)
    s.bar(76, 10, 22, 'x', 3.4); s.xm(109, 11.5, 1.6, 'k')
    for i in range(3): s.text(76, 23 + i * 13, ['Name', 'Role', 'Team'][i], 4.4, 'k', 'Inter-SemiBold'); s.field(76, 25 + i * 13, 34, 6.5)
    s.btn(90, 64, 20, 6.5); s.arrow(66, 39, 58, 39, 'w', 0.9, 2)

@T('Bottom sheet', None, 'Mobile panel rising from the bottom edge, often with a grab handle.')
def _(s):
    s.phone(38, 2, 44, 74); s.lines(42, 9, [34, 28, 34, 22], 'm', 7)
    s.rect(38.5, 2.5, 43, 73, 'x', None, r=5, alpha=0.3)
    s.clip(38, 2, 44, 74, 5); s.rect(38, 36, 44, 40, 'w', None, r=5); s.unclip()
    s.rect(55, 39, 10, 1.6, 'm', None, r=0.8)
    for i in range(4):
        y = 46 + i * 7; s.rect(43, y, 4, 4, None, 'k', r=0.8, lw=0.6); s.bar(50, y + 0.8, 20 - i * 2, 'k', 2.4)

@T('Popover', None, 'Small anchored panel with interactive content, opened by a click.')
def _(s):
    s.page(); s.btn(14, 12, 30, 9, 'Filter', 'outline', size=5)
    s.shadow(14, 26, 62, 44, 3, 2)
    s.pline([(24, 26.4), (28, 22), (32, 26.4)], c='m', fill='w', close=False, lw=0.6)
    s.rect(14, 26, 62, 44, 'w', 'm', r=3); s.rect(24.6, 25.4, 6.8, 2, 'w', None, r=0)
    s.text(19, 33.5, 'Status', 4.6, 'k', 'Inter-SemiBold'); s.field(19, 36, 52, 7)
    s.text(19, 51, 'Owner', 4.6, 'k', 'Inter-SemiBold'); s.field(19, 53.5, 52, 7)
    s.btn(57, 63, 14, 5, kind='primary')

@T('Tooltip', None, 'Tiny hover label that explains an icon or control.')
def _(s):
    s.page(); s.rect(51, 38, 18, 15, 'al', None, r=3)
    for i in range(2): s.rect(55.5 + i * 2.2, 42 - i * 2.2 + 2, 7, 7, 'w' if i else 'al', 'a', r=1.2, lw=0.8)
    s.rect(44, 19, 32, 12, 'x', None, r=2.5); s.pline([(57, 31), (60, 34.4), (63, 31)], c=None, fill='x', close=True)
    s.text(60, 27, 'Copy link', 5.4, 'w', 'Inter-Medium', 'c'); s.cursor(64, 47, 0.85)

@T('Dropdown menu', None, 'List of actions that opens from a button, like an Options menu.')
def _(s):
    s.page(); s.field(14, 8, 34, 9); s.text(19, 14, 'Options', 5, 'k', 'Inter-SemiBold'); s.chev(42, 12.5, 'down', 1.6, 'k')
    s.shadow(14, 20, 50, 50, 2, 2); s.rect(14, 20, 50, 50, 'w', 'm', r=2)
    items = [('Edit', 'k'), ('Duplicate', 'k'), ('Share', 'k'), (None, None), ('Delete', 'r')]
    for i, (l, c) in enumerate(items):
        y = 23 + i * 9
        if l is None: s.line(16, y + 3, 62, y + 3, 'm', 0.6); continue
        if i == 1: s.rect(16, y, 46, 8, 'al', None, r=1.4)
        s.rect(19, y + 2.4, 3.4, 3.4, None, c if i != 1 else 'a', r=0.7, lw=0.6)
        s.text(26, y + 5.6, l, 5, 'a' if i == 1 else c)

@T('Context menu', 'right-click menu', 'Actions menu that appears at the pointer on right-click.')
def _(s):
    s.page(fill='l')
    for i in range(3):
        for j in range(2): s.rect(10 + i * 22, 10 + j * 30, 18, 24, 'w', 'a' if (i, j) == (1, 0) else 'm', r=2, lw=1 if (i, j) == (1, 0) else 0.6)
    s.cursor(40, 26, 0.85)
    s.shadow(45, 28, 48, 42, 2, 2); s.rect(45, 28, 48, 42, 'w', 'm', r=2)
    for i, (l, k) in enumerate([('Open', '↵'), ('Rename', 'F2'), ('Move to…', ''), ('Delete', '⌫')]):
        y = 31 + i * 9.6
        if i == 0: s.rect(47, y, 44, 8.6, 'al', None, r=1.4)
        s.text(51, y + 5.9, l, 5, 'r' if l == 'Delete' else ('a' if i == 0 else 'k')); s.text(88, y + 5.9, k, 4.6, 'd', anchor='r')

@T('Accordion', None, 'Stacked headers that expand to reveal content, one section at a time.')
def _(s):
    s.page()
    s.rect(12, 8, 96, 10, 'w', 'm', r=2); s.bar(17, 11.8, 40, 'k', 2.6); s.chev(101, 13, 'down', 1.8, 'k')
    s.rect(12, 21, 96, 32, 'w', 'a', r=2, lw=1); s.bar(17, 24.8, 46, 'a', 2.6); s.chev(101, 26, 'up', 1.8, 'a')
    s.line(12, 32, 108, 32, 'm', 0.6); s.lines(17, 37, [80, 70, 76], 'm', 5)
    s.rect(12, 56, 96, 10, 'w', 'm', r=2); s.bar(17, 59.8, 36, 'k', 2.6); s.chev(101, 61, 'down', 1.8, 'k')

@T('Collapsible', 'disclosure', 'Single show/hide toggle that expands or collapses one region.')
def _(s):
    s.page(); s.lines(14, 12, [90, 84], 'm', 6)
    s.chev(17, 30, 'right', 2, 'a', 1.1); s.text(22, 32, 'Show advanced settings', 5.6, 'a', 'Inter-SemiBold')
    s.rect(14, 38, 92, 28, None, 'am', r=2, dash=1.4); s.lines(20, 44, [60, 70, 50], 'l', 6.5, 3)
    s.text(102, 63, 'hidden', 4.6, 'am', anchor='r')

@T('Toast', 'snackbar', 'Brief non-blocking message that pops up, then auto-dismisses.')
def _(s):
    s.page(); s.lines(12, 10, [90, 70, 96, 60, 84], 'l', 8, 4)
    s.shadow(24, 52, 72, 14, 3, 2); s.rect(24, 52, 72, 14, 'x', None, r=3)
    s.circ(32, 59, 3, 'g', None); s.check(32, 59.2, 1.5, 'w', 0.8)
    s.text(38, 61, 'Changes saved', 5.2, 'w', 'Inter-Medium'); s.text(91, 61, 'Undo', 5.2, '#A5A8FB', 'Inter-SemiBold', 'r')

@T('Banner', 'announcement bar', 'Full-width strip at the top with a site-wide message.')
def _(s):
    s.page(); s.rect(4, 4, 112, 12, 'a', None, r=0)
    s.circ(13, 10, 2.6, None, 'w', 0.8); s.text(13, 11.6, 'i', 4, 'w', 'Inter-Bold', 'c')
    s.text(19, 11.8, 'New: dark mode is here.', 5.2, 'w', 'Inter-Medium'); s.text(21 + s.tw('New: dark mode is here.', 5.2), 11.8, 'Try it →', 5.2, 'w', 'Inter-Bold')
    s.xm(109, 10, 1.6, 'w')
    s.line(4, 26, 116, 26, 'm', 0.6); s.circ(11, 21, 2.2, 'k', None)
    s.rect(12, 32, 96, 18, 'l', None); s.lines(12, 56, [90, 70, 80], step=6)

@T('Alert', 'callout', 'Inline colored box flagging info, warning, or error in context.')
def _(s):
    s.page(); s.lines(12, 10, [80, 66], 'm', 6)
    s.rect(12, 22, 96, 24, 'yl', None, r=2); s.line(12.6, 22.6, 12.6, 45.4, 'y', 1.8)
    s.pline([(22, 26.5), (26.5, 34.5), (17.5, 34.5)], c='y', fill=None, close=True, lw=1)
    s.text(22, 33.4, '!', 4.2, 'y', 'Inter-Bold', 'c')
    s.text(31, 30, 'Heads up', 5.6, 'x', 'Inter-SemiBold'); s.lines(31, 35, [66, 50], 'd', 4.8, 2.2)
    s.lines(12, 54, [90, 74, 84], 'm', 6)

@T('Alert dialog', 'confirm dialog', 'Modal asking to confirm a risky or destructive action.')
def _(s):
    s.page(); s.lines(10, 10, [80, 60, 90, 70, 50, 80], 'm', 10)
    s.rect(4, 4, 112, 70, 'x', None, r=3, alpha=0.4)
    s.shadow(26, 14, 68, 50, 3, 2); s.rect(26, 14, 68, 50, 'w', None, r=3)
    s.circ(35, 24, 5, 'rl', None); s.text(35, 26.3, '!', 6.2, 'r', 'Inter-Bold', 'c')
    s.text(44, 24, 'Delete project?', 5.6, 'x', 'Inter-SemiBold'); s.lines(44, 29, [42, 34], 'd', 4.8, 2.2)
    s.btn(48, 51, 20, 8, 'Cancel', 'outline', 4.4); s.btn(70, 51, 20, 8, 'Delete', 'danger', 4.4)

@T('Scrim', 'backdrop / overlay', 'Translucent dark layer behind an overlay that dims the page.')
def _(s):
    s.page(); s.rect(12, 10, 96, 16, 'l', None); s.lines(12, 32, [90, 70, 84, 60, 80, 50], step=6)
    s.clip(4, 4, 112, 70); s.rect(60, 4, 56, 70, 'x', None, r=0, alpha=0.45); s.unclip()
    s.line(60, 4, 60, 74, 'a', 0.6, dash=1.2)
    s.text(32, 72, 'page', 4.8, 'd', 'Inter-SemiBold', 'c'); s.text(88, 72, 'scrim 40%', 4.8, 'w', 'Inter-SemiBold', 'c')

@T('Hover card', 'preview card', 'Rich preview card shown when hovering a link or name.')
def _(s):
    s.page(); s.bar(12, 10, 24, 'm', 3); s.text(39, 12.6, '@tolewis', 5.8, 'a', 'Inter-SemiBold'); s.bar(66, 10, 40, 'm', 3)
    s.cursor(52, 12, 0.75)
    s.shadow(30, 20, 62, 46, 3, 2); s.rect(30, 20, 62, 46, 'w', 'm', r=3)
    s.avatar(41, 32, 6.5); s.bar(51, 28, 26, 'x', 3.2); s.bar(51, 34, 18, 'd', 2.4)
    s.lines(36, 45, [50, 42], step=5); s.btn(36, 56, 22, 6.5, 'Follow', size=4.2)

# ============ 5. DATA DISPLAY ============
section('Data Display', 'Ways to present records, status, people, and numbers.')

@T('Table', None, 'Rows and columns of structured data with a header row.')
def _(s):
    s.page(); s.rect(4, 4, 112, 11, 'l', None, r=0); s.line(4, 15, 116, 15, 'm')
    for j, x in enumerate((10, 42, 70, 94)): s.bar(x, 8.4, 14, 'k', 2.4)
    for i in range(5):
        y = 15 + (i + 1) * 11.5; s.line(4, y, 116, y, 'l', 0.7)
        for j, (x, w) in enumerate(((10, 24), (42, 18), (70, 16), (94, 14))):
            s.bar(x, y - 7, w - (i * 3) % 7, 'd' if j else 'k', 2.4)

@T('Data grid', None, 'Interactive table with sorting, filtering, selection, and resizable columns.')
def _(s):
    s.page(); s.field(9, 7, 40, 7); s.search(13.5, 10.5, 1.6, 'k', 0.7); s.btn(92, 7, 19, 7, 'Filter', 'outline', 4)
    s.rect(4, 17, 112, 9, 'l', None, r=0)
    s.rect(9, 19.5, 4, 4, 'w', 'd', r=0.8, lw=0.6)
    for x, a in ((20, True), (54, False), (84, False)):
        s.bar(x, 20.4, 14, 'k', 2.2)
        if a: s.pline([(x + 16, 22.8), (x + 17.5, 20.8), (x + 19, 22.8)], c='a', lw=0.7)
    s.line(50, 18, 50, 25, 'a', 0.9)
    for i in range(4):
        y = 26 + i * 11.6; sel = i == 1
        if sel: s.rect(4, y, 112, 11.6, 'al', None, r=0)
        s.line(4, y + 11.6, 116, y + 11.6, 'l', 0.6)
        if sel: s.rect(9, y + 3.8, 4, 4, 'a', None, r=0.8); s.check(11, y + 5.9, 1.2, 'w', 0.6)
        else: s.rect(9, y + 3.8, 4, 4, 'w', 'd', r=0.8, lw=0.6)
        s.bar(20, y + 4.6, 22, 'k', 2.2); s.bar(54, y + 4.6, 16, 'd', 2.2)
        s.rect(84, y + 3.4, 15, 5, 'gl' if i % 2 == 0 else 'yl', None, r=2.5)

@T('List', 'list item', 'Vertical stack of rows, each with lead, text, and trailing parts.')
def _(s):
    s.page()
    for i in range(4):
        y = 6 + i * 17
        s.avatar(15, y + 8, 5, ['am', 'gl', 'pl', 'yl'][i]); s.bar(24, y + 4.6, 36, 'x', 2.8); s.bar(24, y + 10, 52, 'd', 2.4)
        s.chev(106, y + 8.5, 'right', 1.8, 'd')
        if i < 3: s.line(24, y + 17, 116, y + 17, 'l', 0.7)

@T('Avatar', 'avatar group', 'Round image or initials representing a person; may stack in groups.')
def _(s):
    s.page()
    s.avatar(26, 26, 11, 'am'); s.circ(34, 34, 3, 'g', 'w', 1.2)
    s.circ(56, 26, 9, 'al', None); s.text(56, 28.8, 'TL', 8, 'a', 'Inter-Bold', 'c')
    for i, col in enumerate(('am', 'pl', 'gl', 'yl')):
        s.avatar(26 + i * 9, 56, 6, col)
    s.circ(62, 56, 6, 'l', 'w', 0.6); s.text(62, 58, '+3', 5, 'k', 'Inter-SemiBold', 'c')
    for x, r in ((82, 3), (91, 4.5), (104, 6)): s.avatar(x, 26, r, 'am')

@T('Badge', 'count', 'Small dot or count on an icon or item signaling new items.')
def _(s):
    s.page()
    s.rect(18, 26, 16, 16, 'l', None, r=4)
    s.pline([(21.5, 37.5), (23, 35.5), (23, 31), (26, 28.5), (29, 31), (29, 35.5), (30.5, 37.5)], c='k', lw=0.9, close=True)
    s.circ(33, 27, 5, 'r', 'w', 1); s.text(33, 28.9, '3', 5.4, 'w', 'Inter-Bold', 'c')
    s.text(52, 37, 'Inbox', 6, 'k', 'Inter-Medium'); s.rect(70, 31.5, 12, 7.5, 'a', None, r=3.75); s.text(76, 36.9, '12', 4.8, 'w', 'Inter-Bold', 'c')
    s.rect(52, 50, 18, 8, 'gl', None, r=4); s.text(61, 55.6, 'New', 4.8, 'g', 'Inter-Bold', 'c')
    s.rect(74, 50, 22, 8, 'rl', None, r=4); s.text(85, 55.6, 'Beta', 4.8, 'r', 'Inter-Bold', 'c')

@T('Tag', 'label / pill', 'Short colored label that categorizes an item; often clickable.')
def _(s):
    s.page()
    tags = [('Design', 'al', 'a'), ('Bug', 'rl', 'r'), ('Done', 'gl', 'g'), ('v2.1', 'l', 'k'), ('Blocked', 'yl', 'y'), ('Docs', 'pl', 'p')]
    x, y = 14, 22
    for l, b, f in tags:
        w = s.tw(l, 5.4, 'Inter-SemiBold') + 10.5
        if x + w > 108: x, y = 14, y + 16
        s.rect(x, y, w, 10, b, None, r=2.4); s.circ(x + 4.4, y + 5, 1.3, f, None)
        s.text(x + 7.4, y + 6.9, l, 5.4, f, 'Inter-SemiBold'); x += w + 4

@T('Progress bar', 'linear progress', 'Horizontal bar showing how much of a task is complete.')
def _(s):
    s.page()
    s.text(16, 22, 'Uploading…', 5.4, 'k', 'Inter-SemiBold'); s.text(104, 22, '64%', 5.4, 'a', 'Inter-Bold', 'r')
    s.rect(16, 26, 88, 5, 'l', None, r=2.5); s.rect(16, 26, 56, 5, 'a', None, r=2.5)
    s.text(16, 46, 'Indeterminate', 5, 'd'); s.rect(16, 50, 88, 3, 'l', None, r=1.5); s.rect(44, 50, 30, 3, 'am', None, r=1.5)

@T('Skeleton', 'shimmer placeholder', 'Grey placeholder shapes mimicking layout while content loads.')
def _(s):
    s.page()
    s.circ(20, 18, 7, 'm', None); s.bar(31, 13, 40, 'm', 4); s.bar(31, 21, 26, 'l', 3.4)
    s.rect(12, 30, 96, 24, 'l', None, r=2.5); s.bar(12, 59, 90, 'm', 3.4); s.bar(12, 66, 60, 'l', 3.4)
    s.clip(12, 30, 96, 24, 2.5); s.pline([(60, 30), (72, 30), (62, 54), (50, 54)], c=None, fill='w', close=True, alpha=0.6); s.unclip()

@T('Spinner', 'loading indicator', 'Rotating ring showing work in progress of unknown length.')
def _(s):
    s.page(); s.circ(60, 33, 12, None, 'l', 3); s.arc(60, 33, 12, 90, -110, 'a', 3)
    s.text(60, 59, 'Loading…', 5.4, 'd', 'Inter-Medium', 'c')
    for i in range(3): s.circ(88 + i * 5, 33, 1.5, ['a', 'am', 'al'][i], None)

@T('Empty state', None, 'What a screen shows when there is no data yet, with next step.')
def _(s):
    s.page()
    s.rect(50, 12, 20, 16, 'al', None, r=3); s.pline([(50, 19), (56, 19), (58, 22), (62, 22), (64, 19), (70, 19)], c='a', lw=0.9)
    s.bar(38, 36, 44, 'x', 3.6); s.bar(32, 44, 56, 'd', 2.6); s.bar(42, 49.5, 36, 'd', 2.6)
    s.btn(44, 58, 32, 9, '+ New project', size=4.6)

@T('Stat card', 'KPI card', 'Card highlighting one key metric, its trend, and comparison.')
def _(s):
    s.shadow(20, 10, 80, 58, 3, 1); s.rect(20, 10, 80, 58, 'w', 'm', r=3)
    s.text(27, 21, 'Revenue', 5.4, 'd', 'Inter-Medium')
    s.text(27, 36, '$48.2k', 12, 'x', 'Inter-Bold')
    s.rect(72, 29, 21, 8, 'gl', None, r=4); s.text(82.5, 34.8, '↑ 12%', 4.8, 'g', 'Inter-Bold', 'c')
    s.pline([(27, 60), (36, 54), (44, 57), (54, 48), (64, 51), (74, 44), (84, 46), (93, 40)], c='a', lw=1.1)

@T('Timeline', 'activity feed', 'Events in chronological order along a connecting line.')
def _(s):
    s.page(); s.line(20, 10, 20, 68, 'm', 1)
    for i in range(4):
        y = 14 + i * 16
        s.circ(20, y, 3.6, 'a' if i == 0 else 'w', None if i == 0 else 'd', 1)
        s.bar(29, y - 3.2, 40 - (i * 6) % 14, 'x', 2.8); s.bar(29, y + 2, 56, 'm', 2.4)
        s.text(108, y - 0.8, ['now', '2h', '1d', '3d'][i], 4.6, 'd', anchor='r')

@T('Tree view', None, 'Expandable nested hierarchy, like folders in a file explorer.')
def _(s):
    s.page()
    rows = [(0, 'down', 'src'), (1, 'down', 'components'), (2, None, 'Button.tsx'), (2, None, 'Card.tsx'), (1, 'right', 'hooks'), (0, 'right', 'public')]
    for i, (lv, ch, l) in enumerate(rows):
        y = 10 + i * 10.6; x = 12 + lv * 11
        if i == 2: s.rect(6, y - 2, 108, 9, 'al', None, r=1.5)
        if lv: s.line(x - 6, y + 2.6, x - 2.5, y + 2.6, 'm', 0.6)
        if ch: s.chev(x, y + 2.6, ch, 1.5, 'k')
        if ch: s.rect(x + 4, y + 0.4, 6, 4.4, 'am', None, r=0.8)
        else: s.rect(x + 4.6, y, 4, 5.2, 'w', 'd', r=0.6, lw=0.6)
        s.text(x + 13, y + 4.4, l, 5.2, 'a' if i == 2 else 'k')
    s.line(12, 15.5, 12, 62, 'm', 0.6); s.line(23, 26, 23, 50, 'm', 0.6)

@T('Kanban board', None, 'Columns of cards representing stages; cards move between them.')
def _(s):
    s.page(fill='l')
    for ci, (n, title) in enumerate(((3, 'To do'), (2, 'Doing'), (1, 'Done'))):
        x = 8 + ci * 36.5
        s.text(x + 1, 11, title, 5, 'k', 'Inter-SemiBold')
        for k in range(n):
            s.rect(x, 14 + k * 16, 32, 13, 'w', 'm', r=2, lw=0.5); s.bar(x + 3, 17 + k * 16, 20, 'k', 2.2); s.rect(x + 3, 22 + k * 16, 8, 2.6, 'al', None, r=1.3)
    s.shadow(78, 34, 32, 13, 2, 2); s.rect(78, 34, 32, 13, 'w', 'a', r=2, lw=1)
    s.bar(81, 37, 20, 'k', 2.2); s.rect(81, 42, 8, 2.6, 'gl', None, r=1.3); s.cursor(100, 42, 0.7)
    s.rect(81, 30, 32, 13, None, 'am', r=2, dash=1)

@T('Carousel', 'slider', 'Horizontally scrolling set of slides with arrows and dot indicators.')
def _(s):
    s.page(); s.clip(4, 4, 112, 70)
    s.img(-16, 12, 26, 40, 'l', 'm'); s.img(110, 12, 26, 40, 'l', 'm'); s.unclip()
    s.img(16, 8, 88, 50, 'al', None)
    for x, d in ((22, 'left'), (98, 'right')):
        s.circ(x, 33, 5, 'w', 'm'); s.chev(x, 33, d, 1.8, 'k')
    for i in range(5): s.circ(50 + i * 5, 66, 1.5, 'a' if i == 1 else 'm', None)

@T('Description list', 'key–value pairs', 'Label-and-value rows for details like specs or settings.')
def _(s):
    s.page()
    for i, (k, v) in enumerate([('Plan', 'Pro'), ('Status', 'Active'), ('Renews', 'Jan 4, 2027'), ('Seats', '12 of 20')]):
        y = 10 + i * 15
        s.text(14, y + 6, k, 5.6, 'd', 'Inter-Medium'); s.text(50, y + 6, v, 5.6, 'x', 'Inter-SemiBold')
        if i < 3: s.line(14, y + 11.5, 106, y + 11.5, 'l', 0.7)
