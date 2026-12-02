---
name: explainer-carousel
description: Use whenever a Little Panda idea should be a swipeable TikTok photo carousel instead of a video - Dana says "slides", "carousel", "swipe post", "photo mode", or wants a quick post without recording a voiceover. Makes 5–8 vertical 1080x1920 slides that tell one story, one beat per swipe, with a hook cover, diagrams, and a closing slide that asks for a save or share - and gives every post its own fresh look drawn from its topic. Pairs with course-explainer-video, which makes the same idea as a watch-through video.
---

# Explainer Carousel

Make a TikTok photo carousel: a handful of slides the viewer swipes through, telling one story. It's the swipe twin of `course-explainer-video`: same drawing helpers and honesty rules, but the viewer sets the pace, there's no voiceover, and **every post gets its own look**.

Why a separate format: swiping makes the viewer act on every slide, each slide can be paused on and saved, and Dana can publish without recording. Whether that actually earns more engagement than a video is an open question, so every carousel is tagged `format: carousel` in its episode file and the engagement analyst compares the two.

## What TikTok photo mode allows
- Slides are **1080×1920** (9:16), PNG for text and graphics. Aim for **5–8 slides**; the renderer refuses fewer than 4 or more than 10.
- Slides are **still images**: photo mode has no animation. Motion comes from the swipe itself, so build the story so each swipe reveals the next beat (a reveal, an answer, a step).
- Viewers can swipe or let the post auto-advance, usually with music Dana picks when she posts.
- **TikTok covers parts of the screen:** the Following / For You row and search icon at the top, the like, comment and share buttons on the right, and the caption at the bottom. The renderer handles this: you lay a slide out in design coordinates (content above y = 1370 in the design), and it scales the whole text layer into the safe band x 64–944, y 410–1430 (the same band `deal-decoded-video` uses). Only the background reaches the edges. Never draw text outside the design box.

## Story shape
| Slide | Job | Notes |
|---|---|---|
| 1. Cover | The hook | The recommended hook from `tiktok-hook`, huge. It must work as a still: it's the thumbnail people decide on. |
| 2. Set-up | What the thing is | Plain words, one picture or diagram |
| 3–5. Story | One beat per slide | Each slide earns the next swipe: end on a question, a reveal, or "here's why". A myth-vs-fact slide works well. |
| Last. Close | Dana's angle + ask | Why she cares (from her take only), then a save or send prompt. "Save this" fits explainers; "send this to…" fits stories. |

One idea per slide, at most about 30 words of body text. If a slide needs more, it's two slides.

## A new look every post
Dana wants each post to look different and interesting, not a template repeated. So design a look for **this** topic, every time:

1. **Find the idea in the subject.** Ask what object or screen from the topic's own world the post could behave like: a video game's player-select screen for single-player vs multiplayer AI, a dictionary card for a word's origin, a subway map for a process, a receipt for a deal's numbers, a lab notebook for an experiment. That idea sets the layout, palette and type.
2. **Check the last few posts.** Read `look:` in the newest episode headers and don't reuse a look, palette or layout from the last 3 posts.
3. **Build it as a theme** in the carousel file: `META['base']` returns the 1080×1920 background (and handles `--photo`, e.g. by duotoning the photo into the palette so any picture looks on-brand), `META['chrome']` draws the top bar and swipe cue, and the slides draw on the full canvas. Extra fonts come from `@fontsource` the same way as the house fonts. [`examples/multiplayer.py`](examples/multiplayer.py) is a full example; the frosted card (`daemon.py`, `git.py`) is just one look among many.
4. **Fit the photo, when there is one.** Take the palette from the photo itself (sample its sky, water, stone, light), keep the photo's natural colours if they're good or duotone it if they fight the design, and put a dark plate behind any text that sits on a busy part of the picture. `multiplayer.py` shows both: `PALETTE=night` duotones, `PALETTE=cliffs` keeps a cliffs-and-water photo natural with teal, rust and sand pulled from it.
5. **Record it:** `look: <short-name>` in the episode header (e.g. `look: player-select`).

What stays the same on every post, whatever the look: the series label, the slide counter and progress, the swipe cue, the safe zones, a source line on every factual slide, body text at 36 px or larger with strong contrast, and the honesty rules below.

## How to make one
1. **Confirm the inputs:** the idea, its source note in Learn-and-Reflect, and the hook Dana chose (if none, use `tiktok-hook` first).
2. **Install fonts once per machine**, the same as `course-explainer-video` (see its SKILL.md). Requires Python 3 with Pillow.
3. **Design the look** (see above), then **write the carousel file** in `examples/<slug>.py`: `META` (`series` label, `output` folder, and the theme's `base` and `chrome`) and `SLIDES`, a list of slide functions. A slide is `def s_name(d, t)`, exactly like a Course Explainer scene, using its helpers (`label`, `title`, `rise`, `para`, `box`, `chip`, `node`, `arrow`, `check`, `fit`, `wrap`). The slide is drawn once, fully built, so a video scene can become a slide and back.
4. **Render:** `python3 explainer_carousel.py examples/<slug>.py` writes `01.png …` and `sheet.png` (all slides side by side) to the output folder.
5. **Look at every slide** at full size, not just the sheet: nothing overlapping, nothing cut off at the panel edge, nothing below y = 1370, and every arrow and character showing correctly. Fix and re-render until clean.
6. **Check every word against the source note.** Each fact must be in the note or its listed sources. Dana's angle must come from her take; never write something she didn't say. If a slide needs a fact the note doesn't have, add the fact and its source to the note's research section first, and say so.
7. **Hand off** the slides, the caption and 4–6 hashtags to Dana. Rendered slides stay out of GitHub (`examples/out/` is ignored).

## Photo backgrounds
Any slide set can sit on one of Dana's own photos (a San Francisco scene, a bar, a street) instead of the default gradient:

```bash
python3 explainer_carousel.py examples/<slug>.py --photo /path/photo.jpg --scale 0.86 --alpha 150 --out out/<slug>-sf
```
- `--scale` shrinks the text card (0.6–1.0) so more of the photo shows; `--alpha` sets how see-through it is (0–255, lower is clearer; default 214). Around 0.86 and 150 keeps text readable on a busy, dark photo.
- The photo is cropped to 9:16 from the center, and the card stays clear of TikTok's caption area.
- Use only photos Dana took or has the rights to. Check the card text is readable on every slide; on a bright or busy photo, raise `--alpha`.
- Record `background: photo` in the episode header (or `gradient`), so the analyst can show whether photos help.

## Photos
Every photo used in a post lives in [`assets/photos/`](../../assets/photos/). Add one with `python scripts/add_photo.py /path/to/photo.jpg <short-name>`: it fixes the rotation, strips all metadata (including GPS location), and resizes it. Then pass `--photo assets/photos/<short-name>.jpg`.

## Examples
- [`examples/daemon.py`](examples/daemon.py): why your computer is full of daemons (myth-to-bust hook, physics diagram, myth vs fact).
- [`examples/git.py`](examples/git.py): the tool behind GitHub is named after a British insult (surprising-fact hook, timeline, dictionary card).
- [`examples/multiplayer.py`](examples/multiplayer.py): single-player vs multiplayer AI, look `player-select`: a video-game versus screen with a duotoned photo option.
