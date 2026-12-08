import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATHS = (
    ROOT / "skills/claude-obsidian-second-brain/scripts/wiki_lint.py",
    ROOT / "skills/hermes-obsidian-second-brain/scripts/wiki_lint.py",
)


def load_module(path):
    spec = importlib.util.spec_from_file_location(path.parent.parent.name + "_lint", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class WikiLintTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        for folder in ("entities", "concepts", "raw/articles"):
            (self.root / folder).mkdir(parents=True)
        (self.root / "SCHEMA.md").write_text("# Schema\n")
        (self.root / "log.md").write_text("# Log\n")
        (self.root / "raw/articles/source.md").write_text("# Source\n")

    def tearDown(self):
        self.tempdir.cleanup()

    def write_page(self, relative, title, page_type, link):
        text = f"""---
title: {title}
created: 2026-12-08
updated: 2026-12-08
type: {page_type}
tags: [{page_type}]
sources: [raw/articles/source.md]
---
# {title}
See [[{link}]].
## Sources
- [[raw/articles/source]]
"""
        (self.root / relative).write_text(text)

    def test_clean_vault_has_no_issues(self):
        self.write_page("entities/alpha.md", "Alpha", "entity", "beta")
        self.write_page("concepts/beta.md", "Beta", "concept", "alpha")
        (self.root / "index.md").write_text("# Index\n- [[alpha]]\n- [[beta]]\n")
        for path in SCRIPT_PATHS:
            with self.subTest(script=path):
                report = load_module(path).lint(self.root)
                self.assertEqual(report["issue_count"], 0, report)

    def test_detects_structural_issues(self):
        (self.root / "index.md").write_text("# Index\n")
        (self.root / "entities/lonely.md").write_text("# Lonely\nSee [[missing-page]].\n")
        for path in SCRIPT_PATHS:
            with self.subTest(script=path):
                report = load_module(path).lint(self.root)
                expected = {
                    "broken_wikilink",
                    "orphan_page",
                    "missing_index_entry",
                    "missing_sources_section",
                    "missing_frontmatter",
                }
                self.assertEqual(set(report["issues"]), expected, report)
                self.assertEqual(report["issue_count"], 5, report)


if __name__ == "__main__":
    unittest.main()
