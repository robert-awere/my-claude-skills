---
name: hermes-obsidian-second-brain
description: Build and maintain a persistent, cited Obsidian second brain with Hermes Agent. Use when setting up a shared Markdown vault, configuring Hermes and its optional Obsidian integration, initializing a Karpathy-style LLM wiki, ingesting articles/PDFs/notes/YouTube videos into raw/inbox, answering questions with wikilink citations, linking existing notes without editing them, checking broken links/orphans/index drift, or creating explicitly requested Hermes daily-ingest and weekly-health-check routines.
---

# Hermes Agent Obsidian Second Brain

Build a compounding knowledge base rather than re-retrieving raw documents for every question. Keep raw sources immutable, let the agent maintain the linked wiki, and use Obsidian as the viewing and navigation layer.

This variant is designed specifically for Hermes Agent. It works with filesystem tools alone and can also use the official Obsidian plugin and `llm-wiki` skill. No Claude Code installation or configuration is required.

## Operating contract

1. Resolve the vault path in this order: an explicit path in the request, existing project/platform configuration, an unambiguous discovered vault, then ask. Never invent a path.
2. Read [platform-setup.md](references/platform-setup.md) for installation, shared-path configuration, scheduling, or platform troubleshooting.
3. Read [vault-conventions.md](references/vault-conventions.md) before initializing a vault or changing its page structure.
4. On every existing-vault session, orient before acting:
   - Read `SCHEMA.md` for domain, rules, tags, and thresholds.
   - Read `index.md` for existing pages.
   - Read the last 20–30 entries in `log.md` for recent activity.
   - Search filenames and content for the current topic before creating pages.
5. Treat `raw/` as immutable after capture. Treat `my-notes/` as read-only: never create, edit, move, or delete anything there.
6. Ask before changing 10 or more existing wiki pages unless the user has explicitly pre-authorized that operation or routine. Report the proposed scope when asking.
7. Never create a scheduled job, install software, push to a remote, or send content externally unless explicitly requested. Local file edits within the authorized wiki are the default boundary.
8. Cite claims to specific wiki pages and underlying sources. Mark inference separately, preserve material contradictions, and remind the user to verify consequential answers.

## Choose the workflow

- **New vault** → Initialize below.
- **Add sources** → Ingest below.
- **YouTube source** → Capture with the YouTube fallback chain, then ingest only if asked.
- **Question or synthesis** → Query below.
- **Existing personal notes** → Link them read-only below.
- **Audit or repair** → Lint below.
- **Recurring automation** → Prepare routines only after an explicit scheduling request.

## Initialize a vault

1. Confirm the full vault path and a specific domain such as `AI infrastructure research`, not `notes`.
2. Create this structure:

```text
vault/
├── SCHEMA.md
├── index.md
├── log.md
├── raw/
│   ├── inbox/
│   ├── articles/
│   ├── papers/
│   ├── transcripts/
│   └── assets/
├── my-notes/
├── entities/
├── concepts/
├── comparisons/
└── queries/
```

3. Copy `assets/vault-template/SCHEMA.md`, `index.md`, and `log.md` into the vault. Replace the domain placeholder and define 10–20 useful top-level tags. Do not overwrite an existing schema.
4. Point Hermes and Obsidian at the same folder. When using the optional Obsidian plugin, keep its vault path identical to the wiki path. In Obsidian, choose **Open folder as vault** and keep **Settings → Files and links → Use [[Wikilinks]]** enabled.
5. Set Obsidian's attachment folder to `raw/assets/` when local images are useful. Use the graph filter `-path:raw` when raw notes crowd the graph.
6. Initialize Git and make a local save point when requested. Never push without separate authorization.
7. Verify that the schema, index, log, inbox, and read-only notes folder exist. Report the vault path and invite the first source.

## Ingest sources

1. **Capture once.** Save each URL, file, or pasted source under the correct `raw/` subdirectory with a descriptive lowercase-hyphenated filename. Include title, author/channel, publication date when available, source URL, retrieval date, and a SHA-256 hash of the captured body.
2. **Be honest about capture.** If extraction fails or is partial, record the limitation in the raw note. Never manufacture a transcript, quotation, date, or missing section.
3. **Discuss takeaways in interactive mode** when useful. Skip this step for explicitly unattended or batch runs.
4. **Find integration targets.** Search the index and wiki for existing entities, concepts, comparisons, contradictions, and source citations.
5. **Integrate rather than summarize in isolation:**
   - Create a page only when the subject is central to one source or appears meaningfully in at least two sources.
   - Update existing pages instead of creating duplicates.
   - Add or refine at least two useful wikilinks where the content supports them; do not add artificial links just to meet a count.
   - End every generated wiki page with a body-level `## Sources` section containing wikilinks to its raw source notes. This also makes source relationships visible in Obsidian's graph.
   - Use only tags declared in `SCHEMA.md`; add a needed tag to the taxonomy first.
6. **Handle conflicts explicitly.** Check dates and source quality. Keep competing claims with dates and citations when a conflict remains unresolved; never silently overwrite one position.
7. **Finish the bookkeeping.** Add every new page to `index.md`, refresh its page count/date, and append one `log.md` entry listing every created or updated file.
8. **Verify and report.** Check new wikilinks and sources, then give the user a concise list of changed files and unresolved questions.

For batches, read all inbox items first, plan shared page updates across the batch, edit each page once, and update the index and log once. Process only new inbox items; do not silently expand to the whole vault.

## Capture YouTube videos

Use the first available method, then fall back in order:

1. Use an available transcript/caption extraction tool and preserve title, channel, publication date, description, source URL, and transcript.
2. If `defuddle` is available, run `defuddle parse "<url>" --json`. Ask before installing it with `npm i -g defuddle`.
3. If no transcript is returned and `yt-dlp` is available, run:

```bash
yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs "en.*" --sub-format vtt -o "%(id)s" "<url>"
```

Convert captions to plain text by removing timestamps and duplicated rolling-caption lines. Ask before installing `yt-dlp`.
4. If transcript capture fails, retrieve metadata from `https://www.youtube.com/oembed?url=<url>&format=json` and write `transcript unavailable` prominently. Metadata alone is not enough to summarize the video's contents.

Save the result as `raw/transcripts/<slug>-<video-id>.md` with the standard source metadata and body hash. Do not ingest it into wiki pages unless the user asked for ingestion.

## Query and compound answers

1. Start with `index.md`; for large wikis or uncertain coverage, also search all relevant Markdown files.
2. Read the matching wiki pages and inspect underlying raw sources for important, surprising, or disputed claims.
3. Answer with inline wikilink citations such as `[[page-name]]`. Distinguish direct evidence, synthesis, and uncertainty.
4. File a substantial comparison, deep dive, or novel synthesis under `queries/` or `comparisons/` when it would be costly to re-derive. Do not file trivial lookups.
5. Add any filed answer to the index, link it to related pages and sources, and append a query entry to the log.

## Link existing notes without changing them

1. Keep the user's notes in `my-notes/`; if they are elsewhere, ask before copying or moving them.
2. Read the notes and link relevant wiki pages to them. Do not copy them into `raw/` and do not alter their content or filenames.
3. Add citations to `my-notes/` only where supported. A read-only personal note is evidence about what the user recorded, not automatically an independent factual source.
4. Log the integration and list only the wiki files changed.

## Lint and repair

Run the read-only checker first:

```bash
python3 <skill-directory>/scripts/wiki_lint.py "<vault-path>"
```

Use `--json` for machine-readable output. The checker reports broken wikilinks, orphan wiki pages, missing index entries, missing `## Sources` sections, and missing required frontmatter fields. It never edits files.

Then review issues that need judgment: contradictions, stale claims, weak sources, missing concepts, tag drift, oversized pages, and log rotation. Group findings as broken links, orphaned content, stale/contradictory content, then style issues. Apply fixes only when requested or clearly authorized, respect the 10-page approval threshold, update the index/log after repairs, and rerun the checker.

## Prepare routines on explicit request

Create routines only after an explicit request. Run each prompt manually once before scheduling it through Hermes, and never claim a routine exists until Hermes confirms it.

**Daily ingest prompt:**

> Use the hermes-obsidian-second-brain skill on `<vault-path>`. Ingest only new items in `raw/inbox`, skip the takeaway discussion, list every changed file, and stop for approval if more than 10 existing pages would change unless I have pre-authorized that scope.

**Weekly health-check prompt:**

> Use the hermes-obsidian-second-brain skill on `<vault-path>`. Run the read-only lint, then fix approved broken links, orphan pages, missing index entries, and off-taxonomy tags. Report every fix and any contradictions or stale claims that still need review.

Check routine status with `hermes cron status`. Use **Run now** in Routines when available, and restart the gateway after changing shared vault paths so scheduled jobs inherit them.

Start with a manual run before scheduling. Use a less expensive model for routine runs when quality is acceptable, and inspect actual token/provider usage rather than treating estimates as a guaranteed bill. Keep cited-answer verification and human review in the loop.

## Quick fixes

- **No graph connections:** enable wikilinks and put `## Sources` with body wikilinks on generated pages.
- **Graph dominated by raw material:** filter with `-path:raw`.
- **Empty YouTube note:** follow the fallback chain and label unavailable transcripts honestly.
- **Duplicate pages after ingest:** orient first and search before creating; merge only with authorization.
- **Long web article truncated:** raise Hermes's extraction limit when the installed release supports it; see the platform reference.
- **Agent cannot find the vault:** verify the exact absolute path in both the agent and Obsidian, then restart the relevant gateway/session.

## Source basis

Synthesize guidance from the [HermesWatcher video](https://youtu.be/wDsyATosjhk), its companion skill, [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), and the official Hermes `llm-wiki` workflow. Treat product commands and costs as environment-dependent; verify current behavior rather than hard-coding video-era prices.
