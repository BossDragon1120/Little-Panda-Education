# Engagement Report

**What it does:** joins my TikTok numbers with each episode's details (theme, series, hook pattern, length, posting date) and cuts engagement every useful way, with a tested script so the numbers are the same every time.

**Design choices**
- **A script, not mental math.** Every figure in a report comes from [`engagement_report.py`](engagement_report.py) (standard-library Python, no setup).
- **Teaching-video measures:** saves ("worth keeping"), shares ("worth sending"), watch-through and follows per 1k views, not just views and likes.
- **Medians, not averages**, so one viral video doesn't swamp the rest.
- **Fair comparisons:** `--at-day 7` compares every video one week after posting.
- **Honest about small numbers:** groups with fewer than 3 videos are marked, and the analyst labels every finding by strength.
