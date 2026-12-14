from kit import *
from pat1 import section, T

# ================= 4. COMMERCE =================
section('Commerce', 'Browsing, choosing, paying, and tracking: the shopping funnel.')

@T('Storefront home', 'shop homepage · e-commerce home', 'Promo hero, category tiles, and product rails that invite browsing.',
   'announcement bar · navbar with search + cart · promo hero · category tiles · product carousel')
def _(s):
    x, y, w, h = browser(s)
    s.rect(x, y, w, 4.6, 'x', None, r=0); s.bar(x + 58, y + 1.4, 40, '#9CA3AF', 1.6); y += 4.6
    s.circ(x + 6, y + 5, 2.2, 'k', None); s.rect(x + 40, y + 2, 70, 6, 'l', None, r=3); s.search(x + 44, y + 5, 1.2, 'd', 0.5)
    s.rect(x + w - 14, y + 2.4, 5, 5, None, 'k', r=1, lw=0.6); s.circ(x + w - 8.6, y + 2.6, 1.6, 'a', None)
    y += 10; s.line(x, y, x + w, y, 'l', 0.5)
    for i in range(6): s.bar(x + 22 + i * 20, y + 2.4, 12, 'k', 1.6)
    y += 7
    s.rect(x + 6, y, w - 12, 25, 'yl', None, r=2); s.bar(x + 12, y + 5, 50, 'x', 4.4); s.bar(x + 12, y + 12, 36, 'k', 2); s.btn(x + 12, y + 16.5, 22, 6)
    s.img(x + 90, y + 2.5, 54, 20, 'w', None)
    y += 28
    for i in range(5):
        s.circ(x + 20 + i * 30, y + 6, 6, ['al', 'pl', 'gl', 'l', 'yl'][i], None); s.bar(x + 14 + i * 30, y + 14, 12, 'k', 1.6)
    y += 19
    s.bar(x + 6, y, 30, 'x', 2.4)
    for i in range(5):
        cx = x + 6 + i * 29.6; s.rect(cx, y + 4.5, 26.6, 19, 'w', 'm', r=2, lw=0.4); s.img(cx + 1.5, y + 6, 23.6, 10, 'l', None, r=1.2); s.bar(cx + 2.5, y + 18.4, 12, 'k', 1.5); s.bar(cx + 17, y + 18.4, 7, 'a', 1.5)

@T('Product listing page', 'PLP · category page · catalog', 'Grid of products with filters, sort, and result count.',
   'breadcrumbs · filter sidebar · checkbox facets · price slider · swatches · sort select · product cards · pagination')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=4, cta=False)
    s.bar(x + 6, y + 3.6, 30, 'd', 1.4); s.bar(x + 6, y + 7.6, 34, 'x', 3.4)
    s.rect(x + w - 30, y + 6, 24, 6, 'w', 'd', r=1.2, lw=0.5); s.chev(x + w - 9.5, y + 9, 'down', 1, 'k', 0.5)
    y += 16
    for g in range(3):
        gy = y + g * 22
        s.bar(x + 6, gy, 16, 'k', 1.8)
        if g == 1:
            s.rect(x + 6, gy + 6, 30, 1.6, 'm', None, r=0.8); s.rect(x + 12, gy + 6, 16, 1.6, 'a', None, r=0.8)
            s.circ(x + 12, gy + 6.8, 1.8, 'w', 'a', 0.6); s.circ(x + 28, gy + 6.8, 1.8, 'w', 'a', 0.6)
        elif g == 2:
            for k in range(5): s.circ(x + 8 + k * 6, gy + 6.6, 2.1, ['x', 'r', 'a', 'g', 'y'][k], 'a' if k == 2 else None, 0.6)
        else:
            for j in range(3):
                on = j == 0
                s.rect(x + 6, gy + 4 + j * 4.6, 3, 3, 'a' if on else 'w', None if on else 'd', r=0.6, lw=0.4); s.bar(x + 11, gy + 4.6 + j * 4.6, 18 - j * 3, 'd', 1.5)
    for i in range(8):
        cx = x + 44 + (i % 4) * 27.5; cy = y + (i // 4) * 38
        s.rect(cx, cy, 25, 35, 'w', 'm', r=2, lw=0.4)
        s.img(cx + 1.5, cy + 1.5, 22, 20, 'l', None, r=1.5)
        s.bar(cx + 2, cy + 24, 18, 'k', 1.6); s.bar(cx + 2, cy + 27.6, 10, 'd', 1.3); s.bar(cx + 2, cy + 31, 9, 'a', 1.8)
        if i == 1: s.rect(cx + 3, cy + 3, 8, 3.4, 'r', None, r=1.7)

@T('Product detail page', 'PDP · item page', 'Gallery, price, options, and a prominent add-to-cart with details below.',
   'image gallery + thumbnails · price · rating stars · variant selector (swatches, size chips) · quantity stepper · sticky buy box · tabs')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=4, cta=False)
    s.bar(x + 6, y + 3.4, 40, 'd', 1.4)
    for i in range(4): s.rect(x + 6, y + 8 + i * 13, 10, 11, 'l', 'a' if i == 0 else None, r=1, lw=0.7)
    s.img(x + 19, y + 8, 64, 62, 'l', None)
    for i in range(4): s.circ(x + 45 + i * 4, y + 66, 0.9, 'a' if i == 0 else 'm', None)
    bx = x + 90
    s.bar(bx, y + 9, 34, 'd', 1.6); s.bar(bx, y + 13, 56, 'x', 4)
    for i in range(5): s.text(bx + i * 4, y + 23, '★', 4, 'y' if i < 4 else 'm', 'Inter-Bold')
    s.bar(bx + 22, y + 20.4, 12, 'd', 1.4)
    s.bar(bx, y + 27, 22, 'x', 4.4)
    s.bar(bx, y + 35, 14, 'k', 1.6)
    for k in range(4): s.circ(bx + 3 + k * 7, y + 41.4, 2.6, ['x', 'am', 'pl', 'gl'][k], 'a' if k == 1 else None, 0.7)
    for k in range(5): s.rect(bx + k * 11, y + 47, 9, 6, 'x' if k == 2 else 'w', None if k == 2 else 'm', r=1.2, lw=0.4)
    s.rect(bx, y + 57, 18, 7, 'w', 'd', r=1.2, lw=0.5); s.bar(bx + 7.5, y + 59.8, 3, 'k', 1.4)
    s.btn(bx + 21, y + 57, 41, 7)
    for i in range(3): s.bar(bx + i * 18, y + 70, 12, 'a' if i == 0 else 'd', 1.8)
    s.line(bx, y + 74, bx + 62, y + 74, 'm', 0.4); para(s, bx, y + 77, 60, 2, 3.2)

@T('Cart page', 'shopping cart · basket', 'Line items with quantity and remove controls beside an order summary.',
   'line items list · thumbnail · quantity stepper · remove link · promo code input · order summary card · checkout button')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=4, cta=False)
    s.bar(x + 8, y + 5, 30, 'x', 4)
    for i in range(3):
        ry = y + 14 + i * 21
        s.img(x + 8, ry, 18, 17, 'l', None, r=1.5)
        s.bar(x + 30, ry + 2, 36, 'k', 2); s.bar(x + 30, ry + 6.6, 20, 'd', 1.6)
        s.rect(x + 30, ry + 10.5, 18, 5.6, 'w', 'd', r=1, lw=0.5); s.bar(x + 37.6, ry + 12.6, 3, 'k', 1.4)
        s.bar(x + 52, ry + 12.4, 10, 'a', 1.4)
        s.bar(x + 84, ry + 2, 12, 'x', 2.2)
        s.line(x + 8, ry + 19.5, x + 98, ry + 19.5, 'l', 0.5)
    sx = x + 106
    s.rect(sx, y + 14, 44, 64, 'l', None, r=2.5)
    s.bar(sx + 4, y + 18, 24, 'x', 2.6)
    for i in range(3): s.bar(sx + 4, y + 26 + i * 5.5, 14, 'd', 1.6); s.bar(sx + 30, y + 26 + i * 5.5, 10, 'k', 1.6)
    s.rect(sx + 4, y + 43, 24, 6, 'w', 'd', r=1, lw=0.4); s.btn(sx + 30, y + 43, 10, 6, kind='outline')
    s.line(sx + 4, y + 53, sx + 40, y + 53, 'm', 0.5); s.bar(sx + 4, y + 56, 12, 'x', 2.4); s.bar(sx + 28, y + 56, 12, 'x', 2.4)
    s.btn(sx + 4, y + 64, 36, 8)

@T('Checkout', 'checkout flow · payment page', 'Focused form for shipping, delivery, and payment beside an order recap.',
   'stepper · form sections · address autocomplete · radio cards (delivery) · card input · order summary · pay button')
def _(s):
    x, y, w, h = browser(s)
    s.circ(x + 8, y + 5, 2.2, 'k', None); s.rect(x + w - 16, y + 3, 8, 4, None, 'g', r=0.8, lw=0.5)
    y += 10; s.line(x, y, x + w, y, 'l', 0.5)
    for i in range(3):
        cx = x + 14 + i * 26; s.circ(cx, y + 6, 2.4, 'a' if i < 2 else 'w', None if i < 2 else 'd', 0.6)
        s.bar(cx + 4, y + 5.2, 12, 'a' if i == 1 else 'd', 1.6)
    fx = x + 10; fw = 82
    y += 13
    s.bar(fx, y, 30, 'x', 2.6)
    fieldl(s, fx, y + 5, fw, 6, filled=0.5)
    fieldl(s, fx, y + 17, fw * 0.48, 6); fieldl(s, fx + fw * 0.52, y + 17, fw * 0.48, 6)
    s.bar(fx, y + 31, 30, 'x', 2.6)
    for i in range(2):
        sel = i == 0
        s.rect(fx + i * 42, y + 36, 40, 10, 'al' if sel else 'w', 'a' if sel else 'm', r=1.5, lw=0.8 if sel else 0.4)
        s.circ(fx + i * 42 + 4.5, y + 41, 1.8, 'w', 'a' if sel else 'd', 0.6)
        if sel: s.circ(fx + 4.5, y + 41, 0.9, 'a', None)
        s.bar(fx + i * 42 + 9, y + 39, 16, 'k', 1.6); s.bar(fx + i * 42 + 9, y + 42.6, 10, 'd', 1.3)
    s.bar(fx, y + 50, 30, 'x', 2.6)
    s.rect(fx, y + 55, fw, 7, 'w', 'd', r=1.2, lw=0.5); s.rect(fx + 3, y + 56.8, 6, 3.6, 'a', None, r=0.6); s.bar(fx + 12, y + 57.8, 30, 'k', 1.5)
    sx = x + 102
    s.rect(sx, y - 3, 48, 68, 'l', None, r=2.5)
    for i in range(2): s.img(sx + 4, y + 2 + i * 13, 10, 10, 'w', None, r=1); s.bar(sx + 17, y + 4 + i * 13, 18, 'k', 1.6); s.bar(sx + 38, y + 4 + i * 13, 6, 'k', 1.6)
    s.line(sx + 4, y + 29, sx + 44, y + 29, 'm', 0.4)
    for i in range(3): s.bar(sx + 4, y + 33 + i * 5, 14, 'd', 1.5); s.bar(sx + 34, y + 33 + i * 5, 10, 'k', 1.5)
    s.btn(sx + 4, y + 54, 40, 7.5)

@T('Order confirmation', 'thank-you page · receipt', 'Success message with order number, summary, and next steps.',
   'success icon · order number · summary card · delivery estimate · secondary CTA (continue shopping)')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=0, cta=False)
    s.circ(x + 78, y + 13, 7, 'gl', None); s.circ(x + 78, y + 13, 4.6, 'g', None); s.check(x + 78, y + 13.2, 2.2, 'w', 1)
    s.bar(x + 50, y + 24, 56, 'x', 4.2); s.bar(x + 56, y + 31, 44, 'd', 1.8)
    s.rect(x + 40, y + 38, 76, 31, 'w', 'm', r=2.5, lw=0.5)
    s.bar(x + 44, y + 42, 24, 'k', 2); s.text(x + 112, y + 44, '#10482', 3.8, 'a', 'Mono', 'r')
    for i in range(2): s.img(x + 44, y + 48 + i * 11, 9, 9, 'l', None, r=1); s.bar(x + 56, y + 50 + i * 11, 30, 'k', 1.6); s.bar(x + 100, y + 50 + i * 11, 12, 'k', 1.6)
    s.btn(x + 52, y + 72, 26, 6.5); s.btn(x + 80, y + 72, 26, 6.5, kind='outline')

@T('Order tracking', 'shipment status · delivery tracker', 'Live progress of an order through shipping steps, often with a map.',
   'progress stepper (horizontal) · status timeline · map · carrier + tracking number · ETA badge')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    s.bar(x + 8, y + 5, 40, 'x', 3.6); s.rect(x + 54, y + 4.4, 22, 5, 'gl', None, r=2.5); s.bar(x + 57, y + 5.8, 16, 'g', 1.6)
    py = y + 18
    s.line(x + 16, py, x + 140, py, 'm', 1.2); s.line(x + 16, py, x + 98, py, 'a', 1.2)
    for i in range(4):
        cx = x + 16 + i * 41.3
        done = i < 2; cur = i == 2
        s.circ(cx, py, 3.2, 'a' if done else 'w', None if done else ('a' if cur else 'm'), 1)
        if done: s.check(cx, py + 0.2, 1.4, 'w', 0.7)
        if cur: s.circ(cx, py, 1.4, 'a', None)
        s.bar(cx - 8, py + 6, 16, 'k' if i <= 2 else 'd', 1.6)
    my = y + 32
    s.rect(x + 8, my, 84, 52, '#E8F0E8', None, r=2)
    s.pline([(x + 8, my + 30), (x + 40, my + 24), (x + 60, my + 40), (x + 92, my + 30)], c='w', lw=2.4)
    s.pline([(x + 30, my + 8), (x + 44, my + 26), (x + 70, my + 20)], c='w', lw=1.6)
    s.pline([(x + 18, my + 40), (x + 40, my + 30), (x + 58, my + 32), (x + 76, my + 14)], c='a', lw=1, dash=1.2)
    s.circ(x + 58, my + 32, 3, 'a', 'w', 0.8); s.circ(x + 76, my + 14, 2, 'r', 'w', 0.6)
    s.line(x + 100, my, x + 100, my + 50, 'm', 0.6)
    for i in range(4):
        ry = my + 2 + i * 12
        s.circ(x + 100, ry + 1, 1.6, 'a' if i == 0 else 'w', None if i == 0 else 'd', 0.5)
        s.bar(x + 105, ry, 32, 'k' if i == 0 else 'd', 1.8); s.bar(x + 105, ry + 3.6, 20, 'm', 1.4)

@T('Comparison page', 'compare table · vs page', 'Products or plans as columns, features as rows, differences highlighted.',
   'sticky header row · comparison table · check / cross icons · highlighted column · CTA per column')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, cta=False)
    s.bar(x + 50, y + 4, 56, 'x', 3.6)
    tx, ty = x + 8, y + 12
    cw = [46, 32, 32, 32]
    s.rect(tx + 46 + 32, ty - 1, 32, 76, 'al', None, r=2)
    for j in range(3):
        cx = tx + 46 + j * 32
        s.img(cx + 9, ty + 1, 14, 10, 'w' if j == 1 else 'l', None, r=1); s.bar(cx + 6, ty + 13.5, 20, 'k', 1.8); s.btn(cx + 6, ty + 17, 20, 4.6, kind='primary' if j == 1 else 'outline')
    for r in range(7):
        ry = ty + 25 + r * 7
        s.line(tx, ry, tx + 142, ry, 'l', 0.4); s.bar(tx + 2, ry + 2.6, 28 - (r * 5) % 12, 'k', 1.6)
        for j in range(3):
            cx = tx + 46 + j * 32 + 16
            ok = (r + j) % 3 != 2 or j == 1
            if ok: s.check(cx, ry + 3.6, 1.6, 'g', 0.8)
            else: s.xm(cx, ry + 3.6, 1.1, 'd', 0.6)

@T('Booking page', 'reservation · listing detail', 'Listing details with a date-range picker and price breakdown card.',
   'photo grid · amenities list · map · date range picker · guest stepper · sticky reserve card · reviews')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=0, cta=False)
    s.rect(x + 50, y - 8, 56, 6, 'w', 'd', r=3, lw=0.4)
    s.bar(x + 6, y + 3.4, 60, 'x', 3.4)
    s.img(x + 6, y + 10, 70, 38, 'l', None, r=2)
    for i in range(4): s.img(x + 78 + (i % 2) * 36, y + 10 + (i // 2) * 19.5, 34, 18.5, ['al', 'pl', 'gl', 'yl'][i], None, r=2)
    s.bar(x + 6, y + 53, 50, 'k', 2.4); s.bar(x + 6, y + 58, 34, 'd', 1.6)
    for i in range(4): s.rect(x + 6 + (i % 2) * 34, y + 64 + (i // 2) * 6, 3, 3, None, 'k', r=0.5, lw=0.4); s.bar(x + 11 + (i % 2) * 34, y + 64.5 + (i // 2) * 6, 20, 'd', 1.5)
    cx = x + 96
    s.shadow(cx, y + 52, 54, 38, 3, 2); s.rect(cx, y + 52, 54, 38, 'w', 'm', r=2.5, lw=0.4)
    s.bar(cx + 4, y + 56, 16, 'x', 2.8); s.bar(cx + 22, y + 56.6, 10, 'd', 1.6)
    s.rect(cx + 4, y + 62, 46, 8, 'w', 'd', r=1.2, lw=0.5); s.line(cx + 27, y + 62, cx + 27, y + 70, 'd', 0.4)
    s.bar(cx + 6, y + 65, 12, 'k', 1.4); s.bar(cx + 29, y + 65, 12, 'k', 1.4)
    s.btn(cx + 4, y + 73, 46, 7)
    s.bar(cx + 4, y + 83.5, 20, 'd', 1.4); s.bar(cx + 38, y + 83.5, 12, 'k', 1.4)

# ================= 5. COMMUNICATION & SOCIAL =================
section('Communication & Social', 'Screens for messaging, conversation, and community.')

@T('Email inbox', 'three-pane inbox · mail client', 'Folders, a message list, and a reading pane side by side.',
   'side nav (folders + counts) · search bar · message list (unread bold) · reading pane · toolbar (archive, reply) · compose button')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 30, 91, 'l', None, r=0)
    s.btn(x + 4, y + 4, 22, 6.5, 'Compose', size=3.4)
    for i in range(6):
        if i == 0: s.rect(x + 2, y + 13.6 + i * 6.4, 26, 5.4, 'al', None, r=2.7)
        s.rect(x + 5, y + 15 + i * 6.4, 2.6, 2.6, None, 'a' if i == 0 else 'd', r=0.4, lw=0.4); s.bar(x + 10, y + 15.4 + i * 6.4, 10, 'a' if i == 0 else 'd', 1.5)
        if i == 0: s.bar(x + 22, y + 15.4, 4, 'a', 1.5)
    lx = x + 30
    s.line(lx, y, lx, 98, 'm', 0.5)
    s.rect(lx + 3, y + 3, 50, 6, 'l', None, r=3); s.search(lx + 7, y + 6, 1.2, 'd', 0.5)
    rows(s, lx, y + 12, 56, 7, 11, avatar=True, sel=1, unread=(0, 1, 3))
    rx = lx + 57
    s.line(rx, y, rx, 98, 'm', 0.5)
    for i in range(5): s.rect(rx + 4 + i * 8, y + 3, 5, 5, None, 'k', r=0.8, lw=0.5)
    s.bar(rx + 4, y + 13, 50, 'x', 3.4)
    s.avatar(rx + 7, y + 22, 3, 'pl'); s.bar(rx + 12, y + 20, 24, 'k', 1.8); s.bar(rx + 12, y + 23.6, 16, 'd', 1.4); s.bar(rx + 52, y + 20, 10, 'd', 1.4)
    para(s, rx + 4, y + 31, 60, 6, 3.6)
    s.rect(rx + 4, y + 58, 60, 24, 'w', 'm', r=2, lw=0.5); s.bar(rx + 7, y + 62, 30, 'm', 1.6); s.btn(rx + 50, y + 75, 12, 4.6)

@T('Chat', 'messenger · DM · team chat', 'Conversation list beside a thread of message bubbles and a composer.',
   'conversation list · avatar + presence · message bubbles · timestamp · typing indicator · composer (input + attach + send)')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 46, 91, 'l', None, r=0); s.line(x + 46, y, x + 46, 98, 'm', 0.5)
    s.bar(x + 4, y + 4, 20, 'x', 2.6); s.rect(x + 4, y + 9, 38, 5.4, 'w', None, r=2.7)
    rows(s, x, y + 17, 46, 7, 10.4, sel=0, unread=(2,))
    cx = x + 46; cw = w - 46
    s.avatar(cx + 6, y + 6, 3); s.circ(cx + 8.2, y + 8.2, 1, 'g', 'w', 0.4); s.bar(cx + 11, y + 3.6, 22, 'x', 2); s.bar(cx + 11, y + 7.4, 12, 'g', 1.4)
    s.line(cx, y + 12, x + w, y + 12, 'l', 0.5)
    msgs = [(0, 40, 2), (1, 52, 1), (1, 30, 1), (0, 56, 2), (1, 36, 1)]
    my = y + 16
    for side, bw, ln in msgs:
        bh = 4 + ln * 3.4
        bx = cx + 6 if side == 0 else x + w - 6 - bw
        s.rect(bx, my, bw, bh, 'l' if side == 0 else 'a', None, r=3)
        for k in range(ln): s.bar(bx + 3, my + 2.4 + k * 3.4, bw - 8 - k * 8, 'd' if side == 0 else '#C7D2FE', 1.5)
        my += bh + 3
    s.rect(cx + 6, my, 14, 6, 'l', None, r=3)
    for k in range(3): s.circ(cx + 9.6 + k * 3.4, my + 3, 0.8, 'd', None)
    s.rect(cx + 4, 98 - 11, cw - 8, 8, 'w', 'd', r=4, lw=0.5); s.plus(cx + 9, 98 - 7, 1.4, 'k', 0.6); s.bar(cx + 14, 98 - 7.8, 30, 'm', 1.6)
    s.circ(x + w - 9, 98 - 7, 2.6, 'a', None)

@T('AI chat assistant', 'chatbot · copilot · LLM chat', 'Prompt box and streaming answers, with history and suggested prompts.',
   'conversation history sidebar · message stream · code block · suggestion chips · prompt composer (attach, model select, send)')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 34, 91, 'l', None, r=0); s.line(x + 34, y, x + 34, 98, 'm', 0.5)
    s.rect(x + 4, y + 4, 26, 6, 'w', 'm', r=1.5, lw=0.4); s.plus(x + 8, y + 7, 1.2, 'k', 0.5); s.bar(x + 11, y + 6.2, 14, 'k', 1.5)
    for g in range(2):
        s.bar(x + 4, y + 15 + g * 34, 10, 'd', 1.3)
        for i in range(4):
            if g == 0 and i == 0: s.rect(x + 2, y + 18.4, 30, 5.4, 'm', None, r=1.2)
            s.bar(x + 5, y + 20 + g * 34 + i * 6.4, 22 - (i * 5) % 9, 'k' if (g, i) == (0, 0) else 'd', 1.5)
    cx = x + 34; mx = cx + 16; mw = w - 34 - 32
    s.bar(cx + 4, y + 3.6, 18, 'k', 1.8); s.chev(cx + 25, y + 4.6, 'down', 1, 'k', 0.5)
    s.rect(mx + mw - 46, y + 10, 46, 8, 'l', None, r=4); s.bar(mx + mw - 42, y + 13.2, 36, 'k', 1.6)
    s.circ(mx + 2.5, y + 24, 2.6, 'a', None); s.text(mx + 2.5, y + 25.3, '✦', 3, 'w', 'Inter-Bold', 'c')
    para(s, mx + 8, y + 22, mw - 8, 3, 3.6, 'k')
    s.rect(mx + 8, y + 34, mw - 8, 16, 'x', None, r=2)
    for i in range(3): s.bar(mx + 11, y + 37.6 + i * 3.6, [30, 44, 22][i], ['#A5A8FB', '#86EFAC', '#D1D5DB'][i], 1.5)
    para(s, mx + 8, y + 54, mw - 8, 2, 3.6, 'k')
    for i, l in enumerate((26, 30, 22)): s.rect(mx + 8 + sum((26, 30, 22)[:i]) + i * 3, y + 64, l, 6, 'w', 'm', r=3, lw=0.4); s.bar(mx + 11 + sum((26, 30, 22)[:i]) + i * 3, y + 66.2, l - 6, 'd', 1.5)
    s.shadow(mx, y + 74, mw, 14, 4, 1); s.rect(mx, y + 74, mw, 14, 'w', 'd', r=4, lw=0.5)
    s.bar(mx + 4, y + 77.4, 40, 'm', 1.6); s.plus(mx + 5, y + 84.2, 1.3, 'k', 0.5); s.rect(mx + 10, y + 82.4, 16, 3.6, 'l', None, r=1.8)
    s.circ(mx + mw - 5, y + 84, 2.8, 'a', None); s.arrow(mx + mw - 5, y + 85.4, mx + mw - 5, y + 82.4, 'w', 0.5, 1)

@T('Social feed', 'timeline · activity stream · news feed', 'Endless column of posts with media and reactions, plus side rails.',
   'navigation rail · composer · post card (avatar, media, actions) · infinite scroll · trends sidebar · follow suggestions')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 26, 91, 'w', None, r=0); s.line(x + 26, y, x + 26, 98, 'l', 0.5)
    for i in range(6):
        s.rect(x + 5, y + 6 + i * 9, 3.6, 3.6, None, 'x' if i == 0 else 'k', r=0.6, lw=0.6); s.bar(x + 11, y + 6.8 + i * 9, 10, 'x' if i == 0 else 'd', 1.8)
    s.btn(x + 4, y + 62, 18, 6)
    fx = x + 30; fw = 82
    s.avatar(fx + 4, y + 6, 3); s.bar(fx + 10, y + 5, 40, 'm', 1.8); s.btn(fx + fw - 16, y + 9, 14, 5)
    s.line(fx - 4, y + 16, fx + fw + 4, y + 16, 'l', 0.5)
    py = y + 19
    for p in range(2):
        s.avatar(fx + 4, py + 3, 3, ['pl', 'gl'][p]); s.bar(fx + 10, py + 1, 18, 'x', 1.8); s.bar(fx + 30, py + 1, 12, 'd', 1.6)
        para(s, fx + 10, py + 5.4, 70, 2, 3.4, 'k', 1.6)
        hh = 30 if p == 0 else 0
        if hh: s.img(fx + 10, py + 13, 70, hh, 'al', None, r=2)
        ay = py + 15 + hh
        for k in range(4): s.circ(fx + 12 + k * 18, ay, 1.4, None, 'd', 0.5); s.bar(fx + 15 + k * 18, ay - 0.7, 5, 'd', 1.4)
        s.line(fx - 4, ay + 4, fx + fw + 4, ay + 4, 'l', 0.5)
        py = ay + 7
    rx = x + 118
    s.line(rx - 2, y, rx - 2, 98, 'l', 0.5)
    s.rect(rx, y + 3, 36, 6, 'l', None, r=3)
    s.rect(rx, y + 13, 36, 36, 'l', None, r=2.5); s.bar(rx + 3, y + 16, 16, 'x', 2)
    for i in range(4): s.bar(rx + 3, y + 22 + i * 6.4, 24 - i * 3, 'k', 1.6); s.bar(rx + 3, y + 24.8 + i * 6.4, 12, 'd', 1.2)
    s.rect(rx, y + 53, 36, 30, 'l', None, r=2.5)
    for i in range(3): s.avatar(rx + 5, y + 60 + i * 8, 2.6); s.bar(rx + 10, y + 59 + i * 8, 12, 'k', 1.5); s.rect(rx + 26, y + 58 + i * 8, 8, 3.8, 'x', None, r=1.9)

@T('Thread view', 'post detail · comments page', 'One post at the top with nested replies and a reply box below.',
   'post card · reply composer · threaded comments · vote buttons · sort select · show-more link')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    cx = x + 26; cw = 104
    s.avatar(cx + 4, y + 6, 3.2); s.bar(cx + 10, y + 4, 22, 'x', 1.8); s.bar(cx + 10, y + 7.6, 14, 'd', 1.4)
    s.bar(cx, y + 13, 70, 'x', 3.2); para(s, cx, y + 19, cw, 2, 3.4, 'k', 1.6)
    for k in range(3): s.rect(cx + k * 16, y + 27, 13, 4.6, 'l', None, r=2.3)
    s.rect(cx, y + 35, cw, 9, 'w', 'd', r=2, lw=0.5); s.bar(cx + 3, y + 38.4, 30, 'm', 1.6); s.btn(cx + cw - 16, y + 37, 13, 5)
    s.bar(cx, y + 48, 22, 'k', 1.6)
    cy = y + 53
    for lv, n in ((0, 2), (1, 2), (2, 1), (0, 2)):
        ix = cx + lv * 10
        if lv: s.line(ix - 6, cy - 3, ix - 6, cy + 7, 'm', 0.6)
        s.avatar(ix + 3, cy + 2, 2.4, ['am', 'pl', 'gl', 'yl'][lv]); s.bar(ix + 8, cy, 16, 'k', 1.6)
        for k in range(n - 1): s.bar(ix + 8, cy + 3.6 + k * 3.2, cw - lv * 10 - 14, 'd', 1.4)
        s.bar(ix + 8, cy + 3.6 + (n - 1) * 3.2, 20, 'a', 1.2)
        cy += 6 + n * 3.6
    s.bar(cx + 10, cy, 30, 'a', 1.6)

@T('Forum', 'community board · discussion list', 'Categories and topic rows with reply counts and last activity.',
   'category list · topic table (title, replies, views, last post) · pinned badge · tag chips · new topic button')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3)
    s.rect(x, y, 34, 98 - y, 'l', None, r=0)
    for i in range(7):
        if i == 0: s.rect(x + 2, y + 3.6, 30, 5.4, 'w', None, r=1.2)
        s.circ(x + 6, y + 6.4 + i * 7, 1.4, ['a', 'g', 'p', 'y', 'r', 'k', 'd'][i], None); s.bar(x + 10, y + 5.6 + i * 7, 16, 'k' if i == 0 else 'd', 1.6)
    tx = x + 40; tw = w - 46
    for i, l in enumerate((10, 8, 8)): s.bar(tx + i * 14, y + 4, l, 'a' if i == 0 else 'd', 1.8)
    s.btn(tx + tw - 24, y + 2.4, 24, 6)
    s.rect(tx, y + 11, tw, 6, 'l', None, r=0)
    for i, (xx, l) in enumerate(((3, 16), (74, 10), (90, 8), (100, 12))): s.bar(tx + xx, y + 13.2, l, 'k', 1.5)
    for r in range(7):
        ry = y + 17 + r * 9.6
        s.line(tx, ry + 9.6, tx + tw, ry + 9.6, 'l', 0.4)
        if r == 0: s.rect(tx + 3, ry + 2, 9, 3, 'yl', None, r=1.5)
        s.bar(tx + (14 if r == 0 else 3), ry + 2.2, 40 - (r * 7) % 16, 'x', 1.8)
        s.rect(tx + 3, ry + 5.8, 10, 2.6, ['al', 'gl', 'pl'][r % 3], None, r=1.3); s.bar(tx + 15, ry + 6, 14, 'd', 1.2)
        s.bar(tx + 76, ry + 3.4, 5, 'k', 1.6); s.bar(tx + 91, ry + 3.4, 6, 'd', 1.6)
        s.avatar(tx + 103, ry + 4.4, 2.2, ['am', 'pl', 'gl', 'yl'][r % 4])

@T('Video call', 'meeting room · conference view', 'Grid of participant tiles with a control bar and optional side panel.',
   'participant grid (speaker highlight) · name labels · control bar (mute, camera, share, leave) · chat / people side panel')
def _(s):
    x, y, w, h = browser(s, url=False, fill='x')
    s.rect(x, y, w, 91, 'x', None, r=0)
    gx, gw = x + 4, 108
    for i in range(4):
        tx = gx + (i % 2) * 54.5; ty = y + 4 + (i // 2) * 34
        s.rect(tx, ty, 52, 32, '#374151', 'a' if i == 0 else None, r=2, lw=1)
        avatar_big(s, tx + 26, ty + 15, 7, ['am', 'pl', 'gl', 'yl'][i])
        s.rect(tx + 2, ty + 26, 18, 4, 'x', None, r=1, alpha=0.7); s.bar(tx + 4, ty + 27.2, 12, 'w', 1.4)
        if i == 2: s.circ(tx + 47, ty + 5, 2.4, 'r', None)
    by = y + 77
    for i in range(5):
        cx = x + 34 + i * 12
        s.circ(cx, by + 6, 4.4, 'r' if i == 4 else '#4B5563', None)
        if i < 4: s.rect(cx - 1.6, by + 4.4, 3.2, 3.2, None, 'w', r=0.6, lw=0.5)
        else: s.rect(cx - 2.2, by + 5.4, 4.4, 1.4, 'w', None, r=0.7)
    s.rect(x + 116, y, 40, 91, '#1F2937', None, r=0); s.line(x + 116, y, x + 116, 98, '#374151', 0.5)
    s.bar(x + 120, y + 5, 16, 'w', 2)
    for i in range(4):
        my = y + 13 + i * 13
        s.avatar(x + 123, my + 2, 2.2, ['am', 'pl', 'gl', 'yl'][i]); s.bar(x + 127, my + 1, 12, '#9CA3AF', 1.4); s.bar(x + 127, my + 4.4, 24, '#4B5563', 1.4)
    s.rect(x + 119, y + 80, 34, 7, '#374151', None, r=3.5)

@T('Contacts directory', 'people list · team directory', 'Searchable alphabetical list of people with a profile detail pane.',
   'search bar · alphabet index (A–Z) · grouped list with avatars · detail pane · action buttons (message, call, email)')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x + 4, y + 3, 58, 6, 'l', None, r=3); s.search(x + 8, y + 6, 1.2, 'd', 0.5)
    yy = y + 12
    for g, n in enumerate((3, 2, 3)):
        s.text(x + 5, yy + 3, 'ABC'[g], 3.6, 'a', 'Inter-Bold'); yy += 5
        rows(s, x + 2, yy, 62, n, 8.6, sel=1 if g == 0 else None, meta=False, c=['am', 'pl', 'gl'][g])
        yy += n * 8.6 + 1.6
    for i in range(14): s.text(x + 68, y + 6 + i * 6.2, 'ABCDEFGHIJKLMN'[i], 2.8, 'a' if i == 0 else 'd', 'Inter-SemiBold', 'c')
    s.line(x + 72, y, x + 72, 98, 'm', 0.5)
    px = x + 72; pw = w - 72
    s.rect(px, y, pw, 20, 'al', None, r=0)
    avatar_big(s, px + pw / 2, y + 20, 9)
    s.bar(px + pw / 2 - 18, y + 33, 36, 'x', 3.2); s.bar(px + pw / 2 - 12, y + 39, 24, 'd', 1.6)
    for i in range(3):
        cx = px + pw / 2 - 18 + i * 18; s.circ(cx, y + 48, 4, 'a' if i == 0 else 'l', None)
        s.rect(cx - 1.4, y + 46.6, 2.8, 2.8, None, 'w' if i == 0 else 'k', r=0.5, lw=0.5)
    for i in range(4):
        ry = y + 58 + i * 9
        s.bar(px + 8, ry, 14, 'd', 1.4); s.bar(px + 8, ry + 3.4, 40 - i * 5, 'k', 1.8); s.line(px + 8, ry + 7, px + pw - 8, ry + 7, 'l', 0.4)

@T('Composer', 'compose screen · new post · editor modal', 'Focused full-screen or modal editor for writing one message or post.',
   'modal or full-screen sheet · recipient chips · subject field · rich text toolbar · attachments · send / schedule split button')
def _(s):
    x, y, w, h = browser(s, url=False)
    rows(s, x, y, w, 9, 10, avatar=True)
    scrim(s, x, y, w, 91, 0.4)
    dx, dy, dw, dh = x + 26, y + 6, 104, 80
    dialog(s, dx, dy, dw, dh)
    s.bar(dx + 5, dy + 4.6, 30, 'x', 2.6); s.xm(dx + dw - 6, dy + 5.6, 1.4, 'k', 0.7)
    s.line(dx, dy + 10, dx + dw, dy + 10, 'l', 0.5)
    s.bar(dx + 5, dy + 13.6, 6, 'd', 1.6)
    for i, l in enumerate((18, 22)): s.rect(dx + 14 + i * 24, dy + 12.4, l, 4.6, 'al', None, r=2.3); s.bar(dx + 17 + i * 24, dy + 13.8, l - 8, 'a', 1.4)
    s.line(dx + 5, dy + 19.4, dx + dw - 5, dy + 19.4, 'l', 0.4); s.bar(dx + 5, dy + 22.4, 40, 'k', 1.8); s.line(dx + 5, dy + 26.6, dx + dw - 5, dy + 26.6, 'l', 0.4)
    para(s, dx + 5, dy + 31, dw - 10, 5, 3.6, 'm')
    s.rect(dx + 5, dy + 52, 36, 9, 'l', None, r=1.5); s.rect(dx + 8, dy + 54.4, 4, 4.4, 'rl', None, r=0.6); s.bar(dx + 15, dy + 55.6, 20, 'k', 1.5)
    s.line(dx, dy + 66, dx + dw, dy + 66, 'l', 0.5)
    for i in range(5): s.rect(dx + 5 + i * 7, dy + 70, 4, 4, None, 'k', r=0.6, lw=0.5)
    s.rect(dx + dw - 30, dy + 68.6, 25, 7, 'a', None, r=1.6); s.line(dx + dw - 11, dy + 69.6, dx + dw - 11, dy + 74.6, '#A5A8FB', 0.5)
    s.bar(dx + dw - 26, dy + 71.3, 10, 'w', 1.6); s.chev(dx + dw - 8, dy + 71.8, 'down', 1, 'w', 0.5)

# ================= 6. DATA & ADMIN =================
section('Data & Admin', 'Internal tools for managing records, people, money, and systems.')

@T('Admin table', 'CRUD list · resource index · back office', 'Searchable, filterable table of records with bulk actions and pagination.',
   'page header + primary button · toolbar (search, filters, column toggle) · data grid · row checkboxes · bulk action bar · pagination')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 26, 7, 2, dark=True)
    mx = sx + 6; mw = w - 26 - 12
    s.bar(mx, y + 5, 30, 'x', 3.4); s.btn(mx + mw - 22, y + 3.6, 22, 6.5, '+ Add', size=3.6)
    s.rect(mx, y + 14, 40, 6, 'w', 'd', r=1.2, lw=0.5); s.search(mx + 4, y + 17, 1.2, 'd', 0.5)
    for i in range(3): s.rect(mx + 44 + i * 18, y + 14, 16, 6, 'w', 'm', r=3, dash=0.6 if i == 2 else None, lw=0.5)
    s.rect(mx, y + 23, mw, 7, 'x', None, r=1.5); s.bar(mx + 4, y + 25.6, 16, 'w', 1.6); s.bar(mx + 30, y + 25.6, 14, '#A5A8FB', 1.6); s.bar(mx + 50, y + 25.6, 14, '#FCA5A5', 1.6)
    s.rect(mx, y + 32, mw, 46.2, 'w', 'm', r=1.5, lw=0.4)
    table(s, mx, y + 32, mw, 6, cols=(0.3, 0.26, 0.2, 0.24), rh=6.6, sel=1, check=True, status=2)
    s.bar(mx, y + 82.5, 24, 'd', 1.5)
    for i in range(4): s.rect(mx + mw - 30 + i * 7.6, y + 81, 6, 5, 'a' if i == 1 else 'w', None if i == 1 else 'm', r=1, lw=0.4)

@T('Record detail', 'detail page · CRM record · entity page', 'One record\'s header, fields, related lists, and activity history.',
   'breadcrumbs · record header · status badge · tabs · description list · related table · activity timeline')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 22, 7, 1)
    mx = sx + 6
    s.bar(mx, y + 3.6, 30, 'd', 1.4)
    s.rect(mx - 0, y + 8, 82, 15, 'w', None, r=0)
    s.rect(mx, y + 9, 12, 12, 'al', None, r=2); s.bar(mx + 15, y + 10, 34, 'x', 3.4); s.rect(mx + 15, y + 16, 14, 3.8, 'gl', None, r=1.9)
    s.btn(mx + 58, y + 11, 20, 6, kind='outline')
    for i in range(4): s.bar(mx + i * 18, y + 27, 12, 'a' if i == 0 else 'd', 1.8)
    s.line(mx, y + 31, mx + 82, y + 31, 'm', 0.4); s.line(mx, y + 31, mx + 13, y + 31, 'a', 1)
    for i in range(8):
        fx = mx + (i % 2) * 42; fy = y + 35 + (i // 2) * 9
        s.bar(fx, fy, 14, 'd', 1.3); s.bar(fx, fy + 3.4, 28 - (i * 5) % 12, 'k', 1.8)
    s.bar(mx, y + 74, 24, 'k', 1.8)
    table(s, mx, y + 78, 82, 2, cols=(0.4, 0.3, 0.3), rh=5.4)
    ax = x + 116
    s.rect(ax, y, 40, 91, 'l', None, r=0); s.line(ax, y, ax, 98, 'm', 0.5)
    s.bar(ax + 4, y + 5, 18, 'k', 2)
    s.line(ax + 7, y + 12, ax + 7, y + 84, 'm', 0.5)
    for i in range(6):
        ay = y + 12 + i * 12.4
        s.circ(ax + 7, ay + 1, 1.5, ['a', 'g', 'd', 'd', 'p', 'd'][i], None)
        s.bar(ax + 11, ay, 22, 'k', 1.5); s.bar(ax + 11, ay + 3.4, 14, 'd', 1.2)

@T('Analytics report', 'reports · insights · BI dashboard', 'Filterable charts and breakdown tables for exploring one metric over time.',
   'date range picker · filter chips · KPI row · line chart (vs. prior period) · breakdown table · export button')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.bar(x + 6, y + 4, 36, 'x', 3.4)
    s.rect(x + 90, y + 3, 36, 6.4, 'w', 'd', r=1.2, lw=0.5); s.bar(x + 94, y + 5.4, 22, 'k', 1.5); s.btn(x + 130, y + 3, 20, 6.4, kind='outline')
    for i, l in enumerate((22, 18, 14)): s.rect(x + 6 + sum((22, 18, 14)[:i]) + i * 3, y + 13, l, 5, 'al' if i < 2 else 'w', None if i < 2 else 'm', r=2.5, dash=0.6 if i == 2 else None, lw=0.4)
    for i in range(4):
        kx = x + 6 + i * 36.5
        s.rect(kx, y + 22, 34, 14, 'a' if i == 0 else 'w', None if i == 0 else 'm', r=2, lw=0.4)
        s.bar(kx + 3, y + 25, 12, '#C7D2FE' if i == 0 else 'd', 1.5); s.bar(kx + 3, y + 29.4, 18, 'w' if i == 0 else 'x', 3)
    cx, cy, cw, ch = x + 6, y + 40, 144, 30
    s.rect(cx, cy, cw, ch, 'w', 'm', r=2, lw=0.4)
    vals1 = [0.3, 0.4, 0.35, 0.55, 0.5, 0.65, 0.6, 0.75, 0.7, 0.85, 0.8, 0.9]
    vals2 = [0.2, 0.25, 0.3, 0.28, 0.35, 0.4, 0.38, 0.45, 0.5, 0.48, 0.55, 0.6]
    for vals, c, d in ((vals2, 'd', 1.2), (vals1, 'a', None)):
        pts = [(cx + 4 + i * (cw - 8) / 11, cy + ch - 3 - v * (ch - 8)) for i, v in enumerate(vals)]
        s.pline(pts, c=c, lw=0.9, dash=d)
    table(s, x + 6, y + 73, 144, 2, cols=(0.4, 0.2, 0.2, 0.2), rh=5.6)

@T('Map with list', 'store locator · map + results · split map view', 'Scrollable results list synced to pins on a large map.',
   'search bar · filter chips · results list (cards) · map with pins / clusters · selected pin popover · "search this area" button')
def _(s):
    x, y, w, h = browser(s, url=False)
    lx, lw = x, 56
    s.rect(lx + 4, y + 3, lw - 8, 6, 'w', 'd', r=3, lw=0.5); s.search(lx + 8, y + 6, 1.2, 'k', 0.5)
    for i, l in enumerate((12, 14, 12)): s.rect(lx + 4 + i * 15, y + 12, l, 4.6, 'l', None, r=2.3)
    for i in range(4):
        ry = y + 20 + i * 18; sel = i == 1
        s.rect(lx + 4, ry, lw - 8, 16, 'al' if sel else 'w', 'a' if sel else 'm', r=1.6, lw=0.8 if sel else 0.4)
        s.img(lx + 6, ry + 2, 12, 12, 'l', None, r=1); s.bar(lx + 21, ry + 3, 22, 'k', 1.8); s.bar(lx + 21, ry + 7, 16, 'd', 1.4)
        for k in range(4): s.text(lx + 21 + k * 3.2, ry + 13, '★', 2.8, 'y', 'Inter-Bold')
    mx = x + lw; mw = w - lw
    s.rect(mx, y, mw, 91, '#E8EEE6', None, r=0)
    s.pline([(mx, y + 60), (mx + 40, y + 50), (mx + 60, y + 70), (mx + mw, y + 58)], c='w', lw=3)
    s.pline([(mx + 30, y), (mx + 44, y + 40), (mx + 36, y + 91)], c='w', lw=2)
    s.pline([(mx + 60, y), (mx + 80, y + 30), (mx + mw, y + 34)], c='w', lw=1.6)
    s.rect(mx + 70, y + 66, 24, 18, '#CFE3F5', None, r=6)
    pins = [(mx + 20, y + 30), (mx + 56, y + 22), (mx + 74, y + 48), (mx + 36, y + 70)]
    for i, (px, py) in enumerate(pins):
        sel = i == 1
        s.circ(px, py, 3.2 if sel else 2.4, 'a' if sel else 'x', 'w', 0.6)
    s.circ(mx + 86, y + 20, 4, 'am', 'w', 0.6); s.text(mx + 86, y + 21.3, '12', 3.4, 'a', 'Inter-Bold', 'c')
    s.shadow(mx + 42, y + 4, 30, 13, 2, 1); s.rect(mx + 42, y + 4, 30, 13, 'w', None, r=2); s.bar(mx + 45, y + 7, 18, 'k', 1.6); s.bar(mx + 45, y + 11, 12, 'd', 1.3)
    s.rect(mx + mw / 2 - 16, y + 80, 32, 6, 'w', None, r=3); s.bar(mx + mw / 2 - 11, y + 82.2, 22, 'k', 1.4)
    for i in range(2): s.rect(mx + mw - 9, y + 6 + i * 6, 6, 6, 'w', 'm', r=1, lw=0.4)

@T('Log viewer', 'monitoring console · observability · events stream', 'Dense, filterable, time-ordered event rows with a detail drawer.',
   'query bar · time range picker · histogram · log table (monospace) · level badges · live tail toggle · detail drawer (JSON)')
def _(s):
    x, y, w, h = browser(s, url=False, fill='x')
    s.rect(x, y, w, 91, '#111827', None, r=0)
    s.rect(x + 4, y + 3, 96, 7, '#1F2937', '#374151', r=1.5, lw=0.4); s.text(x + 7, y + 7.8, 'service:api AND level:error', 3.6, '#A5A8FB', 'Mono')
    s.rect(x + 104, y + 3, 24, 7, '#1F2937', None, r=1.5); s.rect(x + 132, y + 3, 20, 7, 'a', None, r=1.5)
    for i in range(36):
        v = [3, 5, 4, 6, 8, 5, 4, 3, 7, 9, 6, 5, 4, 3, 5, 6, 12, 14, 8, 6, 5, 4, 6, 5, 7, 6, 5, 4, 3, 5, 4, 6, 5, 4, 7, 6][i]
        s.rect(x + 5 + i * 4, y + 26 - v, 3, v, 'r' if v > 10 else '#4B5563', None, r=0.4)
    for r in range(9):
        ry = y + 30 + r * 7.2
        if r == 3: s.rect(x, ry, 100, 7.2, '#1F2937', None, r=0)
        lv = ['g', 'g', 'y', 'r', 'g', 'g', 'r', 'g', 'y'][r]
        s.bar(x + 4, ry + 2.8, 16, '#6B7280', 1.4)
        s.rect(x + 23, ry + 2, 9, 3.2, lv, None, r=0.6, alpha=0.85)
        s.bar(x + 36, ry + 2.8, 60 - (r * 9) % 24, '#D1D5DB', 1.4)
    s.rect(x + 100, y + 30, 56, 61, '#1F2937', None, r=0); s.line(x + 100, y + 30, x + 100, 98, '#374151', 0.5)
    s.bar(x + 104, y + 34, 30, 'w', 1.8)
    for i in range(8):
        ind = 4 if 0 < i < 7 else 0
        s.bar(x + 104 + ind, y + 41 + i * 5.4, 10, '#A5A8FB', 1.4); s.bar(x + 116 + ind, y + 41 + i * 5.4, 18 - (i * 5) % 10, '#86EFAC', 1.4)

@T('Users & roles', 'team members · access management · permissions', 'Member list with role selectors, invites, and a permissions matrix.',
   'tabs · invite button · member table · role select · status badge · permissions matrix (checkbox grid)')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 24, 7, 5)
    mx = sx + 6; mw = w - 24 - 12
    s.bar(mx, y + 4, 28, 'x', 3.4); s.btn(mx + mw - 24, y + 3, 24, 6.5, 'Invite', size=3.6)
    for i in range(3): s.bar(mx + i * 18, y + 14, 12, 'a' if i == 0 else 'd', 1.8)
    s.line(mx, y + 18, mx + mw, y + 18, 'm', 0.4); s.line(mx, y + 18, mx + 13, y + 18, 'a', 1)
    for r in range(4):
        ry = y + 21 + r * 9
        s.avatar(mx + 4, ry + 4, 2.8, ['am', 'pl', 'gl', 'yl'][r]); s.bar(mx + 10, ry + 2, 24, 'k', 1.7); s.bar(mx + 10, ry + 5.4, 30, 'd', 1.3)
        s.rect(mx + 62, ry + 1.6, 26, 5.4, 'w', 'd', r=1, lw=0.4); s.bar(mx + 64.4, ry + 3.6, 12, 'k', 1.4); s.chev(mx + 85, ry + 4.2, 'down', 0.9, 'k', 0.4)
        s.rect(mx + 94, ry + 2.4, 14, 3.8, 'gl' if r != 3 else 'yl', None, r=1.9)
        s.line(mx, ry + 8.6, mx + mw, ry + 8.6, 'l', 0.4)
    gy = y + 59
    s.rect(mx, gy, mw, 30, 'l', None, r=2)
    for j in range(3): s.bar(mx + 50 + j * 24, gy + 2.4, 12, 'k', 1.5)
    for r in range(4):
        s.bar(mx + 4, gy + 8 + r * 5.6, 30 - r * 4, 'd', 1.5)
        for j in range(3):
            on = j <= (3 - r) // 1.4 or j == 0
            s.rect(mx + 54 + j * 24, gy + 7.4 + r * 5.6, 3, 3, 'a' if on else 'w', None if on else 'd', r=0.5, lw=0.4)

@T('Billing & usage', 'subscription page · plan & payment', 'Current plan, usage meters, payment method, and invoice history.',
   'plan card with upgrade button · usage progress bars · payment method row · invoices table with download · cancel link')
def _(s):
    x, y, w, h = browser(s, url=False)
    sx = sidenav(s, x, y, 91, 24, 7, 4)
    mx = sx + 6; mw = w - 24 - 12
    s.bar(mx, y + 4, 34, 'x', 3.4)
    s.rect(mx, y + 12, 58, 30, 'al', None, r=2.5)
    s.rect(mx + 4, y + 16, 12, 4, 'a', None, r=2); s.bar(mx + 4, y + 23, 26, 'x', 4); s.bar(mx + 4, y + 30, 34, 'd', 1.5)
    s.btn(mx + 4, y + 34, 22, 5.6)
    s.rect(mx + 62, y + 12, mw - 62, 30, 'w', 'm', r=2.5, lw=0.4)
    for i, (f, c) in enumerate(((0.7, 'a'), (0.92, 'y'), (0.35, 'a'))):
        uy = y + 16 + i * 8.6
        s.bar(mx + 66, uy, 18, 'k', 1.5); s.bar(mx + mw - 14, uy, 10, 'd', 1.4)
        s.rect(mx + 66, uy + 3.4, mw - 70, 2.4, 'l', None, r=1.2); s.rect(mx + 66, uy + 3.4, (mw - 70) * f, 2.4, c, None, r=1.2)
    s.rect(mx, y + 46, mw, 10, 'w', 'm', r=2, lw=0.4); s.rect(mx + 4, y + 48.6, 9, 5, 'x', None, r=1); s.bar(mx + 16, y + 49.8, 30, 'k', 1.6); s.bar(mx + mw - 14, y + 49.8, 10, 'a', 1.6)
    s.bar(mx, y + 60, 20, 'k', 1.8)
    table(s, mx, y + 64, mw, 3, cols=(0.3, 0.25, 0.25, 0.2), rh=5.8, status=2)

@T('Integrations directory', 'app marketplace · connectors', 'Searchable grid of third-party apps with connect toggles and categories.',
   'search bar · category side nav · app cards (logo, name, blurb) · connect button / connected badge · detail modal')
def _(s):
    x, y, w, h = browser(s)
    y = topnav(s, x, y, w, links=3, cta=False)
    s.bar(x + 6, y + 4, 40, 'x', 3.4); s.rect(x + 100, y + 3, 50, 6, 'w', 'd', r=3, lw=0.5); s.search(x + 104, y + 6, 1.2, 'd', 0.5)
    for i in range(7):
        if i == 0: s.rect(x + 4, y + 13, 30, 5.4, 'al', None, r=1.2)
        s.bar(x + 7, y + 14.6 + i * 7, 18 - (i % 3) * 3, 'a' if i == 0 else 'd', 1.6)
    cols = ['#F59E0B', '#10B981', '#3B82F6', '#EC4899', '#8B5CF6', '#EF4444', '#14B8A6', '#111827', '#F97316']
    for i in range(9):
        cx = x + 40 + (i % 3) * 38.5; cy = y + 11 + (i // 3) * 21.4
        s.rect(cx, cy, 36, 19.6, 'w', 'm', r=2, lw=0.4)
        s.rect(cx + 3, cy + 3, 8, 8, cols[i], None, r=2)
        s.bar(cx + 14, cy + 4, 14, 'k', 1.8); s.bar(cx + 14, cy + 7.6, 10, 'd', 1.3)
        para(s, cx + 3, cy + 12.2, 30, 1, 3, 'm', 1.4)
        if i in (1, 4): s.rect(cx + 3, cy + 14.6, 16, 3.6, 'gl', None, r=1.8); s.bar(cx + 5.4, cy + 15.6, 10, 'g', 1.4)
        else: s.rect(cx + 3, cy + 14.6, 16, 3.6, 'w', 'd', r=1.8, lw=0.4); s.bar(cx + 5.4, cy + 15.6, 10, 'k', 1.4)

@T('Query editor', 'SQL editor · data explorer · notebook', 'Code editor for queries above a results grid, with a schema browser.',
   'schema tree (tables, columns) · tabbed code editor · run button · results data grid · chart / table toggle · saved queries')
def _(s):
    x, y, w, h = browser(s, url=False)
    s.rect(x, y, 32, 91, 'l', None, r=0); s.line(x + 32, y, x + 32, 98, 'm', 0.5)
    s.bar(x + 4, y + 4, 14, 'k', 1.8)
    for i in range(10):
        lv = 0 if i in (0, 5) else 1
        s.chev(x + 5, y + 11.6 + i * 6, 'down' if i == 0 else 'right', 0.9, 'k', 0.4) if lv == 0 else None
        s.rect(x + 8 + lv * 3, y + 10.6 + i * 6, 2.6, 2.4, 'am' if lv == 0 else 'l', None if lv == 0 else 'd', r=0.4, lw=0.3)
        s.bar(x + 13 + lv * 3, y + 10.9 + i * 6, 14 - lv * 3 - (i % 3), 'k' if lv == 0 else 'd', 1.4)
    ex = x + 32
    for i in range(3):
        s.rect(ex + i * 24, y, 24, 7, 'w' if i == 0 else 'l', None, r=0); s.bar(ex + 4 + i * 24, y + 2.7, 14, 'k' if i == 0 else 'd', 1.5)
    s.line(ex, y + 7, x + w, y + 7, 'm', 0.5)
    s.btn(x + w - 22, y + 9.5, 18, 6, 'Run', size=3.4)
    s.rect(ex, y + 7, w - 32, 38, 'w', None, r=0)
    code = [('SELECT', 'a', 18), ('  name,', 'k', 14), ('  count(*)', 'k', 22), ('FROM', 'a', 18), ('  orders', 'g', 20), ('GROUP BY', 'a', 14)]
    for i, (t, c, _) in enumerate(code):
        s.text(ex + 4, y + 13 + i * 5, str(i + 1), 3.2, 'd', 'Mono'); s.text(ex + 10, y + 13 + i * 5, t, 3.6, c, 'Mono')
    s.line(ex, y + 45, x + w, y + 45, 'm', 0.5)
    for i, l in enumerate((10, 10)): s.rect(ex + 4 + i * 13, y + 48, 11, 4.6, 'al' if i == 0 else 'w', None if i == 0 else 'm', r=1, lw=0.4)
    s.bar(x + w - 34, y + 49.4, 28, 'd', 1.4)
    table(s, ex + 2, y + 55, w - 36, 5, cols=(0.4, 0.3, 0.3), rh=6.4)
