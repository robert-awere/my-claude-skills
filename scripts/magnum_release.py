"""Build the portable archive or install a fresh copy. Python 3.9+, offline."""
import argparse
import hashlib
import io
import os
from pathlib import Path
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "magnum-opus"
VERSION = "1.2.0"
ARCHIVE = f"{NAME}-{VERSION}.zip"
FILES = ("SKILL.md", "agents/openai.yaml", "assets/icon.svg",
         "references/ASSETS.md", "references/creative-skills.md",
         "references/credits.md", "references/hosts.md", "references/styles.tsv",
         "scripts/capabilities.py", "scripts/styles.py")
HOSTS = {"claude": ("CLAUDE_CONFIG_DIR", ".claude", "/magnum-opus"),
         "kimi": ("KIMI_CODE_HOME", ".kimi-code", "/skill:magnum-opus"),
         "hermes": ("HERMES_HOME", ".hermes", "/magnum-opus")}


def payload(root=ROOT):
    source = root / "skills" / NAME
    data = {}
    for name in FILES:
        path = source / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or linked resource: {name}")
        data[name] = path.read_bytes()
        if not data[name].strip():
            raise ValueError(f"Empty resource: {name}")
    if f"v{VERSION} Universal Edition" not in data["SKILL.md"].decode():
        raise ValueError("Check release version")
    for resource, shared in (("ASSETS.md", "skills/asset-first/ASSETS.md"),
                             ("creative-skills.md", "docs/creative-skills.md")):
        if data["references/" + resource] != (root / shared).read_bytes():
            raise ValueError(f"Refresh {resource} and review before packaging")
    return data


def package(data):
    raw = io.BytesIO()
    with zipfile.ZipFile(raw, "w") as archive:
        for name, body in sorted(data.items()):
            entry = zipfile.ZipInfo(NAME + "/" + name, (2026, 12, 22, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, body, compress_type=zipfile.ZIP_DEFLATED)
    return raw.getvalue()


def destination(host, parent=None):
    if parent is not None:
        return parent.expanduser() / NAME
    env, default, _ = HOSTS[host]
    base = Path(os.getenv(env) or Path.home() / default).expanduser()
    if not base.is_absolute():
        raise ValueError(f"Set an absolute {env} or pass --skills-dir")
    return base / "skills" / NAME


def check(dest, data):
    if dest.is_symlink() or not dest.is_dir():
        raise ValueError("Missing or linked skill directory")
    for name, content in data.items():
        path = dest / name
        if (path.parent.is_symlink() or path.is_symlink() or not path.is_file()
                or path.read_bytes() != content):
            raise ValueError(f"Missing or different: {name}")


def install(dest, data):
    dest.mkdir(parents=True, exist_ok=False)
    try:
        for name, content in data.items():
            path = dest / name
            path.parent.mkdir(exist_ok=True)
            with path.open("xb") as stream:
                stream.write(content)
        check(dest, data)
    except BaseException:
        shutil.rmtree(dest)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true")
    group.add_argument("--install", choices=HOSTS)
    group.add_argument("--check", choices=HOSTS)
    parser.add_argument("--skills-dir", type=Path, help="Override the host's skills directory")
    args = parser.parse_args()
    data = payload()
    if args.build:
        if args.skills_dir:
            parser.error("--skills-dir needs --install or --check")
        output = ROOT / "releases" / ARCHIVE
        output.parent.mkdir(exist_ok=True)
        blob = package(data)
        if output.is_symlink():
            raise ValueError("Linked archive")
        if not output.exists():
            with output.open("xb") as stream:
                stream.write(blob)
        if output.read_bytes() != blob:
            raise ValueError("Archive differs. Review before replacing a versioned release.")
        print(hashlib.sha256(blob).hexdigest(), ARCHIVE)
        return
    host = args.install or args.check
    dest = destination(host, args.skills_dir)
    if args.install:
        install(dest, data)
    check(dest, data)
    print(f"Verified {len(data)} files in {dest}. Try {HOSTS[host][2]} MASTERPIECE PREVIEW")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"Stopped: {exc}")
