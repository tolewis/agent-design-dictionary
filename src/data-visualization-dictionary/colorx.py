import math, colorsys
def _hex(r, g, b):
    c = lambda v: max(0, min(255, round(v * 255)))
    return '#%02X%02X%02X' % (c(r), c(g), c(b))
def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, l / 100, s / 100); return _hex(r, g, b)
def _lin2srgb(x):
    return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
def _oklch_rgb(L, C, h):
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, bb
def oklch(L, C, h):
    # reduce chroma until in gamut
    c = C
    while c > 0:
        r, g, b = _oklch_rgb(L, c, h)
        if all(-0.001 <= v <= 1.001 for v in (r, g, b)): break
        c -= 0.005
    r, g, b = _oklch_rgb(L, max(c, 0), h)
    return _hex(_lin2srgb(max(0, min(1, r))), _lin2srgb(max(0, min(1, g))), _lin2srgb(max(0, min(1, b))))
SCALE_L = {50: .97, 100: .935, 200: .885, 300: .81, 400: .71, 500: .62, 600: .545, 700: .47, 800: .4, 900: .345, 950: .26}
SCALE_C = {50: .02, 100: .04, 200: .07, 300: .11, 400: .16, 500: .2, 600: .2, 700: .18, 800: .15, 900: .12, 950: .09}
def scale(h, step, cmul=1.0):
    return oklch(SCALE_L[step], SCALE_C[step] * cmul, h)
def mix(a, b, t):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
def lum(hx):
    v = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
