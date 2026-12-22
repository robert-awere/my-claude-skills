#!/usr/bin/env python3
"""Build the README's managed sections and render the live skill list as a PNG."""
import argparse
import html
import json
import re
import textwrap
from pathlib import Path
from string import Template

import gi
import yaml

gi.require_version("GdkPixbuf", "2.0")
from gi.repository import GdkPixbuf

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path(__file__).resolve().parent
LIMIT = 12


def section(doc, name):
    start, end = (f"<!-- {name}:{edge} -->" for edge in ("start", "end"))
    if doc.count(start) != 1 or doc.count(end) != 1 or doc.index(start) >= doc.index(end):
        raise ValueError(f"Missing, reversed or duplicate README markers for {name}")
    return doc.index(start) + len(start), doc.index(end)


def cell(value, width):
    plain = textwrap.shorten(" ".join(str(value).split()), width, placeholder="…")
    # Keep metadata inside its own table cell. Never evaluate skill instructions.
    return re.sub(r"([\\|*_\x60\[\]~])", r"\\\1", html.escape(plain, quote=False))


def details(path, defaults):
    source = path.read_text(encoding="utf-8-sig")
    parts = re.split(r"^---[ \t]*$", source, maxsplit=2, flags=re.M)
    data = {}
    if len(parts) == 3 and not parts[0].strip():
        try:
            data = yaml.load(parts[1], Loader=yaml.BaseLoader) or {}
        except yaml.YAMLError:
            print(f"Invalid front matter in {path}, using folder label")
    if not isinstance(data, dict):
        data = {}
    meta = data.get("metadata")
    meta = meta if isinstance(meta, dict) else {}
    category = meta.get("category") or defaults.get("category") or "General"
    summary = (meta.get("summary") or defaults.get("summary") or data.get("description")
               or path.parent.name.replace("-", " ").capitalize())
    return cell(category, 60), cell(summary, 180)


def inventory(root, previous):
    defaults = json.loads((ASSETS / "catalogue.json").read_text(encoding="utf-8"))
    found = {}
    base = root / "skills"
    if not base.is_dir() or base.is_symlink():
        raise ValueError("Missing or linked skills directory")
    for path in sorted(base.glob("*/SKILL.md")):
        name = path.parent.name
        if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
            raise ValueError(f"Expected a regular file for {name}")
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,63}", name):
            raise ValueError(f"Invalid skill directory {name!r}")
        found[name] = details(path, defaults.get(name, {}))
    # Keep the published order. A shallow checkout has no reliable file dates.
    listed = re.findall(r"^\| \[([A-Za-z0-9._-]+)\]\(skills/", previous, re.M)
    order = list(reversed(listed)) or list(defaults)
    return {name: found[name] for name in dict.fromkeys([*order, *found]) if name in found}


def readme(doc, skills):
    names = list(skills)
    alt = f"RobClawX — My Claude Skills. {len(names)} skills."
    if names:
        alt += f" Latest addition — {names[-1]}."
    banner = ('<p align="center">\n  <img src="assets/banner.png" '
              f'alt="{alt}" width="100%">\n</p>')
    rows = ["| Skill | Category | What it does |", "| --- | --- | --- |"]
    for name in reversed(names):
        category, summary = skills[name]
        rows.append(f"| [{name}](skills/{name}/) | {category} | {summary} |")
    tree = ["~~~text", "my-claude-skills/", "├── .github/workflows/skill-catalogue.yml",
            "├── assets/banner.png", "├── docs/", "├── skills/"]
    for i, name in enumerate(sorted(names), 1):
        tree.append("│   " + ("└" if i == len(names) else "├") + f"── {name}/")
    tree += ["├── releases/", "├── scripts/", "├── tests/", "├── LICENSE", "└── README.md", "~~~"]
    regions = {"banner": banner, "catalogue": "\n".join(rows), "layout": "\n".join(tree)}
    spans = sorted(((*section(doc, key), value) for key, value in regions.items()), reverse=True)
    boundary = len(doc)
    for start, end, value in spans:
        if end > boundary:
            raise ValueError("Overlapping README markers")
        doc = doc[:start] + "\n\n" + value + "\n\n" + doc[end:]
        boundary = start
    return doc


def diagram(names):
    count = len(names)
    visible = names[-LIMIT:]
    title = "SKILL LIBRARY" if count <= LIMIT else f"LATEST {LIMIT}"
    pitch = min(66, 474 / max(1, len(visible)))
    size = min(38, int(pitch * .78))
    rows = []
    labels = json.loads((ASSETS / "catalogue.json").read_text(encoding="utf-8"))
    for i, name in enumerate(visible):
        number = count - len(visible) + i + 1
        color = "#ff9d39" if number == count else "#f5f8fc"
        weight = "bold" if number == count else "normal"
        # Fit even a 64-character name by flowing it across two lines.
        edition = labels.get(name, {}).get("edition", "")
        label = f"{name}  {edition}" if edition and len(name) + len(edition) <= 41 else name
        lines = [label] if len(label) <= 43 else textwrap.wrap(label, 34, break_on_hyphens=False)
        font = min(size, int(1330 / max(map(len, lines))), int(pitch * .45) if len(lines) > 1 else size)
        y = 371 + (i - (len(visible) - 1) / 2) * pitch
        if i:
            rows.append(f'<path d="M1092 {y-pitch/2:.2f}h972" stroke="#486581" stroke-width="2"/>')
        rows.append(f'<text x="1106" y="{y+size*.35:.2f}" fill="#55efdb" font-size="{size}" '
                    f'font-weight="bold">{number:02}</text>')
        for j, line in enumerate(lines):
            baseline = y + (j - (len(lines)-1)/2) * font * 1.05 + font*.35
            rows.append(f'<text x="1215" y="{baseline:.2f}" font-size="{font}" '
                        f'font-weight="{weight}" fill="{color}">{html.escape(line)}</text>')
    template = Template((ASSETS / "banner.svg").read_text(encoding="utf-8"))
    return template.substitute(title=title, count=f"{count:02}", rows="\n".join(rows))


def render(svg):
    loader = GdkPixbuf.PixbufLoader.new_with_type("svg")
    loader.write(svg.encode("utf-8"))
    loader.close()
    pixbuf = loader.get_pixbuf()
    if (pixbuf.get_width(), pixbuf.get_height()) != (2172, 724):
        raise ValueError("Unexpected banner dimensions")
    return bytes(pixbuf.save_to_bufferv("png", ["compression"], ["9"])[1])


def sync(root, check=False):
    md, png = root / "README.md", root / "assets/banner.png"
    if any(p.is_symlink() for p in (md, png, png.parent)):
        raise ValueError("Refusing to overwrite linked output")
    doc = md.read_bytes().decode("utf-8")
    a, b = section(doc, "catalogue")
    skills = inventory(root, doc[a:b])
    outputs = {md: readme(doc, skills).encode("utf-8"), png: render(diagram(list(skills)))}
    changed = [p for p, data in outputs.items() if not p.exists() or p.read_bytes() != data]
    if not check:
        for path in changed:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(outputs[path])
    print(f"{len(skills)} skills, {len(changed)} changed files")
    return changed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Exit 1 on drift without writing")
    args = parser.parse_args()
    changes = sync(ROOT, args.check)
    raise SystemExit(1 if changes and args.check else 0)
