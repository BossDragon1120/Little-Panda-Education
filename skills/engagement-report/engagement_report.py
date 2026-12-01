#!/usr/bin/env python3
"""Engagement report for Little Panda Studio.

Joins TikTok metrics snapshots (metrics/*.csv) with episode headers
(episodes/<series>/*.md) and cuts engagement by theme, series, hook pattern,
length, weekday and month. Uses medians, which hold up better than averages
when there are only a handful of videos.

Usage:
  python engagement_report.py REPO [--by FIELD ...] [--json OUT.json] [--min-n 3]

  REPO     path to the Little-Panda-Studio repo
  --by     extra episode header fields to cut by (e.g. --by source)
  --json   also write the per-episode table and cuts as JSON
  --min-n  smallest group worth comparing (default 3)
  --at-day compare every video at the same age: use the snapshot nearest N days
           after posting (within 3 days); videos without one are left out

Prints a markdown report to stdout. Standard library only.
"""
import argparse, csv, datetime as dt, json, pathlib, re, statistics, sys

METRICS = ["views", "likes", "comments", "shares", "saves", "avg_watch_s", "full_watch_pct", "new_followers"]


def header(path):
    """Read the simple key: value front matter of an episode file."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        if ":" not in line or line.startswith(" "):
            continue
        k, v = line.split(":", 1)
        v = re.sub(r"\s+#.*$", "", v).strip().strip('"').strip("'")
        out[k.strip()] = v
    return out


def num(v):
    if v is None:
        return None
    v = str(v).strip().replace(",", "").rstrip("%")
    if not v:
        return None
    mult = 1
    if v[-1:].upper() in ("K", "M"):
        mult = 1_000 if v[-1].upper() == "K" else 1_000_000
        v = v[:-1]
    try:
        return float(v) * mult
    except ValueError:
        return None


def date(v):
    try:
        return dt.date.fromisoformat(str(v).strip()[:10])
    except (ValueError, TypeError):
        return None


def load(repo):
    eps = {}
    for p in sorted((repo / "episodes").glob("*/*.md")):
        if p.name == "README.md":
            continue
        h = header(p)
        h["episode"] = p.stem
        h["path"] = str(p.relative_to(repo))
        eps[p.stem] = h
    snaps, unknown = {}, set()
    for f in sorted((repo / "metrics").glob("*.csv")):
        with f.open(newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                ep = (row.get("episode") or "").strip()
                if not ep:
                    continue
                if ep not in eps:
                    unknown.add(ep)
                    continue
                cap = date(row.get("captured")) or date(f.stem)
                snaps.setdefault(ep, []).append({"captured": cap, **{k: num(row.get(k)) for k in METRICS}})
    return eps, snaps, unknown


def derive(h, s):
    """Per-episode numbers from its latest snapshot."""
    v = s["views"]
    d = {"views": v}
    if v:
        eng = sum(s[k] or 0 for k in ("likes", "comments", "shares", "saves"))
        d["engagement_rate"] = 100 * eng / v
        for k in ("saves", "shares", "comments"):
            d[k[:-1] + "_rate"] = 100 * s[k] / v if s[k] is not None else None
        d["follows_per_1k"] = 1000 * s["new_followers"] / v if s["new_followers"] is not None else None
    d["full_watch_pct"] = s["full_watch_pct"]
    length = num(h.get("length_s"))
    d["watch_through_pct"] = 100 * s["avg_watch_s"] / length if length and s["avg_watch_s"] is not None else None
    posted = date(h.get("posted"))
    d["age_days"] = (s["captured"] - posted).days if posted and s["captured"] else None
    return d


def bucket_length(h):
    s = num(h.get("length_s"))
    if s is None:
        return None
    return "under 60 s" if s < 60 else "60–89 s" if s < 90 else "90 s+"


def weekday(h):
    d = date(h.get("posted"))
    return d.strftime("%A") if d else None


def month(h):
    d = date(h.get("posted"))
    return d.strftime("%Y-%m") if d else None


COLS = ["views", "engagement_rate", "save_rate", "share_rate", "full_watch_pct", "watch_through_pct", "follows_per_1k"]
LABEL = {"views": "Views", "engagement_rate": "Engagement %", "save_rate": "Save %", "share_rate": "Share %",
         "full_watch_pct": "Full watch %", "watch_through_pct": "Avg watched %", "follows_per_1k": "Follows / 1k views"}


def med(vals):
    vals = [x for x in vals if x is not None]
    return statistics.median(vals) if vals else None


def fmt(x, k):
    if x is None:
        return "–"
    return f"{x:,.0f}" if k == "views" else f"{x:.1f}"


def cut(rows, key, min_n):
    groups = {}
    for r in rows:
        g = r["group"].get(key)
        if g:
            groups.setdefault(g, []).append(r)
    out = []
    for g, rs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        out.append({"group": g, "n": len(rs), "enough": len(rs) >= min_n, **{c: med(r["d"].get(c) for r in rs) for c in COLS}})
    return out


def table(title, data):
    lines = [f"### {title}", "", "| Group | n | " + " | ".join(LABEL[c] for c in COLS) + " |",
             "|---|---:|" + "---:|" * len(COLS)]
    for g in data:
        name = g["group"] + ("" if g["enough"] else " *")
        lines.append(f"| {name} | {g['n']} | " + " | ".join(fmt(g[c], c) for c in COLS) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--by", nargs="*", default=[])
    ap.add_argument("--json")
    ap.add_argument("--min-n", type=int, default=3)
    ap.add_argument("--at-day", type=int)
    a = ap.parse_args()
    repo = pathlib.Path(a.repo)
    eps, snaps, unknown = load(repo)

    rows = []
    for ep, h in eps.items():
        if ep not in snaps:
            continue
        if a.at_day is not None:
            posted = date(h.get("posted"))
            near = [s for s in snaps[ep] if posted and s["captured"] and abs((s["captured"] - posted).days - a.at_day) <= 3]
            if not near:
                continue
            latest = min(near, key=lambda s: abs((s["captured"] - posted).days - a.at_day))
        else:
            latest = max(snaps[ep], key=lambda s: s["captured"] or dt.date.min)
        d = derive(h, latest)
        group = {"format": h.get("format") or "video", "background": h.get("background") or "gradient", "theme": h.get("theme"), "series": h.get("series"), "hook_pattern": h.get("hook_pattern"),
                 "length": bucket_length(h), "weekday": weekday(h), "month": month(h)}
        for f in a.by:
            group[f] = h.get(f)
        rows.append({"episode": ep, "title": h.get("title", ep), "captured": str(latest["captured"]), "d": d, "group": group})

    cuts = {k: cut(rows, k, a.min_n) for k in ["format", "background", "theme", "series", "hook_pattern", "length", "weekday", "month", *a.by]}

    out = [f"# Engagement report ({dt.date.today()})", ""]
    out.append(f"{len(rows)} of {len(eps)} episodes have metrics. Figures are medians of each video's "
               + (f"snapshot nearest day {a.at_day} after posting. " if a.at_day is not None else "latest snapshot. ")
               + f"Groups marked * have fewer than {a.min_n} videos: too few to compare.")
    out += ["", "## Every video", "", "| Episode | Age (days) | " + " | ".join(LABEL[c] for c in COLS) + " |",
            "|---|---:|" + "---:|" * len(COLS)]
    for r in sorted(rows, key=lambda r: -(r["d"].get("engagement_rate") or 0)):
        age = r["d"]["age_days"]
        out.append(f"| {r['title']} | {age if age is not None else '–'} | " + " | ".join(fmt(r['d'].get(c), c) for c in COLS) + " |")
    out += ["", "## Cuts", ""]
    for k, data in cuts.items():
        if data:
            out += [table(k.replace("_", " ").capitalize(), data), ""]

    issues = []
    no_metrics = [h.get("title", e) for e, h in eps.items() if e not in snaps and h.get("tiktok")]
    if no_metrics:
        issues.append("Posted but no metrics yet: " + ", ".join(no_metrics))
    if unknown:
        issues.append("Metrics rows with no matching episode file: " + ", ".join(sorted(unknown)))
    missing = [r["title"] for r in rows if r["d"]["age_days"] is None]
    if missing:
        issues.append("No `posted:` date, so age can't be compared: " + ", ".join(missing))
    missing = [r["title"] for r in rows if r["group"]["hook_pattern"] is None]
    if missing:
        issues.append("No `hook_pattern:`: " + ", ".join(missing))
    out += ["## Data checks", ""] + ([f"- {i}" for i in issues] or ["- None"])
    print("\n".join(out))

    if a.json:
        pathlib.Path(a.json).write_text(json.dumps({"episodes": rows, "cuts": cuts}, indent=1, default=str))


if __name__ == "__main__":
    sys.exit(main())
