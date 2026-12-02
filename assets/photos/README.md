# Photos

Every photo used in a Little Panda post, so any post can be re-rendered later. Only photos I took myself.

Add a photo with:

```bash
python scripts/add_photo.py /path/to/IMG_1234.jpeg <short-name>
```

The script turns the photo the right way up, **removes all metadata** (including GPS location, camera and time, since this repo is public), and resizes it so the short side is 1440 px. Use it with `--photo assets/photos/<short-name>.jpg`.

| Photo | Used in |
|---|---|
| `bar-interior.jpg` | Daemon and Git carousels, photo versions (frosted look) |
| `cliffs-and-water.jpg` | Single-player vs multiplayer carousel (`PALETTE=cliffs`) |
