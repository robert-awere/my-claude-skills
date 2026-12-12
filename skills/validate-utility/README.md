# Validate Utility

Find out who needs your tool, what they use today and how many pageviews might cover your costs.

## Install once

**ChatGPT, Claude chat or Kimi** — Open [SKILL.md](SKILL.md), copy the full text into a chat or project and add your request below it. If slash commands are unavailable, write “Follow these instructions” and use the example without `/validate-utility`.

**Claude Code or Hermes** — [Download the repository ZIP](https://github.com/robert-awere/my-claude-skills/archive/refs/heads/main.zip) and unpack it. Open a terminal in the unpacked folder containing `skills`. Copy the whole `skills/validate-utility` folder so its supporting files stay together. Back up any existing copy before updating.

For Claude Code on macOS or Linux, run

```bash
mkdir -p ~/.claude/skills
cp -R skills/validate-utility ~/.claude/skills/
```

For Claude Code on Windows, run in PowerShell

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills"
Copy-Item -Recurse "skills/validate-utility" "$HOME/.claude/skills/"
```

For Hermes, replace `.claude` with `.hermes` in both lines. Start a fresh session. If the command is missing, check that `validate-utility/SKILL.md` sits directly inside your agent’s skills directory.

## First check

Can a simple Google search or an ordinary chatbot conversation finish the job? The skill checks both before spending research credits. A search result pointing to another tool counts as competition. A chatbot that explains how to measure something still leaves you to take the measurement.

- **PASS** means skip the idea. Either route already delivers the result.
- **HOLD** means a comparison is uncertain. The report tells you what to check.
- **CONTINUE** means both routes leave a real task undone. Only then does market research begin.

For a batch, each idea gets its own check. A promising ad rate cannot override the result.

## Try it

```text
/validate-utility Compare a word counter for one sentence and a live browser microphone clipping detector for UK podcasters. Use GBP and free public sources. Show the strongest reason against each idea and suggest one low-cost test.
```

For ideas that reach market research, check the report for dated links, real user problems, competing tools, traffic assumptions and missing evidence. Live research needs web access. If browsing is unavailable, provide your sources and treat the result as provisional.

| Verdict | What to do next |
| --- | --- |
| BUILD | Start with the smallest useful version. |
| TEST | Run a cheap experiment before committing to a build. |
| HOLD | Collect the missing evidence about demand or competition. |
| PASS | Skip this version and review the reason. |

## Check the numbers yourself

Page RPM means earnings per 1,000 pageviews. An advertiser’s cost per click cannot tell you what your site will earn.

The optional [calculator](scripts/economics.py) uses Python 3 with no extra packages. From the unpacked repository root, run the following fictional example.

```bash
python3 skills/validate-utility/scripts/economics.py 20000 8 30 1 100
```

On Windows, use `py -3` in place of `python3` if needed. The five inputs are monthly pageviews, page RPM, fixed monthly cost, variable cost per 1,000 views and target monthly profit. Use one currency throughout.

With these assumptions, 20,000 views earn £160. Subtract £30 in fixed costs and £20 in variable costs to get £110. Reaching £100 takes at least 18,572 views. Use zero for the last input to find break-even. Without Python, ask the agent to show the arithmetic from SKILL.md.

If you decide to build, pass the audience, inputs and expected output to [Cinematic Website](../cinematic-website/README.md).

[Back to the catalogue](../../README.md)
