"""7 Powers (Hamilton Helmer, 2016): Power = Benefit + Barrier, the seven powers, and when each one opens.
Book explainer in the brief's look: concrete grey, black ink, safety yellow, bold grotesque type (Archivo Black).
This file swaps the engine's background, panel and chrome for that look; the render loop is unchanged.
Render: BG=/path/bg-mushrooms.jpg python3 ../course_explainer.py seven-powers-helmer.py render   (no BG = concrete texture)
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import course_explainer as ce
from course_explainer import *

META = {
    'series': 'BOOK EXPLAINER',
    'course_tag': '7 POWERS · HELMER',
    'output': 'seven-powers.mp4',
}
# hook, equation, 7 powers, twist, call to action = 60 s (refit to Dana's takes once recorded)
# Timed to Dana's voiceover (one continuous take, 2026-11-30). VO_STARTS = where each scene starts in that take (s);
# the take plays from 0:00 under the whole video. Cues below are seconds into each scene, placed where the words are spoken.
VO_STARTS = [0.0, 8.4, 20.3, 26.8, 33.0, 41.6, 49.7, 55.5, 61.3, 66.9, 79.5]; VO_END = 85.0
DUR = [b - a for a, b in zip(VO_STARTS, VO_STARTS[1:] + [VO_END])]
_P = VO_STARTS[2:9]
POWER_CUES = [(b - st, r - st) for st, (b, r) in zip(_P, [(22.06, 24.40), (28.58, 30.92), (35.22, 37.40), (47.16, 43.46),
                                                         (51.04, 53.00), (57.36, 59.42), (62.92, 65.10)])]   # (benefit, barrier)
SWITCH_TAGS = [45.16 - 41.6, 45.98 - 41.6, 46.52 - 41.6]   # TIME, MONEY, DATA as spoken

# ---------- look ----------
INK = (17, 17, 17); YEL = (255, 210, 0); GREY = (112, 112, 110); PALE = (236, 236, 233); WH = (255, 255, 255)
ce.FIT = False   # made before the TikTok safe-zone fix; a new video in this look should fit its design into ce.SAFE
ce.PX0, ce.PY0, ce.PX1, ce.PY1 = 40, 435, 984, 1485     # panel centred vertically (1050 tall)
PY0, PY1 = ce.PY0, ce.PY1
FD = ce.FD
from functools import lru_cache
@lru_cache(None)
def G(s): return ImageFont.truetype(f'{FD}/fontsource-archivo-black/files/archivo-black-latin-400-normal.woff', s)
from PIL import ImageFont

def concrete():
    rnd = random.Random(3)
    im = Image.new('L', (W // 4, H // 4)); px = im.load()
    for y in range(im.height):
        for x in range(im.width): px[x, y] = 128 + rnd.randint(-40, 40)
    big = im.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(14))
    fine = Image.effect_noise((W, H), 22).filter(ImageFilter.GaussianBlur(0.6))
    lum = Image.blend(big, fine, 0.45)
    base = Image.new('RGB', (W, H), (196, 196, 192))
    tint = Image.merge('RGB', [lum.point(lambda v: int(v * 0.32 + 150))] * 3)
    out = Image.blend(base, tint, 0.55); d = ImageDraw.Draw(out)
    for _ in range(900):  # pores
        x, y, r = rnd.randint(0, W), rnd.randint(0, H), rnd.choice([1, 1, 2, 2, 3])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 150, 146))
    for y in (700, 1300):  # formwork seams
        d.line((0, y, W, y), fill=(170, 170, 166), width=3)
    return out

def photo(path):
    # BG=/path/photo.jpg: honour EXIF rotation (phone photos), scale to cover, centre-crop to 9:16
    from PIL import ImageOps
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB'); k = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); l = (im.width - W) // 2; tp = (im.height - H) // 2
    return im.crop((l, tp, l + W, tp + H))

def build_static():
    import os
    p = os.environ.get('BG')
    base = (photo(p) if p and os.path.exists(p) else concrete()).convert('RGBA'); d = ImageDraw.Draw(base)
    d.rounded_rectangle((ce.PX0, 318, ce.PX1, 414), 18, fill=(250, 250, 248, 245), outline=INK + (255,), width=4)   # chrome strip, readable on any photo
    d.rounded_rectangle((ce.PX0 + 14, PY0 + 14, ce.PX1 + 14, PY1 + 14), 30, fill=YEL + (255,))   # hard yellow offset shadow
    d.rounded_rectangle((ce.PX0, PY0, ce.PX1, PY1), 30, fill=(250, 250, 248, 255), outline=INK + (255,), width=5)
    ce.BASE = base
ce.build_static = build_static

def chrome(d, gt, si, lt):
    T(d, (X0 - 20, 352), META['series'], M(28, 800), INK, 1, 'lm')
    T(d, (X1 + 20, 352), META['course_tag'], M(26, 800), INK, 1, 'rm')
    n = len(DUR); gap = 6; sw = (X1 - X0 + 40 - gap * (n - 1)) / n
    for i in range(n):
        x = X0 - 20 + i * (sw + gap); d.rectangle((x, 386, x + sw, 396), fill=(120, 120, 116, 150))
        f = 1 if i < si else (clamp(lt / DUR[si]) if i == si else 0)
        if f > 0: d.rectangle((x, 386, x + max(sw * f, 6), 396), fill=INK + (255,))
ce.chrome = chrome

# ---------- small helpers ----------
def tag(d, t, s, x, y, text, solid=True, size=24):
    a = prog(t, s, 0.3); f = M(size, 800); w = tw(text, f) + 28
    if a > 0:
        d.rectangle((x, y, x + w, y + 44), fill=C(YEL if solid else WH, a), outline=C(INK, a), width=3)
        T(d, (x + w / 2, y + 22), text, f, INK, a, 'mm')
    return x + w
def big(d, t, s, y, text, size=80, col=INK, hl=False):
    f = fit(G, text, X1 - X0, size); a = prog(t, s); yy = y + (1 - a) * 22
    if hl and a > 0:
        w = tw(text, f) * ease((t - s - 0.1) / 0.4); bb = f.getbbox(text)
        d.rectangle((X0 - 10, yy + bb[1] - 8, X0 + w + 10, yy + bb[3] + 8), fill=C(YEL, a))
    T(d, (X0, yy), text, f, col, a)
def star(d, cx, cy, r, col, a, pts=5, inner=0.45, rot=-math.pi / 2):
    if a <= 0: return
    P = [(cx + (r if k % 2 == 0 else r * inner) * math.cos(rot + k * math.pi / pts), cy + (r if k % 2 == 0 else r * inner) * math.sin(rot + k * math.pi / pts)) for k in range(2 * pts)]
    d.polygon(P, fill=C(col, a), outline=C(INK, a))
def gem(d, cx, cy, r, a, col=YEL):
    if a <= 0: return
    P = [(cx - r, cy - r * 0.35), (cx - r * 0.55, cy - r * 0.85), (cx + r * 0.55, cy - r * 0.85), (cx + r, cy - r * 0.35), (cx, cy + r)]
    d.polygon(P, fill=C(col, a), outline=C(INK, a), width=5)
    d.line((cx - r, cy - r * 0.35, cx + r, cy - r * 0.35), fill=C(INK, a), width=4)
    d.line((cx - r * 0.3, cy - r * 0.35, cx, cy + r, cx + r * 0.3, cy - r * 0.35), fill=C(INK, a), width=3)
def gear(d, cx, cy, r, teeth, ang, fill, a):
    if a <= 0: return
    P = []
    for k in range(teeth * 4):
        th = ang + k * 2 * math.pi / (teeth * 4); rr = r if (k % 4) in (1, 2) else r * 0.82
        P.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
    d.polygon(P, fill=C(fill, a), outline=C(INK, a), width=5)
    d.ellipse((cx - r * 0.25, cy - r * 0.25, cx + r * 0.25, cy + r * 0.25), fill=C(WH, a), outline=C(INK, a), width=5)

DY0, DY1 = 660, 1030   # diagram band in power scenes

# ---------- diagrams (t = seconds into the scene, s = start) ----------
def dg_scale(d, t):
    a = prog(t, 0.2); T(d, (X0, DY0), 'COST PER UNIT', M(22, 800), GREY, a)
    base = DY1 - 50; n = 6; bw = 96; gap = (X1 - X0 - 40 - n * bw) / (n - 1)
    d.line((X0, base, X1, base), fill=C(INK, a), width=4)
    for i in range(n):
        k = prog(t, 0.4 + i * 0.28, 0.35); h = 280 / (1 + i * 0.75); x = X0 + 20 + i * (bw + gap)
        if k > 0: d.rectangle((x, base - h * k, x + bw, base), fill=C(YEL, k), outline=C(INK, k), width=4)
    arrow(d, X0 + 320, base + 30, X1 - 10, base + 30, INK, prog(t, 1.6), 4, 14)
    T(d, (X0, base + 30), 'MORE SOLD', M(22, 800), INK, prog(t, 1.6), 'lm')

NODES = [(0.50, 0.45), (0.30, 0.30), (0.70, 0.28), (0.22, 0.65), (0.78, 0.66), (0.48, 0.85), (0.10, 0.40), (0.90, 0.42),
         (0.38, 0.08), (0.62, 0.06), (0.08, 0.88), (0.92, 0.90), (0.30, 0.95), (0.70, 0.95)]
def dg_network(d, t):
    pts = [(X0 + 30 + u * (X1 - X0 - 60), DY0 + 20 + v * (DY1 - DY0 - 60)) for u, v in NODES]
    shown = [prog(t, 0.2 + i * 0.17, 0.25) for i in range(len(pts))]
    links = 0
    for i in range(len(pts)):
        for j in range(i):
            k = min(shown[i], shown[j])
            if k > 0 and math.dist(pts[i], pts[j]) < 400:
                d.line((*pts[i], *pts[j]), fill=C(INK, k * 0.8), width=3); links += k >= 1
    for i, (x, y) in enumerate(pts):
        a = shown[i]; r = 20 if i else 26
        if a > 0: d.ellipse((x - r, y - r, x + r, y + r), fill=C(YEL if i == 0 else WH, a), outline=C(INK, a), width=4)
    people = sum(1 for k in shown if k >= 1)
    T(d, (X1, DY1 - 6), f'{people} PEOPLE · {links} LINKS', M(24, 800), INK, prog(t, 0.4), 'rs')

def dg_counter(d, t):
    a = prog(t, 0.2); y1, y2 = DY0 + 90, DY0 + 270
    for y in (y1, y2):
        for x in range(X0, X1, 40): d.line((x, y + 62, x + 22, y + 62), fill=C(GREY, a), width=3)
    jit = 4 * math.sin(t * 40) if t > 0.8 else 0
    x0 = X0 + 330 + jit
    if a > 0:
        d.rectangle((x0, y1 - 50, x0 + 250, y1 + 50), fill=C(PALE, a), outline=C(INK, a), width=4)
        T(d, (x0 + 125, y1), 'OLD MODEL', M(26, 800), INK, a, 'mm')
    T(d, (X0, y1 - 80), 'THE LEADER', M(22, 800), GREY, a)
    rise(d, t, 2.0, (x0 + 270, y1 - 20), '"copying hurts us"', S(28, 700), INK)
    k = ease((t - 0.6) / 1.6); xh = X0 + 40 + (X1 - X0 - 60) * k
    if t > 0.6:
        d.rectangle((X0, y2 - 22, xh - 40, y2 + 22), fill=C(YEL, 1), outline=C(INK, 1), width=4)
        d.polygon([(xh - 44, y2 - 48), (xh + 16, y2), (xh - 44, y2 + 48)], fill=C(YEL, 1), outline=C(INK, 1))
        for m in range(3):  # speed lines
            yy = y2 - 30 + m * 30; d.line((X0 - 0, yy, X0 + 20 * k, yy), fill=C(INK, 1), width=3)
    T(d, (X0, y2 - 80), 'THE NEWCOMER', M(22, 800), INK, prog(t, 0.6))
    T(d, (X0 + 50, y2), 'NEW MODEL', M(24, 800), INK, prog(t, 1.4), 'lm')

def dg_switch(d, t):
    cx, cy = (X0 + X1) / 2, DY0 + 230; a = prog(t, 0.2)
    drop = 60 * (1 - ease((t - 0.7) / 0.25)) if t < 0.95 else 0
    if t > 0.95 and t < 1.15: cy += 5 * math.sin((t - 0.95) * 60)   # snap shake
    if a > 0:
        d.arc((cx - 85, cy - 220 - drop, cx + 85, cy - 50 - drop), 180, 360, fill=C(INK, a), width=26)
        d.line((cx - 85 + 13, cy - 135 - drop, cx - 85 + 13, cy - 40 - drop), fill=C(INK, a), width=26)
        d.line((cx + 85 - 13, cy - 135 - drop, cx + 85 - 13, cy - 40 - drop), fill=C(INK, a), width=26)
        d.rounded_rectangle((cx - 140, cy - 60, cx + 140, cy + 130), 18, fill=C(YEL, a), outline=C(INK, a), width=6)
        d.ellipse((cx - 18, cy + 10, cx + 18, cy + 46), fill=C(INK, a)); d.rectangle((cx - 7, cy + 40, cx + 7, cy + 90), fill=C(INK, a))
    for i, (txt, x, y) in enumerate([('TIME', X0 + 40, DY0 + 60), ('MONEY', X1 - 200, DY0 + 140), ('DATA', X0 + 70, DY0 + 300)]):
        tag(d, t, SWITCH_TAGS[i], x, y, txt, solid=False)

def dg_brand(d, t):
    a = prog(t, 0.2); mid = (X0 + X1) / 2
    for side, (cx, lab, price, glow) in enumerate([(X0 + 200, 'NO NAME', '$', False), (X1 - 200, 'THE BRAND', '$$$', True)]):
        k = prog(t, 0.3 + side * 0.6)
        if glow and k > 0:
            for m in range(3):
                pr = 110 + 26 * m + 10 * math.sin(t * 5 + m)
                d.ellipse((cx - pr, DY0 + 150 - pr, cx + pr, DY0 + 150 + pr), outline=C(YEL, k * (0.9 - m * 0.25)), width=10)
        gem(d, cx, DY0 + 150, 70, k, col=WH)
        if glow: star(d, cx + 78, DY0 + 70, 40, YEL, prog(t, 1.2), inner=0.5)
        T(d, (cx, DY0 + 280), lab, M(24, 800), GREY if not glow else INK, k, 'mm')
        T(d, (cx, DY0 + 335), price, G(56), INK, prog(t, 1.0 + side * 0.6), 'mm')
    T(d, (mid, DY0 + 150), 'VS', G(40), GREY, a, 'mm')

def dg_corner(d, t):
    bx0, by0, bx1, by1 = X1 - 330, DY0 + 20, X1 - 10, DY1 - 40; a = prog(t, 0.2)
    if a > 0:
        d.rectangle((bx0, by0, bx1, by1), fill=C(PALE, a))
        for (x1, y1, x2, y2) in [(bx0, by0, bx1, by0), (bx1, by0, bx1, by1), (bx0, by1, bx1, by1), (bx0, by0, bx0, by1)]:
            d.line((x1, y1, x2, y2), fill=C(INK, a), width=16)
    gem(d, (bx0 + bx1) / 2, (by0 + by1) / 2 - 10, 80, prog(t, 0.5))
    T(d, ((bx0 + bx1) / 2, by1 - 34), 'YOURS', M(24, 800), INK, prog(t, 0.8), 'mm')
    for i in range(4):  # rivals bump into the wall
        s = 0.6 + i * 0.25; k = prog(t, s); y = by0 + 50 + i * 80
        ph = max(0, t - s); x = X0 + 30 + min(1, ph / 0.8) * (bx0 - X0 - 70) - (8 * abs(math.sin(ph * 6)) if ph > 0.8 else 0)
        if k > 0: d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=C(WH, k), outline=C(GREY, k), width=4)
    T(d, (X0 + 30, DY1 - 30), 'RIVALS', M(22, 800), GREY, prog(t, 0.6), 'lm')

def dg_process(d, t):
    a = prog(t, 0.2); r1, r2 = 140, 100; cx1, cy1 = (X0 + X1) / 2 - 100, DY0 + 170; cx2, cy2 = cx1 + r1 + r2 - 26, cy1 + 70
    w = 1.1 * max(0, t - 0.4)
    gear(d, cx1, cy1, r1, 12, w, YEL, a)
    gear(d, cx2, cy2, r2, 9, -w * r1 / r2 + math.pi / 9, WH, a)
    T(d, (X0, DY1 - 40), 'YEARS OF HABITS, TUNED BIT BY BIT', M(22, 800), GREY, prog(t, 1.0))

# ---------- scenes ----------
def s_hook(d, t):
    rise(d, t, 0.0, (X0, 482), 'THE 7 POWERS · HAMILTON HELMER', M(28, 800), INK, dist=12)
    sz = fit(G, 'ON TOP FOR DECADES?', X1 - X0 - 20, 112).size   # one size for all three lines
    big(d, t, 0.5, 580, 'WHY DO SOME', sz)
    big(d, t, 1.1, 685, 'COMPANIES STAY', sz)
    big(d, t, 1.8, 790, 'ON TOP FOR DECADES?', sz, hl=True)
    para(d, t, 3.4, X0, 960, 'One business book says there are only 7 ways. Here they are in 60 seconds.', G(52), INK, X1 - X0, 70)
    bw = (X1 - X0 - 6 * 14) / 7
    for i in range(7):  # seven boxes pop in, one per power
        k = prog(t, 6.1 + i * 0.12, 0.3); x = X0 + i * (bw + 14); y = 1250 + (1 - k) * 30
        if k > 0: d.rectangle((x, y, x + bw, y + bw), fill=C(YEL, k), outline=C(INK, k), width=4); T(d, (x + bw / 2, y + bw / 2), str(i + 1), G(60), INK, k, 'mm')

def s_equation(d, t):
    tag(d, t, 0.0, X0, 480, 'THE ONE IDEA')
    rise(d, t, 0.4, (X0, 548), 'HAMILTON HELMER\u2019S ANSWER:', G(40), INK, dist=12)
    y = 618; x = X0; f = G(40)
    parts = [('POWER', INK, WH, 2.3), ('=', None, INK, 2.8), ('BENEFIT', YEL, INK, 3.1), ('+', None, INK, 3.6), ('BARRIER', WH, INK, 3.9)]
    for txt, bg, fg, s in parts:
        a = prog(t, s, 0.3); w = tw(txt, f) + (44 if bg else 24); yy = y + (1 - a) * 18
        if bg is not None and a > 0:
            d.rectangle((x, yy, x + w, yy + 96), fill=C(bg, a), outline=C(INK, a), width=4)
            if txt == 'BARRIER':
                for by in (yy + 32, yy + 64): d.line((x, by, x + w, by), fill=C(INK, a * 0.25), width=2)
        T(d, (x + w / 2, yy + 48), txt, f, fg, a, 'mm'); x += w + 10
    cards = [('BENEFIT', 'More money in: lower costs or higher prices.', YEL, 4.8), ('BARRIER', 'Something that stops rivals from copying it.', WH, 6.7)]
    for i, (k, v, col, s) in enumerate(cards):
        a = prog(t, s); yy = 770 + i * 186 + (1 - a) * 20
        if a > 0: d.rectangle((X0, yy, X1, yy + 160), fill=C(WH, a), outline=C(INK, a), width=4); d.rectangle((X0, yy, X0 + 22, yy + 160), fill=C(col if col != WH else INK, a))
        T(d, (X0 + 50, yy + 26), k, M(24, 800), INK, a)
        for j, ln in enumerate(wrap(v, S(34, 800), X1 - X0 - 90)[:2]): T(d, (X0 + 50, yy + 66 + j * 42), ln, S(34, 800), INK, a)
    big(d, t, 9.4, 1170, 'NO BARRIER?', 84)
    big(d, t, 10.1, 1280, 'THE EDGE WON’T LAST.', 84, hl=True)

def power_scene(n, name, benefit, barrier, dg):
    def s(d, t):
        tag(d, t, 0.0, X0, 480, f'POWER {n} OF 7')
        big(d, t, 0.1, 548, name, 80)
        dg(d, t)
        for i, (k, v, st) in enumerate([('BENEFIT', benefit, POWER_CUES[n - 1][0] - 0.1), ('BARRIER', barrier, POWER_CUES[n - 1][1] - 0.1)]):
            a = prog(t, st, 0.35); y = 1095 + i * 160
            if a > 0:
                d.rectangle((X0, y + 4, X0 + 160, y + 44), fill=C(YEL if k == 'BENEFIT' else INK, a))
                T(d, (X0 + 80, y + 24), k, M(22, 800), INK if k == 'BENEFIT' else WH, a, 'mm')
            for j, ln in enumerate(wrap(v, S(38, 800), X1 - X0 - 185)[:2]): T(d, (X0 + 185, y + j * 46 + (1 - a) * 12), ln, S(38, 800), INK, a)
    s.__name__ = f's_power{n}'; return s

POWERS = [
    ('SCALE ECONOMIES', 'The more you sell, the less each one costs.', 'A small rival pays far more per customer to catch up.', dg_scale),
    ('NETWORK ECONOMIES', 'Every new member makes it more useful for everyone.', 'A rival can\u2019t match it without the crowd.', dg_network),
    ('COUNTER-POSITIONING', 'A new business model that works better.', 'The leader won\u2019t copy it, because copying hurts its own profits.', dg_counter),
    ('SWITCHING COSTS', 'Customers stay, even when prices go up.', 'Leaving costs them time, money or data.', dg_switch),
    ('BRANDING', 'People pay more for the same kind of product.', 'Trust takes years to build.', dg_brand),
    ('CORNERED RESOURCE', 'You get first dibs on something everyone wants.', 'You own it or control it, so rivals can\u2019t have it.', dg_corner),
    ('PROCESS POWER', 'Your way of working makes it cheaper or better.', 'It takes years to copy, even when rivals can see it.', dg_process),
]

STAGES = [('ORIGIN', 'just starting', ['COUNTER-POSITIONING', 'CORNERED RESOURCE']),
          ('TAKEOFF', 'fast growth', ['SCALE', 'NETWORK', 'SWITCHING COSTS']),
          ('STABILITY', 'established', ['BRANDING', 'PROCESS POWER'])]
def s_twist(d, t):
    tag(d, t, 0.0, X0, 480, 'THE TWIST')
    big(d, t, 0.1, 548, 'EACH POWER HAS ITS MOMENT', 66)
    lx = X0 + 22; a = prog(t, 0.4)
    if a > 0: d.line((lx, 690, lx, 1210), fill=C(INK, a), width=6)
    k = ease((t - 0.6) / 11.0); d.ellipse((lx - 16, 690 + 520 * k - 16, lx + 16, 690 + 520 * k + 16), fill=C(YEL, a), outline=C(INK, a), width=4) if a > 0 else None
    for i, (st, sub, chips) in enumerate(STAGES):
        s = [3.1, 6.1, 9.8][i]; a = prog(t, s); y = 680 + i * 190
        if a > 0: d.ellipse((lx - 12, y + 20, lx + 12, y + 44), fill=C(INK, a))
        T(d, (X0 + 70, y + (1 - a) * 14), st, G(44), INK, a)
        T(d, (X0 + 70, y + 64 + (1 - a) * 14), sub, S(28, 700), GREY, a)
        x, yy = X0 + 370, y + 4
        for j, c in enumerate(chips):
            w = tw(c, M(22, 800)) + 28
            if x + w > X1: x, yy = X0 + 370, yy + 56
            x = tag(d, t, s + 0.2 + j * 0.15, x, yy, c, solid=(i == 1), size=22) + 12
    para(d, t, 11.2, X0, 1270, 'Each one is easiest to build at a certain stage of a company’s life.', S(36, 800), INK, X1 - X0, 46)

def s_cta(d, t):
    big(d, t, 0.0, 490, 'WHICH POWER', 96)
    big(d, t, 0.25, 610, 'DOES YOUR FAVORITE', 96)
    big(d, t, 0.5, 730, 'COMPANY HAVE?', 96, hl=True)
    names = ['SCALE', 'NETWORK', 'COUNTER-POSITIONING', 'SWITCHING COSTS', 'BRANDING', 'CORNERED RESOURCE', 'PROCESS POWER']
    x, y = X0, 900
    for i, nm in enumerate(names):
        txt = f'{i + 1} {nm}'; w = tw(txt, M(22, 800)) + 28
        if x + w > X1: x, y = X0, y + 58
        x = tag(d, t, 1.0 + i * 0.1, x, y, txt, solid=False, size=22) + 12
    a = prog(t, 2.9); y = 1200 + (1 - a) * 16
    if a > 0:
        d.rectangle((X0, y, X1, y + 120), fill=C(INK, a))
        T(d, (X0 + 34, y + 60), 'COMMENT BELOW', G(60), YEL, a, 'lm')
        ax = X1 - 70; dy = 8 * math.sin(t * 6)
        d.polygon([(ax - 30, y + 46 + dy), (ax + 30, y + 46 + dy), (ax, y + 92 + dy)], fill=C(YEL, a)); d.rectangle((ax - 10, y + 22 + dy, ax + 10, y + 50 + dy), fill=C(YEL, a))
    rise(d, t, 3.3, (X0, 1395), 'Source: 7 Powers by Hamilton Helmer (2016)', S(24, 600), GREY, dist=8)

SCENES = [s_hook, s_equation] + [power_scene(i + 1, *p) for i, p in enumerate(POWERS)] + [s_twist, s_cta]
