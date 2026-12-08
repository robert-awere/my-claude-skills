# Vault conventions

## Contents

- Three layers
- Naming and links
- Generated-page frontmatter
- Page patterns
- Page thresholds
- Contradiction policy
- Index format
- Log format
- Source capture metadata

Use these defaults unless an existing `SCHEMA.md` says otherwise. Preserve an established vault's conventions rather than replacing them.

## Three layers

1. **Raw sources (`raw/`)**: captured articles, papers, transcripts, images, and inbox notes. Treat them as immutable evidence after capture. Corrections belong in generated wiki pages, not by rewriting history.
2. **Generated wiki (`entities/`, `concepts/`, `comparisons/`, `queries/`)**: agent-owned synthesis, links, contradictions, and comparisons.
3. **Schema (`SCHEMA.md`)**: the durable operating agreement for domain, page types, naming, tags, approval limits, and update policy.

`my-notes/` is a separate read-only layer containing the user's own notes. It is neither raw source material nor agent-owned wiki content.

## Naming and links

- Use lowercase-hyphenated Markdown filenames without spaces.
- Prefer one canonical page per entity or concept.
- Use `[[wikilinks]]`; link to the canonical page, not aliases that hide duplication.
- Use `![[image.png]]` for local assets stored in `raw/assets/`.
- End every generated page with `## Sources` and wikilinks to relevant files in `raw/`; add read-only personal notes only when actually used.
- Keep pages scannable. Consider splitting a page around 200 lines when it contains distinct subtopics, and leave cross-links in both directions.

## Generated-page frontmatter

```yaml
---
title: Page title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | query | summary
tags: [declared-in-schema]
sources: [raw/category/source-name.md]
---
```

Add `contradictions: [other-page]` when a material unresolved conflict exists. Bump `updated` on every substantive edit. Do not claim a source in frontmatter or `## Sources` that was not used.

## Page patterns

### Entity

```markdown
# Entity name

Brief overview and why it matters to the domain.

## Key facts
- Dated, sourced facts.

## Relationships
- [[related-entity]] — relationship.
- [[related-concept]] — relationship.

## Open questions
- Only genuine unresolved questions.

## Sources
- [[raw/articles/example-source]]
```

### Concept

```markdown
# Concept name

Definition in plain language.

## Current understanding
Synthesize what the sources collectively support.

## Debates and contradictions
State positions with dates and source links; omit if none.

## Related concepts
- [[related-concept]]

## Sources
- [[raw/articles/example-source]]
```

### Comparison or filed query

Include the question, scope, comparison dimensions or synthesis, limitations, and a conclusion calibrated to the evidence. Link every important input page and end with `## Sources`.

## Page thresholds

- Create a page when the subject is central to one source or meaningfully appears in at least two sources.
- Update an existing page when the subject is already covered.
- Do not create pages for passing mentions, minor details, or out-of-domain material.
- Archive only when content is fully superseded or explicitly out of scope. Move it under `_archive/`, remove it from the index, repair inbound links, and log the action. Ask before archival if the user has not authorized it.

## Contradiction policy

1. Verify that the pages actually disagree and are using the same definitions, units, timeframe, and population.
2. Compare publication dates and source quality; newer does not automatically mean better.
3. If one claim is clearly superseded, replace it while preserving a short dated note when history matters.
4. If uncertainty remains, retain both positions with dates and citations, add contradiction metadata, and flag the issue for review.
5. Never average incompatible claims or silently choose a convenient answer.

## Index format

Keep `index.md` content-oriented and current:

```markdown
# Wiki Index

> Last updated: YYYY-MM-DD | Total pages: N

## Entities
- [[entity-page]] — One-line summary.

## Concepts
- [[concept-page]] — One-line summary.

## Comparisons

## Queries
```

Sort entries alphabetically within sections. Split sections into useful subdomains or alphabetical groups when they exceed roughly 50 entries. For an index over roughly 200 entries, add a topic map rather than abandoning the index.

## Log format

Keep `log.md` chronological and append-only:

```markdown
## [YYYY-MM-DD] ingest | Source title
- Created: [[new-page]]
- Updated: [[existing-page]]
- Raw: [[raw/articles/source-title]]
- Notes: Contradiction left for review.
```

Use consistent action names: `create`, `ingest`, `update`, `query`, `lint`, `archive`, `delete`. Record every changed file. Rotate a log with more than 500 entries to `log-YYYY.md` and start a new log with a link to the archive.

## Source capture metadata

Use this frontmatter for raw notes when the fields are available:

```yaml
---
title: Source title
author: Author or channel
published: YYYY-MM-DD
retrieved: YYYY-MM-DD
source_url: https://example.com/
capture_status: complete | partial | metadata-only
sha256: hash-of-captured-body
---
```

Do not invent unavailable values. For a partial capture, explain exactly what is missing below the frontmatter.
