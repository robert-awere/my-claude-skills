# Publishing Awere Notes

## Schedule the approved version

1. Check the latest instruction, relevant scheduled tasks and live Notes. Match the piece by its subject, title, source and wording. Several pieces may discuss the same project. Keep unrelated work intact. If the same piece is already scheduled, update that exact task when asked. Verify that only 1 active copy remains. Never duplicate a task after an ambiguous response. For a cancellation, identify the requested task precisely.
2. Use the scheduling tool for a single run at the agreed Brussels date and time. Respect an explicitly chosen time zone. If a date has passed, seek a new slot. Make a publication task, not a notification, unless Robert asked for a reminder.
3. Put the full approved copy, title, format, paragraph breaks, links, agreed translations or translation instructions, image permissions and any specific constraints in the task. Include the release steps below in the task itself so it can run independently. Keep private source material and editorial commentary out of the public copy. Never rely on a temporary path, “the draft above” or a future entry number.
4. Verify the saved task is active, confirm its next local run and report the time. If scheduling is unavailable, keep the review copy in chat and state exactly what is missing. Do not publish early.

## Release steps for scheduled or immediate publication

Publish only the authorised version to Notes on https://www.robertawere.com/ using the private robert-awere/The-Tyne-Room project. Read the latest main branch, relevant project instructions, neighbouring pieces and current tests. Check whether this piece has already shipped. Preserve other work. Recheck current structure before relying on these paths.

- Use the next available displayed number at release and a stable, unique English slug. Follow existing English, French and Dutch markup, including titles and links. Review all translations. Use only permitted, available illustrations with appropriate alternative text. Never include private labels, reminders or source notes.
- Marginalia uses a section in dist/notes/marginalia/index.html, linked by fragment from #lofi-marginalia in dist/index.html. Update both description counts. Check tests/marginalia.test.js. The public route is /notes/marginalia/#slug.
- Essays and Field Notes use dist/notes/<slug>/index.html. Update the appropriate #lofi-notes essay list or #lofi-field-notes list in dist/index.html. Preserve the next-entry cycle and return route, illustrations, metadata and reading controls. Check tests/essays.test.js or tests/field-notes.test.js.
- Check links, anchors, numbering, language persistence, narrow screens, long translated headings and return navigation. Update regression tests for the entry without weakening coverage. Run the project build and test suite, then inspect the relevant views on mobile and desktop in all 3 languages. Fix problems and retest. Check the final diff for unrelated changes.
- Publish only the intended changes against the checked main revision, without force. If another release landed, reapply to the new revision and retest. Verify production, the public deep link, the room and reading-view indexes, all languages and links. Report the live URL and any unverified details to Robert. If blocked, state the last confirmed step and do not claim success.
