# Awere Notes v1.0.0

[Download the complete ZIP](https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/releases/awere-notes-1.0.0.zip) · [Read the instructions](../skills/awere-notes/SKILL.md) · [Review the publishing steps](../skills/awere-notes/references/publishing.md)

Awere Notes helps Robert Awere turn a small observation into something worth sharing in [The Tyne Room](https://www.robertawere.com/#notes). The starting point can be a sentence, a voice memo, an image, a link or a mix of sources.

> Every object in the room should tell visitors something about Robert Awere.

## Try it

Unzip the download. For Claude Code, put the entire `awere-notes` folder inside `~/.claude/skills/` or your project's `.claude/skills/`. If you already have a copy, compare versions before replacing it. The resulting path should end in `awere-notes/SKILL.md`. Keep the publishing guide, icon and agent settings beside it in their original folders.

In a new session, try this fictional example.

```text
/awere-notes
I spent an afternoon choosing the sound of a switch.
The first thing I did the following morning was turn it off.
Draft only.
```

Expect a short English draft for review. The joke is already there. A good edit knows where to stop.

| Choose | When you have | Typical length |
| --- | --- | --- |
| Marginalia | A reaction, credit or small detail that stayed with you | 25–90 words |
| Field Note | Something you tried, the outcome and a lesson | 90–220 words |
| Essay | A story that changed your mind or raised a bigger question | 180–450 words |

Name the format if you already know it. Otherwise let the skill choose. Ask for edits as you would in conversation.

## From draft to publication

1. Review the English copy, links and suggested Brussels time. No slot has been booked yet.
2. Ask for changes, approve a specific time for publication or request a reminder to review it later. A reminder leaves the site untouched.
3. For an approved release, the assistant prepares English, French and Dutch editions, checks the site on mobile and desktop, and verifies the live link. Check the returned status to see which steps actually ran.

A host needs suitable tools to read images, audio and links. If a recording is inaccessible, supply a transcript or a short description. Scheduling requires a scheduler. Publishing requires authorised access to the target site. The download includes no account access, recordings, journal entries or conversation history.

**Using this for your own publication?** Replace Robert’s voice guidelines, destinations, languages, time zone and release instructions with yours before authorising any publishing. You can also keep the workflow draft-only.

## Check the download

The ZIP expands into 1 folder with 4 files. A text preview of the instructions alone is incomplete. From the repository root, run `/usr/bin/python3 -I tests/test_catalogue.py` with the [catalogue dependencies](catalogue.md#checks-and-recovery) installed. The release check compares each archived file with its source and checks the download links.
