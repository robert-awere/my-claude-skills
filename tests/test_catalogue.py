"""Regression checks for the catalogue. Work exclusively in temporary folders."""
import importlib.util
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "update_catalogue.py"
spec = importlib.util.spec_from_file_location("catalogue", SCRIPT)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.md = self.root / "README.md"
        self.png = self.root / "assets/banner.png"
        (self.root / "skills").mkdir()
        blocks = [f"<!-- {k}:start -->\n<!-- {k}:end -->" for k in ("banner", "catalogue", "layout")]
        self.md.write_text("\nPreserve THIS paragraph.\n".join(blocks) + "\n")

    def add(self, name, fields="description: Makes a useful thing."):
        f = self.root / "skills" / name / "SKILL.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"---\nname: {name}\n{fields}\n---\n# Content\n")
        return f

    def test_eleventh_skill_and_repeat(self):
        for i in range(10):
            self.add(f"demo-{i}")
        self.assertEqual(len(app.sync(self.root)), 2)
        before = self.png.read_bytes()
        self.add("a-new-skill")
        self.assertEqual(len(app.sync(self.root, check=True)), 2)
        self.assertEqual(before, self.png.read_bytes())
        self.assertEqual(len(app.sync(self.root)), 2)
        doc = self.md.read_text()
        self.assertIn("11 skills. Latest addition — a-new-skill.", doc)
        self.assertIn("[a-new-skill](skills/a-new-skill/)", doc)
        self.assertIn("── a-new-skill/", doc)
        self.assertEqual(doc.count("Preserve THIS paragraph."), 2)
        self.assertNotEqual(before, self.png.read_bytes())
        self.assertEqual(app.sync(self.root), [])

    def test_rename_and_remove(self):
        p = self.add("before")
        app.sync(self.root)
        renamed = p.parent.rename(p.parent.with_name("after"))
        app.sync(self.root)
        self.assertNotIn("before", self.md.read_text())
        self.assertIn("[after]", self.md.read_text())
        shutil.rmtree(renamed)
        app.sync(self.root)
        self.assertIn("0 skills.", self.md.read_text())
        self.assertNotIn("[after]", self.md.read_text())

    def test_data_only_and_nested_examples(self):
        self.add("valid", "description: >-\n  Safe | <img> [link]\n  second line")
        self.add("valid/example")
        app.sync(self.root)
        doc = self.md.read_text()
        self.assertIn(r"Safe \| &lt;img&gt; \[link\] second line", doc)
        self.assertNotIn("[example]", doc)
        self.add("valid", "metadata:\n  category: Music\n  summary: Reads chords.")
        self.assertEqual(app.sync(self.root), [self.md])
        self.assertIn("| Music | Reads chords.", self.md.read_text())

    def test_missing_marker_leaves_files_alone(self):
        self.add("demo")
        damaged = self.md.read_text().replace("<!-- layout:end -->", "")
        self.md.write_text(damaged)
        with self.assertRaises(ValueError):
            app.sync(self.root)
        self.assertEqual(self.md.read_text(), damaged)
        self.assertFalse(self.png.exists())

    def test_overflow_and_long_name(self):
        names = [f"case-{i:02}" for i in range(18)] + ["z" * 64]
        for name in names:
            self.add(name)
        app.sync(self.root)
        svg = app.diagram(names)
        self.assertIn("LATEST 12  /  19", svg)
        self.assertNotIn("case-00", svg)
        self.assertIn("case-00", self.md.read_text())
        self.assertIn("z" * 34, svg)
        self.assertIn("z" * 30, svg)
        self.assertEqual(self.png.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_linked_source_is_rejected(self):
        (self.root / "skills/fake").mkdir()
        (self.root / "skills/fake/SKILL.md").symlink_to(self.md)
        with self.assertRaises(ValueError):
            app.sync(self.root)


class AwereNotesReleaseTests(unittest.TestCase):
    def test_download_matches_source(self):
        root = SCRIPT.parents[1]
        source = root / "skills/awere-notes"
        if not source.exists():
            self.skipTest("Awere Notes is no longer listed")
        archive = "releases/awere-notes-1.0.0.zip"
        url = "https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/" + archive
        for doc in ("README.md", "docs/awere-notes.md"):
            self.assertIn(f"]({url})", (root / doc).read_text(encoding="utf-8"))
        members = ("SKILL.md", "references/publishing.md", "agents/openai.yaml", "assets/icon.svg")
        with zipfile.ZipFile(root / archive) as package:
            self.assertCountEqual(package.namelist(), ["awere-notes/" + f for f in members])
            for name in members:
                with self.subTest(file=name):
                    data = package.read("awere-notes/" + name)
                    self.assertTrue(data)
                    self.assertEqual(data, (source / name).read_bytes())
            self.assertTrue(package.read("awere-notes/SKILL.md").startswith(
                b"---\nname: awere-notes\n"))


if __name__ == "__main__":
    unittest.main()
