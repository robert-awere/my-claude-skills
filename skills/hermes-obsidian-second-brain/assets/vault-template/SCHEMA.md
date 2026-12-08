# Wiki Schema

## Domain
[Replace with the specific subject this wiki covers.]

## Ownership and safety
- `raw/` contains captured source material. Never modify an existing raw source after capture; add a correction note or new source instead.
- `my-notes/` is read-only. Never create, edit, move, rename, or delete its contents.
- The agent may create and update generated pages in `entities/`, `concepts/`, `comparisons/`, and `queries/`.
- Ask before changing 10 or more existing wiki pages unless the current request explicitly authorizes that scope.
- Never create schedules, install tools, or push to remotes without explicit authorization.

## Conventions
- Use lowercase-hyphenated Markdown filenames without spaces.
- Begin generated pages with the required YAML frontmatter: `title`, `created`, `updated`, `type`, `tags`, and `sources`.
- Use `[[wikilinks]]` for meaningful relationships and backlinks.
- Bump `updated` after every substantive edit.
- Add every generated page to `index.md` under the correct section.
- Append every action and changed file to `log.md`.
- End every generated page with a body-level `## Sources` section containing wikilinks to every source actually used.
- Mark incomplete source captures and uncertain claims honestly.

## Tag taxonomy
Replace these examples with 10–20 domain-appropriate tags before heavy ingestion:
- `concept`
- `entity`
- `comparison`
- `research`
- `open-question`
- `contradiction`

Add a new tag here before using it on a page.

## Page thresholds
- Create a page when a subject is central to one source or meaningfully appears in at least two sources.
- Update an existing canonical page instead of creating a duplicate.
- Do not create pages for passing mentions or out-of-domain material.
- Consider splitting pages over roughly 200 lines when distinct subtopics emerge.
- Archive fully superseded pages only with authorization; remove them from the index, repair inbound links, and log the move.

## Update policy
1. Search the index and wiki before creating or updating pages.
2. Integrate new evidence into existing synthesis rather than appending disconnected summaries.
3. For conflicts, compare definitions, dates, units, and source quality.
4. Preserve unresolved competing claims with dates and citations; add `contradictions` metadata and flag them for review.
5. Update the index and log in the same operation as the page edits.

## Existing notes
Read and cite relevant notes in `my-notes/`, link generated wiki pages to them, and never copy them into `raw/` or change them.
