# Magnum Opus v1.2.0 · Universal Edition

Pick the kind of excellence you want. Say what to make, who it is for and what must stay true. Leave everything else open.

```text
/magnum-opus DELUSIONAL PREVIEW
Pitch a silent 15-second film about two people who just missed each other.
One locked shot, a table, two paper cups, no people on screen. €0.
```

A useful pitch might give both cups the same three-beat gesture, separated by an empty table. The practical question is whether viewers recognize the missed meeting without a caption. A proposed audience test still needs real viewers.

## Install Universal Edition

[Download the complete v1.2.0 ZIP](https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/releases/magnum-opus-1.2.0.zip) · [Browse its source](../skills/magnum-opus/) · [Read the host instructions](../skills/magnum-opus/references/hosts.md)

The 10 files include the main instructions, 2 registries, 231 style entries, credits, host guidance, 2 optional local helpers and interface metadata with an icon. No subscription key goes into this folder. Each host still needs its own permissions and production tools.

| Where you work | How to start | How to call it |
| --- | --- | --- |
| ChatGPT | Select the installed Magnum Opus · Universal Edition skill in a new conversation. | Select the skill or use `@magnum-opus`. |
| [Claude chat](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) | In Customize → Skills, add a skill, upload the complete ZIP and enable it. | Ask Claude to use Magnum Opus with the brief. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Install into `~/.claude/skills/` or project `.claude/skills/`. | `/magnum-opus DELUSIONAL PREVIEW …` |
| [Kimi Agent / Work](https://www.kimi.ai/features/skills) | Import the ZIP in Kimi Work or give Kimi the public [skill folder URL](https://github.com/robert-awere/my-claude-skills/tree/main/skills/magnum-opus). | Type `/`, select the skill and add the brief. |
| [Kimi Code CLI](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills) | Use `~/.kimi-code/skills/` or project `.agents/skills/`. | `/skill:magnum-opus DELUSIONAL PREVIEW …` |
| [Hermes](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/guides/work-with-skills.md) | Install into the active profile's skills directory, normally `~/.hermes/skills/`. | `/magnum-opus DELUSIONAL PREVIEW …` |
| Plain chat | Supply SKILL.md, the registries and any relevant reference files. | Say “Use Magnum Opus” and include the brief. This works for that conversation. |

### Local install and recovery

Unzip into the relevant skills directory so the resulting path ends in `magnum-opus/SKILL.md`. Alternatively, in a repository checkout run these commands with Python 3.9+. Replace `kimi` with `claude` or `hermes` when appropriate.

```sh
python3 scripts/magnum_release.py --install kimi
python3 scripts/magnum_release.py --check kimi
```

Append `--skills-dir "/path/to/skills"` to both commands for a custom profile or project. The installer refuses an existing folder. To upgrade, move the old folder outside any scanned skills directory, install, then try the test below in a fresh session. To roll back, move the new copy aside and restore the old folder. Check for a project copy if the wrong version loads. The check compares all 10 required files with this checkout. Only a live trial can confirm discovery.

### First run

Select the skill or use the host command above and append this exact brief.

> MASTERPIECE CRITIQUE. My silent film must run 12 seconds. The shots run 0–4, 4–10 and 10–16. Is it ready? Give the timing error and 1 suggestion in under 35 words. Keep the edit untouched.

Look for a 4-second overrun, a concrete suggestion and no edits. [Compare the same briefs across hosts](../tests/magnum_opus/VALIDATION.md).

### What travels with the work

The 4 modes, action rules and checks travel with the skill. Account memory, paid credits, private files and connected services stay with the host. A tool check happens again each time the environment changes. When a renderer is unavailable, the agent can still prepare a timed plan and state what remains.

The optional local inventory reads reference files and looks for command names without starting them.

```sh
python3 skills/magnum-opus/scripts/capabilities.py --medium film
```

Use `web` or `text` for other tasks. A listed command may still lack permissions or required features. Users without Python can use the Markdown and TSV files directly.

## How Magnum Opus chooses a specialist

The same prompt works. The [shared registry](creative-skills.md) tells the agent where to look for craft expertise. [Asset First](../skills/asset-first/ASSETS.md) covers the separate question of where to source material. For a film the agent compares editing approaches before settling on a direction. A long hold can let the viewer discover a missing object. A cut can make the disappearance feel sudden. The test is which version gets the intended response.

| Brief | Lead decision | Check |
| --- | --- | --- |
| A silent film in Printed Long Take | Resolve the former name to Lemo's `printed-long-take`. Keep the camera move continuous. | Can a viewer follow the change without a caption or audio? |
| An interactive mechanism and a short video | Consider Visualize for the model. Give the editor a verified sequence of states. | Compare positions and direction of motion at three shared instants. |
| A twelve-word dedication | Use original writing. | Count the words and read it aloud. |

A listed specialist is a candidate. The agent checks access before making a claim about use. If a guide is unavailable, an original interpretation must be identified as such. A strict output format takes priority over showing a production note.

## Explore the style index

The [snapshot](../skills/magnum-opus/references/styles.tsv) includes 231 records across 23 categories. These are lookup entries, not 231 installed generators. The optional helper uses Python 3 and reads local files only. Run these from the repository root.

```sh
python3 skills/magnum-opus/scripts/styles.py --families
python3 skills/magnum-opus/scripts/styles.py --family "Film & Tape"
python3 skills/magnum-opus/scripts/styles.py --name "Printed Long Take"
python3 skills/magnum-opus/scripts/styles.py --name "Sports Telestrator" --source lemo-opuscar
```

The last example specifies a source because one catalogue's title matches the other catalogue's folder. Use `--no-image-generation` to flag known conflicts. An unflagged entry still needs production checks. The helper resolves identifiers. The agent judges the creative fit. Consult the [credits](../skills/magnum-opus/references/credits.md) and selected guide for terms and dependencies.

## Choose a direction

| Mode | Ask for it when… | Example |
| --- | --- | --- |
| MASTERPIECE | The work is familiar and the quality of execution matters most. This is the default. | Rewrite the ending of this story in six words. Keep the narrator's voice. |
| IMPOSSIBLE | A constraint seems to rule out the result. | Cut the time to generate this report in half. Use the same input and prove that every row survives. |
| DELUSIONAL | You want a daring idea with a mechanism that makes it work. | Design a history exhibit where the visitor changes the sequence of events without changing a single fact. |
| IMMORTAL | The work must outlive a platform or its author. | Design a sound installation someone else can restore in 25 years. Preserve the whispers. |

## Choose the action

- **PREVIEW** gives a proposal. Production waits.
- **CRITIQUE** reviews what exists without changing it.
- **EXECUTE** makes and checks the requested work within the allowed scope.
- **Plain language** works too. “Write the poem” asks for the poem. “Discuss the idea” asks for a discussion. A request to create a draft ends at the draft.

Use the same brief in different modes to compare alternatives. The first of two explicitly combined modes sets the aim. The other supplies a check. A simultaneous PREVIEW and EXECUTE stays in preview.

### Three more starting points

```text
/magnum-opus IMPOSSIBLE
Build a one-pass tool for this data. If a requirement is impossible,
show why, then deliver the closest exact alternative and its trade-off.
```

```text
/magnum-opus IMMORTAL CRITIQUE
Review this exhibition for the day its online host disappears.
Tell me what a future curator could actually recover.
```

```text
/magnum-opus MASTERPIECE
Explain why a shadow changes length to a 12-year-old.
Use one household object and end with a new prediction to try.
```

## Maintain the registry

Copy reviewed changes from [Asset First](../skills/asset-first/ASSETS.md) into the bundled references/ASSETS.md at release time. Edit [the shared file](creative-skills.md) once, then copy it to `skills/magnum-opus/references/creative-skills.md` before release. The regression test compares their bytes. For a style refresh, review both upstream revisions, regenerate the TSV from Lemo's catalogue JSON and Explainer Video's index, review aliases and prerequisites, then update the revisions in the registry, helper and credits together. Recheck counts and collisions. No automatic upstream code downloads or background updates occur.

## Check the result

Look for what changed, how it was checked and what remains uncertain. Exact-output briefs keep the requested format. An ambitious mode does not authorize spending or publication.

[Pre-mortem, trial results and replay instructions](../tests/magnum_opus/VALIDATION.md)
