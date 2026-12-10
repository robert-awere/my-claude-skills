# reverse-engineer-url · v1.0.0

**One URL. Understand how it works. Create something original.**

A portable agent skill for reverse engineering the observable creative, editorial and functional mechanics of online content. It is an instruction layer, not a standalone scraper or a paid service.

## Install

### Claude Code (macOS/Linux)
Clone the repository if you have not already done so:

~~~bash
git clone https://github.com/robert-awere/my-claude-skills.git
mkdir -p ~/.claude/skills
cp -R my-claude-skills/skills/reverse-engineer-url ~/.claude/skills/
~~~

If already cloned, run git pull in the repository first. For project-only use copy the folder to .claude/skills/ instead. Start a new session if needed and invoke the skill. On Windows PowerShell, create the destination with New-Item -ItemType Directory -Force "$HOME/.claude/skills" and use Copy-Item -Recurse my-claude-skills/skills/reverse-engineer-url "$HOME/.claude/skills/".

### Hermes Agent
For an installation that uses the standard Hermes skills directory:

~~~bash
mkdir -p ~/.hermes/skills
cp -R my-claude-skills/skills/reverse-engineer-url ~/.hermes/skills/
~~~

Use your installed version's skill discovery/import workflow; restart or reload if needed. If using a custom Hermes profile, install into that profile's configured skills directory. Check skill availability with the agent's skill list. Slash-command support depends on version and configuration.

### ChatGPT, Claude chat, Kimi or any text-capable agent
Open [SKILL.md](SKILL.md), copy all instructions into a persistent project or a chat, then enter your URL and mode. Where the platform supports custom skills, import the file or folder according to its installation method. If slash commands are not recognised, type "Follow the reverse-engineer-url skill above in deep mode for this URL: ...".

The file cannot grant tools, permissions, network access or persistent memory to an agent. If it has no external content access, supply an authorised export or use a tool-capable host.

## Use

| Mode | Example | Output |
| --- | --- | --- |
| QUICK | /reverse-engineer-url URL --quick | Compact concept and techniques |
| DEEP (default) | /reverse-engineer-url URL | Evidence-based detailed teardown |
| REBUILD | /reverse-engineer-url URL --rebuild | Detailed teardown plus original production or functional blueprint and prompts |

For multiple URLs, paste them on separate lines after the command. Add a focus such as "compare editing rhythm", "analyse mobile UX", "focus on the sales message", or "budget: no paid tools". The skill accepts natural language mode selection; it does not require a graphical toggle.

Example batch prompt:
~~~text
/reverse-engineer-url --deep
https://example.com/
https://example.org/
Compare the content structure and messaging. No paid calls.
~~~

Example production prompt:
~~~text
/reverse-engineer-url [public video URL] --rebuild
Create a blueprint for an original 45-second educational faceless video.
Do not reproduce the source script, characters, or brand. Do not build yet.
~~~

## Tool requirements

| Capability | Examples (optional) |
| --- | --- |
| Page retrieval and rendering | Host browsing, authorised platform API, Firecrawl |
| Public media reference retrieval | Authorised provider or platform export |
| Media processing | FFmpeg, ffprobe, permitted cloud runtime |
| Speech recognition | Faster-Whisper or another multilingual ASR |
| Visual interpretation | Vision-capable agent or authorised media-analysis tool |
| Optional retention | Agent memory, approved journal or local knowledge store |

For local media processing install FFmpeg/ffprobe using your system's trusted package manager; Faster-Whisper can be installed in a Python virtual environment with pip install faster-whisper. Models may require a download, disk space and runtime resources. Follow your environment's permissions; never paste credentials into chat. Paid tools require an approved budget. Existing tool access does not imply unlimited credits.

## Verification status

A 10 December 2026 proof of concept verified Instagram metadata retrieval for ten URLs and full audiovisual processing of one 35-second public Reel: actual MP4 and streams, frame sampling and visual inspection, candidate scene changes, extracted audio and timestamped ASR. Some multilingual words were misrecognised. The remaining links, other platforms, native skill installation on each host and full batch processing have not been independently tested. See [validation scenarios](VALIDATION.md).

## Troubleshooting

If a platform restricts access, use an authorised export or alternate source. If speech or frames cannot be inspected, the skill must label the result partial. If a signed media URL expires, request a fresh permitted reference. If a tool costs money, approve a capped budget or choose a free method. If the agent has no vision or ASR, use a capable agent or authorised supplied evidence. No skill can guarantee access to every URL.

The skill analyses and plans. It does not publish, deploy, copy protected assets, or create a competing app unless separately asked. Review the report and use the proposed techniques to make original work.
