import math
from mkit import *
from mo1 import prect, ell, diamond
from mo2 import blur_text, mini_page

def touch(s, x, y, r=3.4, c='p', ring=True):
    s.circ(x, y, r, c, None, alpha=0.35); s.circ(x, y, r * 0.45, c, None)

def spinner(s, cx, cy, r, lw=1.2, c='a'):
    s.circ(cx, cy, r, None, 'al', lw)
    s.arc(cx, cy, r, 20, 100, c, lw)

# ================= 7. LOADING & PROGRESS =================
section('Loading & Progress', 'Motion that fills waiting time and shows that work is happening.')

@T('Skeleton shimmer', 'shimmer', 'Grey placeholder shapes with a light sheen sweeping across.', 'shimmer: translateX(-100% → 100%)')
def _(s):
    s.rect(10, 8, 100, 58, 'w', 'm', r=2.5, lw=0.4)
    s.circ(22, 22, 7, 'm', None); s.bar(33, 17, 40, 'm', 4); s.bar(33, 24, 28, 'm', 3)
    for i, w in enumerate((88, 80, 84, 60)): s.bar(15, 36 + i * 7, w, 'm', 3.4)
    s.clip(10, 8, 100, 58, 2.5)
    for k in range(12):
        x = 52 + k * 1.5; al = 0.7 * (1 - abs(k - 5.5) / 6)
        s.pline([(x, 8), (x + 1.6, 8), (x - 14.4, 66), (x - 16, 66)], c=None, fill='w', close=True, alpha=al)
    s.unclip()
    s.arrow(62, 70, 84, 70, 'a', 0.5, 1.2); mono(s, 40, 72, 'sheen sweeps', 'd', 3.4)
@T('Pulse placeholder', 'skeleton pulse', 'Placeholder blocks gently fade in and out while loading.', 'animate-pulse')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        al = [1, 0.45, 1][i]
        s.rect(fx + 4, fy + 6, fw - 8, 14, 'm', None, r=1.5, alpha=al); s.bar(fx + 4, fy + 24, fw - 12, 'm', 2.6); s.bar(fx + 4, fy + 30, fw - 18, 'm', 2.6)
    frames(s, 3, d, labels=['1', '0.5', '1'])
@T('Spinner', 'loader', 'Rotating ring for short, unknown waits; avoid for long loads.', 'animate-spin')
def _(s):
    s.circ(40, 36, 16, None, 'l', 2.4)
    for i in range(8): s.arc(40, 36, 16, 150 + i * 14, 15, mix('#4F46E5', '#F1F3F6', i / 8), 2.4)
    s.arc(40, 36, 16, 60, 92, 'a', 2.4)
    s.arc(86, 36, 4, 0, 300, 'a', 0.6); s.pline([(89.6, 32.6), (90.2, 35.4), (87.4, 35)], c='a', lw=0.6)
    mono(s, 86, 50, '1 turn / 0.8s', 'a', 3.6); mono(s, 86, 56, 'linear', 'd', 3.4)
@T('Progress bar', 'determinate', 'Fills to show how much of a known task is done.', '<progress value={64} max={100}>')
def _(s):
    s.rect(10, 26, 100, 8, 'l', None, r=4); s.rect(10, 26, 64, 8, 'a', None, r=4)
    lbl(s, 10, 20, 'Uploading photos', 'x', 4.6, a='l'); mono(s, 110, 20, '64%', 'a', 4, 'r')
    mono(s, 60, 48, 'width animates to each new value', 'd', 3.4)
@T('Indeterminate progress', None, 'A segment slides back and forth when the length is unknown.', 'indeterminate · translateX loop')
def _(s):
    for i, x in enumerate((0, 22, 50, 74)):
        y = 12 + i * 12; s.rect(10, y, 100, 5, 'l', None, r=2.5)
        w = 26 if i in (1, 2) else 16; xx = 10 + min(x, 100 - w); s.rect(xx, y, w, 5, 'a', None, r=2.5, alpha=0.4 + 0.2 * i)
    mono(s, 60, 68, 'repeats until done', 'd', 3.4)
@T('Progress ring', 'circular progress', 'A circular track whose stroke fills around to show completion.', 'stroke-dashoffset')
def _(s):
    s.circ(40, 36, 18, None, 'l', 3); s.arc(40, 36, 18, 90, -0.72 * 360, 'a', 3)
    lbl(s, 40, 38.6, '72%', 'x', 7, f='Inter-Bold')
    mono(s, 88, 34, 'dashoffset', 'd', 3.6); mono(s, 88, 41, '= C × (1 − p)', 'a', 3.6)
@T('Step progress', 'stepper', 'Connected steps whose line fills as each one completes.', 'width transition between steps')
def _(s):
    xs = [14, 42, 70, 98]
    s.line(14, 32, 98, 32, 'm', 1.4); s.line(14, 32, 56, 32, 'a', 1.4)
    for i, x in enumerate(xs):
        done = i < 2; cur = i == 2
        s.circ(x, 32, 5, 'a' if done else ('w'), 'a' if (done or cur) else 'm', 0.8)
        if done: s.check(x, 32, 2.2, 'w', 0.8)
        else: lbl(s, x, 33.6, str(i + 1), 'a' if cur else 'd', 4.2, f='Inter-Bold')
        lbl(s, x, 46, ['Cart', 'Ship', 'Pay', 'Done'][i], 'x' if i < 3 else 'd', 3.8, f='Inter-Medium')
@T('Skeleton to content', 'content swap', 'Placeholders crossfade into real content with no layout shift.', 'crossfade · same box size')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        sk_al = 1 - t; ct = t
        if sk_al > 0.05: s.circ(fx + 8, fy + 10, 4.5, 'm', None, alpha=sk_al); s.bar(fx + 15, fy + 7, fw - 20, 'm', 2.6); s.rect(fx + 4, fy + 19, fw - 8, 14, 'm', None, r=1.5, alpha=sk_al)
        if ct > 0.05:
            s.circ(fx + 8, fy + 10, 4.5, 'p', None, alpha=ct); s.text(fx + 15, fy + 11, 'Maya', 4.4, 'x', 'Inter-Bold', alpha=ct)
            s.rect(fx + 4, fy + 19, fw - 8, 14, 'a', None, r=1.5, alpha=ct)
    frames(s, 3, d, labels=['skeleton', 'crossfade', 'content'])
@T('Typing indicator', 'typing dots', 'Three dots bounce in sequence to show someone is typing.', 'y: [0, -4, 0] · stagger 0.15')
def _(s):
    s.rect(26, 20, 60, 26, 'l', None, r=13)
    for i, dy in enumerate((-4.5, -1.5, 0)): s.circ(42 + i * 14, 34 + dy, 4, 'd' if i else 'k', None)
    s.circ(22, 50, 3, 'l', None)
    mono(s, 56, 62, 'each dot 150ms later', 'd', 3.4)
@T('Shimmer text', 'thinking text', 'A highlight glides across a status label while work is pending.', 'bg-clip-text · animated gradient')
def _(s):
    cv = s.c; word = 'Thinking…'; sz = 13; x = 60 - tw(s, word, 'Inter-SemiBold', sz) / 2
    cv.saveState(); t = cv.beginText(); t.setTextRenderMode(7); t.setFont('Inter-SemiBold', s.d(sz)); t.setTextOrigin(s.X(x), s.Y(40)); t.textOut(word); cv.drawText(t)
    cv.linearGradient(s.X(x), 0, s.X(120 - x), 0, [C('#A3ABB7'), C('#A3ABB7'), C('#1F2937'), C('#A3ABB7'), C('#A3ABB7')], positions=[0, .35, .55, .75, 1], extend=True)
    cv.restoreState(); s.arrow(48, 52, 72, 52, 'a', 0.5, 1.2); mono(s, 60, 62, 'highlight sweeps, loops', 'd', 3.4)
@T('Loading button', 'pending state', 'Button swaps its label for a spinner but keeps its exact width.', 'disabled · spinner · fixed width')
def _(s):
    s.rect(14, 16, 40, 13, 'a', None, r=3.5); lbl(s, 34, 24.2, 'Save', 'w', 5)
    s.arrow(58, 22.5, 64, 22.5, 'a', 0.5, 1.2)
    s.rect(68, 16, 40, 13, '#8B85F2', None, r=3.5); s.circ(88, 22.5, 3.4, None, '#C4C1F9', 0.8); s.arc(88, 22.5, 3.4, 30, 110, 'w', 0.8)
    s.line(14, 36, 54, 36, 'd', 0.4); s.line(68, 36, 108, 36, 'd', 0.4); mono(s, 61, 44, 'same width, no jump', 'd', 3.4)
@T('Success transition', 'spinner to check', 'The loading spinner resolves into a checkmark when work finishes.', 'spinner → check · pathLength')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        cx, cy = fx + fw / 2, fy + 20
        if i < 2: s.circ(cx, cy, 8, None, 'al', 1); s.arc(cx, cy, 8, 60 - i * 120, 110 + i * 120, 'a', 1)
        else: s.circ(cx, cy, 8, 'g', None, alpha=0.4 if i == 2 else None); s.check(cx, cy, 3.4, 'w', 1)
    frames(s, 4, d, labels=['load', '', 'resolve', 'done'])
@T('Blur-up image', 'progressive image', 'A tiny blurred preview sharpens as the full image loads in.', 'placeholder="blur" · blurDataURL')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        x, y, w, h = fx + 3, fy + 6, fw - 6, 28
        if i == 0:
            for a in range(4):
                for b in range(3): s.rect(x + a * w / 4, y + b * h / 3, w / 4 + 0.2, h / 3 + 0.2, ['#C7C9F9', '#A5A8FB', '#DDE1E7', '#B7B9F7'][(a + b) % 4], None, r=0)
        else:
            s.img(x, y, w, h, 'al', None, r=1)
            if i == 1: s.rect(x, y, w, h, 'w', None, r=1, alpha=0.5)
    frames(s, 3, d, labels=['20px blur', 'sharpening', 'loaded'])
@T('Pull to refresh', None, 'Dragging a list down past the top reveals a spinner that reloads.', 'overscroll pull → refresh')
def _(s):
    s.rect(34, 4, 52, 70, 'w', 'm', r=4, lw=0.5)
    spinner(s, 60, 15, 4.4, 0.9)
    for i in range(4): s.rect(38, 26 + i * 11, 44, 8, 'l', None, r=1.5)
    s.arrow(96, 18, 96, 40, 'p', 0.6, 1.4); touch(s, 96, 44); mono(s, 104, 60, 'pull', 'p', 3.4, 'r')
@T('Staggered list load', 'cascade in', 'List items fade up one after another instead of all at once.', 'staggerChildren: 0.04')
def _(s):
    for i in range(5):
        al = max(0.12, 1 - i * 0.22); dy = i * 1.2
        s.rect(20, 8 + i * 12 + dy, 80, 9, 'w', 'm', r=1.5, lw=0.4, alpha=al); s.bar(24, 11 + i * 12 + dy, 30, 'k', 2) if al > 0.5 else None
        mono(s, 106, 14 + i * 12, f'+{i*40}', 'd', 3.2, 'l')
@T('Optimistic update', None, 'UI shows the result instantly, then confirms or rolls back.', 'useOptimistic · onMutate')
def _(s):
    time_axis(s, 10, 60, 100, [0, 200, 400, 600])
    s.heart(18, 24, 6, 'r'); mono(s, 18, 36, 'tap', 'd', 3.4)
    gbar(s, 26, 21, 68, 6, 'am', 'request pending', 'x')
    s.circ(100, 24, 4, 'g', None); s.check(100, 24, 1.8, 'w', 0.7)
    s.heart(18, 48, 6, 'r'); s.curve((26, 46), (60, 40), (80, 52), (100, 48), 'r', 0.5, 1); mono(s, 100, 52, 'rollback', 'r', 3.2) if False else mono(s, 64, 54, 'on error: roll back', 'r', 3.4)

# ================= 8. GESTURE MOTION =================
section('Gesture Motion', 'Direct manipulation: dragging, swiping, flinging, and pinching.')

@T('Drag', 'pan', 'An element follows the pointer or finger while held.', 'drag · onPan · useDrag')
def _(s):
    for i, (x, y) in enumerate(((18, 46), (36, 38), (56, 32))): s.rect(x, y, 22, 16, 'a', None, r=2, alpha=0.15 + 0.15 * i)
    s.rect(78, 24, 22, 16, 'a', None, r=2); s.shadow(78, 24, 22, 16, r=2, lvl=1); touch(s, 89, 32, 3.6, 'w')
    s.pline([(29, 54), (47, 46), (67, 40), (89, 32)], c='p', lw=0.5, dash=1)
@T('Drag constraints', 'bounds', 'Limits where a draggable element can go, like inside its parent.', 'dragConstraints={ref}')
def _(s):
    s.rect(14, 10, 92, 50, None, 'a', r=3, lw=0.6, dash=1.2)
    s.rect(80, 22, 22, 16, 'a', None, r=2); s.rect(92, 22, 22, 16, 'a', None, r=2, alpha=0.15)
    s.line(106, 18, 106, 42, 'r', 0.7); s.arrow(118, 30, 108, 30, 'r', 0.5, 1.2) if False else None
    mono(s, 60, 68, 'stops at the edge', 'd', 3.6)
@T('Drag to reorder', 'sortable list', 'Lift an item, drag it, and the others make room.', 'Reorder.Item · dnd-kit')
def _(s):
    for i, y in enumerate((10, 22, 46, 58)): s.rect(18, y, 70, 9, 'w', 'm', r=1.5, lw=0.4); s.grip(23, y + 4.5)
    s.rect(18, 34, 70, 9, None, 'am', r=1.5, lw=0.5, dash=1)
    s.shadow(26, 30, 70, 10, r=1.5, lvl=2); s.rect(26, 30, 70, 10, 'w', 'a', r=1.5, lw=0.6); s.grip(31, 35); s.bar(36, 34, 30, 'a', 2)
    s.arrow(102, 38, 102, 28, 'a', 0.5, 1.2)
@T('Swipe', None, 'A quick directional stroke that triggers an action past a threshold.', 'onSwipe · |velocity| > 500')
def _(s):
    s.rect(20, 18, 80, 32, 'w', 'm', r=3, lw=0.5)
    for i in range(5): touch(s, 84 - i * 12, 34, 3.2 - i * 0.3, 'p') if i == 4 else s.circ(84 - i * 12, 34, 2.4 - i * 0.2, 'p', None, alpha=0.12 + 0.05 * i)
    s.arrow(80, 42, 36, 42, 'p', 0.6, 1.6); mono(s, 60, 62, 'fast stroke → action', 'd', 3.4)
@T('Swipe to dismiss', None, 'A card dragged far or fast enough flies off and is removed.', 'drag="x" · exit: { x: 400 }')
def _(s):
    s.rect(8, 20, 40, 28, None, 'd', r=3, lw=0.4, dash=1)
    for i, (x, a, al) in enumerate(((44, 6, 0.2), (64, 13, 0.4))): prect(s, x, 34, 40, 28, a, 'a', alpha=al)
    prect(s, 88, 32, 40, 28, 20, 'a')
    mono(s, 28, 60, 'origin', 'd', 3.4)
@T('Swipe actions', 'swipe to reveal', 'Sliding a row sideways reveals actions like archive or delete.', 'drag="x" · reveal actions')
def _(s):
    for i in range(3):
        y = 10 + i * 18
        if i == 1:
            s.rect(10, y, 100, 14, 'r', None, r=1.5); lbl(s, 98, y + 9, 'Delete', 'w', 4, a='c'); s.rect(70, y, 18, 14, 'y', None, r=0); lbl(s, 79, y + 9, 'Archive', 'w', 3.2)
            s.clip(10, y, 100, 14, 1.5); s.rect(-10, y, 80, 14, 'w', 'm', r=1.5, lw=0.4); s.bar(-4, y + 5, 30, 'k', 2); s.unclip()
        else: s.rect(10, y, 100, 14, 'w', 'm', r=1.5, lw=0.4); s.bar(16, y + 5, 40, 'k', 2)
    s.arrow(60, 74, 40, 74, 'p', 0.5, 1.2)
@T('Fling', 'throw', 'Releasing with speed throws the element onward with momentum.', 'dragTransition: { power: 0.3 }')
def _(s):
    xs = [12, 30, 46, 60, 72, 82, 90, 96, 100]
    for i, x in enumerate(xs): s.circ(x, 34, 4, 'a', None, alpha=None if i == len(xs) - 1 else 0.1 + 0.08 * i)
    touch(s, 30, 34, 3, 'w'); s.arrow(14, 46, 44, 46, 'p', 0.7, 1.6); mono(s, 29, 54, 'release fast', 'p', 3.4)
    mono(s, 86, 54, 'keeps going', 'a', 3.4)
@T('Inertia', 'momentum · decay', 'Motion keeps going after release and slows gradually to a stop.', "type: 'inertia' · timeConstant")
def _(s):
    f = lambda t: 1 - math.exp(-4.2 * t)
    graph(s, 6, 8, 52, 52, f, 0, 1.05)
    ghost_rows(s, 68, 10, 44, 48, f, n=10)
    lbl(s, 32, 69, 'exponential decay', 'd', 3.6, f='Inter-Medium'); lbl(s, 90, 69, 'gaps shrink', 'd', 3.6, f='Inter-Medium')
@T('Rubber-banding', 'overscroll · elastic edge', 'Pulling past an edge meets resistance, then springs back.', 'dragElastic: 0.2')
def _(s):
    X = lambda t: 10 + t * 56; Y = lambda v: 60 - v * 50
    s.rect(10, 10, 56, 50, 'w', 'm', r=1.5, lw=0.4)
    s.line(X(0), Y(0), X(1), Y(1), 'm', 0.5, 1); s.pline([(X(j / 60), Y(0.55 * (1 - math.exp(-1.8 * j / 60)) / (1 - math.exp(-1.8)))) for j in range(61)], c='a', lw=1.1)
    mono(s, 38, 68, 'pull → movement', 'd', 3.4)
    s.rect(78, 8, 32, 60, 'w', 'm', r=3, lw=0.4); s.rect(78, 8, 32, 10, 'al', None, r=3)
    for i in range(4): s.rect(81, 20 + i * 11, 26, 8, 'l', None, r=1.5)
    s.arrow(94, 64, 94, 72, 'p', 0.4, 1) if False else touch(s, 94, 36, 2.6)
@T('Snap points', 'snap to grid', 'Released elements settle onto the nearest predefined position.', 'modifyTarget · snap grid')
def _(s):
    for i in range(5): s.line(14 + i * 23, 30, 14 + i * 23, 42, 'am', 0.6); s.circ(14 + i * 23, 36, 1.2, 'am', None)
    s.rect(50, 28, 14, 14, 'a', None, r=2, alpha=0.25); s.rect(53, 29, 14, 14, None, 'd', r=2, lw=0.3, dash=0.6) if False else None
    s.rect(53, 29, 14, 14, 'a', None, r=2); s.curve((48, 22), (52, 16), (58, 16), (60, 24), 'p', 0.5, 1)
    mono(s, 60, 56, 'release → nearest point', 'd', 3.4)
@T('Carousel paging', 'slider', 'Swiping moves one whole slide, with dots tracking the page.', 'Embla · scroll-snap · paginate')
def _(s):
    s.clip(4, 10, 112, 44, 2)
    for i in range(3): s.rect(-28 + i * 62 + 12, 12, 56, 40, 'a' if i == 1 else 'am', None, r=3)
    s.unclip()
    for i in range(4): s.circ(52 + i * 5.4, 62, 1.4, 'a' if i == 1 else 'm', None)
    s.arrow(70, 70, 50, 70, 'p', 0.5, 1.2)
@T('Bottom sheet detents', 'snap heights', 'A draggable sheet that rests at fixed heights like peek, half, full.', 'snapPoints: [0.25, 0.5, 1]')
def _(s):
    s.rect(40, 4, 40, 70, 'w', 'm', r=4, lw=0.5)
    for y, t in ((18, 'full'), (40, 'half'), (58, 'peek')): s.line(40, y, 80, y, 'am', 0.5, 1); mono(s, 84, y + 1.2, t, 'a', 3.4, 'l')
    s.rect(40, 40, 40, 34, 'al', 'a', r=4, lw=0.5); s.bar(55, 43, 10, 'a', 1.6)
    s.arrow(36, 52, 36, 42, 'p', 0.5, 1.2)
@T('Pinch zoom', 'pinch', 'Two fingers spread or close to scale content around their midpoint.', 'usePinch · scale with origin')
def _(s):
    s.img(34, 16, 52, 38, 'al', None, r=2); s.rect(44, 24, 32, 22, None, 'd', r=1, lw=0.4, dash=1)
    touch(s, 46, 46); touch(s, 74, 24)
    s.arrow(42, 50, 34, 58, 'p', 0.5, 1.2); s.arrow(78, 20, 86, 12, 'p', 0.5, 1.2)
    mono(s, 60, 70, 'fingers apart → scale up', 'd', 3.4)
@T('Long press', 'press and hold', 'Holding past a short delay fills a ring and opens extra options.', 'onLongPress · 500ms')
def _(s):
    s.circ(36, 36, 12, None, 'l', 1.6); s.arc(36, 36, 12, 90, -250, 'p', 1.6); touch(s, 36, 36, 4)
    s.rect(64, 18, 44, 36, 'w', 'm', r=3, lw=0.5)
    for i, t in enumerate(('Copy', 'Share', 'Delete')): lbl(s, 70, 28 + i * 10, t, 'r' if i == 2 else 'x', 4.2, a='l', f='Inter-Medium')
    mono(s, 36, 60, 'hold 500ms', 'p', 3.4)
@T('Double-tap', None, 'Two quick taps trigger a shortcut, like zoom or like.', 'onDoubleClick · within 300ms')
def _(s):
    s.img(24, 10, 72, 50, 'al', None, r=2)
    s.circ(60, 35, 9, 'p', None, alpha=0.15); s.circ(60, 35, 5, 'p', None, alpha=0.3); s.heart(60, 35, 7, 'w')
    mono(s, 60, 70, 'tap tap < 300ms', 'p', 3.4)
@T('Edge swipe back', 'back gesture', 'Swiping from the left edge drags back to the last screen.', 'iOS interactive pop')
def _(s):
    s.rect(30, 4, 60, 70, 'w', 'm', r=4, lw=0.5); s.bar(34, 10, 30, 'm', 2.4)
    s.clip(30, 4, 60, 70, 4); s.rect(54, 4, 60, 70, 'al', 'a', r=0, lw=0.5); s.shadow(54, 4, 60, 70, r=0, lvl=1); s.rect(54, 4, 60, 70, 'al', None, r=0); s.bar(58, 10, 20, 'a', 2.4); s.unclip()
    touch(s, 54, 40); s.arrow(36, 52, 52, 52, 'p', 0.5, 1.2)

# ================= 9. LOOPS, PERFORMANCE & TOKENS =================
section('Loops, Performance & Tokens', 'Endless motion, 60fps rules, reduced motion, and shared tokens.')

@T('Infinite loop', 'loop', 'Animation that repeats forever; keep it subtle and pausable.', 'repeat: Infinity · animate-spin')
def _(s):
    X = lambda t: 10 + 100 * t; Y = lambda v: 50 - v * 30
    s.line(10, 50, 110, 50, 'd', 0.5)
    for k in range(3):
        s.pline([(X(k / 3 + j / 90), Y(0.5 - 0.5 * math.cos(2 * math.pi * j / 30))) for j in range(31)], c='a' if k == 0 else 'am', lw=1)
    mono(s, 60, 62, 'cycle, cycle, cycle …', 'd', 3.6)
@T('Marquee', 'ticker · logo strip', 'Content scrolls sideways in a seamless endless loop.', 'translateX(-50%) linear infinite')
def _(s):
    s.clip(6, 20, 108, 22, 2)
    for i in range(8):
        x = -10 + i * 20; s.rect(x, 25, 16, 12, 'a' if i % 4 == 0 else 'am', None, r=2)
    s.unclip()
    s.rect(6, 20, 14, 22, BG, None, r=0, alpha=0.7); s.rect(100, 20, 14, 22, BG, None, r=0, alpha=0.7)
    s.arrow(80, 52, 40, 52, 'a', 0.6, 1.6); mono(s, 60, 62, 'duplicate set = seamless seam', 'd', 3.4)
@T('Lottie', 'dotLottie', 'Designer-made vector animation exported as JSON and played in code.', '<DotLottieReact src="x.lottie" />')
def _(s):
    s.rect(8, 18, 26, 32, 'w', 'd', r=2, lw=0.5); s.pline([(26, 18), (34, 26), (26, 26)], c='d', fill='l', close=True, lw=0.5); mono(s, 21, 40, '.json', 'a', 4)
    s.arrow(38, 34, 48, 34, 'a', 0.6, 1.4)
    for i, (r_, a) in enumerate(((5, 0.25), (8, 0.5), (11, 1))): s.circ(60 + i * 20, 34, r_, 'p' if i == 2 else 'a', None, alpha=a if i < 2 else None)
    mono(s, 80, 58, 'vector frames', 'd', 3.4)
@T('Frame rate', '60fps', 'How many frames are drawn per second; 60fps or more looks smooth.', '60fps · 120Hz ProMotion')
def _(s):
    for k, (n, lab) in enumerate(((12, '60fps'), (5, '24fps'))):
        y = 22 + k * 26
        for i in range(n):
            x = 12 + 90 * i / (n - 1); s.circ(x, y, 2.6, 'a' if k == 0 else 'd', None, alpha=0.35 + 0.65 * i / (n - 1))
        mono(s, 112, y - 5, lab, 'a' if k == 0 else 'k', 3.6, 'r')
    mono(s, 60, 72, 'more frames, smoother motion', 'd', 3.4)
@T('Frame budget', '16.7ms', 'Each frame must finish script, style, layout, and paint in about 16ms.', '1000ms / 60 = 16.7ms')
def _(s):
    parts = [('JS', 5, 'a'), ('style', 2, '#8B85F2'), ('layout', 3, 'p'), ('paint', 3, 'y'), ('comp', 1.5, 'g')]
    x = 8
    for n, ms, c in parts:
        w = ms / 16.7 * 104; gbar(s, x, 26, w - 0.6, 10, c); mono(s, x + w / 2, 44, n, 'k', 3.2); x += w
    s.line(8 + 104, 20, 8 + 104, 40, 'r', 0.6, 1); mono(s, 112, 17, '16.7ms', 'r', 3.4, 'r')
@T('Compositor-only properties', 'GPU-friendly', 'Animate transform and opacity; they skip layout and paint.', 'transform · opacity · filter')
def _(s):
    good = ['transform', 'opacity']; bad = ['top / left', 'width / height', 'margin']
    for i, t in enumerate(good):
        y = 16 + i * 10; s.circ(14, y - 1.4, 3, 'g', None); s.check(14, y - 1.4, 1.5, 'w', 0.7); mono(s, 20, y, t, 'x', 4.2, 'l')
    for i, t in enumerate(bad):
        y = 16 + i * 10; s.circ(66, y - 1.4, 3, 'r', None); s.xm(66, y - 1.4, 1.2, 'w', 0.7); mono(s, 72, y, t, 'k', 4.2, 'l')
    mono(s, 30, 58, 'composite only', 'g', 3.6); mono(s, 88, 58, 'triggers layout', 'r', 3.6)
@T('will-change', 'layer hint', 'Hints that an element will animate so it gets its own GPU layer.', 'will-change: transform')
def _(s):
    for i, (dx, c, al) in enumerate(((0, 'l', None), (8, 'm', None), (16, 'a', None))):
        s.pline([(20 + dx * 2, 50 - dx), (70 + dx * 2, 50 - dx), (84 + dx * 2, 34 - dx), (34 + dx * 2, 34 - dx)], c='d', fill=c, close=True, lw=0.4)
    mono(s, 100, 22, 'own layer', 'a', 3.6, 'r'); mono(s, 60, 66, 'use sparingly, remove after', 'd', 3.4)
@T('Jank', 'dropped frames', 'Visible stutter when frames miss their deadline and get skipped.', 'long tasks · dropped frames')
def _(s):
    xs = [0, 6, 12, 18, 24, 48, 54, 60, 84, 90, 96, 102]
    for i, x in enumerate(xs):
        long = x in (24, 60); w = 22 if long else 5
        gbar(s, 8 + x, 26, w, 10, 'r' if long else 'a')
    s.line(8, 44, 112, 44, 'd', 0.5); mono(s, 43, 52, 'long frame', 'r', 3.4); mono(s, 79, 52, 'skip', 'r', 3.4)
    mono(s, 60, 66, 'motion stutters', 'd', 3.4)
@T('Layout thrash', 'forced reflow', 'Interleaved reads and writes force repeated layouts.', 'batch reads, then writes')
def _(s):
    seq = ['R', 'W', 'R', 'W', 'R', 'W']
    for i, t in enumerate(seq): s.rect(8 + i * 17, 16, 14, 10, 'r' if t == 'W' else 'am', None, r=1.5); lbl(s, 15 + i * 17, 22.6, 'read' if t == 'R' else 'write', 'w' if t == 'W' else 'x', 3.2)
    mono(s, 60, 36, '6 forced layouts', 'r', 3.6)
    for i, t in enumerate(['R', 'R', 'R', 'W', 'W', 'W']): s.rect(8 + i * 17, 44, 14, 10, 'g' if t == 'W' else 'am', None, r=1.5); lbl(s, 15 + i * 17, 50.6, 'read' if t == 'R' else 'write', 'w' if t == 'W' else 'x', 3.2)
    mono(s, 60, 64, '1 layout', 'g', 3.6)
@T('requestAnimationFrame', 'rAF', 'Runs your update just before the next repaint.', 'requestAnimationFrame(tick)')
def _(s):
    s.line(8, 40, 112, 40, 'd', 0.5)
    for i in range(7):
        x = 10 + i * 16.6; s.line(x, 34, x, 46, 'm', 0.5); s.circ(x - 3, 30, 2, 'a', None)
    s.arc(60, 20, 8, 10, 160, 'a', 0.6); mono(s, 60, 9, 'tick → paint → tick', 'a', 3.4)
    mono(s, 60, 58, 'vsync every 16.7ms', 'd', 3.4)
@T('Rendering pipeline', 'reflow vs repaint', 'Style, layout, paint, composite; cheap motion skips most.', 'avoid layout · prefer composite')
def _(s):
    steps_ = [('Style', '#8B85F2'), ('Layout', 'p'), ('Paint', 'y'), ('Composite', 'g')]
    for i, (n, c) in enumerate(steps_):
        x = 6 + i * 28; s.rect(x, 18, 24, 12, c, None, r=2); lbl(s, x + 12, 25.6, n, 'w', 3.6)
        if i < 3: s.arrow(x + 24.5, 24, x + 27.5, 24, 'd', 0.4, 0.8)
    s.line(6, 40, 110, 40, 'r', 0.6); mono(s, 58, 46, 'width: all four steps', 'r', 3.4)
    s.line(90, 54, 110, 54, 'g', 0.6); mono(s, 58, 60, 'transform: composite only', 'g', 3.4)
@T('prefers-reduced-motion', 'reduced motion', 'OS setting asking apps to cut large or vestibular motion.', 'motion-reduce: · media query')
def _(s):
    s.rect(10, 14, 100, 22, 'w', 'm', r=3, lw=0.5)
    lbl(s, 16, 27, 'Reduce motion', 'x', 5, a='l', f='Inter-SemiBold')
    s.rect(86, 20, 18, 10, 'g', None, r=5); s.circ(99, 25, 3.6, 'w', None)
    mono(s, 60, 50, 'honor it: shrink or swap motion', 'a', 3.6)
@T('Reduced-motion fallback', None, 'Replace slides, zooms, and parallax with a simple fade.', 'useReducedMotion() → fade')
def _(s):
    for i in range(4): s.rect(10 + i * 9, 18, 16, 14, 'a', None, r=2, alpha=0.15 + 0.28 * i if i < 3 else None)
    s.line(56, 12, 56, 58, 'm', 0.4); mono(s, 30, 44, 'slide', 'k', 3.6)
    s.rect(76, 18, 20, 14, None, 'a', r=2, lw=0.4, dash=0.8); s.rect(76, 18, 20, 14, 'a', None, r=2, alpha=0.5)
    mono(s, 86, 44, 'fade in place', 'a', 3.6); mono(s, 60, 62, 'same meaning, no travel', 'd', 3.4)
@T('Duration tokens', 'motion tokens', 'Named durations shared by design and code.', '--duration-fast: 150ms')
def _(s):
    rows = [('--duration-instant', 75), ('--duration-fast', 150), ('--duration-base', 250), ('--duration-slow', 400)]
    for i, (n, ms) in enumerate(rows):
        y = 12 + i * 13; mono(s, 6, y + 4, n, 'x', 3.8, 'l'); gbar(s, 64, y, 46 * ms / 400, 5, 'a'); mono(s, 66 + 46 * ms / 400, y + 4.2, f'{ms}', 'd', 3.4, 'l')
@T('Easing tokens', None, 'Named curves reused everywhere instead of ad-hoc bezier values.', '--ease-out: cubic-bezier(…)')
def _(s):
    toks = [('standard', EASE_IO), ('decelerate', EASE_OUT), ('accelerate', EASE_IN), ('emphasized', EXPO)]
    for i, (n, f) in enumerate(toks):
        x = 6 + (i % 2) * 56; y = 8 + (i // 2) * 32
        s.rect(x, y, 22, 22, 'w', 'm', r=1.5, lw=0.4)
        s.curve((x + 2, y + 20), (x + 2 + f.pts[0] * 18, y + 20 - f.pts[1] * 18), (x + 2 + f.pts[2] * 18, y + 20 - f.pts[3] * 18), (x + 20, y + 2), 'a', 0.9)
        mono(s, x + 25, y + 12, n, 'x', 3.6, 'l')
@T('Interruptible animation', 'retargeting', 'A new target mid-flight redirects smoothly, keeping velocity.', 'springs retarget · no restart')
def _(s):
    P = [(10, 56), (40, 56), (56, 36), (66, 30)]
    s.curve(*P, 'a', 1); s.curve((66, 30), (78, 24), (96, 30), (108, 50), 'a', 1)
    s.line(66, 30, 104, 14, 'd', 0.5, 1); s.circ(104, 14, 2.4, None, 'd', 0.5); mono(s, 104, 9, 'old target', 'd', 3.2)
    s.circ(108, 50, 2.6, 'a', None); mono(s, 108, 58, 'new', 'a', 3.4); s.circ(66, 30, 1.8, 'p', None); mono(s, 60, 24, 'retarget', 'p', 3.4)
