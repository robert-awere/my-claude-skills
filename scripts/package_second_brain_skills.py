#!/usr/bin/env python3
"""Validate and package both platform-specific skill directories."""

from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    ROOT / "skills/claude-obsidian-second-brain",
    ROOT / "skills/hermes-obsidian-second-brain",
)
REQUIRED = (
    "SKILL.md",
    "references/platform-setup.md",
    "references/vault-conventions.md",
    "scripts/wiki_lint.py",
    "assets/vault-template/SCHEMA.md",
    "assets/vault-template/index.md",
    "assets/vault-template/log.md",
)


def validate(skill: Path) -> None:
    for relative in REQUIRED:
        if not (skill / relative).is_file():
            raise ValueError(f"{skill.name}: missing {relative}")
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"{skill.name}: invalid YAML frontmatter boundaries")
    name = re.search(r"^name:\s*(\S+)\s*$", match.group(1), re.MULTILINE)
    description = re.search(r"^description:\s*(.+)$", match.group(1), re.MULTILINE)
    if not name or name.group(1) != skill.name:
        raise ValueError(f"{skill.name}: frontmatter name must match directory")
    if not description or len(description.group(1).strip()) < 80:
        raise ValueError(f"{skill.name}: description is missing or too short")
    if "TODO" in text:
        raise ValueError(f"{skill.name}: unfinished TODO found")


def package(skill: Path, output: Path) -> Path:
    validate(skill)
    destination = output / f"{skill.name}.skill"
    with ZipFile(destination, "w", ZIP_DEFLATED) as archive:
        for path in sorted(skill.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
                continue
            archive.write(path, path.relative_to(skill.parent).as_posix())
    with ZipFile(destination) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"{destination.name}: corrupt archive member {bad}")
    return destination


def main() -> None:
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    for skill in SKILLS:
        destination = package(skill, output)
        print(f"Packaged {destination.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
