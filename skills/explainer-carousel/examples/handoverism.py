"""Handoverism, for a layman (AI CONCEPTS). Short 2-slide post: a teaser hook, then one infographic.
Look: "valet ticket" - handing over your car keys. A cream claim-ticket stub with a perforated edge,
a red rubber stamp, a brass key tag, and a top-down car with AI at the wheel and people in the back.
No photo: dark parking-garage concrete with faint yellow bay lines.
With a photo (--photo): the photo stays natural, a smoked-glass plate sits behind the text, and the
accent colours are pulled from the photo itself (photo_colors / photo_glass in explainer_carousel.py),
so any picture fits. CROP_X / CROP_Y (0..1) slide the crop to hide clutter; PLATE_A sets the glass.

Sources (every fact on screen):
  - Ruxandra Teslo, "Handing over humanity" (Nov 2026): handoverism = "humanity survives, but entrusts
    the direction of its future to AI". https://www.writingruxandrabio.com/p/handing-over-humanity
  - Kingsland, Georgia: city manager Lee Spell's 1,974 ChatGPT sessions (Nov 2023 - Sep 2026), obtained
    by Transformer (Steven Hsieh). A water backflow ordinance, fee resolution and staff guide were drafted
    with ChatGPT and approved almost unchanged two weeks later; it set a $25 annual fee the water
    superintendent said should have been one-time. Spell: "every single ordinance does get human review."
    https://www.rawstory.com/chatgpt-2678581567/
    https://www.deseret.com/opinion/2026/12/04/ai-ordinance-kingsland-georgia-handing-over-humanity/
    (Valerie Hudson ties Kingsland to handoverism: "small acts of deference", not a takeover.)
Render (2 slides, below the usual 4-slide floor, because Dana asked for just a hook + infographic):
  MIN_SLIDES=2 python3 ../explainer_carousel.py handoverism.py --out out/handoverism
  MIN_SLIDES=2 python3 ../explainer_carousel.py handoverism.py --photo photo.jpg --out out/handoverism-photo
  Dana's photo (golden-hour church; crop slid right to hide parked cars):
  PALETTE=church CROP_X=0.85 MIN_SLIDES=2 python3 ../explainer_carousel.py handoverism.py --photo ../../../assets/photos/church-golden-hour.jpg --out out/handoverism-church
"""
import os
from explainer_carousel import *

# valet-ticket palette (no photo)
PAPER = (246, 236, 214); INK2 = (28, 24, 22); STAMP = (214, 58, 46); BRASS = (226, 176, 74)
ASPH = (30, 31, 34); ASPH2 = (16, 17, 19); LANE = (232, 190, 60); MUTE = (196, 186, 166); COOL = (120, 196, 214)
L, R = 70, 1010   # content edges for this look


BG = os.environ.get('BG')
GLASS_TXT = PAPER; TITLE_ACC = BRASS; BAR = BRASS; KEY = BRASS; SEAT_TXT = BRASS; GLASS_A = 160
if BG and os.path.exists(BG):   # accents and plate tint come from the photo itself (skill helper)
    _pc = photo_colors(BG); BRASS, COOL, ASPH2 = _pc['accent'], _pc['accent2'], _pc['dark']
    TITLE_ACC = BAR = KEY = SEAT_TXT = BRASS
if os.environ.get('PALETTE') == 'church':
    # Dana's golden-hour church photo, light version: blush frosted glass, colours sampled from the photo
    # (pink Victorian, magenta geraniums, gold bell tower, evening sky), plum text for contrast.
    ASPH2 = (252, 224, 220); GLASS_A = 215            # light blush glass
    GLASS_TXT = (78, 32, 50); MUTE = (142, 96, 108)   # plum text on the glass
    PAPER = (255, 248, 244); INK2 = (66, 28, 44)      # cards: near-white with plum ink
    STAMP = (196, 40, 98)                             # geranium magenta
    TITLE_ACC = (196, 82, 104)                        # deep rose for big type on the glass
    BAR = (244, 186, 176); BRASS = (226, 140, 140)    # pink Victorian, lighter and mid
    KEY = (214, 164, 86); SEAT_TXT = (240, 196, 120)  # bell-tower gold
    COOL = (160, 178, 208)                            # evening sky


def base():
    if BG and os.path.exists(BG):
        return photo_glass(BG, THEME_BOX_HERE, int(os.environ.get('PLATE_A', GLASS_A)),
                           crop=(float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5))), tint=ASPH2, outline=BRASS)
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):   # garage concrete: lighter in the middle, like an overhead lamp
        k = 1 - abs(y / H - 0.45) * 1.6
        d.line((0, y, W, y), fill=tuple(int(ASPH2[i] + (ASPH[i] - ASPH2[i]) * max(0, k)) for i in range(3)))
    bg = bg.convert('RGBA'); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rnd = __import__('random').Random(3)
    for _ in range(9000):   # concrete grain
        x, y = rnd.randrange(W), rnd.randrange(H); v = rnd.choice((255, 0))
        d.point((x, y), fill=(v, v, v, 14))
    for x in (0, 360, 720, 1080):   # parking bay lines, top and bottom (kept off the text band)
        d.line((x, 0, x, 330), fill=C(LANE, 0.35), width=10); d.line((x, 1600, x, H), fill=C(LANE, 0.35), width=10)
    for bx in (180, 540, 900):
        T(d, (bx, 1760), 'VALET', M(34, 800), LANE, 0.22, 'mm')
    return Image.alpha_composite(bg, ov)


def chrome(d, i, n):
    T(d, (L, 250), 'AI CONCEPTS', M(30, 800), GLASS_TXT, 1, 'lm')
    T(d, (R, 250), f'TICKET {i + 1:02d}/{n:02d}', M(24, 700), TITLE_ACC, 1, 'rm')
    seg = (R - L) / n
    for k in range(n):   # progress as a row of ticket stubs
        d.rounded_rectangle((L + k * seg + 4, 284, L + (k + 1) * seg - 4, 298), 7, fill=C(TITLE_ACC if k <= i else MUTE, 1 if k <= i else 0.35))
    # the swipe cue is the big button on the hook slide, so chrome draws none


THEME_BOX_HERE = (30, 200, 1050, 1420)   # tight box: the text layer scales up to fill TikTok's safe band
META = {'series': 'AI CONCEPTS', 'output': 'out/handoverism', 'base': base, 'chrome': chrome, 'box': THEME_BOX_HERE}


def key(d, x, y, col, s=1.0):
    """A plain car key: round bow with a hole, a shaft and two teeth."""
    r = 30 * s
    d.ellipse((x - r, y - r, x + r, y + r), fill=C(col, 1)); d.ellipse((x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s), fill=C(INK2, 1))
    d.rectangle((x + r - 4, y - 7 * s, x + r + 70 * s, y + 7 * s), fill=C(col, 1))
    for tx in (44, 62):
        d.rectangle((x + r + (tx - 14) * s, y + 7 * s, x + r + (tx - 4) * s, y + 20 * s), fill=C(col, 1))


def stamp(d, x, y, text, col, size=40):
    f = M(size, 800); w = tw(text, f) + 40
    d.rounded_rectangle((x, y, x + w, y + size + 30), 10, outline=C(col, 1), width=5)
    T(d, (x + w / 2, y + (size + 30) / 2), text, f, col, 1, 'mm')
    return x + w


def s_hook(d, t):
    # claim-ticket stub
    y0, y1 = 400, 1300
    d.rounded_rectangle((L, y0, R, y1), 22, fill=C(PAPER, 1))
    for x in range(L + 24, R - 10, 34): d.ellipse((x - 7, y0 + 82 - 7, x + 7, y0 + 82 + 7), fill=C(INK2, 1))   # perforation
    T(d, (L + 40, y0 + 42), 'VALET CLAIM TICKET', M(28, 800), INK2, 1, 'lm')
    T(d, (R - 40, y0 + 42), 'NO. 001', M(28, 800), STAMP, 1, 'rm')
    y = y0 + 120
    for ln, col in (('SHOULD WE', INK2), ('GIVE AI', INK2), ('THE KEYS', STAMP), ('TO OUR FUTURE?', INK2)):
        T(d, (L + 40, y), ln, fit(D, ln, R - L - 80, 150), col, 1); y += 150
    T(d, (L + 40, y + 30), 'Some people in AI say yes.', S(48, 700), INK2, 1)
    T(d, (L + 40, y + 92), 'It has a name.', S(48, 800), STAMP, 1)
    key(d, R - 210, y + 122, KEY, 1.3)
    d.rounded_rectangle((L, 1330, L + 470, 1400), 35, fill=BAR)
    T(d, (L + 36, 1365), 'SWIPE FOR IT', M(30, 800), INK2, 1, 'lm'); arrow(d, L + 330, 1365, L + 430, 1365, INK2, 1, w=6, head=18)


def car(d, x, y, w, h):
    """Top-down car: AI in the driver's seat holding the wheel, three people safe in the back."""
    d.rounded_rectangle((x, y, x + w, y + h), 60, fill=C(PAPER, 1))
    d.rounded_rectangle((x + 20, y + 20, x + w - 20, y + 54), 16, fill=C(COOL, 0.55))          # windscreen
    sw = (w - 70) / 2
    # front row: driver = AI
    fx, fy = x + 25, y + 84
    d.rounded_rectangle((fx, fy, fx + sw, fy + 90), 16, fill=C(INK2, 1))
    T(d, (fx + sw / 2, fy + 54), 'AI', D(52), SEAT_TXT, 1, 'mm')
    wx, wy = fx + sw / 2, fy - 2   # steering wheel in front of the AI's seat
    d.ellipse((wx - 22, wy - 22, wx + 22, wy + 22), fill=C(PAPER, 1), outline=C(INK2, 1), width=7); d.line((wx - 22, wy, wx + 22, wy), fill=C(INK2, 1), width=5)
    d.rounded_rectangle((fx + sw + 20, fy, fx + 2 * sw + 20, fy + 90), 16, outline=C(INK2, 0.5), width=3)
    T(d, (fx + 1.5 * sw + 20, fy + 45), 'empty', S(24, 600), INK2, 0.6, 'mm')
    # back row: us
    by = fy + 108
    d.rounded_rectangle((x + 25, by, x + w - 25, by + 92), 16, fill=C(INK2, 0.12), outline=C(INK2, 0.5), width=3)
    for k in range(3):
        cx = x + 25 + (w - 50) * (k + 0.5) / 3
        d.ellipse((cx - 15, by + 12, cx + 15, by + 42), fill=C(STAMP, 1)); d.rounded_rectangle((cx - 24, by + 46, cx + 24, by + 80), 14, fill=C(STAMP, 1))
    T(d, (x + w / 2, by + 116), 'US: SAFE IN THE BACK', M(22, 800), INK2, 1, 'mm')


def s_info(d, t):
    T(d, (L, 322), 'HANDOVERISM, EXPLAINED', M(26, 800), TITLE_ACC, 1, 'lm')
    ft = fit(D, 'WE RIDE. AI STEERS.', R - L, 96)
    T(d, (L, 346), 'WE RIDE. ', ft, GLASS_TXT, 1); T(d, (L + tw('WE RIDE. ', ft), 346), 'AI STEERS.', ft, TITLE_ACC, 1)
    # car on the left, the plain definition on the right
    cw, ch = 330, 345; cy = 478
    car(d, L, cy, cw, ch)
    tx = L + cw + 36; mw = R - tx
    f = S(37, 500); fb = S(37, 800)
    yy = para(d, DONE, 0, tx, cy + 4, "Handoverism is the idea that humans survive the age of AI, but let AI decide where our future goes.", fb, GLASS_TXT, mw, 47)
    para(d, DONE, 0, tx, yy + 14, "Like riding in the back seat for good: you're safe, but someone else picks the road.", f, GLASS_TXT, mw, 47)
    # one real case, told in full
    y0 = cy + ch + 22; tag = 'A SMALL REAL VERSION: KINGSLAND, GEORGIA'
    body = ("The city manager used ChatGPT in almost 2,000 chats over three years, including to write local laws. "
            "One water rule it drafted passed almost word for word two weeks later, with a $25 yearly fee "
            "the city's water chief says should have been one-time. The city says people review every rule.")
    fs = S(35, 500); lines = wrap(body, fs, R - L - 60); h2 = 78 + len(lines) * 44 + 14
    d.rounded_rectangle((L, y0, R, y0 + h2), 24, fill=C(PAPER, 1))
    tf = fit(lambda z: M(z, 800), tag, R - L - 92, 24)
    d.rounded_rectangle((L + 30, y0 + 20, L + 62 + tw(tag, tf), y0 + 62), 21, fill=C(STAMP, 1))
    T(d, (L + 46, y0 + 41), tag, tf, WHITE, 1, 'lm')
    for k, ln in enumerate(lines): T(d, (L + 30, y0 + 78 + k * 44), ln, fs, INK2, 1)
    yb = y0 + h2 + 14
    assert yb + 140 <= THEME_BOX_HERE[3], yb   # sources line must stay inside the box
    d.rounded_rectangle((L, yb, R, yb + 104), 22, fill=C(BAR, 1))
    l1 = "Critics' worry: no robot takeover, just one \"yes\" at a time."
    l2 = 'The big question: should people keep the wheel?'
    T(d, (L + 30, yb + 29), l1, fit(lambda z: S(z, 800), l1, R - L - 60, 36), INK2, 1, 'lm')
    T(d, (L + 30, yb + 75), l2, fit(lambda z: S(z, 600), l2, R - L - 60, 36), INK2, 1, 'lm')
    src = "SOURCES: RUXANDRA TESLO, NOV 2026 · TRANSFORMER / RAW STORY · DESERET NEWS, DEC 2026"
    T(d, (L, yb + 126), src, fit(lambda z: M(z, 700), src, R - L, 20), MUTE, 1, 'lm')


SLIDES = [s_hook, s_info]
