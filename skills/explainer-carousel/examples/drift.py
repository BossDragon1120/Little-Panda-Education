"""AI drift, for a layman (AI CONCEPTS). Short 2-slide post Dana asked for: a teaser hook, then one infographic.
Look: "nautical chart" - a navy sea chart with a lat/long grid, compass rose and depth soundings. The planned
course is a dashed sand line; the AI's real track drifts off it in signal red. Chart-label mono type, Anton heads.
A photo (--photo) is duotoned into the chart navy so it reads as water and the text stays readable.
Sources (every fact on screen):
  - Vela et al., "Temporal quality degradation in AI models", Scientific Reports 12, 11654 (2022):
    4 model types x 32 datasets (healthcare, transport, finance, weather); degradation in 91% of cases.
    https://www.nature.com/articles/s41598-022-15245-z
  - MIT Technology Review, "Our weird behavior during the pandemic is messing with AI models" (May 2020):
    toilet paper and face masks topped Amazon searches; forecasting and fraud systems trained on normal
    behaviour needed humans to step in. https://www.technologyreview.com/2020/05/11/1001563/
    Same article: a sauces supplier's ordering system "was never trained on a spike like this" (Pactera Edge);
    Featurespace had to adjust its fraud models for a surge in garden-equipment and power-tool buying.
Render (2 slides, below the usual 4-slide floor, because Dana asked for just a hook + infographic):
  MIN_SLIDES=2 python3 ../explainer_carousel.py drift.py --out out/drift
"""
import os, math
from PIL import Image, ImageOps, ImageFilter
from explainer_carousel import *

PALETTES = {
    # chart: navy sea chart (no photo, or a photo duotoned into navy)
    'chart': dict(NAVY=(11, 29, 51), DEEP=(7, 19, 36), SAND=(240, 228, 200), RED=(236, 78, 60), TEAL=(86, 186, 196), BUOY=(246, 196, 72), GRID=(58, 92, 128), FAINT=(120, 150, 180), PHOTO='duotone'),
    # bar: Dana's string-lights bar photo kept natural; smoked-glass plate; colours from the photo
    # (string-light amber, holiday red, garland green, warm cream)
    'bar': dict(NAVY=(30, 20, 14), DEEP=(16, 11, 8), SAND=(252, 238, 214), RED=(232, 70, 56), TEAL=(132, 204, 150), BUOY=(255, 196, 96), GRID=(120, 90, 60), FAINT=(214, 190, 160), PHOTO='natural'),
}
PAL = PALETTES[os.environ.get('PALETTE', 'chart')]
NAVY, DEEP, SAND, RED, TEAL, BUOY, GRID, FAINT = (PAL[k] for k in ('NAVY', 'DEEP', 'SAND', 'RED', 'TEAL', 'BUOY', 'GRID', 'FAINT'))
L, R = 70, 1010   # content edges for this look


def compass(d, cx, cy, r, col, a=0.35):
    """Chart compass rose: two rings, 32 ticks, a long N-S/E-W star and a short diagonal one."""
    for rr in (r, r - 18): d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=C(col, a), width=2)
    for k in range(32):
        ang = k * math.pi / 16; l = 18 if k % 4 == 0 else 9
        d.line((cx + (r - l) * math.sin(ang), cy - (r - l) * math.cos(ang), cx + r * math.sin(ang), cy - r * math.cos(ang)), fill=C(col, a), width=2)
    for k, ln in ((0, 0.92), (1, 0.55)):
        for q in range(4):
            ang = q * math.pi / 2 + k * math.pi / 4; tip = r * ln; side = r * 0.12
            p = (cx + tip * math.sin(ang), cy - tip * math.cos(ang))
            s1 = (cx + side * math.sin(ang - math.pi / 2), cy - side * math.cos(ang - math.pi / 2))
            s2 = (cx + side * math.sin(ang + math.pi / 2), cy - side * math.cos(ang + math.pi / 2))
            d.polygon([p, s1, (cx, cy)], fill=C(col, a * 1.2)); d.polygon([p, s2, (cx, cy)], outline=C(col, a), width=2)
    T(d, (cx, cy - r - 26), 'N', M(30, 800), col, min(1, a * 2), 'mm')


def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p) and PAL['PHOTO'] == 'natural':
        return photo_plate(p)
    if p and os.path.exists(p):   # duotone the photo into chart navy, so any picture reads as water
        im = Image.open(p).convert('RGB'); s = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)); l = (im.width - W) // 2; t = (im.height - H) // 2
        g = ImageOps.autocontrast(im.crop((l, t, l + W, t + H)).convert('L'), cutoff=2)
        bg = ImageOps.colorize(g, black=DEEP, white=(70, 130, 170)).filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
        bg = Image.alpha_composite(bg, Image.new('RGBA', (W, H), NAVY + (130,)))
    else:
        bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
        for y in range(H):
            k = y / H; d.line((0, y, W, y), fill=tuple(int(DEEP[i] + (NAVY[i] - DEEP[i]) * (1 - abs(k - 0.5) * 2) * 1.0 + 6 * k) for i in range(3)))
        bg = bg.convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(0, W, 120): d.line((x, 0, x, H), fill=C(GRID, 0.35), width=1)        # longitude
    for y in range(0, H, 120): d.line((0, y, W, y), fill=C(GRID, 0.35), width=1)        # latitude
    rnd = __import__('random').Random(7)
    for _ in range(70):   # depth soundings, like a real chart, kept off the text band
        sx, sy = rnd.randrange(20, W - 40), rnd.choice([rnd.randrange(20, 380), rnd.randrange(1470, H - 30)])
        if math.hypot(sx - 900, sy - 1640) < 150: continue   # keep the compass rose clean
        T(d, (sx, sy), str(rnd.choice([4, 7, 9, 12, 15, 18, 21, 26, 31, 38])), M(18, 400), FAINT, 0.28)
    compass(d, 900, 1640, 120, SAND, 0.22)
    return Image.alpha_composite(bg, ov)


def photo_plate(p, crop_x=0.5, crop_y=0.5):
    """Natural photo, full bleed, with a smoked-glass plate where the text layer lands (the safe band).
    The photo's top and bottom stay clear so the lights and the room show above and below."""
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    l = int((im.width - W) * crop_x); t = int((im.height - H) * crop_y); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    x0, y0, x1, y1 = fit_safe(THEME_BOX); x0 -= 26; x1 += 26; y0 -= 30; y1 += 20; r = 40
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), r, fill=(0, 0, 0, 120))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(20)))
    region = bg.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(16))
    glass = Image.alpha_composite(region, Image.new('RGBA', region.size, DEEP + (int(os.environ.get('PLATE_A', 150)),)))
    mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    bg.paste(glass, (x0, y0), mask)
    ImageDraw.Draw(bg).rounded_rectangle((x0, y0, x1, y1), r, outline=BUOY + (150,), width=2)
    return bg


def chrome(d, i, n):
    T(d, (L, 250), 'AI CONCEPTS', M(30, 800), SAND, 1, 'lm')
    T(d, (R, 250), f'CHART {i + 1:02d}/{n:02d}', M(24, 700), BUOY, 1, 'rm')
    d.line((L, 292, R, 292), fill=C(SAND, 0.5), width=2)
    seg = (R - L) / n
    for k in range(n): d.line((L + k * seg + 4, 292, L + (k + 1) * seg - 4, 292), fill=C(BUOY if k <= i else GRID, 1), width=6)
    if i < n - 1:
        T(d, (R - 52, 1440), 'SWIPE', M(26, 800), BUOY, 1, 'rm')
        arrow(d, R - 40, 1440, R, 1440, BUOY, 1, w=4, head=14)


META = {'series': 'AI CONCEPTS', 'output': 'out/drift', 'base': base, 'chrome': chrome}


def dashed(d, pts, col, a, w=5, on=22, off=14):
    run, draw = 0.0, True
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1); pos = 0.0
        while pos < seg:
            step = min((on if draw else off) - run, seg - pos); f0, f1 = pos / seg, (pos + step) / seg
            if draw: d.line((x1 + (x2 - x1) * f0, y1 + (y2 - y1) * f0, x1 + (x2 - x1) * f1, y1 + (y2 - y1) * f1), fill=C(col, a), width=w)
            pos += step; run += step
            if run >= (on if draw else off): run, draw = 0.0, not draw


def boat(d, x, y, col, s=1.0):
    d.polygon([(x - 26 * s, y), (x + 26 * s, y), (x + 16 * s, y + 16 * s), (x - 16 * s, y + 16 * s)], fill=C(col, 1))
    d.line((x, y, x, y - 40 * s), fill=C(SAND, 1), width=int(4 * s))
    d.polygon([(x + 3 * s, y - 38 * s), (x + 3 * s, y - 6 * s), (x + 26 * s, y - 6 * s)], fill=C(SAND, 1))


def s_hook(d, t):
    T(d, (L, 440), 'NOTICE TO AI USERS', M(26, 800), BUOY, 1, 'lm')
    y = 480
    for ln, col in (('YOUR AI CAN', SAND), ('GET WORSE', RED), ('WITHOUT ANYONE', SAND), ('TOUCHING IT.', SAND)):
        T(d, (L, y), ln, fit(D, ln, R - L, 170), col, 1); y += 168
    T(d, (L, y + 50), 'It has a name.', S(52, 700), SAND, 1)
    d.rounded_rectangle((L, 1290, L + 470, 1360), 35, fill=BUOY)
    T(d, (L + 36, 1325), 'SWIPE FOR WHY', M(30, 800), DEEP, 1, 'lm'); arrow(d, L + 340, 1325, L + 430, 1325, DEEP, 1, w=6, head=18)

def card(d, y, tag, col, head, body):
    f = S(38, 500)
    while len(wrap(body, f, R - L - 60)) > 2 and f.size > 34: f = S(f.size - 1, 500)
    lines = wrap(body, f, R - L - 60); h = 92 + len(lines) * 48 + 20
    d.rounded_rectangle((L, y, R, y + h), 26, fill=DEEP + (225,), outline=C(col, 1), width=3)
    d.rounded_rectangle((L + 30, y + 22, L + 30 + tw(tag, M(26, 800)) + 32, y + 68), 23, fill=col)
    T(d, (L + 46, y + 45), tag, M(26, 800), DEEP, 1, 'lm')
    T(d, (L + 30 + tw(tag, M(26, 800)) + 56, y + 45), head, S(40, 800), SAND, 1, 'lm')
    for k, ln in enumerate(lines): T(d, (L + 30, y + 90 + k * 48), ln, f, SAND, 1)
    return y + h

def s_info(d, t):
    T(d, (L, 336), 'DRIFT, EXPLAINED', M(26, 800), BUOY, 1, 'lm')
    T(d, (L, 364), 'THE WORLD MOVES ON.', fit(D, 'THE WORLD MOVES ON.', R - L, 86), SAND, 1)
    T(d, (L, 452), "THE AI DOESN'T.", fit(D, "THE AI DOESN'T.", R - L, 86), RED, 1)
    para(d, DONE, 0, L, 566, "AI learns from a snapshot of the past. When real life changes, its answers slowly go off course.", S(40, 600), SAND, R - L, 52)
    # the chart: planned course (dashed sand) vs. the real track (red), pushed by the current
    y0 = 775; x0, x1 = L + 40, R - 60
    d.ellipse((x0 - 16, y0 - 16, x0 + 16, y0 + 16), fill=C(BUOY, 1)); T(d, (x0 - 24, y0 + 40), 'TRAINED', M(22, 800), BUOY, 1, 'lm')
    dashed(d, [(x0 + 20, y0), (x1, y0)], SAND, 0.9, w=5); T(d, (x1, y0 - 30), 'WHAT IT EXPECTS', M(22, 800), SAND, 1, 'rm')
    track = [(x0 + 20 + k * (x1 - x0 - 60) / 40, y0 + 80 * ((k / 40) ** 1.8)) for k in range(41)]
    d.line(track, fill=C(RED, 1), width=7, joint='curve'); bx, by = track[-1]; boat(d, bx + 6, by - 14, RED, 0.9)
    T(d, (bx - 50, by + 6), 'WHAT REALLY HAPPENS', M(22, 800), RED, 1, 'rm')
    for cx in (x0 + 250, x0 + 450):   # the current pushing it off course
        pts = [(cx + 8 * math.sin(j / 3), y0 - 62 + j * 4.5) for j in range(13)]; d.line(pts, fill=C(TEAL, 0.9), width=4)
        arrow(d, pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1] + 10, TEAL, 0.9, w=4, head=12)
    T(d, (x0 + 350, y0 - 50), 'NEW HABITS', M(20, 800), TEAL, 1, 'mm')
    y = card(d, 900, 'DATA DRIFT', TEAL, 'New kinds of questions.', '2020 panic buying: a stock-ordering AI had never seen a spike like it. Its forecasts broke.')
    y = card(d, y + 16, 'CONCEPT DRIFT', BUOY, 'Same question, new answer.', 'Suddenly buying power tools used to look like fraud. In 2020, lots of honest shoppers did it.')
    assert y < 1340, y
    d.rounded_rectangle((L, 1350, R, 1450), 22, fill=RED)
    T(d, (L + 30, 1376), 'In a 2022 study, AI got worse over time in 91% of tests.', fit(lambda z: S(z, 800), 'In a 2022 study, AI got worse over time in 91% of tests.', R - L - 60, 36), WHITE, 1, 'lm')
    T(d, (L + 30, 1424), 'The fix: keep checking it and retrain on fresh data.', fit(lambda z: S(z, 600), 'The fix: keep checking it and retrain on fresh data.', R - L - 60, 36), WHITE, 1, 'lm')
    src = 'SOURCES: VELA ET AL., SCIENTIFIC REPORTS 2022 · MIT TECHNOLOGY REVIEW 2020'
    T(d, (L, 1468), src, fit(lambda z: M(z, 700), src, R - L, 20), FAINT, 1, 'lm')

SLIDES = [s_hook, s_info]
