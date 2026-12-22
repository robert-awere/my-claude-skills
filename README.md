<!-- banner:start -->

<p align="center">
  <img src="assets/banner.png" alt="RobClawX — My Claude Skills. 11 skills. Latest addition — awere-notes." width="100%">
</p>

<!-- banner:end -->

# My Claude Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE) [![Format: Agent Skills](https://img.shields.io/badge/format-SKILL.md-D97745)](skills/) [![Claude Code](https://img.shields.io/badge/Claude-Code-444C56)](https://docs.anthropic.com/en/docs/claude-code/skills)

A growing collection of reusable AI agent workflows by **RobClawX**. Each skill gives an agent a clear task, practical instructions and appropriate boundaries. Built for Claude Code, with portable Markdown instructions for other agents where supported.

## Skills catalogue

<!-- catalogue:start -->

| Skill | Category | What it does |
| --- | --- | --- |
| [awere-notes](skills/awere-notes/) | Content &amp; editorial | Turns text, voice memos, photos and links into Essays, Field Notes or Marginalia. Review the draft before scheduling publication in English, French and Dutch. |
| [magnum-opus](skills/magnum-opus/) | Creative direction &amp; testing | Universal Edition v1.2.0. Choose a creative direction, check available tools and test the result across ChatGPT, Claude, Kimi and Hermes. Includes 231 indexed styles. |
| [asset-first](skills/asset-first/) | Creative asset discovery | Consults a shared asset registry, benchmarks original design, checks reuse rights and records evidence before relevant builds. |
| [ambition](skills/ambition/) | Project planning &amp; QA | Challenges a project brief, recommends one useful improvement and explains how to check it. |
| [hermes-obsidian-second-brain](skills/hermes-obsidian-second-brain/) | Knowledge &amp; notes | Hermes Agent-specific counterpart with shared-vault configuration, optional official integrations and gateway-managed daily and weekly routines. |
| [claude-obsidian-second-brain](skills/claude-obsidian-second-brain/) | Knowledge &amp; notes | Claude Code-specific skill for building a persistent, cited Obsidian wiki with immutable sources, read-only personal notes and structural health checks. |
| [yt-dlp-downloader](skills/yt-dlp-downloader/) | Media &amp; utilities | Downloads video, MP3 audio and subtitles from supported yt-dlp sites. Includes quality caps, resume and browser-cookie retry on 403. |
| [weekly-x-posts](skills/weekly-x-posts/) | Content &amp; editorial | Turns seven days of real activity into up to 10 evidence-based X drafts, each with a 280-character limit, natural keywords, 2–3 hashtags and optional purposeful CTAs. |
| [reverse-engineer-url](skills/reverse-engineer-url/) | Research &amp; creative intelligence | Shows how social posts, videos, websites and apps work; includes three analysis modes, optional media tools, and plans for original versions. |
| [cinematic-website](skills/cinematic-website/) | Web design &amp; development | Builds and checks responsive tools, product pages and interactive stories in three design modes. |
| [validate-utility](skills/validate-utility/) | Market research | Checks user demand, competing tools and ad income before you invest time in a build. |

<!-- catalogue:end -->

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

## Awere Notes v1.0.0

[Download the complete skill ZIP](https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/releases/awere-notes-1.0.0.zip) · [Setup and examples](docs/awere-notes.md) · [Read the skill](skills/awere-notes/SKILL.md)

Bring a voice memo, screenshot, link or half-finished thought to [The Tyne Room](https://www.robertawere.com/#notes). Awere Notes chooses an Essay, Field Note or Marginalia and suggests a publication date. You can also choose the format yourself.

```text
/awere-notes Turn this photo and my voice memo into a Field Note.
Keep my last sentence exactly as I said it. Draft only.
```

You review the draft before anything is scheduled. Approved pieces follow the English, French and Dutch publishing workflow. Media, scheduling and site access depend on the tools you connect.

## Magnum Opus v1.2.0 · Universal Edition

[Download the skill ZIP](https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/releases/magnum-opus-1.2.0.zip) · [Choose your platform](docs/magnum-opus.md#install-universal-edition) · [QA report](tests/magnum_opus/VALIDATION.md)

Use the same brief in ChatGPT, Claude, Kimi or Hermes. The skill checks available tools, keeps an offline asset registry and explains any missing step. Use `/skill:magnum-opus` in Kimi Code CLI. Here's a Claude Code or Hermes example.

```text
/magnum-opus DELUSIONAL PREVIEW
Design a museum exhibit that lets a visitor feel what one million means.
You have 100 sheets of A4 paper, a pencil, scissors and a ruler. No screens.
```

Choose **MASTERPIECE**, **IMPOSSIBLE**, **DELUSIONAL** or **IMMORTAL**. Use **PREVIEW** for a proposal, **CRITIQUE** for a review or **EXECUTE** to make and check the work.

The [Creative Skills Registry](docs/creative-skills.md) helps any agent choose a lead and assign supporting roles. For film, the [offline index](skills/magnum-opus/references/styles.tsv) covers 99 Lemo-Opuscar and 132 Explainer Video entries. The production tools remain optional and separate.

The release passed 30 skill tests and 6 catalogue tests. Local installation checks used temporary profiles. Live Claude, Kimi and Hermes sessions remain unverified.

## Start with a stronger brief · Ambition v1.0.0

Use [Ambition](skills/ambition/README.md) when you want to challenge a project idea before committing time or money. Choose LIGHT, PRO (default) or MOONSHOT. Add PREVIEW to stop after the recommendation.

```text
/ambition PRO PREVIEW Help remote workers choose what to do when a video call freezes. No accounts or paid services.
```

See the [setup guide and examples](skills/ambition/README.md) or [repeat the acceptance tests](skills/ambition/VALIDATION.md).

## Asset First · v1.0.0

The shared [asset registry](skills/asset-first/ASSETS.md) is the authoritative list of creative resources. [Asset First](skills/asset-first/SKILL.md) is integrated into the cinematic-website workflow. Install the skill or add its standing instruction to each agent's actual configuration for automatic discovery on other builds. No separate repository, database or API is required.

## From an idea to a working website

Use either skill on its own. If you are deciding whether to build a tool, start with research.

1. [Validate Utility](skills/validate-utility/README.md) first checks whether Google or a chatbot can complete the task. Only ideas that need a dedicated tool get full research.
2. If you choose to proceed, give [Cinematic Website](skills/cinematic-website/README.md) the audience, inputs, expected result and one example you can check by hand.

```text
/validate-utility Should I build a live microphone clipping detector for UK podcasters? Use free sources only.
```

```text
/cinematic-website MINIMAL Build a live microphone clipping detector. Ask for microphone access on Start. Process audio locally and release the microphone on Stop.
```

Both guides include installation steps, plain-chat instructions and checks for your first run.

## Reverse engineer any supported URL · v1.1

Analyse how public or authorised content is constructed, why its mechanics may work, and how to create an original equivalent. Supports social video, images, carousels, text, articles, podcasts, ads, websites and web apps, subject to available tools.

~~~bash
cp -R my-claude-skills/skills/reverse-engineer-url ~/.claude/skills/
~~~

| Mode | Command |
| --- | --- |
| QUICK | /reverse-engineer-url URL --quick |
| DEEP (default) | /reverse-engineer-url URL |
| REBUILD | /reverse-engineer-url URL --rebuild |

See the [simple installation and user guide](skills/reverse-engineer-url/README.md) for Claude Code, Hermes, ChatGPT, Kimi and other agents. V1.1 adds an optional Python helper that prepares actual local video/audio evidence, handles mixed-media carousels, checks sound, supports speech recognition and records results. It does not download URLs by itself. The agent still needs approved tools to retrieve links and inspect evidence.

**Tested:** 17 automated local checks passed, and the new helper processed a previously downloaded Instagram Reel. Other live platforms still need testing. See the [validation report](skills/reverse-engineer-url/VALIDATION.md) and [change history](skills/reverse-engineer-url/CHANGELOG.md). All new skill notes and instructions use ELI15 (plain English).

## Obsidian second brain: Claude and Hermes variants

These are deliberately separate skills with matching vault conventions but different platform instructions. Install only the variant for your agent.

| | Claude Code | Hermes Agent |
| --- | --- | --- |
| Skill folder | `skills/claude-obsidian-second-brain/` | `skills/hermes-obsidian-second-brain/` |
| Slash command | `/claude-obsidian-second-brain` | `/hermes-obsidian-second-brain` |
| Install root | `~/.claude/skills/` or project `.claude/skills/` | `~/.hermes/skills/` |
| Platform guidance | Claude filesystem/shell tools and project `CLAUDE.md` | Optional Obsidian plugin and `llm-wiki`, shared vault paths, gateway routines |

**Claude Code:**

```bash
cp -R my-claude-skills/skills/claude-obsidian-second-brain ~/.claude/skills/
```

Run `/reload-skills` if necessary, then use `/claude-obsidian-second-brain`.

**Hermes Agent:**

```bash
cp -R my-claude-skills/skills/hermes-obsidian-second-brain ~/.hermes/skills/
```

Start a new session or use `/reset` if necessary. Verify with `hermes skills list`, then use `/hermes-obsidian-second-brain`.

Both variants include vault templates, source-ingestion and cited-query workflows, a read-only health checker, and explicit safety boundaries. The Hermes variant additionally documents `WIKI_PATH`, `OBSIDIAN_VAULT_PATH`, environment passthrough, `hermes cron status` and gateway restarts.

Build both installable `.skill` packages and run their tests from the repository root:

```bash
python3 scripts/package_second_brain_skills.py
python3 -m unittest discover -s tests -p 'test_second_brain_*.py' -v
```

The packages are written to `dist/`. The health checker and packaging tools require Python 3.10 or later and no third-party packages.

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

<!-- layout:start -->

~~~text
my-claude-skills/
├── .github/workflows/skill-catalogue.yml
├── assets/banner.png
├── docs/
├── skills/
│   ├── ambition/
│   ├── asset-first/
│   ├── awere-notes/
│   ├── cinematic-website/
│   ├── claude-obsidian-second-brain/
│   ├── hermes-obsidian-second-brain/
│   ├── magnum-opus/
│   ├── reverse-engineer-url/
│   ├── validate-utility/
│   ├── weekly-x-posts/
│   └── yt-dlp-downloader/
├── releases/
├── scripts/
├── tests/
├── LICENSE
└── README.md
~~~

<!-- layout:end -->

## Contributing & responsible use

Adding a skill under `skills/<name>/SKILL.md` automatically refreshes the catalogue and banner on `main`. See [how updates work](docs/catalogue.md).

Suggestions and bug reports are welcome through [GitHub Issues](https://github.com/robert-awere/my-claude-skills/issues). Keep new skills focused, document dependencies, and avoid committing secrets or private user context. Review any external actions before executing them. Download media only when authorised to do so and use browser credentials with care.

## Licence

[MIT](LICENSE) © 2026 RobClawX.

---

Built around a simple principle: **reusable workflows, useful outputs, human control.**
