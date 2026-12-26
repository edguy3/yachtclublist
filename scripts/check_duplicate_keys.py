#!/usr/bin/env python3
"""Report club entries that set the same field twice.

PyYAML silently keeps the last value, but the js-yaml copy in index.html
rejects the whole file, so one repeated field stops the site from loading.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List, Tuple


def find_duplicate_keys(clublist_text: str) -> List[Tuple[int, str, str]]:
    """Return (line number, field, club name) for each repeated field."""
    duplicates = []
    seen: set[str] = set()
    name = ""
    for number, line in enumerate(clublist_text.splitlines(), 1):
        if line.startswith("- "):
            seen, name = set(), ""
        match = re.match(r"(?:- |  )([\w-]+):(.*)", line)
        if not match:
            continue
        key, value = match.groups()
        if key in seen:
            duplicates.append((number, key, name))
        elif key == "name":
            name = value.strip().strip("'\"")
        seen.add(key)
    return duplicates


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "clublist.yml"
    duplicates = find_duplicate_keys(path.read_text(encoding="utf-8"))
    for number, key, name in duplicates:
        print(f"{path.name}:{number}: {key} is set twice for {name}")
    if duplicates:
        return 1
    print("No club sets the same field twice.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
