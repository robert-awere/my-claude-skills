"""Portable packaging, host paths and failure cases. No AI account required."""
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/magnum-opus"
SCRIPT = ROOT / "scripts/magnum_release.py"


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


release = load(SCRIPT)
cap = load(SKILL / "scripts/capabilities.py")


class Universal(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.data = release.payload()

    def cli(self, script, *args, ok=True, env=None):
        p = subprocess.run([sys.executable, str(script), *args], cwd=self.root,
                           capture_output=True, text=True, timeout=10, env=env)
        self.assertEqual(p.returncode == 0, ok, p.stderr or p.stdout)
        return p.stdout

    def test_published_archive(self):
        with zipfile.ZipFile(ROOT / "releases" / release.ARCHIVE) as z:
            self.assertIsNone(z.testzip())
            self.assertCountEqual(z.namelist(), ["magnum-opus/" + n for n in self.data])
            for name, body in self.data.items():
                self.assertEqual(z.read("magnum-opus/" + name), body)

    def test_repeatable(self):
        self.assertEqual(release.package(self.data), release.package(dict(reversed(list(self.data.items())))))

    def test_links_and_hosts(self):
        body = self.data["SKILL.md"].decode()
        hosts = self.data["references/hosts.md"].decode()
        for link in re.findall(r'\]\(([^)]+)\)', body):
            if not link.startswith("https://"):
                self.assertIn(link, self.data)
        for host in ("Claude Code", "Claude chat", "Kimi Code CLI", "Kimi Agent", "Hermes", "ChatGPT"):
            self.assertIn(host, hosts)
        for _, _, command in release.HOSTS.values():
            self.assertIn(command, body)
            self.assertIn(command, hosts)

    def test_default_paths(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(Path, "home", return_value=self.root):
            for host, folder in (("claude", ".claude"), ("kimi", ".kimi-code"), ("hermes", ".hermes")):
                self.assertEqual(release.destination(host), self.root / folder / "skills/magnum-opus")

    def test_fresh_install_and_verify(self):
        for host, (env, _, command) in release.HOSTS.items():
            settings = dict(os.environ, **{env: str(self.root / host)})
            self.assertIn(command, self.cli(SCRIPT, "--install", host, env=settings))
            self.cli(SCRIPT, "--check", host, env=settings)
            release.check(self.root / host / "skills/magnum-opus", self.data)

    def test_local_edit_survives(self):
        args = ["kimi", "--skills-dir", str(self.root / "a b")]
        self.cli(SCRIPT, "--install", *args)
        path = self.root / "a b/magnum-opus/SKILL.md"
        path.write_text("custom")
        self.cli(SCRIPT, "--check", *args, ok=False)
        self.cli(SCRIPT, "--install", *args, ok=False)
        self.assertEqual(path.read_text(), "custom")

    def test_failed_install_cleanup(self):
        dest = self.root / "attempt"
        with patch.object(release, "check", side_effect=ValueError("incomplete")):
            with self.assertRaises(ValueError):
                release.install(dest, self.data)
        self.assertFalse(dest.exists())

    def test_missing_ref(self):
        release.install(self.root / "copy", self.data)
        (self.root / "copy/references/styles.tsv").unlink()
        with self.assertRaises(ValueError):
            release.check(self.root / "copy", self.data)
        self.assertEqual(cap.inspect("film", self.root / "copy")["references"]["styles.tsv"], "unavailable")

    def test_registry_drift(self):
        for path in ("skills/magnum-opus", "skills/asset-first", "docs"):
            (self.root / path).mkdir(parents=True, exist_ok=True)
        for name, body in self.data.items():
            p = self.root / "skills/magnum-opus" / name
            p.parent.mkdir(exist_ok=True)
            p.write_bytes(body)
        (self.root / "skills/asset-first/ASSETS.md").write_text("newer")
        with self.assertRaisesRegex(ValueError, "ASSETS.md"):
            release.payload(self.root)

    def test_no_tool_execution(self):
        fake = self.root / "ffmpeg"
        fake.write_text("#!/bin/sh\necho ran > evidence\n")
        fake.chmod(0o755)
        result = json.loads(self.cli(SKILL / "scripts/capabilities.py", "--medium", "film",
                                     env=dict(os.environ, PATH=str(self.root))))
        self.assertFalse((self.root / "evidence").exists())
        self.assertEqual(result["commands"]["ffmpeg"], "listed")
        self.assertEqual(result["commands"]["ffprobe"], "not_on_path")
        self.assertEqual(result["permissions"], "unknown")
        self.assertEqual(result["output"], "unverified")

    def test_plain_text_and_web(self):
        self.assertEqual(cap.inspect("text")["commands"], {})
        self.assertIn("chromium", cap.inspect("web")["commands"])
        self.assertEqual(set(cap.inspect("web")["references"].values()), {"readable"})
        self.cli(SKILL / "scripts/capabilities.py", "--medium", "bogus", ok=False)

    def test_archive_lookup(self):
        with zipfile.ZipFile(io.BytesIO(release.package(self.data))) as archive:
            archive.extractall(self.root)
        script = self.root / "magnum-opus/scripts/styles.py"
        self.assertEqual(json.loads(self.cli(script, "--name", "Printed Long Take"))["candidates"][0]["slug"],
                         "printed-long-take")
        result = self.cli(script, "--name", "Manga Panels", "--no-image-generation", ok=False)
        self.assertEqual(json.loads(result)["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
