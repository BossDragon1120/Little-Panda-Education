# 🐼 Little Panda Studio

**Little Panda Studio** makes the Little Panda TikTok ([@littlepanda1321](https://www.tiktok.com/@littlepanda1321)), which teaches **Business, Tech, AI and M&A** in short videos. This repo holds the Claude agents and skills that produce it, and every finished episode: finding the story, writing the script, building vertical slides, assembling video with my own voiceover, and (later) posting and learning from engagement.

## Inputs

| Input | Where it comes from | What it becomes |
|---|---|---|
| 📰 **What's happening** | News and filings, watched by scout agents (e.g. new $1B+ M&A deals) | Timely explainers such as Deal Decoded |
| 📚 **What I'm learning and reading** | My notes repo, [Learn and Reflect](https://github.com/BossDragon1120/Learn-and-Reflect): courses, meetups, research, monthly books and daily M&A Science episodes | Evergreen explainers: if I learned it, I teach it |

The learning inputs are the flywheel: every course I take and every book I read produces notes, and those notes become videos.

## Pipeline

```
 ① INPUTS                     ② SCRIPT        ③ SLIDES          ④ ASSEMBLE         ⑤ PUBLISH & LEARN
 ┌──────────────────────┐
 │ 📰 news scouts       │──┐
 │   (agents)           │  │   ┌──────────┐   ┌────────────┐   ┌──────────────┐   ┌────────────────┐
 └──────────────────────┘  ├─▶ │ talk     │ ▶ │ 9:16 TikTok│ ▶ │ slides + my  │ ▶ │ post, then     │
 ┌──────────────────────┐  │   │ track    │   │ slides     │   │ audio → MP4  │   │ track what     │
 │ 📚📖 topic-picker    │──┘   │ (skills) │   │ (skills)   │   │ (agent)      │   │ works (agents) │
 │ (agent) + hooks      │      └────┬─────┘   └────────────┘   └──────▲───────┘   └───────┬────────┘
 └──────────────────────┘           └──── 🎙️ I review & record ───────┘                   │
            ▲                                                                              │
            └────────────────── engagement data shapes what gets made next ◀──────────────┘
```

**Why split it up this way:** **agents** handle stages that run on their own, make decisions or call other pieces (scouting, picking topics, assembling, posting). **Skills** hold the house formats: how a Deal Decoded script is shaped, how an AI Vocab slide looks. Formats change often and agents change rarely, so keeping them apart means a format change never touches an agent.

## Built for TikTok first
Every format is designed for TikTok before any other platform:
- **Vertical 9:16**, so slides and video are built for a phone screen.
- **Hook in the first seconds**, with an on-screen line, because people decide within a couple of seconds whether to keep watching.
- **On-screen text throughout**, because many people watch with the sound off.
- **Key content kept clear of TikTok's on-screen buttons and caption area.**
- **60–90 seconds**: one idea per video, ending with something worth saving or screenshotting.

## Subjects and series

| Subject | Series | Input | What it is | Look |
|---|---|---|---|---|
| **Business** | [**Deal Decoded**](series/deal-decoded.md) | 📰 News | $1B+ M&A announcements explained for people who don't work in finance | Navy + lime |
| **AI** | [**AI Vocab**](series/ai-vocab.md) | 📚 Notes | One AI term per video, in plain language | Same look as Course Explainers (first 10 used Golden Gate Bridge photos) |
| **AI · Tech · Business** | [**Course Explainers**](series/course-explainers.md) | 📚 Notes | The key ideas from a course module I just took | Frosted text panel over a dusk gradient, one animated diagram per idea |
| **Any** | _Book series (name TBD)_ | 📖 Books | One idea from this month's book and what it changed in my thinking | |
| **Tech** | _coming_ | 📰 / 📚 | _To be defined_ | |

## Components

| Stage | Component | Type | Feeds | Status |
|---|---|---|---|---|
| ① Input | [`deal-decoded-scout`](agents/deal-decoded-scout.md) | Agent | Deal Decoded | ✅ Running daily |
| ① Input | [`topic-picker`](agents/topic-picker.md) | Agent | Course Explainers, Books, Podcasts | ✅ Built (suggests; I pick) |
| ② Script | [`tiktok-hook`](skills/tiktok-hook) | Skill (shared) | Every series | ✅ Built |
| ③ Slides | [`explainer-carousel`](skills/explainer-carousel) | Skill | Course Explainers, Books, Podcasts (swipe format) | ✅ Built |
| ② Script | [`deal-decoded-script`](skills/deal-decoded-script) | Skill | Deal Decoded | ✅ Built |
| ② Script | `ai-vocab-script` | Skill | AI Vocab | 🛠️ Planned |
| ② Script | `course-explainer-script` | Skill | Course Explainers | 🛠️ Planned |
| ③ Slides | `tiktok-format` | Skill (shared) | All slide builders | 🛠️ Planned |
| ③ Slides + ④ Video | [`deal-decoded-video`](skills/deal-decoded-video) | Skill | Deal Decoded | ✅ Built (silent video; voiceover added by me) |
| ③ Slides | `ai-vocab-slides` | Skill | AI Vocab | 🛠️ Planned |
| ③ Slides + ④ Video | [`course-explainer-video`](skills/course-explainer-video) | Skill | Course Explainers, AI Vocab | ✅ Built (silent video; voiceover added by me) |
| ③–④ Produce | [`video-producer`](agents/video-producer.md) | Agent | All | ✅ Built (from my pick to a filed episode) |
| ⑤ Publish | `tiktok-poster` | Agent | All | 💡 Idea |
| ⑤ Learn | [`engagement-analyst`](agents/engagement-analyst.md) | Agent | All, plus topic-picker | ✅ Built (needs metrics) |
| ⑤ Learn | [`engagement-report`](skills/engagement-report) | Skill | engagement-analyst | ✅ Built |

**House style: a fresh look every post.** Each post gets its own design drawn from its topic (a game screen, a dictionary card, a subway map), never the same template twice in a row. What stays constant is the series label, the swipe cue, readability and the sourcing rules.

**How the notes become videos:** in [Learn and Reflect](https://github.com/BossDragon1120/Learn-and-Reflect), each polish skill ends a note with `## Teachable moments`. For notes marked `status: done`, `topic-picker` shortlists the 3–5 best ideas, writes hook options with `tiktok-hook`, and sends them to me. Only the ones I pick get made, with `course-explainer-video`, and each note's `video` field is updated so nothing gets made twice.

## Install

**Claude Code (whole pipeline as a plugin):**
```
/plugin marketplace add BossDragon1120/Little-Panda-Studio
/plugin install little-panda-studio@little-panda-studio
```

**Claude Code (one piece at a time):** copy `skills/<name>/` to `~/.claude/skills/`, or copy `agents/<name>.md` to `~/.claude/agents/`.

**Claude.ai / Claude desktop:** zip a skill folder and upload it under *Settings → Capabilities → Skills*.

## Repo layout

```
agents/            the team: scout, topic-picker, video-producer, (poster), engagement-analyst
ideas/             topic-picker shortlists, one file per run
metrics/           TikTok numbers, one snapshot file per reading
reports/           weekly engagement reports
insights.md        what's working now (read by topic-picker)
skills/            house formats (scripts and slides for each series)
series/            premise, look and status for each series
episodes/          the finished work, one file per video with its theme and TikTok link (see episodes/README.md)
.claude-plugin/    plugin and marketplace manifests
```

**Templates and checks** live in [Dana-OS](https://github.com/BossDragon1120/Dana-OS): start new skills and agents from its [`templates/`](https://github.com/BossDragon1120/Dana-OS/tree/main/templates), and check them with its [`scripts/validate.py`](https://github.com/BossDragon1120/Dana-OS/blob/main/scripts/validate.py) (`python ../Dana-OS/scripts/validate.py .`). The GitHub check here downloads the same checker on every push.

## Principles
- **A human is in the loop on purpose.** Agents draft; I review and record every voiceover. Nothing posts without me.
- **TikTok first.** Vertical, hook up front, readable with the sound off.
- **Teach what I learn.** My course notes become videos, so learning and making content reinforce each other.
- **Primary sources only.** Figures come from filings and press releases. If a number wasn't disclosed, it isn't shown.
- **No panda on slides.** The name stays; the mascot doesn't appear on screen in any series.
- **One format per series, kept in a skill**, so each series stays consistent and is easy to change in one place.

## About

Built by a strategy and M&A integration professional who works on AI adoption. Little Panda Studio is my working lab for designing agentic workflows that keep a human in the loop.

MIT licensed.
