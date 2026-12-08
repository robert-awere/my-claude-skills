# Hermes Agent and Obsidian setup

## Contents

- Install the Hermes skill
- Optional official integrations
- Configure one shared vault path
- Obsidian settings
- Long source captures
- Hermes routines
- Cost and reliability
- Troubleshooting

This variant requires Hermes Agent with filesystem access to a Markdown vault. Obsidian is the viewing layer and does not need to be running while Hermes edits files.

## Install the Hermes skill

1. Copy the complete `hermes-obsidian-second-brain/` directory to `~/.hermes/skills/hermes-obsidian-second-brain/`, optionally under a category such as `~/.hermes/skills/research/hermes-obsidian-second-brain/`.
2. Keep `SKILL.md`, `references/`, `scripts/`, and `assets/` together.
3. Start a new session or use `/reset` if the new skill is not yet indexed.
4. Verify with `hermes skills list` or `/skills search hermes-obsidian-second-brain`.
5. Invoke with `/hermes-obsidian-second-brain` or ask Hermes to use the skill naturally.

## Optional official integrations

The skill works with filesystem tools alone. For the native integration shown in the source video, install the official components when available:

```bash
hermes plugins install obsidian --enable
hermes skills install official/research/llm-wiki
```

Use this Hermes variant for the shared-vault setup, YouTube capture, house rules, and routines. Use the official `llm-wiki` skill alongside it when its additional workflow guidance is useful; do not treat it as a prerequisite.

## Configure one shared vault path

Choose one absolute path, such as `/home/user/notes/wiki`, and quote it when it contains spaces. Open that exact folder in Obsidian with **Open folder as vault**.

The video's shared-path configuration uses:

```bash
hermes config set WIKI_PATH "<absolute-vault-path>"
hermes config set OBSIDIAN_VAULT_PATH "<absolute-vault-path>"
hermes gateway restart
```

Some official `llm-wiki` releases expose `skills.config.wiki.path` instead of relying on `WIKI_PATH`. Inspect the active configuration and current documentation; when both are present, keep them pointed at the same vault. Do not report a setting as successful if the command rejects it.

From a new Hermes chat, ask for `echo $WIKI_PATH` when using that variable. If it prints nothing, add `WIKI_PATH` and `OBSIDIAN_VAULT_PATH` to `terminal.env_passthrough` in `config.yaml`, then restart the gateway.

Grant filesystem access only to the intended vault where practical. Do not place credentials in vault pages, prompts, logs, or source metadata.

## Obsidian settings

1. Keep **Settings → Files and links → Use [[Wikilinks]]** enabled.
2. Set **Attachment folder path** to `raw/assets/` when local attachments are useful.
3. Use **Graph view** to inspect hubs and orphans. Filter `-path:raw` to hide raw material.
4. Optionally use Obsidian Web Clipper to save articles into `raw/inbox/` or `raw/articles/`.
5. Optionally bind **Download attachments for current file** to a hotkey so clipped images are stored locally. Read article text first, then inspect referenced images separately when Hermes cannot parse inline images in one pass.
6. Dataview can query YAML frontmatter, and Marp can turn filed syntheses into slides. Both are optional.

## Long source captures

The Hermes web extractor may truncate long pages at its configured character limit. When supported by the installed release, raise it deliberately:

```bash
hermes config set web.extract_char_limit 100000
```

A higher limit increases context and model usage. For very long documents, capture the complete source locally and ingest it in coherent sections without losing document structure. Mark partial captures honestly.

## Hermes routines

Create routines only when the user explicitly asks. Run each daily or weekly prompt manually once, verify changed files and cost, then schedule it through Hermes.

Hermes runs routines through its gateway. Check status with:

```bash
hermes cron status
```

Use **Run now** in Routines when available to test. Restart the gateway after changing vault environment paths so scheduled jobs inherit them. Select a smaller routine model only after checking quality; an inexpensive job that corrupts a wiki is not a saving.

## Cost and reliability

- Measure actual model/token usage for a representative ingest, query, and lint run.
- Start with one source or a small inbox batch before unattended runs.
- Expect one source to touch several pages; batch shared updates instead of repeatedly rereading the same pages.
- Keep the 10-existing-page approval guardrail unless the user deliberately overrides it for a defined routine.
- Keep raw sources and Git save points so generated pages can be audited or rebuilt.
- Treat cited answers as leads, not automatic fact-checking. Verify consequential claims against underlying sources.

## Troubleshooting

| Symptom | Check |
|---|---|
| Skill not listed | Confirm the full directory is under `~/.hermes/skills/`; start a new session or use `/reset`. |
| Slash command not found | Invoke `/hermes-obsidian-second-brain`, not the Claude variant name. |
| Hermes and Obsidian show different content | Compare absolute paths and open the same folder as the vault. |
| `WIKI_PATH` is empty | Check `terminal.env_passthrough`, then restart the gateway. |
| Scheduled run uses the old path | Restart the gateway and verify environment passthrough. |
| Raw notes overwhelm the graph | Apply `-path:raw`. |
| Wiki pages lack source graph edges | Add body-level `[[...]]` links under `## Sources`, not only frontmatter. |
| YouTube note contains only metadata | Follow the fallback chain and keep `transcript unavailable` visible. |
| Long article is incomplete | Check `web.extract_char_limit` and `capture_status`; never present a partial capture as complete. |
| Health checker reports an orphan | Add a meaningful topical inbound link; an index-only link does not make a page integrated. |
