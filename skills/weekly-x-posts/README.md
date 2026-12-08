# Weekly X Posts — Installation & User Guide

**Version:** 3.0 · **Author:** RobClawX · **Licence:** MIT

Turn your last seven days of work, experiments, discoveries and lessons into up to 10 useful, copy-ready X posts.

**You do not need Claude, an X account connection, an API key, coding skills or a paid AI plan specifically for this workflow.** You need an AI assistant that can follow text instructions and enough recent activity to write about. Platform features and usage limits vary.

## 1. Get the skill

Open [SKILL.md](SKILL.md) and select **Raw** to view the complete instructions.

- To use it as a prompt, copy all the text (or download the file).
- To install it as a native skill, download the skill folder using the repository's **Code → Download ZIP** option, then unzip it. Find `skills/weekly-x-posts/`.

[Open raw SKILL.md](https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/skills/weekly-x-posts/SKILL.md)

## 2. Choose your installation method

Choose **one** method. You do not need to use all three.

### Method A — Any AI chat: copy and paste (easiest)

Use this with ChatGPT, Claude, Kimi, Gemini, Perplexity, or any assistant that accepts long text instructions.

1. Open a new chat.
2. Copy the complete contents of `SKILL.md` and paste them into the chat. Alternatively, attach the file if the assistant supports file uploads.
3. Send this message with the instructions or attachment:

```text
Use the supplied SKILL.md as the instructions for a reusable
workflow called /weekly-x-posts. Do not execute it yet.
When I enter /weekly-x-posts, follow the complete workflow.
Confirm that you understand.
```

4. If the assistant cannot see your recent activity, provide your notes or weekly journal (see section 3).
5. Enter:

```text
/weekly-x-posts
```

Keep using the same chat. If you start a new one, supply the skill again unless your platform has saved the instructions. The slash command is simply text the assistant recognises; it does not have to be a built-in command.

### Method B — Persistent project or reusable instructions

Best if you plan to use the skill every week.

1. Create a dedicated project, custom assistant or reusable prompt, if your platform offers one.
2. Name it **Weekly X Posts**.
3. Paste the contents of `SKILL.md` into its persistent instructions and save. If the platform only accepts files, attach the file and add an instruction to follow it whenever you request the workflow.
4. Add or connect relevant journals, project notes or conversation summaries that you are comfortable sharing.
5. Open a chat inside that project or assistant and enter `/weekly-x-posts`.

This approach can be used with project-based assistants such as ChatGPT, Claude or Kimi where the necessary features are available. Menu names and availability vary. If your platform does not offer persistent instructions, use Method A.

### Method C — Native agent skill

Best for agents that support reusable `SKILL.md` folders.

**Claude Code — macOS / Linux**

Open your terminal and run:

```bash
git clone https://github.com/robert-awere/my-claude-skills.git
mkdir -p ~/.claude/skills
cp -r my-claude-skills/skills/weekly-x-posts ~/.claude/skills/
```

**Claude Code — Windows PowerShell**

```powershell
git clone https://github.com/robert-awere/my-claude-skills.git
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse my-claude-skills/skills/weekly-x-posts "$HOME/.claude/skills/"
```

Git is required for these commands. If Git is not installed, download and unzip the repository instead, then copy the entire `weekly-x-posts` folder into your personal Claude skills directory. The final path must be `~/.claude/skills/weekly-x-posts/SKILL.md` (under your home folder on Windows too).

For a project-only installation, copy the folder into `.claude/skills/` inside the project instead.

Start Claude Code or restart the session if needed. Enter `/weekly-x-posts`. The skill is configured for deliberate user invocation.

**Hermes, OpenClaw and other skill-aware agents**

1. Check the agent's documentation or skill manager for its supported local skill directory or import method.
2. Import or copy the complete `weekly-x-posts` folder, keeping the filename `SKILL.md`.
3. Enable or reload the skill if your agent requires it.
4. Open a new session and invoke the skill using the platform's supported command or ask it to run Weekly X Posts.

Native loading conventions differ between agents. Claude-specific YAML options may be ignored or need adapting. If native installation or invocation is not supported, use Method A or B with the Markdown instructions. No custom scripts or dependencies are required by this editorial skill.

## 3. Give the agent something real to write about

The workflow needs evidence of your activity over the previous seven days. It can only read information that is available to it and that you authorise.

If it already has access to relevant conversations, journals or project records, ask it to use those. Otherwise, copy the following template into your chat and fill in what you remember. A few useful notes are enough.

```text
MY WEEKLY CONTEXT

Dates:
What I worked on:
What I completed:
What I tried or tested:
What went wrong:
What I learned:
Useful tools or discoveries:
Ideas, opinions or questions:
Anything that must remain private:
```

You can also attach a weekly journal, project summary or relevant conversation export. Do not include passwords, client information or confidential work details. The skill does not automatically transfer memory between AI platforms.

## 4. Run the skill

Once the instructions and context are available, send:

```text
/weekly-x-posts
```

If your assistant does not recognise slash commands, send:

```text
Run the Weekly X Posts workflow now. Use the supplied
SKILL.md instructions and my last seven days of available
activity. Return up to 10 validated, copy-ready X posts.
```

The agent should review your context, identify worthwhile lessons, draft varied posts, check evidence and character limits, and present an editorial report. It may return fewer than ten posts, or none if the available material does not justify them.

## 5. What you receive

Every accepted draft should contain:

- A maximum of 280 X-weighted characters, including hashtags and any CTA.
- Two or three relevant hashtags and naturally placed search keywords.
- A casual, human voice and a useful lesson, tip, observation or question.
- A purposeful CTA only when it earns its place.
- Separate metadata: character count, keywords, CTA purpose, source and editorial score.

You also receive an editor's shortlist and a concise quality report. Only the post itself should be copied to X.

### Example (illustrative)

> Before giving an AI agent more autonomy, give it clear goals, retry limits and stopping conditions.
>
> Try this on your next AI coding project.
>
> #AgenticAI #AIEngineering

Review each draft for accuracy, personal voice and privacy. If a count is not verified, check it in the X composer before posting. Publish manually when you are happy with it. The skill does not post automatically.

## 6. Use it again next week

Keep your journal or project notes up to date. Return to the same chat, project or installed skill and enter `/weekly-x-posts` again. The review period moves forward with each run.

If you want to share a new angle on an existing subject, tell the agent what has changed. Supply previous posts if the agent cannot otherwise check for duplicates.

To update an installation, download the latest `SKILL.md` from this repository and replace the saved instructions or installed file. If you cloned the repository, run `git pull` inside it before copying the updated folder again.

## 7. Troubleshooting

| Problem | What to do |
| --- | --- |
| The command is not recognised | Use the plain-language run command in section 4. |
| The agent cannot find the skill | Paste or attach SKILL.md again, or check its native skill location. |
| The posts feel generic | Provide specific recent events, decisions, failures and lessons. |
| The agent has no memory of my week | Supply the weekly context template or a journal. |
| The agent invents an achievement | Ask it to remove unsupported claims and regenerate using evidence only. |
| Character counts are uncertain | Ask for a programmatic check if available; check the final text in X. |
| Only a few posts are returned | This is intentional: useful material matters more than filling a quota. |
| The agent asks to publish automatically | Decline. Review and approve posts yourself. |

---

**The simplest setup:** copy SKILL.md → provide your weekly context → enter /weekly-x-posts → review and share.

[Back to the skills catalogue](../../README.md)
