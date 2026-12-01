---
name: explainer-carousel
description: Use whenever a Little Panda idea should be a swipeable TikTok photo carousel instead of a video - Dana says "slides", "carousel", "swipe post", "photo mode", or wants a quick post without recording a voiceover. Makes 5–8 vertical 1080x1920 slides in the Course Explainer house look that tell one story, one beat per swipe, with a hook cover, diagrams, and a closing slide that asks for a save or share. Pairs with course-explainer-video, which makes the same idea as a watch-through video.
---

# Explainer Carousel

Make a TikTok photo carousel: a handful of slides the viewer swipes through, telling one story in the Little Panda house look. It's the swipe twin of `course-explainer-video`. Same look, same drawing helpers, same honesty rules, but the viewer sets the pace and there's no voiceover.

Why a separate format: swiping makes the viewer act on every slide, each slide can be paused on and saved, and Dana can publish without recording. Whether that actually earns more engagement than a video is an open question, so every carousel is tagged `format: carousel` in its episode file and the engagement analyst compares the two.

## What TikTok photo mode allows
- Slides are **1080×1920** (9:16), PNG for text and graphics. Aim for **5–8 slides**; the renderer refuses fewer than 4 or more than 10.
- Slides are **still images**: photo mode has no animation. Motion comes from the swipe itself, so build the story so each swipe reveals the next beat (a reveal, an answer, a step).
- Viewers can swipe or let the post auto-advance, usually with music Dana picks when she posts.
- Keep content **above y = 1370**. The swipe cue sits just below it, and TikTok's caption and buttons cover the bottom of the screen.

## Story shape
| Slide | Job | Notes |
|---|---|---|
| 1. Cover | The hook | The recommended hook from `tiktok-hook`, huge. It must work as a still: it's the thumbnail people decide on. |
| 2. Set-up | What the thing is | Plain words, one picture or diagram |
| 3–5. Story | One beat per slide | Each slide earns the next swipe: end on a question, a reveal, or "here's why". A myth-vs-fact slide works well. |
| Last. Close | Dana's angle + ask | Why she cares (from her take only), then a save or send prompt. "Save this" fits explainers; "send this to…" fits stories. |

One idea per slide, at most about 30 words of body text. If a slide needs more, it's two slides.

## How to make one
1. **Confirm the inputs:** the idea, its source note in Learn-and-Reflect, and the hook Dana chose (if none, use `tiktok-hook` first).
2. **Install fonts once per machine**, the same as `course-explainer-video` (see its SKILL.md). Requires Python 3 with Pillow.
3. **Write the carousel file** in `examples/<slug>.py`: `META` (`series` label shown top-left, `output` folder) and `SLIDES`, a list of slide functions. A slide is `def s_name(d, t)`, exactly like a Course Explainer scene, using its helpers (`label`, `title`, `rise`, `para`, `box`, `chip`, `node`, `arrow`, `check`, `fit`, `wrap`). The slide is drawn once, fully built, so a video scene can become a slide and back.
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

## Examples
- [`examples/daemon.py`](examples/daemon.py): why your computer is full of daemons (myth-to-bust hook, physics diagram, myth vs fact).
- [`examples/git.py`](examples/git.py): the tool behind GitHub is named after a British insult (surprising-fact hook, timeline, dictionary card).
