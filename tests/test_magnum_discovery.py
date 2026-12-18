"""Offline regression checks for Magnum Opus discovery. No model or renderer."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "magnum-opus"
SCRIPT = SKILL / "scripts" / "styles.py"
spec = importlib.util.spec_from_file_location("styles", SCRIPT)
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)
ROWS = app.read_rows(app.INDEX)


class Discovery(unittest.TestCase):
    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, str(SCRIPT), *args], text=True,
                           encoding="utf-8", capture_output=True, timeout=10)
        self.assertEqual(p.returncode, code, p.stderr or p.stdout[:300])
        return json.loads(p.stdout)

    def test_shared_copy_and_revisions(self):
        registry = (ROOT / "docs/creative-skills.md").read_bytes()
        self.assertEqual(registry, (SKILL / "references/creative-skills.md").read_bytes())
        credits = (SKILL / "references/credits.md").read_text(encoding="utf-8")
        for path in app.SOURCES.values():
            self.assertIn(path, registry.decode())
            self.assertIn(path, credits)
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for path in ("references/creative-skills.md", "references/styles.tsv",
                     "references/credits.md", "scripts/styles.py"):
            self.assertIn(path, skill)
            self.assertTrue((SKILL / path).is_file())

    def test_counts(self):
        self.assertEqual(len(ROWS), 231)
        self.assertEqual(sum(r["source"] == "lemo-opuscar" for r in ROWS), 99)
        self.assertEqual(len(self.cli("--families")), 23)

    def test_each_identifier_in_source(self):
        for r in ROWS:
            for label in [r["title"], r["slug"], *r["aliases"].split("|")]:
                if not label:
                    continue
                with self.subTest(source=r["source"], label=label):
                    result = app.select(ROWS, name=label, source=r["source"])
                    self.assertEqual(result["status"], "candidates")
                    self.assertEqual(len(result["candidates"]), 1)
                    self.assertTrue(result["candidates"][0]["guide"].endswith(
                        "/styles/" + r["slug"] + "/STYLE.md"))

    def test_historical_alias(self):
        result = self.cli("--name", " PRINTED_long–take ")
        self.assertEqual(result["candidates"][0]["slug"], "printed-long-take")

    def test_title_and_family(self):
        result = self.cli("--family", "Film & Tape")
        self.assertTrue(all(x["category"] == "Film & Tape" for x in result["candidates"]))
        self.assertIn("backrooms", [x["slug"] for x in result["candidates"]])
        self.assertEqual(self.cli("--name", "Liminal Found Footage")["candidates"][0]["slug"],
                         "backrooms")

    def test_collision(self):
        result = self.cli("--name", "Sports Telestrator", code=4)
        self.assertEqual(result["status"], "ambiguous")
        self.assertEqual({x["slug"] for x in result["candidates"]},
                         {"telestrator", "sports-telestrator"})
        result = self.cli("--name", "Sports Telestrator", "--source", "lemo-opuscar")
        self.assertEqual(result["candidates"][0]["slug"], "telestrator")

    def test_unknown_and_mismatched_names(self):
        for label in ("not-a-real-style", "---", "Long Take", "Printed Long Take"):
            result = self.cli("--name=" + label, "--source", "explainer-video", code=1)
            self.assertEqual(result["status"], "not_indexed")
            self.assertEqual(result["candidates"], [])

    def test_missing_value(self):
        p = subprocess.run([sys.executable, str(SCRIPT), "--name", "---"],
                           capture_output=True, timeout=10)
        self.assertEqual(p.returncode, 2)
        self.assertFalse(p.stdout)

    def test_image_tool_constraint(self):
        self.assertEqual({r["slug"] for r in app.select(ROWS, no_images=True)["blocked"]},
                         {"manga-panels", "text-flash-cuts", "comic-history"})
        result = self.cli("--name", "Manga Panels", "--no-image-generation", code=3)
        self.assertEqual(result["candidates"], [])
        self.assertEqual(result["status"], "blocked")

    def test_invalid_snapshots(self):
        header, row, *_ = app.INDEX.read_text(encoding="utf-8").splitlines()
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "index.tsv"
            with self.assertRaises(FileNotFoundError):
                app.read_rows(path)
            for data in ("", header, header + "\n" + row + "\n" + row,
                         header + "\n" + row.replace("caption-news", "../bad"),
                         header + "\n" + row.replace("lemo-opuscar", "unknown"),
                         header + "\n" + row.replace("check", "free")):
                path.write_text(data, encoding="utf-8")
                with self.assertRaises(ValueError):
                    app.read_rows(path)


if __name__ == "__main__":
    unittest.main()
