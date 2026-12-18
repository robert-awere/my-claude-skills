# Magnum Opus v1.1.0

Pick the kind of excellence you want. Say what to make, who it is for and what must stay true. Leave everything else open.

```text
/magnum-opus DELUSIONAL PREVIEW
Pitch a silent 15-second film about two people who just missed each other.
One locked shot, a table, two paper cups, no people on screen. €0.
```

A useful pitch might give both cups the same three-beat gesture, separated by an empty table. The practical question is whether viewers recognize the missed meeting without a caption. A proposed audience test still needs real viewers.

## How v1.1 chooses a specialist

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

## Install

Copy only [skills/magnum-opus](../skills/magnum-opus/) into the skills directory your agent actually loads. With a local clone, run the following from the repository root for a new Claude Code installation.

```sh
mkdir -p "$HOME/.claude/skills"
cp -R skills/magnum-opus "$HOME/.claude/skills/"
```

For a project-only installation, use the project's `.claude/skills/` directory instead. For Hermes, use its configured skills path. In a plain chat, supply [SKILL.md](../skills/magnum-opus/SKILL.md), the [registry](creative-skills.md) and the [index](../skills/magnum-opus/references/styles.tsv) for film, followed by the brief. Native command discovery depends on the host. The portable command is `/magnum-opus`. The spelling `magnum-opus_v1` is understood in text once the instructions are loaded.

The skill needs no packages, paid API, database or extra model. Actual projects may require tools or assets. For relevant visual work it uses [Asset First](../skills/asset-first/SKILL.md) and its [shared registry](../skills/asset-first/ASSETS.md) where permitted. [Ambition](../skills/ambition/) can strengthen the brief. [Cinematic Website](../skills/cinematic-website/) can handle a site. Other specialists are optional. Missing access must be disclosed when it affects the result.

## Maintain the registry

Edit [the shared file](creative-skills.md) once, then copy it to `skills/magnum-opus/references/creative-skills.md` before release. The regression test compares their bytes. For a style refresh, review both upstream revisions, regenerate the TSV from Lemo's catalogue JSON and Explainer Video's index, review aliases and prerequisites, then update the revisions in the registry, helper and credits together. Recheck counts and collisions. No automatic upstream code downloads or background updates occur.

## Check the result

Look for what changed, how it was checked and what remains uncertain. Exact-output briefs keep the requested format. An ambitious mode does not authorize spending or publication.

[Pre-mortem, trial results and replay instructions](../tests/magnum_opus/VALIDATION.md)
