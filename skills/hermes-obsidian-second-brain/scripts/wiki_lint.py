#!/usr/bin/env python3
"""Read-only structural lint for an Obsidian LLM wiki."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

GENERATED_DIRS = {"entities", "concepts", "comparisons", "queries"}
EXCLUDED_DIRS = {".git", ".obsidian", "_archive"}
REQUIRED_FIELDS = ("title", "created", "updated", "type", "tags", "sources")
WIKILINK_RE = re.compile(r"(?<!!)\[\[([^\[\]\n]+)\]\]")
SOURCES_RE = re.compile(r"^##\s+Sources\s*$", re.IGNORECASE | re.MULTILINE)
FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):", re.MULTILINE)


def markdown_files(root: Path):
    for path in sorted(root.rglob("*.md")):
        try:
            relative = path.relative_to(root)
        except ValueError:
            continue
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if path.is_file():
            yield path, relative


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def link_target(raw: str) -> str:
    target = raw.split("|", 1)[0].split("#", 1)[0].strip()
    target = target.replace("\\", "/").strip("/")
    if target.lower().endswith(".md"):
        target = target[:-3]
    return target.casefold()


def page_keys(relative: Path) -> set[str]:
    without_suffix = relative.with_suffix("")
    return {
        relative.as_posix().casefold(),
        without_suffix.as_posix().casefold(),
        relative.name.casefold(),
        without_suffix.name.casefold(),
    }


def build_lookup(files) -> dict[str, list[Path]]:
    lookup = defaultdict(list)
    for path, relative in files:
        for key in page_keys(relative):
            lookup[key].append(path)
    return lookup


def extract_links(text: str) -> list[str]:
    return [link_target(match) for match in WIKILINK_RE.findall(text) if link_target(match)]


def resolve(target: str, lookup: dict[str, list[Path]]) -> list[Path]:
    return lookup.get(target, [])


def missing_frontmatter_fields(text: str) -> list[str]:
    if not text.startswith("---\n"):
        return list(REQUIRED_FIELDS)
    end = text.find("\n---", 4)
    if end == -1:
        return list(REQUIRED_FIELDS)
    keys = set(FRONTMATTER_KEY_RE.findall(text[4:end]))
    return [field for field in REQUIRED_FIELDS if field not in keys]


def lint(root: Path) -> dict:
    files = list(markdown_files(root))
    generated = [(path, rel) for path, rel in files if rel.parts[0] in GENERATED_DIRS]
    generated_paths = {path for path, _ in generated}
    lookup = build_lookup(files)
    text_by_path = {path: read_text(path) for path, _ in files}

    issues = defaultdict(list)
    inbound = defaultdict(set)

    def add(kind: str, path: Path, detail: str):
        relative = path.relative_to(root).as_posix() if path != root else "."
        issues[kind].append({"file": relative, "detail": detail})

    if not (root / "SCHEMA.md").is_file():
        add("missing_core_file", root, "SCHEMA.md is missing")
    if not (root / "index.md").is_file():
        add("missing_core_file", root, "index.md is missing")
    if not (root / "log.md").is_file():
        add("missing_core_file", root, "log.md is missing")

    for path, relative in generated:
        text = text_by_path[path]
        for target in extract_links(text):
            matches = resolve(target, lookup)
            if not matches:
                add("broken_wikilink", path, f"[[{target}]] does not resolve")
                continue
            for match in matches:
                if match in generated_paths and match != path:
                    inbound[match].add(path)
        if not SOURCES_RE.search(text):
            add("missing_sources_section", path, "Missing body-level ## Sources section")
        missing = missing_frontmatter_fields(text)
        if missing:
            add("missing_frontmatter", path, "Missing: " + ", ".join(missing))

    for path, _ in generated:
        if not inbound[path]:
            add("orphan_page", path, "No inbound wikilinks from other generated wiki pages")

    index_path = root / "index.md"
    indexed_paths = set()
    if index_path.is_file():
        for target in extract_links(read_text(index_path)):
            indexed_paths.update(resolve(target, lookup))
    for path, _ in generated:
        if path not in indexed_paths:
            add("missing_index_entry", path, "Page is not wikilinked from index.md")

    ordered_kinds = (
        "missing_core_file",
        "broken_wikilink",
        "orphan_page",
        "missing_index_entry",
        "missing_sources_section",
        "missing_frontmatter",
    )
    ordered_issues = {kind: issues[kind] for kind in ordered_kinds if issues[kind]}
    return {
        "vault": str(root),
        "generated_pages": len(generated),
        "issue_count": sum(len(items) for items in ordered_issues.values()),
        "issues": ordered_issues,
    }


def print_text(report: dict, max_issues: int):
    print(f"Wiki lint: {report['vault']}")
    print(f"Generated pages: {report['generated_pages']}")
    print(f"Issues: {report['issue_count']}")
    if not report["issues"]:
        print("No structural issues found.")
        return
    for kind, items in report["issues"].items():
        print(f"\n{kind.replace('_', ' ').title()} ({len(items)})")
        for item in items[:max_issues]:
            print(f"- {item['file']}: {item['detail']}")
        if len(items) > max_issues:
            print(f"- ... {len(items) - max_issues} more")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path, help="Path to the Obsidian wiki vault")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of text")
    parser.add_argument("--max-issues", type=int, default=100, help="Maximum text rows per category")
    args = parser.parse_args()
    root = args.vault.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Vault is not a directory: {root}")
    if args.max_issues < 1:
        parser.error("--max-issues must be at least 1")
    report = lint(root)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_text(report, args.max_issues)
    return 0


if __name__ == "__main__":
    sys.exit(main())
