# Cinematic Website

Turn a brief into a working site. Choose how visitors should use it, then give the agent one task you can check yourself.

## Install once

**ChatGPT, Claude chat or Kimi** — Open [SKILL.md](SKILL.md), copy the full text into a chat or project and add your request below it. If slash commands are unavailable, write “Follow these instructions” and use the example without `/cinematic-website`.

**Claude Code or Hermes** — [Download the repository ZIP](https://github.com/robert-awere/my-claude-skills/archive/refs/heads/main.zip) and unpack it. Open a terminal in the unpacked folder containing `skills`. Copy the whole `skills/cinematic-website` folder so its supporting files stay together. Back up any existing copy before updating.

For Claude Code on macOS or Linux, run

```bash
mkdir -p ~/.claude/skills
cp -R skills/cinematic-website ~/.claude/skills/
```

For Claude Code on Windows, run in PowerShell

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills"
Copy-Item -Recurse "skills/cinematic-website" "$HOME/.claude/skills/"
```

For Hermes, replace `.claude` with `.hermes` in both lines. Start a fresh session. If the command is missing, check that `cinematic-website/SKILL.md` sits directly inside your agent’s skills directory.

## Choose a mode

| Mode | Use it for | First check |
| --- | --- | --- |
| MINIMAL | A calculator or checker | Can you enter data, correct a mistake and reset? |
| PREMIUM | A product or service page | Does the main action work on a phone? |
| CINEMATIC | An interactive story or gallery | Can you reach every item with animation turned off? |

Leave the mode out to let the agent choose. Add “plan only” if you want to review the design before any code changes.

## Try it

```text
/cinematic-website CINEMATIC Build a three-stop tour of the Moon using HTML, CSS and JavaScript. Give each stop a short caption. Support arrow keys and reduced motion. Keep it local.
```

Open the preview and visit all three stops. Try the keyboard and a narrow phone screen. If the site uses 3D, check that the captions and controls still work when WebGL is unavailable.

Ask for source files, launch steps, image credits and a list of checks that passed, failed or remain unrun. A text-only chat can supply code. Browser checks need a browser, and a measured performance score needs Lighthouse. The skill requires your permission to publish.

[Back to the catalogue](../../README.md)
