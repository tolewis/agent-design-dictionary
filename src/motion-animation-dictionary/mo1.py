import math
from mkit import *

def prect(s, cx, cy, w, h, ang=0, fill='a', stroke=None, alpha=None, lw=0.6, skew=0):
    a = math.radians(ang); pts = []
    for (px, py) in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        px = px - py * math.tan(math.radians(skew))
        pts.append((cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a)))
    s.pline(pts, c=stroke, fill=fill, close=True, alpha=alpha, lw=lw)

def ell(s, cx, cy, rx, ry, fill='a', alpha=None):
    cv = s.c; cv.saveState(); cv.setFillColor(C(fill))
    if alpha is not None: cv.setFillAlpha(alpha)
    cv.ellipse(s.X(cx - rx), s.Y(cy + ry), s.X(cx + rx), s.Y(cy - ry), stroke=0, fill=1); cv.restoreState()

def overlay(s, fns, cols, labels, lo=None, hi=None, title=None):
    graph(s, 6, 8, 70, 56, fns, lo, hi, cols=cols)
    for i, (c, t) in enumerate(zip(cols, labels)):
        y = 16 + i * 11
        s.line(82, y, 90, y, c, 1.2); lbl(s, 92, y + 1.5, t, 'x', 4, a='l', f='MonoR')
    lbl(s, 41, 72, title or 'value over time', 'd', 3.6, f='Inter-Medium')

# ================= 1. EASING CURVES =================
section('Easing Curves', 'How speed changes over an animation, drawn from real control points.')

@T('Linear', None, 'Constant speed start to finish; mechanical, best for loops and progress.', 'linear · ease: "linear"')
def _(s): easing_tile(s, LINEAR, handles=(0, 0, 1, 1))
@T('Ease', 'CSS default', 'The browser default: quick start, long gentle slow-down.', 'cubic-bezier(.25,.1,.25,1)')
def _(s): easing_tile(s, EASE, handles=EASE.pts)
@T('Ease-in', 'accelerate', 'Starts slow and ends fast; for elements leaving the screen.', 'ease-in · cubic-bezier(.42,0,1,1)')
def _(s): easing_tile(s, EASE_IN, handles=EASE_IN.pts)
@T('Ease-out', 'decelerate', 'Starts fast and settles gently; the default for entering elements.', 'ease-out · (0,0,.58,1)')
def _(s): easing_tile(s, EASE_OUT, handles=EASE_OUT.pts)
@T('Ease-in-out', 'standard', 'Slow at both ends; for elements moving from place to place.', 'ease-in-out · (.42,0,.58,1)')
def _(s): easing_tile(s, EASE_IO, handles=EASE_IO.pts)
@T('Cubic-bezier', 'custom curve', 'Any curve set by two control points, P1 and P2.', 'cubic-bezier(.2,.8,.2,1)')
def _(s):
    f = bez(.2, .8, .2, 1); X, Y, lo, hi = easing_tile(s, f, handles=f.pts)
    mono(s, X(.2) + 2.4, Y(.8) + 4, 'P1', 'a', 3.4, 'l'); mono(s, X(.2) - 2.4, Y(1) - 2, 'P2', 'a', 3.4, 'r')
@T('Expo out', 'emphasized decelerate', 'Very fast start, long soft landing; snappy and premium.', 'cubic-bezier(.16,1,.3,1)')
def _(s): easing_tile(s, EXPO, handles=EXPO.pts)
@T('Overshoot', 'back out', 'Shoots past the target, then settles back into place.', 'cubic-bezier(.34,1.56,.64,1)')
def _(s): easing_tile(s, BACK_OUT, handles=BACK_OUT.pts)
@T('Anticipation', 'back in · wind-up', 'Pulls back slightly before moving, like winding up a throw.', 'cubic-bezier(.36,0,.66,-.56)')
def _(s): easing_tile(s, BACK_IN, handles=BACK_IN.pts)
@T('Bounce', None, 'Hits the end and bounces like a dropped ball; use sparingly.', 'ease: "bounce.out" (GSAP)')
def _(s): easing_tile(s, bounce_out, n=11)
@T('Elastic', None, 'Snaps past the target and wobbles like a rubber band.', 'ease: "elastic.out(1, 0.3)"')
def _(s): easing_tile(s, elastic_out, n=11)
@T('Steps', 'stepped easing', 'Jumps in discrete steps instead of gliding; sprites, typewriters.', 'steps(5, end)')
def _(s): easing_tile(s, steps(5), n=11)

# ================= 2. SPRINGS & TIMING =================
section('Springs & Timing', 'Physics-based motion, and when each piece starts and stops.')

@T('Spring', 'spring physics', 'Motion driven by stiffness, damping, and mass instead of a fixed curve.', "transition: { type: 'spring' }")
def _(s): easing_tile(s, spring(170, 14, 1), n=11)

def _overlay_springs(s, params, labels, T=1.2):
    fns = [spring(*p, T=T) for p in params]
    overlay(s, fns, ['#C7C9F9', '#8B8EF0', 'a'], labels, title=f'0 – {T:g}s')
@T('Stiffness', 'tension', 'How hard the spring pulls toward its target; higher feels snappier.', 'stiffness: 300')
def _(s): _overlay_springs(s, [(60, 10, 1), (180, 10, 1), (500, 10, 1)], ['k 60', 'k 180', 'k 500'])
@T('Damping', 'friction', 'Resistance that calms the spring; low bounces, high settles slowly.', 'damping: 20')
def _(s): _overlay_springs(s, [(200, 4, 1), (200, 14, 1), (200, 40, 1)], ['c 4', 'c 14', 'c 40'])
@T('Mass', None, 'Weight of the moving object; heavier feels slower and more lazy.', 'mass: 1')
def _(s): _overlay_springs(s, [(200, 14, 0.4), (200, 14, 1), (200, 14, 3)], ['m 0.4', 'm 1', 'm 3'], T=1.6)
@T('Bouncy spring', 'underdamped', 'Low damping lets it oscillate past the target a few times.', 'bounce: 0.5')
def _(s): easing_tile(s, spring(200, 6, 1), n=13)
@T('Critically damped', 'no-bounce spring', 'Fastest settle with zero overshoot; a calm, natural default.', 'bounce: 0 · damping ≈ 2√(k·m)')
def _(s): easing_tile(s, spring(200, 2 * math.sqrt(200), 1), n=11)
@T('Velocity', 'initial velocity', 'Speed handed in at the start, e.g. from a flick, so motion continues.', 'velocity: 800')
def _(s):
    overlay(s, [spring(150, 14, 1, 0, T=1.0), spring(150, 14, 1, 9, T=1.0)], ['#A5A8FB', 'a'], ['v 0', 'v 9'], title='same spring, different start speed')
@T('Rest threshold', 'settle', 'Distance and speed below which a spring counts as finished.', 'restDelta: 0.01 · restSpeed')
def _(s):
    f = spring(200, 9, 1, T=1.4)
    X, Y, lo, hi = graph(s, 6, 8, 108, 54, f, lo=0, hi=1.4)
    s.rect(6, Y(1.06), 108, Y(0.94) - Y(1.06), 'al', None, r=0, alpha=0.7)
    X, Y, lo, hi = graph(s, 6, 8, 108, 54, f, lo=0, hi=1.4) if False else (X, Y, lo, hi)
    pts = [(X(j / 200), Y(f(j / 200))) for j in range(201)]; s.pline(pts, c='a', lw=1.1)
    ts = next(j / 400 for j in range(400, 0, -1) if abs(f(j / 400) - 1) > 0.06)
    s.line(X(ts), 10, X(ts), 60, 'g', 0.6, 1); lbl(s, X(ts) + 2, 16, 'at rest', 'g', 4, a='l')
    lbl(s, 60, 72, 'band = rest delta', 'd', 3.8, f='Inter-Medium')
@T('Duration', None, 'How long an animation runs; most UI motion is 150–400ms.', 'duration-300 · 0.3s')
def _(s):
    rows = [(100, 'micro · toggles'), (200, 'small · hover, fade'), (300, 'medium · modal'), (500, 'large · page')]
    for i, (ms, t) in enumerate(rows):
        y = 10 + i * 13
        gbar(s, 8, y, 96 * ms / 500, 6, 'a' if ms == 300 else 'am')
        mono(s, 10 + 96 * ms / 500, y + 4.6, f'{ms}ms', 'x', 3.8, 'l')
        lbl(s, 8, y + 10.6, t, 'd', 3.5, a='l', f='Inter-Medium')
@T('Delay', 'transition-delay', 'Wait time before an animation begins.', 'delay-150 · delay: 0.15')
def _(s):
    time_axis(s, 8, 50, 104, [0, 100, 200, 300, 400, 500])
    s.rect(8, 30, 104 * 150 / 500, 10, None, 'd', r=1.5, lw=0.5, dash=1)
    lbl(s, 8 + 104 * 75 / 500, 37, 'delay', 'd', 4)
    gbar(s, 8 + 104 * 150 / 500, 30, 104 * 300 / 500, 10, 'a'); lbl(s, 8 + 104 * 300 / 500, 37, 'animate', 'w', 4)
    lbl(s, 60, 68, 'starts at 150ms, runs 300ms', 'd', 3.8, f='Inter-Medium')
@T('Stagger', None, 'The same animation started on each item a fixed offset apart.', 'staggerChildren: 0.05')
def _(s):
    for i in range(5):
        y = 10 + i * 10
        s.rect(6, y, 26, 7, 'w', 'm', r=1.5, lw=0.4, alpha=None); s.bar(9, y + 2.4, 16, 'k', 2)
        gbar(s, 38 + i * 9, y + 1, 40, 5, 'a' if i == 0 else 'am')
    s.arrow(38, 62, 74, 62, 'a', 0.5, 1.4); mono(s, 47, 59, '+50ms each', 'a', 3.4, 'c')
    s.line(38, 8, 38, 58, 'm', 0.4, 1)
@T('Choreography', 'orchestration', 'Planned order and timing of many elements, read as one move.', 'delayChildren · timeline')
def _(s):
    rows = [('header', 0, 30), ('image', 15, 45), ('title', 30, 40), ('body', 42, 40), ('button', 58, 36)]
    for i, (n, st, d) in enumerate(rows):
        y = 10 + i * 10
        lbl(s, 30, y + 4.4, n, 'k', 3.8, a='r', f='Inter-Medium')
        gbar(s, 34 + st * 0.82, y, d * 0.82, 6, ['a', '#6D66EE', '#8B85F2', '#A8A4F6', '#C4C1F9'][i])
    time_axis(s, 34, 64, 78, [0, 200, 400, 600])
@T('Overlap', 'offset · position parameter', 'Starting the next step before the last ends so motion flows.', 'tl.to(b, {…}, "-=0.2")')
def _(s):
    lbl(s, 6, 14, 'sequence', 'd', 3.8, a='l'); gbar(s, 6, 17, 46, 6, 'am', 'A', 'x'); gbar(s, 52, 17, 46, 6, 'a', 'B')
    lbl(s, 6, 40, 'overlap', 'a', 3.8, a='l'); gbar(s, 6, 43, 46, 6, 'am', 'A', 'x'); gbar(s, 38, 51, 46, 6, 'a', 'B')
    s.arrow(52, 62, 38, 62, 'a', 0.5, 1.4); mono(s, 45, 68, '-=0.2', 'a', 3.6)
    s.line(52, 41, 52, 64, 'm', 0.4, 1)
@T('Squash & stretch', None, 'Deforming on speed and impact to show weight and flexibility.', 'scaleY: .7 · scaleX: 1.3')
def _(s):
    s.line(6, 66, 114, 66, 'd', 0.6)
    pos = [(14, 12, 5, 5), (30, 30, 4.2, 6.2), (44, 54, 3.8, 7), (54, 63, 7.6, 3), (64, 54, 3.8, 7), (78, 30, 4.2, 6.2), (96, 14, 5, 5)]
    s.pline([(x, y) for x, y, _, _ in pos], c='m', lw=0.5, dash=1.2)
    for i, (x, y, rx, ry) in enumerate(pos):
        ell(s, x, y, rx, ry, 'a', alpha=None if i == 3 else 0.32)
    lbl(s, 54, 74, 'squash', 'a', 3.8); lbl(s, 30, 44, 'stretch', 'd', 3.6)
@T('Follow-through', 'overlapping action', 'Loose parts keep moving briefly after the main body stops.', 'child transition delay: 0.05')
def _(s):
    angs = [0, 28, -22, 8, 0]
    def d(s, fx, fy, fw, fh, t, i):
        bx = fx + 3 + min(i, 1) * (fw - 16)
        s.rect(bx, fy + 8, 10, 10, 'a', None, r=1.5)
        a = math.radians(90 + angs[i]); L = 14
        ex, ey = bx + 5 + L * math.cos(a), fy + 18 + L * math.sin(a)
        s.line(bx + 5, fy + 18, ex, ey, 'k', 0.6); s.circ(ex, ey, 2.4, 'p', None)
        if i == 1: motion_lines(s, bx - 1, fy + 13, 3, 5)
    frames(s, 5, d, y=12, h=44, labels=['0', 'move', 'stop', '+1', 'rest'])
@T('Arcs', None, 'Natural movement travels along curves, not straight lines.', 'offset-path · motion path')
def _(s):
    s.line(10, 62, 110, 62, 'm', 0.6, 1.2); lbl(s, 60, 70, 'straight (dashed) vs arc', 'd', 3.8, f='Inter-Medium')
    for i in range(9):
        t = i / 8; x = 10 + 100 * t; y = 62 - 48 * 4 * t * (1 - t)
        s.circ(x, y, 3.2, 'a', None, alpha=0.2 + 0.8 * t if i < 8 else None)

# ================= 3. KEYFRAMES & TRANSFORMS =================
section('Keyframes & Transforms', 'Key states, in-betweens, and the transform properties that move things.')

def diamond(s, x, y, r=2.4, c='a'): s.pline([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], c=None, fill=c, close=True)

@T('Keyframes', None, 'Named states at points in time; the engine fills in the rest.', '@keyframes pop { 50% { … } }')
def _(s):
    s.line(10, 14, 110, 14, 'd', 0.6)
    for p, x in ((0, 10), (50, 60), (100, 110)): diamond(s, x, 14); mono(s, x, 8, f'{p}%', 'a', 3.6)
    prect(s, 18, 42, 12, 12, 0, 'am'); prect(s, 60, 42, 20, 20, 20, 'a'); prect(s, 102, 42, 12, 12, 45, '#6D66EE')
    for x in (18, 60, 102): s.line(x, 17, x, 30, 'm', 0.4, 1)
    lbl(s, 60, 70, 'three key states', 'd', 3.8, f='Inter-Medium')
@T('Tweening', 'interpolation · in-betweening', 'Computing every frame between a start value and an end value.', 'gsap.to() · animate(x, 100)')
def _(s):
    for i in range(7):
        t = i / 6; x = 14 + 92 * EASE_IO(t)
        s.rect(x - 6, 26, 12, 12, 'a', None, r=2, alpha=None if i in (0, 6) else 0.22)
    lbl(s, 14, 50, 'A', 'x', 6, f='Inter-Bold'); lbl(s, 106, 50, 'B', 'x', 6, f='Inter-Bold')
    lbl(s, 60, 50, 'in-betweens', 'a', 4.2)
@T('Keyframe offsets', 'times', 'Where each keyframe sits on the timeline, as a percent or fraction.', 'times: [0, 0.3, 1]')
def _(s):
    X = lambda t: 10 + 100 * t; Y = lambda v: 56 - v * 36
    s.line(10, 56, 110, 56, 'd', 0.5)
    vals = [(0, 0), (0.3, 1), (1, 0.55)]
    s.pline([(X(t), Y(v)) for t, v in vals], c='a', lw=1.1)
    for t, v in vals:
        diamond(s, X(t), Y(v)); s.line(X(t), Y(v), X(t), 56, 'm', 0.4, 1); mono(s, X(t), 64, f'{t:g}', 'a', 3.8)
    lbl(s, 60, 73, 'offset on the time axis', 'd', 3.8, f='Inter-Medium')
@T('Translate', 'move', 'Moves an element along x, y, or z without affecting layout.', 'translate-x-8 · x: 100')
def _(s):
    for i in range(1, 12): s.line(4 + i * 10, 8, 4 + i * 10, 64, 'l', 0.4)
    s.rect(14, 26, 18, 18, None, 'd', r=2, lw=0.6, dash=1); s.rect(80, 26, 18, 18, 'a', None, r=2)
    s.arrow(34, 35, 77, 35, 'a', 0.7, 1.8); mono(s, 56, 31, 'x: 48', 'a', 3.8)
@T('Scale', None, 'Grows or shrinks an element from its transform origin.', 'scale-95 · scale: 1.2')
def _(s):
    s.rect(36, 18, 48, 36, 'al', 'a', r=3, lw=0.5, dash=1)
    s.rect(44, 24, 32, 24, 'a', None, r=2)
    for (x1, y1, x2, y2) in ((44, 24, 38, 19.5), (76, 24, 82, 19.5), (44, 48, 38, 52.5), (76, 48, 82, 52.5)): s.arrow(x1, y1, x2, y2, 'a', 0.6, 1.3)
    mono(s, 60, 66, 'scale: 1 → 1.5', 'a', 3.8)

@T('Rotate', None, 'Spins an element around its origin, in degrees or turns.', 'rotate-45 · rotate: 90')
def _(s):
    for i, a in enumerate((0, 15, 30, 45)): prect(s, 60, 36, 26, 26, a, 'a', alpha=0.2 + 0.27 * i if i < 3 else None)
    s.arc(60, 36, 25, 30, 60, 'a', 0.7); s.circ(60, 36, 1.2, 'w', None)
    mono(s, 60, 70, 'rotate: 45deg', 'a', 3.8)
@T('Skew', 'shear', 'Slants an element along x or y; good for speed and italic energy.', 'skew-x-12 · skewX: -12')
def _(s):
    prect(s, 32, 36, 30, 22, 0, None, 'd', lw=0.6); prect(s, 88, 36, 30, 22, 0, 'a', skew=20)
    s.arrow(52, 36, 66, 36, 'a', 0.6, 1.4); mono(s, 32, 60, 'skew 0', 'd', 3.8); mono(s, 88, 60, 'skewX -20°', 'a', 3.8)
@T('Transform origin', 'pivot', 'The anchor point that scale and rotate happen around.', 'origin-top-left · transformOrigin')
def _(s):
    for k, (px, py, lab) in enumerate(((0.5, 0.5, 'center'), (0, 0, 'top left'))):
        cx0 = 30 + k * 58; cy0 = 36; w = h = 22
        ox, oy = cx0 - w / 2 + px * w, cy0 - h / 2 + py * h
        for j, a in enumerate((0, 30)):
            ar = math.radians(a); dx, dy = cx0 - ox, cy0 - oy
            cx = ox + dx * math.cos(ar) - dy * math.sin(ar); cy = oy + dx * math.sin(ar) + dy * math.cos(ar)
            prect(s, cx, cy, w, h, a, 'a' if j else None, None if j else 'd', alpha=0.85 if j else None)
        s.circ(ox, oy, 2, 'p', 'w', 0.6); mono(s, cx0, 70, lab, 'a', 3.8)
@T('3D flip', 'perspective · rotateY', 'Rotating in 3D with perspective, like turning a card over.', 'perspective-[800px] rotate-y-180')
def _(s):
    def d(s, fx, fy, fw, fh, t, i):
        a = i * 45; w = 14 * abs(math.cos(math.radians(a))) + 0.6; cx = fx + fw / 2
        s.rect(cx - w / 2, fy + 8, w, 26, 'a' if a < 90 else 'p', None, r=1.5)
    frames(s, 5, d, y=12, h=42, labels=['0°', '45°', '90°', '135°', '180°'])
@T('Transform order', None, 'Transforms apply right to left, so swapping their order changes the result.', 'transform: rotate() translate()')
def _(s):
    for k in range(2):
        ox = 8 + k * 58; oy = 14
        s.rect(ox, oy, 10, 10, None, 'd', r=1, lw=0.5, dash=0.8); s.circ(ox + 5, oy + 5, 1.2, 'p', None)
        if k == 0:
            prect(s, ox + 41, oy + 5, 10, 10, 30, 'a'); s.arrow(ox + 11, oy + 5, ox + 34, oy + 5, 'a', 0.6, 1.4)
        else:
            a = math.radians(35); ex, ey = ox + 5 + 34 * math.cos(a), oy + 5 + 34 * math.sin(a)
            prect(s, ex, ey, 10, 10, 35, 'a'); s.arrow(ox + 10, oy + 8.5, ex - 6, ey - 4, 'a', 0.6, 1.4)
        mono(s, ox + 24, 62, ['translate() rotate()', 'rotate() translate()'][k], 'k', 3.6)
        lbl(s, ox + 24, 69, ['moves, then spins', 'moves along spun axis'][k], 'd', 3.4, f='Inter-Medium')

@T('Motion path', 'offset-path', 'Moves an element along a drawn curve instead of a straight line.', 'offset-path: path("M…")')
def _(s):
    P = [(10, 60), (30, 0), (80, 80), (110, 16)]
    s.curve(*P, c='d', lw=0.6, dash=1.4)
    def bp(t): return tuple((1 - t) ** 3 * P[0][k] + 3 * (1 - t) ** 2 * t * P[1][k] + 3 * (1 - t) * t * t * P[2][k] + t ** 3 * P[3][k] for k in range(2))
    for i in range(8):
        t = i / 7; x, y = bp(t); s.circ(x, y, 3.2, 'a', None, alpha=None if i == 7 else 0.15 + 0.1 * i)
@T('Timeline', 'sequence', 'A container that orders many tweens on one shared clock.', 'gsap.timeline() · tl.to(…)')
def _(s):
    s.rect(6, 8, 108, 54, 'w', 'm', r=2, lw=0.4)
    for i, (st, w, c) in enumerate(((0, 40, 'a'), (28, 36, '#8B85F2'), (50, 46, '#C4C1F9'))):
        y = 18 + i * 12; s.line(10, y + 3, 110, y + 3, 'l', 0.5); gbar(s, 12 + st, y, w, 6, c)
    s.line(62, 12, 62, 58, 'p', 0.8); s.pline([(59.6, 10), (64.4, 10), (62, 13)], c=None, fill='p', close=True)
    lbl(s, 60, 70, 'playhead scrubs the whole timeline', 'd', 3.8, f='Inter-Medium')
@T('Iteration count', 'repeat · loop', 'How many times an animation plays; infinite loops forever.', 'repeat: Infinity · infinite')
def _(s):
    for i in range(3): gbar(s, 8 + i * 36, 22, 32, 8, 'a' if i == 0 else 'am', f'#{i+1}', 'w' if i == 0 else 'x')
    s.arc(60, 46, 10, 200, 300, 'a', 0.8); s.pline([(68.4, 41.2), (71, 44.6), (66.4, 45.8)], c='a', lw=0.8)
    mono(s, 60, 68, 'repeat: Infinity', 'a', 3.8)
@T('Alternate', 'yoyo · ping-pong', 'Each repeat plays in reverse, so motion swings back and forth.', 'direction: alternate · yoyo: true')
def _(s):
    for i in range(4):
        y = 12 + i * 13; fwd = i % 2 == 0
        s.line(14, y, 106, y, 'l', 0.6)
        s.arrow(18 if fwd else 102, y, 100 if fwd else 20, y, 'a' if fwd else 'p', 0.6, 1.6)
        s.circ(106 if fwd else 14, y, 2.6, 'a' if fwd else 'p', None)
    mono(s, 60, 70, 'forward · back · forward', 'd', 3.6)
@T('Fill mode', 'animation-fill-mode', 'Whether start or end styles apply before and after it runs.', 'animation-fill-mode: forwards')
def _(s):
    for k, (lab, end) in enumerate((('none', 14), ('forwards', 100))):
        y = 20 + k * 26; s.line(10, y, 110, y, 'l', 0.6)
        for x in (14, 56): s.circ(x, y, 3, 'am', None)
        s.circ(100, y, 3, 'am', None); s.circ(end, y, 3.6, 'a', None)
        mono(s, 10, y - 6, lab, 'a' if k else 'k', 3.8, 'l')
    for x, t in ((14, 'start'), (56, 'run'), (100, 'end')): lbl(s, x, 72, t, 'd', 3.6)
    s.arrow(96, 22, 20, 22, 'r', 0.4, 1.2, dash=1)
@T('Reverse', 'timeScale', 'Plays a timeline backward, or faster or slower, from the playhead.', 'tl.reverse() · tl.timeScale(2)')
def _(s):
    s.rect(6, 22, 108, 12, 'l', None, r=6); s.rect(6, 22, 66, 12, 'al', None, r=6)
    s.circ(72, 28, 4, 'a', None)
    s.arrow(64, 46, 26, 46, 'p', 0.8, 1.8); mono(s, 45, 54, 'reverse()', 'p', 3.8)
    s.arrow(80, 46, 108, 46, 'a', 0.8, 1.8); mono(s, 94, 54, 'timeScale 2', 'a', 3.8)
