# Episodes

The finished work: one file per video I've approved and recorded, filed by series.

```
episodes/<series>/YYYY-MM-DD-NNN-<slug>.md
```

`NNN` counts episodes within a series. The file holds the final script or voiceover as recorded, the caption, and the sources. Video files stay out of GitHub; TikTok hosts them.

Every episode starts with this header:

```yaml
series: deal-decoded | course-explainers | books | podcasts
format: video     # video | carousel
background: gradient   # gradient | photo (carousels can sit on one of my photos)
look: frosted     # short name of this post's design; every post gets a fresh one
number: 3
title: "Sanofi buys Insmed"
theme: business | leadership | tech | ai | m&a
date: 2026-11-24
source: "the filing, course, book or note it came from"
hook_pattern: surprising-fact   # from the tiktok-hook skill
length_s: 86      # videos: final length in seconds
slides: 6         # carousels: number of slides
posted: ""        # date it went up, YYYY-MM-DD
tiktok: ""        # paste the link once it's posted
```

`format`, `hook_pattern`, `length_s`, `slides` and `posted` let the engagement analyst compare posts by format (does swiping beat watching?), kind of hook, length and timing. `theme` and `tiktok` are what the Dana-OS system map uses to show the video library by theme, so a TikTok link only needs adding here.

Drafts from agents (the scout's scripts, topic-picker shortlists in `ideas/`) aren't episodes yet. A draft becomes an episode once I pick it, record it and file it here.
