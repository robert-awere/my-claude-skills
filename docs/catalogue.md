# Automatic skill catalogue

Add a folder such as `skills/field-notes/SKILL.md` and push or merge into `main`. The [workflow](../.github/workflows/skill-catalogue.yml) reads the current branch after each push and writes only the README and the banner when they change. It uses GitHub's built-in token. No personal token, image service or model is required.

## What gets published

- The README lists every immediate skill directory with a regular `SKILL.md`. It includes a linked row, a summary, a category, the latest name in the banner's alt text and an entry in the repository layout.
- The 2172 × 724 PNG lists up to 12 skills. After 12 it shows the latest 12 and the total. The newest name is orange. Names longer than 43 characters wrap.
- A rename replaces the old link and counts as a new entry. Removals drop out. Previous order comes from the published catalogue. Multiple additions in the same refresh are appended in folder-name order.
- Only regions between the paired `banner`, `catalogue` and `layout` HTML comments are generated. Keep custom guides outside those regions. If a guide discusses a removed skill, edit its prose separately.

## Optional labels

The folder supplies the link and label. Use a standard skill name of at most 64 characters. The description provides the default summary. For a shorter label or a custom category, add these optional fields to the existing front matter.

```yaml
---
name: field-notes
description: Turn site observations into a one-page field report.
metadata:
  category: Research
  summary: Organises observations and flags gaps in the evidence.
---
```

[Existing editorial labels](../scripts/catalogue.json) preserve the original ten descriptions. The optional fields take precedence. New folders need no entry in that file. Missing labels fall back to General and the description or folder title. Skill instructions are never executed by the generator.

The optional `edition` label in `scripts/catalogue.json` appears beside a skill on the banner when the combined label fits within 43 characters. Update the label when that skill ships a new edition.

## Checks and recovery

Open [GitHub Actions](https://github.com/robert-awere/my-claude-skills/actions/workflows/skill-catalogue.yml) to inspect a run or choose **Run workflow** on `main`. The job checks temporary examples before publishing. It regenerates from the newest main if another push races it and never force-pushes. Actions must be enabled and the job needs permission to write the two files on main.

To reproduce the job on Ubuntu 24.04, run these commands from the repository root.

```sh
sudo apt-get update
sudo apt-get install -y python3-yaml python3-gi gir1.2-gdkpixbuf-2.0 librsvg2-common fonts-dejavu-core
/usr/bin/python3 -I tests/test_catalogue.py
/usr/bin/python3 -I scripts/update_catalogue.py
/usr/bin/python3 -I scripts/update_catalogue.py --check
```

The check exits with status 1 if either file needs updating. It leaves files untouched. Different system font and SVG libraries can produce slightly different PNG bytes. GitHub's Ubuntu runner supplies the published rendering.
