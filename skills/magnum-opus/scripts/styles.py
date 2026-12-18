"""Read the local style snapshot. No network, execution or installation."""
import argparse
import csv
import json
from pathlib import Path
import re
import sys
import unicodedata

INDEX = Path(__file__).resolve().parents[1] / "references" / "styles.tsv"
SOURCES = {
    "lemo-opuscar": "lemomo-ai/lemo-opuscar/blob/439b98af08b04400f8fd8a8dd19cd773c0c96532",
    "explainer-video": "doorlessai/explainer-video/blob/47369c4ae24036b039a5edf14ee260b03a516355",
}


def key(value):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", value).casefold()))


def read_rows(path):
    rows = []
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        if reader.fieldnames != "source category slug title aliases requires".split():
            raise ValueError("Unexpected columns")
        for r in reader:
            pair = r["source"], r["slug"]
            if (None in r or None in r.values() or r["source"] not in SOURCES
                    or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", r["slug"])
                    or not key(r["title"]) or not key(r["category"])
                    or r["requires"] not in {"check", "image-tool"} or pair in seen):
                raise ValueError(f"Bad or duplicate row {reader.line_num}")
            seen.add(pair)
            rows.append(r)
    if not rows:
        raise ValueError("Empty index")
    return rows


def select(rows, name=None, family=None, source=None, no_images=False):
    candidates = []
    blocked = []
    for r in rows:
        if source and source != r["source"]:
            continue
        if family and key(family) != key(r["category"]):
            continue
        if name is not None:
            labels = [r["title"], r["slug"], *r["aliases"].split("|")]
            if not key(name) or key(name) not in map(key, labels):
                continue
        link = f"https://github.com/{SOURCES[r['source']]}/styles/{r['slug']}/STYLE.md"
        match = {**r, "guide": link}
        if no_images and r["requires"] == "image-tool":
            blocked.append(match)
        else:
            candidates.append(match)
    if not candidates:
        status = "blocked" if blocked else "not_indexed"
    elif name is not None and len(candidates) > 1:
        status = "ambiguous"
    else:
        status = "candidates"
    return dict(status=status, candidates=candidates, blocked=blocked)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--name", help="Exact title, alias or folder")
    mode.add_argument("--family", help="Exact category")
    mode.add_argument("--families", action="store_true", help="List categories")
    parser.add_argument("--source", choices=sorted(SOURCES))
    parser.add_argument("--no-image-generation", action="store_true")
    args = parser.parse_args()
    try:
        rows = read_rows(INDEX)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Index unavailable. {error}", file=sys.stderr)
        return 2
    result = select(rows, args.name, args.family, args.source, args.no_image_generation)
    if args.families:
        result = sorted({(r["source"], r["category"]) for r in result["candidates"]})
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.families:
        return 0
    return {"candidates": 0, "not_indexed": 1, "blocked": 3, "ambiguous": 4}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
