<p align="center">
  <img src="assets/banner.png" alt="RobClawX — My Claude Skills: reusable workflows, human control" width="100%">
</p>

# My Claude Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE) [![Format: Agent Skills](https://img.shields.io/badge/format-SKILL.md-D97745)](skills/) [![Claude Code](https://img.shields.io/badge/Claude-Code-444C56)](https://docs.anthropic.com/en/docs/claude-code/skills)

A growing collection of reusable AI agent workflows by **RobClawX**. Each skill gives an agent a clear task, practical instructions and appropriate boundaries. Built for Claude Code, with portable Markdown instructions for other agents where supported.

## Skills catalogue

| Skill | Category | What it does |
| --- | --- | --- |
| [weekly-x-posts](skills/weekly-x-posts/) | Content & editorial | Turns seven days of real activity into up to 10 evidence-based X drafts, each with a 280-character limit, natural keywords, 2–3 hashtags and optional purposeful CTAs. |
| [yt-dlp-downloader](skills/yt-dlp-downloader/) | Media & utilities | Downloads video, MP3 audio and subtitles from supported yt-dlp sites. Includes quality caps, resume and browser-cookie retry on 403. |

## Quick start

**New to AI skills?** Read the [Weekly X Posts installation and user guide](skills/weekly-x-posts/README.md) for step-by-step setup on any text-capable AI assistant, including a no-code copy-and-paste method and a weekly context template.


Clone the repository and install only the skill you need:

```bash
git clone https://github.com/robert-awere/my-claude-skills.git
mkdir -p ~/.claude/skills
cp -r my-claude-skills/skills/weekly-x-posts ~/.claude/skills/
```

Start Claude Code (or restart an existing session if needed) and enter:

```text
/weekly-x-posts
```

For the media skill, copy `my-claude-skills/skills/yt-dlp-downloader` instead and follow its own instructions and dependency requirements.

For a project-only installation, copy the chosen folder into `.claude/skills/` in your project. On Windows PowerShell, use `New-Item -ItemType Directory -Force "$HOME/.claude/skills"` and `Copy-Item -Recurse my-claude-skills/skills/weekly-x-posts "$HOME/.claude/skills/"`.

## Featured skill: weekly-x-posts · V3.0

**Live. Experiment. Learn. Extract. Share.**

Turn a week of genuine work, discoveries and lessons into useful social content without manufacturing achievements or chasing empty engagement.

| Stage | Responsibility |
| --- | --- |
| Discover | Review authorised recent conversations, journals, memory and project records. |
| Extract & prioritise | Identify lessons, score reader value and reject weak or unsupported material. |
| Draft | Write varied posts with natural keywords and relevant hashtags. |
| Challenge & validate | Check evidence, duplicates, privacy, character limits and CTA quality. |
| Deliver | Present copy-ready drafts, source notes and an editorial report for human review. |

**Example draft** (illustrative, not a claim about a real project):

> Before giving an AI agent more autonomy, give it clear goals, retry limits and stopping conditions.
>
> Try this on your next AI coding project.
>
> #AgenticAI #AIEngineering

The skill requires access to relevant context; it cannot recover conversations or journals that the platform does not expose. It does not publish to X, and no X API credentials are required to draft posts.

## Use with other agents

The [complete cross-platform guide](skills/weekly-x-posts/README.md) covers ordinary chats, persistent projects and native skill installations, plus Windows and macOS/Linux commands, usage examples and troubleshooting.

| Platform | Setup |
| --- | --- |
| Claude Code | Install the skill folder as shown above. |
| Hermes or another skill-aware agent | Import the skill following that platform's skill-loading conventions. |
| ChatGPT, Claude chat or Kimi | Copy the Markdown instructions into a project or reusable prompt; provide authorised recent context. |

Support for automatic discovery, slash commands, memory and tools varies by platform. The editorial skill is designed to work as plain instructions without a model-specific API.

## Repository structure

```text
my-claude-skills/
├── assets/
│   └── banner.png
├── skills/
│   ├── weekly-x-posts/
│   │   ├── README.md
│   │   └── SKILL.md
│   └── yt-dlp-downloader/
├── LICENSE
└── README.md
```

## Contributing & responsible use

Suggestions and bug reports are welcome through [GitHub Issues](https://github.com/robert-awere/my-claude-skills/issues). Keep new skills focused, document dependencies, and avoid committing secrets or private user context. Review any external actions before executing them. Download media only when authorised to do so and use browser credentials with care.

## Licence

[MIT](LICENSE) © 2026 RobClawX.

---

Built around a simple principle: **reusable workflows, useful outputs, human control.**
