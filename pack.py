#!/usr/bin/env python3
"""Writes icons.json, the one file Mars downloads, from index.json and icons/."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VIEW_BOX = "0 0 24 24"


def paths(file):
    text = file.read_text()
    if f'viewBox="{VIEW_BOX}"' not in text:
        sys.exit(f"{file.name}: viewBox must be {VIEW_BOX}")
    if set(re.findall(r"<([a-zA-Z]+)", text)) - {"svg", "path"}:
        sys.exit(f"{file.name}: only <path> is allowed")
    found = []
    for tag in re.findall(r"<path\b[^>]*>", text):
        d = re.search(r'\sd="([^"]+)"', tag)
        if not d or "transform=" in tag:
            sys.exit(f"{file.name}: a path needs a d and no transform")
        found.append({"d": d[1], "evenodd": 'fill-rule="evenodd"' in tag})
    return found


def main():
    icons, seen = [], {}
    for entry in json.loads((ROOT / "index.json").read_text()):
        ids = list(dict.fromkeys([entry["app_id"], *entry["also"]]))
        for app in ids:
            if app in seen:
                sys.exit(f"{app} is in both {seen[app]} and {entry['app_id']}")
            seen[app] = entry["app_id"]
        icons.append({"ids": ids, "paths": paths(ROOT / "icons" / f"{entry['app_id']}.svg")})
    (ROOT / "icons.json").write_text(json.dumps({"version": 1, "icons": icons}, separators=(",", ":")) + "\n")
    print(len(icons), "icons")


main()
