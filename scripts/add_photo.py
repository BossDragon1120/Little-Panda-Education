#!/usr/bin/env python3
"""Add one of Dana's photos to assets/photos/, safe for a public repo.

Rotates it the right way up, drops ALL metadata (EXIF, including GPS location, camera and
time), resizes so the short side is at most 1440 px (plenty for a 1080x1920 slide), and saves
a clean JPEG. Prints the path to use with --photo.

Usage: python scripts/add_photo.py /path/to/IMG_1234.jpeg cliffs-and-water
"""
import pathlib, re, sys
from PIL import Image, ImageOps

src, name = sys.argv[1], sys.argv[2]
name = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
dst = pathlib.Path(__file__).resolve().parent.parent / 'assets' / 'photos' / f'{name}.jpg'
assert not dst.exists(), f'{dst.name} already exists: pick another name'

im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')   # apply rotation, then forget it
s = min(1.0, 1440 / min(im.size))
if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
clean = Image.frombytes('RGB', im.size, im.tobytes())   # pixels only: no metadata carried over
dst.parent.mkdir(parents=True, exist_ok=True)
clean.save(dst, 'JPEG', quality=88, optimize=True)
with Image.open(dst) as check: assert len(check.getexif()) == 0, 'metadata survived'
print(dst)
