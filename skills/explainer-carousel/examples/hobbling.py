"""AI hobbling, for a layman (AI CONCEPTS). 2-slide post Dana asked for: a teaser hook, then one infographic.
Look: "settings screen" - the AI shown as a phone settings panel whose switches (time to think, tools, memory)
are OFF. Hobbled = switched off, in rope orange; unhobbled = switched on, in mint. Anton heads, Inter body.
With --photo the palette is taken from the photo itself (darkest tone for the plate, its two most vivid
colours for OFF/ON), the photo stays natural, and a smoked-glass plate sits behind the text.
Sources (every fact on screen):
  - Wei et al. (Google), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" (2022),
    Table 2: PaLM 540B on GSM8K (grade-school math word problems) 17.9% standard prompting vs 56.9% with
    eight worked-out examples in the prompt; prompting only, no retraining. https://arxiv.org/abs/2201.11903
  - Leopold Aschenbrenner, "Situational Awareness" (June 2024), section "Unhobbling": models are "hobbled";
    unhobbling = fixes beyond training a bigger model (chain of thought, tools, longer context, memory, ...).
    Uses the same math analogy: "Imagine if when asked to solve a hard math problem, you had to instantly
    answer with the very first thing that came to mind." https://situational-awareness.ai/
Render (2 slides):
  MIN_SLIDES=2 python3 ../explainer_carousel.py hobbling.py --out out/hobbling
  MIN_SLIDES=2 python3 ../explainer_carousel.py hobbling.py --photo /path/photo.jpg --out out/hobbling-photo
"""
import os, colorsys
from PIL import Image, ImageOps, ImageFilter
from explainer_carousel import *

# default palette (no photo): graphite, warm cream, rope orange (OFF), mint (ON), lock gold
INKD, DEEP, CREAM, OFF, ON, GOLD, FAINT = (26, 26, 34), (14, 14, 20), (248, 242, 230), (255, 130, 74), (104, 222, 168), (250, 202, 92), (170, 166, 160)
L, R = 70, 1010


def _vivid(rgb, v=0.92, s_min=0.55):
    h, s, _ = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
    return tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, max(s, s_min), v))


def photo_palette(p):
    """Fit the colours to Dana's photo: the plate takes the photo's darkest tone, OFF and ON take its two most
    vivid colours that are far enough apart in hue (warmer one = OFF), each lifted so it reads on the plate.
    Falls back to the house orange/mint when the photo is too grey or one-coloured."""
    global INKD, DEEP, OFF, ON, GOLD, CREAM
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); im.thumbnail((240, 240))
    q = im.quantize(16, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()[:48]
    cols = [(tuple(pal[3 * i:3 * i + 3]), n) for n, i in q.getcolors()]
    hsv = [(c, n, colorsys.rgb_to_hsv(*(x / 255 for x in c))) for c, n in cols]
    dark = min(hsv, key=lambda t: t[2][2])[0]
    DEEP = tuple(int(x * 0.45) for x in dark); INKD = tuple(int(x * 0.7) for x in dark)
    vivid = sorted([t for t in hsv if t[2][1] > 0.3 and t[2][2] > 0.25], key=lambda t: -(t[2][1] * t[2][2] * (t[1] ** 0.3)))
    warm = lambda h: min(abs(h - 0.05), 1 - abs(h - 0.05))   # distance from orange-red
    pick = []
    for t in vivid:
        if all(min(abs(t[2][0] - u[2][0]), 1 - abs(t[2][0] - u[2][0])) > 0.2 for u in pick): pick.append(t)
        if len(pick) == 2: break
    if len(pick) == 2:
        a, b = sorted(pick, key=lambda t: warm(t[2][0]))
        OFF, ON = _vivid(a[0]), _vivid(b[0])
    elif len(pick) == 1:
        OFF = _vivid(pick[0][0])
    light = max(hsv, key=lambda t: t[2][2])[0]
    CREAM = tuple(int(255 * 0.8 + x * 0.2) for x in light)
    GOLD = tuple(int((OFF[i] + 255 * 2) / 3) for i in range(3))


def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        photo_palette(p); return photo_plate(p)
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        k = 1 - abs(y / H - 0.5) * 2; d.line((0, y, W, y), fill=tuple(int(DEEP[i] + (INKD[i] - DEEP[i]) * k) for i in range(3)))
    bg = bg.convert('RGBA'); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(40, H, 64):   # faint rows, like a settings list running past the panel
        d.line((0, y, W, y), fill=C(FAINT, 0.06), width=1)
    for x, y, on in ((150, 150, False), (930, 1780, False), (930, 150, True), (150, 1780, False)):
        switch(d, x - 60, y - 30, on, 0.18, s=1.0)
    return Image.alpha_composite(bg, ov)


def photo_plate(p):
    """Natural photo, full bleed, with a smoked-glass plate (in the photo's own dark tone) where the text lands."""
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    cx, cy = float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5))
    l = int((im.width - W) * cx); t = int((im.height - H) * cy); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    x0, y0, x1, y1 = fit_safe(META['box']); x0 -= 26; x1 += 26; y0 -= 30; y1 += 20; r = 40
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), r, fill=(0, 0, 0, 120))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(20)))
    region = bg.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(16))
    glass = Image.alpha_composite(region, Image.new('RGBA', region.size, DEEP + (int(os.environ.get('PLATE_A', 165)),)))
    mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    bg.paste(glass, (x0, y0), mask)
    ImageDraw.Draw(bg).rounded_rectangle((x0, y0, x1, y1), r, outline=GOLD + (150,), width=2)
    return bg


def switch(d, x, y, on, a=1.0, s=1.0):
    """A phone-style toggle: pill with a knob, left/OFF in rope orange outline, right/ON filled mint."""
    w, h = 120 * s, 60 * s
    if on: d.rounded_rectangle((x, y, x + w, y + h), h / 2, fill=C(ON, a))
    else: d.rounded_rectangle((x, y, x + w, y + h), h / 2, fill=C(DEEP, a * 0.6), outline=C(OFF, a), width=int(4 * s))
    kx = x + w - h / 2 if on else x + h / 2; r = h / 2 - 7 * s
    d.ellipse((kx - r, y + h / 2 - r, kx + r, y + h / 2 + r), fill=C(CREAM if on else OFF, a))


def chrome(d, i, n):
    T(d, (L, 250), 'AI CONCEPTS', M(30, 800), CREAM, 1, 'lm')
    T(d, (R, 250), f'{i + 1} / {n}', M(26, 700), GOLD, 1, 'rm')
    seg = (R - L) / n
    for k in range(n): d.rounded_rectangle((L + k * seg + 4, 288, L + (k + 1) * seg - 4, 296), 4, fill=C(GOLD if k <= i else FAINT, 1 if k <= i else 0.35))


META = {'series': 'AI CONCEPTS', 'output': 'out/hobbling', 'base': base, 'chrome': chrome, 'box': (30, 200, 1050, 1630)}


def s_hook(d, t):
    T(d, (L, 470), 'A QUICK AI IDEA', M(26, 800), GOLD, 1, 'lm')
    y = 510
    for ln, col in (('YOUR AI IS', CREAM), ('SMARTER', ON), ('THAN IT', CREAM), ('ACTS.', CREAM)):
        T(d, (L, y), ln, fit(D, ln, 700, 168), col, 1); y += 178
    T(d, (L, y + 50), 'Something holds it back.', S(54, 700), CREAM, 1)
    T(d, (L, y + 116), 'It has a name.', S(54, 700), OFF, 1)
    # three switched-off settings, the visual tease (labels revealed on slide 2)
    for k in range(3): switch(d, 840, 560 + k * 160, False, 1, s=1.05)
    d.rounded_rectangle((L, 1440, L + 470, 1510), 35, fill=GOLD)
    T(d, (L + 36, 1475), 'SWIPE FOR WHY', M(30, 800), DEEP, 1, 'lm'); arrow(d, L + 340, 1475, L + 430, 1475, DEEP, 1, w=6, head=18)


def s_info(d, t):
    T(d, (L, 336), 'HOBBLING, EXPLAINED', M(26, 800), GOLD, 1, 'lm')
    ft = fit(D, 'SMART, BUT HELD BACK.', R - L, 104)
    T(d, (L, 362), 'SMART, BUT ', ft, CREAM, 1); T(d, (L + tw('SMART, BUT ', ft), 362), 'HELD BACK.', ft, OFF, 1)
    f = S(38, 500); fb = S(38, 800)
    y = para(d, DONE, 0, L, 508, "Ask a brilliant friend a hard math problem, but make them blurt out their first thought. No paper, no time to think. They'll often get it wrong.", f, CREAM, R - L, 49)
    y = para(d, DONE, 0, L, y + 12, "AI can be the same. A smart AI held back by missing basics is \"hobbled\". Remove the limits and the same AI does much better.", fb, CREAM, R - L, 49)
    # the switches: what a hobbled AI is missing
    y += 18; cw = (R - L - 40) / 3
    for k, lab in enumerate(('TIME TO THINK', 'TOOLS', 'MEMORY')):
        x = L + k * (cw + 20)
        d.rounded_rectangle((x, y, x + cw, y + 84), 20, fill=DEEP + (220,), outline=C(FAINT, 0.4), width=2)
        T(d, (x + 22, y + 42), lab, fit(lambda z: M(z, 800), lab, cw - 130, 24), CREAM, 1, 'lm')
        switch(d, x + cw - 98, y + 24, False, 1, s=0.65)
    # the real example, told in full
    y0 = y + 84 + 20; tag = 'REAL EXAMPLE: GOOGLE, 2022'
    body = ("Google researchers gave their AI, PaLM, grade-school math word problems. Told to answer "
            "straight away, it got 18% right. Then they showed it 8 problems solved step by step, so it "
            "wrote out its steps too. Same AI, no retraining:")
    fs = S(36, 500); lines = wrap(body, fs, R - L - 60); bh = 76; h2 = 78 + len(lines) * 46 + 2 * bh + 26
    d.rounded_rectangle((L, y0, R, y0 + h2), 24, fill=DEEP + (225,), outline=C(ON, 1), width=3)
    d.rounded_rectangle((L + 30, y0 + 20, L + 62 + tw(tag, M(24, 800)), y0 + 62), 21, fill=ON)
    T(d, (L + 46, y0 + 41), tag, M(24, 800), DEEP, 1, 'lm')
    for k, ln in enumerate(lines): T(d, (L + 30, y0 + 78 + k * 46), ln, fs, CREAM, 1)
    yb = y0 + 78 + len(lines) * 46 + 8; bx0 = L + 390; bx1 = R - 150
    for k, (lab, pct, col, on) in enumerate((('BLURT IT OUT', 18, OFF, False), ('SHOW ITS WORK', 57, ON, True))):
        yy = yb + k * bh
        switch(d, L + 30, yy + 10, on, 1, s=0.6)
        T(d, (L + 120, yy + 28), lab, M(26, 800), col, 1, 'lm')
        d.rounded_rectangle((bx0, yy + 8, bx1, yy + 48), 12, fill=C(FAINT, 0.18))
        d.rounded_rectangle((bx0, yy + 8, bx0 + (bx1 - bx0) * pct / 100 * 1.4, yy + 48), 12, fill=C(col, 1))
        T(d, (R - 30, yy + 28), f'{pct}%', D(52), col, 1, 'rm')
    yc = y0 + h2 + 16
    assert yc + 140 < 1630, yc
    d.rounded_rectangle((L, yc, R, yc + 100), 22, fill=OFF)
    l1 = 'Other fixes: letting AI use a calculator or the web, or remember past chats.'
    l2 = 'Some big AI upgrades aren\'t a bigger brain. They remove the limits.'
    T(d, (L + 30, yc + 27), l1, fit(lambda z: S(z, 700), l1, R - L - 60, 34), DEEP, 1, 'lm')
    T(d, (L + 30, yc + 73), l2, fit(lambda z: S(z, 800), l2, R - L - 60, 34), DEEP, 1, 'lm')
    src = 'SOURCES: WEI ET AL. (GOOGLE) 2022 · TERM: L. ASCHENBRENNER, "SITUATIONAL AWARENESS" 2024'
    T(d, (L, yc + 122), src, fit(lambda z: M(z, 700), src, R - L, 20), FAINT, 1, 'lm')


SLIDES = [s_hook, s_info]
