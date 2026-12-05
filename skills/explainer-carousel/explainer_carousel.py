#!/usr/bin/env python3
"""Explainer Carousel renderer (Little Panda Studio house look, swipe format).

Makes the slides for a TikTok photo carousel: 1080x1920 PNGs that viewers swipe through.
It reuses the Course Explainer look and drawing helpers, so a carousel and a video on the
same idea look like one series. Each carousel is a small Python file that defines META and
SLIDES (see examples/). Usage:

  python3 explainer_carousel.py examples/daemon.py            # writes <output>/01.png ... and sheet.png
  python3 explainer_carousel.py examples/daemon.py --photo ../../../assets/photos/<photo>.jpg --alpha 150 --out out/daemon-photo
      photo background; --alpha makes the frosted card more see-through (0-255, default 214); --scale (<1) shrinks it further

Every slide is laid out in design coordinates, then its whole text layer is scaled into SAFE, the
band of the screen TikTok doesn't cover. The background always fills the screen.

A slide is `def s_name(d, t)`, exactly like a Course Explainer scene. It's drawn once with
t = DONE, so every fade has finished: the slide is the scene's final frame. That means a
video scene can become a slide, and a slide can be animated later for a video.

Themes: by default slides sit on the Course Explainer frosted card. A carousel can bring its own
look instead by putting two functions in META: 'base' (returns the 1080x1920 background, and can
read the BG photo path) and 'chrome' (draws the top bar and swipe cue: chrome(d, i, n)). Its
slides then draw on the full canvas. See examples/multiplayer.py.

Env: FONT_DIR (default ~/dd-fonts), BG=/path/photo.jpg to swap the background for a photo.
"""
import sys, os, argparse, importlib.util
from PIL import Image, ImageDraw, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'course-explainer-video'))
import course_explainer as ce
from course_explainer import *  # look, palette, fonts and helpers: T, rise, para, box, chip, node, arrow, check, fit, wrap, label, title

DONE = 99.0           # draw every slide fully built
SAFE_BOTTOM = 1370    # in design coordinates: keep slide content above this line (the swipe cue sits below it)
# TikTok's safe band on the real 1080x1920 screen (same as deal-decoded-video): clear of the
# Following / For You row and search icon at the top, the like/comment/share buttons on the right,
# and the caption at the bottom. Every slide's text layer is scaled to fit inside it.
SAFE = (64, 410, 944, 1430)
FROST_BOX = (PX0, 200, PX1, PY1)   # design area of the frosted look: top bar + panel
THEME_BOX = (30, 200, 1050, 1480)  # default design area of a themed look (override with META['box'])
CAROUSEL = None       # the loaded carousel module


def fit_safe(box, extra=1.0):
    """Where a design box lands on screen: scaled to fit the safe band, centered. Returns (x0, y0, x1, y1)."""
    bw, bh = box[2] - box[0], box[3] - box[1]; sw, sh = SAFE[2] - SAFE[0], SAFE[3] - SAFE[1]
    s = min(sw / bw, sh / bh) * extra; w, h = int(bw * s), int(bh * s)
    x = SAFE[0] + (sw - w) // 2; y = SAFE[1] + (sh - h) // 2
    return (x, y, x + w, y + h)


# ---------- photo backgrounds: adapt the look to whatever photo Dana sends ----------
def _lum(c): return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def _contrast(a, b):
    la, lb = sorted(((_lum(a) / 255) ** 2.2 + 0.05, (_lum(b) / 255) ** 2.2 + 0.05)); return lb / la


def photo_colors(path):
    """Palette pulled from the photo itself, safe to use on a dark glass plate.
    Returns dict: dark (plate tint), text (warm or cool off-white), accent, accent2, warn (a red that reads on it).
    Accents are the photo's most colourful hues, lightened until they pass 6:1 contrast on the plate."""
    import colorsys
    im = Image.open(path).convert('RGB'); im.thumbnail((240, 240))
    q = im.quantize(16, method=Image.Quantize.MEDIANCUT); pal = q.getpalette()[:48]
    counts = sorted(q.getcolors(), reverse=True)
    cols = [(tuple(pal[i * 3:i * 3 + 3]), n) for n, i in counts]
    darkest = min(cols, key=lambda c: _lum(c[0]))[0]
    h, l, sat = colorsys.rgb_to_hls(*[x / 255 for x in darkest])
    dark = tuple(int(255 * x) for x in colorsys.hls_to_rgb(h, 0.05, min(sat, 0.5)))
    warm = sum(c[0] * n for c, n in cols) >= sum(c[2] * n for c, n in cols)
    text = (252, 240, 220) if warm else (236, 242, 250)
    def lift(c):
        hh, ll, ss = colorsys.rgb_to_hls(*[x / 255 for x in c]); ss = max(ss, 0.55)
        while True:
            out = tuple(int(255 * x) for x in colorsys.hls_to_rgb(hh, ll, ss))
            if _contrast(out, dark) >= 6 or ll >= 0.85: return out
            ll += 0.03
    vivid = sorted(cols, key=lambda c: -(colorsys.rgb_to_hsv(*[x / 255 for x in c[0]])[1] * colorsys.rgb_to_hsv(*[x / 255 for x in c[0]])[2]) * (c[1] ** 0.3))
    accent = lift(vivid[0][0]); h1 = colorsys.rgb_to_hls(*[x / 255 for x in accent])[0]
    accent2 = next((lift(c) for c, n in vivid[1:] if min(abs(colorsys.rgb_to_hls(*[x / 255 for x in c])[0] - h1), 1 - abs(colorsys.rgb_to_hls(*[x / 255 for x in c])[0] - h1)) > 0.12), lift((120, 200, 160)))
    return dict(dark=dark, text=text, accent=accent, accent2=accent2, warn=(232, 70, 56))


def photo_glass(path, box, plate_alpha=150, crop=(0.5, 0.5), tint=(16, 11, 8), outline=None):
    """The photo kept in its natural colours, full bleed, with a smoked-glass plate exactly where the
    slide's text layer lands (the safe band). The photo shows above and below the plate, and the plate
    is see-through enough that the photo glows behind the text. crop=(x, y) in 0..1 slides the crop
    window to hide clutter (Dana's rule: crop the photo, don't move the panel)."""
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    l = int((im.width - W) * crop[0]); t = int((im.height - H) * crop[1]); bg = im.crop((l, t, l + W, t + H)).convert('RGBA')
    x0, y0, x1, y1 = fit_safe(box); x0 -= 26; x1 += 26; y0 -= 30; y1 += 20; r = 40
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 14, x1, y1 + 14), r, fill=(0, 0, 0, 120))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(20)))
    region = bg.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(16))
    glass = Image.alpha_composite(region, Image.new('RGBA', region.size, tuple(tint) + (plate_alpha,)))
    mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    bg.paste(glass, (x0, y0), mask)
    if outline: ImageDraw.Draw(bg).rounded_rectangle((x0, y0, x1, y1), r, outline=tuple(outline) + (150,), width=2)
    return bg


def chrome(d, i, n):
    """Series label, slide counter, one progress segment per slide, and the swipe cue (drawn on the panel)."""
    meta = CAROUSEL.META
    T(d, (X0 - 20, 248), meta.get('series', 'LITTLE PANDA'), M(30, 800), INK, 1, 'lm')
    T(d, (X1 + 20, 248), f'{i + 1} / {n}', M(28, 700), DIM, 1, 'rm')
    gap = 8; sw = (X1 - X0 + 40 - gap * (n - 1)) / n
    for k in range(n):
        x = X0 - 20 + k * (sw + gap)
        d.rounded_rectangle((x, 302, x + sw, 309), 3, fill=ACC if k <= i else LINE)
    if i < n - 1:
        T(d, (X1 - 56, 1400), meta.get('swipe', 'SWIPE'), M(26, 800), ACC, 1, 'rm')
        arrow(d, X1 - 44, 1400, X1, 1400, ACC, 1, w=4, head=13)  # drawn: the mono font has no arrow glyph


def load(path):
    global CAROUSEL
    sys.modules.setdefault('explainer_carousel', sys.modules[__name__])
    spec = importlib.util.spec_from_file_location('carousel', path)
    CAROUSEL = importlib.util.module_from_spec(spec); spec.loader.exec_module(CAROUSEL)
    n = len(CAROUSEL.SLIDES)
    lo = int(os.environ.get('MIN_SLIDES', 4))   # MIN_SLIDES=2 only when Dana asks for a short hook + infographic post
    assert lo <= n <= 10, f'{n} slides: keep a carousel to {lo}-10 slides'
    ce.build_static()


def frost_base(rect, alpha):
    """Full-bleed background (gradient, or the BG photo) with a frosted card at rect."""
    bg = ce.make_bg(); x0, y0, x1, y1 = rect; r = int(44 * (x1 - x0) / (PX1 - PX0))
    base = bg.convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 12, x1, y1 + 12), r, fill=(0, 0, 0, 80))
    base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(18)))
    region = bg.crop(rect).filter(ImageFilter.GaussianBlur(22))
    frost = Image.alpha_composite(region.convert('RGBA'), Image.new('RGBA', region.size, (250, 250, 253, alpha)))
    mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    base.paste(frost, (x0, y0), mask)
    ImageDraw.Draw(base).rounded_rectangle(rect, r, outline=(255, 255, 255, 200), width=2)
    return base


def render(outdir, scale=1.0, alpha=214):
    """Draw each slide in design coordinates, then fit its text layer into TikTok's safe band."""
    os.makedirs(outdir, exist_ok=True)
    n, files = len(CAROUSEL.SLIDES), []
    themed = callable(CAROUSEL.META.get('base')) and callable(CAROUSEL.META.get('chrome'))
    box = CAROUSEL.META.get('box', THEME_BOX) if themed else FROST_BOX
    rect = fit_safe(box, scale)
    base = CAROUSEL.META['base']().convert('RGBA') if themed else frost_base(rect, alpha)
    for i, slide in enumerate(CAROUSEL.SLIDES):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        (CAROUSEL.META['chrome'] if themed else chrome)(d, i, n); slide(d, DONE)
        layer = lay.crop(box).resize((rect[2] - rect[0], rect[3] - rect[1]), Image.LANCZOS)
        img = base.copy(); img.alpha_composite(layer, rect[:2])
        p = os.path.join(outdir, f'{i + 1:02d}.png')
        img.convert('RGB').save(p, optimize=True); files.append(p)
    # contact sheet for review: every slide side by side
    tw_, th_ = 270, 480; cols = min(n, 5); rows = (n + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw_ + (cols + 1) * 16, rows * th_ + (rows + 1) * 16), (236, 238, 244))
    for k, p in enumerate(files):
        im = Image.open(p).resize((tw_, th_))
        sheet.paste(im, (16 + (k % cols) * (tw_ + 16), 16 + (k // cols) * (th_ + 16)))
    sp = os.path.join(outdir, 'sheet.png'); sheet.save(sp)
    return files, sp


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('carousel'); ap.add_argument('--photo'); ap.add_argument('--out')
    ap.add_argument('--scale', type=float, default=1.0); ap.add_argument('--alpha', type=int, default=214)
    a = ap.parse_args()
    if a.photo: os.environ['BG'] = a.photo
    load(a.carousel)
    out = os.path.abspath(a.out or CAROUSEL.META.get('output', 'carousel'))
    files, sheet = render(out, a.scale, a.alpha)
    print('\n'.join(files)); print(sheet)
