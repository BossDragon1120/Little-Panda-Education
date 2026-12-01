#!/usr/bin/env python3
"""Explainer Carousel renderer (Little Panda Studio house look, swipe format).

Makes the slides for a TikTok photo carousel: 1080x1920 PNGs that viewers swipe through.
It reuses the Course Explainer look and drawing helpers, so a carousel and a video on the
same idea look like one series. Each carousel is a small Python file that defines META and
SLIDES (see examples/). Usage:

  python3 explainer_carousel.py examples/daemon.py            # writes <output>/01.png ... and sheet.png

A slide is `def s_name(d, t)`, exactly like a Course Explainer scene. It's drawn once with
t = DONE, so every fade has finished: the slide is the scene's final frame. That means a
video scene can become a slide, and a slide can be animated later for a video.

Env: FONT_DIR (default ~/dd-fonts), BG=/path/photo.jpg to swap the background for a photo.
"""
import sys, os, importlib.util
from PIL import Image, ImageDraw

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


def render(outdir):
    os.makedirs(outdir, exist_ok=True)
    n, files = len(CAROUSEL.SLIDES), []
    for i, slide in enumerate(CAROUSEL.SLIDES):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        chrome(d, i, n); slide(d, DONE)
        p = os.path.join(outdir, f'{i + 1:02d}.png')
        Image.alpha_composite(ce.BASE, lay).convert('RGB').save(p, optimize=True); files.append(p)
    # contact sheet for review: every slide side by side
    tw_, th_ = 270, 480; cols = min(n, 5); rows = (n + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw_ + (cols + 1) * 16, rows * th_ + (rows + 1) * 16), (236, 238, 244))
    for k, p in enumerate(files):
        im = Image.open(p).resize((tw_, th_))
        sheet.paste(im, (16 + (k % cols) * (tw_ + 16), 16 + (k // cols) * (th_ + 16)))
    sp = os.path.join(outdir, 'sheet.png'); sheet.save(sp)
    return files, sp


if __name__ == '__main__':
    load(sys.argv[1])
    out = os.path.abspath(CAROUSEL.META.get('output', 'carousel'))
    files, sheet = render(out)
    print('\n'.join(files)); print(sheet)
