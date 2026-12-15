# Ambition · v1.0.0

What would make this project more useful, and how would we know?

Give Ambition a rough idea. It looks for a stronger outcome, compares it with the simplest approach and suggests a fair test. It can also decide that your original idea is enough.

## Try it in 30 seconds

```text
/ambition PRO PREVIEW Help remote workers decide what to do when their video freezes during a call. No accounts, no storage of personal data and no paid services.
```

One possible recommendation is a two-question guide that offers a reversible next step while the meeting continues. Compare it with a plain checklist. Give both groups the same call problems and measure how many people pick a helpful action within 20 seconds. Keep the checklist if the guide adds confusion. The time target is a proposal. Nobody has tested this example with users yet.

When you like the plan, say “Go ahead with the guide. Build and test it locally. Keep it private.” If you switch chats, bring the agreed brief with you.

## Pick the level of effort

| Mode | Use it for | What to expect |
| --- | --- | --- |
| LIGHT | A small change | One improvement and one check, with very little explanation. |
| PRO (default) | A meaningful project decision | A comparison with the simple approach, a risky assumption and a recommendation. |
| MOONSHOT | A difficult or unusual ambition | A bolder option, a cheap experiment, a limit, a reason to stop and a fallback. |

**Choose the action separately.** Use PREVIEW to see the proposal and stop. Use EXECUTE to do the work within the limits you set. A direct instruction to build or fix something also permits work within that scope. If your intent is unclear, Ambition previews first. Instructions to wait, stay within budget or keep work private still apply.

```text
/ambition LIGHT Rewrite my bug report so someone can reproduce it. Keep it under 80 words.
```

```text
/ambition EXECUTE PRO Check our failure rates by device before recommending a rollout. Use only the attached counts.
```

```text
/ambition MOONSHOT PREVIEW Pitch a silent 20-second film about time slipping away. I have a phone, a glass of water, 30 minutes and no budget.
```

## Install or use as plain text

**Any chat, including Kimi, Claude or ChatGPT.** Open [SKILL.md](SKILL.md), paste its contents into the chat or project instructions, then add your brief. If the app treats slash commands as ordinary text, write “Use Ambition in PRO PREVIEW mode” followed by the task. If Ambition is already installed, simply select it or ask for it by name.

**Claude Code or Hermes.** [Download the repository](https://github.com/robert-awere/my-claude-skills/archive/refs/heads/main.zip), unpack it and open a terminal in the folder containing `skills`. Choose one destination below. Back up an existing copy before updating.

For Claude Code on macOS or Linux, run

```bash
mkdir -p "$HOME/.claude/skills"
cp -R skills/ambition "$HOME/.claude/skills/"
```

For Hermes on macOS or Linux, run

```bash
mkdir -p "$HOME/.hermes/skills"
cp -R skills/ambition "$HOME/.hermes/skills/"
```

For Claude Code in Windows PowerShell, run

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills"
Copy-Item -Recurse skills/ambition "$HOME/.claude/skills/"
```

Open a fresh session and try the first example. For a project-only Claude Code install, copy the folder into that project's `.claude/skills/`. Native discovery and command syntax vary by host. The instructions require no packages or API keys. Running a particular test may require data or tools the host lacks.

## How it works

- **Speed** removes delays while protecting quality.
- **Altitude** asks what the output should help someone do.
- **Depth** checks assumptions using original evidence and professional methods.
- **Range** borrows a useful technique from another field.

Use the one or two ideas that help most. For a web utility, pass the chosen brief to [Validate Utility](../validate-utility/README.md) to check demand. If the idea survives, [Cinematic Website](../cinematic-website/README.md) can help build it. Each step is optional.

**Limits.** Ambition cannot measure demand, verify facts or gather audience feedback without evidence. A proposed test is still a proposal. It grants no access to private accounts and gives no permission to spend or publish.

## Sources and verification

The four questions draw on Felix Rieseberg's [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) (13 October 2026). See also [RoboNuggets' related Claude skill](https://github.com/robonuggets/be-ambitious). This implementation adds three effort levels, separate preview and execution choices, and explicit stop conditions.

[Read the test cases and results](VALIDATION.md) · [View the instructions](SKILL.md) · [Back to the catalogue](../../README.md)
