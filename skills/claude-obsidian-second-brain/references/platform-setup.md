# Claude Code and Obsidian setup

This variant requires Claude Code with filesystem access to a Markdown vault. Obsidian is the viewing layer and does not need to be running while Claude edits files.

## Install the Claude skill

- **Personal scope:** copy the complete `claude-obsidian-second-brain/` directory to `~/.claude/skills/claude-obsidian-second-brain/`.
- **Project scope:** copy it to `.claude/skills/claude-obsidian-second-brain/` in the project.
- Keep `SKILL.md`, `references/`, `scripts/`, and `assets/` together. Copying only `SKILL.md` drops the templates and health checker.
- Invoke with `/claude-obsidian-second-brain` or ask Claude to use the skill naturally.
- If a newly added skill is not visible, run `/reload-skills`.

## Configure the vault

1. Choose one absolute path, such as `/home/user/notes/wiki`, and quote it when it contains spaces.
2. Open that exact folder in Obsidian with **Open folder as vault**.
3. Give Claude Code the path directly:

> Use `/absolute/path/to/wiki` as my Obsidian second-brain vault. Follow its `SCHEMA.md`; never modify existing files in `raw/` or anything in `my-notes/`.

4. Grant filesystem access only to the intended vault where practical. Do not place credentials in vault pages, prompts, logs, or source metadata.

For project use, record the same path and read-only rules in the project's `CLAUDE.md` so future sessions inherit them.

## Obsidian settings

1. Keep **Settings → Files and links → Use [[Wikilinks]]** enabled.
2. Set **Attachment folder path** to `raw/assets/` when local attachments are useful.
3. Use **Graph view** to inspect hubs and orphans. Filter `-path:raw` to hide raw material.
4. Optionally use Obsidian Web Clipper to save articles into `raw/inbox/` or `raw/articles/`.
5. Optionally bind **Download attachments for current file** to a hotkey so clipped images are stored locally. Read article text first, then inspect referenced images separately when Claude cannot parse inline images in one pass.
6. Dataview can query YAML frontmatter, and Marp can turn filed syntheses into slides. Both are optional.

## Long source captures

Check whether the active extraction tool truncated the source. Raise its limit when supported, or capture the complete document locally and ingest it in coherent sections. Preserve headings and document structure, and mark partial captures honestly. A higher extraction limit can increase context and model usage.

## Routines

Create routines only when the user explicitly asks. Use an explicitly available Claude Code or host scheduler. If no scheduler exists, provide the daily and weekly prompts from `SKILL.md` or an external scheduling plan; never claim a recurring job was created.

Run each prompt manually once before scheduling. Verify changed files, answer quality, and actual model usage. Select a smaller routine model only if it maintains acceptable quality.

## Cost and reliability

- Measure actual token/provider usage for a representative ingest, query, and lint run.
- Start with one source or a small inbox batch before unattended runs.
- Expect one source to touch several pages; batch shared updates to avoid repeated reads.
- Keep the 10-existing-page approval guardrail unless the user deliberately overrides it for a defined routine.
- Keep raw sources and Git save points so generated pages can be audited or rebuilt.
- Treat cited answers as leads, not automatic fact-checking. Verify consequential claims against underlying sources.

## Troubleshooting

| Symptom | Check |
|---|---|
| Skill not listed | Confirm the full directory is under the Claude skills root and run `/reload-skills`. |
| Slash command not found | Invoke `/claude-obsidian-second-brain`, not the Hermes variant name. |
| Claude and Obsidian show different content | Compare absolute paths and open the same folder as the vault. |
| Raw notes overwhelm the graph | Apply `-path:raw`. |
| Wiki pages lack source graph edges | Add body-level `[[...]]` links under `## Sources`, not only frontmatter. |
| YouTube note contains only metadata | Transcript extraction failed; follow the fallback chain and keep `transcript unavailable` visible. |
| Long article is incomplete | Check tool limits and `capture_status`; never present a partial capture as complete. |
| Health checker reports an orphan | Add a meaningful topical inbound link; an index-only link does not make a page integrated. |
