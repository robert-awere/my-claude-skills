"""Offline inventory for a single task. Never invokes a discovered program."""
import argparse
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
TOOLS = {"film": ("ffmpeg", "ffprobe", "node"),
         "web": ("node", "chromium", "firefox"), "text": ()}
FILES = ("hosts.md", "creative-skills.md", "ASSETS.md", "styles.tsv", "credits.md")


def inspect(medium, root=ROOT):
    resources = {}
    for name in FILES:
        path = root / "references" / name
        try:
            if path.resolve().parent != root / "references" or path.is_symlink() or not path.is_file():
                raise OSError
            content = path.read_text(encoding="utf-8").strip()
            resources[name] = "readable" if content else "empty"
        except (OSError, UnicodeError, RuntimeError):
            resources[name] = "unavailable"
    commands = {key: "listed" if shutil.which(key) else "not_on_path" for key in TOOLS[medium]}
    return {"medium": medium, "references": resources, "commands": commands,
            "host_tools": "unknown", "permissions": "unknown", "output": "unverified"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--medium", choices=sorted(TOOLS), required=True)
    print(json.dumps(inspect(parser.parse_args().medium), indent=2))
