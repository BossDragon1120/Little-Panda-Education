---
name: engagement-report
description: Use whenever Little Panda TikTok performance needs to be measured or compared - "how are my videos doing", "which hooks work", "is AI or M&A landing better", a weekly review, or before deciding what to make next. Joins TikTok metrics snapshots with episode headers and cuts engagement by theme, series, hook pattern, length, weekday and month (or any header field), using a tested script so the numbers come out the same every time.
---

# Engagement Report

Turn raw TikTok numbers into comparable figures for every Little Panda video, cut the ways that matter. The numbers come from a script, never from mental math, so a report run twice on the same data says the same thing.

## Inputs
- **Metrics snapshots** in `metrics/YYYY-MM-DD.csv`, one row per video per snapshot (format in `metrics/README.md`).
- **Episode headers** in `episodes/<series>/*.md`: `theme`, `series`, `hook_pattern`, `length_s`, `posted`, `tiktok`.

If a posted video has no metrics row, the report lists it under "Data checks". Getting those numbers in is Dana's call (see "Getting the numbers" below).

## Run it
```bash
python skills/engagement-report/engagement_report.py . > /tmp/report.md
python skills/engagement-report/engagement_report.py . --at-day 7 > /tmp/report-day7.md
python skills/engagement-report/engagement_report.py . --by source --json /tmp/engagement.json
```
- Default: each video's **latest** snapshot.
- `--at-day 7`: each video **7 days after posting** (nearest snapshot within 3 days). Use this to compare videos fairly: older videos have simply had more time to collect views.
- `--by <field>`: cut by any other header field.
- `--min-n`: smallest group worth comparing (default 3). Smaller groups are marked `*`.

## The measures
| Measure | Formula | What it tells you |
|---|---|---|
| Views | from TikTok | Reach: did the hook and topic get distributed? |
| Engagement % | (likes + comments + shares + saves) ÷ views | Overall response |
| Save % | saves ÷ views | "Worth keeping": the strongest sign a teaching video landed |
| Share % | shares ÷ views | "Worth sending to someone": word of mouth |
| Full watch % | from TikTok | Did people stay to the end? |
| Avg watched % | avg watch time ÷ `length_s` | How much of the video people saw, comparable across lengths |
| Follows / 1k views | new followers ÷ views × 1000 | Did the video earn the account an audience? |

Figures for groups are **medians**, not averages: with a handful of videos, one viral hit would otherwise swamp everything.

## Reading it honestly
- **Small numbers mislead.** With fewer than about 3 videos in a group, a difference is a hunch, not a finding. Say so.
- **Compare like with like.** Use `--at-day 7` before claiming one video beat another.
- **Look for agreement across measures.** A hook pattern with higher views *and* higher full-watch % is a stronger signal than one measure alone.
- **Never invent or estimate a number.** If a field is blank, it stays blank.

## Getting the numbers
TikTok doesn't let these numbers be fetched automatically, so a snapshot comes from TikTok Studio's analytics for each video, either:
- **Dana pastes or types them** into the CSV (or sends them in chat for Claude to add), or
- **Claude reads them** from TikTok Studio in Dana's browser, while she's there to sign in and approve.

A weekly snapshot is plenty. Snapshots are never edited after the fact; a new reading goes in a new file.
