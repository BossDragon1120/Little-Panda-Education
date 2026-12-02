#!/usr/bin/env python3
"""Explainer Carousel renderer (Little Panda Studio house look, swipe format).

Makes the slides for a TikTok photo carousel: 1080x1920 PNGs that viewers swipe through.
It reuses the Course Explainer look and drawing helpers, so a carousel and a video on the
same idea look like one series. Each carousel is a small Python file that defines META and
SLIDES (see examples/). Usage:

  python3 explainer_carousel.py examples/daemon.py            # writes <output>/01.png ... and sheet.png
  python3 explainer_carousel.py examples/daemon.py --photo sf.jpg --scale 0.86 --alpha 150 --out out/daemon-sf
      photo background, smaller and more see-through text card (scale 0.6-1.0, alpha 0-255; default 1.0 / 214)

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
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'course-explainer-video'))
import course_explainer as ce
from course_explainer import *  # look, palette, fonts and helpers: T, rise, para, box, chip, node, arrow, check, fit, wrap, label, title

DONE = 99.0           # draw every slide fully built
SAFE_BOTTOM = 1370    # keep slide content above this line: the swipe cue sits below it, TikTok's caption below that
CAROUSEL = None       # the loaded carousel module


def chrome(d, i, n):
    """Series label, slide counter, one progress segment per slide, and the swipe cue."""
    meta = CAROUSEL.META
    T(d, (X0 - 20, 238), meta.get('series', 'LITTLE PANDA'), M(30, 800), WHITE, 1, 'lm')
    T(d, (X1 + 20, 238), f'{i + 1} / {n}', M(28, 700), (225, 228, 240), 1, 'rm')
    gap = 8; sw = (X1 - X0 + 40 - gap * (n - 1)) / n
    for k in range(n):
        x = X0 - 20 + k * (sw + gap)
        d.rounded_rectangle((x, 292, x + sw, 299), 3, fill=(255, 255, 255, 255 if k <= i else 90))
    if i < n - 1:
        T(d, (X1 - 56, 1400), meta.get('swipe', 'SWIPE'), M(26, 800), ACC, 1, 'rm')
        arrow(d, X1 - 44, 1400, X1, 1400, ACC, 1, w=4, head=13)  # drawn: the mono font has no arrow glyph


def load(path):
    global CAROUSEL
    sys.modules.setdefault('explainer_carousel', sys.modules[__name__])
    spec = importlib.util.spec_from_file_location('carousel', path)
    CAROUSEL = importlib.util.module_from_spec(spec); spec.loader.exec_module(CAROUSEL)
    n = len(CAROUSEL.SLIDES)
    assert 4 <= n <= 10, f'{n} slides: keep a carousel to 4-10 slides'
    ce.build_static()


def photo_base(scale, alpha):
    """Background photo with a smaller, more see-through frosted card. Returns (base, card box)."""
    bg = ce.make_bg()  # uses BG (the photo), cropped to 9:16
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    for y in range(0, 400): sd.line((0, y, W, y), fill=(0, 0, 0, int(130 * (1 - y / 400))))
    base = Image.alpha_composite(bg.convert('RGBA'), shade)
    cw, chh = int((PX1 - PX0) * scale), int((PY1 - PY0) * scale)
    x0 = (W - cw) // 2; y0 = max(330, min(1445 - chh, 330 + (1445 - 330 - chh) // 2))
    box_ = (x0, y0, x0 + cw, y0 + chh)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 12, x0 + cw, y0 + chh + 12), int(44 * scale), fill=(0, 0, 0, 80))
    base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(18)))
    region = bg.crop(box_).filter(ImageFilter.GaussianBlur(22))
    frost = Image.alpha_composite(region.convert('RGBA'), Image.new('RGBA', region.size, (250, 250, 253, alpha)))
    mask = Image.new('L', region.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, chh - 1), int(44 * scale), fill=255)
    base.paste(frost, (x0, y0), mask)
    ImageDraw.Draw(base).rounded_rectangle(box_, int(44 * scale), outline=(255, 255, 255, 200), width=2)
    return base, box_


def render(outdir, scale=1.0, alpha=214):
    os.makedirs(outdir, exist_ok=True)
    n, files = len(CAROUSEL.SLIDES), []
    themed = callable(CAROUSEL.META.get('base')) and callable(CAROUSEL.META.get('chrome'))
    photo = not themed and (scale != 1.0 or alpha != 214)
    if photo: pbase, (cx0, cy0, cx1, cy1) = photo_base(scale, alpha)
    if themed: tbase = CAROUSEL.META['base']().convert('RGBA')
    for i, slide in enumerate(CAROUSEL.SLIDES):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        if themed:
            CAROUSEL.META['chrome'](d, i, n); slide(d, DONE)
            img = Image.alpha_composite(tbase, lay)
        elif not photo:
            chrome(d, i, n); slide(d, DONE)
            img = Image.alpha_composite(ce.BASE, lay)
        else:
            slide(d, DONE)  # drawn at full size on the panel, then shrunk onto the card
            top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); chrome(ImageDraw.Draw(top), i, n)
            card = top.crop((PX0, PY0, PX1, PY1)); content = lay.crop((PX0, PY0, PX1, PY1))  # card keeps the swipe cue
            card = Image.alpha_composite(card, content).resize((cx1 - cx0, cy1 - cy0), Image.LANCZOS)
            header = top.crop((0, 0, W, PY0))
            img = pbase.copy(); img.alpha_composite(header, (0, 0)); img.alpha_composite(card, (cx0, cy0))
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
