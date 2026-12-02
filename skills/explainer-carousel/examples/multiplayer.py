"""Single-player vs multiplayer AI (AI). One slide per difference.
Look: "player select" - a video-game versus screen. Cream 1P panel over a violet MULTIPLAYER panel,
coral VS badge on the seam, pixel-font labels, pixel-block progress. A photo (--photo) is duotoned
into the palette so any picture looks on-brand and the text stays readable.
Source: Learn-and-Reflect research/ai/single-vs-multiplayer-agents.md. Every fact on screen comes from that note.
Render: python3 ../explainer_carousel.py multiplayer.py [--photo /path/photo.jpg --out out/multiplayer-photo]
"""
import os
from PIL import Image, ImageOps, ImageFilter
from explainer_carousel import *

NIGHT = (20, 17, 43); VIOLET = (98, 66, 245); CREAM = (246, 241, 232); CORAL = (255, 107, 74); SOFT = (196, 188, 255)
L, R = 60, 1020   # content edges for this look

@lru_cache(None)
def P(s): return ImageFont.truetype(f'{FD}/fontsource-press-start-2p/files/press-start-2p-latin-400-normal.woff', s)

def base():
    p = os.environ.get('BG')
    if p and os.path.exists(p):
        im = Image.open(p).convert('RGB'); s = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)); l = (im.width - W) // 2; t = (im.height - H) // 2
        g = ImageOps.autocontrast(im.crop((l, t, l + W, t + H)).convert('L'), cutoff=2)
        bg = ImageOps.colorize(g, black=NIGHT, white=(150, 120, 255)).filter(ImageFilter.GaussianBlur(2))
        dim = Image.new('RGBA', (W, H), NIGHT + (120,))
        return Image.alpha_composite(bg.convert('RGBA'), dim)
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=tuple(int(NIGHT[i] + ((48, 30, 120)[i] - NIGHT[i]) * k) for i in range(3)))
    for y in range(60, H, 60):             # faint arcade grid
        for x in range(60, W, 60): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(70, 60, 130))
    return im

def chrome(d, i, n):
    T(d, (L, 250), 'AI, DECODED', M(30, 800), CREAM, 1, 'lm')
    T(d, (R, 250), f'{i + 1:02d}/{n:02d}', P(22), CORAL, 1, 'rm')
    bw, gap = 22, 8
    for k in range(n):
        x = L + k * (bw + gap); d.rectangle((x, 290, x + bw, 290 + bw), fill=CORAL if k <= i else (70, 60, 130))
    if i < n - 1:
        T(d, (R - 44, 1440), 'SWIPE', P(20), CORAL, 1, 'rm')
        d.polygon([(R - 26, 1428), (R - 26, 1452), (R, 1440)], fill=CORAL)

META = {'series': 'AI, DECODED', 'output': 'out/multiplayer', 'base': base, 'chrome': chrome}

def person(d, cx, cy, s, col, a=1):
    d.ellipse((cx - 11 * s, cy - 30 * s, cx + 11 * s, cy - 8 * s), fill=C(col, a))
    d.rounded_rectangle((cx - 19 * s, cy - 2 * s, cx + 19 * s, cy + 26 * s), int(12 * s), fill=C(col, a))
def team(d, cx, cy, s, col):
    for dx in (-26, 26): person(d, cx + dx * s, cy + 4 * s, 0.8 * s, col, 0.55)
    person(d, cx, cy, s, col)

def vs(d, cx, cy, r=62):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CORAL, outline=NIGHT, width=8)
    T(d, (cx + 3, cy + 3), 'VS', P(34), NIGHT, 1, 'mm')

def panel(d, y, h, fill, tag, name, text, ink, sub, icon):
    d.rounded_rectangle((L, y, R, y + h), 36, fill=fill)
    T(d, (L + 40, y + 50), tag, P(24), sub, 1, 'lm'); T(d, (L + 40 + tw(tag, P(24)) + 22, y + 50), name, M(28, 800), sub, 1, 'lm')
    icon(d, R - 80, y + 60, 1.3, sub)
    f = S(50, 800)
    for k, ln in enumerate(wrap(text, f, R - L - 80)): T(d, (L + 40, y + 108 + k * 64), ln, f, ink, 1)

def compare(d, t, num, kicker, head, solo, multi, src):
    T(d, (L, 390), f'LEVEL {num:02d} · {kicker}', P(20), CORAL, 1, 'lm')
    T(d, (L, 430), head, fit(D, head, R - L, 120), CREAM, 1)
    f = S(50, 800); hs = [150 + len(wrap(x, f, R - L - 80)) * 64 for x in (solo, multi)]
    room = 1360 - 600 - (hs[0] + 40 + hs[1]); y1 = 600 + max(0, room // 2); y2 = y1 + hs[0] + 40
    assert y2 + hs[1] < 1370, f'level {num}: panels run too long'
    panel(d, y1, hs[0], CREAM, '1P', 'SINGLE-PLAYER', solo, NIGHT, VIOLET, lambda d, x, y, s, c: person(d, x, y, s, c))
    panel(d, y2, hs[1], VIOLET, '2P+', 'MULTIPLAYER', multi, WHITE, CREAM, team)
    vs(d, (L + R) / 2, y2 - 20)
    T(d, (L, 1390), src, fit(lambda z: M(z, 700), src, R - L - 200, 20), SOFT, 1, 'lm')

ACADEMY = 'SOURCE: CLAUDE ACADEMY'
TAG = 'SOURCE: CLAUDE, “AGENT IDENTITY IN CLAUDE TAG”'

def s_cover(d, t):
    T(d, (L, 400), 'PLAYER SELECT', P(26), CORAL, 1, 'lm')
    T(d, (L, 470), 'IS YOUR AI', fit(D, 'IS YOUR AI', R - L, 150), CREAM, 1)
    d.rounded_rectangle((L, 690, R, 900), 36, fill=CREAM)
    T(d, (L + 40, 795), 'SINGLE-PLAYER', fit(D, 'SINGLE-PLAYER', R - L - 240, 130), NIGHT, 1, 'lm'); person(d, R - 100, 800, 2.0, VIOLET)
    d.rounded_rectangle((L, 960, R, 1170), 36, fill=VIOLET)
    T(d, (L + 40, 1065), 'MULTIPLAYER?', fit(D, 'MULTIPLAYER?', R - L - 240, 130), WHITE, 1, 'lm'); team(d, R - 110, 1070, 2.0, CREAM)
    vs(d, (L + R) / 2, 930, 70)
    para(d, DONE, 0, L, 1230, 'Six differences, one per swipe.', S(48, 800), CREAM, R - L, 62)

def s_identity(d, t): compare(d, t, 1, 'IDENTITY', 'WHO IS IT?', 'An extension of you.', 'Operates as itself, with its own identity.', ACADEMY)
def s_creds(d, t): compare(d, t, 2, 'CREDENTIALS', 'WHOSE KEYS?', 'Signs in with your accounts: your Drive, your GitHub, your calendar.', 'Has its own accounts. It posts as the app, not as you.', TAG)
def s_context(d, t): compare(d, t, 3, 'CONTEXT', 'WHAT DOES IT KNOW?', 'What you know, from your own accounts.', 'Context shared across the team. What it learns in a private channel stays there.', ACADEMY + ' · CLAUDE TAG')
def s_memory(d, t): compare(d, t, 4, 'MEMORY', 'WHO TEACHES IT?', 'Each person rebuilds the same context with their own AI.', 'Its memory builds up from everyone who works with it.', ACADEMY + ' · THOUGHTSPOT')
def s_access(d, t): compare(d, t, 5, 'ACCESS', 'WHAT CAN IT DO?', 'Whatever you can do.', 'What the team decides: read-only in one channel, write access in another.', ACADEMY + ' · CLAUDE TAG')
def s_logs(d, t): compare(d, t, 6, 'LOGS', 'WHO DID THAT?', 'It acts with your access, on your behalf.', 'Every action is logged under its own name. Revoke its identity and its access ends everywhere.', TAG)

def s_close(d, t):
    T(d, (L, 390), 'CHOOSE YOUR MODE', P(20), CORAL, 1, 'lm')
    T(d, (L, 430), 'WHICH ONE IS YOURS?', fit(D, 'WHICH ONE IS YOURS?', R - L, 120), CREAM, 1)
    para(d, DONE, 0, L, 610, 'Most AI starts single-player: one person typing alone into a chat window.', S(46, 800), CREAM, R - L, 60)
    para(d, DONE, 0, L, 810, 'Multiplayer is when the agent joins the team, with its own keys, shared context and a memory everyone builds.', S(46, 800), CREAM, R - L, 60)
    d.rounded_rectangle((L, 1120, R, 1320), 36, fill=CORAL)
    T(d, ((L + R) / 2, 1185), 'COMMENT: 1P OR MULTIPLAYER?', fit(P, 'COMMENT: 1P OR MULTIPLAYER?', R - L - 80, 26), NIGHT, 1, 'mm')
    T(d, ((L + R) / 2, 1260), 'Save this for your next AI rollout', S(38, 800), NIGHT, 1, 'mm')
    T(d, (L, 1390), 'SOURCE: ATLASSIAN, “THE END OF SINGLE-PLAYER AI”', M(20, 700), SOFT, 1, 'lm')

SLIDES = [s_cover, s_identity, s_creds, s_context, s_memory, s_access, s_logs, s_close]
