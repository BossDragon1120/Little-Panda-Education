"""Post-quantum cryptography, for a layman (AI CONCEPTS / tech). 2-slide post Dana asked for: a teaser hook,
then one infographic.
Look: "lattice vault" - midnight background with a faint dot lattice (the math many new locks are built on),
padlocks as the visual. Quantum threat = electric violet, new locks = cyan, keys/labels = brass gold.
Anton heads, Inter body. With --photo the photo stays natural behind smoked glass, palette from the photo.
Sources (every fact on screen):
  - NIST, Post-Quantum Cryptography project: first three PQC standards FIPS 203 (ML-KEM), 204 (ML-DSA),
    205 (SLH-DSA) finalized August 2024. https://csrc.nist.gov/Projects/Post-Quantum-Cryptography
  - NIST IR 8547 (final Oct 2026): quantum-vulnerable algorithms (RSA, ECC) deprecated after 2030, disallowed
    after 2035. https://www.encryptionconsulting.com/nist-ir-8547-final-pqc-transition/
  - Apple Security, "iMessage with PQ3" (Feb 21 2024; shipped iOS 17.4): describes "harvest now, decrypt later":
    attackers "collect large amounts of today's encrypted data and file it all away for future reference".
    https://security.apple.com/blog/imessage-pq3/
  - Google Security blog / Gidney 2025 (arXiv 2505.15917): RSA-2048 could be broken by ~1 million noisy qubits
    in about a week (2019 estimate: 20 million); today's machines with relevant error rates have ~100-1,000.
    https://blog.google/security/tracking-cost-of-quantum-factori/
Render (2 slides):
  MIN_SLIDES=2 python3 ../explainer_carousel.py pqc.py --out out/pqc
  MIN_SLIDES=2 python3 ../explainer_carousel.py pqc.py --photo /path/photo.jpg --out out/pqc-photo
"""
import os
from PIL import ImageOps
from explainer_carousel import *

# midnight, ice white, quantum violet (threat), cyan (new locks), brass gold, faint
INKD, DEEP, ICE, VIO, CYAN, GOLD, FAINT = (24, 26, 58), (8, 9, 24), (240, 242, 255), (182, 140, 255), (84, 224, 240), (246, 200, 96), (150, 156, 190)
L, R = 70, 1010


if os.environ.get('PALETTE') == 'victorian':
    # Dana's Victorian photo (red brick + navy siding, white ornate trim, wreath balcony): navy glass from
    # the siding, trim white text, brick red for the quantum threat, sky blue for the new locks, brass labels
    DEEP, ICE, VIO, CYAN, GOLD, FAINT = (24, 30, 50), (250, 247, 240), (232, 128, 104), (164, 204, 248), (236, 200, 132), (176, 184, 204)
if os.environ.get('PALETTE') == 'fortmason':
    # Dana's foggy Fort Mason photo (Golden Gate in fog, red roofs, cream piers, jade water), light version:
    # fog-cream glass, deep slate-green text, roof red for the quantum threat, water jade for the new locks
    DEEP, ICE, VIO, CYAN, GOLD, FAINT = (247, 244, 236), (28, 42, 40), (178, 62, 44), (30, 116, 100), (150, 104, 40), (112, 122, 118)


def trimmed(p):
    """TOP_CUT / BOTTOM_CUT (fractions) trim the photo before it's fitted, which zooms in: used to lift the
    bridge above the panel and push clutter (a parked truck) out of frame."""
    tc, bc = float(os.environ.get('TOP_CUT', 0)), float(os.environ.get('BOTTOM_CUT', 0))
    if not (tc or bc): return p
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    im = im.crop((0, int(im.height * tc), im.width, int(im.height * (1 - bc))))
    out = '/tmp/pqc-bg-trimmed.jpg'; im.save(out, quality=95); return out


def base():
    global DEEP, ICE, VIO, CYAN, GOLD
    p = os.environ.get('BG')
    crop = (float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5)))
    if p and os.path.exists(p) and os.environ.get('PALETTE') == 'fortmason':
        return photo_glass(trimmed(p), META['box'], int(os.environ.get('PLATE_A', 210)), crop, DEEP, VIO)
    if p and os.path.exists(p) and os.environ.get('PALETTE') == 'victorian':
        return photo_glass(p, META['box'], int(os.environ.get('PLATE_A', 190)), crop, DEEP, GOLD)
    if p and os.path.exists(p):
        pc = photo_colors(p); DEEP, ICE, VIO, CYAN = pc['dark'], pc['text'], pc['accent'], pc['accent2']
        crop = (float(os.environ.get('CROP_X', 0.5)), float(os.environ.get('CROP_Y', 0.5)))
        return photo_glass(p, META['box'], int(os.environ.get('PLATE_A', 160)), crop, DEEP, GOLD)
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        k = 1 - abs(y / H - 0.45) * 2; k = max(k, 0); d.line((0, y, W, y), fill=tuple(int(DEEP[i] + (INKD[i] - DEEP[i]) * k) for i in range(3)))
    bg = bg.convert('RGBA'); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # a skewed dot lattice: the kind of math grid many post-quantum locks are built on
    for r in range(-2, 40):
        for c in range(-2, 24):
            x = c * 56 + r * 18; y = r * 56
            if 0 <= x <= W and 0 <= y <= H:
                a = 0.10 + 0.10 * ((r * 7 + c * 3) % 5 == 0)
                d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C(CYAN if (r + c) % 9 else VIO, a))
    for x, y, col, sh in ((140, 140, VIO, True), (940, 1790, CYAN, False)):
        padlock(d, x, y, col, 0.16, s=0.8, open_=sh)
    return Image.alpha_composite(bg, ov)


def padlock(d, cx, cy, col, a=1.0, s=1.0, open_=False, fill=None):
    """A padlock centred at (cx, cy). open_=True lifts and swings the shackle (a picked lock)."""
    bw, bh, sw = 150 * s, 120 * s, 16 * s
    x0, y0 = cx - bw / 2, cy - bh / 2 + 30 * s
    lift = 34 * s if open_ else 0
    # shackle: an arch drawn as a thick arc plus two legs
    ax0, ax1 = cx - 50 * s, cx + 50 * s; top = y0 - 92 * s - lift
    d.arc((ax0, top, ax1, top + 100 * s), 180, 360, fill=C(col, a), width=int(sw))
    d.line((ax0 + sw / 2, top + 50 * s, ax0 + sw / 2, y0 + 6 * s - (lift if open_ else 0)), fill=C(col, a), width=int(sw))
    d.line((ax1 - sw / 2, top + 50 * s, ax1 - sw / 2, y0 + 6 * s), fill=C(col, a), width=int(sw))
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 20 * s, fill=C(fill or col, a))
    kc = DEEP if not fill else col   # keyhole
    d.ellipse((cx - 13 * s, y0 + 34 * s, cx + 13 * s, y0 + 60 * s), fill=C(kc, a))
    d.polygon(((cx - 8 * s, y0 + 52 * s), (cx + 8 * s, y0 + 52 * s), (cx + 5 * s, y0 + 88 * s), (cx - 5 * s, y0 + 88 * s)), fill=C(kc, a))


def chrome(d, i, n):
    T(d, (L, 250), 'TECH, EXPLAINED', M(30, 800), ICE, 1, 'lm')
    T(d, (R, 250), f'{i + 1} / {n}', M(26, 700), GOLD, 1, 'rm')
    seg = (R - L) / n
    for k in range(n): d.rounded_rectangle((L + k * seg + 4, 288, L + (k + 1) * seg - 4, 296), 4, fill=C(GOLD if k <= i else FAINT, 1 if k <= i else 0.35))


META = {'series': 'TECH, EXPLAINED', 'output': 'out/pqc', 'base': base, 'chrome': chrome, 'box': (30, 200, 1050, 1670)}


def s_hook(d, t):
    T(d, (L, 470), 'A QUICK TECH IDEA', M(26, 800), GOLD, 1, 'lm')
    y = 510; rows = (("THE LOCKS ON", ICE), ("YOUR TEXTS", ICE), ("AND BANK", ICE), ("MAY HAVE AN", ICE), ("EXPIRY DATE.", VIO))
    fh = min((fit(D, ln, 660, 150) for ln, _ in rows), key=lambda f: f.size)
    for ln, col in rows:
        T(d, (L, y), ln, fh, col, 1); y += fh.size + 14
    T(d, (L, y + 40), 'A new kind of computer could', S(50, 700), ICE, 1)
    T(d, (L, y + 102), 'pick them. The fix has a name.', S(50, 700), CYAN, 1)
    padlock(d, 885, 760, VIO, 1, s=1.0, open_=True)
    padlock(d, 885, 1060, ICE, 0.35, s=0.7)
    yb = y + 210; assert yb + 70 < 1630, yb
    d.rounded_rectangle((L, yb, L + 470, yb + 70), 35, fill=GOLD)
    T(d, (L + 36, yb + 35), 'SWIPE FOR WHY', M(30, 800), DEEP, 1, 'lm'); arrow(d, L + 340, yb + 35, L + 430, yb + 35, DEEP, 1, w=6, head=18)


def s_info(d, t):
    T(d, (L, 336), 'POST-QUANTUM CRYPTOGRAPHY', M(26, 800), GOLD, 1, 'lm')
    ft = fit(D, 'NEW LOCKS, NEW MATH.', R - L, 104)
    T(d, (L, 362), 'NEW LOCKS, ', ft, ICE, 1); T(d, (L + tw('NEW LOCKS, ', ft), 362), 'NEW MATH.', ft, CYAN, 1)
    f = S(37, 500); fb = S(37, 800)
    y = para(d, DONE, 0, L, 522, "The little padlock next to a website's address uses a math puzzle. Normal computers would need far too long to crack it.", f, ICE, R - L, 46)
    y = para(d, DONE, 0, L, y + 10, "A big enough quantum computer could solve it fast, like a master key. Post-quantum cryptography swaps in new puzzles it isn't known to crack, and they run on the phones we already have.", fb, ICE, R - L, 46)
    # why now: steal now, open later
    y0 = y + 22; tag = 'WHY NOW: STEAL NOW, OPEN LATER'
    body = ("Spies can copy locked data today and store it until a quantum computer can open it. "
            "So Apple added the new locks to iMessage in 2024.")
    fs = S(35, 600); lines = wrap(body, fs, R - L - 60); h2 = 76 + len(lines) * 44 + 14
    d.rounded_rectangle((L, y0, R, y0 + h2), 22, fill=VIO)
    d.rounded_rectangle((L + 30, y0 + 18, L + 62 + tw(tag, M(24, 800)), y0 + 58), 20, fill=DEEP)
    T(d, (L + 46, y0 + 38), tag, M(24, 800), VIO, 1, 'lm')
    for k, ln in enumerate(lines): T(d, (L + 30, y0 + 76 + k * 44), ln, fs, DEEP, 1)
    # how close: qubits today vs needed
    yc = y0 + h2 + 16; tag2 = 'HOW CLOSE? NOT YET'
    body2 = "Quantum bits a machine would need to crack a common lock in about a week (Google, 2025):"
    fs2 = S(33, 500); l2s = wrap(body2, fs2, R - L - 60); bh = 62; h3 = 74 + len(l2s) * 42 + 2 * bh + 12
    d.rounded_rectangle((L, yc, R, yc + h3), 22, fill=DEEP + (225,), outline=C(CYAN, 1), width=3)
    d.rounded_rectangle((L + 30, yc + 18, L + 62 + tw(tag2, M(24, 800)), yc + 58), 20, fill=CYAN)
    T(d, (L + 46, yc + 38), tag2, M(24, 800), DEEP, 1, 'lm')
    for k, ln in enumerate(l2s): T(d, (L + 30, yc + 74 + k * 42), ln, fs2, ICE, 1)
    yb = yc + 74 + len(l2s) * 42 + 6; bx0, bx1 = L + 250, R - 250
    for k, (lab, frac, val, col) in enumerate((('TODAY', 0.0015, '100-1,000', GOLD), ('NEEDED', 1.0, '~1,000,000', VIO))):
        yy = yb + k * bh
        T(d, (L + 30, yy + 28), lab, M(26, 800), col, 1, 'lm')
        d.rounded_rectangle((bx0, yy + 8, bx1, yy + 48), 12, fill=C(FAINT, 0.18))
        d.rounded_rectangle((bx0, yy + 8, max(bx0 + 14, bx0 + (bx1 - bx0) * frac), yy + 48), 12, fill=C(col, 1))
        T(d, (R - 30, yy + 28), val, M(30, 800), col, 1, 'rm')
    # timeline
    yt = yc + h3 + 64
    T(d, (L, yt - 34), 'THE US PLAN (NIST, THE STANDARDS AGENCY)', M(22, 800), FAINT, 1, 'lm')
    pts = (('2024', 'New locks\npublished', CYAN), ('2030', 'Old locks\nphased out', GOLD), ('2035', 'Old locks\nretired', VIO))
    d.line((L + 20, yt, R - 20, yt), fill=C(FAINT, 0.6), width=3)
    for k, (yr, txt, col) in enumerate(pts):
        x = L + 20 + k * (R - L - 40) / 2; anc = ('lm', 'mm', 'rm')[k]
        d.ellipse((x - 11, yt - 11, x + 11, yt + 11), fill=col)
        T(d, (x, yt + 40), yr, M(30, 800), col, 1, anc)
        for j, ln in enumerate(txt.split('\n')): T(d, (x, yt + 80 + j * 36), ln, S(30, 600), ICE, 1, anc)
    assert yt + 190 < 1670, yt
    src = 'SOURCES: NIST 2024, IR 8547 · APPLE 2024 · GOOGLE 2025'
    T(d, (L, yt + 170), src, fit(lambda z: M(z, 700), src, R - L, 20), FAINT, 1, 'lm')


SLIDES = [s_hook, s_info]
