#!/usr/bin/env python3
"""Sync nameday data from data/namedays.json into index.html.

index.html is the only deployed file (the GitHub Pages workflow stages
index.html only), so the nameday JSON is embedded directly into the page
between the marker comments below. Run this after every change to
data/namedays.json, and commit the regenerated index.html.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "index.html"
DATA = ROOT / "data" / "namedays.json"
BEGIN = "/* NAMEDAY-DATA:BEGIN */"
END = "/* NAMEDAY-DATA:END */"


def main() -> int:
    entries = json.loads(DATA.read_text(encoding="utf-8"))
    payload = json.dumps(
        entries, ensure_ascii=False, separators=(",", ":")
    )
    # Escape "</" so the payload can never terminate the surrounding <script>.
    payload = payload.replace("</", "<\\/")
    build = BEGIN + payload + END
    html = HTML.read_text(encoding="utf-8")
    match = re.search(re.escape(BEGIN) + r".*?" + re.escape(END), html, re.DOTALL)
    if not match:
        print(
            f"error: markers {BEGIN!r} ... {END!r} not found in {HTML}",
            file=sys.stderr,
        )
        return 1
    HTML.write_text(html[: match.start()] + build + html[match.end():], encoding="utf-8")
    names = sum(len(v) for v in entries.values())
    print(f"embedded {names} name days for {len(entries)} dates -> {HTML.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())