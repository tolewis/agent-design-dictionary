from kit import *
from pat1 import section, T

# ================= 7. FLOWS & AUTH =================
section('Flows & Auth', 'Multi-step journeys: getting in, getting set up, and finishing a task.')

@T('Sign-in', 'login page · auth screen', 'Centered or split-screen form for email, password, and SSO options.',
   'split view (brand panel + form) · social sign-in buttons · divider "or" · text fields · forgot-password link · primary button')
def _(s):
    x, y, w, h = browser(s)
    s.rect(x, y, 70, 91, 'a', None, r=0)
    s.clip(x, y, 70, 91, 0); s.circ(x + 10, y + 80, 30, 'w', None, alpha=0.08); s.circ(x + 64, y + 10, 22, 'w', None, alpha=0.08); s.unclip()
    s.circ(x + 10, y + 8, 2.6, 'w', None); s.bar(x + 10, y + 52, 44, 'w', 3.4); s.bar(x + 10, y + 58, 36, 'w', 3.4); s.bar(x + 10, y + 65, 40, '#C7D2FE', 1.6)
    fx = x + 88; fw = 56
    s.bar(fx, y + 12, 34, 'x', 4); s.bar(fx, y + 19, 44, 'd', 1.6)
    for i in range(2): s.rect(fx + i * 29, y + 25, 27, 7, 'w', 'd', r=1.4, lw=0.5); s.circ(fx + 5 + i * 29, y + 28.5, 1.6, ['r', 'x'][i], None)
    s.line(fx, y + 37, fx + 24, y + 37, 'm', 0.4); s.text(fx + 28, y + 38.2, 'or', 3.4, 'd', anchor='c'); s.line(fx + 32, y + 37, fx + fw, y + 37, 'm', 0.4)
    fieldl(s, fx, y + 41, fw, 7, filled=0.5)
    fieldl(s, fx, y + 55, fw, 7, focus=True)
    s.bar(fx + fw - 20, y + 65.5, 20, 'a', 1.5)
    s.btn(fx, y + 70, fw, 7.5)
    s.bar(fx + 10, y + 82, 36, 'd', 1.5)

@T('Sign-up', 'registration · create account', 'Short account form with password rules, terms consent, and SSO shortcuts.',
   'centered card · social buttons · text fields · password strength meter · inline validation · terms checkbox · primary button')
def _(s):
    x, y, w, h = browser(s, fill='l')
    s.circ(x + 78, y + 6, 2.6, 'a', None)
    cx, cw = x + 46, 64
    s.shadow(cx, y + 11, cw, 78, 3, 1); s.rect(cx, y + 11, cw, 78, 'w', None, r=3)
    fx = cx + 6; fw = cw - 12
    s.bar(fx + 6, y + 16, 40, 'x', 3.6)
    s.rect(fx, y + 23, fw, 6.5, 'w', 'd', r=1.4, lw=0.5); s.circ(fx + 5, y + 26.2, 1.6, 'r', None); s.bar(fx + 14, y + 25.4, 28, 'k', 1.6)
    fieldl(s, fx, y + 33, fw, 6, filled=0.4)
    fieldl(s, fx, y + 45, fw, 6, filled=0.6)
    yy = fieldl(s, fx, y + 57, fw, 6, focus=True)
    for k in range(4): s.rect(fx + k * (fw / 4), yy + 1.6, fw / 4 - 1, 1.4, 'g' if k < 3 else 'm', None, r=0.7)
    s.check(fx + 1.4, yy + 5.6, 0.9, 'g', 0.5); s.bar(fx + 4, yy + 5, 24, 'g', 1.3)
    s.rect(fx, yy + 8.4, 3, 3, 'a', None, r=0.5); s.bar(fx + 4.6, yy + 9.2, 34, 'd', 1.4)
    s.btn(fx, yy + 13, fw, 6.5)

@T('Onboarding flow', 'welcome carousel · intro screens', 'A few swipeable intro screens explaining value, then a get-started CTA.',
   'carousel (full-screen slides) · illustration · headline + body · page dots · skip link · primary button')
def _(s):
    for i in range(3):
        px = 8 + i * 50
        x, y, w, h = phone(s, px, 4, 42, 92)
        if i == 0: s.bar(x + w - 10, y + 1, 7, 'd', 1.6)
        s.rect(x + 5, y + 6, w - 10, 34, ['al', 'pl', 'gl'][i], None, r=4)
        s.circ(x + w / 2, y + 23, 9, 'w', None, alpha=0.8); s.rect(x + w / 2 - 4, y + 19, 8, 8, ['a', 'p', 'g'][i], None, r=2)
        s.bar(x + 6, y + 46, w - 12, 'x', 3.4); s.bar(x + 10, y + 52, w - 20, 'x', 3.4)
        para(s, x + 6, y + 59, w - 12, 2, 3.2)
        for k in range(3): s.circ(x + w / 2 - 4 + k * 4, y + 70, 1, 'a' if k == i else 'm', None)
        if i == 2: s.btn(x + 5, y + 75, w - 10, 7)
        else: s.btn(x + 5, y + 75, w - 10, 7, kind='soft')

@T('Setup wizard', 'multi-step form · stepper flow', 'Long setup split into ordered steps with progress and back/next.',
   'vertical stepper · step header · form fields · radio cards · back + continue buttons · progress bar')
def _(s):
    x, y, w, h = browser(s)
    s.circ(x + 8, y + 5, 2.4, 'k', None); s.bar(x + w - 26, y + 4, 20, 'd', 1.6)
    s.rect(x, y + 10, w, 1.4, 'l', None, r=0); s.rect(x, y + 10, w * 0.5, 1.4, 'a', None, r=0)
    s.rect(x, y + 11.4, 42, 80, 'l', None, r=0)
    for i in range(5):
        sy = y + 18 + i * 14
        done = i < 2; cur = i == 2
        if i < 4: s.line(x + 10, sy + 3, x + 10, sy + 11, 'a' if done else 'm', 0.8)
        s.circ(x + 10, sy, 3, 'a' if done else 'w', None if done else ('a' if cur else 'm'), 0.9)
        if done: s.check(x + 10, sy + 0.2, 1.3, 'w', 0.7)
        if cur: s.text(x + 10, sy + 1.3, '3', 3.6, 'a', 'Inter-Bold', 'c')
        s.bar(x + 16, sy - 2, 18, 'x' if cur else ('k' if done else 'd'), 1.8); s.bar(x + 16, sy + 1.6, 14, 'm', 1.3)
    fx = x + 54; fw = 90
    s.bar(fx, y + 18, 50, 'x', 4); s.bar(fx, y + 25, 70, 'd', 1.6)
    for i in range(3):
        sel = i == 0
        s.rect(fx + i * 31, y + 31, 28, 22, 'al' if sel else 'w', 'a' if sel else 'm', r=2, lw=0.8 if sel else 0.4)
        s.rect(fx + i * 31 + 3, y + 34, 6, 6, 'w' if sel else 'l', None, r=1.4); s.bar(fx + i * 31 + 3, y + 43, 18, 'k', 1.7); s.bar(fx + i * 31 + 3, y + 47, 14, 'd', 1.3)
    fieldl(s, fx, y + 58, fw, 7)
    s.line(x + 42, y + 78, x + w, y + 78, 'l', 0.5)
    s.btn(fx, y + 81, 20, 7, kind='outline'); s.btn(fx + fw - 26, y + 81, 26, 7)

@T('Two-factor verification', '2FA · OTP screen · verify code', 'Focused screen asking for a one-time code sent by app, SMS, or email.',
   'centered card · icon · OTP input (6 boxes) · verify button · resend link with countdown · other-method link')
def _(s):
    x, y, w, h = browser(s, fill='l')
    cx, cw = x + 38, 80
    s.shadow(cx, y + 10, cw, 72, 3, 1); s.rect(cx, y + 10, cw, 72, 'w', None, r=3)
    s.circ(cx + cw / 2, y + 22, 6, 'al', None); s.rect(cx + cw / 2 - 2.6, y + 18.6, 5.2, 7.4, None, 'a', r=1, lw=0.7)
    s.bar(cx + 18, y + 32, 44, 'x', 3.6); s.bar(cx + 14, y + 38.5, 52, 'd', 1.6)
    for i in range(6):
        bx = cx + 8 + i * 11 + (3 if i >= 3 else 0)
        cur = i == 4
        s.rect(bx, y + 45, 8.6, 11, 'w', 'a' if cur else 'd', r=1.5, lw=1 if cur else 0.5)
        if i < 4: s.text(bx + 4.3, y + 52.6, '5821'[i], 5.4, 'x', 'Inter-SemiBold', 'c')
        if cur: s.line(bx + 4.3, y + 48, bx + 4.3, y + 53, 'a', 0.5)
    s.btn(cx + 8, y + 61, cw - 16, 7)
    s.bar(cx + 20, y + 73, 26, 'd', 1.5); s.bar(cx + 48, y + 73, 12, 'a', 1.5)

@T('Password reset', 'forgot password · magic link sent', 'Two short screens: request a reset link, then "check your email".',
   'centered card · email field · primary button · back to sign-in link · confirmation state with icon · resend link')
def _(s):
    x, y, w, h = browser(s, fill='l')
    for i in range(2):
        cx = x + 10 + i * 72; cw = 64
        s.shadow(cx, y + 14, cw, 64, 3, 1); s.rect(cx, y + 14, cw, 64, 'w', None, r=3)
        if i == 0:
            s.bar(cx + 6, y + 21, 40, 'x', 3.6); para(s, cx + 6, y + 28, 50, 2, 3.2, 'd', 1.5)
            fieldl(s, cx + 6, y + 37, cw - 12, 7, filled=0.5)
            s.btn(cx + 6, y + 52, cw - 12, 7); s.chev(cx + 18, y + 67, 'left', 1, 'a', 0.5); s.bar(cx + 21, y + 66.2, 26, 'a', 1.5)
        else:
            s.circ(cx + cw / 2, y + 28, 7, 'gl', None); s.rect(cx + cw / 2 - 4, y + 25.4, 8, 5.6, None, 'g', r=0.8, lw=0.7)
            s.pline([(cx + cw / 2 - 4, y + 25.6), (cx + cw / 2, y + 28.6), (cx + cw / 2 + 4, y + 25.6)], c='g', lw=0.6)
            s.bar(cx + 12, y + 40, 40, 'x', 3.6); para(s, cx + 8, y + 47, 48, 2, 3.2, 'd', 1.5)
            s.btn(cx + 6, y + 57, cw - 12, 7, kind='outline'); s.bar(cx + 18, y + 69, 28, 'a', 1.5)
    s.arrow(x + 75, y + 46, x + 81, y + 46, 'd', 0.6, 1.4)

@T('Modal flow', 'dialog flow · create-in-modal', 'A short task done in a stacked dialog without leaving the page.',
   'modal (dialog) over scrim · step indicator · form fields · footer with cancel + primary · toast on success')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 26, 6, 1)
    s.bar(sx + 6, y + 5, 30, 'x', 3); table(s, sx + 6, y + 14, w - 38, 8, rh=8)
    scrim(s, x, y, w, 91, 0.42)
    dx, dy, dw, dh = x + 36, y + 10, 84, 70
    dialog(s, dx, dy, dw, dh)
    s.bar(dx + 6, dy + 6, 36, 'x', 3.2); s.xm(dx + dw - 7, dy + 7.4, 1.4, 'k', 0.6)
    for k in range(3): s.rect(dx + 6 + k * 9, dy + 12.5, 7, 1.6, 'a' if k < 2 else 'm', None, r=0.8)
    fieldl(s, dx + 6, dy + 19, dw - 12, 6.5, filled=0.4)
    fieldl(s, dx + 6, dy + 32, (dw - 16) / 2, 6.5); fieldl(s, dx + 10 + (dw - 16) / 2, dy + 32, (dw - 16) / 2, 6.5)
    fieldl(s, dx + 6, dy + 45, dw - 12, 6.5)
    s.line(dx, dy + 58, dx + dw, dy + 58, 'l', 0.5)
    s.btn(dx + dw - 50, dy + 61, 20, 6.5, kind='outline'); s.btn(dx + dw - 27, dy + 61, 21, 6.5)

@T('One-question form', 'conversational form · Typeform-style survey', 'One large question per screen, keyboard-driven, with a progress bar.',
   'progress bar · question number · large heading · choice list with key hints (A, B, C) · OK button + Enter hint')
def _(s):
    x, y, w, h = browser(s)
    s.rect(x, y, w, 1.6, 'l', None, r=0); s.rect(x, y, w * 0.4, 1.6, 'a', None, r=0)
    qx = x + 30
    s.text(qx, y + 22, '3 →', 4.6, 'a', 'Inter-Bold'); s.bar(qx + 10, y + 18, 80, 'x', 4.6)
    s.bar(qx + 10, y + 26, 50, 'd', 1.8)
    for i in range(4):
        sel = i == 1
        s.rect(qx + 10, y + 33 + i * 10, 64, 8, 'al' if sel else 'w', 'a' if sel else 'am', r=1.5, lw=0.8 if sel else 0.5)
        s.rect(qx + 12, y + 34.6 + i * 10, 4.8, 4.8, 'a' if sel else 'w', 'a', r=0.8, lw=0.5)
        s.text(qx + 14.4, y + 38.2 + i * 10, 'ABCD'[i], 3.4, 'w' if sel else 'a', 'Inter-Bold', 'c')
        s.bar(qx + 20, y + 36 + i * 10, 26 + (i * 7) % 14, 'a' if sel else 'k', 1.8)
        if sel: s.check(qx + 68, y + 37 + i * 10, 1.4, 'a', 0.7)
    s.btn(qx + 10, y + 76, 16, 7, 'OK', size=4); s.bar(qx + 30, y + 78.6, 22, 'd', 1.5)
    for i in range(2): s.rect(x + w - 22 + i * 9, y + 82, 8, 6, 'a', None, r=1); s.chev(x + w - 18 + i * 9, y + 85, 'up' if i == 0 else 'down', 1, 'w', 0.5)

@T('Getting-started checklist', 'onboarding checklist · setup guide', 'Dashboard card listing first tasks with progress toward a set-up account.',
   'progress ring · checklist items (done / to do) · inline CTA per task · dismiss button')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 26, 6, 0)
    mx = sx + 8; mw = w - 26 - 16
    s.bar(mx, y + 5, 40, 'x', 3.6)
    s.rect(mx, y + 13, mw, 72, 'w', 'm', r=2.5, lw=0.5)
    s.circ(mx + 11, y + 23, 6, None, 'l', 2); s.arc(mx + 11, y + 23, 6, 90, -216, 'a', 2)
    s.text(mx + 11, y + 24.4, '3/5', 3.4, 'x', 'Inter-Bold', 'c')
    s.bar(mx + 22, y + 19, 50, 'x', 3); s.bar(mx + 22, y + 25, 40, 'd', 1.6); s.xm(mx + mw - 6, y + 19, 1.2, 'd', 0.6)
    for i in range(5):
        ry = y + 34 + i * 10
        done = i < 3
        s.line(mx + 4, ry - 1.4, mx + mw - 4, ry - 1.4, 'l', 0.4)
        if done: s.circ(mx + 9, ry + 3.4, 2.6, 'g', None); s.check(mx + 9, ry + 3.6, 1.2, 'w', 0.6)
        else: s.circ(mx + 9, ry + 3.4, 2.6, 'w', 'd', 0.6)
        s.bar(mx + 15, ry + 1.4, 40 - i * 3, 'd' if done else 'x', 1.8)
        if done: s.line(mx + 15, ry + 2.3, mx + 55 - i * 3, ry + 2.3, 'd', 0.3)
        else: s.bar(mx + 15, ry + 5, 50, 'm', 1.4); s.btn(mx + mw - 22, ry + 0.6, 18, 5.6, kind='primary' if i == 3 else 'outline')

# ================= 8. SYSTEM PAGES =================
section('System & Edge Pages', 'What users see when something is missing, broken, locked, or loading.')

@T('404 page', 'not found · missing page', 'Friendly "page not found" with search and links back to safety.',
   'large status code · illustration · short explanation · search bar · primary button (go home) · helpful links')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.text(x + 78, y + 32, '404', 26, 'al', 'Inter-ExtraBold', 'c')
    s.circ(x + 78, y + 22, 6, 'w', 'a', 0.9); s.circ(x + 76, y + 21, 0.7, 'a', None); s.circ(x + 80, y + 21, 0.7, 'a', None); s.arc(x + 78, y + 26.5, 2.4, 20, 140, 'a', 0.7)
    s.bar(x + 50, y + 40, 56, 'x', 4); s.bar(x + 44, y + 47, 68, 'd', 1.8)
    s.rect(x + 46, y + 53, 64, 7, 'w', 'd', r=3.5, lw=0.5); s.search(x + 51, y + 56.5, 1.2, 'd', 0.5)
    s.btn(x + 58, y + 64, 40, 7)
    for i in range(3): s.bar(x + 50 + i * 20, y + 76, 14, 'a', 1.5)

@T('Error page', '500 · something went wrong · crash screen', 'Apology for a server or app failure with retry and status link.',
   'error icon · status code · plain-language message · retry button · status page link · error ID (copyable)')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.circ(x + 78, y + 20, 10, 'rl', None)
    s.pline([(x + 78, y + 13.6), (x + 85, y + 25.4), (x + 71, y + 25.4)], c='r', lw=1, close=True); s.text(x + 78, y + 24.2, '!', 5, 'r', 'Inter-Bold', 'c')
    s.text(x + 78, y + 38, 'Error 500', 4, 'r', 'Inter-Bold', 'c')
    s.bar(x + 46, y + 42, 64, 'x', 4); s.bar(x + 40, y + 49, 76, 'd', 1.8); s.bar(x + 52, y + 53, 52, 'd', 1.8)
    s.btn(x + 54, y + 59, 22, 7, 'Retry', size=3.8); s.btn(x + 79, y + 59, 24, 7, kind='outline')
    s.rect(x + 54, y + 72, 48, 6, 'l', None, r=1.4); s.text(x + 57, y + 76.2, 'ID: 7f3a-91c2', 3.4, 'k', 'Mono')

@T('Empty page', 'zero state · first-run page', 'A real screen with no data yet that teaches what goes here and how to start.',
   'app shell · empty state (illustration, headline, body) · primary CTA · import / docs link')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 26, 6, 2)
    s.bar(sx + 6, y + 5, 30, 'x', 3.2); s.btn(x + w - 26, y + 4, 22, 6.5, kind='outline')
    mx = sx + (w - 26) / 2
    s.rect(sx + 6, y + 16, w - 38, 70, None, 'm', r=3, dash=1, lw=0.5)
    s.rect(mx - 14, y + 26, 28, 20, 'al', None, r=3)
    for i in range(3): s.rect(mx - 10, y + 30 + i * 5, 20 - i * 5, 2.6, 'w' if i == 0 else 'am', None, r=1.3)
    s.circ(mx + 13, y + 27, 4.6, 'a', None); s.plus(mx + 13, y + 27, 2, 'w', 0.8)
    s.bar(mx - 26, y + 52, 52, 'x', 3.8); s.bar(mx - 32, y + 59, 64, 'd', 1.6); s.bar(mx - 22, y + 63, 44, 'd', 1.6)
    s.btn(mx - 26, y + 69, 30, 7); s.bar(mx + 8, y + 71.6, 18, 'a', 1.6)

@T('Splash screen', 'launch screen · loading screen', 'Brief branded screen while the app boots, ideally under a second.',
   'centered logo · brand color background · spinner or progress bar · version / tagline (optional)')
def _(s):
    for i, (f, l) in enumerate((('a', 'w'), ('w', 'a'))):
        x, y, w, h = phone(s, 36 + i * 48, 4, 40, 92)
        s.rect(x - 0.1, y - 7, w + 0.2, h + 7, f, None, r=5)
        s.rect(x + w / 2 - 7, y + 30, 14, 14, l, None, r=4)
        s.circ(x + w / 2, y + 37, 3.4, f, None)
        if i == 0: s.bar(x + w / 2 - 10, y + 50, 20, '#C7D2FE', 1.8); s.circ(x + w / 2, y + 70, 3, None, '#818CF8', 0.9); s.arc(x + w / 2, y + 70, 3, 90, -100, 'w', 0.9)
        else: s.bar(x + w / 2 - 10, y + 50, 20, 'x', 2.2); s.rect(x + 8, y + 70, w - 16, 1.4, 'l', None, r=0.7); s.rect(x + 8, y + 70, (w - 16) * 0.6, 1.4, 'a', None, r=0.7)

@T('Offline page', 'no connection · offline mode', 'Explains the connection is down, shows cached content, and retries.',
   'banner (offline) · illustration · retry button · cached content (stale badge) · auto-reconnect indicator')
def _(s):
    x, y, w, h = browser(s)
    s.rect(x, y, w, 7, 'x', None, r=0); s.circ(x + 6, y + 3.5, 1.2, 'y', None); s.bar(x + 10, y + 2.6, 50, 'w', 1.8); s.bar(x + w - 20, y + 2.6, 14, '#A5A8FB', 1.8)
    y += 7
    cx = x + 78
    for i, r in enumerate((11, 7.6, 4.2)): s.arc(cx, y + 26, r, 40, 100, 'd', 1.3)
    s.circ(cx, y + 26, 1.4, 'd', None); s.line(cx - 12, y + 12, cx + 12, y + 30, 'r', 1.1)
    s.bar(cx - 26, y + 36, 52, 'x', 3.8); s.bar(cx - 32, y + 43, 64, 'd', 1.6)
    s.btn(cx - 14, y + 49, 28, 7, 'Retry', size=3.8)
    for i in range(3):
        s.rect(x + 12 + i * 46, y + 62, 42, 22, 'w', 'm', r=2, lw=0.4, alpha=0.6); s.img(x + 14 + i * 46, y + 64, 12, 12, 'l', None, r=1)
        s.bar(x + 29 + i * 46, y + 66, 20, 'd', 1.6); s.rect(x + 29 + i * 46, y + 71, 12, 3.4, 'yl', None, r=1.7)

@T('Access denied', '403 · permission required · locked page', 'Explains you lack access and offers to request it or switch account.',
   'lock icon · message with current account · request access button · switch account link · contact admin')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    cx = x + 78
    s.circ(cx, y + 20, 10, 'yl', None); s.rect(cx - 4.4, y + 19, 8.8, 7, 'y', None, r=1.2); s.arc(cx, y + 19, 3, 0, 180, 'y', 1.1)
    s.bar(cx - 30, y + 36, 60, 'x', 4); s.bar(cx - 36, y + 43, 72, 'd', 1.6)
    s.rect(cx - 28, y + 49, 56, 10, 'l', None, r=2); s.avatar(cx - 22, y + 54, 2.8); s.bar(cx - 17, y + 52.2, 30, 'k', 1.6); s.bar(cx - 17, y + 55.6, 20, 'd', 1.3)
    s.btn(cx - 28, y + 63, 30, 7); s.btn(cx + 4, y + 63, 24, 7, kind='outline')

@T('Maintenance page', 'scheduled downtime · we\'ll be right back', 'Planned-downtime notice with expected return time and status link.',
   'illustration · headline · ETA / countdown · status page link · social / support links · subscribe for updates')
def _(s):
    x, y, w, h = browser(s, fill='yl')
    cx = x + 78
    s.circ(cx, y + 22, 11, 'w', None)
    s.line(cx - 6, y + 28, cx + 5, y + 17, 'k', 2.2); s.circ(cx + 5.5, y + 16.5, 3, None, 'k', 1.4); s.circ(cx - 6, y + 28, 1.2, 'k', None)
    s.bar(cx - 34, y + 39, 68, 'x', 4.4); s.bar(cx - 30, y + 47, 60, 'k', 1.8)
    for i, v in enumerate(('01', '24', '36')):
        bx = cx - 26 + i * 18
        s.rect(bx, y + 53, 16, 13, 'w', None, r=2); s.text(bx + 8, y + 61.4, v, 6, 'x', 'Inter-Bold', 'c'); s.bar(bx + 4, y + 67.6, 8, 'y', 1.4)
    s.bar(cx - 16, y + 76, 32, 'a', 1.6)

@T('Status page', 'system status · uptime page', 'Public health of each service, uptime history, and incident updates.',
   'overall status banner · component list · status dots · uptime bars (90 days) · incident timeline · subscribe')
def _(s):
    x, y, w, h = browser(s)
    s.circ(x + 8, y + 5.6, 2.4, 'k', None); s.btn(x + w - 30, y + 2.6, 24, 6, kind='outline')
    y += 11
    s.rect(x + 8, y, w - 16, 10, 'g', None, r=2); s.check(x + 14, y + 5, 1.8, 'w', 0.9); s.bar(x + 20, y + 4, 50, 'w', 2.2)
    y += 14
    for r in range(4):
        ry = y + r * 13
        st = ['g', 'g', 'y', 'g'][r]
        s.bar(x + 8, ry, 30, 'k', 1.8); s.circ(x + w - 12, ry + 1, 1.5, st, None); s.bar(x + w - 34, ry + 0.2, 18, st, 1.5)
        for k in range(45):
            bad = (r == 2 and k in (38, 39, 43)) or (r == 0 and k == 12)
            s.rect(x + 8 + k * 3.1, ry + 4, 2.2, 5, ('r' if r == 2 and k == 39 else 'y') if bad else 'gl', None, r=0.4)
    y += 52
    s.bar(x + 8, y, 30, 'k', 2)
    s.line(x + 10, y + 5, x + 10, y + 13, 'm', 0.5); s.circ(x + 10, y + 5.4, 1.2, 'y', None)
    s.bar(x + 14, y + 4.4, 60, 'x', 1.6); s.bar(x + 14, y + 8, 80, 'd', 1.4)

@T('Paywall', 'upgrade gate · premium lock · plan limit', 'Blocks a premium feature with a preview, benefits, and upgrade path.',
   'blurred or locked preview · modal / overlay card · benefits list (check icons) · price · upgrade button · "maybe later" link')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 26, 6, 3)
    chart(s, sx + 6, y + 6, 58, 40, 'line'); chart(s, sx + 68, y + 6, 56, 40, 'bar'); table(s, sx + 6, y + 50, 118, 5)
    s.rect(sx, y, w - 26, 91, 'w', None, r=0, alpha=0.72)
    dx, dy, dw, dh = x + 52, y + 12, 72, 68
    dialog(s, dx, dy, dw, dh)
    s.circ(dx + dw / 2, dy + 10, 5, 'al', None); s.text(dx + dw / 2, dy + 11.6, '✦', 4.4, 'a', 'Inter-Bold', 'c')
    s.bar(dx + 12, dy + 19, 48, 'x', 3.6); s.bar(dx + 16, dy + 25, 40, 'd', 1.5)
    for i in range(3): s.check(dx + 9, dy + 32.4 + i * 6, 1.3, 'g', 0.7); s.bar(dx + 13, dy + 31.6 + i * 6, 40 - i * 6, 'k', 1.6)
    s.bar(dx + 8, dy + 51, 22, 'x', 3)
    s.btn(dx + 8, dy + 56, dw - 16, 7); s.bar(dx + 26, dy + 66, 20, 'd', 1.3)
