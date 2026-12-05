---
name: explainer-carousel
description: Use whenever a Little Panda idea should be a swipeable TikTok photo carousel instead of a video - Dana says "slides", "carousel", "swipe post", "photo mode", or wants a quick post without recording a voiceover. Makes 5–8 vertical 1080x1920 slides that tell one story, one beat per swipe, with a hook cover, diagrams, and a closing slide that asks for a save or share - and gives every post its own fresh look drawn from its topic. Pairs with course-explainer-video, which makes the same idea as a watch-through video.
---

# Explainer Carousel

Make a TikTok photo carousel: a handful of slides the viewer swipes through, telling one story. It's the swipe twin of `course-explainer-video`: same drawing helpers and honesty rules, but the viewer sets the pace, there's no voiceover, and **every post gets its own look**.

Why a separate format: swiping makes the viewer act on every slide, each slide can be paused on and saved, and Dana can publish without recording. Whether that actually earns more engagement than a video is an open question, so every carousel is tagged `format: carousel` in its episode file and the engagement analyst compares the two.

## What TikTok photo mode allows
- Slides are **1080×1920** (9:16), PNG for text and graphics. Aim for **5–8 slides**; the renderer refuses fewer than 4 or more than 10.
- **Short post: hook + infographic.** When Dana asks for "a hook and an infographic", make exactly 2 slides: slide 1 is a short teaser (hook, one line, swipe prompt, no diagram), slide 2 carries the whole explanation. Render with `MIN_SLIDES=2`. If slide 2 can't hold the full explanation at a readable size, offer a 3rd slide rather than cutting context.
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

One idea per slide, at most about 30 words of body text. If a slide needs more, it's two slides. (The 2-slide hook + infographic post is the exception: slide 2 holds the full explanation, so give it the words it needs.)

## Explain it so a layman gets it on one read
Dana's test: a friend with no tech background reads the slide once and could explain the idea back. Learned the hard way on the drift post (2026-12-05): two rounds of tight, jargon-labelled examples ("data drift: the questions change") lost people, because the slides were so short that the context fell out. What worked:

1. **One everyday analogy carries the idea.** Pick something everyone has used (an old map that sends you down a closed road; a recipe; a GPS; a thermostat), draw it, then say in plain words how the AI is the same: "AI is the same. It learns patterns from past data. When people's habits change, its answers slowly get worse. That's drift."
2. **One real example, named and told in full.** Name the event people remember, explicitly ("When COVID hit…", not "Spring 2020"). Tell it as a tiny story with all three parts: what changed in the world, why the AI was caught out, and what went wrong. Don't compress it into a clipped fragment.
3. **No jargon labels.** Leave out the field's sub-type names (data drift / concept drift) unless the post is about them; if a term is needed, gloss it in the same sentence.
4. **Don't over-compress.** Full sentences beat fragments. Context first, then the punchline.

**Triple-check every example before handing off**, and rewrite until it passes all three:
- **Relatable:** is it from ordinary life (shopping, commuting, phones, food, money) rather than a business or engineering process? Would a teenager and a grandparent both recognise it?
- **Explicit:** does it name the thing (COVID, a holiday, a well-known app) and say what happened in plain words, with no step the reader has to infer?
- **True:** is every part of it in the source, worded no stronger than the source? (Same honesty rules as everywhere else.)
Say in the hand-off which analogy and example you chose and that they passed these checks.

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
7. **Hand off** the slides plus a ready-to-post text box. Rendered slides stay out of GitHub (`examples/out/` is ignored). Put everything Dana pastes into TikTok in **one fenced code block**, in this order, so she can copy it in one tap (in the reply and in the post's caption file):
   1. **Catchy title**: one line, under about 60 characters, that makes someone stop scrolling. A question or a surprising claim works; it must be true and paid off by the slides (same rules as `tiktok-hook`). It goes in TikTok's photo-post title field.
   2. **Short description**: 1–3 plain sentences: the takeaway in everyday words, the named example if there is one, and a nudge to swipe or save. No jargon.
   3. **Hashtags**: 4–6, the series tag first (e.g. `#AIConcepts`).

   ````
   ```
   Why your AI gets worse over time 🧭

   AI learns from the past. When the world changes, like it did during COVID, its answers slowly drift off course. Swipe to see why, and how it gets fixed.

   #AIConcepts #MachineLearning #AIExplained #TechTok #LearnOnTikTok #ArtificialIntelligence
   ```
   ````
   Also give the hook line on its own in a second code block when it differs from the title, so it can be reused as on-screen text or a voiceover line.

## Photo backgrounds
When Dana sends a photo, the look adapts to that photo; she shouldn't have to ask for it to "look good on top".

- **Themed looks: use `photo_glass` + `photo_colors`** (in `explainer_carousel.py`). `photo_glass(path, box)` keeps the photo in its natural colours full-bleed, with a see-through smoked-glass plate exactly where the text lands, so the photo shows above and below and glows through behind the text. `photo_colors(path)` pulls the palette from the photo (plate tint, warm or cool off-white text, and two accents taken from the photo's most colourful parts, lightened to 6:1 contrast on the plate). [`examples/drift.py`](examples/drift.py) shows both: `PALETTE=auto` builds the palette from any photo; `PALETTE=bar` is the same idea hand-tuned (string-light amber, holiday red, garland green).
- **Look at it, then tune.** Auto colours are a starting point: if an accent comes out muddy, hand-pick it from the photo (sample the lights, sky, water, signage). Keep the plate around `PLATE_A=150` (lower shows more photo, higher reads better on busy photos).
- **Dana's layout rules:** the panel stays centered vertically in TikTok's safe band; hide clutter by sliding the crop (`photo_glass(..., crop=(x, y))`), never by moving the panel; keep text clear of the caption area and right-side buttons.
- **Duotone** (the photo recoloured into the post's palette, like `multiplayer.py`) is for when the photo fights the design; default to natural colours for Dana's own photos.

For the default frosted card, pass the photo on the command line:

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
- [`examples/drift.py`](examples/drift.py): AI drift as a 2-slide hook + infographic, look `nautical-chart`: "Your AI is an old map" analogy, a fully told COVID example, and a natural photo behind smoked glass (`PALETTE=auto` or `bar`).
