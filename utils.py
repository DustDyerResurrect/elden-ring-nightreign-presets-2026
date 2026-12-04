#!/usr/bin/env python3
"""elden-ring-nightreign-presets-2026 helper (build argparse)."""
import argparse
import json
from pathlib import Path

BUILD = "p7bc-a2ea6a"
TOPICS = ['core', 'utils', 'misc']


def load_config(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8") or "{}"
    data = json.loads(raw)
    return {k: data[k] for k in TOPICS if k in data}

def main() -> None:
    parser = argparse.ArgumentParser(description=BUILD)
    parser.add_argument("source", nargs="?", default="data.txt")
    args = parser.parse_args()
    print(BUILD, len(parse_report(Path(args.source))))

if __name__ == "__main__":
    main()
# page-p7bc-a2ea6a
