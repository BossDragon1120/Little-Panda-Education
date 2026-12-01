# Metrics

TikTok numbers for each video, one snapshot file per reading: `metrics/YYYY-MM-DD.csv` (the day the numbers were read). Never edit an old snapshot; add a new file instead, so trends over time stay visible.

Start from [`template.csv`](template.csv). One row per video:

| Column | What goes in it |
|---|---|
| `episode` | The episode file name without `.md`, e.g. `2026-11-24-003-sanofi-insmed` |
| `captured` | The date you read the numbers, `YYYY-MM-DD` |
| `views` | Video views |
| `likes`, `comments`, `shares`, `saves` | As TikTok Studio shows them (saves may be called favorites) |
| `avg_watch_s` | Average watch time, in seconds |
| `full_watch_pct` | Percentage who watched the full video, e.g. `18` |
| `new_followers` | New followers from this video |

Leave a cell empty if TikTok doesn't show that number (watch-time numbers may not exist for photo carousels). Type numbers without thousands separators (`1234`, not `1,234`); `1.2K` style is fine.

The [`engagement-report`](../skills/engagement-report/SKILL.md) skill and the [`engagement-analyst`](../agents/engagement-analyst.md) agent read these files.
